---
name: evaluasi
description: Catat metrik video yang sudah tayang (48 jam & 7 hari per platform) lalu ringkas per pilar — pola hook mana yang menang, korelasi skor topik ↔ views — dan perbarui hooks.md "Yang terbukti berhasil", bank hook, dan bobot rubrik. Pakai saat pemilik menempelkan angka views/retensi/analytics, minta "evaluasi", "catat metrik", atau /evaluasi.
---

# Evaluasi setelah tayang

Pesan ke pemilik dalam Bahasa Indonesia. Angka berasal dari pemilik (YouTube Studio, TikTok/IG/FB Insights); jangan dikarang.

> **Ambil otomatis (2026-11-11):** `uv run tools/ambil_metrik.py <folder-video> [--catat 48h|7d]` — YouTube (views, engagedViews, durasi tonton, % ditonton, share, subs, **kurva retensi + adegan tempat penonton pergi**) dan Facebook insights langsung dari API. Hanya "viewed vs swiped" Shorts yang tetap disalin manual dari Studio.

## 1. Catat
Per video × channel × platform × jendela (`48h` / `7d`; video panjang juga `28d`):
```bash
python3 tools/catat_metrik.py <video> <id|en|channel-slug> <youtube|tiktok|instagram|facebook> <48h|7d> \
  views=… viewed=… avd=… retensi3=… likes=… komentar=… share=… simpan=… subs=…
```
`viewed` (alias `stayed`) = % Viewed vs Swiped / *Stayed to watch* (YouTube Shorts, salin manual dari Studio) — **metrik 1** (hook & frame 0); `apv` = % rata-rata ditonton — **metrik 2** (payoff).
Video panjang: `intro` (% bertahan di dtk 30), `apv`, `ctr` (% CTR impresi), `jam` (jam tonton), `dari_shorts` (views dari trafik Shorts) — `ambil_metrik.py` mengisi yang tersedia di API.
Facebook: `views` (3 dtk), `views1m`, `menit` — hanya *qualified views* yang dibayar. Angka ribuan boleh "3,200" / "3.200"; persen boleh "71,2".
Kalau pemilik menempelkan tangkapan layar/teks bebas, ekstrak angkanya dan tunjukkan dulu apa yang akan dicatat.
Status video → `tayang` bila belum; isi URL unggahan di `meta.json` bila diberikan.

## 2. Ringkas
```bash
python3 tools/catat_metrik.py --ringkas <pilar> --tulis
```
→ blok otomatis di "Yang terbukti berhasil" tiap `hooks.md` + `docs/evaluasi-<pilar>.md`.

## 3. Belajar (naikkan temuan, lewat aturan `/feedback`)
- Pola hook dengan viewed% / views jelas di atas rata-rata (≥ 3 video) → tandai **[T] terbukti** di bank; di bawah rata-rata
  ≥ 3 video → turunkan prioritas / pindah ke "gagal". Satu video = anekdot, jangan ubah aturan.
- Spearman skor topik ↔ views < 0,3 dengan n ≥ 5 → usulkan perubahan bobot rubrik di `guidelines/pemilihan-topik.md`
  (tunjukkan kriteria mana yang paling meleset), jangan ubah tanpa persetujuan pemilik.
- Retensi jatuh di detik tertentu (bila pemilik memberi grafik/CSV YouTube Studio) → petakan detik itu ke adegan & `beat` lewat
  `composition/build-<lang>.json` → `timing`; catat di `feedback.md`. Beat yang berulang kali jadi titik jatuh (≥ 3 video) → ubah timing template
  di `guidelines/naskah-dan-hook.md`.
- **Format v2 (2026-11-11): tanpa CTA bersuara** (0/10 high performer memakai CTA verbal; ajakan pindah ke caption + komentar sematan). Keputusan 2026-11-09 "CTA bersuara default" dibatalkan oleh data; bandingkan *stayed*/APV v2 dengan garis dasar 001–002.
- **Lengan topik A/B/C** (`bank-topik.md`, `meta.json` → `lengan`; `reports/Topik penahan penonton brainrot.md`): lengan naik jadi format utama bila unggul **≥ 5 poin *stayed*** dan APV di **2 dari 3** videonya (aturan rumah). B menang *stayed* tapi kalah APV → misteri hanya di hook. Ketiganya lemah di *stayed* → ganti frame 0/bunyi/judul, bukan topik.
- **Video panjang (pilot P1–P4):** tabel otomatis di ringkasan. Keputusan A (±7 hari setelah P2): perbaiki pembuka & kemasan. **Keputusan B** (28 hari setelah P4): mingguan bila ≥ 2/4 pilot APV ≥ 30% + Intro di atas garis video serupa + ≥ 1 video ≥ 1.000 views/28 hari + jam tonton bulanan naik (laju 667 jam/bln).
  CTR < 2% → ganti judul/thumbnail; Intro rendah → tulis ulang 0–30 dtk; APV < 25% → pendekkan ke 10 menit, pertajam cerita mini. Catat keputusan di `docs/PRD.md`.
- Trafik "Shorts → video panjang" nol padahal Related Video terpasang → perbaiki corong (Short setopik + Related Video, judul/thumbnail), bukan isi video panjangnya.
- Topik yang meledak → kandidat **topik ulang** (sudut baru, ≥ 30 episode) di bank-topik.

## 4. Lapor
3–5 kalimat: video terbaik/terburuk per channel, pola yang menang, perubahan yang diusulkan/diterapkan.

## Riwayat perubahan
- 2026-11-11 — Short trailer dihapus; corong = Related Video dari Short biasa yang setopik (pemilik 2026-11-11: "short trailer tidak perlu").
- 2026-11-11 — disesuaikan dengan riset monetisasi/video panjang/topik (pemilik: "sesuaikan semua fungsi channel ini sesuai dengan hasil riset tadi"): metrik 1 stayed/metrik 2 APV, lengan A/B/C, Keputusan A/B video panjang, CTA v2.
- 2026-11-11 — metrik & retensi diambil otomatis lewat `tools/ambil_metrik.py` (pemilik: "apakah anda sudah bisa mengambil datanya" → "gass saya izinkan").
- 2026-11-09 — CTA bersuara kembali jadi default, uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?").
- 2026-11-09 — retensi dipetakan ke beat, evaluasi uji tanpa CTA bersuara (riset struktur konten).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
