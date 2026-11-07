---
name: naskah
description: Tulis naskah satu episode (ID + EN) dari research.md ke composition/script.json — hook dari bank v2, tiap kalimat merujuk nomor klaim, nada per channel, durasi per format seri — lalu lolos tools/cek_naskah.py + cek_kepatuhan.py. Pakai saat pemilik minta "naskah", "tulis naskah", "/naskah <video>", atau video berstatus `naskah`.
---

# Naskah satu episode

Argumen: folder video (`channels/<pilar>/videos/<NNN-slug>`) atau `<pilar> <NNN>`. Status video harus `naskah`
(riset selesai lewat `/riset-topik`). Pesan ke pemilik dalam Bahasa Indonesia.

## 0. Baca (berurutan)
`guidelines/naskah-dan-hook.md` → `guidelines/kepatuhan.md` → `channels/<pilar>/pilar.md` → `series/<seri>.md` (durasi, beat, aturan)
→ `profile.md` + `hooks.md` channel tujuan (`meta.json` `"bahasa"`; nada, kata terlarang, bank hook) → `research.md` video
(terutama "Bahan naskah", "Hook terpilih", "Dibuang", "Sensitivitas") → `feedback.md` video.
Contoh format: `channels/_template/contoh/script.json`.

## 1. Kerangka
- Beat mengikuti `series/<seri>.md` (mis. Mitos atau Fakta: mitos → jeda "menurutmu?" → bukti → **vonis ≤ dtk 5** → alasan → kartu sumber).
- Target durasi = format seri (kata ÷ 2,37 ID / 2,91 EN ≈ detik). Kejelasan > singkat, maks. 120 dtk.
- Satu adegan ≈ satu kalimat/caption, kalimat ≤ 15 kata. Re-hook di ±40–60% durasi ("Tapi tunggu…").
- Momen "oh, ternyata" (bila ada di research.md) disampaikan jelas di payoff; isi harus terasa menarik, bukan daftar fakta.
- Payoff hook wajib terjadi; CTA satu kalimat dari `profile.md` (bukan tumpukan like-komen-share).

## 2. Tulis script.json (lapisan narasi)
- Hanya bahasa di `"bahasa"` video. Top-level `"hook_bank": {"<lang>": "<baris>"}` dari bank channel itu; pola beda dari episode
  sebelumnya di channel yang sama.
- Video dua channel (`"bahasa": ["en","id"]`): hook ID dan EN **beda pola**, adegan hook terpisah per bahasa (`"lang"`), narasi ditulis
  ulang bukan diterjemahkan; adegan lain boleh berbagi `vo.id` + `vo.en`; `"order"` per bahasa bila urutan beda.
- Tiap adegan bernarasi: `"klaim": [n, …]` (nomor di research.md) atau `"klaim": "cta" | "transisi" | "pertanyaan"`.
  Angka di narasi harus ada di teks klaim yang dirujuk; angka yang dieja ("dua ribu") tetap dicek manual.
- `"text"`: teks layar per bahasa, hook ≤ 6 kata. `"say"`: ejaan untuk TTS bila beda dari teks (mis. "Tokio").
- Klaim berlabel `lemah` tidak boleh dipakai. Isi bagian "Dibuang" tidak boleh muncul.
- Lapisan visual (`"type"`, `"p"`, `src/`) cukup usulan `"type"` + `"dur"` per adegan; detailnya di tahap storyboard (`/hyperframes`).

## 3. Gerbang
```bash
python3 tools/cek_naskah.py <video> --strict
python3 tools/cek_kepatuhan.py <video> --strict
python3 tools/cek_sumber.py <video>          # tautan & klaim inti
python3 tools/hf/script_md.py <video>         # script.id.md / script.en.md untuk dibaca pemilik
```
Perbaiki sampai tidak ada GAGAL. PERINGATAN boleh tersisa bila beralasan → tulis alasannya di `feedback.md`.

## 4. Tutup
- `meta.json`: `status` → `storyboard`, `title` final ID/EN (pola judul di hooks.md), riwayat.
- `hooks.md`: tandai baris dipakai ("→ dipakai NNN"); kalau hook ditulis ulang karena fakta, catat versi barunya.
- Laporan ke pemilik: hook ID & EN + teks layar, durasi perkiraan per bahasa, sisa PERINGATAN, tautan ke `script.id.md`/`script.en.md`.

## Riwayat perubahan
- 2026-11-07 — naskah satu channel sebagai default (pemilik: topik ID ≠ EN).
- 2026-11-07 — payoff membawa momen "oh, ternyata" (permintaan pemilik).
- 2026-11-07 — dibuat (permintaan pemilik: optimasi skill).
