"""
ohlcv_1m.py - Transformer cho Tầng 4 Vi cấu trúc cấp 1 phút (VCI & đối soát DNSE).
Chuẩn hóa múi giờ UTC+7, đơn vị giá, và phân loại khung phiên giao dịch HOSE/HNX
(ATO, MORNING, AFTERNOON, ATC).
"""
from __future__ import annotations

from typing import Any

import numpy as np
import pandas as pd

from src.transformers.base import BaseTransformer, TransformContext

INDEX_OR_DERIV_SEGMENTS = {"INDEX", "DERIV"}


def _classify_vn_session(ts_series: pd.Series) -> pd.Series:
    hhmm = ts_series.dt.hour * 100 + ts_series.dt.minute
    conditions = [
        (hhmm >= 900) & (hhmm < 915),
        (hhmm >= 915) & (hhmm <= 1130),
        (hhmm >= 1300) & (hhmm < 1430),
        (hhmm >= 1430) & (hhmm <= 1445),
    ]
    choices = ["ATO", "MORNING", "AFTERNOON", "ATC"]
    return pd.Series(np.select(conditions, choices, default="OUT_OF_SESSION"), index=ts_series.index)


class Ohlcv1MTransformer(BaseTransformer):
    def transform(self, raw_payload: Any, ctx: TransformContext) -> pd.DataFrame:
        if not isinstance(raw_payload, dict) or not raw_payload.get("t"):
            return pd.DataFrame()

        ts = [int(x) for x in raw_payload["t"]]
        price_scale = 1000.0 if (ctx.source == "dnse" and ctx.segment not in INDEX_OR_DERIV_SEGMENTS) else 1.0

        df = pd.DataFrame({
            "source": ctx.source,
            "symbol": ctx.symbol.upper(),
            "segment": ctx.segment,
            "event_id": ctx.period,
            "ts_epoch": ts,
            "open_price": pd.to_numeric(raw_payload.get("o"), errors="coerce") * price_scale,
            "high_price": pd.to_numeric(raw_payload.get("h"), errors="coerce") * price_scale,
            "low_price": pd.to_numeric(raw_payload.get("l"), errors="coerce") * price_scale,
            "close_price": pd.to_numeric(raw_payload.get("c"), errors="coerce") * price_scale,
            "volume": pd.to_numeric(pd.Series(raw_payload.get("v")), errors="coerce").fillna(0.0),
        })
        dt_vn = pd.to_datetime(df["ts_epoch"], unit="s", utc=True).dt.tz_convert(ctx.timezone)
        df["ts_vn"] = dt_vn.dt.tz_localize(None)
        df["bucket_1m"] = df["ts_vn"].dt.floor("min")
        df["trade_date"] = dt_vn.dt.date
        df["year_month"] = df["ts_vn"].dt.strftime("%Y-%m")
        df["session_slot"] = _classify_vn_session(df["ts_vn"])
        df["ingest_batch_id"] = ctx.batch_id

        df = df.sort_values("ts_epoch").drop_duplicates(
            subset=["source", "symbol", "bucket_1m"], keep="last"
        )
        return df.reset_index(drop=True)
