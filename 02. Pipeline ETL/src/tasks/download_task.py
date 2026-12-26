"""
download_task.py - Task 1: Tải và đóng băng dữ liệu thô bất biến cho 4 tầng
vào data/raw/, tính SHA-256 và ghi sổ cái FileRegistry (skip nếu nội dung không đổi).
"""
from __future__ import annotations

import json
import logging
import time
import uuid
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path
from typing import Any, Callable, Dict, List, Tuple

from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry, compute_sha256
from src.readers.api_clients import (
    fetch_dnse_ohlcv,
    fetch_vci_all_symbols,
    fetch_vci_ohlcv,
    fetch_vndirect_1d,
    fetch_yahoo_1d,
)

logger = logging.getLogger(__name__)


@dataclass
class DownloadItemResult:
    file_id: str
    batch_id: str
    file_path: str
    file_hash: str
    rows_raw: int
    skipped: bool = False
    error: str | None = None


@dataclass
class DownloadSummary:
    layer: str
    items: List[DownloadItemResult] = field(default_factory=list)

    @property
    def success_count(self) -> int:
        return sum(1 for x in self.items if x.error is None)

    @property
    def error_count(self) -> int:
        return sum(1 for x in self.items if x.error is not None)


def _count_raw_rows(payload: Any) -> int:
    if isinstance(payload, dict):
        if "t" in payload and isinstance(payload["t"], list):
            return len(payload["t"])
        if "chart" in payload:
            res = payload.get("chart", {}).get("result") or []
            if res and res[0].get("timestamp"):
                return len(res[0]["timestamp"])
    elif isinstance(payload, list):
        return len(payload)
    return 0


def _make_batch_id(file_id: str) -> str:
    return f"{file_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{uuid.uuid4().hex[:6]}"


def _download_one(
    registry: FileRegistry,
    raw_root: Path,
    layer: str,
    source: str,
    symbol: str,
    period: str,
    fetcher: Callable[[], Tuple[str, Any]],
    force: bool = False,
) -> DownloadItemResult:
    file_id = f"{layer}__{source}__{symbol.upper()}__{period}"
    target_path = raw_root / layer / f"{source}_{symbol.upper()}_{period}.json"
    target_path.parent.mkdir(parents=True, exist_ok=True)

    # Nếu tệp đã tồn tại và không force, kiểm tra sổ cái trước khi gọi mạng
    if target_path.exists() and not force:
        existing_hash = compute_sha256(target_path)
        latest = registry.get_latest(file_id)
        if latest and latest["file_hash"] == existing_hash:
            logger.info(f"[download_task] ⏭  Skip (đã đóng băng SHA-256): {file_id}")
            return DownloadItemResult(
                file_id=file_id,
                batch_id=latest["batch_id"],
                file_path=str(target_path),
                file_hash=existing_hash,
                rows_raw=int(latest.get("rows_raw") or 0),
                skipped=True,
            )

    batch_id = _make_batch_id(file_id)
    try:
        url, payload = fetcher()
        with open(target_path, "w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False)
        file_hash = compute_sha256(target_path)
        rows_raw = _count_raw_rows(payload)

        latest = registry.get_latest(file_id)
        if latest and latest["file_hash"] == file_hash and not force:
            return DownloadItemResult(
                file_id=file_id,
                batch_id=latest["batch_id"],
                file_path=str(target_path),
                file_hash=file_hash,
                rows_raw=rows_raw,
                skipped=True,
            )

        registry.register_download(
            file_id=file_id,
            batch_id=batch_id,
            layer=layer,
            source=source,
            symbol=symbol.upper(),
            period=period,
            file_path=str(target_path),
            source_url=url,
            file_hash=file_hash,
            file_date=date.today(),
            rows_raw=rows_raw,
            status="downloaded",
        )
        logger.info(f"[download_task] ✓ {file_id}: {rows_raw:,} bản ghi | sha256={file_hash[:12]}…")
        return DownloadItemResult(
            file_id=file_id,
            batch_id=batch_id,
            file_path=str(target_path),
            file_hash=file_hash,
            rows_raw=rows_raw,
            skipped=False,
        )
    except Exception as exc:
        logger.error(f"[download_task] ✗ {file_id}: {exc}")
        return DownloadItemResult(
            file_id=file_id,
            batch_id=batch_id,
            file_path=str(target_path),
            file_hash="",
            rows_raw=0,
            error=str(exc),
        )


def run(config: PipelineConfig, layer: str = "all", force: bool = False) -> DownloadSummary:
    t0 = time.perf_counter()
    registry = FileRegistry(config.paths.manifest_db)
    summary = DownloadSummary(layer=layer)
    layers_to_run = ["macro", "market", "sector", "microstructure_1m"] if layer == "all" else [layer]

    if "macro" in layers_to_run:
        period = f"{config.macro.date_from[:4]}_{config.macro.date_to[:4]}"
        for sym in config.macro.symbols:
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "macro", config.macro.source,
                    sym.alias, period,
                    lambda t=sym.ticker: fetch_yahoo_1d(t, config.macro.date_from, config.macro.date_to),
                    force=force,
                )
            )

    if "market" in layers_to_run:
        period = f"{config.market.date_from[:4]}_{config.market.date_to[:4]}"
        for idx in config.market.indices:
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "market", "dnse", idx, period,
                    lambda s=idx: fetch_dnse_ohlcv("index", s, "1D", config.market.date_from, config.market.date_to),
                    force=force,
                )
            )
        for drv in config.market.derivatives:
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "market", "dnse", drv, period,
                    lambda s=drv: fetch_dnse_ohlcv("derivative", s, "1D", config.market.date_from, config.market.date_to),
                    force=force,
                )
            )
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "market", "vndirect", drv, period,
                    lambda s=drv: fetch_vndirect_1d(s, config.market.date_from, config.market.date_to),
                    force=force,
                )
            )
        for etf in config.market.etfs:
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "market", "dnse", etf, period,
                    lambda s=etf: fetch_dnse_ohlcv("stock", s, "1D", config.market.date_from, config.market.date_to),
                    force=force,
                )
            )
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "market", "vndirect", etf, period,
                    lambda s=etf: fetch_vndirect_1d(s, config.market.date_from, config.market.date_to),
                    force=force,
                )
            )
        # Đối soát khung ngày VN30 trên VNDirect
        summary.items.append(
            _download_one(
                registry, config.paths.raw_dir, "market", "vndirect", "VN30", period,
                lambda: fetch_vndirect_1d("VN30", config.market.date_from, config.market.date_to),
                force=force,
            )
        )

    if "sector" in layers_to_run:
        period = f"{config.sector.date_from[:4]}_{config.sector.date_to[:4]}"
        for sec in config.sector.indices:
            summary.items.append(
                _download_one(
                    registry, config.paths.raw_dir, "sector", "vci", sec.symbol, period,
                    lambda s=sec.symbol: fetch_vci_ohlcv(s, "ONE_DAY", config.sector.date_from, config.sector.date_to, page_size=1500),
                    force=force,
                )
            )
        # Tải bảng phân ngành ICB toàn thị trường làm metadata tham chiếu
        summary.items.append(
            _download_one(
                registry, config.paths.raw_dir, "sector", "vci", "ICB_ALL_SYMBOLS", period,
                fetch_vci_all_symbols,
                force=force,
            )
        )

    if "microstructure_1m" in layers_to_run:
        for ev in config.events:
            for sym in config.microstructure.all_1m_symbols:
                summary.items.append(
                    _download_one(
                        registry, config.paths.raw_dir, "microstructure_1m", "vci", sym, ev.id,
                        lambda s=sym, st=ev.start_date, en=ev.end_date: fetch_vci_ohlcv(s, "ONE_MINUTE", st, en),
                        force=force,
                    )
                )
            # Nguồn đối soát chéo DNSE 1m cho VN30F1M và VN30
            for sym in config.microstructure.reconcile_symbols:
                kind = "derivative" if sym.startswith("VN30F") else "index"
                summary.items.append(
                    _download_one(
                        registry, config.paths.raw_dir, "microstructure_1m", "dnse", sym, ev.id,
                        lambda k=kind, s=sym, st=ev.start_date, en=ev.end_date: fetch_dnse_ohlcv(k, s, "1", st, en),
                        force=force,
                    )
                )

    registry.log_run(
        task_name="download",
        layer=layer,
        status="success" if summary.error_count == 0 else "partial_error",
        rows_out=sum(x.rows_raw for x in summary.items),
        duration_sec=round(time.perf_counter() - t0, 3),
    )
    return summary
