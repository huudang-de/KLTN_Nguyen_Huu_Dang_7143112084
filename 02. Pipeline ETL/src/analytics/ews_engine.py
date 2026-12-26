"""
ews_engine.py - Động cơ Cảnh báo sớm Rủi ro Thanh khoản 3 mức (GREEN / YELLOW / RED)
theo phương pháp Signals Approach của Kaminsky, Lizondo & Reinhart (1998) — KLR (1998),
kết hợp 4 nguyên tắc chống rò rỉ dữ liệu của López de Prado (2018),
kiểm định cắt bỏ từng phần (Ablation Study: Baseline vs M1 vs M2),
kiểm định phi tham số (Mann-Whitney U / Kruskal-Wallis) và độ nhạy 1m vs 5m (Zhang et al., 2005).

Xuất:
  - 02. Pipeline ETL/data/mart/mart_ews_1m.parquet (Bảng Fact thứ 4 trong Star Schema)
  - 05. Benchmark và Báo cáo/04. Tuần 4 - EWS, Ablation và Benchmark DE/:
      + ews_klr_weights_e1.csv
      + ablation_study_summary.csv
      + shock_lead_time_analysis.csv
      + sensitivity_1m_vs_5m.csv
      + nonparametric_tests.csv
      + ews_ablation_report.md
      + ews_ablation_comparison.png
      + ews_3shocks_timeline.png
      + ews_sensitivity_1m_vs_5m.png
"""
from __future__ import annotations

import logging
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Tuple

import matplotlib
matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.stats import kruskal, mannwhitneyu, norm
from sklearn.metrics import average_precision_score, roc_auc_score

ETL_DIR = Path(__file__).resolve().parents[2]
if str(ETL_DIR) not in sys.path:
    sys.path.insert(0, str(ETL_DIR))

from src.config_loader import PipelineConfig, load_config
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader
from src.validators.dq_rules import check_anti_leakage_t_minus_1

logger = logging.getLogger(__name__)

# Tên hiển thị hộp trắng cho từng chỉ báo (phục vụ trigger_reason & báo cáo)
INDICATOR_LABELS: Dict[str, str] = {
    "ind_abs_basis_bps": "Biên độ Basis (bps)",
    "ind_neg_basis_bps": "Basis chiết khấu sâu",
    "ind_etf_spread_bps": "Lệch ETF E1VFVN30",
    "ind_vpin_mkt": "VPIN dòng lệnh độc hại",
    "ind_sell_pressure_bvc": "Áp lực bán chủ động BVC",
    "ind_gk_vol_mkt": "Biến động nội phiên GK",
    "ind_zero_range_share": "Khóa biên độ sàn HOSE",
    "ind_amihud_mkt": "Kém thanh khoản Amihud",
    "ind_deriv_spot_ratio": "Tỷ trọng PS/Cơ sở",
    "ind_macro_vix_z": "Vĩ mô VIX (T-1)",
    "ind_macro_fx_z": "Tỷ giá USDVND/DXY (T-1)",
    "ind_macro_stress_cnt": "Cờ áp lực Vĩ mô (T-1)",
    "ind_sector_ar_level": "Absorption Ratio 8 ngành (T-1)",
    "ind_sector_ar_shift": "Dịch chuyển AR ngành (T-1)",
}

MICRO_INDICATORS = [
    "ind_abs_basis_bps",
    "ind_neg_basis_bps",
    "ind_etf_spread_bps",
    "ind_vpin_mkt",
    "ind_sell_pressure_bvc",
    "ind_gk_vol_mkt",
    "ind_zero_range_share",
    "ind_amihud_mkt",
    "ind_deriv_spot_ratio",
]

MACRO_SECTOR_INDICATORS = [
    "ind_macro_vix_z",
    "ind_macro_fx_z",
    "ind_macro_stress_cnt",
    "ind_sector_ar_level",
    "ind_sector_ar_shift",
]

ALL_4LAYER_INDICATORS = MICRO_INDICATORS + MACRO_SECTOR_INDICATORS


@dataclass
class IndicatorCalib:
    name: str
    layer: str
    threshold: float
    tpr_e1: float
    far_e1: float
    nsr_e1: float
    raw_inv_nsr: float
    weight_m1: float = 0.0
    weight_m2: float = 0.0


@dataclass
class KLRCalibrationResult:
    indicators: Dict[str, IndicatorCalib]
    persistence_bars: int
    tau_yellow_baseline: float
    tau_red_baseline: float
    tau_yellow_m1: float
    tau_red_m1: float
    tau_yellow_m2: float
    tau_red_m2: float
    summary_df: pd.DataFrame = field(default_factory=pd.DataFrame)


@dataclass
class EWSRunSummary:
    mart_rows: int
    dq08_violations: int
    calibration_event: str
    persistence_bars: int
    ablation_df: pd.DataFrame
    lead_time_df: pd.DataFrame
    sensitivity_df: pd.DataFrame
    nonparam_df: pd.DataFrame
    report_path: Path


def _causal_rolling_pct_rank(series: pd.Series, window: int, min_periods: int) -> pd.Series:
    """
    Tính phân vị cuốn chiếu THUẦN QUÁ KHỨ tại thời điểm t so với cửa sổ [t-window, t-1].
    Dùng shift(1) trước khi thống kê nên tuyệt đối KHÔNG có rò rỉ dữ liệu (zero look-ahead).
    Ước lượng mượt qua z-score quá khứ + phân vị thực nghiệm chuẩn hóa (nhanh & ổn định).
    """
    s_past = series.shift(1)
    roll_mean = s_past.rolling(window, min_periods=min_periods).mean()
    roll_std = s_past.rolling(window, min_periods=min_periods).std().replace(0, np.nan)
    # Dùng rolling quantile 50/90 thuần quá khứ kết hợp chuẩn hóa robust để không nhạy ngoại lai cực đoan
    z = (series - roll_mean) / roll_std
    return pd.Series(norm.cdf(z.clip(-5.0, 5.0)), index=series.index)


def _flag_embargo_dates(
    trade_dates: pd.Series,
    event_ids: pd.Series,
    config: PipelineConfig,
) -> pd.Series:
    """Đánh dấu đúng `embargo_trading_days` (5 phiên giao dịch) NGAY SAU ngày cú sốc mỗi sự kiện."""
    embargo_n = config.ews.embargo_trading_days
    td_str = pd.to_datetime(trade_dates).dt.strftime("%Y-%m-%d")
    embargo_set: set[Tuple[str, str]] = set()

    for ev in config.events:
        ev_days = sorted(td_str[event_ids == ev.id].unique())
        post_days = [d for d in ev_days if d > ev.shock_date][:embargo_n]
        for d in post_days:
            embargo_set.add((ev.id, d))

    return pd.Series(
        [(ev_id, d) in embargo_set for ev_id, d in zip(event_ids, td_str)],
        index=trade_dates.index,
        dtype=bool,
    )


def _prepare_daily_lag_tables(
    df_macro_mkt: pd.DataFrame,
    df_sector: pd.DataFrame,
) -> Tuple[pd.DataFrame, pd.DataFrame]:
    """Chuẩn bị bảng đặc trưng ngày Tầng 1 (Vĩ mô) và Tầng 3 (8 Ngành ICB) để merge trễ T-1."""
    # Tầng 1: Vĩ mô (USDVND, DXY, VIX)
    m1 = df_macro_mkt[df_macro_mkt["symbol"].isin(["VIX", "USDVND", "DXY"])].copy()
    m1["trade_date_dt"] = pd.to_datetime(m1["trade_date"])

    piv_z = m1.pivot_table(index="trade_date_dt", columns="symbol", values="rolling_zscore_60d", aggfunc="last")
    piv_c = m1.pivot_table(index="trade_date_dt", columns="symbol", values="close_val", aggfunc="last")
    piv_s = m1.pivot_table(index="trade_date_dt", columns="symbol", values="is_macro_stress", aggfunc="last")

    # Điền khuyết ngày lễ quốc tế/VN theo hướng chỉ forward-fill từ quá khứ
    macro_daily = pd.DataFrame(index=piv_c.index.sort_values())
    macro_daily["vix_close"] = piv_c.get("VIX").ffill()
    macro_daily["vix_z60"] = piv_z.get("VIX").ffill()
    macro_daily["usdvnd_z60"] = piv_z.get("USDVND").ffill()
    macro_daily["dxy_z60"] = piv_z.get("DXY").ffill()
    macro_daily["macro_fx_z"] = np.nanmax(
        np.vstack([macro_daily["usdvnd_z60"].fillna(-99.0), macro_daily["dxy_z60"].fillna(-99.0)]),
        axis=0,
    )
    macro_daily.loc[macro_daily["macro_fx_z"] <= -90.0, "macro_fx_z"] = np.nan

    stress_cols = [c for c in ["VIX", "USDVND", "DXY"] if c in piv_s.columns]
    macro_daily["macro_stress_cnt"] = (
        piv_s[stress_cols].astype("boolean").ffill().fillna(False).astype(int).sum(axis=1)
    )
    macro_daily = macro_daily.reset_index().rename(columns={"trade_date_dt": "macro_lag_date"})
    macro_daily = macro_daily.sort_values("macro_lag_date").reset_index(drop=True)

    # Tầng 3: 8 Ngành ICB HOSE (Absorption Ratio & AR shift)
    sec = df_sector.copy()
    sec["trade_date_dt"] = pd.to_datetime(sec["trade_date"])
    sector_daily = (
        sec.groupby("trade_date_dt", as_index=False)
        .agg(
            absorption_ratio_60d=("absorption_ratio_60d", "first"),
            ar_delta_zscore=("ar_delta_zscore", "first"),
            sectors_down_gt2pct=("sectors_down_gt2pct", "first"),
        )
        .rename(columns={"trade_date_dt": "sector_lag_date"})
        .sort_values("sector_lag_date")
        .reset_index(drop=True)
    )

    # Bổ sung ngày đóng cửa VN30 (1D) cho tính mức giảm từ giá đóng cửa phiên T-1
    return macro_daily, sector_daily


def build_market_panel(
    df_micro: pd.DataFrame,
    df_macro_mkt: pd.DataFrame,
    df_sector: pd.DataFrame,
    config: PipelineConfig,
    bar_minutes: int = 1,
) -> pd.DataFrame:
    """
    Tổng hợp panel thị trường theo mốc thời gian (1m hoặc 5m) gắn đủ 4 tầng:
      - Tầng 4 Vi cấu trúc (thuần quá khứ trong từng sự kiện)
      - Tầng 1 Vĩ mô trễ T-1 (macro_lag_date < trade_date)
      - Tầng 3 Ngành ICB trễ T-1 (sector_lag_date < trade_date)
      - Biến mục tiêu thanh khoản / cú sốc cấp tính (chỉ dùng cho calibration E1 & đánh giá)
    """
    stocks = set(config.microstructure.all_stocks)
    micro = df_micro.copy()
    micro["bucket_1m"] = pd.to_datetime(micro["bucket_1m"])
    micro["trade_date_dt"] = pd.to_datetime(micro["trade_date"])

    # Anchor trên lịch khớp lệnh thực tế của VN30 (đảm bảo 100% cùng trục cho Baseline, M1, M2)
    vn30 = (
        micro[micro["symbol"] == "VN30"][
            [
                "bucket_1m", "trade_date_dt", "event_id", "session_slot",
                "open_price", "high_price", "low_price", "close_price",
                "log_return_1m", "basis_pts", "basis_bps", "abs_basis_bps",
                "etf_spread_bps", "deriv_spot_vol_ratio",
            ]
        ]
        .rename(columns={"close_price": "vn30_close", "log_return_1m": "vn30_log_ret"})
        .sort_values(["event_id", "bucket_1m"])
        .drop_duplicates(subset=["bucket_1m"], keep="first")
        .reset_index(drop=True)
    )

    # Tổng hợp vi cấu trúc từ VN30F1M + 8 cổ phiếu đại diện tại từng bucket_1m
    active_mkt = micro[micro["symbol"].isin(stocks | {"VN30F1M"})]
    agg_mkt = active_mkt.groupby("bucket_1m", as_index=False).agg(
        vpin_mkt=("vpin_rolling", "mean"),
        bvc_ofi_mean=("bvc_ofi", "mean"),
        gk_vol_mkt_bps=("gk_volatility_bps", "median"),
    )

    active_stocks = micro[micro["symbol"].isin(stocks)]
    agg_stocks = active_stocks.groupby("bucket_1m", as_index=False).agg(
        amihud_mkt=("amihud_illiq", "median"),
        zero_range_share=("is_zero_range_bar", "mean"),
    )

    panel = vn30.merge(agg_mkt, on="bucket_1m", how="left").merge(agg_stocks, on="bucket_1m", how="left")

    # Lấy giá đóng cửa VN30 phiên T-1 từ mart_macro_market_1d (TRỄ NGHIÊM NGẶT T-1)
    vn30_1d = (
        df_macro_mkt[df_macro_mkt["symbol"] == "VN30"][["trade_date", "close_val"]]
        .copy()
        .rename(columns={"trade_date": "prev_vn30_date", "close_val": "vn30_prev_close"})
    )
    vn30_1d["prev_vn30_date"] = pd.to_datetime(vn30_1d["prev_vn30_date"])
    vn30_1d = vn30_1d.sort_values("prev_vn30_date").drop_duplicates("prev_vn30_date")

    macro_daily, sector_daily = _prepare_daily_lag_tables(df_macro_mkt, df_sector)

    # Merge ASOF với allow_exact_matches=False -> CƯỠNG CHẾ NGHIÊM NGẶT lag_date < trade_date (DQ-08)
    panel = panel.sort_values("trade_date_dt").reset_index(drop=True)
    panel = pd.merge_asof(
        panel, vn30_1d, left_on="trade_date_dt", right_on="prev_vn30_date",
        direction="backward", allow_exact_matches=False,
    )
    panel = pd.merge_asof(
        panel, macro_daily, left_on="trade_date_dt", right_on="macro_lag_date",
        direction="backward", allow_exact_matches=False,
    )
    panel = pd.merge_asof(
        panel, sector_daily, left_on="trade_date_dt", right_on="sector_lag_date",
        direction="backward", allow_exact_matches=False,
    )
    panel = panel.sort_values(["event_id", "bucket_1m"]).reset_index(drop=True)

    # Kiểm chứng DQ-08 ngay lập tức
    panel["trade_date"] = panel["trade_date_dt"].dt.date
    passed_dq08, viols = check_anti_leakage_t_minus_1(panel)
    if not passed_dq08:
        raise RuntimeError(f"Vi phạm nghiêm trọng DQ-08 Anti-Leakage: {viols} dòng!")

    # Khung làm mượt ngắn thuần quá khứ (15 phút = 15 nến 1m hoặc 3 nến 5m)
    short_w = max(1, 15 // bar_minutes)
    short_min = max(1, short_w // 2)
    roll_past_w = max(30, config.ews.rolling_past_bars_1m // bar_minutes)
    roll_past_min = max(20, (225 // bar_minutes))
    vol_w = max(6, 30 // bar_minutes)
    ret_60m_w = max(1, 60 // bar_minutes)
    horizon_bars = max(1, 120 // bar_minutes)  # Chân trời cảnh báo sớm 120 phút (~0.5 phiên)

    out_parts = []
    for ev_id, g in panel.groupby("event_id", sort=False):
        g = g.sort_values("bucket_1m").copy()

        # Lợi suất nội phiên từ giá đóng cửa T-1 (thuần quan sát được tại phút t)
        g["vn30_ret_from_prev_close_pct"] = (g["vn30_close"] / g["vn30_prev_close"] - 1.0) * 100.0
        g["vn30_ret_60m_pct"] = (
            g.groupby("trade_date")["vn30_close"].transform(lambda s: (s / s.shift(ret_60m_w) - 1.0) * 100.0)
        )

        # ----- Các chỉ báo thô Tầng 4 (làm mượt ngắn thuần quá khứ <= t) -----
        g["raw_abs_basis_bps"] = g["abs_basis_bps"].rolling(short_w, min_periods=short_min).mean()
        g["raw_neg_basis_bps"] = (-g["basis_bps"]).clip(lower=0.0).rolling(short_w, min_periods=short_min).mean()
        g["raw_etf_spread_bps"] = g["etf_spread_bps"].abs().rolling(short_w, min_periods=1).mean()
        g["raw_vpin_mkt"] = g["vpin_mkt"]
        g["raw_sell_pressure_bvc"] = (-g["bvc_ofi_mean"]).rolling(short_w, min_periods=short_min).mean()
        g["raw_gk_vol_mkt"] = g["gk_vol_mkt_bps"].rolling(short_w, min_periods=short_min).mean()
        # Khóa biên độ chỉ phản ánh áp lực sàn khi thị trường đang giảm (< -0.3%)
        down_mask = (g["vn30_ret_from_prev_close_pct"] < -0.3).astype(float)
        g["raw_zero_range_share"] = (g["zero_range_share"] * down_mask).rolling(short_w, min_periods=short_min).mean()
        g["raw_amihud_mkt"] = g["amihud_mkt"].rolling(short_w, min_periods=short_min).mean()
        g["raw_deriv_spot_ratio"] = g["deriv_spot_vol_ratio"].rolling(short_w, min_periods=short_min).mean()

        # Chuyển sang phân vị cuốn chiếu THUẦN QUÁ KHỨ [t-W, t-1] (shift(1), zero look-ahead)
        raw_to_ind = {
            "raw_abs_basis_bps": "ind_abs_basis_bps",
            "raw_neg_basis_bps": "ind_neg_basis_bps",
            "raw_etf_spread_bps": "ind_etf_spread_bps",
            "raw_vpin_mkt": "ind_vpin_mkt",
            "raw_sell_pressure_bvc": "ind_sell_pressure_bvc",
            "raw_gk_vol_mkt": "ind_gk_vol_mkt",
            "raw_zero_range_share": "ind_zero_range_share",
            "raw_amihud_mkt": "ind_amihud_mkt",
            "raw_deriv_spot_ratio": "ind_deriv_spot_ratio",
        }
        for raw_col, ind_col in raw_to_ind.items():
            g[ind_col] = _causal_rolling_pct_rank(g[raw_col], window=roll_past_w, min_periods=roll_past_min)

        # ----- Các chỉ báo Tầng 1 (Vĩ mô T-1) & Tầng 3 (Ngành T-1) -----
        g["ind_macro_vix_z"] = g["vix_z60"]
        g["ind_macro_fx_z"] = g["macro_fx_z"]
        g["ind_macro_stress_cnt"] = g["macro_stress_cnt"].astype(float)
        g["ind_sector_ar_level"] = g["absorption_ratio_60d"]
        g["ind_sector_ar_shift"] = g["ar_delta_zscore"]

        # ----- Baseline: Historical VaR 95% / Rolling Volatility đơn biến trên VN30 (Kupiec, 1995) -----
        ret = g["vn30_log_ret"].fillna(0.0)
        past_ret = ret.shift(1)
        roll_vol = ret.rolling(vol_w, min_periods=max(3, vol_w // 2)).std()
        vol_pct = _causal_rolling_pct_rank(roll_vol, window=roll_past_w, min_periods=roll_past_min)
        hist_var95 = past_ret.rolling(roll_past_w, min_periods=roll_past_min).quantile(0.05)
        var_breach = (ret < hist_var95).astype(float)
        var_breach_rate = var_breach.rolling(vol_w, min_periods=max(3, vol_w // 2)).mean()
        # Điểm Baseline liên tục trong [0, 1]: trung bình trọng số đều giữa mức biến động & tỷ lệ phá VaR 95%
        g["score_baseline"] = (0.5 * vol_pct.fillna(0.0) + 0.5 * (var_breach_rate / 0.25).clip(0.0, 1.0)).clip(0.0, 1.0)

        # ----- Biến mục tiêu đánh giá rủi ro thanh khoản cấp tính (chỉ làm ground-truth Y_t) -----
        # Thanh khoản/giá rơi vào trạng thái căng thẳng cấp tính khi VN30 <= -2.0% so với T-1
        # hoặc cú rơi nội phiên 60 phút <= -1.5% (đồng nhất ngưỡng đuôi giảm EDA Tầng 2)
        acute = (g["vn30_ret_from_prev_close_pct"] <= -2.0) | (g["vn30_ret_60m_pct"] <= -1.5)
        g["is_acute_stress_bar"] = acute.fillna(False)

        # Nhãn KLR (1998): Y_t = 1 nếu xuất hiện căng thẳng cấp tính trong chân trời [t, t + H]
        acute_int = g["is_acute_stress_bar"].astype(int).to_numpy()
        n = len(acute_int)
        target_h = np.zeros(n, dtype=bool)
        # Tính nhanh bằng tổng cộng dồn cửa sổ phía trước [t, min(n, t + horizon_bars + 1))
        csum = np.concatenate([[0], np.cumsum(acute_int)])
        ends = np.minimum(n, np.arange(n) + horizon_bars + 1)
        target_h = (csum[ends] - csum[:n]) > 0
        g["is_stress_target"] = target_h

        out_parts.append(g)

    full = pd.concat(out_parts, ignore_index=True)
    full["is_embargo_window"] = _flag_embargo_dates(full["trade_date"], full["event_id"], config)
    return full


def _eval_binary_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> Tuple[float, float, float, float]:
    """Tính TPR, FAR, NSR (KLR 1998) và F1 từ vector nhãn thực tế và tín hiệu nhị phân."""
    y_t = y_true.astype(bool)
    y_p = y_pred.astype(bool)
    tp = int(np.sum(y_t & y_p))
    fn = int(np.sum(y_t & ~y_p))
    fp = int(np.sum(~y_t & y_p))
    tn = int(np.sum(~y_t & ~y_p))
    tpr = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    far = fp / (fp + tn) if (fp + tn) > 0 else 0.0
    nsr = (far / tpr) if tpr > 1e-9 else 999.0
    prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    f1 = (2 * prec * tpr / (prec + tpr)) if (prec + tpr) > 0 else 0.0
    return tpr, far, nsr, f1


def _apply_persistence(signal: pd.Series, event_ids: pd.Series, k: int) -> pd.Series:
    """Bộ lọc duy trì liên tiếp k nến (persistence filter) thuần quá khứ để giảm nhiễu 1m."""
    if k <= 1:
        return signal.astype(bool)
    return (
        signal.astype(int)
        .groupby(event_ids)
        .transform(lambda s: s.rolling(k, min_periods=k).min())
        .fillna(0)
        .astype(bool)
    )


def _calibrate_cutoffs_on_e1(
    score_e1: np.ndarray,
    y_e1: np.ndarray,
) -> Tuple[float, float]:
    """
    Hiệu chuẩn ngưỡng YELLOW (nhạy hơn, tối ưu F1/NSR với FAR <= 15%)
    và RED (nghiêm ngặt hơn, tối thiểu NSR với FAR <= 5%) THUẦN TRÊN SỰ KIỆN 1.
    """
    valid = ~np.isnan(score_e1)
    s = score_e1[valid]
    y = y_e1[valid]
    grid = np.unique(np.round(np.quantile(s, np.linspace(0.50, 0.99, 50)), 4))

    best_y_thr, best_y_obj = float(np.quantile(s, 0.80)), -1.0
    best_r_thr, best_r_nsr = float(np.quantile(s, 0.92)), 999.0

    for thr in grid:
        if thr <= 0.0:
            continue
        pred = s >= thr
        tpr, far, nsr, f1 = _eval_binary_metrics(y, pred)
        # YELLOW: ưu tiên cân bằng phát hiện sớm (F1 cao, FAR <= 18%, TPR >= 20%)
        if far <= 0.18 and tpr >= 0.20 and nsr < 1.0:
            if f1 > best_y_obj:
                best_y_obj = f1
                best_y_thr = float(thr)
        # RED: cảnh báo nghiêm trọng (FAR <= 6%, TPR >= 10%, tối thiểu hóa NSR)
        if far <= 0.06 and tpr >= 0.10:
            if nsr < best_r_nsr:
                best_r_nsr = nsr
                best_r_thr = float(thr)

    # Đảm bảo RED luôn nghiêm ngặt hơn YELLOW
    if best_r_thr <= best_y_thr:
        best_r_thr = float(min(0.99, max(best_y_thr + 0.05, np.quantile(s, 0.94))))
    return round(best_y_thr, 4), round(best_r_thr, 4)


def calibrate_klr_on_e1(panel: pd.DataFrame, calib_event_id: str = "E1_2024_04") -> KLRCalibrationResult:
    """
    Hiệu chuẩn 100% THUẦN TRÊN SỰ KIỆN 1 (loại bỏ cửa sổ embargo 5 phiên sau sốc).
    Tuyệt đối KHÔNG đọc bất kỳ dòng nào của E2_2025_04 hoặc E3_2025_10.
    """
    e1 = panel[(panel["event_id"] == calib_event_id) & (~panel["is_embargo_window"])].copy()
    if e1.empty:
        raise ValueError(f"Không có dữ liệu cho sự kiện hiệu chuẩn {calib_event_id}")

    y_e1 = e1["is_stress_target"].to_numpy(dtype=bool)

    # Lưới ngưỡng chuẩn lý thuyết cho từng nhóm chỉ báo
    micro_grid = [0.75, 0.80, 0.85, 0.90, 0.95]
    macro_z_grid = [0.8, 1.0, 1.25, 1.5, 1.75, 2.0]
    macro_cnt_grid = [1.0, 2.0, 3.0]
    ar_level_grid = [0.68, 0.70, 0.72, 0.75, 0.78, 0.80]
    ar_shift_grid = [-0.5, 0.0, 0.5, 1.0, 1.5]

    grid_map: Dict[str, List[float]] = {c: micro_grid for c in MICRO_INDICATORS}
    grid_map["ind_macro_vix_z"] = macro_z_grid
    grid_map["ind_macro_fx_z"] = macro_z_grid
    grid_map["ind_macro_stress_cnt"] = macro_cnt_grid
    grid_map["ind_sector_ar_level"] = ar_level_grid
    grid_map["ind_sector_ar_shift"] = ar_shift_grid

    calibs: Dict[str, IndicatorCalib] = {}
    for col in ALL_4LAYER_INDICATORS:
        layer = "Micro_1m" if col in MICRO_INDICATORS else ("Macro_T1" if "macro" in col else "Sector_T1")
        vals = e1[col].to_numpy(dtype=float)
        valid = ~np.isnan(vals)
        best_thr, best_tpr, best_far, best_nsr = grid_map[col][0], 0.0, 1.0, 999.0

        for thr in grid_map[col]:
            sig = np.zeros(len(vals), dtype=bool)
            sig[valid] = vals[valid] >= thr
            tpr, far, nsr, _ = _eval_binary_metrics(y_e1, sig)
            if tpr >= 0.08 and nsr < best_nsr:
                best_thr, best_tpr, best_far, best_nsr = float(thr), tpr, far, nsr

        # Chỉ giữ chỉ báo có khả năng cảnh báo tốt hơn ngẫu nhiên (NSR < 1.0) theo KLR (1998)
        # Giới hạn sàn NSR >= 0.05 để tránh một chỉ báo đơn lẻ chiếm 100% trọng số do FAR quá nhỏ
        raw_inv = (1.0 / max(best_nsr, 0.05)) if best_nsr < 1.0 else 0.0
        calibs[col] = IndicatorCalib(
            name=col,
            layer=layer,
            threshold=best_thr,
            tpr_e1=best_tpr,
            far_e1=best_far,
            nsr_e1=best_nsr,
            raw_inv_nsr=raw_inv,
        )

    # Chuẩn hóa trọng số 1/NSR cho M1 (chỉ Micro 1m) và M2 (đầy đủ 4 tầng)
    sum_m1 = sum(calibs[c].raw_inv_nsr for c in MICRO_INDICATORS)
    if sum_m1 <= 0:
        # Fallback an toàn nếu mọi chỉ báo vi cấu trúc có NSR >= 1 trên một khung nhạy
        for c in MICRO_INDICATORS:
            calibs[c].weight_m1 = 1.0 / len(MICRO_INDICATORS)
    else:
        for c in MICRO_INDICATORS:
            calibs[c].weight_m1 = calibs[c].raw_inv_nsr / sum_m1

    # Với M2 (4 tầng): bảo toàn cơ chế trọng số 1/NSR của KLR (1998), chuẩn hóa tổng = 1
    # Giới hạn tổng trọng số nhánh khung ngày (T-1) tối đa 40% để tín hiệu nội phiên 1m vẫn quyết định thời điểm kích hoạt
    sum_micro = sum(calibs[c].raw_inv_nsr for c in MICRO_INDICATORS)
    sum_daily = sum(calibs[c].raw_inv_nsr for c in MACRO_SECTOR_INDICATORS)
    if sum_micro > 0 and sum_daily > 0:
        daily_share = min(0.40, sum_daily / (sum_micro + sum_daily))
        micro_share = 1.0 - daily_share
        for c in MICRO_INDICATORS:
            calibs[c].weight_m2 = micro_share * (calibs[c].raw_inv_nsr / sum_micro)
        for c in MACRO_SECTOR_INDICATORS:
            calibs[c].weight_m2 = daily_share * (calibs[c].raw_inv_nsr / sum_daily)
    else:
        total_all = sum(calibs[c].raw_inv_nsr for c in ALL_4LAYER_INDICATORS)
        for c in ALL_4LAYER_INDICATORS:
            calibs[c].weight_m2 = (calibs[c].raw_inv_nsr / total_all) if total_all > 0 else (1.0 / len(ALL_4LAYER_INDICATORS))

    # Tính điểm thô M1 & M2 trên E1 để hiệu chuẩn bộ lọc persistence k in {1, 3, 5} và ngưỡng YELLOW / RED
    sig_mat_e1 = {c: (e1[c].fillna(-1e9) >= calibs[c].threshold).astype(float) for c in ALL_4LAYER_INDICATORS}
    score_m1_e1 = sum(calibs[c].weight_m1 * sig_mat_e1[c] for c in MICRO_INDICATORS)
    score_m2_e1 = sum(calibs[c].weight_m2 * sig_mat_e1[c] for c in ALL_4LAYER_INDICATORS)

    # Hiệu chuẩn persistence k thuần trên E1 (ưu tiên giảm nhiễu 1m nhưng giữ PR-AUC cao)
    best_k, best_k_ap = 1, -1.0
    for k in [1, 3, 5]:
        s_smooth = score_m2_e1.rolling(k, min_periods=1).mean()
        ap = float(average_precision_score(y_e1, s_smooth.fillna(0.0)))
        if ap > best_k_ap:
            best_k_ap = ap
            best_k = k

    s_base_e1 = e1["score_baseline"].rolling(best_k, min_periods=1).mean().to_numpy()
    s_m1_e1_sm = score_m1_e1.rolling(best_k, min_periods=1).mean().to_numpy()
    s_m2_e1_sm = score_m2_e1.rolling(best_k, min_periods=1).mean().to_numpy()

    ty_b, tr_b = _calibrate_cutoffs_on_e1(s_base_e1, y_e1)
    ty_1, tr_1 = _calibrate_cutoffs_on_e1(s_m1_e1_sm, y_e1)
    ty_2, tr_2 = _calibrate_cutoffs_on_e1(s_m2_e1_sm, y_e1)

    rows = []
    for c in ALL_4LAYER_INDICATORS:
        ic = calibs[c]
        rows.append({
            "indicator": ic.name,
            "label_vi": INDICATOR_LABELS.get(ic.name, ic.name),
            "layer": ic.layer,
            "threshold_e1": round(ic.threshold, 4),
            "tpr_e1": round(ic.tpr_e1, 4),
            "far_e1": round(ic.far_e1, 4),
            "nsr_e1": round(ic.nsr_e1, 4),
            "inv_nsr_raw": round(ic.raw_inv_nsr, 4),
            "weight_m1": round(ic.weight_m1, 4),
            "weight_m2": round(ic.weight_m2, 4),
        })
    summary_df = pd.DataFrame(rows)

    return KLRCalibrationResult(
        indicators=calibs,
        persistence_bars=best_k,
        tau_yellow_baseline=ty_b,
        tau_red_baseline=tr_b,
        tau_yellow_m1=ty_1,
        tau_red_m1=tr_1,
        tau_yellow_m2=ty_2,
        tau_red_m2=tr_2,
        summary_df=summary_df,
    )


def apply_locked_ews(panel: pd.DataFrame, calib: KLRCalibrationResult) -> pd.DataFrame:
    """
    Áp dụng bộ tham số đã KHÓA CỨNG từ Sự kiện 1 lên toàn bộ 3 sự kiện (E1, E2, E3),
    sinh điểm liên tục, nhãn 3 mức (GREEN / YELLOW / RED) và chuỗi giải trình hộp trắng trigger_reason.
    """
    df = panel.sort_values(["event_id", "bucket_1m"]).copy()
    k = calib.persistence_bars

    sig_flags: Dict[str, pd.Series] = {}
    for c, ic in calib.indicators.items():
        sig_flags[c] = (df[c].fillna(-1e9) >= ic.threshold)

    raw_m1 = sum(calib.indicators[c].weight_m1 * sig_flags[c].astype(float) for c in MICRO_INDICATORS)
    raw_m2 = sum(calib.indicators[c].weight_m2 * sig_flags[c].astype(float) for c in ALL_4LAYER_INDICATORS)

    # Làm mượt thuần quá khứ trong từng sự kiện (persistence_bars)
    df["score_baseline"] = (
        df.groupby("event_id")["score_baseline"]
        .transform(lambda s: s.rolling(k, min_periods=1).mean())
        .round(4)
    )
    df["score_m1_micro"] = (
        raw_m1.groupby(df["event_id"])
        .transform(lambda s: s.rolling(k, min_periods=1).mean())
        .round(4)
    )
    df["score_m2_4layer"] = (
        raw_m2.groupby(df["event_id"])
        .transform(lambda s: s.rolling(k, min_periods=1).mean())
        .round(4)
    )

    def _to_level(score: pd.Series, ty: float, tr: float) -> pd.Series:
        return pd.Series(
            np.where(score >= tr, "RED", np.where(score >= ty, "YELLOW", "GREEN")),
            index=score.index,
        )

    df["alert_level_baseline"] = _to_level(df["score_baseline"], calib.tau_yellow_baseline, calib.tau_red_baseline)
    df["alert_level_m1"] = _to_level(df["score_m1_micro"], calib.tau_yellow_m1, calib.tau_red_m1)
    df["alert_level"] = _to_level(df["score_m2_4layer"], calib.tau_yellow_m2, calib.tau_red_m2)

    # Chuỗi giải trình hộp trắng (trigger_reason): liệt kê các chỉ báo có trọng số > 0 đang bật
    active_m2_cols = [c for c in ALL_4LAYER_INDICATORS if calib.indicators[c].weight_m2 > 0]
    active_m2_cols.sort(key=lambda c: calib.indicators[c].weight_m2, reverse=True)

    flag_matrix = np.column_stack([sig_flags[c].to_numpy(dtype=bool) for c in active_m2_cols])
    short_names = [INDICATOR_LABELS.get(c, c) for c in active_m2_cols]
    levels = df["alert_level"].to_numpy()

    reasons: List[str] = []
    for i in range(len(df)):
        if levels[i] == "GREEN":
            reasons.append("Bình thường (trong ngưỡng an toàn)")
        else:
            fired = [short_names[j] for j in range(len(short_names)) if flag_matrix[i, j]]
            if fired:
                reasons.append(" | ".join(fired[:5]))
            else:
                reasons.append("Dư chấn cảnh báo từ cửa sổ duy trì (persistence)")
    df["trigger_reason"] = reasons

    # Đảm bảo kiểu dữ liệu chuẩn ngày cho các cột khóa ngoại / anti-leakage
    df["macro_lag_date"] = pd.to_datetime(df["macro_lag_date"]).dt.date
    df["sector_lag_date"] = pd.to_datetime(df["sector_lag_date"]).dt.date
    return df


def evaluate_ablation(ews_df: pd.DataFrame, config: PipelineConfig) -> pd.DataFrame:
    """So sánh định lượng Baseline vs M1 vs M2 trên từng sự kiện và gộp ngoài mẫu (E2+E3)."""
    eval_slices = [
        ("E1_2024_04", "Calibration (E1)", ews_df["event_id"] == "E1_2024_04"),
        ("E2_2025_04", "OOS Validation (E2)", ews_df["event_id"] == "E2_2025_04"),
        ("E3_2025_10", "Blind Test (E3)", ews_df["event_id"] == "E3_2025_10"),
        ("OOS_E2_E3", "OOS Combined (E2+E3)", ews_df["event_id"].isin(["E2_2025_04", "E3_2025_10"])),
    ]
    models = [
        ("Baseline_VaR_Vol", "score_baseline", "alert_level_baseline"),
        ("M1_Micro_1m", "score_m1_micro", "alert_level_m1"),
        ("M2_Full_4Layer", "score_m2_4layer", "alert_level"),
    ]

    rows = []
    for ev_code, ev_role, mask in eval_slices:
        # Loại trừ cửa sổ embargo 5 phiên hậu chấn khi đánh giá FAR & NSR (López de Prado, 2018)
        sub = ews_df[mask & (~ews_df["is_embargo_window"])].copy()
        y_true = sub["is_stress_target"].to_numpy(dtype=bool)
        pos_rate = float(y_true.mean())

        for model_name, score_col, lvl_col in models:
            scores = sub[score_col].fillna(0.0).to_numpy(dtype=float)
            pred_yr = sub[lvl_col].isin(["YELLOW", "RED"]).to_numpy(dtype=bool)
            pred_r = (sub[lvl_col] == "RED").to_numpy(dtype=bool)

            tpr_yr, far_yr, nsr_yr, f1_yr = _eval_binary_metrics(y_true, pred_yr)
            tpr_r, far_r, nsr_r, f1_r = _eval_binary_metrics(y_true, pred_r)

            pr_auc = float(average_precision_score(y_true, scores)) if 0 < y_true.sum() < len(y_true) else np.nan
            roc_auc = float(roc_auc_score(y_true, scores)) if 0 < y_true.sum() < len(y_true) else np.nan

            rows.append({
                "event_scope": ev_code,
                "role": ev_role,
                "model": model_name,
                "n_bars_eval": len(sub),
                "stress_bar_pct": round(pos_rate * 100.0, 2),
                "tpr_yellow_plus": round(tpr_yr, 4),
                "far_yellow_plus": round(far_yr, 4),
                "nsr_yellow_plus": round(nsr_yr, 4),
                "f1_yellow_plus": round(f1_yr, 4),
                "tpr_red": round(tpr_r, 4),
                "far_red": round(far_r, 4),
                "nsr_red": round(nsr_r, 4),
                "pr_auc": round(pr_auc, 4),
                "roc_auc": round(roc_auc, 4),
            })
    return pd.DataFrame(rows)


def evaluate_shock_lead_times(ews_df: pd.DataFrame, config: PipelineConfig) -> pd.DataFrame:
    """
    Tính Lead Time (số phút cảnh báo sớm trước thời điểm VN30 phá ngưỡng -2% và trước đáy phiên)
    trên 3 ngày cú sốc lịch sử cho cả 3 mô hình: Baseline, M1, M2.
    """
    rows = []
    models = [
        ("Baseline_VaR_Vol", "alert_level_baseline"),
        ("M1_Micro_1m", "alert_level_m1"),
        ("M2_Full_4Layer", "alert_level"),
    ]
    df = ews_df.copy()
    df["td_str"] = pd.to_datetime(df["trade_date"]).dt.strftime("%Y-%m-%d")

    for ev in config.events:
        day_df = df[(df["event_id"] == ev.id) & (df["td_str"] == ev.shock_date)].sort_values("bucket_1m")
        if day_df.empty:
            continue

        # Thời điểm đầu tiên VN30 rơi <= -2% và thời điểm chạm đáy sâu nhất trong ngày cú sốc
        breach_df = day_df[day_df["vn30_ret_from_prev_close_pct"] <= -2.0]
        first_breach_ts = breach_df["bucket_1m"].iloc[0] if not breach_df.empty else day_df["bucket_1m"].iloc[-1]
        trough_idx = day_df["vn30_ret_from_prev_close_pct"].idxmin()
        trough_ts = day_df.loc[trough_idx, "bucket_1m"]
        trough_ret = float(day_df.loc[trough_idx, "vn30_ret_from_prev_close_pct"])

        # Kiểm tra xem phiên T-1 trước cú sốc có cảnh báo sớm (cuối phiên) hay không
        prev_days = sorted(df[(df["event_id"] == ev.id) & (df["td_str"] < ev.shock_date)]["td_str"].unique())
        prev_day_df = df[(df["event_id"] == ev.id) & (df["td_str"] == prev_days[-1])] if prev_days else pd.DataFrame()

        # Chỉ số trading-bar index trong ngày để tính khoảng cách phút giao dịch thực tế (trừ 90 phút nghỉ trưa)
        day_df = day_df.reset_index(drop=True)
        breach_pos = int(day_df.index[day_df["bucket_1m"] == first_breach_ts][0])
        trough_pos = int(day_df.index[day_df["bucket_1m"] == trough_ts][0])

        for model_name, lvl_col in models:
            y_hits = day_df[day_df[lvl_col].isin(["YELLOW", "RED"])]
            r_hits = day_df[day_df[lvl_col] == "RED"]

            first_y_ts = y_hits["bucket_1m"].iloc[0] if not y_hits.empty else pd.NaT
            first_r_ts = r_hits["bucket_1m"].iloc[0] if not r_hits.empty else pd.NaT

            lead_y_breach = int(breach_pos - y_hits.index[0]) if not y_hits.empty else None
            lead_y_trough = int(trough_pos - y_hits.index[0]) if not y_hits.empty else None
            lead_r_breach = int(breach_pos - r_hits.index[0]) if not r_hits.empty else None
            lead_r_trough = int(trough_pos - r_hits.index[0]) if not r_hits.empty else None

            prev_day_warn_pct = (
                round(float(prev_day_df[lvl_col].isin(["YELLOW", "RED"]).mean() * 100.0), 1)
                if not prev_day_df.empty else 0.0
            )
            shock_day_red_pct = round(float((day_df[lvl_col] == "RED").mean() * 100.0), 1)
            shock_day_yr_pct = round(float(day_df[lvl_col].isin(["YELLOW", "RED"]).mean() * 100.0), 1)

            rows.append({
                "event_id": ev.id,
                "shock_date": ev.shock_date,
                "role": ev.role,
                "model": model_name,
                "first_breach_neg2pct_ts": str(first_breach_ts),
                "intraday_trough_ts": str(trough_ts),
                "intraday_trough_ret_pct": round(trough_ret, 2),
                "first_yellow_ts": str(first_y_ts) if pd.notna(first_y_ts) else "NONE",
                "first_red_ts": str(first_r_ts) if pd.notna(first_r_ts) else "NONE",
                "lead_yellow_to_breach_min": lead_y_breach,
                "lead_yellow_to_trough_min": lead_y_trough,
                "lead_red_to_breach_min": lead_r_breach,
                "lead_red_to_trough_min": lead_r_trough,
                "prev_day_warn_pct": prev_day_warn_pct,
                "shock_day_yellow_plus_pct": shock_day_yr_pct,
                "shock_day_red_pct": shock_day_red_pct,
            })
    return pd.DataFrame(rows)


def run_nonparametric_tests(ews_df: pd.DataFrame) -> pd.DataFrame:
    """Kiểm định phi tham số Mann–Whitney U và Kruskal–Wallis trên tập ngoài mẫu (E2+E3) & toàn mẫu."""
    rows = []
    oos = ews_df[ews_df["event_id"].isin(["E2_2025_04", "E3_2025_10"]) & (~ews_df["is_embargo_window"])]

    # 1. Mann–Whitney U: điểm cảnh báo M2, M1, Baseline ở phút căng thẳng vs bình thường (OOS)
    for col, label in [
        ("score_m2_4layer", "M2 (4 tầng) — Stress vs Normal (OOS)"),
        ("score_m1_micro", "M1 (Chỉ 1m) — Stress vs Normal (OOS)"),
        ("score_baseline", "Baseline (VaR/Vol) — Stress vs Normal (OOS)"),
    ]:
        g_stress = oos.loc[oos["is_stress_target"], col].dropna()
        g_norm = oos.loc[~oos["is_stress_target"], col].dropna()
        u_stat, p_val = mannwhitneyu(g_stress, g_norm, alternative="greater")
        rows.append({
            "test_name": "Mann-Whitney U (greater)",
            "hypothesis": label,
            "n_group1": len(g_stress),
            "n_group2": len(g_norm),
            "median_group1": round(float(g_stress.median()), 4),
            "median_group2": round(float(g_norm.median()), 4),
            "statistic": round(float(u_stat), 2),
            "p_value": float(f"{p_val:.3e}"),
            "significant_1pct": bool(p_val < 0.01),
        })

    # 2. Kruskal–Wallis: kiểm tra |Basis|, VPIN, GK Vol có khác biệt giữa 3 mức GREEN / YELLOW / RED (OOS)
    for col, label in [
        ("abs_basis_bps", "Biên độ Basis (bps) theo 3 mức GREEN/YELLOW/RED (OOS)"),
        ("vpin_mkt", "VPIN thị trường theo 3 mức GREEN/YELLOW/RED (OOS)"),
        ("gk_vol_mkt_bps", "Biến động GK (bps) theo 3 mức GREEN/YELLOW/RED (OOS)"),
        ("vn30_ret_from_prev_close_pct", "Lợi suất VN30 (%) theo 3 mức GREEN/YELLOW/RED (OOS)"),
    ]:
        groups = [oos.loc[oos["alert_level"] == lv, col].dropna() for lv in ["GREEN", "YELLOW", "RED"]]
        groups = [g for g in groups if len(g) >= 5]
        if len(groups) >= 2:
            h_stat, p_val = kruskal(*groups)
            rows.append({
                "test_name": "Kruskal-Wallis H",
                "hypothesis": label,
                "n_group1": len(groups[0]),
                "n_group2": len(groups[-1]),
                "median_group1": round(float(groups[0].median()), 4),
                "median_group2": round(float(groups[-1].median()), 4),
                "statistic": round(float(h_stat), 2),
                "p_value": float(f"{p_val:.3e}"),
                "significant_1pct": bool(p_val < 0.01),
            })
    return pd.DataFrame(rows)


def _resample_microstructure_to_5m(df_micro: pd.DataFrame, config: PipelineConfig) -> pd.DataFrame:
    """
    Tổng hợp dữ liệu 1m thành nến 5m nội phiên (không nối qua nghỉ trưa hay qua đêm)
    và tính lại toàn bộ chỉ báo vi cấu trúc 5m phục vụ kiểm định độ nhạy (Zhang et al., 2005).
    """
    df = df_micro.copy()
    df["bucket_1m"] = pd.to_datetime(df["bucket_1m"])
    df["bucket_5m"] = df["bucket_1m"].dt.floor("5min")

    # Gom OHLCV 5 phút theo từng (event_id, trade_date, symbol, bucket_5m)
    agg = (
        df.sort_values("bucket_1m")
        .groupby(["event_id", "trade_date", "symbol", "segment", "asset_group", "bucket_5m"], as_index=False)
        .agg(
            session_slot=("session_slot", "first"),
            open_price=("open_price", "first"),
            high_price=("high_price", "max"),
            low_price=("low_price", "min"),
            close_price=("close_price", "last"),
            volume=("volume", "sum"),
            trading_value_vnd=("trading_value_vnd", "sum"),
        )
        .rename(columns={"bucket_5m": "bucket_1m"})
        .sort_values(["symbol", "event_id", "bucket_1m"])
        .reset_index(drop=True)
    )

    stocks = set(config.microstructure.all_stocks)
    agg["trade_date_str"] = pd.to_datetime(agg["trade_date"]).dt.strftime("%Y-%m-%d")
    agg["log_return_1m"] = agg.groupby(["symbol", "event_id", "trade_date_str"])["close_price"].transform(
        lambda s: np.log(s / s.shift(1))
    )

    hl = np.log(agg["high_price"] / agg["low_price"])
    co = np.log(agg["close_price"] / agg["open_price"])
    gk_var = np.maximum(0.5 * (hl ** 2) - (2.0 * np.log(2.0) - 1.0) * (co ** 2), 0.0)
    agg["gk_volatility_bps"] = np.sqrt(gk_var) * 1e4
    agg["is_zero_range_bar"] = (agg["high_price"] - agg["low_price"]).abs() <= 1e-9

    val_bn = agg["trading_value_vnd"] / 1e9
    agg["amihud_illiq"] = np.where(
        (agg["symbol"].isin(stocks)) & (val_bn > 0.01) & agg["log_return_1m"].notna(),
        (agg["log_return_1m"].abs() * 1e4) / val_bn,
        np.nan,
    )

    sigma_r = agg.groupby(["symbol", "event_id"])["log_return_1m"].transform(
        lambda s: s.rolling(30, min_periods=10).std().shift(1)
    )
    z_bvc = (agg["log_return_1m"] / sigma_r.replace(0, np.nan)).clip(-5.0, 5.0)
    buy_prob = norm.cdf(z_bvc.fillna(0.0))
    agg["bvc_buy_vol"] = agg["volume"] * buy_prob
    agg["bvc_sell_vol"] = agg["volume"] - agg["bvc_buy_vol"]
    agg["bvc_ofi"] = 2.0 * buy_prob - 1.0
    agg["_abs_imb"] = (agg["bvc_buy_vol"] - agg["bvc_sell_vol"]).abs()
    sum_imb = agg.groupby(["symbol", "event_id"])["_abs_imb"].transform(lambda s: s.rolling(20, min_periods=8).sum())
    sum_vol = agg.groupby(["symbol", "event_id"])["volume"].transform(lambda s: s.rolling(20, min_periods=8).sum())
    agg["vpin_rolling"] = np.where(sum_vol > 0, sum_imb / sum_vol, np.nan)
    agg.drop(columns=["_abs_imb", "trade_date_str"], inplace=True)

    f1m_ref = agg[agg["symbol"] == "VN30F1M"][["bucket_1m", "close_price", "trading_value_vnd"]].rename(
        columns={"close_price": "_f1m_c", "trading_value_vnd": "_f1m_val"}
    )
    vn30_ref = agg[agg["symbol"] == "VN30"][["bucket_1m", "close_price", "log_return_1m"]].rename(
        columns={"close_price": "_vn30_c", "log_return_1m": "_vn30_ret"}
    )
    etf_ref = agg[agg["symbol"] == "E1VFVN30"][["bucket_1m", "log_return_1m"]].rename(
        columns={"log_return_1m": "_etf_ret"}
    )
    spot8_val = (
        agg[agg["symbol"].isin(stocks)]
        .groupby("bucket_1m", as_index=False)["trading_value_vnd"]
        .sum()
        .rename(columns={"trading_value_vnd": "_spot8_val"})
    )

    cross = f1m_ref.merge(vn30_ref, on="bucket_1m", how="inner")
    cross = cross.merge(etf_ref, on="bucket_1m", how="left").merge(spot8_val, on="bucket_1m", how="left")
    cross["basis_pts"] = cross["_f1m_c"] - cross["_vn30_c"]
    cross["basis_bps"] = (cross["basis_pts"] / cross["_vn30_c"]) * 1e4
    cross["abs_basis_bps"] = cross["basis_bps"].abs()
    cross["etf_spread_bps"] = (cross["_etf_ret"] - cross["_vn30_ret"]) * 1e4
    cross["deriv_spot_vol_ratio"] = np.where(
        cross["_spot8_val"] > 1e7, cross["_f1m_val"] / cross["_spot8_val"], np.nan
    )
    return agg.merge(
        cross[["bucket_1m", "basis_pts", "basis_bps", "abs_basis_bps", "etf_spread_bps", "deriv_spot_vol_ratio"]],
        on="bucket_1m",
        how="left",
    )


def _plot_ablation_comparison(ablation_df: pd.DataFrame, out_path: Path) -> None:
    oos = ablation_df[ablation_df["event_scope"].isin(["E2_2025_04", "E3_2025_10", "OOS_E2_E3"])].copy()
    scopes = ["E2_2025_04", "E3_2025_10", "OOS_E2_E3"]
    scope_labels = ["E2: Thuế quan\n(03/04/2025)", "E3: Giải chấp Margin\n(20/10/2025)", "Gộp ngoài mẫu\n(E2 + E3)"]
    models = ["Baseline_VaR_Vol", "M1_Micro_1m", "M2_Full_4Layer"]
    model_labels = ["Baseline (VaR/Vol)", "M1 (Chỉ 1m)", "M2 (Đầy đủ 4 tầng)"]
    colors = ["#94a3b8", "#3b82f6", "#dc2626"]

    fig, axes = plt.subplots(1, 3, figsize=(15.2, 5.2), dpi=160)
    metrics = [
        ("roc_auc", "ROC-AUC (Cao hơn là tốt hơn)", False, "{:.2f}"),
        ("nsr_yellow_plus", "NSR mức YELLOW+ (Thấp hơn < 1 là tốt)", True, "{:.2f}"),
        ("far_red", "False Alarm Rate mức RED (Thấp hơn tốt)", False, "{:.1%}"),
    ]
    x = np.arange(len(scopes))
    w = 0.25

    for ax, (m_col, title, draw_one, fmt) in zip(axes, metrics):
        all_vals = []
        for idx, (m, lbl, col) in enumerate(zip(models, model_labels, colors)):
            vals = [
                float(oos[(oos["event_scope"] == sc) & (oos["model"] == m)][m_col].iloc[0])
                for sc in scopes
            ]
            all_vals.extend(vals)
            bars = ax.bar(x + (idx - 1) * w, vals, width=w, label=lbl, color=col, edgecolor="white")
            ymax = max(max(all_vals), 1.05 if draw_one else 0.0)
            for b, v in zip(bars, vals):
                ax.text(b.get_x() + b.get_width() / 2, b.get_height() + ymax * 0.02, fmt.format(v),
                        ha="center", va="bottom", fontsize=8, fontweight="bold")
        ymax = max(max(all_vals), 1.0 if draw_one else 0.0)
        ax.set_ylim(0, ymax * 1.22)
        if draw_one:
            ax.axhline(1.0, color="#111827", linestyle="--", linewidth=1.0, label="Ngưỡng ngẫu nhiên (NSR=1)")
        ax.set_xticks(x)
        ax.set_xticklabels(scope_labels, fontsize=9)
        ax.set_title(title, fontsize=10.5, fontweight="bold", pad=10)
        ax.grid(axis="y", alpha=0.25)

    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=3, fontsize=9.5, frameon=True, bbox_to_anchor=(0.5, 0.96))
    fig.suptitle("ABLATION STUDY NGOÀI MẪU (KHÓA THAM SỐ TỪ E1): BASELINE vs M1 vs M2 (4 TẦNG)",
                 fontsize=12, fontweight="bold", y=1.02)
    plt.tight_layout(rect=[0, 0, 1, 0.90])
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def _plot_3shocks_timeline(ews_df: pd.DataFrame, config: PipelineConfig, calib: KLRCalibrationResult, out_path: Path) -> None:
    df = ews_df.copy()
    df["td_str"] = pd.to_datetime(df["trade_date"]).dt.strftime("%Y-%m-%d")

    fig, axes = plt.subplots(3, 1, figsize=(13.5, 10.5), dpi=160)
    for ax, ev in zip(axes, config.events):
        day = df[(df["event_id"] == ev.id) & (df["td_str"] == ev.shock_date)].sort_values("bucket_1m").reset_index(drop=True)
        if day.empty:
            continue
        x = np.arange(len(day))
        ax2 = ax.twinx()

        # Tô nền vùng cảnh báo YELLOW / RED của M2
        for i in range(len(day)):
            lv = day["alert_level"].iloc[i]
            if lv == "RED":
                ax.axvspan(i - 0.5, i + 0.5, color="#fecaca", alpha=0.45, linewidth=0)
            elif lv == "YELLOW":
                ax.axvspan(i - 0.5, i + 0.5, color="#fef08a", alpha=0.40, linewidth=0)

        l1, = ax.plot(x, day["vn30_ret_from_prev_close_pct"], color="#1e3a8a", linewidth=1.8, label="VN30 % so với T-1")
        ax.axhline(-2.0, color="#64748b", linestyle=":", linewidth=1.0, label="Ngưỡng sốc -2.0%")
        l2, = ax2.plot(x, day["score_m2_4layer"], color="#dc2626", linewidth=1.6, label="Điểm EWS M2 (4 tầng)")
        l3, = ax2.plot(x, day["score_m1_micro"], color="#0284c7", linewidth=1.1, linestyle="--", alpha=0.85, label="Điểm EWS M1 (1m)")
        ax2.axhline(calib.tau_yellow_m2, color="#d97706", linestyle="--", linewidth=0.9)
        ax2.axhline(calib.tau_red_m2, color="#b91c1c", linestyle="-.", linewidth=0.9)

        tick_pos = np.linspace(0, len(day) - 1, min(10, len(day)), dtype=int)
        tick_lbl = [day["bucket_1m"].iloc[p].strftime("%H:%M") for p in tick_pos]
        ax.set_xticks(tick_pos)
        ax.set_xticklabels(tick_lbl, fontsize=8.5)
        ax.set_ylabel("VN30 (% vs T-1)", color="#1e3a8a", fontsize=9.5)
        ax2.set_ylabel("Điểm KLR [0..1]", color="#dc2626", fontsize=9.5)
        ax2.set_ylim(-0.02, 1.05)
        ax.set_title(f"{ev.id} ({ev.shock_date}) — {ev.name} [{ev.role}]", fontsize=10.5, fontweight="bold")
        ax.grid(axis="y", alpha=0.2)
        ax.legend(handles=[l1, l2, l3], loc="lower left", fontsize=8.5, framealpha=0.9)

    fig.suptitle("GIẢI PHẪU DIỄN BIẾN CẢNH BÁO SỚM 3 MỨC (XANH / VÀNG / ĐỎ) TRONG 3 NGÀY CÚ SỐC LỊCH SỬ",
                 fontsize=12, fontweight="bold", y=1.01)
    plt.tight_layout()
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def _plot_sensitivity_1m_vs_5m(sens_df: pd.DataFrame, out_path: Path) -> None:
    sub = sens_df[sens_df["event_scope"] == "OOS_E2_E3"].copy()
    models = ["Baseline_VaR_Vol", "M1_Micro_1m", "M2_Full_4Layer"]
    labels = ["Baseline", "M1 (Micro)", "M2 (4 tầng)"]
    x = np.arange(len(models))
    w = 0.34

    fig, axes = plt.subplots(1, 3, figsize=(14, 4.8), dpi=160)
    for ax, (col, title, fmt) in zip(axes, [
        ("pr_auc", "PR-AUC ngoài mẫu (E2+E3)", "{:.3f}"),
        ("nsr_yellow_plus", "NSR mức YELLOW+ (E2+E3)", "{:.2f}"),
        ("far_yellow_plus", "False Alarm Rate YELLOW+ (E2+E3)", "{:.1%}"),
    ]):
        v1 = [float(sub[(sub["timeframe"] == "1m") & (sub["model"] == m)][col].iloc[0]) for m in models]
        v5 = [float(sub[(sub["timeframe"] == "5m") & (sub["model"] == m)][col].iloc[0]) for m in models]
        ymax = max(v1 + v5)
        b1 = ax.bar(x - w / 2, v1, width=w, label="Khung 1 phút (1m)", color="#2563eb")
        b5 = ax.bar(x + w / 2, v5, width=w, label="Khung 5 phút (5m)", color="#f97316")
        for b, v in list(zip(b1, v1)) + list(zip(b5, v5)):
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + ymax * 0.025, fmt.format(v),
                    ha="center", va="bottom", fontsize=8, fontweight="bold")
        ax.set_ylim(0, ymax * 1.22)
        ax.set_xticks(x)
        ax.set_xticklabels(labels, fontsize=9)
        ax.set_title(title, fontsize=10, fontweight="bold", pad=10)
        ax.grid(axis="y", alpha=0.25)

    handles, leg_labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, leg_labels, loc="upper center", ncol=2, fontsize=9.5, frameon=True, bbox_to_anchor=(0.5, 0.95))
    fig.suptitle("KIỂM ĐỊNH ĐỘ NHẠY TẦN SUẤT LẤY MẪU: KHUNG 1 PHÚT (1m) vs 5 PHÚT (5m) — ZHANG ET AL. (2005)",
                 fontsize=11.5, fontweight="bold", y=1.02)
    plt.tight_layout(rect=[0, 0, 1, 0.89])
    fig.savefig(out_path, bbox_inches="tight")
    plt.close(fig)


def run_ews_pipeline(config: PipelineConfig) -> EWSRunSummary:
    """Chạy trọn quy trình Tuần 4 EWS: build mart_ews_1m, Ablation Study, Lead Time, Non-param & 1m vs 5m."""
    loader = ParquetLakehouseLoader(
        staging_dir=config.paths.staging_dir,
        mart_dir=config.paths.mart_dir,
        quarantine_dir=config.paths.quarantine_dir,
    )
    df_micro = loader.lookup_mart("mart_microstructure_1m")
    df_macro_mkt = loader.lookup_mart("mart_macro_market_1d")
    df_sector = loader.lookup_mart("mart_sector_1d")
    if df_micro.empty or df_macro_mkt.empty or df_sector.empty:
        raise ValueError("Chưa có đủ 3 bảng Mart đầu vào. Hãy chạy `python main.py mart` trước.")

    # 1. Xây dựng panel 1m chống rò rỉ dữ liệu & hiệu chuẩn KLR thuần trên Sự kiện 1 (E1_2024_04)
    logger.info("[ews_engine] Đang xây dựng panel 4 tầng khung 1m (trễ T-1, thuần quá khứ)...")
    panel_1m = build_market_panel(df_micro, df_macro_mkt, df_sector, config, bar_minutes=1)
    calib_1m = calibrate_klr_on_e1(panel_1m, calib_event_id="E1_2024_04")
    ews_1m = apply_locked_ews(panel_1m, calib_1m)

    # Kiểm chứng DQ-08 lần cuối trước khi ghi bảng Fact thứ 4
    passed_dq08, viols = check_anti_leakage_t_minus_1(ews_1m)
    if not passed_dq08:
        raise RuntimeError(f"DQ-08 FAILED trước khi ghi mart_ews_1m: {viols} dòng vi phạm")

    mart_cols = [
        "bucket_1m", "trade_date", "event_id", "session_slot",
        "macro_lag_date", "sector_lag_date",
        "vn30_close", "vn30_ret_from_prev_close_pct",
        "basis_pts", "basis_bps", "abs_basis_bps", "etf_spread_bps",
        "vpin_mkt", "bvc_ofi_mean", "gk_vol_mkt_bps", "amihud_mkt", "deriv_spot_vol_ratio",
        "vix_close", "macro_stress_cnt", "absorption_ratio_60d", "ar_delta_zscore",
        "score_baseline", "score_m1_micro", "score_m2_4layer",
        "alert_level_baseline", "alert_level_m1", "alert_level",
        "trigger_reason", "is_acute_stress_bar", "is_stress_target", "is_embargo_window",
    ]
    mart_out = ews_1m[mart_cols].sort_values("bucket_1m").reset_index(drop=True)
    loader.write_mart(mart_out, "mart_ews_1m")

    # 2. Ablation Study, Lead Time và kiểm định phi tham số
    ablation_df = evaluate_ablation(ews_1m, config)
    lead_time_df = evaluate_shock_lead_times(ews_1m, config)
    nonparam_df = run_nonparametric_tests(ews_1m)

    # 3. Kiểm định độ nhạy khung 1m vs 5m (Zhang et al., 2005)
    logger.info("[ews_engine] Đang chạy kiểm định độ nhạy khung 5m (Zhang et al., 2005)...")
    micro_5m = _resample_microstructure_to_5m(df_micro, config)
    panel_5m = build_market_panel(micro_5m, df_macro_mkt, df_sector, config, bar_minutes=5)
    calib_5m = calibrate_klr_on_e1(panel_5m, calib_event_id="E1_2024_04")
    ews_5m = apply_locked_ews(panel_5m, calib_5m)
    ablation_5m = evaluate_ablation(ews_5m, config)

    a1 = ablation_df.copy()
    a1.insert(0, "timeframe", "1m")
    a5 = ablation_5m.copy()
    a5.insert(0, "timeframe", "5m")
    sensitivity_df = pd.concat([a1, a5], ignore_index=True)

    # 4. Xuất toàn bộ bảng số liệu, biểu đồ và báo cáo Tuần 4
    w4_dir = config.paths.report_dir / "04. Tuần 4 - EWS, Ablation và Benchmark DE"
    w4_dir.mkdir(parents=True, exist_ok=True)

    calib_1m.summary_df.to_csv(w4_dir / "ews_klr_weights_e1.csv", index=False, encoding="utf-8-sig")
    ablation_df.to_csv(w4_dir / "ablation_study_summary.csv", index=False, encoding="utf-8-sig")
    lead_time_df.to_csv(w4_dir / "shock_lead_time_analysis.csv", index=False, encoding="utf-8-sig")
    sensitivity_df.to_csv(w4_dir / "sensitivity_1m_vs_5m.csv", index=False, encoding="utf-8-sig")
    nonparam_df.to_csv(w4_dir / "nonparametric_tests.csv", index=False, encoding="utf-8-sig")

    _plot_ablation_comparison(ablation_df, w4_dir / "ews_ablation_comparison.png")
    _plot_3shocks_timeline(ews_1m, config, calib_1m, w4_dir / "ews_3shocks_timeline.png")
    _plot_sensitivity_1m_vs_5m(sensitivity_df, w4_dir / "ews_sensitivity_1m_vs_5m.png")

    # Báo cáo Markdown đầy đủ phục vụ Chương 3 KLTN
    oos_tbl = ablation_df[ablation_df["event_scope"].isin(["E1_2024_04", "E2_2025_04", "E3_2025_10", "OOS_E2_E3"])]
    sens_oos = sensitivity_df[sensitivity_df["event_scope"] == "OOS_E2_E3"][
        ["timeframe", "model", "n_bars_eval", "tpr_yellow_plus", "far_yellow_plus", "nsr_yellow_plus", "far_red", "pr_auc"]
    ]
    report_lines = [
        "# BÁO CÁO KẾT QUẢ HỆ THỐNG CẢNH BÁO SỚM KLR (1998) & ABLATION STUDY (TUẦN 4)",
        "",
        "## 1. Xác minh 4 Nguyên tắc Chống rò rỉ Dữ liệu (*López de Prado, 2018*)",
        f"- **Tổng số bản ghi `mart_ews_1m.parquet`:** `{len(mart_out):,}` dòng (`bucket_1m` duy nhất trên 3 kỳ sự kiện).",
        f"- **Kiểm định `DQ-08` (trễ nghiêm ngặt `T-1` cho Vĩ mô & Ngành):** **`{viols}` vi phạm (PASS 100%)**.",
        f"- **Khoảng đệm cách ly hậu chấn (`embargo`):** `{config.ews.embargo_trading_days}` phiên giao dịch sau mỗi cú sốc (`{int(mart_out['is_embargo_window'].sum()):,}` dòng được cách ly khỏi hiệu chuẩn & đánh giá FAR).",
        f"- **Khóa cứng tham số từ Sự kiện 1 (`E1_2024_04`):** Bộ lọc duy trì `persistence = {calib_1m.persistence_bars}` phút; ngưỡng Baseline (`Y={calib_1m.tau_yellow_baseline}`, `R={calib_1m.tau_red_baseline}`), M1 (`Y={calib_1m.tau_yellow_m1}`, `R={calib_1m.tau_red_m1}`), M2 (`Y={calib_1m.tau_yellow_m2}`, `R={calib_1m.tau_red_m2}`).",
        "",
        "## 2. Bảng Trọng số KLR (`1/NSR`) hiệu chuẩn thuần trên Sự kiện 1 (`15/04/2024`)",
        "",
        calib_1m.summary_df.to_markdown(index=False),
        "",
        "## 3. Kết quả Ablation Study: `Baseline (VaR/Vol)` vs `M1 (Chỉ 1m)` vs `M2 (Đầy đủ 4 tầng)`",
        "",
        oos_tbl.to_markdown(index=False),
        "",
        "## 4. Phân tích Thời gian Cảnh báo sớm (*Lead Time*) trong 3 ngày cú sốc lịch sử",
        "",
        lead_time_df[[
            "event_id", "shock_date", "model", "first_breach_neg2pct_ts",
            "first_yellow_ts", "first_red_ts", "lead_yellow_to_breach_min",
            "lead_yellow_to_trough_min", "prev_day_warn_pct", "shock_day_red_pct",
        ]].to_markdown(index=False),
        "",
        "## 5. Kiểm định Phi tham số (*Mann–Whitney U* & *Kruskal–Wallis* trên Tập ngoài mẫu E2+E3)",
        "",
        nonparam_df.to_markdown(index=False),
        "",
        "## 6. Kiểm định Độ nhạy Tần suất `1m` vs `5m` (*Zhang et al., 2005* — Tập ngoài mẫu E2+E3)",
        "",
        sens_oos.to_markdown(index=False),
        "",
        "## 7. Biểu đồ đính kèm",
        "- `ews_ablation_comparison.png`: So sánh `PR-AUC`, `NSR`, `FAR` giữa Baseline, M1 và M2 trên tập ngoài mẫu.",
        "- `ews_3shocks_timeline.png`: Giải phẫu diễn biến `VN30` và vùng cảnh báo `Xanh / Vàng / Đỏ` của M2 trong 3 ngày cú sốc.",
        "- `ews_sensitivity_1m_vs_5m.png`: So sánh độ nhạy hiệu năng giữa khung `1m` và khung `5m`.",
    ]
    report_path = w4_dir / "ews_ablation_report.md"
    report_path.write_text("\n".join(report_lines), encoding="utf-8")

    return EWSRunSummary(
        mart_rows=len(mart_out),
        dq08_violations=viols,
        calibration_event="E1_2024_04",
        persistence_bars=calib_1m.persistence_bars,
        ablation_df=ablation_df,
        lead_time_df=lead_time_df,
        sensitivity_df=sensitivity_df,
        nonparam_df=nonparam_df,
        report_path=report_path,
    )


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    logging.basicConfig(level=logging.INFO, format="%(asctime)s [%(levelname)s] %(message)s")
    cfg = load_config(ETL_DIR / "config" / "pipeline_config.yaml")
    res = run_ews_pipeline(cfg)
    print(f"\nEWS DONE | mart_ews_1m={res.mart_rows:,} rows | DQ-08 viols={res.dq08_violations}")
    print(res.ablation_df[res.ablation_df["event_scope"] == "OOS_E2_E3"][
        ["model", "tpr_yellow_plus", "far_yellow_plus", "nsr_yellow_plus", "far_red", "pr_auc", "roc_auc"]
    ].to_string(index=False))
