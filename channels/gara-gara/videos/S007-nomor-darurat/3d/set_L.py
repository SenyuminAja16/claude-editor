"""Set L — jalan kampung-kota sore, Indonesia (7d). Dunia dari S006 set D (rumah bergenteng, warung, tiang listrik) tanpa kerumunan.
Angkot biru lewat di awal, pedagang gerobak mendorong di bahu jalan, dua pejalan kaki. Seorang pemuda di depan warung mengeluarkan HP,
melihat layar kunci (tombol Panggilan darurat tampak), lalu memasukkan HP kembali ke saku pada "darurat" — TIDAK menelepon.
Kamera dari seberang jalan, lebar 28 mm, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.4)
OBJ = {}
rr = random.Random(77)
PEMUDA = Vector((2.95, 20.6, 0))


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
    Langit("#f0b47a", "#e8a070", "#7a6a98", 1.3)
    mh = matahari("matahari", 2.6, "#ffb070", (math.radians(78), 0, math.radians(-120)), sudut=0.05)
    isi = lampu("isi_langit", "AREA", 2000, "#c8b8e0", (0, 15, 25), ukuran=40); arahkan(isi, (0, 15, 0))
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



def gerobak(nama, loc, rotz=0.0):
    """Gerobak dagangan kaki lima: bak kayu berkaca, atap seng kecil, dua roda sepeda. Depan (dorong) = −X lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    ky = mat_textured("kayu_gerobak", "#c8a070", "#a8804e", "wood", 3, rough=0.7)
    G(box(nama + "_bak", (1.4, 0.7, 0.6), (0, 0, 0.75), mat("cat_gerobak", "#2f7ab8", rough=0.5), parent=root, bevel=0.02), 0.008)
    G(box(nama + "_etalase", (1.2, 0.6, 0.45), (0.05, 0, 1.28), mat_alpha("kaca_gerobak", "#dfeef2", 0.3), parent=root, bevel=0.01), 0.006)
    G(box(nama + "_atap", (1.6, 0.9, 0.04), (0, 0, 1.95), mat("seng_atap", "#8a8e90", rough=0.5, metal=0.3), parent=root, bevel=0.01), 0.006)
    for x in (-0.65, 0.65): G(cyl(nama + "_tiang", 0.02, 0.5, (x, 0.35, 1.7), ky, parent=root, seg=8), 0.003)
    for x in (-0.65, 0.65): G(cyl(nama + "_tiang", 0.02, 0.5, (x, -0.35, 1.7), ky, parent=root, seg=8), 0.003)
    for sy in (-1, 1):
        G(cyl(nama + "_roda", 0.3, 0.05, (0.2, sy * 0.4, 0.3), mat("ban", "#141414", rough=0.7), rot=(math.pi / 2, 0, 0), parent=root, seg=20), 0.004)
    rod(nama + "_gagang", (-0.7, 0, 0.9), (-1.2, 0, 0.95), 0.02, ky, parent=root)
    for k in range(4):
        cyl(nama + "_mangkuk", 0.07, 0.05, (-0.35 + k * 0.22, 0.0, 1.08), mat("mangkuk_putih", "#f2efe6", rough=0.3), parent=root, seg=14)
    return root


def bangun_tokoh():
    a, b, _ = RANGE["7d"]
    kulit = ["#8d5b3c", "#7a4a30", "#9c6a45", "#a0704a", "#74462e"]
    # angkot biru muda lewat di awal shot (lajur kanan, ke +Y), lalu menghilang ke jauh
    Ak = P.mobil("angkot", (1.0, -6.0, 0), rotz=math.pi / 2, warna="#3fa7d6", jenis="minibus")
    P.gerak(Ak["root"], [(a, (1.0, 13.0, 0)), (a + 60, (1.0, 38.0, 0)), (b, (1.0, 64.0, 0))], interp="LINEAR")
    # pedagang gerobak mendorong di bahu kiri, menjauh
    gb = gerobak("gerobak", (2.75, 25.1, 0), rotz=math.pi / 2)                        # gagang ke −Y: didorong dari belakang
    Pd = T("Pedagang", (2.75, 23.3, 0), P.arah_rz(Vector((0, 1, 0))), kulit="#7a4a30", baju="#e8e2d0", celana="#3a3a44", rambut="#151515", seed=310)
    P.rute(Pd, a, [(2.75, 23.3, 0), (2.75, 27.1, 0)], kec=0.6)
    P.gerak(gb, [(a, (2.75, 25.1, 0)), (a + int(3.8 / 0.6 * 24), (2.75, 28.9, 0))])
    seketika(Pd, a, shL=(-1.1, 0.25, 0), shR=(-1.1, 0.25, 0), elL=0.5, elR=0.5)
    # dua pejalan kaki
    for i, (p0, p1, hij) in enumerate((((3.2, 10.0, 0), (3.0, 18.4, 0), True), ((-3.9, 32.0, 0), (-3.9, 21.0, 0), False))):
        Q = T(f"Jalan{i}", p0, P.arah_rz(Vector(p1) - Vector(p0)), kulit=kulit[(i + 2) % 5], baju=("#c8873a", "#5a5a8a")[i], celana="#2a3a5a",
              rambut="#151515", seed=330 + i)
        if hij: P.hijab(Q, "#c86f5a")
        P.rute(Q, a - 20 + i * 10, [p0, p1], kec=1.1)
    # pemuda: berdiri di depan warung, menghadap seberang (kamera)
    Pm = T("Pemuda", tuple(PEMUDA), P.arah_rz(Vector((-1, -0.35, 0))), kulit="#8d5b3c", baju="#2f5a7a", celana="#2a2a30", rambut="#141210", seed=350)
    OBJ["pemuda"] = Pm
    f_ambil = a + 50; f_lihat = a + 64; f_saku = K("7d", "darurat") - 6
    seketika(Pm, a, shR=(-0.1, 0.12, 0), elR=0.35)
    pose(Pm, f_ambil, dur=10, shR=(-1.15, -0.05, 0), elR=0.6)
    lihat(Pm, f_lihat - 6, yaw=0.0, pitch=0.45, dur=10); ekspresi(Pm, f_lihat, "fokus", dur=8)
    H = P.hp("hp_pemuda", s=1.35)
    scn.frame_set(f_ambil + 10); bpy.context.view_layer.update()
    hR = Pm["handR"].matrix_world.translation.copy()
    H["root"].location = hR + Vector((0, 0, 0.06))
    P.hadapkan(H["root"], Pm["head"].matrix_world.translation)
    bpy.context.view_layer.update()
    U.pegang(Pm, "R", H["root"], dz=0.05)
    lyr = bidang("hp_pemuda_lyr", H["w"], H["h"], (0, 0, 0), mat_gambar("lyr_kunci", tekstur("hp_kunci.png"), emit=1.4), parent=H["layar"])
    cahaya = lampu("cahaya_layar", "POINT", 4.0, "#cfe4ff", (0, -0.06, 0), ukuran=0.05, parent=H["root"])
    tampak(H["root"], 1, False); tampak(H["root"], f_ambil + 4, True); tampak(H["root"], f_saku + 12, False)
    # memasukkan HP ke saku, mengangguk kecil, lalu melanjutkan diam memandang jalan
    lihat(Pm, f_saku, yaw=0.0, pitch=0.0, dur=10)
    pose(Pm, f_saku, dur=12, shR=(-0.1, 0.12, 0), elR=0.35)
    pose(Pm, f_saku + 16, dur=6, neck=(0.2, 0, 0)); pose(Pm, f_saku + 24, dur=8, neck=(0, 0, 0))
    ekspresi(Pm, f_saku + 10, "senyum", dur=10)


def bangun():
    bangun_dunia(); bangun_tokoh()
    cam("7d", (-2.3, 16.4, 1.3), (2.5, 20.9, 1.25), 28, keys_loc=[(1.0, (-1.8, 17.2, 1.28))], keys_tgt=[(1.0, (2.5, 20.8, 1.2))], goyang=0.0012)
