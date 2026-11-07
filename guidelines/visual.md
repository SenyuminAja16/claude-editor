# Visual (umum)

Lapisan visual: umum (file ini) → DNA pilar (`channels/<pilar>/style-bible.md`) → **gaya per seri**
(`channels/<pilar>/series/<seri>.md`) → brand channel (`profile.md`). Setiap seri wajib punya gaya visual berbeda
yang tetap memakai DNA pilar (font, caption, logo, perangkat pengenal) supaya channel tetap dikenali.

- **Format:** 1080×1920, 9:16, 30 fps.
- **Gaya dasar:** 2D flat sebagai gaya utama. Momen 3D (Three.js) hanya bila membantu cerita
  (globe, planet, organ sederhana). Tokoh tetap 2D. **Tidak memakai AI video generator.**
- **Safe zone:** semua teks & wajah tokoh harus berada di dalam safe zone keempat platform.
  Cek dengan `library/vendor/safezone.js` (`?safezones`) dan lembar QA `*.qa.png`.
- **Caption:** lebar maks. 770 px (x 150–920) agar tidak masuk zona tombol kanan. Karaoke dengan highlight kata. Gaya warna per channel. Maksimal 2 baris, ≤ 6 kata per baris.
- **Aset:** cari di `library/` dulu (bendera, Humaaans, Open Peeps, Kenney). Semua aset baru wajib berlisensi
  komersial dan dicatat di `CREDITS.md` video.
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

## Riwayat perubahan
- 2026-11-07 — 16 font OFL baru + aturan enam kulit (permintaan pemilik: terapkan ke pilar lain; deep research `reports/Style bible pilar Sains dan Sejarah.md`).
- 2026-11-07 — aturan variasi antar-episode + pustaka ikon + cek otomatis (permintaan pemilik: episode jangan terlalu sama, ikon bervariasi).
- 2026-11-07 — font Mono (Space Mono) kini tersedia via @font-face; adegan memakai warna tema (mesin produksi bersama).
- 2026-11-07 — dibuat dari keputusan gaya visual 2026-11-06.
- 2026-11-07 — tambah catatan teknis GSAP/SVG dari produksi video 001.
- 2026-11-07 — batas lebar caption 770 px (QA safe-zone video 001).
