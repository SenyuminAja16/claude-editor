---
name: evaluasi
description: Catat metrik video yang sudah tayang (48 jam & 7 hari per platform) lalu ringkas per pilar — pola hook mana yang menang, korelasi skor topik ↔ views — dan perbarui hooks.md "Yang terbukti berhasil", bank hook, dan bobot rubrik. Pakai saat pemilik menempelkan angka views/retensi/analytics, minta "evaluasi", "catat metrik", atau /evaluasi.
---

# Evaluasi setelah tayang

Pesan ke pemilik dalam Bahasa Indonesia. Angka berasal dari pemilik (YouTube Studio, TikTok/IG/FB Insights); jangan dikarang.

## 1. Catat
Per video × channel × platform × jendela (`48h` / `7d`):
```bash
python3 tools/catat_metrik.py <video> <id|en|channel-slug> <youtube|tiktok|instagram|facebook> <48h|7d> \
  views=… viewed=… avd=… retensi3=… likes=… komentar=… share=… simpan=… subs=…
```
`viewed` = % Viewed vs Swiped (YouTube Shorts). Angka ribuan boleh "3,200" / "3.200"; persen boleh "71,2".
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
- Uji tanpa CTA bersuara **dihentikan** 2026-11-09 (pemilik); CTA bersuara jadi default.
- Topik yang meledak → kandidat **topik ulang** (sudut baru, ≥ 30 episode) di bank-topik.

## 4. Lapor
3–5 kalimat: video terbaik/terburuk per channel, pola yang menang, perubahan yang diusulkan/diterapkan.

## Riwayat perubahan
- 2026-11-09 — CTA bersuara kembali jadi default, uji tanpa CTA bersuara dihentikan (pemilik saat review 001 Indomie: "kok outro cta nya ngga ada?").
- 2026-11-09 — retensi dipetakan ke beat, evaluasi uji tanpa CTA bersuara (riset struktur konten).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
