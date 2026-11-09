# Visual (umum)

Lapisan visual: umum (file ini) → DNA pilar (`channels/<pilar>/style-bible.md`) → **gaya per seri**
(`channels/<pilar>/series/<seri>.md`) → brand channel (`profile.md`).
**Kulit render dipilih per seri** (2026-11-09): `assets/<seri>/theme.py` → `"skin": "id"|"en"`, bisa ditimpa per video lewat
`script.json` `"skin"`. "Kulit EN" = kulit eks-channel Inggris (diarsip) yang kini dipakai seri ID; teks & suara tetap Bahasa Indonesia. Setiap seri wajib punya gaya visual berbeda
yang tetap memakai DNA pilar (font, caption, logo, perangkat pengenal) supaya channel tetap dikenali.

- **Format:** 1080×1920, 9:16, 30 fps.
- **Gaya dasar:** 2D flat sebagai gaya utama. Momen 3D (Three.js) hanya bila membantu cerita
  (globe, planet, organ sederhana). Tokoh tetap 2D. **Tidak memakai AI video generator.**
- **Safe zone:** semua teks & wajah tokoh harus berada di dalam safe zone keempat platform.
  Cek dengan `library/vendor/safezone.js` (`?safezones`) dan lembar QA `*.qa.png`.
- **Stabilo caption (kata aktif):** kotak sorot menutup **seluruh tinggi huruf** dan sedikit melebar ke samping (kulit doodle EN: `.cw b { inset: 0 -10px 0 }`). Kata aktif berwarna gelap; bagian yang tak tertutup menyatu dengan latar gelap (pemilik 2026-11-09).
- **Zona vertikal (1080×1920):** isi adegan y 520–1265 · **caption y 1280–1440** (mesin, sejak 2026-11-08) · di bawah 1440 = tombol platform. Adegan buatan sendiri tidak boleh menaruh teks di bawah y 1265.
- **Judul + sumber** di adegan `src/` ditumpuk dalam satu blok (judul bisa 2 baris); teks terkecil 28 px (batas baca ponsel).
- **Adegan hook (frame 0):** judul & kata kunci sudah tampil di t = 0 — animasi hanya "punch" skala, jangan fade-in dari nol.
- **Teks di dalam gambar** (unggahan di ponsel, catatan list): ukur panjangnya — butir list ≤ 18 karakter, teks di bingkai ponsel ≤ lebar bingkai − 40 px; cek lembar kontak.
- **Tema gelap:** teks terang di atas peta/globe diberi halo warna kertas (mesin sudah untuk judul globe).
- **Caption:** lebar maks. 770 px (x 150–920) agar tidak masuk zona tombol kanan. Karaoke dengan highlight kata. Gaya warna per channel. Maksimal 2 baris, ≤ 6 kata per baris.
- **Aset:** cari di `library/` dulu (bendera, Humaaans, Open Peeps, Kenney). Semua aset baru wajib berlisensi
  komersial dan dicatat di `CREDITS.md` video.
- **Foto/video asli** (latar Turis Apes, bukti di semua channel): hanya lewat `tools/foto_lisensi.py` (API Wikimedia Commons, Openverse,
  Pexels, Pixabay). Lisensi otomatis disaring (CC0/PD/CC BY/CC BY-SA/Pexels/Pixabay; NC, ND, GFDL-saja ditolak) dan dicatat di
  `composition/assets/foto/foto.json`; kredit masuk deskripsi lewat `upload_pack.py`, dan untuk CC BY/BY-SA juga kecil di layar.
  Pilih CC0/PD/BY/Pexels/Pixabay sebelum BY-SA. Hindari orang yang bisa dikenali dan merek mencolok (peringatan "personality/trademark").
  Tidak dari Google Images, Pinterest, IG, TikTok, atau video orang lain. Tidak memakai gambar AI untuk tempat nyata.
- **Transisi:** halus dan konsisten. Jangan memakai lebih dari 2 jenis transisi dalam satu video.

## Variasi antar-episode (anti-template)
Penonton harus merasa tiap episode baru, bukan template yang diganti teksnya. Dicek otomatis oleh
`tools/hf/variasi.py` (dijalankan `tools/produce.sh`; **GAGAL** menghentikan render kecuali `--force`).

| Aturan | Batas |
|---|---|
| Adegan unik (`src/<id>.html`, digambar khusus episode) | **min. 3** per episode [GAGAL] |
| Durasi adegan dari pustaka (`"type"`) | target ≤ 50%, **maks. 60%** [GAGAL] |
| Tipe adegan yang sama dalam satu episode | maks. 2×, tidak berurutan |
| Ikon | **tidak memakai ikon yang sama dengan 5 episode terakhir** (kecuali ikon brand); min. 4 ikon berbeda per episode |
| Tata letak (tipe + varian) | jangan sama dengan episode sebelumnya; varian dipilih otomatis per episode, paksa dengan `"v"` |
| Pembuka (adegan pertama) | tipe/varian & 3 kata pertama hook beda dari episode sebelumnya |
| Musik | jangan trek yang sama 3 episode berturut-turut (`"music"` di script.json) |

- **Ikon:** ±12.500 ikon MIT di `library/icons` (Fluent Emoji berwarna untuk ID, Tabler garis untuk EN, Phosphor).
  Cari dengan `python3 tools/hf/icons.py cari <kata> --html /tmp/ikon.html`. Pakai ikon yang **spesifik** ke cerita
  (beruang kutub, peti, pesawat), bukan ikon umum (centang, bintang) yang cocok di semua episode.
  ID dan EN boleh beda ikon: `{"id": "fluent:...", "en": "tabler:..."}`.
- Setiap episode punya minimal satu **momen visual khas** yang hanya cocok untuk topik itu (mis. tong sampah yang memudar untuk topik tempat sampah Jepang).

## Catatan teknis HyperFrames/GSAP
- Jangan animasikan `x`/`y` langsung pada `<g transform="translate(...)">`: GSAP menimpa posisinya. Bungkus dengan
  `<g transform>` luar dan animasikan `<g id>` di dalamnya. `svgOrigin` memakai koordinat SVG global; untuk
  putar/skala di tempat pakai `transformOrigin: "50% 50%"`.
- Teks di dalam SVG hanya pakai font yang di-`@font-face`. Selalu ada: `Jakarta` (Plus Jakarta Sans), `Hand` (Kalam),
  `Caveat`, `Mono` (Space Mono 700). Font kulit lain dimuat lewat `"fonts"` di tema (mis. `["Lilita", "lilita-one", 400, [400, 700, 800]]`)
  dari `library/hf-base/assets/fonts` (semua OFL, lisensi di `library/licenses/`): Lilita One, Fredoka, Baloo 2, Bricolage Grotesque,
  Space Grotesk, Lexend, Alfa Slab One, Staatliches, Archivo, IM Fell English, Courier Prime, Libre Baskerville, Fraunces,
  Amiri, Scheherazade New, Reem Kufi. Special Elite, Roboto Slab, Permanent Marker = Apache → **tidak** dipakai.
- **Enam kulit tidak boleh saling menabrak** (tabel di `reports/Style bible pilar Sains dan Sejarah.md`): sebelum mengunci kulit/seri baru,
  cek luminans latar, font, warna tanda tangan, tokoh, dan gerak terhadap kelima kulit lain. Stempel = milik Dunia & Negara.
- Warna di adegan baru: pakai warna tema seri (`theme.py` → `colors`), bukan hex bebas, agar kulit EN bisa memetakan palet.

## Brand channel (avatar, banner, sampul, watermark)
- **Umum, tidak dikunci ke seri.** Avatar, banner, dan sampul tidak menulis nama seri (seri bisa berganti). Isinya cukup: nama channel, slogan umum, dan ilustrasi tema pilar. Seri diperkenalkan lewat playlist dan video, bukan banner.
- **Ilustrasi boleh dibuat Codex (image generation)**, tanpa teks di gambar. Nama channel & slogan ditumpuk sendiri dengan font channel, supaya ejaannya pasti benar. Gaya & palet mengikuti `profile.md` channel.
- Alur: tulis `brand/artifacts/codex/prompt.md` (gaya & palet channel, "no text", pita tengah kosong) → `tools/codex_images.sh <dir>` (2 varian avatar + 2 banner) → `brand/artifacts/brand.html` + `tools/brand_compose.js` → `python3 tools/render_brand.py <channel-dir>`. Hasil di `brand/final/`.

## Riwayat perubahan
- 2026-11-09 — aturan foto/video asli berlisensi via `tools/foto_lisensi.py` (rombak Turis Apes; pemilik: gambar "scraping" tapi "jangan bergantung ke codex").
- 2026-11-09 — kulit render per seri, kulit EN dipakai seri ID (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — stabilo caption menutup seluruh huruf (pemilik: "stabilo… kurang lebar atau agak terlalu ke bawah").
- 2026-11-08 — batas teks dalam gambar, halo tema gelap (temuan agen di 003 Pulau Ular).
- 2026-11-08 — zona vertikal (caption y 1280), judul+sumber bertumpuk, hook tampil di frame 0 (temuan agen di 001 kipas angin Korea).
- 2026-11-08 — bagian "Brand channel": umum tanpa nama seri, ilustrasi boleh dari Codex (pemilik: "jangan terlalu dikunci … buat secara umum saja … codex anda bisa menyuruhnya membuatkan yang lebih bagus").
- 2026-11-07 — 16 font OFL baru + aturan enam kulit (permintaan pemilik: terapkan ke pilar lain; deep research `reports/Style bible pilar Sains dan Sejarah.md`).
- 2026-11-07 — aturan variasi antar-episode + pustaka ikon + cek otomatis (permintaan pemilik: episode jangan terlalu sama, ikon bervariasi).
- 2026-11-07 — font Mono (Space Mono) kini tersedia via @font-face; adegan memakai warna tema (mesin produksi bersama).
- 2026-11-07 — dibuat dari keputusan gaya visual 2026-11-06.
- 2026-11-07 — tambah catatan teknis GSAP/SVG dari produksi video 001.
- 2026-11-07 — batas lebar caption 770 px (QA safe-zone video 001).
