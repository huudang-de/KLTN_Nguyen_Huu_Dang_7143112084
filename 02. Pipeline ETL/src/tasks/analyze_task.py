"""
analyze_task.py - Task 5: Chạy Động cơ Cảnh báo sớm KLR (1998), xây bảng mart_ews_1m.parquet,
chạy Ablation Study (Baseline vs M1 vs M2), kiểm định phi tham số & độ nhạy 1m vs 5m.
"""
from __future__ import annotations

import logging
import time

from src.analytics.ews_engine import EWSRunSummary, run_ews_pipeline
from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry

logger = logging.getLogger(__name__)


def run(config: PipelineConfig) -> EWSRunSummary:
    t0 = time.perf_counter()
    registry = FileRegistry(config.paths.manifest_db)
    summary = run_ews_pipeline(config)
    dur = round(time.perf_counter() - t0, 3)

    registry.log_run(
        task_name="analyze",
        layer="all",
        status="success",
        rows_out=summary.mart_rows,
        duration_sec=dur,
    )
    logger.info(
        f"[analyze_task] Hoàn tất EWS + Ablation + 1m/5m trong {dur:.2f}s "
        f"(mart_ews_1m={summary.mart_rows:,} dòng, DQ-08 viols={summary.dq08_violations})"
    )
    return summary
