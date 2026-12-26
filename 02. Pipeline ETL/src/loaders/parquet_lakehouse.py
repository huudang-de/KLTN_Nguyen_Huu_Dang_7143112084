"""
parquet_lakehouse.py - Quản lý ghi/đọc Parquet ZSTD nguyên tử (atomic overwrite)
và truy vấn DuckDB cho tầng Staging, Quarantine và Data Mart
(tương đương vai trò loaders/pg_staging.py trong dự án Gỗ Minh Long).
"""
from __future__ import annotations

import logging
import os
import tempfile
from pathlib import Path
from typing import Optional

import duckdb
import pandas as pd

logger = logging.getLogger(__name__)


class ParquetLakehouseLoader:
    def __init__(self, staging_dir: Path, mart_dir: Path, quarantine_dir: Path):
        self.staging_dir = Path(staging_dir)
        self.mart_dir = Path(mart_dir)
        self.quarantine_dir = Path(quarantine_dir)
        for d in (self.staging_dir, self.mart_dir, self.quarantine_dir):
            d.mkdir(parents=True, exist_ok=True)

    @staticmethod
    def _atomic_write_parquet(df: pd.DataFrame, target_path: Path) -> int:
        target_path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(suffix=".parquet", dir=str(target_path.parent))
        os.close(fd)
        tmp_path = Path(tmp_name)
        try:
            df.to_parquet(tmp_path, engine="pyarrow", compression="zstd", index=False)
            os.replace(tmp_path, target_path)
            return len(df)
        except Exception:
            tmp_path.unlink(missing_ok=True)
            raise

    def write_staging_partition(
        self,
        df: pd.DataFrame,
        layer: str,
        source: str,
        symbol: str,
        period: str,
    ) -> Path:
        out_path = (
            self.staging_dir
            / f"layer={layer}"
            / f"source={source}"
            / f"symbol={symbol.upper()}"
            / f"period={period}"
            / "part_000.parquet"
        )
        self._atomic_write_parquet(df, out_path)
        return out_path

    def write_quarantine(
        self,
        df: pd.DataFrame,
        layer: str,
        source: str,
        symbol: str,
        period: str,
    ) -> Optional[Path]:
        if df.empty:
            return None
        out_path = (
            self.quarantine_dir
            / f"layer={layer}"
            / f"source={source}"
            / f"symbol={symbol.upper()}"
            / f"period={period}_quarantine.parquet"
        )
        self._atomic_write_parquet(df, out_path)
        return out_path

    def write_mart(self, df: pd.DataFrame, table_name: str) -> Path:
        out_path = self.mart_dir / f"{table_name}.parquet"
        self._atomic_write_parquet(df, out_path)
        logger.info(f"[lakehouse] Ghi Data Mart: {out_path.name} ({len(df):,} dòng)")
        return out_path

    def read_staging(
        self,
        layer: str,
        source: Optional[str] = None,
        symbol: Optional[str] = None,
    ) -> pd.DataFrame:
        pattern = str(
            self.staging_dir
            / f"layer={layer}"
            / (f"source={source}" if source else "source=*")
            / (f"symbol={symbol.upper()}" if symbol else "symbol=*")
            / "period=*"
            / "*.parquet"
        ).replace("\\", "/")
        try:
            con = duckdb.connect()
            try:
                return con.execute(f"SELECT * FROM read_parquet('{pattern}', hive_partitioning=true)").df()
            finally:
                con.close()
        except Exception:
            return pd.DataFrame()

    def lookup_mart(self, table_name: str) -> pd.DataFrame:
        """Tương đương ctx.lookup() trong Gỗ Minh Long: đọc bảng Dim/Mart đã nạp."""
        path = self.mart_dir / f"{table_name}.parquet"
        if not path.exists():
            return pd.DataFrame()
        return pd.read_parquet(path)
