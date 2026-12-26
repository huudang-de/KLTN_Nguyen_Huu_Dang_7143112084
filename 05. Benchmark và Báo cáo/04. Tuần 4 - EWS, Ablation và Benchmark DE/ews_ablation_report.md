# BÁO CÁO KẾT QUẢ HỆ THỐNG CẢNH BÁO SỚM KLR (1998) & ABLATION STUDY (TUẦN 4)

## 1. Xác minh 4 Nguyên tắc Chống rò rỉ Dữ liệu (*López de Prado, 2018*)
- **Tổng số bản ghi `mart_ews_1m.parquet`:** `42,383` dòng (`bucket_1m` duy nhất trên 3 kỳ sự kiện).
- **Kiểm định `DQ-08` (trễ nghiêm ngặt `T-1` cho Vĩ mô & Ngành):** **`0` vi phạm (PASS 100%)**.
- **Khoảng đệm cách ly hậu chấn (`embargo`):** `5` phiên giao dịch sau mỗi cú sốc (`3,420` dòng được cách ly khỏi hiệu chuẩn & đánh giá FAR).
- **Khóa cứng tham số từ Sự kiện 1 (`E1_2024_04`):** Bộ lọc duy trì `persistence = 3` phút; ngưỡng Baseline (`Y=0.8333`, `R=0.8942`), M1 (`Y=0.2352`, `R=0.4802`), M2 (`Y=0.2699`, `R=0.3488`).

## 2. Bảng Trọng số KLR (`1/NSR`) hiệu chuẩn thuần trên Sự kiện 1 (`15/04/2024`)

| indicator             | label_vi                       | layer     |   threshold_e1 |   tpr_e1 |   far_e1 |   nsr_e1 |   inv_nsr_raw |   weight_m1 |   weight_m2 |
|:----------------------|:-------------------------------|:----------|---------------:|---------:|---------:|---------:|--------------:|------------:|------------:|
| ind_abs_basis_bps     | Biên độ Basis (bps)            | Micro_1m  |           0.95 |   0.2023 |   0.1114 |   0.5505 |        1.8165 |      0.0751 |      0.0517 |
| ind_neg_basis_bps     | Basis chiết khấu sâu           | Micro_1m  |           0.95 |   0.1945 |   0.1174 |   0.6038 |        1.6562 |      0.0685 |      0.0472 |
| ind_etf_spread_bps    | Lệch ETF E1VFVN30              | Micro_1m  |           0.95 |   0.1136 |   0.0723 |   0.6366 |        1.5709 |      0.065  |      0.0447 |
| ind_vpin_mkt          | VPIN dòng lệnh độc hại         | Micro_1m  |           0.95 |   0.2363 |   0.0401 |   0.1696 |        5.8962 |      0.2438 |      0.1679 |
| ind_sell_pressure_bvc | Áp lực bán chủ động BVC        | Micro_1m  |           0.95 |   0.158  |   0.0433 |   0.2744 |        3.6442 |      0.1507 |      0.1038 |
| ind_gk_vol_mkt        | Biến động nội phiên GK         | Micro_1m  |           0.95 |   0.2689 |   0.0546 |   0.2028 |        4.9298 |      0.2038 |      0.1404 |
| ind_zero_range_share  | Khóa biên độ sàn HOSE          | Micro_1m  |           0.75 |   0.406  |   0.2023 |   0.4984 |        2.0066 |      0.083  |      0.0572 |
| ind_amihud_mkt        | Kém thanh khoản Amihud         | Micro_1m  |           0.8  |   0.1488 |   0.1105 |   0.7424 |        1.3469 |      0.0557 |      0.0384 |
| ind_deriv_spot_ratio  | Tỷ trọng PS/Cơ sở              | Micro_1m  |           0.8  |   0.1789 |   0.1358 |   0.7591 |        1.3174 |      0.0545 |      0.0375 |
| ind_macro_vix_z       | Vĩ mô VIX (T-1)                | Macro_T1  |           0.8  |   0.8368 |   0.2646 |   0.3162 |        3.1628 |      0      |      0.0901 |
| ind_macro_fx_z        | Tỷ giá USDVND/DXY (T-1)        | Macro_T1  |           1.5  |   0.8368 |   0.7492 |   0.8954 |        1.1169 |      0      |      0.0318 |
| ind_macro_stress_cnt  | Cờ áp lực Vĩ mô (T-1)          | Macro_T1  |           3    |   0.1749 |   0.0263 |   0.1505 |        6.6426 |      0      |      0.1892 |
| ind_sector_ar_level   | Absorption Ratio 8 ngành (T-1) | Sector_T1 |           0.68 |   0.3381 |   0.6127 |   1.812  |        0      |      0      |      0      |
| ind_sector_ar_shift   | Dịch chuyển AR ngành (T-1)     | Sector_T1 |          -0.5  |   0.3381 |   0.4821 |   1.4259 |        0      |      0      |      0      |

## 3. Kết quả Ablation Study: `Baseline (VaR/Vol)` vs `M1 (Chỉ 1m)` vs `M2 (Đầy đủ 4 tầng)`

| event_scope   | role                 | model            |   n_bars_eval |   stress_bar_pct |   tpr_yellow_plus |   far_yellow_plus |   nsr_yellow_plus |   f1_yellow_plus |   tpr_red |   far_red |   nsr_red |   pr_auc |   roc_auc |
|:--------------|:---------------------|:-----------------|--------------:|-----------------:|------------------:|------------------:|------------------:|-----------------:|----------:|----------:|----------:|---------:|----------:|
| E1_2024_04    | Calibration (E1)     | Baseline_VaR_Vol |         12993 |             5.9  |            0.2454 |            0.0272 |            0.1106 |           0.2924 |    0.2076 |    0.0189 |    0.091  |   0.2285 |    0.7914 |
| E1_2024_04    | Calibration (E1)     | M1_Micro_1m      |         12993 |             5.9  |            0.3825 |            0.0827 |            0.2162 |           0.2831 |    0.1423 |    0.0122 |    0.0856 |   0.2071 |    0.7713 |
| E1_2024_04    | Calibration (E1)     | M2_Full_4Layer   |         12993 |             5.9  |            0.5209 |            0.0737 |            0.1415 |           0.3863 |    0.3734 |    0.0406 |    0.1089 |   0.295  |    0.8697 |
| E2_2025_04    | OOS Validation (E2)  | Baseline_VaR_Vol |         12746 |             6.23 |            0.2242 |            0.018  |            0.0802 |           0.2999 |    0.17   |    0.0102 |    0.06   |   0.2255 |    0.647  |
| E2_2025_04    | OOS Validation (E2)  | M1_Micro_1m      |         12746 |             6.23 |            0.1788 |            0.0936 |            0.5235 |           0.1382 |    0.0693 |    0.0056 |    0.0809 |   0.1201 |    0.6066 |
| E2_2025_04    | OOS Validation (E2)  | M2_Full_4Layer   |         12746 |             6.23 |            0.1826 |            0.0425 |            0.2327 |           0.2004 |    0.0995 |    0.0136 |    0.1362 |   0.1716 |    0.699  |
| E3_2025_10    | Blind Test (E3)      | Baseline_VaR_Vol |         13224 |            10.69 |            0.0998 |            0.0331 |            0.3318 |           0.145  |    0.0828 |    0.0235 |    0.2843 |   0.1544 |    0.5791 |
| E3_2025_10    | Blind Test (E3)      | M1_Micro_1m      |         13224 |            10.69 |            0.1493 |            0.0971 |            0.6503 |           0.1523 |    0.0347 |    0.0119 |    0.3418 |   0.1585 |    0.6407 |
| E3_2025_10    | Blind Test (E3)      | M2_Full_4Layer   |         13224 |            10.69 |            0.0849 |            0.0547 |            0.644  |           0.1101 |    0.0474 |    0.0181 |    0.3821 |   0.1682 |    0.6639 |
| OOS_E2_E3     | OOS Combined (E2+E3) | Baseline_VaR_Vol |         25970 |             8.5  |            0.1445 |            0.0255 |            0.1764 |           0.2037 |    0.1142 |    0.0168 |    0.1474 |   0.1723 |    0.5979 |
| OOS_E2_E3     | OOS Combined (E2+E3) | M1_Micro_1m      |         25970 |             8.5  |            0.1599 |            0.0954 |            0.5962 |           0.1463 |    0.0471 |    0.0087 |    0.1849 |   0.1344 |    0.628  |
| OOS_E2_E3     | OOS Combined (E2+E3) | M2_Full_4Layer   |         25970 |             8.5  |            0.1201 |            0.0486 |            0.4044 |           0.1462 |    0.0662 |    0.0158 |    0.2392 |   0.1608 |    0.6737 |

## 4. Phân tích Thời gian Cảnh báo sớm (*Lead Time*) trong 3 ngày cú sốc lịch sử

| event_id   | shock_date   | model            | first_breach_neg2pct_ts   | first_yellow_ts     | first_red_ts        |   lead_yellow_to_breach_min |   lead_yellow_to_trough_min |   prev_day_warn_pct |   shock_day_red_pct |
|:-----------|:-------------|:-----------------|:--------------------------|:--------------------|:--------------------|----------------------------:|----------------------------:|--------------------:|--------------------:|
| E1_2024_04 | 2024-04-15   | Baseline_VaR_Vol | 2024-04-15 14:18:00       | 2024-04-15 09:52:00 | 2024-04-15 14:15:00 |                         177 |                         190 |                 0   |                 7.5 |
| E1_2024_04 | 2024-04-15   | M1_Micro_1m      | 2024-04-15 14:18:00       | 2024-04-15 09:15:00 | 2024-04-15 14:12:00 |                         214 |                         227 |                13.2 |                 8.8 |
| E1_2024_04 | 2024-04-15   | M2_Full_4Layer   | 2024-04-15 14:18:00       | 2024-04-15 09:15:00 | 2024-04-15 09:15:00 |                         214 |                         227 |                13.6 |                99.1 |
| E2_2025_04 | 2025-04-03   | Baseline_VaR_Vol | 2025-04-03 09:15:00       | 2025-04-03 09:22:00 | 2025-04-03 09:24:00 |                          -7 |                         211 |                 0   |                29.5 |
| E2_2025_04 | 2025-04-03   | M1_Micro_1m      | 2025-04-03 09:15:00       | 2025-04-03 09:20:00 | 2025-04-03 09:48:00 |                          -5 |                         213 |                19.3 |                 3.1 |
| E2_2025_04 | 2025-04-03   | M2_Full_4Layer   | 2025-04-03 09:15:00       | 2025-04-03 09:21:00 | 2025-04-03 09:38:00 |                          -6 |                         212 |                19.3 |                10.1 |
| E3_2025_10 | 2025-10-20   | Baseline_VaR_Vol | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                         227 |                 7.5 |                25.9 |
| E3_2025_10 | 2025-10-20   | M1_Micro_1m      | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                         227 |                13.6 |                13.6 |
| E3_2025_10 | 2025-10-20   | M2_Full_4Layer   | 2025-10-20 14:01:00       | 2025-10-20 09:15:00 | 2025-10-20 09:15:00 |                         197 |                         227 |                11.8 |                18   |

## 5. Kiểm định Phi tham số (*Mann–Whitney U* & *Kruskal–Wallis* trên Tập ngoài mẫu E2+E3)

| test_name                | hypothesis                                            |   n_group1 |   n_group2 |   median_group1 |   median_group2 |      statistic |    p_value | significant_1pct   |
|:-------------------------|:------------------------------------------------------|-----------:|-----------:|----------------:|----------------:|---------------:|-----------:|:-------------------|
| Mann-Whitney U (greater) | M2 (4 tầng) — Stress vs Normal (OOS)                  |       2207 |      23763 |          0.1469 |          0.0901 |    3.53313e+07 | 4.008e-162 | True               |
| Mann-Whitney U (greater) | M1 (Chỉ 1m) — Stress vs Normal (OOS)                  |       2207 |      23763 |          0.083  |          0.0545 |    3.29337e+07 | 4.373e-93  | True               |
| Mann-Whitney U (greater) | Baseline (VaR/Vol) — Stress vs Normal (OOS)           |       2207 |      23735 |          0.3286 |          0.2528 |    3.12927e+07 | 3.33e-52   | True               |
| Kruskal-Wallis H         | Biên độ Basis (bps) theo 3 mức GREEN/YELLOW/RED (OOS) |      24307 |        515 |         18.548  |         30.5951 |  269.63        | 2.824e-59  | True               |
| Kruskal-Wallis H         | VPIN thị trường theo 3 mức GREEN/YELLOW/RED (OOS)     |      24398 |        516 |          0.442  |          0.5519 | 1194.37        | 4.419e-260 | True               |
| Kruskal-Wallis H         | Biến động GK (bps) theo 3 mức GREEN/YELLOW/RED (OOS)  |      24406 |        516 |          6.4537 |         10.8766 |  317.81        | 9.715e-70  | True               |
| Kruskal-Wallis H         | Lợi suất VN30 (%) theo 3 mức GREEN/YELLOW/RED (OOS)   |      24551 |        522 |          0.0916 |         -0.4943 |  386.17        | 1.392e-84  | True               |

## 6. Kiểm định Độ nhạy Tần suất `1m` vs `5m` (*Zhang et al., 2005* — Tập ngoài mẫu E2+E3)

| timeframe   | model            |   n_bars_eval |   tpr_yellow_plus |   far_yellow_plus |   nsr_yellow_plus |   far_red |   pr_auc |
|:------------|:-----------------|--------------:|------------------:|------------------:|------------------:|----------:|---------:|
| 1m          | Baseline_VaR_Vol |         25970 |            0.1445 |            0.0255 |            0.1764 |    0.0168 |   0.1723 |
| 1m          | M1_Micro_1m      |         25970 |            0.1599 |            0.0954 |            0.5962 |    0.0087 |   0.1344 |
| 1m          | M2_Full_4Layer   |         25970 |            0.1201 |            0.0486 |            0.4044 |    0.0158 |   0.1608 |
| 5m          | Baseline_VaR_Vol |          5450 |            0.1995 |            0.0327 |            0.1638 |    0.0167 |   0.1955 |
| 5m          | M1_Micro_1m      |          5450 |            0.2459 |            0.1221 |            0.4966 |    0.0054 |   0.152  |
| 5m          | M2_Full_4Layer   |          5450 |            0.181  |            0.0578 |            0.3193 |    0.0126 |   0.1895 |

## 7. Biểu đồ đính kèm
- `ews_ablation_comparison.png`: So sánh `PR-AUC`, `NSR`, `FAR` giữa Baseline, M1 và M2 trên tập ngoài mẫu.
- `ews_3shocks_timeline.png`: Giải phẫu diễn biến `VN30` và vùng cảnh báo `Xanh / Vàng / Đỏ` của M2 trong 3 ngày cú sốc.
- `ews_sensitivity_1m_vs_5m.png`: So sánh độ nhạy hiệu năng giữa khung `1m` và khung `5m`.