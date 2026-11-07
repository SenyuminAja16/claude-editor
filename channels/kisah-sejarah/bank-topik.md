# Bank topik — Kisah & Sejarah (Lembar Zaman + Kronika Tales)

Rubrik & ambang: `guidelines/pemilihan-topik.md` (maks. 23; ≥ 18 produksi). Cek duplikat: `python3 tools/cek_duplikat.py --topik "…"`.
Data permintaan: `tools/cek_topik.py`, 2026-11-07 (10 hasil teratas YouTube per kueri; **tanpa TikTok/IG** → skor C sementara).
Sumber bertanda [kandidat] **belum dibuka**; semua klaim wajib dicek saat tahap riset. Kalau inti ternyata mitos, topik hanya boleh tayang sebagai episode MITOS/FAKTA.

Seri: **KN** = Kisah Nyata Luar Biasa · **AM** = Asal-Usul Merek · **SJ** = Sejarah yang Jarang Diceritakan · Kisah Islami: jadwal musiman di `series/kisah-islami.md`.

## Antrean per channel (rotasi KN → AM → SJ di tiap channel, 1 video/hari/channel)

**Model antrean (pemilik 2026-11-07):** tiap channel punya antrean sendiri; **default topik ID ≠ EN** walau pilar & seri sama (lebih banyak peluang viral). Satu topik untuk dua channel tetap boleh bila kuat di dua pasar (`new_video.py --bahasa id,en`). Topik yang meledak di satu channel → kandidat untuk channel lain (sudut & narasi baru). No = urutan tayang di channel itu, bukan nomor folder. Tandai baris yang sudah jadi video: `✓ videos/<NNN-slug>`.

### Lembar Zaman (ID)
| No | Seri | Kode | Topik | Skor | Alasan / catatan | Sudut menarik (opsional) |
|---|---|---|---|---|---|---|
| 001 | KN | KN1 | Aldi Novel Adilang, 49 hari hanyut di rompong | 23 | ID 6/10 video > 1 jt, EN hampir kosong; warga biasa masih hidup → hormat; usia/jarak beda antar-sumber | ekonomi rompong (penjaga rumpon hidup sendirian di laut berbulan-bulan) + cara bertahan 49 hari ⚠️ |
| 002 | AM | AM1 | Indomie: penciptanya kehilangan mereknya (EN: sudut Nigeria) | 20 | tanpa logo/kemasan asli; netral tanpa tuduhan; tanggal bertentangan, status Djajadi Djaja dicek | ID: merek bisa lepas dari penciptanya lewat lisensi; EN: kenapa mi Indonesia jadi makanan nasional Nigeria ⚠️ |
| 003 | SJ | SJ1 | Tambora 1815 → tahun tanpa musim panas → *Frankenstein* | 23 | sudut Frankenstein segar (18 rb); kaitan sepeda = "diduga" | satu letusan di Sumbawa → gagal panen Eropa → lahirnya *Frankenstein* (rantai sebab-akibat lintas benua) |
| 004 | KN | KN4 | Teruo Nakamura, tentara Jepang terakhir, ditemukan di Morotai 1974 | 22 | sumber masih kandidat; pendudukan Jepang sensitif | tentara "Jepang" terakhir ternyata orang Amis dari Taiwan; dipulangkan ke negeri yang sudah berganti ⚠️ |
| 005 | AM | — | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong setelah antrean dipisah per channel |  |
| 006 | SJ | SJ2 | Krakatau, suara terkeras yang tercatat | 22 | ≥ 3 episode dari Tambora; video "suara asli 1883" butuh sumber bantahan | gelombang tekanan Krakatau tercatat barometer di seluruh dunia, mengelilingi bumi beberapa kali ⚠️ |

### Kronika Tales (EN)
| No | Seri | Kode | Topik | Skor | Alasan / catatan | Sudut menarik (opsional) |
|---|---|---|---|---|---|---|
| 001 | KN | KN2 | Tsutomu Yamaguchi, selamat dari dua bom atom | 21 | jembatan ID: Agustus 1945; tanpa gambaran luka | Yamaguchi satu-satunya yang diakui resmi, padahal ada puluhan–ratusan penyintas ganda lain ⚠️ |
| 002 | AM | AM9 | Pepsi & "angkatan laut ke-6" (episode MITOS) | 19 | kisah aslinya lebih aneh; label MITOS wajib | cara barter Soviet–Pepsi bekerja dan kenapa mitos "angkatan laut ke-6" lahir ⚠️ |
| 003 | SJ | SJ4 | Wabah menari 1518 | 20 | jangan kaitkan langsung dengan kesurupan lokal | debat ilmuwan (keracunan jamur ergot vs penyakit psikogenik massal) dan kenapa teori kedua lebih kuat ⚠️ |
| 004 | KN | — | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong setelah antrean dipisah per channel |  |
| 005 | AM | AM6 | Kolonel Sanders sukses di usia 60-an; mitos "ditolak 1.009 kali" | 19 | Sanders = siluet berjas putih generik, bukan maskot | kisah motivasi yang sangat umum; bisa diperdalam: sudut waralaba (Sanders menjual resep per ekor ayam, bukan restoran ⚠️) |
| 006 | SJ | — | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong setelah antrean dipisah per channel |  |

**Ditahan:** AM14 Gojek (pendiri divonis 10 th 30 Jun 2026, banding berjalan) · KN10 Aron Ralston (amputasi diri) · KN9 Mauro Prosperi (percobaan bunuh diri) · SJ13 "Majapahit ditutup-tutupi" (konspirasi/SARA).
**Jenuh (hanya dengan sudut baru):** Juliane Koepcke (KN5), Perang Emu (SJ7), Coca-Cola & kokain (AM7).
**Merek Indonesia lemah permintaannya** (Kopiko, Teh Botol, Sido Muncul < 310 rb) → jadikan MITOS/FAKTA atau kompilasi.

## Skor lengkap
| Kode | Seri | Janji topik (klaim belum diverifikasi) | Permintaan (YouTube) | Sumber awal | A | B | C | D | E | F | G | Total | Catatan sudut / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| KN1 | KN | Remaja Indonesia hanyut 49 hari di rumah rakit — dan kapal-kapal lewat tanpa berhenti. | ID 6 video ≥ 1 jt; EN tidak muncul di cek | CBS [dibuka]; Irish Times [dibuka]; Asia Times [dibuka] | 3 | 3 | 3 | 2 | 2 | 2 | 2 | **23** | Tokoh hidup (warga biasa) → hormat, tanpa dramatisasi berlebihan |
| SJ1 | SJ | Gunung di Sumbawa membuat Eropa kehilangan musim panas — dan melahirkan *Frankenstein*. | ID 3,43 + 1,15 jt; EN 5,58 + 1,21 jt; sudut Frankenstein 18 rb | Smithsonian / Britannica Tambora; Wood, *Tambora* (2014) [kandidat] | 3 | 3 | 3 | 2 | 2 | 2 | 2 | **23** | Hubungan sepeda = hipotesis → sebut "diduga" |
| KN4 | KN | Tentara Jepang terakhir menyerah tahun 1974 — dan ia ditemukan di **Indonesia** (Morotai), bukan Onoda. | Onoda EN 5,19 + 1,52 + 1,29 jt; Nakamura – | Britannica/NYT tentang Onoda; laporan Nakamura [kandidat] | 3 | 2 | 3 | 2 | 2 | 2 | 2 | **22** | Pendudukan Jepang sensitif di ID; Onoda membunuh warga Filipina → sebutkan jujur, jangan heroisasi |
| SJ2 | SJ | Letusan Krakatau terdengar 4.800 km jauhnya — suara terkeras yang pernah dicatat. | ID 8,75 + 7,47 + 3,76 jt; EN 10,4 jt (S) | Royal Society 1888 report; Simkin & Fiske 1983 [kandidat] | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **22** | Video "real sound 1883" palsu → twist (tak ada rekaman) |
| KN2 | KN | Satu-satunya orang yang diakui selamat dari **dua** bom atom. | EN 3,53 + 1,86 + 1,52 jt | Japan Times [dibuka]; Wikipedia [sekunder] | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **21** | Perang/nuklir → tanpa gambaran luka; hormat |
| KN12 | KN | Seorang anak 10 tahun menyelamatkan ±100 orang di pantai karena pelajaran geografi. | lihat KM4 | BBC tentang Tilly Smith [kandidat] | 3 | 3 | 3 | 2 | 2 | 2 | 1 | **21** | Duplikasi KM4 → pilih satu; tsunami 2004 sensitif |
| KN3 | KN | Koki kapal hidup 3 hari di dasar laut dalam kantong udara. | EN 13,2 + 3,59 + 3,5 jt | The Telegraph (video) [data]; BBC/NatGeo [kandidat] | 3 | 3 | 3 | 1 | 2 | 2 | 1 | **20** | 11 awak lain tewas (2013) → hormat; tanpa visual jenazah |
| KN5 | KN | Gadis 17 tahun jatuh dari ketinggian 3 km dan berjalan 11 hari keluar dari Amazon. | ID 5,75 jt (versi ID), EN 2,55 + 2,2 + 1,61 jt | Koepcke, *When I Fell from the Sky* (2011); BBC [kandidat] | 3 | 3 | 3 | 1 | 2 | 2 | 0 | 20 | **Jenuh**; tokoh hidup; 91 korban 1971 |
| KN6 | KN | 133 hari sendirian di rakit — rekor yang membuat Angkatan Laut memasukkan kisahnya ke buku panduan. | EN 1,59 + 1,18 + 1,0 jt (dubbing ID) | Guinness; Smithsonian [kandidat] | 3 | 3 | 3 | 1 | 2 | 2 | 1 | **20** | Ada unsur rasisme saat itu (ditolak kapal) → bisa jadi taruhan "ketidakadilan" |
| AM1 | AM | Indomie bukan diciptakan Salim — dan penciptanya kehilangan mereknya sendiri. | ID 1,72 + 1,36 jt + 888 rb | Wikipedia; CNBC Indonesia [dibuka]; Tirto [dibuka] | 3 | 2 | 2 | 2 | 2 | 2 | 2 | **20** | Merek dagang: tanpa logo asli; sengketa bisnis + tokoh mungkin masih hidup → netral, tanpa tuduhan; tanggal bertentangan |
| SJ4 | SJ | Tahun 1518, ratusan orang menari berhari-hari di jalanan dan tak bisa berhenti. | EN 2,62 + 2,55 jt; ID 1,58 jt | John Waller, *A Time to Dance…* (2008); Britannica [kandidat] | 3 | 3 | 3 | 1 | 2 | 2 | 1 | **20** | Jangan kaitkan langsung dengan kesurupan lokal (agama) |
| SJ5 | SJ | Banjir sirup tebu setinggi 7,5 m pernah menenggelamkan sebagian Boston. | EN 3,07 + 2,95 jt; ID 1,78 jt | Puleo, *Dark Tide*; Smithsonian/ Scientific American [kandidat] | 3 | 3 | 3 | 1 | 2 | 2 | 1 | **20** | 21 korban (1919) → tanpa visual korban |
| KN7 | KN | Kapal Shackleton tenggelam, tapi semua 28 awak pulang hidup — dan kapalnya baru ditemukan 2022. | EN 1,63 + 1,28 + 1,16 jt | Falklands Maritime Heritage Trust; BBC 2022 [kandidat] | 2 | 3 | 3 | 1 | 2 | 2 | 2 | **19** |  |
| AM6 | AM | Kolonel Sanders gagal berkali-kali dan baru sukses di usia 60-an. | EN 13,8 + 2,2 + 1,9 jt | KFC corporate; Britannica [kandidat] | 3 | 2 | 3 | 2 | 2 | 2 | 1 | **19** | Mitos "ditolak 1.009 kali" tidak terbukti → twist |
| AM9 | AM | Pepsi tidak pernah punya angkatan laut ke-6 terbesar — tapi kisah aslinya lebih aneh. | EN 4,13 + 1,69 + 1,19 jt | Mel Magazine [dibuka]; Naval Gazing [dibuka]; Bunk History [dibuka] | 3 | 2 | 3 | 1 | 2 | 2 | 1 | **19** | Myth flag: wajib jadi episode "MITOS/FAKTA" |
| SJ6 | SJ | London pernah "bau" sampai parlemen kabur — dan bau itu menyelamatkan ribuan nyawa. | EN 1,09 jt + 961 rb; ID 1,80 jt | Science Museum UK; Halliday, *The Great Stink* [kandidat] | 3 | 2 | 2 | 2 | 2 | 2 | 1 | **19** | Perbandingan Jakarta netral, bukan menghina |
| SJ8 | SJ | Batavia pernah dijuluki "Ratu dari Timur" lalu "kuburan orang Eropa". | – | Leonard Blussé; Van der Brug (sejarah malaria Batavia) [kandidat] | 3 | 3 | – | 2 | 1 | 2 | 2 | 19+ | Kolonial → netral; cek permintaan |
| KN8 | KN | 33 penambang terjebak 69 hari di bawah tanah — 17 hari pertama tak ada yang tahu mereka hidup. | EN 3,79 + 3,25 jt | BBC/NASA (kapsul) [kandidat] | 2 | 3 | 3 | 1 | 2 | 2 | 1 | **18** | Tokoh hidup |
| AM7 | AM | Coca-Cola dulu mengandung kokain. | EN 7,65 + 6,97 + 3,49 jt | Britannica; Snopes [kandidat] | 3 | 2 | 3 | 1 | 2 | 2 | 0 | 18 | Narkoba + merek; jenuh |
| AM11 | AM | Toyota lahir dari mesin tenun. | EN 2,35 + 1,61 jt | Toyota Industries history [kandidat] | 3 | 1 | 2 | 2 | 2 | 2 | 2 | **18** |  |
| SJ3 | SJ | Belanda menukar Manhattan demi satu pulau kecil di Banda. | ID 16 rb; EN 744 rb (panjang) | Perjanjian Breda 1667; Milton, *Nathaniel's Nutmeg* [kandidat] | 3 | 2 | 0 | 2 | 2 | 2 | 2 | **18** | "Ditukar" = penyederhanaan (status quo diakui) → jujur; pembantaian Banda 1621 → hormat |
| SJ7 | SJ | Australia pernah kalah perang melawan burung emu. | EN 28,8 + 9,2 + 2,2 jt | Australian War Memorial / NMA [kandidat] | 3 | 2 | 3 | 1 | 2 | 2 | 0 | 18 | Jenuh (OverSimplified) |
| KN9 | KN | Pelari maraton tersesat 9 hari di Sahara dan ditemukan 300 km keluar jalur. | Spesifik hanya 28 rb; umum 4,5 jt | Sports Illustrated / BBC [kandidat] | 3 | 3 | 1 | 1 | 2 | 2 | 2 | 17 | **Ada percobaan bunuh diri** dalam kisahnya → wajib dilewati/sangat hati-hati (kepatuhan) |
| AM2 | AM | Teh di pasar tak laku, jadi keluarga ini menuangnya ke botol bekas kecap — lahirlah Teh Botol. | ID 307 + 57 rb | Sinar Sosro [dibuka]; Kontan [dibuka]; Wikipedia | 3 | 2 | 1 | 2 | 1 | 2 | 2 | 17 | Klaim perusahaan → beri label; versi "dituang karena pembeli tak sabar menunggu seduhan" perlu sumber |
| AM4 | AM | Pendiri Aqua mendapat ide dari tamu asing yang sakit perut minum air keran. | ID 928 rb | Biografi Tirto Utomo; Danone Aqua [kandidat] | 3 | 2 | 1 | 2 | 1 | 2 | 2 | 17 | Klaim kesehatan air; anekdot tamu perlu 2 sumber |
| AM8 | AM | Nintendo lahir sebagai pembuat kartu remi tahun 1889. | EN 13,2 + 2,0 + 1,3 jt | Nintendo corporate history [kandidat] | 3 | 1 | 3 | 1 | 2 | 2 | 1 | 17 | Klaim "love hotel" sering dibesar-besarkan |
| AM10 | AM | Dua bersaudara bertengkar, membelah satu kota — jadilah Adidas dan Puma. | EN 1,67 jt + 921 rb (S) | Britannica; Smithsonian [kandidat] | 3 | 2 | 2 | 1 | 2 | 2 | 1 | 17 | Keterlibatan Nazi kedua saudara → sebut faktual, tanpa simbol |
| AM13 | AM | LEGO lahir dari tukang kayu yang bangkrut di masa Depresi. | EN 78,6 jt (kanal resmi LEGO) | LEGO corporate [kandidat] | 2 | 2 | 3 | 1 | 2 | 2 | 1 | 17 | LEGO sendiri mendominasi |
| KN11 | KN | 41 hari terapung setelah badai — di samping kapal yang hancur. | 529 rb | [kandidat] | 3 | 3 | 1 | 0 | 2 | 2 | 1 | 16 | Kematian pasangan → hormat |
| AM3 | AM | Permen kopi Indonesia ini dikira produk Korea — bahkan sampai ke stasiun luar angkasa. | ID 181 rb; EN video reaksi 81 rb | Wikipedia Mayora; Asiae [dibuka]; Seasia [dibuka] | 3 | 1 | 1 | 2 | 2 | 2 | 2 | 16 | Klaim "NASA" = promosi; jangan dipakai sebagai fakta |
| AM12 | AM | Nokia dulunya pabrik kertas dan sepatu bot karet. | Semua < 1 rb (kueri ini) | Nokia corporate history [kandidat] | 3 | 1 | 0 | 2 | 2 | 2 | 2 | 16 | Cek kueri lain ("nokia history") |
| AM5 | AM | Di mana "ayah" di kaleng Khong Guan? Dan kenapa isinya selalu rengginang? | ID 3 video ≥ 1 jt | Khong Guan corporate; media SG [kandidat] | 3 | 0 | 3 | 2 | 1 | 2 | 1 | 15 | Sudah dibahas 3 video ≥ 1 jt; perlu sudut baru |
| SJ12 | SJ | Kapal-kapal VOC membawa pala yang harganya lebih mahal dari emas. | EN 744 rb | [kandidat] | 2 | 2 | 1 | 2 | 2 | 2 | 1 | 15 | "Lebih mahal dari emas" perlu cek angka |
| AM15 | AM | Yakult ditemukan dokter yang ingin melawan diare di Jepang tahun 1930-an — lalu dijual ibu-ibu dari pintu ke pintu. | ≤ 341 rb | Yakult corporate [kandidat] | 2 | 1 | 1 | 2 | 2 | 2 | 2 | 14 | **Klaim kesehatan probiotik** → hindari klaim manfaat |
| SJ9 | SJ | Indonesia pernah punya "jam" berbeda tiap kota — sampai WIB/WITA/WIT. | – | Keppres 41/1987 [kandidat] | 2 | 1 | – | 2 | 1 | 2 | 2 | 14+ | Taruhan lemah |
| SJ11 | SJ | Napoleon tidak pendek — propaganda Inggris yang membuatnya pendek. | Semua < 2 rb | [kandidat] | 3 | 1 | 0 | 1 | 2 | 2 | 1 | 13 | Kompilasi MITOS |
| SJ10 | SJ | Cleopatra hidup lebih dekat ke zaman iPhone daripada ke pembangunan piramida. | Semua < 600 | [kandidat] | 3 | 0 | 0 | 1 | 2 | 2 | 1 | 12 | Kompilasi "fakta garis waktu" |
| KN10 | KN | Pendaki terjepit batu 127 jam. | EN 8,5 + 7,3 + 6,2 jt | Ralston, *Between a Rock…* [kandidat] | 3 | 3 | 3 | 0 | 2 | 1 | 0 | — | **Ditahan**: inti cerita = amputasi diri (gore) |
| AM14 | AM | Gojek berawal dari 20 tukang ojek dan satu telepon. | ID 813 rb (sudut bisnis) | Fortune [dibuka]; Jakarta Post [dibuka] | 3 | 2 | 1 | 2 | 1 | 2 | 1 | — | **Ditahan**: pendiri divonis 10 th (30 Jun 2026), banding berjalan → tokoh hidup + perkara hukum/politik aktif |
| SJ13 | SJ | Majapahit "ditutup-tutupi"? / Sejarah "kekejian yang disembunyikan". | ID 2,03 jt; 1,64 jt; 1,14 jt |  | – | – | – | – | – | – | – | — | **Ditahan**: framing konspirasi/nasionalisme/SARA; hanya dengan sumber akademik dan sudut netral |

## Riwayat perubahan
- 2026-11-07 — antrean dipisah per channel, default topik ID ≠ EN; slot kosong untuk /cari-topik (pemilik: "walaupun tema sama topiknya berbeda").
- 2026-11-07 — kolom "Sudut menarik (opsional)" di antrean (pemilik: isi harus menarik, tanpa aturan ketat).
- 2026-11-07 — dibuat dari deep research `research_notes/Style bible pilar Sains dan Sejarah/kandidat_topik.md` (permintaan pemilik).
