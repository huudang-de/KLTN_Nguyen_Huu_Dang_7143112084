"""
build_macro_sector.py - Xây dựng 2 bảng Data Mart khung ngày (1D):
  1. mart_macro_market_1d.parquet (Tầng 1 Vĩ mô + Tầng 2 Thị trường chung có coalesce DNSE+VNDirect)
  2. mart_sector_1d.parquet       (Tầng 3: 8 Ngành ICB HOSE + Absorption Ratio PCA 60 phiên - Kritzman 2011)

Toàn bộ thống kê cuốn chiếu (rolling_vol, rolling_zscore, absorption_ratio, ar_delta_zscore)
được tính THUẦN TỪ QUÁ KHỨ để bảo đảm chống rò rỉ dữ liệu tuyệt đối.
"""
from __future__ import annotations

from typing import Dict

import numpy as np
import pandas as pd

from src.config_loader import PipelineConfig
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader


def _compute_absorption_ratio(ret_matrix: pd.DataFrame, window: int = 60, n_comp: int = 2) -> pd.Series:
    """Absorption Ratio (Kritzman, Li, Page & Rigobon, 2011) bằng PCA cửa sổ cuốn chiếu."""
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
    return pd.Series(ar, index=ret_matrix.index, name="absorption_ratio_60d")


def build_macro_market_mart(config: PipelineConfig, loader: ParquetLakehouseLoader) -> int:
    df_macro = loader.read_staging("macro")
    df_dnse = loader.read_staging("market", source="dnse")
    df_vnd = loader.read_staging("market", source="vndirect")

    for d in (df_macro, df_dnse, df_vnd):
        if not d.empty:
            d["trade_date"] = pd.to_datetime(d["trade_date"])

    # Coalesce đa nguồn Tầng 2: ưu tiên DNSE, tự động bổ khuyết ngày thiếu từ VNDirect (VD VN30 ngày 2025-04-03)
    fallback_parts = []
    if not df_vnd.empty:
        for sym in ["VN30", "VN30F1M", "E1VFVN30"]:
            have_dates = set(df_dnse.loc[df_dnse["symbol"] == sym, "trade_date"])
            add_df = df_vnd[(df_vnd["symbol"] == sym) & (~df_vnd["trade_date"].isin(have_dates))].copy()
            if not add_df.empty:
                add_df["source"] = "vndirect_fallback"
                fallback_parts.append(add_df)

    df_market = pd.concat([df_dnse] + fallback_parts, ignore_index=True)
    df_all = pd.concat([df_macro, df_market], ignore_index=True)
    df_all = df_all.sort_values(["symbol", "trade_date"]).drop_duplicates(
        subset=["symbol", "trade_date"], keep="first"
    )

    out_parts = []
    for sym, g in df_all.groupby("symbol"):
        g = g.sort_values("trade_date").copy()
        g["close_val"] = g["close_price"].astype(float)
        g["log_return_1d"] = np.log(g["close_val"] / g["close_val"].shift(1))
        # Chỉ dùng cửa sổ quá khứ (shift(1) cho trung bình/độ lệch chuẩn chuẩn hóa)
        g["rolling_vol_20d"] = g["log_return_1d"].rolling(20, min_periods=10).std()
        past_mean = g["close_val"].rolling(60, min_periods=20).mean().shift(1)
        past_std = g["close_val"].rolling(60, min_periods=20).std().shift(1)
        g["rolling_zscore_60d"] = (g["close_val"] - past_mean) / past_std.replace(0, np.nan)

        vol_ma20 = g["volume"].rolling(20, min_periods=10).mean().shift(1)
        g["vol_ratio_ma20"] = np.where(vol_ma20 > 0, g["volume"] / vol_ma20, np.nan)

        # Cờ áp lực vĩ mô cho Tầng 1 (Rey, 2015): VIX >= 20 hoặc z60 >= 1.5
        if sym == "VIX":
            g["is_macro_stress"] = (g["close_val"] >= 20.0) | (g["rolling_zscore_60d"] >= 1.5)
        elif sym in {"USDVND", "DXY"}:
            g["is_macro_stress"] = g["rolling_zscore_60d"] >= 1.5
        else:
            g["is_macro_stress"] = False

        out_parts.append(g[[
            "trade_date", "symbol", "source", "segment", "open_price", "high_price", "low_price",
            "close_val", "volume", "log_return_1d", "rolling_vol_20d",
            "rolling_zscore_60d", "vol_ratio_ma20", "is_macro_stress",
        ]])

    mart = pd.concat(out_parts, ignore_index=True)
    mart["trade_date"] = pd.to_datetime(mart["trade_date"]).dt.date
    mart = mart.sort_values(["trade_date", "symbol"]).reset_index(drop=True)
    loader.write_mart(mart, "mart_macro_market_1d")
    return len(mart)


def build_sector_mart(config: PipelineConfig, loader: ParquetLakehouseLoader) -> int:
    df_sec = loader.read_staging("sector", source="vci")
    df_sec["trade_date"] = pd.to_datetime(df_sec["trade_date"])
    df_sec = df_sec.sort_values(["symbol", "trade_date"]).drop_duplicates(subset=["symbol", "trade_date"])

    piv = df_sec.pivot(index="trade_date", columns="symbol", values="close_price").sort_index()
    ret_mat = np.log(piv / piv.shift(1))

    ar_60 = _compute_absorption_ratio(
        ret_mat.dropna(),
        window=config.sector.ar_rolling_window_days,
        n_comp=config.sector.ar_n_components,
    ).reindex(piv.index)

    # Standardized shift Delta AR (Kritzman et al., 2011): (MA15 - MA60) / STD60 thuần quá khứ
    ar_ma15 = ar_60.rolling(15, min_periods=10).mean()
    ar_ma60 = ar_60.rolling(60, min_periods=30).mean()
    ar_std60 = ar_60.rolling(60, min_periods=30).std().replace(0, np.nan)
    ar_delta_z = (ar_ma15 - ar_ma60) / ar_std60

    sectors_down2 = (ret_mat <= -0.02).sum(axis=1).astype(int)
    avg_sec_ret = ret_mat.mean(axis=1)

    ar_frame = pd.DataFrame({
        "trade_date": piv.index,
        "absorption_ratio_60d": ar_60.values,
        "ar_delta_zscore": ar_delta_z.values,
        "sectors_down_gt2pct": sectors_down2.values,
        "sector_mean_return_1d": avg_sec_ret.values,
    })

    df_sec["close_val"] = df_sec["close_price"].astype(float)
    df_sec["log_return_1d"] = df_sec.groupby("symbol")["close_val"].transform(lambda s: np.log(s / s.shift(1)))
    df_sec["rolling_vol_20d"] = df_sec.groupby("symbol")["log_return_1d"].transform(
        lambda s: s.rolling(20, min_periods=10).std()
    )

    mart = df_sec.rename(columns={"symbol": "sector_index"}).merge(ar_frame, on="trade_date", how="left")
    mart["trade_date"] = pd.to_datetime(mart["trade_date"]).dt.date
    mart = mart[[
        "trade_date", "sector_index", "close_val", "volume", "log_return_1d", "rolling_vol_20d",
        "absorption_ratio_60d", "ar_delta_zscore", "sectors_down_gt2pct", "sector_mean_return_1d",
    ]].sort_values(["trade_date", "sector_index"]).reset_index(drop=True)

    loader.write_mart(mart, "mart_sector_1d")
    return len(mart)


def build_daily_marts(config: PipelineConfig, loader: ParquetLakehouseLoader) -> Dict[str, int]:
    return {
        "mart_macro_market_1d": build_macro_market_mart(config, loader),
        "mart_sector_1d": build_sector_mart(config, loader),
    }
