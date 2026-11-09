# Bank topik — Dunia & Negara (Selayang Bumi + Passport Doodle)

Rubrik & ambang: `guidelines/pemilihan-topik.md` (maks. 23; ≥ 18 produksi).
Data permintaan dari `tools/cek_topik.py`, 2026-11-07 (10–12 hasil teratas per kueri; perkiraan kasar).
Kolom "Klaim inti" **belum diverifikasi**. Semua klaim wajib dicek ke sumber saat tahap riset; kalau gagal, topik turun.

Seri: **CN** = Cuma di Negara Ini · **AT** = Aturan Teraneh · **TM** = Tempat Paling Misterius.

## Antrean per channel (rotasi CN → AT → TM di tiap channel, 1 video/hari/channel)

**Model antrean (pemilik 2026-11-07):** tiap channel punya antrean sendiri; **default topik ID ≠ EN** walau pilar & seri sama (lebih banyak peluang viral). Satu topik untuk dua channel tetap boleh bila kuat di dua pasar (`new_video.py --bahasa id,en`). Topik yang meledak di satu channel → kandidat untuk channel lain (sudut & narasi baru). No = urutan tayang di channel itu, bukan nomor folder. Tandai baris yang sudah jadi video: `✓ videos/<NNN-slug>`.

### Selayang Bumi (ID)
| No | Seri | Topik | Skor | Alasan | Sudut menarik (opsional) |
|---|---|---|---|---|---|
| 001 | CN | Dubai bikin hujan sendiri | 20 | FOX 1,2 jt; banjir Dubai 2024 ramai di media ID | Indonesia juga melakukannya (TMC BMKG/BRIN untuk banjir & karhutla); tuduhan "banjir karena hujan buatan" belum terbukti ⚠️ |
| 002 | AT | Norwegia: dilarang meninggal di Longyearbyen | 21 | Joe HaTTab 16,6 jt (ID) + HAI 3,2 jt & The Atlantic 1 jt | permafrost menyimpan jasad (dan virus flu 1918 yang diambil peneliti dari makam Longyearbyen) → kenapa aturan itu soal ilmu, bukan takhayul ⚠️ |
| 003 | TM | Danau Nyos: danau yang membunuh dalam semalam, tanpa suara | 21 | Sepulang Sekolah 0,54 jt; sudut Dieng belum dipakai | gas CO₂ yang sama pernah keluar dari Kawah Sinila, Dieng (1979) → "ternyata pernah terjadi di Indonesia"; nada hormat (tragedi) ⚠️ |
| 004 | CN | Semua panda di dunia milik Tiongkok, termasuk yang di Taman Safari | 20 | Vox 2,2 jt + HAI 0,6 jt; jembatan Cai Tao & Hu Chun | panda hanya disewa (kontrak 10 tahun sejak 2017 → habis ±2027) dan anaknya pun milik Tiongkok; angka sewa per tahun cek ⚠️ |
| 005 | AT | Bawa rendang ke Australia bisa didenda jutaan | 22 | Border Security 4 jt; turis ID nyata didenda/dideportasi | wabah PMK di Indonesia 2022 membuat Australia memasang keset sanitasi khusus untuk penumpang dari Bali → aturan ini soal ternak senilai miliaran, bukan soal makanannya ⚠️ |
| 006 | TM | Danau Natron: hewan "membatu" | 20 | Twist "separuh benar" | danau mematikan justru jadi tempat paling aman bagi flamingo bertelur (predator tak berani); "membatu" = natron, garam yang juga dipakai Mesir kuno untuk mumi ⚠️ |

Cadangan ID: Brunei tanpa pajak penghasilan (20) · Kawah Ijen (19) · Derinkuyu (19) · Belanda tertinggi (18) · Obat flu terlarang di Jepang (17).

### Passport Doodle (EN)
| No | Seri | Topik | Skor | Alasan | Sudut menarik (opsional) |
|---|---|---|---|---|---|
| 001 | CN | Belanda: seperempat negaranya di bawah laut | 22 | TED-Ed 3,7 jt + 3 jt; ID juga ≥ 1 jt | TED-Ed sudah menjawab "kenapa tidak tenggelam" → sudut kita: banjir 1953, lalu Belanda justru memberi ruang ke air ("Room for the River") ⚠️ |
| 002 | AT | Finlandia: denda ngebut dihitung dari gajimu | 21 | Cheddar 0,34 jt; celah besar (sedikit video) | denda harian (day-fine): satu pelanggaran yang sama bisa Rp1 juta atau Rp2 miliar; rekor >€100 rb (cek) ⚠️ |
| 003 | TM | Darvaza, "Gerbang Neraka" Turkmenistan | 21 | Takjub + bahaya, visual api kuat, kisah "salah hitung" Soviet | bocoran metana lebih berbahaya bagi iklim daripada apinya; membakar justru "lebih baik" → sudut metana, bukan sekadar "gerbang neraka" ⚠️ |
| 004 | CN | Swiss: bunker nuklir untuk semua penduduk | 22 | Taruhan tinggi (perang), permintaan terbukti (2 video ±9,6 jt), mudah digambar | hukum 1963 + netralitas bersenjata: kenapa negara netral justru paling siap perang ⚠️ |
| 005 | AT | Jepang: lingkar pinggang diukur ("Metabo law") | 18 | Aturan absurd + konsekuensi tubuh | cara negara mengubah kebiasaan lewat insentif ke perusahaan/pemda, bukan denda ke warga ⚠️ |
| 006 | TM | Point Nemo: tempat terjauh dari manusia | 19 | Chris Brown 1,6 jt + The Ocean Race 1,1 jt | manusia terdekat sering astronaut di ISS; dasar lautnya "kuburan" ratusan pesawat luar angkasa ⚠️ |

Cadangan EN: Sungai Mendidih Amazon (22; ditunda karena tema "panas" sudah ada Darvaza & Naica) · UK TV licence (18).

**Bentuk antrean (pemilik 2026-11-08):** tiap channel 3 topik per seri (= 9 episode, 9 hari). Tiap putaran produksi pemilik memilih 1 topik per seri; yang tidak dipilih tetap di antrean untuk putaran berikutnya. Putaran 1 (2026-11-08): ID 001–003, EN 001–003. Isi ulang lewat `/cari-topik` bila satu seri tinggal < 2.

**Celah:** per 2026-11-08 tiap seri punya 3 topik ≥ 18 per channel; EN AT 008 (Metabo, 18) paling lemah. Tambah ≥ 2 kandidat per channel tiap pekan.

## Skor lengkap
| Topik | Seri | Klaim inti (belum diverifikasi) | A | B | C | D | E | F | G | Total | Catatan sudut / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Bunker nuklir Swiss | CN | Hukum mewajibkan ruang lindung untuk tiap penduduk (UU sejak 1963) | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **22** | Johnny Harris & Yes Theory sudah memakai sudut "paranoid". Sudut kita: "kalau sirene bunyi, kamu ke mana?" + isi bunker |
| Darvaza | TM | Kawah gas terbakar sejak ±1971; pemerintah ingin memadamkan | 3 | 3 | 2 | 1 | 2 | 2 | 2 | **21** | Asal-usul kawah sebenarnya tidak pasti, jadi jadikan twist ("tahun 1971" juga belum tentu benar). Stempel BELUM TERPECAHKAN |
| Segitiga Bermuda | TM | Tidak terbukti lebih berbahaya dari laut ramai lain | 3 | 3 | 3 | 1 | 2 | 2 | 0 | 20 | **Jenuh** (Kok Bisa? 2,6 jt, BRIGHT SIDE 32 jt). Hanya jalan dengan sudut baru, mis. data asuransi/penjaga pantai |
| Danau Natron | TM | Bangkai hewan "membatu" karena air soda; danau tetap tempat flamingo berbiak | 3 | 3 | 2 | 1 | 2 | 2 | 1 | 20 | Twist "separuh benar": hewan tidak berubah jadi batu, tapi diawetkan. Foto populer (Nick Brandt) disusun ulang pose, cek |
| Umur panjang Jepang | CN | Harapan hidup termasuk tertinggi di dunia | 2 | 3 | 3 | 2 | 2 | 2 | 1 | 20 | Kesehatan → sumber wajib (WHO/MHLW). Jarak dari 001. Hindari klaim diet ajaib |
| Derinkuyu | TM | Kota bawah tanah bertingkat untuk ribuan orang | 3 | 2 | 3 | 1 | 2 | 2 | 1 | 19 | Angka penghuni (20.000) sering dibesar-besarkan, cek |
| Kawah Ijen api biru | CN | Api biru dari gas belerang yang terbakar | 3 | 2 | 1 | 2 | 2 | 2 | 2 | 19 | Klaim "hanya ada 2 di dunia" yang sering beredar meragukan, jangan dipakai. Penambang: sudut hormat |
| Belanda tertinggi | CN | Rata-rata tinggi tertinggi; naik pesat dalam ±150 tahun | 2 | 2 | 3 | 2 | 2 | 2 | 1 | 18 | Perbandingan dengan Indonesia netral, tanpa "kita pendek". Sumber: NCD-RisC |
| Metabo law Jepang | AT | Pemeriksaan lingkar pinggang usia 40–74 (sejak 2008) | 3 | 2 | 1 | 1 | 2 | 2 | 2 | 18 | Kesehatan → sumber. Yang wajib perusahaan/pemda, bukan individu didenda (cek) |
| Nyamuk pertama di Islandia | CN | Islandia dulu tanpa nyamuk; ditemukan pertama kali Okt 2025 | 3 | 2 | 1 | 1 | 2 | 2 | 2 | 18 | Berita 2025: tulis "kenapa dulu tidak ada" agar evergreen |
| Cadangan sirup maple Kanada | CN | Cadangan strategis sirup + pencurian ±US$18 jt (2012) | 3 | 2 | 1 | 1 | 2 | 2 | 2 | 18 | Cerita pencurian = tokoh. Bagus untuk EN |
| Point Nemo | TM | Titik terjauh dari daratan; manusia terdekat sering astronaut ISS; kuburan satelit | 2 | 2 | 3 | 2 | 2 | 2 | 2 | 19 | Skor ulang 2026-11-08 untuk EN (D+E = jembatan EN; sudut "kuburan pesawat luar angkasa" = G). Sumber: NOAA |
| Batu berjalan Death Valley | TM | Batu bergeser karena lapisan es tipis + angin (terpecahkan 2014) | 3 | 1 | 3 | 1 | 2 | 2 | 1 | 17 | Physics Girl 15,6 jt sudah membahas. Stempel TERPECAHKAN |
| Umur ala Korea dihapus | CN | Sejak Jun 2023 umur resmi pakai umur internasional | 3 | 1 | – | 2 | 2 | 2 | 1 | 15+ | View tidak terbaca di cek (0). Fans K-pop di ID/PH = jembatan |
| Kosta Rika tanpa tentara | CN | Tentara dibubarkan 1948 | 3 | 2 | 0 | 1 | 1 | 2 | 2 | 16 | Permintaan lemah. Perkuat: "lalu siapa yang menjaga?" + anggaran ke sekolah |
| Kelimutu tiga warna | CN | Warna danau berubah karena kimia & aktivitas gunung | 3 | 1 | 1 | 2 | 1 | 2 | 2 | 16 | Lebih kuat digabung dengan Ijen ("Indonesia punya danau & api yang ganti warna") |
| Nama bayi Islandia (+ aturan nama di Indonesia) | AT | Komite nama Islandia; Indonesia punya aturan nama sejak 2022 (Permendagri 73/2022, cek) | 2 | 1 | 2 | 2 | 1 | 2 | 2 | 15 | Sudut ID kuat: "ternyata di Indonesia juga ada aturannya" |
| Pulau Sentinel Utara | TM | Suku terisolasi, dilindungi hukum India | 3 | 3 | 3 | 1 | 2 | 1 | 1 | — | **Ditahan** (gerbang kepatuhan: masyarakat adat + kematian 2018). Hanya bila sudutnya "kenapa India melindungi mereka" |
| Permen karet Singapura | AT | Larangan impor/jual sejak 1992; permen karet medis boleh | 2 | 1 | 0 | 2 | 1 | 2 | 1 | 12 | Bawah ambang. Hanya sebagai episode MITOS ("ternyata tidak dilarang total") |
| Hanya 1 marmut ilegal di Swiss | AT | UU kesejahteraan hewan: hewan sosial tidak boleh sendiri | 3 | 0 | 0 | 1 | 1 | 2 | 1 | 11 | Digabung jadi kompilasi "aturan hewan teraneh" |
| Kereta Jepang minta maaf 20 dtk | CN | Tsukuba Express, 2017 | 2 | 0 | 0 | 2 | 1 | 2 | 1 | 10 | Jadikan contoh di dalam episode lain, bukan episode sendiri |
| Sauna Finlandia | CN | Jumlah sauna ≈ jutaan untuk 5,5 jt penduduk | 2 | 0 | 0 | 1 | 1 | 2 | 1 | 9 | Dibuang |
| Dilarang meninggal di Longyearbyen | AT | Tanah beku (permafrost) membuat jenazah tidak terurai; warga sakit parah dikirim ke daratan Norwegia | 3 | 3 | 3 | 1 | 2 | 2 | 1 | 21 | C naik 2026-11-08: Joe HaTTab 16,6 jt (ID). "Ilegal" sebenarnya berlebihan (tidak ada pasal yang menghukum orang mati), jadikan twist. Sudut ID: Indonesia di Kutub Utara (118 rb) |
| Aturan-aturan Korea Utara | AT | Daftar "aturan gila" yang beredar | 3 | 3 | 3 | 1 | 2 | 2 | 0 | — | **Ditahan**: banyak mitos (mis. potongan rambut wajib) + politik. Hanya sebagai episode MITOS/FAKTA bersumber |
| Obat flu terlarang di Jepang | AT | Obat dengan pseudoefedrin dibatasi untuk dibawa masuk | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 17 | Keselamatan/kesehatan → sumber resmi (MHLW). Cek permintaan spesifik lagi (hasil cek tercampur video umum) |
| Tarif turis Bhutan per hari | AT | Wisatawan bayar biaya harian (SDF) | 2 | 2 | 1 | 1 | 2 | 2 | 1 | 15 | Angka sering berubah, cek terbaru |
| Larangan vape Thailand | AT | Membawa/memakai vape bisa didenda/dipenjara | 1 | 3 | 1 | 1 | 2 | 2 | 1 | 15 | Hukum sering berubah; sudut "turis ditahan" |
| Duduk di Tangga Spanyol, Roma | AT | Denda untuk duduk di tangga (sejak 2019) | 2 | 1 | 0 | 1 | 2 | 2 | 1 | 9 | Dibuang (atau masuk kompilasi) |
| Jepang tanpa tempat sampah | CN | Keluhan #1 turis + pencabutan tempat sampah pasca-sarin 1995 (pilot dihapus; riset di `_template/contoh/research.md`) | 3 | 2 | – | 2 | 2 | 2 | 2 | ±19 | Skor retrospektif (C belum dicek); kunci B = keluhan turis + serangan sarin |
| Fugu: lisensi koki ikan buntal | AT | Koki fugu wajib berlisensi prefektur (pelatihan + ujian); hati fugu dilarang dijual sejak 1983/84 | 3 | 3 | 3 | 2 | 2 | 2 | 2 | **23** | ID (2026-11-08). EN 29,7/10,2/8,6 jt (sudut makan & mahal, bukan aturan → G). Lama pelatihan beda antar-sumber (2–5 th), pakai rumusan aman. Sumber kandidat: Wikipedia Fugu → rujukan, Taipei Times 2012, News24 2011 (lisensi koki Ginza dicabut) |
| Benih dunia di Svalbard | CN | Global Seed Vault menyimpan cadangan benih; penarikan pertama 2015 oleh ICARDA karena perang Suriah | 3 | 3 | 3 | 2 | 2 | 2 | 2 | **23** | EN (2026-11-08). Veritasium 5,9 jt. Jumlah beda: 130 kotak diminta vs 38.000 benih dikirim → sebut "ribuan sampel". Sumber: Crop Trust, Britannica |
| Korea "fan death" | CN | Keyakinan kipas angin di kamar tertutup bisa membunuh; peringatan KCPB 2006; tak ada bukti | 3 | 3 | 2 | 2 | 2 | 2 | 2 | **22** | ID (D+E jembatan ID: kipas angin, "masuk angin"). Kesehatan → sumber primer (rilis KCPB, studi kipas & panas ekstrem). Format MITOS/FAKTA. Sumber kandidat: Wikipedia Fan death → rujukan, Skeptoid #4287 |
| Bawa makanan ke Australia | AT | Biosecurity Act: makanan tak dilaporkan = denda (A$2.664 kasus McMuffin 2022); keset sanitasi untuk penumpang dari Indonesia saat wabah PMK 2022 | 3 | 3 | 2 | 2 | 2 | 2 | 2 | **22** | ID. Angka denda terbaru cek ke DAFF. Sumber: DAFF, CNN 2022, kumparan (turis ID) |
| Pulau Ular Brasil | TM | Ilha da Queimada Grande: kunjungan dibatasi, rumah ular golden lancehead endemik | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **22** | ID. Jenuh di EN (MrBeast, 33 jt). Angka "1 ular per m²" mitos → Dibuang/cek. Sumber kandidat: ICMBio, Instituto Butantan |
| Gua Kristal Naica | TM | Kristal gipsum ±11 m di gua ±58 °C; tambang dipompa, kini terendam lagi | 3 | 3 | 2 | 2 | 2 | 2 | 2 | **22** | EN. Sumber: García-Ruiz dkk. 2007 (Geology), National Geographic |
| Belanda di bawah laut | CN | ±26% wilayah di bawah permukaan laut; Deltawerken setelah banjir 1953 | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **22** | EN. TED-Ed 3,7 jt sudah pakai "why isn't it underwater" → sudut Room for the River. Jarak dengan Belanda di ID tak berlaku (beda channel) |
| Everest: kantong kotoran | AT | Sejak 2024 pendaki Everest & Lhotse wajib membeli kantong kotoran dan membawanya turun (Pasang Lhamu) | 3 | 3 | 2 | 2 | 2 | 2 | 2 | **22** | EN. Detail beda: kantong mulai dari camp di atas base camp (Kathmandu Post). Sumber: Kathmandu Post 2024, SCMP/BBC |
| Sungai mendidih Amazon | TM | Shanay-Timpishka, Peru: sungai panas ±90 °C karena panas bumi (Andrés Ruzo) | 3 | 3 | 3 | 2 | 2 | 2 | 1 | 22 | Cadangan EN (tema panas). Great Big Story 7,6 jt sudah pakai "kills anything" |
| Danau Nyos (+ Sinila Dieng) | TM | 1986: letusan CO₂ dari danau menewaskan ±1.700 orang; Sinila 1979 kasus serupa di Indonesia | 3 | 3 | 1 | 2 | 2 | 2 | 2 | 21 | ID. Tragedi → nada hormat, tanpa visual jenazah. Sumber: USGS, PVMBG (Sinila, cek korban) |
| Denda ngebut Finlandia | AT | Denda harian (day-fine) dihitung dari pendapatan; rekor >€100 rb | 3 | 3 | 1 | 2 | 2 | 2 | 2 | 21 | EN. Celah: sedikit video (Cheddar 0,34 jt). Sumber: hukum Finlandia, BBC |
| Panda milik Tiongkok | CN | Panda di luar Tiongkok disewa (kontrak ±10 th); Cai Tao & Hu Chun di TSI sejak 2017 | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 20 | ID. Biaya sewa ±US$1 jt/th baru satu sumber (IDX Channel) ⚠️. Nada netral (diplomasi). Sumber: Mongabay 2017, Medcom, Vox |
| Dubai hujan buatan | CN | UEA menyemai awan sejak 1990-an; banjir Apr 2024 dikaitkan (dibantah NCM) | 3 | 2 | 2 | 2 | 2 | 2 | 2 | 20 | ID (jembatan TMC BMKG/BRIN). Sumber: NCM UAE, BMKG |
| Brunei tanpa pajak penghasilan | CN | Tidak ada pajak penghasilan pribadi; ekonomi bertumpu migas | 3 | 2 | 3 | 2 | 2 | 2 | 1 | 20 | Cadangan ID. Sudut "migas habis" sudah dipakai TyoJB. Hindari politik monarki/hukum syariah |
| UK TV licence | AT | Wajib izin (berbayar) untuk menonton siaran TV langsung | 3 | 2 | 1 | 2 | 2 | 2 | 1 | 18 | Cadangan EN |
| Singapura NEWater | CN | Air minum daur ulang dari air limbah | 3 | 2 | 1 | 2 | 2 | 2 | 2 | 19 | Cadangan ID (belum masuk antrean) |
| Dibuang 2026-11-08 | — | Swedia hak berkemah (EN 30 rb), durian di MRT, toilet Singapura, makan di MRT, Kakaban (C=0), Kongo Gumi, nama bayi Islandia (EN 15 rb), Blood Falls, Danau pink, Surtsey, Cenote Angelita (narasi "mukjizat" hoaks beredar di ID — sensitif agama) | | | | | | | | | permintaan < 100 rb atau tanpa taruhan |

## Cara menambah topik
Tambah baris, jalankan `cek_topik.py` dengan kueri EN + ID, isi skor, urutkan. Topik yang sudah tayang dipindah ke
`series/<seri>.md` → "Daftar episode" dengan hasil views agar rubrik bisa dikalibrasi.

## Arsip — topik percobaan yang direset (2026-11-09)
Enam topik ini sempat jadi video percobaan lalu **diarsipkan tanpa diunggah** (pemilik mereset topik). Video & riset ada di
`arsip/2026-11-09-percobaan-dunia-negara/`. Boleh dipakai lagi kelak: skor ulang dengan rubrik 29 poin (termasuk H) dan pakai ulang riset bila masih berlaku.

| Channel | Seri | Topik | Skor lama (maks. 23) |
|---|---|---|---|
| Selayang Bumi | CN | Korea: tidur dengan kipas angin menyala bisa mati? ("fan death") (arsip 001-kipas-angin-korea) | 22 |
| Selayang Bumi | AT | Jepang: butuh lisensi untuk memotong satu ikan (fugu) (arsip 002-lisensi-ikan-buntal) | 23 |
| Selayang Bumi | TM | Pulau Ular, Brasil: pulau yang dilarang dikunjungi (arsip 003-pulau-ular-brasil) | 22 |
| Passport Doodle | CN | Norwegia menyimpan cadangan benih seluruh dunia di gunung es (arsip 004-svalbard-seed-vault) | 23 |
| Passport Doodle | AT | Everest: kotoranmu wajib dibawa turun (arsip 005-everest-kantong-kotoran) | 22 |
| Passport Doodle | TM | Gua Kristal Naica, Meksiko (arsip 006-gua-kristal-naica) | 22 |

## Riwayat perubahan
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
