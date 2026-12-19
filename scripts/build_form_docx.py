#!/usr/bin/env python3
"""Universal, bilingual (ID/EN) administrative form DOCX builder for agy-skripsi-gent.

Supported modes (`--mode`):
  - proposal_consultation : Standalone consultation log table for Thesis Proposal (no outer frame)
  - thesis_consultation   : Standalone consultation log table for Complete Thesis / Skripsi
  - sempro_approval       : Seminar Proposal approval & examiner sign-off sheet
  - pengesahan_standalone : Standalone Approval Sheet (1, 2, or 3+ signatories with NIP/NIDN/NIDK)

All labels, institution headers, ID labels (NIM/NPM/NRP), signatory roles, font,
margins, minimum consultation thresholds, and TTE notes come from
`university_profile.json` and `thesis_config.json`.
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from datetime import datetime, timezone

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn
from docx.shared import Cm, Pt, RGBColor

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from output_guard import check_overwrite_allowed, record_output


LABELS = {
    "id": {
        "proposal_title": "FORMULIR KONSULTASI PENYUSUNAN PROPOSAL SKRIPSI",
        "thesis_title": "FORMULIR KONSULTASI PENYUSUNAN SKRIPSI",
        "sempro_title": "LEMBAR PERSETUJUAN SEMINAR PROPOSAL",
        "pengesahan_title": "LEMBAR PENGESAHAN",
        "name": "Nama",
        "prodi": "Program Studi",
        "faculty": "Fakultas",
        "thesis_label": "Judul Penelitian",
        "advisor": "Dosen Pembimbing",
        "no": "No.",
        "topic": "Kegiatan / Pembahasan",
        "date": "Tanggal Pelaksanaan",
        "sign": "Paraf / Tanda Tangan",
        "student_decl_prop": "Dengan ini saya menyatakan bahwa lembar konsultasi penyusunan proposal ini telah diisi dengan sebenar-benarnya dan dapat dipertanggungjawabkan.",
        "student_decl_thesis": "Dengan ini saya menyatakan bahwa lembar konsultasi penyusunan tugas akhir ini telah diisi dengan sebenar-benarnya dan dapat dipertanggungjawabkan.",
        "student_role": "Mahasiswa",
        "tte_note": "Ditandatangani secara elektronik",
        "warn_min": "[PERINGATAN PEDOMAN] Baru tercatat {n} sesi bimbingan. Profil kampus mensyaratkan minimal {m} sesi.",
        "warn_pronoun": "[PERINGATAN GAYA] Baris {i} mengandung kata ganti terlarang ({hits}). Gunakan narasi objektif tanpa kata ganti orang pertama/kedua.",
        "examiner_head": "Tim Penguji / Pembahas",
        "examiner_note": "Catatan / Keputusan Seminar Proposal",
        "decision_opts": "[ ] Disetujui tanpa revisi    [ ] Disetujui dengan revisi minor    [ ] Disetujui dengan revisi mayor    [ ] Mengulang",
        "approving": "Menyetujui,",
        "knowing": "Mengetahui,",
        "date_place": "{kota}, {tanggal}",
    },
    "en": {
        "proposal_title": "THESIS PROPOSAL SUPERVISION LOG",
        "thesis_title": "THESIS SUPERVISION LOG",
        "sempro_title": "PROPOSAL SEMINAR APPROVAL SHEET",
        "pengesahan_title": "APPROVAL SHEET",
        "name": "Name",
        "prodi": "Study Program",
        "faculty": "Faculty",
        "thesis_label": "Thesis Title",
        "advisor": "Supervisor",
        "no": "No.",
        "topic": "Discussion / Progress Summary",
        "date": "Date",
        "sign": "Signature / Initials",
        "student_decl_prop": "I hereby declare that this proposal supervision log has been completed accurately and truthfully.",
        "student_decl_thesis": "I hereby declare that this thesis supervision log has been completed accurately and truthfully.",
        "student_role": "Student",
        "tte_note": "Electronically signed",
        "warn_min": "[GUIDELINE WARNING] Only {n} supervision sessions recorded. Your campus profile requires at least {m}.",
        "warn_pronoun": "[STYLE WARNING] Row {i} contains informal pronouns ({hits}). Keep entries concise and objective.",
        "examiner_head": "Examiner / Reviewer Panel",
        "examiner_note": "Notes / Proposal Seminar Decision",
        "decision_opts": "[ ] Approved without revisions    [ ] Minor revisions    [ ] Major revisions    [ ] Re-present",
        "approving": "Approved by,",
        "knowing": "Acknowledged by,",
        "date_place": "{kota}, {tanggal}",
    },
}

PLACEHOLDER_RE = re.compile(r"^\[.*\]$")


def _load_json(path: pathlib.Path | None) -> dict:
    if path is None or not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8-sig"))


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


def _set_table_borders(table, sz: int = 4, color: str = "000000", none: bool = False) -> None:
    tblPr = table._tbl.tblPr
    old = tblPr.find(qn("w:tblBorders"))
    if old is not None:
        tblPr.remove(old)
    if none:
        xml = (
            f'<w:tblBorders {nsdecls("w")}>'
            + "".join(f'<w:{e} w:val="none"/>' for e in ("top", "left", "bottom", "right", "insideH", "insideV"))
            + "</w:tblBorders>"
        )
    else:
        xml = (
            f'<w:tblBorders {nsdecls("w")}>'
            + "".join(
                f'<w:{e} w:val="single" w:sz="{sz}" w:space="0" w:color="{color}"/>'
                for e in ("top", "left", "bottom", "right", "insideH", "insideV")
            )
            + "</w:tblBorders>"
        )
    tblPr.append(parse_xml(xml))


def _set_cell_padding(cell, top_tw: int = 80, bottom_tw: int = 80, left_tw: int = 110, right_tw: int = 110) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    old = tcPr.find(qn("w:tcMar"))
    if old is not None:
        tcPr.remove(old)
    tcPr.append(
        parse_xml(
            f'<w:tcMar {nsdecls("w")}>'
            f'<w:top w:w="{top_tw}" w:type="dxa"/>'
            f'<w:left w:w="{left_tw}" w:type="dxa"/>'
            f'<w:bottom w:w="{bottom_tw}" w:type="dxa"/>'
            f'<w:right w:w="{right_tw}" w:type="dxa"/>'
            f"</w:tcMar>"
        )
    )


def _repeat_header(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:tblHeader"))


def _cant_split(row) -> None:
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def _set_metadata(doc: Document, author: str, title: str) -> None:
    clean_author = "Thesis Author" if not author or PLACEHOLDER_RE.match(author.strip()) else author.strip()
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    cp = doc.core_properties
    cp.author = clean_author
    cp.last_modified_by = clean_author
    cp.title = title
    cp.created = now
    cp.modified = now


def _add_kop(doc: Document, profile: dict, font_name: str, logo_path: str | None = None) -> None:
    inst = profile.get("institution", {})
    kop_lines = [ln.strip() for ln in inst.get("kop_surat_lines", []) if ln and not PLACEHOLDER_RE.match(ln.strip())]
    if not kop_lines:
        uni = inst.get("nama_universitas", "")
        fac = inst.get("fakultas", "")
        kop_lines = [x.upper() for x in (uni, fac) if x and not PLACEHOLDER_RE.match(x.strip())]
    if not kop_lines:
        return

    tbl = doc.add_table(rows=1, cols=2 if (logo_path and pathlib.Path(logo_path).exists()) else 1)
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    _set_table_borders(tbl, none=True)
    if len(tbl.columns) == 2:
        c0, c1 = tbl.rows[0].cells
        c0.width = Cm(2.2)
        c1.width = Cm(13.8)
        c0.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p0 = c0.paragraphs[0]
        p0.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p0.add_run().add_picture(str(logo_path), width=Cm(1.8))
        text_cell = c1
    else:
        text_cell = tbl.rows[0].cells[0]
    text_cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
    p = text_cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    for idx, ln in enumerate(kop_lines):
        if idx > 0:
            p.add_run("\n")
        _set_run_font(p.add_run(ln), font_name, 11 if idx < len(kop_lines) - 1 else 10, bold=(idx < 2))

    sep = doc.add_paragraph()
    sep.paragraph_format.space_before = Pt(2)
    sep.paragraph_format.space_after = Pt(10)
    pPr = sep._p.get_or_add_pPr()
    pPr.append(
        parse_xml(
            f'<w:pBdr {nsdecls("w")}>'
            '<w:bottom w:val="double" w:sz="6" w:space="1" w:color="000000"/>'
            "</w:pBdr>"
        )
    )


def _add_identity_grid(doc: Document, rows: list[tuple[str, str]], font_name: str, size_pt: float) -> None:
    tbl = doc.add_table(rows=len(rows), cols=3)
    tbl.alignment = WD_TABLE_ALIGNMENT.LEFT
    tbl.autofit = False
    _set_table_borders(tbl, none=True)
    widths = [Cm(4.2), Cm(0.4), Cm(11.4)]
    for r_idx, (k, v) in enumerate(rows):
        row = tbl.rows[r_idx]
        _cant_split(row)
        for c_idx, txt in enumerate((k, ":", v)):
            cell = row.cells[c_idx]
            cell.width = widths[c_idx]
            _set_cell_padding(cell, 30, 30, 20, 20)
            p = cell.paragraphs[0]
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            _set_run_font(p.add_run(txt), font_name, size_pt, bold=(c_idx == 2 and k == "Judul Penelitian"))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


def _sign_block_cell(cell, role: str, name: str, id_label: str, id_val: str, font_name: str, size_pt: float, tte: bool, tte_text: str, prefix: str = "") -> None:
    p = cell.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.line_spacing = 1.15
    if prefix:
        _set_run_font(p.add_run(prefix + "\n"), font_name, size_pt)
    _set_run_font(p.add_run(role + ","), font_name, size_pt)

    for _ in range(4 if tte else 5):
        ps = cell.add_paragraph()
        ps.paragraph_format.space_before = Pt(0)
        ps.paragraph_format.space_after = Pt(0)
        ps.paragraph_format.line_spacing = 1.0
        _set_run_font(ps.add_run(" "), font_name, size_pt)

    if tte:
        pt = cell.add_paragraph()
        pt.paragraph_format.space_after = Pt(2)
        _set_run_font(pt.add_run(tte_text), font_name, max(8.5, size_pt - 2), color=RGBColor(140, 140, 140))

    pn = cell.add_paragraph()
    pn.paragraph_format.space_after = Pt(0)
    pn.paragraph_format.line_spacing = 1.15
    _set_run_font(pn.add_run(name), font_name, size_pt, bold=True)
    if id_val:
        pn.add_run("\n")
        _set_run_font(pn.add_run(f"{id_label}. {id_val}" if id_label else id_val), font_name, size_pt)


def _configure_doc(profile: dict) -> tuple[Document, str, float, str]:
    geom = profile.get("document_geometry", {})
    font_name = geom.get("font_family", "Arial")
    size_pt = min(11.0, float(geom.get("font_size_body_pt", 11.0)))
    doc = Document()
    sec = doc.sections[0]
    paper = str(geom.get("paper_size", "A4")).upper()
    if paper == "LETTER":
        sec.page_width, sec.page_height = Cm(21.59), Cm(27.94)
    else:
        sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(2.0)
    sec.left_margin = Cm(2.5)
    sec.right_margin = Cm(2.5)
    return doc, font_name, size_pt, paper


def _build_consultation(doc: Document, mode: str, profile: dict, cfg: dict, log_data: dict, lang: str, font_name: str, size_pt: float) -> list[str]:
    lbl = LABELS[lang]
    inst = profile.get("institution", {})
    mhs = cfg.get("mahasiswa", {})
    pemb = cfg.get("pembimbing", {})
    lims = profile.get("structure_and_limits", {})
    cite = profile.get("citation_and_language", {})
    id_label = inst.get("student_id_label", "NIM")
    tte = bool(cite.get("signature_tte_enabled", False))
    tte_text = cite.get("tte_label_text", lbl["tte_note"])

    _add_kop(doc, profile, font_name, inst.get("logo_path") or None)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(12)
    title_str = lbl["proposal_title"] if mode == "proposal_consultation" else lbl["thesis_title"]
    _set_run_font(p_title.add_run(title_str), font_name, size_pt + 1, bold=True)

    advisors = log_data.get("advisors") or []
    adv_str = ", ".join(advisors) if advisors else pemb.get("dosen_pembimbing", "-")
    id_rows = [
        (lbl["name"], mhs.get("nama", "")),
        (id_label, mhs.get("nim") or mhs.get("npm") or ""),
        (lbl["prodi"], mhs.get("prodi") or inst.get("program_studi", "")),
        (lbl["thesis_label"], cfg.get("skripsi", {}).get("judul", "")),
        (lbl["advisor"], adv_str),
    ]
    _add_identity_grid(doc, id_rows, font_name, size_pt)

    sessions = log_data.get("sessions") or []
    warnings: list[str] = []
    min_req = int(lims.get("min_proposal_consultations", 3) if mode == "proposal_consultation" else lims.get("min_thesis_consultations", 8))
    if len(sessions) < min_req:
        warnings.append(lbl["warn_min"].format(n=len(sessions), m=min_req))

    banned = cite.get("banned_pronouns") or (["saya", "aku", "kami", "kita", "anda", "kamu"] if lang == "id" else ["i", "we", "you", "my", "our"])
    pronoun_re = re.compile(r"\b(" + "|".join(re.escape(w) for w in banned) + r")\b", re.I)

    table = doc.add_table(rows=1, cols=4)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False
    _set_table_borders(table, sz=4, color="000000")
    col_widths = [Cm(1.3), Cm(8.6), Cm(3.2), Cm(2.9)]
    hdr = table.rows[0]
    _repeat_header(hdr)
    _cant_split(hdr)
    for i, text in enumerate((lbl["no"], lbl["topic"], lbl["date"], lbl["sign"])):
        cell = hdr.cells[i]
        cell.width = col_widths[i]
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        _set_cell_padding(cell, 90, 90, 90, 90)
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="EFEFEF"/>')
        cell._tc.get_or_add_tcPr().append(shd)
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_after = Pt(0)
        _set_run_font(p.add_run(text), font_name, size_pt - 0.5, bold=True)

    for idx, sess in enumerate(sessions, start=1):
        row = table.add_row()
        _cant_split(row)
        topic = str(sess.get("pembahasan") or sess.get("summary") or "").strip()
        hits = sorted(set(m.group(0).lower() for m in pronoun_re.finditer(topic)))
        if hits:
            warnings.append(lbl["warn_pronoun"].format(i=idx, hits=", ".join(hits)))
        vals = (str(idx), topic, str(sess.get("tanggal") or sess.get("date") or ""), "")
        aligns = (WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.JUSTIFY, WD_ALIGN_PARAGRAPH.CENTER, WD_ALIGN_PARAGRAPH.CENTER)
        for ci, (val, al) in enumerate(zip(vals, aligns)):
            cell = row.cells[ci]
            cell.width = col_widths[ci]
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP if ci == 1 else WD_ALIGN_VERTICAL.CENTER
            _set_cell_padding(cell, 80, 80, 95, 95)
            p = cell.paragraphs[0]
            p.alignment = al
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.15
            _set_run_font(p.add_run(val), font_name, size_pt - 0.5)

    p_decl = doc.add_paragraph()
    p_decl.paragraph_format.space_before = Pt(14)
    p_decl.paragraph_format.space_after = Pt(12)
    p_decl.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    decl_key = "student_decl_prop" if mode == "proposal_consultation" else "student_decl_thesis"
    _set_run_font(p_decl.add_run(lbl[decl_key]), font_name, size_pt - 0.5)

    sig_tbl = doc.add_table(rows=1, cols=2)
    sig_tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    sig_tbl.autofit = False
    _set_table_borders(sig_tbl, none=True)
    sig_tbl.rows[0].cells[0].width = Cm(8.5)
    sig_tbl.rows[0].cells[1].width = Cm(7.5)
    kota = inst.get("kota_kampus", "")
    tgl = log_data.get("tanggal_ttd") or datetime.now().strftime("%d %B %Y")
    prefix = lbl["date_place"].format(kota=kota, tanggal=tgl) if kota else tgl
    _sign_block_cell(
        sig_tbl.rows[0].cells[1],
        lbl["student_role"],
        mhs.get("nama", ""),
        id_label,
        mhs.get("nim") or mhs.get("npm") or "",
        font_name,
        size_pt - 0.5,
        tte,
        tte_text,
        prefix=prefix,
    )
    return warnings


def _build_pengesahan_or_sempro(doc: Document, mode: str, profile: dict, cfg: dict, log_data: dict, lang: str, font_name: str, size_pt: float) -> list[str]:
    lbl = LABELS[lang]
    inst = profile.get("institution", {})
    mhs = cfg.get("mahasiswa", {})
    cite = profile.get("citation_and_language", {})
    forms = profile.get("administrative_forms", {})
    id_label = inst.get("student_id_label", "NIM")
    tte = bool(cite.get("signature_tte_enabled", False))
    tte_text = cite.get("tte_label_text", lbl["tte_note"])

    _add_kop(doc, profile, font_name, inst.get("logo_path") or None)

    p_title = doc.add_paragraph()
    p_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_title.paragraph_format.space_after = Pt(12)
    _set_run_font(p_title.add_run(lbl["sempro_title"] if mode == "sempro_approval" else lbl["pengesahan_title"]), font_name, size_pt + 1, bold=True)

    _add_identity_grid(
        doc,
        [
            (lbl["name"], mhs.get("nama", "")),
            (id_label, mhs.get("nim") or mhs.get("npm") or ""),
            (lbl["prodi"], mhs.get("prodi") or inst.get("program_studi", "")),
            (lbl["faculty"], inst.get("fakultas", "")),
            (lbl["thesis_label"], cfg.get("skripsi", {}).get("judul", "")),
        ],
        font_name,
        size_pt,
    )

    if mode == "sempro_approval":
        p_dec = doc.add_paragraph()
        p_dec.paragraph_format.space_after = Pt(8)
        _set_run_font(p_dec.add_run(lbl["examiner_note"] + ":\n"), font_name, size_pt, bold=True)
        _set_run_font(p_dec.add_run(lbl["decision_opts"]), font_name, size_pt - 0.5)
        box = doc.add_table(rows=1, cols=1)
        box.alignment = WD_TABLE_ALIGNMENT.CENTER
        box.autofit = False
        _set_table_borders(box, sz=4, color="888888")
        c = box.rows[0].cells[0]
        c.width = Cm(16.0)
        _set_cell_padding(c, 120, 120, 120, 120)
        _set_run_font(c.paragraphs[0].add_run(log_data.get("catatan_sempro", "\n\n\n")), font_name, size_pt - 0.5)
        doc.add_paragraph().paragraph_format.space_after = Pt(10)

    signatories = forms.get("pengesahan_signatories") or []
    if not signatories:
        pemb = cfg.get("pembimbing", {})
        signatories = [
            {"role": lbl["advisor"], "name": pemb.get("dosen_pembimbing", "-"), "id_label": "NIP/NIDN", "id_value": pemb.get("nip_pembimbing", "")},
            {"role": "Ketua Program Studi" if lang == "id" else "Head of Study Program", "name": pemb.get("ketua_prodi", "-"), "id_label": "NIP/NIDN", "id_value": pemb.get("nip_kaprodi", "")},
        ]

    # Pair signatories in rows of 2; single trailing signatory centered in middle column
    idx = 0
    while idx < len(signatories):
        remaining = len(signatories) - idx
        if remaining >= 2:
            t = doc.add_table(rows=1, cols=2)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            t.autofit = False
            _set_table_borders(t, none=True)
            for c_i in range(2):
                sg = signatories[idx + c_i]
                cell = t.rows[0].cells[c_i]
                cell.width = Cm(8.0)
                _set_cell_padding(cell, 80, 120, 60, 60)
                _sign_block_cell(
                    cell,
                    sg.get("role", ""),
                    sg.get("name", ""),
                    sg.get("id_label", "NIP/NIDN"),
                    sg.get("id_value", ""),
                    font_name,
                    size_pt - 0.5,
                    tte,
                    tte_text,
                    prefix=lbl["approving"] if idx == 0 else "",
                )
            idx += 2
        else:
            sg = signatories[idx]
            t = doc.add_table(rows=1, cols=3)
            t.alignment = WD_TABLE_ALIGNMENT.CENTER
            t.autofit = False
            _set_table_borders(t, none=True)
            t.rows[0].cells[0].width = Cm(4.0)
            mid = t.rows[0].cells[1]
            mid.width = Cm(8.0)
            t.rows[0].cells[2].width = Cm(4.0)
            _set_cell_padding(mid, 120, 80, 60, 60)
            _sign_block_cell(
                mid,
                sg.get("role", ""),
                sg.get("name", ""),
                sg.get("id_label", "NIP/NIDN"),
                sg.get("id_value", ""),
                font_name,
                size_pt - 0.5,
                tte,
                tte_text,
                prefix=lbl["knowing"],
            )
            idx += 1
    return []


def main() -> None:
    parser = argparse.ArgumentParser(description="Build universal campus administrative form DOCX.")
    parser.add_argument("--config", type=pathlib.Path, default=pathlib.Path("thesis_config.json"))
    parser.add_argument("--profile", type=pathlib.Path, default=pathlib.Path("00. Pedoman Kampus/university_profile.json"))
    parser.add_argument("--mode", choices=["proposal_consultation", "thesis_consultation", "sempro_approval", "pengesahan_standalone"], default="proposal_consultation")
    parser.add_argument("--input", type=pathlib.Path, default=None, help="JSON log file with sessions / sempro notes")
    parser.add_argument("--out", type=pathlib.Path, default=None, help="Output DOCX path")
    parser.add_argument("--force", action="store_true", help="Overwrite manually edited DOCX after explicit user confirmation")
    args = parser.parse_args()

    cfg = _load_json(args.config)
    profile = _load_json(args.profile)
    lang = _lang_of(profile, cfg)
    log_data = _load_json(args.input) if args.input else {}

    out_path = args.out or pathlib.Path("04. Output DOCX") / f"{args.mode}.docx"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    ws_root = args.config.resolve().parent if args.config.exists() else pathlib.Path.cwd()
    check_overwrite_allowed(out_path, ws_root, force=args.force)

    doc, font_name, size_pt, _ = _configure_doc(profile)
    if args.mode in ("proposal_consultation", "thesis_consultation"):
        warnings = _build_consultation(doc, args.mode, profile, cfg, log_data, lang, font_name, size_pt)
    else:
        warnings = _build_pengesahan_or_sempro(doc, args.mode, profile, cfg, log_data, lang, font_name, size_pt)

    title = LABELS[lang].get(args.mode, args.mode)
    _set_metadata(doc, cfg.get("mahasiswa", {}).get("nama", ""), title)
    doc.save(str(out_path))
    record_output(out_path, ws_root, generator="build_form_docx.py")
    print(f"[OK] Built {out_path} (mode={args.mode}, lang={lang})")
    for w in warnings:
        print(w)


if __name__ == "__main__":
    main()
