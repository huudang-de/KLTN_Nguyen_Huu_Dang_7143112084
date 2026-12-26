"""
base.py - Interface chung cho mọi transformer xử lý logic chuẩn hóa theo từng tầng dữ liệu
(kế thừa trực tiếp pattern BaseTransformer + TransformContext từ dự án ETL sản xuất).
"""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Any, Callable, Dict, Optional

import pandas as pd


@dataclass
class TransformContext:
    file_path: Path
    file_id: str
    layer: str
    source: str
    symbol: str
    period: str
    batch_id: str
    timezone: str = "Asia/Ho_Chi_Minh"
    segment: str = "SPOT"
    extra: Optional[Dict[str, Any]] = None
    lookup: Optional[Callable[[str], pd.DataFrame]] = None


class BaseTransformer:
    """Mỗi tầng dữ liệu triển khai 1 lớp kế thừa BaseTransformer để dễ tách biệt và unit test."""

    def transform(self, raw_payload: Any, ctx: TransformContext) -> pd.DataFrame:
        raise NotImplementedError
