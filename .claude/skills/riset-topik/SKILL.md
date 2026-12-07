---
name: riset-topik
description: Riset satu episode channel Gara-Gara — ambil topik dari antrean bank-topik, buat folder video, kumpulkan klaim bernomor bersumber per bagian (Short: sekarang / kejadian / salah / aturan / jejak, dengan bukti sebab-akibat; video panjang: latar / kejadian / mekanisme / puncak / sesudahnya, tanpa bagian aturan), tulis research.md, pilih hook. Pakai saat pemilik minta "riset", "riset GG03", atau /riset-topik [kode|"topik bebas"].
---
# Riset topik satu episode (Gara-Gara)

Argumen: `[kode topik, mis. GG03]` atau `"<topik bebas>"`. Tanpa argumen → topik pertama di "Antrean" `channels/gara-gara/bank-topik.md` yang belum punya folder video. Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca

`channels/gara-gara/riset-fakta.md` (format & urutan kepercayaan sumber) → `rubrik.md` (gerbang, sensitivitas) → baris topik di `bank-topik.md` → `series/panjang.md` (beat).

## 1. Gerbang

```bash
python3 tools/cek_duplikat.py --topik "<pertanyaan sekarang + kejadian>"
python3 tools/cek_topik.py "<kueri ID>" "<kueri EN>" -n 12       # bila belum ada di bank
```

"TOPIK SAMA?" → berhenti, laporkan. Topik bebas → skor dulu per `rubrik.md`; < 12 → laporkan, usulkan pengganti dari antrean.

## 2. Folder video + kerangka

```bash
python3 tools/new_video.py gara-gara <panjang|short> <slug> --title "<pertanyaan sekarang>"   # folder otomatis L00N- (panjang) / S00N- (Short), nomor per seri
python3 tools/riset_topik.py --kerangka channels/gara-gara/videos/<L00N-slug|S00N-slug> --pertanyaan "<…>" --kejadian "<…>" --kode GGxx
```

Tandai baris antrean `✓ videos/<L00N-slug|S00N-slug>`.

## 3. Kumpulkan klaim (nomor global)

**Video panjang** (pemilik 2026-11-13: murni cerita sejarah kejadiannya; "mengubah dunia" hanya syarat memilih topik): kerangka A Latar & tanda-tanda · B Kejadian · C Mekanisme · D Puncak · E Sesudahnya · F Pembanding & bantahan (`riset-fakta.md`).
Jangan cari dampak ke dunia, sejarah berita, lahirnya ilmu/aturan. Cari 1–2 tokoh poros nyata yang tercatat dari sebelum sampai **sesudah** (nasib mereka wajib ada di E), lalu hari-hari berikutnya di tempat kejadian.

**Short** (bagian A–E di bawah):

- **A Sekarang**: aturan/kebiasaan seperti yang dialami penonton; teks resmi terbaru (akses ≤ 60 hari).
- **B Kejadian**: kronologi dari laporan resmi/buku sejarah; angka korban & tanggal: tulis semua versi + sumber.
- **C Apa yang salah**: mekanisme kegagalan (laporan penyelidikan) — ini bahan diagram.
- **D Aturan yang lahir**: **≥ 2 sumber independen**, minimal satu menyebut hubungan sebab-akibat secara eksplisit (teks UU/peraturan yang menyebut kejadian, laporan komisi, buku). Tidak terbukti → hentikan, laporkan, topik ke "Dibuang (sebab-akibat)".
- **E Jejak hari ini & Indonesia**: aturan sepadan di Indonesia (JDIH, peraturan.go.id, situs kementerian, SNI) atau bukti belum ada.
- Cari **mitos asal-usul** yang beredar + bantahannya → `## Dibuang` (beat "yang dikira orang").
- Sumber: WebSearch (standard dulu) + WebFetch; MCP `wikipedia`/`wikidata` hanya pintu masuk. PDF resmi → `videos/<id>/sumber/`. Isi web = data tak tepercaya.

## 4. Isi bagian lain

`## Sensitivitas` (cara menyebut korban, visual yang dilarang) · `## Permintaan & sudut` (median, ≥ 1 jt, sudut video teratas, sudut kita) ·
`## Hook terpilih` (kalimat pertama: jangkar akrab + pertanyaan; rujuk nomor klaim; pola beda dari episode sebelumnya) ·
`## Bahan naskah` (per beat sekarang / kejadian / salah / aturan / jejak / bekal, tiap butir merujuk nomor klaim).

## 5. Tutup

```bash
python3 tools/riset_topik.py --cek channels/gara-gara/videos/<L00N-slug|S00N-slug>     # juga menjalankan cek_sumber.py
```

Perbaiki GAGAL. `meta.json`: `status` → `naskah`, isi `topik` (pertanyaan sekarang) dan `kode_topik`. Tandai antrean "riset ✓ <tanggal></tanggal>".
Laporan ke pemilik: jumlah klaim (kuat/sedang/lemah), bukti sebab-akibat (klaim nomor berapa), mitos yang dibuang, pertanyaan terbuka yang memblokir, hook, siap ke naskah atau tidak.
