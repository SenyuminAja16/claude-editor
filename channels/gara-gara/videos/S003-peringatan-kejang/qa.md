# QA — Short 003 "Pernah Baca Ini?" (render produksi v1, 2026-11-15)

Render: Colab G4, EEVEE s64, 1080×1920, 24 fps, 1.908 frame (set A–E + satu `ulang`). CU: `render-colab.md` (5,92 CU).
Render uji/cek diam: GPU laptop (tidak dicatat, sesuai arahan pemilik 2026-11-15).
Lembar QA per set: `tools/.cache/colab/peringatan-kejang-qa/qa-colab/qa-{pratinjau,A..E,ulang-1}/` (`lembar_qa.py`).
Cek tabrakan (`--tabrakan`) dijalankan sebelum render.

## Perbaikan sebelum/selama produksi
| Shot | Masalah | Perbaikan |
|---|---|---|
| 1a, 6b, kartu | ikon ⚠ berisi kilat → mirip tanda listrik PLN (pemilik) | tanda seru umum (`tekstur.py ikon()`) |
| 1b | tangan mengambil popcorn terlalu cepat | waktu diperlambat (ulang Colab) |
| 3a | kamera tidak memperlihatkan anak & TV dengan jelas | kamera dipindah, dorong ke depan |
| 3b | tangan baru menyentuh kening sesudah kata "berkedip" lewat | meringis + tangan ke kening dimajukan (ulang Colab) |
| 4a | pita film sudah terlihat sebelum keluar dari TV | masker UV mengikuti posisi pita |
| 4b | kamera terlalu rendah | dinaikkan 0,3 m |
| 5c | punggung ibu menutupi anak | kamera dari timur; ibu berbalik di tempat |

## Lonjakan yang diterima (disengaja)
- 3b f506→507: gerak tangan cepat ke kening.
- 6a/7a: potongan kamera; 7b: lampu dinyalakan.

## Video akhir `renders/peringatan-kejang-v1.mp4`
- `kenyaringan.py`: −14,05 LUFS, −1,47 dBTP.
- `qa_render.py`: LULUS, 0 gagal, 3 peringatan (jarak keyframe 10,4 dtk; durasi 79,6 dtk, di atas target 60 dtk tetapi masih dalam batas lunak pemilik; diam terlama 6,5 dtk di 3c, hening yang disengaja).
- `hyperframes check`: 0 error (peringatan: ukuran file, kontras 2,3:1, baris akhir tampil 1,84/1,46 dtk, pola sama dengan S002).
- `qa_teks.py`: 98 kejadian teks/label, 0 peringatan (`renders/qa-teks-v1/`); diperiksa mata: tidak ada teks yang menutup wajah/benda kunci, semua di dalam zona aman.
- `qa_kedip.py --pse`: LULUS. 11 transisi, maks. 0 kedip/dtk, tanpa kedip merah (`renders/qa-kedip-v1.json`).
