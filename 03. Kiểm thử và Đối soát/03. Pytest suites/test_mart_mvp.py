"""
test_mart_mvp.py - Kiểm thử tự động toàn vẹn Star Schema, Grain, không nhân dòng khi JOIN
và miền giá trị toán học của 4 bảng Dim + 3 bảng Data Mart (Tuần 3 MVP).
"""
from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd
import pytest

PROJECT_ROOT = Path(__file__).resolve().parents[2]
MART_DIR = PROJECT_ROOT / "02. Pipeline ETL" / "data" / "mart"


def _p(name: str) -> Path:
    return MART_DIR / f"{name}.parquet"


def test_all_7_star_schema_parquets_exist():
    expected = [
        "dim_date", "dim_sector_icb", "dim_symbol", "dim_event_phase",
        "mart_macro_market_1d", "mart_sector_1d", "mart_microstructure_1m",
    ]
    for tbl in expected:
        p = _p(tbl)
        assert p.exists() and p.stat().st_size > 0, f"Thiếu bảng Mart: {p}"


def test_star_schema_join_no_fanout():
    """Quy tắc C8 Khoa KTS: JOIN bảng Fact với toàn bộ bảng Dim KHÔNG làm nhân bản hoặc mất dòng."""
    con = duckdb.connect()
    try:
        m_1m = str(_p("mart_microstructure_1m")).replace("\\", "/")
        d_date = str(_p("dim_date")).replace("\\", "/")
        d_sym = str(_p("dim_symbol")).replace("\\", "/")
        d_ev = str(_p("dim_event_phase")).replace("\\", "/")

        base_cnt = con.execute(f"SELECT COUNT(*) FROM read_parquet('{m_1m}')").fetchone()[0]
        joined_cnt = con.execute(f"""
            SELECT COUNT(*)
            FROM read_parquet('{m_1m}') f
            INNER JOIN read_parquet('{d_date}') dd ON f.trade_date = dd.trade_date
            INNER JOIN read_parquet('{d_sym}') ds ON f.symbol = ds.symbol
            INNER JOIN read_parquet('{d_ev}') de ON f.event_id = de.event_id
        """).fetchone()[0]
        assert joined_cnt == base_cnt, f"Lệch số dòng sau JOIN Star Schema: {joined_cnt} vs {base_cnt}"

        # Kiểm tra khóa duy nhất (bucket_1m, symbol) trên mart_microstructure_1m
        dup_cnt = con.execute(f"""
            SELECT COUNT(*) FROM (
                SELECT bucket_1m, symbol FROM read_parquet('{m_1m}')
                GROUP BY 1, 2 HAVING COUNT(*) > 1
            )
        """).fetchone()[0]
        assert dup_cnt == 0
    finally:
        con.close()


def test_multisource_coalesce_recovered_vn30_2025_04_03():
    """Xác nhận cơ chế fallback VNDirect đã khôi phục phiên 2025-04-03 bị thiếu trên DNSE."""
    df = pd.read_parquet(_p("mart_macro_market_1d"))
    df["td"] = pd.to_datetime(df["trade_date"]).dt.strftime("%Y-%m-%d")
    row = df[(df["symbol"] == "VN30") & (df["td"] == "2025-04-03")]
    assert len(row) == 1
    assert row["close_val"].iloc[0] == pytest.approx(1283.18, abs=0.1)
    assert row["source"].iloc[0] == "vndirect_fallback"


def test_sector_absorption_ratio_bounds():
    df = pd.read_parquet(_p("mart_sector_1d"))
    ar = df["absorption_ratio_60d"].dropna()
    assert len(ar) > 5000
    assert (ar > 0.0).all() and (ar <= 1.000001).all()
    assert df["sectors_down_gt2pct"].between(0, 8).all()


def test_microstructure_1m_math_bounds_and_no_cross_event_jump():
    df = pd.read_parquet(_p("mart_microstructure_1m"))
    # Không còn lỗi nhảy lợi suất xuyên sự kiện (như +57.8% trước khi sửa shift nội phiên)
    ret = df["log_return_1m"].dropna()
    assert ret.abs().max() < 0.12, f"Phát hiện lợi suất 1m bất thường: {ret.abs().max():.4f}"

    assert (df["gk_volatility_bps"].dropna() >= 0).all()
    assert df["bvc_ofi"].dropna().between(-1.0001, 1.0001).all()
    vpin = df["vpin_rolling"].dropna()
    assert len(vpin) > 300_000
    assert vpin.between(0.0, 1.0001).all()
    assert df["basis_pts"].notna().sum() > 350_000
