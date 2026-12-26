# BÁO CÁO EDA CHUYÊN SÂU TẦNG 1 (VĨ MÔ) & TẦNG 3 (8 NGÀNH ICB – ABSORPTION RATIO)

## 1. Tầng 1 – Chế độ áp lực Vĩ mô trễ `T-1` (*Rey, 2015; Chen, Roll & Ross, 1986*)
- **So sánh chế độ Vĩ mô `T-1` (`n_stress = 330` phiên vs `n_calm = 396` phiên):**
  - Biến động trung vị `|r_VNINDEX|` ngày `T`: Áp lực vĩ mô `T-1` = **`0.59%`** vs Bình ổn = **`0.48%`** (*Mann–Whitney U `p = 2.154e-04`*).
  - Xác suất xảy ra phiên giảm sâu `<= -2%` ngày `T`: Áp lực vĩ mô `T-1` = **`4.85%`** vs Bình ổn = **`1.77%`** (**gấp `2.74x`**!).

### Trạng thái Vĩ mô trễ `T-1` ngay trước giờ mở cửa 3 ngày cú sốc:

| event_id   | shock_date   |   vni_ret_pct |   USDVND_lag1 |   USDVND_z60_lag1 |   DXY_lag1 |   DXY_z60_lag1 |   VIX_lag1 |   VIX_z60_lag1 | macro_stress_flag_T1   |
|:-----------|:-------------|--------------:|--------------:|------------------:|-----------:|---------------:|-----------:|---------------:|:-----------------------|
| E1_2024_04 | 2024-04-15   |         -4.81 |         24980 |              1.97 |     106.04 |           3.2  |      17.31 |           3.43 | True                   |
| E2_2025_04 | 2025-04-03   |         -6.91 |         25620 |              1.28 |     103.81 |          -1.29 |      21.51 |           0.84 | True                   |
| E3_2025_10 | 2025-10-20   |         -5.63 |         26310 |              0.02 |      98.43 |           0.38 |      20.78 |           2.14 | True                   |

## 2. Tầng 3 – Đặc trưng rủi ro & mức giảm 8 Ngành HOSE (*Kritzman et al., 2011*)

| sector_index   | sector_name         |   ann_vol_pct |   beta_vs_vni |   var95_pct |   max_dd_pct |   ret_E1_2024_04_pct |   ret_E2_2025_04_pct |   ret_E3_2025_10_pct |
|:---------------|:--------------------|--------------:|--------------:|------------:|-------------:|---------------------:|---------------------:|---------------------:|
| VNREAL         | Bất động sản        |         25.95 |          1.17 |       -2.41 |       -34.34 |                -5.22 |                -6.95 |                -5.79 |
| VNMAT          | Nguyên vật liệu     |         24.03 |          1.12 |       -2.16 |       -31.04 |                -5.73 |                -7.09 |                -6.62 |
| VNFIN          | Tài chính           |         20.72 |          1.09 |       -1.84 |       -19.78 |                -5.13 |                -6.98 |                -6.35 |
| VNIND          | Công nghiệp         |         21.85 |          1.09 |       -2.06 |       -29.15 |                -4.99 |                -6.99 |                -4.85 |
| VNENE          | Năng lượng          |         26.13 |          1.02 |       -2.6  |       -39.62 |                -5.88 |                -7.06 |                -4.06 |
| VNIT           | Công nghệ thông tin |         24.77 |          0.86 |       -2.36 |       -33.87 |                -3.72 |                -7.21 |                -1.47 |
| VNCONS         | Tiêu dùng thiết yếu |         18.48 |          0.85 |       -1.75 |       -33.94 |                -4.81 |                -6.62 |                -5.92 |
| VNHEAL         | Chăm sóc sức khỏe   |         16.87 |          0.47 |       -1.41 |       -22.77 |                -3.32 |                -7.05 |                -2.61 |

### Diễn biến *Absorption Ratio* (PCA 60 phiên, `n=2/8`) & độ lan truyền ngành tại 3 cú sốc:

| event_id   | shock_date   |   AR_T_minus_1 |   AR_on_shock |   AR_shift_T_minus_1 |   sectors_down_gt2pct_on_shock | worst_sector   |   worst_sector_ret_pct |
|:-----------|:-------------|---------------:|--------------:|---------------------:|-------------------------------:|:---------------|-----------------------:|
| E1_2024_04 | 2024-04-15   |         0.7    |        0.7734 |                -0.37 |                              8 | VNENE          |                  -5.88 |
| E2_2025_04 | 2025-04-03   |         0.6718 |        0.8191 |                -1.38 |                              8 | VNIT           |                  -7.21 |
| E3_2025_10 | 2025-10-20   |         0.6979 |        0.7382 |                 1.36 |                              7 | VNMAT          |                  -6.62 |

- Trung bình *Absorption Ratio* toàn giai đoạn 2023–2025 = **`0.740`** (dao động `0.531` → `0.904`; phân vị P80 = `0.826`).

## 3. Biểu đồ đính kèm
- `eda_layer1_macro_regime.png`: Tỷ giá USD/VND, DXY, VIX (`T-1`) và tác động lên rủi ro đuôi `VN-Index` ngày `T`.
- `eda_layer3_sector_ar.png`: *Absorption Ratio* 8 ngành HOSE & so sánh mức giảm 8 ngành trong 3 cú sốc.