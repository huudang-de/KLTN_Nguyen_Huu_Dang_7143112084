# BÁO CÁO BÀN GIAO DATA MART & DEMO MVP (TUẦN 3)

- **Thời gian xây dựng toàn bộ 7 bảng Star Schema Parquet (ZSTD):** `7.68 giây`
- **Tổng số bản ghi đầu ra:** `449,126` dòng

## Danh mục 4 bảng Chiều (Dim) & 3 bảng Sự kiện (Data Mart) đã tạo

| Tên bảng Parquet (`data/mart/`) | Vai trò Star Schema | Số dòng | Kích thước (KB) |
| :--- | :--- | ---: | ---: |
| `dim_date.parquet` | Dimension | `1,096` | `7.8` |
| `dim_sector_icb.parquet` | Dimension | `8` | `3.3` |
| `dim_symbol.parquet` | Dimension | `18` | `6.5` |
| `dim_event_phase.parquet` | Dimension | `3` | `5.0` |
| `mart_macro_market_1d.parquet` | Fact / Data Mart | `7,270` | `407.3` |
| `mart_sector_1d.parquet` | Fact / Data Mart | `5,976` | `196.7` |
| `mart_microstructure_1m.parquet` | Fact / Data Mart | `434,755` | `23,788.3` |