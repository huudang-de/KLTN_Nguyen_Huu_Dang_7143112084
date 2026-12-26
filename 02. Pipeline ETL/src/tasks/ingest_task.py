"""
ingest_task.py - Task 2: Đọc dữ liệu thô đã đóng băng trong data/raw/ -> áp Transformer
theo từng tầng -> kiểm tra 8 quy tắc chất lượng DAMA-DMBOK -> tách lỗi sang Quarantine
-> ghi nguyên tử vào Staging Parquet (ZSTD) -> cập nhật FileRegistry.
"""
from __future__ import annotations

import json
import logging
import time
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional

from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry, compute_sha256
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader
from src.transformers import TransformContext, get_transformer
from src.validators.dq_rules import validate_ohlcv

logger = logging.getLogger(__name__)


@dataclass
class IngestItemResult:
    file_id: str
    batch_id: str
    status: str  # loaded | skipped | dry_run | error
    rows_raw: int = 0
    rows_staged: int = 0
    rows_quarantined: int = 0
    error: Optional[str] = None


@dataclass
class IngestSummary:
    layer: str
    items: List[IngestItemResult] = field(default_factory=list)

    @property
    def total_staged(self) -> int:
        return sum(x.rows_staged for x in self.items)

    @property
    def total_quarantined(self) -> int:
        return sum(x.rows_quarantined for x in self.items)

    @property
    def has_errors(self) -> bool:
        return any(x.status == "error" for x in self.items)


def _infer_segment(config: PipelineConfig, layer: str, symbol: str) -> str:
    sym = symbol.upper()
    if layer == "macro":
        return "MACRO"
    if layer == "sector":
        return "SECTOR"
    if sym.startswith("VN30F"):
        return "DERIV"
    if sym in set(config.market.etfs):
        return "ETF"
    if sym in set(config.market.indices) or sym in {"VNINDEX", "VN30", "HNX", "HNX30", "UPCOM"}:
        return "INDEX"
    return "SPOT"


def run(
    config: PipelineConfig,
    layer: str = "all",
    mode: str = "incremental",
    dry_run: bool = False,
) -> IngestSummary:
    t0 = time.perf_counter()
    registry = FileRegistry(config.paths.manifest_db)
    loader = ParquetLakehouseLoader(
        staging_dir=config.paths.staging_dir,
        mart_dir=config.paths.mart_dir,
        quarantine_dir=config.paths.quarantine_dir,
    )
    summary = IngestSummary(layer=layer)
    records = registry.list_latest_by_layer(layer)

    for rec in records:
        file_id = rec["file_id"]
        batch_id = rec["batch_id"]
        rec_layer = rec["layer"]
        source = rec["source"]
        symbol = rec["symbol"]
        period = rec["period"]
        file_path = Path(rec["file_path"])

        # Bảng metadata ICB toàn thị trường được lưu riêng, không đi qua OHLCV validator
        if symbol == "ICB_ALL_SYMBOLS":
            continue

        if not file_path.exists():
            msg = f"Không tìm thấy tệp thô: {file_path}"
            logger.error(f"[ingest_task] ✗ {file_id}: {msg}")
            summary.items.append(IngestItemResult(file_id, batch_id, "error", error=msg))
            continue

        current_hash = compute_sha256(file_path)
        if mode == "incremental" and not dry_run and registry.is_hash_loaded(file_id, current_hash):
            logger.info(f"[ingest_task] ⏭  Skip incremental (SHA-256 đã loaded): {file_id}")
            summary.items.append(
                IngestItemResult(
                    file_id=file_id,
                    batch_id=batch_id,
                    status="skipped",
                    rows_raw=int(rec.get("rows_raw") or 0),
                    rows_staged=int(rec.get("rows_staged") or 0),
                    rows_quarantined=int(rec.get("rows_quarantined") or 0),
                )
            )
            continue

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                raw_payload = json.load(f)

            ctx = TransformContext(
                file_path=file_path,
                file_id=file_id,
                layer=rec_layer,
                source=source,
                symbol=symbol,
                period=period,
                batch_id=batch_id,
                timezone=config.timezone,
                segment=_infer_segment(config, rec_layer, symbol),
                lookup=loader.lookup_mart,
            )
            transformer = get_transformer(rec_layer)
            df_transformed = transformer.transform(raw_payload, ctx)
            val_res = validate_ohlcv(df_transformed, is_intraday_1m=(rec_layer == "microstructure_1m"))

            if dry_run:
                logger.info(
                    f"[ingest_task][DRY-RUN] {file_id}: valid={val_res.summary['valid']:,}, "
                    f"quarantine={val_res.summary['quarantined']:,}"
                )
                summary.items.append(
                    IngestItemResult(
                        file_id=file_id,
                        batch_id=batch_id,
                        status="dry_run",
                        rows_raw=val_res.summary["total"],
                        rows_staged=val_res.summary["valid"],
                        rows_quarantined=val_res.summary["quarantined"],
                    )
                )
                continue

            if not val_res.valid_df.empty:
                loader.write_staging_partition(val_res.valid_df, rec_layer, source, symbol, period)
            if not val_res.quarantine_df.empty:
                loader.write_quarantine(val_res.quarantine_df, rec_layer, source, symbol, period)

            registry.update_ingest_result(
                batch_id=batch_id,
                status="loaded",
                rows_raw=val_res.summary["total"],
                rows_staged=val_res.summary["valid"],
                rows_quarantined=val_res.summary["quarantined"],
            )
            logger.info(
                f"[ingest_task] ✓ {file_id}: staged={val_res.summary['valid']:,} | "
                f"quarantine={val_res.summary['quarantined']:,}"
            )
            summary.items.append(
                IngestItemResult(
                    file_id=file_id,
                    batch_id=batch_id,
                    status="loaded",
                    rows_raw=val_res.summary["total"],
                    rows_staged=val_res.summary["valid"],
                    rows_quarantined=val_res.summary["quarantined"],
                )
            )
        except Exception as exc:
            logger.error(f"[ingest_task] ✗ {file_id}: {exc}")
            if not dry_run:
                registry.update_ingest_result(batch_id=batch_id, status="failed", error_msg=str(exc))
            summary.items.append(IngestItemResult(file_id, batch_id, "error", error=str(exc)))

    if not dry_run:
        registry.log_run(
            task_name="ingest",
            layer=layer,
            status="failed" if summary.has_errors else "success",
            rows_out=summary.total_staged,
            duration_sec=round(time.perf_counter() - t0, 3),
        )
    return summary
