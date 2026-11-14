# Format: Panjang (Turis Apes) — video panjang 16:9

Dibuat 2026-11-11 dari riset `reports/Video panjang Turis Apes.md` (pemilik: "siapkan mesin dulu"). Satu channel dengan Shorts.
Format: 16:9

## Konsep
Satu tempat + satu pertanyaan besar berparadoks + satu **misi Om Apes** (beli roti, bertahan 7 hari, menabung sebulan).
**Akhir misi berganti tiap episode** (berhasil / gagal / orang lain yang kena / untung tak terduga) — YPP menolak "situasi sama, hasil sama".
Bukan "10 fakta aneh negara X" (bentuk terlemah di data 2026).

## Format
Durasi 600–840 dtk. Batas keras 900 dtk. Maks 2100 kata.
- Narator **Pratama** (`channel.json` → `voice_long`, Turbo 2.5 + id, speed 1.0, stability 0.58). ±1.400–1.600 kata.
- Kerangka (tulang produksi, bukan cetakan isi — urutan cerita mini, jenis klimaks, dan akhir misi harus berganti antarepisode):

| Waktu | Isi | Field `script.json` |
|---|---|---|
| 0:00–0:10 | Hal paling aneh **ditunjukkan** dengan Om Apes di dalamnya (janji judul terbukti); tanpa logo/intro | `"babak": 0` |
| 0:10–0:30 | Pertanyaan inti + misi Om Apes + 2–3 loop terbuka; pertanyaan selesai < dtk 30; tanpa definisi kamus | `"loop": {"buka": "L1"}` |
| 0:30–3:00 | Babak 1: tiba + cerita mini terkuat; loop kecil pertama terjawab ±25% | `"babak": 1`, `"loop": {"tutup": "L1"}` |
| 3:00–6:00 | Babak 2: "kenapa"-nya di papan ikon; reveal besar ±40–50% lalu pertanyaan baru | `"babak": 2` |
| 6:00–9:00 | Babak 3: taruhan Om naik; loop kedua terjawab ±75% | `"babak": 3` |
| 9:00–11:20 | Klimaks: jawaban pertanyaan inti + nasib akhir misi + satu jangkar Indonesia | `"babak": 4`, `"beat": "jawaban"` |
| 11:20–12:00 | Satu kalimat bekal, layar akhir 20 dtk; tanpa ceramah | `"beat": "bekal"` |

- Cerita mini 60–150 dtk (setup → twist), 4–6 per video; tiap klaim bernomor & bersumber (`riset-fakta.md`).
- `cek_naskah.py` (format panjang): loop yang dibuka wajib ditutup; ada penutupan loop/jawaban di sekitar 25/50/75% durasi; pertanyaan pertama < dtk 30; adegan > 12 dtk = peringatan (pecah atau tambah perubahan visual).

## Gaya visual (16:9, kanvas 1920×1080)
- **Tokoh: gaya B 2D flat bersambungan** (`tools/om_flat.py` → `Aktor`; tokoh pendukung dari rig yang sama). Contoh shot: `projects/uji-p1-pembuka/composition/src_gen.py` (jalan masuk, close-up papan, potong dekat, close-up wajah, adegan Indonesia, kartu pertanyaan).
- Isi ≤ y 900; tanpa caption karaoke (default `"captions": false`), label kata kunci + kartu angka; SRT dari build diunggah sebagai CC.
- Perubahan visual tiap **4–8 dtk**, lokasi/situasi baru tiap 30–60 dtk, tidak ada komposisi diam > 8 dtk.
- Empat mode (`tools/hf/turis.py`, `latar.py` ikut ukuran kanvas otomatis):
  (A) adegan Om Apes gambar penuh (hook, transisi, reveal, klimaks; Om di sepertiga kiri/kanan) ·
  (B) peta `k.peta(...)` + `k.peta_in(...)` tiap pindah lokasi ·
  (C) papan ikon `k.papan(...)` + `k.papan_in(...)` untuk mekanisme & angka ·
  (D) satu frame "FOTO ASLI" berlisensi per babak (`k.foto`).
- Adegan bertipe (`scenes.py`: title, map, world, outro…) belum mendukung 16:9 → semua adegan digambar di `src_gen.py`.
- Musik hanya milik sendiri/CC0/Audio Library; motif bunyi Om Apes.

## Thumbnail & corong
- Thumbnail 1280×720: `python3 tools/hf/thumb.py <video> --teks "≤3 KATA" --objek uang|roti|gerobak|<svg> --ekspresi kaget|senang|sedih|bingung --varian a` → 2–3 varian, pemilik memilih → `final/<channel>/thumbnail-1280.jpg` (diunggah `upload_yt.py`).
  Rumus (inferensi, diuji lewat CTR): wajah Om ≥ ⅓ bingkai, topi terlihat, satu objek payoff, ≤ 3 kata ≠ judul.
- Tanpa Short trailer (pemilik 2026-11-11: "short trailer tidak perlu"). Corong: Related Video dari Short biasa yang setopik (P1 ← Short 002).
- Metrik pilot: `ambil_metrik.py --catat 48h|7d|28d` (Intro 30 dtk, APV, jam, trafik Shorts, CTR bila API mengizinkan) → `catat_metrik.py --ringkas` (tabel video panjang + Keputusan B; skill `/evaluasi`).

## Unggah
**Ritme: 1 video panjang per minggu, naik ke 3×/minggu setelah stabil** (Keputusan B lolos + stok ≥ 1 minggu terjaga 2 minggu; pilot P1 Zimbabwe → P2 Australia → P3 Korea → P4 Jakarta, lalu Keputusan B dari data 28 hari P4; riset menyarankan 2 mingguan, pemilik memilih mingguan agar hasil pilot keluar ±1 bulan). Hari tetap, 18:00 WIB. Gaya, suara, durasi, dan jam tayang dikunci selama pilot; satu variabel diubah per putaran.
"Bukan untuk anak", kategori Pendidikan; thumbnail 1280×720 (wajah Om Apes ≥ ⅓ bingkai, satu objek, ≤ 3 kata);
file 16:9 yang sama ke Facebook pada hari yang sama. Mid-roll (setelah YPP) tepat sesudah reveal ±3:00/6:00/9:00.

## Daftar episode
| No | Slug | Judul | Status |
|---|---|---|---|

## Riwayat perubahan
- 2026-11-11 — ritme: Shorts setiap hari, panjang 1×/minggu → 3×/minggu setelah stabil (pemilik 2026-11-11: "short setiap hari dan long seminggu 1x jika sudah stabil maka 3x seminggu").
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — thumbnail `tools/hf/thumb.py`, trailer, metrik pilot 28 hari (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — tokoh gaya B 2D flat bersambungan + contoh shot uji 30 dtk P1 (pemilik: "B saja").
- 2026-11-11 — ritme mingguan (pemilik 2026-11-11: "oke kalau begitu 1 minggu sekali saja").
- 2026-11-11 — dibuat: format panjang 16:9 v1 (riset "Video panjang Turis Apes"; pemilik: "siapkan mesin dulu").
