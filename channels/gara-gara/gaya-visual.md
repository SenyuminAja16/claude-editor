# Gaya visual & suara — Gara-Gara (keputusan pemilik 2026-11-13)

## Visual: 3D detail bergaya kartun (acuan: Feedz)
Acuan: Feedz "Sepuluh tahun ditertawakan, satu malam menyelamatkan semuanya" (YouTube Shorts -WCcuX5lK60). Jangan meniru tokoh, merek, atau tanda airnya.
- **Set penuh, tidak ada bidang kosong.** Setiap adegan punya latar lengkap: bangunan, perabot, benda kecil (ember, lentera, tali, peti), tanaman, hewan kecil.
- **Suasana ikut cerita.** Cuaca (hujan, abu, kabut), jam (pagi hangat, malam berlentera, badai gelap), dan warna cahaya berubah sesuai beat.
- **Tokoh:** kepala bulat besar, mata besar ekspresif, badan kecil, kulit sawo matang untuk tokoh Nusantara. Bahan kayu, kain, dan logam bertekstur ringan, pencahayaan hangat dengan bayangan lembut.
- **Kamera bergerak di dalam set:** menyusuri, mendekat ke wajah, close-up tangan/benda, sudut rendah untuk momen besar. Aturan lengkap di bagian "Kamera" di bawah.
- **Teks layar (revisi 2026-11-13, pemilik: kata kunci kapital terasa kaku):** frasa pendek 2–5 kata yang ikut waktu narasi, huruf biasa, Plus Jakarta Sans 800. **Beda per jalur (pemilik 2026-11-12):** **video panjang** = kata yang sedang diucapkan menyala kuning #FFD43B dan sedikit membesar (×1,1), teks putih bergaris gelap, kata kunci jingga (`GAYA_TEKS=frasa`). **Short** = teks putih bergaris navy #1D3557 (9 px), kata yang sedang diucapkan di **stabilo kuning #FFE66D** (kotak sudut tak rata, huruf jadi navy), kata kunci jingga #FF8A2A (pemilik pilih stabilo + Jakarta dari 3 contoh; kuning membesar tenggelam di latar terang). 72 px, baris bawah teks di y ±1370. Contoh: `videos/S001-cairan-100-ml/composition/rakit.py` (`GAYA_TEKS`). Frasa tidak boleh berakhir di kata depan, kata sambung, angka, atau awal nama. Angka ditulis digit ("27 kilometer").
- **Label tanggal-lokasi milik sendiri (revisi 2026-11-13, pemilik: kotak waktu terlalu mirip Feedz):** label kertas tag barang dengan tali merah, tanggal huruf serif Fraunces, hari/jam dan lokasi huruf mesin tik Courier Prime, ikon pin merah. Label turun berayun di awal babak, tinggal ±5 dtk, lalu naik pergi; muncul lagi hanya bila waktu atau tempat berganti. Bukan kotak gelap yang menetap di pojok.
- **Hormat pada korban (revisi pemilik 2026-11-22):** tanpa darah, luka, atau jasad terbuka. **Jasad yang ditutupi kain, terpal, atau jerami boleh** dan dianjurkan bila naskah menyebut korban, supaya penonton ikut masuk ke ceritanya (lihat "Adegan = isi naskah" di bawah).
- **Peta = alat bantu, bukan konsep utama (disetujui pemilik 2026-11-13).** Cerita tetap lewat adegan dan tokoh. Peta dipakai hanya bila penonton perlu paham *di mana*, *seberapa jauh*, atau *bagaimana sesuatu menjalar*. Bentuknya diorama 3D di atas meja kayu (relief daratan, laut bertekstur, label kertas kecil, lampu hangat), bukan peta datar. Satu peta ±5–10 dtk, kira-kira paling banyak 1 menit per video panjang. Bila sesuatu bisa ditunjukkan lewat tempat, benda, atau tokoh (kampung yang lampunya padam, tangan kapten menulis), pakai adegan.
- **Alat:** Blender 4.5 (EEVEE) untuk adegan 3D, render `blender -b --gpu-backend vulkan -P <adegan>.py` agar memakai NVIDIA. Pustaka bersama `tools/b3d/kit.py` (bahan kayu/papan/kain, peti, tong, tali, lentera, kamera, bloom) dan `tools/b3d/tokoh.py` (tokoh rig v2, lihat bagian "Tokoh"). Semua aset dibuat dari primitif lewat skrip (milik sendiri). Teks dan kotak waktu dirakit setelahnya. Contoh lengkap: `videos/L001-krakatau-1883/uji-3d/`. Frame render disimpan di `tools/.cache/b3d/<adegan>/` (diabaikan git), **bukan /tmp** (/tmp = RAM 7 GB, penuh di tengah render 1080p). Render ulang sebagian: `--anim --range 461,923`. **Render produksi di Colab G4** (pemilik 2026-11-12) lewat Colab CLI: ±1 dtk/frame, hasil identik dengan laptop (uji PSNR ±76 dB); laptop jadi cadangan tanpa pengaturan ulang. Bandingkan hasil dengan `tools/b3d/bandingkan.py`.

## Upgrade visual 2026-11-21: lebih hidup, berlapis, cahaya bersumber, kamera aktif (Short **dan** video panjang)
Keputusan pemilik 2026-11-21. Acuan cara kerja: Shorts **@kononkatanyaya** dan "Miesteri" **Adz & Nay** (Instagram DfzQIgkSHI6).
**Ini prinsip gaya, bukan aturan baku dan bukan meniru** (pemilik 2026-11-21: "bukan berarti visualnya dimiripkan atau overfitting… meniru gaya
visual mereka dan disesuaikan dengan niche dan channel kita"). Yang kita ambil adalah *cara* mereka membuat gambar terasa hidup: kedalaman, cahaya,
suasana, dan kamera. Set, tokoh, warna, dan tema tetap milik kita: tokoh 3D kartun Jarum Sejarah, cerita sejarah sebab-akibat dari berbagai
era dan negara (teater Chicago 1903, kokpit 2015, kampung Indonesia, kantor modern). Kusam dan ramai dipakai bila tempatnya memang begitu
(pasar, gang, gudang, kapal tua). Tempat bersih (bandara, kabin pesawat, kantor, lab) tetap bersih, tapi diberi kedalaman, cahaya, dan
detail kecil. Angka di bawah hanya patokan: pilih yang membuat adegan itu lebih jelas dan menarik, lewati yang tidak cocok.
Tokoh 2D datar dan potongan sudah diuji dan ditolak. Uji acuan: `uji/upgrade-visual/` (gang pasar sore 12,5 dtk, malam lewat celah gedek).
Alat: `tools/b3d/suasana.py` (dipakai sesudah `kit`/`tokoh`).

1. **Tokoh lebih halus:** `tokoh(..., halus=True, garis=0.014–0.016)` untuk semua tokoh baru. Pinggul bergoyang dan berat badan pindah saat
   jalan, badan atas berputar, siku dan tangan terseret, antisipasi sebelum pose besar. **30 fps + motion blur:** `mode_halus(30)` sesudah
   `setup_render`. `FPS = 30` di umum.py, `data-fps="30"` di rakit, dan `fps` ikut ke `shots.json`/`shots-rencana.json`.
   Video lama tetap 24 fps dan `halus=False`, jadi render ulang tetap sama.
2. **Tekstur yang sesuai tempat, bukan warna polos:** dinding, lantai, atap, dan kayu memakai `mat_foto(nama, "<AssetId>", skala, kotor=…,
   kotor_bawah=…, lumut=…, tint=…)` dari `library/tekstur/` (CC0 ambientCG). Seng memakai `mat_seng(nama, karat=…)`. Tempat tua atau umum diberi noda,
   kotor di kaki tembok, karat, atau lumut. Tempat modern yang bersih cukup diberi pantulan, sambungan panel, dan sedikit aus.
3. **Tiga lapis (usahakan di sebagian besar shot):**
   - **depan:** tiang, dahan, kanopi, benda tergantung, kusen, atau celah dinding, menutupi 5–20 % tepi bingkai dan buram oleh DOF;
   - **tengah:** tokoh dan benda inti;
   - **belakang:** atap bertumpuk, siluet kota, pohon, dan langit, yang berkabut.
   Bangun set lebih luas dari bingkai (zona aman HP). Kit properti: `lapak`, `rumah(emper=…)`, `atap_seng`, `terpal`,
   `tiang_listrik`+`kabel`, `kelapa`, `pisang`, `jemuran`, `ember`, `karung`, `galon`, `keranjang`, `gedek`, `teplok`, `obor`.
4. **Membingkai lewat sesuatu (sesekali, bila cocok dengan ceritanya):** mengintip lewat celah dinding, gedek, atau tirai, lewat pintu atau jendela yang
   terbuka, dari balik rak, dahan, atau kerumunan, atau dengan benda tergantung di depan lensa. Ini lapisan depan paling efektif (acuan Adz & Nay).
5. **Cahaya bersumber dan suasana ikut cerita:**
   - Usahakan sumber cahaya terlihat: matahari rendah, bulan, obor, teplok, bohlam, layar, atau pintu terang.
     Sisi lain dibiarkan gelap; jangan terang rata.
   - Atmosfer: `langit(jam)`, `kabut()` berlapis (gang/ruang + jauh), `kabut_rendah()` di atas tanah, dan `debu()` atau `kunang()` di sorot cahaya.
   - Grading per adegan dengan `grade(vinyet=0.3–0.5, hangat=…)`: malam biru, interior hangat, senja jingga, mendung pucat.
6. **Kamera aktif:**
   - Pembuka tempat dari udara atau tinggi.
   - Sudut rendah untuk momen besar, sedikit miring (roll 0,04–0,08) saat tegang.
   - Kamera tidak pernah diam: dorong, geser, atau getar tangan.
   - **Pindah fokus** (DOF) dari benda ke tokoh.
   - **Sisipan close-up tekstur/benda** (seng bergetar, tetes air, tangan) di antara shot sedang.
   - Tetap ikut kaidah "Kamera" di atas (ukuran shot, garis 180°, potong ≥20 %/30°).
7. **Figuran:** tempat umum (pasar, jalan, stasiun, kantor, kabin pesawat) biasanya ada orang lain dengan kegiatan kecil (menawar, jalan, duduk) yang
   tidak serempak (`hidup`, `kedip_acak`, `pose` berkala). Mereka buram di latar dan tidak mencuri fokus.
8. **Teks (lanjutan gaya Short/panjang yang sudah ada):** teks tetap ikut kata narasi. Bila narasi mengutip ucapan orang, boleh
   **label penutur kecil** di atas teks ("— PILOT —"), huruf mesin tik kecil, sekali per kutipan.
9. **Biaya:** set seberat ini ±2–4 dtk/frame di Colab G4 (ukur di video pertama dan catat di `render-colab.md`). Uji gambar diam di laptop
   (540×960, 16–24 samples) sebelum render apa pun, plus cek `--tabrakan` seperti biasa.

## Adegan = isi naskah & warna lebih hidup (pemilik 2026-11-22, Short dan video panjang)
Masukan sesudah S009: detail visual sudah oke, tapi (1) **warnanya kurang hidup** dan (2) **adegan kadang tidak menunjukkan yang dibacakan**:
saat narasi menceritakan pembajakan 11 September, storyboard malah memperlihatkan keluarga menonton berita, jadi kejadiannya kurang terbayang.
- **Tunjukkan kejadian yang sedang dibacakan, secara langsung.** Narasi bilang mesin mati → tampilkan mesinnya padam (pendar hilang, jarum turun,
  asap/abu masuk). Narasi bilang pesawat dibajak → tampilkan kabin/kokpit saat itu, bukan orang menonton TV. Narasi bilang orang terjebak → tampilkan
  pintu dan kerumunan yang terjebak. Penonton, reporter, atau "orang yang mendengar kabar" hanya dipakai bila naskah memang sedang membicarakan mereka.
- **Jangan sekadar tokoh berdiri/berekspresi.** Tiap shot memperlihatkan aksi atau benda yang disebut di kalimat itu (mesin, pintu, abu, air, api,
  dokumen yang ditandatangani). Mekanisme teknis diperlihatkan pada bendanya (potongan mesin, abu meleleh di turbin), bukan hanya diagram.
- **Korban:** bila naskah menyebut korban tewas, boleh memperlihatkan jasad yang **ditutupi kain/terpal/jerami** (deretan tubuh tertutup, kaki
  bersepatu menyembul paling jauh), petugas & keluarga di sekitarnya. Tetap tanpa darah, luka, wajah jasad, atau rincian cara tewas.
  Tetap tanpa wajah/glorifikasi pelaku dan tanpa rincian senjata/bom (memori visual ledakan).
- **Berlaku sampai hasil render, bukan cuma di storyboard (pemilik 2026-11-22: "nanti visual videonya juga scenenya benar-benar menampilkan sesuai naskah").** Set 3D harus benar-benar membangun aksinya (mesin yang padam bergerak, asap yang merembes, abu yang meleleh), bukan tokoh berdiri di set dengan properti diam. **Cek wajib:** di uji gambar diam dan di `lembar_qa` sesudah render, tiap shot dibandingkan dengan kalimat narasinya ("apakah penonton yang mendengar kalimat ini melihat kejadian itu?"); shot yang hanya memperlihatkan tokoh/latar tanpa kejadiannya diperbaiki sebelum diserahkan.
- **Warna lebih hidup:** `grade(..., hidup=0.25–0.3)` untuk semua video baru (saturasi naik, kontras naik; `hidup=0` = render lama tetap sama).
  Malam tetap biru tapi tidak kelabu, api & lampu jingga menyala, langit siang biru jenuh. Pemisah warna depan–belakang jelas (hangat vs dingin).
  Uji gambar diam dulu; bila kulit tokoh jadi terlalu jingga/merah, turunkan `hangat`, jangan `hidup`.

## Kamera (kaidah layout, 2026-11-13; pemilik: beberapa shot terlalu dekat)
Sumber: kiat layout Arem Kim (Sony Pictures Imageworks) di CG Channel, kaidah layout animasi umum.
- **Urutan ukuran shot per beat:** buka dengan shot lebar (tempat & waktu), lalu sedang (kelompok bereaksi), baru dekat (satu wajah/tangan) untuk momen emosi. Shot dekat maksimal sepertiga shot dalam satu babak.
- **Lensa:** lebar 14–28 mm untuk tempat dan sudut rendah, 35–40 mm untuk kelompok, 45–55 mm untuk wajah setinggi dada. Jangan wajah memenuhi layar dari bawah.
- **Bingkai:** sisakan ruang kepala secukupnya, ruang ke arah pandangan tokoh, jangan memotong di leher atau sendi.
- **Garis 180°:** kamera tetap di satu sisi garis pandang tokoh ↔ benda yang dilihat. Shot balik (dari belakang tokoh ke benda) boleh di sepanjang garis itu.
- **Potong:** ukuran subjek berubah ≥20 % atau sudut ≥30° dari shot sebelumnya, dan lensa berbeda. **Jangan memotong antara dua sudut dekat dari benda yang sama**
  (Krakatau v1 detik 6: jam saku → jam saku sedikit bergeser = lompatan yang bikin pusing, pemilik 2026-11-13). Pilih: satu shot yang bergerak pelan, atau larut (`transisi larut`), atau ganti ukuran shot dengan jelas.
- **Benda terang di close-up (jam saku Krakatau v1 "silau, jamnya tidak kelihatan"):** muka putih + bloom + DOF tebal = putih rata. Pakai muka krem/gading
  bertekstur, angka & jarum gelap kontras, bloom rendah untuk shot itu, dan fokus tajam di muka benda (DOF tipis hanya di latar). Uji gambar diam di Colab dulu.
- **Gerak:** kamera bergerak sesudah tokoh bergerak (beberapa frame), dorongan kamera berakhir di mata. Getar tangan halus (noise) untuk kamera di geladak/darat.
- **Lapisan:** latar depan (pagar, tali, peti) – tokoh – latar jauh. Cek setiap shot dengan gambar diam: tidak ada benda besar menutupi wajah, tidak ada bidang langit kosong tanpa tokoh atau benda.
- **Shot sambaran/puncak:** sudut rendah lebar dengan tokoh di bagian bawah bingkai, bukan langit kosong.
- **Variasi (pemilik 2026-11-18, S006 "monoton"):** makin panjang video, makin banyak latar; jangan menumpuk penjelasan di satu set. Patokan Short: `series/shorts.md` → "Variasi latar & sudut" (≥1 latar per ±15 dtk, satu latar ≤25% durasi, tiap shot ganti ≥2 dari ukuran/ketinggian/arah).

## Transisi & tempo gambar (pemilik 2026-11-13, Krakatau v1: "tidak ada transisi", "loh dah ganti waktu lagi")
v1 punya 48 ganti set dalam 9,5 mnt (5/mnt; menit 2:22–3:32 bolak-balik tiap 3–6 dtk), semuanya potong langsung. Menit 7 (shot ±6 dtk, sedikit ganti set) dinilai pas.
- Angka di bawah = titik awal (`suara.json` → `patokan_panjang`, evaluasi ulang setelah 3 video).
- **Ganti set ≤2,5/mnt**, rata-rata shot ≥4,5 dtk per menit (6–7 dtk di bagian bercerita), tidak bolak-balik A→B→A dalam 30 dtk.
- **Setiap pindah tempat/waktu:** shot pembuka lebar tempat baru (±3–4 dtk, kamera pelan) + label tanggal-lokasi + transisi masuk di `shots-rencana.json`:
  `"transisi": {"jenis": "larut", "dtk": 0.8}` untuk pindah tempat di hari yang sama · `"gelap"` 1,0–1,6 dtk untuk lompatan waktu/akhir babak ·
  `"putih"` hanya untuk kilatan ledakan. Kilat putih penuh layar hanya sekejap (≤0,12 dtk), jangan latar putih yang bertahan (S002, pemilik 2026-11-15: "background putih kurang enak dilihat"). Untuk merangkum beberapa ledakan, pakai beberapa ledakan berdampingan dalam satu bingkai (S002 shot 2a: 3 kolom, tanpa efek suara). Potong langsung hanya di dalam satu tempat.
- **Suara mendahului gambar (J-cut):** di shot bertransisi, suasana tempat baru masuk lebih dulu (larut 0,8 dtk; gelap di tengah celup) dan suasana lama
  memudar sepanjang transisi; kita mendengar sesuatu dulu baru menoleh. Otomatis lewat alat bersama `tools/j_cut.py` (dipanggil `composition/rakit.py`, membaca `transisi` di shots-rencana.json;
  contoh pemakaian di rakit Krakatau). Potong keras kejutan di video panjang tidak diberi jembatan suara.
  **Short** (selalu potong keras): suasana tempat baru masuk 0,3 dtk sebelum potongan ganti tempat, `j_cut(None, potong_keras=POTONG_KERAS)`
  — contoh `videos/S001-cairan-100-ml/composition/rakit.py` (`J_CUT`, `MASUK_SET`).
- **Ketegangan → pelepasan:** di bagian `Tempo: rapat` shot boleh memendek bertahap (rata-rata ≥3,5 dtk); sesudah puncak, pelepasan = shot lebar,
  panjang (≥5,5 dtk), kamera pelan. Kontras inilah yang membuat puncak terasa.
- **Lompatan besar (1883 → masa kini):** gelap ±1,5 dtk + hening narasi, lalu shot pembuka masa kini yang pelan. Bukan potongan langsung.
- **Rencana:** `storyboard_data.py` menulis `shots-rencana.json` lewat `tools/rencana_shot.py` (`TRANSISI = {"9a": ("larut", 0.8)}`, `EKOR_BEKU`);
  alat itu memperingatkan ganti set tanpa transisi, adegan `[Pindah]` tanpa shot bertransisi, dan shot pembuka < 3 dtk.
- **Alat:** `python3 tools/sambung_latar.py <folder-video> --seg <folder seg> --keluar composition/assets/video/latar.mp4` menyambung seg per shot
  dengan transisi itu (durasi total tetap, narasi tetap sinkron; `"ekor_beku": true` untuk shot yang frame terakhirnya bocor). `--cek` = cek kelengkapan saja.
  Cek angka-angkanya dengan `python3 -I tools/cek_tempo.py <folder-video>`.
- Larut saat ini = frame terakhir shot sebelumnya memudar di atas shot baru. Larut dengan kedua shot bergerak butuh frame tambahan dari Blender (belum ada, rancang bila diperlukan).

## Tokoh (rig v2, `tools/b3d/tokoh.py`, 2026-11-13; pemilik: tokoh kaku dan ekspresi datar)
- Wajah: kelopak mata (kedip, menyipit, melotot), pupil yang melirik, alis naik/turun/miring, mulut berbentuk (senyum, sedih, buka, o, meringis). Ekspresi siap pakai: netral, senyum, khawatir, takut, kaget, jijik, tegang, fokus, meringis, terpana.
- Badan: tulang punggung, siku, lutut, telapak + jempol, garis tepi kartun.
- **Akting:** setiap tokoh punya kegiatan sebelum peristiwa (menggulung tali, mengobrol, memberi aba-aba), lalu bereaksi **tidak serempak** (selisih 0,2–0,6 dtk), mata melirik sebelum kepala menoleh, pose dengan overshoot lalu mengendap, kedip acak, napas dan goyang halus sepanjang shot. Refleks kaget di setiap sambaran/ledakan.
- Fungsi: `tokoh()`, `ekspresi()`, `lihat()`, `pose()`, `putar()`, `jalan()`, `kaget()`, `hidup()`, `kedip_acak()`.
- **Cek arah jalan (pelajaran Short 001, 2026-11-13: penumpang 7c berjalan mundur):** tokoh menghadap −Y saat rotz=0, jadi berjalan ke +X butuh rotz=+π/2, ke −X butuh −π/2. Tolehan `lihat()` dari shot sebelumnya terbawa: luruskan di awal shot. Sebelum render produksi, lihat 3 frame (awal/tengah/akhir) setiap shot yang ada tokoh berjalan.

## QA visual sebelum diserahkan (wajib, 2026-11-13; pemilik: "kenapa banyak yang salah render")
Pelajaran Short 001: penyidik/operator/botol hilang, tirai melayang, penumpang jalan mundur, pose meloncat di awal shot, dan 9 shot tidak sesuai storyboard lolos karena QA hanya satu gambar diam per set + animatik kasar. Mulai sekarang, untuk setiap video (Short maupun panjang):
1. **Storyboard:** tabel shot dengan kolom pertama `#` (atau Shot/ID) yang namanya sama dengan id shot di skrip adegan (`S3` = `3` dianggap sama). Skrip adegan memanggil `simpan_shots(OUT, SHOTS, akhir_detik, FPS)` (`tools/b3d/kit.py`) → `shots.json` di folder render.
1b. **Cek tabrakan (wajib sebelum render apa pun, 2026-11-15; pemilik: "objeknya bertabrakan dan tembus"):** `blender -b -P 3d/adegan_x.py -- --set S --tabrakan --langkah 2 --out DIR --res 270x480` per set (`tools/b3d/tabrakan.py`, beberapa detik, tanpa render). Melaporkan per shot yang terlihat kamera: tokoh/benda saling tembus (dalam cm), tokoh **jalan mundur/menyamping**, bagian bergerak di bawah tanah, kamera di dalam benda. Perbaiki semua temuan ≥ ±5 cm atau yang mengenai tokoh. Boleh diabaikan: puing ledakan, roda/kaki di bidang lantai tipis (angka ratusan cm terhadap bidang tidak bermakna), tangan bertumpu di meja ≤ 3 cm, langkah samping yang disengaja (satpam bercermin kolong). Arah hadap tokoh: rz 0 menghadap −Y → `rotz = atan2(dx, −dy)`. Jangan pakai `hash()` untuk variasi (acak per proses Blender; job paralel jadi berbeda). Skrip adegan baru wajib punya kait `--tabrakan` di `selesai()` (salin dari `videos/S002-satpam-mal/3d/umum.py`). Komposisi: cek sintaks setiap `<script>` (`node -e "new Function(src)"`), karena `hyperframes check` tidak menangkap komentar Python `#` yang bocor ke JS.
2. **Uji kecil dulu:** render resolusi rendah (mis. 540x960 / 960x540, samples 16) seluruh video, jalankan langkah 3 padanya. Bug kode (benda hilang, melayang, arah terbalik, pose meloncat) harus ketahuan di sini, bukan setelah render penuh.
3. **QA 3D per shot:** `python3 tools/b3d/lembar_qa.py VIDEO storyboard.md tools/.cache/b3d/<adegan>/qa-vN --shots <folder render>/shots.json` → satu lembar per shot (frame tiap ±0,5 dtk + teks storyboard + 6 butir cek) dan `qa.md`. Video dibaca sekali; setiap frame diukur, jadi **lonjakan antar-frame** (benda muncul/hilang sekejap, kedip, pose/kamera meloncat) ditandai bingkai merah lengkap dengan frame sebelumnya, walau jatuh di antara sampel. Juga frame hitam, shot beku, jumlah frame, shot tanpa storyboard. Short ±15 dtk, video 10 menit ±1 menit. Frame setengah resolusi di `qa-vN/frames/` untuk diperbesar.
4. **QA video akhir:** `python3 tools/qa_render.py renders/<video>.mp4` (spesifikasi, kenyaringan −14 LUFS, puncak, **lonjakan suara** = efek lebih keras dari narasi, hening, frame hitam, durasi sesuai seri) dan `python3 tools/qa_teks.py renders/<video>.mp4 composition/assets/video/latar.mp4 <folder qa>/teks` (satu gambar tiap teks/label berganti; peringatan teks mepet tepi, **masuk zona tombol/UI platform**, latar tidak sinkron).
5. **Lihat setiap lembar, isi setiap baris `qa.md` dan `qa-teks.md`** (✅/❌ + catatan frame); dengarkan setiap detik yang ditandai lonjakan suara. Tidak boleh dilewati karena tampak mirip versi sebelumnya. Setelah render ulang sebagian: `lembar_qa.py --shot 3a,4a` untuk shot itu **dan** tetangganya, lalu langkah 4 lagi.
6. **6 butir cek 3D:** semua tokoh/benda storyboard terlihat dari awal sampai akhir · aksinya benar-benar terjadi dan terbaca · arah jalan/hadap benar · tangan menyentuh benda, tidak ada yang menembus/melayang · tepi bingkai bersih (tanpa potongan wajah/benda raksasa, tanpa lantai kosong luas) · kamera sesuai storyboard dan subjek jelas di layar ponsel. **Teks:** tidak menutupi wajah/benda inti · terbaca · ejaan & label cocok adegan · pas dengan narasi.
7. **Arah & posisi diukur, bukan ditebak:** untuk tangan yang meraih benda atau tokoh yang berjalan, cetak posisi tangan/kepala dari Blender (skrip `-P` tambahan) di frame kunci.
8. **Lapor jujur:** video diserahkan ke pemilik hanya bila semua ✅, atau sisa ❌ disebut terang-terangan beserta alasannya.
9. **Jebakan kode yang sudah terbukti:** kedip satu layar di frame yang SAMA tiap render ulang = bidang raksasa low-poly (laut 60 km) meleset kedalaman → sembunyikan di shot itu (cek `python3 tools/qa_kedip.py seg.mp4`); tangan menulis di meja → `ik(..., atas=0.03)`; key `hide_render` pertama berlaku mundur sampai frame 1 (beri key frame 1 dulu); setelah membuat empty induk, panggil `view_layer.update()` sebelum memakai `matrix_world`-nya; pose/tolehan di awal shot harus sudah di-key di frame pertama shot (kalau tidak, frame pertama memakai pose lama lalu meloncat).
10. **Teks Short:** lebar teks keterangan jangan masuk jalur tombol kanan (x > ±930 px dari y ±700 px pada 1080x1920); pecah jadi dua baris bila perlu. **Teks video panjang (16:9):** baris bawah subtitel di y ≤ 915 (zona kontrol YouTube = 150 px bawah; Krakatau: grup `top: 705px`, tinggi 210).
11. **Render di Colab = QA berjalan bersamaan (Colab dinyalakan sekali):** `python3 tools/colab/colab_b3d.py mulai -s <sesi> --video <V> --adegan <skrip> --sets "A B …"` mengirim bundel lalu di VM: pratinjau resolusi rendah seluruh video + lembar QA → render produksi per set, dan **setiap set selesai langsung dibuatkan lembar QA** (`lembar_qa` membaca folder frame; shot yang belum lengkap ditandai ⏳). Selama render berjalan, jalankan `colab_b3d.py status -s <sesi> --ke tools/.cache/b3d/<adegan>` berkala: zip QA baru diunduh dan dibuka. Bila ada ❌: perbaiki skrip di laptop → uji resolusi rendah di laptop → `colab_b3d.py ulang -s <sesi> … --shot 5b,6a` (render ulang di VM yang sama, plus QA shot itu). Video baru dirakit dengan `colab_b3d.py rakit` setelah semua ✅, lalu `ambil` untuk mengunduh `video.mkv` + `shots.json`. Uji alur ini tanpa Colab: `UJI_LOKAL=1 VM_DASAR=<folder> BLENDER=<blender> … python3 tools/colab/render_b3d.py`. Skrip adegan perlu `--set`, `--shot`, `--anim`, `--res`, `--samples`, `--out` dan `simpan_shots` dengan kolom set (tuple shot `("1a", detik, "A")`).

## Suara: tanpa musik, tapi tidak sunyi
- **Tanpa musik latar.** Tidak ada bed musik sepanjang video.
- **Suasana menyala terus sesuai tempat:** ombak dan camar di pelabuhan, hujan di desa, mesin uap di kapal, keramaian di pasar.
- **Efek suara di momen cerita:** petir, ketukan telegraf, pintu, langkah, ledakan.
- **Hening sungguhan** hanya di momen berat, misalnya angka korban (2–4 detik).
- Narasi tetap paling jelas. Suasana di bawah narasi, efek boleh menonjol sesaat.
- **Tanpa ducking (pemilik 2026-11-14):** efek dan suasana main penuh, tidak diturunkan saat narator bicara — "efeknya kerasa".
  Atur volume per klip saja; turunkan satu klip hanya bila benar-benar menutupi kata narasi. (`tools/campur_suara.py` masih punya
  ducking `data-automation`, hanya dipakai bila pemilik memintanya.)
- **Cek campuran (opsional, 2026-11-14):** bukan langkah wajib — titik keras karena efek memang dibiarkan. Pakai hanya bila
  terdengar efek menutupi kata narasi: `uv run --with numpy python3 tools/campur_suara.py cek composition/index.html [--wav uji.wav]`
  (campuran offline tanpa render; menunjuk detik yang keras karena efek).
- **Sesudah render:**
  `python3 tools/kenyaringan.py renders/<v>-mentah.mp4 renders/<v>.mp4` (−14 LUFS / ≤−1 dBTP), lalu `qa_render.py`
  (peringatan "loud spikes" karena efek boleh dibiarkan; yang wajib lolos: kenyaringan & puncak).

## Narator: ukuran acuan (analisis 2026-11-13)
Diukur dari audio Feedz dan CTM Verse (Whisper per kata + nada dengan numpy). Suara kedua channel tidak bisa dipastikan identitasnya; ini ciri cara bicaranya.
| Ciri | Feedz | CTM Verse | Hendi |
|---|---|---|---|
| Kata/menit (dengan jeda) | 141 | 135 | 117 |
| Kata/menit (tanpa jeda) | 165 | 179 | 164 |
| Jeda per menit | 22 | 30 | 18 |
| Jeda median / terpanjang | 0,40 / 0,58 dtk | 0,48 / 1,1 dtk | 0,60 / 5,3 dtk |
| Nada tengah | ±160 Hz | ±126 Hz | ±142 Hz |
| Rentang nada (p10–p90) | 11 semiton | 12 semiton | 20 semiton |
| Akhir kalimat | turun ±3 semiton | datar (menggantung) | turun ±3 semiton |
Pelajaran: kalimat pendek dengan jeda pendek yang rata (±0,4 dtk), nada lebih tinggi dan lebih hidup daripada suara "dokumenter berat" (±100 Hz, rentang ±9). Sidik suara (Resemblyzer, 2026-11-13; suara sama ±0,88, suara beda ±0,80): **Feedz ≈ ElevenLabs "Finn - Expressive & Ads Indonesian"** (`zmTMXWr9TzPTCLvo0Uqr`, kemiripan 0,89, konsisten di tiga bagian video) — kuat. **CTM Verse ≈ "Mario - Calm Narration & Podcast"** (`gACplsBV45fBjGH5LRQh`, 0,86, selisih tipis dari Finn 0,82) — sedang. **Hendi ≈ "Brian"** (`nPczCjzI2devNBz1zQrb`, 0,84) — kuat. Contoh di `videos/L001-krakatau-1883/uji-3d/suara/`.

## Narator channel: Finn (dipilih pemilik 2026-11-13)
- Suara: ElevenLabs **Finn** (`zmTMXWr9TzPTCLvo0Uqr`). Karena ini suara yang sama dengan Feedz, pembeda kita ada di naskah, visual, dan topik.
- Uji intonasi (2026-11-13, adegan Loudon, contoh di `videos/L001-krakatau-1883/uji-3d/suara/finn-uji/`):

| Contoh | Jeda/menit | Jeda median | Rentang nada | Akhir kalimat |
|---|---|---|---|---|
| Naskah lama + multilingual v2 | 10 | 0,56 dtk | 10,1 st | turun 3,8 st |
| Naskah lama + v4 | 24 | 0,34 dtk | 10,5 st | turun 3,9 st |
| Naskah tutur + v2 | 26 | 0,45 dtk | 12,1 st | naik 0,8 st |
| Naskah tutur + v4 | 29 | 0,44 dtk | 11,5 st | turun 2,3 st |
| Feedz | 22 | 0,40 dtk | 11,0 st | turun 2,9 st |

- Pelajaran: multilingual v2 menyambung kalimat tanpa jeda dan setiap akhir kalimat jatuh sama dalamnya, jadi terdengar seperti membaca laporan. Naskah tutur memperbaiki variasi nada, v4 memperbaiki jeda; gabungan keduanya paling dekat ke Feedz.
- Aturan menulis naskah lisan dan setelan TTS: `gaya-tutur.md`.

