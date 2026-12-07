"""Set HIRO — Hiroshima 1945 (dipakai babak 2–4). Babak 2: 9h udara kota utuh · 9i jalan bertrem · 12i gang berkabut (perumpamaan tukang pos).
Kota: delta Ota — batang sungai dari utara (y+) bercabang ke teluk di selatan (y < −2600). Satuan meter, pusat kota sekitar (0, 0).
Blok rumah = mesh bersama (instans murah) di grid 46 m; dikosongkan di sungai, jalan 9i, dan halaman kastel.
Landmark: Gedung Promosi Industri berkubah di tepi sungai dekat jembatan T (Aioi) — dipakai lagi di babak 3–4.
JALAN 9i di (SX…SX+260, SY), sumbu X; trem lewat dari −X ke +X. GANG 12i terpisah di GX (dunia berkabut sendiri).
Tidak menggambarkan korban; babak 3–4 menambah keadaan kota sesudahnya di set ini.
"""
import math, random
import bpy, bmesh
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import pustaka as PK
from suasana import tiang_listrik, kabel, kabut

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.38, hangat=0.05, hidup=0.26)

# --- peta sungai (garis tengah, lebar) ---
SUNGAI = [
    ("batang", [(-260, 3200), (-160, 2000), (0, 1100)], 130),
    ("ota_barat", [(0, 1100), (-700, 760), (-1250, -300), (-1450, -2800)], 120),
    ("tenma", [(-450, 880), (-700, 0), (-820, -2800)], 80),
    ("honkawa", [(0, 1100), (-150, 300), (-300, -800), (-360, -2800)], 95),
    ("motoyasu", [(-150, 300), (60, -500), (160, -2800)], 85),
    ("kyobashi", [(0, 1100), (500, 500), (700, -400), (900, -2800)], 90),
    ("enko", [(320, 1400), (1300, 760), (1600, -400), (1720, -2800)], 85),
]
AIOI = (-150, 300)                                   # jembatan T
KUBAH = (-60, 345)                                   # gedung berkubah, tepi timur sungai dekat jembatan T
KASTEL = (260, 900)
SX, SY = 180.0, -200.0                               # jalan 9i
GX, GY = 9000.0, 0.0                                 # gang 12i


def _seg_jarak(p, a, b):
    p, a, b = Vector((*p, 0)), Vector((*a, 0)), Vector((*b, 0))
    ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / ab.length_squared))
    return (a + ab * t - p).length


def jarak_sungai(p):
    return min(_seg_jarak(p, a, b) - w / 2 for _, pts, w in SUNGAI for a, b in zip(pts, pts[1:]))


def _mesh(nama, kotak, prisma, mats):
    """kotak: [(cx,cy,cz, sx,sy,sz, mi)] · prisma (atap pelana di sumbu X): [(cx,cy,z0, sx,sy,tinggi, mi)]"""
    bm = bmesh.new()
    def tambah(vs, fs, mi):
        vv = [bm.verts.new(v) for v in vs]
        for f in fs:
            fc = bm.faces.new([vv[i] for i in f]); fc.material_index = mi; fc.smooth = False
    for cx, cy, cz, sx, sy, sz, mi in kotak:
        x0, x1, y0, y1, z0, z1 = cx - sx / 2, cx + sx / 2, cy - sy / 2, cy + sy / 2, cz - sz / 2, cz + sz / 2
        tambah([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)],
               [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], mi)
    for cx, cy, z0, sx, sy, h, mi in prisma:
        x0, x1, y0, y1 = cx - sx / 2, cx + sx / 2, cy - sy / 2, cy + sy / 2
        tambah([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0), (x0, cy, z0 + h), (x1, cy, z0 + h)],
               [(0, 1, 5, 4), (2, 3, 4, 5), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)], mi)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    return me


def _blok(nama, rr, mats, besar=False):
    """Satu blok kota 40×40 m: dua baris rumah kayu beratap genteng (kadang gudang/sekolah beton)."""
    K, P = [], []
    if besar:
        K.append((0, 0, 5, 30, 18, 10, 3)); K.append((0, 0, 10.4, 31, 19, 0.8, 4))
        return _mesh(nama, K, P, mats)
    for row in (-1, 1):
        x = -19.0
        while x < 17:
            w = rr.uniform(6.0, 9.5); d = rr.uniform(7, 11); h = rr.choice((3.0, 3.0, 5.6))
            cx = x + w / 2; cy = row * (20 - d / 2 - rr.uniform(0.5, 2.5))
            K.append((cx, cy, h / 2, w - 0.4, d, h, rr.choice((0, 0, 1))))
            P.append((cx, cy, h, w + 0.4, d + 1.0, d * 0.32, 2))
            x += w + rr.uniform(0.2, 1.2)
    for k in range(rr.randint(0, 2)):                          # gudang kecil/rumah di halaman tengah
        cx, cy = rr.uniform(-12, 12), rr.uniform(-4, 4)
        K.append((cx, cy, 1.4, 5, 4, 2.8, 0)); P.append((cx, cy, 2.8, 5.6, 4.8, 1.3, 2))
    return _mesh(nama, K, P, mats)


def _instans(nama, me, loc, rz=0.0, s=(1, 1, 1), koleksi=None):
    o = bpy.data.objects.new(nama, me); o.location = loc; o.rotation_euler = (0, 0, rz); o.scale = s
    (koleksi or bpy.context.scene.collection).objects.link(o)
    return o


def trem(nama, loc, rz=0.0):
    """Trem kota 1940-an: badan dua warna, jendela berderet, tiang troli, papan tujuan. Depan = +X lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    hijau = mat("trem_hijau", "#3e6a52", rough=0.45); krem = mat("trem_krem", "#e6dcc2", rough=0.5); gelap = mat("trem_gelap", "#1e2224", rough=0.4, metal=0.3)
    kaca = mat("trem_kaca", "#2a3438", rough=0.08)
    G(box(nama + "_bawah", (11.0, 2.3, 1.2), (0, 0, 1.0), hijau, parent=root, bevel=0.08), 0.02)
    G(box(nama + "_atas", (11.0, 2.3, 1.1), (0, 0, 2.15), krem, parent=root, bevel=0.06), 0.02)
    G(box(nama + "_atap", (11.2, 2.4, 0.3), (0, 0, 2.85), mat("trem_atap", "#5a5650", rough=0.6), parent=root, bevel=0.12), 0.02)
    for sy in (-1, 1):
        for k in range(8):
            box(f"{nama}_jendela{sy}{k}", (0.95, 0.05, 0.75), (-4.4 + k * 1.25, sy * 1.16, 2.15), kaca, parent=root, bevel=0.02)
    box(nama + "_kaca_depan", (0.05, 1.7, 0.8), (5.51, 0, 2.15), kaca, parent=root, bevel=0.02)
    bidang(nama + "_tujuan", 1.2, 0.33, (5.62, 0, 2.75), mat_gambar("trem_tujuan.png", tekstur("trem_tujuan.png"), emit=0.2), rot=(0, 0, math.pi / 2), parent=root)
    G(box(nama + "_bogie", (9.0, 1.6, 0.4), (0, 0, 0.3), gelap, parent=root, bevel=0.05), 0.01)
    for x in (-3.6, -2.6, 2.6, 3.6):
        for sy in (-1, 1):
            cyl(f"{nama}_roda{x}{sy}", 0.33, 0.1, (x, sy * 0.72, 0.33), gelap, rot=(math.pi / 2, 0, 0), parent=root, seg=16)
    rod(nama + "_troli", (-2.5, 0, 3.0), (1.6, 0, 5.4), 0.035, gelap, parent=root, seg=6)
    cyl(nama + "_lampu", 0.16, 0.1, (5.56, 0, 1.4), mat("lampu_trem", "#fff2d0", emit="#fff2d0", strength=2.0), rot=(0, math.pi / 2, 0), parent=root, seg=16)
    return root


def sepeda(nama, loc, rotz=0.0, parent=None):
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    hit = mat("ban", "#1e1e20", rough=0.7); rk = mat("rangka_sepeda", "#2a2a30", rough=0.4, metal=0.4)
    for x in (-0.5, 0.5): G(torus(nama + "_roda", 0.3, 0.02, (x, 0, 0.32), hit, rot=(math.pi / 2, 0, 0), parent=root), 0.006)
    for a, b in (((-0.5, 0, 0.32), (-0.15, 0, 0.75)), ((-0.15, 0, 0.75), (0.35, 0, 0.75)), ((0.35, 0, 0.75), (0.5, 0, 0.32)), ((-0.15, 0, 0.75), (0.0, 0, 0.32)),
                 ((0.0, 0, 0.32), (-0.5, 0, 0.32)), ((0.35, 0, 0.75), (0.32, 0, 0.98)), ((-0.15, 0, 0.75), (-0.18, 0, 0.9))):
        G(rod(nama + "_rangka", a, b, 0.016, rk, parent=root), 0.005)
    G(rod(nama + "_setang", (0.32, -0.22, 0.98), (0.32, 0.22, 0.98), 0.014, hit, parent=root), 0.005)
    G(box(nama + "_sadel", (0.2, 0.1, 0.04), (-0.19, 0, 0.92), hit, parent=root, bevel=0.01), 0.005)
    return root


def gedung_kubah(nama, loc, rz=0.0):
    """Gedung Promosi Industri Prefektur (1915): badan bata-plester 3 lantai bersayap, menara tangga dengan kubah tembaga hijau berbentuk telur."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    pl = mat_textured("kubah_plester", "#d8ccb0", "#bcae90", "cloth", 0.3, rough=0.85)
    bt = mat_textured("kubah_bata", "#9a6a4a", "#7a4e36", "planks", 0.6, rough=0.9)
    hijau = mat("kubah_tembaga", "#5e9a84", rough=0.5, metal=0.4); kaca = mat("kubah_kaca", "#2a3236", rough=0.1)
    G(box(nama + "_sayap", (38, 14, 11), (0, 0, 5.5), pl, parent=root, bevel=0.2), 0.04)
    G(box(nama + "_sayap_atap", (38.6, 14.6, 0.6), (0, 0, 11.2), mat("kubah_atap", "#5a5a5e", rough=0.7), parent=root, bevel=0.1), 0.02)
    G(box(nama + "_dasar", (38.4, 14.4, 1.4), (0, 0, 0.7), bt, parent=root, bevel=0.05), 0.02)
    for k in range(11):
        for lv in (3.0, 6.4, 9.4):
            for sy in (-1, 1):
                box(f"{nama}_jdl{k}{lv}{sy}", (1.4, 0.1, 1.8), (-16 + k * 3.2, sy * 7.02, lv), kaca, parent=root, bevel=0.02)
    G(cyl(nama + "_menara", 6.2, 16, (0, -2, 8), pl, parent=root, seg=8, bevel=0.1), 0.03)
    for k in range(8):
        a = k / 8 * 2 * math.pi + math.pi / 8
        box(f"{nama}_jm{k}", (1.2, 0.1, 2.2), (5.7 * math.cos(a), -2 + 5.7 * math.sin(a), 13.0), kaca, rot=(0, 0, a + math.pi / 2), parent=root, bevel=0.02)
    G(cyl(nama + "_leher", 5.6, 1.4, (0, -2, 16.7), mat("kubah_list", "#c8bca0", rough=0.8), parent=root, seg=24), 0.02)
    d = sphere(nama + "_kubah", 5.2, (0, -2, 17.4), hijau, scale=(1, 1, 1.25), parent=root, seg=32); G(d, 0.02)
    G(cyl(nama + "_puncak", 0.5, 1.6, (0, -2, 24.2), hijau, parent=root, seg=12), 0.01)
    return root


def kastel(nama, loc):
    """Kastel kayu 5 tingkat di atas alas batu, parit persegi."""
    root = empty(nama, loc)
    batu = mat_textured("kastel_batu", "#8a8478", "#6a645a", "planks", 0.3, rough=0.9); putih = mat("kastel_putih", "#e8e4d8", rough=0.8)
    kayu = mat("kastel_kayu", "#2e2a26", rough=0.7); atap = mat("kastel_atap", "#4a5058", rough=0.6)
    box(nama + "_parit", (300, 300, 0.4), (0, 0, 0.05), mat("parit_air", "#3a5a5a", rough=0.08, spec=0.6), parent=root, bevel=0)
    box(nama + "_halaman", (240, 240, 1.2), (0, 0, 0.6), mat("halaman_kastel", "#6a7a4a", rough=0.95), parent=root, bevel=0.5)
    G(box(nama + "_alas", (34, 30, 12), (0, 0, 6.6), batu, parent=root, bevel=1.0), 0.03)
    z = 12.6
    for k, (w, d, h) in enumerate(((28, 24, 6), (23, 20, 5.5), (18, 16, 5), (14, 12, 4.6), (10, 9, 4.6))):
        G(box(f"{nama}_lt{k}", (w, d, h), (0, 0, z + h / 2), kayu if k % 2 else putih, parent=root, bevel=0.2), 0.02)
        G(box(f"{nama}_atp{k}", (w + 3.2, d + 3.2, 0.7), (0, 0, z + h + 0.2), atap, parent=root, bevel=0.3), 0.02)
        z += h + 0.6
    G(box(nama + "_puncak", (12, 3, 3.5), (0, 0, z + 1.5), atap, rot=(0.0, 0, 0), parent=root, bevel=0.6), 0.02)
    return root


def bangun():
    rr = random.Random(1945)
    w = Z.langit_nishita("siang", kuat=1.1)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY"); bg = w.node_tree.nodes["Background"]
    per_shot(sky, "sun_elevation", {"12i": math.radians(14)}, bawaan=math.radians(52))
    per_shot(bg.inputs["Strength"], "default_value", {"12i": 1.4}, 1.1)
    sun = matahari("mentari", 4.0, "#fff2dc", (math.radians(38), 0, math.radians(-30)), sudut=0.03)
    per_shot(sun.data, "energy", {"12i": 0.6}, bawaan=4.0)
    per_shot(sun.data, "color", {"12i": lin("#d8dce4")}, bawaan=lin("#fff2dc"))
    # ------------------------------------------------ tanah, teluk, gunung
    Z.tanah("tanah_kota", (7000, 6400), loc=(0, 300, 0), aid="Ground054", tint="#8a7c64", kuat=0.75, skala=0.05)
    box("teluk", (30000, 20000, 0.2), (0, -2800 - 10000, 0.02), mat("teluk_air", "#2e5a6a", rough=0.08, spec=0.6), bevel=0)
    gunung_m = mat_textured("gunung_hijau", "#4a6a3e", "#2e4a2a", "cloth", 0.004, rough=0.95)
    for k in range(60):
        a = math.radians(rr.uniform(-25, 205)); d = rr.uniform(3000, 6000)
        x, y = d * math.cos(a), 300 + d * math.sin(a)
        if y < -1200: x = math.copysign(max(abs(x), 3800), x)               # bukit selatan hanya di tepi barat/timur, bukan di atas kota
        o = sphere(f"gunung{k}", rr.uniform(700, 1300), (x, y, -200), gunung_m, scale=(1.4, 1.0, rr.uniform(0.35, 0.6)), seg=24)
        PK._lumpy(o, kuat=0.12, skala=0.5, seed=k)
    for k, (x, y, r, h) in enumerate(((1400, -5600, 900, 0.75), (-2600, -4800, 1300, 0.3), (3600, -4200, 1600, 0.28))):
        o = sphere(f"pulau{k}", r, (x, y, -r * 0.2), gunung_m, scale=(1, 1, h), seg=24); PK._lumpy(o, kuat=0.1, skala=0.5, seed=60 + k)
    # asap kota lain di cakrawala jauh (9h)
    a9h_, b9h_, _ = RANGE["9h"]
    for c, (x, y, sk) in enumerate(((7800, 7600, 70), (-6500, 8800, 60), (2600, 10500, 80))):
        obs = PK.asap_terus(f"asap_kota_lain{c}", (x, y, 30), a9h_ - 140, b9h_ + 10, tiap=2, skala=sk, seed=70 + c, naik=26, lebar=0.9,
                            warna=("#3a3532", "#4a4540", "#5a544e"), pijar=False, lembut=True, garis_asap=False)
        for o in obs or []:
            tampak_shot(o, ["9h"])
    # ------------------------------------------------ sungai & jembatan
    air = mat("sungai_hiro", "#2e4c50", rough=0.4, spec=0.2); tepi = mat("tanggul_hiro", "#5e6a44", rough=0.95)
    jem_m = mat("jembatan_hiro", "#5a5048", rough=0.8)
    for nm, pts, wd in SUNGAI:
        for i, (a, b) in enumerate(zip(pts, pts[1:])):
            A, B = Vector((*a, 0)), Vector((*b, 0)); d = B - A; L_ = d.length; rz = math.atan2(d.y, d.x); c = (A + B) / 2
            box(f"tepi_{nm}{i}", (L_ + wd, wd + 8, 0.4), (c.x, c.y, -0.12), tepi, rot=(0, 0, rz), bevel=0)
            box(f"air_{nm}{i}", (L_ + wd * 0.9, wd, 0.4), (c.x, c.y, 0.35), air, rot=(0, 0, rz), bevel=0)
            nj = max(1, int(L_ / 520))
            for j in range(nj):
                t = (j + 0.5) / nj; p = A + d * t
                if p.y < -2700: continue
                G(box(f"jembatan_{nm}{i}{j}", (wd + 22, 12, 1.2), (p.x, p.y, 2.2), jem_m, rot=(0, 0, rz + math.pi / 2), bevel=0.2), 0.03)
    # jembatan T (Aioi): bentang menyeberangi honkawa + cabang ke tengah
    G(box("aioi_bentang", (240, 14, 1.4), (AIOI[0] - 10, AIOI[1] + 10, 2.4), jem_m, rot=(0, 0, 0.12), bevel=0.2), 0.03)
    G(box("aioi_cabang", (14, 70, 1.4), (AIOI[0] + 10, AIOI[1] - 30, 2.4), jem_m, rot=(0, 0, 0.12), bevel=0.2), 0.03)
    # ------------------------------------------------ blok kota (instans)
    kayu = Z.mat_foto("kayu_hiro", "Planks037A", 0.6, tint="#6a5038", tint_kuat=0.6, kotor=0.35)
    plester = mat_textured("plester_hiro", "#d8cdb4", "#c2b494", "cloth", 0.5, rough=0.9)
    atap = Z.mat_foto("kawara_hiro", "RoofingTiles006", 1.2, tint="#3e444c", tint_kuat=0.97, kotor=0.2)
    beton = mat_textured("beton_hiro", "#b8b4aa", "#9a968c", "cloth", 0.3, rough=0.9); atap_dt = mat("atap_datar_hiro", "#6a6a66", rough=0.8)
    mats = [mat("dinding_jauh_kayu", "#5a4634", rough=0.85), mat("dinding_jauh_plester", "#c8bca2", rough=0.9), mat("kawara_jauh", "#3a4048", rough=0.55, spec=0.35), beton, atap_dt]
    BLOK = [_blok(f"blok{k}", rr, mats) for k in range(8)] + [_blok("blok_besar", rr, mats, besar=True)]
    kol = bpy.data.collections.new("kota_blok"); bpy.context.scene.collection.children.link(kol)
    pohon_me = sphere("pohon_dasar", 4.0, (0, 0, -500), mat("pohon_hiro", "#3e5a30", rough=0.95), seg=10).data
    gr = 0.06; cg, sg = math.cos(gr), math.sin(gr); n = 0
    for i in range(-52, 53):
        for j in range(-58, 66):
            u, v = i * 46.0, j * 46.0
            x, y = u * cg - v * sg, u * sg + v * cg
            if y < -2700 or math.hypot(x * 0.8, (y - 300) * 0.75) > 2700: continue
            if jarak_sungai((x, y)) < 34: continue
            if abs(x - KASTEL[0]) < 170 and abs(y - KASTEL[1]) < 170: continue
            if math.hypot(x - KUBAH[0], y - KUBAH[1]) < 40: continue
            if SX - 40 < x < SX + 300 and abs(y - SY) < 50: continue
            me = BLOK[8] if rr.random() < 0.04 else BLOK[rr.randrange(8)]
            _instans(f"blk{n}", me, (x, y, 0), rr.choice((0, math.pi)) + gr, koleksi=kol); n += 1
            if rr.random() < 0.25:
                s = rr.uniform(0.6, 1.3)
                _instans(f"phn{n}", pohon_me, (x + rr.uniform(-22, 22), y + rr.choice((-22, 22)), 3.0 * s), 0, (s, s, s * 0.9), koleksi=kol)
    print("HIRO blok:", n)
    gedung_kubah("gedung_kubah", (KUBAH[0], KUBAH[1], 0), rz=0.12)
    kastel("kastel", (KASTEL[0], KASTEL[1], 0))
    # ------------------------------------------------ JALAN 9i (detail)
    a9i, b9i, _ = RANGE["9i"]
    box("jalan_9i", (360, 14, 0.06), (SX + 130, SY, 0.03), Z.mat_foto("jalan_tanah", "Ground054", 0.3, tint="#9a8c70", tint_kuat=0.6, kotor=0.3), bevel=0)
    rel_m = mat("rel_trem", "#6a6660", metal=0.7, rough=0.35)
    for sy in (-0.72, 0.72):
        box(f"rel{sy}", (360, 0.08, 0.06), (SX + 130, SY + sy, 0.07), rel_m, bevel=0)
    rod("kawat_trem", (SX - 50, SY, 5.5), (SX + 310, SY, 5.5), 0.012, mat("kawat", "#1a1a1a"))
    shp = [mat_gambar(f"papan_toko_{k}.png", tekstur(f"papan_toko_{k}.png"), rough=0.7) for k in range(4)]
    noren = [mat_textured(f"noren{k}", c, c2, "cloth", 6, rough=0.9) for k, (c, c2) in enumerate((("#2a3a5a", "#1e2c48"), ("#6a2a24", "#4a1c18"), ("#d8d0bc", "#c0b8a2")))]
    for side in (-1, 1):
        x = SX - 40.0; k = 0
        while x < SX + 290:
            wdt = rr.uniform(6, 8.5); d = 9.0; h = 3.1 if rr.random() < 0.5 else 5.7
            cx, cy = x + wdt / 2, SY + side * (7 + d / 2)
            nm = f"toko{side}_{k}"
            root = empty(nm, (cx, cy, 0)); root.rotation_euler = (0, 0, 0 if side < 0 else math.pi)
            box(nm + "_badan", (wdt - 0.3, d, h), (0, 0, h / 2), kayu if rr.random() < 0.7 else plester, parent=root, bevel=0.03)
            tr = 0.45
            for sy in (-1, 1):
                box(f"{nm}_atap{sy}", (wdt + 0.6, (d / 2) / math.cos(tr) + 0.5, 0.14), (0, sy * d / 4, h + d / 4 * math.tan(tr)), atap, rot=(sy * -tr, 0, 0), parent=root, bevel=0.02)
            box(nm + "_emper", (wdt + 0.2, 1.4, 0.1), (0, d / 2 + 0.6, 2.7), atap, rot=(-0.28, 0, 0), parent=root, bevel=0.02)
            box(nm + "_dalam", (wdt - 1.2, 0.1, 2.2), (0, d / 2 + 0.01, 1.1), mat("toko_dalam", "#1c1814", rough=0.9), parent=root, bevel=0)
            if rr.random() < 0.6:
                bidang(nm + "_noren", wdt - 1.6, 0.7, (0, d / 2 + 0.08, 2.15), rr.choice(noren), rot=(0, 0, math.pi), parent=root)
            if rr.random() < 0.55:
                bidang(nm + "_papan", 0.5, 1.5, (wdt / 2 - 0.5, d / 2 + 0.2, 3.6 if h > 4 else 2.0), rr.choice(shp), rot=(0, 0, math.pi), parent=root)
            if rr.random() < 0.5:
                for j in range(rr.randint(2, 4)):
                    G(box(f"{nm}_peti{j}", (0.6, 0.45, 0.35), (rr.uniform(-wdt / 2 + 0.8, wdt / 2 - 0.8), d / 2 + 0.6, 0.18 + 0.36 * (j % 2)),
                          mat_textured("kayu_peti", "#a8845a", "#7a5e3e", "planks", 1.2), parent=root, bevel=0.02), 0.002)
            x += wdt + rr.uniform(0.1, 0.5); k += 1
    mt = mat("kayu_tiang", "#4a3a2a")
    for k in range(14):
        tiang_listrik(f"tiang_hiro{k}", (SX - 40 + k * 24, SY - 6.2, 0), mt, tinggi=8)
    for k in range(13):
        kabel(f"kabel_hiro{k}", Vector((SX - 40 + k * 24, SY - 6.2, 7.6)), Vector((SX - 16 + k * 24, SY - 6.2, 7.6)), kendur=0.5, m=mat("kabel_hitam", "#111111"))
    TR = trem("trem", (SX - 60, SY, 0.08))
    kunci(TR, "location", [(a9i - 20, (SX - 60, SY, 0.08)), (b9i + 10, (SX + 120, SY, 0.08))], interp="LINEAR")
    # warga: pedagang, ibu berbelanja, pelajar, sepeda
    baju = ("#e8e4d8", "#5a5a4a", "#3a3a3e", "#7a6a52", "#4a5a6a")
    monpe = mat_textured("monpe", "#3a4050", "#2a3040", "cloth", 12)
    for k in range(9):
        x0 = SX + rr.uniform(20, 120); sy = rr.choice((-1, 1)); y0 = SY + sy * rr.uniform(4.2, 6.0)
        P = T(f"Warga9i_{k}", (x0, y0, 0), 0.0, kulit="#d6ae86", baju=rr.choice(baju), celana=rr.choice(("#3a4050", "#5a5246", "#2a2a2e")),
              rambut="#1a1410", topi="straw" if rr.random() < 0.2 else None)
        PK.rute(P, a9i - 30 + rr.randint(0, 20), [(x0, y0, 0), (x0 + rr.choice((-1, 1)) * rr.uniform(8, 14), y0, 0)], kec=rr.uniform(0.8, 1.2))
    for k, (x, sy) in enumerate(((SX + 40, -1), (SX + 66, 1), (SX + 92, -1))):     # pedagang duduk di depan toko
        P = T(f"Pedagang{k}", (x, SY + sy * 6.6, 0.3), math.pi / 2 * (1 - sy), kulit="#c89a70", baju="#7a6a52", celana="#4a4236", rambut="#2a2420")
        pose(P, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
             shR=(-0.8, 0.1, 0), elR=1.2, shL=(-0.8, -0.1, 0), elL=1.2)
        box(f"bangku_pd{k}", (0.6, 0.4, 0.42), (x, SY + sy * 6.75, 0.21), mat_textured("kayu_peti", "#a8845a", "#7a5e3e", "planks", 1.2), bevel=0.02)
        for j in range(3):
            G(cyl(f"keranjang_pd{k}{j}", 0.25, 0.22, (x + 0.7 + j * 0.55, SY + sy * 5.9, 0.11), mat("anyaman", "#b89a62", rough=0.9), seg=16), 0.002)
            sphere(f"isi_pd{k}{j}", 0.2, (x + 0.7 + j * 0.55, SY + sy * 5.9, 0.24), mat(f"sayur{j}", ("#6a8a3a", "#c86a2a", "#d8c890")[j], rough=0.8), scale=(1, 1, 0.5), seg=10)
    for k in range(3):
        sp = sepeda(f"sepeda9i{k}", (SX + 30 + k * 30, SY + 3.2 * (1 if k % 2 else -1), 0), rotz=0 if k % 2 else math.pi)
        if k == 1:
            kunci(sp, "location", [(a9i, (SX + 20, SY + 3.2, 0)), (b9i, (SX + 70, SY + 3.2, 0))], interp="LINEAR")
            R_ = T("Pesepeda9i", (-0.15, 0, 0.55), -math.pi / 2, parent=sp, kulit="#d0a880", baju="#e8e4d8", celana="#3a3a3e", rambut="#1a1410", topi="straw")
            pose(R_, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.3, 0, 0), hipR=(-1.0, 0, 0), knL=1.4, knR=1.0, shR=(-1.1, 0.1, 0), elR=0.4, shL=(-1.1, -0.1, 0), elL=0.4)
    # ------------------------------------------------ GANG 12i (perumpamaan tukang pos, berkabut)
    a12i, b12i, _ = RANGE["12i"]
    g = empty("gang", (GX, GY, 0))
    Z.tanah("tanah_gang", (80, 80), loc=(GX, GY, 0), aid="Ground054", tint="#8a7c64", kuat=0.7, skala=0.4)
    for side in (-1, 1):
        y = -30.0; k = 0
        while y < 22:
            d = rr.uniform(5.5, 7.5); wdt = 7.0; h = 3.0 if rr.random() < 0.6 else 5.4
            cx, cy = GX + side * (1.6 + wdt / 2), GY + y + d / 2
            nm = f"rgang{side}_{k}"
            root = empty(nm, (cx, cy, 0)); root.rotation_euler = (0, 0, math.pi / 2 * (1 if side < 0 else -1))
            box(nm + "_badan", (d - 0.2, wdt, h), (0, 0, h / 2), kayu, parent=root, bevel=0.03)
            tr = 0.45
            for sy in (-1, 1):
                box(f"{nm}_atap{sy}", (d + 0.5, (wdt / 2) / math.cos(tr) + 0.5, 0.14), (0, sy * wdt / 4, h + wdt / 4 * math.tan(tr)), atap, rot=(sy * -tr, 0, 0), parent=root, bevel=0.02)
            box(nm + "_pintu", (1.6, 0.08, 2.0), (0, -wdt / 2 - 0.02, 1.0), mat("pintu_geser", "#9a8c70", rough=0.8), parent=root, bevel=0.01)
            y += d + rr.uniform(0.1, 0.4); k += 1
    for k in range(6):                                              # pagar bambu & pot tanaman di gang
        G(cyl(f"pot_gang{k}", 0.22, 0.3, (GX + rr.choice((-1.35, 1.35)), GY + -24 + k * 8, 0.15), mat("pot_tanah", "#8a5a3a", rough=0.9), seg=14), 0.002)
        sphere(f"daun_gang{k}", 0.3, (GX + rr.choice((-1.35, 1.35)), GY + -24 + k * 8, 0.5), mat("pohon_hiro", "#3e5a30", rough=0.95), seg=10)
    # papan nomor "12" di dinding kiri dekat kamera
    pn = bidang("papan_nomor", 0.3, 0.4, (GX - 1.58, GY + 6.2, 1.75), mat_gambar("papan_nomor.png", tekstur("papan_nomor.png"), rough=0.6), rot=(0, 0, -math.pi / 2))
    # tukang pos bersepeda datang dari ujung gang, berhenti di depan papan, menoleh
    sp = sepeda("sepeda_pos", (GX + 0.3, GY - 26, 0), rotz=math.pi / 2)
    f_henti = a12i + int((b12i - a12i) * 0.45)
    kunci(sp, "location", [(a12i, (GX + 0.3, GY - 26, 0)), (f_henti, (GX + 0.3, GY + 4.6, 0)), (b12i, (GX + 0.3, GY + 4.6, 0))])
    pos = T("TukangPos", (-0.15, 0, 0.55), -math.pi / 2, parent=sp, kulit="#d0a880", baju="#2a3448", celana="#2a3448", rambut="#1a1410",
            topi="captain", warna_topi="#2a3448")
    pose(pos, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.3, 0, 0), hipR=(-1.0, 0, 0), knL=1.4, knR=1.0, shR=(-1.1, 0.1, 0), elR=0.4, shL=(-1.1, -0.1, 0), elL=0.4)
    for j, f in enumerate(range(a12i, f_henti, 10)):                # kayuh
        s_ = 1 if j % 2 else -1
        pose(pos, f, dur=9, overshoot=0, hipL=(-1.15 - 0.2 * s_, 0, 0), hipR=(-1.15 + 0.2 * s_, 0, 0), knL=1.2 + 0.25 * s_, knR=1.2 - 0.25 * s_)
    pose(pos, f_henti + 4, dur=10, overshoot=0, shR=(-1.6, 0.2, 0), elR=0.6)          # angkat amplop
    lihat(pos, f_henti + 6, yaw=0.9, pitch=0.1, dur=10)
    box("tas_pos", (0.32, 0.12, 0.26), (0.0, 0.2, 0.25), mat("kulit_tas", "#6a4a2a", rough=0.7), parent=pos["spine"], bevel=0.02)
    bidang("amplop", 0.2, 0.13, (0.0, 0, -0.3), mat("amplop_putih", "#efe8d6", rough=0.9), rot=(0, 0, 0), parent=pos["elR"])
    kb = kabut("kabut_gang", (14, 70, 9), (GX, GY - 6, 4.5), kepadatan=0.25, warna="#dfe4ea", anis=0.2)
    vn = kb.data.materials[0].node_tree.nodes["Principled Volume"]; vp = vn.inputs["Density"]
    vn.inputs["Emission Color"].default_value = (*lin("#e8ecf0"), 1)
    kunci(vn.inputs["Emission Strength"], "default_value", [(a12i, 0.5), (f_buka := f_henti - 30, 0.45), (f_henti + 10, 0.05), (b12i - 50, 0.05), (b12i, 0.6)])
    langit_gang = lampu("langit_gang", "AREA", 0, "#dfe6ee", (GX, GY - 4, 14), ukuran=30); arahkan(langit_gang, (GX, GY - 4, 0))
    per_shot(langit_gang.data, "energy", {"12i": 9000}, 0)
    f_tutup = b12i - 50
    kunci(vp, "default_value", [(a12i, 0.25), (f_buka, 0.22), (f_henti + 10, 0.03), (f_tutup, 0.03), (b12i, 0.3)])
    tampak_shot(kb, ["12i"])
    # ------------------------------------------------ kamera
    a9h, b9h, _ = RANGE["9h"]
    c9h, _, _ = cam("9h", (-700, -3300, 1150), (-80, 900, 0), 24, keys_loc=[(1.0, (-400, -3150, 1100))], keys_tgt=[(1.0, (60, 950, 0))], goyang=0.001)
    if c9h: c9h.data.clip_start = 20.0; c9h.data.clip_end = 60000.0          # presisi kedalaman: air & tanggul tidak berkedip dari jauh
    cam("9i", (SX + 34, SY - 4.6, 1.6), (SX + 60, SY + 1.0, 2.2), 35, keys_loc=[(0.45, (SX + 34, SY - 4.6, 1.6)), (1.0, (SX + 32, SY - 5.0, 6.5))],
        keys_tgt=[(0.45, (SX + 60, SY + 1.0, 2.2)), (1.0, (SX + 90, SY + 2.0, 4.0))], goyang=0.0015)
    fk = empty("fokus_nomor", (GX - 1.58, GY + 6.2, 1.75))
    cam("12i", (GX + 0.6, GY + 10.5, 1.55), (GX - 0.2, GY - 4, 1.3), 35, keys_tgt=[(0.45, (GX - 0.2, GY - 4, 1.3)), (0.6, (GX - 1.4, GY + 6.2, 1.7)), (1.0, (GX - 0.6, GY + 3, 1.5))],
        dof=(fk, 4.0), goyang=0.0015)

    import hiro_b3
    hiro_b3.bangun3(sky, bg, sun, dict(kayu=kayu, atap=atap))
    import hiro_b4
    hiro_b4.bangun4(sky, bg, sun)
