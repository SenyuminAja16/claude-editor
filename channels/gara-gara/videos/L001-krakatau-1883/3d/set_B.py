"""Set B — meja cerita (meja kayu tua berlampu minyak): jam saku, diorama relief Samudra Hindia & Selat Sunda, globe,
barograf, botol soda, penampang gunung, kertas-kertas 1883, potongan kertas pembanding, tangan pencerita.

Sumbu: meja di tengah (permukaan z = TZ), sisi panjang sepanjang X, kamera umumnya dari −Y (depan) dan atas.
Utara peta = +Y. Semua properti dari primitif + tekstur buatan sendiri (tekstur.py). Setiap shot B punya fungsi s_<id>().
"""
import math, json, random, bmesh
import bpy
from mathutils import Vector, Euler, Matrix
from umum import *
import umum as U

TZ = 0.78                                    # tinggi permukaan meja
SELESAI = dict(lebar_pandang=0.6, bloom_kuat=0.4, bloom_ambang=1.1)
R = random.Random(5)
OBJ = {}

# ---------------------------------------------------------------- bahan
KAYU_MEJA = mat_textured("kayu_meja", "#6a3d20", "#56311a", "wood", 16, rough=0.5)
KAYU_GELAP = mat_textured("kayu_gelap", "#3b2416", "#2a170d", "wood", 3, rough=0.6)
KAYU_BINGKAI = mat_textured("kayu_bingkai", "#8a5a32", "#6a4222", "wood", 6, rough=0.5)
KUNINGAN = mat("kuningan", "#c8a04a", rough=0.28, metal=1.0)
KUNINGAN_TUA = mat("kuningan_tua", "#9a7a3a", rough=0.35, metal=1.0)
BESI = mat("besi_hitam", "#2a2a2c", rough=0.4, metal=0.8)
KACA = mat_alpha("kaca", "#eef6f8", 0.18, rough=0.03)
KACA_HIJAU = mat_alpha("kaca_hijau", "#9fc9a8", 0.42, rough=0.04)
MERAH = mat("benang_merah", "#c4241c", rough=0.6)
BIRU = mat("benang_biru", "#1f4f9a", rough=0.6)
PUTIH = mat("putih_kertas", "#efe6cf", rough=0.85)
KULIT = mat("kulit_tangan", "#9a6a48", rough=0.55)
LENGAN = mat_textured("lengan_baju", "#e6dfcf", "#cfc6b2", "cloth", 30, rough=0.9)


def M(x, y, z=0.0):
    return (x, y, TZ + z)


def mat_tex(nama, png, rough=0.8, emit=0.0, alpha=False):
    return mat_gambar(nama, tekstur(png), emit=emit, rough=rough, alpha=alpha)


def kertas_datar(nama, png, w, loc, rotz=0.0, rough=0.85, parent=None, alpha=False, img_ratio=None):
    img = bpy.data.images.load(tekstur(png), check_existing=True)
    ratio = img_ratio or img.size[1] / img.size[0]
    ob = bidang(nama, w, w * ratio, loc, mat_tex("m_" + png, png, rough=rough, alpha=alpha), rot=(-math.pi / 2, 0, rotz), parent=parent)
    if parent is not None: ob.rotation_euler = (-math.pi / 2, 0, rotz)
    return ob


def tag_berdiri(nama, png, w, loc, rotz=0.0, condong=0.35, parent=None):
    """Label kertas tag berdiri miring (seperti disandarkan), menghadap −Y lokal."""
    img = bpy.data.images.load(tekstur(png), check_existing=True)
    h = w * img.size[1] / img.size[0]
    ob = bidang(nama, w, h, loc, mat_tex("m_" + png, png, rough=0.8, alpha=True), rot=(-condong, 0, rotz), parent=parent)
    return ob


def piringan(nama, r, loc, m, parent=None, seg=64, z_up=True):
    """Cakram datar ber-UV (untuk muka jam, alat ukur)."""
    bm = bmesh.new()
    res = bmesh.ops.create_circle(bm, cap_ends=True, segments=seg, radius=r)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv = (l.vert.co.x / r * 0.5 + 0.5, l.vert.co.y / r * 0.5 + 0.5)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); ob.location = loc; me.materials.append(m)
    if parent: ob.parent = parent
    return ob


def kurva(nama, pts, r, m, parent=None, isi=True):
    cd = bpy.data.curves.new(nama, "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = r; cd.bevel_resolution = 3
    cd.use_fill_caps = True
    sp = cd.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    cd.bevel_factor_mapping_end = "SPLINE"
    ob = link(bpy.data.objects.new(nama, cd)); cd.materials.append(m)
    if parent: ob.parent = parent
    return ob


def jarum_pentul(nama, loc, warna="#d63a2a", parent=None, h=0.035):
    root = empty(nama, loc, parent)
    G(sphere(nama + "_kepala", 0.0055, (0, 0, h), mat("pentul_" + warna, warna, rough=0.3), parent=root), 0.0012)
    cyl(nama + "_batang", 0.0008, h, (0, 0, h / 2), mat("baja", "#cfd3d6", metal=1.0, rough=0.2), parent=root, bevel=0)
    return root


# ---------------------------------------------------------------- tangan pencerita
def tangan(nama, loc, rot=(0, 0, 0)):
    """Lengan + tangan kartun, menunjuk +X lokal. P['jari'] = pivot 4 jari, P['jempol']. Pegangan di P['genggam']."""
    root = empty(nama, loc); root.rotation_euler = rot
    G(cyl(nama + "_lengan", 0.034, 0.42, (-0.24, 0, 0), LENGAN, rot=(0, math.pi / 2, 0), r2=0.03, parent=root), 0.002)
    G(torus(nama + "_manset", 0.031, 0.006, (-0.03, 0, 0), LENGAN, rot=(0, math.pi / 2, 0), parent=root), 0.0015)
    wr = empty(nama + "_pergelangan", (0, 0, 0), root)
    G(cyl(nama + "_tgl", 0.022, 0.05, (0.0, 0, 0), KULIT, rot=(0, math.pi / 2, 0), parent=wr), 0.0015)
    G(sphere(nama + "_telapak", 1.0, (0.045, 0, 0), KULIT, scale=(0.046, 0.04, 0.017), seg=20, parent=wr), 0.0015)
    jari = []
    for i, (dy, ln) in enumerate(((0.027, 0.036), (0.009, 0.042), (-0.009, 0.040), (-0.026, 0.032))):
        pv = empty(f"{nama}_jari{i}", (0.083, dy, 0.0), wr)
        G(cyl(f"{nama}_ruas{i}a", 0.0085, ln * 0.55, (ln * 0.27, 0, 0), KULIT, rot=(0, math.pi / 2, 0), parent=pv), 0.0012)
        pv2 = empty(f"{nama}_jari{i}b", (ln * 0.55, 0, 0), pv)
        G(cyl(f"{nama}_ruas{i}b", 0.008, ln * 0.45, (ln * 0.2, 0, 0), KULIT, rot=(0, math.pi / 2, 0), parent=pv2), 0.0012)
        sphere(f"{nama}_ujung{i}", 0.008, (ln * 0.45, 0, 0), KULIT, parent=pv2)
        jari.append((pv, pv2))
    jp = empty(nama + "_jempol", (0.035, -0.036, -0.004), wr); jp.rotation_euler = (0, 0, -0.9)
    G(cyl(nama + "_jempol_m", 0.0095, 0.04, (0.018, 0, 0), KULIT, rot=(0, math.pi / 2, 0), parent=jp), 0.0012)
    sphere(nama + "_jempol_u", 0.0093, (0.038, 0, 0), KULIT, parent=jp)
    gg = empty(nama + "_genggam", (0.075, 0.0, -0.03), wr)
    return {"root": root, "wr": wr, "jari": jari, "jempol": jp, "genggam": gg}


def kepal(Tg, f, kuat=1.0, dur=6):
    """Jari menekuk (0 = terbuka, 1 = menggenggam)."""
    for pv, pv2 in Tg["jari"]:
        for ob, a in ((pv, 1.25), (pv2, 1.1)):
            ob.keyframe_insert("rotation_euler", index=1, frame=f)
            ob.rotation_euler.y = a * kuat; ob.keyframe_insert("rotation_euler", index=1, frame=f + dur)
    jp = Tg["jempol"]; jp.keyframe_insert("rotation_euler", frame=f)
    jp.rotation_euler = (0.6 * kuat, 0.5 * kuat, -0.9 + 0.5 * kuat); jp.keyframe_insert("rotation_euler", frame=f + dur)


def tempel(ob, induk):
    """Jadikan ob anak `induk` dengan posisi dunia tetap (frame sekarang)."""
    bpy.context.view_layer.update()
    mw = ob.matrix_world.copy(); ob.parent = induk; ob.matrix_parent_inverse = induk.matrix_world.inverted(); ob.matrix_world = mw


# ---------------------------------------------------------------- ruangan & meja
def ruangan():
    L = Langit("#2a1d14", "#2a2018", "#1a1410", 0.6)
    U.LANGIT = L
    box("lantai", (10, 10, 0.02), (0, 0, -0.01), mat_textured("lantai", "#4a2e1c", "#3a2214", "planks", 1.2, rough=0.6), bevel=0)
    # dinding belakang berpanel + rak buku + jendela
    DIND = mat_textured("dinding", "#5b4632", "#4a3826", "planks", 0.8, rough=0.8)
    box("dinding_blk", (8, 0.1, 3.2), (0, 2.3, 1.6), DIND, bevel=0)
    box("dinding_kiri", (0.1, 6, 3.2), (-3.2, 0, 1.6), DIND, bevel=0)
    rak = empty("rak", (-1.2, 2.05, 0))
    G(box("rak_badan", (2.2, 0.36, 2.2), (0, 0, 1.1), KAYU_GELAP, parent=rak, bevel=0.01), 0.004)
    BUKU = mat_tex("m_buku", "punggung_buku.png", rough=0.7)
    for k in range(5):
        z = 0.12 + k * 0.42
        box(f"rak_papan{k}", (2.1, 0.34, 0.03), (0, -0.01, z), KAYU_BINGKAI, parent=rak, bevel=0.004)
        bidang(f"rak_buku{k}", 2.05, 0.36, (0, -0.15, z + 0.2), BUKU, parent=rak)
    jend = empty("jendela", (1.5, 2.24, 1.55))
    G(box("jendela_bingkai", (1.2, 0.08, 1.4), (0, 0, 0), KAYU_BINGKAI, parent=jend, bevel=0.01), 0.004)
    LUAR = mat("luar_jendela", "#1d2a44", emit="#2c3f66", strength=0.6)
    OBJ["luar"] = LUAR
    box("jendela_kaca", (1.05, 0.02, 1.25), (0, 0.02, 0), LUAR, parent=jend, bevel=0)
    for x in (-0.0,):
        box("jendela_palang", (0.04, 0.04, 1.25), (x, -0.03, 0), KAYU_BINGKAI, parent=jend, bevel=0)
    box("jendela_palang2", (1.05, 0.04, 0.04), (0, -0.03, 0.1), KAYU_BINGKAI, parent=jend, bevel=0)
    TIRAI = mat_textured("tirai", "#6b2a22", "#4a1a14", "cloth", 14, rough=0.95)
    for sx in (-1, 1):
        for i in range(5):
            G(cyl(f"tirai{sx}{i}", 0.05, 1.7, (sx * (0.62 + i * 0.07), -0.12, 0.05), TIRAI, parent=jend), 0.004)
    # kursi di seberang meja
    kursi = empty("kursi", (0.25, 1.15, 0))
    G(box("kursi_dudukan", (0.48, 0.46, 0.05), (0, 0, 0.47), KAYU_GELAP, parent=kursi, bevel=0.01), 0.004)
    G(box("kursi_sandaran", (0.48, 0.05, 0.6), (0, 0.22, 0.8), KAYU_GELAP, parent=kursi, bevel=0.01), 0.004)
    for sx in (-0.2, 0.2):
        for sy in (-0.2, 0.2):
            box("kursi_kaki", (0.04, 0.04, 0.47), (sx, sy, 0.235), KAYU_GELAP, parent=kursi, bevel=0.004)
    # meja
    G(box("meja_atas", (3.0, 1.6, 0.07), (0, 0, TZ - 0.035), KAYU_MEJA, bevel=0.012), 0.004)
    G(box("meja_rok", (2.8, 1.4, 0.12), (0, 0, TZ - 0.13), KAYU_GELAP, bevel=0.006), 0.004)
    for sx in (-1.35, 1.35):
        for sy in (-0.7, 0.7):
            G(cyl("meja_kaki", 0.045, TZ - 0.07, (sx, sy, (TZ - 0.07) / 2), KAYU_GELAP, r2=0.035), 0.004)


def lampu_minyak(loc):
    root = empty("lampu_minyak", loc)
    G(cyl("lm_kaki", 0.07, 0.02, (0, 0, 0.01), KUNINGAN, parent=root), 0.002)
    G(cyl("lm_tangki", 0.06, 0.08, (0, 0, 0.06), KUNINGAN, r2=0.045, parent=root), 0.002)
    G(cyl("lm_leher", 0.025, 0.04, (0, 0, 0.12), KUNINGAN_TUA, parent=root), 0.002)
    sphere("lm_kaca", 1.0, (0, 0, 0.2), KACA, scale=(0.05, 0.05, 0.09), seg=24, parent=root)
    cyl("lm_cerobong", 0.022, 0.1, (0, 0, 0.31), KACA, parent=root, bevel=0)
    api = mat("api", "#ffcf7a", emit="#ffb44a", strength=40)
    OBJ["api"] = api
    sphere("lm_api", 1.0, (0, 0, 0.175), api, scale=(0.009, 0.009, 0.022), seg=12, parent=root)
    l = lampu("lampu_minyak_cahaya", "POINT", 60, "#ffb46a", (0, 0, 0.19), ukuran=0.02, parent=root)
    OBJ["lampu"] = l
    try: l.data.use_soft_falloff = False
    except Exception: pass
    return root


def pernak_pernik():
    """Benda kecil yang selalu ada (set penuh): tempat pena, botol tinta, kaca pembesar, buku bertumpuk, kompas."""
    G(cyl("cangkir_pena", 0.035, 0.1, M(-0.95, 0.62, 0.05), KUNINGAN_TUA), 0.002)
    for i, (dx, dy, c) in enumerate(((0.01, 0.0, "#1f2f4a"), (-0.012, 0.01, "#7a2a22"), (0.0, -0.012, "#2a2a2a"))):
        rod(f"pena{i}", M(-0.95 + dx, 0.62 + dy, 0.02), M(-0.95 + dx * 4, 0.62 + dy * 4, 0.19), 0.004, mat("pena" + c, c, rough=0.4))
    G(cyl("botol_tinta", 0.028, 0.05, M(-0.85, 0.66, 0.025), mat_alpha("tinta_kaca", "#2a3550", 0.7)), 0.0015)
    for i in range(4):
        G(box(f"buku_tumpuk{i}", (0.26 - i * 0.02, 0.19, 0.035), M(1.25, -0.62 + i * 0.004, 0.018 + i * 0.036),
              mat_textured(f"sampul{i}", ("#5a2a22", "#2f4a3a", "#3a3f5e", "#6b5a2a")[i], "#1a1410", "cloth", 20), rot=(0, 0, 0.1 * (i % 2 - 0.5)), bevel=0.004), 0.002)
    kp = empty("kaca_pembesar", M(0.62, 0.05, 0.006)); kp.rotation_euler = (0, 0, 0.6)
    G(torus("kp_bingkai", 0.045, 0.005, (0, 0, 0), KUNINGAN, parent=kp), 0.0015)
    cyl("kp_lensa", 0.044, 0.003, (0, 0, 0), KACA, parent=kp, bevel=0)
    G(cyl("kp_gagang", 0.008, 0.1, (0.095, 0, 0), KAYU_GELAP, rot=(0, math.pi / 2, 0), parent=kp), 0.0015)
    kps = empty("kompas", M(-0.2, -0.68, 0.0))
    G(cyl("kompas_badan", 0.04, 0.018, (0, 0, 0.009), KUNINGAN, parent=kps), 0.0015)
    piringan("kompas_muka", 0.034, (0, 0, 0.0185), mat("kompas_m", "#efe6cf", rough=0.6), parent=kps)
    box("kompas_jarum", (0.004, 0.05, 0.002), (0, 0, 0.02), MERAH, rot=(0, 0, 0.4), parent=kps, bevel=0)


# ---------------------------------------------------------------- jam saku
JAM = {}
# Varian jam saku (pemilik 2026-11-13: v1 terlalu silau, angka kurang terbaca, lompatan sudut 1a→1b bikin pusing).
# --jam v1 (default, render v1) | krem | atas | lampu — dipilih pemilik dari gambar cek Colab, lalu jadi default v2.
JAM_V = opt("--jam", "krem")   # pemilik pilih A · krem untuk v2 (2026-11-14); render v1 = --jam v1
JAM_MUKA = {"v1": ("muka_jam.png", 0.35), "krem": ("muka_jam_krem.png", 0.65), "atas": ("muka_jam_krem.png", 0.65),
            "lampu": ("muka_jam_tua.png", 0.7)}[JAM_V]
def jam_saku(loc):
    root = empty("jam", loc); root.rotation_euler = (0, 0, 0.25 if JAM_V == "v1" else 0.0)
    G(cyl("jam_badan", 0.032, 0.012, (0, 0, 0.006), KUNINGAN, parent=root, seg=48), 0.0012)
    G(torus("jam_bibir", 0.0305, 0.0022, (0, 0, 0.0122), KUNINGAN, parent=root, seg=48), 0.001)
    piringan("jam_muka", 0.0285, (0, 0, 0.0124), mat_tex("m_jam", JAM_MUKA[0], rough=JAM_MUKA[1]), parent=root)
    # mahkota & gelang di +Y (angka XII)
    G(cyl("jam_leher", 0.004, 0.006, (0, 0.034, 0.006), KUNINGAN, rot=(math.pi / 2, 0, 0), parent=root), 0.001)
    G(cyl("jam_mahkota", 0.0055, 0.004, (0, 0.039, 0.006), KUNINGAN_TUA, rot=(math.pi / 2, 0, 0), parent=root), 0.001)
    G(torus("jam_gelang", 0.008, 0.0015, (0, 0.047, 0.006), KUNINGAN, rot=(math.pi / 2, 0, 0), parent=root), 0.001)
    # tutup terbuka (engsel di −X) berdiri miring
    eng = empty("jam_engsel", (-0.032, 0, 0.012), root)
    eng.rotation_euler = (0, -1.95 if JAM_V == "v1" else -2.95, 0)      # varian: tutup rebah ke meja, tidak menghalangi kamera
    G(cyl("jam_tutup", 0.032, 0.004, (0.032, 0, 0.0), KUNINGAN, parent=eng, seg=48), 0.0012)
    cyl("jam_tutup_dalam", 0.029, 0.001, (0.032, 0, -0.0022), KUNINGAN_TUA, parent=eng, bevel=0)
    if JAM_V != "v1":   # tutup rebah tampak sebagai bulatan emas kabur di kiri layar → disembunyikan (jam saku muka terbuka)
        for o in eng.children: o.hide_render = True; o.hide_viewport = True
    # rantai berkelok
    for i in range(18):
        a = i * 0.32
        p = (0.006 * math.sin(a * 2) + 0.004 * i * 0.2, 0.055 + i * 0.0085, 0.003)
        torus(f"jam_rantai{i}", 0.0035, 0.0009, p, KUNINGAN, rot=(math.pi / 2 if i % 2 else 0, 0, a * 0.3), parent=root)
    # jarum (pivot di tengah, menunjuk +Y saat rotasi 0, berputar searah jarum jam = −Z)
    HITAM = mat("jarum", "#141210", rough=0.3, metal=0.4)
    for n, ln, w, z in (("jam", 0.0135, 0.0018, 0.0131), ("menit", 0.021, 0.0013, 0.0135)):
        pv = empty("jarum_" + n, (0, 0, z), root)
        box(f"jarum_{n}_b", (w, ln, 0.0004), (0, ln / 2 - 0.002, 0), HITAM, parent=pv, bevel=0)
        sphere(f"jarum_{n}_u", w * 0.9, (0, ln - 0.002, 0), HITAM, scale=(1, 2.2, 0.3), parent=pv)
        JAM[n] = pv
    pv = empty("jarum_detik", (0, -0.0151, 0.0129), root)                  # pusat sub-detik (tekstur: 270/512 jari-jari)
    box("jarum_detik_b", (0.0006, 0.0055, 0.0003), (0, 0.0022, 0), MERAH, parent=pv, bevel=0)
    cyl("jarum_detik_p", 0.0008, 0.0006, (0, 0, 0), HITAM, parent=pv, bevel=0)
    JAM["detik"] = pv
    cyl("jarum_poros", 0.0012, 0.001, (0, 0, 0.0139), KUNINGAN, parent=root, bevel=0)
    JAM["root"] = root
    return root


def setel_jam(f, detik_hari):
    """Kunci jarum di frame f untuk waktu (detik sejak tengah malam)."""
    h = (detik_hari / 3600.0) % 12; m = (detik_hari / 60.0) % 60; s = detik_hari % 60
    for n, ang in (("jam", -h / 12 * 2 * math.pi), ("menit", -m / 60 * 2 * math.pi), ("detik", -s / 60 * 2 * math.pi)):
        pv = JAM[n]; pv.rotation_euler = (0, 0, ang); pv.keyframe_insert("rotation_euler", index=2, frame=f)


def jalan_jam(f0, f1, t0, laju=1.0, tick=False):
    """Jam berjalan dari waktu t0 (detik hari) di f0 sampai f1. tick=True: jarum detik meloncat tiap 1/5 detik."""
    for f in range(f0, f1 + 1):
        t = t0 + (f - f0) / FPS * laju
        if tick: t = math.floor(t * 5) / 5
        setel_jam(f, t)


# ---------------------------------------------------------------- diorama relief
def diorama(nama, png, lebar, pusat, tinggi_maks=0.03, sub=(320, 220), rotz=0.0):
    meta = json.load(open(tekstur(png + ".json")))
    W_, H_ = meta["px"]; panjang = lebar * H_ / W_
    root = empty(nama, pusat); root.rotation_euler = (0, 0, rotz)
    me = bpy.data.meshes.new(nama + "_relief")
    bm = bmesh.new()
    bmesh.ops.create_grid(bm, x_segments=sub[0], y_segments=sub[1], size=0.5)
    uv = bm.loops.layers.uv.new()
    for f in bm.faces:
        for l in f.loops:
            l[uv].uv = (l.vert.co.x + 0.5, l.vert.co.y + 0.5)
    for v in bm.verts:
        v.co.x *= lebar; v.co.y *= panjang
    bm.to_mesh(me); bm.free()
    rel = link(bpy.data.objects.new(nama + "_relief", me)); rel.parent = root
    for p in me.polygons: p.use_smooth = True
    img = bpy.data.images.load(tekstur(png + "_tinggi.png"), check_existing=True)
    img.colorspace_settings.name = "Non-Color"
    tx = bpy.data.textures.new(nama + "_tinggi", "IMAGE"); tx.image = img; tx.extension = "EXTEND"
    md = rel.modifiers.new("relief", "DISPLACE"); md.texture = tx; md.texture_coords = "UV"; md.direction = "Z"
    mid = meta["pantai"] / 255.0
    md.mid_level = mid; md.strength = tinggi_maks / (1 - mid)
    me.materials.append(mat_tex("m_" + png, png + "_warna.png", rough=0.75))
    # air: bidang tembus pandang sedikit di atas garis pantai, dengan cincin gelombang (nilai R per frame)
    air, ring = mat_air(nama + "_air")
    a = bidang(nama + "_air", lebar, panjang, (0, 0, 0.0012), air, rot=(-math.pi / 2, 0, 0), parent=root)
    # bingkai kayu + alas
    t = 0.022
    for sx, sy, sz, loc in (((lebar + 2 * t), t, 0.05, (0, panjang / 2 + t / 2, -0.008)), ((lebar + 2 * t), t, 0.05, (0, -panjang / 2 - t / 2, -0.008)),
                            (t, panjang, 0.05, (lebar / 2 + t / 2, 0, -0.008)), (t, panjang, 0.05, (-lebar / 2 - t / 2, 0, -0.008))):
        G(box(nama + "_bingkai", (sx, sy, sz), loc, KAYU_BINGKAI, parent=root, bevel=0.003), 0.002)
    box(nama + "_alas", (lebar + 2 * t, panjang + 2 * t, 0.012), (0, 0, -0.027), KAYU_GELAP, parent=root, bevel=0.002)
    lon0, lon1 = meta["lon"]; lat0, lat1 = meta["lat"]
    def xy(lon, lat, z=0.0):
        return Vector(((lon - lon0) / (lon1 - lon0) * lebar - lebar / 2, (lat - lat0) / (lat1 - lat0) * panjang - panjang / 2, z))
    return {"root": root, "lebar": lebar, "panjang": panjang, "xy": xy, "air": a, "ring": ring, "relief": rel}


def mat_air(nama):
    """Air diorama: biru tembus pandang + riak (bump) + cincin gelombang putih di jarak R (meter, objek lokal) dari pusat C."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    for a_, v in (("surface_render_method", "DITHERED"), ("use_transparent_shadow", True)):
        try: setattr(m, a_, v)
        except Exception: pass
    b.inputs["Roughness"].default_value = 0.12
    tc = N.new("ShaderNodeTexCoord")
    # bidang() dibuat di bidang x–z lalu diputar: koordinat objek (x, z) = peta (x, y)
    sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs[0])
    C = N.new("ShaderNodeCombineXYZ"); C.label = "pusat"
    pos = N.new("ShaderNodeCombineXYZ"); L.new(sep.outputs["X"], pos.inputs["X"]); L.new(sep.outputs["Z"], pos.inputs["Y"])
    dist = N.new("ShaderNodeVectorMath"); dist.operation = "DISTANCE"; L.new(pos.outputs[0], dist.inputs[0]); L.new(C.outputs[0], dist.inputs[1])
    Rv = N.new("ShaderNodeValue"); Rv.label = "R"; Rv.outputs[0].default_value = -1.0
    Wv = N.new("ShaderNodeValue"); Wv.label = "lebar"; Wv.outputs[0].default_value = 0.012
    def cincin(geser, kuat):
        sub_ = N.new("ShaderNodeMath"); sub_.operation = "SUBTRACT"; L.new(dist.outputs["Value"], sub_.inputs[0]); L.new(Rv.outputs[0], sub_.inputs[1])
        ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(sub_.outputs[0], ad.inputs[0]); ad.inputs[1].default_value = geser
        ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; L.new(ad.outputs[0], ab.inputs[0])
        dv = N.new("ShaderNodeMath"); dv.operation = "DIVIDE"; L.new(ab.outputs[0], dv.inputs[0]); L.new(Wv.outputs[0], dv.inputs[1])
        inv = N.new("ShaderNodeMapRange"); L.new(dv.outputs[0], inv.inputs["Value"]); inv.inputs["From Min"].default_value = 0
        inv.inputs["From Max"].default_value = 1; inv.inputs["To Min"].default_value = kuat; inv.inputs["To Max"].default_value = 0
        return inv.outputs["Result"]
    r1 = cincin(0.0, 1.0); r2 = cincin(0.03, 0.6); r3 = cincin(0.06, 0.35)
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; L.new(r1, mx.inputs[0]); L.new(r2, mx.inputs[1])
    mx2 = N.new("ShaderNodeMath"); mx2.operation = "MAXIMUM"; L.new(mx.outputs[0], mx2.inputs[0]); L.new(r3, mx2.inputs[1])
    ring = mx2.outputs[0]
    col = N.new("ShaderNodeMix"); col.data_type = "RGBA"; L.new(ring, col.inputs["Factor"])
    col.inputs[6].default_value = (*lin("#4f9dc4"), 1); col.inputs[7].default_value = (*lin("#f2fbff"), 1)
    L.new(col.outputs[2], b.inputs["Base Color"])
    al = N.new("ShaderNodeMapRange"); L.new(ring, al.inputs["Value"]); al.inputs["To Min"].default_value = 0.32; al.inputs["To Max"].default_value = 1.0
    L.new(al.outputs["Result"], b.inputs["Alpha"])
    em = N.new("ShaderNodeMath"); em.operation = "MULTIPLY"; L.new(ring, em.inputs[0]); em.inputs[1].default_value = 0.6
    L.new(em.outputs[0], b.inputs["Emission Strength"]); b.inputs["Emission Color"].default_value = (*lin("#e8f6ff"), 1)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 60.0; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25; bp.inputs["Distance"].default_value = 0.002
    L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m, {"R": Rv.outputs[0], "C": C, "W": Wv.outputs[0]}


def krakatau_mini(nama, loc, s=1.0, parent=None, asap=False):
    """Pulau Krakatau tiga puncak (diperbesar ±2,5× agar terbaca): Rakata selatan, Danan tengah, Perboewatan utara."""
    root = empty(nama, loc, parent)
    HUT = mat_textured("hutan_mini", "#5f8f45", "#3f6f32", "cloth", 300, rough=0.85)
    PSR = mat("pasir_mini", "#d9c794", rough=0.9)
    G(sphere(nama + "_dasar", 1.0, (0, 0, -0.002 * s), PSR, scale=(0.017 * s, 0.036 * s, 0.004 * s), seg=24, parent=root), 0.0008)
    for n, y, r, h in (("rakata", -0.018, 0.016, 0.032), ("danan", 0.002, 0.013, 0.02), ("perbuwatan", 0.02, 0.009, 0.011)):
        G(cyl(f"{nama}_{n}", r * s, h * s, (0, y * s, h * s / 2), HUT, r2=r * s * 0.18, parent=root, seg=24, bevel=0.0015 * s), 0.0008)
    return root


def kapal_mini(nama, loc, s=1.0, parent=None, rotz=0.0):
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    G(sphere(nama + "_lambung", 1.0, (0, 0, 0.0015 * s), mat("mini_hitam", "#1f1f22", rough=0.4), scale=(0.016 * s, 0.0042 * s, 0.003 * s), seg=16,
             parent=root, cut=lambda c: c.z > 0.3), 0.0006)
    box(nama + "_dek", (0.03 * s, 0.007 * s, 0.0008 * s), (0, 0, 0.0024 * s), mat("mini_kayu", "#b07a48"), parent=root, bevel=0)
    box(nama + "_rumah", (0.009 * s, 0.005 * s, 0.003 * s), (0.002 * s, 0, 0.0042 * s), mat("mini_putih", "#efe9dc"), parent=root, bevel=0)
    cyl(nama + "_cerobong", 0.0016 * s, 0.006 * s, (-0.001 * s, 0, 0.007 * s), mat("mini_hitam", "#1f1f22"), parent=root, bevel=0)
    cyl(nama + "_cincin", 0.00165 * s, 0.0012 * s, (-0.001 * s, 0, 0.0088 * s), mat("mini_emas", "#c9a24a"), parent=root, bevel=0)
    for x in (-0.009, 0.01):
        cyl(nama + "_tiang", 0.0004 * s, 0.014 * s, (x * s, 0, 0.0095 * s), mat("mini_kayu", "#b07a48"), parent=root, bevel=0)
    return root


# ---------------------------------------------------------------- globe
GLOBE = {}
def globe(loc, r=0.16):
    root = empty("globe", loc)
    G(cyl("globe_kaki", 0.09, 0.025, (0, 0, 0.0125), KAYU_GELAP, parent=root), 0.002)
    G(cyl("globe_tiang", 0.012, 0.1, (0, 0, 0.07), KUNINGAN, parent=root), 0.002)
    poros = empty("globe_poros", (0, 0, 0.12 + r + 0.02), root); poros.rotation_euler = (0, math.radians(-23.4), 0)
    G(torus("globe_meridian", r + 0.012, 0.004, (0, 0, 0), KUNINGAN, rot=(math.pi / 2, 0, 0), parent=poros, seg=64), 0.0015)
    bola = empty("globe_bola", (0, 0, 0), poros)
    me = bpy.data.meshes.new("globe_bola_m")
    NU, NV = 96, 48
    verts, faces, uvs = [], [], []
    for j in range(NV + 1):
        la = -89.5 + 179.0 * j / NV
        for i in range(NU + 1):
            lo = -180 + 360.0 * i / NU
            verts.append((r * math.cos(math.radians(la)) * math.cos(math.radians(lo)), r * math.cos(math.radians(la)) * math.sin(math.radians(lo)),
                          r * math.sin(math.radians(la))))
    for j in range(NV):
        for i in range(NU):
            a = j * (NU + 1) + i
            faces.append((a, a + 1, a + NU + 2, a + NU + 1))
    me.from_pydata(verts, [], faces)
    uvl = me.uv_layers.new()
    for p in me.polygons:
        p.use_smooth = True
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; j, i = divmod(vi, NU + 1)
            uvl.data[li].uv = (i / NU, (j / NV) * (179.0 / 180.0) + 0.5 / 180.0)
    g = link(bpy.data.objects.new("globe_bola", me)); g.parent = bola
    me.materials.append(mat_tex("m_globe", "globe.png", rough=0.45))
    G(g, 0.002)
    # kulit gelombang (cincin pada jarak sudut THETA dari Krakatau)
    kulit = sphere("globe_gelombang", r * 1.006, (0, 0, 0), None, seg=64, parent=bola)
    kulit.data.materials.clear(); m, th = mat_cincin_bola("globe_gel_m", arah(105.42, -6.10))
    kulit.data.materials.append(m)
    GLOBE.update(root=root, poros=poros, bola=bola, r=r, theta=th, kulit=kulit)
    return root


def arah(lon, lat):
    return Vector((math.cos(math.radians(lat)) * math.cos(math.radians(lon)), math.cos(math.radians(lat)) * math.sin(math.radians(lon)),
                   math.sin(math.radians(lat))))


def mat_cincin_bola(nama, K):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N):
        if n.type != "OUTPUT_MATERIAL": N.remove(n)
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    try: m.surface_render_method = "BLENDED"
    except Exception: pass
    tc = N.new("ShaderNodeTexCoord")
    nrm = N.new("ShaderNodeVectorMath"); nrm.operation = "NORMALIZE"; L.new(tc.outputs["Object"], nrm.inputs[0])
    dt = N.new("ShaderNodeVectorMath"); dt.operation = "DOT_PRODUCT"; L.new(nrm.outputs[0], dt.inputs[0]); dt.inputs[1].default_value = K
    ac = N.new("ShaderNodeMath"); ac.operation = "ARCCOSINE"; L.new(dt.outputs["Value"], ac.inputs[0])
    Th = N.new("ShaderNodeValue"); Th.outputs[0].default_value = -1.0
    sb = N.new("ShaderNodeMath"); sb.operation = "SUBTRACT"; L.new(ac.outputs[0], sb.inputs[0]); L.new(Th.outputs[0], sb.inputs[1])
    ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; L.new(sb.outputs[0], ab.inputs[0])
    mr = N.new("ShaderNodeMapRange"); L.new(ab.outputs[0], mr.inputs["Value"]); mr.inputs["From Min"].default_value = 0.0
    mr.inputs["From Max"].default_value = 0.07; mr.inputs["To Min"].default_value = 1.0; mr.inputs["To Max"].default_value = 0.0
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*lin("#ffc04a"), 1); em.inputs["Strength"].default_value = 3.0
    tr = N.new("ShaderNodeBsdfTransparent")
    mx = N.new("ShaderNodeMixShader"); L.new(mr.outputs["Result"], mx.inputs["Fac"]); L.new(tr.outputs[0], mx.inputs[1]); L.new(em.outputs[0], mx.inputs[2])
    L.new(mx.outputs[0], out.inputs["Surface"])
    return m, Th.outputs[0]


# ---------------------------------------------------------------- barograf
BARO = {}
BARO_Z = 0.056 + 0.045                         # alas drum + tinggi garis dasar jejak (lokal barograf)
def barograf(loc, rotz=0.0):
    root = empty("barograf", loc); root.rotation_euler = (0, 0, rotz)
    G(box("baro_alas", (0.34, 0.18, 0.05), (0, 0, 0.025), KAYU_MEJA, parent=root, bevel=0.006), 0.002)
    G(box("baro_plat", (0.3, 0.15, 0.006), (0, 0, 0.053), KUNINGAN_TUA, parent=root, bevel=0.002), 0.0015)
    # drum kertas (sumbu Z), di kiri
    dr = empty("baro_drum", (-0.06, 0.0, 0.056), root)
    Rd, Hd = 0.045, 0.09
    bm = bmesh.new(); seg = 64
    ring_lo = [bm.verts.new((Rd * math.cos(2 * math.pi * i / seg), Rd * math.sin(2 * math.pi * i / seg), 0)) for i in range(seg + 1)]
    ring_hi = [bm.verts.new((Rd * math.cos(2 * math.pi * i / seg), Rd * math.sin(2 * math.pi * i / seg), Hd)) for i in range(seg + 1)]
    uv = bm.loops.layers.uv.new()
    for i in range(seg):
        f = bm.faces.new((ring_lo[i], ring_lo[i + 1], ring_hi[i + 1], ring_hi[i]))
        for l, (u, v) in zip(f.loops, ((i / seg, 0), ((i + 1) / seg, 0), ((i + 1) / seg, 1), (i / seg, 1))): l[uv].uv = (u * 3, v)
    me = bpy.data.meshes.new("baro_kertas"); bm.to_mesh(me); bm.free()
    kt = link(bpy.data.objects.new("baro_kertas", me)); kt.parent = dr; me.materials.append(mat_tex("m_grafik", "kertas_grafik.png", rough=0.8))
    for p in me.polygons: p.use_smooth = True
    G(cyl("baro_tutup_drum", Rd + 0.003, 0.006, (0, 0, Hd + 0.003), KUNINGAN, parent=dr), 0.0012)
    G(cyl("baro_kaki_drum", Rd + 0.004, 0.006, (0, 0, 0.003), KUNINGAN, parent=dr), 0.0012)
    # jejak pena: kurva di permukaan drum (lokal), digambar maju dengan bevel_factor_end
    BARO.update(root=root, drum=dr, R=Rd, H=Hd)
    # kotak kapsul aneroid (tumpukan cakram) + lengan pena
    for k in range(5):
        G(cyl(f"baro_kapsul{k}", 0.04, 0.008, (0.08, 0.0, 0.062 + k * 0.01), KUNINGAN, parent=root), 0.0012)
    rod("baro_tiang", (0.08, 0, 0.11), (0.08, 0, 0.15), 0.004, KUNINGAN_TUA, parent=root)
    lg = empty("baro_lengan", (0.08, -0.0, BARO_Z), root)          # ujung pena = drum depan (−0.06, −0.0465), tinggi jejak
    rod("baro_lengan_b", (0, 0, 0.02), (-0.14, -0.048, 0.0), 0.0018, KUNINGAN, parent=lg)
    G(cyl("baro_pena", 0.0028, 0.01, (-0.14, -0.0505, 0.0), mat("pena_ungu", "#4a2a7a", rough=0.3), rot=(math.pi / 2, 0, 0), parent=lg), 0.001)
    BARO["lengan"] = lg
    # sangkar kaca di atasnya (bingkai kuningan tanpa kaca agar tak memantul)
    for sx in (-0.16, 0.16):
        for sy in (-0.08, 0.08):
            rod("baro_rangka", (sx, sy, 0.056), (sx, sy, 0.2), 0.0025, KUNINGAN, parent=root)
    for sy in (-0.08, 0.08):
        rod("baro_rangka_a", (-0.16, sy, 0.2), (0.16, sy, 0.2), 0.0025, KUNINGAN, parent=root)
    return root


# ---------------------------------------------------------------- botol soda, penampang gunung, alat suara
def botol_soda(loc):
    root = empty("soda", loc)
    G(cyl("soda_badan", 0.032, 0.15, (0, 0, 0.075), KACA_HIJAU, parent=root, seg=32), 0.0015)
    G(cyl("soda_bahu", 0.032, 0.05, (0, 0, 0.175), KACA_HIJAU, r2=0.014, parent=root, seg=32, bevel=0), 0.0015)
    G(cyl("soda_leher", 0.0135, 0.045, (0, 0, 0.222), KACA_HIJAU, parent=root, seg=24), 0.0012)
    cyl("soda_isi", 0.029, 0.165, (0, 0, 0.085), mat_alpha("soda_air", "#d8e6c0", 0.5), parent=root, bevel=0)
    tt = empty("soda_tutup", (0, 0, 0.246), root)
    G(cyl("soda_tutup_m", 0.015, 0.008, (0, 0, 0), mat("tutup_besi", "#b8b0a0", rough=0.3, metal=0.9), parent=tt), 0.001)
    lb = bpy.data.images.load(tekstur("label_soda.png"), check_existing=True)
    # label melingkar: silinder ber-UV
    bm = bmesh.new(); seg = 48; rr = 0.0325; hh = 0.06
    lo = [bm.verts.new((rr * math.cos(2 * math.pi * i / seg), rr * math.sin(2 * math.pi * i / seg), 0)) for i in range(seg + 1)]
    hi = [bm.verts.new((rr * math.cos(2 * math.pi * i / seg), rr * math.sin(2 * math.pi * i / seg), hh)) for i in range(seg + 1)]
    uv = bm.loops.layers.uv.new()
    for i in range(seg // 2):                                    # label hanya separuh depan
        k = i + seg // 2 + seg // 4
        a, b_ = k % seg, (k + 1) % seg
        f = bm.faces.new((lo[a], lo[b_ if b_ else seg], hi[b_ if b_ else seg], hi[a]))
        for l, (u, v) in zip(f.loops, ((1 - i / (seg // 2), 0), (1 - (i + 1) / (seg // 2), 0), (1 - (i + 1) / (seg // 2), 1), (1 - i / (seg // 2), 1))): l[uv].uv = (u, v)
    me = bpy.data.meshes.new("soda_label"); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new("soda_label", me)); ob.parent = root; ob.location = (0, 0, 0.05)
    me.materials.append(mat_tex("m_label_soda", "label_soda.png", rough=0.7))
    for p in me.polygons: p.use_smooth = True
    OBJ["soda"] = root; OBJ["soda_tutup"] = tt
    return root


PENAMPANG = {}
def penampang(loc):
    """Kotak kaca: potongan melintang gunung (lapisan tanah, kerucut, laut di kiri-kanan, kantong magma)."""
    root = empty("penampang", loc)
    W_, D_, H_ = 0.42, 0.1, 0.3
    G(box("pn_alas", (W_ + 0.03, D_ + 0.03, 0.02), (0, 0, 0.01), KAYU_GELAP, parent=root, bevel=0.003), 0.002)
    for sx in (-1, 1):
        G(box("pn_tiang", (0.012, D_ + 0.012, H_), (sx * (W_ / 2 + 0.006), 0, 0.02 + H_ / 2), KAYU_BINGKAI, parent=root, bevel=0.002), 0.0015)
    G(box("pn_atas", (W_ + 0.024, D_ + 0.012, 0.012), (0, 0, 0.02 + H_ + 0.006), KAYU_BINGKAI, parent=root, bevel=0.002), 0.0015)
    box("pn_belakang", (W_, 0.004, H_), (0, D_ / 2, 0.02 + H_ / 2), mat("pn_langit", "#9cb8cf", rough=0.9), parent=root, bevel=0)
    z0 = 0.02
    LAP = [("#6b4a32", 0.05), ("#8a6a44", 0.04), ("#5a3f2a", 0.045), ("#7a5a3a", 0.035)]
    z = z0
    for i, (c, h) in enumerate(LAP):
        G(box(f"pn_lapis{i}", (W_, D_ * 0.9, h), (0, 0, z + h / 2), mat_textured(f"lapis{i}", c, "#3a2a1a", "cloth", 18, rough=0.95), parent=root, bevel=0), 0.0012)
        z += h
    dasar_laut = z                                                    # ±0.19
    # laut kiri & kanan
    LAUT = mat_alpha("pn_laut", "#3f86b8", 0.75, rough=0.1)
    for sx in (-1, 1):
        box("pn_laut", (0.12, D_ * 0.9, 0.05), (sx * 0.15, 0, dasar_laut + 0.025), LAUT, parent=root, bevel=0)
    # kerucut gunung = prisma dari profil 2D (diekstrusi ke Y)
    prof = [(-0.1, 0), (-0.035, 0.085), (-0.012, 0.09), (0.012, 0.09), (0.035, 0.085), (0.1, 0)]
    bm = bmesh.new()
    fr = [bm.verts.new((x, -D_ * 0.45, zz)) for x, zz in prof]; bk = [bm.verts.new((x, D_ * 0.45, zz)) for x, zz in prof]
    bm.faces.new(fr); bm.faces.new(bk[::-1])
    for i in range(len(prof) - 1): bm.faces.new((fr[i], fr[i + 1], bk[i + 1], bk[i]))
    bm.faces.new((fr[-1], fr[0], bk[0], bk[-1]))
    me = bpy.data.meshes.new("pn_kerucut"); bm.to_mesh(me); bm.free()
    kc = link(bpy.data.objects.new("pn_kerucut", me)); kc.parent = root; kc.location = (0, 0, dasar_laut)
    me.materials.append(mat_textured("pn_gunung", "#4f6b3a", "#3a4f2a", "cloth", 20, rough=0.9)); G(kc, 0.0015)
    # rongga (gelap) + magma (menyusut) + saluran
    RONGGA = mat("pn_rongga", "#1a0f0a", rough=1)
    # potongan melintang = semua dilukis di bidang depan (y = −0.045): cakram tipis di depan lapisan
    yd = -D_ * 0.45
    rg = sphere("pn_rongga", 1.0, (0, yd - 0.0008, dasar_laut - 0.06), RONGGA, scale=(0.085, 0.001, 0.04), seg=32, parent=root)
    MAG = mat("pn_magma_m", "#ff6a1f", emit="#ff5a10", strength=6)
    mg = sphere("pn_magma", 1.0, (0, yd - 0.0014, dasar_laut - 0.06), MAG, scale=(0.08, 0.001, 0.037), seg=32, parent=root)
    sal = box("pn_saluran", (0.014, 0.001, 0.11), (0, yd - 0.0014, dasar_laut + 0.03), MAG, parent=root, bevel=0)
    # air laut yang masuk (biru, tumbuh dari atas) + uap
    am = sphere("pn_air_masuk", 1.0, (0, yd - 0.002, dasar_laut - 0.045), mat("pn_air_m", "#3f86b8", rough=0.1, emit="#5fa8d8", strength=0.4),
                scale=(0.07, 0.001, 0.03), seg=32, parent=root)
    uap = []
    UAP = mat("pn_uap", "#f4f4f2", rough=0.9, emit="#ffffff", strength=0.3)
    for i in range(12):
        uap.append(G(sphere(f"pn_uap{i}", 0.025 + 0.01 * (i % 3), (R.uniform(-0.03, 0.03), yd - 0.02, dasar_laut + 0.1), UAP, seg=16, parent=root), 0.0015))
    PENAMPANG.update(root=root, kerucut=kc, magma=mg, rongga=rg, saluran=sal, air=am, uap=uap, dasar=dasar_laut)
    return root


def alat_suara(loc):
    root = empty("alat_suara", loc)
    # terompet telinga kuningan (mulut lebar ke −X)
    tr = empty("terompet", (0.0, 0.0, 0.03), root); tr.rotation_euler = (0, 0, 0.3)
    G(cyl("terompet_corong", 0.05, 0.12, (-0.06, 0, 0), KUNINGAN, rot=(0, math.pi / 2, 0), r2=0.012, parent=tr, seg=32), 0.0015)
    G(torus("terompet_bibir", 0.05, 0.004, (-0.12, 0, 0), KUNINGAN, rot=(0, math.pi / 2, 0), parent=tr), 0.0012)
    rod("terompet_selang", (0.0, 0, 0), (0.09, 0.03, -0.02), 0.009, KUNINGAN_TUA, parent=tr)
    G(sphere("terompet_ujung", 0.012, (0.095, 0.032, -0.02), KUNINGAN, parent=tr), 0.0012)
    # garpu tala
    gt = empty("garpu_tala", (0.16, 0.09, 0.004), root); gt.rotation_euler = (0, 0, -0.5)
    BAJA = mat("baja_tala", "#c9ccd0", rough=0.25, metal=1.0)
    G(cyl("tala_gagang", 0.005, 0.07, (-0.05, 0, 0.005), BAJA, rot=(0, math.pi / 2, 0), parent=gt), 0.0012)
    for sy in (-0.012, 0.012):
        G(box("tala_cabang", (0.09, 0.006, 0.008), (0.03, sy, 0.005), BAJA, parent=gt, bevel=0.002), 0.0012)
    box("tala_u", (0.008, 0.03, 0.008), (-0.015, 0, 0.005), BAJA, parent=gt, bevel=0.002)
    # alat ukur tekanan, jarum mentok
    gg = empty("pengukur", (-0.15, 0.06, 0.0), root)
    G(cyl("ukur_badan", 0.055, 0.03, (0, 0, 0.055), KUNINGAN, rot=(math.pi / 2 - 0.35, 0, 0), parent=gg), 0.0015)
    muka = piringan("ukur_muka", 0.048, (0, 0, 0), mat("ukur_m", "#f1ead6", rough=0.5), parent=gg)
    muka.location = (0, -0.0155 * math.cos(0.35) * 1.0, 0.055 + 0.0155 * math.sin(0.35)); muka.rotation_euler = (math.pi / 2 - 0.35, 0, 0)
    for k in range(11):
        a = math.radians(225 - k * 27)
        t_ = box(f"ukur_garis{k}", (0.0015, 0.008, 0.0005), (0.038 * math.cos(a), 0.038 * math.sin(a), 0.001), mat("tinta", "#2a2420"), rot=(0, 0, a - math.pi / 2), parent=muka, bevel=0)
    jr = empty("ukur_jarum", (0, 0, 0.002), muka); jr.rotation_euler = (0, 0, math.radians(-40) - math.pi / 2)
    box("ukur_jarum_b", (0.0018, 0.04, 0.0006), (0, 0.016, 0), MERAH, parent=jr, bevel=0)
    G(cyl("ukur_kaki", 0.03, 0.02, (0, 0, 0.01), KAYU_GELAP, parent=gg), 0.0012)
    OBJ["ukur_jarum"] = jr
    return root


# ---------------------------------------------------------------- bangun
D1 = D2 = DP = None
def bangun():
    global D1, D2, DP
    ruangan(); lampu_minyak(M(-0.12, 0.6)); pernak_pernik()
    # cahaya isi (dingin, lemah) + pinggir hangat
    k = lampu("kunci_hangat", "AREA", 220, "#ffe6c8", (-0.7, -1.5, 2.3), ukuran=1.4); arahkan(k, (0, -0.1, TZ))
    a = lampu("isi_dingin", "AREA", 110, "#a9bce0", (1.7, -1.9, 1.7), ukuran=2.5); arahkan(a, (0, 0, TZ))
    b = lampu("pinggir_hangat", "AREA", 70, "#ffc890", (1.8, 1.8, 1.9), ukuran=1.5); arahkan(b, (0, 0, TZ))
    OBJ["isi"] = a; OBJ["kunci"] = k
    scn.view_settings.exposure = 0.2
    jam_saku(M(-0.42, -0.42))
    D1 = diorama("samudra", "relief_samudra", 1.15, M(-0.78, 0.22, 0.03), tinggi_maks=0.022)
    D2 = diorama("selat", "relief_selat", 0.82, M(0.42, 0.26, 0.03), tinggi_maks=0.03)
    globe(M(1.18, 0.42))
    barograf(M(1.08, -0.2), rotz=-0.15)
    botol_soda(M(0.78, -0.5))
    penampang(M(-1.12, -0.38))
    alat_suara(M(-0.62, -0.55))
    isi_diorama()
    kertas_kertas()
    for fn in SHOT_FN:
        fn()


def isi_diorama():
    # --- samudra: pentul di Krakatau, Rodrigues, Sabang, Merauke + dua benang + label
    xy = D1["xy"]; rt = D1["root"]
    P = {}
    for n, lo, la, c in (("krakatau", 105.42, -6.10, "#d63a2a"), ("rodrigues", 63.42, -19.72, "#d63a2a"),
                         ("sabang", 95.32, 5.89, "#2a5ad6"), ("merauke", 140.40, -8.49, "#2a5ad6")):
        P[n] = jarum_pentul("pentul_" + n, xy(lo, la, 0.002), c, parent=rt, h=0.04)
    def benang(nama, a, b, m):
        p0 = xy(*a, 0.042); p1 = xy(*b, 0.042)
        pts = [tuple(p0.lerp(p1, i / 60) + Vector((0, 0, -0.004 * math.sin(math.pi * i / 60)))) for i in range(61)]
        return kurva(nama, pts, 0.0011, m, parent=rt)
    OBJ["benang1"] = benang("benang_rodrigues", (105.42, -6.10), (63.42, -19.72), MERAH)
    OBJ["benang2"] = benang("benang_sabang", (95.32, 5.89), (140.40, -8.49), BIRU)
    t1 = tag_berdiri("tag_4800", "tag_4800.png", 0.11, xy(84.0, -16.0, 0.03), rotz=0.0, parent=rt)
    t2 = tag_berdiri("tag_sabang", "tag_sabang.png", 0.11, xy(120.0, 3.5, 0.03), rotz=0.0, parent=rt)
    OBJ["tag_4800"] = t1; OBJ["tag_sabang"] = t2
    # --- selat: Krakatau mini, pulau Sertung & Panjang, kapal mini di Teluk Lampung, label Kepulauan Seribu
    xy2 = D2["xy"]; r2 = D2["root"]
    OBJ["krakatau_mini"] = krakatau_mini("krakatau_mini", xy2(105.42, -6.12, -0.003), s=1.0, parent=r2)
    PSR = mat_textured("hutan_mini", "#5f8f45", "#3f6f32", "cloth", 300)
    for n, lo, la, sx, sy in (("sertung", 105.35, -6.08, 0.006, 0.012), ("panjang", 105.47, -6.08, 0.004, 0.01)):
        G(sphere("pulau_" + n, 1.0, xy2(lo, la, -0.001), PSR, scale=(sx, sy, 0.003), seg=16, parent=r2), 0.0008)
    OBJ["kapal_mini"] = kapal_mini("kapal_mini", xy2(105.30, -5.58, 0.0012), s=1.0, parent=r2, rotz=0.5)
    OBJ["tag_seribu"] = tag_berdiri("tag_seribu", "tag_seribu.png", 0.09, xy2(106.62, -5.48, 0.02), rotz=0.0, parent=r2)
    D2["ring"]["C"].inputs["X"].default_value = xy2(105.42, -6.12).x
    D2["ring"]["C"].inputs["Y"].default_value = xy2(105.42, -6.12).y


def kertas_kertas():
    """Kertas per shot (hanya tampil di shot-nya, agar bingkai tiap shot bersih)."""
    K_ = {}
    K_["310"] = kertas_datar("k_catatan", "catatan_310.png", 0.17, M(0.22, -0.42, 0.0015), rotz=0.08)
    mm = mat_tex("m_catatan_merah", "catatan_merah.png", rough=0.8, alpha=True)
    K_["merah"] = bidang("k_merah", 0.17, 0.17 * 640 / 900, M(0.22, -0.42, 0.0022), mm, rot=(-math.pi / 2, 0, 0.08))
    for i in range(3):
        K_[f"lap{i}"] = kertas_datar(f"k_laporan{i}", f"laporan_{i + 1}.png", 0.21, M(0.24 + i * 0.006, -0.36 - i * 0.004, 0.002 + (2 - i) * 0.0008),
                                     rotz=0.05 * (i - 1))
    for i in range(6):
        K_[f"surat{i}"] = kertas_datar(f"k_surat{i}", f"surat_{i}.png", 0.17, M(-0.05 + i * 0.13, -0.38 + 0.03 * math.sin(i * 1.7), 0.002 + i * 0.0006),
                                       rotz=0.18 * math.sin(i * 2.1))
    K_["jurnal"] = kertas_datar("k_jurnal", "jurnal.png", 0.22, M(0.28, -0.38, 0.002), rotz=-0.06)
    # buku kapal terbuka (balok buku + halaman)
    bk = empty("buku_kapal", M(0.05, -0.42, 0.0)); bk.rotation_euler = (0, 0, 0.06)
    G(box("bk_sampul", (0.42, 0.28, 0.012), (0, 0, 0.006), mat_textured("bk_kulit", "#4a2a1a", "#2a170d", "cloth", 25), parent=bk, bevel=0.003), 0.0015)
    G(box("bk_isi", (0.4, 0.26, 0.012), (0, 0, 0.018), PUTIH, parent=bk, bevel=0.004), 0.0012)
    pg = kertas_datar("bk_halaman", "buku_kapal.png", 0.4, (0, 0, 0.0245), parent=bk)
    K_["buku"] = bk
    K_["morris"] = kertas_datar("k_morris", "peta_morris.png", 0.34, M(0.42, -0.4, 0.0025), rotz=-0.12)
    OBJ["kertas"] = K_
    # potongan kertas berdiri (10d, 22b) di depan tengah, di atas balok kayu kecil
    pk = empty("potongan", M(-0.05, -0.38))
    OBJ["potongan"] = pk
    def berdiri(nama, png, h, x, parent):
        img = bpy.data.images.load(tekstur(png), check_existing=True); w = h * img.size[0] / img.size[1]
        ob = bidang(nama, w, h, (x, 0, 0.012 + h / 2), mat_tex("m_" + png, png, rough=0.85, alpha=True), parent=parent)
        G(box(nama + "_kaki", (w * 0.6, 0.03, 0.012), (x, 0.0, 0.006), KAYU_BINGKAI, parent=parent, bevel=0.002), 0.0012)
        return ob
    p10 = empty("potongan_10d", (0, 0, 0), pk); OBJ["p10"] = p10
    abu = berdiri("pot_abu", "potong_abu.png", 0.3, 0.07, p10)
    for k in range(3):
        img = bpy.data.images.load(tekstur("potong_everest.png"), check_existing=True)
        h = 0.1; w = h * img.size[0] / img.size[1]
        bidang(f"pot_everest{k}", w, h, (-0.07, 0.002 * k, 0.012 + h / 2 + k * h * 0.98), mat_tex("m_potong_everest.png", "potong_everest.png", alpha=True), parent=p10)
    G(box("pot_everest_kaki", (0.06, 0.03, 0.012), (-0.07, 0, 0.006), KAYU_BINGKAI, parent=p10, bevel=0.002), 0.0012)
    OBJ["tag_27"] = tag_berdiri("tag_27km", "tag_27km.png", 0.08, (0.17, -0.02, 0.05), parent=p10, condong=0.2)
    p22 = empty("potongan_22b", (0, 0, 0), pk); OBJ["p22"] = p22
    berdiri("pot_gelombang", "potong_gelombang.png", 0.2, -0.08, p22)
    berdiri("pot_gedung", "potong_gedung.png", 0.2, 0.08, p22)
    OBJ["tag_30"] = tag_berdiri("tag_30m", "tag_30m.png", 0.08, (0.2, -0.02, 0.05), parent=p22, condong=0.2)
    # diorama pulau Anak Krakatau (38a)
    pl = empty("diorama_pulau", M(0.05, -0.36, 0.0)); OBJ["pulau"] = pl
    G(box("dp_alas", (0.36, 0.26, 0.02), (0, 0, 0.01), KAYU_BINGKAI, parent=pl, bevel=0.003), 0.0015)
    box("dp_laut", (0.33, 0.23, 0.004), (0, 0, 0.022), mat("dp_laut_m", "#3f86b8", rough=0.15), parent=pl, bevel=0)
    HUT = mat_textured("hutan_mini", "#5f8f45", "#3f6f32", "cloth", 300)
    TEB = mat("tebing", "#7a6650", rough=0.9)
    def sabit(nama, cx, cy, R_, lebar, h, a0, a1, tebing_dalam=True):
        """Pulau sabit (sisa dinding kaldera): busur dari sudut a0..a1, tebing curam ke arah dalam."""
        bm = bmesh.new(); n = 24
        luar = []; dalam = []; atas = []
        for i in range(n + 1):
            t = a0 + (a1 - a0) * i / n; tp = math.sin(math.pi * i / n) ** 0.5
            luar.append(bm.verts.new((cx + (R_ + lebar) * math.cos(t), cy + (R_ + lebar) * math.sin(t), 0.0)))
            atas.append(bm.verts.new((cx + (R_ + lebar * 0.25) * math.cos(t), cy + (R_ + lebar * 0.25) * math.sin(t), h * tp)))
            dalam.append(bm.verts.new((cx + R_ * math.cos(t), cy + R_ * math.sin(t), 0.0)))
        for i in range(n):
            bm.faces.new((luar[i], luar[i + 1], atas[i + 1], atas[i]))
            bm.faces.new((atas[i], atas[i + 1], dalam[i + 1], dalam[i]))
        me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
        ob = link(bpy.data.objects.new(nama, me)); ob.parent = pl; ob.location = (0, 0, 0.022)
        me.materials.append(HUT); me.materials.append(TEB)
        for p in me.polygons:
            p.use_smooth = True; p.material_index = 1 if (p.index % 2 == 1 and tebing_dalam) else 0
        return G(ob, 0.0012)
    sabit("dp_rakata", 0.0, 0.0, 0.085, 0.04, 0.045, math.radians(200), math.radians(330))
    sabit("dp_sertung", 0.0, 0.0, 0.1, 0.022, 0.014, math.radians(110), math.radians(185))
    sabit("dp_panjang", 0.0, 0.0, 0.095, 0.018, 0.012, math.radians(20), math.radians(80))
    ak = empty("dp_anak", (0.0, 0.0, 0.022), pl); OBJ["anak"] = ak
    G(cyl("dp_anak_kerucut", 0.032, 0.03, (0, 0, 0.015), mat("ak_abu", "#4a4440", rough=0.95), r2=0.008, parent=ak), 0.0012)
    lahar = empty("dp_lahar", (0.02, -0.01, 0.0), ak); OBJ["lahar"] = lahar
    G(sphere("dp_lahar_m", 1.0, (0.018, -0.012, 0.0), mat("lahar_baru", "#2e2a28", rough=0.9, emit="#ff5a1a", strength=0.25),
             scale=(0.03, 0.022, 0.005), seg=20, parent=lahar), 0.0012)
    OBJ["tag_ha"] = tag_berdiri("tag_hektare", "tag_hektare.png", 0.08, (0.11, -0.09, 0.05), parent=pl, condong=0.25)
    # tampil hanya di shot-nya
    for key, shots in (("310", ("17a", "17c")), ("merah", ("17c",)), ("lap0", ("17d",)), ("lap1", ("17d",)), ("lap2", ("17d",)),
                       ("jurnal", ("34c",)), ("buku", ("39a",)), ("morris", ("39a",))):
        tampak_shot(K_[key], shots)
    for i in range(6):
        tampak_shot(K_[f"surat{i}"], ("17f", "39a") if i in (0, 1) else ("17f",))
    tampak_shot(p10, ("10d",)); tampak_shot(p22, ("22b",)); tampak_shot(pl, ("38a",))


# ================================================================ shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


def jam_pos():
    bpy.context.view_layer.update(); return JAM["root"].matrix_world.translation.copy()


T_1002 = 10 * 3600 + 2 * 60


KAM_JAM = {"krem": ((0.012, -0.13, 0.16), (0.008, -0.085, 0.11), 60, 8.0),      # kamera jam saku varian v2: (awal, akhir, lensa, f-stop)
           "atas": ((0.0, -0.045, 0.21), (0.0, -0.032, 0.15), 50, 11.0),
           "lampu": ((0.06, -0.32, 0.15), (0.045, -0.24, 0.115), 85, 5.6)}


@shot
def s_1():
    """1a jam mendekati 10.02 · 1b jarum menyentuh 10.02 → getar, layar memutih, hening."""
    a, b, _ = RANGE["1a"]; a2, b2, _ = RANGE["1b"]
    sentuh = K("1b", "dua")                                   # "Pukul sepuluh lewat dua menit"
    t0 = T_1002 - (sentuh - a) / FPS
    jalan_jam(a, sentuh, t0, tick=True)
    setel_jam(b2, T_1002)
    w = jam_pos()
    if JAM_V == "v1":
        cam("1a", tuple(w + Vector((0.02, -0.16, 0.12))), tuple(w + Vector((0, 0.004, 0.006))), 60,
            keys_loc=[(1.0, tuple(w + Vector((0.012, -0.115, 0.09))))], dof=(JAM["root"], 2.8), goyang=0.0008)
        c, r_, t_ = cam("1b", tuple(w + Vector((-0.05, -0.07, 0.12))), tuple(w + Vector((0, 0.002, 0.006))), 60, dof=(JAM["root"], 2.8), goyang=0.0006)
    else:
        # satu sudut saja: 1b melanjutkan posisi akhir 1a (tanpa lompatan sudut), ruang tajam lebih dalam (angka terbaca)
        a0, a1, lens, fs = KAM_JAM[JAM_V]
        tg = tuple(w + Vector((0, 0.0, 0.0125)))
        cam("1a", tuple(w + Vector(a0)), tg, lens, keys_loc=[(1.0, tuple(w + Vector(a1)))], dof=(JAM["root"], fs), goyang=0.0005)
        c, r_, t_ = cam("1b", tuple(w + Vector(a1)), tg, lens, dof=(JAM["root"], fs), goyang=0.0004)
    # jam bergetar saat menyentuh, lalu cahaya memutih memenuhi layar
    rt = JAM["root"]; p0 = rt.location.copy()
    for k in range(0, 14):
        rt.location = p0 + Vector((0.0012 * math.sin(k * 2.9), 0.0012 * math.cos(k * 3.7), 0)) * (1 - k / 14)
        rt.keyframe_insert("location", frame=sentuh + k)
    rt.location = p0; rt.keyframe_insert("location", frame=sentuh - 1); rt.keyframe_insert("location", frame=sentuh + 14)
    getar(c, sentuh, 0.012, 10)
    vs = scn.view_settings
    ev = vs.exposure
    e1 = ev - (0.5 if JAM_V == "lampu" else 0.25 if JAM_V != "v1" else 0.0)   # varian: muka jam tidak terbakar
    kunci(vs, "exposure", [(1, e1), (sentuh + 2, e1), (sentuh + 9, 7.0), (b2, 7.0), (b2 + 1, ev)])


@shot
def s_13_15_39():
    # 13a: 05.30
    a, b, _ = RANGE["13a"]
    t530 = K("13a", "setengah enam")
    jalan_jam(a, b, 5 * 3600 + 30 * 60 - (t530 - a) / FPS, tick=True)
    w = jam_pos()
    cam("13a", tuple(w + Vector((0.11, -0.09, 0.14))), tuple(w + Vector((0, 0, 0.006))), 60, dof=(JAM["root"], 2.8), goyang=0.0007,
        keys_loc=[(1.0, tuple(w + Vector((0.097, -0.079, 0.125))))])
    # 15a: menuju 10.02, detak melambat (berhenti tepat sebelum 16a)
    a, b, _ = RANGE["15a"]
    for f in range(a, b + 1):
        u = (f - a) / max(1, b - a)
        t = T_1002 - 4.0 + 3.9 * (1 - (1 - u) ** 2)              # 10.01.56 → 10.01.59,9 melambat
        setel_jam(f, math.floor(t * 5) / 5)
    if JAM_V != "v1":
        a0, a1, lens, fs = KAM_JAM[JAM_V]; tg = tuple(w + Vector((0, 0.0, 0.0125)))
    if JAM_V == "v1":
        cam("15a", tuple(w + Vector((0.0, -0.12, 0.11))), tuple(w + Vector((0, 0.002, 0.006))), 60, dof=(JAM["root"], 2.8), goyang=0.0005)
    else:   # v2: sudut & ketajaman sama dengan pembuka (varian pilihan pemilik), dorong pelan → tidak beku, angka terbaca
        cam("15a", tuple(w + Vector(a0)), tg, lens, keys_loc=[(1.0, tuple(w + Vector(a1)))], dof=(JAM["root"], fs), goyang=0.0005)
    # 39b–akhir: 10.02 lalu berjalan; cahaya meredup di 39c; layar akhir gelap tenang
    a, b, _ = RANGE["39b"]; a3, b3, _ = RANGE["akhir"]
    jalan_jam(a, b3, T_1002, tick=True)
    if JAM_V == "v1":
        cam("39b", tuple(w + Vector((0.09, -0.14, 0.12))), tuple(w + Vector((0, 0.002, 0.006))), 60, dof=(JAM["root"], 2.8), goyang=0.0005,
            keys_loc=[(1.0, tuple(w + Vector((0.07, -0.11, 0.095))))])
        cam("39c", tuple(w + Vector((0.065, -0.105, 0.09))), tuple(w + Vector((0, 0.002, 0.006))), 60, dof=(JAM["root"], 2.8), goyang=0.0004)
    else:   # penutup menggema pembuka: dorong pelan ke posisi akhir 1a, lalu diam saat cahaya meredup
        cam("39b", tuple(w + Vector(a0)), tg, lens, keys_loc=[(1.0, tuple(w + Vector(a1)))], dof=(JAM["root"], fs), goyang=0.0005)
        cam("39c", tuple(w + Vector(a1)), tg, lens, dof=(JAM["root"], fs), goyang=0.0004)
    cam("akhir", (-0.1, -1.45, TZ + 0.5), (-0.2, 0.0, TZ + 0.05), 35, dof=(JAM["root"], 4.0), goyang=0.0004)
    a39, b39, _ = RANGE["39c"]
    l = OBJ["lampu"]
    kunci(l.data, "energy", [(1, 60), (a39, 60), (b39, 22)])
    api = OBJ["api"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    kunci(api, "default_value", [(1, 40), (a39, 40), (b39, 12)])
    kunci(OBJ["isi"].data, "energy", [(1, 110), (a39, 110), (b39, 40)])
    kunci(OBJ["kunci"].data, "energy", [(1, 220), (a39, 220), (b39, 80)])


@shot
def s_3():
    """3a benang merah Selat Sunda → Rodrigues terentang, kamera menyusur · 3b benang biru Sabang–Merauke di sampingnya."""
    a, b, _ = RANGE["3a"]; a2, b2, _ = RANGE["3b"]
    b1 = OBJ["benang1"].data; bb = OBJ["benang2"].data
    kunci(b1, "bevel_factor_end", [(1, 0.0), (a + 4, 0.0), (b - 10, 1.0)])
    kunci(bb, "bevel_factor_end", [(1, 0.0), (a2 + 6, 0.0), (b2 - 16, 1.0)])
    for t, f in ((OBJ["tag_4800"], b - 14), (OBJ["tag_sabang"], b2 - 12)):
        s0 = t.scale.copy()
        kunci(t, "scale", [(1, (0.001,) * 3), (f, (0.001,) * 3), (f + 5, tuple(s0 * 1.12)), (f + 9, tuple(s0))])
    bpy.context.view_layer.update()
    xy = D1["xy"]; mw = D1["root"].matrix_world
    K_ = mw @ xy(105.42, -6.10); Ro = mw @ xy(63.42, -19.72)
    cam("3a", tuple(K_ + Vector((0.12, -0.42, 0.3))), tuple(K_ + Vector((0, 0, 0.02))), 35,
        keys_loc=[(1.0, tuple(Ro + Vector((0.22, -0.42, 0.32))))], keys_tgt=[(1.0, tuple(Ro.lerp(K_, 0.25) + Vector((0, 0, 0.02))))],
        dof=None, goyang=0.0008)
    mid = mw @ xy(100.0, -7.0)
    cam("3b", tuple(mid + Vector((0.0, -0.5, 0.62))), tuple(mid + Vector((0, 0.02, 0.0))), 40,
        keys_loc=[(0.5, tuple(mid + Vector((0.0, -0.5, 0.62)))), (1.0, tuple(mid + Vector((0.0, -0.42, 0.52))))], goyang=0.0006)


@shot
def s_4():
    """4a pulau tiga puncak ambles, garis pantai bergeser · 4b kapal uap kecil di sudut teluk, fokus pindah."""
    a, b, _ = RANGE["4a"]; a2, b2, _ = RANGE["4b"]
    km = OBJ["krakatau_mini"]; p = km.location.copy()
    f_hilang = K("4a", "hilang")
    kunci(km, "location", [(1, tuple(p)), (f_hilang - 6, tuple(p)), (f_hilang + 30, tuple(p + Vector((0, 0, -0.04))))])
    kunci(km, "scale", [(1, (1, 1, 1)), (f_hilang - 6, (1, 1, 1)), (f_hilang + 30, (0.6, 0.6, 0.4))])
    per_shot(km, "hide_render", lambda n: RANGE[n][0] > RANGE["4b"][0])          # sesudah 4a pulau tak ada lagi di diorama
    air = D2["air"]; z0 = air.location.z
    f_pantai = K("4a", "Pantai")
    kunci(air, "location", [(1, (0, 0, z0)), (f_pantai, (0, 0, z0)), (f_pantai + 40, (0, 0, z0 + 0.0026))])
    per_shot(air, "location", lambda n: (0, 0, z0) if RANGE[n][0] < a else None)
    # gelembung & pusaran saat pulau ambles (cincin sebentar)
    rR = D2["ring"]["R"]
    kunci(rR, "default_value", [(1, -1.0), (f_hilang + 4, -1.0), (f_hilang + 5, 0.0), (f_hilang + 40, 0.06), (f_hilang + 41, -1.0)])
    # cincin menipis lalu lenyap (dulu hilang mendadak dalam 1 frame); lebar kembali normal begitu R = -1
    kunci(D2["ring"]["W"], "default_value", [(1, 0.012), (f_hilang + 26, 0.012), (f_hilang + 40, 0.0004), (f_hilang + 41, 0.012)])
    bpy.context.view_layer.update()
    mw = D2["root"].matrix_world; xy = D2["xy"]
    Kr = mw @ xy(105.42, -6.12); kp = OBJ["kapal_mini"].matrix_world.translation.copy()
    cam("4a", tuple(Kr + Vector((0.02, -0.24, 0.27))), tuple(Kr + Vector((0.02, 0.03, 0.0))), 35, goyang=0.0006,
        keys_loc=[(1.0, tuple(Kr + Vector((0.03, -0.21, 0.24))))])
    c, r_, t_ = cam("4b", tuple(kp + Vector((0.06, -0.16, 0.06))), tuple(kp + Vector((0, 0, 0.004))), 60, goyang=0.0005)
    c.data.dof.use_dof = True; c.data.dof.aperture_fstop = 2.2
    fk = empty("fokus_4b", tuple(Kr))
    kunci(fk, "location", [(a2, tuple(Kr)), (a2 + 20, tuple(Kr)), (a2 + 42, tuple(kp))])
    c.data.dof.focus_object = fk


@shot
def s_10d():
    a, b, _ = RANGE["10d"]
    bpy.context.view_layer.update(); p = OBJ["potongan"].matrix_world.translation.copy()
    cam("10d", tuple(p + Vector((0.02, -0.64, 0.15))), tuple(p + Vector((0.02, 0, 0.165))), 50, goyang=0.0006,
        keys_loc=[(1.0, tuple(p + Vector((0.01, -0.59, 0.15))))])
    # potongan muncul: abu naik, Everest ditumpuk satu per satu, label
    pk = OBJ["p10"]
    evs = [o for o in pk.children if o.name.startswith("pot_everest") and not o.name.endswith("kaki")]
    evs.sort(key=lambda o: o.location.z)
    f_tiga = K("10d", "Tiga")
    for k, o in enumerate(evs):
        z = o.location.z; f = f_tiga + k * 6
        kunci(o, "location", [(1, (o.location.x, o.location.y, z + 0.25)), (f, (o.location.x, o.location.y, z + 0.25)), (f + 6, (o.location.x, o.location.y, z))])
        kunci(o, "scale", [(1, (0.001,) * 3), (f - 1, (0.001,) * 3), (f, (1, 1, 1))])
    t = OBJ["tag_27"]
    kunci(t, "scale", [(1, (0.001,) * 3), (a + 30, (0.001,) * 3), (a + 36, (1.1,) * 3), (a + 40, (1, 1, 1))])


@shot
def s_16b_18a():
    """16b cincin suara dari Krakatau menjalar sampai Perth & Rodrigues · 18a cincin tekanan mengelilingi bumi & kembali."""
    a, b, _ = RANGE["16b"]; a2, b2, _ = RANGE["18a"]
    bola = GLOBE["bola"]; r = GLOBE["r"]
    # putar bola agar Samudra Hindia (lon ±90) menghadap kamera (−Y): lon λ ada di arah (cos λ, sin λ) → putar Z sebesar −90°−λ
    bola.rotation_euler = (0, 0, math.radians(-90 - 88))
    th = GLOBE["theta"]
    tp = 3100 / 6371.0; tr = 4800 / 6371.0
    kunci(th, "default_value", [(1, -1.0), (a + 2, -1.0), (a + 3, 0.02), (K("16b", "Perth") + 4, tp), (K("16b", "Rodrigues") + 4, tr), (b, tr + 0.08)])
    # 18a: 0 → π (bertemu di seberang) → 0 (balik lagi)
    f_ber = K("18a", "Bertemu"); f_bal = K("18a", "balik")
    kunci(th, "default_value", [(a2, -1.0), (a2 + 1, 0.02), (f_ber + 6, math.pi - 0.02), (f_bal + 4, math.pi - 0.3), (b2 - 2, 0.05)])
    per_shot(th, "default_value", {n: -1.0 for n in SET_SHOTS if n not in ("16b", "18a")})
    # pentul Perth & Rodrigues di permukaan bola + label
    for n, lo, la, png, f_ in (("perth", 115.86, -31.95, "tag_perth.png", K("16b", "Perth")), ("rodrigues", 63.42, -19.72, "tag_rodrigues.png", K("16b", "Rodrigues"))):
        d = arah(lo, la)
        pv = empty("globe_pin_" + n, tuple(d * r), bola)
        pv.rotation_mode = "QUATERNION"; pv.rotation_quaternion = d.to_track_quat("Z", "Y")
        G(sphere("globe_pin_k_" + n, 0.006, (0, 0, 0.022), mat("pentul_#d63a2a", "#d63a2a", rough=0.3), parent=pv), 0.0012)
        cyl("globe_pin_b_" + n, 0.0008, 0.022, (0, 0, 0.011), mat("baja", "#cfd3d6", metal=1.0, rough=0.2), parent=pv, bevel=0)
        tg = tag_berdiri("globe_tag_" + n, png, 0.075, (0.04, 0, 0.03), rotz=0, parent=pv, condong=0.0)
        tg.rotation_euler = (math.pi / 2, 0, 0)
        kunci(pv, "scale", [(1, (0.001,) * 3), (f_ + 2, (0.001,) * 3), (f_ + 7, (1.15,) * 3), (f_ + 11, (1, 1, 1))])
        tampak_shot(pv, ("16b",))
    bpy.context.view_layer.update()
    g = GLOBE["poros"].matrix_world.translation.copy()
    cam("16b", tuple(g + Vector((0.25, -0.55, 0.3))), tuple(g + Vector((-0.02, 0, -0.04))), 40, goyang=0.0006,
        keys_loc=[(1.0, tuple(g + Vector((0.22, -0.5, 0.26))))])
    # 18a: kamera mengitari globe
    keys = []
    for k in range(1, 7):
        u = k / 6; ang = math.radians(-70 - 150 * u)
        keys.append((u, tuple(g + Vector((0.62 * math.cos(ang), 0.62 * math.sin(ang), 0.2 - 0.06 * u)))))
    ang0 = math.radians(-70)
    cam("18a", tuple(g + Vector((0.62 * math.cos(ang0), 0.62 * math.sin(ang0), 0.2))), tuple(g), 45, keys_loc=keys, goyang=0.0005)
    # bola ikut berputar pelan di 18a agar cincin terlihat melintasi benua
    kunci(bola, "rotation_euler", [(1, (0, 0, math.radians(-178))), (a2, (0, 0, math.radians(-178))), (b2, (0, 0, math.radians(-178 - 50)))])


@shot
def s_17():
    """17a catatan 310 dB · 17b alat suara · 17c pensil merah mencoret · 17d laporan dibuka · 17f surat-surat."""
    K_ = OBJ["kertas"]
    bpy.context.view_layer.update()
    n310 = K_["310"].matrix_world.translation.copy()
    cam("17a", tuple(n310 + Vector((-0.05, -0.36, 0.3))), tuple(n310), 45, keys_loc=[(1.0, tuple(n310 + Vector((-0.04, -0.3, 0.25))))], goyang=0.0006)
    al = bpy.data.objects["alat_suara"].matrix_world.translation.copy()
    cam("17b", tuple(al + Vector((-0.22, -0.4, 0.2))), tuple(al + Vector((-0.12, 0.02, 0.05))), 40,
        keys_loc=[(1.0, tuple(al + Vector((0.12, -0.42, 0.2))))], keys_tgt=[(1.0, tuple(al + Vector((0.14, 0.04, 0.03))))], goyang=0.0007)
    # garpu tala bergetar sebentar, jarum pengukur bergetar mentok
    jr = OBJ["ukur_jarum"]; z0 = jr.rotation_euler.z; a, b, _ = RANGE["17b"]
    for f in range(a, b + 1, 2):
        jr.rotation_euler.z = z0 + 0.03 * math.sin(f * 1.9); jr.keyframe_insert("rotation_euler", index=2, frame=f)
    # 17c: pensil merah (akar = ujung pensil) bergerak di kertas; tangan menempel di pensil
    a, b, _ = RANGE["17c"]
    nm = K_["310"]
    def titik(u, v):                                   # koordinat kertas (0..1, v dari atas) → dunia
        w_, h_ = 0.17, 0.17 * 640 / 900
        return nm.matrix_world @ Vector(((u - 0.5) * w_, 0, (0.5 - v) * h_)) + Vector((0, 0, 0.0012))
    pensil = empty("pensil_merah", tuple(titik(0.95, 0.15) + Vector((0.03, -0.02, 0.05))))
    pensil.rotation_euler = (-0.35, 0.5, 0.0)                 # ujung atas condong ke kanan-belakang (menjauhi kamera)
    G(cyl("pensil_badan", 0.0045, 0.15, (0, 0, 0.093), mat("pensil_m", "#b8281e", rough=0.5), seg=6, parent=pensil), 0.0012)
    G(cyl("pensil_ujung", 0.0045, 0.018, (0, 0, 0.009), mat("pensil_kayu", "#e2b98a"), r2=0.0008, rot=(math.pi, 0, 0), seg=6, parent=pensil), 0.0012)
    Tg = tangan("tangan_pensil", (0.03, 0.0, 0.11), rot=(0, math.pi / 2, 0))
    Tg["root"].parent = pensil
    kepal(Tg, 1, 0.75, dur=1)
    jalur = [(a, titik(0.95, 0.15) + Vector((0.03, -0.02, 0.05))), (a + 7, titik(0.2, 0.39) + Vector((0, 0, 0.006))), (a + 8, titik(0.2, 0.39)),
             (a + 20, titik(0.82, 0.37)), (a + 23, titik(0.6, 0.55) + Vector((0, 0, 0.01))), (a + 28, titik(0.22, 0.74))]
    f = a + 28; u = 0.22
    while f < b - 6:
        f += 2; u = min(0.82, u + 0.6 / max(1, (b - 6 - (a + 28)) / 2))
        jalur.append((f, titik(u, 0.73 + 0.025 * math.sin(f * 1.3))))
    jalur.append((b, titik(0.86, 0.6) + Vector((0, 0, 0.03))))
    for f, p in jalur:
        pensil.location = p; pensil.keyframe_insert("location", frame=f)
    rt = Tg["root"]
    coret = cyl("coretan", 0.0016, 0.13, (0, 0, 0), mat("coret_merah", "#b8281e", rough=0.6), rot=(0, math.pi / 2, 0), bevel=0)
    p0, p1 = titik(0.2, 0.39), titik(0.82, 0.37)
    coret.location = (p0 + p1) / 2 + Vector((0, 0, 0.0008)); coret.rotation_euler = (0, math.pi / 2, math.atan2((p1 - p0).y, (p1 - p0).x))
    kunci(coret, "scale", [(1, (1, 1, 0.001)), (a + 8, (1, 1, 0.001)), (a + 20, (1, 1, 1))])
    tampak_shot(coret, ("17c",)); tampak_shot(pensil, ("17c",))
    # tulisan "perkiraan modern" muncul tersapu dari kiri ke kanan (alpha × sapuan)
    mm = K_["merah"].data.materials[0]; N = mm.node_tree.nodes; L = mm.node_tree.links
    bs = N["Principled BSDF"]; tx = next(n for n in N if n.type == "TEX_IMAGE")
    uvn = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(uvn.outputs["UV"], sp.inputs[0])
    vv = N.new("ShaderNodeValue"); vv.outputs[0].default_value = 0.0
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; L.new(sp.outputs["X"], lt.inputs[0]); L.new(vv.outputs[0], lt.inputs[1])
    ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; L.new(tx.outputs["Alpha"], ml.inputs[0]); L.new(lt.outputs[0], ml.inputs[1])
    L.new(ml.outputs[0], bs.inputs["Alpha"])
    kunci(vv.outputs[0], "default_value", [(1, 0.0), (a + 28, 0.2), (b - 6, 0.84)], interp="LINEAR")
    cam("17c", tuple(n310 + Vector((0.1, -0.25, 0.24))), tuple(n310 + Vector((0.0, 0.0, 0.0))), 50, goyang=0.0006)
    # 17d: tumpukan laporan, lembar atas tergeser ke samping satu per satu
    a, b, _ = RANGE["17d"]
    for i in range(2):
        ob = K_[f"lap{i}"]; p = ob.location.copy(); f = a + 10 + i * 30
        kunci(ob, "location", [(1, tuple(p)), (f, tuple(p)), (f + 6, tuple(p + Vector((0.04, 0.0, 0.03)))), (f + 16, tuple(p + Vector((0.25 + 0.03 * i, 0.04, 0.004 * (3 - i)))))])
        kunci(ob, "rotation_euler", [(1, tuple(ob.rotation_euler)), (f, tuple(ob.rotation_euler)), (f + 16, (ob.rotation_euler.x, 0, ob.rotation_euler.z - 0.35))])
    lp = K_["lap1"].matrix_world.translation.copy()
    cam("17d", tuple(lp + Vector((0.06, -0.12, 0.5))), tuple(lp + Vector((0.06, 0.0, 0))), 40, goyang=0.0006)
    # 17f: surat-surat, kamera menyusur kiri ke kanan
    s0 = K_["surat0"].matrix_world.translation.copy(); s5 = K_["surat5"].matrix_world.translation.copy()
    cam("17f", tuple(s0 + Vector((-0.04, -0.3, 0.3))), tuple(s0 + Vector((0.0, 0.0, 0))), 40,
        keys_loc=[(1.0, tuple(s5 + Vector((0.0, -0.3, 0.3))))], keys_tgt=[(1.0, tuple(s5))], goyang=0.0007)


@shot
def s_18b():
    """Barograf: drum berputar, pena menggores 7 lonjakan."""
    a, b, _ = RANGE["18b"]
    dr = BARO["drum"]; Rd = BARO["R"]; lg = BARO["lengan"]
    S = math.radians(300)                                          # panjang jejak (sudut drum)
    def tekanan(s):                                                # s 0..1 → tinggi pena (m), 7 lonjakan
        v = 0.0
        for k in range(7):
            c = 0.08 + k * 0.125; d = s - c
            if d >= 0: v += (0.016 - k * 0.0013) * math.exp(-d * 60) * math.cos(d * 90)
        return v
    phi_p = math.radians(-90)                                       # pena di depan (−Y lokal barograf)
    n = 300; pts = []
    z0 = 0.045
    for i in range(n + 1):
        s = i / n; ang = phi_p - s * S
        pts.append(((Rd + 0.0006) * math.cos(ang), (Rd + 0.0006) * math.sin(ang), z0 + tekanan(s)))
    jj = kurva("baro_jejak", pts, 0.0009, mat("tinta_ungu", "#3a1a8a", rough=0.5), parent=dr)
    # drum berputar positif: titik s berada di bawah pena ketika rotasi = s·S
    f0, f1 = a + 6, b - 6
    kunci(dr, "rotation_euler", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f1, (0, 0, S))], interp="LINEAR")
    kunci(jj.data, "bevel_factor_end", [(1, 0.0), (f0, 0.0), (f1, 1.0)], interp="LINEAR")
    for f in range(f0, f1 + 1):
        s = (f - f0) / (f1 - f0)
        lg.location.z = BARO_Z + tekanan(s); lg.keyframe_insert("location", index=2, frame=f)
    tag = tag_berdiri("tag_7kali", "tag_7kali.png", 0.08, (0.1, -0.1, 0.06), parent=BARO["root"], condong=0.3)
    kunci(tag, "scale", [(1, (0.001,) * 3), (K("18b", "tujuh") - 2, (0.001,) * 3), (K("18b", "tujuh") + 4, (1.1,) * 3), (K("18b", "tujuh") + 8, (1, 1, 1))])
    tampak_shot(tag, ("18b",))
    p = BARO["drum"].matrix_world.translation.copy()
    cam("18b", tuple(p + Vector((0.12, -0.3, 0.16))), tuple(p + Vector((0.03, 0, 0.045))), 55, goyang=0.0006,
        keys_loc=[(1.0, tuple(p + Vector((0.1, -0.26, 0.14))))])


@shot
def s_19():
    """19a botol dikocok · 19b magma mengosong · 19c atap runtuh, air masuk, uap · 19d tutup = pulau terlempar."""
    a, b, _ = RANGE["19a"]
    bpy.context.view_layer.update()
    so = OBJ["soda"]; ps = so.matrix_world.translation.copy()
    Tg = tangan("tangan_soda", tuple(ps + Vector((0.045, 0.0, 0.272))), rot=(0, 0, math.pi))   # telapak di atas tutup
    rt = Tg["root"]; p0 = rt.location.copy()
    kepal(Tg, a + 4, 0.8, dur=6)
    f_ambil = a + 12
    kunci(rt, "location", [(1, tuple(p0 + Vector((0.25, -0.05, 0.12)))), (a, tuple(p0 + Vector((0.25, -0.05, 0.12)))), (a + 10, tuple(p0)), (f_ambil, tuple(p0))])
    scn.frame_set(f_ambil); bpy.context.view_layer.update()
    c = so.constraints.new("CHILD_OF"); c.target = Tg["wr"]; c.inverse_matrix = Tg["wr"].matrix_world.inverted()
    kunci(c, "influence", [(1, 0.0), (f_ambil, 0.0), (f_ambil + 1, 1.0), (b - 8, 1.0), (b - 7, 0.0)])
    for k, f in enumerate(range(f_ambil + 4, b - 14, 4)):
        rt.location = p0 + Vector((0, 0, 0.06 + (0.035 if k % 2 else -0.0))); rt.keyframe_insert("location", frame=f)
        rt.rotation_euler = (0.25 if k % 2 else -0.25, 0, math.pi); rt.keyframe_insert("rotation_euler", frame=f)
    rt.location = p0; rt.keyframe_insert("location", frame=b - 8); rt.rotation_euler = (0, 0, math.pi); rt.keyframe_insert("rotation_euler", frame=b - 8)
    kunci(rt, "location", [(b - 7, tuple(p0)), (b, tuple(p0 + Vector((0.25, -0.05, 0.12))))])
    tampak_shot(rt, ("19a",))
    # gelembung naik di dalam botol (19a akhir & 19d)
    GL = mat_alpha("gelembung", "#ffffff", 0.6)
    gel = []
    for i in range(14):
        g = sphere(f"gelembung{i}", 0.0025 + 0.0015 * (i % 3), (R.uniform(-0.02, 0.02), R.uniform(-0.02, 0.02), 0.02), GL, seg=8, parent=so)
        gel.append(g)
        for sh in ("19a", "19d"):
            aa, bb, _ = RANGE[sh]; f0 = aa + 20 + i * 5
            kunci(g, "location", [(f0, (g.location.x, g.location.y, 0.02)), (f0 + 30, (g.location.x * 0.6, g.location.y * 0.6, 0.2))])
    cam("19a", tuple(ps + Vector((-0.08, -0.62, 0.38))), tuple(ps + Vector((0.04, 0, 0.22))), 45, goyang=0.0007)
    # 19b/19c penampang
    a, b, _ = RANGE["19b"]; a2, b2, _ = RANGE["19c"]
    P_ = PENAMPANG; mg = P_["magma"]; s0 = tuple(mg.scale)
    kunci(mg, "scale", [(1, s0), (a + 10, s0), (b - 6, (s0[0] * 0.45, s0[1], s0[2] * 0.35))])
    kunci(mg, "location", [(1, tuple(mg.location)), (a + 10, tuple(mg.location)), (b - 6, tuple(mg.location + Vector((0, 0, -0.022))))])
    f_runtuh = K("19c", "runtuh"); f_air = K("19c", "Air"); f_uap = K("19c", "uap")
    kc = P_["kerucut"]; z = kc.location.z
    kunci(kc, "location", [(1, (0, 0, z)), (f_runtuh - 2, (0, 0, z)), (f_runtuh + 8, (0, 0, z - 0.055))])
    kunci(kc, "scale", [(1, (1, 1, 1)), (f_runtuh - 2, (1, 1, 1)), (f_runtuh + 8, (0.85, 1, 0.55))])
    am = P_["air"]; sa = tuple(am.scale)
    kunci(am, "scale", [(1, (0.001,) * 3), (f_air - 2, (0.001,) * 3), (f_air + 14, sa)])
    sal = P_["saluran"]
    kunci(sal, "scale", [(1, (1, 1, 1)), (f_runtuh, (1, 1, 1)), (f_runtuh + 1, (0.001,) * 3)])
    for i, u in enumerate(P_["uap"]):
        f0 = f_uap - 4 + i * 2; x = u.location.x
        y_ = u.location.y
        kunci(u, "location", [(1, (x, y_, P_["dasar"] - 0.03)), (f0, (x, y_, P_["dasar"] - 0.03)), (f0 + 26, (x * 3, y_, P_["dasar"] + 0.1 + 0.012 * i))])
        kunci(u, "scale", [(1, (0.001,) * 3), (f0, (0.001,) * 3), (f0 + 8, (1, 1, 1)), (f0 + 26, (1.6,) * 3)])
    bpy.context.view_layer.update()
    pp = P_["root"].matrix_world.translation.copy() + Vector((0, 0, 0.17))
    cam("19b", tuple(pp + Vector((0.0, -0.75, 0.02))), tuple(pp), 40, goyang=0.0006)
    cam("19c", tuple(pp + Vector((0.0, -0.66, 0.0))), tuple(pp + Vector((0, 0, 0.01))), 40,
        keys_loc=[(0.35, tuple(pp + Vector((0.0, -0.6, 0.0)))), (0.55, tuple(pp + Vector((0.0, -0.44, 0.0))))], goyang=0.0008)
    # 19d: tutup botol → pulau mini terlempar
    a, b, _ = RANGE["19d"]
    tt = OBJ["soda_tutup"]
    pulau = krakatau_mini("pulau_tutup", (0, 0, 0.004), s=0.42, parent=tt)
    tampak_shot(pulau, ("19d",))
    per_shot(bpy.data.objects["soda_tutup_m"], "hide_render", lambda n: n == "19d")
    f_pulau = K("19d", "adalah")          # terlempar pada "…adalah sebuah pulau" (bukan di 2 frame terakhir shot)
    kunci(tt, "location", [(1, (0, 0, 0.246)), (f_pulau - 2, (0, 0, 0.246)), (f_pulau + 14, (0.035, 0.012, 0.38)), (b, (0.045, 0.018, 0.40))])
    kunci(tt, "rotation_euler", [(1, (0, 0, 0)), (f_pulau - 2, (0, 0, 0)), (f_pulau + 14, (0.9, 0.45, 1.5)), (b, (1.2, 0.6, 2.0))])
    BUIH = mat("buih", "#f6f8f2", rough=0.6)
    for i in range(10):
        bu = G(sphere(f"buih{i}", 0.008 + 0.004 * (i % 3), (0, 0, 0.25), BUIH, seg=12, parent=so), 0.001)
        ang = i * 0.63; f0 = f_pulau + (i % 4)
        kunci(bu, "location", [(1, (0, 0, 0.24)), (f0, (0, 0, 0.24)), (f0 + 10, (0.03 * math.cos(ang), 0.03 * math.sin(ang), 0.3 + 0.012 * i))])
        kunci(bu, "scale", [(1, (0.001,) * 3), (f0, (0.001,) * 3), (f0 + 4, (1, 1, 1)), (f0 + 18, (0.6,) * 3)])
        tampak_shot(bu, ("19d",))
    u0, u1 = (f_pulau - a) / (b - a), min(1.0, (f_pulau + 16 - a) / (b - a))    # kamera mundur & ikut tutup-pulau yang terlempar
    cam("19d", tuple(ps + Vector((0.06, -0.24, 0.3))), tuple(ps + Vector((0, 0, 0.25))), 50, goyang=0.0007,
        keys_loc=[(u0, tuple(ps + Vector((0.06, -0.24, 0.3)))), (u1, tuple(ps + Vector((0.12, -0.55, 0.37))))],
        keys_tgt=[(u0, tuple(ps + Vector((0, 0, 0.25)))), (u1, tuple(ps + Vector((0.02, 0.01, 0.35))))])


@shot
def s_22():
    """22a cincin gelombang dari lubang ke pantai · 22b potongan gelombang 30 m vs gedung · 22c gelombang sampai Kep. Seribu."""
    a, b, _ = RANGE["22a"]; a3, b3, _ = RANGE["22c"]
    rR = D2["ring"]["R"]
    mw = D2["root"].matrix_world; xy = D2["xy"]
    d_seribu = (xy(106.58, -5.65) - xy(105.42, -6.12)).length
    kunci(rR, "default_value", [(a, 0.0), (b, 0.2)])
    kunci(rR, "default_value", [(a3, 0.16), (b3 - 20, d_seribu + 0.03)])
    per_shot(rR, "default_value", {n: -1.0 for n in SET_SHOTS if n not in ("4a", "22a", "22c")})
    bpy.context.view_layer.update()
    Kr = mw @ xy(105.42, -6.12); Sr = mw @ xy(106.58, -5.62)
    cam("22a", tuple(Kr + Vector((0.08, -0.5, 0.5))), tuple(Kr + Vector((0.05, 0.03, 0))), 35, goyang=0.0006,
        keys_loc=[(1.0, tuple(Kr + Vector((0.09, -0.46, 0.46))))])
    t = OBJ["tag_seribu"]
    kunci(t, "scale", [(1, (0.001,) * 3), (K("22c", "Kepulauan") - 2, (0.001,) * 3), (K("22c", "Kepulauan") + 4, (1.1,) * 3), (K("22c", "Kepulauan") + 8, (1, 1, 1))])
    cam("22c", tuple(Kr + Vector((0.05, -0.42, 0.4))), tuple(Kr + Vector((0.05, 0.03, 0))), 40,
        keys_loc=[(1.0, tuple(Sr + Vector((0.0, -0.4, 0.36))))], keys_tgt=[(1.0, tuple(Sr + Vector((0, -0.02, 0))))], goyang=0.0006)
    bpy.context.view_layer.update(); p = OBJ["potongan"].matrix_world.translation.copy()
    cam("22b", tuple(p + Vector((-0.06, -0.72, 0.15))), tuple(p + Vector((0.02, 0, 0.12))), 50, goyang=0.0006,
        keys_loc=[(1.0, tuple(p + Vector((-0.04, -0.66, 0.15))))])
    pg = bpy.data.objects["pot_gelombang"]; z = pg.location.z
    kunci(pg, "scale", [(1, (1, 1, 0.001)), (RANGE["22b"][0] + 4, (1, 1, 0.001)), (RANGE["22b"][0] + 22, (1, 1, 1))])
    t = OBJ["tag_30"]
    kunci(t, "scale", [(1, (0.001,) * 3), (K("22b", "Setinggi") - 2, (0.001,) * 3), (K("22b", "Setinggi") + 4, (1.1,) * 3), (K("22b", "Setinggi") + 8, (1, 1, 1))])


@shot
def s_34_38_39():
    K_ = OBJ["kertas"]
    bpy.context.view_layer.update()
    j = K_["jurnal"].matrix_world.translation.copy()
    cam("34c", tuple(j + Vector((0.03, -0.14, 0.42))), tuple(j + Vector((0, 0.01, 0))), 45, goyang=0.0005,
        keys_loc=[(1.0, tuple(j + Vector((0.02, -0.11, 0.34))))])
    # 38a: daratan baru merayap ke laut
    a, b, _ = RANGE["38a"]
    lh = OBJ["lahar"]
    kunci(lh, "scale", [(1, (0.25, 0.25, 1)), (a + 12, (0.25, 0.25, 1)), (b - 20, (1.0, 1.0, 1))])
    p = OBJ["pulau"].matrix_world.translation.copy()
    t = OBJ["tag_ha"]; f_ = K("38a", "bertambah")
    kunci(t, "scale", [(1, (0.001,) * 3), (f_, (0.001,) * 3), (f_ + 6, (1.1,) * 3), (f_ + 10, (1, 1, 1))])
    cam("38a", tuple(p + Vector((0.02, -0.18, 0.5))), tuple(p + Vector((0.0, 0.0, 0.02))), 40, goyang=0.0005,
        keys_loc=[(1.0, tuple(p + Vector((0.02, -0.15, 0.44))))])
    # 39a: buku kapal, surat, peta Morris — cahaya pagi dari jendela
    bk = K_["buku"].matrix_world.translation.copy(); mo = K_["morris"].matrix_world.translation.copy()
    cam("39a", tuple(bk + Vector((-0.12, -0.42, 0.34))), tuple(bk + Vector((-0.02, 0.0, 0))), 40,
        keys_loc=[(1.0, tuple(mo + Vector((0.05, -0.42, 0.34))))], keys_tgt=[(1.0, tuple(mo))], goyang=0.0006)
    pagi = matahari("pagi_jendela", 0.0, "#ffe2b0", (math.radians(55), 0, math.radians(200)), sudut=0.08)
    per_shot(pagi.data, "energy", lambda n: 1.4 if RANGE[n][0] >= RANGE["39a"][0] else 0.0)
    luar = OBJ["luar"].node_tree.nodes["Principled BSDF"]
    per_shot(luar.inputs["Emission Color"], "default_value", lambda n: (*lin("#ffe4b8"), 1) if RANGE[n][0] >= RANGE["39a"][0] else (*lin("#2c3f66"), 1))
    per_shot(luar.inputs["Emission Strength"], "default_value", lambda n: 2.5 if RANGE[n][0] >= RANGE["39a"][0] else 0.6)
