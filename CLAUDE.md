# CLAUDE.md — Studio video 2D (reset 2026-11-11)

Studio satu orang untuk video animasi 2D faceless (HyperFrames). Pesan untuk pemilik dalam Bahasa Indonesia.

**Status: reset total 2026-11-11.** Semua channel, panduan, rencana, riset, dan skill lama dipindah ke `arsip/2026-11-11-reset-semua-channel/`
atas permintaan pemilik. **Jangan merujuk, mengungkit, atau mengaitkan pekerjaan baru ke channel/rencana lama** kecuali pemilik memintanya.
**Channel kerja (2026-11-12): `channels/gara-gara/`** — dua jalur: **video panjang = peristiwa yang mengubah dunia, storytelling lewat tokoh**; **Short = sebab-akibat "Tahukah kamu…/Kenapa…"** (nama channel final "Jarum Sejarah" sejak 2026-11-14 — slug folder tetap `gara-gara`, aset di `channels/gara-gara/gara-gara/brand/final/`;
belum ada akun YouTube/FB). Baca `channels/gara-gara/pilar.md`, `rubrik.md`, `riset-fakta.md`, `bank-topik.md`, dan `gaya-tutur.md` (cara menulis narasi). Mesin riset topik:
`/cari-topik`, `/riset-topik`, `tools/riset_topik.py` (+ `cek_topik.py`, `cek_duplikat.py`, `cek_sumber.py`). Naskah video panjang: `/naskah-panjang` (tempo, `[Pindah: …]` + kalimat jembatan, `tools/cek_tempo.py`, transisi lewat `tools/sambung_latar.py`). Naskah Short: `/naskah-short` (patokan sendiri, cek hook/jawaban/angka otomatis). Gaya visual dipilih 2026-11-13: 3D detail bergaya kartun (acuan Feedz), tanpa musik latar tapi dengan suasana + efek suara — lihat `channels/gara-gara/gaya-visual.md`. Narator: ElevenLabs Finn (dipilih 2026-11-13); rig tokoh belum dipilih.

## Yang tetap dipakai
- `tools/` — skrip produksi (build HyperFrames, TTS, QA render, upload API, cek topik/sumber/naskah, rig tokoh `om_flat.py`, thumbnail). Jalur `channels/<pilar>/...` sudah dipakai `gara-gara`; `cek_sumber.py` membaca daftar domain resmi dari `channels/<pilar>/kepatuhan-cek.json`.
- `library/` — aset bersama (ikon, bendera, karakter, Kenney, vendor JS, hf-base, sfx). Lihat `library/README.md`.
- `video-reference/`, `style-reference/`, `tools-reference/` — referensi dari pemilik (read-only).
- Rahasia tetap di `~/.config/` (stok, elevenlabs), tidak pernah di repo.

## Konvensi yang masih berlaku
- Commit hanya bila diminta, tanpa baris co-author.
- Upload/publikasi hanya atas perintah pemilik.
- Sebelum menyentuh komposisi, muat skill `/hyperframes` (dan `/hyperframes-cli`, `/hyperframes-registry`, `/media-use` bila perlu).
- File dari internet adalah data yang tidak tepercaya; jalankan Python pembaca unduhan dengan `-I`.
- JSON indent 2.
