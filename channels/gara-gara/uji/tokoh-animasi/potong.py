"""Potong lembar Codex (latar hijau) jadi bagian RGBA + info.json. Tanpa nama: urut baris lalu kolom."""
import sys, json
import numpy as np
from PIL import Image
from scipy import ndimage
from pathlib import Path
D = Path(__file__).resolve().parent

def komponen(src, minarea=300, gabung=0):
    a = np.asarray(Image.open(src).convert("RGB")).astype(int)
    g, rb = a[..., 1], np.maximum(a[..., 0], a[..., 2])
    hij = (g > 120) & (g - rb > 50)
    obj = ndimage.binary_fill_holes(~hij)
    # gabungkan potongan berdekatan (sepasang mata/alis jadi satu)
    lab, n = ndimage.label(ndimage.binary_dilation(obj, iterations=gabung) if gabung else obj)
    out = []
    for i, s in enumerate(ndimage.find_objects(lab), 1):
        m = (lab[s] == i) & obj[s]
        if m.sum() < minarea: continue
        out.append(dict(x=s[1].start, y=s[0].start, w=s[1].stop - s[1].start, h=s[0].stop - s[0].start, id=i))
    return a, lab, obj, hij, out

def baris(objs, tol):
    objs = sorted(objs, key=lambda o: o["y"] + o["h"] / 2)
    rows, cur = [], []
    for o in objs:
        cy = o["y"] + o["h"] / 2
        if cur and cy - (cur[-1]["y"] + cur[-1]["h"] / 2) > tol:
            rows.append(sorted(cur, key=lambda o: o["x"])); cur = []
        cur.append(o)
    rows.append(sorted(cur, key=lambda o: o["x"]))
    return rows

def simpan(a, lab, obj, hij, o, nama, outdir, pad=6):
    y0, y1 = max(0, o["y"] - pad), min(a.shape[0], o["y"] + o["h"] + pad)
    x0, x1 = max(0, o["x"] - pad), min(a.shape[1], o["x"] + o["w"] + pad)
    sub = a[y0:y1, x0:x1].copy(); gg = sub[..., 1]; rb = np.maximum(sub[..., 0], sub[..., 2])
    sub[..., 1] = np.where(gg > rb + 10, rb + 10, gg)
    m = (lab[y0:y1, x0:x1] == o["id"]) & ~hij[y0:y1, x0:x1]
    m = ndimage.binary_fill_holes(m) & ~hij[y0:y1, x0:x1] | (m)
    # lubang bergaris dalam (genggaman) tetap transparan: hanya isi lubang kecil
    al = ndimage.gaussian_filter(m.astype(float), 0.7)
    Image.fromarray(np.dstack([sub.clip(0, 255), (al * 255).clip(0, 255)]).astype(np.uint8), "RGBA").save(outdir / f"{nama}.png")
    return dict(x=int(x0), y=int(y0), w=int(x1 - x0), h=int(y1 - y0))

if __name__ == "__main__":
    src, gab = sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 0
    a, lab, obj, hij, out = komponen(D / "codex" / f"{src}.png", gabung=gab)
    for r, row in enumerate(baris(out, 60)):
        print(r, [(o["x"], o["y"], o["w"], o["h"]) for o in row])
