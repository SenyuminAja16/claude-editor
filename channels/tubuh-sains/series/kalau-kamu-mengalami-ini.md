# Seri: Kalau Kamu Mengalami Ini… / If This Ever Happens to You…

Peran: **rotasi** (bergantian, lihat `../pilar.md`) · No. di rencana: #12

## Konsep
Seri lifehack: tips selamat + trik sehari-hari dengan sains di baliknya. WAJIB mengikuti panduan resmi (lihat guidelines/kepatuhan.md).

## Contoh episode
Terjebak di lift · Mobil tercebur sungai · HP kecebur air · Tersedak

## Gaya visual seri
**Kulit render (2026-11-09, sementara):** Ngeh Sains memakai kulit **Night Scan** eks-Secretly Why untuk seri ini (`../assets/kalau-kamu-mengalami-ini/theme.py` → `"skin": "en"`). Deskripsi "EN" di bawah = kulit yang kini dipakai; teks tetap Bahasa Indonesia.

DNA bersama: `../style-bible.md`. Tema: `../assets/kalau-kamu-mengalami-ini/theme.py`.
- **Device: meter bahaya 3 tingkat** — termometer komik "Aman / Waspada / Bahaya" dengan maskot berkeringat (ID) / busur risk-gauge HUD amber #FFB020 → lime (EN); turun ke "aman" saat langkah selesai.
- Langkah bernomor dari lembaga resmi sebagai kartu (ID) / panel HUD bernomor + timer (EN).
- Palet: latar langit #A7D8FF; pita hazard kuning-anggur **hanya di bingkai**.
- Lencana `tab`: "PANDUAN" / "PROTOCOL".
- Musik: perkusi berdetak → ukulele mayor saat solusi (ID) · drone rendah + denyut → pad terbuka (EN) — pool `kk`.

## Format
- Durasi 35–55 dtk. Beat: situasi → bahaya naik (puncak ≤ 2 dtk) → **3 langkah bernomor** dari lembaga resmi (ID: PMI/BNPB/Basarnas/Kemenkes; EN: Red Cross/NFPA/NHS/CDC, dua lembaga beda negara) → kenapa berhasil → kartu sumber.
  Tag `beat`: `hook` (situasi) → `janji` → `kira` (refleks yang salah, bila ada) → `tapi` → `maka` (3 langkah) → `jawaban` (kenapa berhasil) → `bekal`. CTA "Simpan video ini" tetap boleh (nilai praktis).
- Langkah inti sebelum detik 30. Imperatif hanya untuk langkah yang dikutip dengan atribusi lisan ("Menurut PMI…").
- Frame akhir: "Ikuti panduan PMI/BNPB" (ID) · "call your local emergency number" (EN, **tanpa** hardcode 911). CTA: "Simpan video ini".
- Tanpa rekonstruksi kecelakaan nyata; tanpa korban; tanpa aksi yang mudah ditiru.

- **Penutup `checklist`: kartu langkah 1-2-3 + pita simpan. Aksen **oranye darurat** #D9480F (EN #FF9F43, pita #B8360B).** (`tools/hf/scenes.py` OUTRO_KINDS; theme.py `"outro"`)

## Daftar episode
| No | Slug | Judul ID | Judul EN | Status |
|---|---|---|---|---|

## Riwayat perubahan
- 2026-11-09 — seri ini memakai kulit Night Scan eks-Secretly Why (pemilik: "saya akan befokus kepada channel indonesia saja … style yang ada di channel inggris bisa di masukan semua ke channel indo"; per seri "sementara").
- 2026-11-09 — penutup khas seri + aksen pembeda (pemilik: bedakan per seri).
- 2026-11-09 — pemetaan tag `beat` (template 8 beat umum).
- 2026-11-07 — diisi dari deep research (permintaan pemilik: "terapkan ke tema yang lain dengan karakteristik yang sama").
- 2026-11-07 — peran jadi rotasi harian (permintaan pemilik).
- 2026-11-07 — tambah bagian gaya visual per seri (permintaan pemilik).
- 2026-11-07 — dibuat.
