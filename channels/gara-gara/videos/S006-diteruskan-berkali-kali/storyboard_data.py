"""Data shot Short 006 "Kok Diteruskan Berkali-kali?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json (narasi v1, jeda kalimat 0,6 dtk). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 110.8
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 3.0),
    ("2a", "C", 5.7), ("2b", "C", 8.8),
    ("3a", "B", 12.5), ("3b", "B", 16.8), ("3c", "B", 19.4), ("3d", "B", 22.9), ("3e", "B", 30.0), ("3f", "C", 31.8),
    ("4a", "C", 36.5), ("4b", "C", 41.4),
    ("5a", "C", 47.6), ("5b", "C", 51.5), ("5c", "C", 55.7), ("5d", "C", 60.8), ("5e", "C", 65.6),
    ("6a", "A", 72.2), ("6b", "A", 76.3), ("6c", "C", 79.1),
    ("7a", "C", 82.0), ("7b", "C", 88.3), ("7c", "D", 91.8),
    ("8a", "A", 97.1), ("8b", "A", 100.2), ("8c", "A", 106.0), ("akhir", "A", 108.8),
]
# 3e = pasar yang sama sesudahnya (kosong); isi meja diorama berganti per kelompok
TEMPAT = {"3e": "B-sesudah", "2a": "C-globe", "5c": "C-globe", "7b": "C-globe", "6c": "C-corong"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
