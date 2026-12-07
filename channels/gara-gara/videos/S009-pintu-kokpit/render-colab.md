# Catatan pemakaian GPU Colab (compute unit)

Ditulis otomatis oleh `tools/colab/catat_cu.py` (pemilik 2026-11-15: render di GPU Colab, catat CU-nya). Jangan diedit tangan.

| # | Mulai | Label | GPU | Durasi | Laju CU/jam | CU terpakai (saldo) | CU perkiraan (laju×waktu) | Saldo awal → akhir |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-21 16:25 | S009 produksi set A–M (s64 1080x1920) | G4 | 17 mnt | 10.05 | 2.66 | 1.42 | 333.07 → 330.41 |
| 2 | 2026-11-21 16:42 | S009 produksi set A–M (s64 1080x1920) percobaan 2 | G4 | 29 mnt | 10.05 | 4.70 | 2.39 | 330.41 → 325.71 |
| 3 | 2026-11-21 19:12 | S009 v2 render produksi (detail) | G4 | 34 mnt | – | 5.52 | 0.0 | 325.71 → 320.19 |
| 4 | 2026-11-21 20:16 | S009 v2 ulang 1b 5c 2b (pintu/tangan) | G4 | 6 mnt | – | 0.48 | 0.0 | 320.19 → 319.71 |

**Total:** 4 sesi · 1.42 jam · **13.36 CU** (perkiraan laju×waktu 3.81 CU) · saldo terakhir 319.71 CU

