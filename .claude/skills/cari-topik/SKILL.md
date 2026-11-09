---
name: cari-topik
description: Isi dan rawat bank topik satu pilar — cari kandidat baru, cek duplikat, cek permintaan YouTube sekaligus (cek_topik --batch), skor rubrik 29 poin (termasuk H bekal cerita), susun antrean rotasi seri. Pakai saat pemilik minta "cari topik", "tambah kandidat", "antrean tipis", "/cari-topik <pilar> [seri] [jumlah]", atau status.py menunjukkan antrean < 6.
---

# Cari topik → bank-topik.md

> **Fokus channel ID (2026-11-09):** channel EN diarsip (`arsip/2026-11-09-channel-en/`). Semua video `--bahasa id`; abaikan langkah/aturan EN di bawah kecuali channel EN dihidupkan lagi.

Argumen: `<pilar> [kode-seri] [jumlah, default 8]`. Satu antrean ID per pilar (EN diarsip 2026-11-09; topik eks-EN = bagian "Kandidat eks-antrean EN", skor ulang untuk ID sebelum masuk antrean); isi dulu slot "kandidat baru". Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca
`guidelines/pemilihan-topik.md` ("Kenapa saya harus tahu ini?", rubrik A–H, gerbang, topik ulang) → `guidelines/kepatuhan.md` → `channels/<pilar>/pilar.md`
→ `series/*.md` → `channels/<pilar>/bank-topik.md` (antrean, skor lengkap, "Ditahan", "Jenuh", catatan celah).
`python3 tools/status.py <pilar>` untuk melihat stok & antrean.

## 1. Kandidat
- **Bentuk antrean default: 3 topik ≥ 23 per seri per channel** (pemilik 2026-11-08; Dunia & Negara = 9 + 9). Fokus seri yang stoknya
  paling tipis (catatan "Celah"). Kandidat dengan skor lebih tinggi boleh menggeser topik lama ke baris "Cadangan" di bawah antrean (jangan dihapus).
- Brainstorm ±2× jumlah yang dibutuhkan, lalu saring dengan data: dari 37 kandidat (2026-11-08) hanya ±15 yang ≥ 18 (rubrik lama, tanpa H).
- Sumber ide: **pertanyaan penonton di komentar** (setelah tayang; kumpulkan di bank-topik, seperti database pertanyaan Kok Bisa?),
  pertanyaan nyata (YouTube/Google "kenapa…", "apa jadinya kalau…"), kalender (peringatan, musim), berita
  ilmiah/sejarah terbaru yang sudah mapan, topik yang ditanyakan di komentar (kalau ada data), sudut baru dari topik jenuh.
- **Mulai dari penonton, bukan dari keanehan** (pemilik 2026-11-09: topik percobaan "terlalu random" bagi awam Indonesia).
  Untuk channel ID, brainstorm dari pola "Pola topik yang lolos untuk awam" (`pemilihan-topik.md`): benda/kebiasaan sehari-hari,
  Indonesia di mata dunia, mitos yang dipercaya di sini, taruhan yang bisa menimpa penonton. Topik asing hanya bila ada pintu masuk dari hidup penonton.
- Tulis tiap kandidat sebagai **satu kalimat janji** + **satu kalimat bekal** ("besok penonton cerita: …") + kode baru (lanjutkan nomor seri, mis. MF12), plus momen
  "oh, ternyata" bila ada. Topik populer boleh, asal sudutnya lebih dalam dari video teratas ("Isi harus menarik", `pemilihan-topik.md`).
- Buang di awal: yang masuk "Ditahan", sejarah sensitif/politik aktif (`kepatuhan.md`), tragedi baru, tanpa taruhan.

## 2. Cek
```bash
python3 tools/cek_duplikat.py --topik "<kalimat janji>" [--negara iso2]   # per kandidat
python3 tools/cek_topik.py --batch <scratchpad>/kandidat.txt --json <scratchpad>/hasil.json --judul 3
#   kandidat.txt: KODE | kueri EN | kueri ID
```
Cek juga **bank-topik pilar lain** (`grep -i "<kata kunci>" channels/*/bank-topik.md`): cek_duplikat hanya melihat video yang sudah dibuat
(contoh: Flight 19 ↔ Segitiga Bermuda di Dunia & Negara). Skor C diambil dari hasil batch **setelah dikoreksi**: baca judul teratas (`--judul 3`) dan hitung hanya video yang relevan —
kueri ID untuk topik luar negeri sering memunculkan video acak (2026-11-08: "Everest wajib bawa pulang kotoran" → kartun anak 26 jt;
"izin menonton TV Inggris" → Raditya Dika). Judul teratas juga bisa jadi bukti untuk topik lain di bank (kueri Svalbard memunculkan
video "dilarang mati" 16,6 jt → C Longyearbyen naik) → skor ulang baris itu. Judul teratas juga dipakai untuk menilai G.
Topik dengan C tinggi tapi sudut sudah dipakai video raksasa (mis. Pulau Ular di EN) → arahkan ke channel lain yang belum jenuh.
Gerbang fakta: cari cepat 2 sumber kredibel untuk inti cerita (cukup tautan kandidat; riset penuh nanti di `/riset-topik`).

## 3. Skor & tulis
- Isi tabel "Skor lengkap" di `bank-topik.md` dengan format baris yang sudah ada: kalimat janji, data permintaan, sumber kandidat,
  A B C D E F G H, **total**, catatan risiko. Skor dari data, bukan selera; jelaskan angka yang dipertanyakan.
- ≥ 23 → kandidat antrean · 19–22 → perkuat sudut (B/G/H) atau jadikan kompilasi · < 19 → buang (catat alasannya singkat).
  Gerbang uji teman awam: ID butuh H ≥ 2, EN H ≥ 1. Uji judul "kita" ≤ 8 kata (`pemilihan-topik.md`); D = 2 hanya bila ada anggapan penonton yang bisa dibantah. Nilai H dengan membayangkan penonton awam, bukan diri sendiri.
- Skor lama (A–G, maks. 23) di bank: tambahkan H saat bank itu disentuh lagi; total lama + 2×H.
- Tentukan channel sasaran (ID / EN / keduanya bila D = E = 2) dari **daya tarik objek** bagi penonton channel itu:
  familiar, atau memikat dengan sendirinya walau asing (visual, taruhan, absurd, rekor) — `pemilihan-topik.md` → "Topik per channel"; kueri cek_topik dalam bahasa sasaran.
  Topik pemenang dari channel lain (`docs/evaluasi-<pilar>.md`) = kandidat prioritas dengan sudut baru.
- Susun ulang antrean **channel itu** mengikuti rotasi seri **channel itu** (`channel.json` → `active_series`; seri bisa beda per channel, mis. Kronika Tales KN → MS → SJ); aturan jarak (negara/tema sama ≥ 3 episode; topik ulang ≥ 30).
- **Turis Apes (dunia-negara) tanpa seri** sejak 2026-11-09: `active_series` = `["fakta"]`, antrean tidak dirotasi per seri; yang digilir jenis fakta (aturan / tempat / kebiasaan-benda / makanan / alam), benua, dan pola hook. Kandidat wajib punya **bahan lelucon** (apa yang dialami Om Apes + satu sambungan "kehidupan di Indo" yang aman, `channels/dunia-negara/turis-apes/profile.md`); topik tragedi berkorban jiwa ✗humor.
- Baris Riwayat di bank-topik.md.

## 4. Lapor
Tabel ringkas kandidat baru (kode, janji, skor, alasan), perubahan antrean, dan stok per seri setelahnya.
Susun antrean supaya **No 001–003 tiap channel = rekomendasi putaran berikutnya** (skor tertinggi per seri; seri: yang lolos gerbang kepatuhan tanpa catatan, lalu negara berbeda dari channel saudara). Kalau pemilik bilang "pilihkan", langsung pakai 001–003, catat sebagai putaran di bank-topik, lalu tawarkan `/riset-topik` atau `/batch`.

## Riwayat perubahan
- 2026-11-09 — Turis Apes tanpa seri (rombak pemilik: "tidak perlu seri pokoknya fakta saja").
- 2026-11-09 — fokus channel ID, EN diarsip (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — antrean 001–003 = rekomendasi putaran; "pilihkan" → langsung pakai (pemilik menyerahkan pilihan: "pilihkan 1 topik … sesuai rekomendasi anda").
- 2026-11-09 — pertanyaan komentar sebagai sumber, uji judul "kita", D dipertajam (riset struktur konten).
- 2026-11-09 — kriteria H "bekal cerita" + gerbang uji teman awam, brainstorm mulai dari penonton (pemilik: topik terlalu random bagi awam Indonesia, harus bikin orang ingin menceritakannya).
- 2026-11-08 — antrean default 3 topik per seri per channel + baris Cadangan (pemilik: "masing-masing berikan 3 topik dari setiap series"); koreksi skor C dengan `--judul` (temuan agen: kueri ID memunculkan video tak relevan).
- 2026-11-07 — cek tumpang-tindih dengan bank-topik pilar lain (temuan agen saat mengisi Misteri Sejarah).
- 2026-11-07 — rotasi dibaca per channel dari `active_series` (Kronika Tales: Misteri Sejarah menggantikan Asal-Usul Merek; pemilik "gass b").
- 2026-11-07 — channel sasaran dipilih dari daya tarik objek (familiar atau memikat) (pemilik).
- 2026-11-07 — antrean per channel, topik ID ≠ EN, bawa pemenang menyeberang (pemilik).
- 2026-11-07 — momen "oh, ternyata" sebagai panduan, bukan gerbang (permintaan pemilik).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
