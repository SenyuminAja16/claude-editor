"""Tank sedang generik era 1945 (bentuk umum, tanpa lambang): badan berlereng, rantai + roda, kubah turet bundar, meriam panjang,
lampu depan. Menghadap +Y. Satuan meter (P 6,4 · L 3,0 · T 2,5)."""
import math
import bpy
from umum import *


def tank(nama, loc, rz=0.0, warna="#4a5236", lampu_nyala=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    hijau = mat("tank_" + warna, warna, rough=0.75, metal=0.15)
    gelap = mat("rantai_tank", "#1e1e1c", rough=0.8, metal=0.3)
    G(box(nama + "_badan", (2.3, 5.6, 0.75), (0, 0, 0.95), hijau, parent=root, bevel=0.04), 0.01)
    G(box(nama + "_atas", (2.9, 4.6, 0.55), (0, -0.5, 1.55), hijau, parent=root, bevel=0.05), 0.01)
    G(box(nama + "_dahi", (2.9, 1.5, 0.12), (0, 2.35, 1.2), hijau, rot=(-0.95, 0, 0), parent=root, bevel=0.03), 0.008)
    for sx in (-1, 1):
        G(box(f"{nama}_rantai{sx}", (0.5, 6.3, 1.0), (sx * 1.3, 0, 0.55), gelap, parent=root, bevel=0.2), 0.01)
        for k in range(5):
            cyl(f"{nama}_roda{sx}{k}", 0.4, 0.12, (sx * 1.58, -2.3 + k * 1.15, 0.5), hijau, rot=(0, math.pi / 2, 0), parent=root, seg=20)
        box(f"{nama}_spatbor{sx}", (0.55, 6.0, 0.05), (sx * 1.3, 0, 1.1), hijau, parent=root, bevel=0.01)
    tur = empty(nama + "_turet", (0, -0.3, 1.85), root)
    G(sphere(nama + "_kubah", 1.0, (0, 0, 0.25), hijau, scale=(1.15, 1.35, 0.5), parent=tur, seg=28, cut=lambda c: c.z < -0.05), 0.01)
    cyl(nama + "_kupola", 0.32, 0.25, (0.35, -0.3, 0.75), hijau, parent=tur, seg=16)
    G(cyl(nama + "_meriam", 0.07, 3.2, (0, 2.6, 0.32), hijau, rot=(math.pi / 2, 0, 0), parent=tur, seg=12), 0.004)
    cyl(nama + "_mantel", 0.2, 0.5, (0, 1.2, 0.32), hijau, rot=(math.pi / 2, 0, 0), parent=tur, seg=14)
    for k in range(2):
        cyl(f"{nama}_drum{k}", 0.25, 0.7, (-0.7 + k * 1.4, -3.0, 1.45), hijau, rot=(math.pi / 2, 0, 0), parent=root, seg=14)
    L = None
    if lampu_nyala:
        nyala = mat("lampu_tank_nyala", "#000000", emit="#fff0c8", strength=40)
        sphere(nama + "_lampu", 0.1, (-0.9, 2.95, 1.25), nyala, parent=root, seg=10)
        L = lampu(nama + "_sorot", "SPOT", lampu_nyala, "#fff0c8", (-0.9, 3.1, 1.25), ukuran=0.1, parent=root)
        L.data.spot_size = 0.9; L.data.spot_blend = 0.6
        L.rotation_euler = (math.pi / 2 + 0.12, 0, 0)            # −Z lampu → +Y (depan), sedikit menunduk
    return root, tur, L


def jalankan(root, f0, f1, p0, p1, goyang=0.015):
    """Gerak lurus p0→p1 (LINEAR) + angguk kecil badan."""
    kunci(root, "location", [(f0, p0), (f1, p1)], "LINEAR")
    rz = root.rotation_euler.z
    keys = []
    for k, f in enumerate(range(f0, f1, 9)):
        keys.append((f, (goyang * math.sin(k * 1.7), 0, rz)))
    kunci(root, "rotation_euler", keys)
