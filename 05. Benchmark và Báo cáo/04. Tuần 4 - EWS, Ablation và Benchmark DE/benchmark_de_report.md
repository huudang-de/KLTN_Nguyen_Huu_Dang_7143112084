# BÁO CÁO BENCHMARK HIỆU NĂNG DATA ENGINEERING (TUẦN 4 — NFR-01 & NFR-05)

- **Số lần lặp mỗi kịch bản S1–S4:** `3` lần (báo cáo giá trị trung vị).
- **Hệ số tăng tốc trung bình (`DuckDB + Parquet ZSTD` vs `Pandas + CSV`):** **`24.59x`**.
- **Tiết kiệm dung lượng đĩa (Parquet ZSTD vs CSV):** **`82.4%`** (`23.25 MB` vs `131.99 MB`, tỷ lệ nén **`5.68x`**).
- **Kiểm thử tăng tải mức `10x` (`4,347,550` dòng ~ 110 mã):** DuckDB xử lý trong **`0.21s`** vs Pandas **`25.28s`** (**tăng tốc `119.1x`**), RAM OS RSS tăng **`45.5 MB`** vs **`2738.5 MB`**, đĩa **`212.2 MB`** vs **`1336.1 MB`**.
- **Đối khớp kết quả giữa 2 động cơ:** **`4/4` kịch bản S1–S4 & `4/4` mức tải khớp 100%**.

## 1. Bảng So sánh Hiệu năng Thực thi & RAM đỉnh (S1–S4 ở tải thực tế 1x)

| scenario_id    | description                                      |   duckdb_time_med_s |   pandas_time_med_s |   speedup_x |   duckdb_peak_py_mb |   pandas_peak_py_mb |   duckdb_rss_delta_mb |   pandas_rss_delta_mb | exact_match   |
|:---------------|:-------------------------------------------------|--------------------:|--------------------:|------------:|--------------------:|--------------------:|----------------------:|----------------------:|:--------------|
| S1_Scan_Filter | Quét 434.755 dòng & lọc phiên khớp lệnh          |              0.0792 |              2.7056 |       34.15 |                0    |              282.12 |                 11.21 |                272.38 | True          |
| S2_GroupBy_KPI | Tổng hợp đa chiều 3 khóa & 4 KPI vi cấu trúc     |              0.094  |              2.2344 |       23.76 |                0.29 |              282.12 |                 19.14 |                270.49 | True          |
| S3_Star_Join   | Star Schema JOIN 4 bảng (Fact + 3 Dim) & GroupBy |              0.1186 |              3.3911 |       28.59 |                0.22 |              515.68 |                 15.56 |                479.38 | True          |
| S4_Window_15m  | Window Function 15 phút & lọc Basis >= 30 bps    |              0.2299 |              2.7221 |       11.84 |                0.15 |              282.12 |                 74.19 |                276.25 | True          |

> *Ghi chú phương pháp đo RAM:* `peak_py_mb` đo đỉnh Python heap (`tracemalloc` — phản ánh bộ nhớ vật thể Python/Pandas được cấp phát; DuckDB xử lý trực tiếp trên engine C++ dạng cột nên gần như không chiếm Python heap), còn `rss_delta_mb` đo mức tăng đỉnh RAM vật lý của tiến trình hệ điều hành (`psutil` lấy mẫu 5ms/lần).

## 2. Kiểm thử Tăng tải (Scalability Stress Test: `1x → 2x → 5x → 10x`, mở rộng 11 → 110 mã)

| scale_factor   |   n_symbols |   n_rows |   parquet_zstd_mb |   csv_raw_mb |   duckdb_time_s |   pandas_time_s |   speedup_x |   duckdb_rss_delta_mb |   pandas_rss_delta_mb | exact_match   |
|:---------------|------------:|---------:|------------------:|-------------:|----------------:|----------------:|------------:|----------------------:|----------------------:|:--------------|
| 1x             |          11 |   434755 |             23.23 |       131.95 |          0.0873 |          2.1916 |       25.1  |                  8.44 |                260    | True          |
| 2x             |          22 |   869510 |             42.8  |       267.22 |          0.1326 |          5.3352 |       40.25 |                 10.31 |                565.55 | True          |
| 5x             |          55 |  2173775 |            106.07 |       668.05 |          0.1474 |         12.5208 |       84.96 |                 23.37 |               1443    | True          |
| 10x            |         110 |  4347550 |            212.19 |      1336.09 |          0.2124 |         25.2842 |      119.06 |                 45.52 |               2738.54 | True          |

## 3. So sánh Dung lượng Lưu trữ Đĩa (`Parquet ZSTD` vs `CSV` ở tải 1x)

| table_name             |   rows |   parquet_zstd_mb |   csv_raw_mb |   compression_ratio_x |   disk_saving_pct |
|:-----------------------|-------:|------------------:|-------------:|----------------------:|------------------:|
| mart_microstructure_1m | 434755 |            23.231 |      131.951 |                  5.68 |             82.39 |
| dim_date               |   1096 |             0.008 |        0.036 |                  4.8  |             79.15 |
| dim_symbol             |     18 |             0.006 |        0.002 |                  0.27 |           -269.87 |
| dim_event_phase        |      3 |             0.005 |        0     |                  0.09 |          -1000.65 |
| TOTAL_4_TABLES         | 435872 |            23.25  |      131.989 |                  5.68 |             82.38 |

## 4. Biểu đồ đính kèm
- `benchmark_de_comparison.png`: So sánh thời gian thực thi, hệ số tăng tốc, RAM đỉnh và dung lượng đĩa trên S1–S4.
- `benchmark_de_scaling.png`: Đường cong mở rộng tải `1x → 10x` (`435K → 4,35M` dòng) về độ trễ, RAM OS RSS và dung lượng đĩa.