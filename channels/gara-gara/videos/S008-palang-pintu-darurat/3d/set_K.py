"""Set K — pintu masuk mal Jakarta, siang hari ini (6a). Satuan meter. Mal fiktif: tanpa nama, logo, atau merek toko.

Fasad kaca di y 0 (x −9…9, tinggi 7) bertiang aluminium; pintu geser otomatis ganda di x 0 (lebar 2,4) membuka-menutup;
kanopi beton z 4,2 sampai y −4,5; lantai teras granit; pot tanaman & bollard. Dalam: atrium terang dengan etalase berwarna polos.
Pengunjung keluar-masuk (rig, beberapa berhijab). Kamera rendah dari depan teras, 28 mm, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
rr = random.Random(97)


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun():
    a, b, _ = RANGE["6a"]
    Langit("#9cc8ee", "#c0dcf2", "#e0ecf4", 1.3)
    G(box("teras", (30, 14, 0.1), (0, -5, -0.05), P.mat_ubin("granit_teras", "#b8b4ac", "#a8a49c", "#8a867e", ukuran=0.8, rough=0.3), bevel=0))
    G(box("jalan_luar", (40, 10, 0.1), (0, -17, -0.2), M_("aspal", "#4a4a4e", rough=0.9), bevel=0))
    al = M_("aluminium", "#c8ccd0", metal=0.8, rough=0.3)
    kaca = mat_alpha("kaca_fasad", "#a8c8d8", 0.28, rough=0.05)
    for x in range(-9, 10, 2):
        if abs(x) <= 1: continue
        G(box("tiang_fasad", (0.12, 0.2, 7), (x, 0, 3.5), al, bevel=0.01), 0.004)
    for z in (3.0, 5.0, 7.0):
        G(box("palang_fasad", (18, 0.2, 0.12), (0, 0, z), al, bevel=0.01), 0.004)
    for sx in (-1, 1):
        box("kaca_fasad", (7.8, 0.04, 7), (sx * 5.1, 0, 3.5), kaca, bevel=0)
    box("kaca_atas_pintu", (2.4, 0.04, 4.0), (0, 0, 5.0), kaca, bevel=0)
    G(box("kusen_pintu", (2.6, 0.25, 0.15), (0, 0, 3.0), al, bevel=0.01), 0.004)
    # pintu geser otomatis
    da = []
    for sx in (-1, 1):
        d = empty("daun_geser", (sx * 0.6, -0.05, 0))
        box("daun_geser_kaca", (1.2, 0.03, 2.9), (0, 0, 1.45), kaca, parent=d, bevel=0)
        G(box("daun_geser_bingkai", (1.2, 0.05, 0.08), (0, 0, 0.04), al, parent=d, bevel=0.005), 0.003)
        G(box("daun_geser_bingkai_s", (0.06, 0.05, 2.9), (sx * -0.57, 0, 1.45), al, parent=d, bevel=0.005), 0.003)
        kunci(d, "location", [(1, (sx * 1.75, -0.05, 0))])
        da.append(d)
    # kanopi
    G(box("kanopi", (12, 4.6, 0.35), (0, -2.3, 4.3), M_("beton_kanopi", "#e4e0d8", rough=0.7), bevel=0.02), 0.01)
    for x in (-4, -1.6, 1.6, 4):
        lampu("downlight", "SPOT", 120, "#fff0d8", (x, -2.3, 4.08), ukuran=0.1).rotation_euler = (0, 0, 0)
        cyl("downlight_lensa", 0.08, 0.02, (x, -2.3, 4.12), mat("lensa_dl", "#ffffff", emit="#fff4e0", strength=6.0), seg=16)
    for x in (-5.5, 5.5): G(cyl("tiang_kanopi", 0.25, 4.2, (x, -4.2, 2.1), M_("tiang_putih", "#e8e4dc", rough=0.5), seg=24), 0.006)
    # dalam: atrium terang + etalase polos
    G(box("lantai_dalam", (20, 14, 0.1), (0, 7, -0.05), P.mat_ubin("lantai_mal", "#e8e4dc", "#dcd8d0", "#c8c4bc", ukuran=1.0, rough=0.15), bevel=0))
    for k, x in enumerate((-6, -2.5, 2.5, 6)):
        box("etalase", (3.0, 0.1, 3.0), (x, 8, 1.5), mat(f"etalase{k}", ("#f2c8a0", "#c8e0f0", "#f0d8e8", "#d8f0d0")[k], emit=("#f2c8a0", "#c8e0f0", "#f0d8e8", "#d8f0d0")[k], strength=1.2), bevel=0)
    box("dinding_dalam_atas", (20, 0.1, 5), (0, 8, 5.5), M_("dinding_atrium", "#f0ece4"), bevel=0)
    lampu("isi_atrium", "AREA", 1200, "#fff4e4", (0, 5, 6.5), ukuran=8.0)
    # pot & bollard
    for x in (-3.0, 3.0): P.tanaman(f"pot{x}", (x, -0.9, 0), s=1.3)
    for x in (-6.5, -4.5, 4.5, 6.5): P.bollard("bollard", (x, -4.8, 0))
    sun = lampu("matahari", "SUN", 3.6, "#fff4e0", (0, -5, 10)); sun.rotation_euler = (math.radians(50), 0, math.radians(-25))
    # pengunjung keluar-masuk
    gaya = [dict(baju="#e8e2d4", celana="#2a3a5a", kulit="#c8956a"), dict(baju="#6a8aa8", celana="#3a3a3a", kulit="#8d5b3c", hj="#c86f8f"),
            dict(baju="#f2d8b0", celana="#4a3a2a", kulit="#b07a52"), dict(baju="#2a2a2a", celana="#2a2a3a", kulit="#d8a882", hj="#2a4a6a"),
            dict(baju="#c84a3a", celana="#2a2a3a", kulit="#a8714a"), dict(baju="#4a7a5a", celana="#e8e2d4", kulit="#8d5b3c", hj="#e8d8c0")]
    rute_ = [((-0.55, -6.5), (-0.45, 4.0)), ((0.55, 3.5), (1.2, -7.0)), ((-2.0, -6.0), (-0.3, 3.0)), ((0.2, 5.0), (-1.6, -6.5)),
             ((2.6, -7.0), (0.6, 2.5)), ((-0.7, 4.5), (-2.0, -6.0))]
    for i, (g, (p0, p1)) in enumerate(zip(gaya, rute_)):
        hj = g.pop("hj", None)
        d = Vector((p1[0] - p0[0], p1[1] - p0[1]))
        rz = math.atan2(d.x, -d.y)
        Q = T(f"Pengunjung{i}", (p0[0], p0[1], 0), rz, rambut="#141210", seed=970 + i, **g)
        if hj: P.hijab(Q, hj)
        f0 = a - 30 + i * 6
        # lewat celah pintu (|x| < 0,8 saat menyeberang y = 0): titik tengah di ambang
        xm = max(-0.7, min(0.7, (p0[0] + p1[0]) / 2))
        n0 = abs(p0[1]); n1 = abs(p1[1]); fm = f0 + int((b + 40 - f0) * n0 / (n0 + n1))
        jalan(Q, f0, fm, (p0[0], p0[1], 0), (xm, 0, 0), langkah=10)
        jalan(Q, fm + 1, b + 40, (xm, 0, 0), (p1[0], p1[1], 0), langkah=10)
    cam("6a", (0.6, -9.5, 0.75), (0.0, 0.0, 2.3), 28, keys_loc=[(1.0, (0.5, -8.3, 0.8))], goyang=0.001)
