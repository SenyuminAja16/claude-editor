# Bedah empiris Shorts edukasi/fakta animasi & faceless berbahasa Indonesia: high vs low performer, dibandingkan dengan Turis Apes 001–002

Catatan riset, diukur 2026-11-11. Sampel: 35 Shorts, yaitu 33 pembanding dari 14 channel ditambah 2 video kita. Semua angka views, subscriber, tanggal, dan durasi diambil dari metadata publik YouTube (`yt-dlp --write-info-json`) pada 2026-11-11.

**Metode (baca dulu, penting untuk menimbang bobot temuan)**
- **Pemilihan.** Katalog Shorts per channel diambil dengan `yt-dlp --flat-playlist -J <channel>/shorts`, tanpa `lang=id`. Data mentah ada di scratchpad `chv/`. Dari setiap channel saya mengambil video **≥1 jt views** (H) dan video **terendah di channel yang sama** (L). Untuk channel besar, angka L-nya bisa 20–60 rb views; batas <10 rb hanya tercapai di channel kecil dan di beberapa video channel besar. Channel kecil (Fakta Data 1.050 subs, Oh Ternyata 337, Seputar Dunia 15, Stickmation Story ID 45, dheclaymotion 1.960, DuniaScope 44,5 rb) saya temukan lewat `ytsearch` dengan kata kunci "fakta unik negara", "fakta sains animasi", dan sejenisnya.
- **Unduhan.** Video diunduh dalam resolusi rendah (format 18, 360p) ke `scratchpad/bedah/` hanya untuk dianalisis, lalu **dihapus** setelah pengukuran. Tidak ada yang di-commit.
- **Potongan/perubahan visual.** Skor adegan ffmpeg dihitung per frame (`select=gte(scene,0)` + `metadata=print`). Saya melaporkan dua ambang: **≥0,30** (potongan keras) dan **≥0,15** (perubahan visual yang lebih lunak). Deteksi yang berjarak <0,25 dtk digabung jadi satu. **Keterbatasan:** pada animasi flat, gerakan di dalam frame (zoom, karakter bergerak) tidak terhitung. Crossfade lambat juga sering lolos. Jadi angka ini adalah *tingkat pergantian adegan*, bukan ukuran "seberapa hidup" sebuah video.
- **Kecepatan bicara.** Jumlah kata dihitung dari subtitle otomatis YouTube (ASR `id-orig`). Ada 6 video yang tidak punya subtitle, atau terkena HTTP 429 saat diambil. Untuk keenamnya saya memakai faster-whisper `small` lokal. Hasilnya disajikan sebagai **kata per detik durasi penuh** (`wps`). ASR bisa salah eja, tetapi jumlah katanya cukup stabil untuk perbandingan antarvideo. Video kita sendiri juga diukur dengan ASR YouTube agar setara. Patokan nominal 2,4 kata/dtk untuk suara Brian tidak dipakai.
- **Visual & struktur.** Untuk setiap video saya membuat lembar kontak 12 frame (0,3; 1; 2; 3,5; 5; 7,5 dtk, lalu 6 frame merata sampai akhir) dan memeriksanya secara manual. Linimasa transkrip per 4 detik dipakai untuk menentukan detik hook, detik jawaban, dan jenis penutup.
- **Audio.** Saya mengukur total jeda senyap (`silencedetect -40 dB, ≥0,25 dtk`) dan loudness terintegrasi (`ebur128`). Ini **bukan** ukuran kepadatan musik/SFX yang andal. Jenis narator (manusia/AI) **tidak bisa saya verifikasi** dari data ini, kecuali host yang tampil di kamera dan dub yang jelas (lihat Gaps).
- **Confound besar.** (1) Ukuran channel: 263 rb–10,4 jt subs untuk H, 15–8,25 jt subs untuk L. (2) **Umur video**: beberapa L baru berumur 6–22 hari dan views-nya masih bisa naik, sedangkan banyak H berumur 1–5 tahun. (3) Topik. (4) Lima video berformat lain, bukan animasi/faceless (vlog, podcast, vox-pop, host di kamera). Kelimanya saya tandai dan saya keluarkan dari perhitungan median. **n kecil: perbedaan di bawah ini adalah petunjuk, bukan bukti statistik.**

---

## 1. Tabel ukur mentah: apa yang terukur di 35 Shorts?

### Takeaway
Semua angka di bawah diukur, bukan dikarang. Kolom yang berupa penilaian manual diberi tanda (*). Video kita adalah yang **terpanjang** di seluruh sampel (93 dan 113 dtk; high performer maksimum 62 dtk). Video kita juga memakai **kata paling banyak** (200–216; median high performer 98). Selain itu, Finlandia 001 punya **tingkat pergantian adegan hampir nol** (0,1 per 10 dtk), tingkat yang hanya ditemui di video low performer.

### Cited Findings

**Tabel A — metrik terukur.** Grup: H = ≥1 jt views, atau video terbaik di channel kecil (ditandai). L = video terendah/rendah di channel yang sama. OFF = format bukan animasi/faceless (dikeluarkan dari median). Kolom "Ptg/10dtk" berisi potongan keras ≥0,30 / perubahan ≥0,15 per 10 detik. Sumber `wps`: ASR YouTube, kecuali yang ditandai W (whisper).

| Grp | Channel (subs) | Video | Upload (umur) | Views | Durasi (dtk) | Ptg/10dtk | Kata | wps |
|---|---|---|---|---|---|---|---|---|
| H | Kok Bisa? (6,48 jt) | [xPYu0zuNMFs](https://www.youtube.com/shorts/xPYu0zuNMFs) | 2025-05-02 (558 h) | 1.731.146 | 57 | 0,7 / 3,2 | 193 | 3,39 |
| H | Kok Bisa? | [kS7TInqAuQM](https://www.youtube.com/shorts/kS7TInqAuQM) | 2025-01-17 (663 h) | 1.221.504 | 59 | 1,4 / 2,4 | 155 | 2,63 |
| L | Kok Bisa? | [R6OQoqdg9dY](https://www.youtube.com/shorts/R6OQoqdg9dY) | 2026-05-22 (173 h) | 44.811 | 85 | 2,5 / 4,2 | 261 | 3,07 |
| L | Kok Bisa? | [ajYD7eF7VcU](https://www.youtube.com/shorts/ajYD7eF7VcU) | 2026-05-21 (174 h) | 45.838 | 75 | 1,2 / 3,9 | 244 | 3,25 |
| H | Dolewak (1,65 jt) | [f7jHo7Rrdp8](https://www.youtube.com/shorts/f7jHo7Rrdp8) | 2026-06-21 (143 h) | 4.633.380 | 62 | 2,1 / 2,1 | 138 | 2,23 W |
| H | Dolewak | [AWU8RZatBi4](https://www.youtube.com/shorts/AWU8RZatBi4) | 2026-02-28 (256 h) | 4.317.428 | 39 | 1,5 / 2,3 | 86 | 2,21 |
| L | Dolewak | [pQ2xvuTuyA8](https://www.youtube.com/shorts/pQ2xvuTuyA8) | 2026-10-27 (15 h) | 21.265 | 48 | 2,1 / 2,3 | 129 | 2,69 |
| L | Dolewak | [1AS62eF5Z3Y](https://www.youtube.com/shorts/1AS62eF5Z3Y) | 2026-10-20 (22 h) | 29.250 | 32 | 1,9 / 2,5 | 63 | 1,97 |
| H | Sedikit Masuk Akal (8,25 jt) | [jUbVC4ZylJg](https://www.youtube.com/shorts/jUbVC4ZylJg) | 2024-03-22 (964 h) | 4.050.683 | 46 | 1,5 / 2,6 | 95 | 2,07 |
| H | Sedikit Masuk Akal | [SRzUgZYm0KE](https://www.youtube.com/shorts/SRzUgZYm0KE) | 2024-03-21 (965 h) | 1.415.851 | 44 | 1,1 / 2,5 | 92 | 2,09 |
| L | Sedikit Masuk Akal | [8kJtjXRuvkI](https://www.youtube.com/shorts/8kJtjXRuvkI) | 2025-06-16 (513 h) | 23.706 | 17 | 1,2 / 2,9 | 25 | 1,47 |
| OFF-L | Sedikit Masuk Akal | [4_aCPCeFNJg](https://www.youtube.com/shorts/4_aCPCeFNJg) (vox-pop) | 2026-08-11 (92 h) | 3.436 | 65 | 0,5 / 0,5 | 111 | 1,71 |
| H | Singkat Cerita (341 rb) | [DnKG4dudsYE](https://www.youtube.com/shorts/DnKG4dudsYE) | 2026-04-27 (198 h) | 1.596.865 | 29 | 0,0 / 2,4 | 82 | 2,83 |
| H− | Singkat Cerita | [gwTUbum_xhw](https://www.youtube.com/shorts/gwTUbum_xhw) | 2026-09-26 (46 h) | 896.559 | 26 | 0,0 / 3,1 | 87 | 3,35 |
| L | Singkat Cerita | [O3jTm45strM](https://www.youtube.com/shorts/O3jTm45strM) | 2026-09-28 (44 h) | 6.670 | 21 | 0,0 / 4,3 | 61 | 2,90 |
| L | Singkat Cerita | [4T9shQy10yM](https://www.youtube.com/shorts/4T9shQy10yM) | 2026-09-17 (55 h) | 12.292 | 24 | 0,0 / 2,9 | 74 | 3,08 |
| H | SISI TERANG (10,4 jt) | [skSJaUwFmls](https://www.youtube.com/shorts/skSJaUwFmls) | 2021-11-22 (1815 h) | 1.951.047 | 57 | 2,3 / 3,2 | 150 | 2,63 |
| L | SISI TERANG | [bkmpW6f6xNg](https://www.youtube.com/shorts/bkmpW6f6xNg) | 2023-07-14 (1216 h) | 66.000 | 54 | 3,1 / 9,8 | ~0 (lagu) | – |
| H | SolarBalls Indonesia (263 rb) | [58-NWz9x_L0](https://www.youtube.com/shorts/58-NWz9x_L0) | 2024-02-20 (995 h) | 4.263.625 | 51 | 2,0 / 2,0 | 98 | 1,92 |
| H | SolarBalls Indonesia | [OUL57Op4x_s](https://www.youtube.com/shorts/OUL57Op4x_s) | 2026-07-27 (107 h) | 3.025.977 | 7 | 0,0 / 0,0 | 0 (musik) | – |
| L | SolarBalls Indonesia | [iL2n8dZfnos](https://www.youtube.com/shorts/iL2n8dZfnos) | 2026-10-25 (17 h) | 17.525 | 56 | 5,2 / 7,5 | 157 | 2,80 |
| H (mid) | INVOICE INDONESIA (1,77 jt) | [_ATftEVLiOk](https://www.youtube.com/shorts/_ATftEVLiOk) | 2023-12-26 (1051 h) | 216.719 | 48 | 0,4 / 1,0 | 94 | 1,96 |
| L | INVOICE INDONESIA | [w_BX2w6YIVo](https://www.youtube.com/shorts/w_BX2w6YIVo) | 2024-01-08 (1038 h) | 5.548 | 54 | 0,0 / 0,0 | 110 | 2,04 |
| H (kecil) | Fakta Data (1.050) | [3OCobdxnLMw](https://www.youtube.com/shorts/3OCobdxnLMw) | 2022-10-30 (1473 h) | 71.237 | 28 | 0,0 / 0,7 | 0 (musik) | – |
| L | Fakta Data | [1tGrsguqLe8](https://www.youtube.com/shorts/1tGrsguqLe8) | 2022-10-27 (1476 h) | 6 | 33 | 0,3 / 0,3 | 0 (musik) | – |
| H (kecil) | Oh Ternyata (337) | [ZmKnk5hsAxw](https://www.youtube.com/shorts/ZmKnk5hsAxw) | 2023-09-26 (1142 h) | 31.004 | 41 | 0,0 / 0,0 | 90 | 2,20 |
| L | Oh Ternyata | [qjV5nQr2-vI](https://www.youtube.com/shorts/qjV5nQr2-vI) | 2023-07-18 (1212 h) | 48 | 28 | 0,0 / 0,0 | 41 | 1,46 |
| L | DuniaScope (44,5 rb) | [MvRTukE_RwQ](https://www.youtube.com/shorts/MvRTukE_RwQ) | 2025-09-02 (435 h) | 506 | 57 | 2,3 / 3,9 | 120 | 2,11 |
| L | Seputar Dunia (15) | [lx9H7Usuqxg](https://www.youtube.com/shorts/lx9H7Usuqxg) | 2023-09-26 (1142 h) | 151 | 60 | 1,5 / 2,5 | 141 | 2,35 |
| L | Stickmation Story ID (45) | [KchR7e7AXGg](https://www.youtube.com/shorts/KchR7e7AXGg) | 2026-11-05 (6 h) | 1.770 | 51 | 1,6 / 2,5 | 122 | 2,39 |
| L | dheclaymotion (1.960) | [KzZSHq7EizI](https://www.youtube.com/shorts/KzZSHq7EizI) | 2026-10-26 (16 h) | 1.459 | 77 | 0,9 / 0,9 | 161 | 2,09 |
| OFF-H | Sepulang Sekolah (2,49 jt) | [d7W3q1TprA4](https://www.youtube.com/shorts/d7W3q1TprA4) (vlog) | 2025-02-16 (633 h) | 1.796.129 | 80 | 4,0 / 4,8 | 259 | 3,24 |
| OFF-L | Sepulang Sekolah | [ZBM1E42H-2Y](https://www.youtube.com/shorts/ZBM1E42H-2Y) (podcast) | 2025-03-09 (612 h) | 59.653 | 109 | 1,9 / 2,3 | 338 | 3,10 |
| **KITA** | Turis Apes (3) | [uDRRBEvPT74](https://www.youtube.com/shorts/uDRRBEvPT74) 001 Finlandia | 2026-11-10 (1 h) | 80 | 113 | **0,0 / 0,1** | 200 | **1,77** |
| **KITA** | Turis Apes (3) | [KsvQjiZwrX0](https://www.youtube.com/shorts/KsvQjiZwrX0) 002 Zimbabwe | 2026-11-11 (0 h) | 1.162 | 93 | 1,0 / 1,6 | 216 | 2,32 |

Catatan tabel: views Zimbabwe tercatat 1.162 pada pukul pengambilan. Angka ini sudah naik dari ±860 yang disebut pemilik. Untuk video INVOICE `w_BX2w6YIVo`, rendisi 360p yang saya unduh menampilkan **satu gambar diam selama 54 dtk** dengan caption macet "DAN TELUK". Audionya juga hampir senyap (−70 LUFS), padahal YouTube punya transkrip ASR-nya. Kemungkinan unggahannya rusak, tetapi saya tidak bisa memastikannya.

**Tabel B — penilaian manual (*) dari lembar kontak + transkrip.** "Teks besar 0–2 dtk" berarti judul/headline besar, bukan caption per kata. "Hook" = detik pertama klaim/pertanyaan mengejutkan. "Jawaban" = detik inti "kenapa/bagaimana" dijawab (dan % durasi).

| Video | Gaya visual* | Karakter & ukuran* | Narasi* / register* | Humor* | Teks besar 0–2 dtk* | Hook (dtk) | Jawaban (dtk, %) | Penutup* | Pola judul |
|---|---|---|---|---|---|---|---|---|---|
| KB xPYu (H) | host di kamera 0–2 dtk lalu 2D flat imut; caption 1 kata di tengah | host + anak kartun ±50% layar | host manusia; gaul ("tuh", "sesek") | tipis | tidak | 4 ("anak meninggal karena main pasir") | 20 (35%) + lapis kedua (DNA/kanker) 40–48 | tips + "seperti biasa, terima kasih" + kartu Discord | narasi kejut "Anak Ini Main di Pasir… Lalu Tewas" |
| KB kS7T (H) | **dibuka animasi** (Bumi & Matahari berwajah); "ADIOS.." besar di 2 dtk; host disisipkan | planet berwajah ±60% | host; gaul | ringan ("ngeri", "gila banget") | di 2,0 dtk | 4–8 (planet tanpa bintang) | 19 (32%); lapis kedua 44–48 | terima kasih + Discord | frasa benda deskriptif |
| KB R6OQ (L) | **host bicara ke kamera ±12 dtk pertama**, properti grafis | host besar; kartun kecil belakangan | host; gaul | main tebak-tebakan | tidak | 1 (pertanyaan) | **64–68 (75%)** | **CTA komentar** + terima kasih | pertanyaan "Ada Berapa…?" |
| KB ajYD (L) | host + kartun kecil ditempel | host besar | host; gaul | sedikit | tidak | 0–6 (pertanyaan) | 8–12 (11%), lalu penjelasan memanjang + **iklan Promag 60–67** | pertanyaan ke penonton + terima kasih | pertanyaan "Kenapa…?" |
| DOL f7jH (H) | 2D outline tebal; objek berwajah (plastik minyak, tangan); kata latar raksasa "GORENGAN" | objek ±60–80% layar | **dialog antar-karakter (≥2 suara)**; sangat gaul ("bang", "bro") | **kuat** ("beban hidup kita udah banyak") | ya (kata latar) | 0 visual premis; bahaya 19–36 | 30–46 (55%) | punchline/moral, **tanpa CTA** | santai "…Ya Ges" |
| DOL AWU8 (H) | 2D; anak + organ berwajah; subtitle kecil; headline di 3,5 dtk | anak ±60%, paru-paru penuh layar | dialog; gaul ("euy", "Bos") | **kuat, gelap di akhir** | tidak (3,5 dtk) | 0–4 (mitos mandi malam) | 10–20 (31%) | punchline gelap, tanpa CTA | topik kapital "PARU PARU BASAH" |
| DOL pQ2x (L, 15 h) | gaya lain: siluet hijab semi-realistis, otot realistis berwajah; watermark "Punya Dolewak" | otot penuh layar | dialog; gaul | rendah (nada kuliah: daftar 4 otot) | tidak | 0–4 (masalah) | 7–10 (17%) | nasihat "harus latihan" | masalah+tanya "LUTUT SERING SAKIT? …" |
| DOL 1AS6 (L, 22 h) | ilustrasi hijab semi-realistis + otot | penuh layar | dialog; gaul | plesetan "glowing/walking" | tidak | 0 | 12–16 | nasihat | plesetan |
| SMA jUbV (H) | stok timelapse + adegan 2D + maskot kecil di samping; caption frasa tebal miring | maskot ±30% tinggi, tidak bicara | VO tunggal; santai ("guys") | tidak | tidak | 0 (pertanyaan "Kok bisa…") | mengalir 4–40 | kartu "Subscribe" (visual), tanpa CTA verbal | "Beginilah Cara … Jarang Diketahui" |
| SMA SRzU (H) | stok mutiara + maskot | maskot ±30% | VO; santai | tidak | tidak | 0 (pertanyaan) | 12–24 (36%) | kartu Subscribe | pertanyaan ganda |
| SMA 8kJt (L) | host di kamera + klip stok rel | host | host; santai | tidak | tidak | 8–12 | 8–12 | kartu Subscribe | klikbait panjang |
| SC DnKG (H) | latar putih, ikon flat gaya Flaticon + panah merah + potongan foto; caption 1 kata besar | **tanpa karakter** | VO tunggal cepat; santai ("buncit", "bikin") | tidak | **ya (lingkaran 3-2-1)** | 0 (judul dibacakan) | per item ±8 dtk | **berhenti mendadak di item #1 (loop)** | "3 … Yang … !" |
| SC gwTU (H−) | template sama | tanpa | sama | tidak | ya | 0 | per item | berhenti mendadak | "3 Mie Instan Yang Ternyata Gak Laku di Indonesia !" |
| SC O3jT (L) | template sama | tanpa | sama | tidak | ya | 0 | per item | berhenti mendadak | "3 Tradisi Pernikahan Paling Menjijikkan di Dunia !" |
| SC 4T9s (L) | template sama | tanpa | sama | tidak | ya | 0 | per item | berhenti mendadak | "3 Kemacetan Paling Gila Gara-Gara Sound Horeg !" |
| ST skSJ (H) | campuran kartun komik + footage makro + tipografi | lebah kartun/footage | **dub** (Bright Side); semi-formal "kamu" | ringan ("Hicks, kasihan sekali kamu") | tidak (SFX "Bzz, boing" di 0) | 0 (pertanyaan) + plot twist 20–24 (lebah mati) | 32–52 | punchline sedih, tanpa CTA | "Bagaimana Cara Kerja…" |
| ST bkmp (L) | stok anjing + overlay bandana warna; potongan sangat cepat | – | **tanpa narasi** (lagu berlirik Inggris) | – | tidak | – | – | – | peringatan "Jika…, Menjauhlah" |
| SB 58-N (H) | 2D planet berwajah; **format 1:1** | planet ±70% | **dialog karakter (dub)**; santai | **kuat (ejekan "cincin jelekmu")** | tidak | premis visual 5–8; **reveal 36–48 (75–95%)** | 36–48 | **berhenti di fakta (100 jt partikel sampah)**, tanpa CTA | "Kemungkinan Lingkaran Sampah di Sekitar Bumi" |
| SB OUL5 (H) | **1 infografik diam 7 dtk**, planet berwajah + label; 1:1 | ikon planet | tanpa narasi (musik) | visual | ya (judul) | 0 | 0 | loop | "HUJAN di Setiap PLANET" |
| SB iL2n (L, 17 h) | **mayoritas footage stok aurora**, sisipan karakter | karakter sesekali | VO tunggal; santai | ringan ("super saiyan") | tidak | 0–4 | 8–20 (14–36%) | **CTA subscribe 48–51** + "jadi sekarang kamu tahu…" | pertanyaan "Apa Sih … itu?" |
| INV _ATf (mid) | foto arsip + Ken Burns, caption per kata, bilah judul permanen di bawah | – | VO; **baku** ("Tahukah kamu") | tidak | ya (bilah judul) | 0–8 | 16–20 | terpotong di tengah kalimat | pernyataan + hashtag |
| INV w_BX (L) | **1 gambar diam 54 dtk** (lihat catatan) | – | VO; baku | tidak | tidak | 0 (tanggal, tanpa kejutan) | – | – | topik asing + hashtag |
| FD 3OCo (H kecil) | foto stok + kotak teks kuning; musik saja, **musik berhenti 15 dtk lalu senyap 12,6 dtk** | – | tanpa VO | – | ya | 0 | – | – | "5 Letusan … Di **Indonesia**" |
| FD 1tGr (L) | peta-bendera; musik saja, senyap 17,9 dtk | – | tanpa VO | – | ya | 0 | – | – | "5 Negara Terluas Didunia" |
| OT ZmKn (H kecil) | gambar arsip, header judul, kotak subtitle | – | VO; baku | tidak | ya (header) | 0 | mengalir | – | "Fakta unik rekaman musik pertama di dunia" |
| OT qjV5 (L) | peta + foto Vatikan | – | VO; baku | tidak | ya (header) | 0 (fakta umum) | – | – | "Ternyata ini negara terkecil di dunia" |
| DS MvRT (L) | footage stok | – | VO; **baku "Anda"** | tidak | tidak | 4–8 | – | – | "Sisi Gelap Dubai…" |
| SD lx9H (L) | **logo di layar hitam 0–5 dtk**, lalu footage ponsel/stok | – | VO; santai ("sobat SD", "guys") | tidak | tidak | 7 | per item | **CTA komentar** | "FAKTA UNIK NEGARA VIETNAM" |
| STK KchR (L, 6 h) | **maskot stickman 2D (topi merah) + papan infografik**, gaya paling mirip Turis Apes | maskot ±50%, **tidak bicara** | VO tunggal; cenderung baku/berita | sedikit | tidak | 0 (pertanyaan) | daftar 5 fakta | **pertanyaan ke penonton** | "5 Fakta Mengapa…" |
| DCM KzZS (L, 16 h) | gambar "clay" AI bergerak pelan, caption karaoke | anak-anak clay kecil | VO; santai ("Bayangin", "kalian") | tidak | tidak | 0–4 | 28–36 (40%) | **"mau enggak? follow & share"** | "Penduduknya Tidak Pernah Naik Mobil…" |
| SS d7W3 (OFF-H) | vlog di lokasi, host di kamera, judul kuning besar 0–3 dtk | host | host; gaul ("gua") | ya (reaksi) | **ya** | 0 | 36–48 (50%) | reaksi lucu | "Perbedaan es batu di Thailand dan Indonesia" |
| SS ZBM1 (OFF-L) | klip podcast | 2 kepala bicara | manusia; gaul | – | tidak | – | – | – | pertanyaan + emoji |
| **KITA 001** | latar kertas krem **tetap sepanjang video**, kartu/foto ditempel; header + caption karaoke bawah | Om Apes ±35% tinggi, berdiri di samping, **tidak bicara** | VO AI (ElevenLabs Brian); santai-baku | lelucon tertulis (gelap) | ya ("Rp2,4 MILIAR = TILANG?!") | **0** | "Kenapa begitu?" **64–71 (57–63%)** | **"…siapa yang paling dulu bangkrut? Tag di…"** | pernyataan + angka |
| **KITA 002** | latar flat berwarna, berganti per beat | Om Apes ±35%, tidak bicara | VO AI; santai | ringan | pill header kecil + uang kertas besar | **0–8** | mekanisme 33–47 (35–50%) | **"Tulis di komentar"** | pernyataan + angka + emoji |

Sumber untuk setiap baris adalah URL video di Tabel A. Katalog channel diambil dari tab Shorts masing-masing: [Kok Bisa?](https://www.youtube.com/@KokBisa/shorts), [Dolewak](https://www.youtube.com/channel/UCpX0XCnxqJ3CP3UCk1s_hgw/shorts), [Sedikit Masuk Akal](https://www.youtube.com/channel/UC-ASDT9n-sUPwA7uUPN0OoQ/shorts), [Singkat Cerita](https://www.youtube.com/channel/UCZDmhYv2mCE6qxnnAgGNl_Q/shorts), [SISI TERANG](https://www.youtube.com/channel/UCSg-Y9uI1E-my-I4WKKioEQ/shorts), [SolarBalls Indonesia](https://www.youtube.com/channel/UCL4vnmUmDzcRwY-JJXdSLDQ/shorts), [INVOICE INDONESIA](https://www.youtube.com/channel/UCDg1bjGQOONSRmRSOyTYMdA/shorts), [Sepulang Sekolah](https://www.youtube.com/channel/UCfQHaUbD0oEBH_FRYHE5qIg/shorts), [Fakta Data](https://www.youtube.com/channel/UCIh-eD6NGtVlLO26GJ_6hPQ/shorts), [Oh Ternyata](https://www.youtube.com/channel/UCOACQegbj0vopdJA-jt5LOw/shorts), [Stickmation Story ID](https://www.youtube.com/channel/UCOO31jvaS1US2gnMgvR9MzA/shorts), [dheclaymotion](https://www.youtube.com/channel/UC_hHuydaX-lCn_wxMlI3D9Q/shorts), [DuniaScope](https://www.youtube.com/channel/UCVyZM7rLxIGzdeO9qoTOzWA/shorts).

**Audio terukur.** Semua high performer animasi/faceless punya audio yang hampir tanpa jeda senyap (0–1,2 dtk ≥0,25 dtk di bawah −40 dB). Jeda senyap panjang hanya muncul di channel kecil: Fakta Data 12,6 dtk dan 17,9 dtk (musik berhenti di 15 dtk), Oh Ternyata H 7,2 dtk, dheclaymotion 7,4 dtk, Seputar Dunia 5,3 dtk. Video kita 0,4 dtk dan 0 dtk. Loudness terintegrasi berkisar −7 LUFS (Singkat Cerita, sangat keras) sampai −20 LUFS. Video kita −14,4 dan −14,8 LUFS, normal. Loudness tidak membedakan H dan L.

### Inferences
- Di sampel ini, panjang video kita adalah pencilan. Tidak satu pun dari 10 high performer animasi/faceless lebih panjang dari 62 dtk (median 48,5 dtk). Video kita 93 dan 113 dtk.
- Jumlah kata kita (200–216) dua kali median high performer (98 kata; rentang 82–193). Jadi masalahnya kemungkinan **naskah terlalu panjang**, bukan tempo bicara yang terlalu lambat.

### Gaps
- Retensi (APV/% viewed vs swiped away) tidak tersedia untuk video pesaing. Data itu hanya ada di YouTube Studio pemilik channel. Semua kesimpulan di sini didasarkan pada views, yang dipengaruhi distribusi algoritma, bukan hanya kualitas.
- Views video Dolewak L, SolarBalls L, Stickmation, dheclaymotion, dan video kita masih bisa naik karena umurnya baru 0–22 hari.

---

## 2. Struktur & tempo: apa yang membedakan high dan low performer?

### Takeaway
**Waktu hook tidak membedakan.** Hampir semua video, baik H maupun L, menyatakan premisnya dalam ≤5 dtk, termasuk video kita. **Tingkat potongan tinggi juga tidak membedakan.** Pembeda yang konsisten ada pada tiga hal: (a) high performer **pendek, ≤62 dtk**; (b) high performer menjawab inti pertanyaan di **±30–36% durasi lalu menambah lapis kejutan kedua**, sedangkan L menjawab terlalu lambat (75%) atau terlalu cepat lalu bertele-tele/beriklan; (c) **pergantian visual hampir nol hanya terjadi pada L** dan pada Finlandia 001.

### Cited Findings
- **Durasi.** 10 H animasi/faceless berdurasi 7–62 dtk (median 48,5). 16 L sebanding berdurasi 17–85 dtk (median 52,5). Ada 3 dari 16 L yang lebih dari 62 dtk (75, 77, 85 dtk), sedangkan H tidak ada yang lebih dari 62 dtk. Contohnya [Kok Bisa xPYu 57 dtk](https://www.youtube.com/shorts/xPYu0zuNMFs) dan [kS7T 59 dtk](https://www.youtube.com/shorts/kS7TInqAuQM) dibanding [R6OQ 85 dtk](https://www.youtube.com/shorts/R6OQoqdg9dY) dan [ajYD 75 dtk](https://www.youtube.com/shorts/ajYD7eF7VcU), semuanya dari channel yang sama (6,48 jt subs). Video kita 93 dtk ([002](https://www.youtube.com/shorts/KsvQjiZwrX0)) dan 113 dtk ([001](https://www.youtube.com/shorts/uDRRBEvPT74)).
- **Hook.** Klaim atau pertanyaan pertama muncul di 0–5 dtk pada 9 dari 10 H dan 15 dari 16 L. Satu-satunya hook lambat ada di L: [Seputar Dunia](https://www.youtube.com/shorts/lx9H7Usuqxg) membuka dengan logo di layar hitam selama 0–5 dtk (151 views). Video kita membuka klaim di detik 0.
- **Penempatan jawaban.** H: [xPYu](https://www.youtube.com/shorts/xPYu0zuNMFs) 20 dtk (35%), lalu lapis kedua "merusak DNA, kanker" di 44 dtk. [kS7T](https://www.youtube.com/shorts/kS7TInqAuQM) 19 dtk (32%), lalu "bisa sebanyak bintang di galaksi" dan "gelombang gravitasi". [AWU8](https://www.youtube.com/shorts/AWU8RZatBi4) 10–20 dtk (31%), lalu punchline gelap di akhir. [SRzU](https://www.youtube.com/shorts/SRzUgZYm0KE) 16 dtk (36%). [skSJ](https://www.youtube.com/shorts/skSJaUwFmls) memberi plot twist "lebah mati" di 20–24 dtk. [SolarBalls 58-N](https://www.youtube.com/shorts/58-NWz9x_L0) justru menahan reveal "cincin sampah" sampai 36–48 dtk, tetapi ditopang dialog lucu. L: [R6OQ](https://www.youtube.com/shorts/R6OQoqdg9dY) menjawab di 64–68 dtk (75%). [ajYD](https://www.youtube.com/shorts/ajYD7eF7VcU) menjawab di 8–12 dtk (11%), lalu memanjang ke gejala, ditambah iklan Promag di 60–67 dtk. Finlandia 001 menjawab "Kenapa begitu?" di 64–71 dtk (57–63%).
- **Tingkat pergantian visual (≥0,15/10 dtk).** H berkisar 2,0–3,2 (median 2,45; tidak termasuk infografik diam 7 dtk). L berkisar 0,0–9,8 (median 2,7). Empat L berada di ≤0,9: [INVOICE w_BX 0,0](https://www.youtube.com/shorts/w_BX2w6YIVo), [Fakta Data 1tGr 0,3](https://www.youtube.com/shorts/1tGrsguqLe8), [Oh Ternyata qjV5 0,0](https://www.youtube.com/shorts/qjV5nQr2-vI), [dheclaymotion 0,9](https://www.youtube.com/shorts/KzZSHq7EizI). Satu-satunya "H" yang 0,0 adalah [Oh Ternyata ZmKn](https://www.youtube.com/shorts/ZmKnk5hsAxw), dengan 31 rb views; video ini hanya tinggi relatif terhadap channel 337 subs dan memakai crossfade yang tidak terdeteksi. **Finlandia 001: 0,1. Zimbabwe 002: 1,6**, lebih rendah dari semua H.
- **Potongan cepat tidak menjamin apa-apa.** L tercepat adalah [SISI TERANG bkmp 9,8/10 dtk](https://www.youtube.com/shorts/bkmpW6f6xNg) (tanpa narasi, 66 rb views di channel 10,4 jt subs) dan [SolarBalls iL2n 7,5](https://www.youtube.com/shorts/iL2n8dZfnos) (footage stok, 17,5 rb).
- **Format sama, topik beda.** [Singkat Cerita gwTU](https://www.youtube.com/shorts/gwTUbum_xhw) (26 dtk, "3 Mie Instan Yang Ternyata Gak Laku di Indonesia") mendapat 896.559 views. [O3jT](https://www.youtube.com/shorts/O3jTm45strM) (21 dtk, "3 Tradisi Pernikahan Paling Menjijikkan di Dunia") hanya 6.670 views, padahal diunggah 2 hari kemudian dengan template, suara, tempo (3,35 vs 2,90 wps), dan penutup yang identik. Di sini satu-satunya variabel yang berbeda adalah topik/sudut.

### Inferences
- Aturan yang didukung data (lemah–sedang): **target 45–60 dtk dan ≤130 kata.** Jawab inti "kenapa" di sekitar sepertiga durasi, lalu sediakan satu lapis kejutan kedua atau punchline untuk sepertiga terakhir. Pola Turis Apes saat ini adalah setup Om Apes panjang dengan "kenapa" di 60% durasi. Itu menyerupai pola L (R6OQ).
- Aturan "potong lebih cepat" **tidak** didukung data sebagai pengungkit utama. Yang didukung adalah aturan minimum: **jangan pernah ada latar/adegan yang sama lebih dari ±5 dtk**. Finlandia 001 melanggarnya sepanjang video karena latar kertasnya tetap. Gerakan di dalam frame yang tidak terdeteksi scdet mungkin cukup, tetapi semua H di sampel tetap mengganti adegan ≥2 kali per 10 dtk.
- Karena format identik bisa menghasilkan 6,7 rb atau 896 rb views, **pemilihan topik/sudut kemungkinan pengungkit yang lebih besar** daripada tempo atau gaya.

### Gaps
- Tidak ada data retensi per detik pesaing, jadi tidak bisa dibuktikan bahwa penjelasan yang lambat menyebabkan swipe.
- Penilaian "detik jawaban" dibuat manual dari transkrip. Penilai lain bisa memilih detik yang berbeda ±3 dtk.

---

## 3. Visual & karakter: apakah tokoh/gaya membedakan?

### Takeaway
Di channel yang memakai karakter, **karakter yang bicara/berdialog dan memenuhi layar** (Dolewak, SolarBalls 58-N, planet berwajah Kok Bisa) muncul di high performer. Sebaliknya, **maskot pendiam yang hanya "dinarasikan"** (Stickmation, Sedikit Masuk Akal) atau footage stok dengan narator muncul di performer biasa/rendah. Perbandingan dalam satu channel yang paling bersih adalah SolarBalls: H = karakter berdialog, L = footage stok + narator. Teks judul besar di 0–2 dtk **tidak** membedakan (4 dari 10 H vs 4 dari 16 L).

### Cited Findings
- **SolarBalls Indonesia (263 rb subs).** [58-N](https://www.youtube.com/shorts/58-NWz9x_L0) berupa dialog planet berwajah yang memenuhi ±70% layar, saling mengejek, dengan 4.263.625 views. [OUL5](https://www.youtube.com/shorts/OUL57Op4x_s) berupa infografik diam 7 dtk dengan planet berwajah, 3.025.977 views. [iL2n](https://www.youtube.com/shorts/iL2n8dZfnos) didominasi footage aurora dengan narator dan sisipan karakter, 17.525 views (catatan: umurnya baru 17 hari).
- **Dolewak (1,65 jt).** Keempat video, H maupun L, memakai dialog objek/organ berwajah yang memenuhi layar. H: [f7jH 4,6 jt](https://www.youtube.com/shorts/f7jHo7Rrdp8) (plastik minyak goreng bicara) dan [AWU8 4,3 jt](https://www.youtube.com/shorts/AWU8RZatBi4) (mitos mandi malam → paru-paru basah, punchline gelap). L: [pQ2x 21 rb](https://www.youtube.com/shorts/pQ2xvuTuyA8) dan [1AS6 29 rb](https://www.youtube.com/shorts/1AS62eF5Z3Y) memakai **gaya gambar berbeda** (ilustrasi semi-realistis, watermark "Punya Dolewak", bukan "ANIMASI DOLEWAK") dan bernada nasihat/kuliah. Keduanya baru berumur 15–22 hari.
- **Kok Bisa? (6,48 jt).** Kedua H **cepat masuk animasi**: [kS7T](https://www.youtube.com/shorts/kS7TInqAuQM) dibuka dengan animasi planet, [xPYu](https://www.youtube.com/shorts/xPYu0zuNMFs) berpindah dari host ke kartun di 2 dtk. Kedua L **didominasi host bicara ke kamera** di 10 dtk pertama ([R6OQ](https://www.youtube.com/shorts/R6OQoqdg9dY), [ajYD](https://www.youtube.com/shorts/ajYD7eF7VcU)).
- **Sedikit Masuk Akal (8,25 jt).** H ([jUbV 4,05 jt](https://www.youtube.com/shorts/jUbVC4ZylJg), [SRzU 1,4 jt](https://www.youtube.com/shorts/SRzUgZYm0KE)) memakai footage stok yang kuat secara visual (timelapse biji tumbuh, tiram dibuka) dengan maskot kecil (±30% tinggi) yang tidak bicara. Jadi maskot pendiam **bisa** bekerja kalau visual utamanya memukau.
- **Mirip Turis Apes, performa rendah.** [Stickmation KchR](https://www.youtube.com/shorts/KchR7e7AXGg) berupa maskot stickman 2D pendiam dengan papan infografik (1.770 views, channel 45 subs, 6 hari). [dheclaymotion KzZS](https://www.youtube.com/shorts/KzZSHq7EizI) berupa fakta perjalanan/desa unik dengan visual AI clay (1.459 views, 1.960 subs). Zimbabwe 002 (1.162 views dalam <1 hari, 3 subs) sudah setara dengan keduanya.
- **Format tanpa karakter bisa sukses.** Template ikon putih [Singkat Cerita](https://www.youtube.com/shorts/DnKG4dudsYE) (1,6 jt) tidak punya karakter sama sekali.
- **Ukuran karakter.** Pada high performer berkarakter (Dolewak, SolarBalls, Kok Bisa), karakter memenuhi ±50–80% layar dan berekspresi (mata/mulut bergerak). Om Apes di 001/002 berukuran ±35% tinggi layar dan berdiri di samping (pengamatan lembar kontak).
- **Teks besar 0–2 dtk.** Ada pada 4 dari 10 H (f7jH kata latar, DnKG, gwTU, OUL5) dan 4 dari 16 L (O3jT, 4T9s, 1tGr, qjV5).
- **Format 1:1.** Kedua H SolarBalls berformat persegi (640×640 / 360×360), bukan 9:16. Ini menunjukkan rasio layar bukan syarat viral.

### Inferences
- Bukti paling langsung untuk pertanyaan "ganti/ubah karakter?" ada di SolarBalls dan Dolewak. Hasilnya bukan "buang karakter", melainkan **jadikan karakter pelaku dan pembicara** (dialog/reaksi, ekspresi besar, memenuhi layar). Om Apes saat ini adalah objek yang diceritakan narator, mirip maskot Stickmation yang performanya rendah.
- Gaya gambar dipertahankan konsisten di setiap high performer satu channel. Dolewak L memakai gaya lain, tetapi confound umur video membuat ini hanya petunjuk.

### Gaps
- Sampel channel berkarakter hanya 4 (Dolewak, SolarBalls, Kok Bisa, Stickmation). Tidak ada channel Indonesia dengan "tokoh turis" yang bisa dijadikan pembanding langsung.
- Pengaruh ukuran karakter tidak bisa dipisahkan dari pengaruh dialog/humor.

---

## 4. Narasi: kecepatan, register, jenis suara, humor

### Takeaway
**Kecepatan bicara tidak membedakan H dan L** (median wps H 2,23 vs L 2,37). Yang menonjol di video kita adalah **jumlah kata total** dan kecepatan efektif 001 yang rendah (1,77 wps karena banyak jeda/beat). **Register gaul/santai** dominan di H. Narasi **baku** ("Tahukah kamu", "Anda") terkumpul di channel kecil berperforma rendah. Humor kuat ada pada 3 dari 10 H (Dolewak ×2, SolarBalls 58-N), tetapi Dolewak L juga lucu, jadi humor bukan jaminan.

### Cited Findings
- **wps (ASR, durasi penuh).** H yang bernarasi: 1,92–3,39, median 2,23 (n=9). L yang bernarasi: 1,46–3,25, median 2,37 (n=14). Video kita: 001 **1,77**, 002 2,32. Kecepatan tertinggi ada di Kok Bisa (H 3,39, L 3,07–3,25) dan Singkat Cerita (H 2,83–3,35, L 2,90–3,08), yaitu cepat di kedua kelompok.
- **Kata total.** H median 98 (82–193). L median 121. Video kita 200 dan 216.
- **Register.** H memakai bahasa santai/gaul: Kok Bisa ("tuh", "enggak", "gila banget"), Dolewak ("bang", "bro", "Ges"), Sedikit Masuk Akal ("guys"), Singkat Cerita ("buncit", "bikin"), SolarBalls (santai). L yang **baku**: [INVOICE w_BX](https://www.youtube.com/shorts/w_BX2w6YIVo) ("Tahukah kamu, terusan … dibangun pada tahun 1930-an"), [Oh Ternyata qjV5](https://www.youtube.com/shorts/qjV5nQr2-vI), [DuniaScope MvRT](https://www.youtube.com/shorts/MvRTukE_RwQ) ("Jika Anda…"), [Stickmation KchR](https://www.youtube.com/shorts/KchR7e7AXGg) (gaya berita). Pembuka "Tahukah kamu" ada di INVOICE H/L dan di Zimbabwe 002.
- **Jenis suara.** Host manusia di kamera: Kok Bisa (4 video), SMA 8kJt. Dub dari channel asing: SISI TERANG (Bright Side), SolarBalls Indonesia. Dialog multi-suara: Dolewak, SolarBalls 58-N. Musik saja tanpa VO: Fakta Data H/L, SISI TERANG L, SolarBalls OUL5. VO tunggal yang jenisnya tidak terverifikasi: Singkat Cerita, Sedikit Masuk Akal, INVOICE, Oh Ternyata, DuniaScope, Seputar Dunia, Stickmation, dheclaymotion. Video kita memakai VO AI tunggal (ElevenLabs "Brian").
- **Tanpa narasi bisa jalan untuk format infografik super pendek**: [OUL5](https://www.youtube.com/shorts/OUL57Op4x_s), 7 dtk, 3 jt views. **Tidak jalan** untuk stok 33–54 dtk: [Fakta Data 1tGr](https://www.youtube.com/shorts/1tGrsguqLe8) 6 views, [SISI TERANG bkmp](https://www.youtube.com/shorts/bkmpW6f6xNg) 66 rb di channel 10,4 jt.
- **Humor.** Kuat di [f7jH](https://www.youtube.com/shorts/f7jHo7Rrdp8), [AWU8](https://www.youtube.com/shorts/AWU8RZatBi4), [58-N](https://www.youtube.com/shorts/58-NWz9x_L0), dan ringan di [skSJ](https://www.youtube.com/shorts/skSJaUwFmls). Tidak ada humor di Singkat Cerita dan SMA H. Dolewak L ([1AS6](https://www.youtube.com/shorts/1AS62eF5Z3Y)) juga memakai plesetan, tetapi tetap rendah. Pada H, humornya **lahir dari dialog dan reaksi karakter**. Di 001, humornya berupa kalimat lelucon yang dibacakan narator ("Besoknya yang suka pamer mobil di Instagram mendadak ngaku pengangguran").

### Inferences
- Tidak ada dasar data untuk mengubah kecepatan Brian. Yang perlu diubah adalah **panjang naskah dan jeda**. Di 001 banyak beat diam: 200 kata dalam 113 dtk.
- Register santai dan hindari pembuka baku "Tahukah kamu". Polanya menempel pada channel kecil/edukatif yang performanya rendah, meski INVOICE H juga memakainya.
- Kalau humor dipertahankan sebagai identitas, data menunjukkan humor bekerja lewat **reaksi/dialog karakter di layar**, bukan lelucon yang dibacakan narator.

### Gaps
- Saya tidak bisa menentukan apakah VO tunggal di Singkat Cerita, SMA, INVOICE, dan lainnya adalah AI atau manusia. Tidak ada label di deskripsi, dan analisis akustik tidak dilakukan. Jadi perbandingan "AI vs manusia" **tidak bisa** diturunkan dari sampel ini.
- Kepadatan musik/SFX tidak terukur dengan andal. Yang terukur hanya jeda senyap dan loudness.

---

## 5. Penutup, CTA, dan pola judul

### Takeaway
**CTA verbal ("tulis di komentar", "follow & share", "subscribe") tidak ditemukan di satu pun H**, tetapi ada di 6 dari 16 L **dan di kedua video kita**. H berakhir dengan punchline, lapis fakta terakhir, atau berhenti mendadak yang memancing loop. Untuk judul, **pertanyaan "Kenapa…?/Apa sih…?/Ada berapa…?" lebih sering di L**, sedangkan H memakai pernyataan kejut atau daftar "3 … yang …!".

### Cited Findings
- **Penutup H.** [Kok Bisa xPYu](https://www.youtube.com/shorts/xPYu0zuNMFs)/[kS7T](https://www.youtube.com/shorts/kS7TInqAuQM) ditutup sapaan tetap ("seperti biasa, terima kasih") dan kartu Discord visual, tanpa ajakan komentar. [Dolewak f7jH](https://www.youtube.com/shorts/f7jHo7Rrdp8)/[AWU8](https://www.youtube.com/shorts/AWU8RZatBi4) ditutup punchline. [SMA jUbV](https://www.youtube.com/shorts/jUbVC4ZylJg)/[SRzU](https://www.youtube.com/shorts/SRzUgZYm0KE) ditutup kartu "Subscribe" visual tanpa ucapan. [Singkat Cerita DnKG](https://www.youtube.com/shorts/DnKG4dudsYE) berhenti tepat setelah item #1. [SolarBalls 58-N](https://www.youtube.com/shorts/58-NWz9x_L0) berhenti di fakta. [OUL5](https://www.youtube.com/shorts/OUL57Op4x_s) berupa loop. [SISI TERANG skSJ](https://www.youtube.com/shorts/skSJaUwFmls) ditutup punchline sedih.
- **CTA verbal di L.** [R6OQ](https://www.youtube.com/shorts/R6OQoqdg9dY) ("tulis lagi di kolom komentar…"), [ajYD](https://www.youtube.com/shorts/ajYD7eF7VcU) ("siapa yang sekarang lagi maag?"), [SolarBalls iL2n](https://www.youtube.com/shorts/iL2n8dZfnos) ("subscribe channel Solar Balls"), [Seputar Dunia](https://www.youtube.com/shorts/lx9H7Usuqxg) ("tulis kolom komentar ya"), [Stickmation](https://www.youtube.com/shorts/KchR7e7AXGg) ("Menurutmu, apa penyebab terbesar…?"), [dheclaymotion](https://www.youtube.com/shorts/KzZSHq7EizI) ("mau enggak? … follow dan share"). Video kita: 001 "…teman kamu siapa yang paling dulu bangkrut? Tag di…", 002 "Harga apa yang paling cepat naik di Indonesia? Tulis di…".
- **Judul H.** "Anak Ini Main di Pasir… Lalu Tewas", "Planet Pengembara yang Tidak Punya Bintang", "PARU PARU BASAH", "3 Pria Yang Pernah Hamil !", "3 Mie Instan Yang Ternyata Gak Laku di Indonesia !", "HUJAN di Setiap PLANET", "Kemungkinan Lingkaran Sampah di Sekitar Bumi" (1 dari 10 H berupa pertanyaan: SRzU).
- **Judul L.** Lima berupa pertanyaan: "Ada Berapa Lubang di Tubuh Manusia?", "Kenapa Stres Bisa Bikin Maag Kambuh?", "LUTUT SERING SAKIT? …", "Apa Sih Aurora Borealis…?", "5 Fakta Mengapa Kebakaran Hutan…". Yang generik/umum: "5 Negara Terluas Didunia", "Ternyata ini negara terkecil di dunia", "FAKTA UNIK NEGARA VIETNAM".
- **Sudut Indonesia (uji katalog, n lebih besar).** Judul yang memuat kata kunci Indonesia (Indonesia, nama pulau/kota, rupiah, Indomie, dst.) dibandingkan median views judul lain per channel. Hasilnya: Singkat Cerita 59 rb vs 49 rb (1,20×; n=183/343), INVOICE 25 rb vs 8,5 rb (2,94×; n=9/17), Fakta Data 666 vs 542 (1,23×), DuniaScope 1,17×. Tetapi Kok Bisa 0,76×, Sedikit Masuk Akal 0,46×, Dolewak 0,53×, Oh Ternyata 0,80×. Pasangan dalam satu channel kecil: [Fakta Data "5 Letusan … Di Indonesia" 71.237](https://www.youtube.com/shorts/3OCobdxnLMw) vs ["5 Negara Terluas Didunia" 6](https://www.youtube.com/shorts/1tGrsguqLe8); [INVOICE Danau Toba 216.719](https://www.youtube.com/shorts/_ATftEVLiOk) vs [Terusan Laut Putih 5.548](https://www.youtube.com/shorts/w_BX2w6YIVo). Di luar sampel animasi, [Sepulang Sekolah "Perbedaan es batu di Thailand dan Indonesia"](https://www.youtube.com/shorts/d7W3q1TprA4) mendapat 1,8 jt views dan 1.300 komentar.

### Inferences
- Rekomendasi: **hapus CTA komentar verbal di akhir.** Ganti dengan punchline atau fakta terakhir yang memancing tonton ulang, lalu taruh pertanyaan komentar di caption/komentar tersemat. Dasarnya: tidak ada H yang memakai CTA verbal. Hipotesis mekanismenya: detik terakhir yang "meminta" memicu swipe sebelum loop. Hipotesis ini **belum terbukti** (n kecil, tanpa data retensi).
- Untuk judul: pakai pernyataan kejut atau angka konkret ("…Lalu Tewas", "Uang 100 Triliun") daripada pertanyaan "Kenapa…?". Judul kita sudah berpola pernyataan + angka. Itu sesuai.
- Untuk kanal fakta negara (Turis Apes), sudut "dibanding Indonesia" membantu di channel fakta-daftar kecil/menengah, tetapi **tidak** di channel sains besar. Sudut Indonesia layak tetap dipakai, tetapi bukan jaminan: 001 Finlandia sudah memakai pembanding Indonesia (Rp500 rb UU LLAJ) dan tetap 80 views.

### Gaps
- Uji kata kunci memakai judul hasil terjemahan otomatis YouTube (sebagian judul katalog tampil dalam bahasa Inggris), dan regex-nya kasar. Ini indikasi, bukan klasifikasi bersih.
- Efek CTA terhadap loop/retensi tidak bisa diukur dari data publik.

---

## 6. Video kita dibanding pembanding: aturan kandidat yang bisa diuji

### Takeaway
Dibanding high performer, kedua video kita **dua kali lebih panjang dan dua kali lebih banyak kata**. 001 hampir tanpa pergantian adegan. Om Apes kecil dan tidak bicara. Kedua video ditutup dengan CTA komentar verbal. Hook di detik 0, teks besar di awal, loudness, dan kecepatan Brian **sudah sejalan** dengan pembanding dan tidak perlu diubah berdasarkan data ini.

### Cited Findings
- 001 [uDRRBEvPT74](https://www.youtube.com/shorts/uDRRBEvPT74): 113 dtk, 200 kata, 1,77 wps, potongan 0,0/0,1 per 10 dtk, "kenapa" di 57–63%, CTA tag teman, 80 views (1 hari).
- 002 [KsvQjiZwrX0](https://www.youtube.com/shorts/KsvQjiZwrX0): 93 dtk, 216 kata, 2,32 wps, potongan 1,0/1,6 per 10 dtk, latar berganti per beat, mekanisme di 35–50%, CTA komentar, 1.162 views (<1 hari).
- 002 berbeda dari 001 pada arah yang konsisten dengan H: lebih pendek, lebih banyak pergantian latar, jawaban lebih awal, hook "uang 100 triliun" lebih ekstrem. 002 mendapat ±14× views 001 pada umur yang hampir sama. n=2, dan topiknya juga berbeda.

### Inferences
Aturan kandidat untuk diuji A/B di episode berikutnya. Urutan berdasarkan kekuatan bukti di sampel ini:
1. **Durasi 45–60 dtk, ≤130 kata.** Tidak ada H animasi/faceless di atas 62 dtk; median H 98 kata. Bukti: sedang, konsisten di beberapa channel.
2. **Jawaban inti di ±30–35% durasi, lalu satu lapis kejutan atau punchline untuk ujung.** Bukti: sedang; pola dalam channel Kok Bisa.
3. **Ganti latar/komposisi minimal setiap 4–5 dtk (≥2 pergantian per 10 dtk).** Jangan pakai latar tetap. Bukti: lemah–sedang; latar diam hanya muncul di L.
4. **Akhiri tanpa CTA verbal.** Akhiri dengan punchline atau fakta paling mengejutkan yang memotong ke loop. Ajakan komentar dipindah ke caption/pin. Bukti: lemah, tetapi 0 dari 10 H memakai CTA verbal.
5. **Om Apes harus bertindak dan bereaksi besar di layar** (≥50% tinggi frame, ekspresi wajah, idealnya bersuara/berdialog singkat atau ada lawan bicara). Kalau itu tidak mungkin, uji versi tanpa tokoh dengan visual utama yang memukau. Bukti: lemah–sedang (SolarBalls H vs L, Dolewak, maskot pendiam Stickmation rendah).
6. **Register santai, hindari pembuka "Tahukah kamu".** Bukti: lemah; baku terkumpul di channel kecil.
7. **Pilih sudut topik dengan taruhan tinggi** (bahaya/kematian/uang ekstrem/kosmik) atau **perbandingan langsung dengan Indonesia**. Bukti: sedang untuk "topik > format" (Singkat Cerita 896 rb vs 6,7 rb pada format identik), campuran untuk "sudut Indonesia".
- **Yang tidak perlu diubah menurut data ini:** kecepatan bicara Brian (~2,3–2,4 wps sesuai median), hook di detik 0, teks besar di awal (netral), loudness (−14 LUFS normal).

### Gaps
- Tidak ada data retensi/APV dari YouTube Studio Turis Apes di catatan ini. Data itu akan jauh lebih kuat daripada perbandingan views pesaing, dan harus dicek pemilik (persentase "viewed vs swiped away" untuk 001 vs 002).
- Dua video dengan subscriber ±3 dan umur 0–1 hari belum cukup untuk menyimpulkan apa pun tentang channel sendiri. Views awal Shorts sangat dipengaruhi distribusi uji algoritma.
- Tidak ada pembanding Facebook Reels di sampel ini. Semua data dari YouTube.
