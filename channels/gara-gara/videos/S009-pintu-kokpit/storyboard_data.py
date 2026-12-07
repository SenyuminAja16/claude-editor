"""Data shot Short 009 "Terkunci di Luar" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (naskah v2, narasi 109,98 dtk + akhir 2 dtk). 30 fps (upgrade visual 2026-11-21).
Short = potong keras; J-cut suara menandai ganti tempat (series/shorts.md). Skrip 3D membaca shots-rencana.json.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 112.0
FPS = 30
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 2.8),
    ("2a", "B", 5.28), ("2b", "C", 9.97),
    ("3a", "D", 13.37), ("3b", "D", 18.79), ("3c", "E", 21.46), ("3d", "F", 28.41),
    ("4a", "G", 35.01), ("4b", "H", 38.41), ("4c", "I", 42.68), ("4d", "B", 49.35), ("4e", "B", 51.63), ("4f", "C", 55.15),
    ("5a", "B", 57.19), ("5b", "J", 61.07), ("5c", "A", 66.6), ("5d", "C", 68.35), ("5e", "A", 73.32), ("5f", "A", 76.6),
    ("5g", "K", 79.67),
    ("6a", "L", 83.31), ("6b", "M", 88.61), ("6c", "C", 93.65), ("6d", "M", 95.71),
    ("7a", "B", 101.43), ("7b", "B", 106.06),
]
# variasi waktu/cahaya/ruang di set yang sama
TEMPAT = {"1a": "A-lorong", "1b": "A-tombol", "5c": "A-lorong", "5e": "A-tombol", "5f": "A-lorong",
          "2b": "C-modern", "4f": "C-modern", "5d": "C-2015", "6c": "C-modern",
          "6d": "M-kalender", "7b": "B-tombol"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, fps=FPS, tempat=TEMPAT)
    tot = {}
    for s in shots:
        tot[s["set"]] = tot.get(s["set"], 0) + s["selesai"] - s["mulai"]
    print("latar:", ", ".join(f"{k} {v:.1f} dtk ({100 * v / TOTAL:.1f} %)" for k, v in sorted(tot.items())))
    run, maks = 1, 1
    for a, b in zip(shots, shots[1:]):
        run = run + 1 if a["set"] == b["set"] else 1
        maks = max(maks, run)
    print(f"{len(tot)} latar · maks. {maks} shot berturut-turut · latar terbesar {100 * max(tot.values()) / TOTAL:.1f} %")
