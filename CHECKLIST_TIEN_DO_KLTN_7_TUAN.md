# CHECKLIST TIẾN ĐỘ & NGHIỆM THU KHÓA LUẬN TỐT NGHIỆP (LỘ TRÌNH 07 TUẦN)
## Đề tài: Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Thanh khoản trên TTCK Việt Nam

- **Sinh viên:** Nguyễn Hữu Đăng (`7143112084` — Lớp `PTDL14`)
- **Giảng viên hướng dẫn:** ThS. Nguyễn Sĩ Thiệu
- **Chuẩn đối chiếu:** Cẩm nang KLTN PTDL 2026 (07 tuần – Phần E0, E2, E6) & Biên bản họp Khoa KTS (26/11/2026)

---

## A. BỐN CỔNG KIỂM SOÁT CHẤT LƯỢNG BẮT BUỘC (MẪU E0)

| Cổng kiểm soát | Mốc thời gian | Điều kiện PASS | Trạng thái hiện tại |
| :--- | :--- | :--- | :---: |
| **Cổng 1 – GO/NO-GO** | Cuối Tuần 1 | Chốt đề tài sạch pháp lý, test truy cập dữ liệu thật, tải & đóng băng `data/raw/` (SHA-256), có Đề cương + BRD | **ĐẠT** *(61/61 tệp thật đã đóng băng SHA-256, 0 lỗi)* |
| **Cổng 2 – KHÓA PHẠM VI** | Cuối Tuần 2 | Khóa Data Dictionary, Star Schema, Kiến trúc hệ thống, EDA sơ bộ & sai lệch đa nguồn; không mở rộng thêm mục tiêu mới | **ĐẠT** *(đã xong Data Dictionary, Ảnh kiến trúc, ingest 535.928 dòng & đối soát 9 cặp)* |
| **Cổng 3 – DEMO MVP** | Cuối Tuần 3 | Chạy trọn luồng `download → ingest → reconcile → mart` + `pytest` PASS + có kết quả chỉ báo đầu tiên | **ĐẠT** *(7 bảng Star Schema Parquet = 449.126 dòng trong 7,68s + 10/10 pytest PASS)* |
| **Cổng 4 – ĐÓNG BĂNG & FULL DRAFT** | Cuối Tuần 5–6 | Khóa bảng kết quả *Ablation Study* & Benchmark DE; hoàn chỉnh Dashboard Power BI và bản thảo toàn văn gửi GVHD | **ĐẠT (Bản thảo FULL DRAFT v2 chuẩn hóa cuối)** *(đã FREEZE SHA-256 36 tệp + 4 trang Dashboard Light Terminal + Toàn văn `27.762` từ / `31` bảng nền trắng chữ đen / `18` hình / `79` trang đánh số Ả Rập từ `MỤC LỤC` `1–76`, trích dẫn ký tự trên, 6 công thức OMML chuẩn Word, văn xuôi tiếng Việt mạch lạc không kèm tiếng Anh trong ngoặc, Tiểu kết & Kết luận sâu theo chuẩn Phạm Ngọc Mai & Nguyễn Như Chiến)* |

---

## B. CHECKLIST CHI TIẾT THEO TỪNG GIAI ĐOẠN

### Tuần 1 – Khởi động, Pháp lý, Tài liệu Thiết kế & Đóng băng Dữ liệu thô
- [x] Chuyển hướng đề tài sang TTCK Việt Nam (100% sạch pháp lý dưới quản lý UBCKNN, định vị quản trị rủi ro phòng thủ)
- [x] Kiểm thử truy cập trực tiếp dữ liệu thật 4 tầng (`Yahoo Finance`, `DNSE`, `VNDirect`, `VCI`) — loại nguồn lỗi (`TCBS`, `FRED`, `VND FInfo`)
- [x] Xác minh 3 sự kiện cú sốc lịch sử có đủ 100% nến `1m` (`15/04/2024`, `03/04/2025`, `20/10/2025`)
- [x] Hoàn thiện Đề cương dự kiến mới (`DCDK _KLTN_Nguyễn Hữu Đăng.docx`) gắn 10 nhóm lý thuyết gốc & so sánh gói Premium đối thủ
- [x] Tạo cấu trúc thư mục dự án (`Dự án Chứng khoán VN/`) và cấu hình `pipeline_config.yaml`
- [x] Hoàn thiện tài liệu `01_Tong_Quan_Du_An.md`, `02_BRD_Yeu_Cau_Nghiep_Vu.md`
- [x] Gửi Đề cương & Phiếu đăng ký đề tài cho GVHD phê duyệt chính thức
- [x] Chạy `python main.py download --layer all` tải và đóng băng 100% dữ liệu thật 4 tầng vào `data/raw/` kèm SHA-256 trong `etl_manifest.duckdb` *(61/61 tệp, 0 lỗi)*
- [x] Lưu giữ minh chứng nguồn gốc dữ liệu (URL, ngày tải, file log `history`) phục vụ hội đồng chấm >7,8 điểm

### Tuần 2 – Thiết kế Hệ thống, Data Dictionary & EDA Sơ bộ
- [x] Hoàn thiện `03_Mo_Hinh_Du_Lieu_va_Data_Dictionary.md` (Star Schema ERD, hạt dữ liệu, 4 Mart + 4 Dim, KPI Dictionary)
- [x] Hoàn thiện ảnh kiến trúc hệ thống (`Mo_Hinh_Kien_Truc_Du_An.png`)
- [x] Xây dựng lõi `02. Pipeline ETL` theo kiến trúc tách task (`config_loader`, `file_registry`, `api_clients`, `transformers`, `dq_rules`, `parquet_lakehouse`, `tasks/`, `pipeline.py`, `main.py`)
- [x] Viết và chạy PASS 5/5 kiểm thử lõi (`test_etl_core.py`)
- [x] Chạy `python main.py ingest --layer all --mode full` và chạy lại lần 2 `--mode incremental` để xác nhận lũy đẳng (`delta = 0`) *(535.928 bản ghi sạch, 41 bản ghi cách ly Quarantine, lần 2 skip 60/60 tệp)*
- [x] Chạy `python main.py reconcile` xuất báo cáo đối soát chéo `VCI` vs `DNSE` (`1m`) và `DNSE` vs `VNDirect` (`1D`) *(lưu tại `05. Benchmark và Báo cáo/reconciliation_summary.csv`)*
- [x] Thực hiện EDA sơ bộ 4 tầng (phân phối lợi suất, missing, số dòng `quarantine`, biên độ Basis 3 sự kiện) *(đã xuất `eda_4layer_report.md`, 2 biểu đồ PNG, `Test_Cases_Matrix.md` 12/12 PASS & `run_sql_checks.py`)*

### Tuần 3 – Xây dựng 4 Bảng Data Mart & Chỉ báo 4 Tầng (Mốc MVP)
- [x] Viết `src/mart/build_dims.py`: sinh 4 bảng chiều `dim_date` (`1.096`), `dim_symbol` (`18`), `dim_sector_icb` (`8`), `dim_event_phase` (`3`)
- [x] Viết `src/mart/build_macro_sector.py`: sinh `mart_macro_market_1d.parquet` (`7.270`, có coalesce DNSE+VNDirect khôi phục `VN30 03/04/2025`) & `mart_sector_1d.parquet` (`5.976`, **Absorption Ratio** PCA 60 phiên trên 8 ngành HOSE – *Kritzman et al., 2011*)
- [x] Viết `src/mart/build_microstructure.py`: sinh `mart_microstructure_1m.parquet` (`434.755`, `Basis`, `ETF spread`, `BVC/VPIN`, `Garman–Klass`, `Amihud`, `deriv_spot_vol_ratio`, `is_zero_range_bar`)
- [x] Tích hợp lệnh `python main.py mart` vào `main.py`, chạy trọn luồng từ `raw/` → `mart/` trong `7,68s` và đạt 10/10 `pytest` PASS (kiểm chứng Star Schema JOIN không nhân dòng)

### Tuần 4 – Động cơ Cảnh báo sớm KLR (1998), Ablation Study & Benchmark DE
- [x] Viết `src/analytics/ews_engine.py`: xây hệ thống cảnh báo 3 mức (`GREEN / YELLOW / RED`) theo **KLR (1998)** (trọng số `1/NSR` hiệu chuẩn thuần trên Sự kiện 1 `15/04/2024`, khóa cứng sang `03/04/2025` và `20/10/2025`) *(xuất `mart_ews_1m.parquet` = `42.383` dòng kèm giải trình hộp trắng `trigger_reason`)*
- [x] Ép chặt 4 nguyên tắc chống rò rỉ dữ liệu (*López de Prado, 2018*): ngưỡng thuần quá khứ, chia nối tiếp, `embargo = 5 phiên` (`3.420` dòng), **trễ `T-1`** cho Vĩ mô & Ngành (kiểm chứng 100% PASS rule `DQ-08` — `0` vi phạm + test hồi quy nhiễu E2/E3 không đổi trọng số E1)
- [x] Chạy **Ablation Study**: đối chứng `Baseline (Historical VaR / Rolling Vol)` vs `M1 (Chỉ 1m)` vs `M2 (Đầy đủ 4 tầng)` theo `NSR`, `Lead Time`, `False Alarm Rate`, `PR-AUC`, `ROC-AUC` *(xuất `ews_ablation_report.md`, 5 bảng CSV, 3 biểu đồ PNG)*
- [x] Chạy kiểm định phi tham số (*Mann–Whitney U* `p=4.01e-162` & *Kruskal–Wallis* `p<1e-58`) và **kiểm tra độ nhạy khung `1m` vs `5m`** (*Zhang et al., 2005* — `5m` nâng PR-AUC M2 `0.161 → 0.190` và giảm NSR `0.404 → 0.319`)
- [x] Viết `src/bench/benchmark_de.py` (`python main.py bench --repeats 3`): so sánh thời gian, RAM đỉnh (Python heap + OS RSS) và dung lượng đĩa giữa `DuckDB + Parquet (ZSTD)` vs `Pandas + CSV` *(S1–S4 tăng tốc TB `24,6x`, tiết kiệm `82,4%` đĩa; **tăng tải 1x→10x lên `4,35M` dòng**: DuckDB `0,21s / 46 MB` vs Pandas `25,28s / 2.739 MB` — **tăng tốc `119,1x`, giảm `60x` RAM**, khớp 100%)*
- [x] Mở rộng bộ `pytest` lên `>= 12` test cases (gồm tiêm lỗi giả lập có nhãn & kiểm thử hồi quy) *(đạt `18/18` pytest PASS)*

### Tuần 5 – Khóa Kết quả & Hoàn thiện Power BI Dashboard (Mốc FREEZE)
- [x] Chốt toàn bộ bảng số liệu và biểu đồ cuối tại `05. Benchmark và Báo cáo/05. Tuần 5 - Kết quả chốt (Freeze)/` (không chỉnh tham số mô hình sau mốc này) *(khóa SHA-256 trọn bộ `36` tệp: 8 Parquet Star Schema + 16 CSV + 12 PNG trong `FREEZE_MANIFEST_SHA256.csv` & tài liệu gốc `BANG_SO_LIEU_CHOT_KLTN_FREEZE.md`)*
- [ ] Xây dựng file Power BI Desktop (`04. Phân tích và Dashboard/01. PowerBI/Dashboard_VNStock_EWS.pbix`) kết nối trực tiếp 4 bảng Fact + 4 bảng Dim Parquet *(đã hoàn thiện trọn bộ mã nạp `PowerQuery_Load_All_Tables.pq`, `Theme_VNStock_EWS.json`, `Huong_Dan_Dung_Dashboard_PowerBI.md` và phiên bản chạy thật trên trình duyệt `Dashboard_VNStock_EWS_Interactive.html`; chỉ cần mở Power BI Desktop lưu thành `.pbix`)*
- [x] Hoàn thiện 4 trang Dashboard (Tổng quan Radar rủi ro; Liên thị trường & Basis; Giải phẫu 3 cú sốc & Ablation Study; Chất lượng dữ liệu DE & Benchmark) + xuất bộ 4 ảnh 16:9 rõ nét lưu vào `Anh_Dashboard_PowerBI/` (`Trang_01..04.png`)
- [x] Viết Từ điển công thức DAX (`04. Phân tích và Dashboard/02. DAX & Metrics Dictionary/PowerBI_DAX_Dictionary.md`) *(40+ measures chuẩn 4 trang + sơ đồ quan hệ Star Schema `1:*`)*

### Tuần 6 – Viết Toàn văn Khóa luận & Phụ lục (Mốc FULL DRAFT)
- [x] Hoàn thiện **Mở đầu** & **Chương 1** (Cơ sở lý luận 10 công trình gốc + Tổng quan 4 nhánh NCKH, bảng định vị & bổ sung `Hình 1.1` Medallion Lakehouse + `Hình 1.2` Khung nghiên cứu 4 tầng)
- [x] Hoàn thiện **Chương 2** (Chiều sâu kỹ thuật: quy trình API 4 tầng, chuẩn hóa từng trường dữ liệu, vòng đời `etl_manifest`, Star Schema ERD `Hình 2.2`, từ điển dữ liệu, công thức `(2.1)–(2.4)`, 8 quy tắc DQ, ngưỡng KLR & thiết kế benchmark)
- [x] Hoàn thiện **Chương 3** (Kết quả DE/Benchmark 1x→10x, phân tích 4 tầng qua 3 cú sốc, kết quả *Ablation Study*, thảo luận thận trọng về `ROC-AUC = 0,6737` / `PR-AUC = 0,1608`, độ nhạy `1m` vs `5m` & Nghịch lý khóa sàn ±7% HOSE)
- [x] Hoàn thiện **Chương 4** (Quy trình vận hành Dashboard theo 3 khung giờ phiên HOSE, phân tích tình huống cảnh báo đúng/sai, 4 trang Dashboard Light Terminal, kiến trúc DAX, điều kiện triển khai & giới hạn thời gian thực)
- [x] Hoàn thiện **Kết luận**, **Tài liệu tham khảo** (26 tài liệu thống nhất trích dẫn ký tự trên `[1]–[26]`) và **3 Phụ lục (A, B, C)** *(xuất `KLTN_Nguyen_Huu_Dang_7143112084_FULL_DRAFT.docx` = `27.762` từ, `31` bảng nền trắng chữ đen, `18` hình, `79` trang với đánh số Ả Rập bắt đầu từ `MỤC LỤC` `1–76`, 6 công thức OMML Cambria Math, văn xuôi liền mạch, Tiểu kết 4 chương & Kết luận ~2,5 trang)*
- [ ] Gửi bản thảo toàn văn cho GVHD góp ý sớm *(sẵn sàng gửi tệp `KLTN_Nguyen_Huu_Dang_7143112084_FULL_DRAFT.docx`)*

### Tuần 7 – Tái lập Môi trường sạch, Slide & Bảo vệ
- [ ] Viết và chạy thành công `scripts/clean_rerun.ps1` trên môi trường ảo trắng (tái lập 100% từ dữ liệu đã đóng băng đến kết quả cuối)
- [ ] Hiệu đính định dạng Word/PDF theo `4. FORMAT KLTN.docx` (font, lề, mục lục tự động, danh mục bảng/hình)
- [ ] Chuẩn bị Slide bảo vệ (10–12 slide theo Mẫu E7 của Khoa) + kịch bản demo trực tiếp trong 5 phút
- [ ] Chuẩn bị sẵn câu trả lời cho 10 câu hỏi phản biện cốt lõi (Mẫu E8: lý do chọn `1m`, chống rò rỉ `T-1`, khác biệt gói Premium, xử lý lỗi schema, bằng chứng dữ liệu thật)

---

## C. CHECKLIST TRƯỚC KHI NỘP KHÓA LUẬN (MẪU E6 – KHOA KTS)

- [ ] Có đầy đủ minh chứng nguồn gốc dữ liệu thật (URL công khai, SHA-256 trong `etl_manifest`, báo cáo đối soát `VCI` vs `DNSE`)
- [ ] Tên đề tài, mục tiêu, 3 câu hỏi nghiên cứu và số liệu nhất quán xuyên suốt Mở đầu → 4 Chương → Kết luận → Slide
- [ ] Số dòng và đối soát trước–sau xử lý (`rows_raw = rows_staged + rows_quarantined + rows_deduped`) được chứng minh đầy đủ
- [ ] Có đối chứng Baseline (*Historical VaR / Rolling Vol*) và kiểm chứng ngoài mẫu chống rò rỉ dữ liệu
- [ ] Trình bày trung thực sai số, tỷ lệ báo động giả và các giới hạn (dữ liệu `1m` không có sổ lệnh Level-2, không phải tư vấn đầu tư)
- [ ] Mọi khuyến nghị gắn trực tiếp với bằng chứng định lượng, không suy diễn nhân quả vô căn cứ
- [ ] Sản phẩm chạy lại được theo `README.md` và `clean_rerun.ps1`, không chỉ chụp ảnh màn hình
- [ ] Kho mã nguồn sạch, không chứa mật khẩu/thông tin nhạy cảm hay dữ liệu giả lập
- [ ] Trích dẫn, hình, bảng, chú thích và tên biến đồng bộ 100%
- [ ] Sinh viên nắm chắc logic từng dòng code, công thức và sẵn sàng demo + trả lời phản biện độc lập
