"""Data shot Short 005 "Kok Ada Rambu Ini?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (narasi v1, jeda kalimat 0,6 dtk). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 81.7
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 2.9),
    ("2a", "B", 5.4),
    ("3a", "C", 12.4), ("3b", "C", 15.6), ("3c", "C", 20.1), ("3d", "B", 25.8),
    ("4a", "D", 28.8), ("4b", "C", 34.8), ("4c", "D", 38.5), ("4d", "D", 41.7),
    ("5a", "C", 45.2), ("5b", "E", 51.9), ("5c", "E", 56.1),
    ("6a", "A", 60.5), ("6b", "A", 63.8),
    ("7a", "A", 67.6), ("7b", "A", 70.9), ("7c", "A", 74.5), ("akhir", "A", 79.7),
]
# 3d = pantai Aceh yang sama sesudahnya; 4b/5a = peta yang sama dengan isi berbeda
TEMPAT = {"3d": "B-sesudah", "4b": "C-dua-samudra", "5a": "C-2005"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
