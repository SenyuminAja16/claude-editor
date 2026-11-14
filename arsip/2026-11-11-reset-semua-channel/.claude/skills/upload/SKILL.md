---
name: upload
description: Unggah & jadwalkan satu video siap-upload ke YouTube dan Facebook lewat API (tools/upload_yt.py, tools/upload_fb.py) — dry-run, jadwal dari pemilik, upload, cek status, catat di meta.json, sisa langkah manual pemilik. Pakai saat pemilik minta "upload", "jadwalkan", "tayangkan", atau /upload <video> [jadwal].
---

# Upload & jadwal

Pesan ke pemilik dalam Bahasa Indonesia. Aturan & batas API: `guidelines/upload.md` → "Upload otomatis & jadwal".
Platform per channel: `channel.json` → `platforms` (Turis Apes: YouTube + Facebook saja).

## Gerbang (wajib)
- Video berstatus `siap-upload` (pemilik sudah menyetujui render final).
- **Upload = publikasi** → hanya atas perintah pemilik per video. Jadwal (tanggal & jam WIB) disebut/disetujui pemilik; usulan default
  boleh diajukan, tapi tunggu "ya" sebelum mengirim.
- `meta.json` → `channels.<slug>.uploads.<platform>.id` kosong (skrip menolak upload ganda; jangan diakali).

## Langkah
0. Urutan (riset monetisasi #14): **Facebook bersamaan atau lebih dulu** dari YouTube (jadwal FB ≤ jadwal YT); caption FB tanpa link, ≤ 5 tagar (`upload_fb.py` memangkas otomatis). Video panjang: pastikan `final/<channel>/thumbnail-1280.jpg` ada (`tools/hf/thumb.py`, 2–3 varian dipilih pemilik).
1. Dry-run kedua platform, tunjukkan ringkasnya (judul, durasi, jalur FB, caption awal):
   ```bash
   uv run tools/upload_yt.py upload <folder-video> --dry-run
   uv run tools/upload_fb.py upload <folder-video> --dry-run
   ```
2. Setelah pemilik setuju jadwal:
   ```bash
   uv run tools/upload_yt.py upload <folder-video> --jadwal "YYYY-MM-DD HH:MM"
   uv run tools/upload_fb.py upload <folder-video> --jadwal "YYYY-MM-DD HH:MM"
   ```
   **"Langsung posting"**: FB tanpa `--jadwal` = langsung tayang; YouTube tanpa `--jadwal` = private → pakai jadwal sedekat mungkin (skrip menolak < 30 menit; mis. sekarang + 35 menit).
   FB > 90 dtk otomatis jalur video Page dan tetap jadi Reel (terbukti 001 Finlandia, permalink `/reel/…`).
3. Cek: YouTube Studio status "Scheduled" (bukan terkunci private); `uv run tools/upload_fb.py cek <folder-video>` →
   `scheduled_publish_time` benar, `permalink_url` berisi `/reel/`. Pemrosesan FB bisa beberapa menit (`processing` → `ready`).
4. Catat ringkas di `videos/<id>/feedback.md` (id, jadwal, temuan) — meta.json sudah diisi skrip.
5. Sampaikan ke pemilik sisa langkah manual:
   - **Komentar sematan** YouTube (API tidak bisa menyematkan) — teks dari `final/<channel>/upload.md`, setelah tayang.
   - **Thumbnail custom** YouTube bila 403 (nomor HP channel belum diverifikasi).
   - **Related Video** (API tidak bisa): Short yang setopik dengan video panjang → Studio → Shorts → Related video = video panjangnya (Short 002 → P1).
   - **Video panjang:** layar akhir 20 dtk ke video berikutnya (Studio → End screen), "Bukan untuk anak" (sudah di API), tanpa bab manual (v1); mid-roll ±3:00/6:00/9:00 baru setelah YPP.
   - Facebook: isi formulir minat **Content Monetization** sekali (undangan), pantau Support home di Professional Dashboard.
   - Pratinjau FB/Business Suite tampak buram = rendisi kecil; file asli 1080×1920, cek setelah tayang.
   - `/evaluasi` ±48 jam dan 7 hari setelah tayang; video panjang juga **28 hari** (Keputusan B).

## Kalau gagal
- Token hilang/dicabut → pemilik jalankan `! uv run tools/upload_<yt|fb>.py login <channel>` (FB: dialog "Lanjutkan" cukup).
- FB "Page tidak ada di daftar izin" → `page_id` di channel.json adalah ID profil Page; skrip mencocokkan lewat username
  dan mencatat `graph_page_id`. Kalau tetap gagal, login ulang dan centang Page-nya.
- YouTube terkunci private (project API belum diaudit) → lihat `guidelines/upload.md` → Batas yang diketahui.
- Cadangan FB: jadwalkan manual di Meta Business Suite (agen isi via Chrome, pemilik klik Jadwalkan).
- Setiap temuan baru → `guidelines/upload.md` + skill ini (Riwayat perubahan).

## Riwayat perubahan
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — disesuaikan dengan riset monetisasi/video panjang/topik (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi"): urutan FB dulu/bersamaan, caption FB, thumbnail 1280, Related Video, layar akhir, formulir minat FB, 28 hari.
- 2026-11-11 — cara "langsung posting": FB langsung, YouTube jadwal ≥ 30 menit (upload 002 Zimbabwe; pemilik: "coba langsung posting ke kedua sosmed").
- 2026-11-09 — dibuat dari upload pertama Turis Apes 001 (YouTube + Facebook via API; pemilik: "apakah anda bisa otomatis upload dan penjadwalan", "maksudnya feedbacknya juga sudah diterapkan ke skill yang bersangkutan?").
