"""Data storyboard Krakatau 1883 (video panjang, 16:9) → storyboard.md dan shots-rencana.json.

  python3 storyboard_data.py          # tulis storyboard.md + shots-rencana.json, cetak peringatan (shot terlalu pendek dll.)

Setiap shot: (id, set, jangkar, visual, kamera, teks_khusus, suasana_sfx). Jangkar = (nomor adegan narasi, frasa) →
shot mulai 0,3 dtk sebelum kata pertama frasa itu (frasa None = awal adegan: dipotong di jeda sebelum narasi adegan).
Waktu dari audio/narasi/timing.json (Finn, eleven_v4). Skrip adegan 3D membaca shots-rencana.json (bukan menyalin angka).
"""
import json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

HERE = os.path.dirname(os.path.abspath(__file__))
TM = json.load(open(os.path.join(HERE, "audio", "narasi", "timing.json"), encoding="utf-8"))
SUASANA_AKHIR = 5.0          # dtk suasana tanpa narasi sesudah kalimat terakhir (series/panjang.md "Akhir")
LAYAR_AKHIR = 20.0


# ---------------------------------------------------------------- set
SET = [
    ("A", "Pantai Rodrigues, 1883", "Teluk kecil berpasir putih, pohon kelapa, gubuk nelayan beratap daun, perahu cadik ditarik ke pantai, jaring dijemur, keranjang ikan, anjing kampung, burung laut. Cakrawala laut luas.", "Pagi cerah tropis", "2a–2d"),
    ("B", "Meja cerita (meja kayu tua)", "Satu meja kayu bertekstur dengan lampu minyak hangat, dipakai untuk semua alat bantu: jam saku kuningan, diorama relief (Samudra Hindia, Selat Sunda, potongan melintang gunung), globe, kertas-kertas laporan 1883, perangko & amplop, pensil merah, barograf kuningan, botol soda kaca. Label kertas kecil bertali untuk angka. Peta = diorama 3D, bukan peta datar.", "Hangat, lampu minyak; latar belakang gelap kabur", "1a–1b, 3a–3b, 4a–4b, 10d, 13a, 15a, 16b, 17a–17d, 17f, 18a–18b, 19a–19d, 22a–22c, 34c, 38a, 39a–39c"),
    ("C", "Selat Sunda & Krakatau (laut terbuka)", "Pulau Krakatau dengan tiga puncak (Rakata tinggi di selatan, Danan, Perboewatan di utara), hutan hijau, pantai karang, laut bertekstur, kapal layar lewat. Varian: Mei (asap tipis Perboewatan) · Minggu sore (awan abu raksasa, kilat) · Senin (kilatan ledakan, kolom abu, runtuh) · runtuh separuh Rakata · gelap abu · pagi batu apung · hari ini (kaldera, Anak Krakatau berasap, perahu nelayan) · Desember 2018 malam · September 2026 malam lava.", "Berubah per varian (lihat shot)", "3c–3d, 5a, 8d, 13b–13c, 16a, 19e, 20a, 32a, 33a–33b, 36a–36b, 37a"),
    ("D", "Pelabuhan Anyer, 1883", "Dermaga kayu panjang, mercusuar putih di tanjung, gudang beratap seng, perahu-perahu kecil, kuli angkut dengan karung surat, pedagang, anak-anak, kerbau & pedati, pohon asam. Kapal Loudon merapat.", "Minggu siang terik, awan putih jauh di barat", "5c, 6a–6b, 28a"),
    ("E", "Kapal uap Loudon (eksterior + geladak)", "Kapal uap pos ±70 m: lambung hitam, cerobong dengan cincin warna, dua tiang, anjungan kayu dengan kemudi & meja peta, buku kapal, lentera, pelampung, peti surat, sekoci, tangga tali, rantai jangkar. Dibangun dari uji 3D (uji-3d/adegan_loudon.py). Varian: siang Anyer · senja/malam berlentera di Telukbetung · pagi kelabu · hujan abu · gelap total & badai · batu apung & lumpur · pagi sesudahnya. Varian **Norham Castle**: kapal uap lain (lambung abu, cerobong merah) untuk 16c.", "Berubah per varian", "4c, 7a–7f, 10a–10c, 11a, 11c, 12a, 14a, 14c–14d, 16c, 23a–23c, 24a–24b, 25a–25b, 26a–26d, 34a–34b"),
    ("F", "Pantai Telukbetung (dilihat dari laut)", "Kota pantai kecil: dermaga, rumah panggung & rumah kolonial, gudang, pohon kelapa, bukit di belakang, lampu-lampu malam. Kapal uap Berouw berlabuh dekat dermaga. Varian sesudah tsunami: pantai kelabu kosong, Berouw tergeletak jauh di darat di antara pohon tumbang. Tanpa orang dan tanpa jasad.", "Senja → malam lentera → pagi kelabu → abu-abu sesudahnya", "11b, 11d, 14b, 27a–27b"),
    ("G", "Kapal layar Charles Bal (geladak + kabin)", "Kapal dagang barque tiga tiang, layar kanvas, tali-temali, geladak kayu, kemudi roda, kabin kapten dengan meja, lentera, buku kapal, kompas. Varian kabin **Chyebassa** (28b–28c): kabin lain, meja dengan kertas peta besar dan alat gambar.", "Minggu sore jingga berabu · Senin siang kelam", "5b, 8a–8c, 21a–21c, 28b–28c"),
    ("H", "Batavia, 1883", "Jalan dekat pelabuhan (rumah-toko, delman, pejalan), kantor agen asuransi (meja, jendela ke laut, papan tulis jadwal kapal, pesawat telegraf), ruang mesin pabrik gas kota (tabung, pipa, pengukur tekanan berjarum). Senja merah untuk 35a.", "Sore → malam berlampu minyak; 35a senja merah", "9a–9d, 17e, 35a"),
    ("J", "Ketimbang, pantai selatan Sumatra", "Pantai, rumah kontrolir di lereng (rumah kolonial panggung), pondok di bukit, pepohonan. Awan panas abu-abu meluncur di atas laut. Keluarga hanya siluet/punggung kecuali 30c.", "Kelam abu-abu, cahaya jingga redup", "29a, 30a–30c"),
    ("K", "Kampung pantai Banten–Lampung (malam)", "Deretan rumah panggung kecil di tepi laut, perahu, jaring, pelita di jendela yang padam satu per satu. Tanpa orang, tanpa air bah.", "Malam sunyi, bulan tertutup abu", "31a–31b"),
    ("M", "New York, 1883", "Jalan berbatu dengan rumah bata cokelat, lampu gas, kereta pemadam uap ditarik kuda (kartun sederhana), pemadam berlari lalu bingung menatap langit merah.", "Senja merah menyala", "35b"),
    ("N", "Hari ini: Jakarta & bandara", "Jalan Jakarta dengan motor, ruko, abu tipis turun di kaca helm. Bandara: set bandara Short 001 dirias ulang dengan papan keberangkatan bertuliskan DIBATALKAN (tanpa logo bandara/maskapai sungguhan).", "Siang kelabu berabu", "37b–37c"),
]

# ---------------------------------------------------------------- tokoh
TOKOH = [
    ("Kapten Lindemann", "Nakhoda Loudon (sumber: catatan kapalnya). Kemeja putih, jas biru tua kancing kuningan, topi nakhoda, berewok rapi. Wajah aslinya tidak diketahui: tokoh kartun generik, bukan potret.", "4c, 7a–7f, 10b–10c, 11c, 12a, 14a, 23c, 24b, 34b"),
    ("Mualim satu Loudon", "Perwira muda, jas pendek, basah kuyup sepulang mendayung.", "11a–11c"),
    ("Awak & penumpang Loudon", "Kelasi Nusantara dan Eropa (kaus belang, ikat kepala), penumpang: keluarga dengan keranjang, pedagang, pejabat berjas putih. Bereaksi tidak serempak.", "6b, 7b, 10b, 23a, 25b, 26b, 34a"),
    ("Kapten Watson", "Nakhoda Charles Bal (sumber: catatan kapal). Jas gelap, janggut, topi pet. Kartun generik.", "8b–8c"),
    ("Agen Lloyd's di Batavia", "Tidak bernama di sumber: pegawai kantor berjas putih, kacamata.", "9b–9d"),
    ("Kapten Morris", "Nakhoda Chyebassa (sumber: peta Bodleian). Hanya tangan & punggung.", "28b–28c"),
    ("Nyonya Beyerinck & keluarga", "Istri kontrolir Ketimbang (sumber: kesaksiannya). Kebaya/blus putih kotor abu, selendang. Siluet di 30b, wajah lelah tanpa luka terlihat di 30c.", "30b–30c"),
    ("Warga", "Nelayan Rodrigues; warga & kuli Anyer; warga Batavia; warga & pemadam New York. Tanpa nama, tanpa dialog.", "2a–2c, 6a–6b, 9a, 34m, 35b"),
]

# ---------------------------------------------------------------- shot
# (id, set, (adegan, frasa|None), visual & akting, kamera, teks khusus, suasana/SFX)
S = [
    # ===== Bagian 1 — pembuka dingin (sedang)
    ("1a", "B", (1, None), "Jam saku kuningan (muka krem, tutup tersembunyi) di meja kayu, jarum detik mendekati 10.02", "Sangat dekat 60 mm, f/8, dorong pelan menerus sampai 1b (satu gerak, tanpa lompatan sudut)", "Label tag \"Senin, 27 Agustus 1883\"", "Detak jam, ruang sunyi"),
    ("1b", "B", (1, "Pukul sepuluh"), "Jarum menit menyentuh 10.02 → jam bergetar, cahaya memutih", "Lanjutan gerak 1a, getar kecil saat putih", "—", "Detak berhenti → hening total"),
    ("2a", "A", (2, None), "Teluk Rodrigues pagi: nelayan menarik jaring, anak-anak di perahu cadik, anjing berlari", "Lebar 24 mm sudut rendah dari pasir, geser pelan", "Label tag \"Rodrigues · dekat Mauritius\"", "Ombak kecil, camar, obrolan jauh"),
    ("2b", "A", (2, "orang-orang"), "Satu per satu nelayan berhenti dan menoleh ke laut (selisih 0,2–0,6 dtk), jaring terlepas", "Sedang 35 mm, setinggi dada", "—", "Dentum jauh teredam (seperti meriam)"),
    ("2c", "A", (2, "Mereka kira"), "Wajah nelayan tua menyipit ke cakrawala, tangan di dahi", "Dekat 50 mm", "—", "Dentum kedua"),
    ("2d", "A", (2, "Tapi tidak"), "Cakrawala kosong, laut tenang, tidak ada kapal", "Lebar 28 mm dari balik bahu nelayan", "—", "Angin laut"),
    ("3a", "B", (3, None), "Diorama Samudra Hindia di meja: benang merah terentang dari Selat Sunda ke Rodrigues", "Atas-serong 35 mm, menyusur benang", "Label \"±4.800 km\"", "Kertas, lampu minyak berdesis"),
    ("3b", "B", (3, "Jauhnya"), "Benang kedua Sabang–Merauke diletakkan di sampingnya, panjangnya hampir sama", "Atas 40 mm, diam lalu dorong", "Label \"Sabang–Merauke\"", "Benang digeser"),
    ("3c", "C", (3, "Namanya"), "Pulau Krakatau dengan tiga puncak, hutan hijau, kepulan abu dari utara", "Lebar 24 mm dari laut, kamera di atas air", "Label tag \"Krakatau · Selat Sunda\"", "Laut, gemuruh dalam"),
    ("3d", "C", (3, "Dan itu"), "Kolom abu menyembur, gelombang udara terlihat di permukaan laut; tetap di gunung sampai \"…berubah bentuk\"", "Sangat lebar 18 mm sudut rendah", "—", "Gemuruh membesar (bukan ledakan penuh)"),
    ("4c", "E", (4, "Dan ada"), "Loudon berlayar di laut siang, asap cerobong, Lindemann kecil di anjungan", "Lebar 28 mm dari sisi, kamera melayang", "Judul \"Krakatau 1883\" (pada \"Ini ceritanya\")", "Mesin uap, ombak di lambung"),
    # ===== Bagian 2 — tiga bulan batuk (sedang)
    ("5a", "C", (5, None), "Mei: asap tipis dari kawah Perboewatan, kapal layar lewat di latar depan (kelasi mencatat di geladak)", "Lebar 24 mm, geser pelan mengikuti kapal layar", "Label tag \"20 Mei 1883 · Selat Sunda\"", "Angin, layar berkepak"),
    ("6a", "D", (6, None), "Dermaga Anyer siang, mercusuar putih, Loudon datang merapat; awan putih menjulang jauh di barat", "Sangat lebar 20 mm dari ujung dermaga", "Label tag \"Minggu, 26 Agustus · 14.00 · Anyer\"", "Peluit kapal, kuli berseru"),
    ("6b", "D", (6, "Loudon itu"), "Kuli memanggul karung surat, penumpang turun dengan koper & keranjang", "Sedang 35 mm di dermaga", "—", "Langkah di papan, karung dijatuhkan"),
    ("7a", "E", (7, None), "Lindemann di anjungan memeriksa jam saku, mengangguk ke kelasi", "Sedang 40 mm, tokoh di sepertiga kanan", "Kartu nama \"Kapten Lindemann · nakhoda kapal pos Loudon\"", "Mesin idle, burung"),
    ("7b", "E", (7, "Mengantar"), "Penumpang naik tangga kapal: keluarga dengan keranjang, pedagang, pejabat berjas putih", "Lebar 24 mm dari geladak", "—", "Obrolan, papan berderit"),
    ("7c", "E", (7, "Karena"), "Tangan Lindemann menulis di buku kapal di meja peta, jam & tanggal di pinggir halaman", "Dekat 55 mm, dari atas bahu", "—", "Pena, detak jam"),
    ("7d", "E", (7, "Ada awan"), "Lindemann menurunkan teropong: jauh di barat, awan putih naik dari arah gunung", "Balik bahu 50 mm → sudut pandang lebar", "—", "Gemuruh samar"),
    ("7e", "E", (7, "Dan permukaan"), "Air di sisi lambung naik-turun tak beraturan, perahu kecil di dekat dermaga terayun", "Dekat 45 mm ke permukaan air", "—", "Air menepuk lambung"),
    ("7f", "E", (7, "Tapi jadwal"), "Lindemann menutup buku, memberi aba-aba; tali dilepas, Loudon berangkat, asap tebal", "Lebar 28 mm dari dermaga", "Label \"14.45\"", "Peluit panjang, mesin menderu"),
    ("8a", "G", (8, None), "Kapal layar Charles Bal (tiga tiang, layar kanvas) berlayar lebih dekat ke gunung yang berasap besar", "Lebar 22 mm dari laut", "Label tag \"Minggu sore · Selat Sunda\"", "Layar, angin kencang"),
    ("8b", "G", (8, "Kaptennya,"), "Watson di buritan; pada \"setengah empat\" ia menelengkan kepala, awak berhenti bekerja dan menoleh", "Sedang 35 mm", "Kartu nama \"Kapten Watson · kapal layar Charles Bal\"", "Derak api besar di kejauhan"),
    ("8c", "G", (8, "Katanya,"), "Watson menulis di kabin dengan lentera; kertasnya bergetar oleh dentuman", "Dekat 50 mm", "Kutipan \"seperti api besar yang berderak\"", "Derak makin jelas, dentum"),
    ("9a", "H", (9, None), "Jalan Batavia sore: orang-orang menoleh ke barat, delman berhenti", "Lebar 24 mm, setinggi mata", "Label tag \"Batavia · 16.00\"", "Dentum jauh, kuda meringkik"),
    ("9b", "H", (9, "Agen"), "Agen Lloyd's di jendela kantor, lalu bergegas ke meja telegraf", "Sedang 35 mm, ikut tokoh", "—", "Kaca jendela bergetar"),
    ("9c", "H", (9, "Dia mengirim"), "Jari mengetuk kunci telegraf, formulir telegram di samping", "Dekat 60 mm", "Teks telegram \"Letusan gunung berapi yang kuat, Pulau Krakatowa\"", "Ketukan telegraf"),
    ("9d", "H", (9, "Dan dentumannya"), "Malam: lampu minyak bergoyang, agen menutup telinga, kaca berdering", "Sedang 40 mm", "—", "Dentum keras berulang"),
    # ===== Bagian 3 — malam di Teluk Lampung (rapat)
    ("10a", "E", (10, None), "Senja: Loudon membuang jangkar di depan Telukbetung, lampu kota berkelip", "Lebar 28 mm dari air", "Label tag \"Minggu malam · Teluk Lampung\"", "Rantai jangkar, ombak"),
    ("10b", "E", (10, "Tapi"), "Kelasi di pagar memandang ke darat, tak ada perahu datang", "Sedang 40 mm", "—", "Sunyi, ombak"),
    ("10c", "E", (10, "Dan langit"), "Langit selatan merah-cokelat dengan kilat, kolom abu menjulang; Lindemann memandang", "Lebar 20 mm sudut rendah dari geladak", "Label \"27 km · 3× Everest\" (pada \"dua puluh tujuh\")", "Guruh jauh"),
    ("11a", "E", (11, None), "Tengah malam: sekoci berlentera didayung menjauhi Loudon ke darat", "Lebar 28 mm dari geladak", "—", "Dayung, ombak"),
    ("11c", "E", (11, "Sekitar"), "Mualim kembali basah kuyup, melapor ke Lindemann di bawah lentera", "Sedang 45 mm, dua tokoh", "—", "Air menetes, angin"),
    ("11b", "F", (11, "Arusnya"), "Yang ia ceritakan: ombak besar memecah di dermaga, sekoci terombang-ambing lalu berbalik", "Sedang 35 mm dekat permukaan", "—", "Ombak pecah"),
    ("11d", "F", (11, "Ujung"), "Ujung dermaga terendam, perahu hancur terombang-ambing", "Lebar 24 mm dari air", "—", "Kayu berderak"),
    ("12a", "E", (12, None), "Lindemann sendirian di pagar, lentera, memandang kota yang gelap", "Dorong pelan 50 mm berakhir di mata", "—", "Hening, ombak pelan"),
    # ===== Bagian 4 — Senin pagi, empat ledakan (rapat)
    ("13b", "C", (13, None), "Fajar kelabu dilihat dari Teluk Lampung: kilatan jauh di cakrawala (ledakan pertama)", "Lebar 28 mm", "Label tag \"Senin, 27 Agustus · 05.30 · Teluk Lampung\"", "Dentum teredam"),
    ("13c", "C", (13, "Pukul enam"), "Kilatan kedua lebih besar, kolom abu naik", "Lebar 24 mm, sedikit lebih dekat", "Label \"06.44\"", "Dentum lebih keras"),
    ("14a", "E", (14, None), "Dari anjungan: laut sangat tinggi bergulung masuk ke teluk", "Balik bahu Lindemann 28 mm", "Label \"07.00\"", "Gemuruh air"),
    ("14b", "F", (14, "Airnya"), "Air tumpah ke pantai Telukbetung, masuk ke darat di antara rumah (tanpa orang)", "Lebar 24 mm dari laut", "—", "Air menerjang, kayu patah"),
    ("14d", "E", (14, "Pukul setengah"), "Rantai jangkar naik, Loudon berbalik, asap tebal", "Sedang 35 mm dari haluan", "Label \"07.30\"", "Rantai, mesin"),
    ("15a", "B", (15, None), "Jam saku: jarum menuju 10.02, detak melambat", "Sangat dekat 60 mm, diam", "Label \"10.02\"", "Detak melambat"),
    ("16a", "C", (16, None), "Layar memutih → pulau meledak, gelombang kejut melingkar di laut", "Sangat lebar 18 mm sudut rendah", "—", "Ledakan (dipadatkan, tanpa memecah telinga) → dengung"),
    ("16b", "B", (17, "sampai ke"), "Globe: lingkaran suara menjalar sampai Perth dan Rodrigues", "Atas-serong 40 mm", "Label \"Perth ±3.100 km\", \"Rodrigues ±4.800 km\"; \"Norham Castle · di selat\" (pada \"Norham\")", "Dengung"),
    ("17a", "B", (18, None), "Catatan kertas \"310 desibel?\" tergeletak di meja", "Sedang 45 mm, dorong pelan", "Teks \"310 desibel?\"", "Lampu minyak"),
    ("17b", "B", (18, "Tahun 1883,"), "Alat suara zaman itu di meja: terompet telinga kuningan, garpu tala, jarum pengukur yang mentok", "Geser pelan 40 mm", "—", "Garpu tala berdenting"),
    ("17c", "B", (18, "Itu hitungan"), "Pensil merah mencoret \"310 desibel?\" dan menulis \"perkiraan modern\"", "Dekat 50 mm", "Teks \"310 desibel?\" dicoret", "Pensil"),
    ("17d", "B", (18, "Yang benar-benar"), "Tumpukan laporan & surat tahun 1883 dibuka satu per satu", "Atas 40 mm", "Label \"Batavia · pabrik gas kota\" (pada \"Di Batavia\")", "Kertas"),
    ("17f", "B", (18, "Dan dari"), "Surat-surat dari banyak tempat bercap pos berbeda, semuanya berbunyi sama", "Geser pelan 40 mm", "Teks \"Kami mendengar meriam\"", "Kertas, dentum jauh"),
    ("18a", "B", (19, None), "Globe: cincin tekanan udara mengelilingi bumi, bertemu di sisi seberang, kembali", "Mengitari globe 45 mm", "—", "Desir angin"),
    ("18b", "B", (19, "Alat"), "Barograf: pena menggores tujuh lonjakan di gulungan kertas", "Dekat 55 mm", "Label \"7 kali · 5 hari\"", "Goresan pena, detak mesin jam"),
    ("19a", "B", (20, None), "Botol soda kaca di meja, tangan mengocoknya", "Sedang 45 mm", "—", "Cairan berdesis"),
    ("19b", "B", (20, "Tiga bulan,"), "Diorama potongan melintang gunung: kantong magma mengosong pelan", "Datar 40 mm", "—", "Gemuruh dalam"),
    ("19c", "B", (20, "Pukul sepuluh"), "Atap runtuh, air laut masuk, uap menyembur", "Datar 40 mm, dorong cepat", "—", "Desis uap keras"),
    ("19d", "B", (20, "Bedanya,"), "Tutup botol soda diganti model pulau kecil yang terlempar", "Dekat 50 mm", "—", "Pop"),
    ("19e", "C", (20, "Dua pertiga"), "Pulau tinggal sepertiga, kolom abu raksasa", "Lebar 20 mm", "—", "Gemuruh"),
    ("20a", "C", (21, None), "Separuh kerucut Rakata longsor ke laut, percikan raksasa", "Lebar 24 mm dari laut", "Label \"10.41\"", "Longsor, air"),
    # ===== Bagian 5 — laut datang (rapat)
    ("22a", "B", (22, None), "Diorama: air mengisi lubang, cincin gelombang menjalar ke pantai Jawa & Sumatra", "Atas 35 mm", "—", "Air bergolak"),
    ("22b", "B", (22, "Di beberapa"), "Potongan kertas gelombang di samping gedung sepuluh lantai", "Datar 50 mm", "Label \"30 m\"", "Kertas"),
    ("22c", "B", (22, "Gelombang itu"), "Gelombang di diorama mencapai Kepulauan Seribu di depan Jakarta", "Atas 40 mm, geser ke timur", "Label \"Kepulauan Seribu\"", "Air"),
    ("23a", "E", (23, None), "Hujan abu tebal, jangkar diturunkan di tengah teluk, kelasi menutup mulut dengan kain", "Lebar 24 mm geladak", "Label tag \"Teluk Lampung · 10.00\"", "Abu berdesir, batuk"),
    ("23b", "E", (23, "Setengah"), "Langit gelap total, lentera dinyalakan satu per satu", "Sedang 35 mm", "—", "Sunyi aneh"),
    ("23c", "E", (23, "Lindemann menulis,"), "Lindemann menulis di buku kapal di bawah lentera", "Dekat 50 mm", "—", "Pena, angin mulai naik"),
    ("24a", "E", (24, None), "Angin badai, lentera berayun, dinding air naik di depan haluan", "Lebar 20 mm sudut rendah dari geladak depan", "—", "Badai, air menghantam"),
    ("24b", "E", (24, "Lindemann"), "Lindemann memutar kemudi sekuat tenaga, berteriak memberi aba", "Sedang 35 mm, getar kamera", "—", "Teriakan teredam badai"),
    ("25a", "E", (25, None), "Loudon mendaki punggung gelombang, haluan menunjuk langit, lalu turun", "Lebar 24 mm dari samping, kamera di laut", "—", "Air mengguruh, logam berderit"),
    ("25b", "E", (25, "Para"), "Kelasi menggiring penumpang turun lewat palka", "Sedang 35 mm", "—", "Langkah, tangis anak teredam"),
    ("26a", "E", (26, None), "Batu apung hangat berjatuhan memantul di geladak", "Dekat 45 mm ke papan geladak", "—", "Kerikil berjatuhan"),
    ("26b", "E", (26, "Lalu berubah"), "Hujan lumpur, geladak tertutup, kelasi menyekop", "Sedang 35 mm", "—", "Lumpur memercik"),
    ("26c", "E", (26, "Dan petir"), "Petir menyambar tiang utama, percikan", "Lebar 20 mm sudut rendah ke tiang", "—", "Petir"),
    ("26d", "E", (26, "Sekali."), "Sambaran berulang, wajah-wajah kelasi diterangi kilat", "Sedang 40 mm", "—", "Petir berulang"),
    ("27a", "F", (27, None), "Pantai Telukbetung kelabu dari kejauhan, kosong", "Lebar 24 mm dari laut", "Label tag \"Telukbetung · darat\"", "Angin, hening"),
    ("27b", "F", (27, "Kapal uap"), "Kapal uap Berouw tergeletak miring jauh di darat di antara pohon tumbang", "Sedang 35 mm, diam lama", "Label \"Berouw\"", "Hening"),
    ("29a", "J", (28, None), "Awan abu-abu panas meluncur rendah di atas laut menuju pantai Ketimbang", "Lebar 22 mm dari pantai", "Label tag \"Ketimbang · Sumatra\"", "Desir panas berat"),
    ("30a", "J", (29, None), "Rumah kontrolir di lereng, dahan bergoyang", "Lebar 28 mm", "—", "Angin panas"),
    ("30b", "J", (29, "Istrinya,"), "Siluet keluarga berlindung di pondok bukit", "Sedang 35 mm", "Kartu nama \"Nyonya Beyerinck · istri kontrolir Ketimbang\"", "Napas berat, abu"),
    ("30c", "J", (29, "Dan dia"), "Wajah Nyonya Beyerinck, lelah, berselendang (tanpa luka terlihat)", "Dekat 50 mm", "Kutipan \"Saya tidak tahu bahwa saya terbakar.\"", "Hening"),
    ("28b", "G", (30, None), "Kabin Chyebassa: Kapten Morris menggambar garis pantai baru dengan pena", "Sedang 40 mm dari atas bahu", "Label tag \"2 September 1883\"", "Pena, lentera"),
    ("28c", "G", (30, "Di pinggir"), "Tulisan tinta di pinggir peta, ditulis pelan sampai akhir kalimat", "Dekat 60 mm ke kertas", "Kutipan \"Anyer dan mercusuarnya tersapu sama sekali\" (pada \"Anyer dan\")", "Pena berhenti"),
    # ===== Bagian 6 — yang hilang (lega)
    ("31a", "K", (31, None), "Kampung pantai malam, pelita di jendela padam satu per satu", "Geser menyamping sangat pelan 35 mm", "Teks \"36.417 jiwa\"", "Tanpa SFX selain angin pelan"),
    ("31b", "K", (31, "Angka"), "Lebih lebar, pelita terakhir padam", "Lebar 24 mm, diam", "—", "Hening"),
    # ===== Bagian 7 — sesudahnya (lega)
    ("32a", "C", (32, None), "Selat gelap abu-abu, satu lentera kapal jauh", "Lebar 28 mm, diam", "Label \"2,5 hari\"", "Angin rendah"),
    ("33a", "C", (33, None), "Pagi pucat: laut tertutup batu apung, kapal berjalan pelan membelahnya", "Lebar 24 mm", "—", "Batu apung bergesek"),
    ("33b", "C", (33, "Di dekat"), "Dekat pantai Sumatra tumpukan batu apung seperti daratan", "Lebar 20 mm dari udara rendah", "—", "Gesekan, burung laut"),
    ("34m", "M", (34, None), "New York: jalan lebar berlampu gas, warga & pemadam di trotoar mendongak ke langit barat yang merah menyala", "Lebar 24 mm, mendongak pelan dari jalan ke langit", "Label tag \"New York · akhir 1883\"", "Kota sore, bisik-bisik"),
    ("35b", "M", (34, "Di New"), "Kereta pemadam berderap, pemadam bingung menatap langit merah", "Lebar 24 mm, ikut kereta", "—", "Lonceng, derap kuda"),
    ("34a", "E", (35, None), "Pagi: lumpur mengering di geladak Loudon, kelasi membersihkan, penumpang keluar menyipit", "Lebar 28 mm", "—", "Sikat, burung"),
    ("34b", "E", (35, "Catatan"), "Lindemann menutup buku kapal, memasukkannya ke amplop", "Dekat 50 mm", "Teks amplop \"Batavia → London\"", "Kertas"),
    ("34c", "B", (35, "Dan dimuat"), "Halaman jurnal ilmiah 1883 di meja cerita; tahan sampai \"Jam demi jam\" + hening dua detik", "Atas 45 mm, dorong sangat pelan", "—", "Halaman dibalik, lalu sunyi"),
    # ===== Bagian 8 — jejak hari ini, penutup (lega)
    ("36a", "C", (36, None), "Selat Sunda hari ini: perahu nelayan lewat, Anak Krakatau berasap tipis di tengah kaldera", "Lebar 24 mm", "Label tag \"Selat Sunda · hari ini\"", "Mesin perahu, camar"),
    ("36b", "C", (36, "Desember"), "Malam: lereng Anak Krakatau longsor, gelombang menjalar", "Lebar 28 mm", "Label \"Desember 2018\"", "Gemuruh, air"),
    ("37a", "C", (37, None), "Malam: lava pijar mengalir dari pulau kecil", "Lebar 24 mm", "Label \"September 2026\"", "Gemuruh berulang"),
    ("37b", "N", (37, "Abunya"), "Jalan Jakarta: abu tipis turun, pengendara motor mengusap kaca helm", "Sedang 35 mm", "—", "Lalu lintas teredam"),
    ("37c", "N", (37, "Bandara"), "Papan keberangkatan bandara: DIBATALKAN berderet", "Sedang 40 mm", "—", "Pengumuman bandara samar"),
    ("38a", "B", (38, None), "Diorama pulau dari atas: daratan baru merayap keluar ke laut", "Atas 40 mm", "Label \"+32,8 hektare\"", "Pasir diorama"),
    ("39a", "B", (39, None), "Buku kapal, surat, peta Morris di meja cerita, cahaya pagi", "Geser pelan 40 mm", "—", "Ruang sunyi"),
    ("39b", "B", (39, "Jadi,"), "Jam saku di meja, jarum di 10.02", "Dorong sangat pelan 60 mm", "—", "Detak jam"),
    ("39c", "B", "suasana", "Tahan jam saku, cahaya meredup ±5 dtk tanpa narasi", "Diam", "—", "Detak jam memudar"),
    ("akhir", "B", "layar_akhir", "Layar akhir (dirakit di HyperFrames): video terkait + langganan", "—", "Layar akhir", "Hening/ambien tipis"),
]

# Transisi MASUK ke shot (gaya-visual.md "Transisi"; skill naskah-panjang langkah 5). Adegan [Pindah] dari naskah v5:
# larut 0,8 = tempat lain hari sama · gelap 1,2 = lompatan waktu (Mei, Minggu→Senin, seminggu kemudian, akhir babak; masa kini 1,5)
# · putih = hanya kilatan 10.02. Ganti tempat di dalam satu adegan: larut 0,6 (diisi otomatis di bawah).
TRANSISI = {
    "2a": ("putih", 0.8), "3a": ("larut", 0.8), "5a": ("gelap", 1.2), "6a": ("gelap", 1.2), "8a": ("larut", 0.8), "9a": ("larut", 0.8),
    "10a": ("larut", 0.8), "13b": ("gelap", 1.2), "15a": ("larut", 0.8), "16a": ("putih", 0.5), "23a": ("larut", 0.8), "27a": ("larut", 0.8),
    "29a": ("larut", 0.8), "28b": ("gelap", 1.2), "31a": ("gelap", 1.2), "32a": ("gelap", 1.2), "34m": ("larut", 0.8), "34a": ("larut", 0.8),
    "36a": ("gelap", 1.5), "37a": ("gelap", 1.2),
}
EKOR_BEKU = ["7f", "14d"]   # frame terakhir bocor ke shot berikut → dibekukan oleh tools/sambung_latar.py (sama seperti v1)
# Tempat cerita bila set-nya beda (rencana_shot.tempat): Loudon di dermaga Anyer = Anyer; pantai & langit yang dilihat dari Loudon di
# Teluk Lampung = Loudon (sudut pandang, boleh potong langsung, tidak dihitung pindah tempat).
TEMPAT = {**{n: "D" for n in ("7a", "7b", "7c", "7d", "7e", "7f")}, **{n: "E" for n in ("11b", "11d", "13b", "13c", "14b")}}
# Shot v1 yang tidak dipakai v2 (naskah v5 + pindah lebih jarang); skrip 3D tetap memuat fungsinya (rentang hantu di umum.py).
DIBUANG = {"4a": "B", "4b": "B", "5b": "G", "5c": "D", "8d": "C", "10d": "B", "13a": "B", "14c": "E", "16c": "E", "17e": "H",
           "21a": "G", "21b": "G", "21c": "G", "28a": "D", "35a": "H"}


EJAAN = {"loudon": "laudon", "lindemann": "lindeman", "norham": "noram", "perboewatan": "perbuwatan"}   # naskah tutur memakai ejaan bunyi untuk TTS


def norm(t):
    t = re.sub(r"[^0-9a-z\-]", "", t.lower())
    return EJAAN.get(t, t)


def waktu_frasa(adegan, frasa):
    a = TM["adegan"][adegan - 1]
    kata = [k for k in TM["kata"] if a["mulai"] - 0.01 <= k["mulai"] <= a["selesai"] + 0.01]
    if frasa is None:
        return a["mulai"], True
    cari = [norm(x) for x in frasa.split()]
    for i in range(len(kata) - len(cari) + 1):
        if all(norm(kata[i + j]["kata"]) == c for j, c in enumerate(cari)):
            return kata[i]["mulai"], False
    raise SystemExit(f"frasa '{frasa}' tidak ada di adegan {adegan}: {a['teks'][:80]}…")


def susun():
    kata_akhir = TM["kata"][-1]["selesai"]
    mulai = []
    for sid, st, j, *_ in S:
        if j == "suasana":
            mulai.append(kata_akhir + 0.4)
        elif j == "layar_akhir":
            mulai.append(kata_akhir + 0.4 + SUASANA_AKHIR)
        else:
            t, awal_adegan = waktu_frasa(*j)
            if awal_adegan:          # potong di jeda sebelum adegan: setengah jalan dari akhir kata sebelumnya
                seb = [k["selesai"] for k in TM["kata"] if k["selesai"] <= t - 0.01]
                t = (seb[-1] + t) / 2 if seb else 0.0
                t = max(0.0, min(t, TM["adegan"][j[0] - 1]["mulai"] - 0.25))
            else:
                t -= 0.3
            mulai.append(round(t, 2))
    mulai[0] = 0.0
    total = round(kata_akhir + 0.4 + SUASANA_AKHIR + LAYAR_AKHIR, 2)
    out = []
    for i, row in enumerate(S):
        e = mulai[i + 1] if i + 1 < len(S) else total
        out.append(dict(id=row[0], set=row[1], mulai=mulai[i], selesai=round(e, 2), visual=row[3], kamera=row[4], teks=row[5], sfx=row[6]))
    return out, total


def koma(x):
    return f"{x:.1f}".replace(".", ",")


def lengkapi_transisi(shots):
    """Ganti tempat cerita di dalam adegan (tanpa transisi di TRANSISI) → larut 0,6 dtk. Kembalikan dict transisi lengkap."""
    tr = dict(TRANSISI)
    tmp = lambda s: TEMPAT.get(s["id"], s["set"])
    for k, s in enumerate(shots):
        if k and s["id"] != "akhir" and s["id"] not in tr and tmp(s) != tmp(shots[k - 1]):
            tr[s["id"]] = ("larut", 0.6)
    return tr


def ringkas_id(ids):
    return ", ".join(ids)


def main():
    shots, total = susun()
    tr = lengkapi_transisi(shots)
    for s in shots:
        s["transisi"] = f"{tr[s['id']][0]} {koma(tr[s['id']][1])}" if s["id"] in tr else ""
    peringatan = []
    for s in shots:
        d = s["selesai"] - s["mulai"]
        if d < 1.5:
            peringatan.append(f"{s['id']} hanya {d:.2f} dtk")
        if d > 12 and s["id"] != "akhir":
            peringatan.append(f"{s['id']} panjang {d:.1f} dtk (pertimbangkan gerak kamera/aksi tambahan)")
        if s["mulai"] >= s["selesai"]:
            peringatan.append(f"{s['id']} urutan waktu salah")
    dekat = sum(1 for s in shots if s["kamera"].lower().startswith(("dekat", "sangat dekat")))
    md = [f"# Storyboard v2 — Krakatau 1883: hari ketika dunia mendengar Indonesia (video panjang)", "",
          "v2 (2026-11-14): narasi v5 (`script.id.md`, `peta-cerita-v2.md`), shot v1 dipakai ulang dengan ID yang sama (skrip 3D tidak berubah), "
          f"pindah tempat dikelompokkan, transisi masuk di kolom Transisi. Shot v1 yang dibuang: {ringkas_id(DIBUANG)}.", "",
          f"16:9 · 1920×1080 · 24 fps · narasi Finn eleven_v4 {koma(TM['kata'][-1]['selesai'])} dtk + suasana {koma(SUASANA_AKHIR)} dtk + layar akhir {koma(LAYAR_AKHIR)} dtk = "
          f"**{koma(total)} dtk ({int(total // 60)}:{int(total % 60):02d}, ±{round(total * 24)} frame)** · **{len(shots) - 1} shot**.",
          "Waktu dihitung otomatis dari `audio/narasi/timing.json` oleh `storyboard_data.py` (jangan diubah tangan di sini: ubah data lalu jalankan ulang).",
          "Gaya: `../../gaya-visual.md` (3D kartun detail, set penuh, tanpa musik, suasana + SFX; peta hanya diorama di meja ≤ ±1 menit). "
          "Teks frasa video panjang (kata yang diucapkan menyala kuning) tidak dicantumkan; kolom \"Teks khusus\" hanya label tag, kartu nama, kutipan, angka.", "",
          f"## Set ({len(SET)})", "| Set | Isi | Suasana | Shot |", "|---|---|---|---|"]
    md += [f"| **{k}. {n}** | {isi} | {sua} | {ringkas_id([s['id'] for s in shots if s['set'] == k and s['id'] != 'akhir'])} |" for k, n, isi, sua, _ in SET]
    md += ["", "## Tokoh (orang nyata dari sumber; tidak ada tokoh rekaan)", "| Tokoh | Ciri | Shot |", "|---|---|---|"]
    md += [f"| **{n}** | {c} | {sh} |" for n, c, sh in TOKOH]
    md += ["", "## Daftar shot", "| # | Waktu (dtk) | Set | Transisi masuk | Visual & akting | Kamera | Teks khusus | Suasana / SFX |", "|---|---|---|---|---|---|---|---|"]
    md += [f"| **{s['id']}** | {koma(s['mulai'])}–{koma(s['selesai'])} | {s['set']}{' (' + TEMPAT[s['id']] + ')' if s['id'] in TEMPAT else ''} | {s['transisi'] or '—'} | {s['visual']} | {s['kamera']} | {s['teks']} | {s['sfx']} |" for s in shots]
    md += ["", "Set dalam kurung = tempat cerita (sudut pandang dari tempat itu; potong langsung, tidak dihitung pindah tempat)."]
    md += ["", f"Shot dekat: {dekat} dari {len(shots) - 1} (batas sepertiga per babak, `gaya-visual.md` Kamera). Peta/diorama: shot set B yang berupa peta ±{koma(sum(s['selesai'] - s['mulai'] for s in shots if s['id'] in ('3a', '3b', '16b', '18a', '22a', '22c', '38a')))} dtk.",
           "", "## Catatan fakta & sensitivitas",
           "- Semua tokoh orang nyata dari sumber (riset klaim 3, 4, 8, 9, 11, 12); wajah mereka tidak diketahui, jadi digambar sebagai tokoh kartun generik. Tidak ada tokoh rekaan sebagai sudut pandang.",
           "- Korban (31a–31b): tanpa orang, tanpa air bah; pelita padam. Telukbetung & Berouw (14b, 27a–27b): tanpa orang dan tanpa jasad. Ketimbang (29a–30c): awan panas dari jauh, keluarga siluet, wajah tanpa luka.",
           "- Angka & label mengikuti narasi (klaim 5, 6, 7, 10, 13; 310 dB = hitungan modern).",
           "- Norham Castle dan pabrik gas Batavia tidak lagi punya shot sendiri (v2: semua \"suara di dunia\" di meja cerita); cukup label teks di 16b dan 17d.",
           "- 37c memakai ulang set bandara Short 001 (tanpa logo bandara/maskapai sungguhan).",
           "", "## Urutan pengerjaan",
           "1. v1 disetujui 2026-11-13 dan dirender; ulasan pemilik → naskah v5 + storyboard v2 ini (menunggu tinjauan pemilik).",
           "2. Satu sesi Colab G4: cek semua set (`--cek`) → render produksi per set → `lembar_qa` per set (shot baru 34m, jam saku krem 1a/1b).",
           "3. `tools/sambung_latar.py` (transisi dari kolom Transisi, ekor beku 7f & 14d) → `composition/rakit.py` (J-cut, tanpa ducking).",
           "4. Render HyperFrames 24 fps → `kenyaringan.py` → QA akhir (`qa_render`, `qa_teks`) → pemilik meninjau."]
    open(os.path.join(HERE, "storyboard.md"), "w", encoding="utf-8").write("\n".join(md) + "\n")
    simpan(HERE, shots, total, transisi=tr, ekor_beku=EKOR_BEKU, tempat=TEMPAT, dibuang=DIBUANG)   # tools/rencana_shot.py (+ cek transisi)
    print(f"{len(shots) - 1} shot + layar akhir, total {total:.1f} dtk; shot dekat {dekat}")
    for p in peringatan:
        print("⚠", p)


if __name__ == "__main__":
    main()
