"""
file_registry.py - Sổ cái theo dõi lịch sử tải/nạp, SHA-256, đối soát và rollback
trên DuckDB nhúng (chuyển đổi từ mô hình FileRegistry PostgreSQL sang DuckDB local).

Các bảng trong data/etl_manifest.duckdb:
  - etl_manifest       : 1 dòng = 1 batch tải/nạp tệp thô (SHA-256, source_url, status)
  - reconciliation_log : 1 dòng = 1 kết quả đối soát chéo đa nguồn (VCI vs DNSE, DNSE vs VNDirect)
  - pipeline_run_log   : 1 dòng = 1 lần chạy task/pipeline (thời gian, số dòng, lỗi)
"""
from __future__ import annotations

import hashlib
import logging
import uuid
from datetime import date, datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

import duckdb

logger = logging.getLogger(__name__)


def compute_sha256(file_path: str | Path) -> str:
    h = hashlib.sha256()
    with open(file_path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


class FileRegistry:
    def __init__(self, db_path: str | Path):
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._ensure_tables()

    def _connect(self) -> duckdb.DuckDBPyConnection:
        return duckdb.connect(str(self.db_path))

    def _ensure_tables(self) -> None:
        with self._connect() as con:
            con.execute("""
                CREATE TABLE IF NOT EXISTS etl_manifest (
                    manifest_id       VARCHAR PRIMARY KEY,
                    file_id           VARCHAR NOT NULL,
                    batch_id          VARCHAR NOT NULL UNIQUE,
                    layer             VARCHAR NOT NULL,
                    source            VARCHAR NOT NULL,
                    symbol            VARCHAR NOT NULL,
                    period            VARCHAR NOT NULL,
                    file_path         VARCHAR NOT NULL,
                    source_url        VARCHAR NOT NULL,
                    file_hash         VARCHAR(64) NOT NULL,
                    file_date         DATE NOT NULL,
                    rows_raw          BIGINT DEFAULT 0,
                    rows_staged       BIGINT DEFAULT 0,
                    rows_quarantined  BIGINT DEFAULT 0,
                    status            VARCHAR NOT NULL DEFAULT 'downloaded',
                    error_msg         VARCHAR,
                    created_at        TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
                    updated_at        TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
            """)
            con.execute("""
                CREATE TABLE IF NOT EXISTS reconciliation_log (
                    rec_id                VARCHAR PRIMARY KEY,
                    run_id                VARCHAR NOT NULL,
                    symbol                VARCHAR NOT NULL,
                    timeframe             VARCHAR NOT NULL,
                    period                VARCHAR NOT NULL,
                    source_primary        VARCHAR NOT NULL,
                    source_secondary      VARCHAR NOT NULL,
                    rows_primary          BIGINT NOT NULL,
                    rows_secondary        BIGINT NOT NULL,
                    matched_timestamps    BIGINT NOT NULL,
                    exact_close_match_pct DOUBLE,
                    max_abs_close_diff    DOUBLE,
                    exact_vol_match_pct   DOUBLE,
                    mean_abs_vol_diff     DOUBLE,
                    status                VARCHAR NOT NULL,
                    checked_at            TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
            """)
            con.execute("""
                CREATE TABLE IF NOT EXISTS pipeline_run_log (
                    run_id       VARCHAR PRIMARY KEY,
                    task_name    VARCHAR NOT NULL,
                    layer        VARCHAR NOT NULL,
                    status       VARCHAR NOT NULL,
                    rows_out     BIGINT DEFAULT 0,
                    duration_sec DOUBLE DEFAULT 0.0,
                    error_msg    VARCHAR,
                    created_at   TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
                );
            """)

    # ------------------------------------------------------------------
    # Đăng ký batch tải mới (download_task)
    # ------------------------------------------------------------------

    def register_download(
        self,
        file_id: str,
        batch_id: str,
        layer: str,
        source: str,
        symbol: str,
        period: str,
        file_path: str,
        source_url: str,
        file_hash: str,
        file_date: date,
        rows_raw: int = 0,
        status: str = "downloaded",
    ) -> str:
        manifest_id = uuid.uuid4().hex
        now = datetime.now()
        with self._connect() as con:
            con.execute(
                """
                INSERT INTO etl_manifest (
                    manifest_id, file_id, batch_id, layer, source, symbol, period,
                    file_path, source_url, file_hash, file_date, rows_raw, status,
                    created_at, updated_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    manifest_id, file_id, batch_id, layer, source, symbol, period,
                    file_path, source_url, file_hash, file_date, rows_raw, status,
                    now, now,
                ],
            )
        return manifest_id

    def get_latest(self, file_id: str) -> Optional[Dict[str, Any]]:
        with self._connect() as con:
            rel = con.execute(
                """
                SELECT file_id, batch_id, layer, source, symbol, period,
                       file_path, source_url, file_hash, file_date,
                       rows_raw, rows_staged, rows_quarantined, status,
                       created_at, updated_at
                FROM etl_manifest
                WHERE file_id = ?
                ORDER BY created_at DESC
                LIMIT 1
                """,
                [file_id],
            )
            row = rel.fetchone()
            if not row:
                return None
            cols = [d[0] for d in rel.description]
            return dict(zip(cols, row))

    def is_hash_loaded(self, file_id: str, file_hash: str) -> bool:
        with self._connect() as con:
            row = con.execute(
                """
                SELECT COUNT(*) FROM etl_manifest
                WHERE file_id = ? AND file_hash = ? AND status = 'loaded'
                """,
                [file_id, file_hash],
            ).fetchone()
            return bool(row and row[0] > 0)

    def update_ingest_result(
        self,
        batch_id: str,
        status: str,
        rows_raw: int = 0,
        rows_staged: int = 0,
        rows_quarantined: int = 0,
        error_msg: Optional[str] = None,
    ) -> None:
        with self._connect() as con:
            con.execute(
                """
                UPDATE etl_manifest
                SET status = ?,
                    rows_raw = ?,
                    rows_staged = ?,
                    rows_quarantined = ?,
                    error_msg = ?,
                    updated_at = ?
                WHERE batch_id = ?
                """,
                [status, rows_raw, rows_staged, rows_quarantined, error_msg, datetime.now(), batch_id],
            )

    def list_latest_by_layer(self, layer: Optional[str] = None) -> List[Dict[str, Any]]:
        where = "WHERE layer = ?" if layer and layer != "all" else ""
        params = [layer] if layer and layer != "all" else []
        with self._connect() as con:
            rel = con.execute(
                f"""
                SELECT * EXCLUDE (rn) FROM (
                    SELECT *, ROW_NUMBER() OVER (PARTITION BY file_id ORDER BY created_at DESC) AS rn
                    FROM etl_manifest
                    {where}
                )
                WHERE rn = 1
                ORDER BY layer, source, symbol, period
                """,
                params,
            )
            cols = [d[0] for d in rel.description]
            return [dict(zip(cols, r)) for r in rel.fetchall()]

    def find_batch_by_date(self, file_id: str, target_date: date) -> Optional[Dict[str, Any]]:
        """Tìm batch hợp lệ gần nhất có file_date <= target_date phục vụ rollback."""
        with self._connect() as con:
            rel = con.execute(
                """
                SELECT * FROM etl_manifest
                WHERE file_id = ? AND file_date <= ? AND status != 'failed'
                ORDER BY file_date DESC, created_at DESC
                LIMIT 1
                """,
                [file_id, target_date],
            )
            row = rel.fetchone()
            if not row:
                return None
            cols = [d[0] for d in rel.description]
            return dict(zip(cols, row))

    def list_history(self, layer: Optional[str] = None, limit: int = 30) -> List[Dict[str, Any]]:
        where = "WHERE layer = ?" if layer and layer != "all" else ""
        params: List[Any] = [layer, limit] if layer and layer != "all" else [limit]
        with self._connect() as con:
            rel = con.execute(
                f"""
                SELECT file_id, batch_id, layer, source, symbol, period,
                       file_date, rows_raw, rows_staged, rows_quarantined, status, created_at
                FROM etl_manifest
                {where}
                ORDER BY created_at DESC
                LIMIT ?
                """,
                params,
            )
            cols = [d[0] for d in rel.description]
            return [dict(zip(cols, r)) for r in rel.fetchall()]

    # ------------------------------------------------------------------
    # Ghi log đối soát đa nguồn & log chạy task
    # ------------------------------------------------------------------

    def log_reconciliation(self, record: Dict[str, Any]) -> None:
        rec_id = record.get("rec_id") or uuid.uuid4().hex
        with self._connect() as con:
            con.execute(
                """
                INSERT INTO reconciliation_log (
                    rec_id, run_id, symbol, timeframe, period,
                    source_primary, source_secondary, rows_primary, rows_secondary,
                    matched_timestamps, exact_close_match_pct, max_abs_close_diff,
                    exact_vol_match_pct, mean_abs_vol_diff, status, checked_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [
                    rec_id, record["run_id"], record["symbol"], record["timeframe"], record["period"],
                    record["source_primary"], record["source_secondary"],
                    int(record["rows_primary"]), int(record["rows_secondary"]),
                    int(record["matched_timestamps"]),
                    record.get("exact_close_match_pct"), record.get("max_abs_close_diff"),
                    record.get("exact_vol_match_pct"), record.get("mean_abs_vol_diff"),
                    record["status"], datetime.now(),
                ],
            )

    def log_run(
        self,
        task_name: str,
        layer: str,
        status: str,
        rows_out: int = 0,
        duration_sec: float = 0.0,
        error_msg: Optional[str] = None,
    ) -> str:
        run_id = uuid.uuid4().hex[:12]
        with self._connect() as con:
            con.execute(
                """
                INSERT INTO pipeline_run_log (
                    run_id, task_name, layer, status, rows_out, duration_sec, error_msg, created_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """,
                [run_id, task_name, layer, status, rows_out, duration_sec, error_msg, datetime.now()],
            )
        return run_id
