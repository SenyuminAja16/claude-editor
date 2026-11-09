`artifacts/` = draf & bahan mentah (logo varian, sketsa). `final/` = yang dipakai: logo.png, banner.png (YT), watermark.png, intro/outro, about.md (bio per platform).

Sumber gambar brand (v2, 2026-11-08): ilustrasi tanpa teks dari Codex di `artifacts/codex/` (prompt di `codex/prompt.md`, varian a/b, dibuat dengan `tools/codex_images.sh`),
disusun oleh `artifacts/brand.html` + `tools/brand_compose.js` (nama channel & slogan pakai font channel). Default varian A; ganti lewat `?a=`/`&b=` di `brand.html`.
Render: `python3 tools/render_brand.py channels/kisah-sejarah/kronika-tales`. Perbandingan varian: `artifacts/pilihan-a-b.jpg`.
Aturan: brand umum, **tanpa nama seri** (`guidelines/visual.md` → Brand channel).
