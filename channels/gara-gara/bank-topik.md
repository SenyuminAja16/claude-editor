# Bank topik — Jarum Sejarah (slug folder `gara-gara`)

Rubrik & gerbang: `rubrik.md`. **Gerbang 0 "Cocok buat orang" (pemilik 2026-11-12): F = peristiwa penyebab familiar · R = dampaknya relate/sering dirasakan · O = bikin tersadar "ohh gitu"; minimal satu, idealnya dua.**
Lalu G1–G4 → skor 2K + 2P + C + G + I + V (maks. 20; ≥ 15 antrean · 12–14 perkuat sudut · < 12 buang).
C dari `tools/cek_topik.py --batch --judul` (2026-11-12; putaran 3: 2026-11-15), **dikoreksi**: hasil tak relevan tidak dihitung. ⚠️ = sebab-akibat belum diverifikasi. Belum ada data penonton (S001 tayang 14 Nov, S002 15 Nov, S003 16 Nov; Krakatau terjadwal 20 Nov).

## PANJANG yang sudah tayang / terjadwal
| No | Kode | Kat | Peristiwa | Skor | Status |
|---|---|---|---|---|---|
| L001 | P01 | bencana alam · Indonesia | Krakatau 1883 → suara terjauh, langit merah sedunia, berita global lewat telegraf, suhu bumi turun | 21 | ✓ v2 disetujui, terjadwal tayang Jumat 20 Nov 2026 19.00 WIB (`videos/L001-krakatau-1883`) |

## Antrean PANJANG — peristiwa yang mengubah dunia (storytelling)
Rubrik "Panjang" di `rubrik.md` (2F + 2D + S + C + G + V, maks. 22). C dari `cek_topik.py` 2026-11-12 (12 kueri ID + EN; hampir semua ≥ 3 video 1 jt+).
Pesaing di hampir semua topik: Nadia Omara (narasi + footage, 1,5–7,5 jt per topik). Pembeda: cerita runtut + animasi 2D + sumber jelas.

| No | Kode | Kat | Peristiwa → apa yang berubah di dunia | Orang nyata/sudut cerita (dari sumber) | F | D | S | C | G | V | Skor | Catatan / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| L02 | P06 | bencana alam · Indonesia | Tsunami 26 Des 2004 → sistem peringatan dini Samudra Hindia, perdamaian Aceh 2005, BNPB | Warga Banda Aceh pagi itu; petugas yang tak punya alat | 3 | 3 | 3 | 3 | 1 | 2 | 20 | Cut Putri 25 jt (rekaman asli), Nadia 3,8 jt; korban 2004 → sangat hormat, tanpa rekaman gelombang; cek izin cerita penyintas nyata |
| L03 | P04 | transportasi | Titanic 1912 → SOLAS, sekoci untuk semua, patroli es, radio 24 jam | Operator radio Harold Bride / pelaut sekoci (nyata, terdokumentasi) | 3 | 3 | 3 | 3 | 1 | 2 | 20 | INSOMNIA 5,6 jt, SISI TERANG 3 jt (ID); EN raksasa; sudut tokoh awak (bukan Jack-Rose) |
| L04 | P02 | perang · nuklir | Hiroshima 6 Agu 1945 → zaman nuklir, Jepang tanpa tentara (Pasal 9), akhir PD II | Penyintas terdokumentasi (hibakusha) — kutip sumber, jangan karang | 3 | 3 | 3 | 3 | 1 | 2 | 20 | MATA KETIGA 10 jt, Nadia 3,5 jt; visual: tanpa korban, pakai bayangan/jam berhenti 08.15; nada: tanpa menyalahkan · ✓ `videos/L002-hiroshima-1945` riset ✓ 2026-11-23 (tokoh: Yamaguchi + Dr. Sasaki) |
| L05 | P05 | kemerdekaan · Indonesia | Pertempuran Surabaya 10 Nov 1945 → Hari Pahlawan, dunia melihat Indonesia melawan | Bung Tomo; kesaksian veteran terdokumentasi | 3 | 2 | 3 | 3 | 1 | 2 | 19 | Matahatipemuda 1,9 jt + 1,5 jt, Kok Bisa 1,1 jt; sejarah mainstream, aman; Belanda/Inggris tak dijadikan karikatur |
| L06 | P03 | nuklir | Chernobyl 1986 → standar keselamatan nuklir, glasnost, ikut meruntuhkan Uni Soviet | Petugas pemadam/operator malam itu (nyata, terdokumentasi) | 3 | 3 | 3 | 3 | 0 | 2 | 20 | Nadia 1,6 jt, Fajrul 1,8 jt; serial HBO = pembanding; G0 karena versi cerita sudah banyak → butuh tokoh berbeda |
| L07 | P09 | wabah | Black Death 1347 → karantina 40 hari (asal kata), runtuhnya feodalisme, upah naik | Catatan Boccaccio / kronik kota (nyata) | 2 | 3 | 2 | 3 | 1 | 2 | 18 | Nadia 2,1 jt, Sepulang Sekolah 1,2 jt; visual ikon, tanpa jasad |
| L08 | P07 | bencana alam | Pompeii 79 M → ilmu vulkanologi, kota yang membeku | Pliny Muda (surat saksi mata, nyata) | 2 | 2 | 3 | 3 | 1 | 2 | 17 | ZERO ONE 33 jt (animasi EN) = pembanding langsung; Nadia 2 jt |
| L09 | P11 | nuklir | Fukushima 2011 → Jerman tutup semua PLTN, standar tsunami PLTN | Pekerja PLTN ("Fukushima 50") | 2 | 3 | 3 | 3 | 1 | 2 | 19 | INSOMNIA 3 jt; 15 tahun ✓ |
| L10 | P08 | perang dunia | Dunkirk 1940 → 338.000 diselamatkan kapal kecil, Inggris bertahan | Pemilik perahu kecil yang terdokumentasi | 2 | 2 | 3 | 2 | 1 | 2 | 16 | QR19 1,1 jt; film Nolan = pembanding |
| L11 | P10 | kemerdekaan · Indonesia | Rengasdengklok & Proklamasi 16–17 Agu 1945 → Indonesia merdeka | Pemuda yang "menculik" Soekarno-Hatta (nyata) | 3 | 3 | 2 | 2 | 1 | 2 | 19 | Historia 572 rb, Nessie Judge 514 rb (C2); aman, tapi tokoh nyata → kutip sumber |
| L12 | P12 | perang dunia | Pearl Harbor 1941 → AS masuk PD II → berujung Hiroshima | Pelaut muda di USS Arizona (nyata) | 2 | 3 | 2 | 3 | 1 | 2 | 18 | EN raksasa; ID kecil; kandidat cadangan |

## SHORTS yang sudah tayang
| No | Kode | Cocok | Kat | Pertanyaan sekarang → kejadian | Skor | Status |
|---|---|---|---|---|---|---|
| S001 | GG02 | R+O | transportasi · keamanan | Kenapa cairan di kabin pesawat dibatasi 100 ml? → plot bom cair London 2006 | 19 | ✓ tayang 14 Nov 2026 (`videos/S001-cairan-100-ml`) |
| S002 | GG14 | **F+R+O** | Indonesia · keamanan | Kenapa masuk mal dan hotel diperiksa satpam pakai metal detector? → Bom Bali 2002 + JW Marriott 2003 | 16 | ✓ tayang 15 Nov 2026 (`videos/S002-satpam-mal`) |
| S003 | GG23 | **F+R+O** | teknologi · hiburan | Kenapa ada peringatan kejang sebelum tontonanmu? → peringatan game Inggris 1993 + episode Pokémon "Dennō Senshi Porygon" 16 Des 1997 → aturan siaran TV Jepang 1998 | 16 | ✓ terjadwal tayang 16 Nov 2026 (`videos/S003-peringatan-kejang`) |
| S004 | GG03 | R+O | obat & makanan | Kenapa botol obat ada segel yang harus dirobek? → pembunuhan Tylenol, Chicago 1982 → aturan kemasan FDA Nov 1982 | 18 | ✓ terjadwal tayang 17 Nov 2026 17.00 WIB (`videos/S004-segel-obat`) |
| S005 | GG07 | F+R | Indonesia · bencana alam | Kenapa di pantai ada rambu jalur evakuasi tsunami, padahal lautnya tenang? → tsunami 26 Des 2004 → sistem peringatan Samudra Hindia (2005) + InaTEWS (2008) | 18 | ✓ terjadwal tayang 18 Nov 2026 17.00 WIB (`videos/S005-jalur-evakuasi-tsunami`) |
| S006 | GG24 | R+O | teknologi | Kenapa ada label "Diteruskan berkali-kali" di pesan WhatsApp? → hoaks penculikan anak di India 2018 → batas teruskan 5 chat (2018/2019), panah dobel (2019), 1 chat (2020) | 17 | ✓ terjadwal tayang 19 Nov 2026 17.00 WIB (`videos/S006-diteruskan-berkali-kali`) |

## Antrean SHORTS — sebab-akibat (No = urutan produksi yang diusulkan; disusun ulang 2026-11-15)
Aturan susun: selang-seling kategori, **maks. 1 topik Indonesia tiap 3 video** (S002 = Indonesia → S003 dan S004 bukan Indonesia),
F+R didahulukan bila skornya setara, dan sesudah dua Short bertema bom/teror (S001, S002) dimulai dengan topik yang lebih ringan.
| No | Kode | Cocok | Kat | Pertanyaan sekarang → kejadian | K | P | C | G | I | V | Skor | Bekal | Catatan / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| S007 ✓ `videos/S007-nomor-darurat` · riset ✓ 2026-11-19 | GG28 🆕 | R+O | kebakaran · darurat | Kenapa nomor darurat cuma tiga angka? → kebakaran Wimpole Street, London 1935: tetangga tak bisa menghubungi operator, lima perempuan tewas → 999 (1937), nomor darurat pertama di dunia | 2 | 3 | 0 | 2 | 2 | 2 | 16 | 112 di layar kunci HP-mu lahir dari telepon yang tak pernah tersambung | R3: tombol "panggilan darurat" di HP (video cara pakai 2,9 jt). C0 = celah. ⚠️ BT Archives / laporan komite 1935; jejak ID: 112 (2016) ⚠️, 110/113/118 |
| S008 ✓ `videos/S008-palang-pintu-darurat` · riset ✓ 2026-11-20 (sudut: palang dorong ← Iroquois 1903) | GG01 | R+O | kebakaran | Kenapa pintu darurat selalu membuka ke luar? → kebakaran klub Cocoanut Grove, Boston 1942 | 3 | 3 | 0 | 2 | 2 | 2 | 18 | Setiap pintu darurat yang kamu lewati adalah warisan 492 orang | F0 → orang nyata di dalam klub malam itu; ⚠️ NFPA/kode Massachusetts; jejak ID Permen PUPR ⚠️. Alternatif yang lebih kuat untuk **palang dorong** pintu darurat: Victoria Hall, Sunderland 1883 ⚠️ |
| S009 ✓ `videos/S009-pintu-kokpit` · riset ✓ 2026-11-21 (+ EASA Mei 2026 dua orang di kokpit) | GG09 | F+O | perang & keamanan | Kenapa pintu kokpit dikunci, dan kenapa itu pernah jadi bumerang? → 9/11 → Germanwings 2015 | 3 | 2 | 1 | 2 | 1 | 2 | 16 | Aturan yang dibuat agar pembajak tak masuk justru mengurung pilot di luar | F3 (9/11); R rendah; dua kejadian = dua aturan ⚠️; orang nyata: pramugari. Bunuh diri pilot → bahas hati-hati, tanpa detail metode |
| S010 ✓ `videos/S010-abu-galunggung` · riset ✓ 2026-11-22 (+ Soekarno-Hatta ditutup abu Anak Krakatau 6 Sep 2026) | GG22 🆕 | R+O | transportasi · Indonesia | Kenapa bandara ditutup saat gunung meletus, padahal gunungnya jauh? → British Airways 9, 24 Jun 1982: keempat mesin 747 mati di atas abu Galunggung, pesawat meluncur, lalu mesin hidup lagi | 2 | 2 | 3 | 1 | 2 | 2 | 16 | Setiap penerbangan yang batal karena abu adalah warisan malam ketika empat mesin mati di atas Jawa Barat | EN raksasa dengan sudut kejadian (Mayday 6,3 jt, Mentour 4,8 jt, Smithsonian 4,3 jt); ID hanya berita penutupan bandara → G1. Tanpa korban jiwa. ⚠️ jalurnya bertahap (BA9 → kelompok studi abu ICAO → jaringan VAAC 1990-an) — cari sumber yang menyebut BA9 sebagai pemicu; jejak ID: VONA PVMBG, penutupan Ngurah Rai. Kutip pengumuman kapten persis |
| S011 ✓ `videos/S011-stadion-duduk` · riset ✓ 2026-11-24 (+ licensed standing 2022) | GG05 | F | olahraga & kerumunan | Kenapa stadion besar tidak punya tribun berdiri lagi? → Hillsborough 1989 | 2 | 2 | 3 | 2 | 1 | 2 | 16 | Kursi di stadion bukan soal nyaman, tapi soal menghitung orang | F untuk penggemar bola; **Kanjuruhan dipakai di jejak (pemilik 2026-11-24): fakta renovasi kursi saja, tanpa menyalahkan** |
| S012 | GG04 | F+O | transportasi | Kenapa kapal wajib punya sekoci untuk semua penumpang? → Titanic 1912 → SOLAS | 2 | 2 | 2 | 1 | 2 | 2 | 15 | Sekoci Titanic cukup secara hukum, dan itulah masalahnya | F3; R untuk penumpang feri; orang nyata: pelaut/petugas sekoci; jejak ID aturan feri ⚠️. Video panjang L03 setopik → Short dibuat terpisah |
| S013 | GG25 🆕 | **F+R+O** | Indonesia · uang | Kenapa tabunganmu di bank dijamin pemerintah sampai Rp2 miliar? → krisis moneter 1997–98: 16 bank ditutup Nov 1997, nasabah antre menarik uang → penjaminan 1998 → LPS (UU 24/2004) | 2 | 3 | 0 | 2 | 2 | 2 | 16 | Logo LPS di pintu bank lahir dari antrean panik 1998 | C0 = celah (hanya video "aman nggak nabung di…"). ⚠️ angka & UU. Cerita **berhenti di bank**: tanpa kerusuhan Mei 1998 (Ditahan), tanpa menyalahkan tokoh politik |
| S014 | GG10 | R+O | teknologi & industri | Kenapa ada angka kualitas udara di HP-mu? → Kabut Besar London 1952 | 2 | 2 | 2 | 1 | 2 | 2 | 15 | Angka polusi yang kamu cek lahir dari lima hari kabut yang membunuh ribuan orang | F0; R lewat polusi Jakarta; Clean Air Act 1956 ⚠️; ISPU ⚠️ |
| S015 | GG18 | R+O | bencana alam | Kenapa rumahmu seharusnya tahan gempa, dan kenapa banyak yang tidak? → Gempa Yogya 2006 (atau Kobe 1995) | 2 | 2 | 2 | 1 | 2 | 2 | 15 | Aturan bangunan tahan gempa ada, yang tidak ada: yang menaatinya | Vox Turki 5,8 jt (EN); ⚠️ pilih kejadian: Yogya 2006 → SNI 1726 revisi? atau Kobe 1995. Bila dipilih Yogya = topik Indonesia (atur jarak) |
| S016 | GG06 | F+O | Indonesia · bencana alam | Kenapa ada "tahun tanpa musim panas" dan hubungannya dengan sepeda? → Tambora 1815 | 3 | 1 | 2 | 1 | 2 | 2 | 15 | Gunung di Sumbawa membuat Eropa kelaparan, lalu melahirkan sepeda | R rendah (bukan aturan harian) → episode variasi; klaim sepeda ⚠️ |

## Ditunda (riset sudah dimulai)
| Kode | Cocok | Kat | Pertanyaan sekarang → kejadian | K | P | C | G | I | V | Skor | Bekal | Catatan / risiko |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| GG11 ⏸ ditunda 2026-11-16 (riset draf: `riset-ditunda/GG11-pintu-pabrik/`) | F+R | teknologi & industri · kebakaran | Kenapa pintu pabrik dilarang dikunci saat jam kerja? → Triangle Shirtwaist 1911 | 2 | 3 | 3 | 1 | 2 | 2 | 18 | Aturan K3 ditulis dengan darah 146 pekerja | Nadia Omara 3,7 jt ID (F naik, tapi sudut tragedi sudah dipakai) → sudut kita aturan; UU 1/1970 ⚠️; orang nyata: pekerja yang selamat, Frances Perkins (saksi) ⚠️ · **Riset 2026-11-16:** larangan mengunci pintu pabrik SUDAH ADA sebelum 1911 (Labor Law NY §80; pemilik didakwa pasal itu & dibebaskan) → hook "dilarang dikunci gara-gara Triangle" = mitos; sudut jujur = pembalik "aturannya sudah ada, tak ada yang memeriksa" + NFPA 101 → Permen PU 26/2008 (⚠️ teks primer NFPA). Ditunda pemilik: pintu pabrik hanya relate untuk pekerja, cari topik yang dikenal semua kalangan |
| GG30 ⏸ ditunda 2026-11-20 (riset 21 klaim: `riset-ditunda/GG30-elpiji/`) | **F+R** | Indonesia · rumah tangga | Kenapa regulator dan selang elpiji harus ber-SNI? → rentetan ledakan tabung 3 kg 2010 sesudah konversi minyak tanah | 1 | 3 | 2 | 2 | 2 | 2 | 16 | Label SNI di regulator dapurmu lahir dari tahun ketika "tabung melon" meledak hampir tiap minggu | F: ledakan 2010 diingat banyak orang; R3: tiap dapur. C2 dari video cek tabung (3,4 jt; 1,75 jt), belum ada yang menceritakan 2010. Temuan cepat: survei BSN 2010 (selang 100 % tak sesuai SNI), ±9 juta tabung tanpa SNI, revisi 6 SNI wajib Jan 2011 ⚠️ pastikan aturan mana yang lahir karena 2010. Langkah aman dikutip Pertamina/BSN |

## Perkuat sudut (12–14, atau gerbang 0 lemah)
| Kode | Cocok | Pertanyaan sekarang → kejadian | Skor | Catatan |
|---|---|---|---|---|
| GG35 🆕 | R+O | Kenapa power bank tidak boleh dipakai di pesawat? → kebakaran Air Busan, 28 Jan 2025 | 15 | Skor lolos, tapi **sebabnya ganda**: SE Dirjen Hubud 015/2018 sudah melarang mengisi daya pakai power bank di pesawat jauh sebelum Air Busan; Air Busan memicu aturan Korea/Jepang, bukan Indonesia. ⚠️ cari satu kejadian yang memicu SE 2018 dulu |
| GG33 🆕 | R+O | Kenapa kota punya saluran got tertutup? → "Great Stink" London 1858 → selokan Bazalgette | 14 | Weird History 1,09 jt (EN); jejak ID lemah (Selokan Mataram beda sejarah); K2 P2 |
| GG27 🆕 | F+O | Kenapa paspor sekarang ada chip? → 9/11 → UU AS 2002 mewajibkan paspor biometrik → standar ICAO | 13 | F3 (9/11), P2; C0; ⚠️ rantai lewat aturan Visa Waiver AS; e-paspor ID 2014. V1 (chip sulit digambar dramatis) |
| GG29 🆕 | O | Kenapa toilet pesawat masih punya asbak padahal merokok dilarang? → Varig 820, 1973 (api dari tempat sampah toilet) | 13 | K3, O sangat kuat, tapi P1 dan ⚠️ kaitan asbak ↔ Varig 820 belum terbukti (aturan asbak FAA). Cek sumber dulu |
| GG32 🆕 | F+O | Kenapa di Singapura dilarang jual permen karet? → permen karet di sensor pintu MRT, 1992 | 12 | Fakta terkenal & lucu, tapi bukan "kejadian besar", I0, P1 (hanya pelancong). Kandidat Short variasi ringan |
| GG36 🆕 | R+O | Kenapa Jakarta punya Banjir Kanal Barat? → banjir besar Batavia 1918 → rencana Van Breen | 12 | C0, P2 hanya warga Jakarta; ⚠️ rantai 1918 → kanal 1919–22 |
| GG08 | O | Kenapa obat baru diuji bertahun-tahun? → thalidomide 1957–62 | 17 | Skor tinggi tapi F1/R1: penonton awam tak kenal kejadiannya dan jarang menyentuh uji klinis → butuh pintu masuk (obat mual ibu hamil) |
| GG13 | R+O | Kenapa jendela pesawat bulat? → jatuhnya Comet 1954 | 14 | Gerbang 0 kuat, tapi Real Engineering sulih ID 1,9 jt sudah pakai sudut sama → tokoh: insinyur uji tekan di kolam air |
| GG16 | R+O | Kenapa 1 Mei libur? → Haymarket, Chicago 1886 | 14 | Si Juki 109 rb (sudut sama, ringan); libur nasional ID sejak 2014 ⚠️; tokoh: buruh Chicago |
| GG15 | O | Kenapa di bandara Amerika harus lepas sepatu? → "shoe bomber" 2001, dicabut 2025 | 13 | R hanya penumpang ke AS; twist aturan baru dicabut Juli 2025 ⚠️ |
| GG17 | F+R | Kenapa sabuk pengaman? → kecelakaan Putri Diana 1997 (kesadaran, bukan aturan) | — | BBC 1983 2 jt (EN); Diana = F3 R3, tapi ⚠️ bukti sebab-akibat lemah (kampanye, bukan UU) → cek dulu sebelum diskor |
| GG12 | F | Kenapa balon udara pakai helium? → Hindenburg 1937 | 12 | Hanya F; R0 → ditahan kecuali ada jejak harian |

## Dibuang
- GG19 tanggal kedaluwarsa (TED-Ed 7,4 jt, Kok Bisa 949 rb): permintaan besar, O kuat, tapi **tidak ada kejadian besar** penyebab (lahir bertahap 1970-an) → bukan format channel ini. Simpan untuk channel lain.
- GG20 mode pesawat: tanpa kejadian besar (aturan FCC 1991); permintaan ID kecil.
- GG21 libur Sabtu–Minggu (Ford 1926): tanpa kejadian dramatis; C0.
- GG34 tanda EXIT "orang berlari" hijau ← kebakaran Sennichi 1972 (2026-11-15): **sebab-akibat tak terbukti**. Desain Yukio Ota lahir dari lomba akhir 1970-an; sumber hanya mengaitkan kebakaran Sennichi/Taiyo dengan revisi UU bangunan & UU pemadam, bukan dengan lambangnya.
- GG26 logo halal ← isu lemak babi 1988 (2026-11-15, pemilik): **jawabannya sudah terasa wajar bagi penonton** — Indonesia mayoritas Muslim, jadi logo halal tidak memancing "kenapa?" (K/O lemah) dan hook-nya ambigu. Sebab-akibat LPPOM 1989 sendiri terbukti (halalmui.org).
- GG31 jembatan Jamarat bertingkat ← desak-desakan Mina 2006 (2026-11-15): skor 9 (P1 hanya jemaah haji, V1 karena hanya bisa digambar lewat kerumunan korban), topik agama + korban Indonesia → tidak cocok untuk Short.

## Ditahan
Lihat `rubrik.md`. Kanjuruhan 2022 hanya bila pemilik memutuskan.

## Temuan data
- Putaran 1 (13 kandidat): sudut "aturan yang lahir" hampir kosong di YouTube ID; yang ramai menceritakan tragedinya (Nadia Omara, Kamar Film). Kueri "kenapa…" ID sering memunculkan video acak → C selalu dikoreksi dari judul.
- Putaran 2 (8 kandidat, gerbang 0): topik F+R terkuat (Bom Bali → periksa mal) justru C0 = belum ada yang membuatnya. Topik dengan permintaan terbesar (kedaluwarsa) tidak punya kejadian penyebab → ditolak format.
- Putaran 3 (15 kandidat, 2026-11-15, berangkat dari benda harian: HP/WA, game, dapur, bank, bandara, paspor): 6 lolos, 6 perkuat, 3 dibuang (GG26 oleh pemilik). Kueri ID "kenapa…" kini tertimbun video Roblox/horor (C mentah 3 untuk GG23/GG29/GG34 → dikoreksi). Pola baru: topik "teknologi harian" (WA, peringatan game, nomor darurat) punya R tertinggi tapi C0 di ID → celah, bukan tanda tak diminati. Topik Indonesia baru (elpiji, LPS) semua C0–2 dan belum pernah diceritakan sebagai sebab-akibat.

## Riwayat
- 2026-11-12 — dibuat; 13 kandidat.
- 2026-11-12 — Gerbang 0 F/R/O (pemilik); +8 kandidat; antrean disusun ulang: 12 antrean, 6 perkuat, 3 dibuang.
- 2026-11-12 — dua jalur (pemilik): antrean PANJANG peristiwa yang mengubah dunia (12 kandidat, semua C ≥ 2) + antrean SHORTS sebab-akibat; jalur Shorts terpisah (tanpa Short pasangan, pemilik 2026-11-12).
- 2026-11-15 — perbaikan bank (pemilik): nama channel diperbarui; S001/S002 dipindah ke "sudah tayang"; putaran 3 (+7 lolos, +6 perkuat, +2 dibuang); antrean Shorts disusun ulang jadi 16 topik (S003–S018; GG26 halal dibuang pemilik: jawabannya terasa wajar) dengan aturan keragaman (GG07 tsunami turun ke S005 karena S002 sudah topik Indonesia).
- 2026-11-16 — S003 dan L001 Krakatau dipindah ke bagian "sudah tayang / terjadwal"; catatan data penonton diperbarui.
- 2026-11-16 — GG11 pintu pabrik ditunda pemilik (larangan sudah ada sebelum 1911; hanya relate untuk pekerja); GG03 segel obat naik ke S004, antrean S005–S017 dinomori ulang.

- 2026-11-17 — S004 segel obat diunggah & terjadwal (17 Nov 17.00 WIB), dipindah ke "sudah tayang"; antrean berikutnya mulai S005.
- 2026-11-17 — S005 rambu evakuasi tsunami diunggah & terjadwal (18 Nov 17.00 WIB), dipindah ke "sudah tayang"; antrean berikutnya mulai S006.
- 2026-11-19 — S006 WhatsApp diunggah & terjadwal (19 Nov 17.00 WIB), dipindah ke "sudah tayang". GG28 nomor darurat naik ke S007 (aturan maks. 1 topik Indonesia tiap 3 video: S005 tsunami = Indonesia); elpiji GG30 → S008, kokpit GG09 → S009. Riset S007: Hansard 9 Des 1935 mencatat Kantor Pos membantah keterlambatan operator (pemadam tiba 06.36–06.37 lewat tiang alarm) → hubungan "telepon tak dijawab → penyelidikan → 999" terbukti, "tewas karena telepon" tidak.
- 2026-11-20 — uji hook (`uji-hook.md`): GG01 pintu darurat naik ke S010, GG22 Galunggung turun ke S011 (S008 elpiji = Indonesia; maks. 1 topik Indonesia tiap 3 video).
- 2026-11-20 — GG30 elpiji ditunda pemilik sesudah riset: aturan yang terbukti lahir dari 2010 hanya SNI karet perapat/penukaran selang (SNI regulator sudah wajib 2008); "kenapa harus SNI" terasa wajar ("biar aman") dan penonton tak memperhatikan label SNI. Antrean dinomori ulang: S008 pintu darurat GG01 (Tes A pertama), S009 kokpit, S010 Galunggung, S011 stadion, S012 Titanic, S013 LPS, S014 udara, S015 gempa, S016 Tambora (maks. 1 topik Indonesia tiap 3 video).
