"""
eda_layer1_3_macro_sector.py - EDA chuyên sâu Tầng 1 (Vĩ mô) & Tầng 3 (8 Ngành ICB)
Cơ sở lý thuyết:
  - Tầng 1 (Rey, 2015; Chen, Roll & Ross, 1986): Chu kỳ Tài chính Toàn cầu (VIX, DXY, USD/VND)
    và kiểm định tác động trễ T-1 lên rủi ro đuôi & biến động VN-Index (Mann-Whitney U).
  - Tầng 3 (Kritzman, Li, Page & Rigobon, 2011): Absorption Ratio (PCA cuốn chiếu 60 phiên,
    n=2 trên 8 chỉ số ngành HOSE) và độ lan truyền/phân hóa ngành trong 3 cú sốc.

Đầu ra:
  - 05. Benchmark và Báo cáo/eda_layer1_3_macro_sector_report.md
  - 05. Benchmark và Báo cáo/eda_layer3_sector_summary.csv
  - 05. Benchmark và Báo cáo/eda_layer1_macro_regime.png
  - 05. Benchmark và Báo cáo/eda_layer3_sector_ar.png
"""
from __future__ import annotations

import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ETL_DIR = Path(__file__).resolve().parents[2]
if str(ETL_DIR) not in sys.path:
    sys.path.insert(0, str(ETL_DIR))

from src.config_loader import load_config
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader


def compute_absorption_ratio(ret_matrix: pd.DataFrame, window: int = 60, n_comp: int = 2) -> pd.Series:
    """
    Absorption Ratio (Kritzman et al., 2011):
      AR_t = sum(top n_comp eigenvalues of Cov(R_{t-w+1:t})) / trace(Cov(R_{t-w+1:t}))
    Tính thuần từ cửa sổ quá khứ (không look-ahead).
    """
    vals = ret_matrix.to_numpy(dtype=float)
    ar = np.full(len(ret_matrix), np.nan)
    for i in range(window - 1, len(ret_matrix)):
        sub = vals[i - window + 1 : i + 1]
        if np.isnan(sub).any():
            continue
        cov = np.cov(sub, rowvar=False)
        eigvals = np.linalg.eigvalsh(cov)
        total_var = float(np.sum(eigvals))
        if total_var > 0:
            ar[i] = float(np.sum(eigvals[-n_comp:]) / total_var)
    return pd.Series(ar, index=ret_matrix.index, name="absorption_ratio")


def run_eda_l1_l3(config_path: str | Path = ETL_DIR / "config" / "pipeline_config.yaml") -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    cfg = load_config(config_path)
    loader = ParquetLakehouseLoader(cfg.paths.staging_dir, cfg.paths.mart_dir, cfg.paths.quarantine_dir)
    w2 = cfg.paths.report_dir / "02. Tuần 2 - Đối soát và EDA 4 tầng"
    md_dir, csv_dir, png_dir = w2 / "02. Báo cáo EDA", w2 / "03. Bảng số liệu CSV", w2 / "04. Biểu đồ PNG"
    for d in (md_dir, csv_dir, png_dir):
        d.mkdir(parents=True, exist_ok=True)

    df_macro = loader.read_staging("macro")
    df_market = loader.read_staging("market", source="dnse")
    df_sector = loader.read_staging("sector", source="vci")

    for d in (df_macro, df_market, df_sector):
        d["trade_date"] = pd.to_datetime(d["trade_date"])

    # ================= TẦNG 1: VĨ MÔ TRỄ T-1 -> VN-INDEX =================
    vni = df_market[df_market["symbol"] == "VNINDEX"].sort_values("trade_date")[["trade_date", "close_price"]].copy()
    vni["vni_ret"] = np.log(vni["close_price"] / vni["close_price"].shift(1))
    vni["vni_abs_ret_pct"] = vni["vni_ret"].abs() * 100.0
    vni["vni_ret_pct"] = vni["vni_ret"] * 100.0

    macro_piv = df_macro.pivot(index="trade_date", columns="symbol", values="close_price").sort_index()
    # Forward-fill ngày nghỉ chéo (US vs VN) chỉ dùng giá trị đã biết trước đó
    all_dates = pd.date_range(macro_piv.index.min(), max(macro_piv.index.max(), vni["trade_date"].max()), freq="D")
    macro_daily = macro_piv.reindex(all_dates).ffill()
    # Áp quy tắc chống rò rỉ: ghép T-1 (giá trị cuối ngày trước ngày giao dịch T của VN)
    macro_lag1 = macro_daily.shift(1).reindex(vni["trade_date"]).reset_index()
    macro_lag1.columns = ["trade_date"] + [f"{c}_lag1" for c in macro_piv.columns]

    m1 = vni.merge(macro_lag1, on="trade_date", how="left").dropna(subset=["vni_ret"]).copy()
    for c in ["USDVND", "DXY", "VIX"]:
        col = f"{c}_lag1"
        m1[f"{c}_z60_lag1"] = (m1[col] - m1[col].rolling(60, min_periods=20).mean()) / m1[col].rolling(60, min_periods=20).std()
        m1[f"{c}_chg5d_lag1"] = m1[col].pct_change(5) * 100.0

    # Định nghĩa chế độ áp lực vĩ mô T-1 (thuần quá khứ): VIX_lag1 >= 20 hoặc USDVND_z60_lag1 >= 1.5 hoặc DXY_z60_lag1 >= 1.5
    m1_valid = m1.dropna(subset=["USDVND_z60_lag1", "DXY_z60_lag1", "VIX_lag1"]).copy()
    m1_valid["macro_stress_t1"] = (
        (m1_valid["VIX_lag1"] >= 20.0)
        | (m1_valid["USDVND_z60_lag1"] >= 1.5)
        | (m1_valid["DXY_z60_lag1"] >= 1.5)
    )

    stress_g = m1_valid[m1_valid["macro_stress_t1"]]
    calm_g = m1_valid[~m1_valid["macro_stress_t1"]]
    u_vol, p_vol = stats.mannwhitneyu(stress_g["vni_abs_ret_pct"], calm_g["vni_abs_ret_pct"], alternative="greater")

    # Trạng thái vĩ mô T-1 ngay trước 3 ngày cú sốc
    macro_shock_rows = []
    for ev in cfg.events:
        row = m1[m1["trade_date"] == pd.to_datetime(ev.shock_date)]
        if not row.empty:
            r = row.iloc[0]
            macro_shock_rows.append({
                "event_id": ev.id,
                "shock_date": ev.shock_date,
                "vni_ret_pct": round(float(r["vni_ret_pct"]), 2),
                "USDVND_lag1": round(float(r["USDVND_lag1"]), 1),
                "USDVND_z60_lag1": round(float(r["USDVND_z60_lag1"]), 2),
                "DXY_lag1": round(float(r["DXY_lag1"]), 2),
                "DXY_z60_lag1": round(float(r["DXY_z60_lag1"]), 2),
                "VIX_lag1": round(float(r["VIX_lag1"]), 2),
                "VIX_z60_lag1": round(float(r["VIX_z60_lag1"]), 2),
                "macro_stress_flag_T1": bool(
                    (r["VIX_lag1"] >= 20.0) or (r["USDVND_z60_lag1"] >= 1.5) or (r["DXY_z60_lag1"] >= 1.5)
                ),
            })
    macro_shock_df = pd.DataFrame(macro_shock_rows)

    # ================= TẦNG 3: 8 NGÀNH ICB & ABSORPTION RATIO (KRITZMAN 2011) =================
    sec_piv = df_sector.pivot(index="trade_date", columns="symbol", values="close_price").sort_index()
    sec_ret = np.log(sec_piv / sec_piv.shift(1)).dropna()
    vni_s = vni.set_index("trade_date")["vni_ret"]
    common_idx = sec_ret.index.intersection(vni_s.index)
    sec_ret_c = sec_ret.loc[common_idx]
    vni_c = vni_s.loc[common_idx]

    ar_60 = compute_absorption_ratio(sec_ret_c, window=cfg.sector.ar_rolling_window_days, n_comp=cfg.sector.ar_n_components)
    # Standardized shift Delta AR (Kritzman et al., 2011): (AR_15d_avg - AR_60d_avg) / AR_60d_std
    ar_delta = (ar_60.rolling(15).mean() - ar_60.rolling(60).mean()) / ar_60.rolling(60).std()
    sectors_down2 = (sec_ret_c <= -0.02).sum(axis=1)

    sec_name_map = {s.symbol: s.name for s in cfg.sector.indices}
    sec_rows = []
    vni_var = float(vni_c.var())
    for sym in sec_ret_c.columns:
        r = sec_ret_c[sym]
        p = sec_piv.loc[common_idx, sym]
        dd = (p / p.cummax() - 1.0) * 100.0
        beta = float(np.cov(r, vni_c)[0, 1] / vni_var) if vni_var > 0 else np.nan
        row = {
            "sector_index": sym,
            "sector_name": sec_name_map.get(sym, sym),
            "ann_vol_pct": round(float(r.std() * np.sqrt(250) * 100.0), 2),
            "beta_vs_vni": round(beta, 2),
            "var95_pct": round(float(np.percentile(r, 5) * 100.0), 2),
            "max_dd_pct": round(float(dd.min()), 2),
        }
        for ev in cfg.events:
            d = pd.to_datetime(ev.shock_date)
            row[f"ret_{ev.id}_pct"] = round(float(r.loc[d] * 100.0), 2) if d in r.index else np.nan
        sec_rows.append(row)
    sec_df = pd.DataFrame(sec_rows).sort_values("beta_vs_vni", ascending=False)
    sec_df.to_csv(csv_dir / "eda_layer3_sector_summary.csv", index=False, encoding="utf-8-sig")

    # Kiểm tra Absorption Ratio (T-1) và số ngành giảm > 2% trong 3 sự kiện
    ar_shock_rows = []
    for ev in cfg.events:
        d = pd.to_datetime(ev.shock_date)
        pos = sec_ret_c.index.get_loc(d)
        prev_d = sec_ret_c.index[pos - 1]
        ar_shock_rows.append({
            "event_id": ev.id,
            "shock_date": ev.shock_date,
            "AR_T_minus_1": round(float(ar_60.loc[prev_d]), 4),
            "AR_on_shock": round(float(ar_60.loc[d]), 4),
            "AR_shift_T_minus_1": round(float(ar_delta.loc[prev_d]), 2) if pd.notna(ar_delta.loc[prev_d]) else np.nan,
            "sectors_down_gt2pct_on_shock": int(sectors_down2.loc[d]),
            "worst_sector": str(sec_ret_c.loc[d].idxmin()),
            "worst_sector_ret_pct": round(float(sec_ret_c.loc[d].min() * 100.0), 2),
        })
    ar_shock_df = pd.DataFrame(ar_shock_rows)

    # ================= BIỂU ĐỒ TẦNG 1: VĨ MÔ & CHẾ ĐỘ RỦI RO T-1 =================
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 6.8), gridspec_kw={"width_ratios": [1.6, 1]})
    ax_fx = axes[0, 0]
    ax_fx.plot(m1["trade_date"], m1["USDVND_lag1"], color="#1E3A5F", linewidth=1.3, label="USD/VND (T-1)")
    ax_fx.set_ylabel("USD/VND", color="#1E3A5F")
    ax_fx2 = ax_fx.twinx()
    ax_fx2.plot(m1["trade_date"], m1["DXY_lag1"], color="#0F766E", linewidth=1.1, alpha=0.8, label="DXY (T-1)")
    ax_fx2.set_ylabel("DXY", color="#0F766E")
    for ev in cfg.events:
        ax_fx.axvline(pd.to_datetime(ev.shock_date), color="#DC2626", linestyle="--", linewidth=1.0, alpha=0.8)
    ax_fx.set_title("Tầng 1: Diễn biến Tỷ giá USD/VND & Chỉ số DXY (trễ T-1, 2023–2025)", fontsize=10.5, fontweight="bold")
    ax_fx.grid(alpha=0.25)

    ax_vix = axes[1, 0]
    ax_vix.plot(m1["trade_date"], m1["VIX_lag1"], color="#D97706", linewidth=1.2, label="CBOE VIX (T-1)")
    ax_vix.axhline(20.0, color="#64748B", linestyle="--", linewidth=1.0, label="Ngưỡng VIX = 20")
    for ev in cfg.events:
        ax_vix.axvline(pd.to_datetime(ev.shock_date), color="#DC2626", linestyle="--", linewidth=1.0, alpha=0.8)
    ax_vix.set_title("Chỉ số biến động toàn cầu CBOE VIX (trễ T-1)", fontsize=10.5, fontweight="bold")
    ax_vix.set_ylabel("VIX")
    ax_vix.legend(fontsize=8.5, loc="upper left")
    ax_vix.grid(alpha=0.25)

    # Boxplot |r_VNINDEX| dưới 2 chế độ Vĩ mô T-1
    ax_box = axes[0, 1]
    ax_box.boxplot(
        [calm_g["vni_abs_ret_pct"], stress_g["vni_abs_ret_pct"]],
        tick_labels=[f"Vĩ mô bình ổn\n(n={len(calm_g)})", f"Áp lực vĩ mô T-1\n(n={len(stress_g)})"],
        showfliers=False,
        patch_artist=True,
        boxprops={"facecolor": "#DBEAFE", "color": "#1E3A5F"},
        medianprops={"color": "#DC2626", "linewidth": 1.8},
    )
    ax_box.set_title(f"Biến động |r| VN-Index ngày T theo Vĩ mô T-1\n(Mann-Whitney p = {p_vol:.2e})", fontsize=10, fontweight="bold")
    ax_box.set_ylabel("|Lợi suất ngày VN-Index| (%)")
    ax_box.grid(alpha=0.25)

    # Tỷ lệ phiên giảm sâu <= -2% dưới 2 chế độ Vĩ mô T-1
    ax_bar = axes[1, 1]
    p_tail_calm = float((calm_g["vni_ret_pct"] <= -2.0).mean() * 100.0)
    p_tail_stress = float((stress_g["vni_ret_pct"] <= -2.0).mean() * 100.0)
    bars = ax_bar.bar(["Vĩ mô bình ổn\n(T-1)", "Áp lực vĩ mô\n(T-1)"], [p_tail_calm, p_tail_stress], color=["#3B82F6", "#DC2626"], width=0.5)
    for b in bars:
        h = b.get_height()
        ax_bar.text(b.get_x() + b.get_width() / 2, h + 0.15, f"{h:.2f}%", ha="center", va="bottom", fontweight="bold", fontsize=9.5)
    ax_bar.set_title("Xác suất xuất hiện phiên giảm sâu <= -2% ngày T", fontsize=10, fontweight="bold")
    ax_bar.set_ylabel("Tỷ lệ phiên (%)")
    ax_bar.set_ylim(0, max(p_tail_calm, p_tail_stress) * 1.35 + 0.5)
    ax_bar.grid(alpha=0.25, axis="y")

    plt.tight_layout()
    fig.savefig(png_dir / "eda_layer1_macro_regime.png", dpi=150)
    plt.close(fig)

    # ================= BIỂU ĐỒ TẦNG 3: ABSORPTION RATIO & 8 NGÀNH TRONG 3 CÚ SỐC =================
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 4.9), gridspec_kw={"width_ratios": [1.35, 1]})
    ar_valid = ar_60.dropna()
    ax1.plot(ar_valid.index, ar_valid.values, color="#0F766E", linewidth=1.4, label="Absorption Ratio (PCA 60 phiên, n=2/8 ngành)")
    ax1.axhline(float(ar_valid.quantile(0.80)), color="#D97706", linestyle="--", linewidth=1.0, label=f"Phân vị P80 ({ar_valid.quantile(0.80):.3f})")
    ax1.set_ylabel("Absorption Ratio (0–1)", color="#0F766E")
    ax1b = ax1.twinx()
    ax1b.plot(vni["trade_date"], vni["close_price"], color="#1E3A5F", alpha=0.45, linewidth=1.1, label="VN-Index")
    ax1b.set_ylabel("VN-Index (điểm)", color="#1E3A5F")
    for ev in cfg.events:
        ax1.axvline(pd.to_datetime(ev.shock_date), color="#DC2626", linestyle="--", linewidth=1.1, alpha=0.85)
    ax1.set_title("Tầng 3: Tỷ số hấp thụ liên ngành (Absorption Ratio – Kritzman 2011)\n& Diễn biến VN-Index (2023–2025)", fontsize=10.5, fontweight="bold")
    ax1.legend(loc="lower left", fontsize=8.5)
    ax1.grid(alpha=0.25)

    # Grouped bar: Mức giảm 8 ngành trong 3 ngày cú sốc
    secs = sec_df["sector_index"].tolist()
    x = np.arange(len(secs))
    w = 0.26
    ax2.bar(x - w, sec_df["ret_E1_2024_04_pct"], width=w, color="#F59E0B", label="SK1: 15/04/2024 (Tỷ giá)")
    ax2.bar(x, sec_df["ret_E2_2025_04_pct"], width=w, color="#DC2626", label="SK2: 03/04/2025 (Thuế quan)")
    ax2.bar(x + w, sec_df["ret_E3_2025_10_pct"], width=w, color="#1E3A5F", label="SK3: 20/10/2025 (Margin)")
    ax2.axhline(-2.0, color="#64748B", linestyle=":", linewidth=0.9)
    ax2.set_xticks(x)
    ax2.set_xticklabels(secs, rotation=30, ha="right", fontsize=8.5)
    ax2.set_ylabel("Tỷ suất sinh lợi ngày cú sốc (%)")
    ax2.set_title("Mức độ tổn thương & đồng pha của 8 ngành HOSE trong 3 cú sốc", fontsize=10.5, fontweight="bold")
    ax2.legend(fontsize=8, loc="lower left")
    ax2.grid(alpha=0.25, axis="y")

    plt.tight_layout()
    fig.savefig(png_dir / "eda_layer3_sector_ar.png", dpi=150)
    plt.close(fig)

    # ================= XUẤT BÁO CÁO MARKDOWN =================
    md = [
        "# BÁO CÁO EDA CHUYÊN SÂU TẦNG 1 (VĨ MÔ) & TẦNG 3 (8 NGÀNH ICB – ABSORPTION RATIO)",
        "",
        "## 1. Tầng 1 – Chế độ áp lực Vĩ mô trễ `T-1` (*Rey, 2015; Chen, Roll & Ross, 1986*)",
        f"- **So sánh chế độ Vĩ mô `T-1` (`n_stress = {len(stress_g)}` phiên vs `n_calm = {len(calm_g)}` phiên):**",
        f"  - Biến động trung vị `|r_VNINDEX|` ngày `T`: Áp lực vĩ mô `T-1` = **`{stress_g['vni_abs_ret_pct'].median():.2f}%`** vs Bình ổn = **`{calm_g['vni_abs_ret_pct'].median():.2f}%`** (*Mann–Whitney U `p = {p_vol:.3e}`*).",
        f"  - Xác suất xảy ra phiên giảm sâu `<= -2%` ngày `T`: Áp lực vĩ mô `T-1` = **`{p_tail_stress:.2f}%`** vs Bình ổn = **`{p_tail_calm:.2f}%`** (**gấp `{p_tail_stress / max(p_tail_calm, 0.01):.2f}x`**!).",
        "",
        "### Trạng thái Vĩ mô trễ `T-1` ngay trước giờ mở cửa 3 ngày cú sốc:",
        "",
        macro_shock_df.to_markdown(index=False),
        "",
        "## 2. Tầng 3 – Đặc trưng rủi ro & mức giảm 8 Ngành HOSE (*Kritzman et al., 2011*)",
        "",
        sec_df.to_markdown(index=False),
        "",
        "### Diễn biến *Absorption Ratio* (PCA 60 phiên, `n=2/8`) & độ lan truyền ngành tại 3 cú sốc:",
        "",
        ar_shock_df.to_markdown(index=False),
        "",
        f"- Trung bình *Absorption Ratio* toàn giai đoạn 2023–2025 = **`{ar_valid.mean():.3f}`** (dao động `{ar_valid.min():.3f}` → `{ar_valid.max():.3f}`; phân vị P80 = `{ar_valid.quantile(0.80):.3f}`).",
        "",
        "## 3. Biểu đồ đính kèm",
        "- `eda_layer1_macro_regime.png`: Tỷ giá USD/VND, DXY, VIX (`T-1`) và tác động lên rủi ro đuôi `VN-Index` ngày `T`.",
        "- `eda_layer3_sector_ar.png`: *Absorption Ratio* 8 ngành HOSE & so sánh mức giảm 8 ngành trong 3 cú sốc.",
    ]
    (md_dir / "eda_layer1_3_macro_sector_report.md").write_text("\n".join(md), encoding="utf-8")
    print(f"Layer 1 & 3 Deep EDA saved to: {md_dir / 'eda_layer1_3_macro_sector_report.md'}")
    print(f"\nMacro T-1 Stress vs Calm: tail<=-2% = {p_tail_stress:.2f}% vs {p_tail_calm:.2f}% | |r| med = {stress_g['vni_abs_ret_pct'].median():.2f}% vs {calm_g['vni_abs_ret_pct'].median():.2f}% (p={p_vol:.3e})")
    print("\n=== MACRO T-1 BEFORE 3 SHOCKS ===")
    print(macro_shock_df.to_string(index=False))
    print("\n=== 8 SECTORS SUMMARY ===")
    print(sec_df.to_string(index=False))
    print("\n=== ABSORPTION RATIO AT 3 SHOCKS ===")
    print(ar_shock_df.to_string(index=False))


if __name__ == "__main__":
    run_eda_l1_l3()
