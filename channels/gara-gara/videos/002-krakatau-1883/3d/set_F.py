"""Set F — pantai Telukbetung dilihat dari laut (11b, 11d, 14b, 27a, 27b). Satuan meter.

Darat di −Y, laut di +Y. Kota kecil: dermaga (x 5), rumah panggung di tepi air, rumah kolonial di lereng, gudang,
kelapa, bukit. Kapal uap Berouw berlabuh dekat dermaga. Tanpa orang di darat dan tanpa jasad (storyboard).
  11b  pukul 1 malam: ombak besar memecah di dermaga, sekoci Loudon terombang-ambing lalu berbalik pulang
  11d  ujung dermaga terendam, perahu dari darat hancur
  14b  pagi kelabu: air tumpah ke pantai lalu masuk ke darat di antara rumah
  27a  sesudahnya: pantai kelabu kosong (kota tersapu)
  27b  Berouw tergeletak miring jauh di darat di antara pohon tumbang
"""
import math, random, bmesh
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=80, bloom_kuat=0.45, bloom_ambang=1.1)
PANTAI = dict(y_darat=-90.0, y_laut=20.0, z_darat=3.0, z_laut=-0.8)
zp = lambda y: z_pantai(y, **PANTAI)
PZ = 1.75
UTUH = ["11b", "11d", "14b"]
HANCUR = ["27a", "27b"]

#        langit (bawah, tengah, atas, kuat)             matahari (E, warna, elev, az)   laut, ev, lentera, ombak
SUASANA = {
    "11b": (("#6a5e6a", "#3e4a6a", "#1a2440", 1.0), (1.8, "#9fb4e0", 45, 250), "#1e2c3e", 1.6, 1.3, 1.5),
    "11d": (("#6a5e6a", "#3e4a6a", "#1a2440", 1.0), (1.8, "#9fb4e0", 45, 250), "#1e2c3e", 1.6, 1.3, 1.1),
    "14b": (("#c4b4a4", "#8e949c", "#5a6470", 0.95), (1.7, "#e8d8c4", 14, 60), "#2f4a54", 0.15, 0.0, 1.0),
    "27a": (("#a8a29a", "#8a8a8c", "#6a6e74", 0.9), (1.4, "#dcd4c8", 25, 60), "#3a4a4e", 0.1, 0.0, 0.5),
    "27b": (("#a8a29a", "#8a8a8c", "#6a6e74", 1.0), (2.6, "#dcd4c8", 35, 45), "#3a4a4e", 0.35, 0.0, 0.5),
}


def atur_suasana():
    L = Langit(*SUASANA["11b"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 1.0, "#ffffff", (0, 0, 0), sudut=0.03)
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v[3] for n, v in SUASANA.items()})


def lentera_pos(nama, loc, energi=120.0):
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    gm = mat(nama + "_kaca", "#ffcf87", rough=0.1, emit="#ffb357", strength=12)
    lr, ll = lantern(nama, loc, IRON, gm, energy=energi)
    rod(nama + "_tiang", (loc[0], loc[1], PZ), (loc[0], loc[1], loc[2] + 0.25), 0.04, kayu_gelap())
    per_shot(ll.data, "energy", {n: energi * v[4] for n, v in SUASANA.items()})
    per_shot(gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", {n: 12 * v[4] for n, v in SUASANA.items()})
    return lr


def percik(nama, pusat, frames, n=12, r=0.3, sebar=2.5, tinggi=3.5, lama=22, seed=3):
    rr = random.Random(seed); m = mat("buih_percik", "#e8f1f4", rough=0.35); out = []
    for i in range(n):
        o = sphere(f"{nama}{i}", r * rr.uniform(0.6, 1.4), pusat, m, seg=10); out.append(o)
        keys_l = [(1, tuple(pusat))]; keys_s = [(1, (0.001,) * 3)]
        for f in frames:
            a = rr.uniform(0, 6.283); d = rr.uniform(0.3, 1.0) * sebar; hz = rr.uniform(0.5, 1.0) * tinggi; fi = f + rr.randint(0, 4)
            p0 = Vector(pusat)
            keys_l += [(fi, tuple(p0)), (fi + lama // 2, tuple(p0 + Vector((d * math.cos(a) * 0.6, d * math.sin(a) * 0.6, hz)))),
                       (fi + lama, tuple(p0 + Vector((d * math.cos(a), d * math.sin(a), -0.5))))]
            keys_s += [(fi - 1, (0.001,) * 3), (fi + 2, (1, 1, 1)), (fi + lama, (0.3, 0.3, 0.3)), (fi + lama + 1, (0.001,) * 3)]
        kunci(o, "location", sorted(keys_l)); kunci(o, "scale", sorted(keys_s))
    return out


def bangun_kota():
    out = []
    r = random.Random(12)
    JM = []
    for j in range(3):
        m = mat(f"jendela_tb{j}", "#ffcf87", rough=0.3, emit="#ffae4d", strength=0.0)
        inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        per_shot(inp, "default_value", {n: 6.0 * v[4] for n, v in SUASANA.items()})
        for fc in m.node_tree.animation_data.action.fcurves:
            md = fc.modifiers.new("NOISE"); md.scale = 6 + j * 2; md.strength = 2.5; md.phase = j * 11
        JM.append(m)
    rumah = []
    for i in range(18):                                                  # rumah panggung di tepi air
        x = -70 + i * 8 + r.uniform(-1.5, 1.5)
        if 0 < x < 11: continue
        y = -2 - r.uniform(0, 5)
        ro, jd = rumah_kampung(f"panggung{i}", x, y, zp(y) - 0.3, s=r.uniform(0.8, 1.0), rz=r.uniform(-0.1, 0.1), dinding=r.choice(["#8d6a48", "#7a5a3c"]),
                               atap=r.choice(["#8a6a3a", "#6a4a2a"]), panggung=2.2, jendela=JM[i % 3] if r.random() < 0.6 else None)
        rumah.append(ro)
    for i in range(10):                                                  # rumah kolonial & kampung di lereng
        x = -60 + i * 13 + r.uniform(-3, 3); y = -28 - r.uniform(0, 18)
        if r.random() < 0.4:
            ro = rumah_kolonial(f"kolonial{i}", x, y, zp(y), s=0.8, rz=r.uniform(-0.1, 0.1))
        else:
            ro, jd = rumah_kampung(f"kampung{i}", x, y, zp(y), s=1.0, rz=r.uniform(-0.2, 0.2), jendela=JM[i % 3])
        rumah.append(ro)
    rumah.append(gudang("gudang_tb", 18, -12, zp(-12), s=1.1))
    for i in range(14):
        x = -80 + i * 12 + r.uniform(-3, 3); y = -14 - r.uniform(0, 14)
        ro, mk = palem(f"palem_tb{i}", x, y, zp(y) - 0.1, r.uniform(8, 12), 60 + i)
        rumah.append(ro)
        goyang_pohon(mk, F0, F1, kuat=0.04, periode=40, fase=i)
    for o in rumah: tampil(o, UTUH)
    OBJ["rumah"] = rumah
    # dermaga: pangkal + ujung (ujung tenggelam di 11d)
    dermaga("dermaga_tb", (5, -6), (5, 40), lebar=3.5, z=PZ)
    uj = empty("dermaga_ujung_piv", (5, 40, 0))
    du = dermaga("dermaga_ujung", (5, 40), (5, 58), lebar=3.5, z=PZ); du.parent = uj; du.location = (0, 9, 0)
    kunci(uj, "rotation_euler", [(1, (0, 0, 0)), (RANGE["11d"][0] - 1, (0, 0, 0)), (RANGE["11d"][0], (-0.09, 0.03, 0))], interp="CONSTANT")
    kunci(uj, "location", [(1, (5, 40, 0)), (RANGE["11d"][0] - 1, (5, 40, 0)), (RANGE["11d"][0], (5, 40, -0.9))], interp="CONSTANT")
    OBJ["dermaga"] = [bpy.data.objects["dermaga_tb"], uj]
    for o in OBJ["dermaga"]: tampil(o, UTUH)
    OBJ["lentera"] = [lentera_pos(f"lentera_dermaga{i}", (6.5, y, PZ + 2.2)) for i, y in enumerate((5, 22, 38, 54))]
    for o in OBJ["lentera"]: tampil(o, ["11b", "11d"])
    deret_bukit("bukit_tb", -400, 400, -180, 11, tinggi=(40, 90), lebar=(70, 120), warna="#2a3e2c", seed=12, z=-4)


def bangun_hancur():
    """Sesudah gelombang: pantai kelabu, puing, tunggul, tiang patah; Berouw jauh di darat."""
    out = []; r = random.Random(27)
    PUING = mat_textured("puing", "#6a5e52", "#4a4038", "wood", 3)
    for i in range(90):
        x = r.uniform(-90, 90); y = r.uniform(-80, -4)
        out.append(box(f"puing{i}", (r.uniform(1.0, 4.0), r.uniform(0.2, 0.5), r.uniform(0.1, 0.25)), (x, y, zp(y) + 0.1), PUING,
                       rot=(r.uniform(-0.2, 0.2), r.uniform(-0.2, 0.2), r.uniform(0, 3.14)), bevel=0.02))
    for i in range(30):
        x = r.uniform(-80, 80); y = r.uniform(-60, -2)
        out.append(cyl(f"tiang_patah{i}", 0.13, r.uniform(0.6, 2.0), (x, y, zp(y) + 0.5), mat("tiang_kelabu", "#4a4038", rough=0.9),
                       rot=(r.uniform(-0.3, 0.3), r.uniform(-0.3, 0.3), 0), bevel=0))
    for i in range(16):                                                   # kelapa tumbang
        x = r.uniform(-90, 90); y = r.uniform(-85, -15)
        ro, mk = palem(f"palem_tumbang{i}", x, y, zp(y), r.uniform(8, 11), 80 + i, condong=(0, 0))
        ro.rotation_euler = (r.choice((-1, 1)) * r.uniform(1.25, 1.5), 0, r.uniform(0, 6.28)); out.append(ro)
    for i in range(6):
        x = r.uniform(-60, 60); y = r.uniform(-50, -10)
        out.append(cyl(f"tunggul{i}", 0.25, 1.4, (x, y, zp(y) + 0.7), mat("batang_palem", "#7a6248", rough=0.9), bevel=0))
    for o in out: tampil(o, HANCUR)
    # Berouw (kapal uap kecil, 0,6×) — berlabuh / terdampar
    BR = PU.kapal_uap("berouw", lambung="#2e3a34", bawah="#6e2a20", cerobong="#1b1b1d", cincin="#e9e2d0", rumah="#e9e2d0", lentera=False,
                      muatan=False, layar=False, garis_tepi=0.028)
    br = BR["root"]; br.scale = (0.6,) * 3
    kunci(br, "location", [(1, (26, 34, 0)), (RANGE["27a"][0] - 1, (26, 34, 0)), (RANGE["27a"][0], (-18, -98, zp(-98) - 0.4))], interp="CONSTANT")
    kunci(br, "rotation_euler", [(1, (0, 0, 0.2)), (RANGE["27a"][0] - 1, (0, 0, 0.2)), (RANGE["27a"][0], (0.38, 0.08, 2.4))], interp="CONSTANT")
    OBJ["berouw"] = BR
    def koridor(x, y, p=(10.0, -72.0), q=(-24.0, -102.0)):
        """Jarak titik ke garis pandang kamera 27b → bangkai Berouw."""
        dx, dy = q[0] - p[0], q[1] - p[1]; t = max(0.0, min(1.0, ((x - p[0]) * dx + (y - p[1]) * dy) / (dx * dx + dy * dy)))
        return math.hypot(x - p[0] - t * dx, y - p[1] - t * dy)
    for i in range(10):                                                   # pohon tumbang di sekitar Berouw
        x = -18 + r.uniform(-22, 22); y = -98 + r.uniform(-12, 16)
        if abs(x + 18) < 8 and abs(y + 150) < 6: continue
        if koridor(x, y) < 9: continue                                                # jangan menutup kamera 27b
        ro, tj = pohon(f"pohon_tumbang{i}", x, y, zp(y), r.uniform(7, 10), r.uniform(3, 4.5), 90 + i, warna="#5a6a44")
        ro.rotation_euler = (r.uniform(1.2, 1.5) * r.choice((-1, 1)), 0, r.uniform(0, 6.28)); tampil(ro, HANCUR)
    for i in range(8):
        x = -18 + r.uniform(-25, 25); y = -98 + r.uniform(-14, 18)
        if koridor(x, y) < 9: continue                                                # jangan menutup kamera 27b
        ro, tj = pohon(f"pohon_tegak{i}", x, y, zp(y), r.uniform(8, 11), r.uniform(3.5, 5), 110 + i, warna="#6a7a50")
        tampil(ro, HANCUR)


def sekoci():
    root = empty("sekoci_dayung", (0, 0, 0))
    WO = kayu()
    G(sphere("sekoci_d_lambung", 1.0, (0, 0, 0.3), WO, scale=(2.6, 0.95, 0.55), seg=24, parent=root, cut=lambda c: c.z > 0.25), 0.02)
    for x in (-1.6, 0.0, 1.2):
        box("sekoci_d_bangku", (0.3, 1.6, 0.06), (x, 0, 0.36), WO, parent=root, bevel=0.01)
    rod("sekoci_d_galah", (2.0, 0, 0.3), (2.0, 0, 1.75), 0.025, WO, parent=root)
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    lr, ll = lantern("lentera_sekoci", (2.0, 0, 1.5), IRON, mat("lentera_sekoci_kaca", "#ffcf87", rough=0.1, emit="#ffb357", strength=12), energy=220,
                     parent=root)
    piv = []
    for sy in (1, -1):
        p = empty(f"dayung_piv{sy}", (-0.1, sy * 0.92, 0.48), root)
        rod("dayung", (0, -sy * 0.55, 0.12), (0, sy * 2.6, -0.42), 0.03, WO, parent=p)
        box("dayung_daun", (0.12, 0.6, 0.03), (0, sy * 2.75, -0.47), WO, parent=p, bevel=0.0)
        piv.append((p, sy))
    duduk = dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45)
    TKH["kelasi_d"] = T("KelasiDayungF", (0.0, 0, -0.09), -math.pi / 2, parent=root, kulit="#7a4e30", baju="#c9c2ae", celana="#3a3a40", topi="peci",
                        warna_topi="#3a2a1a", seed=22)
    TKH["mualim_d"] = T("MualimDayungF", (-1.6, 0, -0.09), math.pi / 2, parent=root, kulit="#e6b896", baju="#1c2232", celana="#1e2330",
                        rambut="#5a3a22", kumis="#5a3a22", topi="captain", warna_topi="#2a3550", seed=23)
    OBJ["sekoci"] = dict(root=root, piv=piv, duduk=duduk)
    return root


SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_11b():
    """Ombak besar memecah di dermaga; sekoci berlentera terombang-ambing, tak bisa mendarat, lalu berbalik."""
    n = "11b"; a, b, _ = RANGE[n]
    sk = OBJ["sekoci"]; root = sk["root"]
    putar_f = a + int((b - a) * 0.45)
    for f in range(a - 2, b + 3, 2):
        u = (f - a) / (b - a)
        rz = math.pi / 2 if f < putar_f else math.pi / 2 + math.pi * min(1.0, (f - putar_f) / 22) ** 0.8   # haluan ke darat (−Y) → ke laut
        root.location = (12.5 - 0.6 * u, 52.0 - 1.5 * min(u, 0.45) + 2.0 * max(0, u - 0.55), 0.45 + 0.35 * math.sin(f * 0.23) + 0.15 * math.sin(f * 0.51))
        root.rotation_euler = (0.22 * math.sin(f * 0.19), 0.12 * math.sin(f * 0.27 + 1), rz - math.pi + 0.08 * math.sin(f * 0.11))
        root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
    duduk = sk["duduk"]
    atur(n, kelasi_d=dict(loc=(0.0, 0, -0.09), rz=-math.pi / 2, pose=dict(duduk), ekspr="tegang"),
         mualim_d=dict(loc=(-1.6, 0, -0.09), rz=math.pi / 2, pose=dict(duduk, shR=(-0.6, 0.2, 0), shL=(-0.4, 0.3, 0), elR=0.8), ekspr="takut"))
    kd = TKH["kelasi_d"]; per = 30
    for f in range(a - 6, b + 2, per):
        pose(kd, f, dur=10, overshoot=0, spine=(-0.2, 0, 0), shL=(-0.8, 0.3, 0), shR=(-0.8, 0.3, 0), elL=1.6, elR=1.6)
        pose(kd, f + 12, dur=16, overshoot=0, spine=(0.4, 0, 0), shL=(-1.4, 0.2, 0), shR=(-1.4, 0.2, 0), elL=0.15, elR=0.15)
        for p, sy in sk["piv"]:
            for df, th, ph in ((0, -0.5, 0.0), (10, 0.5, 0.0), (13, 0.5, 0.25), (27, -0.5, 0.25), (30, -0.5, 0.0)):
                p.rotation_euler = (sy * ph, 0, sy * th); p.keyframe_insert("rotation_euler", frame=f + df)
    pose(TKH["mualim_d"], putar_f - 8, dur=8, shR=(-1.6, 1.2, 0), elR=0.2)       # menunjuk balik ke kapal
    cam(n, (0.0, 62.0, 3.0), (11.5, 51.0, 0.8), 35, keys_tgt=[(1.0, (11.0, 53.0, 0.8))], goyang=0.003)


@shot
def s_11d():
    """Ujung dermaga terendam; perahu dari darat hancur terombang-ambing."""
    n = "11d"; a, b, _ = RANGE[n]
    WO = mat_textured("kayu_perahu_hancur", "#7a5a3a", "#5a4028", "wood", 3)
    r = random.Random(11)
    puing = []
    for i in range(3):
        o = PU.perahu_nelayan(f"perahu_hancur{i}", warna="#3a6a8a" if i == 0 else "#7a5a3a", pita="#e8c23a", panjang=4.5, cadik=False)
        o.location = (-2 + i * 3.5, 52 + r.uniform(-2, 2), 0.0); o.rotation_euler = (r.uniform(-0.6, 0.6), r.uniform(1.6, 2.6) if i == 1 else 0.3, r.uniform(0, 3))
        puing.append(o)
    for i in range(14):
        puing.append(box(f"papan_hanyut{i}", (r.uniform(1, 2.5), 0.25, 0.06), (r.uniform(-8, 12), r.uniform(44, 62), 0.05), WO,
                         rot=(0, 0, r.uniform(0, 3.14)), bevel=0.01))
    for o in puing:
        PU.bergoyang(o, amp_rot=(0.12, 0.08, 0.04), amp_z=0.3, periode=r.randint(40, 70), f0=a, f1=b, fase=r.uniform(0, 6), langkah=4)
        tampil(o, [n])
    for o in percik("percik_dermaga", (5, 49, 0.3), [a + 8, a + 40, a + 75, a + 110], n=14, sebar=3.0, tinggi=3.0): tampil(o, [n])
    cam(n, (-12, 70, 3.4), (4, 46, 1.2), 24, keys_loc=[(1.0, (-11.5, 69, 3.4))], goyang=0.002)


@shot
def s_14b():
    """Air tumpah ke pantai lalu terus masuk ke darat di antara rumah (tanpa orang)."""
    n = "14b"; a, b, _ = RANGE[n]
    ab = OBJ["air_bah"]
    kunci(ab, "location", [(1, (0, 60, -0.6)), (a, (0, 28, -0.2)), (a + int((b - a) * 0.35), (0, 2, 0.0)), (b, (0, -55, 0.0))])
    kunci(ab, "scale", [(1, (1, 1, 0.5)), (a, (1, 1, 2.6)), (a + int((b - a) * 0.35), (1, 1, 3.4)), (b, (1, 1, 3.2))])
    for fc in ab.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
    # rumah tepi air terseret saat muka air lewat
    r = random.Random(14)
    for ro in OBJ["rumah"][:22]:
        y0 = ro.location.y
        if y0 < -20: continue
        u = (28 - y0) / 83.0; f = a + int((b - a) * min(1.0, max(0.05, u)))
        loc0 = tuple(ro.location); rot0 = tuple(ro.rotation_euler)
        kunci(ro, "location", [(1, loc0), (f, loc0), (f + 14, (loc0[0] + r.uniform(-1, 1), loc0[1] - r.uniform(3, 7), loc0[2] + 0.6))])
        kunci(ro, "rotation_euler", [(1, rot0), (f, rot0), (f + 14, (rot0[0] + r.uniform(-0.25, 0.25), rot0[1] + r.uniform(-0.3, 0.3), rot0[2] + r.uniform(-0.5, 0.5)))])
    cam(n, (-30, 16, 8.5), (2, -14, 1.5), 24, keys_tgt=[(1.0, (4, -40, 2))], keys_loc=[(1.0, (-30, 4, 8.5))], goyang=0.002)


@shot
def s_27a():
    """Pantai Telukbetung kelabu dari kejauhan, kosong."""
    n = "27a"
    cam(n, (-24, 46, 5), (0, -30, 2.5), 24, keys_loc=[(1.0, (-22, 44, 5))], goyang=0.0008)


@shot
def s_27b():
    """Berouw tergeletak miring jauh di darat di antara pohon tumbang."""
    n = "27b"
    # v2: shot 9 dtk (mulai di "Kapal uap Berouw") → dorong pelan ±20% ke arah kapal + geser sedikit (paralaks pohon), bukan gambar diam
    cam(n, (10, -72, zp(-72) + 9.0), (-18, -98, 1.5), 35, keys_loc=[(1.0, (5.5, -78.5, zp(-78.5) + 7.4))],
        keys_tgt=[(1.0, (-19, -99, 1.3))], goyang=0.0005)


def air_bah():
    """Massa air: dataran air (z lokal 1) dengan muka depan curam ke −Y + buih di puncak muka. Naik & maju di 14b."""
    nx, ny = 60, 80; x0, x1, y0, y1 = -160.0, 160.0, -12.0, 260.0
    bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        y = y0 + (y1 - y0) * (j / ny) ** 1.8; row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            z = (1.0 / (1 + math.exp(-(y + 4.0) / 1.6))) * (1 + 0.06 * math.sin(x * 0.17)) - 0.15
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    me = bpy.data.meshes.new("air_bah"); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new("air_bah", me))
    for p in me.polygons: p.use_smooth = True
    m = bpy.data.materials.new("air_bah_m"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mr = N.new("ShaderNodeMapRange"); L.new(sp.outputs["Y"], mr.inputs["Value"]); mr.inputs["From Min"].default_value = 4.0; mr.inputs["From Max"].default_value = -3.0
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.35; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; L.new(mr.outputs["Result"], ml.inputs[0]); L.new(nz.outputs["Fac"], ml.inputs[1])
    m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; m2.inputs[1].default_value = 2.4; m2.use_clamp = True; L.new(ml.outputs[0], m2.inputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(m2.outputs[0], mx.inputs["Factor"])
    mx.inputs[6].default_value = (*lin("#4a5e5a"), 1); mx.inputs[7].default_value = (*lin("#e2e6e0"), 1)
    L.new(mx.outputs[2], bs.inputs["Base Color"])
    me.materials.append(m)
    OBJ["air_bah"] = ob
    tampil(ob, ["14b"])


def bangun():
    atur_suasana()
    Ls = PU.laut("laut", pusat=(0, 150), spasial=70, ulang=9, resolusi=12, warna="#1f4a56", warna_jauh="#183a44", tinggi=1.0, angin=12, z=-0.05)
    per_shot(Ls["oc"], "wave_scale", {n: v[5] for n, v in SUASANA.items()})
    for mm in (Ls["mat"], Ls["jauh"].data.materials[0]):
        per_shot(mm.node_tree.nodes["Principled BSDF"].inputs["Base Color"], "default_value", {n: (*lin(v[2]), 1) for n, v in SUASANA.items()})
    pt = pantai("pantai_tb", -160, 160, PANTAI["y_darat"], PANTAI["y_laut"], PANTAI["z_darat"], PANTAI["z_laut"], warna="#9a8a6a", warna_basah="#6a5e4a",
                seed=12, kasar=0.15)
    mx = [nd for nd in pt.data.materials[0].node_tree.nodes if nd.type == "MIX"][0]
    per_shot(mx.inputs[7], "default_value", lambda n: (*lin("#8a8478" if n in HANCUR else "#9a8a6a"), 1))
    per_shot(mx.inputs[6], "default_value", lambda n: (*lin("#5e5a52" if n in HANCUR else "#6a5e4a"), 1))
    box("dataran", (420, 200, 2), (0, -190, 2.0), mat("dataran_tb", "#6e6a54", rough=0.95), bevel=0)
    bangun_kota(); bangun_hancur(); sekoci(); air_bah()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    tampil(OBJ["sekoci"]["root"], ["11b"])
    terapkan_tampil()
    laporan_ik()
