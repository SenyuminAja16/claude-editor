"""Data shot Short 010 "Tanpa Mesin di Atas Jawa" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi (naskah v1, narasi 118,2 dtk + akhir 2 dtk); batas shot = awal kalimat (transkrip ulang Whisper,
selaras dengan timing.json per beat). 30 fps. Short = potong keras; J-cut suara menandai ganti tempat (series/shorts.md).
Pemilik 2026-11-22: setiap shot memperlihatkan kejadian/benda yang dibacakan kalimatnya (gaya-visual.md "Adegan = isi naskah").
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 120.2
FPS = 30
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0),
    ("2a", "B", 5.3), ("2b", "C", 9.5),
    ("3a", "B", 15.5), ("3b", "A", 17.9), ("3c", "F", 24.4),
    ("3d", "E", 28.4), ("3e", "E", 30.3), ("3f", "D", 32.4), ("3g", "E", 34.6), ("3h", "E", 37.3),
    ("3i", "D", 39.4), ("3j", "A", 43.8), ("3k", "P", 47.6),
    ("4a", "E", 51.9), ("4b", "G", 56.3), ("4c", "G", 59.5), ("4d", "G", 62.5), ("4e", "A", 67.0), ("4f", "H", 72.4),
    ("5a", "I", 74.9), ("5b", "I", 78.6), ("5c", "J", 80.2),
    ("6a", "K", 84.5), ("6b", "F", 89.7), ("6c", "E", 91.5), ("6d", "P", 93.3),
    ("7a", "F", 95.3), ("7b", "M", 98.5), ("7c", "N", 101.6), ("7d", "O", 106.2),
    ("8a", "B", 109.4), ("8b", "A", 112.2),
]
# variasi waktu/cahaya/ruang di set yang sama
TEMPAT = {"1a": "A-sayap", "3b": "A-lebar", "3j": "A-lebar", "4e": "A-lebar", "8b": "A-sayap",
          "2a": "B-ruang-tunggu", "3a": "B-jendela", "8a": "B-ruang-tunggu",
          "3f": "D-jendela", "3c": "F-galunggung-malam", "6b": "F-pos-1987", "7a": "F-siang-2026",
          "4b": "G-makro", "6c": "E-1987", "6d": "P-jalur"}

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
    print(f"{len(tot)} latar · {len(shots)} shot · maks. {maks} shot berturut-turut · latar terbesar {100 * max(tot.values()) / TOTAL:.1f} %")
