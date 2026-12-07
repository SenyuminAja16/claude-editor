"""Data shot Short 007 "Kok Cuma Tiga Angka?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (narasi v1, jeda kalimat 0,6 dtk). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 137.5
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 2.4),
    ("2a", "J", 4.9), ("2b", "B", 7.4), ("2c", "D", 9.4),
    ("3a", "B", 12.8), ("3b", "C", 18.0), ("3c", "B", 24.45), ("3d", "B", 28.6), ("3e", "B", 32.6),
    ("4a", "D", 38.5), ("4b", "D", 44.85), ("4c", "D", 50.45),
    ("5a", "E", 53.83), ("5b", "F", 60.17), ("5c", "F", 66.9), ("5d", "D", 69.25), ("5e", "D", 73.5), ("5f", "D", 75.07),
    ("6a", "G", 77.4), ("6b", "H", 84.2), ("6c", "I", 91.3), ("6d", "D", 96.2), ("6e", "H", 100.85),
    ("7a", "J", 105.0), ("7b", "J", 111.3), ("7c", "K", 113.97), ("7d", "L", 119.8),
    ("8a", "A", 126.27), ("8b", "A", 133.05),
]
# variasi waktu/cahaya di set yang sama
TEMPAT = {"3d": "B-sorot-balik", "3e": "B-pagi", "5d": "D-1937", "5e": "D-1937", "5f": "D-1937", "6d": "D-malam", "6e": "H-gelap"}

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
