"""Bandingkan dua folder frame render (mis. Colab vs laptop). Jalankan dengan python venv yang punya numpy:
  "/home/ahmad-mafaza-afnani/Documents/Youtube Automation/.venv/bin/python" -I tools/b3d/bandingkan.py <a> <b> [--gambar out.jpg]
PSNR ≥ 40 dB = praktis identik di mata; < 35 dB = periksa gambar bedanya."""
import sys, pathlib, numpy as np
from PIL import Image
A, B = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
rows = []
for fa in sorted(A.glob("f_*.png")):
    fb = B / fa.name
    if not fb.exists(): continue
    a = np.asarray(Image.open(fa).convert("RGB"), dtype=np.float32); b = np.asarray(Image.open(fb).convert("RGB"), dtype=np.float32)
    d = np.abs(a - b); mse = (d ** 2).mean()
    psnr = 99.0 if mse == 0 else 10 * np.log10(255 ** 2 / mse)
    rows.append((fa.name, psnr, d.max(), (d.max(axis=2) > 8).mean() * 100))
    print(f"{fa.name}  PSNR {psnr:5.1f} dB  beda maks {d.max():3.0f}  piksel beda>8: {rows[-1][3]:5.2f}%")
if rows:
    print(f"RATA-RATA PSNR {np.mean([r[1] for r in rows]):.1f} dB · terburuk {min(r[1] for r in rows):.1f} dB ({min(rows, key=lambda r: r[1])[0]}) · {len(rows)} frame")
if "--gambar" in sys.argv and rows:
    n = min(rows, key=lambda r: r[1])[0]
    a = Image.open(A / n).convert("RGB"); b = Image.open(B / n).convert("RGB")
    d = np.clip(np.abs(np.asarray(a, np.int16) - np.asarray(b, np.int16)).max(axis=2) * 8, 0, 255).astype(np.uint8)
    w, h = a.size; out = Image.new("RGB", (w * 3 // 2, h // 2))
    for i, im in enumerate([a, b, Image.fromarray(d).convert("RGB")]): out.paste(im.resize((w // 2, h // 2)), (i * w // 2, 0))
    out.save(sys.argv[sys.argv.index("--gambar") + 1], quality=88); print("gambar:", sys.argv[sys.argv.index("--gambar") + 1], "(kiri A, tengah B, kanan beda ×8)")
