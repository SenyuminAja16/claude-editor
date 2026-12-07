"""Set J — pintu ganda SMA bata di Indianapolis, siang musim semi 1908 (5g). Satuan meter. Klaim 11–12 (pemasangan pertama di SMA).

Dinding bata di y 0 dengan pintu ganda (x −1…1, tinggi 2,4) + jendela atas (transom); dua daun berpalang melintang, membuka KE LUAR (−Y).
Dalam (y > 0): lorong sekolah papan kayu, gantungan mantel, jendela tinggi. Luar (y < 0): tangga batu pendek, halaman berumput,
pohon gundul berpucuk hijau, ayunan, langit cerah. Murid generik (anak HANYA dari belakang — kamera di dalam lorong):
anak terdepan mendorong palang dengan kedua tangan, daun mengayun keluar, cahaya halaman masuk, murid berlarian keluar.
Merek alat tidak ditampilkan. Kartu "PATEN · 1908" → "DIJUAL · 1910" = HTML.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import pintu as PT

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.1)
OBJ = {}
rr = random.Random(1908)
W = 1.0
H = 2.4


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun_dunia():
    Langit("#9ac8f0", "#b8d8f4", "#d8e8f4", 1.4)
    bata = mat_textured("bata_sekolah", "#8a3a2a", "#7a3222", "cloth", 22, rough=0.9)
    for nm, sz, lc in (("dinding_k", (6, 0.4, 5), (-4.1, 0, 2.5)), ("dinding_n", (6, 0.4, 5), (4.1, 0, 2.5)), ("dinding_a", (2.2, 0.4, 1.9), (0, 0, H + 0.6 + 0.95))):
        G(box(nm, sz, lc, bata, bevel=0), 0.01)
    batu = M_("batu_ambang", "#c8c0b0", rough=0.8)
    G(box("ambang_atas", (2.4, 0.45, 0.18), (0, 0, H + 0.62), batu, bevel=0.01), 0.006)
    box("transom", (2.0, 0.06, 0.5), (0, 0, H + 0.3), mat("transom_kaca", "#d8e8f0", emit="#e8f2ff", strength=1.2), bevel=0)
    G(box("transom_kisi", (0.04, 0.08, 0.5), (0, 0, H + 0.3), M_("kisi_putih", "#e4ddd0"), bevel=0), 0.002)
    # pintu ganda: daun kanan-luar (rotz π) + daun kiri (dicerminkan)
    hijau = "#2f4a2a"
    A = PT.pintu_darurat("pintuA", (0.5, 0, 0), math.pi, w=W, h=H, warna=hijau, kaca=True, pengatup=False)
    B = PT.pintu_darurat("pintuB", (-0.5, 0, 0), math.pi, w=W, h=H, warna=hijau, kaca=True, pengatup=False)
    B["root"].scale = (-1, 1, 1)
    OBJ["A"], OBJ["B"] = A, B
    # dalam: lorong
    G(box("lantai_dalam", (5, 9, 0.1), (0, 4.5, -0.05), mat_textured("lantai_sekolah", "#8a6a42", "#7a5a36", "wood", 3, rough=0.55), bevel=0))
    dd = mat_textured("dinding_lorong", "#d8cca8", "#c8bc98", "cloth", 6, rough=0.85)
    lis = mat_textured("lambri", "#6a4a2a", "#5a3e22", "wood", 3, rough=0.5)
    for sx in (-1, 1):
        box("lorong_dinding", (0.1, 9, 3.4), (sx * 2.2, 4.5, 1.7), dd, bevel=0)
        G(box("lorong_lambri", (0.12, 9, 1.0), (sx * 2.17, 4.5, 0.5), lis, bevel=0), 0.004)
        for k in range(7):
            y = 1.2 + k * 0.5
            G(rod("gantungan", (sx * 2.15, y, 1.45), (sx * 2.0, y, 1.52), 0.012, M_("besi_gantungan", "#2a2a2a", metal=0.6)), 0.001)
            if k % 2 == 0:
                G(P._lumpy(sphere("mantel_gantung", 0.14, (sx * 2.05, y, 1.25), M_("mantel_anak", ("#5a3a2a", "#3a4a5a", "#6a2a2a")[k % 3], rough=0.9), scale=(0.5, 1, 1.8), seg=12),
                           kuat=0.03, skala=0.1, seed=k), 0.003)
        box("jendela_lorong", (0.05, 1.2, 1.4), (sx * 2.14, 6.0, 2.1), mat("jendela_lorong", "#e8f0ff", emit="#e8f0ff", strength=1.0), bevel=0)
    box("plafon", (5, 9, 0.1), (0, 4.5, 3.4), M_("plafon_putih", "#e8e4dc"), bevel=0)
    box("dinding_ujung", (5, 0.1, 3.4), (0, 9, 1.7), dd, bevel=0)
    lampu("isi_lorong", "AREA", 160, "#f4ead8", (0, 5, 3.2), ukuran=3.0)
    # luar: tangga, halaman, pohon, ayunan
    G(box("tangga1", (3.0, 0.4, 0.15), (0, -0.4, -0.075), batu, bevel=0.01), 0.006)
    G(box("tangga2", (3.4, 0.4, 0.15), (0, -0.8, -0.225), batu, bevel=0.01), 0.006)
    G(box("halaman", (40, 30, 0.1), (0, -16, -0.35), mat_textured("rumput", "#7aa84a", "#6a983e", "cloth", 30, rough=0.95), bevel=0))
    G(box("jalan_setapak", (2.0, 14, 0.02), (0, -8, -0.29), M_("kerikil_setapak", "#c8b898", rough=0.95), bevel=0), 0.003)
    kayu_p = M_("batang_pohon", "#4a3424", rough=0.9)
    daun = M_("pucuk_hijau", "#9ac85a", rough=0.8)
    for k, (x, y) in enumerate(((-5.0, -6.0), (4.5, -8.0), (-2.5, -14.0), (6.5, -15.0))):
        G(rod("pohon", (x, y, -0.3), (x, y, 4.0), 0.18, kayu_p), 0.006)
        for j in range(6):
            a_ = j * 1.05; h_ = 2.6 + (j % 3) * 0.6
            G(rod("dahan", (x, y, h_), (x + math.cos(a_) * 1.4, y + math.sin(a_) * 1.0, h_ + 1.2), 0.06, kayu_p), 0.003)
            G(sphere("pucuk", 0.45, (x + math.cos(a_) * 1.4, y + math.sin(a_) * 1.0, h_ + 1.3), daun, seg=10), 0.003)
    ay = M_("besi_ayunan", "#5a5a5e", metal=0.6, rough=0.4)
    for x in (2.2, 4.6):
        G(rod("ayunan_kaki", (x, -6.6, -0.3), (x, -6.0, 2.4), 0.05, ay), 0.003)
        G(rod("ayunan_kaki", (x, -5.4, -0.3), (x, -6.0, 2.4), 0.05, ay), 0.003)
    G(rod("ayunan_palang", (2.2, -6.0, 2.4), (4.6, -6.0, 2.4), 0.05, ay), 0.003)
    for x in (2.9, 3.9):
        for d in (-0.2, 0.2): G(rod("ayunan_tali", (x + d, -6.0, 2.4), (x + d, -6.0, 0.4), 0.01, ay), 0.001)
        G(box("ayunan_dudukan", (0.5, 0.2, 0.04), (x, -6.0, 0.4), M_("dudukan_kayu", "#8a5a32"), bevel=0.01), 0.002)
    box("langit_jauh", (60, 0.1, 30), (0, -30, 10), mat("langit_cerah", "#bfe0ff", emit="#c8e4ff", strength=1.4), bevel=0)
    sun = lampu("matahari_luar", "SUN", 4.0, "#fff4e0", (0, -5, 10)); sun.rotation_euler = (math.radians(-50), 0, math.radians(15))
    # cahaya halaman yang masuk saat pintu terbuka
    a, b, _ = RANGE["5g"]
    fb = a + 30
    lm = lampu("cahaya_masuk", "AREA", 0.0, "#fff4e0", (0, -0.6, 1.4), ukuran=2.0); arahkan(lm, (0, 4, 0.2))
    kunci(lm.data, "energy", [(1, 0.0), (fb - 2, 0.0), (fb + 14, 250.0)])


def murid(i, loc, rz):
    laki = i % 2 == 0
    Q = T(f"Murid{i}", loc, rz, tinggi=0.92, kulit=("#f0c8a8", "#e8bc98", "#d8a882")[i % 3],
          baju=("#3a4a6a", "#e8e2d4", "#5a3a2a", "#f0e8d8", "#2a3a2a", "#e0d0e0")[i % 6],
          celana=("#3a3428" if laki else "#3a2a3a"), rambut=("#3a2a1e", "#c89a5a", "#1a1410")[i % 3],
          gaya_rambut="short" if laki else "bun", seed=1908 + i)
    if laki:
        cap = M_("topi_pet_anak", ("#4a4038", "#3a3a4a")[i % 2], rough=0.75)
        G(sphere(f"murid_pet{i}", 0.3, (0, 0.02, 0.24), cap, scale=(1.05, 1.08, 0.55), parent=Q["head"], seg=20, cut=lambda v: v.z < 0), 0.004)
        G(box(f"murid_pet_lidah{i}", (0.34, 0.22, 0.03), (0, -0.33, 0.22), cap, parent=Q["head"], bevel=0.02), 0.003)
    else:
        rok = mat_textured("rok_panjang%d" % i, ("#5a2a3a", "#2a3a5a", "#4a3a2a")[i % 3], ("#4a2230", "#22304a", "#3e3022")[i % 3], "cloth", 14, rough=0.9)
        G(cyl(f"murid_rok{i}", 0.25, 0.37, (0, 0, 0.335), rok, r2=0.16, parent=Q["body"], seg=24), 0.004)
    bk = G(box(f"murid_buku{i}", (0.16, 0.05, 0.2), (0, 0, 0), M_("buku_tali", ("#6a2a1a", "#2a4a3a", "#3a3a6a")[i % 3], rough=0.6), bevel=0.01), 0.002)
    scn.frame_set(scn.frame_current); bpy.context.view_layer.update(); U.pegang(Q, "L", bk, dz=-0.1)
    return Q


def bangun_tokoh():
    a, b, _ = RANGE["5g"]
    A, B = OBJ["A"], OBJ["B"]
    fp = a + 24
    # anak terdepan (dorong daun A) & anak kedua (dorong daun B)
    Q0 = murid(0, (0.5, 2.2, 0), 0.0)
    Q1 = murid(1, (-0.55, 2.6, 0), 0.0)
    jalan(Q0, a, fp - 4, (0.5, 2.2, 0), (0.48, 0.55, 0), langkah=6, lengan=False)
    jalan(Q1, a + 2, fp - 2, (-0.55, 2.6, 0), (-0.5, 0.58, 0), langkah=6, lengan=False)
    for Q, D, f in ((Q0, A, fp), (Q1, B, fp + 3)):
        for s, dx in (("R", -0.25), ("L", 0.25)):
            p = PT.titik_palang(D, 0, dx=dx, dy=-0.14)
            P.raih(Q, s, tuple(p), f - 6, dur=6, ujung=(0, 0, -0.04), spine=(0.2, 0, 0))
        PT.tekan_palang(D, f + 1)
        PT.buka(D, [(f + 2, 0), (f + 16, 80), (f + 22, 88)])
        pose(Q, f + 6, dur=8, shL=(-1.5, 0.1, 0), shR=(-1.5, 0.1, 0), elL=0.1, elR=0.1, spine=(0.25, 0, 0))
        pose(Q, f + 16, dur=8, shL=(0, 0.05, 0), shR=(0, 0.05, 0), elL=0, elR=0, spine=(0.1, 0, 0))
    jalan(Q0, fp + 18, fp + 34, (0.48, 0.55, 0), (0.45, -0.95, -0.3), langkah=6, lengan=True)
    jalan(Q0, fp + 35, fp + 70, (0.45, -0.95, -0.3), (0.9, -4.2, -0.3), langkah=6, lengan=True)
    jalan(Q1, fp + 22, fp + 38, (-0.5, 0.58, 0), (-0.45, -0.95, -0.3), langkah=6, lengan=True)
    jalan(Q1, fp + 39, fp + 74, (-0.45, -0.95, -0.3), (-1.0, -4.0, -0.3), langkah=6, lengan=True)
    # murid lain berlarian menyusul
    for i in range(2, 7):
        x0 = (-1.3, 1.25, -0.9, 0.95, 0.05)[i - 2]; y0 = 2.0 + (i - 2) * 0.38
        Q = murid(i, (x0, y0, 0), 0.0)
        f0 = a + 4 + i * 4
        jalan(Q, f0, fp + 6, (x0, y0, 0), (x0 * 0.6, 1.2 + (i - 2) * 0.35, 0), langkah=6, lengan=True)
        p1 = (x0 * 0.6, 1.2 + (i - 2) * 0.35, 0); xp = max(-0.6, min(0.6, x0 * 0.5))
        f1 = fp + 22 + i * 5
        jalan(Q, f1, f1 + 22, p1, (xp, 0.5, 0), langkah=6, lengan=True)
        jalan(Q, f1 + 23, f1 + 40, (xp, 0.5, 0), (xp, -0.95, -0.3), langkah=6, lengan=True)
        jalan(Q, f1 + 41, f1 + 80, (xp, -0.95, -0.3), (x0 * 1.6 + rr.uniform(-1, 1), -5.0, -0.3), langkah=6, lengan=True)


def bangun_kamera():
    cam("5g", (0.3, 6.6, 1.75), (0.0, -1.0, 0.95), 30, keys_loc=[(1.0, (0.25, 5.6, 1.65))], goyang=0.0012)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
