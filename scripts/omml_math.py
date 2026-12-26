"""
omml_math.py - Bộ hàm dựng công thức toán học chuẩn Word Native OMML (Cambria Math)
cho các phương trình (2.1)–(2.7) trong khóa luận tốt nghiệp.
"""
from __future__ import annotations


def _esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def m_r(text: str, italic: bool = True) -> str:
    sty = "" if italic else "<m:rPr><m:nor/></m:rPr>"
    return (
        f"<m:r>{sty}"
        f'<w:rPr><w:rFonts w:ascii="Cambria Math" w:hAnsi="Cambria Math" w:cs="Cambria Math"/>'
        f'<w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr>'
        f'<m:t xml:space="preserve">{_esc(text)}</m:t></m:r>'
    )


def m_sub(base: str, sub: str) -> str:
    return f"<m:sSub><m:e>{base}</m:e><m:sub>{sub}</m:sub></m:sSub>"


def m_sup(base: str, sup: str) -> str:
    return f"<m:sSup><m:e>{base}</m:e><m:sup>{sup}</m:sup></m:sSup>"


def m_subsup(base: str, sub: str, sup: str) -> str:
    return f"<m:sSubSup><m:e>{base}</m:e><m:sub>{sub}</m:sub><m:sup>{sup}</m:sup></m:sSubSup>"


def m_frac(num: str, den: str) -> str:
    return f"<m:f><m:num>{num}</m:num><m:den>{den}</m:den></m:f>"


def m_rad(expr: str) -> str:
    return f'<m:rad><m:radPr><m:degHide m:val="1"/></m:radPr><m:deg/><m:e>{expr}</m:e></m:rad>'


def m_delim(expr: str, beg: str = "(", end: str = ")") -> str:
    return (
        f'<m:d><m:dPr><m:begChr m:val="{_esc(beg)}"/><m:endChr m:val="{_esc(end)}"/></m:dPr>'
        f"<m:e>{expr}</m:e></m:d>"
    )


def m_nary(op: str, sub: str, sup: str, expr: str) -> str:
    sup_hide = '<m:supHide m:val="1"/>' if not sup else ""
    return (
        f'<m:nary><m:naryPr><m:chr m:val="{_esc(op)}"/><m:limLoc m:val="undOvr"/>{sup_hide}</m:naryPr>'
        f"<m:sub>{sub}</m:sub><m:sup>{sup}</m:sup><m:e>{expr}</m:e></m:nary>"
    )


# 7 phương trình chuẩn hóa của Chương 2 (mỗi công thức tách riêng, phân số đứng, tổng chuẩn, căn bậc hai chuẩn)
def eq_2_1_zscore() -> str:
    # z_t = (X_t - μ_{t-60:t-1}) / σ_{t-60:t-1}
    return (
        m_sub(m_r("z"), m_r("t"))
        + m_r(" = ", False)
        + m_frac(
            m_sub(m_r("X"), m_r("t")) + m_r(" − ", False) + m_sub(m_r("μ"), m_r("t−60:t−1")),
            m_sub(m_r("σ"), m_r("t−60:t−1")),
        )
    )


def eq_2_2_ar() -> str:
    # AR_t = (λ_1 + λ_2) / Σ_{j=1}^8 λ_j   và   ΔAR_t = (MA_15(AR_t) - MA_60(AR_t)) / STD_60(AR_t)
    ar_part = (
        m_sub(m_r("AR"), m_r("t"))
        + m_r(" = ", False)
        + m_frac(
            m_sub(m_r("λ"), m_r("1", False)) + m_r(" + ", False) + m_sub(m_r("λ"), m_r("2", False)),
            m_nary("∑", m_r("j=1"), m_r("8", False), m_sub(m_r("λ"), m_r("j"))),
        )
    )
    dar_part = (
        m_r("   ;   ", False)
        + m_r("Δ", False) + m_sub(m_r("AR"), m_r("t"))
        + m_r(" = ", False)
        + m_frac(
            m_sub(m_r("MA", False), m_r("15", False)) + m_delim(m_sub(m_r("AR"), m_r("t")))
            + m_r(" − ", False)
            + m_sub(m_r("MA", False), m_r("60", False)) + m_delim(m_sub(m_r("AR"), m_r("t"))),
            m_sub(m_r("STD", False), m_r("60", False)) + m_delim(m_sub(m_r("AR"), m_r("t"))),
        )
    )
    return ar_part + dar_part


def eq_2_3_bvc_vpin() -> str:
    # V_t^B = V_t · Φ(r_t / σ_{t-60:t-1})  ;  VPIN_t = Σ_{τ=t-49}^t |V_τ^B - V_τ^S| / Σ_{τ=t-49}^t V_τ
    bvc = (
        m_subsup(m_r("V"), m_r("t"), m_r("B", False))
        + m_r(" = ", False)
        + m_sub(m_r("V"), m_r("t"))
        + m_r(" · ", False)
        + m_r("Φ", False)
        + m_delim(m_frac(m_sub(m_r("r"), m_r("t")), m_sub(m_r("σ"), m_r("t−60:t−1"))))
    )
    vpin = (
        m_r("   ;   ", False)
        + m_sub(m_r("VPIN"), m_r("t"))
        + m_r(" = ", False)
        + m_frac(
            m_nary(
                "∑",
                m_r("τ=t−49"),
                m_r("t"),
                m_delim(
                    m_subsup(m_r("V"), m_r("τ"), m_r("B", False))
                    + m_r(" − ", False)
                    + m_subsup(m_r("V"), m_r("τ"), m_r("S", False)),
                    beg="|",
                    end="|",
                ),
            ),
            m_nary("∑", m_r("τ=t−49"), m_r("t"), m_sub(m_r("V"), m_r("τ"))),
        )
    )
    return bvc + vpin


def eq_2_4_gk() -> str:
    # σ_{GK,t} = √(max(0,5·[ln(H_t/L_t)]^2 - (2ln2 - 1)·[ln(C_t/O_t)]^2, 0)) × 10^4
    term1 = m_r("0,5", False) + m_sup(
        m_delim(m_r("ln", False) + m_delim(m_frac(m_sub(m_r("H"), m_r("t")), m_sub(m_r("L"), m_r("t")))), "[", "]"),
        m_r("2", False),
    )
    term2 = m_delim(m_r("2ln2 − 1", False)) + m_sup(
        m_delim(m_r("ln", False) + m_delim(m_frac(m_sub(m_r("C"), m_r("t")), m_sub(m_r("O"), m_r("t")))), "[", "]"),
        m_r("2", False),
    )
    return (
        m_sub(m_r("σ"), m_r("GK,t"))
        + m_r(" = ", False)
        + m_rad(m_r("max", False) + m_delim(term1 + m_r(" − ", False) + term2 + m_r(", 0", False)))
        + m_r(" × ", False)
        + m_sup(m_r("10", False), m_r("4", False))
    )


def eq_2_5_amihud_basis() -> str:
    # ILLIQ_t = (|r_t| × 10^4) / GTGD_t   ;   Basis_bps,t = ((P_VN30F1M,t - P_VN30,t) / P_VN30,t) × 10^4
    illiq = (
        m_sub(m_r("ILLIQ"), m_r("t"))
        + m_r(" = ", False)
        + m_frac(
            m_delim(m_sub(m_r("r"), m_r("t")), "|", "|") + m_r(" × ", False) + m_sup(m_r("10", False), m_r("4", False)),
            m_sub(m_r("GTGD"), m_r("t")),
        )
    )
    basis = (
        m_r("   ;   ", False)
        + m_sub(m_r("Basis"), m_r("bps,t"))
        + m_r(" = ", False)
        + m_frac(
            m_sub(m_r("P"), m_r("VN30F1M,t")) + m_r(" − ", False) + m_sub(m_r("P"), m_r("VN30,t")),
            m_sub(m_r("P"), m_r("VN30,t")),
        )
        + m_r(" × ", False)
        + m_sup(m_r("10", False), m_r("4", False))
    )
    return illiq + basis


def eq_2_6_klr() -> str:
    # NSR_i = FAR_i / TPR_i  ;  w_i = (1/NSR_i) / Σ_k (1/NSR_k)  ;  Score_t = Σ_i w_i · I_i(t)
    nsr = m_sub(m_r("NSR"), m_r("i")) + m_r(" = ", False) + m_frac(m_sub(m_r("FAR"), m_r("i")), m_sub(m_r("TPR"), m_r("i")))
    wi = (
        m_r("   ;   ", False)
        + m_sub(m_r("w"), m_r("i"))
        + m_r(" = ", False)
        + m_frac(
            m_frac(m_r("1", False), m_sub(m_r("NSR"), m_r("i"))),
            m_nary("∑", m_r("k"), "", m_delim(m_frac(m_r("1", False), m_sub(m_r("NSR"), m_r("k"))))),
        )
    )
    sc = (
        m_r("   ;   ", False)
        + m_sub(m_r("Score"), m_r("t"))
        + m_r(" = ", False)
        + m_nary("∑", m_r("i"), "", m_sub(m_r("w"), m_r("i")) + m_r(" · ", False) + m_sub(m_r("I"), m_r("i")) + m_delim(m_r("t")))
    )
    return nsr + wi + sc
