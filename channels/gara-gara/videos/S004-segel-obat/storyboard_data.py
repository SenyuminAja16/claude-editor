"""Data shot Short 004 "Kok Disegel?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi/timing.json + transkrip whisper per kalimat (narasi v2 + jeda kalimat 0,6 dtk). Short = potong keras (tanpa transisi larut);
peringatan "ganti tempat tanpa transisi" dari rencana_shot wajar untuk Short (J-cut suara menandai ganti tempat, series/shorts.md).
Skrip 3D membaca shots-rencana.json, bukan menyalin angka.
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 82.7
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "A", 2.3),
    ("2a", "C", 4.6), ("2b", "C", 9.1),
    ("3a", "D", 14.4), ("3b", "D", 19.7), ("3c", "D", 22.7),
    ("4a", "E", 29.3), ("4b", "C", 36.0), ("4c", "E", 42.6),
    ("5a", "F", 46.8), ("5b", "E", 54.7), ("5c", "E", 61.3),
    ("6a", "A", 65.0),
    ("7a", "B", 71.0), ("7b", "B", 77.8), ("akhir", "B", 80.7),
]
# D′ = rumah keluarga Janus (satu proses Blender dengan set D); 4b = toko yang sama menjelang tutup
TEMPAT = {"3b": "D2", "3c": "D2", "4b": "C-malam"}

if __name__ == "__main__":
    shots = [{"id": n, "set": s, "mulai": t, "selesai": (SHOTS[i + 1][2] if i + 1 < len(SHOTS) else TOTAL)} for i, (n, s, t) in enumerate(SHOTS)]
    simpan(HERE, shots, TOTAL, tempat=TEMPAT)
