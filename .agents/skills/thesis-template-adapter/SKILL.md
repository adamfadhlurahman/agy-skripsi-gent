---
name: thesis-template-adapter
description: Multi-template ingestion engine for ANY university Word (`.docx`) or LaTeX (`.tex/.cls/.bst`) thesis template, guideline PDF, or administrative form. Compiles machine-readable `university_profile.json` and `template_blueprint.json`, detects `clone_template` vs `clean_builder` mode, and flags every unverified assumption explicitly.
license: MIT
---

# Thesis Template Adapter (DOCX, LaTeX & Forms)

Activate whenever the user supplies or updates files inside `00. Pedoman Kampus/` or switches between Word (`.docx`) and LaTeX/Overleaf (`.tex/.cls/.bst`).

## 1. Word (`.docx`) Campus Templates
Run:
```powershell
python scripts/inspect_docx_template.py "00. Pedoman Kampus/<template.docx>" --out "03. Drafts/template_blueprint.json"
```
Verify page size, margins, columns, Word style names, headers/footers, and logos.
- If the user has a rich pre-formatted `.docx` campus template with custom headers/watermarks/styles, set `sources.thesis_template_docx` in `university_profile.json` (`build_mode: "clone_template"`).
- If the user has NO `.docx` template (only a PDF guideline or verbal rules), leave `sources.thesis_template_docx` blank (`build_mode: "clean_builder"`): `build_thesis_docx.py` generates a clean submission-ready `.docx` from scratch using `university_profile.json`.

## 2. LaTeX / Overleaf (`.tex`, `.cls`, `.bst`, `.sty`) Bundles
Run:
```powershell
python scripts/inspect_latex_template.py "00. Pedoman Kampus/<latex_template_dir>" --out "03. Drafts/latex_blueprint.json"
```
Then build with `python scripts/build_thesis_latex.py --config thesis_config.json --profile "00. Pedoman Kampus/university_profile.json"`. Outputs clean `.tex` + `references.bib` + upload-ready Overleaf `.zip` (and compiles local PDF if TeX is installed).

## 3. Guideline PDF & Senior Reference PDF
Read economically (`docsqueeze` or `pymupdf4llm`). Extract ONLY explicit factual rules into `university_profile.json`, and put anything ambiguous or missing into `unverified_assumptions` so the student can confirm with their advisor or faculty admin.

## 4. Administrative Forms
For custom university consultation/approval forms: if the user drops a blank `.docx` form, inspect its column labels and signature structure first; otherwise use `scripts/build_form_docx.py` (`proposal_consultation`, `thesis_consultation`, `sempro_approval`, `pengesahan_standalone`).
