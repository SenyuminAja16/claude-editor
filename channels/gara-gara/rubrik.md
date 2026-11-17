# Rubrik topik — Gara-Gara

Dua jalur (pemilik 2026-11-12): **Shorts = sebab-akibat** (rubrik di bawah, gerbang 0 R/O) · **Panjang = peristiwa yang mengubah dunia**
(rubrik "Panjang" di bagian akhir, gerbang 0 F wajib).

Dibuat 2026-11-12. Dipakai `/cari-topik` (skor kandidat) dan `/riset-topik` (gerbang sebelum riset penuh).
Prinsip: **data dulu** (permintaan YouTube lewat `tools/cek_topik.py`), aturan menyesuaikan bila data membantah.

## Bentuk kandidat
Satu baris = **kejadian → aturan/kebiasaan → jejak di hidup penonton**. Tulis sebagai tiga kalimat:
1. **Pertanyaan sekarang** (≤ 10 kata, dari benda/kebiasaan akrab): "Kenapa pintu darurat selalu membuka ke luar?"
2. **Kejadian**: "Kebakaran klub Cocoanut Grove, Boston 1942, 492 tewas karena pintu putar macet."
3. **Bekal** (yang akan diceritakan ulang penonton): "Setiap pintu darurat yang kamu lewati adalah warisan 492 orang itu."

## Gerbang 0 — "Cocok buat orang" (pemilik 2026-11-12; dicek sebelum gerbang lain)
Topik harus memenuhi **minimal satu**, idealnya dua:
- **F (familiar)**: peristiwa penyebabnya sudah banyak diketahui orang Indonesia (Titanic, 9/11, Tsunami Aceh, Bom Bali, Chernobyl, COVID).
- **R (relate)**: dampaknya sering dirasakan/dialami penonton sendiri (botol dibuang di bandara, diperiksa satpam mal, segel obat, pintu darurat).
- **O ("ohh gitu")**: menonton membuat penonton tersadar sesuatu yang selama ini tidak dia sadari.
**Uji "memang kenapa?" (pemilik 2026-11-15, GG26 halal):** bila penonton Indonesia merasa jawabannya sudah jelas dari norma agama/budaya/akal sehat ("ya wajar, kan mayoritas Muslim"), pertanyaannya tidak memancing rasa penasaran → O dan K gugur, buang walau sebab-akibatnya terbukti.
Tulis tanda F / R / O di kolom "Cocok" bank-topik. Hanya O tanpa F dan R = lemah (butuh sudut kuat). F + R = prioritas tertinggi.

## Gerbang (gagal satu → buang, tulis di "Dibuang" dengan alasannya)
- **G1 Jangkar akrab**: kalimat pertama memuat hal yang dikenal semua orang Indonesia (bandara, pintu darurat, segel obat,
  sabuk pengaman, helm, label tanggal kedaluwarsa, stadion, kapal feri). Nama kejadian asing saja = gagal.
- **G2 Sebab-akibat terbukti**: ada ≥ 1 sumber kredibel yang **menyatakan** aturan itu lahir karena kejadian itu
  (laporan resmi, undang-undang yang menyebut kejadiannya, buku sejarah, media besar). Hubungan yang cuma "terjadi setelahnya" = gagal.
  Belum sempat dicek → tandai ⚠️, dibuktikan di `/riset-topik`; gagal di sana → topik kembali ke bank sebagai "Dibuang (sebab-akibat)".
- **G3 Jejak sekarang**: aturan/kebiasaan itu masih berlaku atau masih terasa hari ini (atau justru sudah dicabut, dan itulah twist-nya).
- **G4 Sensitivitas**: bukan tragedi < 5 tahun, bukan perkara yang masih di pengadilan, bukan sejarah politik Indonesia yang masih diperdebatkan,
  bukan kejadian yang hanya bisa diceritakan lewat visual korban. Lihat "Ditahan".

## Skor (maks. 20; ≥ 15 masuk antrean · 12–14 perkuat sudut · < 12 buang)
| Kode | Kriteria | Nilai | Bobot |
|---|---|---|---|
| K | **Kaget**: jarak antara kebiasaan sepele dan kejadian besarnya (0 = wajar, 3 = "masa sih gara-gara itu?!") | 0–3 | ×2 |
| P | **Penting buat saya**: penonton menyentuh aturan itu sendiri (3 = tiap hari/menyangkut keselamatan, 1 = jarang) | 0–3 | ×2 |
| C | **Permintaan terbukti** (`cek_topik.py`, kueri ID + EN, dikoreksi relevansi): 0 = semua < 50 rb · 1 = ada ≥ 100 rb · 2 = 1–2 video ≥ 1 jt · 3 = ≥ 3 video ≥ 1 jt | 0–3 | ×1 |
| G | **Sudut segar**: video teratas belum memakai sudut "aturan yang lahir" (2 = belum ada yang pakai; 1 = ada tapi bukan versi ID; 0 = sudah ada video ID besar dengan sudut sama) | 0–2 | ×1 |
| I | **Jejak Indonesia**: aturan sama berlaku di sini dengan nama/nomor (2), berlaku tanpa aturan tertulis / belum berlaku dan itu menarik (1), tidak ada kaitan (0) | 0–2 | ×1 |
| V | **Bisa digambarkan**: kejadian dan mekanismenya bisa ditunjukkan lewat adegan dengan tokoh, dibantu peta bila perlu (2), hanya narasi (0) | 0–2 | ×1 |

Skor = 2K + 2P + C + G + I + V. Beri 3 untuk K hanya bila hubungannya benar-benar tak terduga; "bencana → aturan evakuasi" biasanya K1.

## Keragaman antrean
Berturut-turut jangan sejenis: selang-seling kategori **kebakaran / transportasi / obat & makanan / bencana alam / perang & keamanan / olahraga & kerumunan / teknologi & industri / Indonesia**.
Maks. 1 topik Indonesia tiap 3 video sampai ada data penonton.

## Ditahan (sampai pemilik memutuskan)
- Tragedi Kanjuruhan 2022 (masih segar, keluarga korban aktif).
- Peristiwa 1965, Mei 1998, Timor Timur, dan sejarah politik Indonesia lain yang masih diperdebatkan.
- Kecelakaan pesawat/kapal Indonesia < 5 tahun.
- Kejadian yang jejaknya hanya aturan internal perusahaan (tidak dirasakan penonton).

## Topik ulang
Sama kejadian, beda aturan turunan → boleh, jarak ≥ 20 episode, catat `ulang_dari` + `sudut_baru` di meta.json (`cek_duplikat.py`).

## Rubrik video panjang (peristiwa yang mengubah dunia)
Gerbang: **F ≥ 2 wajib** (peristiwa dikenal orang Indonesia awam) · bukan sejarah politik yang diperdebatkan · ≥ 5 tahun · ada tokoh/sudut pandang yang bisa diikuti.
| Kode | Kriteria | Nilai | Bobot |
|---|---|---|---|
| F | Familiar: 3 = semua orang tahu namanya (Titanic, Hiroshima, Tsunami Aceh) · 2 = sebagian besar · 1 = hanya peminat sejarah | 0–3 | ×2 |
| D | Mengubah dunia/peradaban: ada perubahan nyata yang bisa ditunjuk (aturan, sistem, batas negara, cara hidup) | 0–3 | ×2 |
| S | Bisa dikisahkan: kronologinya punya alur (sebelum → puncak → sesudah) dan orang nyata terdokumentasi yang bisa diikuti; tanpa tokoh rekaan | 0–3 | ×1 |
| C | Permintaan terbukti (cek_topik, ID + EN) | 0–3 | ×1 |
| G | Sudut segar vs video teratas (biasanya Nadia Omara: narasi + footage): 2 = cerita tokoh belum ada · 0 = sudah ada versi cerita tokoh ID besar | 0–2 | ×1 |
| V | Bisa digambar 2D tanpa visual korban | 0–2 | ×1 |
Skor = 2F + 2D + S + C + G + V (maks. 22; ≥ 16 antrean). Jalur panjang dan Shorts terpisah; tidak ada Short pasangan.

## Riwayat
- 2026-11-12 — dibuat untuk channel baru; belum ada data penonton, semua bobot sementara.
- 2026-11-12 — dua jalur: Shorts sebab-akibat ("Tahukah kamu…"/"Kenapa…"), panjang = peristiwa yang mengubah dunia, storytelling (pemilik).
- 2026-11-12 — Gerbang 0 F/R/O dari pemilik ("peristiwa penyebab banyak diketahui, atau dampaknya relate/sering dirasakan, atau bikin tersadar 'ohh gitu', atau keduanya").
