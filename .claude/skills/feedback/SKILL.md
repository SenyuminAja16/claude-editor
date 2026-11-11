---
name: feedback
description: Catat permintaan revisi / temuan pemilik ke videos/<id>/feedback.md lalu naikkan ke lapisan panduan yang tepat (umum → pilar → seri → channel) dengan baris "Riwayat perubahan", dan keputusan besar ke docs/PRD.md. Pakai setiap kali pemilik memberi koreksi, preferensi, atau revisi ("ganti…", "jangan…", "kurang…", "lebih…"), atau /feedback.
---

# Feedback → panduan

> **Fokus channel ID (2026-11-09):** channel EN diarsip (`arsip/2026-11-09-channel-en/`). Semua video `--bahasa id`; abaikan langkah/aturan EN di bawah kecuali channel EN dihidupkan lagi.

Wajib menurut `CLAUDE.md` → "Wajib memperbarui panduan". Pesan ke pemilik dalam Bahasa Indonesia.

## 1. Catat dulu (selalu)
`channels/<pilar>/videos/<id>/feedback.md` (video yang sedang dikerjakan; kalau tidak terkait video, video terakhir pilar itu):
satu baris di tabel yang sudah ada: `| YYYY-MM-DD | pemilik | <permintaan, kutip singkat> | <tindakan> | <file tujuan> / hanya video ini (alasan) |`.

## 2. Tentukan lapisan (pilih yang paling sempit yang masih benar)
| Berlaku untuk | File |
|---|---|
| semua channel | `guidelines/<topik>.md` (visual, audio, naskah-dan-hook, produksi, upload, riset-fakta, pemilihan-topik) |
| aturan kepatuhan | `guidelines/kepatuhan.md` (+ regex di `guidelines/kepatuhan-cek.json` bila bisa dicek otomatis) |
| satu pilar (semua seri; dulu pasangan ID+EN) | `channels/<pilar>/pilar.md` / `style-bible.md` |
| satu seri | `channels/<pilar>/series/<seri>.md` |
| satu channel (kulit, brand, hook, nada) | `channels/<pilar>/<channel>/profile.md` / `hooks.md` |
| mesin/tema | `tools/…`, `channels/<pilar>/assets/<seri>/theme.py` + dokumentasi di `guidelines/produksi.md` |
| **cara kerja agen** (langkah, urutan, cek, format laporan, kiat teknis) | **skill terkait** di `.claude/skills/<skill>/SKILL.md`: cari-topik, riset-topik, naskah, reviu-ustaz, evaluasi, batch, feedback |
Ragu antara dua lapisan → tanyakan ke pemilik dengan satu pertanyaan, atau pilih yang lebih sempit dan sebutkan.
Konflik dengan lapisan lain → sesuaikan juga file yang bertentangan (jangan biarkan dua aturan bertabrakan).

## 3. Tulis
- Ubah aturannya di tempat yang relevan (bukan ditumpuk di bawah), singkat, dengan alasan bila tidak jelas.
- Tambah satu baris di "Riwayat perubahan" file itu: `- YYYY-MM-DD — <apa> (<asal: permintaan pemilik "…", video NNN>)`.
- Keputusan besar (arah channel, gaya, ritme, aturan baru yang mengubah produksi) → baris di log keputusan `docs/PRD.md`.
- Kalau aturannya bisa dicek mesin, usulkan/terapkan cek di `cek_naskah.py`, `cek_kepatuhan.py`, atau `variasi.py`.

## 3b. Perbarui skill (wajib bila menyentuh cara kerja)
Permintaan pemilik 2026-11-07: setiap masukan & evaluasi selama produksi membuat skill terkait makin baik.
- Petakan masukan ke skill tahapnya (topik → `/cari-topik`, sumber/fakta → `/riset-topik`, hook/nada/durasi → `/naskah`,
  angka/pola menang → `/evaluasi`, reviu → `/reviu-ustaz`, ritme batch → `/batch`, upload/jadwal/platform → `/upload`). Satu masukan bisa menyentuh panduan **dan** skill.
- Ubah langkahnya di tempat (bukan menumpuk catatan di bawah), jaga SKILL.md tetap ringkas; hapus langkah yang terbukti tak berguna.
- Pelajaran yang ditemukan agen sendiri (kesalahan, langkah terlewat, kerja manual berulang) juga masuk, walau pemilik tidak memintanya.
- Bila aturan bisa dicek mesin → tambahkan ke `cek_naskah.py` / `cek_kepatuhan.py` (+ `kepatuhan-cek.json`) / `cek_sumber.py`.
- Baris "Riwayat perubahan" di SKILL.md: tanggal + asal (kutip masukan pemilik / video NNN).

## 4. Lapor
Satu-dua kalimat: dicatat di mana, dinaikkan ke mana (panduan **dan** skill), dan apa yang berubah untuk video berikutnya.

## Riwayat perubahan
- 2026-11-09 — peta skill ditambah `/upload` (pemilik: "feedbacknya juga sudah diterapkan ke skill yang bersangkutan?").
- 2026-11-09 — fokus channel ID, EN diarsip (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-07 — langkah 3b "Perbarui skill" + lapisan cara kerja agen (pemilik: skill terkait terus di-update dari masukan/evaluasi).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
