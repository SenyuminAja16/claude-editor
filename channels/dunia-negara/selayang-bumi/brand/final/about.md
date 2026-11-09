# Selayang Bumi — nama, deskripsi & pengaturan platform

Handle sama di semua platform: **`@selayangbumi`** · Bahasa: Indonesia · Pasangan pilar: `@passportdoodle` (EN) — **catatan internal saja, tidak disebut/ditautkan di profil publik**.
Status: **YouTube aktif & sudah dikonfigurasi (2026-11-08)**; TikTok/IG/FB belum dibuat. Panjang teks sudah dihitung (emoji dihitung 2).
Aset gambar (2026-11-08) di folder ini, sumbernya ilustrasi Codex `../artifacts/codex/` + `../artifacts/brand.html`, render ulang: `python3 tools/render_brand.py channels/dunia-negara/selayang-bumi`:
| File | Ukuran | Dipakai di |
|---|---|---|
| `logo.png` | 800×800 | foto profil YouTube, TikTok, Instagram, Facebook (semua dipotong bulat) |
| `banner.png` | 2560×1440 | banner YouTube (teks & logo di area aman 1235×338) |
| `fbcover.png` | 1640×624 | foto sampul Facebook Page (isi di tengah, aman dipotong di HP) |
| `watermark.png` | 300×300, transparan | YouTube → Branding → Watermark video |

## Nama tampilan
| Platform | Nama tampilan | Catatan |
|---|---|---|
| YouTube | `Selayang Bumi` | |
| TikTok | `Selayang Bumi` | |
| Instagram | `Selayang Bumi • Fakta Negara` | kolom "Nama" ikut dicari di IG, jadi diberi kata kunci |
| Facebook Page | `Selayang Bumi` | |

## Deskripsi

### YouTube — Deskripsi channel (≤ 1.000 karakter)
```
Selayang Bumi menceritakan keunikan negara-negara di dunia lewat animasi 2D singkat. Satu negara, satu cerita, lalu kita bongkar "kok bisa"-nya.

Di sini kamu akan ketemu:
🌏 hal-hal yang cuma ada di satu negara
📜 aturan dan kebiasaan unik, plus alasan di baliknya
🧭 tempat-tempat misterius beserta penjelasannya

Video baru setiap hari. Setiap fakta dicek ke sumber, dan sumbernya ada di deskripsi tiap video.

Kerja sama: [EMAIL BISNIS]
```

### TikTok — Bio (≤ 80 karakter, terpakai 61)
```
Keunikan negara di dunia lewat animasi. Video baru tiap hari.
```

### Instagram — Bio (≤ 150 karakter, terpakai 144)
```
🌏 Keunikan negara di dunia lewat animasi
📜 Aturan aneh · tempat misterius
✅ Fakta bersumber, video baru tiap hari
👇 Juga di YouTube · TikTok
```

### Facebook Page — Intro (≤ 101 karakter, terpakai 91)
```
Keunikan negara di dunia lewat animasi 2D singkat. Fakta bersumber, video baru tiap hari 🌏
```

## Pengaturan per platform

### YouTube (YouTube Studio → Setelan)
- **Jenis akun:** buat sebagai **Akun Brand** (bukan channel pribadi), supaya nanti bisa menambah pengelola tanpa berbagi password. Beberapa channel boleh berada di satu akun Google.
- **Verifikasi nomor HP** (Studio → Setelan → Channel → Kelayakan fitur) → membuka video > 15 menit, thumbnail kustom, dan live.
- **Channel → Info dasar:** negara **Indonesia**, kata kunci:
  `fakta unik negara, keunikan negara, fakta dunia, aturan aneh, tempat misterius, cerita negara, animasi edukasi, budaya dunia, geografi, selayang bumi`
- **Channel → Setelan lanjutan → Penonton:** **"Tidak, channel ini tidak dibuat untuk anak-anak"**. Penonton kita 16–34 tahun, dan label "untuk anak" mematikan komentar & notifikasi.
- **Setelan default upload:**
  - Visibilitas: Pribadi (lalu dijadwalkan per video)
  - Kategori: **Pendidikan**
  - Bahasa video & judul: **Indonesia**
  - Lisensi: Lisensi YouTube Standar · izinkan penyematan (embed) · notifikasi ke subscriber: nyala
  - Komentar: **"Tahan komentar yang mungkin tidak pantas untuk ditinjau"**
  - Konten yang diubah/sintetis: **Tidak**, sebagai default. Animasi 2D tidak terlihat seperti kejadian nyata. Dicentang per video hanya kalau ada visual realistis buatan AI (`guidelines/upload.md`).
- **Kustomisasi → Tata letak:** buat 3 playlist, satu per seri: *Cuma di Negara Ini*, *Aturan Teraneh di Dunia*, *Tempat Paling Misterius*.
- **Kustomisasi → Info dasar → Link:** Instagram, TikTok, dan Facebook **milik channel ini sendiri** (lihat "Link antar-platform" di bawah).
- **Watermark** (Branding → Watermark video): `watermark.png`, tampil "Sepanjang video".
- **Keamanan:** aktifkan verifikasi 2 langkah di akun Google.

### TikTok
- **Bio tanpa emoji:** di TikTok web, bio yang memuat emoji gagal tersimpan tanpa pesan error (uji 2026-11-08). Kalau ingin emoji, tambahkan dari aplikasi.
- **Dari web hanya bisa:** foto, bio, akun publik, komentar. Unduhan, Duet/Stitch, filter kata, dan tautan IG/YouTube **hanya dari aplikasi HP**.
- **Daftar dari HP dengan SIM Indonesia.** Wilayah akun TikTok terkunci ke lokasi saat daftar, dan Indonesia memang target channel ini.
- **Jenis akun: Akun Pribadi** dulu (Setelan → Akun). Analitik sudah tersedia di akun pribadi, dan akun pribadi tidak dibatasi ke Commercial Music Library. Pindah ke Akun Bisnis bisa kapan saja kalau butuh link web sebelum 1.000 pengikut.
- **Usia di profil:** 18+ (syarat semua program monetisasi).
- **Privasi:** akun publik · Duet & Stitch: **Semua orang** (membantu jangkauan) · Unduh video: **Mati** (supaya video tidak diunggah ulang orang lain dengan watermark kita).
- **Komentar:** aktifkan filter kata kunci; isi dengan kata kasar dan SARA umum.
- **Per video:** tanpa #fyp/#viral (`profile.md`). Toggle **"Konten buatan AI"** dinyalakan kalau aturan TikTok saat upload mewajibkan label untuk narasi TTS (`guidelines/upload.md`).
- **Keamanan:** verifikasi 2 langkah (Setelan → Keamanan).

### Instagram
- **Akun profesional → Kreator** (Setelan → Jenis akun & alat). Kategori: **Pendidikan** (atau *Kreator Digital* kalau Pendidikan tidak muncul). Tampilkan label kategori: **Ya**.
- **Hubungkan ke Facebook Page Selayang Bumi** lewat Pusat Akun Meta. Dua akun ini milik satu orang, jadi pengelolaan dan monetisasinya lebih mudah.
- **Bagikan Reels ke Facebook otomatis: MATI.** Kita unggah native ke Facebook dengan caption yang berbeda (`guidelines/upload.md`).
- **Remix untuk Reels: Nyala** (membantu jangkauan) · **Unduh Reels oleh orang lain: Mati.**
- **Komentar:** "Sembunyikan komentar yang menyinggung": Nyala, ditambah filter kata manual.
- **Keamanan:** verifikasi 2 langkah.

### Facebook (Page, bukan profil)
- **Jangan membuat profil pribadi bernama channel.** Profil wajib nama asli orang. Profil "Selayang Bumi" yang dibuat 2026-11-08 langsung kena verifikasi lalu ditangguhkan (banding) saat membuat Page. Page selalu dibuat dari profil asli pemilik.
- Klik otomatis pada "Buat Halaman" bisa diabaikan Facebook tanpa pesan: pemilik yang mengklik sekali (lihat `guidelines/upload.md`).
- Kategori "Video creator" tidak tersedia di form Page: pakai **Digital creator** + **Education website**.
- **Buat Halaman** dari profil pribadi pemilik. Profil pribadi tetap tersembunyi; penonton hanya melihat Page.
- **Kategori:** **Digital creator** + **Education website**.
- **Nama pengguna:** `selayangbumi`.
- **Mode profesional / Dasbor profesional:** aktifkan untuk melihat insight dan syarat monetisasi.
- **Hubungkan Instagram** (Setelan → Akun yang ditautkan), tapi **posting silang otomatis tetap mati**.
- **Default unggahan:** video 9:16 diunggah sebagai **Reels**.
- **Caption FB:** dibuat sedikit lebih menjelaskan. Penonton FB lebih tua (`profile.md`).
- **Keamanan:** verifikasi 2 langkah di profil pemilik. Kalau profil pemilik dibobol, Page ikut hilang.

## Bersama untuk keempat platform
- **Link antar-platform:** tiap akun menautkan ke akun lain **channel ini sendiri**, bukan ke channel pasangan bahasanya. Setiap channel berdiri sendiri dan deskripsinya tidak menyebut channel lain.
  - YouTube → Kustomisasi → Info dasar → Link: Facebook, TikTok, Instagram.
  - TikTok → Edit profil: tautkan Instagram & YouTube (+ link web/Facebook bila tersedia).
  - Instagram → Edit profil → Link: YouTube, TikTok, Facebook (+ hubungkan Page di Pusat Akun).
  - Facebook Page → Info → Link: YouTube, TikTok, Instagram.
- **Email:** satu email khusus channel (mis. `selayangbumi.studio@…`), jangan email pribadi. Simpan semua password di pengelola kata sandi.
- **Avatar:** `logo.png` untuk keempat platform.
- **Banner YouTube:** `banner.png` · **Sampul Facebook:** `fbcover.png`.

## Riwayat perubahan
- 2026-11-08 — catatan Facebook: jangan profil bernama channel (profil Selayang Bumi ditangguhkan); kategori Digital creator.
- 2026-11-08 — bio TikTok tanpa emoji + catatan batas TikTok web (temuan saat konfigurasi akun).
- 2026-11-08 — profil berdiri sendiri: rujukan ke channel pasangan dihapus dari deskripsi & bio; link antar-platform ke sosmed channel ini sendiri (pemilik: "satu akun berdiri sendiri sendiri walupun tema sama … link … merujuk ke sosmed lain").
- 2026-11-08 — aset gambar v2 (ilustrasi Codex, tanpa nama seri; permintaan pemilik).
- 2026-11-08 — logo, banner YouTube, sampul Facebook, watermark dibuat (permintaan pemilik: "bagaimana dengan logo/gambar channel serta bannernya").
- 2026-11-08 — dibuat: nama tampilan, deskripsi, dan pengaturan 4 platform (permintaan pemilik: "nama channel, deskripsi, serta konfigurasi dari masing masing platform").
