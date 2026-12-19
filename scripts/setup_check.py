#!/usr/bin/env python3
"""Environment, template, and campus-profile readiness check for agy-skripsi-gent."""

from __future__ import annotations

import importlib.util
import json
import pathlib
import shutil
import sys

REQUIRED_PKGS = {
    "docx": "python-docx",
    "lxml": "lxml",
    "pptx": "python-pptx",
    "PIL": "Pillow",
}
OPTIONAL_PKGS = {
    "matplotlib": "matplotlib",
    "pandas": "pandas",
    "numpy": "numpy",
    "pymupdf": "pymupdf",
}


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    print("=== AGY-SKRIPSI-GENT READINESS CHECK ===")
    print(f"Workspace : {root}")
    print(f"Python    : {sys.version.split()[0]}")

    missing_req = [pip for mod, pip in REQUIRED_PKGS.items() if importlib.util.find_spec(mod) is None]
    missing_opt = [pip for mod, pip in OPTIONAL_PKGS.items() if importlib.util.find_spec(mod) is None]
    tex_bin = shutil.which("latexmk") or shutil.which("pdflatex") or shutil.which("xelatex")

    print(f"Core pkgs : {'OK' if not missing_req else 'MISSING -> ' + ', '.join(missing_req)}")
    print(f"Opt pkgs  : {'OK' if not missing_opt else 'Not installed -> ' + ', '.join(missing_opt)}")
    print(f"LaTeX CLI : {tex_bin if tex_bin else 'Not installed (Overleaf ZIP mode works out of the box)'}")

    skills_dir = root / ".agents" / "skills"
    scripts_dir = root / "scripts"
    skills = [p for p in skills_dir.iterdir() if p.is_dir()] if skills_dir.exists() else []
    scripts = [p for p in scripts_dir.iterdir() if p.is_file()] if scripts_dir.exists() else []
    print(f"Skills    : {len(skills)} active")
    print(f"Scripts   : {len(scripts)} files")

    profile_path = root / "00. Pedoman Kampus" / "university_profile.json"
    if profile_path.exists():
        try:
            prof = json.loads(profile_path.read_text(encoding="utf-8-sig"))
            ver = prof.get("verified_by_user", False)
            uni = prof.get("institution", {}).get("nama_universitas", "-")
            lang = prof.get("institution", {}).get("bahasa_utama", "id")
            scheme = prof.get("numbering_and_headings", {}).get("subchapter_scheme", "decimal_nested")
            print(f"Profile   : FOUND ({uni}, lang={lang}, scheme={scheme}, verified={ver})")
        except Exception as exc:
            print(f"Profile   : INVALID JSON ({exc})")
    else:
        print("Profile   : NOT SET (run Phase 0A intake before drafting)")

    if missing_req:
        print("STATUS: Install missing core packages via scripts/setup.ps1 or scripts/setup.sh.")
        return 1
    print("STATUS: All core components are ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
