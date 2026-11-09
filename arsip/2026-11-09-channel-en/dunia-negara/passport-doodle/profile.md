# Profil channel — Passport Doodle (`@passportdoodle`)

Bahasa: **Inggris (global)** · Pilar: Dunia & Negara · Channel saudara: Selayang Bumi (berbagi master visual).
Status: **draf v1 (2026-11-07)** dari `reports/Style bible dan hook Selayang Bumi.md`. [B] bersumber · [U] usulan.

## Identitas
- **Arti nama:** paspor yang dicoret-coret doodle. Setiap episode menambah satu stempel. [U]
- **Janji channel:** "Collecting a stamp from every country, with the weird story behind it." [U]
- **Penulisan:** "Passport Doodle" (dua kata). Handle `@passportdoodle`.

## Penonton & KPI
- Penonton global berbahasa Inggris, datang dari feed.
- KPI berurutan: Viewed vs Swiped Away ≥ 70% → kurva retensi datar setelah 3 dtk → rata-rata % ditonton ≥ 70% →
  engaged views & subscriber. Bandingkan dengan median channel sendiri. [B: metrik; U: target]
- Sejak 31 Mar 2025 view Shorts menghitung setiap putar/ulang, jadi nilai video dari engaged views. [B]

## Tone & suara narasi
- **"Curious friend telling a weird fact"**: hangat, sedikit wry, humor kering ala Half as Interesting.
  Tanpa gaya "hype". Aksen General American atau British ringan. [U]
- ~160–170 WPM (±110–135 kata untuk 45 dtk): lebih cepat di hook, melambat saat reveal. Caption burned-in wajib. [B: rentang WPM; U: pilihan]
- **Suara brand: ElevenLabs Drew** (`q0IMILNRPxOgtBTS4taI`, `eleven_multilingual_v2`, speed 1.0) — pilihan pemilik 2026-11-07, dipakai otomatis oleh `init_comp.py` dari `channel.json`. Cadangan: Edge en-US-AndrewNeural. Drew = General American, santai & penasaran (pemilik suka Drew; aksen tidak jadi syarat).

## Gaya visual channel (kulit "buku sketsa traveler")
- Semua bentuk dirender ulang dengan rough.js (3 varian ber-seed, line boil 10 Hz), arsiran tipis pada bidang besar.
- Kertas putih bergaris biru + margin merah; tinta biru #1D3557; stabilo kuning #FFE66D, pink #FF6F91, biru #4D96FF. **Tanpa oranye.**
- Font tangan Kalam 700 untuk judul, label, dan caption; caption 1–3 kata, kata aktif disorot stabilo.
- Kicker = selotip kuning miring, bukan pill.
- Tokoh: "the Passport" (paspor coretan bermata) sebagai maskot; tokoh manusia ikut dirender sketsa.
- Build: `tools/build.py en` (kulit doodle otomatis via `tools/doodle.mjs`).

## Brand (lapisan di atas master visual)
- **Avatar:** maskot "the Passport" (paspor biru bermata, senyum licik, emblem globe) di atas stabilo kuning dalam cincin tinta ganda (ilustrasi Codex varian A — dipilih pemilik, `brand/final/logo.png`, 2026-11-08). Brand umum, tanpa nama seri. Wordmark Kalam 700 hanya di banner & sampul.
- **Warna aksen channel:** kontras dengan Selayang Bumi (usulan: biru tinta paspor). Diputuskan saat pilot. [U]
- **Teks stempel:** "PASSPORT STAMP · [COUNTRY]". [U]
- **Sting:** "thunk" yang sama + motif berbeda dari Selayang Bumi. [U]
- **Nama tampilan, deskripsi & bio tiap platform + pengaturan akun:** `brand/final/about.md` (final 2026-11-08).

## Aturan khusus channel
- Naskah EN ditulis ulang untuk penonton global, bukan terjemahan harfiah. Contoh dan perbandingan boleh berbeda.
- Jadwal unggah tidak bersamaan dengan Selayang Bumi. Tanpa #Shorts. [B: #Shorts tidak perlu]

## Riwayat perubahan
- 2026-11-08 — varian A (logo & banner) dipilih pemilik ("oke saya suka opsi A").
- 2026-11-08 — brand v2: ilustrasi Codex, tanpa nama seri (pemilik: "jangan terlalu dikunci … buat secara umum saja").
- 2026-11-08 — avatar, banner, sampul FB & watermark dibuat (`brand/final/`, permintaan pemilik).
- 2026-11-08 — bio dipindah ke `brand/final/about.md` beserta deskripsi & pengaturan 4 platform (permintaan pemilik).
- 2026-11-07 — suara ElevenLabs dipilih pemilik dari tes 24 suara ("passport doodle: … saya suka drew"); ditulis juga di `channel.json` → `voice`.
- 2026-11-07 — dibuat.
- 2026-11-07 — diisi draf v1 dari deep research.
- 2026-11-07 — tambah "Gaya visual channel" (kulit visual per channel, permintaan pemilik).
