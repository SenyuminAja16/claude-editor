#!/usr/bin/env python3
"""Deteksi kedip per frame: tiap frame (64x36) dibandingkan median 9 frame di sekitarnya; cetak frame yang menyimpang > 4.
Pakai: python3 tools/qa_kedip.py video.mp4  — frame lonjak yang SAMA di setiap render ulang = penyebab deterministik."""
import subprocess, sys
import numpy as np
f = sys.argv[1]; W, H = 64, 36
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3).astype(float)
m = a.reshape(len(a), -1, 3).mean(1)
d = [np.abs(a[i] - a[i - 1]).mean() for i in range(1, len(a))]
med = np.stack([np.median(a[max(0, i - 4):i + 5], axis=0) for i in range(len(a))])     # median 9 frame per piksel
e = np.abs(a - med).mean(axis=(1, 2, 3))
bad = [i for i in range(len(a)) if e[i] > 4]
print(len(a), "frame; beda median", round(float(np.median(d)), 2), "maks", round(max(d), 2), "| simpang median maks", round(float(e.max()), 2), "| frame lonjak:", bad[:40])
