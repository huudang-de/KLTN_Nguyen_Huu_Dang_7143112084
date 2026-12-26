"""
test_etl_core.py - Bộ kiểm thử tự động (Unit & Integration Tests) cho Pipeline ETL 4 tầng:
  1. Load cấu hình YAML chuẩn typed dataclasses
  2. Chuẩn hóa đơn vị giá (DQ-06): DNSE nghìn đồng -> nhân 1000 về VND đồng; VCI giữ nguyên
  3. Kiểm tra quy tắc chất lượng DAMA-DMBOK (DQ-01..DQ-05) & cách ly lỗi sang Quarantine
  4. Kiểm tra tính lũy đẳng (Idempotency) & Rollback trên DuckDB FileRegistry
  5. Kiểm tra nguyên tắc chống rò rỉ dữ liệu trễ T-1 (DQ-08)
"""
from __future__ import annotations

import json
import sys
from datetime import date, datetime, timezone
from pathlib import Path

import pandas as pd
import pytest

ETL_DIR = Path(__file__).resolve().parents[2] / "02. Pipeline ETL"
if str(ETL_DIR) not in sys.path:
    sys.path.insert(0, str(ETL_DIR))

from src.config_loader import load_config
from src.file_registry import FileRegistry, compute_sha256
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader
from src.transformers import TransformContext, get_transformer
from src.validators.dq_rules import check_anti_leakage_t_minus_1, validate_ohlcv


def test_load_pipeline_config():
    cfg = load_config(ETL_DIR / "config" / "pipeline_config.yaml")
    assert cfg.timezone == "Asia/Ho_Chi_Minh"
    assert len(cfg.macro.symbols) == 3
    assert len(cfg.sector.indices) == 8
    assert len(cfg.events) == 3
    assert len(cfg.microstructure.all_1m_symbols) == 11  # 3 cross-segment + 8 stocks
    assert cfg.ews.macro_sector_lag_days == 1


def test_unit_normalization_dnse_vs_vci():
    # 2025-04-03 09:30:00 UTC+7 = 2025-04-03 02:30:00 UTC
    ts = int(datetime(2025, 4, 3, 2, 30, tzinfo=timezone.utc).timestamp())
    dnse_payload = {"t": [ts], "o": [46.5], "h": [47.0], "l": [46.0], "c": [46.7], "v": [10000]}
    vci_payload = {"t": [ts], "o": [46500], "h": [47000], "l": [46000], "c": [46700], "v": [10000]}

    tr = get_transformer("market")
    df_dnse = tr.transform(
        dnse_payload,
        TransformContext(Path("a.json"), "f1", "market", "dnse", "E1VFVN30", "2023_2025", "b1", segment="ETF"),
    )
    df_vci = tr.transform(
        vci_payload,
        TransformContext(Path("b.json"), "f2", "market", "vci", "E1VFVN30", "2023_2025", "b2", segment="ETF"),
    )
    assert df_dnse["close_price"].iloc[0] == pytest.approx(46700.0)
    assert df_vci["close_price"].iloc[0] == pytest.approx(46700.0)


def test_dq_rules_quarantine_bad_rows():
    # 1 dòng chuẩn trong phiên sáng (09:30 VN), 1 dòng high < low (DQ-03), 1 dòng giá âm (DQ-02), 1 dòng ngoài phiên (12:05 VN, DQ-05)
    ts_ok = int(datetime(2025, 4, 3, 2, 30, tzinfo=timezone.utc).timestamp())     # 09:30 VN
    ts_bad_ohlc = int(datetime(2025, 4, 3, 2, 31, tzinfo=timezone.utc).timestamp())  # 09:31 VN
    ts_neg = int(datetime(2025, 4, 3, 2, 32, tzinfo=timezone.utc).timestamp())    # 09:32 VN
    ts_lunch = int(datetime(2025, 4, 3, 5, 5, tzinfo=timezone.utc).timestamp())   # 12:05 VN (giờ nghỉ trưa)

    payload = {
        "t": [ts_ok, ts_bad_ohlc, ts_neg, ts_lunch],
        "o": [1300.0, 1300.0, -5.0, 1300.0],
        "h": [1305.0, 1290.0, 1305.0, 1305.0],
        "l": [1298.0, 1310.0, 1295.0, 1298.0],
        "c": [1302.0, 1300.0, 1300.0, 1301.0],
        "v": [500, 500, 500, 500],
    }
    tr = get_transformer("microstructure_1m")
    df = tr.transform(
        payload,
        TransformContext(Path("f.json"), "m1", "microstructure_1m", "vci", "VN30F1M", "E2_2025_04", "b1", segment="DERIV"),
    )
    res = validate_ohlcv(df, is_intraday_1m=True)
    assert res.summary["valid"] == 1
    assert res.summary["quarantined"] == 3
    err_codes = " ".join(res.quarantine_df["dq_error_code"].tolist())
    assert "DQ03_OHLC_INCONSISTENT" in err_codes
    assert "DQ02_INVALID_PRICE_VOL" in err_codes
    assert "DQ05_OUT_OF_SESSION" in err_codes


def test_file_registry_idempotency_and_parquet_write(tmp_path: Path):
    raw_file = tmp_path / "sample.json"
    raw_file.write_text(json.dumps({"t": [1], "c": [100]}), encoding="utf-8")
    h = compute_sha256(raw_file)

    reg = FileRegistry(tmp_path / "manifest.duckdb")
    reg.register_download(
        file_id="microstructure_1m__vci__VN30F1M__E2_2025_04",
        batch_id="b_001",
        layer="microstructure_1m",
        source="vci",
        symbol="VN30F1M",
        period="E2_2025_04",
        file_path=str(raw_file),
        source_url="https://example.local",
        file_hash=h,
        file_date=date(2025, 4, 15),
        rows_raw=1,
    )
    assert not reg.is_hash_loaded("microstructure_1m__vci__VN30F1M__E2_2025_04", h)
    reg.update_ingest_result("b_001", status="loaded", rows_raw=1, rows_staged=1, rows_quarantined=0)
    assert reg.is_hash_loaded("microstructure_1m__vci__VN30F1M__E2_2025_04", h)

    found = reg.find_batch_by_date("microstructure_1m__vci__VN30F1M__E2_2025_04", date(2025, 4, 20))
    assert found is not None and found["batch_id"] == "b_001"

    loader = ParquetLakehouseLoader(tmp_path / "stg", tmp_path / "mart", tmp_path / "quar")
    df = pd.DataFrame({"symbol": ["VN30F1M"], "close_price": [1317.0]})
    loader.write_staging_partition(df, "microstructure_1m", "vci", "VN30F1M", "E2_2025_04")
    # Ghi lại lần 2 (idempotent atomic overwrite) phải vẫn đúng 1 dòng
    loader.write_staging_partition(df, "microstructure_1m", "vci", "VN30F1M", "E2_2025_04")
    read_back = loader.read_staging("microstructure_1m", source="vci", symbol="VN30F1M")
    assert len(read_back) == 1


def test_dq08_anti_leakage_t_minus_1():
    ok_df = pd.DataFrame({
        "trade_date": ["2025-04-03", "2025-04-04"],
        "macro_lag_date": ["2025-04-02", "2025-04-03"],
        "sector_lag_date": ["2025-04-02", "2025-04-03"],
    })
    passed, viols = check_anti_leakage_t_minus_1(ok_df)
    assert passed and viols == 0

    leaky_df = pd.DataFrame({
        "trade_date": ["2025-04-03"],
        "macro_lag_date": ["2025-04-03"],  # Rò rỉ cùng ngày T!
        "sector_lag_date": ["2025-04-02"],
    })
    passed2, viols2 = check_anti_leakage_t_minus_1(leaky_df)
    assert not passed2 and viols2 == 1
