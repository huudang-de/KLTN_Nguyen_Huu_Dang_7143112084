-- ============================================================================
-- reconcile_checks.sql - Bộ truy vấn SQL DuckDB đối soát chất lượng & toàn vẹn
-- Chạy trên: 02. Pipeline ETL/data/etl_manifest.duckdb & Staging Parquet
-- ============================================================================

-- 1. Kiểm tra tổng hợp trạng thái nạp theo từng tầng trong etl_manifest
SELECT
    layer,
    COUNT(*) AS total_files,
    SUM(CASE WHEN status = 'loaded' THEN 1 ELSE 0 END) AS loaded_files,
    SUM(rows_raw) AS total_raw,
    SUM(rows_staged) AS total_staged,
    SUM(rows_quarantined) AS total_quarantined,
    SUM(rows_raw - rows_staged - rows_quarantined) AS diff_raw_vs_out
FROM etl_manifest
WHERE symbol != 'ICB_ALL_SYMBOLS'
GROUP BY layer
ORDER BY layer;

-- 2. Kiểm tra tính duy nhất khóa chính trên toàn bộ Staging 1m (kỳ vọng = 0 dòng)
SELECT source, symbol, bucket_1m, COUNT(*) AS dup_cnt
FROM read_parquet('data/staging/layer=microstructure_1m/**/*.parquet', hive_partitioning=true)
GROUP BY source, symbol, bucket_1m
HAVING COUNT(*) > 1;

-- 3. Kiểm tra vi phạm quy tắc OHLC & giá âm trên Staging 1m (kỳ vọng = 0 dòng)
SELECT COUNT(*) AS invalid_ohlc_rows
FROM read_parquet('data/staging/layer=microstructure_1m/**/*.parquet', hive_partitioning=true)
WHERE open_price <= 0 OR high_price <= 0 OR low_price <= 0 OR close_price <= 0
   OR volume < 0
   OR high_price < GREATEST(open_price, close_price) - 1e-9
   OR low_price > LEAST(open_price, close_price) + 1e-9;

-- 4. Kiểm tra kết quả đối soát chéo đa nguồn mới nhất trong reconciliation_log
SELECT
    symbol, timeframe, period, source_primary, source_secondary,
    matched_timestamps, exact_close_match_pct, max_abs_close_diff,
    exact_vol_match_pct, mean_abs_vol_diff, status
FROM reconciliation_log
ORDER BY timeframe, symbol, period;
