<!-- converted from DCDK _KLTN_Nguyễn Hữu Đăng.docx -->

ĐỀ CƯƠNG DỰ KIẾN KHÓA LUẬN TỐT NGHIỆP
CHUYÊN NGÀNH: PHÂN TÍCH DỮ LIỆU TRONG KINH TẾ VÀ KINH DOANH
“XÂY DỰNG HỆ THỐNG DỮ LIỆU ĐA PHÂN KHÚC VÀ HỆ THỐNG CẢNH BÁO SỚM RỦI RO CĂNG THẲNG THANH KHOẢN TRÊN THỊ TRƯỜNG CHỨNG KHOÁN VIỆT NAM”
Sinh viên thực hiện: Nguyễn Hữu Đăng
Mã sinh viên: 7143112084          Lớp: PTDL14
Giảng viên hướng dẫn: ThS. Nguyễn Sĩ Thiệu
Hà Nội, năm 2026
PHẦN I. MỞ ĐẦU
1. Lý do chọn đề tài
Thị trường chứng khoán (TTCK) Việt Nam vận hành hợp pháp và minh bạch dưới sự quản lý của Ủy ban Chứng khoán Nhà nước (UBCKNN), bao gồm các phân khúc liên thông chặt chẽ gồm thị trường cổ phiếu cơ sở (HOSE, HNX, UPCoM), thị trường chứng khoán phái sinh (hợp đồng tương lai chỉ số VN30 trên HNX) và thị trường chứng chỉ quỹ ETF. Tuy nhiên, cấu trúc thanh khoản của TTCK Việt Nam tồn tại hai đặc thù tạo ra độ nhạy rủi ro hệ thống rất lớn: thứ nhất, nhà đầu tư cá nhân trong nước chiếm trên 90% tổng giá trị giao dịch khớp lệnh trên sàn HOSE trong giai đoạn 2024–2025, khiến phản ứng tâm lý bầy đàn dễ bị khuếch đại khi xuất hiện tin xấu; thứ hai, quy mô đòn bẩy tài chính gia tăng lên mức kỷ lục lịch sử — tổng dư nợ cho vay tại các công ty chứng khoán vượt mốc 380.000 tỷ đồng vào cuối quý III/2025 và ước đạt 406.000 tỷ đồng vào cuối năm 2025 (trong đó dư nợ ký quỹ thuần xấp xỉ 395.000 tỷ đồng, tương đương 105%–120% vốn chủ sở hữu toàn ngành). Theo lý thuyết vòng xoáy thanh khoản thị trường – thanh khoản tài trợ (Brunnermeier & Pedersen, 2009) và lý thuyết trì hoãn khám phá giá dưới cơ chế biên độ giá (Kim & Rhee, 1997), khi xuất hiện cú sốc vĩ mô hoặc áp lực giải chấp ký quỹ (call margin) dưới biên độ ±7% của HOSE, cổ phiếu cơ sở nhanh chóng rơi vào trạng thái nằm sàn “trắng bên mua”, gây đứt gãy thanh khoản dây chuyền nếu người quản trị rủi ro chỉ quan sát dữ liệu cuối ngày.
Thực tiễn vận hành trong giai đoạn 2024–2025 cho thấy các cú sụt giảm cực đoan của VN-Index (như phiên 15/04/2024 giảm 4,70%, phiên 03/04/2025 giảm 6,68% và phiên 20/10/2025 giảm 5,47% với hơn 100 mã giảm kịch sàn) đều gắn liền với sự cộng hưởng từ bối cảnh vĩ mô (tỷ giá USD/VND, sức mạnh đồng USD, biến động toàn cầu VIX), sự đồng pha suy yếu trên diện rộng giữa các nhóm ngành kinh tế và các tín hiệu căng thẳng vi cấu trúc xuất hiện sớm theo từng phút (chênh lệch giá phái sinh – cơ sở Basis giật tách giãn mạnh, khối lượng hợp đồng tương lai VN30F1M tăng vọt gấp 2,1–2,6 lần ngày bình thường và áp lực bán chủ động tích tụ). Dù thị trường hiện có nhiều nền tảng thương mại trả phí (như FireAnt Pro/Cao cấp 3,83–5,75 triệu đồng/năm, Fialda FData 1,62–3,5 triệu đồng/năm hay nền tảng định chế FiinPro-X từ khoảng 400 USD/tháng), khảo sát thực tế cho thấy vẫn tồn tại ba khoảng trống lớn: (1) dữ liệu đa phân khúc (vĩ mô, thị trường chung, ngành, cơ sở, phái sinh, ETF) phân tán và bất đồng nhất giữa các nhà cung cấp — kiểm thử thực tế giữa nguồn VCI và DNSE ghi nhận chênh lệch đơn vị giá 1.000 lần ở cổ phiếu, khác biệt chuẩn thời gian và sai lệch khối lượng ở ~1,24% số nến 1 phút của VN30F1M; (2) các gói đại chúng giới hạn chiều sâu lịch sử intraday phái sinh (3–12 tháng trên FireAnt), cảnh báo chủ yếu dựa trên ngưỡng tĩnh tự đặt và đóng kín kho dữ liệu; và (3) thiếu một bộ máy cảnh báo sớm dạng “hộp trắng” giải thích được, có cơ sở lý thuyết chặt chẽ và được kiểm định chống rò rỉ dữ liệu nối tiếp qua nhiều cú sốc độc lập.
Từ khoảng trống thực tiễn và học thuật đó, đề tài “Xây dựng hệ thống dữ liệu đa phân khúc và hệ thống cảnh báo sớm rủi ro căng thẳng thanh khoản trên thị trường chứng khoán Việt Nam” được thực hiện nhằm giải quyết bài toán kép: (1) xây dựng hạ tầng Lakehouse cục bộ tích hợp, chuẩn hóa và đối soát chéo 4 tầng dữ liệu hợp pháp của TTCK Việt Nam (Vĩ mô – Thị trường chung – Ngành ICB – Vi cấu trúc 1 phút); và (2) thiết kế, kiểm chứng hệ thống cảnh báo sớm rủi ro căng thẳng thanh khoản theo ba mức độ (Xanh – Bình thường, Vàng – Cảnh báo sớm, Đỏ – Rủi ro cao) dựa trên các khung lý thuyết kinh điển, tuân thủ nghiêm ngặt quy trình chống rò rỉ dữ liệu và có đối chứng định lượng với mô hình cơ sở (Baseline). Đầu ra của hệ thống phục vụ trực tiếp công tác giám sát ổn định thị trường và quản trị rủi ro phòng thủ cho bộ phận quản trị rủi ro/phân tích dữ liệu tại CTCK – quỹ quy mô vừa và nhỏ, nhóm nghiên cứu chính sách tài chính và nhà đầu tư cá nhân có kỷ luật, hoàn toàn tách biệt khỏi hoạt động tư vấn đầu tư hay phát tín hiệu đầu cơ.
2. Mục tiêu và câu hỏi nghiên cứu
Mục tiêu tổng quát: Xây dựng hệ thống tích hợp, chuẩn hóa và kiểm soát chất lượng dữ liệu đa phân khúc 4 tầng (Vĩ mô – Thị trường chung – Ngành – Vi cấu trúc 1 phút) trên thị trường chứng khoán Việt Nam bảo đảm tính toàn vẹn và hiệu năng; từ đó thiết kế và kiểm định khách quan hệ thống cảnh báo sớm rủi ro căng thẳng thanh khoản ba mức trên ba sự kiện cú sốc độc lập theo nguyên tắc chống rò rỉ dữ liệu.
Mục tiêu cụ thể:
–  Thiết kế và triển khai quy trình thu thập, chuẩn hóa, đối soát chéo đa nguồn (VCI, DNSE, VNDirect và Yahoo Finance), kiểm soát chất lượng theo khung DAMA-DMBOK (2017) và lưu trữ phân tầng trên Python + DuckDB + Parquet (ZSTD), bảo đảm chống nạp trùng khi chạy lại và tối ưu tốc độ, bộ nhớ so với quy trình Pandas + CSV.
–  Xây dựng và đo lường có cơ sở lý thuyết hệ thống chỉ báo 4 tầng: bối cảnh vĩ mô (USD/VND, DXY, VIX theo Rey, 2015), thị trường chung và mức độ đồng pha liên ngành trên 8 chỉ số ngành HOSE bằng Tỷ số hấp thụ Absorption Ratio (Kritzman et al., 2011), cùng bốn nhóm chỉ báo vi cấu trúc 1 phút (Basis liên thị trường VN30F1M – VN30; áp lực mua–bán chủ động ước lượng bằng Bulk Volume Classification/VPIN theo Easley, López de Prado & O'Hara, 2012; biến động nội phiên Garman–Klass, 1980; độ kém thanh khoản Amihud, 2002 và tỷ trọng thanh khoản phái sinh/cơ sở).
–  Thiết kế hệ thống cảnh báo sớm ba mức theo Phương pháp Tín hiệu của Kaminsky, Lizondo & Reinhart (1998) (trọng số nghịch đảo Tỷ số Nhiễu/Tín hiệu ước lượng hoàn toàn từ quá khứ) và thực hiện kiểm định cắt bỏ từng phần (Ablation Study: Baseline Historical VaR/Rolling Volatility vs Mô hình đơn tầng vi cấu trúc vs Mô hình đầy đủ 4 tầng) trên ba cú sốc độc lập (15/04/2024, 03/04/2025 và 20/10/2025) theo quy trình chống rò rỉ dữ liệu (López de Prado, 2018).
–  Xây dựng bảng điều khiển tương tác trên Power BI đọc trực tiếp các bảng Data Mart Parquet, làm rõ khác biệt sản phẩm, đề xuất hàm ý quản trị rủi ro phòng thủ và lộ trình mở rộng hệ thống.
Câu hỏi nghiên cứu:
–  Câu hỏi 1 (Kỹ thuật và chất lượng dữ liệu): Hệ thống tích hợp dữ liệu đa phân khúc 4 tầng cần được thiết kế và đối soát chéo như thế nào để chuẩn hóa dữ liệu bất đồng nhất giữa các nguồn công khai của TTCK Việt Nam, bảo đảm tính lũy đẳng (idempotency), kiểm soát bản ghi lỗi và cải thiện hiệu năng xử lý, lưu trữ so với phương pháp truyền thống (Pandas + CSV)?
–  Câu hỏi 2 (Kinh tế vĩ mô – Ngành – Vi cấu trúc): Các chỉ báo vĩ mô (USD/VND, DXY, VIX), mức độ đồng pha liên ngành (Absorption Ratio trên 8 ngành HOSE) và bốn nhóm chỉ báo vi cấu trúc 1 phút biến đổi và lan truyền khác nhau như thế nào giữa bốn nhóm cổ phiếu đại diện, các khung giờ phiên giao dịch và ba cú sốc lịch sử có bản chất kinh tế khác nhau?
–  Câu hỏi 3 (Cảnh báo sớm và kiểm chứng đối chứng): Khi tuân thủ chặt chẽ quy trình kiểm định nối tiếp chống rò rỉ dữ liệu (bao gồm quy tắc trễ 1 phiên T–1 cho biến khung ngày Vĩ mô/Ngành), hệ thống cảnh báo sớm ba mức tích hợp đa tầng đạt thời gian cảnh báo sớm (Lead Time), tỷ lệ báo động giả (False Alarm Rate) và tỷ số Nhiễu/Tín hiệu (NSR) ra sao so với mô hình cơ sở (Baseline) và mô hình chỉ dùng vi cấu trúc 1 phút, từ đó hỗ trợ quyết định phòng thủ cụ thể nào?
3. Đối tượng và phạm vi nghiên cứu
–  Đối tượng nghiên cứu: Kiến trúc tích hợp, đối soát, quản trị dữ liệu đa phân khúc 4 tầng trên TTCK Việt Nam và hệ thống cảnh báo sớm trạng thái căng thẳng thanh khoản kết hợp thông tin vĩ mô, đồng pha liên ngành và vi cấu trúc cấp 1 phút.
–  Phạm vi dữ liệu thực tế đa tầng (đã kiểm thử truy cập thành công): Đề tài sử dụng 100% dữ liệu lịch sử thực tế, công khai, hợp pháp và có thể tái lập từ các nguồn xác minh được: (i) Tầng 1 – Vĩ mô khung ngày (Yahoo Finance Chart API): tỷ giá USD/VND (VND=X), chỉ số đồng USD (DXY) và chỉ số biến động toàn cầu CBOE VIX (^VIX); (ii) Tầng 2 – Thị trường chung (DNSE, VCI và VNDirect): chỉ số VNINDEX, VN30, HNX, UPCOM, hợp đồng tương lai chỉ số VN30F1M (HNX Derivatives) và chứng chỉ quỹ ETF E1VFVN30 (HOSE); (iii) Tầng 3 – Ngành khung ngày (VCI): 8 chỉ số ngành chính thức của HOSE theo chuẩn phân ngành ICB (VNFIN, VNREAL, VNMAT, VNIND, VNCONS, VNIT, VNENE, VNHEAL) cùng danh mục phân ngành ICB toàn thị trường; và (iv) Tầng 4 – Vi cấu trúc cấp 1 phút (VCI đối soát chéo DNSE): VN30F1M, VN30, E1VFVN30 và 8 cổ phiếu niêm yết đại diện cho 4 nhóm ngành và đặc trưng thanh khoản khác nhau (Bảng 1).
Bảng 1. Danh mục bốn nhóm cổ phiếu đại diện và công cụ liên thị trường nghiên cứu
| Nhóm phân loại | Mã đại diện | Đặc trưng ngành, thanh khoản và vai trò thị trường | Ý nghĩa kinh tế – đối chứng |
| --- | --- | --- | --- |
| Công cụ liên phân khúc (Trục neo) | VN30, VN30F1M, E1VFVN30 | Chỉ số cơ sở HOSE, hợp đồng tương lai phái sinh HNX (đòn bẩy cao) và quỹ ETF mô phỏng chỉ số. | Đo Basis liên thị trường (VN30F1M – VN30), độ lệch ETF và dịch chuyển thanh khoản. |
| Nhóm 1: Trụ dẫn dắt vốn hóa lớn | VCB, FPT | Đại diện Ngân hàng quốc doanh và Công nghệ (VNFIN, VNIT); vốn hóa lớn, thanh khoản nền sâu. | Làm đường chuẩn đo sức chống chịu và điểm khởi phát kéo chỉ số. |
| Nhóm 2: Tài chính – Vật liệu nhạy đòn bẩy | SSI, HPG | Đại diện Chứng khoán và Thép (VNFIN, VNMAT); thanh khoản rất cao, tỷ lệ sử dụng margin lớn. | Đo tốc độ khuếch đại vòng xoáy ký quỹ – thanh khoản khi thị trường đảo chiều. |
| Nhóm 3: Bất động sản biến động mạnh | VHM, NVL | Đại diện nhóm Bất động sản (VNREAL); nhạy cảm cao với lãi suất, trái phiếu và tâm lý giải chấp. | Kiểm chứng rủi ro chạm sàn “trắng bên mua” dưới biên độ ±7%. |
| Nhóm 4: Công nghiệp – Xuất khẩu nhạy vĩ mô | GMD, VHC | Đại diện Cảng biển/Vận tải và Thủy sản xuất khẩu (VNIND, VNCONS); thanh khoản mỏng hơn nhóm trụ. | Kiểm chứng mức độ tổn thương trước cú sốc tỷ giá, thuế quan và đứt gãy thanh khoản. |
Nguồn: Tác giả tổng hợp và đề xuất thiết kế chọn mẫu theo chuẩn phân ngành ICB trên HOSE/HNX (2026)
–  Phạm vi thời gian và ba sự kiện cú sốc độc lập: Dữ liệu khung ngày cho Tầng Vĩ mô, Thị trường chung và 8 Chỉ số ngành được thu thập liên tục từ năm 2023 đến hết năm 2025 để tính toán thống kê nền cuốn chiếu. Đối với dữ liệu vi cấu trúc cấp 1 phút, đề tài thu thập ba giai đoạn độc lập bao quanh ba cú sốc thanh khoản lớn có bản chất kinh tế khác nhau (tỷ giá – thuế quan – giải chấp ký quỹ nội tại) nhằm bảo đảm kiểm định ngoài mẫu khách quan (Bảng 2).
Bảng 2. Ba sự kiện cú sốc độc lập trên TTCK Việt Nam phục vụ hiệu chuẩn và kiểm định
| Sự kiện | Ngày cú sốc | Giai đoạn dữ liệu 1 phút | Bối cảnh kinh tế – thị trường (thực tế) | Vai trò trong quy trình đánh giá |
| --- | --- | --- | --- | --- |
| Sự kiện 1 | 15/04/2024 | 01/03/2024 – 31/05/2024 | Áp lực tỷ giá USD/VND và DXY tăng mạnh; VN-Index giảm 4,70% (-59,99 điểm, KL 1,44 tỷ cp); VN30F1M đạt 289.771 HĐ. | Tập hiệu chuẩn ngưỡng quá khứ, ước lượng trọng số KLR (1/NSR) và kiểm định đợt 1. |
| Sự kiện 2 | 03/04/2025 | 01/03/2025 – 31/05/2025 | Cú sốc công bố thuế quan đối ứng của Hoa Kỳ; VN-Index giảm 6,68% (-87,99 điểm, KL 1,75 tỷ cp); Basis 1m tách giãn biên độ 23,17 điểm. | Kiểm định ngoài mẫu đợt 2 với bộ quy tắc và trọng số khóa từ Sự kiện 1. |
| Sự kiện 3 | 20/10/2025 | 01/09/2025 – 30/11/2025 | Cú sốc giải chấp margin nội tại (dư nợ vượt 380 nghìn tỷ đồng) kết hợp tin thanh tra trái phiếu; VN-Index giảm 5,47% (-94,76 điểm), >100 mã sàn; VN30F1M đạt 328.417 HĐ. | Kiểm định mù độc lập với toàn bộ tham số khóa cứng; kiểm chứng Ablation Study (Baseline vs M1 vs M2). |
Nguồn: Tác giả tổng hợp và xác minh trực tiếp từ dữ liệu lịch sử DNSE và VCI giai đoạn 2024–2025
–  Giới hạn phạm vi và tuân thủ pháp lý: Đề tài thực hiện hoàn toàn trên dữ liệu công khai hợp pháp của TTCK Việt Nam và chỉ số vĩ mô quốc tế, phục vụ thuần túy mục đích nghiên cứu học thuật, giám sát an toàn thanh khoản và quản trị rủi ro phòng thủ; không thực hiện hoạt động tư vấn đầu tư hay cung cấp tín hiệu giao dịch sinh lời. Kết quả phân tích vi cấu trúc dựa trên dữ liệu nến khớp lệnh 1 phút (OHLCV), chưa bao gồm dữ liệu sổ lệnh chờ cấp độ sâu (Level-2 order book) hay giao dịch thỏa thuận ngoài biên độ.
4. Phương pháp nghiên cứu và cơ sở lý thuyết
Toàn bộ thiết kế kỹ thuật, công thức chỉ báo và quy trình kiểm chứng của khóa luận đều dựa trên các khung lý thuyết và công trình học thuật đã được kiểm chứng, không đặt trọng số cảm tính và kết hợp bốn nhóm phương pháp chính:
–  Phương pháp xây dựng, đối soát và kiểm thử hệ thống dữ liệu (DE & Data QA): Áp dụng kiến trúc Lakehouse 3 tầng (Raw – Staging – Mart) trên định dạng hướng cột Parquet (Armbrust et al., 2021), mô hình chiều kiểm soát đơn vị quan sát Star Schema (Kimball & Ross, 2013) và động cơ truy vấn phân tích nhúng DuckDB (Raasveldt & Mühleisen, 2019). Quy trình kiểm soát chất lượng tuân theo 6 chiều dữ liệu của DAMA-DMBOK (2017): kiểm tra mã băm SHA-256 tệp nguồn, bảng điều khiển trạng thái etl_manifest bảo đảm lũy đẳng (idempotency), tách riêng bản ghi lỗi (quarantine), đối soát chéo giữa nguồn VCI và DNSE (chuẩn hóa đơn vị đồng/nghìn đồng, múi giờ UTC+7, đối chiếu số nến và khối lượng), kiểm thử tự động bằng pytest và đo kiểm hiệu năng lặp nhiều lần so với Pandas + CSV.
–  Phương pháp đo lường định lượng 4 tầng (Vĩ mô – Thị trường chung – Ngành – Vi cấu trúc 1 phút): Ở Tầng Vĩ mô, đo lường áp lực ngoại sinh qua tỷ suất biến động của USD/VND, DXY và VIX theo lý thuyết Chu kỳ Tài chính Toàn cầu (Rey, 2015) và nhân tố vĩ mô định giá cổ phiếu (Chen, Roll & Ross, 1986). Ở Tầng Ngành, đo lường mức độ liên kết chặt và lan truyền rủi ro hệ thống trên 8 chỉ số ngành HOSE bằng Tỷ số hấp thụ phương sai Absorption Ratio sử dụng phân tích thành phần chính PCA (Kritzman, Li, Page & Rigobon, 2011). Ở Tầng Vi cấu trúc 1 phút, tính đồng bộ 4 nhóm chỉ báo chuẩn học thuật: (i) Basis liên thị trường (VN30F1M – VN30 theo điểm cơ bản bps) và độ lệch ETF E1VFVN30 (Hasbrouck, 1995; Kim & Rhee, 1997); (ii) Áp lực mua–bán chủ động ước lượng từ thanh nến 1 phút bằng Bulk Volume Classification (BVC) và chỉ số độc tính dòng lệnh VPIN (Easley, López de Prado & O'Hara, 2012); (iii) Biến động nội phiên Garman–Klass (1980); và (iv) Độ kém thanh khoản Amihud (2002) kết hợp tỷ trọng thanh khoản phái sinh/cơ sở. Sử dụng các kiểm định phi tham số (Mann–Whitney U, Kruskal–Wallis) để kiểm chứng sự khác biệt thống kê giữa các giai đoạn và nhóm cổ phiếu.
–  Phương pháp xây dựng và kiểm chứng cảnh báo sớm chống rò rỉ dữ liệu: Áp dụng Phương pháp Tín hiệu (Signals Approach) của Kaminsky, Lizondo & Reinhart (1998) để tổng hợp trạng thái rủi ro ba mức (Xanh – Bình thường, Vàng – Cảnh báo sớm, Đỏ – Rủi ro cao), trong đó trọng số từng chỉ báo được tính tự động bằng nghịch đảo Tỷ số Nhiễu/Tín hiệu (1/NSR) trên tập hiệu chuẩn quá khứ. Quy trình đánh giá tuân thủ nghiêm bốn nguyên tắc chống rò rỉ dữ liệu dựa trên Purged & Embargoed Time-Series Validation (López de Prado, 2018): (i) mọi ngưỡng phân vị tại phút t chỉ tính từ cửa sổ quá khứ trước đó; (ii) phân chia tập hiệu chuẩn – kiểm định nối tiếp theo đúng trình tự thời gian; (iii) đặt khoảng đệm cách ly (embargo) sau mỗi cú sốc để biến động hậu chấn không tràn vào tập hiệu chuẩn; và (iv) bắt buộc áp dụng độ trễ một phiên (T–1) đối với toàn bộ biến khung ngày Vĩ mô và Ngành khi phát cảnh báo tại phút t của ngày T, đồng thời tách bạch cửa sổ quan sát tín hiệu với cửa sổ xác nhận cú sốc. Để chứng minh khoa học phần sáng tạo tích hợp đa tầng, đề tài thực hiện thực nghiệm cắt bỏ từng phần (Ablation Study) so sánh định lượng 3 mô hình trên tập kiểm định ngoài mẫu: Baseline (Historical VaR / Rolling Volatility theo Kupiec, 1995), Mô hình M1 (chỉ dùng 4 chỉ báo vi cấu trúc 1 phút) và Mô hình M2 (đầy đủ 4 tầng Vĩ mô – Ngành – Vi cấu trúc) theo các tiêu chí NSR, Lead Time, False Alarm Rate và PR-AUC.
–  Phương pháp trực quan hóa hỗ trợ ra quyết định: Xây dựng bảng điều khiển tương tác trên Power BI Desktop kết nối trực tiếp 4 bảng Data Mart Parquet (mart_macro_market_1d, mart_sector_1d, mart_microstructure_1m, mart_ews_1m) theo mô hình Star Schema để hiển thị xuyên suốt từ bối cảnh vĩ mô, đồng pha ngành đến trạng thái cảnh báo từng phút và sức khỏe chất lượng dữ liệu.
5. Tính mới, sản phẩm đầu ra, khả năng mở rộng và cấu trúc khóa luận
Tính mới và đóng góp dự kiến:
–  Về kỹ thuật dữ liệu ứng dụng tại Việt Nam: Cung cấp một hạ tầng Lakehouse cục bộ mã nguồn mở, tái lập 100%, tích hợp và đối soát chéo đa nguồn cho 4 tầng dữ liệu TTCK Việt Nam (từ vĩ mô đến nến 1 phút), giải quyết bài toán phân mảnh – lệch đơn vị – lệch khối lượng và chứng minh vượt trội về tốc độ/bộ nhớ so với Pandas + CSV.
–  Về khoa học và phương pháp kiểm chứng: Tích hợp có cơ sở lý thuyết ba trường phái phân tích vốn thường tách rời (Chu kỳ vĩ mô Rey – Tỷ số hấp thụ liên ngành Kritzman – Vi cấu trúc 1 phút BVC/Basis/Garman–Klass) vào khung tín hiệu KLR (1998), và kiểm chứng nghiêm ngặt bằng Ablation Study (Baseline vs M1 vs M2) trên ba cú sốc độc lập có bản chất kinh tế khác nhau theo quy trình chống rò rỉ dữ liệu chặt chẽ.
–  Về sản phẩm đầu ra, đối tượng thụ hưởng và khác biệt thị trường: Bàn giao trọn bộ ba sản phẩm chạy được (CLI Pipeline + bộ test pytest; Động cơ cảnh báo sớm “hộp trắng” 3 mức; Dashboard Power BI 4 góc nhìn), phục vụ bộ phận quản trị rủi ro/phân tích dữ liệu tại CTCK – quỹ quy mô vừa và nhỏ, nhóm nghiên cứu giám sát tài chính và nhà đầu tư cá nhân quản trị rủi ro phòng thủ. Bảng 3 tóm tắt vị thế khác biệt của sản phẩm nghiên cứu so với các công cụ thương mại phổ biến trên thị trường.
Bảng 3. So sánh định vị sản phẩm của khóa luận với các nhóm công cụ hiện có tại Việt Nam
| Tiêu chí so sánh | FireAnt Pro/Cao cấp (3,83–5,75 tr/năm) & FData (1,62–3,5 tr/năm) | FiinTrade / FiinPro-X (~400 USD/tháng/ID) | Sản phẩm của Khóa luận (Mã nguồn mở cục bộ) |
| --- | --- | --- | --- |
| Mục tiêu trọng tâm | Xem biểu đồ, dòng tiền, lọc mã, cảnh báo kỹ thuật & kết nối AmiBroker. | Dữ liệu BCTC, định giá doanh nghiệp, trái phiếu & tín hiệu dòng tiền đầu tư. | Giám sát căng thẳng thanh khoản liên phân khúc & cảnh báo rủi ro phòng thủ. |
| Lịch sử intraday & đa tầng | FireAnt giới hạn lịch sử phái sinh 3–12 tháng; các phân khúc xem tách rời. | Rất sâu về dữ liệu cơ bản/ngày; không mở kho nến 1 phút cho tự kiểm định. | Đồng bộ 4 tầng (Vĩ mô – Thị trường – 8 Ngành – 1 phút 2024–2025) trên 1 trục. |
| Chất lượng & đối soát dữ liệu | Nguồn đóng kín (vendor lock-in), không công khai đối soát đa nguồn. | Dữ liệu chuẩn hóa định chế nhưng chi phí cao, không tùy biến pipeline nội bộ. | Đối soát chéo 2 nguồn (VCI vs DNSE), quarantine, idempotency, benchmark DuckDB. |
| Cơ chế cảnh báo & kiểm chứng | Cảnh báo ngưỡng tĩnh tự đặt thủ công; không đo Lead Time / False Alarm Rate. | Thiên về tín hiệu dòng tiền/cơ hội; không công khai kiểm định chống rò rỉ. | Hộp trắng KLR (1998) giải thích được; kiểm định mù chống rò rỉ & Ablation Study. |
Nguồn: Tác giả khảo sát từ biểu giá và tài liệu công bố của FireAnt, Fialda và FiinGroup (2026)
Khả năng mở rộng của hệ thống (lộ trình sau khóa luận): Nhờ kiến trúc phân tầng tách biệt, cấu hình bằng YAML và lưu trữ Parquet phân vùng, hệ thống có thể mở rộng theo bốn trục mà không phải viết lại lõi xử lý: (1) mở rộng danh mục từ nhóm đại diện lên toàn bộ >700 mã HOSE/HNX, các kỳ hạn phái sinh khác (VN30F2M, VN100F1M) và dữ liệu giao dịch khối ngoại/tự doanh; (2) nâng cấp từ xử lý theo lô (batch/incremental) lên luồng thời gian thực qua WebSocket (SSI FastConnect/DNSE) kết hợp Kafka/ClickHouse và cảnh báo tự động qua Webhook; (3) gắn thêm mô hình học máy xác suất (Logistic Regression, LightGBM, Hidden Markov Model) trên nền 4 bảng Data Mart sạch; và (4) triển khai nội bộ (on-premise) tại CTCK để ghép trực tiếp trạng thái cảnh báo rủi ro với dữ liệu danh mục cho vay ký quỹ nội bộ nhằm giám sát rủi ro call margin theo nhóm tài khoản.
Cấu trúc khóa luận: Ngoài phần Mở đầu, Kết luận, Tài liệu tham khảo và Phụ lục, khóa luận gồm bốn chương chính: Chương 1 (Cơ sở lý luận và tổng quan nghiên cứu), Chương 2 (Dữ liệu, kiến trúc hệ thống và phương pháp nghiên cứu), Chương 3 (Kết quả xây dựng hệ thống, phân tích đa tầng và đánh giá cảnh báo sớm) và Chương 4 (Hàm ý ứng dụng, khả năng mở rộng, hạn chế và hướng phát triển).

PHẦN II. MỤC LỤC DỰ KIẾN CỦA KHÓA LUẬN
MỞ ĐẦU
1. Lý do chọn đề tài
2. Mục tiêu và câu hỏi nghiên cứu
3. Đối tượng và phạm vi nghiên cứu
4. Phương pháp nghiên cứu và cơ sở lý thuyết
5. Tính mới, sản phẩm đầu ra, khả năng mở rộng và cấu trúc khóa luận
CHƯƠNG 1: CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN NGHIÊN CỨU
1.1. Cơ sở lý luận về hệ thống tích hợp và quản trị chất lượng dữ liệu đa nguồn
1.1.1. Kiến trúc dữ liệu Lakehouse phân tầng, mô hình chiều và xử lý hướng cột
1.1.2. Quản trị chất lượng dữ liệu (DAMA-DMBOK) và kiểm soát toàn vẹn trong tài chính
1.2. Cơ sở lý thuyết về vĩ mô, lan truyền ngành và vi cấu trúc thị trường chứng khoán
1.2.1. Đặc thù vận hành TTCK Việt Nam: biên độ giá ±7%, đòn bẩy ký quỹ và phái sinh VN30F1M
1.2.2. Chu kỳ tài chính toàn cầu, vòng xoáy thanh khoản và đồng pha liên ngành (Absorption Ratio)
1.2.3. Các chỉ báo vi cấu trúc từ dữ liệu khớp lệnh 1 phút (Basis, BVC/VPIN, Garman–Klass, Amihud)
1.3. Cơ sở lý thuyết về hệ thống cảnh báo sớm và kiểm định chống rò rỉ dữ liệu
1.3.1. Phương pháp Tín hiệu (KLR, 1998) và cơ chế cảnh báo sớm căng thẳng thanh khoản
1.3.2. Nguyên tắc đánh giá chuỗi thời gian, đối chứng Baseline và phòng tránh rò rỉ dữ liệu
1.4. Tổng quan nghiên cứu liên quan, khảo sát sản phẩm thị trường và khoảng trống nghiên cứu
Tiểu kết Chương 1
CHƯƠNG 2: DỮ LIỆU, KIẾN TRÚC HỆ THỐNG VÀ PHƯƠNG PHÁP NGHIÊN CỨU
2.1. Nguồn dữ liệu 4 tầng, thiết kế chọn mẫu cổ phiếu và ba sự kiện cú sốc lịch sử
2.1.1. Nguồn dữ liệu hợp pháp (VCI, DNSE, VNDirect, Yahoo Finance) và phân tầng 4 lớp thông tin
2.1.2. Tiêu chí lựa chọn 4 nhóm cổ phiếu đại diện và ba sự kiện cú sốc (04/2024, 04/2025, 10/2025)
2.2. Thiết kế hệ thống thu thập, chuẩn hóa và quản trị dữ liệu đa phân khúc
2.2.1. Kiến trúc tổng thể 3 tầng (Raw – Staging – Mart) và lược đồ 4 bảng Data Mart
2.2.2. Cơ chế chuẩn hóa đơn vị, đối soát chéo đa nguồn (VCI vs DNSE), tách lỗi và chống trùng lặp
2.2.3. Thiết kế bộ kiểm thử tự động (pytest) và kịch bản đo hiệu năng so với Pandas + CSV
2.3. Phương pháp đo lường chỉ báo 4 tầng và phân tích thống kê
2.3.1. Tính toán biến vĩ mô, Absorption Ratio 8 ngành HOSE và 4 nhóm chỉ báo vi cấu trúc 1 phút
2.3.2. Phương pháp kiểm định thống kê phi tham số theo giai đoạn, nhóm cổ phiếu và khung giờ phiên
2.4. Phương pháp xây dựng và kiểm chứng hệ thống cảnh báo sớm
2.4.1. Thiết kế bộ ngưỡng động và trọng số KLR (1/NSR) phân loại rủi ro ba mức độ
2.4.2. Quy trình chống rò rỉ dữ liệu (trễ T–1 cho biến ngày, chia nối tiếp và khoảng đệm embargo)
2.4.3. Thiết kế Ablation Study (Baseline vs M1 vs M2) và bộ tiêu chí đánh giá (NSR, Lead Time, FAR)
Tiểu kết Chương 2
CHƯƠNG 3: KẾT QUẢ XÂY DỰNG HỆ THỐNG, PHÂN TÍCH ĐA TẦNG VÀ ĐÁNH GIÁ CẢNH BÁO SỚM
3.1. Kết quả triển khai và đánh giá hiệu năng hệ thống dữ liệu đa phân khúc
3.1.1. Quy mô dữ liệu tích hợp 4 tầng, kết quả đối soát chéo VCI – DNSE và kiểm thử chất lượng
3.1.2. Kết quả benchmark tốc độ xử lý, bộ nhớ và lưu trữ so với quy trình Pandas + CSV
3.2. Phân tích diễn biến Vĩ mô – Thị trường – Ngành và đặc trưng vi cấu trúc qua ba cú sốc
3.2.1. Bối cảnh vĩ mô (USD/VND, DXY, VIX) và độ đồng pha liên ngành (Absorption Ratio 8 ngành)
3.2.2. Biến động Basis (VN30F1M – VN30), áp lực BVC/VPIN, biến động Garman–Klass và Amihud theo 4 nhóm cổ phiếu
3.2.3. Quy luật biến động thanh khoản theo các khung giờ phiên giao dịch (ATO, phiên sáng/chiều, ATC)
3.3. Kết quả kiểm định hệ thống cảnh báo sớm trên ba sự kiện cú sốc độc lập
3.3.1. Kết quả hiệu chuẩn trên sự kiện 15/04/2024 và kiểm định ngoài mẫu trên sự kiện 03/04/2025
3.3.2. Kết quả kiểm định mù độc lập trên sự kiện 20/10/2025 với bộ tham số khóa cứng
3.3.3. Đối chứng Ablation Study (Baseline vs M1 vs M2), tỷ lệ báo động giả và phân tích sai số
3.4. Thảo luận chung và giải đáp các câu hỏi nghiên cứu
Tiểu kết Chương 3
CHƯƠNG 4: HÀM Ý ỨNG DỤNG, KHẢ NĂNG MỞ RỘNG, HẠN CHẾ VÀ HƯỚNG PHÁT TRIỂN
4.1. Hàm ý xây dựng và quản trị hạ tầng dữ liệu thị trường chứng khoán chi phí thấp
4.2. Hàm ý hỗ trợ giám sát an toàn thanh khoản và quản trị rủi ro phòng thủ theo nhóm đối tượng
4.3. Minh họa bảng điều khiển tương tác Power BI và đối chiếu định vị với sản phẩm thị trường
4.4. Khả năng mở rộng hệ thống, hạn chế của nghiên cứu và hướng phát triển tiếp theo
Tiểu kết Chương 4
KẾT LUẬN
TÀI LIỆU THAM KHẢO
PHỤ LỤC
Phụ lục A. Từ điển dữ liệu (Data Dictionary), quy tắc kiểm thử chất lượng và quy trình chống rò rỉ dữ liệu
Phụ lục B. Bảng thống kê định lượng kết quả phân tích 4 tầng và kiểm định Ablation Study theo từng sự kiện
Phụ lục C. Mô tả cấu trúc mã nguồn, hướng dẫn tái lập môi trường (README) và bằng chứng đối soát nguồn dữ liệu