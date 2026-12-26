"""
run_sql_checks.py - Chạy bộ kiểm tra SQL đối soát toàn vẹn dữ liệu trên DuckDB.
"""
from __future__ import annotations

import sys
from pathlib import Path

import duckdb

sys.stdout.reconfigure(encoding="utf-8")

PROJECT_ROOT = Path(__file__).resolve().parents[2]
ETL_DIR = PROJECT_ROOT / "02. Pipeline ETL"
DB_PATH = ETL_DIR / "data" / "etl_manifest.duckdb"
STG_1M = str(ETL_DIR / "data" / "staging" / "layer=microstructure_1m" / "**" / "*.parquet").replace("\\", "/")


def main() -> None:
    con = duckdb.connect(str(DB_PATH))
    try:
        print("=== 1. BẢO TOÀN SỐ DÒNG THEO TẦNG (etl_manifest) ===")
        df1 = con.execute("""
            SELECT
                layer,
                COUNT(*) AS files,
                SUM(CASE WHEN status = 'loaded' THEN 1 ELSE 0 END) AS loaded,
                SUM(rows_raw) AS total_raw,
                SUM(rows_staged) AS total_staged,
                SUM(rows_quarantined) AS total_quar,
                SUM(rows_raw - rows_staged - rows_quarantined) AS diff
            FROM etl_manifest
            WHERE symbol != 'ICB_ALL_SYMBOLS'
            GROUP BY layer
            ORDER BY layer
        """).df()
        print(df1.to_string(index=False))

        dup_1m = con.execute(f"""
            SELECT COUNT(*) FROM (
                SELECT source, symbol, bucket_1m
                FROM read_parquet('{STG_1M}', hive_partitioning=true)
                GROUP BY 1, 2, 3
                HAVING COUNT(*) > 1
            )
        """).fetchone()[0]

        invalid_1m = con.execute(f"""
            SELECT COUNT(*)
            FROM read_parquet('{STG_1M}', hive_partitioning=true)
            WHERE open_price <= 0 OR high_price <= 0 OR low_price <= 0 OR close_price <= 0
               OR volume < 0
               OR high_price < GREATEST(open_price, close_price) - 1e-9
               OR low_price > LEAST(open_price, close_price) + 1e-9
        """).fetchone()[0]

        print(f"\n=== 2. KIỂM TRA TOÀN VẸN STAGING 1M ===")
        print(f"  Trùng khóa (DQ-04)        : {dup_1m} dòng (kỳ vọng = 0)")
        print(f"  Vi phạm OHLC/giá (DQ-02/3): {invalid_1m} dòng (kỳ vọng = 0)")
        assert dup_1m == 0, f"Phát hiện {dup_1m} dòng trùng khóa!"
        assert invalid_1m == 0, f"Phát hiện {invalid_1m} dòng OHLC không hợp lệ!"
        print("  => SQL INTEGRITY CHECKS: ALL PASS!")
    finally:
        con.close()


if __name__ == "__main__":
    main()
