# Profil channel — Turis Apes (`@turisapes`)

Bahasa: **Indonesia** · Pilar: Dunia & Negara · Platform: **YouTube + Facebook saja** (TikTok & Instagram tidak dipakai, pemilik 2026-11-09).
Menggantikan Selayang Bumi (arsip: `arsip/2026-11-09-selayang-bumi/`). Status: **v1 (2026-11-09)**, rancangan rombak di `docs/rombak-2026-11.md`.

## Identitas
- **Konsep:** satu video = **satu fakta unik atau lucu tentang satu kota, daerah, atau negara** (termasuk di Indonesia), diselipi
  lelucon nyeleneh yang menyambung ke **kehidupan sehari-hari di Indonesia**. **Tanpa seri** (format tunggal `fakta`).
- **Janji:** "Fakta tempat paling aneh di dunia — dialami langsung oleh Om Apes, yang selalu sial."
- **Penulisan:** "Turis Apes" (dua kata). Handle `@turisapes`.

## Penonton
- 16–40 tahun, mobile. YouTube Shorts (utama) + Facebook Reels (penonton lebih tua & lebih banyak laki-laki → caption FB sedikit lebih menjelaskan).
- Yang dicari: fakta yang bikin "hah, serius?" lalu ketawa, dan bisa dikirim ke grup WA.

## Tokoh: Om Apes
- Om-om liburan yang **selalu sial dan pasrah**; dia "mengalami" fakta tiap video (kena denda, nyasar, kedinginan, salah kostum).
- Generator: `tools/om_apes.py` (SVG semi-realistis, digambar tanpa Codex). **Ciri tetap:** topi pancing biru, kumis tebal, hidung merah,
  celana pendek, sandal jepit. **Berganti tiap episode:** barang di tangan, baju (kaos warna + "I ♥ [tempat]" / jaket), syal, kacamata —
  kombinasi tidak sama dengan 5 episode terakhir.
- Ekspresi dinamis: mulut ikut narasi (timing kata TTS), kedip, ganti ekspresi di tiap beat (pasrah → kaget → nangis …), topi terbang, keringat.
- Om Apes **tidak bicara sendiri** (narator yang bercerita); reaksinya visual. Narator boleh menyapanya ("Om, jangan…").

## Tone & suara narasi
- Narator = **teman yang suka cerita sambil ngeledek Om Apes**. Santai: "kamu", "nggak", "banget", "kok". Tanpa "lo/gue".
- Fakta disampaikan datar dan serius, lalu jeda ±0,5 dtk, lalu lelucon (deadpan). Rasa humor ala Zack D. Films — **rasa saja**, bukan tiruan tokoh/tampilan.
- **Suara brand: ElevenLabs Putra** (`RWiGLY9uXI70QL540WNd`, `eleven_multilingual_v2`, speed 1.05; pilihan pemilik 2026-11-09). Cadangan: Edge id-ID-ArdiNeural.
  Catatan: Putra juga suara Lembar Zaman → diputuskan saat rombak pilar 3.

## Aturan lelucon (wajib)
- **2–3 momen lucu per video**, satu di 10 dtk pertama. Lelucon lahir dari fakta itu sendiri atau dari nasib Om Apes.
- **Harus ngakak, bukan kaku:** pola setup → punchline pendek (≤ 2 kalimat), punchline di kata terakhir. **Blak-blakan & boleh agak dark** (pemilik 2026-11-09).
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
- **Latar = foto/video asli berlisensi** tempat itu (Wikimedia Commons/Openverse; Pexels/Pixabay bila kunci API ada), diambil lewat API, kredit di layar
  bila lisensi meminta. Bukan Google Images/Pinterest/IG/video orang lain. Tanpa gambar AI (pemilik: "jangan bergantung ke codex").
- Om Apes semi-realistis di atas foto + coretan doodle (lingkaran stabilo, panah, catatan tangan) untuk menunjuk bukti.
- Teks: Kalam 700 (tulisan tangan), putih ber-stroke navy #1D3557, kata aktif di stabilo kuning #FFE66D. Kicker = selotip kuning "📍 [TEMPAT]".
- Tema mesin: `../assets/fakta/theme.py`.

## Brand
- Aset & teks: `brand/final/` (logo wajah Om Apes kaget, banner, sampul FB, watermark) + `brand/final/about.md` (deskripsi, intro, pengaturan). Dibuat dari `tools/om_apes.py`, tanpa Codex.
- CTA: "Kirim ke grup WA keluarga, biar nggak dikira hoaks", "Om Apes ke mana lagi besok? Tulis di komentar."

## Aturan khusus channel
- Tanpa #fyp / #viral. Deskripsi tidak menyebut channel lain.
- Fakta, angka, dan aturan wajib bersumber (`guidelines/riset-fakta.md`); konversi ke rupiah dihitung saat produksi dengan kurs bertanggal.

## Riwayat perubahan
- 2026-11-09 — sasaran lelucon = kebiasaan/kondisi di Indonesia (blak-blakan), premis dijabarkan konkret (pemilik saat review 001 Finlandia v2: "lelucon jangan diarahkan ke om apes tapi langsung orang/kondisi di indonesia … joksnya blak-blakan … penjelasan gaya nyetir orang indonesia").
- 2026-11-09 — lelucon ngakak & boleh agak dark (nasib Om Apes), setup dulu, tanpa rumus/hitungan, "di Indonesia" bukan "di sini" (pemilik saat review 001 Finlandia: "konsep naskahnya aga aneh … tanpa konteks … jangan gunakan kata ganti disini … tidak perlu sampai rumus … joksnya dibikin ngakak … agak dark joksnya").
- 2026-11-09 — dibuat dari rombak Selayang Bumi (pemilik: "fakta unik atau lucu tentang suatu kota/daerah/negara … joks nyeleneh … kehidupan di indo";
  "tidak perlu seri"; nama "gass Turis Apes"; tokoh "yang a saja" (Om Apes semi-realistis); "barangnya juga ganti ganti"; suara "pakai putra";
  "rencana hanya youtube dan facebook saja"; "jangan bergantung ke codex").
