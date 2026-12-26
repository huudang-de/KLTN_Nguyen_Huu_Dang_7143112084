<!-- converted from KLTN_Nguyen_Huu_Dang_7143112084_FULL_DRAFT_FORMATTED.docx -->



BỘ TÀI CHÍNH	BỘ GIÁO DỤC VÀ ĐÀO TẠO

HỌC VIỆN CHÍNH SÁCH VÀ PHÁT TRIỂN












NGUYỄN HỮU ĐĂNG


KHÓA LUẬN TỐT NGHIỆP
CHUYÊN NGÀNH PHÂN TÍCH DỮ LIỆU TRONG KINH TẾ VÀ KINH DOANH

TÊN ĐỀ TÀI: HỆ THỐNG DỮ LIỆU ĐA PHÂN KHÚC VÀ CẢNH BÁO SỚM RỦI RO THANH KHOẢN TRÊN THỊ TRƯỜNG CHỨNG KHOÁN VIỆT NAM







Hà Nội, năm 2026





BỘ TÀI CHÍNH	BỘ GIÁO DỤC VÀ ĐÀO TẠO

HỌC VIỆN CHÍNH SÁCH VÀ PHÁT TRIỂN













KHÓA LUẬN TỐT NGHIỆP


Giảng viên hướng dẫn: ThS. Nguyễn Sĩ Thiệu
Sinh viên thực hiện: Nguyễn Hữu Đăng
Mã sinh viên: 7143112084
Lớp: PTDL14







HÀ NỘI – NĂM 2026

LỜI CAM ĐOAN
Tôi xin cam đoan khóa luận tốt nghiệp với đề tài “Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Thanh khoản trên Thị trường Chứng khoán Việt Nam” là công trình nghiên cứu độc lập của bản thân dưới sự hướng dẫn khoa học trực tiếp của ThS. Nguyễn Sĩ Thiệu.
Toàn bộ dữ liệu sử dụng trong khóa luận được thu thập từ các nguồn công khai hợp pháp và đóng băng kèm mã băm SHA-256; các mã nguồn, kiểm thử tự động, thực nghiệm đo lường hiệu năng và phân tích định lượng đều do tác giả thực hiện trung thực, không sao chép và không chỉnh sửa sai lệch số liệu. Mọi công trình lý thuyết, tài liệu tham khảo và công cụ mã nguồn mở sử dụng đều đã được trích dẫn đầy đủ theo quy định.
Hà Nội, ngày …… tháng …… năm 2026
Sinh viên thực hiện


Nguyễn Hữu Đăng
LỜI CẢM ƠN
Tôi xin bày tỏ lòng biết ơn sâu sắc tới Ban Giám đốc Học viện Chính sách và Phát triển cùng toàn thể quý thầy cô Khoa Kinh tế số đã tận tâm giảng dạy, trang bị nền tảng kiến thức vững chắc về Phân tích dữ liệu trong Kinh tế và Kinh doanh trong suốt bốn năm học.
Tôi xin gửi lời cảm ơn chân thành nhất đến ThS. Nguyễn Sĩ Thiệu, giảng viên hướng dẫn trực tiếp, người đã định hướng khoa học rõ ràng, góp ý chặt chẽ từ khâu xác lập phạm vi pháp lý, chuẩn hóa kiến trúc dữ liệu bốn tầng, thiết kế quy trình kiểm soát rò rỉ dữ liệu đến việc hoàn thiện bản thảo khóa luận.
Cuối cùng, tôi xin cảm ơn gia đình và bạn bè đã luôn động viên, tạo điều kiện tốt nhất để tôi hoàn thành khóa luận này. Mặc dù đã nỗ lực hết sức, bản thảo khó tránh khỏi những hạn chế nhất định; tôi rất mong nhận được các ý kiến đóng góp quý báu từ Hội đồng và quý thầy cô.
Hà Nội, ngày …… tháng …… năm 2026
Sinh viên thực hiện


Nguyễn Hữu Đăng
MỤC LỤC
DANH MỤC CÁC KÝ HIỆU, CHỮ VIẾT TẮT	1
DANH SÁCH CÁC BẢNG SỬ DỤNG	3
DANH SÁCH CÁC BIỂU ĐỒ, ĐỒ THỊ, SƠ ĐỒ, HÌNH ẢNH	4
MỞ ĐẦU	5
1. Lý do chọn đề tài	5
2. Mục tiêu nghiên cứu	6
3. Câu hỏi nghiên cứu	6
4. Đối tượng và phạm vi nghiên cứu	7
5. Phương pháp nghiên cứu	7
6. Đóng góp dự kiến	8
7. Cấu trúc khóa luận	8
CHƯƠNG 1: CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN	9
1.1. Cơ sở lý luận về tích hợp và quản trị chất lượng dữ liệu đa nguồn	9
1.2. Cơ sở lý thuyết về vĩ mô, lan truyền ngành và vi cấu trúc thị trường	11
1.3. Cơ sở lý thuyết về cảnh báo sớm và kiểm soát rò rỉ dữ liệu	12
1.4. Tổng quan nghiên cứu liên quan, khảo sát thị trường và khoảng trống nghiên cứu	14
1.5. Ngăn xếp công nghệ và công cụ triển khai	16
TIỂU KẾT CHƯƠNG 1	18
CHƯƠNG 2: DỮ LIỆU VÀ PHƯƠNG PHÁP	19
2.1. Nguồn dữ liệu bốn tầng, quy trình thu thập và thiết kế chọn mẫu	19
2.2. Kiến trúc hệ thống, chuẩn hóa trường dữ liệu và quản trị chất lượng	22
2.3. Phương pháp tính toán chỉ báo bốn tầng và kiểm định thống kê	28
2.4. Phương pháp xây dựng và kiểm chứng hệ thống cảnh báo sớm	31
TIỂU KẾT CHƯƠNG 2	34
CHƯƠNG 3: KẾT QUẢ VÀ THẢO LUẬN	35
3.1. Kết quả triển khai đường ống dữ liệu và đánh giá hiệu năng	35
3.2. Phân tích diễn biến bốn tầng dữ liệu qua ba sự kiện cú sốc	39
3.3. Kết quả kiểm định hệ thống cảnh báo sớm trên ba sự kiện độc lập	44
3.4. Thảo luận tổng hợp theo ba câu hỏi nghiên cứu	50
TIỂU KẾT CHƯƠNG 3	52
CHƯƠNG 4: HÀM Ý ỨNG DỤNG	53
4.1. Hàm ý đối với xây dựng và quản trị hạ tầng dữ liệu tài chính	53
4.2. Hàm ý quản trị rủi ro phòng thủ và quy trình sử dụng trong phiên	53
4.3. Thiết kế bảng điều khiển, kiến trúc DAX và đối chiếu định vị sản phẩm	55
4.4. Điều kiện triển khai, hạn chế thực tế và hướng phát triển	59
TIỂU KẾT CHƯƠNG 4	61
KẾT LUẬN	62
TÀI LIỆU THAM KHẢO	64
PHỤ LỤC	67
Phụ lục A. Ma trận 18 ca kiểm thử tự động và kiểm soát chống rò rỉ dữ liệu	67
Phụ lục B. Thống kê bổ sung Tầng 2, 10 phiên sụt giảm sâu nhất và Kiểm định phi tham số	68
Phụ lục C. Hướng dẫn tái lập đường ống dữ liệu và trích lục minh chứng SHA-256	69

# DANH MỤC CÁC KÝ HIỆU, CHỮ VIẾT TẮT
| Viết tắt | Tên đầy đủ (Tiếng Anh) | Diễn giải trong khóa luận |
| --- | --- | --- |
| API | Application Programming Interface | Giao diện lập trình ứng dụng |
| AR | Absorption Ratio | Tỷ lệ hấp thụ rủi ro liên ngành theo PCA |
| ATC | At The Close | Phiên khớp lệnh định kỳ đóng cửa (14:30–14:45) |
| ATO | At The Open | Phiên khớp lệnh định kỳ mở cửa (09:00–09:15) |
| BI | Business Intelligence | Trí tuệ kinh doanh / báo cáo phân tích trực quan |
| bps | Basis Points | Điểm cơ bản (1 bps = 0,01%) |
| BVC | Bulk Volume Classification | Phân loại khối lượng chủ động theo nến |
| CSV | Comma-Separated Values | Định dạng tệp dữ liệu phân cách bằng dấu phẩy |
| DAMA-DMBOK | Data Management Body of Knowledge | Khung tri thức quản trị dữ liệu chuẩn quốc tế |
| DAX | Data Analysis Expressions | Ngôn ngữ biểu thức phân tích trong Power BI |
| DE | Data Engineering | Kỹ thuật dữ liệu |
| DNSE | DNSE Securities Joint Stock Company | Công ty Cổ phần Chứng khoán DNSE |
| DQ | Data Quality | Chất lượng dữ liệu |
| DXY | U.S. Dollar Index | Chỉ số sức mạnh đồng đô la Mỹ |
| EDA | Exploratory Data Analysis | Phân tích khám phá dữ liệu |
| ETF | Exchange-Traded Fund | Quỹ hoán đổi danh mục |
| ETL | Extract – Transform – Load | Quy trình trích xuất, chuyển đổi và nạp dữ liệu |
| EWS | Early Warning System | Hệ thống cảnh báo sớm |
| FAR | False Alarm Rate | Tỷ lệ báo động giả |
| GK | Garman–Klass | Ước lượng biến động nội phiên theo giá OHLC |
| HNX | Hanoi Stock Exchange | Sở Giao dịch Chứng khoán Hà Nội |
| HOSE | Ho Chi Minh Stock Exchange | Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh |
| ICB | Industry Classification Benchmark | Chuẩn phân ngành chứng khoán quốc tế |
| JSON | JavaScript Object Notation | Định dạng dữ liệu bán cấu trúc dạng đối tượng |
| KLR | Kaminsky – Lizondo – Reinhart | Phương pháp tiếp cận tín hiệu cảnh báo sớm (1998) |
| KPI | Key Performance Indicator | Chỉ số đo lường hiệu quả cốt lõi |
| NSR | Noise-to-Signal Ratio | Tỷ số nhiễu trên tín hiệu |
| OHLC | Open – High – Low – Close | Giá mở cửa, cao nhất, thấp nhất và đóng cửa |
| OHLCV | Open – High – Low – Close – Volume | Giá mở, cao, thấp, đóng cửa và khối lượng |
| OOS | Out-of-Sample | Kiểm định ngoài mẫu |
| OS | Operating System | Hệ điều hành |
| PCA | Principal Component Analysis | Phân tích thành phần chính |
| PR-AUC | Precision–Recall Area Under Curve | Diện tích dưới đường cong Precision–Recall |
| RAM | Random Access Memory | Bộ nhớ truy cập ngẫu nhiên |
| ROC-AUC | Receiver Operating Characteristic AUC | Diện tích dưới đường cong ROC |
| RSS | Resident Set Size | Bộ nhớ vật lý tiến trình chiếm giữ trong RAM |
| SHA-256 | Secure Hash Algorithm 256-bit | Hàm băm mật mã 256-bit kiểm tra toàn vẹn tệp |
| TPR | True Positive Rate | Tỷ lệ phát hiện đúng |
| UPCoM | Unlisted Public Company Market | Thị trường giao dịch cổ phiếu của công ty đại chúng chưa niêm yết |
| USD | United States Dollar | Đồng đô la Mỹ |
| VaR | Value at Risk | Giá trị chịu rủi ro |
| VCI | Vietcap Securities Joint Stock Company | Công ty Cổ phần Chứng khoán Vietcap |
| VIX | CBOE Volatility Index | Chỉ số biến động hàm ý thị trường Hoa Kỳ |
| VND | Vietnamese Dong | Đồng Việt Nam |
| VPIN | Volume-Synchronized Probability of Informed Trading | Xác suất giao dịch có thông tin đồng bộ khối lượng |
| YAML | YAML Ain’t Markup Language | Định dạng tệp cấu hình dạng văn bản có cấu trúc |
| ZSTD | Zstandard | Thuật toán nén dữ liệu cho định dạng Parquet |

# DANH SÁCH CÁC BẢNG SỬ DỤNG
Bảng 1.1. Tổng hợp nền tảng các công trình lý thuyết gốc áp dụng trong khóa luận	13
Bảng 1.2. Tổng quan bốn nhánh nghiên cứu liên quan và khoảng trống nghiên cứu	15
Bảng 1.3. So sánh định vị giữa hệ thống nghiên cứu và các sản phẩm thương mại tại Việt Nam	15
Bảng 1.4. Tổng hợp ngăn xếp công nghệ, phiên bản và vai trò trong hệ thống	16
Bảng 2.1. Đặc tả nguồn dữ liệu bốn tầng và cấu hình thu thập	19
Bảng 2.2. Danh mục 11 mã dữ liệu Tầng 4 khung 1 phút phân theo phân khúc và nhóm thanh khoản	20
Bảng 2.3. Thiết kế ba sự kiện cú sốc lịch sử và phân vai kiểm định ngoài mẫu	21
Bảng 2.4. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện trong data/mart/	23
Bảng 2.5. Từ điển tóm tắt các trường dữ liệu cốt lõi của mart_microstructure_1m và mart_ews_1m	25
Bảng 2.6. Bộ 8 quy tắc kiểm soát chất lượng dữ liệu tự động từ DQ-01 đến DQ-08	26
Bảng 2.7. Ma trận 6 bản ghi tiêm lỗi có nhãn kiểm chứng bộ quy tắc DQ-01 đến DQ-05	27
Bảng 2.8. Tổng hợp hệ thống chỉ báo bốn tầng và phương pháp xử lý biên	30
Bảng 3.1. Quy mô dữ liệu bốn tầng, kiểm soát bảo toàn dòng và 8 bảng lược đồ hình sao	35
Bảng 3.2. Kết quả đối soát chéo đa nguồn VCI–DNSE (1m) và DNSE–VNDirect (1D)	36
Bảng 3.3. Kết quả đo hiệu năng DuckDB + Parquet so với Pandas + CSV trên S1–S4 (tải 1x)	37
Bảng 3.4. Kết quả kiểm thử tăng tải từ 1x đến 10x (435 nghìn đến 4,35 triệu dòng)	38
Bảng 3.5. Đặc trưng rủi ro và mức sụt giảm của 8 Chỉ số Ngành ICB HOSE (2023–2025)	41
Bảng 3.6. So sánh Garman–Klass và áp lực bán BVC theo 4 nhóm cổ phiếu (Ngày thường so với 3 ngày sốc)	43
Bảng 3.7. Ngưỡng, tỷ số NSR và trọng số 1/NSR hiệu chuẩn thuần trên Sự kiện 1	44
Bảng 3.8. Kết quả kiểm định cắt bỏ từng phần đối chứng mô hình cơ sở, M1 và M2 trên ba sự kiện	47
Bảng 3.9. Thời gian cảnh báo sớm và tỷ lệ cảnh báo phiên T-1 qua ba cú sốc	48
Bảng 3.10. Kiểm định độ nhạy khung 1 phút so với 5 phút trên tập ngoài mẫu gộp (E2+E3)	50
Bảng 4.1. Khung hành động quản trị rủi ro phòng thủ theo mức cảnh báo và nhóm đối tượng	54
Bảng 4.2. Danh mục các thước đo DAX cốt lõi và bảng nguồn trong mô hình Power BI	55
Bảng 4.3. Đối chiếu định vị sau triển khai giữa hệ thống nghiên cứu và giải pháp thương mại	59
Bảng 4.4. Cấu trúc năm thư mục sản phẩm và gói minh chứng tái lập nộp hội đồng	59
Bảng A.1. Ma trận 18 ca kiểm thử tự động của hệ thống	67
Bảng B.1. Đặc trưng phân phối lợi suất và rủi ro đuôi của 7 chuỗi Tầng 2 (2023–2025)	68
Bảng B.2. 10 phiên sụt giảm sâu nhất của VN-Index giai đoạn 2023–2025	68
Bảng B.3. Kết quả kiểm định phi tham số trên tập ngoài mẫu (E2+E3)	69
Bảng C.1. Trích lục minh chứng nguồn dữ liệu thực tế và mã băm SHA-256 (10/61 tệp)	70

# DANH SÁCH CÁC BIỂU ĐỒ, ĐỒ THỊ, SƠ ĐỒ, HÌNH ẢNH
Hình 1.1. Kiến trúc khái niệm Medallion Lakehouse ba tầng và kiểm soát chất lượng dữ liệu	10
Hình 1.2. Khung nghiên cứu tổng thể và cơ chế lan truyền rủi ro thanh khoản bốn tầng	14
Hình 2.1. Kiến trúc tổng thể hệ thống tích hợp dữ liệu đa phân khúc và cảnh báo sớm	22
Hình 2.2. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện Parquet	23
Hình 3.1. So sánh thời gian thực thi, hệ số tăng tốc, RAM đỉnh và dung lượng đĩa trên S1–S4	38
Hình 3.2. Đường cong tăng tải 1x → 10x về độ trễ, RAM OS RSS và dung lượng đĩa	39
Hình 3.3. Diễn biến VN-Index và chỉ số VIX giai đoạn 2023–2025 tại ba mốc cú sốc	40
Hình 3.4. Chế độ áp lực Vĩ mô trễ T-1 và tác động lên rủi ro đuôi giảm VN-Index ngày T	41
Hình 3.5. Diễn biến tỷ lệ hấp thụ rủi ro 8 ngành HOSE và mức giảm từng ngành tại ba cú sốc	42
Hình 3.6. Biên độ tách giãn Basis 1 phút (VN30F1M − VN30) trong ba ngày cú sốc	43
Hình 3.7. Hồ sơ thanh khoản nội phiên HOSE và khuếch đại biến động theo 4 nhóm cổ phiếu	44
Hình 3.8. So sánh ROC-AUC, NSR (YELLOW+) và FAR (RED) ngoài mẫu giữa mô hình cơ sở, M1 và M2	48
Hình 3.9. Diễn biến VN30 và vùng cảnh báo ba mức trong ba ngày sốc	49
Hình 3.10. So sánh hiệu năng ngoài mẫu giữa khung lấy mẫu 1 phút và 5 phút	50
Hình 4.1. Bảng điều khiển Trang 1 — Radar rủi ro tổng quan, nến VN30 và nhật ký giải thích	57
Hình 4.2. Bảng điều khiển Trang 2 — Liên thị trường Basis 1m, bảng điện tử 8 mã và hồ sơ HOSE	57
Hình 4.3. Bảng điều khiển Trang 3 — Giải phẫu ba cú sốc, kiểm định cắt bỏ và độ nhạy 1 phút so với 5 phút	58
Hình 4.4. Bảng điều khiển Trang 4 — Quản trị chất lượng DE, đối soát đa nguồn và tăng tải 10x	58

# MỞ ĐẦU
## 1. Lý do chọn đề tài
Thị trường chứng khoán Việt Nam vận hành dưới sự quản lý của Ủy ban Chứng khoán Nhà nước theo Luật Chứng khoán năm 2019[1]. Cấu trúc thị trường gồm ba phân khúc gắn bó chặt chẽ. Đó là thị trường cơ sở trên Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh (HOSE), Sở Giao dịch Chứng khoán Hà Nội (HNX) và thị trường giao dịch cổ phiếu của công ty đại chúng chưa niêm yết (UPCoM). Bên cạnh đó là hợp đồng tương lai chỉ số VN30F1M trên HNX và quỹ hoán đổi danh mục (ETF) E1VFVN30[2, 3]. Giai đoạn 2023–2025 chứng kiến thanh khoản tăng nhanh, kéo theo độ nhạy lớn hơn trước các cú sốc bên ngoài và áp lực đòn bẩy trong nước. Ba đặc điểm cần lưu ý là nhà đầu tư cá nhân chiếm tỷ trọng lớn trên HOSE, dư nợ cho vay ký quỹ toàn ngành công ty chứng khoán giữ ở mức cao năm 2025, và biên độ giá ±7% trên sàn HOSE. Khi lực bán tháo dồn đột ngột, cơ chế biên độ này dễ làm cổ phiếu giảm sàn mất bên mua[17].
Giai đoạn 2024–2025 có ba phiên sụt giảm sâu với nguyên nhân rất khác nhau. Ngày 15/04/2024, VN-Index giảm 4,70% do áp lực tỷ giá giữa đồng đô la Mỹ (USD) và đồng Việt Nam (VND) (USD/VND) cùng chỉ số sức mạnh đồng đô la Mỹ (DXY). Ngày 03/04/2025, thông tin thuế quan đối ứng của Hoa Kỳ công bố qua đêm kéo VN-Index giảm 6,68%. Còn ngày 20/10/2025, áp lực giải chấp ký quỹ trong nước đẩy VN-Index giảm 5,47%, khối lượng VN30F1M vọt lên 328.417 hợp đồng. Trước những nhịp biến động nhanh như vậy, báo cáo cuối ngày luôn bị trễ. Các dấu hiệu căng thẳng sớm thường lộ ra trước ở dữ liệu vi cấu trúc 1 phút, nếu đặt cạnh bối cảnh vĩ mô và diễn biến liên ngành.
Về mặt dữ liệu, việc gom nguồn công khai từ VCI, DNSE, VNDirect và Yahoo Finance trên thị trường chứng khoán Việt Nam gặp nhiều điểm không khớp. Đơn vị giá lệch nhau, múi giờ khác nhau, có phiên bị thiếu và quy ước khối lượng cũng không thống nhất. Trong khi đó, các nền tảng trả phí lại đóng kín dữ liệu gốc hoặc giới hạn lịch sử nến 1 phút của phái sinh. Từ khoảng trống thực tế đó, khóa luận chọn đề tài: “Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Thanh khoản trên Thị trường Chứng khoán Việt Nam”.
## 2. Mục tiêu nghiên cứu
Mục tiêu chung của khóa luận là xây dựng và đánh giá một kho dữ liệu phân tích cục bộ cho thị trường chứng khoán Việt Nam. Hệ thống gom bốn tầng dữ liệu công khai gồm Vĩ mô, Thị trường chung, 8 ngành theo chuẩn phân ngành quốc tế (ICB) và Vi cấu trúc 1 phút. Trên dữ liệu này, đề tài xây dựng và kiểm định mô hình cảnh báo sớm căng thẳng thanh khoản ba mức độ, có kiểm soát rò rỉ dữ liệu qua ba cú sốc độc lập.
Cụ thể, khóa luận thực hiện ba mục tiêu. Đầu tiên là dựng đường ống tích hợp đa nguồn có tính lũy đẳng, tách riêng bản ghi lỗi và đối soát chéo giữa các nhà cung cấp. Dữ liệu đầu ra tổ chức theo lược đồ hình sao trên DuckDB và Parquet, rồi so sánh hiệu năng với Pandas đọc tệp dữ liệu phân cách bằng dấu phẩy (CSV) ở nhiều quy mô tải. Tiếp theo là phân tích diễn biến rủi ro thanh khoản bốn tầng qua bốn nhóm cổ phiếu, các khung giờ phiên HOSE và ba cú sốc lịch sử. Cuối cùng là kiểm định ngoài mẫu mô hình cảnh báo sớm ba mức theo phương pháp tín hiệu Kaminsky–Lizondo–Reinhart (KLR), kèm bốn trang báo cáo trực quan phục vụ quản trị rủi ro phòng thủ.
## 3. Câu hỏi nghiên cứu
Từ các mục tiêu đã xác định, khóa luận tập trung giải đáp ba câu hỏi nghiên cứu sau:
•  Câu hỏi nghiên cứu 1 (CQ1): Hệ thống tích hợp dữ liệu đa phân khúc bốn tầng cần được thiết kế, chuẩn hóa và đối soát chéo như thế nào giữa các nguồn công khai nhằm bảo đảm tính lũy đẳng, cách ly bản ghi lỗi, toàn vẹn lược đồ hình sao và cải thiện hiệu năng xử lý so với quy trình Pandas trên tệp CSV kể cả khi mở rộng quy mô tải?
•  Câu hỏi nghiên cứu 2 (CQ2): Các biến vĩ mô như USD/VND, DXY, chỉ số biến động hàm ý thị trường Hoa Kỳ (VIX), mức độ đồng pha của 8 ngành HOSE qua chỉ số Tỷ lệ hấp thụ rủi ro (Absorption Ratio) và bốn nhóm chỉ báo vi cấu trúc cấp 1 phút gồm Basis, phân loại khối lượng chủ động (BVC), xác suất giao dịch có thông tin đồng bộ khối lượng (VPIN), biến động Garman–Klass và độ kém thanh khoản Amihud biến đổi ra sao qua bốn nhóm cổ phiếu đại diện, các khung giờ phiên giao dịch và ba sự kiện cú sốc có bản chất khác nhau?
•  Câu hỏi nghiên cứu 3 (CQ3): Dưới quy trình kiểm soát rò rỉ dữ liệu theo trình tự thời gian gồm độ trễ một phiên cho biến ngày, phân chia nối tiếp và khoảng đệm cách ly năm phiên hậu chấn, hệ thống cảnh báo sớm bốn tầng M2 đạt hiệu năng định lượng ra sao so với mô hình cơ sở giá trị chịu rủi ro (VaR) lịch sử kết hợp biến động trượt và mô hình vi cấu trúc đơn tầng M1, cũng như độ nhạy giữa khung lấy mẫu 1 phút và 5 phút?
## 4. Đối tượng và phạm vi nghiên cứu
Khóa luận nghiên cứu ba phần chính: đường ống tích hợp dữ liệu tài chính đa nguồn, diễn biến rủi ro thanh khoản liên phân khúc và cơ chế cảnh báo sớm trên thị trường chứng khoán Việt Nam. Toàn bộ dữ liệu đều lấy từ nguồn công khai hợp pháp. Từ ngày 01/01/2023 đến ngày 31/12/2025, chuỗi khung ngày gồm Tầng 1 (USD/VND, DXY, VIX), Tầng 2 (VNINDEX, VN30, HNX, HNX30, UPCOM, VN30F1M, E1VFVN30) và Tầng 3 (8 chỉ số ngành ICB sàn HOSE). Riêng Tầng 4 khung 1 phút gồm 11 mã: VN30F1M, VN30, E1VFVN30 và 8 cổ phiếu đại diện cho bốn nhóm thanh khoản trên HOSE. Dữ liệu 1 phút phủ ba cửa sổ sự kiện độc lập, mỗi kỳ ba tháng (tháng 03–05/2024, tháng 03–05/2025 và tháng 09–11/2025).
Về phạm vi ứng dụng và pháp lý, nghiên cứu được giới hạn chặt chẽ trong khuôn khổ học thuật và quản trị rủi ro phòng thủ. Hệ thống không đưa ra khuyến nghị mua bán chứng khoán, không sử dụng dữ liệu sổ lệnh chờ cấp hai trả phí và không kết nối đặt lệnh giao dịch thực.
## 5. Phương pháp nghiên cứu
Khóa luận kết hợp kỹ thuật hệ thống dữ liệu với phân tích định lượng tài chính. Phần kỹ thuật dùng kiến trúc hồ dữ liệu phân tầng Medallion[5], lược đồ hình sao[18], DuckDB[23] và khung quản trị chất lượng DAMA-DMBOK[9]. Phần định lượng kế thừa lý thuyết chu kỳ tài chính toàn cầu[24], vòng xoáy thanh khoản[6], tỷ lệ hấp thụ rủi ro liên ngành[19], cơ chế khám phá giá và tác động biên độ giá[14, 17]. Các chỉ báo vi cấu trúc gồm BVC/VPIN[10], Garman–Klass[13] và Amihud[4]. Mô hình cảnh báo dùng phương pháp tín hiệu KLR[15], kiểm soát rò rỉ dữ liệu chuỗi thời gian[22], đối chứng VaR lịch sử[20] và kiểm tra độ nhạy đa tần suất[26]. Khác biệt giữa các chế độ thị trường được kiểm định bằng Mann–Whitney U và Kruskal–Wallis, phù hợp với lợi suất tài chính có đuôi béo[8].
## 6. Đóng góp dự kiến
Về học thuật, đề tài đề xuất khung tích hợp bốn tầng dữ liệu từ vĩ mô, thị trường chung, nhóm ngành ICB đến vi cấu trúc 1 phút, đi kèm kỷ luật kiểm soát rò rỉ thời gian. Thử nghiệm trên một thị trường mới nổi có biên độ ±7% giúp làm rõ hai điểm. Một là vai trò lọc nhiễu của bối cảnh vĩ mô. Hai là giới hạn của dữ liệu nến khi cổ phiếu khóa sàn cứng.
Về ứng dụng, khóa luận bàn giao một hệ thống dữ liệu mở chi phí bằng 0 và chạy lại được ngoại tuyến. Gói bàn giao gồm 61 tệp thô đóng băng kèm mã băm mật mã 256-bit (SHA-256), tám bảng Parquet phân tích và 18 ca kiểm thử tự động. Ngoài ra còn có báo cáo đo hiệu năng từ tải 1x đến 10x và bộ bốn trang báo cáo trực quan hỗ trợ giám sát rủi ro phòng thủ.
## 7. Cấu trúc khóa luận
Ngoài Mở đầu, Kết luận, Tài liệu tham khảo và ba Phụ lục A, B, C, khóa luận gồm bốn chương. Chương 1 trình bày cơ sở lý luận về hạ tầng dữ liệu, vi cấu trúc thị trường, cảnh báo sớm KLR, tổng quan nghiên cứu, khảo sát công cụ thương mại và ngăn xếp công nghệ. Chương 2 mô tả nguồn dữ liệu bốn tầng, kiến trúc đường ống ba tầng, cách chuẩn hóa từng trường, tám quy tắc chất lượng, công thức chỉ báo và kỷ luật chống rò rỉ dữ liệu. Chương 3 báo cáo kết quả chạy đường ống, đối soát đa nguồn, đo hiệu năng tăng tải 1x đến 10x, phân tích ba sự kiện cú sốc, kiểm định cắt bỏ từng phần và độ nhạy 1 phút so với 5 phút. Chương 4 nêu hàm ý xây dựng hạ tầng, quy trình theo dõi trong phiên, kiến trúc công thức ngôn ngữ biểu thức phân tích (DAX), điều kiện triển khai, hạn chế và hướng phát triển.
# CHƯƠNG 1: CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN
## 1.1. Cơ sở lý luận về tích hợp và quản trị chất lượng dữ liệu đa nguồn
### 1.1.1. Kiến trúc hồ dữ liệu phân tầng, mô hình chiều và xử lý hướng cột
Khi nhận dữ liệu dạng đối tượng JavaScript (JSON) hay CSV từ nhiều giao diện lập trình ứng dụng (API), kho dữ liệu quan hệ truyền thống thường tốn kém và thiếu linh hoạt. Kiến trúc hồ dữ liệu phân tầng Medallion[5] khắc phục điều này bằng cách chia dữ liệu làm ba tầng rõ ràng. Tầng thô giữ nguyên tệp gốc kèm mã băm để kiểm toán và chạy lại khi cần. Tầng chuẩn hóa làm sạch, thống nhất lược đồ, đổi múi giờ và tách bản ghi lỗi sang vùng cách ly. Tầng phân tích sắp xếp dữ liệu sạch theo cấu trúc tối ưu cho mô hình định lượng và báo cáo trực quan (Hình 1.1).
Ở tầng phân tích, lược đồ hình sao[18] tách bảng sự kiện (lưu số liệu đo lường) khỏi bảng chiều (lưu ngữ cảnh như thời gian, mã chứng khoán, ngành và kỳ sự kiện). Quan hệ một–nhiều theo một chiều giúp tránh nhân đôi dòng khi gộp bảng và giữ ổn định bộ lọc trên Power BI. Về lưu trữ, Apache Parquet nén Zstandard (ZSTD) lưu dữ liệu theo cột kèm cực tiểu và cực đại từng nhóm dòng. Nhờ vậy, hệ thống chỉ đọc đúng cột cần thiết và bỏ qua sớm các khối không khớp điều kiện. Trên nền đó, DuckDB[23] truy vấn trực tiếp trên tệp Parquet mà không cần nạp toàn bộ tệp CSV vào RAM như Pandas.
Kho dữ liệu máy chủ thường đòi hỏi dịch vụ cơ sở dữ liệu chạy nền và chi phí bản quyền cao. Ngược lại, bộ Python, DuckDB và Parquet nén ZSTD rất hợp với các nhóm nghiên cứu hoặc bộ phận quản trị rủi ro quy mô nhỏ. Mọi thứ chạy gọn ngay trong tiến trình phân tích, dễ quản lý mã nguồn, kiểm thử tự động bằng Pytest và xử lý tốt hàng triệu nến nội phiên trên máy trạm thông thường.

Hình 1.1. Kiến trúc khái niệm Medallion Lakehouse ba tầng và kiểm soát chất lượng dữ liệu
Nguồn: Tổng hợp thiết kế khái niệm của tác giả dựa trên[5, 9, 18, 23].
### 1.1.2. Quản trị chất lượng dữ liệu DAMA-DMBOK và kiểm soát toàn vẹn trong tài chính
Dữ liệu thị trường công khai thường chứa nhiều lỗi dữ liệu tiềm ẩn như thiếu nến giao dịch, sai lệch quan hệ giữa bốn mức giá mở cửa, cao nhất, thấp nhất và đóng cửa (OHLC), trùng lặp khóa thời gian khi chạy lại đường ống, bất đồng nhất đơn vị giá giữa các nhà cung cấp hoặc xuất hiện nến nằm ngoài khung giờ giao dịch chính thức. Khung quản trị chất lượng DAMA-DMBOK[9] chuẩn hóa việc kiểm soát chất lượng dữ liệu theo sáu chiều cốt lõi gồm tính đầy đủ, tính hợp lệ, tính nhất quán, tính duy nhất, tính chính xác và tính kịp thời.
Để kết quả đáng tin cậy và kiểm chứng được, quy trình trích xuất – chuyển đổi – nạp dữ liệu (ETL) tài chính cần đáp ứng ba yêu cầu. Trước hết là tính lũy đẳng: sổ etl_manifest lưu mã băm SHA-256 của từng tệp nguồn, nên chạy lại chế độ gia tăng sẽ bỏ qua tệp đã nạp và không sinh dòng trùng. Kế tiếp là tách lỗi sang vùng cách ly kèm mã lỗi, thay vì xóa ngầm. Tổng số dòng thô phải luôn bằng dòng sạch cộng dòng cách ly và dòng khử trùng. Sau cùng là đối soát chéo nhiều nguồn để phát hiện sớm phiên thiếu hoặc lệch quy ước khối lượng trước khi tính chỉ báo.
Với lưu trữ dạng tệp, việc ghi đè phân vùng Parquet cũng cần xử lý cẩn thận. Nếu mất điện hoặc tràn bộ nhớ giữa chừng, tệp đích rất dễ hỏng phần chân tệp. Do đó, kỹ thuật ghi vào tệp tạm rồi hoán đổi tên nguyên tử ở cấp hệ điều hành, kết hợp khôi phục theo mốc ngày, giúp đường ống vận hành an toàn hơn.
## 1.2. Cơ sở lý thuyết về vĩ mô, lan truyền ngành và vi cấu trúc thị trường
### 1.2.1. Đặc thù thị trường chứng khoán Việt Nam: biên độ giá ±7%, đòn bẩy ký quỹ và phái sinh VN30F1M
Cơ chế giao dịch trên thị trường chứng khoán Việt Nam[2] có ba đặc điểm ảnh hưởng trực tiếp tới rủi ro thanh khoản trong phiên. Trước tiên, sàn HOSE chia ngày giao dịch thành các khung giờ cố định: mở cửa định kỳ (ATO) từ 09:00 đến 09:15, khớp liên tục sáng từ 09:15 đến 11:30, nghỉ trưa đến 13:00, khớp liên tục chiều đến 14:30 và đóng cửa định kỳ (ATC) từ 14:30 đến 14:45. Cách chia này tạo nên hồ sơ thanh khoản hình chữ U, dồn mạnh vào phiên ATC[25]. Thứ hai, biên độ ±7% giúp hãm biến động ngày thường, nhưng khi có cú sốc lớn lại làm chậm quá trình khám phá giá[17]. Cổ phiếu cơ sở khóa sàn mất bên mua, đẩy nhu cầu phòng vệ dồn nhanh sang phái sinh VN30F1M. Cuối cùng, tỷ trọng nhà đầu tư cá nhân cao kèm đòn bẩy ký quỹ dễ kích hoạt bán giải chấp tập trung vào buổi chiều.
### 1.2.2. Chu kỳ tài chính toàn cầu, vòng xoáy thanh khoản và tỷ lệ hấp thụ rủi ro
Thanh khoản trên các thị trường mới nổi chịu tác động từ cả yếu tố bên ngoài lẫn áp lực trong nước. Các nghiên cứu về chu kỳ tài chính toàn cầu[24] và nhân tố vĩ mô[7] cho thấy khi chỉ số VIX tăng cùng sức mạnh đồng đô la Mỹ (DXY và tỷ giá USD/VND), điều kiện tài chính bị thắt chặt. Dòng vốn ngoại thu hẹp, kéo theo xác suất xuất hiện các phiên giảm đuôi sâu trên thị trường cổ phiếu tăng lên[8, 21].
Ở trong nước, mô hình vòng xoáy thanh khoản[6] mô tả vòng lặp giữa thanh khoản tài trợ và thanh khoản thị trường. Giá giảm mạnh kéo theo yêu cầu bổ sung ký quỹ. Nhà đầu tư buộc phải bán tháo diện rộng, làm cạn thanh khoản khớp lệnh và đẩy tương quan giữa các ngành tăng vọt[12]. Để đo mức độ gắn kết này, chỉ số Tỷ lệ hấp thụ rủi ro (AR)[19] tính phần phương sai được giải thích bởi một vài thành phần chính đầu tiên của ma trận hiệp phương sai lợi suất các ngành. Khi AR lên cao, đa dạng hóa danh mục kém hiệu quả và cú sốc nhỏ dễ lan rộng toàn thị trường.
### 1.2.3. Các chỉ báo vi cấu trúc từ dữ liệu khớp lệnh 1 phút
Dữ liệu công khai chỉ có nến khớp lệnh gồm giá và khối lượng (OHLCV) 1 phút, không có sổ lệnh cấp hai. Vì vậy, nghiên cứu dùng bốn nhóm chỉ báo bổ trợ để theo dõi quá trình khám phá giá và độ sâu thanh khoản. Đầu tiên là độ lệch liên thị trường Basis giữa VN30F1M và VN30, đi kèm độ lệch lợi suất của quỹ ETF E1VFVN30[14]. Ngày yên ả, Basis dao động hẹp. Khi cổ phiếu cơ sở bị bán mạnh hoặc khóa sàn ±7%[17], nhu cầu phòng vệ kéo Basis chiết khấu sâu và giãn biên độ rất nhanh. Nhóm thứ hai là phân loại khối lượng BVC và chỉ số độc hại dòng lệnh VPIN[10]. BVC ước lượng lực mua bán chủ động từ nến OHLCV qua hàm phân phối chuẩn tắc, còn VPIN đo mức mất cân bằng cung cầu một chiều trên chuỗi khối lượng gần nhất. Nhóm thứ ba là biến động Garman–Klass[13], tận dụng cả bốn mức giá mở, cao, thấp, đóng cửa mỗi phút nên chính xác hơn độ lệch chuẩn giá đóng cửa. Nhóm cuối là độ kém thanh khoản Amihud[4], đo mức trượt giá trên mỗi đơn vị giá trị giao dịch. Kết hợp với tính bất đối xứng giá – khối lượng[16] và tụ cụm biến động[11], bộ chỉ báo giúp phân biệt rõ độ sâu giữa các nhóm cổ phiếu.
## 1.3. Cơ sở lý thuyết về cảnh báo sớm và kiểm soát rò rỉ dữ liệu
### 1.3.1. Phương pháp tín hiệu KLR và cơ chế cảnh báo sớm có khả năng giải thích
Phương pháp tín hiệu do Kaminsky, Lizondo và Reinhart đề xuất[15] đánh giá từng chỉ báo bằng bảng phân loại 2×2. Bảng đối chiếu tín hiệu nhị phân với sự kiện căng thẳng trong chân trời phía trước H qua bốn trường hợp: cảnh báo đúng, báo động giả, bỏ sót và bình thường đúng. Từ đó, tỷ lệ phát hiện đúng (TPR) và tỷ lệ báo động giả (FAR) được gộp thành tỷ số nhiễu trên tín hiệu (NSR = FAR / TPR). Chỉ những chỉ báo có NSR < 1 mới mang thông tin dự báo và được gán trọng số nghịch đảo 1/NSR.
So với các mô hình hộp đen phức tạp, phương pháp KLR có hai điểm mạnh rõ ràng trong quản trị rủi ro. Một là ít tham số, nên bớt nguy cơ quá khớp khi lịch sử có ít cú sốc. Hai là dễ giải thích: mỗi khi đèn chuyển vàng hay đỏ, người dùng xem ngay được chỉ báo nào vượt ngưỡng, phân biệt rõ áp lực vĩ mô từ hôm trước với lực bán tháo đang diễn ra trong phiên.
### 1.3.2. Kiểm soát rò rỉ dữ liệu chuỗi thời gian, đối chứng cơ sở và độ nhạy tần suất
Chuỗi thời gian tài chính có tự tương quan cao và phân phối thay đổi theo từng giai đoạn. Nếu chuẩn hóa trên toàn mẫu, chia tập ngẫu nhiên hay ghép giá đóng cửa ngày T vào phiên sáng cùng ngày T, mô hình sẽ mắc lỗi nhìn trước tương lai và cho kết quả đẹp giả tạo. Theo khung kiểm chứng của López de Prado[22], nghiên cứu áp dụng bốn chốt chặn bắt buộc: chuẩn hóa cuốn chiếu thuần quá khứ, chia tập nối tiếp theo thời gian, đặt vùng đệm cách ly hậu chấn sau mỗi cú sốc, và giữ độ trễ một phiên cho biến khung ngày.
Bên cạnh việc kiểm soát rò rỉ dữ liệu, mọi hệ thống cảnh báo đề xuất cần được đặt trong phép kiểm định cắt bỏ từng phần để so sánh công bằng với mô hình đối chứng cổ điển như VaR lịch sử kết hợp độ biến động trượt[20], đồng thời thực hiện kiểm định độ nhạy giữa tần suất 1 phút và 5 phút nhằm đánh giá ảnh hưởng của nhiễu vi cấu trúc[26]. Toàn bộ mười nhóm công trình lý thuyết nền tảng được hệ thống hóa tại Bảng 1.1 và tích hợp trong khung nghiên cứu tổng thể tại Hình 1.2.
Bảng 1.1. Tổng hợp nền tảng các công trình lý thuyết gốc áp dụng trong khóa luận
| Nhóm lĩnh vực | Tài liệu gốc | Vai trò ứng dụng trong khóa luận |
| --- | --- | --- |
| Hạ tầng Lakehouse & BI | [5, 18, 23] | Kiến trúc 3 tầng Raw–Staging–Mart, lược đồ hình sao 4 Dim + 4 Fact, xử lý hướng cột DuckDB và Parquet ZSTD. |
| Chất lượng dữ liệu | [9] | Chuẩn hóa 6 chiều DAMA-DMBOK thành 8 quy tắc DQ-01..DQ-08, vùng cách ly và đối soát bảo toàn dòng. |
| Vĩ mô & Chu kỳ tài chính | [7, 24] | Đo chế độ áp lực ngoại sinh từ USD/VND, DXY, VIX trễ một phiên lên xác suất đuôi giảm VN-Index. |
| Thanh khoản & Biên độ giá | [6, 17] | Lý giải vòng xoáy giải chấp ký quỹ và hiện tượng trì hoãn khám phá giá, khóa sàn ±7% trên HOSE. |
| Lan truyền liên ngành | [12, 19, 21] | Tính tỷ lệ hấp thụ rủi ro theo phân tích thành phần chính 60 phiên trên 8 chỉ số ngành ICB HOSE. |
| Liên phân khúc & Nội phiên | [14, 16, 25] | Phân tích Basis giữa VN30F1M và VN30, lệch quỹ ETF E1VFVN30 và hồ sơ thanh khoản chữ U. |
| Dòng lệnh độc hại 1m | [10] | Ước lượng khối lượng mua bán chủ động BVC và chỉ số VPIN cuốn chiếu 50 nến từ dữ liệu 1 phút. |
| Biến động & Thanh khoản 1m | [4, 8, 11, 13] | Đo biến động Garman–Klass, độ kém thanh khoản Amihud, phân phối đuôi béo và tụ cụm biến động. |
| Cảnh báo sớm & Đối chứng | [15, 20] | Xây dựng cảnh báo KLR trọng số 1/NSR ba mức, đối chứng với VaR lịch sử và biến động trượt. |
| Chống rò rỉ & Độ nhạy | [22, 26] | Áp dụng trễ một phiên, chia nối tiếp, cách ly 5 phiên hậu chấn và kiểm định độ nhạy 1m so với 5m. |
Nguồn: Tổng hợp của tác giả từ danh mục tài liệu tham khảo[4]–[26].

Hình 1.2. Khung nghiên cứu tổng thể và cơ chế lan truyền rủi ro thanh khoản bốn tầng
Nguồn: Tổng hợp khung phân tích của tác giả.
## 1.4. Tổng quan nghiên cứu liên quan, khảo sát thị trường và khoảng trống nghiên cứu
Các nghiên cứu liên quan có thể chia thành bốn nhánh như tổng hợp ở Bảng 1.2. Nhánh liên thông cơ sở, phái sinh và ETF[14, 17] cho thấy phái sinh thường phản ứng nhanh hơn khi biến động lớn. Tuy nhiên, đa số bài làm tại Việt Nam vẫn dừng ở dữ liệu ngày hoặc một nguồn duy nhất. Nhánh vĩ mô và lan truyền ngành[12, 19, 21, 24] khẳng định tác động của rủi ro toàn cầu và đồng pha ngành, nhưng ít gắn cơ chế trễ một phiên để lọc nhiễu cho tín hiệu cấp phút. Nhánh cảnh báo sớm và vi cấu trúc tần suất cao[4, 10, 15, 22, 26] đã có sẵn bộ chỉ báo chuẩn. Dù vậy, nhiều nghiên cứu chưa chia tập nối tiếp, thiếu vùng đệm hậu chấn hoặc chưa kiểm định cắt bỏ từng phần. Nhánh hạ tầng dữ liệu mở[5, 9, 18, 23] ghi nhận ưu thế của DuckDB và Parquet, nhưng còn hiếm hệ thống kết hợp đủ mã băm SHA-256, đối soát đa nguồn và đo tăng tải trên dữ liệu chứng khoán Việt Nam.
Bảng 1.2. Tổng quan bốn nhánh nghiên cứu liên quan và khoảng trống nghiên cứu
| Nhánh nghiên cứu | Tài liệu tiêu biểu | Đóng góp chính đã có | Khoảng trống nghiên cứu tại Việt Nam |
| --- | --- | --- | --- |
| 1. Liên thông Cơ sở – Phái sinh | [14, 17] | Phái sinh dẫn dắt khám phá giá; biên độ trần–sàn làm trì hoãn khám phá giá. | Thiếu phân tích đồng bộ Basis 1m và khóa sàn ±7% qua nhiều cú sốc với dữ liệu đối soát đa nguồn. |
| 2. Vĩ mô & Lan truyền ngành | [12, 19, 21, 24] | Chu kỳ tài chính toàn cầu chi phối dòng vốn; AR đo tính dễ tổn thương ngành. | Chưa ghép có kiểm soát trễ một phiên giữa Vĩ mô và AR 8 ngành ICB với tín hiệu nội phiên 1m. |
| 3. Vi cấu trúc 1m & EWS | [4, 10, 15, 22, 26] | BVC/VPIN đo dòng lệnh độc hại; KLR minh bạch; cách ly hậu chấn kiểm soát rò rỉ. | Ít nghiên cứu khóa cứng tham số ngoài mẫu, kiểm định cắt bỏ từng phần và đo độ nhạy 1m vs 5m. |
| 4. Hạ tầng Lakehouse mở | [5, 9, 18, 23] | DuckDB, Parquet và lược đồ hình sao tối ưu thời gian và RAM cho chuỗi thời gian. | Thiếu hệ thống mẫu mở hoàn chỉnh có SHA-256, vùng cách ly, Pytest và đo tăng tải nhiều mức. |
Nguồn: Tổng hợp của tác giả.
Ngoài tổng quan học thuật, đề tài khảo sát thực tế ba nhóm nền tảng phổ biến tại Việt Nam: FireAnt Pro/Cao cấp, Fialda FData và FiinTrade hoặc FiinPro-X (Bảng 1.3). Các công cụ này mạnh về bảng giá trực tuyến và báo cáo tài chính, nhưng chưa hướng tới một hạ tầng mở chi phí bằng 0 có đối soát đa nguồn, lưu Parquet hình sao và cảnh báo thanh khoản bốn tầng kiểm chứng ngoài mẫu.
Bảng 1.3. So sánh định vị giữa hệ thống nghiên cứu và các sản phẩm thương mại tại Việt Nam
| Tiêu chí | FireAnt Pro / Cao cấp | Fialda FData | FiinTrade / FiinPro-X | Hệ thống nghiên cứu |
| --- | --- | --- | --- | --- |
| Chi phí tham khảo | 3,83–5,75 triệu/năm | 1,62–3,50 triệu/năm | ~400 USD/tháng/tài khoản | 0 đồng (mã nguồn mở cục bộ) |
| Lịch sử 1m phái sinh | Giới hạn 3–12 tháng | Hạn chế theo gói | Thiên về dữ liệu ngày và báo cáo tài chính | Đóng băng 3 kỳ sốc 2024–2025 |
| Kiểm soát đa nguồn | Đơn nguồn đóng kín | Đơn nguồn đóng kín | Nguồn định chế đóng kín | Đối soát 4 nguồn công khai |
| Cảnh báo rủi ro | Ngưỡng giá kỹ thuật đơn mã | Bộ lọc kỹ thuật đơn mã | Chấm điểm cơ bản doanh nghiệp | EWS 4 tầng KLR 3 mức giải thích được |
| Kiểm soát rò rỉ | Không công bố | Không công bố | Không áp dụng EWS 1m | Trễ T-1, cách ly 5 phiên, OOS |
| Tích hợp nội bộ | Hạn chế qua giao diện web | Xuất tệp hạn chế | API định chế chi phí cao | 8 bảng Parquet, DuckDB & Power BI |
Nguồn: Khảo sát công khai tính năng và biểu phí sản phẩm giai đoạn 2025–2026 của tác giả.
## 1.5. Ngăn xếp công nghệ và công cụ triển khai
Để không tốn phí bản quyền mà vẫn dễ kiểm toán, hệ thống dùng các công cụ mã nguồn mở ở lớp xử lý lõi. Python 3.13 cùng Pandas, NumPy, SciPy và Scikit-learn đảm nhận thu thập API, làm sạch lược đồ, tính AR, BVC/VPIN, kiểm định phi tham số và đánh giá cảnh báo sớm. Dữ liệu lưu bằng Apache Parquet nén ZSTD qua PyArrow cho tầng Staging, vùng cách ly và 8 bảng hình sao. Cách này giữ đúng kiểu dữ liệu thời gian và giảm trên 82% dung lượng ổ cứng.
DuckDB[23] vừa giữ sổ kiểm toán etl_manifest.duckdb (chứa mã băm SHA-256 và nhật ký đối soát), vừa truy vấn trực tiếp trên tệp Parquet mà không cần máy chủ riêng. Tham số hệ thống đặt gọn trong tệp YAML. Pytest chạy tự động 18 ca kiểm thử, còn psutil và tracemalloc đo bộ nhớ khi đánh giá hiệu năng. Phần hiển thị giao cho Power BI Desktop với Power Query M và hơn 40 công thức DAX trên bốn trang báo cáo (chi tiết tại Bảng 1.4).
Bảng 1.4. Tổng hợp ngăn xếp công nghệ, phiên bản và vai trò trong hệ thống
| Lớp kiến trúc | Công cụ / Thư viện | Vai trò chính trong khóa luận | Chi phí bản quyền |
| --- | --- | --- | --- |
| Điều phối & ETL | Python 3.13, PyYAML, Requests | Thu thập API 4 nguồn, chuẩn hóa lược đồ, điều phối CLI main.py | 0 đồng (Mã nguồn mở) |
| Lưu trữ hướng cột | Apache Parquet ZSTD, PyArrow | Lưu trữ tầng Staging, vùng cách ly và 8 bảng lược đồ hình sao | 0 đồng (Mã nguồn mở) |
| Truy vấn & Manifest | DuckDB[23] | Quản trị etl_manifest.duckdb (SHA-256) và truy vấn phân tích cột | 0 đồng (Mã nguồn mở) |
| Phân tích & EWS | Pandas, NumPy, SciPy, Scikit-learn | Tính AR PCA, BVC/VPIN, GK, Amihud, mô hình KLR và kiểm định | 0 đồng (Mã nguồn mở) |
| Kiểm thử & Đo đạc | Pytest, psutil, tracemalloc | 18 ca kiểm thử tự động, tiêm lỗi có nhãn và đo tăng tải 1x → 10x | 0 đồng (Mã nguồn mở) |
| Trực quan hóa BI | Power BI Desktop, Power Query M, DAX | Kết nối trực tiếp Parquet lược đồ hình sao và dựng 4 trang báo cáo | 0 đồng (Bản Desktop) |
Nguồn: Hồ sơ môi trường thực nghiệm của tác giả (requirements.txt).

# TIỂU KẾT CHƯƠNG 1
Chương 1 đã dựng khung lý luận liên ngành cho toàn bộ khóa luận. Về kỹ thuật dữ liệu, chương làm rõ lợi thế của kiến trúc Medallion, lược đồ hình sao, Parquet nén ZSTD và DuckDB với chuỗi thời gian tài chính. Sáu chiều chất lượng DAMA-DMBOK cùng các nguyên tắc lũy đẳng, tách lỗi, ghi nguyên tử và đối soát chéo là điều kiện cần để hệ thống kiểm toán và chạy lại được.
Về tài chính định lượng, Chương 1 tổng hợp cơ chế lan truyền rủi ro thanh khoản trên thị trường chứng khoán Việt Nam qua chu kỳ tài chính toàn cầu, giải chấp ký quỹ, co cụm tương quan ngành đo bằng tỷ lệ hấp thụ rủi ro và biên độ ±7% của HOSE. Do thiếu sổ lệnh cấp hai công khai, đề tài chọn bốn nhóm chỉ báo từ nến 1 phút: Basis và lệch ETF, BVC/VPIN, Garman–Klass và Amihud. Các chỉ báo này kết nối trực tiếp với mô hình tín hiệu KLR dễ giải thích và bốn chốt kiểm soát rò rỉ dữ liệu.
Từ bốn nhánh nghiên cứu và khảo sát sản phẩm thương mại, Chương 1 chỉ ra hai khoảng trống rõ rệt. Một là thiếu hạ tầng dữ liệu mở chi phí thấp có đối soát đa nguồn. Hai là thiếu kiểm chứng cảnh báo sớm cấp phút tuân thủ chặt kỷ luật chống rò rỉ qua nhiều kiểu cú sốc. Ngăn xếp công nghệ ở Mục 1.5 sẽ được triển khai cụ thể trong thiết kế Chương 2.
# CHƯƠNG 2: DỮ LIỆU VÀ PHƯƠNG PHÁP
## 2.1. Nguồn dữ liệu bốn tầng, quy trình thu thập và thiết kế chọn mẫu
### 2.1.1. Quy trình thu thập dữ liệu từ bốn nguồn công khai và đóng băng dữ liệu thô
Trước khi lập trình đường ống, nghiên cứu khảo sát các giao diện dữ liệu công khai tại Cổng kiểm soát 1. Ba tiêu chí đánh giá gồm độ ổn định kết nối, độ sâu lịch sử nến 1 phút giai đoạn 2024–2025 và quyền truy cập hợp pháp không mất phí. Ba nguồn bị loại gồm TCBS (hay giới hạn truy cập), FRED (cập nhật tỷ giá Việt Nam trễ và đòi khóa API) và VNDirect FInfo v4 (hạn chế cửa sổ lịch sử nến phút). Bốn nguồn được chọn và khai báo trong pipeline_config.yaml (Bảng 2.1): Yahoo Finance Chart API cho Tầng 1, DNSE Entrade Chart API làm nguồn chính Tầng 2 (VNDirect DChart API đối soát và dự phòng), Vietcap VCI Trading API cho Tầng 3 và nguồn chính Tầng 4. Ngoài ra, VN30F1M và VN30 khung 1 phút cũng được tải thêm từ DNSE để đối soát chéo.
Mô-đun download_task.py gọi qua api_clients.py để chia truy vấn thành từng cụm ba tháng, chuẩn hóa tiêu đề HTTP và chèn khoảng nghỉ giữa các lần gọi. Khi gặp lỗi mạng hoặc quá tải, chương trình tự thử lại tối đa ba lần theo lũy thừa. Dữ liệu JSON gốc ghi thẳng vào data/raw/, không sửa đổi, được băm SHA-256 và lưu đường dẫn kèm giờ tải vào etl_manifest trong etl_manifest.duckdb. Tổng cộng có 61 tệp nguồn đóng băng (60 tệp chuỗi thời gian bốn tầng và 1 tệp phân ngành ICB), đủ để chạy lại toàn bộ khóa luận ngoại tuyến.
Bảng 2.1. Đặc tả nguồn dữ liệu bốn tầng và cấu hình thu thập
| Tầng dữ liệu | Nguồn chính & Đối soát | Tần suất & Thời gian | Danh mục mã thu thập | Vai trò phân tích |
| --- | --- | --- | --- | --- |
| Tầng 1: Vĩ mô | Yahoo Finance Chart API | 1D (2023–2025) | USD/VND (VND=X), DXY (DX-Y.NYB), CBOE VIX (^VIX) | Biến áp lực ngoại sinh trễ T-1 |
| Tầng 2: Thị trường | DNSE (đối soát & bổ khuyết VNDirect) | 1D (2023–2025) | VNINDEX, VN30, HNX, HNX30, UPCOM, VN30F1M, E1VFVN30 | Phân tích đuôi béo, tụ cụm & Basis 1D |
| Tầng 3: 8 Ngành ICB | VCI API | 1D (2023–2025) | VNFIN, VNREAL, VNMAT, VNIND, VNCONS, VNIT, VNENE, VNHEAL | Tính tỷ lệ hấp thụ rủi ro PCA 60 phiên |
| Tầng 4: Vi cấu trúc 1m | VCI (đối soát DNSE: VN30F1M, VN30) | 1m trên 3 kỳ sự kiện (186 phiên) | VN30F1M, VN30, E1VFVN30 và 8 cổ phiếu đại diện HOSE | Tính chỉ báo 1m & chạy EWS |
Nguồn: Cấu hình pipeline_config.yaml của khóa luận.
### 2.1.2. Tiêu chí lựa chọn 4 nhóm cổ phiếu đại diện và ba sự kiện cú sốc lịch sử
Ở Tầng 4 khung 1 phút, ngoài ba công cụ VN30, VN30F1M và E1VFVN30, đề tài chọn thêm tám cổ phiếu HOSE chia làm bốn nhóm thanh khoản. Nhóm 1 (VCB, FPT) là cổ phiếu trụ vốn hóa lớn, thanh khoản sâu và kéo chỉ số mạnh. Nhóm 2 (SSI, HPG) nhạy với đòn bẩy ký quỹ và chu kỳ, dễ lộ lực bán giải chấp sớm. Nhóm 3 (VHM, NVL) thuộc bất động sản biến động mạnh, thường chạm sàn ±7% khi căng thẳng tín dụng. Nhóm 4 (GMD, VHC) thuộc công nghiệp và xuất khẩu, thanh khoản mỏng hơn và nhạy trực tiếp với tỷ giá USD/VND lẫn thuế quan. Danh mục 11 mã Tầng 4 nằm ở Bảng 2.2.
Bảng 2.2. Danh mục 11 mã dữ liệu Tầng 4 khung 1 phút phân theo phân khúc và nhóm thanh khoản
| Mã chứng khoán | Phân khúc / Sàn | Nhóm phân tầng | Đơn vị giá nguồn | Vai trò trong mô hình phân tích |
| --- | --- | --- | --- | --- |
| VN30F1M | Phái sinh (HNX) | Liên phân khúc | Điểm (×100.000 đồng) | Tính Basis, dòng lệnh phái sinh và đối soát VCI–DNSE |
| VN30 | Chỉ số (HOSE) | Liên phân khúc | Điểm chỉ số | Trục thời gian chuẩn EWS và tham chiếu Basis/ETF |
| E1VFVN30 | Quỹ ETF (HOSE) | Liên phân khúc | VND (VCI) | Đo độ lệch giá quỹ ETF so với rổ chỉ số VN30 |
| VCB, FPT | Cổ phiếu (HOSE) | Nhóm 1: Trụ dẫn dắt | VND (VCI) | Đại diện vốn hóa lớn, thanh khoản sâu, ảnh hưởng chỉ số |
| SSI, HPG | Cổ phiếu (HOSE) | Nhóm 2: Nhạy ký quỹ | VND (VCI) | Đại diện cổ phiếu chu kỳ, tỷ trọng ký quỹ cao, nhạy giải chấp |
| VHM, NVL | Cổ phiếu (HOSE) | Nhóm 3: BĐS biến động | VND (VCI) | Đại diện nhóm dễ chạm biên độ sàn ±7% khi căng thẳng tín dụng |
| GMD, VHC | Cổ phiếu (HOSE) | Nhóm 4: Xuất khẩu/CN | VND (VCI) | Đại diện thanh khoản mỏng hơn, nhạy tỷ giá và thuế quan |
Nguồn: Thiết kế chọn mẫu phân tầng trong pipeline_config.yaml.
Ba cú sốc ở Bảng 2.3 được chọn theo ba tiêu chí rõ ràng. Cả ba đều nằm trong bốn phiên giảm mạnh nhất của VN-Index giai đoạn 2023–2025. Dữ liệu nến 1 phút phủ đủ cửa sổ ba tháng quanh ngày sốc, tổng cộng 186 phiên giao dịch. Ba kỳ cũng đại diện cho ba nguyên nhân khác nhau: tỷ giá, thuế quan qua đêm và giải chấp ký quỹ trong nước. Theo thứ tự thời gian, Sự kiện 1 dùng để hiệu chuẩn, Sự kiện 2 kiểm định ngoài mẫu đợt hai và Sự kiện 3 kiểm định mù độc lập.
Bảng 2.3. Thiết kế ba sự kiện cú sốc lịch sử và phân vai kiểm định ngoài mẫu
| Mã sự kiện | Ngày sốc | Cửa sổ dữ liệu 1m | Bản chất cú sốc & Mức giảm VN-Index | Vai trò trong quy trình kiểm định[22] |
| --- | --- | --- | --- | --- |
| E1_2024_04 | 15/04/2024 | 01/03–31/05/2024 (62 phiên) | Áp lực tỷ giá USD/VND & DXY (VN-Index -4,70%) | Hiệu chuẩn ngưỡng, trọng số 1/NSR & duy trì |
| E2_2025_04 | 03/04/2025 | 01/03–31/05/2025 (61 phiên) | Thuế quan đối ứng Hoa Kỳ công bố qua đêm (-6,68%) | Kiểm định ngoài mẫu đợt 2 (tham số khóa cứng) |
| E3_2025_10 | 20/10/2025 | 01/09–30/11/2025 (63 phiên) | Giải chấp ký quỹ nội tại, >100 mã sàn (-5,47%) | Kiểm định mù độc lập (tham số khóa cứng) |
Nguồn: Thiết kế nghiên cứu của tác giả dựa trên dữ liệu thực tế giai đoạn 2023–2025.
## 2.2. Kiến trúc hệ thống, chuẩn hóa trường dữ liệu và quản trị chất lượng
### 2.2.1. Kiến trúc đường ống ba tầng và lược đồ hình sao tám bảng Parquet
Đường ống chia thành các tác vụ tách biệt, gọi thống nhất qua lệnh main.py theo luồng download → ingest → reconcile → mart → analyze → bench qua lớp điều phối pipeline.py. Ba tầng lưu trữ gồm dữ liệu thô, dữ liệu chuẩn hóa kèm vùng cách ly và tầng phân tích hình sao (Hình 2.1). Trong data/mart/, toàn bộ 4 bảng chiều và 4 bảng sự kiện đều lưu bằng Parquet nén ZSTD (Hình 2.2 và Bảng 2.4). Cấu trúc này giúp DuckDB và Power BI nối bảng một–nhiều theo một chiều mà không bị nhân đôi dòng.

Hình 2.1. Kiến trúc tổng thể hệ thống tích hợp dữ liệu đa phân khúc và cảnh báo sớm
Nguồn: Thiết kế kiến trúc hệ thống của tác giả.

Hình 2.2. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện Parquet
Nguồn: Thiết kế mô hình dữ liệu chuẩn hóa của tác giả (03_Mo_Hinh_Du_Lieu_va_Data_Dictionary.md).
Bảng 2.4. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện trong data/mart/
| Tên bảng Parquet | Vai trò | Hạt dữ liệu | Khóa chính / Ngoại | Nội dung chính |
| --- | --- | --- | --- | --- |
| dim_date | Bảng Chiều | 1 ngày lịch (2023–2025) | PK: trade_date | Năm, quý, tháng, thứ, cờ ngày giao dịch |
| dim_symbol | Bảng Chiều | 1 mã chuẩn hóa (18 mã) | PK: symbol; FK: sector_index | Sàn, phân khúc, nhóm CP, đơn vị giá |
| dim_sector_icb | Bảng Chiều | 1 chỉ số ngành (8 ngành) | PK: sector_index | Tên ngành tiếng Việt/Anh, nhóm rủi ro |
| dim_event_phase | Bảng Chiều | 1 sự kiện (3 kỳ sốc) | PK: event_id | Ngày sốc, phạm vi ngày, mốc cách ly |
| mart_macro_market_1d | Sự kiện (1D) | 1 ngày × 1 mã Tầng 1–2 | PK: (trade_date, symbol) | Giá đóng cửa, lợi suất log, vol 20D, z-score 60D |
| mart_sector_1d | Sự kiện (1D) | 1 ngày × 1 ngành ICB | PK: (trade_date, sector_index) | tỷ lệ hấp thụ rủi ro 60D, ΔAR, số ngành giảm >2% |
| mart_microstructure_1m | Sự kiện (1m) | 1 phút × 1 mã Tầng 4 | PK: (bucket_1m, symbol) | OHLCV, Basis, lệch ETF, BVC/VPIN, GK, Amihud |
| mart_ews_1m | Sự kiện (1m) | 1 phút thị trường | PK: bucket_1m | Điểm cơ sở/M1/M2, mức đèn, lý do, ngày T-1 |
Nguồn: Từ điển dữ liệu chuẩn hóa của khóa luận.
### 2.2.2. Chi tiết chuẩn hóa từng trường dữ liệu, vòng đời trạng thái và đối soát đa nguồn
Để gom sạch dữ liệu từ bốn API khác nhau, thư mục src/transformers/ chuẩn hóa rõ bốn nhóm trường. Thứ nhất, định danh nguồn và tài sản (source, symbol, segment) chuyển hết sang chữ in hoa và gắn đúng phân khúc vĩ mô, chỉ số, phái sinh, ETF, cổ phiếu cùng nhóm thanh khoản trong dim_symbol. Thứ hai, dấu thời gian Unix quy đổi về múi giờ Asia/Ho_Chi_Minh, làm tròn phút thành khóa bucket_1m và tách trade_date. Mỗi dòng được gán nhãn session_slot: ATO (09:00–09:14), phiên sáng (09:15–11:30), phiên chiều (13:00–14:29) và ATC (14:30–14:45). Nến nằm ngoài khung này bị quy tắc kiểm soát chất lượng dữ liệu (DQ) mã DQ-05 đưa vào vùng cách ly.
Về đơn vị giá OHLC, VCI trả giá cổ phiếu và ETF theo đồng Việt Nam (ví dụ 46.700), còn DNSE và VNDirect trả theo nghìn đồng (46,7). Chỉ số thị trường, tám chỉ số ngành và hợp đồng VN30F1M đều dùng đơn vị điểm. Quy tắc DQ-06 nhân 1.000 cho cổ phiếu và ETF từ DNSE hoặc VNDirect, giữ nguyên đơn vị điểm với chỉ số, phái sinh và VCI. Với khối lượng, giá trị khớp lệnh được ép không âm. Giá trị giao dịch cổ phiếu và ETF bằng giá đóng cửa nhân khối lượng, riêng VN30F1M nhân thêm hệ số 100.000 đồng mỗi điểm chỉ số. Mỗi dòng đều gắn ingest_batch_id truy ngược về etl_manifest.
Mô-đun FileRegistry trên DuckDB quản lý vòng đời từng tệp nguồn bằng mã băm SHA-256, qua các trạng thái đã tải, đang xử lý và thành công hoặc lỗi. Khi chạy gia tăng, tệp nào không đổi mã băm sẽ được bỏ qua tự động, nên độ lệch dòng luôn bằng 0. Lúc ghi Parquet, dữ liệu ghi ra tệp tạm cùng thư mục rồi đổi tên bằng os.replace() để tránh hỏng tệp nếu gián đoạn. Khi cần khôi phục theo ngày, hệ thống chọn lô nạp hợp lệ gần nhất không muộn hơn ngày yêu cầu. Ở khung ngày, DNSE là nguồn chính còn VNDirect tự động lấp phiên thiếu, ví dụ phiên VN30 ngày 03/04/2025. Các trường chính của hai bảng 1 phút nằm ở Bảng 2.5.
Bảng 2.5. Từ điển tóm tắt các trường dữ liệu cốt lõi của mart_microstructure_1m và mart_ews_1m
| Bảng Mart | Tên trường | Kiểu dữ liệu | Ý nghĩa & Quy tắc kiểm soát |
| --- | --- | --- | --- |
| mart_microstructure_1m | bucket_1m, symbol | TIMESTAMP, VARCHAR | Khóa chính duy nhất không trùng lặp; múi giờ UTC+7 |
| mart_microstructure_1m | log_return_1m | DOUBLE | Lợi suất log nội phiên tách theo từng ngày, không nối qua đêm |
| mart_microstructure_1m | basis_pts, basis_bps | DOUBLE | Chênh lệch VN30F1M − VN30 theo điểm và điểm cơ bản |
| mart_microstructure_1m | bvc_ofi, vpin_rolling | DOUBLE | Mất cân bằng mua–bán [-1, +1] và VPIN cuốn chiếu 50 nến [0, 1] |
| mart_microstructure_1m | gk_volatility_bps, amihud_illiq | DOUBLE | Biến động Garman–Klass và độ kém thanh khoản Amihud |
| mart_microstructure_1m | is_zero_range_bar | BOOLEAN | Cờ khóa biên độ \|High − Low\| ≤ 10⁻⁹, phản ánh khóa sàn ±7% |
| mart_ews_1m | macro_lag_date, sector_lag_date | DATE | Ngày nguồn Vĩ mô và Ngành ghép vào; bắt buộc < trade_date |
| mart_ews_1m | score_baseline, score_m1_micro, score_m2_4layer | DOUBLE | Điểm rủi ro liên tục [0, 1] của 3 mô hình sau lọc duy trì k = 3 |
| mart_ews_1m | alert_level, trigger_reason | VARCHAR | Nhãn 3 mức GREEN / YELLOW / RED kèm danh sách chỉ báo vượt ngưỡng |
| mart_ews_1m | is_embargo_window | BOOLEAN | Đánh dấu đúng 5 phiên hậu chấn liền sau ngày sốc mỗi sự kiện |
Nguồn: Lược đồ thực tế của mart_microstructure_1m.parquet và mart_ews_1m.parquet.
### 2.2.3. Quy tắc kiểm soát chất lượng, bộ kiểm thử tự động và thiết kế đo hiệu năng kỹ thuật dữ liệu (DE)
Tám quy tắc chất lượng tự động từ DQ-01 đến DQ-08 (Bảng 2.6) được cài đặt tập trung trong mô-đun src/validators/dq_rules.py theo sáu chiều của khung DAMA-DMBOK[9]. Thay vì lọc bỏ âm thầm các bản ghi lỗi, đường ống áp dụng nguyên tắc phân luồng tường minh: mỗi bản ghi vi phạm nhóm quy tắc từ DQ-01 đến DQ-05 đều được gắn nhãn mã lỗi cụ thể cùng mã lô nạp và tách sang thư mục data/quarantine/ dưới dạng tệp Parquet. Cuối mỗi lô nạp, cơ chế kiểm tra bảo toàn số dòng tự động đối chiếu tổng dòng thô với tổng dòng sạch cộng dòng cách ly và dòng khử trùng với sai lệch cho phép bằng 0. Đối với quy tắc đối soát chéo đa nguồn DQ-07, tác vụ reconcile_task.py ghép nội bộ theo khóa thời gian trên 9 cặp chuỗi độc lập giữa VCI và DNSE ở khung 1 phút cũng như giữa DNSE và VNDirect ở khung ngày, ghi nhận số mốc khớp, tỷ lệ khớp giá đóng cửa trong dung sai 0,5% và tỷ lệ khớp khối lượng vào bảng reconciliation_log trong DuckDB.
Bộ kiểm thử tự động gồm 18 ca bằng Pytest, chia làm bốn lớp. Lớp một tiêm đồng thời 6 bản ghi lỗi nhân tạo thuộc đủ năm quy tắc DQ-01 đến DQ-05 (Bảng 2.7), kiểm tra bộ lọc bắt đúng cả 6 bản ghi vào vùng cách ly. Lớp hai kiểm tra tính lũy đẳng khi chạy lặp chế độ gia tăng và khả năng khôi phục theo ngày. Lớp ba rà toàn vẹn lược đồ hình sao để phép nối không nhân dòng, kèm kiểm thử hồi quy chống rò rỉ dữ liệu: sửa dữ liệu Sự kiện 2 và Sự kiện 3 nhưng trọng số học từ Sự kiện 1 vẫn bất biến. Lớp bốn đối chiếu kết quả giữa DuckDB và Pandas trên các bài đo hiệu năng.
Bảng 2.6. Bộ 8 quy tắc kiểm soát chất lượng dữ liệu tự động từ DQ-01 đến DQ-08
| Mã quy tắc | Chiều DAMA-DMBOK | Điều kiện hợp lệ | Xử lý khi vi phạm |
| --- | --- | --- | --- |
| DQ-01 | Tính đầy đủ | Các cột khóa và OHLCV không mang giá trị rỗng | Cách ly sang vùng lỗi (DQ01_NULL_REQUIRED) |
| DQ-02 | Tính hợp lệ | Giá mở, cao, thấp, đóng > 0 và khối lượng ≥ 0 | Cách ly sang vùng lỗi (DQ02_INVALID_PRICE_VOL) |
| DQ-03 | Tính nhất quán | Giá thấp ≤ min(mở, đóng) và giá cao ≥ max(mở, đóng) | Cách ly sang vùng lỗi (DQ03_OHLC_INCONSISTENT) |
| DQ-04 | Tính duy nhất | Khóa tự nhiên (nguồn, mã, thời gian) duy nhất | Khử trùng có ghi nhật ký (DQ04_DUPLICATE_KEY) |
| DQ-05 | Miền thời gian | Nến 1m thuộc T2–T6, 09:00–11:30 hoặc 13:00–14:45 | Cách ly sang vùng lỗi (DQ05_OUT_OF_SESSION) |
| DQ-06 | Độ chính xác đơn vị | Đơn vị giá cổ phiếu và ETF chuẩn VND đồng nhất | Chuẩn hóa tự động tại tầng chuyển đổi |
| DQ-07 | Đối soát đa nguồn | Đối soát VCI–DNSE (1m) và DNSE–VNDirect (1D) | Ghi tỷ lệ khớp vào reconciliation_log |
| DQ-08 | Chống rò rỉ dữ liệu | macro_lag_date < trade_date và sector_lag_date < trade_date | Dừng đường ống và kiểm thử bắt buộc |
Nguồn: Thiết kế kiểm soát chất lượng của khóa luận theo[9].
Bảng 2.7. Ma trận 6 bản ghi tiêm lỗi có nhãn kiểm chứng bộ quy tắc DQ-01 đến DQ-05
| Mẫu lỗi | Dữ liệu giả lập đưa vào kiểm thử | Mã lỗi kỳ vọng | Hành vi kiểm chứng tự động |
| --- | --- | --- | --- |
| FI-01 | Thiếu giá đóng cửa (close_price rỗng) | DQ01_NULL_REQUIRED | Tách sang vùng cách ly; không lọt vào Staging |
| FI-02 | Giá mở cửa âm (open_price = -10,0) | DQ02_INVALID_PRICE_VOL | Tách sang vùng cách ly; lệch bảo toàn = 0 |
| FI-03 | Khối lượng âm (volume = -500) | DQ02_INVALID_PRICE_VOL | Tách sang vùng cách ly; ghi đúng mã lỗi |
| FI-04 | Giá thấp nhất lớn hơn giá mở cửa (low > open) | DQ03_OHLC_INCONSISTENT | Tách sang vùng cách ly; giữ dòng hợp lệ |
| FI-05 | Hai bản ghi trùng khóa (source, symbol, bucket_1m) | DQ04_DUPLICATE_KEY | Giữ 1 bản ghi duy nhất; tách bản ghi trùng |
| FI-06 | Nến 1m phát sinh lúc 12:15 giờ nghỉ trưa HOSE | DQ05_OUT_OF_SESSION | Gán cờ ngoài phiên và tách sang vùng cách ly |
Nguồn: Kịch bản kiểm thử test_fault_injection_dq_rules trong test_ews_and_bench.py.
Mô-đun benchmark_de.py đo hiệu năng trên cùng máy trạm Windows 11, RAM 17,1 GB, Python 3.13.7, DuckDB, PyArrow và Pandas. Ở tải thực tế 1x (434.755 dòng), DuckDB đọc Parquet ZSTD và Pandas đọc CSV cùng chạy lặp ba lần lấy trung vị trên bốn kịch bản. S1 lọc nến khớp liên tục. S2 nhóm tổng hợp theo ba khóa, bốn chỉ tiêu. S3 nối lược đồ hình sao bốn bảng. S4 tính cửa sổ trượt 15 phút và lọc Basis ≥ 30 điểm cơ bản. Ở phép thử tăng tải, dữ liệu nhân qua bốn mốc 1x, 2x, 5x và 10x (tới 4.347.550 dòng) bằng mười phân mảnh S01–S10, mô phỏng 110 mã rổ VN100. Do DuckDB chạy lõi C++ ngoài bộ nhớ Python, bài đo ghi cả tracemalloc lẫn RAM vật lý hệ điều hành OS RSS (lấy mẫu mỗi 5 mili-giây bằng psutil). Kết quả hai động cơ phải khớp với sai số dưới 10⁻⁶.
## 2.3. Phương pháp tính toán chỉ báo bốn tầng và kiểm định thống kê
### 2.3.1. Hệ thống công thức chỉ báo bốn tầng và xử lý các trường hợp biên
Mọi chỉ báo cuốn chiếu trong hệ thống đều tuân thủ nghiêm ngặt điều kiện nhân quả, tức chỉ sử dụng các quan sát đã xuất hiện trong quá khứ. Đối với Tầng 1 khung ngày, các ngày nghỉ lễ lệch nhau giữa thị trường Hoa Kỳ và Việt Nam được căn chỉnh theo lịch giao dịch HOSE bằng phép điền tiến từ phiên quá khứ gần nhất để không kéo thông tin tương lai về trước. Mỗi chuỗi vĩ mô gồm USD/VND, DXY và VIX được chuẩn hóa trên cửa sổ cuốn chiếu 60 phiên dịch trễ một phiên theo Phương trình (2.1):
|  | (2.1) |
| --- | --- |
Trong đó, Xt là giá trị đóng cửa của chuỗi vĩ mô tại phiên t; μt−60:t−1 và σt−60:t−1 lần lượt là giá trị trung bình và độ lệch chuẩn mẫu tính trên 60 phiên liền trước t. Cờ trạng thái áp lực vĩ mô bật khi VIX ≥ 20 hoặc điểm chuẩn hóa zt ≥ 1,5.
Đối với Tầng 3 gồm 8 chỉ số ngành ICB sàn HOSE, chỉ số Tỷ lệ hấp thụ rủi ro AR[19] và độ dịch chuyển chuẩn hóa ΔAR được xác định từ phân rã giá trị riêng của ma trận hiệp phương sai lợi suất 8 ngành trên cửa sổ cuốn chiếu 60 phiên theo Phương trình (2.2), đi kèm biến đếm số ngành giảm sâu quá -2% trong phiên:
|  | (2.2) |
| --- | --- |
Trong đó, λ₁ và λ₂ là hai giá trị riêng lớn nhất và λj là giá trị riêng thứ j của ma trận hiệp phương sai lợi suất 8 ngành trên 60 phiên gần nhất; MA₁₅(ARt), MA₆₀(ARt) và STD₆₀(ARt) lần lượt là trung bình trượt 15 phiên, trung bình trượt 60 phiên và độ lệch chuẩn 60 phiên của chuỗi ARt.
Ở Tầng 4 khung 1 phút, lợi suất log nội phiên rt = ln(Ct / Ct−1) được tính tách biệt trong từng bộ ba mã chứng khoán, kỳ sự kiện và ngày giao dịch để tuyệt đối không nối giá qua đêm hay xuyên giữa các sự kiện. Các phút không phát sinh khớp lệnh ở quỹ ETF hoặc cổ phiếu thanh khoản mỏng hơn không bị nội suy khối lượng. Lưu lượng mua chủ động BVC và xác suất dòng lệnh độc hại cuốn chiếu VPIN trên cửa sổ 50 nến[10] được tính theo Phương trình (2.3):
|  | (2.3) |
| --- | --- |
Trong đó, Vt là tổng khối lượng khớp lệnh tại phút t; Φ(·) là hàm phân phối tích lũy chuẩn tắc; σt−60:t−1 là độ lệch chuẩn lợi suất 60 phút quá khứ dịch trễ một phút với tỷ số rt / σt−60:t−1 được cắt chặn trong khoảng [-5, +5] để tránh ngoại lai; còn khối lượng bán chủ động được xác định bằng VtS = Vt − VtB.
Biến động nội phiên Garman–Klass[13] quy đổi sang đơn vị điểm cơ bản được xác định từ bốn mức giá OHLC của mỗi nến 1 phút theo Phương trình (2.4), đồng thời kết hợp cờ khóa biên độ is_zero_range_bar ghi nhận các nến có |Ht − Lt| ≤ 10⁻⁹ nhằm nhận diện hiện tượng cổ phiếu khóa sàn cứng ±7% trên sàn HOSE:
|  | (2.4) |
| --- | --- |
Trong đó, Ot, Ht, Lt và Ct lần lượt là giá mở cửa, cao nhất, thấp nhất và đóng cửa tại phút t; hàm chặn dưới tại 0 bảo đảm biểu thức dưới dấu căn không bao giờ âm do sai số làm tròn số học.
Độ kém thanh khoản Amihud[4] — chỉ tính khi giá trị giao dịch trong phút lớn hơn 10 triệu đồng nhằm tránh nhiễu chia cho mẫu số quá nhỏ — cùng chỉ báo chênh lệch liên thị trường Basis theo điểm cơ bản[14] được xác định theo Phương trình (2.5). Do kết quả đối soát đa nguồn cho thấy cột khối lượng chỉ số VN30 sai khác quy ước giao dịch thỏa thuận giữa VCI và DNSE, tỷ trọng thanh khoản phái sinh trên cơ sở được tính bằng giá trị danh nghĩa VN30F1M chia cho tổng giá trị khớp lệnh của 8 cổ phiếu đại diện tại cùng phút giao dịch:
|  | (2.5) |
| --- | --- |
Trong đó, GTGDt là giá trị giao dịch tại phút t tính bằng tỷ đồng; PVN30F1M,t và PVN30,t lần lượt là giá đóng cửa phút t của hợp đồng tương lai VN30F1M và chỉ số VN30. Toàn bộ hệ thống chỉ báo bốn tầng và phương pháp xử lý biên được tóm tắt tại Bảng 2.8.
Bảng 2.8. Tổng hợp hệ thống chỉ báo bốn tầng và phương pháp xử lý biên
| Tầng dữ liệu | Nhóm chỉ báo | Đặc tả tính toán & Xử lý biên | Cơ sở lý thuyết |
| --- | --- | --- | --- |
| Tầng 1 (1D) | Vĩ mô (USD/VND, DXY, VIX) | Z-score 60 phiên dịch trễ một phiên; điền khuyết ngày lễ theo chiều quá khứ | [7, 24] |
| Tầng 3 (1D) | tỷ lệ hấp thụ rủi ro 8 ngành | PCA cửa sổ 60 phiên với 2 thành phần chính; đếm số ngành giảm ≤ -2% | [19] |
| Tầng 4 (1m) | Basis & Lệch quỹ ETF | Khớp nội bộ trên giao mốc phút giữa VN30F1M, VN30 và E1VFVN30 | [14, 17] |
| Tầng 4 (1m) | BVC OFI & VPIN 50 nến | Độ lệch chuẩn quá khứ 60 nến dịch trễ 1 phút; cắt chặn z trong [-5, 5] | [10] |
| Tầng 4 (1m) | Garman–Klass & Khóa sàn | Chặn dưới phương sai ≥ 0; cờ H = L kết hợp điều kiện thị trường giảm < -0,3% | [13, 17] |
| Tầng 4 (1m) | Amihud & Tỷ trọng PS/Cơ sở | Chỉ tính Amihud khi giá trị giao dịch > 0,01 tỷ đồng; mẫu số tỷ lệ phái sinh/cơ sở là tổng giá trị giao dịch 8 cổ phiếu | [4] |
Nguồn: Cài đặt thực tế trong build_macro_sector.py và build_microstructure.py.
### 2.3.2. Phương pháp kiểm định thống kê phi tham số
Vì chuỗi lợi suất tài chính có độ lệch âm và đuôi béo mạnh[8] không thỏa mãn giả định phân phối chuẩn qua kiểm định Jarque–Bera, nghiên cứu sử dụng thống nhất các kiểm định phi tham số kém nhạy với ngoại lai cực đoan. Cụ thể, kiểm định Ljung–Box Q(10) trên chuỗi lợi suất và trị tuyệt đối lợi suất dùng để kiểm chứng đặc trưng tụ cụm biến động[11]. Kiểm định Mann–Whitney U một phía được áp dụng để so sánh độ lớn biến động VN-Index ngày T giữa chế độ áp lực vĩ mô ngày T-1 và bình ổn, so sánh khối lượng VN30F1M trong các phiên giảm sâu ≤ -2% với phiên thường[16], và kiểm định sự vượt trội của phân phối điểm cảnh báo sớm tại các phút căng thẳng so với phút bình thường trên tập ngoài mẫu. Kiểm định Kruskal–Wallis H dùng để kiểm chứng khác biệt độ kém thanh khoản Amihud giữa bốn nhóm cổ phiếu và sự phân hóa có thứ tự của Basis, VPIN, Garman–Klass cùng lợi suất VN30 qua ba mức cảnh báo với ngưỡng ý nghĩa thống kê chặt α = 1%.
## 2.4. Phương pháp xây dựng và kiểm chứng hệ thống cảnh báo sớm
### 2.4.1. Định nghĩa sự kiện mục tiêu, lưới hiệu chuẩn KLR và phân mức ba trạng thái
Mô hình cảnh báo sớm chạy trên trục thời gian 1 phút chuẩn của VN30 gồm 42.383 phút qua ba sự kiện, dùng 14 chỉ báo đầu vào. Nhóm vi cấu trúc 1 phút có 9 chỉ báo: biên độ Basis, Basis chiết khấu âm, lệch ETF, VPIN thị trường, áp lực bán BVC, biến động Garman–Klass, tỷ lệ khóa sàn HOSE khi thị trường giảm, Amihud trung vị 8 mã và tỷ trọng phái sinh trên cơ sở. Nhóm vĩ mô trễ một phiên có 3 chỉ báo: điểm chuẩn hóa VIX, điểm chuẩn hóa USD/VND và DXY, cùng tổng số cờ áp lực vĩ mô. Nhóm ngành trễ một phiên có 2 chỉ báo: AR 60 phiên và ΔAR. Mọi chỉ báo 1 phút đều làm mượt ngắn 15 phút rồi lấy phân vị cuốn chiếu thuần quá khứ trên 1.125 nến trước đó (khoảng năm phiên).
Trạng thái căng thẳng cấp tính xảy ra khi VN30 giảm ≤ -2,0% so với đóng cửa phiên trước, hoặc giảm ≤ -1,5% trong cửa sổ 60 phút nội phiên, khớp ngưỡng đuôi giảm ở Tầng 2. Theo phương pháp KLR[15], nhãn Yt bằng 1 nếu căng thẳng xuất hiện trong 120 phút giao dịch tiếp theo (H = 120). Chỉ trên Sự kiện 1 (sau khi bỏ cửa sổ cách ly hậu chấn), thuật toán quét lưới ngưỡng phân vị 0,75 đến 0,95 để tìm mức tối thiểu hóa NSRi, với điều kiện TPRi ≥ 8%. Chỉ báo có NSRi < 1 nhận trọng số 1/NSRi theo Phương trình (2.6) với sàn NSR ≥ 0,05. Chỉ báo nhiễu (NSRi ≥ 1) tự nhận trọng số 0:
|  | (2.6) |
| --- | --- |
Trong đó, FARi và TPRi lần lượt là tỷ lệ báo động giả và tỷ lệ phát hiện đúng của chỉ báo thứ i trên tập hiệu chuẩn E1; wi là trọng số chuẩn hóa sao cho tổng các trọng số bằng 1; Ii(t) là hàm chỉ thị nhận giá trị 1 khi chỉ báo i vượt ngưỡng tại phút t và bằng 0 trong trường hợp ngược lại; còn Scoret là điểm rủi ro tổng hợp nằm trong đoạn [0, 1].
Trong mô hình M2, tổng trọng số các biến ngày được chặn trần 40%. Cách này giữ vai trò quyết định cho diễn biến 1 phút, tránh cảnh VIX cao hôm trước làm đèn đỏ cả ngày dù thanh khoản hôm nay bình ổn. Để giảm tín hiệu nhấp nháy, độ dài bộ lọc duy trì k thuộc {1, 3, 5} phút được chọn tự động trên E1 theo tối ưu diện tích dưới đường cong Precision–Recall (PR-AUC), cho kết quả k = 3 phút. Ngưỡng vàng chọn theo F1 trong miền FAR ≤ 18%, còn ngưỡng đỏ tối thiểu hóa NSR trong miền FAR ≤ 6%. Khi chuyển mức vàng hoặc đỏ, hệ thống xuất chuỗi trigger_reason liệt kê tối đa ba chỉ báo vượt ngưỡng lớn nhất.
### 2.4.2. Bốn cơ chế kiểm soát rò rỉ dữ liệu theo trình tự thời gian
Bốn cơ chế chống rò rỉ dữ liệu chuỗi thời gian[22] được khóa cứng trong ews_engine.py và kiểm bằng ca hồi quy tự động. Thứ nhất, mọi cửa sổ cuốn chiếu 1 phút đều trễ một phút và tách riêng từng sự kiện. Thứ hai, ghép biến ngày vào bảng 1 phút dùng phép ghép lùi nghiêm ngặt, ép ngày nguồn nhỏ hơn ngày giao dịch theo quy tắc DQ-08 mà không có vi phạm nào. Thứ ba, tách cứng năm phiên hậu chấn sau mỗi cú sốc (3.420 phút trên ba kỳ) khỏi quá trình hiệu chuẩn và tính báo động giả. Thứ tư, mọi ngưỡng chỉ báo, trọng số 1/NSR, bộ lọc duy trì và ngưỡng vàng–đỏ học từ E1 đều giữ nguyên khi chấm trên E2 và E3.
### 2.4.3. Thiết kế kiểm định cắt bỏ từng phần, mô hình cơ sở và độ nhạy 1 phút so với 5 phút
Để đo đóng góp của từng tầng dữ liệu, khóa luận kiểm định cắt bỏ từng phần trên cùng tập ngoài mẫu 25.970 phút của Sự kiện 2 và Sự kiện 3. Mô hình cơ sở dùng VaR lịch sử 95% kết hợp độ lệch chuẩn trượt 30 phút của lợi suất 1 phút VN30[20]. Mô hình M1 chỉ lấy 9 chỉ báo vi cấu trúc 1 phút. Mô hình M2 gộp đủ bốn tầng: 9 chỉ báo 1 phút cùng bối cảnh vĩ mô và ngành trễ một phiên. Hiệu năng được đo bằng diện tích dưới đường cong đặc trưng vận hành máy thu (ROC-AUC), PR-AUC, TPR, FAR, NSR, thời gian cảnh báo sớm trước mốc -2% và tỷ lệ cảnh báo từ phiên liền trước.
Song song với đánh giá trên khung 1 phút, theo lý thuyết cân bằng giữa độ phân giải quan sát và nhiễu vi cấu trúc tần suất cao[26], toàn bộ dữ liệu nến 1 phút của 11 mã Tầng 4 được tổng hợp sang khung 5 phút nội phiên theo nguyên tắc tách biệt từng ngày giao dịch, sau đó tính lại toàn bộ chỉ báo và chạy lặp quy trình hiệu chuẩn thuần trên E1 rồi khóa cứng sang tập ngoài mẫu E2+E3 nhằm định lượng rõ độ nhạy hiệu năng giữa hai khung lấy mẫu.

# TIỂU KẾT CHƯƠNG 2
Chương 2 đã mô tả đầy đủ nguồn dữ liệu, thiết kế đường ống và phương pháp định lượng. Từ 61 tệp nguồn công khai đóng băng kèm SHA-256 trên bốn nhà cung cấp VCI, DNSE, VNDirect và Yahoo Finance, chương chốt 11 mã 1 phút thuộc bốn nhóm thanh khoản và ba cú sốc có bản chất khác nhau.
Về kỹ thuật, Chương 2 trình bày quy tắc chuẩn hóa từng trường, sổ trạng thái DuckDB, ghi nguyên tử, bổ khuyết đa nguồn và lược đồ hình sao tám bảng Parquet nén ZSTD. Tám quy tắc chất lượng DAMA-DMBOK, bộ 6 mẫu tiêm lỗi, 18 ca kiểm thử và bài đo công bằng DuckDB với Pandas từ tải 1x đến 10x tạo cơ sở kiểm chứng rõ ràng.
Về mô hình định lượng, Chương 2 chốt sáu phương trình (2.1) đến (2.6) cho bốn tầng chỉ báo và mô hình KLR ba mức. Đi kèm là kiểm định phi tham số, đối chứng cắt bỏ từng phần với VaR lịch sử, độ nhạy 1 phút so với 5 phút và bốn chốt chống rò rỉ dữ liệu. Đây là khung đầu vào trực tiếp cho kết quả Chương 3.
# CHƯƠNG 3: KẾT QUẢ VÀ THẢO LUẬN
## 3.1. Kết quả triển khai đường ống dữ liệu và đánh giá hiệu năng
### 3.1.1. Quy mô dữ liệu tích hợp, đối soát đa nguồn và kiểm thử tự động
Đường ống ETL đã tải và đóng băng trọn vẹn 61 tệp nguồn vào data/raw/ kèm mã băm SHA-256 trong etl_manifest.duckdb. Trên 60 tệp chuỗi thời gian và 1 tệp phân ngành ICB, Bảng 3.1 ghi nhận 535.969 dòng thô. Trong đó, 535.928 dòng sạch nạp vào Staging Parquet và 41 dòng lỗi chuyển sang vùng cách ly. Độ lệch bảo toàn bằng 0 trên cả bốn tầng. Khi chạy lại chế độ gia tăng lần hai, kiểm tra SHA-256 bỏ qua đủ 60/60 tệp và giữ nguyên số dòng (biến thiên bằng 0), xác nhận tính lũy đẳng.
Bảng 3.1. Quy mô dữ liệu bốn tầng, kiểm soát bảo toàn dòng và 8 bảng lược đồ hình sao
| Tầng / Bảng đầu ra | Vai trò | Số dòng sạch | Cách ly / Ghi chú kiểm toán |
| --- | --- | --- | --- |
| Tầng 1: Vĩ mô 1D (Yahoo — 3 mã) | Staging | 2.245 | 40 dòng USD/VND cách ly DQ-03 do OHLC lệch |
| Tầng 2: Thị trường 1D (DNSE + VNDirect — 7 mã) | Staging | 7.265 | 0 lỗi; tự bổ khuyết VN30 ngày 03/04/2025 |
| Tầng 3: 8 Ngành ICB HOSE 1D (VCI — 8 mã) | Staging | 5.976 | 0 lỗi; đủ 747 phiên mỗi ngành giai đoạn 2023–2025 |
| Tầng 4: Vi cấu trúc 1m (VCI 11 mã + DNSE 2 mã) | Staging | 520.442 | 1 dòng VN30F1M cách ly DQ-05; riêng VCI = 434.755 |
| Tổng tầng Staging (60 tệp chuỗi thời gian) | Bảo toàn dòng | 535.928 | 41 bản ghi cách ly; sai lệch bảo toàn = 0 dòng |
| 4 bảng Chiều | Lược đồ sao | 1.125 | 22,6 KB Parquet ZSTD; khóa chính duy nhất |
| mart_macro_market_1d & mart_sector_1d | Sự kiện (1D) | 13.246 | 7.270 + 5.976 dòng (604 KB); AR PCA 60 phiên |
| mart_microstructure_1m | Sự kiện (1m) | 434.755 | 23,23 MB Parquet ZSTD; không nhân bản khi nối |
| mart_ews_1m | Sự kiện (1m) | 42.383 | 3,62 MB Parquet ZSTD; quy tắc DQ-08 = 0 vi phạm |
Nguồn: Trích xuất từ etl_manifest.duckdb và hồ sơ mốc chốt dữ liệu Tuần 5.
Đối soát chéo theo DQ-07 trên 9 cặp chuỗi (Bảng 3.2) đạt 7 cặp PASS và 2 cặp cảnh báo nhẹ WARN. Với VN30F1M khung 1 phút, VCI và DNSE khớp giá đóng cửa từ 99,52% đến 99,87% và khớp khối lượng từ 98,40% đến 99,57%. Nhờ độ khớp cao này, dữ liệu phái sinh đủ tin cậy để tính Basis và BVC/VPIN. Với chỉ số VN30 khung 1 phút, giá vẫn khớp 98,37% đến 99,99% nhưng khối lượng chỉ khớp 13,89% đến 48,32% do khác quy ước gộp giao dịch thỏa thuận. Vì vậy, đề tài tính tỷ trọng thanh khoản phái sinh trên cơ sở bằng tổng giá trị khớp lệnh 8 cổ phiếu đại diện, thay vì dùng cột khối lượng của VN30.
Ở khung ngày, đối soát DNSE và VNDirect phát hiện nguồn chính DNSE thiếu đúng phiên VN30 ngày 03/04/2025, trùng ngày sốc thuế quan lớn nhất giai đoạn 2023–2025. Nhờ tỷ lệ khớp giá 99,46% trên 746 phiên chung, hệ thống tự động lấy bù phiên 03/04/2025 từ nguồn dự phòng VNDirect mà không cần sửa tay. Trong 41 dòng cách ly, 40 dòng là USD/VND từ Yahoo Finance lỗi quan hệ OHLC (DQ-03) và 1 dòng VN30F1M ngoài giờ giao dịch (DQ-05). Cả 18/18 ca kiểm thử Pytest đều PASS (Phụ lục A).
Bảng 3.2. Kết quả đối soát chéo đa nguồn VCI–DNSE (1m) và DNSE–VNDirect (1D)
| Mã | Khung | Kỳ dữ liệu | Cặp nguồn | Mốc khớp | Khớp giá | Khớp Vol | Trạng thái |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VN30F1M | 1m | E1_2024_04 | VCI vs DNSE | 14.312 | 99,52% | 99,57% | PASS |
| VN30F1M | 1m | E2_2025_04 | VCI vs DNSE | 14.628 | 99,87% | 99,15% | PASS |
| VN30F1M | 1m | E3_2025_10 | VCI vs DNSE | 15.104 | 99,64% | 98,40% | PASS |
| VN30 | 1m | E1_2024_04 | VCI vs DNSE | 13.986 | 99,99% | 48,32% | PASS |
| VN30 | 1m | E2_2025_04 | VCI vs DNSE | 13.183 | 98,37% | 28,76% | WARN |
| VN30 | 1m | E3_2025_10 | VCI vs DNSE | 14.302 | 99,55% | 13,89% | PASS |
| VN30 | 1D | 2023_2025 | DNSE vs VNDIRECT | 746 | 99,46% | 22,52% | PASS |
| VN30F1M | 1D | 2023_2025 | DNSE vs VNDIRECT | 747 | 100,00% | 99,87% | PASS |
| E1VFVN30 | 1D | 2023_2025 | DNSE vs VNDIRECT | 748 | 98,53% | 93,85% | WARN |
Nguồn: Kết quả đối soát đa nguồn (reconciliation_summary.csv).
### 3.1.2. Kết quả đo hiệu năng S1–S4 và kiểm thử tăng tải từ 1x đến 10x
Bảng 3.3 và Hình 3.1 so sánh DuckDB đọc Parquet ZSTD với Pandas đọc CSV trên bốn kịch bản S1 đến S4 (tải 1x, 434.755 dòng, trung vị ba lần chạy). DuckDB nhanh hơn trung bình 24,59 lần và khớp hoàn toàn 4/4 đầu ra ở ngưỡng sai số dưới 10⁻⁶. Mạnh nhất là lọc dữ liệu S1 (tăng tốc 34,15 lần) và nối hình sao bốn bảng S3 (tăng tốc 28,59 lần), nhờ DuckDB chỉ giải nén cột cần dùng và nối băm ngay trong nhân C++. Trong khi đó, Pandas phải đọc hết chuỗi văn bản CSV trước khi lọc. Ngay cả bài toán cửa sổ trượt 15 phút S4, DuckDB vẫn nhanh hơn 11,84 lần. RAM vật lý OS RSS của DuckDB chỉ tăng 11,2 đến 74,2 MB, thấp hơn nhiều so với 270,5 đến 479,4 MB của Pandas. Bốn bảng Parquet chỉ nặng 23,25 MB so với 131,99 MB của CSV (nén 5,68 lần, tiết kiệm 82,4% đĩa).
Bảng 3.3. Kết quả đo hiệu năng DuckDB + Parquet so với Pandas + CSV trên S1–S4 (tải 1x)
| Kịch bản | Mô tả tác vụ | DuckDB | Pandas | Tăng tốc | RSS DuckDB | RSS Pandas | Đối khớp |
| --- | --- | --- | --- | --- | --- | --- | --- |
| S1_Scan_Filter | Quét 434.755 dòng & lọc phiên khớp lệnh | 0,079s | 2,706s | 34,15x | 11,2 MB | 272,4 MB | Khớp 100% |
| S2_GroupBy_KPI | Tổng hợp đa chiều 3 khóa & 4 KPI vi cấu trúc | 0,094s | 2,234s | 23,76x | 19,1 MB | 270,5 MB | Khớp 100% |
| S3_Star_Join | Star Schema JOIN 4 bảng (Fact + 3 Dim) & GroupBy | 0,119s | 3,391s | 28,59x | 15,6 MB | 479,4 MB | Khớp 100% |
| S4_Window_15m | Window Function 15 phút & lọc Basis ≥ 30 bps | 0,230s | 2,722s | 11,84x | 74,2 MB | 276,2 MB | Khớp 100% |
Nguồn: Kết quả đo hiệu năng DE lặp 3 lần (benchmark_de_results.csv).

Hình 3.1. So sánh thời gian thực thi, hệ số tăng tốc, RAM đỉnh và dung lượng đĩa trên S1–S4
Nguồn: Kết quả thực nghiệm đo hiệu năng của tác giả.
Khi tăng tải 10 lần từ 1x lên 10x (mô phỏng mở rộng từ 11 lên 110 mã rổ VN100, 4.347.550 dòng, Bảng 3.4 và Hình 3.2), chênh lệch hai kiến trúc càng rõ. Thời gian xử lý của Pandas trên CSV tăng từ 2,19 giây lên 25,28 giây. RAM OS RSS vọt từ 260,0 MB lên 2.738,5 MB (gần 2,74 GB), sát ngưỡng quá tải của máy văn phòng 8 GB RAM. Trong khi đó, DuckDB trên Parquet chỉ tăng từ 0,09 giây lên 0,21 giây, nhanh hơn 119,06 lần ở mức 10x. RAM OS RSS ổn định quanh 45,5 MB (thấp hơn 60 lần) và ổ cứng chỉ tốn 212,2 MB so với 1.336,1 MB của CSV (tiết kiệm 84,1%).
Điểm cần chú ý khi đo bộ nhớ là độ lệch giữa tracemalloc của Python và OS RSS của hệ điều hành đo bằng psutil. DuckDB xử lý giải nén và nối bảng phần lớn trong không gian C++ ngoài Python. Nếu chỉ xem tracemalloc thì mức RAM của DuckDB sẽ bị đánh giá thấp hơn thực tế. Báo cáo thêm OS RSS giúp so sánh công bằng hai động cơ và khẳng định mức tiết kiệm 60 lần ở tải 10x là thực chất.
Bảng 3.4. Kết quả kiểm thử tăng tải từ 1x đến 10x (435 nghìn đến 4,35 triệu dòng)
| Tải | Số mã | Số dòng | Đĩa PQ vs CSV (MB) | Thời gian DuckDB vs Pandas | Tăng tốc | RAM RSS DuckDB vs Pandas (MB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1x | 11 | 434.755 | 23,2 vs 131,9 | 0,09s vs 2,19s | 25,1x | 8,4 vs 260,0 |
| 2x | 22 | 869.510 | 42,8 vs 267,2 | 0,13s vs 5,34s | 40,2x | 10,3 vs 565,5 |
| 5x | 55 | 2.173.775 | 106,1 vs 668,0 | 0,15s vs 12,52s | 85,0x | 23,4 vs 1.443,0 |
| 10x | 110 | 4.347.550 | 212,2 vs 1.336,1 | 0,21s vs 25,28s | 119,1x | 45,5 vs 2.738,5 |
Nguồn: Kết quả kiểm thử tăng tải DE (benchmark_de_scaling.csv).

Hình 3.2. Đường cong tăng tải 1x → 10x về độ trễ, RAM OS RSS và dung lượng đĩa
Nguồn: Kết quả kiểm thử tăng tải của tác giả.
## 3.2. Phân tích diễn biến bốn tầng dữ liệu qua ba sự kiện cú sốc
### 3.2.1. Bối cảnh vĩ mô T-1, đặc trưng thị trường chung và tỷ lệ hấp thụ rủi ro 8 ngành
Chuỗi ngày 2023–2025 mang đủ đặc trưng thống kê của lợi suất tài chính[8] (Phụ lục B). VN-Index có biến động năm hóa 17,41%, độ lệch âm -1,058, độ nhọn dư 7,97 (bác bỏ phân phối chuẩn qua Jarque–Bera) và sụt giảm tối đa -18,11%. Kiểm định Ljung–Box Q(10) trên trị tuyệt đối lợi suất xác nhận hiện tượng tụ cụm biến động[11]. Kiểm định Mann–Whitney U cũng cho thấy khối lượng VN30F1M trong các phiên giảm sâu ≤ -2% cao hơn hẳn phiên thường (U = 13.392, p = 2,00 × 10⁻⁷)[16]. Cả ba sự kiện chọn phân tích đều thuộc bốn phiên giảm sâu nhất giai đoạn này (Hình 3.3).

Hình 3.3. Diễn biến VN-Index và chỉ số VIX giai đoạn 2023–2025 tại ba mốc cú sốc
Nguồn: Tổng hợp của tác giả từ dữ liệu DNSE và Yahoo Finance.
So sánh 330 phiên có áp lực vĩ mô trễ một phiên với 396 phiên bình ổn (Hình 3.4) ủng hộ rõ giả thuyết chu kỳ tài chính toàn cầu[24]. Khi cờ áp lực T-1 bật, trung vị biến động VN-Index ngày T tăng từ 0,48% lên 0,59% (p = 2,15 × 10⁻⁴). Xác suất giảm sâu ≤ -2% tăng gấp 2,74 lần, từ 1,77% lên 4,85%. Đáng chú ý, trước giờ mở cửa cả ba ngày sốc, cờ vĩ mô T-1 đều đã bật sẵn. Ngày 12/04/2024, USD/VND, DXY và VIX cùng vượt điểm chuẩn hóa 1,9. Ngày 02/04/2025, VIX ở mức 21,51. Ngày 17/10/2025, VIX đạt 20,78 kèm tỷ giá USD/VND ở 26.310. Điều này cho thấy Tầng 1 trễ một phiên lọc bối cảnh rất tốt mà không vi phạm tính nhân quả.

Hình 3.4. Chế độ áp lực Vĩ mô trễ T-1 và tác động lên rủi ro đuôi giảm VN-Index ngày T
Nguồn: Phân tích từ bảng mart_macro_market_1d của tác giả.
Ở Tầng 3 gồm 8 chỉ số ngành ICB sàn HOSE (Bảng 3.5 và Hình 3.5), chỉ số tỷ lệ hấp thụ rủi ro tính trên 60 phiên[19] giai đoạn 2023–2025 đạt trung bình 0,740, dao động từ 0,531 đến 0,904 (phân vị 80% ở mức 0,826). Cả ba ngày sốc, AR đều nằm ở vùng đồng pha cao: 0,773 ở E1, 0,819 ở E2 và 0,738 ở E3. Từ 7 đến 8 trên 8 ngành cùng giảm quá -2%, làm thu hẹp lợi ích đa dạng hóa[12, 21]. Ba ngành chịu tác động mạnh nhất do gắn với tín dụng và ký quỹ là Bất động sản (beta 1,17), Nguyên vật liệu (1,12) và Tài chính (1,09). Chăm sóc sức khỏe phòng thủ tốt hơn với beta thấp nhất 0,47 ở E1 và E3, nhưng vẫn giảm theo thị trường chung trong cú sốc thuế quan ngày 03/04/2025.
Bảng 3.5. Đặc trưng rủi ro và mức sụt giảm của 8 Chỉ số Ngành ICB HOSE (2023–2025)
| Chỉ số | Tên ngành ICB | Vol năm | Beta | Max DD | E1 (04/24) | E2 (04/25) | E3 (10/25) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VNREAL | Bất động sản | 25,95% | 1,17 | -34,34% | -5,22% | -6,95% | -5,79% |
| VNMAT | Nguyên vật liệu | 24,03% | 1,12 | -31,04% | -5,73% | -7,09% | -6,62% |
| VNFIN | Tài chính | 20,72% | 1,09 | -19,78% | -5,13% | -6,98% | -6,35% |
| VNIND | Công nghiệp | 21,85% | 1,09 | -29,15% | -4,99% | -6,99% | -4,85% |
| VNENE | Năng lượng | 26,13% | 1,02 | -39,62% | -5,88% | -7,06% | -4,06% |
| VNIT | Công nghệ thông tin | 24,77% | 0,86 | -33,87% | -3,72% | -7,21% | -1,47% |
| VNCONS | Tiêu dùng thiết yếu | 18,48% | 0,85 | -33,94% | -4,81% | -6,62% | -5,92% |
| VNHEAL | Chăm sóc sức khỏe | 16,87% | 0,47 | -22,77% | -3,32% | -7,05% | -2,61% |
Nguồn: Tính toán từ mart_sector_1d (eda_layer3_sector_summary.csv).

Hình 3.5. Diễn biến tỷ lệ hấp thụ rủi ro 8 ngành HOSE và mức giảm từng ngành tại ba cú sốc
Nguồn: Tính toán của tác giả theo phương pháp[19].
### 3.2.2. Diễn biến Basis 1 phút, BVC/VPIN, Garman–Klass và Amihud theo bốn nhóm cổ phiếu
Trên 434.755 nến 1 phút của 11 mã Tầng 4, căng thẳng thanh khoản hiện rõ ở cả phái sinh lẫn cổ phiếu lẻ. Khối lượng VN30F1M ngày sốc tăng 1,15 đến 1,45 lần bình quân cùng kỳ: đạt 289.771 hợp đồng ở E1, 269.592 ở E2 và 328.417 ở E3. Biên độ tách giãn Basis nới lên 11,73 điểm (E1), 23,17 điểm (E2) và 19,85 điểm (E3)[14, 17] (Hình 3.6). Ở Bảng 3.6, kiểm định Kruskal–Wallis xác nhận Amihud phân hóa mạnh giữa bốn nhóm (H = 3.793,7, p = 0,00)[4]. Nhóm Trụ VCB–FPT tăng biến động Garman–Klass mạnh nhất (1,52 lần, p = 2,17 × 10⁻¹¹). Áp lực bán BVC âm rõ rệt ở cả bốn nhóm (p < 0,04), mạnh nhất tại SSI–HPG khi lùi từ -0,0068 xuống -0,0579. Riêng Bất động sản và Xuất khẩu có mức tăng Garman–Klass chưa đạt ý nghĩa 5%, một phần do khóa sàn cứng kéo biên độ nến về 0.
Bảng 3.6. So sánh Garman–Klass và áp lực bán BVC theo 4 nhóm cổ phiếu (Ngày thường so với 3 ngày sốc)
| Nhóm cổ phiếu | GK thường | GK sốc | Tỷ lệ tăng | BVC thường | BVC sốc | p-value (bán) |
| --- | --- | --- | --- | --- | --- | --- |
| N1: Trụ dẫn dắt (VCB, FPT) | 7,28 | 11,11 | 1,52x | -0,0069 | -0,0443 | 4,99e-03 |
| N2: Nhạy margin (SSI, HPG) | 11,18 | 12,89 | 1,15x | -0,0068 | -0,0579 | 4,20e-04 |
| N3: Bất động sản (VHM, NVL) | 12,92 | 13,98 | 1,08x | -0,0042 | -0,0359 | 1,69e-02 |
| N4: Xuất khẩu/CN (GMD, VHC) | 6,29 | 6,76 | 1,07x | -0,0089 | -0,0382 | 3,67e-02 |
Nguồn: Tính toán từ mart_microstructure_1m (eda_layer4_group_comparison.csv).

Hình 3.6. Biên độ tách giãn Basis 1 phút (VN30F1M − VN30) trong ba ngày cú sốc
Nguồn: Tính toán của tác giả từ dữ liệu nến 1 phút nguồn VCI.
### 3.2.3. Quy luật thanh khoản theo các khung giờ phiên HOSE
Tách nến 1 phút theo khung giờ HOSE (Hình 3.7) thấy rõ cấu trúc chữ U giống nghiên cứu của Wood và cộng sự[25]. Sau nhịp ATO đầu ngày, biến động Garman–Klass tăng từ phiên sáng (8,99 điểm cơ bản (bps), trung bình 1,39 tỷ đồng/phút) lên phiên chiều (10,43 bps, 1,88 tỷ đồng/phút), lúc lực bán ký quỹ hay dồn lại. Vào phiên đóng cửa ATC, giá trị khớp vọt gấp 15 lần lên 20,87 tỷ đồng/phút. Tỷ lệ nến có biên độ bằng 0 chiếm 22,1% trên 8 cổ phiếu, vừa do thanh khoản mỏng ở nhóm vốn hóa vừa, vừa do khóa sàn mất bên mua trong ngày sốc.

Hình 3.7. Hồ sơ thanh khoản nội phiên HOSE và khuếch đại biến động theo 4 nhóm cổ phiếu
Nguồn: Phân tích vi cấu trúc 1 phút của tác giả.
## 3.3. Kết quả kiểm định hệ thống cảnh báo sớm trên ba sự kiện độc lập
### 3.3.1. Hiệu chuẩn trên Sự kiện 1 (15/04/2024) và kiểm định ngoài mẫu Sự kiện 2 (03/04/2025)
Quá trình hiệu chuẩn KLR[15] thực hiện thuần túy trên 12.993 phút ngoài cửa sổ cách ly của Sự kiện 1, tự động lựa chọn độ dài bộ lọc duy trì k = 3 phút và xác lập bảng trọng số 1/NSR cho 14 chỉ báo như tại Bảng 3.7. Bốn chỉ báo đóng góp tỷ trọng lớn nhất trong mô hình bốn tầng M2 chiếm xấp xỉ 60% tổng trọng số gồm Cờ áp lực Vĩ mô trễ một phiên với NSR = 0,151 và trọng số 18,9%, chỉ số dòng lệnh độc hại VPIN với NSR = 0,170 và trọng số 16,8%, biến động Garman–Klass với NSR = 0,203 và trọng số 14,0%, cùng áp lực bán BVC với NSR = 0,274 và trọng số 10,4%.
Hai chỉ báo Tầng 3 là tỷ lệ hấp thụ rủi ro và ΔAR (cửa sổ 60 phiên) có NSR > 1 trong giai đoạn ba tháng của E1. Vì vậy thuật toán tự gán trọng số 0 ở khung phút. Điều này hợp với bản chất của chỉ báo phân tích thành phần chính (PCA) dài hạn: AR hợp để theo dõi rủi ro cấu trúc theo quý hơn là phát tín hiệu ở độ phân giải 1 phút. Nghiên cứu giữ nguyên kết quả tự động này thay vì chỉnh tay.
Bảng 3.7. Ngưỡng, tỷ số NSR và trọng số 1/NSR hiệu chuẩn thuần trên Sự kiện 1
| Chỉ báo | Tầng | Ngưỡng | TPR E1 | FAR E1 | NSR E1 | Trọng số M1 | Trọng số M2 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Biên độ Basis (bps) | Micro_1m | 0,95 | 20,2% | 11,1% | 0,550 | 7,5% | 5,2% |
| Basis chiết khấu sâu | Micro_1m | 0,95 | 19,4% | 11,7% | 0,604 | 6,9% | 4,7% |
| Lệch ETF E1VFVN30 | Micro_1m | 0,95 | 11,4% | 7,2% | 0,637 | 6,5% | 4,5% |
| VPIN dòng lệnh độc hại | Micro_1m | 0,95 | 23,6% | 4,0% | 0,170 | 24,4% | 16,8% |
| Áp lực bán chủ động BVC | Micro_1m | 0,95 | 15,8% | 4,3% | 0,274 | 15,1% | 10,4% |
| Biến động nội phiên GK | Micro_1m | 0,95 | 26,9% | 5,5% | 0,203 | 20,4% | 14,0% |
| Khóa biên độ sàn HOSE | Micro_1m | 0,75 | 40,6% | 20,2% | 0,498 | 8,3% | 5,7% |
| Kém thanh khoản Amihud | Micro_1m | 0,80 | 14,9% | 11,1% | 0,742 | 5,6% | 3,8% |
| Tỷ trọng PS/Cơ sở | Micro_1m | 0,80 | 17,9% | 13,6% | 0,759 | 5,5% | 3,8% |
| Vĩ mô VIX (T-1) | Macro_T1 | 0,80 | 83,7% | 26,5% | 0,316 | 0,0% | 9,0% |
| Tỷ giá USDVND/DXY (T-1) | Macro_T1 | 1,50 | 83,7% | 74,9% | 0,895 | 0,0% | 3,2% |
| Cờ áp lực Vĩ mô (T-1) | Macro_T1 | 3,00 | 17,5% | 2,6% | 0,150 | 0,0% | 18,9% |
| tỷ lệ hấp thụ rủi ro 8 ngành (T-1) | Sector_T1 | 0,68 | 33,8% | 61,3% | 1,812 | 0,0% | 0,0% |
| Dịch chuyển AR ngành (T-1) | Sector_T1 | -0,50 | 33,8% | 48,2% | 1,426 | 0,0% | 0,0% |
Nguồn: Kết quả hiệu chuẩn KLR trên E1 (ews_klr_weights_e1.csv).
Tham số học từ E1 (ngưỡng vàng 0,2699 và ngưỡng đỏ 0,3488 cho M2) được khóa cứng rồi đem kiểm trên tập ngoài mẫu E2 gồm 12.746 phút. Nhờ thêm bối cảnh Vĩ mô trễ một phiên, M2 giảm hơn một nửa báo động giả vàng trở lên so với M1 (từ 9,36% xuống 4,25%) và kéo NSR từ 0,524 xuống 0,233. PR-AUC tăng từ 0,1201 lên 0,1716, còn ROC-AUC đạt 0,6990, cao hơn mô hình cơ sở (0,6470) và M1 (0,6066). Ngay phiên liền trước 02/04/2025, M2 và M1 đã cảnh báo trong 19,3% thời lượng phiên, trong khi mô hình cơ sở vẫn đứng ở 0,0%.
### 3.3.2. Kết quả kiểm định mù độc lập trên Sự kiện 3 (20/10/2025)
Trên tập kiểm định mù E3 ngày 20/10/2025 (13.224 phút), M2 đứng đầu ở cả hai thước đo xếp hạng. PR-AUC đạt 0,1682 (so với 0,1585 của M1 và 0,1544 của cơ sở). ROC-AUC đạt 0,6639 (so với 0,6407 và 0,5791). Tỷ lệ báo động giả đỏ chỉ 1,81%, thấp hơn mức 2,35% của mô hình cơ sở. Nhìn diễn biến ngày 20/10/2025 (Hình 3.9), ngay 09:15 sáng khi VN30 mới giảm -1,12%, M2 đã bật đèn đỏ ở điểm 0,54 nhờ nền vĩ mô T-1 cộng lực bán từ VPIN, Garman–Klass, Basis và các mã đầu tiên chạm sàn. Tín hiệu này đi trước mốc VN30 thủng -2,0% lúc 14:01 đúng 197 phút giao dịch, trước khi chỉ số đóng cửa ở -5,38%.
### 3.3.3. Giải phẫu diễn biến nội phiên qua ba ngày cú sốc lịch sử
Diễn biến ba ngày sốc (Hình 3.9 và Bảng 3.9) cho thấy hệ thống phản ứng khác nhau tùy nguyên nhân. Ở Sự kiện 1 ngày 15/04/2024 (tỷ giá USD/VND và DXY kéo VN-Index giảm -4,70%), cả ba biến vĩ mô đã bật cảnh báo từ phiên 12/04/2024. Sang ngày 15/04, lực bán tích tụ dần từ sáng sang đầu chiều, Basis giãn 11,73 điểm và khối lượng VN30F1M lên 289.771 hợp đồng, giúp mô hình bắt nhịp cộng hưởng đa tầng trước lúc đà giảm tăng tốc cuối phiên.
Sự kiện 2 ngày 03/04/2025 là cú sốc thuế quan công bố qua đêm làm VN-Index giảm -6,68%. VN30 mở cửa lúc 09:15 nhảy gap giảm ngay -3,06%, xuyên mốc -2,0% trước khi nến nội phiên kịp tích lũy. Do đó thời gian cảnh báo sớm trong phiên bị âm -6 phút. Dù vậy, ở phiên trước đó 02/04/2025, M2 đã cảnh báo 19,3% thời lượng nhờ VIX ở mức 21,51 và dao động Basis sớm. Đến chiều 03/04/2025, hàng loạt cổ phiếu khóa sàn ±7% làm Garman–Klass tụt về 0,0 và VPIN rơi về 0,07. Điểm M2 bị kéo về vùng xanh đúng lúc rủi ro thực tế cao nhất.
Trái với E2, Sự kiện 3 ngày 20/10/2025 đến từ giải chấp ký quỹ trong nước. VN-Index giảm -5,47%, hơn 100 mã giảm sàn, khối lượng VN30F1M lên 328.417 hợp đồng và Basis giãn 19,85 điểm. Vì lực bán tích tụ từ sáng trước khi bùng mạnh buổi chiều, sự kết hợp giữa VIX T-1 (20,78) và chỉ báo nội phiên đã đẩy M2 lên mức đỏ ngay 09:15. Hệ thống báo sớm 197 phút trước mốc VN30 thủng -2,0%. Điều này cho thấy mô hình phát huy tốt nhất với cú sốc thanh khoản nội tại có giai đoạn tích tụ trong phiên.
### 3.3.4. Đối chứng cắt bỏ từng phần, phân tích hạn chế hiệu năng và độ nhạy 1 phút so với 5 phút
Bảng 3.8, Bảng 3.9 cùng Hình 3.8 và Hình 3.9 tổng hợp kết quả kiểm định cắt bỏ từng phần trên cả ba sự kiện. Trên tập ngoài mẫu gộp 25.970 phút (E2 và E3), ROC-AUC tăng đều khi thêm thông tin: cơ sở 0,5979, M1 lên 0,6280 và M2 đạt 0,6737. Tỷ lệ báo động giả vàng trở lên giảm gần nửa từ 9,54% (M1) xuống 4,86% (M2). Kiểm định Mann–Whitney U cho thấy điểm M2 ở phút căng thẳng cao hơn hẳn phút thường (p = 4,01 × 10⁻¹⁶²). Kiểm định Kruskal–Wallis xác nhận |Basis|, VPIN, Garman–Klass và lợi suất VN30 tách rõ qua ba mức đèn với mọi p < 10⁻⁵⁸ (Phụ lục B).
Cần nhìn nhận thận trọng rằng ROC-AUC 0,6737 và PR-AUC 0,1608 (gấp khoảng 1,89 lần xác suất nền 8,50%) chỉ ở mức sàng lọc vừa phải, chưa phải dự báo tuyệt đối. Ba lý do thực nghiệm giải thích kết quả này. Một là kỷ luật chống rò rỉ dữ liệu buộc mô hình chỉ hiệu chuẩn trên duy nhất E1 rồi khóa cứng sang hai cú sốc khác kiểu năm 2025. Hai là cú sốc thuế quan E2 nhảy giảm -3,06% ngay phút mở cửa, không chuỗi nến nội phiên nào báo trước kịp. Ba là khóa sàn ±7% chiều 03/04/2025 kéo tụt Garman–Klass và VPIN, làm PR-AUC của M2 ở E2 (0,1716) thấp hơn mô hình cơ sở (0,2255) vốn giữ phương sai 30 phút trước đó. Kết quả khớp với lý thuyết biến dạng tín hiệu do biên độ giá[17] và cho thấy nến 1 phút khó giữ cảnh báo liên tục khi cổ phiếu khóa sàn.
Bảng 3.8. Kết quả kiểm định cắt bỏ từng phần đối chứng mô hình cơ sở, M1 và M2 trên ba sự kiện
| Phạm vi | Mô hình | TPR (Y+) | FAR (Y+) | NSR (Y+) | FAR (RED) | PR-AUC | ROC-AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Calibration (E1) | Baseline VaR Vol | 24,5% | 2,72% | 0,111 | 1,89% | 0,2285 | 0,7914 |
| Calibration (E1) | M1 Micro 1m | 38,2% | 8,27% | 0,216 | 1,22% | 0,2071 | 0,7713 |
| Calibration (E1) | M2 Full 4Layer | 52,1% | 7,37% | 0,141 | 4,06% | 0,2950 | 0,8697 |
| OOS Validation (E2) | Baseline VaR Vol | 22,4% | 1,80% | 0,080 | 1,02% | 0,2255 | 0,6470 |
| OOS Validation (E2) | M1 Micro 1m | 17,9% | 9,36% | 0,523 | 0,56% | 0,1201 | 0,6066 |
| OOS Validation (E2) | M2 Full 4Layer | 18,3% | 4,25% | 0,233 | 1,36% | 0,1716 | 0,6990 |
| Blind Test (E3) | Baseline VaR Vol | 10,0% | 3,31% | 0,332 | 2,35% | 0,1544 | 0,5791 |
| Blind Test (E3) | M1 Micro 1m | 14,9% | 9,71% | 0,650 | 1,19% | 0,1585 | 0,6407 |
| Blind Test (E3) | M2 Full 4Layer | 8,5% | 5,47% | 0,644 | 1,81% | 0,1682 | 0,6639 |
| OOS Combined (E2+E3) | Baseline VaR Vol | 14,4% | 2,55% | 0,176 | 1,68% | 0,1723 | 0,5979 |
| OOS Combined (E2+E3) | M1 Micro 1m | 16,0% | 9,54% | 0,596 | 0,87% | 0,1344 | 0,6280 |
| OOS Combined (E2+E3) | M2 Full 4Layer | 12,0% | 4,86% | 0,404 | 1,58% | 0,1608 | 0,6737 |
Nguồn: Kết quả thực nghiệm kiểm định cắt bỏ từng phần (ablation_study_summary.csv).

Hình 3.8. So sánh ROC-AUC, NSR (YELLOW+) và FAR (RED) ngoài mẫu giữa mô hình cơ sở, M1 và M2
Nguồn: Kết quả kiểm định cắt bỏ từng phần của tác giả.
Bảng 3.9. Thời gian cảnh báo sớm và tỷ lệ cảnh báo phiên T-1 qua ba cú sốc
| Sự kiện (Ngày sốc) | Mô hình | Vàng đầu | Đỏ đầu | Vỡ -2% | Cảnh báo sớm | Báo T-1 | % Đỏ sốc |
| --- | --- | --- | --- | --- | --- | --- | --- |
| E1_2024_04 (15/04/2024) | Baseline VaR Vol | 09:52 | 14:15 | 14:18 | +177 phút | 0,0% | 7,5% |
| E1_2024_04 (15/04/2024) | M1 Micro 1m | 09:15 | 14:12 | 14:18 | +214 phút | 13,2% | 8,8% |
| E1_2024_04 (15/04/2024) | M2 Full 4Layer | 09:15 | 09:15 | 14:18 | +214 phút | 13,6% | 99,1% |
| E2_2025_04 (03/04/2025) | Baseline VaR Vol | 09:22 | 09:24 | 09:15 | -7 phút | 0,0% | 29,5% |
| E2_2025_04 (03/04/2025) | M1 Micro 1m | 09:20 | 09:48 | 09:15 | -5 phút | 19,3% | 3,1% |
| E2_2025_04 (03/04/2025) | M2 Full 4Layer | 09:21 | 09:38 | 09:15 | -6 phút | 19,3% | 10,1% |
| E3_2025_10 (20/10/2025) | Baseline VaR Vol | 09:15 | 09:15 | 14:01 | +197 phút | 7,5% | 25,9% |
| E3_2025_10 (20/10/2025) | M1 Micro 1m | 09:15 | 09:15 | 14:01 | +197 phút | 13,6% | 13,6% |
| E3_2025_10 (20/10/2025) | M2 Full 4Layer | 09:15 | 09:15 | 14:01 | +197 phút | 11,8% | 18,0% |
Nguồn: Phân tích thời gian cảnh báo sớm (shock_lead_time_analysis.csv).

Hình 3.9. Diễn biến VN30 và vùng cảnh báo ba mức trong ba ngày sốc
Nguồn: Trích xuất từ bảng mart_ews_1m.parquet của tác giả.
Kiểm định độ nhạy khung 1 phút và 5 phút[26] (Bảng 3.10 và Hình 3.10) cho thấy gộp sang nến 5 phút lọc nhiễu rất tốt và nâng hiệu năng cả ba mô hình trên tập ngoài mẫu gộp. Với M2, PR-AUC tăng từ 0,1608 lên 0,1895 (cải thiện 17,8%). NSR giảm từ 0,404 xuống 0,319 và báo động giả đỏ hạ từ 1,58% xuống 1,26%. Vì vậy, thực tế vận hành nên dùng khung 5 phút để phát tín hiệu ổn định, còn khung 1 phút để soi chi tiết quanh giờ ATO và ATC.
Bảng 3.10. Kiểm định độ nhạy khung 1 phút so với 5 phút trên tập ngoài mẫu gộp (E2+E3)
| Khung | Mô hình | Số nến OOS | TPR (Y+) | FAR (Y+) | NSR (Y+) | FAR (RED) | PR-AUC |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1m | Baseline VaR Vol | 25.970 | 14,4% | 2,55% | 0,176 | 1,68% | 0,1723 |
| 1m | M1 Micro 1m | 25.970 | 16,0% | 9,54% | 0,596 | 0,87% | 0,1344 |
| 1m | M2 Full 4Layer | 25.970 | 12,0% | 4,86% | 0,404 | 1,58% | 0,1608 |
| 5m | Baseline VaR Vol | 5.450 | 20,0% | 3,27% | 0,164 | 1,67% | 0,1955 |
| 5m | M1 Micro 1m | 5.450 | 24,6% | 12,21% | 0,497 | 0,54% | 0,1520 |
| 5m | M2 Full 4Layer | 5.450 | 18,1% | 5,78% | 0,319 | 1,26% | 0,1895 |
Nguồn: Kết quả kiểm định độ nhạy tần suất (sensitivity_1m_vs_5m.csv).

Hình 3.10. So sánh hiệu năng ngoài mẫu giữa khung lấy mẫu 1 phút và 5 phút
Nguồn: Kết quả kiểm định độ nhạy của tác giả theo[26].
## 3.4. Thảo luận tổng hợp theo ba câu hỏi nghiên cứu
Kết quả Chương 3 trả lời trực tiếp ba câu hỏi nghiên cứu. Với câu hỏi 1, hồ dữ liệu ba tầng trên DuckDB và Parquet ZSTD (kèm SHA-256, vùng cách ly và đối soát đa nguồn) đã nạp sạch 535.928 dòng, lệch bảo toàn bằng 0, lũy đẳng tuyệt đối và đạt 18/18 ca kiểm thử. Tải 1x nhanh hơn 24,59 lần và tiết kiệm 82,4% đĩa. Tải 10x (4,35 triệu dòng) vẫn nhanh hơn 119,06 lần, tốn RAM thấp hơn 60 lần so với Pandas trên CSV.
Với câu hỏi 2, dữ liệu xác nhận rõ liên thông từ vĩ mô toàn cầu xuống vi cấu trúc nội phiên Việt Nam. Cờ áp lực vĩ mô trễ một phiên đẩy xác suất giảm sâu ≤ -2% ngày kế tiếp tăng gấp 2,74 lần. Tỷ lệ hấp thụ rủi ro 8 ngành HOSE nằm ở vùng cao 0,738 đến 0,819 tại ba cú sốc. Ở khung 1 phút, Basis giãn tới 23,17 điểm, khối lượng phái sinh tăng 1,15 đến 1,45 lần, Amihud tách rõ giữa bốn nhóm cổ phiếu và giá trị giao dịch dồn gấp 15 lần vào phiên ATC.
Với câu hỏi 3, mô hình bốn tầng M2 (0 vi phạm DQ-08, cách ly 5 phiên hậu chấn, khóa tham số từ E1) đạt ROC-AUC ngoài mẫu cao nhất 0,6737. M2 cắt gần nửa báo động giả so với M1 (từ 9,54% xuống 4,86%) và báo sớm 197 phút ở cú sốc giải chấp E3. Phần thảo luận cũng chỉ rõ giới hạn trước cú nhảy mở cửa kèm khóa sàn ±7% tại E2 và lợi ích giảm nhiễu khi dùng khung 5 phút.

# TIỂU KẾT CHƯƠNG 3
Chương 3 đã báo cáo kết quả thực nghiệm hệ thống bốn tầng trên dữ liệu thị trường chứng khoán Việt Nam giai đoạn 2023–2025. Về kỹ thuật, đường ống nạp sạch 535.928 dòng, tách rõ 41 dòng lỗi, tự lấp phiên VN30 thiếu ngày 03/04/2025 và đạt 18/18 ca kiểm thử. Hiệu năng tăng 24,59 lần ở tải 1x và 119,06 lần (RAM thấp hơn 60 lần) ở tải 10x.
Về phân tích và cảnh báo sớm, kiểm định phi tham số xác nhận vai trò của vĩ mô trễ một phiên, đồng pha 8 ngành ICB và bốn nhóm chỉ báo 1 phút. Mô hình M2 cân bằng tốt hơn giữa phát hiện và báo động giả so với M1 và VaR lịch sử. Nổi bật nhất là báo sớm 197 phút ngày 20/10/2025 và hiệu quả cao hơn khi chuyển sang khung 5 phút.
Chương 3 cũng nêu thẳng ba hạn chế thực tế: ROC-AUC vừa phải do chỉ hiệu chuẩn trên E1, chỉ báo AR dài hạn nhận trọng số 0 ở khung phút và nghịch lý khóa sàn ±7% chiều 03/04/2025. Những phát hiện này làm căn cứ trực tiếp cho hàm ý ứng dụng ở Chương 4.
# CHƯƠNG 4: HÀM Ý ỨNG DỤNG
## 4.1. Hàm ý đối với xây dựng và quản trị hạ tầng dữ liệu tài chính
Kết quả Mục 3.1 gợi ý bốn nguyên tắc kỹ thuật phù hợp với công ty chứng khoán nhỏ, quỹ đầu tư hoặc nhóm nghiên cứu hạn chế ngân sách. Nguyên tắc đầu tiên là đổi lưu trữ từ CSV sang Apache Parquet nén ZSTD chạy với DuckDB. Cách này tiết kiệm 82,4% đến 84,1% dung lượng đĩa, xử lý 4,35 triệu dòng trong 0,21 giây với chỉ 45,5 MB RAM OS RSS. Nhờ vậy, máy trạm văn phòng cũng theo dõi được toàn rổ VN100 mà không cần cụm máy chủ đắt tiền.
Nguyên tắc thứ hai là luôn đối soát tối thiểu hai nguồn độc lập kèm cơ chế tự bù phiên thiếu. Lỗi DNSE thiếu đúng phiên VN30 ngày 03/04/2025 và lệch khối lượng VN30 cho thấy dựa vào một nguồn duy nhất rất rủi ro vào ngày biến động mạnh. Nguyên tắc thứ ba là tách lỗi sang vùng cách ly kèm mã lỗi và sổ SHA-256 thay vì xóa ngầm, để giữ dấu vết kiểm toán. Nguyên tắc cuối là tổ chức tầng phân tích theo lược đồ hình sao 4 bảng chiều và 4 bảng sự kiện, tách bạch phần kỹ thuật dữ liệu với báo cáo BI và tránh nhân đôi dòng.
## 4.2. Hàm ý quản trị rủi ro phòng thủ và quy trình sử dụng trong phiên
### 4.2.1. Quy trình sử dụng bảng điều khiển trong một phiên giao dịch thực tế
Hệ thống chỉ phục vụ quản trị rủi ro phòng thủ, không đưa khuyến nghị đặt lệnh. Người dùng có thể theo dõi theo ba khung giờ bám sát phiên HOSE. Trước mở cửa (08:30–09:00), mở Trang 1 xem bối cảnh trễ một phiên gồm cờ áp lực vĩ mô (VIX, USD/VND, DXY) và tỷ lệ hấp thụ rủi ro 8 ngành ICB. Nếu có từ 2 cờ vĩ mô trở lên hoặc VIX từ 20, cần nâng cảnh giác trước ATO vì xác suất giảm sâu ≤ -2% tăng gấp 2,74 lần.
Trong phiên sáng (09:15–11:30), theo dõi điểm M2 (ưu tiên khung 5 phút để lọc nhiễu, đối chiếu khung 1 phút khi rung lắc mạnh) cùng Trang 2 về Basis VN30F1M − VN30, VPIN và 8 cổ phiếu đại diện. Khi đèn vàng bật kèm lý do BVC/VPIN hoặc Basis chiết khấu sâu, đội rủi ro nên rà sớm danh sách tài khoản ký quỹ sát ngưỡng. Vào phiên chiều (13:00–14:30), biến động Garman–Klass tăng cao và lực giải chấp thường dồn trước lúc thanh khoản gấp 15 lần ở ATC. Nếu đèn chuyển đỏ kèm khóa sàn ở nhóm nhạy ký quỹ và bất động sản, cần kích hoạt biện pháp phòng thủ sớm trước 14:30.
### 4.2.2. Diễn giải tình huống cảnh báo đúng, cảnh báo sai và hàm ý theo nhóm đối tượng
Khi vận hành thực tế, cần biết phân biệt cảnh báo đúng với báo động giả dựa trên kết quả Chương 3. Cảnh báo đúng như phiên 20/10/2025 thường có đèn đỏ nhờ cộng hưởng giữa vĩ mô T-1 căng thẳng và từ 2 đến ba chỉ báo nội phiên (VPIN, Garman–Klass, Basis, cờ khóa biên độ). Báo động giả (chiếm khoảng 4,86% thời lượng ngày thường ở mức vàng trở lên, 1,58% ở mức đỏ) hay bật ngắn khi VIX cao kéo sẵn nền điểm T-1, nên nhịp rung kỹ thuật nhẹ cũng đủ vượt ngưỡng 0,27. Để tránh phản ứng quá đà, hãy đọc kỹ chuỗi trigger_reason để xem cảnh báo chỉ do yếu tố hôm trước hay có xác nhận bán tháo trong phiên, kết hợp khung 5 phút làm lớp lọc thêm. Bảng 4.1 tóm tắt hành động cho ba nhóm đối tượng.
Bảng 4.1. Khung hành động quản trị rủi ro phòng thủ theo mức cảnh báo và nhóm đối tượng
| Mức cảnh báo | Bộ phận quản trị rủi ro tại công ty chứng khoán / Quỹ | Nhóm nghiên cứu & Giám sát | Nhà đầu tư cá nhân phòng thủ |
| --- | --- | --- | --- |
| GREEN (M2 < 0,27) | Vận hành hạn mức ký quỹ bình thường; theo dõi bối cảnh AR 8 ngành cuối phiên. | Ghi nhận trạng thái thanh khoản cơ sở làm mốc tham chiếu. | Duy trì kế hoạch phân bổ tài sản đã định; không cần điều chỉnh khẩn. |
| YELLOW (0,27 ≤ M2 < 0,35) | Chuyển sang giám sát cận cảnh khung 5m/1m; rà soát sớm tài khoản ký quỹ nhóm N2, N3. | Theo dõi độ tách giãn Basis và kiểm tra nguyên nhân từ Vĩ mô T-1 hay nội phiên. | Hạn chế mở mới vị thế sử dụng đòn bẩy cao; kiểm tra tỷ lệ an toàn tài khoản. |
| RED (M2 ≥ 0,35) | Kích hoạt quy trình cảnh báo sớm xử lý ký quỹ trước khi lan rộng khóa sàn ±7% và phiên ATC. | Đánh giá độ rộng lan truyền 8 ngành ICB, tỷ lệ khóa sàn và độ lệch quỹ ETF. | Ưu tiên bảo toàn thanh khoản, chủ động hạ đòn bẩy ký quỹ theo kỷ luật cá nhân. |
Nguồn: Đề xuất của tác giả gắn với kết quả thực nghiệm Chương 3.
## 4.3. Thiết kế bảng điều khiển, kiến trúc DAX và đối chiếu định vị sản phẩm
### 4.3.1. Kiến trúc kết nối Power Query, mô hình DAX và diễn giải bốn trang bảng điều khiển
Tầng hiển thị gồm bốn trang bảng điều khiển nền sáng, vừa dễ xem trên màn hình vừa rõ khi in ấn. Dữ liệu nối trực tiếp tới 8 bảng Parquet hình sao qua Power Query M và hơn 40 thước đo DAX trong bảng _Measures. Mô hình giữ chín quan hệ một–nhiều một chiều từ 4 bảng chiều sang 4 bảng sự kiện. Riêng hai cột ngày trễ macro_lag_date và sector_lag_date ở bảng mart_ews_1m cố ý không nối vào dim_date để tránh vòng lặp lọc và giữ nguyên quy tắc trễ một phiên. Các số liệu trọng yếu khớp 100% với bảng gốc mốc chốt dữ liệu (xem Hình 4.1, Hình 4.2, Hình 4.3 và Hình 4.4).
Trang 1 (Radar rủi ro tổng quan, Hình 4.1) đặt năm thẻ chỉ số đo lường hiệu quả cốt lõi (KPI) ở đầu: mức đèn và điểm M2 đỉnh, thời gian báo sớm E3, VIX phiên trước, tỷ lệ hấp thụ rủi ro 8 ngành và kiểm chứng DQ-08 đạt 0 vi phạm. Bên dưới là đồng hồ rủi ro, đường VN30 tô màu cảnh báo, bản đồ nhiệt 8 ngành ICB và nhật ký lý do từng phút. Trang 2 (Liên thị trường và vi cấu trúc, Hình 4.2) tập trung vào đồ thị tách giãn Basis 1 phút qua ba ngày sốc, bảng theo dõi 8 cổ phiếu, biểu đồ biến động bốn nhóm và hồ sơ thanh khoản chữ U của HOSE.
Trang 3 (Giải phẫu ba cú sốc và kiểm định cắt bỏ, Hình 4.3) trình bày ROC-AUC ngoài mẫu, so sánh khung 1 phút và 5 phút, bảng thời gian báo sớm và hộp phân tích khóa sàn ±7% ở E2. Trang 4 (Quản trị chất lượng DE và tăng tải, Hình 4.4) phục vụ kiểm toán kỹ thuật gồm 535.928 dòng sạch trên 41 dòng cách ly, tăng tốc S1 đến S4, đường cong 1x đến 10x, đối soát 9 cặp nguồn VCI–DNSE–VNDirect và ma trận 18/18 ca Pytest. Mười thước đo DAX đại diện được tổng hợp ở Bảng 4.2.
Bảng 4.2. Danh mục các thước đo DAX cốt lõi và bảng nguồn trong mô hình Power BI
| Tên thước đo DAX | Trang sử dụng | Bảng nguồn lược đồ sao | Ý nghĩa nghiệp vụ & Kiểm soát ngữ cảnh lọc |
| --- | --- | --- | --- |
| Current Risk Score M2 | Trang 1, 3 | mart_ews_1m | Điểm rủi ro M2 lớn nhất trong kỳ lọc trên thang [0, 1] |
| Current Alert Level | Trang 1 | mart_ews_1m | Phân loại GREEN / YELLOW / RED theo ngưỡng khóa E1 (0,27 / 0,35) |
| Alert Color HEX | Trang 1, 3 | mart_ews_1m | Mã màu điều kiện xanh, vàng, đỏ đồng bộ toàn bộ thẻ KPI |
| Top Trigger Reason | Trang 1 | mart_ews_1m | Truy xuất chuỗi giải trình trigger_reason tại mốc điểm M2 đỉnh |
| DQ-08 Leakage Violations | Trang 1, 4 | mart_ews_1m | Đếm số dòng có macro_lag_date ≥ trade_date (xác nhận = 0) |
| Avg Intraday Basis (bps) | Trang 2 | mart_microstructure_1m | Trung bình chênh lệch VN30F1M − VN30 theo phút và kỳ sự kiện |
| Market VPIN Rolling | Trang 1, 2 | mart_microstructure_1m | Chỉ số dòng lệnh độc hại cuốn chiếu 50 nến trên toàn rổ giám sát |
| Zero Range Bar Pct | Trang 2 | mart_microstructure_1m | Tỷ lệ nến khóa biên độ H = L phản ánh trạng thái khóa sàn ±7% |
| OOS ROC-AUC M2 | Trang 3 | ablation_study_summary | Hiển thị ROC-AUC ngoài mẫu E2+E3 (0,6737) đối chứng mô hình cơ sở |
| Scaling Speedup 10x | Trang 4 | benchmark_de_scaling | Hệ số tăng tốc DuckDB so với Pandas ở tải 4,35 triệu dòng (119,06x) |
Nguồn: Từ điển công thức DAX (PowerBI_DAX_Dictionary.md).

Hình 4.1. Bảng điều khiển Trang 1 — Radar rủi ro tổng quan, nến VN30 và nhật ký giải thích
Nguồn: Sản phẩm trực quan hóa của tác giả từ mart_ews_1m và mart_microstructure_1m.

Hình 4.2. Bảng điều khiển Trang 2 — Liên thị trường Basis 1m, bảng điện tử 8 mã và hồ sơ HOSE
Nguồn: Sản phẩm trực quan hóa của tác giả từ mart_microstructure_1m.

Hình 4.3. Bảng điều khiển Trang 3 — Giải phẫu ba cú sốc, kiểm định cắt bỏ và độ nhạy 1 phút so với 5 phút
Nguồn: Sản phẩm trực quan hóa của tác giả từ bộ dữ liệu chốt mốc chốt dữ liệu.

Hình 4.4. Bảng điều khiển Trang 4 — Quản trị chất lượng DE, đối soát đa nguồn và tăng tải 10x
Nguồn: Sản phẩm trực quan hóa của tác giả từ kết quả đo hiệu năng DE và đối soát.
### 4.3.2. Đối chiếu định vị sau triển khai với giải pháp thương mại
Đối chiếu sau triển khai ở Bảng 4.3 cho thấy hệ thống không thay thế bảng giá hay dữ liệu báo cáo tài chính của các nền tảng thương mại. Thay vào đó, công cụ bổ sung đúng phần đang thiếu: kho dữ liệu mở có đối soát đa nguồn, chi phí bằng 0 và cảnh báo thanh khoản cấp phút dễ giải thích.
Bảng 4.3. Đối chiếu định vị sau triển khai giữa hệ thống nghiên cứu và giải pháp thương mại
| Trục so sánh | Kết quả kiểm chứng của hệ thống | Giá trị bổ sung so với sản phẩm thương mại |
| --- | --- | --- |
| Chi phí & Mở rộng | 0 đồng bản quyền; 4,35M dòng xử lý trong 0,21s với 45,5 MB RAM. | Giảm đáng kể rào cản chi phí so với gói định chế (~400 USD/tháng). |
| Chất lượng dữ liệu | Đối soát 9 cặp nguồn; tự bổ khuyết VN30 03/04/2025; lệch dòng = 0. | Khắc phục rủi ro thiếu dữ liệu ngầm ở các nền tảng đơn nguồn đóng kín. |
| Cảnh báo rủi ro | ROC-AUC ngoài mẫu 0,674; giảm 49% FAR; báo sớm 197 phút ở E3. | Minh bạch nguyên nhân từng phút và có kiểm định chống rò rỉ ngoài mẫu. |
| Tích hợp nội bộ | 8 bảng Parquet ZSTD (28,1 MB), SQL DuckDB và hơn 40 công thức DAX. | Dễ triển khai tại chỗ kết nối dữ liệu ký quỹ nội bộ mà không lộ ra ngoài. |
Nguồn: Tổng hợp đánh giá sau triển khai của tác giả.
## 4.4. Điều kiện triển khai, hạn chế thực tế và hướng phát triển
### 4.4.1. Điều kiện hạ tầng, tổ chức gói sản phẩm và quy trình tái lập
Hệ thống chạy mượt trên máy tính Windows 10 hoặc 11 bản 64-bit phổ thông, RAM từ 8 GB, ổ trống tối thiểu 2 GB, Python 3.11 trở lên, kèm DuckDB, PyArrow, Pandas, SciPy, Scikit-learn, Pytest và Power BI Desktop. Mã nguồn và sản phẩm xếp gọn trong năm thư mục độc lập (Bảng 4.4). Với 61 tệp nguồn đóng băng trong data/raw/ và mã băm SHA-256 của 36 tệp mốc chốt dữ liệu, ai cũng có thể chạy lại trọn vẹn từ ingest đến pytest ngoại tuyến để đối chiếu số liệu.
Bảng 4.4. Cấu trúc năm thư mục sản phẩm và gói minh chứng tái lập nộp hội đồng
| Thư mục gốc | Thành phần chính bên trong | Minh chứng kiểm định & Tái lập |
| --- | --- | --- |
| 01. Tài liệu và Thiết kế | Tổng quan dự án, BRD, từ điển dữ liệu, sơ đồ kiến trúc & ERD | Cơ sở đối chiếu yêu cầu nghiệp vụ và lược đồ hình sao |
| 02. Pipeline ETL | pipeline_config.yaml, src/, main.py, data/{raw,staging,quarantine,mart} | 61 tệp thô SHA-256, etl_manifest.duckdb và 8 bảng Parquet |
| 03. Kiểm thử và Đối soát | Test_Cases_Matrix.md, truy vấn SQL kiểm tra, 3 bộ Pytest | 18/18 ca kiểm thử PASS gồm tiêm lỗi 6 dòng và chống rò rỉ |
| 04. Phân tích và bảng điều khiển | PowerQuery_Load_All_Tables.pq, giao diện JSON, từ điển DAX, 4 ảnh bảng điều khiển | Kết nối trực tiếp Parquet lược đồ sao và bản HTML tương tác |
| 05. Benchmark và Báo cáo | Báo cáo từng tuần, gói mốc chốt dữ liệu 36 tệp, toàn văn khóa luận | FREEZE_MANIFEST_SHA256.csv và BANG_SO_LIEU_CHOT_KLTN_FREEZE.md |
Nguồn: Cấu trúc kho sản phẩm của khóa luận.
### 4.4.2. Hạn chế thực tế và hướng phát triển tiếp theo
Khi đưa vào thực tế, nghiên cứu vẫn còn bốn hạn chế cần lưu ý. Đầu tiên là dữ liệu chỉ có nến OHLCV 1 phút công khai, thiếu sổ lệnh chờ cấp hai nên chưa thấy dư bán giá sàn khi khóa sàn ±7% chiều 03/04/2025. Thứ hai là hệ thống mới chạy theo lô đóng băng. Muốn chạy trực tuyến trong phiên cần xử lý thêm độ trễ WebSocket, mất gói tin, nến chưa đóng cửa và đồng bộ giờ giữa phái sinh với cơ sở. Thứ ba là kỷ luật chia nối tiếp khiến tập hiệu chuẩn chỉ có một cú sốc E1, hạn chế tối ưu ngưỡng cho nhiều kiểu sốc. Cuối cùng là tỷ lệ hấp thụ rủi ro 60 phiên biến đổi chậm nên chưa vào trực tiếp trọng số cấp phút.
Từ hệ thống hiện có, có thể mở rộng theo bốn hướng. Một là mở rộng từ 11 mã lên toàn rổ VN100 hoặc toàn sàn HOSE và HNX, thêm giao dịch khối ngoại, tự doanh và hợp đồng VN30F2M. Hai là nâng cấp sang luồng thời gian thực qua WebSocket, thêm bộ đệm sự kiện và cảnh báo tự động qua ứng dụng nhắn tin nội bộ. Ba là thử nghiệm các mô hình xác suất như hồi quy Logistic, LightGBM hoặc Markov ẩn chuyển chế độ khi có thêm nhiều cú sốc và dữ liệu sổ lệnh cấp hai. Bốn là triển khai nội bộ trong công ty chứng khoán để gắn trạng thái đèn cảnh báo với danh mục ký quỹ mà vẫn bảo mật dữ liệu khách hàng.

# TIỂU KẾT CHƯƠNG 4
Chương 4 đã chuyển kết quả kỹ thuật và định lượng thành hàm ý cụ thể cho hạ tầng dữ liệu lẫn quản trị rủi ro phòng thủ trên thị trường chứng khoán Việt Nam. Bốn nguyên tắc gồm Parquet kết hợp DuckDB, đối soát đa nguồn có dự phòng, vùng cách ly kèm SHA-256 và lược đồ hình sao giúp các đơn vị vừa và nhỏ triển khai với chi phí thấp.
Về nghiệp vụ, chương đề xuất cách xem bảng điều khiển theo ba khung giờ HOSE, cách tách cảnh báo đúng khỏi báo động giả bằng chuỗi giải trình và khung 5 phút, cùng hành động phòng thủ cho ba nhóm người dùng. Kết nối Power Query động, mười thước đo DAX và bốn trang báo cáo nền sáng cho thấy hệ thống bổ sung tốt khoảng trống về hạ tầng rủi ro mở.
Chương 4 cũng nêu rõ cấu hình máy, năm thư mục bàn giao chạy lại ngoại tuyến, bốn hạn chế khi lên thời gian thực và bốn hướng mở rộng. Những nội dung này khép lại phần chính trước khi vào Kết luận.
# KẾT LUẬN
Khóa luận đã giải quyết bài toán giám sát và cảnh báo sớm rủi ro thanh khoản trên Thị trường Chứng khoán Việt Nam bằng cách kết hợp Kỹ thuật dữ liệu và Tài chính định lượng. Thay vì dừng ở thống kê cuối ngày hay mô hình rời rạc thiếu kiểm soát rò rỉ dữ liệu, đề tài xây dựng trọn vẹn một quy trình khép kín: tải và đóng băng dữ liệu bốn tầng, chuẩn hóa đối soát đa nguồn, lưu lược đồ hình sao hướng cột, cảnh báo sớm ba mức dễ giải thích và trực quan hóa bốn trang bảng điều khiển. Thực nghiệm giai đoạn 2023–2025 qua ba cú sốc đã trả lời đầy đủ ba câu hỏi nghiên cứu.
Ở câu hỏi thứ nhất, kiến trúc hồ dữ liệu cục bộ ba tầng (Python, DuckDB và Apache Parquet nén ZSTD) đáp ứng tốt khung DAMA-DMBOK. Hệ thống đóng băng 61 tệp nguồn kèm SHA-256 từ VCI, DNSE, VNDirect và Yahoo Finance, nạp sạch 535.928 dòng và cách ly 41 dòng lỗi (sai lệch bảo toàn bằng 0). Chạy lại gia tăng hoàn toàn lũy đẳng, phiên VN30 thiếu ngày 03/04/2025 được tự bù từ nguồn đối soát. Toàn bộ 18/18 ca kiểm thử đều đạt, gồm cả tiêm lỗi 6 mẫu và kiểm thử hồi quy chống rò rỉ dữ liệu. Về tốc độ, DuckDB nhanh hơn 24,59 lần so với Pandas đọc CSV ở tải 1x và giảm 82,4% dung lượng đĩa. Khi tăng tải 10 lần lên 4,35 triệu dòng, tốc độ nhanh hơn 119,06 lần còn RAM OS RSS thấp hơn 60 lần.
Ở câu hỏi thứ hai, phân tích thực nghiệm và kiểm định phi tham số làm rõ cơ chế lan truyền căng thẳng trên thị trường chứng khoán Việt Nam. Tại Tầng 1, áp lực vĩ mô trễ một phiên nâng xác suất phiên giảm sâu ≤ -2% ngày kế tiếp lên gấp 2,74 lần và đều đã bật cảnh báo trước mở cửa cả ba ngày sốc. Tại Tầng 3, tỷ lệ hấp thụ rủi ro 8 ngành ICB duy trì vùng đồng pha cao từ 0,738 đến 0,819 kèm 7 đến 8 ngành giảm sâu; Bất động sản, Nguyên vật liệu và Tài chính nhạy cảm nhất. Tại Tầng 4 khung 1 phút, Basis VN30F1M − VN30 giãn tới 23,17 điểm, khối lượng phái sinh tăng 1,15 đến 1,45 lần, Amihud phân hóa rõ giữa bốn nhóm cổ phiếu và giá trị giao dịch dồn gấp 15 lần vào phiên ATC.
Ở câu hỏi thứ ba, kiểm định cắt bỏ từng phần trên 25.970 phút ngoài mẫu năm 2025 chứng minh việc ghép vĩ mô trễ một phiên với vi cấu trúc 1 phút giúp cải thiện rõ mô hình M2. Dưới kỷ luật 0 vi phạm DQ-08, cách ly 5 phiên hậu chấn và khóa tham số từ E1, M2 đạt ROC-AUC ngoài mẫu cao nhất 0,6737 (so với 0,6280 của M1 và 0,5979 của VaR lịch sử). Tỷ lệ báo động giả vàng trở lên giảm gần một nửa so với M1, từ 9,54% xuống 4,86%. Trong cú sốc giải chấp ngày 20/10/2025, M2 bật mức đỏ sớm 197 phút trước mốc VN30 thủng -2,0%. Ngoài ra, chuyển sang khung 5 phút giúp lọc nhiễu tốt, nâng PR-AUC ngoài mẫu của M2 từ 0,1608 lên 0,1895 và kéo NSR từ 0,404 xuống 0,319.
Về ý nghĩa thực tiễn, khóa luận cho thấy một hạ tầng mở chi phí bằng 0 nếu kiểm soát chặt chất lượng, đối soát đa nguồn và chống rò rỉ dữ liệu vẫn phục vụ tốt giám sát rủi ro thanh khoản. Bốn trang bảng điều khiển nền sáng nối trực tiếp 8 bảng Parquet qua DAX, kèm quy trình theo dõi ba khung giờ HOSE, là công cụ tham chiếu thiết thực cho đội quản trị rủi ro, nhóm nghiên cứu và nhà đầu tư phòng thủ.
Nghiên cứu vẫn có những giới hạn cần đọc thận trọng. Thiếu sổ lệnh chờ cấp hai khiến mô hình không duy trì được cảnh báo khi cổ phiếu khóa sàn cứng ±7% như chiều 03/04/2025. Với cú sốc chính sách qua đêm gây nhảy gap mở cửa, nến nội phiên cũng không thể báo trước trong phiên. Ngoài ra, tập hiệu chuẩn chỉ có một cú sốc, tỷ lệ hấp thụ rủi ro 60 phiên biến đổi chậm nên chưa góp vào trọng số phút, và hệ thống hiện mới chạy theo lô đóng băng.
Trên nền tảng mã nguồn mở đã bàn giao, hệ thống có thể mở rộng lên toàn rổ VN100 hoặc sàn HOSE, bổ sung sổ lệnh cấp hai và giao dịch khối ngoại. Nâng cấp sang xử lý luồng qua WebSocket và thử nghiệm mô hình chuyển chế độ xác suất khi có thêm cú sốc sẽ đưa công cụ tiến gần hơn tới vận hành thực tế trên thị trường tài chính Việt Nam.
# TÀI LIỆU THAM KHẢO
[1] Quốc hội nước Cộng hòa Xã hội Chủ nghĩa Việt Nam. (2019). Luật Chứng khoán số 54/2019/QH14. Hà Nội, Việt Nam: Nhà xuất bản Chính trị Quốc gia Sự thật.
[2] Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh (HOSE). (2024). Quy chế niêm yết và giao dịch chứng khoán niêm yết; Quy tắc xây dựng Bộ chỉ số VN-Index và các chỉ số ngành ICB. Truy cập từ trang web: https://www.hsx.vn
[3] Ủy ban Chứng khoán Nhà nước. (2025). Báo cáo thường niên và tổng quan thị trường chứng khoán Việt Nam giai đoạn 2023–2025. Hà Nội, Việt Nam: Bộ Tài chính.
[4] Amihud, Y. (2002). Illiquidity and stock returns: Cross-section and time-series effects. Journal of Financial Markets, 5(1), 31–56. https://doi.org/10.1016/S1386-4181(01)00024-6
[5] Armbrust, M., Ghodsi, A., Xin, R., & Zaharia, M. (2021). Lakehouse: A new generation of open platforms that unify data warehousing and advanced analytics. Proceedings of CIDR 2021.
[6] Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. The Review of Financial Studies, 22(6), 2201–2238. https://doi.org/10.1093/rfs/hhn098
[7] Chen, N. F., Roll, R., & Ross, S. A. (1986). Economic forces and the stock market. Journal of Business, 59(3), 383–403.
[8] Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. Quantitative Finance, 1(2), 223–236. https://doi.org/10.1080/713665670
[9] DAMA International. (2017). DAMA-DMBOK: Data management body of knowledge (2nd ed.). Basking Ridge, NJ: Technics Publications.
[10] Easley, D., López de Prado, M. M., & O’Hara, M. (2012). Flow toxicity and liquidity in a high-frequency world. The Review of Financial Studies, 25(5), 1457–1493. https://doi.org/10.1093/rfs/hhs053
[11] Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica, 50(4), 987–1007.
[12] Forbes, K. J., & Rigobon, R. (2002). No contagion, only interdependence: Measuring stock market comovements. The Journal of Finance, 57(5), 2223–2261.
[13] Garman, M. B., & Klass, M. J. (1980). On the estimation of security price volatilities from historical data. Journal of Business, 53(1), 67–78.
[14] Hasbrouck, J. (1995). One security, many markets: Determining the contributions to price discovery. The Journal of Finance, 50(4), 1175–1199.
[15] Kaminsky, G., Lizondo, S., & Reinhart, C. M. (1998). Leading indicators of currency crises. IMF Staff Papers, 45(1), 1–48.
[16] Karpoff, J. M. (1987). The relation between price changes and trading volume: A survey. Journal of Financial and Quantitative Analysis, 22(1), 109–126.
[17] Kim, K. A., & Rhee, S. G. (1997). Price limit performance: Evidence from the Tokyo Stock Exchange. The Journal of Finance, 52(2), 885–901.
[18] Kimball, R., & Ross, M. (2013). The data warehouse toolkit: The definitive guide to dimensional modeling (3rd ed.). Indianapolis, IN: John Wiley & Sons.
[19] Kritzman, M., Li, Y., Page, S., & Rigobon, R. (2011). Principal components as a measure of systemic risk. The Journal of Portfolio Management, 37(4), 112–126. https://doi.org/10.3905/jpm.2011.37.4.112
[20] Kupiec, P. H. (1995). Techniques for verifying the accuracy of risk measurement models. The Journal of Derivatives, 3(2), 73–84.
[21] Longin, F., & Solnik, B. (2001). Extreme correlation of international equity markets. The Journal of Finance, 56(2), 649–676.
[22] López de Prado, M. (2018). Advances in financial machine learning. Hoboken, NJ: John Wiley & Sons.
[23] Raasveldt, M., & Mühleisen, H. (2019). DuckDB: An embeddable analytical database. Proceedings of SIGMOD ’19, 1981–1984. https://doi.org/10.1145/3299869.3320212
[24] Rey, H. (2015). Dilemma not trilemma: The global financial cycle and monetary policy independence (NBER Working Paper No. 21162). National Bureau of Economic Research.
[25] Wood, R. A., McInish, T. H., & Ord, J. K. (1985). An investigation of transactions data for NYSE stocks. The Journal of Finance, 40(3), 723–739.
[26] Zhang, L., Mykland, P. A., & Aït-Sahalia, Y. (2005). A tale of two time scales: Determining integrated volatility with noisy high-frequency data. Journal of the American Statistical Association, 100(472), 1394–1411.
# PHỤ LỤC
## Phụ lục A. Ma trận 18 ca kiểm thử tự động và kiểm soát chống rò rỉ dữ liệu
Bảng A.1 tóm tắt 18 ca kiểm thử tự động bằng Pytest bao phủ chất lượng dữ liệu, toàn vẹn lược đồ hình sao, kiểm thử hồi quy chống rò rỉ dữ liệu và đối khớp kết quả đo hiệu năng kỹ thuật dữ liệu.
Bảng A.1. Ma trận 18 ca kiểm thử tự động của hệ thống
| Mã ca | Nhóm kiểm thử | Kịch bản kiểm tra & Điều kiện nghiệm thu | Kết quả |
| --- | --- | --- | --- |
| TC-01 | Cấu hình YAML | Tải & kiểm tra pipeline_config.yaml (4 tầng, 8 ngành, 11 mã 1m, 3 sự kiện) | PASS |
| TC-02..06 | DQ-01..DQ-05 | Kiểm tra rỗng, giá/khối lượng âm, lệch OHLC, trùng khóa, ngoài phiên | PASS |
| TC-07 | DQ-06 Đơn vị giá | Chuẩn hóa đơn vị DNSE/VNDirect (×1.000) khớp với VCI (đồng VND) | PASS |
| TC-08 | DQ-07 Đối soát | Đối soát 9 cặp nguồn VCI–DNSE (1m) & DNSE–VNDirect (1D) vào DuckDB | PASS |
| TC-09..10 | Lũy đẳng & Khôi phục | Chạy lại gia tăng bỏ qua 60/60 tệp (delta = 0); khôi phục theo ngày | PASS |
| TC-11 | DQ-08 Chống rò rỉ | Cưỡng chế macro_lag_date < trade_date & sector_lag_date < trade_date (0 lỗi) | PASS |
| TC-12 | Bảo toàn dòng | Tổng thô = Tổng sạch + Tổng cách ly (535.969 = 535.928 + 41; lệch 0) | PASS |
| TC-13 | Lược đồ hình sao | Nối mart_microstructure_1m & mart_ews_1m với các bảng Chiều không nhân dòng | PASS |
| TC-14 | Cách ly 5 phiên | Xác minh đúng 5 phiên hậu chấn liền sau ngày sốc mỗi sự kiện được tách riêng | PASS |
| TC-15 | Hồi quy chống rò rỉ | Làm nhiễu toàn bộ E2 & E3 không làm thay đổi bộ trọng số hiệu chuẩn E1 | PASS |
| TC-16 | Giải thích EWS | Miền điểm [0, 1]; mọi cảnh báo YELLOW/RED đều có chuỗi giải trình | PASS |
| TC-17 | Tiêm lỗi có nhãn | Tiêm đồng thời 6 dòng lỗi có nhãn đủ 5 nhóm DQ-01..DQ-05 → tách đúng 6/6 | PASS |
| TC-18 | Hiệu năng & Tăng tải | Khớp kết quả DuckDB vs Pandas trên S1–S4 và 4 mức tăng tải 1x → 10x | PASS |
Nguồn: Tổng hợp từ 03. Kiểm thử và Đối soát/01. Test Cases/Test_Cases_Matrix.md.
## Phụ lục B. Thống kê bổ sung Tầng 2, 10 phiên sụt giảm sâu nhất và Kiểm định phi tham số
Bảng B.1 tổng hợp các đặc trưng phân phối lợi suất[8] của 7 chuỗi Tầng 2 giai đoạn 2023–2025; Bảng B.2 liệt kê 10 phiên giảm sâu nhất của VN-Index; và Bảng B.3 trình bày kết quả kiểm định phi tham số Mann–Whitney U và Kruskal–Wallis trên tập ngoài mẫu gồm Sự kiện 2 và Sự kiện 3.
Bảng B.1. Đặc trưng phân phối lợi suất và rủi ro đuôi của 7 chuỗi Tầng 2 (2023–2025)
| Mã chuỗi | Số phiên | Vol năm | Độ lệch | Độ nhọn dư | VaR 95% | Max DD | Ngày ≤ -2% |
| --- | --- | --- | --- | --- | --- | --- | --- |
| VNINDEX | 746 | 17,41% | -1,058 | 7,97 | -1,63% | -18,11% | 24 |
| VN30 | 748 | 18,43% | -0,796 | 6,58 | -1,69% | -17,51% | 30 |
| VN30F1M | 748 | 18,98% | -0,792 | 6,59 | -1,77% | -17,68% | 29 |
| E1VFVN30 | 748 | 17,14% | -0,756 | 8,13 | -1,63% | -16,02% | 21 |
| HNX | 747 | 18,53% | -1,066 | 10,07 | -1,64% | -24,87% | 28 |
| HNX30 | 746 | 28,10% | -1,119 | 7,81 | -2,37% | -33,70% | 54 |
| UPCOM | 542 | 15,45% | 0,011 | 39,43 | -0,99% | -16,10% | 8 |
Nguồn: Kết quả phân tích khám phá dữ liệu (EDA) Tầng 2 (eda_layer2_stylized_facts.csv).
Bảng B.2. 10 phiên sụt giảm sâu nhất của VN-Index giai đoạn 2023–2025
| Ngày giao dịch | VN-Index | VN30 | Basis (điểm) | Basis (bps) | Lệch ETF (bps) | Vol VNI | Vol F1M |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 03/04/2025 | -6,68% | -6,81% | -7,58 | -59,1 | -14,9 | 1,95x | 1,90x |
| 08/04/2025 | -6,43% | -6,48% | -19,01 | -158,8 | -50,4 | 1,16x | 2,03x |
| 20/10/2025 | -5,47% | -5,38% | -9,86 | -52,7 | 279,7 | 1,67x | 1,24x |
| 15/04/2024 | -4,70% | -4,42% | 8,40 | 68,4 | 270,5 | 1,42x | 1,35x |
| 18/08/2023 | -4,50% | -4,63% | -2,10 | -17,6 | -31,4 | 1,58x | 1,61x |
| 26/10/2023 | -4,19% | -4,34% | -4,95 | -46,5 | 73,2 | 1,82x | 1,75x |
| 29/07/2025 | -4,11% | -4,38% | -0,29 | -1,8 | 135,4 | 2,10x | 1,71x |
| 05/08/2024 | -3,92% | -3,82% | 0,89 | 7,2 | 112,9 | 1,44x | 1,74x |
| 09/04/2025 | -3,40% | -2,41% | 9,32 | 79,8 | 178,2 | 1,61x | 2,94x |
| 25/09/2023 | -3,34% | -3,15% | 2,56 | 22,1 | 247,6 | 1,05x | 1,04x |
Nguồn: Kết quả EDA Tầng 2 (eda_layer2_top10_crashes.csv).
Bảng B.3. Kết quả kiểm định phi tham số trên tập ngoài mẫu (E2+E3)
| Kiểm định | Giả thuyết kiểm chứng ngoài mẫu E2+E3 | Trung vị N1 | Trung vị N2 | p-value | Kết luận |
| --- | --- | --- | --- | --- | --- |
| Mann-Whitney U (greater) | M2 (4 tầng) — Stress vs Normal (OOS) | 0,1469 | 0,0901 | 4,01e-162 | Có ý nghĩa (p<1%) |
| Mann-Whitney U (greater) | M1 (Chỉ 1m) — Stress vs Normal (OOS) | 0,0830 | 0,0545 | 4,37e-93 | Có ý nghĩa (p<1%) |
| Mann-Whitney U (greater) | Baseline (VaR/Vol) — Stress vs Normal (OOS) | 0,3286 | 0,2528 | 3,33e-52 | Có ý nghĩa (p<1%) |
| Kruskal-Wallis H | Biên độ Basis (bps) theo 3 mức GREEN / YELLOW / RED (OOS) | 18,5480 | 30,5951 | 2,82e-59 | Có ý nghĩa (p<1%) |
| Kruskal-Wallis H | VPIN thị trường theo 3 mức GREEN / YELLOW / RED (OOS) | 0,4420 | 0,5519 | 4,42e-260 | Có ý nghĩa (p<1%) |
| Kruskal-Wallis H | Biến động GK (bps) theo 3 mức GREEN / YELLOW / RED (OOS) | 6,4537 | 10,8766 | 9,71e-70 | Có ý nghĩa (p<1%) |
| Kruskal-Wallis H | Lợi suất VN30 (%) theo 3 mức GREEN / YELLOW / RED (OOS) | 0,0916 | -0,4943 | 1,39e-84 | Có ý nghĩa (p<1%) |
Nguồn: Kết quả kiểm định phi tham số (nonparametric_tests.csv).
## Phụ lục C. Hướng dẫn tái lập đường ống dữ liệu và trích lục minh chứng SHA-256
Chuỗi lệnh dưới đây tái lập ngoại tuyến toàn bộ đường ống từ data/raw/ đến 8 bảng lược đồ hình sao Parquet, báo cáo kiểm định cắt bỏ từng phần, đo hiệu năng 1x đến 10x và 18 ca kiểm thử Pytest trong thư mục 02. Pipeline ETL/; Bảng C.1 trích lục 10 trên 61 tệp nguồn đại diện đủ bốn tầng kèm mã băm SHA-256:
| python main.py ingest --layer all --mode full # Nap 535.928 dong sach python main.py ingest --layer all --mode incremental # Luy dang (delta=0) python main.py reconcile # Doi soat 9 cap nguon python main.py mart # Sinh 4 Dim + 3 Fact python main.py analyze # Sinh mart_ews_1m python main.py bench --repeats 3 # Do hieu nang 1x->10x pytest -v "../03. Kiểm thử và Đối soát/03. Pytest suites" # 18/18 PASS |
| --- |

Bảng C.1. Trích lục minh chứng nguồn dữ liệu thực tế và mã băm SHA-256 (10/61 tệp)
| Tầng dữ liệu | Nguồn | Mã tài sản | Dòng thô | Dòng sạch | Mã băm SHA-256 (rút gọn) |
| --- | --- | --- | --- | --- | --- |
| macro | YAHOO | DXY | 754 | 754 | 336592438d916dfa... |
| macro | YAHOO | USDVND | 779 | 739 | bbc0b6aa9afe1a2b... |
| market | DNSE | E1VFVN30 | 748 | 748 | ed66054a29f7bf7d... |
| market | DNSE | HNX | 747 | 747 | f2b55b7445ed9242... |
| market | DNSE | HNX30 | 746 | 746 | dcba1825100aa54a... |
| sector | VCI | VNCONS | 747 | 747 | 7fe52abc20de3fb0... |
| sector | VCI | VNENE | 747 | 747 | 7c3aa9d936cd50a1... |
| microstructure_1m | DNSE | VN30 | 13.986 | 13.986 | b36e5f5de543f7b4... |
| microstructure_1m | DNSE | VN30F1M | 14.336 | 14.336 | 1077d6367b04435d... |
| microstructure_1m | VCI | E1VFVN30 | 7.022 | 7.022 | a00a69548a8e4013... |
Nguồn: Trích xuất trực tiếp từ etl_manifest_source_proof.csv (đủ 61 tệp trong hồ sơ nộp).