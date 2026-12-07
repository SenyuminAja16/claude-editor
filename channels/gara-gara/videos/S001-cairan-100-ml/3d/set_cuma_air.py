"""Set 3D Short 001 "Cuma Air?" (storyboard.md, 2026-11-12). Tahap 1: bangun set + gambar diam per set untuk ditinjau pemilik.
blender -b --gpu-backend vulkan -P set_cuma_air.py -- --set A|D|B|C [--cam NAMA]
(Juga pustaka set untuk adegan_cuma_air.py — animasi semua shot.) [--res 1080x1920] [--samples 32] [--out DIR]

A = pos pemeriksaan bandara Indonesia (hari ini), D = varian Dublin (set A dirias ulang), B = ruang penyidik London 2006,
C = kamar mandi rumah. Semua aset dari primitif + tekstur buatan sendiri (tekstur.py). Tanpa logo/merek sungguhan.
Sumbu: lantai z=0, ban berjalan sepanjang X (penumpang bergerak ke +X), jendela/latar di +Y, kamera umumnya dari −Y.
"""
import sys, math, os, random
_ROOT = os.environ.get("STUDIO_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))
import bpy
from mathutils import Vector
from kit import *
import kit; kit.POTRET_LEBAR = 1.0   # dibingkai sebelum kamera potret dilebarkan (2026-11-17)
from tokoh import *

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "tekstur")
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
SET = opt("--set", "A")
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/cuma-air"))
RES = tuple(int(x) for x in opt("--res", "1080x1920").split("x"))
RND = random.Random(3)

reset()
scn = setup_render(RES, 24, samples=int(opt("--samples", 32)), frames=(1, 1))
try:
    scn.eevee.use_raytracing = True; scn.eevee.ray_tracing_method = "SCREEN"
    scn.eevee.ray_tracing_options.resolution_scale = "2"
except Exception as e: print("raytracing:", e)
GARIS = []                      # objek properti yang diberi garis tepi kartun
def G(ob):
    GARIS.append(ob); return ob


# ================= bahan & bentuk pembantu =================
def mat_alpha(name, color, alpha, rough=0.08, spec=0.6):
    m = mat(name, color, rough=rough, spec=spec)
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value = alpha
    for a, v in (("surface_render_method", "DITHERED"), ("use_transparent_shadow", True)):
        try: setattr(m, a, v)
        except Exception: pass
    return m


def mat_img(name, file, emit=0.0, rough=0.6):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    tx = N.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(os.path.join(TEX, file))
    L.new(tx.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if emit:
        L.new(tx.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m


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


def mat_hujan(name):
    """Kaca jendela malam berhujan: biru gelap berpendar + guratan air vertikal."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (28, 28, 1.2)
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0
    rp = N.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].position = 0.55
    rp.color_ramp.elements[0].color = (*lin("#14203a"), 1); rp.color_ramp.elements[1].color = (*lin("#6f86ad"), 1)
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    L.new(nz.outputs["Fac"], rp.inputs["Fac"]); L.new(rp.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Base Color"].default_value = (*lin("#101826"), 1); b.inputs["Emission Strength"].default_value = 0.9
    b.inputs["Roughness"].default_value = 0.05
    return m


def bidang(name, w, h, loc, m, rotz=0.0, parent=None, rot=None):
    """Bidang ber-UV di bidang x–z, menghadap −Y (gambar tegak). Untuk papan, layar, kartu."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc; ob.rotation_euler = rot or (0, 0, rotz)
    ob.data.materials.append(m)
    if parent: ob.parent = parent
    return ob


KACA_BOTOL = mat_alpha("botol_bening", "#e8f6fb", 0.28)
AIR = mat_alpha("air", "#9fd3ec", 0.55, rough=0.05)


def botol(name, loc, h=0.24, r=0.036, isi=AIR, tutup="#2f6fb5", frac=0.8, label=None, rot=(0, 0, 0), parent=None, badan=KACA_BOTOL):
    """Botol plastik: badan, bahu, leher, tutup, isi, pita label. Akar di dasar botol."""
    root = empty(name, loc, parent); root.rotation_euler = rot
    hb = h * 0.66
    cyl(name + "_badan", r, hb, (0, 0, hb / 2), badan, parent=root, bevel=0.006)
    cyl(name + "_bahu", r, h * 0.16, (0, 0, hb + h * 0.08), badan, r2=r * 0.42, parent=root, bevel=0)
    cyl(name + "_leher", r * 0.42, h * 0.1, (0, 0, h * 0.87), badan, parent=root, bevel=0)
    G(cyl(name + "_tutup", r * 0.48, h * 0.07, (0, 0, h * 0.955), mat("tutup_" + tutup, tutup, rough=0.4), parent=root, bevel=0.004))
    if isi is not None and frac:
        cyl(name + "_isi", r * 0.92, hb * frac, (0, 0, hb * frac / 2 + 0.004), isi, parent=root, bevel=0)
    if label:
        cyl(name + "_label", r * 1.015, h * 0.22, (0, 0, h * 0.38), mat("label_" + label, label, rough=0.5), parent=root, bevel=0)
    return root


def tanaman(name, loc, s=1.0):
    root = empty(name, loc)
    G(cyl(name + "_pot", 0.28 * s, 0.5 * s, (0, 0, 0.25 * s), mat("pot", "#c9c2b6", rough=0.6), r2=0.22 * s, parent=root))
    daun = mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7)
    for i in range(9):
        a = i * 2.4; rr = (0.12 + 0.1 * (i % 3)) * s
        G(sphere(name + "_d", (0.22 + 0.05 * (i % 2)) * s, (rr * math.cos(a), rr * math.sin(a), (0.75 + 0.18 * (i % 4)) * s), daun,
                 scale=(1, 1, 1.25), seg=12, parent=root))
    return root


def nampan(name, loc, parent=None, warna="#8d969e"):
    m = mat("nampan_" + warna, warna, rough=0.5)
    root = empty(name, loc, parent)
    G(box(name + "_dasar", (0.62, 0.44, 0.02), (0, 0, 0.01), m, parent=root, bevel=0.008))
    for sx, sy, sz in ((0.31, 0, (0.02, 0.44, 0.09)), (-0.31, 0, (0.02, 0.44, 0.09)), (0, 0.22, (0.62, 0.02, 0.09)), (0, -0.22, (0.62, 0.02, 0.09))):
        G(box(name + "_tepi", sz, (sx, sy, 0.045), m, parent=root, bevel=0.006))
    return root


def ransel(name, parent, warna="#2b3a55", loc=(0, 0.25, 0.22), rot=(0, 0, 0)):
    m = mat("ransel_" + warna, warna, rough=0.8)
    b = G(box(name, (0.36, 0.17, 0.44), loc, m, rot=rot, parent=parent, bevel=0.06))
    G(box(name + "_saku", (0.26, 0.06, 0.18), (0, 0.1, -0.08), m, parent=b, bevel=0.03))
    return b


def koper(name, loc, warna="#3c6e8f", rotz=0.0):
    m = mat("koper_" + warna, warna, rough=0.45)
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz)
    G(box(name + "_badan", (0.42, 0.26, 0.62), (0, 0, 0.36), m, parent=root, bevel=0.05))
    hm = mat("gagang", "#2a2a2e", rough=0.4, metal=0.5)
    for sx in (-0.12, 0.12): rod(name + "_t", (sx, 0.1, 0.66), (sx, 0.1, 0.98), 0.012, hm, parent=root)
    G(box(name + "_g", (0.28, 0.03, 0.03), (0, 0.1, 0.98), hm, parent=root, bevel=0.01))
    for sx in (-0.15, 0.15): cyl(name + "_roda", 0.035, 0.03, (sx, 0.08, 0.035), hm, rot=(0, math.pi / 2, 0), parent=root)
    return root


HIDUP = (1, 2)                  # rentang gerak diam; adegan_cuma_air.py mengganti ke (1, END)
def T(nama, loc, rz, **k):
    k.setdefault("seed", sum(map(ord, nama)) % 997)  # deterministik (hash() acak per proses)
    P = tokoh(nama, loc, rotz=rz, **k); hidup(P, *HIDUP)
    if HIDUP[1] > 2: kedip_acak(P, HIDUP[0], HIDUP[1], rata=66)
    return P


def pegang(P, sisi, ob, dz=-0.07, dy=0.0):
    """Taruh benda (tegak di dunia) di telapak tangan pada frame sekarang, lalu ikut tangan (parent jaga transform)."""
    bpy.context.view_layer.update(); scn.frame_set(scn.frame_current)
    h = P["hand" + sisi]; ob.location = h.matrix_world.translation + Vector((0, dy, dz))
    bpy.context.view_layer.update()
    mw = ob.matrix_world.copy(); ob.parent = h; ob.matrix_parent_inverse = h.matrix_world.inverted(); ob.matrix_world = mw


def hijab(P, warna):
    """Kerudung: kubah menutup kepala dengan bukaan wajah + jatuhan kain ke bahu."""
    m = mat("hijab_" + warna, warna, rough=0.85)
    h = P["head"]
    G(sphere(P["name"] + "_hijab", 0.372, (0, 0.01, 0.0), m, seg=36, parent=h,
             cut=lambda c: c.y < -0.12 and abs(c.x) < 0.27 and -0.30 < c.z < 0.24))
    G(cyl(P["name"] + "_jatuhan", 0.33, 0.26, (0, 0.0, 0.43), m, r2=0.24, parent=P["spine"], bevel=0))
    for ob in list(h.children):
        if "_rambut" in ob.name or "_telinga" in ob.name: ob.hide_render = True


def rompi(P, warna="#1f3354"):
    m = mat("rompi_" + warna, warna, rough=0.75)
    v = sphere(P["name"] + "_rompi", 1.0, (0, 0.0, 0.22), m, scale=(0.265, 0.205, 0.285), seg=32, parent=P["spine"],
               cut=lambda c: (c.y < -0.55 and abs(c.x) < 0.22) or c.z < -0.75)
    G(v); box(P["name"] + "_lencana", (0.07, 0.01, 0.05), (-0.13, -0.2, 0.33), mat("lencana", "#d8b13a", rough=0.3, metal=0.6), parent=P["spine"])
    return v


# ================= set A / D: pos pemeriksaan bandara =================
def set_bandara(dublin=False):
    W = bpy.data.worlds.new("siang"); scn.world = W; W.use_nodes = True
    bg = W.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*lin("#b9d4ee" if not dublin else "#c9dbe8"), 1)
    bg.inputs["Strength"].default_value = 0.55
    lantai = mat_ubin("lantai_d" if dublin else "lantai", "#e6e3dc" if dublin else "#d6c8b2", "#dedad2" if dublin else "#cbbca5", "#9a8b74", 0.8,
                      rough=0.22, bintik="#a89a86" if not dublin else "#b9b6ae")
    G(box("lantai", (40, 30, 0.1), (0, -3, -0.05), lantai, bevel=0))
    dinding = mat("dinding_d" if dublin else "dinding", "#e8eeec" if dublin else "#ead9bd", rough=0.8)
    plafon = mat("plafon", "#f1efe9", rough=0.9)
    box("plafon", (40, 18, 0.1), (0, -3, 4.35), plafon, bevel=0)
    lampu = mat("lampu_plafon", "#ffffff", emit="#fff6e6", strength=3)
    for x in range(-8, 10, 3):
        for y in (-6, -2.5, 1.5, 4.5):
            box("panel_lampu", (1.8, 0.35, 0.03), (x, y, 4.29), lampu, bevel=0)
    # dinding jendela di +Y
    rangka = mat("rangka", "#5d6670", rough=0.4, metal=0.5)
    G(box("ambang", (40, 0.3, 0.55), (0, 6.1, 0.275), dinding, bevel=0.02))
    box("balok_atas", (40, 0.4, 0.5), (0, 6.1, 4.1), dinding, bevel=0)
    for x in range(-19, 20, 2): G(box("mulion", (0.1, 0.16, 3.4), (x, 6.0, 2.25), rangka, bevel=0.01))
    G(box("transom", (40, 0.12, 0.08), (0, 6.0, 2.9), rangka, bevel=0))
    # luar: apron, pesawat, terminal jauh
    box("apron", (200, 120, 0.1), (0, 66, -0.12), mat_textured("beton", "#a7a59c", "#94928a", "cloth", 1.5, rough=0.9), bevel=0)
    garis_k = mat("garis_kuning", "#e8c23a", rough=0.6)
    box("marka", (0.25, 60, 0.01), (2, 40, -0.06), garis_k, bevel=0); box("marka2", (40, 0.25, 0.01), (2, 18, -0.06), garis_k, bevel=0)
    pesawat(( -2 if not dublin else 6, 26, 0), dublin)
    box("terminal_jauh", (120, 8, 9), (0, 80, 4.5), mat("terminal_jauh", "#c7c2b8", rough=0.9), bevel=0)
    # dinding kiri & kanan, tiang
    box("dinding_kiri", (0.3, 18, 4.4), (-11, -3, 2.2), dinding, bevel=0)
    box("dinding_kanan", (0.3, 18, 4.4), (11, -3, 2.2), dinding, bevel=0)
    for x in (-7.5, 8.5):
        G(cyl("tiang", 0.35, 4.3, (x, 3.6, 2.15), dinding, seg=32))
    # papan gantung judul
    if dublin:
        bidang("papan_security", 3.2, 0.96, (-1.6, 1.9, 3.55), mat_img("img_security", "papan_security.png", emit=0.6))
    else:
        bidang("papan_judul", 3.8, 0.72, (-1.0, 1.9, 3.55), mat_img("img_judul", "papan_pemeriksaan.png", emit=0.5))
    for x in ((-2.6, 0.6) if not dublin else (-3.0, -0.2)):
        rod("kawat", (x, 1.9, 3.9), (x, 1.9, 4.3), 0.006, rangka)
    # ---- ban berjalan & mesin ----
    Y = 0.8
    baja = mat("baja", "#8f979e", rough=0.35, metal=0.7)
    rol = mat("rol", "#c3c9cf", rough=0.25, metal=0.8)
    sabuk = mat("sabuk", "#2b2d31", rough=0.8)
    def meja_rol(name, x0, x1):
        cx = (x0 + x1) / 2; L_ = x1 - x0
        for sy in (-0.43, 0.43): G(box(name + "_sisi", (L_, 0.05, 0.1), (cx, Y + sy, 0.74), baja, bevel=0.01))
        for x in (x0 + 0.1, x1 - 0.1):
            for sy in (-0.38, 0.38): G(box(name + "_kaki", (0.06, 0.06, 0.7), (x, Y + sy, 0.35), baja, bevel=0.005))
        x = x0 + 0.08
        while x < x1 - 0.05:
            cyl(name + "_rol", 0.032, 0.82, (x, Y, 0.765), rol, rot=(math.pi / 2, 0, 0), seg=12, bevel=0); x += 0.13
    meja_rol("masuk", -5.4, -1.45)
    meja_rol("keluar", 1.45, 4.9)
    if not dublin:
        badan = mat("mesin", "#cdd5dc", rough=0.45); aksen = mat("aksen", "#1f3354", rough=0.5)
        G(box("mesin_bawah", (2.9, 1.2, 0.65), (0, Y, 0.475), badan, bevel=0.05))
        G(box("mesin_atas", (2.9, 1.2, 0.42), (0, Y, 1.61), badan, bevel=0.1))
        for sy in (-0.51, 0.51): G(box("mesin_sisi", (2.9, 0.18, 0.62), (0, Y + sy, 1.11), badan, bevel=0.03))
        G(box("mesin_garis", (2.92, 1.22, 0.07), (0, Y, 1.36), aksen, bevel=0.01))
        box("mesin_lampu", (0.12, 0.02, 0.06), (1.1, Y - 0.61, 1.62), mat("led_hijau", "#62e08a", emit="#62e08a", strength=8))
        box("mesin_tanda", (0.36, 0.02, 0.24), (-0.9, Y - 0.61, 1.62), mat_img("img_stiker", "stiker_larangan.png", emit=0.2))
    else:  # pemindai CT: lebih besar, membulat, cincin teal menyala di mulut terowongan
        badan = mat("ct", "#eef2f3", rough=0.35); aksen = mat("ct_aksen", "#2b6f68", rough=0.4)
        G(box("ct_bawah", (3.6, 1.5, 0.65), (0, Y, 0.475), badan, bevel=0.12))
        G(box("ct_atas", (3.6, 1.5, 0.75), (0, Y, 1.78), badan, bevel=0.3))
        for sy in (-0.64, 0.64): G(box("ct_sisi", (3.6, 0.22, 0.65), (0, Y + sy, 1.12), badan, bevel=0.05))
        teal = mat("teal_nyala", "#59e3cf", emit="#59e3cf", strength=10)
        for sx in (-1.81, 1.81):
            box("cincin_a", (0.03, 1.0, 0.04), (sx, Y, 1.44), teal, bevel=0); box("cincin_b", (0.03, 1.0, 0.04), (sx, Y, 0.8), teal, bevel=0)
            for sy in (-0.5, 0.5): box("cincin_c", (0.03, 0.04, 0.64), (sx, Y + sy, 1.12), teal, bevel=0)
        G(box("ct_garis", (3.62, 1.52, 0.06), (0, Y, 2.0), aksen, bevel=0.01))
    hx = 1.45 if not dublin else 1.8
    box("sabuk_dalam", (2 * hx, 0.82, 0.02), (0, Y, 0.8), sabuk, bevel=0)
    tirai = mat("tirai", "#2f3238", rough=0.7)
    for sx in (-hx - 0.01, hx + 0.01):
        for i in range(7):
            box("tirai", (0.012, 0.11, 0.56), (sx, Y - 0.36 + i * 0.12, 1.1), tirai, bevel=0)
    # ---- gerbang detektor logam di jalur penumpang (Y −1.2) ----
    gm = mat("gerbang", "#b9c1c8" if not dublin else "#dfe5e8", rough=0.4)
    for sy in (-0.75, -1.7): G(box("gerbang_tiang", (0.3, 0.14, 2.2), (-0.6, sy, 1.1), gm, bevel=0.04))
    G(box("gerbang_atas", (0.36, 1.1, 0.22), (-0.6, -1.225, 2.28), gm, bevel=0.05))
    box("gerbang_led", (0.02, 0.4, 0.05), (-0.79, -1.225, 2.28), mat("led_hijau", "#62e08a", emit="#62e08a", strength=8))
    # ---- meja periksa, meja monitor ----
    G(box("meja_periksa", (1.6, 0.9, 0.06), (6.1, Y, 0.86), mat("meja_baja", "#b8c0c6", rough=0.3, metal=0.6), bevel=0.02))
    for x in (5.4, 6.8):
        for sy in (-0.35, 0.35): G(box("kaki_meja", (0.05, 0.05, 0.83), (x, Y + sy, 0.415), baja))
    G(box("meja_monitor", (1.4, 0.7, 0.05), (0.2, 2.3, 0.78), mat_textured("kayu_meja", "#9b7a58", "#86664a", "wood", 3), bevel=0.02))
    for sx in (-0.6, 0.6): G(box("kaki_mm", (0.05, 0.6, 0.76), (0.2 + sx, 2.3, 0.38), baja))
    G(box("monitor", (1.16, 0.06, 0.72), (0.2, 2.15, 1.25), mat("monitor", "#23262b", rough=0.4), bevel=0.02))
    bidang("layar", 1.08, 0.64, (0.2, 2.185, 1.25), mat_img("img_layar", "layar_tas.png" if not dublin else "layar_ct.png", emit=1.4), rotz=math.pi)
    G(box("kaki_monitor", (0.08, 0.05, 0.12), (0.2, 2.12, 0.85), mat("monitor", "#23262b")))
    G(box("kursi", (0.5, 0.5, 0.08), (0.2, 3.0, 0.48), mat("kursi", "#3a3f46", rough=0.6), bevel=0.03))
    G(box("kursi_sandar", (0.5, 0.08, 0.5), (0.2, 3.25, 0.8), mat("kursi", "#3a3f46"), bevel=0.03))
    # ---- nampan di meja rol ----
    nampan("nampan1", (-3.6, Y, 0.8)); nampan("nampan2", (-2.6, Y, 0.8)); nampan("nampan3", (2.6, Y, 0.8))
    G(box("tas_nampan", (0.4, 0.26, 0.2), (-2.65, Y, 0.92), mat("ransel_#2b3a55", "#2b3a55", rough=0.8), bevel=0.05))
    botol("botol_nampan", (-2.4, Y - 0.1, 0.82), h=0.26, r=0.04, label="#3a8fd0")
    G(box("laptop", (0.38, 0.26, 0.02), (-3.6, Y, 0.83), mat("laptop", "#4b5058", rough=0.3, metal=0.5), bevel=0.005))
    # ---- antrean bertali (+ papan 100 ml) ----
    tiang_m = mat("tiang_antre", "#c9ced3", rough=0.2, metal=0.9); pita = mat("pita_antre", "#1f3354" if not dublin else "#1d5c47", rough=0.6)
    pos_t = [(-9.5, -1.0), (-7.5, -1.0), (-5.5, -1.0), (-9.5, -2.4), (-7.5, -2.4), (-5.5, -2.4), (-9.5, -3.8), (-7.5, -3.8), (-5.5, -3.8)]
    for x, y in pos_t:
        G(cyl("tiang_a", 0.03, 0.95, (x, y, 0.475), tiang_m, seg=12)); G(cyl("alas_a", 0.17, 0.03, (x, y, 0.015), tiang_m))
    for (a, b) in ((0, 1), (1, 2), (3, 4), (4, 5), (6, 7), (7, 8), (3, 6)):
        (x0, y0), (x1, y1) = pos_t[a], pos_t[b]
        box("pita", (abs(x1 - x0) + 0.02 if y0 == y1 else 0.02, abs(y1 - y0) + 0.02 if x0 == x1 else 0.02, 0.05), ((x0 + x1) / 2, (y0 + y1) / 2, 0.9), pita, bevel=0)
    if not dublin:
        papan = empty("papan100", (-3.3, -2.7, 0))
        G(cyl("papan_tiang", 0.03, 1.25, (0, 0.02, 0.62), tiang_m, parent=papan)); G(cyl("papan_alas", 0.2, 0.03, (0, 0.02, 0.015), tiang_m, parent=papan))
        G(box("papan_bingkai", (0.66, 0.03, 0.9), (0, 0.03, 1.55), mat("bingkai", "#2a2d31", rough=0.4), parent=papan, bevel=0.01))
        bidang("papan_isi", 0.6, 0.84, (0, 0.01, 1.55), mat_img("img_100ml", "papan_100ml.png", emit=0.25), parent=papan)
        papan.rotation_euler = (0, 0, -0.45)
        # tempat sampah bening berisi botol sitaan (dekat meja periksa)
        tong = empty("tong", (5.45, 1.75, 0))   # 15 cm lebih dekat ke petugas: titik lepas botol (1b) di atas lubang tong
        km = mat_alpha("tong_bening", "#e4f1f6", 0.18, rough=0.03)
        for sx, sy, sz, l in ((0, 0, (0.62, 0.62, 0.02), (0, 0, 0.01)), (0.31, 0, (0.015, 0.62, 0.95), (0.31, 0, 0.475)), (-0.31, 0, (0.015, 0.62, 0.95), (-0.31, 0, 0.475)),
                              (0, 0.31, (0.62, 0.015, 0.95), (0, 0.31, 0.475)), (0, -0.31, (0.62, 0.015, 0.95), (0, -0.31, 0.475))):
            box("tong_dinding", sz, l, km, parent=tong, bevel=0)
        bm_ = mat("tong_bibir", "#2f6f9e", rough=0.4)
        for sz, l in (((0.66, 0.05, 0.04), (0, 0.31, 0.96)), ((0.66, 0.05, 0.04), (0, -0.31, 0.96)), ((0.05, 0.66, 0.04), (0.31, 0, 0.96)), ((0.05, 0.66, 0.04), (-0.31, 0, 0.96))):
            G(box("tong_bibir", sz, l, bm_, parent=tong, bevel=0.01))
        warna = ["#e85d4a", "#39a96b", "#f2c94c", "#8e6cc4", "#ffffff", "#e2711d", "#c86f8f"]   # tanpa biru: botol shot 1 (label & tutup biru) mudah dikenali di 7d
        from mathutils import Euler
        for i in range(38):
            lay = i // 7; h = RND.choice((0.2, 0.23, 0.26))
            rot = (RND.uniform(1.25, 1.85), 0, RND.uniform(0, 6.28)) if RND.random() < 0.85 else (RND.uniform(-0.25, 0.25), RND.uniform(-0.25, 0.25), 0)
            ax = Euler(rot).to_matrix() @ Vector((0, 0, 1))
            c = Vector((RND.uniform(-0.1, 0.1), RND.uniform(-0.1, 0.1), 0.07 + lay * 0.11 + RND.uniform(0, 0.03))) - ax * (h / 2)
            c.z = max(c.z, 0.05)
            botol(f"sitaan{i}", tuple(c), h=h, r=0.034,
                  frac=RND.uniform(0.3, 0.9), label=RND.choice(warna), tutup=RND.choice(("#e9e9e9", "#c0392b", "#2a8f5a", "#e2a04a")), rot=rot, parent=tong)
    # dinding depan (sisi penumpang datang): pintu masuk terang, kios, papan arah
    box("dinding_depan", (22, 0.3, 4.4), (0, -11.6, 2.2), dinding, bevel=0)
    box("pintu_masuk", (4.0, 0.05, 2.8), (-5.0, -11.43, 1.4), mat("pintu_terang", "#ffffff", emit="#fff3dc", strength=2.5), bevel=0)
    for x in (-7.0, -3.0): G(box("kusen_pintu", (0.15, 0.2, 2.9), (x, -11.4, 1.45), rangka, bevel=0.01))
    kios = mat("kios", "#c0582f" if not dublin else "#2e7d6b", rough=0.5)
    G(box("kios", (4.5, 1.2, 1.1), (4.5, -10.8, 0.55), kios, bevel=0.04))
    G(box("kios_atas", (4.7, 1.4, 0.35), (4.5, -10.8, 2.9), kios, bevel=0.04))
    for i in range(6): botol(f"kios_botol{i}", (2.7 + i * 0.32, -10.45, 1.1), h=0.24, r=0.04, label=("#3a8fd0", "#e2711d", "#39a96b")[i % 3])
    bidang("kios_menu", 2.0, 1.0, (4.5, -11.42, 2.1), mat_img("img_poster0", "poster_pantai.png", emit=0.4))
    bidang("info_depan", 1.6, 0.9, (0.6, -11.43, 2.6), mat_img("img_info", "layar_info.png", emit=1.2))
    # dinding kiri: poster wisata berlampu + layar keberangkatan + jam
    for i, (f, y) in enumerate((("poster_pantai.png", -4.5), ("poster_gunung.png", -1.8))):
        G(box(f"kotak_poster{i}", (0.12, 1.25, 1.85), (-10.8, y, 1.75), mat("kotak_poster", "#2a2d31", rough=0.4), bevel=0.02))
        bidang(f"poster{i}", 1.1, 1.65, (-10.73, y, 1.75), mat_img(f"img_poster{i}", f, emit=0.5), rotz=-math.pi / 2)
    G(box("tv_info", (0.1, 1.9, 1.1), (-10.8, 1.2, 2.4), mat("tv", "#18191c", rough=0.3), bevel=0.02))
    bidang("tv_info_layar", 1.78, 1.0, (-10.74, 1.2, 2.4), mat_img("img_info", "layar_info.png", emit=1.2), rotz=-math.pi / 2)
    if not dublin:
        bidang("tv_info2", 1.6, 0.9, (5.6, 1.92, 3.45), mat_img("img_info", "layar_info.png", emit=1.2))
        G(box("tv_info2_rangka", (1.7, 0.08, 1.0), (5.6, 1.97, 3.45), mat("tv", "#18191c"), bevel=0.02))
        rod("kawat_tv", (5.0, 1.97, 3.95), (5.0, 1.97, 4.3), 0.006, rangka); rod("kawat_tv", (6.2, 1.97, 3.95), (6.2, 1.97, 4.3), 0.006, rangka)
    G(cyl("jam", 0.28, 0.06, (-10.75, -6.6, 2.9), mat("jam", "#f6f3ea", rough=0.4), rot=(0, math.pi / 2, 0)))
    G(torus("jam_bingkai", 0.28, 0.03, (-10.73, -6.6, 2.9), mat("tv", "#18191c"), rot=(0, math.pi / 2, 0)))
    # troli tumpukan nampan di awal ban berjalan
    troli = empty("troli", (-6.2, 0.8, 0))
    G(box("troli_alas", (0.7, 0.5, 0.05), (0, 0, 0.18), baja, parent=troli, bevel=0.01))
    for i in range(9): nampan(f"tumpuk{i}", (0, 0, 0.21 + i * 0.045), parent=troli, warna=("#8d969e", "#7c8690")[i % 2])
    for sx in (-0.3, 0.3):
        for sy in (-0.2, 0.2): cyl("troli_roda", 0.05, 0.04, (sx, sy, 0.05), mat("ban", "#1c1c1e"), rot=(math.pi / 2, 0, 0), parent=troli)
    # CCTV kubah di plafon
    for (x, y) in ((-3, -1), (4, -1.5), (-8, 2)):
        G(sphere("cctv", 0.12, (x, y, 4.3), mat("cctv", "#2a2d31", rough=0.15, metal=0.3), cut=lambda c: c.z > 0))
    # garis tunggu kuning + tong sampah
    box("garis_tunggu", (0.12, 1.4, 0.006), (-2.1, -1.2, 0.003), mat("garis_kuning", "#e8c23a"), bevel=0)
    for (x, y) in ((-10.2, -6.5), (9.8, -2.5)):
        tb = empty("tong_sampah", (x, y, 0))
        G(cyl("tong_badan", 0.25, 0.8, (0, 0, 0.4), mat("tong_sampah", "#5d6670", rough=0.35, metal=0.6), parent=tb))
        G(cyl("tong_tutup", 0.27, 0.06, (0, 0, 0.83), mat("tv", "#18191c"), parent=tb))
    tanaman("tanaman1", (-9.8, 5.2, 0), 1.2); tanaman("tanaman2", (9.6, 5.2, 0), 1.1); tanaman("tanaman3", (-6.4, 5.3, 0), 0.9)
    # bangku tunggu di dekat jendela
    for x in (-3.5, 3.5):
        G(box("bangku", (2.4, 0.5, 0.07), (x, 4.9, 0.45), mat("bangku", "#3e6a8a" if not dublin else "#2e7d6b", rough=0.5), bevel=0.03))
        for dx in (-1, 1): G(box("kaki_bangku", (0.06, 0.4, 0.42), (x + dx, 4.9, 0.21), baja))
    # ---- cahaya ----
    sun = bpy.data.lights.new("matahari", "SUN"); sun.energy = 4.0 if not dublin else 3.0
    sun.color = lin("#fff0d8" if not dublin else "#e8f1ff"); sun.angle = 0.03
    so = link(bpy.data.objects.new("matahari", sun)); so.rotation_euler = (math.radians(-48), 0, math.radians(25))
    for x in (-6, 0, 6):
        a = bpy.data.lights.new("plafon_L", "AREA"); a.energy = 300; a.size = 5; a.color = lin("#fff4e4" if not dublin else "#f2f7ff")
        ao = link(bpy.data.objects.new("plafon_L", a)); ao.location = (x, -1.5, 4.2)


def pesawat(loc, dublin):
    root = empty("pesawat", loc); putih = mat("pesawat_putih", "#f3f3f1", rough=0.35)
    garis_w = mat("pesawat_garis", "#2b8a9e" if not dublin else "#3f7d4a", rough=0.4)
    cyl("badan_pswt", 1.9, 30, (0, 0, 3.0), putih, rot=(0, math.pi / 2, 0), seg=40, parent=root)
    sphere("hidung", 1.9, (15, 0, 3.0), putih, scale=(1.6, 1, 1), parent=root, cut=lambda c: c.x < 0)
    cyl("ekor_k", 1.9, 6, (-18, 0, 3.4), putih, r2=0.5, rot=(0, -math.pi / 2, 0), parent=root)
    box("sirip", (4.5, 0.35, 6), (-18.5, 0, 7.0), garis_w, rot=(0, -0.45, 0), bevel=0.2, parent=root)
    box("sayap", (6, 30, 0.4), (-1, 0, 2.2), putih, rot=(0, 0, 0), bevel=0.15, parent=root)
    box("garis_pswt", (30, 3.9, 0.35), (0, 0, 2.6), garis_w, bevel=0.1, parent=root)
    for sy in (-6, 6): cyl("mesin_pswt", 1.0, 3.2, (1.5, sy, 1.3), mat("mesin_pswt", "#d9dadc", rough=0.3, metal=0.4), rot=(0, math.pi / 2, 0), parent=root)
    jendela = mat("jendela_pswt", "#2a3442", rough=0.2)
    for i in range(18): sphere("jdl", 0.18, (-11 + i * 1.3, -1.86, 3.5), jendela, scale=(1, 0.3, 1.3), seg=10, parent=root)
    for x in (-3, 10): cyl("roda_pswt", 0.6, 0.5, (x, 0, 0.6), mat("ban", "#1c1c1e"), rot=(math.pi / 2, 0, 0), parent=root)
    root.rotation_euler = (0, 0, math.radians(-8))


# ================= set B: ruang penyidik London, malam hujan =================
def set_london():
    W = bpy.data.worlds.new("malam"); scn.world = W; W.use_nodes = True
    bg = W.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*lin("#2a3550"), 1); bg.inputs["Strength"].default_value = 0.5
    G(box("lantai", (6.4, 6, 0.08), (0, -0.2, -0.04), mat_textured("parket", "#6e4a2c", "#5a3a22", "planks", 2.2, extra_dark="#2a1a0f"), bevel=0))
    cat = mat("cat_dinding", "#5f6e60", rough=0.85); lis = mat_textured("panel_kayu", "#5b3c24", "#4a301c", "wood", 3)
    box("plafon", (6.4, 6, 0.08), (0, -0.2, 3.04), mat("plafon_l", "#c9c3b2", rough=0.9), bevel=0)
    # dinding belakang (Y=2.6) dengan lubang jendela x 1.0..2.4, z 1.0..2.5
    YB = 2.65
    box("db_kiri", (4.2, 0.12, 3), (-1.1, YB, 1.5), cat, bevel=0)
    box("db_kanan", (0.8, 0.12, 3), (2.8, YB, 1.5), cat, bevel=0)
    box("db_bawah", (1.4, 0.12, 1.0), (1.7, YB, 0.5), cat, bevel=0)
    box("db_atas", (1.4, 0.12, 0.5), (1.7, YB, 2.75), cat, bevel=0)
    G(box("lis_bawah", (6.4, 0.06, 0.9), (0, YB - 0.08, 0.45), lis, bevel=0.01))
    box("dinding_kiri", (0.12, 6, 3), (-3.2, -0.2, 1.5), cat, bevel=0); G(box("lis_kiri", (0.06, 6, 0.9), (-3.12, -0.2, 0.45), lis, bevel=0.01))
    box("dinding_kanan", (0.12, 6, 3), (3.2, -0.2, 1.5), cat, bevel=0)
    # jendela berhujan + kusen
    bidang("kaca_hujan", 1.4, 1.5, (1.7, YB + 0.02, 1.75), mat_hujan("kaca_hujan"))
    kusen = mat("kusen", "#e2dccb", rough=0.6)
    for x in (1.0, 1.7, 2.4): G(box("kusen_v", (0.06, 0.1, 1.56), (x, YB - 0.03, 1.75), kusen, bevel=0.01))
    for z in (1.0, 1.75, 2.5): G(box("kusen_h", (1.46, 0.1, 0.06), (1.7, YB - 0.03, z), kusen, bevel=0.01))
    G(box("ambang_jdl", (1.6, 0.25, 0.05), (1.7, YB - 0.12, 0.98), kusen, bevel=0.01))
    # papan gabus + 7 kartu pesawat + benang merah
    gabus = mat_textured("gabus", "#b88a5a", "#9b6f43", "cloth", 60, rough=0.95)
    G(box("papan_gabus", (2.6, 0.04, 1.3), (-1.15, YB - 0.09, 1.8), gabus, bevel=0.005))
    for z in (1.13, 2.47): G(box("bingkai_h", (2.7, 0.06, 0.06), (-1.15, YB - 0.1, z), lis, bevel=0.01))
    for x in (-2.48, 0.18): G(box("bingkai_v", (0.06, 0.06, 1.4), (x, YB - 0.1, 1.8), lis, bevel=0.01))
    pin_m = mat("pin", "#c0392b", rough=0.3); benang = mat("benang", "#b3261e", rough=0.8)
    pos = [(-2.05, 2.15), (-1.45, 2.2), (-0.85, 2.15), (-0.3, 2.18), (-1.95, 1.5), (-1.3, 1.42), (-0.12, 1.48)]
    pins = []
    for i, (x, z) in enumerate(pos):
        rz = RND.uniform(-0.08, 0.08)
        bidang(f"kartu{i+1}", 0.42, 0.29, (x, YB - 0.115, z), mat_img(f"img_kartu{i+1}", f"kartu_{i+1}.png", rough=0.8), rot=(0, rz, 0))
        p = Vector((x, YB - 0.14, z + 0.12)); pins.append(p); sphere("pin", 0.022, p, pin_m, seg=10)
    pusat = Vector((-1.15, YB - 0.14, 1.83)); sphere("pin_pusat", 0.03, pusat, pin_m, seg=10)
    bidang("kertas_pusat", 0.3, 0.2, (-1.15, YB - 0.112, 1.8), mat("kertas", "#f1ead6", rough=0.9))
    for p in pins: rod("benang", p, pusat, 0.004, benang, seg=6)
    # meja barang bukti + botol oranye dalam kantong bukti
    meja_m = mat("meja_bukti", "#7f868c", rough=0.4, metal=0.4)
    G(box("meja_bukti", (1.8, 0.9, 0.05), (0.2, 0.35, 0.8), meja_m, bevel=0.01))
    for sx in (-0.85, 0.85):
        for sy in (-0.4, 0.4): G(box("kaki_mb", (0.05, 0.05, 0.78), (0.2 + sx, 0.35 + sy, 0.39), meja_m))
    oranye = mat_alpha("cairan_oranye", "#f08a24", 0.9, rough=0.1)
    kantong = mat_alpha("kantong_bukti", "#f4f8fa", 0.2, rough=0.15)
    for i in range(6):
        x = -0.5 + i * 0.27; y = 0.4 + (0.08 if i % 2 else -0.06)
        b = botol(f"bukti{i}", (x, y, 0.83), h=0.3, r=0.043, isi=oranye, frac=0.88, tutup="#e9e9e9", rot=(0, 0, RND.uniform(-0.2, 0.2)))
        box("kantong", (0.13, 0.13, 0.4), (x, y, 1.02), kantong, bevel=0.02)
        bidang("label_bukti", 0.12, 0.066, (x, y - 0.067, 0.92), mat_img(f"img_bukti{i+1}", f"bukti_{i+1}.png", rough=0.9))
    for i, (x, y, r) in enumerate(((0.75, 0.15, 0.3), (0.62, 0.55, -0.2))):
        G(box("map", (0.32, 0.24, 0.02), (x, y, 0.84 + i * 0.02), mat("map_" + str(i), ("#c9a86a", "#8a5a3c")[i], rough=0.9), rot=(0, 0, r), bevel=0.003))
    G(cyl("cangkir", 0.045, 0.1, (-0.62, 0.15, 0.88), mat("cangkir", "#e8e2d4", rough=0.3)))
    # lampu meja
    lm = mat("lampu_meja", "#2f4a3a", rough=0.35, metal=0.4)
    G(cyl("lampu_alas", 0.1, 0.03, (0.9, 0.62, 0.84), lm)); rod("lampu_lengan", (0.9, 0.62, 0.85), (0.8, 0.55, 1.35), 0.012, lm)
    G(cyl("lampu_tudung", 0.05, 0.16, (0.72, 0.5, 1.3), lm, r2=0.13, rot=(0.6, 0, 0.6)))
    L = bpy.data.lights.new("lampu_meja_L", "SPOT"); L.energy = 260; L.color = lin("#ffc477"); L.spot_size = 1.9; L.spot_blend = 0.6; L.shadow_soft_size = 0.05
    lo = link(bpy.data.objects.new("lampu_meja_L", L)); lo.location = (0.7, 0.48, 1.22); lo.rotation_euler = (0.35, 0, 0.6)
    # lampu gantung bertudung hijau di atas meja (sumber hangat utama ruangan)
    rod("kabel", (0.0, 0.6, 2.4), (0.0, 0.6, 3.0), 0.006, mat("kabel", "#111111"))
    G(cyl("tudung_gantung", 0.1, 0.18, (0.0, 0.6, 2.33), mat("tudung", "#2f5a3e", rough=0.4, metal=0.3), r2=0.04))
    sphere("bohlam", 0.05, (0.0, 0.6, 2.24), mat("bohlam", "#ffffff", emit="#ffd08a", strength=30), seg=12)
    pg = bpy.data.lights.new("gantung_L", "POINT"); pg.energy = 220; pg.color = lin("#ffcf8a"); pg.shadow_soft_size = 0.08
    link(bpy.data.objects.new("gantung_L", pg)).location = (0.0, 0.6, 2.18)
    kunci = bpy.data.lights.new("kunci_papan", "AREA"); kunci.energy = 110; kunci.size = 1.2; kunci.color = lin("#ffd9a0")
    ko = link(bpy.data.objects.new("kunci_papan", kunci)); ko.location = (0.9, 0.6, 2.7); ko.rotation_euler = (math.radians(50), 0, math.radians(150))
    # lemari arsip, kursi, jas di gantungan
    arsip = mat("arsip", "#6b7178", rough=0.5, metal=0.4)
    G(box("arsip", (0.55, 0.65, 1.3), (-2.75, 1.6, 0.65), arsip, bevel=0.02))
    for z in (0.3, 0.72, 1.12): G(box("laci", (0.5, 0.02, 0.36), (-2.75, 1.27, z), arsip, bevel=0.01))
    G(box("kursi_l", (0.48, 0.48, 0.06), (0.25, -0.35, 0.47), mat_textured("kayu_kursi", "#6a4528", "#553620", "wood", 4), bevel=0.02))
    G(box("kursi_l_s", (0.48, 0.06, 0.5), (0.25, -0.58, 0.77), mat_textured("kayu_kursi", "#6a4528", "#553620", "wood", 4), bevel=0.02))
    # luar jendela: gedung bata seberang dengan jendela hangat
    box("gedung_seberang", (14, 1, 10), (2, 9, 4), mat_textured("bata_malam", "#3a2a26", "#2c201d", "planks", 3, extra_dark="#181210"), bevel=0)
    hangat = mat("jendela_hangat", "#ffcf87", emit="#ffae4d", strength=4)
    for (x, z) in ((0.2, 1.4), (1.6, 1.4), (3.4, 2.8), (0.9, 4.2), (2.6, 4.2)):
        box("jdl_seberang", (0.6, 0.05, 0.8), (x, 8.48, z), hangat, bevel=0)
    jendela_L = bpy.data.lights.new("cahaya_jendela", "AREA"); jendela_L.energy = 60; jendela_L.size = 1.5; jendela_L.color = lin("#7d9ad1")
    jo = link(bpy.data.objects.new("cahaya_jendela", jendela_L)); jo.location = (1.7, 3.2, 1.8); jo.rotation_euler = (math.radians(-90), 0, 0)
    isi = bpy.data.lights.new("isi", "AREA"); isi.energy = 40; isi.size = 4; isi.color = lin("#ffd9a8")
    io = link(bpy.data.objects.new("isi", isi)); io.location = (0, -1.5, 2.9)


# ================= set C: kamar mandi pagi =================
def set_kamar_mandi():
    W = bpy.data.worlds.new("pagi"); scn.world = W; W.use_nodes = True
    bg = W.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*lin("#cfe2f2"), 1); bg.inputs["Strength"].default_value = 0.6
    G(box("lantai", (3.4, 3.4, 0.08), (0, -0.4, -0.04), mat_ubin("ubin_lantai", "#d8d2c8", "#cfc8bc", "#9f978a", 0.3), bevel=0))
    ubin = mat_ubin("ubin_dinding", "#bfe0d6", "#b3d8cc", "#f4f2ec", 0.2, rough=0.25, bidang_="xz")
    ubin_k = mat_ubin("ubin_dinding_k", "#bfe0d6", "#b3d8cc", "#f4f2ec", 0.2, rough=0.25, bidang_="yz")
    cat = mat("cat_km", "#f2ece0", rough=0.85)
    YB = 1.25
    box("dinding_blk", (3.4, 0.1, 2.7), (0, YB + 0.05, 1.35), ubin, bevel=0)
    # dinding kiri dengan jendela (x=−1.7), z 1.3..2.2, y −0.6..0.4
    XL = -1.7
    box("dk_bawah", (0.1, 3.4, 1.3), (XL, -0.4, 0.65), ubin_k, bevel=0)
    box("dk_atas", (0.1, 3.4, 0.5), (XL, -0.4, 2.45), cat, bevel=0)
    box("dk_dpn", (0.1, 1.05, 0.9), (XL, -1.575, 1.75), cat, bevel=0)
    box("dk_blk", (0.1, 0.85, 0.9), (XL, 0.825, 1.75), cat, bevel=0)
    kusen = mat("kusen_km", "#ffffff", rough=0.5)
    for y in (-1.05, 0.4): G(box("kusen_v", (0.14, 0.06, 0.92), (XL, y, 1.75), kusen, bevel=0.01))
    for z in (1.3, 2.2): G(box("kusen_h", (0.14, 1.5, 0.06), (XL, -0.325, z), kusen, bevel=0.01))
    tanaman("tanaman_km", (XL + 0.15, -0.3, 1.3), 0.32)
    box("dinding_kanan", (0.1, 3.4, 2.7), (1.7, -0.4, 1.35), cat, bevel=0)
    box("plafon", (3.4, 3.4, 0.08), (0, -0.4, 2.74), cat, bevel=0)
    # wastafel
    kayu = mat_textured("kayu_wastafel", "#a97b52", "#8f643f", "wood", 4)
    G(box("lemari_w", (1.5, 0.55, 0.8), (0, YB - 0.28, 0.4), kayu, bevel=0.02))
    for x in (-0.37, 0.37): G(box("pintu_w", (0.7, 0.02, 0.66), (x, YB - 0.56, 0.42), kayu, bevel=0.01))
    G(box("meja_w", (1.56, 0.6, 0.05), (0, YB - 0.28, 0.83), mat("marmer", "#eeeae2", rough=0.2), bevel=0.01))
    G(sphere("bak", 0.22, (0, YB - 0.3, 0.86), mat("keramik", "#fbfbfa", rough=0.15), scale=(1.2, 0.85, 0.45), cut=lambda c: c.z > 0.0))
    krom = mat("krom", "#d9dde0", rough=0.1, metal=1.0)
    G(cyl("keran_tiang", 0.022, 0.2, (0, YB - 0.06, 0.95), krom)); rod("keran_mulut", (0, YB - 0.06, 1.04), (0, YB - 0.2, 1.02), 0.016, krom)
    G(cyl("keran_tuas", 0.015, 0.1, (0.05, YB - 0.06, 1.07), krom, rot=(0, 1.2, 0)))
    # cermin + rak
    cm = mat_textured("cermin", "#8fb3c0", "#d8e8ee", "cloth", 0.8, rough=0.05)   # kaca: gradasi biru-pucat + kilap   # kaca terang (pantulan sungguhan tidak dipakai)
    bidang("cermin", 1.1, 0.8, (0, YB - 0.012, 1.62), cm)
    G(box("bingkai_cermin", (1.18, 0.03, 0.88), (0, YB + 0.008, 1.62), mat("bingkai_c", "#7a5a3c", rough=0.5), bevel=0.01))
    try:
        pd_ = bpy.data.lightprobes.new("cermin_probe", "PLANE")
        pr = link(bpy.data.objects.new("cermin_probe", pd_)); pr.location = (0, YB - 0.014, 1.62); pr.rotation_euler = (math.pi / 2, 0, 0)
        pr.scale = (0.55, 0.4, 1)
    except Exception as e:
        print("probe:", e)
    G(box("rak_kaca", (0.9, 0.14, 0.02), (0, YB - 0.08, 1.15), mat_alpha("rak", "#e6f2f2", 0.4), bevel=0.005))
    G(cyl("gelas_sikat", 0.035, 0.1, (-0.3, YB - 0.08, 1.21), mat_alpha("gelas", "#e6f2f2", 0.4)))
    for i, c in enumerate(("#e85d4a", "#3a8fd0")):
        rod("sikat", (-0.31 + i * 0.02, YB - 0.08, 1.2), (-0.32 + i * 0.03, YB - 0.07, 1.36), 0.007, mat("sikat_" + c, c, rough=0.4))
    # perlengkapan: sampo besar, botol travel, kantong bening, handuk
    pink = mat("sampo_badan", "#e57fa3", rough=0.35); pinkisi = mat("sampo_isi", "#f3a6c3", rough=0.3)
    botol("sampo", (0.45, YB - 0.2, 0.855), h=0.26, r=0.05, isi=None, badan=pink, tutup="#ffffff", label="#ffffff")
    for i, c in enumerate(("#3a8fd0", "#39a96b", "#f2c94c")):
        botol(f"travel{i}", (-0.45 + i * 0.09, YB - 0.42, 0.855), h=0.11, r=0.022, isi=pinkisi if i == 0 else mat_alpha("isi_" + c, c, 0.6), frac=0.6, tutup=c)
    box("kantong_bening", (0.26, 0.08, 0.17), (-0.7, YB - 0.2, 0.94), mat_alpha("kantong", "#f2f8fa", 0.25, rough=0.1), bevel=0.02)
    G(torus("ring_handuk", 0.11, 0.008, (1.0, YB - 0.04, 1.4), krom, rot=(math.pi / 2, 0, 0)))
    G(box("handuk", (0.32, 0.06, 0.5), (1.0, YB - 0.08, 1.1), mat_textured("handuk", "#e9a24c", "#d68a35", "cloth", 30, rough=1.0), bevel=0.03))
    # koper terbuka di luar pintu kanan? (terlihat lewat sisi kanan bingkai) → keranjang & keset sederhana
    G(box("keset", (0.8, 0.5, 0.02), (0.2, -0.2, 0.01), mat_textured("keset", "#6c8fb5", "#5a7da3", "cloth", 25, rough=1.0), bevel=0.01))
    G(cyl("keranjang", 0.2, 0.4, (1.35, 0.8, 0.2), mat_textured("rotan", "#c8a46a", "#a8844c", "cloth", 40, rough=0.9), r2=0.23))
    # dinding depan (Y −2.1) dengan pintu ke kamar tidur: kasur + koper terbuka
    for x, w in ((-1.15, 1.1), (1.25, 0.9)): box("dd", (w, 0.1, 2.7), (x, -2.1, 1.35), cat, bevel=0)
    box("dd_atas", (1.3, 0.1, 0.6), (0.1, -2.1, 2.4), cat, bevel=0)
    G(box("kusen_pintu", (1.32, 0.14, 0.06), (0.1, -2.1, 2.1), kusen, bevel=0.01))
    for x in (-0.55, 0.75): G(box("kusen_pv", (0.06, 0.14, 2.1), (x, -2.1, 1.05), kusen, bevel=0.01))
    box("lantai_kamar", (5, 4, 0.08), (0, -4.2, -0.04), mat_textured("parket_kamar", "#b98a5e", "#a47650", "planks", 2.0, extra_dark="#5a3a22"), bevel=0)
    box("dinding_kamar", (5, 0.1, 2.7), (0, -5.6, 1.35), mat("cat_kamar", "#f3d9b5", rough=0.85), bevel=0)
    G(box("kasur", (2.0, 1.6, 0.45), (0.3, -4.6, 0.3), mat_textured("seprai", "#6c8fb5", "#5f82a8", "cloth", 8, rough=0.95), bevel=0.08))
    kp = empty("koper_buka", (0.2, -4.3, 0.53))
    G(box("koper_bawah", (0.7, 0.45, 0.2), (0, 0, 0.1), mat("koper_#d2a23c", "#d2a23c", rough=0.45), parent=kp, bevel=0.03))
    G(box("koper_tutup", (0.7, 0.04, 0.45), (0, -0.25, 0.4), mat("koper_#d2a23c", "#d2a23c"), parent=kp, rot=(-0.3, 0, 0), bevel=0.02))
    for i, c in enumerate(("#e85d4a", "#f6f3ea", "#3a8fd0")): G(box("baju_lipat", (0.3, 0.18, 0.06), (-0.15 + (i % 2) * 0.3, 0.05 - (i // 2) * 0.12, 0.2 + i * 0.03), mat("lipat_" + c, c, rough=0.9), parent=kp, bevel=0.02))
    ld = bpy.data.lights.new("kamar_L", "AREA"); ld.energy = 120; ld.size = 2; ld.color = lin("#ffe2b8")
    link(bpy.data.objects.new("kamar_L", ld)).location = (0.3, -4.2, 2.5)
    # cahaya pagi dari jendela
    sun = bpy.data.lights.new("matahari_pagi", "SUN"); sun.energy = 4.5; sun.color = lin("#ffe0ad"); sun.angle = 0.02
    so = link(bpy.data.objects.new("matahari_pagi", sun)); so.rotation_euler = (math.radians(55), 0, math.radians(-75))
    isi = bpy.data.lights.new("isi_km", "AREA"); isi.energy = 90; isi.size = 2.5; isi.color = lin("#fff3e2")
    io = link(bpy.data.objects.new("isi_km", isi)); io.location = (0.4, -1.4, 2.6)


# ================= gambar diam (dijalankan langsung; adegan_cuma_air.py mengimpor modul ini sebagai pustaka) =================
if __name__ == "__main__":
    CAMS = {}
    FR = 12                         # frame gambar diam: semua pose awal sudah berlaku
    scn.frame_set(FR)
    def cam(nama, loc, tgt, lens, dof=None):
        c, r, t = kamera(nama, loc, tgt, lens, dof=dof, goyang=0); CAMS[nama] = c


    if SET in ("A", "D"):
        dublin = SET == "D"
        set_bandara(dublin)
        if not dublin:
            petugas = T("Petugas", (6.05, 1.55, 0), 0.0, kulit="#7e5236", baju="#eef1f4", celana="#1f2a3d", sepatu="#141414", rambut="#151515", seed=21)
            rompi(petugas)
            pose(petugas, 1, dur=1, overshoot=0, shR=(-0.75, 0.25, 0.3), elR=1.55, shL=(-0.15, 0.08, 0), elL=0.4)
            ekspresi(petugas, 1, "netral", dur=1); lihat(petugas, 1, yaw=-0.15, pitch=0.05, dur=1)
            pegang(petugas, "R", botol("botol_disita", (0, 0, 0), h=0.26, r=0.04, label="#3a8fd0"), dz=-0.1, dy=-0.02)
            kamu = T("Kamu", (6.2, -0.45, 0), math.pi + 0.2, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
            ransel("ransel_kamu", kamu["spine"], loc=(0, 0.29, 0.2))
            ekspresi(kamu, 1, "khawatir", dur=1, mu={"sedih": 0.3, "o": 0.45})
            pose(kamu, 1, dur=1, overshoot=0, shL=(-0.35, 0.45, 0), elL=1.5, shR=(-0.35, 0.45, 0), elR=1.5, neck=(0.06, 0, -0.35), spine=(0, 0, -0.1))
            # antrean ramai (shot 5c)
            baju = ["#c0392b", "#e2a04a", "#4f7cac", "#7a5c8e", "#2f8f6f", "#d9d2c0", "#e8e2d2", "#3d5f8a", "#b05a3c", "#5c6b3a", "#c86f8f"]
            kulit = ["#8d5b3c", "#7a4e30", "#a8714a", "#e0b08c", "#9c6a45", "#6f4529"]
            antre = [(-4.5, -1.7), (-5.4, -1.75), (-6.3, -1.65), (-7.2, -1.72), (-8.1, -1.7), (-9.0, -1.75), (-8.6, -3.1), (-7.7, -3.12), (-6.8, -3.08), (-5.9, -3.12), (-10.2, -2.4)]
            HIJAB = {1: "#c8506e", 4: "#3f6f8f", 8: "#e2b04a"}
            for i, (x, y) in enumerate(antre):
                rz = (math.pi / 2 if y > -2.5 else -math.pi / 2) + RND.uniform(-0.35, 0.35)   # baris depan menghadap mesin (+X), baris belakang berbalik
                P = T(f"Antre{i}", (x, y, 0), rz, kulit=kulit[i % len(kulit)], baju=baju[i], celana=RND.choice(("#2c2c34", "#3b3f4a", "#5a4a3a")),
                      gaya_rambut=("short", "bun", "short", "side")[i % 4], rambut=RND.choice(("#141210", "#2a1c14", "#3a2a1c")), tinggi=RND.uniform(0.93, 1.04),
                      topi="peci" if i == 6 else None, warna_topi="#161616", seed=40 + i)
                if i in HIJAB: hijab(P, HIJAB[i])
                if i % 3 == 0: ransel(f"ransel_a{i}", P["spine"], RND.choice(("#7a3b2e", "#2b3a55", "#3c5a3c")), loc=(0, 0.29, 0.2))
                if i % 3 == 1: koper(f"koper_a{i}", (x - 0.1, y - 0.42, 0), RND.choice(("#3c6e8f", "#b5473a", "#d2a23c", "#555b63")), rotz=rz)
                lihat(P, 1, yaw=RND.uniform(-0.4, 0.4), dur=1)
                ekspresi(P, 1, RND.choice(("netral", "senyum", "netral", "fokus")), dur=1)
            operator = T("Operator", (0.2, 2.95, 0.05), math.pi, kulit="#6f4529", baju="#eef1f4", celana="#1f2a3d", rambut="#151515", tinggi=0.98, seed=23)
            rompi(operator); pose(operator, 1, dur=1, overshoot=0, hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.5, knR=1.5, tinggi=-0.42)
            cam("A_1b", (6.9, 3.5, 1.75), (5.55, -0.3, 1.05), 30)
            # penumpang lain di sisi penumpang (latar shot 1b)
            for i, (x, y, rz, c) in enumerate(((4.4, -2.6, math.pi * 0.6, "#c86f8f"), (7.6, -3.3, -math.pi * 0.4, "#4f7cac"), (8.6, -1.6, math.pi * 0.9, "#e2a04a"), (5.6, -4.6, 0.3, "#7a5c8e"))):
                P = T(f"Latar{i}", (x, y, 0), rz, kulit=("#a8714a", "#7a4e30", "#e0b08c", "#8d5b3c")[i], baju=c, celana="#2c2c34", seed=60 + i,
                      gaya_rambut=("bun", "short", "short", "side")[i])
                if i == 0: hijab(P, "#5b8a72")
                if i == 1: koper(f"koper_l{i}", (x + 0.3, y - 0.2, 0), "#b5473a", rotz=rz)
                if i == 2: ransel(f"ransel_l{i}", P["spine"], "#3c5a3c", loc=(0, 0.29, 0.2))
            cam("A_5c", (-1.4, -8.2, 2.9), (-5.4, -0.4, 1.0), 24)
            cam("A_4a", (-6.6, 0.15, 1.05), (0.2, 0.8, 1.15), 24)
        else:
            penumpang = T("PenumpangDublin", (-2.55, 0.05, 0), math.pi + 0.7, kulit="#e8c2a0", baju="#e8b730", celana="#2c3550", rambut="#8a5a2e", gaya_rambut="bun", seed=31)
            botol("botol_2l", (-2.4, 0.8, 0.82), h=0.36, r=0.055, label="#3a8fd0", frac=0.85)
            nampan("nampan_dublin", (-2.4, 0.8, 0.8))
            pose(penumpang, 1, dur=1, overshoot=0, shR=(-0.9, 0.1, 0), elR=0.6, shL=(-0.8, -0.05, 0), elL=0.6, spine=(0.12, 0, 0))
            lihat(penumpang, 1, yaw=0.3, dur=1); ekspresi(penumpang, 1, "senyum", dur=1)
            pd = T("PetugasDublin", (2.4, 2.1, 0), math.pi * 0.9, kulit="#e0b08c", baju="#2b2f3a", celana="#22252c", rambut="#3a2a1c", seed=32)
            ekspresi(pd, 1, "senyum", dur=1)
            cam("D_7a", (-5.4, -2.7, 0.55), (-0.4, 0.8, 1.4), 22)
    elif SET == "B":
        set_london()
        pen = T("Penyidik", (0.45, 1.75, 0), -2.36, kulit="#e2b896", baju="#a88f63", celana="#3a3a40", rambut="#4a3424", seed=51)
        pose(pen, 1, dur=1, overshoot=0, shR=(-2.15, 0.15, 0), elR=0.35, neck=(-0.15, 0, 0.1), spine=(-0.04, 0, 0))
        ekspresi(pen, 1, "fokus", dur=1)
        cam("B_3a", (-2.55, -0.75, 1.7), (-0.2, 2.2, 1.62), 28)
    elif SET == "C":
        set_kamar_mandi()
        kamu = T("Kamu", (0.05, 0.2, 0), math.pi + 0.15, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
        pose(kamu, 1, dur=1, overshoot=0, shR=(-1.25, -0.35, 0.0), elR=1.0, shL=(-0.75, -0.3, 0), elL=1.25, neck=(0.22, 0, 0), spine=(0.08, 0, 0))
        ekspresi(kamu, 1, "fokus", dur=1)
        pegang(kamu, "R", botol("sampo_tangan", (0, 0, 0), h=0.26, r=0.05, isi=None, badan=mat("sampo_badan", "#e57fa3"), tutup="#ffffff",
                               label="#ffffff", rot=(0, 2.3, 0)), dz=0.02, dy=0.0)
        pegang(kamu, "L", botol("travel_tangan", (0, 0, 0), h=0.11, r=0.022, isi=mat("sampo_isi", "#f3a6c3"), frac=0.3, tutup="#3a8fd0"), dz=-0.06)
        cam("C_6b", (1.35, -0.95, 1.65), (0.0, 0.7, 1.15), 26)   # 3/4 belakang-kanan: cermin, rak, tangan
        cam("C_6a", (0.95, 0.95, 1.3), (0.0, 0.42, 1.05), 45)

    outline_objek(GARIS, 0.012)
    bloom(strength=0.35, threshold=1.3)
    scn.view_settings.exposure = float(opt("--ev", 0.0))

    os.makedirs(os.path.join(OUT, "stills"), exist_ok=True)
    pilih = [opt("--cam")] if opt("--cam") else list(CAMS)
    for n in pilih:
        scn.camera = CAMS[n]; scn.frame_set(FR)
        scn.render.filepath = os.path.join(OUT, "stills", f"{n}.png")
        bpy.ops.render.render(write_still=True)
        print("still", n)
    if "--simpan" in argv:
        bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"set_{SET}.blend"))
