"""
bench_task.py - Task 6: Chạy Benchmark hiệu năng DE (DuckDB + Parquet ZSTD vs Pandas + CSV)
trên 4 kịch bản S1–S4 và ghi log vào etl_manifest.duckdb.
"""
from __future__ import annotations

import logging
import time

from src.bench.benchmark_de import BenchmarkSummary, run_de_benchmark
from src.config_loader import PipelineConfig
from src.file_registry import FileRegistry

logger = logging.getLogger(__name__)


def run(config: PipelineConfig, repeats: int = 3) -> BenchmarkSummary:
    t0 = time.perf_counter()
    registry = FileRegistry(config.paths.manifest_db)
    summary = run_de_benchmark(config, repeats=repeats)
    dur = round(time.perf_counter() - t0, 3)

    registry.log_run(
        task_name="bench",
        layer="mart",
        status="success",
        rows_out=len(summary.results_df),
        duration_sec=dur,
    )
    avg_spd = float(summary.results_df["speedup_x"].mean())
    logger.info(
        f"[bench_task] Hoàn tất Benchmark DE (repeats={repeats}) trong {dur:.2f}s "
        f"(tăng tốc TB {avg_spd:.2f}x)"
    )
    return summary
