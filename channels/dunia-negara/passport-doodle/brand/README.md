`artifacts/` = draf & bahan mentah (logo varian, sketsa). `final/` = yang dipakai: logo.png, banner.png (YT), watermark.png, intro/outro, about.md (bio per platform).

Sumber gambar brand (v2, 2026-11-08): ilustrasi tanpa teks dari Codex di `artifacts/codex/` (prompt di `codex/prompt.md`, varian a/b),
disusun oleh `artifacts/brand.html` + `tools/brand_compose.js` (nama channel & slogan pakai font channel). Varian dipilih di `brand.html` (`?a=`/`&b=` atau default `a`).
Render: `python3 tools/render_brand.py channels/dunia-negara/passport-doodle`. Perbandingan varian: `artifacts/pilihan-a-b.jpg`. Versi SVG lama (masih ada nama seri): `artifacts/brand-svg-v1.html`.
Aturan: brand umum, **tanpa nama seri** (`guidelines/visual.md` → Brand channel).
