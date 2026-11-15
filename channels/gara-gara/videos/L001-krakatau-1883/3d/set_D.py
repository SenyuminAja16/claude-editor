"""Set D — Pelabuhan Anyer, Minggu 26 Agustus 1883 siang (5c, 6a, 6b, 28a). Satuan meter.

Pantai Anyer menghadap ke barat (Selat Sunda): darat di −Y, laut di +Y = barat. Krakatau jauh di cakrawala barat
(+Y) dengan uap putih menjulang. Dermaga kayu panjang dari pantai (y −8) ke laut (y 85); Loudon merapat di sisi +X
dermaga (haluan ke darat). Mercusuar putih di tanjung kiri (−X). Gudang beratap seng, pohon asam, kampung, pedati.
28a = keadaan 6a sesudah kapal merapat, kamera diam (memudar di komposisi).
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
PANTAI = dict(y_darat=-60.0, y_laut=20.0, z_darat=1.2, z_laut=-0.8)
zp = lambda y: z_pantai(y, **PANTAI)
PZ = 1.75                                  # lantai dermaga
SX, SY = 6.4, 40.0                         # kapal merapat (pusat), haluan ke −Y
KX, KY = -650.0, 4300.0                    # Krakatau di barat (+Y)


def ke_dunia(lx, ly, lz=0.0):
    """Titik lokal kapal → dunia saat merapat (rz = −90°)."""
    return Vector((SX + ly, SY - lx, lz))


def bangun_dunia():
    L = Langit("#f6ead2", "#a6cbe6", "#5b93cc", 1.15); OBJ["langit"] = L
    matahari("matahari", 4.2, "#fff4e0", (math.radians(90 - 62), 0, math.radians(200 + 90)), sudut=0.03)
    PU.laut("laut", pusat=(0, 150), spasial=80, ulang=9, resolusi=12, warna="#1f6a7c", warna_jauh="#1a5a6a", tinggi=0.3, angin=9, z=-0.05)
    pantai("pantai", -140, 140, PANTAI["y_darat"], PANTAI["y_laut"], PANTAI["z_darat"], PANTAI["z_laut"], warna="#ddc9a0", seed=7, kasar=0.06)
    deret_bukit("bukit", -400, 400, -200, 10, tinggi=(30, 70), lebar=(60, 110), warna="#3f6a3a", seed=8)
    # tanjung + mercusuar (kiri), Krakatau berasap putih jauh di barat
    G(sphere("tanjung", 1.0, (-62, 66, -3.0), mat("tanjung_hijau", "#4a7a3e", rough=0.95), scale=(26, 20, 8), seg=28), 0.06)
    sphere("tanjung_batu", 1.0, (-50, 76, -1.0), mat("batu_karang", "#6a625a", rough=0.9), scale=(10, 7, 3), seg=16)
    mercusuar("mercusuar", -60, 66, 4.6, h=22)
    G(cyl("krakatau", 320, 150, (KX, KY, 30), mat("gunung_jauh", "#4a5a5a", rough=0.95), r2=60, seg=40, bevel=0), 2.0)
    m = mat("uap_putih", "#f2f0ea", rough=1.0)
    for o in PU.kolom_abu("uap_krakatau", (KX, KY, 160), 1300, 70, 260, n=16, m=m, seed=6, noise=(140, 10), garis=2.5): pass
    # dermaga + gudang + pohon asam + kampung + palem
    dermaga("dermaga", (0, -8), (0, 86), lebar=4.0, z=PZ)
    for x in (-17, 17): gudang(f"gudang{x}", x, -20, zp(-20), s=1.0)
    pohon("pohon_asam1", -30, -14, zp(-14), 9, 5.5, 1, warna="#3a6a30")
    pohon("pohon_asam2", 30, -26, zp(-26), 10, 6.0, 2, warna="#40703a")
    r = random.Random(9)
    for i in range(16):
        x = -110 + i * 14 + r.uniform(-3, 3)
        if abs(x) < 26: continue
        y = -32 - r.uniform(0, 14)
        rumah_kampung(f"rumah{i}", x, y, zp(y), s=r.uniform(0.85, 1.05), rz=r.uniform(-0.15, 0.15), dinding=r.choice(["#8d6a48", "#a88a62"]),
                      atap=r.choice(["#8a6a3a", "#a8432e"]))
    for i in range(14):
        x = -120 + i * 18 + r.uniform(-4, 4); y = -24 - r.uniform(0, 8)
        if abs(x) < 24: continue
        palem(f"palem{i}", x, y, zp(y) - 0.1, r.uniform(7, 11), 40 + i)
    for i, (x, y, rz) in enumerate(((-9, -3, 0.4), (-13, -1, 0.2), (12, -2, -0.3), (40, -5, 1.2), (46, -6, 1.4))):
        p = PU.perahu_nelayan(f"perahu{i}", warna=["#2f7fb8", "#c4402a", "#2f8a5a", "#e8c23a", "#3a6a8a"][i], pita="#f2f0ea", panjang=5.5)
        p.location = (x, y, max(-0.02, zp(y) - 0.05)); p.rotation_euler = (0, 0, rz)
    # peti & karung surat di dermaga
    KR = mat_textured("karung", "#c9b48a", "#a8915e", "cloth", 12)
    for i in range(6):
        sphere(f"karung_dermaga{i}", 1.0, (-1.0 + (i % 2) * 0.55, 30 + i * 0.5, PZ + 0.22), KR, scale=(0.32, 0.25, 0.22), seg=12)
    crate("peti_dermaga0", (1.2, 26, PZ + 0.4), 0.8, kayu(), kayu_gelap(), rot=(0, 0, 0.3))
    burung("camar", 5, (0, 40), 30, 18, F0 - 30, F1 + 30, seed=8)


def bangun_kapal():
    KP = PU.kapal_uap("loudon", lentera=False, garis_tepi=0.028)
    S = KP["root"]; OBJ.update(KP=KP, kapal=S)
    hapus = [o for o in S.children if o.location.y < 0 and (
        (o.name.startswith("loudon_papan_pagar") and abs(o.location.x + 10.0) < 1.2) or
        (o.name.startswith("loudon_tiang_pagar") and abs(o.location.x + 10.65) < 0.1) or
        (o.name.startswith("loudon_pegangan") and -11.6 < o.location.x < -9.8))]
    for obs in U.GARIS.values(): obs[:] = [o for o in obs if o not in hapus]
    for o in hapus: bpy.data.objects.remove(o)
    # 6a: merapat (melambat), sesudahnya diam di tempat
    a, b, _ = RANGE["6a"]
    keys = [(1, (SX + 5, SY + 120, 0)), (a, (SX + 5, SY + 120, 0))]
    for k in range(1, 9):
        u = k / 8; e = 1 - (1 - u) ** 2.2
        keys.append((a + int((b - a - 10) * u), (SX + 5 * (1 - e), SY + 120 * (1 - e), 0)))
    keys.append((RANGE["6b"][0], (SX, SY, 0)))
    kunci(S, "location", keys)
    S.rotation_euler = (0, 0, -math.pi / 2)
    tampil(S, ["6a", "6b", "28a"])
    for o in PU.asap_cerobong("asap", KP, F0, F1, tebal=1.0, warna="#3a3634"): pass
    # tangga kapal (gerbang pagar kanan → dermaga) & tali tambat
    A = Vector((1.9, ke_dunia(-10.65, 0).y, PZ + 0.04)); B = ke_dunia(-10.65, -3.55, 2.1)
    d = B - A
    tg = box("tangga_kapal", (d.length, 0.9, 0.07), tuple((A + B) / 2), mat_textured("kayu_dermaga", "#8a6a48", "#5e4630", "planks", 1.2),
             rot=(0, -math.atan2(d.z, d.x), 0), bevel=0.01)
    G(tg, 0.012); OBJ["tangga"] = tg
    TL = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
    OBJ["tali"] = [rod("tali_tambat", (1.6, ke_dunia(16, 0).y, PZ + 0.38), tuple(ke_dunia(16, -3.5, 2.95)), 0.035, TL),
                   rod("tali_tambat", (1.6, ke_dunia(-16, 0).y, PZ + 0.38), tuple(ke_dunia(-16, -3.5, 2.95)), 0.035, TL)]
    peluit = mat("uap_peluit", "#f4f4f2", rough=0.8)
    fp = K("6a", "merapat")
    for i in range(6):
        o = sphere(f"peluit{i}", 0.5, (4.6, 0, 10.9), peluit, seg=12, parent=S); f_ = fp + i * 2
        kunci(o, "location", [(f_, (4.6, 0, 10.9)), (f_ + 20, (4.0 - i * 0.6, 0, 12.5 + i * 0.4))])
        kunci(o, "scale", [(1, (0.001,) * 3), (f_ - 1, (0.001,) * 3), (f_, (0.6,) * 3), (f_ + 20, (2.2,) * 3), (f_ + 26, (0.001,) * 3)])


def bangun_tokoh():
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    t("kuli1", "KuliA", (0, 0, PZ), kulit="#7e5232", baju="#d8cdb4", celana="#4a3a2a", topi="straw", seed=51)
    t("kuli2", "KuliB", (0, 0, PZ), kulit="#6e4628", baju="#3a4a5a", celana="#2a2a2a", topi="peci", warna_topi="#222222", seed=52)
    t("kuli3", "KuliC", (0, 0, PZ), kulit="#8a5a38", baju="#e8e2d2", celana="#5a4a3a", seed=53)
    t("ibu", "IbuPenumpang", (0, 0, PZ), kulit="#8f6141", baju="#e8d7b0", celana="#2a2a2a", gaya_rambut="bun", sarung="#8a3b22", pipi="#c9705a",
      tinggi=0.96, seed=13)
    t("anak", "AnakPenumpang", (0, 0, PZ), kulit="#86583a", baju="#5b7a5a", celana="#30302c", tinggi=0.72, pipi="#c06a52", seed=14)
    t("pejabat", "PejabatPutih", (0, 0, PZ), kulit="#e8c09a", baju="#f4f1e8", celana="#f0ece0", rambut="#4a3a2a", kumis="#4a3a2a",
      gaya_rambut="side", seed=18)
    t("dagang", "PedagangAnyer", (0, 0, PZ), kulit="#e0b08c", baju="#efe9dc", celana="#d9d2c0", topi="straw", seed=15)
    t("nelayan", "NelayanAnyer", (0, 0, 0), kulit="#6e4628", baju="#c9c2ae", celana="#3a3a40", topi="peci", warna_topi="#3a2a1a", seed=54)
    for i, (kl, bj) in enumerate((("#5e3a24", "#e8c23a"), ("#7a4e30", "#c4402a"), ("#86583a", "#e8e2d2"))):
        t(f"bocah{i}", f"BocahAnyer{i}", (0, 0, 0), kulit=kl, baju=bj, celana="#2a2a2a", tinggi=0.68 + i * 0.03, pipi="#c06a52", seed=55 + i)
    # karung surat di bahu kuli, koper & keranjang penumpang
    KR = mat_textured("karung_pos", "#d8c9a0", "#b0a078", "cloth", 12)
    OBJ["karung"] = []
    for k in ("kuli1", "kuli2", "kuli3"):
        o = sphere(f"karung_{k}", 1.0, (0.2, 0.02, 0.5), KR, scale=(0.22, 0.2, 0.34), seg=14, parent=TKH[k]["spine"])
        o.rotation_euler = (0.2, 0.9, 0); G(o, 0.008); OBJ["karung"].append(o)
    kp = empty("koper", (0, 0, -0.17), TKH["pejabat"]["handR"])
    G(box("koper_badan", (0.42, 0.13, 0.3), (0, 0, -0.1), mat("kulit_koper", "#6a3a22", rough=0.6), parent=kp, bevel=0.02), 0.006)
    kj = empty("keranjang_ibu", (0, 0, -0.16), TKH["ibu"]["handL"])
    G(cyl("keranjang_ibu_b", 0.15, 0.17, (0, 0, -0.06), mat_textured("anyaman", "#c9a465", "#9a7a44", "cloth", 30), parent=kj, r2=0.17), 0.006)
    jr = box("jaring_tambal", (1.6, 1.2, 0.03), (0, 0, 0), mat_textured("jaring", "#4a3a2a", "#2a2018", "cloth", 30, rough=0.95), bevel=0)
    OBJ["jaring"] = jr


SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_5c():
    """Pantai Anyer: nelayan menambal jaring, anak-anak bermain; asap gunung kecil di cakrawala — tak ada yang menoleh."""
    n = "5c"; a, b, _ = RANGE[n]
    yN = -4.5; zN = zp(yN)
    duduk = dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45, tinggi=-0.4)
    c = Vector((36, -3.8)); r_ = 2.4; JALUR = {}
    for i in range(3):
        JALUR[i] = [(c.x + r_ * math.cos(i * 2.1 + k * 0.55), c.y + r_ * math.sin(i * 2.1 + k * 0.55)) for k in range(5)]
    atur(n, nelayan=dict(loc=(30, yN, zN), rz=0.6, pose=dict(duduk, spine=(0.35, 0, 0), shL=(-0.8, 0.2, 0), elL=1.1, shR=(-0.8, 0.2, 0), elR=1.1),
                         ekspr="fokus"),
         **{f"bocah{i}": dict(loc=(*JALUR[i][0], zp(JALUR[i][0][1])), rz=hadap(JALUR[i][0], JALUR[i][1]), ekspr="senyum") for i in range(3)})
    jr = OBJ["jaring"]; jr.location = (30.35, yN - 0.75, zN + 0.03); jr.rotation_euler = (0, 0, 0.6); tampil(jr, [n])
    ng = TKH["nelayan"]
    for j in range(5):                                                    # menarik benang
        pose(ng, a + j * 16, dur=6, overshoot=0, shR=(-1.4, 0.35, 0), elR=0.4); pose(ng, a + j * 16 + 8, dur=6, overshoot=0, shR=(-0.8, 0.2, 0), elR=1.1)
    # anak-anak berkejaran melingkar
    for i in range(3):
        Pp = TKH[f"bocah{i}"]; pts = JALUR[i]
        f = a
        for p0, p1 in zip(pts, pts[1:]):
            f1 = f + int((b - a) / 4)
            jalan(Pp, f, f1, (*p0, zp(p0[1])), (*p1, zp(p1[1])), langkah=5, ayun=0.6, rotz=hadap(p0, p1) if f > a else None)
            f = f1
        bicara(Pp, a + 4 + i * 3, b - 2, "senyum", buka=0.6, laju=6, seed=10 + i)
    cam(n, (48, -14, zp(-14) + 1.5), (20, 30, 3), 28, keys_tgt=[(1.0, (14, 34, 3))], goyang=0.0015)


@shot
def s_6a():
    """Dermaga Anyer siang: Loudon datang merapat; mercusuar di tanjung; awan putih menjulang jauh di barat."""
    n = "6a"; a, b, _ = RANGE[n]
    atur(n, kuli1=dict(loc=(-0.8, 6, PZ), rz=math.pi, ekspr="senyum"), kuli2=dict(loc=(0.9, 9, PZ), rz=math.pi + 0.4),
         dagang=dict(loc=(-0.6, 14, PZ), rz=math.pi - 0.3))
    k1 = TKH["kuli1"]
    pose(k1, K(n, "Laudon") - 10, dur=8, shR=(-2.7, 0.4, 0), elR=0.3)              # melambai ke kapal
    for j in range(3): pose(k1, K(n, "Laudon") + j * 8, dur=4, overshoot=0, shR=(-2.7, 0.4, 0.5 if j % 2 else -0.5))
    cam(n, (-3.2, -6, 4.6), (6, 120, 6.5), 20, keys_tgt=[(1.0, (7, 110, 5.5))], goyang=0.0012)


@shot
def s_6b():
    """Kuli memanggul karung surat; penumpang turun dengan koper & keranjang."""
    n = "6b"; a, b, _ = RANGE[n]
    g = ke_dunia(-10.65, 0)                                               # kaki tangga di dermaga (x 1,9)
    atur(n, kuli1=dict(loc=(0.6, 52.5, PZ), rz=0.0, pose=dict(spine=(0.15, 0, 0)), ekspr="tegang"),
         kuli2=dict(loc=(-0.6, 55.0, PZ), rz=0.0, pose=dict(spine=(0.15, 0, 0)), ekspr="tegang"),
         kuli3=dict(loc=(0.4, 57.5, PZ), rz=0.0, pose=dict(spine=(0.15, 0, 0))),
         pejabat=dict(loc=(2.5, g.y, 2.05), rz=-math.pi / 2), ibu=dict(loc=(4.6, g.y + 0.6, 2.06), rz=-math.pi / 2, ekspr="senyum"),
         anak=dict(loc=(4.6, g.y - 0.5, 2.06), rz=-math.pi / 2, ekspr="senyum"))
    for k, y0, y1 in (("kuli1", 52.5, 44.0), ("kuli2", 55.0, 46.0), ("kuli3", 57.5, 49.5)):
        Pp = TKH[k]; x = Pp["root"].location.x
        jalan(Pp, a + 2, b, (x, y0, PZ), (x, y1, PZ), langkah=9, lengan=False)
        raih(Pp, "R", (x + 0.3, y0 - 0.05, PZ + 1.32), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06))
    pj = TKH["pejabat"]
    jalan(pj, a + 4, a + 26, (2.5, g.y, 2.05), (0.9, g.y, PZ), langkah=7)
    jalan_ke(pj, a + 34, b, (0.9, g.y, PZ), (0.2, g.y - 7.0, PZ))
    ib, an = TKH["ibu"], TKH["anak"]
    jalan_ke(ib, a + 30, a + 52, (4.6, g.y + 0.6, 2.06), (2.6, g.y, 2.06), lengan=False)
    jalan(ib, a + 54, a + 76, (2.6, g.y, 2.06), (0.9, g.y, PZ), langkah=7, lengan=False)
    jalan_ke(an, a + 40, a + 66, (4.6, g.y - 0.5, 2.06), (2.7, g.y - 0.3, 2.06), langkah=6)
    cam(n, (-1.6, 40.5, 3.0), (1.4, 51.5, 2.7), 35, keys_loc=[(1.0, (-1.4, 41.0, 3.0))], goyang=0.0015)


@shot
def s_28a():
    """Dermaga Anyer kemarin siang (seperti 6a, kapal sudah merapat), kamera diam — memudar di komposisi."""
    n = "28a"
    atur(n, kuli1=dict(loc=(-0.8, 6, PZ), rz=math.pi), kuli2=dict(loc=(0.9, 9, PZ), rz=math.pi + 0.4), dagang=dict(loc=(-0.6, 14, PZ), rz=math.pi - 0.3),
         pejabat=dict(loc=(0.2, 20, PZ), rz=math.pi))
    cam(n, (-3.2, -6, 4.6), (6, 110, 5.8), 20, goyang=0.0)


def bangun():
    bangun_dunia()
    bangun_kapal()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    tampil(OBJ["tangga"], ["6b", "28a"])
    for o in OBJ["tali"]: tampil(o, ["6b", "28a"])
    for o in OBJ["karung"]: tampil(o, ["6b"])
    terapkan_tampil()
    laporan_ik()
