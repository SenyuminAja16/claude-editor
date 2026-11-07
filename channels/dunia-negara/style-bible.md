# Style bible — Dunia & Negara (DNA bersama Selayang Bumi + Passport Doodle)

Status: **draf v1 (2026-11-07) dari deep research** (`reports/Style bible dan hook Selayang Bumi.md`).
Label: **[B]** bersumber · **[U]** usulan belum diuji. Ubah [U] → [B] hanya setelah pilot/verifikasi.

File ini berisi **DNA bersama** yang sama di semua seri pilar ini dan di kedua channel. **Gaya visual tiap seri**
(palet sekunder, tekstur, bentuk stempel, font aksen, easing) ada di `series/<seri>.md` → "Gaya visual seri".
Lapisan brand per channel (warna aksen, teks stempel, sting, avatar) ada di `profile.md` channel.

## Keputusan 2026-11-07: kulit visual per channel
Riset `reports/Visual beda penonton ID dan EN.md`: versi ID dan EN **tidak boleh kembar secara visual** (deteksi
duplikat Meta/TikTok). Naskah, riset, struktur adegan, dan timing tetap satu sumber; **kulit visual** (gaya render,
palet, kertas, font, caption, tokoh) ditentukan di `profile.md` channel → "Gaya visual channel":
- Selayang Bumi = **jurnal paspor hangat** (flat rapi, krem, oranye, Plus Jakarta Sans, si Pelancong).
- Passport Doodle = **buku sketsa traveler** (garis rough.js bergetar, kertas bergaris, tinta biru + stabilo, font tangan).
DNA bersama yang tersisa: layout & safe zone (§8), aturan peta (§7), sonic logo "thunk", struktur cerita, kepatuhan,
anti-template (§12). Elemen 1, 2, 4, 7 di bawah kini hanya berlaku untuk Selayang Bumi. Hook ID & EN wajib beda pola.

## 0. Delapan elemen DNA — wajib tampil di detik pertama setiap video, semua seri
1. Font Plus Jakarta Sans ExtraBold · 2. caption putih ber-stroke navy · 3. layout layar (§8) ·
4. warna tanda tangan oranye **#E4572E** · 5. stempel paspor (bentuk per seri) · 6. sonic logo "thunk" ·
7. cameo si Pelancong · 8. brand layer channel. [U]

## 1. Rasa & referensi
"Peta di atas kertas paspor": flat bersih + lapisan doodle terbatas. Referensi produksi: peta flat dengan palet
terbatas ala Wendover/PolyMatter + karakter flat CC0. Kurzgesagt hanya sebagai acuan konsistensi, bukan gaya. [U]
Konsistensi itulah pembeda di feed. [B]

## 2. Palet dasar
| Peran | Hex |
|---|---|
| Navy (garis, stroke caption, teks gelap di latar terang) | #14213D |
| Laut terang | #9ED8E6 |
| Krem (kertas paspor) | #F6EFE3 |
| Daratan sekunder | #D9CBB3 |
| Negara fokus | #2A9D8F |
| **Tanda tangan / tinta stempel** | **#E4572E** |
| Sorot (pill kata aktif) | #FFC93C |
| Wilayah sengketa | #9AA5B1 |
| Teks | #1B1B1B |
Semua [U]. Kunci palet setelah mengambil warna channel pembanding dengan color picker.

## 3. Tipografi
- Plus Jakarta Sans ExtraBold 800 untuk judul + caption (OFL 1.1). [B: font & lisensi]
- Maks. 2 keluarga font per video: Plus Jakarta Sans + 1 font aksen seri. [U]
- **Caption:** putih #FFFFFF + stroke navy 6–8 px; kata aktif di pill sorot; 64–80 px; maks. 2 baris, 3–5 kata/baris.
  Tak ada teks < 36 px. Kontras ≥ 4.5:1 (≥ 3:1 untuk teks besar). [B: WCAG; ukuran U]

## 4. Karakter
- Satu pustaka saja: **Open Peeps** (sementara: video 001 memakai Humaaans karena composer Open Peeps belum ada) (garisnya cocok dengan doodle), proporsi ~6 kepala, tanpa stereotip karikatural. [U]
- Tokoh pemandu **si Pelancong**: topi bucket mustard + ransel, cameo maks. ~3 kemunculan/video. Harus punya
  kepribadian (tokoh tanpa karakter tidak menolong. [B] studi Kok Bisa?). Jangan mirip Dora, Carmen Sandiego,
  Tintin, atau bebek Kurzgesagt. [U]

## 5. Latar & properti berulang
Halaman paspor krem + guilloche 5–8%; stempel = komponen bersama; bendera dari `library/flags` (flag-icons). [U]
Teks melingkar stempel maks. ~16 huruf, ukuran ≥ 28 px. [B: produksi 001]

## 6. Gerak & transisi
Beat 1,5–3 dtk; masuk `power3.out` 0,35–0,5 dtk, keluar `power2.in` 0,25 dtk; dorongan kamera 2–4%.
Transisi: page-flip, wipe tinta, match-cut globe → peta. Easing khusus per seri ada di file seri. [U]

## 7. Momen 3D & peta
- Globe Three.js matte, maks. 1–2×/video, **tanpa garis batas negara**, ~3 dtk di detik 2–5 setelah hook verbal. [U]
- Geometri **Natural Earth v5.x (de facto)**. Hanya negara topik yang diwarnai. Wilayah sengketa diarsir abu
  #9AA5B1 putus-putus dan tidak masuk isian negara mana pun. Tanpa label wilayah sengketa kecuali menjadi topik.
  [B: praktik Google Maps & rancangan UU peta India; aturan U]

## 8. Layout layar (1080×1920)
| Zona | y |
|---|---|
| Zona kerja | x 80–940, y 230–1560 |
| Kicker (pill seri) | ~250 |
| Judul | 300–480 |
| Visual utama | 480–1060 |
| Caption | 1080–1300 |
Kosongkan kanan 120 px & bawah 360 px (UI platform). [B: margin platform dari panduan pihak ketiga; zona U]
Selalu cek dengan `library/vendor/safezone.js` dan `*.qa.png`.

## 9. Elemen pengenal seri → lihat `series/<seri>.md`

## 10. Thumbnail / cover
1 negara + 1 objek aneh berukuran besar, bendera bulat di kiri atas, 3–4 kata ExtraBold, stempel miring.
Semua info di tengah area 3:4 (1080×1440) untuk grid IG. [B: grid 3:4 (pihak ketiga); desain U]

## 11. Yang dilarang
- Peta dunia dengan batas negara lengkap; plesetan bendera/simbol agama; stereotip ras.
- Tiruan stempel imigrasi asli atau lambang negara asli; tekstur satelit Google Earth.
- Watermark aplikasi lain; musik YouTube Audio Library / TikTok CML di master lintas platform. [B]

## 12. Aturan anti-template
Perangkat berulang (globe → stempel, kartu seri) ≤ 10–15% durasi, hanya di pembuka/penutup.
**Isi tengah wajib unik per episode.** [B: kebijakan *inauthentic content* YouTube 15 Jul 2025; angka U]
Batas terukur & cek otomatis: `guidelines/visual.md` → "Variasi antar-episode" (`tools/hf/variasi.py`).

## Riwayat perubahan
- 2026-11-07 — §12 ditautkan ke aturan variasi terukur (permintaan pemilik).
- 2026-11-07 — dibuat (kerangka).
- 2026-11-07 — jadi DNA bersama; gaya visual dipindah per seri (permintaan pemilik).
- 2026-11-07 — diisi draf v1 dari deep research.
- 2026-11-07 — catatan Humaaans sementara + batas teks stempel (produksi video 001).
- 2026-11-07 — kulit visual dipindah ke lapisan channel (ID flat vs EN doodle), dari deep research visual (permintaan pemilik).
