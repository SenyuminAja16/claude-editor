"""Set E — meja diorama penjelas, studio redup + lampu meja hangat (pola S007 set J). Satuan meter, permukaan meja z 0,75.

4b: dua maket lorong dilihat tegak dari atas. Maket 1 (x −0,33): pintu MEMBUKA KE DALAM — pion-pion kayu (kerumunan) maju ke pintu,
daun yang tadinya terbuka ke arah mereka terdorong MENUTUP rapat (klaim 4, 6, 16). Kamera lalu geser ke maket 2 (x +0,33): pintu
MEMBUKA KE LUAR — pion maju, daun mengayun keluar, pion lewat. Panah jingga di lantai = arah kerumunan.
5f (x 1,1): maket pintu potongan bening: figur menekan palang → batang di dalam daun menarik kait atas → daun mengayun keluar;
diulang sekali lebih cepat (klaim 10). Ilustrasi sederhana, bukan gambar paten.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
Z = 0.75
rr = random.Random(46)


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun_dunia():
    Langit("#1c140e", "#261a12", "#140e0a", 0.5)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (3.2, 1.5, 0.06), (0.4, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    box("dinding", (8, 0.1, 4), (0.3, 1.8, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0)
    for i in range(3): G(rod("pensil", (-0.95, -0.3 + i * 0.03, Z + 0.006), (-0.8, -0.36 + i * 0.05, Z + 0.006), 0.005, mat("pensil%d" % i, ("#e8b030", "#c8241f", "#2f6fa8")[i], rough=0.5)), 0.002)
    G(box("kertas_catatan", (0.21, 0.29, 0.002), (-0.75, 0.35, Z + 0.001), M_("kertas", "#efe8d8", rough=0.8), rot=(0, 0, 0.25), bevel=0), 0.001)
    sp = lampu("sorot", "SPOT", 90, "#ffd9a0", (0.2, -0.3, Z + 1.5)); arahkan(sp, (0.2, 0.1, Z)); sp.data.spot_size = 1.2; sp.data.spot_blend = 0.7
    sp2 = lampu("sorot_potong", "SPOT", 60, "#ffe2b0", (1.4, -0.6, Z + 0.9)); arahkan(sp2, (1.1, 0.1, Z + 0.15)); sp2.data.spot_size = 0.8; sp2.data.spot_blend = 0.6
    lampu("isi_studio", "AREA", 30, "#ffcf9a", (0.3, -1.6, 1.9), ukuran=2.0)
    lampu("pinggir", "AREA", 14, "#9ab0d8", (1.5, 0.9, Z + 0.6), ukuran=0.8)


def maket_lorong(nama, cx, keluar):
    """Lantai maket 0,5 × 0,42; dinding dengan lubang pintu di y = 0,1 (lorong y < 0,1, luar y > 0,1). Kembalikan engsel daun."""
    root = empty(nama, (cx, 0.0, Z))
    alas = mat_textured("alas_maket", "#c8a878", "#b89868", "wood", 6, rough=0.6)
    G(box(nama + "_alas", (0.5, 0.42, 0.012), (0, 0.0, 0.006), alas, parent=root, bevel=0.003), 0.002)
    dn = M_("dinding_maket", "#efe6d2", rough=0.7)
    for nm, sz, lc in ((nama + "_dkiri", (0.17, 0.016, 0.05), (-0.165, 0.1, 0.037)), (nama + "_dkanan", (0.17, 0.016, 0.05), (0.165, 0.1, 0.037)),
                       (nama + "_dsamping_k", (0.016, 0.3, 0.05), (-0.242, -0.05, 0.037)), (nama + "_dsamping_n", (0.016, 0.3, 0.05), (0.242, -0.05, 0.037))):
        G(box(nm, sz, lc, dn, parent=root, bevel=0.002), 0.0015)
    luar = M_("luar_maket", "#d8e8d0", rough=0.8)
    box(nama + "_luar", (0.48, 0.1, 0.002), (0, 0.155, 0.013), luar, parent=root, bevel=0)
    eng = empty(nama + "_engsel", (-0.08, 0.1, 0.012), root)
    G(box(nama + "_daun", (0.16, 0.01, 0.045), (0.08, 0, 0.0225), M_("daun_maket", "#8a5a32", rough=0.5), parent=eng, bevel=0.002), 0.0015)
    G(cyl(nama + "_engsel_titik", 0.006, 0.05, (0, 0, 0.025), M_("kuningan", "#c8a03a", metal=0.8, rough=0.3), parent=eng, seg=10), 0.001)
    ar = M_("panah_jingga", "#ff8a2a", rough=0.5)
    for k, (x, y) in enumerate(((-0.12, -0.15), (0.0, -0.17), (0.12, -0.15), (-0.06, -0.06), (0.06, -0.06))):
        a_ = empty(nama + "_panah", (x, y, 0.013), root)
        G(box(nama + "_panah_badan", (0.012, 0.05, 0.003), (0, 0, 0), ar, parent=a_, bevel=0), 0.001)
        me = bpy.data.meshes.new(nama + "_kepala"); me.from_pydata([(-0.022, 0.025, 0), (0.022, 0.025, 0), (0, 0.05, 0)], [], [(0, 1, 2)])
        o = link(bpy.data.objects.new(nama + "_kepala", me)); o.data.materials.append(ar); o.parent = a_; o.location = (0, 0, 0.002)
        a_.rotation_euler = (0, 0, math.atan2(-x, 0.1 - y) if k > 2 else 0.0)
    return root, eng


def pion(nama, loc, parent, warna):
    r, m = P.figur(nama, loc, warna=warna, s=0.55, parent=parent)
    return r


def bangun_4b():
    a, b, _ = RANGE["4b"]
    warna = ["#b88a5a", "#a87a4a", "#c89a6a", "#98704a", "#b8905a", "#a8845a", "#c0946a", "#9a7a50", "#b0885a"]
    # maket 1: membuka ke dalam → tertutup rapat
    r1, e1 = maket_lorong("maket_dalam", -0.33, keluar=False)
    e1.rotation_euler = (0, 0, math.radians(-65)); e1.keyframe_insert("rotation_euler", index=2, frame=1)
    e1.keyframe_insert("rotation_euler", index=2, frame=a + 6)
    e1.rotation_euler = (0, 0, math.radians(-40)); e1.keyframe_insert("rotation_euler", index=2, frame=a + 20)
    e1.rotation_euler = (0, 0, 0); e1.keyframe_insert("rotation_euler", index=2, frame=a + 34)
    for k in range(9):
        x0 = -0.15 + (k % 3) * 0.1 + rr.uniform(-0.015, 0.015); y0 = -0.19 + (k // 3) * 0.045
        p = pion(f"pion_d{k}", (x0, y0, 0.012), r1, warna[k])
        x1 = x0 * 0.45 + rr.uniform(-0.01, 0.01); y1 = 0.065 - (k // 3) * 0.022 - (0.0 if abs(x1) < 0.07 else 0.0)
        kunci(p, "location", [(a + 2, (x0, y0, 0.012)), (a + 34, (x1, min(y1, 0.07), 0.012)), (a + 40, (x1, min(y1, 0.07) - 0.003, 0.012))])
        for f in range(a + 40, b, 6):                                  # berdesakan: goyang kecil di tempat
            p.location = (x1 + rr.uniform(-0.003, 0.003), min(y1, 0.07) + rr.uniform(-0.003, 0.002), 0.012); p.keyframe_insert("location", frame=f)
    # maket 2: membuka ke luar → pion lewat
    r2, e2 = maket_lorong("maket_luar", 0.33, keluar=True)
    f2 = a + int((b - a) * 0.55)
    e2.rotation_euler = (0, 0, 0); e2.keyframe_insert("rotation_euler", index=2, frame=f2 + 4)
    e2.rotation_euler = (0, 0, math.radians(85)); e2.keyframe_insert("rotation_euler", index=2, frame=f2 + 16)
    for k in range(9):
        x0 = -0.15 + (k % 3) * 0.1 + rr.uniform(-0.015, 0.015); y0 = -0.19 + (k // 3) * 0.045
        p = pion(f"pion_l{k}", (x0, y0, 0.012), r2, warna[k])
        d = k * 3
        kunci(p, "location", [(f2 - 2, (x0, y0, 0.012)), (f2 + 14 + d, (0.0 + rr.uniform(-0.02, 0.02), 0.05, 0.012)),
                              (f2 + 26 + d, (rr.uniform(-0.1, 0.1), 0.15 + rr.uniform(-0.01, 0.02), 0.012))])


def bangun_5f():
    a, b, _ = RANGE["5f"]
    root = empty("maket_potong", (1.1, 0.1, Z))
    alas = mat_textured("alas_maket2", "#c8a878", "#b89868", "wood", 6, rough=0.6)
    G(box("potong_alas", (0.5, 0.3, 0.015), (0, 0, 0.0075), alas, parent=root, bevel=0.003), 0.002)
    kus = M_("kusen_maket", "#5a3a22", rough=0.5)
    for nm, sz, lc in (("kusen_k", (0.02, 0.03, 0.4), (-0.11, 0, 0.215)), ("kusen_n", (0.02, 0.03, 0.4), (0.11, 0, 0.215)),
                       ("kusen_a", (0.24, 0.03, 0.02), (0, 0, 0.405))):
        G(box("potong_" + nm, sz, lc, kus, parent=root, bevel=0.002), 0.0015)
    G(box("potong_penahan", (0.03, 0.035, 0.012), (0.06, 0, 0.39), M_("logam_penahan", "#7a7e82", metal=0.7, rough=0.3), parent=root, bevel=0.002), 0.001)
    eng = empty("potong_engsel", (-0.1, 0, 0.016), root)
    bening = mat_alpha("daun_bening", "#cfe6ff", 0.22, rough=0.1)
    G(box("potong_daun", (0.2, 0.014, 0.38), (0.1, 0, 0.19), bening, parent=eng, bevel=0.002), 0.0015)
    G(box("potong_tepi", (0.2, 0.016, 0.006), (0.1, 0, 0.382), M_("tepi_daun", "#3a5a7a", rough=0.4), parent=eng, bevel=0), 0.001)
    perak = M_("palang_perak", "#c9ced2", metal=0.9, rough=0.22)
    pv = empty("potong_palang_pv", (0, 0, 0), eng)
    G(box("potong_palang", (0.15, 0.012, 0.016), (0.1, -0.02, 0.17), perak, parent=pv, bevel=0.003), 0.001)
    for x in (0.03, 0.17): G(box("potong_dudukan", (0.014, 0.02, 0.022), (x, -0.012, 0.17), perak, parent=eng, bevel=0.002), 0.001)
    jg = M_("batang_jingga", "#ff8a2a", rough=0.4, emit="#ff8a2a", strength=0.6)
    bt = empty("potong_batang_pv", (0, 0, 0), eng)
    G(box("potong_batang", (0.008, 0.006, 0.2), (0.16, 0, 0.28), jg, parent=bt, bevel=0.001), 0.0008)
    G(box("potong_kait", (0.02, 0.01, 0.012), (0.16, 0, 0.385), jg, parent=bt, bevel=0.001), 0.0008)
    G(box("potong_tuas", (0.03, 0.006, 0.006), (0.15, 0, 0.175), jg, rot=(0, 0.6, 0), parent=bt, bevel=0.0005), 0.0006)
    fg, _ = P.figur("figur_dorong", (-0.2, -0.16, 0.015), warna="#b88a5a", s=0.9, parent=root)
    G(rod("figur_lengan", (0, 0, 0.08), (0.12, 0.09, 0.15), 0.007, M_("figur_lengan", "#b88a5a", rough=0.6), parent=fg), 0.001)

    def siklus(f, cepat=1.0):
        d = lambda n: int(n / cepat)
        kunci(fg, "location", [(f, (-0.2, -0.16, 0.015)), (f + d(10), (-0.2, -0.105, 0.015))])
        kunci(pv, "location", [(f + d(9), (0, 0, 0)), (f + d(12), (0, 0.008, 0))])
        kunci(bt, "location", [(f + d(11), (0, 0, 0)), (f + d(15), (0, 0, 0.02))])
        kunci(eng, "rotation_euler", [(f + d(16), (0, 0, 0)), (f + d(34), (0, 0, math.radians(70)))])
        kunci(fg, "location", [(f + d(16), (-0.2, -0.105, 0.015)), (f + d(34), (-0.02, 0.06, 0.015))])
        return f + d(34)

    e = siklus(a + 4)
    # kembali ke awal (seketika di antara siklus, saat kamera sedikit bergeser)
    r0 = e + 10
    kunci(eng, "rotation_euler", [(r0, (0, 0, math.radians(70))), (r0 + 1, (0, 0, 0))], interp="CONSTANT")
    kunci(bt, "location", [(r0, (0, 0, 0.02)), (r0 + 1, (0, 0, 0))], interp="CONSTANT")
    kunci(pv, "location", [(r0, (0, 0.008, 0)), (r0 + 1, (0, 0, 0))], interp="CONSTANT")
    kunci(fg, "location", [(r0, (-0.02, 0.06, 0.015)), (r0 + 1, (-0.2, -0.16, 0.015))], interp="CONSTANT")
    siklus(r0 + 4, cepat=1.6)


def bangun_kamera():
    a, b, _ = RANGE["4b"]
    cam("4b", (-0.33, -0.02, Z + 0.95), (-0.33, 0.0, Z), 40, keys_loc=[(0.45, (-0.33, -0.02, Z + 0.95)), (0.62, (0.33, -0.02, Z + 0.95))],
        keys_tgt=[(0.45, (-0.33, 0.0, Z)), (0.62, (0.33, 0.0, Z))], goyang=0.0006)
    cam("5f", (1.1 + 0.28, -0.8, Z + 0.32), (1.02, 0.0, Z + 0.18), 36, goyang=0.0008)


def bangun():
    bangun_dunia(); bangun_4b(); bangun_5f(); bangun_kamera()
