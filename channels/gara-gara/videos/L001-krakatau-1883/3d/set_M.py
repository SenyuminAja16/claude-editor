"""Set M — New York, akhir November 1883 (34m, 35b). Satuan meter.

Jalan berbatu di antara deret rumah bata cokelat, lampu gas menyala. Ujung jalan (+X) = barat, langitnya merah menyala.
Kereta pemadam uap ditarik dua kuda melaju ke +X lalu melambat; pemadam & warga di trotoar menatap langit barat.
Kamera 24 mm mengikuti kereta dari samping (35b). 34m (v2, pembuka adegan "di belahan bumi lain"): jalan sepi lebar, warga & pemadam
di trotoar menatap langit barat yang merah; kamera mendongak pelan dari jalan ke langit. Kereta belum datang (masih di luar bingkai).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=50, bloom_kuat=0.55, bloom_ambang=0.95)
SUASANA = {"34m": (("#ff4a2a", "#8a2a30", "#1a1020", 1.2), 0.3), "35b": (("#ff4a2a", "#8a2a30", "#1a1020", 1.2), 0.35)}


def atur_suasana():
    L = Langit(*SUASANA["35b"][0]); OBJ["langit"] = L
    matahari("cahaya_merah", 1.1, "#ff6a3a", (math.radians(90 - 6), 0, math.radians(0 + 90)), sudut=0.2)
    per_shot(scn.view_settings, "exposure", {n: v[1] for n, v in SUASANA.items()})
    for o in awan("awan_merah", (1000, 0, 160), 1400, n=10, warna="#ff6a4a", seed=5, tinggi=0.2, emit=1.4): pass
    for o in awan("awan_merah2", (800, -200, 260), 900, n=7, warna="#c83a3a", seed=6, tinggi=0.2, emit=0.9): pass


def bangun_kota():
    box("jalan_batu", (300, 40, 0.2), (0, 0, -0.1), mat_textured("batu_jalan", "#5a524c", "#3e3834", "planks", 0.35, rough=0.8), bevel=0)
    for sy in (-1, 1):
        box("trotoar", (300, 3.2, 0.2), (0, sy * 6.6, 0.1), mat("trotoar_ny", "#7a746c", rough=0.9), bevel=0.02)
    r = random.Random(35); JK = mat("jendela_ny", "#ffd8a0", rough=0.3, emit="#ffb46a", strength=2.5); JG = mat("kaca_gelap", "#2a2e36")
    WARNA = ["#7a4a36", "#6a3e2e", "#8a5640", "#5e3a2c"]
    for sy, rz in ((1, 0.0), (-1, math.pi)):
        x = -110.0
        while x < 110:
            s = r.uniform(0.95, 1.05)
            ro, jd = rumah_bata(f"bata{sy}_{int(x)}", x, sy * 14.4, 0.2, s=s, rz=rz, lantai=r.choice((3, 4, 4)), warna=r.choice(WARNA))
            for j in jd:
                if r.random() < 0.35: j.data.materials[0] = JK
            x += 6.5 * s + 0.1
    LG = mat("lampu_gas", "#ffe6b0", rough=0.2, emit="#ffc070", strength=8.0); BS = mat("besi_hitam", "#222224", rough=0.5)
    for i, x in enumerate(range(-90, 100, 16)):
        for sy in (-1, 1):
            cyl(f"tiang_gas{i}{sy}", 0.07, 3.6, (x, sy * 5.4, 1.8), BS, bevel=0)
            box(f"lampu_gas{i}{sy}", (0.32, 0.32, 0.45), (x, sy * 5.4, 3.8), LG, bevel=0.03)
            if abs(x) < 50:
                lampu(f"lampu_gas_l{i}{sy}", "POINT", 120.0, "#ffb860", (x, sy * 5.4, 3.75), ukuran=0.2)
    burung("merpati", 8, (0, 20), 30, 22, F0 - 30, F1 + 30, seed=35, warna="#2a2224", besar=0.3)


def bangun_tokoh():
    KR = kereta_pemadam("pemadam", (-40, -1.2, 0), rz=0.0); OBJ["kereta"] = KR
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    PM = dict(kulit="#e6b896", baju="#1e2a44", celana="#1e2028", topi="captain", warna_topi="#1a1a1e")
    t("kusir", "PemadamKusir", (1.2, 0, 1.34), math.pi / 2, parent=KR["root"], seed=111, kumis="#5a3a22", **PM)
    t("belakang", "PemadamBelakang", (-1.35, 0.35, 1.45), math.pi / 2, parent=KR["root"], seed=112, **PM)
    t("pm1", "Pemadam1", (0, 0, 0), seed=113, jenggot="#6a4a2a", **PM)
    t("pm2", "Pemadam2", (0, 0, 0), seed=114, **PM)
    t("warga1", "WargaNY1", (0, 0, 0), kulit="#e6b896", baju="#4a3a32", celana="#2a2a2e", topi="captain", warna_topi="#2a2a2e", seed=115)
    t("warga2", "WargaNY2", (0, 0, 0), kulit="#eac0a0", baju="#6a2a3a", celana="#6a2a3a", sarung="#6a2a3a", gaya_rambut="bun", rambut="#8a5a2a", seed=116)
    t("warga3", "WargaNY3", (0, 0, 0), kulit="#e6b896", baju="#3a4a3a", celana="#2a2a2e", tinggi=0.7, rambut="#8a6a3a", seed=117)


SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_34m():
    """Pembuka New York: jalan lebar di bawah langit merah, orang-orang di trotoar mendongak; kamera naik pelan ke langit."""
    n = "34m"; a, b, _ = RANGE[n]
    # orang di trotoar kanan dekat kamera (QA v2: di x 10–15 terlalu jauh & gelap, tak terlihat); menghadap barat (+X) & mendongak
    atur(n, pm1=dict(loc=(1.5, 5.4, 0.2), rz=math.pi / 2 - 0.25, lihat=(0.0, -0.45), ekspr="terpana"),
         warga1=dict(loc=(0.2, 5.9, 0.2), rz=math.pi / 2 - 0.35, lihat=(0.0, -0.4), ekspr="terpana"),
         warga2=dict(loc=(4.0, 5.6, 0.2), rz=math.pi / 2 - 0.2, lihat=(0.0, -0.35), ekspr="khawatir"),
         warga3=dict(loc=(4.15, 6.05, 0.2), rz=math.pi / 2 - 0.3, lihat=(0.0, -0.5), ekspr="terpana"))
    lihat(TKH["warga1"], a + int((b - a) * 0.4), yaw=0.2, pitch=-0.3, dur=14)                     # menoleh ke tetangga, lalu ke langit lagi
    lihat(TKH["warga1"], a + int((b - a) * 0.7), yaw=0.0, pitch=-0.45, dur=14)
    c, rg, tg = cam(n, (-14, -3.5, 1.7), (20, 2.0, 3.0), 24, goyang=0.0012)
    kunci(rg, "location", [(a, (-14, -3.5, 1.7)), (b, (-11.5, -3.3, 2.1))])
    kunci(tg, "location", [(a, (20, 2.0, 3.0)), (b, (40, 3.0, 16.0))])


@shot
def s_35b():
    """Kereta pemadam melaju di bawah langit merah; pemadam & warga menatap ke barat."""
    n = "35b"; a, b, _ = RANGE[n]
    KR = OBJ["kereta"]; r = KR["root"]
    x0, x1, xs = -40.0, -6.0, 4.0                         # laju penuh lalu melambat & berhenti
    fm = a + int((b - a) * 0.62)
    kunci(r, "location", [(a - 20, (x0 - 8, -1.2, 0)), (fm, (x1, -1.2, 0)), (b - 6, (xs, -1.2, 0))])
    for fc in r.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "BEZIER"
    putar_roda(KR["roda"][:2], 0.85, a - 20, b - 6, xs - x0 + 8)
    putar_roda(KR["roda"][2:], 0.6, a - 20, b - 6, xs - x0 + 8)
    for i, H in enumerate(KR["kuda"]):
        langkah_hewan(H, a - 20, b - 8, periode=9 + i, ayun=0.7)
    asap_lingkar(KR["asap"], a - 20, b, -0.7, 3.9, dx=-3.5, dz=2.8, per=26, s0=0.25, s1=1.4)
    duduk = dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45, shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0), elL=0.7, elR=0.7)
    atur(n, kusir=dict(loc=(1.2, 0, 1.34), rz=math.pi / 2, pose=duduk, ekspr="tegang"),
         belakang=dict(loc=(-1.35, 0.35, 1.45), rz=math.pi / 2, pose=dict(shR=(-2.4, 0.3, 0), elR=0.5), lihat=(0.5, -0.35), ekspr="takut"),
         pm1=dict(loc=(12.0, 5.3, 0.2), rz=math.pi / 2 - 0.45, lihat=(0.0, -0.4), ekspr="terpana"),
         pm2=dict(loc=(13.4, 3.6, 0.0), rz=math.pi / 2 - 0.25, lihat=(0.0, -0.45), ekspr="takut", pose=dict(shR=(-2.5, 0.2, 0), elR=0.1)),
         warga1=dict(loc=(10.6, 5.8, 0.2), rz=math.pi / 2 - 0.6, lihat=(0.0, -0.4), ekspr="terpana"),
         warga2=dict(loc=(15.0, 5.6, 0.2), rz=math.pi / 2 - 0.3, lihat=(0.0, -0.35), ekspr="khawatir"),
         warga3=dict(loc=(15.15, 6.05, 0.2), rz=math.pi / 2 - 0.4, lihat=(0.0, -0.5), ekspr="terpana"))
    pose(TKH["kusir"], fm, dur=10, spine=(-0.2, 0, 0), shL=(-1.1, 0.1, 0), shR=(-1.1, 0.1, 0), elL=0.4, elR=0.4)    # menarik tali kekang
    lihat(TKH["kusir"], fm + 8, yaw=0.0, pitch=-0.35, dur=10); ekspresi(TKH["kusir"], fm + 8, "terpana", dur=8)
    raih(TKH["warga2"], "R", (15.15, 6.0, 0.92), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))           # tangan di bahu anak
    c, rg, tg = cam(n, (x0 - 6, -6.6, 1.9), (x0 + 2, 0, 2.6), 24, goyang=0.0018)
    kunci(rg, "location", [(a, (x0 - 4, -6.6, 1.9)), (fm, (x1 - 4, -6.6, 2.0)), (b, (xs - 1.0, -6.4, 2.1))])
    kunci(tg, "location", [(a, (x0 + 4, 0, 2.6)), (fm, (x1 + 6, 0, 3.4)), (b, (xs + 7, 2, 4.4))])


def bangun():
    atur_suasana()
    bangun_kota()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    terapkan_tampil()
    laporan_ik()
