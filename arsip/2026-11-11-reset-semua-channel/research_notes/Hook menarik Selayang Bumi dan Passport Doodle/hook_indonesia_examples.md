# Hook pembuka video pendek berbahasa Indonesia: fakta negara, aturan aneh, tradisi, tempat misterius, fakta unik (2023–2026)

> Catatan metode (dibaca dulu). TikTok tidak bisa dibaca lewat fetch: semua halaman video dan `/discover/` hanya mengembalikan "TikTok - Make Your Day". Unduhan langsung (curl) ditolak oleh sandbox sebagai pengelakan cek bot, jadi tidak dicoba lagi. Halaman tontonan YouTube juga hanya mengembalikan judul; nama channel diverifikasi lewat endpoint publik YouTube oEmbed. Akibatnya, **teks hook yang terverifikasi di bawah ini adalah caption atau judul** (biasanya juga dipakai sebagai teks layar atau baris ucapan pertama). **Baris ucapan verbatim, jumlah view/like, dan tanggal unggah TIDAK bisa diverifikasi** kecuali disebut lain. Tanggal TikTok yang ditandai "(inferensi dari ID)" diturunkan dari snowflake ID video (32 bit teratas = detik Unix). Ini inferensi, bukan tanggal yang tertera di halaman. Target 25 contoh terverifikasi **tidak tercapai**: terkumpul 16 judul/caption nyata, ditambah template hook dari panduan berbahasa Indonesia yang ditandai terpisah.

## 1. Akun Indonesia mana yang mengunggah short viral soal negara/fakta unik/penjelasan, dan apa yang mereka katakan/tampilkan di detik-detik awal?

### Takeaway
Ekosistem "fakta negara" Indonesia di TikTok berisi banyak akun kecil berbasis tagar (#faktaunik, #faktadunia, #faktanegara, #countryballs), media berita (Radar Depok, Akurat, Tribun Jabar), dan sedikit merek edukasi besar (Kok Bisa?). Judul/caption mereka bertumpu pada **pertanyaan "Kenapa…?"**, **"Ternyata…"**, **"Kok bisa!"**, **sudut pandang Indonesia** ("…membenci Indonesia", "Indonesia di mata dunia"), dan **tanya "udah pernah tau/baru ngeuh ga sih"**. Jumlah view dan baris ucapan verbatim tidak bisa diverifikasi tanpa login atau scraping.

### Cited Findings — bank contoh (judul/caption verbatim)
| # | Akun / platform | Teks hook (verbatim, judul/caption) | Pola | Catatan |
|---|---|---|---|---|
| 1 | Kok Bisa? / YouTube Shorts | "Kenapa Amerika Gak Bisa Lepas dari Senjata Api?" | Pertanyaan "Kenapa…?" + kontras negara + register santai "Gak" | Channel diverifikasi lewat oEmbed. — [YouTube](https://www.youtube.com/shorts/_9VS1mbBDrc) |
| 2 | Dean Channel / YouTube Shorts | "Ternyata Inilah Negara yang membenci Indonesia! Kok bisa?!" | "Ternyata…" + sudut Indonesia + "Kok bisa?!" | Ringkasan hasil pencarian menyebut umur video ~1.030 hari (≈ awal 2024; tidak diverifikasi). Isi video mengklaim Indonesia, selain disukai turis asing, juga dibenci satu negara. — [YouTube](https://www.youtube.com/watch?v=n3XMu7NE0HE) |
| 3 | tribunjabar video / YouTube Shorts | "Kok Bisa! Negara dengan UTANG TERBESAR di Dunia, Jumlahnya Bikin Syok!" | Seruan "Kok Bisa!" + superlatif + kata kapital + janji emosi "Bikin Syok" | — [YouTube](https://www.youtube.com/shorts/1kKlXjn6qh0) |
| 4 | (channel tidak terverifikasi; muncul di pencarian "Kok Bisa") / YouTube Shorts | "Apakah Ilmuwan Bisa Mimpin Negara?" | Pertanyaan ya/tidak, register santai "Mimpin" | — [YouTube](https://www.youtube.com/shorts/UL9tqyijhxk) |
| 5 | (tidak terverifikasi) / YouTube | "Andai Umur Bumi Cuma 1 Hari..." | Pengandaian "Andai…" + skala + elipsis | — [YouTube](https://www.youtube.com/watch?v=AHNXeee3_UE) |
| 6 | (tidak terverifikasi) / YouTube Shorts | "Tes Seberapa Pinter Geografi Kalian!" | Tantangan/kuis kepada penonton | — [YouTube](https://www.youtube.com/shorts/xF74CXu9fOg) |
| 7 | (tidak terverifikasi) / YouTube | "Gini Caranya Nge-Prank Satu Indonesia!" | Sudut Indonesia + bahasa slang "Gini", "Nge-" | — [YouTube](https://www.youtube.com/watch?v=h6q9kI5mEQs) |
| 8 | @ichanneltv_official / TikTok | "Baru ngeuh ga sih kalau didunia ini nggak ada nama negara yang berawalan huruf X & W. Kalian baru tau juga atau udh ngeuh?" | Varian "tau gak sih" (pakai serapan Sunda "ngeuh") + fakta "tidak ada satu pun" + ajakan komentar | Tanggal ≈ Januari 2024 (inferensi dari ID). Klaim faktanya belum diverifikasi. — [TikTok](https://www.tiktok.com/@ichanneltv_official/video/7322811490510195973) |
| 9 | @liumikes / TikTok | "Udah pernah tau sama fakta unik dari negara Samoa🇼🇸 ini?" | "Udah pernah tau…?" + emoji bendera | Tanggal ≈ akhir Desember 2025 (inferensi dari ID). — [TikTok](https://www.tiktok.com/@liumikes/video/7589075510706162964) |
| 10 | @jiddakusnandar / TikTok | "Kalo denger Taiwan ingetnya cuma Meteor Garden? Padahal Taiwan tuh unik banget loh! 😍 ada 5 fakta menarik yang belum banyak orang tau…" lalu "Fakta mana nih yang paling bikin kamu kaget?👀" | Asosiasi pop-culture Indonesia ("Meteor Garden") → "Padahal…" + daftar angka + CTA komentar | Kaitan Indonesia secara eksplisit: "punya hubungan erat sama Indonesia", "ramah buat wisatawan Muslim". Konten promosi trip (Travelync). Tanggal ≈ Juni 2025 (inferensi). — [TikTok](https://www.tiktok.com/@jiddakusnandar/video/7514575196645231879) |
| 11 | @fatlisiuuu / TikTok | "Siswa Jepang Dilarang Pakai Celana Dalam: Fakta Unik" | "[Negara] + dilarang + hal tabu" | Klaim sensasional tanpa sumber; contoh pola clickbait yang **tidak** boleh ditiru secara faktual. Tanggal ≈ Mei 2025 (inferensi). — [TikTok](https://www.tiktok.com/@fatlisiuuu/video/7499331369638694199) |
| 12 | @mkmthings / TikTok | "Negara yang Melarang Adanya Agama" (#globe) | "Negara yang melarang…" + visual globe | Topik sensitif agama. Tanggal ≈ November 2025 (inferensi). — [TikTok](https://www.tiktok.com/@mkmthings/video/7573603238453234952) |
| 13 | @rafisya.27 / TikTok | "Aturan aneh di Berbagai Negara, part 2 #contryballs #negara" | Format seri "part N" + karakter countryballs (animasi 2D) | Paling mirip format "Cuma di Negara Ini". Tanggal ≈ Juni 2024 (inferensi). — [TikTok](https://www.tiktok.com/@rafisya.27/video/7378106040740498694) |
| 14 | @factopedia_ch / TikTok (juga YT/IG) | "8 Fakta Daging Paling Unik di Dunia 🍖" lalu daftar "paling dilarang… termahal… termurah…" | Angka + superlatif berantai | Distribusi lintas platform (TikTok/IG/YT). — [TikTok](https://www.tiktok.com/@factopedia_ch/video/7614647947606707473) |
| 15 | @radardepok.id / TikTok (media) | "6 Fakta Unik Indonesia di Mata Dunia yang Bikin Kagum, Kamu Harus Tahu!" … "Ternyata Indonesia menyimpan banyak kesan di mata negara lain lho." | Angka + kebanggaan nasional + "Kamu Harus Tahu" + "Ternyata… lho" | Tanggal ≈ Januari 2024 (inferensi). — [TikTok](https://www.tiktok.com/@radardepok.id/video/7327962349195906306) |
| 16 | @akuratco / TikTok (media) | "Fakta Unik Republik Kepulauan Fiji, Negara dengan Ratusan Pulau." | Label "Fakta Unik [negara]" + angka ciri | Gaya media yang datar, kurang "hook". Tanggal ≈ April 2025 (inferensi). — [TikTok](https://www.tiktok.com/@akuratco/video/7497462379706387767) |

Topik halaman TikTok Discover (menunjukkan permintaan pencarian, bukan hook): "Peraturan Sekolah Aneh Di Dunia" (isinya: aturan larangan punya sahabat, larangan angkat tangan, izin toilet, dibingkai "bagaimana kalau diterapkan di sekolah Indonesia") — [TikTok Discover](https://www.tiktok.com/discover/peraturan-sekolah-aneh-di-dunia); "Fakta Fakta Negara Di Dunia" — [TikTok Discover](https://www.tiktok.com/discover/fakta-fakta-negara-di-dunia); "Food Not Allowed in Singapore" (permen karet, makan/minum di MRT didenda, durian di transportasi umum) — [TikTok Discover](https://www.tiktok.com/discover/food-not-allowed-in-singapore). Konten pembanding: video tentang 17 tahun di Indonesia vs quinceañera 15 tahun di Amerika Latin, dan bus malam Jepang vs Indonesia, muncul di pencarian dengan pola "kalau di Indonesia" (ringkasan mesin pencari; akun tidak teridentifikasi) — [TikTok Discover](https://www.tiktok.com/discover/tiktok-jepang-bus-vlog).

Akun/kreator lain:
- Kok Bisa? adalah channel edukasi berbasis di Indonesia. vidIQ mencatat ~8,46 juta view dalam 30 hari (tanggal snapshot tidak tercantum). Deskripsi channel menyebut mereka menjawab pertanyaan yang tampak aneh atau konyol. — [vidIQ](https://vidiq.com/youtube-stats/channel/@kokbisa/)
- Richard Silalahi menang Education Creator of the Year di TikTok Awards Indonesia 2025. Seri "Bikin Aku Tahu" disebut mengedukasi jutaan penonton dengan fakta menarik lewat konsep wawancara jalanan. — [Warta Ekonomi](https://wartaekonomi.co.id/read591020/tiktok-nobatkan-19-pemenang-tiktok-awards-indonesia-2025-era-baru-kreator-inspiratif-dan-berdampak-di-tanah-air)

### Inferences
- Judul Kok Bisa? konsisten memakai format **pertanyaan "Kenapa X…?" dengan register santai ("Gak")**. Ini cocok sebagai teks layar + ucapan pembuka untuk seri penjelasan. (Diturunkan dari contoh #1 dan #4; baris ucapan di dalam video tidak terverifikasi.)
- "Kok bisa" sudah dipakai sebagai seruan generik oleh akun lain (#2, #3), sehingga frasa itu sendiri bukan pembeda dan bisa terasa menempel pada merek Kok Bisa?.
- Pembingkaian Indonesia (#2, #7, #10, #15, sekolah Indonesia, quinceañera vs 17 tahun) muncul berulang. Ini sinyal kuat untuk "Cuma di Negara Ini": buka dengan perbandingan "Di sini kita… / di [negara] malah…".
- Format countryballs/animasi berseri "part 2" (#13) membuktikan ada pasar untuk aturan aneh negara dalam animasi 2D faceless di TikTok Indonesia.

### Gaps
- Baris ucapan verbatim 1–3 detik pertama, deskripsi aksi visual, dan jumlah view/like/tanggal resmi untuk semua contoh: tidak dapat diakses (TikTok memblokir fetch, YouTube tidak menampilkan metadata lewat fetch). Perlu pengecekan manual di aplikasi oleh pemilik.
- Tidak ditemukan contoh terverifikasi dari Sisi Terang Shorts, Narasi, Kumparan, CNN Indonesia, Asumsi, atau Tirto untuk topik negara/aturan aneh dalam anggaran pencarian ini.
- Kurang dari 25 contoh nyata. Contoh tambahan perlu dikumpulkan manual (misalnya dari tab "Terpopuler" pada tagar #faktaunik/#faktanegara, atau Shorts channel Kok Bisa?).

## 2. Pola hook yang berulang dan yang terasa basi/cringe

### Takeaway
Pola nyata yang berulang: "Kenapa…?", "Ternyata…", "Kok bisa…!", "[Angka] Fakta Unik…", "Negara yang melarang…", "Udah pernah tau/baru ngeuh ga sih…", "Andai…", kuis "Tes seberapa…", dan "Padahal…" (membongkar stereotip). Panduan Indonesia secara eksplisit menyebut "Halo semua"/"Hai guys" sebagai pembuka lemah. Tidak ditemukan sumber yang menyebut "Tau gak sih" cringe, tetapi frasa ini (dan variannya) sangat lazim.

### Cited Findings
- Pembuka lemah yang harus dihindari: "Halo semua", "Hai guys", karena tidak memberi nilai di detik krusial. — [Klipaja/ringkasan pencarian](https://klipaja.id/blog/cara-bikin-hook-3-detik-klip-viral); lihat juga [ASA Digital Agency](https://asadigitalagency.com/blog/contoh-hook-3-detik-pertama-tiktok/)
- Template hook dari panduan Indonesia (BUKAN dari video nyata): pertanyaan belum selesai "Kenapa 90% video TikTok gagal di 3 detik pertama?"; fakta mengejutkan "80% orang skip video sebelum detik ke-3, kamu salah satunya?"; storytelling "Gue pernah gagal total di TikTok, sampai akhirnya…"; daftar "3 cara bikin hook TikTok yang langsung FYP!"; kontradiktif "Stop bikin video bagus kalau mau viral di TikTok!" — [UKM Indonesia](https://ukmindonesia.id/baca-deskripsi-posts/10-hook-tiktok-yang-bikin-audiens-penasaran-dalam-3-detik-pertama); [Notis Digital](https://notisdigital.com/10-contoh-hook-3-detik-pertama-yang-bisa-curi-perhatian/)
- Tempo Institute (Putri Ginanjar, 8 Sep 2026) membagi 7 tipe hook: pertanyaan pemicu penasaran, fakta mengejutkan, janji solusi praktis, cerita personal, celah penasaran (sebagian masalah tanpa jawaban), pengakuan/rahasia ("Banyak yang nggak sadar, inilah alasan…"), dan negative hook ("Stop lakukan kebiasaan ini kalau kamu nggak mau…"). Contoh verbatim: "Tahukah kamu, 90% orang gagal diet bukan karena makanan, tapi karena ini satu hal ini?" — [Tempo Institute](https://blog.tempoinstitute.com/berita/cara-membuat-hook-video-3-detik-pertama)
- Tempo Institute juga memperingatkan bahwa clickbait yang tidak cocok dengan isi mungkin mendapat klik tetapi tidak mendapat komentar, share, follow, atau pembelian. — [Tempo Institute](https://blog.tempoinstitute.com/berita/cara-membuat-hook-video-3-detik-pertama)
- Pola nyata (dari bank contoh di bagian 1): "Kenapa…" (#1), "Ternyata… Kok bisa?!" (#2), "Kok Bisa!… Bikin Syok!" (#3), "Andai…" (#5), "Tes Seberapa…" (#6), "Baru ngeuh ga sih…" (#8), "Udah pernah tau…?" (#9), "…? Padahal…" (#10), "[Negara] dilarang…" (#11, #12), "Aturan aneh… part 2" (#13), "[N] Fakta…" (#14–#16).

### Inferences
- Yang **cocok** untuk Selayang Bumi (hangat, santai): "Kenapa [negara] …?", "Bayangin kamu…", "Di [negara], [hal biasa di Indonesia] itu dilarang", "…? Padahal…", dan kuis "Coba tebak, negara mana yang…". Semuanya terbukti dipakai atau disarankan, dan semuanya membuka celah penasaran.
- Yang **terlalu sering dipakai** (inferensi dari frekuensi, bukan dari data): label datar "Fakta Unik [negara]" (#16), angka + "Bikin Syok/Kagum, Kamu Harus Tahu!" (#3, #15), dan "Tau gak sih/udah pernah tau". Ini membosankan sebagai baris pertama, tetapi masih wajar sebagai judul atau caption.
- Pembuka sensasional tanpa sumber (#11) bertentangan dengan `guidelines/kepatuhan.md` dan riset fakta. Polanya ("dilarang + hal mengejutkan") boleh dipakai, tetapi isinya harus benar.

### Gaps
- Tidak ada sumber yang mengukur atau mensurvei "cringe" dari frasa tertentu ("Tau gak sih", "Halo guys") di kalangan penonton Indonesia. Klaim di atas berasal dari panduan praktisi.
- "Bayangin…" dan "POV" tidak muncul dalam contoh nyata yang terverifikasi pada niche ini (bukan berarti tidak ada).

## 3. Peran bahasa santai, pembingkaian Indonesia, humor, dan gaya teks layar

### Takeaway
Contoh nyata hampir semuanya memakai register santai ("Gak", "Kalo", "tuh", "loh", "nih", "udh", "ngeuh", "Mimpin", "Pinter", "Nge-"), menyapa "kamu/kalian", sering membandingkan dengan Indonesia, dan memakai emoji bendera/reaksi. Panduan Indonesia menyarankan teks layar pendek, besar, dan mudah dibaca karena banyak orang menonton tanpa suara. Ucapan sebaiknya tidak identik dengan teks layar.

### Cited Findings
- Tiga lapisan hook menurut Tempo Institute: visual (gerak spontan, ganti angle, transisi cepat), teks (pendek, besar, terbaca; banyak penonton tanpa suara), verbal (suara percaya diri/energik/misterius, dengan **kata-kata yang berbeda dari teks layar**). Kosakata dan tone disesuaikan dengan usia dan latar penonton. — [Tempo Institute](https://blog.tempoinstitute.com/berita/cara-membuat-hook-video-3-detik-pertama)
- Kombinasi visual menarik + kalimat singkat + pemicu rasa ingin tahu; bagian terkuat diletakkan sedekat mungkin dengan detik pertama. — [Klipaja](https://klipaja.id/blog/cara-bikin-hook-3-detik-klip-viral)
- Contoh register santai + sapaan kamu/kalian: "Kalo denger Taiwan ingetnya cuma Meteor Garden? Padahal Taiwan tuh unik banget loh!… Fakta mana nih yang paling bikin kamu kaget?👀" — [TikTok @jiddakusnandar](https://www.tiktok.com/@jiddakusnandar/video/7514575196645231879); "Kalian baru tau juga atau udh ngeuh?" — [TikTok @ichanneltv_official](https://www.tiktok.com/@ichanneltv_official/video/7322811490510195973); "Kenapa Amerika Gak Bisa…" — [YouTube Kok Bisa?](https://www.youtube.com/shorts/_9VS1mbBDrc)
- Pembingkaian Indonesia: "Negara yang membenci Indonesia" — [YouTube Dean Channel](https://www.youtube.com/watch?v=n3XMu7NE0HE); "Indonesia di Mata Dunia" — [TikTok @radardepok.id](https://www.tiktok.com/@radardepok.id/video/7327962349195906306); aturan sekolah aneh yang dibayangkan diterapkan di sekolah Indonesia — [TikTok Discover](https://www.tiktok.com/discover/peraturan-sekolah-aneh-di-dunia)
- Gaya teks: kata kapital untuk penekanan ("UTANG TERBESAR"), tanda "!"/"?!", emoji bendera (🇼🇸) dan reaksi (😍👀). — [YouTube tribunjabar](https://www.youtube.com/shorts/1kKlXjn6qh0); [TikTok @liumikes](https://www.tiktok.com/@liumikes/video/7589075510706162964)
- Storytelling dan analogi kehidupan sehari-hari disebut meningkatkan daya tarik konten edukasi (karya mahasiswa, perlu diverifikasi). — [UM Surabaya repository](https://repository.um-surabaya.ac.id/id/eprint/14033/1/Pendahuluan_Alicia%20Meisya%20Syahab_20211337028.pdf). Panduan Masoem University menyarankan struktur Hook–Value–Payoff (hook di 0–3 detik) dan menjelaskan istilah lewat analogi sehari-hari. — [Masoem University](https://masoemuniversity.ac.id/?p=124887)

### Inferences
- Untuk Selayang Bumi: pakai "kamu" (lebih hangat dan netral daripada "gue", yang terasa Jakarta-sentris), "nggak/gak", partikel "loh/nih/tuh" secukupnya. Analogi Indonesia (angkot, warteg, mudik, 17-an) bisa menjadi jembatan humor sekaligus perbandingan.
- Teks layar 3–6 kata, dengan satu kata kunci kapital/berwarna (misalnya "DILARANG"), ditambah emoji bendera atau ikon bendera dari `library/`. Ucapan memperluas teks, tidak membacanya ulang.
- Humor yang cocok dengan contoh nyata: kontras absurd (aturan aneh vs kebiasaan Indonesia) dan reaksi karakter, bukan ejekan terhadap negara/agama (topik #12 sensitif).

### Gaps
- Tidak ditemukan studi Indonesia yang membandingkan retensi hook berbahasa baku vs santai, atau "gue" vs "aku/kamu".
- Deskripsi aksi visual di detik 0–3 dari video nyata tidak dapat diamati.

## 4. Data atau panduan berbahasa Indonesia tentang retensi hook (3 detik pertama)

### Takeaway
Banyak panduan praktisi Indonesia menekankan 0–3 detik, tetapi angka yang beredar (hook rate ≥20%, "71% memutuskan dalam 3 detik", "80% skip sebelum detik ke-3") tidak bersumber primer atau hanya contoh ilustratif. Metode yang paling berguna: uji A/B 3–5 versi hook dan baca grafik retensi pada 0–3 detik.

### Cited Findings
- Tempo Institute: ubah satu variabel; uji 3–5 versi pembuka dengan panjang serupa; pantau hook rate (persentase penonton yang lanjut setelah pembuka; tolok ukurnya berbeda per platform); penurunan tajam di 0–3 detik menandakan hook lemah. Artikel ini **tidak** mencantumkan statistik bersumber; angka "90%" hanya contoh kalimat. — [Tempo Institute](https://blog.tempoinstitute.com/berita/cara-membuat-hook-video-3-detik-pertama)
- Satu blog menyebut hook rate ideal minimal 20% (penonton yang bertahan melewati 2–3 detik); tanpa sumber primer. — [ASA Digital Agency](https://asadigitalagency.com/blog/contoh-hook-3-detik-pertama-tiktok/) / [Centrum Digital Asia](https://centrumdigitalasia.co.id/strategi-konten-tiktok-rahasia-hook-3-detik-pertama-yang-paling-efektif/) (ringkasan mesin pencari; atribusi pasti antara blog-blog ini tidak dikonfirmasi)
- Klaim "71% pengguna memutuskan dalam 3 detik" beredar di blog vendor tanpa sumber primer. — [ShortGenius](https://shortgenius.com/id/blog/optimalisasi-video-tiktok-panduan-lengkap-2026)
- Jurnal Telkom University (e-Proceeding of Management, 2026) tentang akun TikTok edukasi kesehatan/olahraga: storytelling dan elemen visual menjadi faktor daya tarik; TikTok efektif sebagai media edukasi jika strategi komunikasinya tepat. — [Telkom University](https://openlibrarypublications.telkomuniversity.ac.id/index.php/management/article/download/29796/28099/58798)
- Konteks pasar: Indonesia termasuk pengguna TikTok terbanyak, 157,6 juta pengguna (2024, dikutip Beautynesia); angka lain yang beredar 194,37 juta (Juli 2025, halaman kompilasi). Angka-angka ini tidak konsisten. — [Beautynesia](https://www.beautynesia.id/life/duh-20-negara-sudah-melarang-penggunaan-tiktok-apa-alasannya/b-300263)
- CPM Shorts Indonesia rendah (estimasi ~US$0,012 per 1.000 view Shorts, 2025, AIR Media-Tech, dari ringkasan pencarian; tidak diverifikasi ke sumber primer). — [Upload-Post calculator](https://www.upload-post.com/id/tools/kalkulator-penghasilan-youtube/)

### Inferences
- Untuk Selayang Bumi: siapkan 2–3 varian hook per video (misalnya "Kenapa…?" vs "Di [negara], … dilarang" vs "Coba tebak…"), lalu bandingkan retensi 3 detik di analytics TikTok/YouTube. Karena data publik Indonesia lemah, data milik channel sendiri adalah sumber terbaik.

### Gaps
- Tidak ditemukan data retensi primer (dari TikTok/YouTube atau studi independen) yang khusus pasar Indonesia.
- Tidak ditemukan artikel DailySocial, IDN Times, Kompas Tekno, atau Marketeers yang memuat data retensi hook dalam anggaran pencarian ini (artikel IDN Times "rekomendasi hook agar kontenmu viral" ada tetapi tidak dibuka). — [IDN Times](https://www.idntimes.com/tech/trend/rekomendasi-hook-agar-kontenmu-viral-c1c2-01-x1k3s-x2z0bk)
