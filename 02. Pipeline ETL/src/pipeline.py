"""
pipeline.py - Orchestrator mỏng điều phối các task tách biệt
(Download -> Ingest/Validate/Quarantine -> Reconcile -> Rollback).
Theo đúng kiến trúc tách task của dự án ETL sản xuất (Gỗ Minh Long),
sẵn sàng chạy qua CLI (main.py) hoặc gọi trực tiếp từng task từ scheduler/Airflow.
"""
from __future__ import annotations

import logging
from datetime import date
from typing import Dict, List

import pandas as pd

from src.config_loader import PipelineConfig, load_config
from src.file_registry import FileRegistry
from src.tasks import (
    analyze_task,
    bench_task,
    download_task,
    ingest_task,
    mart_task,
    reconcile_task,
    rollback_task,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S",
)
logger = logging.getLogger("vnstock_pipeline")


class VNStockPipeline:
    def __init__(self, config_path: str = "config/pipeline_config.yaml"):
        self.config: PipelineConfig = load_config(config_path)
        self.registry = FileRegistry(self.config.paths.manifest_db)

    def run_download(self, layer: str = "all", force: bool = False) -> download_task.DownloadSummary:
        logger.info(f"Task 1: DOWNLOAD | layer={layer} | force={force}")
        return download_task.run(self.config, layer=layer, force=force)

    def run_ingest(
        self,
        layer: str = "all",
        mode: str = "incremental",
        dry_run: bool = False,
    ) -> ingest_task.IngestSummary:
        logger.info(f"Task 2: INGEST | layer={layer} | mode={mode} | dry_run={dry_run}")
        return ingest_task.run(self.config, layer=layer, mode=mode, dry_run=dry_run)

    def run_reconcile(self) -> pd.DataFrame:
        logger.info("Task 3: RECONCILE (VCI vs DNSE 1m & DNSE vs VNDirect 1D)")
        return reconcile_task.run(self.config)

    def run_mart(self) -> mart_task.MartBuildSummary:
        logger.info("Task 4: MART (4 Dim + 3 Fact Parquet ZSTD)")
        return mart_task.run(self.config)

    def run_analyze(self) -> analyze_task.EWSRunSummary:
        logger.info("Task 5: ANALYZE (EWS KLR 1998 + mart_ews_1m + Ablation + 1m vs 5m)")
        return analyze_task.run(self.config)

    def run_bench(self, repeats: int = 3) -> bench_task.BenchmarkSummary:
        logger.info(f"Task 6: BENCH (DuckDB+Parquet vs Pandas+CSV | repeats={repeats})")
        return bench_task.run(self.config, repeats=repeats)

    def run_all(self, layer: str = "all", mode: str = "incremental") -> Dict:
        ing = self.run_ingest(layer=layer, mode=mode, dry_run=False)
        rec = self.run_reconcile() if layer in ("all", "microstructure_1m", "market") else pd.DataFrame()
        mrt = self.run_mart() if layer == "all" else None
        ews = self.run_analyze() if layer == "all" else None
        return {"ingest": ing, "reconcile_rows": len(rec), "mart": mrt, "ews": ews}

    def rollback_batch(self, file_ids: List[str], target_date: date) -> Dict[str, rollback_task.RollbackResult]:
        logger.info(f"Task 4: ROLLBACK | target_date={target_date} | ids={file_ids or 'ALL'}")
        return rollback_task.run_batch(self.config, file_ids=file_ids, target_date=target_date)
