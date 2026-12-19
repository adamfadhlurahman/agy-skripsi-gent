#!/usr/bin/env python3
"""Non-destructive starter kit updater for existing agy-skripsi-gent workspaces.

Backs up `PROJECT_STATUS.md`, `thesis_config.json`, and `00. Pedoman Kampus/university_profile.json`
into `.kit_backup_<timestamp>/`, pulls latest scripts/skills/docs from GitHub `main`
without touching student drafts, literature, data, outputs, or campus PDFs, and runs `setup_check.py`.
"""

from __future__ import annotations

import datetime
import pathlib
import shutil
import subprocess
import sys
import tempfile
import urllib.request
import zipfile

REPO_ZIP_URL = "https://github.com/adamfadhlurahman/agy-skripsi-gent/archive/refs/heads/main.zip"
PROTECTED_DIRS = {
    "00. Pedoman Kampus",
    "01. Literature",
    "02. Data & Analysis",
    "03. Drafts",
    "04. Output DOCX",
    "05. Voice Reference",
    "06. Output PPTX",
    ".research",
}
PROTECTED_FILES = {"thesis_config.json", "PROJECT_STATUS.md", ".env"}


def main() -> int:
    root = pathlib.Path(__file__).resolve().parent.parent
    ts = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    backup = root / f".kit_backup_{ts}"
    backup.mkdir(parents=True, exist_ok=True)
    for rel in (
        "PROJECT_STATUS.md",
        "thesis_config.json",
        "00. Pedoman Kampus/university_profile.json",
        ".env",
    ):
        src = root / rel
        if src.exists():
            dst = backup / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
    print(f"[OK] Safety backup saved to {backup.name}/")

    with tempfile.TemporaryDirectory() as tmp:
        zpath = pathlib.Path(tmp) / "main.zip"
        urllib.request.urlretrieve(REPO_ZIP_URL, zpath)
        with zipfile.ZipFile(zpath, "r") as z:
            z.extractall(tmp)
        extracted_root = next(pathlib.Path(tmp).glob("agy-skripsi-gent-*"))
        for item in extracted_root.iterdir():
            if item.name in PROTECTED_DIRS or item.name in PROTECTED_FILES:
                continue
            target = root / item.name
            if item.is_dir():
                shutil.copytree(item, target, dirs_exist_ok=True)
            else:
                shutil.copy2(item, target)
    print("[OK] Updated core scripts, skills, rules, and docs safely.")
    return subprocess.call([sys.executable, str(root / "scripts" / "setup_check.py")])


if __name__ == "__main__":
    raise SystemExit(main())
