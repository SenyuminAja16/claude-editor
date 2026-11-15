# QA per shot — Short 002 "Cuma Mau Belanja" (render produksi v1, 2026-11-15)

Render: Colab G4 (RTX PRO 6000), EEVEE s64, 1080×1920, 24 fps, 1.829 frame (shot 2a = kilat di komposisi). CU: `render-colab.md`.
Lembar QA: `tools/.cache/colab/satpam-mal-qa/qa-colab/qa-*/NN_<shot>.jpg` (`lembar_qa.py`).

| Shot | Hasil | Catatan |
|---|---|---|
| 1a | ✅ | Kamu menyerahkan ransel, satpam menyapukan tongkat |
| 1b | ✅ (ulang) | v1: kepala satpam yang membungkuk menutup separuh kanan bingkai mulai f55 → kamera dipindah ke sisi kiri-depan satpam; ulang: wajah Kamu heran + tutup ransel terbuka |
| 2a | — | kilat putih dibuat di komposisi (latar hitam) |
| 2b | ✅ | crane mundur: meja → gerbang → plaza → palang parkir & satpam cermin |
| 3a | ✅ | turis berjalan, motor, neon |
| 3b | ✅ | lonjakan f324/334/341 = kilat ledakan + getar kamera (disengaja) |
| 3c | ✅ | api & asap di belakang, orang berlari ke arah kamera (tanpa detail), tanpa luka |
| 3d | ✅ | pekerja memasang gerbang, LED menyala |
| 4a | ✅ | fasad hotel, naik ke puncak |
| 4b | ✅ | tamu lewat gerbang |
| 4c | ✅ lemah | satpam dengan cermin kolong jelas; rekan yang membuka bagasi tidak terbaca |
| 4d | ✅ | garis jingga jalur taksi sampai depan lobi |
| 4e | ✅ | lonjakan f930 = tiang kanopi lewat di depan kamera pengejar (wajar); satpam mendekat tidak terlihat |
| 4f | ✅ | lonjakan f949–973 = kilat, kaca, getar (disengaja); tanpa orang |
| 5a | ✅ lemah | pot & bollard kecil di kejauhan; taksi lewat di jalan |
| 5b | ✅ | tamu + koper lewat gerbang trotoar |
| 5c | ✅ | satpam parkir dengan cermin, pintu belakang mobil terbuka |
| 6a | ✅ | tamu dari belakang, wajah tidak pernah terlihat |
| 6b | ✅ | pemasok membawa kardus bunga, troli di dok "Khusus Karyawan" |
| 6c | ✅ | restoran kosong → kilat (f1427–1430 putih penuh) → bola api, kaca; tanpa orang |
| 7a | ✅ (ulang) | v1: ransel diam di tepi kiri (kunci CONSTANT di frame awal) + satpam gerbang masuk tepi kanan → diperbaiki; ulang: ransel berjalan masuk terowongan X-ray |
| 7b | ✅ | layar X-ray berwarna palsu |
| 7c | ✅ | tangan bersarung + tas jinjing terbuka, satpam mengintip isi |
| 8a | ✅ | ransel dikembalikan, senyum |
| 8b | ✅ | Kamu masuk, crane naik memperlihatkan semua lapis |
| akhir | ✅ | tahan; teks akhir di komposisi |

Bisa diperbaiki bila pemilik minta: 4c (rekan & bagasi), 5a (pot/bollard lebih besar, taksi berbelok di depan kanopi).

## v2 (2026-11-15, sesudah masukan pemilik: latar putih, petugas jalan mundur, benda saling tembus)

Render: Colab G4, s64 1080×1920, semua set A–D dirender ulang (CU di `render-colab.md`, sesi 2). Lembar QA: `tools/.cache/b3d/satpam-mal/qa-v2/`.
Cek tabrakan otomatis (`--tabrakan`, tiap 2 frame, semua shot) sebelum render: bersih kecuali hal yang wajar. Yang wajar: tangan bertumpu di meja ≤ 3 cm, roda/kaki di bidang lantai, langkah samping satpam bercermin kolong, puing ledakan, dan lutut pekerja yang berlutut (3d) masuk ke lantai tetapi tidak terlihat.

| Shot | Hasil v2 | Perubahan |
|---|---|---|
| 1b / 2b | ✅ | satpam tidak lagi membungkuk sampai kepalanya masuk ransel (dulu 43 cm) |
| 2a | ✅ | cuplikan 3 ledakan (Kuta f30–39 dari 3b · Marriott f6–15 dari 4f · restoran f49–59 dari 6c), kilat putih 0,12 dtk per potongan |
| 3a | ✅ | turis di lajur per arah (dulu berpapasan saling tembus), motor parkir kiri digeser |
| 3c | ✅ | motor lewat disembunyikan (dulu pelari menembusnya) |
| 3d | ✅ | gerbang sudah terpasang; pekerja berlutut menghadap tiang kiri, rekan memegang tiang kanan (dulu tiang menembus pekerja) |
| 4b | ✅ | kaki tamu di atas pelataran (0,16 m), bukan terbenam |
| 4c / 5c | ✅ | cermin kolong mengarah ke kolong mobil (dulu ke samping dan 30–40 cm di bawah aspal) |
| 4e | ✅ | satpam lobi berjalan menghadap mobil (dulu mundur) |
| 5a | ✅ | taksi di lajur dekat trotoar (dulu mobil merah menembus taksi) |
| 5b | ✅ | tamu ke depan gerbang dulu, lalu lurus lewat tengahnya; koper mengikuti di belakang (dulu menembus tiang kiri) |
| 6b | ✅ | pemasok mendorong troli dari gagang, menghadap pintu (dulu jalan mundur); pembawa kardus berjalan di sisi mobil bak (dulu menembus bak); daun pintu terbuka lebar |
| 7c | ✅ | satpam lebih jauh dari tas, lengan di atas meja (dulu tutup tas menembus wajah) |
| 8a | ✅ | ransel berhenti 0,3 m dari Kamu (dulu menyentuh mata) |
| 8b / akhir | ✅ | Kamu memutar ke depan gerbang (dulu kepala menembus tiang); pengunjung antre memutari p1; pengunjung dalam mal di lorong (dulu menembus dinding & rak toko); p0 menepi |

## v3 (2026-11-15, permintaan pemilik: 2a jadi satu bingkai 3 kolom, tanpa efek suara)

Hanya komposisi yang diubah; latar 3D tetap render Colab v2, tanpa render Blender ulang dan tanpa CU tambahan. Render: `renders/satpam-mal-v3.mp4` (−14,02 LUFS, −1,49 dBTP).
qa_render PASS (0 gagal, 3 peringatan yang sama dengan v2) · qa_teks 102 kejadian, 0 peringatan (`renders/qa-teks-v3/`).

| Shot | Hasil v3 | Perubahan |
|---|---|---|
| 2a | ✅ | 3 kolom berdampingan: Kuta (3b f31–61) · Marriott (4f f7–37) · restoran (6c f49–59, diperlambat + dorong-masuk pelan). Titik awal diukur agar tidak ada bingkai putih. Kilat putih dihapus; semua efek suara 2a dihapus, jadi di 4,0–5,3 dtk hanya narasi. Teks "Gara-gara bom." tetap terbaca di atas kolom |
