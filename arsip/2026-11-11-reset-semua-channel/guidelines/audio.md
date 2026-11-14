# Audio (umum)

- **Narasi:** suara brand **ElevenLabs per channel** di `channels/<pilar>/<channel>/channel.json` → `voice` (dipilih pemilik 2026-11-07 dari tes 24 suara,
  `projects/tes-suara-elevenlabs/`). `init_comp.py` memasukkannya otomatis ke `script.json` video baru. Edge TTS tetap cadangan (`fallback_edge`).
  **Versi final:** suara sendiri atau kloning suara sendiri, bukan TTS generik.
- **ElevenLabs (opsional, per set suara):** di `script.json` → `voices`, isi
  `{"engine": "elevenlabs", "voice_id": "…", "model": "eleven_multilingual_v2", "speed": 1.1, "stability": 0.5, "similarity": 0.75, "style": 0}`.
  `tools/hf/tts.py` memanggil endpoint `with-timestamps` → mp3 + `words.json` (waktu per kata dari waktu per huruf), ber-cache per adegan
  (adegan yang tidak berubah tidak memakai kredit). Key **tidak** di repo: env `ELEVENLABS_API_KEY` atau `~/.config/elevenlabs/env`.
  - Model yang mendukung Bahasa Indonesia: `eleven_multilingual_v2` (default), `eleven_v3`/`eleven_v4` (1 kredit/karakter), `eleven_flash_v2_5`/`eleven_v4_turbo` (0,5).
  - **Paket free:** 10.000 karakter/bulan, **tidak boleh komersial** (wajib atribusi), dan **suara Library (termasuk suara Indonesia) tidak bisa dipakai lewat API**,
    hanya suara bawaan (premade). Video yang tayang di channel ber-monetisasi wajib memakai paket berbayar.
- **Level & tempo narasi:** `tts.py` menyamakan setiap klip ke **−17 LUFS** (acuan musik 0.16) karena kerasnya suara ElevenLabs berbeda jauh
  (Pratama mentah −31 LUFS). Tempo diatur lewat `speed` di `channel.json` dan diukur ulang (`voice.wps`, kata/dtk termasuk jeda) untuk perkiraan
  durasi di `cek_naskah.py`. Ganti suara/speed → ukur ulang wps (contoh: `projects/tes-suara-elevenlabs/`).
- **Selesai — intonasi (pemilik 2026-11-09, video 001–006):** tempo sudah pas, tapi beberapa bagian kaku/penekanan kurang.
  Dugaan utama: `tts.py` membuat tiap adegan terpisah tanpa konteks, jadi intonasi tiap klip "mulai dari nol".
  Rencana uji (sebelum render final apa pun): `previous_text`/`next_text` dari adegan tetangga di permintaan ElevenLabs; turunkan `stability`
  (±0,35–0,45) + `style` ±0,2; tanda baca/penekanan di `say` (koma, "…", huruf kapital kata kunci); bandingkan `eleven_v3`. Uji A/B di satu video ID + satu EN.
  **Uji A–E (2026-11-09, 001 ID + 005 EN, salinan scratch):** A sekarang · B + konteks (`"context": true` di set suara, `tts.py` kirim
  `previous_text`/`next_text`) · C = B + `stability` 0,4 + `style` 0,2 · D = C + tanda baca di `say` (koma, "…", KAPITAL kata kunci; jumlah kata
  harus sama dengan `vo` agar caption tetap pas) · E = `eleven_v3` + tanda baca (v3 tidak mendukung konteks). Kata kapital tidak dieja per huruf,
  hanya dipanjangkan. Durasi naik: 001 86→91/93/101/109 dtk, 005 66→68/66/74/75 dtk — "…" menambah jeda, v3 tanpa `speed` lebih lambat.
  **Hasil: pemilik memilih A (setelan sekarang).** Masalah intonasi ditutup. Standar tetap: `eleven_multilingual_v2`, setelan bawaan
  (stability 0,5, style 0), tanpa konteks, tanpa tanda baca/kapital penekanan di `say`. Opsi `"context"` tetap ada di `tts.py` bila kelak perlu.
- **Timing kata:** langsung dari mesin TTS (ElevenLabs `with-timestamps` / Edge WordBoundary) → `words.json`. Whisper **tidak dipakai** di produksi;
  baru perlu bila narasi direkam sendiri (pakai `large-v3-turbo`, sudah ada di laptop).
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
- 2026-11-11 — nama tokoh/istilah yang terbaca bahasa lain: coba model 2.5 (turbo/flash) atau v3 dengan `language_code` sebelum mengakali ejaan — ejaan (Apěs, Apəs, Appes…) gagal semua, Turbo 2.5 + id benar; `init_comp.py` kini menyalin `stability`/`language_code`/`context`/`ucapan` dari channel.json (uji suara Turis Apes).
- 2026-11-11 — contoh suara untuk dipilih pemilik **wajib disamakan volumenya** (loudnorm −17 LUFS) sebelum didengar: Pratama mentah −32 LUFS vs Putra −16 → dinilai "pelan sekali" padahal di produksi dinormalkan (temuan saat uji suara Turis Apes).
- 2026-11-11 — kamus pengucapan TTS (`voice.ucapan` di channel.json / script.json, caption tetap teks asli) + suara boleh beda per format (Turis Apes: Shorts Putra, panjang Pratama) (pemilik: "Om Apes" kadang terbaca Inggris).
- 2026-11-11 — suara Turis Apes diganti Putra → Pratama setelah uji 8 suara di naskah 002 (pemilik: "cba pakai pratama").
- 2026-11-09 — hasil uji A–E: setelan TTS sekarang (A) yang dipakai (pemilik: "sudah bagus yang awal ternyata").
- 2026-11-09 — uji intonasi A–E dijalankan; opsi `context` di `tts.py` (pemilik: "oke langsung uji coba ini").
- 2026-11-09 — masalah terbuka intonasi TTS + rencana uji (pemilik: "beberapa bagian agak kaku… intonasinya kurang pas atau kurang penekanan").
- 2026-11-08 — timing kata dari TTS, Whisper tidak dipakai (pertanyaan pemilik "untuk model whisper jadinya pakai apa").
- 2026-11-08 — normalisasi narasi −17 LUFS + tempo per channel (uji pipeline sebelum produksi percobaan).
- 2026-11-07 — dibuat.
- 2026-11-07 — langkah normalisasi loudness setelah render (QA video 001).
- 2026-11-07 — pustaka musik CC0 + rotasi per seri (permintaan pemilik "musik didapat darimana" → "gasss").
- 2026-11-07 — mesin TTS ElevenLabs di `tts.py` + batasan paket free (permintaan pemilik "coba ElevenLabs API").
- 2026-11-07 — suara brand ElevenLabs per channel di `channel.json` (pemilik memilih Pratama/Bian/Putra/Drew/Max/Ian).
- 2026-11-11 — Turis Apes: narator Brian (ElevenLabs premade `nPczCjzI2devNBz1zQrb`, eleven_multilingual_v2, speed 1.05), menggantikan Pratama mulai 003 (pemilik).
