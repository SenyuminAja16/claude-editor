# Audio (umum)

- **Narasi sementara:** Edge TTS (`id-ID-ArdiNeural` untuk ID; suara EN ditetapkan di profil channel).
  **Versi final:** suara sendiri atau kloning suara sendiri, bukan TTS generik.
- **Timing kata:** faster-whisper (`~/.local/bin/whisper`, GPU).
- **Musik & SFX:** orisinal atau berlisensi komersial (Openverse CC0, Kenney). Catat di `CREDITS.md`.
  Musik dimainkan di bawah narasi, jangan sampai menutupi suara.
- **Loudness:** -14 LUFS, true peak -1 dBTP (diperiksa oleh `tools/qa_render.py`).
- Jangan memakai lagu trending berhak cipta di file master. Kalau ingin memakai sound trending,
  tambahkan langsung di aplikasi platform (khusus TikTok/IG), bukan di render.

## Normalisasi setelah render
Setelah render HyperFrames, normalkan ke −14 LUFS: `ffmpeg -i in.mp4 -c:v copy -af loudnorm=I=-14:TP=-2.5:LRA=11 -ar 48000 -c:a aac -b:a 192k -movflags +faststart out.mp4`, lalu jalankan `tools/qa_render.py`.

## Musik latar (pustaka bersama)
- Sumber: `library/music/` — 23 trek **CC0 1.0** dari Freesound (dicari lewat Openverse), daftar lengkap + tautan di `library/music/README.md` dan `tracks.json`.
  Semua sudah dinormalkan ke −12 LUFS (diputar volume 0.16 di bawah narasi) dan hening di awal dipotong.
- Tiap seri punya `music_pool` di `theme.py` (CN ceria-akustik, AT jenaka/stealth, TM misteri/ambient).
  Build memilih otomatis: trek ke-`(nomor episode // 3) % jumlah trek` → seri yang sama tidak mengulang trek sampai seluruh pool terpakai.
  Paksa trek tertentu dengan `"music": "<file>.mp3"` di `script.json`.
- Kredit musik ditambahkan otomatis ke `CREDITS.md` video oleh `tools/hf/script_md.py` (CC0 tidak wajib atribusi, tapi tetap dicatat).
- Menambah trek: hanya CC0 (atau lisensi komersial yang jelas), cek halaman aslinya, normalkan ke −12 LUFS, tambahkan ke `tracks.json` + `music_pool`.
  Hindari trek ber-vokal dan trek yang terdaftar di Content ID. Ditolak: FreePD (tutup), CC-BY-NC, "royalty free" tanpa lisensi tertulis.
- Bila kena klaim Content ID atas trek CC0: ajukan sengketa dengan tautan halaman Freesound + lisensi CC0.

## Riwayat perubahan
- 2026-11-07 — dibuat.
- 2026-11-07 — langkah normalisasi loudness setelah render (QA video 001).
- 2026-11-07 — pustaka musik CC0 + rotasi per seri (permintaan pemilik "musik didapat darimana" → "gasss").
