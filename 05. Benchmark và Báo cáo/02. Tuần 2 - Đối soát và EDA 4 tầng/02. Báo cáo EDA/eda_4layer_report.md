# BÁO CÁO KHÁM PHÁ DỮ LIỆU SƠ BỘ 4 TẦNG (EDA TUẦN 2)

## 1. Tổng quan quy mô dữ liệu thật đã đóng băng & nạp Staging
- **Tổng số mã Tầng 1 (Vĩ mô 1D):** `3` (`2,245` dòng sạch)
- **Tổng số mã Tầng 2 (Thị trường chung 1D – DNSE):** `7` (`5,022` dòng sạch)
- **Tổng số ngành Tầng 3 (8 Ngành ICB HOSE 1D – VCI):** `8` (`5,976` dòng sạch)
- **Tổng số mã Tầng 4 (Vi cấu trúc 1m – VCI):** `11` (`434,755` dòng sạch trên 3 sự kiện)
- **Bản ghi lỗi cách ly vào Quarantine:** `41` dòng (`40` dòng `USDVND` lỗi `DQ03_OHLC_INCONSISTENT` và `1` dòng `VN30F1M` lỗi `DQ05_OUT_OF_SESSION`).

## 2. Thống kê sơ bộ 3 cú sốc trên Basis 1 phút & Khối lượng phái sinh `VN30F1M`

| event_id   | shock_date   | event_name                                    | role                     |   normal_avg_f1m_vol |   shock_f1m_vol |   vol_surge_x |   normal_avg_basis_range_pts |   shock_basis_range_pts |   shock_basis_min_pts |   shock_basis_max_pts |   shock_basis_min_bps |
|:-----------|:-------------|:----------------------------------------------|:-------------------------|---------------------:|----------------:|--------------:|-----------------------------:|------------------------:|----------------------:|----------------------:|----------------------:|
| E1_2024_04 | 2024-04-15   | Cú sốc tỷ giá USD/VND tháng 4/2024            | calibration              |               223089 |          289771 |          1.3  |                         7.72 |                   11.73 |                 -3.33 |                  8.4  |                 -26   |
| E2_2025_04 | 2025-04-03   | Cú sốc thuế quan đối ứng Hoa Kỳ tháng 4/2025  | out_of_sample_validation |               185532 |          269592 |          1.45 |                         9.13 |                   23.17 |                 -7.98 |                 15.19 |                 -62.2 |
| E3_2025_10 | 2025-10-20   | Cú sốc giải chấp ký quỹ nội tại tháng 10/2025 | blind_test               |               284582 |          328417 |          1.15 |                        12.48 |                   19.85 |                -12.72 |                  7.13 |                 -64.5 |

## 3. Tóm tắt độ phủ nến 1 phút của 11 mã Tầng 4 (nguồn VCI)

| symbol   |   rows |   trading_days |   avg_bars_per_day |   ret_std_bps |   ret_min_pct |   ret_max_pct |   zero_vol_pct |
|:---------|-------:|---------------:|-------------------:|--------------:|--------------:|--------------:|---------------:|
| E1VFVN30 |  21851 |            186 |              117.5 |         22.46 |         -6.01 |          6.57 |              0 |
| FPT      |  41720 |            186 |              224.3 |         11.72 |         -1.51 |          1.85 |              0 |
| GMD      |  39475 |            186 |              212.2 |         16.87 |         -4.08 |          4.68 |              0 |
| HPG      |  42002 |            186 |              225.8 |         13.8  |         -1.47 |          2.08 |              0 |
| NVL      |  41605 |            186 |              223.7 |         24.16 |         -2.43 |          3.12 |              0 |
| SSI      |  41972 |            186 |              225.7 |         14.78 |         -2.92 |          1.41 |              0 |
| VCB      |  40675 |            186 |              218.7 |         13.11 |         -3.51 |          4.2  |              0 |
| VHC      |  36545 |            186 |              196.5 |         16.33 |         -3.63 |          2.62 |              0 |
| VHM      |  41752 |            186 |              224.5 |         18.71 |         -4.08 |          4.81 |              0 |
| VN30     |  42383 |            186 |              227.9 |          6.1  |         -0.96 |          0.88 |              0 |
| VN30F1M  |  44775 |            186 |              240.7 |          7.41 |         -1.35 |          1.37 |              0 |

## 4. Nhận xét kỹ thuật rút ra từ EDA Tuần 2 (Cơ sở thiết kế Data Mart Tuần 3)
1. **Độ phủ thanh khoản không đồng đều giữa 4 nhóm cổ phiếu:** Nhóm trụ & nhạy margin (`VN30F1M`, `SSI`, `HPG`, `VHM`, `FPT`, `NVL`) đạt trung bình `~217–240` nến/phiên (gần kín toàn bộ phiên khớp lệnh), trong khi ETF `E1VFVN30` (`~115` nến/phiên) và cổ phiếu xuất khẩu thanh khoản mỏng hơn (`VHC ~193` nến/phiên, `GMD ~208` nến/phiên) có các phút không phát sinh lệnh khớp → thiết kế Mart `1m` áp dụng quy tắc không nội suy khối lượng (`volume = 0`), chỉ `forward-fill` giá trong cùng phiên giao dịch.
2. **Phát hiện sai lệch volume chỉ số `VN30` khi đối soát VCI–DNSE:** Giá đóng cửa khớp `98,4%–99,99%`, nhưng cột volume của chỉ số `VN30` chỉ khớp `13,9%–48,3%` (do khác biệt gộp giao dịch thỏa thuận). Vì vậy, chỉ số tỷ trọng thanh khoản phái sinh/cơ sở ở Tuần 3 sẽ tính tổng giá trị khớp lệnh cơ sở trực tiếp từ **8 cổ phiếu đại diện** thay vì dùng cột volume tổng của chỉ số `VN30`.
3. **Tín hiệu tách giãn cực rõ trong 3 ngày cú sốc:** Khối lượng `VN30F1M` trong 3 ngày sốc tăng gấp **`1.15x – 1.45x`** trung bình các ngày lân cận cùng giai đoạn, đồng thời biên độ dao động Basis `1m` giật mạnh bất thường (đạt **`11,73` điểm** ngày `15/04/2024`, **`23,17` điểm** ngày `03/04/2025` và **`19,85` điểm** ngày `20/10/2025`).

## 5. Biểu đồ EDA đính kèm
- `eda_vnindex_3shocks.png`: Diễn biến VN-Index & VIX toàn cầu (2023–2025) kèm 3 mốc cú sốc.
- `eda_basis_1m_3shocks.png`: Biên độ tách giãn Basis `1m` (`VN30F1M - VN30`) trong 3 ngày cú sốc.