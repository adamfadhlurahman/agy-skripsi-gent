# Changelog (`agy-skripsi-gent`)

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
