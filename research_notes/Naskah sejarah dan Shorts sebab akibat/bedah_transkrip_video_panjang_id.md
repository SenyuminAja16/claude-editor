# Bedah transkrip video panjang sejarah/bencana berbahasa Indonesia (8–35 menit)

Riset empiris, 2026-11-12. Metode: pencarian YouTube lewat `yt-dlp ytsearch15` untuk 10 kueri Indonesia (Krakatau 1883, tsunami Aceh 2004, Hiroshima–Nagasaki, Titanic, Chernobyl, Pertempuran Surabaya 1945, Perang Dunia 2, "kisah sejarah bencana dunia", dll.), lalu subtitle otomatis bahasa Indonesia + metadata 19 video dari 14 channel diunduh dan diurai dengan skrip Python (`-I`) di luar folder unduhan. Angka views/suka/komentar adalah snapshot 2026-11-12. Semua teks verbatim di bawah berasal dari subtitle otomatis YouTube: **tanpa tanda baca, dengan salah-dengar** (mis. "Gunung Merapi" untuk Krakatau, "Roger verbic" untuk Rogier Verbeek, "Pacific Ngringo Fair" untuk Pacific Ring of Fire). Hitungan "?" karena itu diganti dengan hitungan **kata tanya** (apa/kenapa/gimana/siapa/pernah/kok/apakah/bagaimana). Satu video (Matahatipemuda) punya caption manual yang tidak lengkap; metriknya diambil dari subtitle otomatis.

Definisi metrik: WPM = total kata subtitle ÷ durasi penuh (termasuk musik/intro, jadi sedikit lebih rendah dari laju bicara murni). "Re-hook/menit" = jumlah tapi/ternyata/namun/bayangkan/padahal/sayangnya/justru/bahkan/nah per menit. "Angka/menit" = token berisi digit atau kata ribu/juta/ratus/persen per menit.

## 1. Video mana yang paling ditonton per topik, dan siapa channel-nya?

### Takeaway
Di hampir semua topik bencana/sejarah dunia, video Indonesia dengan views tertinggi adalah **Nadia Omara** (18,6 jt subscriber, format bicara-ke-kamera 22–35 menit) — kecuali Krakatau, yang dipuncaki **INVOICE INDONESIA** (8,76 jt, 18,7 menit, narasi datar gaya ensiklopedia). Channel "dokumenter naratif" (Kamar Film, Doczon, Matahatipemuda, Adrasa) ada di lapis 1,5–2,7 jt; channel baru/kecil dengan skrip bagus (Purwa Cerita, Jaya Edutainment 2, Geografyi) berhenti di 300–470 rb.

### Cited Findings
Tabel 19 video yang dibedah (urut views; WPM = kata/menit atas durasi penuh; "re-hook/mnt" dan "tanya/mnt" seperti definisi di atas):

| # | Channel (subs) | Judul | Views | Durasi | Upload | WPM | Re-hook/mnt | Tanya/mnt | Angka/mnt | Tipe pembuka | URL |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | INVOICE INDONESIA (1,77 jt) | Letusannya 30.000 kali dari Ledakan Bomb Atom Hiroshima, Inilah Krakatau | 8.759.267 | 18:42 | 2023-10-07 | 104 | 0,37 | 0,27 | 4,12 | Definisi ensiklopedis ("Krakatau … adalah sebuah kepulauan vulkanik") | https://www.youtube.com/watch?v=8ewISS_VukQ |
| 2 | Nadia Omara (18,6 jt) | PERISTIWA MELETUSNYA GUNUNG KRAKATAU | 7.474.705 | 35:13 | 2022-08-09 | 147 | 1,96 | 1,28 | 2,39 | Cold-open klip dari tengah video → salam → janji judul | https://www.youtube.com/watch?v=x7ty8tICXls |
| 3 | Nadia Omara | LETUSANNYA HAMPIR MELENYAPKAN SEMUA MANUSIA DI MUKA BUMI - GUNUNG TOBA | 4.894.392 | 22:28 | 2023-01-03 | 153 | 2,89 | 1,25 | 2,76 | Cold-open klip → salam | https://www.youtube.com/watch?v=mU-ZV4Pdctg |
| 4 | Nadia Omara | TSUNAMI ACEH - BENCANA ALAM BESAR YANG MENGGEMPARKAN DUNIA! | 3.837.155 | 29:47 | 2023-02-28 | 154 | 2,28 | 1,48 | 2,82 | Cold-open klip → salam | https://www.youtube.com/watch?v=bTEymJPxpFQ |
| 5 | Melawan Lupa Metro TV (391 rb) | Melawan Lupa - Krakatau, 27 Agustus 1883: Ketika Dunia Meledak | 3.765.268 | 22:58 | 2021-07-20 | 99 | 0,87 | 0,17 | 3,31 | 30 dtk musik, lalu stempel tanggal "Hampir 140 tahun lalu…" | https://www.youtube.com/watch?v=66popFpYNFY |
| 6 | Nadia Omara | SEJARAH KELAM BOM ATOM HIROSHIMA NAGASAKI | 3.508.944 | 31:30 | 2023-03-14 | 152 | 2,35 | 1,56 | 3,43 | Cold-open klip ("manusia menguap… bayangan hitam") → salam | https://www.youtube.com/watch?v=ncPFpSfxEFU |
| 7 | Adrasa ID (83,6 rb) | 20 Tahun Gempa Dan Tsunami Aceh 2004 Bencana Terbesar Dalam Sejarah Indonesia Gempa Bumi Megathrust | 2.742.571 | 16:11 | 2024-12-18 | 98 | 0,93 | 0,31 | 4,88 | Stempel tanggal + angka besar dalam 60 dtk | https://www.youtube.com/watch?v=q0Cr9G0PCA4 |
| 8 | Kamar Film (2,43 jt) | MEMAHAMI BENCANA DAHSYAT TSUNAMI ACEH 2004 | 2.081.361 | 30:02 | 2025-12-16 | 134 | 1,10 | 0,83 | 2,93 | In-medias-res adegan (laut surut, anak-anak berlari) | https://www.youtube.com/watch?v=g57XElZwDUg |
| 9 | Doczon (kini bernama "Agricultural News", 342 rb) | Detik-detik Musnahnya Kehidupan di Hiroshima - Full Documentary | 1.760.153 | 23:41 | 2026-02-05 | 109 | 1,01 | 0,59 | 1,60 | In-medias-res adegan pagi 6 Agustus | https://www.youtube.com/watch?v=0BvxDb7m3uQ |
| 10 | Nadia Omara | CHERNOBYL 1986 - BENCANA NUKLIR TERPARAH DI DUNIA! | 1.576.942 | 25:28 | 2024-04-14 | 162 | 2,87 | 1,18 | 3,53 | Cold-open klip → salam → disclaimer istilah | https://www.youtube.com/watch?v=WRg8HAY9XLM |
| 11 | Matahatipemuda (1,01 jt) | PERTEMPURAN SURABAYA 10 NOVEMBER 1945 \| SIAPA YANG MENANG? | 1.544.343 | 28:32 | 2022-11-11 | 85* | 0,35 | 0,04 | 2,42 | Stempel tanggal "25 Oktober 1945 … Mallaby mendarat" | https://www.youtube.com/watch?v=frUlsBbl_QE |
| 12 | Sepulang Sekolah (2,49 jt) | Letusan Terkeras Yang Pernah Terdengar! Lebih Dari Bom Hiroshima! Krakatau 1883 | 1.536.159 | 20:52 | 2024-07-24 | 145 | 2,92 | 1,39 | 3,98 | Angka pembanding (13.000× Little Boy) → iklan sponsor mnt 2–4 | https://www.youtube.com/watch?v=4N7J2hLdOO4 |
| 13 | Fajrul Fx (1,42 jt) | Bagaimana Kecelakaan Nuklir Terbesar di Dunia Terjadi (Chernobyl) | 982.109 | 22:59 | 2024-09-21 | 104 | 1,57 | 0,26 | 2,00 | Superlatif ("insiden paling besar dan paling parah") | https://www.youtube.com/watch?v=sc8lPAtwNbk |
| 14 | Nessie Judge (11,8 jt) | REUPLOAD! Ledakan CHERNOBYL… \| #HistoryTelling | 632.369 | 21:26 | 2025-07-02 | 144 | 2,24 | 0,89 | 5,18 | Klip arsip berita berbahasa Inggris → salam | https://www.youtube.com/watch?v=oUdT6Ro37TQ |
| 15 | Ruang Tengah (177 rb) | Beginilah Letusan Dahsyat Gunung Krakatau 1883 | 466.695 | 11:45 | 2023-12-25 | 95 | 0,51 | 0,34 | 4,77 | Definisi ensiklopedis | https://www.youtube.com/watch?v=pZpcVkP3www |
| 16 | Geografyi (556 rb) | Mengapa Tsunami Aceh 2004 Jauh Lebih Besar dari Perkiraan Ilmuwan? | 456.055 | 16:17 | 2026-07-22 | 126 | 0,37 | 0,55 | 1,97 | Stempel tanggal + "kejanggalan" ilmiah sebagai misteri | https://www.youtube.com/watch?v=dEkVxrusU_k |
| 17 | Purwa Cerita (5,76 rb) | Krakatau 1883 \| Seakan Dunia Hampir Berakhir \| Sejarah Nusantara | 452.591 | 21:11 | 2026-09-21 | 81 | 0,76 | 0,28 | 1,56 | In-medias-res sastra ("fajar terakhir yang damai") | https://www.youtube.com/watch?v=LNL8t3YO9mE |
| 18 | Jaya Edutainment 2 (356 rb) | Bagaimana Dahsyatnya Letusan Gunung Krakatau 1883? | 332.898 | 17:01 | 2026-09-06 | 108 | 1,29 | 0,18 | 1,94 | Stempel jam "27 Agustus 1883 pukul 10.02" + adegan perwira | https://www.youtube.com/watch?v=UR0ivkbIJ4k |
| 19 | Nessie Judge | PERTEMPURAN "SENGIT" SURABAYA! \| #HistorytellingJASMERAH | 247.598 | 16:55 | 2025-08-21 | 137 | 1,24 | 0,41 | 2,66 | Kutipan ultimatum Inggris + pidato Bung Tomo → salam | https://www.youtube.com/watch?v=vOOD3G5py20 |

\* Matahatipemuda: banyak jeda musik/klip, WPM atas durasi penuh jadi rendah.

Video lain yang muncul di pencarian tapi tidak dibedah (sebagai konteks persaingan): Nadia Omara "ASAL USUL PERANG DUNIA 2" 3,17 jt (29 mnt); Nadia Omara "ASAL USUL DIPERINGATINYA HARI PAHLAWAN" 804 rb; Matahatipemuda "BANJIR DARAH DI SURABAYA" 1,88 jt (50 mnt) dan "Pearl Harbor 1941" 1,51 jt (37 mnt); Kok Bisa "Merdeka atau Mati" 1,09 jt (7 mnt); Nessie Judge "Teori TERSER4M kapal TITANIC" 5,5 jt (19 mnt, bukan sejarah murni tapi teori konspirasi); INSOMNIA FILM "Alur Cerita Film Titanic" 5,66 jt; Nadia Omara "RMS TITANIC DAN KONSPIRASINYA" 1,57 jt; Fajrul Fx "Elephant Foot Chernobyl" 1,84 jt (12 mnt); Doczon "Bagaimana PD II Mengubah Sejarah Dunia" 699 rb (37 mnt). — sumber: hasil `yt-dlp ytsearch15` pada 2026-11-12 (kueri: "letusan krakatau 1883 sejarah", "tsunami aceh 2004 kisah", "bom hiroshima nagasaki sejarah", "tenggelamnya titanic kisah", "tragedi chernobyl kisah", "pertempuran surabaya 10 november 1945 kisah", "sejarah perang dunia 2 kisah", "kisah sejarah bencana dunia").

Distribusi channel (40 unggahan terbaru, `--flat-playlist`, 2026-11-12):
- INVOICE INDONESIA: 40 video terbaru semuanya pertanyaan geografi "Kenapa/Mengapa…" 10–20 menit, views 13 rb – 1,1 jt. Video Krakatau 8,76 jt (2023) adalah **outlier ~8× di atas video terbaiknya sekarang** — https://www.youtube.com/channel/UCDg1bjGQOONSRmRSOyTYMdA/videos
- Nadia Omara: seri horor KHW 11–107 jt per episode; seri sejarah/bencana/kriminal 1,4–5,3 jt; Krakatau 7,47 jt adalah yang tertinggi di luar horor. Dalam video Chernobyl ia sendiri mengatakan slot Selasa (non-horor) "paling kecil penontonnya" — https://www.youtube.com/channel/UCbX_TueacKEifdw8lAjARNQ/videos ; https://www.youtube.com/watch?v=WRg8HAY9XLM (menit 24–25)
- Kamar Film: 127 rb – 2,2 jt, durasi 20–45 menit, campuran sains/sejarah/kriminal — https://www.youtube.com/channel/UCn7Ohm5Dv7uKdODpjVo0xSQ/videos
- Matahatipemuda: 6 rb – 4,8 jt (Trisakti 1998 4,8 jt, 21 mnt), mayoritas 30–50 menit perang/konflik — https://www.youtube.com/channel/UCq-lW-etE92UZPn0u6Sfngw/videos
- Sepulang Sekolah: 195 rb – 3,4 jt, 15–23 menit, sebagian besar isu aktual, bukan sejarah — https://www.youtube.com/channel/UCfQHaUbD0oEBH_FRYHE5qIg/videos

### Inferences
- Puncak views per topik ditentukan lebih oleh **ukuran channel + usia unggahan** daripada kualitas naskah: 4 dari 6 video teratas adalah Nadia Omara (18,6 jt subs, unggahan 2022–2023). Perbandingan antar-channel karena itu lemah; perbandingan **dalam-channel** (Nadia ×5, Nessie ×2) lebih bisa dipercaya.
- Krakatau 1883 adalah topik dengan "permintaan" terbesar di sampel ini: dua video >7 jt, plus 3,77 jt (TV), 1,5 jt, dan tiga video 2026 dari channel kecil (333–453 rb dalam 2–3 bulan). Tsunami Aceh menyusul (3,8 jt; 2,7 jt dari channel 83 rb subs; 2,1 jt).

### Gaps
- yt-dlp tidak memberi retensi/CTR, jadi "views" di sini adalah akumulasi sejak unggah; video 2022–2023 tidak sebanding langsung dengan video 2026.
- Judul beberapa video ditampilkan YouTube dalam terjemahan Inggris otomatis (mis. Jaya Edutainment, Doczon); judul asli diambil dari metadata saat mengunduh.

## 2. Bagaimana mereka membuka (15 dan 30 detik pertama, verbatim)?

### Takeaway
Ada empat tipe pembuka di sampel: (a) **cold-open klip dari klimaks + salam + janji judul** (semua Nadia Omara; Nessie Judge dengan klip arsip/kutipan), (b) **definisi ensiklopedis datar** (INVOICE, Ruang Tengah), (c) **stempel tanggal/jam lalu langsung adegan** (Adrasa, Jaya, Matahatipemuda, Melawan Lupa, Geografyi), (d) **in-medias-res sinematik** tanpa tanggal di kalimat pertama (Kamar Film, Doczon, Purwa). Dua video terbesar memakai tipe (b) dan (a) — jadi tidak ada satu tipe pembuka yang "menang"; yang konsisten di 10 besar adalah **angka/klaim superlatif muncul sebelum detik ke-60**.

### Cited Findings
Verbatim 0–15 dtk / 15–30 dtk (subtitle otomatis, tanpa tanda baca):
- INVOICE (8,76 jt): 0–15 "rrakatao atau Rakata atau yang secara internasional lebih dikenal dengan nama krakatoa adalah sebuah kepulauan" / 15–30 "vulkanik yang masih aktif yang terletak di perairan selat Sunda antara pulau Jawa dan Sumatera secara administrasi krakataau masuk ke dalam wilayah kabupaten lambung selatan provinsi lambung". Menit 1 masih status cagar alam 1921/1980/1991. Deskripsi video = kalimat pertama naskah. — https://www.youtube.com/watch?v=8ewISS_VukQ
- Nadia Omara Krakatau (7,47 jt): 0–15 "suara longsornya pemekaran itu enggak besar waktu sampai-sampai menimbulkan suara ledakan yang terdengar ke pedalaman Australia dan Inggris Wah hebat sangat kroto berkata Terima kasih sudah klik video ini Oke wajah di malam Rabu ini seperti biasa aku akan kembali" / 15–30 "menceritakan satu cerita sejarah yang terjadi di Indonesia yaitu tentang letusan Gunung [Krakatau] pada tahun 1883 yang tercatat sebagai salah satu letusan terbesar dalam sejarah saking besarnya letusan ini juga menyebabkan tsunami" / 30–60 "…sampai satu tahun pasca letusan Masih ditemukan jenazah mengapung dan terdampar sampai Afrika … penasaran kalian dengan kronologi lengkapnya jadi tanpa berlama-lama [kita langsung masuk]". — https://www.youtube.com/watch?v=x7ty8tICXls
- Nadia Omara Hiroshima (3,51 jt): 0–15 "dan menyebabkan ada banyak sekali orang di radius ledakan langsung menguap wak kebayang gak kalian manusia itu loh sampai menguap dan cuma menyisakan bayangan hitam yang nempel di jalan itu kayak gitu terima" / 15–30 "kasih sudah klik video ini Oke jadi di malam Rabu ini seperti biasa aku akan membawakan satu cerita sejarah tentang peristiwa yang sangat-sangat mematikan yang pernah terjadi di Jepang pada tahun 1945". — https://www.youtube.com/watch?v=ncPFpSfxEFU
- Nadia Omara Aceh (3,84 jt): 0–15 "gempa besar tadi Wa menyebabkan Dasar Laut Pun mengalami kenaikan beberapa meter secara vertikal alhasil kenaikan tersebut pun membuat air laut seketika tumpah … Terima kasih sudah klik video ini Oke jadi di malam Rabu"; 30–60 "diawali dengan gempa tektonik berkekuatan 9,3 skala Richter sekitar 30 menit kemudian datang menyusul gelombang tsunami setinggi 30 m dan kalian tahu energi yang dikeluarkan oleh tsunami ini sejumlah 2 kali lipat lebih besar dari total energi semua bahan peledak yang pernah dipakai selama Perang Dunia Kedua kebayang enggak kalian". — https://www.youtube.com/watch?v=bTEymJPxpFQ
- Nadia Omara Toba (4,89 jt): 0–15 "yang meliputi langit setinggi lebih dari 50 km di atas permukaan air laut atau menutupi lapisan atmosfer sehingga mengakibatkan bumi ini jadi apa gelap total"; 15–30 "…aku akan kembali lagi membawakan sejarah tentang letusan gunung berapi yang paling dahsyat yang pernah terjadi di muka bumi ini saking dahsyatnya … hampir memusnahkan umat manusia". — https://www.youtube.com/watch?v=mU-ZV4Pdctg
- Nadia Omara Chernobyl (1,58 jt): 0–15 "hanya dalam hitungan detik tubuh reaktor 4 nih mulai meleleh … ledakan kedua juga jauh lebih dahsyat terjadi"; 30–60 berisi **disclaimer** "di video ini nanti akan ada banyak kali istilah dan juga penjelasan ilmiah yang berkaitan dengan nuklir yang mungkin masih asing". — https://www.youtube.com/watch?v=WRg8HAY9XLM
- Adrasa (2,74 jt): 0–15 kosong (musik); 15–30 "pagi hari 26 Desember 2004 Indonesia dan belasan negara lainnya di Asia dan di Afrika dihantam bencana yang dahsyat"; 30–60 "9,3 magnitudo di zona megathrust dan tsunami setinggi 30 M menghantam dan menewaskan lebih dari 220 [ribu] jiwa di 15 negara bencana ini disebut sebagai bencana terbesar dan paling mematikan yang terjadi di abad 21". — https://www.youtube.com/watch?v=q0Cr9G0PCA4
- Kamar Film (2,08 jt): 0–30 kosong (musik/judul); 30–60 "Pada pagi hari di tanggal 26 Desember 2004, laut di Aceh tiba-tiba surut begitu jauh hingga karang-karang yang selama ratusan tahun tersembunyi akhirnya terlihat. Anak-anak berlari ke dasar laut yang mengering. Orang dewasa terpana dan sebagian lagi sibuk memotret … Tidak ada sirine, tidak ada peringatan, tidak ada suara apapun yang mengatakan lari sekarang. Dan inilah bagian kontroversinya." — https://www.youtube.com/watch?v=g57XElZwDUg
- Doczon (1,76 jt): 0–15 "Pagi hari di tanggal 6 Agustus tahun [1945]"; 15–30 "matahari naik perlahan di ufuk timur Jepang menembus awan tipis musim panas yang menggantung di atas kota Hiroshima. Kala itu, Hiroshima bukanlah kota yang ramai seperti Tokyo dan Osaka."; 30–60 "…populasi sekitar 350.000 jiwa. Tidak ada yang istimewa di pagi itu. Hanya hari Senin biasa … Tetapi tidak ada yang tahu bahwa di langit biru yang tampak damai itu, sebuah pesawat pengebom tunggal tengah mendekat dari selatan." — https://www.youtube.com/watch?v=0BvxDb7m3uQ
- Sepulang Sekolah (1,54 jt): 0–15 "dan dikenal sebagai suara terkeras yang pernah didengar dalam sejarah dan ini ledakan Krakatau ini ini tuh 13.000 kali lebih kuat daripada bom nuklir little boy"; 15–60 kait ke episode lama (tahun 536) lalu "tapi ternyata selain tahun itu Krakatau tuh pernah meletus lagi loh"; menit 2–4 iklan ShopBack. — https://www.youtube.com/watch?v=4N7J2hLdOO4
- Jaya Edutainment 2 (333 rb): 0–15 "27 Agustus 1883 pukul 10.02 pagi di tengah Selat Sunda sebuah gunung api bukan sekedar letusan"; 15–30 "kali ini Krakatau benar-benar hancur suara ledakannya terdengar hingga ribuan kilometer jauhnya di sebuah pos terpencil seorang perwira bahkan mengira suara itu berasal dari tembakan meriam"; 30–60 "tapi dia keliru … namun ledakan itu bukanlah akhir … sesuatu yang jauh lebih mematikan datang dinding air setinggi puluhan meter". — https://www.youtube.com/watch?v=UR0ivkbIJ4k
- Purwa Cerita (453 rb): 0–30 "Pada pagi hari tanggal 26 Agustus tahun [1883] permukaan laut Selat Sunda begitu nampak lebih tenang, hampir terasa janggal. Namun para nelayan tetap mengembangkan layar"; 30–60 "…tidak seorang pun tahu bahwa ini adalah fajar terakhir yang damai sebelum letusan paling dahsyat yang pernah tercatat". — https://www.youtube.com/watch?v=LNL8t3YO9mE
- Geografyi (456 rb): 0–15 "Pada 26 Desember 2004, gempa besar di lepas pantai Sumatera sebenarnya langsung tercatat oleh jaringan seismograf dunia"; 30–60 "muncul satu kejanggalan besar … tsunami seharusnya tidak tumbuh sebesar itu. Ada sesuatu yang belum masuk dalam perhitungan mereka. Lalu, bagaimana model ilmiah bisa meleset sejauh itu". — https://www.youtube.com/watch?v=dEkVxrusU_k
- Nessie Judge Surabaya (248 rb): 0–30 membacakan ultimatum Inggris lalu pidato Bung Tomo ("Lebih baik kita hancur lebur daripada tidak merdeka. Merdeka."), baru "Hei guys, it's Nessie and welcome back". — https://www.youtube.com/watch?v=vOOD3G5py20
- Matahatipemuda (1,54 jt): 0–15 "Pada tanggal 25 Oktober 1945 pasukan Inggris India yang tergabung dalam pasukan AFNEI pimpinan Jenderal AWS Mallaby mendarat di Surabaya". — https://www.youtube.com/watch?v=frUlsBbl_QE
- Melawan Lupa Metro TV (3,77 jt): 0–30 hanya musik ("hai hai"); 30–60 "hampir 140 tahun lalu sebuah letusan dahsyat yang mengguncang dunia terjadi … senin pagi tanggal 27 Agustus 1883". — https://www.youtube.com/watch?v=66popFpYNFY
- Waktu kemunculan **kata tanya pertama** (detik): Sepulang Sekolah 2, Toba 9, Aceh-Nadia 20, Hiroshima-Nadia 25, Ruang Tengah 34, Purwa 44, Geografyi 48, Chernobyl-Nadia 81, Kamar Film 82, Fajrul 86, INVOICE 86, Jaya 112, Matahatipemuda 122, Nessie-Chernobyl 140, Doczon 154, Adrasa 225, Melawan Lupa 483, Nessie-Surabaya 554 (hitungan skrip atas subtitle; "pernah" dihitung sebagai kata tanya).
- Waktu **angka pertama**: semua 19 video menyebut angka (tahun/jumlah/magnitudo) sebelum detik ke-60 kecuali Melawan Lupa (musik 30 dtk) — hitungan skrip.

### Inferences
- Pola Nadia Omara yang konsisten di semua lima video: ±10 detik klip "spoiler" dari bagian paling mengerikan, **baru** salam dan janji ("penasaran kalian dengan kronologi lengkapnya? tanpa berlama-lama kita langsung masuk"). Ini pembuka tipe trailer, bukan tipe pertanyaan.
- Video narasi (tanpa wajah) yang paling ditonton (INVOICE, Adrasa) justru paling "datar": definisi atau tanggal + angka. Artinya pembuka sinematik bukan syarat views tinggi di genre ini; yang tampak lebih berpengaruh adalah judul/thumbnail + topik (lihat bagian 8).
- "Pernahkah kamu…" tidak dipakai di satu pun pembuka sampel. "Bayangkan" muncul di dalam tubuh video (Nadia, Jaya, Geografyi), bukan di pembuka.

### Gaps
- Tidak bisa mengukur retensi 30 detik pertama, hanya teksnya.

## 3. Seberapa cepat mereka bicara (WPM) dan berapa panjang videonya?

### Takeaway
Dua kelompok jelas: **bicara-ke-kamera 145–162 WPM** (Nadia Omara, Nessie Judge, Sepulang Sekolah) vs **narasi voice-over 81–134 WPM** (INVOICE 104, Adrasa 98, Melawan Lupa 99, Fajrul 104, Jaya 108, Doczon 109, Geografyi 126, Kamar Film 134, Purwa 81). Durasi 10 video teratas: 16–35 menit, median ±25 menit; tidak ada yang di bawah 16 menit.

### Cited Findings
- WPM dan durasi per video: lihat tabel bagian 1 (sumber: hitungan kata subtitle otomatis ÷ durasi metadata yt-dlp).
- Jumlah kata total: Nadia Krakatau 5.184 kata/35 mnt; Nadia Hiroshima 4.773; Nadia Aceh 4.595; Nadia Chernobyl 4.118; Kamar Film 4.022/30 mnt; Sepulang Sekolah 3.026/21 mnt; Nessie Chernobyl 3.096; Doczon 2.583/24 mnt; Fajrul 2.386; Melawan Lupa 2.277; INVOICE 1.942/18,7 mnt; Geografyi 2.050/16 mnt; Jaya 1.836/17 mnt; Purwa 1.720/21 mnt; Adrasa 1.590/16 mnt; Ruang Tengah 1.110/11,7 mnt.
- Kata dalam 60 detik pertama: Nadia Toba 178, Chernobyl 165, Sepulang Sekolah 151, Aceh/Hiroshima 141, Krakatau 139, Nessie 135/124, Geografyi 112, Doczon 92, Jaya 91, Fajrul 89, Ruang Tengah 86, INVOICE 77, Matahatipemuda 76, Adrasa 74, Kamar Film 70, Purwa 65, Melawan Lupa 42.
- Dalam-channel Nadia: durasi 35:13 (7,47 jt) > 22:28 (4,89 jt) > 29:47 (3,84 jt) > 31:30 (3,51 jt) > 25:28 (1,58 jt) — tidak ada hubungan monoton antara durasi dan views; videonya yang terpanjang justru tertinggi. — https://www.youtube.com/channel/UCbX_TueacKEifdw8lAjARNQ/videos
- Pencarian Krakatau: video 5 menit (Zine ID, 1,08 jt) dan 8 menit (Kompas.com, 507 rb) kalah jauh dari 18–35 menit (8,76 jt / 7,47 jt / 3,77 jt). — hasil `ytsearch15:letusan krakatau 1883 sejarah`.

### Inferences
- Untuk voice-over tanpa wajah, kisaran 100–135 WPM adalah norma pasar; di atas 140 WPM hanya dipakai host yang tampil di kamera. Naskah 18 menit di ±105 WPM berarti sekitar 1.900–2.000 kata (INVOICE), di 130 WPM sekitar 2.300 kata.
- Durasi 16–30 menit tampak sebagai "zona nyaman" penonton genre ini; video pendek (<8 menit) dari media besar pun kalah.

### Gaps
- WPM dihitung atas durasi penuh termasuk musik/intro; laju bicara murni Purwa/Matahatipemuda/Melawan Lupa sedikit lebih tinggi dari angka tabel.

## 4. Bagaimana kronologi disusun, dan kapan tokoh nyata diperkenalkan?

### Takeaway
Hampir semua video >1 jt memakai struktur yang sama: **konteks geologis/politik dulu (menit 1–7), peristiwa utama baru "terjadi" di menit 7–10 (video 17–23 mnt) atau menit 13–20 (Nadia 30–35 mnt), lalu dampak global, korban, jejak hari ini, penutup**. Tokoh nyata dipakai sebagai **saksi mata** (Verbeek, Kapten Lindemann, Cut Putri, Dyatlov/Akimov) dan diperkenalkan setelah konteks selesai, bukan di pembuka — kecuali Doczon/Jaya/Purwa yang memulai dari adegan tak bernama ("seorang perwira", "para nelayan").

### Cited Findings
- INVOICE Krakatau (8,76 jt): mnt 0–1 definisi + status cagar alam; 2–3 dampak iklim dan perbandingan Toba/Tambora; 4–6 Krakatau purba 535 M; 7 letusan 1680; **8 "Puncak letusannya sendiri terjadi pada tanggal 27 Agustus"** (tanggal kunci pertama 07:46 "20 Mei", 08:05 "27 Agustus"); 9–10 suara/tekanan/abu 80 km; 11 korban resmi; 12 awan noctilucent; 13–18 Anak Krakatau, VEI, Toba/Samalas. Tidak ada satu pun tokoh bernama. — https://www.youtube.com/watch?v=8ewISS_VukQ
- Nadia Omara Krakatau (7,47 jt): mnt 1–2 Ring of Fire; 3–7 Krakatau purba, tahun 536, Pustaka Raja Purwa; **08:09 "meletus pada tanggal 26 sampai 27"**; 08:21–08:30 "letusan itu meninggalkan banyak catatan harian ada juga saksi mata … oleh seorang ahli geologi dari Belanda yang bernama [Rogier Verbeek] … seorang ilmuwan yang juga merupakan salah satu korban selamat"; 13:35 "20 Mei" (fase awal); 14:40 "Kapten Lindemann … menyewa kapal uap [Loudon]"; 19–22 hari H (26 Agt jam 10, tsunami, korban); 27–32 kisah kapal Loudon dan kaptennya; 33 "bagian mana yang paling kalian suka"; 34 ringkasan; 35 CTA. — https://www.youtube.com/watch?v=x7ty8tICXls
- Nadia Omara Aceh (3,84 jt): mnt 1–4 lempeng, subduksi, 246 tsunami di Indonesia; 04:23 "26 Desember" pertama; 5–8 gempa, energi 1.500 bom Hiroshima, gelombang 9 m–30 m; **09:17 "kita masuk ke kesaksian Mbak Cut Putri … salah satu korban selamat"**; 9–22 (13 menit!) kisah Cut Putri: datang dari Jakarta untuk resepsi kerabat, suara aneh, naik ke lantai atas, takbir, doa "kalau saya mati saya menitipkan [rekaman]", nomor telepon di HP; 23–28 jejak (kapal PLTD, museum), kerusakan hektar, korban, bantuan USS Abraham Lincoln; 24:21 Menkes Siti Fadilah untuk angka korban; 29 refleksi dan doa. — https://www.youtube.com/watch?v=bTEymJPxpFQ
- Nadia Omara Hiroshima (3,51 jt): 1–9 latar PD II dari Hitler (02:59) dan invasi Jepang, Pearl Harbor (08); 10:44 Kaisar Hirohito; 11 "Apakah Jepang menyerah?"; 13 kamikaze; 15–17 Operation Downfall, perkiraan 1 juta tentara, Truman (17:22); 18–20 alasan target; **20:43 "6 Agustus"**; 21:38 Mayor Charles [Sweeney]/Kapten George [Marquardt]; 22–24 ledakan, hujan hitam; 24:43 "9 Agustus"; 27 korban; 29 akhir perang; 30–31 refleksi. — https://www.youtube.com/watch?v=ncPFpSfxEFU
- Nadia Omara Chernobyl (1,58 jt): 1–4 Perang Dingin; 04:50 Menteri Energi Bryukhanov; 5–13 cara kerja PLTN, RBMK, genset, uji coba; **14:51 "26 April"**; 15–19 batang kendali, uap, ledakan; 20–23 korban (31, 350.000 pengungsi, WHO 6,6 jt terpapar); 24 "poin positif"; 25 curhat soal slot Selasa + CTA. — https://www.youtube.com/watch?v=WRg8HAY9XLM
- Adrasa (2,74 jt), chapters resmi: 0:00 Intro; 1:41 Kronologi Bencana; 4:45 Kekuatan Gempa dan Tsunami; 7:45 Kehancuran; 10:56 Negara-negara Terdampak; 13:06 Aksi Kemanusiaan; 14:11 Pelajaran; 15:50 Penutup. Tidak ada tokoh bernama; "para ilmuwan" 06:32. — https://www.youtube.com/watch?v=q0Cr9G0PCA4
- Kamar Film (2,08 jt): 0–11 adegan hari H dengan atribusi sumber berjalan ("Menurut saksi mata yang dihimpun Tempo", "Serambi Indonesia mencatat", "Kompas menambahkan"); **12:08 "Namun untuk benar-benar memahami mengapa kehancuran sebesar itu bisa terjadi, kita terlebih dahulu perlu…"** → 12–17 mekanisme lempeng/megathrust; 17–22 reaksi warga, komunikasi putus; 23–25 bantuan internasional; 25–30 dampak sosial jangka panjang (Helsinki, tata ruang, museum). Saksi tidak diberi nama; sumber media yang diberi nama. — https://www.youtube.com/watch?v=g57XElZwDUg
- Doczon (1,76 jt): 0–2 pagi Hiroshima, "pesawat pengebom tunggal", Enola Gay, bom 3 m 4 ton; 02 Mayor Thomas Ferebee; 4–8 cahaya, bayangan, sungai mayat; 9 energi 15 kt; 16 kremasi; 17 hujan hitam; 19:41 Hirohito menyerah; 20–23 pendidikan damai, keajaiban ekonomi. Hanya 2 tahun disebut sepanjang video (1500-an dan 1945) — narasi hampir tanpa tanggal. — https://www.youtube.com/watch?v=0BvxDb7m3uQ
- Sepulang Sekolah (1,54 jt): 0–1 hook; 2–4 iklan; 5 Ring of Fire; 6–7 kaldera, Krakatau purba 416 M; 08 "meletus lagi di tahun 1883"; **09:15 "20 Mei", 09:46 "27 Agustus"**; 10–12 empat ledakan; 13–14 desibel (85 dB vs 310 dB, "gendang telinga pecah"); 15 tsunami korban; 16 barograf; 17 pemadam kebakaran dipanggil karena langit merah; 18 warna langit; 19 pembanding Toba; 20 penutup. — https://www.youtube.com/watch?v=4N7J2hLdOO4
- Jaya Edutainment 2 (333 rb): 00:02 "27 Agustus 1883 pukul 10.02" (cold open), 1 tsunami 36.000 tewas; 2–3 Selat Sunda jalur pelayaran, tiga puncak; 4 "tenang dua abad"; 04:41 "20 Mei"; 5 "manusia terbiasa dengan bahaya yang tidak langsung menimbulkan korban"; 6 air bertemu magma; 07:16 "27 Agustus" (kedua kali, kronologi penuh); 8 runtuh ke kaldera; 9 "Ledakan bukanlah penyebab utama korban"; 10 "Bayangkan gelombang setinggi gedung 10 lantai"; 11 korban; 12 Munch; 13:38 Rogier Verbeek; 14–16 Anak Krakatau, pesan waspada. — https://www.youtube.com/watch?v=UR0ivkbIJ4k
- Purwa Cerita (453 rb): 0–1 fajar 26 Agustus; 1–3 Verbeek/1680; 4–6 fase Mei–Agustus "seperti neraka", "seperti dewa yang sedang murka"; **07:01 tsunami pertama ke Teluk Betung**; 10–12 korban (1.000 tewas seketika; "statistik resmi Hindia Belanda 36.417 … tetapi banyak sejarawan meyakini angka lebih besar"); 12 kutipan saksi "Kami melihat mayat manusia dan hewan"; 16–18 Anak Krakatau; 19 "cerita-cerita kecil yang terselip di antara angka-angka besar korban jiwa. Kisah seorang anak yang ditemukan…". Tokoh: Kapten Lindeman, Alexander Patrick Cameron, Edvard Munch (sebutan menit 1–13). — https://www.youtube.com/watch?v=LNL8t3YO9mE
- Nessie Judge Surabaya (248 rb), chapters: 1:53 Perobekan Bendera Hotel Yamato; 3:44 Datangnya AFNEI; 5:26 Pecahnya Pertempuran; 14:38 Jejak Perjuangan. Tokoh: Soekarno, Plugman, Mallaby (09:17 kematiannya), Muhammad Toha 19 tahun. — https://www.youtube.com/watch?v=vOOD3G5py20
- Matahatipemuda (1,54 jt) chapters: 0:00 Prologue; 1:41 Intro; 2:54 Background; 4:45 "Bad aim of NICA troops"; 5:50 Yamato; 7:04 AFNEI; 7:52 Penyitaan senjata; 9:29 Resolusi Jihad NU; 10:51 Inggris ingkar; 14:14 Tiga hari pertempuran; 16:19 Gencatan; 17:15 Kematian Mallaby; 18:59 Ultimatum; 21:42 Pidato Bung Tomo; 23:26 Pertempuran 10 Nov; 25:33 Siapa yang menang?; 27:37 Kondisi Surabaya setelahnya. — https://www.youtube.com/watch?v=frUlsBbl_QE

### Inferences
- "Peristiwa utama" ditunda sampai ±40 % durasi di video Nadia (Krakatau 08:09 dari 35 mnt untuk tanggal, hari-H sebenarnya 19–22 mnt; Hiroshima 20:43 dari 31 mnt; Chernobyl 14:51 dari 25 mnt) dan ±45 % di INVOICE/Sepulang Sekolah (menit 8–9 dari 18–21). Konteks panjang ternyata tidak menghalangi views tinggi — asal pembuka sudah membocorkan klimaks (Nadia) atau judul sudah menjanjikan angka (INVOICE).
- Tokoh nyata dipakai sebagai **alat sudut pandang untuk hari-H**, bukan sebagai protagonis sepanjang video: Nadia Aceh memberi 13 menit (44 % video) untuk satu saksi (Cut Putri) dan itu videonya yang paling tinggi komentar/like di antara non-Krakatau (97,5 rb like, 3,9 rb komentar vs Hiroshima 74 rb/3,3 rb). Nadia Krakatau memberi ±5 menit untuk kapal Loudon/Kapten Lindemann. Ini cocok dengan pendekatan "cerita lewat tokoh nyata bersumber".
- Video yang tanpa tokoh sama sekali (INVOICE, Adrasa, Ruang Tengah) tetap bisa besar, tapi dua yang besar itu bersandar pada **judul angka + topik permintaan tinggi + momentum tanggal (20 tahun Aceh)**.

### Gaps
- Nama tokoh di subtitle otomatis sering rusak; daftar tokoh di atas sudah diverifikasi secara konteks tapi tidak dicek ulang ke video.

## 5. Bagaimana korban jiwa dan penjelasan mekanisme ditangani? Analogi apa yang dipakai?

### Takeaway
Angka korban disebut **cepat dan konkret** di video voice-over (Adrasa: 220.000 dan 170.000 sebelum detik 70; Jaya 36.000 di menit 1; Ruang Tengah 36.000 di 01:25), sementara host-ke-kamera menunda angka ke sepertiga akhir dan sering menyertakan **ketidakpastian sumber** ("banyak kali sumber mencatat jumlah korban yang berbeda-beda"). Mekanisme dijelaskan 3–6 menit di video bencana alam (lempeng → energi → gelombang) dan 10–15 menit di video Chernobyl; analogi favorit: **setara N bom Hiroshima**, **setinggi gedung 10 lantai/pohon kelapa**, **rem kendaraan/HP di-charge** untuk reaktor, **karpet ditarik** untuk sesar.

### Cited Findings
Korban:
- INVOICE: satu kali, 11:08 "jumlah resmi korban tewas akibat letusan gunung berapi tersebut yang dicatat [36.417]"; total 6 kata korban dalam 18 menit. — https://www.youtube.com/watch?v=8ewISS_VukQ
- Adrasa: 00:40 "menewaskan lebih dari 220 [ribu] jiwa di 15 negara"; 01:04 "diperkirakan 170.000 orang meninggal dan sebagian besar adalah warga Aceh"; 04:28 "pada pagi itu 40.000 orang [di Banda Aceh]"; 08 "Ribuan orang kehilangan keluarga mereka di hari itu seluruh Indonesia menangis"; 34 kata korban (terbanyak di sampel). — https://www.youtube.com/watch?v=q0Cr9G0PCA4
- Nadia Chernobyl: 20:17 "sebanyak 31 orang langsung meninggal di tempat katanya"; 22:52 "pada tahun 1995 pemerintah Ukraina mengatakan…"; 23:31 "banyak kali sumber mencatat jumlah korban yang berbeda-beda … menurut pemerintah sekian…". — https://www.youtube.com/watch?v=WRg8HAY9XLM
- Nessie Chernobyl: 14:35 "28 orang meninggal akibat paparan radiasi"; 15:09 "jumlah dari korban jangka panjangnya itu terus diperdebatkan, Guys. WHO tahun…"; mengutip jurnal "An Evaluation of Radiation Exposure Guidance for Military Operations". — https://www.youtube.com/watch?v=oUdT6Ro37TQ
- Purwa Cerita: 11:07 "Statistik resmi pemerintah Hindia Belanda mencatat bahwa sebanyak 36.417 jiwa meninggal dunia. Tetapi banyak sejarawan meyakini angka yang [sebenarnya lebih besar]"; 19:22 "cerita-cerita kecil yang terselip di antara angka-angka besar korban jiwa. Kisah seorang anak yang ditemukan di tengah…". — https://www.youtube.com/watch?v=LNL8t3YO9mE
- Melawan Lupa: 07:12 "korban tewas akibat letusan Krakatau ditaksir mencapai 35.500 orang mayoritas korban tewas diakibatkan dua gelombang besar tsunami"; 17:34 tsunami 2018 "sedikitnya 281 orang tewas dan 57 lainnya hilang". — https://www.youtube.com/watch?v=66popFpYNFY
- Nadia Aceh: angka korban ditunda ke 24:15–24:27 "menelan korban meninggal yang sangat-sangat sangat banyak … bisa kalian tebak berapa? Ibu Siti Fadilah Menteri Kesehatan Indonesia pada saat itu melaporkan…"; sebelumnya korban digambarkan lewat saksi: 16 "Mereka melihat rumah mobil pohon dan banyak sekali orang-orang ikut tergulung". — https://www.youtube.com/watch?v=bTEymJPxpFQ
- Doczon menggambarkan korban secara sensorik tanpa angka hingga menit 9: 04:44 "bayangan-bayangan yang tertinggal di tangga, jembatan atau dinding seolah jiwa mereka menolak untuk pergi"; 06:38 "tumpukan mayat yang hanyut dengan perlahan"; 10:45 "burung-burung pun jatuh mati"; 16:20 "Ribuan tubuh dibakar di taman". — https://www.youtube.com/watch?v=0BvxDb7m3uQ
- Matahatipemuda: 14:54 "kurang lebih 6.000 rakyat Indonesia meninggal dunia luka-luka dan hilang sedangkan pihak Inggris hanya 374 pasukan yang tewas" (perbandingan dua pihak). — https://www.youtube.com/watch?v=frUlsBbl_QE
- Nessie Surabaya: 14:17 "sekitar 20.000 rakyat Surabaya gugur … sebagian besar adalah warga sipil". — https://www.youtube.com/watch?v=vOOD3G5py20

Mekanisme (menit dengan ≥2 istilah mekanisme per menit, dari skrip):
- Nadia Aceh: menit 0–4, 7–8, 17 (lempeng, subduksi, 6–10 cm/tahun, energi) — penjelasan sebelum kisah saksi. — https://www.youtube.com/watch?v=bTEymJPxpFQ
- Nadia Toba: menit 3–8 (kaldera 90×27 km, tiga lempeng, supervolcano "kantong magma raksasa"). — https://www.youtube.com/watch?v=mU-ZV4Pdctg
- Nadia Chernobyl: menit 5–19 (±14 menit: hukum kekekalan energi, batu bara vs uranium, turbin, genset, batang kendali "ibarat kendaraan dia ini remnya", uap "satu tetes saja jadi uap apalagi sebanyak itu"). Ini video Nadia dengan views terendah di sampel. — https://www.youtube.com/watch?v=WRg8HAY9XLM
- Fajrul Fx Chernobyl: mekanisme hampir seluruh video (menit 0–22); "7 gram [uranium] … setara seperti batubara sebanyak 1 ton"; E=mc². — https://www.youtube.com/watch?v=sc8lPAtwNbk
- Nessie Chernobyl: menit 2–3, 6–10, 13, 16; "kalau ibarat HP nih, Guys, kalian mau ngecas udah di[100 %]…"; penutup mengaku "sesimpel mungkin yang sebenarnya a little bit more complicated than this". — https://www.youtube.com/watch?v=oUdT6Ro37TQ
- Kamar Film: menit 6–17 (12 menit, tapi dibagi: 6–11 deskripsi gelombang per kawasan, 12–17 megathrust). — https://www.youtube.com/watch?v=g57XElZwDUg
- Geografyi: menit 1–3, 6–11, 13–14; "Bayangkan sebuah karpet ditarik melewati permukaan miring"; "papan tebal yang dipaksa menekuk sedikit demi sedikit"; "Tsunami memang bukan satu ombak besar". — https://www.youtube.com/watch?v=dEkVxrusU_k
- INVOICE: hanya menit 8–9 dan 13–14; Hiroshima-Nadia: nyaris tidak ada mekanisme (hanya 21:22 "Uranium 235 seberat 64 kg"). — https://www.youtube.com/watch?v=8ewISS_VukQ ; https://www.youtube.com/watch?v=ncPFpSfxEFU

Analogi skala yang dipakai:
- "setara dengan 1500 bom atom Hiroshima" (Nadia Aceh 04:12; Adrasa 05:24; Doczon 09:40 untuk 15 kt); judul INVOICE "30.000 kali bom Hiroshima"; Sepulang Sekolah "13.000 kali little boy" (00:08). 
- "energi … 2 kali lipat lebih besar dari total energi semua bahan peledak yang pernah dipakai selama Perang Dunia Kedua" (Nadia Aceh 00:40).
- "Bayangkan gelombang setinggi gedung sekitar 10 lantai" (Jaya 10:00); "dinding air setinggi pohon kelapa" (Kamar Film 06:44); "gelombang setinggi 30 m" (Nadia Aceh, Adrasa, Melawan Lupa).
- "kalau kita ngedengerin suara lebih dari 85 desibel aja secara terus-menerus … [letusan] 310 desibel … gendang telinga langsung pecah" (Sepulang Sekolah 13–14, 20:40); "5000 KM Nah itu berarti dari Selat Sunda [sampai …]" (11:20).
- "Krakatau purba nih kayak mamaknya" (Nadia Krakatau 03:00); "kaliratu macam kuali besar" (07:00); "ibarat isi perutnya nih habis" (24:00).

### Inferences
- Pola angka korban: **sebut angka resmi + sumbernya + catatan bahwa angka sebenarnya diperdebatkan** (Purwa, Nadia Chernobyl, Nessie) — ini cara mereka tetap aman secara faktual sambil menambah efek "lebih besar dari yang tercatat".
- Mekanisme yang dalam (>10 menit, Chernobyl Nadia/Fajrul) berkorelasi dengan views lebih rendah dalam channel masing-masing; mekanisme 3–5 menit yang ditaruh **sebelum** kisah saksi (Nadia Aceh/Toba) ada di video yang lebih tinggi. Interpretasi: topik nuklir memang kurang laku di pasar Indonesia (semua Chernobyl ≤1,6 jt) — jadi bisa jadi efek topik, bukan panjang mekanisme.
- Analogi yang menang adalah analogi **perbandingan angka ke benda yang penonton sudah kenal** (bom Hiroshima, gedung 10 lantai, pohon kelapa, HP di-charge), bukan analogi ilmiah (karpet/papan) yang muncul di channel 456 rb.

### Gaps
- Tidak ada data retensi per segmen, jadi "mekanisme panjang menurunkan views" hanya korelasi dalam-channel dengan n=5.

## 6. Seberapa sering mereka "re-hook" (tapi/ternyata/namun/bayangkan/pertanyaan/cliffhanger)?

### Takeaway
Host-ke-kamera memakai kata-pengait **2–3 per menit** (Nadia 1,96–2,89; Sepulang Sekolah 2,92; Nessie 2,24) dan kata tanya 1,2–1,6 per menit; voice-over hanya **0,4–1,3 per menit** dan kata tanya 0,2–0,8. Dua video voice-over terbesar (INVOICE 0,37; Adrasa 0,93) adalah yang paling *jarang* re-hook — jadi frekuensi re-hook bukan prediktor views lintas format; ia ciri format bicara, bukan ciri video sukses.

### Cited Findings
- Rincian kata pengait (hitungan skrip atas subtitle):
  - Nadia Krakatau: tapi 21, nah 31, bahkan 9, justru 3, bayangkan 2, padahal 2; kata tanya apa 14, gimana 10, kenapa 7, pernah 7, kok 6.
  - Nadia Toba: nah 40, bahkan 9, tapi 6, ternyata 6; apa 22.
  - Nadia Aceh: nah 32, tapi 19, bahkan 8, ternyata 4; apa 26, pernah 7, kok 6, kenapa 4.
  - Nadia Hiroshima: nah 38, tapi 21, ternyata 8; apa 19, pernah 10, kenapa 5, gimana 5.
  - Nadia Chernobyl: nah 35, tapi 18, bahkan 8, ternyata 6; apa 12, gimana 6, kok 6.
  - Sepulang Sekolah: tapi 24, nah 20, bahkan 9, padahal 6; pernah 10, gimana 7, apa 6.
  - Nessie Chernobyl: tapi 22, nah 9, bahkan 7, ternyata 5, padahal 5; apa 9, gimana 4.
  - Kamar Film: namun 15, bahkan 9, justru 7 (tanpa "tapi/nah"); bagaimana 9, pernah 8, apa 5, mengapa 3.
  - Doczon: namun 9, bahkan 8, justru 3, tapi 3; pernah 8, apa 3.
  - Fajrul: tapi 15, nah 10, justru 5.
  - Adrasa: tapi 7, bahkan 5, sayangnya 2; pernah 5.
  - INVOICE: bahkan 5, namun 2; pernah 5. Jaya: bahkan 9, namun 6, justru 3. Purwa: bahkan 8, namun 7. Geografyi: bahkan 3, justru 2, bayangkan 1. Matahatipemuda: namun 8, bahkan 2.
- Garis waktu re-hook per menit (0 = tidak ada): Nadia Krakatau `1,2,4,1,0,4,2,5,3,4,3,1,6,2,1,1,2,1,1,1,4,0,0,2,0,1,4,1,2,4,2,1,0,2,1,0`; INVOICE `0,0,1,1,0,0,0,1,2,0,0,0,0,0,0,1,1,0,0`; Kamar Film `0,1,1,2,2,3,4,2,0,1,2,0,1,2,1,0,1,2,3,1,0,1,1,0,0,0,0,1,1,0`.
- Pertanyaan retoris yang dipakai Nadia untuk menyambung bagian: 11:00 Hiroshima "apa yang terjadi selanjutnya setelah dua kawannya itu tumbang Apakah Jepang menyerah"; 20:00 Krakatau "Nah kenapa mereka terpaku melihat laut karena…"; 24:15 Aceh "bisa kalian tebak berapa…". — https://www.youtube.com/watch?v=ncPFpSfxEFU ; https://www.youtube.com/watch?v=x7ty8tICXls
- Cliffhanger dalam voice-over: Kamar Film 00:55 "Dan inilah bagian kontroversinya"; Jaya 00:40 "namun ledakan itu bukanlah akhir … sesuatu yang jauh lebih mematikan datang" dan 09:08 "Ledakan bukanlah penyebab utama sebagian besar korban jiwa. Ada sesuatu yang jauh lebih berbahaya"; Geografyi 00:50 "Ada sesuatu yang belum masuk dalam perhitungan mereka"; Adrasa 04:59 "tapi kerusakan itu belum seberapa karena kerusakan yang sangat menghancurkan datang akibat…". — URL masing-masing di tabel.
- Sapaan langsung ke penonton: Nadia "wak/kalian/kebayang enggak kalian" (Hiroshima: "kebayang enggak kalian" setidaknya di 00:07, 10:23, 13:04); Sepulang Sekolah "lu/gua/anjir"; Nessie "Guys". Kamar Film/Doczon/Purwa/Adrasa nyaris tanpa sapaan.

### Inferences
- Dalam voice-over, re-hook efektifnya adalah **kalimat janji** ("inilah bagian kontroversinya", "bukan ledakan yang paling mematikan") 1–2 kali per segmen 3–5 menit, bukan kata "tapi/nah" yang sering. Pola Jaya (menit 0, 5, 9) dan Kamar Film (menit 0, 12) adalah contoh yang bisa ditiru untuk naskah tanpa wajah.
- "Bahkan" adalah kata eskalasi paling universal (muncul di 18/19 video, 3–9× per video) — dipakai untuk menumpuk fakta makin ekstrem.

### Gaps
- Tanda tanya tidak bisa dihitung di subtitle otomatis tanpa tanda baca (13/19 video).

## 7. Bagaimana mereka menutup (30 detik terakhir verbatim)?

### Takeaway
Tiga pola penutup: (a) **refleksi/doa + CTA panjang** (Nadia: "semoga kita selalu dalam lindungan Allah … Amin … klik like … notifikasi … subscribe … See you next video bye"), (b) **jejak hari ini + pesan waspada/pelajaran tanpa CTA keras** (Adrasa, Kamar Film, Jaya, Geografyi, Melawan Lupa, Doczon), (c) **pertanyaan ke komentar + request episode berikut** (Nessie, Sepulang Sekolah). Tidak ada video besar yang menutup dengan cliffhanger ke episode lain.

### Cited Findings
- INVOICE: "…yang lebih kita kenal dengan Danau Toba itulah tadi sedikit informasi rangkuman Sejarah dan beberapa fakta menarik tentang Gunung Krakatau Terima kasih sudah menonton dan tunggu video dari kami selanjutnya". (30 dtk terakhir masih membahas Toba sebagai pembanding VEI.) — https://www.youtube.com/watch?v=8ewISS_VukQ
- Nadia Krakatau: "…Anak Krakatau yang ada saat ini ya pun bisa meledak kapan [saja] oke kayak gitu ya kawan-kawan … Terimakasih banyak sudah menonton kalau kalian suka video ini klik like dan jangan lupa Comment di bawah … Klik tombol subscribe". Satu menit sebelumnya (33:00) ia bertanya "bagian mana yang paling kalian suka dari cerita ini". — https://www.youtube.com/watch?v=x7ty8tICXls
- Nadia Aceh: "…semoga juga saudara-saudara kita yang gugur dalam bencana ini mendapatkan tempat terbaik di sisinya serta keluarga yang kehilangan pun mendapatkan ketabahan dan juga Semoga kita semua bisa mengambil hikmah dari kejadian besar ini Amin ya robbal alamin … Terima kasih banyak yang sudah menonton kalau kalian suka video ini klik like-nya jangan lupa komen di bawah … nyalain notifikasinya … Klik tombol subscribe … See you next video bye". — https://www.youtube.com/watch?v=bTEymJPxpFQ
- Nadia Hiroshima: "…kita berdoalah semoga hal ini jangan sampai terjadi lagi dan seluruh manusia … hidup berdampingan dalam kedamaian Amin ya robbal alamin gimana Menurut kalian soal kisah ini bagian mana yang paling menarik Apakah kalian punya informasi tambahan atau pendapat yang berbeda tuangkan semua di kolom komentar". — https://www.youtube.com/watch?v=ncPFpSfxEFU
- Adrasa: "…tsunami Aceh mendorong pemerintah melakukan pengubahan dalam sistem peringatan dini pendidikan bencana dan infrastruktur dalam mencegah korban massal di masa depan demikian video kali ini semoga bermanfaat mohon maaf jika ada kesalahan baik dalam penulisan atau pengucapan kritikan dan saran silakan tinggalkan di komentar". — https://www.youtube.com/watch?v=q0Cr9G0PCA4
- Kamar Film: "Museum Tsunami Aceh, kapal PLTD, dan perahu yang tersangkut di atap rumah di Lampulo menjadi penanda visual dari identitas baru Aceh … Pada akhirnya dampak sosial jangka panjang tsunami adalah cerita tentang manusia yang mencoba menyusun kembali dunianya setelah dunia itu diambil dalam hitungan menit. Dan Aceh hari ini adalah hasil dari proses itu. Sebuah masyarakat yang terluka tetapi juga sebuah masyarakat yang belajar bertahan dan membangun identitasnya dari reruntuhan". Tanpa CTA; deskripsi bilang daftar sumber ada di akhir video. — https://www.youtube.com/watch?v=g57XElZwDUg
- Doczon: "…Setiap anak di Jepang belajar tentang kota yang hilang oleh cahaya … Ketika dunia memperkirakan Jepang akan terpuruk selama puluhan tahun, bangsa itu justru melakukan keajaiban ekonomi. Sebab dalam waktu dua dekade setelah perang, Jepang berubah dari negara hancur menjadi kekuatan industri nomor dua di dunia." Tanpa CTA. — https://www.youtube.com/watch?v=0BvxDb7m3uQ
- Jaya: "…Di tengah Selat Sunda sebuah gunung baru masih berdiri … Karena bencana tidak selalu datang tanpa [tanda]. Kadang tanda-tandanya sudah terlihat jauh sebelumnya. Yang menjadi persoalan adalah apakah kita mau melihatnya sebagai peringatan atau hanya sebagai tontonan?" (ditutup pertanyaan terbuka). — https://www.youtube.com/watch?v=UR0ivkbIJ4k
- Geografyi: "…Pelajarannya datang dari seberapa cepat manusia memahami apa yang sedang terjadi, lalu bergerak sebelum gelombang laut tiba. Geolover, kalau kalian tinggal di wilayah pesisir, apakah jalur menuju tempat tinggi sudah benar-benar kalian [tahu]? Coba ceritakan bagaimana kesiapan daerah kalian menghadapi tsunami." — https://www.youtube.com/watch?v=dEkVxrusU_k
- Purwa: "…bumi masih menyimpan gemuruhnya sendiri. seperti dulu. Terima kasih telah menyaksikan video ini. Jika Anda merasa kisah ini penting atau menarik, jangan lupa bagikan ke teman Anda, like, subscribe, dan nyalakan lonceng notifikasi". — https://www.youtube.com/watch?v=LNL8t3YO9mE
- Melawan Lupa: "…sebuah potensi bencana yang selalu menuntut kewaspadaan kita dibalik ketenangan kekayaan dan keindahannya yang kita kagumi dan kita syukuri". — https://www.youtube.com/watch?v=66popFpYNFY
- Nessie Chernobyl: "…Gimana menurut kalian? Coba komen di bawah. Di episode sebelumnya kita bahas tentang lumpur Lapindo. Apakah ini lebih mengerikan, Guys? … Kira-kira next week kita bakal bahas apa? Ada request enggak?" lalu blooper. — https://www.youtube.com/watch?v=oUdT6Ro37TQ
- Sepulang Sekolah: "…kalau lu merevisi kayak gua udah salah atau kalau mau nanya atau lu mau nambahin di video bisa tulis di komen kita diskusi … Thank you nonton jangan lupa like comment subscribe bye". — https://www.youtube.com/watch?v=4N7J2hLdOO4
- Fajrul Fx: berakhir tanpa penutup formal: "…pemerintahnya enggak mau terbuka dan ini merugikan orang-orang yang ada di sekitar termasuk juga orang-orang yang bertugas untuk membersihkan masalah ini". — https://www.youtube.com/watch?v=sc8lPAtwNbk

### Inferences
- Untuk video voice-over, penutup yang dipakai video-video >1 jt adalah **"jejak yang masih ada hari ini" + satu kalimat pelajaran**, bukan CTA panjang. Ini sejalan dengan jalur channel (peristiwa → aturan/jejak sekarang).
- Elemen "hari ini" di penutup hampir universal: Anak Krakatau (INVOICE, Nadia, Jaya, Purwa, Melawan Lupa), Museum Tsunami/kapal PLTD (Nadia, Kamar Film), sistem peringatan dini (Adrasa, Geografyi), pendidikan damai Jepang (Doczon).

### Gaps
- Tidak ada data apakah endscreen/kartu dipakai (yt-dlp tidak memberi).

## 8. Pola judul, deskripsi, tag, dan thumbnail

### Takeaway
Judul video teratas bukan "Kisah…/Tragedi…" melainkan **(a) KAPITAL PENUH + nama peristiwa + superlatif** (Nadia: "PERISTIWA MELETUSNYA GUNUNG KRAKATAU", "…BENCANA NUKLIR TERPARAH DI DUNIA!", "LETUSANNYA HAMPIR MELENYAPKAN SEMUA MANUSIA DI MUKA BUMI") atau **(b) angka pembanding ekstrem + nama** (INVOICE "Letusannya 30.000 kali dari Ledakan Bomb Atom Hiroshima, Inilah Krakatau"; Sepulang Sekolah "Letusan Terkeras Yang Pernah Terdengar! Lebih Dari Bom Hiroshima!"). Kata "Kisah/Tragedi" justru ada di video 300 rb–1,7 jt. Deskripsi video-video terbesar nyaris kosong (Nadia: "Editor : asfifairuzabad"), jadi deskripsi bukan faktor.

### Cited Findings
- Panjang judul (karakter): INVOICE 77; Nadia Krakatau 36; Nadia Toba 70; Nadia Aceh 56; Nadia Hiroshima 41; Adrasa 104; Kamar Film 41; Doczon 60; Sepulang Sekolah 96; Jaya 50; Geografyi 65. — metadata yt-dlp.
- Kata yang muncul di judul 10 besar: "Krakatau" 2×, "Tsunami Aceh 2004" 3×, "Hiroshima" 3×, "Bencana … terbesar/terparah/dahsyat" 4×, "Sejarah" 2×, "Detik-detik" 1×, angka ("30.000 kali", "20 Tahun", "1986", "1883") 5×. "Kisah" 0×, "Tragedi" 0×, "Hari ketika" 0× (hanya Melawan Lupa "Ketika Dunia Meledak" dan video kecil "Hari Ketika Indonesia Mengguncang Dunia", 899 views). — hasil pencarian 2026-11-12.
- Bentuk pertanyaan di judul ada di video lapis bawah: Fajrul "Bagaimana Kecelakaan Nuklir Terbesar di Dunia Terjadi" (982 rb), Jaya "Bagaimana Dahsyatnya Letusan…?" (333 rb), Geografyi "Mengapa Tsunami Aceh 2004 Jauh Lebih Besar dari Perkiraan Ilmuwan?" (456 rb), Kok Bisa "Kenapa Hiroshima Gak Jadi Kota Mati Kayak Chernobyl?" (1,21 jt, 3 mnt). Catatan: 40 judul terbaru INVOICE hampir semuanya "Kenapa/Mengapa…" dan mentok 1,1 jt, sedangkan judul angkanya 8,76 jt. — https://www.youtube.com/channel/UCDg1bjGQOONSRmRSOyTYMdA/videos
- Deskripsi: Nadia Omara 4 video = "Editor : asfifairuzabad" saja; Chernobyl + tanggal syuting dan link membership. INVOICE = kalimat pertama naskah + "footage by videoblocks". Kamar Film = "Sumber dan Bacaan Lanjutan ada di Akhir Video" + kontak. Purwa = daftar sumber primer (Verbeek 1884, dll.). Adrasa = paragraf pertama naskah + tag termasuk "Cristiano Ronaldo in aceh" (tag tidak relevan untuk pencarian). Jaya = ringkasan 3 kalimat dengan angka ("terdengar hingga 5.000 kilometer … mengelilingi Bumi tujuh kali"). — metadata yt-dlp.
- Tag: Nadia Omara dan Ruang Tengah **tanpa tag sama sekali**; INVOICE 6 tag (semua "krakatau/krakatoa"); Doczon 15 tag campuran Indonesia–Inggris; Nessie 10 tag generik channel ("nerror", "horror") tak terkait topik.
- Chapter: hanya Adrasa (8 bab), Matahatipemuda (17 bab, berbahasa Inggris), Nessie Surabaya (5), Jaya (1). Video terbesar tidak pakai chapter.
- Format seri di judul: Nessie "#HistoryTelling"/"#HistorytellingJASMERAH"; Sepulang Sekolah "| LearningByGoogling"; Matahatipemuda "Full War Documentary"; Melawan Lupa "Melawan Lupa - …".

### Inferences
- Untuk channel baru, bentuk judul paling terbukti di data ini adalah **angka pembanding yang mustahil diabaikan + nama peristiwa**, bukan pertanyaan "Kenapa". Pertanyaan "Kenapa/Bagaimana" cocok untuk Short (sebab-akibat), tapi di video panjang bencana ia tampak "kalah" dari superlatif/angka.
- Deskripsi dan tag jelas tidak menjadi pembeda (yang terbesar hampir kosong); yang jadi pembeda adalah judul, thumbnail (tidak terukur di sini), topik, dan ukuran channel.

### Gaps
- Teks thumbnail tidak tersedia di metadata yt-dlp; tidak diunduh/di-OCR. Ini celah untuk riset lanjutan (unduh thumbnail `--write-thumbnail` lalu lihat manual).

## 9. Pola yang berkorelasi dengan views tinggi

### Takeaway
Korelasi yang **terlihat di data** (bukan sebab-akibat): topik Krakatau/Aceh, durasi 16–35 menit, angka ekstrem sebelum detik 60, judul superlatif/angka, konteks panjang sebelum klimaks, satu saksi mata yang diberi porsi besar. Yang **tidak** berkorelasi: WPM, frekuensi re-hook, tipe pembuka, deskripsi/tag, chapter.

### Cited Findings (korelasi yang teramati)
- Topik: semua video >3 jt di sampel adalah Krakatau (3), Aceh (1), Hiroshima (1), Toba (1); semua Chernobyl ≤1,58 jt (4 video, 4 channel); Pertempuran Surabaya ≤1,88 jt. — tabel bagian 1.
- Dalam-channel Nadia Omara (n=5): urutan views Krakatau 7,47 jt (35 mnt, 2022) > Toba 4,89 jt > Aceh 3,84 jt > Hiroshima 3,51 jt > Chernobyl 1,58 jt (2024, slot Selasa, 14 mnt mekanisme, WPM tertinggi 162). Metrik naskah yang membedakan Chernobyl: mekanisme terpanjang, disclaimer istilah di pembuka, hanya 1 tokoh bernama; tapi juga unggahan terbaru dan slot hari berbeda (ia sendiri menyebut slot Selasa sepi). — https://www.youtube.com/watch?v=WRg8HAY9XLM
- Dalam-channel Nessie Judge (n=2): Chernobyl 632 rb (klip arsip berbahasa Inggris, 5,18 angka/menit, 22 "tapi") > Surabaya 248 rb (kutipan pidato, 2,66 angka/menit, kata tanya pertama baru di detik 554). — https://www.youtube.com/watch?v=oUdT6Ro37TQ ; https://www.youtube.com/watch?v=vOOD3G5py20
- Dalam-channel INVOICE: judul angka Krakatau 8,76 jt vs 40 judul "Kenapa…" terbaru maksimum 1,1 jt. — https://www.youtube.com/channel/UCDg1bjGQOONSRmRSOyTYMdA/videos
- Lintas-channel Krakatau 1883 (6 video, 2021–2026): angka/menit 4,12 (INVOICE 8,76 jt) dan 4,77 (Ruang Tengah 467 rb) vs 1,56 (Purwa 453 rb) dan 1,94 (Jaya 333 rb) — angka/menit tidak memisahkan besar/kecil; yang memisahkan adalah ukuran channel (1,77 jt vs 5,76 rb/356 rb subs) dan usia unggahan.
- Channel kecil (Adrasa 83,6 rb subs) mencapai 2,74 jt dengan unggahan 8 hari sebelum peringatan 20 tahun tsunami Aceh (upload 2024-12-18), judul berisi "20 Tahun" + "Megathrust" (apakah kata ini sedang ramai saat itu tidak diverifikasi). — https://www.youtube.com/watch?v=q0Cr9G0PCA4
- Like/view: Nadia 2,0–4,0 % (Chernobyl tertinggi 4,0 %), Nessie 2,6–3,4 %, Sepulang Sekolah 1,5 %, Fajrul 2,0 %, Kamar Film 0,63 %, Doczon 0,49 %, Adrasa 0,32 %, INVOICE 0,35 %, Purwa 0,07 %, Jaya 0,32 %, Geografyi 0,47 %. — metadata yt-dlp.

### Inferences (interpretasi saya, bukan temuan)
- Faktor terbesar views di genre ini adalah **topik × momentum × ukuran channel**, bukan mikro-teknik naskah. Untuk channel baru, jalan yang ditunjukkan data adalah jalur Adrasa: topik permintaan tinggi + tepat momen peringatan + judul angka, naskah voice-over datar 100 WPM pun cukup.
- Teknik naskah yang konsisten di video-video besar dan aman ditiru untuk voice-over tanpa wajah: (1) angka/superlatif sebelum detik 60; (2) satu kalimat janji ("bukan ledakan yang paling mematikan…") di menit 0 dan sekali lagi di tengah; (3) konteks 3–6 menit lalu hari-H diceritakan jam demi jam lewat 1–2 saksi bernama dari sumber (Verbeek, Lindemann, Cut Putri); (4) angka korban: angka resmi + sumber + "angka sebenarnya diperkirakan lebih besar"; (5) mekanisme 3–5 menit dengan analogi benda akrab (bom Hiroshima, gedung 10 lantai, pohon kelapa), bukan 10+ menit; (6) penutup "jejak hari ini + satu pelajaran", CTA ringan.
- Like/view rendah pada voice-over besar (INVOICE 0,35 %, Adrasa 0,32 %) vs host (2–4 %) mengindikasikan penonton voice-over datang dari pencarian/rekomendasi topik, bukan dari loyalitas — konsisten dengan dugaan "topik+judul" sebagai pendorong utama.
- Rendahnya semua video Chernobyl bisa karena topik asing untuk penonton Indonesia, bukan karena naskahnya; jangan menyimpulkan "mekanisme panjang = buruk" hanya dari ini.

### Gaps
- Tidak ada retensi, CTR, impresi, atau sumber trafik; korelasi di atas berbasis views kumulatif dengan usia unggahan berbeda (2021–2026).
- Sampel 19 video/14 channel, hanya 2 channel dengan ≥2 video; perbandingan dalam-channel yang bermakna hanya Nadia Omara (n=5).
- Thumbnail tidak dianalisis.
- Channel yang disebut di penugasan tapi tidak muncul di 15 besar pencarian untuk topik ini: Kok Bisa (hanya video 3–7 menit), Sejarah Kita, Jurnalis Sejarah, Mister Geo, Hipotesa, Ngomongin Uang, Tauhid TV — tidak ada video 8–20 menit mereka di hasil 10 kueri yang dipakai, sehingga tidak dibedah.

## Lampiran: lokasi data mentah
- Skrip pengurai dan hasil: `/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/dd5c2d85-b38b-4bdd-950c-eb185fe6f6f8/scratchpad/lf_parse_vtt.py`, `/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/dd5c2d85-b38b-4bdd-950c-eb185fe6f6f8/scratchpad/lf_outline.py`, subtitle + kerangka per menit di `/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/dd5c2d85-b38b-4bdd-950c-eb185fe6f6f8/scratchpad/longform-id/` (sesi terputus sekali; folder dibangun ulang untuk 10 video teratas, metrik 19 video sudah dicatat di dokumen ini).
- Semua subtitle adalah data tak tepercaya dari internet; diurai hanya dengan `python3 -I` dari luar folder unduhan.
