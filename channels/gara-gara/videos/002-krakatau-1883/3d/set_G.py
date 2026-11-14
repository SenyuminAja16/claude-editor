"""Set G — kapal layar Charles Bal (geladak + kabin) dan kabin Chyebassa (5b, 8a–8c, 21a–21c, 28b–28c). Satuan meter.

Kapal (barque tiga tiang, pustaka.kapal_layar) berlayar ke +X; geladak z ±1,63. Krakatau:
  GA (Mei & Minggu sore 26 Agustus): 2,6 km di +Y — asap tipis (5b) / asap besar (8a–8b)
  GB (Senin 27 Agustus, ±50 km): gunung kecil di cakrawala belakang (−X) dengan kolom abu raksasa (21a–21c)
Kabin Watson (8c) dan kabin Chyebassa (28b–28c) = ruang terpisah jauh di +Y (y 400).
Watson & Morris orang nyata dari sumber; wajah generik (Morris hanya punggung & tangan).
Peta Morris: tekstur/peta_morris(_kosong).png + peta_morris.json — garis pantai sekitar Anjer (28b) dan catatan
pinggir (28c) muncul di ujung pena.
"""
import math, random, json, os
import bpy
from mathutils import Vector, Matrix, Euler
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=40, bloom_kuat=0.4, bloom_ambang=1.1)
DKZ = 1.63
GA, GB = ["5b", "8a", "8b"], ["21a", "21b", "21c"]
DEK = ["5b", "8a", "8b", "21a", "21b", "21c"]
KABIN1 = Vector((0, 400, 0)); KABIN2 = Vector((30, 400, 0))

#        langit (bawah, tengah, atas, kuat)              matahari (E, warna, elev, az)   laut, ev
SUASANA = {
    "5b":  (("#efe2c2", "#a6cbe6", "#5b93cc", 1.1), (4.0, "#fff3e0", 52, -60), "#1f6276", 0.0),
    "8a":  (("#ff9a5a", "#b45a4a", "#3a2a40", 1.0), (2.6, "#ff9a5a", 9, 200), "#2a2a3a", 0.2),
    "8b":  (("#ff9a5a", "#b45a4a", "#3a2a40", 1.0), (2.6, "#ff9a5a", 9, 200), "#2a2a3a", 0.2),
    "8c":  (("#3a2a2a", "#2a2228", "#16141a", 0.4), (0.0, "#ff9a5a", 9, 200), "#2a2a3a", 0.3),
    "21a": (("#9a8068", "#6a5a50", "#3e3632", 0.95), (1.5, "#e0aa80", 22, -90), "#24363c", 0.3),
    "21b": (("#9a8068", "#6a5a50", "#3e3632", 0.95), (1.5, "#e0aa80", 22, -90), "#24363c", 0.3),
    "21c": (("#9a8068", "#6a5a50", "#3e3632", 0.95), (1.5, "#e0aa80", 22, -90), "#24363c", 0.3),
    "28b": (("#c8bca8", "#9aa4ae", "#6a7a8a", 0.5), (0.0, "#ffffff", 30, 0), "#2a3a44", 0.2),
    "28c": (("#c8bca8", "#9aa4ae", "#6a7a8a", 0.5), (0.0, "#ffffff", 30, 0), "#2a3a44", 0.2),
}


def atur_suasana():
    L = Langit(*SUASANA["5b"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 1.0, "#ffffff", (0, 0, 0), sudut=0.03)
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v[3] for n, v in SUASANA.items()})
    Ls = PU.laut("laut", pusat=(0, 0), spasial=90, ulang=9, resolusi=12, warna="#1f6276", warna_jauh="#184e5e", tinggi=0.5, angin=12, z=-0.05)
    for mm in (Ls["mat"], Ls["jauh"].data.materials[0]):
        per_shot(mm.node_tree.nodes["Principled BSDF"].inputs["Base Color"], "default_value", {n: (*lin(v[2]), 1) for n, v in SUASANA.items()})
    OBJ["laut"] = Ls


# ---------------------------------------------------------------- kapal
def bangun_kapal():
    KP = PU.kapal_layar("charles_bal", panjang=30.0, tiang=3, lambung="#3a2a1e", layar_warna="#e8dfc6")
    S = KP["root"]; OBJ.update(KP=KP, kapal=S)
    pos = empty("cb_pos"); S.parent = pos; OBJ["pos"] = pos
    WD = kayu_gelap(); WO = kayu(); BR = mat("kuningan", "#c99a3e", rough=0.3, metal=0.8)
    for sy in (-1, 1):                                                   # dinding geladak (bulwark) + pegangan
        G(box("cb_dinding", (26.0, 0.12, 0.8), (-0.5, sy * 2.85, DKZ + 0.4), WD, parent=S, bevel=0.02), 0.012)
        box("cb_pegangan", (26.2, 0.22, 0.07), (-0.5, sy * 2.85, DKZ + 0.83), WO, parent=S, bevel=0.02)
    # kemudi roda (bidang YZ) di buritan, rumah kompas (binnacle) di depannya
    G(box("cb_kemudi_tiang", (0.22, 0.22, 0.8), (-12.4, 0, DKZ + 0.4), WD, parent=S, bevel=0.02), 0.012)
    roda = empty("cb_kemudi", (-12.55, 0, DKZ + 0.9), S)
    G(torus("cb_kemudi_lingkar", 0.45, 0.03, (0, 0, 0), WO, rot=(0, math.pi / 2, 0), parent=roda), 0.008)
    for k in range(8):
        a = k / 8 * 6.283; rod("cb_kemudi_jari", (0, 0, 0), (0, 0.58 * math.cos(a), 0.58 * math.sin(a)), 0.02, WO, parent=roda)
    G(cyl("cb_binnacle", 0.24, 0.8, (-11.4, 0, DKZ + 0.4), WO, parent=S), 0.01)
    G(sphere("cb_binnacle_kap", 0.22, (-11.4, 0, DKZ + 0.86), BR, scale=(1, 1, 0.7), parent=S), 0.008)
    # rumah geladak kecil, palka, gulungan tali, tong
    G(box("cb_rumah", (3.6, 2.6, 1.7), (4.5, 0, DKZ + 0.85), mat("cb_rumah_m", "#d8ccb0", rough=0.8), parent=S, bevel=0.05), 0.015)
    box("cb_rumah_atap", (3.9, 2.9, 0.15), (4.5, 0, DKZ + 1.78), WD, parent=S, bevel=0.03)
    G(box("cb_palka", (2.2, 1.8, 0.4), (-4.5, 0, DKZ + 0.2), WD, parent=S, bevel=0.03), 0.012)
    for i, (x, y) in enumerate(((-7.5, -2.2), (7.5, 2.2), (-2.0, 2.3))):
        rope_coil(f"cb_tali{i}", (x, y, DKZ + 0.05), mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)).parent = S
    for i, (x, y) in enumerate(((10.5, -2.0), (11.2, -2.2))):
        barrel(f"cb_tong{i}", (x, y, DKZ + 0.45), WO, mat("iron", "#2b2c30", rough=0.45, metal=0.6)).parent = S
    # buku catatan di atas kap binnacle (21a) dan di pagar kiri (5b)
    BK = mat("sampul_cb", "#3a2418", rough=0.6); KR = mat_textured("halaman_cb", "#efe2c2", "#d8c8a0", "cloth", 30, rough=0.9)
    def buku(nama, loc, rz, parent):
        r = empty(nama, loc, parent); r.rotation_euler = (0, 0, rz)
        box(nama + "_sampul", (0.32, 0.24, 0.02), (0, 0, 0.01), BK, parent=r, bevel=0.004)
        box(nama + "_isi", (0.3, 0.22, 0.02), (0, 0, 0.025), KR, parent=r, bevel=0.003)
        return r
    OBJ["buku_dek"] = buku("cb_buku_dek", (-11.4, 0, DKZ + 1.02), math.pi / 2, S)
    OBJ["buku_pagar"] = buku("cb_buku_pagar", (1.0, 2.62, DKZ + 0.87), 0.0, S)
    # berlayar ke +X; terayun
    for f0_, f1_ in ((F0, F1),):
        kunci(pos, "location", [(f0_, (-40, 0, 0)), (f1_, (40, 0, 0))], interp="LINEAR")
    PU.bergoyang(S, amp_rot=(0.03, 0.012, 0.0), amp_z=0.15, periode=110, langkah=6)
    return KP


def bangun_gunung():
    # GA: 2,6 km di +Y (Mei: asap tipis; Minggu sore: kolom besar)
    G(cyl("ga_gunung", 260, 140, (-600, 2600, 50), mat("gunung_ga", "#3a3a36", rough=0.95), r2=50, seg=40, bevel=0), 2.0)
    tipis = PU.kolom_abu("ga_asap_tipis", (-600, 2600, 140), 420, 25, 70, n=12, m=mat("asap_tipis", "#b8b2a8", rough=1.0), seed=3, noise=(90, 8), garis=2.0)
    besar = PU.kolom_abu("ga_asap_besar", (-600, 2600, 140), 1300, 70, 320, n=26, payung=10, m=mat("abu_sore", "#5a4e48", rough=1.0),
                         m_bawah=mat("abu_sore_bawah", "#5a4e48", rough=1.0, emit="#ff6a2a", strength=0.6), seed=4, noise=(110, 14), garis=2.5)
    for o in tipis: tampil(o, ["5b"])
    for o in besar: tampil(o, ["8a", "8b"])
    tampil(bpy.data.objects["ga_gunung"], GA)
    # GB: ±50 km di belakang (−X), kolom abu raksasa
    G(cyl("gb_gunung", 900, 260, (-5200, 1400, -20), mat("gunung_gb", "#3e3a36", rough=0.95), r2=120, seg=40, bevel=0), 3.0)
    raksasa = PU.kolom_abu("gb_kolom", (-5200, 1400, 200), 3600, 260, 1400, n=30, payung=12, m=mat("abu_senin", "#4a423d", rough=1.0), seed=5,
                           noise=(160, 18), garis=4.0)
    for o in raksasa: tampil(o, GB)
    tampil(bpy.data.objects["gb_gunung"], GB)


# ---------------------------------------------------------------- kabin
def kabin(nama, pusat, dinding="#6a4a32"):
    root = empty(nama, tuple(pusat))
    WD = mat_textured(f"{nama}_papan", dinding, "#4a3222", "planks", 1.4, rough=0.75)
    box(nama + "_lantai", (4.2, 4.2, 0.1), (0, 0, -0.05), mat_textured("deck", "#b07a48", "#8a5a33", "planks", 1.6), parent=root, bevel=0)
    for x, y, w, d in ((0, 2.1, 4.2, 0.12), (-2.1, 0, 0.12, 4.2), (2.1, 0, 0.12, 4.2)):
        box(nama + "_dinding", (w, d, 2.4), (x, y, 1.2), WD, parent=root, bevel=0)
    box(nama + "_plafon", (4.2, 4.2, 0.1), (0, 0, 2.45), WD, parent=root, bevel=0)
    for x in (-1.2, 0, 1.2):
        box(nama + "_balok", (0.16, 4.2, 0.18), (x, 0, 2.32), kayu_gelap(), parent=root, bevel=0.02)
    # jendela bundar di dinding belakang (cahaya langit)
    G(torus(nama + "_jendela_bingkai", 0.28, 0.05, (0.9, 2.03, 1.5), mat("kuningan", "#c99a3e", rough=0.3, metal=0.8), rot=(math.pi / 2, 0, 0), parent=root), 0.008)
    cyl(nama + "_jendela_kaca", 0.27, 0.02, (0.9, 2.05, 1.5), mat("kaca_langit", "#c8d8e8", emit="#c8d8e8", strength=1.2), rot=(math.pi / 2, 0, 0), parent=root)
    # meja + kursi + rak
    G(box(nama + "_meja", (1.6, 1.1, 0.06), (0, 0.4, 0.78), kayu_gelap(), parent=root, bevel=0.01), 0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(nama + "_kaki_meja", 0.04, 0.75, (sx * 0.7, 0.4 + sy * 0.45, 0.375), kayu_gelap(), parent=root, bevel=0)
    box(nama + "_rak", (1.4, 0.3, 0.06), (-1.2, 1.95, 1.7), kayu_gelap(), parent=root, bevel=0.01)
    for i in range(6):
        box(nama + f"_buku_rak{i}", (0.06, 0.22, 0.3), (-1.75 + i * 0.09, 1.95, 1.88), mat(f"buku_rak{i%3}", ["#6a2a22", "#2a3a5a", "#3a4a2a"][i % 3]),
            parent=root, bevel=0.005)
    # lentera gantung (berayun)
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    lr, ll = lantern(nama + "_lentera", (0.35, 0.4, 1.75), IRON, mat(nama + "_lentera_kaca", "#ffcf87", rough=0.1, emit="#ffb357", strength=14),
                     energy=110, parent=root)
    rod(nama + "_lentera_tali", (0.35, 0.4, 2.0), (0.35, 0.4, 2.38), 0.01, IRON, parent=root)
    for o in lr.children:
        if o.type == "MESH": o.visible_shadow = False
    ayun(lr, "rotation_euler", (0.08, 0.05, 0.0), 70, F0, F1, langkah=6)
    isi = lampu(nama + "_isi", "AREA", 90.0, "#ffd8a8", (0.0, -1.6, 2.1), ukuran=2.0, parent=root); arahkan(isi, Vector(pusat) + Vector((0, 0.4, 0.8)))
    return root


def mat_peta():
    K_ = json.load(open(tekstur("peta_morris.json")))
    m = bpy.data.materials.new("peta_morris_tulis"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.85
    tk = N.new("ShaderNodeTexImage"); tk.image = bpy.data.images.load(tekstur("peta_morris_kosong.png"))
    tp = N.new("ShaderNodeTexImage"); tp.image = bpy.data.images.load(tekstur("peta_morris.png"))
    uv = N.new("ShaderNodeUVMap"); L.new(uv.outputs[0], tk.inputs[0]); L.new(uv.outputs[0], tp.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(uv.outputs[0], sp.inputs[0])
    W_, H_ = K_["W"], K_["H"]
    X = D._m(N, L, "MULTIPLY", sp.outputs["X"], float(W_)); Y = D._m(N, L, "MULTIPLY_ADD", sp.outputs["Y"], -float(H_), float(H_))
    pc = N.new("ShaderNodeValue"); pc.name = "pantai"; pc.outputs[0].default_value = 0.0
    pt = N.new("ShaderNodeValue"); pt.name = "teks"; pt.outputs[0].default_value = 0.0
    x0, y0, x1, y1 = K_["pantai"]
    dalam = lambda a, lo, hi: D._m(N, L, "MULTIPLY", D._m(N, L, "GREATER_THAN", a, float(lo)), D._m(N, L, "LESS_THAN", a, float(hi)))
    di_p = D._m(N, L, "MULTIPLY", dalam(X, x0, x1), dalam(Y, y0, y1))
    sem_p = D._m(N, L, "MULTIPLY", di_p, D._m(N, L, "GREATER_THAN", D._m(N, L, "DIVIDE", D._m(N, L, "SUBTRACT", Y, float(y0)), float(y1 - y0)), pc.outputs[0]))
    by = K_["baris_y"]; bt = K_["baris_tinggi"]; tx0 = K_["teks_x0"]; tw = K_["teks_lebar"]
    di_t = D._m(N, L, "MULTIPLY", dalam(X, tx0 - 10, tx0 + tw + 40), dalam(Y, by[0] - 8, by[-1] + bt + 12))
    k = D._m(N, L, "FLOOR", D._m(N, L, "DIVIDE", D._m(N, L, "SUBTRACT", Y, float(by[0] - 6)), float(bt)))
    xf = D._m(N, L, "MINIMUM", D._m(N, L, "MAXIMUM", D._m(N, L, "DIVIDE", D._m(N, L, "SUBTRACT", X, float(tx0)), float(tw)), 0.0), 0.999)
    sem_t = D._m(N, L, "MULTIPLY", di_t, D._m(N, L, "GREATER_THAN", D._m(N, L, "ADD", k, xf), pt.outputs[0]))
    sem = D._m(N, L, "MAXIMUM", sem_p, sem_t)
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(sem, mx.inputs["Factor"])
    L.new(tp.outputs["Color"], mx.inputs[6]); L.new(tk.outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], bs.inputs["Base Color"])
    return m, pc.outputs[0], pt.outputs[0], K_


PETA_W, PETA_H = 0.9, 0.65


def bangun_kabin():
    k1 = kabin("kabin_cb", KABIN1); k2 = kabin("kabin_ch", KABIN2, dinding="#5a4a3a")
    tampil(k1, ["8c"]); tampil(k2, ["28b", "28c"])
    wj = lampu("kabin_cb_wajah", "AREA", 30.0, "#ffc890", tuple(KABIN1 + Vector((-0.4, 1.3, 1.5))), ukuran=0.8); arahkan(wj, KABIN1 + Vector((0.1, 0.1, 1.2)))
    tampil(wj, ["8c"])
    # kabin Watson: buku terbuka, kompas, botol tinta
    BK = mat("sampul_cb", "#3a2418", rough=0.6)
    buku = empty("cb_buku_kabin", tuple(KABIN1 + Vector((0.05, 0.3, 0.81))))
    box("cb_buku_kabin_sampul", (0.46, 0.3, 0.02), (0, 0, 0.0), BK, parent=buku, bevel=0.004)
    box("cb_buku_kabin_isi", (0.44, 0.28, 0.02), (0, 0, 0.015), mat_gambar("halaman_kabin", tekstur("buku_kapal.png"), rough=0.9), parent=buku, bevel=0.003)
    OBJ["buku_kabin"] = buku
    G(cyl("cb_kompas", 0.09, 0.06, tuple(KABIN1 + Vector((-0.5, 0.65, 0.84))), mat("kuningan", "#c99a3e", rough=0.3, metal=0.8)), 0.006)
    cyl("cb_tinta", 0.03, 0.07, tuple(KABIN1 + Vector((0.42, 0.55, 0.845))), mat("kaca_tinta", "#1a1a2a", rough=0.1))
    tampil(buku, ["8c"])
    # kabin Chyebassa: peta besar dengan bahan tulis, penggaris, jangka
    m, pc, pt, K_ = mat_peta()
    peta = bidang("peta_ch", PETA_W, PETA_H, tuple(KABIN2 + Vector((0.05, 0.35, 0.815))), m, rot=(-math.pi / 2, 0, 0))
    OBJ.update(peta=peta, peta_pc=pc, peta_pt=pt, peta_k=K_)
    box("ch_penggaris", (0.5, 0.04, 0.006), tuple(KABIN2 + Vector((-0.35, 0.05, 0.82))), mat("kayu_terang", "#c9a66b"), rot=(0, 0, 0.3), bevel=0)
    cyl("ch_tinta", 0.03, 0.07, tuple(KABIN2 + Vector((0.6, 0.15, 0.845))), mat("kaca_tinta", "#1a1a2a", rough=0.1))
    for o in (peta, bpy.data.objects["ch_penggaris"], bpy.data.objects["ch_tinta"]): tampil(o, ["28b", "28c"])


def peta_titik(X, Y, angkat=0.0):
    K_ = OBJ["peta_k"]
    return Vector(OBJ["peta"].location) + Vector(((X / K_["W"] - 0.5) * PETA_W, (0.5 - Y / K_["H"]) * PETA_H, 0.003 + angkat))


# ---------------------------------------------------------------- tokoh
def bangun_tokoh():
    S = OBJ["kapal"]
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    t("watson", "Watson", (0, 0, DKZ), parent=S, kulit="#e2b08c", baju="#22242c", celana="#1e2028", rambut="#6a4a2a", jenggot="#6a4a2a",
      kumis="#6a4a2a", topi="captain", warna_topi="#1a1a1e", alis="#5a3a22", seed=61)
    t("awak1", "AwakCB1", (0, 0, DKZ), parent=S, kulit="#e8bc98", baju="#3c5a8a", celana="#e6e0d0", rambut="#c9a66b", seed=62)
    t("awak2", "AwakCB2", (0, 0, DKZ), parent=S, kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="peci", warna_topi="#161616", seed=63)
    t("awak3", "AwakCB3", (0, 0, DKZ), parent=S, kulit="#d8a882", baju="#8a3a2a", celana="#3a3a40", rambut="#3a2a1a", jenggot="#3a2a1a", seed=64)
    t("watson_k", "WatsonKabin", tuple(KABIN1), kulit="#e2b08c", baju="#22242c", celana="#1e2028", rambut="#6a4a2a", jenggot="#6a4a2a",
      kumis="#6a4a2a", alis="#5a3a22", seed=61)
    t("morris", "Morris", tuple(KABIN2), kulit="#e6b896", baju="#2a2e3a", celana="#22242c", rambut="#4a3a2a", gaya_rambut="short", seed=65)
    pena = []
    for k, sisi in (("watson", "L"), ("watson_k", "L"), ("awak1", "L"), ("morris", "L")):
        p = empty(f"pena_{k}", (0, 0, 0), TKH[k]["hand" + sisi])
        rod(f"pena_{k}_m", (0, -0.025, 0.05), (0, -0.035, -0.125), 0.006, mat("pena_m", "#1a1612", rough=0.4), parent=p); pena.append(p)
    OBJ["pena"] = pena


PENA = (0.0, -0.035, -0.125)


def menulis(Pp, sisi, pusat, arah, f0, f1, baris=3, lebar=0.12, jarak=0.025, awal=None, prog=None):
    """Tangan menulis di bidang datar: ujung pena bergerak per baris (kiri→kanan, turun), pena terangkat antarkata.
    arah = sumbu tulisan (dunia/induk), baris turun ke −sumbu tegak lurus di bidang XY."""
    a = Vector(arah).normalized(); turun = Vector((a.y, -a.x, 0))
    for g in range(f0, f1 + 1, 3):
        t = (g - f0) / max(1, f1 - f0); pv = prog(t) if prog else t * baris
        k = math.floor(pv); xf = pv - k
        ang = 0.006 * (1 + math.cos(2 * math.pi * 5 * xf)) / 2
        tgt = Vector(pusat) + a * (-lebar / 2 + lebar * xf) + turun * (jarak * k) + Vector((0, 0, ang))
        if awal is None:
            awal = raih(Pp, sisi, tgt, g - 8, dur=8, titik=PENA); continue
        p, _ = ik(Pp, sisi, tgt, g, PENA, awal); awal = p
        pose(Pp, g - 3, dur=3, overshoot=0, tahan=False, **{"sh" + sisi: (p[0], p[1], 0.0), "el" + sisi: p[2]})
    return awal


# ---------------------------------------------------------------- shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_5b():
    """Mei 1883: kelasi di geladak mencatat di buku di atas pagar sambil melirik asap gunung."""
    n = "5b"; a, b, _ = RANGE[n]
    atur(n, awak1=dict(loc=(1.0, 2.25, DKZ), rz=math.pi, pose=dict(spine=(0.25, 0, 0)), ekspr="fokus"),
         awak2=dict(loc=(8.0, -1.4, DKZ), rz=-1.2, pose=dict(spine=(0.4, 0, 0), shL=(-1.2, 0.1, 0), shR=(-1.2, 0.1, 0), elL=0.6, elR=0.6)))
    aw = TKH["awak1"]; bk = OBJ["buku_pagar"].location
    raih(aw, "R", bk + Vector((-0.12, 0.05, 0.05)), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    awal = menulis(aw, "L", bk + Vector((0.03, 0, 0.04)), (1, 0, 0), a + 4, a + int((b - a) * 0.45), baris=2)
    lihat(aw, a + int((b - a) * 0.5), yaw=0.35, pitch=-0.35, dur=10)
    lihat(aw, a + int((b - a) * 0.8), yaw=0.0, pitch=0.3, dur=10)
    menulis(aw, "L", bk + Vector((0.03, 0, 0.04)), (1, 0, 0), a + int((b - a) * 0.82), b, baris=1, awal=awal, prog=lambda t: 2 + t)
    ulang(TKH["awak2"], a, b, 40, [(0.0, dict(spine=(0.6, 0, 0))), (0.5, dict(spine=(0.3, 0, 0)))])
    cam(n, (2.6, -0.3, DKZ + 1.8), (0.2, 2.9, DKZ + 1.15), 35, keys_loc=[(1.0, (2.4, -0.2, DKZ + 1.78))], parent=OBJ["kapal"],
        target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_8a():
    """Charles Bal berlayar lebih dekat ke gunung yang berasap besar (dari laut)."""
    n = "8a"; a, b, _ = RANGE[n]
    atur(n, watson=dict(loc=(-12.98, 0, DKZ), rz=math.pi / 2), awak1=dict(loc=(2.0, 1.2, DKZ), rz=2.4), awak2=dict(loc=(-4.0, -1.0, DKZ), rz=0.4))
    cam(n, (34, -32, 3.0), (9, 11, 13.5), 22, keys_loc=[(1.0, (40, -27, 3.4))], keys_tgt=[(1.0, (13, 13, 14))], parent=OBJ["pos"],
        target_parent=OBJ["pos"], goyang=0.002)


@shot
def s_8b():
    """Watson di buritan menelengkan kepala mendengarkan; awak berhenti bekerja dan menoleh."""
    n = "8b"; a, b, _ = RANGE[n]
    atur(n, watson=dict(loc=(-12.98, 0, DKZ), rz=math.pi / 2, ekspr="fokus"),
         awak1=dict(loc=(-9.6, -2.0, DKZ), rz=-0.3, pose=dict(spine=(0.5, 0, 0), shL=(-1.1, 0.1, 0), shR=(-1.1, 0.1, 0), elL=0.5, elR=0.5)),
         awak2=dict(loc=(-10.3, 2.1, DKZ), rz=2.6, pose=dict(spine=(0.4, 0, 0), shL=(-1.0, 0.1, 0), shR=(-1.0, 0.1, 0), elL=0.6, elR=0.6)),
         awak3=dict(loc=(-11.3, 2.4, DKZ), rz=2.0))
    w = TKH["watson"]; fa = K(n, "aneh")
    for k in ("awak1", "awak2"):
        ulang(TKH[k], a, fa - 6, 24, [(0.0, dict(spine=(0.6, 0, 0))), (0.5, dict(spine=(0.3, 0, 0)))])
    raih(w, "L", (-12.55, -0.42, DKZ + 1.0), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    raih(w, "R", (-12.55, 0.42, DKZ + 1.05), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    pose(w, K(n, "bunyi") - 4, dur=10, neck=(0.05, 0.28, 0.35))                     # menelengkan kepala ke arah gunung (+Y)
    ekspresi(w, K(n, "bunyi"), "khawatir", dur=8)
    for i, k in enumerate(("awak1", "awak3", "awak2")):
        Pp = TKH[k]; f = fa - 4 + i * 6
        pose(Pp, f, dur=8, spine=(0, 0, 0), shL=(0, 0.05, 0), shR=(0, 0.05, 0), elL=0.12, elR=0.12)
        putar(Pp, f + 4, math.pi, dur=10)
        lihat(Pp, f + 10, yaw=0.0, pitch=-0.15, dur=8)
        ekspresi(Pp, f + 6, "kaget", dur=5)
    cam(n, (-7.0, -2.2, DKZ + 1.4), (-12.6, 0.3, DKZ + 1.3), 35, keys_loc=[(1.0, (-7.2, -2.1, DKZ + 1.39))], parent=OBJ["kapal"],
        target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_8c():
    """Watson menulis di kabin berlentera: 'seperti api besar yang berderak'."""
    n = "8c"; a, b, _ = RANGE[n]
    P0 = KABIN1 + Vector((0.12, -0.08, 0))
    atur(n, watson_k=dict(loc=tuple(P0), rz=math.pi, pose=dict(spine=(0.32, 0, 0), neck=(0.22, 0, 0)), ekspr="fokus"))
    w = TKH["watson_k"]; bk = OBJ["buku_kabin"].location
    raih(w, "R", bk + Vector((-0.2, 0.0, 0.04)), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    menulis(w, "L", bk + Vector((0.05, 0.04, 0.03)), (1, 0, 0), a + 2, b - 4, baris=3, lebar=0.14)
    ekspresi(w, K(n, "berderak"), "khawatir", dur=10)
    head = empty("fokus_8c", (0, -0.1, 0), w["head"])
    cam(n, tuple(KABIN1 + Vector((-1.1, 1.65, 1.2))), tuple(KABIN1 + Vector((0.05, 0.2, 1.05))), 45, keys_loc=[(1.0, tuple(KABIN1 + Vector((-1.0, 1.55, 1.19))))],
        dof=(head, 2.8), goyang=0.001)


@shot
def s_21a():
    """Senin 11.15 di bawah langit berabu: Watson menulis lagi di atas rumah kompas."""
    n = "21a"; a, b, _ = RANGE[n]
    atur(n, watson=dict(loc=(-10.95, 0, DKZ), rz=-math.pi / 2, pose=dict(spine=(0.35, 0, 0), neck=(0.35, 0, 0)), ekspr="tegang"),
         awak3=dict(loc=(-9.0, -1.8, DKZ), rz=-2.4, ekspr="khawatir"))
    w = TKH["watson"]; bk = OBJ["buku_dek"].location
    raih(w, "R", bk + Vector((0.0, -0.13, 0.04)), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    menulis(w, "L", bk + Vector((0.0, 0.04, 0.03)), (0, 1, 0), a + 2, b - 6, baris=3, lebar=0.14)
    cam(n, (-12.7, 2.2, DKZ + 1.65), (-11.15, 0.0, DKZ + 1.15), 40, keys_loc=[(1.0, (-12.6, 2.1, DKZ + 1.62))], parent=OBJ["kapal"],
        target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_21b():
    """Watson menoleh ke belakang: gunung kecil di cakrawala, kolom abu raksasa (±50 km)."""
    n = "21b"; a, b, _ = RANGE[n]
    atur(n, watson=dict(loc=(-12.9, 0.6, DKZ), rz=-math.pi / 2 + 0.2, lihat=(0.0, -0.25), ekspr="terpana"))
    cam(n, (-11.4, 1.5, DKZ + 1.62), (-5200, 1400, 1100), 28, parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_21c():
    """Wajah Watson cemas (abu turun)."""
    n = "21c"; a, b, _ = RANGE[n]
    atur(n, watson=dict(loc=(-12.9, 0.6, DKZ), rz=-math.pi / 2 + 0.2, lihat=(0.0, -0.15), ekspr="khawatir"))
    w = TKH["watson"]
    ekspresi(w, K(n, "mematikan") - 8, "takut", dur=12, mu={"sedih": 0.6})
    lihat(w, a + 30, yaw=-0.25, pitch=0.15, dur=20)
    head = empty("fokus_21c", (0, -0.1, 0), w["head"])
    cam(n, (-14.6, 0.95, DKZ + 1.35), (-12.95, 0.65, DKZ + 1.32), 50, dof=(head, 2.8), parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_28b():
    """Kabin Chyebassa: Kapten Morris menggambar garis pantai baru di peta (dari atas bahu)."""
    n = "28b"; a, b, _ = RANGE[n]
    pm = OBJ["peta"].location
    P0 = Vector((pm.x + 0.1, pm.y - 0.62, 0))
    atur(n, morris=dict(loc=tuple(P0), rz=math.pi, pose=dict(spine=(0.4, 0, 0), neck=(0.2, 0, 0)), ekspr="fokus"))
    mo = TKH["morris"]; K_ = OBJ["peta_k"]; jal = K_["pantai_jalur"]; y0, y1 = K_["pantai"][1], K_["pantai"][3]
    raih(mo, "R", peta_titik(600, 900) + Vector((0, 0, 0.02)), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))
    f0, f1 = a + 8, b - 10; awal = None; pc = OBJ["peta_pc"]
    for g in range(f0 - 8, f1 + 1, 3):
        u = min(1.0, max(0.0, (g - f0) / (f1 - f0)))
        Y = y0 + u * (y1 - y0)
        X = next((x for yy, x in jal if yy >= Y), jal[-1][1])
        tgt = peta_titik(X, Y, 0.004 if g < f0 else 0.0)
        if awal is None: awal = raih(mo, "L", tgt, g - 8, dur=8, titik=PENA); continue
        p, _ = ik(mo, "L", tgt, g, PENA, awal); awal = p
        pose(mo, g - 3, dur=3, overshoot=0, tahan=False, shL=(p[0], p[1], 0), elL=p[2])
    kunci(pc, "default_value", [(1, 0.0), (f0, 0.0), (f1, 1.0), (RANGE["28c"][0], 1.0)], interp="LINEAR")
    cam(n, tuple(pm + Vector((1.15, 1.05, 0.95))), tuple(pm + Vector((-0.05, -0.15, 0.12))), 35, keys_loc=[(1.0, tuple(pm + Vector((1.08, 0.98, 0.92))))],
        goyang=0.0008)


import os as _os, json as _js
LEAN_28C = ((0.15, 0, 0), (0.05, 0, 0))                                  # condong sedikit: kepala tidak menutupi kertas
KAM_28C = ((-0.46, -0.55, 0.82), (-0.42, -0.51, 0.77))
GESER_28C = (0.10, -0.62)                                                    # posisi Morris relatif peta (x, y)
IKUT_28C, ATAS_28C = 0.8, 0.03            # akar ikut pena (fraksi); pergelangan ≥ 3 cm di atas kertas
if _os.environ.get("UJI_28C"):
    _u = _js.loads(_os.environ["UJI_28C"]); LEAN_28C = _u.get("lean", LEAN_28C); KAM_28C = _u.get("kam", KAM_28C)
    GESER_28C = _u.get("geser", GESER_28C); IKUT_28C = _u.get("ikut", IKUT_28C); ATAS_28C = _u.get("atas", ATAS_28C)


@shot
def s_28c():
    """Tulisan tinta di pinggir peta: 'Anjer and Anjer lighthouse is completely swept away.'"""
    n = "28c"; a, b, _ = RANGE[n]
    pm = OBJ["peta"].location
    gx, gy = GESER_28C
    atur(n, morris=dict(loc=(pm.x + gx, pm.y + gy, 0), rz=math.pi, pose=dict(spine=LEAN_28C[0], neck=LEAN_28C[1]), ekspr="fokus"))
    mo = TKH["morris"]; K_ = OBJ["peta_k"]; by = K_["baris_y"]; bt = K_["baris_tinggi"]; tx0 = K_["teks_x0"]; tw = K_["teks_lebar"]
    pt = OBJ["peta_pt"]; f0, f1 = a + 6, b - 24; awal = None; base = mo["root"].location.copy()
    lebar_baris = [0.62, 1.0, 0.45]
    R = 10; W = (f1 - f0 - 2 * R) / 3                                       # 3 baris tulis + 2 jeda pindah baris (pena diangkat)
    for g in range(f0 - 8, f1 + 1, 2):
        t = min(f1 - f0, max(0, g - f0)); k = min(2, int(t // (W + R))); r = t - k * (W + R)
        if r <= W or k == 2:                                                 # sedang menulis baris k
            xf = min(1.0, r / W) * lebar_baris[k]; Y = by[k] + bt * 0.55; X = tx0 + xf * tw
            ang = 0.004 * (1 + math.cos(2 * math.pi * 6 * xf)) / 2; isi = k + (xf / lebar_baris[k]) * 0.999
        else:                                                                # pindah baris: angkat & geser halus
            v = (r - W) / R; v = v * v * (3 - 2 * v)
            X = tx0 + (1 - v) * lebar_baris[k] * tw; Y = by[k] + (by[k + 1] - by[k]) * v + bt * 0.55
            ang = 0.015 * math.sin(math.pi * v); isi = k + 0.999
        tgt = peta_titik(X, Y, ang + (0.004 if g < f0 else 0.0))
        if awal is None: awal = raih(mo, "L", tgt, g - 8, dur=8, titik=PENA); t0 = tgt.copy(); continue
        # badan Morris tak tampak di 28c → akar ikut bergeser bersama pena (lengan bawah meluncur), jangkauan tetap
        rt = mo["root"]; rt.location = base + Vector(((tgt - t0).x, (tgt - t0).y, 0)) * IKUT_28C
        rt.keyframe_insert("location", frame=g)
        p, _ = ik(mo, "L", tgt, g, PENA, awal, atas=ATAS_28C); awal = p
        pose(mo, g - 2, dur=2, overshoot=0, tahan=False, shL=(p[0], p[1], 0), elL=p[2])
        pt.default_value = isi; pt.keyframe_insert("default_value", frame=g)
    pt.default_value = 3.0; pt.keyframe_insert("default_value", frame=f1 + 2)
    p, _ = ik(mo, "L", tgt + Vector((0, -0.03, 0.07)), f1 + 20, PENA, awal, atas=ATAS_28C)   # pena diangkat, berhenti
    pose(mo, f1 + 6, dur=14, shL=(p[0], p[1], 0), elL=p[2])
    tx = (tx0 + tw * 0.45); ty = by[1] + bt * 0.5
    fokus = empty("fokus_28c", tuple(peta_titik(tx, ty)))
    c = peta_titik(tx, ty)
    o0, o1 = Vector(KAM_28C[0]), Vector(KAM_28C[1])
    c = c + Vector((-0.06, 0, 0))                                             # bingkai sedikit ke kiri: bahu di luar tepi kanan
    cam(n, tuple(c + o0), tuple(c), 60, keys_loc=[(1.0, tuple(c + o1))], dof=(fokus, 4.0), goyang=0.0006)
    # 28c: kamera di atas bahu kanan Morris → kepala & badan tak terlihat kamera/bayangan di shot ini; hanya lengan kiri,
    # tangan & pena (storyboard: Morris "hanya tangan & punggung"). Dulu kepala/lengan menutupi kertas (QA 28c).
    tetap = ("lenganAL", "lenganBL", "telapakL", "jempolL", "jariL")
    for o in [o for o in bpy.data.objects if o.name.startswith("Morris_")]:
        if any(t in o.name for t in tetap): continue
        for prop in ("visible_camera", "visible_shadow"):
            per_shot(o, prop, lambda sh: sh != "28c")


def bangun():
    atur_suasana()
    bangun_kapal(); bangun_gunung(); bangun_kabin()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    tampil(OBJ["kapal"], DEK)
    for p, sh in zip(OBJ["pena"], (["21a"], ["8c"], ["5b"], ["28b", "28c"])): tampil(p, sh)
    tampil(OBJ["laut"]["laut"], DEK); tampil(OBJ["laut"]["jauh"], DEK)
    # abu turun di geladak (21a–21c)
    t_abu = tetes("butir_abu_g", (0.03, 0.03, 0.008), "#8a837a", rough=1.0)
    abu = hujan("hujan_abu_g", t_abu, 30000, 50, 30, 20, 1.6, miring=0.3, seed=7, acak_rot=True)
    abu.parent = OBJ["kapal"]; abu.location = (-8, 0, DKZ)
    tampil(t_abu, []); tampil(abu, GB)
    terapkan_tampil()
    laporan_ik()
