"""
build_kltn_full_draft.py - Sinh bản thảo Toàn văn Khóa luận Tốt nghiệp (.docx) chuẩn định dạng
Học viện Chính sách và Phát triển (4. FORMAT KLTN.docx) & đồng bộ 100% số liệu Mốc FREEZE Tuần 5.

Đầu ra:
  05. Benchmark và Báo cáo/06. Tuần 6-7 - Toàn văn và Slide bảo vệ/
    KLTN_Nguyen_Huu_Dang_7143112084_FULL_DRAFT.docx
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import List, Optional

# Regex nhận diện trích dẫn số [1], [2, 3], [4, 10, 15, 22, 26], [4]–[26]
# Không khớp khoảng toán học [0, 1], [-1, +1], [-5, +5] (vì trích dẫn luôn bắt đầu bằng chữ số 1–9)
_CITATION_RE = re.compile(
    r"(?P<sp> ?)(?P<cite>\[[1-9]\d*(?:\s*,\s*[1-9]\d*)*\](?:[–-]\[[1-9]\d*\])?)"
)
# Regex nhận diện biến toán học có chỉ số dưới/trên nội dòng (VD: r_t, C_{t−1}, V_t^S, P_{VN30F1M,t}, NSR_i)
# Tuyệt đối không khớp tên tệp/bảng snake_case (mart_ews_1m, etl_manifest, trade_date...)
_INLINE_MATH_RE = re.compile(
    r"(?P<sym>[A-Za-zΑ-Ωα-ω]+)_(?:\{(?P<sub_b>[^}]+)\}|(?P<sub_s>[tij]))(?:\^(?P<sup_s>[A-Z]))?(?![A-Za-z0-9_])"
)
_COMBINED_TOKEN_RE = re.compile(
    r"(?P<sp> ?)(?P<cite>\[[1-9]\d*(?:\s*,\s*[1-9]\d*)*\](?:[–-]\[[1-9]\d*\])?)"
    r"|(?P<sym>[A-Za-zΑ-Ωα-ω]+)_(?:\{(?P<sub_b>[^}]+)\}|(?P<sub_s>[tij]))(?:\^(?P<sup_s>[A-Z]))?(?![A-Za-z0-9_])"
)

import docx
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

_URL_RE = re.compile(r"https?://[^\s<>]+")

MATH_NS = "http://schemas.openxmlformats.org/officeDocument/2006/math"
W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def _xml_esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def m_r(text: str, italic: bool = True) -> str:
    """Tạo một phần tử ký hiệu toán học OMML (Cambria Math)."""
    sty = "" if italic else '<m:rPr><m:nor/></m:rPr>'
    return (
        f'<m:r>{sty}'
        f'<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/>'
        f'<w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'
        f'<m:t xml:space="preserve">{_xml_esc(text)}</m:t></m:r>'
    )


def m_sub(base: str, sub: str) -> str:
    return f'<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>'


def m_sup(base: str, sup: str) -> str:
    return f'<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>'


def m_subsup(base: str, sub: str, sup: str) -> str:
    return f'<m:sSubSup><m:e>{base}</m:e><m:sub>{sub}</m:sub><m:sup>{sup}</m:sup></m:sSubSup>'


def m_frac(num: str, den: str) -> str:
    return f'<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>'


def m_rad(expr: str) -> str:
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{expr}</m:e></m:rad>'


def m_delim(expr: str, beg: str = "(", end: str = ")") -> str:
    return (
        f'<m:d><m:dPr><m:begChr m:val="{_xml_esc(beg)}"/><m:endChr m:val="{_xml_esc(end)}"/></m:dPr>'
        f'<m:e>{expr}</m:e></m:d>'
    )


def m_nary(op: str, sub: str, sup: str, expr: str) -> str:
    sup_hide = '<m:supHide m:val="1"/>' if not sup else ''
    return (
        f'<m:nary><m:naryPr><m:chr m:val="{_xml_esc(op)}"/><m:limLoc m:val="undOvr"/>{sup_hide}</m:naryPr>'
        f'<m:sub>{sub}</m:sub><m:sup>{sup}</m:sup><m:e>{expr}</m:e></m:nary>'
    )

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from thesis_content_part1 import ABBREVIATIONS, add_chapter1, add_chapter2, add_opening
from thesis_content_part2 import add_chapter3, add_chapter4, add_conclusion_refs_appendices


def _set_font(
    run,
    size_pt: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    color: Optional[RGBColor] = None,
    name: str = "Times New Roman",
    superscript: bool = False,
    subscript: bool = False,
) -> None:
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.find(qn("w:rFonts"))
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    rfonts.set(qn("w:ascii"), name)
    rfonts.set(qn("w:hAnsi"), name)
    rfonts.set(qn("w:cs"), name)
    rfonts.set(qn("w:eastAsia"), name)
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.superscript = superscript
    run.font.subscript = subscript
    if color is not None:
        run.font.color.rgb = color


def _add_external_hyperlink(
    p,
    url: str,
    display_text: str,
    size_pt: float = 12.0,
    name: str = "Times New Roman",
) -> None:
    """Chèn liên kết web ngoài thực thụ (<w:hyperlink r:id=...>) mở trực tiếp trình duyệt khi bấm."""
    r_id = p.part.relate_to(url, RT.HYPERLINK, is_external=True)
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("r:id"), r_id)
    hl.set(qn("w:history"), "1")
    hl.set(qn("w:tooltip"), f"Nhấn Ctrl+Click để mở trang web: {url}")

    r_el = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)
    rPr.append(rFonts)
    col_el = OxmlElement("w:color")
    col_el.set(qn("w:val"), "0563C1")
    rPr.append(col_el)
    u_el = OxmlElement("w:u")
    u_el.set(qn("w:val"), "single")
    rPr.append(u_el)
    sz_half = str(int(round(size_pt * 2)))
    sz_el = OxmlElement("w:sz")
    sz_el.set(qn("w:val"), sz_half)
    rPr.append(sz_el)
    szCs_el = OxmlElement("w:szCs")
    szCs_el.set(qn("w:val"), sz_half)
    rPr.append(szCs_el)
    r_el.append(rPr)

    t_el = OxmlElement("w:t")
    t_el.set(qn("xml:space"), "preserve")
    t_el.text = display_text
    r_el.append(t_el)
    hl.append(r_el)
    p._p.append(hl)


def _add_internal_hyperlink(
    p,
    anchor: str,
    text: str,
    size_pt: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    color: Optional[RGBColor] = None,
    name: str = "Times New Roman",
    superscript: bool = True,
    tooltip: str = "",
) -> None:
    """Chèn liên kết nội bộ trong Word (<w:hyperlink w:anchor=...>) giữ nguyên màu đen, không gạch chân, ký tự trên."""
    hex_col = f"{color[0]:02X}{color[1]:02X}{color[2]:02X}" if color is not None else "000000"
    sz_half = str(int(round(size_pt * 2)))
    hl = OxmlElement("w:hyperlink")
    hl.set(qn("w:anchor"), anchor)
    hl.set(qn("w:history"), "1")
    if tooltip:
        hl.set(qn("w:tooltip"), tooltip)

    r_el = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), name)
    rPr.append(rFonts)
    if bold:
        rPr.append(OxmlElement("w:b"))
    if italic:
        rPr.append(OxmlElement("w:i"))
    col_el = OxmlElement("w:color")
    col_el.set(qn("w:val"), hex_col)
    rPr.append(col_el)
    u_el = OxmlElement("w:u")
    u_el.set(qn("w:val"), "none")
    rPr.append(u_el)
    sz_el = OxmlElement("w:sz")
    sz_el.set(qn("w:val"), sz_half)
    rPr.append(sz_el)
    szCs_el = OxmlElement("w:szCs")
    szCs_el.set(qn("w:val"), sz_half)
    rPr.append(szCs_el)
    if superscript:
        va = OxmlElement("w:vertAlign")
        va.set(qn("w:val"), "superscript")
        rPr.append(va)
    r_el.append(rPr)

    t_el = OxmlElement("w:t")
    t_el.set(qn("xml:space"), "preserve")
    t_el.text = text
    r_el.append(t_el)
    hl.append(r_el)
    p._p.append(hl)


def _add_clickable_citation(
    p,
    cite_str: str,
    size_pt: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    color: Optional[RGBColor] = None,
    name: str = "Times New Roman",
) -> None:
    """Chèn trích dẫn ký tự trên có liên kết nội bộ nhảy trực tiếp tới bookmark ref_N trong TÀI LIỆU THAM KHẢO."""
    # Trường hợp đơn giản [1] -> toàn bộ [1] là 1 vùng bấm
    m_single = re.fullmatch(r"\[(\d+)\]", cite_str)
    if m_single:
        num = m_single.group(1)
        _add_internal_hyperlink(
            p, f"ref_{num}", cite_str, size_pt=size_pt, bold=bold, italic=italic,
            color=color, name=name, superscript=True,
            tooltip=f"Nhấn Ctrl+Click để đi tới Tài liệu tham khảo [{num}]",
        )
        return

    # Trường hợp khoảng [4]–[26] -> [4] nối ref_4, dấu gạch, [26] nối ref_26
    m_range = re.fullmatch(r"(\[(\d+)\])([–-])(\[(\d+)\])", cite_str)
    if m_range:
        _add_internal_hyperlink(
            p, f"ref_{m_range.group(2)}", m_range.group(1), size_pt=size_pt, bold=bold, italic=italic,
            color=color, name=name, superscript=True,
            tooltip=f"Nhấn Ctrl+Click để đi tới Tài liệu tham khảo [{m_range.group(2)}]",
        )
        r_dash = p.add_run(m_range.group(3))
        _set_font(r_dash, size_pt=size_pt, bold=bold, italic=italic, color=color, name=name, superscript=True)
        _add_internal_hyperlink(
            p, f"ref_{m_range.group(5)}", m_range.group(4), size_pt=size_pt, bold=bold, italic=italic,
            color=color, name=name, superscript=True,
            tooltip=f"Nhấn Ctrl+Click để đi tới Tài liệu tham khảo [{m_range.group(5)}]",
        )
        return

    # Trường hợp nhiều tài liệu [2, 3] hoặc [4, 10, 15, 22, 26] -> mỗi số là 1 liên kết riêng tới ref_N
    pos = 0
    for nm in re.finditer(r"\d+", cite_str):
        if nm.start() > pos:
            r_sep = p.add_run(cite_str[pos:nm.start()])
            _set_font(r_sep, size_pt=size_pt, bold=bold, italic=italic, color=color, name=name, superscript=True)
        num = nm.group(0)
        _add_internal_hyperlink(
            p, f"ref_{num}", num, size_pt=size_pt, bold=bold, italic=italic,
            color=color, name=name, superscript=True,
            tooltip=f"Nhấn Ctrl+Click để đi tới Tài liệu tham khảo [{num}]",
        )
        pos = nm.end()
    if pos < len(cite_str):
        r_end = p.add_run(cite_str[pos:])
        _set_font(r_end, size_pt=size_pt, bold=bold, italic=italic, color=color, name=name, superscript=True)


def _add_text_with_sup_cites(
    p,
    text: str,
    size_pt: float = 13.0,
    bold: bool = False,
    italic: bool = False,
    color: Optional[RGBColor] = None,
    name: str = "Times New Roman",
) -> None:
    """Chèn văn bản, tự động định dạng trích dẫn số thành ký tự trên có liên kết nhảy tới TLTK và biến toán học thành chỉ số dưới/trên."""
    pos = 0
    for m in _COMBINED_TOKEN_RE.finditer(text):
        start, end = m.span()
        if start > pos:
            r_txt = p.add_run(text[pos:start])
            _set_font(r_txt, size_pt=size_pt, bold=bold, italic=italic, color=color, name=name)
        if m.group("cite"):
            _add_clickable_citation(p, m.group("cite"), size_pt=size_pt, bold=bold, italic=italic, color=color, name=name)
        else:
            sym = m.group("sym")
            sub = m.group("sub_b") or m.group("sub_s")
            sup = m.group("sup_s")
            r_sym = p.add_run(sym)
            _set_font(r_sym, size_pt=size_pt, bold=bold, italic=True, color=color, name=name)
            r_sub = p.add_run(sub)
            _set_font(r_sub, size_pt=size_pt, bold=bold, italic=True, color=color, name=name, subscript=True)
            if sup:
                r_sup = p.add_run(sup)
                _set_font(r_sup, size_pt=size_pt, bold=bold, italic=False, color=color, name=name, superscript=True)
        pos = end
    if pos < len(text) or pos == 0:
        r_tail = p.add_run(text[pos:])
        _set_font(r_tail, size_pt=size_pt, bold=bold, italic=italic, color=color, name=name)


def _set_cell_shading(cell, hex_color: str) -> None:
    shading = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
    cell._tc.get_or_add_tcPr().append(shading)


def _set_cell_margins(cell, top=60, bottom=60, left=90, right=90) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement("w:tcMar")
    for m, val in [("top", top), ("bottom", bottom), ("left", left), ("right", right)]:
        node = OxmlElement(f"w:{m}")
        node.set(qn("w:w"), str(val))
        node.set(qn("w:type"), "dxa")
        tcMar.append(node)
    tcPr.append(tcMar)


def _set_table_borders(table, color: str = "000000") -> None:
    tblPr = table._tbl.tblPr
    borders = parse_xml(
        f'<w:tblBorders {nsdecls("w")}>'
        f'<w:top w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:bottom w:val="single" w:sz="6" w:space="0" w:color="{color}"/>'
        f'<w:insideH w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:left w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:right w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'<w:insideV w:val="single" w:sz="4" w:space="0" w:color="{color}"/>'
        f'</w:tblBorders>'
    )
    tblPr.append(borders)


def _clear_header_footer(section) -> None:
    section.footer.is_linked_to_previous = False
    section.header.is_linked_to_previous = False
    for p in section.header.paragraphs:
        p.text = ""
    for p in section.footer.paragraphs:
        p.text = ""


def _attach_section_break_cleanly(doc: docx.Document) -> None:
    """Gắn sectPr của section mới trực tiếp lên đoạn cuối cùng trước đó để không sinh trang trắng."""
    body_el = doc._body._body
    p_els = [c for c in body_el if c.tag.endswith("}p")]
    if len(p_els) >= 2 and not "".join(p_els[-1].itertext()).strip():
        last_pPr = p_els[-1].find(qn("w:pPr"))
        sectPr = last_pPr.find(qn("w:sectPr")) if last_pPr is not None else None
        if sectPr is not None:
            prev_pPr = p_els[-2].get_or_add_pPr()
            prev_pPr.append(sectPr)
            body_el.remove(p_els[-1])


def _add_page_number_footer(section, fmt: str = "decimal", start_at: Optional[int] = None) -> None:
    section.footer.is_linked_to_previous = False
    section.header.is_linked_to_previous = False
    # Xóa sạch header (theo quy định 4. FORMAT KLTN.docx: không dùng Header ghi tên SV/đề tài)
    for p in section.header.paragraphs:
        p.text = ""
    footer_p = section.footer.paragraphs[0]
    footer_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    footer_p.text = ""
    run = footer_p.add_run()
    _set_font(run, size_pt=12.0)

    fld1 = OxmlElement("w:fldChar")
    fld1.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText")
    instr.set(qn("xml:space"), "preserve")
    instr.text = " PAGE "
    fld2 = OxmlElement("w:fldChar")
    fld2.set(qn("w:fldCharType"), "separate")
    fld3 = OxmlElement("w:fldChar")
    fld3.set(qn("w:fldCharType"), "end")
    run._r.extend([fld1, instr, fld2, fld3])

    sectPr = section._sectPr
    pgNumType = sectPr.find(qn("w:pgNumType"))
    if pgNumType is None:
        pgNumType = OxmlElement("w:pgNumType")
        sectPr.append(pgNumType)
    pgNumType.set(qn("w:fmt"), fmt)
    if start_at is not None:
        pgNumType.set(qn("w:start"), str(start_at))


def _add_cover_border(section) -> None:
    sectPr = section._sectPr
    pgBorders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        f'<w:bottom w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        f'<w:left w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        f'<w:right w:val="double" w:sz="12" w:space="24" w:color="000000"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(pgBorders)


def _remove_page_border(section) -> None:
    sectPr = section._sectPr
    existing = sectPr.find(qn("w:pgBorders"))
    if existing is not None:
        sectPr.remove(existing)
    # Đặt rõ không viền để không kế thừa viền bìa từ section trước
    none_borders = parse_xml(
        f'<w:pgBorders {nsdecls("w")} w:offsetFrom="page">'
        f'<w:top w:val="none"/><w:bottom w:val="none"/>'
        f'<w:left w:val="none"/><w:right w:val="none"/>'
        f'</w:pgBorders>'
    )
    sectPr.append(none_borders)


def _configure_a4_margins(section) -> None:
    section.page_width = Cm(21.0)
    section.page_height = Cm(29.7)
    section.left_margin = Cm(3.0)
    section.right_margin = Cm(2.5)
    section.top_margin = Cm(2.5)
    section.bottom_margin = Cm(2.5)


def _enable_update_fields_on_open(doc: docx.Document) -> None:
    settings = doc.settings.element
    upd = OxmlElement("w:updateFields")
    upd.set(qn("w:val"), "true")
    settings.append(upd)


class ThesisBuilder:
    def __init__(self) -> None:
        self.doc = docx.Document()
        self.tables_catalog: List[str] = []
        self.figures_catalog: List[str] = []
        self._init_styles()
        _enable_update_fields_on_open(self.doc)

    def _init_styles(self) -> None:
        _configure_a4_margins(self.doc.sections[0])
        normal = self.doc.styles["Normal"]
        normal.font.name = "Times New Roman"
        normal.font.size = Pt(13)
        normal.paragraph_format.line_spacing = 1.5
        normal.paragraph_format.space_after = Pt(6)
        normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

        for level, (sz, bold, italic, sp_b, sp_a) in {
            "Heading 1": (14, True, False, 12, 8),
            "Heading 2": (13, True, False, 10, 6),
            "Heading 3": (13, True, True, 8, 4),
        }.items():
            st = self.doc.styles[level]
            st.font.name = "Times New Roman"
            st.font.size = Pt(sz)
            st.font.bold = bold
            st.font.italic = italic
            st.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            st.paragraph_format.space_before = Pt(sp_b)
            st.paragraph_format.space_after = Pt(sp_a)
            st.paragraph_format.line_spacing = 1.3
            st.paragraph_format.keep_with_next = True

        # Tạo style CaptionBang và CaptionHinh (đồng bộ chuẩn ban nhap khoa luan.docx
        # để Word tạo tự động Danh sách bảng và Danh sách hình có dấu chấm dẫn và số trang)
        for st_name, sz in [("CaptionBang", 12.0), ("CaptionHinh", 11.5)]:
            if st_name not in self.doc.styles:
                cst = self.doc.styles.add_style(st_name, WD_STYLE_TYPE.PARAGRAPH)
            else:
                cst = self.doc.styles[st_name]
            cst.base_style = self.doc.styles["Normal"]
            cst.font.name = "Times New Roman"
            cst.font.size = Pt(sz)
            cst.font.bold = True
            cst.font.color.rgb = RGBColor(0x00, 0x00, 0x00)
            cst.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
            cst.paragraph_format.line_spacing = 1.25
            cst.paragraph_format.keep_with_next = True

        # Chuẩn hóa font Times New Roman cho các style TOC 1 / TOC 2 / TOC 3 khi Word cập nhật tự động
        for toc_name, sz, bold, sp_b, sp_a in [
            ("TOC 1", 11.5, False, 1.5, 1.5),
            ("TOC 2", 11.5, False, 1.0, 1.5),
            ("TOC 3", 11.0, False, 1.0, 1.0),
        ]:
            if toc_name in self.doc.styles:
                tst = self.doc.styles[toc_name]
                tst.font.name = "Times New Roman"
                tst.font.size = Pt(sz)
                tst.font.bold = bold
                tst.paragraph_format.line_spacing = 1.15
                tst.paragraph_format.space_before = Pt(sp_b)
                tst.paragraph_format.space_after = Pt(sp_a)

    def add_cover_page(self) -> None:
        """Trang bìa chuẩn hóa đồng bộ theo bản gốc ban nhap khoa luan.docx."""
        sec0 = self.doc.sections[0]
        _add_cover_border(sec0)

        def _c(text: str, sz: float, bold: bool = True, italic: bool = False, sp_b: float = 0, sp_a: float = 4, color: Optional[RGBColor] = None) -> None:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(sp_b)
            p.paragraph_format.space_after = Pt(sp_a)
            p.paragraph_format.line_spacing = 1.35
            r = p.add_run(text)
            _set_font(r, size_pt=sz, bold=bold, italic=italic, color=color)

        _c("BỘ TÀI CHÍNH", 14, True, sp_b=10, sp_a=4)
        _c("HỌC VIỆN CHÍNH SÁCH VÀ PHÁT TRIỂN", 14, True, sp_a=4)
        _c("KHOA KINH TẾ SỐ", 14, True, sp_a=42)

        _c("KHÓA LUẬN TỐT NGHIỆP", 22, True, sp_a=10)
        _c("CHUYÊN NGÀNH PHÂN TÍCH DỮ LIỆU TRONG KINH TẾ VÀ KINH DOANH", 13, True, sp_a=38)

        _c(
            "HỆ THỐNG DỮ LIỆU ĐA PHÂN KHÚC VÀ\n"
            "CẢNH BÁO SỚM RỦI RO THANH KHOẢN\n"
            "TRÊN THỊ TRƯỜNG CHỨNG KHOÁN VIỆT NAM",
            16, True, sp_a=48,
        )

        # Thông tin sinh viên căn giữa từng dòng theo đúng bản gốc
        for label, value in [
            ("Sinh viên: ", "Nguyễn Hữu Đăng"),
            ("Mã sinh viên: ", "7143112084"),
            ("Lớp: ", "PTDL14"),
            ("Giảng viên hướng dẫn: ", "ThS. Nguyễn Sĩ Thiệu"),
        ]:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(4)
            p.paragraph_format.line_spacing = 1.4
            r1 = p.add_run(label)
            _set_font(r1, size_pt=13.5, bold=False)
            r2 = p.add_run(value)
            _set_font(r2, size_pt=13.5, bold=True)

        _c("Hà Nội, năm 2026", 13.5, True, sp_b=72, sp_a=0)

    def start_front_matter(self) -> None:
        # Section 1: Lời cam đoan & Lời cảm ơn — KHÔNG đánh số trang ở chân trang (theo chuẩn Phạm Ngọc Mai & Nguyễn Như Chiến)
        sec1 = self.doc.add_section(WD_SECTION.NEW_PAGE)
        _configure_a4_margins(sec1)
        _remove_page_border(sec1)
        _clear_header_footer(sec1)
        _attach_section_break_cleanly(self.doc)

        def _front_title(title_text: str, page_break: bool = False) -> None:
            p = self.doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.space_before = Pt(12)
            p.paragraph_format.space_after = Pt(10)
            p.paragraph_format.keep_with_next = True
            if page_break:
                p.paragraph_format.page_break_before = True
            r = p.add_run(title_text)
            _set_font(r, size_pt=14, bold=True, color=RGBColor(0x00, 0x00, 0x00))

        # Lời cam đoan (không đánh số trang)
        _front_title("LỜI CAM ĐOAN", page_break=False)
        self.add_p(
            "Tôi xin cam đoan khóa luận tốt nghiệp với đề tài “Hệ thống Dữ liệu Đa phân khúc và Cảnh báo sớm Rủi ro "
            "Thanh khoản trên Thị trường Chứng khoán Việt Nam” là công trình nghiên cứu độc lập của bản thân dưới sự "
            "hướng dẫn khoa học trực tiếp của ThS. Nguyễn Sĩ Thiệu."
        )
        self.add_p(
            "Toàn bộ dữ liệu sử dụng trong khóa luận được thu thập từ các nguồn công khai hợp pháp và đóng băng kèm "
            "mã băm SHA-256; các mã nguồn, kiểm thử tự động, thực nghiệm đo lường hiệu năng và phân tích định lượng "
            "đều do tác giả thực hiện trung thực, không sao chép và không chỉnh sửa sai lệch số liệu. Mọi công trình "
            "lý thuyết, tài liệu tham khảo và công cụ mã nguồn mở sử dụng đều đã được trích dẫn đầy đủ theo quy định."
        )
        self._add_signature_block()

        # Lời cảm ơn (không đánh số trang)
        _front_title("LỜI CẢM ƠN", page_break=True)
        self.add_p(
            "Tôi xin bày tỏ lòng biết ơn sâu sắc tới Ban Giám đốc Học viện Chính sách và Phát triển cùng toàn thể quý "
            "thầy cô Khoa Kinh tế số đã tận tâm giảng dạy, trang bị nền tảng kiến thức vững chắc về Phân tích dữ liệu "
            "trong Kinh tế và Kinh doanh trong suốt bốn năm học."
        )
        self.add_p(
            "Tôi xin gửi lời cảm ơn chân thành nhất đến ThS. Nguyễn Sĩ Thiệu, giảng viên hướng dẫn trực tiếp, người đã "
            "định hướng khoa học rõ ràng, góp ý chặt chẽ từ khâu xác lập phạm vi pháp lý, chuẩn hóa kiến trúc dữ liệu "
            "bốn tầng, thiết kế quy trình kiểm soát rò rỉ dữ liệu đến việc hoàn thiện bản thảo khóa luận."
        )
        self.add_p(
            "Cuối cùng, tôi xin cảm ơn gia đình và bạn bè đã luôn động viên, tạo điều kiện tốt nhất để tôi hoàn thành "
            "khóa luận này. Mặc dù đã nỗ lực hết sức, bản thảo khó tránh khỏi những hạn chế nhất định; tôi rất mong nhận "
            "được các ý kiến đóng góp quý báu từ Hội đồng và quý thầy cô."
        )
        self._add_signature_block()

        # Section 2: BẮT ĐẦU ĐÁNH SỐ TRANG TỪ PHẦN MỤC LỤC (số Ả Rập 1, 2, 3... liên tục đến hết bài, không dùng La Mã)
        sec2 = self.doc.add_section(WD_SECTION.NEW_PAGE)
        _configure_a4_margins(sec2)
        _remove_page_border(sec2)
        _add_page_number_footer(sec2, fmt="decimal", start_at=1)
        _attach_section_break_cleanly(self.doc)

        # Mục lục tự động (trang 1)
        self.add_h1("MỤC LỤC", page_break=False)
        self._add_toc_field(' TOC \\o "1-2" \\h \\z \\u ', "[Cập nhật tự động Mục lục trong Microsoft Word]")

        # Danh mục ký hiệu, chữ viết tắt
        self.add_h1("DANH MỤC CÁC KÝ HIỆU, CHỮ VIẾT TẮT", page_break=True)
        self.add_table(
            "",
            ["Viết tắt", "Tên đầy đủ (Tiếng Anh / Tiếng Việt)", "Diễn giải trong khóa luận"],
            ABBREVIATIONS,
            source="",
            col_widths=[2.3, 6.4, 6.8],
            register_catalog=False,
        )

        # Danh sách bảng & Danh sách hình ảnh tự động (Word TOC field có chấm dẫn và số trang)
        self.add_h1("DANH SÁCH CÁC BẢNG SỬ DỤNG", page_break=True)
        self._add_toc_field(' TOC \\h \\z \\t "CaptionBang,1" ', "[Cập nhật tự động Danh sách các bảng sử dụng trong Microsoft Word]")

        self.add_h1("DANH SÁCH CÁC BIỂU ĐỒ, ĐỒ THỊ, SƠ ĐỒ, HÌNH ẢNH", page_break=True)
        self._add_toc_field(' TOC \\h \\z \\t "CaptionHinh,1" ', "[Cập nhật tự động Danh sách hình ảnh trong Microsoft Word]")

    def _add_toc_field(self, field_instr: str, hint_text: str) -> None:
        p_toc = self.doc.add_paragraph()
        p_toc.paragraph_format.space_after = Pt(6)
        r_toc = p_toc.add_run()
        _set_font(r_toc, size_pt=12.0)
        fld1 = OxmlElement("w:fldChar")
        fld1.set(qn("w:fldCharType"), "begin")
        instr = OxmlElement("w:instrText")
        instr.set(qn("xml:space"), "preserve")
        instr.text = field_instr
        fld2 = OxmlElement("w:fldChar")
        fld2.set(qn("w:fldCharType"), "separate")
        r_hint = OxmlElement("w:t")
        r_hint.text = hint_text
        fld3 = OxmlElement("w:fldChar")
        fld3.set(qn("w:fldCharType"), "end")
        r_toc._r.extend([fld1, instr, fld2, r_hint, fld3])

    def start_main_body(self) -> None:
        # Tiếp tục đánh số trang Ả Rập liền mạch (không reset về 1, không dùng số La Mã)
        # Chỉ ngắt trang sạch sang phần MỞ ĐẦU
        pass

    def _add_signature_block(self) -> None:
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.line_spacing = 1.3
        r1 = p.add_run("Hà Nội, ngày …… tháng …… năm 2026\n")
        _set_font(r1, size_pt=13, italic=True)
        r2 = p.add_run("Sinh viên thực hiện\n\n\n")
        _set_font(r2, size_pt=13, bold=True)
        r3 = p.add_run("Nguyễn Hữu Đăng")
        _set_font(r3, size_pt=13, bold=True)

    def add_h1(self, text: str, page_break: bool = False) -> None:
        p = self.doc.add_heading(text, level=1)
        if page_break:
            p.paragraph_format.page_break_before = True
        p.alignment = (
            WD_ALIGN_PARAGRAPH.CENTER
            if text.startswith(("CHƯƠNG", "MỞ ĐẦU", "KẾT LUẬN", "TÀI LIỆU", "PHỤ LỤC", "LỜI ", "MỤC LỤC", "DANH MỤC", "DANH SÁCH", "TIỂU KẾT"))
            else WD_ALIGN_PARAGRAPH.LEFT
        )
        for r in p.runs:
            _set_font(r, size_pt=14, bold=True, color=RGBColor(0x00, 0x00, 0x00))

    def add_h2(self, text: str) -> None:
        p = self.doc.add_heading(text, level=2)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            _set_font(r, size_pt=13, bold=True, italic=False, color=RGBColor(0x00, 0x00, 0x00))

    def add_h3(self, text: str) -> None:
        p = self.doc.add_heading(text, level=3)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        for r in p.runs:
            _set_font(r, size_pt=13, bold=True, italic=True, color=RGBColor(0x00, 0x00, 0x00))

    def add_p(self, text: str, indent: bool = True) -> None:
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(6)
        if indent:
            p.paragraph_format.first_line_indent = Cm(1.0)
        _add_text_with_sup_cites(p, text, size_pt=13, color=RGBColor(0x00, 0x00, 0x00))

    def add_bullet(self, text: str) -> None:
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.left_indent = Cm(1.2)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        p.paragraph_format.space_after = Pt(5)
        r_bul = p.add_run("•  ")
        _set_font(r_bul, size_pt=13, bold=True, color=RGBColor(0x00, 0x00, 0x00))
        if ":" in text[:95]:
            head, tail = text.split(":", 1)
            _add_text_with_sup_cites(p, head + ":", size_pt=13, bold=True, color=RGBColor(0x00, 0x00, 0x00))
            _add_text_with_sup_cites(p, tail, size_pt=13, color=RGBColor(0x00, 0x00, 0x00))
        else:
            _add_text_with_sup_cites(p, text, size_pt=13, color=RGBColor(0x00, 0x00, 0x00))

    def add_ref(self, text: str) -> None:
        p = self.doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = 1.25
        p.paragraph_format.left_indent = Cm(1.0)
        p.paragraph_format.first_line_indent = Cm(-1.0)
        p.paragraph_format.space_after = Pt(2.8)
        m = re.match(r"^\[(\d+)\]", text.strip())
        if m:
            bm_id = str(1000 + int(m.group(1)))
            bm_start = OxmlElement("w:bookmarkStart")
            bm_start.set(qn("w:id"), bm_id)
            bm_start.set(qn("w:name"), f"ref_{m.group(1)}")
            p._p.append(bm_start)

        # Tự động biến mọi đường dẫn https://... trong mục Tài liệu tham khảo thành liên kết web bấm mở được
        pos = 0
        for um in _URL_RE.finditer(text):
            start, end = um.span()
            raw_url = um.group(0)
            # Tách dấu chấm câu cuối (nếu có) khỏi URL để không làm hỏng link
            clean_url = raw_url.rstrip(".,;)")
            trailing = raw_url[len(clean_url):]
            if start > pos:
                r_pre = p.add_run(text[pos:start])
                _set_font(r_pre, size_pt=12.0, color=RGBColor(0x00, 0x00, 0x00))
            _add_external_hyperlink(p, clean_url, clean_url, size_pt=12.0)
            if trailing:
                r_tr = p.add_run(trailing)
                _set_font(r_tr, size_pt=12.0, color=RGBColor(0x00, 0x00, 0x00))
            pos = end
        if pos < len(text) or pos == 0:
            r_tail = p.add_run(text[pos:])
            _set_font(r_tail, size_pt=12.0, color=RGBColor(0x00, 0x00, 0x00))

        if m:
            bm_end = OxmlElement("w:bookmarkEnd")
            bm_end.set(qn("w:id"), str(1000 + int(m.group(1))))
            p._p.append(bm_end)

    def add_omml_equation(self, omml_inner: str, eq_num: str) -> None:
        """Trình bày công thức toán học chuẩn Word Native Equation (OMML Cambria Math) căn giữa, đánh số bên phải."""
        tbl = self.doc.add_table(rows=1, cols=2)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        # Bỏ toàn bộ viền bảng phương trình
        tblPr = tbl._tbl.tblPr
        tblPr.append(
            parse_xml(
                f'<w:tblBorders {nsdecls("w")}>'
                '<w:top w:val="none"/><w:bottom w:val="none"/><w:left w:val="none"/>'
                '<w:right w:val="none"/><w:insideH w:val="none"/><w:insideV w:val="none"/>'
                '</w:tblBorders>'
            )
        )
        c0, c1 = tbl.rows[0].cells[0], tbl.rows[0].cells[1]
        c0.width, c1.width = Cm(13.8), Cm(1.7)
        for c in (c0, c1):
            _set_cell_margins(c, top=70, bottom=70, left=40, right=40)
            c.vertical_alignment = WD_ALIGN_VERTICAL.CENTER

        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.paragraph_format.space_before = Pt(2)
        p0.paragraph_format.space_after = Pt(2)
        p0.paragraph_format.line_spacing = 1.15
        omath_xml = (
            f'<m:oMath xmlns:m="{MATH_NS}" xmlns:w="{W_NS}">'
            f'{omml_inner}'
            f'</m:oMath>'
        )
        p0._p.append(parse_xml(omath_xml))

        p1 = c1.paragraphs[0]
        p1.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        p1.paragraph_format.space_before = Pt(2)
        p1.paragraph_format.space_after = Pt(2)
        r1 = p1.add_run(eq_num)
        _set_font(r1, size_pt=12.0, bold=False, color=RGBColor(0x00, 0x00, 0x00))

    def add_equation(self, eq_text: str, eq_num: str) -> None:
        """Giữ tương thích ngược nếu gọi phương trình dạng chuỗi đơn."""
        self.add_omml_equation(m_r(eq_text, italic=True), eq_num)

    def add_code_block(self, code_text: str) -> None:
        tbl = self.doc.add_table(rows=1, cols=1)
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = tbl.rows[0].cells[0]
        cell.width = Cm(15.5)
        _set_cell_shading(cell, "FFFFFF")
        _set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
        _set_table_borders(tbl, color="000000")
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.line_spacing = 1.18
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(code_text)
        _set_font(r, size_pt=8.6, name="Consolas", color=RGBColor(0x00, 0x00, 0x00))
        sp = self.doc.add_paragraph()
        sp.paragraph_format.space_after = Pt(4)

    def add_table(
        self,
        caption: str,
        headers: List[str],
        rows: List[List[str]],
        source: str = "",
        col_widths: Optional[List[float]] = None,
        register_catalog: bool = True,
    ) -> None:
        if caption:
            if register_catalog:
                self.tables_catalog.append(caption)
            pc = self.doc.add_paragraph(style="CaptionBang" if register_catalog else "Normal")
            pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pc.paragraph_format.space_before = Pt(8)
            pc.paragraph_format.space_after = Pt(4)
            pc.paragraph_format.keep_with_next = True
            rc = pc.add_run(caption)
            _set_font(rc, size_pt=12, bold=True)

        tbl = self.doc.add_table(rows=len(rows) + 1, cols=len(headers))
        tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
        tbl.autofit = False
        _set_table_borders(tbl)

        # Header row (lặp lại khi ngắt trang w:tblHeader; nền trắng chữ đen in đậm chuẩn học thuật)
        hdr_row = tbl.rows[0]
        trPr = hdr_row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:tblHeader"))
        trPr.append(OxmlElement("w:cantSplit"))
        for j, htxt in enumerate(headers):
            cell = hdr_row.cells[j]
            if col_widths:
                cell.width = Cm(col_widths[j])
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            _set_cell_shading(cell, "FFFFFF")
            _set_cell_margins(cell, top=70, bottom=70, left=75, right=75)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.keep_with_next = True
            _add_text_with_sup_cites(p, htxt, size_pt=10.5, bold=True, color=RGBColor(0x00, 0x00, 0x00))

        # Body rows (nền trắng, chữ đen)
        for i, row_vals in enumerate(rows):
            row = tbl.rows[i + 1]
            row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
            for j, val in enumerate(row_vals):
                cell = row.cells[j]
                if col_widths:
                    cell.width = Cm(col_widths[j])
                cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
                _set_cell_shading(cell, "FFFFFF")
                _set_cell_margins(cell, top=55, bottom=55, left=75, right=75)
                p = cell.paragraphs[0]
                s_val = str(val)
                p.alignment = WD_ALIGN_PARAGRAPH.LEFT if (j <= 1 or len(s_val) >= 24) else WD_ALIGN_PARAGRAPH.CENTER
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(0)
                _add_text_with_sup_cites(p, s_val, size_pt=10.5, bold=(j == 0 and len(s_val) <= 22), color=RGBColor(0x00, 0x00, 0x00))

        if source:
            ps = self.doc.add_paragraph()
            ps.alignment = WD_ALIGN_PARAGRAPH.RIGHT
            ps.paragraph_format.space_before = Pt(3)
            ps.paragraph_format.space_after = Pt(8)
            _add_text_with_sup_cites(ps, source, size_pt=10.5, italic=True, color=RGBColor(0x00, 0x00, 0x00))
        else:
            sp = self.doc.add_paragraph()
            sp.paragraph_format.space_after = Pt(4)

    def add_figure(self, img_path: Path, caption: str, source: str, width_cm: float = 15.0) -> None:
        if not img_path.exists():
            raise FileNotFoundError(f"Không tìm thấy hình ảnh nhúng vào Word: {img_path}")
        self.figures_catalog.append(caption)

        p_img = self.doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(8)
        p_img.paragraph_format.space_after = Pt(3)
        p_img.paragraph_format.keep_with_next = True
        p_img.add_run().add_picture(str(img_path), width=Cm(width_cm))

        pc = self.doc.add_paragraph(style="CaptionHinh")
        pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pc.paragraph_format.space_before = Pt(2)
        pc.paragraph_format.space_after = Pt(2)
        pc.paragraph_format.keep_with_next = True
        rc = pc.add_run(caption)
        _set_font(rc, size_pt=11.5, bold=True)

        ps = self.doc.add_paragraph()
        ps.alignment = WD_ALIGN_PARAGRAPH.CENTER
        ps.paragraph_format.space_before = Pt(0)
        ps.paragraph_format.space_after = Pt(10)
        _add_text_with_sup_cites(ps, source, size_pt=10.5, italic=True, color=RGBColor(0x00, 0x00, 0x00))

    def save(self, out_path: Path) -> None:
        out_path.parent.mkdir(parents=True, exist_ok=True)
        self.doc.save(str(out_path))


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    arch_dir = PROJECT_ROOT / "01. Tài liệu và Thiết kế" / "03. Kiến trúc hệ thống"
    paths = {
        "diag_1_1": arch_dir / "Hinh_1_1_Khung_Nghien_Cuu_4_Tang.png",
        "diag_1_2": arch_dir / "Hinh_1_2_Khai_Niem_Lakehouse_DQ.png",
        "arch_img": arch_dir / "Mo_Hinh_Kien_Truc_Du_An.png",
        "diag_2_2": arch_dir / "Hinh_2_2_Star_Schema_ERD_8_Bang.png",
        "freeze_csv": PROJECT_ROOT / "05. Benchmark và Báo cáo" / "05. Tuần 5 - Kết quả chốt (Freeze)" / "01. Bang_So_Lieu_Chot",
        "freeze_png": PROJECT_ROOT / "05. Benchmark và Báo cáo" / "05. Tuần 5 - Kết quả chốt (Freeze)" / "02. Bieu_Do_Chot",
        "pbi_img": PROJECT_ROOT / "04. Phân tích và Dashboard" / "01. PowerBI" / "Anh_Dashboard_PowerBI",
    }

    builder = ThesisBuilder()
    builder.add_cover_page()
    builder.start_front_matter()
    builder.start_main_body()

    add_opening(builder)
    add_chapter1(builder, paths)
    add_chapter2(builder, paths)
    add_chapter3(builder, paths)
    add_chapter4(builder, paths)
    add_conclusion_refs_appendices(builder, paths)

    default_out = (
        PROJECT_ROOT
        / "05. Benchmark và Báo cáo"
        / "06. Tuần 6-7 - Toàn văn và Slide bảo vệ"
        / "KLTN_Nguyen_Huu_Dang_7143112084_FULL_DRAFT.docx"
    )
    out_docx = Path(sys.argv[1]) if len(sys.argv) > 1 else default_out
    builder.save(out_docx)

    # Thống kê nhanh nghiệm thu
    verify_doc = docx.Document(str(out_docx))
    words_p = sum(len(p.text.split()) for p in verify_doc.paragraphs)
    words_t = sum(len(c.text.split()) for t in verify_doc.tables for r in t.rows for c in r.cells)
    print(f"FULL DRAFT BUILT SUCCESSFULLY: {out_docx}")
    print(f"  - File size      : {out_docx.stat().st_size / (1024*1024):.2f} MB")
    print(f"  - Paragraphs     : {len(verify_doc.paragraphs):,} ({words_p:,} từ)")
    print(f"  - Tables         : {len(verify_doc.tables)} ({words_t:,} từ trong bảng) | Catalog = {len(builder.tables_catalog)} bảng")
    print(f"  - Inline Figures : {len(verify_doc.inline_shapes)} hình | Catalog = {len(builder.figures_catalog)} hình")
    print(f"  - Total words    : {words_p + words_t:,} từ")


if __name__ == "__main__":
    main()
