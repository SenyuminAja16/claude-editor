# Seri: Cuma di Negara Ini / Only in This Country

> **NONAKTIF sejak 2026-11-09** — channel Dunia & Negara menjadi Turis Apes tanpa seri (format tunggal `fakta.md`, pemilik: "tidak perlu seri").
> File & tema dibiarkan agar video lama (001–006, ditahan) tetap bisa di-build. Jangan dipakai untuk episode baru.

Peran: **rotasi ke-1 (pembuka)** · No. di rencana: #1

## Konsep
Keunikan sebuah negara diceritakan lewat tokoh. Elemen visual: cap paspor ("Selayang Jepang" / "Passport Stamp: Japan") muncul saat globe zoom ke negara.

## Contoh episode
Jepang tanpa tempat sampah · Kosta Rika tanpa tentara · Kenapa orang Belanda tinggi

Kandidat bertingkat skor & antrean: `../bank-topik.md` (rubrik `guidelines/pemilihan-topik.md`).

## Gaya visual seri
Draf v1 (2026-11-07) dari `reports/Style bible dan hook Selayang Bumi.md`. DNA 1–8 (`../style-bible.md` §0) tampil di detik pertama; seri hanya mengganti latar, palet sekunder, bentuk stempel, font aksen, dan easing. Sonic logo: "thunk" yang sama + motif seri 0,5–0,8 dtk dari rekaman sendiri/CC0. Semua nilai [U].
- **Gaya gambar & tekstur:** Jurnal perjalanan hangat: flat + doodle di atas kertas paspor, Polaroid ilustrasi, washi tape; grain 4–6%.
- **Palet seri:** kertas #F6EFE3 · laut #9ED8E6 · negara fokus #2A9D8F · washi #F4A261 · pill kicker #E4572E · pill sorot caption #FFC93C
- **Aksen tipografi:** Caveat (anotasi tulisan tangan) — cek lisensi di fonts.google.com
- **Rasa gerak:** Memantul: `back.out(1.7)`, `power3.out`; beat 1,5–2,5 dtk.
- **Perangkat khas seri:** Stempel lingkaran ganda (kode ISO-3 + bendera) dengan **nomor episode** (No. 001 / #001). Penutup: halaman paspor yang koleksi stempelnya terus bertambah.
- **Kartu judul / pembuka-penutup:** Globe → zoom ke negara → stempel "SELAYANG [NEGARA]" / "PASSPORT STAMP · [COUNTRY]".
- **Musik & SFX:** "thunk" stempel + motif seri (belum dibuat).
- **Aset:** `../assets/cuma-di-negara-ini/` `theme.py` dipakai `tools/hf/build.py` (palet, kertas, stempel, caption, kicker, kulit EN).

## Format (diisi setelah pilot)
- Durasi:
- Struktur beat: template 8 beat (`guidelines/naskah-dan-hook.md`). `janji` lewat pembanding Indonesia ("kalau di sini…"); `kira` = dugaan penonton soal alasannya; `maka` = sejarah/sebab; `twist` = efek yang tak terduga.
- Elemen pengenal seri (pembuka/penutup/cap visual): penanda lokasi = peta `world` gaya **atlas** (rute dari Jakarta + jarak di ID); penutup `passport` (paspor + slot negara berikutnya).
- Pola judul ID / EN:

## Daftar episode
| No | Slug | Judul ID | Judul EN | Status |
|---|---|---|---|---|
| 001 | jepang-tanpa-tempat-sampah | Cuma di Jepang: Sampahmu Harus Dibawa Pulang | In Japan, You Take Your Trash Home | review |

## Riwayat perubahan
- 2026-11-09 — penanda lokasi = peta dunia 2D gaya seri (pemilik: variasikan globe).
- 2026-11-09 — penutup khas seri (pemilik: bedakan outro per seri).
- 2026-11-09 — struktur beat = template 8 beat umum (riset struktur konten; pemilik "implementasikan").
- 2026-11-07 — tema seri dipindah dari build video 001 ke `assets/cuma-di-negara-ini/theme.py`.
- 2026-11-07 — tautan ke bank topik berskor (permintaan pemilik).
- 2026-11-07 — gaya visual seri diisi draf v1 dari deep research.
- 2026-11-07 — tambah bagian gaya visual per seri (permintaan pemilik).
- 2026-11-07 — dibuat.
