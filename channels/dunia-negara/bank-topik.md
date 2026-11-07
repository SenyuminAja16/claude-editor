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
| 001 | CN | Kenapa orang Belanda tertinggi di dunia | 18 | Kok Bisa? 1,1 jt membuktikan minat ID | tinggi badan = gen + gizi + seleksi; dan rata-rata tinggi Belanda kini mulai turun ⚠️ |
| 002 | AT | Norwegia: dilarang meninggal di Longyearbyen | 20 | Taruhan maut + absurd; HAI 3,2 jt & The Atlantic 1 jt membuktikan minat | permafrost menyimpan jasad (dan virus flu 1918 yang diambil peneliti dari makam Longyearbyen) → kenapa aturan itu soal ilmu, bukan takhayul ⚠️ |
| 003 | TM | Danau Natron: hewan "membatu" | 20 | Twist "separuh benar"; tayang setelah Darvaza agar TM tidak berurutan | danau mematikan justru jadi tempat paling aman bagi flamingo bertelur (predator tak berani); "membatu" = natron, garam yang juga dipakai Mesir kuno untuk mumi ⚠️ |
| 004 | CN | Kawah Ijen: api biru Indonesia | 19 | ID bangga, EN penasaran; sudut penambang belerang memberi taruhan | api biru = gas belerang yang terbakar, bukan lava; kenapa warnanya biru dan harga yang dibayar penambang ⚠️ |
| 005 | AT | Obat flu biasa yang terlarang dibawa ke Jepang | 17 | Berguna untuk turis (taruhan: ditahan bea cukai). Jarak 3 dari 005; perkuat sudut sebelum produksi | obat bebas di sini bisa tergolong narkotika di negara lain (pseudoefedrin) → kenapa batas legal tiap negara beda; berguna langsung bagi pelancong ⚠️ |
| 006 | TM | Derinkuyu, kota bawah tanah | 19 |  | trivia populer; bisa diperdalam: sistem ventilasi & batu pintu bergulir sebagai teknologi pertahanan, ditemukan 1963 saat renovasi rumah ⚠️ |

### Passport Doodle (EN)
| No | Seri | Topik | Skor | Alasan | Sudut menarik (opsional) |
|---|---|---|---|---|---|
| 001 | CN | Swiss: bunker nuklir untuk semua penduduk | 22 | Taruhan tinggi (perang), permintaan terbukti (2 video ±9,6 jt), mudah digambar | hukum 1963 + netralitas bersenjata: kenapa negara netral justru paling siap perang ⚠️ |
| 002 | AT | Jepang: lingkar pinggang diukur ("Metabo law") | 18 | Aturan absurd + konsekuensi tubuh | cara negara mengubah kebiasaan lewat insentif ke perusahaan/pemda, bukan denda ke warga ⚠️ |
| 003 | TM | Darvaza, "Gerbang Neraka" Turkmenistan | 21 | Takjub + bahaya, visual api kuat, kisah "salah hitung" Soviet | bocoran metana lebih berbahaya bagi iklim daripada apinya; membakar justru "lebih baik" → sudut metana, bukan sekadar "gerbang neraka" ⚠️ |
| 004 | CN | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong (Kawah Ijen dipindah ke ID: kurang familiar bagi penonton global) |  |
| 005 | AT | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong setelah antrean dipisah per channel |  |
| 006 | TM | **kandidat baru** (isi lewat `/cari-topik`) | — | slot kosong setelah antrean dipisah per channel |  |

**Celah:** stok AT paling tipis (hanya 2 kandidat ≥ 18). Setiap pekan tambah ≥ 2 kandidat per channel dan cek dengan `cek_topik.py`.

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
| Point Nemo | TM | Titik terjauh dari daratan; manusia terdekat sering astronaut ISS; kuburan satelit | 2 | 2 | 3 | 1 | 2 | 2 | 1 | 17 | Perkuat sudut "kuburan pesawat luar angkasa" (G) |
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
| Dilarang meninggal di Longyearbyen | AT | Tanah beku (permafrost) membuat jenazah tidak terurai; warga sakit parah dikirim ke daratan Norwegia | 3 | 3 | 2 | 1 | 2 | 2 | 1 | 20 | "Ilegal" sebenarnya berlebihan (tidak ada pasal yang menghukum orang mati), jadikan twist. Sudut ID: Indonesia di Kutub Utara (118 rb) |
| Aturan-aturan Korea Utara | AT | Daftar "aturan gila" yang beredar | 3 | 3 | 3 | 1 | 2 | 2 | 0 | — | **Ditahan**: banyak mitos (mis. potongan rambut wajib) + politik. Hanya sebagai episode MITOS/FAKTA bersumber |
| Obat flu terlarang di Jepang | AT | Obat dengan pseudoefedrin dibatasi untuk dibawa masuk | 2 | 2 | 1 | 2 | 2 | 2 | 2 | 17 | Keselamatan/kesehatan → sumber resmi (MHLW). Cek permintaan spesifik lagi (hasil cek tercampur video umum) |
| Tarif turis Bhutan per hari | AT | Wisatawan bayar biaya harian (SDF) | 2 | 2 | 1 | 1 | 2 | 2 | 1 | 15 | Angka sering berubah, cek terbaru |
| Larangan vape Thailand | AT | Membawa/memakai vape bisa didenda/dipenjara | 1 | 3 | 1 | 1 | 2 | 2 | 1 | 15 | Hukum sering berubah; sudut "turis ditahan" |
| Duduk di Tangga Spanyol, Roma | AT | Denda untuk duduk di tangga (sejak 2019) | 2 | 1 | 0 | 1 | 2 | 2 | 1 | 9 | Dibuang (atau masuk kompilasi) |
| Jepang tanpa tempat sampah | CN | Keluhan #1 turis + pencabutan tempat sampah pasca-sarin 1995 (pilot dihapus; riset di `_template/contoh/research.md`) | 3 | 2 | – | 2 | 2 | 2 | 2 | ±19 | Skor retrospektif (C belum dicek); kunci B = keluhan turis + serangan sarin |

## Cara menambah topik
Tambah baris, jalankan `cek_topik.py` dengan kueri EN + ID, isi skor, urutkan. Topik yang sudah tayang dipindah ke
`series/<seri>.md` → "Daftar episode" dengan hasil views agar rubrik bisa dikalibrasi.

## Riwayat perubahan
- 2026-11-07 — Kawah Ijen dipindah ke Selayang Bumi (pemilik: pakai topik yang familiar bagi penontonnya; Ijen tidak familiar di luar).
- 2026-11-07 — antrean dipisah per channel, default topik ID ≠ EN; slot kosong untuk /cari-topik (pemilik: "walaupun tema sama topiknya berbeda").
- 2026-11-07 — pilot 001 Jepang dihapus (pemilik: mulai dari nol); topiknya kembali jadi kandidat biasa.
- 2026-11-07 — kolom "Sudut menarik (opsional)" di antrean (pemilik: isi harus menarik, tanpa aturan ketat).
- 2026-11-07 — antrean jadi rotasi seri CN → AT → TM (002–010) + 6 kandidat AT baru (permintaan pemilik).
- 2026-11-07 — dibuat: 22 kandidat diberi skor + antrean 002–006 (permintaan pemilik: "pastikan topik menarik").
