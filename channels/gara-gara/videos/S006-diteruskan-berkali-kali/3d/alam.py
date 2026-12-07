"""Properti alam & pantai Short 005 (dipakai set A dan B): laut + buih, pasir, pohon kelapa, awan, perahu, semak, rumah panggung.
Semua dari primitif kit.py; garis tepi lewat umum.G."""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as P


def laut(y0, warna="#2f9fc0", dangkal="#6fd0d8", buih=True, lebar=160, seed=1):
    """Laut dari garis pantai y0 ke +Y: bidang dalam + jalur dangkal + pasir basah + 3 garis buih yang maju-mundur pelan."""
    box("laut", (lebar, 400, 0.02), (0, y0 + 200, -0.06), mat("laut", warna, rough=0.12, spec=0.6), bevel=0)
    box("laut_dangkal", (lebar, 9, 0.02), (0, y0 + 4.5, -0.045), mat("laut_dangkal", dangkal, rough=0.1, spec=0.6), bevel=0)
    box("pasir_basah", (lebar, 2.4, 0.02), (0, y0 - 0.9, -0.004), mat("pasir_basah", "#b89b6e", rough=0.3), bevel=0)
    if not buih: return
    bm = mat("buih", "#ffffff", rough=0.6, emit="#ffffff", strength=0.25)
    r = random.Random(seed)
    for i in range(3):
        root = empty(f"buih{i}", (0, y0 + i * 1.6, -0.02))
        x = -lebar / 2
        while x < lebar / 2:
            w = r.uniform(2.5, 6.0)
            sphere(f"buih{i}_s", 0.5, (x + w / 2, r.uniform(-0.15, 0.15), 0), bm, scale=(w, 0.22 + 0.1 * r.random(), 0.035), seg=12, parent=root)
            x += w + r.uniform(0.3, 1.2)
        ayun(root, "location", (0.0, 0.55 - i * 0.1, 0.0), 96 + i * 22, fase=i * 1.7, langkah=8)


def pasir(y0, y1, lebar=160, warna=("#e8d3a2", "#dcc592")):
    box("pasir", (lebar, y1 - y0, 0.3), (0, (y0 + y1) / 2, -0.15), mat_textured("pasir", warna[0], warna[1], "cloth", 0.6, rough=0.95), bevel=0)


def gundukan(seed, daerah, n=14):
    """Gundukan & batu kecil di pasir agar tidak rata."""
    r = random.Random(seed); m = mat("pasir_gundukan", "#dec894", rough=0.95); bt = mat("batu_pantai", "#8d8778", rough=0.8)
    for i in range(n):
        x, y = r.uniform(daerah[0], daerah[1]), r.uniform(daerah[2], daerah[3])
        if r.random() < 0.6: sphere("gundukan", 0.5, (x, y, -0.02), m, scale=(r.uniform(0.6, 1.6), r.uniform(0.4, 1.0), 0.08), seg=12)
        else: G(sphere("batu", r.uniform(0.06, 0.14), (x, y, 0.02), bt, scale=(1.3, 1.0, 0.6), seg=10), 0.006)


def kelapa(nama, loc, tinggi=5.5, miring=(0.5, 0.0), seed=1, buah=True):
    """Pohon kelapa: batang melengkung (ruas), 9 pelepah menjuntai, buah. Mahkota berayun pelan."""
    r = random.Random(seed)
    root = empty(nama, loc)
    bt = mat_textured("batang_kelapa", "#8a6e4e", "#6e553a", "wood", 6, rough=0.85)
    n = 9; pts = []
    for i in range(n + 1):
        u = i / n
        pts.append(Vector((miring[0] * u * u * tinggi * 0.35, miring[1] * u * u * tinggi * 0.35, u * tinggi)))
    for i in range(n):
        G(rod(f"{nama}_btg{i}", pts[i], pts[i + 1] + (pts[i + 1] - pts[i]) * 0.06, 0.16 - 0.06 * i / n, bt, parent=root, seg=10), 0.012)
    top = empty(nama + "_mahkota", tuple(pts[-1]), root)
    dn = (mat("daun_kelapa", "#3f8f45", rough=0.7), mat("daun_kelapa2", "#55a84c", rough=0.7))
    for k in range(9):
        a = 2 * math.pi * k / 9 + r.uniform(-0.2, 0.2); L = r.uniform(1.9, 2.5)
        e = empty(f"{nama}_plp{k}", (0, 0, 0), top); e.rotation_euler = (0, 0, a)
        px, pz = 0.12, 0.1                                                   # rantai 4 ruas bersambung, makin menjuntai
        for jj, ang in enumerate((-0.38, 0.05, 0.5, 0.95)):
            l = L / 4; ang += r.uniform(-0.05, 0.05)
            cx, cz = px + math.cos(ang) * l / 2, pz - math.sin(ang) * l / 2
            G(box(f"{nama}_daun{k}_{jj}", (l + 0.1, 0.52 - 0.11 * jj, 0.035), (cx, 0, cz), dn[k % 2], rot=(0, ang, 0), parent=e, bevel=0.015), 0.012)
            px, pz = px + math.cos(ang) * l, pz - math.sin(ang) * l
    if buah:
        kl = mat("buah_kelapa", "#6f8f3a", rough=0.5)
        for k in range(4):
            a = k * 1.7; G(sphere(f"{nama}_buah{k}", 0.13, (0.17 * math.cos(a), 0.17 * math.sin(a), -0.16), kl, seg=12, parent=top), 0.01)
    ayun(top, "rotation_euler", (0.035, 0.03, 0.02), 110 + seed * 7, fase=seed, langkah=8)
    return root


def awan(nama, loc, s=1.0, seed=1, warna="#ffffff"):
    r = random.Random(seed); root = empty(nama, loc); m = mat("awan_" + warna, warna, rough=1.0, emit=warna, strength=0.35)
    for i in range(6):
        sphere(f"{nama}_{i}", r.uniform(1.6, 2.8) * s, ((i - 2.5) * 2.2 * s, r.uniform(-0.8, 0.8) * s, r.uniform(-0.3, 0.5) * s), m,
               scale=(1.25, 1.0, 0.6), seg=14, parent=root)
    return root


def semak(nama, loc, s=1.0, seed=1, warna=("#4b8f3f", "#3d7a36", "#66a84a")):
    r = random.Random(seed); root = empty(nama, loc)
    for i in range(5):
        G(sphere(f"{nama}_{i}", r.uniform(0.28, 0.5) * s, (r.uniform(-0.45, 0.45) * s, r.uniform(-0.3, 0.3) * s, r.uniform(0.15, 0.4) * s),
                 mat("semak_" + warna[i % 3], warna[i % 3], rough=0.85), scale=(1.1, 1.0, 0.8), seg=10, parent=root), 0.012)
    return root


def pohon(nama, loc, s=1.0, seed=1):
    r = random.Random(seed); root = empty(nama, loc)
    G(cyl(nama + "_btg", 0.12 * s, 1.6 * s, (0, 0, 0.8 * s), mat_textured("batang_pohon", "#6e4e30", "#573c24", "wood", 5, rough=0.85), parent=root, seg=10), 0.012)
    for i in range(4):
        G(sphere(f"{nama}_tajuk{i}", r.uniform(0.7, 1.0) * s, (r.uniform(-0.5, 0.5) * s, r.uniform(-0.5, 0.5) * s, (1.9 + r.uniform(0, 0.7)) * s),
                 mat("tajuk%d" % (i % 2), ("#3f8a3f", "#57a04a")[i % 2], rough=0.85), seg=12, parent=root), 0.014)
    return root


def perahu(nama, loc, rotz=0.0, warna="#2f6fa8", pita="#f2efe6", panjang=4.2, cadik=False, terbalik=False):
    """Perahu kayu nelayan: lambung dari bola dipotong, bangku, tiang pendek; cadik = dua batang bambu di kiri-kanan."""
    root = empty(nama, loc); root.rotation_euler = (math.pi if terbalik else 0, 0, rotz)
    if terbalik: root.location.z = loc[2] + 0.5; root.rotation_euler = (math.pi - 0.12, 0.05, rotz)
    L = panjang / 2
    G(sphere(nama + "_lambung", 1.0, (0, 0, 0.42), mat(nama + "_cat", warna, rough=0.5), scale=(L, 0.55, 0.5), seg=24, parent=root,
             cut=lambda v: v.z > 0.12), 0.016)
    G(torus(nama + "_bibir", 1.0, 0.035, (0, 0, 0.48), mat(nama + "_pita", pita, rough=0.5), parent=root, seg=40), 0.008)
    bpy.data.objects[nama + "_bibir"].scale = (L * 0.985, 0.54, 1.0)
    ky = mat_textured("kayu_perahu", "#8a6238", "#6c4a28", "wood", 4, rough=0.7)
    for x in (-0.9, 0.0, 0.9):
        if abs(x) < L - 0.6: G(box(nama + "_bangku", (0.22, 0.95, 0.04), (x, 0, 0.4), ky, parent=root, bevel=0.008), 0.008)
    if cadik:
        bb = mat_textured("bambu", "#c9b46a", "#a8944e", "wood", 8, rough=0.6)
        for x in (-0.8, 0.8): G(rod(nama + "_lengan", (x, -1.6, 0.52), (x, 1.6, 0.52), 0.035, bb, parent=root), 0.008)
        for y in (-1.6, 1.6): G(rod(nama + "_cadik", (-L * 0.8, y, 0.2), (L * 0.8, y, 0.2), 0.06, bb, parent=root), 0.01)
    return root


def rumah_panggung(nama, loc, rotz=0.0, warna="#b98a56", atap="#7a4a34", s=1.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz); root.scale = (s,) * 3
    ky = mat_textured("kayu_rumah_" + warna, warna, "#a47a4c", "wood", 1.2, rough=0.8)
    tg = mat_textured("tiang_rumah", "#6a4a2c", "#523820", "wood", 5, rough=0.85)
    for x in (-1.5, 0, 1.5):
        for y in (-1.1, 1.1): G(box(nama + "_tiang", (0.16, 0.16, 1.1), (x, y, 0.55), tg, parent=root, bevel=0.01), 0.012)
    G(box(nama + "_lantai", (3.6, 2.8, 0.12), (0, 0, 1.14), tg, parent=root, bevel=0.01), 0.012)
    G(box(nama + "_badan", (3.2, 2.4, 1.9), (0, 0, 2.15), ky, parent=root, bevel=0.02), 0.016)
    am = mat_textured("atap_" + atap, atap, "#5a3626", "cloth", 5, rough=0.9)
    for sg in (-1, 1):
        G(box(nama + "_atap", (3.8, 1.9, 0.1), (0, sg * 0.78, 3.55), am, rot=(sg * 0.62, 0, 0), parent=root, bevel=0.01), 0.016)
    box(nama + "_segitiga", (3.15, 1.6, 0.85), (0, 0, 3.4), ky, parent=root, bevel=0)
    G(box(nama + "_pintu", (0.7, 0.05, 1.3), (-0.6, -1.21, 1.87), mat("pintu_rumah", "#5a3a22", rough=0.7), parent=root, bevel=0.01), 0.008)
    G(box(nama + "_jendela", (0.7, 0.05, 0.6), (0.75, -1.21, 2.3), mat("jendela_rumah", "#3a4a52", rough=0.3), parent=root, bevel=0.01), 0.008)
    for i in range(4): G(box(nama + "_tangga", (0.8, 0.22, 0.05), (-0.6, -1.5 - i * 0.25, 1.05 - i * 0.27), tg, parent=root, bevel=0.005), 0.008)
    return root
