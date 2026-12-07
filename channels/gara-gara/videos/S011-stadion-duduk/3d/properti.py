"""Properti Short 011 di luar kit stadion: deret rumah bata Sheffield, kuda polisi, gerbang lipat, pintu putar, bendera kain,
tubuh tertutup kain, papan reklame-tandu, meja & ruang (dapur, sidang, kerja, parlemen), alat berat."""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as PK
import stadion as SD

BATA = lambda: mat_foto("bata_sheff", "Bricks097", 0.9, tint="#9a5038", tint_kuat=0.45, kotor=0.08, kotor_bawah=0.1)
GENTENG = lambda: mat_foto("slate_sheff", "RoofingTiles006", 0.8, tint="#5e5f66", tint_kuat=0.6, kotor=0.05)


def deret_rumah(nama, x0, x1, y, rz=0.0, tinggi=6.2, dalam=8.0, lebar=5.0, detail=True, seed=1, parent=None):
    """Deret rumah bata bersambung (terraced) sepanjang X lokal, muka menghadap −Y lokal di y. Atap pelana slate, cerobong."""
    rr = random.Random(seed)
    root = empty(nama, (0, 0, 0), parent); root.rotation_euler.z = rz
    L = x1 - x0
    box(nama + "_badan", (L, dalam, tinggi), ((x0 + x1) / 2, y + dalam / 2, tinggi / 2), BATA(), parent=root, bevel=0)
    # atap pelana (prisma)
    v = [(x0, y - 0.3, tinggi), (x1, y - 0.3, tinggi), (x1, y + dalam + 0.3, tinggi), (x0, y + dalam + 0.3, tinggi),
         (x0, y + dalam / 2, tinggi + 2.6), (x1, y + dalam / 2, tinggi + 2.6)]
    f = [(0, 1, 5, 4), (3, 4, 5, 2), (0, 4, 3), (1, 2, 5), (0, 3, 2, 1)]
    me = bpy.data.meshes.new(nama + "_atap"); me.from_pydata(v, [], f)
    a = link(bpy.data.objects.new(nama + "_atap", me)); a.parent = root; a.data.materials.append(GENTENG())
    cer = mat_foto("bata_cerobong", "Bricks097", 1.2, tint="#7a3c2c", tint_kuat=0.4)
    x = x0 + lebar
    while x < x1:
        G(box(f"{nama}_cb{x:.0f}", (0.9, 0.7, 1.4), (x, y + dalam / 2, tinggi + 2.9), cer, parent=root, bevel=0.02), 0.006)
        x += lebar * 2
    if detail:
        jen = mat("kaca_rumah", "#2a3038", metal=0.2, rough=0.15)
        bin_ = mat("kusen_putih", "#e8e4da", rough=0.5)
        pint = ["#24364f", "#4a2a24", "#2f4a34", "#1d1d22", "#6a1f22"]
        x = x0
        while x + lebar <= x1 + 0.01:
            for z in (1.5, 4.4):
                box(f"{nama}_jd{x:.0f}{z}", (1.3, 0.1, 1.3), (x + 1.4, y - 0.02, z), bin_, parent=root, bevel=0)
                box(f"{nama}_jk{x:.0f}{z}", (1.12, 0.12, 1.12), (x + 1.4, y - 0.03, z), jen, parent=root, bevel=0)
            box(f"{nama}_pt{x:.0f}", (0.95, 0.12, 2.1), (x + 3.6, y - 0.03, 1.05), mat("pintu_" + (c := rr.choice(pint)), c, rough=0.4),
                parent=root, bevel=0.01)
            box(f"{nama}_amb{x:.0f}", (1.2, 0.3, 0.15), (x + 3.6, y - 0.12, 0.07), mat("ambang", "#9a968e"), parent=root, bevel=0)
            x += lebar
    return root


def kuda(nama, loc, rz=0.0, warna="#4a2e1e", parent=None):
    """Kuda polisi sederhana (badan, leher, kepala, 4 kaki, ekor), menghadap −Y. Kembalikan root, kepala (untuk diangguk)."""
    m = mat("kuda_" + warna, warna, rough=0.5); mg = mat("surai", "#1e1410", rough=0.7)
    mk = mat("kuku_kuda", "#1a1a1a", rough=0.4); sd = mat("pelana", "#1b1b1e", rough=0.4)
    root = empty(nama, loc, parent); root.rotation_euler.z = rz
    G(sphere(nama + "_badan", 1.0, (0, 0, 1.35), m, scale=(0.36, 0.95, 0.42), seg=24, parent=root), 0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            G(cyl(f"{nama}_k{sx}{sy}", 0.075, 1.05, (sx * 0.2, sy * 0.62, 0.55), m, r2=0.06, parent=root, bevel=0), 0.008)
            cyl(f"{nama}_kk{sx}{sy}", 0.075, 0.1, (sx * 0.2, sy * 0.62, 0.05), mk, parent=root, bevel=0)
    leher = empty(nama + "_leher", (0, -0.75, 1.55), root); leher.rotation_euler.x = -0.6
    G(cyl(nama + "_lh", 0.17, 0.85, (0, 0, 0.38), m, r2=0.12, parent=leher, bevel=0), 0.008)
    G(box(nama + "_surai", (0.06, 0.18, 0.8), (0, 0.12, 0.4), mg, parent=leher, bevel=0.03), 0.004)
    kp = empty(nama + "_kepala", (0, 0, 0.8), leher); kp.rotation_euler.x = 1.3
    G(sphere(nama + "_kpl", 1.0, (0, -0.0, 0.2), m, scale=(0.13, 0.16, 0.33), seg=20, parent=kp), 0.008)
    for sx in (-1, 1):
        cyl(f"{nama}_tl{sx}", 0.03, 0.14, (sx * 0.07, 0.06, -0.02), m, r2=0.01, parent=kp, bevel=0)
        sphere(f"{nama}_mt{sx}", 0.025, (sx * 0.11, -0.06, 0.12), mat("mata_kuda", "#0d0d0d", rough=0.2), parent=kp, seg=10)
    ek = empty(nama + "_ekor", (0, 0.92, 1.45), root); ek.rotation_euler.x = 0.4
    G(cyl(nama + "_ek", 0.06, 0.75, (0, 0, -0.35), mg, r2=0.1, parent=ek, bevel=0), 0.006)
    G(box(nama + "_pelana", (0.5, 0.6, 0.1), (0, -0.05, 1.76), sd, parent=root, bevel=0.04), 0.006)
    return root, kp, leher


def penunggang(nama, kuda_root, **k):
    """Polisi berkuda: tokoh duduk di pelana (kaki mengangkang ke depan)."""
    P = T(nama, (0, 0.0, 1.22), 0.0, parent=kuda_root, baju="#1c2333", celana="#1c2333", sepatu="#0e0e10", topi="captain",
          warna_topi="#14161e", **k)
    seketika(P, 1, hipL=(-1.3, 0, -0.35), hipR=(-1.3, 0, 0.35), knL=1.5, knR=1.5, shL=(-0.6, 0.1, 0), elL=0.9,
             shR=(-0.6, 0.1, 0), elR=0.9)
    return P


def gerbang_lipat(nama, loc, lebar=4.6, tinggi=3.0, rz=0.0, m=None, parent=None):
    """Gerbang besi geser lebar dua daun (jeruji tegak + palang). Kembalikan (root, daun_kiri, daun_kanan)."""
    m = m or mat("besi_gerbang", "#3a4a52", metal=0.6, rough=0.45)
    root = empty(nama, loc, parent); root.rotation_euler.z = rz
    daun = []
    for sx in (-1, 1):
        d = empty(f"{nama}_daun{sx}", (sx * lebar / 4, 0, 0), root)
        w = lebar / 2
        for z in (0.15, tinggi * 0.5, tinggi - 0.1):
            rod(f"{nama}_p{sx}{z:.1f}", (-w / 2, 0, z), (w / 2, 0, z), 0.04, m, parent=d)
        n = int(w / 0.14)
        for i in range(n + 1):
            xx = -w / 2 + i * w / n
            rod(f"{nama}_j{sx}_{i}", (xx, 0, 0.05), (xx, 0, tinggi), 0.018, m, parent=d)
        daun.append(d)
    return root, daun[0], daun[1]


def pintu_putar(nama, loc, rz=0.0, parent=None, modern=False):
    """Pintu putar (turnstile): rumah loket sempit + lengan berputar. Kembalikan (root, rotor)."""
    root = empty(nama, loc, parent); root.rotation_euler.z = rz
    if modern:
        mb = mat("stainless", "#c9ced2", metal=0.85, rough=0.22)
        G(box(nama + "_tiang", (0.35, 0.9, 1.05), (0.45, 0, 0.52), mb, parent=root, bevel=0.03), 0.004)
        G(box(nama + "_pembaca", (0.22, 0.2, 0.08), (0.42, -0.25, 1.1), mat("pembaca", "#20242a", rough=0.3, emit="#3aff9a", strength=0.6),
              parent=root, bevel=0.01), 0.003)
        rotor = empty(nama + "_rotor", (0.25, 0, 0.95), root)
        for k in range(3):
            a = k * 2 * math.pi / 3
            rod(f"{nama}_lg{k}", (0, 0, 0), (-0.5 * math.cos(a), 0.5 * math.sin(a), -0.12), 0.025, mb, parent=rotor)
        return root, rotor
    kayu = mat_textured("kayu_loket", "#5a3c26", "#3a2616", "wood", 5)
    G(box(nama + "_sekat", (0.08, 1.4, 2.3), (0.55, 0, 1.15), kayu, parent=root, bevel=0.01), 0.004)
    G(box(nama + "_atap", (1.2, 1.4, 0.1), (0, 0, 2.35), kayu, parent=root, bevel=0.01), 0.004)
    m = mat("besi_loket", "#4a4f54", metal=0.6, rough=0.4)
    rotor = empty(nama + "_rotor", (0.0, 0, 0.95), root)
    rod(nama + "_poros", (0, 0, -0.95), (0, 0, 0.3), 0.04, m, parent=root)
    for k in range(4):
        a = k * math.pi / 2
        rod(f"{nama}_lg{k}", (0, 0, 0), (0.48 * math.cos(a), 0.48 * math.sin(a), 0), 0.025, m, parent=rotor)
    return root, rotor


def bendera_kain(nama, w, h, loc, warna, rot=(0, 0, 0), kuat=0.25, cepat=1.0, parent=None, garis=None):
    """Kain bendera/spanduk berkibar (Wave modifier pada bidang bersubdivisi). garis = warna pita tengah (opsional)."""
    me = bpy.data.meshes.new(nama)
    nx, ny = 24, 14
    vs = [(-w / 2 + w * i / nx, 0, -h / 2 + h * j / ny) for j in range(ny + 1) for i in range(nx + 1)]
    fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me.from_pydata(vs, [], fs)
    ob = link(bpy.data.objects.new(nama, me)); ob.location = loc; ob.rotation_euler = rot
    if parent: ob.parent = parent
    if garis:
        m = bpy.data.materials.new("kain_" + nama); m.use_nodes = True
        N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
        tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["Generated"], sp.inputs[0])
        rp = N.new("ShaderNodeValToRGB"); Lk.new(sp.outputs["Z"], rp.inputs["Fac"]); rp.color_ramp.interpolation = "CONSTANT"
        e = rp.color_ramp.elements; e[0].color = (*lin(warna), 1); e[1].position = 0.5; e[1].color = (*lin(garis), 1)
        Lk.new(rp.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.8
        ob.data.materials.append(m)
    else:
        ob.data.materials.append(mat("kain_" + warna, warna, rough=0.8))
    wv = ob.modifiers.new("kibar", "WAVE"); wv.use_normal = False; wv.use_x = True; wv.use_y = False
    wv.height = kuat; wv.width = w * 0.35; wv.narrowness = 1.2; wv.speed = 0.08 * cepat; wv.start_position_x = -w / 2
    wv.falloff_radius = 0; wv.time_offset = -2000
    try: ob.modifiers.new("halus", "SUBSURF").levels = 1
    except Exception: pass
    for p in ob.data.polygons: p.use_smooth = True
    return ob


def tubuh_tertutup(nama, loc, rz, warna="#5a6a7e", parent=None):
    """Tubuh berbaring tertutup jaket/kain (bentuk lembut, tanpa wajah/kaki terlihat) + sepatu di ujung."""
    root = empty(nama, loc, parent); root.rotation_euler.z = rz
    k = mat_textured("kain_" + warna, warna, warna, "cloth", 14, rough=0.9)
    o = sphere(nama + "_kain", 1.0, (0, 0, 0.14), k, scale=(0.32, 0.95, 0.17), seg=24, parent=root)
    o.modifiers.new("dsp", "SUBSURF").levels = 1
    G(o, 0.006)
    for sx in (-1, 1):
        G(sphere(f"{nama}_sp{sx}", 0.07, (sx * 0.1, 0.98, 0.12), mat("sepatu_gelap", "#1c1a18", rough=0.4), scale=(1, 1.4, 0.8),
                 parent=root, seg=12), 0.004)
    return root


def meja_kayu(nama, loc, w=1.6, d=0.9, h=0.76, warna="#6b4a2e", rz=0.0, parent=None):
    root = empty(nama, loc, parent); root.rotation_euler.z = rz
    m = mat_textured("meja_" + warna, warna, "#3e2a1a", "wood", 3, rough=0.55)
    G(box(nama + "_atas", (w, d, 0.05), (0, 0, h - 0.025), m, parent=root, bevel=0.01), 0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            G(box(f"{nama}_kk{sx}{sy}", (0.06, 0.06, h - 0.05), (sx * (w / 2 - 0.06), sy * (d / 2 - 0.06), (h - 0.05) / 2), m, parent=root,
                  bevel=0.005), 0.003)
    return root


def ekskavator(nama, loc, rz=0.0, warna="#e8b420"):
    root = empty(nama, loc); root.rotation_euler.z = rz
    k = mat("ekskavator_" + warna, warna, rough=0.45); h = mat("rantai", "#26282a", rough=0.6)
    for sx in (-1, 1): G(box(f"{nama}_rt{sx}", (0.7, 4.2, 0.9), (sx * 1.25, 0, 0.45), h, parent=root, bevel=0.15), 0.01)
    badan = empty(nama + "_badan", (0, 0, 1.0), root)
    G(box(nama + "_bd", (2.6, 3.0, 1.2), (0, 0.4, 0.6), k, parent=badan, bevel=0.08), 0.01)
    G(box(nama + "_kabin", (1.2, 1.3, 1.5), (-0.6, -0.6, 1.9), k, parent=badan, bevel=0.06), 0.01)
    box(nama + "_kaca", (1.1, 0.05, 1.0), (-0.6, -1.27, 2.0), mat("kaca_kabin", "#2a3a48", metal=0.3, rough=0.1), parent=badan, bevel=0)
    bm = empty(nama + "_boom", (0.5, -0.9, 1.0), badan); bm.rotation_euler.x = -0.7
    G(box(nama + "_bm", (0.4, 0.45, 4.2), (0, 0, 2.1), k, parent=bm, bevel=0.06), 0.01)
    lg = empty(nama + "_lengan", (0, 0, 4.2), bm); lg.rotation_euler.x = 2.2
    G(box(nama + "_lg", (0.3, 0.35, 3.0), (0, 0, 1.5), k, parent=lg, bevel=0.05), 0.01)
    G(box(nama + "_ember", (0.9, 0.7, 0.7), (0, -0.2, 3.1), h, parent=lg, bevel=0.08), 0.01)
    return root, badan, bm, lg
