# PRD & catatan proyek — Studio animated storytelling 2D

Dokumen hidup. Perbarui setiap ada keputusan atau pekerjaan selesai. Terakhir diperbarui: **2026-11-07**.
Rencana konten: `rencana-konten.md`. Aturan untuk agen: `CLAUDE.md`.

## 1. Tujuan
6 channel faceless 2D animated storytelling (3 pilar × ID/EN), video 9:16, diunggah native ke
TikTok, YouTube, Instagram, Facebook. Satu orang + agen. Kualitas & akurasi di atas kuantitas.

## 2. Status
| Area | Status |
|---|---|
| Stack produksi (HyperFrames, TTS, whisper, QA) | ✅ siap (lihat memori & `tools/`) |
| Nama & handle 6 channel | ✅ diklaim · **2026-11-09: hanya 3 channel ID aktif**, 3 EN diarsip (akun tetap ada) |
| Struktur proyek & panduan | ✅ kerangka dibuat 2026-11-07 |
| Style bible & hook Dunia & Negara | 🟡 draf v1 terisi (label [U] belum diuji) — `reports/Style bible dan hook Selayang Bumi.md` |
| Video | ⬜ mulai dari nol (pilot Jepang dihapus 2026-11-07; contoh format di `channels/_template/contoh/`) |
| Style bible & hook Tubuh & Sains, Kisah & Sejarah | 🟡 v1 + bank hook v2 terisi + tema mesin jalan (lab 7 seri × 2 bahasa lolos `check`) — `reports/Style bible pilar Sains dan Sejarah.md` |
| Branding akun (logo, banner, bio) | ⬜ setelah style bible |
| Suara final (kloning / ElevenLabs) | ✅ ElevenLabs Creator; suara per channel dipilih (Pratama, Bian, Putra, Drew, Max, Ian) |

## 3. Log keputusan
| Tanggal | Keputusan |
|---|---|
| 2026-11-06 | Gaya: 2D flat + momen 3D (Three.js). Tanpa AI video generator. Render hanya dengan HyperFrames. |
| 2026-11-06 | 3 pilar + seri musiman Kisah Islami (akun ID). |
| 2026-11-07 | Nama: Selayang Bumi / Passport Doodle, Ngeh Sains / Secretly Why, Lembar Zaman / Kronika Tales. Nama ID & EN beda total, tanpa merek payung. |
| 2026-11-07 | Seri #1 diganti jadi "Cuma di Negara Ini" / "Only in This Country" (hindari kemiripan dengan Kok Bisa?). |
| 2026-11-07 | 3 seri aktif per channel (1 utama + 2 pendamping); peluncuran bertahap per pilar. |
| 2026-11-07 | Pasangan ID+EN berbagi master visual; beda di brand, hook, tone. Panduan berlapis: umum → pilar → channel → video. |
| 2026-11-07 | Tiap seri punya gaya visual sendiri di atas DNA bersama pilar (lapisan `series/<seri>.md`). |
| 2026-11-07 | Deep research style bible & hook dijalankan per pilar, saat tahap pilar itu tiba. |
| 2026-11-07 | **Mengganti "master visual bersama":** ID & EN berbagi naskah/riset/struktur, tapi kulit visual beda per channel (Selayang Bumi flat "jurnal paspor", Passport Doodle "buku sketsa" rough.js). Alasan: deteksi duplikat Meta/TikTok. (`reports/Visual beda penonton ID dan EN.md`) |
| 2026-11-07 | Topik wajib lolos rubrik `guidelines/pemilihan-topik.md` (skor ≥ 18/23, gerbang fakta & kepatuhan). Taruhan (bahaya/uang/tubuh/skala) diutamakan di atas keanehan ringan, berdasar cek permintaan YouTube. Antrean 002–006 di `channels/dunia-negara/bank-topik.md`. |
| 2026-11-07 | Mesin produksi bersama: `tools/produce.sh` + `tools/hf/` (build generik, 8 tipe adegan, tema per seri, TTS ber-cache, paket upload). `script.json` = satu sumber naskah. Produksi per batch 3 video, stok 6–9 video. |
| 2026-11-07 | Variasi antar-episode wajib & terukur: min. 3 adegan unik, pustaka ≤ 60% durasi, ikon tidak berulang dari 5 episode terakhir, varian tata letak otomatis per episode. Cek `tools/hf/variasi.py` memblokir render. Pustaka ikon ±12.500 (MIT). |
| 2026-11-07 | Dunia & Negara: 1 video/hari, 3 seri **bergantian per hari** (CN → AT → TM → ulang), bukan 60% seri utama. Antrean 002–010 di `bank-topik.md`. |
| 2026-11-07 | Pilar Tubuh & Sains dan Kisah & Sejarah ikut pola Dunia & Negara (rotasi 3 seri harian). Kulit: Ngeh Sains "Stiker Kartun Pop" (terang) vs Secretly Why "Night Scan" (gelap); Lembar Zaman "Poster Sablon" (bidang pekat) vs Kronika Tales "Engraved Storybook" (perkamen). Stempel tetap milik Dunia & Negara. Kisah Islami tanpa musik melodis. (`reports/Style bible pilar Sains dan Sejarah.md`) |
| 2026-11-07 | Topik boleh diulang hanya dengan `sudut_baru` + narasi & visual baru; `tools/cek_duplikat.py` memblokir render bila narasi ≥ 35% sama / adegan identik. |
| 2026-11-07 | File musik `.mp3` tidak masuk git (±67 MB); hanya `library/music/tracks.json` + README yang di-commit (keputusan pemilik). |
| 2026-11-07 | Musik latar: pustaka 23 trek CC0 (Freesound) di `library/music/`, `music_pool` per seri, rotasi otomatis per episode, −12 LUFS. |
| 2026-11-07 | Hook ID & EN wajib beda pola (bukan terjemahan); bank hook v2 di `hooks.md` tiap channel. (`reports/Hook menarik Selayang Bumi dan Passport Doodle.md`) |
| 2026-11-07 | Ritme tetap **1 video/hari per channel** (6 video/hari saat semua pilar jalan). Objek topik harus menarik bagi penonton channel itu: familiar **atau** memikat dengan sendirinya walau asing (tujuan akhirnya wawasan). Kawah Ijen → ID. |
| 2026-11-07 | **Topik default berbeda per channel** (ID ≠ EN) walau pilar & seri sama — mengganti "satu topik untuk dua channel" (pemilik: lebih banyak peluang viral). Antrean per channel di `bank-topik.md`; video satu channel (`new_video.py --bahasa`), nomor episode per channel; topik dua channel tetap boleh bila kuat di dua pasar; topik pemenang dibawa menyeberang. Konsekuensi: riset & naskah ±2× per hari tayang. |
| 2026-11-07 | Pilot 001 Jepang dihapus; produksi dimulai dari nol (permintaan pemilik). Pelajarannya tetap di panduan; arsip lengkap di git `e150061`. |
| 2026-11-07 | Skill hidup: setiap masukan/evaluasi pemilik dan pelajaran agen selama produksi memperbarui skill terkait di `.claude/skills/` (lewat `/feedback`), bukan hanya panduan. |
| 2026-11-07 | Topik sebaiknya menambah wawasan, tapi **tanpa aturan ketat** (pemilik: "jangan terlalu ketat dan pastikan saja isinya menarik"): tiap episode punya momen "oh, ternyata"; kolom "Sudut menarik (opsional)" di antrean. |
| 2026-11-07 | Alur kerja berbasis skill (`/cari-topik` → `/riset-topik` → `/naskah` → `/reviu-ustaz` → `/evaluasi`, `/batch`, `/feedback`) + gerbang otomatis naskah/kepatuhan/sumber di `produce.sh`. Naskah wajib merujuk nomor klaim per adegan. |
| 2026-11-07 | Bank hook v2 untuk Ngeh Sains, Secretly Why, Lembar Zaman, Kronika Tales (8 baris/seri + rencana pasangan ID/EN antrean 001–009). |
| 2026-11-07 | Pemilik menyerahkan penilaian ke agen ("saya percaya anda"): Kisah Islami **tetap** sebagai seri musiman Lembar Zaman (target Isra Mi'raj 5 Jan 2027); 41 trek musik baru dipertahankan semua, penyaringan dilakukan saat review video pertama tiap seri; kulit 6 channel disetujui sebagai v1, diuji ulang di ponsel. |
| 2026-11-07 | ElevenLabs ditambahkan sebagai mesin TTS opsional per set suara (`"engine": "elevenlabs"` di `script.json`), Edge tetap default. Akun pemilik saat ini free: tanpa suara Library via API & non-komersial → hanya untuk tes sampai paket berbayar dipilih. |
| 2026-11-07 | ElevenLabs Creator aktif. Suara brand per channel dipilih pemilik: Selayang Bumi=Pratama, Ngeh Sains=Bian, Lembar Zaman=Putra, Passport Doodle=Drew, Secretly Why=Max, Kronika Tales=Ian (`channel.json` → `voice`). Lembar Zaman diberi unsur komedi di alur (kecuali Kisah Islami). Kronika Tales diberi sudut misteri. |
| 2026-11-07 | Kronika Tales: seri Asal-Usul Merek diganti **Misteri Sejarah / Unsolved History** (#22, `series/misteri-sejarah.md`, tema `assets/misteri-sejarah/`). Rotasi EN = KN → MS → SJ; Asal-Usul Merek tetap di Lembar Zaman. Pemilik: "gass b". |
| 2026-11-07 | Lembar Zaman juga mengganti Asal-Usul Merek dengan **Misteri Sejarah** (pemilik memilih dari 4 opsi). AM jadi cadangan nonaktif; rotasi kedua channel = KN → MS → SJ, topik ID ≠ EN. |
| 2026-11-08 | Brand channel dibuat umum (tanpa nama seri). Ilustrasi avatar/banner boleh dibuat dengan Codex image generation (gambar diam, tanpa teks); teks ditumpuk dengan font channel. Larangan AI video generator tetap berlaku. |
| 2026-11-08 | Setiap channel berdiri sendiri di profil publik: deskripsi/bio tidak menyebut channel pasangan ID/EN; link antar-platform hanya ke sosmed channel itu sendiri (YouTube ↔ FB/TikTok/IG). |
| 2026-11-08 | Antrean topik default = **3 topik ≥ 18 per seri per channel**. Dunia & Negara diisi ulang (9 ID + 9 EN; 16 kandidat baru diskor). Belanda tertinggi turun ke cadangan; video percobaan pertama Selayang Bumi = Korea "fan death", Passport Doodle = bunker Swiss (menunggu pilihan pemilik). |
| 2026-11-08 | Mesin build: caption pindah ke y 1280 (sebelumnya 1090 menabrak isi adegan); semua adegan pustaka dibatasi ≤ y 1265. Berlaku untuk semua channel; video lama perlu build ulang. |
| 2026-11-08 | Pustaka bersama `tools/hf/srckit.py` untuk adegan unik; judul globe diberi halo (tema gelap); `cek_sumber` 5xx = sementara; target naskah ≤ 78 dtk perkiraan agar video ≤ 90 dtk (Reels FB). Backlog: varian kedua untuk tipe `doc` dan `outro` (cek variasi memperingatkan layout sama antar-episode). |
| 2026-11-09 | **Upload YouTube lewat API** (`tools/upload_yt.py`, uv): OAuth client Desktop baru di project lama pemilik `quiet-canto-498415-g6` (YouTube Data API v3 sudah aktif; API key lama hanya baca), app "Turis Apes Uploader" In production dengan halaman publik senyuminajastudio.my.id/info. Facebook > 90 dtk tetap via Business Suite | Pemilik: "cek lewat extension kalau ngga ada buat saja", "lanjut" |
| 2026-11-09 | Pemilik setelah menonton 6 video percobaan: (1) topik terasa **random** bagi awam Indonesia → rubrik topik ditambah **H "bekal cerita"** (×2, maks. 29, ambang 23; ID wajib H ≥ 2), pintu masuk dari penonton di 0–3 dtk + kalimat bekal; berlaku semua channel (EN lebih longgar). Topik 001–006 dibiarkan; kriteria diuji di putaran topik berikutnya. (2) TTS: intonasi kaku di beberapa bagian → **semua render final ditahan** sampai uji perbaikan TTS (konteks antar-adegan, stability/style, eleven_v3). |
| 2026-11-09 | Turis Apes (review 001 Finlandia v2): sasaran lelucon **kebiasaan & kondisi sehari-hari di Indonesia**, blak-blakan (Om Apes = wakil yang mengalami); tetap tanpa SARA/kelompok/politik. |
| 2026-11-09 | Turis Apes, review video percobaan 001 Finlandia: lelucon harus ngakak & **boleh agak dark** (nasib Om Apes sendiri), selalu ada setup, **tanpa rumus/hitungan**; semua channel ID menyebut "di Indonesia"/nama daerah, bukan "di sini". |
| 2026-11-09 | CTA bersuara kembali default; uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?"). |
| 2026-11-09 | Riset struktur konten (`reports/Framework struktur konten video pendek.md`) diterapkan atas permintaan pemilik: template **8 beat** (hook → janji → kira → tapi → maka → twist → jawaban → bekal) dengan field `beat` di script.json + cek struktur di `cek_naskah.py` (PERINGATAN); berhenti ≤ 8 dtk setelah jawaban; **uji tanpa CTA bersuara** (ajakan → teks layar + komentar sematan) 6 episode vs 6 lama, dinilai di `/evaluasi`; D dipertajam + uji judul "kita". Tidak memasang tool pihak ketiga (aturan disalin ke skill sendiri). Backlog: Gunning Fog ID (INFO), pemetaan CSV retensi ke beat. |
| 2026-11-09 | Identitas seri dipertegas (pemilik "poin 1 dan 2"): **outro khas per seri** (11 bentuk: passport, rulebook, trail, verdict, checklist, scan, shelf, pages, calendar, casefile, timeline) — backlog "varian kedua outro" selesai; `variasi.py` kini membedakan outro per bentuk. **Aksen pembeda Tubuh & Sains**: MF coral-merah, KK oranye darurat, TT ungu. Video 001–006 ikut berganti outro saat render ulang (002/005 rulebook, 003/006 trail). Tanda khusus seri di pojok (poin 3) belum. |
| 2026-11-09 | Penanda lokasi Dunia & Negara: tipe adegan baru **`world`** (peta dunia 2D, proyeksi Miller (persegi panjang penuh), SVG → ikut kulit doodle EN) menggantikan globe 3D sebagai default; gaya per seri atlas/dossier/radar; varian per episode: zoom + pin, atau **rute dari Jakarta + jarak** (pintu masuk penonton ID) lalu zoom. Globe 3D tetap tersedia sebagai variasi. Uji di draf 001 (ID, rute) dan 005 (EN, dossier). |
| 2026-11-09 | Uji intonasi TTS A–E (konteks antar-adegan, setelan ekspresif, tanda baca penekanan, eleven_v3) di 001 + 005 → **pemilik memilih A (setelan sekarang)**. Masalah intonasi ditutup; penahanan render final karena TTS dicabut. Opsi `context` tetap di `tts.py` (mati secara bawaan). |
| 2026-11-09 | **6 video percobaan Dunia & Negara (001–006) diarsipkan tanpa diunggah**; pemilik mereset keenam topiknya. Dipindah ke `arsip/2026-11-09-percobaan-dunia-negara/` (di luar `channels/`, penomoran video mulai lagi dari 001); 6 baris bank topik dipindah ke bagian Arsip, antrean dinomori ulang; tanda hook "dipakai" dilepas. Pelajaran produksi tetap di panduan/skill. |
| 2026-11-09 | **Fokus channel Indonesia saja.** Passport Doodle, Secretly Why, Kronika Tales diarsip ke `arsip/2026-11-09-channel-en/` (akun platform tidak dihapus, belum ada unggahan). Kulit visual EN tidak dibuang: kini dipilih **per seri** di channel ID lewat `theme.py` → `"skin"` (`build.py` memisahkan kulit dari bahasa). Sementara: Aturan Teraneh → sketsa doodle, Kalau Kamu Mengalami Ini → Night Scan, Misteri Sejarah → Engraved Storybook; seri lain kulit ID. Seri akan dirombak pemilik. Antrean EN di bank topik jadi "Kandidat eks-antrean EN" (skor ulang untuk ID). `new_video.py --bahasa` default `id`. Pemilik: "saya akan befokus kepada channel indonesia saja jadi kemungkinan style yang ada di channel inggris bisa di masukan semua ke channel indo"; per seri "sementara … nanti akan saya rombak juga serinya"; EN: "Arsipkan". |
| 2026-11-09 | **Rombak pilar Dunia & Negara → Turis Apes** (`@turisapes`): fakta unik/lucu satu kota/daerah/negara + lelucon nyeleneh "kehidupan di Indo" (rasa Zack D. Films), **tanpa seri** (format tunggal `fakta`), tokoh **Om Apes semi-realistis** (SVG `tools/om_apes.py`, barang & baju berganti per episode), latar **foto/video asli berlisensi via API** (Wikimedia/Openverse/Pexels/Pixabay), **tanpa Codex**, suara Putra, **YouTube + Facebook saja**. Selayang Bumi diarsip (`arsip/2026-11-09-selayang-bumi/`); seri CN/AT/TM nonaktif. Rincian `docs/rombak-2026-11.md`. |

## 4. Backlog
- [x] Deep research style bible + hook Dunia & Negara → draf v1 di `style-bible.md`, `series/*.md`, `profile.md`, `hooks.md`
- [ ] Verifikasi manual pemilik: hook nyata + view, tes dengar TTS ID (Gadis/Ardi) & EN, color picker pembanding, safe zone di app, lisensi font Caveat/Space Mono
- [ ] Putuskan warna aksen per channel (oranye DNA vs aksen kontras)
- [ ] Video pertama (dari nol): riset → naskah ID+EN → storyboard → produksi → QA → review → unggah
- [ ] Perbaiki Antarctica di tekstur globe (`projects/test-globe`)
- [ ] Branding Selayang Bumi & Passport Doodle
- [x] Deep research tahap 2 & 3 → style bible, seri, profil, hook, bank topik, tema mesin, 41 trek musik
- [ ] **Isra Mi'raj (5 Jan 2027)**: riset + naskah + reviu ustaz (naskah & visual) selesai ±pertengahan Des 2026
- [ ] Uji kulit baru di ponsel kelas menengah (arsiran Kronika & IM Fell setelah kompresi, banding latar gelap Night Scan)
- [ ] Branding Ngeh Sains, Secretly Why, Lembar Zaman, Kronika Tales (logo/maskot Si Ngeh)
- [x] Pilih suara TTS berbeda per channel (ElevenLabs, 2026-11-07)
- [ ] Gerak "on twos" (stop-motion) untuk Lembar Zaman — belum ada di mesin
- [x] Tambah trek musik bebas lisensi → 23 trek CC0 di `library/music/`, rotasi otomatis per seri
- [ ] Suara final
