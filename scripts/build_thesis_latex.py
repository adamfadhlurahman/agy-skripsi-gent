#!/usr/bin/env python3
"""Universal LaTeX / Overleaf bundle wrapper for agy-skripsi-gent.

Reads `university_profile.json` + `thesis_config.json`, inspects any user-supplied
`.tex/.cls/.bst` university template bundle inside `00. Pedoman Kampus/`, and builds
an Overleaf-ready `.zip` (plus local PDF compile when TeX Live/MiKTeX is available).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import subprocess
import sys

SCRIPT_DIR = pathlib.Path(__file__).resolve().parent


def main() -> None:
    parser = argparse.ArgumentParser(description="Build LaTeX/Overleaf thesis package using university template.")
    parser.add_argument("--config", type=pathlib.Path, default=pathlib.Path("thesis_config.json"))
    parser.add_argument("--profile", type=pathlib.Path, default=pathlib.Path("00. Pedoman Kampus/university_profile.json"))
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args()

    profile = json.loads(args.profile.read_text(encoding="utf-8-sig")) if args.profile.exists() else {}
    tex_dir = profile.get("sources", {}).get("thesis_template_latex_dir") or ""
    ws_root = args.config.resolve().parent if args.config.exists() else pathlib.Path.cwd()
    bp_path = ws_root / "03. Drafts" / "latex_blueprint.json"
    bp_path.parent.mkdir(parents=True, exist_ok=True)

    if tex_dir and pathlib.Path(tex_dir).exists():
        subprocess.run([sys.executable, str(SCRIPT_DIR / "inspect_latex_template.py"), tex_dir, "--out", str(bp_path)], check=True)

    cmd = [sys.executable, str(SCRIPT_DIR / "build_paper_latex.py"), "--config", str(args.config)]
    if bp_path.exists():
        cmd += ["--blueprint", str(bp_path)]
    if args.force:
        cmd.append("--force")
    subprocess.run(cmd, check=True)


if __name__ == "__main__":
    main()
