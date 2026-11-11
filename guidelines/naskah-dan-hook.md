# Naskah & hook (umum)

Hook spesifik per channel ada di `channels/<pilar>/<channel>/hooks.md`. File ini hanya memuat prinsip umum.

## Struktur dasar
Template 8 beat (riset 2026-11-09, `reports/Framework struktur konten video pendek.md`). Tandai tiap adegan di `script.json` dengan `"beat"`;
`tools/cek_naskah.py` mengecek urutan & waktunya (PERINGATAN, tidak memblokir). Seri boleh menerjemahkan (lihat bawah).

| # | `beat` | 60 dtk | 90 dtk | Isi | Dasar |
|---|---|---|---|---|---|
| 1 | `hook` | 0–2 | 0–3 | Satu visual + satu kalimat yang membuka pertanyaan spesifik; teks layar ≤ 6 kata, terbaca tanpa suara | celah rasa ingin tahu (Loewenstein; Gruber 2014) |
| 2 | `janji` | 2–7 | 3–8 | Pintu masuk dari hidup penonton ("kamu/kita", benda/kebiasaan/mitos yang dikenal) + janji jawaban konkret | memo MrBeast, foreshadow Hoyos |
| 3 | `kira` | 7–14 | 8–20 | Yang biasanya dikira orang / situasi biasa (boleh dipegang tokoh) | Muller 2008 (bukti terkuat, d ≈ 0,8) |
| 4 | `tapi` | 14–22 | 20–32 | Fakta bersumber yang membantahnya + membuka sub-pertanyaan | Muller, ABT |
| 5 | `maka` | 22–40 | 32–60 | Rantai sebab 2 (60 dtk) / 3 (90 dtk) langkah: "tapi… makanya…", **bukan** "lalu… lalu…"; re-hook tiap ≤ 20 dtk | South Park / ABT |
| 6 | `twist` | 40–48 | 60–72 | Sudut kejutan yang membingkai ulang beat 3 — momen kagum | Berger & Milkman (kagum +30% dibagikan) |
| 7 | `jawaban` | 48–55 | 72–84 | Jawaban eksplisit untuk pertanyaan hook | bayar lunas rasa penasaran |
| 8 | `bekal` | 55–60 | 84–90 | **Satu** kalimat yang enak diceritakan ulang, lalu **berhenti** (idealnya mengalir balik ke hook → ditonton ulang) | STEPPS, Hoyos |

Tambahan opsional: `kuis` (jeda "menurutmu?" 1–1,5 dtk), `cta`. Timing = sintesis riset, disetel ulang lewat `/evaluasi`.
- **Berhenti setelah jawaban:** ≤ 8 dtk dari akhir `jawaban` ke akhir video, **di luar adegan CTA**. Jangan tutup dengan nada sedih (−16% dibagikan).
- **CTA bersuara wajib** (pemilik 2026-11-09, review 001 Indomie): adegan `outro` (`beat`/`klaim` `"cta"`) diberi `vo` **satu kalimat** ajakan komentar
  yang terkait isi video (mis. "Menurut kalian, …? Tulis di komentar."), ±4–5 dtk, teks layar ≤ 6 kata. Uji "tanpa CTA bersuara" dihentikan.
  Ajakan yang sama juga di caption + komentar sematan. Satu ajakan saja (bukan tumpukan like-komen-share).
- **Checklist manual** (tidak bisa dicek mesin): inti video bisa diucapkan dalam satu kalimat sebelum menulis; satu beat dirancang untuk kagum;
  tiap adegan melayani pertanyaan utama (fakta "seru tapi lepas" dibuang — *seductive details*); klaim abstrak diberi angka/gambar konkret.
- **Seri boleh menimpa struktur ini** lewat baris di `series/<seri>.md` (dibaca `cek_naskah`): `Batas keras N dtk`, `Maks N kata`, `Jawaban maks N%`, `Urutan beat: …`, `CTA bersuara: tidak`. Turis Apes format v2 memakai semuanya (jawaban di depan, tanpa CTA bersuara) berdasarkan bedah 35 Shorts 2026-11-11.
- **Per seri:** Mitos atau Fakta — vonis tetap ≤ dtk 5; `jawaban` = mekanismenya, jeda "menurutmu?" = `kuis`.
  Kisah & Sejarah — beat 3–5 = Story Spine ("Setiap hari… Suatu hari… Karena itu… Karena itu… Sampai akhirnya…"); `kira`/`tapi` boleh berupa
  harapan tokoh yang dipatahkan. Topik tanpa "lawan" (Tubuh & Sains, objek Dunia & Negara) boleh kishōtenketsu: benda biasa → cara kerja →
  sudut kejutan → melihat benda itu dengan cara baru. Seri 35–55 dtk: skala proporsional, `maka` cukup 1 langkah, `twist` boleh menyatu dengan `jawaban`.
- Durasi target 60–90 detik, **maksimal 2 menit** (pemilik 2026-11-07; >90 dtk tetap jadi Reel di Facebook: batas 90 dtk hanya untuk Reels API, `tools/upload_fb.py` memakai jalur video Page dan terbukti jadi Reel terjadwal, 2026-11-09); kejelasan penjelasan lebih penting daripada singkat (permintaan pemilik 2026-11-07). Seri boleh menetapkan lain.
- Berseri ("Part 1 / Part 2") hanya kalau cerita memang butuh. Jangan dipotong paksa.

## Prinsip hook
- Detik pertama sudah ada gerak + pertanyaan atau kejutan. Tidak boleh dibuka dengan logo, salam, atau "Halo guys".
- Teks layar di detik 0–1 memuat inti rasa penasaran (≤ 6 kata).
- Hook harus dibayar lunas di dalam video. Dilarang clickbait yang tidak dijawab.
- **Pintu masuk dari penonton (ID):** kalau objeknya asing, hubungkan ke hidup penonton di 0–3 dtk (benda, kebiasaan, mitos,
  berita yang mereka kenal), bukan di tengah video. Tutup dengan **satu kalimat bekal** yang enak diceritakan ulang
  ("Jadi, kalau ada yang bilang…, sekarang kamu tahu…"). (Pemilik 2026-11-09: topik terasa random bagi awam.)
- Variasikan bentuk hook (pertanyaan, pernyataan mengejutkan, situasi "bayangkan", angka, kontras).
  Jangan memakai kalimat pembuka yang sama dua episode berturut-turut (risiko *inauthentic content*).

## Bahasa
- **ID:** santai tapi rapi, kalimat pendek, boleh slang ringan sesuai profil channel. Bukan bahasa baku kaku.
- **Sebut tempatnya, bukan "di sini" (ID):** Indonesia/daerah disebut namanya: "di Indonesia", "di Jakarta", "orang Surabaya".
  "Di sini/sini" ambigu bagi penonton (pemilik 2026-11-09, video 001 Finlandia). `cek_naskah` memberi PERINGATAN.
- **EN:** ditulis ulang untuk penonton global, bukan terjemahan harfiah. Contoh dan perbandingan boleh berbeda.
- Satu kalimat narasi ≈ satu adegan/caption. Hindari kalimat > 15 kata.

## Cara bercerita: satu rantai sebab-akibat (referensi pemilik 2026-11-11)
Contoh acuan: KeepoToon "Beton 500 Ton yang Diputar Pakai Tangan" (youtube.com/shorts/W97niA9Aq64).
- Tiap kalimat menjawab kalimat sebelumnya (soalnya… padahal… tapi… ternyata…), bukan daftar fakta. Kalau satu kalimat bisa dibuang tanpa merusak rantai, buang.
- Satu mekanisme inti, dijelaskan dulu, lalu **satu** analogi sehari-hari yang pendek (1–2 kalimat).
- Angka sedikit dan dibuat terasa (pembanding benda nyata). Fakta tambahan yang bagus tapi keluar rantai → buang, simpan untuk episode lain.
- Lelucon menyatu di dalam cerita (ucapan/aksi tokoh), bukan selingan terpisah.
- Penutup = ironi yang membalik hook, lalu bekal + CTA.

## Riwayat perubahan
- 2026-11-11 — aturan struktur per seri yang dibaca mesin (Turis Apes format v2) (pemilik 2026-11-11: "untuk perombakan terkait short kerjakan saja asal berdasarkan data"; `reports/Monetisasi YouTube Facebook Turis Apes.md`).
- 2026-11-11 — cara bercerita satu rantai sebab-akibat dari video referensi KeepoToon (pemilik saat review naskah 002 Zimbabwe: "masih kurang suka cara penjelasannya, coba anda lihat video ini").
- 2026-11-09 — video > 90 dtk tetap terjadwal & jadi Reel lewat API jalur video Page (terbukti upload Turis Apes 001; cek ulang aturan 001 Finlandia).
- 2026-11-09 — sebut "di Indonesia"/nama daerah, bukan "di sini" (pemilik saat review 001 Finlandia: "jangan gunakan kata ganti disini").
- 2026-11-09 — CTA bersuara kembali jadi default, uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?").
- 2026-11-09 — template 8 beat + field `beat` + berhenti setelah jawaban + uji tanpa CTA bersuara (pemilik: "implementasikan" hasil riset struktur konten).
- 2026-11-09 — pintu masuk dari penonton di 0–3 dtk + kalimat bekal di penutup (pemilik: "kenapa saya harus tahu ini").
- 2026-11-07 — dibuat.
- 2026-11-07 — durasi target jadi 60–90 dtk, kejelasan > singkat (feedback pemilik, video 001).
- 2026-11-07 — batas durasi maksimal 2 menit (permintaan pemilik).
- 2026-11-07 — koreksi batas durasi Facebook (pertanyaan pemilik "facebook maksimal 90 detik?").
- 2026-11-11 — pembuka = **satu gagasan saja** (003 v1 menjejalkan "bekas dasar danau" + "4 m di bawah laut" di kalimat pertama → membingungkan); gagasan kedua di adegan berikutnya. Visual pembuka = satu gambar yang langsung menjawab "di mana yang tinggi, di mana yang rendah", label benda utama (pemilik, 003).
