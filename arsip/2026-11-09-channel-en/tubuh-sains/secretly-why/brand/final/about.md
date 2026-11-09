# Secretly Why — nama, deskripsi & pengaturan platform

Handle sama di semua platform: **`@secretlywhy`** · Bahasa: Inggris (global) · Pasangan pilar: `@ngehsains` (ID) — **catatan internal saja, tidak disebut/ditautkan di profil publik**.
Status: **siap dipakai saat membuat akun (2026-11-08)**. Panjang teks sudah dihitung (emoji dihitung 2). Brand umum, **tanpa nama seri** (`guidelines/visual.md`).
Aset gambar di folder ini, sumbernya ilustrasi Codex `../artifacts/codex/` + `../artifacts/brand.html`, render ulang: `python3 tools/render_brand.py channels/tubuh-sains/secretly-why`:
| File | Ukuran | Dipakai di |
|---|---|---|
| `logo.png` | 800×800 | foto profil YouTube, TikTok, Instagram, Facebook (semua dipotong bulat) |
| `banner.png` | 2560×1440 | banner YouTube (teks & logo di area aman 1235×338) |
| `fbcover.png` | 1640×624 | foto sampul Facebook Page (isi di tengah, aman dipotong di HP) |
| `watermark.png` | 300×300, transparan | YouTube → Branding → Watermark video |
Teks profil sengaja **bukan terjemahan** Ngeh Sains (pelindung dari deteksi duplikat).

## Nama tampilan
| Platform | Nama tampilan | Catatan |
|---|---|---|
| YouTube | `Secretly Why` | |
| TikTok | `Secretly Why` | |
| Instagram | `Secretly Why • Body Science` | kolom "Nama" ikut dicari di IG, jadi diberi kata kunci |
| Facebook Page | `Secretly Why` | |

## Deskripsi

### YouTube — Deskripsi channel (≤ 1.000 karakter, terpakai 622)
```
Secretly Why reveals the hidden science of what your body is secretly doing, in short 2D animations. Why do you get goosebumps? Is the "wait 30 minutes after eating" rule real? What should you do if your car goes into water?

What you'll find here:
🧠 what your body secretly does, and why
🛟 calm what-to-do-if guides based on official safety advice
❓ popular myths, checked against the evidence

A new video every day. Sources are shown on screen and listed in each video's description. Educational content only, not medical advice.

Business: [BUSINESS EMAIL]
```

### TikTok — Bio (≤ 80 karakter, terpakai 51)
```
The hidden science of your body 🔬 New video daily.
```

### Instagram — Bio (≤ 150 karakter, terpakai 129)
```
🔬 What your body is secretly doing
🛟 What to do if… · myth or fact?
✅ Sourced, new video every day
👇 Also on YouTube & TikTok
```

### Facebook Page — Intro (≤ 101 karakter, terpakai 95)
```
Short animations about the hidden science of your body and how to stay safe. New video daily 🔬
```

## Pengaturan per platform

### YouTube (YouTube Studio → Settings)
- **Jenis akun:** **Brand Account**, boleh di akun Google yang sama dengan channel lain.
- **Verifikasi nomor HP** → membuka video > 15 menit, thumbnail kustom, live.
- **Channel → Basic info:** country **Indonesia**. Negara harus sesuai tempat tinggal pemilik (dipakai untuk pajak & YPP); ini tidak membatasi penonton. Keywords:
  `body science, how the body works, why do we, goosebumps, health myths, myth or fact, survival tips, what to do if, science explained, secretly why`
- **Channel → Advanced → Audience:** **"No, it's not made for kids"**. Setelan ini wajib dikunci.
- **Upload defaults:**
  - Visibility: Private (lalu dijadwalkan per video)
  - Category: **Education**
  - Video & title language: **English**
  - License: Standard YouTube License · allow embedding · publish to subscriptions feed: on
  - Comments: **"Hold potentially inappropriate comments for review"**
  - Altered or synthetic content: **No** sebagai default. Dicentang per video hanya kalau ada visual realistis buatan AI (`guidelines/upload.md`).
- **Customization → Layout:** playlist per seri: *Your Body Is Secretly…*, *If This Ever Happens to You…*, *Myth or Fact?*. Playlist mudah diganti kalau seri berubah; banner & deskripsi channel tidak menyebut seri.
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
- **Hubungkan ke Facebook Page Secretly Why** lewat Meta Accounts Center. Jangan digabung dengan akun Ngeh Sains: satu IG = satu Page.
- **Share Reels to Facebook automatically: OFF** (unggah native, caption berbeda).
- **Allow remixing: On** · **Allow downloads: Off.**
- **Hidden words:** On, ditambah filter manual.
- **Bahasa akun:** English.
- **Security:** two-factor authentication.

### Facebook (Page)
- **Buat Page baru** dari profil pribadi pemilik, terpisah dari Page Ngeh Sains.
- **Kategori:** **Video Creator** + **Education Website**.
- **Username:** `secretlywhy`.
- **Professional dashboard:** aktifkan.
- **Linked accounts:** IG Secretly Why, posting silang otomatis tetap mati.
- **Default unggahan:** Reels.
- **Security:** 2FA di profil pemilik.

## Khusus channel ini
- **Konten kesehatan:** sumber dari dua lembaga beda negara (mis. NHS + CDC) dan tampil di layar. Frame akhir survival: "call your local emergency number", jangan hardcode 911 (`profile.md`).
- **Komentar:** tahan komentar yang berisi saran obat/dosis.

## Bersama untuk keempat platform
- **Link antar-platform:** tiap akun menautkan ke akun lain **channel ini sendiri**, bukan ke channel pasangan bahasanya. Setiap channel berdiri sendiri dan deskripsinya tidak menyebut channel lain.
  - YouTube → Kustomisasi → Info dasar → Link: Facebook, TikTok, Instagram.
  - TikTok → Edit profil: tautkan Instagram & YouTube (+ link web/Facebook bila tersedia).
  - Instagram → Edit profil → Link: YouTube, TikTok, Facebook (+ hubungkan Page di Pusat Akun).
  - Facebook Page → Info → Link: YouTube, TikTok, Instagram.
- **Email:** satu email khusus channel (mis. `secretlywhy.studio@…`), jangan email pribadi.
- **Avatar:** `logo.png` untuk keempat platform.
- **Banner YouTube:** `banner.png` · **Sampul Facebook:** `fbcover.png`.

## Riwayat perubahan
- 2026-11-08 — profil berdiri sendiri: rujukan ke channel pasangan dihapus dari deskripsi & bio; link antar-platform ke sosmed channel ini sendiri (pemilik: "satu akun berdiri sendiri sendiri walupun tema sama … link … merujuk ke sosmed lain").
- 2026-11-08 — dibuat: nama, deskripsi, pengaturan 4 platform, aset gambar dari ilustrasi Codex (permintaan pemilik: "buatin versi channel yang lain dengan konsep yang sama").
