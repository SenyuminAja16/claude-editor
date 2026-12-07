"""Set C — lorong & pintu keluar teater 1903 (1b, 4a, 4c, 4d · 4e sesudahnya). Satuan meter. GENERIK; tanpa korban di layar
(storyboard.md "Aturan khusus": himpitan = tangan & lengan bermantel + bayangan kerumunan; lorong sesudahnya kosong).

Lorong membujur sumbu X (x −17…17, y −2…2, plafon 3,4), karpet merah. Dinding utara y = 2: 12 pintu kayu ganda (x −14,3 + 2,6k).
Pintu membuka KE DALAM (ke lorong, −Y) — klaim 6. k3 & k9 ditutup gerbang besi lipat bergembok, k10 tertutup tirai beludru,
k5 berkunci bascule (4c), k6 digedor (1b). 4d: hanya k2 & k7 terbuka, cahaya putih dari luar. Dinding selatan y −2: lengkung ke
balkon yang berpijar jingga (api di baliknya). Asap = volume (kabut) + lapisan asap pipih di bawah plafon.
4e (C-sesudah): lorong yang sama, kosong, asap tipis diam, abu-jingga redup, satu topi wanita berbulu di karpet dekat pintu k5.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import pintu as PN
import teater as TT

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(1904)
XS = [-14.3 + 2.6 * k for k in range(12)]
DW, DH = 1.7, 2.5
SEKARANG = ["1b", "4a", "4c", "4d"]


def M_(n, c, **k):
    return P.M(n, c, **k)


def kabut():
    m = bpy.data.materials.new("asap_volume"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); vol = N.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*lin("#6a625a"), 1)
    vol.inputs["Emission Color"].default_value = (*lin("#ff7a30"), 1)
    L.new(vol.outputs[0], out.inputs["Volume"])
    o = box("asap_ruang", (36, 4.2, 3.6), (0, 0, 1.75), m, bevel=0); o.visible_shadow = False
    per_shot(vol.inputs["Density"], "default_value", {"1b": 0.05, "4a": 0.035, "4c": 0.06, "4d": 0.04, "4e": 0.025}, 0.04)
    per_shot(vol.inputs["Emission Strength"], "default_value", {"4e": 0.004}, 0.02)
    try:
        scn.eevee.volumetric_end = 40; scn.eevee.volumetric_tile_size = "4"
    except Exception: pass


def bangun_dunia():
    Langit("#1a1410", "#1a1410", "#120e0c", 0.2)
    karpet = mat_textured("karpet_merah", "#5a1418", "#481014", "cloth", 18, rough=0.95)
    damask = mat_textured("damask", "#6a1a1e", "#561418", "cloth", 22, rough=0.85)
    kayu = mat_textured("panel_kayu", "#4a2a18", "#3a2012", "wood", 4, rough=0.5)
    emas = TT.EMAS()
    G(box("lantai", (36, 4.4, 0.1), (0, 0, -0.05), karpet, bevel=0))
    box("plafon", (36, 4.4, 0.1), (0, 0, 3.45), mat_textured("plafon_krem", "#c8b48a", "#b8a47a", "cloth", 8, rough=0.85), bevel=0)
    for y in (-1.9, 1.9): G(box("lis_plafon", (36, 0.2, 0.16), (0, y, 3.32), emas, bevel=0.03), 0.008)
    # dinding utara berlubang pintu
    tepi = [-17.5] + sum([[x - DW / 2 - 0.1, x + DW / 2 + 0.1] for x in XS], []) + [17.5]
    for a, b in zip(tepi[0::2], tepi[1::2]):
        w = b - a
        G(box("dinding_u", (w, 0.2, 3.4), ((a + b) / 2, 2.1, 1.7), damask, bevel=0), 0.012)
        G(box("lambri_u", (w, 0.06, 1.0), ((a + b) / 2, 1.98, 0.5), kayu, bevel=0.01), 0.006)
        if w > 0.6:
            sc = (a + b) / 2
            G(box("tempel_lampu", (0.12, 0.08, 0.2), (sc, 1.96, 2.2), emas, bevel=0.02), 0.004)
            bh = sphere("bohlam_dinding", 0.08, (sc, 1.86, 2.36), mat("bohlam", "#fff0d0", emit="#ffd890", strength=2.0), seg=10)
            lampu("sconce", "POINT", 60, "#ffd08a", (sc, 1.7, 2.3), ukuran=0.15)
    for x in XS:
        G(box("atas_pintu", (DW + 0.2, 0.2, 3.4 - DH - 0.3), (x, 2.1, (DH + 0.3 + 3.4) / 2), damask, bevel=0), 0.01)
    # luar: cahaya siang putih bersalju (terlihat lewat pintu yang terbuka)
    box("luar_terang", (36, 0.1, 4), (0, 3.6, 2), mat("luar_putih", "#ffffff", emit="#eef4ff", strength=4.0), bevel=0)
    # pintu-pintu
    OBJ["pintu"] = []
    for k, x in enumerate(XS):
        D = PN.pintu_kayu_1903(f"pintu{k}", (x, 2.0, 0), w=DW, h=DH)
        OBJ["pintu"].append(D)
    for k in (2, 7):                                                  # yang terbuka (ke dalam) — hanya di 4d
        e0, e1 = OBJ["pintu"][k]["daun"]
        per_shot(e0, "rotation_euler", lambda n: (0, 0, math.radians(-82)) if n == "4d" else (0, 0, 0))
        per_shot(e1, "rotation_euler", lambda n: (0, 0, math.radians(82)) if n == "4d" else (0, 0, 0))
        Lp = lampu(f"cahaya_luar{k}", "AREA", 0.0, "#f4f8ff", (XS[k], 2.4, 1.3), ukuran=1.6); arahkan(Lp, (XS[k] - 0.6, -1.5, 0.0))
        per_shot(Lp.data, "energy", {"4d": 2600.0}, 0.0)
    for k in (3, 9):
        PN.gerbang_lipat(f"gerbang{k}", (XS[k], 1.8, 0), w=DW + 0.2, h=DH + 0.05)
    bl = TT.BELUDRU()
    TT.tirai_lipit("tirai_pintu", DW + 0.6, 3.0, (XS[10], 1.75, 0.02), bl, lipit=0.14, r=0.1, seed=11)
    G(rod("rel_tirai_pintu", (XS[10] - 1.2, 1.75, 3.05), (XS[10] + 1.2, 1.75, 3.05), 0.025, emas), 0.004)
    OBJ["bascule"] = PN.kunci_bascule("bascule", (XS[5] + 0.03, 1.915, 0), h=DH - 0.05)
    PN.kunci_bascule("bascule2", (XS[1] + 0.03, 1.915, 0), h=DH - 0.05)
    # dinding selatan dengan lengkung ke balkon (pijar jingga)
    lub = [-10.0, 0.0, 10.0]
    tepi = [-17.5] + sum([[x - 1.2, x + 1.2] for x in lub], []) + [17.5]
    for a, b in zip(tepi[0::2], tepi[1::2]):
        G(box("dinding_s", (b - a, 0.2, 3.4), ((a + b) / 2, -2.1, 1.7), damask, bevel=0), 0.012)
        G(box("lambri_s", (b - a, 0.06, 1.0), ((a + b) / 2, -1.98, 0.5), kayu, bevel=0.01), 0.006)
    pijar = mat("pijar_balkon", "#2a1208", emit="#ff6a1a", strength=3.0)
    OBJ["lampu_api"] = []
    for x in lub:
        G(box("atas_lengkung", (2.6, 0.2, 0.9), (x, -2.1, 2.95), damask, bevel=0), 0.01)
        G(torus("lengkung_emas", 1.2, 0.08, (x, -2.0, 2.5), emas, rot=(math.pi / 2, 0, 0), seg=32), 0.006)
        box("lengkung_pijar", (2.4, 0.1, 2.5), (x, -2.6, 1.25), pijar, bevel=0)
        L = lampu("api_balkon", "AREA", 0.0, "#ff6a20", (x, -2.4, 1.6), ukuran=2.2); arahkan(L, (x, 1.5, 1.0))
        OBJ["lampu_api"].append(L)
    inp = pijar.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keys = []
    for n in ["1b", "4a", "4c", "4d", "4e"]:
        if n not in RANGE: continue
        a, b, _ = RANGE[n]
        for f in range(a, b + 2, 3):
            keys.append((f, rr.uniform(0.25, 0.4) if n == "4e" else rr.uniform(2.2, 4.2)))
    P.kunci_nilai(inp, [(1, 3.0)] + keys)
    for L in OBJ["lampu_api"]:
        kunci(L.data, "energy", [(1, 900.0)] + [(f, v * (300 if v < 1 else 900)) for f, v in keys])
    # isi umum
    isi = lampu("isi_lorong", "AREA", 2500, "#ffb878", (0, 0, 3.2), ukuran=30.0); arahkan(isi, (0, 0, 0))
    per_shot(isi.data, "energy", {"4e": 700.0}, 2500.0)
    dingin = lampu("isi_dingin", "AREA", 0, "#9aa8c0", (0, 0, 3.3), ukuran=30.0); arahkan(dingin, (0, 0, 0))
    per_shot(dingin.data, "energy", {"4e": 1400.0}, 0.0)
    kabut()
    # 4e: topi wanita berbulu tergeletak di karpet dekat pintu k5
    tp = empty("topi_jatuh", (XS[5] - 0.45, 1.35, 0.0)); tp.rotation_euler = (0.25, 0.1, 0.6)
    m = M_("topi_wanita", "#4a2a3a", rough=0.7)
    G(cyl("topi_jatuh_tepi", 0.26, 0.025, (0, 0, 0.015), m, parent=tp, seg=28), 0.004)
    G(cyl("topi_jatuh_puncak", 0.12, 0.09, (0, 0, 0.07), m, parent=tp, seg=20), 0.004)
    G(sphere("topi_jatuh_bulu", 0.08, (0.12, 0.05, 0.12), M_("bulu_topi", "#f2ead8", rough=0.9), scale=(0.5, 1.6, 0.6), parent=tp, seg=12), 0.003)
    tampak_shot(tp, ["4e"])


def bangun_tangan():
    """1b: tangan-tangan dewasa (lengan mantel/jas) menarik kenop & menekan daun pintu k6; bayangan kerumunan dari cahaya jingga di belakang.
    4c: tangan bersarung meraba kunci bascule."""
    a, b, _ = RANGE["1b"]
    D = OBJ["pintu"][6]; xc = XS[6]
    PN.getar_daun(D, a, b, amp=1.4, seed=3)
    tg = []
    # dua tangan menggenggam kenop & menarik (kenop di x ±0,1 dari tengah, y 1,93, z 1,05)
    for i, (dx, lg, kl) in enumerate(((-0.1, "#2a2a30", "#f0c8a8"), (0.1, "#4a3a2a", "#d8a882"))):
        T_ = P.tangan(f"tarik{i}", (xc + dx - 0.01, 1.84, 1.08), rot=(0, 0, math.pi / 2), kulit=kl, lengan=lg, r_lengan=0.045)
        T_["root"].scale = (1.35,) * 3
        P.jari_pose(T_, a, (0.85, 0.9, 0.9, 0.85), dur=1, jempol=(0.3, 0, 0.9))
        for f in range(a, b + 1, 4):
            T_["root"].location = (xc + dx - 0.01, 1.84 - rr.uniform(0.0, 0.05), 1.08 + rr.uniform(-0.01, 0.01))
            T_["root"].keyframe_insert("location", frame=f)
        tg.append(T_)
    # empat tangan menekan daun (telapak ke pintu, jari ke atas)
    for i, (dx, z, lg, kl) in enumerate(((-0.55, 1.5, "#1e2430", "#f2d0b4"), (0.5, 1.35, "#3a3028", "#e8bc98"),
                                         (-0.3, 1.85, "#2e3a2e", "#f0c8a8"), (0.62, 1.8, "#4a3a2a", "#d8a882"))):
        T_ = P.tangan(f"tekan{i}", (xc + dx, 1.9, z - 0.045), rot=(0, 0, math.pi / 2), kulit=kl, lengan=lg, r_lengan=0.045)
        T_["root"].scale = (1.35,) * 3
        T_["wr"].rotation_euler = (0, -math.pi / 2, 0)
        P.jari_pose(T_, a, (0.1, 0.05, 0.1, 0.15), dur=1)
        for f in range(a, b + 1, 3):
            T_["root"].location = (xc + dx + rr.uniform(-0.01, 0.01), 1.9 + rr.uniform(-0.02, 0.0), z - 0.045)
            T_["root"].keyframe_insert("location", frame=f)
        tg.append(T_)
    for i, T_ in enumerate(tg):                       # lengan baju diperpanjang ke luar bingkai (badan di belakang kamera)
        lg = T_["root"].children[0].data.materials[0]
        G(cyl(f"lengan_panjang{i}", 0.04, 1.0, (-0.85, 0, -0.02 * i), lg, rot=(0, math.pi / 2 + 0.12, 0), r2=0.045, parent=T_["root"], seg=12), 0.004)
        tampak_shot(T_["root"], ["1b"])
    # bayangan kerumunan: siluet berdiri di antara lampu jingga & pintu (di luar bingkai)
    for k in range(7):
        src = TT.penonton_src(("pria_b", "wanita_b", "pria_b")[k % 3], k % 5)
        e = P.instance("kerumunan", src, (xc - 1.5 + k * 0.5, -0.9 + rr.uniform(-0.2, 0.2), 0), rotz=math.pi + rr.uniform(-0.4, 0.4))
        tampak_shot(e, ["1b"])
        for f in range(a, b + 1, 6):
            e.location.x = xc - 1.5 + k * 0.5 + rr.uniform(-0.08, 0.08); e.keyframe_insert("location", index=0, frame=f)
    L = lampu("cahaya_kerumunan", "SPOT", 0.0, "#ff7a30", (xc, -1.7, 2.2), ukuran=0.3); arahkan(L, (xc, 2.0, 1.3))
    L.data.spot_size = math.radians(70)
    per_shot(L.data, "energy", {"1b": 2500.0}, 0.0)
    # 4c: tangan bersarung meraba kunci bascule
    a4, b4, _ = RANGE["4c"]
    xb = XS[5] + 0.03
    T_ = P.tangan("sarung", (xb + 0.12, 1.78, 1.02), rot=(0.2, 0, math.pi / 2 - 0.7), kulit="#3a2e26", lengan="#2a2a30", r_lengan=0.045)
    P.jari_pose(T_, a4, (0.2, 0.3, 0.5, 0.6), dur=1)
    for f, p, tk in ((a4, (xb + 0.16, 1.74, 1.0), (0.2, 0.3, 0.5, 0.6)), (a4 + 22, (xb + 0.05, 1.82, 1.05), (0.4, 0.5, 0.6, 0.7)),
                     (a4 + 44, (xb + 0.1, 1.8, 1.12), (0.1, 0.3, 0.5, 0.6)), (a4 + 66, (xb + 0.04, 1.83, 1.06), (0.5, 0.6, 0.7, 0.7))):
        T_["root"].location = p; T_["root"].keyframe_insert("location", frame=f)
        P.jari_pose(T_, f - 4, tk, dur=6)
    tampak_shot(T_["root"], ["4c"])
    tv = OBJ["bascule"]["tuas"]
    for f, v in ((a4, 0.0), (a4 + 26, 0.25), (a4 + 34, 0.0), (a4 + 70, 0.2), (a4 + 78, 0.0)):
        tv.rotation_euler = (0, v, 0); tv.keyframe_insert("rotation_euler", index=1, frame=f)


def bangun_kamera():
    xc = XS[6]
    cam("1b", (xc + 0.12, 0.72, 1.4), (xc, 2.0, 1.3), 24, keys_loc=[(1.0, (xc + 0.08, 0.85, 1.38))], goyang=0.006)
    cam("4a", (-16.4, -1.4, 2.7), (-6.0, 1.6, 0.9), 22, keys_loc=[(1.0, (-14.0, -1.3, 2.7))], keys_tgt=[(1.0, (-1.0, 1.6, 0.9))], goyang=0.0015)
    xb = XS[5] + 0.03
    cam("4c", (xb + 0.45, 1.05, 1.25), (xb, 1.93, 1.1), 45, goyang=0.002, keys_lens=[(1.0, 55)])
    cam("4d", (-16.6, 0.4, 1.6), (6.0, 1.7, 1.3), 28, keys_loc=[(1.0, (-14.6, 0.4, 1.6))], goyang=0.0012)
    cam("4e", (XS[5] - 2.3, -0.3, 0.32), (XS[5] - 0.2, 2.0, 1.0), 30, keys_loc=[(1.0, (XS[5] - 1.9, 0.0, 0.32))], goyang=0.0008)


def bangun():
    bangun_dunia(); bangun_tangan(); bangun_kamera()
