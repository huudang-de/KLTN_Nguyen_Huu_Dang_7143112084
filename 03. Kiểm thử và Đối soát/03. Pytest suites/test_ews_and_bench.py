"""
test_ews_and_bench.py - Bộ kiểm thử mở rộng Tuần 4 (nâng tổng pytest lên 18 test cases):
  1. Toàn vẹn Star Schema cho bảng Fact thứ 4 (mart_ews_1m.parquet) — không nhân bản khi JOIN
  2. Kiểm chứng DQ-08 Anti-Leakage nghiêm ngặt trên dữ liệu thật mart_ews_1m (0 vi phạm T-1)
  3. Xác minh cửa sổ Embargo chính xác 5 phiên sau ngày cú sốc mỗi sự kiện
  4. Kiểm thử hồi quy chống rò rỉ (No-OOS-Leakage Regression): làm nhiễu E2/E3 không đổi trọng số E1
  5. Kiểm chứng giải trình hộp trắng (trigger_reason) và miền điểm số [0, 1]
  6. Tiêm lỗi giả lập có nhãn đầy đủ 6 nhóm DQ (DQ-01..DQ-05 & DQ-08)
  7. Xác minh đầy đủ báo cáo Ablation Study & kiểm định độ nhạy 1m vs 5m
  8. Xác minh báo cáo Benchmark DE (DuckDB+Parquet vs Pandas+CSV) khớp kết quả & vượt trội hiệu năng
"""
from __future__ import annotations

import sys
from datetime import datetime, timezone
from pathlib import Path

import duckdb
import numpy as np
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ETL_DIR = PROJECT_ROOT / "02. Pipeline ETL"
MART_DIR = ETL_DIR / "data" / "mart"
W4_DIR = PROJECT_ROOT / "05. Benchmark và Báo cáo" / "04. Tuần 4 - EWS, Ablation và Benchmark DE"

if str(ETL_DIR) not in sys.path:
    sys.path.insert(0, str(ETL_DIR))

from src.analytics.ews_engine import build_market_panel, calibrate_klr_on_e1
from src.config_loader import load_config
from src.transformers import TransformContext, get_transformer
from src.validators.dq_rules import check_anti_leakage_t_minus_1, validate_ohlcv


def _p(name: str) -> Path:
    return MART_DIR / f"{name}.parquet"


def test_mart_ews_1m_exists_and_star_schema_no_fanout():
    ews_p = _p("mart_ews_1m")
    assert ews_p.exists() and ews_p.stat().st_size > 0, "Thiếu bảng Fact thứ 4 mart_ews_1m.parquet"

    con = duckdb.connect()
    try:
        m_ews = str(ews_p).replace("\\", "/")
        d_date = str(_p("dim_date")).replace("\\", "/")
        d_ev = str(_p("dim_event_phase")).replace("\\", "/")

        base_cnt = con.execute(f"SELECT COUNT(*) FROM read_parquet('{m_ews}')").fetchone()[0]
        assert base_cnt > 40_000

        joined_cnt = con.execute(f"""
            SELECT COUNT(*)
            FROM read_parquet('{m_ews}') f
            INNER JOIN read_parquet('{d_date}') dd ON f.trade_date = dd.trade_date
            INNER JOIN read_parquet('{d_ev}') de ON f.event_id = de.event_id
        """).fetchone()[0]
        assert joined_cnt == base_cnt, f"Nhân dòng/mất dòng khi JOIN mart_ews_1m: {joined_cnt} vs {base_cnt}"

        dup_cnt = con.execute(f"""
            SELECT COUNT(*) FROM (
                SELECT bucket_1m FROM read_parquet('{m_ews}')
                GROUP BY 1 HAVING COUNT(*) > 1
            )
        """).fetchone()[0]
        assert dup_cnt == 0, "Phát hiện trùng khóa chính bucket_1m trong mart_ews_1m"
    finally:
        con.close()


def test_mart_ews_1m_dq08_anti_leakage_strict():
    df = pd.read_parquet(_p("mart_ews_1m"))
    passed, viols = check_anti_leakage_t_minus_1(df)
    assert passed and viols == 0, f"Vi phạm DQ-08 trong mart_ews_1m.parquet: {viols} dòng"
    assert df["macro_lag_date"].notna().all()
    assert df["sector_lag_date"].notna().all()


def test_embargo_window_exact_5_trading_days():
    cfg = load_config(ETL_DIR / "config" / "pipeline_config.yaml")
    df = pd.read_parquet(_p("mart_ews_1m"))
    df["td_str"] = pd.to_datetime(df["trade_date"]).dt.strftime("%Y-%m-%d")

    for ev in cfg.events:
        sub = df[df["event_id"] == ev.id]
        emb_days = sorted(sub.loc[sub["is_embargo_window"], "td_str"].unique())
        assert len(emb_days) == cfg.ews.embargo_trading_days, (
            f"{ev.id}: số ngày embargo = {len(emb_days)}, kỳ vọng {cfg.ews.embargo_trading_days}"
        )
        assert all(d > ev.shock_date for d in emb_days), f"{ev.id}: embargo chứa ngày <= shock_date!"


def test_klr_calibration_zero_oos_leakage_regression():
    """
    Kiểm thử hồi quy chống rò rỉ: phá hỏng toàn bộ dữ liệu E2 & E3 (đảo nhãn, nhân điểm 100x)
    và xác minh tham số hiệu chuẩn KLR trên E1 KHÔNG ĐỔI 1 bit nào.
    """
    cfg = load_config(ETL_DIR / "config" / "pipeline_config.yaml")
    df_micro = pd.read_parquet(_p("mart_microstructure_1m"))
    df_macro = pd.read_parquet(_p("mart_macro_market_1d"))
    df_sector = pd.read_parquet(_p("mart_sector_1d"))

    panel_orig = build_market_panel(df_micro, df_macro, df_sector, cfg, bar_minutes=1)
    calib_orig = calibrate_klr_on_e1(panel_orig, calib_event_id="E1_2024_04")

    panel_corrupt = panel_orig.copy()
    oos_mask = panel_corrupt["event_id"].isin(["E2_2025_04", "E3_2025_10"])
    panel_corrupt.loc[oos_mask, "is_stress_target"] = ~panel_corrupt.loc[oos_mask, "is_stress_target"]
    panel_corrupt.loc[oos_mask, "ind_vpin_mkt"] = 999.0
    panel_corrupt.loc[oos_mask, "score_baseline"] = 0.0

    calib_corrupt = calibrate_klr_on_e1(panel_corrupt, calib_event_id="E1_2024_04")

    assert calib_orig.persistence_bars == calib_corrupt.persistence_bars
    assert calib_orig.tau_yellow_m2 == calib_corrupt.tau_yellow_m2
    assert calib_orig.tau_red_m2 == calib_corrupt.tau_red_m2
    for name in calib_orig.indicators:
        assert calib_orig.indicators[name].threshold == calib_corrupt.indicators[name].threshold
        assert calib_orig.indicators[name].weight_m2 == pytest.approx(calib_corrupt.indicators[name].weight_m2)


def test_whitebox_trigger_reason_and_score_bounds():
    df = pd.read_parquet(_p("mart_ews_1m"))
    for col in ["score_baseline", "score_m1_micro", "score_m2_4layer"]:
        s = df[col].dropna()
        assert (s >= -1e-6).all() and (s <= 1.000001).all(), f"{col} vượt miền [0, 1]"

    assert set(df["alert_level"].unique()).issubset({"GREEN", "YELLOW", "RED"})
    warn_rows = df[df["alert_level"].isin(["YELLOW", "RED"])]
    assert len(warn_rows) > 0
    assert warn_rows["trigger_reason"].notna().all()
    assert (warn_rows["trigger_reason"].str.len() > 5).all()


def test_labeled_fault_injection_dq_rules():
    """Tiêm lỗi giả lập có nhãn đủ 5 nhóm lỗi DQ-01..DQ-05 trên cùng 1 batch 7 dòng (1 sạch + 6 lỗi)."""
    base_ts = int(datetime(2025, 4, 3, 2, 30, tzinfo=timezone.utc).timestamp())  # 09:30 VN (Thứ 5)
    ts_sun = int(datetime(2025, 4, 6, 2, 30, tzinfo=timezone.utc).timestamp())   # Chủ nhật (DQ-05)

    payload = {
        "t": [base_ts, base_ts + 60, base_ts + 120, base_ts + 180, base_ts + 240, base_ts, ts_sun],
        "o": [100.0, None, 0.0, 100.0, 100.0, 100.0, 100.0],
        "h": [102.0, 102.0, 102.0, 99.0, 102.0, 102.0, 102.0],
        "l": [99.0, 99.0, 99.0, 103.0, 99.0, 99.0, 99.0],
        "c": [101.0, 101.0, 101.0, 101.0, 101.0, 101.0, 101.0],
        "v": [500, 500, 500, 500, -10, 500, 500],
    }
    tr = get_transformer("microstructure_1m")
    df = tr.transform(
        payload,
        TransformContext(Path("inj.json"), "inj", "microstructure_1m", "vci", "VN30F1M", "E2_2025_04", "b_inj", segment="DERIV"),
    )
    # Bổ sung 1 dòng trùng khóa tự nhiên sau Transformer để kiểm thử trực tiếp rule DQ-04 trong validate_ohlcv
    df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
    res = validate_ohlcv(df, is_intraday_1m=True)
    assert res.summary["valid"] == 1
    assert res.summary["quarantined"] == 6
    all_codes = " ".join(res.quarantine_df["dq_error_code"].tolist())
    for expected_code in [
        "DQ01_NULL_REQUIRED",
        "DQ02_INVALID_PRICE_VOL",
        "DQ03_OHLC_INCONSISTENT",
        "DQ04_DUPLICATE_KEY",
        "DQ05_OUT_OF_SESSION",
    ]:
        assert expected_code in all_codes, f"Không bắt được nhãn lỗi tiêm vào: {expected_code}"


def test_week4_ablation_and_sensitivity_artifacts():
    required_files = [
        "ews_klr_weights_e1.csv",
        "ablation_study_summary.csv",
        "shock_lead_time_analysis.csv",
        "sensitivity_1m_vs_5m.csv",
        "nonparametric_tests.csv",
        "ews_ablation_report.md",
        "ews_ablation_comparison.png",
        "ews_3shocks_timeline.png",
        "ews_sensitivity_1m_vs_5m.png",
    ]
    for fn in required_files:
        p = W4_DIR / fn
        assert p.exists() and p.stat().st_size > 0, f"Thiếu sản phẩm Tuần 4: {p}"

    sens = pd.read_csv(W4_DIR / "sensitivity_1m_vs_5m.csv")
    assert set(sens["timeframe"].unique()) == {"1m", "5m"}
    assert set(sens["model"].unique()) == {"Baseline_VaR_Vol", "M1_Micro_1m", "M2_Full_4Layer"}


def test_week4_de_benchmark_artifacts_and_equivalence():
    res_p = W4_DIR / "benchmark_de_results.csv"
    stor_p = W4_DIR / "benchmark_storage_footprint.csv"
    rep_p = W4_DIR / "benchmark_de_report.md"
    png_p = W4_DIR / "benchmark_de_comparison.png"
    for p in (res_p, stor_p, rep_p, png_p):
        assert p.exists() and p.stat().st_size > 0, f"Thiếu sản phẩm Benchmark DE: {p}"

    res = pd.read_csv(res_p)
    assert len(res) == 4
    assert res["exact_match"].all(), "Kết quả DuckDB và Pandas không khớp nhau!"
    assert (res["speedup_x"] > 1.0).all(), "DuckDB phải nhanh hơn Pandas trên toàn bộ S1–S4"

    stor = pd.read_csv(stor_p)
    tot = stor[stor["table_name"] == "TOTAL_4_TABLES"].iloc[0]
    assert tot["disk_saving_pct"] > 50.0, "Parquet ZSTD phải tiết kiệm >50% dung lượng so với CSV"

    scale_csv = W4_DIR / "benchmark_de_scaling.csv"
    scale_png = W4_DIR / "benchmark_de_scaling.png"
    assert scale_csv.exists() and scale_png.exists(), "Thiếu kết quả kiểm thử tăng tải 1x..10x"
    sc = pd.read_csv(scale_csv)
    assert len(sc) == 4 and sc["exact_match"].all()
    assert (sc["speedup_x"] > 1.0).all()
    assert sc["n_rows"].max() > 4_000_000
