# Storyboard — Short 008 "Cukup Didorong" (naskah v3)

9:16 · 1080×1920 · 24 fps · narasi 130,0 dtk + akhir 2 dtk = **132,0 dtk (3.168 frame)**.
Waktu per kalimat dari `audio/narasi/timing.json` (Finn eleven_v4, nada `[tense, then calm storytelling]`, jeda antar-beat 0,4 dtk).
Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX penuh tanpa ducking, J-cut 0,3 dtk di setiap ganti tempat).
Teks layar = teks stabilo ikut kata narasi (gaya Short 001–007), kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Zona aman HP panjang: wajah, tangan, palang, label, dan tag ≥100 px dari sisi kiri/kanan (tag `left` ≥110 px); `POTRET_LEBAR = 1.10` (jangan salin baris kunci 1.0). Tepi bingkai terisi (kursi, dinding berukir, rak, orang lewat), tidak kosong.
Render: GPU Colab G4, CU dicatat (`render-colab.md`). Cek `--tabrakan` per set sebelum render apa pun.
**Short pertama Tes A "peristiwa dulu"** (`../../uji-hook.md`): frame 0 sudah bergerak (api), teks **CHICAGO · 1903** sejak frame 0, SFX di frame 0, tanpa shot pembuka tenang.

## Aturan khusus video ini (sensitivitas & fakta)
- **Tanpa korban di layar.** Tidak ada tubuh, tumpukan korban, orang terbakar, atau orang tergencet terlihat jelas. Himpitan = tangan & lengan bermantel menarik/mendorong pintu, bayangan kerumunan, pintu bergetar. Lorong sesudahnya kosong berasap (4e).
- **Anak-anak hanya dari belakang dan jauh** (3b: siluet bertopi di balkon). Tidak ada anak di dekat pintu atau api; tangan di 1b/4a = tangan orang dewasa (lengan mantel/jas 1903).
- **Petugas teater tidak digambarkan jahat/lari**: 3e petugas berusaha memadamkan; gerbang tergembok & kunci asing = benda, bukan pelaku.
- **Kunci bascule** digambarkan sebagai benda (tuas logam asing di tepi pintu); tidak ada penjelasan cara membukanya/membobolnya.
- **Prinzler & DuPont**: pria bermantel/berjas 1900-an generik, dari belakang/samping/jauh, tidak meniru wajah foto asli. Toko perkakas tanpa nama "Vonnegut" di papan (cukup "HARDWARE").
- **Mekanisme palang (5f)**: potongan transparan sederhana (palang → kait terangkat → pintu mengayun), bukan gambar teknik paten asli.
- **Indonesia**: mal, bioskop, lobi kantor fiktif tanpa logo/merek; kartu peraturan tanpa lambang negara (tipografi bersih + kutipan).
- Pintu darurat modern **selalu terbuka ke arah luar ruangan/ke tangga**, searah orang keluar (klaim 2).

## Latar → detik total (%) → shot (patokan `shorts.md`: ≥1 latar/±15 dtk, satu latar ≤25 %, ≤3 shot berturut-turut)
Dihitung `storyboard_data.py`: **13 latar, latar terbesar 20,1 %, maks. 3 shot berturut-turut.**
| Latar | Set | Waktu & cahaya | Detik (%) | Shot |
|---|---|---|---|---|
| **A. Koridor servis & tangga darurat mal Indonesia** | baru: koridor servis terang (dinding krem, lantai vinil abu, troli kebersihan, papan tanda arah, alat pemadam di dinding), pintu tangga darurat baja hijau tua bertanda *EXIT* + palang perak melintang, di baliknya tangga beton bercat kuning-hitam | siang, lampu neon putih; tangga darurat lebih redup kehijauan | 26,5 (20,1 %) | 2 · 6d · 6f · 7a, 7b |
| **B. Auditorium Teater Iroquois 1903** | baru: auditorium berlapis emas & merah, lengkung proscenium berukir, kursi beludru merah bertingkat, dua balkon, lampu gantung kristal, tirai panggung, latar panggung malam bulan | 3b–3c: lampu ruang diredupkan, panggung bercahaya biru lembut; **1a (B-api)**: tirai menyala, asap di langit-langit, cahaya jingga | 13,9 (10,5 %) | 1a · 3b, 3c |
| **C. Lorong & pintu keluar teater 1903** | baru: lorong/foyer belakang balkon berkarpet merah, deretan pintu kayu ganda berkaca kecil, sebagian ditutup gerbang besi lipat bergembok, tirai beludru menutupi satu pintu, lampu dinding gas/listrik awal | asap abu tebal, cahaya jingga berkedip dari arah auditorium; **4e (C-sesudah)**: asap tipis diam, cahaya abu-jingga redup, kosong | 25,2 (19,1 %) | 1b · 4a · 4c, 4d, 4e |
| **D. Jalan Chicago musim dingin** | pakai ulang S007 set B (deretan gedung bata, trotoar batu) → salju di atap & trotoar, fasad teater bertiang dengan lampu bohlam di kanopi, kereta kuda, trem listrik di kejauhan; **5a (D-1904)**: pintu teater dipaku papan, kanopi mati | 3a: siang mendung bersalju, lampu kanopi hangat. 5a: pagi kelabu dingin Januari | 11,7 (8,8 %) | 3a · 5a |
| **E. Meja diorama** | pakai ulang S007 set J (meja kayu gelap, lampu meja hangat) → maket lorong & pintu dari atas (4b), maket pintu potongan transparan (5f) | studio redup hangat | 8,9 (6,7 %) | 4b · 5f |
| **F. Peron stasiun Chicago 1903** | baru, kecil: peron beratap besi, lokomotif uap berasap, gerbong kayu, lampu peron, tiang jam, kopor | senja musim dingin, uap putih, lampu kuning | 3,0 (2,3 %) | 5c |
| **G. Toko perkakas Indianapolis 1903** | baru: konter kayu panjang, rak dinding penuh engsel/gembok/kunci pintu/kenop kuningan dalam laci berlabel, lampu gantung; **5e (G-belakang)**: ruang belakang toko, meja gambar miring, kertas gambar teknik, penggaris, lampu meja hijau | 5b: siang terang dari jendela etalase. 5e: malam, lampu meja hangat | 10,4 (7,9 %) | 5b · 5e |
| **H. Ruang depan rumah 1900-an** | pakai ulang S007 set C (ruang depan bertapet, jendela tinggi, kursi berlengan) tanpa telepon tiang; meja kecil dengan koran terlipat & cangkir kopi | pagi musim dingin, cahaya jendela pucat | 2,2 (1,7 %) | 5d |
| **J. Pintu SMA Indianapolis 1908** | baru, kecil: pintu ganda sekolah bata dengan palang melintang logam, tangga batu pendek, halaman, pohon gundul, ayunan | siang cerah musim semi | 6,8 (5,2 %) | 5g |
| **K. Pintu masuk mal Jakarta** | pakai ulang S002 set A (pintu masuk mal, siang) | siang cerah | 2,2 (1,7 %) | 6a |
| **L. Studio bioskop Indonesia** | baru: ruang bioskop berderet kursi merah bertingkat, layar memantulkan cahaya biru film, lampu tangga kecil, pintu keluar di sisi depan dengan lampu hijau *EXIT* dan palang | gelap, cahaya layar biru berkedip + hijau EXIT | 4,1 (3,1 %) | 6c |
| **M. Lobi gedung kantor/hotel Jakarta** | pakai ulang S002 set C′ (lobi hotel sesudah 2003) → pintu kaca darurat berpalang di sisi lobi, karyawan berseragam | siang, lampu lobi hangat; 6b: buram (latar kartu peraturan) | 7,2 (5,4 %) | 6b · 6e |
| **N. Belakang panggung & galeri atas 1903** | baru: rangka besi/kayu di atas panggung (galeri), tali-tali dan karung pasir, lampu sorot busur besar di rel, tirai kain tipis tergantung berlapis, tangga besi | gelap, sinar biru dari lampu sorot; 3e: makin jingga & berasap | 9,8 (7,4 %) | 3d, 3e |
| **Total** | 13 latar (7 baru, 5 pakai ulang, A/B/C/N inti) | | **132,0** | 28 shot |

Urutan latar: B → C → A → D → B → N → C → E → C → D → G → F → H → G → E → J → K → M → L → A → M → A. Tidak ada bolak-balik A→B→A < 5 dtk kecuali E (diorama penjelas, sengaja) dan G (toko → ruang belakang, beda ruang & waktu).

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kamu** (penonton Indonesia) | Tokoh "Kamu" Short 001–007 (±25 th, kaos/hoodie abu-hijau, kulit sawo matang) | Set A. Santai lewat koridor, mendorong palang tanpa berpikir |
| **Penonton teater 1903** | Pria berjas & topi bowler, perempuan bergaun panjang bertopi lebar berbulu, anak-anak bermantel & topi (dari belakang) | Set B, C. Generik |
| **Pemain panggung** | 8–10 penyanyi berkostum kerajaan dongeng (jubah, mahkota kertas), bernyanyi berkelompok | Set B 3c. Generik, bukan rekonstruksi pemain nyata |
| **Petugas panggung** | 2 pria berkemeja lengan digulung, rompi, topi pet | Set N 3e. Berusaha memadamkan |
| **Petugas kota 1904** | Pria bermantel panjang & topi, membawa buku catatan, memeriksa pintu | Set D 5a. Generik |
| **Carl Prinzler** | Pria ±40 th, jas gelap 1900-an, kumis, rambut tersisir; tanpa meniru foto | Set G, F, H. Dari samping/belakang/jauh |
| **Henry DuPont** | Pria ±35 th, kemeja + rompi, kacamata bundar, lengan digulung | Set G-belakang 5e. Generik |
| **Murid SMA 1908** | Anak-anak bertopi pet & rok panjang, membawa buku bertali | Set J 5g. Ceria, keluar mendorong palang |
| **Pengunjung/karyawan Indonesia** | Pengunjung mal, penonton bioskop (siluet), karyawan berkemeja/batik dengan kartu nama | Set K, L, M |

## Daftar shot
Sudut ditulis ukuran / ketinggian / arah; tiap shot berganti ≥2 dari ketiganya dibanding shot sebelumnya di latar yang sama.
| # | Waktu (dtk) | Latar | Visual & akting | Kamera (ukuran / tinggi / arah, lensa, gerak) | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–2,6 | B-api | **Frame 0 sudah bergerak:** tirai panggung terbakar dari atas ke bawah, lidah api menjilat lengkung proscenium emas, asap mengalir di langit-langit berukir; kursi-kursi merah di bawah dalam cahaya jingga, siluet penonton berdiri dari kursi (jauh, kecil) | lebar / tinggi / dari balkon atas ke panggung, 24 mm, dorong cepat ke arah api | **Teks besar putih tengah atas sejak frame 0:** "CHICAGO · 1903" | **SFX frame 0:** api menyambar *whoosh* + derak, teriakan kerumunan jauh (teredam), kursi berderit |
| **1b** | 2,6–7,45 | C | Close-up pintu kayu ganda di lorong berasap: lima-enam tangan dewasa berlengan mantel/jas menarik gagang & menekan daun pintu; pintu bergetar tapi tidak terbuka, bayangan kerumunan di dinding | dekat / sejajar / depan, 35 mm, getar kamera halus | Kata kunci *terjebak*, *tak bisa dibuka* | J-cut: gedoran kayu, gagang berderak, napas & seruan teredam, asap mendesis |
| **2** | 7,45–12,5 | A | **Potong keras ke masa kini.** Koridor servis mal terang: Kamu berjalan santai membawa minuman, tangan kanan mendorong palang perak pintu darurat hijau; pintu mengayun ke arah kamera (keluar), tangga beton kuning-hitam terlihat | sedang / sejajar / dari sisi tangga (luar pintu), 35 mm, kamera mundur pelan saat pintu membuka | **Label tag:** "MAL · SEKARANG" · kata kunci *membuka ke luar*, *cukup didorong* | J-cut: dengung AC mal, musik mal samar jauh, *klak* palang, engsel pintu berat |
| **3a** | 12,5–17,1 | D | Jalan Chicago bersalju: fasad teater bertiang dengan bohlam menyala di kanopi, kereta kuda berhenti, keluarga bermantel (anak-anak bergandeng tangan, dari belakang) masuk ke pintu depan | lebar / rendah / seberang jalan, 28 mm, dorong pelan | **Label tag:** "TEATER IROQUOIS, CHICAGO · 30 DES 1903" | J-cut: angin dingin, derap kuda, lonceng trem jauh, keramaian |
| **3b** | 17,1–21,4 | B | Auditorium dari balkon atas: kursi penuh tiga tingkat, orang berdiri berderet di lorong & belakang kursi, banyak siluet anak bertopi di barisan (dari belakang) | lebar / tinggi / dari belakang balkon, 24 mm, geser pelan menyusuri balkon | Kata kunci *penuh*, *anak-anak* | J-cut: gumam penonton ramai, kipas tangan, orkestra menyetem |
| **3c** | 21,4–28,4 | B | Panggung dari kursi depan: latar malam bulan, para pemain bernyanyi berkelompok di bawah cahaya biru lembut, penonton menatap tenang (kepala-kepala di bawah bingkai) | sedang / rendah / dari barisan depan ke panggung, 40 mm, dorong sangat pelan | Kata kunci *babak kedua*, *lampu biru* | Nyanyian paduan samar + orkestra lembut (diegetik, bukan musik latar), batuk kecil penonton |
| **3d** | 28,4–32,0 | N | Di galeri atas panggung: lampu sorot busur besar di rel berdesis, satu percikan terang jatuh ke tepi tirai kain tipis yang tergantung; nyala kecil merambat naik | dekat / tinggi / samping lampu, 50 mm, ikuti percikan jatuh | Kata kunci *lampu sorot*, *tirai kain* | J-cut: desis listrik lampu busur, *pssst* percikan, nyanyian dari bawah makin jauh |
| **3e** | 32,0–38,2 | N | Sisi panggung gelap: dua petugas memukul-mukul api dengan kain & menaburkan sesuatu dari tabung ke atas, apinya sudah di atas jangkauan, naik ke tali-tali & tirai berlapis; cahaya biru berganti jingga, asap mulai turun | sedang → lebar / rendah / dari bawah ke atas, 28 mm, mundur & mendongak | Kata kunci *terlalu tinggi* | Api membesar *woomph*, tali terbakar berderak, nyanyian berhenti mendadak, teriakan pertama |
| **4a** | 38,2–44,85 | C | Lorong pintu dari atas: deretan pintu kayu; dua pintu ditutup gerbang besi lipat bergembok, satu tertutup tirai beludru; asap abu mengalir di langit-langit, cahaya jingga berkedip dari arah auditorium | lebar / tinggi / dari atas ujung lorong, 24 mm, geser menyusuri deretan pintu | Kata kunci *banyak*, *dikunci* | J-cut: gemuruh api teredam dari balik dinding, gembok bergetar *krek krek* |
| **4b** | 44,85–49,2 | E | Maket lorong & pintu dari atas di meja diorama: panah-panah kecil (kerumunan) mendorong ke arah pintu yang engselnya membuka **ke dalam**; daun pintu terdorong menutup rapat; lalu versi kedua di sebelahnya: pintu membuka **ke luar**, panah lewat | sedang / tinggi / tegak lurus dari atas, 40 mm, diam lalu geser ke maket kedua | **Teks khusus:** *membuka ke dalam = makin rapat* | J-cut: studio sunyi, *tuk* maket kayu, pintu kecil *klik* menutup |
| **4c** | 49,2–52,7 | C | Close-up kunci logam bertuas aneh (bascule) di tepi pintu; jari-jari bersarung tangan meraba, menekan bagian yang salah; asap makin tebal di sekitar | dekat / sejajar / samping, 55 mm, fokus pindah dari kunci ke jari | Kata kunci *kunci yang belum pernah dilihat* | Logam berderak, napas tersengal, asap |
| **4d** | 52,7–56,2 | C | Lorong panjang dari ujung: dari belasan pintu, hanya dua yang terbuka dan dipenuhi cahaya terang dari luar; sisanya gelap tertutup | lebar / sejajar / sepanjang lorong, 28 mm, dorong pelan | Kata kunci *kurang dari enam* | Gemuruh api, langkah tergesa (tanpa sosok di dekat kamera) |
| **4e** | 56,2–62,9 | C-sesudah | Lorong yang sama, kosong: asap tipis diam di udara, cahaya abu-jingga redup, satu topi wanita berbulu tergeletak di karpet dekat pintu yang tertutup. Akhir shot: **hening satu detik** | sedang / rendah / dari lantai ke pintu, 35 mm, dorong sangat pelan | Kata kunci *enam ratus*, *di depan pintu* | Api padam berdesis, air menetes → **hening 1 dtk** |
| **5a** | 62,9–69,98 | D-1904 | Pagi kelabu Januari: pintu depan teater dipaku papan "CLOSED", kanopi mati; petugas kota bermantel memeriksa engsel pintu sebuah teater lain di seberang, mencatat di buku | sedang / sejajar / samping, 35 mm, geser pelan | **Label tag:** "CHICAGO · JANUARI 1904" · kata kunci *membuka ke luar*, *tidak boleh dikunci* | J-cut: angin dingin, palu memaku papan, pena di kertas |
| **5b** | 69,98–76,0 | G | Toko perkakas terang: Prinzler di balik konter kayu menata kunci & engsel kuningan; rak penuh laci berlabel di belakangnya | sedang / sejajar / depan agak serong, 40 mm, dorong pelan | **Label tag:** "INDIANAPOLIS" · kata kunci *toko perkakas*, *hampir menonton* | J-cut: lonceng pintu toko, gemerincing logam, kereta kuda di luar |
| **5c** | 76,0–79,05 | F | Peron stasiun Chicago senja (sorot balik, warna sedikit pudar): Prinzler bermantel menunjukkan tiket lalu naik ke gerbong, uap mengepul | lebar / rendah / dari ujung peron, 28 mm, diam | **Label tag:** "CHICAGO · DES 1903" · kata kunci *tiket kereta pulang* | J-cut: desis uap, peluit kereta, roda besi |
| **5d** | 79,05–81,3 | H | Ruang depan pagi: koran terlipat di meja dengan judul besar tak terbaca tentang kebakaran teater (gambar gedung terbakar di halaman depan), tangan Prinzler mengangkatnya perlahan | dekat / atas / depan, 50 mm, dorong pelan ke koran | Kata kunci *mempelajari tragedinya* | J-cut: jam dinding, kertas koran, sunyi |
| **5e** | 81,3–85,7 | G-belakang | Ruang belakang toko malam: Prinzler & DuPont membungkuk di atas meja gambar, pensil menggambar batang melintang di daun pintu; maket kecil pintu kayu di meja | sedang / tinggi / dari atas bahu, 35 mm, dorong pelan ke gambar | Kata kunci *arsitek*, *palang melintang* | J-cut: pensil menggores, lampu meja berdengung, jam berdetak |
| **5f** | 85,7–90,25 | E | Maket pintu potongan transparan di meja diorama: tangan kecil (figur) menekan palang → batang di dalam pintu menarik kait ke atas → pintu mengayun keluar; diulang sekali lebih cepat | dekat / sejajar / samping, 55 mm, diam | Kata kunci *didorong badan*, *tanpa memutar* | J-cut: studio, mekanisme *klak*, engsel kecil |
| **5g** | 90,25–97,05 | J | Pintu sekolah bata siang cerah, dilihat dari dalam lorong: murid-murid (dari belakang) berlarian ke pintu, dua anak terdepan mendorong palang logam, pintu ganda terbuka lebar ke luar ke halaman terang | lebar / agak tinggi / dari dalam lorong ke pintu, 30 mm, dorong pelan | **Kartu kecil bergantian:** "PATEN · 1908" → "DIJUAL · 1910" · kata kunci *diwajibkan* | J-cut: bel sekolah, tawa anak-anak, burung |
| **6a** | 97,05–99,3 | K | Pintu masuk mal Jakarta siang: pengunjung keluar-masuk | lebar / rendah / depan, 28 mm, dorong pelan | **Label tag:** "INDONESIA" | J-cut: keramaian mal, motor di luar |
| **6b** | 99,3–103,5 | M | Lobi buram di belakang; di depan **kartu dokumen** (HTML, bukan 3D): judul "Peraturan Menteri PU · 2008", kutipan disorot jingga *"harus membuka ke arah jalur jalan ke luar"* | latar: sedang / sejajar / depan, 35 mm, buram | **Kartu dokumen** · tag "INDONESIA · 2008" | J-cut: dengung lobi, kertas dibalik |
| **6c** | 103,5–107,6 | L | Studio bioskop gelap: deretan kursi penuh siluet penonton, layar biru berkedip; kamera berbelok ke pintu keluar di sisi depan dengan lampu hijau *EXIT* dan palang | lebar / tinggi / dari belakang ruang, 24 mm, geser ke pintu | Kata kunci *lima puluh orang*, *jalan keluar* | J-cut: suara film teredam, kursi berderit |
| **6d** | 107,6–110,3 | A-dekat | Close-up palang perak di pintu darurat mal: garis ukur tipis (grafis) menunjukkan palang membentang lebih dari separuh lebar daun pintu | dekat / sejajar / depan, 50 mm, diam | **Teks khusus:** garis ukur "≥ ½ lebar pintu" | Dengung neon |
| **6e** | 110,3–113,25 | M | Lobi gedung siang: karyawan berkemeja membawa map mendorong palang pintu kaca darurat di sisi lobi dengan pinggul, pintu terbuka keluar | sedang / sejajar / samping, 40 mm, ikut gerak | Kata kunci *tidak boleh dikunci* | J-cut: langkah sepatu, *klak* palang, angin luar |
| **6f** | 113,25–118,7 | A | Tangga darurat mal dari dalam: Kamu turun tangga, mendorong palang pintu lantai bawah dengan bahu sambil memegang minuman, pintu terbuka ke koridor terang | sedang / tinggi / dari atas tangga, 28 mm, ikuti turun | Kata kunci *mal, kantor, atau bioskop* | J-cut: gema tangga beton, langkah, *klak* |
| **7a** | 118,7–124,8 | A | Koridor servis dari sudut rendah di sisi luar pintu: pintu darurat mengayun penuh ke arah kamera, cahaya tangga masuk, Kamu lewat | sedang / rendah / depan pintu, 24 mm, diam lalu dorong pelan | Kata kunci *orang yang sedang panik* | Engsel berat, AC mal |
| **7b** | 124,8–132,0 | A | Pintu menutup perlahan sendiri; tahan pada palang perak yang kembali ke posisinya, lampu *EXIT* hijau di atas | dekat / sejajar / depan, 50 mm, diam | Kata kunci *cukup didorong*, *searah kamu lari*; teks akhir (lihat bawah) | Pintu *klak* menutup, dengung neon memudar |

Kamera: lebar 11 · sedang 10 · dekat 7 dari 28 shot. Shot >4 dtk punya gerak kamera.
Setiap ganti tempat/waktu terbaca lewat narasi ("Chicago", "di mal", "Indianapolis", "Indonesia") atau label tag.

## Teks akhir (pilih satu)
1. **"Panik? Cukup dorong."**
2. **"Pintu darurat membuka searah kamu lari."**
3. **"Dibuat untuk orang yang panik."**

## Catatan fakta
- 1a: kebakaran Teater Iroquois, Chicago, 30 Des 1903 (klaim 4). 1b: pintu yang tak bisa dibuka (klaim 6).
- 2, 6d, 6f, 7: pintu darurat membuka ke arah jalan keluar + palang ≥ ½ lebar pintu, cukup didorong, tanpa kunci (klaim 2–3).
- 3a: pertunjukan siang liburan; banyak anak-anak (klaim 5). Kereta kuda/trem = ilustrasi zaman.
- 3b: penuh melebihi kursi, orang berdiri di lorong (klaim 5).
- 3c–3e: babak kedua, lampu biru kesan malam, percikan lampu sorot ke tirai kain, petugas gagal memadamkan karena api di atas (klaim 17). "Menabur dari tabung" = Kilfyre (tak disebut namanya).
- 4a: sebagian pintu dikunci/digerbang, tirai menutupi pintu (klaim 6). 4b: membuka ke dalam = tertutup himpitan (klaim 4, 6, 16). 4c: kunci bascule asing (klaim 6). 4d: "fewer than half a dozen" (klaim 6). 4e: lebih dari 600 tewas, kebanyakan di depan pintu (klaim 4, 7) — tanpa sosok; topi = tanda kehadiran orang, bukan korban.
- 5a: 1 Jan 1904 teater ditutup & diperiksa (klaim 8); aturan pintu membuka ke luar, tak dikunci (klaim 16).
- 5b–5e: Prinzler, toko perkakas Vonnegut Indianapolis, batal menonton karena dapat tiket kereta pulang, mempelajari tragedi itu, bekerja dengan Henry DuPont (klaim 9–10). Ruang belakang & meja gambar = ilustrasi.
- 5f: alat membuka kunci sendiri saat didorong, pintu mengayun keluar (klaim 10). 5g: paten 1908, dijual 1910, pemasangan pertama di SMA (klaim 11), diwajibkan di gedung umum (klaim 12). Murid = ilustrasi.
- 6b–6c: Permen PU 26/PRT/M/2008 butir 3.7.1.2 (≥ 50 orang, membuka ke arah jalan ke luar) (klaim 2). 6d–6e: butir 3.7.3.3 (≥ ½ lebar daun pintu, tanpa kunci) (klaim 3).

## Catatan produksi 3D (2026-11-20)
- 2: kamera di sisi lorong, ¾ dari belakang Kamu (bukan dari tangga).
- 5a: petugas berdiri di pintu teater sendiri yang dipalang papan CLOSED, bukan pintu tetangga.
- 5e: Prinzler & DuPont berdiri di kiri-kanan meja gambar, kamera dari depan agak tinggi supaya kertas rancangan terlihat.
- 5g: kamera dipindah ke DALAM lorong supaya murid hanya terlihat dari belakang (aturan sensitivitas anak).
- 3d/3e: lampu sorot busur menggantung di bawah galeri; tiga lapis border muslin.
