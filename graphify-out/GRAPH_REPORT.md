# Graph Report - Dự án Chứng khoán VN  (2026-12-26)

## Corpus Check
- 271 files · ~149,703 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 39 file(s) not represented in the graph (top: .csv 33, (none) 5, .pq 1)

## Summary
- 620 nodes · 1509 edges · 36 communities (24 shown, 12 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 105 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Lõi Pipeline ETL & FileRegistry
- Động cơ Chỉ báo 4 Tầng & EWS
- Phân tích Khám phá (EDA 4 Tầng)
- Kiến trúc Nghiên cứu & Kết quả Khóa luận
- Đóng gói Dashboard Tương tác
- Lớp Chuẩn hóa (BaseTransformer)
- Benchmark DuckDB vs Pandas (DE)
- Kiểm thử SQL & Pytest Tự động
- Tiện ích Định dạng Word (docx)
- Trình dựng Bản thảo Khóa luận
- Biểu diễn Công thức Toán OMML
- Kết nối API 4 Nguồn Dữ liệu
- Kịch bản Đọc & Tạo Chương KLTN
- Điểm vào CLI (main.py / VNStockPipeline)
- Kịch bản Dựng Video Thuyết minh
- Cấu hình Tầng 3 (8 Ngành ICB)
- Cấu hình Tầng 4 (Vi cấu trúc 1m)
- Cấu hình Tầng 1 (Vĩ mô 1D)
- Cụm phụ 18: market_layer
- Cụm phụ 19: Trình bày công thức toán học
- Cụm phụ 20: ews
- Cụm phụ 21: events
- Cụm phụ 22: paths
- Cụm phụ 23: Document
- Cụm phụ 24: pipeline_config.yaml
- Cụm phụ 25: re
- Cụm phụ 26: _add_cover_border()
- Cụm phụ 27: _add_external_hyperlink()

## God Nodes (most connected - your core abstractions)
1. `PipelineConfig` - 39 edges
2. `ParquetLakehouseLoader` - 35 edges
3. `FileRegistry` - 33 edges
4. `load_config()` - 29 edges
5. `run_de_benchmark()` - 23 edges
6. `run()` - 22 edges
7. `run_ews_pipeline()` - 21 edges
8. `ThesisBuilder` - 21 edges
9. `_set_font()` - 19 edges
10. `TransformContext` - 16 edges

## Surprising Connections (you probably didn't know these)
- `test_load_pipeline_config()` --calls--> `load_config()`  [EXTRACTED]
  03. Kiểm thử và Đối soát/03. Pytest suites/test_etl_core.py → 02. Pipeline ETL/src/config_loader.py
- `test_embargo_window_exact_5_trading_days()` --calls--> `load_config()`  [EXTRACTED]
  03. Kiểm thử và Đối soát/03. Pytest suites/test_ews_and_bench.py → 02. Pipeline ETL/src/config_loader.py
- `test_klr_calibration_zero_oos_leakage_regression()` --calls--> `load_config()`  [EXTRACTED]
  03. Kiểm thử và Đối soát/03. Pytest suites/test_ews_and_bench.py → 02. Pipeline ETL/src/config_loader.py
- `test_file_registry_idempotency_and_parquet_write()` --uses--> `FileRegistry`  [INFERRED]
  03. Kiểm thử và Đối soát/03. Pytest suites/test_etl_core.py → 02. Pipeline ETL/src/file_registry.py
- `test_file_registry_idempotency_and_parquet_write()` --uses--> `ParquetLakehouseLoader`  [INFERRED]
  03. Kiểm thử và Đối soát/03. Pytest suites/test_etl_core.py → 02. Pipeline ETL/src/loaders/parquet_lakehouse.py

## Import Cycles
- None detected.

## Communities (36 total, 12 thin omitted)

### Community 0 - "Lõi Pipeline ETL & FileRegistry"
Cohesion: 0.05
Nodes (32): run_eda_l4(), BenchmarkSummary, PipelineConfig, compute_sha256(), FileRegistry, ParquetLakehouseLoader, build_all_dims(), build_daily_marts() (+24 more)

### Community 1 - "Động cơ Chỉ báo 4 Tầng & EWS"
Cohesion: 0.05
Nodes (38): compute_absorption_ratio(), run_eda_l1_l3(), apply_locked_ews(), _apply_persistence(), build_market_panel(), _calibrate_cutoffs_on_e1(), calibrate_klr_on_e1(), _causal_rolling_pct_rank() (+30 more)

### Community 2 - "Phân tích Khám phá (EDA 4 Tầng)"
Cohesion: 0.08
Nodes (16): run_eda(), _ljung_box_q(), run_eda_layer2(), EventConfig, EwsConfig, load_config(), MacroLayerConfig, MacroSymbolConfig (+8 more)

### Community 3 - "Kiến trúc Nghiên cứu & Kết quả Khóa luận"
Cohesion: 0.06
Nodes (44): Benchmark DuckDB+Parquet vs Pandas+CSV (24,59x / 119,06x), CQ1: Kỹ thuật dữ liệu & Hiệu năng DE, CQ2: Động thái rủi ro thanh khoản 4 tầng, CQ3: Hiệu quả Cảnh báo sớm chống rò rỉ dữ liệu, 4 chốt chống rò rỉ dữ liệu (DQ-08=0, Embargo 5p), 18/18 ca kiểm thử Pytest PASS, Bộ 8 quy tắc chất lượng DQ-01..DQ-08, 61 tệp thô đóng băng SHA-256 (0 lệch dòng) (+36 more)

### Community 4 - "Đóng gói Dashboard Tương tác"
Cohesion: 0.10
Nodes (20): build_interactive_4page_terminal(), _find_browser(), main(), render_page1_html(), render_page2_html(), render_page3_html(), render_page4_html(), _screenshot_html() (+12 more)

### Community 5 - "Lớp Chuẩn hóa (BaseTransformer)"
Cohesion: 0.13
Nodes (6): BaseTransformer, TransformContext, get_transformer(), MacroYahooTransformer, Ohlcv1DTransformer, Ohlcv1MTransformer

### Community 6 - "Benchmark DuckDB vs Pandas (DE)"
Cohesion: 0.11
Nodes (5): _measure_run(), _measure_run_rss_only(), _sample_rss(), run_de_benchmark(), _run_scalability_stress_test()

### Community 7 - "Kiểm thử SQL & Pytest Tự động"
Cohesion: 0.14
Nodes (9): main(), _p(), test_all_7_star_schema_parquets_exist(), test_microstructure_1m_math_bounds_and_no_cross_event_jump(), test_multisource_coalesce_recovered_vn30_2025_04_03(), test_sector_absorption_ratio_bounds(), test_star_schema_join_no_fanout(), run_freeze() (+1 more)

### Community 8 - "Tiện ích Định dạng Word (docx)"
Cohesion: 0.12
Nodes (4): m_delim(), m_nary(), m_r(), _xml_esc()

### Community 9 - "Trình dựng Bản thảo Khóa luận"
Cohesion: 0.19
Nodes (7): _add_page_number_footer(), _add_text_with_sup_cites(), _clear_header_footer(), _remove_page_border(), _set_font(), ThesisBuilder, _front_title()

### Community 10 - "Biểu diễn Công thức Toán OMML"
Cohesion: 0.34
Nodes (16): eq_2_1_zscore(), eq_2_2_ar(), eq_2_3_bvc_vpin(), eq_2_4_gk(), eq_2_5_amihud_basis(), eq_2_6_klr(), _esc(), m_delim() (+8 more)

### Community 11 - "Kết nối API 4 Nguồn Dữ liệu"
Cohesion: 0.24
Nodes (9): _date_to_epoch(), fetch_dnse_ohlcv(), fetch_vci_all_symbols(), fetch_vci_ohlcv(), fetch_vndirect_1d(), fetch_yahoo_1d(), _request_json(), DownloadSummary (+1 more)

### Community 12 - "Kịch bản Đọc & Tạo Chương KLTN"
Cohesion: 0.21
Nodes (7): main(), add_chapter1(), add_opening(), add_chapter3(), add_chapter4(), add_conclusion_refs_appendices(), fmt_vi()

### Community 14 - "Kịch bản Dựng Video Thuyết minh"
Cohesion: 0.23
Nodes (5): bar(), font(), graphic(), txt(), wrap()

### Community 15 - "Cấu hình Tầng 3 (8 Ngành ICB)"
Cohesion: 0.18
Nodes (11): n_components, rolling_window_days, name, symbol, sector_layer, absorption_ratio, date_from, date_to (+3 more)

### Community 16 - "Cấu hình Tầng 4 (Vi cấu trúc 1m)"
Cohesion: 0.20
Nodes (10): microstructure_1m, cross_segment_symbols, primary_source, reconcile_source, reconcile_symbols, stock_groups, group1_anchor, group2_margin_sensitive (+2 more)

### Community 17 - "Cấu hình Tầng 1 (Vĩ mô 1D)"
Cohesion: 0.22
Nodes (9): macro_layer, date_from, date_to, interval, source, symbols, alias, description (+1 more)

### Community 18 - "Cụm phụ 18: market_layer"
Cohesion: 0.22
Nodes (9): market_layer, date_from, date_to, derivatives, etfs, indices, interval, primary_source (+1 more)

### Community 19 - "Cụm phụ 19: Trình bày công thức toán học"
Cohesion: 0.28
Nodes (3): _set_cell_margins(), _set_cell_shading(), _set_table_borders()

### Community 20 - "Cụm phụ 20: ews"
Cohesion: 0.25
Nodes (8): ews, embargo_trading_days, levels, macro_sector_lag_days, rolling_past_bars_1m, green, red, yellow

### Community 21 - "Cụm phụ 21: events"
Cohesion: 0.29
Nodes (7): events, end_date, id, name, role, shock_date, start_date

### Community 22 - "Cụm phụ 22: paths"
Cohesion: 0.29
Nodes (7): paths, manifest_db, mart_dir, quarantine_dir, raw_dir, report_dir, staging_dir

### Community 23 - "Cụm phụ 23: Document"
Cohesion: 0.29
Nodes (3): _attach_section_break_cleanly(), _configure_a4_margins(), _enable_update_fields_on_open()

### Community 24 - "Cụm phụ 24: pipeline_config.yaml"
Cohesion: 0.40
Nodes (4): project, currency_unit, name, timezone

## Knowledge Gaps
- **19 isolated node(s):** `Yahoo Finance Chart API`, `VNDirect DChart API (Dự phòng)`, `dim_date (1.096 dòng)`, `dim_event_phase (3 sự kiện)`, `dim_sector_icb (8 ngành)` (+14 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 236 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **12 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PipelineConfig` connect `Lõi Pipeline ETL & FileRegistry` to `Động cơ Chỉ báo 4 Tầng & EWS`, `Phân tích Khám phá (EDA 4 Tầng)`, `Benchmark DuckDB vs Pandas (DE)`, `Kết nối API 4 Nguồn Dữ liệu`, `Điểm vào CLI (main.py / VNStockPipeline)`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **Are the 23 inferred relationships involving `PipelineConfig` (e.g. with `build_market_panel()` and `evaluate_ablation()`) actually correct?**
  _`PipelineConfig` has 23 INFERRED edges - model-reasoned connections that need verification._
- **What connects `Yahoo Finance Chart API`, `VNDirect DChart API (Dự phòng)`, `dim_date (1.096 dòng)` to the rest of the system?**
  _19 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `Lõi Pipeline ETL & FileRegistry` be split into smaller, more focused modules?**
  _Cohesion score 0.052606177606177605 - nodes in this community are weakly interconnected._
- **Why does `FileRegistry` connect `Lõi Pipeline ETL & FileRegistry` to `Kết nối API 4 Nguồn Dữ liệu`, `Điểm vào CLI (main.py / VNStockPipeline)`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `ParquetLakehouseLoader` (e.g. with `build_all_dims()` and `build_daily_marts()`) actually correct?**
  _`ParquetLakehouseLoader` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `Động cơ Chỉ báo 4 Tầng & EWS` be split into smaller, more focused modules?**
  _Cohesion score 0.05401234567901234 - nodes in this community are weakly interconnected._