---
name: cari-topik
description: Isi dan rawat bank topik satu pilar — cari kandidat baru, cek duplikat, cek permintaan YouTube sekaligus (cek_topik --batch), skor rubrik 23 poin, susun antrean rotasi seri. Pakai saat pemilik minta "cari topik", "tambah kandidat", "antrean tipis", "/cari-topik <pilar> [seri] [jumlah]", atau status.py menunjukkan antrean < 6.
---

# Cari topik → bank-topik.md

Argumen: `<pilar> [channel id|en] [kode-seri] [jumlah, default 8]`. Antrean per channel; isi dulu slot "kandidat baru". Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca
`guidelines/pemilihan-topik.md` (rubrik A–G, gerbang, topik ulang) → `guidelines/kepatuhan.md` → `channels/<pilar>/pilar.md`
→ `series/*.md` → `channels/<pilar>/bank-topik.md` (antrean, skor lengkap, "Ditahan", "Jenuh", catatan celah).
`python3 tools/status.py <pilar>` untuk melihat stok & antrean.

## 1. Kandidat
- Fokus seri yang stoknya paling tipis (catatan "Celah" di bank-topik). Target per putaran: `jumlah` kandidat lolos skor ≥ 18.
- Sumber ide: pertanyaan nyata (YouTube/Google "kenapa…", "apa jadinya kalau…"), kalender (peringatan, musim), berita
  ilmiah/sejarah terbaru yang sudah mapan, topik yang ditanyakan di komentar (kalau ada data), sudut baru dari topik jenuh.
- Tulis tiap kandidat sebagai **satu kalimat janji** + kode baru (lanjutkan nomor seri, mis. MF12), plus momen
  "oh, ternyata" bila ada. Topik populer boleh, asal sudutnya lebih dalam dari video teratas ("Isi harus menarik", `pemilihan-topik.md`).
- Buang di awal: yang masuk "Ditahan", sejarah sensitif/politik aktif (`kepatuhan.md`), tragedi baru, tanpa taruhan.

## 2. Cek
```bash
python3 tools/cek_duplikat.py --topik "<kalimat janji>" [--negara iso2]   # per kandidat
python3 tools/cek_topik.py --batch <scratchpad>/kandidat.txt --json <scratchpad>/hasil.json
#   kandidat.txt: KODE | kueri EN | kueri ID
```
Cek juga **bank-topik pilar lain** (`grep -i "<kata kunci>" channels/*/bank-topik.md`): cek_duplikat hanya melihat video yang sudah dibuat
(contoh: Flight 19 ↔ Segitiga Bermuda di Dunia & Negara). Skor C diambil dari hasil batch. Lihat judul teratas untuk menilai G (sudut sudah dipakai?).
Gerbang fakta: cari cepat 2 sumber kredibel untuk inti cerita (cukup tautan kandidat; riset penuh nanti di `/riset-topik`).

## 3. Skor & tulis
- Isi tabel "Skor lengkap" di `bank-topik.md` dengan format baris yang sudah ada: kalimat janji, data permintaan, sumber kandidat,
  A B C D E F G, **total**, catatan risiko. Skor dari data, bukan selera; jelaskan angka yang dipertanyakan.
- ≥ 18 → kandidat antrean · 15–17 → perkuat sudut (B/G) atau jadikan kompilasi · < 15 → buang (catat alasannya singkat).
- Tentukan channel sasaran (ID / EN / keduanya bila D = E = 2) dari **daya tarik objek** bagi penonton channel itu:
  familiar, atau memikat dengan sendirinya walau asing (visual, taruhan, absurd, rekor) — `pemilihan-topik.md` → "Topik per channel"; kueri cek_topik dalam bahasa sasaran.
  Topik pemenang dari channel lain (`docs/evaluasi-<pilar>.md`) = kandidat prioritas dengan sudut baru.
- Susun ulang antrean **channel itu** mengikuti rotasi seri **channel itu** (`channel.json` → `active_series`; seri bisa beda per channel, mis. Kronika Tales KN → MS → SJ); aturan jarak (negara/tema sama ≥ 3 episode; topik ulang ≥ 30).
- Baris Riwayat di bank-topik.md.

## 4. Lapor
Tabel ringkas kandidat baru (kode, janji, skor, alasan), perubahan antrean, dan stok per seri setelahnya.

## Riwayat perubahan
- 2026-11-07 — cek tumpang-tindih dengan bank-topik pilar lain (temuan agen saat mengisi Misteri Sejarah).
- 2026-11-07 — rotasi dibaca per channel dari `active_series` (Kronika Tales: Misteri Sejarah menggantikan Asal-Usul Merek; pemilik "gass b").
- 2026-11-07 — channel sasaran dipilih dari daya tarik objek (familiar atau memikat) (pemilik).
- 2026-11-07 — antrean per channel, topik ID ≠ EN, bawa pemenang menyeberang (pemilik).
- 2026-11-07 — momen "oh, ternyata" sebagai panduan, bukan gerbang (permintaan pemilik).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
