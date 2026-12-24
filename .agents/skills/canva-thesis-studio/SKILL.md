---
name: canva-thesis-studio
description: Apache-2.0 Canva integration for editing a student's Canva presentation URL directly or exporting to PPTX inside `agy-skripsi-gent`. Enforces the first-try craft playbook (split bold/regular hierarchy, native aligned tables, Unicode math, seamless illustration blending, 300 DPI charts, WCAG AA contrast, and art-director thumbnail QA).
license: Apache-2.0
---

# Canva Thesis Studio (`canva_link` Track)

> **Apache-2.0 Modification Notice (Section 4(b)) & Trademark Disclaimer (Section 6):** Modified from [`canva-sdks/canva-skills`](https://github.com/canva-sdks/canva-skills) on **2026-12-24** to add universal bilingual thesis workflow rules, 2-click plugin setup guidance, and `canva-craft-playbook.md`. Original `LICENSE` and `NOTICE` are preserved inside this directory. This project is independent and **not affiliated with, endorsed by, or sponsored by Canva**.

Before editing any Canva design, read `references/canva-craft-playbook.md` and `references/canva-agent-guide.md`. Only load extra reference docs (`canva-edit-design.md`, `canva-design-feedback.md`, `canva-brand-check.md`, `canva-cli.md`) as needed to keep token usage lean.

## Quick Rules
1. Cache resolved `design_id` / `folder_id` during the session.
2. Prefer **Official Canva plugin Sign-In** (2-click UI auth inside Antigravity) so beginners never touch terminal API keys.
3. Pre-blend generated illustration backgrounds with `python scripts/snap_canvas_bg.py` before upload so zero box seams appear on slide canvases.
4. Enforce `>= 10.5 pt` readable copy, WCAG AA contrast (`>= 4.5:1`), zero fake `|` pipe tables, real Unicode math (`CO₂`, `R²`, `≤`), zero em-dashes (`—`), and varied slide rhythms.
5. Inspect rendered thumbnails (`canva-design-feedback`) and repair any clipping/overlap before concluding.
