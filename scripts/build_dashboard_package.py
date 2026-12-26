"""
build_dashboard_package.py - Sinh 4 trang Dashboard phong cách Institutional Light Financial Terminal
(Nền sáng chuẩn FiinPro-X / SSI Research / TradingView Light — tối ưu cho cả trình chiếu slide,
in ấn Khóa luận Word/PDF và chuẩn bảng màu sàn HOSE: Xanh tăng #00994C, Vàng tham chiếu #D97706,
Đỏ giảm #DC2626, Xanh lơ giá sàn #0891B2, Tím trần #7C3AED).

Xuất:
  - 04. Phân tích và Dashboard/01. PowerBI/Anh_Dashboard_PowerBI/Trang_01..04.png (1920x1080 HiDPI)
  - 04. Phân tích và Dashboard/01. PowerBI/Dashboard_VNStock_EWS_Interactive.html (100% offline)
"""
from __future__ import annotations

import base64
import html
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import List, Tuple

import numpy as np
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
MART_DIR = PROJECT_ROOT / "02. Pipeline ETL" / "data" / "mart"
FREEZE_CSV = PROJECT_ROOT / "05. Benchmark và Báo cáo" / "05. Tuần 5 - Kết quả chốt (Freeze)" / "01. Bang_So_Lieu_Chot"
PBI_DIR = PROJECT_ROOT / "04. Phân tích và Dashboard" / "01. PowerBI"
IMG_DIR = PBI_DIR / "Anh_Dashboard_PowerBI"

# Palette Sáng chuyên nghiệp ngành Chứng khoán (FiinPro-X / TradingView Light)
C_BG = "#F3F6FB"
C_PANEL = "#FFFFFF"
C_BORDER = "#DCE4F0"
C_GRID = "#E6EDF6"
C_NAVY = "#0F172A"
C_ROYAL = "#1E3A8A"
C_TEXT = "#0F172A"
C_MUTED = "#64748B"
C_GREEN = "#00994C"     # HOSE Tăng / An toàn GREEN
C_AMBER = "#D97706"     # HOSE Tham chiếu / Cảnh báo YELLOW
C_RED = "#DC2626"       # HOSE Giảm / Rủi ro RED
C_CYAN = "#0891B2"      # HOSE Giá Sàn (-7%) / Accent nổi bật trên nền sáng
C_PURPLE = "#7C3AED"    # HOSE Giá Trần / Absorption Ratio
C_BLUE = "#2563EB"      # Tài chính / Phái sinh / DuckDB


def _find_browser() -> Path:
    candidates = [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]
    for p in candidates:
        if p.exists():
            return p
    raise FileNotFoundError("Không tìm thấy Chrome hoặc Edge để kết xuất ảnh 1920x1080.")


def _svg_candlestick_ews(
    vn30_day: pd.DataFrame,
    ews_day: pd.DataFrame,
    f1m_day: pd.DataFrame,
    width: int = 1140,
    height: int = 385,
) -> str:
    """Biểu đồ nến OHLC 5m VN30 + Volume VN30F1M + đường EWS M2 (4 tầng) trên nền trắng sáng sắc nét."""
    v = vn30_day.copy()
    v["b5"] = pd.to_datetime(v["bucket_1m"]).dt.floor("5min")
    candles = v.groupby("b5", as_index=False).agg(
        o=("open_price", "first"), h=("high_price", "max"),
        l=("low_price", "min"), c=("close_price", "last"),
    ).sort_values("b5").reset_index(drop=True)

    e = ews_day.copy()
    e["b5"] = pd.to_datetime(e["bucket_1m"]).dt.floor("5min")
    e5 = e.groupby("b5", as_index=False).agg(
        m2=("score_m2_4layer", "max"),
        ret=("vn30_ret_from_prev_close_pct", "last"),
        lv=("alert_level", lambda s: "RED" if "RED" in set(s) else ("YELLOW" if "YELLOW" in set(s) else "GREEN")),
    )
    f = f1m_day.copy()
    f["b5"] = pd.to_datetime(f["bucket_1m"]).dt.floor("5min")
    f5 = f.groupby("b5", as_index=False).agg(vol=("volume", "sum"))

    m = candles.merge(e5, on="b5", how="inner").merge(f5, on="b5", how="left").sort_values("b5").reset_index(drop=True)
    m["vol"] = m["vol"].fillna(0.0)
    n = len(m)

    pl, pr, pt, pb = 62, 58, 22, 34
    cw = width - pl - pr
    price_h = 225
    vol_top = pt + price_h + 14
    vol_h = height - vol_top - pb

    p_min = float(m["l"].min()) * 0.996
    p_max = float(m["h"].max()) * 1.003
    v_max = max(float(m["vol"].max()), 1.0)

    def x_at(i: int) -> float:
        return pl + (i + 0.5) * (cw / max(n, 1))

    def y_price(val: float) -> float:
        return pt + (1.0 - (val - p_min) / max(p_max - p_min, 1e-6)) * price_h

    def y_m2(val: float) -> float:
        return pt + (1.0 - min(max(val, 0.0), 0.85) / 0.85) * price_h

    parts: List[str] = [f'<svg viewBox="0 0 {width} {height}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">']
    parts.append("""
    <defs>
      <linearGradient id="m2AreaLight" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stop-color="#2563EB" stop-opacity="0.22"/>
        <stop offset="100%" stop-color="#2563EB" stop-opacity="0.02"/>
      </linearGradient>
    </defs>""")

    # Vùng nền cảnh báo YELLOW / RED dịu mắt trên nền trắng
    bar_step = cw / max(n, 1)
    for i, r in m.iterrows():
        if r["lv"] == "RED":
            parts.append(f'<rect x="{pl + i*bar_step:.1f}" y="{pt}" width="{bar_step+0.6:.1f}" height="{price_h}" fill="#FEE2E2" fill-opacity="0.72"/>')
        elif r["lv"] == "YELLOW":
            parts.append(f'<rect x="{pl + i*bar_step:.1f}" y="{pt}" width="{bar_step+0.6:.1f}" height="{price_h}" fill="#FEF3C7" fill-opacity="0.75"/>')

    # Lưới ngang sáng rõ
    for k in range(5):
        frac = k / 4.0
        yy = pt + frac * price_h
        pval = p_max - frac * (p_max - p_min)
        mval = 0.85 * (1.0 - frac)
        parts.append(f'<line x1="{pl}" y1="{yy:.1f}" x2="{width-pr}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-dasharray="3,4" stroke-width="1"/>')
        parts.append(f'<text x="{pl-8}" y="{yy+4:.1f}" fill="{C_MUTED}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="end">{pval:,.0f}</text>')
        parts.append(f'<text x="{width-pr+8}" y="{yy+4:.1f}" fill="{C_BLUE}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="start">{mval:.2f}</text>')

    # Đường ngưỡng RED (0.35) & YELLOW (0.27)
    y_red_thr = y_m2(0.3488)
    y_yel_thr = y_m2(0.2699)
    parts.append(f'<line x1="{pl}" y1="{y_red_thr:.1f}" x2="{width-pr}" y2="{y_red_thr:.1f}" stroke="{C_RED}" stroke-dasharray="5,4" stroke-width="1.2" opacity="0.8"/>')
    parts.append(f'<text x="{width-pr-6}" y="{y_red_thr-4:.1f}" fill="{C_RED}" font-size="9.5" font-weight="700" text-anchor="end">NGƯỠNG RED (0.35)</text>')
    parts.append(f'<line x1="{pl}" y1="{y_yel_thr:.1f}" x2="{width-pr}" y2="{y_yel_thr:.1f}" stroke="{C_AMBER}" stroke-dasharray="4,4" stroke-width="1.1" opacity="0.8"/>')

    # Vẽ nến OHLC VN30 thật (Xanh #00994C / Đỏ #DC2626)
    candle_w = max(4.5, bar_step * 0.56)
    for i, r in m.iterrows():
        cx = x_at(i)
        yo, yc, yh, yl = y_price(r["o"]), y_price(r["c"]), y_price(r["h"]), y_price(r["l"])
        up = r["c"] >= r["o"]
        col = C_GREEN if up else C_RED
        parts.append(f'<line x1="{cx:.1f}" y1="{yh:.1f}" x2="{cx:.1f}" y2="{yl:.1f}" stroke="{col}" stroke-width="1.4"/>')
        top_b = min(yo, yc)
        bh = max(abs(yc - yo), 2.2)
        parts.append(f'<rect x="{cx - candle_w/2:.1f}" y="{top_b:.1f}" width="{candle_w:.1f}" height="{bh:.1f}" fill="{col}" rx="1"/>')

    # Đường EWS M2 xanh dương đậm rõ nét trên nền trắng
    pts_m2 = [(x_at(i), y_m2(float(r["m2"]))) for i, r in m.iterrows()]
    poly_str = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts_m2)
    area_str = f"{pts_m2[0][0]:.1f},{pt+price_h} " + poly_str + f" {pts_m2[-1][0]:.1f},{pt+price_h}"
    parts.append(f'<polygon points="{area_str}" fill="url(#m2AreaLight)"/>')
    parts.append(f'<polyline points="{poly_str}" fill="none" stroke="{C_BLUE}" stroke-width="2.4" stroke-linejoin="round"/>')

    # 2 mốc callout sáng rõ
    idx_breach = int(m.index[m["ret"] <= -2.0][0]) if (m["ret"] <= -2.0).any() else n - 1
    x0, y0 = x_at(0), y_m2(float(m["m2"].iloc[0]))
    xb, yb = x_at(idx_breach), y_price(float(m["c"].iloc[idx_breach]))
    parts.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="5" fill="{C_RED}" stroke="#fff" stroke-width="1.8"/>')
    parts.append(f'<rect x="{x0+10:.1f}" y="{max(pt+4, y0-14):.1f}" width="186" height="22" rx="5" fill="{C_RED}"/>')
    parts.append(f'<text x="{x0+103:.1f}" y="{max(pt+19, y0+1):.1f}" fill="#fff" font-size="10.5" font-weight="700" text-anchor="middle">09:15 BÁO ĐỎ SỚM (+197p)</text>')

    parts.append(f'<circle cx="{xb:.1f}" cy="{yb:.1f}" r="5" fill="{C_CYAN}" stroke="#fff" stroke-width="1.8"/>')
    bx_box = min(width - pr - 178, max(pl + 10, xb - 174))
    parts.append(f'<rect x="{bx_box:.1f}" y="{min(pt+price_h-28, yb-26):.1f}" width="168" height="22" rx="5" fill="{C_ROYAL}"/>')
    parts.append(f'<text x="{bx_box+84:.1f}" y="{min(pt+price_h-13, yb-11):.1f}" fill="#fff" font-size="10" font-weight="700" text-anchor="middle">14:01 VỠ -2% → -5.38%</text>')

    # Histogram Volume VN30F1M phía dưới
    parts.append(f'<line x1="{pl}" y1="{vol_top-4}" x2="{width-pr}" y2="{vol_top-4}" stroke="{C_BORDER}" stroke-width="1"/>')
    parts.append(f'<text x="{pl-8}" y="{vol_top+10}" fill="{C_MUTED}" font-size="9.5" font-weight="700" text-anchor="end">VOL F1M</text>')
    for i, r in m.iterrows():
        cx = x_at(i)
        vh = (float(r["vol"]) / v_max) * vol_h
        col = "#86EFAC" if r["c"] >= r["o"] else "#FCA5A5"
        if float(r["vol"]) >= v_max * 0.65:
            col = C_CYAN
        parts.append(f'<rect x="{cx - candle_w/2:.1f}" y="{vol_top + vol_h - vh:.1f}" width="{candle_w:.1f}" height="{max(vh,1.8):.1f}" fill="{col}" rx="1"/>')

    step_lbl = max(1, n // 9)
    for i in range(0, n, step_lbl):
        cx = x_at(i)
        parts.append(f'<text x="{cx:.1f}" y="{height-10}" fill="{C_MUTED}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{m["b5"].iloc[i].strftime("%H:%M")}</text>')
    parts.append(f'<text x="{x_at(n-1):.1f}" y="{height-10}" fill="{C_MUTED}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{m["b5"].iloc[-1].strftime("%H:%M")}</text>')

    parts.append("</svg>")
    return "".join(parts)


def _svg_risk_gauge(score: float, width: int = 360, height: int = 200) -> str:
    """Đồng hồ đo rủi ro bán nguyệt nền sáng (GREEN / YELLOW / RED)."""
    cx, cy, r = width / 2.0, 138.0, 104.0

    def polar(val_01: float, rad: float) -> Tuple[float, float]:
        ang = np.pi * (1.0 - min(max(val_01, 0.0), 1.0))
        return cx + rad * np.cos(ang), cy - rad * np.sin(ang)

    def arc(a0: float, a1: float, color: str) -> str:
        x0, y0 = polar(a0, r)
        x1, y1 = polar(a1, r)
        return f'<path d="M {x0:.1f} {y0:.1f} A {r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="{color}" stroke-width="20" stroke-linecap="butt"/>'

    nx, ny = polar(score, r - 16)
    return f"""<svg viewBox="0 0 {width} {height}" width="100%" height="{height}" xmlns="http://www.w3.org/2000/svg">
      {arc(0.0, 0.27, C_GREEN)}
      {arc(0.275, 0.35, C_AMBER)}
      {arc(0.355, 1.0, C_RED)}
      <line x1="{cx:.1f}" y1="{cy:.1f}" x2="{nx:.1f}" y2="{ny:.1f}" stroke="{C_NAVY}" stroke-width="3.6" stroke-linecap="round"/>
      <circle cx="{cx:.1f}" cy="{cy:.1f}" r="9" fill="#FFFFFF" stroke="{C_NAVY}" stroke-width="3.2"/>
      <rect x="{cx-82:.1f}" y="{cy+16:.1f}" width="164" height="42" rx="7" fill="#FEF2F2" stroke="#FECACA" stroke-width="1.3"/>
      <text x="{cx:.1f}" y="{cy+36:.1f}" fill="{C_RED}" font-size="20" font-weight="800" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{score:.2f} • RED</text>
      <text x="{cx:.1f}" y="{cy+51:.1f}" fill="#991B1B" font-size="9.5" font-weight="700" text-anchor="middle">ĐỈNH CẢNH BÁO M2 TRONG PHIÊN</text>
      <text x="{cx-r-6:.1f}" y="{cy+14:.1f}" fill="{C_GREEN}" font-size="10.5" font-weight="700" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">0.00</text>
      <text x="{cx:.1f}" y="20" fill="{C_AMBER}" font-size="10.5" font-weight="700" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">0.50</text>
      <text x="{cx+r+6:.1f}" y="{cy+14:.1f}" fill="{C_RED}" font-size="10.5" font-weight="700" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">1.00</text>
    </svg>"""


def _svg_multiline(
    series_list: List[Tuple[str, List[float], str]],
    x_labels: List[str],
    y_unit: str,
    width: int = 860,
    height: int = 290,
    draw_zero: bool = False,
    show_points: bool = False,
) -> str:
    pl, pr, pt, pb = 62, 46, 26, 36
    cw, ch = width - pl - pr, height - pt - pb
    all_v = [v for _, vals, _ in series_list for v in vals if v is not None and not np.isnan(v)]
    y_min, y_max = min(all_v), max(all_v)
    if not draw_zero:
        y_min = min(0.0, y_min)
        y_max = y_max * 1.18
    else:
        pad = (y_max - y_min) * 0.14
        y_min -= pad
        y_max += pad
    n = len(x_labels)

    def xp(i: int) -> float:
        return pl + (i / max(n - 1, 1)) * cw

    def yp(v: float) -> float:
        return pt + (1.0 - (v - y_min) / max(y_max - y_min, 1e-6)) * ch

    parts = [f'<svg viewBox="0 0 {width} {height}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">']
    for k in range(5):
        fr = k / 4.0
        yy = pt + fr * ch
        vv = y_max - fr * (y_max - y_min)
        parts.append(f'<line x1="{pl}" y1="{yy:.1f}" x2="{width-pr}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-dasharray="3,4"/>')
        lbl_v = f"{vv:,.0f}" if abs(y_max) >= 50 else f"{vv:.1f}"
        parts.append(f'<text x="{pl-8}" y="{yy+4:.1f}" fill="{C_MUTED}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="end">{lbl_v}</text>')

    if draw_zero and y_min < 0 < y_max:
        yz = yp(0.0)
        parts.append(f'<line x1="{pl}" y1="{yz:.1f}" x2="{width-pr}" y2="{yz:.1f}" stroke="#94A3B8" stroke-width="1.3" stroke-dasharray="5,3"/>')

    for name, vals, col in series_list:
        pts = [(xp(i), yp(v)) for i, v in enumerate(vals) if v is not None and not np.isnan(v)]
        poly = " ".join(f"{x:.1f},{y:.1f}" for x, y in pts)
        parts.append(f'<polyline points="{poly}" fill="none" stroke="{col}" stroke-width="2.5" stroke-linejoin="round"/>')
        if show_points:
            for (x, y), v in zip(pts, vals):
                parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="4.8" fill="{col}" stroke="#FFFFFF" stroke-width="1.8"/>')
                txt = f"{v:,.0f}{y_unit}" if abs(v) >= 50 else f"{v:.2f}{y_unit}"
                dy = -11 if col == C_RED else -9
                dx = 12 if (col in (C_BLUE, C_CYAN) and v < y_max * 0.05) else 0
                parts.append(f'<text x="{x+dx:.1f}" y="{y+dy:.1f}" fill="{col}" font-size="10.2" font-weight="700" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{txt}</text>')

    step = 1 if n <= 6 else max(1, n // 7)
    for i in range(0, n, step):
        parts.append(f'<text x="{xp(i):.1f}" y="{height-10}" fill="#475569" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{html.escape(x_labels[i])}</text>')

    lx = pl + 6
    for name, _, col in series_list:
        parts.append(f'<rect x="{lx}" y="5" width="13" height="4" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+18}" y="11" fill="#334155" font-size="10.5" font-weight="700">{html.escape(name)}</text>')
        lx += len(name) * 7.2 + 34

    parts.append("</svg>")
    return "".join(parts)


def _svg_grouped_bars(
    groups: List[str],
    series: List[Tuple[str, List[float], str]],
    fmt: str = "{:.2f}",
    width: int = 860,
    height: int = 275,
    ref_line: float | None = None,
) -> str:
    pl, pr, pt, pb = 54, 18, 28, 36
    cw, ch = width - pl - pr, height - pt - pb
    all_v = [v for _, vals, _ in series for v in vals]
    ymax = max(max(all_v), ref_line if ref_line else 0.0) * 1.22
    ng, ns = len(groups), len(series)
    gw = cw / max(ng, 1)
    bw = min(44.0, (gw * 0.72) / max(ns, 1))

    def yp(v: float) -> float:
        return pt + (1.0 - v / max(ymax, 1e-6)) * ch

    parts = [f'<svg viewBox="0 0 {width} {height}" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">']
    for k in range(5):
        fr = k / 4.0
        yy = pt + fr * ch
        vv = ymax * (1.0 - fr)
        parts.append(f'<line x1="{pl}" y1="{yy:.1f}" x2="{width-pr}" y2="{yy:.1f}" stroke="{C_GRID}" stroke-dasharray="3,4"/>')
        parts.append(f'<text x="{pl-8}" y="{yy+4:.1f}" fill="{C_MUTED}" font-size="10.5" font-family="Cascadia Mono,Consolas,monospace" text-anchor="end">{fmt.format(vv)}</text>')

    if ref_line is not None:
        yr = yp(ref_line)
        parts.append(f'<line x1="{pl}" y1="{yr:.1f}" x2="{width-pr}" y2="{yr:.1f}" stroke="#64748B" stroke-dasharray="5,4" stroke-width="1.2"/>')
        parts.append(f'<text x="{width-pr-4}" y="{yr-5:.1f}" fill="#475569" font-size="9.5" font-weight="600" text-anchor="end">Ngưỡng ngẫu nhiên ({ref_line:.1f})</text>')

    for gi, g_lbl in enumerate(groups):
        gx = pl + gi * gw + gw / 2.0
        start_x = gx - (ns * bw + (ns - 1) * 4) / 2.0
        for si, (_, vals, col) in enumerate(series):
            v = vals[gi]
            bx = start_x + si * (bw + 4)
            by = yp(v)
            bh = max(pt + ch - by, 2.5)
            parts.append(f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{col}" rx="4"/>')
            parts.append(f'<text x="{bx+bw/2:.1f}" y="{by-5:.1f}" fill="{C_NAVY}" font-size="10.5" font-weight="700" font-family="Cascadia Mono,Consolas,monospace" text-anchor="middle">{fmt.format(v)}</text>')
        parts.append(f'<text x="{gx:.1f}" y="{height-11}" fill="#334155" font-size="11" font-weight="700" text-anchor="middle">{html.escape(g_lbl)}</text>')

    lx = pl + 4
    for name, _, col in series:
        parts.append(f'<rect x="{lx}" y="6" width="11" height="9" rx="2" fill="{col}"/>')
        parts.append(f'<text x="{lx+16}" y="14" fill="#334155" font-size="10.5" font-weight="700">{html.escape(name)}</text>')
        lx += len(name) * 7.2 + 30

    parts.append("</svg>")
    return "".join(parts)


BASE_CSS = f"""
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{
  width: 1920px; height: 1080px; overflow: hidden;
  background: {C_BG}; color: {C_TEXT};
  font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
  display: grid; grid-template-columns: 66px 1fr;
}}
.mono {{ font-family: 'Cascadia Mono', 'Consolas', monospace; font-variant-numeric: tabular-nums; }}
.rail {{
  background: linear-gradient(180deg, #1E3A8A 0%, #0F2557 100%);
  display: flex; flex-direction: column; align-items: center; padding: 14px 0; gap: 16px;
  box-shadow: 2px 0 10px rgba(15, 23, 42, 0.08);
}}
.brand {{
  width: 42px; height: 42px; border-radius: 10px;
  background: #FFFFFF; color: #1E3A8A; font-weight: 900; font-size: 16px;
  display: flex; align-items: center; justify-content: center; letter-spacing: -0.5px;
  box-shadow: 0 2px 6px rgba(0,0,0,0.18);
}}
.nav-item {{
  width: 46px; height: 46px; border-radius: 10px;
  display: flex; flex-direction: column; align-items: center; justify-content: center;
  color: #93C5FD; font-size: 10px; font-weight: 700; position: relative; gap: 2px;
}}
.nav-item.active {{
  background: #FFFFFF; color: #1E3A8A; box-shadow: 0 2px 8px rgba(0,0,0,0.18);
}}
.workspace {{
  display: grid; grid-template-rows: 34px 58px 1fr 28px; height: 1080px; overflow: hidden;
}}
.ticker-tape {{
  background: #FFFFFF; border-bottom: 1px solid #E2E8F0;
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 22px; font-size: 12px; color: #334155;
}}
.tick {{ display: inline-flex; align-items: center; gap: 6px; }}
.tick b {{ color: #0F172A; font-weight: 800; }}
.up {{ color: {C_GREEN}; font-weight: 700; }}
.dn {{ color: {C_RED}; font-weight: 700; }}
.flr {{ color: {C_CYAN}; font-weight: 700; }}
.ref {{ color: {C_AMBER}; font-weight: 700; }}
.ceil {{ color: {C_PURPLE}; font-weight: 700; }}
.topbar {{
  background: #FFFFFF; border-bottom: 1px solid {C_BORDER};
  display: flex; align-items: center; justify-content: space-between; padding: 0 22px;
}}
.topbar h1 {{ font-size: 18px; font-weight: 800; letter-spacing: 0.2px; color: #0F172A; }}
.topbar .sub {{ font-size: 11.5px; color: {C_MUTED}; margin-top: 2px; }}
.pills {{ display: flex; gap: 8px; align-items: center; }}
.pill {{
  background: #F1F5F9; border: 1px solid #CBD5E1; color: #334155;
  padding: 5px 11px; border-radius: 6px; font-size: 11.5px; font-weight: 700;
}}
.pill.live {{ border-color: #93C5FD; color: #1D4ED8; background: #EFF6FF; }}
.main {{
  padding: 14px 20px; display: flex; flex-direction: column; gap: 12px; overflow: hidden;
}}
.kpi-row {{ display: grid; gap: 12px; }}
.kpi-5 {{ grid-template-columns: repeat(5, 1fr); }}
.kpi-4 {{ grid-template-columns: repeat(4, 1fr); }}
.kpi {{
  background: {C_PANEL}; border: 1px solid {C_BORDER}; border-radius: 10px;
  padding: 11px 14px; position: relative; overflow: hidden;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.04);
}}
.kpi::after {{ content: ''; position: absolute; top: 0; left: 0; right: 0; height: 3.5px; background: var(--ac, {C_BLUE}); }}
.kpi .k-lbl {{ font-size: 10.5px; color: {C_MUTED}; font-weight: 700; text-transform: uppercase; letter-spacing: 0.45px; }}
.kpi .k-val {{ font-size: 24px; font-weight: 800; margin: 4px 0 2px; color: var(--ac, #0F172A); }}
.kpi .k-sub {{ font-size: 11px; color: #475569; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }}
.panel {{
  background: {C_PANEL}; border: 1px solid {C_BORDER}; border-radius: 10px;
  padding: 12px 14px; display: flex; flex-direction: column; overflow: hidden;
  box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
}}
.panel-hdr {{
  display: flex; justify-content: space-between; align-items: center; margin-bottom: 8px;
}}
.panel-hdr h2 {{ font-size: 13px; font-weight: 800; color: #0F172A; letter-spacing: 0.15px; text-transform: uppercase; }}
.panel-hdr .tag {{ font-size: 10.2px; color: #475569; background: #F1F5F9; border: 1px solid #E2E8F0; padding: 2px 8px; border-radius: 4px; font-weight: 600; }}
table {{ width: 100%; border-collapse: collapse; font-size: 11.8px; }}
th {{
  background: #F1F5F9; color: #334155; font-weight: 800; text-transform: uppercase;
  font-size: 10.2px; letter-spacing: 0.35px; padding: 7px 8px; border-bottom: 2px solid #CBD5E1; text-align: left;
}}
td {{ padding: 6.5px 8px; border-bottom: 1px solid #E8EEF6; color: #1E293B; }}
tr:nth-child(even) td {{ background: #F8FAFC; }}
.badge {{
  display: inline-block; padding: 2px 8px; border-radius: 5px; font-size: 10.5px; font-weight: 800; letter-spacing: 0.3px;
}}
.b-red {{ background: #FEE2E2; color: #B91C1C; border: 1px solid #FCA5A5; }}
.b-amber {{ background: #FEF3C7; color: #B45309; border: 1px solid #FCD34D; }}
.b-green {{ background: #DCFCE7; color: #15803D; border: 1px solid #86EFAC; }}
.b-cyan {{ background: #E0F2FE; color: #0369A1; border: 1px solid #7DD3FC; }}
.footer {{
  background: #FFFFFF; border-top: 1px solid {C_BORDER};
  display: flex; align-items: center; justify-content: space-between;
  padding: 0 22px; font-size: 10.8px; color: #64748B;
}}
"""


def _wrap_shell(active_page: int, title: str, subtitle: str, pills_html: str, body_html: str) -> str:
    nav_defs = [(1, "P1", "RADAR"), (2, "P2", "BASIS"), (3, "P3", "SHOCK"), (4, "P4", "BENCH")]
    rail_items = "".join(
        f'<div class="nav-item {"active" if n == active_page else ""}"><span>{code}</span><span style="font-size:8.5px;opacity:0.9">{lbl}</span></div>'
        for n, code, lbl in nav_defs
    )
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><style>{BASE_CSS}</style></head><body>
    <aside class="rail">
      <div class="brand">VN</div>
      {rail_items}
    </aside>
    <div class="workspace">
      <div class="ticker-tape mono">
        <span class="tick"><b>VN-INDEX</b> <span class="dn">1,636.43 (-5.47%)</span></span>
        <span class="tick"><b>VN30</b> <span class="dn">1,870.86 (-5.38%)</span></span>
        <span class="tick"><b>VN30F1M</b> <span class="flr">328,417 HĐ • BASIS -9.86 pts</span></span>
        <span class="tick"><b>E1VFVN30</b> <span class="ref">GAP +279.7 bps</span></span>
        <span class="tick"><b>VIX (T-1)</b> <span class="dn">20.78</span></span>
        <span class="tick"><b>USD/VND (T-1)</b> <span class="ref">26,310</span></span>
        <span class="tick"><b>AR 8 NGÀNH</b> <span class="ceil">0.698</span></span>
        <span class="tick"><b>DQ-08</b> <span class="up">0 LEAKAGE</span></span>
      </div>
      <header class="topbar">
        <div>
          <h1>TRANG 0{active_page}  |  {title}</h1>
          <div class="sub">{subtitle}</div>
        </div>
        <div class="pills">{pills_html}</div>
      </header>
      <main class="main">{body_html}</main>
      <footer class="footer">
        <span>Nguồn dữ liệu công khai: VCI • DNSE • VNDirect • Yahoo Finance | Star Schema 8 bảng Parquet (491.509 dòng) • 18/18 pytest PASS</span>
        <span>Học thuật &amp; Quản trị rủi ro phòng thủ — KHÔNG phải tư vấn đầu tư hay tín hiệu đặt lệnh</span>
      </footer>
    </div>
    </body></html>"""


def render_page1_html(ews: pd.DataFrame, micro: pd.DataFrame) -> str:
    ews = ews.copy()
    ews["td"] = pd.to_datetime(ews["trade_date"]).dt.strftime("%Y-%m-%d")
    micro = micro.copy()
    micro["td"] = pd.to_datetime(micro["trade_date"]).dt.strftime("%Y-%m-%d")

    e3_all = ews[(ews["event_id"] == "E3_2025_10") & (~ews["is_embargo_window"])]
    e3_day = ews[(ews["event_id"] == "E3_2025_10") & (ews["td"] == "2025-10-20")].sort_values("bucket_1m")
    vn30_day = micro[(micro["event_id"] == "E3_2025_10") & (micro["symbol"] == "VN30") & (micro["td"] == "2025-10-20")]
    f1m_day = micro[(micro["event_id"] == "E3_2025_10") & (micro["symbol"] == "VN30F1M") & (micro["td"] == "2025-10-20")]

    cnts = e3_all["alert_level"].value_counts()
    tot = max(len(e3_all), 1)
    p_g, p_y, p_r = cnts.get("GREEN", 0) / tot * 100, cnts.get("YELLOW", 0) / tot * 100, cnts.get("RED", 0) / tot * 100

    candle_svg = _svg_candlestick_ews(vn30_day, e3_day, f1m_day)
    gauge_svg = _svg_risk_gauge(float(e3_day["score_m2_4layer"].max()))

    # 8 ngành ICB ngày 20/10/2025 (Pastel sáng rõ kiểu bảng nhiệt FiinPro-X)
    sec_sum = pd.read_csv(FREEZE_CSV / "eda_layer3_sector_summary.csv").sort_values("ret_E3_2025_10_pct")
    sec_cards = []
    for _, r in sec_sum.iterrows():
        val = float(r["ret_E3_2025_10_pct"])
        if val <= -6.0:
            bg, bd, tc = "#ECFEFF", "#0891B2", "#0E7490"
        elif val <= -4.5:
            bg, bd, tc = "#FEF2F2", "#DC2626", "#B91C1C"
        else:
            bg, bd, tc = "#FFFBEB", "#D97706", "#B45309"
        sec_cards.append(
            f'<div style="background:{bg};border:1.2px solid {bd};border-radius:8px;padding:7px 9px;">'
            f'<div style="display:flex;justify-content:space-between;align-items:center">'
            f'<span class="mono" style="font-weight:800;font-size:12px;color:#0F172A">{r["sector_index"]}</span>'
            f'<span class="mono" style="font-weight:800;font-size:12.5px;color:{tc}">{val:+.2f}%</span></div>'
            f'<div style="font-size:10px;color:#334155;font-weight:600;margin-top:2px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">{r["sector_name"]}</div>'
            f'<div class="mono" style="font-size:9.5px;color:#64748B;margin-top:2px">E2: {r["ret_E2_2025_04_pct"]:+.1f}% | β={r["beta_vs_vni"]:.2f}</div>'
            f'</div>'
        )

    red_df = e3_day[e3_day["alert_level"] == "RED"].reset_index(drop=True)
    picks_idx = [0, 3, max(0, len(red_df) - 18), max(0, len(red_df) - 10), max(0, len(red_df) - 1)]
    seen, log_rows = set(), []
    for idx in picks_idx:
        if idx in seen or idx >= len(red_df):
            continue
        seen.add(idx)
        r = red_df.iloc[idx]
        reason = " • ".join(r["trigger_reason"].split(" | ")[:3])
        log_rows.append(
            f'<tr>'
            f'<td class="mono" style="font-weight:800;color:{C_ROYAL}">{r["bucket_1m"].strftime("%H:%M")}</td>'
            f'<td class="mono dn">{r["vn30_ret_from_prev_close_pct"]:+.2f}%</td>'
            f'<td class="mono">{r["basis_pts"]:+.1f}</td>'
            f'<td class="mono">{r["vpin_mkt"]:.2f}</td>'
            f'<td class="mono dn">{r["score_m2_4layer"]:.2f}</td>'
            f'<td><span class="badge b-red">RED</span></td>'
            f'<td style="color:#334155;font-weight:500">{html.escape(reason)}</td></tr>'
        )

    body = f"""
    <div class="kpi-row kpi-5">
      <div class="kpi" style="--ac:{C_RED}"><div class="k-lbl">Trạng thái cảnh báo đỉnh</div><div class="k-val mono">RED • 0.60</div><div class="k-sub">18.0% phiên ở mức ĐỎ (Ngưỡng ≥ 0.35)</div></div>
      <div class="kpi" style="--ac:{C_BLUE}"><div class="k-lbl">Thời gian báo sớm (E3)</div><div class="k-val mono">197 PHÚT</div><div class="k-sub">Bật ĐỎ lúc 09:15 trước khi vỡ -2% (14:01)</div></div>
      <div class="kpi" style="--ac:{C_AMBER}"><div class="k-lbl">Vĩ mô toàn cầu (Trễ T-1)</div><div class="k-val mono">VIX 20.78</div><div class="k-sub">Ngày nguồn 17/10/2025 • USD/VND 26,310</div></div>
      <div class="kpi" style="--ac:{C_PURPLE}"><div class="k-lbl">Lan truyền 8 ngành (T-1)</div><div class="k-val mono">AR 0.698</div><div class="k-sub">7/8 ngành giảm sâu &gt;2% trong phiên sốc</div></div>
      <div class="kpi" style="--ac:{C_GREEN}"><div class="k-lbl">Kiểm định chống rò rỉ</div><div class="k-val mono">0 VI PHẠM</div><div class="k-sub">DQ-08 PASS 100% trên 42,383 phút EWS</div></div>
    </div>

    <div style="display:grid;grid-template-columns:1.95fr 1fr;gap:12px;flex:1.25;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Biểu đồ Nến VN30 (5m) + Khối lượng Phái sinh VN30F1M + Tín hiệu EWS M2 (20/10/2025)</h2>
          <span class="tag mono">NẾN OHLC HOSE • ĐƯỜNG XANH = M2 • VÙNG NỀN = VÀNG/ĐỎ</span>
        </div>
        <div style="flex:1;min-height:0;">{candle_svg}</div>
      </div>

      <div class="panel" style="justify-content:space-between;">
        <div class="panel-hdr">
          <h2>Radar Rủi ro KLR (1998)</h2>
          <span class="tag mono">KHÓA THAM SỐ TỪ E1</span>
        </div>
        <div>{gauge_svg}</div>
        <div>
          <div style="font-size:10.5px;color:{C_MUTED};font-weight:700;margin-bottom:5px;text-transform:uppercase;">Phân bổ thời lượng kỳ E3 (loại trừ 5 phiên Embargo)</div>
          <div style="display:flex;height:14px;border-radius:6px;overflow:hidden;border:1px solid {C_BORDER};">
            <div style="width:{p_g:.1f}%;background:{C_GREEN};"></div>
            <div style="width:{p_y:.1f}%;background:{C_AMBER};"></div>
            <div style="width:{p_r:.1f}%;background:{C_RED};"></div>
          </div>
          <div class="mono" style="display:flex;justify-content:space-between;font-size:11px;margin-top:5px;">
            <span class="up">● GREEN {p_g:.1f}%</span>
            <span class="ref">● YELLOW {p_y:.1f}%</span>
            <span class="dn">● RED {p_r:.1f}%</span>
          </div>
        </div>
        <div style="border-top:1px solid {C_BORDER};padding-top:9px;">
          <div style="font-size:10.5px;color:{C_MUTED};font-weight:700;margin-bottom:6px;text-transform:uppercase;">Top 4 Trọng số 1/NSR lớn nhất (Hiệu chuẩn E1)</div>
          <div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;font-size:11px;">
            <div style="background:#F8FAFC;border:1px solid #E2E8F0;padding:5px 8px;border-radius:5px;display:flex;justify-content:space-between;"><span>Vĩ mô (T-1)</span><b class="mono ref">18.9%</b></div>
            <div style="background:#F8FAFC;border:1px solid #E2E8F0;padding:5px 8px;border-radius:5px;display:flex;justify-content:space-between;"><span>VPIN Độc hại</span><b class="mono dn">16.8%</b></div>
            <div style="background:#F8FAFC;border:1px solid #E2E8F0;padding:5px 8px;border-radius:5px;display:flex;justify-content:space-between;"><span>Biến động GK</span><b class="mono flr">14.0%</b></div>
            <div style="background:#F8FAFC;border:1px solid #E2E8F0;padding:5px 8px;border-radius:5px;display:flex;justify-content:space-between;"><span>Bán chủ động</span><b class="mono ceil">10.4%</b></div>
          </div>
        </div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:0.88fr 1.12fr;gap:12px;flex:0.85;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Bản đồ nhiệt 8 Ngành ICB HOSE (Phiên sốc 20/10/2025)</h2>
          <span class="tag mono">XANH LƠ = SÀN &gt;6% • ĐỎ = GIẢM 4.5–6%</span>
        </div>
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px;flex:1;align-content:center;">
          {"".join(sec_cards)}
        </div>
      </div>

      <div class="panel">
        <div class="panel-hdr">
          <h2>Nhật ký Giải trình Hộp trắng (White-Box Alert Feed — 20/10/2025)</h2>
          <span class="tag mono">MỌI CẢNH BÁO ĐỀU TRUY VẾT RÕ CHỈ BÁO</span>
        </div>
        <table>
          <thead><tr><th>Giờ</th><th>VN30</th><th>Basis</th><th>VPIN</th><th>M2</th><th>Mức</th><th>Chỉ báo vượt ngưỡng kích hoạt</th></tr></thead>
          <tbody>{"".join(log_rows)}</tbody>
        </table>
      </div>
    </div>
    """
    pills = '<span class="pill live">SỰ KIỆN: E3 (20/10/2025 — BLIND TEST)</span><span class="pill">MÔ HÌNH: M2 (4 TẦNG)</span><span class="pill">TRỄ T-1: BẬT</span>'
    return _wrap_shell(1, "RADAR RỦI RO THANH KHOẢN TỔNG QUAN (EWS 3 MỨC — KLR 1998)",
                       "Giám sát đa phân khúc cấp 1 phút kết hợp bối cảnh Vĩ mô & 8 Ngành ICB (T-1) — Giải trình hộp trắng", pills, body)


def render_page2_html(micro: pd.DataFrame) -> str:
    micro = micro.copy()
    micro["td"] = pd.to_datetime(micro["trade_date"]).dt.strftime("%Y-%m-%d")
    f1m = micro[micro["symbol"] == "VN30F1M"]
    stocks = micro[~micro["symbol"].isin(["VN30", "VN30F1M", "E1VFVN30"])]

    basis_series, time_lbls = [], []
    for sd, lbl, col in [("2024-04-15", "E1: 15/04/2024 (Tỷ giá)", C_BLUE), ("2025-04-03", "E2: 03/04/2025 (Thuế quan)", C_RED), ("2025-10-20", "E3: 20/10/2025 (Margin)", C_CYAN)]:
        d_df = f1m[f1m["td"] == sd].dropna(subset=["basis_pts"]).sort_values("bucket_1m")
        d = d_df["basis_pts"].to_numpy()
        idx = np.linspace(0, len(d) - 1, 55, dtype=int)
        if not time_lbls:
            ts_arr = pd.to_datetime(d_df["bucket_1m"]).iloc[idx]
            time_lbls = [t.strftime("%H:%M") for t in ts_arr]
        basis_series.append((lbl, d[idx].tolist(), col))
    basis_svg = _svg_multiline(basis_series, time_lbls, " pts", width=980, height=300, draw_zero=True)

    grp_map = {
        "VCB": ("N1: Trụ", "#EFF6FF", C_BLUE), "FPT": ("N1: Trụ", "#EFF6FF", C_BLUE),
        "SSI": ("N2: Margin", "#FFFBEB", C_AMBER), "HPG": ("N2: Margin", "#FFFBEB", C_AMBER),
        "VHM": ("N3: BĐS", "#FEF2F2", C_RED), "NVL": ("N3: BĐS", "#FEF2F2", C_RED),
        "GMD": ("N4: XK/CN", "#F5F3FF", C_PURPLE), "VHC": ("N4: XK/CN", "#F5F3FF", C_PURPLE),
    }
    sym_agg = stocks.groupby("symbol", as_index=False).agg(
        gk=("gk_volatility_bps", "mean"), vpin=("vpin_rolling", "mean"),
        ofi=("bvc_ofi", "mean"), lock=("is_zero_range_bar", lambda s: s.mean() * 100.0),
        val_tril=("trading_value_vnd", lambda s: s.sum() / 1e12),
    ).sort_values("gk", ascending=False)

    board_rows = []
    for _, r in sym_agg.iterrows():
        sym = r["symbol"]
        glbl, gbg, gcol = grp_map[sym]
        gk_col = C_RED if r["gk"] >= 11 else (C_AMBER if r["gk"] >= 8 else C_GREEN)
        board_rows.append(
            f'<tr>'
            f'<td class="mono" style="font-weight:800;font-size:13px;color:{C_ROYAL}">{sym}</td>'
            f'<td><span class="badge" style="background:{gbg};color:{gcol};border:1px solid {gcol}55">{glbl}</span></td>'
            f'<td class="mono" style="font-weight:800;color:{gk_col}">{r["gk"]:.2f}</td>'
            f'<td class="mono">{r["vpin"]:.3f}</td>'
            f'<td class="mono dn">{r["ofi"]:+.4f}</td>'
            f'<td class="mono flr">{r["lock"]:.1f}%</td>'
            f'<td class="mono" style="font-weight:600">{r["val_tril"]:.1f} nghìn tỷ</td></tr>'
        )

    g_df = pd.read_csv(FREEZE_CSV / "eda_layer4_group_comparison.csv")
    grp_svg = _svg_grouped_bars(
        ["N1: Trụ (VCB,FPT)", "N2: Margin (SSI,HPG)", "N3: BĐS (VHM,NVL)", "N4: XK/CN (GMD,VHC)"],
        [("Ngày bình thường (GK bps)", g_df["normal_gk_bps"].tolist(), "#94A3B8"), ("3 Ngày cú sốc (GK bps)", g_df["shock_gk_bps"].tolist(), C_RED)],
        fmt="{:.1f}", width=900, height=255,
    )

    sess = stocks[stocks["session_slot"].isin(["MORNING", "AFTERNOON", "ATC"])].groupby("session_slot")["trading_value_vnd"].mean() / 1e9
    sess_svg = _svg_grouped_bars(
        ["Phiên Sáng (09:15–11:30)", "Phiên Chiều (13:00–14:30)", "Đóng cửa ATC (14:30–14:45)"],
        [("GTGD trung bình (Tỷ VND / phút)", [float(sess.get("MORNING", 0)), float(sess.get("AFTERNOON", 0)), float(sess.get("ATC", 0))], C_CYAN)],
        fmt="{:.2f}", width=820, height=255,
    )

    body = f"""
    <div class="kpi-row kpi-4">
      <div class="kpi" style="--ac:{C_RED}"><div class="k-lbl">Biên độ tách giãn Basis đỉnh (E2)</div><div class="k-val mono">23.17 điểm</div><div class="k-sub">VN30F1M - VN30 ngày 03/04/2025 (+15.2 → -8.0)</div></div>
      <div class="kpi" style="--ac:{C_BLUE}"><div class="k-lbl">Thanh khoản phái sinh đỉnh (E3)</div><div class="k-val mono">328,417 HĐ</div><div class="k-sub">Tăng 1.15x – 1.45x ngày thường (p = 2.00e-07)</div></div>
      <div class="kpi" style="--ac:{C_AMBER}"><div class="k-lbl">VPIN trung bình toàn mẫu</div><div class="k-val mono">0.446</div><div class="k-sub">Ước lượng BVC cuốn chiếu 50 nến (434.755 dòng)</div></div>
      <div class="kpi" style="--ac:{C_CYAN}"><div class="k-lbl">Tỷ lệ nến khóa biên độ (H == L)</div><div class="k-val mono">22.1%</div><div class="k-sub">Đặc thù biên độ ±7% HOSE (Kruskal H = 3.793,7)</div></div>
    </div>

    <div style="display:grid;grid-template-columns:1.18fr 0.82fr;gap:12px;flex:1.1;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Biên độ tách giãn Basis 1 phút (VN30F1M – VN30, điểm) qua 3 ngày cú sốc</h2>
          <span class="tag mono">HASBROUCK (1995) • KIM &amp; RHEE (1997)</span>
        </div>
        <div style="flex:1;min-height:0;">{basis_svg}</div>
      </div>

      <div class="panel">
        <div class="panel-hdr">
          <h2>Bảng điện tử Vi cấu trúc 8 Cổ phiếu Đại diện (1m)</h2>
          <span class="tag mono">NGUỒN VCI • 186 PHIÊN</span>
        </div>
        <table>
          <thead><tr><th>Mã</th><th>Phân nhóm</th><th>GK (bps)</th><th>VPIN</th><th>BVC OFI</th><th>Khóa H=L</th><th>Tổng GTGD</th></tr></thead>
          <tbody>{"".join(board_rows)}</tbody>
        </table>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:12px;flex:0.92;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Khuếch đại Biến động Garman–Klass theo 4 Nhóm cổ phiếu HOSE</h2>
          <span class="tag mono">TRỤ DẪN DẮT TĂNG MẠNH NHẤT +1.52x (p = 2.17e-11)</span>
        </div>
        <div style="flex:1;min-height:0;">{grp_svg}</div>
      </div>

      <div class="panel">
        <div class="panel-hdr">
          <h2>Hồ sơ Thanh khoản nội phiên theo Khung giờ HOSE (Tỷ VND / phút)</h2>
          <span class="tag mono">WOOD ET AL. (1985) • ATC GẤP 15x PHIÊN SÁNG</span>
        </div>
        <div style="flex:1;min-height:0;">{sess_svg}</div>
      </div>
    </div>
    """
    pills = '<span class="pill live">TẦNG 4: 434.755 NẾN 1M</span><span class="pill">11 MÃ (3 LIÊN PHÂN KHÚC + 8 CP)</span><span class="pill">ĐỐI SOÁT VCI – DNSE</span>'
    return _wrap_shell(2, "LIÊN THỊ TRƯỜNG CƠ SỞ – PHÁI SINH – ETF & VI CẤU TRÚC CẤP 1 PHÚT",
                       "Phát hiện sớm lệch định giá Basis, dòng lệnh độc hại VPIN/BVC, biến động Garman–Klass và hiệu ứng khóa sàn ±7% HOSE", pills, body)


def render_page3_html() -> str:
    abl = pd.read_csv(FREEZE_CSV / "ablation_study_summary.csv")
    sens = pd.read_csv(FREEZE_CSV / "sensitivity_1m_vs_5m.csv")
    lead = pd.read_csv(FREEZE_CSV / "shock_lead_time_analysis.csv")

    scopes = ["E2_2025_04", "E3_2025_10", "OOS_E2_E3"]
    def g_abl(m: str, col: str) -> List[float]:
        return [float(abl[(abl["event_scope"] == sc) & (abl["model"] == m)][col].iloc[0]) for sc in scopes]

    auc_svg = _svg_grouped_bars(
        ["E2: Thuế quan (03/04/25)", "E3: Margin Call (20/10/25)", "Gộp ngoài mẫu (E2 + E3)"],
        [("Baseline (VaR/Vol)", g_abl("Baseline_VaR_Vol", "roc_auc"), "#94A3B8"),
         ("M1 (Chỉ 1m)", g_abl("M1_Micro_1m", "roc_auc"), C_BLUE),
         ("M2 (Đầy đủ 4 tầng)", g_abl("M2_Full_4Layer", "roc_auc"), C_RED)],
        fmt="{:.3f}", width=900, height=280,
    )

    s_oos = sens[sens["event_scope"] == "OOS_E2_E3"]
    ms = ["Baseline_VaR_Vol", "M1_Micro_1m", "M2_Full_4Layer"]
    sens_svg = _svg_grouped_bars(
        ["Baseline (VaR/Vol)", "M1 (Chỉ Micro)", "M2 (Đầy đủ 4 tầng)"],
        [("Khung 1 phút (1m) — NSR", [float(s_oos[(s_oos["timeframe"] == "1m") & (s_oos["model"] == m)]["nsr_yellow_plus"].iloc[0]) for m in ms], C_BLUE),
         ("Khung 5 phút (5m) — NSR", [float(s_oos[(s_oos["timeframe"] == "5m") & (s_oos["model"] == m)]["nsr_yellow_plus"].iloc[0]) for m in ms], C_AMBER)],
        fmt="{:.2f}", width=860, height=280, ref_line=1.0,
    )

    lead_rows = []
    for _, r in lead.iterrows():
        is_m2 = r["model"] == "M2_Full_4Layer"
        tr_style = ' style="background:#EFF6FF;"' if is_m2 else ""
        m_badge = '<span class="badge b-cyan">M2 (4 tầng)</span>' if is_m2 else (
            '<span class="badge" style="background:#F1F5F9;color:#1D4ED8;border:1px solid #BFDBFE">M1 (1m)</span>' if r["model"] == "M1_Micro_1m" else '<span style="color:#64748B;font-weight:600">Baseline</span>'
        )
        lt = int(r["lead_yellow_to_breach_min"])
        lt_cls = "up" if lt > 0 else "dn"
        lead_rows.append(
            f'<tr{tr_style}>'
            f'<td class="mono" style="font-weight:700">{r["event_id"]} ({r["shock_date"]})</td>'
            f'<td>{m_badge}</td>'
            f'<td class="mono ref">{r["first_yellow_ts"][11:16]}</td>'
            f'<td class="mono dn">{r["first_red_ts"][11:16]}</td>'
            f'<td class="mono">{r["first_breach_neg2pct_ts"][11:16]}</td>'
            f'<td class="mono {lt_cls}">{lt:+d} phút</td>'
            f'<td class="mono">{r["prev_day_warn_pct"]:.1f}%</td>'
            f'<td class="mono">{r["shock_day_red_pct"]:.1f}%</td></tr>'
        )

    body = f"""
    <div class="kpi-row kpi-4">
      <div class="kpi" style="--ac:{C_RED}"><div class="k-lbl">ROC-AUC Ngoài mẫu (M2 OOS)</div><div class="k-val mono">0.674</div><div class="k-sub">Dẫn đầu: M2 0.674 &gt; M1 0.628 &gt; Baseline 0.598</div></div>
      <div class="kpi" style="--ac:{C_GREEN}"><div class="k-lbl">Cắt giảm Báo động giả (M2 vs M1)</div><div class="k-val mono">-49.1% FAR</div><div class="k-sub">FAR YELLOW+ giảm từ 9.54% → 4.86% nhờ Vĩ mô T-1</div></div>
      <div class="kpi" style="--ac:{C_BLUE}"><div class="k-lbl">Blind Test E3 (Margin Call)</div><div class="k-val mono">197 PHÚT</div><div class="k-sub">M2 thắng cả PR-AUC (0.168) &amp; ROC-AUC (0.664)</div></div>
      <div class="kpi" style="--ac:{C_AMBER}"><div class="k-lbl">Độ nhạy 5m vs 1m (Zhang 2005)</div><div class="k-val mono">PR-AUC 0.190</div><div class="k-sub">M2 tăng 0.161 → 0.190 • NSR giảm 0.404 → 0.319</div></div>
    </div>

    <div style="display:grid;grid-template-columns:1.05fr 0.95fr;gap:12px;flex:1.02;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Ablation Study Ngoài mẫu: ROC-AUC (Baseline vs M1 vs M2)</h2>
          <span class="tag mono">THAM SỐ KHÓA CỨNG TỪ E1 • 25.970 PHÚT OOS</span>
        </div>
        <div style="flex:1;min-height:0;">{auc_svg}</div>
      </div>

      <div class="panel">
        <div class="panel-hdr">
          <h2>Độ nhạy Tần suất Lấy mẫu 1m vs 5m (NSR mức YELLOW+ OOS)</h2>
          <span class="tag mono">NSR &lt; 1 TỐT HƠN NGẪU NHIÊN • 5M GIẢM NHIỄU RÕ RỆT</span>
        </div>
        <div style="flex:1;min-height:0;">{sens_svg}</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:1.38fr 0.62fr;gap:12px;flex:1.0;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Giải phẫu Thời gian Cảnh báo sớm (Lead Time) &amp; Cảnh báo phiên T-1 qua 3 Cú sốc</h2>
          <span class="tag mono">KIỂM CHỨNG NỐI TIẾP • EMBARGO 5 PHIÊN</span>
        </div>
        <table>
          <thead><tr><th>Sự kiện (Ngày sốc)</th><th>Mô hình</th><th>Vàng đầu</th><th>Đỏ đầu</th><th>Vỡ -2%</th><th>Lead Time</th><th>Báo T-1</th><th>% Đỏ sốc</th></tr></thead>
          <tbody>{"".join(lead_rows)}</tbody>
        </table>
      </div>

      <div class="panel" style="gap:10px;">
        <div class="panel-hdr">
          <h2>Kết luận Trung thực &amp; Cơ chế Kinh tế</h2>
          <span class="tag mono">LIÊM CHÍNH KHOA HỌC</span>
        </div>
        <div style="display:flex;flex-direction:column;gap:10px;font-size:12px;line-height:1.45;color:#334155;">
          <div style="background:#F0FDF4;border-left:3.5px solid {C_GREEN};padding:9px 11px;border-radius:6px;">
            <b style="color:#15803D">1. Sốc nội tại E3 (20/10/2025):</b> M2 phát huy tối đa sức mạnh — báo ĐỎ sớm <b>197 phút</b> và dẫn đầu cả PR-AUC lẫn ROC-AUC trước khi giải chấp diện rộng lúc 14:01.
          </div>
          <div style="background:#ECFEFF;border-left:3.5px solid {C_CYAN};padding:9px 11px;border-radius:6px;">
            <b style="color:#0E7490">2. Nghịch lý khóa sàn ±7% HOSE ở E2 (03/04/2025):</b> Tin thuế quan Mỹ ra ban đêm làm gap-down -3.06% lúc 09:15; tới chiều cổ phiếu nằm sàn cứng (H=L) kéo GK→0, giải thích vì sao PR-AUC M2 (0.172) thấp hơn Baseline (0.226) dù M2 đã báo sớm <b>19.3%</b> ngay ngày T-1.
          </div>
          <div style="background:#F5F3FF;border-left:3.5px solid {C_PURPLE};padding:9px 11px;border-radius:6px;">
            <b style="color:#6D28D9">3. Kiểm định phi tham số (OOS):</b> Mann–Whitney U M2 đạt <span class="mono">p = 4.01e-162</span>; Kruskal–Wallis VPIN/Basis/GK theo 3 mức đèn đều đạt <span class="mono">p &lt; 1e-58</span>.
          </div>
        </div>
      </div>
    </div>
    """
    pills = '<span class="pill live">ABLATION: BASELINE vs M1 vs M2</span><span class="pill">CHUẨN KLR (1998)</span><span class="pill">LÓPEZ DE PRADO (2018)</span>'
    return _wrap_shell(3, "GIẢI PHẪU 3 CÚ SỐC LỊCH SỬ & KIỂM ĐỊNH ABLATION STUDY",
                       "Đánh giá trung thực ngoài mẫu trên E2 (Thuế quan Mỹ) & E3 (Giải chấp Margin) — Kiểm định độ nhạy 1m vs 5m", pills, body)


def render_page4_html() -> str:
    bench = pd.read_csv(FREEZE_CSV / "benchmark_de_results.csv")
    scale = pd.read_csv(FREEZE_CSV / "benchmark_de_scaling.csv")
    rec = pd.read_csv(FREEZE_CSV / "reconciliation_summary.csv")

    s14_svg = _svg_grouped_bars(
        ["S1: Scan 435K", "S2: GroupBy", "S3: Star Join", "S4: Window 15m"],
        [("DuckDB + Parquet (s)", bench["duckdb_time_med_s"].tolist(), C_BLUE), ("Pandas + CSV (s)", bench["pandas_time_med_s"].tolist(), C_RED)],
        fmt="{:.2f}", width=600, height=275,
    )
    sc_lbls = [f"{r['scale_factor']} ({r['n_rows']/1e6:.2f}M)" for _, r in scale.iterrows()]
    sc_time_svg = _svg_multiline(
        [("Pandas + CSV", scale["pandas_time_s"].tolist(), C_RED), ("DuckDB + Parquet", scale["duckdb_time_s"].tolist(), C_BLUE)],
        sc_lbls, "s", width=600, height=275, show_points=True,
    )
    sc_ram_svg = _svg_multiline(
        [("Pandas OS RSS", scale["pandas_rss_delta_mb"].tolist(), C_RED), ("DuckDB OS RSS", scale["duckdb_rss_delta_mb"].tolist(), C_BLUE)],
        sc_lbls, "MB", width=600, height=275, show_points=True,
    )

    rec_rows = []
    for _, r in rec.iterrows():
        st = r["status"]
        b_cls = "b-green" if st == "PASS" else "b-amber"
        rec_rows.append(
            f'<tr>'
            f'<td class="mono" style="font-weight:800;color:{C_ROYAL}">{r["symbol"]}</td>'
            f'<td class="mono">{r["timeframe"]}</td>'
            f'<td class="mono">{r["period"]}</td>'
            f'<td>{r["source_primary"].upper()} vs {r["source_secondary"].upper()}</td>'
            f'<td class="mono">{int(r["matched_timestamps"]):,}</td>'
            f'<td class="mono up">{r["exact_close_match_pct"]:.2f}%</td>'
            f'<td class="mono">{r["exact_vol_match_pct"]:.2f}%</td>'
            f'<td><span class="badge {b_cls}">{st}</span></td></tr>'
        )

    body = f"""
    <div class="kpi-row kpi-5">
      <div class="kpi" style="--ac:{C_GREEN}"><div class="k-lbl">Bảo toàn dòng ETL</div><div class="k-val mono">535,928</div><div class="k-sub">41 Quarantine • Sai lệch = 0 dòng (0%)</div></div>
      <div class="kpi" style="--ac:{C_BLUE}"><div class="k-lbl">Tăng tốc S1–S4 (Tải 1x)</div><div class="k-val mono">24.6x TB</div><div class="k-sub">Lặp 3 lần lấy trung vị • Khớp 4/4 kịch bản</div></div>
      <div class="kpi" style="--ac:{C_RED}"><div class="k-lbl">Tăng tải 10x (4.35M dòng)</div><div class="k-val mono">119.1x</div><div class="k-sub">DuckDB 0.21s vs Pandas 25.28s (110 mã)</div></div>
      <div class="kpi" style="--ac:{C_PURPLE}"><div class="k-lbl">Tiết kiệm RAM (Mức 10x)</div><div class="k-val mono">60x RAM</div><div class="k-sub">OS RSS: 46 MB vs 2,739 MB (~2.74 GB)</div></div>
      <div class="kpi" style="--ac:{C_AMBER}"><div class="k-lbl">Tiết kiệm dung lượng đĩa</div><div class="k-val mono">82.4%</div><div class="k-sub">Parquet ZSTD 23.2 MB vs CSV 132.0 MB</div></div>
    </div>

    <div style="display:grid;grid-template-columns:1fr 1fr 1fr;gap:12px;flex:1.05;min-height:0;">
      <div class="panel">
        <div class="panel-hdr"><h2>Độ trễ 4 Kịch bản S1–S4 (1x)</h2><span class="tag mono">GIÂY (THẤP HƠN TỐT)</span></div>
        <div style="flex:1;min-height:0;">{s14_svg}</div>
      </div>
      <div class="panel">
        <div class="panel-hdr"><h2>Tăng tải 1x → 10x: Thời gian (s)</h2><span class="tag mono">435K → 4.35M DÒNG</span></div>
        <div style="flex:1;min-height:0;">{sc_time_svg}</div>
      </div>
      <div class="panel">
        <div class="panel-hdr"><h2>Tăng tải 1x → 10x: RAM OS RSS (MB)</h2><span class="tag mono">46 MB vs 2,739 MB</span></div>
        <div style="flex:1;min-height:0;">{sc_ram_svg}</div>
      </div>
    </div>

    <div style="display:grid;grid-template-columns:1.45fr 0.55fr;gap:12px;flex:0.98;min-height:0;">
      <div class="panel">
        <div class="panel-hdr">
          <h2>Nhật ký Đối soát chéo Đa nguồn (DQ-07: VCI vs DNSE &amp; DNSE vs VNDirect)</h2>
          <span class="tag mono">7 PASS / 2 WARN • TỰ BỔ KHUYẾT VN30 03/04/2025</span>
        </div>
        <table>
          <thead><tr><th>Mã</th><th>Khung</th><th>Kỳ dữ liệu</th><th>Cặp nguồn</th><th>Mốc khớp</th><th>Khớp Giá</th><th>Khớp Vol</th><th>Trạng thái</th></tr></thead>
          <tbody>{"".join(rec_rows)}</tbody>
        </table>
      </div>

      <div class="panel" style="gap:10px;">
        <div class="panel-hdr"><h2>Kiểm soát Chất lượng Lakehouse</h2><span class="tag mono">DAMA-DMBOK</span></div>
        <div style="display:flex;flex-direction:column;gap:9px;font-size:12.2px;flex:1;justify-content:center;">
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Đóng băng SHA-256 (Raw)</span><b class="mono up">61/61 TỆP ✓</b></div>
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Tính lũy đẳng (Rerun delta=0)</span><b class="mono up">60/60 SKIP ✓</b></div>
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Star Schema Parquet (4D+4F)</span><b class="mono flr">491,509 DÒNG ✓</b></div>
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Kiểm thử tự động Pytest</span><b class="mono up">18/18 PASS ✓</b></div>
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Khóa SHA-256 Mốc Freeze</span><b class="mono ref">36 TỆP LOCKED ✓</b></div>
          <div style="display:flex;justify-content:space-between;background:#F8FAFC;border:1px solid #E2E8F0;padding:8px 11px;border-radius:7px;"><span>Tái lập sạch từ data/raw/</span><b class="mono up">OFFLINE 100% ✓</b></div>
        </div>
      </div>
    </div>
    """
    pills = '<span class="pill live">LAKEHOUSE: DUCKDB + PARQUET ZSTD</span><span class="pill">BENCHMARK 1x → 10x</span><span class="pill">18/18 PYTEST PASS</span>'
    return _wrap_shell(4, "QUẢN TRỊ CHẤT LƯỢNG DỮ LIỆU DE, ĐỐI SOÁT ĐA NGUỒN & BENCHMARK TĂNG TẢI",
                       "Đo hiệu năng thực tế S1–S4 (lặp 3 lần) & kiểm thử mở rộng tải 1x→10x (435K → 4.35 triệu dòng ~ toàn rổ VN100)", pills, body)


def _screenshot_html(browser: Path, html_path: Path, png_path: Path, profile_dir: Path) -> None:
    url = html_path.resolve().as_uri()
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--user-data-dir={profile_dir.resolve()}",
        "--window-size=1920,1080",
        "--force-device-scale-factor=1.5",
        f"--screenshot={png_path.resolve()}",
        url,
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
    if res.returncode != 0 or not png_path.exists():
        raise RuntimeError(f"Lỗi chụp ảnh {png_path.name} (rc={res.returncode}): {res.stderr[:300]}")


def build_interactive_4page_terminal(pages_html: List[Tuple[str, str]], out_path: Path) -> None:
    btns, frames = [], []
    labels = [
        "Trang 1: Radar Rủi ro EWS",
        "Trang 2: Liên thị trường & Basis",
        "Trang 3: 3 Cú sốc & Ablation Study",
        "Trang 4: Quản trị DE & Tăng tải 10x",
    ]
    for i, ((_, page_html), lbl) in enumerate(zip(pages_html, labels)):
        b64 = base64.b64encode(page_html.encode("utf-8")).decode("ascii")
        act = "active" if i == 0 else ""
        btns.append(f'<button class="tbtn {act}" onclick="sw({i}, this)">{lbl}</button>')
        frames.append(f'<iframe id="fr{i}" class="fr {act}" src="data:text/html;base64,{b64}"></iframe>')

    wrapper = f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8">
    <title>VNStock Multi-Segment EWS — Institutional Light Dashboard (4 Pages)</title>
    <style>
      *{{box-sizing:border-box;margin:0;padding:0;}}
      body{{background:#E2E8F0;color:#0F172A;font-family:'Segoe UI',sans-serif;height:100vh;display:flex;flex-direction:column;overflow:hidden;}}
      .bar{{background:#FFFFFF;border-bottom:1px solid #CBD5E1;padding:8px 16px;display:flex;gap:8px;align-items:center;}}
      .tbtn{{background:#F1F5F9;color:#334155;border:1px solid #CBD5E1;padding:7px 14px;border-radius:6px;cursor:pointer;font-weight:700;font-size:12.5px;}}
      .tbtn.active{{background:#1E3A8A;color:#FFFFFF;border-color:#1E3A8A;}}
      .stage{{flex:1;position:relative;overflow:auto;display:flex;justify-content:center;align-items:flex-start;background:#E2E8F0;padding-top:6px;}}
      .fr{{display:none;width:1920px;height:1080px;border:none;transform-origin:top center;box-shadow:0 4px 20px rgba(15,23,42,0.12);}}
      .fr.active{{display:block;}}
    </style></head><body>
    <div class="bar">{"".join(btns)}<span style="margin-left:auto;font-size:11.5px;color:#64748B;">Giao diện Sáng (Light Terminal) • 100% Offline</span></div>
    <div class="stage">{"".join(frames)}</div>
    <script>
      function fit(){{
        const s = Math.min((window.innerWidth-16)/1920, (window.innerHeight-62)/1080, 1);
        document.querySelectorAll('.fr').forEach(f => f.style.transform = 'scale('+s+')');
      }}
      function sw(i, btn){{
        document.querySelectorAll('.fr').forEach(f => f.classList.remove('active'));
        document.querySelectorAll('.tbtn').forEach(b => b.classList.remove('active'));
        document.getElementById('fr'+i).classList.add('active'); btn.classList.add('active');
      }}
      window.addEventListener('resize', fit); fit();
    </script></body></html>"""
    out_path.write_text(wrapper, encoding="utf-8")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    browser = _find_browser()

    ews = pd.read_parquet(MART_DIR / "mart_ews_1m.parquet")
    micro = pd.read_parquet(MART_DIR / "mart_microstructure_1m.parquet")

    pages = [
        ("Trang_01_Radar_Rui_Ro_Tong_Quan.png", render_page1_html(ews, micro)),
        ("Trang_02_Lien_Thi_Truong_va_Basis.png", render_page2_html(micro)),
        ("Trang_03_Giai_Phau_3_Cu_Soc_va_Ablation.png", render_page3_html()),
        ("Trang_04_Quan_Tri_Du_Lieu_DE_va_Benchmark.png", render_page4_html()),
    ]

    tmp_dir = Path(tempfile.mkdtemp(prefix="vnstock_dash_light_"))
    try:
        for i, (png_name, page_html) in enumerate(pages):
            h_path = tmp_dir / f"{Path(png_name).stem}.html"
            h_path.write_text(page_html, encoding="utf-8")
            _screenshot_html(browser, h_path, IMG_DIR / png_name, tmp_dir / f"prof_{i}")
            sz = (IMG_DIR / png_name).stat().st_size / 1024.0
            print(f"  ✓ {png_name} ({sz:.1f} KB)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)

    html_out = PBI_DIR / "Dashboard_VNStock_EWS_Interactive.html"
    build_interactive_4page_terminal(pages, html_out)
    print(f"  ✓ {html_out.name} ({html_out.stat().st_size/1024:.1f} KB)")


if __name__ == "__main__":
    main()
