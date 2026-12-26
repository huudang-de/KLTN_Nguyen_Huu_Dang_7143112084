"""
Registry đăng ký toàn bộ transformer theo từng tầng dữ liệu (theo pattern Gỗ Minh Long).
"""
from __future__ import annotations

from typing import Dict, Type

from src.transformers.base import BaseTransformer, TransformContext
from src.transformers.macro_yahoo import MacroYahooTransformer
from src.transformers.market_1d import Ohlcv1DTransformer
from src.transformers.ohlcv_1m import Ohlcv1MTransformer

TRANSFORMER_REGISTRY: Dict[str, Type[BaseTransformer]] = {
    "macro": MacroYahooTransformer,
    "market": Ohlcv1DTransformer,
    "sector": Ohlcv1DTransformer,
    "microstructure_1m": Ohlcv1MTransformer,
}


def get_transformer(layer: str) -> BaseTransformer:
    cls = TRANSFORMER_REGISTRY.get(layer)
    if cls is None:
        raise ValueError(f"Chưa đăng ký transformer cho tầng dữ liệu: '{layer}'")
    return cls()


__all__ = ["BaseTransformer", "TransformContext", "get_transformer", "TRANSFORMER_REGISTRY"]
