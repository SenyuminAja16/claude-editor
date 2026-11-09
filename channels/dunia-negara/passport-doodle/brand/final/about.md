# Passport Doodle — nama, deskripsi & pengaturan platform

Handle sama di semua platform: **`@passportdoodle`** · Bahasa: Inggris (global) · Pasangan pilar: `@selayangbumi` (ID) — **catatan internal saja, tidak disebut/ditautkan di profil publik**.
Status: **YouTube aktif & sudah dikonfigurasi (2026-11-08)**; TikTok/IG/FB belum dibuat. Panjang teks sudah dihitung (emoji dihitung 2).
Aset gambar (2026-11-08) di folder ini, sumbernya ilustrasi Codex `../artifacts/codex/` + `../artifacts/brand.html`, render ulang: `python3 tools/render_brand.py channels/dunia-negara/passport-doodle`:
| File | Ukuran | Dipakai di |
|---|---|---|
| `logo.png` | 800×800 | foto profil YouTube, TikTok, Instagram, Facebook (semua dipotong bulat) |
| `banner.png` | 2560×1440 | banner YouTube (teks & logo di area aman 1235×338) |
| `fbcover.png` | 1640×624 | foto sampul Facebook Page (isi di tengah, aman dipotong di HP) |
| `watermark.png` | 300×300, transparan | YouTube → Branding → Watermark video |
Teks profil sengaja **bukan terjemahan** Selayang Bumi (pelindung dari deteksi duplikat, `profile.md`).

## Nama tampilan
| Platform | Nama tampilan | Catatan |
|---|---|---|
| YouTube | `Passport Doodle` | |
| TikTok | `Passport Doodle` | |
| Instagram | `Passport Doodle • World Facts` | kolom "Name" ikut dicari di IG, jadi diberi kata kunci |
| Facebook Page | `Passport Doodle` | |

## Deskripsi

### YouTube — Channel description (≤ 1.000 karakter)
```
Passport Doodle collects a stamp from every country, along with the weird story behind it. Short 2D doodle animations about the strangest rules, places and habits on Earth, and why they actually make sense.

What you'll find here:
🛂 things that exist in just one country
📜 strange laws and habits, and why they actually make sense
🧭 mysterious places, explained

A new stamp every day. Every fact is checked, and sources are listed in each video's description.

Business: [BUSINESS EMAIL]
```

### TikTok — Bio (≤ 80 karakter, terpakai 50)
```
Weird stories from every country. New stamp daily.
```

### Instagram — Bio (≤ 150 karakter, terpakai 144)
```
🛂 One country, one weird story, in doodles
📜 Strange laws · mysterious places
✅ Fact-checked, new stamp every day
👇 Also on YouTube & TikTok
```

### Facebook Page — Intro (≤ 101 karakter, terpakai 95)
```
Short doodle stories about the weirdest countries, laws and places on Earth. New stamp daily 🛂
```

## Pengaturan per platform

### YouTube (YouTube Studio → Settings)
- **Jenis akun:** **Brand Account**, boleh di akun Google yang sama dengan Selayang Bumi.
- **Verifikasi nomor HP** → membuka video > 15 menit, thumbnail kustom, live.
- **Channel → Basic info:** country **Indonesia**. Negara harus sesuai tempat tinggal pemilik (dipakai untuk pajak & YPP); ini tidak membatasi penonton. Keywords:
  `weird facts, country facts, only in this country, weird laws, strange laws, mysterious places, geography, world culture, animated facts, passport doodle`
- **Channel → Advanced → Audience:** **"No, it's not made for kids"**. Gaya doodle bisa terlihat seperti konten anak, jadi setelan ini wajib dikunci.
- **Upload defaults:**
  - Visibility: Private (lalu dijadwalkan per video)
  - Category: **Education**
  - Video & title language: **English**
  - License: Standard YouTube License · allow embedding · publish to subscriptions feed: on
  - Comments: **"Hold potentially inappropriate comments for review"**
  - Altered or synthetic content: **No** sebagai default. Dicentang per video hanya kalau ada visual realistis buatan AI (`guidelines/upload.md`).
- **Customization → Layout:** 3 playlist: *Only in This Country*, *World's Weirdest Laws*, *The World's Most Mysterious Places*.
- **Customization → Links:** Instagram, TikTok, dan Facebook **milik channel ini sendiri** (lihat "Link antar-platform" di bawah).
- **Watermark:** pasang setelah `watermark.png` jadi (min. 150×150 px, < 1 MB).
- **Security:** 2-Step Verification di akun Google.

### TikTok
- **Bio tanpa emoji:** di TikTok web, bio yang memuat emoji gagal tersimpan tanpa pesan error (uji 2026-11-08). Kalau ingin emoji, tambahkan dari aplikasi.
- **Dari web hanya bisa:** foto, bio, akun publik, komentar. Unduhan, Duet/Stitch, filter kata, dan tautan IG/YouTube **hanya dari aplikasi HP**.
- **Perhatian wilayah akun:** TikTok mengunci wilayah akun ke lokasi/SIM saat daftar dan pertama-tama menyodorkan video ke penonton wilayah itu. Akun yang dibuat di Indonesia kemungkinan besar awalnya diuji ke penonton Indonesia, walau videonya berbahasa Inggris. Jangan memalsukan lokasi (VPN/SIM luar) karena melanggar ketentuan dan bisa membuat akun dibatasi. Bahasa Inggris, teks layar Inggris, dan hashtag Inggris tetap memberi sinyal ke penonton global. Pantau "Penonton → Lokasi" di analitik setelah 2 minggu, lalu evaluasi.
- **Bahasa aplikasi** di HP/akun ini: **English**.
- **Jenis akun: Personal**, usia 18+.
- **Privasi:** publik · Duet & Stitch: **Everyone** · Video downloads: **Off**.
- **Komentar:** filter kata kunci aktif.
- **Per video:** tanpa #fyp/#viral. Label **"AI-generated content"** mengikuti aturan TikTok saat upload untuk narasi TTS (`guidelines/upload.md`).
- **Security:** 2-step verification.

### Instagram
- **Professional account → Creator.** Kategori: **Education** (atau *Digital creator*). Display category: Yes.
- **Hubungkan ke Facebook Page Passport Doodle** lewat Meta Accounts Center. Jangan digabung dengan akun Selayang Bumi: satu IG = satu Page.
- **Share Reels to Facebook automatically: OFF** (unggah native, caption berbeda).
- **Allow remixing: On** · **Allow downloads: Off.**
- **Hidden words:** On, ditambah filter manual.
- **Bahasa akun:** English.
- **Security:** two-factor authentication.

### Facebook (Page)
- **Jangan membuat profil pribadi bernama channel.** Profil wajib nama asli orang. Profil "Selayang Bumi" yang dibuat 2026-11-08 langsung kena verifikasi lalu ditangguhkan (banding) saat membuat Page. Page selalu dibuat dari profil asli pemilik.
- Klik otomatis pada "Buat Halaman" bisa diabaikan Facebook tanpa pesan: pemilik yang mengklik sekali (lihat `guidelines/upload.md`).
- Kategori "Video creator" tidak tersedia di form Page: pakai **Digital creator** + **Education website**.
- **Buat Page baru** dari profil pribadi pemilik, terpisah dari Page Selayang Bumi.
- **Kategori:** **Digital creator** + **Education website**.
- **Username:** `passportdoodle`.
- **Professional dashboard:** aktifkan.
- **Linked accounts:** IG Passport Doodle, posting silang otomatis tetap mati.
- **Default unggahan:** Reels.
- **Security:** 2FA di profil pemilik.

## Bersama untuk keempat platform
- **Link antar-platform:** tiap akun menautkan ke akun lain **channel ini sendiri**, bukan ke channel pasangan bahasanya. Setiap channel berdiri sendiri dan deskripsinya tidak menyebut channel lain.
  - YouTube → Kustomisasi → Info dasar → Link: Facebook, TikTok, Instagram.
  - TikTok → Edit profil: tautkan Instagram & YouTube (+ link web/Facebook bila tersedia).
  - Instagram → Edit profil → Link: YouTube, TikTok, Facebook (+ hubungkan Page di Pusat Akun).
  - Facebook Page → Info → Link: YouTube, TikTok, Instagram.
- **Email:** satu email khusus channel (mis. `passportdoodle.studio@…`), jangan email pribadi.
- **Avatar:** `logo.png` untuk keempat platform.
- **Banner YouTube:** `banner.png` · **Sampul Facebook:** `fbcover.png`.

## Riwayat perubahan
- 2026-11-08 — catatan Facebook: jangan profil bernama channel (profil Selayang Bumi ditangguhkan); kategori Digital creator.
- 2026-11-08 — bio TikTok tanpa emoji + catatan batas TikTok web (temuan saat konfigurasi akun).
- 2026-11-08 — profil berdiri sendiri: rujukan ke channel pasangan dihapus dari deskripsi & bio; link antar-platform ke sosmed channel ini sendiri (pemilik: "satu akun berdiri sendiri sendiri walupun tema sama … link … merujuk ke sosmed lain").
- 2026-11-08 — aset gambar v2 (ilustrasi Codex, tanpa nama seri; permintaan pemilik).
- 2026-11-08 — logo, banner YouTube, sampul Facebook, watermark dibuat (permintaan pemilik: "bagaimana dengan logo/gambar channel serta bannernya").
- 2026-11-08 — dibuat: nama tampilan, deskripsi, dan pengaturan 4 platform (permintaan pemilik: "nama channel, deskripsi, serta konfigurasi dari masing masing platform").
