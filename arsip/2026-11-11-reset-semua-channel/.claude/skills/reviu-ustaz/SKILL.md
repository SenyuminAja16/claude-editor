---
name: reviu-ustaz
description: Siapkan paket reviu ustaz (PDF naskah + dalil + lembar kontak visual) untuk episode Kisah Islami dan catat hasilnya (disetujui/revisi/ditolak) yang dikunci ke versi naskah. Pakai untuk seri kisah-islami sebelum siap-upload, saat pemilik minta "reviu ustaz", "kirim ke ustaz", menyampaikan hasil reviu, atau /reviu-ustaz.
---

# Reviu ustaz (Kisah Islami)

Aturan: `guidelines/kepatuhan.md` → Kisah Islami; `channels/kisah-sejarah/series/kisah-islami.md` (jadwal, risiko, alur reviu).
Pesan ke pemilik dalam Bahasa Indonesia. Agen **tidak** menghubungi ustaz; pemilik yang mengirim paket.

## 1. Sebelum paket
- `research.md` memuat rujukan lengkap: QS [surah]: [ayat] (teks Arab bertasykil dari sumber resmi, mis. Qur'an Kemenag),
  hadis = kitab + nomor + derajat. Kisah dari sirah: sebut kitab sirah + halaman/bab bila ada. Riwayat yang diperselisihkan ditandai.
- Naskah lolos `python3 tools/cek_naskah.py <video> --strict` dan `cek_kepatuhan.py` (kecuali baris reviu ustaz).
- Visual: `tools/produce.sh --animatic <video>` → lembar kontak. Pastikan tidak ada figur Nabi ﷺ/sahabat/malaikat dalam bentuk apa pun.

## 2. Paket
```bash
python3 tools/reviu_ustaz.py <video>     # → renders/reviu-ustaz.pdf (+ .html)
```
Serahkan path PDF ke pemilik. Status meta tetap; catat di feedback.md "paket reviu dikirim <tanggal>" bila pemilik mengonfirmasi.

## 3. Hasil
```bash
python3 tools/reviu_ustaz.py <video> --hasil disetujui|revisi|ditolak --peninjau "<sebutan yang diberikan pemilik>" --catatan "…"
```
- `revisi` → terapkan perubahan (naskah/visual), catat lewat `/feedback`, buat paket baru, ulangi.
- Persetujuan terkunci ke md5 `script.json`; perubahan naskah sekecil apa pun setelah disetujui → wajib kirim ulang
  (`cek_kepatuhan.py --final` dan render penuh `produce.sh` akan GAGAL).
- Temuan ustaz yang berlaku umum → naikkan ke `series/kisah-islami.md` / `kepatuhan.md` (+ Riwayat).

## Riwayat perubahan
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill; tenggat Isra Mi'raj 5 Jan 2027).
