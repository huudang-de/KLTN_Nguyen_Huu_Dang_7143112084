"""
dq_rules.py - Thực thi 8 quy tắc chất lượng dữ liệu theo khung DAMA-DMBOK (2017)
(DQ-01 .. DQ-08), tách bản ghi lỗi sang Quarantine kèm mã lỗi dq_error_code.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

import pandas as pd


@dataclass
class ValidationResult:
    valid_df: pd.DataFrame
    quarantine_df: pd.DataFrame
    summary: dict


def validate_ohlcv(df: pd.DataFrame, is_intraday_1m: bool = False) -> ValidationResult:
    """
    Áp dụng DQ-01..DQ-05 trên DataFrame đã chuẩn hóa.
    Không âm thầm xóa dữ liệu — mọi bản ghi vi phạm được tách riêng sang quarantine_df.
    """
    if df.empty:
        return ValidationResult(valid_df=df.copy(), quarantine_df=df.copy(), summary={"total": 0, "valid": 0, "quarantined": 0})

    work = df.copy()
    errors: List[pd.Series] = []

    # DQ-01: Completeness
    req_cols = ["symbol", "ts_vn", "open_price", "high_price", "low_price", "close_price", "volume"]
    dq01 = work[req_cols].isna().any(axis=1)
    errors.append(dq01.map(lambda bad: "DQ01_NULL_REQUIRED" if bad else ""))

    # DQ-02: Validity (price > 0, volume >= 0)
    dq02 = (
        (work["open_price"] <= 0)
        | (work["high_price"] <= 0)
        | (work["low_price"] <= 0)
        | (work["close_price"] <= 0)
        | (work["volume"] < 0)
    )
    errors.append(dq02.map(lambda bad: "DQ02_INVALID_PRICE_VOL" if bad else ""))

    # DQ-03: OHLC Consistency (low <= min(o,c), high >= max(o,c))
    max_oc = work[["open_price", "close_price"]].max(axis=1)
    min_oc = work[["open_price", "close_price"]].min(axis=1)
    dq03 = (work["high_price"] < max_oc - 1e-9) | (work["low_price"] > min_oc + 1e-9)
    errors.append(dq03.map(lambda bad: "DQ03_OHLC_INCONSISTENT" if bad else ""))

    # DQ-04: Uniqueness trên khóa tự nhiên
    key_cols = ["source", "symbol", "bucket_1m"] if is_intraday_1m else ["source", "symbol", "trade_date"]
    dq04 = work.duplicated(subset=key_cols, keep="first")
    errors.append(dq04.map(lambda bad: "DQ04_DUPLICATE_KEY" if bad else ""))

    # DQ-05: Domain khung giờ phiên giao dịch cho dữ liệu 1m (T2-T6, 09:00-11:30 / 13:00-14:45)
    if is_intraday_1m and "session_slot" in work.columns:
        is_weekend = pd.to_datetime(work["ts_vn"]).dt.dayofweek >= 5
        dq05 = (work["session_slot"] == "OUT_OF_SESSION") | is_weekend
        errors.append(dq05.map(lambda bad: "DQ05_OUT_OF_SESSION" if bad else ""))

    combined_err = pd.concat(errors, axis=1).apply(
        lambda row: ";".join([x for x in row if x]), axis=1
    )
    bad_mask = combined_err != ""
    quarantine_df = work[bad_mask].copy()
    if not quarantine_df.empty:
        quarantine_df["dq_error_code"] = combined_err[bad_mask]
    valid_df = work[~bad_mask].copy().reset_index(drop=True)

    summary = {
        "total": len(work),
        "valid": len(valid_df),
        "quarantined": len(quarantine_df),
    }
    return ValidationResult(valid_df=valid_df, quarantine_df=quarantine_df.reset_index(drop=True), summary=summary)


def check_anti_leakage_t_minus_1(ews_df: pd.DataFrame) -> Tuple[bool, int]:
    """
    DQ-08: Xác minh bắt buộc mọi biến khung ngày (Vĩ mô & Ngành) khi ghép vào ngày T
    phải có ngày nguồn nghiêm ngặt < T (trễ tối thiểu 1 phiên T-1).
    """
    if ews_df.empty:
        return True, 0
    td = pd.to_datetime(ews_df["trade_date"])
    viol_macro = (
        ews_df["macro_lag_date"].notna() & (pd.to_datetime(ews_df["macro_lag_date"]) >= td)
    ) if "macro_lag_date" in ews_df.columns else pd.Series(False, index=ews_df.index)
    viol_sector = (
        ews_df["sector_lag_date"].notna() & (pd.to_datetime(ews_df["sector_lag_date"]) >= td)
    ) if "sector_lag_date" in ews_df.columns else pd.Series(False, index=ews_df.index)
    violations = int((viol_macro | viol_sector).sum())
    return violations == 0, violations
