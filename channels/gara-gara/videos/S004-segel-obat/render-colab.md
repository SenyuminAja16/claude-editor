# Catatan pemakaian GPU Colab (compute unit)

Ditulis otomatis oleh `tools/colab/catat_cu.py` (pemilik 2026-11-15: render di GPU Colab, catat CU-nya). Jangan diedit tangan.

| # | Mulai | Label | GPU | Durasi | Laju CU/jam | CU terpakai (saldo) | CU perkiraan (laju×waktu) | Saldo awal → akhir |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-16 23:58 | S004 produksi set A–F (s64 1080x1920) | G4 | 667 mnt | 10.05 | 1.48 | 56.6 | 389.22 → 387.74 |
| 2 | 2026-11-17 11:07 | S004 produksi ulang set A–F (s64 1080x1920) | G4 | 27 mnt | 10.05 | 4.02 | 4.02 | 387.74 → 383.72 |
| 3 | 2026-11-17 11:56 | S004 ulang shot 1a (puntiran pergelangan) | G4 | 2 mnt | 10.05 | 0.00 | 0.19 | 383.72 → 383.72 |

**Total:** 3 sesi · 11.60 jam · **5.50 CU** (perkiraan laju×waktu 60.81 CU) · saldo terakhir 383.72 CU

