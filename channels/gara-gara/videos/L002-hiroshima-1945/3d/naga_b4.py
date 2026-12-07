"""NAGA babak 4 — Nagasaki 9 Agustus 1945 & masa tua Yamaguchi. Dipanggil dari set_NAGA.bangun().
KANTOR galangan di lantai 2 (lantai z OZ), dinding jendela di y −34 menghadap dermaga & teluk (set 2b–2d di titik asal):
  20f lebar, dorong · 20g Yamaguchi berperban di meja gambar · 20h tangan berperban + pensil, peta Hiroshima kecil di dinding
  20i bercerita ke atasan (dari belakang atasan) · 20j jendela memutih, kertas berhamburan · 20k bangkit dari bawah meja, debu.
TELUK (TX, TY): 20l teluk dari jauh, awan jamur di balik bukit.
BERANDA (VX, VY): 24g Yamaguchi tua menatap teluk modern, sore · 24h tangan tua memegang buku puisi.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import pustaka as PK
import jamur as J
from suasana import kabut

DZ = 1.5
OX, OY, OZ = 60.0, -40.0, DZ + 6.0             # pusat kantor (lantai)
WY = -34.0                                     # dinding jendela
TX, TY = -40000.0, -40000.0                   # jauh dari set lain: bukit 20l tidak boleh menelan kantor/dermaga
VX, VY = 40000.0, 40000.0
KANTOR = ("20f", "20g", "20h", "20i", "20j", "20k")


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def _perban(P, nama, tangan_kiri=True):
    putih = mat("perban", "#f2f0ea", rough=0.9)
    h = P["head"]
    G(sphere(nama + "_perban_kepala", 0.37, (0, 0.02, 0.1), putih, parent=h, seg=28, cut=lambda c: c.z < 0.12), 0.003)
    torus(nama + "_perban_lilit", 0.33, 0.04, (0, 0, 0.16), putih, parent=h, seg=32)
    sphere(nama + "_perban_pipi", 0.09, (0.2, -0.24, -0.04), putih, scale=(1, 0.5, 1.2), parent=h, seg=12)
    if tangan_kiri:
        sphere(nama + "_perban_tangan", 0.085, (0, 0, 0), putih, scale=(1, 1, 1.3), parent=P["handL"], seg=14)


def bangun4(sky, sun):
    if _ada(*KANTOR): kantor()
    if _ada("20l"): teluk()
    if _ada("24g", "24h"): beranda(sky, sun)


# ==================================================================== KANTOR GALANGAN
def kantor():
    rr = random.Random(20)
    lantai = mat_textured("parket_naga", "#7a5a3a", "#6a4c30", "noise", 6)
    plester = mat("plester_naga", "#d8d0bc", rough=0.85)
    box("kn_lantai", (20, 12, 0.1), (OX, OY, OZ - 0.05), lantai, bevel=0)
    box("kn_plafon", (20, 12, 0.1), (OX, OY, OZ + 3.45), mat("plafon_naga", "#ece6d8", rough=0.8), bevel=0)
    box("kn_kiri", (0.2, 12, 3.5), (OX - 10, OY, OZ + 1.75), plester, bevel=0)
    box("kn_kanan", (0.2, 12, 3.5), (OX + 10, OY, OZ + 1.75), plester, bevel=0)
    box("kn_blk", (20, 0.2, 3.5), (OX, OY - 6, OZ + 1.75), plester, bevel=0)
    kusen = mat("kusen_naga", "#5a4a3a", rough=0.5)
    box("kn_ambang", (20, 0.25, 0.9), (OX, WY, OZ + 0.45), plester, bevel=0)
    box("kn_atas", (20, 0.25, 0.6), (OX, WY, OZ + 3.2), plester, bevel=0)
    kaca = None
    kc = empty("kn_kaca", (0, 0, 0))
    for k in range(9):
        x = OX - 10 + k * 2.5
        box(f"kn_pilar{k}", (0.25, 0.3, 2.0), (x, WY, OZ + 1.9), plester, bevel=0)
        if k < 8:
            for j in range(1, 3):
                box(f"kn_rusuk{k}{j}", (0.04, 0.06, 2.0), (x + j * 0.75 + 0.05, WY, OZ + 1.9), kusen, bevel=0, parent=kc)
            box(f"kn_rusukh{k}", (2.25, 0.06, 0.04), (x + 1.25, WY, OZ + 2.3), kusen, bevel=0, parent=kc)
    # meja gambar miring + kertas cetak biru
    kayu = mat_textured("kayu_meja_gambar", "#8a6a44", "#6a4e30", "wood", 3, rough=0.5)
    meja = {}
    for k, (x, y) in enumerate(((OX - 4, OY + 2.5), (OX - 0.5, OY + 2.5), (OX + 3, OY + 2.5), (OX - 4, OY - 1), (OX - 0.5, OY - 1), (OX + 3, OY - 1))):
        root = empty(f"meja_gambar{k}", (x, y, OZ))
        G(box(f"mg_papan{k}", (1.5, 1.0, 0.04), (0, 0, 0.95), kayu, rot=(0.35, 0, 0), parent=root, bevel=0.01), 0.003)
        Z.kertas_gambar(f"mg_kertas{k}", 1.0, 0.7, (0, -0.03, 0.975), "cetak_biru.png", rot=(-math.pi / 2 + 0.35, 0, 0), parent=root)
        for sx in (-1, 1):
            for sy in (-1, 1):
                cyl(f"mg_kaki{k}{sx}{sy}", 0.025, 0.85, (sx * 0.65, sy * 0.4, 0.42), kayu, parent=root, seg=8)
        cyl(f"mg_kursi{k}", 0.18, 0.05, (0, -1.0, 0.45), kayu, parent=root, seg=16)
        cyl(f"mg_kursi_kaki{k}", 0.03, 0.43, (0, -1.0, 0.22), kayu, parent=root, seg=8)
        meja[k] = root
    # peta Hiroshima kecil berbingkai di dinding kiri (dekat meja Yamaguchi)
    pk = empty("peta_hiro_dinding", (OX - 9.88, OY + 2.2, OZ + 1.7)); pk.rotation_euler.z = -math.pi / 2
    box("peta_hiro_bingkai", (0.62, 0.03, 0.62), (0, 0.01, 0), kusen, parent=pk, bevel=0.01)
    Z.kertas_gambar("peta_hiro_kertas", 0.52, 0.52, (0, -0.01, 0), "hiro_udara.png", parent=pk)
    # meja atasan
    import ruang40 as R4
    R4.meja_besar("meja_atasan", (OX + 1.8, OY - 3.6, OZ), w=1.8, d=0.9)
    lemari = mat_textured("lemari_naga", "#5a4030", "#3a2818", "wood", 3)
    for k in range(4):
        G(box(f"kn_lemari{k}", (1.0, 0.5, 2.0), (OX - 8 + k * 1.05, OY - 5.6, OZ + 1.0), lemari, bevel=0.01), 0.003)
    # rekan kerja di meja lain
    for k in (2, 3, 5):
        x, y = meja[k].location.x, meja[k].location.y
        P = T(f"Juru{k}", (x, y - 1.0, OZ + 0.3), math.pi, kulit="#d0a880", baju="#e8e4d8", celana="#3a3a40", rambut="#141210")
        pose(P, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.15,
             spine=(0.35, 0, 0), shR=(-1.2, 0.1, 0), elR=0.8)
        tampak_shot(P["root"], ("20f", "20g", "20h"))
    # ---- Yamaguchi (berperban) & atasan
    Y = T("Yamaguchi", (OX - 4, OY + 1.5, OZ + 0.3), math.pi, kulit="#d0a880", baju="#ece8dc", celana="#3a3a40", rambut="#141210")
    _perban(Y, "Yamaguchi")
    pensil = Z.pensil("pensil_yama", (0, 0, 0))
    AT = T("Atasan", (OX + 0.4, OY + 0.4, OZ), -math.pi / 2, kulit="#d8b08a", baju="#2e3038", celana="#2a2a2e", rambut="#3a3634", kumis="#3a3634")
    tampak_shot(AT["root"], ("20i", "20j"))
    duduk = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.15, spine=(0.3, 0, 0), shR=(-1.25, 0.15, 0), elR=0.9,
                 shL=(-1.1, -0.15, 0), elL=1.0)
    pose(Y, 1, dur=1, overshoot=0, tahan=False, **duduk)
    scn.frame_set(1); bpy.context.view_layer.update(); pegang(Y, "R", pensil, dz=0.0)
    pensil.rotation_euler = (0.4, 0.3, 0)
    if "20i" in SET_SHOTS:
        a, b = _rg("20i")
        pindah(Y, a, (OX - 1.6, OY + 0.4, OZ), rotz=math.pi / 2)
        seketika(Y, a, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0, spine=(0.05, 0, 0), shR=(-0.6, 0.3, 0), elR=1.2, shL=(-0.5, -0.3, 0), elL=1.1)
        for k, f in enumerate(range(a + 10, b - 10, 22)):                  # memperagakan: tangan membuka-menutup
            pose(Y, f, dur=10, shR=(-1.0 - 0.3 * (k % 2), 0.5, 0), elR=0.6 + 0.6 * (k % 2), shL=(-0.9, -0.5 + 0.2 * (k % 2), 0), elL=0.5)
        lihat(AT, a + 4, yaw=0.0, pitch=0.0, dur=6)
    if "20j" in SET_SHOTS:
        a, b = _rg("20j")
        pose(Y, a + 2, dur=6, spine=(0.6, 0, 0), shR=(-2.2, 0.2, 0), elR=1.8, shL=(-2.2, -0.2, 0), elL=1.8, tinggi=-0.2, knL=0.6, knR=0.6, hipL=(-0.6, 0, 0),
             hipR=(-0.6, 0, 0))
        pose(AT, a + 2, dur=6, spine=(0.5, 0, 0), shR=(-2.0, 0.2, 0), elR=1.8, shL=(-2.0, -0.2, 0), elL=1.8)
    if "20k" in SET_SHOTS:
        a, b = _rg("20k")
        pindah(Y, a, (OX - 4, OY + 2.3, OZ), rotz=0.3)
        seketika(Y, a, hipL=(-1.6, 0, 0), hipR=(-1.6, 0, 0), knL=2.3, knR=2.3, tinggi=-0.55, spine=(0.7, 0, 0), shR=(-1.0, 0.2, 0), elR=1.6, shL=(-1.0, -0.2, 0), elL=1.6)
        kunci(Y["root"], "location", [(a + 20, (OX - 4, OY + 2.3, OZ)), (a + 45, (OX - 4, OY + 1.4, OZ))])
        pose(Y, a + 22, dur=26, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0, spine=(0.15, 0, 0), shR=(-0.3, 0.2, 0), elR=0.4, shL=(-0.5, -0.2, 0), elL=0.8)
        lihat(Y, a + 50, yaw=0.5, pitch=0.1, dur=14)
    tampak_shot(Y["root"], ("20g", "20h", "20i", "20j", "20k"))
    for nm in ("mg_kursi0", "mg_kursi_kaki0"):                           # 20k: kursi Yamaguchi terpental ledakan (tak menembus kakinya)
        o = bpy.data.objects.get(nm)
        if o: tampak_shot(o, ("20f", "20g", "20h", "20i", "20j"))
    tampak_shot(pensil, ("20g", "20h"))
    # ---- kilat 20j: lampu besar di luar jendela; kaca lenyap, kertas beterbangan; 20k: rusak + debu
    sinar = lampu("kilat_naga", "AREA", 0, "#ffffff", (OX, WY + 3, OZ + 2), ukuran=20); arahkan(sinar, (OX, OY, OZ + 1))
    isi = lampu("isi_kantor_naga", "AREA", 0, "#fff0dc", (OX, WY - 0.6, OZ + 2.0), ukuran=18); arahkan(isi, (OX, OY - 2, OZ + 0.8))
    per_shot(isi.data, "energy", {**{n: 900.0 for n in ("20f", "20g", "20h", "20i")}, "20j": 900.0, "20k": 600.0}, 0.0)
    kertas = mat("kertas_naga", "#efe8d8", rough=0.9)
    rusak = empty("kn_rusak", (0, 0, 0))
    for k in range(40):
        o = box(f"kn_kertas_lantai{k}", (0.3, 0.42, 0.002), (OX + rr.uniform(-9, 9), OY + rr.uniform(-5, 5), OZ + 0.004), kertas, bevel=0, parent=rusak)
        o.rotation_euler.z = rr.uniform(0, 3)
    for k in range(80):
        o = box(f"kn_beling{k}", (rr.uniform(0.03, 0.1),) * 2 + (0.004,), (OX + rr.uniform(-9.5, 9.5), WY - rr.uniform(0.3, 5), OZ + 0.004),
                mat("beling_naga", "#d8e8ec", rough=0.05, spec=0.9), bevel=0, parent=rusak)
        o.rotation_euler.z = rr.uniform(0, 3)
    tampak_shot(rusak, ["20k"]); tampak_shot(kc, ("20f", "20g", "20h", "20i"))
    if "20j" in SET_SHOTS:
        a, b = _rg("20j")
        kunci(sinar.data, "energy", [(a - 1, 0), (a + 2, 120000), (a + 10, 60000), (b, 12000)])
        kunci(sinar.data, "energy", [(b + 1, 0)], "CONSTANT")
        for k in range(50):                                                # kertas beterbangan menjauhi jendela
            o = box(f"kn_kertas_terbang{k}", (0.3, 0.42, 0.002), (0, 0, 0), kertas, bevel=0)
            PK._balistik(o, (OX + rr.uniform(-7, 7), OY + rr.uniform(-2, 3), OZ + rr.uniform(0.9, 1.3)),
                         (rr.uniform(-1, 1), rr.uniform(-9, -4), rr.uniform(1, 4)), a + 1, 50, g=3.0, lantai=OZ + 0.004,
                         putar=Vector((rr.uniform(-15, 15), rr.uniform(-15, 15), rr.uniform(-15, 15))))
            tampak_shot(o, ["20j"])
    kb = kabut("debu_naga", (20, 12, 3.4), (OX, OY, OZ + 1.7), kepadatan=0.02, warna="#c8b89a", anis=0.3)
    tampak_shot(kb, ["20k"])
    # ---- kamera
    cam("20f", (OX + 8.5, OY - 5.2, OZ + 1.8), (OX - 2, WY + 30, OZ - 2), 28, keys_loc=[(1.0, (OX + 7.5, OY - 4.2, OZ + 1.75))], goyang=0.0015)
    cam("20g", (OX - 1.5, OY + 3.0, OZ + 1.75), (OX - 4.0, OY + 1.8, OZ + 1.1), 32, keys_loc=[(1.0, (OX - 1.8, OY + 2.9, OZ + 1.72))], goyang=0.0012)
    if "20h" in SET_SHOTS:
        scn.frame_set(RANGE["20h"][0] + 2); bpy.context.view_layer.update()
        H = Y["handR"].matrix_world.translation.copy(); sg = 1 if H.x >= Y["root"].location.x else -1
        fk = empty("fokus_tangan", H)
        c0 = H + Vector((sg * 0.55, -0.3, 0.45))
        cam("20h", c0, H, 45, keys_loc=[(1.0, c0 + Vector((sg * 0.05, 0.12, 0)))], dof=(fk, 2.8), goyang=0.0008)
    cam("20i", (OX + 1.7, OY - 1.1, OZ + 1.6), (OX - 1.6, OY + 0.5, OZ + 1.4), 35, keys_loc=[(1.0, (OX + 1.5, OY - 1.0, OZ + 1.58))], goyang=0.0012)
    c = cam("20j", (OX + 7.5, OY - 4.5, OZ + 1.6), (OX - 1, OY + 1.5, OZ + 1.2), 32, goyang=0.002)[0]
    if c:
        a, b = _rg("20j"); getar(c, a + 1, kuat=0.05, lama=20)
    cam("20k", (OX - 1.8, OY + 0.2, OZ + 0.7), (OX - 4, OY + 1.8, OZ + 0.9), 35, goyang=0.0012)


# ==================================================================== TELUK 20l
def teluk():
    rr = random.Random(21)
    a, b = _rg("20l")
    box("teluk_air", (30000, 30000, 1), (TX, TY + 12000, -0.5), mat("air_teluk_n", "#3a5a6a", rough=0.15, spec=0.6), bevel=0)
    hijau = [mat(f"bukit_naga{k}", c, rough=0.95) for k, c in enumerate(("#4a6040", "#56704a", "#3e5236"))]
    for k in range(16):                                                  # bukit mengapit teluk + bukit di depan jamur
        x = TX + rr.uniform(-5000, 5000); y = TY + rr.uniform(4500, 8000)
        G(sphere(f"bukit_n{k}", rr.uniform(600, 1100), (x, y, -250), hijau[k % 3], scale=(1.6, 1.0, 0.55), seg=24), 0.0)
    for sx in (-1, 1):
        G(sphere(f"tanjung{sx}", 900, (TX + sx * 2600, TY + 2500, -300), hijau[0], scale=(1.0, 2.2, 0.45), seg=24), 0.0)
    rumah = mat("rumah_jauh_n", "#8a8078", rough=0.9)
    for k in range(160):                                                 # kota kecil di pantai
        x = TX + rr.uniform(-2200, 2200); y = TY + rr.uniform(3600, 4400)
        box(f"rumah_jauh{k}", (rr.uniform(15, 40), rr.uniform(15, 30), rr.uniform(6, 14)), (x, y, 4), rumah, bevel=0)
    jm = J.awan_jamur("jamur_naga", (TX + 700, TY + 9500, 0), tinggi=8000, lebar_topi=4200, seed=11, pijar="#9a6a50", pijar_kuat=0.08,
                      f_tumbuh=a - 200, lama_tumbuh=500)
    mpj = bpy.data.materials.get("jamur_naga_pijar")
    if mpj:
        b_ = mpj.node_tree.nodes["Principled BSDF"]; b_.inputs["Base Color"].default_value = (*lin("#7a6c66"), 1)
        setin(b_, ["Emission Strength"], 0.0)
    tampak_shot(jm, ["20l"])
    c = cam("20l", (TX, TY - 400, 60), (TX + 300, TY + 9000, 2800), 24, goyang=0.0008)[0]
    if c: c.data.clip_end = 80000; c.data.clip_start = 1.0


# ==================================================================== BERANDA 24g/24h
def beranda(sky, sun):
    rr = random.Random(24)
    sore = lampu("surya_sore_naga", "SUN", 0, "#ffb070", (VX, VY, 50)); sore.rotation_euler = (math.radians(80), 0, math.radians(200))
    per_shot(sore.data, "energy", {"24g": 3.0, "24h": 3.0}, 0.0)
    per_shot(sun.data, "energy", {"24g": 0.0, "24h": 0.0}, sun.data.energy)
    if sky is not None:
        per_shot(sky, "sun_elevation", {"24g": math.radians(5), "24h": math.radians(5)}, sky.sun_elevation)
    kayu = mat_textured("kayu_beranda", "#7a5a3a", "#64482e", "noise", 8, rough=0.6)
    box("beranda_lantai", (6, 2.0, 0.12), (VX, VY, 0.5), kayu, bevel=0.01)
    box("beranda_tanah", (40, 22, 0.2), (VX, VY, -0.1), mat_textured("tanah_beranda", "#6a5e48", "#5a5040", "noise", 20, rough=0.95), bevel=0)
    for sx in (-1, 1):
        cyl(f"beranda_tiang{sx}", 0.08, 2.6, (VX + sx * 2.8, VY + 0.9, 1.8), kayu, seg=10)
    box("beranda_atap", (6.6, 2.8, 0.1), (VX, VY + 0.4, 3.15), mat("atap_beranda", "#3a3a40", rough=0.5), rot=(0.25, 0, 0), bevel=0.01)
    box("beranda_dinding", (6, 0.2, 3.0), (VX, VY - 1.0, 2.0), mat("dinding_beranda", "#d8ccb4", rough=0.85), bevel=0)
    box("beranda_shoji", (2.4, 0.06, 1.9), (VX - 1.2, VY - 0.9, 1.5), mat("shoji_beranda", "#ece4d0", rough=0.9, emit="#ffe8c8", strength=0.3), bevel=0)
    for k in range(5):                                                   # tanaman pot
        cyl(f"pot_b{k}", 0.15, 0.3, (VX - 2.6 + k * 0.4, VY - 0.6, 0.71), mat("pot_tanah", "#8a5a3a"), seg=14)
        sphere(f"daun_b{k}", 0.22, (VX - 2.6 + k * 0.4, VY - 0.6, 1.0), mat("daun_pot", "#4a6a3a", rough=0.9), seg=12)
    # teluk modern di depan: air, kota seberang, jembatan, bukit
    box("teluk_kini_n", (8000, 6000, 1), (VX, VY + 3010, -1.0), mat("air_sore", "#5a6a7a", rough=0.1, spec=0.7), bevel=0)
    fas = [mat_gambar(f"fasad_{c}_m", tekstur(f"fasad_{c}.png"), rough=0.6) for c in "abc"]
    for k in range(90):
        x = VX + rr.uniform(-2500, 2500); y = VY + rr.uniform(1500, 2400); h = rr.uniform(12, 70)
        G(box(f"gedung_n{k}", (rr.uniform(18, 40), rr.uniform(18, 30), h), (x, y, h / 2), rr.choice(fas), bevel=0.1), 0.02)
    for k in range(10):
        G(sphere(f"bukit_kini_n{k}", rr.uniform(400, 700), (VX + rr.uniform(-3000, 3000), VY + rr.uniform(2800, 3600), -150),
                 mat("bukit_sore", "#5a6a4e", rough=0.95), scale=(1.6, 1.0, 0.55), seg=20), 0.0)
    jb = mat("jembatan_n", "#c8c4bc", rough=0.6)
    box("jembatan_dek", (1400, 14, 4), (VX + 400, VY + 1200, 40), jb, bevel=0)
    for k in range(2):
        box(f"jembatan_menara{k}", (6, 10, 120), (VX + 400 + (k - 0.5) * 700, VY + 1200, 60), jb, bevel=0)
    # Yamaguchi tua duduk di tepi beranda, kaki menjuntai, buku puisi di pangkuan
    Y = T("YamaguchiTua", (VX + 0.6, VY + 0.55, 0.56 + 0.1), math.pi, kulit="#d0a880", baju="#5a5e66", celana="#3a3a40", rambut="#e8e6e0",
          gaya_rambut="side", tinggi=0.96)
    logam = mat("kacamata_tua", "#2a2a28", metal=0.6, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"YT_kcm{sx}", 0.08, 0.01, (sx * 0.12, -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=Y["head"]), 0.0015)
    pose(Y, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.4, knR=1.5, tinggi=-0.1, spine=(0.25, 0, 0),
         shR=(-0.85, 0.25, 0), elR=1.1, shL=(-0.85, -0.25, 0), elL=1.1)
    buku = empty("buku_puisi", (0, 0, 0))
    box("buku_sampul", (0.4, 0.28, 0.012), (0, 0, 0), mat("sampul_buku", "#5a2a24", rough=0.6), parent=buku, bevel=0.004)
    hal = mat("halaman_buku", "#efe6d0", rough=0.9)
    for sx in (-1, 1):                                                   # terbuka: dua halaman sedikit melengkung ke atas
        box(f"buku_halaman{sx}", (0.19, 0.27, 0.012), (sx * 0.097, 0, 0.018), hal, rot=(0, -sx * 0.12, 0), parent=buku, bevel=0)
    for k in range(6):
        box(f"buku_baris{k}", (0.13, 0.004, 0.001), (0.1, -0.09 + k * 0.03, 0.03 + 0.0), mat("tinta_buku", "#3a3430"), parent=buku, bevel=0)
    scn.frame_set(1); bpy.context.view_layer.update(); pegang(Y, "R", buku, dz=0.0)
    lihat(Y, 2, yaw=0.0, pitch=-0.05, dur=4)
    if "24h" in SET_SHOTS:
        lihat(Y, RANGE["24h"][0], yaw=0.0, pitch=0.5, dur=2)
    cam("24g", (VX - 1.9, VY - 0.8, 1.85), (VX + 0.6, VY + 5.0, 0.9), 26, keys_loc=[(1.0, (VX - 1.7, VY - 0.8, 1.83))], goyang=0.0008)
    isi = lampu("isi_beranda", "AREA", 0, "#ffc890", (VX + 0.6, VY + 3.0, 1.6), ukuran=2.0); arahkan(isi, (VX + 0.6, VY + 0.55, 1.2))
    per_shot(isi.data, "energy", {"24g": 120.0, "24h": 80.0}, 0.0)
    if "24h" in SET_SHOTS:
        BUKU = buku.matrix_world.translation.copy(); fk = empty("fokus_buku", BUKU)
        cam("24h", BUKU + Vector((0.2, 0.5, 0.5)), BUKU, 50, dof=(fk, 2.2), goyang=0.0006)
    for o in bpy.data.objects:
        if o.type == "CAMERA" and o.name in ("K24g", "K24h"): o.data.clip_end = 20000

