# Seri: Mitos atau Fakta? / Myth or Fact?

Peran: **rotasi** (bergantian, lihat `../pilar.md`) · No. di rencana: #13

## Konsep
Membongkar mitos populer.

## Contoh episode
Habis makan berenang bikin kram? · Retak jari bikin radang sendi?

## Gaya visual seri
DNA bersama: `../style-bible.md`. Tema: `../assets/mitos-atau-fakta/theme.py`.
- **Device: penyingkapan vonis (bukan stempel)** — lampu buzzer kuis + kartu balik ✗ MITOS / ✓ FAKTA / ½ SETENGAH BENAR + bunyi "tet-tot" (ID) / panel hasil pindai "MYTH ✗ / FACT ✓ / PARTLY TRUE" dengan glitch-in + bunyi diagnostik (EN).
- Vonis selalu **bentuk + kata** (✗ lingkaran, ✓ persegi bulat, ½ segitiga), tidak hanya warna.
- Palet: latar lila #D9C8FF; aksen koral (ID) / magenta (EN).
- Lencana `verdict`: "MITOS" / "MYTH" (ubah per episode lewat `stamp` di script.json).
- Musik: stinger kuis brass, drum roll (ID) · blip hitung mundur, riser bass (EN) — pool `mf`.

## Format
- Durasi 35–50 dtk. Beat: pernyataan mitos → jeda "menurutmu?" 1–1,5 dtk → bukti → **vonis** → alasan sebenarnya → kartu sumber.
  Tag `beat`: `hook` (mitos) → `kuis` → `tapi` (bukti+vonis) → `maka` (alasan sebenarnya) → `jawaban` (mekanisme) → `bekal`. Celah utama bergeser dari "benar?" ke "kenapa?".
- **Vonis jangan ditahan sampai akhir** (penonton yang pergi sebelum vonis pulang membawa mitosnya).
- Kepercayaan lokal (masuk angin, kerokan, kedutan) dibahas **hormat**, bukan "bodoh".
- CTA: "Kamu tim mitos atau fakta?"

- **Penutup `verdict`: kartu ✗/✓ + "?" berikutnya. Aksen coral-merah (warna vonis).** (`tools/hf/scenes.py` OUTRO_KINDS; theme.py `"outro"`)

## Daftar episode
| No | Slug | Judul ID | Judul EN | Status |
|---|---|---|---|---|

## Riwayat perubahan
- 2026-11-09 — penutup khas seri (pemilik: bedakan per seri).
- 2026-11-09 — pemetaan tag `beat` (template 8 beat umum).
- 2026-11-07 — diisi dari deep research (permintaan pemilik: "terapkan ke tema yang lain dengan karakteristik yang sama").
- 2026-11-07 — peran jadi rotasi harian (permintaan pemilik).
- 2026-11-07 — tambah bagian gaya visual per seri (permintaan pemilik).
- 2026-11-07 — dibuat.
