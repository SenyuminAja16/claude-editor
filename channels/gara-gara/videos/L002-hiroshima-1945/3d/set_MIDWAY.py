"""Set MIDWAY — Juni 1942 & sesudahnya.
MIDWAY-1942: 6a kapal induk Jepang terbakar, pengebom tukik AS menukik dari awan, bom kena geladak (kamera rendah dari laut)
             6b empat kolom asap hitam di cakrawala dari empat kapal induk (sore).
MIDWAY-maju: 6c armada AS berlayar melewati pulau karang, kapal pendarat menuju pantai berpalem (dari udara). Pulau di x≈6000.
Kapal induk utama di (0, 0), haluan +X.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK
import b747 as BJ
from suasana import kelapa
from set_PEARL import kapal_perang, pesawat_jp
from set_JAWA import _kapal_pendarat

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.35, hangat=0.03, hidup=0.3)
PX = 6000.0     # pulau karang 6c


def kapal_induk(nama, loc, L=90.0, rz=0.0, negara="jp", pesawat=6):
    """Kapal induk 1942 kartun: lambung abu, geladak terbang kayu lebar menjorok, pulau komando kecil di sisi kanan (jp: kiri),
    cerobong miring, bundar merah di haluan geladak (jp) / angka putih (as), beberapa pesawat parkir di buritan."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    abu = mat("cat_induk_" + negara, "#6e767c" if negara == "jp" else "#7c848a", rough=0.5, metal=0.25)
    B = L * 0.11; Hh = L * 0.09
    G(box(nama + "_lambung", (L * 0.86, B, Hh), (0, 0, Hh / 2 - 2.0), abu, parent=root, bevel=0.4), 0.03)
    hl = cyl(nama + "_haluan", B / 2 / math.cos(math.pi / 6), Hh, (L * 0.43, 0, Hh / 2 - 2.0), abu, seg=3, parent=root, bevel=0.2)
    hl.scale = (2.0, 1.0, 1.0); G(hl, 0.03)
    zd = Hh - 2.0 + 2.2
    for k in range(10):                                         # tiang penyangga geladak
        for sy in (-1, 1):
            box(f"{nama}_tiang{k}{sy}", (0.5, 0.5, 2.2), (-L * 0.42 + k * L * 0.093, sy * (B / 2 - 0.4), zd - 1.1), abu, parent=root, bevel=0)
    dek = mat_textured("geladak_terbang", "#a88e66", "#7a6648", "planks", 0.6)
    G(box(nama + "_geladak", (L, B * 1.55, 0.6), (0, 0, zd + 0.3), dek, parent=root, bevel=0.1), 0.02)
    putih = mat("garis_geladak", "#e8e4da", rough=0.6)
    box(nama + "_garis", (L * 0.9, 0.4, 0.05), (0, 0, zd + 0.62), putih, parent=root, bevel=0)
    if negara == "jp":
        cyl(nama + "_hinomaru", B * 0.35, 0.06, (L * 0.36, 0, zd + 0.62), mat("bundar_merah", "#c01e1e", rough=0.5), parent=root, seg=32)
        sx = -1
    else:
        sx = 1
    isl = empty(nama + "_pulau", (L * 0.08, sx * B * 0.62, zd + 0.6), root)
    G(box(nama + "_pulau_b", (L * 0.1, 2.6, 4.0), (0, 0, 2.0), abu, parent=isl, bevel=0.15), 0.02)
    G(box(nama + "_pulau_a", (L * 0.06, 2.4, 2.0), (0, 0, 5.0), abu, parent=isl, bevel=0.1), 0.02)
    for j in range(4):
        box(f"{nama}_pulau_j{j}", (0.7, 2.5, 0.4), (-L * 0.025 + j * 1.2, 0, 5.4), mat("kaca_anjungan", "#1e2428", rough=0.1), parent=isl, bevel=0)
    rod(nama + "_tiang_pulau", (0, 0, 6), (0, 0, 13), 0.12, mat("abu_gelap", "#4e555a", rough=0.5, metal=0.3), parent=isl)
    G(cyl(nama + "_cerobong", 1.3, 5, (-L * 0.03, sx * B * 0.75, zd + 1.0), abu, rot=(sx * 0.6, 0, 0), parent=root, seg=16), 0.02)
    pp = []
    for k in range(pesawat):
        p = pesawat_jp(f"{nama}_parkir{k}", s=1.0, negara=negara, torpedo=False)
        p["root"].parent = root; p["root"].location = (-L * 0.42 + (k // 2) * 12, (k % 2 - 0.5) * 9, zd + 1.3)
        pp.append(p)
    return dict(root=root, zd=zd, B=B, L=L)


def bangun():
    rr = random.Random(42)
    w = Z.langit_nishita("siang", kuat=1.4)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    per_shot(sky, "sun_elevation", {"6b": math.radians(9)}, bawaan=math.radians(55))
    per_shot(sky, "sun_rotation", {"6b": math.radians(250)}, bawaan=math.radians(150))
    sun = matahari("mentari", 4.2, "#fff4e4", (math.radians(35), 0, math.radians(-60)), sudut=0.02)
    per_shot(sun, "rotation_euler", {"6b": (math.radians(81), 0, math.radians(110))}, bawaan=(math.radians(35), 0, math.radians(-60)))
    per_shot(sun.data, "color", {"6b": (1.0, 0.62, 0.36)}, bawaan=(1.0, 0.96, 0.9))
    per_shot(sun.data, "energy", {"6b": 3.4}, bawaan=4.2)
    LT.laut("laut", pusat=(0, 0), spasial=80, ulang=10, resolusi=10, warna="#18485a", warna_jauh="#204a5e", tinggi=0.6, angin=8, z=0.0)
    # awan gugus (tempat pengebom muncul)
    aw = empty("awan_gumpal", (0, 0, 0)); m_aw = mat("awan_putih", "#f4f6fa", rough=1.0, spec=0.0)
    for k in range(26):                                        # gumpalan kumulus kartun (tempat pengebom muncul)
        c = Vector((-300 + rr.uniform(-160, 160), 140 + rr.uniform(-120, 120), 720 + rr.uniform(-40, 60)))
        for j in range(5):
            o = sphere(f"awan{k}_{j}", rr.uniform(30, 60), tuple(c + Vector((rr.uniform(-50, 50), rr.uniform(-40, 40), rr.uniform(-10, 25)))), m_aw,
                       scale=(1.3, 1.0, 0.7), seg=16, parent=aw)
            PK._lumpy(o, kuat=0.25, skala=0.6, seed=k * 5 + j)
    tampak_shot(aw, ["6a"])
    # ------------------------------------------------ 6a kapal induk utama terbakar + pengebom menukik
    a, b, _ = RANGE["6a"]; a2, b2, _ = RANGE["6b"]
    K = kapal_induk("akagi", (0, 0, 0), negara="jp")
    tampak_shot(K["root"], ["6a"])
    zd = K["zd"]
    f_bom = a + int((b - a) * 0.55)
    PK.api_sisa("api_awal", (-20, 0, zd + 1), a - 30, b + 10, n=12, skala=2.2, seed=2, lampu_kuat=9000)
    PK.asap_terus("asap_awal", (-20, 0, zd + 3), a - 120, b + 10, tiap=4, skala=3.2, seed=4, naik=18, lebar=6,
                  warna=("#1e1c1a", "#2e2a28", "#3a3632"), pijar=False, lembut=True, garis_asap=False)
    PK.ledakan("bom_geladak", (12, 1, zd + 1.5), f_bom, skala=2.0, seed=6, arah=(0, 0, 1), kaca=False, cincin=False, n_kaca=0, lampu_kuat=25000,
               warna_puing=("#a88e66", "#7a6648", "#6e767c", "#3a3a3a"))
    PK.api_sisa("api_bom", (12, 1, zd + 1), f_bom + 4, b + 10, n=12, skala=2.4, seed=8, lampu_kuat=9000)
    tukik = []
    for k in range(3):
        p = pesawat_jp(f"tukik{k}", s=1.0, negara="as", torpedo=False)
        p0 = Vector((-260 + k * 40, 120 + k * 25, 760 + k * 40)); p1 = Vector((10 + k * 6, 1 + k * 3, 110 + k * 20)); p2 = Vector((180 + k * 30, -40, 180))
        fa = a - 15 + k * 10; fb = f_bom - 8 + k * 10; fc = fb + 40
        kunci(p["root"], "location", [(fa, tuple(p0)), (fb, tuple(p1)), (fc, tuple(p2))])
        d1 = (p1 - p0).normalized(); d2 = (p2 - p1).normalized()
        kunci(p["root"], "rotation_euler", [(fa, (0, math.asin(-d1.z) * 1.0, math.atan2(d1.y, d1.x))), (fb, (0, math.asin(-d1.z), math.atan2(d1.y, d1.x))),
                                             (fc, (0, math.asin(-d2.z), math.atan2(d2.y, d2.x)))])
        tukik.append(p); tampak_shot(p["root"], ["6a"])
    # kapal pengawal Jepang di sekitar
    for k, (x, y) in enumerate(((-220, 140), (260, 200), (-120, -260))):
        kapal_perang(f"pengawal{k}", (x, y, 0), L=60, rz=rr.uniform(-0.4, 0.4))
    # ------------------------------------------------ 6b empat kolom asap hitam di cakrawala
    for k, (x, y) in enumerate(((-900, 2600), (-250, 3100), (500, 2800), (1150, 3300))):
        kapal_induk(f"induk_jauh{k}", (x, y, 0), negara="jp", pesawat=0, rz=rr.uniform(-0.5, 0.5))
        PK.asap_terus(f"kolom{k}", (x, y, 20), a2 - 100, b2 + 10, tiap=2, skala=38 + k * 4, seed=k + 40, naik=20, lebar=0.8,
                      warna=("#1e1c1a", "#2e2a28", "#3a3632"), pijar=False, lembut=True, garis_asap=False)
        PK.api_sisa(f"api_jauh{k}", (x, y, 10), a2 - 10, b2 + 10, n=6, skala=4, seed=k + 30, lampu_kuat=0)
    # ------------------------------------------------ 6c armada AS melewati pulau karang
    a3, b3, _ = RANGE["6c"]
    pasir = Z.mat_foto("pasir_karang", "Ground054", 0.3, tint="#e8dcc0", tint_kuat=0.75)
    G(cyl("pulau_karang", 330, 6, (PX, 420, -2.5), pasir, r2=310, seg=64, bevel=0), 0.0)
    G(sphere("pulau_hijau", 1.0, (PX, 420, 2.0), mat_textured("hutan_pulau", "#3e7a34", "#2a5a26", "cloth", 0.05), scale=(270, 250, 22), seg=40), 0.0)
    m_pohon = [mat(f"pohon_pulau{i}", c, rough=0.85) for i, c in enumerate(("#2e6a2a", "#3a7a30", "#24581f"))]
    for k in range(220):
        an = rr.uniform(0, 6.28); r = 260 * math.sqrt(rr.random())
        x, y = PX + r * math.cos(an), 420 + r * math.sin(an)
        z = 2.0 + 22 * math.sqrt(max(0.0, 1 - (r / 265) ** 2))
        G(sphere(f"pohon_p{k}", rr.uniform(9, 16), (x, y, z), m_pohon[k % 3], scale=(1, 1, 0.75), seg=10), 0.004)
    terumbu = mat("terumbu", "#5ec4c0", rough=0.2, spec=0.6)
    G(cyl("laguna", 440, 0.2, (PX, 420, -0.3), terumbu, seg=64, bevel=0), 0.0)
    for k in range(140):
        an = rr.uniform(0, 6.28); r = rr.uniform(272, 312)
        kelapa(f"palem{k}", (PX + r * math.cos(an), 420 + r * math.sin(an), 0.5), tinggi=rr.uniform(9, 14), condong=0.25, arah=an)
    for k in range(7):
        kp = kapal_perang(f"armada{k}", (PX - 600 + (k % 4) * 120, -200 - (k // 4) * 120, 0), L=80, rz=0.15)
        x0 = PX - 600 + (k % 4) * 120
        kunci(kp["root"], "location", [(a3, (x0, -200 - (k // 4) * 120, 0)), (b3, (x0 + 60, -191 - (k // 4) * 120, 0))], "LINEAR")
    kapal_induk("induk_as", (PX - 450, -420, 0), negara="as", pesawat=8, rz=0.15)
    for k in range(10):
        lp = _kapal_pendarat(f"pendarat{k}", (0, 0, 0), rz=math.pi / 2 + rr.uniform(-0.1, 0.1))
        x0, y0 = PX - 160 + k * 32, -120 + rr.uniform(-15, 15)
        kunci(lp, "location", [(a3, (x0, y0, 0)), (b3, (x0 + rr.uniform(-3, 3), y0 + 40, 0))], "LINEAR")
    # kamera
    cam("6a", (-80, -70, 4), (-40, 40, 420), 28, keys_tgt=[(0.4, (-20, 30, 220)), (0.62, (5, 0, 30)), (1.0, (10, 0, 14))], goyang=0.004)
    cam("6b", (0, 400, 8), (130, 2900, 330), 30, keys_loc=[(1.0, (60, 400, 6))], goyang=0.002)
    cam("6c", (PX - 480, -420, 80), (PX - 40, 180, 0), 24, keys_loc=[(1.0, (PX - 430, -410, 78))], keys_tgt=[(1.0, (PX, 190, 0))], goyang=0.002)
