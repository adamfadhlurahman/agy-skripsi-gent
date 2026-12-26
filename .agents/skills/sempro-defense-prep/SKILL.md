---
name: sempro-defense-prep
description: Universal Pre-Sempro Golden Thread readiness auditor and interactive offline Defense Studio builder (`Sempro_Defense_Studio.html`) for ANY university, study program, language (`id`/`en`), and research method (quantitative causal, survey/PLS-SEM, qualitative, mixed methods, policy simulation, system design). Anonymized 90-pattern bank (72 core + 18 optional bonus), zero-hallucination 4-block answers, optional private local examiner background profiling (gitignored), Mock-Sidang timer, Citation Proof Vault, and Post-Sempro Revision Tracker.
license: MIT
---

# Sempro Defense Prep (Universal `Phase 5C`)

Prepares students from **any university** to defend their Thesis Proposal confidently without hallucinated answers.

## Workflow
1. **Run Objective Readiness Audit:**
   ```powershell
   python scripts/audit_sempro_readiness.py --config thesis_config.json --drafts-dir "03. Drafts" --lit-dir "01. Literature" --out "03. Drafts/sempro_audit_report.json"
   ```
   Automatically detects research method (`quantitative_causal`, `quantitative_descriptive`, `qualitative`, `mixed_methods`, `descriptive_simulation`, `descriptive_design`) and checks 12 readiness gates (Golden Thread alignment, RQ-to-method match, access/limitation mitigation, academic prose cleanliness, citation backing).
2. **Map `>= 50` Deep Core Q&As + `90/90` Enriched Patterns + Synced `deck_slides`:**
   Read `.agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json` (`v1.1.0`: `72` core Proposal patterns + `18` optional bonus `biru` patterns — **all 90 patterns carry comprehensive `model_answer` + `followup_answer`**).
   Generate **`>= 50` personalized Q&A entries** in `03. Drafts/sempro_defense_pack.json` using the zero-hallucination contract:
   - `honesty_status`: `TERDUKUNG_KUAT` | `PERLU_PERKUAT` | `BELUM_ADA_BUKTI`
   - `answer_oral` (20-45s spoken cadence), **`answer_deep`** (full comprehension paragraph), `evidence_anchor`, `pivot_script` (honest fallback when evidence is incomplete), **`followup_trap` + `followup_answer`** (never leave a bare follow-up!).
   - **`deck_slides`**: 1-to-1 synced slide list (`index`, `code`, `section`, `title`, `duration_sec` supporting **`5'`, `10'`, `15'`, or default `20 menit` / `1200s`**, `bullets`, and oral `script` matching Speaker Notes) so the **Simulasi Paparan** tab always mirrors the student's actual Canva/PPTX slides! For strict **`5-minute` formats (~550-650 spoken words)**, focus core slides on *Background & Gap*, *RQ & Objectives*, *Conceptual Framework*, *Method & Rationale*, and *Contribution*, and prepare **100% native editable `Lampiran / Appendix` slides** for the discussion session (*Golden Thread*, *Method vs Alternatives*, *2-3 Prior Studies Diff*, *Data Readiness*).
   - **`glossary_30s` (Kamus Utuh Pra-Sempro, Anti-Halu & PDF-Verified):** Build a thorough glossary of unfamiliar technical/foreign/method terms (`12-50+` entries depending on proposal density), each carrying `category`, `pronunciation`, `simple_def` (plain language), `analogy`, `example_proposal`, `why_it_matters`, `proposal_loc` (exact printed page & official TOC section — **never** `Sistematika Penulisan` / `Table of Contents`), and `sources` (complete substantive body quotes with `PDF_VERIFIED`, or honest `PDF_SUMMARY` for garbled-OCR scans / numeric tables, or `DAFTAR_PUSTAKA_ONLY`). Verify via:
     ```powershell
     python scripts/verify_glossary_sources.py --pack "03. Drafts/sempro_defense_pack.json" --lit-dir "01. Literature" --audit
     ```
     *(Never cite author headers, emails, JEL codes, library CIP blocks, TOC dots, or mid-word slices!)*
3. **Optional Private Examiner Profiling (Strictly Local & Gitignored):**
   If the user shares their assigned *Dosen Pembahas* / examiner names, research only **public academic background** (Google Scholar, SINTA, university faculty bio, published topics) AND official public faculty portrait URL (if available; save resized base64 `photo_data_uri` or `photo_url` with monogram fallback — NEVER fabricate or AI-generate a lecturer's face!). Store locally in `03. Drafts/dosen_pembahas_profile.json` (gitignored, NEVER committed to public repos).
4. **Build Offline Animated Warm-Editorial HTML Studio (`v3.6`):**
   ```powershell
   python scripts/build_sempro_studio.py --pack "03. Drafts/sempro_defense_pack.json" --bank ".agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json" --profile "03. Drafts/dosen_pembahas_profile.json" --out "06. Output PPTX/Sempro_Defense_Studio.html"
   ```
   *(Optional: pass `--slides-dir "06. Output PPTX/slide_previews"` to embed crisp `WebP/PNG` slide previews inside **Simulasi Paparan**, populate `meta.schedule` for an official schedule/room/Zoom card on **Ringkasan**, and pass `--serve-qr` or run `python scripts/share_sempro.py "06. Output PPTX/Sempro_Defense_Studio.html"` to open on a phone/tablet over local Wi-Fi via QR code.)*
   Produces a single-file offline interactive HTML studio (zero CDN, **fully responsive on phone/tablet/desktop** with 3-state grids, card-reflow tables on `<= 720px`, auto-sizing CSS Grid 3D Flashcards + swipe, WCAG AA contrast, built-in **Bagikan / HP modal** with progress-embedded HTML download / Web Share API / Export-Import Progress JSON / live QR when served, warm cream-espresso-orange animated aesthetic, ambient orbs, scroll reveals, SVG progress rings, sliding tab indicator, dark/light warm theme, dedicated **`Simulasi Paparan`** tab synced to `deck_slides`, **`Panel Dosen`**, Citation Proof Vault, **Kamus Utuh Pra-Sempro** with `Mode Baca Utuh` + `Mode Flashcard 3D` + search/category filters + verified PDF provenance boxes, Revision Tracker with JSON/MD export, and `@media print` PDF booklet output). Keep visible slides free of timers, cover meta pills, and internal audit notes (put those inside Studio's collapsible **Catatan Kesiapan Internal**!).
