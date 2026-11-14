---
name: naskah
description: Tulis naskah satu episode (ID; EN diarsip sejak 2026-11-09) dari research.md ke composition/script.json — hook dari bank v2, tiap kalimat merujuk nomor klaim, nada per channel, durasi per format seri — lalu lolos tools/cek_naskah.py + cek_kepatuhan.py. Pakai saat pemilik minta "naskah", "tulis naskah", "/naskah <video>", atau video berstatus `naskah`.
---

# Naskah satu episode

> **Fokus channel ID (2026-11-09):** channel EN diarsip (`arsip/2026-11-09-channel-en/`). Semua video `--bahasa id`; abaikan langkah/aturan EN di bawah kecuali channel EN dihidupkan lagi.

Argumen: folder video (`channels/<pilar>/videos/<NNN-slug>`) atau `<pilar> <NNN>`. Status video harus `naskah`
(riset selesai lewat `/riset-topik`). Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca (berurutan)
`guidelines/naskah-dan-hook.md` → `guidelines/kepatuhan.md` → `channels/<pilar>/pilar.md` → `series/<seri>.md` (durasi, beat, aturan)
→ `profile.md` + `hooks.md` channel tujuan (`meta.json` `"bahasa"`; nada, kata terlarang, bank hook) → `research.md` video
(terutama "Bahan naskah", "Hook terpilih", "Dibuang", "Sensitivitas") → `feedback.md` video.
Contoh format: `channels/_template/contoh/script.json`.

## 1. Kerangka
- Beat mengikuti `series/<seri>.md` (mis. Mitos atau Fakta: mitos → jeda "menurutmu?" → bukti → **vonis ≤ dtk 5** → alasan → kartu sumber).
- **Turis Apes format v2 (sejak 003):** 45–60 dtk, ≤ 130 kata (GAGAL > 62 dtk / > 130 kata), urutan `hook → janji → kira → tapi → jawaban → maka → twist → bekal` dengan jawaban inti ≤ 40% durasi, kejutan kedua di `twist`, `bekal` = punchline lalu berhenti, **tanpa CTA bersuara** (ajakan → caption + komentar sematan). Nasib Om Apes beda dari 2 episode terakhir (YPP). Aturan di `series/fakta.md` mengalahkan baris umum di bawah.
- **Turis Apes video panjang (`series/panjang.md`, 16:9):** 600–840 dtk, ±1.400–1.600 kata (maks. 2.100), suara Pratama (`voice_long`).
  Tiap adegan diberi `"babak"` (0 pembuka … 4 klimaks) dan bila perlu `"beat"`; loop terbuka ditulis `"loop": {"buka": "L1"}` lalu `{"tutup": "L1"}`.
  Pertanyaan inti selesai < dtk 30; jawaban/penutupan loop di ±25/50/75%; 4–6 cerita mini (setup → twist); `"misi": {"isi": …, "akhir": …}` dengan akhir beda dari video panjang sebelumnya.
  Adegan ≤ 12 dtk (2–3 kalimat). Penutup ±30 dtk setelah jawaban terakhir, satu kalimat bekal, tanpa ceramah/CTA panjang. Aturan 90 dtk Reels di bawah **tidak berlaku**.
- **Turis Apes, semua format:** top-level `"nasib": "<sial|untung|orang lain kena|…> — <ringkas>"` (Shorts) atau `"misi": {"isi", "akhir"}` (panjang) — `variasi.py` GAGAL bila 5 Short terakhir berakhir sama / akhir panjang sama dengan sebelumnya.
  Motif bunyi Om Apes (`library/sfx/om-apes-sial.mp3` / `om-apes-untung.mp3`, sesuai nasib) di `sfx.json`: sekali di dtk 0–3 dan sekali di punchline/nasib akhir (`turis-apes/profile.md` → Motif bunyi).
  `meta.json` → `"lengan"` A/B/C (bank-topik). Judul: Shorts = pernyataan + angka (bukan "Kenapa…?"); video panjang = angka/benda akrab dari klaim kuat + pertanyaan, nama tempat di 40 karakter pertama.
- Target durasi = format seri (kata ÷ 2,37 ID / 2,91 EN ≈ detik). Kejelasan > singkat, maks. 120 dtk.
- **Batas praktis ≤ 90 dtk video** (Reels Facebook via API menolak > 90 dtk). Video jadi ±8–9 dtk lebih panjang dari perkiraan
  `cek_naskah` (jeda adegan + outro), jadi targetkan **perkiraan ≤ 78 dtk** (±190 kata ID). Contoh: 001 perkiraan 86 → video 94,5; 002 perkiraan 77 → 85,8.
  **EN (Drew, 2,6 kata/dtk) hampir pas dengan perkiraan** (±3 dtk: 004 77 → 79,1; 005 78 → 73,9; 006 73 → 76,8) — target EN tetap ≤ 78.
- Satu adegan ≈ satu kalimat/caption, kalimat ≤ 15 kata. Re-hook di ±40–60% durasi ("Tapi tunggu…").
- **ID: pintu masuk dari penonton di 0–3 dtk** (objek asing → mulai dari benda/kebiasaan/mitos yang mereka kenal) dan **kalimat bekal**
  sebelum CTA — satu kalimat yang bisa diceritakan ulang (`naskah-dan-hook.md`; pemilik 2026-11-09).
- Momen "oh, ternyata" (bila ada di research.md) disampaikan jelas di payoff; isi harus terasa menarik, bukan daftar fakta.
- Payoff hook wajib terjadi; CTA satu kalimat dari `profile.md` (bukan tumpukan like-komen-share).

## 2. Tulis script.json (lapisan narasi)
- Hanya bahasa di `"bahasa"` video. Top-level `"hook_bank": {"<lang>": "<baris>"}` dari bank channel itu; pola beda dari episode
  sebelumnya di channel yang sama.
- Video dua channel (`"bahasa": ["en","id"]`): hook ID dan EN **beda pola**, adegan hook terpisah per bahasa (`"lang"`), narasi ditulis
  ulang bukan diterjemahkan; adegan lain boleh berbagi `vo.id` + `vo.en`; `"order"` per bahasa bila urutan beda.
- **Struktur 8 beat** (`naskah-dan-hook.md` → Struktur dasar): tiap adegan diberi `"beat"`: `hook → janji → kira → tapi → maka → twist →
  jawaban → bekal` (+ `kuis`, `cta`). Sebelum menulis: tulis inti video dalam satu kalimat dan tandai beat mana yang dirancang untuk kagum.
  Sambung adegan dengan "tapi/makanya", bukan "lalu". Akhiri ≤ 8 dtk setelah `jawaban`; **outro wajib CTA bersuara (kecuali seri yang melarangnya — Turis Apes v2: tanpa CTA bersuara)**: satu kalimat
  ajakan komentar terkait isi (±4–5 dtk, `"klaim": "cta"`), teks layar ≤ 6 kata; ajakan yang sama → `upload` (caption + komentar sematan).
- Tiap adegan bernarasi: `"klaim": [n, …]` (nomor di research.md) atau `"klaim": "cta" | "transisi" | "pertanyaan"`.
  Angka di narasi harus ada di teks klaim yang dirujuk; angka yang dieja ("dua ribu") tetap dicek manual.
- `"text"`: teks layar per bahasa, hook ≤ 6 kata. `"say"`: ejaan untuk TTS bila beda dari teks (mis. "Tokio").
  `say` hanya untuk ejaan/angka — **jangan** tambah "…", koma ekstra, atau KAPITAL untuk penekanan (uji A–E 2026-11-09: suara polos dipilih pemilik, penekanan buatan memperpanjang durasi).
- Klaim berlabel `lemah` tidak boleh dipakai. Isi bagian "Dibuang" tidak boleh muncul.
- Penanda lokasi Dunia & Negara: `"type": "world"` (peta 2D gaya seri; ID otomatis rute dari Jakarta + jarak di varian 1) — `globe` hanya sesekali
  sebagai variasi. Teksnya sama: judul, `src_<lang>`, `stamp_<lang>`.
- Lapisan visual (`"type"`, `"p"`, `src/`) cukup usulan `"type"` + `"dur"` per adegan; detailnya di tahap storyboard (`/hyperframes`).
- **Rencanakan adegan unik sejak naskah:** ≥ 3 adegan tanpa `"type"` (digambar sendiri di `src/`) yang totalnya ≥ 40% durasi —
  pilih momen paling visual (hook, mekanisme, twist). Tipe `title` maks. 2× dan tidak berurutan. Kalau tidak, `variasi.py` GAGAL saat preview.
- Teks layar adegan `src/`: `"text": {"id": "<judul>", "emph_id": "<kata kunci>", "src_id": "<sumber pendek>"}`.

## 3. Gerbang
```bash
python3 tools/cek_naskah.py <video> --strict
python3 tools/cek_kepatuhan.py <video> --strict
python3 tools/cek_sumber.py <video>          # tautan & klaim inti
python3 tools/hf/script_md.py <video>         # script.id.md untuk dibaca pemilik
```
Perbaiki sampai tidak ada GAGAL. PERINGATAN boleh tersisa bila beralasan → tulis alasannya di `feedback.md`.
`cek_naskah` juga memeriksa struktur beat (urutan, janji ≤ dtk 8, ekor ≤ 8 dtk setelah jawaban, pasangan kira→tapi, re-hook ≤ 20 dtk,
sapaan penonton di 8 dtk pertama untuk ID, adegan > 8,5 dtk, CTA bersuara) — semua PERINGATAN; INFO rasio "tapi/makanya" vs "lalu".

## 4. Tutup
- `meta.json`: `status` → `storyboard`, `title` final ID (pola judul di hooks.md), riwayat.
- `hooks.md`: tandai baris dipakai ("→ dipakai NNN"); kalau hook ditulis ulang karena fakta, catat versi barunya.
- Laporan ke pemilik: hook + teks layar, durasi perkiraan, kulit visual seri (`theme.py` → `skin`), sisa PERINGATAN, tautan ke `script.id.md`.

**Turis Apes (dunia-negara):** baca `channels/dunia-negara/turis-apes/profile.md` → Aturan lelucon dan `research.md` → `## Bahan lelucon` (titik awal lelucon; kalau bagian ini tidak ada, lengkapi dulu di riset) sebelum menulis: 2–3 lelucon (satu di 10 dtk pertama), fakta deadpan → jeda → lelucon, Om Apes tidak bicara (reaksi visual; tulis ekspresi/barang di `visual` adegan), lelucon tidak mengarang fakta.
Hasil review 001 Finlandia: lelucon **setup → punchline** (aksi Om Apes dikenalkan dulu, tidak tiba-tiba), harus ngakak, **blak-blakan**, sasarannya **kebiasaan & kondisi sehari-hari di Indonesia** (Om Apes = wakil yang mengalaminya; premis dijabarkan dengan 2–3 contoh konkret);
**tanpa rumus/hitungan** (maks. 1–2 angka dibulatkan, mekanisme dengan bahasa awam); sebut "di Indonesia"/nama daerah, **bukan "di sini"**.
Review 002 Zimbabwe: tiap analogi/mekanisme dibangun langkah demi langkah (tanpa "kenapa tiba-tiba …?"), tempat disebut jelas (kota + "ibu kota …"), lelucon perbandingan datar diganti yang kena dompet/nasib (gaji UMR, pinjol).
**Cara bercerita** (`naskah-dan-hook.md` → satu rantai sebab-akibat, referensi KeepoToon): tulis dulu rantainya (soalnya → padahal → tapi → ternyata) tanpa lelucon, potong fakta yang keluar rantai, baru sisipkan lelucon sebagai akibat di dalam cerita.
Istilah inti (inflasi, dsb.) disebut lalu dijelaskan **seperti ke anak SD** (2–3 kalimat, tanpa angka) sebelum memakai perumpamaan (pemilik 2026-11-11).
Sebelum gerbang: baca ulang tiap lelucon — kalau penonton harus menghitung atau bertanya "kenapa Om Apes tiba-tiba begitu?", tulis ulang.

## Riwayat perubahan
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — `nasib`/`misi`, motif bunyi, lengan, rumus judul per format, Short trailer (narasi baru, penunjuk 5 dtk hanya uji) (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi").
- 2026-11-11 — kerangka video panjang 16:9 (babak, loop, misi; pemilik: "oke siapkan mesin dulu").
- 2026-11-11 — Turis Apes format v2: 45–60 dtk, jawaban di depan, tanpa CTA bersuara, nasib Om bervariasi (pemilik 2026-11-11: "untuk perombakan terkait short kerjakan saja asal berdasarkan data"; `reports/Monetisasi YouTube Facebook Turis Apes.md`).
- 2026-11-11 — istilah inti dijelaskan seperti ke anak SD (pemilik: "penjelasan inflasi … seperti ke anak sd").
- 2026-11-11 — tulis rantai sebab-akibat dulu, lelucon menyusul (pemilik: "masih kurang suka cara penjelasannya, coba anda lihat video ini").
- 2026-11-11 — Turis Apes: analogi tanpa lompatan, tempat jelas, lelucon kena dompet (pemilik saat review naskah 002 v2: "kenapa tiba tiba baso tetap 100 mangkok", "kurang dark dan kurang blak blakan").
- 2026-11-10 — Turis Apes: lelucon berangkat dari `## Bahan lelucon` di research.md (pemilik: "riset topiknya pasti berbeda sekarang").
- 2026-11-09 — Turis Apes: lelucon menyasar kebiasaan/kondisi di Indonesia, blak-blakan, premis konkret (pemilik saat review 001 Finlandia v2).
- 2026-11-09 — Turis Apes: setup → punchline, agak dark, tanpa rumus/hitungan, "di Indonesia" bukan "di sini" (pemilik saat review 001 Finlandia: "konsep naskahnya aga aneh … tanpa konteks … jangan gunakan kata ganti disini … tidak perlu sampai rumus … joksnya dibikin ngakak … agak dark joksnya").
- 2026-11-09 — Turis Apes: 2–3 lelucon per video (satu di 10 dtk pertama), fakta deadpan → jeda → lelucon; Om Apes tidak bicara; aturan lelucon di `turis-apes/profile.md` (rombak pemilik).
- 2026-11-09 — fokus channel ID, EN diarsip (pemilik: "saya akan befokus kepada channel indonesia saja").
- 2026-11-09 — CTA bersuara kembali jadi default, uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?").
- 2026-11-09 — `say` hanya untuk ejaan, tanpa penekanan buatan (uji TTS A–E; pemilik memilih suara awal).
- 2026-11-09 — penanda lokasi `world` menggantikan globe sebagai default Dunia & Negara (pemilik: "peta 2 dimensi").
- 2026-11-09 — struktur 8 beat + field `beat`, tanpa CTA bersuara (uji), cek struktur di cek_naskah (pemilik: "implementasikan" hasil riset struktur konten).
- 2026-11-09 — pintu masuk dari penonton + kalimat bekal (pemilik: topik terasa random bagi awam Indonesia).
- 2026-11-09 — durasi EN ≈ perkiraan cek_naskah (temuan agen 004–006 Passport Doodle).
- 2026-11-08 — perkiraan ≤ 78 dtk agar video ≤ 90 dtk (temuan agen: 001 94,5 dtk kena peringatan Reels FB).
- 2026-11-08 — rencana adegan unik ≥ 40% durasi sejak naskah (temuan agen: preview 001 kipas Korea GAGAL variasi).
- 2026-11-07 — naskah satu channel sebagai default (pemilik: topik ID ≠ EN).
- 2026-11-07 — payoff membawa momen "oh, ternyata" (permintaan pemilik).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
