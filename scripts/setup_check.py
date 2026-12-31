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


def detect_research_apps() -> list[tuple[str, str]]:
    """Detect locally installed quantitative & qualitative research apps (optional)."""
    import glob as _glob
    import os as _os

    checks = [
        ("Stata", ["stata-mp", "stata-se", "stata-be", "stata"], [r"C:\Program Files\Stata*\Stata*.exe", "/Applications/Stata/*.app"]),
        ("SPSS", ["stats"], [r"C:\Program Files\IBM\SPSS*\Statistics\*\stats.exe", "/Applications/IBM SPSS Statistics*/SPSS Statistics.app"]),
        ("EViews", ["eviews"], [r"C:\Program Files\EViews*\EViews*.exe", r"C:\Program Files (x86)\EViews*\EViews*.exe"]),
        ("R", ["Rscript"], [r"C:\Program Files\R\R-*\bin\Rscript.exe", "/usr/local/bin/Rscript"]),
        ("RStudio", ["rstudio"], [r"C:\Program Files\RStudio\rstudio.exe", "/Applications/RStudio.app"]),
        ("jamovi", ["jamovi"], [r"C:\Program Files\jamovi*\bin\jamovi.exe", "/Applications/jamovi.app"]),
        ("JASP", ["jasp"], [r"C:\Program Files\JASP*\JASP.exe", "/Applications/JASP.app"]),
        ("SmartPLS", ["smartpls"], [r"C:\Program Files\SmartPLS*\SmartPLS*.exe", "/Applications/SmartPLS*.app"]),
        ("NVivo", ["nvivo"], [r"C:\Program Files\QSR\NVivo*\NVivo.exe", r"C:\Program Files\Lumivero\NVivo*\NVivo.exe", "/Applications/NVivo*.app"]),
        ("ATLAS.ti", ["atlasti"], [r"C:\Program Files\Scientific Software\ATLASti*\*.exe", "/Applications/ATLAS.ti*.app"]),
        ("MAXQDA", ["maxqda"], [r"C:\Program Files\MAXQDA*\MAXQDA*.exe", "/Applications/MAXQDA*.app"]),
        ("QualCoder", ["qualcoder"], [r"C:\Program Files\QualCoder*\*.exe", "/Applications/QualCoder*.app"]),
        ("Taguette", ["taguette"], []),
    ]
    found: list[tuple[str, str]] = []
    for label, bins, globs in checks:
        hit = None
        for b in bins:
            w = shutil.which(b)
            if w:
                hit = w
                break
        if not hit:
            for pat in globs:
                matches = sorted(_glob.glob(pat))
                if matches:
                    hit = matches[-1]
                    break
        if hit and _os.path.exists(hit):
            found.append((label, hit))
    return found


def print_research_apps_status() -> None:
    import importlib.util as _iu

    has_prs = _iu.find_spec("pyreadstat") is not None
    print("\nOptional Quant/Qual Bridges (docs/QUANT_QUAL_APPS.md):")
    print(f"   [{'OK' if has_prs else 'OPT'}] pyreadstat (native SPSS .sav / Stata .dta export via export_quant_bundle.py)")
    found = detect_research_apps()
    if found:
        names = ", ".join(name for name, _ in found)
        print(f"   [OK]  Detected apps: {names}")
    else:
        print("   [INFO] No desktop quant/qual apps detected (Layer 1 bundles + Python/R/REFI-QDA still work offline)")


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

    print_research_apps_status()

    if missing_req:
        print("STATUS: Install missing core packages via scripts/setup.ps1 or scripts/setup.sh.")
        return 1
    print("STATUS: All core components are ready.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
