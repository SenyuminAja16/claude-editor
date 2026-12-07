"""Pustaka properti Short 004 "Kok Disegel?" — disalin dari Short 003 (yang disalin dari Short 002 (set_A … set_E lewat `import pustaka as P`); properti baru di akhir file.
Asal (Short 002):

Properti: botol, tanaman, ransel, koper, rompi, hijab (dari Short 001), gerbang detektor, tongkat detektor, mesin X-ray,
cermin kolong, mobil/minibus/taksi generik, palang, bollard, pot beton, motor, papan neon. Semua dari primitif, tanpa merek.
Efek: ledakan() kartun — kilatan, bola api bergumpal, asap naik, gelombang debu, puing & pecahan kaca balistik, bara, lampu.
Arah pemilik 2026-11-14: ledakan dramatis, mutu standar (tidak diringankan); tanpa tubuh/luka.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from umum import *


def M(nama, warna, **k):
    return mat(f"{nama}_{warna}", warna, **k)


# ---------------------------------------------------------------- properti dari Short 001
def mat_ubin(name, c1, c2, nat, ukuran=0.6, rough=0.35, bidang_="xy", bintik=None):
    """Ubin persegi (brick tanpa geser), koordinat objek → ukuran nyata dalam meter. bidang_ = xy (lantai), xz / yz (dinding).
    bintik = warna bintik terrazzo (opsional)."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick"); br.offset = 0.0
    br.inputs["Scale"].default_value = 1.0; br.inputs["Brick Width"].default_value = ukuran; br.inputs["Row Height"].default_value = ukuran
    br.inputs["Mortar Size"].default_value = 0.006; br.inputs["Mortar Smooth"].default_value = 0.2
    br.inputs["Color1"].default_value = (*lin(c1), 1); br.inputs["Color2"].default_value = (*lin(c2), 1)
    br.inputs["Mortar"].default_value = (*lin(nat), 1)
    sp = N.new("ShaderNodeSeparateXYZ"); cb = N.new("ShaderNodeCombineXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    a_, b_ = {"xy": ("X", "Y"), "xz": ("X", "Z"), "yz": ("Y", "Z")}[bidang_]
    L.new(sp.outputs[a_], cb.inputs["X"]); L.new(sp.outputs[b_], cb.inputs["Y"]); L.new(cb.outputs[0], br.inputs["Vector"])
    if bintik:
        vr = N.new("ShaderNodeTexVoronoi"); vr.inputs["Scale"].default_value = 60; L.new(cb.outputs[0], vr.inputs["Vector"])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.0; mr.inputs["From Max"].default_value = 0.12
        L.new(vr.outputs["Distance"], mr.inputs["Value"])
        inv = N.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0; L.new(mr.outputs["Result"], inv.inputs[1])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(inv.outputs[0], mx.inputs["Factor"])
        L.new(br.outputs["Color"], mx.inputs[6]); mx.inputs[7].default_value = (*lin(bintik), 1)
        L.new(mx.outputs[2], b.inputs["Base Color"])
    else:
        L.new(br.outputs["Color"], b.inputs["Base Color"])
    return m


def nampan(name, loc, parent=None, warna="#8d969e"):
    m = mat("nampan_" + warna, warna, rough=0.5)
    root = empty(name, loc, parent)
    G(box(name + "_dasar", (0.62, 0.44, 0.02), (0, 0, 0.01), m, parent=root, bevel=0.008))
    for sx, sy, sz in ((0.31, 0, (0.02, 0.44, 0.09)), (-0.31, 0, (0.02, 0.44, 0.09)), (0, 0.22, (0.62, 0.02, 0.09)), (0, -0.22, (0.62, 0.02, 0.09))):
        G(box(name + "_tepi", sz, (sx, sy, 0.045), m, parent=root, bevel=0.006))
    return root


KACA_BOTOL = mat_alpha("botol_bening", "#e8f6fb", 0.28)
AIR = mat_alpha("air", "#9fd3ec", 0.55, rough=0.05)


def botol(name, loc, h=0.24, r=0.036, isi=AIR, tutup="#2f6fb5", frac=0.8, label=None, rot=(0, 0, 0), parent=None):
    root = empty(name, loc, parent); root.rotation_euler = rot
    hb = h * 0.66
    cyl(name + "_badan", r, hb, (0, 0, hb / 2), KACA_BOTOL, parent=root, bevel=0.006)
    cyl(name + "_bahu", r, h * 0.16, (0, 0, hb + h * 0.08), KACA_BOTOL, r2=r * 0.42, parent=root, bevel=0)
    cyl(name + "_tutup", r * 0.45, h * 0.08, (0, 0, h * 0.95), M("tutup", tutup, rough=0.4), parent=root, bevel=0.003)
    if isi: cyl(name + "_isi", r * 0.93, hb * frac, (0, 0, hb * frac / 2 + 0.002), isi, parent=root, bevel=0)
    if label: cyl(name + "_label", r * 1.015, h * 0.22, (0, 0, h * 0.38), M("label", label, rough=0.5), parent=root, bevel=0)
    return root


def tanaman(name, loc, s=1.0, pot="#c9c2b6"):
    root = empty(name, loc)
    G(cyl(name + "_pot", 0.28 * s, 0.5 * s, (0, 0, 0.25 * s), M("pot", pot, rough=0.6), r2=0.22 * s, parent=root))
    daun = mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7)
    for i in range(9):
        a = i * 2.4; rr = (0.12 + 0.1 * (i % 3)) * s
        G(sphere(name + "_d", (0.22 + 0.05 * (i % 2)) * s, (rr * math.cos(a), rr * math.sin(a), (0.75 + 0.18 * (i % 4)) * s), daun,
                 scale=(1, 1, 1.25), seg=12, parent=root))
    return root


def ransel(name, parent, warna="#2b3a55", loc=(0, 0.25, 0.22), rot=(0, 0, 0)):
    m = M("ransel", warna, rough=0.8)
    b = G(box(name, (0.36, 0.17, 0.44), loc, m, rot=rot, parent=parent, bevel=0.06))
    G(box(name + "_saku", (0.26, 0.06, 0.18), (0, 0.1, -0.08), m, parent=b, bevel=0.03))
    return b


def koper(name, loc, warna="#3c6e8f", rotz=0.0, parent=None):
    m = M("koper", warna, rough=0.45)
    root = empty(name, loc, parent); root.rotation_euler = (0, 0, rotz)
    G(box(name + "_badan", (0.42, 0.26, 0.62), (0, 0, 0.36), m, parent=root, bevel=0.05))
    hm = M("gagang", "#2a2a2e", rough=0.4, metal=0.5)
    for sx in (-0.12, 0.12): rod(name + "_t", (sx, 0.1, 0.66), (sx, 0.1, 0.98), 0.012, hm, parent=root)
    G(box(name + "_g", (0.28, 0.03, 0.03), (0, 0.1, 0.98), hm, parent=root, bevel=0.01))
    for sx in (-0.15, 0.15): cyl(name + "_roda", 0.035, 0.03, (sx, 0.08, 0.035), hm, rot=(0, math.pi / 2, 0), parent=root)
    return root


def rompi(P_, warna="#1f3354", lencana="#d8b13a"):
    m = M("rompi", warna, rough=0.75)
    v = sphere(P_["name"] + "_rompi", 1.0, (0, 0.0, 0.22), m, scale=(0.265, 0.205, 0.285), seg=32, parent=P_["spine"],
               cut=lambda c: (c.y < -0.55 and abs(c.x) < 0.22) or c.z < -0.75)
    G(v); box(P_["name"] + "_lencana", (0.07, 0.01, 0.05), (-0.13, -0.2, 0.33), M("lencana", lencana, rough=0.3, metal=0.6), parent=P_["spine"])
    return v


def hijab(P_, warna):
    m = M("hijab", warna, rough=0.85)
    h = P_["head"]
    G(sphere(P_["name"] + "_hijab", 0.372, (0, 0.01, 0.0), m, seg=36, parent=h,
             cut=lambda c: c.y < -0.12 and abs(c.x) < 0.27 and -0.30 < c.z < 0.24))
    G(cyl(P_["name"] + "_jatuhan", 0.33, 0.26, (0, 0.0, 0.43), m, r2=0.24, parent=P_["spine"], bevel=0))
    for ob in list(h.children):
        if "_rambut" in ob.name or "_telinga" in ob.name: ob.hide_render = True


def satpam(nama, loc, rz, kulit="#7e5236", sarung=False, **k):
    """Satpam: kemeja putih, celana biru tua, baret hitam, emblem polos (tanpa nama instansi). sarung=True → sarung tangan putih."""
    S = T(nama, loc, rz, kulit=kulit, baju="#f1f3f5", celana="#1c2840", sepatu="#121212", rambut="#151515", **k)
    bt = G(sphere(nama + "_baret", 0.34, (0.05, 0.02, 0.27), M("baret", "#16181c", rough=0.85), scale=(1.08, 1.02, 0.36), seg=28, parent=S["head"]))
    bt.rotation_euler = (0.08, -0.32, 0)
    cyl(nama + "_lencana_baret", 0.05, 0.02, (-0.2, -0.22, 0.27), M("lencana", "#d8b13a", rough=0.3, metal=0.6), rot=(1.3, 0, 0), parent=S["head"])
    box(nama + "_emblem", (0.07, 0.01, 0.07), (0.13, -0.2, 0.33), M("emblem", "#2b4f8a", rough=0.4), parent=S["spine"])
    box(nama + "_pangkat", (0.06, 0.012, 0.02), (-0.13, -0.2, 0.36), M("pangkat", "#d8b13a", rough=0.3, metal=0.6), parent=S["spine"])
    if sarung:
        sm = M("sarung_tangan", "#f6f6f2", rough=0.7)
        for sx in ("L", "R"):
            for bag in ("telapak", "jempol"):
                o = bpy.data.objects.get(f"{nama}_{bag}{sx}")
                if o: o.data.materials.clear(); o.data.materials.append(sm)
    return S


def tas_jinjing(nama, loc, warna="#c86f8f", rotz=0.0):
    """Tas jinjing pengunjung (7c): badan, dua tali, tutup bagian atas yang bisa dibuka (empty 'tutup', putar sumbu X lokal)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = M("tas", warna, rough=0.7)
    G(box(nama + "_badan", (0.42, 0.18, 0.32), (0, 0, 0.16), m, parent=root, bevel=0.04), 0.008)
    for sx in (-0.1, 0.1):
        G(torus(f"{nama}_tali{sx}", 0.09, 0.012, (sx, 0, 0.33), m, rot=(0, math.pi / 2, 0), parent=root, seg=16), 0.004)
    tp = empty(nama + "_tutup", (0, 0.09, 0.32), root)
    G(box(nama + "_tutup_m", (0.4, 0.18, 0.02), (0, -0.09, 0), M("tas_dalam", "#8a4a62", rough=0.8), parent=tp, bevel=0.005), 0.006)
    for k, (c, x) in enumerate((("#e8e2d2", -0.08), ("#2a62b5", 0.07), ("#f2c84a", 0.0))):         # isi: kain, dompet, botol kecil
        G(box(f"{nama}_isi{k}", (0.12, 0.1, 0.1), (x, 0.0, 0.26 + 0.02 * k), M("isi_tas", c, rough=0.6), parent=root, bevel=0.02), 0.004)
    return dict(root=root, tutup=tp)


# ---------------------------------------------------------------- alat pemeriksaan
def gerbang_detektor(nama, loc, rotz=0.0, warna="#c9ced4", lebar=0.95, tinggi=2.2):
    """Gerbang detektor jalan-lewat: dua tiang panel + palang atas + lampu indikator (hijau/merah) di puncak."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = M("gerbang", warna, rough=0.35); hit = M("gerbang_aksen", "#2a2e35", rough=0.4)
    for sx in (-1, 1):
        G(box(f"{nama}_tiang{sx}", (0.12, 0.62, tinggi), (sx * (lebar / 2 + 0.06), 0, tinggi / 2), m, parent=root, bevel=0.03))
        box(f"{nama}_strip{sx}", (0.125, 0.04, tinggi * 0.8), (sx * (lebar / 2 + 0.06), -0.29, tinggi * 0.48), hit, parent=root, bevel=0.005)
    G(box(f"{nama}_atas", (lebar + 0.24, 0.62, 0.18), (0, 0, tinggi + 0.09), m, parent=root, bevel=0.03))
    hijau = M("led_hijau", "#2fdc7a", emit="#2fdc7a", strength=6); merah = M("led_merah", "#ff3b30", emit="#ff3b30", strength=0.0)
    lh = cyl(f"{nama}_ledh", 0.035, 0.02, (-0.12, -0.31, tinggi + 0.09), hijau, rot=(math.pi / 2, 0, 0), parent=root)
    lm = cyl(f"{nama}_ledm", 0.035, 0.02, (0.12, -0.31, tinggi + 0.09), merah, rot=(math.pi / 2, 0, 0), parent=root)
    return dict(root=root, hijau=hijau, merah=merah)


def tongkat_detektor(nama, parent=None):
    """Tongkat detektor genggam hitam dengan kepala pipih dan lampu kecil. Akar = pegangan."""
    root = empty(nama, (0, 0, 0), parent)
    hitam = M("tongkat", "#1a1c20", rough=0.4)
    G(cyl(nama + "_gagang", 0.022, 0.16, (0, 0, -0.04), hitam, parent=root, bevel=0.004))
    G(box(nama + "_kepala", (0.09, 0.025, 0.24), (0, 0, 0.16), hitam, parent=root, bevel=0.012))
    cyl(nama + "_led", 0.008, 0.01, (0, -0.016, 0.02), M("led_hijau", "#2fdc7a", emit="#2fdc7a", strength=6), rot=(math.pi / 2, 0, 0), parent=root)
    return root


def mesin_xray(nama, loc, rotz=0.0, panjang=2.2):
    """Mesin X-ray tas: terowongan kotak dengan tirai karet, ban berjalan, monitor di samping. Ban sepanjang X lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    badan = M("xray_badan", "#d7dbe0", rough=0.4); gelap = M("xray_gelap", "#2c3038", rough=0.5)
    G(box(nama + "_atap", (1.1, 0.95, 0.12), (0, 0, 1.28), badan, parent=root, bevel=0.03))
    for sy in (-1, 1): G(box(f"{nama}_sisi{sy}", (1.1, 0.1, 0.62), (0, sy * 0.43, 0.97), badan, parent=root, bevel=0.03))
    G(box(nama + "_kaki", (1.1, 0.95, 0.66), (0, 0, 0.33), badan, parent=root, bevel=0.03))
    G(box(nama + "_ban", (panjang, 0.7, 0.05), (0, 0, 0.69), gelap, parent=root, bevel=0.01))
    for sx in (-0.56, 0.56):
        for j in range(6):
            box(f"{nama}_tirai{sx}_{j}", (0.01, 0.105, 0.5), (sx, -0.27 + j * 0.108, 0.98), M("tirai", "#3a3f48", rough=0.8), parent=root, bevel=0)
    pita = M("xray_pita", "#2b6fd1", rough=0.4)
    box(nama + "_pita", (1.12, 0.96, 0.05), (0, 0, 1.2), pita, parent=root, bevel=0.005)
    mon = empty(nama + "_mon", (panjang / 2 - 0.2, -0.65, 1.25), root)
    G(box(nama + "_mon_badan", (0.5, 0.05, 0.36), (0, 0, 0), gelap, parent=mon, bevel=0.01))
    cyl(nama + "_mon_tiang", 0.02, 0.5, (0, 0.05, -0.38), gelap, parent=mon)
    return dict(root=root, monitor=mon)


def cermin_kolong(nama, parent=None):
    """Cermin pemeriksa kolong mobil: tongkat panjang + cermin cembung bundar + roda kecil. Akar = pegangan."""
    root = empty(nama, (0, 0, 0), parent)
    besi = M("besi_cermin", "#9aa0a8", rough=0.3, metal=0.8)
    rod(nama + "_tongkat", (0, 0, 0), (0, -0.9, -0.85), 0.012, besi, parent=root)
    c = cyl(nama + "_bingkai", 0.17, 0.025, (0, -0.95, -0.9), M("bingkai_cermin", "#1d1f22", rough=0.4), rot=(0.25, 0, 0), parent=root)
    cyl(nama + "_kaca", 0.155, 0.01, (0, -0.95, -0.88), mat("cermin", "#e8eef4", rough=0.02, metal=1.0), rot=(0.25, 0, 0), parent=root)
    cyl(nama + "_roda", 0.03, 0.02, (0, -1.08, -0.95), M("roda_kecil", "#111111"), rot=(0, math.pi / 2, 0), parent=root)
    return root


# ---------------------------------------------------------------- kendaraan & jalan
def mobil(nama, loc, rotz=0.0, warna="#c43b3b", jenis="sedan", lampu_rem=False):
    """Mobil kartun generik tanpa merek. jenis: sedan | minibus (kotak tinggi, mirip MPV 2000-an) | taksi (biru muda + lampu atap).
    Hadap +X lokal. Kembalikan dict(root, roda=[...], badan)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    cat = M("cat", warna, rough=0.28, spec=0.6)
    kaca = mat("kaca_mobil", "#2a3a4a", rough=0.08, spec=0.9)
    hitam = M("ban", "#141414", rough=0.7); velg = M("velg", "#b8bcc2", rough=0.3, metal=0.8)
    if jenis == "minibus":
        L, W_, H0, H1 = 4.3, 1.7, 0.85, 1.0
        G(box(nama + "_badan", (L, W_, H0), (0, 0, 0.3 + H0 / 2), cat, parent=root, bevel=0.12))
        G(box(nama + "_kabin", (L * 0.78, W_ * 0.96, H1), (-0.2, 0, 0.3 + H0 + H1 / 2 - 0.05), cat, parent=root, bevel=0.14))
        for sy in (-1, 1):
            for x, w in ((0.85, 0.75), (0.0, 0.8), (-0.95, 0.9)):
                box(f"{nama}_jdl{sy}{x}", (w, 0.02, 0.55), (x - 0.15, sy * W_ * 0.485, 0.3 + H0 + 0.48), kaca, parent=root, bevel=0.03)
        box(nama + "_kaca_depan", (0.04, W_ * 0.86, 0.62), (L * 0.39 - 0.18, 0, 0.3 + H0 + 0.45), kaca, rot=(0, -0.38, 0), parent=root, bevel=0.02)
    else:
        L, W_, H0, H1 = 4.2, 1.72, 0.62, 0.62
        G(box(nama + "_badan", (L, W_, H0), (0, 0, 0.3 + H0 / 2), cat, parent=root, bevel=0.16))
        G(box(nama + "_kabin", (L * 0.5, W_ * 0.92, H1), (-0.15, 0, 0.3 + H0 + H1 / 2 - 0.06), cat, parent=root, bevel=0.18))
        for sy in (-1, 1):
            for x in (0.35, -0.6):
                box(f"{nama}_jdl{sy}{x}", (0.8, 0.02, 0.4), (x, sy * W_ * 0.465, 0.3 + H0 + 0.27), kaca, parent=root, bevel=0.03)
        box(nama + "_kaca_depan", (0.04, W_ * 0.8, 0.5), (0.98, 0, 0.3 + H0 + 0.25), kaca, rot=(0, -0.6, 0), parent=root, bevel=0.02)
        box(nama + "_kaca_blk", (0.04, W_ * 0.8, 0.46), (-1.25, 0, 0.3 + H0 + 0.24), kaca, rot=(0, 0.55, 0), parent=root, bevel=0.02)
    if jenis == "taksi":
        G(box(nama + "_lampu_taksi", (0.4, 0.22, 0.14), (-0.15, 0, 0.3 + H0 + H1 + 0.02), M("lampu_taksi", "#f7e7a0", emit="#ffe9a0", strength=2.5), parent=root, bevel=0.03))
    lamp = M("lampu_depan", "#fff6d8", emit="#fff2c8", strength=3.0)
    rem = M("lampu_rem", "#c62020", emit="#ff2a2a", strength=4.0 if lampu_rem else 0.4)
    for sy in (-1, 1):
        box(f"{nama}_ld{sy}", (0.04, 0.32, 0.14), (L / 2 + 0.005, sy * W_ * 0.34, 0.3 + H0 * 0.7), lamp, parent=root, bevel=0.02)
        box(f"{nama}_lr{sy}", (0.04, 0.3, 0.14), (-L / 2 - 0.005, sy * W_ * 0.36, 0.3 + H0 * 0.72), rem, parent=root, bevel=0.02)
    box(nama + "_bemper_d", (0.1, W_ * 1.01, 0.18), (L / 2, 0, 0.36), M("bemper", "#2a2c30", rough=0.5), parent=root, bevel=0.04)
    box(nama + "_bemper_b", (0.1, W_ * 1.01, 0.18), (-L / 2, 0, 0.36), M("bemper", "#2a2c30", rough=0.5), parent=root, bevel=0.04)
    box(nama + "_plat", (0.02, 0.5, 0.13), (L / 2 + 0.06, 0, 0.36), M("plat", "#151515", rough=0.5), parent=root, bevel=0.005)
    roda = []
    for x in (L * 0.32, -L * 0.32):
        for sy in (-1, 1):
            r = empty(f"{nama}_roda{x}{sy}", (x, sy * W_ * 0.47, 0.33), root)
            G(cyl(f"{nama}_ban{x}{sy}", 0.33, 0.24, (0, 0, 0), hitam, rot=(math.pi / 2, 0, 0), parent=r, bevel=0.04))
            cyl(f"{nama}_velg{x}{sy}", 0.19, 0.25, (0, 0, 0), velg, rot=(math.pi / 2, 0, 0), parent=r, bevel=0.01)
            roda.append(r)
    return dict(root=root, roda=roda, panjang=L)


def jalankan_mobil(Mb, keys, putar_roda=True):
    """keys = [(frame, (x,y), rotz)]; roda berputar sesuai jarak tempuh."""
    r = Mb["root"]; d = 0.0; prev = None
    for f, xy, rz in keys:
        if prev is not None: d += (Vector(xy) - Vector(prev)).length
        r.location = (xy[0], xy[1], r.location.z); r.keyframe_insert("location", frame=f)
        r.rotation_euler.z = rz; r.keyframe_insert("rotation_euler", index=2, frame=f)
        if putar_roda:
            for w in Mb["roda"]:
                w.rotation_euler = (0, d / 0.33, 0); w.keyframe_insert("rotation_euler", index=1, frame=f)
        prev = xy


def palang(nama, loc, rotz=0.0, panjang=3.2):
    """Palang parkir: kotak tiang + lengan bergaris merah-putih (empty 'lengan' bisa diputar sumbu Y lokal)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    G(box(nama + "_kotak", (0.35, 0.35, 1.0), (0, 0, 0.5), M("palang_kotak", "#e8b923", rough=0.4), parent=root, bevel=0.04))
    lg = empty(nama + "_lengan", (0.1, 0, 0.92), root)
    for i in range(8):
        G(box(f"{nama}_seg{i}", (panjang / 8, 0.06, 0.09), ((i + 0.5) * panjang / 8, 0, 0), M("palang_" + ("m" if i % 2 else "p"), "#d9262b" if i % 2 else "#f4f4f4", rough=0.4), parent=lg, bevel=0.01))
    return dict(root=root, lengan=lg)


def bollard(nama, loc, r=0.13, h=0.85):
    G(cyl(nama, r, h, (loc[0], loc[1], h / 2), M("bollard", "#3a3d42", rough=0.35, metal=0.5), bevel=0.02))
    cyl(nama + "_pita", r * 1.01, 0.06, (loc[0], loc[1], h * 0.82), M("pita_kuning", "#f2c230", rough=0.4), bevel=0)


def pot_beton(nama, loc, s=1.0):
    root = empty(nama, loc)
    G(box(nama + "_pot", (1.0 * s, 1.0 * s, 0.8 * s), (0, 0, 0.4 * s), mat_textured("beton", "#b8b4ac", "#9e9a92", "cloth", 5, rough=0.9), parent=root, bevel=0.05))
    daun = mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7)
    for i in range(6):
        a = i * 1.05
        G(sphere(nama + "_d", 0.28 * s, (0.22 * s * math.cos(a), 0.22 * s * math.sin(a), 0.95 * s), daun, scale=(1, 1, 0.8), seg=12, parent=root))
    return root


def motor(nama, loc, rotz=0.0, warna="#2a62b5"):
    """Skuter kartun (hadap +X lokal)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    cat = M("motor", warna, rough=0.3); hitam = M("ban", "#141414", rough=0.7)
    for x in (0.55, -0.55):
        G(cyl(f"{nama}_ban{x}", 0.24, 0.12, (x, 0, 0.24), hitam, rot=(math.pi / 2, 0, 0), parent=root, bevel=0.03))
    G(box(nama + "_badan", (0.9, 0.34, 0.32), (-0.15, 0, 0.5), cat, parent=root, bevel=0.1))
    G(box(nama + "_jok", (0.6, 0.3, 0.1), (-0.25, 0, 0.72), M("jok", "#1d1d1d", rough=0.6), parent=root, bevel=0.04))
    G(box(nama + "_depan", (0.16, 0.3, 0.6), (0.45, 0, 0.62), cat, rot=(0, -0.25, 0), parent=root, bevel=0.05))
    rod(nama + "_setang", (0.5, -0.3, 1.02), (0.5, 0.3, 1.02), 0.02, M("besi_hitam", "#222222", rough=0.4, metal=0.6), parent=root)
    return root


def neon(nama, bentuk, loc, s=1.0, warna="#ff3b8a", kuat=12.0, rotz=0.0, parent=None):
    """Papan neon tanpa tulisan: 'gelas' (gelas cocktail), 'ombak', 'bintang', 'kotak'. Garis = kurva bercahaya."""
    root = empty(nama, loc, parent); root.rotation_euler = (math.pi / 2, 0, rotz)
    m = mat(nama + "_m", warna, emit=warna, strength=kuat)
    def garis(pts, nm, tutup=False):
        cd = bpy.data.curves.new(nm, "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 0.025 * s; cd.bevel_resolution = 2
        sp = cd.splines.new("POLY"); sp.points.add(len(pts) - 1); sp.use_cyclic_u = tutup
        for i, (x, y) in enumerate(pts): sp.points[i].co = (x * s, y * s, 0, 1)
        cd.materials.append(m); o = link(bpy.data.objects.new(nm, cd)); o.parent = root; return o
    if bentuk == "gelas":
        garis([(-0.45, 0.5), (0.45, 0.5), (0.02, 0.05), (-0.02, 0.05)], nama + "_g1", True)
        garis([(0, 0.05), (0, -0.4)], nama + "_g2"); garis([(-0.25, -0.42), (0.25, -0.42)], nama + "_g3")
        garis([(0.2, 0.5), (0.45, 0.85)], nama + "_g4")
    elif bentuk == "ombak":
        garis([(-0.7 + i * 0.05, 0.12 * math.sin(i * 0.45)) for i in range(29)], nama + "_o1")
        garis([(-0.7 + i * 0.05, -0.25 + 0.12 * math.sin(i * 0.45 + 1.4)) for i in range(29)], nama + "_o2")
    elif bentuk == "bintang":
        garis([(0.5 * (1 if i % 2 == 0 else 0.42) * math.sin(i * math.pi / 5), 0.5 * (1 if i % 2 == 0 else 0.42) * math.cos(i * math.pi / 5)) for i in range(10)], nama + "_b", True)
    else:
        garis([(-0.6, -0.3), (0.6, -0.3), (0.6, 0.3), (-0.6, 0.3)], nama + "_k", True)
    return root, m


# ---------------------------------------------------------------- ledakan kartun
def _lumpy(o, kuat=0.18, skala=0.6, seed=0):
    """Gumpalan kartun: displace awan prosedural (bukan bola mulus)."""
    tx = bpy.data.textures.get(f"awan_{seed % 5}") or bpy.data.textures.new(f"awan_{seed % 5}", "CLOUDS")
    tx.noise_scale = skala; tx.noise_depth = 2
    md = o.modifiers.new("gumpal", "DISPLACE"); md.texture = tx; md.strength = kuat; md.texture_coords = "LOCAL"
    return o


def _balistik(o, p0, v, f0, lama, g=9.8, lantai=0.0, putar=None, langkah=2):
    """Lintasan balistik dari p0 dengan kecepatan v (m/dtk); berhenti di lantai. Key tiap `langkah` frame."""
    p0 = Vector(p0); v = Vector(v); putar = putar or Vector((0, 0, 0)); berhenti = None
    r0 = Vector(o.rotation_euler)
    for k in range(0, lama + 1, langkah):
        t = k / 24.0
        p = p0 + v * t + Vector((0, 0, -0.5 * g * t * t))
        if p.z < lantai:
            if berhenti is None: berhenti = (p.x, p.y)
            p = Vector((berhenti[0], berhenti[1], lantai))
        o.location = p; o.keyframe_insert("location", frame=f0 + k)
        if berhenti is None:
            o.rotation_euler = (r0.x + putar.x * t, r0.y + putar.y * t, r0.z + putar.z * t); o.keyframe_insert("rotation_euler", frame=f0 + k)


def ledakan(nama, pusat, f, skala=1.0, seed=1, arah=(0, 0, 1), lantai=0.0, n_api=22, n_asap=30, n_puing=44, n_kaca=40,
            warna_puing=("#6b6f76", "#8a7f72", "#3f4247", "#b8b0a2"), kaca=True, cincin=True, lama_asap=140, lampu_kuat=6000.0,
            sebar=(1.0, 1.0, 0.7), terang=1.0):
    """Ledakan kartun di `pusat` pada frame f. skala ±1 = bola api ±4 m. arah = arah dorongan utama (mis. keluar dari lobi).
    Semua objek tersembunyi sebelum f (hide_render key di frame 1). Kembalikan dict komponen (untuk tampak_shot)."""
    rr = random.Random(seed); s = skala; p0 = Vector(pusat); ar = Vector(arah).normalized()
    out = {"api": [], "asap": [], "puing": [], "kaca": [], "bara": []}
    sembunyi = lambda o, fa: (tampak(o, 1, False), tampak(o, fa, True))
    # kilatan putih (bola emisi kuat, mengembang lalu lenyap)
    kil = sphere(nama + "_kilat", 1.5 * s, tuple(p0), mat(nama + "_kilat_m", "#fff4d8", emit="#fff4d8", strength=35 * terang), seg=24)
    kunci(kil, "scale", [(1, (0.001,) * 3), (f - 1, (0.001,) * 3), (f, (0.6,) * 3), (f + 3, (2.4,) * 3), (f + 6, (0.001,) * 3)])
    # lampu: putih menyilaukan → jingga berkedip → padam pelan
    L1 = lampu(nama + "_L", "POINT", 0.0, "#ffd9a0", tuple(p0 + Vector((0, 0, 1.0 * s))), ukuran=1.5 * s)
    keys = [(1, 0.0), (f - 1, 0.0), (f, lampu_kuat * 2.5 * s * s), (f + 4, lampu_kuat * 1.4 * s * s)]
    for k in range(8, 60, 4): keys.append((f + k, lampu_kuat * s * s * (1 - k / 64) * rr.uniform(0.5, 1.0)))
    keys.append((f + 70, lampu_kuat * 0.05 * s * s))
    kunci(L1.data, "energy", keys)
    kunci(L1.data, "color", [(f, (1.0, 0.97, 0.9)), (f + 8, (1.0, 0.62, 0.22))])
    # bola api: inti kuning-putih, api jingga, tepi merah — mengembang ease-out lalu menyusut ke dalam asap
    inti = mat(nama + "_inti", "#000000", emit="#ffb820", strength=2.4 * terang, rough=1.0, spec=0.0)
    api = mat(nama + "_api", "#000000", emit="#ff8400", strength=1.8 * terang, rough=1.0, spec=0.0)
    tepi = mat(nama + "_tepi", "#000000", emit="#ff5000", strength=1.3 * terang, rough=1.0, spec=0.0)
    for i in range(n_api):
        d = Vector((rr.gauss(0, 1) * sebar[0], rr.gauss(0, 1) * sebar[1], abs(rr.gauss(0.4, 0.8)) * sebar[2])).normalized()
        d = (d + ar * 0.6).normalized()
        jauh = rr.uniform(0.6, 2.6) * s; r = rr.uniform(0.7, 1.5) * s
        m_ = inti if i < n_api // 4 else (api if i < n_api * 3 // 4 else tepi)
        o = _lumpy(sphere(f"{nama}_api{i}", r, tuple(p0), m_, seg=20), kuat=0.35 * s, skala=0.5 * s, seed=i)
        fa = f + rr.randint(0, 3); fp = fa + rr.randint(9, 15)
        kunci(o, "location", [(1, tuple(p0)), (fa, tuple(p0)), (fp, tuple(p0 + d * jauh)), (fp + 30, tuple(p0 + d * jauh * 1.25 + Vector((0, 0, 1.2 * s))))])
        kunci(o, "scale", [(1, (0.001,) * 3), (fa, (0.15,) * 3), (fa + 5, (1.15,) * 3), (fp, (1.0,) * 3), (fp + 26, (0.001,) * 3)])
        sembunyi(o, fa); out["api"].append(o)
    # asap: abu-abu gelap bergumpal, keluar dari bola api, naik & melebar, bertahan lama
    tua = mat(nama + "_asap_tua", "#4a4542", rough=1.0); muda = mat(nama + "_asap_muda", "#7d766f", rough=1.0)
    pijar = mat(nama + "_asap_pijar", "#3a2a22", emit="#ff7a10", strength=0.8)
    for i in range(n_asap):
        d = Vector((rr.gauss(0, 1) * sebar[0], rr.gauss(0, 1) * sebar[1], abs(rr.gauss(0.6, 0.6)))).normalized()
        d = (d + ar * 0.4).normalized()
        r = rr.uniform(0.7, 1.35) * s; jauh = rr.uniform(1.2, 3.2) * s
        m_ = pijar if i < n_asap // 5 else (tua if i % 2 else muda)
        o = G(_lumpy(sphere(f"{nama}_asap{i}", r, tuple(p0), m_, seg=20), kuat=0.45 * s, skala=0.7 * s, seed=i + 50), 0.02 * s)
        fa = f + 5 + rr.randint(0, 10)
        naik = Vector((0, 0, rr.uniform(3.0, 6.0) * s)) + d * jauh * 0.4
        kunci(o, "location", [(1, tuple(p0)), (fa, tuple(p0)), (fa + 16, tuple(p0 + d * jauh)), (fa + lama_asap, tuple(p0 + d * jauh + naik))])
        kunci(o, "scale", [(1, (0.001,) * 3), (fa, (0.3,) * 3), (fa + 16, (1.0,) * 3), (fa + lama_asap, (1.4,) * 3)])
        for fc in o.animation_data.action.fcurves:
            if fc.data_path == "location":
                md = fc.modifiers.new("NOISE"); md.scale = 30; md.strength = 0.25 * s; md.phase = i * 3.7
        sembunyi(o, fa); out["asap"].append(o)
    # gelombang debu di tanah (cincin pipih mengembang cepat lalu memudar ke bawah)
    if cincin:
        dm = mat_alpha(nama + "_debu", "#b9aea0", 0.55, rough=1.0)
        cg = G(_lumpy(torus(nama + "_cincin", 1.0, 0.35, (p0.x, p0.y, lantai + 0.3), dm, seg=48), kuat=0.2, skala=0.4, seed=9), 0.015)
        kunci(cg, "scale", [(1, (0.001,) * 3), (f + 1, (0.3, 0.3, 0.5)), (f + 10, (6 * s, 6 * s, 1.6)), (f + 40, (11 * s, 11 * s, 2.2))])
        kunci(cg, "location", [(f + 10, (p0.x, p0.y, lantai + 0.3)), (f + 40, (p0.x, p0.y, lantai - 0.3))])
        sembunyi(cg, f + 1); out["cincin"] = cg
    # puing (kotak kecil beraneka warna) — balistik dengan gravitasi, berputar, mendarat
    for i in range(n_puing):
        c = warna_puing[i % len(warna_puing)]
        o = G(box(f"{nama}_puing{i}", (rr.uniform(0.08, 0.35) * s, rr.uniform(0.06, 0.25) * s, rr.uniform(0.04, 0.18) * s), tuple(p0), M("puing", c, rough=0.8), bevel=0.01), 0.008)
        d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), abs(rr.gauss(0.6, 0.5)))).normalized(); d = (d + ar * 0.8).normalized()
        v = d * rr.uniform(6, 16) * s
        fa = f + rr.randint(0, 2)
        _balistik(o, tuple(p0 + d * 0.5 * s), tuple(v), fa, 60, lantai=lantai + 0.05,
                  putar=Vector((rr.uniform(-12, 12), rr.uniform(-12, 12), rr.uniform(-12, 12))))
        sembunyi(o, fa); out["puing"].append(o)
    # pecahan kaca: segitiga tipis berkilau, menyembur searah dorongan
    if kaca:
        km = mat(nama + "_kaca", "#d6f2ff", rough=0.02, spec=1.0, emit="#bfe8ff", strength=1.5)
        for i in range(n_kaca):
            me = bpy.data.meshes.new(f"{nama}_kaca{i}"); w = rr.uniform(0.08, 0.3) * s
            me.from_pydata([(0, 0, 0), (w, 0, rr.uniform(-0.3, 0.3) * w), (rr.uniform(0.2, 0.8) * w, 0, w * rr.uniform(0.8, 1.6))], [], [(0, 1, 2)])
            o = link(bpy.data.objects.new(f"{nama}_kaca{i}", me)); me.materials.append(km)
            sl = o.modifiers.new("tebal", "SOLIDIFY"); sl.thickness = 0.006
            d = (ar * 1.4 + Vector((rr.gauss(0, 0.6), rr.gauss(0, 0.6), rr.uniform(0.0, 0.9)))).normalized()
            fa = f + rr.randint(0, 2)
            _balistik(o, tuple(p0 + ar * rr.uniform(0.3, 1.2) * s + Vector((rr.uniform(-1, 1), rr.uniform(-1, 1), rr.uniform(0, 1.5))) * s),
                      tuple(d * rr.uniform(8, 18) * s), fa, 50, lantai=lantai + 0.01,
                      putar=Vector((rr.uniform(-20, 20), rr.uniform(-20, 20), rr.uniform(-20, 20))))
            sembunyi(o, fa); out["kaca"].append(o)
    # bara (titik jingga terang) melayang keluar
    bm = mat(nama + "_bara", "#000000", emit="#ffb030", strength=10, rough=1.0, spec=0.0)
    for i in range(24):
        o = sphere(f"{nama}_bara{i}", rr.uniform(0.03, 0.07) * s, tuple(p0), bm, seg=8)
        d = Vector((rr.gauss(0, 1), rr.gauss(0, 1), abs(rr.gauss(0.8, 0.5)))).normalized()
        fa = f + rr.randint(1, 6)
        _balistik(o, tuple(p0), tuple(d * rr.uniform(4, 10) * s), fa, 46, g=3.0, lantai=lantai)
        kunci(o, "scale", [(fa, (1, 1, 1)), (fa + 40, (0.001,) * 3)])
        sembunyi(o, fa); out["bara"].append(o)
    return out


def semua_ledakan(L):
    """Daftar datar semua objek ledakan (untuk tampak_shot)."""
    obs = []
    for k, v in L.items():
        obs += v if isinstance(v, list) else [v]
    return obs


def api_sisa(nama, pusat, f0, f1, n=14, skala=1.0, seed=3, lebar=(2.0, 1.2), lampu_kuat=1500.0):
    """Api yang terus menyala sesudah ledakan (f0…f1): gumpal emisi berdenyut + lidah naik + lampu berkedip."""
    rr = random.Random(seed); p0 = Vector(pusat); s = skala; obs = []
    mats = [mat(nama + "_k", "#000000", emit="#ffd040", strength=3.0, rough=1.0, spec=0.0), mat(nama + "_j", "#000000", emit="#ff9000", strength=1.9, rough=1.0, spec=0.0),
            mat(nama + "_m", "#000000", emit="#ff5000", strength=1.2, rough=1.0, spec=0.0)]
    for i in range(n):
        off = Vector((rr.uniform(-1, 1) * lebar[0], rr.uniform(-1, 1) * lebar[1], rr.uniform(0, 0.6))) * s
        r = rr.uniform(0.35, 0.8) * s
        o = _lumpy(sphere(f"{nama}{i}", r, tuple(p0 + off), mats[i % 3], scale=(1, 1, 1.6), seg=16), kuat=0.2 * s, skala=0.35 * s, seed=i + 11)
        for f in range(f0, f1 + 1, 3):                       # denyut + lidah naik (siklus pendek)
            u = ((f - f0) / rr.uniform(14, 22) + rr.random()) % 1.0
            sc = (0.9 + 0.3 * math.sin(f * 0.7 + i)) * (1 - 0.6 * u)
            o.scale = (sc, sc, sc * (1.4 + 0.8 * u)); o.keyframe_insert("scale", frame=f)
            o.location = p0 + off + Vector((0, 0, u * 1.6 * s)); o.keyframe_insert("location", frame=f)
        tampak(o, 1, False); tampak(o, f0, True); obs.append(o)
    L = lampu(nama + "_L", "POINT", 0.0, "#ff8a3a", tuple(p0 + Vector((0, 0, 1.2 * s))), ukuran=1.5 * s)
    keys = [(1, 0.0), (f0 - 1, 0.0)] + [(f, lampu_kuat * s * s * rr.uniform(0.65, 1.0)) for f in range(f0, f1 + 1, 2)]
    kunci(L.data, "energy", keys)
    return obs


def asap_terus(nama, pusat, f0, f1, tiap=4, skala=1.0, seed=5, naik=7.0, warna=("#3a3532", "#55504b", "#6e6862"), lebar=1.5, pijar=True, garis_asap=True, lembut=False):
    """Kolom asap gelap yang terus keluar (gumpal baru tiap `tiap` frame, naik & melebar, hidup ±3 dtk)."""
    rr = random.Random(seed); p0 = Vector(pusat); s = skala; obs = []
    ms = [mat(f"{nama}_m{i}", c, rough=1.0) for i, c in enumerate(warna)]
    if lembut:                                             # tepi gumpal memudar (fresnel → transparan): asap terasa lembut, bukan bola
        for m in ms:
            N = m.node_tree.nodes; L = m.node_tree.links; out = N["Material Output"]; b = N["Principled BSDF"]
            lw = N.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.45
            tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
            L.new(lw.outputs["Facing"], mx.inputs[0]); L.new(b.outputs[0], mx.inputs[1]); L.new(tr.outputs[0], mx.inputs[2]); L.new(mx.outputs[0], out.inputs["Surface"])
            try: m.surface_render_method = "BLENDED"
            except Exception: m.blend_method = "BLEND"
    if pijar: ms.append(mat(f"{nama}_pijar", "#3a2a22", emit="#ff7a10", strength=0.6))
    hidup_ = 72
    for k, fa in enumerate(range(f0 - hidup_ + tiap, f1, tiap)):    # mulai sebelum f0 supaya kolom sudah penuh di f0
        if fa + hidup_ <= f0 + 4: continue
        r = rr.uniform(0.8, 1.4) * s
        o = _lumpy(sphere(f"{nama}{k}", r, tuple(p0), ms[k % len(ms)], seg=24), kuat=0.42 * s, skala=0.45 * s, seed=k + 70)
        if garis_asap: o = G(o, 0.015 * s)
        dx = Vector((rr.uniform(-1, 1) * lebar, rr.uniform(-1, 1) * lebar * 0.6, 0)) * s
        kunci(o, "location", [(fa, tuple(p0 + dx * 0.3)), (fa + hidup_, tuple(p0 + dx + Vector((0.8 * s, 0, naik * s))))])
        kunci(o, "scale", [(fa, (0.4,) * 3), (fa + hidup_ * 0.4, (1.2,) * 3), (fa + hidup_, (1.9,) * 3)])
        tampak(o, 1, False); tampak(o, max(fa, f0), True); tampak(o, fa + hidup_, False)
        obs.append(o)
    return obs


def arah_rz(d):
    """rotz tokoh agar menghadap arah d (tokoh rz 0 menghadap −Y)."""
    return math.atan2(d[0], -d[1])


def dekat_rz(rz, acuan):
    """rz setara (±2π) yang paling dekat ke acuan — berbalik lewat jalan terpendek."""
    while rz - acuan > math.pi: rz -= 2 * math.pi
    while rz - acuan < -math.pi: rz += 2 * math.pi
    return rz


def rute(Q, f0, titik, kec=1.1, jeda=14, langkah=9, lengan=True):
    """Jalan berurutan melewati titik [(x,y,z), …] mulai f0 (kec m/dtk); berbalik di tiap belokan. Kembalikan frame selesai."""
    f = f0; rz = Q["root"].rotation_euler.z
    netral_kaki(Q, f0 - 14)
    for p, q in zip(titik, titik[1:]):
        d = Vector(q) - Vector(p); n = max(int(d.length / kec * 24), 10)
        rz = dekat_rz(arah_rz(d), rz)
        jalan(Q, f, f + n, tuple(p), tuple(q), langkah=langkah, lengan=lengan, rotz=rz)
        f += n + jeda
    netral_kaki(Q, f - jeda + 6)
    return f - jeda


def netral_kaki(Q, f):
    """Kunci pinggul & lutut lurus di frame f (sebelum/sesudah berjalan; tanpa ini pose langkah pertama berlaku mundur ke frame 1)."""
    for k in ("hipL", "hipR", "knL", "knR"):
        Q[k].rotation_euler = (0, 0, 0); Q[k].keyframe_insert("rotation_euler", frame=f)
    Q["body"].location.z = 0.0; Q["body"].keyframe_insert("location", index=2, frame=f)


def mondar(Q, a, b, p, q, kec=1.0):
    """Mondar-mandir p ↔ q di rentang frame [a, b] (latar)."""
    f = a + 12; tk = [p, q]
    while True:
        d = (Vector(tk[1]) - Vector(tk[0])).length; n = int(d / kec * 24)
        if f + n > b: break
        rute(Q, f, tk, kec=kec); f += n + 26; tk = tk[::-1]


# ================================================================ Short 003 "Pernah Baca Ini?" — properti baru
# ATURAN: tanpa kedip. Layar berganti gambar hanya lewat tukar bidang (tampak_shot / tampak) di potongan atau sekali di dalam shot;
# terang layar berubah lewat key emisi yang pelan (redup()), tidak pernah bolak-balik cepat.

def mat_layar(name, gambar, kuat=1.6):
    """Bahan layar menyala dari PNG di tekstur/ (emisi = warna gambar). Kembalikan (material, node Emission Strength input)."""
    m = mat_gambar(name, tekstur(gambar), emit=kuat, rough=0.25)
    b = m.node_tree.nodes["Principled BSDF"]
    return m, b.inputs["Emission Strength"]


def redup(inp, keys):
    """Key kekuatan emisi layar: keys = [(frame, kuat), …] (interpolasi halus → tidak berkedip)."""
    for f, v in keys:
        inp.default_value = v; inp.keyframe_insert("default_value", frame=f)


def layar_ganti(nama, w, h, loc, gambar_shot, parent=None, rot=(0, 0, 0), kuat=1.6):
    """Beberapa bidang layar bertumpuk (selisih 0,1 mm), masing-masing hanya tampak di frame [a, b].
    gambar_shot = [(gambar.png, a, b), …]. Kembalikan {gambar: (obj, emisi_input)}."""
    out = {}
    for i, (g, a, b) in enumerate(gambar_shot):
        m, inp = mat_layar(f"{nama}_{g}", g, kuat)
        ob = bidang(f"{nama}_{i}", w, h, (loc[0], loc[1] - 0.0001 * i, loc[2]), m, rot=rot, parent=parent)
        ob.hide_render = True; ob.keyframe_insert("hide_render", frame=1)
        ob.keyframe_insert("hide_render", frame=a - 1)
        ob.hide_render = False; ob.keyframe_insert("hide_render", frame=a)
        ob.hide_render = True; ob.keyframe_insert("hide_render", frame=b + 1)
        out[g] = (ob, inp)
    return out


def tv_tabung(nama, loc, rotz=0.0, s=1.0, warna="#3b3a3e", parent=None):
    """TV tabung (CRT) gaya 1990-an, layar menghadap −Y lokal. Kembalikan dict root + titik layar (empty 'layar', ukuran)."""
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    badan = M("tv", warna, rough=0.45)
    G(box(nama + "_depan", (0.62 * s, 0.12 * s, 0.5 * s), (0, -0.2 * s, 0.25 * s), badan, parent=root, bevel=0.03 * s), 0.01 * s)
    G(box(nama + "_tabung", (0.5 * s, 0.36 * s, 0.4 * s), (0, 0.04 * s, 0.24 * s), badan, parent=root, bevel=0.06 * s), 0.01 * s)
    box(nama + "_bingkai", (0.5 * s, 0.01 * s, 0.38 * s), (0, -0.262 * s, 0.27 * s), M("tv_bingkai", "#1b1b1e", rough=0.3), parent=root, bevel=0.01 * s)
    for i in range(3):
        cyl(nama + "_tombol", 0.012 * s, 0.01 * s, (0.21 * s, -0.262 * s, 0.07 * s + i * 0.03 * s), M("tombol", "#8a8a90", rough=0.3), rot=(math.pi / 2, 0, 0), parent=root, bevel=0)
    ly = empty(nama + "_layar", (0, -0.268 * s, 0.27 * s), root)
    return {"root": root, "layar": ly, "w": 0.46 * s, "h": 0.345 * s}


def hp(nama, parent=None, loc=(0, 0, 0), s=1.35):
    """Ponsel (skala kartun: tangan tokoh besar → s 1,35). Layar menghadap −Y lokal, panjang di Z. Kembalikan dict root + titik layar."""
    root = empty(nama, loc, parent)
    G(box(nama + "_badan", (0.078 * s, 0.01 * s, 0.165 * s), (0, 0, 0), M("hp", "#1d1f24", rough=0.3, metal=0.4), parent=root, bevel=0.006 * s), 0.004)
    ly = empty(nama + "_layar", (0, -0.0052 * s - 0.0004, 0), root)
    return {"root": root, "layar": ly, "w": 0.072 * s, "h": 0.156 * s}


def sofa(nama, loc, rotz=0.0, warna="#7a8f9c", lebar=2.0, duduk=0.2, dalam=0.72, bantal=(-0.62, 0.66)):
    """Sofa kain berskala tokoh rig (kaki tokoh 0,47 m → dudukan ±0,2 m; tokoh duduk tinggi −0,2). Depan = −Y lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    k = mat_textured("sofa_" + warna, warna, "#5f7380", "cloth", 14, rough=0.9)
    G(box(nama + "_dudukan", (lebar, dalam, duduk), (0, 0, duduk / 2), k, parent=root, bevel=0.05), 0.012)
    G(box(nama + "_sandaran", (lebar, 0.22, 0.5), (0, dalam / 2 + 0.06, duduk + 0.2), k, parent=root, bevel=0.07), 0.012)
    for sx in (-1, 1): G(box(nama + "_lengan", (0.2, dalam + 0.1, duduk + 0.2), (sx * (lebar / 2 + 0.1), 0.03, (duduk + 0.2) / 2), k, parent=root, bevel=0.07), 0.012)
    for i, sx in enumerate(bantal):
        G(box(nama + "_bantal", (0.36, 0.12, 0.34), (sx * lebar / 2, dalam / 2 - 0.08, duduk + 0.2), M("bantal", ("#e2a04a", "#c86f8f")[i], rough=0.9), rot=(-0.2, 0, 0.12 * sx), parent=root, bevel=0.06))
    return root


def kipas(nama, loc, rotz=0.0):
    """Kipas angin berdiri; baling-baling berputar pelan (bukan strobo: 1 putaran/1,2 dtk, sudu buram)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    p = M("kipas", "#e9ecef", rough=0.4)
    G(cyl(nama + "_kaki", 0.2, 0.04, (0, 0, 0.02), p, parent=root))
    G(cyl(nama + "_tiang", 0.02, 1.0, (0, 0, 0.52), p, parent=root))
    G(cyl(nama + "_motor", 0.07, 0.14, (0, 0.04, 1.08), p, rot=(math.pi / 2, 0, 0), parent=root))
    torus(nama + "_kurung", 0.22, 0.008, (0, -0.06, 1.08), M("kurung", "#cfd4da", rough=0.3, metal=0.5), rot=(math.pi / 2, 0, 0), parent=root)
    bal = empty(nama + "_baling", (0, -0.06, 1.08), root)
    for i in range(3):
        a = i * 2 * math.pi / 3
        sphere(nama + "_sudu", 1.0, (0.11 * math.cos(a), 0, 0.11 * math.sin(a)), mat_alpha("sudu", "#7fb3d5", 0.55), scale=(0.1, 0.008, 0.045), parent=bal).rotation_euler = (0, -a, 0)
    return root, bal


def lampu_berdiri(nama, loc, energi=0.0):
    """Lampu lantai bertudung kain + tali tarik. Kembalikan (root, lampu, tali)."""
    root = empty(nama, loc)
    G(cyl(nama + "_kaki", 0.16, 0.03, (0, 0, 0.015), M("lampu_kaki", "#3a3a3e", rough=0.4, metal=0.5), parent=root))
    G(cyl(nama + "_tiang", 0.015, 1.35, (0, 0, 0.7), M("lampu_kaki", "#3a3a3e"), parent=root))
    mt = mat(nama + "_tudung_kain", "#f1e3c6", rough=0.9, emit="#ffe2b0", strength=0.0)
    G(cyl(nama + "_tudung", 0.26, 0.32, (0, 0, 1.42), mt, r2=0.17, parent=root, seg=32))
    tali = rod(nama + "_tali", (0.12, 0, 1.28), (0.12, 0, 1.0), 0.004, M("tali_lampu", "#c9b07a"), parent=root)
    cyl(nama + "_bandul", 0.012, 0.03, (0.12, 0, 0.985), M("bandul", "#c9b07a", metal=0.6), parent=tali, bevel=0)
    L_ = lampu(nama + "_cahaya", "POINT", energi, "#ffd9a8", (0, 0, 1.4), ukuran=0.15, parent=root)
    return root, L_, tali, mt.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def chabudai(nama, loc, rotz=0.0):
    """Meja makan rendah Jepang + makan malam (nasi, sup, ikan, sumpit)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    kayu = mat_textured("chabudai", "#8a5a36", "#6e4428", "wood", 5, rough=0.5)
    G(cyl(nama + "_atas", 0.55, 0.04, (0, 0, 0.32), kayu, parent=root, seg=48))
    for i in range(4):
        a = i * math.pi / 2 + math.pi / 4
        G(box(nama + "_kaki", (0.05, 0.05, 0.3), (0.35 * math.cos(a), 0.35 * math.sin(a), 0.15), kayu, parent=root))
    for i, (x, y) in enumerate(((-0.25, -0.18), (0.25, -0.18), (0.0, 0.26))):
        G(cyl(nama + "_mangkuk", 0.07, 0.06, (x, y, 0.37), M("mangkuk", ("#f2ede4", "#7a2b22", "#f2ede4")[i], rough=0.3), r2=0.045, parent=root), 0.005)
        cyl(nama + "_isi", 0.062, 0.01, (x, y, 0.398), M("isi", ("#fbfaf6", "#b07a3a", "#fbfaf6")[i], rough=0.6), parent=root, bevel=0)
    G(box(nama + "_piring_ikan", (0.26, 0.12, 0.015), (0.0, -0.02, 0.348), M("piring", "#e8eef2", rough=0.3), parent=root, bevel=0.005), 0.004)
    sphere(nama + "_ikan", 1.0, (0, -0.02, 0.37), M("ikan", "#c98a4a", rough=0.5), scale=(0.1, 0.035, 0.022), parent=root)
    for sx in (-0.3, 0.3): rod(nama + "_sumpit", (sx, -0.32, 0.345), (sx + 0.03, -0.1, 0.345), 0.004, M("sumpit", "#5a3a22"), parent=root)
    return root


def ambulans(nama, loc, rotz=0.0):
    """Ambulans van putih bergaris merah generik (tanpa tulisan/logo). Lampu atap menyala TETAP (tanpa kedip)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    putih = M("ambulans", "#f4f4f2", rough=0.35); merah = M("garis_amb", "#c8261d", rough=0.4)
    G(box(nama + "_badan", (1.95, 4.6, 1.85), (0, 0.25, 1.28), putih, parent=root, bevel=0.12), 0.02)
    G(box(nama + "_kap", (1.9, 1.0, 0.95), (0, -2.35, 0.82), putih, parent=root, bevel=0.15), 0.02)
    box(nama + "_garis", (1.97, 4.6, 0.2), (0, 0.25, 1.0), merah, parent=root, bevel=0)
    kaca = M("kaca_amb", "#2b3a48", rough=0.05, metal=0.2)
    box(nama + "_kaca_depan", (1.7, 0.05, 0.6), (0, -1.88, 1.65), kaca, rot=(0.35, 0, 0), parent=root, bevel=0)
    for sx in (-1, 1): box(nama + "_kaca_pintu", (0.03, 0.7, 0.5), (sx * 0.985, -1.4, 1.65), kaca, parent=root, bevel=0)
    for sx in (-0.85, 0.85):
        for sy in (-1.95, 1.6):
            G(cyl(nama + "_roda", 0.36, 0.25, (sx, sy, 0.36), M("ban", "#1d1d1f", rough=0.8), rot=(0, math.pi / 2, 0), parent=root))
    for sx in (-0.5, 0.5):
        cyl(nama + "_lampu_atap", 0.1, 0.12, (sx, -1.6, 2.28), mat("lampu_atap", "#ff4a3a", emit="#ff3a2a", strength=6), parent=root)
    lampu(nama + "_cahaya_atap", "POINT", 60, "#ff6a5a", (0, -1.6, 2.6), ukuran=0.3, parent=root)
    for sx in (-0.6, 0.6): cyl(nama + "_lampu_depan", 0.1, 0.03, (sx, -2.86, 0.85), mat("lampu_depan", "#fff6d8", emit="#fff1c8", strength=8), rot=(math.pi / 2, 0, 0), parent=root)
    pintu = empty(nama + "_pintu_blk", (0.95, 2.55, 1.28), root)
    G(box(nama + "_pintu_blk_m", (0.95, 0.05, 1.7), (-0.47, 0, 0), putih, parent=pintu, bevel=0.03), 0.01)
    return {"root": root, "pintu": pintu}


def vending(nama, loc, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    G(box(nama + "_badan", (0.9, 0.7, 1.8), (0, 0, 0.9), M("vending", "#d9e2ea", rough=0.4), parent=root, bevel=0.03))
    box(nama + "_etalase", (0.75, 0.02, 0.9), (0, -0.36, 1.25), mat("etalase_v", "#eaf6ff", emit="#eaf6ff", strength=2.5), parent=root, bevel=0)
    for r_ in range(3):
        for c in range(5):
            cyl(nama + "_kaleng", 0.04, 0.11, (-0.3 + c * 0.15, -0.38, 0.95 + r_ * 0.28), M("kaleng", ("#c8261d", "#2a62b5", "#e2a04a", "#2f8f6f", "#f2f2f2")[c], rough=0.3, metal=0.5), parent=root, bevel=0)
    lampu(nama + "_cahaya", "AREA", 40, "#eaf6ff", (0, -0.8, 1.3), ukuran=0.8, parent=root)
    return root


def figur(nama, loc, warna="#b88a5a", s=1.0, parent=None):
    """Figur kayu kecil (pion manusia) untuk meja diorama: kepala bola + badan kerucut. Kembalikan (root, bahan badan)."""
    root = empty(nama, loc, parent)
    m = mat_textured(f"figur_{nama}", warna, "#8a6440", "wood", 6, rough=0.6)
    G(cyl(nama + "_badan", 0.035 * s, 0.09 * s, (0, 0, 0.045 * s), m, r2=0.02 * s, parent=root, seg=16), 0.0025)
    G(sphere(nama + "_kepala", 0.025 * s, (0, 0, 0.115 * s), m, parent=root, seg=16), 0.0025)
    return root, m


def konsol(nama, loc, rotz=0.0):
    """Konsol game generik awal 1990-an (kotak abu, dua slot, stik bergaris kabel), tanpa merek."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    a = M("konsol", "#9a9ca3", rough=0.5)
    G(box(nama + "_badan", (0.26, 0.2, 0.06), (0, 0, 0.03), a, parent=root, bevel=0.01), 0.003)
    box(nama + "_slot", (0.14, 0.05, 0.012), (0, 0.02, 0.062), M("slot", "#3b3c40"), parent=root, bevel=0.003)
    box(nama + "_tombol", (0.03, 0.015, 0.01), (-0.09, -0.08, 0.062), M("merah_tbl", "#c8261d"), parent=root, bevel=0.003)
    st = empty(nama + "_stik", (0.05, -0.22, 0.0), root); st.rotation_euler = (0, 0, 0.3)
    G(box(nama + "_stik_m", (0.14, 0.06, 0.025), (0, 0, 0.0125), a, parent=st, bevel=0.012), 0.003)
    for i in range(2): cyl(nama + "_btn", 0.009, 0.006, (0.035 + i * 0.022, 0, 0.027), M("btn", "#4a3a8a"), parent=st, bevel=0)
    rod(nama + "_kabel", (0.0, -0.1, 0.02), (0.03, -0.19, 0.012), 0.003, M("kabel", "#2a2a2c"), parent=root)
    return root


def papan_tulis_berdiri(nama, loc, rotz=0.0, w=1.6, h=0.9, zc=1.1):
    """Papan tulis putih berkaki (skala tokoh rig: bahu ±0,93 → pusat papan 1,1 m); permukaan menghadap −Y lokal.
    Kembalikan (root, titik permukaan)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    rk = M("rangka_papan", "#9aa3ab", rough=0.3, metal=0.6)
    G(box(nama + "_permukaan", (w, 0.04, h), (0, 0, zc), M("papan_putih", "#f7f8f8", rough=0.15), parent=root, bevel=0.01))
    G(box(nama + "_baki", (w * 0.6, 0.08, 0.025), (0, -0.05, zc - h / 2 - 0.02), rk, parent=root, bevel=0.005))
    for sx in (-1, 1):
        G(rod(nama + "_kaki", (sx * (w / 2 - 0.1), 0.03, 0.05), (sx * (w / 2 - 0.1), 0.03, zc - h / 2), 0.02, rk, parent=root))
        G(box(nama + "_alas", (0.05, 0.5, 0.04), (sx * (w / 2 - 0.1), 0.03, 0.05), rk, parent=root))
    titik = empty(nama + "_titik", (0, -0.0215, zc), root)
    return root, titik


def mat_tulisan(nama, gambar):
    """Bahan gambar ber-alpha yang terungkap dari kiri ke kanan: kembalikan (bahan, input kemajuan 0…1)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    tx = N.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(tekstur(gambar))
    uv = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(uv.outputs["UV"], sp.inputs[0])
    lt = N.new("ShaderNodeMath"); lt.operation = "LESS_THAN"; Lk.new(sp.outputs["X"], lt.inputs[0]); lt.inputs[1].default_value = 0.0
    mu = N.new("ShaderNodeMath"); mu.operation = "MULTIPLY"; Lk.new(tx.outputs["Alpha"], mu.inputs[0]); Lk.new(lt.outputs[0], mu.inputs[1])
    Lk.new(tx.outputs["Color"], b.inputs["Base Color"]); Lk.new(mu.outputs[0], b.inputs["Alpha"]); b.inputs["Roughness"].default_value = 0.4
    for a_, v in (("surface_render_method", "DITHERED"), ("use_transparent_shadow", True)):
        try: setattr(m, a_, v)
        except Exception: pass
    return m, lt.inputs[1]


def layar_multi(nama, w, h, loc, gambar, parent=None, rot=(0, 0, 0), kuat=1.6):
    """Satu bidang layar dengan beberapa gambar (mix berantai) + saturasi + kuat emisi yang bisa di-key.
    Ganti gambar seketika: tampil(L, i, f). Crossfade halus: lebur(L, i, f0, f1). Redup: L["kuat"] / L["sat"] (key halus).
    Kembalikan dict obj, fac (list input mix per gambar ke-1…), sat, kuat."""
    m = bpy.data.materials.new("layar_" + nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.22; b.inputs["Base Color"].default_value = (0, 0, 0, 1)
    tx = []
    for g in gambar:
        t = N.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tekstur(g)); tx.append(t)
    cur = tx[0].outputs["Color"]; fac = []
    for t in tx[1:]:
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs["Factor"].default_value = 0.0
        Lk.new(cur, mx.inputs[6]); Lk.new(t.outputs["Color"], mx.inputs[7]); cur = mx.outputs[2]; fac.append(mx.inputs["Factor"])
    hsv = N.new("ShaderNodeHueSaturation"); Lk.new(cur, hsv.inputs["Color"])
    Lk.new(hsv.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = kuat
    ob = bidang(nama, w, h, loc, m, rot=rot, parent=parent)
    return {"obj": ob, "fac": fac, "sat": hsv.inputs["Saturation"], "kuat": b.inputs["Emission Strength"], "n": len(gambar)}


def _key(inp, f, v, konstan):
    inp.default_value = v; inp.keyframe_insert("default_value", frame=f)
    ad = inp.id_data.animation_data; full = inp.path_from_id("default_value")
    for fc in ad.action.fcurves:            # eksplisit: kunci baru mewarisi CONSTANT dari kunci sebelumnya
        if fc.data_path == full:
            for k in fc.keyframe_points:
                if int(round(k.co[0])) == f: k.interpolation = "CONSTANT" if konstan else "BEZIER"


def tampil(L, i, f):
    """Gambar ke-i tampil mulai frame f (seketika, untuk potongan/tekan tombol)."""
    for j, inp in enumerate(L["fac"]):
        _key(inp, f, 1.0 if j + 1 == i else 0.0, True)
    if f > 1:   # nilai sebelum f tetap seperti key sebelumnya (key CONSTANT di f-1 tidak perlu)
        pass


def lebur(L, i, f0, f1):
    """Crossfade halus dari gambar sekarang (urutan lebih rendah) ke gambar ke-i antara f0 dan f1."""
    inp = L["fac"][i - 1]
    _key(inp, f0, 0.0, False); _key(inp, f1, 1.0, True)
    for j, x in enumerate(L["fac"]):
        if j + 1 > i: _key(x, f0, 0.0, True)


def kunci_nilai(inp, keys, konstan=False):
    """Key nilai socket; key terakhir selalu CONSTANT (menahan nilai sampai key berikutnya, tidak melantur)."""
    for j, (f, v) in enumerate(keys): _key(inp, f, v, konstan or j == len(keys) - 1)


# ---------------------------------------------------------------- jangkau & hadap (pose dari titik dunia)
def _set_raw(P, k, v):
    if k in ("shL", "shR"):
        sx = -1 if k == "shL" else 1; P[k].rotation_euler = (v[0], -sx * v[1], v[2])
    elif k in ("elL", "elR"): P[k].rotation_euler = (-v, 0, 0)
    elif k in ("knL", "knR"): P[k].rotation_euler = (v, 0, 0)
    elif k == "tinggi": P["body"].location.z = v
    else: P[k].rotation_euler = v


def raih(P, sisi, target, f, dur=8, ujung=(0, 0, -0.06), overshoot=0.06, batas_err=0.03, **lain):
    """Lengan `sisi` menjangkau titik dunia `target` (titik `ujung` di ruang tangan) dan sampai di f+dur.
    lain = kontrol pose lain (spine, neck, …) yang ikut berubah. Sudut dicari dengan coordinate descent (tanpa IK rig).
    Kembalikan galat (m); > batas_err dicetak sebagai peringatan."""
    fs = f + dur + int(dur * 0.5) + 1
    scn.frame_set(fs)
    for k, v in lain.items(): _set_raw(P, k, v)
    st = P["_state"]; s0 = st.get("sh" + sisi, (0, 0, 0)); e0 = st.get("el" + sisi, 0.12)
    tgt = Vector(target); u = Vector(ujung)
    lo = (-3.1, -0.5, -1.4, 0.0); hi = (1.2, 1.7, 1.4, 2.5)

    def err(p):
        _set_raw(P, "sh" + sisi, p[:3]); _set_raw(P, "el" + sisi, p[3]); bpy.context.view_layer.update()
        return (P["hand" + sisi].matrix_world @ u - tgt).length + 0.004 * abs(p[2]) + 0.002 * abs(p[1])
    best = None
    for awal in ([s0[0], s0[1], s0[2], e0], [-1.2, 0.2, 0.0, 0.9], [-1.8, 0.4, 0.3, 0.4], [-0.6, 0.6, -0.3, 1.4]):
        p = list(awal); e = err(p); step = 0.35
        while step > 0.004:
            maju = False
            for i in range(4):
                for d in (step, -step):
                    q = list(p); q[i] = max(lo[i], min(hi[i], q[i] + d)); eq = err(q)
                    if eq < e - 1e-6: p, e, maju = q, eq, True
            if not maju: step *= 0.5
        if best is None or e < best[1]: best = (p, e)
    p, e = best
    if e > batas_err: print(f"PERINGATAN raih {P['name']} {sisi} f{f}: galat {e:.3f} m")
    pose(P, f, dur=dur, overshoot=overshoot, **{"sh" + sisi: tuple(p[:3]), "el" + sisi: p[3]}, **lain)
    return e


def hadapkan(ob, ke, atas=(0, 0, 1)):
    """Putar objek supaya −Y lokalnya (muka layar/kertas) menghadap titik `ke`, +Z lokal sedekat mungkin ke `atas`."""
    d = (Vector(ke) - ob.matrix_world.translation).normalized()
    y = -d; z = Vector(atas); z = (z - y * z.dot(y)).normalized(); x = y.cross(z)
    m = Matrix((x, y, z)).transposed()
    ob.rotation_mode = "XYZ"; ob.rotation_euler = m.to_euler()


def tempel_tangan(P, sisi, ob, f):
    """Pada frame f (pose tangan sudah ditetapkan) tempelkan ob ke tangan tanpa mengubah posisi dunianya."""
    scn.frame_set(f); bpy.context.view_layer.update()
    mw = ob.matrix_world.copy(); h = P["hand" + sisi]
    ob.parent = h; ob.matrix_parent_inverse = h.matrix_world.inverted(); ob.matrix_world = mw


# ================================================================ Short 004 "Kok Disegel?" — properti baru
import bmesh
from kit import _mesh_from_bm


def tabung_uv(name, r, h, loc, m, seg=48, parent=None, u0=0.0, u1=1.0):
    """Tabung terbuka ber-UV melingkar (u = keliling, v = tinggi) — label botol. Sumbu Z, alas di z lokal 0. u 0,5 menghadap −Y."""
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new()
    bawah, atas = [], []
    for i in range(seg + 1):
        a = -math.pi / 2 + 2 * math.pi * (i / seg - 0.5)        # i = seg/2 → −π/2 → arah −Y
        bawah.append(bm.verts.new((r * math.cos(a), r * math.sin(a), 0)))
        atas.append(bm.verts.new((r * math.cos(a), r * math.sin(a), h)))
    for i in range(seg):
        f = bm.faces.new((bawah[i], bawah[i + 1], atas[i + 1], atas[i]))
        for lp, (u, v) in zip(f.loops, ((i / seg, 0), ((i + 1) / seg, 0), ((i + 1) / seg, 1), (i / seg, 1))):
            lp[uvl].uv = (u0 + (u1 - u0) * u, v)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.data.materials.append(m)
    for p in ob.data.polygons: p.use_smooth = True
    if parent: ob.parent = parent
    return ob


def botol_obat(nama, loc, jenis="82", parent=None, s=1.0, segel=False):
    """Botol obat bebas skala nyata (tinggi ±10 cm), muka label menghadap +X lokal. jenis "82" = putih bertutup merah, label merah polos (generik 1982);
    "id" = putih bertutup biru, label parasetamol Indonesia. Tutup di anak 'tutup' (bisa diputar/diangkat), mulut di z 'mulut'.
    segel=True → foil perak di mulut (anak 'foil'). Kembalikan dict root, badan, tutup, mulut (z), foil (atau None)."""
    root = empty(nama, loc); root.scale = (s,) * 3
    if parent: root.parent = parent
    plastik = M("plastik_botol", "#f3f1ea", rough=0.32, spec=0.5)
    r, h = 0.026, 0.074
    G(cyl(nama + "_badan", r, h, (0, 0, h / 2), plastik, parent=root, bevel=0.004, seg=40), 0.0016)
    G(cyl(nama + "_bahu", r, 0.012, (0, 0, h + 0.006), plastik, r2=0.017, parent=root, bevel=0.002, seg=40), 0.0016)
    G(cyl(nama + "_leher", 0.0165, 0.012, (0, 0, h + 0.018), plastik, parent=root, bevel=0.001, seg=40), 0.0012)
    mulut = h + 0.024
    torus(nama + "_bibir", 0.0158, 0.0012, (0, 0, mulut), plastik, parent=root, seg=32)
    lbl = mat_gambar("label_" + jenis, tekstur("label_1982.png" if jenis == "82" else "label_modern.png"), rough=0.45)
    tabung_uv(nama + "_label", r + 0.0006, 0.05, (0, 0, 0.012), lbl, parent=root).rotation_euler.z = math.pi / 2   # teks → +X lokal
    tp = empty(nama + "_tutup", (0, 0, mulut), root)
    wt = "#c8241f" if jenis == "82" else "#1f63b8"
    G(cyl(nama + "_tutup_m", 0.0192, 0.02, (0, 0, 0.008), M("tutup_" + jenis, wt, rough=0.4), parent=tp, bevel=0.002, seg=40), 0.0014)
    for i in range(36):                                               # gerigi tutup
        a = 2 * math.pi * i / 36
        box(nama + "_gerigi", (0.0016, 0.0016, 0.016), (0.0196 * math.cos(a), 0.0196 * math.sin(a), 0.008),
            M("tutup_" + jenis, wt, rough=0.4), rot=(0, 0, a), parent=tp, bevel=0)
    foil = None
    if segel:
        foil = foil_segel(nama + "_foil", root, mulut)
    return {"root": root, "tutup": tp, "mulut": mulut, "foil": foil, "r": r, "h": h}


def foil_segel(nama, induk, z):
    """Foil perak tipis di mulut botol. Kembalikan dict utuh (cakram) + sobek (cakram berlubang + sobekan melengkung, tersembunyi)."""
    perak = mat("foil_perak", "#dfe3e8", rough=0.4, metal=0.8)        # agak kasar: memantulkan cahaya, bukan cermin hitam
    utuh = cyl(nama + "_utuh", 0.0161, 0.0006, (0, 0, z + 0.0004), perak, parent=induk, bevel=0, seg=40)
    sb = empty(nama + "_sobek", (0, 0, z + 0.0004), induk)
    torus(nama + "_sisa_t", 0.0145, 0.0017, (0, 0, 0), perak, parent=sb, seg=40).scale = (1, 1, 0.25)   # cincin sisa foil di tepi
    cyl(nama + "_lubang", 0.0136, 0.0004, (0, 0, -0.0002), mat("lubang_botol", "#2a2622", rough=0.8), parent=sb, bevel=0, seg=32)
    lp = empty(nama + "_lipat", (0.0, 0.0135, 0.0004), sb)             # sobekan berengsel di tepi belakang, terlipat ke atas
    sphere(nama + "_kelopak", 0.0085, (0, -0.0078, 0), mat("foil_kelopak", "#eef0f3", rough=0.55, metal=0.35), scale=(1, 0.95, 0.05), parent=lp, seg=20)
    lp.rotation_euler = (-2.2, 0, 0.15)
    sb.scale = (0.0001,) * 3
    return {"utuh": utuh, "sobek": sb}


def sobekkan(foil, f):
    """Foil utuh → sobek di frame f (seketika). Lewat skala, supaya tidak bentrok dengan tampak_shot (hide_render)."""
    for ob, a, b in ((foil["utuh"], 1.0, 0.0001), (foil["sobek"], 0.0001, 1.0)):
        gerak(ob, [(1, (a,) * 3), (f - 1, (a,) * 3), (f, (b,) * 3)], "scale", interp="CONSTANT")


def pita_leher(nama, induk, z0, z1, r=0.0205):
    """Segel plastik bening ketat di tutup + leher (lapis 2)."""
    m = mat_alpha("plastik_segel", "#e9f2f6", 0.42, rough=0.08)
    ob = tabung_uv(nama, r, z1 - z0, (0, 0, z0), m, parent=induk)
    torus(nama + "_tepi", r, 0.0007, (0, 0, z0), m, parent=induk, seg=40)
    return ob


def kotak_karton(nama, loc, w=0.064, d=0.064, h=0.12, parent=None, warna="#f4f1ea"):
    """Kotak kardus botol (lapis 1): badan + dua tutup atas berengsel (anak 'tutupA', 'tutupB'); label merah di muka depan."""
    root = empty(nama, loc)
    if parent: root.parent = parent
    kd = M("karton", warna, rough=0.75)
    for nm, sz, lc in (("_dpn", (w, 0.002, h), (0, -d / 2, h / 2)), ("_blk", (w, 0.002, h), (0, d / 2, h / 2)),
                       ("_kiri", (0.002, d, h), (-w / 2, 0, h / 2)), ("_kanan", (0.002, d, h), (w / 2, 0, h / 2)),
                       ("_dasar", (w, d, 0.002), (0, 0, 0.001))):
        G(box(nama + nm, sz, lc, kd, parent=root, bevel=0), 0.0012)
    bidang(nama + "_muka", w * 0.96, h * 0.5, (0, -d / 2 - 0.0012, h * 0.5), M("karton_merah", "#c8241f", rough=0.6), parent=root)
    tutup = []
    for k, sy in (("A", -1), ("B", 1)):
        e = empty(f"{nama}_tutup{k}", (0, sy * d / 2, h), root)
        G(box(f"{nama}_tutup{k}_m", (w, d / 2, 0.002), (0, -sy * d / 4, 0), kd, parent=e, bevel=0), 0.0012)
        tutup.append(e)
    return {"root": root, "tutupA": tutup[0], "tutupB": tutup[1], "w": w, "d": d, "h": h}


# ---------------------------------------------------------------- tangan close-up (dari Krakatau set_B, skala nyata)
def tangan(nama, loc, rot=(0, 0, 0), kulit="#8d5b3c", lengan="#6f8a6a", lengan_tekstur="cloth", r_lengan=0.034, jempol_y=1):
    """Lengan + tangan kartun skala nyata, jari menunjuk +X lokal, telapak menghadap −Z lokal.
    jempol_y = +1/−1: sisi Y lokal tempat jempol & telunjuk (tangan kanan telapak-bawah = +1, kiri = −1).
    P['jari'] = [(pivot, pivot2)] 4 jari (0 = telunjuk … 3 = kelingking), P['jempol']. Ujung telunjuk lurus ≈ (0.127, 0.027·jempol_y, 0)."""
    KULIT = M("kulit_tgn", kulit, rough=0.55)
    LENGAN = mat_textured("lengan_" + lengan, lengan, lengan, lengan_tekstur, 30, rough=0.9)
    root = empty(nama, loc); root.rotation_euler = rot
    G(cyl(nama + "_lengan", r_lengan, 0.42, (-0.24, 0, 0), LENGAN, rot=(0, math.pi / 2, 0), r2=r_lengan * 0.88, parent=root), 0.002)
    G(torus(nama + "_manset", r_lengan * 0.91, 0.006, (-0.03, 0, 0), LENGAN, rot=(0, math.pi / 2, 0), parent=root), 0.0015)
    wr = empty(nama + "_pergelangan", (0, 0, 0), root)
    G(cyl(nama + "_tgl", 0.022, 0.05, (0.0, 0, 0), KULIT, rot=(0, math.pi / 2, 0), parent=wr), 0.0015)
    G(sphere(nama + "_telapak", 1.0, (0.045, 0, 0), KULIT, scale=(0.046, 0.04, 0.017), seg=20, parent=wr), 0.0015)
    jari = []
    for i, (dy, ln) in enumerate(((0.027, 0.036), (0.009, 0.042), (-0.009, 0.040), (-0.026, 0.032))):
        pv = empty(f"{nama}_jari{i}", (0.083, dy * jempol_y, 0.0), wr)
        # ruas = tabung lurus TANPA bevel (bevel bawaan 2 cm membuat ruas pendek jadi bola → jari tampak seperti manik-manik);
        # sendi & ujung = bola seukuran tabung, semuanya bergaris tepi sama supaya jari terbaca satu bentuk utuh
        sphere(f"{nama}_pangkal{i}", 0.0092, (0, 0, 0), KULIT, parent=pv, seg=24)      # sendi tanpa garis tepi: dua selubung garis yang berpotongan jadi bergerigi
        G(cyl(f"{nama}_ruas{i}a", 0.0086, ln * 0.55, (ln * 0.275, 0, 0), KULIT, rot=(0, math.pi / 2, 0), r2=0.0084, parent=pv, bevel=0, seg=16), 0.0012)
        pv2 = empty(f"{nama}_jari{i}b", (ln * 0.55, 0, 0), pv)
        G(cyl(f"{nama}_ruas{i}b", 0.0084, ln * 0.45, (ln * 0.225, 0, 0), KULIT, rot=(0, math.pi / 2, 0), r2=0.0078, parent=pv2, bevel=0, seg=24), 0.0012)
        G(sphere(f"{nama}_ujung{i}", 0.0078, (ln * 0.45, 0, 0), KULIT, parent=pv2, seg=24), 0.0012)
        sphere(f"{nama}_sendi{i}", 0.0090, (0, 0, 0), KULIT, parent=pv2, seg=24)
        sphere(f"{nama}_kuku{i}", 0.0062, (ln * 0.47, 0, 0.0045), mat("kuku_tgn", "#c79a80", rough=0.3), scale=(1, 0.9, 0.35), parent=pv2, seg=10)
        jari.append((pv, pv2))
    jp = empty(nama + "_jempol", (0.035, 0.036 * jempol_y, -0.004), wr); jp.rotation_euler = (0, 0, 0.9 * jempol_y)
    G(cyl(nama + "_jempol_m", 0.0098, 0.038, (0.019, 0, 0), KULIT, rot=(0, math.pi / 2, 0), r2=0.0092, parent=jp, bevel=0, seg=16), 0.0012)
    G(sphere(nama + "_jempol_p", 0.0100, (0, 0, 0), KULIT, parent=jp, seg=16), 0.0012)
    G(sphere(nama + "_jempol_u", 0.0092, (0.038, 0, 0), KULIT, parent=jp, seg=16), 0.0012)
    return {"root": root, "wr": wr, "jari": jari, "jempol": jp}


def jari_pose(Tg, f, tekuk, dur=6, jempol=None):
    """tekuk = (telunjuk, tengah, manis, kelingking) 0 = lurus, 1 = menggenggam. jempol = (rx, ry, rz) opsional."""
    # dur <= 1 = pose awal: satu key saja di f (tanpa key "sebelum"), supaya frame pertama shot tidak memakai jari lurus lalu meloncat
    for (pv, pv2), k in zip(Tg["jari"], tekuk):
        for ob, a in ((pv, 1.25), (pv2, 1.1)):
            if dur > 1: ob.keyframe_insert("rotation_euler", index=1, frame=f)
            ob.rotation_euler.y = a * k; ob.keyframe_insert("rotation_euler", index=1, frame=f + dur if dur > 1 else f)
    if jempol is not None:
        jp = Tg["jempol"]
        if dur > 1: jp.keyframe_insert("rotation_euler", frame=f)
        jp.rotation_euler = jempol; jp.keyframe_insert("rotation_euler", frame=f + dur if dur > 1 else f)


def gerak(ob, keys, path="location", interp=None):
    """keys = [(frame, nilai)] — key lokasi/rotasi objek (ease Bézier bawaan)."""
    for f, v in keys:
        setattr(ob, path, v); ob.keyframe_insert(path, frame=f)
    fs = {round(f) for f, _ in keys}           # hanya kunci ini (kunci baru mewarisi interpolasi kunci sebelumnya)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == path:
            for k in fc.keyframe_points:
                if round(k.co.x) in fs: k.interpolation = interp or "BEZIER"


# ---------------------------------------------------------------- rak toko 1982 & keranjang kawat
def rak_toko(nama, loc, rotz=0.0, panjang=2.4, tinggi=1.8, tingkat=5, dalam=0.42, warna="#d9d4c6", isi=None, seed=1):
    """Rak gondola logam-kayu era 80-an menghadap −Y lokal. isi(nama, loc_lokal_ambang, parent) dipanggil per slot (opsional)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    lg = M("rak_logam", warna, rough=0.45, metal=0.3)
    G(box(nama + "_punggung", (panjang, 0.03, tinggi), (0, dalam / 2, tinggi / 2), lg, parent=root, bevel=0.004), 0.004)
    for sx in (-1, 1):
        G(box(nama + "_sisi", (0.03, dalam, tinggi), (sx * panjang / 2, 0, tinggi / 2), lg, parent=root, bevel=0.004), 0.004)
    G(box(nama + "_kaki", (panjang, dalam + 0.04, 0.12), (0, 0, 0.06), M("rak_kaki", "#7b6f5e", rough=0.6), parent=root, bevel=0.004), 0.004)
    zs = [0.16 + i * (tinggi - 0.3) / (tingkat - 1) for i in range(tingkat)]
    hrg = mat_gambar("harga_82", tekstur("harga_82.png"), rough=0.6)
    for z in zs:
        G(box(nama + "_papan", (panjang, dalam, 0.02), (0, 0, z), lg, parent=root, bevel=0.003), 0.003)
        bidang(nama + "_harga", panjang, 0.035, (0, -dalam / 2 - 0.006, z - 0.006), hrg, parent=root)
    if isi:
        r = random.Random(seed)
        for z in zs[:-1] if tinggi > 1.5 else zs:
            isi(nama, z + 0.011, root, r)
    return root, zs


def keranjang_kawat(nama, loc, rotz=0.0, warna="#b9bdc2", parent=None):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    if parent: root.parent = parent
    kw = M("kawat", warna, rough=0.3, metal=0.9)
    w, d, h = 0.42, 0.28, 0.2
    for z in (0.005, h * 0.5, h):
        for (a, b) in (((-w / 2, -d / 2), (w / 2, -d / 2)), ((w / 2, -d / 2), (w / 2, d / 2)), ((w / 2, d / 2), (-w / 2, d / 2)), ((-w / 2, d / 2), (-w / 2, -d / 2))):
            rod(nama + "_k", (a[0], a[1], z), (b[0], b[1], z), 0.003, kw, parent=root, seg=6)
    for i in range(9):
        x = -w / 2 + i * w / 8
        for y in (-d / 2, d / 2): rod(nama + "_v", (x, y, 0.005), (x, y, h), 0.0025, kw, parent=root, seg=6)
        rod(nama + "_b", (x, -d / 2, 0.005), (x, d / 2, 0.005), 0.0025, kw, parent=root, seg=6)
    for sy in (-1, 1):
        rod(nama + "_gagang", (-0.12, sy * d / 2, h), (0.12, sy * d / 2, h + 0.12), 0.005, M("gagang", "#c8241f", rough=0.5), parent=root, seg=8)
    return root


def kotak_obat3d(nama, loc, varian=0, parent=None, rotz=0.0, segel="utuh", w=0.112, h=0.07, d=0.035):
    """Kotak obat bebas Indonesia (karton), muka bergambar menghadap −Y lokal, alas di z lokal 0.
    segel: None / "utuh" / "sobek" — stiker segel melintang di tepi atas kanan (muka depan → atas).
    Kembalikan dict root, stiker (list objek)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    if parent: root.parent = parent
    warna = ("#e8572a", "#2a7de1", "#7a4cc2", "#1f9d6a", "#d23a5a")[varian % 5]
    G(box(nama + "_badan", (w, d, h), (0, 0, h / 2), M("karton_" + warna, warna, rough=0.6), parent=root, bevel=0.0015), 0.0012)
    muka = mat_gambar(f"kotak_obat_{varian % 5}", tekstur(f"kotak_obat_{varian % 5}.png"), rough=0.5)
    bidang(nama + "_muka", w * 0.995, h * 0.99, (0, -d / 2 - 0.0004, h / 2), muka, parent=root)
    stiker = []
    if segel:
        ms = mat_gambar("stiker_segel", tekstur("stiker_segel.png"), rough=0.3)
        x = w / 2 - 0.022
        if segel == "utuh":
            stiker.append(bidang(nama + "_segel_dpn", 0.022, 0.016, (x, -d / 2 - 0.0008, h - 0.008), ms, parent=root))
            s2 = bidang(nama + "_segel_atas", 0.022, 0.016, (x, -d / 2 + 0.008, h + 0.0008), ms, parent=root)
            s2.rotation_euler = (-math.pi / 2, 0, 0); stiker.append(s2)
        else:   # sobek: dua sobekan bergeser & melengkung, celah gelap di tengah tepi
            a = bidang(nama + "_segel_dpn", 0.022, 0.011, (x, -d / 2 - 0.0008, h - 0.0105), ms, parent=root)
            a.rotation_euler = (0, 0.12, 0); stiker.append(a)
            b = bidang(nama + "_segel_atas", 0.022, 0.011, (x + 0.002, -d / 2 + 0.0095, h + 0.0035), ms, parent=root)
            b.rotation_euler = (-math.pi / 2 + 0.5, 0.0, 0.18); stiker.append(b)
            stiker.append(box(nama + "_celah", (0.02, 0.004, 0.0016), (x, -d / 2 + 0.0005, h - 0.0005), M("celah_kotak", "#5a4636", rough=0.8),
                              parent=root, bevel=0))
    return {"root": root, "stiker": stiker, "w": w, "h": h, "d": d}


def keranjang_hijau(nama, loc, rotz=0.0, parent=None):
    """Keranjang belanja plastik hijau (minimarket) dengan dua gagang; alas di z lokal 0. Kembalikan root + titik gagang."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    if parent: root.parent = parent
    hj = M("keranjang_hijau", "#2f9e4f", rough=0.45)
    w, d, h, t = 0.42, 0.28, 0.2, 0.008
    G(box(nama + "_alas", (w - 0.03, d - 0.03, t), (0, 0, t / 2), hj, parent=root, bevel=0.003), 0.002)
    for nm, sz, lc in (("_dpn", (w, t, h), (0, -d / 2, h / 2)), ("_blk", (w, t, h), (0, d / 2, h / 2)),
                       ("_ki", (t, d, h), (-w / 2, 0, h / 2)), ("_ka", (t, d, h), (w / 2, 0, h / 2))):
        G(box(nama + nm, sz, lc, hj, parent=root, bevel=0.003), 0.002)
    lub = M("keranjang_lubang", "#1f6b35", rough=0.6)
    for sy in (-1, 1):                                                # lubang-lubang anyaman (persegi gelap)
        for i in range(6):
            for j in range(2):
                bidang(nama + "_lb", 0.04, 0.035, (-0.15 + i * 0.06, sy * (d / 2 + t / 2 + 0.0005), 0.06 + j * 0.07), lub, parent=root,
                       rot=(0, 0, math.pi if sy > 0 else 0))
    gg = empty(nama + "_gagang", (0, 0, h + 0.13), root)
    for sx in (-1, 1):
        rod(nama + "_gg", (sx * 0.16, 0, h), (sx * 0.05, 0, h + 0.13), 0.007, M("gagang_hitam", "#2a2a2a", rough=0.5), parent=root, seg=8)
    rod(nama + "_gg_atas", (-0.05, 0, h + 0.13), (0.05, 0, h + 0.13), 0.009, M("gagang_hitam", "#2a2a2a", rough=0.5), parent=root, seg=8)
    return {"root": root, "gagang": gg}


def mat_catur(name, c1, c2, ukuran=0.3, rough=0.4):
    """Lantai linoleum kotak-kotak (papan catur), koordinat objek dalam meter."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    tc = N.new("ShaderNodeTexCoord"); ck = N.new("ShaderNodeTexChecker"); ck.inputs["Scale"].default_value = 1.0 / ukuran
    ck.inputs["Color1"].default_value = (*lin(c1), 1); ck.inputs["Color2"].default_value = (*lin(c2), 1)
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.5, 0.5, 0.5)
    L.new(tc.outputs["Object"], mp.inputs[0]); L.new(mp.outputs[0], ck.inputs["Vector"]); L.new(ck.outputs["Color"], b.inputs["Base Color"])
    return m


def sumber_koleksi(nama):
    """Koleksi sumber instance (tidak dirender langsung). Kembalikan koleksi; objek dibuat lalu dipindah ke sini."""
    c = bpy.data.collections.get(nama)
    if c: return c
    c = bpy.data.collections.new(nama); scn.collection.children.link(c)
    bpy.context.view_layer.layer_collection.children[nama].exclude = True
    return c


def pindah_ke(ob, coll):
    for o in [ob] + list(ob.children_recursive):
        for c in list(o.users_collection): c.objects.unlink(o)
        coll.objects.link(o)


def botol82_ringan():
    """Botol 1982 ringan (tanpa gerigi) sebagai koleksi instance 'SRC_botol82'. Alas di z 0, label menghadap +X."""
    c = bpy.data.collections.get("SRC_botol82")
    if c: return c
    c = sumber_koleksi("SRC_botol82")
    root = empty("src_botol82", (0, 0, 0))
    plastik = M("plastik_botol", "#f3f1ea", rough=0.32, spec=0.5)
    r, h = 0.026, 0.074
    G(cyl("src_b82_badan", r, h, (0, 0, h / 2), plastik, parent=root, bevel=0.003, seg=20), 0.0016)
    G(cyl("src_b82_bahu", r, 0.012, (0, 0, h + 0.006), plastik, r2=0.017, parent=root, bevel=0.002, seg=20), 0.0016)
    G(cyl("src_b82_tutup", 0.0192, 0.022, (0, 0, h + 0.023), M("tutup_82", "#c8241f", rough=0.4), parent=root, bevel=0.002, seg=20), 0.0014)
    lbl = mat_gambar("label_82", tekstur("label_1982.png"), rough=0.45)
    tabung_uv("src_b82_label", r + 0.0006, 0.05, (0, 0, 0.012), lbl, parent=root, seg=24).rotation_euler.z = math.pi / 2
    pindah_ke(root, c)
    return c


def instance(nama, coll, loc, rotz=0.0, s=1.0, parent=None):
    e = bpy.data.objects.new(nama, None); e.instance_type = "COLLECTION"; e.instance_collection = coll
    scn.collection.objects.link(e); e.location = loc; e.rotation_euler = (0, 0, rotz); e.scale = (s,) * 3
    if parent: e.parent = parent
    return e


def kasir_lama(nama, loc, rotz=0.0):
    """Mesin kasir mekanik era 70–80-an (logam krem, tombol bulat, jendela angka) di atas meja kasir."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    lg = M("kasir_lama", "#d6c8a8", rough=0.35, metal=0.5)
    G(box(nama + "_badan", (0.42, 0.4, 0.22), (0, 0, 0.11), lg, parent=root, bevel=0.03), 0.006)
    G(box(nama + "_kepala", (0.36, 0.14, 0.16), (0, 0.1, 0.3), lg, parent=root, bevel=0.03), 0.006)
    bidang(nama + "_angka", 0.24, 0.06, (0, 0.029, 0.32), mat("jendela_angka", "#2a2a2a", emit="#ffcf6a", strength=0.6), parent=root)
    tb = M("tombol_kasir", "#f3efe6", rough=0.4)
    for i in range(6):
        for j in range(3):
            cyl(nama + "_tb", 0.014, 0.02, (-0.15 + i * 0.06, -0.12 + j * 0.05, 0.225 + j * 0.012), tb, parent=root, bevel=0.003, seg=12)
    G(box(nama + "_laci", (0.4, 0.38, 0.06), (0, -0.02, -0.03), M("laci", "#8a7a5a", rough=0.5), parent=root, bevel=0.01), 0.004)
    return root
