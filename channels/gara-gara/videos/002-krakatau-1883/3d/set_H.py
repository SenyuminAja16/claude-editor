"""Set H — Batavia (9a–9d, 17e, 35a). Satuan meter.

Ruang-ruang terpisah:
  JALAN  (0, −500): jalan kota Minggu sore 26 Agustus; barat = −X. Orang menoleh ke barat, delman berhenti (9a).
  KANTOR (0, 400):  kantor agen Lloyd's — jendela (+Y), meja telegraf berdiri di dinding +X (9b sore, 9c, 9d malam).
  PABRIK (40, 400): ruang pengukur tekanan pabrik gas kota; jarum melonjak (17e).
  PELABUHAN (0, 0): senja merah menyala berbulan-bulan sesudahnya; laut di +Y (barat), orang di dermaga batu (35a).
Agen Lloyd's tidak disebut namanya di narasi; wajah generik.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=50, bloom_kuat=0.4, bloom_ambang=1.1)
JL = Vector((0, -500, 0)); KT = Vector((0, 400, 0)); PB = Vector((40, 400, 0))
DALAM = ["9b", "9c", "9d", "17e"]

#        langit (bawah, tengah, atas, kuat)               matahari (E, warna, elev, az)  ev
SUASANA = {
    "9a":  (("#f2d6a8", "#c8c8c8", "#7a9ab8", 1.0), (3.2, "#ffd9a8", 24, 180), 0.0),
    "9b":  (("#f2d6a8", "#c8c8c8", "#7a9ab8", 0.6), (0.6, "#ffd9a8", 24, 180), 0.1),
    "9c":  (("#f2d6a8", "#c8c8c8", "#7a9ab8", 0.6), (0.6, "#ffd9a8", 24, 180), 0.1),
    "9d":  (("#1a1e2a", "#12141e", "#0a0a12", 0.25), (0.0, "#8aa0d0", 30, 0), 0.4),
    "17e": (("#d8d0c0", "#a8b0b8", "#7a8a9a", 0.6), (0.8, "#fff0dc", 50, 120), 0.2),
    "35a": (("#ff5a24", "#c83a34", "#3a2244", 1.25), (2.2, "#ff6a30", 3, 90), 0.1),
}


def atur_suasana():
    L = Langit(*SUASANA["9a"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 1.0, "#ffffff", (0, 0, 0), sudut=0.04)
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v[2] for n, v in SUASANA.items()})


# ---------------------------------------------------------------- jalan kota (9a)
def bangun_jalan():
    root = empty("jalan", tuple(JL))
    box("jalan_tanah", (260, 120, 0.2), (0, 0, -0.1), mat_textured("tanah_jalan", "#b8a07a", "#9a845e", "cloth", 6, rough=0.95), parent=root, bevel=0)
    for sy in (-1, 1):
        box("jalan_trotoar", (240, 2.6, 0.18), (0, sy * 5.6, 0.09), mat("trotoar", "#a89c88", rough=0.9), parent=root, bevel=0.02)
        box("jalan_parit", (240, 0.6, 0.05), (0, sy * 4.1, 0.02), mat("parit", "#5a5446", rough=0.6), parent=root, bevel=0)
    r = random.Random(21); JD = mat_kaca_kuning()
    WAR = ["#e8dcc4", "#d8c8a0", "#eae2d0", "#c9b08a", "#e2d0b0"]; ATP = ["#a8432e", "#8a3a2a", "#9a5a3a"]
    for sy, rz in ((1, 0.0), (-1, math.pi)):
        x = -110.0
        while x < 110:
            s = r.uniform(0.95, 1.1)
            if r.random() < 0.18 and abs(x) > 12:
                rumah_kolonial(f"jl_kolonial{sy}_{int(x)}", x + 4, sy * 16, 0, s=0.9, rz=rz).parent = root; x += 11; continue
            ro, jd = ruko(f"jl_ruko{sy}_{int(x)}", x, sy * 12.4, 0.18, s=s, rz=rz, dinding=r.choice(WAR), atap=r.choice(ATP), lantai=r.choice((2, 2, 3)))
            ro.parent = root; x += 6.0 * s + 0.15
    for i, x in enumerate((-46, -18, 14, 38, 66)):
        for sy in (-1, 1):
            p, t = pohon(f"jl_pohon{i}{sy}", x + sy * 3, sy * 6.4, 0.18, r.uniform(7, 9), r.uniform(2.6, 3.4), 30 + i * 2 + sy, warna="#3a6a30")
            p.parent = root; goyang_pohon(t, F0, F1, kuat=0.02, periode=70, fase=i)
    for i, x in enumerate((-30, 0, 30, 60)):                            # tiang lampu gas
        for sy in (-1, 1):
            cyl(f"jl_tiang_lampu{i}{sy}", 0.06, 3.4, (x, sy * 4.6, 1.7), mat("besi_hitam", "#222224", rough=0.5), parent=root, bevel=0)
            box(f"jl_lampu{i}{sy}", (0.3, 0.3, 0.4), (x, sy * 4.6, 3.55), mat("lampu_jalan_m", "#e8e0c8", rough=0.3), parent=root, bevel=0.03)
    OBJ["jalan"] = root
    tampil(root, ["9a"])
    # delman bergerak ke barat (−X), berhenti mendadak saat bunyi
    DL = delman("jl_delman", tuple(JL + Vector((22, -1.6, 0))), rz=math.pi, warna="#2a3a5a")
    OBJ["delman"] = DL; tampil(DL["root"], ["9a"])
    pd = pedati("jl_pedati", tuple(JL + Vector((-28, 1.8, 0))), rz=0.0); tampil(pd["root"], ["9a"])
    burung("jl_burung", 6, (JL.x - 10, JL.y), 25, 22, F0 - 30, F1 + 30, seed=12, warna="#2a2a2a", besar=0.3)


# ---------------------------------------------------------------- kantor agen (9b–9d)
def bangun_kantor():
    root = empty("kantor", tuple(KT))
    W, Dd, H = 6.0, 5.0, 3.2
    DIN = mat_textured("dinding_kantor", "#e8dcc0", "#d8c8a4", "cloth", 3, rough=0.9)
    LT = mat_textured("lantai_kantor", "#8a5a33", "#6a4224", "planks", 1.8, rough=0.7)
    box("kt_lantai", (W, Dd, 0.1), (0, 0, -0.05), LT, parent=root, bevel=0)
    box("kt_plafon", (W, Dd, 0.1), (0, 0, H + 0.05), DIN, parent=root, bevel=0)
    box("kt_dinding_kiri", (0.15, Dd, H), (-W / 2, 0, H / 2), DIN, parent=root, bevel=0)
    box("kt_dinding_kanan", (0.15, Dd, H), (W / 2, 0, H / 2), DIN, parent=root, bevel=0)
    box("kt_dinding_bawah", (W, 0.15, H), (0, -Dd / 2, H / 2), DIN, parent=root, bevel=0)
    # dinding jendela (+Y) disusun di sekeliling lubang jendela x −2.3..−0.7, z 0.9..2.5
    WY = Dd / 2
    for (x0, x1, z0, z1) in ((-W / 2, -2.3, 0, H), (-0.7, W / 2, 0, H), (-2.3, -0.7, 0, 0.9), (-2.3, -0.7, 2.5, H)):
        box("kt_dinding_jendela", (x1 - x0, 0.15, z1 - z0), ((x0 + x1) / 2, WY, (z0 + z1) / 2), DIN, parent=root, bevel=0)
    box("kt_lis_bawah", (W, 0.04, 0.18), (0, WY - 0.09, 0.09), kayu_gelap(), parent=root, bevel=0)
    panes = []
    for i, (px, pz) in enumerate(((-1.9, 1.3), (-1.1, 1.3), (-1.9, 2.1), (-1.1, 2.1))):
        pr = empty(f"kt_daun{i}", (px, WY - 0.02, pz), root)
        for dx, dz, w, h in ((0, 0.37, 0.8, 0.06), (0, -0.37, 0.8, 0.06), (-0.37, 0, 0.06, 0.8), (0.37, 0, 0.06, 0.8)):
            box(f"kt_kusen{i}", (w, 0.06, h), (dx, 0, dz), kayu_gelap(), parent=pr, bevel=0.005)
        panes.append(pr)
    OBJ["kaca_kantor"] = panes
    # pemandangan luar jendela: langit + atap-atap
    luar = mat("kt_luar", "#e8d8b0", emit="#e8d8b0", strength=1.0)
    bidang("kt_luar_langit", 30, 14, (-1.5, WY + 14, 4), luar, parent=root)
    em = luar.node_tree.nodes["Principled BSDF"].inputs["Emission Color"]
    per_shot(em, "default_value", {"9b": (*lin("#f0d8a8"), 1), "9c": (*lin("#f0d8a8"), 1), "9d": (*lin("#141a2c"), 1)}, bawaan=(*lin("#f0d8a8"), 1))
    for i, (x, h) in enumerate(((-6, 6), (-2, 8), (2.5, 5.5), (-9, 7))):
        G(box(f"kt_luar_atap{i}", (4.5, 3, h), (x, WY + 8, h / 2 - 5.0), mat("kt_atap_luar", "#6a4a3a", rough=0.9), parent=root, bevel=0.05), 0.02)
    # meja telegraf berdiri di dinding +X
    KY = kayu_gelap(); KN = mat("kuningan", "#c99a3e", rough=0.3, metal=0.8); HT = mat("besi_hitam", "#222224", rough=0.5)
    G(box("kt_meja", (0.75, 1.6, 0.06), (2.55, 0.2, 0.78), KY, parent=root, bevel=0.01), 0.008)
    box("kt_meja_badan", (0.7, 1.55, 0.75), (2.6, 0.2, 0.38), mat_textured("kt_meja_papan", "#6a4224", "#4a2c18", "planks", 2, rough=0.7), parent=root, bevel=0.02)
    # kunci Morse: dasar, tuas pada sumbu Y, kenop di ujung (−X, ke arah agen)
    kunci_root = empty("kt_morse", (2.38, 0.6, 0.81), root)
    box("kt_morse_dasar", (0.2, 0.09, 0.02), (0, 0, 0.01), KY, parent=kunci_root, bevel=0.003)
    pv = empty("kt_morse_poros", (0.04, 0, 0.045), kunci_root)
    box("kt_morse_tuas", (0.16, 0.022, 0.012), (-0.06, 0, 0), KN, parent=pv, bevel=0.002)
    G(cyl("kt_morse_kenop", 0.018, 0.012, (-0.135, 0, 0.012), mat("kenop_hitam", "#111111", rough=0.3), parent=pv), 0.004)
    cyl("kt_morse_pegas", 0.006, 0.04, (0.06, 0, 0.025), KN, parent=kunci_root, bevel=0)
    OBJ["morse_poros"] = pv; OBJ["morse_kenop"] = Vector(KT) + Vector((2.38 + 0.04 - 0.135, 0.6, 0.81 + 0.045 + 0.02))
    # sounder, kertas, lampu meja, cangkir
    G(box("kt_sounder", (0.16, 0.12, 0.08), (2.7, 0.92, 0.85), KN, parent=root, bevel=0.01), 0.005)
    box("kt_kertas", (0.21, 0.29, 0.004), (2.42, -0.35, 0.815), mat_gambar("kt_kertas_m", tekstur("buku_kapal_kosong.png"), rough=0.9), parent=root, bevel=0).rotation_euler = (0, 0, 0.15)
    cyl("kt_tinta", 0.03, 0.06, (2.7, -0.2, 0.84), mat("kaca_tinta", "#1a1a2a", rough=0.1), parent=root)
    cg = empty("kt_cangkir", (2.62, -0.6, 0.81), root)
    cyl("kt_cangkir_m", 0.04, 0.08, (0, 0, 0.04), mat("porselen", "#f2f0ea", rough=0.2), parent=cg, bevel=0.005)
    OBJ["cangkir"] = cg
    # lemari arsip, peta di dinding, kursi
    G(box("kt_lemari", (1.2, 0.5, 2.0), (-2.1, -2.2, 1.0), KY, parent=root, bevel=0.03), 0.012)
    bidang("kt_peta_dinding", 1.4, 1.0, (-W / 2 + 0.09, -0.6, 1.8), mat_gambar("kt_peta_m", tekstur("peta_morris_kosong.png"), rough=0.9),
           rot=(0, 0, math.pi / 2), parent=root)
    # lampu minyak gantung
    lr, ll = lantern("kt_lampu", (0.3, 0.2, 2.6), HT, mat("kt_lampu_kaca", "#ffcf87", rough=0.1, emit="#ffb357", strength=14), energy=90, parent=root)
    rod("kt_lampu_tali", (0.3, 0.2, 2.85), (0.3, 0.2, H), 0.01, HT, parent=root)
    OBJ["lampu_kantor"] = lr
    for o in lr.children:
        if o.type == "MESH": o.visible_shadow = False
    per_shot(ll.data, "energy", {"9b": 25, "9c": 25, "9d": 220}, bawaan=25)
    isi = lampu("kt_isi", "AREA", 60.0, "#ffe2bc", tuple(KT + Vector((-1.5, 1.5, 2.4))), ukuran=2.0); arahkan(isi, KT + Vector((1.5, 0, 0.9)))
    per_shot(isi.data, "energy", {"9b": 120, "9c": 120, "9d": 35}, bawaan=120)
    per_shot(isi.data, "color", {"9b": lin("#ffe2bc"), "9c": lin("#ffe2bc"), "9d": lin("#7a8ac0")}, bawaan=lin("#ffe2bc"))
    tampil(root, ["9b", "9c", "9d"]); tampil(isi, ["9b", "9c", "9d"])
    # 9d: kaca bergetar, cangkir bergemeletuk, lampu berayun keras
    a, b, _ = RANGE["9d"]
    for i, p in enumerate(panes):
        ayun(p, "location", (0.004, 0.003, 0.002), 3, a, b, fase=i * 0.7, langkah=1)
    ayun(cg, "location", (0.003, 0.003, 0.0), 2, a, b, langkah=1)
    ayun(lr, "rotation_euler", (0.22, 0.12, 0.0), 40, a, b, langkah=3)
    ayun(lr, "rotation_euler", (0.05, 0.03, 0.0), 80, *RANGE["9b"][:2], langkah=6)


# ---------------------------------------------------------------- pabrik gas (17e)
def bangun_pabrik():
    root = empty("pabrik", tuple(PB))
    BATA = mat_textured("bata_pabrik", "#8a4a36", "#6a3426", "planks", 0.5, rough=0.9)
    box("pb_lantai", (10, 8, 0.1), (0, 0, -0.05), mat("lantai_semen", "#7a746a", rough=0.85), parent=root, bevel=0)
    box("pb_dinding", (10, 0.3, 5), (0, 2.0, 2.5), BATA, parent=root, bevel=0)
    for sx in (-1, 1): box("pb_dinding_sisi", (0.3, 8, 5), (sx * 5, -2, 2.5), BATA, parent=root, bevel=0)
    for x in (-3, 3):                                                     # jendela tinggi bercahaya
        box(f"pb_jendela{x}", (1.6, 0.05, 1.6), (x, 1.84, 3.6), mat("pb_jendela_m", "#f0e8d0", emit="#f0e8d0", strength=2.0), parent=root, bevel=0)
    PIPA = mat("pipa_besi", "#3a4a44", rough=0.45, metal=0.5); KN = mat("kuningan", "#c99a3e", rough=0.3, metal=0.8)
    for i, z in enumerate((0.7, 1.15)):
        G(cyl(f"pb_pipa{i}", 0.16, 9.5, (0, 1.6, z), PIPA, rot=(0, math.pi / 2, 0), parent=root), 0.012)
        for x in (-3.5, -1, 1.5, 4):
            cyl(f"pb_flens{i}", 0.21, 0.06, (x, 1.6, z), PIPA, rot=(0, math.pi / 2, 0), parent=root, bevel=0.01)
    G(cyl("pb_pipa_tegak", 0.14, 3.8, (1.6, 1.6, 2.6), PIPA, parent=root), 0.012)
    kr = empty("pb_keran", (-1.6, 1.25, 1.15), root)
    G(torus("pb_keran_roda", 0.22, 0.025, (0, 0, 0), mat("keran_merah", "#a02a22", rough=0.5), rot=(math.pi / 2, 0, 0), parent=kr), 0.006)
    for k in range(4):
        a = k * math.pi / 4; rod("pb_keran_jari", (0, 0, 0), (0.22 * math.cos(a), 0, 0.22 * math.sin(a)), 0.012, mat("keran_merah", "#a02a22"), parent=kr)
    # pengukur tekanan (manometer) di pipa tegak
    gp = empty("pb_manometer", (1.6, 1.35, 1.75), root); gp.rotation_euler = (math.pi / 2, 0, 0)
    G(cyl("pb_mano_badan", 0.24, 0.08, (0, 0, 0), KN, parent=gp, bevel=0.01), 0.006)
    cyl("pb_mano_muka", 0.21, 0.01, (0, 0, 0.045), mat("muka_putih", "#f2eee0", rough=0.6), parent=gp, bevel=0)
    for k in range(11):
        a = math.radians(-135 + 27 * k)
        box(f"pb_mano_garis{k}", (0.012, 0.045 if k % 5 == 0 else 0.03, 0.004), (0.17 * math.sin(a), 0.17 * math.cos(a), 0.052),
            mat("tinta_hitam", "#111111"), rot=(0, 0, -a), parent=gp, bevel=0)
    box("pb_mano_merah", (0.05, 0.02, 0.004), (0.17 * math.sin(math.radians(120)), 0.17 * math.cos(math.radians(120)), 0.052),
        mat("tanda_merah", "#c02a22"), rot=(0, 0, -math.radians(120)), parent=gp, bevel=0)
    jr = empty("pb_jarum", (0, 0, 0.058), gp)
    box("pb_jarum_m", (0.012, 0.17, 0.004), (0, 0.07, 0), mat("jarum_hitam", "#1a1a1a", rough=0.3), parent=jr, bevel=0)
    cyl("pb_jarum_poros", 0.015, 0.008, (0, 0, 0), KN, parent=jr, bevel=0)
    OBJ["jarum"] = jr; OBJ["mano"] = gp
    # jarum: tenang bergetar kecil, lalu melonjak ke merah dan bergetar
    a, b, _ = RANGE["17e"]; fl = K("17e", "melonjak")
    sudut = lambda d: -math.radians(d)
    keys = [(a - 1, sudut(-60)), (fl - 2, sudut(-58)), (fl + 2, sudut(130)), (fl + 5, sudut(108)), (fl + 8, sudut(124)), (fl + 12, sudut(114)), (b, sudut(118))]
    for f, v in keys:
        jr.rotation_euler = (0, 0, v); jr.keyframe_insert("rotation_euler", index=2, frame=f)
    ayun(jr, "rotation_euler", (0, 0, 0.03), 4, fl + 12, b, langkah=1)
    isi = lampu("pb_isi", "AREA", 260.0, "#fff0dc", tuple(PB + Vector((-1.0, -3.0, 3.2))), ukuran=3.0); arahkan(isi, PB + Vector((1.4, 1.4, 1.5)))
    tampil(root, ["17e"]); tampil(isi, ["17e"])


# ---------------------------------------------------------------- pelabuhan senja (35a)
def bangun_pelabuhan():
    root = empty("pelabuhan")
    Ls = PU.laut("laut", pusat=(0, 200), spasial=80, ulang=9, resolusi=12, warna="#3a2a3a", warna_jauh="#5a2a2a", tinggi=0.25, angin=6, z=-0.05)
    OBJ["laut"] = Ls
    BT = mat_textured("batu_dermaga", "#6a625a", "#4a443e", "planks", 1.0, rough=0.9)
    box("pl_dermaga", (160, 14, 2.2), (0, -6, 0.0), BT, parent=root, bevel=0.05)
    box("pl_tanah", (220, 60, 0.4), (0, -40, 0.9), mat("pl_tanah_m", "#6a5a48", rough=0.95), parent=root, bevel=0)
    for i, x in enumerate(range(-70, 80, 9)):
        cyl(f"pl_tambat{i}", 0.18, 0.5, (x, 0.4, 1.35), mat("besi_hitam", "#222224", rough=0.5), parent=root, bevel=0.02)
    r = random.Random(35)
    for i, x in enumerate(range(-90, 95, 16)):
        if abs(x) < 10: continue
        g = gudang(f"pl_gudang{i}", x, -22, 1.1, s=0.9, rz=math.pi) if i % 2 else ruko(f"pl_ruko{i}", x, -20, 1.1, s=1.1, rz=math.pi,
                                                                                      dinding=r.choice(["#e8dcc4", "#d8c8a0"]), lantai=2)[0]
        g.parent = root
    for i, (x, y, rz, pj) in enumerate(((-60, 70, 0.3, 26), (55, 120, -0.2, 30), (8, 210, 0.1, 24))):
        KP = PU.kapal_layar(f"pl_kapal{i}", panjang=pj, tiang=3 if pj > 25 else 2); KP["root"].location = (x, y, 0); KP["root"].rotation_euler = (0, 0, rz)
        KP["root"].parent = root; PU.bergoyang(KP["root"], amp_rot=(0.012, 0.006, 0), amp_z=0.08, periode=120, fase=i, langkah=8)
    for i, (x, y) in enumerate(((-14, 16), (-8, 24), (20, 14), (30, 30))):
        p = PU.perahu_nelayan(f"pl_perahu{i}", warna=["#2f7fb8", "#c4402a", "#2f8a5a", "#e8c23a"][i], pita="#f2f0ea", panjang=5.5)
        p.location = (x, y, -0.02); p.rotation_euler = (0, 0, r.uniform(-0.6, 0.6)); p.parent = root
        PU.bergoyang(p, amp_rot=(0.03, 0.02, 0), amp_z=0.1, periode=70, fase=i * 1.3, langkah=6)
    # matahari merah besar di cakrawala barat (+Y) + awan berlapis merah
    sphere("pl_matahari", 30, (-60, 1800, 25), mat("pl_matahari_m", "#ffb070", emit="#ff8a40", strength=6.0), seg=32, parent=root)
    for o in awan("pl_awan1", (0, 1500, 120), 900, n=9, warna="#ff7a4a", seed=3, tinggi=0.25, emit=1.5) + \
            awan("pl_awan2", (-300, 1200, 220), 700, n=7, warna="#d84a4a", seed=4, tinggi=0.2, emit=1.0):
        o.parent = root
    burung("pl_burung", 7, (0, 80), 50, 30, F0 - 30, F1 + 30, seed=35, warna="#1a1418", besar=0.4)
    tampil(root, ["35a"]); tampil(Ls["laut"], ["35a"]); tampil(Ls["jauh"], ["35a"])


# ---------------------------------------------------------------- tokoh
def bangun_tokoh():
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    J = tuple(JL)
    t("agen", "AgenLloyds", tuple(KT), kulit="#e6b896", baju="#ece6d6", celana="#e2dccb", rambut="#6a4a2a", kumis="#6a4a2a", alis="#5a3a22", seed=71)
    t("pekerja", "PekerjaGas", tuple(PB), kulit="#8a5a38", baju="#5a6a7a", celana="#2c3550", topi="peci", warna_topi="#161616", seed=72)
    t("kusir", "Kusir", (0.15, 0, 0.99), math.pi / 2, parent=OBJ["delman"]["root"], kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="straw",
      warna_topi="#c9a66b", seed=73)
    # pejalan kaki jalan kota
    WARGA = [
        ("w_pikul", dict(kulit="#8a5a38", baju="#c8b890", celana="#3a3a40", topi="straw", warna_topi="#c9a66b")),
        ("w_ibu", dict(kulit="#9a6a44", baju="#c4402a", celana="#3a2a5a", sarung="#6a3a2a", gaya_rambut="bun", rambut="#1b1b1b")),
        ("w_tuan", dict(kulit="#e6b896", baju="#ece6d6", celana="#e2dccb", rambut="#8a6a3a", topi="captain", warna_topi="#ece6d6", kumis="#8a6a3a")),
        ("w_nona", dict(kulit="#eac0a0", baju="#7a8ab8", celana="#7a8ab8", sarung="#7a8ab8", gaya_rambut="bun", rambut="#8a5a2a")),
        ("w_pedagang", dict(kulit="#e0b890", baju="#2a3a5a", celana="#1e2028", rambut="#1b1b1b")),
        ("w_bocah", dict(kulit="#8a5a38", baju="#e8e2d2", celana="#8a3a2a", tinggi=0.7)),
        ("w_pemuda", dict(kulit="#9a6a44", baju="#3c6a4a", celana="#e6e0d0", topi="peci", warna_topi="#161616")),
    ]
    for i, (k, look) in enumerate(WARGA):
        t(k, k.capitalize(), J, seed=80 + i, **look)
    # orang di dermaga senja (35a)
    PEL = [
        ("p1", dict(kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="peci", warna_topi="#161616")),
        ("p2", dict(kulit="#9a6a44", baju="#8a3a2a", celana="#3a2a5a", sarung="#6a3a2a", gaya_rambut="bun")),
        ("p3", dict(kulit="#e6b896", baju="#ece6d6", celana="#e2dccb", topi="captain", warna_topi="#ece6d6")),
        ("p4", dict(kulit="#8a5a38", baju="#c8b890", celana="#3a3a40", topi="straw", warna_topi="#c9a66b")),
        ("p5", dict(kulit="#8a5a38", baju="#3a5a8a", celana="#e6e0d0", tinggi=0.72)),
        ("p6", dict(kulit="#e0b890", baju="#2a3a5a", celana="#1e2028")),
    ]
    for i, (k, look) in enumerate(PEL):
        t(k, "Pelabuhan" + k, (0, 0, 1.1), seed=90 + i, **look)


# ---------------------------------------------------------------- shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_9a():
    """Jalan kota Batavia sore: bunyi dari barat, orang-orang berhenti dan menoleh; delman berhenti."""
    n = "9a"; a, b, _ = RANGE[n]
    J = JL; fb = K(n, "bunyi")
    pos = {  # k: (lokasi awal, lokasi tujuan jalan, rz awal)
        "w_pikul": ((4.0, -4.8), (1.5, -4.8)), "w_ibu": ((9.0, 5.0), (11.0, 5.0)), "w_tuan": ((-2.0, 5.4), (0.5, 5.4)),
        "w_nona": ((-2.7, 5.9), (-0.2, 5.9)), "w_pedagang": ((13.0, -5.6), None), "w_bocah": ((6.0, 1.5), (8.5, 0.5)),
        "w_pemuda": ((1.0, -2.0), (3.0, -1.0)),
    }
    for i, (k, (p0, p1)) in enumerate(pos.items()):
        P0 = J + Vector((*p0, 0.18 if abs(p0[1]) > 4.3 else 0.0))
        rz0 = hadap(p0, p1) if p1 else -1.2
        atur(n, **{k: dict(loc=tuple(P0), rz=rz0, ekspr="netral")})
        Pp = TKH[k]; fs = fb + 3 + (i * 3) % 8
        if p1:
            P1 = J + Vector((*p1, P0.z))
            jalan(Pp, a, fs, P0, P0 + (P1 - P0) * 0.45, langkah=8, rotz=rz0)
        putar(Pp, fs, -math.pi / 2 + random.Random(i).uniform(-0.25, 0.25), dur=9)     # menghadap barat (−X): rz −π/2 → hadap (−1, 0)
        lihat(Pp, fs + 4, yaw=0.0, pitch=0.12, dur=8)
        ekspresi(Pp, fs + 2, "kaget" if i % 2 else "khawatir", dur=5)
    pose(TKH["w_pedagang"], a, dur=1, spine=(0.3, 0, 0), shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0), elL=0.6, elR=0.6)
    pose(TKH["w_pedagang"], fb + 5, dur=7, spine=(0, 0, 0), shL=(0, 0.05, 0), shR=(0, 0.05, 0), elL=0.12, elR=0.12)
    # delman: jalan ke −X, berhenti mendadak saat bunyi
    DL = OBJ["delman"]; r = DL["root"]
    x0, xs = 22.0, 14.0
    xf = x0 - (x0 - xs) * (fb - (a - 30)) / (fb + 10 - (a - 30))
    kunci(r, "location", [(a - 30, tuple(J + Vector((x0, -1.6, 0)))), (fb, tuple(J + Vector((xf, -1.6, 0)))), (fb + 10, tuple(J + Vector((xs, -1.6, 0))))])
    putar_roda(DL["roda"], DL["r"], a - 30, fb + 10, x0 - xs)
    langkah_hewan(DL["kuda"], a - 30, fb + 8, periode=16)
    kp = DL["kuda"]["leher"]
    kunci(kp, "rotation_euler", [(fb + 4, (0, 0, 0)), (fb + 9, (0, -0.35, 0.15)), (b, (0, -0.25, 0.1))])
    atur(n, kusir=dict(loc=(0.15, 0, 0.99), rz=math.pi / 2, pose=dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45,
                                                                      shL=(-0.8, 0.1, 0), shR=(-0.8, 0.1, 0), elL=0.8, elR=0.8)))
    pose(TKH["kusir"], fb + 6, dur=6, spine=(-0.15, 0, 0), shL=(-1.0, 0.1, 0), shR=(-1.0, 0.1, 0), elL=0.5, elR=0.5)   # tarik tali kekang
    lihat(TKH["kusir"], fb + 10, yaw=0.6, pitch=0.0, dur=8)
    c, rg, tg = cam(n, tuple(J + Vector((-7.5, -3.4, 1.7))), tuple(J + Vector((10, 0.8, 2.0))), 24, goyang=0.0015)
    kunci(rg, "location", [(a, tuple(J + Vector((-7.5, -3.4, 1.7)))), (b, tuple(J + Vector((-6.8, -3.3, 1.7))))], interp="LINEAR")


@shot
def s_9b():
    """Agen Lloyd's di jendela mendengar dentuman, lalu bergegas ke meja telegraf."""
    n = "9b"; a, b, _ = RANGE[n]
    P0 = KT + Vector((-1.5, 1.85, 0)); P1 = KT + Vector((1.9, 0.1, 0))
    atur(n, agen=dict(loc=tuple(P0), rz=math.pi, lihat=(0.0, 0.1), ekspr="khawatir"))
    ag = TKH["agen"]; fd = K(n, "dentuman")
    raih(ag, "L", P0 + Vector((0.32, 0.5, 1.0)), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06))      # tangan di kusen
    fd = a + 8
    lihat(ag, fd, yaw=-0.2, pitch=0.15, dur=6); ekspresi(ag, fd, "tegang", dur=6)
    pose(ag, fd + 2, dur=4, spine=(-0.06, 0, 0), neck=(-0.1, 0, 0))
    f0 = a + 34; f1 = f0 + 40
    pose(ag, f0 - 8, dur=6, shL=(0, 0.05, 0), elL=0.12)
    jalan_ke(ag, f0, f1, P0, P1, langkah=7)
    putar(ag, f1 + 1, math.pi / 2, dur=7)
    raih(ag, "R", OBJ["morse_kenop"] + Vector((0, 0, 0.02)), f1 + 6, dur=7, titik=(0.0, -0.06, -0.1))
    pose(ag, f1 + 6, dur=8, spine=(0.3, 0, 0), neck=(0.25, 0, 0))
    # kamera ikut langkah agen (dulu menoleh lebih lambat dari jalannya → agen keluar bingkai & lewat terlalu dekat lensa)
    u = lambda f: min(1.0, max(0.0, (f - a) / (b - a)))
    mid = (P0 + P1) / 2
    cam(n, tuple(KT + Vector((1.0, -2.25, 1.7))), tuple(KT + Vector((-1.5, 2.2, 1.45))), 32,
        keys_loc=[(u(f0), tuple(KT + Vector((1.0, -2.25, 1.7)))), (u(f1 + 6), tuple(KT + Vector((0.4, -2.25, 1.65))))],
        keys_tgt=[(u(f0), tuple(P0 + Vector((0.0, 0.2, 1.3)))), (u(f0 + 20), tuple(mid + Vector((0.2, 0, 1.15)))),
                  (u(f1 + 6), tuple(P1 + Vector((0.1, 0, 1.05))))], goyang=0.0012)


@shot
def s_9c():
    """Jari mengetuk kunci telegraf: 'Letusan gunung berapi yang kuat, Pulau Krakatowa.'"""
    n = "9c"; a, b, _ = RANGE[n]
    P1 = KT + Vector((1.9, 0.1, 0))
    atur(n, agen=dict(loc=tuple(P1), rz=math.pi / 2, pose=dict(spine=(0.24, 0, 0), neck=(0.2, 0, 0)), lihat=(0.35, 0.1), ekspr="fokus"))
    ag = TKH["agen"]; kn = OBJ["morse_kenop"]; pv = OBJ["morse_poros"]
    raih(ag, "L", KT + Vector((2.3, -0.3, 0.83)), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))    # tangan kiri di kertas
    rr = random.Random(9); TT = (0.0, -0.06, -0.1)
    awal = raih(ag, "R", kn + Vector((0, 0, 0.02)), a - 1, dur=1, tahan=False, titik=TT)
    g = a + 6
    while g < b - 8:
        d = rr.choice((2, 2, 5))                                            # titik / garis
        for f, dz, rot in ((g, 0.02, 0.0), (g + 2, -0.004, 0.09), (g + 2 + d, -0.004, 0.09), (g + 4 + d, 0.02, 0.0)):
            p, _ = ik(ag, "R", kn + Vector((0, 0, dz)), f, TT, awal); awal = p
            pose(ag, f - 1, dur=1, overshoot=0, tahan=False, shR=(p[0], p[1], 0), elR=p[2])
            pv.rotation_euler = (0, -rot, 0); pv.keyframe_insert("rotation_euler", index=1, frame=f)
        g += 6 + d + (rr.choice((0, 0, 6)))
    fokus = empty("fokus_9c", tuple(kn))
    cam(n, tuple(KT + Vector((2.85, 0.95, 1.0))), tuple(kn + Vector((-0.02, -0.02, 0.02))), 50, keys_loc=[(1.0, tuple(KT + Vector((2.84, 0.93, 1.0))))],
        dof=(fokus, 3.2), goyang=0.0008)


@shot
def s_9d():
    """Menjelang pagi: dentuman memekakkan telinga — lampu berayun, kaca bergetar, agen menutup telinga."""
    n = "9d"; a, b, _ = RANGE[n]
    P = KT + Vector((0.3, 0.85, 0))
    atur(n, agen=dict(loc=tuple(P), rz=-0.45, ekspr="meringis", pose=dict(shL=(-2.5, 0.55, 0), shR=(-2.5, 0.55, 0), elL=1.9, elR=1.9,
                                                                        spine=(0.18, 0, 0), neck=(0.15, 0, 0), knL=0.12, knR=0.12)))
    ag = TKH["agen"]
    for f in range(a + 10, b, 22):                                            # tiap dentuman: menciut
        pose(ag, f, dur=3, overshoot=0, spine=(0.32, 0, 0), neck=(0.3, 0, 0), knL=0.25, knR=0.25, tinggi=-0.04)
        pose(ag, f + 8, dur=10, spine=(0.18, 0, 0), neck=(0.15, 0, 0), knL=0.12, knR=0.12, tinggi=0.0)
    lihat(ag, a + 30, yaw=0.5, pitch=-0.1, dur=12)
    cam(n, tuple(KT + Vector((-1.2, -1.6, 1.5))), tuple(KT + Vector((0.3, 0.8, 1.35))), 40, keys_loc=[(1.0, tuple(KT + Vector((-1.05, -1.4, 1.5))))],
        goyang=0.003)


@shot
def s_17e():
    """Pabrik gas kota: jarum pengukur tekanan melonjak sendiri; pekerja terlonjak."""
    n = "17e"; a, b, _ = RANGE[n]
    P = PB + Vector((2.45, 0.75, 0))
    atur(n, pekerja=dict(loc=tuple(P), rz=-2.06, lihat=(0.0, 0.15), ekspr="netral"))
    pk = TKH["pekerja"]; fl = K(n, "melonjak")
    kaget(pk, fl + 3)
    pose(pk, fl + 24, dur=10, spine=(-0.08, 0, 0))
    lihat(pk, fl + 8, yaw=0.2, pitch=0.25, dur=6)
    ekspresi(pk, fl + 22, "kaget", dur=6)
    mp = PB + Vector((1.6, 1.3, 1.75))
    fokus = empty("fokus_17e", tuple(mp))
    cam(n, tuple(PB + Vector((0.3, -2.4, 1.7))), tuple(PB + Vector((2.0, 1.0, 1.6))), 45, keys_loc=[(1.0, tuple(PB + Vector((0.45, -2.25, 1.7))))],
        dof=(fokus, 4.0), goyang=0.0012)


@shot
def s_35a():
    """Senja merah menyala di pelabuhan Batavia: orang-orang di dermaga menatap langit barat."""
    n = "35a"; a, b, _ = RANGE[n]
    tempat = [("p1", (-3.0, -1.5)), ("p2", (-1.6, -2.0)), ("p3", (1.6, -1.2)), ("p4", (3.2, -2.6)), ("p5", (-1.2, -1.4)), ("p6", (5.6, -1.6))]
    rr = random.Random(5)
    for i, (k, (x, y)) in enumerate(tempat):
        atur(n, **{k: dict(loc=(x, y, 1.1), rz=math.pi + rr.uniform(-0.25, 0.25), lihat=(0.0, -0.3), ekspr="terpana")})
    pose(TKH["p3"], a + 50, dur=14, shR=(-2.3, 0.15, 0), elR=0.15)                 # menunjuk langit
    pose(TKH["p3"], a + 150, dur=16, shR=(0, 0.05, 0), elR=0.12)
    lihat(TKH["p5"], a + 90, yaw=0.5, pitch=-0.1, dur=12)                         # bocah menoleh ke ibu
    lihat(TKH["p5"], a + 150, yaw=0.0, pitch=-0.3, dur=12)
    raih(TKH["p2"], "L", (-1.35, -1.7, 1.1 + 0.95), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))   # tangan di bahu bocah
    c, rg, tg = cam(n, (0.8, -8.5, 2.3), (-6, 60, 10), 24, goyang=0.0012)
    kunci(rg, "location", [(a, (0.8, -8.5, 2.3)), (b, (0.6, -6.4, 2.25))])
    kunci(tg, "location", [(a, (-6, 60, 10)), (b, (-10, 60, 16))])


def bangun():
    atur_suasana()
    bangun_jalan(); bangun_kantor(); bangun_pabrik(); bangun_pelabuhan()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    terapkan_tampil()
    laporan_ik()
