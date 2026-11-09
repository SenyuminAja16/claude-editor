# Kronika Tales — nama, deskripsi & pengaturan platform

Handle sama di semua platform: **`@kronikatales`** · Bahasa: Inggris (global) · Pasangan pilar: `@lembarzaman` (ID) — **catatan internal saja, tidak disebut/ditautkan di profil publik**.
Status: **siap dipakai saat membuat akun (2026-11-08)**. Panjang teks sudah dihitung (emoji dihitung 2). Brand umum, **tanpa nama seri** (`guidelines/visual.md`).
Aset gambar di folder ini, sumbernya ilustrasi Codex `../artifacts/codex/` + `../artifacts/brand.html`, render ulang: `python3 tools/render_brand.py channels/kisah-sejarah/kronika-tales`:
| File | Ukuran | Dipakai di |
|---|---|---|
| `logo.png` | 800×800 | foto profil YouTube, TikTok, Instagram, Facebook (semua dipotong bulat) |
| `banner.png` | 2560×1440 | banner YouTube (teks & logo di area aman 1235×338) |
| `fbcover.png` | 1640×624 | foto sampul Facebook Page (isi di tengah, aman dipotong di HP) |
| `watermark.png` | 300×300, transparan | YouTube → Branding → Watermark video |
Teks profil sengaja **bukan terjemahan** Lembar Zaman (pelindung dari deteksi duplikat).

## Nama tampilan
| Platform | Nama tampilan | Catatan |
|---|---|---|
| YouTube | `Kronika Tales` | |
| TikTok | `Kronika Tales` | |
| Instagram | `Kronika Tales • History Stories` | kolom "Nama" ikut dicari di IG, jadi diberi kata kunci |
| Facebook Page | `Kronika Tales` | |

## Deskripsi

### YouTube — Deskripsi channel (≤ 1.000 karakter, terpakai 472)
```
Kronika Tales tells true stories, unsolved mysteries and forgotten history, illustrated like an old engraved storybook.

What you'll find here:
📜 incredible true stories of ordinary people
🔍 historical mysteries, with facts and theories kept clearly apart
🕰️ the strange side of history they didn't teach you

A new tale every day. Sources are listed in each video's description.

Business: [BUSINESS EMAIL]
```

### TikTok — Bio (≤ 80 karakter, terpakai 53)
```
True stories & unsolved history 🕯️ A new tale daily.
```

### Instagram — Bio (≤ 150 karakter, terpakai 144)
```
📜 True stories from the pages of history
🔍 Unsolved mysteries · forgotten history
✅ Sourced, a new tale every day
👇 Also on YouTube & TikTok
```

### Facebook Page — Intro (≤ 101 karakter, terpakai 85)
```
True stories, unsolved mysteries and forgotten history, told like an old storybook 📜
```

## Pengaturan per platform

### YouTube (YouTube Studio → Settings)
- **Jenis akun:** **Brand Account**, boleh di akun Google yang sama dengan channel lain.
- **Verifikasi nomor HP** → membuka video > 15 menit, thumbnail kustom, live.
- **Channel → Basic info:** country **Indonesia**. Negara harus sesuai tempat tinggal pemilik (dipakai untuk pajak & YPP); ini tidak membatasi penonton. Keywords:
  `true stories, unsolved mysteries, history, history mysteries, forgotten history, survival stories, strange history, history explained, animated history, kronika tales`
- **Channel → Advanced → Audience:** **"No, it's not made for kids"**. Setelan ini wajib dikunci.
- **Upload defaults:**
  - Visibility: Private (lalu dijadwalkan per video)
  - Category: **Education**
  - Video & title language: **English**
  - License: Standard YouTube License · allow embedding · publish to subscriptions feed: on
  - Comments: **"Hold potentially inappropriate comments for review"**
  - Altered or synthetic content: **No** sebagai default. Dicentang per video hanya kalau ada visual realistis buatan AI (`guidelines/upload.md`).
- **Customization → Layout:** playlist per seri: *Unbelievable True Stories*, *Unsolved History*, *History They Didn't Teach You*. Playlist mudah diganti kalau seri berubah; banner & deskripsi channel tidak menyebut seri.
- **Customization → Links:** Instagram, TikTok, dan Facebook **milik channel ini sendiri** (lihat "Link antar-platform" di bawah).
- **Watermark:** pasang setelah `watermark.png` jadi (min. 150×150 px, < 1 MB).
- **Security:** 2-Step Verification di akun Google.

### TikTok
- **Perhatian wilayah akun:** TikTok mengunci wilayah akun ke lokasi/SIM saat daftar dan pertama-tama menyodorkan video ke penonton wilayah itu. Akun yang dibuat di Indonesia kemungkinan besar awalnya diuji ke penonton Indonesia, walau videonya berbahasa Inggris. Jangan memalsukan lokasi (VPN/SIM luar) karena melanggar ketentuan dan bisa membuat akun dibatasi. Bahasa Inggris, teks layar Inggris, dan hashtag Inggris tetap memberi sinyal ke penonton global. Pantau "Penonton → Lokasi" di analitik setelah 2 minggu, lalu evaluasi.
- **Bahasa aplikasi** di HP/akun ini: **English**.
- **Jenis akun: Personal**, usia 18+.
- **Privasi:** publik · Duet & Stitch: **Everyone** · Video downloads: **Off**.
- **Komentar:** filter kata kunci aktif.
- **Per video:** tanpa #fyp/#viral. Label **"AI-generated content"** mengikuti aturan TikTok saat upload untuk narasi TTS (`guidelines/upload.md`).
- **Security:** 2-step verification.

### Instagram
- **Professional account → Creator.** Kategori: **Education** (atau *Digital creator*). Display category: Yes.
- **Hubungkan ke Facebook Page Kronika Tales** lewat Meta Accounts Center. Jangan digabung dengan akun Lembar Zaman: satu IG = satu Page.
- **Share Reels to Facebook automatically: OFF** (unggah native, caption berbeda).
- **Allow remixing: On** · **Allow downloads: Off.**
- **Hidden words:** On, ditambah filter manual.
- **Bahasa akun:** English.
- **Security:** two-factor authentication.

### Facebook (Page)
- **Buat Page baru** dari profil pribadi pemilik, terpisah dari Page Lembar Zaman.
- **Kategori:** **Video Creator** + **Education Website**.
- **Username:** `kronikatales`.
- **Professional dashboard:** aktifkan.
- **Linked accounts:** IG Kronika Tales, posting silang otomatis tetap mati.
- **Default unggahan:** Reels.
- **Security:** 2FA di profil pemilik.

## Khusus channel ini
- **Misteri:** teori selalu ditandai sebagai teori; judul tanpa klaim konspirasi (`profile.md`).

## Bersama untuk keempat platform
- **Link antar-platform:** tiap akun menautkan ke akun lain **channel ini sendiri**, bukan ke channel pasangan bahasanya. Setiap channel berdiri sendiri dan deskripsinya tidak menyebut channel lain.
  - YouTube → Kustomisasi → Info dasar → Link: Facebook, TikTok, Instagram.
  - TikTok → Edit profil: tautkan Instagram & YouTube (+ link web/Facebook bila tersedia).
  - Instagram → Edit profil → Link: YouTube, TikTok, Facebook (+ hubungkan Page di Pusat Akun).
  - Facebook Page → Info → Link: YouTube, TikTok, Instagram.
- **Email:** satu email khusus channel (mis. `kronikatales.studio@…`), jangan email pribadi.
- **Avatar:** `logo.png` untuk keempat platform.
- **Banner YouTube:** `banner.png` · **Sampul Facebook:** `fbcover.png`.

## Riwayat perubahan
- 2026-11-08 — profil berdiri sendiri: rujukan ke channel pasangan dihapus dari deskripsi & bio; link antar-platform ke sosmed channel ini sendiri (pemilik: "satu akun berdiri sendiri sendiri walupun tema sama … link … merujuk ke sosmed lain").
- 2026-11-08 — dibuat: nama, deskripsi, pengaturan 4 platform, aset gambar dari ilustrasi Codex (permintaan pemilik: "buatin versi channel yang lain dengan konsep yang sama").
