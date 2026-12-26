"""
rollback_task.py - Task 4: Khôi phục (rollback) 1 hoặc nhiều file_id về batch
hợp lệ gần nhất có file_date <= target_date (học hỏi trực tiếp rollback_task Gỗ Minh Long).
"""
from __future__ import annotations

import json
import logging
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Dict, List, Optional

from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader
from src.transformers import TransformContext, get_transformer
from src.validators.dq_rules import validate_ohlcv

logger = logging.getLogger(__name__)


@dataclass
class RollbackResult:
    file_id: str
    status: str  # rolled_back | not_found | error
    restored_batch_id: Optional[str] = None
    rows_restored: int = 0
    error: Optional[str] = None


def run_one(config: PipelineConfig, file_id: str, target_date: date) -> RollbackResult:
    registry = FileRegistry(config.paths.manifest_db)
    batch = registry.find_batch_by_date(file_id, target_date)
    if not batch:
        return RollbackResult(file_id=file_id, status="not_found", error=f"Không có batch <= {target_date}")

    file_path = Path(batch["file_path"])
    if not file_path.exists():
        return RollbackResult(file_id=file_id, status="error", error=f"Tệp thô đã mất: {file_path}")

    loader = ParquetLakehouseLoader(
        staging_dir=config.paths.staging_dir,
        mart_dir=config.paths.mart_dir,
        quarantine_dir=config.paths.quarantine_dir,
    )
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            raw_payload = json.load(f)

        layer = batch["layer"]
        ctx = TransformContext(
            file_path=file_path,
            file_id=file_id,
            layer=layer,
            source=batch["source"],
            symbol=batch["symbol"],
            period=batch["period"],
            batch_id=batch["batch_id"],
            timezone=config.timezone,
            segment="DERIV" if batch["symbol"].startswith("VN30F") else ("INDEX" if layer == "market" else "SPOT"),
        )
        df = get_transformer(layer).transform(raw_payload, ctx)
        val = validate_ohlcv(df, is_intraday_1m=(layer == "microstructure_1m"))
        loader.write_staging_partition(val.valid_df, layer, batch["source"], batch["symbol"], batch["period"])
        logger.info(f"[rollback_task] ✓ {file_id} -> batch={batch['batch_id']} ({len(val.valid_df):,} dòng)")
        return RollbackResult(
            file_id=file_id,
            status="rolled_back",
            restored_batch_id=batch["batch_id"],
            rows_restored=len(val.valid_df),
        )
    except Exception as exc:
        return RollbackResult(file_id=file_id, status="error", error=str(exc))


def run_batch(config: PipelineConfig, file_ids: List[str], target_date: date) -> Dict[str, RollbackResult]:
    registry = FileRegistry(config.paths.manifest_db)
    targets = file_ids or [r["file_id"] for r in registry.list_latest_by_layer("all")]
    return {fid: run_one(config, fid, target_date) for fid in targets}
