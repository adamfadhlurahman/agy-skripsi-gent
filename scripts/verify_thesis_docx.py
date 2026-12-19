#!/usr/bin/env python3
"""Universal structural, metadata, live-field, and campus-profile verifier for thesis DOCX."""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import zipfile
from lxml import etree

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


def w(t: str) -> str:
    return f"{{{W_NS}}}{t}"


def verify_docx(
    docx_path: pathlib.Path,
    profile: dict,
    mode: str = "thesis",
    provider: str = "none",
    expected_author: str | None = None,
) -> list[str]:
    assert docx_path.exists(), f"Target DOCX missing: {docx_path}"
    cite = profile.get("citation_and_language", {})
    lims = profile.get("structure_and_limits", {})
    lang = str(profile.get("institution", {}).get("bahasa_utama") or "id").lower()
    is_en = lang.startswith("en")
    warnings: list[str] = []

    with zipfile.ZipFile(docx_path, "r") as z:
        if provider == "zotero":
            if "docProps/custom.xml" not in z.namelist():
                raise AssertionError("Missing docProps/custom.xml (ZOTERO_PREF_1)")
            custom_txt = z.read("docProps/custom.xml").decode("utf-8", errors="replace")
            assert "ZOTERO_PREF_1" in custom_txt, "Missing ZOTERO_PREF_1 in custom.xml"

        if "docProps/core.xml" in z.namelist():
            core = etree.fromstring(z.read("docProps/core.xml"))
            creator = (core.findtext("{http://purl.org/dc/elements/1.1/}creator") or "").strip()
            lmb = (core.findtext("{http://schemas.openxmlformats.org/package/2006/metadata/core-properties}lastModifiedBy") or "").strip()
            assert "python" not in creator.lower() and "python" not in lmb.lower(), f"Python leak in DOCX metadata: {creator!r} / {lmb!r}"
            if expected_author and not expected_author.startswith("["):
                assert creator == expected_author and lmb == expected_author, (
                    f"DOCX metadata mismatch: expected {expected_author!r}, got creator={creator!r}, lastModifiedBy={lmb!r}"
                )

        if "docProps/app.xml" in z.namelist():
            app_txt = z.read("docProps/app.xml").decode("utf-8", errors="replace")
            assert "python-docx" not in app_txt.lower(), "Unexpected python-docx marker in docProps/app.xml"

        doc = etree.fromstring(z.read("word/document.xml"))
        body = doc.find(w("body"))

        zot_items, zot_bibl, toc_fields, seq_fields = 0, 0, 0, 0
        stray_h1: list[str] = []
        paragraphs_text: list[str] = []

        for p in body.findall(f".//{w('p')}"):
            txt = "".join(t.text or "" for t in p.findall(f".//{w('t')}")).strip()
            if txt:
                paragraphs_text.append(txt)
            if re.match(r"^#{1,6}\s+\S", txt):
                stray_h1.append(txt)

            buf = None
            for el in p.iter():
                if el.tag == w("fldChar"):
                    ft = el.get(w("fldCharType"))
                    if ft == "begin":
                        buf = []
                    elif ft in ("separate", "end") and buf is not None:
                        ins = "".join(buf).strip()
                        buf = None
                        if "ADDIN ZOTERO_ITEM" in ins:
                            zot_items += 1
                        elif "ADDIN ZOTERO_BIBL" in ins:
                            zot_bibl += 1
                        elif ins.startswith("TOC ") or " TOC " in f" {ins} ":
                            toc_fields += 1
                        elif ins.startswith("SEQ ") or " SEQ " in f" {ins} ":
                            seq_fields += 1
                elif el.tag == w("instrText") and buf is not None and el.text:
                    buf.append(el.text)

        full_text = "\n".join(paragraphs_text)
        for bad_tok in ("Error! Bookmark not defined", "Error! Reference source not found"):
            assert bad_tok not in full_text, f"Unresolved Word error field: {bad_tok}"
        assert not stray_h1, f"Stray raw Markdown heading leaked into DOCX: {stray_h1[:5]}"
        assert "\u2014" not in full_text, "Forbidden em-dash (U+2014) found in DOCX output."

        if not is_en:
            banned = cite.get("banned_pronouns") or ["saya", "aku", "kami", "kita", "anda", "kamu"]
            # Allow banned pronouns only inside quotation marks? Keep simple strict scan on body prose excluding frontmatter statement
            scan_txt = re.sub(r"PERNYATAAN KEASLIAN.*?(?=ABSTRAK|ABSTRACT|KATA PENGANTAR|DAFTAR ISI|BAB\s+[I1])", "", full_text, flags=re.S | re.I)
            scan_txt = re.sub(r"KATA PENGANTAR.*?(?=DAFTAR ISI|BAB\s+[I1])", "", scan_txt, flags=re.S | re.I)
            pat = re.compile(r"\b(" + "|".join(re.escape(b) for b in banned) + r")\b", re.I)
            hits = pat.findall(scan_txt)
            if hits:
                warnings.append(f"[WARN] Banned pronouns in body text: {sorted(set(h.lower() for h in hits))}")

        placeholders = re.findall(r"(\[TBD\]|\[TODO\]|\[ISI\s+[^\]]+\]|lorem ipsum)", full_text, re.I)
        if placeholders:
            warnings.append(f"[WARN] Placeholder strings left in DOCX: {placeholders[:5]}")

        sects = doc.findall(f".//{w('sectPr')}")
        blips = [el for el in doc.iter() if el.tag.endswith("}blip")]
        max_abs = int(lims.get("abstract_max_words", 250))

        print(f"[PASS] {docx_path.name} (mode={mode}, lang={'en' if is_en else 'id'}, provider={provider}):")
        print(f"       - Sections: {len(sects)} | Images: {len(blips)} | Paragraphs: {len(paragraphs_text)}")
        print(f"       - Live fields: {toc_fields} TOC | {seq_fields} SEQ | {zot_items} ZOTERO_ITEM | {zot_bibl} ZOTERO_BIBL")
        print(f"       - Abstract limit configured: <= {max_abs} words | Em-dashes: 0")
        for wrn in warnings:
            print("       " + wrn)
    return warnings


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify universal built Proposal or Complete Thesis DOCX.")
    parser.add_argument("--docx", type=pathlib.Path, required=True, help="Path to output DOCX")
    parser.add_argument("--profile", type=pathlib.Path, default=pathlib.Path("00. Pedoman Kampus/university_profile.json"))
    parser.add_argument("--config", type=pathlib.Path, default=pathlib.Path("thesis_config.json"))
    parser.add_argument("--mode", choices=["proposal", "thesis"], default="thesis")
    args = parser.parse_args()

    profile = json.loads(args.profile.read_text(encoding="utf-8-sig")) if args.profile.exists() else {}
    cfg = json.loads(args.config.read_text(encoding="utf-8-sig")) if args.config.exists() else {}
    provider = str(cfg.get("zotero", {}).get("provider") or "none").lower()
    author = cfg.get("mahasiswa", {}).get("nama")
    verify_docx(args.docx, profile, mode=args.mode, provider=provider, expected_author=author)


if __name__ == "__main__":
    main()
