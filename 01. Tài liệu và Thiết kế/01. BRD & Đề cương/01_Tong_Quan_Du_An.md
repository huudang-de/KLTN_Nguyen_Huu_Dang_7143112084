# TỔNG QUAN DỰ ÁN KHÓA LUẬN TỐT NGHIỆP
## Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Căng thẳng Thanh khoản trên Thị trường Chứng khoán Việt Nam

- **Sinh viên thực hiện:** Nguyễn Hữu Đăng — MSV: `7143112084` — Lớp: `PTDL14`
- **Chuyên ngành:** Phân tích dữ liệu trong Kinh tế và Kinh doanh — Khoa Kinh tế số, Học viện Chính sách và Phát triển
- **Giảng viên hướng dẫn:** ThS. Nguyễn Sĩ Thiệu
- **Định hướng kỹ thuật:** Data Engineering (DE) + Data Analytics (DA) + Data Quality/Testing
- **Phiên bản tài liệu:** `v1.0` (2026) — Đã đồng bộ 100% với [DCDK _KLTN_Nguyễn Hữu Đăng.docx](./DCDK%20_KLTN_Nguyễn%20Hữu%20Đăng.docx)

---

## 1. Bối cảnh và Bài toán thực tiễn

Thị trường chứng khoán (TTCK) Việt Nam vận hành hợp pháp dưới sự quản lý của Ủy ban Chứng khoán Nhà nước (UBCKNN) với ba phân khúc liên thông chặt chẽ: **Thị trường cơ sở** (HOSE, HNX, UPCoM), **Thị trường phái sinh** (Hợp đồng tương lai chỉ số `VN30F1M` trên HNX) và **Quỹ hoán đổi danh mục ETF** (`E1VFVN30` trên HOSE). Tuy nhiên, thực tiễn giai đoạn 2024–2025 cho thấy rủi ro căng thẳng thanh khoản hệ thống ngày càng nghiêm trọng bởi 3 yếu tố định lượng rõ ràng:

1. **Cấu trúc dòng tiền nhạy cảm tâm lý đám đông:** Nhà đầu tư cá nhân trong nước chiếm **trên 90%** tổng giá trị giao dịch khớp lệnh trên sàn HOSE (2024–2025) *(VnEconomy, Vietstock)*.
2. **Đòn bẩy ký quỹ (Margin) đạt đỉnh lịch sử:** Tổng dư nợ cho vay toàn ngành CTCK vượt **380.000 tỷ đồng** vào Q3/2025 và ước đạt **406.000 tỷ đồng** cuối năm 2025 (riêng dư nợ margin thuần ~**395.000 tỷ đồng**, tương đương `105% – 120%` vốn chủ sở hữu) *(CafeF, Vietstock, Báo Tin tức)*.
3. **Cơ chế biên độ ±7% HOSE gây đứt gãy thanh khoản cục bộ:** Theo lý thuyết *vòng xoáy thanh khoản* (**Brunnermeier & Pedersen, 2009**) và *trì hoãn khám phá giá dưới biên độ giá* (**Kim & Rhee, 1997**), khi cú sốc xảy ra (như `15/04/2024`: `-4,70%`; `03/04/2025`: `-6,68%`; `20/10/2025`: `-5,47%` với >100 mã sàn), cổ phiếu cơ sở nhanh chóng rơi vào trạng thái **nằm sàn “trắng bên mua”**. Khi đó, báo cáo cuối ngày không còn kịp để ứng phó phòng thủ, trong khi các tín hiệu căng thẳng xuất hiện sớm ở **dữ liệu liên phân khúc 1 phút** (`Basis VN30F1M – VN30` tách giãn biên độ tới `23,17` điểm, khối lượng `VN30F1M` tăng gấp `2,15–2,6` lần ngày thường) kết hợp với bối cảnh vĩ mô và đồng pha suy yếu liên ngành.

Đồng thời, ở góc độ kỹ thuật dữ liệu, thử nghiệm thực tế giữa các nguồn công khai (`VCI`, `DNSE`, `VNDirect`) chỉ ra các lỗi bất đồng nhất thật: lệch đơn vị giá cổ phiếu **1.000 lần** (`46.700` đồng vs `46,7` nghìn đồng), lệch mốc giờ nến ngày (`07:00` vs `09:00` UTC+7) và lệch khối lượng ở **~1,24%** số nến 1 phút của `VN30F1M`.

---

## 2. Mục tiêu và Ba Câu hỏi Nghiên cứu

* **Mục tiêu tổng quát:** Xây dựng hạ tầng Lakehouse cục bộ tích hợp, chuẩn hóa và đối soát chéo **4 tầng dữ liệu** (*Vĩ mô – Thị trường chung – 8 Ngành ICB – Vi cấu trúc 1 phút*) trên TTCK Việt Nam; từ đó thiết kế và kiểm định hệ thống cảnh báo sớm rủi ro căng thẳng thanh khoản **3 mức (`Xanh – Vàng – Đỏ`)** chống rò rỉ dữ liệu qua **3 cú sốc độc lập**.
* **Ba câu hỏi nghiên cứu cốt lõi:**
  1. **CQ1 (DE & Data QA):** Hệ thống tích hợp dữ liệu đa phân khúc 4 tầng cần được thiết kế và đối soát như thế nào để chuẩn hóa dữ liệu bất đồng nhất giữa `VCI`, `DNSE`, `VNDirect` và `Yahoo Finance`, bảo đảm tính lũy đẳng (*idempotency*), cách ly lỗi (*quarantine*) và tối ưu hiệu năng so với `Pandas + CSV`?
  2. **CQ2 (Vĩ mô – Ngành – Vi cấu trúc):** Các chỉ báo vĩ mô (`USD/VND`, `DXY`, `VIX`), mức độ đồng pha liên ngành (`Absorption Ratio` 8 ngành HOSE) và 4 nhóm chỉ báo vi cấu trúc `1m` biến đổi và lan truyền ra sao qua 4 nhóm cổ phiếu, các khung giờ phiên (ATO/sáng/chiều/ATC) và 3 cú sốc có bản chất kinh tế khác nhau?
  3. **CQ3 (Cảnh báo sớm & Kiểm chứng đối chứng):** Khi áp dụng quy trình chống rò rỉ dữ liệu nghiêm ngặt (khóa trễ `T-1` cho biến ngày Vĩ mô/Ngành, chia nối tiếp, khoảng đệm *embargo*), hệ thống cảnh báo sớm đa tầng (`M2`) đạt **NSR, Lead Time, False Alarm Rate và PR-AUC** ra sao so với **Baseline** (*Historical VaR / Rolling Volatility*) và mô hình đơn tầng (`M1`)?

---

## 3. Kiến trúc 4 Tầng Dữ liệu & Nền tảng Lý thuyết Kiểm chứng

Mọi chỉ báo và bước kiểm chứng đều kế thừa từ công trình học thuật kinh điển, **không đặt công thức hay trọng số cảm tính**:

| Tầng thông tin | Nguồn công khai (đã test đạt) | Tần suất & Phạm vi | Chỉ báo chính | Cơ sở lý thuyết gốc |
| :--- | :--- | :--- | :--- | :--- |
| **Tầng 1: Vĩ mô** | Yahoo Finance Chart API | `1D` (`2023–2025`) | `USD/VND`, `DXY`, `CBOE VIX` (biến động & chế độ áp lực ngoại sinh) | **Rey (2015)** (*Global Financial Cycle*); **Chen, Roll & Ross (1986)** |
| **Tầng 2: Thị trường chung** | DNSE (đối soát VNDirect/VCI) | `1D` (`2023–2025`) | `VNINDEX`, `VN30`, `HNX`, `HNX30`, `UPCOM`, `VN30F1M`, `E1VFVN30` | **Brunnermeier & Pedersen (2009)**; **Hasbrouck (1995)** |
| **Tầng 3: 8 Ngành ICB** | VCI (Vietcap API) | `1D` (`2023–2025`) | **Absorption Ratio** (PCA trên 8 chỉ số ngành `VNFIN`, `VNREAL`, `VNMAT`, `VNIND`, `VNCONS`, `VNIT`, `VNENE`, `VNHEAL`) | **Kritzman, Li, Page & Rigobon (2011)** (*JPM*) |
| **Tầng 4: Vi cấu trúc `1m`** | VCI (đối soát chéo DNSE cho `VN30F1M`, `VN30`) | `1m` trên 3 cửa sổ sự kiện (mỗi kỳ 3 tháng) | 1. **Basis** (`VN30F1M – VN30`, bps) & lệch ETF<br>2. **BVC / VPIN** (áp lực mua–bán chủ động)<br>3. **Garman–Klass Volatility**<br>4. **Amihud Illiquidity** & tỷ trọng thanh khoản | **Hasbrouck (1995)**; **Kim & Rhee (1997)**; **Easley, López de Prado & O'Hara (2012)**; **Garman & Klass (1980)**; **Amihud (2002)** |
| **Hạ tầng DE & EWS** | Python + DuckDB + Parquet ZSTD + Power BI | 3 tầng `Raw → Staging → Mart` | `etl_manifest` (SHA-256), `quarantine`, **KLR (`1/NSR`)**, **Purged & Embargoed Validation**, **Ablation Study** | **Armbrust et al. (2021)**; **Raasveldt & Mühleisen (2019)**; **Kimball & Ross (2013)**; **DAMA-DMBOK (2017)**; **Kaminsky, Lizondo & Reinhart (1998)**; **López de Prado (2018)**; **Kupiec (1995)** |

### Danh mục 4 nhóm cổ phiếu đại diện & 3 sự kiện kiểm định
* **Công cụ liên phân khúc:** `VN30`, `VN30F1M`, `E1VFVN30`.
* **4 nhóm cổ phiếu HOSE (8 mã):** Nhóm 1 Trụ dẫn dắt (`VCB`, `FPT`); Nhóm 2 Nhạy đòn bẩy margin (`SSI`, `HPG`); Nhóm 3 Bất động sản biến động cao (`VHM`, `NVL`); Nhóm 4 Công nghiệp – Xuất khẩu nhạy vĩ mô (`GMD`, `VHC`).
* **3 sự kiện cú sốc độc lập:**
  * **Sự kiện 1 (`15/04/2024`, dữ liệu `01/03–31/05/2024`):** Sốc tỷ giá USD/VND & DXY (`-4,70% / -59,99 điểm`) → *Hiệu chuẩn ngưỡng & tính trọng số `1/NSR`*.
  * **Sự kiện 2 (`03/04/2025`, dữ liệu `01/03–31/05/2025`):** Sốc thuế quan đối ứng Hoa Kỳ (`-6,68% / -87,99 điểm`) → *Kiểm định ngoài mẫu đợt 2*.
  * **Sự kiện 3 (`20/10/2025`, dữ liệu `01/09–30/11/2025`):** Sốc giải chấp ký quỹ nội tại & tin thanh tra trái phiếu (`-5,47% / -94,76 điểm`, >100 mã sàn, `VN30F1M` 328.417 HĐ) → *Kiểm định mù độc lập với tham số khóa cứng*.

---

## 4. Sản phẩm Bàn giao, Khác biệt Thị trường & Khả năng Mở rộng

### 4.1. Ba sản phẩm bàn giao thực tế (Tái lập 100%)
1. **Local Data Lakehouse CLI (`02. Pipeline ETL/`):** Bộ lệnh chuẩn `download → run → reconcile → bench → analyze` kèm bộ kiểm thử `pytest` và script chạy mới hoàn toàn `clean_rerun.ps1`.
2. **Động cơ Cảnh báo sớm “Hộp trắng” 3 mức (`Xanh – Vàng – Đỏ`):** Đưa ra trạng thái rủi ro từng phút kèm giải trình định lượng chỉ báo vượt ngưỡng và báo cáo kiểm định *Ablation Study* (`Baseline` vs `M1` vs `M2`).
3. **Power BI Risk Monitoring Dashboard (`04. Phân tích và Dashboard/`):** Kết nối trực tiếp 4 bảng Parquet (`mart_macro_market_1d`, `mart_sector_1d`, `mart_microstructure_1m`, `mart_ews_1m`) với 4 trang phân tích: *Tổng quan cảnh báo*, *Liên thị trường & Basis*, *Giải phẫu 3 cú sốc & Ablation Study*, *Chất lượng dữ liệu & Benchmark DE*.

### 4.2. Khác biệt so với công cụ thương mại trên thị trường
* So với **FireAnt Pro/Cao cấp (`3,83–5,75 tr/năm`)** & **Fialda FData (`1,62–3,5 tr/năm`)**: Không bị giới hạn chiều sâu lịch sử intraday phái sinh (3–12 tháng trên FireAnt), không dùng ngưỡng tĩnh thủ công hay nguồn đơn đóng kín; cung cấp kho dữ liệu mở Parquet/DuckDB đối soát chéo 2 nguồn và kiểm định chống rò rỉ dữ liệu.
* So với **FiinTrade / FiinPro-X (`~400 USD/tháng/ID`)**: Chi phí hạ tầng bằng `0`, tập trung vào rủi ro thanh khoản vi cấu trúc cấp phút (`1m`) dạng “hộp trắng” dễ tích hợp nội bộ thay vì thiên về phân tích cơ bản/BCTC định chế.

### 4.3. Bốn trục khả năng mở rộng (Sau phạm vi KLTN 7 tuần)
1. **Mở rộng dữ liệu (Config-driven YAML):** Mở từ 8 mã đại diện lên >700 mã HOSE/HNX, thêm kỳ hạn `VN30F2M`/`VN100F1M`, chứng quyền và dòng tiền khối ngoại/tự doanh.
2. **Mở rộng độ trễ (Batch → Streaming):** Nâng cấp sang WebSocket thời gian thực (SSI FastConnect/DNSE) + Kafka/ClickHouse + Webhook cảnh báo Telegram/Teams.
3. **Mở rộng mô hình (Rule-based → ML):** Gắn mô hình xác suất (*Logistic Regression, LightGBM, HMM*) và *Intraday VaR/ES* trên nền 4 bảng Data Mart sạch.
4. **Tích hợp nghiệp vụ nội bộ (On-premise B2B):** JOIN `mart_ews_1m` với danh mục cho vay ký quỹ nội bộ của CTCK để chấm điểm rủi ro call margin theo nhóm tài khoản mà không lộ dữ liệu khách hàng ra bên ngoài.

---

## 5. Lộ trình Triển khai 07 Tuần (Theo chuẩn Cẩm nang Khoa KTS)

| Tuần | Mục tiêu bắt buộc | Sản phẩm / Minh chứng bàn giao | Cổng kiểm soát |
| :---: | :--- | :--- | :--- |
| **Tuần 1** | Chốt đề tài, tải & đóng băng dữ liệu thật 4 tầng (SHA-256), hoàn thiện BRD & Đề cương | `DCDK`, `Tổng quan`, `BRD`, dữ liệu `raw/` + log tải nguồn | **GO/NO-GO** |
| **Tuần 2** | Chốt Data Dictionary, Star Schema, thiết kế kiểm thử `pytest` & EDA sơ bộ 4 tầng | `Data Dictionary`, `Ảnh kiến trúc`, báo cáo EDA & sai lệch VCI–DNSE | **KHÓA PHẠM VI** |
| **Tuần 3** | Hoàn thiện Pipeline ETL 3 tầng (`Raw → Staging → 4 Marts`), `etl_manifest` & `quarantine` | CLI chạy trọn luồng + kết quả MVP + ≥5 data quality tests | **DEMO MVP** |
| **Tuần 4** | Chạy `reconcile`, benchmark `DuckDB` vs `Pandas`, xây EWS `KLR` & *Ablation Study* | Bảng benchmark S1–S4, log `pytest`, bảng kết quả `Baseline vs M1 vs M2` | Sửa lỗi lõi |
| **Tuần 5** | Khóa kết quả 3 cú sốc (`04/2024`, `04/2025`, `10/2025`), hoàn thiện Dashboard Power BI | File `.pbix`, bộ bảng/biểu cuối, kiểm tra độ nhạy `1m` vs `5m` | **ĐÓNG BĂNG KẾT QUẢ** |
| **Tuần 6** | Viết hoàn chỉnh toàn văn 4 chương + 3 phụ lục + Tài liệu tham khảo + README | Bản thảo toàn văn gửi GVHD nhận xét | **FULL DRAFT** |
| **Tuần 7** | Chạy tái lập độc lập từ môi trường sạch (`clean_rerun.ps1`), hoàn thiện slide & tập bảo vệ | Gói nộp chuẩn, Slide 10–12 trang, minh chứng tái lập | **NỘP & BẢO VỆ** |
