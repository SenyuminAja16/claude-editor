# Upload (umum)

- **Unggah native** ke TikTok, YouTube Shorts, Instagram Reels, dan Facebook Reels. Tanpa watermark platform lain.
- Satu file `final/<channel>/video.mp4` untuk keempat platform. Perbedaan per platform hanya di metadata.
- Metadata disimpan di `final/<channel>/upload.md`:
  judul (YT ≤ 100 karakter, idealnya ≤ 60), deskripsi, 3–5 hashtag, caption TikTok/IG, cover/thumbnail, sumber fakta.
- **YouTube:** centang "konten yang diubah/sintetis" hanya kalau memang relevan. Tambahkan sumber di deskripsi.
- **Komentar sematan:** ajakan komentar dari video (mis. pertanyaan bekal / "kamu tim mana?") ditaruh di caption postingan **dan** disematkan sebagai komentar pertama di semua platform.
- **Label AI:** narasi TTS/kloning suara mengikuti aturan label tiap platform yang berlaku saat unggah.
- Setelah tayang, isi URL dan metrik (48 jam, 7 hari) di `meta.json`.

## Upload otomatis & jadwal
- **YouTube — `tools/upload_yt.py`** (YouTube Data API, OAuth Desktop "Turis Apes Uploader", project `quiet-canto-498415-g6`
  akun mafazaafnani2005, **In production**, branding = halaman publik studio https://senyuminajastudio.my.id/info/ dari repo
  *Youtube Automation*). Rahasia di `~/.config/stok/` (di luar git). Login sekali per channel:
  `uv run tools/upload_yt.py login <channel>`. Upload: `uv run tools/upload_yt.py upload <video> --jadwal "YYYY-MM-DD HH:MM"` (WIB;
  private + publishAt → tayang otomatis), selalu `--dry-run` dulu. Mengirim judul/deskripsi dari upload.md, thumbnail, subtitle,
  mencatat id/url di meta.json. Token harus milik channel di `channel.json` (kalau beda → dihentikan).
- **Upload = publikasi:** hanya video `siap-upload` dan hanya atas perintah pemilik per video (jadwal disebut pemilik).
- **Batas yang diketahui:** project API yang belum diaudit YouTube bisa membuat upload terkunci *private* (uji pertama 2026-11-09,
  Turis Apes 001: **tidak terkunci**, status Scheduled → tetap cek tiap video baru di Studio); bila "terkunci" → ajukan audit (formulir YouTube API Services) atau pakai client project studio lama yang
  terbukti bisa publik (`tepulala`, repo Youtube Automation). Komentar sematan tidak bisa lewat API → pemilik.
  Thumbnail custom lewat API ditolak 403 selama nomor HP channel belum diverifikasi (fitur lanjutan).
- **Facebook (otomatis):** `tools/upload_fb.py` (Meta app "Turis Apes Uploader", ID 2067003880748643, mode development,
  use case "Kelola segala sesuatu di Halaman Anda" + izin `pages_manage_posts`, `pages_read_engagement`).
  Persiapan sekali: redirect `http://localhost:8765/` di Facebook Login for Business → Pengaturan; `FB_APP_ID`/`FB_APP_SECRET`
  di `~/.config/stok/env` (App Secret disalin **pemilik sendiri**); `uv run tools/upload_fb.py login <channel>` → token Page
  di `~/.config/stok/facebook-token-<channel>.json` (tidak kedaluwarsa kecuali kata sandi diganti/izin dicabut).
  Jalur: ≤ 90 dtk → Reels API (jadwal maks. 29 hari); > 90 dtk → video Page (`published=false` + `scheduled_publish_time`).
  Terbukti 2026-11-09 (Turis Apes 001, 112,9 dtk): jalur video Page tetap jadi **Reel** (permalink `/reel/…`), jadwal tercatat benar.
  `page_id` di `channel.json` = ID profil Page versi baru, **bukan** ID Graph → login mencocokkan lewat username dan
  menyimpan `graph_page_id`. Dialog login yang pernah disetujui hanya menampilkan "Lanjutkan" (pengaturan sebelumnya).
  Selalu `--dry-run` dulu; upload sungguhan hanya atas perintah pemilik. Skrip menolak video yang sudah punya id (cegah dobel).
  Cadangan bila API gagal: jadwalkan manual di Meta Business Suite (agen isi via Chrome, pemilik klik Jadwalkan).

## Profil akun (deskripsi, bio, link)
- **Setiap channel berdiri sendiri.** Deskripsi dan bio tidak menyebut channel pasangan bahasanya ("channel saudara", "EN: @…"), walau temanya sama. Pasangan ID+EN hanya urusan internal (DNA pilar).
- **Link antar-platform = sosmed channel itu sendiri.** YouTube menautkan ke Facebook, TikTok, dan Instagram channel yang sama; begitu juga sebaliknya. Jangan menautkan ke channel pasangan.
- **Facebook:** semua Page dibuat dari satu profil pribadi asli pemilik (jangan profil bernama channel, bisa ditangguhkan). Kategori: Kreator digital + Situs web pendidikan, jenis Halaman: Kreator. Setelah beberapa Page, klik otomatis pada "Buat Halaman" bisa diabaikan Facebook tanpa pesan: agen mengisi form, **pemilik yang mengklik "Buat Halaman" sekali**, lalu agen melanjutkan foto & sampul. Jangan klik berulang (risiko Page dobel).
- **YouTube — membuat channel:** kalau nama ditolak ("This name can't be used"), jangan dicoba berulang. Setelah beberapa kali ditolak YouTube mengunci pembuatan channel di akun itu 24 jam ("too many names that can't be used"). Coba sekali dengan nama sementara, lalu ganti nama lewat Studio → Kustomisasi.
- **Instagram (web):** tiap akun = Akun Meta terpisah (email sendiri), jadi pindah akun selalu minta kata sandi → pemilik login, agen menyetel. Dari web bisa: foto, bio, akun Kreator (kategori Education, tampilkan), Hidden Words, dan nama tampilan lewat accountscenter.instagram.com → Profil → Nama. **Bio berisi emoji gagal tersimpan di web** ("There was a problem saving") → simpan tanpa emoji, tambahkan emoji dari aplikasi. Link bio, Remix/unduh Reels, dan auto-share ke FB **hanya dari aplikasi**. Tawaran "Connect to Facebook" saat beralih ke Kreator = izin akses akun FB → tanya pemilik dulu.
- Link baru dipasang setelah akun tujuannya benar-benar ada (jangan menautkan ke handle yang belum dibuat). Teks per channel: `channels/<pilar>/<channel>/brand/final/about.md`.

## Riwayat perubahan
- 2026-11-09 — upload otomatis Facebook `tools/upload_fb.py` + persiapan Meta app (lanjutan permintaan upload otomatis).
- 2026-11-09 — upload otomatis YouTube `tools/upload_yt.py` + catatan batas API (pemilik: "apakah anda bisa otomatis upload dan penjadwalan").
- 2026-11-09 — CTA bersuara kembali jadi default, uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?").
- 2026-11-09 — komentar sematan untuk ajakan komentar (uji tanpa CTA bersuara; riset struktur konten).
- 2026-11-08 — catatan penolakan nama saat membuat channel YouTube (kasus Lembar Zaman).
- 2026-11-08 — catatan setelan Instagram lewat web (temuan saat menyetel 6 akun IG).
- 2026-11-08 — aturan pembuatan Page Facebook (temuan saat membuat 6 Page).
- 2026-11-08 — bagian "Profil akun": channel berdiri sendiri, link ke sosmed sendiri (pemilik: "satu akun berdiri sendiri sendiri walupun tema sama … link tujuan … merujuk ke sosmed lain").
- 2026-11-07 — dibuat.
