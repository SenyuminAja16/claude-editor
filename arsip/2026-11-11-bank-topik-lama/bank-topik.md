# Bank topik — Dunia & Negara (Turis Apes)

Rubrik & gerbang: `guidelines/pemilihan-topik.md` — **gerbang 8 jangkar akrab (J ≥ 2) paling awal**, lalu **gerbang 7 bobot** (K = kagum, P = penting buat saya; lulus bila K/P = 3 dan K + P ≥ 4,
bobot dari **inti** topik, bukan cangkokan), lalu rubrik A–H (maks. 29, ≥ 23 produksi) dan gerbang 6 bahan lelucon (L ≥ 2).
Turis Apes tanpa seri (format `fakta`); yang digilir: jenis fakta, benua, pola hook (`turis-apes/hooks.md`). Aturan lelucon: `turis-apes/profile.md`.
Klaim bertanda ⚠️ **belum diverifikasi** → dicek di `/riset-topik`; kalau gagal, topik turun.
K/P/L = penilaian agen; C dari `cek_topik --batch --judul 3` 2026-11-10 setelah dikoreksi (judul tak relevan tidak dihitung).

**Dibersihkan 2026-11-10** (pemilik: "hapus juga topik yang ada di bank yang tidak penting dan kurang berbobot"): semua topik lama yang gagal bobot dihapus
dari bank (isi lama ada di riwayat git). Yang tersisa hanya antrean v3 + cadangan yang lulus bobot.

## Antrean Turis Apes (ID) — Shorts (disusun ulang 2026-11-11 dengan gerbang 8 jangkar akrab)
**Ritme (2026-11-11):** **Shorts setiap hari + 1 video panjang/minggu, 18:00 WIB**; video panjang naik ke **3×/minggu setelah stabil** (Keputusan B lolos + stok ≥ 1 minggu terjaga 2 minggu berturut-turut); Shorts dari antrean ini, **tanpa Short trailer** (pemilik: "short trailer tidak perlu"). Short yang setopik dengan video panjang dipasangi Related Video.
**Lengan uji topik** (`reports/Topik penahan penonton brainrot.md`): **A** uang/harga absurd berjangkar rupiah · **B** misteri/mitos terkenal → terpecahkan · **C** bahaya/kesialan ekstrem yang dialami Om · – umum (bukan lengan uji).
Shorts digilir A → B → C; gaya, durasi, jam, dan pola judul dijaga tetap. Keputusan: lengan naik jadi format utama bila unggul ≥ 5 poin *Stayed to watch* + APV di 2 dari 3 videonya (aturan rumah). Tulis lengan di `meta.json` → `"lengan"`.
No = urutan tayang. Tandai yang sudah jadi video: `✓ videos/<NNN-slug>`. 001 ✓ Finlandia (tayang 10 Nov) · 002 ✓ Zimbabwe (tayang 11 Nov). · 003 ✓ `videos/003-zimbabwe-tiga-zaman` (video panjang P1, topik ulang TA03, riset ✓ 2026-11-11).
**J** = jangkar akrab 0–3 (`guidelines/pemilihan-topik.md` gerbang 8, lulus ≥ 2): kalimat pertama hook memuat hal yang dikenal semua orang Indonesia, lalu dibalik.
Tes warung = reaksi tetangga yang tidak suka konten edukasi. Skor = A–H (E tidak dipakai sejak EN diarsip), penilaian agen; C dari `cek_topik --batch --judul 3` 2026-11-11 (dikoreksi).

| No | Kode | Lengan | Jangkar (J) | Topik | K | P | C | Skor | Kalimat hook (janji) | Tes warung → bekal | Catatan / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 003 | TA07 | B | Indomie (3) | Nigeria: Indomie dikira makanan asli mereka (NG) | 2 | 3 | 3 | 25 | Tahukah kamu, di Nigeria banyak yang mengira Indomie itu makanan asli mereka? | "Masa sih Indomie di Afrika?!" → mi Indonesia jadi "makanan nasional" negara lain, kok bisa | bangga; warga Nigeria tidak diejek; merek positif (tanpa iklan) ⚠️ angka pabrik/konsumsi |
| 004 | TA35 | B | piramida Mesir (2, terkenal sedunia) | Piramida Giza dulu putih mengkilap, bukan cokelat (EG) | 3 | 1 | 3 | 24 | Tahukah kamu, piramida di Mesir dulunya bukan cokelat, tapi putih mengkilap? | "Putih?! Terus ke mana?" → lapisan batu kapur dicopot & dipakai bangun kota | Live Science (Megahed) ✓ cek awal; gempa 1303 & pencopotan ⚠️; tanpa teori konspirasi |
| 005 | TA24 | – | sabun, mi, cokelat di rumahmu (3) | Minyak sawit ada di ±separuh produk supermarket — Indonesia produsen terbesar (ID) | 3 | 3 | 3 | 26 | Tahukah kamu, sampo, mi instan, dan cokelat di rumahmu kemungkinan besar mengandung bahan yang sama — dari Indonesia? | "Hah, sampo sama cokelat bahannya sama?!" → sawit di mana-mana, nama samarannya di label | ⚠️ "±50% produk kemasan" (WWF) & pangsa produksi; **tanpa** krisis minyak goreng 2022/politik |
| 006 | TA31 | C | Jakarta (3) | Jakarta Utara turun ±11 cm/tahun, lebih cepat dari naiknya laut (ID) **→ video panjang P4** | 3 | 3 | 3 | 28 | Tahukah kamu, ada bagian Jakarta yang turun sekitar sebelas senti setiap tahun? | "Jakarta tenggelam beneran?!" → karena air tanah disedot; pakai klaim bersumber dari `arsip/2026-11-11-belanda-dibuang/003…/research.md` (Belanda cukup 1 kalimat pembanding) | situasinya yang disorot, bukan warga/pemda; tanpa tanggul raksasa/IKN (politik aktif) |
| 007 | TA36 | B | Tembok China (2) + "katanya kelihatan dari luar angkasa" | Mitos: Tembok Besar China kelihatan dari luar angkasa (CN) | 2 | 3 | 1 | 23 | Kamu pasti pernah dengar, Tembok China satu-satunya bangunan yang kelihatan dari luar angkasa. Ternyata… | "Lho, bohong?!" → astronaut China sendiri bilang tidak lihat (Yang Liwei 2003) | NASA arsip + Al Jazeera ✓ cek awal; sebut juga yang mengaku lihat (adil) |
| 008 | TA32 | A | rumah/KPR (2) | Jepang: jutaan rumah kosong, ada yang dijual hampir gratis (JP) **→ video panjang P5** | 3 | 2 | 2 | 25 | Tahukah kamu, di Jepang ada jutaan rumah kosong, sebagian dijual hampir gratis? | "Rumah gratis?! Daftar!" → kenapa nggak ada yang mau (desa sepi, pajak, renovasi) | ⚠️ survei 2023 (9 jt, 13,8%); "gratis" ada biaya → jangan janji palsu |
| 009 | TA39 | – | Patung Liberty (2) | Patung Liberty dulu cokelat tembaga, jadi hijau karena "karat" (US) | 3 | 1 | 2 | 23 | Tahukah kamu, Patung Liberty dulunya warna cokelat mengkilap kayak koin baru? | "Kok bisa berubah?" → patina tembaga melindungi dari karat; koin & kabel di rumah juga | ⚠️ NPS: ±30 tahun berubah hijau; sambungan: koin/kabel tembaga |
| 010 | TA26 | A | barang murah Shopee/TikTok Shop (3) | Yiwu, China: satu kota pasar grosir raksasa asal barang murah dunia (CN) | 3 | 2 | 2 | 24 | Tahukah kamu, barang lima ribuan di keranjang belanjamu kemungkinan dari satu kota di China? | "Satu kota?!" → pasar 70 ribuan kios, kenapa bisa semurah itu | ⚠️ jumlah kios/porsi pasokan; tanpa isu impor/UMKM (politik) |
| 011 | TA25 | C | Krakatau, Indonesia (3) | Letusan Krakatau 1883: suaranya terdengar ±4.800 km sampai Samudra Hindia (ID) | 3 | 2 | 3 | 25 | Tahukah kamu, letusan gunung di Indonesia pernah terdengar sampai ribuan kilometer, di pulau seberang samudra? | "Kedengeran sampai luar negeri?!" → suara paling keras yang pernah tercatat | ⚠️ 4.800 km Rodrigues; korban ±36 ribu → bagian itu ✗humor, hormat |
| 012 | TA23 | B | tempe (3) | "Tempe dipatenkan Jepang": mitos atau fakta? (ID/JP) | 2 | 3 | 2 | 24 | Kamu pasti pernah dengar, tempe kita katanya sudah dipatenkan Jepang. Benarkah? | "Lho, jadi bohong?!" → yang dipaten itu proses/produk turunan, bukan tempe; tempe tetap milik kita | ⚠️ paten yang ada (nomor/pemilik) + status tempe di UNESCO; mitos dibongkar dengan sumber |
| 013 | TA28 | – | kopi, Jawa (3) | Kenapa kopi dijuluki "java" di seluruh dunia (ID) | 2 | 3 | 2 | 24 | Tahukah kamu, di Amerika orang menyebut kopi dengan nama pulau kita: java? | "Java itu Jawa?!" → sejarah kopi Jawa mendunia | bangga; sejarah kolonial disebut netral & singkat (kepatuhan) ⚠️ |
| 014 | TA09 | – | baju thrift (3) | Ghana: gunung baju bekas dari negara kaya (GH) | 3 | 3 | 2 | 25 | Tahukah kamu, baju bekas yang kamu thrifting bisa berakhir jadi gunung sampah di pantai Afrika? | "Baju thrift aku?!" → ke mana baju bekas dunia pergi | Kantamanto; angka OR Foundation ⚠️; pedagang Ghana dihormati |
| 015 | TA22 | A | gaji UMR, kerja ke Korea (3) | Gaji minimum Korea vs UMR sini — dan kenapa tidak semanis itu (KR) **→ video panjang P3** | 2 | 3 | 1 | 23 | Tahukah kamu, gaji minimum sebulan di Korea bisa sekitar sepuluh kali UMR di sini? | "Sepuluh kali?!" → biaya hidup, jam kerja, jalur resmi (EPS) | ⚠️ angka resmi 2026; **jangan** jadi iklan penyalur; sebut jalur resmi BP2MI |
| 016 | TA08 | C | banjir (2) | Tokyo punya "kuil" banjir raksasa di bawah tanah (JP) | 3 | 3 | 3 | 28 | Tahukah kamu, di bawah Tokyo ada ruangan sebesar kuil yang tugasnya menelan banjir? | "Ruang bawah tanah buat banjir?!" | G-Cans ⚠️; jarak ≥ 3 dari 006/009 (JP) |
| 017 | TA13 | – | hujan, TMC BMKG (2) | Dubai bikin hujan sendiri (AE) | 3 | 2 | 2 | 24 | Tahukah kamu, di Dubai hujan bisa "dipesan"? | "Hujan bisa dipesan?!" | tuduhan banjir 2024 belum terbukti ⚠️ |
| 018 | TA11 | – | "kapan nikah" (2) | Korea Selatan: angka kelahiran terendah di dunia (KR) | 3 | 2 | 2 | 25 | Tahukah kamu, di Korea Selatan sekolah-sekolah tutup karena bayinya hampir habis? | "Sekolah tutup?!" | TFR ±0,7 ⚠️; jarak dari 012 (KR); tidak menyindir yang memilih tak punya anak |

## Video panjang (seri `panjang`, 16:9) — pilot P1–P4 (`reports/Video panjang Turis Apes.md`)
| Pilot | Kode | Lengan | Topik | Folder | Corong (Related Video dari Short setopik) |
|---|---|---|---|---|---|
| P1 | TA03 | A | Zimbabwe tiga zaman: roti 300 miliar, kenapa uang nggak laku | ✓ `videos/003-zimbabwe-tiga-zaman` (riset ✓ 2026-11-11) | Short 002 Zimbabwe → P1 |
| P2 | — | C | Seminggu di Australia: hewan mana yang paling mungkin bikin Om Apes celaka? (mitos vs fakta) | — | — |
| P3 | TA22 | A | Gaji minimum Korea: Om Apes coba hidup sebulan, sisa berapa? (jalur resmi EPS/BP2MI) | — | Short TA22 bila dibuat |
| P4 | TA31 | C | Jakarta turun ±11 cm/tahun: kenapa lebih cepat dari naiknya laut? | — | Short TA31 bila dibuat |
| P5 (cadangan) | TA32 | A | Rumah di Jepang dijual hampir gratis: kenapa nggak ada yang mau? | — | — |
Topik P3/P4/P5 boleh tetap jadi Short biasa di antrean (sudut berbeda); Short itu dipasangi Related Video ke video panjangnya.

## Cadangan (lulus J & bobot, perlu sudut/permintaan lebih kuat)
| Kode | Topik | J | K | P | Yang kurang |
|---|---|---|---|---|---|
| TA34 | **Musiman Ramadan (tayang ±awal Feb 2027):** di Burj Khalifa, lantai atas buka puasa 2–3 menit lebih lambat (fatwa Dubai 2011/2016) | 3 | 3 | 2 | C1 (celah kosong di ID); Gulf News & The National ✓ cek awal; angka menit/lantai beda per fatwa ⚠️; hormat (agama) |
| TA37 | Mitos "Menara Eiffel tumbuh 15 cm tiap musim panas" — resminya cuma beberapa mm; 15 cm itu puncaknya bergoyang ikut matahari | 2 | 2 | 2 | gagal bobot tipis (tidak ada 3); bisa jadi bagian video mitos bangunan terkenal |
| TA21 | Kopi luwak: kopi termahal dunia dari kotoran luwak Indonesia | 3 | 3 | 2 | C1; terlalu dekat TA28 (kopi) → jarak ≥ 4; isu luwak dikurung (sudut) |
| TA27 | Garis pantai ke-2 terpanjang dunia, tapi Indonesia impor garam | 3 | 2 | 3 | C0; dekat kebijakan impor (politik) → sudut mekanisme (garam industri, iklim) saja |
| TA33 | Singapura makin luas pakai pasir, termasuk dari Indonesia dulu | 3 | 3 | 2 | C1; ekspor pasir 2023 = politik aktif → hanya sejarah s.d. larangan 2003 |
| TA06 | Seoul bongkar jalan layang jadi sungai, macet nggak nambah | 2 | 3 | 2 | konsep "induced demand" perlu penjelasan → uji tes warung lagi |
| — | Toba: Samosir terangkat dari dasar danau, letusan super ±74 rb tahun lalu | 3 | 3 | 2 | nilai ulang A–H; klaim "hampir memusnahkan manusia" diperdebatkan ⚠️ |
| — | Singapura minum air daur ulang dari air limbah (NEWater) | 2 | 3 | 2 | jarak dari TA33; sambungan air Jakarta |
| TA29 | Orang Jepang makan nasi tiap hari tapi jarang gemuk | 2 | 2 | 3 | C3 tapi isinya kesehatan → lebih cocok Ngeh Sains |

## Sudah dinilai & dibuang (jangan diusulkan lagi tanpa sudut yang benar-benar baru)
**Gagal jangkar akrab (J ≤ 1, 2026-11-11):** Belanda di bawah laut (003 dibuang, diarsip `arsip/2026-11-11-belanda-dibuang/`) · Cape Town kehabisan air · Norwegia dana minyak · Kiruna kota dipindah · bensin Arab lebih murah dari air (belum tentu benar sejak kenaikan harga 2018, tergantung ukuran botol; negara bensin termurah = Iran/Libya, J1).
Rendang/makanan ke Australia & pagar kelinci · Swiss bunker nuklir · Longyearbyen dilarang meninggal · Korea "fan death" · Everest kantong kotoran ·
obat flu Jepang · panda Tiongkok · BTS wajib militer · fugu · Laut Mati · nama bayi Islandia · vape Singapura/Thailand · setir kiri Indonesia · Oklo ·
Darvaza · Point Nemo · sungai mendidih Amazon · Segitiga Bermuda · Danau Natron · umur panjang Jepang (→ Ngeh Sains bila mau) · Derinkuyu · Kawah Ijen ·
Kelimutu · tinggi orang Belanda · Metabo law · nyamuk Islandia · sirup maple · batu berjalan · umur Korea · Kosta Rika tanpa tentara · Svalbard seed vault ·
Pulau Ular · Gua Naica · Danau Nyos (tragedi) · Brunei tanpa pajak · UK TV licence · Jerman hari Minggu · hukum cambuk Singapura · Richat · Sentinel & Korea Utara (ditahan, kepatuhan) ·
permen karet Singapura · marmut Swiss · kereta Jepang minta maaf · sauna Finlandia · tarif Bhutan · Tangga Spanyol · Jepang tanpa tempat sampah · Islandia panas bumi.
Video percobaan lama: `arsip/2026-11-09-percobaan-dunia-negara/`, `arsip/2026-11-09-percobaan-dunia-negara-2/`, `arsip/2026-11-10-rendang-dibuang/`.

## Cara menambah topik
Skill `/cari-topik dunia-negara`: brainstorm dari urusan hidup penonton → saring bobot K/P → `cek_topik --batch` → skor A–H + L → tambah ke antrean/cadangan.

## Riwayat perubahan
- 2026-11-11 — ritme: Shorts setiap hari, panjang 1×/minggu → 3×/minggu setelah stabil (pemilik 2026-11-11: "short setiap hari dan long seminggu 1x jika sudah stabil maka 3x seminggu").
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — kolom lengan uji A/B/C, ritme 3 Shorts (≥ 2 trailer) + 1 panjang/minggu, tabel pilot video panjang P1–P5 + trailer (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — topik dunia terkenal (jangkar = objek terkenal sedunia, bukan harus Indonesia): masuk TA35 piramida putih, TA36 mitos Tembok China, TA39 Patung Liberty; TA34 Burj Khalifa jadi musiman Ramadan; TA37 Eiffel & TA38 kiswah (C0) tidak masuk (pemilik: "kalau misal faktanya tidak terikat di indonesia bagaimana" → "oke coba riset").
- 2026-11-11 — antrean disusun ulang dengan gerbang 8 jangkar akrab (J): 003 Belanda dibuang; 9 kandidat baru dicek (`cek_topik --batch`), masuk TA24 sawit, TA26 Yiwu, TA25 Krakatau, TA23 tempe, TA28 kopi java, TA22 gaji Korea; Cape Town/Norwegia/Kiruna dibuang (pemilik: "topik yang dibahas kurang menarik … tidak familiar dengan orang Indo" → "gass tapi 003 buang saja").
- 2026-11-10 — bank dibersihkan: topik lama gagal bobot dihapus (termasuk Swiss & Longyearbyen, P1), antrean 002–013, cadangan 4 (pemilik: "hapus juga topik yang ada di bank yang tidak penting dan kurang berbobot").
- 2026-11-10 — Rendang Australia dibuang & diarsip; antrean v3 dinomori ulang 002–015 (pemilik: "buang yang rendang australia … faktanya tidak berbobot dan tidak penting").
- 2026-11-10 — /cari-topik dengan saringan bobot K/P: 12 kandidat baru dicek (`cek_topik --batch`), 10 lulus; antrean v3 Turis Apes 003–016 (Zimbabwe, Belanda, Akiya Jepang di depan); antrean L3 lama dilipat (pemilik: "cari topiknya dan bank topiknya agar topik yang dibahas lebih berbobot").
- 2026-11-10 — skor ulang Turis Apes dengan gerbang bahan lelucon (L): antrean 002–012 hanya L3, cadangan L2, daftar L ≤ 1 (pemilik: "riset topiknya pasti berbeda sekarang" → "gass").
- 2026-11-09 — video percobaan putaran 2 (001–006) diarsip ke `arsip/2026-11-09-percobaan-dunia-negara-2/`; Turis Apes mulai dari folder 001 (pemilik: "rapihin semuanya").
- 2026-11-09 — rombak Turis Apes: tanpa rotasi seri, syarat bahan lelucon, Nyos ✗humor, usulan topik percobaan (pemilik: "tidak perlu seri pokoknya fakta saja").
- 2026-11-09 — fokus channel ID: antrean EN dipindah ke "Kandidat eks-antrean EN" (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — putaran 2 dipilih: skor tertinggi per seri per channel (pemilik: "pilihkan 1 topik dari masing-masing series sesuai rekomendasi anda… idenya menarik semua").
- 2026-11-09 — /cari-topik: 26 kandidat dicek (`cek_topik --batch`), 11 diskor A–H; antrean ID & EN disusun ulang jadi 9 + 9 topik ≥ 23 (masuk: Indomie Nigeria, BTS wajib militer [ID+EN], Toba-Samosir, Laut Mati ⚠️, Oklo, obat flu Jepang, pagar kelinci); Natron & Metabo turun ke cadangan (pemilik: "carikan dulu topiknya" untuk Dunia & Negara).
- 2026-11-09 — 6 topik percobaan (ID 001–003, EN 001–003) dipindah ke Arsip, antrean dinomori ulang (pemilik: "reset keenam topik ini… arsipkan").
- 2026-11-09 — rubrik kini A–H (maks. 29, ambang 23): skor di bawah masih A–G; tambahkan H saat putaran berikutnya (pemilik: topik terlalu random bagi awam).
- 2026-11-08 — putaran 1 dipilih pemilik; antrean EN diurutkan ulang (Svalbard, Everest, Naica di depan; Swiss → 007, Darvaza → 006).
- 2026-11-08 — 16 kandidat baru diskor; antrean jadi 3 topik per seri per channel (9 + 9); Belanda tertinggi, Ijen, Derinkuyu, obat flu, Brunei → cadangan ID (pemilik: "masing-masing berikan 3 topik dari setiap series").
- 2026-11-07 — Kawah Ijen dipindah ke Selayang Bumi (pemilik: pakai topik yang familiar bagi penontonnya; Ijen tidak familiar di luar).
- 2026-11-07 — antrean dipisah per channel, default topik ID ≠ EN; slot kosong untuk /cari-topik (pemilik: "walaupun tema sama topiknya berbeda").
- 2026-11-07 — pilot 001 Jepang dihapus (pemilik: mulai dari nol); topiknya kembali jadi kandidat biasa.
- 2026-11-07 — kolom "Sudut menarik (opsional)" di antrean (pemilik: isi harus menarik, tanpa aturan ketat).
- 2026-11-07 — antrean jadi rotasi seri CN → AT → TM (002–010) + 6 kandidat AT baru (permintaan pemilik).
- 2026-11-07 — dibuat: 22 kandidat diberi skor + antrean 002–006 (permintaan pemilik: "pastikan topik menarik").
