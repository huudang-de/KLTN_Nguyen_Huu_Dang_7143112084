"""
build_thesis_diagrams.py - Sinh 3 sơ đồ học thuật nền sáng sắc nét (HiDPI) cho Chương 1 & Chương 2:
  1. Hinh_1_1_Khung_Nghien_Cuu_4_Tang.png  (Khung nghiên cứu & cơ chế lan truyền thanh khoản 4 tầng)
  2. Hinh_1_2_Khai_Niem_Lakehouse_DQ.png   (Sơ đồ khái niệm Medallion Lakehouse & Kiểm soát chất lượng)
  3. Hinh_2_2_Star_Schema_ERD_8_Bang.png   (Sơ đồ Star Schema ERD 4 bảng Chiều + 4 bảng Sự kiện)
"""
from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = PROJECT_ROOT / "01. Tài liệu và Thiết kế" / "03. Kiến trúc hệ thống"


def _find_browser() -> Path:
    for p in [
        Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
        Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
        Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
    ]:
        if p.exists():
            return p
    raise FileNotFoundError("Không tìm thấy Chrome/Edge.")


COMMON_CSS = """
* { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Segoe UI', system-ui, sans-serif; }
body { background: #FFFFFF; color: #0F172A; display: flex; align-items: center; justify-content: center; }
.canvas { width: 1500px; height: 760px; padding: 26px 32px; background: #FFFFFF; display: flex; flex-direction: column; justify-content: space-between; }
.title { text-align: center; font-size: 21px; font-weight: 800; color: #1E3A8A; letter-spacing: 0.2px; }
.sub { text-align: center; font-size: 13px; color: #475569; margin-top: 4px; }
.mono { font-family: 'Cascadia Mono', Consolas, monospace; }
"""


def html_fig_1_1() -> str:
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .grid {{ display: grid; grid-template-columns: 1.05fr 54px 1.25fr 54px 1.05fr; align-items: center; flex: 1; margin-top: 16px; }}
    .col {{ display: flex; flex-direction: column; gap: 14px; height: 100%; justify-content: center; }}
    .box {{ border-radius: 10px; padding: 14px 16px; border: 1.5px solid #CBD5E1; background: #F8FAFC; }}
    .box h3 {{ font-size: 14px; font-weight: 800; margin-bottom: 6px; text-transform: uppercase; }}
    .box ul {{ margin-left: 16px; font-size: 12.5px; line-height: 1.48; color: #334155; }}
    .b-blue {{ border-color: #2563EB; background: #EFF6FF; }} .b-blue h3 {{ color: #1D4ED8; }}
    .b-purple {{ border-color: #7C3AED; background: #F5F3FF; }} .b-purple h3 {{ color: #6D28D9; }}
    .b-cyan {{ border-color: #0891B2; background: #ECFEFF; }} .b-cyan h3 {{ color: #0E7490; }}
    .b-amber {{ border-color: #D97706; background: #FFFBEB; }} .b-amber h3 {{ color: #B45309; }}
    .b-red {{ border-color: #DC2626; background: #FEF2F2; }} .b-red h3 {{ color: #B91C1C; }}
    .b-green {{ border-color: #00994C; background: #F0FDF4; }} .b-green h3 {{ color: #15803D; }}
    .arr {{ text-align: center; font-size: 28px; color: #1E3A8A; font-weight: 900; }}
    .foot {{ margin-top: 10px; background: #F1F5F9; border: 1px solid #CBD5E1; border-radius: 8px; padding: 10px 18px; display: flex; justify-content: space-between; font-size: 12.2px; color: #1E293B; font-weight: 600; }}
    </style></head><body><div class="canvas">
      <div>
        <div class="title">KHUNG NGHIÊN CỨU TỔNG THỂ VÀ CƠ CHẾ LAN TRUYỀN RỦI RO THANH KHOẢN BỐN TẦNG</div>
        <div class="sub">Kết nối cơ chế truyền dẫn Vĩ mô – Ngành – Vi cấu trúc (1m) với Hệ thống cảnh báo sớm KLR (1998) kiểm soát rò rỉ dữ liệu</div>
      </div>
      <div class="grid">
        <div class="col">
          <div class="box b-blue">
            <h3>Tầng 1: Bối cảnh Vĩ mô (1D, trễ T-1)</h3>
            <ul>
              <li>Tỷ giá <b>USD/VND</b>, chỉ số <b>DXY</b>, biến động <b>CBOE VIX</b></li>
              <li>Chu kỳ tài chính toàn cầu [24], nhân tố vĩ mô [7]</li>
              <li>Tác động xác suất đuôi giảm ngày T (tăng 2,74 lần)</li>
            </ul>
          </div>
          <div class="box b-purple">
            <h3>Tầng 2 &amp; Tầng 3: Thị trường &amp; 8 Ngành ICB (1D)</h3>
            <ul>
              <li>VN-Index, VN30, HNX, VN30F1M, E1VFVN30 (2023–2025)</li>
              <li><b>Absorption Ratio (PCA 60 phiên)</b> 8 ngành HOSE [19]</li>
              <li>Đo mức độ đồng pha suy yếu &amp; lan truyền hệ thống</li>
            </ul>
          </div>
        </div>
        <div class="arr">➜</div>
        <div class="col">
          <div class="box b-cyan">
            <h3>Tầng 4: Vi cấu trúc Liên phân khúc (1 phút)</h3>
            <ul>
              <li><b>Khám phá giá:</b> Basis (VN30F1M − VN30) &amp; Lệch ETF [14, 17]</li>
              <li><b>Dòng lệnh độc hại:</b> BVC Buy/Sell Vol &amp; VPIN 50 nến [10]</li>
              <li><b>Biến động nội phiên:</b> Garman–Klass &amp; Khóa sàn ±7% (H=L) [13]</li>
              <li><b>Thanh khoản:</b> Amihud &amp; Tỷ trọng Phái sinh / 8 CP cơ sở [4]</li>
            </ul>
          </div>
          <div class="box b-amber">
            <h3>Cơ chế Kiểm soát Rò rỉ Dữ liệu [22]</h3>
            <ul>
              <li>Phân vị cuốn chiếu thuần quá khứ (shift 1, cửa sổ 1.125 nến)</li>
              <li>Khóa trễ nghiêm ngặt <b>T-1</b> cho biến Vĩ mô &amp; Ngành (DQ-08)</li>
              <li>Chia nối tiếp: Hiệu chuẩn <b>E1</b> → Khóa cứng sang <b>E2, E3</b></li>
              <li>Cách ly hậu chấn <b>Embargo = 5 phiên</b> sau mỗi cú sốc</li>
            </ul>
          </div>
        </div>
        <div class="arr">➜</div>
        <div class="col">
          <div class="box b-red">
            <h3>Hệ thống Cảnh báo sớm KLR [15]</h3>
            <ul>
              <li>Trọng số <b>1/NSR</b> hiệu chuẩn thuần trên E1 (15/04/2024)</li>
              <li>Phân loại 3 mức: <b style="color:#15803D">GREEN</b> / <b style="color:#B45309">YELLOW</b> / <b style="color:#B91C1C">RED</b></li>
              <li>Kèm chuỗi giải trình nguyên nhân theo từng phút</li>
            </ul>
          </div>
          <div class="box b-green">
            <h3>Kiểm chứng &amp; Ứng dụng Phòng thủ</h3>
            <ul>
              <li><b>Ablation Study:</b> Baseline (VaR/Vol) vs M1 vs M2 [20]</li>
              <li><b>Độ nhạy tần suất:</b> Khung 1 phút vs 5 phút [26]</li>
              <li><b>Dashboard 4 trang:</b> Hỗ trợ QTRR tại CTCK &amp; NĐT phòng thủ</li>
            </ul>
          </div>
        </div>
      </div>
      <div class="foot">
        <span>Phạm vi pháp lý: 100% dữ liệu công khai hợp pháp dưới quản lý UBCKNN</span>
        <span>Hạ tầng nền: Local Data Lakehouse (Python + DuckDB + Parquet ZSTD)</span>
        <span>3 Cú sốc kiểm định: 15/04/2024 • 03/04/2025 • 20/10/2025</span>
      </div>
    </div></body></html>"""


def html_fig_1_2() -> str:
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .flow {{ display: grid; grid-template-columns: 1fr 36px 1fr 36px 1fr 36px 1fr; align-items: stretch; flex: 1; margin-top: 18px; gap: 2px; }}
    .stage {{ border-radius: 10px; border: 1.6px solid #CBD5E1; display: flex; flex-direction: column; overflow: hidden; background: #FFFFFF; }}
    .shdr {{ padding: 11px 12px; color: #FFFFFF; font-weight: 800; font-size: 13.5px; text-align: center; text-transform: uppercase; }}
    .sbody {{ padding: 14px; font-size: 12.2px; line-height: 1.5; color: #334155; display: flex; flex-direction: column; gap: 10px; flex: 1; }}
    .card {{ background: #F8FAFC; border: 1px solid #E2E8F0; border-radius: 7px; padding: 9px 10px; }}
    .card b {{ color: #0F172A; display: block; margin-bottom: 3px; font-size: 12.5px; }}
    .arr {{ display: flex; align-items: center; justify-content: center; font-size: 24px; color: #1E3A8A; font-weight: 900; }}
    .gov {{ margin-top: 14px; background: #EFF6FF; border: 1.5px solid #93C5FD; border-radius: 8px; padding: 11px 18px; display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; font-size: 12px; }}
    .gitem b {{ color: #1E3A8A; display: block; margin-bottom: 2px; }}
    </style></head><body><div class="canvas">
      <div>
        <div class="title">KIẾN TRÚC KHÁI NIỆM MEDALLION LAKEHOUSE BA TẦNG VÀ KIỂM SOÁT CHẤT LƯỢNG DỮ LIỆU</div>
        <div class="sub">Ứng dụng Armbrust et al. [5], Kimball &amp; Ross [18], Raasveldt &amp; Mühleisen [23] và DAMA-DMBOK [9]</div>
      </div>
      <div class="flow">
        <div class="stage">
          <div class="shdr" style="background:#334155;">1. Tầng Dữ liệu Thô (Raw)</div>
          <div class="sbody">
            <div class="card"><b>4 Nguồn công khai</b>VCI (1m &amp; 8 Ngành), DNSE (1D &amp; đối soát 1m), VNDirect (bổ khuyết 1D), Yahoo Finance (Vĩ mô).</div>
            <div class="card"><b>Đóng băng bất biến</b>61 tệp JSON nguyên bản lưu tại <span class="mono">data/raw/</span> phục vụ chạy lại ngoại tuyến.</div>
            <div class="card"><b>Xác thực SHA-256</b>Ghi nhận mã băm, URL nguồn và ngày tải vào <span class="mono">etl_manifest</span>.</div>
          </div>
        </div>
        <div class="arr">➜</div>
        <div class="stage">
          <div class="shdr" style="background:#1D4ED8;">2. Chuẩn hóa &amp; Quarantine</div>
          <div class="sbody">
            <div class="card"><b>Chuẩn hóa đa nguồn</b>Đồng nhất VND (DNSE ×1.000), múi giờ UTC+7, phân khung phiên ATO/Sáng/Chiều/ATC.</div>
            <div class="card"><b>6 chiều DAMA-DMBOK</b>Kiểm tra tự động DQ-01..DQ-05; tách 41 dòng lỗi sang <span class="mono">data/quarantine/</span> kèm mã lỗi.</div>
            <div class="card"><b>Ghi nguyên tử &amp; Lũy đẳng</b>Tệp tạm + <span class="mono">os.replace</span>; chạy lại incremental bỏ qua 60/60 tệp (delta = 0).</div>
          </div>
        </div>
        <div class="arr">➜</div>
        <div class="stage">
          <div class="shdr" style="background:#0891B2;">3. Kho Phân tích (Data Mart)</div>
          <div class="sbody">
            <div class="card"><b>Star Schema 8 bảng</b>4 bảng Chiều (Dim) + 4 bảng Sự kiện (Fact) chuẩn nén Parquet ZSTD (28,1 MB).</div>
            <div class="card"><b>Bổ khuyết &amp; Đối soát</b>Coalesce DNSE + VNDirect khôi phục phiên VN30 03/04/2025; log 9 cặp DQ-07.</div>
            <div class="card"><b>Động cơ DuckDB OLAP</b>Xử lý hướng cột vector hóa, nhanh hơn 24,6x–119,1x so với Pandas + CSV.</div>
          </div>
        </div>
        <div class="arr">➜</div>
        <div class="stage">
          <div class="shdr" style="background:#00994C;">4. Phân tích &amp; Trình diễn</div>
          <div class="sbody">
            <div class="card"><b>Cảnh báo sớm KLR</b>Sinh <span class="mono">mart_ews_1m</span> (42.383 phút), kiểm chứng bắt buộc DQ-08 = 0 vi phạm.</div>
            <div class="card"><b>Kiểm định định lượng</b>Ablation Study (Baseline/M1/M2), Mann–Whitney U, Kruskal–Wallis, độ nhạy 1m vs 5m.</div>
            <div class="card"><b>Power BI &amp; Kiểm toán</b>Kết nối trực tiếp Parquet + 40+ DAX; khóa SHA-256 36 tệp Mốc FREEZE.</div>
          </div>
        </div>
      </div>
      <div class="gov">
        <div class="gitem"><b>Bảo toàn số dòng</b>535.969 thô = 535.928 sạch + 41 cách ly (lệch 0)</div>
        <div class="gitem"><b>Kiểm thử tự động</b>18/18 ca pytest PASS (tiêm lỗi &amp; hồi quy)</div>
        <div class="gitem"><b>Khôi phục Rollback</b>Phục hồi Staging theo ngày từ etl_manifest</div>
        <div class="gitem"><b>Khả năng mở rộng</b>Đạt 4,35M dòng / 0,21s / 45,5 MB RAM</div>
      </div>
    </div></body></html>"""


def html_fig_2_2() -> str:
    return f"""<!DOCTYPE html><html lang="vi"><head><meta charset="UTF-8"><style>{COMMON_CSS}
    .erd {{ display: grid; grid-template-columns: 1fr 1.15fr 1fr; gap: 22px; flex: 1; margin-top: 16px; align-items: center; }}
    .col {{ display: flex; flex-direction: column; gap: 14px; }}
    .tbl {{ border-radius: 8px; overflow: hidden; border: 1.5px solid #CBD5E1; background: #FFFFFF; box-shadow: 0 2px 6px rgba(15,23,42,0.05); }}
    .th {{ padding: 7px 12px; font-weight: 800; font-size: 12.5px; color: #FFFFFF; display: flex; justify-content: space-between; }}
    .th.dim {{ background: #1E3A8A; }}
    .th.fact {{ background: #0891B2; }}
    .th.ews {{ background: #DC2626; }}
    .tb {{ padding: 8px 12px; font-size: 11.4px; line-height: 1.48; color: #1E293B; }}
    .pk {{ color: #B45309; font-weight: 800; }}
    .fk {{ color: #1D4ED8; font-weight: 700; }}
    .rel-box {{ background: #F8FAFC; border: 1.5px dashed #94A3B8; border-radius: 8px; padding: 10px 14px; font-size: 11.8px; color: #334155; }}
    .rel-box b {{ color: #0F172A; }}
    </style></head><body><div class="canvas">
      <div>
        <div class="title">LƯỢC ĐỒ HÌNH SAO (STAR SCHEMA ERD) — 4 BẢNG CHIỀU VÀ 4 BẢNG SỰ KIỆN PARQUET</div>
        <div class="sub">Quan hệ một–nhiều (1:*) một chiều từ Dimension sang Fact — Kiểm chứng không nhân bản dòng (0 fan-out) trong DuckDB &amp; Power BI</div>
      </div>
      <div class="erd">
        <div class="col">
          <div class="tbl">
            <div class="th dim"><span>dim_date</span><span class="mono">1.096 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> trade_date (DATE)<br>year, month, quarter<br>day_of_week, is_trading_day</div>
          </div>
          <div class="tbl">
            <div class="th dim"><span>dim_symbol</span><span class="mono">18 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> symbol (VARCHAR)<br><span class="fk">FK</span> sector_index<br>exchange, segment, asset_group, unit_type</div>
          </div>
          <div class="tbl">
            <div class="th dim"><span>dim_sector_icb</span><span class="mono">8 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> sector_index (VNFIN..VNHEAL)<br>sector_name_vi, sector_name_en, risk_style</div>
          </div>
          <div class="tbl">
            <div class="th dim"><span>dim_event_phase</span><span class="mono">3 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> event_id (E1, E2, E3)<br>shock_date, start_date, end_date, embargo_end_date</div>
          </div>
        </div>

        <div class="col">
          <div class="tbl">
            <div class="th fact"><span>mart_macro_market_1d</span><span class="mono">7.270 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> (<span class="fk">trade_date</span>, <span class="fk">symbol</span>)<br>source (DNSE + VNDirect fallback), close_val<br>log_return_1d, rolling_vol_20d, rolling_zscore_60d<br>vol_ratio_ma20, is_macro_stress</div>
          </div>
          <div class="tbl">
            <div class="th fact"><span>mart_sector_1d</span><span class="mono">5.976 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> (<span class="fk">trade_date</span>, <span class="fk">sector_index</span>)<br>close_val, log_return_1d, rolling_vol_20d<br>absorption_ratio_60d (PCA), ar_delta_zscore<br>sectors_down_gt2pct, sector_mean_return_1d</div>
          </div>
          <div class="tbl">
            <div class="th fact"><span>mart_microstructure_1m</span><span class="mono">434.755 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> (bucket_1m, <span class="fk">symbol</span>) | <span class="fk">FK</span> trade_date, event_id<br>session_slot, OHLCV, trading_value_vnd, log_return_1m<br>basis_pts, basis_bps, etf_spread_bps, deriv_spot_vol_ratio<br>bvc_buy_vol, bvc_sell_vol, vpin_rolling, gk_vol, amihud, is_zero_range</div>
          </div>
        </div>

        <div class="col">
          <div class="tbl">
            <div class="th ews"><span>mart_ews_1m (Bảng Đầu ra EWS)</span><span class="mono">42.383 dòng</span></div>
            <div class="tb mono"><span class="pk">PK</span> bucket_1m | <span class="fk">FK</span> trade_date, event_id<br>macro_lag_date (&lt; trade_date — DQ-08)<br>sector_lag_date (&lt; trade_date — DQ-08)<br>vn30_close, vn30_ret_from_prev_close_pct<br>score_baseline, score_m1_micro, score_m2_4layer<br>alert_level (GREEN / YELLOW / RED)<br>trigger_reason (giải trình hộp trắng)<br>is_acute_stress_bar, is_stress_target, is_embargo_window</div>
          </div>
          <div class="rel-box">
            <b>Quy tắc toàn vẹn quan hệ (Power BI Model View):</b><br>
            • 9 quan hệ <b>1:*</b> (Single direction) từ 4 bảng Dim → 4 bảng Fact.<br>
            • <b>dim_date[trade_date]</b> nối tới cả 4 bảng Fact (không nối <i>macro_lag_date</i> để tránh vòng lặp).<br>
            • <b>dim_event_phase[event_id]</b> nối tới <i>mart_microstructure_1m</i> &amp; <i>mart_ews_1m</i>.<br>
            • Kiểm chứng DuckDB: <span class="mono">COUNT(Fact JOIN Dims) = COUNT(Fact)</span> (0 fan-out).
          </div>
        </div>
      </div>
    </div></body></html>"""


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    browser = _find_browser()
    items = [
        ("Hinh_1_1_Khung_Nghien_Cuu_4_Tang.png", html_fig_1_1()),
        ("Hinh_1_2_Khai_Niem_Lakehouse_DQ.png", html_fig_1_2()),
        ("Hinh_2_2_Star_Schema_ERD_8_Bang.png", html_fig_2_2()),
    ]
    tmp_dir = Path(tempfile.mkdtemp(prefix="vnstock_diag_"))
    try:
        for i, (fname, content) in enumerate(items):
            hp = tmp_dir / f"d_{i}.html"
            hp.write_text(content, encoding="utf-8")
            out_png = OUT_DIR / fname
            cmd = [
                str(browser), "--headless=new", "--disable-gpu", "--hide-scrollbars",
                f"--user-data-dir={(tmp_dir / f'p_{i}').resolve()}",
                "--window-size=1500,760", "--force-device-scale-factor=1.5",
                f"--screenshot={out_png.resolve()}", hp.resolve().as_uri(),
            ]
            res = subprocess.run(cmd, capture_output=True, text=True, timeout=45)
            if res.returncode != 0 or not out_png.exists():
                raise RuntimeError(f"Lỗi xuất {fname}: {res.stderr[:200]}")
            print(f"  ✓ {fname} ({out_png.stat().st_size/1024:.1f} KB)")
    finally:
        shutil.rmtree(tmp_dir, ignore_errors=True)


if __name__ == "__main__":
    main()
