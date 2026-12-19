#!/usr/bin/env python3
"""Universal, bilingual (ID/EN) Thesis & Proposal DOCX builder for agy-skripsi-gent.

Supports two modes:
  1. clean_builder  : Generates a complete Proposal (Chapters I-III) or Thesis
                      (Chapters I-V + Appendices) from scratch strictly using
                      `00. Pedoman Kampus/university_profile.json`.
                      Handles both `decimal_nested` (1.1 -> 1.1.1 -> 1.1.1.1) and
                      `alpha_numeral` (A. -> 1. -> a. -> 1)) heading schemes,
                      dynamic margins/fonts/spacing, mirror duplex margins,
                      bilingual front matter, TTE + e-meterai layout, live Word
                      TOC/SEQ/PAGE fields, and optional live Zotero CSL fields.
  2. clone_template : When `sources.thesis_template_docx` points to a user-supplied
                      university `.docx` template, delegates to `inspect_docx_template.py`
                      + `build_paper_docx.py` so original campus headers, footers,
                      columns, and styles remain untouched.
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib
import re
import secrets
import string
import subprocess
import sys
import zipfile
from datetime import datetime, timezone

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor
from lxml import etree

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from output_guard import check_overwrite_allowed, record_output

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
RELS_NS = "http://schemas.openxmlformats.org/package/2006/relationships"

PAPER_SIZES_CM = {
    "A4": (21.0, 29.7),
    "LETTER": (21.59, 27.94),
    "B5": (17.6, 25.0),
    "QUARTO": (21.59, 27.94),
}

ROMAN_NUMS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]

UI_LABELS = {
    "id": {
        "proposal_sub": "PROPOSAL SKRIPSI",
        "thesis_sub": "SKRIPSI",
        "proposal_purpose": "Diajukan untuk Seminar Proposal pada Program Studi {prodi}",
        "thesis_purpose": "Diajukan untuk Memenuhi Sebagian Persyaratan Memperoleh Gelar {gelar} pada Program Studi {prodi}",
        "by": "Oleh:",
        "pengesahan_title": "LEMBAR PENGESAHAN",
        "persetujuan_title": "LEMBAR PERSETUJUAN PROPOSAL",
        "keaslian_title": "PERNYATAAN KEASLIAN",
        "keaslian_body": (
            "Yang bertanda tangan di bawah ini menyatakan dengan sesungguhnya bahwa "
            "karya tulis ilmiah dengan judul \"{judul}\" adalah hasil karya sendiri "
            "dan seluruh sumber yang dikutip maupun dirujuk telah dinyatakan secara benar. "
            "Apabila di kemudian hari ditemukan ketidaksesuaian atau pelanggaran etika "
            "akademik, penulis bersedia menerima sanksi sesuai ketentuan yang berlaku."
        ),
        "declarant": "Yang menyatakan,",
        "meterai_box": "e-Meterai\nRp10.000",
        "tte_note": "Ditandatangani secara elektronik",
        "approving": "Menyetujui,",
        "knowing": "Mengetahui,",
        "abstrak_id": "ABSTRAK",
        "abstract_en": "ABSTRACT",
        "keywords_id": "Kata Kunci",
        "keywords_en": "Keywords",
        "kata_pengantar": "KATA PENGANTAR",
        "toc": "DAFTAR ISI",
        "lot": "DAFTAR TABEL",
        "lof": "DAFTAR GAMBAR",
        "loa": "DAFTAR LAMPIRAN",
        "glossary": "DAFTAR SINGKATAN",
        "table_lbl": "Tabel",
        "fig_lbl": "Gambar",
        "app_lbl": "LAMPIRAN",
        "bib_lbl": "DAFTAR PUSTAKA",
        "cv_lbl": "DAFTAR RIWAYAT HIDUP",
        "chapter_word": "BAB",
        "author_word": "Penulis,",
        "name": "Nama",
        "prodi": "Program Studi",
        "faculty": "Fakultas",
        "title_lbl": "Judul",
        "source_lbl": "Sumber",
    },
    "en": {
        "proposal_sub": "THESIS PROPOSAL",
        "thesis_sub": "THESIS",
        "proposal_purpose": "Submitted for the Proposal Seminar in the {prodi} Study Program",
        "thesis_purpose": "Submitted in Partial Fulfillment of the Requirements for the Degree of {gelar} in {prodi}",
        "by": "By:",
        "pengesahan_title": "APPROVAL SHEET",
        "persetujuan_title": "PROPOSAL APPROVAL SHEET",
        "keaslian_title": "DECLARATION OF ORIGINALITY",
        "keaslian_body": (
            "The undersigned hereby declares that this thesis entitled \"{judul}\" "
            "is entirely original work, and all cited or referenced sources have been "
            "properly acknowledged. Should any academic misconduct or inaccuracy be found "
            "in the future, full responsibility shall be borne in accordance with "
            "applicable university regulations."
        ),
        "declarant": "Declared by,",
        "meterai_box": "Stamp Duty\n(if required)",
        "tte_note": "Electronically signed",
        "approving": "Approved by,",
        "knowing": "Acknowledged by,",
        "abstrak_id": "ABSTRAK",
        "abstract_en": "ABSTRACT",
        "keywords_id": "Kata Kunci",
        "keywords_en": "Keywords",
        "kata_pengantar": "ACKNOWLEDGMENTS",
        "toc": "TABLE OF CONTENTS",
        "lot": "LIST OF TABLES",
        "lof": "LIST OF FIGURES",
        "loa": "LIST OF APPENDICES",
        "glossary": "LIST OF ABBREVIATIONS",
        "table_lbl": "Table",
        "fig_lbl": "Figure",
        "app_lbl": "APPENDIX",
        "bib_lbl": "REFERENCES",
        "cv_lbl": "CURRICULUM VITAE",
        "chapter_word": "CHAPTER",
        "author_word": "Author,",
        "name": "Name",
        "prodi": "Study Program",
        "faculty": "Faculty",
        "title_lbl": "Title",
        "source_lbl": "Source",
    },
}


def to_roman(n: int) -> str:
    out = []
    for val, sym in ROMAN_NUMS:
        while n >= val:
            out.append(sym)
            n -= val
    return "".join(out) or str(n)


def to_alpha_lower(n: int) -> str:
    return chr(ord("a") + ((max(1, n) - 1) % 26))


def to_alpha_upper(n: int) -> str:
    return chr(ord("A") + ((max(1, n) - 1) % 26))


def _load_json(path: pathlib.Path | None) -> dict:
    if path is None or not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8-sig"))


def _is_placeholder(val: str | None) -> bool:
    s = (val or "").strip()
    return not s or (s.startswith("[") and s.endswith("]"))


def _lang_of(profile: dict, cfg: dict) -> str:
    raw = str(cfg.get("language") or profile.get("institution", {}).get("bahasa_utama") or "id").lower()
    return "en" if raw.startswith("en") else "id"


def _set_run_font(run, font_name: str, size_pt: float, bold: bool = False, italic: bool = False, color: RGBColor = RGBColor(0, 0, 0)) -> None:
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("ascii", "eastAsia", "hAnsi", "cs"):
        rFonts.set(qn(f"w:{attr}"), font_name)


def _add_inline_rich(p, text: str, font_name: str, size_pt: float, base_bold: bool = False, base_italic: bool = False, color: RGBColor = RGBColor(0, 0, 0)) -> None:
    # Support **bold**, *italic*, and `code` cleanly (strip backticks gracefully)
    toks = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", text or "")
    for tok in toks:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            _set_run_font(p.add_run(tok[2:-2]), font_name, size_pt, bold=True, italic=base_italic, color=color)
        elif tok.startswith("*") and tok.endswith("*"):
            _set_run_font(p.add_run(tok[1:-1]), font_name, size_pt, bold=base_bold, italic=True, color=color)
        elif tok.startswith("`") and tok.endswith("`"):
            _set_run_font(p.add_run(tok[1:-1]), "Consolas", max(8.5, size_pt - 1), bold=base_bold, italic=base_italic, color=color)
        else:
            _set_run_font(p.add_run(tok), font_name, size_pt, bold=base_bold, italic=base_italic, color=color)


def _add_field(p, instr: str, placeholder_text: str, font_name: str, size_pt: float, bold: bool = False) -> None:
    r_begin = p.add_run()
    fld_begin = OxmlElement("w:fldChar")
    fld_begin.set(qn("w:fldCharType"), "begin")
    r_begin._r.append(fld_begin)

    r_instr = p.add_run()
    it = OxmlElement("w:instrText")
    it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
    it.text = f" {instr} "
    r_instr._r.append(it)

    r_sep = p.add_run()
    fld_sep = OxmlElement("w:fldChar")
    fld_sep.set(qn("w:fldCharType"), "separate")
    r_sep._r.append(fld_sep)

    r_val = p.add_run(placeholder_text)
    _set_run_font(r_val, font_name, size_pt, bold=bold)

    r_end = p.add_run()
    fld_end = OxmlElement("w:fldChar")
    fld_end.set(qn("w:fldCharType"), "end")
    r_end._r.append(fld_end)


def _set_page_num_format(section, fmt: str = "decimal", start: int | None = None) -> None:
    sectPr = section._sectPr
    pgNum = sectPr.find(qn("w:pgNumType"))
    if pgNum is None:
        pgNum = OxmlElement("w:pgNumType")
        sectPr.append(pgNum)
    pgNum.set(qn("w:fmt"), fmt)
    if start is not None:
        pgNum.set(qn("w:start"), str(start))


def _clear_hf(hf) -> None:
    hf.is_linked_to_previous = False
    for p in list(hf.paragraphs):
        p.text = ""


def _apply_section_geometry(section, profile: dict, is_chapter_first: bool = False) -> float:
    geom = profile.get("document_geometry", {})
    paper = str(geom.get("paper_size", "A4")).upper()
    pw, ph = PAPER_SIZES_CM.get(paper, PAPER_SIZES_CM["A4"])
    m = geom.get("margins_cm", {})
    top = float(geom.get("chapter_first_page_top_margin_cm", m.get("top", 3.0))) if is_chapter_first else float(m.get("top", 3.0))
    bot = float(m.get("bottom", 3.0))
    left = float(m.get("left", 4.0))
    right = float(m.get("right", 3.0))

    section.page_width = Cm(pw)
    section.page_height = Cm(ph)
    section.top_margin = Cm(top)
    section.bottom_margin = Cm(bot)
    section.left_margin = Cm(left)
    section.right_margin = Cm(right)
    section.header_distance = Cm(1.5)
    section.footer_distance = Cm(1.5)
    return max(6.0, pw - left - right)


def _enable_mirror_margins(doc: Document) -> None:
    settings = doc.settings.element
    if settings.find(qn("w:mirrorMargins")) is None:
        settings.append(OxmlElement("w:mirrorMargins"))


def _enable_update_fields_on_open(doc: Document) -> None:
    settings = doc.settings.element
    if settings.find(qn("w:updateFields")) is None:
        uf = OxmlElement("w:updateFields")
        uf.set(qn("w:val"), "true")
        settings.append(uf)


def _place_page_num(section, position: str, font_name: str, size_pt: float, first_page_pos: str | None = None) -> None:
    _clear_hf(section.header)
    _clear_hf(section.footer)

    def _put(hf, align):
        p = hf.paragraphs[0]
        p.alignment = align
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        _add_field(p, "PAGE", "1", font_name, max(9.5, size_pt - 1))

    def _align_of(pos: str):
        if "right" in pos:
            return WD_ALIGN_PARAGRAPH.RIGHT
        if "left" in pos:
            return WD_ALIGN_PARAGRAPH.LEFT
        return WD_ALIGN_PARAGRAPH.CENTER

    if first_page_pos and first_page_pos != position:
        section.different_first_page_header_footer = True
        _clear_hf(section.first_page_header)
        _clear_hf(section.first_page_footer)
        if first_page_pos.startswith("top"):
            _put(section.first_page_header, _align_of(first_page_pos))
        elif first_page_pos != "none":
            _put(section.first_page_footer, _align_of(first_page_pos))
    else:
        section.different_first_page_header_footer = False

    if position.startswith("top"):
        _put(section.header, _align_of(position))
    elif position != "none":
        _put(section.footer, _align_of(position))


def _set_table_borders_booktabs(table) -> None:
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            '<w:top w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            '<w:left w:val="none"/>'
            '<w:bottom w:val="single" w:sz="8" w:space="0" w:color="000000"/>'
            '<w:right w:val="none"/>'
            '<w:insideH w:val="single" w:sz="4" w:space="0" w:color="CCCCCC"/>'
            '<w:insideV w:val="none"/>'
            "</w:tblBorders>"
        )
    )


def _set_table_borders_none(table) -> None:
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    tblPr.append(
        parse_xml(
            f'<w:tblBorders {nsdecls("w")}>'
            + "".join(f'<w:{e} w:val="none"/>' for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + "</w:tblBorders>"
        )
    )


def _set_cell_pad(cell, top_tw=60, bot_tw=60, left_tw=90, right_tw=90) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcMar"))
    if old is not None:
        tcPr.remove(old)
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top_tw}" w:type="dxa"/>'
            f'<w:left w:w="{left_tw}" w:type="dxa"/>'
            f'<w:bottom w:w="{bot_tw}" w:type="dxa"/>'
            f'<w:right w:w="{right_tw}" w:type="dxa"/>'
            f"</w:tcMar>"
        )
    )


def _configure_styles(doc: Document, profile: dict) -> None:
    geom = profile.get("document_geometry", {})
    font_name = geom.get("font_family", "Times New Roman")
    body_pt = float(geom.get("font_size_body_pt", 12.0))
    ls_body = float(geom.get("line_spacing_body", 1.5))

    normal = doc.styles["Normal"]
    normal.font.name = font_name
    normal.font.size = Pt(body_pt)
    normal.font.color.rgb = RGBColor(0, 0, 0)
    normal.paragraph_format.line_spacing = ls_body
    normal.paragraph_format.space_before = Pt(float(geom.get("space_before_paragraph_pt", 0.0)))
    normal.paragraph_format.space_after = Pt(float(geom.get("space_after_paragraph_pt", 0.0)))
    rPr = normal.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("ascii", "eastAsia", "hAnsi", "cs"):
        rFonts.set(qn(f"w:{attr}"), font_name)

    for lvl, sz in ((1, body_pt + 1), (2, body_pt), (3, body_pt), (4, body_pt)):
        st = doc.styles[f"Heading {lvl}"]
        st.font.name = font_name
        st.font.size = Pt(sz)
        st.font.bold = True
        st.font.color.rgb = RGBColor(0, 0, 0)
        st.paragraph_format.keep_with_next = True
        st.paragraph_format.space_before = Pt(10 if lvl == 2 else 6)
        st.paragraph_format.space_after = Pt(4)
        st.paragraph_format.line_spacing = 1.15
        srPr = st.element.get_or_add_rPr()
        srFonts = srPr.find(qn("w:rFonts"))
        if srFonts is None:
            srFonts = OxmlElement("w:rFonts")
            srPr.insert(0, srFonts)
        for attr in ("ascii", "eastAsia", "hAnsi", "cs"):
            srFonts.set(qn(f"w:{attr}"), font_name)


def _format_heading_label(scheme: str, chapter_num: int, h2: int, h3: int, h4: int) -> tuple[str, str]:
    if scheme == "alpha_numeral":
        if h4 > 0:
            return f"{h4})", "h4"
        if h3 > 0:
            return f"{to_alpha_lower(h3)}.", "h3"
        return f"{to_alpha_upper(h2)}.", "h2"
    # decimal_nested (default)
    if h4 > 0:
        return f"{chapter_num}.{h2}.{h3}.{h4}", "h4"
    if h3 > 0:
        return f"{chapter_num}.{h2}.{h3}", "h3"
    return f"{chapter_num}.{h2}", "h2"


def _add_front_heading(doc: Document, text: str, font_name: str, body_pt: float) -> None:
    p = doc.add_paragraph(style="Heading 1")
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    p.paragraph_format.first_line_indent = Cm(0)
    _set_run_font(p.add_run(text.upper()), font_name, body_pt + 1, bold=True)


def _add_toc_page(doc: Document, title: str, instr: str, placeholder: str, font_name: str, body_pt: float) -> None:
    _add_front_heading(doc, title, font_name, body_pt)
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.15
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_after = Pt(0)
    _add_field(p, instr, placeholder, font_name, body_pt - 1, bold=False)


def _build_cover(doc: Document, profile: dict, cfg: dict, mode: str, lang: str, font_name: str, body_pt: float) -> None:
    lbl = UI_LABELS[lang]
    inst = profile.get("institution", {})
    mhs = cfg.get("mahasiswa", {})
    sk = cfg.get("skripsi", {})
    id_label = inst.get("student_id_label", "NIM")

    sub = lbl["proposal_sub"] if mode == "proposal" else lbl["thesis_sub"]
    p_sub = doc.add_paragraph()
    p_sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_sub.paragraph_format.space_after = Pt(10)
    _set_run_font(p_sub.add_run(sub), font_name, body_pt + 2, bold=True)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_before = Pt(6)
    p_title.paragraph_format.space_after = Pt(16)
    p_title.paragraph_format.line_spacing = 1.25
    judul = sk.get("judul") or "[THESIS TITLE]"
    _set_run_font(p_title.add_run(judul.upper()), font_name, body_pt + 2, bold=True)

    prodi = mhs.get("prodi") or inst.get("program_studi", "")
    gelar = mhs.get("jenjang_gelar") or inst.get("gelar_sebutan", "Sarjana")
    purpose = lbl["proposal_purpose"].format(prodi=prodi) if mode == "proposal" else lbl["thesis_purpose"].format(gelar=gelar, prodi=prodi)
    p_pur = doc.add_paragraph()
    p_pur.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_pur.paragraph_format.space_after = Pt(22)
    _set_run_font(p_pur.add_run(purpose), font_name, body_pt - 0.5)

    logo_path = inst.get("logo_path") or ""
    if logo_path and pathlib.Path(logo_path).exists():
        p_logo = doc.add_paragraph()
        p_logo.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_logo.paragraph_format.space_before = Pt(8)
        p_logo.paragraph_format.space_after = Pt(22)
        p_logo.add_run().add_picture(str(logo_path), width=Cm(4.2))
    else:
        sp = doc.add_paragraph()
        sp.paragraph_format.space_before = Pt(44)
        sp.paragraph_format.space_after = Pt(44)

    p_by = doc.add_paragraph()
    p_by.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_by.paragraph_format.space_after = Pt(4)
    _set_run_font(p_by.add_run(lbl["by"]), font_name, body_pt)

    p_nm = doc.add_paragraph()
    p_nm.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_nm.paragraph_format.space_after = Pt(2)
    _set_run_font(p_nm.add_run((mhs.get("nama") or "[Student Name]").upper()), font_name, body_pt, bold=True)

    p_id = doc.add_paragraph()
    p_id.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_id.paragraph_format.space_after = Pt(36)
    id_val = mhs.get("nim") or mhs.get("npm") or "[ID]"
    _set_run_font(p_id.add_run(f"{id_label}. {id_val}"), font_name, body_pt, bold=True)

    kop = [ln.strip() for ln in inst.get("kop_surat_lines", []) if ln and not _is_placeholder(ln)]
    if not kop:
        uni = inst.get("nama_universitas", "")
        fac = inst.get("fakultas", "")
        kota = inst.get("kota_kampus", "")
        kop = [x.upper() for x in (fac, uni, kota) if x and not _is_placeholder(x)]
    p_foot = doc.add_paragraph()
    p_foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_foot.paragraph_format.space_before = Pt(20)
    p_foot.paragraph_format.line_spacing = 1.25
    for ln in kop:
        _set_run_font(p_foot.add_run(ln + "\n"), font_name, body_pt, bold=True)
    _set_run_font(p_foot.add_run(str(mhs.get("tahun_lulus") or datetime.now().year)), font_name, body_pt, bold=True)


def _build_pengesahan(doc: Document, profile: dict, cfg: dict, mode: str, lang: str, font_name: str, body_pt: float) -> None:
    lbl = UI_LABELS[lang]
    inst = profile.get("institution", {})
    mhs = cfg.get("mahasiswa", {})
    pemb = cfg.get("pembimbing", {})
    cite = profile.get("citation_and_language", {})
    forms = profile.get("administrative_forms", {})
    id_label = inst.get("student_id_label", "NIM")
    tte = bool(cite.get("signature_tte_enabled", False))
    tte_text = cite.get("tte_label_text", lbl["tte_note"])

    _add_front_heading(doc, lbl["persetujuan_title"] if mode == "proposal" else lbl["pengesahan_title"], font_name, body_pt)

    tbl = doc.add_table(rows=4, cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    _set_table_borders_none(tbl)
    rows = [
        (lbl["title_lbl"], cfg.get("skripsi", {}).get("judul", "")),
        (lbl["name"], mhs.get("nama", "")),
        (id_label, mhs.get("nim") or mhs.get("npm") or ""),
        (lbl["prodi"], mhs.get("prodi") or inst.get("program_studi", "")),
    ]
    for ri, (k, v) in enumerate(rows):
        for ci, txt in enumerate((k, ":", v)):
            c = tbl.rows[ri].cells[ci]
            c.width = [Cm(3.6), Cm(0.4), Cm(10.0)][ci]
            _set_cell_pad(c, 30, 30, 20, 20)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            _set_run_font(p.add_run(txt), font_name, body_pt - 0.5, bold=(ri == 0 and ci == 2))

    doc.add_paragraph().paragraph_format.space_after = Pt(12)

    signatories = forms.get("pengesahan_signatories") or [
        {"role": "Dosen Pembimbing" if lang == "id" else "Supervisor", "name": pemb.get("dosen_pembimbing", "-"), "id_label": "NIP/NIDN", "id_value": pemb.get("nip_pembimbing", "")},
        {"role": "Ketua Program Studi" if lang == "id" else "Head of Study Program", "name": pemb.get("ketua_prodi", "-"), "id_label": "NIP/NIDN", "id_value": pemb.get("nip_kaprodi", "")},
    ]

    idx = 0
    while idx < len(signatories):
        rem = len(signatories) - idx
        if rem >= 2:
            st = doc.add_table(rows=1, cols=2)
            st.alignment = WD_TABLE_ALIGNMENT.CENTER
            st.autofit = False
            _set_table_borders_none(st)
            for ci in range(2):
                sg = signatories[idx + ci]
                cell = st.rows[0].cells[ci]
                cell.width = Cm(7.0)
                p = cell.paragraphs[0]
                p.paragraph_format.line_spacing = 1.15
                p.paragraph_format.space_after = Pt(0)
                if idx == 0:
                    _set_run_font(p.add_run(lbl["approving"] + "\n"), font_name, body_pt - 0.5)
                _set_run_font(p.add_run(sg.get("role", "") + ","), font_name, body_pt - 0.5)
                for _ in range(4 if tte else 5):
                    cell.add_paragraph().paragraph_format.space_after = Pt(0)
                if tte:
                    pt = cell.add_paragraph()
                    pt.paragraph_format.space_after = Pt(2)
                    _set_run_font(pt.add_run(tte_text), font_name, max(8.5, body_pt - 2.5), color=RGBColor(140, 140, 140))
                pn = cell.add_paragraph()
                pn.paragraph_format.space_after = Pt(0)
                pn.paragraph_format.line_spacing = 1.15
                _set_run_font(pn.add_run(sg.get("name", "")), font_name, body_pt - 0.5, bold=True)
                if sg.get("id_value"):
                    pn.add_run("\n")
                    _set_run_font(pn.add_run(f"{sg.get('id_label', 'NIP/NIDN')}. {sg['id_value']}"), font_name, body_pt - 0.5)
            idx += 2
        else:
            sg = signatories[idx]
            st = doc.add_table(rows=1, cols=3)
            st.alignment = WD_TABLE_ALIGNMENT.CENTER
            st.autofit = False
            _set_table_borders_none(st)
            st.rows[0].cells[0].width = Cm(3.5)
            mid = st.rows[0].cells[1]
            mid.width = Cm(7.0)
            st.rows[0].cells[2].width = Cm(3.5)
            p = mid.paragraphs[0]
            p.paragraph_format.line_spacing = 1.15
            p.paragraph_format.space_after = Pt(0)
            _set_run_font(p.add_run(lbl["knowing"] + "\n" + sg.get("role", "") + ","), font_name, body_pt - 0.5)
            for _ in range(4 if tte else 5):
                mid.add_paragraph().paragraph_format.space_after = Pt(0)
            if tte:
                pt = mid.add_paragraph()
                pt.paragraph_format.space_after = Pt(2)
                _set_run_font(pt.add_run(tte_text), font_name, max(8.5, body_pt - 2.5), color=RGBColor(140, 140, 140))
            pn = mid.add_paragraph()
            pn.paragraph_format.space_after = Pt(0)
            pn.paragraph_format.line_spacing = 1.15
            _set_run_font(pn.add_run(sg.get("name", "")), font_name, body_pt - 0.5, bold=True)
            if sg.get("id_value"):
                pn.add_run("\n")
                _set_run_font(pn.add_run(f"{sg.get('id_label', 'NIP/NIDN')}. {sg['id_value']}"), font_name, body_pt - 0.5)
            idx += 1


def _build_keaslian(doc: Document, profile: dict, cfg: dict, lang: str, font_name: str, body_pt: float) -> None:
    lbl = UI_LABELS[lang]
    inst = profile.get("institution", {})
    mhs = cfg.get("mahasiswa", {})
    cite = profile.get("citation_and_language", {})
    id_label = inst.get("student_id_label", "NIM")
    tte = bool(cite.get("signature_tte_enabled", False))
    tte_text = cite.get("tte_label_text", lbl["tte_note"])

    _add_front_heading(doc, lbl["keaslian_title"], font_name, body_pt)

    it = doc.add_table(rows=3, cols=3)
    it.alignment = WD_TABLE_ALIGNMENT.LEFT
    it.autofit = False
    _set_table_borders_none(it)
    for ri, (k, v) in enumerate([
        (lbl["name"], (mhs.get("nama") or "").upper()),
        (id_label, (mhs.get("nim") or mhs.get("npm") or "").upper()),
        (lbl["prodi"], (mhs.get("prodi") or inst.get("program_studi", "")).upper()),
    ]):
        for ci, txt in enumerate((k, ":", v)):
            c = it.rows[ri].cells[ci]
            c.width = [Cm(3.5), Cm(0.4), Cm(10.0)][ci]
            _set_cell_pad(c, 30, 30, 15, 15)
            p = c.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            _set_run_font(p.add_run(txt), font_name, body_pt, bold=(ci == 2))

    p_body = doc.add_paragraph()
    p_body.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p_body.paragraph_format.space_before = Pt(14)
    p_body.paragraph_format.space_after = Pt(22)
    p_body.paragraph_format.line_spacing = 1.5
    p_body.paragraph_format.first_line_indent = Cm(0)
    _set_run_font(p_body.add_run(lbl["keaslian_body"].format(judul=cfg.get("skripsi", {}).get("judul", ""))), font_name, body_pt)

    # e-Meterai placed strictly to the LEFT of TTE/signature so zero overlap
    st = doc.add_table(rows=1, cols=3)
    st.alignment = WD_TABLE_ALIGNMENT.CENTER
    st.autofit = False
    _set_table_borders_none(st)
    st.rows[0].cells[0].width = Cm(5.0)
    c_met = st.rows[0].cells[1]
    c_met.width = Cm(3.2)
    c_sig = st.rows[0].cells[2]
    c_sig.width = Cm(5.8)

    if tte:
        tcPr = c_met._tc.get_or_add_tcPr()
        tcPr.append(
            parse_xml(
                f'<w:tcBorders {nsdecls("w")}>'
                '<w:top w:val="dashed" w:sz="4" w:space="0" w:color="999999"/>'
                '<w:left w:val="dashed" w:sz="4" w:space="0" w:color="999999"/>'
                '<w:bottom w:val="dashed" w:sz="4" w:space="0" w:color="999999"/>'
                '<w:right w:val="dashed" w:sz="4" w:space="0" w:color="999999"/>'
                "</w:tcBorders>"
            )
        )
        c_met.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        pm = c_met.paragraphs[0]
        pm.alignment = WD_ALIGN_PARAGRAPH.CENTER
        _set_run_font(pm.add_run(lbl["meterai_box"]), font_name, 8.5, color=RGBColor(130, 130, 130))

    ps = c_sig.paragraphs[0]
    ps.paragraph_format.space_after = Pt(0)
    kota = inst.get("kota_kampus", "")
    tgl = datetime.now().strftime("%d %B %Y")
    _set_run_font(ps.add_run(f"{kota}, {tgl}\n{lbl['declarant']}"), font_name, body_pt)
    for _ in range(4 if tte else 5):
        c_sig.add_paragraph().paragraph_format.space_after = Pt(0)
    if tte:
        pt = c_sig.add_paragraph()
        pt.paragraph_format.space_after = Pt(2)
        _set_run_font(pt.add_run(tte_text), font_name, max(8.5, body_pt - 2.5), color=RGBColor(140, 140, 140))
    pn = c_sig.add_paragraph()
    pn.paragraph_format.space_after = Pt(0)
    _set_run_font(pn.add_run((mhs.get("nama") or "").upper()), font_name, body_pt, bold=True)
    pn.add_run("\n")
    _set_run_font(pn.add_run(f"{id_label}. {mhs.get('nim') or mhs.get('npm') or ''}"), font_name, body_pt)


def _read_md_file(path_str: str | None) -> str:
    if not path_str:
        return ""
    p = pathlib.Path(path_str)
    if not p.exists():
        return ""
    txt = p.read_text(encoding="utf-8-sig")
    return re.sub(r"^---\r?\n.*?\r?\n---\r?\n+", "", txt, flags=re.S)


def _build_abstract_page(doc: Document, heading: str, kw_label: str, text_raw: str, keywords: str, profile: dict, font_name: str, body_pt: float) -> None:
    lims = profile.get("structure_and_limits", {})
    geom = profile.get("document_geometry", {})
    max_words = int(lims.get("abstract_max_words", 250))
    ls_abs = float(geom.get("line_spacing_abstract", 1.0))

    _add_front_heading(doc, heading, font_name, body_pt)
    body_txt = text_raw.strip()
    wc = len(re.findall(r"\S+", body_txt))
    if wc > max_words:
        print(f"[WARN] {heading} exceeds campus limit: {wc} > {max_words} words.")

    for para in re.split(r"\r?\n\s*\r?\n", body_txt):
        para_clean = " ".join(para.splitlines()).strip()
        if not para_clean:
            continue
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        p.paragraph_format.line_spacing = ls_abs
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_after = Pt(6)
        _add_inline_rich(p, para_clean, font_name, body_pt)

    if keywords:
        pk = doc.add_paragraph()
        pk.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pk.paragraph_format.space_before = Pt(8)
        pk.paragraph_format.line_spacing = ls_abs
        pk.paragraph_format.first_line_indent = Cm(0)
        _set_run_font(pk.add_run(f"{kw_label}: "), font_name, body_pt, bold=True)
        _set_run_font(pk.add_run(keywords), font_name, body_pt, italic=True)


def _build_kata_pengantar(doc: Document, cfg: dict, profile: dict, lang: str, font_name: str, body_pt: float) -> None:
    lbl = UI_LABELS[lang]
    inst = profile.get("institution", {})
    _add_front_heading(doc, lbl["kata_pengantar"], font_name, body_pt)
    items = cfg.get("skripsi", {}).get("kata_pengantar_items") or []
    lead = (
        "Puji syukur ke hadirat Tuhan Yang Maha Esa atas rahmat dan karunia sehingga karya tulis ini dapat diselesaikan. "
        "Penyusunan karya ini tidak terlepas dari bantuan dan dukungan berbagai pihak. Oleh karena itu, penulis menyampaikan terima kasih kepada:"
        if lang == "id"
        else "Gratitude is extended to all individuals and institutions whose guidance and support made the completion of this thesis possible. Sincere thanks are conveyed to:"
    )
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.first_line_indent = Cm(float(profile.get("document_geometry", {}).get("first_line_indent_cm", 1.25)))
    _set_run_font(p.add_run(lead), font_name, body_pt)

    for itm in items:
        pi = doc.add_paragraph()
        pi.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pi.paragraph_format.left_indent = Cm(0.75)
        pi.paragraph_format.first_line_indent = Cm(-0.75)
        pi.paragraph_format.line_spacing = 1.5
        pi.paragraph_format.space_after = Pt(2)
        _add_inline_rich(pi, itm, font_name, body_pt)

    kota = inst.get("kota_kampus", "")
    tgl = datetime.now().strftime("%B %Y")
    ps = doc.add_paragraph()
    ps.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    ps.paragraph_format.space_before = Pt(18)
    _set_run_font(ps.add_run(f"{kota}, {tgl}\n\n\n{lbl['author_word']}"), font_name, body_pt)


def _render_markdown_table(doc: Document, lines: list[str], font_name: str, table_pt: float, content_width_cm: float) -> None:
    rows_raw = []
    for ln in lines:
        ln_s = ln.strip().strip("|")
        cells = [c.strip() for c in ln_s.split("|")]
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
            continue
        rows_raw.append(cells)
    if not rows_raw:
        return
    ncols = max(len(r) for r in rows_raw)
    tbl = doc.add_table(rows=len(rows_raw), cols=ncols)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    _set_table_borders_booktabs(tbl)
    col_w = Cm(content_width_cm / max(1, ncols))
    for ri, rdata in enumerate(rows_raw):
        row = tbl.rows[ri]
        trPr = row._tr.get_or_add_trPr()
        trPr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trPr.append(OxmlElement("w:tblHeader"))
        for ci in range(ncols):
            txt = rdata[ci] if ci < len(rdata) else ""
            cell = row.cells[ci]
            cell.width = col_w
            _set_cell_pad(cell, 55, 55, 80, 80)
            p = cell.paragraphs[0]
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER if ri == 0 else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            _add_inline_rich(p, txt, font_name, table_pt, base_bold=(ri == 0))


def _render_chapter(doc: Document, chapter_num: int, title: str, md_text: str, profile: dict, cfg: dict, lang: str, content_width_cm: float) -> None:
    lbl = UI_LABELS[lang]
    geom = profile.get("document_geometry", {})
    num_cfg = profile.get("numbering_and_headings", {})
    font_name = geom.get("font_family", "Times New Roman")
    body_pt = float(geom.get("font_size_body_pt", 12.0))
    table_pt = float(geom.get("font_size_table_pt", 10.0))
    ls_body = float(geom.get("line_spacing_body", 1.5))
    indent_cm = float(geom.get("first_line_indent_cm", 1.25))
    align_body = WD_ALIGN_PARAGRAPH.LEFT if str(geom.get("alignment_body", "justify")).lower() == "left" else WD_ALIGN_PARAGRAPH.JUSTIFY

    ch_prefix = num_cfg.get("chapter_label_prefix") or lbl["chapter_word"]
    ch_num_str = to_roman(chapter_num) if str(num_cfg.get("chapter_numeral_style", "ROMAN")).upper() == "ROMAN" else str(chapter_num)
    ch_title_disp = title.upper() if num_cfg.get("chapter_all_caps", True) else title
    ch_align = WD_ALIGN_PARAGRAPH.LEFT if str(num_cfg.get("chapter_alignment", "center")).lower() == "left" else WD_ALIGN_PARAGRAPH.CENTER
    p_ch = doc.add_paragraph(style="Heading 1")
    p_ch.alignment = ch_align
    p_ch.paragraph_format.first_line_indent = Cm(0)
    p_ch.paragraph_format.space_before = Pt(0)
    p_ch.paragraph_format.space_after = Pt(14)
    if str(num_cfg.get("chapter_title_position", "below_label")) == "inline":
        _set_run_font(p_ch.add_run(f"{ch_prefix} {ch_num_str} {ch_title_disp}"), font_name, body_pt + 1, bold=True)
    else:
        _set_run_font(p_ch.add_run(f"{ch_prefix} {ch_num_str}"), font_name, body_pt + 1, bold=True)
        r_br = p_ch.add_run()
        r_br.add_break()
        _set_run_font(p_ch.add_run(ch_title_disp), font_name, body_pt + 1, bold=True)

    scheme = str(num_cfg.get("subchapter_scheme", "decimal_nested")).lower()
    h2, h3, h4 = 0, 0, 0
    lines = md_text.splitlines()
    i = 0
    figures_map = cfg.get("paths", {}).get("figures", {})
    tbl_seq = 0
    fig_seq = 0

    while i < len(lines):
        raw = lines[i]
        stripped = raw.strip()
        if not stripped:
            i += 1
            continue

        # Skip redundant H1 chapter header from markdown
        if re.match(r"^#\s+", stripped):
            i += 1
            continue

        # Subheadings H2 / H3 / H4 (auto-strip any hardcoded numeric prefix!)
        m_h = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if m_h:
            lvl = len(m_h.group(1))
            htxt = re.sub(r"^(?:\d+(?:\.\d+)*|[A-Za-z]\.|\d+\))\s+", "", m_h.group(2).strip())
            if lvl == 2:
                h2 += 1
                h3 = 0
                h4 = 0
                prefix, _ = _format_heading_label(scheme, chapter_num, h2, h3, h4)
                p = doc.add_paragraph(style="Heading 2")
            elif lvl == 3:
                h2 = max(1, h2)
                h3 += 1
                h4 = 0
                prefix, _ = _format_heading_label(scheme, chapter_num, h2, h3, h4)
                p = doc.add_paragraph(style="Heading 3")
            else:
                h2 = max(1, h2)
                h3 = max(1, h3)
                h4 += 1
                prefix, _ = _format_heading_label(scheme, chapter_num, h2, h3, h4)
                p = doc.add_paragraph(style="Heading 4")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.first_line_indent = Cm(0)
            _set_run_font(p.add_run(f"{prefix} "), font_name, body_pt, bold=True)
            _add_inline_rich(p, htxt, font_name, body_pt, base_bold=True)
            i += 1
            continue

        # Markdown table block
        if stripped.startswith("|") and "|" in stripped[1:]:
            tlines = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                tlines.append(lines[i])
                i += 1
            _render_markdown_table(doc, tlines, font_name, table_pt, content_width_cm)
            doc.add_paragraph().paragraph_format.space_after = Pt(4)
            continue

        # Image embed ![caption](path)
        m_img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)$", stripped)
        if m_img:
            fig_seq += 1
            cap, img_rel = m_img.group(1).strip(), m_img.group(2).strip()
            img_path = pathlib.Path(figures_map.get(img_rel, img_rel))
            p_im = doc.add_paragraph()
            p_im.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p_im.paragraph_format.first_line_indent = Cm(0)
            p_im.paragraph_format.space_before = Pt(6)
            if img_path.exists():
                p_im.add_run().add_picture(str(img_path), width=Cm(min(content_width_cm, 13.0)))
            else:
                _set_run_font(p_im.add_run(f"[Image missing: {img_rel}]"), font_name, table_pt, italic=True, color=RGBColor(140, 0, 0))
            pc = doc.add_paragraph()
            pc.alignment = WD_ALIGN_PARAGRAPH.CENTER
            pc.paragraph_format.first_line_indent = Cm(0)
            pc.paragraph_format.space_after = Pt(8)
            fnum = f"{chapter_num}.{fig_seq}" if num_cfg.get("figure_number_scheme", "chapter_dot_seq") == "chapter_dot_seq" else str(fig_seq)
            _set_run_font(pc.add_run(f"{lbl['fig_lbl']} {fnum} "), font_name, table_pt, bold=True)
            _add_inline_rich(pc, cap, font_name, table_pt)
            i += 1
            continue

        # Table caption line (e.g., **Tabel 2.1 Judul** or Tabel 2.1 ...)
        m_tcap = re.match(r"^\*\*(Tabel|Table)\s+[\d.]+\s*[:.]?\s*(.+?)\*\*$", stripped, re.I)
        if m_tcap:
            tbl_seq += 1
            tnum = f"{chapter_num}.{tbl_seq}" if num_cfg.get("table_number_scheme", "chapter_dot_seq") == "chapter_dot_seq" else str(tbl_seq)
            ptc = doc.add_paragraph()
            ptc.alignment = WD_ALIGN_PARAGRAPH.LEFT
            ptc.paragraph_format.first_line_indent = Cm(0)
            ptc.paragraph_format.keep_with_next = True
            ptc.paragraph_format.space_before = Pt(8)
            ptc.paragraph_format.space_after = Pt(3)
            _set_run_font(ptc.add_run(f"{lbl['table_lbl']} {tnum} "), font_name, table_pt, bold=True)
            _add_inline_rich(ptc, m_tcap.group(2).strip(), font_name, table_pt, base_bold=False)
            i += 1
            continue

        # Blockquote -> single-spaced indented direct quote
        if stripped.startswith(">"):
            qtxt = re.sub(r"^>\s*", "", stripped)
            pq = doc.add_paragraph()
            pq.alignment = align_body
            pq.paragraph_format.left_indent = Cm(1.0)
            pq.paragraph_format.first_line_indent = Cm(0)
            pq.paragraph_format.line_spacing = 1.0
            pq.paragraph_format.space_before = Pt(4)
            pq.paragraph_format.space_after = Pt(6)
            _add_inline_rich(pq, qtxt, font_name, max(10.0, body_pt - 1))
            i += 1
            continue

        # Bullet / numbered list
        m_li = re.match(r"^(?:[-*]|\d+[.)])\s+(.*)$", stripped)
        if m_li:
            pl = doc.add_paragraph()
            pl.alignment = align_body
            pl.paragraph_format.left_indent = Cm(0.9)
            pl.paragraph_format.first_line_indent = Cm(-0.45)
            pl.paragraph_format.line_spacing = ls_body
            pl.paragraph_format.space_after = Pt(2)
            bullet = stripped.split()[0] if stripped[0].isdigit() else "\u2022"
            _set_run_font(pl.add_run(f"{bullet} "), font_name, body_pt)
            _add_inline_rich(pl, m_li.group(1), font_name, body_pt)
            i += 1
            continue

        # Regular paragraph
        p = doc.add_paragraph()
        p.alignment = align_body
        p.paragraph_format.line_spacing = ls_body
        p.paragraph_format.first_line_indent = Cm(indent_cm)
        p.paragraph_format.space_after = Pt(float(geom.get("space_after_paragraph_pt", 0.0)))
        _add_inline_rich(p, stripped, font_name, body_pt)
        i += 1


def _build_bibliography(doc: Document, refs: list[str], profile: dict, lang: str, font_name: str, body_pt: float) -> None:
    cite = profile.get("citation_and_language", {})
    geom = profile.get("document_geometry", {})
    heading = cite.get("bibliography_heading") or UI_LABELS[lang]["bib_lbl"]
    hang_cm = float(cite.get("bibliography_hanging_indent_cm", 1.27))
    ls_bib = float(geom.get("line_spacing_bibliography", 1.0))

    _add_front_heading(doc, heading, font_name, body_pt)
    for ref in refs:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.left_indent = Cm(hang_cm)
        p.paragraph_format.first_line_indent = Cm(-hang_cm)
        p.paragraph_format.line_spacing = ls_bib
        p.paragraph_format.space_after = Pt(6)
        _add_inline_rich(p, ref.strip(), font_name, body_pt)


def _inject_zotero_pref(docx_path: pathlib.Path, csl_url: str, locale: str) -> None:
    custom_xml = (
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
        '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/custom-properties" '
        'xmlns:vt="http://schemas.openxmlformats.org/officeDocument/2006/docPropsVTypes">'
        '<property fmtid="{D5CDD505-2E9C-101B-9397-08002B2CF9AE}" pid="2" name="ZOTERO_PREF_1">'
        f'<vt:lpwstr>{html.escape(json.dumps({"style": {"id": csl_url, "hasBibliography": 1, "bibliographyStyleHasBeenSet": 1}, "locale": locale}))}</vt:lpwstr>'
        "</property></Properties>"
    ).encode("utf-8")

    tmp = docx_path.with_suffix(".tmp.docx")
    with zipfile.ZipFile(docx_path, "r") as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "[Content_Types].xml" and b"docProps/custom.xml" not in data:
                root = etree.fromstring(data)
                ov = etree.SubElement(root, f"{{{CT_NS}}}Override")
                ov.set("PartName", "/docProps/custom.xml")
                ov.set("ContentType", "application/vnd.openxmlformats-officedocument.custom-properties+xml")
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            elif item.filename == "_rels/.rels" and b"docProps/custom.xml" not in data:
                root = etree.fromstring(data)
                rel = etree.SubElement(root, f"{{{RELS_NS}}}Relationship")
                rel.set("Id", "rIdZotCustom")
                rel.set("Type", "http://schemas.openxmlformats.org/officeDocument/2006/relationships/custom-properties")
                rel.set("Target", "docProps/custom.xml")
                data = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone="yes")
            if item.filename != "docProps/custom.xml":
                zout.writestr(item, data)
        zout.writestr("docProps/custom.xml", custom_xml)
    tmp.replace(docx_path)


def _set_core_metadata(doc: Document, author: str, title: str) -> None:
    clean_author = "Thesis Author" if _is_placeholder(author) else author.strip()
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    cp = doc.core_properties
    cp.author = clean_author
    cp.last_modified_by = clean_author
    cp.title = title
    cp.created = now
    cp.modified = now


def main() -> None:
    parser = argparse.ArgumentParser(description="Universal bilingual Thesis/Proposal DOCX builder (agy-skripsi-gent).")
    parser.add_argument("--config", type=pathlib.Path, default=pathlib.Path("thesis_config.json"))
    parser.add_argument("--profile", type=pathlib.Path, default=pathlib.Path("00. Pedoman Kampus/university_profile.json"))
    parser.add_argument("--mode", choices=["proposal", "thesis"], default="thesis")
    parser.add_argument("--out", type=pathlib.Path, default=None)
    parser.add_argument("--force", action="store_true", help="Overwrite manually edited DOCX after confirmation")
    args = parser.parse_args()

    cfg = _load_json(args.config)
    profile = _load_json(args.profile)
    lang = _lang_of(profile, cfg)
    ws_root = args.config.resolve().parent if args.config.exists() else pathlib.Path.cwd()

    # Check if user provided a campus .docx template -> clone_template delegation
    tpl_docx = profile.get("sources", {}).get("thesis_template_docx") or cfg.get("paths", {}).get("template_docx") or ""
    if tpl_docx and pathlib.Path(tpl_docx).exists() and str(cfg.get("build_mode", "auto")) in ("auto", "clone_template"):
        bp_path = ws_root / "03. Drafts" / "template_blueprint.json"
        bp_path.parent.mkdir(parents=True, exist_ok=True)
        print(f"[INFO] Delegating to clone_template engine using {tpl_docx}")
        subprocess.run([sys.executable, str(SCRIPT_DIR / "inspect_docx_template.py"), tpl_docx, "--out", str(bp_path)], check=True)
        cmd = [sys.executable, str(SCRIPT_DIR / "build_paper_docx.py"), "--config", str(args.config), "--blueprint", str(bp_path)]
        if args.force:
            cmd.append("--force")
        subprocess.run(cmd, check=True)
        return

    out_rel = cfg.get("paths", {}).get("output_proposal_docx" if args.mode == "proposal" else "output_skripsi_docx")
    out_path = args.out or pathlib.Path(out_rel or f"04. Output DOCX/{args.mode.capitalize()}.docx")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    check_overwrite_allowed(out_path, ws_root, force=args.force)

    geom = profile.get("document_geometry", {})
    pg = profile.get("page_numbering", {})
    lims = profile.get("structure_and_limits", {})
    cite = profile.get("citation_and_language", {})
    font_name = geom.get("font_family", "Times New Roman")
    body_pt = float(geom.get("font_size_body_pt", 12.0))

    doc = Document()
    _configure_styles(doc, profile)
    if geom.get("duplex_mirror_margins"):
        _enable_mirror_margins(doc)
    _enable_update_fields_on_open(doc)

    # Section 0: Cover (unnumbered)
    _apply_section_geometry(doc.sections[0], profile, is_chapter_first=False)
    _place_page_num(doc.sections[0], "none", font_name, body_pt)
    _build_cover(doc, profile, cfg, args.mode, lang, font_name, body_pt)

    # Section 1: Front matter (lower roman)
    fm_sec = doc.add_section(WD_SECTION.NEW_PAGE)
    _apply_section_geometry(fm_sec, profile, is_chapter_first=False)
    fm_fmt = "lowerRoman" if pg.get("frontmatter_style", "lower_roman") == "lower_roman" else "decimal"
    _set_page_num_format(fm_sec, fm_fmt, start=2 if pg.get("cover_numbered") else 1)
    _place_page_num(fm_sec, pg.get("frontmatter_position", "bottom_center"), font_name, body_pt)

    fm_order = lims.get("frontmatter_proposal" if args.mode == "proposal" else "frontmatter_thesis") or [
        "pengesahan", "pernyataan_keaslian", "abstrak_id", "abstract_en",
        "kata_pengantar", "daftar_isi", "daftar_tabel", "daftar_gambar", "daftar_lampiran",
    ]
    lbl = UI_LABELS[lang]
    rendered_any_fm = False
    for item in fm_order:
        if item == "cover":
            continue
        if rendered_any_fm:
            doc.add_page_break()
        rendered_any_fm = True
        if item in ("pengesahan", "persetujuan_proposal"):
            _build_pengesahan(doc, profile, cfg, args.mode, lang, font_name, body_pt)
        elif item == "pernyataan_keaslian":
            _build_keaslian(doc, profile, cfg, lang, font_name, body_pt)
        elif item == "abstrak_id":
            txt = _read_md_file(cfg.get("skripsi", {}).get("abstrak_file"))
            _build_abstract_page(doc, lbl["abstrak_id"], lbl["keywords_id"], txt, cfg.get("skripsi", {}).get("kata_kunci", ""), profile, font_name, body_pt)
        elif item == "abstract_en":
            txt_en = _read_md_file(cfg.get("skripsi", {}).get("abstract_en_file"))
            if txt_en:
                _build_abstract_page(doc, lbl["abstract_en"], lbl["keywords_en"], txt_en, cfg.get("skripsi", {}).get("keywords_en", ""), profile, font_name, body_pt)
        elif item == "kata_pengantar":
            _build_kata_pengantar(doc, cfg, profile, lang, font_name, body_pt)
        elif item == "daftar_isi":
            _add_toc_page(doc, lbl["toc"], 'TOC \\o "1-4" \\h \\z \\u', "[Right-click -> Update Field in Microsoft Word]", font_name, body_pt)
        elif item == "daftar_tabel":
            _add_toc_page(doc, lbl["lot"], 'TOC \\h \\z \\c "Table"', "[Right-click -> Update Field in Microsoft Word]", font_name, body_pt)
        elif item == "daftar_gambar":
            _add_toc_page(doc, lbl["lof"], 'TOC \\h \\z \\c "Figure"', "[Right-click -> Update Field in Microsoft Word]", font_name, body_pt)
        elif item == "daftar_lampiran":
            _add_toc_page(doc, lbl["loa"], 'TOC \\h \\z \\c "Appendix"', "[Right-click -> Update Field in Microsoft Word]", font_name, body_pt)
        elif item == "daftar_singkatan":
            _add_front_heading(doc, lbl["glossary"], font_name, body_pt)

    # Chapters (each starts on its own section for chapter_first_page_top_margin_cm & page num pos)
    chapters_cfg = cfg.get("paths", {}).get("chapters") or (
        lims.get("chapters_proposal") if args.mode == "proposal" else lims.get("chapters_thesis")
    ) or []
    if args.mode == "proposal":
        chapters_cfg = [c for c in chapters_cfg if int(c.get("num", 1)) <= 3]

    body_pos = pg.get("body_position", "top_right")
    ch1_pos = pg.get("chapter_first_page_position", "bottom_center")
    for idx, ch in enumerate(chapters_cfg):
        sec = doc.add_section(WD_SECTION.NEW_PAGE)
        content_w = _apply_section_geometry(sec, profile, is_chapter_first=True)
        _set_page_num_format(sec, "decimal", start=1 if idx == 0 else None)
        _place_page_num(sec, body_pos, font_name, body_pt, first_page_pos=ch1_pos)
        md_txt = _read_md_file(ch.get("md"))
        _render_chapter(doc, int(ch.get("num", idx + 1)), ch.get("title", ""), md_txt, profile, cfg, lang, content_w)

    # References / Daftar Pustaka
    refs_list = cfg.get("references") or []
    bib_file = cfg.get("paths", {}).get("references_md")
    if not refs_list and bib_file and pathlib.Path(bib_file).exists():
        refs_list = [ln.strip() for ln in pathlib.Path(bib_file).read_text(encoding="utf-8-sig").splitlines() if ln.strip() and not ln.startswith("#")]
    if refs_list:
        rsec = doc.add_section(WD_SECTION.NEW_PAGE)
        _apply_section_geometry(rsec, profile, is_chapter_first=True)
        _place_page_num(rsec, body_pos, font_name, body_pt, first_page_pos=ch1_pos)
        _build_bibliography(doc, refs_list, profile, lang, font_name, body_pt)

    _set_core_metadata(doc, cfg.get("mahasiswa", {}).get("nama", ""), cfg.get("skripsi", {}).get("judul", "Thesis"))
    doc.save(str(out_path))

    # Inject Zotero CSL preference when provider == zotero
    provider = str(cfg.get("zotero", {}).get("provider") or "none").lower()
    if provider == "zotero":
        csl_url = cite.get("csl_url") or cfg.get("zotero", {}).get("style") or "http://www.zotero.org/styles/apa"
        locale = cfg.get("zotero", {}).get("locale") or ("en-US" if lang == "en" else "id-ID")
        _inject_zotero_pref(out_path, csl_url, locale)

    record_output(out_path, ws_root, generator="build_thesis_docx.py")
    print(f"[OK] Built {out_path} (mode={args.mode}, lang={lang}, scheme={profile.get('numbering_and_headings', {}).get('subchapter_scheme', 'decimal_nested')}, provider={provider})")


if __name__ == "__main__":
    main()
