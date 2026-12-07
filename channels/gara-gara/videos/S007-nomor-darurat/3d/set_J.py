"""Set J — globe di meja diorama, studio redup + lampu meja hangat (pola S006 set C). Satuan meter, permukaan meja z 0,75.
2a Indonesia → London, titik London menyala · 7a label kertas 999 berdiri di Inggris, lalu Malaysia & Singapura ·
7b Eropa: label 112 muncul di banyak negara (tuk-tuk-tuk). Label = pelat kertas di atas paku, menghadap luar, atas = utara.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.1)
OBJ = {}
Z = 0.75
rr = random.Random(24)


def grup(nama):
    return empty("grp_" + nama, (0, 0, 0))


def bangun_dunia():
    Langit("#1c140e", "#261a12", "#140e0a", 0.5)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (2.9, 1.5, 0.06), (0.1, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    for sx in (-1.25, 1.45):
        for sy in (-0.55, 0.75): G(box("kaki_meja", (0.08, 0.08, Z - 0.06), (sx, sy, (Z - 0.06) / 2), kayu, bevel=0.01), 0.005)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    lt = grup("studio_latar")                                                       # disembunyikan di 4b & 7a (kedalaman ke gelap)
    box("dinding", (8, 0.1, 4), (0.3, 1.8, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0, parent=lt)
    rk = mat_textured("rak_studio", "#4a3424", "#3c2a1c", "wood", 3, rough=0.6)
    r = random.Random(21)
    for z in (1.1, 1.55):
        G(box("rak_dinding", (2.2, 0.25, 0.03), (0.2, 1.65, z), rk, bevel=0.005, parent=lt), 0.005)
        x = -0.85
        while x < 1.25:
            w = r.uniform(0.04, 0.07); hgt = r.uniform(0.22, 0.32)
            box("buku_studio", (w, 0.18, hgt), (x + w / 2, 1.65, z + 0.015 + hgt / 2),
                mat(f"buku_s{int(x * 100) % 5}", r.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#4a2a4a")), rough=0.7), bevel=0.003, parent=lt)
            x += w + 0.008
    lm = empty("lampu_meja", (-1.5, 0.95, Z), lt)
    hit = mat("lampu_meja_logam", "#2a2a2e", rough=0.35, metal=0.6)
    G(cyl("lm_alas", 0.09, 0.025, (0, 0, 0.012), hit, parent=lm), 0.004)
    G(rod("lm_lengan1", (0, 0, 0.02), (0.08, -0.05, 0.42), 0.012, hit, parent=lm), 0.004)
    G(rod("lm_lengan2", (0.08, -0.05, 0.42), (0.32, -0.22, 0.48), 0.012, hit, parent=lm), 0.004)
    G(cyl("lm_tudung", 0.1, 0.13, (0.36, -0.25, 0.44), mat("lm_tudung", "#2f4a3a", rough=0.4, metal=0.3, emit="#ffd9a0", strength=0.6),
          r2=0.04, rot=(0.5, -0.5, 0), parent=lm, seg=24), 0.004)
    G(torus("kaca_pembesar", 0.05, 0.006, (-1.0, -0.38, Z + 0.008), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), parent=lt), 0.003)
    G(rod("kaca_gagang", (-0.95, -0.38, Z + 0.008), (-0.83, -0.42, Z + 0.008), 0.008, mat("kayu_gagang", "#5a3a22", rough=0.5), parent=lt), 0.003)
    for i in range(3): G(rod("pensil", (1.32, -0.3 + i * 0.03, Z + 0.006), (1.47, -0.36 + i * 0.05, Z + 0.006), 0.005, mat("pensil%d" % i, ("#e8b030", "#c8241f", "#2f6fa8")[i], rough=0.5), parent=lt), 0.002)
    
    # cahaya
    sp = lampu("sorot", "SPOT", 70, "#ffd9a0", (0.1, -0.35, Z + 1.4)); arahkan(sp, (0.1, 0.1, Z)); sp.data.spot_size = 1.15; sp.data.spot_blend = 0.7
    sg = lampu("sorot_globe", "SPOT", 0, "#ffe2b0", (0.75, -0.6, Z + 1.05)); arahkan(sg, (0.1, 0.15, Z + 0.36)); sg.data.spot_size = 0.7; sg.data.spot_blend = 0.6
    sg.data.energy = 55
    isi = lampu("isi_studio", "AREA", 26, "#ffcf9a", (0.3, -1.6, 1.9), ukuran=2.0)
    lampu("pinggir", "AREA", 14, "#9ab0d8", (1.5, 0.9, Z + 0.6), ukuran=0.8)



# ---------------------------------------------------------------- globe
R = 0.2


def lat_lon(lat, lon, r=R + 0.002):
    la, lo = math.radians(lat), math.radians(lon)
    return Vector((r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la)))


def hadap(lon): return math.radians(-90 - lon)                                   # bujur lon menghadap kamera (−Y)


def label(nama, gambar, lat, lon, w, parent, f, tinggi=0.022):
    """Label kertas di atas paku, tegak lurus permukaan (menghadap luar), atas = utara; muncul (pop) di f + menyala."""
    n = lat_lon(lat, lon).normalized(); utara = Vector((0, 0, 1))
    Y = (utara - n * utara.dot(n)).normalized(); X = Y.cross(n)
    root = empty("lbl_" + nama, tuple(lat_lon(lat, lon, R + 0.001)), parent)
    root.rotation_mode = "QUATERNION"; root.rotation_quaternion = Matrix((X, Y, n)).transposed().to_quaternion()
    rod(nama + "_paku", (0, 0, 0), (0, 0, tinggi), 0.0014, mat("pin_besi", "#cccccc", metal=1.0, rough=0.2), parent=root, seg=6)
    im = bpy.data.images.load(tekstur(gambar), check_existing=True); h = w * im.size[1] / im.size[0]
    m = mat_gambar("lbl_" + gambar, tekstur(gambar), emit=0.0, rough=0.8)
    em = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    bidang(nama + "_muka", w, h, (0, 0, tinggi + 0.001), m, rot=(-math.pi / 2, 0, 0), parent=root)
    G(box(nama + "_alas", (w + 0.003, h + 0.003, 0.0015), (0, 0, tinggi), mat("karton", "#d8cdb0", rough=0.8), parent=root, bevel=0), 0.001)
    P.gerak(root, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 4, (1.3,) * 3), (f + 8, (0.95,) * 3), (f + 11, (1,) * 3)], "scale")
    return root, em


def bangun_globe():
    g = grup("globe")
    GL = Vector((0.1, 0.15, Z))
    emas = mat("emas_globe", "#c8a03a", rough=0.3, metal=0.9)
    G(cyl("alas_globe", 0.1, 0.03, tuple(GL + Vector((0, 0, 0.015))), emas, parent=g), 0.003)
    G(cyl("tiang_globe", 0.014, 0.13, tuple(GL + Vector((0, 0, 0.09))), emas, parent=g), 0.003)
    poros = empty("poros", tuple(GL + Vector((0, 0, 0.36))), g); poros.rotation_euler = (0, math.radians(20), 0)
    G(torus("meridian", R + 0.012, 0.006, (0, 0, 0), emas, rot=(math.pi / 2, 0, 0), parent=poros), 0.002)
    bola = empty("bola", (0, 0, 0), poros)
    m = bpy.data.materials.new("globe"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    b_ = N["Principled BSDF"]; b_.inputs["Roughness"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); nv = N.new("ShaderNodeVectorMath"); nv.operation = "NORMALIZE"; L.new(tc.outputs["Object"], nv.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(nv.outputs[0], sp.inputs[0])
    at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"; L.new(sp.outputs["Y"], at.inputs[0]); L.new(sp.outputs["X"], at.inputs[1])
    u = N.new("ShaderNodeMath"); u.operation = "MULTIPLY_ADD"; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = 0.5; L.new(at.outputs[0], u.inputs[0])
    asn = N.new("ShaderNodeMath"); asn.operation = "ARCSINE"; L.new(sp.outputs["Z"], asn.inputs[0])
    v = N.new("ShaderNodeMath"); v.operation = "MULTIPLY_ADD"; v.inputs[1].default_value = 1 / math.pi; v.inputs[2].default_value = 0.5; L.new(asn.outputs[0], v.inputs[0])
    cb = N.new("ShaderNodeCombineXYZ"); L.new(u.outputs[0], cb.inputs["X"]); L.new(v.outputs[0], cb.inputs["Y"])
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tekstur("dunia.png"), check_existing=True); t.extension = "EXTEND"
    L.new(cb.outputs[0], t.inputs["Vector"]); L.new(t.outputs["Color"], b_.inputs["Base Color"])
    G(sphere("globe", R, (0, 0, 0), m, seg=64, parent=bola), 0.003)
    # 2a: Indonesia → London; titik London menyala
    a, b, _ = RANGE["2a"]; fl = K("2a", "London")
    P.gerak(bola, [(a, (0, 0, hadap(118))), (fl, (0, 0, hadap(2))), (b, (0, 0, hadap(0)))], "rotation_euler")
    ml = mat("titik_london", "#fff2c0", rough=0.3, emit="#ffd27a", strength=0.0)
    tampak_shot(sphere("titik_london", 0.007, tuple(lat_lon(51.5, -0.1)), ml, seg=12, parent=bola), ["2a", "7a"])
    P.redup(ml.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], [(1, 0.0), (fl - 2, 0.0), (fl + 6, 8.0)])
    # 7a: label 999 di Inggris (sudah berdiri), globe berputar ke Asia Tenggara: Malaysia, Singapura
    a, b, _ = RANGE["7a"]; fm, fs = K("7a", "Malaysia"), K("7a", "Singapura")
    P.gerak(bola, [(a, (0, 0, hadap(-2))), (a + 10, (0, 0, hadap(-2))), (fm - 2, (0, 0, hadap(106))), (b, (0, 0, hadap(109)))], "rotation_euler")
    l_uk, em_uk = label("uk999", "label_999.png", 54.0, -2.0, 0.05, bola, 2)               # sudah berdiri sejak awal 7a
    l_my, em_my = label("my999", "label_999.png", 5.0, 116.5, 0.042, bola, fm)          # Malaysia (Sarawak) — terpisah dari label Singapura
    l_sg, em_sg = label("sg999", "label_999.png", 1.3, 103.8, 0.042, bola, fs, tinggi=0.03)
    for em, f in ((em_uk, a), (em_my, fm), (em_sg, fs)):
        P.redup(em, [(1, 0.0), (f, 0.0), (f + 4, 1.6), (f + 14, 0.5)])
    # 7b: Eropa — label 112 muncul berurutan di banyak negara
    a, b, _ = RANGE["7b"]; fe = K("7b", "Eropa")
    P.gerak(bola, [(a, (0, 0, hadap(60))), (fe + 10, (0, 0, hadap(12))), (b, (0, 0, hadap(10)))], "rotation_euler")
    kota = [(47.5, 2.3), (40.0, -4.0), (42.0, 12.8), (52.5, 21.0), (62.0, 15.0), (38.0, 23.5)]
    f0 = K("7b", "satu-satu-dua")
    for i, (la, lo) in enumerate(kota):
        f = f0 - 6 + i * 4
        root, em = label(f"eu{i}", "label_112.png", la, lo, 0.03, bola, f, tinggi=0.018)
        P.redup(em, [(1, 0.0), (f, 0.0), (f + 4, 1.6), (f + 14, 0.6)])
        tampak_shot(root, ["7b"])
    for r_ in (l_uk, l_my, l_sg): tampak_shot(r_, ["7a"])
    OBJ["globe"] = GL + Vector((0, 0, 0.36))


def bangun_kamera():
    gl = OBJ["globe"]
    cam("2a", tuple(gl + Vector((-0.3, -0.92, 0.36))), tuple(gl + Vector((0, 0, 0.02))), 40,
        keys_loc=[(1.0, tuple(gl + Vector((0.12, -0.9, 0.3))))], dof=(bpy.data.objects["poros"], 4.0), goyang=0.0012)
    a, b, _ = RANGE["7a"]; um = (K("7a", "Malaysia") - a) / (b - a)
    cam("7a", tuple(gl + Vector((0.05, -0.5, 0.6))), tuple(gl + Vector((0, -0.08, 0.14))), 45,
        keys_loc=[(0.08, tuple(gl + Vector((0.06, -0.52, 0.58)))), (min(0.9, um + 0.06), tuple(gl + Vector((0.1, -0.78, 0.12)))), (1.0, tuple(gl + Vector((0.08, -0.74, 0.1))))],
        keys_tgt=[(0.08, tuple(gl + Vector((0, -0.08, 0.14)))), (min(0.9, um + 0.06), tuple(gl + Vector((0, 0, 0.0)))), (1.0, tuple(gl + Vector((0, 0, 0.0))))],
        dof=(bpy.data.objects["poros"], 5.6), goyang=0.0012)
    cam("7b", tuple(gl + Vector((0.28, -0.5, 0.58))), tuple(gl + Vector((0.0, -0.1, 0.13))), 50,
        keys_loc=[(1.0, tuple(gl + Vector((0.24, -0.5, 0.56))))], dof=(bpy.data.objects["poros"], 5.6), goyang=0.0008)


def bangun():
    bangun_dunia(); bangun_globe(); bangun_kamera()
