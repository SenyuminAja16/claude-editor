---
name: feedback
description: Catat permintaan revisi / temuan pemilik ke videos/<id>/feedback.md lalu naikkan ke lapisan panduan yang tepat (umum → pilar → seri → channel) dengan baris "Riwayat perubahan", dan keputusan besar ke docs/PRD.md. Pakai setiap kali pemilik memberi koreksi, preferensi, atau revisi ("ganti…", "jangan…", "kurang…", "lebih…"), atau /feedback.
---

# Feedback → panduan

Wajib menurut `CLAUDE.md` → "Wajib memperbarui panduan". Pesan ke pemilik dalam Bahasa Indonesia.

## 1. Catat dulu (selalu)
`channels/<pilar>/videos/<id>/feedback.md` (video yang sedang dikerjakan; kalau tidak terkait video, video terakhir pilar itu):
satu baris di tabel yang sudah ada: `| YYYY-MM-DD | pemilik | <permintaan, kutip singkat> | <tindakan> | <file tujuan> / hanya video ini (alasan) |`.

## 2. Tentukan lapisan (pilih yang paling sempit yang masih benar)
| Berlaku untuk | File |
|---|---|
| semua channel | `guidelines/<topik>.md` (visual, audio, naskah-dan-hook, produksi, upload, riset-fakta, pemilihan-topik) |
| aturan kepatuhan | `guidelines/kepatuhan.md` (+ regex di `guidelines/kepatuhan-cek.json` bila bisa dicek otomatis) |
| pasangan ID+EN satu pilar (semua seri) | `channels/<pilar>/pilar.md` / `style-bible.md` |
| satu seri | `channels/<pilar>/series/<seri>.md` |
| satu channel (kulit, brand, hook, nada) | `channels/<pilar>/<channel>/profile.md` / `hooks.md` |
| mesin/tema | `tools/…`, `channels/<pilar>/assets/<seri>/theme.py` + dokumentasi di `guidelines/produksi.md` |
Ragu antara dua lapisan → tanyakan ke pemilik dengan satu pertanyaan, atau pilih yang lebih sempit dan sebutkan.
Konflik dengan lapisan lain → sesuaikan juga file yang bertentangan (jangan biarkan dua aturan bertabrakan).

## 3. Tulis
- Ubah aturannya di tempat yang relevan (bukan ditumpuk di bawah), singkat, dengan alasan bila tidak jelas.
- Tambah satu baris di "Riwayat perubahan" file itu: `- YYYY-MM-DD — <apa> (<asal: permintaan pemilik "…", video NNN>)`.
- Keputusan besar (arah channel, gaya, ritme, aturan baru yang mengubah produksi) → baris di log keputusan `docs/PRD.md`.
- Kalau aturannya bisa dicek mesin, usulkan/terapkan cek di `cek_naskah.py`, `cek_kepatuhan.py`, atau `variasi.py`.

## 4. Lapor
Satu-dua kalimat: dicatat di mana, dinaikkan ke mana, dan apa yang berubah untuk video berikutnya.

## Riwayat perubahan
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
