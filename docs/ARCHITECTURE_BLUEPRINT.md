# Architecture Blueprint: `agy-skripsi-universal`

Dokumen ini memetakan bagaimana **AGY Skripsi Universal** dibangun secara realistis dari dua aset yang sudah teruji di ekosistem yang sama:
- **`agy-skripsi-stun` (`v1.6.2`)**: alur bimbingan skripsi ujung-ke-ujung (Fase 0-7B), audit naskah, Sempro Defense Studio (`Phase 5C`), slide Sempro 12+5, formulir konsultasi, `output_guard.py`, dan onboarding ramah pemula.
- **`researched-e2e`**: mesin multi-template `.docx` (`inspect_docx_template.py` + `build_paper_docx.py`), engine LaTeX/Overleaf, skill kualitatif & survei/PLS-SEM, dan dukungan dwibahasa (`humanizer-indonesia` + `humanizer-english`).

## 1. Status Realistis: Seberapa Jauh Bisa Universal?

| Lapisan | Tingkat Universalitas | Yang Berubah per Kampus | Strategi Teknis |
| :--- | :--- | :--- | :--- |
| **Alur Riset (Fase 1A-4, 6)** | ~95% universal | Bahasa (`id`/`en`) dan tradisi metode (kuantitatif, kualitatif, hukum, teknik, medis, sosial) | Gunakan seluruh skill riset lintas disiplin + deteksi metode otomatis |
| **Gaya Bahasa & Anti-Plagiasi** | ~85% universal | Batas Turnitin, batas kata abstrak, boleh/tidaknya kata "penulis", gaya *dkk.* vs *et al.* | Parameterisasi `audit_manuscript.py` dari `university_profile.json` |
| **Mesin `.docx` Skripsi (Fase 5 & 7)** | ~80% universal (dengan profil + *template cloner*) | Margin, heading (`1.1` vs `A.1.`), cover/pengesahan, penomoran Romawi/Arab, posisi caption, TTE/meterai | 2 mode: **`clone_template`** (kloning `.docx` kampus) + **`clean_builder`** (buat dari nol sesuai `university_profile.json`) |
| **Mesin LaTeX / Overleaf** | ~85% untuk kampus STEM/MIPA | `.cls`/`.bst` masing-masing kampus (ITB, ITS, UI Fasilkom, dll.) | Tarik `inspect_latex_template.py` + `build_paper_latex.py` dari `researched-e2e` |
| **Form Administrasi (Konsultasi, Pengesahan, Sempro)** | ~65% generik, sisanya khusus kampus | Kolom tabel, tanda tangan 1 vs 2 pembimbing, `NIP`/`NIDN`, logo, ada/tidaknya bingkai | Builder generik config-driven + mode tiru template `.docx` form user |
| **Slide Sempro / Sidang (Fase 5B & 7B)** | ~95% universal | Warna/logo kampus, durasi presentasi, atau template `.pptx`/Canva kampus | 3 mode tetap jalan: **`university_clean`** (pakai warna/logo kampus), **`custom_adapted`** (clone `.pptx`/PDF), **`canva_link`** |
| **Sempro Defense Studio (Fase 5C)** | ~90% universal | Hapus label khusus `PER-9` / `D-IV ASP/MKN/MAP` dari bank pola & audit | Generalisasi bank 72+18 pola agar murni anonim lintas kampus & disiplin, dengan opsi bonus "Isu Terkini & Konsep Prodi" yang bersifat opsional |

> **Catatan Jujur (Batas Realistis):** Tidak ada satu skrip otomatis pun yang bisa menjamin 100% *pixel-perfect* pada semua template Word aneh dari ribuan prodi tanpa satu kali inspeksi visual. Solusinya adalah **Inspect -> Build -> Verify XML -> Render PNG/PDF Preview -> Confirm**, ditambah `unverified_assumptions` yang transparan agar user tidak tertipu klaim palsu.

## 2. Roadmap Implementasi Core Kit (`v0.1.0-alpha` -> `v1.0.0`)

1. **`v0.1.0-alpha` (Tahap Ini)**: Konsep arsitektur, kontrak `PHASE_0_INTAKE_CHECKLIST.md`, skema `university_profile.example.json`, repositori publik terbuka, dan aturan lisensi.
2. **`v0.2.0`**: Port skill riset & penulisan universal (hapus seluruh hardcoded PKN STAN/STUN/PER-9/PER-4), tambah `humanizer-english`, `qualitative-research`, `survey-sem-psychometrics`, serta `template-adapter` khusus skripsi.
3. **`v0.3.0`**: Generalisasi `build_thesis_docx.py` (dukung heading `decimal_nested` & `alpha_numeral`, margin dinamis per kampus, 1-2 pembimbing, 0-N penguji, logo berwarna/BW, mode `clone_template` & `clean_builder`, plus opsi LaTeX/Overleaf).
4. **`v0.4.0`**: Generalisasi `build_form_docx.py`, `audit_manuscript.py`, `verify_thesis_docx.py`, dan `sempro_pattern_bank.json` + `audit_sempro_readiness.py` + `build_sempro_studio.py` agar 100% bebas istilah khusus satu kampus.
5. **`v0.5.0`**: Uji coba (*smoke test*) lintas 3 profil kampus berbeda secara nyata (misal: profil A desimal + Times New Roman 12 + APA 7th, profil B alfa-numerik + Arial 11 + IEEE/Harvard, profil C kualitatif dengan 2 pembimbing + tanpa TTE).
6. **`v1.0.0`**: Rilis siap pakai (`setup.ps1`, `setup.sh`, `setup_check.py`, `update_kit.py`, `BEGINNER_GUIDE.md`, `CHANGELOG.md`), baru kemudian bangun **landing page** terpisah.

## 3. Prinsip Isolasi Repo

Repositori ini (`agy-skripsi-universal`) berdiri **terpisah** dan tidak mencampur aset, data pribadi, maupun identitas khusus dari:
- `agy-skripsi-stun` (edisi khusus STUN)
- `my-gang-2627` (edisi khusus magang)
- `researched-e2e` (edisi artikel jurnal / policy brief / kajian riset)
