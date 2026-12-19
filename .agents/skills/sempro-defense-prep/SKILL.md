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
2. **Map Q&A From Proposal + 90-Pattern Bank:**
   Read `.agents/skills/sempro-defense-prep/references/sempro_pattern_bank.json` (`72` core Proposal patterns: `hijau`/`kuning`/`merah`, plus `18` optional bonus `biru` patterns kept cleanly separated).
   Generate grounded Q&A entries in `03. Drafts/sempro_defense_pack.json` using the 4-block zero-hallucination contract:
   - `evidence_status`: `TERDUKUNG_KUAT` | `PERLU_PERKUAT` | `BELUM_ADA_BUKTI`
   - `direct_answer`, `proposal_evidence`, `pivot_script` (honest academic fallback when evidence is not yet complete!).
3. **Optional Private Examiner Profiling (Strictly Local & Gitignored):**
   If the user shares their assigned *Dosen Pembahas* / examiner names, research only **public academic background** (Google Scholar, SINTA, university faculty bio, published topics) and store results locally in `03. Drafts/dosen_pembahas_profile.json` (gitignored, NEVER committed to public repos). Keep tone respectful and professional.
4. **Build Offline Anti-Slop HTML Studio:**
   ```powershell
   python scripts/build_sempro_studio.py --pack "03. Drafts/sempro_defense_pack.json" --audit "03. Drafts/sempro_audit_report.json" --out "06. Output PPTX/Sempro_Defense_Studio.html"
   ```
   Produces a single-file offline interactive HTML workbook with light/dark toggle, Mock-Sidang stage, configurable timer matching `university_profile.json` (`sempro_duration_minutes`), Citation Proof Vault, 30-second glossary, Revision Tracker (`localStorage` + JSON/MD export), and 1-click `@media print` PDF booklet output.
