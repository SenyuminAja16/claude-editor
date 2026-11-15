# Storyboard — Short 002 "Cuma Mau Belanja" (naskah v3)

9:16 · 1080×1920 · 24 fps · narasi 75,0 dtk + pelemas ±2,5 dtk = **±77,5 dtk (±1.860 frame)**. Batas durasi Short lunak (pemilik 2026-11-14).
Waktu diambil dari `audio/narasi/timing.json` (narasi v3, Finn eleven_v4, nada `[tense, gripping storytelling]`). Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX penuh tanpa ducking, J-cut 0,3 dtk di setiap ganti tempat).
Teks layar = teks stabilo ikut kata narasi (gaya Short 001), kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Arah pemilik 2026-11-14: **ledakan ditampilkan dan dramatis** (kilat, gelombang kejut, kaca, api, asap, puing). Batas: tanpa luka/darah/tubuh, orang hanya siluet berlari dari jauh, pelaku tanpa wajah dan tanpa nama, tanpa detail bom.
Render: **GPU Colab G4** (pemilik 2026-11-15, CU dicatat di `render-colab.md`; sebelumnya GPU lokal RTX 3050 Ti untuk cek kecil, dicatat di `render-gpu.md`). Pemilik: efek **tidak diringankan**, kualitas sama seperti Short 001 (sampel, resolusi, partikel). Satu proses Blender, uji satu frame per set dulu; bila VRAM tidak cukup, cari jalan tanpa menurunkan mutu (mis. render lapis terpisah) dan lapor pemilik.

## Set (4 set + 1 varian)
| Set | Isi | Suasana | Dipakai di shot |
|---|---|---|---|
| **A. Pintu masuk mal Jakarta (hari ini)** | Pintu kaca otomatis, gerbang detektor jalan-lewat (walk-through), meja periksa tas, mesin X-ray kecil dengan ban berjalan pendek, tongkat detektor genggam, pot tanaman, lantai granit mengilap, papan arah polos. Luar: pintu masuk parkir dengan palang, pos satpam, antrean 2–3 mobil. Tanpa nama/logo mal sungguhan. | Siang terik di luar, dalam terang neon dingin, ramai pengunjung | 1a, 1b, 2b, 5c, 7a, 7b, 8a, 8b |
| **B. Jalan Legian, Kuta (malam 2002)** | Jalan sempit, deretan bar dan toko dua lantai, papan neon tanpa nama asli (bentuk cocktail/ombak), kabel listrik melintang, motor terparkir, turis berjalan (siluet berwarna). Tanpa nama Sari Club/Paddy's. | Malam, neon merah-biru-kuning, ramai | 3a, 3b, 3c |
| **C. Hotel mewah Jakarta (siang 2003)** | Gedung hotel tinggi berkaca, kanopi lobi (porte-cochère), jalur taksi melengkung, pos pemeriksaan mobil di gerbang (palang, satpam, cermin kolong), pintu lobi kaca dengan gerbang detektor, tamu bersetelan. Hotel fiktif: tanpa nama/logo Marriott. | Siang terik, langit pucat panas, lalu lintas Jakarta di latar | 3d, 4a–4f |
| **C′. Hotel yang sama, sesudah 2003** | Set C dirias ulang: pot beton dan bollard menutup kanopi lobi, mobil tidak bisa berhenti di lobi, gerbang detektor dipindah ke trotoar dekat jalan, tamu turun dari taksi di tepi jalan. | Siang, lebih sepi dan tertata | 5a, 5b |
| **D. Hotel Jakarta (pagi 2009)** | Lobi dalam: meja resepsionis marmer, lift; lorong belakang bertanda "Khusus Karyawan" dengan dok bongkar muat dan mobil bak terbuka berisi kardus bunga; restoran sarapan berjendela besar. Hotel fiktif, tanpa nama/logo Marriott/Ritz-Carlton. | Pagi cerah, cahaya keemasan masuk jendela | 6a, 6b, 6c |

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kamu** (pengunjung mal) | Tokoh "Kamu" Short 001 (±25 th, hoodie abu-hijau, ransel, kulit sawo matang) | 1a–1b, 7a–8b. Ekspresi: heran → sedikit kesal → paham, senyum kecil |
| **Satpam mal** | Kemeja putih, celana biru tua, rompi/sabuk hitam, topi baret polos, emblem tanpa nama instansi | 1a–1b, 5c, 7a–8b. Digambarkan sebagai penjaga yang ramah, bukan bahan lelucon |
| **Satpam hotel 2003** | Seragam safari gelap, tanpa logo | 4b–4e. Satpam yang mendekati mobil (klaim 5) hanya dari belakang dan jauh, dengan hormat; tidak ditampilkan saat ledakan |
| **Turis Kuta** | Siluet berwarna, kaus pantai, berjalan dan tertawa; saat ledakan hanya terlihat berlari menjauh dari jauh | 3a–3c |
| **Tamu palsu 2009** | Kemeja rapi, koper beroda, **hanya terlihat dari belakang/bawah bahu, tanpa wajah** | 6a. Tanpa nama, tanpa simbol apa pun |
| **Tamu hotel, petugas lain** | Bersetelan/seragam generik | Latar |

## Daftar shot
| # | Waktu (dtk) | Set | Visual & akting | Kamera | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–2,0 | A | Kamu menyerahkan ransel di pintu mal; satpam menyapukan tongkat detektor di sepanjang tas | Sedang, 35 mm setinggi dada, 3/4 depan | — | Keramaian mal, pintu otomatis berdesis, *bip* tongkat |
| **1b** | 2,0–4,0 | A | Dekat: resleting ransel dibuka satpam; Kamu melirik ke dalam mal, alis naik (heran) | Dekat, 50 mm, dorong pelan ke tas | Frasa *cuma mau belanja?* sejak frame pertama | Srett resleting |
| **2a** | 4,0–5,3 | — | **Tiga ledakan berdampingan dalam satu bingkai** (3 kolom, garis pemisah gelap): Kuta (3b f31–61) · Marriott (4f f7–37) · restoran (6c f49–59 diperlambat + dorong-masuk pelan); tanpa bingkai putih (2026-11-15, permintaan pemilik; sebelumnya kilat putih penuh layar, lalu cuplikan berurutan) | — | Kata kunci *gara-gara bom* | **Tanpa efek suara** — hanya narasi (permintaan pemilik) |
| **2b** | 5,3–10,0 | A | Kembali ke pintu mal; kamera mundur dan naik memperlihatkan semua lapis: palang parkir & cermin kolong di luar → gerbang detektor → mesin X-ray → meja tas | Lebar, 24 mm, mundur + naik (crane) | — | Keramaian mal, mobil antre di luar |
| **3a** | 10,0–12,4 | B | Jalan Legian malam: neon bar, turis lalu-lalang, motor lewat | Lebar, 24 mm, sudut rendah, dorong pelan | **Label tag:** "12 Okt 2002 · Kuta, Bali" | J-cut: keramaian malam, motor, tawa (tanpa musik) |
| **3b** | 12,4–15,9 | B | Dorong ke bar yang terang; tepat "meledak" (13,4): kilat putih → gelombang kejut menyapu jalan, papan neon dan kaca beterbangan, bola api oranye naik | Sedang, 35 mm, kamera tersentak & bergetar | — | **Ledakan besar** + kaca pecah + puing jatuh, alarm motor |
| **3c** | 15,9–18,7 | B | Lebar dari ujung jalan: api di kejauhan, asap tebal, siluet orang berlari menjauh ke arah kamera (jauh, tanpa detail); diam di 18,0–18,7 | Lebar, 28 mm, statis, sedikit naik | — | Api berderak, sirene jauh, lalu **hening 0,7 dtk** |
| **3d** | 18,7–22,2 | C | Pekerja memasang gerbang detektor di pintu kaca hotel mewah; satpam baru berdiri di sampingnya | Sedang, 40 mm, geser pelan | Kata kunci *metal detector* | J-cut: lalu lintas kota siang, bor/obeng |
| **4a** | 22,2–27,6 | C | Fasad hotel tinggi berkaca di siang terik, kanopi lobi, jalur taksi; mobil keluar masuk | Lebar, 20 mm, sudut rendah, naik pelan ke puncak gedung | **Label tag:** "2003 · Jakarta" | Klakson, lalu lintas |
| **4b** | 27,6–29,9 | C | Tamu bersetelan melewati gerbang detektor di pintu lobi, lampu hijau berkedip | Dekat, 50 mm, dari dalam lobi | — | *Bip* gerbang |
| **4c** | 29,9–31,4 | C | Di gerbang luar, satpam menyorot kolong mobil dengan cermin, rekannya membuka bagasi | Sedang, 35 mm, rendah dekat ban | Kata kunci *mobil pun diperiksa* | Mesin mobil idle, bagasi dibuka |
| **4d** | 31,4–34,7 | C | Dari atas: jalur taksi melengkung dari gerbang **sampai tepat di depan pintu lobi kaca**; garis jingga menyala sepanjang jalur (gambar mekanisme dalam satu bingkai) | Atas, 28 mm, turun pelan | Kata kunci *depan lobi* | Detak jam mulai |
| **4e** | 34,7–39,4 | C | Mobil minibus kotak generik (tanpa merek) melaju di jalur taksi; kamera mengejar dari belakang; satpam berjalan mendekati mobil (dari jauh, belakang) | Ikut dari belakang, 35 mm, rendah, makin dekat | **Label tag:** "5 Agu 2003 · 12.45 WIB" | Detak jam makin cepat, roda di aspal |
| **4f** | 39,4–41,7 | C | Tepat "meledak" (39,5): kilat putih → kaca lobi pecah keluar seperti hujan, gelombang kejut melipat kanopi, asap hitam, puing; tahan di asap 41,05–41,7 | Lebar, 24 mm dari seberang jalan, kamera bergetar | — | **Ledakan besar**, hujan kaca, alarm mobil bersahutan, lalu **hening 0,7 dtk** |
| **5a** | 41,7–45,1 | C′ | Hotel yang sama, rapi: pot beton & bollard di depan kanopi; taksi mendekat, tidak bisa berhenti, berbelok pergi | Lebar, 28 mm, statis | Kata kunci *tidak boleh berhenti* | J-cut: lalu lintas lebih tenang |
| **5b** | 45,1–48,2 | C′ | Tamu turun dari taksi di tepi jalan, menarik koper, berjalan lewat gerbang detektor di trotoar | Sedang, 35 mm, ikuti tamu | — | Roda koper, *bip* gerbang |
| **5c** | 48,2–51,2 | A (parkir) | Pintu parkir mal: satpam mal menyorot kolong mobil dengan cermin, membuka bagasi; antrean mobil di belakang | Sedang-dekat, 40 mm, rendah | Kata kunci *setiap mobil* | J-cut: klakson pendek, mesin antre |
| **6a** | 51,2–54,6 | D | Lobi hotel pagi: koper beroda berhenti di meja resepsionis; tamu terlihat dari belakang (bahu dan tangan menyerahkan kartu), wajah tak pernah terlihat | Sedang, 40 mm, dari belakang bahu | **Label tag:** "17 Jul 2009 · Jakarta" | J-cut: lobi tenang, dentang lift |
| **6b** | 54,6–57,6 | D | Lorong belakang "Khusus Karyawan": kardus bunga diturunkan dari mobil bak terbuka, didorong troli masuk pintu karyawan | Sedang, 35 mm, sudut rendah | Kata kunci *pintu karyawan* | Pintu besi berdecit, roda troli |
| **6c** | 57,6–60,1 | D | Restoran sarapan pagi yang tenang; tepat sebelum potong (59,4): kilat → kursi dan meja terlempar, jendela besar pecah keluar, asap | Lebar, 24 mm, statis lalu tersentak | — | Denting sendok → **ledakan**, kaca |
| **7a** | 60,1–63,2 | A | Hari ini: ransel Kamu masuk mesin X-ray di pintu mal | Sedang, 35 mm, sejajar ban berjalan | Kata kunci *tasmu ikut diperiksa* | J-cut: keramaian mal, dengung ban berjalan |
| **7b** | 63,2–65,1 | A | Layar X-ray: isi ransel berwarna palsu (dompet, ponsel, botol minum) | Layar memenuhi bingkai, 35 mm, dorong pelan | Kata kunci *X-ray* | *Bip* mesin |
| **7c** | 65,1–67,1 | A | Tangan bersarung satpam membuka tas jinjing pengunjung lain di meja periksa, menengok isinya (dipisah dari 7b 2026-11-15: satu shot satu kamera) | Dekat, 50 mm, setinggi meja | — | Kresek tas, resleting |
| **8a** | 67,1–69,8 | A | Satpam mengembalikan ransel sambil tersenyum; Kamu tersenyum kecil, mengangguk | Sedang, 35 mm, dua tokoh | Kata kunci *tidak sedang mencurigaimu* | Keramaian mal |
| **8b** | 69,8–75,0 | A | Kamu masuk mal; kamera naik dan mundur memperlihatkan satpam memeriksa pengunjung berikutnya, semua lapis pemeriksaan terlihat sekali lagi (gema 2b) | Lebar, 24 mm, naik pelan | Kata kunci *tidak lolos lagi* | Keramaian mal, *bip* gerbang |
| **akhir** | 75,0–77,5 | A | Tahan di pintu mal, cahaya sedikit meredup | Diam | Teks akhir **"Bukan curiga. Berjaga."** | Suasana mal memudar ke hening |

Kamera mengikuti kaidah `gaya-visual.md`: lebar → sedang → dekat, ukuran atau sudut berubah di setiap potongan, ±1/3 shot dekat (8 dari 24). Ganti tempat: A → (kilat) → A → B → C → C′ → A → D → A; tidak ada A→B→A dalam <5 dtk (2a kilat abstrak, bukan tempat). Setiap ganti tempat/waktu terbaca lewat narasi (Bali, Jakarta) atau label tag.

## Catatan fakta & sensitivitas
- Kuta: dua lokasi ledakan disederhanakan jadi satu bar fiktif di Jalan Legian (narasi: "bom meledak di jalan Kuta"); tanpa nama Sari Club/Paddy's, tanpa rompi/van, tanpa konsulat (klaim 3–4).
- Hotel 2003 & 2009 dibuat fiktif tanpa merek. Nama JW Marriott hanya di narasi (klaim 5–6). Mobil 2003 = minibus kotak generik, karena klaim 5 menyebut Toyota Kijang tapi merek tidak ditampilkan.
- 4c (mobil diperiksa sebelum 2003) sesuai CNN 5 Agu 2003 "Cars were checked before they came in" (klaim 6); 4d menggambarkan "lobi very vulnerable" (klaim 6, 11).
- 5a–5b sesuai Time 2009: mobil tak boleh ke lobi, tamu turun dekat jalan, berjalan lewat detektor (klaim 18). 5c = mal ikut memeriksa (klaim 17, 23).
- 6b: bahan lewat pintu karyawan oleh pemasok bunga (klaim 9, Gunaratna); ditampilkan sebagai kardus bunga biasa, tanpa isi bom.
- 6c: narasi tidak menyebut ledakan 2009; visualnya dramatisasi atas arahan pemilik, sesuai fakta (restoran Ritz-Carlton/JW Lounge meledak 07.47–07.57, klaim 8). Tanpa orang di restoran saat kilat.
- 7b: X-ray berwarna palsu mengikuti konvensi Short 001.
- Tanpa tubuh, darah, luka, atau orang terbakar di semua shot ledakan; orang hanya siluet berlari dari jauh (3c) atau tidak ada (4f, 6c).
- Teks akhir "Bukan curiga. Berjaga." menggemakan penutup narasi (usulan; pemilik boleh mengganti).

## Urutan pengerjaan
1. ~~Pemilik meninjau storyboard ini.~~ Disetujui 2026-11-14: ledakan 2009 (6c) dipertahankan, teks akhir "Bukan curiga. Berjaga." dipakai, efek dan kualitas render **standar biasa** (tidak diringankan walau render di GPU lokal).
2. Bangun set A, B, C/C′, D dan tokoh, lalu render 1 gambar diam per set di **GPU lokal** untuk ditinjau. — selesai 2026-11-14: `3d/adegan_satpam.py` + `set_A…D.py`, `pustaka.py` (properti + `ledakan()`, `api_sisa()`, `asap_terus()`), `tekstur.py`; lembar tinjau `review/set-3d-tinjau.jpg` (s64, 1080×1920, GPU lokal ±5–10 dtk/gambar). Menunggu tinjauan pemilik.
3. ~~Animasi + efek ledakan semua shot, QA per shot (`lembar_qa.py`), lalu render penuh.~~ Selesai 2026-11-15: render produksi di **GPU Colab G4** (pemilik 2026-11-15: "render di GPU Colab dan dicatat CU-nya"; CU di `render-colab.md`), QA per shot di `qa.md` (1b dan 7a dirender ulang).
4. Rakit dengan narasi, teks stabilo, label tag, SFX/suasana (J-cut, tanpa ducking), `kenyaringan.py`, `qa_render.py`, `qa_teks.py`, lalu pemilik meninjau.
