# Feedback & temuan — Pulau di Brasil yang Dilarang Didatangi

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|
| 2026-11-08 | agen | Judul & sumber globe (cream) tak terbaca di atas daratan cyan tema gelap | Halo warna kertas (`-webkit-text-stroke`) di #g-title/#g-src — mesin, semua tema | tools/hf/build.py |
| 2026-11-08 | agen | Teks unggahan meluber keluar layar ponsel (s01, s10); catatan list "US$30.000/ekor" kepanjangan | Ponsel diperlebar, teks diperpendek; list ≤ 18 karakter per butir | guidelines/visual.md |
| 2026-11-08 | agen | CNN Brasil 504 dihitung tautan mati | `cek_sumber.py`: 5xx = INFO (sementara), tidak di-cache | tools/cek_sumber.py, skill /riset-topik |
| 2026-11-08 | agen | Sudut terbaik datang dari studi tentang misinformasi topik itu sendiri (Borges dkk. 2026: 94% konten salah) | Dijadikan hook & tulang punggung naskah | skill /riset-topik |
| 2026-11-08 | pemilik | Draf ditonton: "oke" — tanpa koreksi | Render final; lanjut 3 video EN | hanya video ini |
| 2026-11-09 | pemilik | "konsep, visual, naskah sudah oke"; topik terasa random bagi awam Indonesia ("kenapa saya harus tahu ini") | Topik video ini dibiarkan; kriteria baru untuk topik berikutnya | guidelines/pemilihan-topik.md, naskah-dan-hook.md, skill cari-topik/riset-topik/naskah, docs/PRD.md |
| 2026-11-09 | pemilik | TTS "beberapa bagian agak kaku… intonasi kurang pas atau kurang penekanan"; tempo sudah pas; "jangan di fiks kan dulu" | Final ditahan (status produksi); uji perbaikan TTS besok | guidelines/audio.md (masalah terbuka) |
