# Storyboard — Short 006 "Kok Diteruskan Berkali-kali?" (naskah v1)

9:16 · 1080×1920 · 24 fps · narasi 108,8 dtk + akhir 2 dtk = **110,8 dtk (±2.659 frame)**.
Waktu per kalimat dari `audio/narasi/timing.json` (Finn eleven_v4, nada `[calm, serious storytelling]`, jeda kalimat 0,6 dtk).
Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX penuh tanpa ducking, J-cut 0,3 dtk di setiap ganti tempat).
Teks layar = teks stabilo ikut kata narasi (gaya Short 001–005), kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Zona aman HP panjang: wajah, layar HP, label, dan tag ≥100 px dari sisi kiri/kanan; `POTRET_LEBAR = 1.10` (jangan salin baris kunci 1.0 dari umum.py S005). Tepi bingkai harus terisi (rak, dinding, kios, pohon), tidak kosong.
Render: GPU Colab G4, CU dicatat (`render-colab.md`). Cek `--tabrakan` per set sebelum render apa pun.

## Aturan khusus video ini (sensitivitas)
- **Tanpa kekerasan apa pun di layar.** Tidak ada pukulan, tidak ada kerumunan yang mengepung, tidak ada darah, jenazah, senjata, atau wajah korban. 3d dipotong **sebelum** warga sampai ke para pendatang; akibatnya hanya disiratkan lewat pasar yang kosong dan satu tas tergeletak (3e). Kendal (7c) hanya kerumunan dari jauh, dipotong sebelum ada apa pun.
- **Orang India tidak dikarikaturkan.** Warga desa biasa: kemeja, kurta, sari sederhana, motor, kios sayur, rumah bata berplester. Tanpa simbol agama mencolok, tanpa stereotip (ular, sapi di tengah jalan, dsb.). Ceritanya tentang **pesan**, bukan tentang bangsanya.
- **Isi hoaks tidak bisa dibaca.** Layar HP warga India hanya menampilkan gelembung dengan ikon tanda seru + siluet anak + garis-garis abu (tanpa teks Hindi/Marathi palsu). Di HP Kamu, isi pesan = garis-garis abu; satu-satunya tulisan yang terbaca adalah label UI "Diteruskan berkali-kali" + ikon panah dobel.
- **Antarmuka chat dibuat semirip mungkin dengan WhatsApp asli (pemilik 2026-11-18: "dibuat persis agar familiar"):** ikon panah dobel "Sering diteruskan" (dua panah kanan melengkung bertumpuk, abu-abu) + label miring abu *Diteruskan berkali-kali* di atas isi gelembung, gelembung putih/hijau muda, latar krem bermotif, kepala grup hijau tua, jam + centang biru. Nama grup fiktif "Keluarga Besar", isi pesan garis-garis abu. Nada notifikasi tetap generik (bukan suara asli).
- Kendal: tanpa nama, tanpa menyebut kondisi korban.

## Set
| Set | Isi | Cahaya | Shot |
|---|---|---|---|
| **A. Ruang tamu rumah Indonesia (malam, hari ini)** | Sofa kain, meja kopi kayu dengan gelas teh dan toples kue, karpet, TV tabung datar menyala pelan, rak dengan foto keluarga dan tanaman, jam dinding, kipas angin berdiri, jendela bergorden. **HP** di tangan Kamu: layar = tekstur PNG buatan skrip (PIL): grup "Keluarga Besar", gelembung abu-garis, satu gelembung dengan ikon panah dobel + label *Diteruskan berkali-kali*; layar "teruskan ke…" dengan daftar chat dan centang (6a); tombol teruskan (8b). | Malam hangat: lampu meja kuning + cahaya biru layar HP di wajah | 1a, 1b, 6a, 6b, 8a, 8b, 8c, akhir |
| **B. Pasar mingguan desa, Maharashtra (siang, 1 Jul 2018)** | Jalan tanah, kios bambu beratap terpal dengan sayur, kelapa, karung beras; rumah bata berplester krem/biru; motor dan sepeda; pohon nimba; balai desa kecil di ujung jalan. Warga 6–8 orang (beragam umur), beberapa memegang HP. Versi kosong (3e): kios tertutup terpal, jalan sepi, **satu tas kain** tergeletak di tanah. | 3a–3d: siang terik keemasan, debu tipis. 3e: sore mendung pucat, sunyi | 3a, 3b, 3c, 3d, 3e |
| **C. Meja diorama (studio)** | Meja kayu gelap + lampu meja hangat (gaya Short 001–005). Isi berganti per shot: **globe kecil** (2a, 5c, 7b); **peta India dari kertas** dengan HP miniatur yang menyala (2b, 3f); **HP miniatur + benang bercahaya** yang bercabang (4a, 5a, 5b, 5e, 7a); **gelembung chat dari kertas/kartu** besar dengan ikon panah yang bisa berganti (4b, 5d, 7a); **corong** dengan tumpukan gelembung kertas yang keluar satu per satu, tembok bata mini (6c). Label kertas kecil untuk angka "20", "5", "1". | Studio redup, lampu meja hangat; benang bercahaya kuning-hijau | 2a, 2b, 3f, 4a, 4b, 5a, 5b, 5c, 5d, 5e, 6c, 7a, 7b |
| **D. Jalan kampung, Kendal (sore, Nov 2018)** | Jalan kampung beraspal retak, rumah genteng, pagar tanaman, tiang listrik, warung kecil, motor parkir. Kerumunan 8–10 warga di kejauhan (siluet), tidak jelas apa yang dikerumuni. | Sore jingga redup | 7c |

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kamu** (penonton Indonesia) | Tokoh "Kamu" Short 001–005 (±25 th, kaos/hoodie rumah abu-hijau, celana pendek, kulit sawo matang) | Set A. Santai → heran → ragu → menahan diri |
| **Warga pasar** | 6–8 orang desa India: kemeja/kurta, sari sederhana, topi, satu pedagang sayur, satu ibu dengan keranjang, dua pemuda dengan motor | 3a–3d. Sibuk berdagang → menunduk ke HP → menoleh curiga (tidak serempak) |
| **Lima pendatang** | Laki-laki berpakaian sederhana, membawa tas kain, dari jauh saja | 3d. Hanya siluet sedang/jauh, berjalan ke pasar; tanpa wajah close-up |
| **Warga Kendal** | Siluet kerumunan dari jauh | 7c |

## Daftar shot
| # | Waktu (dtk) | Set | Visual & akting | Kamera | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–3,0 | A | Ruang tamu malam: Kamu bersandar di sofa, HP berbunyi pelan; Kamu mengangkat HP, wajah tersorot layar | Sedang, 40 mm, dari samping depan, dorong pelan | Frasa *kok diteruskan berkali-kali?* sejak frame pertama | Kipas angin, TV pelan, bunyi notifikasi generik |
| **1b** | 3,0–5,7 | A | Layar HP (tekstur): grup "Keluarga Besar", gelembung dengan **ikon panah dobel + "Diteruskan berkali-kali"**; jempol Kamu berhenti di atasnya | Dekat, 50 mm, dari atas bahu Kamu | — | Gulir layar, ketukan jempol |
| **2a** | 5,7–8,8 | C | Globe kecil di meja diorama berputar dari Indonesia ke India, lampu meja menyorot India | Sedang, 40 mm, dari atas miring | **Label tag:** "INDIA · 2018" | J-cut: studio sunyi, globe berderit pelan |
| **2b** | 8,8–12,5 | C | Peta India kertas: HP-HP miniatur di atasnya menyala satu per satu dari satu titik, menyebar seperti titik api | Lebar → sedang, 35 mm, dorong pelan | Kata kunci *pesan palsu*, *penculik anak* | Ping kecil bertumpuk makin rapat |
| **3a** | 12,5–16,8 | B | Kios sayur di pasar desa, **POV pedagang**: tangannya memegang HP; layar = gelembung dengan ikon tanda seru + siluet (teks tak terbaca) | Dekat, 46 mm, POV pedagang, dorong pelan | **Label tag:** "DESA DI INDIA · 2018" | J-cut: pasar ramai, tawar-menawar, motor lewat |
| **3b** | 16,8–19,4 | B | Lebar pasar: 4–5 warga di kios berbeda menunduk ke HP masing-masing, layar sama menyala satu per satu | Lebar, 28 mm, geser pelan | Kata kunci *grup ke grup* | Ping HP bertumpuk dari berbagai arah |
| **3c** | 19,4–22,9 | B | Warga mengangkat kepala dan menoleh pelan (tidak serempak, mata dulu lalu kepala) ke ujung jalan; obrolan berhenti | Sedang, 35 mm, dari belakang kelompok warga | Kata kunci *orang asing* | Pasar meredam, bisik-bisik |
| **3d** | 22,9–30,0 | B | Dari kejauhan: lima pendatang membawa tas kain berjalan ke arah pasar; beberapa warga berdiri dari kios dan mulai berjalan ke arah mereka. **Potong sebelum mereka bertemu** (sekitar kata "dipukuli") | Lebar, 24 mm, dari belakang warga, diam | **Label tag:** "MAHARASHTRA · 1 JUL 2018" | Langkah di tanah, angin berdebu; suara pasar hilang |
| **3e** | 30,0–31,8 | B | Pasar yang sama, sore mendung, kosong: kios tertutup terpal, satu tas kain tergeletak di jalan tanah | Sedang, 35 mm, diam | Kata kunci *bukan penculik* | Angin pelan, terpal berkibar |
| **3f** | 31,8–36,5 | C | Peta India kertas: HP-HP miniatur yang tadi menyala kini meredup; titik merah kecil menyala pelan di beberapa tempat. Akhir shot: **hening satu detik** | Lebar, 28 mm, mundur pelan | Kata kunci *puluhan orang* | Studio sunyi → **hening 1 dtk** |
| **4a** | 36,5–41,4 | C | Satu HP miniatur di tengah meja; benang bercahaya melesat ke 20 HP sekaligus (label kertas "20"), lalu tiap HP bercabang lagi, meja penuh benang dalam 2 dtk | Dari atas, 28 mm, mundur cepat lalu berhenti | Kata kunci *dua puluh chat sekaligus* | *Tsss* benang, ping bertumpuk |
| **4b** | 41,4–47,6 | C | Gelembung chat kertas besar **tanpa tanda apa pun** berdiri di meja; di belakangnya, buram, deret bayangan orang tanpa wajah sampai jauh | Dekat → sedang, 45 mm, fokus pindah dari gelembung ke bayangan | Kata kunci *entah siapa* | Dengung lampu, sunyi |
| **5a** | 47,6–51,5 | C | Benang dari satu HP: dari 20, 15 benang meredup dan tergulung kembali; tinggal 5 | Dari atas, 35 mm, diam | **Label tag:** "JUL 2018" | *Klik* tiap benang tergulung |
| **5b** | 51,5–55,7 | C | Dekat HP miniatur dengan label kertas "5"; di belakangnya peta India buram | Dekat, 50 mm, dorong pelan | Kata kunci *lima chat* | Ketukan pelan |
| **5c** | 55,7–60,8 | C | Globe: lampu kecil "5" menyala di banyak negara; berputar dan berhenti di Indonesia yang ikut menyala | Sedang, 40 mm, mengitari pelan | **Label tag:** "JAN 2019" | Globe berderit, ping kecil |
| **5d** | 60,8–65,6 | C | Gelembung kertas besar: ikon panah tunggal dibalik (kartu putar) jadi **panah dobel**, label "Diteruskan berkali-kali" | Dekat, 50 mm | **Label tag:** "2019" | Kartu dibalik |
| **5e** | 65,6–72,2 | C | Dari gelembung berpanah dobel, benang yang tersisa tinggal **satu**; di sudut meja, kalender kertas "2020" dan masker kain terlipat | Sedang, 40 mm, dari samping | **Label tag:** "APR 2020 · COVID-19"; kata kunci *satu chat* | *Klik* benang, detak jam meja |
| **6a** | 72,2–76,3 | A | Layar HP "teruskan ke…": jempol Kamu memilih satu chat, kirim; memilih satu lagi, kirim | Dekat, 50 mm, dari atas bahu | Kata kunci *satu per satu* | Ketukan jempol, *swoosh* kirim (generik) |
| **6b** | 76,3–79,1 | A | Kamu mengangkat alis, mengangguk kecil ("oh, pantas") | Sedang, 45 mm, depan setinggi dada | Kata kunci *jarang terasa* | Kipas angin |
| **6c** | 79,1–82,0 | C | **Corong** (pemilik 2026-11-18, ganti polisi tidur): tumpukan gelembung kertas dituang sekaligus ke corong kaca/seng di atas meja; dari ujung bawah keluar **satu per satu**, terus mengalir tapi pelan. (Opsional di awal shot: tembok bata mini disingkirkan tangan, lalu corong.) | Sedang, 40 mm, dari samping, sedikit dari bawah | Kata kunci *bukan tembok*, *rem* | J-cut: studio, kertas berdesir masuk corong, *tuk… tuk…* gelembung jatuh satu per satu |
| **7a** | 82,0–88,3 | C | Gelembung berpanah dobel besar di depan; di belakangnya antrean panjang HP miniatur berjajar mundur jauh ke gelap, benang menyambung dari HP ke HP | Dekat → mundur pelan, 35 mm | Kata kunci *banyak tangan* | Ping makin jauh dan pelan |
| **7b** | 88,3–91,8 | C | Globe berputar ke Indonesia, berhenti di Jawa | Sedang, 40 mm | Kata kunci *pernah sampai ke sini* | Globe berderit |
| **7c** | 91,8–97,1 | D | Jalan kampung sore: dari jauh, kerumunan warga berkumpul di depan warung; kamera tetap jauh lalu **potong** | Lebar, 24 mm, diam, dari ujung jalan | **Label tag:** "KENDAL, JAWA TENGAH · NOV 2018" | J-cut: azan/ayam jauh, motor lewat, riuh jauh teredam |
| **8a** | 97,1–100,2 | A | Ruang tamu: Kamu menatap HP lagi, gelembung berpanah dobel di layar | Sedang, 40 mm, dari samping depan | Kata kunci *bukan berarti penting* | J-cut: kipas angin, TV pelan |
| **8b** | 100,2–106,0 | A | Layar HP: jempol Kamu melayang di atas tombol teruskan, berhenti, mundur | Dekat, 50 mm, dari atas bahu | Kata kunci *siapa yang pertama menulisnya* | Detak jam dinding |
| **8c** | 106,0–108,8 | A | Kamu keluar dari layar "teruskan ke…" tanpa mengirim, bersandar, mengangkat kepala, senyum tipis (HP tetap di tangan) | Sedang, 38 mm, dari samping depan, dorong pelan | Kata kunci *cek dulu* | Helaan napas kecil, kipas angin |
| **akhir** | 108,8–110,8 | A | Tahan: layar HP (POV Kamu), gelembung berpanah dobel | Dekat, 60 mm, POV, diam | Teks akhir (dipilih pemilik 2026-11-18): **"Diteruskan berkali-kali? Cek dulu sebelum sebar."** — dua baris, huruf lebih kecil dari teks akhir S005 karena panjang (tetap ≥110 px dari sisi kiri/kanan) | Kipas angin memudar |

Kamera: lebar → sedang → dekat sesuai `gaya-visual.md`; dekat 8 dari 27 shot. Ganti tempat: A → C → B → C → A → C → A(lewat C) → C → D → A.
Diorama C dipakai berturut-turut di 4a–5e (±36 dtk) dengan isi dan sudut yang berganti tiap 4–6 dtk; label tag tahun menandai tiap lompatan waktu.
Setiap ganti tempat/waktu terbaca lewat narasi ("di India", "di sebuah desa di Maharashtra", "di Kendal") atau label tag.

## Catatan fakta
- 1b, 5d: label "Diteruskan berkali-kali" + ikon dua panah bertumpuk (klaim 1, 18; FAQ WhatsApp versi Indonesia).
- 2a–2b: hoaks penculik anak di WhatsApp India 2018 (klaim 5, 13).
- 3a–3d: Rainpada, distrik Dhule, Maharashtra, 1 Jul 2018; pasar mingguan; lima pendatang; desa tempat pesan soal penculik anak viral (klaim 7, 12). Gambaran pasar = ilustrasi generik, bukan rekonstruksi tempat nyata.
- 3f: puluhan korban dalam beberapa bulan (klaim 6; versi angka berbeda → titik merah tanpa jumlah).
- 4a: dulu 20 chat sekaligus (klaim 10). 4b: label "Diteruskan" baru ada Jul 2018 (klaim 11) → gelembung tanpa tanda.
- 5a–5b: Jul 2018 India 5 chat (klaim 13). 5c: Jan 2019 seluruh dunia, Indonesia ikut (klaim 14). 5d: panah dobel 2019 (klaim 15). 5e: Apr 2020, COVID, 1 chat (klaim 16).
- 6a: batas per sekali kirim, bisa diteruskan lagi satu per satu (klaim 2, 3). Corong 6c = kiasan narasi "rem" (pesan tetap lewat, pelan).
- 7c: Kendal, 1 Nov 2018, pria dikeroyok karena dikira penculik (klaim 19).
- 8b–akhir: imbauan jangan ikut menyebarkan (klaim 20).
