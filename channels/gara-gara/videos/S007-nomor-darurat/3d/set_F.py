"""Set F — sudut jalan London yang cerah, 30 Jun 1937 (5b) + di dalam kios telepon (5c). Satuan meter.

Jalan membujur sumbu X; trotoar utara y 4…6,2 dengan deret rumah berplester krem (gaya Georgia) & toko di lantai dasar.
Kios telepon merah GENERIK (tanpa mahkota/lambang) di trotoar x 0, y 4,9, pintu menghadap −Y (ke kamera); poster 999 di kaca depan.
Pejalan kaki bertopi, perempuan bergaun, anak berlari; bus tingkat lewat jauh. 5c: tangan dari atas bahu memutar 9…9…9.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
rr = random.Random(1937)
KIOS = Vector((1.0, 5.45, 0.16))                 # di antara dua anak tangga rumah, tidak menghalangi trotoar


def bangun_dunia():
    Langit("#cfe2f2", "#8fb8e0", "#4a7ab8", 1.6)
    matahari("matahari", 4.2, "#fff2dc", (math.radians(48), 0, math.radians(-35)), sudut=0.05)
    isi = lampu("isi_langit", "AREA", 3000, "#cfe0f4", (0, 0, 20), ukuran=40); arahkan(isi, (0, 0, 0))
    jalan = mat_textured("jalan_aspal_1937", "#5e5e60", "#525256", "cloth", 1.6, rough=0.75)
    G(box("jalan", (100, 8, 0.1), (0, 0, -0.05), jalan, bevel=0))
    tr = P.mat_ubin("trotoar", "#b4aea2", "#a8a296", "#7a766e", 0.9, rough=0.75)
    for sy in (-1, 1):
        G(box("trotoar", (100, 2.2, 0.16), (0, sy * 5.1, 0.08), tr, bevel=0), 0.01)
        G(box("kerb", (100, 0.2, 0.18), (0, sy * 4.05, 0.09), mat("kerb", "#c8c2b6", rough=0.7), bevel=0.01), 0.008)
    plester = ["#e8e0cc", "#ded4bc", "#ece6d6", "#d8ccb0"]
    pintu = ["#1e3a2a", "#2a2a4a", "#5a1e1e", "#1c1c1c"]
    tanda = ["toko_1.png", "toko_2.png", "toko_3.png"]
    x = -24.0; i = 0
    while x < 26:
        R = Z.rumah_georgia(f"utara{i}", (x, 6.2, 0.16), 0.0, w=6.0, lantai=4, bata=plester[i % 4], pintu=pintu[i % 4], seed=i)
        if i % 2 == 0 and i != 4:          # toko (rumah 4 tanpa tenda: kios berdiri di depannya) di lantai dasar: papan nama + tenda bergaris
            t = tanda[(i // 2) % 3]
            bidang(f"tanda_toko{i}", 3.6, 0.6, (1.0, -0.12, 3.3), mat_gambar("tex_" + t, tekstur(t), emit=0.1), parent=R["root"])
            tn = mat_textured(f"tenda{i}", ("#2a5a3a", "#8a2a22", "#2a3a6a")[(i // 2) % 3], "#efe6d0", "cloth", 10, rough=0.8)
            G(box(f"tenda{i}", (3.8, 1.3, 0.06), (1.0, -0.7, 2.85), tn, rot=(0.35, 0, 0), parent=R["root"], bevel=0.01), 0.006)
        x += 6.0; i += 1
    x = -21.0; i = 0
    while x < 30:
        Z.rumah_georgia(f"selatan{i}", (x, -6.2, 0.16), math.pi, w=6.0, lantai=4, bata=plester[(i + 2) % 4], pintu=pintu[(i + 1) % 4], seed=40 + i)
        x += 6.0; i += 1
    for k, xx in enumerate((-12, 6, 18)):
        Z.lampu_gas(f"gas{k}", (xx, 4.4, 0.16), nyala=False)
    # kios + poster 999 di kaca depan
    Kp = Z.kios_telepon("kios", tuple(KIOS), rotz=0.0); OBJ["kios"] = Kp
    bidang("poster_999", 0.52, 0.7, (0.0, -0.53, 1.6), mat_gambar("tex_kartu_999_kios", tekstur("kartu_999.png"), emit=0.15), parent=Kp["root"])
    # kotak pos, tong, sepeda bersandar
    mr = mat("merah_pos", "#b8221a", rough=0.35)
    G(cyl("kotak_pos", 0.28, 1.3, (2.2, 5.75, 0.81), mr, seg=20), 0.008)
    G(sphere("kotak_pos_atas", 0.3, (2.2, 5.75, 1.46), mr, scale=(1, 1, 0.45)), 0.006)
    for k in (0, 2):
        G(cyl("pot_bunga", 0.22, 0.4, (-5 + k * 2.2, 6.0, 0.36), mat("pot_terakota", "#b0603a"), seg=14), 0.005)
        G(sphere("bunga", 0.3, (-5 + k * 2.2, 6.0, 0.7), mat(f"bunga{k}", ("#c83a4a", "#e8b83a", "#8a3aa8", "#e86a3a")[k], rough=0.8)), 0.005)


def warga(nama, p0, p1, f0, i, kec=1.1, topi=True, gaun=False):
    d = Vector(p1) - Vector(p0)
    Q = T(nama, p0, P.arah_rz(d), kulit=("#f0c8a8", "#e4b896", "#d9a682")[i % 3],
          baju=("#2a2a34", "#5a4a3a", "#3a4a5a", "#7a2a3a", "#4a5a3a")[i % 5] if not gaun else ("#3a5a8a", "#8a3a4a", "#5a7a4a")[i % 3],
          celana="#2a2a30", rambut=("#3a2a1e", "#8a5a30", "#1a1410")[i % 3], gaya_rambut="bun" if gaun else "short", seed=980 + i)
    if topi and not gaun: Z.topi_fedora(Q, ("#3a3530", "#5a4a3a", "#2a2a2e")[i % 3])
    if gaun:
        sphere(nama + "_rok", 1.0, (0, 0.0, -0.05), mat(f"rok{i}", ("#3a5a8a", "#8a3a4a", "#5a7a4a")[i % 3], rough=0.8), scale=(0.3, 0.26, 0.38), parent=Q["spine"])
    P.rute(Q, f0, [p0, p1], kec=kec)
    tampak_shot(Q["root"], ["5b"])
    return Q


def bangun_warga():
    a, b, _ = RANGE["5b"]
    # dua orang antre menunggu kios (yang di dalam sedang memutar 999), seorang perempuan bergaun lewat di trotoar seberang
    jalur = [((-7.0, 4.55, 0.16), (-0.2, 4.6, 0.16), 1.1, True, False), ((7.0, 4.5, 0.16), (2.3, 4.7, 0.16), 1.0, True, False),
             ((-4.0, -4.85, 0.16), (8.0, -4.85, 0.16), 1.0, False, True)]
    for i, (p0, p1, kec, topi, gaun) in enumerate(jalur):
        warga(f"Warga{i}", p0, p1, a - 30 + i * 9, i, kec=kec, topi=topi, gaun=gaun)
    # anak berlari dengan gelang (hoop) di trotoar seberang
    An = T("Anak", (-6.0, -4.35, 0.16), P.arah_rz(Vector((1, 0, 0))), kulit="#f0c8a8", baju="#e8e0c8", celana="#3a3a4a", rambut="#8a5a30", tinggi=0.78, seed=999)
    P.rute(An, a - 10, [(-6.0, -4.35, 0.16), (8.0, -4.35, 0.16)], kec=2.2, langkah=6)
    tampak_shot(An["root"], ["5b"])
    # bus tingkat lewat jauh (lajur seberang)
    Bs = Z.bus_tingkat("bus", (30, -1.8, 0), rotz=math.pi / 2)
    P.gerak(Bs, [(a, (34, -1.8, 0)), (b, (6, -1.8, 0))])
    tampak_shot(Bs, ["5b"])


def bangun_putar():
    """5c: tangan dari atas bahu memutar piringan 9 … 9 … 9 (ujung telunjuk menuntun lubang 9 sampai penahan)."""
    a, b, _ = RANGE["5c"]
    Tp = OBJ["kios"]["tel"]
    bpy.context.view_layer.update()
    Tg = Z.tangan_piringan("tangan_5c", Tp)
    P.jari_pose(Tg, a, (0.0, 0.85, 0.9, 0.92), dur=1, jempol=(0, 0, 0.6))
    slot = (b - a - 6) // 3
    for k in range(3):
        Z.putar_dengan_jari(Tg, Tp, "9", a + 4 + k * slot)
    tampak_shot(Tg["root"], ["5c"])
    OBJ["tangan"] = Tg


def bangun_kamera():
    Kp = OBJ["kios"]
    cam("5b", (-3.5, -1.4, 0.9), tuple(KIOS + Vector((0, 0, 1.45))), 28, keys_loc=[(1.0, (-2.2, 0.3, 1.0))], keys_tgt=[(1.0, tuple(KIOS + Vector((0, 0, 1.4))))], goyang=0.0012)
    Tp = Kp["tel"]; bpy.context.view_layer.update()
    pm = Tp["muka"].matrix_world.translation
    cam("5c", tuple(pm + Vector((0.12, -0.35, 0.28))), tuple(pm + Vector((0, 0, 0))), 50, dof=(Tp["muka"], 5.6), goyang=0.0012)


def bangun():
    bangun_dunia(); bangun_warga(); bangun_putar(); bangun_kamera()
