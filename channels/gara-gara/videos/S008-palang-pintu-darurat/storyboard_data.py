"""Data shot Short 008 "Cukup Didorong" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (naskah v3, narasi 130,0 dtk + akhir 2 dtk). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 132.0
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "B", 0.0), ("1b", "C", 2.6),
    ("2", "A", 7.45),
    ("3a", "D", 12.5), ("3b", "B", 17.1), ("3c", "B", 21.4), ("3d", "N", 28.4), ("3e", "N", 32.0),
    ("4a", "C", 38.2), ("4b", "E", 44.85), ("4c", "C", 49.2), ("4d", "C", 52.7), ("4e", "C", 56.2),
    ("5a", "D", 62.9), ("5b", "G", 69.98), ("5c", "F", 76.0), ("5d", "H", 79.05), ("5e", "G", 81.3),
    ("5f", "E", 85.7), ("5g", "J", 90.25),
    ("6a", "K", 97.05), ("6b", "M", 99.3), ("6c", "L", 103.5), ("6d", "A", 107.6), ("6e", "M", 110.3),
    ("6f", "A", 113.25),
    ("7a", "A", 118.7), ("7b", "A", 124.8),
]
# variasi waktu/cahaya/ruang di set yang sama
TEMPAT = {"1a": "B-api", "4e": "C-sesudah", "5a": "D-1904", "5e": "G-belakang", "6d": "A-dekat"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
    # tabel latar (patokan shorts.md: satu latar ≤25 %, ≤3 shot berturut-turut)
    tot = {}
    for s in shots:
        tot[s["set"]] = tot.get(s["set"], 0) + s["selesai"] - s["mulai"]
    print("latar:", ", ".join(f"{k} {v:.1f} dtk ({100 * v / TOTAL:.1f} %)" for k, v in sorted(tot.items())))
    run, maks = 1, 1
    for a, b in zip(shots, shots[1:]):
        run = run + 1 if a["set"] == b["set"] else 1
        maks = max(maks, run)
    print(f"{len(tot)} latar · maks. {maks} shot berturut-turut · latar terbesar {100 * max(tot.values()) / TOTAL:.1f} %")
