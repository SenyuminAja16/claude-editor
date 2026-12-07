"""Kit interior 1940-an bersama (OVAL, KONGRES, KOMITE, POTS, LAB39, ISTANA, PERS): ruang berpanel, jendela bercahaya,
meja kayu besar, kursi kulit, bendera bertiang, lampu meja hijau, telepon putar, tumpukan berkas bertali, jam dinding berbandul,
lukisan berbingkai, karpet, lampu gantung. Satuan meter. Diimpor sesudah umum."""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z


def ruang(nama, w, d, h, dinding="#d8ccb0", panel="#5a3e28", lantai="parket", plafon="#ece6d8", pusat=(0, 0)):
    """Ruang persegi (dinding belakang di +Y, kiri −X, kanan +X, depan terbuka untuk kamera): plester + panel kayu setinggi pinggang,
    list kursi & list plafon, lantai parket/karpet, plafon."""
    cx, cy = pusat
    pl = Z.mat_foto(f"{nama}_plester", "PaintedPlaster017", 0.5, tint=dinding, tint_kuat=0.75, kotor=0.25)
    kayu = Z.mat_foto(f"{nama}_panel", "PaintedWood008C", 1.0, tint=panel, tint_kuat=0.8, kotor=0.25)
    if lantai == "parket":
        ml = mat_textured(f"{nama}_parket", "#6a4a2e", "#4a3220", "planks", 2.2)
    else:
        ml = mat(f"{nama}_lantai", lantai, rough=0.7)
    box(f"{nama}_lantai", (w, d + 6, 0.1), (cx, cy - 3, -0.05), ml, bevel=0)
    box(f"{nama}_plafon", (w, d + 6, 0.1), (cx, cy - 3, h + 0.05), mat(f"{nama}_plafon_m", plafon, rough=0.8), bevel=0)
    for nm, sz, loc in (("blk", (w, 0.2, h), (cx, cy + d / 2, h / 2)), ("kiri", (0.2, d + 6, h), (cx - w / 2, cy - 3, h / 2)),
                        ("kanan", (0.2, d + 6, h), (cx + w / 2, cy - 3, h / 2))):
        box(f"{nama}_dinding_{nm}", sz, loc, pl, bevel=0)
        # panel kayu bawah + list kursi + list plafon (menonjol 4 cm)
        ax = 0 if nm == "blk" else 1
        off = Vector((0, -0.12, 0)) if nm == "blk" else Vector((0.12 if nm == "kiri" else -0.12, 0, 0))
        L = sz[0] if nm == "blk" else sz[1]
        ukuran = lambda t, z: ((L, t, z) if nm == "blk" else (t, L, z))
        base = Vector(loc); base.z = 0
        G(box(f"{nama}_wainscot_{nm}", ukuran(0.06, 1.0), tuple(base + off * 0.6 + Vector((0, 0, 0.5))), kayu, bevel=0.005), 0.003)
        G(box(f"{nama}_listkursi_{nm}", ukuran(0.08, 0.07), tuple(base + off * 0.7 + Vector((0, 0, 1.02))), kayu, bevel=0.01), 0.002)
        G(box(f"{nama}_listplafon_{nm}", ukuran(0.12, 0.16), tuple(base + off * 0.6 + Vector((0, 0, h - 0.08))), mat(f"{nama}_list_putih", "#efe8da"), bevel=0.02), 0.002)
        G(box(f"{nama}_plint_{nm}", ukuran(0.08, 0.14), tuple(base + off * 0.75 + Vector((0, 0, 0.07))), kayu, bevel=0.01), 0.002)
    return pl


def jendela(nama, loc, w, h, rz=0.0, gambar="taman_jendela.png", terang=2.5, tirai="#7a2a22", cahaya=600):
    """Jendela berkusen putih dengan kaca berpanel, pemandangan (bidang bercahaya) di luar, tirai kiri-kanan, cahaya siang masuk."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    putih = mat("kusen_putih", "#efe8da", rough=0.5)
    # dinding tidak dilubangi: pemandangan = panel bercahaya tepat di depan dinding, di dalam kusen
    bidang(nama + "_luar", w, h, (0, 0.04, 0), mat_gambar("pemandangan_" + gambar, tekstur(gambar), emit=terang, rough=1.0), parent=root)
    for sx in (-1, 1):
        G(box(f"{nama}_kusen_v{sx}", (0.1, 0.18, h + 0.2), (sx * w / 2, 0, 0), putih, parent=root, bevel=0.01), 0.002)
    for sz in (-1, 1):
        G(box(f"{nama}_kusen_h{sz}", (w + 0.2, 0.18, 0.1), (0, 0, sz * h / 2), putih, parent=root, bevel=0.01), 0.002)
    for k in range(1, 3):
        box(f"{nama}_rusuk_v{k}", (0.03, 0.05, h), (-w / 2 + k * w / 3, 0, 0), putih, parent=root, bevel=0)
    for k in range(1, 4):
        box(f"{nama}_rusuk_h{k}", (w, 0.05, 0.03), (0, 0, -h / 2 + k * h / 4), putih, parent=root, bevel=0)
    G(box(f"{nama}_ambang", (w + 0.4, 0.3, 0.06), (0, -0.12, -h / 2 - 0.1), putih, parent=root, bevel=0.01), 0.002)
    kain = mat_textured(f"tirai_{tirai}", tirai, "#3a1410", "cloth", 8, rough=0.85)
    for sx in (-1, 1):
        for k in range(5):                                     # lipatan tirai: silinder pipih berderet
            G(cyl(f"{nama}_tirai{sx}{k}", 0.09, h + 0.5, (sx * (w / 2 + 0.15 + k * 0.13), -0.2, 0.1), kain, parent=root, seg=10, bevel=0), 0.002)
    l = lampu(nama + "_siang", "AREA", cahaya, "#fff0d8", (0, -0.25, 0), ukuran=w, parent=root)
    l.rotation_euler = (-math.pi / 2, 0, 0)                      # −Z lampu → −Y (ke dalam ruang)
    return root


def meja_besar(nama, loc, w=2.0, d=1.0, h=0.78, rz=0.0, kulit="#2e4a32"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kayu = mat_textured("kayu_meja40", "#5a3a22", "#3a2414", "wood", 3, rough=0.4)
    G(box(nama + "_atas", (w, d, 0.06), (0, 0, h - 0.03), kayu, parent=root, bevel=0.015), 0.003)
    box(nama + "_kulit", (w - 0.3, d - 0.3, 0.005), (0, 0, h + 0.002), mat("kulit_meja_" + kulit, kulit, rough=0.6), parent=root, bevel=0)
    for sx in (-1, 1):                                         # dua lemari laci + panel depan
        G(box(f"{nama}_lemari{sx}", (0.5, d - 0.1, h - 0.06), (sx * (w / 2 - 0.3), 0, (h - 0.06) / 2), kayu, parent=root, bevel=0.01), 0.003)
        for k in range(3):
            box(f"{nama}_laci{sx}{k}", (0.42, 0.02, 0.18), (sx * (w / 2 - 0.3), -d / 2 + 0.04, 0.15 + k * 0.22), kayu, parent=root, bevel=0.005)
            sphere(f"{nama}_kenop{sx}{k}", 0.015, (sx * (w / 2 - 0.3), -d / 2 + 0.02, 0.15 + k * 0.22), mat("kuningan", "#b08a44", metal=0.85, rough=0.3), parent=root, seg=8)
    G(box(nama + "_depan", (w - 1.1, 0.04, h - 0.3), (0, -d / 2 + 0.06, h - 0.2), kayu, parent=root, bevel=0.01), 0.003)
    return root


def kursi(nama, loc, rz=0.0, kulit="#5a2a1e", tinggi_sandar=0.9):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kl = mat_textured("kulit_kursi_" + kulit, kulit, "#2a120c", "cloth", 12, rough=0.45)
    G(box(nama + "_dudukan", (0.56, 0.56, 0.14), (0, 0, 0.45), kl, parent=root, bevel=0.05), 0.003)
    G(box(nama + "_sandaran", (0.56, 0.14, tinggi_sandar * 0.6), (0, 0.24, 0.45 + tinggi_sandar * 0.32), kl, parent=root, bevel=0.06), 0.003)
    for sx in (-1, 1):
        G(box(f"{nama}_lengan{sx}", (0.1, 0.5, 0.22), (sx * 0.3, 0.02, 0.6), kl, parent=root, bevel=0.04), 0.003)
        for sy in (-1, 1):
            cyl(f"{nama}_kaki{sx}{sy}", 0.025, 0.38, (sx * 0.24, sy * 0.22, 0.19), mat("kayu_kaki", "#3a2414"), parent=root, seg=8)
    for k in range(6):                                         # paku hias kuningan di tepi sandaran
        sphere(f"{nama}_paku{k}", 0.012, (-0.25 + k * 0.1, 0.17, 0.45 + tinggi_sandar * 0.6), mat("kuningan", "#b08a44", metal=0.85, rough=0.3), parent=root, seg=6)
    return root


def bendera_tiang(nama, loc, gambar="bendera_as.png", tinggi=2.4, w=1.1, rz=0.0):
    """Bendera di tiang kayu berpuncak elang/bola emas; kain menjuntai (bidang berlipat)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    cyl(nama + "_tiang", 0.025, tinggi, (0, 0, tinggi / 2), mat("tiang_bendera", "#3a2414", rough=0.4), parent=root, seg=10)
    sphere(nama + "_puncak", 0.06, (0, 0, tinggi + 0.06), mat("emas", "#c9a227", metal=0.9, rough=0.25), parent=root, seg=12)
    G(cyl(nama + "_kaki", 0.22, 0.08, (0, 0, 0.04), mat("emas", "#c9a227", metal=0.9, rough=0.25), parent=root, seg=16), 0.002)
    me = bpy.data.meshes.new(nama + "_kain"); n = 14; hh = w * 0.62
    vs = []; fs = []; uvs = []
    for i in range(n + 1):
        u = i / n; x = 0.03 + u * w * 0.55
        y = 0.07 * math.sin(u * math.pi * 3)
        for j, z in enumerate((tinggi - 0.05, tinggi - 0.05 - hh * (1 + 0.5 * u))):
            vs.append((x, y, z))
    for i in range(n):
        a = i * 2; fs.append((a, a + 2, a + 3, a + 1))
    me.from_pydata(vs, [], fs); me.update()
    uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; i, j = vi // 2, vi % 2
            uv.data[li].uv = (i / n, 1 - j)
    o = link(bpy.data.objects.new(nama + "_kain", me)); o.parent = root
    m = mat_gambar("kain_" + gambar, tekstur(gambar), rough=0.85)
    m.use_backface_culling = False; o.data.materials.append(m)
    for p in o.data.polygons: p.use_smooth = True
    return root


def lampu_meja(nama, loc, energi=20):
    root = empty(nama, loc)
    kun = mat("kuningan", "#b08a44", metal=0.85, rough=0.3)
    cyl(nama + "_dasar", 0.08, 0.02, (0, 0, 0.01), kun, parent=root)
    rod(nama + "_tiang", (0, 0, 0.02), (0, 0, 0.36), 0.012, kun, parent=root)
    G(sphere(nama + "_kap", 0.16, (0, -0.06, 0.42), mat("kap_hijau", "#1e5a3a", rough=0.25), scale=(1.1, 0.5, 0.45), parent=root, seg=24, cut=lambda c: c.z < 0), 0.003)
    cyl(nama + "_bohlam", 0.02, 0.24, (0, -0.06, 0.41), mat("bohlam_meja", "#000000", emit="#ffd9a0", strength=14), rot=(0, math.pi / 2, 0), parent=root)
    l = lampu(nama + "_L", "AREA", energi, "#ffd9a0", (0, -0.08, 0.38), ukuran=0.25, parent=root)
    return root


def telepon(nama, loc, rz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    hitam = mat("bakelit", "#121212", rough=0.2, metal=0.1)
    G(sphere(nama + "_badan", 0.11, (0, 0, 0.05), hitam, scale=(1.0, 1.1, 0.6), parent=root, seg=20, cut=lambda c: c.z < -0.02), 0.002)
    cyl(nama + "_dial", 0.045, 0.01, (0, -0.06, 0.085), mat("dial_putih", "#e8e2d4"), rot=(0.6, 0, 0), parent=root, seg=20)
    G(box(nama + "_gagang", (0.22, 0.04, 0.035), (0, 0.01, 0.13), hitam, parent=root, bevel=0.015), 0.002)
    for sx in (-1, 1):
        G(sphere(f"{nama}_corong{sx}", 0.035, (sx * 0.1, 0.01, 0.12), hitam, parent=root, seg=12), 0.002)
    return root


def berkas(nama, loc, n=6, rz=0.0, tali=True, gambar="dokumen1.png"):
    """Tumpukan berkas map kertas manila diikat pita merah."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    rr = random.Random(len(nama))
    for k in range(n):
        G(box(f"{nama}_map{k}", (0.24, 0.32, 0.012), (rr.uniform(-0.01, 0.01), rr.uniform(-0.01, 0.01), 0.006 + k * 0.013),
              mat("manila", "#d8c08a", rough=0.8), rot=(0, 0, rr.uniform(-0.04, 0.04)), parent=root, bevel=0.002), 0.001)
    Z.kertas_gambar(nama + "_atas", 0.21, 0.28, (0, 0, 0.014 + n * 0.013), gambar, rot=(-math.pi / 2, 0, 0), parent=root)
    if tali:
        merah = mat("pita_merah", "#a01e22", rough=0.5)
        box(nama + "_tali_a", (0.012, 0.34, n * 0.013 + 0.02), (0, 0, (n * 0.013) / 2 + 0.005), merah, parent=root, bevel=0)
        box(nama + "_tali_b", (0.26, 0.012, n * 0.013 + 0.02), (0, 0, (n * 0.013) / 2 + 0.005), merah, parent=root, bevel=0)
    return root


def jam_dinding(nama, loc, rz=0.0, f0=1, f1=None):
    """Jam dinding kotak kayu berbandul (bandul berayun 1 dtk)."""
    f1 = f1 or U.F1
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kayu = mat_textured("kayu_jam", "#5a3a22", "#3a2414", "wood", 5)
    G(box(nama + "_kotak", (0.42, 0.14, 1.0), (0, 0, 0), kayu, parent=root, bevel=0.02), 0.003)
    cyl(nama + "_muka", 0.16, 0.01, (0, -0.075, 0.28), mat("muka_jam", "#ece6d4"), rot=(math.pi / 2, 0, 0), parent=root, seg=32)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        box(f"{nama}_angka{k}", (0.01, 0.005, 0.025), (0.13 * math.sin(a), -0.082, 0.28 + 0.13 * math.cos(a)), mat("hitam_jam", "#1a1a1a"), rot=(0, -a, 0), parent=root, bevel=0)
    box(nama + "_kaca_bandul", (0.3, 0.01, 0.5), (0, -0.075, -0.2), mat("kaca_jam", "#2a2420", rough=0.05), parent=root, bevel=0)
    pv = empty(nama + "_poros", (0, -0.085, 0.05), root)
    rod(nama + "_tangkai", (0, 0, 0), (0, 0, -0.38), 0.005, mat("kuningan", "#b08a44", metal=0.85, rough=0.3), parent=pv)
    cyl(nama + "_bandul", 0.06, 0.01, (0, 0, -0.4), mat("kuningan", "#b08a44", metal=0.85, rough=0.3), rot=(math.pi / 2, 0, 0), parent=pv, seg=20)
    for k, f in enumerate(range(f0, f1, 30)):
        pv.rotation_euler = (0, 0.18 if k % 2 else -0.18, 0); pv.keyframe_insert("rotation_euler", frame=f)
    return root


def lukisan(nama, loc, w=1.0, h=0.7, rz=0.0, gambar="lukisan.png"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    emas = mat("bingkai_emas", "#a8842c", metal=0.8, rough=0.35)
    for sx in (-1, 1):
        G(box(f"{nama}_bv{sx}", (0.08, 0.06, h + 0.16), (sx * (w / 2 + 0.04), 0, 0), emas, parent=root, bevel=0.015), 0.002)
    for sz in (-1, 1):
        G(box(f"{nama}_bh{sz}", (w + 0.16, 0.06, 0.08), (0, 0, sz * (h / 2 + 0.04)), emas, parent=root, bevel=0.015), 0.002)
    bidang(nama + "_kanvas", w, h, (0, -0.01, 0), mat_gambar("lukisan_" + gambar, tekstur(gambar), rough=0.8), parent=root)
    return root


def karpet(nama, loc, w, d, warna="#7a2a22", tepi="#c9a24a"):
    box(nama, (w, d, 0.012), (loc[0], loc[1], 0.006), mat_textured("karpet_" + warna, warna, "#3a1410", "cloth", 6, rough=0.95), bevel=0)
    box(nama + "_tepi", (w - 0.3, d - 0.3, 0.013), (loc[0], loc[1], 0.007), mat("tepi_karpet_" + tepi, tepi, rough=0.9), bevel=0)
    box(nama + "_dalam", (w - 0.42, d - 0.42, 0.014), (loc[0], loc[1], 0.008), mat_textured("karpet_" + warna, warna, "#3a1410", "cloth", 6, rough=0.95), bevel=0)


def lampu_gantung(nama, loc, energi=120, lengan=6, r=0.5):
    root = empty(nama, loc)
    kun = mat("kuningan", "#b08a44", metal=0.85, rough=0.3)
    rod(nama + "_rantai", (0, 0, 0.8), (0, 0, 0), 0.01, kun, parent=root)
    G(sphere(nama + "_pusat", 0.09, (0, 0, 0), kun, parent=root, seg=16), 0.002)
    for k in range(lengan):
        a = k / lengan * 2 * math.pi
        x, y = r * math.cos(a), r * math.sin(a)
        rod(f"{nama}_lengan{k}", (0, 0, 0), (x, y, -0.1), 0.01, kun, parent=root)
        sphere(f"{nama}_bohlam{k}", 0.05, (x, y, -0.02), mat("bohlam_gantung", "#000000", emit="#ffe2b0", strength=10), scale=(1, 1, 1.4), parent=root, seg=10)
    lampu(nama + "_L", "POINT", energi, "#ffe2b0", (0, 0, -0.1), ukuran=0.4, parent=root)
    return root


def presiden(nama, loc, rz, **k):
    """Tokoh presiden kartun generik 1941: jas abu tua, dasi, kacamata bulat, rambut abu menipis."""
    P = T(nama, loc, rz, kulit="#e0b898", baju="#4a4c52", celana="#3a3c42", sepatu="#1a1410", rambut="#8a8680", gaya_rambut="short", **k)
    h = P["head"]
    logam = mat("kacamata_logam", "#2a2a28", metal=0.7, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"{nama}_kcm{sx}", 0.075, 0.009, (sx * 0.12, -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=h), 0.0015)
    rod(f"{nama}_kcm_jembatan", (-0.045, -0.315, 0.06), (0.045, -0.315, 0.06), 0.006, logam, parent=h)
    sp = P["spine"]
    box(f"{nama}_dasi", (0.08, 0.02, 0.32), (0, -0.25, 0.32), mat("dasi_biru", "#1e2a4a"), parent=sp, bevel=0.01)
    box(f"{nama}_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=sp, bevel=0.01)
    return P


def truman(nama, loc, rz, **k):
    """Truman kartun generik 1945: jas biru abu, dasi merah, kacamata bulat besar, rambut abu disisir."""
    P = T(nama, loc, rz, kulit="#e8c0a0", baju="#3c4250", celana="#30343e", sepatu="#1a1410", rambut="#9a948a", gaya_rambut="short", **k)
    h = P["head"]; logam = mat("kacamata_logam", "#2a2a28", metal=0.7, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"{nama}_kcm{sx}", 0.085, 0.011, (sx * 0.125, -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=h), 0.0015)
    rod(f"{nama}_kcm_jembatan", (-0.045, -0.315, 0.06), (0.045, -0.315, 0.06), 0.007, logam, parent=h)
    box(f"{nama}_dasi", (0.08, 0.02, 0.32), (0, -0.25, 0.32), mat("dasi_merah", "#6a1e22"), parent=P["spine"], bevel=0.01)
    box(f"{nama}_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=P["spine"], bevel=0.01)
    return P


def stimson(nama, loc, rz, **k):
    """Stimson kartun generik: tua, jas gelap, rambut & kumis putih."""
    P = T(nama, loc, rz, kulit="#e8c4a8", baju="#22242a", celana="#1e2026", sepatu="#141010", rambut="#e8e6e0", gaya_rambut="side", kumis="#e0ded8", **k)
    box(nama + "_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=P["spine"], bevel=0.01)
    box(nama + "_dasi", (0.07, 0.02, 0.3), (0, -0.25, 0.32), mat("dasi_abu", "#3a3a44"), parent=P["spine"], bevel=0.01)
    return P
