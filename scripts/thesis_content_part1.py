"""
thesis_content_part1.py - Phần 1 Toàn văn Khóa luận Tốt nghiệp:
  - Danh mục ký hiệu, chữ viết tắt
  - MỞ ĐẦU (7 tiểu mục chuẩn)
  - CHƯƠNG 1: CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN (4 bảng, 2 hình, Tiểu kết 4 đoạn)
  - CHƯƠNG 2: DỮ LIỆU VÀ PHƯƠNG PHÁP (8 bảng, 2 hình, 6 công thức OMML chuẩn Word, Tiểu kết 4 đoạn)

Tiêu chuẩn ngôn ngữ và trình bày:
  - Văn xuôi học thuật mạch lạc (hạn chế tối đa gạch đầu dòng, chỉ dùng cho 3 câu hỏi nghiên cứu)
  - Thuật ngữ tiếng Việt chuẩn mực, không chèn giải nghĩa tiếng Anh trong ngoặc đơn sau từ tiếng Việt
  - Trích dẫn dạng số [1]–[26] (hiển thị ký tự trên) khớp 100% Danh mục tài liệu tham khảo
  - Công thức toán học chuẩn Word Native OMML (Cambria Math) kèm chú giải biến đầy đủ
"""
from __future__ import annotations

from typing import Any, Dict, List

from omml_math import (
    eq_2_1_zscore,
    eq_2_2_ar,
    eq_2_3_bvc_vpin,
    eq_2_4_gk,
    eq_2_5_amihud_basis,
    eq_2_6_klr,
)

ABBREVIATIONS: List[List[str]] = [
    ["API", "Application Programming Interface", "Giao diện lập trình ứng dụng"],
    ["AR", "Absorption Ratio", "Tỷ lệ hấp thụ rủi ro liên ngành theo PCA"],
    ["ATC", "At The Close", "Phiên khớp lệnh định kỳ đóng cửa (14:30–14:45)"],
    ["ATO", "At The Open", "Phiên khớp lệnh định kỳ mở cửa (09:00–09:15)"],
    ["bps", "Basis Points", "Điểm cơ bản (1 bps = 0,01%)"],
    ["BVC", "Bulk Volume Classification", "Phân loại khối lượng chủ động theo nến"],
    ["CTCK", "Công ty Chứng khoán", "Tổ chức kinh doanh chứng khoán thành viên"],
    ["DA", "Data Analytics", "Phân tích dữ liệu"],
    ["DAX", "Data Analysis Expressions", "Ngôn ngữ biểu thức phân tích trong Power BI"],
    ["DE", "Data Engineering", "Kỹ thuật dữ liệu"],
    ["DQ", "Data Quality", "Chất lượng dữ liệu"],
    ["DXY", "U.S. Dollar Index", "Chỉ số sức mạnh đồng Đô la Mỹ"],
    ["EDA", "Exploratory Data Analysis", "Phân tích khám phá dữ liệu"],
    ["ETF", "Exchange-Traded Fund", "Quỹ hoán đổi danh mục"],
    ["ETL", "Extract – Transform – Load", "Quy trình trích xuất, chuyển đổi và nạp dữ liệu"],
    ["EWS", "Early Warning System", "Hệ thống cảnh báo sớm"],
    ["FAR", "False Alarm Rate", "Tỷ lệ báo động giả"],
    ["GK", "Garman–Klass", "Ước lượng biến động nội phiên theo giá OHLC"],
    ["HĐTL", "Hợp đồng tương lai", "Công cụ phái sinh chỉ số (VN30F1M)"],
    ["HNX", "Hanoi Stock Exchange", "Sở Giao dịch Chứng khoán Hà Nội"],
    ["HOSE", "Ho Chi Minh Stock Exchange", "Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh"],
    ["ICB", "Industry Classification Benchmark", "Chuẩn phân ngành chứng khoán quốc tế"],
    ["KLR", "Kaminsky – Lizondo – Reinhart", "Phương pháp tiếp cận tín hiệu cảnh báo sớm (1998)"],
    ["KPI", "Key Performance Indicator", "Chỉ số đo lường hiệu quả cốt lõi"],
    ["NSR", "Noise-to-Signal Ratio", "Tỷ số nhiễu trên tín hiệu"],
    ["OHLCV", "Open – High – Low – Close – Volume", "Giá mở, cao, thấp, đóng cửa và khối lượng"],
    ["OOS", "Out-of-Sample", "Kiểm định ngoài mẫu"],
    ["PCA", "Principal Component Analysis", "Phân tích thành phần chính"],
    ["PR-AUC", "Precision–Recall Area Under Curve", "Diện tích dưới đường cong Precision–Recall"],
    ["ROC-AUC", "Receiver Operating Characteristic AUC", "Diện tích dưới đường cong ROC"],
    ["RSS", "Resident Set Size", "Bộ nhớ vật lý tiến trình chiếm giữ trong RAM"],
    ["SHA-256", "Secure Hash Algorithm 256-bit", "Hàm băm mật mã 256-bit kiểm tra toàn vẹn tệp"],
    ["TTCK", "Thị trường chứng khoán", "Thị trường giao dịch chứng khoán tập trung"],
    ["UBCKNN", "Ủy ban Chứng khoán Nhà nước", "Cơ quan quản lý nhà nước về TTCK Việt Nam"],
    ["VaR", "Value at Risk", "Giá trị chịu rủi ro"],
    ["VIX", "CBOE Volatility Index", "Chỉ số biến động hàm ý thị trường Hoa Kỳ"],
    ["VPIN", "Volume-Synchronized Probability of Informed Trading", "Xác suất giao dịch có thông tin đồng bộ khối lượng"],
    ["ZSTD", "Zstandard", "Thuật toán nén dữ liệu cho định dạng Parquet"],
]


def add_opening(builder: Any) -> None:
    builder.add_h1("MỞ ĐẦU", page_break=True)

    builder.add_h2("1. Lý do chọn đề tài")
    builder.add_p(
        "Thị trường chứng khoán Việt Nam vận hành dưới sự quản lý của Ủy ban Chứng khoán Nhà nước theo Luật Chứng khoán "
        "năm 2019 [1], với ba phân khúc liên thông chặt chẽ gồm thị trường cơ sở trên HOSE, HNX và UPCoM, thị trường "
        "phái sinh với hợp đồng tương lai chỉ số VN30F1M trên HNX và quỹ hoán đổi danh mục ETF E1VFVN30 [2, 3]. Trong "
        "giai đoạn 2023–2025, thanh khoản và mức độ liên kết giữa các phân khúc gia tăng đáng kể, song đồng thời bộc lộ "
        "tính nhạy cảm của thanh khoản thị trường trước các cú sốc ngoại sinh lẫn áp lực đòn bẩy nội tại. Ba đặc trưng "
        "cấu trúc đáng lưu ý gồm tỷ trọng chi phối của nhà đầu tư cá nhân trong nước trên HOSE, dư nợ cho vay ký quỹ toàn "
        "ngành công ty chứng khoán duy trì ở mức cao vào năm 2025, và cơ chế biên độ dao động giá ±7% trên sàn HOSE dễ "
        "dẫn đến hiện tượng cổ phiếu giảm sàn không có bên mua khi áp lực bán tháo tăng đột ngột [17]."
    )
    builder.add_p(
        "Thực tiễn giai đoạn 2024–2025 ghi nhận ba phiên sụt giảm sâu với bản chất kinh tế khác nhau. Phiên ngày "
        "15/04/2024 xuất phát từ áp lực tỷ giá USD/VND và chỉ số DXY khiến VN-Index giảm 4,70%; phiên ngày 03/04/2025 "
        "chịu tác động từ thông tin thuế quan đối ứng của Hoa Kỳ công bố qua đêm làm VN-Index giảm 6,68%; và phiên ngày "
        "20/10/2025 bùng phát từ áp lực giải chấp ký quỹ nội tại đẩy VN-Index giảm 5,47% với khối lượng VN30F1M đạt "
        "328.417 hợp đồng. Trong các bối cảnh biến động nhanh như vậy, báo cáo tổng hợp cuối ngày thường có độ trễ lớn "
        "đối với công tác giám sát rủi ro thanh khoản trong phiên, trong khi các tín hiệu căng thẳng sớm có thể xuất hiện "
        "ở dữ liệu vi cấu trúc cấp 1 phút kết hợp với bối cảnh vĩ mô và diễn biến liên ngành."
    )
    builder.add_p(
        "Ở khía cạnh kỹ thuật dữ liệu, việc tổng hợp dữ liệu công khai từ nhiều nhà cung cấp trên TTCK Việt Nam như VCI, "
        "DNSE, VNDirect và Yahoo Finance đối mặt với nhiều bất đồng nhất thực tế về đơn vị giá, múi giờ, phiên giao dịch "
        "bị thiếu và sai khác quy ước khối lượng. Trong khi đó, các nền tảng thương mại trả phí thường đóng kín nguồn dữ "
        "liệu hoặc giới hạn chiều sâu lịch sử nến 1 phút của thị trường phái sinh. Xuất phát từ nhu cầu xây dựng một hạ "
        "tầng dữ liệu mở có kiểm soát chất lượng đi kèm cơ chế cảnh báo sớm có khả năng giải thích, khóa luận lựa chọn "
        "đề tài: “Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro Thanh khoản trên Thị trường Chứng khoán Việt Nam”."
    )

    builder.add_h2("2. Mục tiêu nghiên cứu")
    builder.add_p(
        "Mục tiêu tổng quát của khóa luận là thiết kế, triển khai và đánh giá một hạ tầng hồ dữ liệu phân tích cục bộ "
        "tích hợp bốn tầng dữ liệu công khai trên TTCK Việt Nam gồm Vĩ mô, Thị trường chung, 8 Ngành ICB và Vi cấu trúc "
        "1 phút; từ đó xây dựng và kiểm định hệ thống cảnh báo sớm căng thẳng thanh khoản ba mức độ có kiểm soát rò rỉ dữ "
        "liệu qua ba sự kiện cú sốc độc lập."
    )
    builder.add_p(
        "Để hiện thực hóa mục tiêu tổng quát nêu trên, nghiên cứu xác định ba mục tiêu cụ thể. Thứ nhất, xây dựng đường "
        "ống tích hợp dữ liệu đa nguồn bảo đảm tính lũy đẳng, tách cách ly bản ghi lỗi tường minh, đối soát chéo giữa các "
        "nhà cung cấp và tổ chức mô hình lược đồ hình sao trên DuckDB và Parquet, đồng thời đánh giá hiệu năng so với quy "
        "trình Pandas trên tệp CSV ở nhiều quy mô tải. Thứ hai, phân tích thực nghiệm động thái rủi ro thanh khoản bốn "
        "tầng qua bốn nhóm cổ phiếu đại diện, các khung giờ phiên giao dịch HOSE và ba sự kiện cú sốc lịch sử. Thứ ba, "
        "xây dựng và kiểm định ngoài mẫu mô hình cảnh báo sớm ba mức theo phương pháp KLR, kết hợp trực quan hóa bốn "
        "trang báo cáo phục vụ quản trị rủi ro phòng thủ."
    )

    builder.add_h2("3. Câu hỏi nghiên cứu")
    builder.add_p("Từ các mục tiêu đã xác định, khóa luận tập trung giải đáp ba câu hỏi nghiên cứu sau:")
    builder.add_bullet(
        "Câu hỏi nghiên cứu 1 (CQ1): Hệ thống tích hợp dữ liệu đa phân khúc bốn tầng cần được thiết kế, chuẩn hóa và đối "
        "soát chéo như thế nào giữa các nguồn công khai nhằm bảo đảm tính lũy đẳng, cách ly bản ghi lỗi, toàn vẹn lược "
        "đồ hình sao và cải thiện hiệu năng xử lý so với quy trình Pandas trên tệp CSV kể cả khi mở rộng quy mô tải?"
    )
    builder.add_bullet(
        "Câu hỏi nghiên cứu 2 (CQ2): Các biến vĩ mô như USD/VND, DXY, VIX, mức độ đồng pha của 8 ngành HOSE qua chỉ số "
        "Absorption Ratio và bốn nhóm chỉ báo vi cấu trúc cấp 1 phút gồm Basis, BVC/VPIN, Garman–Klass và Amihud biến "
        "đổi ra sao qua bốn nhóm cổ phiếu đại diện, các khung giờ phiên giao dịch và ba sự kiện cú sốc có bản chất khác nhau?"
    )
    builder.add_bullet(
        "Câu hỏi nghiên cứu 3 (CQ3): Dưới quy trình kiểm soát rò rỉ dữ liệu theo trình tự thời gian gồm độ trễ một phiên "
        "cho biến ngày, phân chia nối tiếp và khoảng đệm cách ly năm phiên hậu chấn, hệ thống cảnh báo sớm bốn tầng M2 "
        "đạt hiệu năng định lượng ra sao so với mô hình cơ sở VaR lịch sử kết hợp biến động trượt và mô hình vi cấu trúc "
        "đơn tầng M1, cũng như độ nhạy giữa khung lấy mẫu 1 phút và 5 phút?"
    )

    builder.add_h2("4. Đối tượng và phạm vi nghiên cứu")
    builder.add_p(
        "Đối tượng nghiên cứu của khóa luận là kiến trúc đường ống tích hợp dữ liệu tài chính đa nguồn, động thái rủi ro "
        "thanh khoản liên phân khúc và cơ chế cảnh báo sớm căng thẳng thanh khoản trên TTCK Việt Nam. Về phạm vi dữ liệu, "
        "toàn bộ dữ liệu được thu thập từ các nguồn công khai hợp pháp: chuỗi khung ngày của Tầng 1 gồm USD/VND, DXY và "
        "VIX; Tầng 2 gồm VNINDEX, VN30, HNX, HNX30, UPCOM, VN30F1M và E1VFVN30; cùng Tầng 3 gồm 8 chỉ số ngành ICB sàn "
        "HOSE bao phủ trọn giai đoạn từ ngày 01/01/2023 đến ngày 31/12/2025. Chuỗi Tầng 4 khung 1 phút bao phủ 11 mã gồm "
        "VN30F1M, VN30, E1VFVN30 và 8 cổ phiếu đại diện cho bốn nhóm thanh khoản trên HOSE trong ba cửa sổ sự kiện độc "
        "lập kéo dài ba tháng mỗi kỳ (tháng 03–05/2024, tháng 03–05/2025 và tháng 09–11/2025)."
    )
    builder.add_p(
        "Về phạm vi ứng dụng và pháp lý, nghiên cứu được giới hạn chặt chẽ trong khuôn khổ học thuật và quản trị rủi ro "
        "phòng thủ. Hệ thống không đưa ra khuyến nghị mua bán chứng khoán, không sử dụng dữ liệu sổ lệnh chờ cấp hai trả "
        "phí và không kết nối đặt lệnh giao dịch thực."
    )

    builder.add_h2("5. Phương pháp nghiên cứu")
    builder.add_p(
        "Khóa luận kết hợp phương pháp kỹ thuật hệ thống dữ liệu với phân tích định lượng tài chính dựa trên các nền tảng "
        "lý thuyết đã được kiểm chứng. Ở hợp phần kỹ thuật dữ liệu, nghiên cứu vận dụng kiến trúc hồ dữ liệu phân tầng "
        "Medallion [5], mô hình dữ liệu lược đồ hình sao [18], động cơ phân tích hướng cột DuckDB [23] và khung quản trị "
        "chất lượng dữ liệu DAMA-DMBOK [9]. Ở hợp phần tài chính định lượng, nghiên cứu kế thừa lý thuyết chu kỳ tài chính "
        "toàn cầu [24], vòng xoáy thanh khoản [6], tỷ lệ hấp thụ rủi ro liên ngành [19], cơ chế khám phá giá và tác động "
        "của biên độ giá [14, 17], các thước đo vi cấu trúc BVC/VPIN [10], Garman–Klass [13] và Amihud [4], cùng phương "
        "pháp tín hiệu cảnh báo sớm KLR [15], khung kiểm soát rò rỉ dữ liệu chuỗi thời gian [22], mô hình đối chứng VaR "
        "lịch sử [20] và phân tích độ nhạy đa tần suất [26]. Toàn bộ kiểm định giả thuyết về khác biệt giữa các chế độ "
        "thị trường sử dụng các kiểm định phi tham số Mann–Whitney U và Kruskal–Wallis nhằm phù hợp với đặc trưng phân "
        "phối đuôi béo của lợi suất tài chính [8]."
    )

    builder.add_h2("6. Đóng góp dự kiến")
    builder.add_p(
        "Về mặt học thuật và thực nghiệm, khóa luận đóng góp một khung tích hợp bốn tầng dữ liệu từ vĩ mô, thị trường "
        "chung, nhóm ngành ICB đến vi cấu trúc 1 phút gắn với quy trình kiểm soát rò rỉ dữ liệu theo trình tự thời gian "
        "trên một thị trường mới nổi áp dụng biên độ dao động ±7%. Kết quả thực nghiệm làm rõ cả năng lực lọc nhiễu của "
        "bối cảnh vĩ mô lẫn giới hạn của dữ liệu nến khi đối diện trạng thái khóa sàn cứng."
    )
    builder.add_p(
        "Về mặt kỹ thuật và ứng dụng, khóa luận bàn giao một hệ thống dữ liệu mở chi phí bằng 0 có khả năng tái lập "
        "ngoại tuyến từ 61 tệp thô đóng băng kèm mã băm SHA-256, tám bảng dữ liệu phân tích dạng Parquet, 18 ca kiểm thử "
        "tự động, báo cáo đo lường hiệu năng ở các quy mô tải từ 1x đến 10x và bộ bốn trang báo cáo trực quan phục vụ "
        "giám sát rủi ro thanh khoản phòng thủ."
    )

    builder.add_h2("7. Cấu trúc khóa luận")
    builder.add_p(
        "Ngoài phần Mở đầu, Kết luận, Tài liệu tham khảo và ba Phụ lục A, B, C, nội dung chính của khóa luận được tổ "
        "chức thành bốn chương logic liên kết chặt chẽ với nhau. Chương 1 trình bày cơ sở lý luận về hạ tầng tích hợp "
        "dữ liệu, lý thuyết vi cấu trúc thị trường, cảnh báo sớm KLR, tổng quan bốn nhánh nghiên cứu liên quan, khảo sát "
        "sản phẩm thương mại và ngăn xếp công nghệ triển khai. Chương 2 đặc tả chi tiết dữ liệu bốn tầng, kiến trúc "
        "đường ống ba tầng, chuẩn hóa từng trường dữ liệu, tám quy tắc kiểm soát chất lượng, hệ thống công thức chỉ báo "
        "và quy trình kiểm soát rò rỉ dữ liệu. Chương 3 trình bày kết quả thực thi đường ống, đối soát đa nguồn, đo lường "
        "hiệu năng tăng tải 1x đến 10x, phân tích động thái bốn tầng qua ba sự kiện cú sốc, kiểm định cắt bỏ từng phần "
        "và độ nhạy tần suất 1 phút so với 5 phút. Cuối cùng, Chương 4 đề xuất các hàm ý quản trị hạ tầng dữ liệu, quy "
        "trình vận hành báo cáo trong phiên giao dịch, kiến trúc công thức DAX, điều kiện triển khai, hạn chế thực tế và "
        "định hướng phát triển tiếp theo."
    )


def add_chapter1(builder: Any, paths: Dict[str, Any]) -> None:
    builder.add_h1("CHƯƠNG 1: CƠ SỞ LÝ LUẬN VÀ TỔNG QUAN", page_break=True)

    builder.add_h2("1.1. Cơ sở lý luận về tích hợp và quản trị chất lượng dữ liệu đa nguồn")

    builder.add_h3("1.1.1. Kiến trúc hồ dữ liệu phân tầng, mô hình chiều và xử lý hướng cột")
    builder.add_p(
        "Trong phân tích dữ liệu tài chính đa nguồn, mô hình kho dữ liệu quan hệ truyền thống thường gặp hạn chế về chi "
        "phí triển khai và độ linh hoạt khi tiếp nhận các tệp bán cấu trúc dạng JSON hay CSV từ nhiều nhà cung cấp API "
        "khác nhau. Kiến trúc hồ dữ liệu phân tầng Medallion [5] giải quyết hạn chế này bằng cách phân tách vòng đời dữ "
        "liệu thành ba tầng rõ ràng. Tầng dữ liệu thô bất biến lưu giữ nguyên trạng tệp nguồn kèm mã băm mật mã để phục "
        "vụ kiểm toán và tái lập. Tầng chuẩn hóa thực hiện làm sạch, đồng nhất lược đồ, chuẩn hóa múi giờ và tách riêng "
        "các bản ghi lỗi sang vùng cách ly. Tầng dữ liệu phân tích tổ chức lại các bảng đã làm sạch theo cấu trúc tối ưu "
        "cho mô hình định lượng và công cụ trực quan hóa (Hình 1.1)."
    )
    builder.add_p(
        "Ở tầng dữ liệu phân tích, mô hình chiều dạng lược đồ hình sao [18] phân tách các bảng sự kiện lưu giữ thước đo "
        "định lượng ở mức hạt dữ liệu xác định với các bảng chiều chứa thuộc tính ngữ cảnh như thời gian, mã chứng khoán, "
        "ngành kinh tế và kỳ sự kiện. Quan hệ một–nhiều theo một chiều lọc giúp ngăn ngừa hiện tượng nhân bản dòng khi "
        "tổng hợp đa bảng và giữ ổn định ngữ cảnh lọc khi kết nối sang Power BI. Về lưu trữ và thực thi, định dạng hướng "
        "cột Apache Parquet kết hợp thuật toán nén ZSTD tổ chức dữ liệu thành các nhóm dòng có lưu siêu dữ liệu cực đại "
        "và cực tiểu theo từng cột, cho phép bỏ qua sớm các khối không thỏa điều kiện lọc và chỉ giải nén đúng những cột "
        "cần đọc. Trên nền lưu trữ đó, DuckDB [23] cung cấp động cơ truy vấn phân tích nhúng thực thi vector hóa đa luồng "
        "trực tiếp trên tệp Parquet mà không phải nạp toàn bộ tệp văn bản phẳng CSV vào bộ nhớ chính như quy trình Pandas "
        "truyền thống."
    )
    builder.add_p(
        "So với kiến trúc kho dữ liệu máy chủ đòi hỏi vận hành dịch vụ cơ sở dữ liệu thường trực và chi phí bản quyền "
        "cao, mô hình hồ dữ liệu cục bộ kết hợp Python, DuckDB và Parquet nén ZSTD đặc biệt phù hợp với các nhóm nghiên "
        "cứu định lượng và bộ phận quản trị rủi ro quy mô vừa và nhỏ. Toàn bộ hệ thống vận hành trực tiếp trong tiến trình "
        "phân tích, dễ quản lý phiên bản mã nguồn, hỗ trợ kiểm thử tự động hoàn chỉnh bằng Pytest và duy trì khả năng xử "
        "lý hàng triệu bản ghi nến nội phiên ngay trên máy trạm thông thường."
    )

    builder.add_figure(
        paths["diag_1_2"],
        "Hình 1.1. Kiến trúc khái niệm Medallion Lakehouse ba tầng và kiểm soát chất lượng dữ liệu",
        "Nguồn: Tổng hợp thiết kế khái niệm của tác giả dựa trên [5, 9, 18, 23].",
        width_cm=15.0,
    )

    builder.add_h3("1.1.2. Quản trị chất lượng dữ liệu DAMA-DMBOK và kiểm soát toàn vẹn trong tài chính")
    builder.add_p(
        "Dữ liệu thị trường công khai thường chứa nhiều khuyết tật tiềm ẩn như thiếu nến giao dịch, sai lệch quan hệ giữa "
        "bốn mức giá OHLC, trùng lặp khóa thời gian khi chạy lại đường ống, bất đồng nhất đơn vị giá giữa các nhà cung "
        "cấp hoặc xuất hiện nến nằm ngoài khung giờ giao dịch chính thức. Khung quản trị chất lượng DAMA-DMBOK [9] chuẩn "
        "hóa việc kiểm soát chất lượng dữ liệu theo sáu chiều cốt lõi gồm tính đầy đủ, tính hợp lệ, tính nhất quán, tính "
        "duy nhất, tính chính xác và tính kịp thời."
    )
    builder.add_p(
        "Để bảo đảm độ tin cậy và khả năng kiểm chứng khoa học, quy trình ETL tài chính cần đáp ứng đồng thời ba yêu cầu "
        "nền tảng. Thứ nhất là tính lũy đẳng thông qua sổ quản lý trạng thái etl_manifest lưu mã băm SHA-256 của từng tệp "
        "nguồn, cho phép hệ thống nhận diện tệp đã nạp thành công để bỏ qua khi chạy lại ở chế độ gia tăng mà không tạo "
        "ra bản ghi trùng lặp. Thứ hai là tách lỗi tường minh sang vùng cách ly kèm mã lỗi thay vì xóa ngầm, bảo đảm "
        "nguyên tắc bảo toàn số dòng theo đó tổng dòng thô luôn bằng tổng dòng sạch cộng dòng cách ly và dòng khử trùng. "
        "Thứ ba là đối soát chéo đa nguồn nhằm định lượng độ tin cậy của nguồn chính và phát hiện kịp thời các phiên bị "
        "thiếu hoặc sai lệch quy ước khối lượng trước khi đưa vào tầng tính toán chỉ báo."
    )
    builder.add_p(
        "Bên cạnh đó, trong môi trường lưu trữ hướng tệp, tính toàn vẹn khi ghi đè phân vùng Parquet là yêu cầu kỹ thuật "
        "then chốt. Nếu quá trình ghi bị gián đoạn giữa chừng do sự cố nguồn điện hoặc tràn bộ nhớ, tệp Parquet đích có "
        "nguy cơ bị hỏng cấu trúc chân tệp. Vì vậy, kỹ thuật ghi nguyên tử qua tệp tạm rồi hoán đổi tên tệp ở cấp hệ điều "
        "hành kết hợp cơ chế khôi phục theo mốc ngày đóng vai trò quan trọng nhằm bảo đảm vận hành ổn định cho toàn bộ "
        "đường ống dữ liệu."
    )

    builder.add_h2("1.2. Cơ sở lý thuyết về vĩ mô, lan truyền ngành và vi cấu trúc thị trường")

    builder.add_h3("1.2.1. Đặc thù TTCK Việt Nam: biên độ giá ±7%, đòn bẩy ký quỹ và phái sinh VN30F1M")
    builder.add_p(
        "Cơ chế vận hành của TTCK Việt Nam [2] tạo ra ba đặc điểm cấu trúc chi phối trực tiếp rủi ro thanh khoản nội "
        "phiên. Thứ nhất, sàn HOSE phân chia ngày giao dịch thành các khung giờ riêng biệt gồm phiên định kỳ mở cửa ATO "
        "từ 09:00 đến 09:15, khớp lệnh liên tục sáng từ 09:15 đến 11:30, nghỉ trưa từ 11:30 đến 13:00, khớp lệnh liên tục "
        "chiều từ 13:00 đến 14:30 và phiên định kỳ đóng cửa ATC từ 14:30 đến 14:45 theo múi giờ Việt Nam, hình thành hồ "
        "sơ thanh khoản nội phiên dạng chữ U với mật độ khớp lệnh tập trung mạnh vào phiên ATC [25]. Thứ hai, biên độ "
        "dao động giá ±7% mỗi phiên trên HOSE tuy giúp hạn chế biến động tức thời trong ngày bình thường, song theo lý "
        "thuyết thực nghiệm về biên độ giá [17], khi cú sốc lớn xuất hiện cơ chế này lại gây ra hiệu ứng trì hoãn khám "
        "phá giá và can thiệp thanh khoản: cổ phiếu cơ sở bị khóa ở giá sàn không còn bên mua, đẩy nhu cầu phòng vệ "
        "chuyển nhanh sang thị trường hợp đồng tương lai VN30F1M. Thứ ba, tỷ trọng tham gia lớn của nhà đầu tư cá nhân "
        "kết hợp đòn bẩy ký quỹ dễ kích hoạt hiện tượng bán giải chấp tập trung vào buổi chiều khi giá chạm ngưỡng xử lý "
        "tài sản đảm bảo."
    )

    builder.add_h3("1.2.2. Chu kỳ tài chính toàn cầu, vòng xoáy thanh khoản và Absorption Ratio")
    builder.add_p(
        "Rủi ro thanh khoản trên các thị trường mới nổi chịu tác động đồng thời từ các nhân tố ngoại sinh toàn cầu và cơ "
        "chế tự khuếch đại nội tại. Nghiên cứu về chu kỳ tài chính toàn cầu [24] và các nhân tố kinh tế vĩ mô [7] chỉ ra "
        "rằng sự gia tăng mức độ e ngại rủi ro quốc tế qua chỉ số VIX cùng áp lực tăng giá đồng Đô la Mỹ qua chỉ số DXY "
        "và tỷ giá USD/VND làm thắt chặt điều kiện tài chính, rút hẹp dòng vốn ngoại và nâng cao xác suất xuất hiện các "
        "phiên giảm đuôi sâu trên thị trường cổ phiếu [8, 21]."
    )
    builder.add_p(
        "Ở phía nội tại thị trường, mô hình vòng xoáy thanh khoản [6] giải thích cơ chế phản hồi hai chiều giữa thanh "
        "khoản tài trợ và thanh khoản thị trường. Khi giá cổ phiếu sụt giảm mạnh, yêu cầu bổ sung tài sản đảm bảo ký quỹ "
        "buộc nhiều nhà đầu tư bán tháo đồng thời trên diện rộng, làm suy giảm sâu thanh khoản khớp lệnh và kéo tương "
        "quan giữa các nhóm ngành tăng vọt [12]. Để lượng hóa mức độ gắn kết chặt chẽ và tính dễ tổn thương cấu trúc của "
        "thị trường, chỉ số Tỷ lệ hấp thụ rủi ro AR [19] đo tỷ trọng phương sai được giải thích bởi một số ít thành phần "
        "chính đầu tiên trên ma trận hiệp phương sai lợi suất các ngành. Khi chỉ số AR tăng cao, lợi ích đa dạng hóa danh "
        "mục suy giảm và một cú sốc cục bộ có xu hướng lan truyền nhanh ra toàn thị trường."
    )

    builder.add_h3("1.2.3. Các chỉ báo vi cấu trúc từ dữ liệu khớp lệnh 1 phút")
    builder.add_p(
        "Trong điều kiện sử dụng dữ liệu khớp lệnh OHLCV 1 phút công khai mà không có sổ lệnh chờ cấp hai, lý thuyết vi "
        "cấu trúc cung cấp bốn nhóm thước đo bổ trợ lẫn nhau nhằm quan sát cả quá trình khám phá giá lẫn độ sâu thanh "
        "khoản nội phiên. Thứ nhất, độ lệch liên thị trường Basis giữa hợp đồng tương lai VN30F1M và chỉ số VN30 cùng độ "
        "lệch lợi suất của quỹ ETF E1VFVN30 phản ánh tốc độ dẫn truyền thông tin giữa phái sinh và cơ sở [14]. Trong ngày "
        "bình ổn, hoạt động kinh doanh chênh lệch giá giữ Basis dao động quanh vùng cân bằng; ngược lại, khi cổ phiếu cơ "
        "sở chịu áp lực bán mạnh hoặc bị khóa biên độ sàn ±7% [17], nhu cầu phòng vệ dồn sang phái sinh khiến Basis chiết "
        "khấu sâu và mở rộng biên độ mạnh."
    )
    builder.add_p(
        "Thứ hai, để ước lượng áp lực mua bán chủ động trực tiếp từ nến OHLCV, phương pháp phân loại khối lượng theo lô "
        "BVC [10] phân bổ khối lượng mỗi nến theo hàm phân phối tích lũy chuẩn của tỷ số lợi suất chuẩn hóa, từ đó xây "
        "dựng chỉ số độc hại dòng lệnh cuốn chiếu VPIN phản ánh mức độ mất cân bằng cung cầu một chiều trước khi thanh "
        "khoản suy kiệt. Thứ ba, ước lượng biến động Garman–Klass [13] khai thác đồng thời bốn mức giá mở, cao, thấp và "
        "đóng cửa trong mỗi phút, đạt hiệu quả thống kê vượt trội so với độ lệch chuẩn tính từ giá đóng cửa đơn thuần. "
        "Thứ tư, tỷ số kém thanh khoản Amihud [4] đo mức độ trượt giá tuyệt đối trên mỗi đơn vị giá trị giao dịch, kết "
        "hợp với đặc trưng bất đối xứng giá – khối lượng [16] và tính tụ cụm biến động [11] giúp phân biệt độ sâu thanh "
        "khoản giữa các nhóm cổ phiếu khác nhau."
    )

    builder.add_h2("1.3. Cơ sở lý thuyết về cảnh báo sớm và kiểm soát rò rỉ dữ liệu")

    builder.add_h3("1.3.1. Phương pháp tín hiệu KLR và cơ chế cảnh báo sớm có khả năng giải thích")
    builder.add_p(
        "Phương pháp tiếp cận tín hiệu do Kaminsky, Lizondo và Reinhart đề xuất [15] đánh giá năng lực cảnh báo của từng "
        "chỉ báo thông qua bảng phân loại 2×2 giữa tín hiệu nhị phân và sự kiện căng thẳng trong chân trời phía trước H, "
        "gồm bốn trạng thái là cảnh báo đúng, báo động giả, bỏ sót sự kiện và bình thường đúng. Từ bảng phân loại này, "
        "tỷ lệ phát hiện đúng TPR và tỷ lệ báo động giả FAR được tổng hợp thành tỷ số nhiễu trên tín hiệu NSR = FAR / TPR. "
        "Một chỉ báo chỉ mang giá trị dự báo thực sự khi NSR nhỏ hơn 1 và được gán trọng số tỷ lệ nghịch 1/NSR trong chỉ "
        "số cảnh báo tổng hợp."
    )
    builder.add_p(
        "Trong công tác quản trị rủi ro tài chính, phương pháp KLR sở hữu hai ưu thế nổi bật so với các mô hình phức tạp "
        "khó diễn giải. Thứ nhất, số lượng tham số gọn nhẹ giúp hạn chế nguy cơ quá khớp khi số lượng sự kiện cú sốc lịch "
        "sử còn ít. Thứ hai, cấu trúc tuyến tính có trọng số bảo đảm tính minh bạch giải trình: tại mỗi phút cảnh báo "
        "chuyển sang mức vàng hoặc đỏ, người sử dụng có thể quan sát trực tiếp những chỉ báo nào đang vượt ngưỡng để phân "
        "biệt giữa áp lực vĩ mô từ phiên trước với làn sóng bán tháo nội phiên đang diễn ra."
    )

    builder.add_h3("1.3.2. Kiểm soát rò rỉ dữ liệu chuỗi thời gian, đối chứng cơ sở và độ nhạy tần suất")
    builder.add_p(
        "Chuỗi thời gian tài chính mang tính tự tương quan mạnh và phân phối biến đổi theo từng chế độ thị trường. Do đó, "
        "những thao tác phổ biến trong phân tích dữ liệu tĩnh như chuẩn hóa bằng thống kê toàn mẫu, phân chia kiểm định "
        "chéo ngẫu nhiên hay ghép giá đóng cửa cuối ngày T vào phiên sáng cùng ngày T đều tạo ra sai lệch nhìn trước tương "
        "lai và làm phóng đại giả tạo hiệu năng mô hình. Khung kiểm chứng chuỗi thời gian của López de Prado [22] thiết "
        "lập bốn cơ chế kiểm soát bắt buộc gồm chuẩn hóa cuốn chiếu thuần quá khứ, chia tập nối tiếp theo trình tự thời "
        "gian, đặt khoảng đệm cách ly hậu chấn sau mỗi cú sốc để chặn rò rỉ tương quan nối đuôi và áp dụng độ trễ một "
        "phiên cho biến khung ngày khi ghép vào chuỗi nội phiên."
    )
    builder.add_p(
        "Bên cạnh việc kiểm soát rò rỉ dữ liệu, mọi hệ thống cảnh báo đề xuất cần được đặt trong phép kiểm định cắt bỏ "
        "từng phần để so sánh công bằng với mô hình đối chứng cổ điển như VaR lịch sử kết hợp độ biến động trượt [20], "
        "đồng thời thực hiện kiểm định độ nhạy giữa tần suất 1 phút và 5 phút nhằm đánh giá ảnh hưởng của nhiễu vi cấu "
        "trúc [26]. Toàn bộ mười nhóm công trình lý thuyết nền tảng được hệ thống hóa tại Bảng 1.1 và tích hợp trong "
        "khung nghiên cứu tổng thể tại Hình 1.2."
    )

    builder.add_table(
        "Bảng 1.1. Tổng hợp nền tảng các công trình lý thuyết gốc áp dụng trong khóa luận",
        ["Nhóm lĩnh vực", "Tài liệu gốc", "Vai trò ứng dụng trong khóa luận"],
        [
            ["Hạ tầng Lakehouse & BI", "[5, 18, 23]", "Kiến trúc 3 tầng Raw–Staging–Mart, lược đồ hình sao 4 Dim + 4 Fact, xử lý hướng cột DuckDB và Parquet ZSTD."],
            ["Chất lượng dữ liệu", "[9]", "Chuẩn hóa 6 chiều DAMA-DMBOK thành 8 quy tắc DQ-01..DQ-08, vùng cách ly và đối soát bảo toàn dòng."],
            ["Vĩ mô & Chu kỳ tài chính", "[7, 24]", "Đo chế độ áp lực ngoại sinh từ USD/VND, DXY, VIX trễ một phiên lên xác suất đuôi giảm VN-Index."],
            ["Thanh khoản & Biên độ giá", "[6, 17]", "Lý giải vòng xoáy giải chấp ký quỹ và hiện tượng trì hoãn khám phá giá, khóa sàn ±7% trên HOSE."],
            ["Lan truyền liên ngành", "[12, 19, 21]", "Tính Absorption Ratio theo phân tích thành phần chính 60 phiên trên 8 chỉ số ngành ICB HOSE."],
            ["Liên phân khúc & Nội phiên", "[14, 16, 25]", "Phân tích Basis giữa VN30F1M và VN30, lệch quỹ ETF E1VFVN30 và hồ sơ thanh khoản chữ U."],
            ["Dòng lệnh độc hại 1m", "[10]", "Ước lượng khối lượng mua bán chủ động BVC và chỉ số VPIN cuốn chiếu 50 nến từ dữ liệu 1 phút."],
            ["Biến động & Thanh khoản 1m", "[4, 8, 11, 13]", "Đo biến động Garman–Klass, độ kém thanh khoản Amihud, phân phối đuôi béo và tụ cụm biến động."],
            ["Cảnh báo sớm & Đối chứng", "[15, 20]", "Xây dựng cảnh báo KLR trọng số 1/NSR ba mức, đối chứng với VaR lịch sử và biến động trượt."],
            ["Chống rò rỉ & Độ nhạy", "[22, 26]", "Áp dụng trễ một phiên, chia nối tiếp, cách ly 5 phiên hậu chấn và kiểm định độ nhạy 1m so với 5m."],
        ],
        source="Nguồn: Tổng hợp của tác giả từ danh mục tài liệu tham khảo [4]–[26].",
        col_widths=[3.4, 2.4, 9.7],
    )

    builder.add_figure(
        paths["diag_1_1"],
        "Hình 1.2. Khung nghiên cứu tổng thể và cơ chế lan truyền rủi ro thanh khoản bốn tầng",
        "Nguồn: Tổng hợp khung phân tích của tác giả.",
        width_cm=15.0,
    )

    builder.add_h2("1.4. Tổng quan nghiên cứu liên quan, khảo sát thị trường và khoảng trống nghiên cứu")
    builder.add_p(
        "Các công trình thực nghiệm trong và ngoài nước liên quan trực tiếp đến đề tài tập trung theo bốn nhánh chính như "
        "tổng hợp tại Bảng 1.2. Ở nhánh thứ nhất về liên thông giữa cơ sở, phái sinh và quỹ ETF [14, 17], nhiều nghiên "
        "cứu chỉ ra thị trường phái sinh thường phản ứng nhanh hơn thị trường cơ sở trong các giai đoạn biến động mạnh, "
        "nhưng các khảo cứu tại Việt Nam chủ yếu dừng ở tần suất ngày hoặc khai thác từ một nguồn dữ liệu đơn lẻ. Ở nhánh "
        "thứ hai về tác động vĩ mô và lan truyền liên ngành [12, 19, 21, 24], các công trình khẳng định vai trò của rủi "
        "ro toàn cầu và sự co cụm tương quan ngành, song chưa tích hợp cơ chế khóa trễ một phiên để hỗ trợ lọc nhiễu cho "
        "các tín hiệu vi cấu trúc cấp phút."
    )
    builder.add_p(
        "Ở nhánh thứ ba về cảnh báo sớm và vi cấu trúc tần suất cao [4, 10, 15, 22, 26], lý thuyết đã cung cấp đầy đủ bộ "
        "chỉ báo chuẩn hóa, nhưng nhiều ứng dụng thực nghiệm còn thiếu quy trình kiểm định ngoài mẫu nối tiếp, thiếu khoảng "
        "đệm cách ly hậu chấn hoặc chưa thực hiện kiểm định cắt bỏ từng phần để đo lường riêng đóng góp của từng tầng thông "
        "tin. Ở nhánh thứ tư về hạ tầng dữ liệu mở [5, 9, 18, 23], hiệu quả của DuckDB kết hợp Parquet đã được ghi nhận "
        "rộng rãi, song còn ít hệ thống mẫu tích hợp đồng thời sổ quản lý mã băm SHA-256, đối soát chéo đa nguồn và kiểm "
        "thử tăng tải trên dữ liệu chứng khoán Việt Nam."
    )

    builder.add_table(
        "Bảng 1.2. Tổng quan bốn nhánh nghiên cứu liên quan và khoảng trống nghiên cứu",
        ["Nhánh nghiên cứu", "Tài liệu tiêu biểu", "Đóng góp chính đã có", "Khoảng trống nghiên cứu tại Việt Nam"],
        [
            ["1. Liên thông Cơ sở – Phái sinh", "[14, 17]", "Phái sinh dẫn dắt khám phá giá; biên độ trần–sàn làm trì hoãn khám phá giá.", "Thiếu phân tích đồng bộ Basis 1m và khóa sàn ±7% qua nhiều cú sốc với dữ liệu đối soát đa nguồn."],
            ["2. Vĩ mô & Lan truyền ngành", "[12, 19, 21, 24]", "Chu kỳ tài chính toàn cầu chi phối dòng vốn; AR đo tính dễ tổn thương ngành.", "Chưa ghép có kiểm soát trễ một phiên giữa Vĩ mô và AR 8 ngành ICB với tín hiệu nội phiên 1m."],
            ["3. Vi cấu trúc 1m & EWS", "[4, 10, 15, 22, 26]", "BVC/VPIN đo dòng lệnh độc hại; KLR minh bạch; cách ly hậu chấn kiểm soát rò rỉ.", "Ít nghiên cứu khóa cứng tham số ngoài mẫu, kiểm định cắt bỏ từng phần và đo độ nhạy 1m vs 5m."],
            ["4. Hạ tầng Lakehouse mở", "[5, 9, 18, 23]", "DuckDB, Parquet và lược đồ hình sao tối ưu thời gian và RAM cho chuỗi thời gian.", "Thiếu hệ thống mẫu mở hoàn chỉnh có SHA-256, vùng cách ly, Pytest và đo tăng tải nhiều mức."],
        ],
        source="Nguồn: Tổng hợp của tác giả.",
        col_widths=[3.0, 2.3, 4.9, 5.3],
    )

    builder.add_p(
        "Song song với tổng quan học thuật, nghiên cứu khảo sát thực tế ba nhóm sản phẩm dữ liệu chứng khoán phổ biến tại "
        "Việt Nam gồm FireAnt gói Pro và Cao cấp, Fialda FData và FiinTrade hoặc FiinPro-X (Bảng 1.3). Các nền tảng "
        "thương mại này đáp ứng tốt nhu cầu theo dõi bảng giá trực tuyến hoặc phân tích báo cáo tài chính doanh nghiệp, "
        "nhưng vẫn để ngỏ khoảng trống cho một hạ tầng mở chi phí bằng 0 có đối soát đa nguồn, lưu trữ Parquet chuẩn lược "
        "đồ hình sao và cảnh báo rủi ro thanh khoản bốn tầng có kiểm chứng ngoài mẫu."
    )

    builder.add_table(
        "Bảng 1.3. So sánh định vị giữa hệ thống nghiên cứu và các sản phẩm thương mại tại Việt Nam",
        ["Tiêu chí", "FireAnt Pro / Cao cấp", "Fialda FData", "FiinTrade / FiinPro-X", "Hệ thống nghiên cứu"],
        [
            ["Chi phí tham khảo", "3,83–5,75 triệu/năm", "1,62–3,50 triệu/năm", "~400 USD/tháng/tài khoản", "0 đồng (mã nguồn mở cục bộ)"],
            ["Lịch sử 1m phái sinh", "Giới hạn 3–12 tháng", "Hạn chế theo gói", "Thiên về dữ liệu ngày & BCTC", "Đóng băng 3 kỳ sốc 2024–2025"],
            ["Kiểm soát đa nguồn", "Đơn nguồn đóng kín", "Đơn nguồn đóng kín", "Nguồn định chế đóng kín", "Đối soát 4 nguồn công khai"],
            ["Cảnh báo rủi ro", "Ngưỡng giá kỹ thuật đơn mã", "Bộ lọc kỹ thuật đơn mã", "Chấm điểm cơ bản doanh nghiệp", "EWS 4 tầng KLR 3 mức giải thích được"],
            ["Kiểm soát rò rỉ", "Không công bố", "Không công bố", "Không áp dụng EWS 1m", "Trễ T-1, cách ly 5 phiên, OOS"],
            ["Tích hợp nội bộ", "Hạn chế qua giao diện web", "Xuất tệp hạn chế", "API định chế chi phí cao", "8 bảng Parquet, DuckDB & Power BI"],
        ],
        source="Nguồn: Khảo sát công khai tính năng và biểu phí sản phẩm giai đoạn 2025–2026 của tác giả.",
        col_widths=[2.7, 3.0, 2.8, 3.3, 3.7],
    )

    builder.add_h2("1.5. Ngăn xếp công nghệ và công cụ triển khai")
    builder.add_p(
        "Để hiện thực hóa kiến trúc dữ liệu mở không phát sinh chi phí bản quyền nhưng vẫn đáp ứng chuẩn mực kỹ thuật phần "
        "mềm và khả năng kiểm toán khoa học, hệ thống lựa chọn một ngăn xếp công nghệ gọn nhẹ, hoàn toàn mã nguồn mở ở "
        "lớp xử lý lõi và tương thích trực tiếp với công cụ trình diễn nghiệp vụ. Ở tầng điều phối và xử lý phân tích, "
        "ngôn ngữ Python 3.13 kết hợp các thư viện Pandas, NumPy, SciPy và Scikit-learn đảm nhiệm thu thập API, chuẩn hóa "
        "lược đồ, phân tích thành phần chính cho chỉ số AR, tính toán BVC/VPIN, thực thi các kiểm định phi tham số và đánh "
        "giá mô hình cảnh báo sớm. Ở tầng lưu trữ, Apache Parquet nén ZSTD thông qua PyArrow được dùng đồng nhất cho vùng "
        "Staging, vùng cách ly và toàn bộ 8 bảng lược đồ hình sao nhằm bảo toàn chặt chẽ kiểu dữ liệu thời gian và tiết "
        "kiệm trên 82% dung lượng lưu trữ."
    )
    builder.add_p(
        "Ở tầng truy vấn và quản trị trạng thái, DuckDB [23] vừa lưu trữ cơ sở dữ liệu kiểm toán etl_manifest.duckdb chứa "
        "mã băm SHA-256 và nhật ký đối soát, vừa thực thi các truy vấn phân tích hướng cột trực tiếp trên tệp Parquet mà "
        "không cần cài đặt máy chủ cơ sở dữ liệu độc lập. Song song đó, tệp cấu hình YAML giúp tập trung hóa toàn bộ tham "
        "số hệ thống, Pytest tự động hóa 18 ca kiểm thử đơn vị và hồi quy, các thư viện psutil và tracemalloc bảo đảm đo "
        "đạc minh bạch bộ nhớ khi đánh giá hiệu năng, còn Power BI Desktop cùng Power Query M và hơn 40 công thức DAX "
        "đảm nhận tầng trình diễn nghiệp vụ trên bốn trang báo cáo. Tổng hợp chi tiết ngăn xếp công nghệ và vai trò từng "
        "thành phần được trình bày tại Bảng 1.4."
    )
    builder.add_table(
        "Bảng 1.4. Tổng hợp ngăn xếp công nghệ, phiên bản và vai trò trong hệ thống",
        ["Lớp kiến trúc", "Công cụ / Thư viện", "Vai trò chính trong khóa luận", "Chi phí bản quyền"],
        [
            ["Điều phối & ETL", "Python 3.13, PyYAML, Requests", "Thu thập API 4 nguồn, chuẩn hóa lược đồ, điều phối CLI main.py", "0 đồng (Mã nguồn mở)"],
            ["Lưu trữ hướng cột", "Apache Parquet ZSTD, PyArrow", "Lưu trữ tầng Staging, vùng cách ly và 8 bảng lược đồ hình sao", "0 đồng (Mã nguồn mở)"],
            ["Truy vấn & Manifest", "DuckDB [23]", "Quản trị etl_manifest.duckdb (SHA-256) và truy vấn phân tích cột", "0 đồng (Mã nguồn mở)"],
            ["Phân tích & EWS", "Pandas, NumPy, SciPy, Scikit-learn", "Tính AR PCA, BVC/VPIN, GK, Amihud, mô hình KLR và kiểm định", "0 đồng (Mã nguồn mở)"],
            ["Kiểm thử & Đo đạc", "Pytest, psutil, tracemalloc", "18 ca kiểm thử tự động, tiêm lỗi có nhãn và đo tăng tải 1x → 10x", "0 đồng (Mã nguồn mở)"],
            ["Trực quan hóa BI", "Power BI Desktop, Power Query M, DAX", "Kết nối trực tiếp Parquet lược đồ hình sao và dựng 4 trang báo cáo", "0 đồng (Bản Desktop)"],
        ],
        source="Nguồn: Hồ sơ môi trường thực nghiệm của tác giả (requirements.txt).",
        col_widths=[2.9, 3.8, 6.2, 2.6],
    )

    builder.add_h1("TIỂU KẾT CHƯƠNG 1", page_break=False)
    builder.add_p(
        "Chương 1 đã xây dựng hệ thống cơ sở lý luận liên ngành và tổng quan nghiên cứu làm nền tảng khoa học cho toàn bộ "
        "khóa luận. Ở trụ cột kỹ thuật dữ liệu, chương đã làm rõ lợi thế của kiến trúc hồ dữ liệu phân tầng Medallion kết "
        "hợp mô hình lược đồ hình sao, định dạng lưu trữ hướng cột Parquet nén ZSTD và động cơ phân tích nhúng DuckDB "
        "trong xử lý chuỗi thời gian tài chính đa nguồn. Đồng thời, sáu chiều chất lượng dữ liệu theo chuẩn DAMA-DMBOK "
        "cùng các nguyên tắc lũy đẳng, tách cách ly lỗi tường minh, ghi nguyên tử và đối soát chéo đa nguồn đã được xác "
        "lập như điều kiện tiên quyết để bảo đảm tính kiểm toán và tái lập của hệ thống."
    )
    builder.add_p(
        "Ở trụ cột tài chính định lượng, Chương 1 đã hệ thống hóa cơ chế hình thành và lan truyền rủi ro thanh khoản trên "
        "TTCK Việt Nam dưới tác động đồng thời của chu kỳ tài chính toàn cầu, vòng xoáy giải chấp ký quỹ, hiện tượng co "
        "cụm tương quan liên ngành đo bằng Absorption Ratio và đặc thù biên độ giá ±7% trên sàn HOSE. Từ hạn chế không có "
        "sổ lệnh chờ cấp hai trong dữ liệu công khai, chương đã biện luận lựa chọn bốn nhóm chỉ báo vi cấu trúc bổ trợ "
        "từ nến 1 phút gồm Basis và lệch ETF, dòng lệnh BVC/VPIN, biến động Garman–Klass và độ kém thanh khoản Amihud, "
        "gắn liền với phương pháp tín hiệu cảnh báo sớm KLR có khả năng giải thích và bốn cơ chế kiểm soát rò rỉ dữ liệu "
        "chuỗi thời gian."
    )
    builder.add_p(
        "Thông qua tổng quan bốn nhánh nghiên cứu liên quan cùng khảo sát thực tế các nền tảng dữ liệu thương mại phổ biến "
        "tại Việt Nam, Chương 1 đã chỉ rõ khoảng trống nghiên cứu kép: thị trường còn thiếu một hạ tầng dữ liệu mở chi phí "
        "thấp có đối soát đa nguồn, đồng thời thiếu các kiểm chứng cảnh báo sớm thanh khoản cấp phút tuân thủ nghiêm ngặt "
        "kỷ luật chống rò rỉ dữ liệu ngoài mẫu qua nhiều dạng cú sốc khác nhau. Ngăn xếp công nghệ mã nguồn mở tại Mục 1.5 "
        "là cầu nối trực tiếp để cụ thể hóa thiết kế dữ liệu, kiến trúc đường ống, công thức chỉ báo và quy trình thực "
        "nghiệm chi tiết tại Chương 2."
    )


def add_chapter2(builder: Any, paths: Dict[str, Any]) -> None:
    builder.add_h1("CHƯƠNG 2: DỮ LIỆU VÀ PHƯƠNG PHÁP", page_break=True)

    # =========================================================================
    # 2.1. NGUỒN DỮ LIỆU & QUY TRÌNH THU THẬP
    # =========================================================================
    builder.add_h2("2.1. Nguồn dữ liệu bốn tầng, quy trình thu thập và thiết kế chọn mẫu")

    builder.add_h3("2.1.1. Quy trình thu thập dữ liệu từ bốn nguồn công khai và đóng băng dữ liệu thô")
    builder.add_p(
        "Trước khi xây dựng đường ống xử lý, nghiên cứu thực hiện bước khảo sát kỹ thuật tại Cổng kiểm soát 1 đối với "
        "các giao diện dữ liệu công khai trên TTCK Việt Nam và quốc tế nhằm đánh giá độ ổn định kết nối, chiều sâu lịch "
        "sử nến 1 phút giai đoạn 2024–2025 và quyền truy cập hợp pháp không yêu cầu khóa trả phí. Kết quả khảo sát loại "
        "bỏ ba nguồn không đáp ứng tiêu chuẩn kỹ thuật gồm TCBS do thường xuyên giới hạn truy cập công khai, FRED do độ "
        "trễ cập nhật tỷ giá Việt Nam và yêu cầu đăng ký khóa API, cùng VNDirect FInfo v4 do giới hạn cửa sổ lịch sử nến "
        "phút công khai. Bốn nguồn đạt yêu cầu được khai báo tập trung trong tệp cấu hình pipeline_config.yaml như trình "
        "bày tại Bảng 2.1: Yahoo Finance Chart API cho Tầng 1, DNSE Entrade Chart API làm nguồn chính Tầng 2 kết hợp "
        "VNDirect DChart API làm nguồn đối soát và dự phòng, Vietcap VCI Trading API cho Tầng 3 và làm nguồn chính Tầng "
        "4, đồng thời thu thập song song VN30F1M và VN30 khung 1 phút từ DNSE để đối soát chéo đa nguồn."
    )
    builder.add_p(
        "Tác vụ thu thập trong mô-đun download_task.py thông qua lớp khách api_clients.py phân đoạn cửa sổ truy vấn theo "
        "từng chu kỳ ba tháng, chuẩn hóa tiêu đề HTTP, chèn thời gian giãn cách giữa các yêu cầu liên tiếp và tự động thử "
        "lại tối đa ba lần theo lũy thừa khi gặp lỗi mạng tạm thời hoặc mã phản hồi quá tải. Toàn bộ phản hồi JSON thô "
        "được ghi nguyên vẹn không chỉnh sửa vào cây thư mục phân tầng data/raw/, tính ngay mã băm mật mã SHA-256 theo "
        "từng khối byte và đăng ký kèm đường dẫn nguồn cùng dấu thời gian tải vào bảng etl_manifest trong cơ sở dữ liệu "
        "etl_manifest.duckdb. Tổng cộng 61 tệp nguồn thực tế gồm 60 tệp chuỗi thời gian bốn tầng và 1 tệp danh mục phân "
        "ngành ICB được đóng băng hoàn chỉnh, bảo đảm mọi bước xử lý, kiểm thử và phân tích về sau có thể tái lập hoàn "
        "toàn ngoại tuyến."
    )

    builder.add_table(
        "Bảng 2.1. Đặc tả nguồn dữ liệu bốn tầng và cấu hình thu thập",
        ["Tầng dữ liệu", "Nguồn chính & Đối soát", "Tần suất & Thời gian", "Danh mục mã thu thập", "Vai trò phân tích"],
        [
            ["Tầng 1: Vĩ mô", "Yahoo Finance Chart API", "1D (2023–2025)", "USD/VND (VND=X), DXY (DX-Y.NYB), CBOE VIX (^VIX)", "Biến áp lực ngoại sinh trễ T-1"],
            ["Tầng 2: Thị trường", "DNSE (đối soát & bổ khuyết VNDirect)", "1D (2023–2025)", "VNINDEX, VN30, HNX, HNX30, UPCOM, VN30F1M, E1VFVN30", "Phân tích đuôi béo, tụ cụm & Basis 1D"],
            ["Tầng 3: 8 Ngành ICB", "VCI API", "1D (2023–2025)", "VNFIN, VNREAL, VNMAT, VNIND, VNCONS, VNIT, VNENE, VNHEAL", "Tính Absorption Ratio PCA 60 phiên"],
            ["Tầng 4: Vi cấu trúc 1m", "VCI (đối soát DNSE: VN30F1M, VN30)", "1m trên 3 kỳ sự kiện (186 phiên)", "VN30F1M, VN30, E1VFVN30 và 8 cổ phiếu đại diện HOSE", "Tính chỉ báo 1m & chạy EWS"],
        ],
        source="Nguồn: Cấu hình pipeline_config.yaml của khóa luận.",
        col_widths=[2.7, 3.0, 2.7, 3.9, 3.2],
    )

    builder.add_h3("2.1.2. Tiêu chí lựa chọn 4 nhóm cổ phiếu đại diện và ba sự kiện cú sốc lịch sử")
    builder.add_p(
        "Đối với dữ liệu Tầng 4 khung 1 phút, bên cạnh ba công cụ liên phân khúc là VN30, VN30F1M và E1VFVN30, nghiên cứu "
        "chọn mẫu phân tầng tám cổ phiếu niêm yết trên sàn HOSE đại diện cho bốn nhóm cấu trúc thanh khoản và độ nhạy rủi "
        "ro khác nhau. Nhóm 1 gồm VCB và FPT đại diện cho cổ phiếu trụ dẫn dắt vốn hóa lớn có độ sâu thanh khoản cao và "
        "tác động mạnh lên chỉ số VN30. Nhóm 2 gồm SSI và HPG đại diện cho nhóm nhạy đòn bẩy ký quỹ và chu kỳ, thường bộc "
        "lộ áp lực bán giải chấp sớm khi thị trường điều chỉnh. Nhóm 3 gồm VHM và NVL đại diện cho nhóm bất động sản biến "
        "động mạnh, dễ chạm biên độ sàn ±7% trong các đợt căng thẳng tín dụng. Nhóm 4 gồm GMD và VHC đại diện cho nhóm "
        "công nghiệp và xuất khẩu có thanh khoản mỏng hơn, nhạy trực tiếp với biến động tỷ giá USD/VND và chính sách thuế "
        "quan. Danh mục chi tiết 11 mã Tầng 4 được tổng hợp tại Bảng 2.2."
    )
    builder.add_table(
        "Bảng 2.2. Danh mục 11 mã dữ liệu Tầng 4 khung 1 phút phân theo phân khúc và nhóm thanh khoản",
        ["Mã chứng khoán", "Phân khúc / Sàn", "Nhóm phân tầng", "Đơn vị giá nguồn", "Vai trò trong mô hình phân tích"],
        [
            ["VN30F1M", "Phái sinh (HNX)", "Liên phân khúc", "Điểm (×100.000đ)", "Tính Basis, dòng lệnh phái sinh và đối soát VCI–DNSE"],
            ["VN30", "Chỉ số (HOSE)", "Liên phân khúc", "Điểm chỉ số", "Trục thời gian chuẩn EWS và tham chiếu Basis/ETF"],
            ["E1VFVN30", "Quỹ ETF (HOSE)", "Liên phân khúc", "VND (VCI)", "Đo độ lệch giá quỹ ETF so với rổ chỉ số VN30"],
            ["VCB, FPT", "Cổ phiếu (HOSE)", "Nhóm 1: Trụ dẫn dắt", "VND (VCI)", "Đại diện vốn hóa lớn, thanh khoản sâu, ảnh hưởng chỉ số"],
            ["SSI, HPG", "Cổ phiếu (HOSE)", "Nhóm 2: Nhạy ký quỹ", "VND (VCI)", "Đại diện cổ phiếu chu kỳ, tỷ trọng ký quỹ cao, nhạy giải chấp"],
            ["VHM, NVL", "Cổ phiếu (HOSE)", "Nhóm 3: BĐS biến động", "VND (VCI)", "Đại diện nhóm dễ chạm biên độ sàn ±7% khi căng thẳng tín dụng"],
            ["GMD, VHC", "Cổ phiếu (HOSE)", "Nhóm 4: Xuất khẩu/CN", "VND (VCI)", "Đại diện thanh khoản mỏng hơn, nhạy tỷ giá và thuế quan"],
        ],
        source="Nguồn: Thiết kế chọn mẫu phân tầng trong pipeline_config.yaml.",
        col_widths=[2.5, 2.7, 3.0, 2.5, 4.8],
    )
    builder.add_p(
        "Ba sự kiện cú sốc lịch sử tại Bảng 2.3 được lựa chọn theo ba tiêu chí khách quan: đều thuộc nhóm bốn phiên sụt "
        "giảm mạnh nhất của VN-Index giai đoạn 2023–2025, có đủ dữ liệu nến 1 phút liên tục trong cửa sổ ba tháng xung "
        "quanh ngày sốc với tổng cộng 186 phiên giao dịch, và đại diện cho ba cơ chế kích hoạt khác nhau gồm áp lực tỷ "
        "giá, cú sốc thuế quan công bố qua đêm và giải chấp ký quỹ nội tại. Trình tự thời gian giữa ba kỳ cho phép gán Sự "
        "kiện 1 làm tập hiệu chuẩn duy nhất, Sự kiện 2 làm tập kiểm định ngoài mẫu đợt hai và Sự kiện 3 làm tập kiểm định "
        "mù độc lập."
    )

    builder.add_table(
        "Bảng 2.3. Thiết kế ba sự kiện cú sốc lịch sử và phân vai kiểm định ngoài mẫu",
        ["Mã sự kiện", "Ngày sốc", "Cửa sổ dữ liệu 1m", "Bản chất cú sốc & Mức giảm VN-Index", "Vai trò trong quy trình kiểm định [22]"],
        [
            ["E1_2024_04", "15/04/2024", "01/03–31/05/2024 (62 phiên)", "Áp lực tỷ giá USD/VND & DXY (VN-Index -4,70%)", "Hiệu chuẩn ngưỡng, trọng số 1/NSR & duy trì"],
            ["E2_2025_04", "03/04/2025", "01/03–31/05/2025 (61 phiên)", "Thuế quan đối ứng Hoa Kỳ công bố qua đêm (-6,68%)", "Kiểm định ngoài mẫu đợt 2 (tham số khóa cứng)"],
            ["E3_2025_10", "20/10/2025", "01/09–30/11/2025 (63 phiên)", "Giải chấp ký quỹ nội tại, >100 mã sàn (-5,47%)", "Kiểm định mù độc lập (tham số khóa cứng)"],
        ],
        source="Nguồn: Thiết kế nghiên cứu của tác giả dựa trên dữ liệu thực tế giai đoạn 2023–2025.",
        col_widths=[2.2, 2.0, 3.2, 4.5, 3.6],
    )

    # =========================================================================
    # 2.2. KIẾN TRÚC, CHUẨN HÓA TRƯỜNG DỮ LIỆU, DQ & BENCHMARK
    # =========================================================================
    builder.add_h2("2.2. Kiến trúc hệ thống, chuẩn hóa trường dữ liệu và quản trị chất lượng")

    builder.add_h3("2.2.1. Kiến trúc đường ống ba tầng và lược đồ hình sao tám bảng Parquet")
    builder.add_p(
        "Đường ống dữ liệu được tổ chức theo mô hình các tác vụ tách rời điều phối thống nhất qua giao diện dòng lệnh "
        "main.py theo trình tự download → ingest → reconcile → mart → analyze → bench thông qua lớp điều phối mỏng "
        "pipeline.py. Kiến trúc tổng thể ba tầng lưu trữ gồm tầng dữ liệu thô, tầng chuẩn hóa kèm vùng cách ly và tầng "
        "dữ liệu phân tích lược đồ hình sao được minh họa tại Hình 2.1. Toàn bộ tầng phân tích trong thư mục data/mart/ "
        "được lưu bằng định dạng Apache Parquet nén ZSTD gồm 4 bảng chiều và 4 bảng sự kiện (Hình 2.2 và Bảng 2.4), cho "
        "phép DuckDB và Power BI truy vấn trực tiếp theo quan hệ một–nhiều một chiều mà không phát sinh nhân bản dòng."
    )

    if paths["arch_img"].exists():
        builder.add_figure(
            paths["arch_img"],
            "Hình 2.1. Kiến trúc tổng thể hệ thống tích hợp dữ liệu đa phân khúc và cảnh báo sớm",
            "Nguồn: Thiết kế kiến trúc hệ thống của tác giả.",
            width_cm=15.0,
        )

    builder.add_figure(
        paths["diag_2_2"],
        "Hình 2.2. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện Parquet",
        "Nguồn: Thiết kế mô hình dữ liệu chuẩn hóa của tác giả (03_Mo_Hinh_Du_Lieu_va_Data_Dictionary.md).",
        width_cm=15.0,
    )

    builder.add_table(
        "Bảng 2.4. Lược đồ hình sao gồm 4 bảng Chiều và 4 bảng Sự kiện trong data/mart/",
        ["Tên bảng Parquet", "Vai trò", "Hạt dữ liệu", "Khóa chính / Ngoại", "Nội dung chính"],
        [
            ["dim_date", "Bảng Chiều", "1 ngày lịch (2023–2025)", "PK: trade_date", "Năm, quý, tháng, thứ, cờ ngày giao dịch"],
            ["dim_symbol", "Bảng Chiều", "1 mã chuẩn hóa (18 mã)", "PK: symbol; FK: sector_index", "Sàn, phân khúc, nhóm CP, đơn vị giá"],
            ["dim_sector_icb", "Bảng Chiều", "1 chỉ số ngành (8 ngành)", "PK: sector_index", "Tên ngành tiếng Việt/Anh, nhóm rủi ro"],
            ["dim_event_phase", "Bảng Chiều", "1 sự kiện (3 kỳ sốc)", "PK: event_id", "Ngày sốc, phạm vi ngày, mốc cách ly"],
            ["mart_macro_market_1d", "Sự kiện (1D)", "1 ngày × 1 mã Tầng 1–2", "PK: (trade_date, symbol)", "Giá đóng cửa, lợi suất log, vol 20D, z-score 60D"],
            ["mart_sector_1d", "Sự kiện (1D)", "1 ngày × 1 ngành ICB", "PK: (trade_date, sector_index)", "Absorption Ratio 60D, ΔAR, số ngành giảm >2%"],
            ["mart_microstructure_1m", "Sự kiện (1m)", "1 phút × 1 mã Tầng 4", "PK: (bucket_1m, symbol)", "OHLCV, Basis, lệch ETF, BVC/VPIN, GK, Amihud"],
            ["mart_ews_1m", "Sự kiện (1m)", "1 phút thị trường", "PK: bucket_1m", "Điểm cơ sở/M1/M2, mức đèn, lý do, ngày T-1"],
        ],
        source="Nguồn: Từ điển dữ liệu chuẩn hóa của khóa luận.",
        col_widths=[3.2, 2.3, 2.9, 3.0, 4.1],
    )

    builder.add_h3("2.2.2. Chi tiết chuẩn hóa từng trường dữ liệu, vòng đời trạng thái và đối soát đa nguồn")
    builder.add_p(
        "Để xử lý triệt để các bất đồng nhất giữa bốn nhà cung cấp API, tầng chuyển đổi trong src/transformers/ thực hiện "
        "chuẩn hóa tường minh theo bốn nhóm trường dữ liệu chính. Trước hết về định danh nguồn và tài sản, mọi mã chứng "
        "khoán ở các trường source, symbol và segment được đưa về chữ in hoa, ánh xạ thống nhất sang các phân khúc chuẩn "
        "gồm vĩ mô, chỉ số, phái sinh, quỹ ETF và cổ phiếu cơ sở cùng bốn nhóm thanh khoản trong bảng dim_symbol. Tiếp "
        "theo về thời gian và khung phiên, dấu thời gian Unix từ bốn nguồn được quy đổi đồng nhất về múi giờ "
        "Asia/Ho_Chi_Minh, làm tròn phút để tạo khóa bucket_1m, tách ngày giao dịch trade_date và gán nhãn khung giờ "
        "session_slot gồm ATO (09:00–09:14), phiên sáng (09:15–11:30), phiên chiều (13:00–14:29) và ATC (14:30–14:45); "
        "mọi nến rơi ngoài các khoảng này bị đánh dấu ngoài phiên để quy tắc DQ-05 cách ly."
    )
    builder.add_p(
        "Đối với đơn vị giá ở bốn trường OHLC, khảo sát thực nghiệm cho thấy nguồn VCI trả giá cổ phiếu và quỹ ETF theo "
        "đơn vị đồng Việt Nam, chẳng hạn 46.700, trong khi DNSE và VNDirect trả theo đơn vị nghìn đồng là 46,7; riêng các "
        "chỉ số thị trường, tám chỉ số ngành và hợp đồng tương lai VN30F1M đều tính theo điểm. Do đó, bộ chuyển đổi áp "
        "dụng quy tắc DQ-06 nhân hệ số 1.000 đối với cổ phiếu và ETF từ DNSE hoặc VNDirect, đồng thời giữ nguyên đơn vị "
        "điểm cho chỉ số, phái sinh và dữ liệu VCI. Cuối cùng đối với khối lượng và giá trị giao dịch, khối lượng khớp "
        "lệnh được ép kiểu số không âm; giá trị giao dịch ước tính bằng tích giá đóng cửa với khối lượng đối với cổ phiếu "
        "và ETF, còn đối với VN30F1M nhân thêm hệ số chuẩn 100.000 đồng mỗi điểm chỉ số; mỗi bản ghi đều gắn mã lô nạp "
        "ingest_batch_id liên kết ngược về sổ etl_manifest."
    )
    builder.add_p(
        "Vòng đời nạp dữ liệu được quản trị tập trung bằng mô-đun FileRegistry trên DuckDB. Mỗi tệp nguồn có khóa định "
        "danh duy nhất và mã băm SHA-256, đi qua các trạng thái đã tải, đang xử lý và đã nạp thành công hoặc lỗi. Khi "
        "chạy lại ở chế độ gia tăng, hàm kiểm tra mã băm tự động bỏ qua mọi tệp đã nạp trước đó có SHA-256 không đổi, bảo "
        "đảm tính lũy đẳng tuyệt đối với sai lệch bằng 0. Khi ghi phân vùng Parquet mới, bộ nạp ghi ra tệp tạm trong cùng "
        "thư mục rồi hoán đổi nguyên tử bằng lệnh os.replace() ở cấp hệ điều hành để ngăn ngừa hỏng tệp khi gặp sự cố "
        "gián đoạn. Lệnh khôi phục theo ngày cho phép tìm lô nạp hợp lệ gần nhất không muộn hơn ngày chỉ định để đưa vùng "
        "Staging trở về trạng thái trước đó. Ở tầng phân tích khung ngày, hệ thống thực thi cơ chế bổ khuyết đa nguồn: "
        "ưu tiên nguồn chính DNSE và tự động lấy dữ liệu từ VNDirect cho các phiên bị khuyết, đặc biệt là phiên VN30 ngày "
        "03/04/2025. Từ điển tóm tắt các trường đầu ra cốt lõi của hai bảng sự kiện khung 1 phút được tổng hợp tại Bảng 2.5."
    )

    builder.add_table(
        "Bảng 2.5. Từ điển tóm tắt các trường dữ liệu cốt lõi của mart_microstructure_1m và mart_ews_1m",
        ["Bảng Mart", "Tên trường", "Kiểu dữ liệu", "Ý nghĩa & Quy tắc kiểm soát"],
        [
            ["mart_microstructure_1m", "bucket_1m, symbol", "TIMESTAMP, VARCHAR", "Khóa chính duy nhất không trùng lặp; múi giờ UTC+7"],
            ["mart_microstructure_1m", "log_return_1m", "DOUBLE", "Lợi suất log nội phiên tách theo từng ngày, không nối qua đêm"],
            ["mart_microstructure_1m", "basis_pts, basis_bps", "DOUBLE", "Chênh lệch VN30F1M − VN30 theo điểm và điểm cơ bản"],
            ["mart_microstructure_1m", "bvc_ofi, vpin_rolling", "DOUBLE", "Mất cân bằng mua–bán [-1, +1] và VPIN cuốn chiếu 50 nến [0, 1]"],
            ["mart_microstructure_1m", "gk_volatility_bps, amihud_illiq", "DOUBLE", "Biến động Garman–Klass và độ kém thanh khoản Amihud"],
            ["mart_microstructure_1m", "is_zero_range_bar", "BOOLEAN", "Cờ khóa biên độ |High − Low| ≤ 10⁻⁹, phản ánh khóa sàn ±7%"],
            ["mart_ews_1m", "macro_lag_date, sector_lag_date", "DATE", "Ngày nguồn Vĩ mô và Ngành ghép vào; bắt buộc < trade_date"],
            ["mart_ews_1m", "score_baseline, score_m1_micro, score_m2_4layer", "DOUBLE", "Điểm rủi ro liên tục [0, 1] của 3 mô hình sau lọc duy trì k = 3"],
            ["mart_ews_1m", "alert_level, trigger_reason", "VARCHAR", "Nhãn 3 mức GREEN / YELLOW / RED kèm danh sách chỉ báo vượt ngưỡng"],
            ["mart_ews_1m", "is_embargo_window", "BOOLEAN", "Đánh dấu đúng 5 phiên hậu chấn liền sau ngày sốc mỗi sự kiện"],
        ],
        source="Nguồn: Lược đồ thực tế của mart_microstructure_1m.parquet và mart_ews_1m.parquet.",
        col_widths=[4.2, 3.5, 2.5, 5.3],
    )

    builder.add_h3("2.2.3. Quy tắc kiểm soát chất lượng, bộ kiểm thử tự động và thiết kế đo hiệu năng DE")
    builder.add_p(
        "Tám quy tắc chất lượng tự động từ DQ-01 đến DQ-08 (Bảng 2.6) được cài đặt tập trung trong mô-đun "
        "src/validators/dq_rules.py theo sáu chiều của khung DAMA-DMBOK [9]. Thay vì lọc bỏ âm thầm các bản ghi lỗi, "
        "đường ống áp dụng nguyên tắc phân luồng tường minh: mỗi bản ghi vi phạm nhóm quy tắc từ DQ-01 đến DQ-05 đều "
        "được gắn nhãn mã lỗi cụ thể cùng mã lô nạp và tách sang thư mục data/quarantine/ dưới dạng tệp Parquet. Cuối "
        "mỗi lô nạp, cơ chế kiểm tra bảo toàn số dòng tự động đối chiếu tổng dòng thô với tổng dòng sạch cộng dòng cách "
        "ly và dòng khử trùng với sai lệch cho phép bằng 0. Đối với quy tắc đối soát chéo đa nguồn DQ-07, tác vụ "
        "reconcile_task.py ghép nội bộ theo khóa thời gian trên 9 cặp chuỗi độc lập giữa VCI và DNSE ở khung 1 phút cũng "
        "như giữa DNSE và VNDirect ở khung ngày, ghi nhận số mốc khớp, tỷ lệ khớp giá đóng cửa trong dung sai 0,5% và tỷ "
        "lệ khớp khối lượng vào bảng reconciliation_log trong DuckDB."
    )
    builder.add_p(
        "Hệ thống kiểm thử tự động gồm 18 ca kiểm thử xây dựng bằng Pytest bao phủ bốn lớp xác minh. Lớp thứ nhất là "
        "kiểm thử tiêm lỗi có nhãn đưa đồng thời 6 bản ghi lỗi nhân tạo chứa đủ năm nhóm vi phạm từ DQ-01 đến DQ-05 như "
        "mô tả tại Bảng 2.7 nhằm xác nhận bộ lọc tách chính xác cả 6 bản ghi sang vùng cách ly. Lớp thứ hai kiểm chứng "
        "tính lũy đẳng khi chạy lặp chế độ gia tăng và khả năng khôi phục dữ liệu theo ngày. Lớp thứ ba xác minh toàn "
        "vẹn lược đồ hình sao bảo đảm phép nối bảng sự kiện với bảng chiều không làm nhân bản dòng, đồng thời thực thi "
        "kiểm thử hồi quy chống rò rỉ dữ liệu bằng cách biến đổi dữ liệu Sự kiện 2 và Sự kiện 3 để khẳng định bộ trọng số "
        "hiệu chuẩn từ Sự kiện 1 hoàn toàn bất biến. Lớp thứ tư kiểm chứng sự trùng khớp đầu ra giữa DuckDB và Pandas "
        "trên các kịch bản đo hiệu năng."
    )

    builder.add_table(
        "Bảng 2.6. Bộ 8 quy tắc kiểm soát chất lượng dữ liệu tự động từ DQ-01 đến DQ-08",
        ["Mã quy tắc", "Chiều DAMA-DMBOK", "Điều kiện hợp lệ", "Xử lý khi vi phạm"],
        [
            ["DQ-01", "Tính đầy đủ", "Các cột khóa và OHLCV không mang giá trị rỗng", "Cách ly sang vùng lỗi (DQ01_NULL_REQUIRED)"],
            ["DQ-02", "Tính hợp lệ", "Giá mở, cao, thấp, đóng > 0 và khối lượng ≥ 0", "Cách ly sang vùng lỗi (DQ02_INVALID_PRICE_VOL)"],
            ["DQ-03", "Tính nhất quán", "Giá thấp ≤ min(mở, đóng) và giá cao ≥ max(mở, đóng)", "Cách ly sang vùng lỗi (DQ03_OHLC_INCONSISTENT)"],
            ["DQ-04", "Tính duy nhất", "Khóa tự nhiên (nguồn, mã, thời gian) duy nhất", "Khử trùng có ghi nhật ký (DQ04_DUPLICATE_KEY)"],
            ["DQ-05", "Miền thời gian", "Nến 1m thuộc T2–T6, 09:00–11:30 hoặc 13:00–14:45", "Cách ly sang vùng lỗi (DQ05_OUT_OF_SESSION)"],
            ["DQ-06", "Độ chính xác đơn vị", "Đơn vị giá cổ phiếu và ETF chuẩn VND đồng nhất", "Chuẩn hóa tự động tại tầng chuyển đổi"],
            ["DQ-07", "Đối soát đa nguồn", "Đối soát VCI–DNSE (1m) và DNSE–VNDirect (1D)", "Ghi tỷ lệ khớp vào reconciliation_log"],
            ["DQ-08", "Chống rò rỉ dữ liệu", "macro_lag_date < trade_date và sector_lag_date < trade_date", "Dừng đường ống và kiểm thử bắt buộc"],
        ],
        source="Nguồn: Thiết kế kiểm soát chất lượng của khóa luận theo [9].",
        col_widths=[2.0, 2.9, 5.5, 5.1],
    )

    builder.add_table(
        "Bảng 2.7. Ma trận 6 bản ghi tiêm lỗi có nhãn kiểm chứng bộ quy tắc DQ-01 đến DQ-05",
        ["Mẫu lỗi", "Dữ liệu giả lập đưa vào kiểm thử", "Mã lỗi kỳ vọng", "Hành vi kiểm chứng tự động"],
        [
            ["FI-01", "Thiếu giá đóng cửa (close_price rỗng)", "DQ01_NULL_REQUIRED", "Tách sang vùng cách ly; không lọt vào Staging"],
            ["FI-02", "Giá mở cửa âm (open_price = -10,0)", "DQ02_INVALID_PRICE_VOL", "Tách sang vùng cách ly; lệch bảo toàn = 0"],
            ["FI-03", "Khối lượng âm (volume = -500)", "DQ02_INVALID_PRICE_VOL", "Tách sang vùng cách ly; ghi đúng mã lỗi"],
            ["FI-04", "Giá thấp nhất lớn hơn giá mở cửa (low > open)", "DQ03_OHLC_INCONSISTENT", "Tách sang vùng cách ly; giữ dòng hợp lệ"],
            ["FI-05", "Hai bản ghi trùng khóa (source, symbol, bucket_1m)", "DQ04_DUPLICATE_KEY", "Giữ 1 bản ghi duy nhất; tách bản ghi trùng"],
            ["FI-06", "Nến 1m phát sinh lúc 12:15 giờ nghỉ trưa HOSE", "DQ05_OUT_OF_SESSION", "Gán cờ ngoài phiên và tách sang vùng cách ly"],
        ],
        source="Nguồn: Kịch bản kiểm thử test_fault_injection_dq_rules trong test_ews_and_bench.py.",
        col_widths=[1.8, 5.4, 3.8, 4.5],
    )

    builder.add_p(
        "Quy trình đo hiệu năng kỹ thuật dữ liệu trong mô-đun benchmark_de.py được thiết kế công bằng trên cùng cấu hình "
        "máy trạm Windows 11 có 17,1 GB RAM vật lý, Python 3.13.7, DuckDB, PyArrow và Pandas theo hai tầng thực nghiệm. "
        "Ở tầng thứ nhất với tải thực tế 1x gồm 434.755 dòng, hai kiến trúc DuckDB đọc trực tiếp Parquet ZSTD và Pandas "
        "đọc tập CSV tương đương được chạy lặp ba lần độc lập lấy trung vị sau khi thu gom rác bộ nhớ trước mỗi lượt trên "
        "bốn kịch bản: S1 quét lọc nến khớp lệnh liên tục, S2 nhóm tổng hợp đa chiều theo ba khóa và bốn chỉ tiêu, S3 nối "
        "lược đồ hình sao bốn bảng từ bảng sự kiện sang ba bảng chiều, và S4 tính hàm cửa sổ trượt 15 phút kết hợp lọc "
        "biên độ Basis ≥ 30 điểm cơ bản. Ở tầng thứ hai, phép thử tăng tải mở rộng dữ liệu qua bốn mốc 1x, 2x, 5x và 10x "
        "lên tới 4.347.550 dòng bằng cách tạo mười phân mảnh mã S01 đến S10 mô phỏng quy mô 110 cổ phiếu toàn rổ VN100. "
        "Do DuckDB thực thi chủ yếu trong nhân C++ ngoài bộ nhớ quản lý của Python, nghiên cứu đo đồng thời đỉnh bộ nhớ "
        "Python bằng tracemalloc và đỉnh RAM vật lý tiến trình hệ điều hành OS RSS lấy mẫu mỗi 5 mili-giây bằng psutil, "
        "đồng thời đối khớp đầu ra giữa hai động cơ với sai số tương đối nhỏ hơn 10⁻⁶."
    )

    # =========================================================================
    # 2.3. CHỈ BÁO 4 TẦNG & KIỂM ĐỊNH THỐNG KÊ
    # =========================================================================
    builder.add_h2("2.3. Phương pháp tính toán chỉ báo bốn tầng và kiểm định thống kê")

    builder.add_h3("2.3.1. Hệ thống công thức chỉ báo bốn tầng và xử lý các trường hợp biên")
    builder.add_p(
        "Mọi chỉ báo cuốn chiếu trong hệ thống đều tuân thủ nghiêm ngặt điều kiện nhân quả, tức chỉ sử dụng các quan sát "
        "đã xuất hiện trong quá khứ. Đối với Tầng 1 khung ngày, các ngày nghỉ lễ lệch nhau giữa thị trường Hoa Kỳ và Việt "
        "Nam được căn chỉnh theo lịch giao dịch HOSE bằng phép điền tiến từ phiên quá khứ gần nhất để không kéo thông tin "
        "tương lai về trước. Mỗi chuỗi vĩ mô gồm USD/VND, DXY và VIX được chuẩn hóa trên cửa sổ cuốn chiếu 60 phiên dịch "
        "trễ một phiên theo Phương trình (2.1):"
    )
    builder.add_omml_equation(eq_2_1_zscore(), "(2.1)")
    builder.add_p(
        "Trong đó, X_t là giá trị đóng cửa của chuỗi vĩ mô tại phiên t; μ_{t−60:t−1} và σ_{t−60:t−1} lần lượt là giá trị "
        "trung bình và độ lệch chuẩn mẫu tính trên 60 phiên liền trước t. Cờ trạng thái áp lực vĩ mô bật khi VIX ≥ 20 hoặc "
        "điểm chuẩn hóa z_t ≥ 1,5."
    )

    builder.add_p(
        "Đối với Tầng 3 gồm 8 chỉ số ngành ICB sàn HOSE, chỉ số Tỷ lệ hấp thụ rủi ro AR [19] và độ dịch chuyển chuẩn hóa "
        "ΔAR được xác định từ phân rã giá trị riêng của ma trận hiệp phương sai lợi suất 8 ngành trên cửa sổ cuốn chiếu "
        "60 phiên theo Phương trình (2.2), đi kèm biến đếm số ngành giảm sâu quá -2% trong phiên:"
    )
    builder.add_omml_equation(eq_2_2_ar(), "(2.2)")
    builder.add_p(
        "Trong đó, λ₁ và λ₂ là hai giá trị riêng lớn nhất và λ_j là giá trị riêng thứ j của ma trận hiệp phương sai lợi "
        "suất 8 ngành trên 60 phiên gần nhất; MA₁₅(AR_t), MA₆₀(AR_t) và STD₆₀(AR_t) lần lượt là trung bình trượt 15 phiên, "
        "trung bình trượt 60 phiên và độ lệch chuẩn 60 phiên của chuỗi AR_t."
    )

    builder.add_p(
        "Ở Tầng 4 khung 1 phút, lợi suất log nội phiên r_t = ln(C_t / C_{t−1}) được tính tách biệt trong từng bộ ba mã "
        "chứng khoán, kỳ sự kiện và ngày giao dịch để tuyệt đối không nối giá qua đêm hay xuyên giữa các sự kiện. Các "
        "phút không phát sinh khớp lệnh ở quỹ ETF hoặc cổ phiếu thanh khoản mỏng hơn không bị nội suy khối lượng. Lưu "
        "lượng mua chủ động BVC và xác suất dòng lệnh độc hại cuốn chiếu VPIN trên cửa sổ 50 nến [10] được tính theo "
        "Phương trình (2.3):"
    )
    builder.add_omml_equation(eq_2_3_bvc_vpin(), "(2.3)")
    builder.add_p(
        "Trong đó, V_t là tổng khối lượng khớp lệnh tại phút t; Φ(·) là hàm phân phối tích lũy chuẩn tắc; σ_{t−60:t−1} là "
        "độ lệch chuẩn lợi suất 60 phút quá khứ dịch trễ một phút với tỷ số r_t / σ_{t−60:t−1} được cắt chặn trong khoảng "
        "[-5, +5] để tránh ngoại lai; còn khối lượng bán chủ động được xác định bằng V_t^S = V_t − V_t^B."
    )

    builder.add_p(
        "Biến động nội phiên Garman–Klass [13] quy đổi sang đơn vị điểm cơ bản được xác định từ bốn mức giá OHLC của mỗi "
        "nến 1 phút theo Phương trình (2.4), đồng thời kết hợp cờ khóa biên độ is_zero_range_bar ghi nhận các nến có "
        "|H_t − L_t| ≤ 10⁻⁹ nhằm nhận diện hiện tượng cổ phiếu khóa sàn cứng ±7% trên sàn HOSE:"
    )
    builder.add_omml_equation(eq_2_4_gk(), "(2.4)")
    builder.add_p(
        "Trong đó, O_t, H_t, L_t và C_t lần lượt là giá mở cửa, cao nhất, thấp nhất và đóng cửa tại phút t; hàm chặn dưới "
        "tại 0 bảo đảm biểu thức dưới dấu căn không bao giờ âm do sai số làm tròn số học."
    )

    builder.add_p(
        "Độ kém thanh khoản Amihud [4] — chỉ tính khi giá trị giao dịch trong phút lớn hơn 10 triệu đồng nhằm tránh nhiễu "
        "chia cho mẫu số quá nhỏ — cùng chỉ báo chênh lệch liên thị trường Basis theo điểm cơ bản [14] được xác định theo "
        "Phương trình (2.5). Do kết quả đối soát đa nguồn cho thấy cột khối lượng chỉ số VN30 sai khác quy ước giao dịch "
        "thỏa thuận giữa VCI và DNSE, tỷ trọng thanh khoản phái sinh trên cơ sở được tính bằng giá trị danh nghĩa VN30F1M "
        "chia cho tổng giá trị khớp lệnh của 8 cổ phiếu đại diện tại cùng phút giao dịch:"
    )
    builder.add_omml_equation(eq_2_5_amihud_basis(), "(2.5)")
    builder.add_p(
        "Trong đó, GTGD_t là giá trị giao dịch tại phút t tính bằng tỷ đồng; P_{VN30F1M,t} và P_{VN30,t} lần lượt là giá "
        "đóng cửa phút t của hợp đồng tương lai VN30F1M và chỉ số VN30. Toàn bộ hệ thống chỉ báo bốn tầng và phương pháp "
        "xử lý biên được tóm tắt tại Bảng 2.8."
    )

    builder.add_table(
        "Bảng 2.8. Tổng hợp hệ thống chỉ báo bốn tầng và phương pháp xử lý biên",
        ["Tầng dữ liệu", "Nhóm chỉ báo", "Đặc tả tính toán & Xử lý biên", "Cơ sở lý thuyết"],
        [
            ["Tầng 1 (1D)", "Vĩ mô (USD/VND, DXY, VIX)", "Z-score 60 phiên dịch trễ một phiên; điền khuyết ngày lễ theo chiều quá khứ", "[7, 24]"],
            ["Tầng 3 (1D)", "Absorption Ratio 8 ngành", "PCA cửa sổ 60 phiên với 2 thành phần chính; đếm số ngành giảm ≤ -2%", "[19]"],
            ["Tầng 4 (1m)", "Basis & Lệch quỹ ETF", "Khớp nội bộ trên giao mốc phút giữa VN30F1M, VN30 và E1VFVN30", "[14, 17]"],
            ["Tầng 4 (1m)", "BVC OFI & VPIN 50 nến", "Độ lệch chuẩn quá khứ 60 nến dịch trễ 1 phút; cắt chặn z trong [-5, 5]", "[10]"],
            ["Tầng 4 (1m)", "Garman–Klass & Khóa sàn", "Chặn dưới phương sai ≥ 0; cờ H = L kết hợp điều kiện thị trường giảm < -0,3%", "[13, 17]"],
            ["Tầng 4 (1m)", "Amihud & Tỷ trọng PS/Cơ sở", "Chỉ tính Amihud khi GTGD > 0,01 tỷ đồng; mẫu số PS/Cơ sở là tổng GTGD 8 CP", "[4]"],
        ],
        source="Nguồn: Cài đặt thực tế trong build_macro_sector.py và build_microstructure.py.",
        col_widths=[2.4, 3.3, 7.6, 2.2],
    )

    builder.add_h3("2.3.2. Phương pháp kiểm định thống kê phi tham số")
    builder.add_p(
        "Vì chuỗi lợi suất tài chính có độ lệch âm và đuôi béo mạnh [8] không thỏa mãn giả định phân phối chuẩn qua kiểm "
        "định Jarque–Bera, nghiên cứu sử dụng thống nhất các kiểm định phi tham số kém nhạy với ngoại lai cực đoan. Cụ "
        "thể, kiểm định Ljung–Box Q(10) trên chuỗi lợi suất và trị tuyệt đối lợi suất dùng để kiểm chứng đặc trưng tụ cụm "
        "biến động [11]. Kiểm định Mann–Whitney U một phía được áp dụng để so sánh độ lớn biến động VN-Index ngày T giữa "
        "chế độ áp lực vĩ mô ngày T-1 và bình ổn, so sánh khối lượng VN30F1M trong các phiên giảm sâu ≤ -2% với phiên "
        "thường [16], và kiểm định sự vượt trội của phân phối điểm cảnh báo sớm tại các phút căng thẳng so với phút bình "
        "thường trên tập ngoài mẫu. Kiểm định Kruskal–Wallis H dùng để kiểm chứng khác biệt độ kém thanh khoản Amihud "
        "giữa bốn nhóm cổ phiếu và sự phân hóa có thứ tự của Basis, VPIN, Garman–Klass cùng lợi suất VN30 qua ba mức "
        "cảnh báo với ngưỡng ý nghĩa thống kê chặt α = 1%."
    )

    # =========================================================================
    # 2.4. HỆ THỐNG CẢNH BÁO SỚM KLR & KIỂM SOÁT RÒ RỈ
    # =========================================================================
    builder.add_h2("2.4. Phương pháp xây dựng và kiểm chứng hệ thống cảnh báo sớm")

    builder.add_h3("2.4.1. Định nghĩa sự kiện mục tiêu, lưới hiệu chuẩn KLR và phân mức ba trạng thái")
    builder.add_p(
        "Hệ thống cảnh báo sớm vận hành trên trục thời gian 1 phút chuẩn của chỉ số VN30 gồm 42.383 phút qua ba sự kiện "
        "với 14 chỉ báo đầu vào: 9 chỉ báo vi cấu trúc 1 phút (biên độ Basis, Basis chiết khấu âm, lệch ETF, VPIN thị "
        "trường, áp lực bán BVC, biến động Garman–Klass, tỷ lệ khóa sàn HOSE khi thị trường giảm, Amihud trung vị 8 mã "
        "và tỷ trọng phái sinh trên cơ sở), 3 chỉ báo vĩ mô trễ một phiên (điểm chuẩn hóa VIX, điểm chuẩn hóa tỷ giá "
        "USD/VND và DXY, tổng số cờ áp lực vĩ mô) và 2 chỉ báo ngành trễ một phiên (AR 60 phiên và ΔAR). Mỗi chỉ báo vi "
        "cấu trúc 1 phút được làm mượt ngắn thuần quá khứ trong 15 phút rồi chuẩn hóa sang phân vị cuốn chiếu thuần quá "
        "khứ trên cửa sổ 1.125 nến liền trước, tương đương khoảng năm phiên giao dịch."
    )
    builder.add_p(
        "Trạng thái căng thẳng thanh khoản cấp tính được xác lập khách quan khi chỉ số VN30 giảm ≤ -2,0% so với giá đóng "
        "cửa phiên trước hoặc giảm ≤ -1,5% trong cửa sổ 60 phút nội phiên, nhất quán với ngưỡng đuôi giảm trong phân tích "
        "khám phá Tầng 2. Theo phương pháp KLR [15], nhãn đánh giá mục tiêu Y_t nhận giá trị 1 nếu xuất hiện căng thẳng "
        "cấp tính trong chân trời H = 120 phút giao dịch kế tiếp. Trên duy nhất Sự kiện 1 sau khi loại bỏ cửa sổ cách ly "
        "hậu chấn, thuật toán duyệt lưới ngưỡng chuẩn từ phân vị 0,75 đến 0,95 cho biến 1 phút và các ngưỡng chuẩn hóa "
        "cho biến ngày nhằm tối thiểu hóa NSR_i với ràng buộc TPR_i ≥ 8% để tránh ngưỡng thoái hóa. Các chỉ báo đạt "
        "NSR_i < 1 nhận trọng số tỷ lệ nghịch 1/NSR_i theo Phương trình (2.6) với mức chặn sàn NSR ≥ 0,05, còn các chỉ "
        "báo nhiễu có NSR_i ≥ 1 tự động nhận trọng số 0:"
    )
    builder.add_omml_equation(eq_2_6_klr(), "(2.6)")
    builder.add_p(
        "Trong đó, FAR_i và TPR_i lần lượt là tỷ lệ báo động giả và tỷ lệ phát hiện đúng của chỉ báo thứ i trên tập hiệu "
        "chuẩn E1; w_i là trọng số chuẩn hóa sao cho tổng các trọng số bằng 1; I_i(t) là hàm chỉ thị nhận giá trị 1 khi "
        "chỉ báo i vượt ngưỡng tại phút t và bằng 0 trong trường hợp ngược lại; còn Score_t là điểm rủi ro tổng hợp nằm "
        "trong đoạn [0, 1]."
    )
    builder.add_p(
        "Trong mô hình bốn tầng M2, tổng trọng số của nhánh biến khung ngày được giới hạn trần 40% nhằm bảo đảm diễn biến "
        "nội phiên 1 phút vẫn giữ vai trò quyết định thời điểm kích hoạt cảnh báo, tránh tình huống một phiên có VIX ngày "
        "trước cao làm đèn bật đỏ suốt cả ngày bất chấp thanh khoản nội phiên ổn định. Nhằm hạn chế tín hiệu nhấp nháy do "
        "nhiễu đơn lẻ, độ dài bộ lọc duy trì k thuộc tập {1, 3, 5} phút được chọn tự động trên E1 theo tiêu chí tối ưu "
        "PR-AUC và cho kết quả chọn k = 3 phút. Hai ngưỡng phân mức cũng được hiệu chuẩn đồng nhất trên E1 cho cả ba mô "
        "hình: ngưỡng vàng tối ưu chỉ số F1 trong miền FAR ≤ 18%, còn ngưỡng đỏ tối thiểu hóa NSR trong miền FAR ≤ 6%. "
        "Tại mỗi phút chuyển sang mức vàng hoặc đỏ, hệ thống đồng thời xuất chuỗi giải trình trigger_reason liệt kê tối đa "
        "ba chỉ báo đóng góp lớn nhất đang vượt ngưỡng."
    )

    builder.add_h3("2.4.2. Bốn cơ chế kiểm soát rò rỉ dữ liệu theo trình tự thời gian")
    builder.add_p(
        "Bốn cơ chế phòng tránh rò rỉ dữ liệu chuỗi thời gian [22] được cài đặt cứng trong mô-đun ews_engine.py và kiểm "
        "chứng bằng ca kiểm thử hồi quy tự động. Thứ nhất, mọi cửa sổ cuốn chiếu 1 phút đều dịch trễ một phút và tính cô "
        "lập trong từng sự kiện để không truyền thống kê xuyên kỳ. Thứ hai, phép ghép biến vĩ mô và ngành khung ngày vào "
        "bảng 1 phút dùng cơ chế ghép lùi nghiêm ngặt không cho phép khớp cùng ngày, cưỡng chế tuyệt đối ngày nguồn nhỏ "
        "hơn ngày giao dịch theo quy tắc DQ-08 với yêu cầu không có bất kỳ vi phạm nào. Thứ ba, hệ thống tách cứng đúng "
        "năm phiên giao dịch hậu chấn liền sau mỗi ngày cú sốc làm khoảng đệm cách ly với tổng 3.420 phút trên ba kỳ, "
        "không đưa vào quá trình hiệu chuẩn hay tính báo động giả. Thứ tư, toàn bộ ngưỡng từng chỉ báo, trọng số 1/NSR, "
        "bộ lọc duy trì và hai ngưỡng vàng–đỏ học từ Sự kiện 1 đều được khóa cứng khi đánh giá trên Sự kiện 2 và Sự kiện 3."
    )

    builder.add_h3("2.4.3. Thiết kế kiểm định cắt bỏ từng phần, mô hình cơ sở và độ nhạy 1 phút so với 5 phút")
    builder.add_p(
        "Để lượng hóa chính xác giá trị cộng thêm của từng tầng thông tin, khóa luận thực hiện kiểm định cắt bỏ từng phần "
        "đối chứng ba mô hình trên cùng tập ngoài mẫu gồm 25.970 phút của Sự kiện 2 và Sự kiện 3 sau khi loại bỏ cửa sổ "
        "cách ly hậu chấn. Mô hình cơ sở đơn biến được xây dựng theo chuẩn quản trị rủi ro cổ điển kết hợp VaR lịch sử "
        "mức 95% và độ lệch chuẩn trượt 30 phút tính trên lợi suất 1 phút của chỉ số VN30 [20]. Mô hình M1 chỉ khai thác "
        "9 chỉ báo vi cấu trúc 1 phút, trong khi mô hình đầy đủ M2 kết hợp cả bốn tầng dữ liệu gồm 9 chỉ báo 1 phút cùng "
        "bối cảnh vĩ mô và ngành trễ một phiên. Bộ thước đo đánh giá bao quát cả năng lực xếp hạng xác suất qua ROC-AUC "
        "và PR-AUC lẫn hiệu quả vận hành tại ngưỡng rời rạc qua TPR, FAR, NSR, thời gian cảnh báo sớm trước khi VN30 phá "
        "ngưỡng -2% và tỷ lệ cảnh báo xuất hiện ngay từ phiên giao dịch liền trước ngày sốc."
    )
    builder.add_p(
        "Song song với đánh giá trên khung 1 phút, theo lý thuyết cân bằng giữa độ phân giải quan sát và nhiễu vi cấu trúc "
        "tần suất cao [26], toàn bộ dữ liệu nến 1 phút của 11 mã Tầng 4 được tổng hợp sang khung 5 phút nội phiên theo "
        "nguyên tắc tách biệt từng ngày giao dịch, sau đó tính lại toàn bộ chỉ báo và chạy lặp quy trình hiệu chuẩn thuần "
        "trên E1 rồi khóa cứng sang tập ngoài mẫu E2+E3 nhằm định lượng rõ độ nhạy hiệu năng giữa hai khung lấy mẫu."
    )

    builder.add_h1("TIỂU KẾT CHƯƠNG 2", page_break=False)
    builder.add_p(
        "Chương 2 đã trình bày toàn diện thiết kế dữ liệu, kiến trúc đường ống kỹ thuật và phương pháp định lượng triển "
        "khai cho bài toán giám sát rủi ro thanh khoản trên TTCK Việt Nam. Từ quy trình khảo sát và đóng băng 61 tệp nguồn "
        "công khai kèm mã băm SHA-256 trên bốn nhà cung cấp VCI, DNSE, VNDirect và Yahoo Finance, chương đã cụ thể hóa "
        "tiêu chí chọn mẫu phân tầng 11 mã dữ liệu 1 phút thuộc bốn nhóm thanh khoản cùng ba sự kiện cú sốc lịch sử đại "
        "diện cho ba cơ chế kích hoạt khác nhau."
    )
    builder.add_p(
        "Về kiến trúc kỹ thuật dữ liệu, Chương 2 đã mô tả tường minh quy tắc chuẩn hóa từng trường dữ liệu, vòng đời sổ "
        "trạng thái trên DuckDB, kỹ thuật ghi nguyên tử, cơ chế bổ khuyết đa nguồn và lược đồ hình sao tám bảng Parquet "
        "nén ZSTD. Hệ thống tám quy tắc chất lượng theo chuẩn DAMA-DMBOK cùng kịch bản tiêm lỗi có nhãn 6 mẫu, 18 ca kiểm "
        "thử tự động và quy trình đo lường hiệu năng công bằng giữa DuckDB với Pandas ở các mức tải 1x đến 10x đã tạo lập "
        "cơ sở kiểm chứng định lượng minh bạch cho hợp phần kỹ thuật dữ liệu."
    )
    builder.add_p(
        "Về phương pháp phân tích và cảnh báo sớm, Chương 2 đã chuẩn hóa sáu hệ phương trình định lượng từ (2.1) đến (2.6) "
        "cho bốn tầng chỉ báo và mô hình tín hiệu KLR ba mức, đi kèm quy trình kiểm định phi tham số, thiết kế kiểm định "
        "cắt bỏ từng phần so với mô hình cơ sở VaR lịch sử, kiểm định độ nhạy khung 1 phút so với 5 phút và bốn cơ chế "
        "kiểm soát rò rỉ dữ liệu theo trình tự thời gian. Toàn bộ khung thiết kế chặt chẽ này là tiền đề trực tiếp để "
        "triển khai thực nghiệm, báo cáo kết quả và thảo luận chuyên sâu tại Chương 3."
    )
