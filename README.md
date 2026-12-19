# AGY Skripsi Universal Starter Kit

> **Status: `v0.1.0-alpha` (Architecture Blueprint & Phase 0 Intake Schema).**  
> Openly derived from the workflow architecture of [`agy-skripsi-stun`](https://github.com/adamfadhlurahman/agy-skripsi-stun) and the multi-template engine of [`researched-e2e`](https://github.com/adamfadhlurahman/researched-e2e), redesigned from the ground up so **students from any university and any study program** can use it without institution lock-in.  
> *Core scripts and bundled skills are scheduled for the `v1.0.0` port pass. No fake stubs or disguised branding.*

An end-to-end AI agent starter kit designed for **complete beginners with zero coding or AI-agent experience** to finish an undergraduate/applied-bachelor/master's thesis (**Skripsi / Tugas Akhir / Tesis**) from zero idea all the way to **Proposal (`.docx`/`.tex`)**, **Administrative Forms**, **Sempro Defense Studio (offline interactive HTML)**, **Editable Presentations (`.pptx`/Canva)**, and **Final Thesis (`.docx`/`.tex`)** tailored strictly to **each student's own university guidelines**.

---

## Why a Separate Universal Edition?

[`agy-skripsi-stun`](https://github.com/adamfadhlurahman/agy-skripsi-stun) is tightly calibrated to one institution's regulations (`PER-9`/`PER-4`, fixed 7.5 cm chapter top margin, fixed APA 7th, fixed STUN forms, and STUN-specific examiner context). While that makes it plug-and-play for one campus, students from other universities (UI, UGM, ITB, IPB, Unair, Undip, ITS, Brawijaya, Unpad, UIN, Telkom, Binus, regional PTS, and D3/D4/S1/S2 programs) need different rules:

* **Different formatting laws:** `4-3-3-3` vs `4-4-3-3` vs `3-3-3-3` cm margins, duplex mirror margins, `Times New Roman 12` vs `Arial 11`, `1.5` vs `2.0` spacing, and chapter top margins.
* **Different heading hierarchies:** Nested decimal (`1.1`, `1.1.1`) vs alpha-numeric (`A.`, `1.`, `a.`, `1)`).
* **Different citation standards:** `APA 7th`, `APA 6th`, `IEEE`, `Harvard`, `Vancouver`, `Chicago Footnote`, or `OSCOLA` (law).
* **Different administrative forms:** 1 vs 2 advisors, `NIP` vs `NIDN`/`NIDK`/`NUPTK`, wet signature vs electronic signature (TTE), color vs monochrome campus logo.
* **Different output engines:** Microsoft Word (`.docx`) for most economics/social/humanities programs, and **LaTeX / Overleaf** (`.tex/.cls/.bst`) for STEM/engineering/CS faculties.

`agy-skripsi-universal` solves this with a mandatory **Phase 0A University Intake Contract** ([`docs/PHASE_0_INTAKE_CHECKLIST.md`](./docs/PHASE_0_INTAKE_CHECKLIST.md)) compiled into `00. Pedoman Kampus/university_profile.json` ([`university_profile.example.json`](./university_profile.example.json)). Your AI agent reads your campus rules first, flags every unverified assumption explicitly, and never hallucinates formatting requirements.

---

## Planned End-to-End Workflow (`v1.0.0`)

Every student can jump straight into whichever stage they are currently at. Your AI agent scans existing files and skips completed steps automatically:

| Phase | What Happens | Can Start Directly Here? |
|---|---|---|
| **Phase 0A (University Intake)** | Collects campus guideline PDF/URL, optional `.docx`/`.tex` template, logo, form examples, and senior thesis PDF -> locks `university_profile.json` + lists any `unverified_assumptions` for user confirmation. | Always runs first |
| **Phase 0B (Laptop Readiness)** | Automatic Python, Zotero/Mendeley/`.bib`, and existing-draft readiness check (`setup_check.py`). | Auto-runs right after 0A |
| **Phase 1A ("From Minus")** | No topic yet? Explores favorite courses, internship/org experience, and feasible open datasets -> 3 to 5 viable topics. | Yes (no idea yet) |
| **Phase 1B (Gap Testing)** | Tests top 1 to 2 candidate titles across 3 gates (open gap, contribution, feasibility) and locks 1 Title + Method Archetype. | Yes (rough idea) |
| **Phase 2 (Literature & Citations)** | Finds peer-reviewed papers via OpenAlex/CrossRef (`search_papers.py`), builds a Literature Matrix, and syncs **Zotero, Mendeley, EndNote, or `.bib`/`.ris`**. | Yes (approved title) |
| **Phase 3 (Voice Calibration)** | Learns your natural writing cadence from 1 to 2 prior essays (`05. Voice Reference/`) in **Bahasa Indonesia or English**. | Auto-runs before drafting |
| **Phase 4 (Research Blueprint)** | Locks Research Questions, Operational Definitions / Informant Protocol, Data Map, and Subchapter Outline. | Yes (existing outline) |
| **Phase 5 (Proposal Draft & Forms)** | Drafts Chapters I to III, runs campus-specific formatting + anti-AI + n-gram checks, builds `Proposal.docx` (or Overleaf `.tex` ZIP) in **clone mode** or **clean build mode**, plus tailored Consultation Form. | Yes (existing Blueprint) |
| **Phase 5B *(Optional)* (Proposal Slides)** | Editable `.pptx` or direct **Canva link** using **12 core + 5 backup Q&A slides** across 3 tracks: `university_clean` (your campus colors/logo), `custom_adapted` (clone any `.pptx`/PDF), or `canva_link`. | After Proposal |
| **Phase 5C *(Sempro-Ready)*** | Pre-Sempro **Golden Thread & Readiness Audit** supporting **all methods** (quantitative causal, survey/PLS-SEM, qualitative, mixed methods, simulation, system design, normative legal), zero-hallucination Q&A bank, optional private local *Dosen Pembahas* research (gitignored), and offline anti-slop **`Sempro_Defense_Studio.html`** (Mock-Sidang timer, Citation Proof Vault, 30s glossary, Revision Tracker, `@media print` PDF). | Before Sempro |
| **Phase 6 (Analysis & Chapters IV to V)** | Runs empirical/qualitative/design analysis in `02. Data & Analysis/`, exports 300 DPI figures, and drafts Chapters IV to V + Abstract(s) matching campus word limit. | Yes (post-Sempro) |
| **Phase 7 (Final Thesis `.docx`/`.tex`)** | Compiles submission-ready Thesis from Cover through Appendices with campus-exact front matter, auto-updating Word/LaTeX fields, metadata locked to student name, and SHA-256 anti-overwrite guard (`output_guard.py`). | Yes (existing Chapters I to V) |
| **Phase 7B *(Optional)* (Defense Slides)** | Final defense `.pptx` or Canva deck with Chapters I to V findings, robustness verdicts, policy/system recommendations, Speaker Notes, and visual PNG QA. | Before Sidang Akhir |

---

## Planned Folder Layout (`v1.0.0`)

```text
agy-skripsi-universal/
├── 00. Pedoman Kampus/              # Campus guideline PDF, .docx/.tex template, logo, university_profile.json (gitignored)
├── 01. Literature/                  # Journal PDFs, regulations, .bib/.ris exports
├── 02. Data & Analysis/             # Datasets, Python/R/Stata/SEM/coding scripts, 300 DPI charts
├── 03. Drafts/                      # Blueprint, Chapters I-V, Abstract, private dosen_pembahas_profile.json
├── 04. Output DOCX/                 # Generated Proposal, Forms, & Complete Thesis (guarded by SHA-256)
├── 05. Voice Reference/             # 1-2 past essays for author voice calibration (ID / EN)
├── 06. Output PPTX/                 # Editable PPTX decks & offline Sempro_Defense_Studio.html
├── .agents/                         # Rules & modular MIT/Apache-2.0/CC0 research/writing/defense skills
├── docs/                            # PHASE_0_INTAKE_CHECKLIST.md, ARCHITECTURE_BLUEPRINT.md (+ BEGINNER_GUIDE.md in v1.0.0)
├── scripts/                         # Generalized builders, template inspectors, auditors, & Sempro Studio (v0.2.0-v1.0.0)
└── university_profile.example.json  # Complete campus specification contract (zero guesswork)
```

---

## Universal AI Agent Compatibility

Designed to work identically in **Antigravity (AGY)**, **Claude Code**, **OpenAI Codex CLI/App**, **Cursor**, **Gemini CLI**, and **ChatGPT Web (Code Sandbox)** once `v1.0.0` ships. Complete beginners only need to chat naturally in Bahasa Indonesia or English without memorizing terminal commands or `/slash` skills.

---

## What Is In This Repo Right Now (`v0.1.0-alpha`)

* [`university_profile.example.json`](./university_profile.example.json): Full machine-readable specification covering institution identity, document geometry, heading numbering (`decimal_nested` & `alpha_numeral`), page numbering, front matter, limits, citation style, forms, and Sempro/PPTX settings.
* [`docs/PHASE_0_INTAKE_CHECKLIST.md`](./docs/PHASE_0_INTAKE_CHECKLIST.md): Mandatory anti-hallucination intake protocol and approval gate before drafting or building outputs.
* [`docs/ARCHITECTURE_BLUEPRINT.md`](./docs/ARCHITECTURE_BLUEPRINT.md): Honest feasibility breakdown, reuse map from `agy-skripsi-stun` and `researched-e2e`, and step-by-step roadmap to `v1.0.0`.
* [`LICENSE`](./LICENSE) (MIT) & [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md) (open-source attribution plan).

---

## Roadmap

* **`v0.1.0-alpha` (Current):** Architecture blueprint, Phase 0A anti-hallucination intake checklist, and `university_profile.example.json` schema.
* **`v0.2.0`:** Bundle de-branded universal skills (including `humanizer-english`, `qualitative-research`, `survey-sem-psychometrics`, and thesis `template-adapter`).
* **`v0.3.0`:** Generalized `build_thesis_docx.py` (`clone_template` + `clean_builder`) & optional LaTeX/Overleaf support.
* **`v0.4.0`:** Config-driven forms, campus-parameterized manuscript auditor, and de-branded `Sempro_Defense_Studio.html` (`Phase 5C`).
* **`v0.5.0`:** Smoke tests across 3 distinct mock university profiles (APA decimal, IEEE/Harvard alpha-numeric, qualitative 2-advisor).
* **`v1.0.0`:** Production starter kit release (`setup.ps1`, `setup.sh`, `update_kit.py`, `BEGINNER_GUIDE.md`), followed by a dedicated landing page.

---

## Related Open Repositories (Kept Strictly Separate)

* [`agy-skripsi-stun`](https://github.com/adamfadhlurahman/agy-skripsi-stun): Campus-specific edition pre-configured for STUN regulations & Sempro patterns.
* [`researched-e2e`](https://github.com/adamfadhlurahman/researched-e2e): Template-agnostic journal article, conference paper, and policy-brief kit (DOCX + LaTeX + peer-review rebuttal).
* [`my-gang-2627`](https://github.com/adamfadhlurahman/my-gang-2627): Internship report & administrative forms starter kit.

---

## License & Integrity

Original architecture, schemas, scripts, and documentation are released under the **MIT License** ([`LICENSE`](./LICENSE)). Planned third-party integrations use permissive `MIT`, `Apache-2.0`, or `CC0 1.0` licenses listed in [`THIRD_PARTY_NOTICES.md`](./THIRD_PARTY_NOTICES.md).

*Academic Integrity Note:* This kit orchestrates research workflows, structure, citation verification scaffolding, and formatting. Students remain fully responsible for data authenticity, analytical rigor, originality checks, and compliance with their own university's academic integrity policies.
