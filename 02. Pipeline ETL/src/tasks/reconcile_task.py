"""
reconcile_task.py - Task 3: Đối soát chéo đa nguồn (DQ-07)
  - Khung 1 phút: VCI vs DNSE cho VN30F1M và VN30 trên 3 sự kiện.
  - Khung 1 ngày: DNSE vs VNDirect cho VN30, VN30F1M, E1VFVN30.
Ghi kết quả vào reconciliation_log (DuckDB) và xuất báo cáo CSV.
"""
from __future__ import annotations

import logging
import time
import uuid
from typing import Any, Dict, List

import pandas as pd

from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader

logger = logging.getLogger(__name__)


def _compare_pair(
    df_a: pd.DataFrame,
    df_b: pd.DataFrame,
    join_col: str,
    close_tol: float = 0.1,
) -> Dict[str, Any]:
    if df_a.empty or df_b.empty:
        return {
            "rows_primary": len(df_a),
            "rows_secondary": len(df_b),
            "matched_timestamps": 0,
            "exact_close_match_pct": 0.0,
            "max_abs_close_diff": None,
            "exact_vol_match_pct": 0.0,
            "mean_abs_vol_diff": None,
            "status": "FAIL",
        }
    m = pd.merge(
        df_a[[join_col, "close_price", "volume"]],
        df_b[[join_col, "close_price", "volume"]],
        on=join_col,
        suffixes=("_p", "_s"),
        how="inner",
    )
    if m.empty:
        return {
            "rows_primary": len(df_a),
            "rows_secondary": len(df_b),
            "matched_timestamps": 0,
            "exact_close_match_pct": 0.0,
            "max_abs_close_diff": None,
            "exact_vol_match_pct": 0.0,
            "mean_abs_vol_diff": None,
            "status": "FAIL",
        }
    close_diff = (m["close_price_p"] - m["close_price_s"]).abs()
    vol_diff = (m["volume_p"] - m["volume_s"]).abs()
    close_match_pct = float((close_diff <= close_tol).mean() * 100.0)
    vol_match_pct = float((vol_diff <= 1e-6).mean() * 100.0)
    status = "PASS" if close_match_pct >= 99.0 else "WARN"
    return {
        "rows_primary": len(df_a),
        "rows_secondary": len(df_b),
        "matched_timestamps": len(m),
        "exact_close_match_pct": round(close_match_pct, 4),
        "max_abs_close_diff": round(float(close_diff.max()), 6),
        "exact_vol_match_pct": round(vol_match_pct, 4),
        "mean_abs_vol_diff": round(float(vol_diff.mean()), 4),
        "status": status,
    }


def run(config: PipelineConfig) -> pd.DataFrame:
    t0 = time.perf_counter()
    run_id = uuid.uuid4().hex[:12]
    registry = FileRegistry(config.paths.manifest_db)
    loader = ParquetLakehouseLoader(
        staging_dir=config.paths.staging_dir,
        mart_dir=config.paths.mart_dir,
        quarantine_dir=config.paths.quarantine_dir,
    )
    rows: List[Dict[str, Any]] = []

    # 1. Đối soát 1m: VCI vs DNSE trên VN30F1M và VN30
    for sym in config.microstructure.reconcile_symbols:
        df_vci = loader.read_staging("microstructure_1m", source="vci", symbol=sym)
        df_dnse = loader.read_staging("microstructure_1m", source="dnse", symbol=sym)
        if not df_vci.empty and not df_dnse.empty:
            for ev in config.events:
                sub_vci = df_vci[df_vci["event_id"] == ev.id] if "event_id" in df_vci.columns else df_vci
                sub_dnse = df_dnse[df_dnse["event_id"] == ev.id] if "event_id" in df_dnse.columns else df_dnse
                metrics = _compare_pair(sub_vci, sub_dnse, join_col="bucket_1m", close_tol=0.1)
                rec = {
                    "run_id": run_id,
                    "symbol": sym,
                    "timeframe": "1m",
                    "period": ev.id,
                    "source_primary": "vci",
                    "source_secondary": "dnse",
                    **metrics,
                }
                registry.log_reconciliation(rec)
                rows.append(rec)

    # 2. Đối soát 1D: DNSE vs VNDirect trên VN30, VN30F1M, E1VFVN30
    for sym in ["VN30", "VN30F1M", "E1VFVN30"]:
        df_dnse = loader.read_staging("market", source="dnse", symbol=sym)
        df_vnd = loader.read_staging("market", source="vndirect", symbol=sym)
        if not df_dnse.empty and not df_vnd.empty:
            tol = 100.0 if sym == "E1VFVN30" else 0.1  # 100 VND hoặc 0.1 điểm
            metrics = _compare_pair(df_dnse, df_vnd, join_col="trade_date", close_tol=tol)
            rec = {
                "run_id": run_id,
                "symbol": sym,
                "timeframe": "1D",
                "period": f"{config.market.date_from[:4]}_{config.market.date_to[:4]}",
                "source_primary": "dnse",
                "source_secondary": "vndirect",
                **metrics,
            }
            registry.log_reconciliation(rec)
            rows.append(rec)

    res_df = pd.DataFrame(rows)
    if not res_df.empty:
        out_dir = config.paths.report_dir / "02. Tuần 2 - Đối soát và EDA 4 tầng" / "01. Đối soát đa nguồn"
        out_dir.mkdir(parents=True, exist_ok=True)
        out_csv = out_dir / "reconciliation_summary.csv"
        res_df.to_csv(out_csv, index=False, encoding="utf-8-sig")
        logger.info(f"[reconcile_task] Xuất báo cáo đối soát: {out_csv} ({len(res_df)} cặp)")

    registry.log_run(
        task_name="reconcile",
        layer="all",
        status="success",
        rows_out=len(res_df),
        duration_sec=round(time.perf_counter() - t0, 3),
    )
    return res_df
