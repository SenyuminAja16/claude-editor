# Seri: Kisah Islami (musiman, khusus Lembar Zaman) / —

Peran: **musiman** · No. di rencana: #24–27

## Konsep
Hijrah (Muharram), Isra Mi'raj (Rajab ± Jan 2027), Kisah Sahabat (Ramadan ± Feb 2027), Ilmuwan Muslim (kapan saja; bisa versi EN). Tidak menghitung jatah 3 seri. Ikuti aturan Kisah Islami di guidelines/kepatuhan.md. Lanjutan dari projects/gua-tsur.

## Contoh episode
Gua Tsur · Isra Mi'raj · Kisah sahabat

## Jadwal 2027 (SKB 3 Menteri, setneg.go.id) — **tenggat terdekat: Isra Mi'raj**
| Momen | Tanggal | Episode |
|---|---|---|
| **Isra Mi'raj** | **Sel 5 Jan 2027** | reviu ustaz selesai ±pertengahan Des 2026; tayang 20 Des 2026–5 Jan 2027. Sudut sempit berbasis tempat & cahaya (mis. perintah shalat 50 → 5: langit, Masjidil Aqsa dari jauh, teks) |
| Ramadan 1448 | ±8 Feb 2027 (Muhammadiyah; Kemenag tunggu isbat) | Kisah Sahabat 4–6 episode, rilis mulai akhir Jan |
| Idulfitri | 10–11 Mar 2027 | — |
| 1 Muharram 1449 | Min 6 Jun 2027 | Hijrah — pilot Gua Tsur (`projects/gua-tsur`) |
| Maulid | 15 Agu 2027 | — |
Ilmuwan Muslim: kapan saja; bisa versi EN di Kronika Tales (kulit Engraved Storybook).

## Gaya visual seri
Tema: `../assets/kisah-islami/theme.py`. **Mode tenang** kulit Lembar Zaman: guntingan kertas tanpa halftone jenaka/misregistrasi,
gerak `calm` (sine.inOut 0,8–1,2 dtk), tanpa pantul. Emosi dibawa lewat benda (kendi, sarang laba-laba & merpati di mulut gua, jejak kaki di pasir), lanskap, peta rute, sapaan "bayangkan kamu…".
- Palet "Malam Gurun" (Hijrah, Isra Mi'raj): langit #0E1A2B, biru malam #1C2E4A, pasir #6B4E31/#C8A16B, cahaya emas #F2D38A, putih cahaya #FFF6DC, hijau tua #1F4D3A (hemat).
- Palet "Perkamen" (Sahabat, Ilmuwan): #EFE3C8, tinta #2B2118, sepia #8A6A45, merah manuskrip #8E2F25, lapis #2E4A7D, emas #C9A24A.
- Font: judul **Fraunces**; caption **Archivo**; label **Staatliches**; ayat **Amiri** (`font-family: "Arab"`), cadangan Scheherazade New ("Naskh"); judul dekoratif Arab **Reem Kufi** ("Kufi"). Cek glyph ﷺ (U+FDFA) ter-render.
- Lencana `cartouche`: "SIRAH". Penutup `shelf`.

### Tingkat risiko perangkat visual (wajib, `guidelines/kepatuhan.md`)
| Aman | Hati-hati | **Hindari** |
|---|---|---|
| lanskap, Ka'bah/masjid ikonik dari jauh, girih, kaligrafi nama surah, peta rute, unta tanpa penunggang jelas, benda, cahaya lembut sebagai penanda kehadiran | cahaya yang membentuk siluet manusia (= menggambar), POV yang menampakkan tangan, Buraq yang diberi wajah | siluet/bayangan Nabi ﷺ, keluarga, sahabat; tokoh bernama yang kelak jadi sahabat (mis. Suraqah → cukup jejak kuda & debu); malaikat; aktor suara yang "memerankan" Nabi/sahabat |
Ilmuwan Muslim (Al-Jazari, Ibnu al-Haytham) bukan sahabat → boleh digambar generik; fokus pada karyanya (tidak ada potret autentik).
[T] Preseden: channel "Sunnah Nabi" (Agu 2023) dikecam LBMNU Jatim lalu hilang.

### Audio
- **Default tanpa musik melodis** (`music_pool: []`): drone/pad sangat pelan + SFX diegetik (angin, jangkrik, langkah unta, api). Klimaks paling jauh daf/rebana tunggal. **Hening saat ayat.**
- TTS tidak melafalkan ayat Arab; tilawah hanya dengan izin qari, atau narasi membaca terjemahan saja.
- **Tanpa komedi.** Unsur komedi Lembar Zaman (profil channel, 2026-11-07) tidak berlaku di seri ini; nada khidmat & tenang.

### Ayat & honorifik
Salin dari sumber resmi (Qur'an Kemenag / tanzil.net teks Utsmani) dengan tasykil lengkap; rujukan "QS. At-Taubah [9]: 40" + terjemahan Kemenag.
Ayat tidak dianimasikan per huruf, tidak di atas musik, tidak di adegan jenaka. ﷺ setiap Nabi disebut; "radhiyallahu 'anhu" minimal di penyebutan pertama.

## Format
- Durasi 60–90 dtk. Hook: "Kalau kamu ada di posisi…", detail kecil yang mengejutkan, pembuka ayat, angka/peta, pertanyaan "kenapa".
- Hashtag: #SejarahIslam #1Muharram #IsraMiraj (hindari #Hijrah saja — di TikTok ID bermakna "bertaubat").
- **Alur reviu:** `research.md` mencantumkan QS x:y, nomor hadis + derajat → naskah **dan deskripsi visual tiap adegan** ke satu ustaz tetap (idealnya berafiliasi NU/Muhammadiyah) dengan checklist (riwayat, honorifik, tidak ada visualisasi tokoh suci, ayat & terjemah, musik) → snapshot frame kunci direviu kedua → baru `siap-upload`; nama pereviu + tanggal di `meta.json` (`"reviu_ustaz"`).

- **Penutup `pages`: buku terbuka + deret buku berikutnya (tanpa figur).** (`tools/hf/scenes.py` OUTRO_KINDS; theme.py `"outro"`)

## Daftar episode
| No | Slug | Judul ID | Judul EN | Status |
|---|---|---|---|---|

## Riwayat perubahan
- 2026-11-09 — penutup khas seri (pemilik: bedakan per seri).
- 2026-11-07 — tegaskan tanpa komedi (pemilik minta unsur komedi di Lembar Zaman; seri ini dikecualikan).
- 2026-11-07 — diisi dari deep research (permintaan pemilik: "terapkan ke tema yang lain dengan karakteristik yang sama").
- 2026-11-07 — tambah bagian gaya visual per seri (permintaan pemilik).
- 2026-11-07 — dibuat.
