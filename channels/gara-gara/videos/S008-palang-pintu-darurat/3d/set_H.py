"""Set H — ruang depan rumah Prinzler, pagi musim dingin awal 1904 (5d). Satuan meter. Klaim 9 (Prinzler mempelajari tragedi lewat berita).

Meja kecil bundar dekat jendela tinggi (cahaya pagi pucat dari −X); koran terlipat dengan tajuk buram & gambar gedung terbakar
(tekstur koran.png, tidak terbaca), cangkir kopi beruap. Tangan Prinzler (lengan jas gelap) masuk dari kanan bawah, mengangkat koran
perlahan. Kamera dekat dari atas-depan, 50 mm, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(79)
MJ = Vector((0, 0, 0.72))


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun():
    a, b, _ = RANGE["5d"]
    Langit("#c8ccd4", "#c8ccd4", "#a8acb4", 0.8)
    G(box("lantai", (5, 5, 0.1), (0, 0, -0.05), mat_textured("lantai_papan", "#5a3a22", "#4a2e1a", "wood", 3, rough=0.55), bevel=0))
    tp = mat_textured("tapet_hijau", "#2f4a3a", "#26402f", "cloth", 14, rough=0.9)
    box("dinding_blk", (5, 0.1, 3.2), (0, 1.6, 1.6), tp, bevel=0)
    for nm, sz, lc in (("dj_kiri", (0.1, 1.2, 3.2), (-1.2, -0.9, 1.6)), ("dj_kanan", (0.1, 1.2, 3.2), (-1.2, 1.1, 1.6)),
                       ("dj_bawah", (0.1, 0.8, 0.8), (-1.2, 0.1, 0.4))):
        box(nm, sz, lc, tp, bevel=0)
    putih = mat("kayu_putih", "#e4ddd0", rough=0.5)
    G(box("jendela_ambang", (0.25, 1.0, 0.06), (-1.12, 0.1, 0.83), putih, bevel=0.01), 0.004)
    for y in (-0.3, 0.1, 0.5): box("jendela_kisi", (0.06, 0.04, 2.2), (-1.18, y, 1.9), putih, bevel=0)
    box("luar_salju", (0.1, 6, 6), (-4, 0, 2), mat("luar_pagi", "#ffffff", emit="#dfe6f0", strength=1.8), bevel=0)
    sun = lampu("pagi", "AREA", 260, "#e8eef8", (-1.5, 0.1, 1.9), ukuran=1.0); arahkan(sun, (0, 0, 0.72))
    lampu("isi", "AREA", 40, "#f4e8d8", (1.2, -1.5, 2.0), ukuran=2.0)
    ky = mat_textured("kayu_mahoni", "#5a2e1a", "#4a2414", "wood", 3, rough=0.45)
    G(cyl("meja_bundar", 0.42, 0.04, tuple(MJ), ky, seg=40), 0.006)
    G(cyl("meja_tiang", 0.05, 0.68, (0, 0, 0.36), ky, seg=12), 0.006)
    taplak = M_("taplak", "#e8e0cc", rough=0.85)
    G(cyl("taplak", 0.3, 0.004, tuple(MJ + Vector((0.12, 0.12, 0.022))), taplak, seg=32), 0.002)
    # cangkir kopi + uap tipis
    ck = M_("porselen", "#f2f0ea", rough=0.25)
    G(cyl("piring_kecil", 0.07, 0.008, tuple(MJ + Vector((0.2, 0.18, 0.028))), ck, seg=24), 0.002)
    G(cyl("cangkir", 0.04, 0.06, tuple(MJ + Vector((0.2, 0.18, 0.062))), ck, r2=0.032, seg=24), 0.002)
    cyl("kopi", 0.037, 0.002, tuple(MJ + Vector((0.2, 0.18, 0.091))), M_("kopi", "#2a160c", rough=0.1), seg=24)
    G(torus("cangkir_gagang", 0.018, 0.005, tuple(MJ + Vector((0.245, 0.18, 0.065))), ck, rot=(math.pi / 2, 0, 0), seg=12), 0.001)
    uap = mat_alpha("uap_kopi", "#ffffff", 0.18, rough=1.0)
    for k in range(6):
        f0 = a - 30 + k * 12
        o = sphere(f"uap{k}", 0.025, tuple(MJ + Vector((0.2, 0.18, 0.1))), uap, seg=10)
        kunci(o, "location", [(f0, tuple(MJ + Vector((0.2, 0.18, 0.1)))), (f0 + 60, tuple(MJ + Vector((0.2 + rr.uniform(-0.04, 0.04), 0.2, 0.32))))])
        kunci(o, "scale", [(f0, (0.6,) * 3), (f0 + 60, (2.4,) * 3)])
    # koran terlipat: dua bidang (halaman depan + lipatan), di atas grup yang diangkat
    kr = empty("koran", tuple(MJ + Vector((-0.05, -0.02, 0.024)))); kr.rotation_euler = (0, 0, 0.15)
    mk = mat_gambar("koran_m", tekstur("koran.png"))
    bidang("koran_depan", 0.3, 0.4, (0, 0, 0.0042), mk, rot=(-math.pi / 2, 0, 0), parent=kr)
    G(box("koran_tebal", (0.3, 0.4, 0.006), (0, 0, 0), M_("kertas_koran", "#e8e0cc", rough=0.85), parent=kr, bevel=0), 0.001)
    # tangan Prinzler (lengan jas gelap) masuk & mengangkat koran
    Tg = P.tangan("tangan_prinzler", (0.55, -0.55, 0.85), rot=(0, 0, math.radians(140)), kulit="#f0c8a8", lengan="#2a2a32", r_lengan=0.045)
    root = Tg["root"]
    f1 = a + 10
    kunci(root, "location", [(1, (0.55, -0.55, 0.85)), (a, (0.55, -0.55, 0.85)), (f1, (0.15, -0.29, 0.775))])
    pk = a + 18
    scn.frame_set(pk); bpy.context.view_layer.update()
    kunci(kr, "location", [(pk, tuple(kr.location)), (b + 2, tuple(kr.location + Vector((0.0, -0.05, 0.24))))])
    kunci(kr, "rotation_euler", [(pk, (0, 0, 0.15)), (b + 2, (math.radians(48), 0, 0.12))])
    kunci(root, "location", [(pk, (0.15, -0.29, 0.775)), (b + 2, (0.15, -0.27, 0.87))])
    P.jari_pose(Tg, 1, (0.25, 0.3, 0.35, 0.4), dur=1)
    P.jari_pose(Tg, pk - 5, (0.85, 0.9, 0.9, 0.95), dur=5)
    cam("5d", (0.05, -0.75, 1.45), (-0.02, 0.0, 0.74), 50, keys_loc=[(1.0, (0.04, -0.62, 1.36))], goyang=0.0008)
