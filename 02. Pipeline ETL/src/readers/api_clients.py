"""
api_clients.py - Bộ thu thập dữ liệu công khai hợp pháp từ 4 nguồn đã kiểm thử:
  - Yahoo Finance Chart API (Vĩ mô 1D: USD/VND, DXY, VIX)
  - DNSE / Entrade Public Chart API (Thị trường chung 1D & đối soát 1m VN30F1M/VN30)
  - VNDirect DChart API (Đối soát khung ngày 1D)
  - VCI / Vietcap Chart & Symbols API (8 chỉ số ngành ICB, danh mục ICB, nến 1m)
"""
from __future__ import annotations

import datetime
import json
import time
import urllib.parse
from typing import Any, Dict, List, Tuple

import requests

DEFAULT_HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
    ),
    "Accept": "application/json, text/plain, */*",
}


def _date_to_epoch(date_str: str, end_of_day: bool = False) -> int:
    dt = datetime.datetime.strptime(date_str, "%Y-%m-%d")
    if end_of_day:
        dt = dt + datetime.timedelta(days=1) - datetime.timedelta(seconds=1)
    return int(dt.replace(tzinfo=datetime.timezone(datetime.timedelta(hours=7))).timestamp())


def _request_json(
    url: str,
    method: str = "GET",
    payload: Any = None,
    extra_headers: Dict[str, str] | None = None,
    timeout: int = 20,
    retries: int = 3,
    backoff_sec: float = 1.0,
) -> Any:
    headers = dict(DEFAULT_HEADERS)
    if extra_headers:
        headers.update(extra_headers)
    last_err: Exception | None = None
    for attempt in range(1, retries + 1):
        try:
            if method.upper() == "POST":
                resp = requests.post(url, json=payload, headers=headers, timeout=timeout)
            else:
                resp = requests.get(url, headers=headers, timeout=timeout)
            resp.raise_for_status()
            return resp.json()
        except Exception as exc:
            last_err = exc
            if attempt < retries:
                time.sleep(backoff_sec * attempt)
    raise RuntimeError(f"Gọi API thất bại sau {retries} lần ({url}): {last_err}")


def fetch_yahoo_1d(ticker: str, start_date: str, end_date: str) -> Tuple[str, Dict[str, Any]]:
    p1 = _date_to_epoch(start_date, end_of_day=False)
    p2 = _date_to_epoch(end_date, end_of_day=True)
    url = (
        f"https://query1.finance.yahoo.com/v8/finance/chart/"
        f"{urllib.parse.quote(ticker)}?period1={p1}&period2={p2}&interval=1d"
    )
    data = _request_json(url)
    return url, data


def fetch_dnse_ohlcv(
    kind: str, symbol: str, resolution: str, start_date: str, end_date: str
) -> Tuple[str, Dict[str, Any]]:
    """kind: 'stock' | 'index' | 'derivative'; resolution: '1D' | '1H' | '1'"""
    fr_ts = _date_to_epoch(start_date, end_of_day=False)
    to_ts = _date_to_epoch(end_date, end_of_day=True)
    url = (
        f"https://services.entrade.com.vn/chart-api/v2/ohlcs/{kind}"
        f"?from={fr_ts}&to={to_ts}&symbol={symbol}&resolution={resolution}"
    )
    data = _request_json(url, extra_headers={"Referer": "https://www.dnse.com.vn/"})
    return url, data


def fetch_vndirect_1d(symbol: str, start_date: str, end_date: str) -> Tuple[str, Dict[str, Any]]:
    fr_ts = _date_to_epoch(start_date, end_of_day=False)
    to_ts = _date_to_epoch(end_date, end_of_day=True)
    url = (
        f"https://dchart-api.vndirect.com.vn/dchart/history"
        f"?resolution=D&symbol={symbol}&from={fr_ts}&to={to_ts}"
    )
    data = _request_json(url, extra_headers={"Referer": "https://dchart.vndirect.com.vn/"})
    return url, data


def fetch_vci_ohlcv(
    symbol: str, timeframe: str, start_date: str, end_date: str, page_size: int = 5000
) -> Tuple[str, Dict[str, Any]]:
    """
    Phân trang ngược từ end_date về start_date trên VCI gap-chart để bảo đảm
    không bị cắt cụt khi giai đoạn vượt quá 5.000 nến 1 phút (~22 phiên).
    """
    url = "https://trading.vietcap.com.vn/api/chart/OHLCChart/gap-chart"
    hdrs = {
        "Referer": "https://trading.vietcap.com.vn/",
        "Origin": "https://trading.vietcap.com.vn",
    }
    start_ts = _date_to_epoch(start_date, end_of_day=False)
    cur_to = _date_to_epoch(end_date, end_of_day=True)

    merged: Dict[int, Tuple[float, float, float, float, float]] = {}
    max_pages = 20
    for _ in range(max_pages):
        payload = {
            "timeFrame": timeframe,
            "symbols": [symbol],
            "to": cur_to,
            "countBack": page_size,
        }
        resp = _request_json(url, method="POST", payload=payload, extra_headers=hdrs)
        if not isinstance(resp, list) or not resp or not resp[0].get("t"):
            break
        block = resp[0]
        ts_list = [int(x) for x in block["t"]]
        o_list, h_list, l_list, c_list, v_list = block["o"], block["h"], block["l"], block["c"], block["v"]
        for t, o, h, l, c, v in zip(ts_list, o_list, h_list, l_list, c_list, v_list):
            if start_ts <= t <= _date_to_epoch(end_date, end_of_day=True):
                merged[t] = (o, h, l, c, v)
        earliest = min(ts_list)
        if earliest <= start_ts or len(ts_list) < 10:
            break
        cur_to = earliest - 1
        time.sleep(0.15)

    sorted_ts = sorted(merged.keys())
    combined = {
        "symbol": symbol,
        "timeFrame": timeframe,
        "t": sorted_ts,
        "o": [merged[t][0] for t in sorted_ts],
        "h": [merged[t][1] for t in sorted_ts],
        "l": [merged[t][2] for t in sorted_ts],
        "c": [merged[t][3] for t in sorted_ts],
        "v": [merged[t][4] for t in sorted_ts],
    }
    return url, combined


def fetch_vci_all_symbols() -> Tuple[str, List[Dict[str, Any]]]:
    url = "https://trading.vietcap.com.vn/api/price/symbols/getAll"
    hdrs = {
        "Referer": "https://trading.vietcap.com.vn/",
        "Origin": "https://trading.vietcap.com.vn",
    }
    data = _request_json(url, extra_headers=hdrs)
    return url, data
