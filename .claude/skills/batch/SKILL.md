---
name: batch
description: Jalankan satu batch produksi 3 episode berurutan rotasi seri (riset → naskah → preview) untuk satu pilar, dengan riset paralel. Pakai saat pemilik minta "batch", "kerjakan 3 episode berikutnya", "isi stok", atau /batch <pilar> [n].
---

# Batch 3 episode

Ritme: `guidelines/produksi.md` → "Produksi per batch". Pesan ke pemilik dalam Bahasa Indonesia.

1. `python3 tools/status.py <pilar>` → ambil `n` (default 3) episode berikutnya **per channel** dari antrean (baris tanpa `✓`);
   satu batch pilar = 3 video ID + 3 video EN (topik berbeda), kecuali topik bertanda dua channel.
   Antrean berisi 3 topik per seri per channel: **pemilik memilih 1 per seri** untuk putaran ini (usulkan skor tertinggi per seri bila
   belum memilih); urutkan ulang antrean di `bank-topik.md` agar pilihan itu jadi 3 baris teratas. Yang tidak dipilih tetap antre.
   Cek tenggat (Isra Mi'raj dll.) — episode bertenggat didahulukan.
2. **Riset**: jalankan `/riset-topik <pilar> <kode>` untuk ketiganya. Boleh paralel dengan subagen hanya bila pemilik memintanya
   atau mengizinkan; tiap subagen menerima instruksi lengkap skill riset-topik + kode topik + nomor episode yang sudah dipesan
   (buat folder video **berurutan** sendiri dulu dengan `tools/new_video.py` agar nomor tidak bentrok).
   Periksa sendiri hasil tiap riset (klaim inti ≥ 2 sumber, Dibuang, Sensitivitas) sebelum lanjut.
3. **Naskah**: `/naskah` per episode, berurutan (gilir pola hook bergantung episode sebelumnya).
4. **Preview**: `tools/produce.sh --preview v1 v2 v3` (TTS + build + lembar kontak). Gerbang naskah/kepatuhan berjalan otomatis.
   Perbaiki semua error `hyperframes check` & GAGAL variasi, lihat lembar kontak + frame 0, lalu render draf MP4 per video
   (`npx hyperframes render -q draft -o ../renders/<ep>-<lang>-preview-draft.mp4`) untuk ditonton pemilik.
5. Laporan satu tabel ke pemilik: episode, hook ID/EN, durasi, sisa PERINGATAN, path `script.*.md` & lembar kontak.
   Render penuh (`tools/produce.sh v1 v2 v3`) hanya setelah pemilik menyetujui preview.

## Riwayat perubahan
- 2026-11-08 — draf MP4 untuk review pemilik (temuan agen di 001 kipas Korea).
- 2026-11-08 — pemilik memilih 1 topik per seri tiap putaran; sisa tetap di antrean (pemilik: "yang dipilih 1 saja tiap series").
- 2026-11-07 — batch per channel (pemilik: topik ID ≠ EN).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
