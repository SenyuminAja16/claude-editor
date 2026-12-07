# Storyboard — Short 007 "Kok Cuma Tiga Angka?" (naskah v1)

9:16 · 1080×1920 · 24 fps · narasi 135,5 dtk + akhir 2 dtk = **137,5 dtk (±3.300 frame)**.
Waktu per kalimat dari `audio/narasi/timing.json` (Finn eleven_v4, nada `[calm, curious storytelling]`, jeda kalimat 0,6 dtk).
Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX penuh tanpa ducking, J-cut 0,3 dtk di setiap ganti tempat).
Teks layar = teks stabilo ikut kata narasi (gaya Short 001–006), kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Zona aman HP panjang: wajah, layar HP, label, dan tag ≥100 px dari sisi kiri/kanan (tag `left` ≥110 px); `POTRET_LEBAR = 1.10` (jangan salin baris kunci 1.0). Tepi bingkai terisi (rak, dinding, rumah, tiang, orang lewat), tidak kosong.
Render: GPU Colab G4, CU dicatat (`render-colab.md`). Cek `--tabrakan` per set sebelum render apa pun.
**Pertama kali memakai patokan "Variasi latar & sudut" (pemilik 2026-11-18):** 12 latar, latar terbesar 22,9 %, maks. 3 shot berturut-turut di satu latar.

## Aturan khusus video ini (sensitivitas & fakta)
- **Kebakaran tanpa korban di layar.** Tidak ada sosok di jendela, tidak ada api yang mengenai orang, tidak ada jenazah atau tandu. Api = cahaya jingga + asap dari jendela; sesudahnya rumah berasap tipis di pagi kelabu (3e).
- **Operator bukan orang jahat** (Kantor Pos membantah keterlambatan, klaim 9): operator digambarkan sibuk dan kewalahan, bukan malas/tertidur. Yang salah sistemnya: semua lampu panggilan sama.
- **Urutan pemadam jujur:** 3c pemadam datang sementara tetangga masih menunggu; 3d sorot balik tangan (tanpa wajah) menarik tuas tiang alarm. Tidak ada gambar yang menyiratkan "andai telepon tersambung, mereka selamat".
- **Antarmuka HP generik:** layar kunci gaya Android umum dengan tombol *Panggilan darurat*, papan angka, tanpa logo merek. Call center 112 tanpa logo instansi asli (cukup "112" + peta kota fiktif).
- **Benda 1930-an generik:** telepon tiang (candlestick) & telepon piringan hitam, kios telepon merah tanpa mahkota/lambang kerajaan, papan colokan sentral, rak mesin sentral abu. Tanpa merek GPO/BT asli.
- Parlemen: ruang sidang berbangku hijau, anggota parlemen tanpa wajah tokoh nyata (bukan potret Cunningham-Reid/Tryon).

## Latar → detik total (%) → shot (patokan `shorts.md`: ≥1 latar/±15 dtk, satu latar ≤25 %, ≤3 shot berturut-turut)
| Latar | Set | Waktu & cahaya | Detik (%) | Shot |
|---|---|---|---|---|
| **A. Ruang tamu rumah Indonesia** | pakai ulang set A S006 (sofa, meja kopi, TV, kipas angin) + tekstur layar kunci baru | malam, lampu meja kuning + cahaya biru layar | 16,1 (11,7 %) | 1a, 1b · 8a, 8b |
| **B. Wimpole Street, London** | baru: deretan rumah bata Georgia 4 lantai, pagar besi, lampu gas, trotoar batu, tiang alarm kebakaran merah, mobil pemadam 1930-an | subuh kelabu berkabut, cahaya jingga dari jendela rumah dokter; 3e pagi kelabu pucat | 21,3 (15,5 %) | 2b · 3a · 3c, 3d, 3e |
| **C. Ruang tamu tetangga 1935** | baru: ruang depan bertapet, jendela tinggi bertirai ke arah jalan, meja kecil + telepon tiang, kursi berlengan, perapian, rak buku | gelap subuh, lampu meja redup + kobaran jingga dari luar jendela | 6,5 (4,7 %) | 3b |
| **D. Sentral telepon Welbeck** | baru: aula panjang, deretan papan colokan kayu dengan ratusan lampu kecil, operator berkepala-set di kursi tinggi, kabel colokan, jam dinding besar; **versi 1937**: satu meja khusus dengan lampu merah besar + klakson di atasnya | 1935: lampu lampu kerja hijau, pagi buta. 1937: siang, sama ruangnya, meja khusus disorot. 6d: malam, sepi | 31,5 (22,9 %) | 2c · 4a, 4b, 4c · 5d, 5e, 5f · 6d |
| **E. Ruang sidang parlemen** | baru: bangku kulit hijau bertingkat, panel kayu gelap, meja tengah dengan kotak dokumen, kursi ketua di ujung | siang, cahaya jendela tinggi kekuningan | 6,3 (4,6 %) | 5a |
| **F. Jalan London 1937 + kios telepon** | baru: sudut jalan cerah, kios telepon merah, toko berkanopi, sepeda, bus tingkat lewat di kejauhan; interior kios (5c) | siang cerah musim panas | 9,1 (6,6 %) | 5b, 5c |
| **G. Ruang mesin sentral** | baru: lorong panjang di antara rak logam abu berisi deretan pemilih (selector) yang bergerak & berkedip, kabel berkas | redup dingin, lampu kecil kuning di rak | 6,8 (4,9 %) | 6a |
| **H. Meja telepon piringan (dekat)** | baru, kecil: meja kayu, telepon piringan hitam, buku telepon, lampu meja; kabel keluar ke dinding | 6b: hangat terang. 6e: gelap berasap tipis, hanya cahaya bulan dari jendela | 11,3 (8,2 %) | 6b · 6e |
| **I. Jalan London malam berangin** | baru, kecil: tiang telepon kayu dengan banyak kabel udara, atap rumah, cerobong, pohon bergoyang | malam biru angin kencang, daun beterbangan | 4,9 (3,6 %) | 6c |
| **J. Meja diorama globe** | pakai ulang globe set C S006 (meja kayu gelap, lampu meja) + label kertas 999/112 | studio redup hangat | 11,5 (8,3 %) | 2a · 7a, 7b |
| **K. Call center 112 Indonesia** | baru: ruangan kantor pemda, deretan meja petugas berkepala-set, monitor peta kota fiktif, dinding layar besar "112", dispenser air, tanaman | siang, lampu neon putih + layar biru | 5,8 (4,2 %) | 7c |
| **L. Jalan kota Indonesia** | pakai ulang set D S006 (jalan kampung, rumah genteng, warung, tiang listrik) tanpa kerumunan, + angkot, pejalan kaki, gerobak | sore jingga | 6,5 (4,7 %) | 7d |
| **Total** | 12 latar (9 baru, 3 pakai ulang) | | **137,5** | 30 shot |

Urutan latar: A → J → B → D → B → C → B → D → E → F → D → G → H → I → D → H → J → K → L → A. Tidak ada bolak-balik A→B→A < 5 dtk.

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kamu** (penonton Indonesia) | Tokoh "Kamu" Short 001–006 (±25 th, kaos/hoodie rumah abu-hijau, kulit sawo matang) | Set A. Heran → mengerti |
| **Tetangga 1935** | Pria ±40 th, piyama bergaris + jubah tidur, kumis tipis, rambut kusut bangun tidur | Set C, 3c (di jendela dari luar). Tanpa nama (nama tak terverifikasi, klaim 8) |
| **Operator sentral** | 6–8 perempuan dan laki-laki muda, kemeja/blus 1930-an, kepala-set hitam | Set D. Sibuk, tangan cepat; tidak pernah malas |
| **Petugas pemadam 1930-an** | Helm logam, jaket gelap, berdiri di samping mobil, dari sedang/jauh | 3c |
| **Anggota parlemen** | 8–10 pria berjas gelap 1930-an di bangku hijau; satu berdiri membaca kertas | 5a. Generik, bukan potret tokoh nyata |
| **Warga London 1937** | Pejalan kaki bertopi, perempuan bergaun, anak dengan sepeda | 5b |
| **Petugas 112** | 3–4 petugas berkepala-set, seragam kemeja biru muda | 7c |
| **Warga Indonesia** | Pejalan kaki, pedagang gerobak, sopir angkot | 7d |

## Daftar shot
Sudut ditulis ukuran / ketinggian / arah; tiap shot berganti ≥2 dari ketiganya dibanding shot sebelumnya di latar yang sama.
| # | Waktu (dtk) | Latar | Visual & akting | Kamera (ukuran / tinggi / arah, lensa, gerak) | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–2,4 | A | Ruang tamu malam: Kamu di sofa menekan tombol samping HP, layar kunci menyala di wajahnya; ia melirik ke tombol *Panggilan darurat* | sedang / sejajar / samping depan, 40 mm, dorong pelan | Frasa *kok cuma tiga angka?* sejak frame pertama | Kipas angin, TV pelan, klik tombol HP |
| **1b** | 2,4–4,9 | A | Layar HP (tekstur): papan angka darurat, jempol mengetik **1 1 2**; panel kecil di atas menampilkan kontak "Ibu" dengan nomor panjang 0812-xxxx-xxxx | dekat / atas / dari atas bahu, 50 mm | — | Ketukan papan angka |
| **2a** | 4,9–7,4 | J | Globe di meja diorama berputar dari Indonesia ke Inggris; lampu meja menyorot London | sedang / atas miring / depan, 40 mm, mengitari | **Label tag:** "LONDON · 1935" | J-cut: studio sunyi, globe berderit |
| **2b** | 7,4–9,4 | B | Wimpole Street subuh: deretan rumah bata berkabut, lampu gas masih menyala, jalan kosong | lebar / rendah / sepanjang jalan, 24 mm, diam | — | J-cut: burung pagi jauh, kabut, derit papan nama |
| **2c** | 9,4–12,8 | D | Papan colokan sentral: satu lampu kecil berkedip di antara puluhan lampu lain yang menyala sama; tangan operator sedang mencolok kabel lain | dekat / sejajar / samping, 50 mm, geser pelan | Kata kunci *tak kunjung dijawab* | J-cut: dengung sentral, bel kecil bertumpuk, colokan |
| **3a** | 12,8–18,0 | B | Rumah dokter dari seberang: asap keluar dari jendela lantai bawah, cahaya jingga berkedip di dalam; seorang tukang susu dengan gerobak berhenti (dari jauh, membelakangi) | lebar → sedang / sejajar / depan agak serong, 28 mm, dorong pelan | **Label tag:** "WIMPOLE STREET, LONDON · MINGGU 10 NOV 1935" | Api berderak teredam, kaca retak kecil, kabut |
| **3b** | 18,0–24,5 | C | Ruang tamu tetangga: pria berpiyama bergegas ke meja, mengangkat telepon tiang, memutar engkol/menekan gagang; menunggu; kobaran jingga di luar jendela di belakangnya. Akhir shot: wajahnya tegang, gagang tetap di telinga | sedang / sejajar / samping depan, 40 mm, dorong pelan ke wajah | Kata kunci *menelepon minta tolong*, *beberapa menit* | J-cut: jam dinding berdetak, nada sambung kosong, api jauh |
| **3c** | 24,5–28,6 | B | Mobil pemadam merah 1930-an berbelok masuk jalan, lonceng berdentang; di jendela rumah seberang, siluet tetangga masih memegang telepon | lebar / rendah / dari ujung jalan, 24 mm, geser mengikuti mobil | Kata kunci *mobil pemadam* | J-cut: lonceng pemadam, mesin tua, ban di batu |
| **3d** | 28,6–32,6 | B | **Sorot balik:** tiang alarm kebakaran merah di trotoar, tangan (tanpa wajah) memecah kaca kecil dan menarik tuas; warna sedikit pudar | dekat / sejajar / samping, 50 mm, diam | Kata kunci *alarm kebakaran* | Kaca kecil pecah, tuas *klak*, bel jauh |
| **3e** | 32,6–38,5 | B | Pagi kelabu: rumah dokter dari jauh, asap tipis keluar dari jendela lantai atas yang gelap; mobil pemadam diam di depan, selang di trotoar basah. Akhir shot: **hening satu detik** | lebar / tinggi / dari jendela rumah seberang (bingkai jendela di depan), 35 mm, mundur sangat pelan | Kata kunci *terjebak di lantai atas* | Air menetes, api padam mendesis → **hening 1 dtk** |
| **4a** | 38,5–44,9 | D | Aula sentral dari atas: deretan operator berkepala-set di papan colokan panjang, lampu-lampu kecil menyala di mana-mana | lebar / tinggi / dari atas belakang, 24 mm, geser menyusuri deretan | **Label tag:** "SENTRAL TELEPON · LONDON 1935" · kata kunci *meja operator yang sama* | J-cut: dengung, puluhan bel kecil, colokan |
| **4b** | 44,9–50,5 | D | Satu operator dari depan: tangan cepat mencolok-cabut, tiga lampu menyala bersamaan di depannya; ia menoleh dari satu ke yang lain | sedang / sejajar / depan, 40 mm, diam dengan getar halus | Kata kunci *semuanya antre* | Colokan bertubi-tubi, bel |
| **4c** | 50,5–53,8 | D | Dekat: deretan lampu kecil putih yang **sama persis**; jari operator ragu di antara dua colokan | dekat / rendah / samping, 55 mm, fokus pindah dari lampu ke jari | Kata kunci *tidak bisa tahu* | Bel bertumpuk lalu meredam |
| **5a** | 53,8–60,2 | E | Ruang sidang: anggota parlemen berdiri membaca pertanyaan dari kertas; bangku lain menoleh; di meja tengah, seorang menteri mencatat | lebar → sedang / sejajar / dari bangku seberang, 28 mm, dorong pelan | **Label tag:** "PARLEMEN INGGRIS · DES 1935" · kata kunci *parlemen*, *semua panggilan darurat* | J-cut: gumam ruang sidang, kertas, "hear, hear" pelan |
| **5b** | 60,2–66,9 | F | Sudut jalan London cerah: kios telepon merah, poster kecil di kaca (angka **999** besar, tanpa teks lain), pejalan kaki lewat, bus tingkat jauh | lebar / rendah / depan agak serong, 28 mm, dorong pelan ke kios | **Label tag:** "LONDON · 30 JUN 1937" · kartu besar **999** muncul di atas | J-cut: lalu lintas 1930-an, bel sepeda, burung |
| **5c** | 66,9–69,3 | F | Di dalam kios: jari memutar piringan 9… 9… 9 | dekat / atas / dari atas bahu, 50 mm | Kata kunci *pertama di dunia* | Putaran piringan *trrrrk* ×3 |
| **5d** | 69,3–73,5 | D | Sentral 1937 (siang): meja khusus di ujung aula; lampu merah besar di atasnya menyala | sedang / rendah / depan, 35 mm, dorong pelan | Kata kunci *lampu merah* | J-cut: dengung siang, *tiing* lampu |
| **5e** | 73,5–75,1 | D | Dekat: klakson logam di atas meja bergetar, lampu merah berkedip | dekat / sejajar / samping, 55 mm | Kata kunci *klakson* | **Klakson** pendek (keras, tanpa ducking) |
| **5f** | 75,1–77,4 | D | Operator di meja khusus langsung berputar dan mencolok kabel ke lampu merah, antrean lampu putih di papan sebelah dibiarkan | sedang / tinggi / dari belakang operator, 35 mm | Kata kunci *langsung didahulukan* | Colokan tegas, klakson berhenti |
| **6a** | 77,4–84,2 | G | Lorong ruang mesin sentral: rak abu berisi deretan pemilih yang naik-berputar; tiga deret pemilih berurutan menyala kuning satu-satu (1, 2, 3) | lebar / sejajar / sepanjang lorong, 24 mm, dorong pelan menyusuri | **Label tag:** "RUANG MESIN SENTRAL" · kata kunci *tiga angka* | J-cut: ratusan *klik-klak* mekanis, dengung |
| **6b** | 84,2–91,3 | H | Meja telepon terang: jari memutar piringan ke **1**, lepas; satu denyut cahaya kuning "klik" berjalan dari telepon, sepanjang kabel ke dinding | dekat → sedang / atas / samping, 50 mm, mundur pelan mengikuti kabel | Kata kunci *satu bunyi klik* | J-cut: jam meja, satu **klik** jelas |
| **6c** | 91,3–96,2 | I | Malam berangin: dua kabel udara di tiang bergoyang dan bersenggolan; denyut "klik" yang sama muncul **tiga kali** dan melesat ke arah kota | sedang / rendah / dari bawah tiang ke atas, 35 mm, getar angin | Kata kunci *klik yang sama* | J-cut: angin kencang, kabel berdengung, **klik ×3** |
| **6d** | 96,2–100,9 | D | Sentral malam yang sepi: lampu merah meja khusus menyala, operator malam mengangkat kepala, mencolok, mendengarkan… tidak ada siapa-siapa | sedang / sejajar / samping depan, 40 mm, dorong pelan ke wajah | Kata kunci *angin saja* | Klakson pendek, lalu desis saluran kosong |
| **6e** | 100,9–105,0 | H | Meja yang sama dalam gelap berasap tipis, hanya cahaya bulan: jari meraba piringan, berhenti satu lubang dari penahan, memutar | dekat / rendah / depan, 55 mm, diam | Kata kunci *diraba dalam gelap* | J-cut: sunyi, napas, piringan *trrrrk* |
| **7a** | 105,0–111,3 | J | Globe: label kertas **999** berdiri di Inggris, lalu menyala juga di Malaysia dan Singapura saat globe berputar | sedang / atas / depan, 40 mm, mengitari | Kata kunci *Malaysia*, *Singapura* | J-cut: studio, globe berderit, *tuk* label |
| **7b** | 111,3–114,0 | J | Globe berputar ke Eropa: label **112** menyala di banyak negara | dekat / sejajar / samping, 50 mm | Kata kunci *112* | *tuk tuk tuk* label |
| **7c** | 114,0–119,8 | K | Call center 112: petugas berkepala-set menerima panggilan, layar dinding besar "112", peta kota fiktif dengan titik kejadian | lebar → sedang / sejajar / depan agak serong, 28 mm, geser pelan | **Label tag:** "INDONESIA · 2016" · kata kunci *gratis, tanpa pulsa* | J-cut: AC, dering telepon kantor, ketikan |
| **7d** | 119,8–126,3 | L | Jalan kota sore: angkot lewat, pejalan kaki, pedagang gerobak; seorang pemuda membuka layar kunci HP, melihat tombol darurat, lalu memasukkan HP ke saku (tidak menelepon) | lebar / sejajar / seberang jalan, 28 mm, dorong pelan | Kata kunci *benar-benar darurat* | J-cut: motor, klakson angkot jauh, gerobak |
| **8a** | 126,3–133,1 | A | Ruang tamu: Kamu menatap layar kunci, jempolnya di atas tombol *Panggilan darurat*, lalu menutup papan angka; mengangguk kecil | sedang / sejajar / depan setinggi dada, 45 mm, dorong pelan | Kata kunci *didahulukan* | J-cut: kipas angin, TV pelan |
| **8b** | 133,1–137,5 | A | Layar HP POV: tiga angka **112** di layar kunci, tombol *Panggilan darurat* bersinar; tahan | dekat / atas / POV, 60 mm, diam | Kata kunci *tidak pernah lagi ikut antre*; teks akhir (lihat bawah) | Kipas angin memudar |

Kamera: lebar 11 · sedang 11 · dekat 8 dari 30 shot. Shot >4 dtk punya gerak kamera.
Setiap ganti tempat/waktu terbaca lewat narasi ("di London", "parlemen Inggris", "Malaysia dan Singapura", "Indonesia") atau label tag.

## Teks akhir (pilih satu)
1. **"Darurat? 112. Gratis, tanpa pulsa."**
2. **"Tiga angka = didahulukan."**
3. **"112: hanya untuk darurat."**

## Catatan fakta
- 1a–1b, 8: tombol panggilan darurat di layar kunci (klaim 4), 112 (klaim 1).
- 2c, 4a–4c: semua panggilan lewat operator, tak ada tanda darurat (klaim 10, 11); "lampu sama persis" = kiasan visual dari klaim 10.
- 3a: 27 Wimpole Street, rumah & tempat praktik dokter, Minggu 10 Nov 1935 (klaim 5); asap dari lantai bawah/atas (klaim 24); tukang susu yang melihat asap (klaim 24, laporan 1935) = figuran dari jauh.
- 3b: tetangga di seberang menelepon, beberapa menit tak dijawab (klaim 7). Bentuk telepon (tiang) = ilustrasi zaman.
- 3c–3d: pemadam tiba lewat tiang alarm kebakaran (klaim 9; Hansard: "fire alarm post").
- 3e: lima perempuan terjebak di lantai atas (klaim 24); tanpa sosok.
- 5a: pertanyaan Kapten Cunningham-Reid & jawaban Mayor Tryon, 9 Des 1935 (klaim 7, 14) — tokoh generik.
- 5b–5c: 999 diluncurkan 30 Jun 1937; gratis dari telepon umum (klaim 15, 17).
- 5d–5f: lampu + bunyi di meja operator; versi rinci lampu merah besar + klakson (klaim 16).
- 6a: harus tiga angka supaya bekerja di London (klaim 17); rak pemilih = ilustrasi sistem otomatis 1930-an.
- 6b–6d: 111 ditolak karena kabel yang bersentuhan bisa membuat denyut seperti memutar angka (klaim 18).
- 6e: 9 satu lubang dari penahan, mudah diraba dalam gelap/asap — "kebetulan" (klaim 18).
- 7a–7b: 999 di Malaysia/Singapura (klaim 20), 112 Eropa 1991 (klaim 21). 7c: Indonesia 112 sejak 2016, gratis tanpa pulsa (klaim 1, 2, 22). 7d: hanya untuk darurat (klaim 15, 23).
