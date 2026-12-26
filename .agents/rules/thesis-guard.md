---
trigger: always_on
---

# Universal Thesis Guard (`agy-skripsi-gent`)

1. **Zero Hallucinated Campus Rules:** Never invent university margins, fonts, citation styles, heading schemes, or form requirements. Read `00. Pedoman Kampus/university_profile.json` first; flag anything inferred under `unverified_assumptions` and get user confirmation.
2. **Bilingual Parity (`id` & `en`):** Match `institution.bahasa_utama`. Indonesian drafts obey EYD V, zero `saya/aku/kami/kita/anda/kamu`, zero `di mana`/`yang mana`/`bila`, and `humanizer-indonesia`. English drafts follow scholarly register and `humanizer-english`. Always zero em-dashes (U+2014) across prose, tables, slides, and forms.
3. **Zero Fabricated Evidence & Local-First Paper Gate:** Never invent DOIs, authors, datasets, regression outputs, interview quotes, or regulations. Mark missing citations `[VERIFY SOURCE]`. Always search **Open Access first** with auto-download (`python scripts/search_papers.py`, which defaults to `--oa-only` + verified `%PDF-` download into `01. Literature/` + `_download_manifest.json`). Read downloaded PDFs from **local disk** (`read_pdf_smart.py`) instead of re-browsing web abstracts. **No local PDF = no cite** unless the user uploads the PDF OR explicitly approves a marked `[ABSTRACT_ONLY]` entry. Always flag `PAYWALLED` / `FAILED_OA_UNAVAILABLE` papers **before** drafting.
4. **Anti-Overwrite Protection (`output_guard.py`):** If any build script stops with exit code `2` because the user manually edited a `.docx`, `.tex`, or `.pptx`, DO NOT pass `--force` silently. Ask the user whether to save a new versioned filename or overwrite (auto-backed up to `.kit_backup_outputs/`).
5. **Privacy Hygiene:** Never commit student drafts, raw data, campus PDFs, or private `03. Drafts/dosen_pembahas_profile.json` to Git.
6. **Zero Jargon / No Mandatory `/slash`:** Route skills silently; speak warmly and simply to beginners.
7. **One-Time Major-Milestone Note (Optional Support, Anti-Spam):** Only when the student genuinely reaches a major milestone (`proposal_approved`, `sempro_studio_ready`, or `thesis_final_ready`), run `python scripts/output_guard.py milestone <key> --label "<label>" --lang <id|en>`. Include the printed line at most once at the end of your message. If it prints nothing (already recorded in `.kit_output_manifest.json`), never mention Saweria manually. Never repeat on routine edits, and never insert any link into `.docx`, `.tex`, `.pptx`, or `.pdf` deliverables.
