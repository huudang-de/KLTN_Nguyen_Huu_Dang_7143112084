"""
thesis_content_part2.py - Phần 2 Toàn văn Khóa luận Tốt nghiệp:
  - CHƯƠNG 3: KẾT QUẢ VÀ THẢO LUẬN (10 bảng, 10 hình, Tiểu kết 3 đoạn đầy đặn)
  - CHƯƠNG 4: HÀM Ý ỨNG DỤNG (4 bảng, 4 hình, Tiểu kết 3 đoạn đầy đặn)
  - KẾT LUẬN (~2 trang, 7 đoạn mạch lạc trả lời trọn vẹn CQ1–CQ3, đóng góp, hạn chế & triển vọng)
  - TÀI LIỆU THAM KHẢO (26 tài liệu thống nhất [1]–[26])
  - PHỤ LỤC A, B, C (5 bảng A.1, B.1, B.2, B.3, C.1)

Tiêu chuẩn:
  - Văn xuôi học thuật mạch lạc (0 gạch đầu dòng rời rạc trong Chương 3, 4 và Kết luận)
  - Thuật ngữ tiếng Việt chuẩn mực, không kèm giải nghĩa tiếng Anh trong ngoặc đơn sau từ tiếng Việt
  - Trích dẫn dạng số [1]–[26] (hiển thị ký tự trên) khớp 100% Danh mục tài liệu tham khảo
  - Số liệu khớp tuyệt đối Mốc FREEZE Tuần 5
"""
from __future__ import annotations

from pathlib import Path
from typing import Any, Dict

import pandas as pd


def fmt_vi(val: Any, dec: int = 2) -> str:
    """Định dạng số chuẩn tiếng Việt: dấu phẩy thập phân, dấu chấm hàng nghìn."""
    if pd.isna(val):
        return "—"
    if isinstance(val, int) and not isinstance(val, bool):
        return f"{val:,}".replace(",", ".")
    try:
        f = float(val)
        if dec == 0:
            return f"{int(round(f)):,}".replace(",", ".")
        s = f"{f:,.{dec}f}"
        return s.replace(",", "_").replace(".", ",").replace("_", ".")
    except Exception:
        return str(val)


def add_chapter3(builder: Any, paths: Dict[str, Path]) -> None:
    csv_dir = paths["freeze_csv"]
    png_dir = paths["freeze_png"]

    builder.add_h1("CHƯƠNG 3: KẾT QUẢ VÀ THẢO LUẬN", page_break=True)

    # =========================================================================
    # 3.1. KẾT QUẢ TRIỂN KHAI HỆ THỐNG & ĐÁNH GIÁ HIỆU NĂNG DE
    # =========================================================================
    builder.add_h2("3.1. Kết quả triển khai đường ống dữ liệu và đánh giá hiệu năng")

    builder.add_h3("3.1.1. Quy mô dữ liệu tích hợp, đối soát đa nguồn và kiểm thử tự động")
    builder.add_p(
        "Đường ống ETL đã thu thập và đóng băng thành công 61 tệp nguồn thực tế không phát sinh lỗi vào thư mục "
        "data/raw/ kèm mã băm SHA-256 trong cơ sở dữ liệu etl_manifest.duckdb. Trong số 60 tệp chuỗi thời gian bốn tầng "
        "được nạp cùng 1 tệp danh mục phân ngành ICB, kết quả kiểm soát bảo toàn số dòng tại Bảng 3.1 ghi nhận tổng cộng "
        "535.969 bản ghi thô, trong đó 535.928 bản ghi hợp lệ được nạp vào tầng Staging Parquet và 41 bản ghi vi phạm "
        "được tách sang vùng cách ly. Sai lệch bảo toàn số dòng trên cả bốn tầng đều bằng 0. Khi thực thi lại lệnh nạp "
        "theo chế độ gia tăng lần thứ hai trên cùng tập dữ liệu, cơ chế đối chiếu mã băm SHA-256 tự động bỏ qua toàn bộ "
        "60/60 tệp và giữ nguyên số dòng tầng Staging với độ biến thiên bằng 0, xác nhận tính lũy đẳng của đường ống."
    )

    builder.add_table(
        "Bảng 3.1. Quy mô dữ liệu bốn tầng, kiểm soát bảo toàn dòng và 8 bảng lược đồ hình sao",
        ["Tầng / Bảng đầu ra", "Vai trò", "Số dòng sạch", "Cách ly / Ghi chú kiểm toán"],
        [
            ["Tầng 1: Vĩ mô 1D (Yahoo — 3 mã)", "Staging", "2.245", "40 dòng USD/VND cách ly DQ-03 do OHLC lệch"],
            ["Tầng 2: Thị trường 1D (DNSE + VNDirect — 7 mã)", "Staging", "7.265", "0 lỗi; tự bổ khuyết VN30 ngày 03/04/2025"],
            ["Tầng 3: 8 Ngành ICB HOSE 1D (VCI — 8 mã)", "Staging", "5.976", "0 lỗi; đủ 747 phiên mỗi ngành giai đoạn 2023–2025"],
            ["Tầng 4: Vi cấu trúc 1m (VCI 11 mã + DNSE 2 mã)", "Staging", "520.442", "1 dòng VN30F1M cách ly DQ-05; riêng VCI = 434.755"],
            ["Tổng tầng Staging (60 tệp chuỗi thời gian)", "Bảo toàn dòng", "535.928", "41 bản ghi cách ly; sai lệch bảo toàn = 0 dòng"],
            ["4 bảng Chiều", "Lược đồ sao", "1.125", "22,6 KB Parquet ZSTD; khóa chính duy nhất"],
            ["mart_macro_market_1d & mart_sector_1d", "Sự kiện (1D)", "13.246", "7.270 + 5.976 dòng (604 KB); AR PCA 60 phiên"],
            ["mart_microstructure_1m", "Sự kiện (1m)", "434.755", "23,23 MB Parquet ZSTD; không nhân bản khi nối"],
            ["mart_ews_1m", "Sự kiện (1m)", "42.383", "3,62 MB Parquet ZSTD; quy tắc DQ-08 = 0 vi phạm"],
        ],
        source="Nguồn: Trích xuất từ etl_manifest.duckdb và hồ sơ Mốc FREEZE Tuần 5.",
        col_widths=[5.4, 2.5, 2.4, 5.2],
    )

    builder.add_p(
        "Kết quả đối soát chéo đa nguồn theo quy tắc DQ-07 trên 9 cặp chuỗi dữ liệu giữa VCI với DNSE ở khung 1 phút và "
        "giữa DNSE với VNDirect ở khung ngày được trình bày tại Bảng 3.2, ghi nhận 7 cặp đạt mức PASS và 2 cặp ở mức cảnh "
        "báo nhẹ WARN. Đối với hợp đồng tương lai VN30F1M khung 1 phút, hai nguồn VCI và DNSE khớp giá đóng cửa từ 99,52% "
        "đến 99,87% và khớp khối lượng từ 98,40% đến 99,57% qua cả ba giai đoạn sự kiện, chứng tỏ dữ liệu phái sinh cấp "
        "phút có độ nhất quán cao để tính toán Basis và dòng lệnh BVC/VPIN. Ngược lại, chỉ số VN30 khung 1 phút có độ khớp "
        "giá cao từ 98,37% đến 99,99% nhưng độ khớp khối lượng chỉ đạt 13,89% đến 48,32% do khác biệt quy ước gộp hoặc "
        "tách giao dịch thỏa thuận giữa các nhà cung cấp. Phát hiện thực nghiệm này là căn cứ trực tiếp để khóa luận tính "
        "tỷ trọng thanh khoản phái sinh trên cơ sở từ tổng giá trị khớp lệnh của 8 cổ phiếu đại diện thay vì dùng trực "
        "tiếp cột khối lượng chỉ số VN30."
    )
    builder.add_p(
        "Bên cạnh đó, phép đối soát khung ngày giữa DNSE và VNDirect phát hiện một lỗ hổng dữ liệu quan trọng ở nguồn "
        "chính: DNSE bị thiếu đúng phiên giao dịch ngày 03/04/2025 trên chuỗi ngày VN30, trùng chính xác với ngày xảy ra "
        "cú sốc thuế quan lớn nhất giai đoạn 2023–2025. Nhờ cơ chế bổ khuyết đa nguồn từ nguồn dự phòng VNDirect với tỷ "
        "lệ khớp giá 99,46% trên 746 phiên chung, tầng dữ liệu phân tích đã tự động khôi phục trọn vẹn phiên 03/04/2025 "
        "mà không cần chỉnh sửa thủ công. Phân tích chi tiết 41 bản ghi cách ly cho thấy có 40 bản ghi USD/VND từ Yahoo "
        "Finance vi phạm quan hệ OHLC theo quy tắc DQ-03 và 1 bản ghi VN30F1M nằm ngoài khung giờ giao dịch theo quy tắc "
        "DQ-05. Toàn bộ 18/18 ca kiểm thử tự động Pytest đều đạt trạng thái PASS như tổng hợp tại Phụ lục A."
    )

    rec_df = pd.read_csv(csv_dir / "reconciliation_summary.csv")
    rec_rows = [
        [
            str(r["symbol"]), str(r["timeframe"]), str(r["period"]),
            f"{str(r['source_primary']).upper()} vs {str(r['source_secondary']).upper()}",
            fmt_vi(int(r["matched_timestamps"]), 0),
            f"{fmt_vi(r['exact_close_match_pct'], 2)}%",
            f"{fmt_vi(r['exact_vol_match_pct'], 2)}%", str(r["status"]),
        ]
        for _, r in rec_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.2. Kết quả đối soát chéo đa nguồn VCI–DNSE (1m) và DNSE–VNDirect (1D)",
        ["Mã", "Khung", "Kỳ dữ liệu", "Cặp nguồn", "Mốc khớp", "Khớp giá", "Khớp Vol", "Trạng thái"],
        rec_rows,
        source="Nguồn: Kết quả đối soát đa nguồn (reconciliation_summary.csv).",
        col_widths=[2.1, 1.1, 2.2, 2.9, 1.8, 1.9, 1.9, 1.6],
    )

    builder.add_h3("3.1.2. Kết quả đo hiệu năng S1–S4 và kiểm thử tăng tải từ 1x đến 10x")
    builder.add_p(
        "Bảng 3.3 và Hình 3.1 báo cáo kết quả so sánh hiệu năng giữa DuckDB đọc Parquet nén ZSTD và Pandas đọc tệp CSV "
        "trên bốn kịch bản S1 đến S4 ở tải thực tế 1x gồm 434.755 dòng theo trung vị ba lần lặp. DuckDB kết hợp Parquet "
        "nhanh hơn trung bình 24,59 lần trên cả bốn kịch bản, với đầu ra trùng khớp hoàn toàn trên 4/4 kịch bản ở ngưỡng "
        "sai số nhỏ hơn 10⁻⁶. Phân tích theo từng tác vụ cho thấy ở kịch bản quét lọc S1 với mức tăng tốc 34,15 lần và "
        "nối lược đồ hình sao bốn bảng S3 với mức tăng tốc 28,59 lần, DuckDB chỉ giải nén đúng các cột cần thiết và thực "
        "thi phép nối băm vector hóa trong nhân C++, trong khi Pandas buộc phải đọc và phân tích toàn bộ chuỗi văn bản "
        "CSV trước khi lọc. Ngay cả ở kịch bản hàm cửa sổ trượt 15 phút S4 đòi hỏi sắp xếp theo phân vùng, DuckDB vẫn "
        "nhanh hơn 11,84 lần. Về bộ nhớ, mức tăng RAM vật lý tiến trình OS RSS của DuckDB nằm trong khoảng 11,2 đến "
        "74,2 MB, thấp hơn rõ rệt so với 270,5 đến 479,4 MB của Pandas. Về lưu trữ, bốn bảng chuẩn chiếm 23,25 MB ở định "
        "dạng Parquet ZSTD so với 131,99 MB ở định dạng CSV, tương đương tỷ lệ nén 5,68 lần và tiết kiệm 82,4% dung lượng đĩa."
    )

    b_df = pd.read_csv(csv_dir / "benchmark_de_results.csv")
    b_rows = [
        [
            str(r["scenario_id"]), str(r["description"]).replace(">=", "≥"),
            f"{fmt_vi(r['duckdb_time_med_s'], 3)}s", f"{fmt_vi(r['pandas_time_med_s'], 3)}s",
            f"{fmt_vi(r['speedup_x'], 2)}x", f"{fmt_vi(r['duckdb_rss_delta_mb'], 1)} MB",
            f"{fmt_vi(r['pandas_rss_delta_mb'], 1)} MB", "Khớp 100%" if bool(r["exact_match"]) else "Lệch",
        ]
        for _, r in b_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.3. Kết quả đo hiệu năng DuckDB + Parquet so với Pandas + CSV trên S1–S4 (tải 1x)",
        ["Kịch bản", "Mô tả tác vụ", "DuckDB", "Pandas", "Tăng tốc", "RSS DuckDB", "RSS Pandas", "Đối khớp"],
        b_rows,
        source="Nguồn: Kết quả đo hiệu năng DE lặp 3 lần (benchmark_de_results.csv).",
        col_widths=[2.1, 4.1, 1.5, 1.5, 1.5, 1.7, 1.7, 1.4],
    )

    builder.add_figure(
        png_dir / "benchmark_de_comparison.png",
        "Hình 3.1. So sánh thời gian thực thi, hệ số tăng tốc, RAM đỉnh và dung lượng đĩa trên S1–S4",
        "Nguồn: Kết quả thực nghiệm đo hiệu năng của tác giả.",
        width_cm=15.0,
    )

    builder.add_p(
        "Kết quả kiểm thử tăng tải từ 1x đến 10x mô phỏng mở rộng từ 11 mã lên 110 mã toàn rổ VN100 với 4.347.550 dòng "
        "(Bảng 3.4 và Hình 3.2) làm nổi bật sự chênh lệch về khả năng mở rộng giữa hai kiến trúc. Khi quy mô dữ liệu tăng "
        "10 lần, thời gian đọc và tổng hợp của Pandas trên CSV tăng gần tuyến tính từ 2,19 giây lên 25,28 giây, còn mức "
        "tăng RAM vật lý OS RSS vọt từ 260,0 MB lên 2.738,5 MB, tương đương gần 2,74 GB và tiệm cận ngưỡng gây nghẽn bộ "
        "nhớ trên máy tính văn phòng 8 GB RAM. Ngược lại, DuckDB trên Parquet chỉ tăng thời gian từ 0,09 giây lên 0,21 "
        "giây, đạt hệ số tăng tốc 119,06 lần ở mức 10x, duy trì mức tăng OS RSS ổn định ở 45,5 MB — thấp hơn 60 lần — và "
        "chỉ chiếm 212,2 MB dung lượng đĩa so với 1.336,1 MB của CSV, tiết kiệm 84,1%."
    )
    builder.add_p(
        "Một chi tiết kỹ thuật quan trọng cần lưu ý là sự khác biệt giữa bộ nhớ quản lý bởi Python đo qua tracemalloc và "
        "bộ nhớ vật lý hệ điều hành OS RSS đo qua psutil. Vì DuckDB thực thi phần lớn thao tác giải nén Parquet và nối "
        "bảng trong không gian bộ nhớ C++ ngoài trình thông dịch Python, việc chỉ ghi nhận tracemalloc sẽ làm thấp hơn "
        "thực tế mức tiêu thụ RAM của DuckDB. Việc báo cáo đồng thời OS RSS đặt hai động cơ trên cùng một mặt bằng công "
        "bằng và xác nhận lợi thế 60 lần về bộ nhớ của DuckDB ở mức tải 10x là kết quả thực chất nhờ cơ chế xử lý luồng "
        "theo từng khối nhóm dòng."
    )

    sc_df = pd.read_csv(csv_dir / "benchmark_de_scaling.csv")
    sc_rows = [
        [
            str(r["scale_factor"]), fmt_vi(int(r["n_symbols"]), 0), fmt_vi(int(r["n_rows"]), 0),
            f"{fmt_vi(r['parquet_zstd_mb'], 1)} vs {fmt_vi(r['csv_raw_mb'], 1)}",
            f"{fmt_vi(r['duckdb_time_s'], 2)}s vs {fmt_vi(r['pandas_time_s'], 2)}s",
            f"{fmt_vi(r['speedup_x'], 1)}x",
            f"{fmt_vi(r['duckdb_rss_delta_mb'], 1)} vs {fmt_vi(r['pandas_rss_delta_mb'], 1)}",
        ]
        for _, r in sc_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.4. Kết quả kiểm thử tăng tải từ 1x đến 10x (435 nghìn đến 4,35 triệu dòng)",
        ["Tải", "Số mã", "Số dòng", "Đĩa PQ vs CSV (MB)", "Thời gian DuckDB vs Pandas", "Tăng tốc", "RAM RSS DuckDB vs Pandas (MB)"],
        sc_rows,
        source="Nguồn: Kết quả kiểm thử tăng tải DE (benchmark_de_scaling.csv).",
        col_widths=[1.3, 1.4, 2.2, 2.8, 3.0, 1.6, 3.2],
    )

    builder.add_figure(
        png_dir / "benchmark_de_scaling.png",
        "Hình 3.2. Đường cong tăng tải 1x → 10x về độ trễ, RAM OS RSS và dung lượng đĩa",
        "Nguồn: Kết quả kiểm thử tăng tải của tác giả.",
        width_cm=15.0,
    )

    # =========================================================================
    # 3.2. PHÂN TÍCH ĐA TẦNG VĨ MÔ – THỊ TRƯỜNG – NGÀNH – VI CẤU TRÚC
    # =========================================================================
    builder.add_h2("3.2. Phân tích diễn biến bốn tầng dữ liệu qua ba sự kiện cú sốc")

    builder.add_h3("3.2.1. Bối cảnh vĩ mô T-1, đặc trưng thị trường chung và Absorption Ratio 8 ngành")
    builder.add_p(
        "Phân tích chuỗi ngày giai đoạn 2023–2025 ghi nhận đầy đủ các đặc trưng thống kê thực nghiệm điển hình của lợi "
        "suất tài chính [8] như trình bày chi tiết tại Phụ lục B. Chỉ số VN-Index có độ biến động năm hóa 17,41%, độ lệch "
        "âm -1,058, độ nhọn dư đuôi béo 7,97 khiến kiểm định phân phối chuẩn Jarque–Bera bị bác bỏ hoàn toàn, mức sụt "
        "giảm tối đa từ đỉnh đạt -18,11%, và tính tụ cụm biến động rõ rệt qua kiểm định Ljung–Box Q(10) trên trị tuyệt "
        "đối lợi suất [11]. Kiểm định Mann–Whitney U xác nhận khối lượng hợp đồng tương lai VN30F1M trong các phiên giảm "
        "sâu ≤ -2% tăng cao hơn có ý nghĩa thống kê so với các phiên bình thường với thống kê U = 13.392 và p = 2,00 × 10⁻⁷ "
        "[16]. Ba sự kiện lựa chọn đều thuộc nhóm bốn phiên giảm sâu nhất giai đoạn 2023–2025 như minh họa tại Hình 3.3."
    )

    builder.add_figure(
        png_dir / "eda_vnindex_3shocks.png",
        "Hình 3.3. Diễn biến VN-Index và chỉ số VIX giai đoạn 2023–2025 tại ba mốc cú sốc",
        "Nguồn: Tổng hợp của tác giả từ dữ liệu DNSE và Yahoo Finance.",
        width_cm=14.6,
    )

    builder.add_p(
        "Ở Tầng 1 về bối cảnh vĩ mô trễ một phiên (Hình 3.4), so sánh giữa chế độ áp lực ngoại sinh gồm 330 phiên và chế "
        "độ bình ổn gồm 396 phiên ủng hộ mạnh mẽ giả thuyết chu kỳ tài chính toàn cầu [24]. Khi cờ áp lực vĩ mô bật ở "
        "phiên T-1, trung vị độ lớn biến động của VN-Index ngày T tăng từ 0,48% lên 0,59% với p = 2,15 × 10⁻⁴, đồng thời "
        "xác suất xuất hiện một phiên giảm sâu ≤ -2% tăng gấp 2,74 lần từ 1,77% lên 4,85%. Đáng chú ý, trước giờ mở cửa "
        "của cả ba ngày cú sốc, cờ áp lực vĩ mô T-1 đều đã kích hoạt sớm từ phiên quốc tế liền trước: ngày 12/04/2024 "
        "cả ba biến USD/VND, DXY và VIX đều vượt ngưỡng điểm chuẩn hóa 1,9; ngày 02/04/2025 chỉ số VIX ở mức 21,51; và "
        "ngày 17/10/2025 VIX chạm 20,78 kèm tỷ giá USD/VND đạt 26.310. Kết quả này khẳng định vai trò bộ lọc bối cảnh "
        "hữu ích của Tầng Vĩ mô trễ một phiên mà vẫn bảo toàn tuyệt đối tính nhân quả."
    )

    builder.add_figure(
        png_dir / "eda_layer1_macro_regime.png",
        "Hình 3.4. Chế độ áp lực Vĩ mô trễ T-1 và tác động lên rủi ro đuôi giảm VN-Index ngày T",
        "Nguồn: Phân tích từ bảng mart_macro_market_1d của tác giả.",
        width_cm=14.6,
    )

    builder.add_p(
        "Ở Tầng 3 gồm 8 chỉ số ngành ICB sàn HOSE (Bảng 3.5 và Hình 3.5), chỉ số Absorption Ratio tính bằng phân tích "
        "thành phần chính 60 phiên [19] đạt trung bình 0,740 trên giai đoạn 2023–2025 với biên độ từ 0,531 đến 0,904 và "
        "phân vị 80% ở mức 0,826. Tại cả ba ngày cú sốc, AR đều nằm trong vùng đồng pha cao lần lượt đạt 0,773 ở E1, "
        "0,819 ở E2 và 0,738 ở E3 đi kèm từ 7 đến 8 trên 8 ngành cùng giảm sâu quá -2%, phản ánh sự thu hẹp đáng kể lợi "
        "ích đa dạng hóa trong giai đoạn căng thẳng [12, 21]. Xét cơ cấu từng ngành, nhóm Bất động sản với hệ số beta "
        "1,17, Nguyên vật liệu với beta 1,12 và Tài chính với beta 1,09 chịu mức biến động năm hóa và sụt giảm lớn nhất "
        "do gắn chặt với chu kỳ tín dụng và đòn bẩy ký quỹ. Ngược lại, nhóm Chăm sóc sức khỏe có beta thấp nhất 0,47 thể "
        "hiện khả năng phòng thủ tốt hơn ở E1 và E3, song vẫn không tránh khỏi giảm diện rộng trong cú sốc thuế quan toàn "
        "thị trường ngày 03/04/2025."
    )

    sec_df = pd.read_csv(csv_dir / "eda_layer3_sector_summary.csv")
    sec_rows = [
        [
            str(r["sector_index"]), str(r["sector_name"]), f"{fmt_vi(r['ann_vol_pct'], 2)}%",
            fmt_vi(r["beta_vs_vni"], 2), f"{fmt_vi(r['max_dd_pct'], 2)}%",
            f"{fmt_vi(r['ret_E1_2024_04_pct'], 2)}%", f"{fmt_vi(r['ret_E2_2025_04_pct'], 2)}%",
            f"{fmt_vi(r['ret_E3_2025_10_pct'], 2)}%",
        ]
        for _, r in sec_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.5. Đặc trưng rủi ro và mức sụt giảm của 8 Chỉ số Ngành ICB HOSE (2023–2025)",
        ["Chỉ số", "Tên ngành ICB", "Vol năm", "Beta", "Max DD", "E1 (04/24)", "E2 (04/25)", "E3 (10/25)"],
        sec_rows,
        source="Nguồn: Tính toán từ mart_sector_1d (eda_layer3_sector_summary.csv).",
        col_widths=[1.7, 3.3, 1.7, 1.3, 1.9, 1.8, 1.9, 1.9],
    )

    builder.add_figure(
        png_dir / "eda_layer3_sector_ar.png",
        "Hình 3.5. Diễn biến Absorption Ratio 8 ngành HOSE và mức giảm từng ngành tại ba cú sốc",
        "Nguồn: Tính toán của tác giả theo phương pháp [19].",
        width_cm=14.6,
    )

    builder.add_h3("3.2.2. Diễn biến Basis 1 phút, BVC/VPIN, Garman–Klass và Amihud theo bốn nhóm cổ phiếu")
    builder.add_p(
        "Phân tích 434.755 nến 1 phút của 11 mã Tầng 4 ghi nhận sự khuếch đại rõ rệt của căng thẳng thanh khoản trên cả "
        "kênh liên phân khúc lẫn cấp cổ phiếu đơn lẻ. Trên thị trường phái sinh (Hình 3.6), khối lượng VN30F1M trong ba "
        "ngày sốc tăng từ 1,15 đến 1,45 lần mức bình quân cùng kỳ, đạt 289.771 hợp đồng tại E1, 269.592 hợp đồng tại E2 "
        "và 328.417 hợp đồng tại E3; song song đó, biên độ tách giãn Basis nội phiên mở rộng lên 11,73 điểm ở E1, 23,17 "
        "điểm ở E2 và 19,85 điểm ở E3 [14, 17]. So sánh giữa bốn nhóm cổ phiếu tại Bảng 3.6, kiểm định Kruskal–Wallis "
        "xác nhận độ kém thanh khoản Amihud phân hóa có ý nghĩa thống kê rất cao với H = 3.793,7 và p = 0,00 [4]. Nhóm "
        "Trụ dẫn dắt VCB–FPT ghi nhận tỷ lệ tăng biến động Garman–Klass lớn nhất ở mức 1,52 lần với p = 2,17 × 10⁻¹¹, "
        "trong khi áp lực bán chủ động BVC âm tăng có ý nghĩa thống kê ở cả bốn nhóm với p < 0,04 và mạnh nhất ở nhóm "
        "Nhạy ký quỹ SSI–HPG khi giảm từ -0,0068 xuống -0,0579. Ở hai nhóm Bất động sản và Xuất khẩu, mức tăng trung bình "
        "Garman–Klass không đạt ý nghĩa ở ngưỡng 5% một phần do hiện tượng cổ phiếu khóa sàn cứng kéo biên độ nến về 0."
    )

    g_df = pd.read_csv(csv_dir / "eda_layer4_group_comparison.csv")
    g_rows = [
        [
            str(r["group"]), fmt_vi(r["normal_gk_bps"], 2), fmt_vi(r["shock_gk_bps"], 2),
            f"{fmt_vi(r['gk_surge_x'], 2)}x", fmt_vi(r["normal_bvc_ofi_mean"], 4),
            fmt_vi(r["shock_bvc_ofi_mean"], 4), f"{float(r['p_sell_pressure']):.2e}",
        ]
        for _, r in g_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.6. So sánh Garman–Klass và áp lực bán BVC theo 4 nhóm cổ phiếu (Ngày thường vs 3 Ngày sốc)",
        ["Nhóm cổ phiếu", "GK thường", "GK sốc", "Tỷ lệ tăng", "BVC thường", "BVC sốc", "p-value (bán)"],
        g_rows,
        source="Nguồn: Tính toán từ mart_microstructure_1m (eda_layer4_group_comparison.csv).",
        col_widths=[4.3, 1.9, 1.9, 1.7, 1.9, 1.9, 1.9],
    )

    builder.add_figure(
        png_dir / "eda_basis_1m_3shocks.png",
        "Hình 3.6. Biên độ tách giãn Basis 1 phút (VN30F1M − VN30) trong ba ngày cú sốc",
        "Nguồn: Tính toán của tác giả từ dữ liệu nến 1 phút nguồn VCI.",
        width_cm=14.6,
    )

    builder.add_h3("3.2.3. Quy luật thanh khoản theo các khung giờ phiên HOSE")
    builder.add_p(
        "Phân tách nến 1 phút theo các khung giờ giao dịch trên HOSE (Hình 3.7) thể hiện rõ cấu trúc chữ U nội phiên "
        "tương đồng với phát hiện kinh điển của Wood và cộng sự [25]. Sau nhịp hấp thụ thông tin đầu phiên tại ATO, biến "
        "động Garman–Klass tăng từ phiên khớp lệnh liên tục sáng ở mức 8,99 bps với giá trị giao dịch trung bình 1,39 tỷ "
        "đồng mỗi phút lên phiên liên tục chiều ở mức 10,43 bps với 1,88 tỷ đồng mỗi phút — khung giờ thường tập trung áp "
        "lực xử lý ký quỹ — trước khi mật độ giá trị khớp lệnh tăng vọt gấp 15 lần trong phiên định kỳ đóng cửa ATC lên "
        "20,87 tỷ đồng mỗi phút. Tỷ lệ nến có biên độ bằng 0 chiếm 22,1% trên 8 cổ phiếu, phản ánh đồng thời thanh khoản "
        "mỏng ở nhóm vốn hóa vừa trong ngày thường và trạng thái khóa sàn trắng bên mua trong ngày biến động mạnh."
    )

    builder.add_figure(
        png_dir / "eda_layer4_intraday_ushape_and_groups.png",
        "Hình 3.7. Hồ sơ thanh khoản nội phiên HOSE và khuếch đại biến động theo 4 nhóm cổ phiếu",
        "Nguồn: Phân tích vi cấu trúc 1 phút của tác giả.",
        width_cm=14.6,
    )

    # =========================================================================
    # 3.3. KẾT QUẢ CẢNH BÁO SỚM & KIỂM ĐỊNH CẮT BỎ TỪNG PHẦN
    # =========================================================================
    builder.add_h2("3.3. Kết quả kiểm định hệ thống cảnh báo sớm trên ba sự kiện độc lập")

    builder.add_h3("3.3.1. Hiệu chuẩn trên Sự kiện 1 (15/04/2024) và kiểm định ngoài mẫu Sự kiện 2 (03/04/2025)")
    builder.add_p(
        "Quá trình hiệu chuẩn KLR [15] thực hiện thuần túy trên 12.993 phút ngoài cửa sổ cách ly của Sự kiện 1, tự động "
        "lựa chọn độ dài bộ lọc duy trì k = 3 phút và xác lập bảng trọng số 1/NSR cho 14 chỉ báo như tại Bảng 3.7. Bốn "
        "chỉ báo đóng góp tỷ trọng lớn nhất trong mô hình bốn tầng M2 chiếm xấp xỉ 60% tổng trọng số gồm Cờ áp lực Vĩ mô "
        "trễ một phiên với NSR = 0,151 và trọng số 18,9%, chỉ số dòng lệnh độc hại VPIN với NSR = 0,170 và trọng số 16,8%, "
        "biến động Garman–Klass với NSR = 0,203 và trọng số 14,0%, cùng áp lực bán BVC với NSR = 0,274 và trọng số 10,4%."
    )
    builder.add_p(
        "Đáng chú ý, hai chỉ báo thuộc Tầng 3 là Absorption Ratio và độ dịch chuyển ΔAR tính trên cửa sổ 60 phiên có "
        "NSR > 1 trong phạm vi ba tháng của Sự kiện 1 nên thuật toán tự động gán trọng số 0 trong hàm điểm cấp phút. "
        "Kết quả này phản ánh giới hạn tần suất tự nhiên của chỉ báo PCA dài hạn: AR phù hợp để giám sát tính dễ tổn "
        "thương cấu trúc theo chu kỳ quý hơn là phát tín hiệu kích hoạt trực tiếp ở độ phân giải 1 phút. Khóa luận giữ "
        "nguyên trọng số tự động này thay vì can thiệp thủ công nhằm bảo toàn tính khách quan của quy trình hiệu chuẩn."
    )

    w_df = pd.read_csv(csv_dir / "ews_klr_weights_e1.csv")
    w_rows = [
        [
            str(r["label_vi"]), str(r["layer"]), fmt_vi(r["threshold_e1"], 2),
            f"{fmt_vi(r['tpr_e1']*100, 1)}%", f"{fmt_vi(r['far_e1']*100, 1)}%",
            fmt_vi(r["nsr_e1"], 3), f"{fmt_vi(r['weight_m1']*100, 1)}%", f"{fmt_vi(r['weight_m2']*100, 1)}%",
        ]
        for _, r in w_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.7. Ngưỡng, tỷ số NSR và trọng số 1/NSR hiệu chuẩn thuần trên Sự kiện 1",
        ["Chỉ báo", "Tầng", "Ngưỡng", "TPR E1", "FAR E1", "NSR E1", "Trọng số M1", "Trọng số M2"],
        w_rows,
        source="Nguồn: Kết quả hiệu chuẩn KLR trên E1 (ews_klr_weights_e1.csv).",
        col_widths=[4.2, 1.8, 1.6, 1.5, 1.5, 1.6, 1.6, 1.7],
    )

    builder.add_p(
        "Khi khóa cứng toàn bộ tham số từ Sự kiện 1 với ngưỡng vàng 0,2699 và ngưỡng đỏ 0,3488 cho M2 rồi áp dụng sang "
        "tập ngoài mẫu Sự kiện 2 gồm 12.746 phút ngoài cửa sổ cách ly, việc bổ sung bối cảnh Vĩ mô trễ một phiên giúp M2 "
        "cắt giảm hơn một nửa tỷ lệ báo động giả ở mức vàng trở lên so với M1 từ 9,36% xuống 4,25%, hạ NSR từ 0,524 xuống "
        "0,233, nâng PR-AUC từ 0,1201 lên 0,1716 và đạt ROC-AUC cao nhất trong ba mô hình ở mức 0,6990 so với 0,6470 của "
        "mô hình cơ sở và 0,6066 của M1. Đồng thời, ngay trong phiên giao dịch liền trước ngày sốc 02/04/2025, M2 và M1 "
        "đã phát cảnh báo trong 19,3% thời lượng phiên trong khi mô hình cơ sở vẫn ở mức 0,0%."
    )

    builder.add_h3("3.3.2. Kết quả kiểm định mù độc lập trên Sự kiện 3 (20/10/2025)")
    builder.add_p(
        "Trên tập kiểm định mù độc lập Sự kiện 3 ngày 20/10/2025 gồm 13.224 phút ngoài cửa sổ cách ly, mô hình M2 đạt "
        "hiệu năng cao nhất trên cả hai thước đo xếp hạng xác suất với PR-AUC đạt 0,1682 so với 0,1585 của M1 và 0,1544 "
        "của mô hình cơ sở, cùng ROC-AUC đạt 0,6639 so với 0,6407 của M1 và 0,5791 của mô hình cơ sở, trong khi tỷ lệ "
        "báo động giả mức đỏ chỉ ở mức 1,81% so với 2,35% của mô hình cơ sở. Quan sát diễn biến ngày 20/10/2025 (Hình 3.9) "
        "cho thấy ngay từ 09:15 sáng khi VN30 mới giảm nhẹ -1,12%, M2 đã kích hoạt mức đỏ với điểm số 0,54 nhờ sự cộng "
        "hưởng giữa nền vĩ mô T-1 căng thẳng và áp lực dòng lệnh bán nội phiên gồm VPIN, Garman–Klass, Basis và các mã "
        "đầu tiên chạm sàn. Tín hiệu này đi trước mốc VN30 xuyên thủng ngưỡng -2,0% lúc 14:01 đúng 197 phút giao dịch, "
        "tạo khoảng thời gian đệm đáng kể trước khi chỉ số giảm sâu về -5,38% lúc đóng cửa."
    )

    builder.add_h3("3.3.3. Giải phẫu diễn biến nội phiên qua ba ngày cú sốc lịch sử")
    builder.add_p(
        "Đối chiếu chi tiết tiến trình nội phiên trong cả ba ngày cú sốc (Hình 3.9 và Bảng 3.9) cho thấy cơ chế phản ứng "
        "của hệ thống phân hóa rõ nét theo bản chất kinh tế của từng sự kiện. Tại Sự kiện 1 ngày 15/04/2024 chịu áp lực "
        "tỷ giá USD/VND và DXY làm VN-Index giảm -4,70%, tín hiệu vĩ mô đã bật đồng loạt trên cả ba chỉ báo ngoại sinh "
        "ngay từ phiên 12/04/2024; bước sang ngày 15/04, áp lực bán chủ động tích tụ dần từ sáng sang đầu giờ chiều, "
        "biên độ Basis tách giãn tới 11,73 điểm và khối lượng VN30F1M tăng lên 289.771 hợp đồng, giúp mô hình ghi nhận "
        "sự cộng hưởng đa tầng trước khi nhịp giảm tăng tốc về cuối phiên."
    )
    builder.add_p(
        "Tại Sự kiện 2 ngày 03/04/2025 chịu cú sốc thuế quan đối ứng của Hoa Kỳ công bố qua đêm làm VN-Index giảm -6,68%, "
        "VN30 mở cửa lúc 09:15 đã nhảy khoảng trống giảm ngay -3,06%, xuyên thủng ngưỡng căng thẳng -2,0% trước khi các "
        "chỉ báo nến nội phiên kịp tích lũy khiến thời gian cảnh báo sớm nội phiên mang dấu âm -6 phút. Tuy nhiên, ngay "
        "từ phiên liền trước 02/04/2025, M2 đã phát tín hiệu cảnh báo trong 19,3% thời lượng phiên nhờ chỉ số VIX duy trì "
        "ở 21,51 và dao động Basis sớm. Ngược lại, vào buổi chiều 03/04/2025, hiện tượng diện rộng cổ phiếu bị khóa sàn "
        "cứng ±7% đã bộc lộ giới hạn cấu trúc của dữ liệu nến khớp lệnh khi làm Garman–Klass tụt về 0,0 và VPIN giảm về "
        "0,07, khiến điểm M2 rút về vùng xanh đúng lúc rủi ro ngoài thực tế ở mức cao nhất."
    )
    builder.add_p(
        "Khác biệt hoàn toàn với E2, Sự kiện 3 ngày 20/10/2025 mang bản chất cú sốc giải chấp ký quỹ nội tại làm VN-Index "
        "giảm -5,47% với hơn 100 mã giảm sàn, khối lượng VN30F1M tăng lên 328.417 hợp đồng và Basis tách giãn 19,85 điểm. "
        "Do áp lực bán tích tụ dần từ đầu phiên sáng trước khi bùng phát mạnh vào buổi chiều, sự kết hợp giữa bối cảnh "
        "VIX T-1 ở mức 20,78 với các chỉ báo dòng lệnh nội phiên đã giúp M2 phát tín hiệu đỏ sớm ngay lúc 09:15, tạo ra "
        "197 phút cảnh báo sớm trước thời điểm VN30 phá ngưỡng -2,0%. So sánh ba sự kiện khẳng định hệ thống phát huy "
        "hiệu quả rõ nhất đối với các cú sốc thanh khoản nội tại có quá trình tích tụ trong phiên."
    )

    builder.add_h3("3.3.4. Đối chứng cắt bỏ từng phần, phân tích hạn chế hiệu năng và độ nhạy 1 phút so với 5 phút")
    builder.add_p(
        "Bảng 3.8, Bảng 3.9 cùng Hình 3.8 và Hình 3.9 tổng hợp kết quả kiểm định cắt bỏ từng phần và thời gian cảnh báo "
        "sớm trên cả ba sự kiện. Trên tập ngoài mẫu gộp gồm 25.970 phút của E2 và E3, ROC-AUC tăng đều theo từng lớp "
        "thông tin bổ sung từ mô hình cơ sở ở mức 0,5979 lên M1 ở mức 0,6280 và đạt cao nhất ở M2 với 0,6737, đồng thời "
        "tỷ lệ báo động giả ở mức vàng trở lên giảm gần một nửa từ 9,54% ở M1 xuống 4,86% ở M2. Kiểm định phi tham số "
        "Mann–Whitney U xác nhận điểm M2 tại các phút căng thẳng cao hơn có ý nghĩa thống kê so với phút bình thường với "
        "p = 4,01 × 10⁻¹⁶², còn kiểm định Kruskal–Wallis xác nhận |Basis|, VPIN, Garman–Klass và lợi suất VN30 phân hóa "
        "rõ rệt qua ba mức cảnh báo với mọi giá trị p nhỏ hơn 10⁻⁵⁸ như trình bày tại Phụ lục B."
    )
    builder.add_p(
        "Cần diễn giải một cách thận trọng rằng mức ROC-AUC ngoài mẫu 0,6737 và PR-AUC 0,1608 — tương đương gấp khoảng "
        "1,89 lần xác suất nền 8,50% của các phút căng thẳng — phản ánh năng lực sàng lọc rủi ro ở mức vừa phải thay vì "
        "dự báo chính xác tuyệt đối. Có ba nguyên nhân thực nghiệm trực tiếp giải thích mức hiệu năng này. Thứ nhất, kỷ "
        "luật kiểm soát rò rỉ dữ liệu buộc mô hình chỉ được hiệu chuẩn trên duy nhất một cú sốc lịch sử E1 rồi khóa cứng "
        "tham số sang hai cú sốc năm 2025 có cơ chế kinh tế khác biệt. Thứ hai, ở Sự kiện 2, cú sốc thuế quan công bố qua "
        "đêm tạo bước nhảy giảm -3,06% ngay phút mở cửa nằm ngoài khả năng báo trước của bất kỳ chuỗi nến nội phiên nào. "
        "Thứ ba, nghịch lý khóa sàn ±7% buổi chiều ngày 03/04/2025 đã làm giảm đột ngột giá trị Garman–Klass và VPIN, kéo "
        "PR-AUC của M2 ở E2 xuống 0,1716 thấp hơn mức 0,2255 của mô hình cơ sở vốn hưởng lợi từ phương sai 30 phút liền "
        "trước. Bằng chứng này xác nhận trực tiếp lý thuyết về hiệu ứng biến dạng tín hiệu giao dịch dưới cơ chế biên độ "
        "giá [17] và cho thấy dữ liệu nến 1 phút hiện tại chưa đủ để duy trì cảnh báo liên tục một khi cổ phiếu đã khóa sàn."
    )

    abl_df = pd.read_csv(csv_dir / "ablation_study_summary.csv")
    abl_rows = [
        [
            str(r["role"]), str(r["model"]).replace("_", " "),
            f"{fmt_vi(r['tpr_yellow_plus']*100, 1)}%", f"{fmt_vi(r['far_yellow_plus']*100, 2)}%",
            fmt_vi(r["nsr_yellow_plus"], 3), f"{fmt_vi(r['far_red']*100, 2)}%",
            fmt_vi(r["pr_auc"], 4), fmt_vi(r["roc_auc"], 4),
        ]
        for _, r in abl_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.8. Kết quả kiểm định cắt bỏ từng phần đối chứng mô hình cơ sở, M1 và M2 trên ba sự kiện",
        ["Phạm vi", "Mô hình", "TPR (Y+)", "FAR (Y+)", "NSR (Y+)", "FAR (RED)", "PR-AUC", "ROC-AUC"],
        abl_rows,
        source="Nguồn: Kết quả thực nghiệm kiểm định cắt bỏ từng phần (ablation_study_summary.csv).",
        col_widths=[3.2, 2.7, 1.6, 1.6, 1.6, 1.6, 1.6, 1.6],
    )

    builder.add_figure(
        png_dir / "ews_ablation_comparison.png",
        "Hình 3.8. So sánh ROC-AUC, NSR (YELLOW+) và FAR (RED) ngoài mẫu giữa mô hình cơ sở, M1 và M2",
        "Nguồn: Kết quả kiểm định cắt bỏ từng phần của tác giả.",
        width_cm=14.8,
    )

    lead_df = pd.read_csv(csv_dir / "shock_lead_time_analysis.csv")
    lead_rows = [
        [
            f"{r['event_id']} ({r['shock_date']})", str(r["model"]).replace("_", " "),
            str(r["first_yellow_ts"])[11:16], str(r["first_red_ts"])[11:16],
            str(r["first_breach_neg2pct_ts"])[11:16], f"{int(r['lead_yellow_to_breach_min']):+d} phút",
            f"{fmt_vi(r['prev_day_warn_pct'], 1)}%", f"{fmt_vi(r['shock_day_red_pct'], 1)}%",
        ]
        for _, r in lead_df.iterrows()
    ]
    builder.add_table(
        "Bảng 3.9. Thời gian cảnh báo sớm và tỷ lệ cảnh báo phiên T-1 qua ba cú sốc",
        ["Sự kiện (Ngày sốc)", "Mô hình", "Vàng đầu", "Đỏ đầu", "Vỡ -2%", "Cảnh báo sớm", "Báo T-1", "% Đỏ sốc"],
        lead_rows,
        source="Nguồn: Phân tích thời gian cảnh báo sớm (shock_lead_time_analysis.csv).",
        col_widths=[3.4, 2.5, 1.5, 1.5, 1.5, 1.8, 1.7, 1.6],
    )

    builder.add_figure(
        png_dir / "ews_3shocks_timeline.png",
        "Hình 3.9. Diễn biến VN30 và vùng cảnh báo ba mức trong ba ngày sốc",
        "Nguồn: Trích xuất từ bảng mart_ews_1m.parquet của tác giả.",
        width_cm=14.6,
    )

    builder.add_p(
        "Kiểm định độ nhạy giữa tần suất lấy mẫu 1 phút và 5 phút [26] tại Bảng 3.10 và Hình 3.10 cho thấy việc tổng hợp "
        "sang nến 5 phút lọc bỏ đáng kể nhiễu vi cấu trúc và cải thiện đồng thời hiệu năng của cả ba mô hình trên tập "
        "ngoài mẫu gộp. Đối với M2, PR-AUC tăng từ 0,1608 lên 0,1895 tương đương mức cải thiện 17,8%, tỷ số nhiễu trên "
        "tín hiệu NSR giảm từ 0,404 xuống 0,319 và tỷ lệ báo động giả mức đỏ hạ từ 1,58% xuống 1,26%. Kết quả này gợi ý "
        "rằng trong thực tiễn giám sát, khung 5 phút phù hợp hơn cho phát tín hiệu cảnh báo tổng hợp ổn định, còn khung "
        "1 phút giữ vai trò quan sát chi tiết diễn biến giá quanh các thời điểm chuyển phiên ATO và ATC."
    )

    sens_df = pd.read_csv(csv_dir / "sensitivity_1m_vs_5m.csv")
    s_oos = sens_df[sens_df["event_scope"] == "OOS_E2_E3"]
    s_rows = [
        [
            str(r["timeframe"]), str(r["model"]).replace("_", " "), fmt_vi(int(r["n_bars_eval"]), 0),
            f"{fmt_vi(r['tpr_yellow_plus']*100, 1)}%", f"{fmt_vi(r['far_yellow_plus']*100, 2)}%",
            fmt_vi(r["nsr_yellow_plus"], 3), f"{fmt_vi(r['far_red']*100, 2)}%", fmt_vi(r["pr_auc"], 4),
        ]
        for _, r in s_oos.iterrows()
    ]
    builder.add_table(
        "Bảng 3.10. Kiểm định độ nhạy khung 1 phút so với 5 phút trên tập ngoài mẫu gộp (E2+E3)",
        ["Khung", "Mô hình", "Số nến OOS", "TPR (Y+)", "FAR (Y+)", "NSR (Y+)", "FAR (RED)", "PR-AUC"],
        s_rows,
        source="Nguồn: Kết quả kiểm định độ nhạy tần suất (sensitivity_1m_vs_5m.csv).",
        col_widths=[1.4, 2.9, 2.0, 1.8, 1.8, 1.8, 1.9, 1.9],
    )

    builder.add_figure(
        png_dir / "ews_sensitivity_1m_vs_5m.png",
        "Hình 3.10. So sánh hiệu năng ngoài mẫu giữa khung lấy mẫu 1 phút và 5 phút",
        "Nguồn: Kết quả kiểm định độ nhạy của tác giả theo [26].",
        width_cm=14.6,
    )

    builder.add_h2("3.4. Thảo luận tổng hợp theo ba câu hỏi nghiên cứu")
    builder.add_p(
        "Tổng hợp toàn bộ bằng chứng thực nghiệm tại Chương 3 cho phép trả lời trực tiếp ba câu hỏi nghiên cứu đã đặt ra "
        "từ Mở đầu. Đối với Câu hỏi nghiên cứu 1 về kỹ thuật dữ liệu và hiệu năng, kiến trúc hồ dữ liệu ba tầng trên "
        "DuckDB kết hợp Parquet ZSTD cùng sổ quản lý SHA-256, vùng cách ly và đối soát đa nguồn đã nạp sạch 535.928 bản "
        "ghi với sai lệch bảo toàn bằng 0, đạt tính lũy đẳng tuyệt đối khi chạy lại và vượt qua 18/18 ca kiểm thử tự "
        "động. Hệ thống đồng thời đạt hệ số tăng tốc trung bình 24,59 lần ở tải 1x, tiết kiệm 82,4% dung lượng đĩa và mở "
        "rộng mượt mà tới 10x gồm 4,35 triệu dòng với tốc độ nhanh hơn 119,06 lần cùng mức RAM vật lý thấp hơn 60 lần so "
        "với Pandas trên CSV."
    )
    builder.add_p(
        "Đối với Câu hỏi nghiên cứu 2 về động thái rủi ro bốn tầng, kết quả thực nghiệm xác nhận tính liên thông rõ rệt "
        "từ biến động toàn cầu đến vi cấu trúc nội phiên tại Việt Nam. Áp lực vĩ mô trễ một phiên làm tăng gấp 2,74 lần "
        "xác suất xuất hiện phiên giảm sâu ≤ -2% ở ngày tiếp theo; chỉ số Absorption Ratio của 8 ngành HOSE duy trì ở "
        "vùng đồng pha cao từ 0,738 đến 0,819 tại ba ngày cú sốc; còn ở cấp 1 phút, biên độ Basis tách giãn tới 23,17 "
        "điểm, khối lượng phái sinh tăng 1,15 đến 1,45 lần, độ kém thanh khoản Amihud phân hóa mạnh giữa bốn nhóm cổ phiếu "
        "và mật độ giá trị giao dịch dồn gấp 15 lần vào phiên ATC."
    )
    builder.add_p(
        "Đối với Câu hỏi nghiên cứu 3 về hiệu quả cảnh báo sớm dưới kiểm soát rò rỉ dữ liệu, mô hình bốn tầng M2 với 0 "
        "vi phạm quy tắc DQ-08, cách ly 5 phiên hậu chấn và khóa tham số từ E1 đạt ROC-AUC ngoài mẫu cao nhất ở mức "
        "0,6737, giảm gần một nửa tỷ lệ báo động giả so với mô hình đơn tầng M1 từ 9,54% xuống 4,86% và phát cảnh báo sớm "
        "197 phút trên cú sốc giải chấp nội tại E3. Bên cạnh đó, thảo luận thực nghiệm chỉ rõ giới hạn khách quan khi gặp "
        "cú sốc nhảy khoảng trống qua đêm kết hợp khóa sàn ±7% tại E2 và xác nhận lợi ích giảm nhiễu khi chuyển sang "
        "khung lấy mẫu 5 phút."
    )

    builder.add_h1("TIỂU KẾT CHƯƠNG 3", page_break=False)
    builder.add_p(
        "Chương 3 đã báo cáo và phân tích đầy đủ các kết quả thực nghiệm của hệ thống tích hợp dữ liệu bốn tầng cùng mô "
        "hình cảnh báo sớm rủi ro thanh khoản trên dữ liệu thực tế TTCK Việt Nam giai đoạn 2023–2025. Ở khía cạnh kỹ "
        "thuật dữ liệu, đường ống đã chứng minh tính ổn định và khả năng kiểm toán cao qua việc nạp sạch 535.928 bản ghi, "
        "cách ly tường minh 41 bản ghi lỗi, tự động bổ khuyết phiên VN30 bị thiếu ngày 03/04/2025 nhờ đối soát đa nguồn, "
        "đạt 18/18 ca kiểm thử tự động và mang lại bước nhảy hiệu năng 24,59 lần ở tải 1x cũng như 119,06 lần với mức RAM "
        "thấp hơn 60 lần ở tải 10x."
    )
    builder.add_p(
        "Ở khía cạnh phân tích đa tầng và cảnh báo sớm, các kiểm định phi tham số đã xác nhận vai trò truyền dẫn của bối "
        "cảnh vĩ mô trễ một phiên, mức độ đồng pha 8 ngành ICB và bốn nhóm chỉ báo vi cấu trúc 1 phút qua ba sự kiện cú "
        "sốc khác nhau. Mô hình KLR bốn tầng M2 cho thấy lợi thế vượt trội về cân bằng giữa khả năng phát hiện và tỷ lệ "
        "báo động giả ngoài mẫu so với mô hình đơn tầng M1 và mô hình cơ sở VaR lịch sử, đặc biệt nổi bật trên cú sốc "
        "giải chấp nội tại ngày 20/10/2025 với thời gian cảnh báo sớm 197 phút và được cải thiện rõ rệt thêm khi tổng hợp "
        "sang khung 5 phút."
    )
    builder.add_p(
        "Quan trọng hơn, Chương 3 đã phân tích thẳng thắn các giới hạn thực nghiệm gồm mức ROC-AUC vừa phải dưới điều "
        "kiện hiệu chuẩn đơn sự kiện không rò rỉ dữ liệu, trọng số bằng 0 của chỉ báo AR dài hạn ở độ phân giải 1 phút "
        "và nghịch lý khóa sàn ±7% buổi chiều ngày 03/04/2025. Toàn bộ các phát hiện định lượng cùng những giới hạn thực "
        "tế này là cơ sở khoa học trực tiếp để xây dựng hàm ý ứng dụng, quy trình sử dụng báo cáo trong phiên và định "
        "hướng hoàn thiện hệ thống tại Chương 4."
    )


def add_chapter4(builder: Any, paths: Dict[str, Path]) -> None:
    pbi_img = paths["pbi_img"]
    builder.add_h1("CHƯƠNG 4: HÀM Ý ỨNG DỤNG", page_break=True)

    builder.add_h2("4.1. Hàm ý đối với xây dựng và quản trị hạ tầng dữ liệu tài chính")
    builder.add_p(
        "Kết quả thực nghiệm tại Mục 3.1 gợi mở bốn nguyên tắc kỹ thuật có thể triển khai trực tiếp tại các công ty chứng "
        "khoán quy mô vừa và nhỏ, quỹ đầu tư hoặc nhóm nghiên cứu tài chính có ngân sách hạ tầng hạn chế. Nguyên tắc thứ "
        "nhất là chuyển đổi lưu trữ chuỗi thời gian từ tệp CSV sang định dạng hướng cột Apache Parquet nén ZSTD kết hợp "
        "động cơ truy vấn nhúng DuckDB. Cách tiếp cận này giúp giảm từ 82,4% đến 84,1% dung lượng đĩa và xử lý được "
        "4,35 triệu dòng trong 0,21 giây với chỉ 45,5 MB RAM vật lý OS RSS, cho phép mở rộng giám sát lên toàn rổ VN100 "
        "ngay trên máy trạm thông thường mà không cần đầu tư cụm máy chủ phân tán tốn kém."
    )
    builder.add_p(
        "Nguyên tắc thứ hai là áp dụng bắt buộc cơ chế đối soát chéo tối thiểu hai nguồn dữ liệu độc lập đi kèm cơ chế bổ "
        "khuyết tự động. Bài học thực tế từ việc nguồn chính DNSE thiếu đúng phiên VN30 ngày 03/04/2025 và sai lệch quy "
        "ước khối lượng chỉ số VN30 cho thấy phụ thuộc vào một nguồn công khai duy nhất tiềm ẩn rủi ro đứt gãy dữ liệu "
        "ngay trong những ngày thị trường biến động mạnh nhất. Nguyên tắc thứ ba là minh bạch hóa chất lượng dữ liệu bằng "
        "vùng cách ly gắn mã lỗi và sổ trạng thái mã băm SHA-256 thay vì xóa ngầm bản ghi bất thường, giúp bảo đảm cả "
        "tính lũy đẳng lẫn dấu vết kiểm toán nội bộ. Nguyên tắc thứ tư là chuẩn hóa tầng dữ liệu phân tích theo lược đồ "
        "hình sao 4 bảng chiều và 4 bảng sự kiện nhằm tách bạch lớp kỹ thuật dữ liệu với lớp trực quan hóa BI và loại trừ "
        "lỗi nhân bản dòng khi nhà phân tích tự tạo biểu đồ."
    )

    builder.add_h2("4.2. Hàm ý quản trị rủi ro phòng thủ và quy trình sử dụng trong phiên")

    builder.add_h3("4.2.1. Quy trình sử dụng Dashboard trong một phiên giao dịch thực tế")
    builder.add_p(
        "Với định vị hỗ trợ quản trị rủi ro phòng thủ và không phát tín hiệu đặt lệnh hay tư vấn đầu tư, bộ phận quản trị "
        "rủi ro tại công ty chứng khoán hoặc nhà đầu tư phòng thủ có thể vận hành hệ thống báo cáo theo chu trình ba khung "
        "thời gian gắn liền với cấu trúc phiên giao dịch sàn HOSE. Trong khung giờ trước mở cửa từ 08:30 đến 09:00, người "
        "vận hành mở Trang 1 để kiểm tra bối cảnh trễ một phiên gồm số cờ áp lực vĩ mô từ VIX, USD/VND, DXY và mức độ "
        "đồng pha Absorption Ratio của 8 ngành ICB. Khi số cờ áp lực vĩ mô từ 2 trở lên hoặc VIX từ 20 trở lên, bộ phận "
        "rủi ro cần nâng mức chú ý ngay trước phiên ATO do xác suất xuất hiện phiên giảm sâu ≤ -2% tăng gấp 2,74 lần."
    )
    builder.add_p(
        "Bước sang phiên khớp lệnh liên tục sáng từ 09:15 đến 11:30, người sử dụng theo dõi song song điểm rủi ro M2 — ưu "
        "tiên khung 5 phút để lọc nhiễu và đối chiếu khung 1 phút khi biến động mạnh — cùng Trang 2 về độ tách giãn Basis "
        "VN30F1M − VN30, chỉ số VPIN và bảng theo dõi 8 cổ phiếu đại diện. Khi đèn chuyển sang mức vàng kèm chuỗi giải "
        "trình chỉ ra áp lực bán chủ động BVC/VPIN và Basis chiết khấu sâu, đội rủi ro công ty chứng khoán có thể chủ "
        "động rà soát danh sách các tài khoản ký quỹ đang sát ngưỡng cảnh báo. Trong khung phiên chiều và trước phiên ATC "
        "từ 13:00 đến 14:30 — giai đoạn biến động Garman–Klass tăng cao và thường bùng phát áp lực bán giải chấp trước "
        "khi thanh khoản dồn gấp 15 lần vào phiên ATC — nếu hệ thống chuyển sang mức đỏ kèm xác nhận khóa biên độ sàn ở "
        "nhóm nhạy ký quỹ và bất động sản, các biện pháp phòng thủ cần được kích hoạt sớm thay vì chờ sau 14:30 khi cổ "
        "phiếu có nguy cơ khóa sàn trắng bên mua."
    )

    builder.add_h3("4.2.2. Diễn giải tình huống cảnh báo đúng, cảnh báo sai và hàm ý theo nhóm đối tượng")
    builder.add_p(
        "Trong thực tế vận hành, người sử dụng cần nắm vững cách phân biệt giữa tình huống cảnh báo đúng và tình huống "
        "báo động giả dựa trên bằng chứng thực nghiệm tại Chương 3. Ở tình huống cảnh báo đúng điển hình như phiên ngày "
        "20/10/2025, trạng thái đỏ xuất hiện khi có sự cộng hưởng đồng thời giữa bối cảnh vĩ mô T-1 căng thẳng với ít "
        "nhất hai đến ba chỉ báo vi cấu trúc nội phiên gồm VPIN, Garman–Klass, Basis và cờ khóa biên độ, qua đó tạo ra "
        "khoảng đệm thời gian thực chất cho công tác chuẩn bị phòng thủ. Ngược lại, ở tình huống báo động giả chiếm "
        "khoảng 4,86% thời lượng ngày bình thường ở mức vàng trở lên và 1,58% ở mức đỏ, tín hiệu thường bật ngắn hạn khi "
        "VIX quốc tế duy trì cao làm nền điểm T-1 tăng sẵn nên chỉ cần một nhịp rung lắc kỹ thuật ngắn trong phiên cũng "
        "đủ đẩy điểm M2 vượt ngưỡng 0,27. Để hạn chế phản ứng quá mức, người dùng cần đọc trực tiếp chuỗi giải trình "
        "trigger_reason nhằm phân biệt cảnh báo thuần do yếu tố vĩ mô phiên trước với cảnh báo có xác nhận bán tháo nội "
        "phiên, đồng thời dùng khung 5 phút làm lớp xác nhận bổ sung. Bảng 4.1 tổng hợp khung hành động phòng thủ tương "
        "ứng cho ba nhóm đối tượng sử dụng."
    )

    builder.add_table(
        "Bảng 4.1. Khung hành động quản trị rủi ro phòng thủ theo mức cảnh báo và nhóm đối tượng",
        ["Mức cảnh báo", "Bộ phận QTRR tại CTCK / Quỹ", "Nhóm nghiên cứu & Giám sát", "Nhà đầu tư cá nhân phòng thủ"],
        [
            ["GREEN (M2 < 0,27)", "Vận hành hạn mức ký quỹ bình thường; theo dõi bối cảnh AR 8 ngành cuối phiên.", "Ghi nhận trạng thái thanh khoản cơ sở làm mốc tham chiếu.", "Duy trì kế hoạch phân bổ tài sản đã định; không cần điều chỉnh khẩn."],
            ["YELLOW (0,27 ≤ M2 < 0,35)", "Chuyển sang giám sát cận cảnh khung 5m/1m; rà soát sớm tài khoản ký quỹ nhóm N2, N3.", "Theo dõi độ tách giãn Basis và kiểm tra nguyên nhân từ Vĩ mô T-1 hay nội phiên.", "Hạn chế mở mới vị thế sử dụng đòn bẩy cao; kiểm tra tỷ lệ an toàn tài khoản."],
            ["RED (M2 ≥ 0,35)", "Kích hoạt quy trình cảnh báo sớm xử lý ký quỹ trước khi lan rộng khóa sàn ±7% và phiên ATC.", "Đánh giá độ rộng lan truyền 8 ngành ICB, tỷ lệ khóa sàn và độ lệch quỹ ETF.", "Ưu tiên bảo toàn thanh khoản, chủ động hạ đòn bẩy ký quỹ theo kỷ luật cá nhân."],
        ],
        source="Nguồn: Đề xuất của tác giả gắn với kết quả thực nghiệm Chương 3.",
        col_widths=[2.7, 4.7, 4.1, 4.0],
    )

    builder.add_h2("4.3. Thiết kế Dashboard, kiến trúc DAX và đối chiếu định vị sản phẩm")

    builder.add_h3("4.3.1. Kiến trúc kết nối Power Query, mô hình DAX và diễn giải bốn trang Dashboard")
    builder.add_p(
        "Tầng trình diễn nghiệp vụ được xây dựng gồm bốn trang Dashboard theo phong cách bảng điều khiển tài chính nền "
        "sáng phù hợp cho cả giám sát trực tiếp trên màn hình lẫn in ấn báo cáo, kết nối trực tiếp vào 8 bảng Parquet "
        "lược đồ hình sao thông qua mã Power Query M tham số hóa động và bộ hơn 40 thước đo DAX tổ chức trong bảng "
        "_Measures. Mô hình quan hệ duy trì chín liên kết một–nhiều một chiều từ 4 bảng chiều sang 4 bảng sự kiện; riêng "
        "hai cột ngày trễ macro_lag_date và sector_lag_date trong bảng mart_ews_1m được cố ý không nối trực tiếp vào "
        "dim_date nhằm tránh phát sinh vòng lặp ngữ cảnh lọc và bảo toàn tính toàn vẹn của quy tắc trễ một phiên. Các "
        "thước đo trọng yếu đều được đối chiếu chéo khớp 100% với bảng số liệu gốc Mốc FREEZE. Hình 4.1, Hình 4.2, "
        "Hình 4.3 và Hình 4.4 minh họa lần lượt cấu trúc bốn trang Dashboard."
    )
    builder.add_p(
        "Cụ thể, Trang 1 về Radar rủi ro tổng quan (Hình 4.1) phục vụ theo dõi nhanh trạng thái thanh khoản thị trường "
        "với năm thẻ KPI đầu trang gồm mức đèn và điểm M2 đỉnh, thời gian cảnh báo sớm tại E3, bối cảnh VIX phiên trước, "
        "chỉ số Absorption Ratio 8 ngành và kiểm chứng quy tắc DQ-08 đạt 0 vi phạm, đi kèm đồng hồ đo điểm rủi ro, chuỗi "
        "diễn biến VN30 gắn vùng màu cảnh báo, bản đồ nhiệt 8 ngành ICB và bảng nhật ký giải trình nguyên nhân từng phút. "
        "Trang 2 về Liên thị trường và vi cấu trúc cấp phút (Hình 4.2) tập trung phân tích kênh truyền dẫn giữa phái "
        "sinh, quỹ ETF và cơ sở qua đồ thị tách giãn Basis 1 phút trong ba ngày sốc, bảng theo dõi 8 cổ phiếu đại diện, "
        "biểu đồ khuếch đại biến động giữa bốn nhóm cổ phiếu và hồ sơ thanh khoản chữ U theo khung giờ HOSE."
    )
    builder.add_p(
        "Tiếp nối hai trang giám sát, Trang 3 về Giải phẫu ba cú sốc và kiểm định cắt bỏ từng phần (Hình 4.3) trình bày "
        "bằng chứng định lượng cho năng lực của mô hình qua biểu đồ ROC-AUC ngoài mẫu, đối chiếu độ nhạy khung 1 phút so "
        "với 5 phút, bảng thời gian cảnh báo sớm và hộp phân tích cơ chế kinh tế bao gồm nghịch lý khóa sàn ±7% tại E2. "
        "Trang 4 về Quản trị chất lượng dữ liệu DE và kiểm thử tăng tải (Hình 4.4) phục vụ công tác kiểm toán kỹ thuật "
        "với các chỉ tiêu bảo toàn 535.928 dòng sạch trên 41 bản ghi cách ly, biểu đồ tăng tốc S1 đến S4, đường cong tăng "
        "tải 1x đến 10x, bảng đối soát 9 cặp nguồn VCI–DNSE–VNDirect và ma trận 18/18 ca kiểm thử Pytest. Danh mục mười "
        "thước đo DAX cốt lõi đại diện và bảng nguồn tương ứng được hệ thống hóa tại Bảng 4.2."
    )
    builder.add_table(
        "Bảng 4.2. Danh mục các thước đo DAX cốt lõi và bảng nguồn trong mô hình Power BI",
        ["Tên Measure DAX", "Trang sử dụng", "Bảng nguồn lược đồ sao", "Ý nghĩa nghiệp vụ & Kiểm soát ngữ cảnh lọc"],
        [
            ["Current Risk Score M2", "Trang 1, 3", "mart_ews_1m", "Điểm rủi ro M2 lớn nhất trong kỳ lọc trên thang [0, 1]"],
            ["Current Alert Level", "Trang 1", "mart_ews_1m", "Phân loại GREEN / YELLOW / RED theo ngưỡng khóa E1 (0,27 / 0,35)"],
            ["Alert Color HEX", "Trang 1, 3", "mart_ews_1m", "Mã màu điều kiện xanh, vàng, đỏ đồng bộ toàn bộ thẻ KPI"],
            ["Top Trigger Reason", "Trang 1", "mart_ews_1m", "Truy xuất chuỗi giải trình trigger_reason tại mốc điểm M2 đỉnh"],
            ["DQ-08 Leakage Violations", "Trang 1, 4", "mart_ews_1m", "Đếm số dòng có macro_lag_date ≥ trade_date (xác nhận = 0)"],
            ["Avg Intraday Basis (bps)", "Trang 2", "mart_microstructure_1m", "Trung bình chênh lệch VN30F1M − VN30 theo phút và kỳ sự kiện"],
            ["Market VPIN Rolling", "Trang 1, 2", "mart_microstructure_1m", "Chỉ số dòng lệnh độc hại cuốn chiếu 50 nến trên toàn rổ giám sát"],
            ["Zero Range Bar Pct", "Trang 2", "mart_microstructure_1m", "Tỷ lệ nến khóa biên độ H = L phản ánh trạng thái khóa sàn ±7%"],
            ["OOS ROC-AUC M2", "Trang 3", "ablation_study_summary", "Hiển thị ROC-AUC ngoài mẫu E2+E3 (0,6737) đối chứng mô hình cơ sở"],
            ["Scaling Speedup 10x", "Trang 4", "benchmark_de_scaling", "Hệ số tăng tốc DuckDB so với Pandas ở tải 4,35 triệu dòng (119,06x)"],
        ],
        source="Nguồn: Từ điển công thức DAX (PowerBI_DAX_Dictionary.md).",
        col_widths=[3.6, 2.0, 3.6, 6.3],
    )

    builder.add_figure(
        pbi_img / "Trang_01_Radar_Rui_Ro_Tong_Quan.png",
        "Hình 4.1. Dashboard Trang 1 — Radar rủi ro tổng quan, nến VN30 và nhật ký giải thích",
        "Nguồn: Sản phẩm trực quan hóa của tác giả từ mart_ews_1m và mart_microstructure_1m.",
        width_cm=15.0,
    )
    builder.add_figure(
        pbi_img / "Trang_02_Lien_Thi_Truong_va_Basis.png",
        "Hình 4.2. Dashboard Trang 2 — Liên thị trường Basis 1m, bảng điện tử 8 mã và hồ sơ HOSE",
        "Nguồn: Sản phẩm trực quan hóa của tác giả từ mart_microstructure_1m.",
        width_cm=15.0,
    )
    builder.add_figure(
        pbi_img / "Trang_03_Giai_Phau_3_Cu_Soc_va_Ablation.png",
        "Hình 4.3. Dashboard Trang 3 — Giải phẫu ba cú sốc, kiểm định cắt bỏ và độ nhạy 1m vs 5m",
        "Nguồn: Sản phẩm trực quan hóa của tác giả từ bộ dữ liệu chốt Mốc FREEZE.",
        width_cm=15.0,
    )
    builder.add_figure(
        pbi_img / "Trang_04_Quan_Tri_Du_Lieu_DE_va_Benchmark.png",
        "Hình 4.4. Dashboard Trang 4 — Quản trị chất lượng DE, đối soát đa nguồn và tăng tải 10x",
        "Nguồn: Sản phẩm trực quan hóa của tác giả từ kết quả đo hiệu năng DE và đối soát.",
        width_cm=15.0,
    )

    builder.add_h3("4.3.2. Đối chiếu định vị sau triển khai với giải pháp thương mại")
    builder.add_p(
        "Đối chiếu kết quả kiểm chứng sau triển khai với các công cụ thương mại trên thị trường tại Bảng 4.3 cho thấy hệ "
        "thống nghiên cứu không nhằm thay thế toàn bộ tính năng bảng giá hay dữ liệu báo cáo tài chính doanh nghiệp của "
        "các gói định chế, mà bổ sung trực tiếp mảnh ghép còn thiếu về kho dữ liệu mở có đối soát đa nguồn, chi phí bản "
        "quyền bằng 0 và mô hình cảnh báo rủi ro thanh khoản cấp phút có khả năng giải thích."
    )

    builder.add_table(
        "Bảng 4.3. Đối chiếu định vị sau triển khai giữa hệ thống nghiên cứu và giải pháp thương mại",
        ["Trục so sánh", "Kết quả kiểm chứng của hệ thống", "Giá trị bổ sung so với sản phẩm thương mại"],
        [
            ["Chi phí & Mở rộng", "0 đồng bản quyền; 4,35M dòng xử lý trong 0,21s với 45,5 MB RAM.", "Giảm đáng kể rào cản chi phí so với gói định chế (~400 USD/tháng)."],
            ["Chất lượng dữ liệu", "Đối soát 9 cặp nguồn; tự bổ khuyết VN30 03/04/2025; lệch dòng = 0.", "Khắc phục rủi ro thiếu dữ liệu ngầm ở các nền tảng đơn nguồn đóng kín."],
            ["Cảnh báo rủi ro", "ROC-AUC ngoài mẫu 0,674; giảm 49% FAR; báo sớm 197 phút ở E3.", "Minh bạch nguyên nhân từng phút và có kiểm định chống rò rỉ ngoài mẫu."],
            ["Tích hợp nội bộ", "8 bảng Parquet ZSTD (28,1 MB), SQL DuckDB và hơn 40 công thức DAX.", "Dễ triển khai tại chỗ kết nối dữ liệu ký quỹ nội bộ mà không lộ ra ngoài."],
        ],
        source="Nguồn: Tổng hợp đánh giá sau triển khai của tác giả.",
        col_widths=[3.0, 6.2, 6.3],
    )

    builder.add_h2("4.4. Điều kiện triển khai, hạn chế thực tế và hướng phát triển")

    builder.add_h3("4.4.1. Điều kiện hạ tầng, tổ chức gói sản phẩm và quy trình tái lập")
    builder.add_p(
        "Về điều kiện triển khai và tái lập, hệ thống vận hành ổn định trên cấu hình máy tính cá nhân hoặc máy trạm văn "
        "phòng phổ thông sử dụng hệ điều hành Windows 10 hoặc 11 bản 64-bit, bộ nhớ RAM từ 8 GB trở lên, dung lượng đĩa "
        "trống tối thiểu 2 GB, môi trường Python 3.11 trở lên cùng các thư viện DuckDB, PyArrow, Pandas, SciPy, "
        "Scikit-learn, Pytest và Power BI Desktop để mở tầng báo cáo trực quan. Toàn bộ mã nguồn và sản phẩm nghiên cứu "
        "được tổ chức tường minh thành năm thư mục độc lập như hệ thống hóa tại Bảng 4.4. Nhờ 61 tệp nguồn thô đã được "
        "đóng băng trong data/raw/ kèm danh mục mã băm SHA-256 của 36 tệp Mốc FREEZE, bất kỳ người kiểm định nào cũng có "
        "thể thực thi lại toàn bộ chuỗi lệnh từ ingest đến pytest hoàn toàn ngoại tuyến và đối khớp nguyên vẹn mọi bảng "
        "số liệu trong khóa luận."
    )
    builder.add_table(
        "Bảng 4.4. Cấu trúc năm thư mục sản phẩm và gói minh chứng tái lập nộp hội đồng",
        ["Thư mục gốc", "Thành phần chính bên trong", "Minh chứng kiểm định & Tái lập"],
        [
            ["01. Tài liệu và Thiết kế", "Tổng quan dự án, BRD, từ điển dữ liệu, sơ đồ kiến trúc & ERD", "Cơ sở đối chiếu yêu cầu nghiệp vụ và lược đồ hình sao"],
            ["02. Pipeline ETL", "pipeline_config.yaml, src/, main.py, data/{raw,staging,quarantine,mart}", "61 tệp thô SHA-256, etl_manifest.duckdb và 8 bảng Parquet"],
            ["03. Kiểm thử và Đối soát", "Test_Cases_Matrix.md, truy vấn SQL kiểm tra, 3 bộ Pytest", "18/18 ca kiểm thử PASS gồm tiêm lỗi 6 dòng và chống rò rỉ"],
            ["04. Phân tích và Dashboard", "PowerQuery_Load_All_Tables.pq, giao diện JSON, từ điển DAX, 4 ảnh Dashboard", "Kết nối trực tiếp Parquet lược đồ sao và bản HTML tương tác"],
            ["05. Benchmark và Báo cáo", "Báo cáo từng tuần, gói Mốc FREEZE 36 tệp, toàn văn khóa luận", "FREEZE_MANIFEST_SHA256.csv và BANG_SO_LIEU_CHOT_KLTN_FREEZE.md"],
        ],
        source="Nguồn: Cấu trúc kho sản phẩm của khóa luận.",
        col_widths=[3.7, 6.2, 5.6],
    )

    builder.add_h3("4.4.2. Hạn chế thực tế và hướng phát triển tiếp theo")
    builder.add_p(
        "Bên cạnh các kết quả đã đạt được, nghiên cứu nhìn nhận thẳng thắn bốn hạn chế cần lưu ý khi mở rộng vào môi "
        "trường vận hành thực tế. Thứ nhất về dữ liệu sổ lệnh, hệ thống mới khai thác nến khớp lệnh OHLCV 1 phút công "
        "khai và chưa có sổ lệnh chờ cấp hai phản ánh khối lượng dư bán giá sàn, dẫn đến nghịch lý khóa sàn ±7% vào chiều "
        "ngày 03/04/2025. Thứ hai về điều kiện vận hành thời gian thực, phiên bản hiện tại xử lý theo lô và gia tăng trên "
        "dữ liệu đã đóng băng; để chạy trực tuyến trong phiên cần giải quyết thêm các bài toán kỹ thuật về độ trễ đường "
        "truyền WebSocket, xử lý mất gói tin, cập nhật nến chưa đóng cửa và đồng bộ đồng hồ giữa nguồn phái sinh với cơ "
        "sở. Thứ ba về cỡ mẫu hiệu chuẩn, kỷ luật phân chia nối tiếp theo thời gian khiến tập hiệu chuẩn chỉ chứa một cú "
        "sốc lịch sử E1, làm hạn chế khả năng tối ưu ngưỡng cho nhiều dạng cú sốc ngoại sinh khác nhau. Thứ tư, chỉ số "
        "Absorption Ratio 60 phiên biến đổi chậm nên chưa đóng góp trực tiếp vào trọng số cảnh báo ở độ phân giải 1 phút."
    )
    builder.add_p(
        "Từ nền tảng kiến trúc hiện có, nghiên cứu đề xuất bốn hướng mở rộng tiếp theo. Trước hết là mở rộng danh mục "
        "giám sát từ 11 mã lên toàn bộ rổ VN100 hoặc toàn sàn HOSE và HNX, kết hợp dữ liệu giao dịch khối ngoại, tự doanh "
        "và hợp đồng tương lai kỳ hạn kế tiếp VN30F2M. Tiếp theo là nâng cấp sang kiến trúc xử lý luồng thời gian thực "
        "qua giao thức WebSocket của các công ty chứng khoán kết hợp bộ đệm sự kiện phân tán và cơ chế gửi cảnh báo tự "
        "động qua ứng dụng nhắn tin nội bộ. Thứ ba là thử nghiệm các mô hình học máy xác suất hiệu chuẩn như hồi quy "
        "Logistic, LightGBM hoặc mô hình Markov ẩn chuyển chế độ kết hợp dữ liệu dư bán giá sàn cấp hai khi tích lũy đủ "
        "nhiều giai đoạn cú sốc hơn. Cuối cùng là triển khai tại chỗ trong hạ tầng nội bộ của công ty chứng khoán để liên "
        "kết trực tiếp trạng thái đèn cảnh báo với danh mục ký quỹ theo từng nhóm tài khoản mà vẫn bảo mật tuyệt đối dữ "
        "liệu khách hàng."
    )

    builder.add_h1("TIỂU KẾT CHƯƠNG 4", page_break=False)
    builder.add_p(
        "Chương 4 đã chuyển hóa toàn bộ các phát hiện kỹ thuật và định lượng của khóa luận thành hệ thống hàm ý ứng dụng "
        "cụ thể cho cả công tác xây dựng hạ tầng dữ liệu lẫn nghiệp vụ quản trị rủi ro phòng thủ trên TTCK Việt Nam. Bốn "
        "nguyên tắc kỹ thuật gồm lưu trữ hướng cột Parquet kết hợp DuckDB, đối soát chéo đa nguồn có dự phòng, kiểm toán "
        "minh bạch qua vùng cách ly cùng mã băm SHA-256 và chuẩn hóa lược đồ hình sao cung cấp lộ trình triển khai chi "
        "phí thấp cho các đơn vị nghiên cứu và doanh nghiệp chứng khoán quy mô vừa và nhỏ."
    )
    builder.add_p(
        "Ở góc độ nghiệp vụ, chương đã đề xuất quy trình vận hành Dashboard theo ba khung giờ đặc thù của sàn HOSE, hướng "
        "dẫn cụ thể cách phân biệt giữa tình huống cảnh báo đúng với báo động giả thông qua chuỗi giải trình nguyên nhân "
        "và khung 5 phút, đồng thời hệ thống hóa khung hành động phòng thủ tương ứng cho ba nhóm đối tượng sử dụng. Kiến "
        "trúc kết nối Power Query động, mười thước đo DAX cốt lõi, minh họa bốn trang Dashboard nền sáng và bảng đối "
        "chiếu định vị sau triển khai cho thấy hệ thống lấp đầy khoảng trống thực tế về hạ tầng phân tích rủi ro mở."
    )
    builder.add_p(
        "Cuối cùng, Chương 4 đã xác định rõ điều kiện hạ tầng, cấu trúc năm thư mục sản phẩm bảo đảm tái lập ngoại tuyến, "
        "nhìn nhận khách quan bốn giới hạn cốt lõi khi tiến tới triển khai thời gian thực và phác thảo bốn hướng mở rộng "
        "khả thi. Những tổng hợp toàn diện này khép lại phần nội dung chính và làm tiền đề cho phần Kết luận tổng quát "
        "của khóa luận."
    )


def add_conclusion_refs_appendices(builder: Any, paths: Dict[str, Path]) -> None:
    csv_dir = paths["freeze_csv"]

    # =========================================================================
    # KẾT LUẬN (~2 TRANG, 7 ĐOẠN MẠCH LẠC CHUẨN HỌC THUẬT)
    # =========================================================================
    builder.add_h1("KẾT LUẬN", page_break=True)
    builder.add_p(
        "Khóa luận tốt nghiệp đã tiếp cận bài toán giám sát và cảnh báo sớm rủi ro thanh khoản trên Thị trường Chứng "
        "khoán Việt Nam dưới góc nhìn tích hợp liên ngành giữa Kỹ thuật dữ liệu và Tài chính định lượng. Thay vì dừng ở "
        "các mô tả thống kê cuối ngày hoặc các mô hình thử nghiệm rời rạc thiếu kiểm soát rò rỉ dữ liệu, nghiên cứu đã "
        "thiết kế, triển khai và kiểm chứng một hệ thống khép kín từ thu thập đóng băng dữ liệu công khai bốn tầng, chuẩn "
        "hóa và đối soát đa nguồn, mô hình hóa lược đồ hình sao trên hạ tầng hướng cột đến xây dựng cơ chế cảnh báo sớm "
        "ba mức độ có khả năng giải thích và trình diễn trên bốn trang Dashboard. Qua quá trình thực nghiệm trên giai "
        "đoạn 2023–2025 và ba sự kiện cú sốc lịch sử, khóa luận đã giải đáp đầy đủ ba câu hỏi nghiên cứu đặt ra ban đầu."
    )
    builder.add_p(
        "Đối với Câu hỏi nghiên cứu thứ nhất về thiết kế hạ tầng dữ liệu và hiệu năng xử lý, kết quả triển khai xác nhận "
        "kiến trúc hồ dữ liệu cục bộ ba tầng sử dụng Python, DuckDB và Apache Parquet nén ZSTD đáp ứng đầy đủ các tiêu "
        "chuẩn quản trị chất lượng theo khung DAMA-DMBOK. Hệ thống đã đóng băng 61 tệp nguồn thực tế kèm mã băm SHA-256 "
        "từ bốn nhà cung cấp VCI, DNSE, VNDirect và Yahoo Finance, nạp sạch 535.928 bản ghi và cách ly tường minh 41 bản "
        "ghi vi phạm với sai lệch bảo toàn bằng 0, chứng minh tính lũy đẳng tuyệt đối khi chạy lại chế độ gia tăng và tự "
        "động bổ khuyết phiên VN30 bị thiếu ngày 03/04/2025 nhờ đối soát chéo đa nguồn. Toàn bộ 18/18 ca kiểm thử tự động "
        "đều đạt chuẩn, trong đó bao gồm kịch bản tiêm lỗi có nhãn 6 mẫu và kiểm thử hồi quy chống rò rỉ dữ liệu. Về hiệu "
        "năng, kiến trúc DuckDB kết hợp Parquet nhanh hơn trung bình 24,59 lần so với Pandas trên CSV ở tải 1x, tiết kiệm "
        "82,4% dung lượng lưu trữ và khi mở rộng tải 10 lần lên 4,35 triệu dòng vẫn đạt hệ số tăng tốc 119,06 lần cùng "
        "mức RAM vật lý OS RSS thấp hơn 60 lần với kết quả đầu ra khớp tuyệt đối."
    )
    builder.add_p(
        "Đối với Câu hỏi nghiên cứu thứ hai về động thái rủi ro thanh khoản bốn tầng, các phân tích thực nghiệm và kiểm "
        "định phi tham số đã cung cấp bức tranh định lượng rõ nét về cơ chế lan truyền căng thẳng trên TTCK Việt Nam. "
        "Ở Tầng 1, trạng thái áp lực vĩ mô trễ một phiên làm tăng gấp 2,74 lần xác suất xuất hiện phiên giảm sâu ≤ -2% "
        "trên VN-Index vào ngày kế tiếp và đều đã bật cảnh giác trước giờ mở cửa của cả ba ngày cú sốc. Ở Tầng 3, chỉ số "
        "Absorption Ratio của 8 ngành ICB duy trì ở vùng đồng pha cao từ 0,738 đến 0,819 tại ba sự kiện kèm sự sụt giảm "
        "diện rộng của 7 đến 8 nhóm ngành, trong đó Bất động sản, Nguyên vật liệu và Tài chính chịu độ nhạy cao nhất. Ở "
        "Tầng 4 cấp 1 phút, dữ liệu xác nhận biên độ Basis VN30F1M − VN30 tách giãn tới 23,17 điểm, khối lượng phái sinh "
        "tăng 1,15 đến 1,45 lần, độ kém thanh khoản Amihud phân hóa mạnh giữa bốn nhóm cổ phiếu và giá trị giao dịch dồn "
        "gấp 15 lần vào phiên ATC theo cấu trúc chữ U nội phiên."
    )
    builder.add_p(
        "Đối với Câu hỏi nghiên cứu thứ ba về hiệu quả của hệ thống cảnh báo sớm dưới kỷ luật kiểm soát rò rỉ dữ liệu "
        "theo trình tự thời gian, kết quả kiểm định cắt bỏ từng phần trên 25.970 phút ngoài mẫu của hai cú sốc năm 2025 "
        "cho thấy việc kết hợp bối cảnh vĩ mô trễ một phiên với các chỉ báo vi cấu trúc 1 phút trong mô hình M2 mang lại "
        "giá trị gia tăng rõ ràng. Với 0 vi phạm quy tắc DQ-08, cách ly 5 phiên hậu chấn và khóa cứng toàn bộ tham số từ "
        "Sự kiện 1, M2 đạt ROC-AUC ngoài mẫu cao nhất ở mức 0,6737 so với 0,6280 của M1 và 0,5979 của mô hình cơ sở VaR "
        "lịch sử, đồng thời cắt giảm gần một nửa tỷ lệ báo động giả ở mức vàng trở lên so với M1 từ 9,54% xuống 4,86%. "
        "Trên cú sốc giải chấp ký quỹ nội tại ngày 20/10/2025, M2 kích hoạt mức đỏ kèm giải trình rõ ràng sớm hơn 197 "
        "phút giao dịch trước khi VN30 phá ngưỡng -2,0%. Bên cạnh đó, phép kiểm định độ nhạy xác nhận việc tổng hợp sang "
        "khung 5 phút giúp lọc nhiễu vi cấu trúc hiệu quả, nâng PR-AUC ngoài mẫu của M2 từ 0,1608 lên 0,1895 và giảm tỷ "
        "số nhiễu trên tín hiệu từ 0,404 xuống 0,319."
    )
    builder.add_p(
        "Về mặt ý nghĩa học thuật và giá trị ứng dụng thực tiễn, khóa luận góp phần chứng minh rằng một hạ tầng dữ liệu "
        "mở chi phí bằng 0 nhưng được thiết kế chặt chẽ về kiểm soát chất lượng, đối soát đa nguồn và chống rò rỉ dữ liệu "
        "hoàn toàn có khả năng phục vụ bài toán giám sát rủi ro thanh khoản đa phân khúc. Bộ bốn trang Dashboard nền sáng "
        "kết nối trực tiếp 8 bảng Parquet qua mô hình DAX chuẩn hóa cùng quy trình sử dụng theo ba khung giờ phiên HOSE "
        "cung cấp một công cụ tham chiếu minh bạch cho bộ phận quản trị rủi ro công ty chứng khoán, nhóm nghiên cứu định "
        "lượng và nhà đầu tư theo định hướng phòng thủ."
    )
    builder.add_p(
        "Mặc dù đã hoàn thành các mục tiêu đề ra, nghiên cứu vẫn tồn tại những giới hạn khách quan cần được diễn giải "
        "thận trọng. Việc sử dụng dữ liệu nến khớp lệnh công khai mà không có sổ lệnh chờ cấp hai khiến mô hình chưa thể "
        "nhận diện liên tục trạng thái căng thẳng một khi cổ phiếu đã bị khóa sàn cứng ±7% như tại buổi chiều ngày "
        "03/04/2025, đồng thời không thể cảnh báo trước trong phiên đối với các cú sốc chính sách công bố qua đêm gây "
        "nhảy khoảng trống ngay phút mở cửa. Bên cạnh đó, tập hiệu chuẩn đơn sự kiện dưới kỷ luật phân chia nối tiếp hạn "
        "chế khả năng tối ưu hóa ngưỡng trên nhiều dạng cú sốc, chỉ số Absorption Ratio 60 phiên biến đổi chậm nên chưa "
        "tham gia trực tiếp vào trọng số cấp phút, và phiên bản hiện tại vận hành theo chế độ xử lý lô đóng băng chứ "
        "chưa kết nối luồng trực tuyến thời gian thực."
    )
    builder.add_p(
        "Từ nền tảng mã nguồn mở và gói minh chứng tái lập ngoại tuyến đã xây dựng, hệ thống có triển vọng rõ rệt để tiếp "
        "tục phát triển theo hướng mở rộng danh mục lên toàn rổ VN100 hoặc toàn sàn HOSE, tích hợp dữ liệu sổ lệnh cấp "
        "hai cùng giao dịch khối ngoại, nâng cấp sang kiến trúc luồng thời gian thực qua WebSocket và thử nghiệm các mô "
        "hình học máy chuyển chế độ xác suất khi tích lũy thêm dữ liệu nhiều giai đoạn cú sốc hơn. Đây sẽ là bước chuyển "
        "tiếp thiết thực nhằm đưa kết quả nghiên cứu tiến gần hơn tới ứng dụng vận hành quản trị rủi ro chuyên nghiệp trên "
        "thị trường tài chính Việt Nam."
    )

    # =========================================================================
    # TÀI LIỆU THAM KHẢO (DANH SÁCH ĐÁNH SỐ THỐNG NHẤT [1]-[26])
    # =========================================================================
    builder.add_h1("TÀI LIỆU THAM KHẢO", page_break=True)

    refs_all = [
        "Quốc hội nước Cộng hòa Xã hội Chủ nghĩa Việt Nam. (2019). Luật Chứng khoán số 54/2019/QH14. Hà Nội: Nhà xuất bản Chính trị Quốc gia Sự thật.",
        "Sở Giao dịch Chứng khoán Thành phố Hồ Chí Minh (HOSE). (2024). Quy chế niêm yết và giao dịch chứng khoán niêm yết; Quy tắc xây dựng Bộ chỉ số VN-Index và các chỉ số ngành ICB. Truy cập từ https://www.hsx.vn",
        "Ủy ban Chứng khoán Nhà nước (UBCKNN). (2025). Báo cáo thường niên và tổng quan thị trường chứng khoán Việt Nam giai đoạn 2023–2025. Hà Nội: Bộ Tài chính.",
        "Amihud, Y. (2002). Illiquidity and stock returns: Cross-section and time-series effects. Journal of Financial Markets, 5(1), 31–56. https://doi.org/10.1016/S1386-4181(01)00024-6",
        "Armbrust, M., Ghodsi, A., Xin, R., & Zaharia, M. (2021). Lakehouse: A new generation of open platforms that unify data warehousing and advanced analytics. Proceedings of CIDR 2021.",
        "Brunnermeier, M. K., & Pedersen, L. H. (2009). Market liquidity and funding liquidity. The Review of Financial Studies, 22(6), 2201–2238. https://doi.org/10.1093/rfs/hhn098",
        "Chen, N. F., Roll, R., & Ross, S. A. (1986). Economic forces and the stock market. Journal of Business, 59(3), 383–403.",
        "Cont, R. (2001). Empirical properties of asset returns: Stylized facts and statistical issues. Quantitative Finance, 1(2), 223–236. https://doi.org/10.1080/713665670",
        "DAMA International. (2017). DAMA-DMBOK: Data Management Body of Knowledge (2nd ed.). Basking Ridge, NJ: Technics Publications.",
        "Easley, D., López de Prado, M. M., & O’Hara, M. (2012). Flow toxicity and liquidity in a high-frequency world. The Review of Financial Studies, 25(5), 1457–1493. https://doi.org/10.1093/rfs/hhs053",
        "Engle, R. F. (1982). Autoregressive conditional heteroscedasticity with estimates of the variance of United Kingdom inflation. Econometrica, 50(4), 987–1007.",
        "Forbes, K. J., & Rigobon, R. (2002). No contagion, only interdependence: Measuring stock market comovements. The Journal of Finance, 57(5), 2223–2261.",
        "Garman, M. B., & Klass, M. J. (1980). On the estimation of security price volatilities from historical data. Journal of Business, 53(1), 67–78.",
        "Hasbrouck, J. (1995). One security, many markets: Determining the contributions to price discovery. The Journal of Finance, 50(4), 1175–1199.",
        "Kaminsky, G., Lizondo, S., & Reinhart, C. M. (1998). Leading indicators of currency crises. IMF Staff Papers, 45(1), 1–48.",
        "Karpoff, J. M. (1987). The relation between price changes and trading volume: A survey. Journal of Financial and Quantitative Analysis, 22(1), 109–126.",
        "Kim, K. A., & Rhee, S. G. (1997). Price limit performance: Evidence from the Tokyo Stock Exchange. The Journal of Finance, 52(2), 885–901.",
        "Kimball, R., & Ross, M. (2013). The Data Warehouse Toolkit: The Definitive Guide to Dimensional Modeling (3rd ed.). Indianapolis, IN: John Wiley & Sons.",
        "Kritzman, M., Li, Y., Page, S., & Rigobon, R. (2011). Principal components as a measure of systemic risk. The Journal of Portfolio Management, 37(4), 112–126. https://doi.org/10.3905/jpm.2011.37.4.112",
        "Kupiec, P. H. (1995). Techniques for verifying the accuracy of risk measurement models. The Journal of Derivatives, 3(2), 73–84.",
        "Longin, F., & Solnik, B. (2001). Extreme correlation of international equity markets. The Journal of Finance, 56(2), 649–676.",
        "López de Prado, M. (2018). Advances in Financial Machine Learning. Hoboken, NJ: John Wiley & Sons.",
        "Raasveldt, M., & Mühleisen, H. (2019). DuckDB: An embeddable analytical database. Proceedings of SIGMOD ’19, 1981–1984. https://doi.org/10.1145/3299869.3320212",
        "Rey, H. (2015). Dilemma not trilemma: The global financial cycle and monetary policy independence (NBER Working Paper No. 21162). National Bureau of Economic Research.",
        "Wood, R. A., McInish, T. H., & Ord, J. K. (1985). An investigation of transactions data for NYSE stocks. The Journal of Finance, 40(3), 723–739.",
        "Zhang, L., Mykland, P. A., & Aït-Sahalia, Y. (2005). A tale of two time scales: Determining integrated volatility with noisy high-frequency data. Journal of the American Statistical Association, 100(472), 1394–1411.",
    ]
    for idx, r in enumerate(refs_all, 1):
        builder.add_ref(f"[{idx}] {r}")

    # =========================================================================
    # PHỤ LỤC A, B, C
    # =========================================================================
    builder.add_h1("PHỤ LỤC", page_break=True)

    builder.add_h2("Phụ lục A. Ma trận 18 ca kiểm thử tự động và kiểm soát chống rò rỉ dữ liệu")
    builder.add_p(
        "Bảng A.1 tóm tắt 18 ca kiểm thử tự động bằng Pytest bao phủ chất lượng dữ liệu, toàn vẹn lược đồ hình sao, "
        "kiểm thử hồi quy chống rò rỉ dữ liệu và đối khớp kết quả đo hiệu năng kỹ thuật dữ liệu."
    )
    tc_rows = [
        ["TC-01", "Cấu hình YAML", "Tải & kiểm tra pipeline_config.yaml (4 tầng, 8 ngành, 11 mã 1m, 3 sự kiện)", "PASS"],
        ["TC-02..06", "DQ-01..DQ-05", "Kiểm tra rỗng, giá/khối lượng âm, lệch OHLC, trùng khóa, ngoài phiên", "PASS"],
        ["TC-07", "DQ-06 Đơn vị giá", "Chuẩn hóa đơn vị DNSE/VNDirect (×1.000) khớp với VCI (đồng VND)", "PASS"],
        ["TC-08", "DQ-07 Đối soát", "Đối soát 9 cặp nguồn VCI–DNSE (1m) & DNSE–VNDirect (1D) vào DuckDB", "PASS"],
        ["TC-09..10", "Lũy đẳng & Khôi phục", "Chạy lại gia tăng bỏ qua 60/60 tệp (delta = 0); khôi phục theo ngày", "PASS"],
        ["TC-11", "DQ-08 Chống rò rỉ", "Cưỡng chế macro_lag_date < trade_date & sector_lag_date < trade_date (0 lỗi)", "PASS"],
        ["TC-12", "Bảo toàn dòng", "Tổng thô = Tổng sạch + Tổng cách ly (535.969 = 535.928 + 41; lệch 0)", "PASS"],
        ["TC-13", "Lược đồ hình sao", "Nối mart_microstructure_1m & mart_ews_1m với các bảng Chiều không nhân dòng", "PASS"],
        ["TC-14", "Cách ly 5 phiên", "Xác minh đúng 5 phiên hậu chấn liền sau ngày sốc mỗi sự kiện được tách riêng", "PASS"],
        ["TC-15", "Hồi quy chống rò rỉ", "Làm nhiễu toàn bộ E2 & E3 không làm thay đổi bộ trọng số hiệu chuẩn E1", "PASS"],
        ["TC-16", "Giải thích EWS", "Miền điểm [0, 1]; mọi cảnh báo YELLOW/RED đều có chuỗi giải trình", "PASS"],
        ["TC-17", "Tiêm lỗi có nhãn", "Tiêm đồng thời 6 dòng lỗi có nhãn đủ 5 nhóm DQ-01..DQ-05 → tách đúng 6/6", "PASS"],
        ["TC-18", "Hiệu năng & Tăng tải", "Khớp kết quả DuckDB vs Pandas trên S1–S4 và 4 mức tăng tải 1x → 10x", "PASS"],
    ]
    builder.add_table(
        "Bảng A.1. Ma trận 18 ca kiểm thử tự động của hệ thống",
        ["Mã ca", "Nhóm kiểm thử", "Kịch bản kiểm tra & Điều kiện nghiệm thu", "Kết quả"],
        tc_rows,
        source="Nguồn: Tổng hợp từ 03. Kiểm thử và Đối soát/01. Test Cases/Test_Cases_Matrix.md.",
        col_widths=[2.1, 3.1, 8.6, 1.7],
    )

    builder.add_h2("Phụ lục B. Thống kê bổ sung Tầng 2, Top 10 phiên sập và Kiểm định phi tham số")
    builder.add_p(
        "Bảng B.1 tổng hợp các đặc trưng phân phối lợi suất [8] của 7 chuỗi Tầng 2 giai đoạn 2023–2025; Bảng B.2 liệt kê "
        "10 phiên giảm sâu nhất của VN-Index; và Bảng B.3 trình bày kết quả kiểm định phi tham số Mann–Whitney U và "
        "Kruskal–Wallis trên tập ngoài mẫu gồm Sự kiện 2 và Sự kiện 3."
    )
    sf_df = pd.read_csv(csv_dir / "eda_layer2_stylized_facts.csv")
    sf_rows = [
        [
            str(r["symbol"]), fmt_vi(int(r["n_sessions"]), 0), f"{fmt_vi(r['ann_vol_pct'], 2)}%",
            fmt_vi(r["skewness"], 3), fmt_vi(r["excess_kurtosis"], 2),
            f"{fmt_vi(r['var95_pct'], 2)}%", f"{fmt_vi(r['max_dd_pct'], 2)}%", fmt_vi(int(r["days_lt_neg2pct"]), 0),
        ]
        for _, r in sf_df.iterrows()
    ]
    builder.add_table(
        "Bảng B.1. Đặc trưng phân phối lợi suất và rủi ro đuôi của 7 chuỗi Tầng 2 (2023–2025)",
        ["Mã chuỗi", "Số phiên", "Vol năm", "Độ lệch", "Độ nhọn dư", "VaR 95%", "Max DD", "Ngày ≤ -2%"],
        sf_rows,
        source="Nguồn: Kết quả EDA Tầng 2 (eda_layer2_stylized_facts.csv).",
        col_widths=[2.4, 1.7, 1.8, 1.9, 1.9, 1.9, 2.0, 1.9],
    )

    top10_df = pd.read_csv(csv_dir / "eda_layer2_top10_crashes.csv")
    t10_rows = [
        [
            str(r["trade_date"]), f"{fmt_vi(r['vni_ret_pct'], 2)}%", f"{fmt_vi(r['vn30_ret_pct'], 2)}%",
            fmt_vi(r["basis_pts"], 2), fmt_vi(r["basis_bps"], 1), fmt_vi(r["etf_gap_bps"], 1),
            f"{fmt_vi(r['vni_vol_ratio'], 2)}x", f"{fmt_vi(r['f1m_vol_ratio'], 2)}x",
        ]
        for _, r in top10_df.iterrows()
    ]
    builder.add_table(
        "Bảng B.2. Top 10 phiên sụt giảm sâu nhất của VN-Index giai đoạn 2023–2025",
        ["Ngày giao dịch", "VN-Index", "VN30", "Basis (điểm)", "Basis (bps)", "Lệch ETF (bps)", "Vol VNI", "Vol F1M"],
        t10_rows,
        source="Nguồn: Kết quả EDA Tầng 2 (eda_layer2_top10_crashes.csv).",
        col_widths=[2.4, 1.9, 1.8, 1.9, 1.9, 2.0, 1.8, 1.8],
    )

    np_df = pd.read_csv(csv_dir / "nonparametric_tests.csv")
    np_rows = [
        [
            str(r["test_name"]), str(r["hypothesis"]).replace("GREEN/YELLOW/RED", "GREEN / YELLOW / RED"),
            fmt_vi(r["median_group1"], 4), fmt_vi(r["median_group2"], 4),
            f"{float(r['p_value']):.2e}", "Có ý nghĩa (p<1%)" if bool(r["significant_1pct"]) else "Không",
        ]
        for _, r in np_df.iterrows()
    ]
    builder.add_table(
        "Bảng B.3. Kết quả kiểm định phi tham số trên tập ngoài mẫu (E2+E3)",
        ["Kiểm định", "Giả thuyết kiểm chứng ngoài mẫu E2+E3", "Trung vị N1", "Trung vị N2", "p-value", "Kết luận"],
        np_rows,
        source="Nguồn: Kết quả kiểm định phi tham số (nonparametric_tests.csv).",
        col_widths=[2.5, 5.6, 1.8, 1.8, 1.8, 2.0],
    )

    builder.add_h2("Phụ lục C. Hướng dẫn tái lập pipeline và trích lục minh chứng SHA-256")
    builder.add_p(
        "Chuỗi lệnh dưới đây tái lập ngoại tuyến toàn bộ đường ống từ data/raw/ đến 8 bảng lược đồ hình sao Parquet, "
        "báo cáo kiểm định cắt bỏ từng phần, đo hiệu năng 1x đến 10x và 18 ca kiểm thử Pytest trong thư mục 02. Pipeline "
        "ETL/; Bảng C.1 trích lục 10 trên 61 tệp nguồn đại diện đủ bốn tầng kèm mã băm SHA-256:"
    )
    builder.add_code_block(
        "python main.py ingest --layer all --mode full        # Nap 535.928 dong sach\n"
        "python main.py ingest --layer all --mode incremental # Luy dang (delta=0)\n"
        "python main.py reconcile                             # Doi soat 9 cap nguon\n"
        "python main.py mart                                  # Sinh 4 Dim + 3 Fact\n"
        "python main.py analyze                               # Sinh mart_ews_1m\n"
        "python main.py bench --repeats 3                     # Do hieu nang 1x->10x\n"
        "pytest -v \"../03. Kiểm thử và Đối soát/03. Pytest suites\" # 18/18 PASS"
    )

    proof_df = pd.read_csv(csv_dir / "etl_manifest_source_proof.csv")
    dedup_proof = proof_df[proof_df["rows_staged"] > 0].drop_duplicates(subset=["layer", "source", "symbol"])
    sample_parts = [
        dedup_proof[dedup_proof["layer"] == lyr].head(cnt)
        for lyr, cnt in [("macro", 2), ("market", 3), ("sector", 2), ("microstructure_1m", 3)]
    ]
    sample_proof = pd.concat(sample_parts, ignore_index=True)
    pr_rows = [
        [
            str(r["layer"]), str(r["source"]).upper(), str(r["symbol"]),
            fmt_vi(int(r["rows_raw"]), 0), fmt_vi(int(r["rows_staged"]), 0),
            str(r["file_hash"])[:16] + "...",
        ]
        for _, r in sample_proof.iterrows()
    ]
    builder.add_table(
        "Bảng C.1. Trích lục minh chứng nguồn dữ liệu thực tế và mã băm SHA-256 (10/61 tệp)",
        ["Tầng dữ liệu", "Nguồn", "Mã tài sản", "Dòng thô", "Dòng sạch", "Mã băm SHA-256 (rút gọn)"],
        pr_rows,
        source="Nguồn: Trích xuất trực tiếp từ etl_manifest_source_proof.csv (đủ 61 tệp trong hồ sơ nộp).",
        col_widths=[3.2, 1.8, 2.3, 2.0, 2.0, 4.2],
    )
