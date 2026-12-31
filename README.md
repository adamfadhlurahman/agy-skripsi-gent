# agy-skripsi-gent

[![CI](https://github.com/adamfadhlurahman/agy-skripsi-gent/actions/workflows/ci.yml/badge.svg)](https://github.com/adamfadhlurahman/agy-skripsi-gent/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/adamfadhlurahman/agy-skripsi-gent?color=brightgreen)](https://github.com/adamfadhlurahman/agy-skripsi-gent/releases/latest)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

**Universal end-to-end AI thesis starter kit for ANY university (`D3`, `D4`, `S1`, `S2`) in `Bahasa Indonesia` & `English`.**

Openly built from the battle-tested thesis workflow of [`agy-skripsi-stun`](https://github.com/adamfadhlurahman/agy-skripsi-stun) and the multi-template Word + LaTeX engine of [`researched-e2e`](https://github.com/adamfadhlurahman/researched-e2e), **completely de-branded from any single institution** so students from UI, UGM, ITB, IPB, Unair, Undip, ITS, Brawijaya, Unpad, UIN, Telkom, Binus, PKN STAN, regional PTS, and international universities can run the entire journey from **zero idea** to **submission-ready `.docx` / Overleaf LaTeX**, **administrative forms**, **offline `Sempro_Defense_Studio.html`**, and **editable `.pptx`/Canva defense slides**.

---

## Quick Start for Complete Beginners (Zero Coding Required)

> Read [`docs/BEGINNER_GUIDE.md`](./docs/BEGINNER_GUIDE.md) for a plain-language walkthrough.

1. **Install an AI agent on your laptop:** **Antigravity (AGY)**, **Claude Code**, **OpenAI Codex CLI/App**, **Cursor**, or **Gemini CLI**. *(Pro plan recommended so long literature & analysis sessions do not hit rate limits.)*
2. **Download or Clone this repository:**
   ```powershell
   git clone https://github.com/adamfadhlurahman/agy-skripsi-gent.git
   ```
   *(Or click **Code -> Download ZIP** and extract it, e.g. `D:\My_Thesis\`.)*
3. *(Optional)* Drop your campus **guideline PDF**, blank **`.docx` / LaTeX `.tex/.cls/.bst` template**, **logo**, or **1 senior thesis PDF** inside `00. Pedoman Kampus/`, and 1-2 of your own past essays inside `05. Voice Reference/`.
4. **Open the folder in your AI agent and talk normally:**
   * **Bahasa Indonesia:** *"Halo, aku mahasiswa [Nama Universitas / Prodi / Jenjang]. Pandu aku dari nol sampai skripsi selesai dan cek kesiapan laptopku dulu ya."*
   * **English:** *"Hi, I am a [Degree] student at [University / Program]. Please check my laptop setup and guide me step by step from Phase 0A through final thesis submission."*

*(Manual setup option if preferred: `powershell -ExecutionPolicy Bypass -File scripts/setup.ps1` on Windows, or `bash scripts/setup.sh` on macOS/Linux.)*

---

## What Makes `agy-skripsi-gent` Universal (Zero Hallucination)

Every campus differs. Before writing a single paragraph or generating a file, **Phase 0A** locks your exact rules inside `00. Pedoman Kampus/university_profile.json` ([`university_profile.example.json`](./university_profile.example.json)) using [`docs/PHASE_0_INTAKE_CHECKLIST.md`](./docs/PHASE_0_INTAKE_CHECKLIST.md):

* **Margins & Geometry:** `A4`, `Letter`, `B5`, `Quarto`; any margin combo (`4-3-3-3`, `4-4-3-3`, `3-3-3-3`); custom chapter first-page top margin; optional duplex **mirror margins**.
* **Heading Hierarchies:** Supports both **`decimal_nested`** (`1.1` -> `1.1.1` -> `1.1.1.1`) and **`alpha_numeral`** (`A.` -> `1.` -> `a.` -> `1)`), Roman or Arabic chapters, inline or two-line titles.
* **Bilingual Parity (`id` & `en`):** Indonesian (`humanizer-indonesia`, EYD V, zero `saya/aku/kami/kita/anda`) and English (`humanizer-english`, crisp scholarly register, AI-cliché audit).
* **Flexible CSL Citation Bridge:** Zotero Desktop Local API, Mendeley, EndNote, JabRef, Paperpile (`.bib`, `.ris`, CSL-JSON) with configurable `csl_url` for **`APA 7th`, `APA 6th`, `IEEE`, `Harvard`, `Vancouver`, `Chicago`, and `OSCOLA`**.
* **Word (`.docx`) + LaTeX / Overleaf (`.tex`):**
  * **`clean_builder`:** Generates a submission-ready `.docx` from scratch strictly matching `university_profile.json` (TTE gray label + left-side e-meterai slot, hanging-indent References, `tblHeader`/`cantSplit` booktabs tables, locked Word author metadata).
  * **`clone_template`:** Automatically delegates to `inspect_docx_template.py` + `build_paper_docx.py` when you drop your own campus `.docx` template.
  * **LaTeX / Overleaf:** `build_thesis_latex.py` inspects `.tex/.cls/.bst` university bundles and outputs clean `.tex`, `references.bib`, and an upload-ready Overleaf `.zip` (plus local PDF compile when TeX is installed).
* **Transparent `unverified_assumptions`:** Anything missing or ambiguous in your campus PDF is explicitly listed for you to confirm with your advisor or faculty admin.

---

## Complete Workflow (`Phase 0A` -> `Phase 7B`)

| Phase | What Happens | Start Directly Here? |
|---|---|---|
| **Phase 0A** | Campus guideline intake -> locks `00. Pedoman Kampus/university_profile.json` + confirms `unverified_assumptions`. | Always runs first |
| **Phase 0B** | Automatic laptop readiness check (`scripts/setup_check.py`). | Auto-runs right after 0A |
| **Phase 1A** | Topic discovery ("from minus") -> 3 to 5 feasible thesis topics. | Yes (no idea yet) |
| **Phase 1B** | 3-gate gap test -> locks 1 Title + Method Archetype. | Yes (rough idea) |
| **Phase 2** | OpenAlex/CrossRef search (`search_papers.py`), Literature Matrix, and Zotero/Mendeley/EndNote/BibTeX sync. | Yes (approved title) |
| **Phase 3** | Voice calibration from `05. Voice Reference/` (`id` or `en`). | Auto-runs before drafting |
| **Phase 4** | Research Blueprint (RQs, variables/informant protocol, data map, outline). | Yes (existing outline) |
| **Phase 5** | Proposal Chapters I-III, bilingual audit (`audit_manuscript.py`), `Proposal_Thesis.docx` (or LaTeX/Overleaf), and standalone forms (`build_form_docx.py`). | Yes (existing Blueprint) |
| **Phase 5B *(Optional)*** | Editable **12 core + 5 backup Q&A Proposal slides** across 3 tracks (`university_clean`, `custom_adapted`, `canva_link`). | After Proposal |
| **Phase 5C *(Sempro-Ready)*** | Pre-Sempro 12-check Golden Thread audit (`audit_sempro_readiness.py`), anonymized 90-pattern Q&A bank (`72` core + `18` optional bonus), private local examiner background profiling (gitignored), and offline **`Sempro_Defense_Studio.html`** (`v3.6` all-device responsive for phone/tablet/desktop, 1-click HTML download with progress snapshot, Web Share API, Progress JSON sync, local Wi-Fi QR via `share_sempro.py`, Mock-Sidang timer, Citation Proof Vault, Kamus Utuh Pra-Sempro, Revision Tracker, `@media print` PDF). | Before Sempro |
| **Phase 6** | Quantitative econometrics, PLS-SEM/survey, qualitative coding, or simulation + 300 DPI figures + Chapters IV-V + Abstract(s). | Yes (post-Sempro) |
| **Phase 7** | Final Thesis (`.docx` or LaTeX/Overleaf) with XML/metadata verification (`verify_thesis_docx.py`) and SHA-256 overwrite protection (`output_guard.py`). | Yes (existing Chapters I-V) |
| **Phase 7B *(Optional)*** | Final Defense `.pptx` or Canva deck with Chapters I-V findings, robustness verdicts, Speaker Notes, and PNG visual QA. | Before Final Defense |

---

## Included Assets (`29` Skills · `32` Scripts)

* **`.agents/skills/` (`29` modular skills):**
  * **Thesis & Multi-Template:** `thesis-autopilot`, `universal-thesis-writer`, `thesis-template-adapter`, `sempro-defense-prep`, `thesis-pptx-builder`, `canva-thesis-studio`
  * **Bilingual Humanizers:** `humanizer-indonesia` (`MIT`), `humanizer-english` (`MIT`)
  * **Research & Review:** `gap-to-topic`, `research-ideation`, `research-design-helper`, `lit-review-assistant`, `literature-review`, `literature-triage-matrix`, `paper-summarize`, `paper-review`, `scientific-writing`, `research-hub`, `notion-research-sync`
  * **Methods & Visualization:** `working-with-data`, `statistical-analysis`, `python-panel-data`, `r-econometrics`, `stata-data-cleaning`, `stata-regression`, `survey-sem-psychometrics`, `qualitative-research`, `econ-visualization`, `scientific-visualization`
* **`scripts/` (`32` files):** `build_thesis_docx.py`, `build_paper_docx.py`, `inspect_docx_template.py`, `build_thesis_latex.py`, `build_paper_latex.py`, `inspect_latex_template.py`, `build_form_docx.py`, `verify_thesis_docx.py`, `audit_manuscript.py`, `audit_sempro_readiness.py`, `verify_glossary_sources.py`, `build_sempro_studio.py`, `share_sempro.py`, `export_quant_bundle.py`, `export_qual_bundle.py`, `pptx_kit.py`, `inspect_pptx_design.py`, `verify_pptx.py`, `render_pptx_qa.py`, `snap_canvas_bg.py`, `read_pdf_smart.py`, `search_papers.py`, `build_zotero_map.py`, `generate_citation_specs.py`, `extract_voice_sample.py`, `sync_notion.py`, `update_word_fields.py`, `output_guard.py`, `setup_check.py`, `setup.ps1`, `setup.sh`, `update_kit.py`.
* **Quant & Qual App Bridges:** Cross-check results directly in **Stata, SPSS, EViews, R/RStudio, Jamovi, JASP, SmartPLS, NVivo, ATLAS.ti, MAXQDA, QualCoder, Taguette, or Dedoose** via built-in exporters + optional live MCP guide in [`docs/QUANT_QUAL_APPS.md`](./docs/QUANT_QUAL_APPS.md).

---

## Universal AI Agent Compatibility

| AI Agent | Auto-Loaded Entry File |
|---|---|
| **Antigravity (AGY)** | `AGENTS.md`, `GEMINI.md`, `.agents/rules/thesis-guard.md` |
| **Claude Code** | `CLAUDE.md` -> `@AGENTS.md` + `.agents/skills/` |
| **OpenAI Codex CLI / App** | `AGENTS.md` + `.agents/skills/` |
| **Cursor** | `AGENTS.md` + `.cursor/rules/thesis-guard.mdc` |
| **Gemini CLI** | `GEMINI.md` + `AGENTS.md` + `.agents/skills/` |

---

## Non-Destructive Upgrades

Update scripts, skills, and docs without overwriting `00. Pedoman Kampus/`, `01.` to `06.`, `thesis_config.json`, or `PROJECT_STATUS.md`:
```powershell
python scripts/update_kit.py
```

---

## Changelog

Full release notes live in [`CHANGELOG.md`](./CHANGELOG.md). Current release: **`v1.3.0` (`2026-12-31`)** - *Quantitative & Qualitative App Bridges (`export_quant_bundle.py`, REFI-QDA `export_qual_bundle.py`, `docs/QUANT_QUAL_APPS.md`, desktop app auto-detection in `setup_check.py`)*, built on `v1.2.3` (*Smart PDF Reader `v2.0` Table QA*), `v1.2.2` (*All-Device Responsive Sempro Studio `v3.6` & Local Wi-Fi QR Share*), and `v1.2.1` (*Open-Access-First Auto-Download*).

---


## Upgraded Smart PDF Reader (`scripts/read_pdf_smart.py`)

All PDF workflows route through an MIT-licensed, layout-aware PDF reader instead of raw text dumping:
- **TOC & Scan Density First (`--toc`):** Inspects bookmarks, page count, and character density before reading large 50-300+ page guidelines or regulations.
- **Multi-Column & Layout Fidelity (`--pages "1-5,12"`):** Priority waterfall (`pymupdf4llm` -> 2-column block-sorted `pymupdf` -> `pypdf`) with ligature cleanup, broken-hyphen rejoining, running header/footer stripping, and `[p. N]` citation anchors.
- **Precision Tables + Automated QA (`--tables`, `--stitch-tables`, `--strict-tables`, `--json`):** Extracts regression, financial, and regulatory tables purely via `pdfplumber` (MIT, zero `pymupdf` needed), validates pre-padding row widths, merged-cell `colspan`/`rowspan` gaps, sparse fill, numeric-column drift, collapsed multi-number cells, and consecutive-page splits (`repeated_header` / `headerless_continuation`), and exits `2` on `TABLE_NEEDS_VISUAL_CHECK` under `--strict-tables`.
- **Scanned PDF Safety Gate:** Automatically flags image-only PDFs with `[NEEDS_OCR]` and exports PNG pages (`--render-png <dir>`) for vision inspection instead of guessing from empty text.

*(Permissive defaults in `requirements.txt`: `pdfplumber` (MIT) & `pypdf` (BSD-3-Clause). Optional `pymupdf` / `pymupdf4llm==0.3.4` (AGPL-3.0) live separately in `requirements-agpl-optional.txt` so commercial operators can avoid AGPL exposure. See `THIRD_PARTY_NOTICES.md`.)*

## License & Third-Party Attributions

* Original universal architecture, `university_profile.example.json` schema, builders, auditors, and documentation by Adam Fadhlurahman (`@adamfadhlurahman`) are licensed under the **MIT License** ([`LICENSE`](./LICENSE)).
* Every bundled third-party skill uses an explicit permissive license (**MIT**, **Apache License 2.0**, or **CC0 1.0 Universal**) with original copyright headers and `LICENSE` / `NOTICE` files preserved inside each directory. Full attributions are itemized in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md):

| Upstream Project | Author / Maintainer | License | Bundled Modules |
| :--- | :--- | :--- | :--- |
| [`adhiprib/humanizer-indonesia`](https://github.com/adhiprib/humanizer-indonesia) | Pribadi Mumpuni Adhi (`@adhiprib`) | **MIT License** | `.agents/skills/humanizer-indonesia/` |
| [`blader/humanizer`](https://github.com/blader/humanizer) | Siqi Chen (`@blader`) | **MIT License** | `.agents/skills/humanizer-english/` |
| [`K-Dense-AI/scientific-agent-skills`](https://github.com/K-Dense-AI/scientific-agent-skills) | K-Dense Inc. (`@K-Dense-AI`) | **MIT License** | `literature-review`, `scientific-visualization`, `scientific-writing`, `statistical-analysis` |
| [`WenyuChiou/ai-research-skills`](https://github.com/WenyuChiou/ai-research-skills) | Wenyu Chiou (`@WenyuChiou`) | **MIT License** | `gap-to-topic`, `research-design-helper`, `literature-triage-matrix`, `paper-review`, `paper-summarize`, `research-hub/references/` |
| [`JonasWeinert/EconAgentSkills`](https://github.com/JonasWeinert/EconAgentSkills) | Jonas Weinert (`@JonasWeinert`) | **CC0 1.0 Universal** | `.agents/AGENT_POLICY.md`, `research-ideation`, `lit-review-assistant`, `working-with-data`, `python-panel-data`, `r-econometrics`, `stata-data-cleaning`, `stata-regression`, `econ-visualization` |
| [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills) | Canva | **Apache License 2.0** | `.agents/skills/canva-thesis-studio/` (`LICENSE` & `NOTICE` preserved) |

## Related Separate Repositories

* [`agy-skripsi-stun`](https://github.com/adamfadhlurahman/agy-skripsi-stun): Pre-configured edition dedicated to STUN regulations.
* [`researched-e2e`](https://github.com/adamfadhlurahman/researched-e2e): Journal article, conference paper, and policy-brief edition.
* [`my-gang-2627`](https://github.com/adamfadhlurahman/my-gang-2627): Internship report and administrative forms edition.

---

## Support (Optional)

This kit is 100% free & MIT-licensed. If it saves you hours on your thesis or Sempro prep, optional creator support for AI token & testing costs is always appreciated via [Saweria](https://saweria.co/adamfadhlurahman).
