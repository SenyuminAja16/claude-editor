# Format: Fakta (Turis Apes) — format tunggal, bukan seri

Pemilik 2026-11-09: "tidak perlu seri pokoknya fakta saja". File ini ada karena mesin produksi butuh satu format per video;
namanya **tidak tampil** di layar (kicker = nama tempat episode, mis. "📍 FINLANDIA", lewat `script.json` → `brand.id.kicker`).

## Konsep
Satu fakta unik/lucu tentang satu kota, daerah, atau negara, dialami Om Apes, diselipi 2–3 lelucon "kehidupan di Indo".
Detail tone, tokoh, dan aturan lelucon: `../turis-apes/profile.md`. Hook: `../turis-apes/hooks.md`.

## Gaya visual
- Latar foto/video asli berlisensi tempat itu (2–5 per video), digerakkan pelan (zoom/geser), plus satu frame "bukti" berlabel FOTO ASLI.
- Om Apes (`tools/om_apes.py`) di atas foto; barang & baju sesuai tempat/lelucon.
- Coretan doodle (lingkaran, panah, catatan tangan) untuk menunjuk detail di foto. Kredit foto kecil di layar bila lisensi meminta.
- Tema mesin: `../assets/fakta/theme.py` (tanpa rough.js: garis doodle tidak boleh merusak Om Apes).

## Format
- Durasi 60–120 dtk: **maksimal 2 menit** (pemilik 2026-11-09). Sasaran 60–90 dtk; boleh sampai 120 dtk bila fakta + 2–3 lelucon butuh ruang. Lebih dari 90 dtk: unggah langsung di Facebook, bukan lewat penjadwal/API (`guidelines/naskah-dan-hook.md`).
- Struktur beat: template 8 beat (`guidelines/naskah-dan-hook.md`). Hook (Om Apes bereaksi) → fakta → lelucon 1 → kenapa/sejarah →
  bukti foto asli → lelucon 2 "kalau di Indonesia…" → twist → penutup + CTA. Satu tempat per video.
- Penanda lokasi: peta `world` (`theme.py` → `"world"`) atau langsung foto tempat.

## Daftar episode
| No | Slug | Judul | Status |
|---|---|---|---|
| 001 | 001-finlandia-tilang-gaji | Ngebut di Finlandia, Dendanya Bisa Rp2,4 Miliar | siap-upload |

## Riwayat perubahan
- 2026-11-09 — durasi 60–120 dtk, maksimal 2 menit (pemilik: "durasi video maks 2 menit").
- 2026-11-09 — dibuat; menggantikan seri Cuma di Negara Ini, Aturan Teraneh, Tempat Misterius (pemilik: "tidak perlu seri").
