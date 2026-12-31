# Changelog (`agy-skripsi-gent`)

## `v1.3.0` (2026-12-31) - Quantitative & Qualitative App Bridges (Layer 1 Bundles + Layer 2 MCP Guide)
- **Layer 1: Built-in "Verify-Your-Own-App" Exporters (Zero MCP Required):**
  - Added `scripts/export_quant_bundle.py` (MIT): runnable bundles for **Stata** (`.dta` + `.do`), **SPSS** (`.sav` via optional `pyreadstat` + `.sps`), **EViews** (`.xlsx` + `.prg`), **R / RStudio / Jamovi / JASP** (`.csv` + `.R`), and **SmartPLS** (`.csv` + `model_spec.md`).
  - Added `scripts/export_qual_bundle.py` (MIT, 100% stdlib): open-standard **REFI-QDA** packages (`project.qdpx` + `codebook.qdc`) for **NVivo, ATLAS.ti, MAXQDA, and QualCoder** (plus `coding_matrix.csv` for **Dedoose/Excel**) with XML GUID validation and exact character-offset `PlainTextSelection`.
- **Layer 2: Optional Live MCP Guide & Auto-Detection:**
  - Added `docs/QUANT_QUAL_APPS.md` documenting license-verified MIT MCP servers and honest commercial/LGPL notes.
  - Updated `scripts/setup_check.py` to detect locally installed desktop quant/qual apps and optional `pyreadstat`.

## `v1.2.3` (2026-12-28) - Smart PDF Reader v2.0 (Automated Table QA & Page-Split Detection)
- **Upgraded `scripts/read_pdf_smart.py` v2.0 (MIT):**
  - Removed unnecessary `pymupdf` import from `--tables` so table extraction runs purely on `pdfplumber` (MIT, zero AGPL dependency required).
  - Added `validate_table()` running **before** Markdown right-padding: flags `ragged_rows`, `merged_cell_suspect` (header `colspan` / body `rowspan` `None` gaps), `high_empty_ratio`, `numeric_drift` (shifted prose or collapsed adjacent decimal numbers), `empty_header`, and `single_col_table`.
  - Added `detect_page_splits()` (`repeated_header` / `headerless_continuation`), opt-in `--stitch-tables` (merges verified `repeated_header` chains with `[p. X-Y]` provenance), `--json` for `--tables`, and `--strict-tables` (exit code `2` on `TABLE_NEEDS_VISUAL_CHECK`).

## `v1.2.2` (2026-12-26) - All-Device Responsive Sempro Studio v3.6 & Multi-Device Share / Local Wi-Fi QR (`STUN v1.8.3` Parity)
- **Full 3-state responsive layout (`scripts/build_sempro_studio.py` v3.6):**
  - Safe-area insets (`viewport-fit=cover`, `env(safe-area-inset-*)`), `overflow-x: clip`, `min-width: 0`, `overflow-wrap: anywhere`, and zero horizontal overflow across phones, tablets, and desktops (`360px`, `500px`, `768px`, `1024px`, `1280px`).
  - `Panel Dosen` & `grid-3` reflow cleanly (`3 -> 2 -> 1` columns); wide tables (`Matriks Benang Merah` & `Citation Proof Vault`) automatically reflow into **labeled stacked cards** on `<= 720px` while staying standard tables on tablet, desktop, and `@media print`.
  - `Simulasi Paparan` moves timer controls directly above the slide preview on phone/tablet with `>= 44 px` touch targets and auto-scroll active slide pills.
  - **3D Flashcards (`Bank Q&A` & `Kamus Utuh`)** switch to **CSS Grid stacking (`grid-area: 1 / 1`)** so cards grow naturally without clipping, plus left/right mobile swipe gestures.
  - **WCAG AA & accessibility:** light-mode accent `#C2410C` (`>= 4.65:1`), dark-mode `var(--accent-ink)` (`7.30:1`), `16px` mobile inputs (prevents iOS auto-zoom), `aria-label` controls, inline SVG favicon (0 console errors), and safe `data-term` event delegation.
- **Simple multi-device sharing (`Bagikan / HP` modal + `scripts/share_sempro.py`):**
  - 1-click **Unduh File HTML Offline** with optional **"Sertakan progres latihan saat ini"** snapshot (`semproSeedState`).
  - **Web Share API (`Kirim Langsung`)** on supported browsers + **Export / Import Progress JSON** sync across laptop and phone.
  - New stdlib-only **`scripts/share_sempro.py`** (zero pip installs) & **`--serve-qr`** flag: read-only single-file local Wi-Fi server (other paths return `404`) with ISO/IEC 18004 pure-Python **QR Code SVG/ASCII** rendered in `/__share` and automatically inside the `Bagikan / HP` modal.

## `v1.2.1` (2026-12-26) - Open-Access-First Auto-Download & Local-PDF Citation Gate
- **Upgraded `scripts/search_papers.py` v2.0 (MIT, stdlib-only):**
  - Default behavior now enforces `--oa-only` ON and auto-downloads verified full-text PDFs into `01. Literature/` (`--download` ON by default; pass `--include-paywalled` or `--no-download` only when explicitly requested).
  - Added 5-layer legal OA resolution waterfall: ALL OpenAlex `locations[]` (not just `best_oa_location`), smart repository URL transforms (`arXiv`, `Europe PMC`/`PMC`, `bioRxiv`/`medRxiv`, `HAL`, `OJS` view->download), Semantic Scholar Graph API (`openAccessPdf`), optional Unpaywall (`--unpaywall-email` / `UNPAYWALL_EMAIL`), and OA landing-page `<meta name="citation_pdf_url">` discovery. Zero piracy sites or paywall bypasses.
  - Fixed `NoneType.lower()` crash on OpenAlex `oa_url: null` and added OpenAlex/CrossRef OA enrichment to `--doi` lookups.
  - Enforced strict binary PDF verification (`%PDF-` magic header, `>= 10 KB`, atomic temp-file replace) rejecting paywall HTML/login pages, plus local cache deduplication (`LOCAL_CACHED`).
  - Added `01. Literature/_download_manifest.json` (`DOWNLOADED_OK`, `LOCAL_CACHED`, `FAILED_OA_UNAVAILABLE`, `PAYWALLED`) and gated `zotero_map.json` / `.ris` / `.bib` exports to **verified local PDFs only** by default (override: `--export-unverified`).
- **Strict Local-First Paper Gate (`AGENTS.md`, `.agents/rules/thesis-guard.md`):** No local PDF = no cite unless the user uploads the PDF or explicitly approves a marked `[ABSTRACT_ONLY]` reference; agents must read downloaded PDFs from disk via `read_pdf_smart.py` instead of re-browsing web abstracts.

## `v1.2.0` (2026-12-25) - Verified PDF Glossary, Studio v3.5 & Native-Editable Slide Rules (`STUN v1.8.0` Parity)
- **Anti-hallucination glossary citation verifier (`scripts/verify_glossary_sources.py`):** Maps official TOC / Daftar Isi section ranges (excluding `Sistematika Penulisan` / `Table of Contents` / `Daftar Isi` / `Daftar Pustaka`), filters short `Correction`/`Erratum` PDF collisions, rejects garbage excerpts (emails, `JEL`, `DOI`, CIP blocks, URLs, TOC dot leaders, mid-word slices, em-dashes), enforces **`>= 80%`** normalized token overlap directly on claimed PDF pages, and labels scanned OCR / numeric tables honestly as `PDF_SUMMARY`.
- **Upgraded `Sempro_Defense_Studio.html` to `v3.5` (`scripts/build_sempro_studio.py`):** Upgrades *Kamus 30 Detik* to **Kamus Utuh Pra-Sempro** (`Mode Baca Utuh` default + `Mode Flashcard 3D`, search, category & *"Belum Dipahami Saja"* filters, pronunciation, analogy, proposal example, why it matters, `localStorage` mastery tracking, and dark/light contrast-safe **`Asal Sumber Terverifikasi (Cek PDF)`** boxes with `PDF_VERIFIED` / `PDF_SUMMARY` / `DAFTAR_PUSTAKA_ONLY` badges), plus optional **`--slides-dir`** (`WebP/PNG` preview embedding inside **Simulasi Paparan**) and optional **`meta.schedule`** card on **Ringkasan**. *(Does not bundle campus-specific `fetch_dosen_photos.py`; lecturer photo fetching stays optional per campus.)*
- **100% native editable slide rules & expanded PPTX audit (`canva-craft-playbook.md`, `verify_pptx.py`, `sempro-defense-prep/SKILL.md`):** Prohibits flat raster PNG text tables on Canva/PPTX slides, documents `1 px = 0.75 pt` export scale and Canva `add_page` commit-first quirk, expands internal-meta leak checks (`Sempro_Defense_Studio`, `Citation Vault`, `Literature Matrix`, `segera dilengkapi`, `Revisi: seragamkan`) + `"bila"` -> `"apabila"`/`"jika"` warnings, and supports flexible **`5'`, `10'`, `15'`, and `20'`** Sempro checklists.

## `v1.1.1` (2026-12-24) - Upgraded Smart PDF Reader
- Added MIT-licensed `scripts/read_pdf_smart.py`: TOC/scan-density inspection (`--toc`), 2-column reading order (`pymupdf4llm` -> `pymupdf` -> `pypdf`), ligature/hyphen/running-header cleanup, `[p. N]` anchors, `pdfplumber` Markdown tables (`--tables`), and scanned PDF gate (`[NEEDS_OCR]` + `--render-png`).
- Added `requirements.txt` and updated `scripts/setup.ps1` / `setup.sh` to install `-r requirements.txt` cleanly (with safe `pymupdf4llm==0.3.4` pin note for Python 3.14+/3.15+ avoiding `onnxruntime` build issues).
- Updated `AGENTS.md`, `THIRD_PARTY_NOTICES.md`, and `README.md`.

## `v1.1.0` (2026-12-20) - Examiner-Ready Slides, 20-Min Default & Animated Sempro Studio v2 (`STUN v1.7.0` Parity)
- **Examiner-Ready Slides (`slide-blueprints.md`, `canva-craft-playbook.md`, `verify_pptx.py`):** `20 menit` default presentation pace (timing inside Speaker Notes & Studio only, **zero visible footer timers**), zero cover meta pills or internal audit/AI jargon on slide faces, mandatory complete **Daftar Pustaka / References** (2–3 clean 2-column slides), and **`Lampiran / Appendix 1..N`** naming (never `"Backup"`). `verify_pptx.py` now warns automatically on footer timers and internal meta leaks.
- **Redesigned `Sempro_Defense_Studio.html` v2.0 (`build_sempro_studio.py`):** Warm cream-espresso-orange animated editorial aesthetic (zero CDN, ambient orbs, scroll reveals, animated count-ups, SVG progress rings, sliding tab indicator, **3D Flashcards**, warm light/dark mode, `@media print` PDF).
- **Dedicated `Simulasi Paparan (20')` Tab:** Synced 1-to-1 with `deck_slides` (projector preview, toggleable *Mode Hafal* oral script, per-slide SVG countdown + global `20:00` bar, keyboard shortcuts `←/→` & `Space`).
- **Deeper Q&A Standard (`>= 50` core + `90/90` complete universalized answers):** Updated `sempro_pattern_bank.json` (`v1.1.0`) so **all 72 core + 18 bonus patterns** carry comprehensive **`model_answer` + `followup_answer`** with universal campus wording (zero single-campus jargon).
- **Lecturer Portrait Support (`Panel Dosen`):** Supports private local `photo_data_uri` / `photo_url` with clean monogram fallback inside `dosen_pembahas_profile.json` (gitignored).

* **`v1.0.1` (`2026-12-19`):** Added explicit **6 adaptive entry tracks (including Post-Proposal Fast-Track)** in `AGENTS.md`, `thesis-autopilot`, and `BEGINNER_GUIDE.md` so students who already passed Sempro can drop `Proposal.docx` and skip Phases 1A-5 immediately (auto-extracting campus formatting, RQs, and writing voice).

## `v1.0.0` (2026-12-19) - First Production Universal Release
- **Brand & Open Repository:** Renamed and published cleanly as **`agy-skripsi-gent`** (openly documenting its lineage from `agy-skripsi-stun` and `researched-e2e`, with zero disguised branding).
- **Bilingual From Day One (`id` & `en`):** Bundled both `humanizer-indonesia` (MIT) and `humanizer-english` (MIT), bilingual `audit_manuscript.py`, bilingual `build_thesis_docx.py`, bilingual `build_form_docx.py`, and bilingual `verify_thesis_docx.py`.
- **29 Modular Permissive Skills (`MIT` / `Apache-2.0` / `CC0`):** Full quantitative, panel/R/Stata, survey/PLS-SEM, qualitative thematic coding, literature review, visualization, voice calibration, multi-template adaptation, Sempro defense prep, PPTX builder, and Canva studio.
- **Universal Word (`.docx`) & LaTeX/Overleaf (`.tex`) Engines:**
  - `build_thesis_docx.py` supports both **`clean_builder`** (A4/Letter/B5/Quarto, dynamic margins & duplex mirror margins, dynamic fonts/spacing, `decimal_nested` AND `alpha_numeral` heading schemes, Roman/Arabic page numbering, dynamic front matter order, TTE + left-side e-meterai, Zotero CSL injection for APA/IEEE/Harvard/Vancouver/Chicago/OSCOLA, locked author metadata) and **`clone_template`** delegation (`inspect_docx_template.py` + `build_paper_docx.py`).
  - `build_thesis_latex.py` supports university `.tex/.cls/.bst` templates and Overleaf-ready `.zip` packaging.
- **Universal Administrative Forms (`build_form_docx.py`):** Standalone clean `proposal_consultation`, `thesis_consultation`, `sempro_approval`, and `pengesahan_standalone` for 1-N signatories (`NIP`/`NIDN`/`NIDK`).
- **De-Branded Sempro-Ready (`Phase 5C`):** Generalized `audit_sempro_readiness.py`, `build_sempro_studio.py`, and the anonymized 90-pattern Q&A bank (`72` core + `18` optional bonus) so zero institution-specific jargon remains.
- **Cross-Track Editorial Craft PPTX/Canva (`v1.6.2` parity):** Includes `snap_canvas_bg.py`, `pptx_kit.py` (`highlight_rows` + `snap_bg_hex`), `verify_pptx.py` (blocks fake `|` pipe tables), and `canva-craft-playbook.md`.
- **SHA-256 Anti-Overwrite Guard (`output_guard.py`) & Safe Updater (`update_kit.py`).**

## `v0.1.0-alpha` (2026-12-19) - Blueprint & Intake Contract
- Initial architecture blueprint, `PHASE_0_INTAKE_CHECKLIST.md`, and `university_profile.example.json` schema.
