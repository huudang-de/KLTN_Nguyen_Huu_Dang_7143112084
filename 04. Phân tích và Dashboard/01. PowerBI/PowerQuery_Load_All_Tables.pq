// ============================================================================
// PowerQuery_Load_All_Tables.pq
// Bộ mã Power Query M chuẩn nạp trực tiếp 8 bảng Star Schema Parquet (ZSTD)
// + 6 bảng báo cáo chốt (Freeze CSV) vào Power BI Desktop.
// Hướng dẫn: Tạo 2 Parameter (pMartFolder, pFreezeCsvFolder) trong Power Query,
// sau đó dán từng khối query tương ứng vào Blank Query -> Advanced Editor.
// ============================================================================

// --- PARAMETER 1: pMartFolder ---
"D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\02. Pipeline ETL\data\mart\" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// --- PARAMETER 2: pFreezeCsvFolder ---
"D:\Đại học\KHÓA LUẬN TỐT NGHIỆP\Dự án Chứng khoán VN\05. Benchmark và Báo cáo\05. Tuần 5 - Kết quả chốt (Freeze)\01. Bang_So_Lieu_Chot\" meta [IsParameterQuery=true, Type="Text", IsParameterQueryRequired=true]

// ============================================================================
// 1. dim_date
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "dim_date.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"trade_date", type date}, {"year", Int64.Type}, {"month", Int64.Type},
        {"quarter", Int64.Type}, {"day_of_week", type text}, {"is_trading_day", type logical}
    })
in
    Typed

// ============================================================================
// 2. dim_symbol
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "dim_symbol.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"symbol", type text}, {"ticker_raw", type text}, {"exchange", type text},
        {"segment", type text}, {"asset_group", type text}, {"sector_index", type text},
        {"icb_code2", type text}, {"unit_type", type text}, {"description", type text}
    })
in
    Typed

// ============================================================================
// 3. dim_sector_icb
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "dim_sector_icb.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"sector_index", type text}, {"sector_name_vi", type text},
        {"sector_name_en", type text}, {"risk_style", type text}
    })
in
    Typed

// ============================================================================
// 4. dim_event_phase
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "dim_event_phase.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"event_id", type text}, {"event_name", type text}, {"shock_date", type date},
        {"start_date", type date}, {"end_date", type date}, {"embargo_end_date", type date},
        {"evaluation_role", type text}
    })
in
    Typed

// ============================================================================
// 5. mart_macro_market_1d
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "mart_macro_market_1d.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"trade_date", type date}, {"symbol", type text}, {"source", type text},
        {"segment", type text}, {"close_val", type number}, {"volume", type number},
        {"log_return_1d", type number}, {"rolling_vol_20d", type number},
        {"rolling_zscore_60d", type number}, {"vol_ratio_ma20", type number},
        {"is_macro_stress", type logical}
    })
in
    Typed

// ============================================================================
// 6. mart_sector_1d
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "mart_sector_1d.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"trade_date", type date}, {"sector_index", type text}, {"close_val", type number},
        {"volume", Int64.Type}, {"log_return_1d", type number}, {"rolling_vol_20d", type number},
        {"absorption_ratio_60d", type number}, {"ar_delta_zscore", type number},
        {"sectors_down_gt2pct", Int64.Type}, {"sector_mean_return_1d", type number}
    })
in
    Typed

// ============================================================================
// 7. mart_microstructure_1m
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "mart_microstructure_1m.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"bucket_1m", type datetime}, {"symbol", type text}, {"trade_date", type date},
        {"event_id", type text}, {"segment", type text}, {"asset_group", type text},
        {"session_slot", type text}, {"open_price", type number}, {"high_price", type number},
        {"low_price", type number}, {"close_price", type number}, {"volume", Int64.Type},
        {"trading_value_vnd", type number}, {"log_return_1m", type number},
        {"basis_pts", type number}, {"basis_bps", type number}, {"abs_basis_bps", type number},
        {"etf_spread_bps", type number}, {"bvc_buy_vol", type number}, {"bvc_sell_vol", type number},
        {"bvc_ofi", type number}, {"vpin_rolling", type number}, {"gk_volatility_bps", type number},
        {"amihud_illiq", type number}, {"deriv_spot_vol_ratio", type number},
        {"is_zero_range_bar", type logical}
    })
in
    Typed

// ============================================================================
// 8. mart_ews_1m
// ============================================================================
let
    Source = Parquet.Document(File.Contents(pMartFolder & "mart_ews_1m.parquet")),
    Typed = Table.TransformColumnTypes(Source, {
        {"bucket_1m", type datetime}, {"trade_date", type date}, {"event_id", type text},
        {"session_slot", type text}, {"macro_lag_date", type date}, {"sector_lag_date", type date},
        {"vn30_close", type number}, {"vn30_ret_from_prev_close_pct", type number},
        {"basis_pts", type number}, {"basis_bps", type number}, {"abs_basis_bps", type number},
        {"etf_spread_bps", type number}, {"vpin_mkt", type number}, {"bvc_ofi_mean", type number},
        {"gk_vol_mkt_bps", type number}, {"amihud_mkt", type number}, {"deriv_spot_vol_ratio", type number},
        {"vix_close", type number}, {"macro_stress_cnt", Int64.Type},
        {"absorption_ratio_60d", type number}, {"ar_delta_zscore", type number},
        {"score_baseline", type number}, {"score_m1_micro", type number}, {"score_m2_4layer", type number},
        {"alert_level_baseline", type text}, {"alert_level_m1", type text}, {"alert_level", type text},
        {"trigger_reason", type text}, {"is_acute_stress_bar", type logical},
        {"is_stress_target", type logical}, {"is_embargo_window", type logical}
    })
in
    Typed

// ============================================================================
// 9..14. Các bảng CSV chốt (Freeze) cho Trang 3 (Ablation) & Trang 4 (Benchmark DE)
// ============================================================================
// Thay tên file tương ứng:
//   - ablation_study_summary.csv
//   - shock_lead_time_analysis.csv
//   - sensitivity_1m_vs_5m.csv
//   - reconciliation_summary.csv
//   - benchmark_de_results.csv
//   - benchmark_de_scaling.csv
//   - benchmark_storage_footprint.csv
let
    Source = Csv.Document(File.Contents(pFreezeCsvFolder & "ablation_study_summary.csv"), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true])
in
    Promoted
