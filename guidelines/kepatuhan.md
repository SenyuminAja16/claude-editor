# Kepatuhan (wajib, tidak boleh dilonggarkan lapisan lain)

- **Akurasi:** setiap fakta dicek ke sumber tepercaya (`riset-fakta.md`).
- **Keselamatan (mis. seri lifehack):** isi mengikuti panduan resmi (BNPB, Basarnas, Palang Merah, Kemenkes,
  atau lembaga setara untuk EN), bukan karangan.
- **Kesehatan:** jangan menakut-nakuti, jangan memberi saran medis. Topik medis berat dicek ke dokter.
  Nama/tokoh tidak boleh mengesankan otoritas medis.
- **Kisah Islami:** Nabi ﷺ, keluarga beliau, dan para sahabat **tidak divisualkan** (Fatwa MUI No. 12/1988),
  cukup ditampilkan sebagai cahaya atau tidak ditampilkan. Rujukan wajib Al-Qur'an & hadis sahih,
  dengan nomor ayat/hadis. Naskah direviu ustaz sebelum tayang.
- **Kesehatan & keselamatan (rinci):** tidak ada dosis, merek obat/suplemen, diagnosis; tidak bertentangan dengan otoritas
  kesehatan lokal (YouTube); langkah keselamatan hanya dikutip dari lembaga resmi dengan atribusi lisan; tanpa aksi yang mudah
  ditiru; sumber tampil di layar (panel sumber kesehatan YouTube tidak tersedia di Indonesia). Hindari vaksin, kanker/pengobatan
  alternatif, diet, bunuh diri, aborsi kecuali ada sumber otoritas + reviu dokter.
- **Visual tubuh:** tanpa gore/visual medis nyata; organ bentuk tertutup, darah sebagai partikel, penampang lewat "jendela";
  konteks edukasi harus ada di gambar/audio (bukan hanya judul/deskripsi).
- **Kekerasan, perang, kematian:** simbolik saja (siluet, potong sebelum benturan, benda yang tertinggal, penghitung/grid ikon);
  tidak pernah darah, luka, atau jenazah, bahkan distilisasi. Thumbnail tanpa senjata realistis.
- **Merek dagang:** nama boleh disebut; **logo, kemasan, maskot asli tidak ditampilkan**; nama ditulis dengan font channel;
  produk digambar generik; thumbnail bebas logo; deskripsi "Tidak berafiliasi dengan / Not affiliated with [Merek]".
- **Orang nyata:** klaim negatif hanya sebagai fakta tercatat bersumber; tokoh digambar generik + kartu nama (tanpa jiplak foto/
  karikatur); dialog rekaan ditandai atau dihindari. Hati-hati KUHP Pasal 439 (pencemaran orang yang sudah meninggal) dan
  UU ITE Pasal 27A (individu). Tokoh yang sedang berperkara hukum aktif → ditahan.
- **Sejarah sensitif Indonesia:** 1965/PKI (TAP MPRS XXV/1966), SARA, Timor Timur, Papua kontemporer, framing konspirasi → tidak dibuat.
- **Kisah Islami (rinci):** larangan visualisasi mencakup siluet, bayangan, cahaya berbentuk manusia, aktor suara, dan tokoh
  bernama yang kelak menjadi sahabat; malaikat tidak digambar. Ayat dari sumber resmi dengan tasykil + rujukan QS [surah]: ayat,
  tidak dianimasikan per huruf, tidak di atas musik. Ustaz mereviu **naskah dan visual** (snapshot) sebelum `siap-upload`.
- **Hindari:** politik & konflik aktif (perbatasan, Israel–Palestina, China–Taiwan), SARA, stereotip atau
  merendahkan negara/suku, tragedi baru yang korban/keluarganya masih hidup, adegan sadis.
- **Anti *inauthentic content*:** tiap episode punya cerita & nilai yang berbeda. Jangan satu rumus naskah diulang.
- **Hak cipta:** musik, font, dan aset hanya yang berlisensi komersial. Jangan meniru karakter atau gaya channel lain
  sampai bisa dikira milik mereka.

## Pemeriksaan otomatis
Aturan yang bisa dideteksi dari teks ada di `guidelines/kepatuhan-cek.json` dan dijalankan `tools/cek_kepatuhan.py`
(otomatis di `produce.sh`). Aturan baru di file ini yang bisa dicek mesin → tambahkan regex-nya di sana. Visual & nada tetap dicek manual.

## Riwayat perubahan
- 2026-11-07 — pemeriksaan otomatis `kepatuhan-cek.json` + `tools/cek_kepatuhan.py` (permintaan pemilik: optimasi skill).
- 2026-11-07 — rincian kesehatan/keselamatan, visual tubuh, kekerasan, merek, orang nyata, sejarah sensitif, Kisah Islami (permintaan pemilik: terapkan ke pilar lain; deep research `reports/Style bible pilar Sains dan Sejarah.md`).
- 2026-11-07 — dipindahkan dari "Aturan wajib" di `rencana-konten.md`.
