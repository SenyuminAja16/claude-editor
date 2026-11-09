# Feedback & temuan — Cuma di Korea: Kipas Angin Bisa Membunuh?

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|
| 2026-11-08 | agen | Caption (y 1090) menabrak isi adegan pustaka (sub judul, catatan timeline, stempel doc) — 4 error layout | Caption dipindah ke y 1280; isi adegan pustaka dibatasi ≤ y 1265 (`tools/hf/build.py`, `scenes.py`) | guidelines/visual.md |
| 2026-11-08 | agen | Cek variasi GAGAL: 0 adegan unik, pustaka 92% durasi | 8 adegan unik `src/` dari `composition/src_gen.py` (kipas berputar, kamar, termometer) → pustaka 40% | skill /naskah (rencana adegan unik sejak naskah) |
| 2026-11-08 | agen | Judul 2 baris menimpa baris sumber di adegan buatan sendiri | Judul + sumber ditumpuk dalam satu blok `.head` (bukan posisi absolut terpisah); teks sumber min. 28 px | guidelines/visual.md |
| 2026-11-08 | agen | Kata kunci hook baru muncul 0,45 dtk → frame 0 belum "jadi" | Adegan hook: judul & kata kunci sudah tampil di t = 0, hanya "punch" skala | guidelines/visual.md |
| 2026-11-08 | agen | Pemilik butuh video untuk menilai preview, lembar kontak saja kurang | Draf MP4 `renders/001-id-preview-draft.mp4` (`npx hyperframes render -q draft`) | guidelines/produksi.md, skill /batch |
| 2026-11-08 | pemilik | Preview draf ditonton: "sementara ini sudah oke" — tanpa koreksi | Lanjut render final; 002–003 dikerjakan bertahap | hanya video ini |
| 2026-11-08 | agen | Render final selesai (94,6 dtk, −14,8 LUFS, QA PASS 0 fail 2 warn: durasi > 90 dtk) | Siap ditonton pemilik sebelum unggah; FB Reels via API mungkin menolak > 90 dtk | skill /naskah (batas durasi) |
| 2026-11-09 | pemilik | "konsep, visual, naskah sudah oke"; topik terasa random bagi awam Indonesia ("kenapa saya harus tahu ini") | Topik video ini dibiarkan; kriteria baru untuk topik berikutnya | guidelines/pemilihan-topik.md, naskah-dan-hook.md, skill cari-topik/riset-topik/naskah, docs/PRD.md |
| 2026-11-09 | pemilik | TTS "beberapa bagian agak kaku… intonasi kurang pas atau kurang penekanan"; tempo sudah pas; "jangan di fiks kan dulu" | Final ditahan (status produksi); uji perbaikan TTS besok | guidelines/audio.md (masalah terbuka) |
| 2026-11-09 | pemilik | "divariasikan lagi bagian globenya mungkin bisa dibikin peta 2 dimensi" → "gass" | g01 globe → `world` varian rute (Jakarta → Korea, ± 5.200 km); draf ulang | tools/hf/scenes.py (t_world), build.py, theme.py D&N, guidelines/produksi.md, series/*.md, skill naskah, docs/PRD.md |
| 2026-11-09 | pemilik | "petanya… berbentuk lonjong harusnya peta yang benar benar kotak" | Proyeksi Equal Earth → Miller; bingkai = seluruh peta dunia tanpa celah; draf ulang 001 & 005 | tools/hf/scenes.py (t_world), guidelines/produksi.md |
| 2026-11-09 | pemilik | "lebih di kontraskan lagi petanya" | atlas: daratan krem terang + batas tinta di laut biru digelapkan; dossier: daratan tinta 55% di kertas putih; radar: daratan lebih terang + negara fokus garis tebal | tools/hf/scenes.py (t_world), guidelines/produksi.md |
| 2026-11-09 | pemilik | Uji TTS A–E → "sudah bagus yang awal ternyata" | Suara tetap A (setelan sekarang); tidak ada perubahan audio | guidelines/audio.md, skill naskah, docs/PRD.md |
