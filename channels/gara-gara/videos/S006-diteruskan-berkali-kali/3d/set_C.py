"""Set C — meja diorama, studio redup + lampu meja hangat (gaya Short 001–005). Satuan meter, permukaan meja z 0,75.

Isi berganti per shot (grup + tampak_shot), semua berpusat di tengah meja:
  globe (2a India disorot · 5c titik nyala di banyak negara, berhenti di Indonesia · 7b berhenti di Jawa)
  peta India kertas + 46 HP miniatur (2b menyala menyebar dari Maharashtra · 3f meredup, titik merah pelan) · 5b HP + label "5", peta buram
  hub benang (4a satu HP → 20 sekaligus → bercabang lagi, label "20" · 5a 15 benang tergulung, tinggal 5)
  4b gelembung kertas tanpa tanda, di belakangnya bayangan orang tanpa wajah sampai jauh (fokus pindah)
  5d gelembung dibalik: panah tunggal → panah dobel · 5e benang 5 → 1, kalender APRIL 2020 + masker kain
  6c corong: gelembung kertas dituang, keluar satu per satu · 7a gelembung panah dobel di depan antrean HP panjang, denyut dari jauh ke dekat
Posisi HP di peta ilustratif (tekstur.py titik_peta.json); titik merah tanpa jumlah (versi angka korban berbeda, storyboard "Catatan fakta").
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.1)
OBJ = {}
Z = 0.75
TP = json.load(open(tekstur("titik_peta.json")))
PW = 1.1; PH = PW / TP["india"]["rasio"]
PUSAT = Vector((0.1, 0.12, Z + 0.002))
HUB = Vector((0.1, 0.1, Z))
SEMUA = ["2a", "2b", "3f", "4a", "4b", "5a", "5b", "5c", "5d", "5e", "6c", "7a", "7b"]
rr = random.Random(24)
BENANG_WARNA = "#d8ff6a"


# ---------------------------------------------------------------- pembantu
def grup(nama):
    return empty("grp_" + nama, (0, 0, 0))


def di_peta(uv, dz=0.0):
    return PUSAT + Vector(((uv[0] - 0.5) * PW, (uv[1] - 0.5) * PH, dz))


def mat_layar_mini(nama, gambar="hp_mini_nyala.png"):
    """Layar HP miniatur: hitam mengilap saat mati, gambar menyala lewat kuat emisi (key). Kembalikan (material, input emisi)."""
    m = bpy.data.materials.new("lyr_" + nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = (0.01, 0.012, 0.015, 1); b.inputs["Roughness"].default_value = 0.18
    t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tekstur(gambar), check_existing=True)
    L.new(t.outputs["Color"], b.inputs["Emission Color"])
    em = b.inputs["Emission Strength"]; em.default_value = 0.0
    return m, em


def hp_mini(nama, loc, parent, s=1.0, rotz=0.0, berdiri=False):
    """HP miniatur 3×6 cm (×s): rebah (layar ke atas) atau berdiri (layar ke −Y). Kembalikan (root, input emisi)."""
    root = empty(nama, tuple(loc), parent); root.rotation_euler = (0, 0, rotz)
    w, h, t = 0.03 * s, 0.06 * s, 0.005 * s
    m, em = mat_layar_mini(nama)
    badan = M_hp()
    if berdiri:
        G(box(nama + "_badan", (w, t, h), (0, 0, h / 2), badan, parent=root, bevel=0.003 * s), 0.0012)
        bidang(nama + "_lyr", w * 0.88, h * 0.9, (0, -t / 2 - 0.0004, h / 2), m, parent=root)
    else:
        G(box(nama + "_badan", (w, h, t), (0, 0, t / 2), badan, parent=root, bevel=0.003 * s), 0.0012)
        bidang(nama + "_lyr", w * 0.88, h * 0.9, (0, 0, t + 0.0004), m, rot=(-math.pi / 2, 0, 0), parent=root)
    return root, em


def M_hp(): return mat("hp_mini_badan", "#1d1f24", rough=0.3, metal=0.4)


def nyala(em, keys):
    P.redup(em, keys)


def benang(nama, p0, p1, m, parent, naik=0.03, tebal=0.0016, n=18):
    """Benang bercahaya melengkung p0 → p1 (kurva; tumbuh lewat bevel_factor_end). Kembalikan data kurva."""
    cd = bpy.data.curves.new(nama, "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = tebal; cd.bevel_resolution = 2
    sp = cd.splines.new("POLY"); sp.points.add(n - 1)
    p0, p1 = Vector(p0), Vector(p1)
    for k in range(n):
        u = k / (n - 1); p = p0.lerp(p1, u) + Vector((0, 0, naik * math.sin(math.pi * u)))
        sp.points[k].co = (*p, 1)
    ob = link(bpy.data.objects.new(nama, cd)); ob.parent = parent; cd.materials.append(m)
    cd.bevel_factor_end = 0.0
    return cd


def tarik(cd, keys):
    """keys = [(frame, 0..1)] panjang benang yang tampak."""
    for f, v in keys:
        cd.bevel_factor_end = v; cd.keyframe_insert("bevel_factor_end", frame=f)


def m_benang(nama, kuat=3.0):
    m = mat("benang_" + nama, "#f4f6e0", rough=0.4, emit=BENANG_WARNA, strength=kuat)
    return m, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def kartu(nama, gambar, w, loc, parent, rot=(0, 0, 0), alpha=False, alas=True):
    """Kartu kertas bergambar (bidang menghadap −Y), tinggi dari rasio gambar; alas karton tipis di belakang bila tak ber-alpha."""
    iw, ih = ukuran(gambar); h = w * ih / iw
    root = empty("kartu_" + nama, tuple(loc), parent); root.rotation_euler = rot
    bidang(f"kartu_{nama}_muka", w, h, (0, 0, h / 2), mat_gambar("kartu_" + nama, tekstur(gambar), rough=0.8, alpha=alpha), parent=root)
    if alas and not alpha:
        G(box(f"kartu_{nama}_alas", (w + 0.004, 0.0015, h + 0.004), (0, 0.0011, h / 2), mat("karton", "#d8cdb0", rough=0.8), parent=root, bevel=0), 0.001)
    return root, h


def ukuran(gambar):
    return tuple(bpy.data.images.load(tekstur(gambar), check_existing=True).size)


def kedut(root, f, s=1.0):
    P.gerak(root, [(f - 2, (s,) * 3), (f + 2, (s * 1.3,) * 3), (f + 6, (s * 0.94,) * 3), (f + 10, (s,) * 3)], "scale")


def muncul(root, f, s=1.0, dur=6):
    P.gerak(root, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + dur - 2, (s * 1.25,) * 3), (f + dur + 2, (s,) * 3)], "scale")


def gelembung_mini(nama, loc, parent, s=1.0, rot=(0, 0, 0)):
    """Gelembung chat kertas kecil 3D (badan putih, ekor kiri bawah, dua garis abu). Kembalikan root."""
    root = empty(nama, tuple(loc), parent); root.rotation_euler = rot; root.scale = (s,) * 3
    pt = mat("kertas_gelembung", "#fbfaf6", rough=0.8); ab = mat("garis_gelembung", "#b9c0c6", rough=0.8)
    G(box(nama + "_badan", (0.06, 0.012, 0.04), (0, 0, 0), pt, parent=root, bevel=0.008), 0.0012)
    box(nama + "_ekor", (0.016, 0.011, 0.016), (-0.026, 0, -0.019), pt, rot=(0, 0.75, 0), parent=root, bevel=0.002)
    for z, w in ((0.008, 0.04), (-0.004, 0.028)):
        box(nama + "_garis", (w, 0.001, 0.004), (-0.004 + (w - 0.04) / 2, -0.0062, z), ab, parent=root, bevel=0)
    return root


# ---------------------------------------------------------------- studio
def bangun_dunia():
    Langit("#1c140e", "#261a12", "#140e0a", 0.5)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (2.9, 1.5, 0.06), (0.1, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    for sx in (-1.25, 1.45):
        for sy in (-0.55, 0.75): G(box("kaki_meja", (0.08, 0.08, Z - 0.06), (sx, sy, (Z - 0.06) / 2), kayu, bevel=0.01), 0.005)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    lt = grup("studio_latar")                                                       # disembunyikan di 4b & 7a (kedalaman ke gelap)
    box("dinding", (8, 0.1, 4), (0.3, 1.8, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0, parent=lt)
    rk = mat_textured("rak_studio", "#4a3424", "#3c2a1c", "wood", 3, rough=0.6)
    r = random.Random(21)
    for z in (1.1, 1.55):
        G(box("rak_dinding", (2.2, 0.25, 0.03), (0.2, 1.65, z), rk, bevel=0.005, parent=lt), 0.005)
        x = -0.85
        while x < 1.25:
            w = r.uniform(0.04, 0.07); hgt = r.uniform(0.22, 0.32)
            box("buku_studio", (w, 0.18, hgt), (x + w / 2, 1.65, z + 0.015 + hgt / 2),
                mat(f"buku_s{int(x * 100) % 5}", r.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#4a2a4a")), rough=0.7), bevel=0.003, parent=lt)
            x += w + 0.008
    lm = empty("lampu_meja", (-1.5, 0.95, Z), lt)
    hit = mat("lampu_meja_logam", "#2a2a2e", rough=0.35, metal=0.6)
    G(cyl("lm_alas", 0.09, 0.025, (0, 0, 0.012), hit, parent=lm), 0.004)
    G(rod("lm_lengan1", (0, 0, 0.02), (0.08, -0.05, 0.42), 0.012, hit, parent=lm), 0.004)
    G(rod("lm_lengan2", (0.08, -0.05, 0.42), (0.32, -0.22, 0.48), 0.012, hit, parent=lm), 0.004)
    G(cyl("lm_tudung", 0.1, 0.13, (0.36, -0.25, 0.44), mat("lm_tudung", "#2f4a3a", rough=0.4, metal=0.3, emit="#ffd9a0", strength=0.6),
          r2=0.04, rot=(0.5, -0.5, 0), parent=lm, seg=24), 0.004)
    G(torus("kaca_pembesar", 0.05, 0.006, (-1.0, -0.38, Z + 0.008), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), parent=lt), 0.003)
    G(rod("kaca_gagang", (-0.95, -0.38, Z + 0.008), (-0.83, -0.42, Z + 0.008), 0.008, mat("kayu_gagang", "#5a3a22", rough=0.5), parent=lt), 0.003)
    for i in range(3): G(rod("pensil", (1.32, -0.3 + i * 0.03, Z + 0.006), (1.47, -0.36 + i * 0.05, Z + 0.006), 0.005, mat("pensil%d" % i, ("#e8b030", "#c8241f", "#2f6fa8")[i], rough=0.5), parent=lt), 0.002)
    tampak_shot(lt, [n for n in SEMUA if n not in ("4b", "7a")])
    kg = grup("kain_gelap")                                                         # kain hitam memanjang ke belakang (4b, 7a)
    box("kain", (3.4, 6.0, 0.004), (0.1, 2.3, Z + 0.002), mat_textured("kain_hitam", "#141110", "#100d0c", "cloth", 6, rough=0.95), bevel=0, parent=kg)
    tampak_shot(kg, ["4b", "7a"])
    # cahaya
    sp = lampu("sorot", "SPOT", 70, "#ffd9a0", (0.1, -0.35, Z + 1.4)); arahkan(sp, (0.1, 0.1, Z)); sp.data.spot_size = 1.15; sp.data.spot_blend = 0.7
    per_shot(sp.data, "energy", {"3f": 45, "4b": 40, "7a": 35, "6c": 120}, 70.0)
    sg = lampu("sorot_globe", "SPOT", 0, "#ffe2b0", (0.75, -0.6, Z + 1.05)); arahkan(sg, (0.1, 0.15, Z + 0.36)); sg.data.spot_size = 0.7; sg.data.spot_blend = 0.6
    per_shot(sg.data, "energy", {"2a": 55, "5c": 55, "7b": 55}, 0.0)
    sb = lampu("sorot_belakang", "SPOT", 0, "#ffcf9a", (0.1, 1.2, Z + 1.6)); arahkan(sb, (0.1, 2.2, Z)); sb.data.spot_size = 1.3; sb.data.spot_blend = 0.8
    per_shot(sb.data, "energy", {"4b": 140, "7a": 90}, 0.0)
    isi = lampu("isi_studio", "AREA", 26, "#ffcf9a", (0.3, -1.6, 1.9), ukuran=2.0)
    per_shot(isi.data, "energy", {"4b": 14, "7a": 12, "3f": 16}, 26.0)
    lampu("pinggir", "AREA", 14, "#9ab0d8", (1.5, 0.9, Z + 0.6), ukuran=0.8)


# ---------------------------------------------------------------- globe (2a, 5c, 7b)
def bangun_globe():
    g = grup("globe")
    GL = Vector((0.1, 0.15, Z)); R = 0.2
    emas = mat("emas_globe", "#c8a03a", rough=0.3, metal=0.9)
    G(cyl("alas_globe", 0.1, 0.03, tuple(GL + Vector((0, 0, 0.015))), emas, parent=g), 0.003)
    G(cyl("tiang_globe", 0.014, 0.13, tuple(GL + Vector((0, 0, 0.09))), emas, parent=g), 0.003)
    poros = empty("poros", tuple(GL + Vector((0, 0, 0.36))), g); poros.rotation_euler = (0, math.radians(20), 0)
    G(torus("meridian", R + 0.012, 0.006, (0, 0, 0), emas, rot=(math.pi / 2, 0, 0), parent=poros), 0.002)
    bola = empty("bola", (0, 0, 0), poros)
    m = bpy.data.materials.new("globe"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    b_ = N["Principled BSDF"]; b_.inputs["Roughness"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); nv = N.new("ShaderNodeVectorMath"); nv.operation = "NORMALIZE"; L.new(tc.outputs["Object"], nv.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(nv.outputs[0], sp.inputs[0])
    at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"; L.new(sp.outputs["Y"], at.inputs[0]); L.new(sp.outputs["X"], at.inputs[1])
    u = N.new("ShaderNodeMath"); u.operation = "MULTIPLY_ADD"; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = 0.5; L.new(at.outputs[0], u.inputs[0])
    asn = N.new("ShaderNodeMath"); asn.operation = "ARCSINE"; L.new(sp.outputs["Z"], asn.inputs[0])
    v = N.new("ShaderNodeMath"); v.operation = "MULTIPLY_ADD"; v.inputs[1].default_value = 1 / math.pi; v.inputs[2].default_value = 0.5; L.new(asn.outputs[0], v.inputs[0])
    cb = N.new("ShaderNodeCombineXYZ"); L.new(u.outputs[0], cb.inputs["X"]); L.new(v.outputs[0], cb.inputs["Y"])
    tx = []
    for nm in ("dunia.png", "dunia_india.png", "dunia_id.png"):
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tekstur(nm), check_existing=True); t.extension = "EXTEND"
        L.new(cb.outputs[0], t.inputs["Vector"]); tx.append(t)
    m1 = N.new("ShaderNodeMix"); m1.data_type = "RGBA"; L.new(tx[0].outputs["Color"], m1.inputs[6]); L.new(tx[1].outputs["Color"], m1.inputs[7])
    m2 = N.new("ShaderNodeMix"); m2.data_type = "RGBA"; L.new(m1.outputs[2], m2.inputs[6]); L.new(tx[2].outputs["Color"], m2.inputs[7])
    L.new(m2.outputs[2], b_.inputs["Base Color"])
    G(sphere("globe", R, (0, 0, 0), m, seg=64, parent=bola), 0.003)
    f_in, f_id = m1.inputs["Factor"], m2.inputs["Factor"]

    def lat_lon(lat, lon, r=R + 0.002):
        la, lo = math.radians(lat), math.radians(lon)
        return Vector((r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la)))

    def hadap(lon): return math.radians(-90 - lon)                                   # bujur lon menghadap kamera (−Y)
    # 2a: Indonesia → India; India disorot
    a, b, _ = RANGE["2a"]; fi = K("2a", "India")
    P.gerak(bola, [(a, (0, 0, hadap(118))), (fi - 2, (0, 0, hadap(79))), (b, (0, 0, hadap(78)))], "rotation_euler")
    P.redup(f_in, [(1, 0.0), (a, 0.0), (K("2a", "2018"), 0.0), (fi + 4, 1.0)]); P.redup(f_id, [(1, 0.0), (a, 0.0)])
    # 5c: Eropa → Indonesia; titik "5" menyala di banyak negara, Indonesia ikut menyala
    a, b, _ = RANGE["5c"]; fn = K("5c", "Indonesia")
    P.gerak(bola, [(a, (0, 0, hadap(15))), (fn + 4, (0, 0, hadap(114))), (b, (0, 0, hadap(116)))], "rotation_euler")
    P.redup(f_in, [(a, 0.0)]); P.redup(f_id, [(a, 0.0), (fn - 2, 0.0), (fn + 8, 1.0)])
    kota = [(51.5, -0.1), (48.9, 2.3), (52.5, 13.4), (41.9, 12.5), (40.4, -3.7), (55.8, 37.6), (30.0, 31.2), (25.2, 55.3), (24.9, 67.0),
            (28.6, 77.2), (19.1, 72.9), (13.7, 100.5), (3.1, 101.7), (14.6, 121.0), (35.7, 139.7), (1.35, 103.8), (-1.3, 36.8), (6.5, 3.4)]
    md = mat("titik_negara", "#fff2c0", rough=0.3, emit="#ffd27a", strength=5.0)
    f0, f1 = K("5c", "batas"), K("5c", "orang,", akhir=True)
    for i, (la, lo) in enumerate(kota):
        d = sphere(f"titik_{i}", 0.0065, tuple(lat_lon(la, lo)), md, seg=10, parent=bola)
        f = int(f0 + (f1 - f0) * (i / (len(kota) - 1)) ** 0.8)
        P.gerak(d, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 3, (1.5,) * 3), (f + 7, (1,) * 3), (RANGE["7b"][0] - 1, (1,) * 3), (RANGE["7b"][0], (0.0001,) * 3)], "scale")
    mi = mat("titik_id", "#ffd0a0", rough=0.3, emit="#ff8a2a", strength=9.0)
    for i, (la, lo) in enumerate(((-6.2, 106.8), (-7.3, 112.7), (3.6, 98.7), (-5.1, 119.4), (-0.5, 117.1))):
        d = sphere(f"titik_id{i}", 0.0075, tuple(lat_lon(la, lo)), mi, seg=10, parent=bola)
        f = fn + 2 + i * 3
        P.gerak(d, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 3, (1.5,) * 3), (f + 7, (1,) * 3), (RANGE["7b"][0] - 1, (1,) * 3), (RANGE["7b"][0], (0.0001,) * 3)], "scale")
    # 7b: India → Jawa; Indonesia menyala, pin di Jawa Tengah
    a, b, _ = RANGE["7b"]; fs = K("7b", "sini.")
    P.gerak(bola, [(a, (0, 0, hadap(78))), (fs, (0, 0, hadap(109))), (b, (0, 0, hadap(110)))], "rotation_euler")
    P.redup(f_in, [(a, 0.0)]); P.redup(f_id, [(a, 0.0), (K("7b", "pernah"), 0.0), (fs, 1.0)])
    pin = empty("pin_jateng", tuple(lat_lon(-6.95, 110.2, R + 0.003)), bola)
    pin.rotation_mode = "QUATERNION"; pin.rotation_quaternion = lat_lon(-6.95, 110.2).to_track_quat("Z", "Y")
    G(sphere("pin_kepala", 0.011, (0, 0, 0.026), mat("pin_merah", "#d63a2a", rough=0.3), parent=pin), 0.0015)
    rod("pin_batang", (0, 0, 0), (0, 0, 0.022), 0.0016, mat("pin_besi", "#cccccc", metal=1.0, rough=0.2), parent=pin, seg=6)
    muncul(pin, fs, dur=6)
    tampak_shot(g, ["2a", "5c", "7b"])
    OBJ["globe"] = GL + Vector((0, 0, 0.36))


# ---------------------------------------------------------------- peta India + HP miniatur (2b, 3f), latar 5b
def bangun_peta():
    g = grup("peta")
    bidang("peta_india", PW, PH, tuple(PUSAT), mat_gambar("peta_india", tekstur("peta_india.png"), rough=0.75), rot=(-math.pi / 2, 0, 0), parent=g)
    G(box("peta_alas", (PW + 0.03, PH + 0.03, 0.003), tuple(PUSAT - Vector((0, 0, 0.002))), mat("karton", "#d8cdb0", rough=0.8), bevel=0, parent=g), 0.0015)
    tampak_shot(g, ["2b", "3f", "5b"])
    gh = grup("hp_peta")
    dh = di_peta(TP["india"]["dhule"])
    pts = sorted([di_peta(uv) for uv in TP["india"]["hp"]], key=lambda p: (p - dh).length)
    a2, b2, _ = RANGE["2b"]; a3 = RANGE["3f"][0]
    f0, f1 = K("2b", "satu"), b2 - 6
    for k, p in enumerate(pts):
        root, em = hp_mini(f"hpp{k}", p, gh, s=0.8, rotz=rr.uniform(-0.6, 0.6))
        f = int(f0 + (f1 - f0) * math.sqrt(k / (len(pts) - 1)))                   # makin rapat (menyebar seperti api)
        nyala(em, [(1, 0.0), (f - 1, 0.0), (f + 3, 2.6), (f + 8, 1.8), (a3 + 4, 1.8), (a3 + 36 + k % 9, 0.12)])
    tampak_shot(gh, ["2b", "3f"])
    gm = grup("titik_merah")
    fm0, fm1 = K("3f", "puluhan") - 4, K("3f", "korban") + 8
    for i, uv in enumerate(TP["india"]["merah"]):
        m = mat(f"merah_{i}", "#8a1a14", rough=0.5, emit="#ff3a22", strength=0.0)
        cyl(f"merah_{i}", 0.009, 0.002, tuple(di_peta(uv, 0.002)), m, parent=gm, seg=18, bevel=0)
        f = int(fm0 + (fm1 - fm0) * rr.random())
        P.redup(m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], [(1, 0.0), (f, 0.0), (f + 30, 2.4)])
    tampak_shot(gm, ["3f"])
    OBJ["dhule"] = dh


# ---------------------------------------------------------------- hub benang (4a, 5a)
def bangun_hub():
    g = grup("hub"); g2 = grup("hub_cabang")
    hub, em_h = hp_mini("hub", HUB, g, s=1.6)
    a4, b4, _ = RANGE["4a"]; a5 = RANGE["5a"][0]
    nyala(em_h, [(1, 2.0)])
    mb, _ = m_benang("hub", 3.0)
    fd, fc = K("4a", "diteruskan"), K("4a", "chat")
    sisa = (0, 4, 8, 12, 16)
    fr0 = K("5a", "Juli")
    urut_gulung = [k for k in range(20) if k not in sisa]
    for k in range(20):
        th = 2 * math.pi * k / 20 + 0.08
        p = HUB + Vector((0.24 * math.cos(th), 0.40 * math.sin(th), 0))
        root, em = hp_mini(f"hub1_{k}", p, g, s=1.0, rotz=th - math.pi / 2)
        cd = benang(f"bh1_{k}", HUB + Vector((0, 0, 0.008)), p + Vector((0, 0, 0.005)), mb, g, naik=0.035)
        f = fd + k % 4
        if k in sisa:
            tarik(cd, [(1, 0.0), (f, 0.0), (f + 8, 1.0)])
            nyala(em, [(1, 0.0), (f + 7, 0.0), (f + 10, 2.2)])
        else:
            fg = fr0 + 6 + urut_gulung.index(k) * 3                                  # 5a: tergulung satu per satu
            tarik(cd, [(1, 0.0), (f, 0.0), (f + 8, 1.0), (fg, 1.0), (fg + 6, 0.0)])
            nyala(em, [(1, 0.0), (f + 7, 0.0), (f + 10, 2.2), (fg + 3, 2.2), (fg + 9, 0.0)])
        for j in range(3):                                                           # 4a: cabang kedua
            th2 = th + (j - 1) * 0.11
            q = HUB + Vector((rr.uniform(0.40, 0.46) * math.cos(th2), rr.uniform(0.62, 0.68) * math.sin(th2), 0))
            r2, e2 = hp_mini(f"hub2_{k}_{j}", q, g2, s=0.85, rotz=th2 - math.pi / 2 + rr.uniform(-0.3, 0.3))
            c2 = benang(f"bh2_{k}_{j}", p + Vector((0, 0, 0.006)), q + Vector((0, 0, 0.004)), mb, g2, naik=0.025)
            f2 = fc + rr.randint(0, 10)
            tarik(c2, [(1, 0.0), (f2, 0.0), (f2 + 7, 1.0)])
            nyala(e2, [(1, 0.0), (f2 + 6, 0.0), (f2 + 9, 2.0)])
    l20, _ = kartu("20", "angka_20.png", 0.1, HUB + Vector((0.0, -0.12, 0.002)), g, rot=(-math.pi / 2 + 0.0001, 0, 0))
    muncul(l20, K("4a", "dua"))
    tampak_shot(g, ["4a", "5a"]); tampak_shot(g2, ["4a"]); tampak_shot(l20, ["4a"])


# ---------------------------------------------------------------- 5b: HP + label "5", peta buram di belakang
def bangun_5b():
    g = grup("lima")
    B5 = Vector((0.1, PUSAT.y - PH / 2 - 0.1, Z)); OBJ["B5"] = B5
    hub, em = hp_mini("hub5", B5, g, s=1.3); nyala(em, [(1, 2.0)])
    mb, _ = m_benang("lima", 3.0)
    for k in range(5):
        th = math.radians(35 + 27.5 * k)
        p = B5 + Vector((0.2 * math.cos(th), 0.13 + 0.14 * math.sin(th), 0))
        r, e = hp_mini(f"hub5_{k}", p, g, s=0.9, rotz=th - math.pi / 2); nyala(e, [(1, 2.0)])
        cd = benang(f"b5_{k}", B5 + Vector((0, 0, 0.008)), p + Vector((0, 0, 0.005)), mb, g, naik=0.03); tarik(cd, [(1, 1.0)])
    l5, _ = kartu("5", "angka_5.png", 0.075, B5 + Vector((0.04, -0.1, 0.007)), g, rot=(-0.2, 0, -0.35))
    G(box("l5_kaki", (0.03, 0.03, 0.006), tuple(B5 + Vector((0.04, -0.097, 0.003))), mat("kayu_kaki", "#6a4a2c", rough=0.6), parent=g, bevel=0.002), 0.001)
    kedut(l5, K("5b", "lima"))
    tampak_shot(g, ["5b"])


# ---------------------------------------------------------------- 4b: gelembung tanpa tanda + bayangan orang sampai jauh
def bangun_4b():
    g = grup("tanpa_tanda")
    P4 = Vector((0.1, -0.25, Z)); OBJ["P4"] = P4
    k_, h = kartu("polos", "kartu_polos.png", 0.22, P4 + Vector((0, 0, 0.018)), g, alpha=True)
    G(box("p4_kaki", (0.12, 0.04, 0.018), tuple(P4 + Vector((0, 0.004, 0.009))), mat("kayu_kaki", "#6a4a2c", rough=0.6), parent=g, bevel=0.003), 0.0015)
    gelap = mat("bayangan_orang", "#4a423c", rough=0.9)
    n = 0
    for baris in range(14):
        y = 0.05 + baris * 0.28 + rr.uniform(-0.05, 0.05)
        lebar = 0.18 + baris * 0.11
        for j in range(3 + baris // 2):
            x = 0.1 + rr.uniform(-lebar, lebar); s = rr.uniform(1.25, 1.5)
            o = empty(f"bayang{n}", (x, y, Z), g); o.scale = (s,) * 3; o.rotation_euler = (0, 0, rr.uniform(-0.3, 0.3))
            G(cyl(f"bayang{n}_badan", 0.03, 0.08, (0, 0, 0.04), gelap, r2=0.022, parent=o, seg=14), 0.0015)
            G(sphere(f"bayang{n}_kepala", 0.022, (0, 0, 0.1), gelap, seg=12, parent=o), 0.0015)
            n += 1
    tampak_shot(g, ["4b"])


# ---------------------------------------------------------------- 5d: kartu dibalik, panah tunggal → panah dobel
def bangun_5d():
    g = grup("balik")
    P5 = Vector((0.1, -0.2, Z)); OBJ["P5"] = P5
    root = empty("kartu_balik", tuple(P5), g)
    w = 0.34
    iw, ih = ukuran("kartu_satu.png"); h = w * ih / iw
    bidang("balik_muka", w, h, (0, -0.0008, h / 2 + 0.02), mat_gambar("kartu_satu", tekstur("kartu_satu.png"), rough=0.8, alpha=True), parent=root)
    bidang("balik_punggung", w, h, (0, 0.0008, h / 2 + 0.02), mat_gambar("kartu_dobel", tekstur("kartu_dobel.png"), rough=0.8, alpha=True), rot=(0, 0, math.pi), parent=root)
    G(box("balik_kaki", (0.12, 0.04, 0.02), (0, 0, 0.01), mat("kayu_kaki", "#6a4a2c", rough=0.6), parent=root, bevel=0.003), 0.0015)
    fp = K("5d", "panah")
    P.gerak(root, [(1, (0, 0, 0)), (fp - 4, (0, 0, 0)), (fp + 8, (0, 0, math.pi * 1.04)), (fp + 13, (0, 0, math.pi))], "rotation_euler")
    P.gerak(root, [(1, tuple(P5)), (fp - 4, tuple(P5)), (fp + 2, tuple(P5 + Vector((0, 0, 0.035)))), (fp + 9, tuple(P5))], "location")
    tampak_shot(g, ["5d"])


# ---------------------------------------------------------------- 5e: benang 5 → 1, kalender APRIL 2020, masker kain
def bangun_5e():
    g = grup("satu")
    PB = Vector((-0.04, -0.02, Z)); OBJ["PB"] = PB
    k_, h = kartu("dobel5e", "kartu_dobel.png", 0.26, PB + Vector((0, 0, 0.018)), g, rot=(0, 0, 0.25), alpha=True)
    G(box("p5e_kaki", (0.11, 0.04, 0.018), tuple(PB + Vector((0, 0, 0.009))), mat("kayu_kaki", "#6a4a2c", rough=0.6), rot=(0, 0, 0.25), parent=g, bevel=0.003), 0.0015)
    asal = PB + Vector((0.07, -0.03, 0.012))
    mb, emb = m_benang("satu", 3.0)
    fs = K("5e", "satu")
    for k in range(5):
        th = math.radians(-40 + 22 * k)
        p = asal + Vector((0.3 * math.cos(th), 0.3 * math.sin(th) + 0.05, -0.012))
        r, e = hp_mini(f"hp5e_{k}", p, g, s=1.0, rotz=th - math.pi / 2)
        cd = benang(f"b5e_{k}", asal, p + Vector((0, 0, 0.005)), mb if k == 2 else m_benang(f"satu{k}", 3.0)[0], g, naik=0.04)
        if k == 2:
            tarik(cd, [(1, 1.0)]); nyala(e, [(1, 2.0), (fs, 2.0), (fs + 8, 2.8)])
        else:
            fg = fs - 4 + [0, 3, None, 6, 9][k]
            tarik(cd, [(1, 1.0), (fg, 1.0), (fg + 6, 0.0)]); nyala(e, [(1, 2.0), (fg + 3, 2.0), (fg + 9, 0.0)])
    kal, _ = kartu("kalender", "kalender_2020.png", 0.1, Vector((0.36, 0.22, Z + 0.004)), g, rot=(-0.2, 0, 0.35))
    mk = empty("masker", (0.2, 0.27, Z), g); mk.rotation_euler = (0, 0, 0.4)
    kain = mat_textured("kain_masker", "#9fc3d8", "#8ab0c8", "cloth", 9, rough=0.9)
    G(box("masker_badan", (0.11, 0.06, 0.012), (0, 0, 0.006), kain, parent=mk, bevel=0.005), 0.0012)
    for zz in (0.0, 0.016, -0.016): box("masker_lipit", (0.108, 0.003, 0.002), (0, zz, 0.0125), mat("lipit", "#86a8be", rough=0.9), parent=mk, bevel=0)
    for sx in (-1, 1): G(torus("masker_tali", 0.022, 0.0018, (sx * 0.068, 0, 0.003), mat("tali_masker", "#eef2f4", rough=0.8), parent=mk), 0.0008)
    tampak_shot(g, ["5e"])


# ---------------------------------------------------------------- 6c: corong
def bangun_6c():
    g = grup("corong")
    C6 = Vector((0.1, 0.1, Z)); OBJ["C6"] = C6
    seng = mat("seng", "#c9ced2", rough=0.38, metal=0.35)
    top, bot = 0.43, 0.25
    G(cyl("corong_kerucut", 0.15, top - bot, tuple(C6 + Vector((0, 0, (top + bot) / 2))), seng, r2=0.024, rot=(math.pi, 0, 0), parent=g, seg=40, bevel=0.002), 0.002)
    G(cyl("corong_pipa", 0.024, 0.08, tuple(C6 + Vector((0, 0, bot - 0.04))), seng, parent=g, seg=20, bevel=0.002), 0.0015)
    G(torus("corong_bibir", 0.15, 0.006, tuple(C6 + Vector((0, 0, top))), seng, parent=g, seg=48), 0.0015)
    bs = mat("besi_dudukan", "#2a2a2e", rough=0.4, metal=0.6)
    G(torus("dudukan_cincin", 0.1, 0.006, tuple(C6 + Vector((0, 0, 0.33))), bs, parent=g, seg=40), 0.0015)
    for i in range(3):
        a = 2 * math.pi * i / 3 + 0.5
        G(rod(f"dudukan_kaki{i}", tuple(C6 + Vector((0.1 * math.cos(a), 0.1 * math.sin(a), 0.33))), tuple(C6 + Vector((0.17 * math.cos(a), 0.17 * math.sin(a), 0.0))), 0.005, bs, parent=g), 0.0012)
    a, b, _ = RANGE["6c"]
    # tumpukan di mulut corong (diam, turun pelan)
    tp = empty("tumpukan", tuple(C6 + Vector((0, 0, top))), g)
    for i in range(22):
        r_ = rr.uniform(0, 0.11); t_ = rr.uniform(0, 2 * math.pi)
        gelembung_mini(f"tp{i}", (r_ * math.cos(t_), r_ * math.sin(t_), 0.02 + (0.11 - r_) * 0.45 + rr.uniform(0, 0.02)), tp, s=0.9,
                       rot=(rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0, 6.3)))
    P.gerak(tp, [(a, tuple(C6 + Vector((0, 0, top)))), (b, tuple(C6 + Vector((0, 0, top - 0.012))))])
    # dituang sekaligus dari atas
    for i in range(14):
        x0, y0 = rr.uniform(-0.06, 0.06), rr.uniform(-0.04, 0.06)
        o = gelembung_mini(f"tuang{i}", (0, 0, 0), g, s=0.9, rot=(rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0, 6.3)))
        f = a + i * 1
        p0 = C6 + Vector((x0 * 0.5 - 0.05, y0 * 0.5, 0.95)); p1 = C6 + Vector((x0, y0, top + 0.06))
        P.gerak(o, [(1, tuple(p0)), (f, tuple(p0)), (f + 9, tuple(p1))], interp="LINEAR")
        P.gerak(o, [(1, (0.9,) * 3), (f + 9, (0.9,) * 3), (f + 11, (0.0001,) * 3)], "scale")
    # keluar satu per satu dari pipa: jatuh ke meja, meluncur maju
    ujung = C6 + Vector((0, 0, bot - 0.085))
    f = a + 16; i = 0
    while f < b + 6:
        o = gelembung_mini(f"keluar{i}", tuple(ujung), g, s=0.9, rot=(0, 0, 0))
        dar = C6 + Vector((0.0 + rr.uniform(-0.01, 0.01), -0.02, 0.022))
        maju = dar + Vector((rr.uniform(-0.02, 0.02), -0.16 - 0.02 * (i % 2), 0))
        P.gerak(o, [(1, tuple(ujung)), (f, tuple(ujung)), (f + 6, tuple(dar)), (f + 30, tuple(maju))])
        P.gerak(o, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 2, (0.9,) * 3)], "scale")
        P.gerak(o, [(1, (0, 0, 0)), (f + 5, (0, 0, 0)), (f + 9, (-1.25, 0, rr.uniform(-0.3, 0.3)))], "rotation_euler")
        f += 13; i += 1
    tampak_shot(g, ["6c"])


# ---------------------------------------------------------------- 7a: gelembung panah dobel di depan antrean HP panjang
def bangun_7a():
    g = grup("antrean")
    P7 = Vector((0.1, -0.3, Z)); OBJ["P7"] = P7
    k_, h = kartu("dobel7a", "kartu_dobel.png", 0.18, P7 + Vector((0, 0, 0.018)), g, alpha=True)
    G(box("p7_kaki", (0.1, 0.04, 0.018), tuple(P7 + Vector((0, 0.004, 0.009))), mat("kayu_kaki", "#6a4a2c", rough=0.6), parent=g, bevel=0.003), 0.0015)
    mb, _ = m_benang("antrean", 1.6)
    n = 24; pts = []
    for k in range(n):
        y = -0.12 + k * 0.17
        x = 0.1 + 0.07 * math.sin(k * 1.3) + rr.uniform(-0.02, 0.02)
        pts.append(Vector((x, y, Z)))
    fb, fk = K("7a", "berpindah"), K("7a", "kamu.", akhir=True)
    for k, p in enumerate(pts):
        r, e = hp_mini(f"hp7a_{k}", p, g, s=1.7, berdiri=True, rotz=rr.uniform(-0.25, 0.25))
        f = int(fk - (fk - fb) * k / (n - 1))                                          # denyut dari jauh ke dekat
        nyala(e, [(1, 0.35), (f - 4, 0.35), (f, 2.8), (f + 10, 0.7)])
        if k:
            q = pts[k - 1]
            benang(f"b7a_{k}", p + Vector((0, 0, 0.09)), q + Vector((0, 0, 0.09)), mb, g, naik=0.025, tebal=0.0013).bevel_factor_end = 1.0
    benang("b7a_0", pts[0] + Vector((0, 0, 0.09)), P7 + Vector((0, 0.01, 0.1)), mb, g, naik=0.02, tebal=0.0013).bevel_factor_end = 1.0
    tampak_shot(g, ["7a"])


# ---------------------------------------------------------------- kamera
def bangun_kamera():
    gl = OBJ["globe"]
    cam("2a", tuple(gl + Vector((0.0, -0.95, 0.32))), tuple(gl + Vector((0, 0, 0.02))), 40, keys_loc=[(1.0, tuple(gl + Vector((0.0, -0.85, 0.3))))], dof=(bpy.data.objects["poros"], 4.0))
    cam("5c", tuple(gl + Vector((-0.35, -0.9, 0.28))), tuple(gl + Vector((0, 0, 0.0))), 40,
        keys_loc=[(1.0, tuple(gl + Vector((0.2, -0.93, 0.24))))], dof=(bpy.data.objects["poros"], 4.0), goyang=0.0015)
    cam("7b", tuple(gl + Vector((0.05, -0.88, 0.12))), tuple(gl + Vector((0, 0, -0.03))), 40, keys_loc=[(1.0, tuple(gl + Vector((0.04, -0.8, 0.1))))], dof=(bpy.data.objects["poros"], 4.0))
    dh = OBJ["dhule"]
    cam("2b", (0.1, -0.62, Z + 1.35), (0.1, 0.14, Z), 35, keys_loc=[(1.0, (dh.x + 0.05, -0.42, Z + 0.95))], keys_tgt=[(1.0, (dh.x + 0.08, dh.y + 0.06, Z))])
    cam("3f", (0.1, -0.42, Z + 1.05), (0.1, 0.14, Z), 28, keys_loc=[(1.0, (0.1, -0.56, Z + 1.3))])
    cam("4a", tuple(HUB + Vector((0, -0.03, 0.55))), tuple(HUB), 28, keys_loc=[(0.45, tuple(HUB + Vector((0, -0.06, 1.12)))), (1.0, tuple(HUB + Vector((0, -0.06, 1.15))))])
    cam("5a", tuple(HUB + Vector((0, -0.05, 1.12))), tuple(HUB), 35, goyang=0.001)
    B5 = OBJ["B5"]
    cam("5b", tuple(B5 + Vector((-0.06, -0.4, 0.15))), tuple(B5 + Vector((0.02, 0.08, 0.02))), 50, keys_loc=[(1.0, tuple(B5 + Vector((-0.05, -0.33, 0.13))))],
        dof=(bpy.data.objects["hub5"], 2.4))
    P4 = OBJ["P4"]
    c, _, _ = cam("4b", tuple(P4 + Vector((0.0, -0.55, 0.3))), tuple(P4 + Vector((0, 0.55, 0.05))), 45, keys_loc=[(1.0, tuple(P4 + Vector((0.0, -0.68, 0.34))))])
    if c:
        a, b, _ = RANGE["4b"]; fk = K("4b", "kiriman")
        d = c.data.dof; d.use_dof = True; d.aperture_fstop = 1.6; d.focus_object = None
        for f, v in ((a, 0.62), (fk - 6, 0.66), (fk + 14, 1.8), (b, 1.85)):
            d.focus_distance = v; d.keyframe_insert("focus_distance", frame=f)
    P5 = OBJ["P5"]
    cam("5d", tuple(P5 + Vector((0, -0.9, 0.2))), tuple(P5 + Vector((0, 0, 0.12))), 50, keys_loc=[(1.0, tuple(P5 + Vector((0, -0.84, 0.19))))], dof=(bpy.data.objects["kartu_balik"], 3.0))
    cam("5e", (0.24, -0.8, Z + 0.4), (0.13, 0.08, Z + 0.11), 28, keys_loc=[(1.0, (0.23, -0.74, Z + 0.38))], dof=(bpy.data.objects["hp5e_2"], 3.5))
    C6 = OBJ["C6"]
    cam("6c", tuple(C6 + Vector((0.08, -0.92, 0.42))), tuple(C6 + Vector((0, 0, 0.24))), 40, keys_loc=[(1.0, tuple(C6 + Vector((0.07, -0.86, 0.4))))])
    P7 = OBJ["P7"]
    cam("7a", tuple(P7 + Vector((0.03, -0.42, 0.26))), tuple(P7 + Vector((0, 0.55, 0.06))), 35, keys_loc=[(1.0, tuple(P7 + Vector((0.07, -0.72, 0.36))))],
        dof=(bpy.data.objects["kartu_dobel7a"], 4.0))


def bangun():
    bangun_dunia(); bangun_globe(); bangun_peta(); bangun_hub(); bangun_5b(); bangun_4b(); bangun_5d(); bangun_5e(); bangun_6c(); bangun_7a(); bangun_kamera()
