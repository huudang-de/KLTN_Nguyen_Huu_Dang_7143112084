# MA TRẬN CA KIỂM THỬ CHẤT LƯỢNG DỮ LIỆU & PIPELINE (TEST CASES MATRIX)
## Chuẩn hóa theo Mẫu 04 – Cẩm nang KLTN Khoa KTS & DAMA-DMBOK (2017)

| Test ID | Nhóm kiểm thử | Quy tắc / Kịch bản kiểm tra | Đầu vào & Điều kiện kỳ vọng (PASS) | Mức độ nghiêm trọng | Trạng thái |
| :--- | :--- | :--- | :--- | :---: | :---: |
| **TC-01** | Config | Tải và validate `pipeline_config.yaml` (đủ 4 tầng, 8 ngành, 11 mã `1m`, 3 sự kiện, `lag=1`) | Parse không lỗi, đủ số lượng cấu hình khóa cứng | Cao | **PASS** |
| **TC-02** | DQ-01 Completeness | Kiểm tra `NULL` trên các cột bắt buộc (`symbol`, `ts_vn`, `open..close`, `volume`) | `0` bản ghi `NULL` lọt vào tầng Staging; mọi lỗi đẩy sang `quarantine` với mã `DQ01_NULL_REQUIRED` | Cao | **PASS** |
| **TC-03** | DQ-02 Validity | Kiểm tra giá `<= 0` hoặc `volume < 0` (tiêm lỗi giả lập `open = -5.0`) | Phát hiện 100% lỗi, cách ly với mã `DQ02_INVALID_PRICE_VOL` | Cao | **PASS** |
| **TC-04** | DQ-03 Consistency | Kiểm tra `high >= max(o,c)` và `low <= min(o,c)` (trên dữ liệu thật & tiêm lỗi) | Phát hiện 100% bản ghi lệch OHLC (`40` dòng thật ở `USDVND` đã bị cách ly `DQ03_OHLC_INCONSISTENT`) | Cao | **PASS** |
| **TC-05** | DQ-04 Uniqueness | Khóa tự nhiên `(source, symbol, bucket_1m)` hoặc `(source, symbol, trade_date)` duy nhất | `0` bản ghi trùng trong toàn bộ Staging Parquet | Cao | **PASS** |
| **TC-06** | DQ-05 Domain Session | Nến `1m` phải thuộc T2–T6, khung `09:00–11:30` hoặc `13:00–14:45` UTC+7 | Tách toàn bộ nến nghỉ trưa/ngoài giờ (`1` dòng thật ở `VN30F1M` bị tách `DQ05_OUT_OF_SESSION`) | Trung bình | **PASS** |
| **TC-07** | DQ-06 Unit Normalization | Chuẩn hóa đơn vị cổ phiếu/ETF: `DNSE`/`VNDirect` (nghìn đồng) `×1000` khớp `VCI` (đồng) | `close_dnse == close_vci` trên cùng mốc thời gian (sai số `0,0`) | Cao | **PASS** |
| **TC-08** | DQ-07 Cross-Source | Đối soát chéo `VCI` vs `DNSE` (`1m`) và `DNSE` vs `VNDirect` (`1D`) | Tỷ lệ khớp giá đóng cửa `>= 99%` trên `VN30F1M`, ghi đủ vào `reconciliation_log` | Cao | **PASS** |
| **TC-09** | ETL Idempotency | Chạy lại `ingest --mode incremental` lần 2 trên cùng dữ liệu đã nạp | Skip `60/60` tệp theo SHA-256; tổng số dòng Staging không đổi (`delta = 0`) | Cao | **PASS** |
| **TC-10** | Rollback Recovery | Khôi phục `file_id` về batch hợp lệ `<= target_date` bằng `FileRegistry` | Tìm đúng batch mục tiêu và ghi đè nguyên tử Staging không mất dữ liệu | Trung bình | **PASS** |
| **TC-11** | DQ-08 Anti-Leakage | Khóa trễ `T-1` biến khung ngày Vĩ mô & Ngành khi ghép vào `mart_ews_1m` ngày `T` | `0` vi phạm `macro_lag_date >= trade_date` hoặc `sector_lag_date >= trade_date` | Rất cao | **PASS** |
| **TC-12** | Row Conservation | Đối soát bảo toàn số dòng `rows_raw == rows_staged + rows_quarantined + rows_deduped` | Sai lệch bằng `0` trên toàn bộ `etl_manifest` | Cao | **PASS** *(0 dòng lệch trên 4 tầng)* |
| **TC-13** | Star Schema EWS | Kiểm chứng `mart_ews_1m.parquet` (`42.383` dòng) JOIN với `dim_date` & `dim_event_phase` | Không nhân dòng/mất dòng, `bucket_1m` duy nhất 100% | Cao | **PASS** |
| **TC-14** | Embargo Integrity | Kiểm chứng đúng `5` phiên giao dịch hậu chấn ngay sau ngày cú sốc được gắn cờ `is_embargo_window` | Đủ 5 phiên/sự kiện và không chứa ngày `<= shock_date` | Rất cao | **PASS** |
| **TC-15** | Zero-Leakage Regression | Làm nhiễu toàn bộ dữ liệu E2 & E3 (đảo nhãn, phá chỉ báo) và chạy lại hiệu chuẩn KLR trên E1 | Trọng số `1/NSR`, `persistence` và ngưỡng `Y/R` khớp tuyệt đối 100% | Rất cao | **PASS** |
| **TC-16** | White-Box Explainability | Kiểm tra miền điểm `[0, 1]` và chuỗi giải trình `trigger_reason` trên mọi dòng `YELLOW`/`RED` | `0` điểm ngoài `[0, 1]`, 100% cảnh báo có lý do giải trình rõ ràng | Trung bình | **PASS** |
| **TC-17** | Labeled Fault Injection | Tiêm đồng thời 6 dòng lỗi có nhãn thuộc cả 5 nhóm `DQ-01..DQ-05` trong 1 batch kiểm thử | Cách ly chính xác `6/6` dòng lỗi với đầy đủ 5 mã `dq_error_code` | Cao | **PASS** |
| **TC-18** | DE Benchmark Equivalence | Đối khớp kết quả đầu ra và hiệu năng giữa `DuckDB+Parquet` vs `Pandas+CSV` trên 4 kịch bản S1–S4 | Khớp 4/4 kịch bản (`exact_match=True`), `speedup > 1x`, tiết kiệm `>50%` đĩa | Cao | **PASS** |
