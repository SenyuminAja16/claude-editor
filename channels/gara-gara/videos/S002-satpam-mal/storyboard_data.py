"""Data shot Short 002 "Cuma Mau Belanja" (storyboard.md, disetujui pemilik 2026-11-14) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (narasi v3). Short = potong keras (tanpa transisi larut); peringatan
"ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D (3d/umum.py) membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 77.5
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 2.0), ("2a", "X", 4.0), ("2b", "A", 5.3),
    ("3a", "B", 10.0), ("3b", "B", 12.4), ("3c", "B", 15.9),
    ("3d", "C", 18.7), ("4a", "C", 22.2), ("4b", "C", 27.6), ("4c", "C", 29.9), ("4d", "C", 31.4), ("4e", "C", 34.7), ("4f", "C", 39.4),
    ("5a", "C", 41.7), ("5b", "C", 45.1), ("5c", "A", 48.2),
    ("6a", "D", 51.2), ("6b", "D", 54.6), ("6c", "D", 57.6),
    ("7a", "A", 60.1), ("7b", "A", 63.2), ("7c", "A", 65.1), ("8a", "A", 67.1), ("8b", "A", 69.8), ("akhir", "A", 75.0),
]
# 5a–5b: set C dirias ulang (C′ = hotel sesudah 2003) — satu proses Blender dengan set C
TEMPAT = {"5a": "C2", "5b": "C2", "5c": "A2"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
