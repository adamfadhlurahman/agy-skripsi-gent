# Phase 0A Intake Checklist (Kontrak Anti-Halu Kampus)

Agar AI agent **tidak pernah mengarang aturan kampus**, setiap kali repo ini dipakai oleh mahasiswa dari universitas mana pun (UI, UGM, ITB, IPB, Undip, Unair, ITS, Brawijaya, Unpad, Binus, Telkom, UIN, PKN STAN, PTS daerah, dll., baik jenjang D3/D4/S1/S2), Fase 0A **wajib** mengisi dan memverifikasi `00. Pedoman Kampus/university_profile.json` sebelum menulis satu paragraf pun atau merender `.docx` / `.pptx`.

## 1. Kategori Dokumen yang Diminta dari User di Chat Pertama

| Prioritas | Bahan | Jika User Punya | Jika User Tidak Punya |
| :--- | :--- | :--- | :--- |
| **Wajib** | Identitas kampus, fakultas, prodi, jenjang, kota, `NIM`/`NPM`/`NRP`, jumlah pembimbing | Isi langsung ke `university_profile.json` | Tanya singkat dalam 1 pesan bernomor |
| **Sangat Disarankan** | PDF/DOCX **Pedoman Penulisan Skripsi / Tugas Akhir** resmi kampus | Ekstrak aturan terukur ke `university_profile.json` + catat sumber pasal/halaman | Cari pedoman resmi online (`search_web`) bila publik -> minta user konfirmasi; kalau tidak ada, pakai Default Akademik Indonesia & tandai di `unverified_assumptions` |
| **Sangat Disarankan** | **Template `.docx` kosong** (atau LaTeX `.tex/.cls/.bst` bila teknik/MIPA) | Jalankan `inspect_docx_template.py` / `inspect_latex_template.py` untuk kloning margin, font, style, dan header/footer | Generate dari nol pakai profil `document_geometry` yang sudah terverifikasi |
| **Opsional (Bernilai Tinggi)** | **1 contoh skripsi senior** (PDF/DOCX) prodi yang sama | Dipakai *read-only* untuk verifikasi visual layout cover, pengesahan, tabel, numbering, daftar isi | Gunakan standar bersih dari `university_profile.json` |
| **Opsional** | **Logo resmi kampus** (`.png` transparan, BW atau berwarna sesuai aturan) | Pasang di Cover & slide PPTX | Kosongkan slot dengan placeholder rapi tanpa mengunduh logo abal-abal |
| **Opsional** | **Template Form Administrasi** (Lembar Konsultasi, Pengesahan, Persetujuan Sempro) | Tiru layout kolom, label (`NIP`/`NIDN`), dan gaya tanda tangan | Pakai form generik bersih tanpa bingkai kaku |
| **Opsional** | **Template `.pptx` / link Canva kampus** atau warna branding fakultas | Mode `custom_adapted` (clone) atau `canva_link` (edit langsung) | Mode `university_clean` memakai `primary_color_hex` & `secondary_color_hex` kampus |
| **Opsional** | **1-2 tulisan lama user** di `05. Voice Reference/` | Kalibrasi gaya penulisan (`voice-penulis-id.md` / `en`) | Gaya akademik natural anti-AI sesuai jenjang |

## 2. Daftar Lengkap Parameter Kampus yang Wajib Terkunci (Zero Guesswork)

### A. Identitas & Kelembagaan
1. Nama resmi universitas, fakultas/sekolah/jurusan, program studi, jenjang (`D3`/`D4`/`S1`/`S2`), sebutan gelar, dan kota.
2. Label ID mahasiswa (`NIM`, `NPM`, `NRP`, `NIU`, dll.) dan label ID dosen (`NIP`, `NIDN`, `NIDK`, `NUPTK`, `NPU`).
3. Format kop/header halaman sampul & pengesahan (termasuk apakah kementerian/yayasan dicantumkan).
4. Aturan logo: berwarna vs hitam-putih/monokrom, posisi (atas judul vs tengah), dan ukuran (cm).

### B. Geometri & Tipografi Dokumen Word/LaTeX
1. Ukuran kertas (`A4` vs `B5`/`Quarto`/`Letter`) dan margin (`atas`, `bawah`, `kiri`, `kanan`), termasuk **margin atas khusus halaman pertama BAB** (misal `3 cm`, `4 cm`, `5 cm`, atau `7.5 cm`).
2. Apakah **cetak bolak-balik (*mirror/duplex margins*)** berlaku?
3. Font & ukuran teks isi, tabel, judul bab, judul subbab, caption, catatan kaki (misal `Times New Roman 12 pt` vs `Arial 11 pt` vs `Calibri 11 pt` vs `Garamond`).
4. Spasi baris: isi (`1.5` vs `2.0`), abstrak (`1.0`), daftar pustaka (`1.0`), tabel (`1.0`/`1.15`).
5. Indentasi paragraf baru (`first_line_indent_cm`, misal `1.0 cm` / `1.25 cm` / `1.5 cm`) vs blok dengan spasi antar-paragraf.

### C. Hierarki Heading, Penomoran & Daftar Otomatis
1. Skema bab (`BAB I PENDAHULUAN` vs `BAB 1 PENDAHULUAN`, satu baris vs dua baris, rata tengah vs kiri).
2. **Skema subbab** (krusial! Di Indonesia ada 2 mazhab besar):
   - Desimal bersarang (`1.1`, `1.1.1`, `1.1.1.1`)
   - Alfa-numerik (`A.`, `1.`, `a.`, `1)`, `a)`)
3. Penomoran halaman: sampul tidak bernomor, frontmatter Romawi kecil (`i, ii, iii`) di bawah tengah, isi Arab (`1, 2, 3`) di kanan atas kecuali halaman awal bab di bawah tengah (atau semua di bawah tengah).
4. Posisi caption tabel (umumnya di atas) & gambar (umumnya di bawah), serta apakah nomor berlanjut (`Tabel 1`, `Tabel 2`) atau per bab (`Tabel 2.1`, `Gambar 3.2`).
5. Apakah lampiran melanjutkan nomor halaman Arab atau memakai kode tersendiri (`L-1`, `Lampiran A-1`).

### D. Struktur Front Matter, Bab & Batasan Kuantitatif
1. Urutan halaman awal Proposal vs Skripsi Lengkap (beberapa kampus menempatkan Abstrak sebelum/sesudah Kata Pengantar; ada yang wajib `Abstract` Bahasa Inggris + `Abstrak` Bahasa Indonesia; ada yang wajib `Motto/Persembahan`, `Daftar Singkatan`, atau `Daftar Riwayat Hidup`).
2. Judul baku Bab I-V (misal `Bab II: Tinjauan Pustaka` vs `Landasan Teori` vs `Kajian Pustaka`; `Bab V: Simpulan dan Saran` vs `Penutup`; atau prodi teknik/hukum yang memakai Bab III Gambaran Umum / Bab IV Perancangan / dst.).
3. Batas kata abstrak (umumnya 150-250 kata, kadang 300), jumlah paragraf (1 vs 3 paragraf), dan jumlah kata kunci (3-5).
4. Minimal jumlah pustaka, persentase jurnal terkini (misal minimal 80% 5-10 tahun terakhir), serta batas maksimal kemiripan Turnitin/iThenticate (umumnya 15%-25%).
5. Minimal jumlah sesi bimbingan proposal & skripsi sebelum diizinkan sidang.

### E. Sitasi, Bahasa & Etika Penulisan
1. Gaya sitasi resmi (`APA 7th`, `APA 6th`, `IEEE`, `Harvard`, `Vancouver`, `Chicago Footnote`, `Turabian`, `MLA`, `OSCOLA/Hukum`).
2. Konvensi *et al.* vs *dkk.*, `&` vs `dan` di dalam kurung, dan posisi `Daftar Pustaka` (hanging indent berapa cm).
3. Aturan sudut pandang: pasif murni (tanpa "penulis") vs boleh "penulis/peneliti" (selalu melarang "saya/aku/kami/kita/anda").
4. Bahasa utama (`id` atau `en`), italic istilah asing, dan kepatuhan EYD V / KBBI.
5. Format pengesahan & TTE: tanda tangan basah, TTE dengan teks *"Ditandatangani secara elektronik"*, atau posisi e-meterai di kiri TTE pada pernyataan keaslian.

### F. Spesifikasi Sempro & Sidang
1. Durasi paparan sempro/sidang (7, 10, 12, atau 15 menit) -> menentukan jumlah slide inti.
2. Jumlah penguji/pembahas dan apakah ada sesi tanya jawab mata kuliah dasar prodi di luar proposal.
3. Apakah user ingin profil publik dosen pembahas diriset secara **privat lokal** (gitignored) untuk `Phase 5C`.

## 3. Aturan Konfirmasi Wajib (Approval Gate)

Sebelum `Phase 1` atau `Phase 5` berjalan, agent **harus** menampilkan ringkasan 1 tabel pendek berisi seluruh asumsi yang diambil + daftar **`unverified_assumptions`**, lalu meminta konfirmasi `"Oke"` / koreksi dari user. Tanpa konfirmasi tersebut, skrip build tidak boleh mengklaim *"100% sesuai pedoman kampus"*.
