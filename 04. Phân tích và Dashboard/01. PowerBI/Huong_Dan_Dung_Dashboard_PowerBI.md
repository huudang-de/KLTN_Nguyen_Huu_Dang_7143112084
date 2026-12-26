# HƯỚNG DẪN DỰNG NHANH FILE POWER BI DESKTOP (`Dashboard_VNStock_EWS.pbix`)
## Chuẩn 4 Trang Phân tích kết nối trực tiếp 8 Bảng Star Schema Parquet (ZSTD)

> **Lưu ý triển khai:** Toàn bộ dữ liệu nguồn Parquet (`02. Pipeline ETL/data/mart/`), bộ mã Power Query M ([PowerQuery_Load_All_Tables.pq](./PowerQuery_Load_All_Tables.pq)), giao diện màu ([Theme_VNStock_EWS.json](./Theme_VNStock_EWS.json)), và 40+ công thức DAX ([PowerBI_DAX_Dictionary.md](../02.%20DAX%20%26%20Metrics%20Dictionary/PowerBI_DAX_Dictionary.md)) đã chuẩn bị sẵn. Ngoài ra, phiên bản Dashboard tương tác chạy trực tiếp trên dữ liệu thật cũng đã xuất tại [Dashboard_VNStock_EWS_Interactive.html](./Dashboard_VNStock_EWS_Interactive.html) và bộ ảnh độ phân giải cao 4 trang tại [Anh_Dashboard_PowerBI/](./Anh_Dashboard_PowerBI/).

---

## Bước 1: Nạp dữ liệu & Áp dụng Theme (3 phút)
1. Mở **Power BI Desktop** → `View` → `Themes` → `Browse for themes` → chọn [Theme_VNStock_EWS.json](./Theme_VNStock_EWS.json).
2. Chọn `Transform data` (Power Query Editor) → `Manage Parameters` → tạo 2 tham số:
   - `pMartFolder` = `D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\02. Pipeline ETL\data\mart\`
   - `pFreezeCsvFolder` = `D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\05. Benchmark và Báo cáo\05. Tuần 5 - Kết quả chốt (Freeze)\01. Bang_So_Lieu_Chot\`
3. Nạp 8 bảng Parquet (`dim_date`, `dim_symbol`, `dim_sector_icb`, `dim_event_phase`, `mart_macro_market_1d`, `mart_sector_1d`, `mart_microstructure_1m`, `mart_ews_1m`) và 6 bảng CSV chốt bằng đoạn mã M trong [PowerQuery_Load_All_Tables.pq](./PowerQuery_Load_All_Tables.pq) → nhấn **Close & Apply**.

## Bước 2: Thiết lập Star Schema & Bảng `_Measures` (2 phút)
1. Vào **Model View**: kiểm tra 9 quan hệ `1:*` (Single direction) đúng theo Mục 1 của [PowerBI_DAX_Dictionary.md](../02.%20DAX%20%26%20Metrics%20Dictionary/PowerBI_DAX_Dictionary.md); nhấn chuột phải vào `dim_date` → *Mark as date table* (`trade_date`).
2. Vào `Home` → `Enter data` → tạo bảng `_Measures` → dán lần lượt 4 nhóm công thức DAX trong Từ điển DAX.

## Bước 3: Bố cục chi tiết 4 Trang Dashboard (16:9 — `1280×720`)

### Trang 1: `01. Radar Rủi ro Thanh khoản`
- **Thanh lọc (Top Slicers):** `dim_event_phase[event_name]` (Dropdown), `dim_date[trade_date]` (Between), `mart_ews_1m[session_slot]` (Tile).
- **Hàng KPI Cards (5 thẻ):**
  1. `Alert Level (Latest)` *(Background Conditional Formatting theo `[Alert Color HEX]`)*
  2. `EWS Score M2 (Peak)`
  3. `VIX Close (T-1 Avg)` & `Macro Stress Flags (T-1 Max)`
  4. `Sector Absorption Ratio (T-1)`
  5. `DQ-08 Leakage Violations` *(luôn hiển thị `0` — minh chứng chống rò rỉ)*
- **Biểu đồ chính (Trái 65%):** *Line and Stacked Column / Combo Chart* — Trục X `mart_ews_1m[bucket_1m]`, Line 1 `vn30_ret_from_prev_close_pct`, Line 2 `score_m2_4layer`, Reference lines tại ngưỡng `YELLOW = 0.2699` và `RED = 0.3488`.
- **Biểu đồ phụ (Phải 35%):**
  - *Donut Chart*: Phân bổ tỷ trọng phút `GREEN / YELLOW / RED`.
  - *Multi-row Card / Table*: Hiển thị hộp trắng `Top Trigger Reason` và danh sách Top 10 mốc cảnh báo `RED` cao nhất kèm `trigger_reason`.

### Trang 2: `02. Liên thị trường & Vi cấu trúc 1m`
- **Thanh lọc:** `dim_event_phase[event_name]`, `dim_symbol[asset_group]`, `dim_symbol[symbol]`.
- **Hàng KPI Cards (4 thẻ):** `Basis Intraday Range (pts)`, `VPIN Avg`, `GK Volatility Avg (bps)`, `Pct Zero-Range Floor Lock Bars`.
- **Biểu đồ 1 (Trái trên):** *Line Chart* — `mart_microstructure_1m[basis_pts]` theo `bucket_1m` (nhận diện tách giãn `VN30F1M - VN30`).
- **Biểu đồ 2 (Phải trên):** *Clustered Column Chart* — So sánh `GK Volatility Avg (bps)` và `BVC Sell Pressure` theo `dim_symbol[asset_group]` (4 nhóm cổ phiếu HOSE).
- **Biểu đồ 3 (Trái dưới):** *Clustered Bar / Column Chart* — Hồ sơ nội phiên chữ U theo `session_slot` (`ATO`, `MORNING`, `AFTERNOON`, `ATC`) của `Total Trading Value (Bn VND)` và `GK Volatility Avg (bps)`.
- **Biểu đồ 4 (Phải dưới):** *Matrix / Table* — Chi tiết 11 mã `1m` (`VPIN`, `GK Vol`, `Amihud`, `GTGD`, `% Khóa sàn`).

### Trang 3: `03. Giải phẫu 3 Cú sốc & Ablation Study`
- **Hàng KPI Cards (4 thẻ):** `ROC-AUC M2 OOS (0.674)`, `Giảm FAR M2 vs M1 (-4.7pp)`, `Lead Time E3 Margin Call (197 phút)`, `Cải thiện PR-AUC 5m vs 1m (0.190 vs 0.161)`.
- **Biểu đồ 1 (Trái trên):** *Clustered Column Chart* — `ablation_study_summary`: Trục X `event_scope`, Legend `model` (`Baseline`, `M1`, `M2`), Value `roc_auc` và `pr_auc`.
- **Biểu đồ 2 (Phải trên):** *Clustered Column Chart* — `NSR (YELLOW+)` và `FAR (RED)` theo `model` (kèm đường tham chiếu `NSR = 1.0`).
- **Biểu đồ 3 (Trái dưới):** *Clustered Column Chart* — Độ nhạy `1m` vs `5m` (`sensitivity_1m_vs_5m`, lọc `event_scope = OOS_E2_E3`).
- **Biểu đồ 4 (Phải dưới):** *Table* — Bảng `shock_lead_time_analysis` (mốc `first_yellow_ts`, `first_red_ts`, `first_breach_neg2pct_ts`, `lead_yellow_to_breach_min`, `prev_day_warn_pct`).

### Trang 4: `04. Quản trị Dữ liệu DE & Benchmark`
- **Hàng KPI Cards (5 thẻ):** `Rows Staged (535.928)`, `Quarantined (41 — 0% lệch dòng)`, `Tăng tốc S1–S4 TB (24,6x)`, `Tăng tốc 10x / 4,35M dòng (119,1x)`, `Tiết kiệm đĩa (82,4%)`.
- **Biểu đồ 1 (Trái trên):** *Clustered Bar Chart* — Thời gian `duckdb_time_med_s` vs `pandas_time_med_s` trên 4 kịch bản `S1–S4`.
- **Biểu đồ 2 (Phải trên):** *Line Chart* — Đường cong tăng tải `benchmark_de_scaling` (`1x → 10x`) so sánh `duckdb_rss_delta_mb` (`8 → 46 MB`) vs `pandas_rss_delta_mb` (`260 → 2.739 MB`).
- **Biểu đồ 3 (Trái dưới):** *Clustered Column Chart* — Dung lượng đĩa `Parquet ZSTD` vs `CSV` theo mức tải `1x → 10x`.
- **Biểu đồ 4 (Phải dưới):** *Table* — `reconciliation_summary` (9 cặp đối soát đa nguồn `VCI` vs `DNSE` và `DNSE` vs `VNDirect`, Conditional Formatting cho cột `status` = `PASS`/`WARN`).

## Bước 4: Lưu & Chụp ảnh nghiệm thu
- Chọn `File` → `Save As` → lưu thành `04. Phân tích và Dashboard/01. PowerBI/Dashboard_VNStock_EWS.pbix`.
- Chụp ảnh rõ nét 4 trang ở chế độ `View → Fit to page` và thay thế/lưu vào `Anh_Dashboard_PowerBI/`.
