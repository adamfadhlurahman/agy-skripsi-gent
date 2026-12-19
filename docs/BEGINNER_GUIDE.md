# Panduan Pemula / Beginner Guide (`agy-skripsi-gent`)

Kamu **tidak perlu** bisa ngoding, terminal, Git, atau LaTeX untuk memakai kit ini.

## 3 Langkah Mulai (Kurang dari 5 Menit)

1. **Siapkan AI agent di laptop** (pilih salah satu): **Antigravity (AGY)**, **Claude Code**, **OpenAI Codex**, **Cursor**, atau **Gemini CLI**. *(Disarankan paket Pro agar tidak sering kena limit saat sesi riset panjang.)*
2. **Download / clone folder ini** ke laptopmu (misalnya `D:\Skripsiku\`).
3. **Buka folder ini di AI agent, lalu chat biasa:**
   - Bahasa Indonesia:
     > *"Halo, aku mahasiswa [Nama Universitas / Prodi / Jenjang]. Ini panduan penulisan skripsiku (kalau ada di folder `00. Pedoman Kampus/`). Bantu aku cek kesiapan laptop dan pandu dari awal sampai selesai ya."*
   - English:
     > *"Hi, I am a [Degree] student at [University / Program]. My thesis guidelines are inside `00. Pedoman Kampus/`. Please check my setup and guide me step by step from start to finish."*

## Pilih Titik Mulaimu (Tinggal Copy-Paste ke Chat!)

Kamu **tidak harus mulai dari nol**. Agent otomatis mendeteksi posisi skripsimu dan melewati fase yang sudah beres:

* **Kalau baru mulai dari nol (belum ada judul):**
  > *"Halo, aku mahasiswa [Universitas / Prodi / Jenjang]. Aku belum punya ide sama sekali. Pandu aku dari awal sampai selesai dan cek kesiapan laptopku dulu ya."*
* **Kalau sudah punya Proposal Bab I-III & mau siap-siap Sempro:**
  > *"Halo, proposal Bab I-III ku sudah ada di folder `03. Drafts/` (atau file `.docx` ini). Tolong baca, cek kesiapan Sempro-ku, lalu buatkan Sempro Defense Studio dan slide paparannya."*
* **Kalau sudah pasca Sempro / tinggal lanjut Bab IV-V (paling umum!):**
  > *"Halo, aku sudah lulus Sempro. Ini file Proposal Bab I-III ku, catatan revisi penguji (kalau ada), dan data mentahku di `02. Data & Analysis/`. Tolong baca otomatis format kampus dari proposal ini, skip fase awal, dan bantu olah data sampai Bab IV-V, skripsi lengkap, dan slide sidang."*
* **Bahasa Inggris (English):**
  > *"Hi, I have already passed my proposal seminar. Please inspect my approved `Proposal.docx` to auto-detect formatting and voice, skip Phases 1-5, and help me complete data analysis, Chapters IV-V, final thesis formatting, and defense slides."*

## Apa yang Sebaiknya Kamu Taruh di `00. Pedoman Kampus/`?
- **PDF Pedoman Tugas Akhir / Skripsi** kampusmu (jika punya).
- **Template Word (`.docx`)** atau folder **LaTeX (`.tex/.cls/.bst`)** kampusmu (opsional; kalau tidak punya, kit akan buat dari nol sesuai aturan).
- **1 contoh skripsi senior** (PDF/DOCX, opsional, hanya untuk referensi layout).
- **Logo resmi kampus** (`.png`, opsional).
- **1-2 tulisan lamamu** taruh di `05. Voice Reference/` agar gaya tulisan AI menyerupai gaya bahasamu sendiri.

## Tips Penting
- **Jangan panik jika kamu belum punya judul:** Bilang saja *"Aku belum punya ide sama sekali"*. Agent akan memandu lewat Fase 1A.
- **Edit manual di Word aman:** Jika kamu sudah mengedit file `.docx` atau `.pptx` hasil generate, `output_guard.py` akan otomatis menahan overwrite dan meminta izinmu dulu.
- **Update ke versi baru tanpa hapus progres:** Cukup ketik *"Tolong jalankan `python scripts/update_kit.py`"* di chat.
