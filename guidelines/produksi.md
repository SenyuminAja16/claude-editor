# Alur produksi satu video

Satu video = satu topik untuk **channel Indonesia** pilar itu (sejak 2026-11-09 channel EN diarsip di `arsip/2026-11-09-channel-en/`;
mode dua bahasa di alat tetap ada bila EN dihidupkan lagi). Folder: `channels/<pilar>/videos/<NNN-slug>/` (nomor folder unik per
pilar; nomor episode per channel di `meta.json`/`script.json` `"nomor"`). Buat dengan:

```bash
python3 tools/new_video.py <pilar> <seri> <slug> --bahasa id|en|id,en   # contoh: dunia-negara fakta longyearbyen --bahasa id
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
**Istilah "kulit EN" (2026-11-09):** = kulit `"en"` di `assets/<seri>/theme.py` (doodle, Night Scan, Engraved). Kulit ini kini dipakai seri ID
lewat `THEME["skin"]` / `script.json` `"skin"`; semua temuan teknis "kulit EN" di bawah tetap berlaku untuk seri itu.

0. **Pilih topik** (`pemilihan-topik.md`): skor ≥ 18 di `bank-topik.md` pilar.
1. **Riset** (`riset-fakta.md`; jalankan skill `/riset-topik <pilar> <kode>`). Setiap klaim punya sumber. Fakta yang meragukan dibuang.
2. **Naskah** (`naskah-dan-hook.md` + `hooks.md` channel; skill `/naskah`). Naskah Bahasa Indonesia saja.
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
- **Turis Apes (`tools/hf/turis.py`, 2026-11-09):** `Turis(comp_dir, look=kostum)` di atas `Kit`: `om()` Om Apes beranimasi (keadaan ekspresi per detik,
  kedip, napas, lompat saat ganti), `foto()` polaroid foto berlisensi (`tools/foto_lisensi.py`) + label + kredit otomatis dari `assets/foto/foto.json`, `kb()` Ken Burns,
  `ticket()`, `circle()`/`arrow()` + `draw()`, `note()` (Kalam putih ber-stroke navy), judul gaya channel. Contoh: `videos/001-finlandia-tilang-gaji/composition/src_gen.py`.
- **Adegan unik (`src/`):** cek variasi mewajibkan ≥ 3 adegan unik dan ≤ 60% durasi dari pustaka. Cara cepat: satu skrip
  `composition/src_gen.py` per video yang memakai pustaka bersama **`tools/hf/srckit.py`** (`Kit`: kerangka adegan judul+sumber, hook frame 0,
  pop/slam/slide/shake, stempel persegi/oval, chip, ✓/✗). Contoh: `videos/002-lisensi-ikan-buntal` (tema terang), `videos/003-pulau-ular-brasil` (tema gelap).
  Ikon: `python3 tools/hf/icons.py cari <satu kata>` (set `fluent` = berwarna); jangan ulang ikon episode sebelumnya.
  Jangan animasikan x/y/rotation pada `<g>` yang punya atribut `transform` (005: sekop terlempar) — bungkus: grup luar transform, grup dalam id animasi.
  Zoom/pan bertahap (≥ 2 tween scale+x/y pada satu `<g>` SVG): GSAP `svgOrigin` meleset saat di-seek → tween objek biasa
  `{k,x,y}` dengan `fromTo` + `immediateRender: false` dan `onUpdate` yang menulis atribut `transform` (contoh `t_world` di `tools/hf/scenes.py`).
  Temuan 001 Indomie (2026-11-09): narasi adegan `world` ≥ ±4 dtk (label jarak "± … km dari Jakarta" & stempel butuh waktu baca, kalau tidak `line_unread`);
  `k.stamp(..., sub=...)` dengan `fs` ≥ 80 di `h` 150 → teks bertumpuk (`content_overlap` = GAGAL) — buang `sub` atau tinggikan `h`;
  string `js` di src_gen yang **bukan** f-string memakai kurung kurawal tunggal `{ }` (ganda → "unexpanded" GAGAL); ikon `tabler:egg-fried` tampil seperti roda gigi → gambar sendiri.
  Temuan 002 Rendang: stempel persegi (Aturan Teraneh) kini menumpuk baris dari ukuran font + `data-layout-allow-overlap` (teks miring = positif palsu `content_overlap`);
  `counter` varian 1 = grid ikon orang — hanya untuk angka orang, bukan uang (paksa `"v": 0`); isi `src/` jangan melewati y 1265 (stempel di y 1230 menabrak caption).
  **Caption & `say`** (pemilik 2026-11-09 "subtitle agak terlambat"): `tts.py` mencocokkan token caption dengan kata ucapan satu per satu; hanya token beda
  (angka/singkatan dieja) mengambil rentang kata penggantinya. Waktu mentah TTS disimpan di `assets/vo/<set>/words_raw.json` sehingga pemetaan bisa
  diperbaiki tanpa sintesis ulang. `contrast_aa_failure` pada label seri (`chrome.html`, pita kicker) bisa muncul sesekali = positif palsu → jalankan ulang cek.
  Temuan 003 Toba: `stamp_<lang>` stempel oval (Tempat Misterius) cukup **1 kata** — "DANAU TOBA" mengecil < 28 px & bertumpuk di outro `trail` (GAGAL);
  benda yang "naik dari bawah" di penampang: urutan gambar air → benda → tanah (tanah menutupi batang benda) + `clipPath` di y 1262.
  Temuan 004 Belanda (EN): animasi `drawSVG` **tidak tampil di kulit doodle EN** (rough.js menggambar ulang path) → garis tetap tak terlihat; pakai opacity/scale.
  Tipe pustaka `timeline` (dan `counter`) **tidak menampilkan `emph_<lang>`** → judul jadi terpotong ("The", "1995:"); tulis judul utuh di `<lang>` saja (temuan 004–005).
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

## Video panjang 16:9 (`series/<format>.md` berisi baris `Format: 16:9`)

Mesin yang sama dengan Shorts, ukuran kanvas mengikuti `script.json` → `"format": "16:9"` (1920×1080). Spesifikasi isi: `channels/dunia-negara/series/panjang.md`.

- **Buat:** `python3 tools/new_video.py dunia-negara panjang <slug>` → kerangka `script.json` 16:9 dengan suara `voice_long` (Pratama), `"captions": false`, adegan berfield `babak` / `beat` / `loop`.
- **Adegan:** semua digambar di `src_gen.py` (adegan bertipe `scenes.py` belum mendukung 16:9; build berhenti dengan pesan jelas).
  `Turis(...)` dan `latar.L` otomatis memakai 1920×1080. Isi ≤ y 900. Mode: adegan Om Apes (Om di sepertiga kiri/kanan),
  `k.peta(g, iso, x, y, w, h, pins)` + `k.peta_in`, `k.papan(g, items, x, y, w, h)` + `k.papan_in`, `k.foto(...)` (satu foto asli per babak).
- **Caption:** tidak tampil di layar (label kata kunci saja); `upload_pack.py` menulis `captions.srt` per frasa untuk CC YouTube. `"captions": true` memaksa caption karaoke (54 px, y 930).
- **Cek:** `cek_naskah.py` (loop buka/tutup, jawaban ±25/50/75%, pertanyaan < dtk 30, adegan > 12 dtk); `variasi.py` membandingkan hanya dengan video panjang sebelumnya dan mewajibkan `"misi": {"isi", "akhir"}` yang akhirnya berganti;
  `qa_render.py` mengenali 1920×1080: durasi 600–840 dtk, **tempo visual** (perubahan/menit, metode riset ffmpeg scene > 0,15 di 144p, target ≥ 8) dan **diam terlama** (≤ 8 dtk).
- **Tokoh (Turis Apes, gaya B):** `tools/om_flat.py` — `Aktor(u, OM, "berdiri", x, y, h)` lalu `.pose(t, {sendi: sudut})`, `.jalan(t0, dur, dx)`, `.wajah(t, eye=, mth=, brow=)`, `.kedip`, `.goyang`, `.lompat`, `.geser`; `.svg()` ke markup, `.js()` ke timeline. Barang di tangan lewat pose `bawa-l/-r`; tokoh pendukung = look lain (`KASIR`, `PEDAGANG`). Lembar karakter: `python3 tools/om_flat.py lembar out.png`.
- **Uji mesin:** `projects/uji-16x9/` (lab 19 dtk, empat mode visual) — build, check, render, dan QA lolos 2026-11-11.
- **Thumbnail:** `python3 tools/hf/thumb.py <video> --teks "≤3 KATA" --objek … --varian a` (rig gaya B, 1280×720) → pemilik memilih → `final/<channel>/thumbnail-1280.jpg`.
- **Corong ke video panjang:** tanpa Short trailer khusus (pemilik 2026-11-11). Short biasa yang setopik dipasangi Related Video ke video panjangnya (manual di Studio). `status.py` menampilkan lengan uji topik.
- **Metrik pilot:** `ambil_metrik.py --catat 48h|7d|28d` → `catat_metrik.py --ringkas` (tabel video panjang + aturan Keputusan B).
- **Belum ada:** skema babak di `status.py`, adegan bertipe 16:9, uji suara Om Apes bersuara (jadwal hari 31–60, butuh suara pilihan pemilik).

## Produksi per minggu (Turis Apes: 7 Shorts + 1 video panjang, sejak 2026-11-11)
- Satu minggu = 7 Short dari antrean (lengan A → B → C bergilir) + 1 video panjang; video panjang 3×/minggu setelah stabil (Keputusan B lolos + stok ≥ 1 minggu terjaga 2 minggu). Satu video selesai → lapor → tunggu review pemilik → video berikutnya.
- Jaga **stok 8–12 video siap-upload** (±1 minggu tayang: 7 Shorts + 1 panjang, `docs/tenggat.json` → `stok_target`); stok < 3 = prioritaskan produksi di atas riset topik baru.
- Ritme lama "1 video/hari, batch 3 seri" (pilar lain sebelum rombak) tetap berlaku untuk pilar yang belum dirombak.
- Status di `meta.json` tetap per video; antrean di `channels/<pilar>/bank-topik.md`.

## Riwayat perubahan
- 2026-11-11 — ritme: Shorts setiap hari, panjang 1×/minggu → 3×/minggu setelah stabil (pemilik 2026-11-11: "short setiap hari dan long seminggu 1x jika sudah stabil maka 3x seminggu").
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — thumbnail, trailer, metrik pilot, ritme mingguan + stok 4–6 (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — rig tokoh 2D flat `tools/om_flat.py` (pemilik memilih gaya B: "B saja").
- 2026-11-11 — bagian "Video panjang 16:9": mesin build/latar/turis/QA/variasi/upload mendukung 1920×1080 (pemilik: "oke siapkan mesin dulu"; riset "Video panjang Turis Apes").
- 2026-11-09 — nomor episode dihitung per channel (bukan per bahasa); folder `NNN` tetap urut per pilar (pemilik: "kenapa 007 kan reset mulai 001").
- 2026-11-09 — `upload_pack.py`: CTA outro otomatis di deskripsi/caption + komentar sematan; sumber hanya dari bagian Klaim, maks. 15 (temuan finalisasi 001 Finlandia).
- 2026-11-09 — pustaka adegan Turis Apes `tools/hf/turis.py` (rombak langkah 3; pemilik: "oke coba buatkan").
- 2026-11-09 — fokus channel ID; "kulit EN" di file ini = kulit `en` di `theme.py` yang kini dipakai seri ID (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — timeline/counter mengabaikan emph (temuan 004–005).
- 2026-11-09 — drawSVG tidak jalan di kulit doodle EN (temuan produksi 004 Belanda).
- 2026-11-09 — temuan produksi 003 Toba (stempel oval 1 kata, pola penampang).
- 2026-11-09 — caption mengikuti waktu kata ucapan saat ada `say` + `words_raw.json` (pemilik: "subtitle nya aga terlambat", review 002).
- 2026-11-09 — stempel persegi nama negara panjang, counter varian orang, batas y caption (temuan produksi 002 Rendang).
- 2026-11-09 — kiat world ≥ 4 dtk, stempel bertumpuk, kurawal js, ikon telur (temuan produksi 001 Indomie Nigeria).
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
