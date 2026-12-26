# Phiếu rà soát khóa luận Nguyễn Hữu Đăng • 7143112084

Bản FULL_DRAFT_FORMATTED • Tra theo số mục, bảng hoặc cụm từ trong ngoặc kép bằng Ctrl+F. Số trang trong mục lục có thể thay đổi sau khi dàn lại Word.

**Ưu tiên trước khi bảo vệ** — Sửa cách diễn giải 197 phút, định nghĩa nhãn và kết luận so sánh mô hình. Các số dưới đây lấy từ bản thảo, mã hiện có, bộ CSV chốt Tuần 5 và truy vấn trực tiếp mart_ews_1m.parquet. Chưa chạy lại quy trình từ dữ liệu thô, kiểm chứng nguồn bên ngoài hoặc duyệt bố cục từng trang in.

## 1. Ba đoạn nên sửa trước

### 1. Mục 3.3.2, 3.3.3, 3.4, 4.2.2 và Kết luận — E3 ngày 20/10/2025

Mốc 197 là chênh lệch chỉ số dòng giữa tín hiệu đầu phiên và lần đầu VN30 giảm ít nhất 2%. Bảng 3.9 cho thấy cả ba mô hình cùng đạt con số này. Xem hàm evaluate_shock_lead_times trong ews_engine.py. Cần tách thời gian đi trước ngưỡng giá khỏi kết quả phân loại theo H.

| Giờ | Quan sát từ dữ liệu M2 | Cách đọc |
|---|---|---|
| 09:15 | Đỏ, điểm 0,5433, Y = 0 | Ngoài cửa sổ dự báo. Theo phép chấm từng nến, đây là báo động giả. |
| 10:32 | Y lần đầu bằng 1 trong ngày | Bắt đầu cửa sổ 120 nến trước lần chạm ngưỡng. |
| 13:14 | Vàng, điểm 0,2877 | Cảnh báo đầu tiên từ mức vàng trở lên trong cửa sổ, trước mốc 14:01 đúng 47 phút. |
| 14:01 | Xanh, điểm 0,2164 | VN30 lần đầu chạm ngưỡng giảm 2%. |
| 14:07 | Đỏ, điểm 0,3894 | Lần đầu báo đỏ trong phần có Y = 1, sau mốc giảm 2% sáu phút. |

**Đoạn thay thế**

> Ngày 20/10/2025, cả ba mô hình phát cảnh báo đỏ lúc 09:15, cách thời điểm VN30 giảm 2% tổng cộng 197 bước quan sát. Tín hiệu đầu phiên nằm ngoài chân trời đánh giá 120 nến. Trong 120 nến trước khi chỉ số chạm ngưỡng, M2 phát cảnh báo vàng đầu tiên lúc 13:14, sớm 47 phút. Đến 14:01, điểm M2 đã trở về vùng xanh và chuyển sang đỏ lúc 14:07. Diễn biến này cho thấy tín hiệu cảnh báo có thể gián đoạn trong giai đoạn căng thẳng.

Giữ số 197 ở Bảng 3.9 nếu ghi rõ cách đo. Không thay 197 bằng 47 trên toàn văn vì hai số trả lời hai câu hỏi khác nhau.

### 2. Mục 2.4.1–2.4.2 — Nhãn mục tiêu

Cụm “120 phút giao dịch tiếp theo” bỏ sót nến hiện tại. Hàm build_market_panel dùng [t, t+120], tối đa 121 quan sát ở khung 1 phút. Cửa sổ chạy theo sự kiện, có thể qua phiên và bị rút ngắn cuối kỳ. Trong 2.207 nến dương ngoài mẫu, 464 nến đã căng thẳng tại t. Nhãn dựa vào mức giảm giá VN30, nên cần nêu giới hạn khi dùng nó đại diện cho căng thẳng thanh khoản.

**Đoạn thay thế nếu giữ kết quả hiện tại**

> Nghiên cứu dùng mức giảm của VN30 làm biến đại diện cho căng thẳng thị trường có thể đi kèm rủi ro thanh khoản. Nhãn Yₜ bằng 1 nếu điều kiện căng thẳng xuất hiện tại nến t hoặc trong 120 nến một phút kế tiếp thuộc cùng kỳ sự kiện. Vì vậy, kết quả đánh giá bao gồm cả nhận diện trạng thái đang diễn ra và cảnh báo trước khi trạng thái xuất hiện.

Nếu mục tiêu là dự báo sự khởi phát, cần xác định các nến còn có nguy cơ trước sự kiện, loại trạng thái đã căng thẳng, dùng cửa sổ tương lai, xử lý cuối mẫu và hiệu chuẩn lại từ E1. Chỉ bỏ t vẫn có thể tính trúng một đợt đang tiếp diễn. Không dùng lại các chỉ số cũ cho nhãn mới.

### 3. Mục 3.3.4, 3.4 và Kết luận — Trả lời CQ3

**Đoạn thay thế**

> Trên 25.970 nến ngoài mẫu, M2 có ROC-AUC cao nhất trong ba mô hình (0,6737). So với M1, M2 giảm tỷ lệ báo động giả từ mức vàng trở lên từ 9,54% xuống 4,86%, đồng thời tỷ lệ phát hiện giảm từ 16,0% xuống 12,0%. Mô hình cơ sở có tỷ lệ báo động giả thấp hơn (2,55%) và độ chính xác trung bình AP cao hơn (0,1723 so với 0,1608). Việc lựa chọn mô hình vì thế phụ thuộc vào mức độ ưu tiên giữa khả năng xếp hạng rủi ro, phát hiện căng thẳng và hạn chế báo động giả.

**Kiểm tra mẫu số** — M2 ngoài mẫu, loại năm phiên hậu chấn mỗi kỳ theo mã.

| Nhãn | Xanh | Vàng | Đỏ | Tổng |
|---|---:|---:|---:|---:|
| Y = 1 | 1.942 | 119 | 146 | 2.207 |
| Y = 0 | 22.609 | 778 | 376 | 23.763 |

FAR = 1.154/23.763 = 4,86%. TPR = 265/2.207 = 12,01%. Trong 1.419 nến báo vàng hoặc đỏ, 265 nến có Y = 1, tương ứng precision 18,68%. Mục 4.2.2 nên thay “thời lượng ngày thường” bằng “số nến có Y = 0”. Các tỷ lệ này tính theo nến, không đếm số đợt cảnh báo độc lập.

## 2. Đối chiếu phương pháp với mã và dữ liệu

| STT | Vị trí | Phát hiện và cách sửa |
|---:|---|---|
| 4 | 3.3.3, E2 | Ngày 02/04/2025 dùng VIX ngày 01/04 là 21,77. Mức 21,51 ngày 02/04 được dùng cho phiên 03/04. Sửa câu giải thích cảnh báo phiên trước để tránh gán dữ liệu tương lai. |
| 5 | 3.3.1, 3.3.3 | M2 báo vàng trở lên 44/228 nến ngày 02/04, đúng 19,3%. Chỉ 4 trong 44 nến có Y = 1. Gọi đây là tỷ trọng thời gian cảnh báo, tránh quy toàn bộ cho khả năng báo trước cú sốc qua đêm. |
| 6 | Bảng 3.9 | “Cảnh báo sớm” tính từ lần đầu vàng **hoặc đỏ**. Đổi thành “Số nến từ cảnh báo ≥ vàng đầu tiên đến mốc −2%”. E2 có vàng lúc 09:21 và đỏ lúc 09:38, lần lượt trễ 6 và 23 phút. |
| 7 | 2.4.1, Bảng 3.7 | Lưới 0,75–0,95 chỉ dành cho nhóm vi cấu trúc. Theo calibrate_klr_on_e1, z vĩ mô dùng {0,8…2,0}, số cờ {1, 2, 3}, AR {0,68…0,80}, ΔAR {−0,5…1,5}. Ghi đơn vị từng nhóm. |
| 8 | 2.4.1 | _causal_rolling_pct_rank tính Φ của z-score đã chặn trong [−5, 5], với trung bình và độ lệch chuẩn lấy từ quá khứ. Đổi “phân vị cuốn chiếu” thành “điểm chuẩn hóa cuốn chiếu chuyển sang thang [0, 1] qua hàm phân phối chuẩn”. |
| 9 | 2.4.1–2.4.2 | “Mọi chỉ báo 1 phút đều làm mượt ... 15 phút” có ngoại lệ VPIN. Các trung bình ngắn có dùng nến t. Chỉ thống kê tham chiếu trong hàm chuẩn hóa mới dịch một nến. Nêu thời điểm phát tín hiệu sau khi có dữ liệu nến. |
| 10 | 2.4.1 | k = 3 là trung bình trượt ba điểm theo kỳ sự kiện, có thể mang dữ liệu cuối phiên trước sang đầu phiên sau. Tránh hiểu là ba lần vượt ngưỡng liên tiếp. Ở khung 5 phút, đơn vị k là nến. |
| 11 | 2.4.1 | “Tối đa ba chỉ báo vượt ngưỡng lớn nhất” → “tối đa năm chỉ báo đang bật, xếp theo trọng số M2 giảm dần”. Hàm apply_locked_ews lấy fired[:5]. |
| 12 | Bảng 2.5, 2.8, 3.7 và 3.3.2 | H = L chỉ cho biết nến không có biên độ. Điều kiện VN30 giảm trên 0,3% cũng chưa xác nhận giá chạm sàn. Đổi thành “tỷ lệ nến có biên độ bằng 0 khi VN30 giảm trên 0,3%”. Muốn khẳng định khóa sàn cần đối chiếu giá sàn từng mã và bằng chứng về bên mua. |
| 13 | 3.2.1, 3.4 | Tách AR cùng ngày sốc (0,773, 0,819, 0,738) khỏi AR trễ đi vào EWS (0,700, 0,672, 0,698). Cả ba giá trị cùng ngày đều dưới phân vị 80% là 0,826. E3 thấp hơn trung bình 0,740. Bỏ “đều nằm ở vùng đồng pha cao” nếu chưa định nghĩa ngưỡng. |
| 14 | 3.3.1, Kết luận | Hai biến ngành có trọng số 0. Nêu rõ hệ thống tích hợp bốn tầng, còn điểm M2 ở khung 1 phút nhận đóng góp trực tiếp từ 9 biến vi cấu trúc và 3 biến vĩ mô. |
| 15 | 2.4.3, Bảng 3.8–3.10 | Mã gọi average_precision_score. Ghi “AP (Average Precision)” hoặc chú thích cách tính cho cột PR-AUC. Mô tả thêm điểm cơ sở gồm 50% điểm biến động và 50% tỷ lệ vi phạm VaR sau chuẩn hóa. |
| 16 | 3.3.4, 4.2.1 | Khung 5 phút tăng AP của M2 từ 0,1608 lên 0,1895 nhưng FAR vàng trở lên tăng 4,86% → 5,78%, ROC-AUC giảm 0,6737 → 0,6679. Tỷ lệ nhãn dương đổi từ 8,50% sang 7,91%. Thay “lọc nhiễu rất tốt” bằng mô tả từng chỉ tiêu. |
| 17 | 2.3.2, Bảng B.3 | Kruskal–Wallis cho thấy khác biệt chung. Muốn nói ba nhóm tách biệt có thứ tự cần bổ sung trung vị vàng và hậu kiểm. Hai cột N1, N2 theo mã là xanh và đỏ ở các dòng Kruskal–Wallis. |
| 18 | 3.3.4, Bảng B.3 | Nhãn 120 nến chồng lấn, các phút liên tiếp phụ thuộc nhau. Nêu giới hạn khi diễn giải p rất nhỏ. Có thể lấy mẫu lại theo khối. Basis, VPIN, GK cũng tham gia tạo điểm nên so sánh theo màu chỉ có ý nghĩa mô tả nội bộ. |
| 19 | 2.1.2, 3.3.2 | Sửa “tập kiểm định mù E3 ngày 20/10/2025 (13.224 phút)” thành “tập E3 từ tháng 9 đến tháng 11/2025, gồm 13.224 nến sau cách ly, với ngày sốc 20/10/2025”. Dùng “kiểm định ngoài mẫu cuối cùng” nếu thiếu hồ sơ chứng minh quy trình mù. |
| 20 | Bảng 2.8 | Tên bảng nói bốn tầng nhưng chỉ có Tầng 1, 3, 4. Bổ sung hàng Tầng 2 về lợi suất thị trường, giá đóng cửa tham chiếu và chỉ tiêu khối lượng hoặc đổi tên bảng. |
| 21 | Bảng 3.1 | Mart ngày ghi 7.270 + 5.976 trong khi Staging thị trường có 7.265 dòng. Thuyết minh chênh lệch 5 dòng, phạm vi mã và phép nối trước khi điều chỉnh tổng. |
| 22 | 3.1.2, Bảng 3.4, Kết luận | CSV ghi rss_delta_mb. Dùng “mức tăng RSS” thay cho “RAM đỉnh” khi dẫn cột này. Ở tải 10×, mức tăng là 45,52 và 2.738,54 MB. Bỏ suy luận “sát ngưỡng quá tải” trên máy 8 GB vì máy đo có 17,1 GB. |
| 23 | 2.2.3, 3.1.2 | “110 mã rổ VN100” → “110 mã mô phỏng từ 10 bản sao của 11 chuỗi gốc”. Tách trung bình bốn kịch bản 24,59 lần khỏi phép tăng tải 1× đạt 25,1 lần. Ghi đủ DuckDB + Parquet và pandas + CSV. |
| 24 | 3.2.1, Kết luận | Viết “Trong mẫu, tỷ lệ phiên giảm ít nhất 2% ở nhóm có cờ áp lực cao gấp 2,74 lần nhóm còn lại”. Giá trị p = 2,15 × 10⁻⁴ trong đoạn đang gắn với độ lớn biến động, không dùng thay cho kiểm định tỷ lệ. |
| 25 | 3.2.1, Bảng 3.5 | Tài chính và Công nghiệp cùng beta 1,09 theo bảng. Nếu xếp theo beta thì ghi đồng hạng. Nếu xếp theo mức giảm từng ngày, E2 giảm mạnh nhất ở Công nghệ thông tin (−7,21%). Beta 0,47 là số toàn kỳ. |
| 26 | 3.2.2, Bảng 3.6 | Cột p chỉ dành cho áp lực bán. Thêm cột p của GK theo eda_layer4_group_comparison.csv, lần lượt 2,17 × 10⁻¹¹, 0,797, 0,321 và 1,000. Nhóm SSI–HPG cũng chưa đạt ý nghĩa 5% về GK. Ghi đơn vị GK là bps. |
| 27 | 2.3.2, 3.2.2 | Làm rõ ngưỡng α theo từng kiểm định. Với α = 1%, p của BVC nhóm 3 và 4 (0,0169 và 0,0367) đều vượt ngưỡng. Thay “p = 0,00” bằng giới hạn phù hợp độ chính xác đầu ra. Bảng 3.6 thiếu Amihud để dẫn chiếu. |
| 28 | 3.2.3, Kết luận | 20,87/1,39 ≈ 15 lần so với buổi sáng, còn so với chiều là 11,1 lần. Ghi rõ mẫu so sánh. Kiểm tra khối lượng cả đợt ATC được ghi tại một mốc hay đã quy đổi theo phút. |
| 29 | 3.3.1, Bảng 3.7–3.8 | NSR cờ vĩ mô ghi 0,151 trong lời, 0,150 trong bảng. NSR M1 E2 ghi 0,524 và 0,523. Dùng bốn chữ số của CSV tương ứng 0,1505 và 0,5235. |
| 30 | 4.3.1, Bảng 4.4 | Thư mục thật là “04. Phân tích và Dashboard”. Có HTML, ảnh, Power Query, từ điển DAX và hướng dẫn dựng Power BI. Chưa thấy .pbix trong dự án. Phân biệt bản HTML chạy được với bộ tài nguyên dựng Power BI. Chỉ giữ “khớp 100%” khi có bảng đối chiếu. |

## 3. Biên tập câu chữ và trình bày

| STT | Tìm trong Word | Đề nghị |
|---:|---|---|
| 31 | Nguồn Hình 4.3, “từ bộ dữ liệu chốt mốc chốt dữ liệu” | “Nguồn: Tác giả trực quan hóa bộ dữ liệu đã chốt ở Tuần 5.” |
| 32 | 4.2.2, “từ 2 đến ba” | “từ hai đến ba”. Nếu thiếu thống kê tần suất, bỏ số lượng và chữ “thường”. |
| 33 | 3.2.2, “cổ phiếu lẻ” | “từng cổ phiếu trong mẫu”, tránh nhầm với giao dịch lô lẻ. |
| 34 | 3.3.2–3.3.4, “giảm -5,47%”, “bị âm -6 phút”, “nhảy gap giảm ngay” | “giảm 5,47%”, “cảnh báo trễ 6 phút”, “mở cửa thấp hơn 3,06% so với giá đóng cửa phiên trước”. Giữ dấu âm trong bảng lợi suất. |
| 35 | “khóa sàn ±7%” | Dùng “biên độ giá ±7%” khi nói cả hai chiều. Chỉ viết “giảm hết biên độ” khi đã xác nhận giá sàn. |
| 36 | 3.3.1, 3.3.4, 4.4.1 | “đem kiểm” → “đánh giá”, “soi chi tiết” → “phân tích chi tiết”, “chạy mượt” → “đã thử nghiệm trên cấu hình nêu tại mục 2.2.3”. |
| 37 | Mở đầu, Kết luận, “chi phí bằng 0” | Nêu phạm vi, chẳng hạn “không phát sinh phí mua dữ liệu trong phạm vi thử nghiệm”. Tách chi phí máy, công triển khai và vận hành. |
| 38 | “2019[1]”, “theo[26]”, “phương pháp[19]” | Thống nhất khoảng trắng trước chỉ dẫn tài liệu theo mẫu trường. Có 79 vị trí ký tự liền trước dấu [ và chữ số trong các đoạn từ Mở đầu đến hết Kết luận. Kiểm tra trước khi thay để tránh nhầm ký hiệu toán học. |
| 39 | Mở đầu, Bảng 1.3, tài liệu [2] và [3] | Thêm nguồn trực tiếp cho nhận định về nguyên nhân cú sốc, ngày khảo sát và đường dẫn biểu phí. Tách quy chế và quy tắc chỉ số ở [2]. Xác minh tên báo cáo, năm và trang dẫn của [3]. |
| 40 | Mục lục, bìa, cam đoan, cảm ơn | Mục lục đang hiển thị 3, 4 rồi quay về 1. Kiểm tra ngắt phần và cách đánh số theo mẫu trường, cập nhật trường trước khi xuất PDF. Thống nhất “Hà Nội, năm 2026” giữa hai bìa. Điền ngày ký thật ở hai chỗ còn trống. |

## 4. Cách kiểm tra lại

Mã chính nằm tại `02. Pipeline ETL/src/analytics/ews_engine.py`. Các CSV dùng đối chiếu nằm trong `05. Benchmark và Báo cáo/05. Tuần 5 - Kết quả chốt (Freeze)/01. Bang_So_Lieu_Chot`. Truy vấn dưới đây chạy từ thư mục dự án trong DuckDB.

```sql
SELECT bucket_1m, score_m2_4layer, alert_level, is_stress_target,
       is_acute_stress_bar, macro_lag_date, vix_close, trigger_reason
FROM read_parquet('02. Pipeline ETL/data/mart/mart_ews_1m.parquet')
WHERE trade_date IN ('2025-04-02', '2025-04-03', '2025-10-20')
ORDER BY bucket_1m;

SELECT is_stress_target, alert_level, count(*) AS so_nen
FROM read_parquet('02. Pipeline ETL/data/mart/mart_ews_1m.parquet')
WHERE event_id IN ('E2_2025_04', 'E3_2025_10') AND NOT is_embargo_window
GROUP BY is_stress_target, alert_level;
```
