# Catatan pemakaian GPU lokal

Ditulis otomatis oleh `tools/b3d/catat_gpu.py` (pemilik 2026-11-15: render pakai GPU lokal, catat pemakaiannya). Jangan diedit tangan.

| # | Mulai | Label | Durasi | Frame | dtk/frame | VRAM puncak | Util rata² | Suhu maks | Daya rata² / puncak | Energi | Keluar |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-15 08:48 | A uji 3 frame/shot | 2.5 mnt | 30 | 4.9 | 3712.0 / 4096.0 MiB | 67.1 % | 67.0 °C | 35.7 / 40.19 W | 1.4 Wh | 0 |
| 2 | 2026-11-15 08:51 | A uji ulang 1a,1b,2b,5c,7c,8b | 1.5 mnt | 18 | 5.0 | 2279.0 / 4096.0 MiB | 71.3 % | 68.0 °C | 34.8 / 39.84 W | 0.8 Wh | 0 |
| 3 | 2026-11-15 08:53 | A uji ulang 1b,2b,5c,7c | 0.9 mnt | 12 | 4.7 | 2187.0 / 4096.0 MiB | 68.0 % | 68.0 °C | 34.0 / 39.78 W | 0.5 Wh | 0 |
| 4 | 2026-11-15 08:54 | A uji ulang 1b,2b,7c | 0.8 mnt | 9 | 5.1 | 2163.0 / 4096.0 MiB | 57.2 % | 67.0 °C | 34.0 / 39.84 W | 0.4 Wh | 0 |
| 5 | 2026-11-15 08:55 | B uji 3 frame/shot + A 7c | 2.1 mnt | 15 | 8.5 | 2095.0 / 4096.0 MiB | 78.5 % | 70.0 °C | 36.3 / 41.22 W | 1.3 Wh | 0 |
| 6 | 2026-11-15 08:58 | A 7c + B 3a uji ulang | 0.7 mnt | 6 | 6.6 | 2095.0 / 4096.0 MiB | 51.5 % | 70.0 °C | 29.6 / 39.94 W | 0.3 Wh | 0 |
| 7 | 2026-11-15 08:59 | C uji 3 frame/shot | 1.5 mnt | 27 | 3.3 | 2059.0 / 4096.0 MiB | 71.3 % | 71.0 °C | 35.2 / 40.2 W | 0.8 Wh | 0 |
| 8 | 2026-11-15 09:01 | C uji ulang 4e,5a | 0.3 mnt | 6 | 3.3 | 2021.0 / 4096.0 MiB | 53.5 % | 65.0 °C | 31.5 / 41.57 W | 0.2 Wh | 0 |
| 9 | 2026-11-15 09:02 | D uji 3 frame/shot + C 4e | 1.1 mnt | 14 | 4.7 | 3135.0 / 4096.0 MiB | 74.3 % | 72.0 °C | 34.5 / 41.78 W | 0.6 Wh | 0 |
| 10 | 2026-11-15 09:03 | D uji ulang 6b + ledakan 6c | 0.5 mnt | 5 | 6.0 | 3143.0 / 4096.0 MiB | 73.4 % | 69.0 °C | 35.2 / 39.97 W | 0.3 Wh | 0 |

**Total:** 10 render · 0.20 jam GPU · 142 frame · 7 Wh (±0.01 kWh) · VRAM puncak 3712 MiB · suhu tertinggi 72 °C

GPU: NVIDIA GeForce RTX 3050 Ti Laptop GPU, 595.99.02
