"""
macro_yahoo.py - Transformer cho Tầng 1 Vĩ mô 1D (Yahoo Finance Chart API: USDVND, DXY, VIX).
"""
from __future__ import annotations

from typing import Any

import pandas as pd

from src.transformers.base import BaseTransformer, TransformContext


class MacroYahooTransformer(BaseTransformer):
    def transform(self, raw_payload: Any, ctx: TransformContext) -> pd.DataFrame:
        results = raw_payload.get("chart", {}).get("result") or []
        if not results:
            return pd.DataFrame()
        res = results[0]
        ts = res.get("timestamp") or []
        quote = (res.get("indicators", {}).get("quote") or [{}])[0]
        if not ts:
            return pd.DataFrame()

        df = pd.DataFrame({
            "source": ctx.source,
            "symbol": ctx.symbol.upper(),
            "segment": "MACRO",
            "ts_epoch": [int(x) for x in ts],
            "open_price": quote.get("open"),
            "high_price": quote.get("high"),
            "low_price": quote.get("low"),
            "close_price": quote.get("close"),
            "volume": quote.get("volume"),
        })
        df["volume"] = pd.to_numeric(df["volume"], errors="coerce").fillna(0.0)
        for col in ("open_price", "high_price", "low_price", "close_price"):
            df[col] = pd.to_numeric(df[col], errors="coerce")

        dt_vn = pd.to_datetime(df["ts_epoch"], unit="s", utc=True).dt.tz_convert(ctx.timezone)
        df["ts_vn"] = dt_vn.dt.tz_localize(None)
        df["trade_date"] = dt_vn.dt.date
        df["ingest_batch_id"] = ctx.batch_id
        # Giữ bản ghi mới nhất cho mỗi trade_date nếu Yahoo trả về timestamp trùng ngày
        df = df.dropna(subset=["close_price"]).sort_values("ts_epoch").drop_duplicates(
            subset=["source", "symbol", "trade_date"], keep="last"
        )
        # Bù OHLC khi chỉ số (VD VND=X) chỉ có close trên 1 vài ngày
        for col in ("open_price", "high_price", "low_price"):
            df[col] = df[col].fillna(df["close_price"])
        return df.reset_index(drop=True)
