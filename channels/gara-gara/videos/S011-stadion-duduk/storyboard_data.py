"""Data shot Short 011 "Kok Duduk Semua?" (storyboard.md) → shots-rencana.json.

  python3 -I storyboard_data.py

Waktu (detik) dari audio/narasi (naskah v3, narasi 140,1 dtk + akhir 2 dtk); batas shot = awal kalimat (silencedetect −40 dB ≥0,45 dtk,
selaras dengan timing.json per beat). 30 fps. Short = potong keras; J-cut suara menandai ganti tempat (series/shorts.md).
Pemilik 2026-11-22: setiap shot memperlihatkan kejadian/benda yang dibacakan kalimatnya (gaya-visual.md "Adegan = isi naskah").
Pemilik 2026-11-24: GBK, JIS, Kanjuruhan dimodelkan sesuai bentuk aslinya (acuan foto di sumber/ref-visual/).
"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "..", "tools"))
from rencana_shot import simpan

TOTAL = 142.2
FPS = 30
# (id, set, mulai) — selesai = mulai shot berikutnya
SHOTS = [
    ("1a", "A", 0.0), ("1b", "C", 3.4),
    ("2a", "N", 5.2), ("2b", "B", 9.8),
    ("3a", "B", 13.0), ("3b", "C", 15.8), ("3c", "C", 19.1), ("3d", "B", 22.6), ("3e", "B", 26.2), ("3f", "C", 29.9),
    ("3g", "F", 32.9), ("3h", "C", 37.3), ("3i", "C", 39.5), ("3j", "C", 43.1),
    ("4a", "D", 46.6), ("4b", "E", 49.6), ("4c", "E", 54.8), ("4d", "F", 57.3), ("4e", "F", 60.3),
    ("5a", "G", 62.5), ("5b", "G", 67.9), ("5c", "F", 71.9), ("5d", "F", 74.7), ("5e", "A", 77.7), ("5f", "H", 80.8), ("5g", "H", 84.4),
    ("6a", "A", 89.7), ("6b", "A", 94.5), ("6c", "A", 98.1),
    ("7a", "J", 100.2), ("7b", "J", 103.2), ("7c", "K", 105.3), ("7d", "K", 109.6), ("7e", "L", 115.6), ("7f", "M", 119.5), ("7g", "M", 124.9),
    ("8a", "A", 128.0), ("8b", "A", 131.1), ("8c", "A", 134.4),
]
# variasi waktu/cahaya/ruang di set yang sama
TEMPAT = {"1a": "A-tribun-sore", "5e": "A-pintu-putar", "6a": "A-2022-berpagar", "6b": "A-2022-berpagar", "6c": "A-2022-berpagar",
          "8a": "A-tribun-sore", "8b": "A-tribun-sore", "8c": "A-tribun-sore",
          "1b": "C-teras-1989", "3b": "C-teras-1989", "3c": "C-atas-kandang", "3f": "C-terowongan", "3h": "C-pagar", "3i": "C-pagar",
          "3j": "C-lapangan-sesudah",
          "2b": "B-udara", "3a": "B-jalan", "3d": "B-pintu-putar", "3e": "B-gerbang-C",
          "4b": "E-sidang", "4c": "E-luar-gedung", "3g": "F-atas", "4d": "F-atas", "4e": "F-atas", "5c": "F-samping", "5d": "F-samping",
          "5a": "G-meja", "5b": "G-halaman", "5f": "H-parlemen-1990", "5g": "H-bongkar-teras",
          "7a": "J-teras-beton", "7b": "J-tribun-campuran", "7c": "K-udara", "7d": "K-tribun", "7f": "M-fasad", "7g": "M-tribun"}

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
