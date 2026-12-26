"""
mart_task.py - Task 4: Xây dựng trọn bộ 4 bảng Dim + 3 bảng Data Mart Parquet (ZSTD)
từ tầng Staging sạch (Mốc MVP Tuần 3) và xuất báo cáo tổng hợp vào Tuần 3.
"""
from __future__ import annotations

import logging
import time
from dataclasses import dataclass, field
from typing import Dict

from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader
from src.mart.build_dims import build_all_dims
from src.mart.build_macro_sector import build_daily_marts
from src.mart.build_microstructure import build_microstructure_1m_mart

logger = logging.getLogger(__name__)


@dataclass
class MartBuildSummary:
    table_counts: Dict[str, int] = field(default_factory=dict)
    duration_sec: float = 0.0

    @property
    def total_rows(self) -> int:
        return sum(self.table_counts.values())


def run(config: PipelineConfig) -> MartBuildSummary:
    t0 = time.perf_counter()
    registry = FileRegistry(config.paths.manifest_db)
    loader = ParquetLakehouseLoader(
        staging_dir=config.paths.staging_dir,
        mart_dir=config.paths.mart_dir,
        quarantine_dir=config.paths.quarantine_dir,
    )

    counts: Dict[str, int] = {}
    counts.update(build_all_dims(config, loader))
    counts.update(build_daily_marts(config, loader))
    counts["mart_microstructure_1m"] = build_microstructure_1m_mart(config, loader)

    dur = round(time.perf_counter() - t0, 3)
    summary = MartBuildSummary(table_counts=counts, duration_sec=dur)

    # Xuất báo cáo MVP Tuần 3
    w3_dir = config.paths.report_dir / "03. Tuần 3 - Data Mart và MVP"
    w3_dir.mkdir(parents=True, exist_ok=True)
    lines = [
        "# BÁO CÁO BÀN GIAO DATA MART & DEMO MVP (TUẦN 3)",
        "",
        f"- **Thời gian xây dựng toàn bộ 7 bảng Star Schema Parquet (ZSTD):** `{dur:.2f} giây`",
        f"- **Tổng số bản ghi đầu ra:** `{summary.total_rows:,}` dòng",
        "",
        "## Danh mục 4 bảng Chiều (Dim) & 3 bảng Sự kiện (Data Mart) đã tạo",
        "",
        "| Tên bảng Parquet (`data/mart/`) | Vai trò Star Schema | Số dòng | Kích thước (KB) |",
        "| :--- | :--- | ---: | ---: |",
    ]
    for tbl, cnt in counts.items():
        role = "Dimension" if tbl.startswith("dim_") else "Fact / Data Mart"
        p = config.paths.mart_dir / f"{tbl}.parquet"
        kb = round(p.stat().st_size / 1024.0, 1) if p.exists() else 0.0
        lines.append(f"| `{tbl}.parquet` | {role} | `{cnt:,}` | `{kb:,.1f}` |")

    (w3_dir / "mart_mvp_summary.md").write_text("\n".join(lines), encoding="utf-8")

    registry.log_run(
        task_name="mart",
        layer="all",
        status="success",
        rows_out=summary.total_rows,
        duration_sec=dur,
    )
    logger.info(f"[mart_task] Hoàn tất 7 bảng Star Schema trong {dur:.2f}s ({summary.total_rows:,} dòng)")
    return summary
