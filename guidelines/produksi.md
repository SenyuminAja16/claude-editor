# Alur produksi satu video

Satu video = satu topik untuk **satu channel** (default; topik ID dan EN berbeda) atau, bila topiknya kuat di dua pasar,
untuk **kedua channel** (dua narasi, dua hasil final). Folder: `channels/<pilar>/videos/<NNN-slug>/` (nomor folder unik per
pilar; nomor episode per channel di `meta.json`/`script.json` `"nomor"`). Buat dengan:

```bash
python3 tools/new_video.py <pilar> <seri> <slug> --bahasa id|en|id,en   # contoh: dunia-negara aturan-teraneh longyearbyen --bahasa id
```

## Isi folder video
| Path | Isi | Dibuat pada tahap |
|---|---|---|
| `meta.json` | id, seri, judul ID/EN, status, tanggal, URL unggahan per platform | awal |
| `research.md` | fakta + sumber, fakta yang dibuang beserta alasannya | riset |
| `script.id.md`, `script.en.md` | naskah final per bahasa (hook, beat, CTA) | naskah |
| `storyboard.md` | adegan, durasi, visual, teks layar, SFX; dipakai bersama oleh kedua bahasa | storyboard |
| `composition/` | proyek HyperFrames (index.html, compositions/, assets/) | produksi |
| `audio/id/`, `audio/en/` | narasi, timing kata (dari TTS), mix | produksi |
| `renders/` | draft dan hasil QA (`*.qa.png`) | qa |
| `final/<channel>/` | `video.mp4`, `thumbnail.png`, `captions.srt`, `upload.md` | siap-upload |
| `feedback.md` | permintaan revisi, temuan, dan ke lapisan mana aturan itu dinaikkan | kapan saja |

## Status (`meta.json` → `status`)
`riset` → `naskah` → `storyboard` → `produksi` → `qa` → `review` (pemilik menonton) → `siap-upload` → `tayang`.
Jangan melompati `review`: pemilik harus menyetujui sebelum video diunggah.

## Langkah
0. **Pilih topik** (`pemilihan-topik.md`): skor ≥ 18 di `bank-topik.md` pilar.
1. **Riset** (`riset-fakta.md`; jalankan skill `/riset-topik <pilar> <kode>`). Setiap klaim punya sumber. Fakta yang meragukan dibuang.
2. **Naskah** (`naskah-dan-hook.md` + `hooks.md` channel; skill `/naskah`). Tulis ID dan EN terpisah, bukan terjemahan kata per kata.
   Tiap adegan merujuk nomor klaim (`"klaim": [n]`), `"hook_bank"` menunjuk baris bank hook.
3. **Storyboard.** Satu storyboard untuk kedua bahasa. Durasi adegan mengikuti narasi yang lebih panjang.
4. **Produksi.** Muat `/hyperframes`. Isi `composition/script.json` (**satu-satunya sumber naskah**; `script.<lang>.md`
   dibuat otomatis). Pakai pustaka adegan (`tools/hf/scenes.py`) untuk bagian yang berulang; tulis `src/<id>.html`
   hanya untuk 3–5 adegan unik episode (wajib, anti-template). Aset diambil dari `library/` dulu.
5. **QA + render.** `tools/produce.sh <folder-video>` menjalankan semuanya (lihat "Mesin produksi" di bawah).
6. **Review pemilik.** Beri pemilik draf MP4 untuk ditonton di ponsel: `cd composition && npx hyperframes render -q draft -o ../renders/<ep>-<lang>-preview-draft.mp4` (±3 menit untuk 90 dtk), plus `script.<lang>.md`.
    Catat semua permintaan di `feedback.md` (skill `/feedback`). Kisah Islami: `/reviu-ustaz` wajib disetujui.
7. **Final & upload** (`upload.md`). Unggah native per platform, tanpa watermark platform lain.
8. **Belajar.** Naikkan temuan ke lapisan panduan yang tepat. Metrik 48 jam & 7 hari: skill `/evaluasi` (`tools/catat_metrik.py`).

## Mesin produksi (`tools/produce.sh`, `tools/hf/`)
| Perintah | Hasil |
|---|---|
| `python3 tools/new_video.py <pilar> <seri> <slug>` | folder video + `composition/` siap (aset dasar, `script.json` kerangka) |
| `tools/produce.sh --animatic <folder>` | tanpa TTS: build + check + lembar kontak `renders/<ep>-<lang>.sheet.jpg` (durasi dari `"dur"`) |
| `tools/produce.sh --preview <folder>` | + TTS (cache per adegan) + `script.<lang>.md`. Untuk review naskah & visual |
| (bahasa) | `produce.sh` membuat bahasa di `meta.json` `"bahasa"`; `--langs` untuk memaksa |
| `tools/produce.sh <folder> [<folder> ...]` | + render, loudnorm −14 LUFS, QA, paket `final/<channel>/` (video ≤ 12 Mbps, SRT, thumbnail, `upload.md`) |

- **Tipe adegan siap pakai** (`"type"` di `script.json`, parameter di `"p"`): `title`, `compare`, `counter`,
  `timeline`, `list`, `map` (peta negara Natural Earth + pin), `world` (peta dunia 2D → zoom ke negara; gaya per seri), `doc` (kartu pasal + lencana seri), `outro` (bentuk per seri, lihat bawah), `globe`.
  Contoh parameter: docstring `tools/hf/scenes.py` dan `tools/hf/build.py`.
- **Tema seri** di `channels/<pilar>/assets/<seri>/theme.py` (pilar Sains & Sejarah: DNA kulit di `assets/_kulit.py`): palet, lencana,
  kertas, caption, kicker, kulit per bahasa. Adegan memakai warna tema, jadi satu adegan otomatis cocok di semua seri & bahasa.
  Kunci kulit (`skins.id|en`): `font`, `fonts` (font OFL tambahan), `svg_font`, `mono`, `cap_font`, `icon_set`, `pal` (peta warna
  ID→bahasa ini), `ease` (`bouncy`/`precise`/`calm`/peta), `stamp` (jenis lencana per bahasa), `doodle`, `paper_svg`, `cap_*`, `chrome_css`.
  Kunci tema: `stamp` = `ring|rect|oval` (stempel, khusus Dunia & Negara) atau lencana `lens|tab|verdict|calendar|ticket|cartouche`;
  `world` = peta dunia **persegi panjang penuh** (proyeksi Miller, bukan lonjong — pemilik 2026-11-09), kotak 960 px mengikuti bentuk peta, **kontras tinggi** (daratan terang + garis batas gelap di atas laut gelap, atau sebaliknya; ubah gelap/terang lewat opacity agar kulit EN tetap memetakan warna); gaya per seri (`theme.py` → `"world"`): `atlas` (CN) · `dossier` (AT) · `radar` (TM). Varian per episode
  (`"p": {"v": 0|1}` atau otomatis): 0 = zoom ke negara + pin; 1 = **rute dari Jakarta + jarak** (ID) lalu zoom (EN tanpa titik asal kecuali
  `"p": {"from": {"lat", "lon", "label"}}`). Teks: `text.<lang>` judul, `src_<lang>`, `stamp_<lang>` (sama dengan globe). Peta 2D ikut kulit EN
  (doodle), lebih ringan dari globe 3D; `globe` tetap ada sebagai variasi (mis. Tempat Misterius sesekali).
  `outro` = bentuk penutup **per seri** (`tools/hf/scenes.py` → `OUTRO_KINDS`): Dunia & Negara `passport` (CN) · `rulebook` (AT) · `trail` (TM);
  Tubuh & Sains `verdict` (MF) · `checklist` (KK) · `scan` (TT); Kisah & Sejarah `shelf` (AM) · `pages` (KI) · `calendar` (KN) · `casefile` (MS) · `timeline` (SJ).
  Bentuk baru: fungsi `_o_<nama>(c)` + daftar `OUTRO_ART`. Tubuh & Sains: aksen pembeda per seri lewat `accent`/`accent_en`/`tape` di `theme(...)` (`_kulit.py`); `music_pool` (kosong `[]` = tanpa musik, mis. Kisah Islami).
- **Adegan unik (`src/`):** cek variasi mewajibkan ≥ 3 adegan unik dan ≤ 60% durasi dari pustaka. Cara cepat: satu skrip
  `composition/src_gen.py` per video yang memakai pustaka bersama **`tools/hf/srckit.py`** (`Kit`: kerangka adegan judul+sumber, hook frame 0,
  pop/slam/slide/shake, stempel persegi/oval, chip, ✓/✗). Contoh: `videos/002-lisensi-ikan-buntal` (tema terang), `videos/003-pulau-ular-brasil` (tema gelap).
  Ikon: `python3 tools/hf/icons.py cari <satu kata>` (set `fluent` = berwarna); jangan ulang ikon episode sebelumnya.
  Jangan animasikan x/y/rotation pada `<g>` yang punya atribut `transform` (005: sekop terlempar) — bungkus: grup luar transform, grup dalam id animasi.
  Zoom/pan bertahap (≥ 2 tween scale+x/y pada satu `<g>` SVG): GSAP `svgOrigin` meleset saat di-seek → tween objek biasa
  `{k,x,y}` dengan `fromTo` + `immediateRender: false` dan `onUpdate` yang menulis atribut `transform` (contoh `t_world` di `tools/hf/scenes.py`).
  Kulit EN memetakan warna seri otomatis (`theme.py` → `skins.en.pal`): tulis src_gen dengan hex seri, bukan hex Passport Doodle. Contoh EN: 004–006.
- **Varian & ikon:** tipe `title` (3 varian), `compare`, `counter`, `list`, `timeline` (2 varian) + 4 gaya masuk dipilih
  otomatis per episode; parameter `"icon"` (atau `{{ICON "set:nama", x, y, ukuran}}` di `src/`). Cek: `python3 tools/hf/variasi.py <folder>`; duplikat topik/narasi/visual vs semua episode lama: `python3 tools/cek_duplikat.py <folder>`.
- **Gerbang otomatis** (laporan di `renders/`): sebelum TTS `cek_naskah.py` (rujukan klaim, durasi format seri, kalimat > 15 kata,
  pembuka terlarang, pola hook ID ≠ EN & tidak sama dengan episode sebelumnya) + `cek_kepatuhan.py` (regex di
  `guidelines/kepatuhan-cek.json`, sumber resmi seri keselamatan, Kisah Islami tanpa musik + reviu ustaz terkunci md5 naskah);
  sebelum render penuh `cek_sumber.py` (tautan hidup, tanggal akses, klaim inti ≥ 2 sumber). GAGAL memblokir; `--force` untuk darurat.
- Dasbor: `python3 tools/status.py [pilar] [--md]`. Permintaan topik: `python3 tools/cek_topik.py --batch kandidat.txt` (cache 14 hari).
- Teks per bahasa: `{"id": "...", "en": "..."}` di mana pun. Adegan khusus satu bahasa: `"lang": "id"`.
- Aset dasar (font, GSAP lokal, SFX, musik, data peta) di `library/hf-base/assets/`;
  `tools/hf/init_comp.py <comp> ... --refresh-assets` menyalin ulang setelah library diperbarui.

## Produksi per batch (ritme 1 video/hari)
- Satu batch = 3 video per channel, satu per seri dalam urutan rotasi (CN → AT → TM); antrean per channel di `bank-topik.md`. Riset ketiganya sekaligus, lalu naskah,
  lalu `tools/produce.sh --preview` ketiganya untuk review pemilik, lalu `tools/produce.sh v1 v2 v3` (render semalam).
- Jaga **stok 6–9 video siap-upload** sebelum jadwal harian berjalan; stok < 3 = prioritaskan produksi di atas riset topik baru.
- Status di `meta.json` tetap per video; antrean di `channels/<pilar>/bank-topik.md`.

## Riwayat perubahan
- 2026-11-09 — peta `world` dibuat lebih kontras (pemilik: "lebih di kontraskan lagi petanya").
- 2026-11-09 — peta `world` wajib persegi penuh, bukan lonjong (pemilik: "harusnya peta yang benar benar kotak").
- 2026-11-09 — tipe adegan `world` (peta dunia 2D persegi (Miller), 3 gaya per seri, rute Jakarta + jarak) (pemilik: "divariasikan lagi bagian globenya… peta 2 dimensi" → "gass").
- 2026-11-09 — outro per seri (11 bentuk) + aksen pembeda seri Tubuh & Sains (pemilik: "poin 1 dan 2 dulu" setelah cek tema visual per seri).
- 2026-11-09 — aturan transform SVG vs GSAP, palet seri dipetakan kulit EN (temuan agen 004–006).
- 2026-11-08 — pustaka `tools/hf/srckit.py` untuk adegan unik (temuan agen di 002–003 Dunia & Negara).
- 2026-11-08 — draf MP4 untuk review pemilik; adegan unik lewat `src_gen.py` (temuan agen di 001 kipas angin Korea).
- 2026-11-07 — video satu channel (`--bahasa`), nomor episode per channel, antrean per channel (pemilik: topik ID ≠ EN).
- 2026-11-07 — gerbang cek naskah/kepatuhan/sumber di produce.sh, status.py, catat_metrik.py, reviu_ustaz.py, skill /naskah /feedback /cari-topik /evaluasi /reviu-ustaz /batch (permintaan pemilik: optimasi skill "gaas semuanya").
- 2026-11-07 — langkah Riset memakai skill `/riset-topik` (permintaan pemilik).
- 2026-11-07 — kunci kulit baru (font, gerak, lencana non-stempel, outro rak, tanpa musik) (permintaan pemilik: terapkan ke pilar lain; deep research `reports/Style bible pilar Sains dan Sejarah.md`).
- 2026-11-07 — varian adegan, ikon, dan cek variasi di mesin produksi (permintaan pemilik).
- 2026-11-07 — mesin produksi bersama (`tools/produce.sh`, `tools/hf/`), tipe adegan, tema seri, produksi per batch (permintaan pemilik).
- 2026-11-07 — langkah 0 "Pilih topik" (permintaan pemilik).
- 2026-11-07 — dibuat (struktur proyek awal).
- 2026-11-07 — cek duplikat (`tools/cek_duplikat.py`) di produce.sh (permintaan pemilik).
