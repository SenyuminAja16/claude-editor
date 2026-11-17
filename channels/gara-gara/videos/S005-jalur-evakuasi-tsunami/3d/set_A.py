"""Set A — pantai wisata Indonesia hari ini, siang cerah (1a, 1b, 6a, 6b, 7a, 7b, 7c, akhir). Satuan meter.

Laut di +Y (garis pantai y 7), darat & bukit di −X/−Y. Rambu hijau jalur evakuasi di (0,9; 2,2) — dua muka: muka darat (panah ke
kiri layar = −X) dan muka laut (panah ke kanan layar = −X). Jalan setapak dari rambu ke −X melewati depan warung lalu naik ke bukit
(puncak: rambu "titik kumpul"). Warung es kelapa di (−4,4; 0,9) menghadap −Y; menara sirine di (4,2; 3,2).
1a Kamu berjalan membawa es kelapa melewati rambu · 1b dekat rambu, Kamu menoleh · 6a Kamu di depan rambu · 6b sirine diuji → warung
(kalender 26) · 7a laut tenang, anak-anak main pasir · 7b mata Kamu mengikuti panah ke bukit · 7c gelas di meja warung bergetar, Kamu
langsung melangkah ke jalan bukit · akhir rambu + bukit.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import alam as A
from tokoh import lihat, pose, jalan, ekspresi, putar

SELESAI = dict(bloom_kuat=0.25, bloom_ambang=1.6)
OBJ = {}
RAMBU = Vector((0.9, 2.2, 0.0))
WARUNG = Vector((-4.4, 0.9, 0.0))
SIRINE = Vector((4.2, 3.2, 0.0))
BUKIT = Vector((-15.0, -6.0, -0.4)); BA, BB, BC = 10.0, 8.5, 6.0      # setengah sumbu elipsoid bukit
PUNCAK = Vector((-13.2, -5.4))


def tinggi_bukit(x, y):
    q = 1 - ((x - BUKIT.x) / BA) ** 2 - ((y - BUKIT.y) / BB) ** 2
    return max(0.0, BUKIT.z + BC * math.sqrt(q)) if q > 0 else 0.0


def rambu_tiang(nama, loc, depan, belakang=None, w=0.74, h=0.925, z=2.05, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    G(cyl(nama + "_tiang", 0.035, z + h / 2, (0, 0, (z + h / 2) / 2), mat("tiang_rambu", "#b9bec4", rough=0.35, metal=0.7), parent=root, seg=12), 0.008)
    G(box(nama + "_pelat", (w + 0.02, 0.016, h + 0.02), (0, -0.045, z), mat("pelat_rambu", "#e8ece8", rough=0.4, metal=0.3), parent=root, bevel=0.004), 0.008)
    bidang(nama + "_depan", w, h, (0, -0.0545, z), mat_gambar("tx_" + depan, tekstur(depan), rough=0.45), parent=root)
    if belakang:
        G(box(nama + "_pelat2", (w + 0.02, 0.016, h + 0.02), (0, 0.045, z), mat("pelat_rambu", "#e8ece8", rough=0.4, metal=0.3), parent=root, bevel=0.004), 0.008)
        bidang(nama + "_blk", w, h, (0, 0.0545, z), mat_gambar("tx_" + belakang, tekstur(belakang), rough=0.45), rot=(0, 0, math.pi), parent=root)
    return root


def menara_sirine(loc):
    root = empty("sirine", loc)
    lg = mat("sirine_tiang", "#d9dde0", rough=0.4, metal=0.5)
    G(cyl("sirine_tiang", 0.11, 7.0, (0, 0, 3.5), lg, r2=0.07, parent=root, seg=14), 0.014)
    G(box("sirine_alas", (0.7, 0.7, 0.25), (0, 0, 0.12), mat("beton", "#a9a69c", rough=0.9), parent=root, bevel=0.02), 0.012)
    G(box("sirine_kotak", (0.34, 0.2, 0.5), (0, -0.16, 1.6), mat("sirine_kotak", "#f2c230", rough=0.45), parent=root, bevel=0.015), 0.01)
    G(box("sirine_panel", (0.8, 0.5, 0.03), (0, -0.2, 5.2), mat("panel_surya", "#1f3a66", rough=0.2), rot=(0.7, 0, 0), parent=root, bevel=0.005), 0.01)
    corong = mat("sirine_corong", "#e8572a", rough=0.4)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        for z in (6.55, 6.95):
            c = cyl(f"sirine_corong{k}", 0.05, 0.42, (0.26 * math.cos(a), 0.26 * math.sin(a), z), corong, r2=0.2, parent=root, seg=18, bevel=0.005)
            c.rotation_euler = (0, math.pi / 2, a); G(c, 0.01)
    G(sphere("sirine_topi", 0.14, (0, 0, 7.2), lg, scale=(1, 1, 0.5), parent=root), 0.01)
    return root


def gelombang_suara(pusat, f0, f1, n=5):
    """Cincin putih tipis membesar dari corong sirine (tanda bunyi) selama f0–f1."""
    m = mat("cincin_suara", "#ffffff", rough=0.5, emit="#ffffff", strength=1.2)
    for i in range(n * 2):
        f = f0 + i * (f1 - f0) // (n * 2)
        t = torus(f"suara{i}", 1.0, 0.012, tuple(pusat), m, rot=(math.pi / 2, 0, 0.5 * (i % 2)), seg=40)
        P.gerak(t, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f, (0.25,) * 3), (f + 26, (1.25,) * 3), (f + 27, (0.0001,) * 3)], "scale")


def warung(loc):
    """Warung bambu beratap rumbia: meja depan (y −0,7), dinding belakang (y +0,9) dengan kalender, bangku, kelapa bertumpuk."""
    root = empty("warung", loc)
    bb = mat_textured("bambu", "#c9b46a", "#a8944e", "wood", 8, rough=0.6)
    ky = mat_textured("kayu_warung", "#9a6e44", "#7e5634", "wood", 4, rough=0.7)
    for x in (-1.5, 1.5):
        for y in (-0.8, 0.95): G(cyl("warung_tiang", 0.05, 2.5, (x, y, 1.25), bb, parent=root, seg=10), 0.01)
    rm = mat_textured("rumbia", "#b08a4a", "#8a6a36", "cloth", 7, rough=0.95)
    for sg in (-1, 1): G(box("warung_atap", (3.9, 1.5, 0.12), (0, sg * 0.62 + 0.07, 2.72), rm, rot=(sg * 0.5, 0, 0), parent=root, bevel=0.02), 0.016)
    G(box("warung_meja", (3.0, 0.5, 0.06), (0, -0.7, 1.0), ky, parent=root, bevel=0.01), 0.012)
    G(box("warung_meja_depan", (3.0, 0.04, 0.95), (0, -0.93, 0.5), mat_textured("anyaman", "#d8c488", "#b89e62", "cloth", 9, rough=0.9), parent=root, bevel=0.005), 0.012)
    G(box("warung_dinding", (3.0, 0.05, 1.6), (0, 0.95, 1.5), mat_textured("anyaman", "#d8c488", "#b89e62", "cloth", 9, rough=0.9), parent=root, bevel=0.005), 0.012)
    bidang("warung_papan", 2.4, 0.62, (0, -0.86, 2.3), mat_gambar("papan_warung", tekstur("papan_warung.png"), rough=0.6), parent=root)
    G(box("warung_papan_alas", (2.46, 0.03, 0.68), (0, -0.84, 2.3), ky, parent=root, bevel=0.005), 0.01)
    bidang("kalender", 0.5, 0.667, (0.15, 0.92, 1.9), mat_gambar("kalender_26", tekstur("kalender_26.png"), rough=0.8), parent=root)
    kl = mat("kelapa_muda", "#7fa83e", rough=0.5)
    r = random.Random(4)
    for i, (x, z) in enumerate(((-1.2, 0), (-0.95, 0), (-1.08, 0.2), (-0.7, 0))):
        G(sphere("kelapa_tumpuk", 0.12, (x, -0.68, 1.15 + z), kl, scale=(1, 1, 1.1), seg=14, parent=root), 0.008)
    for i in range(4):                                                      # gelas & toples di meja
        G(cyl("toples", 0.07, 0.2, (0.9 + i * 0.19, -0.58, 1.13), mat_alpha("toples", "#e8f6fb", 0.35), parent=root, seg=14, bevel=0.005), 0.006)
        cyl("toples_isi", 0.06, 0.13, (0.9 + i * 0.19, -0.58, 1.1), mat("isi%d" % i, ("#e8572a", "#f2d24a", "#c8e06a", "#f4a0b0")[i], rough=0.4), parent=root, seg=12, bevel=0)
    G(box("bangku", (1.8, 0.3, 0.05), (0.2, -1.55, 0.45), ky, parent=root, bevel=0.01), 0.01)
    for x in (-0.6, 1.0): G(box("bangku_kaki", (0.06, 0.26, 0.45), (x, -1.55, 0.22), ky, parent=root, bevel=0.005), 0.008)
    return root


def gelas(nama, loc):
    root = empty(nama, loc)
    G(cyl(nama + "_kaca", 0.045, 0.14, (0, 0, 0.07), mat_alpha("gelas", "#e8f6fb", 0.3), r2=0.055, parent=root, seg=20, bevel=0.004), 0.005)
    air = cyl(nama + "_air", 0.04, 0.09, (0, 0, 0.055), mat("es_kelapa", "#eef4e2", rough=0.2), r2=0.047, parent=root, seg=16, bevel=0)
    rod(nama + "_sedotan", (0.01, 0, 0.02), (0.035, 0.01, 0.2), 0.004, mat("sedotan", "#e8572a", rough=0.4), parent=root)
    return root, air


def es_kelapa(nama):
    root = empty(nama, (0, 0, 0))
    G(sphere(nama + "_buah", 0.095, (0, 0, 0), mat("kelapa_muda", "#7fa83e", rough=0.5), scale=(1, 1, 1.08), seg=18, parent=root,
             cut=lambda v: v.z > 0.07), 0.008)
    cyl(nama + "_daging", 0.062, 0.01, (0, 0, 0.077), mat("daging_kelapa", "#f6f2e4", rough=0.5), parent=root, seg=16, bevel=0)
    rod(nama + "_sedotan", (0.01, 0, 0.05), (0.05, -0.02, 0.2), 0.005, mat("sedotan", "#e8572a", rough=0.4), parent=root)
    return root


def payung(nama, loc, warna=("#e8572a", "#f6f2e4")):
    root = empty(nama, loc)
    G(cyl(nama + "_tiang", 0.025, 2.2, (0, 0, 1.1), mat("tiang_payung", "#e8e4d8", rough=0.4), parent=root, seg=10), 0.008)
    G(cyl(nama + "_kain", 1.35, 0.5, (0, 0, 2.2), mat("payung_" + warna[0], warna[0], rough=0.7), r2=0.03, parent=root, seg=16, bevel=0), 0.014)
    G(box(nama + "_tikar", (1.9, 1.2, 0.02), (0.2, 0.1, 0.012), mat_textured("tikar", "#d8c06a", "#c0a850", "cloth", 9, rough=0.9), parent=root, bevel=0.004), 0.008)
    root.rotation_euler = (0.06, 0.05, 0.3)
    return root


def jalan_setapak():
    """Jalan dari rambu ke −X lewat depan warung lalu menanjak ke puncak bukit. Kembalikan fungsi titik(u)."""
    kunci_ = [Vector((1.2, -0.6)), Vector((-2.0, -1.2)), Vector((-5.5, -1.6)), Vector((-8.2, -3.2)), Vector((-10.6, -4.6)), Vector(PUNCAK)]
    def titik(u):
        s = u * (len(kunci_) - 1); i = min(int(s), len(kunci_) - 2); t = s - i
        p = kunci_[i].lerp(kunci_[i + 1], t)
        return Vector((p.x, p.y, tinggi_bukit(p.x, p.y)))
    m = mat_textured("jalan", "#cdb98c", "#b8a274", "cloth", 2, rough=0.95); bt = mat("batu_jalan", "#f2efe6", rough=0.7)
    n = 46
    for i in range(n):
        a, b = titik(i / n), titik((i + 1) / n); d = b - a
        s = box("jalan_ruas", (d.length + 0.12, 1.5, 0.05), tuple((a + b) / 2 + Vector((0, 0, 0.0))), m, bevel=0)
        s.rotation_euler = (0, -math.atan2(d.z, Vector((d.x, d.y)).length), math.atan2(d.y, d.x))
        if i % 2 == 0:
            nrm = Vector((-d.y, d.x, 0)).normalized()
            for sg in (-1, 1): G(sphere("jalan_batu", 0.06, tuple(a + nrm * sg * 0.82 + Vector((0, 0, 0.06))), bt, scale=(1.2, 1, 0.7), seg=8), 0.006)
    return titik


def bangun_dunia():
    OBJ["langit"] = Langit("#e2f2f8", "#9fd2f2", "#4f9fe0", 1.5)
    sun = matahari("matahari", 5.5, "#fff4dc", (0, 0, 0), sudut=0.05)
    sun.rotation_mode = "QUATERNION"; sun.rotation_quaternion = Vector((-0.45, 0.5, -0.74)).to_track_quat("-Z", "Y")   # dari belakang-kanan kamera darat
    isi = matahari("isi_langit", 1.6, "#cfe6ff", (0, 0, 0), sudut=0.5)
    isi.rotation_mode = "QUATERNION"; isi.rotation_quaternion = Vector((0.5, -0.55, -0.67)).to_track_quat("-Z", "Y"); isi.data.use_shadow = False
    lw = lampu("isi_warung", "AREA", 260, "#fff0d0", tuple(WARUNG + Vector((0, -0.2, 2.2))), ukuran=2.0)
    A.pasir(-7, 7.0)
    box("rumput", (160, 40, 0.3), (0, -27, -0.13), mat_textured("rumput", "#7fb85a", "#6aa64c", "cloth", 1.5, rough=0.95), bevel=0)
    A.laut(7.0)
    A.gundukan(3, (-7, 7, -5, 6), n=22)
    for i, (x, y, s) in enumerate(((-40, 150, 2.4), (20, 170, 3.0), (60, 130, 2.0), (-70, 110, 2.2), (-32, -60, 2.2), (-10, -70, 1.8))):
        A.awan(f"awan{i}", (x, y, 26 + i * 3), s, seed=i)
    # bukit + isinya
    G(sphere("bukit", 1.0, tuple(BUKIT), mat_textured("bukit", "#6fae52", "#5c9a46", "cloth", 1.2, rough=0.95), scale=(BA, BB, BC), seg=48), 0.03)
    G(sphere("bukit2", 1.0, (-27, -14, -0.5), mat("bukit_jauh", "#7fb86a", rough=0.95), scale=(14, 10, 8.5), seg=32), 0.03)
    G(sphere("bukit3", 1.0, (6, -30, -0.5), mat("bukit_jauh", "#7fb86a", rough=0.95), scale=(22, 9, 5), seg=32), 0.03)
    r = random.Random(7)
    for i in range(16):
        x, y = BUKIT.x + r.uniform(-8, 8), BUKIT.y + r.uniform(-7, 7)
        z = tinggi_bukit(x, y)
        if z < 0.6 or (Vector((x, y)) - PUNCAK).length < 2.2: continue
        if abs(y - (-1.6 + (x + 5.5) * 0.47)) < 1.6: continue            # jangan di jalan setapak
        (A.pohon if i % 3 else A.semak)(f"bkt{i}", (x, y, z - 0.1), s=r.uniform(0.8, 1.2), seed=i)
    titik = jalan_setapak(); OBJ["jalan"] = titik
    pz = tinggi_bukit(*PUNCAK)
    rambu_tiang("rambu_kumpul", (PUNCAK.x + 1.0, PUNCAK.y + 1.2, tinggi_bukit(PUNCAK.x + 1.0, PUNCAK.y + 1.2) - 0.05), "rambu_kumpul.png", w=2.0, h=2.0, z=3.0, rotz=2.03)
    G(box("pos_kumpul_atap", (2.6, 2.6, 0.12), (PUNCAK.x - 1.6, PUNCAK.y - 1.9, pz + 2.3), mat("atap_pos", "#c8573a", rough=0.7), bevel=0.02), 0.016)
    for sx in (-1, 1):
        for sy in (-1, 1): G(cyl("pos_tiang", 0.06, 2.3, (PUNCAK.x - 1.6 + sx * 1.1, PUNCAK.y - 1.9 + sy * 1.1, pz + 1.1), mat("tiang_pos", "#f2efe6", rough=0.6), seg=10), 0.01)
    # pohon kelapa
    for i, (x, y, h, mx, my) in enumerate(((-2.3, 4.3, 6.2, 0.55, 0.25), (-6.3, 3.4, 5.4, -0.3, 0.4), (4.9, 5.3, 6.6, 0.45, 0.3), (6.4, 2.2, 5.6, -0.5, 0.2),
                                           (-9.6, 1.6, 5.8, 0.3, -0.2), (5.2, -3.4, 6.0, -0.3, 0.3), (-3.0, -4.6, 5.2, 0.4, 0.1), (9.0, 4.6, 6.0, 0.3, 0.4))):
        A.kelapa(f"kelapa{i}", (x, y, 0), h, (mx, my), seed=i + 1)
    for i, (x, y) in enumerate(((-6.9, 2.6), (6.9, 1.4), (-1.4, -5.8), (5.6, -4.2), (-9.5, -1.0), (2.6, -5.6), (8.4, -1.5))):
        A.semak(f"semak{i}", (x, y, 0), s=1.0 + 0.2 * (i % 3), seed=i)
    A.perahu("cadik", (5.6, 6.5, 0.02), rotz=0.35, warna="#2f8fa8", cadik=True)
    A.perahu("perahu_jauh", (-9, 40, -0.2), rotz=0.2, warna="#c8573a")
    payung("payung1", (4.3, 5.7, 0)); payung("payung2", (-3.4, 5.4, 0), warna=("#2f8fa8", "#f6f2e4"))
    rambu_tiang("rambu", tuple(RAMBU), "rambu_kiri.png", "rambu_kanan.png")
    menara_sirine(tuple(SIRINE))
    warung(tuple(WARUNG))


def bangun_tokoh():
    a1, b1, _ = RANGE["1a"]
    Km = T("Kamu", (-1.9, 1.0, 0), math.pi / 2, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    OBJ["kamu"] = Km
    # es kelapa di tangan kanan sepanjang video (lengan menekuk di depan badan)
    pose(Km, 0, dur=1, overshoot=0, shR=(-0.75, 0.05, 0), elR=1.25)
    scn.frame_set(1); bpy.context.view_layer.update()
    es = es_kelapa("es_kelapa"); pegang(Km, "R", es, dz=-0.02); OBJ["es"] = es
    ekspresi_seketika(Km, a1, "senyum")
    # 1a: berjalan ke +X melewati rambu
    jalan(Km, a1 - 10, b1 - 4, (-2.1, 1.0, 0), (0.15, 1.15, 0), langkah=9, lengan=False)
    lihat(Km, K("1a", "rambu") - 4, yaw=0.5, pitch=-0.25, dur=10)
    # 1b: berdiri menghadap rambu, mendongak
    a, b, _ = RANGE["1b"]
    hadap = lambda p, ke: math.atan2(ke[1] - p[1], ke[0] - p[0]) + math.pi / 2
    p1b = (0.5, 1.55, 0); pindah(Km, a, p1b, hadap(p1b, RAMBU))
    lihat_seketika(Km, a, yaw=0.0, pitch=-0.3); ekspresi(Km, K("1b", "padahal") - 2, "terpana", dur=8)
    lihat(Km, K("1b", "lautnya"), yaw=0.45, pitch=0.0, dur=9)             # melirik laut yang tenang
    # 6a: berdiri di depan rambu
    a, b, _ = RANGE["6a"]
    p6a = (0.95, 0.6, 0); p6 = (0.2, 0.9, 0); pindah(Km, a, p6a, hadap(p6a, RAMBU)); lihat_seketika(Km, a, 0.0, -0.3); ekspresi_seketika(Km, a, "fokus")
    # 6b: menoleh ke arah menara sirine saat diuji
    a, b, _ = RANGE["6b"]
    lihat(Km, K("6b", "sirine") - 2, yaw=-0.9, pitch=-0.35, dur=10)
    # 7b: menghadap −X, mata mengikuti panah ke bukit
    a, b, _ = RANGE["7b"]
    pindah(Km, a, p6, -math.pi / 2 + 0.25); lihat_seketika(Km, a, yaw=-0.7, pitch=-0.25); ekspresi_seketika(Km, a, "fokus")
    lihat(Km, a + 10, yaw=0.1, pitch=-0.25, dur=16); ekspresi(Km, K("7b", "tahu") - 3, "senyum", dur=8)
    # 7c → akhir: langsung melangkah di jalan setapak ke arah bukit (melewati depan warung)
    a, b, _ = RANGE["7c"]; e = RANGE["akhir"][1]
    titik = OBJ["jalan"]
    f_jalan = K("7c", "jangan") - 6
    pindah(Km, a, tuple(titik(0.12)), -math.pi / 2 - 0.15); lihat_seketika(Km, a, 0, 0); ekspresi_seketika(Km, a, "fokus")
    for f_ in (RANGE["1b"][0], f_jalan - 14):                                 # tahan kaki lurus: kunci langkah 7c jangan bocor mundur ke 1b–7b
        for k in ("hipL", "hipR"):
            Km[k].rotation_euler = (0, 0, 0); Km[k].keyframe_insert("rotation_euler", frame=f_)
        for k in ("knL", "knR"):
            Km[k].rotation_euler = (0, 0, 0); Km[k].keyframe_insert("rotation_euler", frame=f_)
    us = [0.12, 0.3, 0.44, 0.56]; fs = [f_jalan, f_jalan + 48, b + 4, e + 20]
    for (u0, u1), (f0, f1) in zip(zip(us, us[1:]), zip(fs, fs[1:])):
        p0, p1 = titik(u0), titik(u1)
        jalan(Km, f0, f1, tuple(p0), tuple(p1), langkah=8, lengan=False, rotz=math.atan2(p1.y - p0.y, p1.x - p0.x) + math.pi / 2)
        r_ = Km["root"]                                                     # ikuti permukaan bukit yang melengkung (bukan garis lurus p0→p1)
        for f in range(f0 + 3, f1, 3):
            t = (f - f0) / (f1 - f0); q = p0.lerp(p1, t)
            r_.location.z = tinggi_bukit(q.x, q.y) + 0.01; r_.keyframe_insert("location", index=2, frame=f)
    # warga warung
    Pj = T("Penjual", tuple(WARUNG + Vector((-0.95, 0.15, 0))), 0.15, kulit="#7e5236", baju="#c8573a", celana="#3a3a44", rambut="#1b1b1b", seed=5)
    pose(Pj, 0, dur=1, overshoot=0, shL=(-0.5, 0.1, 0), elL=1.0, shR=(-0.35, 0.1, 0), elR=0.9); ekspresi_seketika(Pj, 1, "senyum")
    Pb = T("Pembeli", tuple(WARUNG + Vector((1.2, -1.5, 0))), math.pi - 0.3, kulit="#9c6a45", baju="#e8c84a", celana="#4a5a6a", rambut="#2a1c14",
           gaya_rambut="short", seed=9)
    pose(Pb, 0, dur=1, overshoot=0, shR=(-0.9, 0.05, 0), elR=1.5); ekspresi_seketika(Pb, 1, "senyum")
    scn.frame_set(1); bpy.context.view_layer.update()
    gp, _ = gelas("gelas_pembeli", (0, 0, 0)); pegang(Pb, "R", gp, dz=-0.09)
    a, b, _ = RANGE["6b"]
    f_s = K("6b", "sirine")
    lihat(Pb, f_s + 12, yaw=-0.9, pitch=-0.3, dur=9); lihat(Pb, f_s + 44, yaw=0.0, pitch=0.0, dur=10)      # melirik menara, lalu lanjut minum
    pose(Pb, f_s + 52, dur=10, shR=(-1.15, 0.05, 0), elR=1.9)
    lihat(Pj, f_s + 20, yaw=0.6, pitch=-0.2, dur=10); lihat(Pj, f_s + 50, yaw=0.0, pitch=0.0, dur=10)
    OBJ["pembeli"] = Pb
    # anak-anak main pasir (7a, jauh)
    for i, (x, y, rz, bj) in enumerate(((1.6, 5.7, 0.6, "#e8572a"), (2.4, 6.0, -0.9, "#4a8fd8"))):
        An = T(f"Anak{i}", (x, y, 0), rz, kulit="#8d5b3c", baju=bj, celana="#f2efe6", rambut="#141210", tinggi=0.62, seed=30 + i)
        pose(An, 0, dur=1, overshoot=0, spine=(0.35, 0, 0), shL=(-0.9, 0.2, 0), shR=(-0.9, 0.2, 0), elL=0.5, elR=0.5); ekspresi_seketika(An, 1, "senyum")
        for j, f_ in enumerate(range(RANGE["6a"][0] - 20 + i * 7, RANGE["akhir"][1], 14)):          # menyekop pasir: lengan naik-turun
            up = j % 2 == 0
            pose(An, f_, dur=7, overshoot=0.1, shL=(-1.25 if up else -0.75, 0.2, 0), shR=(-1.25 if up else -0.75, 0.2, 0), spine=(0.25 if up else 0.4, 0, 0))
    G(cyl("ember", 0.1, 0.16, (2.0, 5.75, 0.08), mat("ember", "#f2d24a", rough=0.5), r2=0.13, seg=14), 0.008)
    G(cyl("istana_pasir", 0.2, 0.22, (2.05, 6.2, 0.11), mat("pasir_gundukan", "#dec894", rough=0.95), r2=0.13, seg=12), 0.008)


def bangun_benda():
    # 6b: bunyi sirine
    a, b, _ = RANGE["6b"]
    gelombang_suara(SIRINE + Vector((0, 0, 6.75)), a + 2, b - 20)
    # 7c: gelas es di meja warung bergetar sebentar
    a, b, _ = RANGE["7c"]
    g, air = gelas("gelas_meja", tuple(WARUNG + Vector((-0.1, -0.62, 1.03)))); OBJ["gelas"] = g
    f0, f1 = K("7c", "gempanya") - 4, K("7c", "lama", akhir=True) + 6
    r = random.Random(2); base = Vector(g.location); keys = [(a, tuple(base))]
    for f in range(f0, f1, 2):
        k = min(1.0, (f - f0) / 8) * min(1.0, (f1 - f) / 10)
        keys.append((f, tuple(base + Vector((r.uniform(-1, 1) * 0.014 * k, r.uniform(-1, 1) * 0.012 * k, abs(r.uniform(0, 1)) * 0.006 * k)))))
    keys.append((f1 + 2, tuple(base))); P.gerak(g, keys, interp="LINEAR")
    P.gerak(air, [(a, (1, 1, 1))] + [(f, (1 + 0.05 * math.sin(f), 1 - 0.05 * math.sin(f), 1)) for f in range(f0, f1, 2)] + [(f1 + 2, (1, 1, 1))], "scale")


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_benda()
    R = RAMBU + Vector((0, 0, 2.05))
    # 1a: lebar, 28 mm, geser pelan mengikuti Kamu; laut di belakang
    cam("1a", (-1.2, -4.6, 1.45), (-0.9, 2.2, 1.35), 28, keys_loc=[(1.0, (0.2, -4.2, 1.45))], keys_tgt=[(1.0, (0.45, 2.2, 1.5))])
    # 1b: dekat rambu dari bawah, 50 mm; kepala Kamu di kiri bawah
    cam("1b", (1.95, -1.7, 0.9), tuple(R + Vector((-0.1, 0, -0.3))), 45, keys_loc=[(1.0, (1.85, -1.35, 0.9))])
    # 6a: sedang, 40 mm, dari samping belakang Kamu
    cam("6a", (-1.9, -2.3, 1.5), (0.6, 0.9, 1.6), 40, keys_loc=[(1.0, (-1.7, -1.9, 1.5))])
    # 6b: menara sirine → geser ke warung (kalender 26)
    kal = WARUNG + Vector((0.15, 0.9, 1.9))
    cam("6b", (1.2, -4.8, 1.6), tuple(SIRINE + Vector((0, 0, 6.2))), 35,
        keys_loc=[(0.12, (1.2, -4.8, 1.6)), (0.9, (-3.4, -2.6, 1.5))], keys_tgt=[(0.12, tuple(SIRINE + Vector((0, 0, 6.2)))), (0.9, tuple(kal + Vector((-0.1, 0, -0.25))))])
    # 7a: lebar, laut tenang
    cam("7a", (2.6, -0.4, 1.7), (2.4, 9.0, 0.9), 28, goyang=0.0015)
    # 7b: sedang Kamu → naik mengikuti arah panah ke bukit
    pz = tinggi_bukit(*PUNCAK)
    cam("7b", (3.0, 2.6, 1.5), (0.4, 0.9, 1.35), 35, keys_loc=[(0.3, (3.0, 2.6, 1.5)), (1.0, (2.6, 2.3, 1.7))],
        keys_tgt=[(0.3, (0.4, 0.9, 1.35)), (1.0, (PUNCAK.x, PUNCAK.y, pz - 0.6))])
    # 7c: dari dalam warung: dekat gelas di meja → Kamu melintas di jalan setapak
    g = OBJ["gelas"].location
    cam("7c", (g.x + 0.25, g.y + 0.62, g.z + 0.2), (g.x, g.y, g.z + 0.06), 40,
        keys_loc=[(0.42, (g.x + 0.25, g.y + 0.62, g.z + 0.2)), (0.8, (g.x + 0.3, g.y + 0.75, g.z + 0.32))],
        keys_tgt=[(0.42, (g.x, g.y, g.z + 0.06)), (0.8, (g.x - 0.6, g.y - 1.6, 1.15))], dof=None)
    # akhir: rambu di depan, bukit di belakang
    cam("akhir", (3.2, 4.3, 1.25), tuple(R + Vector((-1.0, -0.9, 0.3))), 35, goyang=0.001)
