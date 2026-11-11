# Uji kritis: pivot Turis Apes dari "fakta dunia" ke "misteri negara"

Catatan peneliti, 2026-11-11. Data permintaan diambil dengan `tools/cek_topik.py` (yt-dlp, pencarian YouTube publik, 15 hasil teratas per kueri,
tanpa login) dan pencarian YouTube dengan filter "di bawah 4 menit" (`sp=EgIYAQ==`, ≤ 25 hasil). Tanggal unggah dan jumlah subscriber
diambil dengan `yt-dlp -J` per video. Data mentah ada di scratchpad sesi (`misteri.txt`, `misteri.json`, `shorts.json`, `short_res.json`, `dates.txt`)
di /tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/0bf11d2d-9464-4c08-8c91-7cc313b6cd09/scratchpad/.
Semua angka views di bawah adalah angka dari keluaran alat itu pada 2026-11-11, bukan perkiraan.

**Batas metode (penting):** pencarian YouTube mengukur permintaan *pencarian*, dan hasilnya kebanyakan video panjang. Shorts mendapat
penonton terutama dari feed, bukan dari pencarian. Jadi angka ini menunjukkan "orang Indonesia tertarik topik X", bukan "Shorts topik X
menang di feed". Sebagian hasil kueri bahasa Indonesia juga berasal dari video asing dengan judul terjemahan otomatis (MrBeast
"Aku Menghabiskan 100 Jam di Dalam Piramida!", GroovyGavin "Saya Menyelidiki Area 51...", Outdoor Boys, Ruhi Cenet). Angka itu tidak
bisa dibaca sebagai permintaan untuk konten Indonesia.

## 1. Permintaan vs pasokan: seberapa jenuh topik misteri di YouTube Indonesia?

### Takeaway
Permintaan untuk misteri dunia terkenal memang besar, tetapi hampir seluruhnya dipegang video panjang (9–90 menit) dari channel
Indonesia raksasa (Nessie Judge 11,8 jt subs, SISI TERANG 10,4 jt, Nadia Omara 18,6 jt, Kamar JERI 6,09 jt). Di format pendek,
video misteri dari channel kecil hampir semuanya mentok di ratusan sampai ribuan views. Misteri lokal (Borobudur, Kelimutu) memang
permintaannya rendah. Topik non-misteri berjangkar akrab (harga/uang, Indomie, mitos-fakta, "apa jadinya") punya permintaan
yang sebanding dan, untuk Shorts, ada bukti channel kecil ikut menang.

### Cited Findings
**Misteri dunia terkenal** (format: median views 15 hasil · jumlah ≥ 1 jt; kueri EN / kueri ID) — semua dari [cek_topik.py 2026-11-11](tools/cek_topik.py):
- Segitiga Bermuda: EN med 2.993.859 · 11 ≥1 jt / ID med 1.342.827 · 8 ≥1 jt. ID teratas: SISI TERANG 12,4 jt (2020, 587 dtk), Nessie Judge #NERROR 6,8 jt (2019, 1.376 dtk), Ridddle IN 3,55 jt (2023, 341 rb subs).
- Area 51: EN 599.551 · 6 / ID 743.348 · 4. ID teratas didominasi GroovyGavin terjemahan otomatis (7,47 jt; 4,42 jt) dan C8 Podcast 2,77 jt (Okt 2026, 59 menit, 1,14 jt subs).
- Chernobyl: EN 2.571.753 · 12 / ID "tragedi chernobyl" 632.267 · 6. ID teratas Fajrul Fx 1,84 jt (2024, 1,42 jt subs).
- Stonehenge: EN 795.769 · 4 / ID 11.224 · 0 (teratas History Hit terjemahan 712 rb; SISI TERANG 542 rb, 2025, 2,5 jam).
- MH370: EN 195.007 · 3 / ID 728.355 · 5. ID teratas Detective Aldo 3,05 jt (2019), Nessie Judge "TEORI2 KONSPIRASI" 2,86 jt (2023), Kamar JERI 2,15 jt (2020).
- Piramida: EN 3.669.776 · 9 / ID 178.451 · 4 (MrBeast terjemahan 275 jt; Nessie Judge "TEORI KONSPIRASI PIRAMIDA" 1,98 jt; Nadia Omara 1,82 jt).
- Garis Nazca: EN 219.787 · 1 / ID 144 · 0 (Aurel Val 240 rb; SISI TERANG 2026 hanya 10.961).
- Dyatlov Pass: EN 1.615.466 · 10 / ID 114.685 · 2 (Nessie Judge 3,46 jt 2024; Brew "Akhirnya Terpecahkan" 2,14 jt Mei 2026).

**Misteri khas negara:**
- Moai Pulau Paskah: EN 273.176 · 3 / ID 8.141 · 1 (Nat Geo terjemahan 1 jt). — [cek_topik.py](tools/cek_topik.py)
- Naskah Voynich: EN 308.985 · 5 / ID 508 · 0 (Kamar Film 880 rb, 2026). — [cek_topik.py](tools/cek_topik.py)
- Rahasia Korea Utara: EN 2.631.597 · 10 / ID 286.400 · 4 (Kompas.com 3,45 jt, 2023, 102 dtk). — [cek_topik.py](tools/cek_topik.py)
- Pulau Sentinel Utara: EN 3.050.903 · 10 / ID 192.963 · 5 (The Shiny Peanut 2,64 jt 2019; Kamar JERI 2,6 jt 2021). — [cek_topik.py](tools/cek_topik.py)

**Misteri lokal:**
- Borobudur: EN 78.987 · 3 / ID "misteri borobudur tanpa semen" median **218** · 0; tiga teratas 3.494 / 1.961 / 709 views, semuanya channel < 1 rb subs, diunggah 2025–2026 (LendMeClips 725 subs, Comedy And Poetry 525 subs, facta waktu 122 subs). — [cek_topik.py + yt-dlp](tools/cek_topik.py)
- Danau Kelimutu: EN 591 · 0 / ID 7.901 · 0 (teratas Mister Angka 794 rb, 2016). — [cek_topik.py](tools/cek_topik.py)
- Gunung Padang: EN 405.940 · 3 / ID 244.953 · 4 (Nadia Omara 1,49 jt 2021; Nessie Judge 1,45 jt 2024; Newlitics 1,1 jt 2023). Pengecualian lokal yang kuat, tetapi topiknya sarat klaim pseudo-arkeologi "piramida tertua". — [cek_topik.py](tools/cek_topik.py)

**Misteri yang sudah terpecahkan:**
- Batu berjalan Death Valley: EN 53.462 · 3 (Physics Girl 15,6 jt) / ID 106 · 0 (SISI TERANG 55.803). — [cek_topik.py](tools/cek_topik.py)
- Sinyal WOW: EN 507.389 · 4 / ID 2.426 · 1 (Singkat Saja 538 rb, Okt 2025, channel 40 rb subs). — [cek_topik.py](tools/cek_topik.py)
- Bingkai "akhirnya terpecahkan" terbukti di ID: Ridddle IN "Ilmuwan Akhirnya Memecahkan Misteri Segitiga Bermuda" 3,55 jt; Brew "Setelah 67 Tahun, Misteri Dyatlov Pass Akhirnya Terpecahkan" 2,14 jt; kueri ID "misteri yang akhirnya terpecahkan" median 403.907 · 6 ≥1 jt. — [cek_topik.py](tools/cek_topik.py)

**Pembanding non-misteri:**
- Zimbabwe 100 triliun: EN 236.859 · 7 / ID 53.512 · 4 (SosialHits "Di Sini Uang Berserakan di Jalan" 4,23 jt, 2022, 557 dtk; Leonardo Edwin 1,34 jt 2025). — [cek_topik.py](tools/cek_topik.py), [video SosialHits](https://www.youtube.com/watch?v=FXWYqJNHtzI)
- Harga makanan di negara termahal: EN 11.118 · 3 / ID **1.048.235 · 8** (The Shiny Peanut "Duit 1 Dolar Bisa Beli Apa" 6,23 jt; Sebastian Tedy 2,44 jt 2025). — [cek_topik.py](tools/cek_topik.py)
- Harga Indomie di luar negeri: EN 1.684 · 3 / ID 652 · 0 (pencarian spesifik lemah; tetapi kueri "indomie di luar negeri" di Shorts lihat bawah). — [cek_topik.py](tools/cek_topik.py)
- Gaji UMR luar negeri: EN 305 · 1 / ID 1.830 · 1 (kueri lemah). — [cek_topik.py](tools/cek_topik.py)
- "Apa jadinya jika bumi berhenti berputar": EN 2.407.742 · 8 / ID 16.198 · 1 (Kok Bisa? 1,66 jt). — [cek_topik.py](tools/cek_topik.py)
- "Mitos atau fakta": EN 2.291 · 1 / ID **481.211 · 3** (Edukasi Dunia Satwa 2,92 jt 2025 dari channel 115 rb subs; dr. Tirta ~1 jt ×2). — [cek_topik.py](tools/cek_topik.py)
- Bertahan hidup di tempat terdingin: ID 2.405.281 · 8, tetapi didominasi video asing terjemahan (Ruhi Cenet 121 jt, Outdoor Boys 99 jt). — [cek_topik.py](tools/cek_topik.py)
- Aturan aneh di negara lain: EN 231.963 · 4 / ID 64.342 · 3 (Mundare Indonesia "Tajikistan, Negara Dengan Adat Paling Aneh" 3,63 jt, 2025, channel 42,9 rb subs). — [cek_topik.py](tools/cek_topik.py)

**Filter "di bawah 4 menit" (proksi Shorts/pendek), kueri ID** — [pencarian YouTube via yt-dlp, 2026-11-11](https://www.youtube.com/results?search_query=misteri+segitiga+bermuda&sp=EgIYAQ%253D%253D):
- misteri segitiga bermuda: 7 hasil, median 694; hanya Kok Bisa? 2,67 jt (2017, 6,48 jt subs) dan SISI TERANG 207.827 (10,4 jt subs) di atas 100 rb. — [Kok Bisa? video](https://www.youtube.com/watch?v=JCxOh4JSuOI)
- misteri area 51: 25 hasil, median **31**; satu-satunya ≥ 100 rb adalah berita tvOneNews 3,06 jt; Short faceless "Rahasia Di Balik Area 51 🤫👽 #Shorts #Misteri" dari Petualangan Si Soleh (39,6 rb subs) = 1.325 views. — [Short tersebut](https://www.youtube.com/shorts/LzlteLLilnc)
- misteri mh370: median 1.598; dua yang ≥ 1 jt adalah media berita (Harian Metro 4,35 jt; Kompas.com 3,52 jt).
- misteri piramida: median 184 (Kok Bisa? 421 rb; Nat Geo Indonesia 223 rb; ENSIKLOPEDIA ANAK INDONESIA, 463 subs = 452 views).
- misteri gunung padang: median 123, tak ada ≥ 100 rb (Lensa Sejarah, 21 subs = 206 views).
- borobudur tanpa semen: median 498, maksimum 716 (Cerita Penuh Makna, 275 subs).
- misteri terpecahkan: median 118.037, empat ≥ 100 rb, tetapi pemiliknya Kok Bisa?, Liputan6, SISI TERANG, Tribunnews (semua media/channel besar).
- **Pembanding:** "indomie luar negeri": median 19.390, lima ≥ 100 rb, dua ≥ 1 jt — termasuk DUNIA WANITA (41,2 rb subs) 2,48 jt "Pria Nigeria Jadi Kaya Raya Berkat 'Indomie'" (catatan: diunggah 2017, 64 dtk). "apa jadinya jika": median 914.295, 15 dari 16 ≥ 100 rb tetapi hanya 2 channel (praktis monopoli Kok Bisa?). "mitos atau fakta": Safiya Channel (229 rb subs) 10,03 jt untuk Short 29 dtk "Minum Es Bisa Membuat Gemuk?" (Apr 2024). — [Safiya Short](https://www.youtube.com/shorts/gwyx1_cwKuI), [DUNIA WANITA](https://www.youtube.com/watch?v=iT6CkQUIu6M)

**Konsentrasi channel:** di 25 kueri ID (15 hasil masing-masing), SISI TERANG muncul 30 kali, Nessie Judge 8, Kamar JERI 7, Ruhi Cenet 7 (terjemahan), Kamar Film 6, Nadia Omara 5, Kok Bisa? 4. Untuk Piramida, Nazca, Pulau Paskah, Batu Death Valley, dan WOW, dua channel teratas memegang 88–98% total views di 15 hasil. — [cek_topik.py cache, analisis sendiri](tools/cek_topik.py)

**Makna kata "misteri" di YouTube Indonesia:** channel bertema "misteri" di ID sebagian besar horor/gaib — harryware MISTERI (~1,07 jt subs), Payung Misteri, Running Misteri, Siboen Misteri (ekspedisi mistis), Nessie Judge (#NERROR, video terpopuler rangkuman kasus KKN di Desa Penari 22 jt). — [vidIQ harryware MISTERI](https://vidiq.com/youtube-stats/channel/UC51vgi7m6TZyIej0TTWgYoQ), [Popbela: channel horor](https://www.popbela.com/career/inspiration/10-channel-youtube-horor-indonesia-yang-siap-temani-malam-halloween-00-f1fqh-sp9xlc), [IDN Times: Nerror](https://www.idntimes.com/hype/entertainment/video-nerror-nessie-judge-yang-paling-banyak-ditonton-di-youtube-00-6x7yf-w3cmml), [HypeAuditor top mystery ID](https://hypeauditor.com/top-youtube-mystery-indonesia)

### Inferences
- "Permintaan tinggi" untuk Bermuda/Area 51/Chernobyl adalah permintaan untuk **video panjang investigatif** dari channel yang sudah punya kepercayaan penonton. Itu tidak otomatis berpindah ke Short 60–100 dtk dari channel baru. Di filter pendek, channel kecil yang memakai topik yang sama hampir selalu ≤ beberapa ribu views.
- Topik misteri adalah salah satu niche faceless paling padat pasokan: banyak channel < 1 rb subs mengunggah "misteri Borobudur/Gunung Padang/Area 51" sepanjang 2025–2026 dengan hasil ratusan views. Ini tanda **pasokan berlebih**, bukan peluang.
- Data tidak mendukung klaim "misteri > fakta". Topik non-misteri berjangkar akrab (uang/harga, Indomie, mitos-fakta kesehatan, adat aneh) punya contoh channel kecil-menengah (41 rb–229 rb subs) yang tembus jutaan. Untuk misteri, contoh channel kecil yang tembus jarang (Ridddle IN 341 rb subs; Singkat Saja 40 rb subs 538 rb).
- Banyak topik misteri dengan permintaan EN tinggi (Voynich, Nazca, Stonehenge, Death Valley, WOW, Moai) runtuh di kueri ID — persis pola "asing dijelaskan dengan asing" yang sudah membuat gerbang J (jangkar akrab) di `guidelines/pemilihan-topik.md`.

### Gaps
- Tidak ada data feed Shorts (impresi, swipe) untuk topik misteri vs non-misteri di Indonesia; pencarian YouTube hanya proksi. Data swipe hanya bisa didapat dari uji di channel sendiri.
- yt-dlp tidak memberi tanggal unggah di daftar pencarian; tanggal hanya dicek untuk 3 teratas per topik. Banyak hasil ≥ 1 jt berasal dari 2016–2022, di luar jendela 2023–2026.
- Facebook Reels Indonesia tidak diukur sama sekali (tidak ada alat publik yang setara).

## 2. Apakah channel kecil/baru menang dengan topik misteri, dan apakah algoritma memihak konsistensi niche?

### Takeaway
Bukti publik menunjukkan views topik misteri di Indonesia terkonsentrasi di channel mapan, dan Short misteri dari channel kecil
umumnya gagal. YouTube sendiri tidak pernah menyatakan ada "bonus konsistensi niche"; yang dikonfirmasi hanya bahwa Short diuji ke
"seed audience" lalu diperluas atau dihentikan berdasarkan respons penonton. Konsistensi membantu secara tidak langsung (melatih
algoritma soal siapa penontonmu), tetapi itu klaim praktisi, bukan dokumen resmi.

### Cited Findings
- Todd Sherman (Product Lead YouTube Shorts): "sometimes those algorithms will go and effectively find like a seed audience, find a set of people that may enjoy your video … And depending on how that goes, it may get a lot more traffic or it may taper off." Jumlah unggahan tidak menentukan jangkauan; kualitas lebih penting dari kuantitas; jangan hapus-unggah ulang (bisa dianggap spam). — [TechCrunch 2023-08-25](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- Artikel TechCrunch tidak membahas apakah topik channel memengaruhi distribusi. — [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- Buffer (merangkum percakapan Rene Ritchie & Todd Sherman): feed Shorts dibangun dari profil minat *penonton*, lalu algoritma "explores that niche"; tidak ada angka unggahan ajaib. Artikel itu tidak membahas perlakuan channel baru. — [Buffer](https://buffer.com/resources/youtube-shorts-algorithm/)
- "Viewed (vs. swiped away)" adalah metrik resmi di YouTube Analytics: persentase penonton yang menonton Short dibanding yang menggeser lewat. — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281)
- YouTube tidak menerbitkan ambang "bagus" untuk viewed vs swiped; target 70–80% beredar dari kreator, bukan YouTube. — [Creator Essentials](https://www.creatoressentials.com/glossary/viewed-vs-swiped-away/), [Subscribr](https://subscribr.ai/p/youtube-shorts-analytics-metrics-growth)
- Klaim "seed audience lebih besar bila Short sebelumnya bagus" dan "posting mingguan penting" beredar di blog vidIQ/alat SEO tanpa sumber resmi. — [vidIQ](https://vidiq.com/blog/post/youtube-shorts-algorithm/), [Metricool](https://metricool.com/youtube-shorts-algorithm)
- Contoh channel kecil yang menang di topik non-misteri (dari data §1): DUNIA WANITA 41,2 rb subs → 2,48 jt (Indomie Nigeria, 2017); Mundare Indonesia 42,9 rb → 3,63 jt (adat aneh Tajikistan, 2025); Edukasi Dunia Satwa 115 rb → 2,92 jt (mitos jadi nyata, 2025); Dee Explore 8 rb → 487 rb (gaji petik buah Australia, 2023). — [cek_topik.py + yt-dlp](tools/cek_topik.py)
- Contoh channel kecil di topik misteri: Singkat Saja 40 rb → 538 rb (WOW, 2025) dan Ridddle IN 341 rb → 3,55 jt (Bermuda "terpecahkan", 2023) adalah pengecualian; mayoritas (Petualangan Si Soleh 1.325, facta waktu 709, LendMeClips 3.494, Lensa Sejarah 206, ENSIKLOPEDIA ANAK 452) di bawah 5 rb. — [cek_topik.py + yt-dlp](tools/cek_topik.py)

### Inferences
- Karena distribusi Shorts digerakkan respons seed audience, yang menentukan bukan label genre ("misteri") melainkan apakah 1–3 detik pertama menghentikan jempol dan apakah penonton bertahan. Genre yang padat pasokan justru lebih sulit: seed audience peminat misteri sudah melihat ratusan Short Bermuda/Area 51.
- Konsistensi niche tetap masuk akal untuk channel baru, tetapi "niche" Turis Apes sebaiknya didefinisikan sebagai **format + tokoh** (Om Apes sial di negara X dengan fakta yang membalik hal akrab), bukan genre topik. Mengganti genre setelah 2 video memecah sinyal penonton.

### Gaps
- Tidak ditemukan pernyataan resmi YouTube (2023–2026) tentang apakah channel baru diuntungkan oleh konsistensi topik.
- Tidak ditemukan studi kasus terverifikasi channel faceless misteri Indonesia baru (< 1 tahun) yang tumbuh lewat Shorts.

## 3. Risiko: misinformasi, payoff mengecewakan, kecocokan brand, sensitivitas, monetisasi

### Takeaway
Risikonya nyata dan kebanyakan **sudah dilarang oleh aturan studio sendiri**: tragedi dengan korban yang keluarganya masih hidup
(MH370, Chernobyl) dan framing konspirasi gagal di `kepatuhan.md`; tragedi = nilai L 0 di gerbang lelucon Turis Apes. Sisanya:
misteri yang jujur sering berakhir dengan jawaban biasa (risiko kecewa), kata "misteri" di Indonesia menarik penonton horor/gaib,
dan konten tragedi/konspirasi punya jalur iklan terbatas.

### Cited Findings
**Kebijakan YouTube**
- Iklan: diskusi kehilangan nyawa/tragedi yang "not exploitative or dismissive" boleh beriklan; konten yang "profits from or exploits a sensitive event" (mis. memakai kata kunci peristiwa untuk menarik trafik) = tanpa iklan; tragedi multi-korban dengan detail grafis = iklan terbatas; konten edukasi/dokumenter yang membantah misinformasi berbahaya boleh beriklan. — [YouTube advertiser-friendly guidelines](https://support.google.com/youtube/answer/6162278?hl=en)
- "Highly shocking content where the whole purpose of the video is to shock viewers" = tanpa iklan. — [YouTube advertiser-friendly guidelines](https://support.google.com/youtube/answer/6162278?hl=en)
- YouTube menangani konten konspirasi "borderline" dengan menurunkan rekomendasinya; video konspirasi tentang peristiwa kekerasan besar yang terdokumentasi (contoh Sandy Hook) dihapus. — [Tubefilter 2019](https://tubefilter.com/2019/09/19/youtube-conspiracy-theory-videos-borderline-content-harmful-sandy-hook-9-11/), [YouTube: fighting misinformation](https://yt.polarismedia.de/intl/ALL_au/howyoutubeworks/our-commitments/fighting-misinformation/) (cermin halaman resmi; sumber 2019–2022, bisa sudah berubah)
- Juli 2025: YouTube mengganti nama "repetitious content" jadi "inauthentic content" (konten massal/template dengan variasi tipis tidak bisa dimonetisasi); Rene Ritchie: "This kind of content has been ineligible for monetization for years". — [Search Engine Journal](https://www.searchenginejournal.com/youtube-targets-mass-produced-content-in-monetization-update/550337/), [Social Media Today](https://www.socialmediatoday.com/news/youtube-clarifies-monetization-update-inauthentic-repeated-content/752892/)

**Payoff mengecewakan**
- Celah penasaran (informasi yang ditahan) menaikkan klik dan berbagi; tetapi pembaca mengaitkan clickbait dengan niat manipulatif dan jadi tidak percaya penerbit; kajian sistematis menyebut clickbait efektif jangka pendek tetapi kontraproduktif setelah penonton kecewa. — [Kanižaj dkk. 2022 (Hrčak/CROSBI)](https://www.bib.irb.hr/1248784), [Kajian sistematis clickbait, OJCMT](https://ojcmt.editorialpark.com/download/clickbait-research-challenges-and-opportunities-a-systematic-literature-review-15267.pdf), [Kingston Univ.: curiosity gap](https://researchinnovation.kingston.ac.uk/en/publications/you-wont-believe-whats-in-this-paper-clickbait-relevance-and-the--3/)
- Judul berbentuk pertanyaan memicu respons dan ekspektasi lebih negatif. — [journalism.co.uk](https://www.journalism.co.uk/readers-perceive-question-based-headlines-more-negatively-study-shows/)
- (Studi-studi ini tentang judul berita/artikel, bukan Shorts; penerapannya ke video pendek adalah inferensi.)

**Aturan studio sendiri (lapisan tak boleh dilonggarkan)**
- `guidelines/kepatuhan.md`: "framing konspirasi → tidak dibuat"; "Hindari: … tragedi baru yang korban/keluarganya masih hidup". — [guidelines/kepatuhan.md](guidelines/kepatuhan.md)
- `guidelines/pemilihan-topik.md` gerbang 6 (Turis Apes): "0 = tragedi/korban jiwa atau tak ada yang bisa ditertawakan (✗humor)", lulus L ≥ 2; gerbang 8 "jangkar akrab" J ≥ 2 ("yang asing dijelaskan dengan yang asing = skip", pemilik 2026-11-11). — [guidelines/pemilihan-topik.md](guidelines/pemilihan-topik.md)
- `turis-apes/profile.md`: "Episode tragedi → lelucon nol"; lelucon tidak boleh mengarang atau mengaburkan fakta. — [channels/dunia-negara/turis-apes/profile.md](channels/dunia-negara/turis-apes/profile.md)
- `bank-topik.md` sudah menahan Sentinel & Korea Utara karena kepatuhan, dan memberi catatan "tanpa teori konspirasi" untuk piramida. — [channels/dunia-negara/bank-topik.md](channels/dunia-negara/bank-topik.md)

**Sensitivitas lokal (mistis, agama)**
- Pedoman KPI (P3SPS 2012, untuk siaran TV/radio, tidak mengikat YouTube) membatasi muatan mistik, horor, supranatural; KPI tak ingin tayangan mendorong penonton percaya paranormal/klenik; surat edaran KPI membolehkannya bila dimaknai secara rasional, budaya, atau keagamaan. — [Tirto](https://tirto.id/14-program-disanksi-kpi-ada-muatan-sensual-kekerasan-klenik-eiaa), [Broadcastmagz](https://www.broadcastmagz.com/?p=8204)
- Penonton "misteri" Indonesia berhimpit dengan penonton horor/gaib (lihat §1). — [Popbela](https://www.popbela.com/career/inspiration/10-channel-youtube-horor-indonesia-yang-siap-temani-malam-halloween-00-f1fqh-sp9xlc), [HypeAuditor](https://hypeauditor.com/top-youtube-mystery-indonesia)

### Inferences
- Dari 17 topik misteri yang diuji, yang gagal aturan studio sendiri: MH370 (tragedi 2014, keluarga masih hidup), Chernobyl (tragedi, L 0), Dyatlov (9 korban tewas, L 0), Sentinel & Korea Utara (sudah ditahan), Area 51/piramida/Gunung Padang versi konspirasi. Yang gagal J (jangkar akrab) kemungkinan besar: Voynich, Nazca, WOW, batu Death Valley, Stonehenge. Sisa yang lolos tanpa dipaksa tinggal sedikit (Bermuda versi "terpecahkan", piramida "dulu putih", Area 51 versi lucu-faktual, Borobudur/Kelimutu versi sains). Jadi "misteri sebagai format utama" tidak akan punya pasokan topik yang cukup di bawah aturan studio.
- Konflik brand: Om Apes = komedi turis sial. Misteri terkenal yang paling banyak ditonton justru yang gelap (hilang, mati, konspirasi). Menempelkan lelucon ke situ melanggar profil; menghilangkan lelucon membuang pembeda channel dan menaruh Turis Apes langsung di arena Nessie Judge/SISI TERANG.
- Risiko kecewa: misteri yang dijawab jujur (Bermuda = lalu lintas padat & cuaca; Death Valley = es tipis + angin) memuaskan bila **jawaban itu sendiri mengejutkan**; bila bingkai "MISTERI 😱" dipakai untuk fakta biasa, penonton merasa ditipu dan swipe di video berikutnya. Untuk Shorts, risiko utama ada di retensi akhir dan berlangganan, bukan klik.
- Kata "misteri" di judul/hashtag berpotensi mengirim Short ke seed audience peminat horor/gaib yang tidak cocok dengan komedi edukatif; ini bisa merusak sinyal awal channel baru (inferensi, belum diuji).
- Monetisasi: topik tragedi tidak otomatis demonetisasi bila edukatif dan tidak eksploitatif, tetapi judul sensasional yang "memakai kata kunci peristiwa untuk trafik" justru pola yang disebut tanpa iklan. Produksi massal dengan template sama (yang lazim di niche misteri faceless) berisiko kena aturan inauthentic content.

### Gaps
- Tidak ditemukan data RPM/CPM Shorts Indonesia per kategori (misteri vs edukasi umum).
- Tidak ditemukan kasus terdokumentasi channel misteri Indonesia yang kena demonetisasi/peringatan karena konspirasi.
- Tidak ditemukan sumber fatwa/pedoman ormas Islam yang spesifik tentang konten misteri/gaib di media sosial (hanya pedoman KPI untuk siaran).

## 4. Alternatif atau hibrida yang bisa lebih unggul untuk penonton cepat-geser

### Takeaway
Bentuk yang punya bukti Indonesia paling kuat bukan "misteri" murni, melainkan **misteri sebagai bingkai pembuka untuk fakta berjangkar
akrab** ("kenapa X yang kamu kenal ternyata Y?", "akhirnya terpecahkan"), **kejutan uang/harga**, **mitos vs fakta** (kesehatan/sehari-hari),
dan **"apa jadinya jika"** (tetapi itu nyaris dimonopoli Kok Bisa?). Satu-satunya data positif channel ini sendiri (002 Zimbabwe) adalah
topik uang, bukan misteri.

### Cited Findings
- Bingkai "misteri terpecahkan" terbukti: Ridddle IN Bermuda 3,55 jt (2023); Brew Dyatlov 2,14 jt (2026); SISI TERANG "Misteri Segitiga Bermuda Telah Terpecahkan" 207.827 (pendek, 177 dtk); Kok Bisa? "Ada Apa Di Balik Segitiga Bermuda?" 2,67 jt (169 dtk, 2017). — [cek_topik.py + yt-dlp](tools/cek_topik.py), [Kok Bisa? video](https://www.youtube.com/watch?v=JCxOh4JSuOI)
- Uang/harga: "harga makanan di negara termahal" ID median 1.048.235, 8 ≥ 1 jt; The Shiny Peanut "Duit 1 Dolar Bisa Beli Apa" 6,23 jt; SosialHits Zimbabwe 4,23 jt; Leonardo Edwin "Nemu uang 100 TRILIUN" 1,34 jt (2025). — [cek_topik.py](tools/cek_topik.py), [SosialHits](https://www.youtube.com/watch?v=FXWYqJNHtzI)
- Indomie di luar negeri (filter pendek): median 19.390, dua ≥ 1 jt; DUNIA WANITA (41,2 rb subs) 2,48 jt. — [DUNIA WANITA](https://www.youtube.com/watch?v=iT6CkQUIu6M)
- Mitos vs fakta: Safiya Channel 10,03 jt (29 dtk, 2024); SISI TERANG "Kamu Mendengarnya Seumur Hidup, tapi Ternyata Itu Mitos" 3,15 jt; Edukasi Dunia Satwa 2,92 jt; dr. Tirta ~1 jt ×2 (2025). — [Safiya Short](https://www.youtube.com/shorts/gwyx1_cwKuI), [cek_topik.py](tools/cek_topik.py)
- "Apa jadinya jika": filter pendek median 914.295 tetapi 15/16 hasil dari 2 channel (Kok Bisa? 6,48 jt subs — "Apa Jadinya Jika Indonesia Tidak Pernah Dijajah?" 6,15 jt). — [pencarian YouTube filter pendek](https://www.youtube.com/results?search_query=apa+jadinya+jika&sp=EgIYAQ%253D%253D)
- Adat/aturan aneh dengan sudut "kehidupan di negara X": Mundare Indonesia (42,9 rb subs) Tajikistan 3,63 jt (2025); SISI TERANG "29 hal yang hanya ada di Jepang" 6,58 jt. Kueri pendek "aturan aneh di negara" lemah (median 115). — [cek_topik.py](tools/cek_topik.py)
- Bertahan hidup ekstrem: ID tinggi (Oymyakon 121 jt) tetapi seluruhnya video asing terjemahan otomatis; bukan bukti channel Indonesia. — [cek_topik.py](tools/cek_topik.py)
- Studio sudah punya kandidat hibrida di bank topik: TA35 "Piramida Giza dulu putih mengkilap, bukan cokelat", hook "Tahukah kamu, piramida di Mesir dulunya bukan cokelat, tapi putih mengkilap?", catatan "tanpa teori konspirasi", skor 24. — [channels/dunia-negara/bank-topik.md](channels/dunia-negara/bank-topik.md)

### Inferences
- Hibrida terbaik untuk Turis Apes: **"Misteri yang ternyata lucu/biasa-tapi-mengejutkan"**: Om Apes takut sesuatu yang terkenal misterius (Bermuda, Area 51, piramida), lalu jawabannya nyata, bersumber, dan dibalik dengan hal akrab Indonesia. Ini memakai daya tarik kata kunci terkenal tanpa konspirasi/tragedi dan cocok dengan gerbang J dan L.
- Uang/harga memiliki bukti terkuat di data ini, termasuk satu-satunya sinyal positif dari channel sendiri (002). Mengganti arah setelah video uang yang menang justru melawan data.
- Mitos vs fakta kuat di Indonesia, tetapi yang besar adalah mitos kesehatan (dr. Tirta, Safiya) — butuh sumber ketat (`riset-fakta.md`: kesehatan wajib bersumber). Versi negara (mitos tentang negara lain yang dipercaya orang Indonesia) belum terbukti di data.
- "Apa jadinya jika" punya permintaan tinggi tetapi pasokan dimonopoli Kok Bisa?; masuk ke sana sebagai channel kecil berisiko sama dengan misteri.

### Gaps
- Tidak ada data retensi/swipe publik untuk membandingkan hibrida vs misteri murni; perlu uji sendiri.
- Kueri spesifik "harga indomie di luar negeri" dan "gaji UMR luar negeri" lemah; mungkin kata kunci salah, bukan permintaan rendah. Perlu variasi kueri.

## 5. Kerangka rekomendasi: topik apa diuji, urutan, dan metrik penentu

### Takeaway
Jangan pivot ke misteri sebagai format utama berdasarkan 2 video. Data 001 → 002 (80 → ~860 views) mengubah topik, visual, judul,
dan waktu sekaligus, dan topik yang menang adalah uang, bukan misteri. Uji 3 lengan topik dalam format Om Apes yang sama, 2–3 video
per lengan, dan putuskan dari viewed-vs-swiped dan % rata-rata ditonton dari YouTube Analytics, bukan dari views saja.

### Cited Findings
- 002 Zimbabwe diunggah ke YouTube 2026-11-11 09:37 WIB (jadwal 10:12) dan Facebook pada waktu yang sama; `metrics.48h` masih kosong di meta.json. Jadi angka ~860 belum melewati jendela 48 jam yang dipakai skill `/evaluasi`. — [channels/dunia-negara/videos/002-zimbabwe-uang-triliun/meta.json](channels/dunia-negara/videos/002-zimbabwe-uang-triliun/meta.json)
- YouTube menguji Short ke seed audience lalu memperluas atau menghentikan; ini membuat views awal sangat bervariasi. — [TechCrunch](https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/)
- Metrik resmi yang tersedia: "Viewed (vs. swiped away)", plus retensi/rata-rata durasi ditonton. — [YouTube Help 12220281](https://support.google.com/youtube/answer/12220281)
- Tidak ada ambang resmi; 70–80% viewed adalah patokan kreator. — [Creator Essentials](https://www.creatoressentials.com/glossary/viewed-vs-swiped-away/)

### Inferences
**Premis pemilik ("penonton brainrot → butuh misteri"):** sebagian benar soal perilaku (swipe cepat, hook 1–3 dtk menentukan), tetapi
kesimpulannya tidak mengikuti. Penonton cepat-geser butuh **kejutan yang langsung terbaca dalam 2 detik**; "misteri" cuma salah satu cara, dan
di Indonesia ia membawa beban (pasokan padat, asosiasi horor, aturan tragedi/konspirasi studio, jawaban yang sering antiklimaks). 002 menang
dengan uang 100 triliun yang langsung absurd di mata orang Indonesia.

**Lengan uji (format Om Apes tetap, durasi tetap, gaya visual 002 tetap):**
1. **Lengan A – uang/harga berjangkar akrab** (kontrol, mengulang pemenang): mis. harga Indomie/nasi padang/bensin di negara X, uang yang tak berharga, gaji yang bikin kaget.
2. **Lengan B – hibrida "misteri terkenal, terpecahkan, dibalik"**: Bermuda versi terpecahkan, piramida dulu putih (TA35), Area 51 versi faktual-lucu. Hanya topik yang lolos J ≥ 2, L ≥ 2, tanpa korban jiwa, tanpa konspirasi.
3. **Lengan C – mitos vs fakta tentang negara lain yang dipercaya orang Indonesia** (mis. "orang Jepang tak pernah telat", "di Arab semua kaya") — permintaan belum terbukti, jadi lengan eksplorasi; wajib sumber.
- Misteri murni gelap (MH370, Chernobyl, Dyatlov) tidak diuji: gagal aturan studio, bukan soal performa.

**Urutan:** bergantian A → B → C → A → B → C (bukan blok), supaya hari/jam unggah dan efek channel baru tersebar. 6 video = satu putaran keputusan.
Jaga variabel lain tetap: gaya visual 002, durasi, jam tayang, pola judul. Kalau satu lengan memakai kata "MISTERI" di judul, catat itu sebagai variabel.

**Metrik penentu (urutan bobot):**
1. **Viewed vs swiped away** (YouTube Analytics → Konten → Shorts): ukuran hook. Bandingkan antar lengan, bukan terhadap patokan luar.
2. **% rata-rata ditonton / grafik retensi**: apakah payoff menahan (menangkap risiko "kecewa" misteri; lihat penurunan di detik jawaban).
3. **Views 48 jam & 7 hari** (YouTube dan Facebook dicatat terpisah lewat `/evaluasi`): views hasil, bukan penyebab; varians tinggi.
4. Subscriber per 1.000 views dan komentar: sinyal apakah penonton datang untuk Om Apes atau hanya untuk topik.
- Aturan keputusan yang disarankan: satu lengan dinaikkan jadi format utama hanya bila unggul di metrik 1 **dan** 2 pada ≥ 2 dari 3 videonya. Selisih views saja, dengan n = 2–3 per lengan, belum cukup.
- Bila B menang di viewed-vs-swiped tetapi kalah di retensi → bingkai misteri menarik tetapi payoff mengecewakan; pakai bingkai misteri hanya untuk hook, jangan sebagai genre.

### Gaps
- Tidak ada metrik retensi/swipe untuk 001 dan 002 di repo saat catatan ini dibuat; pembanding awal belum ada.
- Metrik Facebook Reels yang setara dengan viewed vs swiped tidak diteliti di sini.
- Jumlah video per lengan (2–3) dipilih karena kapasitas produksi satu orang, bukan dari uji statistik; hasil tetap rawan kebetulan.
