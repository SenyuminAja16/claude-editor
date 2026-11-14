"""Set K — kampung pesisir malam (31a–31b). Satuan meter. Tanpa orang.

Deretan rumah panggung di tepi air (laut di +Y, rumah menghadap laut). Pelita di jendela padam satu per satu
(31a: kamera bergeser pelan menyamping, 35 mm), 31b: pandangan lebih lebar, pelita terakhir padam (24 mm).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=60, bloom_kuat=0.6, bloom_ambang=0.9)
PANTAI = dict(y_darat=-50.0, y_laut=14.0, z_darat=1.0, z_laut=-0.9)
zp = lambda y: z_pantai(y, **PANTAI)

SUASANA = {
    "31a": (("#2e3e60", "#1a2640", "#0a0e1c", 0.9), 1.5),
    "31b": (("#2e3e60", "#1a2640", "#0a0e1c", 0.9), 1.5),
}


def atur_suasana():
    L = Langit(*SUASANA["31a"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    matahari("bulan", 1.1, "#9ab0e0", (math.radians(90 - 32), 0, math.radians(110 + 90)), sudut=0.02)
    per_shot(scn.view_settings, "exposure", {n: v[1] for n, v in SUASANA.items()})
    Ls = PU.laut("laut", pusat=(0, 200), spasial=60, ulang=9, resolusi=12, warna="#0e1a26", warna_jauh="#0a121c", tinggi=0.15, angin=4, z=-0.05)
    OBJ["laut"] = Ls
    sphere("bulan_bola", 14, (180, 900, 260), mat("bulan_m", "#e8ecf2", emit="#dfe6f2", strength=3.0), seg=32)
    r = random.Random(31); BT = mat("bintang", "#ffffff", emit="#ffffff", strength=4.0)
    for i in range(160):
        az = r.uniform(-1.3, 1.3); el = r.uniform(0.12, 0.9); d = 1500
        sphere(f"bintang{i}", r.uniform(0.8, 1.8), (d * math.sin(az) * math.cos(el), d * math.cos(az) * math.cos(el), d * math.sin(el)), BT, seg=6)


def bangun_dunia():
    pantai("pantai", -200, 200, PANTAI["y_darat"], PANTAI["y_laut"], PANTAI["z_darat"], PANTAI["z_laut"], warna="#4a4a44", warna_basah="#34342e",
           seed=31, kasar=0.1)
    deret_bukit("bukit", -400, 400, -160, 10, tinggi=(25, 55), lebar=(60, 110), warna="#1e2a22", seed=32)
    r = random.Random(32); RUMAH = []
    x = -64.0
    while x < 66:
        y = r.uniform(1.0, 4.5); s = r.uniform(0.9, 1.1)
        jd = mat(f"pelita_k{len(RUMAH)}", "#ffd8a0", rough=0.3, emit="#ffb25a", strength=6.0)
        root, jds = rumah_kampung(f"rumah{len(RUMAH)}", x, y, -0.6, s=s, rz=math.pi + r.uniform(-0.15, 0.15), dinding=r.choice(["#6a5038", "#7a5a40"]),
                                  atap=r.choice(["#5a4a30", "#6a5a3a"]), panggung=2.0, jendela=jd)
        # pelita: cahaya di balik jendela (keluar lewat jendela ke arah laut)
        lp = lampu(f"pelita_l{len(RUMAH)}", "POINT", 18.0, "#ffb25a", (0, 0, 0), ukuran=0.15, parent=root)
        lp.location = (0, -(1.8 * s + 0.5), 2.0 + 1.35 * s)
        RUMAH.append(dict(root=root, mat=jd, lampu=lp, x=x))
        # titian ke darat
        box(f"titian{len(RUMAH)}", (0.8, 6.0, 0.08), (x + 1.4, y - 4.8, 1.3), kayu_gelap(), bevel=0)
        x += r.uniform(7.5, 10.5)
    OBJ["rumah"] = RUMAH
    for i in range(16):
        x = -150 + i * 20 + r.uniform(-4, 4); y = -10 - r.uniform(0, 10)
        _, m = palem(f"palem{i}", x, y, zp(y) - 0.1, r.uniform(8, 12), 120 + i, warna_daun="#1e3a22")
        goyang_pohon(m, F0, F1, kuat=0.015, periode=80, fase=i)
    for i in range(7):
        p = PU.perahu_nelayan(f"perahu{i}", warna=["#2a4a6a", "#6a2a22", "#2a5a3a", "#8a7a2a", "#2a3a4a", "#5a3a2a", "#3a4a5a"][i], pita="#a8a8a0",
                              panjang=5.0)
        p.location = (-55 + i * 17 + r.uniform(-3, 3), 9 + r.uniform(0, 5), -0.02); p.rotation_euler = (0, 0, r.uniform(-0.4, 0.4))
        PU.bergoyang(p, amp_rot=(0.02, 0.015, 0), amp_z=0.05, periode=90, fase=i, langkah=8)


def padam(R, f, kedip=True):
    """Pelita berkedip dua kali lalu padam di frame f."""
    bs = R["mat"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; ld = R["lampu"].data
    seq = [(f - 14, 1.0), (f - 10, 0.35), (f - 8, 0.95), (f - 4, 0.2), (f - 2, 0.7), (f, 0.0)] if kedip else [(f - 6, 1.0), (f, 0.0)]
    for g, u in [(1, 1.0)] + seq:
        bs.default_value = 6.0 * u; bs.keyframe_insert("default_value", frame=g)
        ld.energy = 18.0 * u; ld.keyframe_insert("energy", frame=g)
    R["_padam"] = f


# ---------------------------------------------------------------- shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_31a():
    """Pelita di jendela rumah-rumah panggung padam satu per satu; kamera bergeser pelan menyamping."""
    n = "31a"; a, b, _ = RANGE[n]
    RM = OBJ["rumah"]; r = random.Random(7)
    sisa = sorted(RM, key=lambda R: abs(R["x"] - 4.0))[:2]                 # dua terakhir padam di 31b
    urut = [R for R in RM if R not in sisa]
    urut.sort(key=lambda R: R["x"] + r.uniform(-14, 14))                 # kira-kira mengikuti arah kamera
    f = a + 30; jarak = (b - 10 - f) / max(1, len(urut) - 1)
    for i, R in enumerate(urut):
        padam(R, int(f + i * jarak + r.uniform(-6, 6)), kedip=i % 3 != 1)
    OBJ["sisa"] = sisa
    c, rg, tg = cam(n, (-34, 32, 3.2), (-30, 2, 3.4), 35, goyang=0.0008)
    kunci(rg, "location", [(a, (-34, 32, 3.2)), (b, (22, 32, 3.2))], interp="LINEAR")
    kunci(tg, "location", [(a, (-30, 2, 3.4)), (b, (26, 2, 3.4))], interp="LINEAR")


@shot
def s_31b():
    """Lebih lebar: pelita terakhir padam."""
    n = "31b"; a, b, _ = RANGE[n]
    s1, s2 = OBJ["sisa"]
    padam(s1, a + 30, kedip=False)
    padam(s2, K(n, "besar") + 4, kedip=True)
    c, rg, tg = cam(n, (2, 58, 6.5), (2, 0, 3.5), 24, goyang=0.0006)
    kunci(rg, "location", [(a, (2, 58, 6.5)), (b, (2, 62, 6.8))], interp="LINEAR")


def bangun():
    atur_suasana()
    bangun_dunia()
    for fn in SHOT_FN: fn()
    terapkan_tampil()
    laporan_ik()
