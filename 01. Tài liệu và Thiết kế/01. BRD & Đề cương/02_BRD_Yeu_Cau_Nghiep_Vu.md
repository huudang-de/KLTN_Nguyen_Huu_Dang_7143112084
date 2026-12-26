# TÀI LIỆU YÊU CẦU NGHIỆP VỤ (BUSINESS REQUIREMENTS DOCUMENT – BRD)
## Dự án: Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Căng thẳng Thanh khoản trên Thị trường Chứng khoán Việt Nam

- **Mã dự án:** `KLTN-VNSTOCK-DE-DA-2026`
- **Tác giả:** Nguyễn Hữu Đăng (`7143112084` – Lớp `PTDL14`)
- **Giảng viên hướng dẫn:** ThS. Nguyễn Sĩ Thiệu
- **Ngày lập / Phiên bản:** 2026 — Phiên bản `1.0`

---

## 1. Mục đích Tài liệu & Phạm vi Nghiệp vụ

### 1.1. Mục đích
Tài liệu BRD xác định rõ bài toán nghiệp vụ, đối tượng sử dụng, ranh giới pháp lý, yêu cầu chức năng (FR), yêu cầu phi chức năng (NFR), quy tắc chất lượng dữ liệu (DQ), nguyên tắc chống rò rỉ dữ liệu và tiêu chí nghiệm thu cho hệ thống dữ liệu đa phân khúc 4 tầng và hệ thống cảnh báo sớm căng thẳng thanh khoản trên TTCK Việt Nam.

### 1.2. Phạm vi Trong dự án (In-Scope) và Ngoài dự án (Out-of-Scope)

| Trong phạm vi (In-Scope — Hoàn thành trong 07 tuần) | Ngoài phạm vi (Out-of-Scope — Tránh dàn trải & rủi ro pháp lý) |
| :--- | :--- |
| • Tích hợp dữ liệu thực tế công khai 4 tầng: Vĩ mô `1D` (`Yahoo Finance`), Thị trường chung `1D` (`DNSE`/`VNDirect`), 8 Chỉ số ngành HOSE `1D` (`VCI`), Vi cấu trúc `1m` (`VCI` đối soát chéo `DNSE`).<br>• Xây dựng Lakehouse cục bộ 3 tầng (`Raw → Staging → Mart`) trên `Python + DuckDB + Parquet (ZSTD)` với `etl_manifest` (SHA-256), `quarantine`, `idempotency`.<br>• Đối soát chéo đa nguồn (`VCI` vs `DNSE`) và benchmark hiệu năng so với `Pandas + CSV`.<br>• Tính bộ chỉ báo 4 tầng chuẩn lý thuyết (`Absorption Ratio`, `Basis`, `BVC/VPIN`, `Garman–Klass`, `Amihud`).<br>• Xây dựng và kiểm chứng EWS 3 mức (`Xanh – Vàng – Đỏ`) theo `KLR (1998)` chống rò rỉ dữ liệu (`trễ T-1`, `embargo`), so sánh `Baseline vs M1 vs M2` trên 3 cú sốc (`15/04/2024`, `03/04/2025`, `20/10/2025`).<br>• Xây dựng Dashboard Power BI 4 trang đọc trực tiếp 4 bảng Parquet. | • **KHÔNG** tư vấn đầu tư, không phát tín hiệu mua/bán, không cam kết lợi nhuận giao dịch.<br>• **KHÔNG** xây dựng bot đặt lệnh tự động hay kết nối tài khoản giao dịch thực.<br>• **KHÔNG** sử dụng dữ liệu mật/nội bộ khách hàng hoặc dữ liệu sổ lệnh chờ Level-2 trả phí.<br>• **KHÔNG** triển khai hạ tầng streaming phân tán (Kafka/Spark/Airflow/Cloud) trong 7 tuần (chỉ trình bày ở lộ trình mở rộng Chương 4).<br>• **KHÔNG** đào tạo mô hình Deep Learning/LSTM hộp đen dự báo giá cổ phiếu. |

---

## 2. Đối tượng Sử dụng (Stakeholders / Personas) & Kịch bản Sử dụng

| Nhóm người dùng | Nỗi đau hiện tại | Nhu cầu nghiệp vụ cần hệ thống giải quyết | Đầu ra sử dụng trực tiếp |
| :--- | :--- | :--- | :--- |
| **P1. Bộ phận Quản trị rủi ro & Đội Data tại CTCK / Quỹ vừa & nhỏ** *(Nhóm chính)* | Dữ liệu đa nguồn thiếu đồng nhất; khi cổ phiếu chạm sàn ±7% không xử lý kịp tài sản đảm bảo margin (dư nợ toàn ngành ~395–406 nghìn tỷ đồng). | Cần pipeline chuẩn hóa dữ liệu mở chi phí thấp + cảnh báo sớm căng thẳng thanh khoản trong phiên (`Vàng`/`Đỏ`) giải thích rõ nguyên nhân theo từng nhóm cổ phiếu để chủ động rà soát hạn mức margin. | Pipeline CLI, log đối soát `reconcile`, `mart_ews_1m`, Dashboard Trang 1–2–4. |
| **P2. Nhóm nghiên cứu & Giám sát ổn định tài chính** *(Nhóm chính)* | Khó quan sát định lượng cơ chế lan truyền rủi ro từ vĩ mô (`USD/VND`, `VIX`) sang 8 ngành ICB và liên thông Phái sinh `VN30F1M` – Cơ sở `HOSE`. | Cần bộ dữ liệu chuẩn hóa có kiểm chứng nguồn + công cụ giải phẫu diễn biến 3 cú sốc lịch sử với bằng chứng thống kê phi tham số. | 4 bảng Data Mart Parquet, Báo cáo *Ablation Study*, Dashboard Trang 2–3. |
| **P3. Nhà đầu tư cá nhân quản trị rủi ro phòng thủ** *(Nhóm bổ trợ)* | Bị ngập trong tín hiệu lướt sóng đơn mã nhưng dễ bị động trước các cú sập hệ thống diện rộng (như phiên `20/10/2025` >100 mã sàn). | Cần tín hiệu “đèn giao thông” minh bạch (`Xanh / Vàng / Đỏ`) để chủ động hạ đòn bẩy margin và dừng mở mới vị thế rủi ro khi thị trường căng thẳng. | Dashboard Trang 1 (Trạng thái cảnh báo & lý do kích hoạt). |

---

## 3. Yêu cầu Chức năng (Functional Requirements – FR)

### FR-01: Thu thập & Đóng băng Dữ liệu thô 4 tầng (`download`)
- Hệ thống phải tải tự động bằng Python (không yêu cầu API key thương mại) đủ 4 tầng dữ liệu theo cấu hình tại `config/pipeline_config.yaml`:
  - **Tầng 1 (Vĩ mô `1D`, `2023–2025`):** `VND=X`, `DX-Y.NYB`, `^VIX` từ Yahoo Finance Chart API.
  - **Tầng 2 (Thị trường chung `1D`, `2023–2025`):** `VNINDEX`, `VN30`, `HNX`, `HNX30`, `UPCOM`, `VN30F1M`, `E1VFVN30` từ DNSE và đối soát từ VNDirect.
  - **Tầng 3 (Ngành `1D`, `2023–2025`):** 8 chỉ số ngành HOSE (`VNFIN`, `VNREAL`, `VNMAT`, `VNIND`, `VNCONS`, `VNIT`, `VNENE`, `VNHEAL`) + danh mục phân ngành ICB (`symbols/getAll`) từ VCI.
  - **Tầng 4 (Vi cấu trúc `1m`):** `VN30F1M`, `VN30`, `E1VFVN30` và 8 cổ phiếu (`VCB, FPT, SSI, HPG, VHM, NVL, GMD, VHC`) trên 3 giai đoạn sự kiện (`03–05/2024`, `03–05/2025`, `09–11/2025`) từ VCI; tải song song `VN30F1M` và `VN30` khung `1m` từ DNSE để đối soát chéo.
- Lưu tệp thô bất biến vào `data/raw/{macro|market|sector|microstructure_1m}/` kèm tính toán và ghi nhận mã băm **SHA-256** + thời điểm tải vào `etl_manifest`.

### FR-02: Chuẩn hóa Schema, Kiểm soát Chất lượng & Cách ly Lỗi (`ingest` & `quarantine`)
- Tự động chuẩn hóa các sai khác thực tế giữa các nhà cung cấp:
  - Chuẩn hóa đơn vị giá cổ phiếu & ETF về **VND đồng** (`DNSE`/`VNDirect` nhân `1.000`, `VCI` giữ nguyên; riêng chỉ số điểm như `VN30`, `VN30F1M` giữ nguyên đơn vị điểm).
  - Chuẩn hóa toàn bộ nhãn thời gian về múi giờ **`Asia/Ho_Chi_Minh` (`UTC+7`)**, phân rõ phiên giao dịch HOSE/HNX (`ATO`, `Phiên sáng 09:15–11:30`, `Phiên chiều 13:00–14:30`, `ATC 14:30–14:45`).
- Kiểm tra tự động 6 chiều chất lượng theo **DAMA-DMBOK (2017)**; mọi bản ghi vi phạm (giá `<= 0`, `High < Low`, `Volume < 0`, ngoài giờ giao dịch hợp lệ, khóa trùng) phải được tách riêng sang `data/quarantine/` kèm mã lỗi (`dq_error_code`), tuyệt đối không âm thầm xóa bỏ.

### FR-03: Quản trị Trạng thái & Tính Lũy đẳng (`etl_manifest`)
- Quản lý lịch sử nạp từng tệp nguồn trong `data/etl_manifest.duckdb`.
- Khi chạy lại lệnh `run --mode incremental` trên tệp có `file_hash` (SHA-256) đã ở trạng thái `loaded`, hệ thống phải bỏ qua nạp trùng và bảo đảm **tổng số dòng ở Staging/Mart không thay đổi (`delta = 0`)**. Khi tệp nguồn thay đổi hash, thực hiện ghi đè nguyên tử theo phân vùng (*atomic partition overwrite*).

### FR-04: Đối soát Chéo Đa nguồn (`reconcile`)
- Thực hiện đối soát định lượng giữa nguồn chính (`VCI`) và nguồn đối chiếu (`DNSE`) trên tập giao của `VN30F1M` và `VN30` khung `1m`, và giữa `DNSE` – `VNDirect` trên khung `1D`.
- Xuất báo cáo tự động tỷ lệ khớp mốc thời gian, sai lệch tuyệt đối giá đóng cửa (`max_abs_price_diff`, tỷ lệ khớp 100%) và sai lệch khối lượng (`mean_abs_vol_diff`, tỷ lệ nến lệch).

### FR-05: Xây dựng 4 Bảng Data Mart & Chỉ báo 4 Tầng (`mart`)
- Tính toán đầy đủ và lưu Parquet ZSTD vào `data/mart/`:
  1. `mart_macro_market_1d.parquet`: Biến động tỷ giá `USD/VND`, `DXY`, `VIX` (z-score/phân vị cuốn chiếu quá khứ) ghép với chỉ số `VNINDEX`, `VN30`, `HNX`, `UPCOM`.
  2. `mart_sector_1d.parquet`: Lợi suất và **Absorption Ratio** (*Kritzman et al., 2011*, PCA cửa sổ cuốn chiếu 60 phiên, 2 thành phần chính đầu tiên) trên 8 chỉ số ngành HOSE.
  3. `mart_microstructure_1m.parquet`: `Basis_pts` (`VN30F1M - VN30`), `Basis_bps`, độ lệch ETF `E1VFVN30`, ước lượng áp lực mua–bán chủ động **BVC / VPIN** (*Easley et al., 2012*), **Garman–Klass Volatility** (*1980*), **Amihud Illiquidity** (*2002*) và tỷ trọng thanh khoản phái sinh/cơ sở.
  4. `mart_ews_1m.parquet`: Điểm cảnh báo tổng hợp và nhãn rủi ro 3 mức (`Xanh`, `Vàng`, `Đỏ`) cho từng phút giao dịch kèm cờ giải trình chỉ báo vượt ngưỡng.

### FR-06: Động cơ Cảnh báo sớm 3 mức Chống rò rỉ Dữ liệu (`analyze`)
- Áp dụng **Signals Approach** (*Kaminsky, Lizondo & Reinhart, 1998*): mỗi chỉ báo phát tín hiệu nhị phân khi vượt phân vị lịch sử tính **thuần từ dữ liệu quá khứ**; trọng số từng chỉ báo tính tự động bằng `1 / NSR` trên **Sự kiện 1 (`15/04/2024`)** rồi **khóa cứng** mang sang **Sự kiện 2 (`03/04/2025`)** và **Sự kiện 3 (`20/10/2025`)**.
- Bắt buộc thực thi **4 quy tắc chống rò rỉ dữ liệu** (*López de Prado, 2018*):
  1. Ngưỡng cuốn chiếu chỉ dùng dữ liệu trước thời điểm `t` (không dùng thống kê toàn tập).
  2. Chia tập nối tiếp theo trình tự thời gian (không chia ngẫu nhiên).
  3. Đặt khoảng đệm cách ly **embargo = 5 phiên giao dịch** sau mỗi cú sốc.
  4. Mọi biến khung ngày (Tầng Vĩ mô & `Absorption Ratio` 8 ngành) khi ghép vào phút `t` của ngày `T` **bắt buộc dùng giá trị trễ `T-1`** (đã đóng cửa trước ngày `T`).

### FR-07: Kiểm định Cắt bỏ từng phần (*Ablation Study*) & Kiểm định Thống kê
- So sánh định lượng 3 mô hình trên cùng 2 tập ngoài mẫu (`03/04/2025` và `20/10/2025`):
  - **Baseline:** Mô hình đơn biến *Historical VaR 95% / Rolling Volatility* trên `VN30` (*Kupiec, 1995*).
  - **M1:** EWS chỉ dùng 4 nhóm chỉ báo vi cấu trúc `1m`.
  - **M2 (Đề xuất):** EWS đầy đủ 4 tầng (*Vi cấu trúc `1m` + Vĩ mô `T-1` + Absorption Ratio `T-1`*).
- Xuất các chỉ số đánh giá: **NSR** (*Noise-to-Signal Ratio*), **Lead Time** (số phút cảnh báo sớm trước thời điểm tâm chấn/sập sâu), **False Alarm Rate (FAR)** trên các phiên bình thường, **PR-AUC**, kiểm định phi tham số (*Mann–Whitney U / Kruskal–Wallis*) và **kiểm tra độ nhạy khung `1m` vs `5m`** (*Zhang et al., 2005*).

### FR-08: Trực quan hóa Bảng điều khiển Tương tác (Power BI Desktop)
- Kết nối trực tiếp 4 bảng Parquet + 4 bảng chiều (*Star Schema*) xây dựng 4 trang trực quan:
  - *Trang 1 – Radar Rủi ro Thanh khoản Tổng quan:* Trạng thái `Xanh/Vàng/Đỏ`, bối cảnh Vĩ mô (`T-1`), `Absorption Ratio` ngành và giải trình chỉ báo đang vượt ngưỡng.
  - *Trang 2 – Liên thị trường Cơ sở – Phái sinh – ETF:* Diễn biến `Basis 1m`, `BVC/VPIN`, `Garman–Klass`, `Amihud` theo 4 nhóm cổ phiếu và 4 khung giờ phiên (`ATO`, `Sáng`, `Chiều`, `ATC`).
  - *Trang 3 – Giải phẫu 3 Cú sốc & Đối chứng Ablation Study:* So sánh trực quan `Baseline vs M1 vs M2` trên `15/04/2024`, `03/04/2025`, `20/10/2025`.
  - *Trang 4 – Quản trị Dữ liệu DE & Benchmark:* Tỷ lệ sạch/quarantine, kết quả đối soát `VCI` vs `DNSE`, và biểu đồ so sánh hiệu năng `DuckDB + Parquet` vs `Pandas + CSV`.

---

## 4. Yêu cầu Phi chức năng (Non-Functional Requirements – NFR)

| Mã NFR | Hạng mục | Yêu cầu định lượng cụ thể | Cách kiểm chứng |
| :--- | :--- | :--- | :--- |
| **NFR-01** | **Hiệu năng xử lý (DE Benchmark)** | Quy trình `DuckDB + Parquet (ZSTD)` phải nhanh hơn đáng kể về thời gian thực thi, tiêu thụ RAM đỉnh thấp hơn và dung lượng lưu trữ nhỏ hơn so với quy trình đối chứng `Pandas + CSV` trên cùng tập dữ liệu 4 tầng. | Chạy `python main.py bench --repeats 3`, ghi log CSV & biểu đồ so sánh. |
| **NFR-02** | **Độ tin cậy & Lũy đẳng** | Chạy lại pipeline `>= 2` lượt trên cùng dữ liệu không làm phát sinh bản ghi trùng (`0` duplicate rows) và không sai lệch KPI. | Test tự động `pytest` kịch bản rerun + đối soát SQL. |
| **NFR-03** | **Khả năng tái lập (Reproducibility)** | Toàn bộ pipeline, bộ test `pytest`, benchmark và xuất bảng kết quả phải chạy lại được bằng 1 lệnh trên môi trường ảo Python trắng. | Script `scripts/clean_rerun.ps1` kết thúc bằng `PASS`. |
| **NFR-04** | **Minh bạch & Liêm chính nguồn dữ liệu** | 100% dữ liệu là dữ liệu thực tế từ nguồn công khai xác minh được; lưu đầy đủ URL nguồn, timestamp tải, mã băm SHA-256 trong `etl_manifest` (đáp ứng Biên bản họp Khoa KTS 26/11/2026). | Kiểm tra trực tiếp file log tải, `etl_manifest` và đối soát chéo `VCI` vs `DNSE`. |
| **NFR-05** | **Khả năng mở rộng (Extensibility)** | Thêm mã cổ phiếu mới, ngành mới hoặc giai đoạn cú sốc mới chỉ cần cập nhật `pipeline_config.yaml`, không cần sửa mã lõi pipeline. | Kiểm thử cấu hình YAML với tham số danh mục mới. |

---

## 5. Bộ Quy tắc Chất lượng Dữ liệu (Data Quality Rules – DAMA-DMBOK)

| Mã Rule | Chiều DAMA-DMBOK | Đối tượng áp dụng | Điều kiện hợp lệ (PASS) | Xử lý khi vi phạm (FAIL) |
| :--- | :--- | :--- | :--- | :--- |
| **DQ-01** | Completeness | Toàn bộ 4 tầng | Các cột khóa (`symbol`, `ts`, `close`, `volume`) không `NULL`. | Chuyển bản ghi sang `quarantine` + ghi mã `NULL_REQUIRED`. |
| **DQ-02** | Validity | OHLCV (`1D` & `1m`) | `open > 0`, `high > 0`, `low > 0`, `close > 0`, `volume >= 0`. | Chuyển `quarantine` + mã `INVALID_PRICE_VOL`. |
| **DQ-03** | Consistency | OHLCV (`1D` & `1m`) | `low <= min(open, close)` và `high >= max(open, close)`. | Chuyển `quarantine` + mã `OHLC_INCONSISTENT`. |
| **DQ-04** | Uniqueness | Staging (`1D` & `1m`) | Khóa chính `(source, symbol, ts_vn)` duy nhất 100%. | Khử trùng có ghi log + kiểm soát bằng `etl_manifest`. |
| **DQ-05** | Validity (Domain) | Cổ phiếu HOSE (`1m`) | Thời gian khớp lệnh nằm trong khung phiên hợp lệ `09:00–11:30` hoặc `13:00–14:45` (UTC+7), ngày làm việc T2–T6. | Gắn cờ hoặc tách bản ghi ngoài phiên sang `quarantine`. |
| **DQ-06** | Accuracy (Unit) | Đa nguồn `VCI` vs `DNSE` | Đơn vị giá cổ phiếu sau chuẩn hóa đồng nhất theo **VND đồng**; không có bước nhảy đột biến `1.000x` giữa các nguồn. | Chuẩn hóa hệ số đơn vị tại Transformer + kiểm tra biên độ hợp lý. |
| **DQ-07** | Cross-Source Reconciliation | `VN30F1M`, `VN30` (`1m`) | Sai lệch giá đóng cửa giữa `VCI` và `DNSE` `<= 0,1` điểm trên `>= 99%` mốc thời gian khớp; ghi nhận chi tiết mọi mốc lệch khối lượng. | Xuất bảng `reconciliation_log` và báo cáo sai lệch. |
| **DQ-08** | Anti-Leakage Integrity | `mart_ews_1m` | Với mọi bản ghi tại ngày `T`, ngày nguồn của biến Vĩ mô và `Absorption Ratio` phải thỏa mãn `macro_source_date < T` và `sector_source_date < T`. | Test tự động `pytest` bắt buộc `PASS` 100% trước khi đánh giá mô hình. |

---

## 6. Tiêu chí Nghiệm thu (Acceptance Criteria) & Quản trị Rủi ro

### 6.1. Tiêu chí nghiệm thu tối thiểu
1. Toàn bộ 4 tầng dữ liệu thật được tải, đóng băng tại `data/raw/` và ghi nhận SHA-256 đầy đủ trong `etl_manifest`.
2. Bộ kiểm thử tự động `pytest` (bao gồm các test DQ, idempotency, đối soát nguồn, và anti-leakage `T-1`) đạt **100% PASS** (kể cả kịch bản tiêm lỗi giả lập có nhãn).
3. Báo cáo benchmark `DuckDB + Parquet` vs `Pandas + CSV` hoàn chỉnh với 3 lần lặp đo thời gian, RAM đỉnh và dung lượng đĩa.
4. Báo cáo *Ablation Study* (`Baseline` vs `M1` vs `M2`) trên 3 sự kiện cú sốc độc lập trung thực, không rò rỉ dữ liệu, kèm phân tích độ nhạy `1m` vs `5m`.
5. File Power BI `.pbix` mở chạy trực tiếp trên 4 bảng Parquet và kịch bản `clean_rerun.ps1` tái lập thành công từ đầu.

### 6.2. Ma trận Rủi ro & Phương án Dự phòng

| Rủi ro tiềm ẩn | Mức độ | Phương án phòng ngừa & xử lý |
| :--- | :---: | :--- |
| API công khai (`VCI`/`DNSE`/`Yahoo`) thay đổi cấu trúc hoặc giới hạn tần suất (rate-limit) giữa kỳ | **Cao** | Đóng băng trọn bộ tệp thô trong `data/raw/` ngay Tuần 1 kèm SHA-256; mọi bước ETL/phân tích/bảo vệ chạy hoàn toàn offline từ `data/raw/`. |
| Dữ liệu `1m` ở một vài cổ phiếu midcap (`GMD`, `VHC`) bị thiếu nến ở các phút không có giao dịch | **Trung bình** | Quy ước rõ ràng trong Data Dictionary: không nội suy bừa bãi khối lượng, xử lý phút không khớp với `volume = 0` và `forward-fill` giá đóng cửa chỉ trong cùng phiên giao dịch, không nối qua đêm. |
| Mô hình đầy đủ 4 tầng (`M2`) không vượt trội rõ rệt so với `M1` hoặc `Baseline` trên một sự kiện cụ thể | **Trung bình** | Tuân thủ liêm chính khoa học của Khoa KTS: báo cáo trung thực, phân tích nguyên nhân kinh tế (ví dụ cú sốc ngoại sinh đột ngột so với cú sốc tích tụ nội tại), **tuyệt đối không** tinh chỉnh tham số trên tập kiểm định mù. |
| Nhiễu vi cấu trúc ở khung `1m` làm tăng báo động giả | **Trung bình** | Bổ sung kiểm định độ nhạy khung `5m` và yêu cầu tín hiệu duy trì liên tiếp `k` phút (*persistence filter*) được hiệu chuẩn thuần trên Sự kiện 1. |
