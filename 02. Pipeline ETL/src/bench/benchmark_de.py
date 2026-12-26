"""
benchmark_de.py - Benchmark hiệu năng Data Engineering (NFR-01):
So sánh định lượng giữa:
  - Hệ thống đề xuất: DuckDB + Apache Parquet (ZSTD)
  - Hệ thống đối chứng: Pandas + CSV

Đo trên 4 kịch bản thực tế (S1..S4) với `--repeats 3` (lấy trung vị):
  - S1: Quét toàn bảng 434.755 dòng & lọc điều kiện phiên khớp lệnh
  - S2: Tổng hợp đa chiều GroupBy (event_id × asset_group × session_slot)
  - S3: Truy vấn Star Schema JOIN 4 bảng (Fact 1m JOIN dim_date, dim_symbol, dim_event_phase)
  - S4: Cửa sổ thời gian (Window Function 15 phút) & lọc trạng thái căng thẳng Basis >= 30 bps

Các chỉ số đo: Thời gian thực thi (giây), Hệ số tăng tốc (x lần), RAM đỉnh (MB),
và Dung lượng đĩa lưu trữ (MB, tỷ lệ nén CSV / Parquet ZSTD).
"""
from __future__ import annotations

import gc
import logging
import shutil
import sys
import tempfile
import threading
import time
import tracemalloc
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Dict, List, Tuple

import duckdb
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import psutil

ETL_DIR = Path(__file__).resolve().parents[2]
if str(ETL_DIR) not in sys.path:
    sys.path.insert(0, str(ETL_DIR))

from src.config_loader import PipelineConfig, load_config

logger = logging.getLogger(__name__)


@dataclass
class BenchmarkSummary:
    repeats: int
    results_df: pd.DataFrame
    storage_df: pd.DataFrame
    scaling_df: pd.DataFrame
    report_path: Path


def _measure_run(fn: Callable[[], Tuple[int, float]]) -> Tuple[float, float, float, int, float]:
    """Đo thời gian thực thi (s), Python heap peak (tracemalloc MB) và đỉnh RSS hệ điều hành (psutil MB)."""
    gc.collect()
    proc = psutil.Process()
    rss_before = proc.memory_info().rss / (1024.0 * 1024.0)
    peak_rss = [rss_before]
    stop_evt = threading.Event()

    def _sample_rss() -> None:
        while not stop_evt.is_set():
            cur = proc.memory_info().rss / (1024.0 * 1024.0)
            if cur > peak_rss[0]:
                peak_rss[0] = cur
            time.sleep(0.005)

    sampler = threading.Thread(target=_sample_rss, daemon=True)
    tracemalloc.start()
    sampler.start()
    t0 = time.perf_counter()
    try:
        row_cnt, checksum = fn()
        elapsed = time.perf_counter() - t0
        cur = proc.memory_info().rss / (1024.0 * 1024.0)
        if cur > peak_rss[0]:
            peak_rss[0] = cur
    finally:
        stop_evt.set()
        sampler.join(timeout=0.5)
        _, peak_bytes = tracemalloc.get_traced_memory()
        tracemalloc.stop()

    peak_py_mb = peak_bytes / (1024.0 * 1024.0)
    rss_delta_mb = max(0.0, peak_rss[0] - rss_before)
    return elapsed, peak_py_mb, rss_delta_mb, row_cnt, checksum


def _export_csv_mirror(mart_dir: Path, tmp_csv_dir: Path, tables: List[str]) -> pd.DataFrame:
    """Xuất bản sao CSV tương đương của các bảng Parquet để so sánh dung lượng & đọc thực tế."""
    rows = []
    for tbl in tables:
        pq_path = mart_dir / f"{tbl}.parquet"
        csv_path = tmp_csv_dir / f"{tbl}.csv"
        df = pd.read_parquet(pq_path)
        df.to_csv(csv_path, index=False)
        pq_mb = pq_path.stat().st_size / (1024.0 * 1024.0)
        csv_mb = csv_path.stat().st_size / (1024.0 * 1024.0)
        rows.append({
            "table_name": tbl,
            "rows": len(df),
            "parquet_zstd_mb": round(pq_mb, 3),
            "csv_raw_mb": round(csv_mb, 3),
            "compression_ratio_x": round(csv_mb / max(pq_mb, 1e-6), 2),
            "disk_saving_pct": round((1.0 - pq_mb / max(csv_mb, 1e-6)) * 100.0, 2),
        })
    total_pq = sum(r["parquet_zstd_mb"] for r in rows)
    total_csv = sum(r["csv_raw_mb"] for r in rows)
    total_rows = sum(r["rows"] for r in rows)
    rows.append({
        "table_name": "TOTAL_4_TABLES",
        "rows": total_rows,
        "parquet_zstd_mb": round(total_pq, 3),
        "csv_raw_mb": round(total_csv, 3),
        "compression_ratio_x": round(total_csv / max(total_pq, 1e-6), 2),
        "disk_saving_pct": round((1.0 - total_pq / max(total_csv, 1e-6)) * 100.0, 2),
    })
    return pd.DataFrame(rows)


def _measure_run_rss_only(fn: Callable[[], Tuple[int, float]]) -> Tuple[float, float, int, float]:
    """Đo thời gian thực thi thật (không bật tracemalloc để tránh làm chậm Pandas khi tải lớn) và đỉnh OS RSS."""
    gc.collect()
    proc = psutil.Process()
    rss_before = proc.memory_info().rss / (1024.0 * 1024.0)
    peak_rss = [rss_before]
    stop_evt = threading.Event()

    def _sample_rss() -> None:
        while not stop_evt.is_set():
            cur = proc.memory_info().rss / (1024.0 * 1024.0)
            if cur > peak_rss[0]:
                peak_rss[0] = cur
            time.sleep(0.005)

    sampler = threading.Thread(target=_sample_rss, daemon=True)
    sampler.start()
    t0 = time.perf_counter()
    try:
        row_cnt, checksum = fn()
        elapsed = time.perf_counter() - t0
        cur = proc.memory_info().rss / (1024.0 * 1024.0)
        if cur > peak_rss[0]:
            peak_rss[0] = cur
    finally:
        stop_evt.set()
        sampler.join(timeout=0.5)

    rss_delta_mb = max(0.0, peak_rss[0] - rss_before)
    return elapsed, rss_delta_mb, row_cnt, checksum


def _run_scalability_stress_test(
    mart_dir: Path,
    tmp_dir: Path,
    scale_factors: List[int] = [1, 2, 5, 10],
) -> pd.DataFrame:
    """
    Kiểm thử tăng tải (Scalability Stress Test) từ 1x -> 10x (~435K -> 4.35M dòng),
    mô phỏng mở rộng danh mục từ 11 mã lên ~110 mã (toàn rổ VN100 + phái sinh + ETF).
    Dùng DuckDB sinh nhanh tệp nguồn Parquet/CSV cho mỗi mức tải, sau đó đo thời gian & OS RSS thuần.
    """
    base_pq = str(mart_dir / "mart_microstructure_1m.parquet").replace("\\", "/")
    scale_dir = tmp_dir / "scale"
    scale_dir.mkdir(parents=True, exist_ok=True)
    rows = []

    for sf in scale_factors:
        pq_path = scale_dir / f"micro_{sf}x.parquet"
        csv_path = scale_dir / f"micro_{sf}x.csv"
        pq_str = str(pq_path).replace("\\", "/")
        csv_str = str(csv_path).replace("\\", "/")

        # Sinh nhanh bộ dữ liệu tăng tải sf lần bằng DuckDB (gắn shard S01..S{sf})
        con_gen = duckdb.connect()
        try:
            gen_sql = f"""
                SELECT
                    m.bucket_1m,
                    CASE WHEN {sf} = 1 THEN m.symbol ELSE m.symbol || '_S' || lpad(CAST(r.s AS VARCHAR), 2, '0') END AS symbol,
                    m.trade_date, m.event_id, m.segment, m.asset_group, m.session_slot,
                    m.open_price, m.high_price, m.low_price, m.close_price, m.volume, m.trading_value_vnd,
                    m.abs_basis_bps, m.vpin_rolling, m.gk_volatility_bps
                FROM read_parquet('{base_pq}') m
                CROSS JOIN range(1, {sf + 1}) r(s)
            """
            con_gen.execute(f"COPY ({gen_sql}) TO '{pq_str}' (FORMAT PARQUET, COMPRESSION ZSTD)")
            con_gen.execute(f"COPY ({gen_sql}) TO '{csv_str}' (FORMAT CSV, HEADER TRUE)")
            n_rows, n_syms = con_gen.execute(
                f"SELECT COUNT(*), COUNT(DISTINCT symbol) FROM read_parquet('{pq_str}')"
            ).fetchone()
        finally:
            con_gen.close()

        pq_mb = pq_path.stat().st_size / (1024.0 * 1024.0)
        csv_mb = csv_path.stat().st_size / (1024.0 * 1024.0)

        def _duck_query() -> Tuple[int, float]:
            con = duckdb.connect()
            try:
                out = con.execute(f"""
                    SELECT event_id, asset_group, session_slot,
                           COUNT(*) AS n_bars,
                           AVG(abs_basis_bps) AS avg_basis,
                           AVG(gk_volatility_bps) AS avg_gk,
                           SUM(trading_value_vnd) AS sum_val
                    FROM read_parquet('{pq_str}')
                    WHERE volume > 0
                    GROUP BY 1, 2, 3
                """).df()
                return len(out), float(out["sum_val"].fillna(0.0).sum())
            finally:
                con.close()

        def _pd_query() -> Tuple[int, float]:
            df = pd.read_csv(csv_path)
            sub = df[df["volume"] > 0]
            out = sub.groupby(["event_id", "asset_group", "session_slot"], as_index=False).agg(
                n_bars=("volume", "size"),
                avg_basis=("abs_basis_bps", "mean"),
                avg_gk=("gk_volatility_bps", "mean"),
                sum_val=("trading_value_vnd", "sum"),
            )
            return len(out), float(out["sum_val"].fillna(0.0).sum())

        d_t, d_rss, d_cnt, d_chk = _measure_run_rss_only(_duck_query)
        p_t, p_rss, p_cnt, p_chk = _measure_run_rss_only(_pd_query)
        rel_err = abs(d_chk - p_chk) / max(abs(p_chk), 1.0)
        matched = (d_cnt == p_cnt) and (rel_err < 1e-6)
        spd = p_t / max(d_t, 1e-6)
        logger.info(
            f"  [scale {sf}x | {n_rows:,} dòng] DuckDB={d_t:.3f}s ({d_rss:.1f}MB) vs "
            f"Pandas={p_t:.3f}s ({p_rss:.1f}MB) | speedup={spd:.1f}x | match={matched}"
        )

        rows.append({
            "scale_factor": f"{sf}x",
            "scale_num": sf,
            "n_symbols": int(n_syms),
            "n_rows": int(n_rows),
            "parquet_zstd_mb": round(pq_mb, 2),
            "csv_raw_mb": round(csv_mb, 2),
            "disk_saving_pct": round((1.0 - pq_mb / max(csv_mb, 1e-6)) * 100.0, 2),
            "duckdb_time_s": round(d_t, 4),
            "pandas_time_s": round(p_t, 4),
            "speedup_x": round(spd, 2),
            "duckdb_rss_delta_mb": round(d_rss, 2),
            "pandas_rss_delta_mb": round(p_rss, 2),
            "duckdb_rows_per_sec": round(n_rows / max(d_t, 1e-6), 0),
            "pandas_rows_per_sec": round(n_rows / max(p_t, 1e-6), 0),
            "exact_match": matched,
        })
        pq_path.unlink(missing_ok=True)
        csv_path.unlink(missing_ok=True)
        gc.collect()

    return pd.DataFrame(rows)


def _plot_scaling(scaling_df: pd.DataFrame, out_path: Path) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15.2, 4.8), dpi=160)
    x_lbl = [f"{r['scale_factor']}\n({r['n_rows']/1e6:.2f}M)" for _, r in scaling_df.iterrows()]
    x = np.arange(len(x_lbl))

    # Panel 1: Thời gian thực thi khi tăng tải 1x -> 10x
    d_t = scaling_df["duckdb_time_s"].to_numpy()
    p_t = scaling_df["pandas_time_s"].to_numpy()
    ymax0 = float(max(d_t.max(), p_t.max()))
    axes[0].plot(x, p_t, marker="o", linewidth=2.2, color="#ef4444", label="Pandas + CSV")
    axes[0].plot(x, d_t, marker="s", linewidth=2.2, color="#2563eb", label="DuckDB + Parquet (ZSTD)")
    for xi, v1, v2 in zip(x, p_t, d_t):
        axes[0].text(xi, v1 + ymax0 * 0.03, f"{v1:.2f}s", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#b91c1c")
        axes[0].text(xi, v2 + ymax0 * 0.03, f"{v2:.2f}s", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#1d4ed8")
    axes[0].set_ylim(0, ymax0 * 1.22)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(x_lbl, fontsize=8.5)
    axes[0].set_ylabel("Thời gian thực thi (giây)")
    axes[0].set_title("Độ trễ khi tăng tải 1x → 10x", fontsize=10.5, fontweight="bold")
    axes[0].legend(fontsize=8.5, loc="upper left")
    axes[0].grid(alpha=0.25)

    # Panel 2: RAM vật lý tăng đỉnh (OS RSS Delta) khi tăng tải 1x -> 10x
    d_ram = scaling_df["duckdb_rss_delta_mb"].to_numpy()
    p_ram = scaling_df["pandas_rss_delta_mb"].to_numpy()
    ymax1 = float(max(d_ram.max(), p_ram.max()))
    axes[1].plot(x, p_ram, marker="o", linewidth=2.2, color="#ef4444", label="Pandas + CSV")
    axes[1].plot(x, d_ram, marker="s", linewidth=2.2, color="#2563eb", label="DuckDB + Parquet (ZSTD)")
    for xi, v1, v2 in zip(x, p_ram, d_ram):
        axes[1].text(xi, v1 + ymax1 * 0.03, f"{v1:.0f} MB", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#b91c1c")
        axes[1].text(xi, v2 + ymax1 * 0.03, f"{v2:.0f} MB", ha="center", va="bottom", fontsize=8, fontweight="bold", color="#1d4ed8")
    axes[1].set_ylim(0, ymax1 * 1.22)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(x_lbl, fontsize=8.5)
    axes[1].set_ylabel("Mức tăng RAM vật lý đỉnh (MB)")
    axes[1].set_title("Tiêu thụ RAM OS RSS khi tăng tải 1x → 10x", fontsize=10.5, fontweight="bold")
    axes[1].grid(alpha=0.25)

    # Panel 3: Dung lượng đĩa (MB) khi tăng tải 1x -> 10x
    w = 0.35
    pq_mb = scaling_df["parquet_zstd_mb"].to_numpy()
    csv_mb = scaling_df["csv_raw_mb"].to_numpy()
    ymax2 = float(csv_mb.max())
    b1 = axes[2].bar(x - w / 2, pq_mb, width=w, label="Parquet (ZSTD)", color="#2563eb")
    b2 = axes[2].bar(x + w / 2, csv_mb, width=w, label="CSV thô", color="#ef4444")
    for b, v in list(zip(b1, pq_mb)) + list(zip(b2, csv_mb)):
        axes[2].text(b.get_x() + b.get_width() / 2, b.get_height() + ymax2 * 0.025, f"{v:.0f}",
                     ha="center", va="bottom", fontsize=8, fontweight="bold")
    axes[2].set_ylim(0, ymax2 * 1.22)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels(x_lbl, fontsize=8.5)
    axes[2].set_ylabel("Dung lượng đĩa (MB)")
    axes[2].set_title("Dung lượng lưu trữ 1x → 10x (MB)", fontsize=10.5, fontweight="bold")
    axes[2].legend(fontsize=8.5, loc="upper left")
    axes[2].grid(axis="y", alpha=0.25)

    fig.suptitle("KIỂM THỬ TĂNG TẢI (SCALABILITY STRESS TEST): 435K → 4,35 TRIỆU DÒNG (11 → 110 MÃ)",
                 fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def _plot_benchmark(res_df: pd.DataFrame, storage_df: pd.DataFrame, out_path: Path) -> None:
    fig, axes = plt.subplots(1, 3, figsize=(15, 4.6), dpi=160)
    scenarios = res_df["scenario_id"].tolist()
    x = np.arange(len(scenarios))
    w = 0.35

    # Panel 1: Execution Time (s)
    t_duck = res_df["duckdb_time_med_s"].to_numpy()
    t_pd = res_df["pandas_time_med_s"].to_numpy()
    ymax0 = float(max(t_duck.max(), t_pd.max()))
    b1 = axes[0].bar(x - w / 2, t_duck, width=w, label="DuckDB + Parquet (ZSTD)", color="#2563eb")
    b2 = axes[0].bar(x + w / 2, t_pd, width=w, label="Pandas + CSV", color="#ef4444")
    for b, v in list(zip(b1, t_duck)) + list(zip(b2, t_pd)):
        axes[0].text(b.get_x() + b.get_width() / 2, b.get_height() + ymax0 * 0.025, f"{v:.2f}s",
                     ha="center", va="bottom", fontsize=8, fontweight="bold")
    axes[0].set_ylim(0, ymax0 * 1.25)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(scenarios, fontsize=8.5, rotation=10)
    axes[0].set_ylabel("Thời gian trung vị (giây)")
    axes[0].set_title("Thời gian thực thi S1–S4 (Thấp hơn tốt hơn)", fontsize=10, fontweight="bold")
    axes[0].legend(fontsize=8, loc="upper left")
    axes[0].grid(axis="y", alpha=0.25)

    # Panel 2: Speedup Factor (x)
    spd = res_df["speedup_x"].to_numpy()
    ymax1 = float(spd.max())
    b3 = axes[1].bar(x, spd, width=0.5, color="#10b981")
    for b, v in zip(b3, spd):
        axes[1].text(b.get_x() + b.get_width() / 2, b.get_height() + ymax1 * 0.025, f"{v:.1f}x",
                     ha="center", va="bottom", fontsize=9, fontweight="bold", color="#065f46")
    axes[1].set_ylim(0, ymax1 * 1.22)
    axes[1].axhline(1.0, color="#64748b", linestyle="--", linewidth=1.0)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(scenarios, fontsize=8.5, rotation=10)
    axes[1].set_ylabel("Hệ số tăng tốc (lần)")
    axes[1].set_title("Hệ số tăng tốc DuckDB vs Pandas (Cao hơn tốt hơn)", fontsize=10, fontweight="bold")
    axes[1].grid(axis="y", alpha=0.25)

    # Panel 3: Peak Python Heap (MB), Peak RSS Delta (MB) & Disk Footprint (MB)
    tot = storage_df[storage_df["table_name"] == "TOTAL_4_TABLES"].iloc[0]
    metrics_lbl = ["Python Heap\nđỉnh TB (MB)", "OS RSS tăng\nđỉnh TB (MB)", "Dung lượng đĩa\n(MB)"]
    duck_vals = [
        float(res_df["duckdb_peak_py_mb"].mean()),
        float(res_df["duckdb_rss_delta_mb"].mean()),
        float(tot["parquet_zstd_mb"]),
    ]
    pd_vals = [
        float(res_df["pandas_peak_py_mb"].mean()),
        float(res_df["pandas_rss_delta_mb"].mean()),
        float(tot["csv_raw_mb"]),
    ]
    ymax2 = float(max(duck_vals + pd_vals))
    x2 = np.arange(3)
    b4 = axes[2].bar(x2 - w / 2, duck_vals, width=w, label="DuckDB + Parquet", color="#2563eb")
    b5 = axes[2].bar(x2 + w / 2, pd_vals, width=w, label="Pandas + CSV", color="#ef4444")
    for b, v in list(zip(b4, duck_vals)) + list(zip(b5, pd_vals)):
        axes[2].text(b.get_x() + b.get_width() / 2, b.get_height() + ymax2 * 0.025, f"{v:.1f}",
                     ha="center", va="bottom", fontsize=8, fontweight="bold")
    axes[2].set_ylim(0, ymax2 * 1.22)
    axes[2].set_xticks(x2)
    axes[2].set_xticklabels(metrics_lbl, fontsize=8.5)
    axes[2].set_ylabel("Megabytes (MB)")
    axes[2].set_title("Tiêu thụ RAM đỉnh & Dung lượng đĩa (Thấp hơn tốt hơn)", fontsize=10, fontweight="bold")
    axes[2].grid(axis="y", alpha=0.25)

    fig.suptitle("BENCHMARK HIỆU NĂNG DATA ENGINEERING: DUCKDB + PARQUET (ZSTD) vs PANDAS + CSV",
                 fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def run_de_benchmark(config: PipelineConfig, repeats: int = 3) -> BenchmarkSummary:
    """Chạy benchmark đối chứng DuckDB+Parquet vs Pandas+CSV lặp `repeats` lần."""
    mart_dir = config.paths.mart_dir
    tables = ["mart_microstructure_1m", "dim_date", "dim_symbol", "dim_event_phase"]
    for t in tables:
        if not (mart_dir / f"{t}.parquet").exists():
            raise FileNotFoundError(f"Thiếu bảng {t}.parquet trong {mart_dir}. Hãy chạy `python main.py mart` trước.")

    tmp_dir = Path(tempfile.mkdtemp(prefix="vnstock_bench_csv_"))
    try:
        storage_df = _export_csv_mirror(mart_dir, tmp_dir, tables)

        pq_m1m = str(mart_dir / "mart_microstructure_1m.parquet").replace("\\", "/")
        pq_date = str(mart_dir / "dim_date.parquet").replace("\\", "/")
        pq_sym = str(mart_dir / "dim_symbol.parquet").replace("\\", "/")
        pq_ev = str(mart_dir / "dim_event_phase.parquet").replace("\\", "/")

        csv_m1m = tmp_dir / "mart_microstructure_1m.csv"
        csv_date = tmp_dir / "dim_date.csv"
        csv_sym = tmp_dir / "dim_symbol.csv"
        csv_ev = tmp_dir / "dim_event_phase.csv"

        # --- Định nghĩa 4 kịch bản đối chứng tương đương kết quả ---
        def s1_duck() -> Tuple[int, float]:
            con = duckdb.connect()
            try:
                res = con.execute(f"""
                    SELECT COUNT(*), COALESCE(SUM(trading_value_vnd), 0.0)
                    FROM read_parquet('{pq_m1m}')
                    WHERE session_slot IN ('MORNING', 'AFTERNOON') AND volume > 0
                """).fetchone()
                return int(res[0]), float(res[1])
            finally:
                con.close()

        def s1_pandas() -> Tuple[int, float]:
            df = pd.read_csv(csv_m1m)
            sub = df[df["session_slot"].isin(["MORNING", "AFTERNOON"]) & (df["volume"] > 0)]
            return len(sub), float(sub["trading_value_vnd"].fillna(0.0).sum())

        def s2_duck() -> Tuple[int, float]:
            con = duckdb.connect()
            try:
                out = con.execute(f"""
                    SELECT event_id, asset_group, session_slot,
                           COUNT(*) AS n_bars,
                           AVG(abs_basis_bps) AS avg_basis,
                           AVG(gk_volatility_bps) AS avg_gk,
                           AVG(vpin_rolling) AS avg_vpin,
                           SUM(trading_value_vnd) AS sum_val
                    FROM read_parquet('{pq_m1m}')
                    GROUP BY 1, 2, 3
                """).df()
                return len(out), float(out["sum_val"].fillna(0.0).sum())
            finally:
                con.close()

        def s2_pandas() -> Tuple[int, float]:
            df = pd.read_csv(csv_m1m)
            out = df.groupby(["event_id", "asset_group", "session_slot"], as_index=False).agg(
                n_bars=("volume", "size"),
                avg_basis=("abs_basis_bps", "mean"),
                avg_gk=("gk_volatility_bps", "mean"),
                avg_vpin=("vpin_rolling", "mean"),
                sum_val=("trading_value_vnd", "sum"),
            )
            return len(out), float(out["sum_val"].fillna(0.0).sum())

        def s3_duck() -> Tuple[int, float]:
            con = duckdb.connect()
            try:
                out = con.execute(f"""
                    SELECT de.evaluation_role, ds.segment, dd.year, dd.month,
                           COUNT(*) AS n_rows,
                           AVG(f.gk_volatility_bps) AS mean_gk,
                           SUM(f.trading_value_vnd) AS sum_val
                    FROM read_parquet('{pq_m1m}') f
                    INNER JOIN read_parquet('{pq_date}') dd ON f.trade_date = dd.trade_date
                    INNER JOIN read_parquet('{pq_sym}') ds ON f.symbol = ds.symbol
                    INNER JOIN read_parquet('{pq_ev}') de ON f.event_id = de.event_id
                    GROUP BY 1, 2, 3, 4
                """).df()
                return len(out), float(out["sum_val"].fillna(0.0).sum())
            finally:
                con.close()

        def s3_pandas() -> Tuple[int, float]:
            f = pd.read_csv(csv_m1m)
            dd = pd.read_csv(csv_date)
            ds = pd.read_csv(csv_sym)
            de = pd.read_csv(csv_ev)
            m = f.merge(dd, on="trade_date", how="inner").merge(ds, on="symbol", how="inner").merge(de, on="event_id", how="inner")
            out = m.groupby(["evaluation_role", "segment_x", "year", "month"], as_index=False).agg(
                n_rows=("volume", "size"),
                mean_gk=("gk_volatility_bps", "mean"),
                sum_val=("trading_value_vnd", "sum"),
            )
            return len(out), float(out["sum_val"].fillna(0.0).sum())

        def s4_duck() -> Tuple[int, float]:
            con = duckdb.connect()
            try:
                out = con.execute(f"""
                    WITH w AS (
                        SELECT event_id, symbol, trade_date, bucket_1m, abs_basis_bps,
                               AVG(gk_volatility_bps) OVER (
                                   PARTITION BY event_id, symbol
                                   ORDER BY bucket_1m
                                   ROWS BETWEEN 14 PRECEDING AND CURRENT ROW
                               ) AS gk_ma15
                        FROM read_parquet('{pq_m1m}')
                    )
                    SELECT event_id, trade_date, COUNT(*) AS stress_bars, AVG(gk_ma15) AS avg_gk_ma15
                    FROM w
                    WHERE abs_basis_bps >= 30.0
                    GROUP BY 1, 2
                """).df()
                return len(out), float(out["stress_bars"].sum())
            finally:
                con.close()

        def s4_pandas() -> Tuple[int, float]:
            df = pd.read_csv(csv_m1m)
            df = df.sort_values(["event_id", "symbol", "bucket_1m"])
            df["gk_ma15"] = df.groupby(["event_id", "symbol"])["gk_volatility_bps"].transform(
                lambda s: s.rolling(15, min_periods=1).mean()
            )
            sub = df[df["abs_basis_bps"] >= 30.0]
            out = sub.groupby(["event_id", "trade_date"], as_index=False).agg(
                stress_bars=("gk_ma15", "size"),
                avg_gk_ma15=("gk_ma15", "mean"),
            )
            return len(out), float(out["stress_bars"].sum())

        scenarios = [
            ("S1_Scan_Filter", "Quét 434.755 dòng & lọc phiên khớp lệnh", s1_duck, s1_pandas),
            ("S2_GroupBy_KPI", "Tổng hợp đa chiều 3 khóa & 4 KPI vi cấu trúc", s2_duck, s2_pandas),
            ("S3_Star_Join", "Star Schema JOIN 4 bảng (Fact + 3 Dim) & GroupBy", s3_duck, s3_pandas),
            ("S4_Window_15m", "Window Function 15 phút & lọc Basis >= 30 bps", s4_duck, s4_pandas),
        ]

        rows = []
        for sid, desc, fn_duck, fn_pd in scenarios:
            d_times, d_py, d_rss = [], [], []
            p_times, p_py, p_rss = [], [], []
            d_cnt = p_cnt = 0
            d_chk = p_chk = 0.0

            for _ in range(repeats):
                t, py_mb, rss_mb, d_cnt, d_chk = _measure_run(fn_duck)
                d_times.append(t)
                d_py.append(py_mb)
                d_rss.append(rss_mb)

                t2, py_mb2, rss_mb2, p_cnt, p_chk = _measure_run(fn_pd)
                p_times.append(t2)
                p_py.append(py_mb2)
                p_rss.append(rss_mb2)

            duck_med = float(np.median(d_times))
            pd_med = float(np.median(p_times))
            speedup = pd_med / max(duck_med, 1e-6)
            rel_err = abs(d_chk - p_chk) / max(abs(p_chk), 1.0)
            matched = (d_cnt == p_cnt) and (rel_err < 1e-6)

            rows.append({
                "scenario_id": sid,
                "description": desc,
                "repeats": repeats,
                "duckdb_time_med_s": round(duck_med, 4),
                "duckdb_time_min_s": round(float(np.min(d_times)), 4),
                "pandas_time_med_s": round(pd_med, 4),
                "pandas_time_min_s": round(float(np.min(p_times)), 4),
                "speedup_x": round(speedup, 2),
                "duckdb_peak_py_mb": round(float(np.median(d_py)), 2),
                "pandas_peak_py_mb": round(float(np.median(p_py)), 2),
                "duckdb_rss_delta_mb": round(float(np.median(d_rss)), 2),
                "pandas_rss_delta_mb": round(float(np.median(p_rss)), 2),
                "output_rows": d_cnt,
                "exact_match": matched,
            })

        res_df = pd.DataFrame(rows)
        logger.info("[benchmark_de] Đang chạy kiểm thử tăng tải 1x -> 2x -> 5x -> 10x (435K -> 4.35M dòng)...")
        scaling_df = _run_scalability_stress_test(mart_dir, tmp_dir, scale_factors=[1, 2, 5, 10])
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    # Xuất báo cáo Tuần 4
    w4_dir = config.paths.report_dir / "04. Tuần 4 - EWS, Ablation và Benchmark DE"
    w4_dir.mkdir(parents=True, exist_ok=True)
    res_df.to_csv(w4_dir / "benchmark_de_results.csv", index=False, encoding="utf-8-sig")
    storage_df.to_csv(w4_dir / "benchmark_storage_footprint.csv", index=False, encoding="utf-8-sig")
    scaling_df.to_csv(w4_dir / "benchmark_de_scaling.csv", index=False, encoding="utf-8-sig")
    _plot_benchmark(res_df, storage_df, w4_dir / "benchmark_de_comparison.png")
    _plot_scaling(scaling_df, w4_dir / "benchmark_de_scaling.png")

    tot = storage_df[storage_df["table_name"] == "TOTAL_4_TABLES"].iloc[0]
    avg_speedup = float(res_df["speedup_x"].mean())
    row10 = scaling_df[scaling_df["scale_num"] == 10].iloc[0]
    report_lines = [
        "# BÁO CÁO BENCHMARK HIỆU NĂNG DATA ENGINEERING (TUẦN 4 — NFR-01 & NFR-05)",
        "",
        f"- **Số lần lặp mỗi kịch bản S1–S4:** `{repeats}` lần (báo cáo giá trị trung vị).",
        f"- **Hệ số tăng tốc trung bình (`DuckDB + Parquet ZSTD` vs `Pandas + CSV`):** **`{avg_speedup:.2f}x`**.",
        f"- **Tiết kiệm dung lượng đĩa (Parquet ZSTD vs CSV):** **`{tot['disk_saving_pct']:.1f}%`** (`{tot['parquet_zstd_mb']:.2f} MB` vs `{tot['csv_raw_mb']:.2f} MB`, tỷ lệ nén **`{tot['compression_ratio_x']:.2f}x`**).",
        f"- **Kiểm thử tăng tải mức `10x` (`{int(row10['n_rows']):,}` dòng ~ 110 mã):** DuckDB xử lý trong **`{row10['duckdb_time_s']:.2f}s`** vs Pandas **`{row10['pandas_time_s']:.2f}s`** (**tăng tốc `{row10['speedup_x']:.1f}x`**), RAM OS RSS tăng **`{row10['duckdb_rss_delta_mb']:.1f} MB`** vs **`{row10['pandas_rss_delta_mb']:.1f} MB`**, đĩa **`{row10['parquet_zstd_mb']:.1f} MB`** vs **`{row10['csv_raw_mb']:.1f} MB`**.",
        f"- **Đối khớp kết quả giữa 2 động cơ:** **`{int(res_df['exact_match'].sum())}/{len(res_df)}` kịch bản S1–S4 & `{int(scaling_df['exact_match'].sum())}/{len(scaling_df)}` mức tải khớp 100%**.",
        "",
        "## 1. Bảng So sánh Hiệu năng Thực thi & RAM đỉnh (S1–S4 ở tải thực tế 1x)",
        "",
        res_df[[
            "scenario_id", "description", "duckdb_time_med_s", "pandas_time_med_s",
            "speedup_x", "duckdb_peak_py_mb", "pandas_peak_py_mb",
            "duckdb_rss_delta_mb", "pandas_rss_delta_mb", "exact_match",
        ]].to_markdown(index=False),
        "",
        "> *Ghi chú phương pháp đo RAM:* `peak_py_mb` đo đỉnh Python heap (`tracemalloc` — phản ánh bộ nhớ vật thể Python/Pandas được cấp phát; DuckDB xử lý trực tiếp trên engine C++ dạng cột nên gần như không chiếm Python heap), còn `rss_delta_mb` đo mức tăng đỉnh RAM vật lý của tiến trình hệ điều hành (`psutil` lấy mẫu 5ms/lần).",
        "",
        "## 2. Kiểm thử Tăng tải (Scalability Stress Test: `1x → 2x → 5x → 10x`, mở rộng 11 → 110 mã)",
        "",
        scaling_df[[
            "scale_factor", "n_symbols", "n_rows", "parquet_zstd_mb", "csv_raw_mb",
            "duckdb_time_s", "pandas_time_s", "speedup_x",
            "duckdb_rss_delta_mb", "pandas_rss_delta_mb", "exact_match",
        ]].to_markdown(index=False),
        "",
        "## 3. So sánh Dung lượng Lưu trữ Đĩa (`Parquet ZSTD` vs `CSV` ở tải 1x)",
        "",
        storage_df.to_markdown(index=False),
        "",
        "## 4. Biểu đồ đính kèm",
        "- `benchmark_de_comparison.png`: So sánh thời gian thực thi, hệ số tăng tốc, RAM đỉnh và dung lượng đĩa trên S1–S4.",
        "- `benchmark_de_scaling.png`: Đường cong mở rộng tải `1x → 10x` (`435K → 4,35M` dòng) về độ trễ, RAM OS RSS và dung lượng đĩa.",
    ]
    report_path = w4_dir / "benchmark_de_report.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8")

    return BenchmarkSummary(
        repeats=repeats,
        results_df=res_df,
        storage_df=storage_df,
        scaling_df=scaling_df,
        report_path=report_path,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    cfg = load_config(ETL_DIR / "config" / "pipeline_config.yaml")
    out = run_de_benchmark(cfg, repeats=3)
    print("\nDE BENCHMARK SUMMARY:")
    print(out.results_df[["scenario_id", "duckdb_time_med_s", "pandas_time_med_s", "speedup_x", "duckdb_peak_py_mb", "pandas_peak_py_mb", "exact_match"]].to_string(index=False))
