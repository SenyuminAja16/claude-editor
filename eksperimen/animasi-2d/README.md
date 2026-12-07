# Eksperimen animasi 2D kartun (mulai 2026-11-22)

**Terpisah dari channel Jarum Sejarah.** Jangan dipakai untuk `channels/gara-gara/` dan jangan dicampur dengan aturan gaya channel itu.

## Tujuan
Membuat animasi tokoh kartun 2D yang ekspresif, dengan acuan `referensi/contoh-kartun-2d.mp4`. Gayanya harus asli milik kita sendiri, bukan tiruan kreator acuan.

## Ciri acuan (hasil analisis)
- Garis tepi tebal, warna rata, latar gradasi sederhana.
- Animasi pose ke pose: gambar berganti ±11 kali per detik, tidak ada tulang yang digerakkan halus.
- Yang menghidupkan: ekspresi wajah yang digambar ulang dan pose tubuh yang ekstrem.

## Rencana uji 1 (±10 detik, 1 tokoh)
1. `desain/` — Codex membuat lembar tokoh: ±6 pose tubuh, ±8 ekspresi wajah, bentuk mulut, dan kedip. Semua tanpa teks. Hal pertama yang dicek: apakah wajahnya konsisten antar-pose.
2. `rakit/` — gambar dirakit di Blender 4.5 (sudah terpasang). Pose ditukar per beat, ditambah bounce, squash, goyang idle, dan kamera.
3. Opsional: Rhubarb Lip Sync untuk gerak mulut otomatis dari audio.
4. `keluar/` — hasil render untuk dinilai pemilik.

Alternatif rig 2D kalau nanti perlu: Synfig, OpenToonz.
