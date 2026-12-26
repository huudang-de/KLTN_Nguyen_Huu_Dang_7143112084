"""
config_loader.py - Đọc và validate cấu hình từ config/pipeline_config.yaml
theo mô hình typed dataclasses (học hỏi kiến trúc chuẩn hóa của dự án ETL thực tế).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional

import yaml


@dataclass
class PathsConfig:
    raw_dir: Path
    staging_dir: Path
    mart_dir: Path
    quarantine_dir: Path
    manifest_db: Path
    report_dir: Path


@dataclass
class MacroSymbolConfig:
    ticker: str
    alias: str
    description: str = ""


@dataclass
class MacroLayerConfig:
    source: str
    interval: str
    date_from: str
    date_to: str
    symbols: List[MacroSymbolConfig] = field(default_factory=list)


@dataclass
class MarketLayerConfig:
    primary_source: str
    reconcile_source: str
    interval: str
    date_from: str
    date_to: str
    indices: List[str] = field(default_factory=list)
    derivatives: List[str] = field(default_factory=list)
    etfs: List[str] = field(default_factory=list)


@dataclass
class SectorItemConfig:
    symbol: str
    name: str


@dataclass
class SectorLayerConfig:
    source: str
    interval: str
    date_from: str
    date_to: str
    indices: List[SectorItemConfig] = field(default_factory=list)
    ar_rolling_window_days: int = 60
    ar_n_components: int = 2


@dataclass
class MicrostructureConfig:
    primary_source: str
    reconcile_source: str
    reconcile_symbols: List[str] = field(default_factory=list)
    cross_segment_symbols: List[str] = field(default_factory=list)
    stock_groups: Dict[str, List[str]] = field(default_factory=dict)

    @property
    def all_stocks(self) -> List[str]:
        out: List[str] = []
        for grp in self.stock_groups.values():
            out.extend(grp)
        return out

    @property
    def all_1m_symbols(self) -> List[str]:
        seen = set()
        result: List[str] = []
        for sym in self.cross_segment_symbols + self.all_stocks:
            if sym not in seen:
                seen.add(sym)
                result.append(sym)
        return result

    def group_of(self, symbol: str) -> str:
        if symbol in self.cross_segment_symbols:
            return "cross_segment"
        for grp_name, tickers in self.stock_groups.items():
            if symbol in tickers:
                return grp_name
        return "other"


@dataclass
class EventConfig:
    id: str
    name: str
    shock_date: str
    start_date: str
    end_date: str
    role: str


@dataclass
class EwsConfig:
    macro_sector_lag_days: int = 1
    embargo_trading_days: int = 5
    rolling_past_bars_1m: int = 1125
    levels: Dict[str, str] = field(default_factory=dict)


@dataclass
class PipelineConfig:
    base_dir: Path
    project_name: str
    timezone: str
    currency_unit: str
    paths: PathsConfig
    macro: MacroLayerConfig
    market: MarketLayerConfig
    sector: SectorLayerConfig
    microstructure: MicrostructureConfig
    events: List[EventConfig]
    ews: EwsConfig

    def get_event(self, event_id: str) -> Optional[EventConfig]:
        return next((e for e in self.events if e.id == event_id), None)


def _resolve(base_dir: Path, raw_path: str) -> Path:
    p = Path(raw_path)
    return p if p.is_absolute() else (base_dir / p).resolve()


def load_config(config_path: str | Path = "config/pipeline_config.yaml") -> PipelineConfig:
    cfg_file = Path(config_path).resolve()
    if not cfg_file.exists():
        raise FileNotFoundError(f"Không tìm thấy tệp cấu hình: {cfg_file}")

    base_dir = cfg_file.parent.parent  # 02. Pipeline ETL/
    with open(cfg_file, "r", encoding="utf-8") as f:
        raw: Dict[str, Any] = yaml.safe_load(f)

    proj = raw.get("project", {})
    p_raw = raw["paths"]
    paths = PathsConfig(
        raw_dir=_resolve(base_dir, p_raw["raw_dir"]),
        staging_dir=_resolve(base_dir, p_raw["staging_dir"]),
        mart_dir=_resolve(base_dir, p_raw["mart_dir"]),
        quarantine_dir=_resolve(base_dir, p_raw["quarantine_dir"]),
        manifest_db=_resolve(base_dir, p_raw["manifest_db"]),
        report_dir=_resolve(base_dir, p_raw["report_dir"]),
    )

    m_raw = raw["macro_layer"]
    macro = MacroLayerConfig(
        source=m_raw["source"],
        interval=m_raw["interval"],
        date_from=m_raw["date_from"],
        date_to=m_raw["date_to"],
        symbols=[MacroSymbolConfig(**s) for s in m_raw.get("symbols", [])],
    )

    mk_raw = raw["market_layer"]
    market = MarketLayerConfig(
        primary_source=mk_raw["primary_source"],
        reconcile_source=mk_raw["reconcile_source"],
        interval=mk_raw["interval"],
        date_from=mk_raw["date_from"],
        date_to=mk_raw["date_to"],
        indices=mk_raw.get("indices", []),
        derivatives=mk_raw.get("derivatives", []),
        etfs=mk_raw.get("etfs", []),
    )

    sec_raw = raw["sector_layer"]
    ar_cfg = sec_raw.get("absorption_ratio", {})
    sector = SectorLayerConfig(
        source=sec_raw["source"],
        interval=sec_raw["interval"],
        date_from=sec_raw["date_from"],
        date_to=sec_raw["date_to"],
        indices=[SectorItemConfig(**i) for i in sec_raw.get("indices", [])],
        ar_rolling_window_days=int(ar_cfg.get("rolling_window_days", 60)),
        ar_n_components=int(ar_cfg.get("n_components", 2)),
    )

    mic_raw = raw["microstructure_1m"]
    micro = MicrostructureConfig(
        primary_source=mic_raw["primary_source"],
        reconcile_source=mic_raw["reconcile_source"],
        reconcile_symbols=mic_raw.get("reconcile_symbols", []),
        cross_segment_symbols=mic_raw.get("cross_segment_symbols", []),
        stock_groups=mic_raw.get("stock_groups", {}),
    )

    events = [EventConfig(**e) for e in raw.get("events", [])]
    ews_raw = raw.get("ews", {})
    ews = EwsConfig(
        macro_sector_lag_days=int(ews_raw.get("macro_sector_lag_days", 1)),
        embargo_trading_days=int(ews_raw.get("embargo_trading_days", 5)),
        rolling_past_bars_1m=int(ews_raw.get("rolling_past_bars_1m", 1125)),
        levels=ews_raw.get("levels", {}),
    )

    return PipelineConfig(
        base_dir=base_dir,
        project_name=proj.get("name", "VN-Stock-MultiSegment-EWS"),
        timezone=proj.get("timezone", "Asia/Ho_Chi_Minh"),
        currency_unit=proj.get("currency_unit", "VND"),
        paths=paths,
        macro=macro,
        market=market,
        sector=sector,
        microstructure=micro,
        events=events,
        ews=ews,
    )
