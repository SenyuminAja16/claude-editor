# Format: Fakta (Turis Apes) — format tunggal, bukan seri

Pemilik 2026-11-09: "tidak perlu seri pokoknya fakta saja". File ini ada karena mesin produksi butuh satu format per video;
namanya **tidak tampil** di layar (kicker = nama tempat episode, mis. "📍 FINLANDIA", lewat `script.json` → `brand.id.kicker`).

## Konsep
Satu fakta unik/lucu tentang satu kota, daerah, atau negara, dialami Om Apes, diselipi 2–3 lelucon "kehidupan di Indo".
Detail tone, tokoh, dan aturan lelucon: `../turis-apes/profile.md`. Hook: `../turis-apes/hooks.md`.

## Gaya visual
- Latar foto/video asli berlisensi tempat itu (2–5 per video), digerakkan pelan (zoom/geser), plus satu frame "bukti" berlabel FOTO ASLI.
- Om Apes (`tools/om_apes.py`) di atas foto; barang & baju sesuai tempat/lelucon.
- Coretan doodle (lingkaran, panah, catatan tangan) untuk menunjuk detail di foto. Kredit foto kecil di layar bila lisensi meminta.
- Tema mesin: `../assets/fakta/theme.py` (tanpa rough.js: garis doodle tidak boleh merusak Om Apes).

## Format
- **Format v2 (sejak 003, riset 2026-11-11 `reports/Monetisasi YouTube Facebook Turis Apes.md`, menggantikan "maks. 2 menit" pemilik 2026-11-09):**
  Durasi 45–60 dtk. Batas keras 62 dtk. Maks 130 kata. Jawaban maks 40% durasi. CTA bersuara: tidak.
  Dasar: 0 dari 10 Shorts Indonesia yang tembus jutaan > 62 dtk (median 48 dtk, ±100 kata); 001–002 kita 93–113 dtk = pola yang sepi;
  Short > 1 menit dengan klaim Content ID tidak dimonetisasi (resmi YouTube). Kekuatan bukti: sedang → diuji lewat *Stayed to watch* & % ditonton.
- Urutan beat: hook → janji → kira → tapi → jawaban → maka → twist → bekal
  (jawaban inti di ±30–35% durasi, lalu `maka` = sebab singkat, `twist` = **kejutan kedua**, `bekal` = punchline lalu berhenti). Pertanyaan ajakan
  pindah ke caption + komentar sematan, bukan di akhir video (0/10 yang tembus memakai ajakan bersuara vs 6/16 yang sepi — dugaan, diuji).
- Penanda lokasi: peta `world` (`theme.py` → `"world"`) atau langsung foto tempat.

## Daftar episode
| No | Slug | Judul | Status |
|---|---|---|---|
| 001 | 001-finlandia-tilang-gaji | Ngebut di Finlandia, Dendanya Bisa Rp2,4 Miliar | siap-upload |

## Gaya visual bebas (uji sejak 002, 2026-11-11)
Permintaan pemilik: visual seperti referensi KeepoToon ("Beton 500 Ton", youtube.com/shorts/W97niA9Aq64), **tanpa template**, tiap video beda.
- Tiap adegan digambar sendiri layar penuh di `composition/src_gen.py` (tempat nyata cerita: jalan, toko, kelas, ruang cetak, bandara…),
  memakai kotak cat `tools/hf/latar.py` (langit, gedung, jalan, ruangan, rak, papan tulis, diagram biru, figuran kacang, label pil, kamera).
- Tanpa judul template (`k.scene(..., head=False)`), tanpa selotip kicker (`script.json` → `"chrome": {"kicker": false}`); label = pil di atas (ikon + 2–5 kata).
- Peta `world` dan outro template tidak dipakai; lokasi ditunjukkan lewat adegan (pesawat → kota) + pil "KOTA, NEGARA".
- Penjelasan mekanisme boleh di latar diagram biru berkisi atau papan tulis.
- Status: draf menunggu persetujuan pemilik.


### Corong ke video panjang & cek (2026-11-11)
- Tanpa Short trailer khusus (pemilik: "short trailer tidak perlu"). Short yang setopik dengan video panjang dipasangi Related Video (manual di Studio).
- Motif bunyi Om Apes wajib (`turis-apes/profile.md` → Motif bunyi). QA: `qa_render.py` memeriksa ≤ 62 dtk, ≥ 2 perubahan visual per 10 dtk, diam terlama ≤ 5 dtk.

### Format v2 visual & tokoh (sejak 003, riset 2026-11-11)
- **Tokoh: gaya B 2D flat bersambungan** (`tools/om_flat.py` → `Aktor`), sama dengan video panjang (`turis-apes/profile.md`).
- **Gaya dikunci = gambar penuh (gaya bebas 002)**; foto asli hanya untuk satu frame "bukti" (bukan latar utama): campuran gaya membuat channel tidak dikenali; Meta menurunkan "narasi di atas konten lain".
- **Ganti adegan/komposisi tiap ≤ 5 dtk** (≥ 2 per 10 dtk; 001 hanya 0,1) — ganti sudut, zoom, atau latar; tanpa mengejar potongan super cepat.
- **Frame 0 = kemasan:** objek kejutan + reaksi besar Om Apes + teks besar ≤ 6 kata, tanpa logo/intro (thumbnail Shorts jarang terlihat di feed; "Viewed vs swiped away" = metrik resmi).
- **Om Apes pelaku besar** (≥ 50% tinggi layar di adegan yang dia pimpin, ekspresi besar). Uji lengan "Om Apes bersuara sendiri" (1–2 kalimat reaksi pendek) 3 vs 3 video — data SolarBalls: tokoh berdialog 4,26 jt vs narator + footage 17,5 rb (dugaan).
- **Nasib Om Apes bervariasi** (wajib, kebijakan YPP "inauthentic content": tokoh dalam situasi sama dengan hasil sama berulang = tidak dimonetisasi seluruh channel):
  dari 5 episode berturut-turut minimal 2 akhir yang beda (Om untung, orang lain yang kena, Om menang/akal-akalan berhasil, Om jadi penyelamat). Situasi juga berganti (bukan selalu "turis kena denda").
- **Musik hanya milik sendiri / CC0 / berlisensi jelas** (nol klaim Content ID); satu **motif bunyi khas Om Apes** dipakai tiap episode (pengenal, dugaan).

### Perbaikan wajib gaya bebas (sejak 003, 2026-11-11, pemilik setelah 002 naik ±10× views)
- **Bawah layar terisi:** latar digambar sampai y 1920 (tanah, parit, ladang, laut, paving, lapisan tanah) — bukan warna rata. Teks tetap ≤ y 1265.
- **Om Apes besar** (±900–1100 px) di adegan yang dia pimpin; kakinya boleh di belakang caption. Diagram boleh Om kecil/tanpa Om.
- **SFX per aksi** di `composition/sfx.json` (pustaka `library/sfx/` CC0 + `library/hf-base/assets/sfx/`), volume 0,2–0,6; adegan tragedi: suara lingkungan pelan, tanpa efek lucu.
- **Musik digilir** per video (`script.json` → `"music"`): jangan sama dengan video sebelumnya.
- **Gerak latar kecil** di tiap adegan: `L.drift`, `L.bob`, `L.walker`, `L.birds`, `L.sea_js`, `L.rain`, `L.spin` (kincir) — supaya layar tidak diam.

## Riwayat perubahan
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — Short trailer, motif bunyi, cek QA tempo Shorts (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — tokoh gaya B 2D flat bersambungan (`tools/om_flat.py`) menggantikan `om_apes.py` (pemilik: "B saja").
- 2026-11-11 — **format v2** dari riset monetisasi & bedah 35 Shorts: 45–60 dtk (batas 62, ≤130 kata), jawaban ≤40%, kejutan kedua, tanpa CTA bersuara, gaya gambar penuh dikunci, ganti adegan ≤5 dtk, frame 0 = kemasan, Om Apes besar + uji bersuara, nasib bervariasi (YPP), musik aman + motif bunyi (pemilik: "untuk perombakan terkait short kerjakan saja asal berdasarkan data").
- 2026-11-11 — gaya visual bebas tanpa template, uji di 002 (pemilik: "tidak perlu template sehingga tiap video hasilnya tidak bergantung template dan bervariasi tiap hari").
- 2026-11-09 — video > 90 dtk tetap terjadwal & jadi Reel lewat API jalur video Page (terbukti upload Turis Apes 001; cek ulang aturan 001 Finlandia).
- 2026-11-09 — durasi 60–120 dtk, maksimal 2 menit (pemilik: "durasi video maks 2 menit").
- 2026-11-09 — dibuat; menggantikan seri Cuma di Negara Ini, Aturan Teraneh, Tempat Misterius (pemilik: "tidak perlu seri").
- 2026-11-11 — perbaikan wajib gaya bebas: bawah layar terisi, Om Apes besar, SFX per aksi, musik digilir, gerak latar (pemilik, produksi 003).
