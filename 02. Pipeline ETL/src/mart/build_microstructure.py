"""
build_microstructure.py - Xây dựng bảng Data Mart Vi cấu trúc cấp 1 phút:
  mart_microstructure_1m.parquet (~434.755 dòng trên 11 mã x 3 sự kiện)

Các chỉ báo chuẩn lý thuyết (tất cả tính nội phiên & thuần quá khứ, KHÔNG look-ahead):
  1. Basis liên thị trường: VN30F1M - VN30 (điểm, bps, và |Basis| bps) — Hasbrouck (1995); Kim & Rhee (1997)
  2. Độ lệch ETF: E1VFVN30 vs VN30 (etf_spread_bps)
  3. Bulk Volume Classification (BVC) & VPIN cuốn chiếu 50 nến — Easley, López de Prado & O'Hara (2012)
  4. Biến động nội phiên Garman–Klass (bps) — Garman & Klass (1980)
  5. Độ kém thanh khoản Amihud (bps / tỷ VND) — Amihud (2002)
  6. Tỷ trọng thanh khoản phái sinh / tổng GTGD 8 cổ phiếu cơ sở (tránh cột volume VN30 bị lệch nguồn)
  7. Cờ khóa biên độ (is_zero_range_bar: H == L) phản ánh hiệu ứng khóa sàn ±7% HOSE
"""
from __future__ import annotations

import numpy as np
import pandas as pd
from scipy.stats import norm

from src.config_loader import PipelineConfig
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader

VN30F_MULTIPLIER_VND = 100_000.0  # 1 điểm HĐTL VN30F1M = 100.000 VND


def build_microstructure_1m_mart(config: PipelineConfig, loader: ParquetLakehouseLoader) -> int:
    df = loader.read_staging("microstructure_1m", source="vci")
    if df.empty:
        raise ValueError("Chưa có dữ liệu Staging 1m (nguồn VCI). Hãy chạy `ingest` trước.")

    df["bucket_1m"] = pd.to_datetime(df["bucket_1m"])
    df["trade_date_dt"] = pd.to_datetime(df["trade_date"])
    df["trade_date_str"] = df["trade_date_dt"].dt.strftime("%Y-%m-%d")
    df = df.sort_values(["symbol", "event_id", "bucket_1m"]).reset_index(drop=True)

    stocks = set(config.microstructure.all_stocks)
    df["asset_group"] = df["symbol"].map(config.microstructure.group_of)

    # 1. Lợi suất 1m NGHIÊM NGẶT TRONG NỘI PHIÊN (không nối qua đêm hay xuyên sự kiện!)
    df["log_return_1m"] = df.groupby(["symbol", "event_id", "trade_date_str"])["close_price"].transform(
        lambda s: np.log(s / s.shift(1))
    )

    # 2. Giá trị giao dịch ước tính (VND & tỷ VND)
    df["trading_value_vnd"] = np.where(
        df["symbol"].isin(stocks | {"E1VFVN30"}),
        df["close_price"] * df["volume"],
        np.where(
            df["symbol"] == "VN30F1M",
            df["close_price"] * VN30F_MULTIPLIER_VND * df["volume"],
            np.nan,  # Không dùng cột volume chỉ số VN30 do sai lệch quy ước thỏa thuận giữa VCI và DNSE
        ),
    )

    # 3. Garman–Klass Volatility (1980) trên nến 1m (bps) & cờ khóa biên độ (H == L)
    hl = np.log(df["high_price"] / df["low_price"])
    co = np.log(df["close_price"] / df["open_price"])
    gk_var = np.maximum(0.5 * (hl ** 2) - (2.0 * np.log(2.0) - 1.0) * (co ** 2), 0.0)
    df["gk_volatility_bps"] = np.sqrt(gk_var) * 1e4
    df["is_zero_range_bar"] = (df["high_price"] - df["low_price"]).abs() <= 1e-9

    # 4. Amihud Illiquidity (2002): |ret_1m| (bps) / GTGD (tỷ VND)
    val_bn = df["trading_value_vnd"] / 1e9
    df["amihud_illiq"] = np.where(
        (df["symbol"].isin(stocks)) & (val_bn > 0.01) & df["log_return_1m"].notna(),
        (df["log_return_1m"].abs() * 1e4) / val_bn,
        np.nan,
    )

    # 5. Bulk Volume Classification (BVC) & VPIN cuốn chiếu 50 nến (Easley, López de Prado & O'Hara, 2012)
    # sigma_r tính hoàn toàn từ 60 phút quá khứ (shift(1) chống rò rỉ dữ liệu!)
    sigma_r = df.groupby(["symbol", "event_id"])["log_return_1m"].transform(
        lambda s: s.rolling(60, min_periods=20).std().shift(1)
    )
    z_bvc = (df["log_return_1m"] / sigma_r.replace(0, np.nan)).clip(-5.0, 5.0)
    buy_prob = norm.cdf(z_bvc.fillna(0.0))
    df["bvc_buy_vol"] = df["volume"] * buy_prob
    df["bvc_sell_vol"] = df["volume"] - df["bvc_buy_vol"]
    df["bvc_ofi"] = 2.0 * buy_prob - 1.0  # [-1, +1]
    abs_imb = (df["bvc_buy_vol"] - df["bvc_sell_vol"]).abs()
    df["_abs_imb"] = abs_imb

    sum_imb_50 = df.groupby(["symbol", "event_id"])["_abs_imb"].transform(
        lambda s: s.rolling(50, min_periods=20).sum()
    )
    sum_vol_50 = df.groupby(["symbol", "event_id"])["volume"].transform(
        lambda s: s.rolling(50, min_periods=20).sum()
    )
    df["vpin_rolling"] = np.where(sum_vol_50 > 0, sum_imb_50 / sum_vol_50, np.nan)
    df.drop(columns=["_abs_imb"], inplace=True)

    # 6. Chỉ báo liên phân khúc tại mỗi bucket_1m:
    #    (a) Basis (VN30F1M - VN30), (b) ETF spread (E1VFVN30 vs VN30), (c) Deriv/Spot liquidity ratio
    f1m_ref = df[df["symbol"] == "VN30F1M"][["bucket_1m", "close_price", "trading_value_vnd"]].rename(
        columns={"close_price": "_f1m_c", "trading_value_vnd": "_f1m_val"}
    )
    vn30_ref = df[df["symbol"] == "VN30"][["bucket_1m", "close_price", "log_return_1m"]].rename(
        columns={"close_price": "_vn30_c", "log_return_1m": "_vn30_ret"}
    )
    etf_ref = df[df["symbol"] == "E1VFVN30"][["bucket_1m", "log_return_1m"]].rename(
        columns={"log_return_1m": "_etf_ret"}
    )
    spot8_val = (
        df[df["symbol"].isin(stocks)]
        .groupby("bucket_1m", as_index=False)["trading_value_vnd"]
        .sum()
        .rename(columns={"trading_value_vnd": "_spot8_val"})
    )

    cross = f1m_ref.merge(vn30_ref, on="bucket_1m", how="inner")
    cross = cross.merge(etf_ref, on="bucket_1m", how="left")
    cross = cross.merge(spot8_val, on="bucket_1m", how="left")
    cross["basis_pts"] = cross["_f1m_c"] - cross["_vn30_c"]
    cross["basis_bps"] = (cross["basis_pts"] / cross["_vn30_c"]) * 1e4
    cross["abs_basis_bps"] = cross["basis_bps"].abs()
    cross["etf_spread_bps"] = (cross["_etf_ret"] - cross["_vn30_ret"]) * 1e4
    cross["deriv_spot_vol_ratio"] = np.where(
        cross["_spot8_val"] > 1e7, cross["_f1m_val"] / cross["_spot8_val"], np.nan
    )

    cross_cols = ["bucket_1m", "basis_pts", "basis_bps", "abs_basis_bps", "etf_spread_bps", "deriv_spot_vol_ratio"]
    mart = df.merge(cross[cross_cols], on="bucket_1m", how="left")
    mart["trade_date"] = mart["trade_date_dt"].dt.date

    out_cols = [
        "bucket_1m", "symbol", "trade_date", "event_id", "segment", "asset_group", "session_slot",
        "open_price", "high_price", "low_price", "close_price", "volume", "trading_value_vnd",
        "log_return_1m", "basis_pts", "basis_bps", "abs_basis_bps", "etf_spread_bps",
        "bvc_buy_vol", "bvc_sell_vol", "bvc_ofi", "vpin_rolling",
        "gk_volatility_bps", "amihud_illiq", "deriv_spot_vol_ratio", "is_zero_range_bar",
    ]
    mart = mart[out_cols].sort_values(["bucket_1m", "symbol"]).reset_index(drop=True)
    loader.write_mart(mart, "mart_microstructure_1m")
    return len(mart)
