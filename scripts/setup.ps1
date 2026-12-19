# Automated Setup: agy-skripsi-gent (Windows PowerShell)
$ErrorActionPreference = "Stop"
Write-Host "=== Automated Setup: agy-skripsi-gent (Universal Thesis Kit) ===" -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Host "[ERROR] Python 3.10+ not found on PATH. Install Python and check 'Add Python to PATH'." -ForegroundColor Red
    exit 1
}

python -m pip install --upgrade pip --quiet
python -m pip install python-docx lxml python-pptx Pillow matplotlib numpy pandas --quiet

if (-not (Test-Path "thesis_config.json") -and (Test-Path "thesis_config.example.json")) {
    Copy-Item "thesis_config.example.json" "thesis_config.json"
    Write-Host "[OK] Created thesis_config.json from example." -ForegroundColor Green
}

if (-not (Test-Path "00. Pedoman Kampus/university_profile.json") -and (Test-Path "university_profile.example.json")) {
    Copy-Item "university_profile.example.json" "00. Pedoman Kampus/university_profile.json"
    Write-Host "[OK] Created 00. Pedoman Kampus/university_profile.json from example (confirm in Phase 0A)." -ForegroundColor Green
}

python scripts/setup_check.py
