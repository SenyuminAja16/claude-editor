# Pemilihan topik (umum, semua channel)

Tujuan: setiap episode harus membuat orang berhenti scroll **karena topiknya**, bukan hanya karena hook-nya.
Bank topik per pilar ada di `channels/<pilar>/bank-topik.md`. Tidak ada topik yang masuk produksi tanpa skor.

## Temuan dasar
- **Emosi berintensitas tinggi** (takjub, kaget, cemas, geram) membuat konten dibagikan; emosi pasif tidak. [B: Berger & Milkman, di `reports/Tema konten motion graphic storytelling.md`]
- **Taruhan (stakes) lebih penting daripada "keanehan".** Cek permintaan YouTube 2026-11-07 (`tools/cek_topik.py`):
  topik yang menyangkut bahaya, bertahan hidup, uang, tubuh, atau skala raksasa punya banyak video ≥ 1 jt views
  (bunker Swiss, Segitiga Bermuda, Derinkuyu, Darvaza, Point Nemo, tinggi orang Belanda, umur panjang Jepang).
  Keanehan ringan tanpa taruhan hampir semua < 50 rb (sauna Finlandia, marmut Swiss, permen karet Singapura,
  Kosta Rika tanpa tentara, kereta Jepang minta maaf). [B: data sendiri, sampel kecil]
- Aturan aneh baru laku kalau absurd **dan** ada konsekuensinya (Half as Interesting, nama bayi Islandia: 6,2 jt).
- Banyak channel faceless "fakta" ber-views puluhan: topik bagus tidak cukup tanpa eksekusi dan sudut segar.
- Rasa penasaran wajib dibayar lunas (lihat `naskah-dan-hook.md`).

## Rubrik skor (maks. 23)
| Kode | Kriteria | Skor | Bobot |
|---|---|---|---|
| A | **Celah "kok bisa"**: bisa dikatakan ≤ 8 kata dan orang langsung bertanya "kenapa?" | 0–3 | ×2 |
| B | **Taruhan**: bahaya, bertahan hidup, uang, tubuh, rekor/skala, atau ketidakadilan | 0–3 | ×2 |
| C | **Permintaan terbukti** (`cek_topik.py`, kueri EN + ID): 0 = semua < 50 rb · 1 = ada ≥ 100 rb · 2 = 1–2 video ≥ 1 jt · 3 = ≥ 3 video ≥ 1 jt | 0–3 | ×1 |
| D | **Jembatan ID**: ada pembanding di kehidupan penonton Indonesia ("kalau di sini…") | 0–2 | ×1 |
| E | **Jembatan EN**: relevan untuk penonton global (AS/UK/India/Filipina) | 0–2 | ×1 |
| F | **Bisa digambar 2D**: ada benda, peta, atau proses yang bisa dianimasikan (bukan cuma angka) | 0–2 | ×1 |
| G | **Sudut segar**: kita punya sudut/twist yang tidak dipakai video teratas di hasil cek | 0–2 | ×1 |

**Ambang:** ≥ 18 produksi · 15–17 boleh kalau sudutnya diperkuat (naikkan B atau G) · < 15 dibuang atau digabung
jadi episode kompilasi ("3 aturan hewan teraneh").

**Gerbang (lulus/gagal, di luar skor):**
1. **Fakta**: inti cerita punya ≥ 2 sumber kredibel (`riset-fakta.md`). Kalau inti ternyata mitos, topik hanya boleh
   tayang sebagai episode "MITOS/FAKTA".
2. **Kepatuhan** (`kepatuhan.md`): tragedi, masyarakat adat, agama, dan politik hanya dengan sudut hormat; tanpa sensasi.
3. **Jarak**: negara yang sama tidak muncul di dua episode berurutan; ≥ 3 episode jarak untuk satu negara.
4. **Belum pernah dibuat**: `python3 tools/cek_duplikat.py --topik "<topik>" --negara <iso2>`. Kalau sudah ada → ikuti "Topik ulang".

## Isi harus menarik (panduan, bukan gerbang)
Permintaan pemilik 2026-11-07: topik sebaiknya tidak sekadar trivia yang sudah beredar di kompilasi "fakta unik", tapi
**jangan terlalu ketat — yang penting isinya menarik**. Pegangan praktis:
- Tiap episode punya minimal satu momen **"oh, ternyata…"** (mekanisme, konteks, atau twist yang jarang dijelaskan), dibayar di naskah.
- Topik populer tetap boleh; cari sudut yang lebih dalam dari video teratas (kriteria G), jangan sekadar mengulang mereka.
- Tidak ada skor wajib: kalau ragu, pilih yang lebih seru diceritakan.

## Topik per channel
- **Default: topik ID ≠ EN** walau pilar & seri sama → dua kali peluang viral per hari.
- **Objeknya harus menarik bagi penonton channel itu** — tujuan akhirnya tetap memberi wawasan, jadi topik asing boleh.
  Objek bisa menarik karena salah satu dari ini:
  1. **familiar** (penonton sudah kenal tempat/benda/merek/tokoh/pengalamannya, lalu diberi sisi yang belum mereka tahu); atau
  2. **memikat dengan sendirinya** walau asing: tontonan visual (api biru, danau merah), taruhan (bahaya, uang, nyawa),
     absurditas, atau rekor — yang bisa ditangkap dalam satu kalimat hook tanpa perlu tahu konteksnya dulu.
  Yang dihindari: objek asing **dan** datar bagi penonton itu (perlu penjelasan panjang sebelum terasa menarik).
- Satu topik untuk dua channel boleh bila D = 2 **dan** E = 2 dan sudutnya cocok untuk keduanya.
- Topik satu channel: isi D **dan** E dengan nilai jembatan pasar sasaran (dihitung dua kali), cek permintaan dengan kueri bahasa itu.
- **Bawa pemenang menyeberang:** topik yang performanya bagus di satu channel (`/evaluasi`) → kandidat untuk channel lain,
  dengan sudut, contoh, dan narasi baru (cek_duplikat membandingkan per bahasa, jadi tidak dianggap daur ulang).

## Topik ulang
Topik yang sudah tayang **boleh dibuat lagi** (mis. karena performanya bagus), asal bukan konten daur ulang:
- Isi di `meta.json`: `"ulang_dari": "<NNN-slug lama>"`, `"sudut_baru": "<apa yang beda: sudut, fakta baru, format>"`.
- Narasi ditulis baru (kemiripan 3-gram kata < 35% dengan episode mana pun), hook dan adegan pembuka beda.
- Visual baru: adegan `src/` tidak boleh identik, tata letak ≤ 50% sama, ikon ≤ 30% sama; musik sebaiknya beda.
- Disarankan jarak ≥ 30 episode dan seri lain (mis. tempat sampah Jepang dari CN → AT "aturan teraneh").
- `tools/produce.sh` menjalankan `tools/cek_duplikat.py` otomatis; GAGAL memblokir render penuh (laporan: `renders/duplikat.md`).

## Proses
1. Tulis kandidat sebagai **satu kalimat janji** ("Swiss punya bunker nuklir untuk seluruh penduduknya. Kenapa?")
   + (opsional) momen "oh, ternyata" yang akan dibayar di naskah.
2. Jalankan `python3 tools/cek_topik.py "<kueri EN>" "<kueri ID>"`. Catat median dan jumlah video ≥ 1 jt.
   Lihat judul teratas: kalau satu sudut sudah dipakai video ≥ 1 jt, cari sudut lain (G).
3. Beri skor di `bank-topik.md` pilar. Skor dari data, bukan selera.
4. Susun antrean mengikuti pola tayang seri pilar (`rencana-konten.md`; Dunia & Negara: rotasi bergantian).
5. Setelah tayang, bandingkan views & retensi dengan skor. Sesuaikan bobot rubrik tiap evaluasi 1–2 bulan.

## Riwayat perubahan
- 2026-11-07 — prinsip "objeknya harus menarik" (familiar ATAU memikat dengan sendirinya) (pemilik: "gunakan topik yang familiar juga", lalu "tidak semua berlaku gitu … objeknya saja dipastikan harus menarik").
- 2026-11-07 — "Topik per channel": default ID ≠ EN, D/E untuk topik satu channel, bawa pemenang menyeberang (pemilik).
- 2026-11-07 — panduan "Isi harus menarik" (pemilik: topik menambah wawasan; lalu dilonggarkan: "jangan terlalu ketat dan pastikan saja isinya menarik").
- 2026-11-07 — gerbang 4 + "Topik ulang" + `tools/cek_duplikat.py` (pemilik: cek short sudah pernah dibuat; boleh diulang dengan narasi & visual beda).
- 2026-11-07 — langkah 4 mengikuti pola tayang seri per pilar (permintaan pemilik).
- 2026-11-07 — dibuat: rubrik + data cek permintaan (permintaan pemilik: "pastikan topik menarik").
