"""Set B — pesisir Aceh, pagi 26 Desember 2004 (2a) dan pantai yang sama sesudahnya, kosong (3d). Satuan meter.

Laut di +Y (garis pantai y 6). Kampung nelayan GENERIK (bukan tempat nyata): perahu kayu di pasir, jaring dijemur, rumah panggung,
pohon kelapa, kubah masjid kecil di kejauhan, ayam, sepeda, asap dapur tipis.
2a: pagi hangat keemasan, tenang, tanpa tanda bahaya; kamera lebar → sedang, dorong pelan.
3d: sudut lain ke arah laut, langit mendung pucat: sandal dan satu perahu terbalik di pasir, laut sudah tenang. TANPA orang, tanpa
puing, tanpa gelombang (storyboard.md "Aturan khusus").
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import alam as A

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.5)
OBJ = {}


def masjid(loc, s=1.0):
    root = empty("masjid", loc); root.scale = (s,) * 3
    pt = mat("masjid_dinding", "#f2ead6", rough=0.7)
    G(box("masjid_badan", (7, 7, 4.2), (0, 0, 2.1), pt, parent=root, bevel=0.05), 0.03)
    G(cyl("masjid_leher", 2.1, 1.0, (0, 0, 4.7), pt, parent=root, seg=24), 0.03)
    G(sphere("masjid_kubah", 2.3, (0, 0, 5.2), mat("kubah", "#3f7a5a", rough=0.4, metal=0.2), scale=(1, 1, 1.05), seg=28, parent=root, cut=lambda v: v.z < -0.1), 0.03)
    G(cyl("masjid_pucuk", 0.08, 1.3, (0, 0, 8.1), mat("pucuk", "#d8b13a", rough=0.3, metal=0.8), parent=root, seg=8), 0.02)
    G(cyl("menara", 0.6, 9.0, (5.2, 0, 4.5), pt, parent=root, seg=16), 0.03)
    G(cyl("menara_atap", 0.75, 1.4, (5.2, 0, 9.7), mat("kubah", "#3f7a5a", rough=0.4, metal=0.2), r2=0.05, parent=root, seg=16), 0.03)
    for x in (-2, 0, 2): box("masjid_pintu", (1.0, 0.05, 2.2), (x, -3.52, 1.3), mat("masjid_pintu", "#5a4630", rough=0.6), parent=root, bevel=0.2)
    return root


def ayam(nama, loc, rotz=0.0, warna="#b85a2a"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = mat("ayam_" + warna, warna, rough=0.8)
    G(sphere(nama + "_bdn", 0.11, (0, 0, 0.17), m, scale=(1.3, 0.9, 1.0), seg=12, parent=root), 0.006)
    kp = empty(nama + "_kpl", (0.12, 0, 0.28), root)
    G(sphere(nama + "_kepala", 0.055, (0, 0, 0), m, seg=10, parent=kp), 0.005)
    cyl(nama + "_paruh", 0.018, 0.045, (0.06, 0, 0), mat("paruh", "#e8b030", rough=0.5), rot=(0, math.pi / 2, 0), r2=0.002, parent=kp, seg=8, bevel=0)
    sphere(nama + "_jengger", 0.022, (0.0, 0, 0.055), mat("jengger", "#c8241f", rough=0.5), scale=(1.4, 0.5, 1), seg=8, parent=kp)
    G(box(nama + "_ekor", (0.1, 0.02, 0.12), (-0.15, 0, 0.26), m, rot=(0, -0.5, 0), parent=root, bevel=0.008), 0.005)
    for y in (-0.03, 0.03): rod(nama + "_kaki", (0, y, 0.09), (0.01, y, 0), 0.006, mat("paruh", "#e8b030", rough=0.5), parent=root)
    return root, kp


def sepeda(loc, rotz=0.0):
    root = empty("sepeda", loc); root.rotation_euler = (0.12, 0, rotz)
    hit = mat("ban", "#1e1e20", rough=0.7); rk = mat("rangka_sepeda", "#2f6f8a", rough=0.4, metal=0.4)
    for x in (-0.5, 0.5): G(torus("sepeda_roda", 0.3, 0.02, (x, 0, 0.32), hit, rot=(math.pi / 2, 0, 0), parent=root), 0.006)
    for a, b in (((-0.5, 0, 0.32), (-0.15, 0, 0.75)), ((-0.15, 0, 0.75), (0.35, 0, 0.75)), ((0.35, 0, 0.75), (0.5, 0, 0.32)), ((-0.15, 0, 0.75), (0.0, 0, 0.32)),
                 ((0.0, 0, 0.32), (-0.5, 0, 0.32)), ((0.35, 0, 0.75), (0.32, 0, 0.98)), ((-0.15, 0, 0.75), (-0.18, 0, 0.9))):
        G(rod("sepeda_rangka", a, b, 0.016, rk, parent=root), 0.005)
    G(rod("sepeda_setang", (0.32, -0.22, 0.98), (0.32, 0.22, 0.98), 0.014, hit, parent=root), 0.005)
    G(box("sepeda_sadel", (0.2, 0.1, 0.04), (-0.19, 0, 0.92), hit, parent=root, bevel=0.01), 0.005)
    return root


def jemuran_jaring(loc, rotz=0.0, panjang=4.0):
    root = empty("jaring", loc); root.rotation_euler = (0, 0, rotz)
    bb = mat_textured("bambu", "#c9b46a", "#a8944e", "wood", 8, rough=0.6)
    for x in (-panjang / 2, 0, panjang / 2): G(cyl("jaring_tiang", 0.035, 1.9, (x, 0, 0.95), bb, parent=root, seg=8), 0.008)
    G(rod("jaring_palang", (-panjang / 2, 0, 1.85), (panjang / 2, 0, 1.85), 0.03, bb, parent=root), 0.008)
    jm = mat_alpha("jaring", "#3f7f8a", 0.55, rough=0.9)
    for i in range(2):
        b = box("jaring_kain", (panjang / 2 - 0.15, 0.02, 1.25), (-panjang / 4 + i * panjang / 2, 0.0, 1.2), jm, parent=root, bevel=0)
        ayun(b, "rotation_euler", (0.05, 0.0, 0.0), 80 + i * 20, fase=i, langkah=8)
    pl = mat("pelampung_jaring", "#e8572a", rough=0.5)
    for i in range(9): sphere("jaring_pelampung", 0.05, (-panjang / 2 + 0.25 + i * panjang / 9, -0.02, 1.8), pl, seg=8, parent=root)
    return root


def asap_dapur(pusat, f0, f1):
    m = mat_alpha("asap_dapur", "#e8e2d8", 0.35, rough=1.0); r = random.Random(3)
    for i in range(10):
        s = sphere(f"asap{i}", 0.3, tuple(pusat), m, seg=10)
        t0 = f0 - 60 + i * 20
        f = t0
        while f < f1:
            dx = r.uniform(0.3, 0.8)
            P.gerak(s, [(f, tuple(pusat)), (f + 199, (pusat[0] + dx, pusat[1], pusat[2] + 3.4))], interp="LINEAR")
            P.gerak(s, [(f, (0.3,) * 3), (f + 199, (1.6,) * 3)], "scale", interp="LINEAR")
            f += 200


def sandal(nama, loc, rotz, warna="#3a7fc8"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    G(sphere(nama + "_alas", 0.5, (0, 0, 0.012), mat("sandal_" + warna, warna, rough=0.7), scale=(0.26, 0.1, 0.025), seg=14, parent=root), 0.004)
    tl = mat("tali_sandal", "#f2efe6", rough=0.6)
    rod(nama + "_tali1", (0.07, 0, 0.02), (-0.01, 0.04, 0.035), 0.006, tl, parent=root); rod(nama + "_tali2", (0.07, 0, 0.02), (-0.01, -0.04, 0.035), 0.006, tl, parent=root)
    return root


def bangun():
    pagi, mendung = ("#f6dcae", "#f2c890", "#8fb8dc", 1.3), ("#c9ced2", "#b4bcc4", "#98a4b0", 1.0)
    L = Langit(*pagi); L.atur({"2a": pagi, "3d": mendung})
    sun = matahari("matahari", 4.6, "#ffd9a0", (0, 0, 0), sudut=0.08)
    sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((0.75, 0.35, -0.42)).to_track_quat("-Z", "Y")     # pagi: rendah dari −X (timur di cerita)
    per_shot(sun.data, "energy", {"2a": 4.6, "3d": 1.8}); per_shot(sun.data, "color", {"2a": lin("#ffd9a0"), "3d": lin("#dfe6ee")})
    isi = matahari("isi", 1.2, "#cfe0ff", (0, 0, 0), sudut=0.6); isi.data.use_shadow = False
    isi.rotation_mode = "QUATERNION"; isi.rotation_quaternion = Vector((-0.4, -0.5, -0.76)).to_track_quat("-Z", "Y")
    per_shot(isi.data, "energy", {"2a": 1.2, "3d": 2.6})
    A.pasir(-30, 6.0); A.laut(6.0, warna="#3a8fae", dangkal="#7cc4cc", seed=4)
    box("tanah", (160, 60, 0.3), (0, -45, -0.12), mat_textured("rumput", "#7fa85a", "#6a964c", "cloth", 1.5, rough=0.95), bevel=0)
    A.gundukan(5, (-10, 10, -4, 5), n=24)
    # kampung (kiri = −X), perahu di pasir (tengah–kanan), masjid jauh
    A.rumah_panggung("rumah1", (-5.2, 1.0, 0), rotz=0.5, warna="#b98a56")
    A.rumah_panggung("rumah2", (-7.5, -4.5, 0), rotz=0.3, warna="#a87a4a", atap="#6a5a4a")
    A.rumah_panggung("rumah3", (-10.5, 2.6, 0), rotz=0.7, warna="#c49a66", s=0.95)
    A.rumah_panggung("rumah4", (-13, -3, 0), rotz=0.4, warna="#b98a56", atap="#6a5a4a")
    masjid((-20, 16, 0), 1.0)
    for i, (x, y, h, mx, my) in enumerate(((-2.6, 3.3, 6.4, 0.5, 0.3), (-8.2, 4.6, 5.6, 0.3, 0.4), (-12.5, 6.5, 6.0, -0.3, 0.3), (2.8, -2.6, 6.2, -0.4, 0.2),
                                           (-16, 9, 5.8, 0.3, 0.2), (-3.8, -3.6, 5.4, 0.3, -0.2), (6.5, 0.5, 6.0, 0.4, 0.3))):
        A.kelapa(f"kelapa{i}", (x, y, 0), h, (mx, my), seed=i + 11)
    for i, (x, y) in enumerate(((-3.4, 2.2), (-9.3, 0.6), (-6.4, -1.6), (4.2, -3.2), (-14, 4.5))): A.semak(f"semak{i}", (x, y, 0), seed=i + 3)
    normal = [A.perahu("perahu1", (1.0, 3.6, 0.06), rotz=1.25, warna="#2f6fa8"), A.perahu("perahu2", (3.6, 4.2, 0.06), rotz=1.05, warna="#c8573a", panjang=3.8),
              A.perahu("perahu3", (-1.6, 4.9, 0.06), rotz=1.4, warna="#3f8f6a", panjang=4.6)]
    pagi_saja = normal + [jemuran_jaring((-2.6, -1.9, 0), rotz=0.5, panjang=3.0), sepeda((-3.3, 0.2, 0), rotz=0.9)]
    a, b, _ = RANGE["2a"]
    for i, (x, y, rz, w) in enumerate(((-1.2, 0.2, 0.3, "#b85a2a"), (-0.5, -0.5, 2.0, "#e8e0d0"), (-2.1, -0.9, 1.1, "#3a2a22"))):
        ay, kp = ayam(f"ayam{i}", (x, y, 0), rz, w); pagi_saja.append(ay)
        d = Vector((math.cos(rz), math.sin(rz), 0))
        P.gerak(ay, [(a, (x, y, 0)), (a + 60 + i * 9, (x, y, 0)), (a + 100 + i * 9, tuple(Vector((x, y, 0)) + d * 0.5)), (b, tuple(Vector((x, y, 0)) + d * 0.6))])
        P.gerak(kp, [(f, (0, 0.9 if (f // 9 + i) % 3 == 0 else 0.0, 0)) for f in range(a, b, 9)], "rotation_euler")      # mematuk
    asap_dapur((-6.1, -4.4, 4.2), a, b)
    for i in range(10): pagi_saja.append(bpy.data.objects[f"asap{i}"])
    # tumpukan jala & keranjang ikan dekat perahu
    kr = mat_textured("keranjang", "#b8944e", "#967636", "cloth", 9, rough=0.9)
    for i, (x, y) in enumerate(((2.3, 2.4), (2.75, 2.2), (-0.3, 3.1))):
        o = G(cyl("keranjang_ikan", 0.26, 0.3, (x, y, 0.15), kr, r2=0.3, seg=14), 0.008); pagi_saja.append(o)
    for o in pagi_saja: U.tampak_shot(o, ["2a"])
    # 3d: perahu terbalik + sandal, hanya di shot 3d
    sesudah = [A.perahu("perahu_balik", (1.6, 3.4, 0.0), rotz=0.5, warna="#2f6fa8", terbalik=True),
               sandal("sandal1", (-0.35, 1.5, 0), 0.6), sandal("sandal2", (0.25, 2.3, 0), -1.2), sandal("sandal3", (-1.3, 3.4, 0), 2.4, "#c8573a")]
    for o in sesudah: U.tampak_shot(o, ["3d"])
    for i, (x, y, s) in enumerate(((-30, 120, 3.0), (30, 150, 3.4), (-70, 90, 2.4), (70, 100, 2.6))):
        aw = A.awan(f"awan{i}", (x, y, 24 + i * 4), s, seed=i, warna="#ffffff"); U.tampak_shot(aw, ["2a"])
    for i, (x, y, s) in enumerate(((-40, 190, 5.0), (35, 210, 5.5), (0, 240, 6.0), (-95, 220, 5.0), (95, 180, 4.5))):
        aw = A.awan(f"mendung{i}", (x, y, 46 + i * 5), s, seed=i + 9, warna="#aab2ba"); U.tampak_shot(aw, ["3d"])
    # 2a: lebar → sedang, 28 mm, dorong pelan menyusuri pantai ke arah kampung & masjid
    cam("2a", (7.5, -3.2, 1.9), (-3.5, 3.6, 1.7), 28, keys_loc=[(1.0, (4.6, -1.4, 1.7))], keys_tgt=[(1.0, (-4.5, 3.8, 1.8))])
    # 3d: sedang, 35 mm, diam, ke arah laut
    cam("3d", (-1.0, -0.5, 0.95), (0.7, 3.6, 0.3), 35, keys_loc=[(1.0, (-0.85, -0.1, 0.9))], goyang=0.0015)
