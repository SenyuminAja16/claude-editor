# Storyboard — Short 009 "Terkunci di Luar" (naskah v2)

9:16 · 1080×1920 · **30 fps** (upgrade visual 2026-11-21) · narasi 109,98 dtk + akhir 2 dtk = **112,0 dtk (3.360 frame)**.
Waktu per kalimat dari `audio/narasi/timing.json` (Finn eleven_v4, tempo sama dengan S005–S008, disetujui pemilik).
Gaya: `../../gaya-visual.md` + **"Upgrade visual 2026-11-21"** sebagai *prinsip* yang disesuaikan dengan tema video ini, bukan tiruan acuan:
pesawat dan kantor = tempat **bersih & modern**, jadi bukan kusam. Hidupnya datang dari kedalaman (sandaran kursi, tirai dapur, kusen di depan lensa),
cahaya bersumber (lampu baca, lampu panel kokpit, jendela, lampu meja, TV), suasana (debu di sorot jendela, uap hanggar, kabut lembah Alpen), dan kamera yang bergerak.
Tempat lama (kokpit & ruang pelatihan 1990-an, ruang tamu 2001, hanggar) boleh lebih aus dan hangat.
Tokoh: tokoh 3D kita, `halus=True`. Tanpa musik; suasana + SFX penuh tanpa ducking; J-cut 0,3 dtk di setiap ganti tempat.
Teks layar = teks stabilo ikut kata narasi, kata kunci jingga. Kolom "Teks khusus" hanya untuk yang di luar teks stabilo.
Zona aman HP panjang: wajah, tangan, papan tombol, label ≥100 px dari sisi kiri/kanan; `POTRET_LEBAR = 1.10`; tepi bingkai terisi.
Render: GPU Colab G4, CU dicatat (`render-colab.md`). Cek `--tabrakan` per set sebelum render apa pun.
**Short ke-2 Tes A "peristiwa dulu"** (`../../uji-hook.md`): frame 0 sudah bergerak (kapten menggedor), teks **2015** sejak frame 0, SFX di frame 0.

## Aturan khusus video ini (sensitivitas & fakta)
- **Germanwings (bunuh diri pilot):** kopilot **tidak pernah diperlihatkan wajahnya** dan tidak ada gerakan tangannya pada kemudi/autopilot. 5d hanya memperlihatkan sakelar pintu di posisi LOCK + lampu merah, kursi dari belakang dalam bayangan. Tanpa tabrakan, tanpa puing, tanpa penumpang panik dari dekat. 5g: pesawat kecil di kejauhan menghilang di balik punggung gunung, lalu lembah sunyi.
- **9/11:** tanpa gedung ditabrak, tanpa wajah/sosok pembajak, tanpa senjata. 3d = TV di ruang tamu memperlihatkan langit kota dengan asap jauh (siluet kota generik, bukan menara kembar yang bisa dikenali).
- Maskapai **fiktif tanpa logo**. Germanwings hanya disebut narasi; badan pesawat 5b putih polos dengan garis abu, tanpa nama.
- Kapten Germanwings: pria berseragam pilot generik, dari belakang/samping, tanpa meniru wajah foto asli.
- Mekanisme pintu (4b, 4e, 4f) cukup tingkat "papan tombol → pilot memilih buka/kunci". **Tanpa kode, tanpa urutan menekan, tanpa cara membobol.**
- Kokpit modern = generik (dua kursi, layar, tuas gas, panel atas) tanpa meniru panel Airbus persis.

## Latar → detik total (%) → shot (patokan `shorts.md`: ≥1 latar/±15 dtk, satu latar ≤25 %)
Dihitung `storyboard_data.py`: **13 latar, latar terbesar 22,3 % (kabin masa kini), maks. 2 shot berturut-turut.**
| Latar | Set | Waktu & cahaya | Detik (%) | Shot |
|---|---|---|---|---|
| **A. Lorong depan kabin A320, 2015** | baru: sekat depan, pintu kokpit abu tebal dengan lubang intip, papan tombol kecil di dinding samping, dapur pesawat (troli, laci logam, tirai), toilet depan, dua baris kursi pertama | cahaya kabin pagi dari jendela + lampu langit-langit dingin; papan tombol lampu merah; 5e–5f makin redup, sorot matahari miring dari jendela pintu | 13,4 (11,9 %) | 1a, 1b · 5c · 5e, 5f |
| **B. Kabin pesawat masa kini** | baru: kabin lorong tunggal penuh penumpang (figuran membaca, tidur, menonton layar), tas di bagasi atas, pintu kokpit di ujung, toilet depan, pramugari dengan troli | siang, jendela terang biru, lampu baca menyala di beberapa kursi | 24,9 (22,3 %) | 2a · 4d, 4e · 5a · 7a, 7b |
| **C. Kokpit modern (dalam)** | baru: dua kursi pilot, layar-layar, tuas gas, panel atas penuh tombol, kursi lipat dekat pintu, pintu tebal dari dalam dengan sakelar pintu di konsol | **C-modern**: jelajah siang di atas awan, cahaya putih dari kaca depan + lampu panel; **C-2015**: pagi, pegunungan jauh di kaca depan, lebih redup | 12,5 (11,1 %) | 2b · 4f · 5d · 6c |
| **D. Kokpit 1990-an** | baru: kokpit tua berpanel jarum analog, pintu kayu tipis setengah terbuka, gantungan kunci di dinding, cangkir kopi | lampu panel hangat kekuningan, sore | 8,1 (7,2 %) | 3a, 3b |
| **E. Ruang pelatihan awak 1990-an** | baru: kelas dengan kursi lipat, papan tulis, proyektor overhead, maket kokpit di sudut, awak berseragam lama | lampu neon + sorot proyektor berdebu | 6,9 (6,2 %) | 3c |
| **F. Ruang tamu keluarga Amerika, 2001** | baru: sofa, TV tabung, karpet, meja kopi, jendela pagi, mainan anak | pagi cerah; cahaya TV biru di wajah | 6,6 (5,9 %) | 3d |
| **G. Hanggar malam, 2002** | baru: hidung pesawat di hanggar, perancah, teknisi, lampu kerja, kabel, kotak alat | malam, lampu sorot kerja hangat, percikan las, uap/debu di sorot | 3,4 (3,0 %) | 4a |
| **H. Maket potongan pintu (meja diorama)** | pakai ulang meja diorama S007/S008: maket pintu kokpit dipotong, lapisan tebal, tiga baut kunci | studio redup hangat, lampu meja | 4,3 (3,8 %) | 4b |
| **I. Landasan senja** | baru: deretan pesawat di apron, garbarata, mobil tangga, menara kontrol jauh | senja jingga, lampu navigasi berkedip, panas mengambang | 6,7 (6,0 %) | 4c |
| **J. Bandara Barcelona, pagi** | baru: landasan, bukit kering & pohon pinus, laut jauh | pagi cerah keemasan | 5,5 (4,9 %) | 5b |
| **K. Pegunungan Alpen** | baru: punggung gunung bersalju, lembah, hutan pinus, awan rendah | pagi, kabut lembah, cahaya dingin | 3,6 (3,3 %) | 5g |
| **L. Meja penyelidik, Paris** | baru: meja penuh map, foto pintu kokpit, kertas, papan gabus dengan benang | malam, lampu meja hijau, jendela kota | 5,3 (4,7 %) | 6a |
| **M. Kantor badan penerbangan Eropa** | baru: kantor kaca, layar dokumen, rak map, kalender meja | hujan di jendela, siang kelabu; **M-kalender**: close-up kalender | 10,8 (9,6 %) | 6b · 6d |
| **Total** | 13 latar (12 baru, 1 pakai ulang) | | **112,0** | 27 shot |

Urutan latar: A → B → C → D → E → F → G → H → I → B → C → B → J → A → C → A → K → L → M → C → M → B.
Bolak-balik A↔C↔A di beat 5 sengaja (lorong ↔ dalam kokpit = dua sisi satu pintu, inti cerita).

## Tokoh
| Tokoh | Ciri | Catatan |
|---|---|---|
| **Kapten 2015** | Pria ±35 th, seragam pilot putih-biru tua, topi tidak dipakai, kulit terang | Set A. Dari belakang/samping; tidak meniru foto asli |
| **Pramugari** (beberapa) | Seragam biru tua + syal, rambut disanggul; satu pramugari utama per era | A (cemas di belakang kapten), B, C |
| **Pilot masa kini** | Dua pilot berseragam putih + tanda pangkat; satu keluar ke toilet | B, C. Santai, rutin |
| **Kopilot 2015** | **Tidak diperlihatkan.** Hanya sandaran kursi dalam bayangan | C-2015 5d |
| **Awak 1990-an** | Pilot & pramugari berseragam model lama, pengajar berkemeja + dasi | D, E |
| **Keluarga 2001** | Ayah, ibu, anak (dari belakang/samping) di depan TV | F |
| **Teknisi** | Overall abu, helm, kacamata las | G |
| **Penumpang** | Figuran beragam (pakaian sehari-hari, ada berjilbab & bertopi), membaca, tidur, menonton | B, A (dua baris depan) |
| **Penyelidik & staf kantor** | Kemeja, kacamata, kardigan | L, M. Generik |

## Daftar shot
Sudut ditulis ukuran / ketinggian / arah. Kolom kamera juga mencatat **lapisan depan (LD)** dan **sumber cahaya (CH)** bila ada.
| # | Waktu (dtk) | Latar | Visual & akting | Kamera (ukuran / tinggi / arah, lensa, gerak · LD · CH) | Teks khusus | Suasana / SFX |
|---|---|---|---|---|---|---|
| **1a** | 0,0–2,8 | A-lorong | **Frame 0 sudah bergerak:** kapten (dari belakang) menggedor pintu kokpit dengan sisi kepalan, bahu terangkat; pramugari di belakangnya menutup mulut; penumpang baris depan menoleh | sedang / sejajar / dari belakang pramugari, 32 mm, dorong cepat ke pintu, getar tangan · LD: tepi tirai dapur buram di kiri · CH: sorot matahari miring dari jendela pintu, lampu merah papan tombol | **Teks besar putih tengah atas:** **2015** | Gedoran logam *dang dang* di frame 0, dengung mesin jet, desis udara kabin |
| **1b** | 2,8–5,28 | A-tombol | Close-up papan tombol di dinding samping pintu: lampu merah menyala tetap, jari kapten menekan tombol (tak terbaca), tak terjadi apa-apa; latar: pintu buram bergetar karena ketukan | dekat / sejajar / samping, 55 mm, fokus pindah dari jari ke lampu merah | Kata kunci *pesawat jatuh*, *terkunci di luar* | Bip tombol pendek, ketukan teredam, mesin |
| **2a** | 5,28–9,97 | B | **Potong keras ke masa kini.** Kabin penuh siang: pilot keluar dari pintu kokpit di ujung lorong, berjalan ke toilet depan; pramugari bersiap di samping pintu | sedang / sejajar / sepanjang lorong dari baris ke-6, 40 mm, dorong pelan · LD: sandaran dua kursi + kepala penumpang buram di kiri-kanan · CH: jendela siang biru, lampu baca | **Label tag:** "SEKARANG" · kata kunci *satu orang* | J-cut: dengung kabin, bunyi *ding* sabuk, obrolan pelan, troli |
| **2b** | 9,97–13,37 | C-modern | Dari dalam kokpit: pramugari masuk, duduk di kursi lipat dekat pintu; pintu menutup di belakangnya, pilot tersisa menoleh dan mengangguk | sedang / sejajar / dari kursi kanan ke pintu, 28 mm, geser pelan · LD: sandaran kursi pilot & tuas gas buram di bawah · CH: kaca depan putih terang, lampu panel | Kata kunci *pramugari masuk* | J-cut: bunyi kokpit (klik panel, radio samar), pintu menutup *thunk* |
| **3a** | 13,37–18,79 | D | Kokpit 1990-an sore: pintu kayu tipis setengah terbuka, pramugari membawa dua cangkir kopi masuk tanpa mengetuk, pilot tertawa | sedang / sejajar / dari dalam kokpit ke pintu, 35 mm, dorong pelan · LD: punggung kursi pilot tua · CH: lampu panel hangat + jendela sore | **Label tag:** "AMERIKA · SEBELUM 2001" | J-cut: mesin pesawat tua berdengung, radio berderak, sendok cangkir |
| **3b** | 18,79–21,46 | D | Close-up pintu tipis: kunci kecil di gantungan kunci awak, jari mengetuk daun pintu, pintu bergoyang tipis | dekat / sejajar / samping, 50 mm, fokus pindah dari kunci ke daun pintu | Kata kunci *tipis* | Ketukan kayu tipis, gantungan kunci bergemerincing |
| **3c** | 21,46–28,41 | E | Ruang pelatihan: pengajar menunjuk papan bertulis *tenang · turuti · tunda* (kapur), awak mencatat; sorot proyektor berdebu | sedang / agak tinggi / dari belakang kelas, 35 mm, geser pelan menyusuri barisan · LD: kepala & bahu awak buram · CH: sorot proyektor + neon | Kata kunci *menuruti pembajak*, *mendarat dengan selamat* | J-cut: dengung proyektor, kapur menggores, suara pengajar samar (tanpa kata jelas) |
| **3d** | 28,41–35,01 | F | Ruang tamu pagi: TV tabung menampilkan langit kota dengan asap jauh (siluet kota generik); ayah berhenti mengangkat cangkir, ibu menutup mulut, anak memeluk boneka (dari belakang). Akhir shot: **hening ±0,7 dtk** | sedang / rendah / dari belakang sofa ke TV, 35 mm, dorong pelan ke TV · LD: sandaran sofa & kepala keluarga · CH: cahaya TV biru + jendela pagi | **Label tag:** "11 SEP 2001" · kata kunci *empat pesawat*, *senjata* | J-cut: suara penyiar TV teredam (tanpa kata jelas), sendok jatuh pelan → hening |
| **4a** | 35,01–38,41 | G | Hanggar malam: dua teknisi memasang daun pintu tebal berlapis ke kusen di hidung pesawat; percikan las | sedang / rendah / dari bawah perancah, 28 mm, dorong pelan · LD: rangka perancah buram · CH: lampu kerja hangat, percikan | **Label tag:** "2002" · kata kunci *pintu kokpit baru* | J-cut: dengung hanggar, las mendesis, bor, dentang logam |
| **4b** | 38,41–42,68 | H | Maket potongan pintu di meja: lapisan tebal tampak di potongan, tiga baut kunci keluar-masuk; kepalan kecil (figur) memukul dari luar, pintu tak bergerak | dekat / sejajar / samping, 50 mm, diam lalu geser · CH: lampu meja hangat | Kata kunci *tahan dobrakan*, *tahan peluru*, *dari dalam* | J-cut: studio, baut *klak-klak*, ketukan tumpul |
| **4c** | 42,68–49,35 | I | Senja di apron: deretan pesawat dari berbagai maskapai fiktif (warna ekor beda-beda), garbarata, satu pesawat mendorong mundur | lebar / rendah / dari ujung apron, 24 mm, geser pelan · LD: kerucut lalu lintas & roda tangga buram · CH: matahari terbenam, lampu navigasi berkedip | **Label tag:** "SELURUH DUNIA" · kata kunci *yang kamu naiki* | J-cut: deru jet jauh, angin, bip mobil tarik |
| **4d** | 49,35–51,63 | B | Kabin: pintu kokpit tertutup di ujung lorong, lampu kecil di papan tombol merah | sedang / sejajar / tengah lorong, 45 mm, dorong pelan · LD: rambut & bahu penumpang · CH: jendela siang | Kata kunci *terkunci sepanjang terbang* | Dengung kabin |
| **4e** | 51,63–55,15 | B-tombol | Close-up tangan pramugari menekan papan tombol (tombol tak terbaca), lampu hijau berkedip menunggu | dekat / sejajar / samping, 55 mm, fokus pindah tangan → lampu | Kata kunci *menekan kode* | Bip tombol, bel kecil di kokpit |
| **4f** | 55,15–57,19 | C-modern | Dari dalam kokpit: tangan pilot memutar sakelar pintu di konsol ke *UNLOCK* (label sakelar boleh terbaca); di belakang, pintu | dekat / atas / dari bahu pilot, 45 mm, fokus pindah sakelar → pintu | Kata kunci *pilot di dalam* | Bel berhenti, klik sakelar, pintu berdesis |
| **5a** | 57,19–61,07 | B | Pintu kokpit dari lorong, sudut rendah: pintu tebal tampak kokoh dan tertutup, penumpang lewat menuju toilet | sedang / rendah / dari lantai lorong, 28 mm, dorong pelan · LD: kaki troli & sandaran kursi · CH: lampu langit-langit | Kata kunci *bahaya dari luar* | Dengung kabin, troli |
| **5b** | 61,07–66,6 | J | Bandara pagi: pesawat putih polos (tanpa nama) lepas landas melewati bukit kering & pinus, laut di jauh | lebar / rendah / samping landasan, 30 mm, ikut pesawat naik · LD: rumput & pagar landasan · CH: matahari pagi keemasan | **Label tag:** "BARCELONA · 24 MAR 2015" | J-cut: deru jet naik, burung, angin |
| **5c** | 66,6–68,35 | A-lorong | Kapten keluar dari kokpit ke lorong, pintu menutup di belakangnya — **diintip lewat celah tirai dapur** | sedang / sejajar / dari dalam dapur, 40 mm, diam · LD: tirai dapur membingkai kiri-kanan · CH: jendela pintu pesawat | Kata kunci *keluar sebentar* | J-cut: pintu menutup *thunk*, kunci *klik* |
| **5d** | 68,35–73,32 | C-2015 | Dalam kokpit, pagi redup: close-up sakelar pintu bergeser ke *LOCK*, lampu merah menyala; latar: sandaran kursi kanan dalam bayangan (tanpa sosok terlihat), pegunungan jauh di kaca depan | dekat / sejajar / samping konsol, 50 mm, dorong sangat pelan · CH: cahaya dingin dari kaca depan | Kata kunci *sendirian* | Klik sakelar, mesin, **tanpa suara manusia** |
| **5e** | 73,32–76,6 | A-tombol | Kapten menekan papan tombol, mengetuk, lalu menggedor dengan kepalan; pramugari di belakang mengangkat interfon | sedang → dekat / sejajar / samping, 40 mm, dorong cepat + getar · CH: lampu merah papan tombol | Kata kunci *menekan kode*, *menggedor* | Bip tombol, ketukan → gedoran keras |
| **5f** | 76,6–79,67 | A-lorong | Lorong dari jauh: kapten terdiam di depan pintu yang tak bergeming, pramugari memegang bahunya; penumpang dua baris depan memandang (tanpa wajah panik dari dekat) | lebar / sejajar / dari tengah kabin, 35 mm, mundur pelan · LD: sandaran kursi baris 5 · CH: sorot matahari dari jendela, debu kabin | Kata kunci *persis seperti rancangannya* | Mesin berubah nada pelan, gedoran berhenti |
| **5g** | 79,67–83,31 | K | Pegunungan Alpen bersalju: pesawat kecil jauh menghilang di balik punggung gunung, lalu lembah sunyi berkabut. **Hening ±0,6 dtk** di akhir | ekstra lebar / tinggi / dari lereng seberang, 50 mm, diam · LD: dahan pinus bersalju · CH: matahari pagi dingin, kabut lembah | Kata kunci *150 orang* | J-cut: angin gunung, gema jet menjauh → hening |
| **6a** | 83,31–88,61 | L | Meja penyelidik malam: foto pintu kokpit, laporan tebal, tangan menggarisbawahi satu kalimat | dekat → sedang / atas / dari atas bahu, 40 mm, dorong pelan · LD: kap lampu meja · CH: lampu meja hijau, kota di jendela | **Label tag:** "PARIS · 2016" · **kartu kutipan** (HTML): *"tak ada pintu yang bisa menahan bahaya dari dua sisi"* | J-cut: pena menggores, kertas, hujan tipis di jendela |
| **6b** | 88,61–93,65 | M | Kantor badan penerbangan: staf mengetik, layar menampilkan dokumen baru (tanpa teks terbaca), hujan di jendela | sedang / sejajar / dari balik partisi kaca, 35 mm, geser · LD: partisi kaca berembun · CH: lampu meja + siang kelabu | **Label tag:** "EROPA · 27 MAR 2015" · kata kunci *tiga hari kemudian* | J-cut: hujan, keyboard, telepon kantor |
| **6c** | 93,65–95,71 | C-modern | Kokpit lebar: satu pilot di kursi, pramugari di kursi lipat, dua orang terlihat bersama | lebar / tinggi / dari panel atas ke belakang, 24 mm, mundur pelan · CH: kaca depan terang | Kata kunci *dua orang* | Dengung kokpit |
| **6d** | 95,71–101,43 | M-kalender | Kalender meja berganti halaman cepat 2016 → 2026, lalu tangan meletakkan dokumen baru di samping | dekat / atas / depan, 50 mm, diam · CH: jendela hujan → cerah | **Label tag:** "MEI 2026" · kata kunci *menyarankannya lagi* | Kertas dibalik cepat, jam berdetak |
| **7a** | 101,43–106,06 | B | Kembali ke kabin beat 2: pintu kokpit dari lorong, pilot keluar ke toilet, pramugari masuk; pintu menutup | sedang / sejajar / sepanjang lorong, 40 mm, dorong pelan (cermin 2a) · LD: sandaran kursi · CH: jendela siang | Kata kunci *bahaya di luar* | J-cut: dengung kabin, *ding* |
| **7b** | 106,06–112,0 | B-tombol | Close-up papan tombol: lampu hijau → merah (terkunci lagi), tahan; latar pintu buram, siluet orang di balik lubang intip | dekat / sejajar / samping, 55 mm, dorong sangat pelan · CH: lampu papan tombol | Kata kunci *orang kedua*, *di dalam* | Klik kunci, dengung kabin memudar |

## Catatan produksi
- Set baru 12 (banyak). Pakai satu "kit pesawat" (badan, kursi, jendela, bagasi atas, pintu kokpit) untuk A, B, C, D (tua = materi & warna beda) dan J, I (eksterior).
- Kabin B dan A memakai mesh yang sama dengan dekor & cahaya beda (2015 vs sekarang).
- 3D di `3d/` dengan struktur S008 (`umum.py`, `set_X.py`, `adegan.py`), FPS 30, `mode_halus(30)`, `suasana.py`.
