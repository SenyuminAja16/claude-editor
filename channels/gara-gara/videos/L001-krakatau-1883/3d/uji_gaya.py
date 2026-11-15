"""Uji arah gaya sendiri (satu frame per arah): Kapten Lindemann di kapal Loudon, kolom abu Krakatau di belakang.

blender -b --gpu-backend vulkan -P uji_gaya.py -- --arah A|B|C [--res 1920x1080] [--samples 64] [--out DIR] [--tanpa-render]
  A  Diorama Meja Cerita — boneka kayu (peg doll), kapal kayu mainan di laut resin, gunung plastisin, abu kapas
  B  Wayang kontemporer — kelir + blencong, wayang kulit bertatah (tekstur_wayang.py), mega mendung, gedebog
  C  Buku cerita gouache — tokoh kepala besar di dek kapal, gaya lukisan (tools/b3d/gaya.py)
Hasil: OUT/cek/arah_<X>.png. (--set diabaikan; ada supaya cocok dengan colab_b3d.py cek --jobs.)
"""
import sys, os, math, json, random
AKAR = os.environ.get("STUDIO_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5))
sys.path.insert(0, os.path.join(AKAR, "tools", "b3d"))
import bpy, bmesh
from mathutils import Vector, Matrix
from kit import *
import tokoh

SINI = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
def opt(k, d=None): return argv[argv.index(k) + 1] if k in argv else d
ARAH = opt("--arah", "A").upper()
W_, H_ = (int(x) for x in opt("--res", "1920x1080").split("x"))
OUT = opt("--out", os.path.join(AKAR, "tools", ".cache", "b3d", "krakatau", "uji-gaya"))
RR = random.Random(5)

reset()
scn = setup_render(res=(W_, H_), samples=int(opt("--samples", "64")), frames=(1, 1))
scn.eevee.use_raytracing = True
try: scn.eevee.ray_tracing_method = "SCREEN"
except Exception: pass


# ---------------------------------------------------------------- pembantu
def dunia(warna, kuat=1.0, gradien=None):
    w = bpy.data.worlds.new("dunia"); scn.world = w; w.use_nodes = True
    N = w.node_tree.nodes; L = w.node_tree.links; bg = N["Background"]; bg.inputs["Strength"].default_value = kuat
    if not gradien:
        bg.inputs["Color"].default_value = (*lin(warna), 1); return
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sp.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); L.new(sp.outputs["Z"], cr.inputs["Fac"])
    E = cr.color_ramp.elements
    E[0].position, E[0].color = gradien[0][0], (*lin(gradien[0][1]), 1)
    E[1].position, E[1].color = gradien[-1][0], (*lin(gradien[-1][1]), 1)
    for p, c in gradien[1:-1]:
        e = E.new(p); e.color = (*lin(c), 1)
    L.new(cr.outputs["Color"], bg.inputs["Color"])


def lampu(nama, jenis, energi, warna, loc, ke=None, ukuran=0.3):
    ld = bpy.data.lights.new(nama, jenis); ld.energy = energi; ld.color = lin(warna)
    if jenis == "AREA": ld.size = ukuran
    elif jenis in ("POINT", "SPOT"): ld.shadow_soft_size = ukuran
    ob = link(bpy.data.objects.new(nama, ld)); ob.location = loc
    if ke is not None:
        d = Vector(ke) - Vector(loc); ob.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return ob


def matahari(energi, warna, elev, azim, sudut=0.03):
    ld = bpy.data.lights.new("matahari", "SUN"); ld.energy = energi; ld.color = lin(warna); ld.angle = sudut
    ob = link(bpy.data.objects.new("matahari", ld))
    ob.rotation_euler = (math.radians(90 - elev), 0, math.radians(azim + 90))
    return ob


def bump(m, skala, kuat, detail=4.0, koord="Object"):
    nt = m.node_tree; N = nt.nodes; L = nt.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); nz = N.new("ShaderNodeTexNoise"); L.new(tc.outputs[koord], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value = skala; nz.inputs["Detail"].default_value = detail
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = kuat
    L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def bm_mat(nama, warna, kasar=0.6, **k):
    m = mat(nama, warna, rough=kasar)
    b = m.node_tree.nodes["Principled BSDF"]
    for kk, v in k.items():
        setin(b, [kk], v)
    return m


def prisma(nama, garis_xy, z0, z1, m, parent=None, bevel=0.0):
    bm = bmesh.new()
    vs = [bm.verts.new((x, y, z0)) for x, y in garis_xy]
    f = bm.faces.new(vs)
    ex = bmesh.ops.extrude_face_region(bm, geom=[f])
    bmesh.ops.translate(bm, verts=[v for v in ex["geom"] if isinstance(v, bmesh.types.BMVert)], vec=(0, 0, z1 - z0))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); me.materials.append(m)
    if bevel:
        md = ob.modifiers.new("bevel", "BEVEL"); md.width = bevel; md.segments = 3; md.limit_method = "ANGLE"
    if parent: ob.parent = parent
    return ob


def kamera_dof(loc, tgt, lens, fokus=None, fstop=2.8):
    c, t = camera("kamera", loc, tgt, lens=lens, dof=(fokus, fstop) if fokus else None)
    c.data.clip_start = 0.005; scn.camera = c
    return c


def render(nama):
    if "--tanpa-render" in argv:                     # uji bangun di laptop: semua render hanya di Colab
        print("TANPA RENDER", nama); return
    os.makedirs(os.path.join(OUT, "cek"), exist_ok=True)
    scn.render.filepath = os.path.join(OUT, "cek", nama); bpy.ops.render.render(write_still=True)
    print("tulis", scn.render.filepath)


# ================================================================ A. DIORAMA MEJA CERITA
def boneka_kayu(nama, loc, rotz, ke_arah=None):
    """Peg doll Lindemann ±7,5 cm: badan silinder dicat (jas biru, celana krem, sepatu hitam), kepala kayu polos berwajah lukis,
    topi kapten, lengan pasak kayu (satu menunjuk ke `ke_arah`, satu memegang teropong)."""
    rt = empty(nama, loc); rt.rotation_euler = (0, 0, rotz)
    KAYU = bump(mat_textured("kayu_muda", "#e8c494", "#c99a64", "wood", 60.0, rough=0.55), 900, 0.05)
    CAT_B = bm_mat("cat_biru", "#22356e", 0.35); CAT_K = bm_mat("cat_krem", "#efe3c6", 0.4); CAT_H = bm_mat("cat_hitam", "#141010", 0.3)
    EMAS_ = mat("cat_emas", "#d6a640", rough=0.3, metal=0.8); PUTIH = bm_mat("cat_putih", "#f6f2ea", 0.35)
    TINTA = mat("cat_tinta", "#1a120e", rough=0.3); PIPI = mat("cat_pipi", "#e88a80", rough=0.5); ABU_ = bm_mat("cat_kumis", "#d8d2c8", 0.45)
    p = []
    p.append(cyl(nama + "_sepatu", 0.0135, 0.005, (0, 0, 0.0025), CAT_H, parent=rt, seg=40, bevel=0.0012))
    p.append(cyl(nama + "_celana", 0.0131, 0.012, (0, 0, 0.0105), CAT_K, parent=rt, seg=40, bevel=0.0006))
    p.append(cyl(nama + "_jas", 0.0132, 0.032, (0, 0, 0.032), CAT_B, r2=0.0112, parent=rt, seg=40, bevel=0.001))
    p.append(sphere(nama + "_bahu", 0.0112, (0, 0, 0.048), CAT_B, scale=(1, 1, 0.55), parent=rt, seg=40))
    p.append(cyl(nama + "_kerah", 0.0062, 0.004, (0, 0, 0.0525), PUTIH, parent=rt, seg=32, bevel=0.0008))
    kepala = sphere(nama + "_kepala", 0.0128, (0, 0, 0.0645), KAYU, parent=rt, seg=48); p.append(kepala)
    for i in range(4):                                     # kancing ganda
        for sx in (-1, 1):
            z = 0.024 + i * 0.0062; r_ = 0.0132 - (0.0132 - 0.0112) * (z - 0.016) / 0.032
            p.append(sphere(f"{nama}_kancing{i}{sx}", 0.0009, (sx * 0.0034, -r_ - 0.0002, z), EMAS_, parent=rt, seg=12))
    # wajah lukis (menghadap -Y)
    zc = 0.0645; R = 0.0128
    def muka(dx, dz, lift=0.0002):
        y = -math.sqrt(max(0, R * R - dx * dx - dz * dz)) - lift; return (dx, y, zc + dz)
    for sx in (-1, 1):
        p.append(sphere(f"{nama}_mata{sx}", 0.0016, muka(sx * 0.0043, 0.0006), TINTA, scale=(0.85, 0.35, 1.25), parent=rt, seg=16))
        o = sphere(f"{nama}_alis{sx}", 0.0018, muka(sx * 0.0046, 0.0042), TINTA, scale=(1.6, 0.3, 0.35), parent=rt, seg=12)
        o.rotation_euler = (0, sx * 0.25, 0); p.append(o)
        p.append(sphere(f"{nama}_pipi{sx}", 0.0022, muka(sx * 0.0074, -0.0026), PIPI, scale=(1.1, 0.25, 0.8), parent=rt, seg=16))
        o = sphere(f"{nama}_kumis{sx}", 0.0021, muka(sx * 0.0024, -0.0034, 0.0005), ABU_, scale=(1.5, 0.55, 0.65), parent=rt, seg=16)
        o.rotation_euler = (0, -sx * 0.35, 0); p.append(o)
    p.append(sphere(nama + "_hidung", 0.0013, muka(0, -0.001, 0.0006), KAYU, parent=rt, seg=12))
    # topi kapten
    p.append(cyl(nama + "_topi_pita", 0.0126, 0.0042, (0, 0, 0.0752), CAT_B, parent=rt, seg=40, bevel=0.0006))
    p.append(cyl(nama + "_topi_atas", 0.0138, 0.0036, (0, 0, 0.0788), PUTIH, r2=0.0142, parent=rt, seg=40, bevel=0.0008))
    vs = cyl(nama + "_topi_pet", 0.0075, 0.001, (0, -0.0118, 0.0736), CAT_H, parent=rt, seg=32, bevel=0.0003)
    vs.scale = (1.0, 0.55, 1); vs.rotation_euler = (-0.25, 0, 0); p.append(vs)
    p.append(sphere(nama + "_lencana", 0.0016, (0, -0.0128, 0.0758), EMAS_, scale=(1, 0.4, 1), parent=rt, seg=16))
    # lengan pasak: kanan (−X) menunjuk, kiri (+X) memegang teropong
    bpy.context.view_layer.update()
    inv = rt.matrix_world.to_3x3().inverted()
    bahu_k = Vector((-0.0128, 0, 0.0465)); bahu_l = Vector((0.0128, 0, 0.0465))
    if ke_arah is not None:
        d = (inv @ (Vector(ke_arah) - rt.matrix_world.translation)).normalized()
    else:
        d = Vector((-0.6, -0.4, 0.7)).normalized()
    bahu_k, bahu_l = bahu_l, bahu_k                     # penunjuk di sisi +X (menghadap gunung), teropong di −X
    tangan_k = bahu_k + d * 0.026
    p.append(rod(nama + "_lengan_k", bahu_k, tangan_k - d * 0.003, 0.0034, CAT_B, parent=rt, seg=16))
    p.append(sphere(nama + "_tangan_k", 0.0040, tangan_k, KAYU, parent=rt, seg=24))
    tangan_l = bahu_l + Vector((-0.006, -0.012, -0.018))
    p.append(rod(nama + "_lengan_l", bahu_l, tangan_l, 0.0034, CAT_B, parent=rt, seg=16))
    p.append(sphere(nama + "_tangan_l", 0.0040, tangan_l, KAYU, parent=rt, seg=24))
    KUN = mat("kuningan", "#c9973a", rough=0.25, metal=1.0)
    p.append(rod(nama + "_teropong", tangan_l + Vector((0.002, 0.007, -0.006)), tangan_l + Vector((-0.004, -0.010, 0.010)), 0.0022, KUN, parent=rt, seg=16))
    return rt, kepala, p


def arah_A():
    dunia("#1c140e", 0.35)
    # meja & latar ruang (buram)
    MEJA = mat_textured("meja", "#6a3d20", "#4e2a14", "wood", 3.0, rough=0.45)
    box("meja", (3.0, 2.0, 0.05), (0, 0.2, -0.025), MEJA, bevel=0.004)
    BUKU = [bm_mat(f"buku{i}", c, 0.6) for i, c in enumerate(("#7a2a22", "#2a4a6a", "#5a6a3a", "#8a6a2a", "#3a2a4a"))]
    for i in range(9):
        box(f"buku{i}", (0.05 + RR.uniform(0, 0.03), 0.22, 0.26 + RR.uniform(0, 0.08)), (0.1 + i * 0.07, 0.95, 0.15), BUKU[i % 5], bevel=0.004)
    sphere("bola_lampu", 0.05, (-0.55, 1.0, 0.45), mat("lampu_jauh", "#ffd8a0", emit="#ffcf90", strength=20))
    # baki diorama + laut resin
    KAYU_B = mat_textured("baki", "#8a5a30", "#6a4220", "wood", 12.0, rough=0.5)
    for nm, sz, lc in (("baki_dasar", (1.04, 0.68, 0.02), (0, 0, 0.01)), ("baki_d", (1.04, 0.025, 0.06), (0, -0.3275, 0.03)),
                       ("baki_b", (1.04, 0.025, 0.06), (0, 0.3275, 0.03)), ("baki_k", (0.025, 0.68, 0.06), (-0.5075, 0, 0.03)),
                       ("baki_n", (0.025, 0.68, 0.06), (0.5075, 0, 0.03))):
        box(nm, sz, lc, KAYU_B, bevel=0.003)
    box("dasar_laut", (0.99, 0.63, 0.01), (0, 0, 0.022), bm_mat("dasar_laut_cat", "#174a5a", 0.8), bevel=0)
    RES = bm_mat("resin", "#3a9aa6", 0.03, **{"Transmission Weight": 0.75, "IOR": 1.45, "Coat Weight": 0.6})
    try:
        RES.use_raytrace_refraction = True; RES.surface_render_method = "DITHERED"
    except Exception: pass
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=220, y_subdivisions=140, size=1.0)
    rs = bpy.context.active_object; rs.name = "resin"; rs.scale = (0.99, 0.63, 1); rs.location = (0, 0, 0.044)
    rs.data.materials.append(RES)
    tx = bpy.data.textures.new("riak", "CLOUDS"); tx.noise_scale = 0.045; tx.noise_depth = 2
    md = rs.modifiers.new("riak", "DISPLACE"); md.texture = tx; md.strength = 0.004; md.texture_coords = "GLOBAL"
    for p_ in rs.data.polygons: p_.use_smooth = True
    box("resin_isi", (0.99, 0.63, 0.018), (0, 0, 0.034), RES, bevel=0)
    # pulau plastisin + pohon lumut + lava
    LIAT = bump(bm_mat("liat_hijau", "#4c7330", 0.62), 38, 0.9)
    LIAT_B = bump(bm_mat("liat_batu", "#6a5a4a", 0.65), 70, 0.6)
    pc = Vector((0.30, 0.16, 0.04))
    pl = sphere("pulau", 0.13, pc, LIAT, scale=(1.0, 0.75, 0.55), seg=64, cut=lambda c: c.z < -0.01)
    tx2 = bpy.data.textures.new("gumpal", "CLOUDS"); tx2.noise_scale = 0.35
    md = pl.modifiers.new("gumpal", "DISPLACE"); md.texture = tx2; md.strength = 0.02
    pk = sphere("puncak", 0.075, pc + Vector((0.01, 0.0, 0.06)), LIAT_B, scale=(1, 0.9, 0.95), seg=48)
    md = pk.modifiers.new("gumpal", "DISPLACE"); md.texture = tx2; md.strength = 0.012
    cyl("kawah", 0.022, 0.006, pc + Vector((0.012, 0, 0.13)), mat("kawah_merah", "#ff6a20", emit="#ff4a10", strength=6), seg=32, bevel=0)
    LUMUT = bump(bm_mat("lumut", "#3e6a2a", 0.9), 300, 0.8)
    for i in range(30):
        a = RR.uniform(0, 6.283); r_ = RR.uniform(0.07, 0.13)
        x = pc.x + r_ * math.cos(a); y = pc.y + r_ * 0.75 * math.sin(a)
        z = 0.04 + 0.093 * max(0.0, 1 - (r_ / 0.15) ** 2) ** 0.5
        sphere(f"lumut{i}", RR.uniform(0.008, 0.015), (x, y, z), LUMUT, seg=16)
    LAVA = mat("lava_liat", "#ff7a2a", emit="#ff5a14", strength=4)
    for k, ang in enumerate((-0.9, -0.3)):
        pts = [pc + Vector((0.012 + 0.10 * t * math.cos(ang), 0.10 * t * math.sin(ang) * 0.75, 0.122 - 0.075 * t ** 0.8)) for t in (0, 0.33, 0.66, 1.0)]
        cd = bpy.data.curves.new(f"lava{k}", "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 0.004; cd.bevel_resolution = 3
        sp = cd.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
        for i, q in enumerate(pts): sp.bezier_points[i].co = q; sp.bezier_points[i].handle_left_type = sp.bezier_points[i].handle_right_type = "AUTO"
        cd.materials.append(LAVA); link(bpy.data.objects.new(f"lava{k}", cd))
    # kolom abu dari kapas, ditopang kawat
    KAPAS = bump(bm_mat("kapas", "#8e8780", 1.0, **{"Sheen Weight": 1.0, "Sheen Roughness": 0.6, "Subsurface Weight": 0.15}), 900, 0.9, 8)
    KAPAS_P = bump(bm_mat("kapas_pijar", "#b07050", 1.0, **{"Sheen Weight": 1.0, "Emission Color": (*lin("#ff6a20"), 1), "Emission Strength": 1.2}), 900, 0.9, 8)
    rod("kawat", pc + Vector((0.012, 0, 0.12)), pc + Vector((0.03, 0.01, 0.6)), 0.0008, mat("kawat", "#9a9a9a", rough=0.3, metal=1.0))
    for i in range(34):
        t = i / 33; z = 0.17 + t * 0.48; r_ = 0.025 + 0.06 * t ** 1.2
        x = pc.x + 0.012 + RR.uniform(-1, 1) * (0.01 + 0.07 * t) + 0.03 * t; y = pc.y + RR.uniform(-1, 1) * (0.01 + 0.05 * t)
        sphere(f"kapas{i}", r_, (x, y, z), KAPAS_P if i < 4 else KAPAS, scale=(1, 1, 0.85), seg=32)
    lampu("pijar_kapas", "POINT", 3.0, "#ff7a30", pc + Vector((0.012, 0, 0.16)), ukuran=0.02)
    # kapal kayu mainan (Loudon) + buih cat
    kapal = empty("kapal", (-0.09, -0.07, 0.0)); kapal.rotation_euler = (0, 0, math.radians(22))
    luar = [(-0.16, -0.042), (0.09, -0.042), (0.165, 0.0), (0.09, 0.042), (-0.16, 0.042)]
    dalam = [(x * 0.94, y * 0.82) for x, y in luar]
    prisma("lambung_merah", luar, 0.034, 0.046, bm_mat("cat_merah_kapal", "#a8322a", 0.35), kapal, bevel=0.002)
    prisma("lambung_hitam", luar, 0.046, 0.072, bm_mat("cat_hitam_kapal", "#1a1614", 0.3), kapal, bevel=0.002)
    prisma("geladak", dalam, 0.072, 0.0755, mat_textured("geladak", "#d8b07a", "#b08050", "wood", 90.0, rough=0.5), kapal, bevel=0.001)
    box("rumah", (0.09, 0.05, 0.028), (-0.04, 0, 0.0895), bm_mat("cat_putih_kapal", "#f2ede2", 0.35), parent=kapal, bevel=0.002)
    for i in range(5):
        cyl(f"jendela{i}", 0.0035, 0.002, (-0.075 + i * 0.017, -0.0255, 0.092), mat("kaca_gelap", "#22303a", rough=0.15), rot=(math.pi / 2, 0, 0), parent=kapal, seg=16, bevel=0)
    cyl("cerobong", 0.011, 0.06, (-0.035, 0, 0.133), bm_mat("cat_hitam_kapal", "#1a1614", 0.3), parent=kapal, seg=32, bevel=0.001)
    cyl("cerobong_pita", 0.0113, 0.008, (-0.035, 0, 0.152), bm_mat("cat_merah_kapal", "#a8322a", 0.35), parent=kapal, seg=32, bevel=0.0005)
    TIANG = mat_textured("tiang", "#c8a070", "#a07848", "wood", 200.0, rough=0.5)
    for nm, x in (("tiang_b", -0.12), ("tiang_d", 0.06)):
        cyl(nm, 0.0022, 0.17, (x, 0, 0.16), TIANG, parent=kapal, seg=12, bevel=0)
    BENANG = mat("benang", "#d8ccb0", rough=0.9)
    for a, b in (((-0.12, 0, 0.245), (-0.16, 0, 0.076)), ((0.06, 0, 0.245), (0.165, 0, 0.076)), ((-0.12, 0, 0.245), (0.06, 0, 0.245))):
        rod("benang", a, b, 0.0005, BENANG, parent=kapal)
    for k, c in enumerate(("#c8302a", "#f4efe4", "#2a4aa0")):
        box(f"bendera{k}", (0.032, 0.0008, 0.0065), (-0.103, 0, 0.240 - k * 0.0065), bm_mat(f"kertas_bendera{k}", c, 0.8), parent=kapal, bevel=0)
    BUIH = bump(bm_mat("buih_cat", "#f4f2ee", 0.5), 400, 0.5)
    bpy.context.view_layer.update()
    for i in range(26):
        u = RR.uniform(-0.16, 0.17); s_ = RR.choice((-1, 1))
        lp = kapal.matrix_world @ Vector((u, s_ * (0.045 + RR.uniform(0, 0.012) + max(0, -u) * 0.12), 0.042))
        sphere(f"buih{i}", RR.uniform(0.004, 0.009), lp, BUIH, scale=(1.6, 1, 0.35), seg=16)
    asap = bump(bm_mat("kapas_asap", "#5a5550", 1.0, **{"Sheen Weight": 1.0}), 900, 0.9, 8)
    for i in range(6):
        lp = kapal.matrix_world @ Vector((-0.035 - i * 0.022, 0.004 * i, 0.172 + i * 0.012))
        sphere(f"asap{i}", 0.012 + i * 0.003, lp, asap, seg=24)
    # boneka Lindemann di haluan, menunjuk Krakatau
    haluan = kapal.matrix_world @ Vector((0.105, 0.0, 0.0755))
    bk, kepala, _ = boneka_kayu("lindemann", haluan, math.radians(28), ke_arah=pc + Vector((0, 0, 0.25)))
    # cahaya lampu meja + isi + tepi
    lampu("kunci", "AREA", 55.0, "#ffd9ae", (-0.55, -0.55, 0.75), ke=(0.0, 0.0, 0.05), ukuran=0.45)
    lampu("isi", "AREA", 12.0, "#bcd0ff", (0.7, -0.5, 0.35), ke=(0, 0, 0.08), ukuran=0.6)
    lampu("tepi", "AREA", 25.0, "#ffe2c0", (0.1, 0.9, 0.6), ke=(0, 0, 0.1), ukuran=0.5)
    bpy.context.view_layer.update()
    kp = kepala.matrix_world.translation
    fk = empty("fokus", kp)
    kamera_dof(kp + Vector((-0.17, -0.66, 0.12)), kp + Vector((0.12, 0.10, 0.0)), 44, fokus=fk, fstop=3.2)
    bloom(strength=0.35, threshold=1.2)
    render("arah_A")


# ================================================================ B. WAYANG KONTEMPORER
META = None
def tekstur(n): return os.path.join(SINI, "tekstur", f"wayang_{n}.png")


def mat_wayang(nama):
    m = bpy.data.materials.new("w_" + nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.55; setin(b, ["Specular IOR Level"], 0.35)
    im = N.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(tekstur(nama), check_existing=True)
    im.interpolation = "Cubic"
    L.new(im.outputs["Color"], b.inputs["Base Color"])
    gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; gt.inputs[1].default_value = 0.5
    L.new(im.outputs["Alpha"], gt.inputs[0]); L.new(gt.outputs[0], b.inputs["Alpha"])
    # sedikit kilau emas pada prada (bagian kuning terang)
    try: m.surface_render_method = "DITHERED"
    except Exception: pass
    try: m.use_transparent_shadow = True
    except Exception: pass
    return m


def papan(nama, tinggi, loc, pivot=None, parent=None, rot_y=0.0, tex=None):
    """Bidang x–z (menghadap −Y) bertekstur wayang; pivot = piksel (x, y) yang jadi titik asal."""
    tex = tex or nama
    w, h = META[tex]["ukuran"]
    lebar = tinggi * w / h
    px, py = pivot if pivot else (w / 2, h)
    x0 = -px / w * lebar; x1 = (1 - px / w) * lebar; z1 = py / h * tinggi; z0 = -(1 - py / h) * tinggi
    me = bpy.data.meshes.new(nama)
    me.from_pydata([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    me.materials.append(mat_wayang(tex))
    ob = link(bpy.data.objects.new(nama, me)); ob.location = loc; ob.rotation_euler = (0, rot_y, 0)
    if parent: ob.parent = parent
    return ob


def arah_B():
    global META
    META = json.load(open(os.path.join(SINI, "tekstur", "wayang.json")))
    dunia("#0a0604", 0.2)
    # kelir: kain bercahaya hangat (pusat terang → tepi gelap) yang juga menerima bayangan wayang
    m = bpy.data.materials.new("kelir"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin("#f2dcae"), 1); b.inputs["Roughness"].default_value = 0.95
    tc = N.new("ShaderNodeTexCoord"); vm = N.new("ShaderNodeVectorMath"); vm.operation = "LENGTH"
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, 1.75)
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], vm.inputs[0])
    cr = N.new("ShaderNodeValToRGB"); L.new(vm.outputs["Value"], cr.inputs["Fac"])
    cr.color_ramp.elements[0].position = 0.0; cr.color_ramp.elements[0].color = (*lin("#ffc66a"), 1)
    cr.color_ramp.elements[1].position = 1.9; cr.color_ramp.elements[1].color = (*lin("#3a1a0a"), 1)
    L.new(cr.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = 0.5
    kn = N.new("ShaderNodeTexNoise"); kn.inputs["Scale"].default_value = 140; L.new(tc.outputs["Object"], kn.inputs["Vector"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.08; L.new(kn.outputs["Fac"], bp.inputs["Height"])
    L.new(bp.outputs["Normal"], b.inputs["Normal"])
    me = bpy.data.meshes.new("kelir"); me.from_pydata([(-2.3, 0, -1.3), (2.3, 0, -1.3), (2.3, 0, 1.3), (-2.3, 0, 1.3)], [], [(0, 1, 2, 3)])
    me.materials.append(m); kl = link(bpy.data.objects.new("kelir", me)); kl.location = (0, 0.34, 0.05)
    PLM = bm_mat("palemahan", "#5a1410", 0.8)
    box("pinggir_bawah", (4.6, 0.01, 0.16), (0, 0.335, -1.18), PLM, bevel=0)
    # lapisan wayang dari belakang ke depan
    papan("abu", 1.25, (0.78, 0.29, -0.03), pivot=(1000, 1500))
    papan("gunung", 0.70, (0.78, 0.27, -0.55), pivot=(1000, 900))
    papan("ombak_belakang", 3.6 * 420 / 3200, (0.0, 0.22, -0.66), pivot=(1600, 420))
    papan("kapal", 0.64, (-0.12, 0.18, -0.50), pivot=(800, 735), rot_y=math.radians(-2.5))
    papan("ombak_depan", 3.6 * 380 / 3200, (0.15, 0.13, -0.86), pivot=(1600, 380))
    # Lindemann: badan + lengan bersendi (pasak emas), menunjuk ke gunung
    HB = 1.42; k = HB / 2200
    bd = papan("lindemann", HB, (-1.02, 0.06, -0.80), pivot=(500, 2200))
    bh = Vector(((520 - 500) * k, 0, (2200 - 540) * k))
    la_d = papan("lengan_atas_depan", 560 * k, bh + Vector((0, -0.004, 0)), pivot=(130, 40), parent=bd, rot_y=math.radians(-72), tex="lengan_atas")
    lb_d = papan("lengan_bawah_depan", 700 * k, Vector((0, -0.002, -(510 - 40) * k)), pivot=(130, 40), parent=la_d, rot_y=math.radians(-58), tex="lengan_bawah")
    la_b = papan("lengan_atas_belakang", 560 * k, bh + Vector((-0.02, 0.004, 0)), pivot=(130, 40), parent=bd, rot_y=math.radians(-12), tex="lengan_atas")
    lb_b = papan("lengan_bawah_belakang", 700 * k, Vector((0, 0.002, -(510 - 40) * k)), pivot=(130, 40), parent=la_b, rot_y=math.radians(-28), tex="lengan_teropong")
    EM = mat("pasak", "#e0b04a", rough=0.3, metal=1.0)
    for nm, par, z in (("pasak_bahu_d", la_d, 0.0), ("pasak_siku_d", lb_d, 0.0), ("pasak_bahu_b", la_b, 0.0), ("pasak_siku_b", lb_b, 0.0)):
        cyl(nm, 0.011, 0.006, (0, -0.004, z), EM, rot=(math.pi / 2, 0, 0), parent=par, seg=24, bevel=0.001)
    # gapit (tangkai tanduk) & tuding (tangkai tangan) → tertancap di gedebog
    TND = bm_mat("tanduk", "#2a1a10", 0.35)
    bpy.context.view_layer.update()
    rod("gapit", (-1.02, 0.055, -0.80 + 0.9), (-1.02, 0.055, -1.05), 0.008, TND)
    for nm, lb in (("tuding_d", lb_d), ("tuding_b", lb_b)):
        ujung = lb.matrix_world @ Vector((0, -0.003, -(684 - 40) * k))
        rod(nm, ujung, Vector((ujung.x - 0.25, ujung.y - 0.02, -1.05)), 0.0045, TND)
    for nm, x, y, z in (("gapit_kapal", -0.12, 0.175, -0.52), ("gapit_gunung", 0.78, 0.265, -0.66), ("gapit_abu", 0.62, 0.285, -0.2)):
        rod(nm, (x, y, z + 0.1), (x - 0.05, y, -1.05), 0.006, TND)
    # gedebog (batang pisang) di bawah kelir
    GD = mat_textured("gedebog", "#c2bd84", "#8e8a52", "wood", 6.0, rough=0.6)
    cyl("gedebog", 0.14, 4.8, (0, 0.02, -0.98), GD, rot=(0, math.pi / 2, 0), seg=48, bevel=0.01)
    # blencong: lampu minyak di depan atas (bayangan wayang jatuh ke kelir)
    lampu("blencong", "POINT", 700.0, "#ffb05a", (0.25, -1.6, 1.05), ukuran=0.04)
    lampu("pantul", "AREA", 60.0, "#ffcf9a", (0.0, -3.0, -0.6), ke=(0, 0.2, 0.0), ukuran=2.5)
    kamera_dof((0.0, -4.35, 0.02), (0.0, 0.3, -0.02), 50)
    bloom(strength=0.3, threshold=1.3)
    render("arah_B")


# ================================================================ C. BUKU CERITA GOUACHE
def tokoh_buku(nama, loc, rotz, ke_arah):
    """Tokoh kepala besar (±1,45 m, kepala ±1/3,7): jas kapten, kumis, topi; lengan kanan menunjuk, kiri memegang teropong."""
    rt = empty(nama, loc); rt.rotation_euler = (0, 0, rotz)
    KUL = bm_mat("kulit_c", "#e9b48c", 0.55, **{"Subsurface Weight": 0.15}); JAS = bm_mat("jas_c", "#2a3a78", 0.7)
    KRM = bm_mat("celana_c", "#ece0c4", 0.7); SPT = bm_mat("sepatu_c", "#2a1c16", 0.35); PTH = bm_mat("putih_c", "#f6f2ea", 0.5)
    EMS = mat("emas_c", "#d6a640", rough=0.3, metal=0.8); HTM = mat("hitam_c", "#16100c", rough=0.3); KMS = bm_mat("kumis_c", "#cfc8bc", 0.8)
    PIP = mat("pipi_c", "#e88a80", rough=0.6)
    p = []
    for sx in (-1, 1):
        p.append(sphere(f"{nama}_sepatu{sx}", 0.09, (sx * 0.09, -0.04, 0.05), SPT, scale=(0.8, 1.35, 0.55), parent=rt))
        p.append(cyl(f"{nama}_kaki{sx}", 0.075, 0.34, (sx * 0.09, 0, 0.25), KRM, parent=rt, bevel=0.02))
    p.append(cyl(nama + "_jas", 0.215, 0.52, (0, 0, 0.64), JAS, r2=0.16, parent=rt, seg=40, bevel=0.03))
    p.append(sphere(nama + "_bahu", 0.17, (0, 0, 0.88), JAS, scale=(1.05, 0.85, 0.5), parent=rt, seg=40))
    p.append(cyl(nama + "_kerah", 0.085, 0.06, (0, 0, 0.95), PTH, parent=rt, bevel=0.015))
    for i in range(4):
        for sx in (-1, 1):
            z = 0.5 + i * 0.1; r_ = 0.215 - (0.215 - 0.16) * (z - 0.38) / 0.52
            p.append(sphere(f"{nama}_kancing{i}{sx}", 0.018, (sx * 0.055, -r_ - 0.004, z), EMS, parent=rt, seg=16))
    K0 = Vector((0, 0, 1.16)); R = 0.2
    p.append(sphere(nama + "_kepala", R, K0, KUL, parent=rt, seg=48))
    def muka(dx, dz, lift=0.002):
        y = -math.sqrt(max(0, R * R - dx * dx - dz * dz)) - lift; return K0 + Vector((dx, y, dz))
    for sx in (-1, 1):
        p.append(sphere(f"{nama}_telinga{sx}", 0.045, K0 + Vector((sx * 0.195, 0, -0.01)), KUL, scale=(0.5, 0.8, 1), parent=rt))
        p.append(sphere(f"{nama}_mata{sx}", 0.036, muka(sx * 0.07, 0.02), HTM, scale=(0.8, 0.45, 1.25), parent=rt, seg=16))
        p.append(sphere(f"{nama}_kilau{sx}", 0.011, muka(sx * 0.062, 0.04, 0.016), PTH, parent=rt, seg=8))
        o = sphere(f"{nama}_alis{sx}", 0.03, muka(sx * 0.075, 0.085), KMS, scale=(1.7, 0.55, 0.55), parent=rt, seg=12)
        o.rotation_euler = (0, sx * 0.2, 0); p.append(o)
        p.append(sphere(f"{nama}_pipi{sx}", 0.032, muka(sx * 0.115, -0.04), PIP, scale=(1.1, 0.3, 0.8), parent=rt, seg=16))
        o = sphere(f"{nama}_kumis{sx}", 0.038, muka(sx * 0.05, -0.065, 0.012), KMS, scale=(1.5, 0.7, 0.75), parent=rt, seg=16)
        o.rotation_euler = (0, -sx * 0.3, 0); p.append(o)
    p.append(sphere(nama + "_hidung", 0.036, muka(0, -0.02, 0.01), bm_mat("hidung_c", "#e8a080", 0.5), parent=rt))
    p.append(cyl(nama + "_topi_pita", 0.19, 0.08, K0 + Vector((0, 0, 0.165)), JAS, parent=rt, seg=40, bevel=0.01))
    p.append(cyl(nama + "_topi_atas", 0.205, 0.05, K0 + Vector((0, 0, 0.225)), PTH, r2=0.215, parent=rt, seg=40, bevel=0.012))
    vs = cyl(nama + "_pet", 0.12, 0.016, K0 + Vector((0, -0.17, 0.13)), HTM, parent=rt, seg=32, bevel=0.004)
    vs.scale = (1, 0.6, 1); vs.rotation_euler = (-0.3, 0, 0); p.append(vs)
    p.append(sphere(nama + "_lencana", 0.024, K0 + Vector((0, -0.19, 0.175)), EMS, scale=(1, 0.4, 1), parent=rt, seg=16))
    bpy.context.view_layer.update()
    inv = rt.matrix_world.to_3x3().inverted()
    d = (inv @ (Vector(ke_arah) - rt.matrix_world.translation)).normalized()
    bahu_k = Vector((0.19, 0, 0.85)); siku = bahu_k + (d * 0.6 + Vector((0, 0, -0.4))).normalized() * 0.2
    tgn = siku + d * 0.22
    p.append(rod(nama + "_lengan_k1", bahu_k, siku, 0.058, JAS, parent=rt, seg=20))
    p.append(sphere(nama + "_siku_k", 0.058, siku, JAS, parent=rt, seg=20))
    p.append(rod(nama + "_lengan_k2", siku, tgn, 0.052, JAS, parent=rt, seg=20))
    p.append(sphere(nama + "_tangan_k", 0.065, tgn + d * 0.03, KUL, parent=rt))
    p.append(rod(nama + "_telunjuk", tgn + d * 0.06, tgn + d * 0.13, 0.017, KUL, parent=rt, seg=12))
    bahu_l = Vector((-0.19, 0, 0.85)); tgn_l = Vector((-0.27, -0.12, 0.5))
    p.append(rod(nama + "_lengan_l", bahu_l, tgn_l, 0.056, JAS, parent=rt, seg=20))
    p.append(sphere(nama + "_tangan_l", 0.065, tgn_l, KUL, parent=rt))
    KUN = mat("kuningan_c", "#c9973a", rough=0.25, metal=1.0)
    p.append(rod(nama + "_teropong", tgn_l + Vector((0, 0.1, -0.12)), tgn_l + Vector((0, -0.12, 0.12)), 0.03, KUN, parent=rt, seg=20))
    return rt, p


def arah_C():
    import gaya
    dunia(None, 1.0, gradien=[(0.0, "#f2c27a"), (0.08, "#e9a070"), (0.35, "#b0686a"), (0.75, "#4a3e62")])
    sun = matahari(3.2, "#ffd4a0", 22, 200)
    # dek, pagar, cerobong, tiang
    DEK = mat_textured("dek_c", "#c8955c", "#9a6a3a", "wood", 1.6, rough=0.6)
    box("dek", (9, 6, 0.2), (0, 0.5, -0.1), DEK, bevel=0.02)
    PG = bm_mat("pagar_c", "#f0e6d2", 0.6)
    for i in range(15):
        cyl(f"tiang_pagar{i}", 0.035, 0.95, (-4.2 + i * 0.6, 2.4, 0.475), PG, bevel=0.01)
    box("pagar_atas", (9, 0.09, 0.07), (0, 2.4, 0.97), PG, bevel=0.02)
    box("pagar_tengah", (9, 0.05, 0.05), (0, 2.4, 0.5), PG, bevel=0.015)
    HTM = bm_mat("cat_hitam_c", "#1e1a18", 0.5)
    cyl("cerobong", 0.5, 4.0, (-2.9, 1.0, 2.0), HTM, seg=40, bevel=0.03)
    cyl("cerobong_pita", 0.51, 0.45, (-2.9, 1.0, 3.4), bm_mat("merah_c", "#b8402e", 0.5), seg=40, bevel=0.02)
    cyl("tiang_kapal", 0.08, 9.0, (2.6, 0.2, 4.5), mat_textured("kayu_tiang_c", "#a07040", "#7a5028", "wood", 2.0), seg=16)
    rod("tali", (2.6, 0.2, 8.6), (4.4, 2.4, 1.0), 0.015, bm_mat("tali_c", "#d8c8a0", 0.9))
    ASP = bm_mat("asap_c", "#5a524c", 0.95)
    for i in range(9):
        sphere(f"asap{i}", 0.45 + i * 0.12, (-2.9 - i * 0.55, 1.0 + i * 0.3, 4.4 + i * 0.5), ASP, scale=(1, 1, 0.8), seg=32)
    # laut & gunung jauh dengan kolom abu
    LT = bump(bm_mat("laut_c", "#2a6a7a", 0.25), 0.02, 0.35)
    box("laut", (30000, 30000, 1), (0, 0, -3.5), LT, bevel=0)
    GN = bm_mat("gunung_c", "#4a5a3a", 0.85)
    gx, gy = 2075.0, 2300.0
    cyl("gunung", 340, 240, (gx, gy, -3 + 120), GN, r2=50, seg=64, bevel=10)
    cyl("gunung2", 260, 150, (gx - 420, gy + 200, -3 + 75), GN, r2=40, seg=64, bevel=10)
    ABU = bm_mat("abu_c", "#5a4e48", 0.95)
    PJR = bm_mat("abu_pijar_c", "#7a4a3a", 0.95, **{"Emission Color": (*lin("#ff6a20"), 1), "Emission Strength": 2.5})
    for i in range(30):
        t = i / 29; z = 240 + t * 1400; r_ = 70 + 260 * t ** 1.1
        sphere(f"abu{i}", r_, (gx + RR.uniform(-1, 1) * (30 + 260 * t), gy + RR.uniform(-1, 1) * 80, z), PJR if i < 4 else ABU, scale=(1, 1, 0.82), seg=32)
    # tokoh
    rt, parts = tokoh_buku("lindemann", (-0.06, 0.74, 0.0), math.radians(25), ke_arah=(gx, gy, 600))
    lampu("isi_c", "AREA", 300.0, "#aac0ff", (-3, -2, 3), ke=(0.3, 0.9, 1.0), ukuran=3)
    # gaya lukisan + garis tipis
    gy_ = gaya.terapkan("lukisan", lebar_pandang=8.0, out=OUT)
    tokoh.outline_objek([o for o in bpy.context.scene.objects if o.type == "MESH" and o.name not in ("laut",)
                         and (o.location - Vector((0, 0, 0))).length < 50], 0.02 * max(gy_["garis"], 0.4))
    kamera_dof((-0.6, -1.8, 1.15), (1.0, 1.4, 1.2), 28)
    bloom(strength=0.3, threshold=1.2)
    if gy_["pasca"]: gy_["pasca"]()
    render("arah_C")


{"A": arah_A, "B": arah_B, "C": arah_C}[ARAH]()
