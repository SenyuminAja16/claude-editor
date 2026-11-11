# Pemilihan topik (umum, semua channel)

Tujuan: setiap episode harus membuat orang berhenti scroll **karena topiknya**, bukan hanya karena hook-nya.
Bank topik per pilar ada di `channels/<pilar>/bank-topik.md`. Tidak ada topik yang masuk produksi tanpa skor.

## Data dulu, aturan menyesuaikan (sejak 2026-11-11)
Pemilik 2026-11-11: *"seharusnya aturan kita yang menyesuaikan data yang telah didapat … karena saya juga pemula dan masih butuh data dan riset."*
Semua gerbang & bobot di file ini (kecuali **fakta** dan **kepatuhan**, yang menyangkut kebenaran, kebijakan YouTube/Meta, dan iklan) adalah
**hipotesis**. Urutan bukti yang menang: (1) metrik channel sendiri (*Stayed to watch*, % rata-rata ditonton — `tools/ambil_metrik.py`,
`/evaluasi`) → (2) data riset/pasar (`reports/Topik penahan penonton brainrot.md`) → (3) selera pemilik/agen. Bila data bertentangan dengan
aturan, **ubah aturannya** (catat di Riwayat dengan sumber datanya) dan laporkan ke pemilik; jangan membuang topik yang didukung data hanya karena aturan.

**Peta kategori dari data (riset 2026-11-11, 12 channel Shorts & 18 long-form Indonesia; rasio = kemunculan di 20 video teratas ÷ porsi di katalog;
proksi views, bukan data retensi):**

| Kategori | Bukti | Arah |
|---|---|---|
| "Apa jadinya kalau" | Shorts ×1,65 (didominasi Kok Bisa?) | kuat, saingan terpusat |
| Bahaya / bertahan hidup | Shorts ×1,53, long ×1,54; "mengerikan/paling mematikan" mengangkat kategori lain | kuat — pengali |
| Hewan berbahaya/aneh | median cari 619 rb, 35/90 ≥ 1 jt | kuat |
| Mitos vs fakta | Shorts ×1,23; Short 29 dtk 10 jt | kuat, bantahan tidak *backfire* |
| Negara & adat aneh | Shorts ×1,19; adat Tajikistan 3,63 jt (channel 43 rb subs) | sedang–kuat, bila langsung kebayang |
| Tubuh & keseharian "kenapa" | Dolewak median Shorts 319 rb | terkuat, tapi lahan Ngeh Sains |
| Uang/harga **berdiri sendiri** | Shorts ×0,61, median cari 16 rb | lemah — pakai sebagai **sudut** (rupiah, "seharga …"), bukan topik |
| Misteri murni / gaib / konspirasi | Shorts ×0,69; Short "misteri area 51" median 31 views | lemah di Shorts; permintaannya milik video panjang berwajah |
| Misteri yang **terpecahkan** | kueri "terpecahkan" median 404 rb | hanya sebagai hibrida: celah + jawaban nyata; hindari kata "MISTERI" di judul (di YouTube ID = horor/gaib) |

**Dipakai sebagai aturan (2026-11-11):**
- **Gerbang 9 — kategori (Shorts):** kandidat Short masuk kategori "kuat" atau "sedang–kuat" di peta ini. Uang/harga berdiri sendiri, misteri murni/gaib/konspirasi,
  dan label "fakta unik" generik (Short "fakta unik yang jarang diketahui" median **17 views**) → buang, kecuali dijadikan **sudut** di kategori lain
  (uang → "seharga …" di topik negara; misteri → "akhirnya terpecahkan"). Tubuh/kesehatan sehari-hari → pilar Ngeh Sains, bukan Turis Apes.
- **C untuk Shorts = permintaan di video pendek:** `cek_topik.py --pendek` (filter YouTube < 4 menit) → **Cs**; pakai Cs, bukan C umum, untuk kandidat Short.
  Koreksi dulu: iklan merek, channel resmi brand, dan video tak relevan tidak dihitung. C umum dipakai untuk calon **video panjang**.
- **Bahaya = pengali:** taruhan bahaya/kesialan yang ditanggung Om Apes menaikkan B; korban jiwa nyata tetap ✗humor (gerbang 6).
- Judul/tagar tanpa kata "MISTERI" (di YouTube ID = horor/gaib; bisa mengirim Short ke penonton yang salah) sampai diuji sebagai variabel tersendiri.

Dua mekanisme yang buktinya paling kuat: **celah informasi yang spesifik dan dijawab sebelum video habis** (bukan "tidak ada yang tahu"), dan
**kaitan Indonesia/diri sendiri**. Peta ini direvisi tiap 6 video dari metrik sendiri.

## Pertanyaan pertama: "Kenapa saya harus tahu ini?"
Permintaan pemilik 2026-11-09 (setelah menonton 6 video percobaan Dunia & Negara: topiknya terasa **random** bagi penonton awam Indonesia).
Topik yang baik membuat penonton **merasa ilmunya bertambah dan ingin menceritakannya ke orang lain** — itulah yang membuat orang
menonton sampai habis dan membagikan. Sebelum menskor, jawab dua pertanyaan sebagai penonton awam (bukan sebagai peneliti):
1. **"Terus, apa hubungannya sama saya?"** — topik menyentuh sesuatu yang penonton pakai, alami, percayai, takuti, atau
   lihat di sekitarnya (benda sehari-hari, tubuh, makanan, uang, keselamatan, mitos yang beredar di WA/TikTok, tempat/berita yang mereka kenal).
2. **"Besok saya cerita apa ke teman?"** — ada satu kalimat "tahu nggak…" yang bikin orang lain kaget, dan terasa berguna atau
   mengubah cara melihat sesuatu (bukan sekadar trivia aneh).
Kalau jawabannya hanya "karena aneh" → topik itu trivia; buang, atau cari sisi yang menyentuh penonton dulu.
**Uji judul "kita":** bisakah topik ditulis sebagai judul ≤ 8 kata yang memuat penonton ("Apa Jadinya Kalau Kita…", "Kenapa Kipas di Rumahmu…")?
Lima video teratas Kok Bisa? (5–7 jt views) berpola begini; label "fakta/edukasi" saja justru masuk klaster keterlibatan rendah (studi UNESA 2026, 11.191 video).
Sumber `reports/Framework struktur konten video pendek.md`.

**Pola topik yang lolos untuk awam** (contoh arah, bukan daftar wajib):
- **Benda/kebiasaan sehari-hari dengan mekanisme mengejutkan** ("kenapa kipas angin…", "kenapa nasi basi lebih cepat di…").
- **Indonesia di mata dunia**: yang biasa di sini tapi dilarang/aneh di negara lain, dan sebaliknya (durian dilarang di MRT Singapura).
- **Mitos yang dipercaya di Indonesia** dibongkar dengan sumber (bekal paling gampang diceritakan ulang).
- **Taruhan yang bisa terjadi pada penonton**: keselamatan, kesehatan, uang, perjalanan/umrah/kerja ke luar negeri.
- **Tempat/kejadian asing** hanya bila dibuka dari sisi yang menyentuh penonton (pembanding Indonesia di 3 detik pertama),
  bukan dari nama tempatnya.
**EN:** target global lebih luas, topik asing lebih diterima; tetap jawab pertanyaan 2 (bekal cerita), pertanyaan 1 lebih longgar.
Video 001–006 Dunia & Negara dibiarkan apa adanya; kriteria ini diuji mulai putaran topik berikutnya.

## Bobot: bikin kagum atau terasa penting (gerbang utama, semua channel)
Pemilik 2026-11-10, setelah melihat riset 002 Rendang dan seluruh antrean: *"informasinya nggak penting dan tidak membuat orang yang melihat
kagum atau merasa topik ini penting bagi mereka."* Skor H (bekal cerita) ternyata terlalu mudah diberi 3 oleh agen; topik "aturan/denda aneh di
negara X" lolos padahal reaksinya cuma "oh, gitu". Mulai sekarang setiap kandidat diuji **dua reaksi** sebelum diskor:

| Kode | Reaksi penonton awam | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|
| K | **Kagum** — "wah, kok bisa?!" | skala/akal/mekanisme yang bikin takjub dan bisa dilihat (manusia mengalahkan laut, kota di bawah tanah, tubuh melakukan hal luar biasa) | mengejutkan tapi kecil | sekadar aneh/unik | biasa |
| P | **Penting buat saya** — "waduh, aku harus tahu ini" | mengubah keputusan, uang, kesehatan, keselamatan, atau keyakinan **penonton Indonesia pada umumnya** (bukan hanya yang mau ke negara itu), atau membuat bangga/malu sebagai orang Indonesia | berguna untuk sebagian penonton (mis. yang akan ke luar negeri) | "menarik untuk diketahui" | tidak ada hubungannya |

- **Lulus bila K = 3 atau P = 3, dan K + P ≥ 4.** "Oh, lucu" atau "oh, gitu" = gagal, walau lucu dan walau skor rubrik tinggi.
- **Aturan, larangan, dan denda sendiri bukan kagum** — *revisi data 2026-11-11:* adat/kebiasaan aneh yang **langsung kebayang dan absurd** justru laku di Shorts (×1,19); yang lemah adalah aturan yang perlu dijelaskan dulu (001 denda berbasis gaji, ±80 views). Jadi: kebiasaan absurd yang terlihat boleh K2–3; aturan administratif tetap K1. Topik aturan baru lulus bila **alasan di baliknya** yang berbobot (sejarah, bencana yang
  pernah terjadi, mekanisme alam/tubuh) dan alasan itu yang jadi inti cerita, bukan kasus beritanya.
- **Bobot harus datang dari inti topik, bukan cangkokan.** Topik yang intinya lemah tidak lulus karena ditempeli fakta lain yang berbobot
  (2026-11-10: Rendang Australia v2 ditempeli kelinci, kodok tebu, PMK, keong mas → pemilik tetap menilai "tidak berbobot dan tidak penting", dibuang).
  Kalau inti cerita harus diganti supaya lulus, **ganti topiknya**, jangan dipertahankan.
- **Berita viral lama ≠ fakta baru.** Kalau inti cerita sudah ramai di media Indonesia, P/K dinilai dari sisi yang **belum** diberitakan.
- **Uji cepat:** tulis kalimat "Tahu nggak, …" lalu bayangkan dikirim ke grup WA keluarga. Balasan yang dicari: "Hah, serius?! 😱" (K) atau
  "Wah, makasih infonya" / diteruskan ke grup lain (P). Balasan "wkwk" saja = gagal.
- **Turis Apes:** bobot dulu, lelucon kemudian. Gerbang L (bahan lelucon) tidak boleh mengangkat topik yang gagal K/P; lelucon menempel pada fakta berbobot.
- Nilai K dan P ditulis dengan alasan satu kalimat; ini **penilaian agen**, jadi ditulis apa adanya dan diuji ulang lewat `/evaluasi` (retensi & share).

## Temuan dasar
- **Emosi berintensitas tinggi** (takjub, kaget, cemas, geram) membuat konten dibagikan; emosi pasif tidak. [B: Berger & Milkman, di `reports/Tema konten motion graphic storytelling.md`]
- **Taruhan (stakes) lebih penting daripada "keanehan".** Cek permintaan YouTube 2026-11-07 (`tools/cek_topik.py`):
  topik yang menyangkut bahaya, bertahan hidup, uang, tubuh, atau skala raksasa punya banyak video ≥ 1 jt views
  (bunker Swiss, Segitiga Bermuda, Derinkuyu, Darvaza, Point Nemo, tinggi orang Belanda, umur panjang Jepang).
  Keanehan ringan tanpa taruhan hampir semua < 50 rb (sauna Finlandia, marmut Swiss, permen karet Singapura,
  Kosta Rika tanpa tentara, kereta Jepang minta maaf). [B: data sendiri, sampel kecil]
- Aturan aneh baru laku kalau absurd **dan** ada konsekuensinya (Half as Interesting, nama bayi Islandia: 6,2 jt).
- Banyak channel faceless "fakta" ber-views puluhan: topik bagus tidak cukup tanpa eksekusi dan sudut segar.
- Rasa penasaran wajib dibayar lunas (lihat `naskah-dan-hook.md`).

## Rubrik skor (maks. 29)
| Kode | Kriteria | Skor | Bobot |
|---|---|---|---|
| A | **Celah "kok bisa"**: bisa dikatakan ≤ 8 kata dan orang langsung bertanya "kenapa?" | 0–3 | ×2 |
| B | **Taruhan**: bahaya, bertahan hidup, uang, tubuh, rekor/skala, atau ketidakadilan | 0–3 | ×2 |
| C | **Permintaan terbukti** (`cek_topik.py`, kueri EN + ID): 0 = semua < 50 rb · 1 = ada ≥ 100 rb · 2 = 1–2 video ≥ 1 jt · 3 = ≥ 3 video ≥ 1 jt | 0–3 | ×1 |
| D | **Jembatan ID**: ada pembanding di kehidupan penonton Indonesia ("kalau di sini…"). **2 hanya bila** ada keyakinan, kebiasaan, atau benda penonton ID yang bisa dibantah/dibuka di kalimat pertama | 0–2 | ×1 |
| E | **Jembatan EN**: relevan untuk penonton global (AS/UK/India/Filipina) | 0–2 | ×1 |
| F | **Bisa digambar 2D**: ada benda, peta, atau proses yang bisa dianimasikan (bukan cuma angka) | 0–2 | ×1 |
| G | **Sudut segar**: kita punya sudut/twist yang tidak dipakai video teratas di hasil cek | 0–2 | ×1 |
| H | **Bekal cerita** ("kenapa saya harus tahu ini?", lihat atas): 0 = trivia tanpa hubungan ke penonton · 1 = menarik tapi "terus kenapa?" · 2 = bisa diceritakan ulang dalam satu kalimat dan bikin orang lain kaget · 3 = itu **plus** berguna/mengubah cara melihat sesuatu di hidup penonton | 0–3 | ×2 |

**Ambang:** ≥ 23 produksi · 19–22 boleh kalau sudutnya diperkuat (naikkan B, G, atau H) · < 19 dibuang atau digabung
jadi episode kompilasi ("3 aturan hewan teraneh").

**Gerbang (lulus/gagal, di luar skor):**
1. **Fakta**: inti cerita punya ≥ 2 sumber kredibel (`riset-fakta.md`). Kalau inti ternyata mitos, topik hanya boleh
   tayang sebagai episode "MITOS/FAKTA".
2. **Kepatuhan** (`kepatuhan.md`): tragedi, masyarakat adat, agama, dan politik hanya dengan sudut hormat; tanpa sensasi.
3. **Jarak**: negara yang sama tidak muncul di dua episode berurutan; ≥ 3 episode jarak untuk satu negara.
4. **Belum pernah dibuat**: `python3 tools/cek_duplikat.py --topik "<topik>" --negara <iso2>`. Kalau sudah ada → ikuti "Topik ulang".
5. **Uji teman awam (channel ID)**: H ≥ 2. Topik dengan H ≤ 1 tidak masuk antrean ID walau total tinggi. (EN: H ≥ 1.)
6. **Bahan lelucon — channel komedi (Turis Apes)**: nilai **L 0–3** di luar total 29, lulus **L ≥ 2**.
   0 = tragedi/korban jiwa atau tak ada yang bisa ditertawakan (✗humor) · 1 = lucu hanya karena "aneh", butuh mikir/hitungan, atau
   sasarannya Om Apes saja · 2 = ada **situasi Om Apes** yang jelas (di mana, sedang apa, apa sialnya) **dan** satu sambungan ke kebiasaan/kondisi
   sehari-hari di Indonesia yang aman · 3 = itu **plus** premis yang bisa dijabarkan 2–3 contoh konkret dan punchline tanpa mikir
   (mis. Finlandia: "lampu kuning? gas. sein kiri? belok kanan"). Aturan lelucon lengkap: `channels/dunia-negara/turis-apes/profile.md`.
   Di antrean Turis Apes, urutan = total skor, lalu L sebagai penentu bila selisih ≤ 2.
7. **Bobot (semua channel)**: K = 3 atau P = 3, dan K + P ≥ 4 (bagian "Bobot" di atas). Dinilai **sebelum** gerbang 6 (dan sesudah gerbang 8).

8. **Jangkar akrab (channel ID, gerbang paling awal)** — pemilik 2026-11-11 setelah 003 Belanda dibuang: *"topik yang dibahas kurang menarik dan
   tidak familiar dengan orang Indo sehingga orang awam … rasa ingin tahunya rendah, cenderung skip"*. Rasa penasaran = **yang dikenal, lalu dibalik**;
   yang asing dijelaskan dengan yang asing = skip. Nilai **J 0–3**, lulus **J ≥ 2**, dinilai **sebelum** gerbang 7:
   - 3 = kalimat pertama hook memuat benda/merek/makanan/uang/kebiasaan yang dipakai hampir semua orang Indonesia (Indomie, nasi padang, bensin,
     motor, HP, gaji UMR, mudik, harga beras) **atau** Indonesia sendiri, lalu dibalik ("di Nigeria Indomie dikira makanan asli")
   - 2 = negara/tempat yang akrab bagi awam (Jepang, Korea, Malaysia, Singapura, Arab Saudi/Makkah, China, Amerika, Australia, Thailand) + urusan hidup
     yang jelas (uang, makanan, kerja, aturan yang bisa kena kamu)
   - 1 = negara asing yang jarang dibicarakan, tapi angka/gambarnya langsung kebayang tanpa konteks (Zimbabwe 100 triliun) — hanya lolos bila K = 3
     **dan** penonton tidak perlu belajar istilah baru dulu (polder, tanggul laut = istilah baru → 003 gagal)
   - 0 = asing **dan** perlu penjelasan sebelum terasa menarik
   **Yang wajib akrab itu objeknya, bukan negaranya** (pemilik 2026-11-11): jangkar boleh (a) hal Indonesia, (b) **objek terkenal sedunia** yang semua orang
   sudah bisa bayangkan (piramida, Tembok China, Menara Eiffel, Patung Liberty, Titanic, Burj Khalifa) = J 2, atau (c) **pengalaman semua orang**
   (puasa, tidur, makan, uang, HP, tubuh) = J 2–3. Fakta yang jauh didekatkan dengan **ukuran akrab**: "setinggi dua Monas", "seharga 10 ribu bungkus Indomie".
   **Tes warung:** ceritakan topiknya dalam satu kalimat ke tetangga yang tidak suka "konten edukasi". Reaksi "Masa sih?!" = lulus; "Oh… terus?" = buang.
   Tes ini memakai kata sehari-hari (bukan nama tempat/istilah) dan menyebut **satu angka atau gambar yang langsung kebayang**.
   Topik asing yang berbobot tapi J < 2 → cari pintu masuk Indonesia yang **jadi inti** (Belanda di bawah laut → "Jakarta tenggelam"), bukan cangkokan.

## Isi harus menarik (panduan, bukan gerbang)
Permintaan pemilik 2026-11-07: topik sebaiknya tidak sekadar trivia yang sudah beredar di kompilasi "fakta unik", tapi
**jangan terlalu ketat — yang penting isinya menarik**. Pegangan praktis:
- Tiap episode punya minimal satu momen **"oh, ternyata…"** (mekanisme, konteks, atau twist yang jarang dijelaskan), dibayar di naskah.
- Topik populer tetap boleh; cari sudut yang lebih dalam dari video teratas (kriteria G), jangan sekadar mengulang mereka.
- Tidak ada skor wajib: kalau ragu, pilih yang lebih seru diceritakan.

## Topik per channel
- **Sejak 2026-11-09 hanya channel ID aktif** (EN diarsip). Kriteria E (jembatan EN) & ambang EN tidak dipakai; topik eks-antrean EN di bank topik dinilai ulang untuk penonton ID.
- (lama) Default: topik ID ≠ EN walau pilar & seri sama.
- **Objeknya harus menarik bagi penonton channel itu** — tujuan akhirnya tetap memberi wawasan, jadi topik asing boleh.
  Objek bisa menarik karena salah satu dari ini:
  1. **familiar** (penonton sudah kenal tempat/benda/merek/tokoh/pengalamannya, lalu diberi sisi yang belum mereka tahu); atau
  2. **memikat dengan sendirinya** walau asing: tontonan visual (api biru, danau merah), taruhan (bahaya, uang, nyawa),
     absurditas, atau rekor — yang bisa ditangkap dalam satu kalimat hook tanpa perlu tahu konteksnya dulu.
  Yang dihindari: objek asing **dan** datar bagi penonton itu (perlu penjelasan panjang sebelum terasa menarik).
- Satu topik untuk dua channel boleh bila D = 2 **dan** E = 2 dan sudutnya cocok untuk keduanya.
- Topik satu channel: isi D **dan** E dengan nilai jembatan pasar sasaran (dihitung dua kali), cek permintaan dengan kueri bahasa itu.
- **Bawa pemenang menyeberang:** topik yang performanya bagus di satu channel (`/evaluasi`) → kandidat untuk channel lain,
  dengan sudut, contoh, dan narasi baru (cek_duplikat membandingkan per bahasa, jadi tidak dianggap daur ulang).

## Topik ulang
Topik yang sudah tayang **boleh dibuat lagi** (mis. karena performanya bagus), asal bukan konten daur ulang:
- Isi di `meta.json`: `"ulang_dari": "<NNN-slug lama>"`, `"sudut_baru": "<apa yang beda: sudut, fakta baru, format>"`.
- Narasi ditulis baru (kemiripan 3-gram kata < 35% dengan episode mana pun), hook dan adegan pembuka beda.
- Visual baru: adegan `src/` tidak boleh identik, tata letak ≤ 50% sama, ikon ≤ 30% sama; musik sebaiknya beda.
- Disarankan jarak ≥ 30 episode dan seri lain (mis. tempat sampah Jepang dari CN → AT "aturan teraneh").
- `tools/produce.sh` menjalankan `tools/cek_duplikat.py` otomatis; GAGAL memblokir render penuh (laporan: `renders/duplikat.md`).

## Proses
1. Tulis kandidat sebagai **satu kalimat janji** + **satu kalimat bekal** ("besok penonton cerita: …") ("Swiss punya bunker nuklir untuk seluruh penduduknya. Kenapa?")
   + (opsional) momen "oh, ternyata" yang akan dibayar di naskah.
2. Jalankan `python3 tools/cek_topik.py "<kueri EN>" "<kueri ID>"`. Catat median dan jumlah video ≥ 1 jt.
   Lihat judul teratas: kalau satu sudut sudah dipakai video ≥ 1 jt, cari sudut lain (G).
3. Beri skor di `bank-topik.md` pilar. Skor dari data, bukan selera.
4. Susun antrean mengikuti pola tayang seri pilar (`rencana-konten.md`; Dunia & Negara: rotasi bergantian), **3 topik ≥ 23 per seri per channel**; sisanya di baris "Cadangan".
5. Setelah tayang, bandingkan views & retensi dengan skor. Sesuaikan bobot rubrik tiap evaluasi 1–2 bulan.

## Riwayat perubahan
- 2026-11-11 — gerbang 9 kategori, Cs dari `cek_topik --pendek`, bahaya pengali, tanpa "MISTERI" di judul (pemilik 2026-11-11: "apakah pencarian topik tidak ada improvisasi dari hasil riset jika ada reset bank topiknya dan cari lagi"; `reports/Topik penahan penonton brainrot.md`).
- 2026-11-11 — "Data dulu, aturan menyesuaikan": gerbang selain fakta & kepatuhan = hipotesis; peta kategori dari riset; adat absurd yang kebayang tidak otomatis K1; misteri murni lemah di Shorts, hanya hibrida "terpecahkan" (pemilik: "seharusnya aturan kita yang menyesuaikan data … saya juga pemula"; riset `reports/Topik penahan penonton brainrot.md`).
- 2026-11-11 — gerbang 8: jangkar = objek akrab (Indonesia, objek terkenal sedunia, pengalaman semua orang) + ukuran akrab (pemilik: "kalau misal faktanya tidak terikat di indonesia bagaimana").
- 2026-11-11 — gerbang 8 jangkar akrab (J ≥ 2) + tes warung, dinilai paling awal (pemilik setelah 003 Belanda dibuang: topik "kurang menarik dan tidak familiar dengan orang Indo … cenderung skip").
- 2026-11-10 — bobot dari inti topik, bukan cangkokan; topik lemah diganti, bukan ditambal (pemilik: "buang yang rendang australia kenapa masih dipakai kan faktanya tidak berbobot dan tidak penting").
- 2026-11-10 — gerbang 7 bobot: K (kagum) / P (penting buat saya), aturan/denda bukan kagum, bobot sebelum lelucon (pemilik 2026-11-10: "informasinya ngga penting dan tidak membuat orang yang melihat kagum atau merasa topik ini penting bagi mereka").
- 2026-11-10 — gerbang 6 bahan lelucon (L 0–3, lulus ≥ 2) untuk Turis Apes (pemilik 2026-11-10: "riset topiknya pasti berbeda sekarang" → "gass").
- 2026-11-09 — fokus channel ID; kriteria EN tidak dipakai (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — D dipertajam (keyakinan/kebiasaan yang bisa dibantah), uji judul "kita" (riset struktur konten; pemilik "implementasikan").
- 2026-11-09 — "Kenapa saya harus tahu ini?": kriteria H bekal cerita (×2, maks. 29, ambang 23), gerbang uji teman awam untuk ID, pola topik untuk awam (pemilik: topik video percobaan "terlalu random" bagi awam Indonesia; ingin penonton merasa ilmunya bertambah dan menceritakannya ke orang lain).
- 2026-11-08 — antrean 3 topik per seri per channel (pemilik).
- 2026-11-07 — prinsip "objeknya harus menarik" (familiar ATAU memikat dengan sendirinya) (pemilik: "gunakan topik yang familiar juga", lalu "tidak semua berlaku gitu … objeknya saja dipastikan harus menarik").
- 2026-11-07 — "Topik per channel": default ID ≠ EN, D/E untuk topik satu channel, bawa pemenang menyeberang (pemilik).
- 2026-11-07 — panduan "Isi harus menarik" (pemilik: topik menambah wawasan; lalu dilonggarkan: "jangan terlalu ketat dan pastikan saja isinya menarik").
- 2026-11-07 — gerbang 4 + "Topik ulang" + `tools/cek_duplikat.py` (pemilik: cek short sudah pernah dibuat; boleh diulang dengan narasi & visual beda).
- 2026-11-07 — langkah 4 mengikuti pola tayang seri per pilar (permintaan pemilik).
- 2026-11-07 — dibuat: rubrik + data cek permintaan (permintaan pemilik: "pastikan topik menarik").
