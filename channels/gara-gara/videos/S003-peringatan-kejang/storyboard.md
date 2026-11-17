# Storyboard — Short 003 "Pernah Baca Ini?" (naskah v1)

9:16 · 1080×1920 · 24 fps · narasi 77,5 dtk + akhir ±2 dtk = **±79,5 dtk (±1.910 frame)**. Batas durasi Short lunak (pemilik 2026-11-14).
Waktu per kalimat dari `audio/narasi/timing.json` + transkrip whisper (narasi v1, Finn eleven_v4, nada `[calm, curious storytelling]`). Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX penuh tanpa ducking, J-cut 0,3 dtk di setiap ganti tempat).
Teks layar = teks stabilo ikut kata narasi (gaya Short 001/002), kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Arah pemilik 2026-11-15: penonton harus **sadar dulu** bahwa peringatan ini ada → pembuka = contoh tampilan peringatan; istilah "peringatan kejang"; pengikat visual = **ikon ⚠ kuning bertanda seru yang sama** di setiap layar peringatan, tata letak mirip aslinya, **tanpa logo merek**.
Render: GPU Colab G4, CU dicatat (`render-colab.md`). Kualitas sama seperti Short 001/002.

## Aturan khusus video ini: TIDAK BOLEH BERKEDIP
Video tentang aturan cahaya kedip tidak boleh melanggarnya. Patokan = pedoman NHK–Minporen yang diceritakan (klaim 14):
- perubahan terang > 20 % pada > ¼ layar **maks. 3× per detik**; merah jenuh tidak pernah berkedip; tanpa kilat putih, strobo, atau pola garis/spiral penuh layar;
- "layar berkedip merah dan biru" (3b) digambarkan **dari belakang TV**: hanya dinding dan wajah anak yang bergantian semburat merah-biru **lambat** (±1,5 perubahan/dtk, kontras rendah, luas < ¼ layar terang penuh);
- lampu ambulans menyala **tetap** (tidak berputar/berkedip);
- ledakan anime di 6a **tumbuh pelan lalu meredup** (tanpa kilat);
- potong keras antar-shot boleh, asal terang rata-rata kedua shot tidak beda > 20 % di urutan cepat 1a–1c (ketiganya latar gelap).
Cek otomatis sebelum menyerahkan: `tools/qa_kedip.py` dipakai sekarang untuk lonjakan per frame; plus mode `--pse` (dibuat 2026-11-15): `uv run --with numpy python3 tools/qa_kedip.py final.mp4 --pse` (ΔY ≥ 0,10 pada ≥ ¼ layar, maks. 3 kedip/dtk, kedip merah). Harus LULUS sebelum diserahkan.

## Set (6 set)
| Set | Isi | Suasana | Dipakai di shot |
|---|---|---|---|
| **A. Kamar kos/ruang keluarga Indonesia (hari ini)** | Sofa kain, bantal, meja kecil dengan gelas teh & toples kerupuk, kipas angin berdiri, rak buku, tanaman pot, jendela bertirai, TV datar di dinding (mati), HP di tangan. | Malam, lampu kamar redup kekuningan + cahaya HP di wajah (1a, 6a, 7a) → lampu terang (7b) | 1a, 6a, 7a, 7b |
| **B. Loket bioskop** | Kaca loket dengan lubang bicara, kertas A4 ditempel selotip (ikon ⚠ + "PERINGATAN: film ini menggunakan efek lampu flash dan strobo"), poster film generik buram tanpa judul, antrean, mesin popcorn di latar. Tanpa nama/logo bioskop atau film. | Lobi bioskop malam, lampu karpet merah redup | 1b |
| **C. Ruang keluarga apartemen Jepang (1997/1998)** | Tatami, meja rendah (chabudai) dengan makan malam (nasi, sup miso, ikan), TV tabung di atas lemari kecil, pintu geser shoji, lampu gantung bulat, kalender dinding Desember 1997, mainan di lantai. TV menampilkan kartun **abstrak karangan sendiri** (bentuk bulat warna-warni, tanpa tokoh Pokémon). | Petang/malam, cahaya TV biru + lampu gantung hangat; 1998: lampu terang penuh | 1c, 3a, 3b, 5c |
| **C′. Luar apartemen Jepang (malam 1997)** | Blok apartemen 4–5 lantai, deretan jendela bercahaya biru TV, balkon dengan jemuran, jalan kecil, tiang listrik dan kabel, mesin minuman (vending) menyala, ambulans putih bergaris merah (generik), petugas medis berseragam. | Malam musim dingin, napas beruap, lampu jalan kuning | 2a, 3c |
| **D. Ruang rapat Tokyo (April 1998)** | Meja panjang, kursi, mikrofon meja, papan tulis putih, termos teh & cangkir, map dokumen, stempel (hanko) merah, jendela dengan pemandangan kota & bunga sakura. Tanpa logo NHK/stasiun TV. | Siang cerah musim semi | 5a, 5b |
| **E. Meja diorama penjelasan** | Meja kayu gelap dengan lampu meja hangat (gaya peta Krakatau/Short 001): TV tabung mini, pita film yang keluar dari TV berisi kotak merah-biru, kerumunan figur kayu kecil, TV tabung + konsol game generik bertag kertas 1993/1997, map "Pedoman 1998". | Studio redup, lampu meja hangat | 4a, 4b, 4c, 6b, 6c |

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kamu** (penonton Indonesia) | Tokoh "Kamu" Short 001/002 (±25 th, hoodie abu-hijau, kulit sawo matang) | 1a (tangan/jempol), 6a, 7a–7b. Heran → membaca → santai |
| **Anak Jepang** (±8 th) | Kaus lengan panjang, rambut pendek, duduk bersila sangat dekat ke TV | 1c, 2a (siluet di jendela), 3a–3c, 5c. Tanpa adegan kejang: hanya memegang kepala, lemas di pelukan ibu |
| **Ibu & Ayah** | Sweter rumah, celemek (ibu); kemeja kerja longgar (ayah) | 3a, 3c, 5c. Ibu memeluk/menggendong anak ke ambulans; ayah menelepon (telepon putar) |
| **Petugas medis** | Seragam abu-biru, helm putih, tanpa logo instansi | 3c, dari agak jauh |
| **Rapat 1998** | 3 orang berjas (stasiun TV) + 1 dokter berjas putih | 5a–5b. Tanpa nama, tanpa logo |
| **Pengunjung bioskop** | Hanya tangan membawa popcorn | 1b |

## Daftar shot
| # | Waktu (dtk) | Set | Visual & akting | Kamera | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–1,6 | A | Layar HP dalam genggaman (gaya aplikasi film): layar hitam, **ikon ⚠ kuning** tengah-atas, teks putih "Beberapa adegan mengandung efek cahaya berkedip yang dapat memengaruhi penonton yang peka cahaya", batang putar & tombol "Lanjutkan"; jempol langsung menekan "Lanjutkan" | Dekat, 50 mm, dari atas bahu ke HP | Frasa *pernah baca ini?* sejak frame pertama | Kamar malam, kipas angin, *tap* layar |
| **1b** | 1,6–3,0 | B | Kertas A4 di kaca loket bioskop, **ikon ⚠ yang sama** di atas, "PERINGATAN: film ini menggunakan efek lampu flash dan strobo"; tangan pengunjung lewat membawa popcorn tanpa menoleh | Dekat, 40 mm, sejajar kaca, geser pelan | — | J-cut: lobi bioskop, mesin popcorn |
| **1c** | 3,0–4,6 | C (1998) | TV tabung Jepang: awal kartun, pojok kanan atas **ikon ⚠ kecil** + "Tonton di ruangan terang, jauh dari TV"; anak duduk bersila di depan TV | Sedang, 35 mm, dari samping anak | — | J-cut: lagu pembuka kartun diganti dengungan TV tabung (tanpa musik) |
| **2a** | 4,6–10,6 | C′ | Blok apartemen malam: puluhan jendela bercahaya biru TV; kamera naik dan mendekat ke satu jendela, siluet anak duduk dekat TV | Lebar, 24 mm, naik + dorong pelan | Kata kunci *gara-gara satu episode kartun* | J-cut: malam kota sepi, kereta jauh, dengung vending machine |
| **3a** | 10,6–17,0 | C | Di dalam: keluarga makan malam di chabudai; anak menonton dari dekat, sumpit di tangan; ayah membaca koran; kalender Desember 1997 di dinding | Sedang-lebar, 28 mm, dolly pelan dari ayah/ibu ke anak | **Label tag:** "16 Des 1997 · Jepang" | J-cut: denting mangkuk, suara kartun samar dari TV |
| **3b** | 17,0–22,3 | C | **Dari belakang TV:** wajah anak & dinding bergantian semburat merah dan biru **lambat** (±1,5 kali/dtk, kontras rendah); anak mengerjap, menyipit, lalu memegang kening | Dekat, 50 mm, dari balik TV setinggi mata anak, diam | Kata kunci *merah dan biru* | Dengung TV makin tinggi, suara ledakan kartun teredam (bukan dentum) |
| **3c** | 22,3–28,8 | C′ | Jalan depan apartemen: ambulans berhenti, lampunya **menyala tetap**; ibu menggendong anak berselimut ke petugas medis; tetangga menengok dari balkon; [hening satu detik] di 27,7–28,8 | Lebar, 28 mm, statis sedikit naik | Kata kunci *ratusan anak* | Mesin ambulans idle, pintu ambulans, langkah, lalu **hening 1 dtk** (sirene jauh pelan, tanpa raungan) |
| **4a** | 28,8–30,7 | E | Meja diorama: TV tabung mini memutar kartun abstrak yang sama, gambarnya membeku; lampu meja menyala | Sedang, 35 mm, dorong pelan | Kata kunci *bukan kartunnya* | J-cut: studio sunyi, klik lampu meja |
| **4b** | 30,7–34,4 | E | Pita film keluar perlahan dari TV ke samping: deret kotak merah–biru bergantian (gambar diam yang **bergeser**, bukan berkedip) | Sedang-dekat, 40 mm, geser ikut pita | **Label angka:** "±12× per detik" | Desis pita film, detak metronom cepat (12/dtk, pelan volumenya) |
| **4c** | 34,4–40,7 | E | Kerumunan ±40 figur kayu kecil di depan TV; beberapa (±5) perlahan menyala jingga; figur yang menyala menoleh ke diri sendiri (kaget) | Lebar, 28 mm, mundur pelan | Kata kunci *tidak tahu* | Detak metronom berhenti; dengung lembut |
| **5a** | 40,7–46,1 | D | Ruang rapat: 3 orang berjas & dokter berjas putih; map "Pedoman" di meja, stempel merah diketukkan | Lebar, 28 mm, geser pelan sepanjang meja | **Label tag:** "8 Apr 1998 · Tokyo" | J-cut: ruang rapat, kertas dibalik, *dok* stempel |
| **5b** | 46,1–52,0 | D | Papan tulis: dokter menggambar tiga garis kedip dalam satu kotak "1 detik", lalu melingkari kotak merah dengan spidol merah, tanda ⚠ | Sedang-dekat, 45 mm, sejajar papan | **Label angka:** "maks. 3× per detik" | Spidol berdecit, ketukan papan |
| **5c** | 52,0–56,3 | C (1998) | Ruang yang sama, siang/sore 1998: tangan ibu menyalakan lampu, anak bergeser mundur duduk jauh dari TV; di pojok TV muncul ikon ⚠ + "Tonton di ruangan terang, jauh dari TV" (gema 1c) | Sedang, 35 mm, sudut berbeda dari 3a (dari pintu shoji) | Kata kunci *ruangan terang* | J-cut: tali lampu ditarik *klik*, dengung TV tenang |
| **6a** | 56,3–62,3 | A | Kamu menonton anime laga di HP (tokoh karangan sendiri): ledakan bulat tumbuh pelan → gambar **meredup** jadi abu-abu gelap → terang lagi; Kamu mengetuk layar, mengernyit | Dekat, 45 mm, dari atas bahu ke HP lalu ke wajah | Kata kunci *sengaja diredupkan* | J-cut: kamar malam, suara anime dari HP |
| **6b** | 62,3–66,6 | E | Meja diorama: TV tabung kecil + konsol game generik (kotak abu tanpa merek) menampilkan layar "PERINGATAN KESEHATAN" dengan **ikon ⚠ yang sama** | Sedang, 35 mm, dorong pelan | **Label tag:** "1993 · game" | J-cut: dengung konsol lama, *bip* menu |
| **6c** | 66,6–70,1 | E | Kamera bergeser ke TV tabung besar (dari set C) bertag "1997" di sampingnya map "Pedoman 1998" dengan stempel merah | Sedang-lebar, 28 mm, geser ke kanan | **Label tag:** "1997 · TV Jepang"; kata kunci *televisi Jepang punya aturan* | Dengung TV |
| **7a** | 70,1–73,1 | A | Gema 1a: layar peringatan dengan ikon ⚠ yang sama; kali ini jempol **berhenti** di atas "Lanjutkan"; mata Kamu bergerak membaca | Dekat, 50 mm, dari atas bahu (sama seperti 1a, sedikit lebih lebar) | Kata kunci *baca sebentar* | J-cut: kamar malam, kipas angin |
| **7b** | 73,1–77,6 | A | Kamu menyalakan lampu kamar, duduk mundur ke sofa, lalu menekan "Lanjutkan"; kamera mundur memperlihatkan kamar terang | Lebar, 28 mm, mundur pelan | Kata kunci *belum tahu* | *Klik* saklar, kipas angin |
| **akhir** | 77,6–79,5 | A | Tahan di kamar terang, HP memutar film | Diam | Teks akhir **"Bukan basa-basi. Ada ceritanya."** (pemilik 2026-11-15) | Suasana kamar memudar |

Kamera: lebar → sedang → dekat sesuai kaidah `gaya-visual.md`; ±1/3 shot dekat (6 dari 18). Ganti tempat: A → B → C → C′ → C → C′ → E → D → C → A → E → A. Tidak ada A→B→A dalam < 5 dtk (3b C → 3c C′ → 4a E; C′ pertama di 2a dan kembali di 3c berjarak 11,7 dtk). Setiap ganti tempat/waktu terbaca lewat narasi (Jepang, April 1998) atau label tag.

## Catatan fakta & sensitivitas
- Kartun di TV = **karangan sendiri** (bentuk bulat warna-warni); tanpa Pikachu, Porygon, logo Pokémon, atau gaya visual khasnya. Nama "Pokémon" hanya di narasi.
- 3b: adegan aslinya ±4 dtk, 12 Hz merah-biru (klaim 5); kita hanya menyiratkan lewat semburat lambat di wajah dan dinding.
- 3c: korban 685 orang dibawa ambulans (klaim 6); digambarkan satu keluarga di satu jalan, tanpa adegan kejang, tanpa wajah pucat dramatis.
- 4b: "±12× per detik" = 12 Hz (klaim 5); 4c: sebagian kecil orang peka, kebanyakan tidak tahu (klaim 11, 13).
- 5a–5b: pedoman NHK + Minporen, 8 April 1998 (klaim 14); isi papan tulis = kedip ≤ 3/dtk, hati-hati merah (klaim 14). Tanpa logo NHK.
- 1c & 5c: tulisan "tonton di ruangan terang, jauh dari TV" (klaim 14, 16) diterjemahkan ke Bahasa Indonesia supaya terbaca.
- 6a: peredupan anime di versi siaran/streaming (klaim 15, 19); anime dan tokohnya karangan sendiri.
- 6b: peringatan game sudah ada 1993 (research → Dibuang butir 1). Konsol generik tanpa merek.
- 1a/7a: tampilan gaya aplikasi film generik, tanpa logo/warna merek; 1b: kalimat poster *Pengabdi Setan 2* (klaim 3) tanpa judul/logo film.
- Teks akhir "Bukan basa-basi. Ada ceritanya." dipilih pemilik 2026-11-15 (pola sama dengan Short 002 "Bukan curiga. Berjaga.").

## Urutan pengerjaan
1. ~~Pemilik meninjau storyboard ini.~~ Disetujui 2026-11-15: teks akhir "Bukan basa-basi. Ada ceritanya.", durasi ±79,5 dtk, set bioskop B tetap.
2. Bangun set A–E dan tokoh di `3d/`; layar (HP, TV, papan tulis, kertas) memakai tekstur gambar yang dibuat skrip (`3d/tekstur.py`); cek tabrakan `--tabrakan` per set; render 1 gambar diam per set di Colab untuk ditinjau.
3. ✓ `tools/qa_kedip.py --pse` dibuat (uji: strobo 5 Hz & merah GAGAL, 3 Hz/1 Hz LULUS, Short 002 LULUS).
4. ✓ (v1 2026-11-15) Animasi semua shot → QA per shot (`lembar_qa.py`) → render produksi Colab → rakit (teks stabilo, label tag, SFX, J-cut) → `kenyaringan.py`, `qa_render.py`, `qa_teks.py`, `qa_kedip.py --pse` → pemilik meninjau.
