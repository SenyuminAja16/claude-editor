# Profil channel — Turis Apes (`@turisapes`)

Bahasa: **Indonesia** · Pilar: Dunia & Negara · Platform: **YouTube + Facebook saja** (TikTok & Instagram tidak dipakai, pemilik 2026-11-09).
Menggantikan Selayang Bumi (arsip: `arsip/2026-11-09-selayang-bumi/`). Status: **v1 (2026-11-09)**, rancangan rombak di `docs/rombak-2026-11.md`.

## Identitas
- **Konsep:** satu video = **satu fakta unik atau lucu tentang satu kota, daerah, atau negara** (termasuk di Indonesia), diselipi
  lelucon nyeleneh yang menyambung ke **kehidupan sehari-hari di Indonesia**. Format: `fakta` (Shorts) dan `panjang` (16:9).
- **Video panjang (sejak 2026-11-11):** 16:9 ±12 menit, satu tempat + satu pertanyaan besar + satu misi Om Apes, narator Pratama
  (`series/panjang.md`). Shorts tetap format `fakta`; tanpa Short trailer (pemilik 2026-11-11), Short setopik dipasangi Related Video.
- **Janji:** "Fakta tempat paling aneh di dunia — dialami langsung oleh Om Apes, yang selalu sial."
- **Penulisan:** "Turis Apes" (dua kata). Handle `@turisapes`.

## Penonton
- 16–40 tahun, mobile. YouTube Shorts (utama) + Facebook Reels (data 2025–2026: kelompok terbesar 25–44, condong laki-laki, lemah di Gen Z — bukan "paling tua"; humor uang & hidup sehari-hari cocok; caption FB sedikit lebih menjelaskan).
- Yang dicari: fakta yang bikin "hah, serius?" lalu ketawa, dan bisa dikirim ke grup WA.

## Tokoh: Om Apes
- Om-om liburan yang **sering sial**; dia "mengalami" fakta tiap video (kena denda, nyasar, kedinginan, salah kostum). **Format v2: nasib bervariasi** — dari 5 episode minimal 2 akhir berbeda (Om untung, orang lain yang kena, akal-akalannya berhasil, Om jadi penyelamat), karena YPP menolak monetisasi untuk "tokoh dalam situasi sama dengan hasil sama berulang" (seluruh channel).
- **Gaya tokoh B (pemilik 2026-11-11 "B saja"): 2D flat bersambungan** — `tools/om_flat.py` (`Aktor`: pose, jalan, wajah, kedip, goyang, barang di tangan; tokoh pendukung `KASIR`/`PEDAGANG` dari rig yang sama). Berlaku untuk Shorts **dan** video panjang; menggantikan Om semi-realistis `tools/om_apes.py` (pilihan "A" 2026-11-09). Palet dewasa (bukan mainan) agar tidak terbaca konten anak. Status: uji 30 dtk `projects/uji-p1-pembuka/` menunggu reviu pemilik.
- Generator lama: `tools/om_apes.py` (SVG semi-realistis; hanya untuk 001–002 yang sudah tayang). **Ciri tetap:** topi pancing biru, kumis tebal, hidung merah,
  celana pendek, sandal jepit. **Berganti tiap episode:** barang di tangan, baju (kaos warna + "I ♥ [tempat]" / jaket), syal, kacamata —
  kombinasi tidak sama dengan 5 episode terakhir.
- Ekspresi dinamis: mulut ikut narasi (timing kata TTS), kedip, ganti ekspresi di tiap beat (pasrah → kaget → nangis …), topi terbang, keringat.
- Om Apes **pelaku besar** (≥ 50% tinggi layar di adegannya). Default: tidak bicara (narator bercerita, narator boleh menyapa "Om, jangan…"). **Uji lengan "Om bersuara"** (1–2 kalimat reaksi pendek, suara sendiri) 3 vs 3 video — data SolarBalls: tokoh berdialog jauh mengungguli narator (dugaan).

## Tone & suara narasi
- Narator = **teman yang suka cerita sambil ngeledek Om Apes**. Santai: "kamu", "nggak", "banget", "kok". Tanpa "lo/gue".
- Fakta disampaikan datar dan serius, lalu jeda ±0,5 dtk, lalu lelucon (deadpan). Rasa humor ala Zack D. Films — **rasa saja**, bukan tiruan tokoh/tampilan.
- **Suara (pemilik 2026-11-11, setelah uji 6 contoh):** **Shorts = ElevenLabs Putra** (`RWiGLY9uXI70QL540WNd`, speed 1.05), **video panjang = Pratama** (`q8qwd1jY2jS3AWOBeq25`, speed 1.0, stability 0.58, per babak). Brian tidak dipakai: suara Inggris, "Apes" terbaca Inggris. Masing-masing dikunci ≥ 20 episode per format. Model **eleven_turbo_v2_5** + `language_code` id (multilingual_v2 membaca "Apes" ala Inggris; uji 2026-11-11). Ejaan khusus lain bila perlu lewat `channel.json` → `voice.ucapan`.

## Aturan lelucon (wajib)
- **2–3 momen lucu per video**, satu di 10 dtk pertama. Lelucon lahir dari fakta itu sendiri atau dari nasib Om Apes.
- **Harus ngakak, bukan kaku:** pola setup → punchline pendek (≤ 2 kalimat), punchline di kata terakhir. **Blak-blakan & boleh agak dark** (pemilik 2026-11-09).
- **Cerita dulu, lelucon menumpang** (pemilik 2026-11-11, referensi KeepoToon): naskah = satu rantai sebab-akibat lewat perjalanan Om Apes; lelucon adalah akibat dalam cerita itu (story sultan → pinjol), bukan selingan "di Indonesia X, di sana Y" yang memotong alur (maks. 1 per video).
- **Satu kalimat = satu gagasan** (pemilik 2026-11-11): bagian kronologi/akibat dipecah jadi kalimat pendek; angka teknis ("hapus 10 nol") diganti akibat yang terlihat ("nolnya dibuang biar pendek lagi"); tiap langkah bilang *kenapa* ("uangnya sudah nggak ada harganya, jadi…").
- **Istilah inti dijelaskan seperti ke anak SD** (pemilik 2026-11-11): sebut istilahnya (mis. inflasi) lalu jelaskan dari dasarnya dalam 2–3 kalimat pendek tanpa angka; ini lebih utama daripada perumpamaan.
- **Perumpamaan (kalau perlu) = pengalaman yang sudah dialami penonton** (harga naik pas Lebaran), bukan skenario karangan yang harus dibayangkan dulu ("satu tukang bakso, sekampung dikasih sejuta" sulit dicerna — pemilik 2026-11-11).
- **Tanpa lompatan logika** (pemilik 2026-11-11): analogi harus dibangun dulu (kenapa bakso cuma 100 mangkok → semua dapat uang → rebutan → harga naik); istilah seperti "buang nol" dijelaskan dengan akibatnya. Lelucon perbandingan biasa ("kresek dibawa berangkat") = garing; pilih yang kena dompet/nasib (gaji habis, pinjol, dijambret).
- **Sasaran lelucon = kebiasaan & kondisi sehari-hari di Indonesia** (pemilik, review 001 Finlandia v2): gaya nyetir, pamer di IG, cicilan, gaji UMR, ngaku miskin,
  antre, grup WA. Om Apes = wakil orang Indonesia yang mengalaminya, **bukan** satu-satunya sasaran. Contoh yang lolos: "Lampu kuning? Gas. Sein kiri? Belok kanan.
  Klakson? Pengganti salam." · "Yang suka pamer mobil di Instagram mendadak ngaku pengangguran." · "Negara yang bikin gaji UMR terasa kayak privilege."
  Yang disindir **kebiasaan yang kita semua lakukan**, bukan kelompok (suku, agama, daerah, profesi tertentu) dan bukan politik/pejabat.
- **Premis dijabarkan konkret:** kalau lelucon menyebut "gaya X orang Indonesia", sebutkan 2–3 contohnya (bukan berhenti di label).
- **Setiap aksi Om Apes punya konteks:** penonton harus tahu dulu dia di mana dan sedang apa (mis. "Om Apes baru sewa mobil di Helsinki")
  sebelum leluconnya. Tidak ada aksi tiba-tiba tanpa setup (pemilik 2026-11-09, video 001 Finlandia).
- **Tanpa rumus & hitung-hitungan:** penonton tidak boleh harus mikir. Fakta cukup 1–2 angka mencolok yang dibulatkan
  ("sekitar Rp2,4 miliar"); mekanisme diceritakan dengan bahasa awam ("makin kaya, makin mahal"), bukan rumus. Lelucon juga tidak memakai hitungan.
- **Bahan "kehidupan di Indo" yang dipakai:** macet, grup WA keluarga, ojol, harga cabai/bensin, mudik, antre, sinyal hilang, oleh-oleh titipan,
  nawar harga, "damai di tempat", hujan & banjir, gaji UMR, kondangan, cicilan. Pola: "Coba kalau ini berlaku di Indonesia…", "Bayangin kalau…".
- **Dilarang:** menertawakan suku, agama, ras, logat daerah, fisik orang, atau warga lokal sebagai bodoh; politik/partai/tokoh nyata;
  korban tragedi; merek dagang dengan nada negatif. Lelucon **tidak boleh mengarang fakta** dan tidak boleh mengaburkan fakta (penonton tetap
  tahu mana fakta, mana candaan). Episode tragedi → lelucon nol. `guidelines/kepatuhan.md` berlaku penuh.
- Topik daerah di Indonesia: yang ditertawakan situasinya atau Om Apes, **bukan** warganya.

## Gaya visual channel
- **Format v2: gaya gambar penuh dikunci** (`series/fakta.md`); foto asli hanya satu frame "bukti". Aturan lama (v1, 001): **latar = foto/video asli berlisensi** tempat itu (Wikimedia Commons/Openverse; Pexels/Pixabay bila kunci API ada), diambil lewat API, kredit di layar
  bila lisensi meminta. Bukan Google Images/Pinterest/IG/video orang lain. Tanpa gambar AI (pemilik: "jangan bergantung ke codex").
- (v1) Om Apes semi-realistis di atas foto + coretan doodle (lingkaran stabilo, panah, catatan tangan) untuk menunjuk bukti.
- Teks: Kalam 700 (tulisan tangan), putih ber-stroke navy #1D3557, kata aktif di stabilo kuning #FFE66D. Kicker = selotip kuning "📍 [TEMPAT]".
- Tema mesin: `../assets/fakta/theme.py`.

## Motif bunyi Om Apes
- **Pengait aural tetap** (riset monetisasi #12 & "Topik penahan penonton": daya tarik brainrot terutama bunyi): `library/sfx/om-apes-sial.mp3` (nasib sial) dan `library/sfx/om-apes-untung.mp3` (nasib untung), buatan studio, bebas klaim.
- Dipakai **di setiap video**: satu kali di detik 0–3 (reaksi Om di frame pertama) dan satu kali di punchline/nasib akhir — pilih motif sesuai nasib episode. Tidak lebih dari 3 kali per Short (bukan tempelan).
- Salin ke `composition/assets/sfx/` dan daftarkan di `sfx.json`. Motif tidak diganti selama ≥ 20 episode (pengenal, sama seperti suara narator).

## Brand
- Aset & teks: `brand/final/` (logo wajah Om Apes kaget, banner, sampul FB, watermark) + `brand/final/about.md` (deskripsi, intro, pengaturan). Dibuat dari `tools/om_apes.py`, tanpa Codex.
- Ajakan (format v2: **di caption + komentar sematan, tidak diucapkan**): "Kirim ke grup WA keluarga, biar nggak dikira hoaks", "Om Apes ke mana lagi besok? Tulis di komentar."

## Aturan khusus channel
- Tanpa #fyp / #viral. Deskripsi tidak menyebut channel lain.
- Fakta, angka, dan aturan wajib bersumber (`guidelines/riset-fakta.md`); konversi ke rupiah dihitung saat produksi dengan kurs bertanggal.

## Riwayat perubahan
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — motif bunyi Om Apes (sial/untung) dibuat dan diwajibkan; penyesuaian fungsi channel dengan riset (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — gaya tokoh B: 2D flat bersambungan `tools/om_flat.py` untuk Shorts & video panjang, membatalkan pilihan A semi-realistis (pemilik: "atau mungkin style animasinya diubah sekalian" → "B saja").
- 2026-11-11 — format kedua `panjang` (16:9) di channel yang sama (riset "Video panjang Turis Apes"; pemilik: "oke siapkan mesin dulu").
- 2026-11-11 — model suara Turbo 2.5 + bahasa Indonesia (pemilik: "model selain v2 cocok semua" — v2 membaca "Apes" ala Inggris).
- 2026-11-11 — suara Shorts Putra, video panjang Pratama, Brian dilepas; kamus ucapan "Om Apes" (pemilik: "untuk long bagus pratama … short lebih cocok putra … apes nya masih menggunakan e yang satunya").
- 2026-11-11 — format v2: nasib Om bervariasi (YPP), Om pelaku besar + uji bersuara, suara Brian dikunci ≥ 20 episode, data penonton FB, gaya gambar penuh, ajakan pindah ke caption (pemilik 2026-11-11: "untuk perombakan terkait short kerjakan saja asal berdasarkan data"; `reports/Monetisasi YouTube Facebook Turis Apes.md`).
- 2026-11-11 — satu kalimat satu gagasan, angka teknis diganti akibatnya (pemilik: dtk 50–64 naskah 002 "agak sulit dicerna").
- 2026-11-11 — istilah inti dijelaskan seperti ke anak SD, didahulukan dari perumpamaan (pemilik saat review naskah 002).
- 2026-11-11 — perumpamaan dari pengalaman nyata penonton (pemilik: bakso "perumpaannya sulit dicerna").
- 2026-11-11 — cerita dulu, lelucon menumpang; perbandingan "di Indonesia X" maks. 1 (pemilik: referensi KeepoToon saat review naskah 002).
- 2026-11-11 — lelucon "naik harga" wajib menyentuh dompet penonton (gaji UMR, pinjol), bukan sekadar perbandingan; analogi & mekanisme dijelaskan langkah demi langkah tanpa lompatan; tempat disebut jelas ("Harare, ibu kota Zimbabwe") (pemilik saat review naskah 002 v2).
- 2026-11-09 — sasaran lelucon = kebiasaan/kondisi di Indonesia (blak-blakan), premis dijabarkan konkret (pemilik saat review 001 Finlandia v2: "lelucon jangan diarahkan ke om apes tapi langsung orang/kondisi di indonesia … joksnya blak-blakan … penjelasan gaya nyetir orang indonesia").
- 2026-11-09 — lelucon ngakak & boleh agak dark (nasib Om Apes), setup dulu, tanpa rumus/hitungan, "di Indonesia" bukan "di sini" (pemilik saat review 001 Finlandia: "konsep naskahnya aga aneh … tanpa konteks … jangan gunakan kata ganti disini … tidak perlu sampai rumus … joksnya dibikin ngakak … agak dark joksnya").
- 2026-11-09 — dibuat dari rombak Selayang Bumi (pemilik: "fakta unik atau lucu tentang suatu kota/daerah/negara … joks nyeleneh … kehidupan di indo";
  "tidak perlu seri"; nama "gass Turis Apes"; tokoh "yang a saja" (Om Apes semi-realistis); "barangnya juga ganti ganti"; suara "pakai putra";
  "rencana hanya youtube dan facebook saja"; "jangan bergantung ke codex").
