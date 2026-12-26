# TỪ ĐIỂN CÔNG THỨC DAX & POWER QUERY M — POWER BI DASHBOARD
## Đề tài: Hệ thống Dữ liệu Đa phân khúc & Cảnh báo sớm Rủi ro Thanh khoản TTCK Việt Nam

- **Tệp Dashboard mục tiêu:** `04. Phân tích và Dashboard/01. PowerBI/Dashboard_VNStock_EWS.pbix`
- **Mô hình dữ liệu:** Star Schema **4 Dim + 4 Fact Parquet (ZSTD)** (`491.509` dòng, `28,1 MB`) + **4 bảng báo cáo CSV đã khóa (Freeze)** phục vụ Trang 3 (Ablation Study) và Trang 4 (Benchmark DE & Đối soát).
- **Quy tắc chống nhân dòng (C8 Khoa KTS):** Toàn bộ quan hệ đều theo chuẩn `1:*` (*One-to-Many*), chiều lọc đơn (*Single*), không nối trực tiếp giữa các bảng Fact với nhau.

---

## 1. Bảng Quan hệ Star Schema (Model View trong Power BI Desktop)

| Bảng Chiều (One `1`) | Cột khóa | Bảng Sự kiện (Many `*`) | Cột khóa ngoại | Chiều lọc | Ghi chú chống fan-out |
| :--- | :--- | :--- | :--- | :---: | :--- |
| `dim_date` | `trade_date` | `mart_macro_market_1d` | `trade_date` | Single (`→`) | Đánh dấu `dim_date` là Date Table |
| `dim_date` | `trade_date` | `mart_sector_1d` | `trade_date` | Single (`→`) | — |
| `dim_date` | `trade_date` | `mart_microstructure_1m` | `trade_date` | Single (`→`) | — |
| `dim_date` | `trade_date` | `mart_ews_1m` | `trade_date` | Single (`→`) | Không nối `macro_lag_date` (tránh vòng lặp) |
| `dim_symbol` | `symbol` | `mart_macro_market_1d` | `symbol` | Single (`→`) | 18 mã chuẩn hóa |
| `dim_symbol` | `symbol` | `mart_microstructure_1m` | `symbol` | Single (`→`) | 11 mã vi cấu trúc `1m` |
| `dim_sector_icb` | `sector_index` | `mart_sector_1d` | `sector_index` | Single (`→`) | 8 ngành ICB HOSE |
| `dim_sector_icb` | `sector_index` | `dim_symbol` | `sector_index` | Single (`→`) | Quan hệ phụ (Inactive nếu cần) |
| `dim_event_phase` | `event_id` | `mart_microstructure_1m` | `event_id` | Single (`→`) | 3 giai đoạn sự kiện (`E1`, `E2`, `E3`) |
| `dim_event_phase` | `event_id` | `mart_ews_1m` | `event_id` | Single (`→`) | Bộ lọc sự kiện xuyên suốt Trang 1–3 |

---

## 2. Tham số Power Query M & Kết nối Động 8 Bảng Parquet

Tạo 2 tham số (*Manage Parameters*) trong Power Query Editor để di chuyển dự án sang máy khác chỉ cần đổi 1 đường dẫn:
- `pMartFolder` (Text): `D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\02. Pipeline ETL\data\mart\`
- `pFreezeCsvFolder` (Text): `D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\05. Benchmark và Báo cáo\05. Tuần 5 - Kết quả chốt (Freeze)\01. Bang_So_Lieu_Chot\`

Mẫu truy vấn chuẩn đọc Parquet (áp dụng cho cả 8 bảng, xem đầy đủ tại [PowerQuery_Load_All_Tables.pq](../01.%20PowerBI/PowerQuery_Load_All_Tables.pq)):

```powerquery
let
    Source = Parquet.Document(File.Contents(pMartFolder & "mart_ews_1m.parquet")),
    ChangedTypes = Table.TransformColumnTypes(Source, {
        {"bucket_1m", type datetime},
        {"trade_date", type date},
        {"macro_lag_date", type date},
        {"sector_lag_date", type date},
        {"score_baseline", type number},
        {"score_m1_micro", type number},
        {"score_m2_4layer", type number},
        {"is_acute_stress_bar", type logical},
        {"is_stress_target", type logical},
        {"is_embargo_window", type logical}
    })
in
    ChangedTypes
```

---

## 3. Từ điển Công thức DAX theo 4 Trang Dashboard

> **Khuyến nghị tổ chức:** Tạo bảng rỗng `_Measures` (*Enter Data*) và phân nhóm theo *Display Folder* (`01_Radar_EWS`, `02_Microstructure`, `03_Ablation_Shocks`, `04_DE_Governance`).

### 3.1. Nhóm `01_Radar_EWS` — Trang 1: Radar Rủi ro Thanh khoản Tổng quan

```dax
// 1. Điểm cảnh báo M2 mới nhất trong ngữ cảnh đang lọc
EWS Score M2 (Latest) =
VAR LastTs = MAX(mart_ews_1m[bucket_1m])
RETURN
CALCULATE(
    MAX(mart_ews_1m[score_m2_4layer]),
    mart_ews_1m[bucket_1m] = LastTs
)

// 2. Điểm cảnh báo M2 trung bình & đỉnh trong ngày / giai đoạn đang chọn
EWS Score M2 (Peak) = MAX(mart_ews_1m[score_m2_4layer])
EWS Score M2 (Avg)  = AVERAGE(mart_ews_1m[score_m2_4layer])

// 3. Mức cảnh báo hiện tại (Xanh / Vàng / Đỏ) tại mốc phút cuối cùng đang lọc
Alert Level (Latest) =
VAR LastTs = MAX(mart_ews_1m[bucket_1m])
RETURN
CALCULATE(
    SELECTEDVALUE(mart_ews_1m[alert_level], "GREEN"),
    mart_ews_1m[bucket_1m] = LastTs
)

// 4. Mã màu HEX phục vụ Conditional Formatting cho Card / KPI Banner
Alert Color HEX =
SWITCH(
    [Alert Level (Latest)],
    "RED",    "#DC2626",
    "YELLOW", "#D97706",
    "GREEN",  "#16A34A",
    "#64748B"
)

// 5. Giải trình hộp trắng (trigger_reason) tại mốc phút có điểm rủi ro cao nhất trong kỳ lọc
Top Trigger Reason =
VAR PeakScore = [EWS Score M2 (Peak)]
VAR PeakTs =
    CALCULATE(
        MAX(mart_ews_1m[bucket_1m]),
        FILTER(mart_ews_1m, mart_ews_1m[score_m2_4layer] = PeakScore)
    )
RETURN
CALCULATE(
    MAX(mart_ews_1m[trigger_reason]),
    mart_ews_1m[bucket_1m] = PeakTs
)

// 6. Tỷ lệ thời gian ở trạng thái RED & YELLOW+ (loại trừ cửa sổ embargo 5 phiên hậu chấn)
Pct Minutes RED (Non-Embargo) =
DIVIDE(
    CALCULATE(
        COUNTROWS(mart_ews_1m),
        mart_ews_1m[alert_level] = "RED",
        mart_ews_1m[is_embargo_window] = FALSE()
    ),
    CALCULATE(
        COUNTROWS(mart_ews_1m),
        mart_ews_1m[is_embargo_window] = FALSE()
    ),
    0
)

Pct Minutes YELLOW+ (Non-Embargo) =
DIVIDE(
    CALCULATE(
        COUNTROWS(mart_ews_1m),
        mart_ews_1m[alert_level] IN {"YELLOW", "RED"},
        mart_ews_1m[is_embargo_window] = FALSE()
    ),
    CALCULATE(
        COUNTROWS(mart_ews_1m),
        mart_ews_1m[is_embargo_window] = FALSE()
    ),
    0
)

// 7. Bối cảnh Vĩ mô T-1 (VIX & số cờ áp lực vĩ mô) và Absorption Ratio 8 ngành T-1
VIX Close (T-1 Avg) = AVERAGE(mart_ews_1m[vix_close])
Macro Stress Flags (T-1 Max) = MAX(mart_ews_1m[macro_stress_cnt])
Sector Absorption Ratio (T-1) = AVERAGE(mart_ews_1m[absorption_ratio_60d])
Sector AR Delta Z-Score (T-1) = AVERAGE(mart_ews_1m[ar_delta_zscore])

// 8. Kiểm tra trực tiếp nguyên tắc chống rò rỉ DQ-08 trên Dashboard (kỳ vọng = 0)
DQ-08 Leakage Violations =
COUNTROWS(
    FILTER(
        mart_ews_1m,
        mart_ews_1m[macro_lag_date] >= mart_ews_1m[trade_date]
            || mart_ews_1m[sector_lag_date] >= mart_ews_1m[trade_date]
    )
)
```

---

### 3.2. Nhóm `02_Microstructure` — Trang 2: Liên thị trường Cơ sở – Phái sinh – ETF

```dax
// 1. Biên độ tách giãn Basis (điểm & bps)
Basis Avg (pts) = AVERAGE(mart_microstructure_1m[basis_pts])
Basis Min (pts) = MIN(mart_microstructure_1m[basis_pts])
Basis Max (pts) = MAX(mart_microstructure_1m[basis_pts])
Basis Intraday Range (pts) = [Basis Max (pts)] - [Basis Min (pts)]
Abs Basis Avg (bps) = AVERAGE(mart_microstructure_1m[abs_basis_bps])

// 2. Độ lệch ETF E1VFVN30 so với VN30 (bps)
ETF Abs Spread (bps) = AVERAGEX(mart_microstructure_1m, ABS(mart_microstructure_1m[etf_spread_bps]))

// 3. Áp lực dòng lệnh độc hại & bán chủ động (BVC / VPIN — Easley et al., 2012)
VPIN Avg = AVERAGE(mart_microstructure_1m[vpin_rolling])
BVC OFI Avg = AVERAGE(mart_microstructure_1m[bvc_ofi])
BVC Sell Pressure = -AVERAGE(mart_microstructure_1m[bvc_ofi])

// 4. Biến động nội phiên Garman–Klass (bps) & độ kém thanh khoản Amihud (2002)
GK Volatility Avg (bps) = AVERAGE(mart_microstructure_1m[gk_volatility_bps])
Amihud Illiquidity Median = MEDIAN(mart_microstructure_1m[amihud_illiq])

// 5. Tổng giá trị giao dịch (Tỷ VND) & Tỷ trọng thanh khoản Phái sinh / Cơ sở 8 mã
Total Trading Value (Bn VND) = DIVIDE(SUM(mart_microstructure_1m[trading_value_vnd]), 1000000000, 0)
Deriv to Spot Liquidity Ratio = AVERAGE(mart_microstructure_1m[deriv_spot_vol_ratio])

// 6. Tỷ lệ nến khóa biên độ sàn HOSE ±7% (High == Low)
Pct Zero-Range Floor Lock Bars =
DIVIDE(
    CALCULATE(COUNTROWS(mart_microstructure_1m), mart_microstructure_1m[is_zero_range_bar] = TRUE()),
    COUNTROWS(mart_microstructure_1m),
    0
)
```

---

### 3.3. Nhóm `03_Ablation_Shocks` — Trang 3: Giải phẫu 3 Cú sốc & Đối chứng Ablation Study

> Kết nối thêm 3 bảng CSV đã khóa từ `pFreezeCsvFolder`: `ablation_study_summary.csv`, `shock_lead_time_analysis.csv`, `sensitivity_1m_vs_5m.csv`.

```dax
// 1. Chỉ số Ablation Study đọc trực tiếp từ bảng chốt
Ablation ROC-AUC = AVERAGE(ablation_study_summary[roc_auc])
Ablation PR-AUC  = AVERAGE(ablation_study_summary[pr_auc])
Ablation NSR (YELLOW+) = AVERAGE(ablation_study_summary[nsr_yellow_plus])
Ablation FAR (YELLOW+) = AVERAGE(ablation_study_summary[far_yellow_plus])
Ablation FAR (RED)     = AVERAGE(ablation_study_summary[far_red])
Ablation TPR (YELLOW+) = AVERAGE(ablation_study_summary[tpr_yellow_plus])

// 2. Chênh lệch cải thiện của M2 so với M1 (giá trị cộng thêm của Tầng Vĩ mô T-1)
Delta FAR M2 vs M1 (pp) =
VAR FarM2 = CALCULATE([Ablation FAR (YELLOW+)], ablation_study_summary[model] = "M2_Full_4Layer")
VAR FarM1 = CALCULATE([Ablation FAR (YELLOW+)], ablation_study_summary[model] = "M1_Micro_1m")
RETURN FarM2 - FarM1

Delta ROC-AUC M2 vs Baseline =
VAR AucM2   = CALCULATE([Ablation ROC-AUC], ablation_study_summary[model] = "M2_Full_4Layer")
VAR AucBase = CALCULATE([Ablation ROC-AUC], ablation_study_summary[model] = "Baseline_VaR_Vol")
RETURN AucM2 - AucBase

// 3. Thời gian cảnh báo sớm (Lead Time) & cảnh báo phiên T-1 trước sốc
Lead Time to -2% Breach (Min) = AVERAGE(shock_lead_time_analysis[lead_yellow_to_breach_min])
Lead Time to Trough (Min)     = AVERAGE(shock_lead_time_analysis[lead_yellow_to_trough_min])
Pre-Shock Day T-1 Warn (%)    = DIVIDE(AVERAGE(shock_lead_time_analysis[prev_day_warn_pct]), 100, 0)

// 4. Độ nhạy khung 1m vs 5m (Zhang et al., 2005)
Sensitivity PR-AUC (1m) = CALCULATE(AVERAGE(sensitivity_1m_vs_5m[pr_auc]), sensitivity_1m_vs_5m[timeframe] = "1m")
Sensitivity PR-AUC (5m) = CALCULATE(AVERAGE(sensitivity_1m_vs_5m[pr_auc]), sensitivity_1m_vs_5m[timeframe] = "5m")
Sensitivity NSR (1m)    = CALCULATE(AVERAGE(sensitivity_1m_vs_5m[nsr_yellow_plus]), sensitivity_1m_vs_5m[timeframe] = "1m")
Sensitivity NSR (5m)    = CALCULATE(AVERAGE(sensitivity_1m_vs_5m[nsr_yellow_plus]), sensitivity_1m_vs_5m[timeframe] = "5m")
```

---

### 3.4. Nhóm `04_DE_Governance` — Trang 4: Quản trị Dữ liệu DE & Benchmark Hiệu năng

> Kết nối thêm 4 bảng CSV chốt từ `pFreezeCsvFolder`: `reconciliation_summary.csv`, `benchmark_de_results.csv`, `benchmark_de_scaling.csv`, `benchmark_storage_footprint.csv`.

```dax
// 1. Đối soát chéo đa nguồn (VCI vs DNSE 1m & DNSE vs VNDirect 1D)
Reconcile Avg Close Match (%) = DIVIDE(AVERAGE(reconciliation_summary[exact_close_match_pct]), 100, 0)
Reconcile PASS Pairs = CALCULATE(COUNTROWS(reconciliation_summary), reconciliation_summary[status] = "PASS")
Reconcile Total Pairs = COUNTROWS(reconciliation_summary)

// 2. Benchmark S1–S4 (tải 1x, lặp 3 lần)
Bench Avg Speedup (x) = AVERAGE(benchmark_de_results[speedup_x])
Bench DuckDB Time (s) = AVERAGE(benchmark_de_results[duckdb_time_med_s])
Bench Pandas Time (s) = AVERAGE(benchmark_de_results[pandas_time_med_s])
Bench DuckDB RSS (MB) = AVERAGE(benchmark_de_results[duckdb_rss_delta_mb])
Bench Pandas RSS (MB) = AVERAGE(benchmark_de_results[pandas_rss_delta_mb])

// 3. Kiểm thử Tăng tải 1x -> 10x (435K -> 4.35M dòng)
Scaling 10x Speedup (x) =
CALCULATE(MAX(benchmark_de_scaling[speedup_x]), benchmark_de_scaling[scale_factor] = "10x")

Scaling 10x RAM Reduction (x) =
VAR DuckRam = CALCULATE(MAX(benchmark_de_scaling[duckdb_rss_delta_mb]), benchmark_de_scaling[scale_factor] = "10x")
VAR PdRam   = CALCULATE(MAX(benchmark_de_scaling[pandas_rss_delta_mb]), benchmark_de_scaling[scale_factor] = "10x")
RETURN DIVIDE(PdRam, DuckRam, 0)

// 4. Tiết kiệm dung lượng đĩa Parquet ZSTD vs CSV
Disk Saving Total (%) =
DIVIDE(
    CALCULATE(MAX(benchmark_storage_footprint[disk_saving_pct]), benchmark_storage_footprint[table_name] = "TOTAL_4_TABLES"),
    100,
    0
)
```

---

## 4. Quy ước Hiển thị & Kiểm tra Chất lượng trước khi Chụp ảnh Báo cáo
1. **Định dạng số nhất quán:** Tỷ lệ `%` lấy 1–2 chữ số thập phân (`0.0%` hoặc `0.00%`); hệ số tăng tốc dùng hậu tố `x` (`0.0"x"`); điểm chỉ số `Basis`/`GK` lấy 1–2 chữ số thập phân.
2. **Kiểm tra chéo (Reconcile Dashboard vs Báo cáo Freeze):** Mọi thẻ KPI trên 4 trang Power BI phải khớp tuyệt đối với bảng đối chiếu gốc [BANG_SO_LIEU_CHOT_KLTN_FREEZE.md](../../05.%20Benchmark%20và%20Báo%20cáo/05.%20Tuần%205%20-%20Kết%20quả%20chốt%20(Freeze)/BANG_SO_LIEU_CHOT_KLTN_FREEZE.md).
3. **Hiển thị minh bạch pháp lý (Footer 4 trang):** Ghi rõ *"Hệ thống giám sát rủi ro thanh khoản phục vụ nghiên cứu học thuật — KHÔNG phải khuyến nghị mua/bán hay tư vấn đầu tư"*.
