# MÔ HÌNH DỮ LIỆU & TỪ ĐIỂN DỮ LIỆU CHUẨN HÓA (DATA MODEL & CANONICAL DATA DICTIONARY)
## Đề tài: Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Thanh khoản trên TTCK Việt Nam

- **Kiến trúc lưu trữ:** Medallion Lakehouse 3 tầng (`Raw → Staging + Quarantine → Star Schema Data Marts`) trên `DuckDB + Apache Parquet (ZSTD)` (*Armbrust et al., 2021; Kimball & Ross, 2013; Raasveldt & Mühleisen, 2019*).
- **Múi giờ chuẩn:** `Asia/Ho_Chi_Minh (UTC+7)` xuyên suốt toàn bộ các bảng Staging và Data Mart.
- **Đơn vị tiền tệ chuẩn:** **VND (đồng)** cho toàn bộ cổ phiếu & ETF; **điểm chỉ số (points)** cho chỉ số thị trường, chỉ số ngành và hợp đồng tương lai `VN30F1M`.

---

## 1. Sơ đồ Mô hình Dữ liệu Chiều (Star Schema ERD cho Power BI)

Mô hình Star Schema tách biệt rõ **4 bảng chiều (`Dim`)** và **4 bảng sự kiện (`Fact / Mart`)** nhằm kiểm soát chặt chẽ **hạt dữ liệu (grain)**, tránh tuyệt đối lỗi nhân bản dòng khi thực hiện phép `JOIN` (*Kimball & Ross, 2013*).

```mermaid
erDiagram
    dim_date ||--o{ mart_macro_market_1d : "trade_date"
    dim_date ||--o{ mart_sector_1d : "trade_date"
    dim_date ||--o{ mart_microstructure_1m : "trade_date"
    dim_date ||--o{ mart_ews_1m : "trade_date"

    dim_symbol ||--o{ mart_macro_market_1d : "symbol"
    dim_symbol ||--o{ mart_microstructure_1m : "symbol"

    dim_sector_icb ||--o{ dim_symbol : "icb_code"
    dim_sector_icb ||--o{ mart_sector_1d : "sector_index"

    dim_event_phase ||--o{ mart_microstructure_1m : "event_id"
    dim_event_phase ||--o{ mart_ews_1m : "event_id"

    dim_date {
        DATE trade_date PK
        INT year
        INT month
        INT quarter
        VARCHAR day_of_week
        BOOLEAN is_trading_day
    }

    dim_symbol {
        VARCHAR symbol PK
        VARCHAR exchange "HOSE | HNX | UPCOM | GLOBAL"
        VARCHAR segment "SPOT | DERIV | ETF | INDEX | MACRO"
        VARCHAR asset_group "anchor | margin_sensitive | real_estate | macro_export | cross_segment"
        VARCHAR icb_code FK
        VARCHAR unit_type "VND | POINTS | FX | INDEX"
    }

    dim_sector_icb {
        VARCHAR sector_index PK "VNFIN..VNHEAL"
        VARCHAR icb_code
        VARCHAR sector_name_vi
        VARCHAR sector_name_en
    }

    dim_event_phase {
        VARCHAR event_id PK "E1_2024_04 | E2_2025_04 | E3_2025_10"
        VARCHAR event_name
        DATE shock_date
        DATE start_date
        DATE end_date
        VARCHAR evaluation_role "calibration | oos_validation | blind_test"
    }

    mart_macro_market_1d {
        DATE trade_date PK
        VARCHAR symbol PK
        DOUBLE close_val
        DOUBLE log_return_1d
        DOUBLE rolling_zscore_60d
        BOOLEAN is_macro_stress
    }

    mart_sector_1d {
        DATE trade_date PK
        VARCHAR sector_index PK
        DOUBLE close_val
        DOUBLE log_return_1d
        DOUBLE absorption_ratio_60d
        DOUBLE ar_delta_zscore
        INT sectors_down_gt2pct
    }

    mart_microstructure_1m {
        TIMESTAMP bucket_1m PK
        VARCHAR symbol PK
        DATE trade_date FK
        VARCHAR event_id FK
        VARCHAR session_slot "ATO | MORNING | AFTERNOON | ATC"
        DOUBLE open_price
        DOUBLE high_price
        DOUBLE low_price
        DOUBLE close_price
        DOUBLE volume
        DOUBLE trading_value_vnd
        DOUBLE basis_pts
        DOUBLE basis_bps
        DOUBLE bvc_buy_vol
        DOUBLE bvc_sell_vol
        DOUBLE vpin_rolling
        DOUBLE gk_volatility
        DOUBLE amihud_illiq
        DOUBLE deriv_spot_vol_ratio
    }

    mart_ews_1m {
        TIMESTAMP bucket_1m PK
        DATE trade_date FK
        VARCHAR event_id FK
        DATE macro_lag_date "Bat buoc < trade_date (T-1)"
        DATE sector_lag_date "Bat buoc < trade_date (T-1)"
        DOUBLE score_baseline
        DOUBLE score_m1_micro
        DOUBLE score_m2_4layer
        VARCHAR alert_level "GREEN | YELLOW | RED"
        VARCHAR trigger_reason
        BOOLEAN is_embargo_window
    }
```

---

## 2. Cấu trúc Phân vùng Lưu trữ Lakehouse (3 Tầng)

| Tầng | Đường dẫn vật lý | Định dạng & Nén | Chiến lược phân vùng (Partitioning) |
| :--- | :--- | :--- | :--- |
| **Landing / Raw** | `data/raw/{macro\|market\|sector\|microstructure_1m}/` | JSON / CSV nguyên bản (bất biến) | Theo tầng, nguồn (`vci`, `dnse`, `vndirect`, `yahoo`) và kỳ sự kiện |
| **Quarantine** | `data/quarantine/` | Parquet (ZSTD) | `layer={layer}/source={source}/ingest_date={YYYY-MM-DD}/` |
| **Staging** | `data/staging/` | Parquet (ZSTD) | `layer={layer}/source={source}/symbol={symbol}/year_month={YYYY-MM}/` |
| **Data Mart** | `data/mart/` | Parquet (ZSTD) | 4 bảng Fact + 4 bảng Dim đọc trực tiếp từ Power BI Desktop |
| **Metadata** | `data/etl_manifest.duckdb` | DuckDB nhúng | Lưu `etl_manifest`, `reconciliation_log`, `run_log` |

---

## 3. Từ điển Dữ liệu Tầng Metadata & Staging

### 3.1. Bảng quản lý trạng thái nạp: `etl_manifest` (DuckDB)
- **Hạt dữ liệu:** 1 dòng = 1 lần nạp tệp dữ liệu nguồn.
- **Vai trò:** Kiểm soát tính lũy đẳng (*idempotency*) và lưu minh chứng nguồn gốc dữ liệu theo Biên bản họp Khoa KTS.

| Tên trường | Kiểu dữ liệu | NULL? | Ý nghĩa & Quy tắc QA |
| :--- | :--- | :---: | :--- |
| `manifest_id` | VARCHAR(64) | Không | Khóa chính duy nhất của bản ghi nạp (`UUID`) |
| `layer` | VARCHAR(30) | Không | `macro`, `market`, `sector`, `microstructure_1m` |
| `source` | VARCHAR(20) | Không | `vci`, `dnse`, `vndirect`, `yahoo` |
| `symbol` | VARCHAR(20) | Không | Mã tài sản/chỉ số chuẩn hóa chữ in hoa |
| `period` | VARCHAR(20) | Không | Kỳ dữ liệu (`2023-2025` hoặc `E1_2024_04`, `E2_2025_04`, `E3_2025_10`) |
| `file_path` | VARCHAR(255) | Không | Đường dẫn tương đối tới tệp thô trong `data/raw/` |
| `source_url` | TEXT | Không | URL API công khai nơi trích xuất dữ liệu (minh chứng kiểm chứng) |
| `file_hash` | VARCHAR(64) | Không | Mã băm **SHA-256** tính từ tệp nguồn thô |
| `rows_raw` | BIGINT | Không | Tổng số dòng đọc từ tệp nguồn |
| `rows_staged` | BIGINT | Không | Số dòng hợp lệ nạp vào tầng Staging |
| `rows_quarantined` | BIGINT | Không | Số dòng lỗi bị cách ly (`rows_raw == rows_staged + rows_quarantined + rows_deduped`) |
| `status` | VARCHAR(20) | Không | `running`, `loaded`, `failed` |
| `ingested_at` | TIMESTAMP | Không | Thời điểm hoàn tất nạp (UTC+7) |

### 3.2. Bảng dữ liệu chuẩn hóa Vi cấu trúc 1 phút: `stg_ohlcv_1m` (Parquet)
- **Hạt dữ liệu:** 1 dòng = 1 nến 1 phút × 1 mã × 1 nguồn dữ liệu.
- **Khóa duy nhất (Unique Key):** `(source, symbol, ts_vn)`.

| Tên trường | Kiểu dữ liệu | NULL? | Ánh xạ từ VCI (`gap-chart`) | Ánh xạ từ DNSE (`ohlcs`) | Quy tắc chuẩn hóa & QA |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `source` | VARCHAR(10) | Không | Hằng `'vci'` | Hằng `'dnse'` | Định danh nguồn để đối soát chéo |
| `symbol` | VARCHAR(20) | Không | `symbols[0]` | Tham số `symbol` | In hoa, thuộc danh mục `dim_symbol` |
| `segment` | VARCHAR(15) | Không | Gắn theo `dim_symbol` | Gắn theo `dim_symbol` | `SPOT`, `DERIV`, `ETF`, `INDEX` |
| `ts_epoch` | BIGINT | Không | `CAST(t AS BIGINT)` | `t` | Unix timestamp (giây) |
| `ts_vn` | TIMESTAMP | Không | Chuyển sang `UTC+7` | Chuyển sang `UTC+7` | Khung `09:00–11:30` hoặc `13:00–14:45` |
| `trade_date` | DATE | Không | `DATE(ts_vn)` | `DATE(ts_vn)` | Ngày giao dịch (T2–T6) |
| `open_price` | DOUBLE | Không | `o` (VND hoặc điểm) | `o * 1000` (nếu cổ phiếu/ETF); `o` (nếu chỉ số/phái sinh) | Kiểm tra `> 0` (DQ-02, DQ-06) |
| `high_price` | DOUBLE | Không | `h` (chuẩn hóa cùng `o`) | `h * 1000` hoặc `h` | `high_price >= max(open, close)` (DQ-03) |
| `low_price` | DOUBLE | Không | `l` (chuẩn hóa cùng `o`) | `l * 1000` hoặc `l` | `low_price <= min(open, close)` (DQ-03) |
| `close_price` | DOUBLE | Không | `c` (chuẩn hóa cùng `o`) | `c * 1000` hoặc `c` | Kiểm tra `> 0` |
| `volume` | DOUBLE | Không | `v` | `v` | Số cổ phiếu / hợp đồng (`>= 0`) |
| `ingest_batch_id` | VARCHAR(64) | Không | Sinh theo phiên chạy | Sinh theo phiên chạy | Truy vết về `etl_manifest` |

### 3.3. Bảng đối soát đa nguồn: `reconciliation_log` (DuckDB)
- **Hạt dữ liệu:** 1 dòng = 1 kỳ đối soát × 1 mã (`VN30F1M`, `VN30` cho `1m`; các chỉ số/cổ phiếu cho `1D`).
- **Trường chính:** `run_id`, `symbol`, `timeframe`, `source_primary`, `source_secondary`, `rows_primary`, `rows_secondary`, `matched_timestamps`, `exact_close_match_pct`, `max_abs_close_diff`, `exact_vol_match_pct`, `mean_abs_vol_diff`, `status` (`PASS`/`WARN`/`FAIL`).

---

## 4. Từ điển Dữ liệu 4 Bảng Data Mart (Phục vụ Phân tích & Power BI)

### 4.1. `mart_macro_market_1d` (Tầng 1 Vĩ mô + Tầng 2 Thị trường chung khung ngày)
- **Hạt dữ liệu:** 1 dòng = 1 ngày giao dịch (`trade_date`) × 1 mã vĩ mô/chỉ số (`USDVND`, `DXY`, `VIX`, `VNINDEX`, `VN30`, `HNX`, `HNX30`, `UPCOM`).

| Cột | Kiểu | Công thức / Ý nghĩa kinh tế | Quy tắc QA |
| :--- | :--- | :--- | :--- |
| `trade_date` | DATE | Ngày giao dịch (khóa ngoại tới `dim_date`) | Not null, tăng dần |
| `symbol` | VARCHAR | Mã vĩ mô hoặc chỉ số thị trường chung | Thuộc `dim_symbol` |
| `close_val` | DOUBLE | Giá trị đóng cửa chuẩn hóa | `> 0` |
| `log_return_1d` | DOUBLE | $r_t = \ln(P_t / P_{t-1})$ | Không nội suy qua ngày nghỉ |
| `rolling_vol_20d` | DOUBLE | Độ lệch chuẩn cuốn chiếu 20 phiên gần nhất (chỉ quá khứ) | `>= 0` |
| `rolling_zscore_60d` | DOUBLE | $z_t = (X_t - \mu_{t-60:t-1}) / \sigma_{t-60:t-1}$ (tránh look-ahead) | Tính thuần quá khứ |
| `is_macro_stress` | BOOLEAN | Cờ áp lực ngoại sinh khi `VIX`, `USD/VND` hoặc `DXY` vượt phân vị quá khứ | Đồng bộ lý thuyết Rey (2015) |

### 4.2. `mart_sector_1d` (Tầng 3 – 8 Chỉ số Ngành HOSE & Lan truyền Liên ngành)
- **Hạt dữ liệu:** 1 dòng = 1 ngày giao dịch × 1 chỉ số ngành (`VNFIN`, `VNREAL`, `VNMAT`, `VNIND`, `VNCONS`, `VNIT`, `VNENE`, `VNHEAL`).

| Cột | Kiểu | Công thức / Ý nghĩa kinh tế | Cơ sở lý thuyết |
| :--- | :--- | :--- | :--- |
| `trade_date` | DATE | Ngày giao dịch | — |
| `sector_index` | VARCHAR | Mã 8 chỉ số ngành ICB HOSE | Chuẩn HOSE / VCI |
| `close_val` | DOUBLE | Điểm đóng cửa chỉ số ngành | `> 0` |
| `log_return_1d` | DOUBLE | Tỷ suất sinh lợi log ngày của ngành | — |
| `absorption_ratio_60d` | DOUBLE | $AR_t = \frac{\sum_{i=1}^{n} \sigma_{E_i}^2}{\sum_{j=1}^{N} \sigma_{A_j}^2}$ (PCA cửa sổ 60 phiên, $n=2, N=8$) | **Kritzman et al. (2011)** |
| `ar_delta_zscore` | DOUBLE | Độ dịch chuyển chuẩn hóa của $AR_t$ (so với trung bình 60 phiên trước đó) | **Kritzman et al. (2011)** |
| `sectors_down_gt2pct` | INT | Số ngành trong 8 ngành giảm mạnh hơn `-2%` trong cùng phiên (`0..8`) | Đo độ rộng lan truyền |

### 4.3. `mart_microstructure_1m` (Tầng 4 – Vi cấu trúc cấp 1 phút)
- **Hạt dữ liệu:** 1 dòng = 1 phút (`bucket_1m`) × 1 mã (`VN30F1M`, `VN30`, `E1VFVN30` + 8 cổ phiếu đại diện).

| Cột | Kiểu | Công thức / Ý nghĩa | Cơ sở lý thuyết |
| :--- | :--- | :--- | :--- |
| `bucket_1m` | TIMESTAMP | Mốc phút chuẩn hóa UTC+7 | Khóa chính kết hợp `symbol` |
| `symbol` | VARCHAR | Mã cổ phiếu / phái sinh / ETF / chỉ số | Thuộc `dim_symbol` |
| `event_id` | VARCHAR | `E1_2024_04`, `E2_2025_04`, `E3_2025_10` | Khóa ngoại `dim_event_phase` |
| `session_slot` | VARCHAR | `ATO` (`09:00–09:15`), `MORNING` (`09:15–11:30`), `AFTERNOON` (`13:00–14:30`), `ATC` (`14:30–14:45`) | Đặc thù HOSE/HNX |
| `open_price`, `high_price`, `low_price`, `close_price` | DOUBLE | Giá OHLC phút chuẩn hóa | `low <= open,close <= high` |
| `volume`, `trading_value_vnd` | DOUBLE | Khối lượng khớp & giá trị giao dịch ước tính (`close * volume`) | `>= 0` |
| `basis_pts`, `basis_bps` | DOUBLE | $\text{Basis}_{pts} = P_{VN30F1M} - P_{VN30}$; $\text{Basis}_{bps} = \frac{\text{Basis}_{pts}}{P_{VN30}} \times 10^4$ | **Hasbrouck (1995); Kim & Rhee (1997)** |
| `etf_spread_bps` | DOUBLE | Độ lệch tỷ suất giữa `E1VFVN30` và `VN30` theo phút (bps) | Khám phá giá liên phân khúc |
| `bvc_buy_vol`, `bvc_sell_vol` | DOUBLE | $V_\tau^B = V_\tau \cdot \Phi\!\left(\frac{\Delta P_\tau}{\sigma_{\Delta P}}\right)$; $V_\tau^S = V_\tau - V_\tau^B$ ($\sigma_{\Delta P}$ tính cuốn chiếu quá khứ) | **Easley, López de Prado & O'Hara (2012)** |
| `vpin_rolling` | DOUBLE | $\text{VPIN} = \frac{\sum |V^B - V^S|}{\sum V}$ trên cửa sổ cuốn chiếu quá khứ | **Easley et al. (2012)** |
| `gk_volatility` | DOUBLE | $\hat{\sigma}_{GK}^2 = \frac{1}{2}[\ln(H/L)]^2 - (2\ln 2 - 1)[\ln(C/O)]^2$ | **Garman & Klass (1980)** |
| `amihud_illiq` | DOUBLE | $\text{ILLIQ}_t = \frac{|r_t|}{\text{TradingValue}_t}$ (khi `TradingValue > 0`) | **Amihud (2002)** |
| `deriv_spot_vol_ratio` | DOUBLE | Tỷ số khối lượng giá trị danh nghĩa `VN30F1M` / Giá trị khớp rổ đại diện cơ sở | Dịch chuyển thanh khoản |

### 4.4. `mart_ews_1m` (Bảng Đầu ra Hệ thống Cảnh báo sớm 3 mức & Đối chứng)
- **Hạt dữ liệu:** 1 dòng = 1 phút giao dịch toàn thị trường (`bucket_1m`).

| Cột | Kiểu | Công thức / Ý nghĩa | Quy tắc chống rò rỉ (DQ-08) |
| :--- | :--- | :--- | :--- |
| `bucket_1m` | TIMESTAMP | Mốc phút đánh giá cảnh báo (UTC+7) | Khóa chính |
| `trade_date` | DATE | Ngày `T` của mốc `bucket_1m` | — |
| `macro_lag_date` | DATE | Ngày nguồn của biến Vĩ mô được ghép vào | **Bắt buộc `macro_lag_date < trade_date` (`T-1`)** |
| `sector_lag_date` | DATE | Ngày nguồn của `Absorption Ratio` 8 ngành | **Bắt buộc `sector_lag_date < trade_date` (`T-1`)** |
| `score_baseline` | DOUBLE | Tín hiệu cảnh báo của Baseline (*Historical VaR / Rolling Vol* trên `VN30`) | Chỉ dùng dữ liệu `< bucket_1m` |
| `score_m1_micro` | DOUBLE | Điểm tổng hợp KLR (`1/NSR`) chỉ từ 4 nhóm chỉ báo vi cấu trúc `1m` | Trọng số khóa từ Sự kiện 1 |
| `score_m2_4layer` | DOUBLE | Điểm tổng hợp KLR (`1/NSR`) đầy đủ 4 tầng (Vi cấu trúc `1m` + Vĩ mô `T-1` + Ngành `T-1`) | Trọng số khóa từ Sự kiện 1 |
| `alert_level` | VARCHAR(10) | `GREEN` (Bình thường), `YELLOW` (Cảnh báo sớm), `RED` (Rủi ro cao) | Ngưỡng phân vị khóa từ Sự kiện 1 |
| `trigger_reason` | VARCHAR(255) | Chuỗi giải trình “hộp trắng” liệt kê các chỉ báo đang vượt ngưỡng tại phút `t` | Minh bạch cho người dùng |
| `is_embargo_window` | BOOLEAN | Đánh dấu 5 phiên hậu chấn sau ngày cú sốc (*López de Prado, 2018*) | Cách ly khỏi tập hiệu chuẩn |

---

## 5. Bảng Từ điển KPI Chính (Theo Mẫu 03 – Cẩm nang KLTN Khoa KTS)

| Nhóm KPI | Tên KPI | Công thức định nghĩa | Đơn vị | Grain / Nguồn | Quy tắc QA |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **DE / QA** | Tỷ lệ khớp đối soát nguồn | `% mốc thời gian có |close_vci - close_dnse| <= 0.1` | `%` | Kỳ × Mã / `reconciliation_log` | `>= 99%` trên `VN30F1M`, `VN30` |
| **DE / QA** | Hệ số tăng tốc Pipeline | `Time(Pandas+CSV) / Time(DuckDB+Parquet)` | `x` lần | Kịch bản S1–S4 / `bench` | Lặp 3 lần lấy trung vị |
| **Vi cấu trúc** | Biên độ tách giãn Basis | `MAX(basis_pts) - MIN(basis_pts)` trong phiên | Điểm / `bps` | 1 phiên / `mart_microstructure_1m` | Kiểm tra không `NULL` |
| **EWS (Đánh giá)** | Noise-to-Signal Ratio (`NSR`) | $\text{NSR} = \frac{B/(B+D)}{A/(A+C)}$ *(Tỷ lệ báo động giả / Tỷ lệ bắt đúng cú sốc — KLR, 1998)* | Tỷ số (`< 1` tốt) | Sự kiện / `mart_ews_1m` | Tính tách biệt trên tập ngoài mẫu |
| **EWS (Đánh giá)** | Thời gian cảnh báo sớm (*Lead Time*) | Khoảng cách phút từ tín hiệu `YELLOW`/`RED` hợp lệ đầu tiên tới đỉnh cú sốc | Phút | Sự kiện / `mart_ews_1m` | Chỉ tính tín hiệu trước tâm chấn |
| **EWS (Đánh giá)** | Tỷ lệ báo động giả (*FAR*) | `% số phút/phiên ngày bình thường phát cảnh báo RED sai` | `%` | Ngày thường / `mart_ews_1m` | Loại trừ cửa sổ `embargo` |
