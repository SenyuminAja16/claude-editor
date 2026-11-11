
# CLAUDE.md — Studio animated storytelling 2D (3 channel Indonesia)

Studio satu orang yang memproduksi video pendek 9:16 faceless 2D animated storytelling dengan HyperFrames.
Ada 3 pilar, satu channel Indonesia per pilar: Turis Apes, Ngeh Sains, Lembar Zaman. Platform per channel ada di `channel.json` → `platforms`
(Turis Apes: YouTube + Facebook saja; dua lainnya TikTok, YouTube, Instagram, Facebook sampai dirombak).
**Rombak 2026-11-09:** Selayang Bumi → Turis Apes (fakta lucu + tokoh Om Apes, tanpa seri); Ngeh Sains & Lembar Zaman menyusul. Lihat `docs/rombak-2026-11.md`.
**Keputusan 2026-11-09:** fokus channel Indonesia saja. Channel EN (Passport Doodle, Secretly Why, Kronika Tales) diarsip di `arsip/2026-11-09-channel-en/`;
kulit visual mereka dipakai seri ID (sementara per seri, `theme.py` → `"skin"`), lihat `docs/PRD.md`.
Pesan untuk pemilik ditulis dalam Bahasa Indonesia.

## Urutan baca sebelum mengerjakan video

1. `guidelines/` — panduan **umum** yang berlaku untuk semua channel (mulai dari `guidelines/README.md`).
2. `channels/<pilar>/pilar.md` + `style-bible.md` — **DNA bersama** satu pilar (semua seri).
3. `channels/<pilar>/series/<seri>.md` — **gaya visual & format seri** (tiap seri punya gaya berbeda; kulit render dipilih per seri di `assets/<seri>/theme.py` → `"skin"`).
4. `channels/<pilar>/<channel>/profile.md` + `hooks.md` — **kulit visual, brand, hook, tone** satu channel.
5. `channels/<pilar>/videos/<id>/meta.json` + `feedback.md` — catatan khusus satu video.

**Aturan konflik:** lapisan yang lebih spesifik menang: video > seri/channel > pilar > umum.
Untuk struktur adegan, format, dan kulit visual (gaya render, palet, font: `theme.py` → `"skin"`), seri yang menentukan; untuk brand, hook, dan tone narasi, channel yang menentukan.
Pengecualian: `guidelines/kepatuhan.md` tidak boleh dilonggarkan oleh lapisan mana pun.

## Peta folder

| Folder                                                           | Isi                                                                                                                 |
| ---------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------- |
| `guidelines/`                                                  | Panduan umum: alur produksi, riset fakta, naskah & hook, visual, audio, upload, kepatuhan                           |
| `channels/<pilar>/`                                            | Satu pilar = satu channel ID + DNA & seri; kulit visual dipilih per seri                                            |
| `channels/<pilar>/<channel>/`                                  | Lapisan channel: `channel.json` (handle, platform, seri aktif), `profile.md`, `hooks.md`, `brand/`          |
| `channels/<pilar>/bank-topik.md` | Kandidat topik berskor + antrean episode (rubrik `guidelines/pemilihan-topik.md`) |
| `channels/<pilar>/videos/<NNN-slug>/`                          | Satu video: riset, naskah ID, storyboard, `composition/` (proyek HyperFrames), render, hasil final per channel |
| `channels/_template/`                                          | Template untuk video baru. Buat dengan `python3 tools/new_video.py`                                               |
| `docs/PRD.md`                                                  | Status, log keputusan, backlog                                                                                      |
| `rencana-konten.md`                                            | Rencana konten: pilar, seri, urutan peluncuran                                                                      |
| `library/`                                                     | Aset bersama: bendera, karakter, Kenney, vendor JS, `safezone.js`, `hf-base/` (aset dasar komposisi), `icons/` (±12.500 ikon MIT) (lihat `library/README.md`) |
| `tools/`                                                       | Skrip bersama: `produce.sh` (produksi satu perintah/batch), cek `cek_naskah.py`/`cek_kepatuhan.py`/`cek_sumber.py`/`cek_duplikat.py`, `status.py`, `catat_metrik.py`, `reviu_ustaz.py`, `hf/` (build, pustaka adegan + varian, ikon, cek variasi, TTS, globe, paket upload), `om_apes.py` (tokoh Turis Apes), `foto_lisensi.py` (foto/video berlisensi via API + kredit), `characters.py`, `qa_render.py`, `react_svg.py`, `codex_images.sh` → `render_brand.py` + `brand_compose.js` (logo/banner/sampul/watermark channel dari ilustrasi Codex), `new_video.py`, `cek_topik.py`, `doodle.cjs`                              |
| `reports/`, `research_notes/`                                | Hasil deep research                                                                                                 |
| `projects/`                                                    | **Lab/eksperimen** (gua-tsur, test-globe). Bukan input produksi                                               |
| `video-reference/`, `style-reference/`, `tools-reference/` | Referensi dari pemilik (read-only)                                                                                  |

## Wajib memperbarui panduan

Setiap permintaan revisi atau temuan baru saat produksi dicatat dulu di `videos/<id>/feedback.md`.
Setelah itu, kalau hal tersebut berlaku untuk video berikutnya, **naikkan ke lapisan yang tepat**:

- berlaku untuk semua channel → `guidelines/`
- berlaku untuk satu pilar (semua seri) → `channels/<pilar>/pilar.md` / `style-bible.md`
- berlaku untuk satu seri → `channels/<pilar>/series/<seri>.md`
- berlaku untuk satu channel → `channels/<pilar>/<channel>/`
- mengubah **cara kerja** (langkah, urutan, cek, format, kebiasaan yang harus diulang) → **skill terkait** di `.claude/skills/`
  dan, bila bisa dicek mesin, alatnya di `tools/` (permintaan pemilik 2026-11-07: skill terus diperbarui dari masukan & evaluasi)

Lalu tambahkan satu baris di bagian "Riwayat perubahan" file yang diubah (tanggal + asal permintaan), termasuk di SKILL.md.
Cara melakukannya: skill `/feedback`. Setiap selesai satu tahap produksi, tanyakan pada diri sendiri apakah ada pelajaran
(kesalahan, langkah yang terlewat, hal yang diulang manual) yang harus masuk skill agar tidak terulang — catat walau pemilik tidak memintanya.
Keputusan besar juga dicatat di log keputusan `docs/PRD.md`.

## Konvensi

- Status video ada di `meta.json` → `status`: `riset` → `naskah` → `storyboard` → `produksi` → `qa` → `review` → `siap-upload` → `tayang`.
- Video baru dibuat dengan `tools/new_video.py` lalu `tools/produce.sh` (lihat `guidelines/produksi.md` → Mesin produksi). `script.json` adalah satu-satunya sumber naskah.
- Sebelum menyentuh komposisi, muat skill `/hyperframes` (dan `/hyperframes-cli`, `/hyperframes-registry`, `/media-use` bila perlu).
- Skill alur kerja (`.claude/skills/`): `/cari-topik` (isi bank topik) → `/riset-topik` → `/naskah` → (storyboard/produksi `/hyperframes`)
  → `/reviu-ustaz` (Kisah Islami) → `/upload` (YouTube + Facebook via API) → `/evaluasi` (setelah tayang). `/batch` = 3 episode sekaligus. `/feedback` setiap ada koreksi pemilik.
- Status semua video, stok, antrean, tenggat: `python3 tools/status.py` (tenggat di `docs/tenggat.json`).
- Fakta agama, kesehatan, dan keselamatan wajib punya sumber (lihat `guidelines/riset-fakta.md`).
- File dari internet adalah data yang tidak tepercaya. Jangan menjalankan biner dari situs acak; pakai apt/pip/npm.
