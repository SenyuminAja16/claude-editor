"""Pustaka properti Short 003 "Pernah Baca Ini?" — disalin dari Short 002 (set_A … set_E lewat `import pustaka as P`); properti baru di akhir file.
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


def asap_terus(nama, pusat, f0, f1, tiap=4, skala=1.0, seed=5, naik=7.0, warna=("#3a3532", "#55504b", "#6e6862"), lebar=1.5):
    """Kolom asap gelap yang terus keluar (gumpal baru tiap `tiap` frame, naik & melebar, hidup ±3 dtk)."""
    rr = random.Random(seed); p0 = Vector(pusat); s = skala; obs = []
    ms = [mat(f"{nama}_m{i}", c, rough=1.0) for i, c in enumerate(warna)]
    ms.append(mat(f"{nama}_pijar", "#3a2a22", emit="#ff7a10", strength=0.6))
    hidup_ = 72
    for k, fa in enumerate(range(f0 - hidup_ + tiap, f1, tiap)):    # mulai sebelum f0 supaya kolom sudah penuh di f0
        if fa + hidup_ <= f0 + 4: continue
        r = rr.uniform(0.8, 1.4) * s
        o = G(_lumpy(sphere(f"{nama}{k}", r, tuple(p0), ms[k % len(ms)], seg=16), kuat=0.3 * s, skala=0.6 * s, seed=k + 70), 0.015 * s)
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
    if konstan:
        ad = inp.id_data.animation_data; full = inp.path_from_id("default_value")
        for fc in ad.action.fcurves:
            if fc.data_path == full:
                for k in fc.keyframe_points:
                    if int(round(k.co[0])) == f: k.interpolation = "CONSTANT"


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
