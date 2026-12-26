# BÁO CÁO EDA CHUYÊN SÂU TẦNG 4: VI CẤU TRÚC CẤP 1 PHÚT (434.755 NẾN VCI)

## 1. Quy luật nội phiên theo 4 khung giờ giao dịch HOSE/HNX (*Wood, McInish & Ord, 1985*)

| session_slot   |   bars |   gk_vol_mean_bps |   avg_val_bn_per_min |   amihud_med |
|:---------------|-------:|------------------:|---------------------:|-------------:|
| MORNING        | 193056 |             8.992 |                1.388 |        0     |
| AFTERNOON      | 131052 |            10.425 |                1.875 |        0     |
| ATC            |   1638 |             0.818 |               20.869 |        0.511 |

## 2. So sánh 4 nhóm cổ phiếu: Ngày bình thường vs 3 Ngày cú sốc

| group                       |   normal_gk_bps |   shock_gk_bps |   gk_surge_x |   normal_amihud_med |   shock_amihud_med |   normal_bvc_ofi_mean |   shock_bvc_ofi_mean |   p_gk_surge |   p_sell_pressure |
|:----------------------------|----------------:|---------------:|-------------:|--------------------:|-------------------:|----------------------:|---------------------:|-------------:|------------------:|
| N1: Trụ dẫn dắt (VCB, FPT)  |            7.28 |          11.11 |         1.52 |                   0 |                  0 |               -0.0069 |              -0.0443 |     2.17e-11 |           0.00499 |
| N2: Nhạy margin (SSI, HPG)  |           11.18 |          12.89 |         1.15 |                   0 |                  0 |               -0.0068 |              -0.0579 |     0.797    |           0.00042 |
| N3: Bất động sản (VHM, NVL) |           12.92 |          13.98 |         1.08 |                   0 |                  0 |               -0.0042 |              -0.0359 |     0.321    |           0.0169  |
| N4: Xuất khẩu/CN (GMD, VHC) |            6.29 |           6.76 |         1.07 |                   0 |                  0 |               -0.0089 |              -0.0382 |     1        |           0.0367  |

- **Kiểm định Kruskal–Wallis sự khác biệt độ kém thanh khoản *Amihud (2002)* giữa 4 nhóm cổ phiếu:** `H = 3,793.7`, `p-value = 0.00e+00` (khác biệt cực kỳ có ý nghĩa thống kê, chứng minh thiết kế phân 4 nhóm thanh khoản Bảng 1 hoàn toàn có cơ sở định lượng).

## 3. Biểu đồ đính kèm
- `eda_layer4_intraday_ushape_and_groups.png`: Hồ sơ biến động & GTGD nội phiên hình chữ U theo khung 15 phút và mức khuếch đại biến động 4 nhóm cổ phiếu trong 3 cú sốc.