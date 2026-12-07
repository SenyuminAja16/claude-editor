# Catatan pemakaian GPU Colab (compute unit)

Ditulis otomatis oleh `tools/colab/catat_cu.py` (pemilik 2026-11-15: render di GPU Colab, catat CU-nya). Jangan diedit tangan.

| # | Mulai | Label | GPU | Durasi | Laju CU/jam | CU terpakai (saldo) | CU perkiraan (laju×waktu) | Saldo awal → akhir |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-22 15:40 | S010 produksi semua set (s64 1080x1920) | G4 | 52 mnt | – | 8.26 | 0.0 | 319.71 → 311.45 |
| 2 | 2026-11-22 16:36 | S010 ulang 2b 4a (laut kedip, abu kaca) | G4 | 0 mnt | 10.05 | 0.00 | 0.02 | 311.45 → 311.45 |
| 3 | 2026-11-22 16:40 | S010 ulang 2b 4a (laut kedip, abu kaca) percobaan 2 | G4 | 19 mnt | 10.05 | 2.65 | 1.61 | 311.45 → 308.80 |
| 4 | 2026-11-22 17:44 | S010 v2 latar kaya + langit wajar (13 shot) | G4 | 30 mnt | 10.05 | 4.46 | 2.5 | 308.80 → 304.34 |
| 5 | 2026-11-22 18:15 | S010 v2 latar kaya (ulang: unduhan gagal krn bug penjaga) | G4 | 41 mnt | 10.05 | 6.68 | 3.41 | 304.34 → 297.66 |
| 6 | 2026-11-22 19:12 | S010 ulang 4f (rotator: kedip merah PSE) | G4 | 5 mnt | 10.05 | 0.60 | 0.43 | 297.66 → 297.06 |

**Total:** 6 sesi · 2.45 jam · **22.65 CU** (perkiraan laju×waktu 7.97 CU) · saldo terakhir 297.06 CU

