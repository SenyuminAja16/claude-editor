# Style bible — Tubuh & Sains (Ngeh Sains)

Status: **v1 (2026-11-07)** dari `reports/Style bible pilar Sains dan Sejarah.md`. [T] = temuan bersumber · [U] = usulan (belum diuji).
Kode tema: `assets/_kulit.py` (DNA kedua kulit) + `assets/<seri>/theme.py`. Lab uji semua seri × 2 bahasa sudah lolos `check`.

## Keputusan 2026-11-09: satu channel, kulit per seri
Channel EN Secretly Why diarsip. Kedua kulit di bawah **tetap ada** dan kini dipakai Ngeh Sains, dipilih per seri di `assets/<seri>/theme.py` → `"skin"` (`"id"` = kulit Ngeh Sains, `"en"` = kulit Night Scan eks-Secretly Why; default = `"id"`).
Sementara (seri akan dirombak pemilik): **Kalau Kamu Mengalami Ini → Night Scan**; seri lain → kulit Ngeh Sains. Alasan "ID dan EN tidak boleh kembar" (deteksi duplikat) tidak berlaku lagi; yang berlaku sekarang: tiap seri konsisten dengan satu kulit, brand channel (handle, avatar, CTA) sama di semua seri.

## 0. Prinsip: satu struktur, dua kulit yang beda luminans
- Dipakai bersama: **struktur** (urutan adegan, timing, geometri layout, posisi caption, aturan kartu sumber).
- Berbeda per channel: gaya render, **luminans latar** (ID terang ↔ EN gelap), palet, font, perlakuan caption, tokoh, gerak, musik, SFX, hook.
- Tidak boleh memakai penanda Dunia & Negara: kertas krem penuh, flat-on-cream, stempel (+ bunyi "thunk"), Plus Jakarta Sans,
  doodle/tulisan tangan, dan kombinasi "malam + cyan" sebagai identitas utama. [U]

| | **Ngeh Sains (ID) — "Stiker Kartun Pop"** | **Secretly Why (EN) — "Night Scan"** |
|---|---|---|
| Latar | pastel jenuh per seri (mint #C9F2E7 · langit #A7D8FF · lila #D9C8FF), bulatan putih + halftone tipis | malam #0B1020 + grid 40 px #24305A, vinyet, braket sudut magenta |
| Garis | tebal 6–8 px ungu anggur #2B1A4A, bayangan offset ala stiker | garis bercahaya tanpa isi; panel #1C2440 |
| Warna tanda tangan | koral #FF5D73 | magenta #FF5FA2 |
| Sorot | kuning #FFD23F | kartu sorot ungu #5B3FD9 / teal #13708A; **lime #B6FF5C hanya kata aktif caption** |
| Font | **Lilita One** (judul/label), Fredoka (handle), **Baloo 2** caption | **Bricolage Grotesque** (judul), Space Grotesk (label/mono), **Lexend** caption |
| Caption | putih stroke anggur 9 px; kata aktif kuning, membesar 8% & miring −3° (tanpa pill) | putih stroke malam 6 px; kata aktif lime + glow; 1–3 kata |
| Ikon | Fluent Emoji (berwarna) | Tabler (garis) |
| Tokoh | organ **berwajah**; maskot "Si Ngeh" (gumpalan koral mirip sel darah) 3–4×/video | **tanpa maskot**; "tokoh" = reticle pemindai + siluet "kamu" garis tunggal; organ **tanpa wajah** |
| Gerak (`ease`) | `bouncy`: back.out(1.7), squash-stretch, whip-pan | `precise`: expo.out / power4.inOut, garis menggambar diri, sapuan pindai, tanpa pantul |
| SFX | boing, pop, "ding" saat *ngeh* | bip UI, whoosh, dengung pemindai |

## 1. Rasa & referensi
- [T] Kurzgesagt (>25 jt) = flat + bidang warna + tokoh tetap; AsapSCIENCE = papan tulis (bentrok Passport Doodle); IHA & Zack D. Films = realisme/3D (tidak bisa dengan HyperFrames).
- [T] Penonton ID terbiasa organ/sel sebagai tokoh lucu (*Cells at Work!* NET TV 2021, dubbing resmi 2025). → kulit kartun stiker untuk ID.
- [T] Guo dkk. 2014 (6,9 jt sesi edX): gaya personal + alur visual yang terus bergerak > produksi mahal.

## 2. Palet (hex) — lihat tabel di atas; kode lengkap di `assets/_kulit.py`
Kontras dihitung WCAG: anggur di atas mint 12,8:1; putih di atas malam 18,9:1. Merah #E63946 di putih hanya 4,2:1 → **vonis/peringatan tidak boleh hanya warna**, selalu + bentuk + kata.

## 3. Tipografi
Semua OFL (dicek npm @fontsource 2026-11-07, lisensi di `library/licenses/`). Maks. 2 keluarga + 1 mono per kulit.
Caption 2–4 kata (ID) / 1–3 kata (EN, ditahan sedikit lebih lama untuk penonton L2). Pita caption sama dengan pilar lain (y ±1090).

## 4. Tokoh
- Si Ngeh: tanpa topi/seragam/bentuk manusia (jangan mirip *Cells at Work*), **tanpa jas putih/stetoskop**, tidak pernah memberi saran medis. Lelucon & perannya berganti tiap episode (aturan "inauthentic content" YouTube).
- EN: siluet Open Peeps diwarnai ulang jadi garis tunggal.

## 5. Menggambar tubuh & bahaya (aturan kebijakan, wajib)
- Organ = bentuk tertutup halus, **tanpa permukaan potongan**; darah = partikel mengalir di pembuluh, tidak menggenang.
- Penampang lewat "jendela" (kaca pembesar ID / persegi pindai EN), bukan sayatan. Muntah/luka → ikon atau potong ke wajah tokoh.
- Bahaya simbolik (air naik, denyut vinyet, timer, segitiga peringatan); puncak ≤ 2 dtk; **solusi lebih lama di layar daripada bahaya**.
- [T] YouTube: konteks edukasi harus ada **di gambar/audio**, bukan hanya judul/deskripsi; konten berumur 18+ = mati jangkauan Shorts.

## 6. Gerak & tempo
Hook 0–2 dtk dengan perubahan visual < 0,5 dtk; ketukan baru tiap 1,5–2,5 dtk; satu "perjalanan kamera" masuk tubuh di bagian mekanisme; frame akhir bisa di-loop.

## 7. Momen 3D
Opsional: organ/planet sederhana (Three.js) hanya di EN Night Scan sebagai wireframe bercahaya. Tidak wajib di v1.

## 8. Layout
Sama dengan mesin: kicker kiri-atas y 210, handle kanan-atas, judul y 320, caption y 1090, safe zone `library/safezone.js`.

## 9. Elemen pengenal seri → `series/<seri>.md`
Lencana seri (bukan stempel): `lens` (Tubuhmu Ternyata) · `tab` (Kalau Kamu Mengalami Ini) · `verdict` (Mitos atau Fakta). Penutup: rak kartu episode (`outro: shelf`).

## 10. Thumbnail / cover
Satu objek tubuh besar + 2–4 kata. ID: stiker di bidang pastel; EN: objek bercahaya di malam. Tanpa wajah kaget ala clickbait, tanpa gambar medis nyata.

## 11. Yang dilarang
Gore/visual medis nyata, dosis/merek obat/suplemen, karakter berjas dokter, warna sebagai satu-satunya pembawa makna, aset/warna khas Dunia & Negara.

## Riwayat perubahan
- 2026-11-09 — kulit per seri, bukan per channel (pemilik: "saya akan befokus kepada channel indonesia saja … style yang ada di channel inggris bisa di masukan semua ke channel indo"; per seri "sementara").
- 2026-11-07 — diisi dari deep research (permintaan pemilik: "terapkan ke tema yang lain dengan karakteristik yang sama").
- 2026-11-07 — jadi DNA bersama; gaya visual dipindah per seri (permintaan pemilik).
- 2026-11-07 — dibuat (kerangka).
