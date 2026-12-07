"""Set D — jalan kampung di Kendal, sore November 2018 (7c). Satuan meter. Kampung GENERIK, bukan rekonstruksi tempat nyata.

Jalan aspal retak membujur ke +Y; rumah bergenteng di kiri-kanan dengan pagar tanaman, tiang listrik + kabel, warung kecil di kanan (y 22).
7c: dari ujung jalan, lebar 24 mm, diam: kerumunan 9 warga berkumpul di depan warung (tidak jelas apa yang dikerumuni), dua orang lagi
berjalan mendekat; kamera tetap jauh lalu dipotong. TANPA kekerasan yang terlihat (storyboard.md "Aturan khusus").
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
from tokoh import lihat, pose

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.4)
OBJ = {}
rr = random.Random(77)
KERUMUN = Vector((0.6, 22.0, 0))


def rumah(nama, loc, rotz, w=6.0, d=6.0, h=3.0, cat="#e8dcc0", pintu="#5a3a22"):
    """Rumah tembok bergenteng (atap pelana terakota), teras kecil, jendela berkusen. Depan = −Y lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    pl = mat_textured("tembok_" + cat, cat, cat, "cloth", 3, rough=0.9)
    G(box(nama + "_badan", (w, d, h), (0, 0, h / 2), pl, parent=root, bevel=0.03), 0.014)
    gt = mat_textured("genteng", "#b5532e", "#9a4426", "cloth", 10, rough=0.85)
    for sg in (-1, 1):
        G(box(nama + "_atap", (w + 0.6, d / 2 + 0.7, 0.12), (0, sg * (d / 4 + 0.15), h + 0.95), gt, rot=(sg * 0.55, 0, 0), parent=root, bevel=0.02), 0.016)
    me = bpy.data.meshes.new(nama + "_segitiga")
    me.from_pydata([(-w / 2, -d / 2, h), (-w / 2, d / 2, h), (-w / 2, 0, h + 1.7), (w / 2, -d / 2, h), (w / 2, d / 2, h), (w / 2, 0, h + 1.7)], [],
                   [(0, 1, 2), (3, 5, 4), (0, 3, 4, 1)])
    ob = link(bpy.data.objects.new(nama + "_segitiga", me)); ob.parent = root; ob.data.materials.append(pl)
    km = mat("kusen_" + pintu, pintu, rough=0.5)
    G(box(nama + "_pintu", (0.9, 0.06, 2.0), (-w * 0.18, -d / 2 - 0.02, 1.0), km, parent=root, bevel=0.01), 0.008)
    for x in (w * 0.12, w * 0.32):
        G(box(nama + "_jendela", (0.8, 0.06, 1.0), (x, -d / 2 - 0.02, 1.6), mat("kaca_gelap", "#3a4650", rough=0.25), parent=root, bevel=0.01), 0.008)
        box(nama + "_kusen", (0.9, 0.04, 1.1), (x, -d / 2 - 0.005, 1.6), km, parent=root, bevel=0.005)
    G(box(nama + "_teras", (w * 0.7, 1.4, 0.2), (0, -d / 2 - 0.7, 0.1), mat("teras_ubin", "#b8b0a0", rough=0.6), parent=root, bevel=0.01), 0.01)
    return root


def pagar_tanaman(nama, p0, p1):
    hj = (mat("perdu1", "#4a8a3a", rough=0.85), mat("perdu2", "#5d9c48", rough=0.85))
    p0, p1 = Vector(p0), Vector(p1); n = int((p1 - p0).length / 0.55)
    for i in range(n + 1):
        p = p0.lerp(p1, i / max(n, 1))
        G(sphere(f"{nama}{i}", rr.uniform(0.38, 0.5), (p.x, p.y, 0.45), hj[i % 2], scale=(1, 1, 0.95), seg=10), 0.008)


def warung(loc, rotz):
    root = empty("warung", loc); root.rotation_euler = (0, 0, rotz)
    ky = mat_textured("kayu_warung", "#9a6e44", "#7e5634", "wood", 4, rough=0.7)
    G(box("warung_badan", (3.2, 2.4, 2.4), (0, 0.6, 1.2), mat_textured("papan_warung", "#5f8a9a", "#4e7888", "wood", 3, rough=0.8), parent=root, bevel=0.02), 0.012)
    G(box("warung_atap", (3.8, 3.2, 0.1), (0, 0.2, 2.6), mat("seng_atap", "#8a8e90", rough=0.5, metal=0.3), rot=(-0.12, 0, 0), parent=root, bevel=0.01), 0.012)
    for x in (-1.7, 1.7): G(cyl("warung_tiang", 0.05, 2.5, (x, -1.2, 1.25), ky, parent=root, seg=10), 0.008)
    G(box("warung_etalase", (2.6, 0.5, 1.0), (0, -0.85, 0.5), ky, parent=root, bevel=0.01), 0.01)
    for i in range(5):
        cyl("warung_toples", 0.08, 0.22, (-0.9 + i * 0.45, -0.85, 1.11), mat("toples%d" % i, ("#e8572a", "#f2d24a", "#c8e06a", "#f4a0b0", "#e8e0c8")[i], rough=0.4), parent=root, seg=12, bevel=0.005)
    for i in range(6):                                                         # renceng jajanan tergantung
        box("renceng", (0.12, 0.02, 0.7), (-1.2 + i * 0.48, -1.15, 1.85), mat("renceng%d" % (i % 3), ("#e8b030", "#d8452a", "#2f8ac8")[i % 3], rough=0.5), parent=root, bevel=0.005)
    G(box("warung_bangku", (2.0, 0.35, 0.06), (0, -1.75, 0.45), ky, parent=root, bevel=0.01), 0.008)
    return root


def bangun_dunia():
    Langit("#f0b47a", "#e8a070", "#7a6a98", 0.8)
    mh = matahari("matahari", 2.6, "#ffb070", (math.radians(78), 0, math.radians(-120)), sudut=0.05)
    isi = lampu("isi_langit", "AREA", 900, "#c8b8e0", (0, 15, 25), ukuran=40); arahkan(isi, (0, 15, 0))
    G(box("tanah", (60, 90, 0.2), (0, 20, -0.1), mat_textured("tanah_kampung", "#8a7a5a", "#7a6a4c", "cloth", 1.5, rough=0.95), bevel=0))
    box("aspal", (4.4, 80, 0.03), (0, 20, 0.012), mat_textured("aspal", "#7a7470", "#6a6460", "cloth", 1.2, rough=0.85), bevel=0)
    for k in range(26):                                                       # retak & tambalan
        x, y = rr.uniform(-1.9, 1.9), rr.uniform(-2, 40)
        box("retak", (rr.uniform(0.4, 1.2), 0.025, 0.004), (x, y, 0.029), mat("retak", "#2a2826", rough=0.9), rot=(0, 0, rr.uniform(-1, 1)), bevel=0)
        if k % 4 == 0: box("tambalan", (rr.uniform(0.6, 1.0), rr.uniform(0.5, 0.9), 0.004), (x, y, 0.03), mat("tambalan", "#5a5652", rough=0.9), bevel=0)
    for sisi in (-1, 1): box("bahu_jalan", (0.5, 80, 0.04), (sisi * 2.45, 20, 0.02), mat("bahu", "#a89878", rough=0.95), bevel=0)
    warna = ["#e8dcc0", "#cfe0d0", "#f0d8c0", "#d8e0ec", "#ece4a8", "#e8c8c0"]
    pintu = ["#5a3a22", "#2f5a7a", "#3f6a3a", "#7a2a2a"]
    for i, y in enumerate(range(0, 46, 8)):
        for sisi in (-1, 1):
            if sisi > 0 and 14 <= y <= 26: continue                            # warung di kanan
            rumah(f"rumah{i}{sisi}", (sisi * 7.0, y + 2 + (sisi > 0) * 2, 0), -sisi * math.pi / 2 + rr.uniform(-0.03, 0.03),
                  w=6.2, d=6.0, h=rr.uniform(2.8, 3.2), cat=warna[(i * 2 + (sisi > 0)) % 6], pintu=pintu[(i + sisi) % 4])
            pagar_tanaman(f"pagar{i}{sisi}", (sisi * 3.1, y - 1.0, 0), (sisi * 3.1, y + 3.0, 0))
    warung((4.6, 22.0, 0), -math.pi / 2)
    tiang = mat("tiang_listrik", "#9a9890", rough=0.8); kb = mat("kabel", "#1a1a1a", rough=0.6)
    tp = []
    for y in range(0, 50, 11):
        G(cyl("tiang_listrik", 0.12, 8.0, (-3.0, y, 4.0), tiang, r2=0.09, seg=12), 0.012)
        G(box("tiang_palang", (1.4, 0.1, 0.1), (-3.0, y, 7.6), tiang, bevel=0.01), 0.008); tp.append(y)
    for a_, b_ in zip(tp, tp[1:]):
        for dx in (-0.6, 0.0, 0.6):
            p0, p1 = Vector((-3.0 + dx, a_, 7.68)), Vector((-3.0 + dx, b_, 7.68))
            for k in range(6):
                u0, u1 = k / 6, (k + 1) / 6
                q0 = p0.lerp(p1, u0) - Vector((0, 0, 0.35 * math.sin(math.pi * u0))); q1 = p0.lerp(p1, u1) - Vector((0, 0, 0.35 * math.sin(math.pi * u1)))
                rod("kabel", tuple(q0), tuple(q1), 0.012, kb, seg=5)
    for i, (x, y, s) in enumerate(((-9.5, 12, 1.8), (9.8, 30, 2.0), (-8.5, 36, 1.7), (11, 8, 1.9), (-12, 26, 2.1))):
        G(cyl(f"pohon{i}_btg", 0.15 * s, 2.0 * s, (x, y, s), mat_textured("batang", "#6e4e30", "#573c24", "wood", 5, rough=0.85), seg=10), 0.012)
        for j in range(3):
            G(sphere(f"pohon{i}_tajuk{j}", rr.uniform(1.0, 1.3) * s, (x + rr.uniform(-0.6, 0.6) * s, y + rr.uniform(-0.6, 0.6) * s, 2.5 * s + j * 0.4 * s),
                     mat("tajuk%d" % (j % 2), ("#3f7a3a", "#4f8a44")[j % 2], rough=0.85), seg=12), 0.014)
    P.motor("motor_parkir1", (1.8, 8.5, 0), rotz=math.pi / 2 + 0.15, warna="#c8382c")
    P.motor("motor_parkir2", (2.2, 19.0, 0), rotz=math.pi / 2 - 0.2, warna="#2a2a30")
    P.motor("motor_parkir3", (-2.0, 24.5, 0), rotz=-math.pi / 2, warna="#2a62b5")
    lw = lampu("lampu_warung", "POINT", 60, "#ffd8a0", (3.4, 22.0, 2.3), ukuran=0.3)


def bangun_tokoh():
    kulit = ["#8d5b3c", "#7a4a30", "#9c6a45", "#a0704a", "#74462e", "#8a5838"]
    baju = ["#e8e2d0", "#3f6f9a", "#c8873a", "#6f8a5a", "#b84a4a", "#2a2a30", "#d8c060", "#5a5a8a", "#f2efe6"]
    a, b, _ = RANGE["7c"]
    for i in range(9):                                                         # melingkar di depan warung, menghadap pusat
        th = 2 * math.pi * i / 9 + rr.uniform(-0.06, 0.06); r_ = rr.uniform(1.3, 1.45)
        p = KERUMUN + Vector((r_ * math.cos(th), r_ * math.sin(th), 0))
        rz = P.arah_rz(KERUMUN - p)
        Q = T(f"Warga{i}", tuple(p), rz, kulit=kulit[i % 6], baju=baju[i], celana=("#3a3a44", "#2a3a5a", "#5a4a3a")[i % 3], rambut="#151515", seed=200 + i)
        if i in (2, 6): P.hijab(Q, ("#c86f5a", "#5a8a7a")[i % 2])
        pose(Q, a + rr.randint(0, 30), dur=14, overshoot=0, neck=(rr.uniform(0.1, 0.3), 0, 0))
    for i, (p0, p1) in enumerate((((-1.2, 13.0, 0), (0.2, 19.2, 0)), ((-1.8, 15.5, 0), (-0.8, 20.0, 0)))):
        Q = T(f"Datang{i}", p0, P.arah_rz(Vector(p1) - Vector(p0)), kulit=kulit[(i + 2) % 6], baju=baju[(i + 4) % 9], celana="#3a3a44", rambut="#151515", seed=230 + i)
        P.rute(Q, a + 6 + i * 20, [p0, p1], kec=1.3)


def bangun():
    bangun_dunia(); bangun_tokoh()
    cam("7c", (-0.5, 8.0, 1.6), (0.3, 22.0, 1.15), 28, goyang=0.0012)
