#!/usr/bin/env python3
"""Lembar kontak review: satu frame per adegan (di akhir tiap adegan, setelah animasi masuk).

Usage: python3 tools/hf/sheet.py <composition-dir> <lang> <out.jpg>   (build harus sudah dijalankan untuk <lang>)
"""
import json, pathlib, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw

comp, lang, out = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2], pathlib.Path(sys.argv[3]).resolve()
timing = json.loads((comp / f"build-{lang}.json").read_text())["timing"]
ats = [round(x["start"] + x["dur"] * 0.82, 2) for x in timing]
tmp = pathlib.Path(tempfile.mkdtemp())
subprocess.run(["npx", "--yes", "hyperframes@0.9.19", "snapshot", str(comp), "--at", ",".join(map(str, ats)), "--no-end",
                "-o", str(tmp), "--timeout", "90000"], check=True, capture_output=True)
fs = sorted(tmp.glob("*.png"), key=lambda f: float(f.stem.split("at-")[-1].rstrip("s")))
W, H, COLS = 270, 480, 8
rows = (len(fs) + COLS - 1) // COLS
sheet = Image.new("RGB", (W * min(COLS, len(fs)), (H + 30) * rows), "white")
d = ImageDraw.Draw(sheet)
for i, (f, x) in enumerate(zip(fs, timing)):
    im = Image.open(f).convert("RGB").resize((W, H))
    X, Y = (i % COLS) * W, (i // COLS) * (H + 30)
    sheet.paste(im, (X, Y + 30))
    d.text((X + 8, Y + 8), f"{x['id']}  {x['start']:.1f}s", fill="black")
out.parent.mkdir(parents=True, exist_ok=True)
sheet.save(out, quality=85)
shutil.rmtree(tmp)
print(out)
