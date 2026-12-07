"""Pintu & benda pintu Short 008 "Cukup Didorong" (generik, tanpa merek; storyboard.md "Aturan khusus").

Konvensi semua pintu: root di tengah bawah lubang pintu, bidang dinding = bidang x–z lokal, tebal dinding sepanjang y lokal.
Daun pintu menggantung pada empty `engsel` di x = −w/2 (kiri bila dilihat dari −Y); rotation_euler.z POSITIF = daun mengayun ke +Y.

pintu_darurat (baja hijau + palang dorong perak di muka −Y, pengatup di +Y) · buka (key sudut) · tekan_palang ·
pintu_kayu_1903 (daun ganda berpanel, kaca kecil, kenop) · gerbang_lipat (kisi besi lipat + gembok) · kunci_bascule (tuas asing) ·
gelas_es (gelas plastik minuman) · garis_ukur (garis emisi + ujung tegak)
"""
import math
import bpy
from mathutils import Vector
from umum import *
import pustaka as P

M = P.M


def pintu_darurat(nama, loc, rotz=0.0, w=1.0, h=2.1, warna="#2f5a44", kaca=True, pengatup=True, palang=True):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    baja = M("kusen_baja", "#8a9094", metal=0.6, rough=0.4)
    for nm, sz, lc in ((nama + "_kusen_k", (0.07, 0.16, h + 0.07), (-w / 2 - 0.035, 0, (h + 0.07) / 2)),
                       (nama + "_kusen_n", (0.07, 0.16, h + 0.07), (w / 2 + 0.035, 0, (h + 0.07) / 2)),
                       (nama + "_kusen_a", (w + 0.14, 0.16, 0.07), (0, 0, h + 0.035))):
        G(box(nm, sz, lc, baja, parent=root, bevel=0.008), 0.006)
    eng = empty(nama + "_engsel", (-w / 2, 0, 0), root)
    cat = M("cat_pintu_" + warna, warna, rough=0.45, spec=0.4)
    daun = G(box(nama + "_daun", (w - 0.01, 0.05, h - 0.01), (w / 2, 0, h / 2), cat, parent=eng, bevel=0.006), 0.008)
    for z in (0.25, h - 0.3):
        cyl(nama + "_engsel_tabung", 0.018, 0.12, (0.0, 0.0, z), baja, parent=eng, seg=10)
    if kaca:  # jendela intip kecil berkaca kawat
        G(box(nama + "_kaca_bingkai", (0.26, 0.062, 0.52), (w * 0.62, 0, 1.6), M("karet_hitam", "#1a1a1a", rough=0.6), parent=eng, bevel=0.01), 0.004)
        box(nama + "_kaca", (0.2, 0.066, 0.46), (w * 0.62, 0, 1.6), mat_alpha("kaca_kawat", "#b8d0d0", 0.35), parent=eng, bevel=0)
    out = {"root": root, "engsel": eng, "daun": daun, "w": w, "h": h}
    if palang:
        perak = M("palang_perak", "#c9ced2", metal=0.9, rough=0.22)
        x0, x1 = w * 0.1, w * 0.9                                # palang 0,8 lebar daun (≥ ½, klaim 3)
        zc = 1.0                                                 # 87–122 cm (klaim 3)
        for x in (x0, x1):
            G(box(nama + "_dudukan", (0.09, 0.08, 0.13), (x, -0.065, zc), perak, parent=eng, bevel=0.02), 0.005)
        G(box(nama + "_rumah_palang", (x1 - x0 - 0.06, 0.05, 0.07), ((x0 + x1) / 2, -0.05, zc + 0.01), M("palang_gelap", "#5c6266", metal=0.7, rough=0.35), parent=eng, bevel=0.012), 0.004)
        pv = empty(nama + "_palang_pv", (0, 0, 0), eng)
        G(box(nama + "_palang", (x1 - x0 - 0.1, 0.05, 0.06), ((x0 + x1) / 2, -0.105, zc), perak, parent=pv, bevel=0.02), 0.005)
        box(nama + "_palang_garis", (x1 - x0 - 0.18, 0.006, 0.012), ((x0 + x1) / 2, -0.132, zc), M("palang_lis", "#2a2e30", rough=0.4), parent=pv, bevel=0)
        out.update(palang=pv, palang_x=((x0 + x1) / 2), palang_z=zc, palang_x0=x0, palang_x1=x1)
    if pengatup:  # pengatup pintu (door closer) di sisi +Y atas
        G(box(nama + "_pengatup", (0.32, 0.07, 0.07), (0.3, 0.06, h - 0.1), M("pengatup", "#9a9ea2", metal=0.5, rough=0.35), parent=eng, bevel=0.015), 0.004)
        G(rod(nama + "_lengan_atup", (0.45, 0.07, h - 0.06), (0.62, 0.11, h + 0.04), 0.012, baja, parent=eng), 0.003)
    # tarikan di sisi +Y (tangga): gagang tarik vertikal
    if palang:
        G(rod(nama + "_tarikan", (w * 0.88, 0.09, 0.85), (w * 0.88, 0.09, 1.15), 0.014, M("palang_perak", "#c9ced2", metal=0.9, rough=0.22), parent=eng), 0.003)
        for z in (0.85, 1.15): rod(nama + "_tarikan_kaki", (w * 0.88, 0.025, z), (w * 0.88, 0.09, z), 0.01, baja, parent=eng)
    return out


def buka(D, keys, interp=None):
    """keys = [(frame, derajat), …] untuk daun pintu (positif = ke +Y lokal)."""
    e = D["engsel"]
    for f, deg in keys:
        e.rotation_euler = (0, 0, math.radians(deg)); e.keyframe_insert("rotation_euler", index=2, frame=f)
    fs = {round(f) for f, _ in keys}           # hanya kunci ini; tanpa interp → BEZIER (kunci baru mewarisi kunci sebelumnya)
    for fc in e.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            if round(k.co.x) in fs: k.interpolation = interp or "BEZIER"


def tekan_palang(D, f, lepas=None, dalam=0.03):
    pv = D["palang"]
    pv.location = (0, 0, 0); pv.keyframe_insert("location", index=1, frame=f - 1)
    pv.location = (0, dalam, 0); pv.keyframe_insert("location", index=1, frame=f + 2)
    if lepas:
        pv.keyframe_insert("location", index=1, frame=lepas)
        pv.location = (0, 0, 0); pv.keyframe_insert("location", index=1, frame=lepas + 4)


def titik_palang(D, deg, dx=0.0, dy=-0.14):
    """Titik dunia di muka palang (untuk raih) bila daun berada di sudut `deg`."""
    e = D["engsel"]; old = e.rotation_euler.z
    e.rotation_euler.z = math.radians(deg); bpy.context.view_layer.update()
    p = e.matrix_world @ Vector((D["palang_x"] + dx, dy, D["palang_z"]))
    e.rotation_euler.z = old; bpy.context.view_layer.update()
    return p


def pintu_kayu_1903(nama, loc, rotz=0.0, w=1.7, h=2.5, warna="#5a3020", kaca=True, kenop=True, ganda=True):
    """Pintu kayu ganda 1903: dua daun berpanel, kaca kecil berbingkai di atas, kenop kuningan. Engsel kiri & kanan.
    Daun kiri = engsel L (x −w/2), daun kanan = engsel R (x +w/2, sudut positif = juga ke +Y bila diputar negatif)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    ky = mat_textured("kayu_pintu_" + warna, warna, "#3e2014", "wood", 3, rough=0.5)
    lis = mat_textured("kayu_lis_1903", "#6e4028", "#4a2a18", "wood", 3, rough=0.45)
    kuningan = M("kuningan", "#c8a03a", metal=0.9, rough=0.3)
    for nm, sz, lc in ((nama + "_kusen_k", (0.12, 0.24, h + 0.25), (-w / 2 - 0.06, 0, (h + 0.25) / 2)),
                       (nama + "_kusen_n", (0.12, 0.24, h + 0.25), (w / 2 + 0.06, 0, (h + 0.25) / 2)),
                       (nama + "_kusen_a", (w + 0.36, 0.28, 0.2), (0, 0, h + 0.15))):
        G(box(nm, sz, lc, lis, parent=root, bevel=0.02), 0.008)
    G(box(nama + "_mahkota", (w + 0.5, 0.32, 0.08), (0, 0, h + 0.29), lis, parent=root, bevel=0.02), 0.008)
    daun = []; n = 2 if ganda else 1; dw = w / n
    for i in range(n):
        sx = -1 if i == 0 else 1
        e = empty(f"{nama}_engsel{i}", (sx * w / 2, 0, 0), root)
        cx = -sx * dw / 2
        G(box(f"{nama}_daun{i}", (dw - 0.012, 0.06, h - 0.01), (cx, 0, h / 2), ky, parent=e, bevel=0.008), 0.008)
        for zc, hh in ((0.5, 0.6), (1.25, 0.6)):          # panel timbul
            for fy in (-1, 1):
                G(box(f"{nama}_panel{i}", (dw - 0.22, 0.02, hh), (cx, fy * 0.035, zc), lis, parent=e, bevel=0.01), 0.004)
        if kaca:
            G(box(f"{nama}_kaca_bingkai{i}", (dw - 0.24, 0.07, 0.55), (cx, 0, h - 0.5), lis, parent=e, bevel=0.01), 0.004)
            box(f"{nama}_kaca{i}", (dw - 0.32, 0.074, 0.45), (cx, 0, h - 0.5), mat_alpha("kaca_1903", "#c8b88a", 0.45), parent=e, bevel=0)
        if kenop:
            for fy in (-1, 1):
                G(sphere(f"{nama}_kenop{i}", 0.032, (-sx * (dw - 0.1), fy * 0.07, 1.05), kuningan, parent=e, seg=12), 0.003)
                cyl(f"{nama}_kenop_leher{i}", 0.012, 0.05, (-sx * (dw - 0.1), fy * 0.045, 1.05), kuningan, rot=(math.pi / 2, 0, 0), parent=e, seg=8)
        daun.append(e)
    return {"root": root, "daun": daun, "w": w, "h": h}


def getar_daun(D, f0, f1, amp=1.6, seed=1):
    """Daun pintu bergetar didorong/ditarik (tak terbuka): sudut kecil acak ±amp derajat."""
    import random
    rr = random.Random(seed)
    for i, e in enumerate(D["daun"]):
        sx = 1 if i == 0 else -1
        for f in range(f0, f1 + 1, 2):
            e.rotation_euler = (0, 0, sx * math.radians(rr.uniform(-amp, amp * 0.4))); e.keyframe_insert("rotation_euler", index=2, frame=f)


def gerbang_lipat(nama, loc, rotz=0.0, w=1.8, h=2.4, gembok=True):
    """Gerbang besi lipat (accordion) di depan pintu: batang tegak + silang X, rel atas, rantai & gembok di tengah."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    bs = M("besi_hitam", "#2a2a2c", metal=0.6, rough=0.45)
    G(box(nama + "_rel", (w + 0.1, 0.08, 0.06), (0, 0, h), bs, parent=root, bevel=0.01), 0.004)
    G(box(nama + "_rel_bawah", (w + 0.1, 0.06, 0.04), (0, 0, 0.03), bs, parent=root, bevel=0.01), 0.004)
    n = 12
    xs = [-w / 2 + w * i / n for i in range(n + 1)]
    for x in xs: G(rod(nama + "_tegak", (x, 0, 0.04), (x, 0, h), 0.012, bs, parent=root), 0.002)
    for a, b in zip(xs, xs[1:]):
        for z0 in (0.1, 0.9, 1.7):
            G(rod(nama + "_silang", (a, 0.01, z0), (b, 0.01, z0 + 0.7), 0.008, bs, parent=root), 0.0015)
            G(rod(nama + "_silang", (b, -0.01, z0), (a, -0.01, z0 + 0.7), 0.008, bs, parent=root), 0.0015)
    out = {"root": root}
    if gembok:
        rt = M("rantai", "#55565a", metal=0.85, rough=0.35)
        for k in range(7):
            torus(nama + "_rantai", 0.028, 0.008, (0.0, -0.04, 1.3 - k * 0.045), rt, rot=(0, (k % 2) * math.pi / 2, 0), parent=root, seg=10)
        gb = G(box(nama + "_gembok", (0.09, 0.04, 0.1), (0, -0.05, 0.95), M("gembok", "#8a7a3a", metal=0.85, rough=0.3), parent=root, bevel=0.02), 0.003)
        G(torus(nama + "_gembok_lengkung", 0.03, 0.008, (0, -0.05, 1.02), rt, rot=(math.pi / 2, 0, 0), parent=root, seg=12), 0.002)
        out["gembok"] = gb
    return out


def kunci_bascule(nama, loc, rotz=0.0, h=2.3):
    """Kunci bascule (benda saja): batang tegak di tepi daun dengan tuas logam berbentuk aneh di tengah. Tidak menjelaskan cara membuka."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    lg = M("besi_bascule", "#4a4640", metal=0.75, rough=0.35)
    G(rod(nama + "_batang", (0, 0, 0.1), (0, 0, h), 0.012, lg, parent=root), 0.002)
    G(box(nama + "_badan", (0.08, 0.05, 0.22), (0, -0.01, 1.1), lg, parent=root, bevel=0.015), 0.003)
    pv = empty(nama + "_tuas_pv", (0, -0.04, 1.14), root)
    G(box(nama + "_tuas", (0.03, 0.03, 0.2), (0.07, 0, -0.06), M("besi_tuas", "#6a6258", metal=0.8, rough=0.3), rot=(0, 0.9, 0), parent=pv, bevel=0.008), 0.002)
    G(sphere(nama + "_tuas_ujung", 0.025, (0.14, 0, -0.13), lg, parent=pv, seg=10), 0.002)
    for z in (0.1, h): G(box(nama + "_pengait", (0.05, 0.04, 0.05), (0, 0, z), lg, parent=root, bevel=0.01), 0.002)
    return {"root": root, "tuas": pv}


def gelas_es(nama, parent=None, loc=(0, 0, 0)):
    """Gelas plastik minuman es (kopi susu) dengan sedotan."""
    root = empty(nama, loc, parent)
    G(cyl(nama + "_gelas", 0.045, 0.15, (0, 0, 0.075), mat_alpha("plastik_gelas", "#e8eef0", 0.35), r2=0.036, seg=20), 0.002).parent = root
    cyl(nama + "_isi", 0.041, 0.11, (0, 0, 0.058), M("kopi_susu", "#a8764e", rough=0.3), r2=0.034, seg=20).parent = root
    cyl(nama + "_tutup", 0.047, 0.012, (0, 0, 0.152), mat_alpha("plastik_tutup", "#f0f4f4", 0.5), seg=20).parent = root
    G(rod(nama + "_sedotan", (0.01, 0, 0.05), (0.02, 0, 0.24), 0.006, M("sedotan", "#1f6a5a", rough=0.4)), 0.001).parent = root
    return root


def garis_ukur(nama, p0, p1, warna="#ff9a2e", tebal=0.012, ujung=0.08, parent=None, kuat=4.0):
    """Garis ukur emisi (dua titik dunia di bidang x–z) + ujung tegak di kedua sisi."""
    m = mat("ukur_" + warna, warna, emit=warna, strength=kuat)
    root = empty(nama, (0, 0, 0), parent)
    p0 = Vector(p0); p1 = Vector(p1)
    rod(nama + "_garis", tuple(p0), tuple(p1), tebal, m, parent=root, seg=8)
    for p in (p0, p1):
        rod(nama + "_ujung", tuple(p + Vector((0, 0, -ujung / 2))), tuple(p + Vector((0, 0, ujung / 2))), tebal, m, parent=root, seg=8)
    return root
