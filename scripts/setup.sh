#!/usr/bin/env bash
set -euo pipefail
echo "=== Automated Setup: agy-skripsi-gent (Universal Thesis Kit) ==="

PY=$(command -v python3 || command -v python || true)
if [ -z "$PY" ]; then
  echo "[ERROR] Python 3.10+ not found."
  exit 1
fi

"$PY" -m pip install --upgrade pip --quiet
"$PY" -m pip install python-docx lxml python-pptx Pillow matplotlib numpy pandas --quiet

if [ ! -f "thesis_config.json" ] && [ -f "thesis_config.example.json" ]; then
  cp thesis_config.example.json thesis_config.json
  echo "[OK] Created thesis_config.json from example."
fi

if [ ! -f "00. Pedoman Kampus/university_profile.json" ] && [ -f "university_profile.example.json" ]; then
  mkdir -p "00. Pedoman Kampus"
  cp university_profile.example.json "00. Pedoman Kampus/university_profile.json"
  echo "[OK] Created 00. Pedoman Kampus/university_profile.json from example."
fi

"$PY" scripts/setup_check.py
