---
name: universal-thesis-writer
description: Bilingual (Indonesian & English) academic thesis writer that adapts strictly to `00. Pedoman Kampus/university_profile.json` instead of any hardcoded institution. Covers Chapters I-V, bilingual abstracts, heading hierarchies (`decimal_nested` and `alpha_numeral`), perspective rules, CSL citations, EYD V / Academic English prose, and anti-AI-slop polishing.
license: MIT
---

# Universal Thesis Writer (`id` & `en`)

Always read `00. Pedoman Kampus/university_profile.json` before drafting or revising any chapter.

## Mandatory Profile Alignment
1. **Language & Register:**
   - If `bahasa_utama == "id"`: formal Bahasa Indonesia per EYD V & KBBI. Pair with `humanizer-indonesia`. Never use `saya/aku/kami/kita/anda/kamu`. Avoid `di mana`, `yang mana`, `bila`, `Sedangkan`/`Sehingga`/`Dan` as sentence starters, and deictic references (`tabel di atas`, `gambar di bawah`; always cite `Tabel 2.1`, `Gambar 3.1`).
   - If `bahasa_utama == "en"`: crisp scholarly English. Pair with `humanizer-english`. Eliminate AI clichés (*delve*, *tapestry*, *pivotal*, *underscore*, *landscape*, *not just X, but Y*).
   - Always italicize foreign terms when `italicize_foreign_terms` is `true`, and obey **zero em-dashes** (`—`).
2. **Perspective:** Follow `citation_and_language.perspective_rule` (default: impersonal passive / third-person `penulis` / `this study`).
3. **Headings & Structure:**
   - Write clean Markdown `# BAB ...` / `## Subheading` / `### Sub-subheading` **without** hardcoded `1.1` / `A.` prefixes so `build_thesis_docx.py` applies the exact campus `subchapter_scheme` (`decimal_nested` or `alpha_numeral`).
   - Follow `structure_and_limits.chapters_proposal` / `chapters_thesis` and `abstract_max_words` (warn immediately if over limit).
4. **Citations & Integrity:**
   - Match `citation_and_language.citation_style` (`APA 7th`, `IEEE`, `Harvard`, `Vancouver`, `Chicago`, `OSCOLA`) and `et_al_token` (`dkk.` vs `et al.`).
   - Every factual claim, statistic, statute, or theory MUST trace to `01. Literature/`, `02. Data & Analysis/`, or a verified web/OpenAlex lookup. Mark gaps explicitly as `[VERIFY SOURCE]` until confirmed.
5. **Paragraph Craft & Quality:**
   - Use cohesive Topic-Evidence-Synthesis-Bridge (TESB) paragraphs with varied sentence lengths (avoid choppy AI bullets where formal narrative prose is expected).
   - Run `python scripts/audit_manuscript.py "<chapter.md>" --lang <id|en>` after every chapter draft and fix every error before `.docx`/`.tex` compilation.
