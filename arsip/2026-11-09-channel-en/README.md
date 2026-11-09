# Arsip — 3 channel Inggris (2026-11-09)

Keputusan pemilik 2026-11-09: studio **fokus ke channel Indonesia saja**. Tiga channel EN diarsipkan, belum pernah mengunggah video.

| Folder | Channel | Pilar | Kulit visual (kini dipakai channel ID) |
|---|---|---|---|
| `dunia-negara/passport-doodle/` | Passport Doodle (@passportdoodle) | Dunia & Negara | buku sketsa doodle → Selayang Bumi, seri **Aturan Teraneh** |
| `tubuh-sains/secretly-why/` | Secretly Why (@secretlywhy) | Tubuh & Sains | Night Scan → Ngeh Sains, seri **Kalau Kamu Mengalami Ini** |
| `kisah-sejarah/kronika-tales/` | Kronika Tales (@kronikatales) | Kisah & Sejarah | Engraved Storybook → Lembar Zaman, seri **Misteri Sejarah** |

- **Akun platform tidak dihapus.** Handle, URL, dan to-do pengaturan tiap platform ada di `channel.json`; bio & deskripsi di `brand/final/about.md`.
- Kulit visualnya **tidak ikut diarsip**: kode kulit tetap di `channels/<pilar>/assets/**/theme.py` (kunci `"en"`) dan dipilih per seri
  lewat `THEME["skin"]` (lihat `tools/hf/build.py`). Pembagian kulit per seri bersifat sementara: seri akan dirombak pemilik.
- Folder ini di luar `channels/`, jadi tidak dibaca `build.py`, `init_comp.py`, `new_video.py`, `status.py`, atau `upload_pack.py`.
- Menghidupkan lagi: pindahkan folder channel kembali ke `channels/<pilar>/`, lalu `new_video.py --bahasa en`.
- `hooks.md` tiap channel berisi pola hook EN yang sudah diriset; boleh jadi bahan ide hook ID (tulis ulang, jangan terjemahan harfiah).
