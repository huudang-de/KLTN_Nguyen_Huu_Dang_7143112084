# BẢNG SỐ LIỆU CHỐT TOÀN KHÓA LUẬN (MỐC FREEZE – TUẦN 5)

- **Thời điểm đóng băng (FREEZE):** `2026-12-22 15:04:40` (không chỉnh sửa tham số mô hình sau mốc này).
- **Tổng số tệp đã khóa mã băm SHA-256:** `36` tệp (`8` Parquet Star Schema + `16` bảng CSV + `12` biểu đồ PNG — lưu tại `FREEZE_MANIFEST_SHA256.csv`).
- **Mục đích:** Làm nguồn số liệu gốc duy nhất (*Single Source of Truth*) bảo đảm đồng bộ 100% giữa Mở đầu → Chương 1–4 → Kết luận → Dashboard Power BI → Slide bảo vệ (Mẫu E6 Khoa KTS).

---

## 1. Số liệu Data Engineering, Bảo toàn Dòng & Star Schema (Chương 2 & 3.1)
- **Dữ liệu nguồn thô đóng băng SHA-256:** `61/61` tệp thật (0 lỗi); trong đó `60` tệp chuỗi thời gian đã nạp Staging.
- **Đối soát bảo toàn số dòng (`rows_raw == rows_staged + rows_quarantined`):**
  - Tổng dòng đọc thô (`rows_raw`): **`535,969`**
  - Tổng dòng sạch nạp Staging (`rows_staged`): **`535,928`**
  - Tổng dòng lỗi cách ly Quarantine (`rows_quarantined`): **`41`** (`40` dòng `USDVND` lỗi `DQ03_OHLC_INCONSISTENT` + `1` dòng `VN30F1M` lỗi `DQ05_OUT_OF_SESSION`)
  - Sai lệch bảo toàn: **`0` dòng (0%)**; chạy lại `--mode incremental` skip `60/60` tệp (`delta = 0`).
- **Đối soát chéo đa nguồn:** `9` cặp (`7 PASS / 2 WARN`); `VN30F1M (1m)` VCI vs DNSE khớp giá **`99,52%–99,87%`** và khớp volume **`98,40%–99,57%`**; tự động bổ khuyết phiên `VN30 2025-04-03` bị thiếu trên DNSE bằng nguồn `VNDirect` (độ khớp giá `99,46%`).
- **Kiểm thử tự động (`pytest`):** **`18/18` PASS** (gồm `DQ-01..DQ-08`, Star Schema không nhân dòng, hồi quy chống rò rỉ E2/E3 không đổi trọng số E1, tiêm lỗi 6 dòng có nhãn).

### Bảng 8 tệp Star Schema Parquet (ZSTD) kết nối trực tiếp Power BI:

| table_name             | role             |   rows |   columns |   size_kb | sha256_short     |
|:-----------------------|:-----------------|-------:|----------:|----------:|:-----------------|
| dim_date               | Dimension        |   1096 |         6 |      7.76 | d70d34a040932ec2 |
| dim_event_phase        | Dimension        |      3 |         7 |      4.97 | 642692605c2cc87a |
| dim_sector_icb         | Dimension        |      8 |         4 |      3.3  | e788803e850db47b |
| dim_symbol             | Dimension        |     18 |         9 |      6.5  | cad862157467f240 |
| mart_ews_1m            | Fact / Data Mart |  42383 |        31 |   3708.56 | 85c0282f1ffba428 |
| mart_macro_market_1d   | Fact / Data Mart |   7270 |        14 |    407.28 | 9d284d78e4b7894c |
| mart_microstructure_1m | Fact / Data Mart | 434755 |        26 |  23788.3  | 41a79ca6ba9a8124 |
| mart_sector_1d         | Fact / Data Mart |   5976 |        10 |    196.69 | 0d1fbd0e4dabacd0 |

---

## 2. Số liệu Benchmark Hiệu năng DE & Kiểm thử Tăng tải 1x → 10x (Chương 3.1)
- **4 kịch bản thực tế S1–S4 (tải `1x`, lặp 3 lần lấy trung vị):** Tăng tốc TB **`24.59x`**, đối khớp kết quả **`4/4` = 100%**, tiết kiệm đĩa **`82.4%`** (`23.25 MB` Parquet ZSTD vs `131.99 MB` CSV).
- **Kiểm thử tăng tải mức `10x` (`4,347,550` dòng ~ 110 mã toàn rổ VN100):**
  - Thời gian: DuckDB **`0.21s`** vs Pandas **`25.28s`** (**tăng tốc `119.1x`**).
  - RAM vật lý OS RSS tăng đỉnh: DuckDB **`45.5 MB`** vs Pandas **`2738.5 MB`** (**nhẹ RAM hơn `60.2x`**).
  - Đĩa: Parquet ZSTD **`212.2 MB`** vs CSV **`1336.1 MB`** (tiết kiệm **`84.1%`**).

| scale_factor   |   n_symbols |   n_rows |   parquet_zstd_mb |   csv_raw_mb |   duckdb_time_s |   pandas_time_s |   speedup_x |   duckdb_rss_delta_mb |   pandas_rss_delta_mb | exact_match   |
|:---------------|------------:|---------:|------------------:|-------------:|----------------:|----------------:|------------:|----------------------:|----------------------:|:--------------|
| 1x             |          11 |   434755 |             23.23 |       131.95 |          0.0873 |          2.1916 |       25.1  |                  8.44 |                260    | True          |
| 2x             |          22 |   869510 |             42.8  |       267.22 |          0.1326 |          5.3352 |       40.25 |                 10.31 |                565.55 | True          |
| 5x             |          55 |  2173775 |            106.07 |       668.05 |          0.1474 |         12.5208 |       84.96 |                 23.37 |               1443    | True          |
| 10x            |         110 |  4347550 |            212.19 |      1336.09 |          0.2124 |         25.2842 |      119.06 |                 45.52 |               2738.54 | True          |

---

## 3. Số liệu Cảnh báo sớm KLR (1998), Ablation Study & Độ nhạy `1m` vs `5m` (Chương 3.3)
- **Kiểm soát chống rò rỉ dữ liệu:** `DQ-08` = **`0` vi phạm** trên toàn bộ `42.383` dòng `mart_ews_1m.parquet`; cách ly `5` phiên embargo/sự kiện (`3.420` dòng); tham số & trọng số `1/NSR` khóa cứng 100% từ Sự kiện 1 (`15/04/2024`, `persistence = 3` phút).
- **Ablation Study ngoài mẫu (`E2_2025_04`, `E3_2025_10`, `OOS_E2_E3`):**

| event_scope   | model            |   tpr_yellow_plus |   far_yellow_plus |   nsr_yellow_plus |   far_red |   pr_auc |   roc_auc |
|:--------------|:-----------------|------------------:|------------------:|------------------:|----------:|---------:|----------:|
| E2_2025_04    | Baseline_VaR_Vol |            0.2242 |            0.018  |            0.0802 |    0.0102 |   0.2255 |    0.647  |
| E2_2025_04    | M1_Micro_1m      |            0.1788 |            0.0936 |            0.5235 |    0.0056 |   0.1201 |    0.6066 |
| E2_2025_04    | M2_Full_4Layer   |            0.1826 |            0.0425 |            0.2327 |    0.0136 |   0.1716 |    0.699  |
| E3_2025_10    | Baseline_VaR_Vol |            0.0998 |            0.0331 |            0.3318 |    0.0235 |   0.1544 |    0.5791 |
| E3_2025_10    | M1_Micro_1m      |            0.1493 |            0.0971 |            0.6503 |    0.0119 |   0.1585 |    0.6407 |
| E3_2025_10    | M2_Full_4Layer   |            0.0849 |            0.0547 |            0.644  |    0.0181 |   0.1682 |    0.6639 |
| OOS_E2_E3     | Baseline_VaR_Vol |            0.1445 |            0.0255 |            0.1764 |    0.0168 |   0.1723 |    0.5979 |
| OOS_E2_E3     | M1_Micro_1m      |            0.1599 |            0.0954 |            0.5962 |    0.0087 |   0.1344 |    0.628  |
| OOS_E2_E3     | M2_Full_4Layer   |            0.1201 |            0.0486 |            0.4044 |    0.0158 |   0.1608 |    0.6737 |

- **Kiểm định phi tham số (OOS):** Mann–Whitney U (`M2` Stress vs Normal) `p = 4.01e-162`; Kruskal–Wallis giữa 3 mức `GREEN / YELLOW / RED` trên `|Basis|`, `VPIN`, `GK Vol` và `VN30 %` đều đạt `p < 1e-58`.
- **Kiểm định độ nhạy `1m` vs `5m` (*Zhang et al., 2005* — OOS gộp E2+E3):**

| timeframe   | model            |   n_bars_eval |   tpr_yellow_plus |   far_yellow_plus |   nsr_yellow_plus |   pr_auc |
|:------------|:-----------------|--------------:|------------------:|------------------:|------------------:|---------:|
| 1m          | Baseline_VaR_Vol |         25970 |            0.1445 |            0.0255 |            0.1764 |   0.1723 |
| 1m          | M1_Micro_1m      |         25970 |            0.1599 |            0.0954 |            0.5962 |   0.1344 |
| 1m          | M2_Full_4Layer   |         25970 |            0.1201 |            0.0486 |            0.4044 |   0.1608 |
| 5m          | Baseline_VaR_Vol |          5450 |            0.1995 |            0.0327 |            0.1638 |   0.1955 |
| 5m          | M1_Micro_1m      |          5450 |            0.2459 |            0.1221 |            0.4966 |   0.152  |
| 5m          | M2_Full_4Layer   |          5450 |            0.181  |            0.0578 |            0.3193 |   0.1895 |

- **Thời gian cảnh báo sớm (*Lead Time*) trong 3 ngày cú sốc:**

| event_id   | shock_date   | model            | first_breach_neg2pct_ts   | first_yellow_ts     | first_red_ts        |   lead_yellow_to_breach_min |   prev_day_warn_pct |
|:-----------|:-------------|:-----------------|:--------------------------|:--------------------|:--------------------|----------------------------:|--------------------:|
| E1_2024_04 | 2024-04-15   | Baseline_VaR_Vol | 2024-04-15 14:18:00       | 2024-04-15 09:52:00 | 2024-04-15 14:15:00 |                         177 |                 0   |
| E1_2024_04 | 2024-04-15   | M1_Micro_1m      | 2024-04-15 14:18:00       | 2024-04-15 09:15:00 | 2024-04-15 14:12:00 |                         214 |                13.2 |
| E1_2024_04 | 2024-04-15   | M2_Full_4Layer   | 2024-04-15 14:18:00       | 2024-04-15 09:15:00 | 2024-04-15 09:15:00 |                         214 |                13.6 |
| E2_2025_04 | 2025-04-03   | Baseline_VaR_Vol | 2025-04-03 09:15:00       | 2025-04-03 09:22:00 | 2025-04-03 09:24:00 |                          -7 |                 0   |
| E2_2025_04 | 2025-04-03   | M1_Micro_1m      | 2025-04-03 09:15:00       | 2025-04-03 09:20:00 | 2025-04-03 09:48:00 |                          -5 |                19.3 |
| E2_2025_04 | 2025-04-03   | M2_Full_4Layer   | 2025-04-03 09:15:00       | 2025-04-03 09:21:00 | 2025-04-03 09:38:00 |                          -6 |                19.3 |
| E3_2025_10 | 2025-10-20   | Baseline_VaR_Vol | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                 7.5 |
| E3_2025_10 | 2025-10-20   | M1_Micro_1m      | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                13.6 |
| E3_2025_10 | 2025-10-20   | M2_Full_4Layer   | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                11.8 |