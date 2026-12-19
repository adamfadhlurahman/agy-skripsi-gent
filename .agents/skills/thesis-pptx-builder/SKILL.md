---
name: thesis-pptx-builder
description: Builds 100% native editable, editorial-grade Proposal & Final Defense PowerPoint decks (`06. Output PPTX/`) for ANY university across 3 tracks: `university_clean` (colors & logo from `university_profile.json`), `custom_adapted` (clones any user `.pptx`, PDF, or screenshot), and `canva_link` (edits Canva directly via `canva-thesis-studio`). Enforces 12+5 Sempro slide blueprint, WCAG >= 4.5:1 contrast, zero em-dash/AI slop, seamless illustrations, Speaker Notes, and PNG visual QA.
license: MIT
---

# Universal Thesis PPTX Builder (`Phase 5B` & `Phase 7B`)

Read `references/slide-blueprints.md` (12 core Proposal slides calibrated to `sempro_duration_minutes` + 5 Backup Q&A slides `B1-B5`) and `references/custom-design-adaptation.md` (when adapting a user's reference deck).

## 3 Flexible Tracks
1. **`university_clean` (Default):** Uses `institution.primary_color_hex`, `institution.secondary_color_hex`, and `institution.logo_path` from `00. Pedoman Kampus/university_profile.json`. Clean `#FFFFFF` canvas, zero fake `|` pipe tables, horizontal-rule tables with `highlight_rows`, native vector flow diagrams, `snap_bg_hex` seamless illustration blending, `300 DPI` Matplotlib charts, and oral Speaker Notes.
2. **`custom_adapted`:** Drop any `.pptx`, PDF, or screenshot into `templates/custom_pptx_reference/` -> run `python scripts/inspect_pptx_design.py` to clone exact palette/fonts/geometry while maintaining legibility (`>= 10 pt`) and WCAG AA contrast (`>= 4.5:1`).
3. **`canva_link`:** Route to `.agents/skills/canva-thesis-studio/SKILL.md` for live Canva editing or `.pptx` export + QA.

## Mandatory QA Before Delivery
1. `python scripts/verify_pptx.py "<deck.pptx>"` (blocks fake `|` pipe tables, checks font minimums, WCAG contrast, zero em-dashes, zero first/second-person pronouns in Indonesian decks, zero raw ASCII math leaks).
2. `python scripts/render_pptx_qa.py "<deck.pptx>"` -> inspect rendered slide PNGs for clipping, overlap, and weak contrast.
3. Respect `scripts/output_guard.py` before overwriting any manually edited `.pptx`.
