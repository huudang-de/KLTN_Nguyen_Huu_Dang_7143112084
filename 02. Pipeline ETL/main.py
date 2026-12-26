"""
main.py - CLI entrypoint chuẩn cho Hệ thống Dữ liệu Đa phân khúc TTCK Việt Nam.
Thiết kế theo chuẩn subcommand tách biệt (học hỏi main.py dự án Gỗ Minh Long):
  download   Tải & đóng băng dữ liệu thô 4 tầng kèm SHA-256 (Task 1)
  ingest     Chuẩn hóa, kiểm tra 8 quy tắc DQ, tách quarantine & ghi Staging Parquet (Task 2)
  reconcile  Đối soát chéo đa nguồn VCI vs DNSE (1m) & DNSE vs VNDirect (1D) (Task 3)
  mart       Xây dựng 4 bảng Dim + 3 bảng Data Mart Parquet (ZSTD) (Task 4)
  analyze    Chạy EWS KLR (1998), tạo mart_ews_1m, Ablation Study & độ nhạy 1m vs 5m (Task 5)
  bench      Benchmark hiệu năng DE: DuckDB + Parquet (ZSTD) vs Pandas + CSV (Task 6)
  run        Chạy trọn luồng ingest -> reconcile -> mart -> analyze
  history    Xem lịch sử nạp / SHA-256 trong etl_manifest.duckdb
  rollback   Khôi phục dữ liệu Staging về batch hợp lệ <= YYYY-MM-DD
  detect     Kiểm tra nhanh các tệp thô hiện có trong data/raw/
"""
from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(
        description="VN Stock Multi-Segment Data Lakehouse & EWS Pipeline (DuckDB + Parquet)",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ví dụ vận hành:
  python main.py download --layer all
  python main.py ingest --layer all --mode incremental
  python main.py ingest --layer microstructure_1m --dry-run
  python main.py reconcile
  python main.py mart
  python main.py analyze
  python main.py bench --repeats 3
  python main.py run --mode incremental
  python main.py history --limit 25
  python main.py rollback --date 2026-12-21
        """,
    )
    parser.add_argument("--config", default="config/pipeline_config.yaml", help="Đường dẫn tới pipeline_config.yaml")

    sub = parser.add_subparsers(dest="command")
    layer_choices = ["all", "macro", "market", "sector", "microstructure_1m"]

    # --- download ---
    p_dl = sub.add_parser("download", help="Tải & đóng băng dữ liệu thô 4 tầng (Task 1)")
    p_dl.add_argument("--layer", default="all", choices=layer_choices)
    p_dl.add_argument("--force", action="store_true", help="Bỏ qua kiểm tra SHA-256, tải lại từ đầu")

    # --- ingest ---
    p_ing = sub.add_parser("ingest", help="Transform + Validate DQ + Staging Parquet (Task 2)")
    p_ing.add_argument("--layer", default="all", choices=layer_choices)
    p_ing.add_argument("--mode", default="incremental", choices=["incremental", "full"])
    p_ing.add_argument("--dry-run", action="store_true", help="Chỉ chạy validate preview, không ghi đĩa")

    # --- reconcile ---
    sub.add_parser("reconcile", help="Đối soát chéo đa nguồn VCI–DNSE và DNSE–VNDirect (Task 3)")

    # --- mart ---
    sub.add_parser("mart", help="Xây dựng 4 bảng Dim + 3 bảng Data Mart Parquet ZSTD (Task 4)")

    # --- analyze ---
    sub.add_parser("analyze", help="Chạy EWS KLR (1998), tạo mart_ews_1m & Ablation Study (Task 5)")

    # --- bench ---
    p_bench = sub.add_parser("bench", help="Benchmark DuckDB+Parquet vs Pandas+CSV (Task 6)")
    p_bench.add_argument("--repeats", type=int, default=3, help="Số lần lặp mỗi kịch bản S1–S4")

    # --- run ---
    p_run = sub.add_parser("run", help="Chạy trọn luồng ingest -> reconcile -> mart -> analyze")
    p_run.add_argument("--layer", default="all", choices=layer_choices)
    p_run.add_argument("--mode", default="incremental", choices=["incremental", "full"])

    # --- history ---
    p_hist = sub.add_parser("history", help="Xem lịch sử batch trong etl_manifest")
    p_hist.add_argument("--layer", default="all", choices=layer_choices)
    p_hist.add_argument("--limit", type=int, default=30)

    # --- rollback ---
    p_rb = sub.add_parser("rollback", help="Rollback về batch hợp lệ <= YYYY-MM-DD")
    p_rb.add_argument("--date", required=True, metavar="YYYY-MM-DD")
    p_rb.add_argument("--ids", default="", help="Danh sách file_id cách nhau bởi dấu phẩy (rỗng = tất cả)")

    # --- detect ---
    sub.add_parser("detect", help="Quét nhanh các tệp dữ liệu thô đang có trong data/raw/")

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(0)

    sys.path.insert(0, str(Path(__file__).parent))
    from src.pipeline import VNStockPipeline

    pipe = VNStockPipeline(config_path=args.config)

    if args.command == "download":
        res = pipe.run_download(layer=args.layer, force=args.force)
        print(f"\nDOWNLOAD SUMMARY | layer={res.layer} | ok={res.success_count} | err={res.error_count}")
        sys.exit(1 if res.error_count > 0 else 0)

    elif args.command == "ingest":
        res = pipe.run_ingest(layer=args.layer, mode=args.mode, dry_run=args.dry_run)
        print(
            f"\nINGEST SUMMARY | layer={res.layer} | files={len(res.items)} | "
            f"staged={res.total_staged:,} | quarantined={res.total_quarantined:,}"
        )
        sys.exit(1 if res.has_errors else 0)

    elif args.command == "reconcile":
        df = pipe.run_reconcile()
        if df.empty:
            print("Chưa có cặp dữ liệu Staging nào để đối soát. Hãy chạy download & ingest trước.")
        else:
            print("\nRECONCILIATION SUMMARY:")
            print(df[["symbol", "timeframe", "period", "matched_timestamps", "exact_close_match_pct", "exact_vol_match_pct", "status"]].to_string(index=False))

    elif args.command == "mart":
        res = pipe.run_mart()
        print(f"\nMART SUMMARY ({res.duration_sec:.2f}s | total={res.total_rows:,} dòng):")
        for tbl, cnt in res.table_counts.items():
            print(f"  ✓ {tbl:<26s}: {cnt:>10,} dòng")

    elif args.command == "analyze":
        res = pipe.run_analyze()
        print(f"\nANALYZE SUMMARY | mart_ews_1m={res.mart_rows:,} dòng | DQ-08 viols={res.dq08_violations} | k={res.persistence_bars}")
        oos = res.ablation_df[res.ablation_df["event_scope"] == "OOS_E2_E3"]
        print(oos[["model", "tpr_yellow_plus", "far_yellow_plus", "nsr_yellow_plus", "far_red", "pr_auc", "roc_auc"]].to_string(index=False))

    elif args.command == "bench":
        res = pipe.run_bench(repeats=args.repeats)
        print(f"\nBENCHMARK DE SUMMARY (repeats={res.repeats}):")
        print(res.results_df[["scenario_id", "duckdb_time_med_s", "pandas_time_med_s", "speedup_x", "duckdb_peak_py_mb", "pandas_peak_py_mb", "exact_match"]].to_string(index=False))

    elif args.command == "run":
        out = pipe.run_all(layer=args.layer, mode=args.mode)
        ing = out["ingest"]
        mrt_rows = out["mart"].total_rows if out.get("mart") else 0
        ews_rows = out["ews"].mart_rows if out.get("ews") else 0
        print(
            f"\nRUN SUMMARY | staged={ing.total_staged:,} | quarantined={ing.total_quarantined:,} | "
            f"reconciled_pairs={out['reconcile_rows']} | mart_rows={mrt_rows:,} | ews_rows={ews_rows:,}"
        )
        sys.exit(1 if ing.has_errors else 0)

    elif args.command == "history":
        rows = pipe.registry.list_history(layer=args.layer, limit=args.limit)
        if not rows:
            print("Chưa có lịch sử nào trong etl_manifest.")
        else:
            print(f"{'file_id':<44} {'status':<11} {'raw':>8} {'staged':>8} {'quar':>6}  {'file_date'}")
            print("-" * 96)
            for r in rows:
                print(
                    f"{r['file_id']:<44} {r['status']:<11} "
                    f"{(r['rows_raw'] or 0):>8,} {(r['rows_staged'] or 0):>8,} "
                    f"{(r['rows_quarantined'] or 0):>6,}  {r['file_date']}"
                )

    elif args.command == "rollback":
        try:
            target = date.fromisoformat(args.date)
        except ValueError:
            print(f"Định dạng ngày không hợp lệ: {args.date} (dùng YYYY-MM-DD)")
            sys.exit(1)
        ids = [x.strip() for x in args.ids.split(",") if x.strip()]
        results = pipe.rollback_batch(ids, target)
        has_err = False
        for fid, r in results.items():
            print(f"  [{r.status.upper():11s}] {fid} -> batch={r.restored_batch_id} rows={r.rows_restored:,} {r.error or ''}")
            if r.status == "error":
                has_err = True
        sys.exit(1 if has_err else 0)

    elif args.command == "detect":
        raw_dir = pipe.config.paths.raw_dir
        files = sorted(p for p in raw_dir.rglob("*.json"))
        print(f"Tìm thấy {len(files)} tệp JSON thô trong {raw_dir}:")
        for f in files[:40]:
            print(f"  - {f.relative_to(raw_dir)} ({f.stat().st_size:,} bytes)")
        if len(files) > 40:
            print(f"  ... (+{len(files) - 40} tệp nữa)")


if __name__ == "__main__":
    main()
