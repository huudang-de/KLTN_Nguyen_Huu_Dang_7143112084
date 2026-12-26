"""
market_1d.py - Transformer cho Tầng 2 Thị trường chung 1D (DNSE & VNDirect DChart)
và Tầng 3 Chỉ số Ngành 1D (VCI).
Tự động chuẩn hóa đơn vị giá cổ phiếu/ETF (DNSE/VNDirect tính theo nghìn đồng -> nhân 1000 về VND).
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from src.transformers.base import BaseTransformer, TransformContext

INDEX_OR_DERIV_SEGMENTS = {"INDEX", "DERIV", "SECTOR"}


class Ohlcv1DTransformer(BaseTransformer):
    def transform(self, raw_payload: Any, ctx: TransformContext) -> pd.DataFrame:
        if not isinstance(raw_payload, dict) or not raw_payload.get("t"):
            return pd.DataFrame()

        ts = [int(x) for x in raw_payload["t"]]
        # Quy tắc chuẩn hóa đơn vị DQ-06: DNSE và VNDirect trả cổ phiếu/ETF theo nghìn đồng
        price_scale = 1000.0 if (ctx.source in {"dnse", "vndirect"} and ctx.segment not in INDEX_OR_DERIV_SEGMENTS) else 1.0

        df = pd.DataFrame({
            "source": ctx.source,
            "symbol": ctx.symbol.upper(),
            "segment": ctx.segment,
            "ts_epoch": ts,
            "open_price": pd.to_numeric(raw_payload.get("o"), errors="coerce") * price_scale,
            "high_price": pd.to_numeric(raw_payload.get("h"), errors="coerce") * price_scale,
            "low_price": pd.to_numeric(raw_payload.get("l"), errors="coerce") * price_scale,
            "close_price": pd.to_numeric(raw_payload.get("c"), errors="coerce") * price_scale,
            "volume": pd.to_numeric(pd.Series(raw_payload.get("v")), errors="coerce").fillna(0.0),
        })
        dt_vn = pd.to_datetime(df["ts_epoch"], unit="s", utc=True).dt.tz_convert(ctx.timezone)
        df["ts_vn"] = dt_vn.dt.tz_localize(None)
        df["trade_date"] = dt_vn.dt.date
        df["ingest_batch_id"] = ctx.batch_id
        df = df.sort_values("ts_epoch").drop_duplicates(
            subset=["source", "symbol", "trade_date"], keep="last"
        )
        return df.reset_index(drop=True)
