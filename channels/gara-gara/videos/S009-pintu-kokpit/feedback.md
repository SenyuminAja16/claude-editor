# Feedback & temuan — Kenapa pintu kokpit pesawat selalu dikunci?

Catat setiap permintaan revisi/temuan. Kolom "Dinaikkan ke" diisi bila aturan berlaku untuk video berikutnya
(guidelines/… · channels/<pilar>/… · channels/<pilar>/<channel>/… · hanya video ini).

| Tanggal | Dari | Permintaan / temuan | Tindakan | Dinaikkan ke |
|---|---|---|---|---|
| 2026-11-21 | pemilik | v1: "detik 7 ada yang ngebug" | Pilot di 2a berputar sentak ±7,1 dtk: `tokoh.jalan(rotz=…)` menyimpan kunci "tahan arah" dari nilai properti saat itu (sudah ditimpa `putar`), bukan dari kurva → arah melompat. Diperbaiki di `tools/b3d/tokoh.py` (jalan & putar membaca arah dari kurva) | tools/b3d/tokoh.py |
| 2026-11-21 | pemilik | Saat narasi pesawat jatuh / Pegunungan Alpen, tampilkan pesawat jatuh sungguhan dengan asap mengepul, jangan hanya gunung | 5g: pesawat menukik ke lereng, hilang di balik punggung gunung, lalu asap tebal mengepul + cahaya api di pangkal (tanpa puing/korban) | hanya video ini (selaras memori visual ledakan boleh) |
| 2026-11-21 | pemilik | Detail kecil belum terlihat; contoh jendela depan pesawat, tekstur | Kokpit: kaca depan bersekat + wiper + pelindung silau + layar instrumen berisi + panel atas bertombol; kabin: kain kursi, karpet bermotif, bingkai jendela + tirai, gagang bagasi; luar pesawat: jendela kabin & kokpit, garis pintu | channels/gara-gara/gaya-visual.md |
| 2026-11-21 | pemilik | "Tidak perlu pernik-pernik putih cahaya" | `debu()` dibuang dari semua set; detail diganti lewat tekstur & benda | channels/gara-gara/gaya-visual.md |
| 2026-11-21 | pemilik | "Buat sedetail mungkin semuanya" | v2: pass bahan global (`3d/detail.py`: kain, kulit, rambut, noda pakai), sekat & pintu (CCTV, rambu, telepon awak, pemadam, pelat tendang, sekrup), kursi (sabuk, meja lipat, kantong + kartu), seragam (epolet, dasi, lencana), ruang keluarga, kantor penyelidik, lapangan, maket, asap & gunung | channels/gara-gara/gaya-visual.md |
| 2026-11-21 | pemilik | "Hapus semua pil" (pil judul di atas layar terasa seperti subtitle ke-2, dobel dengan label tanggal) | Pil judul dihapus dari rakit.py; label tanggal gantung kembali ke posisi semula | channels/gara-gara/series/shorts.md |
| 2026-11-21 | pemilik | Thumbnail "dibuat lebih rame lagi dengan detailnya" | Codex: kabin penuh detail (pintu berpanel+sekrup, CCTV, rambu, telepon, pemadam, papan tombol merah, kursi, jendela bergunung), kapten panik menggedor + penumpang & pramugari cemas di latar; tidak lagi latar buram polos | memori thumbnail-metadata | → DIBATALKAN: pemilik "seperti sebelumnya aja, yang ini terlalu ai" → kembali ke pola Short 001 (polos). Versi ramai disimpan di codex-thumb-ramai/
