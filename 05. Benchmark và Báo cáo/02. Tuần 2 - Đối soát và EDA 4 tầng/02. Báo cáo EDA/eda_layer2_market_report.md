# BÁO CÁO EDA CHUYÊN SÂU TẦNG 2: THỊ TRƯỜNG CHUNG & LIÊN PHÂN KHÚC (2023–2025)

## 1. Khung lý thuyết phân tích áp dụng cho Tầng 2
1. **Stylized Facts of Financial Returns (*Cont, 2001*):** Kiểm tra độ lệch âm (*negative skewness*), đuôi béo (*excess kurtosis*), kiểm định phân phối chuẩn *Jarque–Bera*, rủi ro đuôi (*VaR 95%/99%*, *Expected Shortfall*) và *Max Drawdown* trên 7 chuỗi thị trường chung (`VNINDEX`, `VN30`, `VN30F1M`, `E1VFVN30`, `HNX`, `HNX30`, `UPCOM`).
2. **Volatility Clustering (*Engle, 1982*):** Kiểm định *Ljung–Box Q(10)* trên $r_t$ so với $|r_t|$ để kiểm chứng biến động có tính tụ cụm mạnh (cơ sở thống kê của cảnh báo sớm).
3. **Asymmetric Tail Correlation (*Longin & Solnik, 2001; Forbes & Rigobon, 2002*):** So sánh ma trận tương quan *Spearman* giữa ngày bình thường và ngày sụt giảm sâu (`VN-Index <= -1,5%`).
4. **Bất đối xứng Giá – Khối lượng (*Karpoff, 1987*) & Liên thông Cơ sở – Phái sinh – ETF (*Hasbrouck, 1995; Kim & Rhee, 1997*):** Kiểm định *Mann–Whitney U* đột biến khối lượng và hành vi `Basis` / `ETF Tracking Gap`.

## 2. Đặc trưng phân phối, Rủi ro đuôi & Tụ cụm biến động (7 chuỗi Tầng 2)

| symbol   |   n_sessions | date_min   | date_max   |   ann_vol_pct |   skewness |   excess_kurtosis |   jb_pvalue |   var95_pct |   var99_pct |   es95_pct |   max_dd_pct |   days_lt_neg2pct |   days_lt_neg4pct |   lb_q10_ret_p |   lb_q10_absret_p |
|:---------|-------------:|:-----------|:-----------|--------------:|-----------:|------------------:|------------:|------------:|------------:|-----------:|-------------:|------------------:|------------------:|---------------:|------------------:|
| VNINDEX  |          746 | 2023-01-03 | 2025-12-31 |         17.41 |     -1.058 |              7.97 |   0         |       -1.63 |       -3.76 |      -2.85 |       -18.11 |                24 |                 8 |         0.0272 |          0        |
| VN30     |          748 | 2023-01-03 | 2025-12-31 |         18.43 |     -0.796 |              6.58 |   2.7e-310  |       -1.69 |       -3.64 |      -2.92 |       -17.51 |                30 |                 7 |         0.0772 |          0        |
| VN30F1M  |          748 | 2023-01-03 | 2025-12-31 |         18.98 |     -0.792 |              6.59 |   2.41e-311 |       -1.77 |       -3.78 |      -2.99 |       -17.68 |                29 |                 6 |         0.2658 |          1.24e-14 |
| E1VFVN30 |          748 | 2023-01-03 | 2025-12-31 |         17.14 |     -0.756 |              8.13 |   0         |       -1.63 |       -2.84 |      -2.6  |       -16.02 |                21 |                 3 |         0.3522 |          1.12e-13 |
| HNX      |          747 | 2023-01-03 | 2025-12-31 |         18.53 |     -1.066 |             10.07 |   0         |       -1.64 |       -4.32 |      -3.19 |       -24.87 |                28 |                10 |         0.0321 |          0        |
| HNX30    |          746 | 2023-01-03 | 2025-12-31 |         28.1  |     -1.119 |              7.81 |   0         |       -2.37 |       -6.17 |      -4.76 |       -33.7  |                54 |                19 |         0.1089 |          0        |
| UPCOM    |          542 | 2023-01-03 | 2025-12-31 |         15.45 |      0.011 |             39.43 |   0         |       -0.99 |       -2.37 |      -2.11 |       -16.1  |                 8 |                 2 |         0.1059 |          0        |

### Ghi nhận chất lượng dữ liệu Tầng 2 (Giá trị thực tiễn của tích hợp đa nguồn):
- **Phát hiện & tự động bổ khuyết ngày thiếu trên nguồn chính `DNSE`:** Trong quá trình EDA phát hiện `DNSE` bị thiếu `3` bản ghi ngày (VN30: ['2023-04-07', '2025-04-03']; VN30F1M: ['2023-04-07']) — đặc biệt thiếu đúng phiên sập lịch sử `2025-04-03` của chỉ số `VN30`! Nhờ kiến trúc đa nguồn, hệ thống đã tự động đối soát & bổ khuyết từ nguồn dự phòng `VNDirect` (độ khớp giá 99,46%), giữ toàn vẹn chuỗi ngày `2023–2025`.
- `UPCOM` chỉ có `542` phiên trên nguồn DNSE (thiếu `204` phiên so với `VNINDEX`, tập trung trong khoảng `2023-12-08` → `2025-05-06`). Do đó trong mô hình hóa sẽ dùng `UPCOM` làm chuỗi tham khảo bổ trợ, không dùng làm khóa đồng bộ chính.

## 3. Hành vi bất đối xứng Giá – Khối lượng & Basis theo trạng thái thị trường

| regime                 |   n_days |   vni_vol_ratio_med |   f1m_vol_ratio_med |   basis_pts_med |   basis_abs_p90 |   etf_gap_abs_med_bps |
|:-----------------------|---------:|--------------------:|--------------------:|----------------:|----------------:|----------------------:|
| Binh_thuong (-2%..+2%) |      694 |                0.96 |                0.96 |           -1.48 |            7.91 |                 28.16 |
| Giam_sau (<= -2%)      |       24 |                1.3  |                1.28 |           -2.1  |            9.7  |                 67.89 |
| Tang_manh (>= +2%)     |       18 |                1.14 |                1.1  |            0.28 |            8.55 |                 41.02 |

- **Kiểm định Mann–Whitney U (đột biến khối lượng `VN30F1M` phiên giảm sâu `<= -2%` > phiên bình thường):** `U = 13392.0`, `p-value = 2.003e-07`.
- **Đồng pha đuôi giảm (Spearman trung bình trên 6 chuỗi lõi):** Ngày bình thường = **`0.722`** vs Ngày giảm sâu (`VN-Index <= -1,5%`, `n=42` phiên) = **`0.584`**.

## 4. Thống kê Basis khung ngày (`VN30F1M - VN30`) & Độ lệch ETF theo từng năm

|   year |   sessions |   basis_mean_pts |   basis_std_pts |   basis_min_pts |   basis_max_pts |   discount_pct |   etf_gap_abs_mean_bps |
|-------:|-----------:|-----------------:|----------------:|----------------:|----------------:|---------------:|-----------------------:|
|   2023 |        248 |            -2.66 |            3.4  |          -10.42 |            7.11 |          77.02 |                  49.3  |
|   2024 |        249 |             0.6  |            4.34 |          -12.47 |           18.52 |          44.58 |                  31.15 |
|   2025 |        249 |            -2.85 |            5.75 |          -26.21 |           12.36 |          69.08 |                  46.54 |

## 5. Top 10 phiên sụt giảm sâu nhất của VN-Index giai đoạn 2023–2025

| trade_date   |   vni_ret_pct |   vn30_ret_pct |   basis_pts |   basis_bps |   etf_gap_bps |   vni_vol_ratio |   f1m_vol_ratio |
|:-------------|--------------:|---------------:|------------:|------------:|--------------:|----------------:|----------------:|
| 2025-04-03   |         -6.68 |          -6.81 |       -7.58 |      -59.07 |        -14.9  |            1.95 |            1.9  |
| 2025-04-08   |         -6.43 |          -6.48 |      -19.01 |     -158.75 |        -50.36 |            1.16 |            2.03 |
| 2025-10-20   |         -5.47 |          -5.38 |       -9.86 |      -52.7  |        279.66 |            1.67 |            1.24 |
| 2024-04-15   |         -4.7  |          -4.42 |        8.4  |       68.41 |        270.48 |            1.42 |            1.35 |
| 2023-08-18   |         -4.5  |          -4.63 |       -2.1  |      -17.65 |        -31.38 |            1.58 |            1.61 |
| 2023-10-26   |         -4.19 |          -4.34 |       -4.95 |      -46.48 |         73.21 |            1.82 |            1.75 |
| 2025-07-29   |         -4.11 |          -4.38 |       -0.29 |       -1.79 |        135.39 |            2.1  |            1.71 |
| 2024-08-05   |         -3.92 |          -3.82 |        0.89 |        7.22 |        112.91 |            1.44 |            1.74 |
| 2025-04-09   |         -3.4  |          -2.41 |        9.32 |       79.75 |        178.16 |            1.61 |            2.94 |
| 2023-09-25   |         -3.34 |          -3.15 |        2.56 |       22.07 |        247.56 |            1.05 |            1.04 |

## 6. Biểu đồ đính kèm
- `eda_layer2_tail_and_drawdown.png`: Đuôi béo lợi suất VN-Index so với phân phối chuẩn & Underwater Drawdown liên sàn.
- `eda_layer2_corr_and_basis.png`: Heatmap tương quan Spearman trong ngày giảm sâu & Chuỗi Basis 1D giai đoạn 2023–2025.