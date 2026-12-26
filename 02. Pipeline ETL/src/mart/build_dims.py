"""
build_dims.py - Sinh 4 bảng chiều chuẩn Star Schema (Kimball & Ross, 2013)
cho Power BI Desktop:
  1. dim_date.parquet
  2. dim_sector_icb.parquet
  3. dim_symbol.parquet
  4. dim_event_phase.parquet
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

import pandas as pd

from src.config_loader import PipelineConfig
from src.loaders.parquet_lakehouse import ParquetLakehouseLoader

SECTOR_META = {
    "VNFIN": ("Tài chính", "Financials", "high_beta_cyclical"),
    "VNREAL": ("Bất động sản", "Real Estate", "high_beta_cyclical"),
    "VNMAT": ("Nguyên vật liệu", "Materials", "high_beta_cyclical"),
    "VNIND": ("Công nghiệp", "Industrials", "high_beta_cyclical"),
    "VNENE": ("Năng lượng", "Energy", "cyclical"),
    "VNIT": ("Công nghệ thông tin", "Information Technology", "growth"),
    "VNCONS": ("Tiêu dùng thiết yếu", "Consumer Staples", "defensive"),
    "VNHEAL": ("Chăm sóc sức khỏe", "Health Care", "defensive"),
}

STOCK_SECTOR_MAP = {
    "VCB": "VNFIN",
    "FPT": "VNIT",
    "SSI": "VNFIN",
    "HPG": "VNMAT",
    "VHM": "VNREAL",
    "NVL": "VNREAL",
    "GMD": "VNIND",
    "VHC": "VNCONS",
}


def build_all_dims(config: PipelineConfig, loader: ParquetLakehouseLoader) -> Dict[str, int]:
    counts: Dict[str, int] = {}

    # 1. dim_date (2023-01-01 .. 2025-12-31, gắn cờ ngày giao dịch HOSE thực tế từ VNINDEX)
    df_mkt = loader.read_staging("market", source="dnse")
    trading_dates = set(
        pd.to_datetime(df_mkt.loc[df_mkt["symbol"] == "VNINDEX", "trade_date"]).dt.date
    ) if not df_mkt.empty else set()

    all_days = pd.date_range(config.market.date_from, config.market.date_to, freq="D")
    dim_date = pd.DataFrame({
        "trade_date": all_days.date,
        "year": all_days.year,
        "month": all_days.month,
        "quarter": all_days.quarter,
        "day_of_week": all_days.day_name(),
        "is_trading_day": [d.date() in trading_dates for d in all_days],
    })
    loader.write_mart(dim_date, "dim_date")
    counts["dim_date"] = len(dim_date)

    # 2. dim_sector_icb (8 chỉ số ngành chính thức HOSE)
    sec_rows = []
    for item in config.sector.indices:
        vi_name, en_name, style = SECTOR_META.get(item.symbol, (item.name, item.symbol, "other"))
        sec_rows.append({
            "sector_index": item.symbol,
            "sector_name_vi": vi_name,
            "sector_name_en": en_name,
            "risk_style": style,
        })
    dim_sector = pd.DataFrame(sec_rows)
    loader.write_mart(dim_sector, "dim_sector_icb")
    counts["dim_sector_icb"] = len(dim_sector)

    # Đọc bảng phân ngành ICB gốc đã đóng băng từ VCI (nếu có) để bổ sung tên tổ chức & mã icbCode2
    icb_lookup: Dict[str, dict] = {}
    icb_raw_files = list((config.paths.raw_dir / "sector").glob("*ICB_ALL_SYMBOLS*.json"))
    if icb_raw_files:
        with open(icb_raw_files[0], "r", encoding="utf-8") as f:
            for rec in json.load(f):
                sym = str(rec.get("symbol", "")).upper()
                if sym:
                    icb_lookup[sym] = rec

    # 3. dim_symbol (toàn bộ 18 mã xuyên suốt 4 tầng)
    sym_rows = []
    for m in config.macro.symbols:
        sym_rows.append({
            "symbol": m.alias.upper(),
            "ticker_raw": m.ticker,
            "exchange": "GLOBAL",
            "segment": "MACRO",
            "asset_group": "macro_context",
            "sector_index": None,
            "icb_code2": None,
            "unit_type": "FX" if m.alias == "USDVND" else "INDEX",
            "description": m.description,
        })

    market_defs = [
        ("VNINDEX", "HOSE", "INDEX", "broad_market", "POINTS", "Chỉ số đại diện sàn HOSE"),
        ("VN30", "HOSE", "INDEX", "cross_segment", "POINTS", "Chỉ số 30 cổ phiếu vốn hóa & thanh khoản hàng đầu HOSE"),
        ("HNX", "HNX", "INDEX", "broad_market", "POINTS", "Chỉ số đại diện sàn HNX"),
        ("HNX30", "HNX", "INDEX", "broad_market", "POINTS", "Chỉ số 30 cổ phiếu dẫn dắt sàn HNX"),
        ("UPCOM", "UPCOM", "INDEX", "broad_market", "POINTS", "Chỉ số sàn UPCoM (tham khảo bổ trợ)"),
        ("VN30F1M", "HNX_DERIV", "DERIV", "cross_segment", "POINTS", "Hợp đồng tương lai chỉ số VN30 kỳ hạn tháng gần nhất"),
        ("E1VFVN30", "HOSE", "ETF", "cross_segment", "VND", "Quỹ hoán đổi danh mục mô phỏng chỉ số VN30"),
    ]
    for sym, ex, seg, grp, unit, desc in market_defs:
        sym_rows.append({
            "symbol": sym,
            "ticker_raw": sym,
            "exchange": ex,
            "segment": seg,
            "asset_group": grp,
            "sector_index": None,
            "icb_code2": None,
            "unit_type": unit,
            "description": desc,
        })

    for sym in config.microstructure.all_stocks:
        meta = icb_lookup.get(sym, {})
        sym_rows.append({
            "symbol": sym,
            "ticker_raw": sym,
            "exchange": meta.get("board", "HOSE"),
            "segment": "SPOT",
            "asset_group": config.microstructure.group_of(sym),
            "sector_index": STOCK_SECTOR_MAP.get(sym),
            "icb_code2": str(meta.get("icbCode2")) if meta.get("icbCode2") is not None else None,
            "unit_type": "VND",
            "description": meta.get("organName") or meta.get("organShortName") or sym,
        })

    dim_symbol = pd.DataFrame(sym_rows).drop_duplicates(subset=["symbol"]).reset_index(drop=True)
    loader.write_mart(dim_symbol, "dim_symbol")
    counts["dim_symbol"] = len(dim_symbol)

    # 4. dim_event_phase (3 cú sốc độc lập + ngày kết thúc khoảng đệm embargo 5 phiên giao dịch)
    sorted_td = sorted(trading_dates)
    ev_rows = []
    for ev in config.events:
        shock_d = pd.to_datetime(ev.shock_date).date()
        # Tìm ngày kết thúc embargo = shock_date + embargo_trading_days phiên giao dịch
        after_shock = [d for d in sorted_td if d > shock_d]
        embargo_end = (
            after_shock[min(config.ews.embargo_trading_days - 1, len(after_shock) - 1)]
            if after_shock
            else shock_d
        )
        ev_rows.append({
            "event_id": ev.id,
            "event_name": ev.name,
            "shock_date": shock_d,
            "start_date": pd.to_datetime(ev.start_date).date(),
            "end_date": pd.to_datetime(ev.end_date).date(),
            "embargo_end_date": embargo_end,
            "evaluation_role": ev.role,
        })
    dim_event = pd.DataFrame(ev_rows)
    loader.write_mart(dim_event, "dim_event_phase")
    counts["dim_event_phase"] = len(dim_event)

    return counts
