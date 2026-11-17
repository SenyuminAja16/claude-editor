"""Data shot Short 003 "Pernah Baca Ini?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json + transkrip whisper per kalimat (narasi v1). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 79.5
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "B", 1.6), ("1c", "C", 3.0),
    ("2a", "C", 4.6),
    ("3a", "C", 10.6), ("3b", "C", 17.0), ("3c", "C", 22.3),
    ("4a", "E", 28.8), ("4b", "E", 30.7), ("4c", "E", 34.4),
    ("5a", "D", 40.7), ("5b", "D", 46.1), ("5c", "C", 52.0),
    ("6a", "A", 56.3), ("6b", "E", 62.3), ("6c", "E", 66.6),
    ("7a", "A", 70.1), ("7b", "A", 73.1), ("akhir", "A", 77.6),
]
# C′ = luar apartemen (satu proses Blender dengan set C); 1c & 5c = ruang yang sama tahun 1998
TEMPAT = {"2a": "C2", "3c": "C2", "1c": "C98", "5c": "C98"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
