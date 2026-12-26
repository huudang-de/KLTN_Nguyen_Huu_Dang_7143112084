# Khóa luận Tốt nghiệp – Hệ thống Dữ liệu Đa phân khúc & Cảnh báo sớm Rủi ro Thanh khoản trên TTCK Việt Nam

- **Sinh viên thực hiện:** Nguyễn Hữu Đăng – MSV: `7143112084` – Lớp `PTDL14` – Khoa Kinh tế số (Học viện Chính sách và Phát triển)
- **Giảng viên hướng dẫn:** ThS. Nguyễn Sĩ Thiệu
- **Định hướng:** Data Engineering (DE) + Data Analytics (DA)
- **Phạm vi pháp lý:** 100% dữ liệu thực tế công khai, hợp pháp của TTCK Việt Nam (HOSE, HNX, `VN30F1M`, `E1VFVN30`) và vĩ mô quốc tế; phục vụ mục đích học thuật, giám sát an toàn thanh khoản và quản trị rủi ro phòng thủ (không tư vấn đầu tư/phát tín hiệu đặt lệnh).

## Tổng quan kiến trúc 4 tầng dữ liệu

1. **Tầng 1 – Vĩ mô (`1D`, Yahoo Finance):** `USD/VND` (`VND=X`), `DXY` (`DX-Y.NYB`), `CBOE VIX` (`^VIX`).
2. **Tầng 2 – Thị trường chung (`1D` & `1m`, DNSE / VCI / VNDirect):** `VNINDEX`, `VN30`, `HNX`, `HNX30`, `UPCOM`, Phái sinh `VN30F1M`, ETF `E1VFVN30`.
3. **Tầng 3 – 8 Chỉ số Ngành HOSE theo chuẩn ICB (`1D`, VCI):** `VNFIN`, `VNREAL`, `VNMAT`, `VNIND`, `VNCONS`, `VNIT`, `VNENE`, `VNHEAL` (tính *Absorption Ratio* – Kritzman et al., 2011).
4. **Tầng 4 – Vi cấu trúc cấp 1 phút (`1m`, VCI đối soát chéo DNSE):** `VN30F1M`, `VN30`, `E1VFVN30` và 8 cổ phiếu đại diện 4 nhóm (`VCB, FPT`; `SSI, HPG`; `VHM, NVL`; `GMD, VHC`) trên 3 giai đoạn cú sốc độc lập (`15/04/2024`, `03/04/2025`, `20/10/2025`).

- **Động cơ xử lý & lưu trữ:** `Python 3.11+` + `DuckDB` + `Parquet (ZSTD)` với bảng trạng thái `etl_manifest` (SHA-256, chống nạp trùng *idempotency*), tách bản ghi lỗi (`quarantine`) và đối soát chéo đa nguồn (`VCI` vs `DNSE`).
- **4 bảng Data Mart đầu ra cho Power BI:**
  - `mart_macro_market_1d.parquet`
  - `mart_sector_1d.parquet`
  - `mart_microstructure_1m.parquet`
  - `mart_ews_1m.parquet`

## Cấu trúc thư mục

```text
Dự án Chứng khoán VN/
├── 01. Tài liệu và Thiết kế/   # Đề cương, BRD, Data Dictionary, Kiến trúc 4 tầng
├── 02. Pipeline ETL/           # Mã nguồn ETL, config YAML, dữ liệu raw/staging/mart/quarantine (ignored)
├── 03. Kiểm thử và Đối soát/   # Ma trận Test Cases, SQL đối soát VCI–DNSE, bộ kiểm thử pytest
├── 04. Phân tích và Dashboard/ # Power BI (.pbix), ảnh chụp màn hình và Từ điển DAX/KPI
├── 05. Benchmark và Báo cáo/   # Kết quả benchmark DuckDB vs Pandas, Ablation Study & báo cáo đối soát
├── docs/plans/                 # Kế hoạch triển khai chi tiết theo từng mốc 7 tuần
└── scripts/                    # Script tái lập từ môi trường sạch (clean_rerun.ps1) và xuất báo cáo
```

## Cài đặt môi trường

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r "02. Pipeline ETL/requirements.txt"
```

## Lộ trình triển khai kỹ thuật (Dự kiến)

1. `download`: Tải và đóng băng dữ liệu thật 4 tầng kèm mã băm SHA-256 vào `02. Pipeline ETL/data/raw/`.
2. `run`: Chạy pipeline 3 tầng (`Raw -> Quarantine -> Staging Parquet -> 4 bảng Mart Parquet`).
3. `reconcile`: Đối soát chéo đa nguồn (`VCI` vs `DNSE` trên `VN30F1M/VN30 1m`; chuẩn hóa đơn vị đồng/nghìn đồng).
4. `bench`: Benchmark đối chứng `DuckDB + Parquet` vs `Pandas + CSV` (thời gian, RAM đỉnh, dung lượng đĩa).
5. `analyze`: Tính 4 tầng chỉ báo, chạy hệ thống cảnh báo sớm `KLR (1998)` chống rò rỉ dữ liệu (trễ `T-1`, *embargo*) và đối chứng *Ablation Study* (`Baseline` vs `M1` vs `M2`).
