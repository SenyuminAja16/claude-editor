# Profil channel — Selayang Bumi (`@selayangbumi`)

Bahasa: **Indonesia** · Pilar: Dunia & Negara · Channel EN saudara (Passport Doodle) diarsip 2026-11-09.
Status: **draf v1 (2026-11-07)** dari `reports/Style bible dan hook Selayang Bumi.md`. [B] bersumber · [U] usulan.

## Identitas
- **Arti nama:** "selayang pandang" dunia, yaitu melihat sekilas keunikan negara lain. [U]
- **Janji channel:** "Tiap hari satu negara, diceritakan lewat tokoh dan dijelaskan 'kok bisa'-nya." [U]
- **Penulisan:** "Selayang Bumi" (dua kata, kapital di awal kata). Handle `@selayangbumi`.

## Penonton
- Usia 16–34 (PP 17/2025 melarang media sosial untuk anak < 16 tahun mulai 28 Mar 2026), mobile. [B]
- **Prioritas platform:** TikTok → YouTube Shorts → FB Reels → IG Reels. [B: data; U: urutan]
  TikTok 180 jt pengguna 18+, app paling banyak dipakai (APJII 2025). YouTube condong ke usia lebih tua.
  Penonton FB lebih tua dan lebih banyak laki-laki, jadi caption FB dibuat sedikit lebih menjelaskan. [B]

## Tone & suara narasi
- Persona **"kakak yang suka jalan-jalan"**: santai tapi rapi. Kata ringan seperti "nggak", "banget", "kok" boleh.
  Pakai "kamu" di narasi, "kalian" di CTA. **Tanpa "lo/gue".** [U]
- Humor understatement. Tidak pernah mengejek negara lain. Perbandingan dengan Indonesia dipakai sebagai bahan
  renungan, bukan "kita kalah jauh" atau "kita paling hebat". [U]
- Topik yang perlu hati-hati: SARA, Malaysia, Israel/Palestina, LGBT, Papua, Aceh. [U]
- **Suara brand: ElevenLabs Pratama** (`q8qwd1jY2jS3AWOBeq25`, `eleven_multilingual_v2`, speed 1.1) — pilihan pemilik 2026-11-07, dipakai otomatis oleh `init_comp.py` dari `channel.json`. Cadangan: Edge id-ID-ArdiNeural.
  Nama asing ditulis fonetis, angka ditulis dalam kata. Ikuti label AI platform bila diminta. [U]
- Tempo: ±110–125 kata untuk 45 dtk. [U]

## Gaya visual channel (kulit "jurnal paspor hangat")
- **Sejak 2026-11-09:** kulit di bawah = kulit default seri. Seri **Aturan Teraneh** memakai kulit **buku sketsa doodle** eks-Passport Doodle (`../style-bible.md` → Keputusan 2026-11-09). Brand (handle, avatar, CTA, suara) tetap satu untuk semua seri.
- Flat vector rapi, outline navy #14213D, kertas krem #F6EFE3 + guilloche, aksen oranye #E4572E + kuning #FFC93C.
- Plus Jakarta Sans 800; caption karaoke putih ber-stroke navy, kata aktif di pill kuning.
- Tokoh: si Pelancong (Humaaans, topi mustard, ransel oranye). Rencana: kulit sawo matang & berpakaian sopan.
- Gerak mulus `back.out`, beat 1,5–2,5 dtk. Bingkai "Kalau di Indonesia…/di sini" sebagai pembeda.
- Build: `tools/build.py id` (kulit default).

## Brand (lapisan di atas master visual)
- **Avatar:** globe teal dalam cincin perangko oranye bergerigi + pesawat kertas kuning (ilustrasi Codex varian A — dipilih pemilik, `brand/final/logo.png`, 2026-11-08). Brand umum, tanpa nama seri. Wordmark Plus Jakarta Sans 800 hanya di banner & sampul.
- **Warna aksen channel:** hangat (usulan: oranye DNA #E4572E). → **Perlu diputuskan**, lihat catatan di bawah. [U]
- **Teks stempel:** "SELAYANG [NEGARA]" (mis. "SELAYANG JEPANG"). [U]
- **Sting:** ≤ 1 dtk, "thunk" stempel + motif khas ID. [U]
- **Nama tampilan, deskripsi & bio tiap platform + pengaturan akun:** `brand/final/about.md` (final 2026-11-08).

## Aturan khusus channel
- Jadwal unggah tidak bersamaan dengan Passport Doodle. Ekspor master bersih per platform. [U]
- Tanpa #fyp / #viral. [U]
- Caption, teks stempel, sting, dan CTA harus berbeda dari Passport Doodle (pelindung dari deteksi duplikat). [B: inferensi kebijakan]

## Catatan terbuka
- Laporan menyebut warna aksen channel = warna tinta stempel. Padahal DNA juga memakai oranye #E4572E untuk stempel.
  Usulan: Selayang Bumi memakai oranye DNA, Passport Doodle memakai aksen kontras. Diputuskan setelah tes visual pilot.

## Riwayat perubahan
- 2026-11-09 — channel EN diarsip; seri Aturan Teraneh pakai kulit buku sketsa doodle (pemilik: "saya akan befokus kepada channel indonesia saja … style yang ada di channel inggris bisa di masukan semua ke channel indo"; per seri "sementara").
- 2026-11-08 — varian A (logo & banner) dipilih pemilik ("oke saya suka opsi A").
- 2026-11-08 — brand v2: ilustrasi Codex, tanpa nama seri (pemilik: "jangan terlalu dikunci … buat secara umum saja").
- 2026-11-08 — avatar, banner, sampul FB & watermark dibuat (`brand/final/`, permintaan pemilik).
- 2026-11-08 — bio dipindah ke `brand/final/about.md` beserta deskripsi & pengaturan 4 platform (permintaan pemilik).
- 2026-11-07 — speed suara 1.05 → 1.1 (≈2.52 kata/dtk termasuk jeda) agar tempo sesuai target; diukur sebelum produksi percobaan.
- 2026-11-07 — suara ElevenLabs dipilih pemilik dari tes 24 suara ("selayang bumi: pratama"); ditulis juga di `channel.json` → `voice`.
- 2026-11-07 — dibuat.
- 2026-11-07 — diisi draf v1 dari deep research.
- 2026-11-07 — tambah "Gaya visual channel" (kulit visual per channel, permintaan pemilik).
