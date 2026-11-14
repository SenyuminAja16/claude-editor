"""Set A — pantai Rodrigues, pagi 27 Agustus 1883 (2a–2d). Satuan meter.

Darat di −Y, laut di +Y (cakrawala). Nelayan menarik pukat pantai (tali di bahu, menghadap darat, mundur pelan),
anak-anak di perahu cadik, anjing berlari, camar. Saat dentum terdengar (2b) mereka berhenti satu per satu dan
menoleh ke laut; nelayan tua menaungi mata (2c); cakrawala kosong (2d).
Nelayan Rodrigues digambar generik (warga tanpa nama, storyboard "Warga").
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=60, bloom_kuat=0.35, bloom_ambang=1.2)
PANTAI = dict(y_darat=-55.0, y_laut=14.0, z_darat=1.1, z_laut=-0.9)
zp = lambda y: z_pantai(y, **PANTAI)
TALI_X = -3.0                     # tali pukat sejajar Y di x ini (di atas bahu kanan nelayan)
tali_z = lambda y: zp(y) + 0.98
W = Vector((TALI_X + 0.3, 9.0, -0.05))     # ujung tali di laut


def bangun_dunia():
    L = Langit("#f4e6c8", "#a8d0ea", "#5a9ad4", 1.1); OBJ["langit"] = L
    matahari("matahari", 3.6, "#fff2dc", (math.radians(90 - 32), 0, math.radians(-40 + 90)), sudut=0.03)
    PU.laut("laut", pusat=(0, 120), spasial=60, ulang=9, resolusi=12, warna="#1f7486", warna_jauh="#1a6072", tinggi=0.25,
            angin=8, pilin=0.8, z=-0.05)
    pantai("pantai", -90, 90, PANTAI["y_darat"], PANTAI["y_laut"], PANTAI["z_darat"], PANTAI["z_laut"], seed=2, kasar=0.06)
    deret_bukit("bukit", -260, 260, -150, 9, tinggi=(18, 40), lebar=(50, 90), warna="#4a7a3e", seed=5)
    r = random.Random(4)
    for i in range(18):
        x = -80 + i * 9.5 + r.uniform(-2, 2); y = -30 - r.uniform(0, 14)
        palem(f"palem{i}", x, y, zp(y) - 0.1, r.uniform(7, 11), i)
    for i, (x, y, rz) in enumerate(((-24, -36, 0.15), (-8, -39, -0.1), (14, -37, 0.08), (30, -41, -0.2))):
        rumah_kampung(f"gubuk{i}", x, y, zp(y), s=0.85, rz=rz, dinding="#9a7a52", atap="#7a6a3a")
    # jaring dijemur di antara dua tiang, keranjang ikan
    for x in (-15.0, -10.5):
        cyl("tiang_jaring", 0.07, 2.3, (x, -26, zp(-26) + 1.1), kayu_gelap(), bevel=0)
    jr = box("jaring_jemur", (4.4, 0.04, 1.5), (-12.75, -26, zp(-26) + 1.35), mat_textured("jaring", "#4a3a2a", "#2a2018", "cloth", 30, rough=0.95),
             bevel=0)
    G(jr, 0.01)
    for i, (x, y) in enumerate(((-17, -23), (-16.3, -23.4), (6, -21), (6.7, -21.3))):
        G(cyl(f"keranjang{i}", 0.3, 0.35, (x, y, zp(y) + 0.17), mat_textured("anyaman", "#c9a465", "#9a7a44", "cloth", 30), r2=0.34), 0.01)
    # perahu cadik: satu ditarik ke pasir, satu di air dangkal dengan anak-anak
    p1 = PU.perahu_nelayan("cadik_pasir", warna="#7a5a3a", pita="#e8d8b0", panjang=6.0)
    p1.location = (9, -16, zp(-16) - 0.05); p1.rotation_euler = (0, 0, 1.3)
    p2 = PU.perahu_nelayan("cadik_air", warna="#3a6a8a", pita="#e8c23a", panjang=6.0)
    p2.location = (-11, -3.5, -0.02); p2.rotation_euler = (0, 0, 0.35); OBJ["cadik"] = p2
    PU.bergoyang(p2, amp_rot=(0.03, 0.015, 0.02), amp_z=0.06, periode=60)
    # pelampung jaring di laut + tali pukat
    for i in range(14):
        a = i / 13
        sphere(f"pelampung{i}", 0.12, (W.x - 10 + 20 * a, W.y + 2 + 5 * math.sin(a * math.pi), 0.02), mat("pelampung", "#e8b23a", rough=0.5), seg=10)
    piv = empty("tali_pukat", (0, 0, 0))
    TL = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
    A_ = Vector((TALI_X + 0.27, -18.7, tali_z(-18.7))); B_ = Vector((TALI_X + 0.27, -10.6, tali_z(-10.6)))
    rod("tali_pukat_bahu", tuple(A_), tuple(B_), 0.025, TL, parent=piv)
    rod("tali_pukat_laut", tuple(B_), tuple(W), 0.025, TL, parent=piv)
    OBJ["tali"] = piv
    # anjing & camar
    OBJ["anjing"] = hewan("anjing", (-16, -19, zp(-19)), 0.0, "anjing", warna="#c08a4a")
    burung("camar", 7, (0, 10), 30, 14, F0 - 30, F1 + 30, seed=3)


NELAYAN = [("tua", -11.0), ("n1", -13.0), ("n2", -15.0), ("n3", -17.0)]
JEDA = {"n1": 0, "n3": 5, "n2": 11, "tua": 15}                     # berhenti selisih 0,2–0,6 dtk (tua paling akhir)
FM = lambda: K("2b", "menoleh") - 10


def bangun_tokoh():
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    t("tua", "NelayanTua", (TALI_X, -11, zp(-11)), kulit="#6e4628", baju="#e6dcc4", celana="#5a4a3a", rambut="#d8d4cc", jenggot="#d8d4cc",
      kumis="#d8d4cc", alis="#d8d4cc", topi="straw", seed=41)
    t("n1", "Nelayan1", (TALI_X, -13, zp(-13)), kulit="#5a3a26", baju="#c45a3a", celana="#3a3a44", seed=42)
    t("n2", "Nelayan2", (TALI_X, -15, zp(-15)), kulit="#7a5034", baju="#e8e2d2", celana="#2c3550", topi="straw", seed=43)
    t("n3", "Nelayan3", (TALI_X, -17, zp(-17)), kulit="#4e3222", baju="#3a6a8a", celana="#4a3a2a", seed=44)
    pr = OBJ["cadik"]
    t("anak1", "AnakCadik1", (-1.2, 0, 0.05), rz=0.4, parent=pr, kulit="#5e3a24", baju="#e8c23a", celana="#2a2a2a", tinggi=0.7, seed=45)
    t("anak2", "AnakCadik2", (1.0, 0, 0.05), rz=-0.6, parent=pr, kulit="#6e4628", baju="#e8e2d2", celana="#3a6a8a", tinggi=0.66, seed=46)


def tarik(Pp, x, y0, y1, f0, f1):
    """Mundur pelan sambil menarik tali di bahu kanan (tangan di tali, badan condong ke depan)."""
    jalan(Pp, f0, f1, (x, y0, zp(y0)), (x, y1, zp(y1)), langkah=14, ayun=0.25, lengan=False)
    awal = {"L": None, "R": None}
    for f in range(f0, f1 + 1, 6):
        u = (f - f0) / max(1, f1 - f0); y = y0 + (y1 - y0) * u; z = zp(y)
        for s, dy, dx in (("R", -0.28, 0.27), ("L", -0.34, 0.1)):
            tgt = Vector((x + dx, y + dy, tali_z(y + dy) - (0.04 if s == "L" else 0.0)))
            p, _ = ik(Pp, s, tgt, f, (0, -0.02, -0.06), awal[s]); awal[s] = p
            pose(Pp, f - (1 if f == f0 else 6), dur=1 if f == f0 else 6, overshoot=0, tahan=f != f0,
                 **{"sh" + s: (p[0], p[1], 0), "el" + s: p[2]})
    return awal


SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_2a():
    """Pagi di teluk: nelayan menarik pukat, anak-anak di perahu cadik, anjing berlari."""
    n = "2a"; a, b, _ = RANGE[n]
    lean = dict(spine=(0.28, 0, 0))
    atur(n, **{k: dict(loc=(TALI_X, y, zp(y)), rz=0.0, pose=lean, ekspr="fokus" if k != "tua" else "netral") for k, y in NELAYAN},
         anak1=dict(loc=(-1.2, 0, 0.05), rz=0.4, pose=dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45), ekspr="senyum"),
         anak2=dict(loc=(1.0, 0, 0.05), rz=-0.6, ekspr="senyum"))
    for i, (k, y) in enumerate(NELAYAN):
        tarik(TKH[k], TALI_X, y, y - 0.9, a, FM() + JEDA[k] - 2)
    a2 = TKH["anak2"]
    for j in range(3):                                                # anak melambai & tertawa
        pose(a2, a + 6 + j * 18, dur=6, shR=(-2.7, 0.35, 0.4 if j % 2 else -0.4), elR=0.3)
    bicara(TKH["anak1"], a + 10, b - 4, "senyum", buka=0.5, laju=6, seed=3)
    langkah_hewan(OBJ["anjing"], a, b + 20, (-16, -19.5, zp(-19.5)), (8, -18.0, zp(-18.0)), periode=10, ayun=0.7)
    cam(n, (14, -24, zp(-24) + 0.75), (-4, -10, zp(-10) + 1.6), 24, keys_tgt=[(1.0, (-8, -8, zp(-8) + 1.6))], goyang=0.0015)


@shot
def s_2b():
    """Dentum jauh: satu per satu nelayan berhenti, melepas tali, berbalik menatap laut."""
    n = "2b"; a, b, _ = RANGE[n]
    fm = FM()
    for k in list(TKH): HADIR[k].add(n)
    for k, y in NELAYAN:
        Pp = TKH[k]; f = fm + JEDA[k]
        pose(Pp, f, dur=6, overshoot=0.15, shL=(0, 0.05, 0), shR=(0, 0.05, 0), elL=0.15, elR=0.15, spine=(0, 0, 0))
        putar(Pp, f + 3, math.pi, dur=8)
        lihat(Pp, f + 8, yaw=0.0, pitch=-0.12, dur=8)
        ekspresi(Pp, f + 4, "kaget" if k != "tua" else "fokus", dur=5)
    kunci(OBJ["tali"], "location", [(1, (0, 0, 0)), (fm + 4, (0, 0, 0)), (fm + 12, (0, 0, -0.93))])
    for k in ("anak1", "anak2"):
        lihat(TKH[k], fm + 18, yaw=0.6 if k == "anak2" else -0.4, pitch=-0.1, dur=8)
        ekspresi(TKH[k], fm + 16, "kaget", dur=5)
    cam(n, (TALI_X - 1.6, -21.5, zp(-21.5) + 1.45), (TALI_X - 0.2, -13.5, zp(-13.5) + 1.3), 35, keys_loc=[(1.0, (TALI_X - 1.7, -21.2, zp(-21.2) + 1.45))],
        goyang=0.0015)


@shot
def s_2c():
    """Nelayan tua menyipit ke cakrawala, tangan menaungi dahi."""
    n = "2c"; a, b, _ = RANGE[n]
    for k in ("n1", "n2", "n3"):
        Pp = TKH[k]; HADIR[k].add(n)
    tua = TKH["tua"]; HADIR["tua"].add(n)
    # lengan kartun tak sampai ke dahi: menyipit sambil condong ke depan, tangan di pinggang
    pose(tua, a - 1, dur=1, overshoot=0, tahan=False, spine=(0.12, 0, 0), neck=(-0.05, 0, 0), shL=(0.25, 0.45, 0), elL=1.5, shR=(0.25, 0.45, 0), elR=1.5)
    ekspresi(tua, a - 1, "fokus", dur=1, kl=-0.55, an=-0.012)
    ekspresi(tua, K(n, "meriam") - 6, "khawatir", dur=10, kl=-0.75)
    lihat(tua, a + 30, yaw=-0.15, pitch=-0.08, dur=24)
    hy = tua["root"]; y = -11.9
    head = empty("fokus_2c", (0, -0.1, 0), tua["head"])
    cam(n, (TALI_X + 0.85, y + 2.5, zp(y) + 1.4), (TALI_X, y, zp(y) + 1.25), 50, keys_loc=[(1.0, (TALI_X + 0.78, y + 2.3, zp(y) + 1.39))],
        dof=(head, 2.8), goyang=0.0012)


@shot
def s_2d():
    """Cakrawala kosong, laut tenang, tak ada kapal (balik bahu nelayan tua)."""
    n = "2d"; a, b, _ = RANGE[n]
    for k in ("tua", "n1", "n2"): HADIR[k].add(n)
    y = -11.9
    cam(n, (TALI_X - 0.55, y - 1.4, zp(y) + 1.55), (TALI_X + 8, 400, 3.0), 28, keys_loc=[(1.0, (TALI_X - 0.6, y - 1.25, zp(y) + 1.55))], goyang=0.001)


def bangun():
    bangun_dunia()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    terapkan_tampil()
    laporan_ik()
