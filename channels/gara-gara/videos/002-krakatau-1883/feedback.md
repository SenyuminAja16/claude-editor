# Feedback & temuan — Krakatau 1883: hari ketika dunia mendengar Indonesia

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|
| 2026-11-13 | QA render final | 28c: lengan Morris menembus meja saat pindah baris (IK), pena meleset sampai 12 cm | IK diberi syarat pergelangan ≥ 3 cm di atas kertas; akar tokoh ikut pena (badan disembunyikan di 28c); kamera mundur sedikit | `dunia.py` `ik(atas=…)` — berlaku untuk adegan menulis berikutnya |
| 2026-11-13 | QA render final | 33b: frame 27–30 & 37–39 berubah jadi laut licin (sama persis tiap render ulang) | Bidang laut raksasa (presisi kedalaman) disembunyikan di 33b; batu apung jadi grid bertekstur gambar | `tools/qa_kedip.py` untuk cek kedip; catatan di memori render |
| 2026-11-13 | QA render final | Subtitel separuh masuk zona kontrol YouTube (150 px bawah) | Grup subtitel dinaikkan 55 px (bawah teks y 915) | channels/gara-gara: subtitel 16:9 tetap di atas 150 px bawah |
| 2026-11-13 | Pemilik (tonton v1) | Tempo narator terlalu cepat, cerita kurang "dalam"; menit 5 ke atas seru tapi cepat; menit 7 temponya pas | Ukur: kecepatan bicara sama di semua menit (±175 kata/mnt saat bicara); menit 7 beda di jeda (17 dtk/menit, rata 0,8 dtk) dan shot lebih panjang (6,7 dtk); menit 1–4 hanya 6–9 dtk jeda | rencana v2: tempo ala menit 7 di seluruh video |
| 2026-11-13 | Pemilik | Jam saku (pembuka) terlalu silau, jamnya kurang terlihat; transisi detik 6 bikin pusing | Muka jam putih terang + DOF kabur; potongan 1a→1b = sudut lain benda sama (lompatan), lalu layar memutih | rencana v2: jam versi baru (beberapa varian) |
| 2026-11-13 | Pemilik | Terlalu sering pindah waktu/tempat, terlalu singkat, tanpa transisi; 1:43 Charles Bal vs Loudon membingungkan; 2:13 balik ke Loudon tanpa penanda; New York → masa kini jelek dan mendadak | Terukur 48 pindah lokasi dalam 9,5 menit (±1 per 12 dtk; 2:22–3:32 bolak-balik tiap 3–6 dtk), semua potong keras, tanpa kalimat jembatan | channels/gara-gara: aturan transisi cerita & visual (v2) |
| 2026-11-14 | QA render v2 | 34m: warga & pemadam tak terlihat; 32a/36b/37a nyaris diam | Tokoh 34m didekatkan ke trotoar kanan kamera; dorongan kamera di 32a/36b/37a (render ulang Colab); 32a masih nyaris diam → zoom maju 7 % di video (ffmpeg) | hanya video ini |
| 2026-11-14 | QA teks v2 | Subtitel kembali ke posisi lama (top 760) — perbaikan v1 dulu hanya diubah di `teks.html`, tertimpa saat `rakit.py` dijalankan ulang | `rakit.py` diubah ke `top: 705px`, render ulang; qa_teks 353 → 3 peringatan (tepi, wajar) | perbaikan komposisi selalu di `rakit.py`, bukan di HTML hasil |
| 2026-11-14 | Pemilik | v2 disetujui ("approved"); perbaikan lanjutan menunggu data penonton | Status `disetujui`, final = `renders/krakatau-v2.mp4` | — |
