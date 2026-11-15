# Catatan pemakaian GPU Colab (compute unit)

Ditulis otomatis oleh `tools/colab/catat_cu.py` (pemilik 2026-11-15: render di GPU Colab, catat CU-nya). Jangan diedit tangan.

| # | Mulai | Label | GPU | Durasi | Laju CU/jam | CU terpakai (saldo) | CU perkiraan (laju×waktu) | Saldo awal → akhir |
|---|---|---|---|---|---|---|---|---|
| 1 | 2026-11-15 09:10 | S002 produksi set A–D (s64 1080x1920) | G4 | 26 mnt | 10.05 | 3.61 | 3.99 | 418.34 → 414.73 |
| 2 | 2026-11-15 10:29 | S002 v2: perbaikan tabrakan, set A–D (s64 1080x1920) | G4 | 21 mnt | 20.1 | 4.22 | 3.9 | 411.93 → 407.71 |

**Total:** 2 sesi · 0.78 jam · **7.83 CU** (perkiraan laju×waktu 7.89 CU) · saldo terakhir 407.71 CU


Catatan sesi 2: saldo turun 4,22 CU, tetapi saat itu ada sesi Colab lain (`sigap-ujiulang`, bukan pekerjaan video ini) yang ikut aktif dan laju naik ke 20,1 CU/jam. Pemakaian render ini sendiri ±3,9 CU (perkiraan laju×waktu). Penurunan 2,8 CU di antara sesi 1 dan 2 (414,73 → 411,93) juga berasal dari sesi lain itu.
