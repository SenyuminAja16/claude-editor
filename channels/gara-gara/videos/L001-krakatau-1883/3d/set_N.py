"""Set N — Jakarta masa kini (37b–37c). Satuan meter.

  JALAN (0, 0): jalan kota berabu tipis; pengendara motor berhenti, duduk di jok, melap kaca helm yang dipegangnya (37b).
               (Tangan tokoh tak sampai ke kaca helm yang dipakai — helm dilepas dan dipegang.)
  TERMINAL (0, 400): papan keberangkatan generik (tanpa logo, kode penerbangan fiktif ZZ), baris berganti
               TERTUNDA → DIBATALKAN dari atas ke bawah; calon penumpang menatap papan (37c).
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=40, bloom_kuat=0.45, bloom_ambang=1.0)
TM = Vector((0, 400, 0))
SUASANA = {
    "37b": (("#c8c0b4", "#a8a49c", "#8a8884", 1.0), (1.6, "#e8dcc8", 40, 30), 0.1),
    "37c": (("#c8c8c8", "#b8bcc0", "#a0a4a8", 0.6), (0.3, "#ffffff", 50, 0), 0.0),
}


def atur_suasana():
    L = Langit(*SUASANA["37b"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 1.0, "#ffffff", (0, 0, 0), sudut=0.2)
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v[2] for n, v in SUASANA.items()})


# ---------------------------------------------------------------- jalan (37b)
def motor(nama, loc, rz=0.0, warna="#c4302a"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    BAN = mat("ban", "#1a1a1c", rough=0.7); VL = mat("velg", "#8a8c90", rough=0.3, metal=0.7); BD = mat(f"bodi_{warna}", warna, rough=0.35)
    HT = mat("plastik_hitam", "#222224", rough=0.5)
    for x in (-0.62, 0.62):
        G(torus(nama + "_ban", 0.26, 0.06, (x, 0, 0.32), BAN, rot=(math.pi / 2, 0, 0), parent=root), 0.006)
        cyl(nama + "_velg", 0.2, 0.05, (x, 0, 0.32), VL, rot=(math.pi / 2, 0, 0), parent=root, bevel=0)
    G(sphere(nama + "_bodi", 1.0, (-0.25, 0, 0.6), BD, scale=(0.55, 0.2, 0.2), parent=root), 0.008)
    G(box(nama + "_dek", (0.5, 0.3, 0.08), (0.2, 0, 0.36), HT, parent=root, bevel=0.03), 0.006)
    G(box(nama + "_jok", (0.7, 0.28, 0.1), (-0.3, 0, 0.8), mat("jok_hitam", "#1e1e20", rough=0.6), parent=root, bevel=0.04), 0.006)
    G(box(nama + "_tameng", (0.12, 0.36, 0.55), (0.55, 0, 0.72), BD, rot=(0, -0.35, 0), parent=root, bevel=0.04), 0.008)
    rod(nama + "_garpu", (0.62, 0, 0.32), (0.66, 0, 0.98), 0.025, VL, parent=root)
    rod(nama + "_setang", (0.7, -0.34, 1.02), (0.7, 0.34, 1.02), 0.018, HT, parent=root)
    sphere(nama + "_lampu", 0.08, (0.74, 0, 0.92), mat("lampu_motor", "#f2f0e8", emit="#f2f0e8", strength=1.0), scale=(0.6, 1, 0.8), parent=root)
    for sy in (-1, 1):
        rod(nama + "_spion", (0.7, sy * 0.25, 1.02), (0.68, sy * 0.3, 1.25), 0.008, HT, parent=root)
        sphere(nama + "_spion_kaca", 0.05, (0.68, sy * 0.31, 1.27), HT, scale=(0.3, 1, 0.7), parent=root)
    box(nama + "_abu_jok", (0.66, 0.26, 0.01), (-0.3, 0, 0.855), mat("abu_tipis", "#a8a49c", rough=1.0), parent=root, bevel=0)
    return root


def bangun_jalan():
    root = empty("jalan")
    box("aspal", (300, 30, 0.2), (0, 0, -0.1), mat_textured("aspal", "#4a4a4c", "#3a3a3c", "cloth", 3, rough=0.85), parent=root, bevel=0)
    box("abu_aspal", (300, 30, 0.004), (0, 0, 0.002), mat("abu_aspal_m", "#9a968e", rough=1.0), parent=root, bevel=0).scale = (1, 1, 1)
    for i in range(-30, 31):
        box("marka", (2.4, 0.15, 0.01), (i * 5, 0, 0.006), mat("marka_putih", "#d8d4cc", rough=0.6), parent=root, bevel=0)
    for sy in (-1, 1):
        box("trotoar", (300, 3.0, 0.22), (0, sy * 7.5, 0.11), mat("trotoar_kota", "#8a8680", rough=0.9), parent=root, bevel=0.02)
    r = random.Random(37); WAR = ["#e8e2d8", "#d8dce0", "#e8d8c0", "#c8d0d8", "#f0e0c8"]
    for sy, rz in ((1, 0.0), (-1, math.pi)):
        x = -80.0
        while x < 80:
            s = r.uniform(0.95, 1.1)
            ro, jd = ruko(f"ruko{sy}_{int(x)}", x, sy * 14.6, 0.22, s=s, rz=rz, dinding=r.choice(WAR), atap="#6a6a70", lantai=r.choice((3, 3, 4)),
                          jendela=mat("kaca_biru", "#5a7a8a", rough=0.1, metal=0.3))
            ro.parent = root; x += 6.0 * s + 0.1
    for i in range(7):                                                # gedung tinggi berkabut di belakang
        x = -120 + i * 40 + r.uniform(-8, 8); h = r.uniform(50, 110)
        G(box(f"gedung{i}", (22, 22, h), (x, 70 + r.uniform(0, 30), h / 2), mat("gedung_kabur", "#9a9ea2", rough=0.6), parent=root, bevel=0.2), 0.05)
    for i, x in enumerate(range(-60, 70, 14)):
        for sy in (-1, 1):
            p, t = pohon(f"pohon_kota{i}{sy}", x + sy * 4, sy * 6.8, 0.22, r.uniform(5.5, 7), r.uniform(2.0, 2.6), 200 + i * 2 + sy, warna="#5a6a4a")
            p.parent = root
            cyl(f"tiang_listrik{i}{sy}", 0.09, 8, (x + 7, sy * 6.2, 4), mat("beton", "#9a9890", rough=0.8), parent=root, bevel=0)
    for i, (x, y, rz, w) in enumerate(((-6, -3.6, 0.0, "#1e3a6a"), (9, 4.2, math.pi, "#2a2a2c"), (14, -3.4, 0.0, "#e8e8e8"))):   # mobil parkir
        m = empty(f"mobil{i}", (x, y, 0), root); m.rotation_euler = (0, 0, rz)
        G(box(f"mobil{i}_badan", (4.2, 1.8, 0.8), (0, 0, 0.7), mat(f"cat_{w}", w, rough=0.3, metal=0.4), parent=m, bevel=0.15), 0.01)
        G(box(f"mobil{i}_kabin", (2.4, 1.6, 0.6), (-0.2, 0, 1.35), mat("kaca_mobil", "#3a4a5a", rough=0.1, metal=0.4), parent=m, bevel=0.15), 0.01)
        box(f"mobil{i}_abu", (2.3, 1.5, 0.01), (-0.2, 0, 1.66), mat("abu_tipis", "#a8a49c", rough=1.0), parent=m, bevel=0)
        for sx in (-1.3, 1.3):
            for sy in (-0.85, 0.85):
                cyl(f"mobil{i}_roda", 0.34, 0.24, (sx, sy, 0.34), mat("ban", "#1a1a1c", rough=0.7), rot=(math.pi / 2, 0, 0), parent=m, bevel=0.02)
    for i, x in enumerate((-12, -10.8, 4.5)):
        motor(f"motor_parkir{i}", (x, 5.6, 0.0), rz=math.pi / 2 + 0.2, warna=["#2a4a8a", "#1e1e20", "#e8e8e8"][i]).parent = root
    OBJ["motor"] = motor("motor_utama", (0.0, -4.4, 0.0), rz=0.0, warna="#c4302a")
    # helm dipegang (kaca ke atas-depan)
    hm = empty("helm", (0, 0, 0)); OBJ["helm"] = hm
    G(sphere("helm_cangkang", 0.17, (0, 0, 0), mat("helm_putih", "#e8e8ec", rough=0.3), scale=(1, 1.15, 1), parent=hm, cut=lambda c: c.z < -0.03), 0.008)
    kc = sphere("helm_kaca", 0.175, (0, -0.02, 0.0), mat("kaca_helm", "#2a3a4a", rough=0.05, metal=0.3), scale=(1.0, 1.15, 0.6), parent=hm,
                cut=lambda c: c.y > -0.02 or c.z < -0.05)
    box("helm_abu", (0.18, 0.02, 0.06), (0, -0.19, 0.04), mat("abu_tipis", "#a8a49c", rough=1.0), parent=hm, bevel=0.01)
    tampil(root, ["37b"]); tampil(OBJ["motor"], ["37b"]); tampil(hm, ["37b"])


# ---------------------------------------------------------------- terminal (37c)
def mat_papan():
    K_ = json.load(open(tekstur("papan_bandara.json")))
    m = bpy.data.materials.new("papan_bandara"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; out = N["Material Output"]
    for nd in list(N):
        if nd.type == "BSDF_PRINCIPLED": N.remove(nd)
    t0 = N.new("ShaderNodeTexImage"); t0.image = bpy.data.images.load(tekstur("papan_tunda.png"))
    t1 = N.new("ShaderNodeTexImage"); t1.image = bpy.data.images.load(tekstur("papan_batal.png"))
    uv = N.new("ShaderNodeUVMap"); L.new(uv.outputs[0], t0.inputs[0]); L.new(uv.outputs[0], t1.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(uv.outputs[0], sp.inputs[0])
    Y = D._m(N, L, "MULTIPLY_ADD", sp.outputs["Y"], -float(K_["H"]), float(K_["H"]))
    k = D._m(N, L, "FLOOR", D._m(N, L, "DIVIDE", D._m(N, L, "SUBTRACT", Y, float(K_["y0"])), float(K_["rh"])))
    pr = N.new("ShaderNodeValue"); pr.name = "baris"; pr.outputs[0].default_value = 0.0
    batal = D._m(N, L, "LESS_THAN", k, pr.outputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(batal, mx.inputs["Factor"])
    L.new(t0.outputs["Color"], mx.inputs[6]); L.new(t1.outputs["Color"], mx.inputs[7])
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 2.2; L.new(mx.outputs[2], em.inputs["Color"])
    L.new(em.outputs[0], out.inputs["Surface"])
    return m, pr.outputs[0], K_


def bangun_terminal():
    root = empty("terminal", tuple(TM))
    box("tm_lantai", (60, 40, 0.1), (0, 0, -0.05), mat("lantai_mengkilap", "#c8c4bc", rough=0.15), parent=root, bevel=0)
    box("tm_dinding", (60, 0.4, 12), (0, 8, 6), mat("dinding_terminal", "#e8e6e2", rough=0.7), parent=root, bevel=0)
    box("tm_plafon", (60, 40, 0.3), (0, 0, 9.5), mat("plafon", "#d8d8d8", rough=0.8), parent=root, bevel=0)
    for i, x in enumerate((-26, -18, -10, 10, 18, 26)):
        G(cyl(f"tm_pilar{i}", 0.45, 9.5, (x, 4.0, 4.75), mat("pilar", "#f0f0f0", rough=0.4), parent=root), 0.02)
        for y in (-8, -2, 4):
            box(f"tm_lampu{i}{y}", (3.0, 0.5, 0.05), (x + 4, y, 9.33), mat("panel_lampu", "#ffffff", emit="#ffffff", strength=4.0), parent=root, bevel=0)
    m, pr, K_ = mat_papan()
    G(box("tm_papan_bingkai", (5.3, 0.25, 2.8), (0, 7.65, 4.6), mat("bingkai_papan", "#2a2c30", rough=0.4, metal=0.5), parent=root, bevel=0.05), 0.015)
    papan = bidang("tm_papan", 5.0, 2.5, (0, 7.5, 4.6), m, parent=root)
    OBJ.update(papan_pr=pr, papan_k=K_)
    for sx in (-1, 1):                                              # papan samping (kabur di belakang)
        bidang("tm_papan_sisi", 5.0, 2.5, (sx * 6.2, 7.5, 4.6), m, parent=root)
        G(box("tm_papan_bingkai_sisi", (5.3, 0.25, 2.8), (sx * 6.2, 7.65, 4.6), mat("bingkai_papan", "#2a2c30", rough=0.4, metal=0.5), parent=root, bevel=0.05), 0.015)
    for i, (x, y, rz) in enumerate(((-3.5, -1.0, 0.3), (4.2, -2.4, -0.4), (5.0, -0.6, 1.2))):   # kursi tunggu & koper
        kr = empty(f"tm_kursi{i}", (x, y, 0), root); kr.rotation_euler = (0, 0, rz)
        for k in range(4):
            box(f"tm_kursi{i}_{k}", (0.55, 0.5, 0.06), (-0.84 + k * 0.56, 0, 0.45), mat("kursi_biru", "#2a4a7a", rough=0.5), parent=kr, bevel=0.02)
            box(f"tm_sandaran{i}_{k}", (0.55, 0.06, 0.45), (-0.84 + k * 0.56, 0.24, 0.72), mat("kursi_biru", "#2a4a7a", rough=0.5), parent=kr, bevel=0.02)
    isi = lampu("tm_isi", "AREA", 1400.0, "#ffffff", tuple(TM + Vector((0, -6, 8.5))), ukuran=8.0); arahkan(isi, TM + Vector((0, 2, 1)))
    tampil(root, ["37c"]); tampil(isi, ["37c"])


def koper(nama, loc, warna, parent=None):
    r = empty(nama, loc, parent)
    G(box(nama + "_badan", (0.4, 0.25, 0.6), (0, 0, 0.35), mat(f"koper_{warna}", warna, rough=0.4), parent=r, bevel=0.04), 0.006)
    rod(nama + "_gagang", (0, 0.1, 0.65), (0, 0.1, 0.95), 0.012, mat("besi_hitam", "#222224"), parent=r)
    for sx in (-0.15, 0.15): cyl(nama + "_roda", 0.04, 0.03, (sx, 0, 0.04), mat("ban", "#1a1a1c"), rot=(0, math.pi / 2, 0), parent=r, bevel=0)
    return r


# ---------------------------------------------------------------- tokoh
def bangun_tokoh():
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    t("pengendara", "Pengendara", (0, 0, 0), kulit="#8a5a38", baju="#2a3a5a", celana="#3a4a6a", rambut="#161616", seed=121)
    PNP = [dict(kulit="#8a5a38", baju="#e8e2d2", celana="#2a2a30", rambut="#161616"),
           dict(kulit="#9a6a44", baju="#c4402a", celana="#2c3550", gaya_rambut="bun", rambut="#161616"),
           dict(kulit="#e0b890", baju="#3a6a4a", celana="#d8d0c0", rambut="#2a1a12"),
           dict(kulit="#8a5a38", baju="#5a5a6a", celana="#2a2a30", topi="peci", warna_topi="#161616"),
           dict(kulit="#9a6a44", baju="#e8c84a", celana="#3a3a40", tinggi=0.72, rambut="#161616")]
    for i, lk in enumerate(PNP):
        t(f"pnp{i}", f"Penumpang{i}", tuple(TM), seed=130 + i, **lk)
    # tas punggung untuk dua penumpang
    for i in (0, 2):
        G(box(f"tas{i}", (0.34, 0.18, 0.42), (0, 0.27, 0.22), mat(f"tas_{i}", ["#1e1e20", "#8a3a2a"][i // 2], rough=0.6), parent=TKH[f"pnp{i}"]["spine"],
              bevel=0.05), 0.008)


SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_37b():
    """Pengendara di motor yang berhenti, melap abu dari kaca helm yang dipegangnya."""
    n = "37b"; a, b, _ = RANGE[n]
    jok = Vector((-0.3, -4.4, 0.85))
    atur(n, pengendara=dict(loc=(jok.x, jok.y - 0.05, jok.z - 0.47 - 0.02), rz=0.0,
                             pose=dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.4, knR=1.4, spine=(0.3, 0, 0), neck=(0.35, 0, 0)),
                             ekspr="tegang"))
    pg = TKH["pengendara"]
    hp = Vector((jok.x + 0.05, jok.y - 0.55, jok.z + 0.23))                   # helm di depan dada, kaca menghadap atas-depan
    hm = OBJ["helm"]; hm.location = hp; hm.rotation_euler = (-1.0, 0, 0.2)
    raih(pg, "L", hp + Vector((-0.17, 0.02, -0.02)), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06))
    awal = None
    for g in range(a - 1, b + 1, 2):
        u = (g - a) / 14.0
        tgt = hp + Vector((0.06 * math.sin(u * 2 * math.pi), -0.09, 0.16 + 0.015 * math.cos(u * 2 * math.pi)))
        if awal is None: awal = raih(pg, "R", tgt, g, dur=1, tahan=False, titik=(0, -0.03, -0.06)); continue
        p, _ = ik(pg, "R", tgt, g, (0, -0.03, -0.06), awal); awal = p
        pose(pg, g - 1, dur=1, overshoot=0, tahan=False, shR=(p[0], p[1], 0), elR=p[2])
    kedip(pg, a + 20)
    c, rg, tg = cam(n, (1.5, -7.3, 1.55), (-0.2, -4.7, 1.2), 35, goyang=0.0012)
    kunci(rg, "location", [(a, (1.5, -7.3, 1.55)), (b, (1.4, -7.15, 1.53))])


@shot
def s_37c():
    """Papan keberangkatan: baris demi baris berubah menjadi DIBATALKAN; calon penumpang menatap."""
    n = "37c"; a, b, _ = RANGE[n]
    pr = OBJ["papan_pr"]; nb = OBJ["papan_k"]["n"]
    f0, f1 = a + 4, a + int((b - a) * 0.6)
    for i in range(nb + 1):
        pr.default_value = float(i); pr.keyframe_insert("default_value", frame=int(f0 + (f1 - f0) * i / nb))
    for fc in bpy.data.materials["papan_bandara"].node_tree.animation_data.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
    tempat = [(-1.4, 1.2, 0.15), (-0.7, 1.6, -0.1), (1.0, 1.0, -0.25), (1.8, 2.2, 0.2), (-0.95, 1.95, 0.05)]
    for i, (x, y, rz) in enumerate(tempat):
        atur(n, **{f"pnp{i}": dict(loc=tuple(TM + Vector((x, y, 0))), rz=math.pi + rz, lihat=(0.0, -0.35), ekspr="khawatir" if i % 2 else "netral")})
    koper("koper0", tuple(TM + Vector((-1.75, 1.0, 0))), "#2a5a8a"); koper("koper1", tuple(TM + Vector((1.35, 0.85, 0))), "#8a8a90")
    for k_ in ("koper0", "koper1"): tampil(bpy.data.objects[k_], ["37c"])
    pose(TKH["pnp2"], K(n, "ditutup"), dur=10, spine=(0.0, 0, 0), neck=(0.2, 0, 0))                     # kepala tertunduk
    ekspresi(TKH["pnp2"], K(n, "ditutup"), "khawatir", dur=8)
    lihat(TKH["pnp1"], a + 30, yaw=0.5, pitch=-0.2, dur=10)
    c, rg, tg = cam(n, tuple(TM + Vector((0.6, -3.2, 1.5))), tuple(TM + Vector((0.0, 7.5, 4.3))), 40, goyang=0.0012)
    kunci(rg, "location", [(a, tuple(TM + Vector((0.6, -3.2, 1.5)))), (b, tuple(TM + Vector((0.5, -2.7, 1.5))))])


def bangun():
    atur_suasana()
    bangun_jalan(); bangun_terminal()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    t_abu = tetes("butir_abu_n", (0.02, 0.02, 0.006), "#a8a49c", rough=1.0)
    abu = hujan("hujan_abu_n", t_abu, 12000, 24, 16, 8, 0.6, miring=0.2, seed=37, acak_rot=True, pusat=(0, -5))
    tampil(t_abu, []); tampil(abu, ["37b"])
    terapkan_tampil()
    laporan_ik()
