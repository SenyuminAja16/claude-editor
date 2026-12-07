"""Set LA — Proyek Manhattan 1943–1945.
8a  mesa Los Alamos dari tinggi: barak kayu hijau, menara air, pagar kawat, jip melaju di jalan tanah, gunung; LD semak & pagar.
8b  gerbang berjaga: papan RESTRICTED AREA, penjaga memeriksa kartu pekerja; palang naik; LD palang.
8c  pabrik raksasa memanjang (pemurnian uranium) pagi: ribuan pekerja & bus di gerbang saat ganti giliran (x = +3000).
8d  kompleks reaktor di tepi sungai gurun: gedung blok, cerobong, rel, tiang listrik (x = −3000).
8e  dalam barak lab: meja gambar dengan cetak biru (siluet luar), papan tulis, ilmuwan berdiskusi, lampu neon (interior di LX, LY).
8f  Oppenheimer (kartun generik: kurus, topi bulat, pipa) di beranda kayu menatap gunung, sore.
Mesa di sekitar (0, 0): jalan tanah sepanjang Y di x=0, pagar di y=−40, barak di y 20..130, gunung di +Y jauh.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
from set_PEARL import _gunung_hijau
from suasana import tiang_listrik, kabel

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.0, vinyet=0.38, hangat=0.08, hidup=0.24)
FX, RX = 3000.0, -3000.0          # pusat pabrik (8c) & reaktor (8d)
LX, LY = -400.0, 300.0            # interior lab (8e)


def jip(nama, loc, rz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = mat("jip_zaitun", "#4e5636", rough=0.6, metal=0.15); ban = mat("ban", "#161616", rough=0.8); krom = mat("krom_kusam", "#9a9a92", metal=0.8, rough=0.4)
    G(box(nama + "_badan", (1.55, 3.1, 0.55), (0, 0, 0.75), m, parent=root, bevel=0.05), 0.006)
    G(box(nama + "_kap", (1.25, 1.1, 0.2), (0, -0.95, 1.1), m, parent=root, bevel=0.06), 0.006)
    box(nama + "_gril", (1.0, 0.05, 0.45), (0, -1.56, 0.88), mat("gril_gelap", "#2a2e22"), parent=root, bevel=0.01)
    for sx in (-1, 1):
        sphere(f"{nama}_lampu{sx}", 0.08, (sx * 0.38, -1.58, 0.95), krom, scale=(1, 0.5, 1), parent=root, seg=12)
    rod(nama + "_kaca_k1", (-0.7, -0.4, 1.02), (-0.7, -0.4, 1.5), 0.02, m, parent=root)
    rod(nama + "_kaca_k2", (0.7, -0.4, 1.02), (0.7, -0.4, 1.5), 0.02, m, parent=root)
    rod(nama + "_kaca_k3", (-0.7, -0.4, 1.5), (0.7, -0.4, 1.5), 0.02, m, parent=root)
    box(nama + "_kaca", (1.36, 0.02, 0.44), (0, -0.4, 1.26), mat("kaca_jip", "#8aa0a8", rough=0.05), parent=root, bevel=0)
    for k, y in enumerate((0.1, 0.85)):
        G(box(f"{nama}_jok{k}", (1.2, 0.5, 0.25), (0, y, 1.12), mat("jok_kanvas", "#3a3e2c", rough=0.9), parent=root, bevel=0.04), 0.003)
    G(cyl(nama + "_serep", 0.34, 0.2, (0, 1.62, 0.95), ban, rot=(math.pi / 2, 0, 0), parent=root, seg=20), 0.004)
    for sx in (-1, 1):
        for sy in (-1.0, 1.0):
            G(cyl(f"{nama}_roda{sx}{sy}", 0.36, 0.26, (sx * 0.78, sy, 0.36), ban, rot=(0, math.pi / 2, 0), parent=root, seg=20), 0.004)
    cyl(nama + "_bintang", 0.2, 0.01, (0, -1.0, 1.21), mat("bintang_putih", "#f2f0ea", rough=0.5), parent=root, seg=5)
    return root


def bus(nama, loc, rz=0.0, warna="#5a6a7a"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = mat("bus_" + warna, warna, rough=0.5, metal=0.2); kaca = mat("kaca_bus", "#2a343c", rough=0.1)
    G(box(nama + "_badan", (2.4, 9.5, 2.4), (0, 0, 1.6), m, parent=root, bevel=0.25), 0.01)
    G(box(nama + "_atap", (2.3, 9.3, 0.2), (0, 0, 2.85), mat("atap_bus", "#d8d4c8", rough=0.5), parent=root, bevel=0.08), 0.005)
    for sx in (-1, 1):
        box(f"{nama}_jendela{sx}", (0.04, 8.0, 0.7), (sx * 1.21, 0.3, 2.2), kaca, parent=root, bevel=0)
    for sx in (-1, 1):
        for sy in (-3.3, 3.1):
            G(cyl(f"{nama}_roda{sx}{sy}", 0.5, 0.3, (sx * 1.1, sy, 0.5), mat("ban", "#161616", rough=0.8), rot=(0, math.pi / 2, 0), parent=root, seg=16), 0.004)
    return root


def barak(nama, loc, w=30.0, d=8.0, h=3.4, rz=0.0, cat="#6a7656"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    dd = mat_textured("barak_" + cat, cat, "#5a6448", "planks", 1.2, rough=0.8)
    G(box(nama + "_dinding", (w, d, h), (0, 0, h / 2 + 0.4), dd, parent=root, bevel=0.03), 0.02)
    box(nama + "_pondasi", (w + 0.2, d + 0.2, 0.4), (0, 0, 0.2), mat("pondasi_beton", "#8a8478", rough=0.9), parent=root, bevel=0.01)
    atap = mat("atap_ter", "#3a3632", rough=0.85)
    tr = 0.35
    for sy in (-1, 1):
        o = box(f"{nama}_atap{sy}", (w + 0.8, d / 2 / math.cos(tr) + 0.6, 0.12), (0, sy * d / 4, h + 0.4 + d / 4 * math.tan(tr)), atap, parent=root, bevel=0.02)
        o.rotation_euler = (sy * -tr, 0, 0)
    for sx in (-1, 1):
        o = box(f"{nama}_gevel{sx}", (0.1, d, d / 2 * math.tan(tr) * 2), (sx * w / 2, 0, h + 0.4), dd, parent=root, bevel=0)
        o.scale.z = 0.5
    kaca = mat("jendela_barak", "#1e2228", rough=0.15); putih = mat("kusen_putih", "#efe8da", rough=0.5)
    n = int(w / 3.2)
    for sy in (-1, 1):
        for k in range(n):
            x = -w / 2 + 1.6 + k * 3.2
            box(f"{nama}_j{sy}{k}", (1.1, 0.06, 1.2), (x, sy * (d / 2 + 0.01), 0.4 + h * 0.6), kaca, parent=root, bevel=0)
            box(f"{nama}_jk{sy}{k}", (1.25, 0.04, 1.35), (x, sy * (d / 2 + 0.0), 0.4 + h * 0.6), putih, parent=root, bevel=0)
    return root


def menara_air(nama, loc, tinggi=18.0):
    root = empty(nama, loc)
    besi = mat("besi_menara", "#6a645a", metal=0.6, rough=0.5); tangki = mat_textured("kayu_tangki", "#7a6a52", "#5a4a38", "planks", 1.5)
    for k in range(4):
        a = k * math.pi / 2 + math.pi / 4
        rod(f"{nama}_kaki{k}", (4.2 * math.cos(a), 4.2 * math.sin(a), 0), (3.0 * math.cos(a), 3.0 * math.sin(a), tinggi), 0.18, besi, parent=root)
    for z in (tinggi * 0.35, tinggi * 0.7):
        for k in range(4):
            a, b = k * math.pi / 2 + math.pi / 4, (k + 1) * math.pi / 2 + math.pi / 4
            r = 4.2 - 1.2 * z / tinggi
            rod(f"{nama}_silang{k}_{int(z)}", (r * math.cos(a), r * math.sin(a), z), (r * math.cos(b), r * math.sin(b), z), 0.08, besi, parent=root)
    G(cyl(nama + "_tangki", 4.0, 5.5, (0, 0, tinggi + 2.75), tangki, parent=root, seg=32), 0.02)
    G(cyl(nama + "_atap", 4.3, 2.0, (0, 0, tinggi + 6.5), mat("atap_tangki", "#4a4440", rough=0.7), r2=0.2, parent=root, seg=32), 0.02)
    return root


def semak(nama, loc, s=1.0, rr=None):
    m = mat("juniper", "#3e4a2e", rough=0.95)
    o = sphere(nama, 0.9 * s, (loc[0], loc[1], loc[2] + 0.5 * s), m, scale=(1, 1, 0.8 + (rr.random() * 0.5 if rr else 0)), seg=10)
    PK._lumpy(o, kuat=0.25 * s, skala=0.6 * s, seed=hash(nama) % 97)
    return o


def pagar(nama, x0, x1, y, celah=None):
    kayu = mat("tiang_pagar", "#6a5a42", rough=0.9); kawat = mat("kawat", "#5a5652", metal=0.7, rough=0.5)
    x = x0
    while x <= x1:
        if not (celah and celah[0] < x < celah[1]):
            rod(f"{nama}_t{int(x)}", (x, y, 0), (x, y, 2.4), 0.06, kayu)
        x += 3.0
    for z in (0.5, 1.0, 1.5, 2.0, 2.35):
        segs = [(x0, celah[0]), (celah[1], x1)] if celah else [(x0, x1)]
        for k, (a, b) in enumerate(segs):
            rod(f"{nama}_kw{k}_{z}", (a, y, z), (b, y, z), 0.008, kawat)


def pekerja_kecil(nama, loc, rr, basis):
    b = basis[0].copy(); link(b); b.location = loc
    b.material_slots[0].link = "OBJECT"; b.material_slots[0].material = rr.choice(basis[2])
    h = basis[1].copy(); link(h); h.parent = b; h.location = (0, 0, 1.55)
    return b


def bangun():
    rr = random.Random(43)
    w = Z.langit_nishita("siang", kuat=1.0)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    per_shot(sky, "sun_elevation", {"8c": math.radians(16), "8f": math.radians(9)}, bawaan=math.radians(55))
    sun = matahari("mentari", 4.2, "#fff2dc", (math.radians(35), 0, math.radians(25)), sudut=0.02)
    per_shot(sun, "rotation_euler", {"8c": (math.radians(74), 0, math.radians(70)), "8f": (math.radians(81), 0, math.radians(-75))},
             bawaan=(math.radians(35), 0, math.radians(25)))
    per_shot(sun.data, "energy", {"8c": 3.6, "8f": 3.4}, bawaan=4.2)
    per_shot(sun.data, "color", {"8c": (1.0, 0.85, 0.65), "8f": (1.0, 0.62, 0.35)}, bawaan=(1.0, 0.95, 0.86))
    # ------------------------------------------------ tanah & gunung
    Z.tanah("mesa_tanah", (1600, 1600), (0, 0, 0), tint="#a88e64", kuat=0.45, skala=0.2)
    jalan = mat("jalan_tanah", "#8a7656", rough=0.95)
    box("jalan_mesa", (6, 700, 0.04), (0, -150, 0.02), jalan, bevel=0)
    box("jalan_mesa_x", (300, 6, 0.04), (0, 10, 0.02), jalan, bevel=0)
    gn = _gunung_hijau("gunung", -4500, 4500, 1300, 5000, tinggi=900, nx=140, ny=60, seed=11)
    gn.data.materials[0] = mat_textured("gunung_gurun_m", "#4e5440", "#3a3e30", "cloth", 0.004, rough=0.95)
    tebing = _gunung_hijau("ngarai", -1500, 1500, -1800, -800, tinggi=500, nx=60, ny=20, seed=4)
    tebing.scale.y = -1; tebing.location.y = -2600
    tebing.data.materials[0] = mat_textured("tebing_m", "#b08a5e", "#8a6a48", "cloth", 0.004, rough=0.95)
    for k in range(420):
        x, y = rr.uniform(-700, 700), rr.uniform(-700, 650)
        if abs(x) < 9 or (-100 < x < 100 and 10 < y < 140) or (-10 < x < 20 and -50 < y < -30): continue
        semak(f"semak{k}", (x, y, 0), rr.uniform(0.6, 1.6), rr)
    for k in range(60):                                         # pohon pinus jarang di tepi mesa
        x, y = rr.uniform(-600, 600), rr.uniform(160, 650)
        h = rr.uniform(6, 12)
        rod(f"pinus_b{k}", (x, y, 0), (x, y, h * 0.4), 0.2, mat("batang_pinus", "#4a3a2a"))
        G(cyl(f"pinus{k}", h * 0.22, h * 0.8, (x, y, h * 0.6), mat("daun_pinus", "#2e3e26", rough=0.95), r2=0.2, seg=10), 0.02)
    # ------------------------------------------------ barak, menara air, pagar, gerbang
    for i in range(3):
        for j in range(3):
            barak(f"barak{i}{j}", (-55 + i * 42, 30 + j * 22, 0), cat=rr.choice(("#6a7656", "#5e6a4e", "#74805e")))
    barak("barak_lab", (70, 40, 0), w=40, d=10, h=4.0, rz=math.pi / 2, cat="#7a8266")
    menara_air("menara_air", (40, 120, 0))
    pagar("pagar", -300, 300, -40, celah=(-4, 4))
    gt = PK.palang("palang", (-3.6, -40, 0), rotz=0.0, panjang=7.0)
    a8b, b8b, _ = RANGE["8b"]
    lg = gt["lengan"]
    naik = a8b + int((b8b - a8b) * 0.6)
    kunci(lg, "rotation_euler", [(naik, tuple(lg.rotation_euler)), (naik + 25, (lg.rotation_euler.x, -1.3, lg.rotation_euler.z))])
    pos = empty("pos_jaga", (6.5, -42.5, 0))
    papan_pos = Z.mat_foto("papan_pos", "PaintedWood008C", 0.6, tint="#d8d0b8", tint_kuat=0.7, kotor=0.4)
    G(box("pos_dinding", (3.0, 3.0, 2.6), (0, 0, 1.3), papan_pos, parent=pos, bevel=0.02), 0.004)
    G(box("pos_atap", (3.6, 3.6, 0.15), (0, 0, 2.7), mat("atap_ter", "#3a3632", rough=0.85), parent=pos, bevel=0.02), 0.004)
    box("pos_jendela", (0.04, 1.6, 0.9), (-1.52, 0, 1.6), mat("jendela_barak", "#1e2228", rough=0.15), parent=pos, bevel=0)
    for k, x in enumerate((-9.0, 9.5)):
        rod(f"papan_tiang{k}a", (x - 0.9, -41.0, 0), (x - 0.9, -41.0, 2.2), 0.05, mat("tiang_pagar", "#6a5a42"))
        rod(f"papan_tiang{k}b", (x + 0.9, -41.0, 0), (x + 0.9, -41.0, 2.2), 0.05, mat("tiang_pagar", "#6a5a42"))
        bidang(f"papan_peringatan{k}", 2.1, 1.4, (x, -41.08, 1.6), mat_gambar("papan_peringatan.png", tekstur("papan_peringatan.png"), rough=0.7))
    # penjaga & pekerja di gerbang (8b)
    jaga = Z.tentara("Penjaga", (2.2, -41.2, 0), 0.0, negara="us", senjata=True)
    pkr = T("PekerjaGerbang", (2.0, -43.0, 0), math.pi, kulit="#e0b898", baju="#6a5a4a", celana="#3a3a3e", rambut="#3a2a1e", topi="straw")
    kartu = box("kartu_pas", (0.09, 0.005, 0.06), (0, 0, 0), mat("kartu_putih", "#ece6d6"), bevel=0.002)
    pose(pkr, a8b, dur=1, overshoot=0, tahan=False, shR=(-1.25, 0.1, 0), elR=0.4)
    pose(jaga, a8b, dur=1, overshoot=0, tahan=False, shL=(-1.1, -0.1, 0), elL=0.6)
    scn.frame_set(a8b); bpy.context.view_layer.update(); pegang(pkr, "R", kartu, dz=-0.05, dy=-0.06)
    lihat(jaga, a8b + 1, yaw=0.0, pitch=-0.25, dur=4); lihat(jaga, a8b + 50, yaw=0.0, pitch=0.05, dur=10)
    pose(pkr, naik + 5, dur=14, shR=(-0.2, 0, 0), elR=0.2)
    jaga2 = Z.tentara("Penjaga2", (-5.0, -41.6, 0), 0.25, negara="us", senjata=True)
    # jip melaju di jalan mesa (8a)
    a8a, b8a, _ = RANGE["8a"]
    jp = jip("jip", (2.0, -200, 0), rz=math.pi)
    kunci(jp, "location", [(a8a, (1.8, -150, 0)), (b8a, (1.8, -70, 0))], interp="LINEAR")
    jip("jip_parkir", (14, -48, 0), rz=math.pi / 2 + 0.2)
    Z.truk_tua("truk_mesa", (-14, 8, 0), rz=-math.pi / 2, warna="#4e5636")
    for k in range(8):                                           # orang berjalan di mesa (8a)
        P = T(f"Warga{k}", (rr.uniform(-40, 40), rr.uniform(15, 18), 0), rr.choice((math.pi / 2, -math.pi / 2)),
              kulit="#e0b898", baju=rr.choice(("#6a5a4a", "#5a6a7a", "#8a7a5a")), celana="#3a3a3e", rambut="#3a2a1e")
        tampak_shot(P["root"], ["8a"])
    for k in range(6):
        tiang_listrik(f"tiang_mesa{k}", (-9, -200 + k * 45, 0), mat("tiang_pagar", "#6a5a42"), tinggi=8)
        if k: kabel(f"kabel_mesa{k}", Vector((-9, -200 + (k - 1) * 45, 7.6)), Vector((-9, -200 + k * 45, 7.6)), kendur=0.8)
    # ------------------------------------------------ 8f beranda Oppenheimer (barak utara)
    beranda = barak("barak_beranda", (0, 150, 0), w=22, d=8, cat="#6e7a58")
    kayu_b = mat_textured("kayu_beranda", "#7a5e3e", "#5a4028", "planks", 2.0)
    G(box("beranda_lantai", (14, 2.8, 0.15), (0, 155.4, 0.5), kayu_b, bevel=0.01), 0.004)
    G(box("beranda_atap", (14.4, 3.2, 0.12), (0, 155.6, 3.6), mat("atap_ter", "#3a3632", rough=0.85), rot=(0.12, 0, 0), bevel=0.01), 0.004)
    for k in range(6):
        rod(f"beranda_tiang{k}", (-6.8 + k * 2.72, 156.6, 0.55), (-6.8 + k * 2.72, 156.6, 3.45), 0.08, kayu_b)
    rod("beranda_pegangan", (-6.8, 156.6, 1.4), (6.8, 156.6, 1.4), 0.04, kayu_b)
    OP = T("Oppenheimer", (1.2, 155.8, 0.58), math.pi, kulit="#e8c4a4", baju="#8a7a62", celana="#5a5246", sepatu="#2a1c12", rambut="#2a2420",
           tinggi=1.05)
    OP["spine"].scale = (0.82, 0.85, 1.0)
    h = OP["head"]; topi_m = mat("topi_porkpie", "#4a4038", rough=0.7)
    G(cyl("Opp_topi_tepi", 0.46, 0.03, (0, 0, 0.26), topi_m, parent=h, seg=32), 0.002)
    G(cyl("Opp_topi_mahkota", 0.3, 0.2, (0, 0, 0.36), topi_m, r2=0.27, parent=h, seg=32), 0.002)
    torus("Opp_topi_pita", 0.29, 0.02, (0, 0, 0.3), mat("pita_topi", "#2a2420"), parent=h)
    pipa_m = mat("kayu_pipa", "#4a2a18", rough=0.4)
    rod("Opp_pipa_batang", (0.06, -0.33, -0.13), (0.2, -0.45, -0.17), 0.012, pipa_m, parent=h)
    G(cyl("Opp_pipa_kepala", 0.04, 0.08, (0.21, -0.46, -0.13), pipa_m, parent=h, seg=12), 0.001)
    a8f, b8f, _ = RANGE["8f"]
    pose(OP, a8f, dur=1, overshoot=0, tahan=False, shL=(-0.3, 0.2, 0.4), elL=1.9, shR=(0.1, 0, 0.1), elR=0.2)
    lihat(OP, a8f + 1, yaw=0.0, pitch=0.12, dur=4)
    isi_f = lampu("isi_beranda", "AREA", 220, "#ffd6a8", (3.6, 158.4, 2.4), ukuran=2.0); arahkan(isi_f, (1.2, 155.9, 1.8))
    tampak_shot(OP["root"], ["8f"])
    # ------------------------------------------------ 8c pabrik raksasa (pagi)
    Z.tanah("pabrik_tanah", (2200, 1600), (FX, 100, 0), tint="#7a7a5a", kuat=0.4, skala=0.2)
    beton = mat_textured("beton_pabrik", "#c4beb0", "#a8a294", "cloth", 0.08, rough=0.85)
    jkaca = mat("jendela_pabrik", "#3a4048", rough=0.2)
    for k, (cx, cy, L, rz_) in enumerate(((FX, 300, 900, 0), (FX - 450, 520, 440, math.pi / 2), (FX + 450, 520, 440, math.pi / 2))):
        o = box(f"pabrik{k}", (L, 70, 30), (cx, cy, 15), beton, rot=(0, 0, rz_), bevel=0.2)
        for z in (8, 19):
            box(f"pabrik{k}_jendela{z}", (L - 4, 70.4, 2.2), (cx, cy, z), jkaca, rot=(0, 0, rz_), bevel=0)
        box(f"pabrik{k}_atap", (L + 2, 72, 1.2), (cx, cy, 30.6), mat("atap_pabrik", "#5a5852", rough=0.8), rot=(0, 0, rz_), bevel=0.1)
        if k == 0:                                               # pilaster & pintu di muka depan (menghadap gerbang)
            for i in range(int(L / 15)):
                box(f"pilaster{i}", (1.4, 1.6, 30), (cx - L / 2 + 7.5 + i * 15, cy - 35.5, 15), mat("beton_pilaster", "#b0aa9c", rough=0.85), bevel=0.05)
            for i in range(-3, 4):
                box(f"pintu_pabrik{i}", (5, 0.6, 5), (cx + i * 45, cy - 35.4, 2.5), mat("pintu_pabrik", "#3a3e42", metal=0.4, rough=0.5), bevel=0.05)
    for k in range(6):
        G(cyl(f"cerobong_p{k}", 2.4, 55, (FX - 380 + k * 150, 380, 27.5), mat("bata_cerobong", "#7a4a3a", rough=0.8), r2=1.8, seg=20), 0.02)
    asap_p = [PK.asap_terus(f"asap_pabrik{k}", (FX - 380 + k * 150, 380, 56), RANGE["8c"][0] - 60, RANGE["8c"][1], tiap=4, skala=3.0, naik=5, pijar=False, garis_asap=False, lembut=True,
                            warna=("#d8d4cc", "#e4e0d8", "#ece8e0")) for k in range(6)]
    for k in range(10):
        Z.tanah(f"parkir{k}", (60, 30), (FX - 300 + k * 66, -40, 0.03), aid="Asphalt031", tint="#4a4a48", kuat=0.4, skala=0.3)
    pagar("pagar_pabrik", FX - 460, FX + 460, 220, celah=(FX - 30, FX + 30))
    box("jalan_pabrik", (40, 140, 0.05), (FX, 195, 0.03), mat("aspal_pabrik", "#5a5854", rough=0.9), bevel=0)
    gp = empty("pos_pabrik", (FX + 40, 216, 0))
    G(box("posp_dinding", (6, 4, 3.2), (0, 0, 1.6), beton, parent=gp, bevel=0.05), 0.01)
    a8c, b8c, _ = RANGE["8c"]
    for k in range(18):
        bx = bus(f"bus{k}", (FX + (1 if k % 2 else -1) * (45 + (k // 2) * 14) + rr.uniform(-1, 1), 178 + rr.uniform(-2, 2), 0), rz=math.pi / 2 + rr.uniform(-0.05, 0.05),
                 warna=rr.choice(("#5a6a7a", "#7a6a4a", "#6a4a3a", "#4a5a4a")))
    # kerumunan: badan + kepala murah (mesh berbagi), berjalan dari parkir ke gerbang & sebaliknya
    warna_baju = [mat(f"baju_kerumunan{i}", c, rough=0.8) for i, c in enumerate(("#4a5a6a", "#6a5a4a", "#3a3a3e", "#7a6a52", "#5a4a3a", "#8a8070", "#3a4a5a"))]
    b0 = cyl("kerumunan_badan", 0.24, 1.35, (0, 0, -1000), warna_baju[0], r2=0.18, seg=8)
    h0 = sphere("kerumunan_kepala", 0.15, (0, 0, -1000), mat("kulit_kerumunan", "#d8b090"), seg=8)
    for k in range(1100):
        masuk = k % 3 != 0
        x = FX + rr.gauss(0, 9 if masuk else 22)
        y0 = rr.uniform(150, 212) if masuk else rr.uniform(222, 262)
        y1 = y0 + rr.uniform(6, 10) * (1 if masuk else -1)
        b = pekerja_kecil(f"orang{k}", (x, y0, 0.68), rr, (b0, h0, warna_baju))
        kunci(b, "location", [(a8c, (x, y0, 0.68)), (b8c, (x + rr.uniform(-2, 2), y1, 0.68))], interp="LINEAR")
    tampak(b0, 1, False); tampak(h0, 1, False)
    # ------------------------------------------------ 8d kompleks reaktor di tepi sungai gurun
    Z.tanah("reaktor_tanah", (2400, 1600), (RX, 300, 0), tint="#b09468", kuat=0.5, skala=0.2)
    box("sungai", (2400, 140, 0.1), (RX, -90, 0.05), mat("air_sungai", "#3a5a6a", rough=0.06, metal=0.1), bevel=0)
    box("tebing_sungai", (2400, 12, 1.2), (RX, -14, 0.2), mat("pasir_tebing", "#9a8462", rough=0.95), rot=(0.12, 0, 0), bevel=0)
    beton2 = Z.mat_foto("beton_reaktor", "Concrete034", 0.3, tint="#c8c0ae", tint_kuat=0.45, kotor=0.35)
    box("reaktor_utama", (46, 40, 36), (RX, 160, 18), beton2, bevel=0.2)
    box("reaktor_sayap", (90, 30, 14), (RX - 60, 150, 7), beton2, bevel=0.2)
    box("reaktor_sayap2", (40, 60, 10), (RX + 50, 140, 5), beton2, bevel=0.2)
    box("reaktor_puncak", (20, 18, 8), (RX + 8, 160, 40), beton2, bevel=0.1)
    G(cyl("reaktor_cerobong", 3.0, 70, (RX + 35, 195, 35), beton2, r2=2.2, seg=24), 0.02)
    for k in range(4):
        box(f"pompa{k}", (16, 12, 6), (RX - 160 + k * 26, 20, 3), beton2, bevel=0.1)
        rod(f"pipa_air{k}", (RX - 160 + k * 26, 14, 1.5), (RX - 160 + k * 26, -25, 0.2), 0.8, mat("pipa_besi", "#6a645c", metal=0.6, rough=0.5))
    Z.rel("rel_reaktor", (RX - 700, 90), (RX + 500, 90))
    menara_air("menara_reaktor", (RX + 120, 200, 0), tinggi=24)
    for k in range(10):
        tiang_listrik(f"tiang_r{k}", (RX - 400 + k * 80, 60, 0), mat("tiang_pagar", "#6a5a42"), tinggi=12)
        if k: kabel(f"kabel_r{k}", Vector((RX - 400 + (k - 1) * 80, 60, 11.6)), Vector((RX - 400 + k * 80, 60, 11.6)), kendur=1.5)
    for k in range(200):
        x, y = rr.uniform(RX - 900, RX + 900), rr.uniform(30, 700)
        if RX - 200 < x < RX + 160 and y < 260: continue
        semak(f"sagebrush{k}", (x, y, 0), rr.uniform(0.5, 1.0), rr).active_material = mat("sagebrush", "#8a8e6a", rough=0.95)
    for k in range(3):
        Z.truk_tua(f"truk_r{k}", (RX - 60 + k * 14, 112, 0), rz=math.pi / 2, warna="#5a5a4a")
    # ------------------------------------------------ 8e dalam barak lab (lampu neon)
    R4.ruang("labla", 9.0, 7.0, 3.0, dinding="#dcd8c4", panel="#5a6a5a", lantai="#6a6458", pusat=(LX, LY))
    for k in range(3):
        y = LY - 2.0 + k * 2.2
        G(box(f"neon_rumah{k}", (2.4, 0.25, 0.08), (LX, y, 2.93), mat("rumah_neon", "#d8d8d0", metal=0.3), bevel=0.01), 0.002)
        cyl(f"neon{k}", 0.025, 2.2, (LX, y, 2.86), mat("tabung_neon", "#000000", emit="#e8f4ff", strength=10), rot=(0, math.pi / 2, 0), seg=10)
        lampu(f"neon_L{k}", "AREA", 160, "#eaf2ff", (LX, y, 2.8), ukuran=2.2)
    mg = empty("meja_gambar", (LX + 0.3, LY + 0.6, 0))
    kayu_mg = mat_textured("kayu_meja_gambar", "#8a6a48", "#6a4a30", "wood", 3, rough=0.5)
    for sx in (-1, 1):
        rod(f"mg_kaki{sx}", (sx * 0.7, 0, 0), (sx * 0.7, 0, 0.9), 0.04, kayu_mg, parent=mg)
    papan_mg = box("mg_papan", (1.6, 1.1, 0.04), (0, 0, 0.98), kayu_mg, rot=(0.35, 0, 0), parent=mg, bevel=0.01)
    Z.kertas_gambar("cetak_biru", 1.45, 1.0, (0, 0, 0.022), "cetak_biru.png", rot=(-math.pi / 2, 0, 0), parent=papan_mg)
    Z.pensil("pensil_mg", (LX + 0.6, LY + 0.45, 1.0), rz=0.4)
    bidang("papan_tulis_la", 2.6, 1.3, (LX - 4.37, LY + 0.5, 1.7), mat_gambar("papan_rumus.png", tekstur("papan_rumus.png"), rough=0.9), rot=(0, 0, math.pi / 2))
    # rak tabung (LD kiri depan)
    rak = empty("rak_tabung", (LX - 1.5, LY - 2.4, 0.95))
    G(box("rak_tabung_alas", (0.6, 0.18, 0.04), (0, 0, 0), kayu_mg, parent=rak, bevel=0.005), 0.001)
    G(box("rak_tabung_atas", (0.6, 0.18, 0.02), (0, 0, 0.1), kayu_mg, parent=rak, bevel=0.005), 0.001)
    kaca = mat("kaca_tabung", "#e8f0f0", rough=0.03)
    for k in range(6):
        cyl(f"tabung{k}", 0.018, 0.22, (-0.25 + k * 0.1, 0, 0.11), kaca, parent=rak, seg=12)
        cyl(f"tabung_isi{k}", 0.015, 0.08, (-0.25 + k * 0.1, 0, 0.05), mat(f"cairan{k % 3}", ("#3a8a6a", "#c8a04a", "#5a6aa8")[k % 3], rough=0.1), parent=rak, seg=12)
    box("meja_rak", (1.4, 0.7, 0.04), (LX - 1.5, LY - 2.3, 0.93), kayu_mg, bevel=0.01)
    for sx in (-1, 1):
        rod(f"meja_rak_kaki{sx}", (LX - 1.5 + sx * 0.6, LY - 2.3, 0), (LX - 1.5 + sx * 0.6, LY - 2.3, 0.91), 0.03, kayu_mg)
    for k in range(3):
        R4.berkas(f"berkas_la{k}", (LX + 2.6 + k * 0.05, LY + 2.6, 0.78), n=4 + k, tali=False)
    R4.meja_besar("meja_la", (LX + 2.6, LY + 2.7, 0), w=1.8, d=0.9, kulit="#3a4a3a")
    a8e, b8e, _ = RANGE["8e"]
    il = [T("IlmuwanLA1", (LX - 0.75, LY + 0.5, 0), -math.pi / 2 - 0.3, kulit="#e8c0a0", baju="#efeae0", celana="#4a4a50", rambut="#3a2a1e"),
          T("IlmuwanLA2", (LX + 1.35, LY + 0.55, 0), math.pi / 2 + 0.2, kulit="#e0b898", baju="#5a5a62", celana="#3a3a40", rambut="#1a1410", gaya_rambut="side"),
          T("IlmuwanLA3", (LX + 1.25, LY - 0.45, 0), math.pi / 2 + 0.9, kulit="#e8c4a8", baju="#7a6a52", celana="#4a4038", rambut="#8a6a4a")]
    pose(il[0], a8e, dur=1, overshoot=0, tahan=False, shR=(-1.3, 0.2, 0), elR=0.3)
    pose(il[1], a8e, dur=1, overshoot=0, tahan=False, shL=(-0.4, 0, 0), elL=1.6, shR=(-0.4, 0, 0), elR=1.6)
    pose(il[2], a8e, dur=1, overshoot=0, tahan=False, shR=(-0.6, 0, 0.3), elR=1.4)
    pose(il[0], a8e + 30, dur=12, shR=(-1.0, 0.35, 0), elR=0.6)
    lihat(il[1], a8e + 1, yaw=0.3, pitch=-0.2, dur=4)
    for P in il: tampak_shot(P["root"], ["8e"])
    # ------------------------------------------------ kamera
    cam("8a", (-75, -70, 22), (-5, 50, 2), 24, keys_tgt=[(1.0, (40, 60, 4))], keys_loc=[(1.0, (-68, -70, 22))], goyang=0.002)
    cam("8b", (4.9, -46.0, 0.9), (0.6, -41.4, 1.45), 35, keys_loc=[(1.0, (4.4, -45.0, 0.95))], goyang=0.002)
    cam("8c", (FX - 80, 120, 17), (FX - 5, 228, 7), 24, keys_tgt=[(1.0, (FX + 40, 228, 7))], keys_loc=[(1.0, (FX - 60, 121, 17))], goyang=0.001)
    cam("8d", (RX - 170, -130, 5), (RX - 20, 130, 18), 28, keys_tgt=[(1.0, (RX + 40, 130, 18))], keys_loc=[(1.0, (RX - 130, -130, 5))], goyang=0.001)
    fk = empty("fokus_mg", (LX + 0.3, LY + 0.5, 1.2))
    cam("8e", (LX + 0.2, LY - 3.4, 2.05), (LX + 0.3, LY + 0.6, 1.0), 32, keys_loc=[(1.0, (LX + 0.25, LY - 2.6, 1.95))], dof=(fk, 4.0), goyang=0.002)
    cam("8f", (4.4, 157.0, 2.05), (1.2, 155.9, 2.0), 50, goyang=0.0015)
