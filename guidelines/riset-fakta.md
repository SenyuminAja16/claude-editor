# Riset fakta

- **Setiap klaim di naskah wajib punya sumber** di `research.md`: URL, nama sumber, tanggal akses.
- Urutan kepercayaan sumber: situs resmi pemerintah/lembaga → jurnal/buku → ensiklopedia (Wikipedia/Wikidata
  sebagai pintu masuk, lalu cek rujukannya) → media besar → blog. Konten viral TikTok/IG **bukan** sumber.
- Banyak "fakta unik" yang beredar ternyata hoaks atau dilebih-lebihkan. Kalau hanya ada satu sumber lemah, buang.
- Angka harus disertai tahun. Fakta yang bisa berubah (rekor, populasi, aturan) dicek ulang sebelum tayang.
- Catat juga **fakta yang dibuang** dan alasannya, supaya tidak dipakai lagi di episode lain.
- MCP yang tersedia: `wikipedia`, `wikidata`, `playwright` (render halaman), WebSearch/WebFetch.

## Format `research.md`
```
## Klaim
1. <klaim> — <sumber> (<url>, diakses YYYY-MM-DD) — kuat/sedang
## Dibuang
- <klaim> — alasan
## Pertanyaan terbuka
```

Cek otomatis: `python3 tools/cek_sumber.py <video>` (tautan, tanggal akses, label, klaim inti ≥ 2 sumber; sumber primer resmi tunggal = INFO).
Skill: `/riset-topik`.

## Riwayat perubahan
- 2026-11-07 — rujukan `cek_sumber.py` + skill `/riset-topik` (permintaan pemilik).
- 2026-11-07 — dibuat.
