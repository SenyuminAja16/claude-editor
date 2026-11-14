# Panduan umum (berlaku untuk semua channel)

Panduan di folder ini tidak terikat niche. Aturan yang hanya berlaku untuk satu pilar atau satu channel
**tidak** ditaruh di sini, tetapi di `channels/<pilar>/` atau `channels/<pilar>/<channel>/`.

| File | Isi |
|---|---|
| `produksi.md` | Alur kerja satu video dari ide sampai tayang, status, dan struktur folder video |
| `riset-fakta.md` | Cara mencari & mencatat fakta dan sumber |
| `pemilihan-topik.md` | Rubrik skor topik + cek permintaan (`tools/cek_topik.py`) |
| `naskah-dan-hook.md` | Struktur naskah, prinsip hook, aturan bahasa ID/EN |
| `visual.md` | Gaya visual umum, safe zone, caption, momen 3D |
| `audio.md` | Narasi, musik, SFX, loudness |
| `upload.md` | Metadata & aturan unggah per platform |
| `kepatuhan.md` | Aturan wajib (akurasi, agama, SARA, kesehatan). **Tidak boleh dilonggarkan** |

## Lapisan
umum (`guidelines/`) → pilar/DNA (`channels/<pilar>/`) → seri (`series/<seri>.md`, gaya visual) dan channel
(`channels/<pilar>/<channel>/`, brand/hook/tone) → video (`videos/<id>/`).
Lapisan yang lebih spesifik menang, kecuali `kepatuhan.md`.

## Cara memperbarui
1. Catat permintaan/temuan di `videos/<id>/feedback.md`.
2. Kalau berlaku untuk video berikutnya, pindahkan aturannya ke lapisan yang tepat (lihat `CLAUDE.md`).
3. Tambahkan satu baris di "Riwayat perubahan" file itu: `- YYYY-MM-DD — perubahan (asal: video NNN / permintaan pemilik)`.
4. Jangan menyalin aturan yang sama ke dua lapisan. Kalau sudah berlaku umum, hapus dari lapisan bawah.
