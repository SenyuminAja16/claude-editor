"""Adegan uji 3D: geladak kapal Loudon di Teluk Lampung, Minggu 26 Agustus 1883 (naskah v2 bagian 3).
blender -b -P adegan_loudon.py -- [--still N,N,...] [--res 960x540] [--out DIR] [--anim]
"""
import sys, math, os
sys.path.insert(0, "/home/ahmad-mafaza-afnani/Documents/claude-editor/tools/b3d")
import bpy
from mathutils import Vector
from kit import *

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
OUT = opt("--out", "/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/dd5c2d85-b38b-4bdd-950c-eb185fe6f6f8/scratchpad/b3d/out")
RES = tuple(int(x) for x in opt("--res", "1920x1080").split("x"))
FPS, END = 24, 492
F = lambda sec: int(round(sec * FPS)) + 1     # detik → frame
# potongan kamera (dari narasi.srt + 0,5 dtk jeda awal)
CUT = {"A": F(0), "B1": F(3.4), "B2": F(7.8), "C1": F(10.4), "C2": F(12.4), "D": F(14.65)}
STRIKES = [F(15.3), F(17.2), F(18.1), F(19.2)]

reset()
scn = setup_render(RES, FPS, samples=int(opt("--samples", 48)), frames=(1, END))
scn.view_settings.exposure = 0.6

# ---------- bahan ----------
WOOD_DECK = mat_textured("deck", "#b07a48", "#8a5a33", "planks", 1.6, extra_dark="#3b2615")
WOOD = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)
WOOD_DARK = mat_textured("wood_dark", "#5e3b22", "#432814", "wood", 3)
IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
HULL_TOP = mat("hull_top", "#25262b", rough=0.5, metal=0.3)
HULL_RED = mat("hull_red", "#7b2e22", rough=0.6)
WHITE = mat("paint_white", "#e9e2d0", rough=0.55)
CREAM = mat("canvas", "#d8ccaa", rough=0.9)
ROPE = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
GLASS = mat("lamp_glass", "#ffcf87", rough=0.1, emit="#ffb357", strength=12)
WINDOW = mat("window_warm", "#ffcf87", rough=0.3, emit="#ffae4d", strength=6)
BLACK = mat("funnel", "#1b1b1d", rough=0.6)
BAND = mat("funnel_band", "#c9a24a", rough=0.5)
DECK, KOTOR = mat_dirt_mix(WOOD_DECK, "#5d5853", "deck_kotor")

# ---------- langit & dunia ----------
w = bpy.data.worlds.new("malam"); scn.world = w; w.use_nodes = True
WN = w.node_tree.nodes; WL = w.node_tree.links
bg = WN["Background"]
grad = WN.new("ShaderNodeTexGradient"); grad.gradient_type = "LINEAR"
tc = WN.new("ShaderNodeTexCoord"); sep = WN.new("ShaderNodeSeparateXYZ"); WL.new(tc.outputs["Generated"], sep.inputs[0])
mrz = WN.new("ShaderNodeMapRange"); mrz.inputs["From Min"].default_value = -0.02; mrz.inputs["From Max"].default_value = 0.45
WL.new(sep.outputs["Z"], mrz.inputs["Value"])
ramp = WN.new("ShaderNodeValToRGB"); WL.new(mrz.outputs["Result"], ramp.inputs["Fac"])
ramp.color_ramp.elements[0].position = 0.0; ramp.color_ramp.elements[0].color = (*lin("#8a6f6a"), 1)   # cakrawala berabu
ramp.color_ramp.elements.new(0.25).color = (*lin("#4d5a78"), 1)
ramp.color_ramp.elements[-1].position = 1.0; ramp.color_ramp.elements[-1].color = (*lin("#26304a"), 1)  # langit malam
WL.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.1
WSTR = bg.inputs["Strength"]

# cahaya utama (bulan tertutup abu → biru redup) + kilat
moon = bpy.data.lights.new("redup", "SUN"); moon.energy = 1.6; moon.color = lin("#9fb4e0"); moon.angle = 0.2
mo = link(bpy.data.objects.new("redup", moon)); mo.rotation_euler = (math.radians(55), 0, math.radians(-30))
flash = bpy.data.lights.new("kilat", "SUN"); flash.energy = 0.0; flash.color = lin("#dfe8ff"); flash.angle = 0.05
fo = link(bpy.data.objects.new("kilat", flash)); fo.rotation_euler = (math.radians(25), 0, math.radians(150))
glow = bpy.data.lights.new("cahaya_gunung", "SUN"); glow.energy = 0.9; glow.color = lin("#ff8a4a")
go = link(bpy.data.objects.new("cahaya_gunung", glow)); go.rotation_mode = "QUATERNION"; go.rotation_quaternion = Vector((0.65, 0.76, -0.25)).to_track_quat("-Z", "Y")

# ---------- laut ----------
bpy.ops.mesh.primitive_plane_add(size=2)
sea = bpy.context.active_object; sea.name = "laut"
oc = sea.modifiers.new("ombak", "OCEAN"); oc.geometry_mode = "GENERATE"
oc.resolution = 14; oc.spatial_size = 120; oc.repeat_x = oc.repeat_y = 9; oc.wave_scale = 0.9; oc.choppiness = 1.1
oc.wind_velocity = 14; oc.random_seed = 3
oc.time = 0; oc.keyframe_insert("time", frame=1); oc.time = END / FPS; oc.keyframe_insert("time", frame=END)
for fc in sea.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = "LINEAR"
sea.location = (-450, -450, -0.2)
sea.data.materials.append(mat("laut", "#0f2a33", rough=0.12, spec=0.6))
for p in sea.data.polygons: p.use_smooth = True

# ---------- kapal ----------
ship = empty("kapal")
L0, L1 = -20.0, 20.0
def half_w(x):
    if x > 6: return 4.0 * max(0.0, 1 - ((x - 6) / 14) ** 2) ** 0.6
    if x < -15: return 4.0 * max(0.15, 1 - ((x + 15) / 5.5) ** 2) ** 0.5
    return 4.0
import bmesh
bm = bmesh.new(); prof = [(-1, 2.0), (-0.97, 0.6), (-0.9, -0.2), (-0.65, -1.4), (0, -1.9), (0.65, -1.4), (0.9, -0.2), (0.97, 0.6), (1, 2.0)]
st = []
for i in range(41):
    x = L0 + (L1 - L0) * i / 40; wv = max(half_w(x), 0.02)
    st.append([bm.verts.new((x, sy * wv, z if wv > 0.05 else max(z, 0.4 * z))) for sy, z in prof])
for i in range(40):
    for j in range(len(prof) - 1):
        bm.faces.new((st[i][j], st[i + 1][j], st[i + 1][j + 1], st[i][j + 1]))
bm.faces.new(st[0][::-1])
hull = bpy.data.meshes.new("lambung"); bm.to_mesh(hull); bm.free()
ho = link(bpy.data.objects.new("lambung", hull)); ho.parent = ship
ho.data.materials.append(HULL_TOP); ho.data.materials.append(HULL_RED)
for p in ho.data.polygons:
    p.use_smooth = True; p.material_index = 1 if p.center.z < 0.15 else 0
# garis putih lambung
for x0 in range(-19, 19):
    xm = x0 + 0.5; wv = half_w(xm)
    if wv > 0.3:
        for sy in (-1, 1):
            box("garis", (1.02, 0.03, 0.12), (xm, sy * (wv * 0.985 + 0.02), 1.55), WHITE, bevel=0.0, parent=ship)
# geladak
bm = bmesh.new(); outline = []
xs = [L0 + (L1 - L0) * i / 40 for i in range(41)]
pts = [(x, -half_w(x)) for x in xs] + [(x, half_w(x)) for x in reversed(xs)]
vs = [bm.verts.new((x, y, 2.0)) for x, y in pts]
bm.faces.new(vs); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.12)
deck = bpy.data.meshes.new("geladak"); bm.to_mesh(deck); bm.free()
do = link(bpy.data.objects.new("geladak", deck)); do.parent = ship; do.data.materials.append(DECK)
# pagar (bulwark): tiang + pegangan
for side in (-1, 1):
    prev = None
    for x in [L0 + 0.6 + 1.25 * i for i in range(32)]:
        if x > L1 - 0.8: break
        y = side * (half_w(x) - 0.08)
        box("tiang_pagar", (0.1, 0.1, 0.95), (x, y, 2.5), WOOD_DARK, parent=ship, bevel=0.015)
        p = Vector((x, y, 2.98))
        if prev: rod("pegangan", prev, p, 0.055, WOOD, parent=ship, seg=10)
        prev = p
    for xx in range(-18, 18, 2):
        xm = xx + 1; y = side * (half_w(xm) - 0.06)
        box("papan_pagar", (2.0, 0.05, 0.35), (xm, y, 2.25), WOOD_DARK, parent=ship, bevel=0.01)
# rumah geladak + anjungan
box("rumah_geladak", (9, 5.2, 2.5), (6.5, 0, 3.3), WHITE, parent=ship, bevel=0.06)
box("atap_rumah", (9.6, 5.8, 0.15), (6.5, 0, 4.62), WOOD_DARK, parent=ship, bevel=0.03)
for x in (3.0, 4.6, 6.2, 7.8, 9.4):
    for sy in (-1, 1):
        box("jendela", (0.7, 0.06, 0.6), (x, sy * 2.62, 3.6), WINDOW, parent=ship, bevel=0.02)
        box("bingkai", (0.85, 0.05, 0.75), (x, sy * 2.6, 3.6), WOOD_DARK, parent=ship, bevel=0.01)
box("pintu", (0.06, 1.0, 1.9), (1.98, 0, 3.0), WOOD, parent=ship, bevel=0.02)
box("anjungan", (3.2, 5.0, 1.6), (9.5, 0, 5.5), WHITE, parent=ship, bevel=0.05)
box("atap_anjungan", (3.8, 6.4, 0.12), (9.5, 0, 6.38), WOOD_DARK, parent=ship, bevel=0.02)
for sy in (-1, 0, 1):
    box("jendela_anj", (0.06, 1.2, 0.6), (7.88, sy * 1.5, 5.7), WINDOW, parent=ship, bevel=0.02)
# cerobong
cyl("cerobong", 1.0, 6.0, (4.0, 0, 7.6), BLACK, parent=ship)
cyl("cincin_cerobong", 1.03, 0.8, (4.0, 0, 9.4), BAND, parent=ship)
cyl("bibir_cerobong", 1.1, 0.25, (4.0, 0, 10.55), BLACK, parent=ship)
# ventilator
for x, sy in ((0.8, -1.4), (0.8, 1.4), (-9.5, 2.2)):
    cyl("vent", 0.22, 1.4, (x, sy, 2.7), WHITE, parent=ship)
    sphere("vent_mulut", 0.38, (x - 0.15, sy, 3.5), WHITE, scale=(1, 1, 0.9), parent=ship, cut=lambda c: c.x < -0.12)
    cyl("vent_dalam", 0.27, 0.05, (x - 0.33, sy, 3.5), mat("vent_in", "#7a2a20"), rot=(0, math.pi / 2, 0), parent=ship)
# tiang-tiang
def mast(name, x, h):
    base = Vector((x, 0, 2.0))
    cyl(name, 0.2, h, (x, 0, 2.0 + h / 2), WOOD, r2=0.1, parent=ship)
    for zf, ln in ((0.62, 7.0), (0.85, 5.0)):
        z = 2.0 + h * zf
        cyl(name + "_yard", 0.09, ln, (x, 0, z), WOOD, rot=(math.pi / 2, 0, 0), r2=0.06, parent=ship)
        cyl(name + "_layar", 0.18, ln * 0.92, (x + 0.05, 0, z - 0.18), CREAM, rot=(math.pi / 2, 0, 0), parent=ship)
    top = Vector((x, 0, 2.0 + h))
    cyl(name + "_pucuk", 0.12, 0.25, (x, 0, 2.0 + h + 0.1), WOOD_DARK, parent=ship)
    for sy in (-1, 1):
        for dx in (-1.2, 0.0, 1.2):
            rod(name + "_tali", (x, 0, 2.0 + h * 0.9), (x + dx, sy * (half_w(x) - 0.1), 2.95), 0.02, ROPE, parent=ship, seg=6)
    rod(name + "_stag", top, (x + (12 if x < 10 else 8), 0, 3.0 if x < 10 else 2.9), 0.022, ROPE, parent=ship, seg=6)
    return top
MAIN_TOP = mast("tiang_utama", -6.0, 15.0)
FORE_TOP = mast("tiang_depan", 14.0, 13.0)
# palka (turun ke bawah dek)
box("palka", (2.4, 2.0, 0.55), (-12.0, 0, 2.3), WOOD_DARK, parent=ship, bevel=0.04)
box("palka_lubang", (1.9, 1.5, 0.05), (-12.0, 0, 2.58), mat("gelap", "#0b0806", rough=1), parent=ship, bevel=0.0)
box("tutup_palka", (1.0, 1.8, 0.08), (-13.55, 0, 2.65), WOOD, rot=(0, math.radians(-20), 0), parent=ship)
for i in range(4):
    box("anak_tangga", (0.08, 1.2, 0.06), (-11.2 - i * 0.18, 0, 2.5 - i * 0.22), WOOD, parent=ship, bevel=0.0)
# sekoci tertutup kanvas di sisi
for sy in (-1, 1):
    sphere("sekoci", 1.0, (-1.5, sy * 3.4, 4.2), WOOD, scale=(2.6, 0.75, 0.45), parent=ship, cut=lambda c: c.z > 0.15)
    box("kanvas_sekoci", (4.8, 1.3, 0.12), (-1.5, sy * 3.4, 4.3), CREAM, parent=ship, bevel=0.05)
    for dx in (-2.3, 1.2):
        rod("davit", (-1.5 + dx, sy * 3.6, 2.9), (-1.5 + dx, sy * 3.5, 5.2), 0.06, IRON, parent=ship)
# muatan di sekitar tiang utama
DK = 2.06
for i, (x, y, rz) in enumerate([(-4.2, -2.4, 0.2), (-4.9, -2.6, 0.9), (-7.6, 2.3, 0.4), (-8.4, 2.6, 0.0), (-15.5, -2.0, 0.3)]):
    s = 0.85 if i % 2 else 1.0
    crate(f"peti{i}", (x, y, DK + s / 2), s, WOOD, WOOD_DARK, rot=(0, 0, rz))
crate("peti_atas", (-4.5, -2.5, DK + 1.0 + 0.35), 0.7, WOOD, WOOD_DARK, rot=(0, 0, 0.5))
for i, (x, y) in enumerate([(-7.3, -2.6), (-7.9, -2.0), (-8.6, -2.7), (-16.2, 2.2), (-15.4, 2.6), (0.5, 2.9)]):
    barrel(f"tong{i}", (x, y, DK + 0.45), WOOD, IRON)
barrel("tong_rebah", (-9.4, -2.5, DK + 0.33), WOOD, IRON, rot=(math.pi / 2, 0, 0.6))
for x, y in ((-5.0, 1.5), (-10.5, -1.0), (12.5, 2.0), (-17.0, 0.0)):
    rope_coil("gulungan", (x, y, DK), ROPE)
cyl("jangkar_derek", 0.45, 1.6, (16.0, 0, 2.8), IRON, rot=(math.pi / 2, 0, 0), parent=ship)
rod("rantai", (16.5, 1.0, 2.6), (20.5, 1.2, -0.5), 0.05, IRON, parent=ship)
# lentera (bergoyang)
LANTERNS = []
for i, (x, y, z) in enumerate([(-6.0, 0.35, 4.3), (-12.0, 1.6, 3.6), (-2.0, -2.9, 3.4), (1.6, 0.9, 3.9), (-15.0, -3.0, 3.4), (12.0, -2.0, 3.4)]):
    lr, ll = lantern(f"lentera{i}", (x, y, z), IRON, GLASS, energy=90)
    LANTERNS.append(lr)
    rod("gantungan", (x, y, z + 0.27), (x, y, z + 0.7), 0.012, IRON)
    for f in range(1, END + 1, 18):
        lr.rotation_euler = (0.12 * math.sin(f * 0.11 + i), 0.08 * math.cos(f * 0.09 + i), 0); lr.keyframe_insert("rotation_euler", frame=f)

# kapal bergoyang di jangkar
for f in range(1, END + 1, 12):
    ship.rotation_euler = (0.022 * math.sin(f * 0.05), 0.012 * math.sin(f * 0.037 + 1), 0.0)
    ship.location = (0, 0, 0.12 * math.sin(f * 0.05 + 0.6)); ship.keyframe_insert("rotation_euler", frame=f); ship.keyframe_insert("location", frame=f)
for o in list(bpy.data.objects):
    if o.parent is None and o not in (ship, sea, mo, fo, go) and o.type in ("MESH", "EMPTY", "LIGHT") and o.name.startswith(("peti", "tong", "gulungan", "lentera", "gantungan")):
        o.parent = ship

# ---------- pantai Telukbetung & gunung ----------
HILL = mat("bukit", "#18261d", rough=0.95)
for i in range(14):
    x = -620 + i * 70; sphere("bukit", 1, (x, -420 - (i % 3) * 30, -10), HILL, scale=(70 + (i % 4) * 15, 50, 28 + (i % 5) * 9))
HOUSE = mat_textured("dinding_kampung", "#8d6a48", "#6d4f33", "wood", 2)
ROOF = mat("atap_kampung", "#5a3324", rough=0.9)
import random as _r
rr = _r.Random(4)
for i in range(70):
    x = -600 + i * 13 + rr.uniform(-4, 4); y = -330 - rr.uniform(0, 30); s = rr.uniform(3, 5)
    box("rumah", (s, s * 0.8, s * 0.7), (x, y, 1.5), HOUSE, bevel=0.1)
    box("atap", (s * 1.2, s, 0.5), (x, y, 1.5 + s * 0.45), ROOF, rot=(0, 0, 0), bevel=0.1)
    if rr.random() < 0.55:
        box("jendela_kampung", (0.9, 0.1, 0.8), (x, y + s * 0.41, 1.4), WINDOW, bevel=0.0)
# gunung + kolom abu (jauh)
cone = cyl("gunung", 260, 160, (-1300, -1500, 60), mat("gunung", "#2a221f", rough=0.95), r2=40, seg=48, bevel=0)
cyl("kawah", 45, 4, (-1300, -1500, 141), mat("kawah", "#ff6a1f", emit="#ff5a10", strength=40), seg=32, bevel=0)
# kolom abu kartun: gumpalan padat bertumpuk, bawahnya berpendar oranye, kilat berkedip di dalamnya
kl = bpy.data.lights.new("lampu_kawah", "POINT"); kl.energy = 3.0e6; kl.color = lin("#ff6a20"); kl.shadow_soft_size = 40
try: kl.volume_factor = 0.0
except Exception: pass
link(bpy.data.objects.new("lampu_kawah", kl)).location = (-1300, -1500, 230)
rp = _r.Random(9) if "_r" in dir() else __import__("random").Random(9)
PUFF = mat("abu_gumpal", "#4a423d", rough=1.0)
PUFF_LOW = mat("abu_gumpal_bawah", "#5a4033", rough=1.0, emit="#ff6a2a", strength=0.6)
PUFF_KILAT = bpy.data.materials.new("abu_kilat"); PUFF_KILAT.use_nodes = True
pk = PUFF_KILAT.node_tree.nodes["Principled BSDF"]; pk.inputs["Base Color"].default_value = (*lin("#4a423d"), 1)
pk.inputs["Roughness"].default_value = 1.0; pk.inputs["Emission Color"].default_value = (*lin("#d8c8ff"), 1)
EMIT_ABU = pk.inputs["Emission Strength"]; EMIT_ABU.default_value = 0.0
for i in range(26):
    tz = i / 25; z = 170 + tz * 760
    r = 70 + tz * 150 + rp.uniform(-25, 25)
    x = -1300 + rp.uniform(-1, 1) * (40 + tz * 160); y = -1500 + rp.uniform(-1, 1) * (40 + tz * 160)
    m_ = PUFF_LOW if i < 4 else (PUFF_KILAT if i % 5 == 2 else PUFF)
    sphere("gumpal_abu", r, (x, y, z), m_, scale=(1, 1, 0.8), seg=20)
for k_ in range(10):  # tudung payung di puncak
    ang = k_ / 10 * 6.283; R_ = 330
    sphere("payung_abu", 160 + rp.uniform(-30, 30), (-1300 + R_ * math.cos(ang), -1500 + R_ * math.sin(ang), 900 + rp.uniform(-40, 40)), PUFF, scale=(1, 1, 0.6), seg=20)
for f in list(range(20, END, 37)):
    EMIT_ABU.default_value = 0.0; EMIT_ABU.keyframe_insert("default_value", frame=f - 1)
    EMIT_ABU.default_value = 3.0; EMIT_ABU.keyframe_insert("default_value", frame=f)
    EMIT_ABU.default_value = 0.0; EMIT_ABU.keyframe_insert("default_value", frame=f + 3)

# ---------- hujan lumpur ----------
DROP = mat("lumpur", "#8b847e", rough=0.9)
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=6, v_segments=4, radius=1)
bmesh.ops.scale(bm, vec=(0.22, 0.025, 0.025), verts=bm.verts)
dme = bpy.data.meshes.new("tetes"); bm.to_mesh(dme); bm.free()
drop = link(bpy.data.objects.new("tetes", dme)); drop.data.materials.append(DROP); drop.location = (0, 0, -200)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-4, 0, 28))
em = bpy.context.active_object; em.name = "awan_lumpur"; em.scale = (60, 34, 1)
ps_mod = em.modifiers.new("hujan", "PARTICLE_SYSTEM"); ps = em.particle_systems[0].settings
ps.count = 90000; ps.frame_start = -120; ps.frame_end = END; ps.lifetime = 110
ps.emit_from = "FACE"; ps.normal_factor = -9.0; ps.object_align_factor = (0.6, 0.2, 0)
ps.effector_weights.gravity = 0.25; ps.render_type = "OBJECT"; ps.instance_object = drop
ps.particle_size = 1.0; ps.size_random = 0.6; ps.use_rotations = True; ps.rotation_mode = "VEL"
em.show_instancer_for_render = False
em.particle_systems[0].point_cache.frame_start = -120; em.particle_systems[0].point_cache.frame_end = END
# deck makin kotor
KOTOR.outputs[0].default_value = 0.12; KOTOR.outputs[0].keyframe_insert("default_value", frame=1)
KOTOR.outputs[0].default_value = 0.65; KOTOR.outputs[0].keyframe_insert("default_value", frame=END)

# ---------- tokoh ----------
cap = person("Lindemann", (-9.2, -2.6, DK), rotz=math.radians(-40), skin="#e3b391", shirt="#1f2b45", pants="#1a1f2e",
             hair="#9a9a96", hair_style="side", beard="#a9a6a0", mustache="#a9a6a0", hat="captain", brows="#6d6a66")
crew = person("Juru", (-12.9, -1.5, DK), rotz=math.radians(-125), skin="#8a5a38", shirt="#e8e2d2", pants="#2c3550", hat="peci", hat_color="#161616")
p1 = person("Penumpang1", (-3.2, -0.4, DK), rotz=math.radians(-90), skin="#8f6141", shirt="#e8d7b0", pants="#2a2a2a",
            hair_style="bun", sarong="#8a3b22", height=0.95)
p2 = person("Penumpang2", (-2.4, 0.7, DK), rotz=math.radians(-90), skin="#e0b08c", shirt="#efe9dc", pants="#d9d2c0", hat="straw")
p3 = person("Penumpang3", (-1.6, -0.2, DK), rotz=math.radians(-90), skin="#7d5236", shirt="#5b7a5a", pants="#30302c", height=0.8, hair="#141414")
for P, fr in ((cap, [40, 150, 290, 330]), (crew, [60, 200]), (p1, [120, 230]), (p2, [90, 210]), (p3, [70, 180])):
    blink(P, fr)
# juru mudi menunjuk ke palka
crew["shR"].rotation_euler = (math.radians(-80), 0, math.radians(20)); crew["shR"].keyframe_insert("rotation_euler", frame=CUT["B1"])
for f in range(CUT["B1"], CUT["C1"], 16):
    crew["shR"].rotation_euler = (math.radians(-80 + (8 if (f // 16) % 2 else -8)), 0, math.radians(20)); crew["shR"].keyframe_insert("rotation_euler", frame=f)
# penumpang berjalan ke palka (bergaya: terburu-buru)
walk(p1, CUT["B1"] + 10, CUT["C1"], (-3.2, -0.4, DK), (-10.6, -0.5, DK), step=9)
walk(p2, CUT["B1"] + 20, CUT["C1"] + 10, (-2.4, 0.7, DK), (-10.2, 0.6, DK), step=10)
walk(p3, CUT["B1"] + 4, CUT["C1"] - 6, (-1.6, -0.2, DK), (-10.9, 0.1, DK), step=8)
# kapten menoleh ke gunung lalu menengadah saat petir
nk = cap["neck"]
for f, rz, rx in ((1, 0, 0), (CUT["C2"], 0.0, 0.05), (CUT["C2"] + 30, 0.35, 0.12), (CUT["D"], 0.35, 0.3)):
    nk.rotation_euler = (rx, 0, rz); nk.keyframe_insert("rotation_euler", frame=f)
for P in (cap, crew, p1, p2, p3):
    for f in range(1, END, 30):
        P["body"].scale = (1, 1, 1.0 + 0.012 * math.sin(f)); P["body"].keyframe_insert("scale", frame=f)
for P in (cap, crew, p1, p2, p3):
    P["root"].parent = ship
    P["root"].location.z = DK

# ---------- petir ke tiang utama ----------
def bolt(name, top, bottom, seed):
    rr = _r.Random(seed); pts = [Vector(top)]
    n = 14
    for i in range(1, n):
        t = i / n; p = Vector(top).lerp(Vector(bottom), t)
        p.x += rr.uniform(-1.6, 1.6) * (1 - t * 0.6); p.y += rr.uniform(-1.6, 1.6) * (1 - t * 0.6)
        pts.append(p)
    pts.append(Vector(bottom))
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.16; cu.bevel_resolution = 2
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    ob = link(bpy.data.objects.new(name, cu))
    ob.data.materials.append(mat("petir", "#e8f0ff", emit="#cfe0ff", strength=60))
    return ob
TOP = (MAIN_TOP.x, MAIN_TOP.y, MAIN_TOP.z + 0.2)
for k, f in enumerate(STRIKES):
    b = bolt(f"petir{k}", (TOP[0] + 4 - k * 2.5, TOP[1] - 3 + k * 1.8, 60), TOP, 11 + k)
    b.parent = ship
    for fr, hid in ((1, True), (f, False), (f + 2, True), (f + 3, False), (f + 5, True)):
        b.hide_render = hid; b.keyframe_insert("hide_render", frame=fr)
    for fr, e, ws in ((f - 1, 0.0, 0.55), (f, 14.0, 3.0), (f + 2, 2.0, 0.9), (f + 3, 10.0, 2.4), (f + 7, 0.0, 0.55)):
        flash.energy = e; flash.keyframe_insert("energy", frame=fr)
        WSTR.default_value = ws; WSTR.keyframe_insert("default_value", frame=fr)
# kilat jauh saat close-up kapten (cahaya di wajah)
for f in (CUT["C2"] + 12, CUT["C2"] + 40):
    for fr, e in ((f - 1, 0.6), (f, 3.5), (f + 3, 0.6)):
        glow.energy = e; glow.keyframe_insert("energy", frame=fr)

# ---------- kamera ----------
camA, tA = camera("camA", (50, 15, 2.4), (1.7, -16.5, 6.5), lens=28)
move(camA, [(CUT["A"], (50, 15, 2.4)), (CUT["B1"], (42, 12, 3.0))])
camB1, tB1 = camera("camB1", (-10.5, 2.9, 3.4), (-4.0, -0.5, 2.6), lens=26)
move(camB1, [(CUT["B1"], (-10.8, 3.1, 3.5)), (CUT["B2"], (-9.6, 2.7, 3.1))])
move(tB1, [(CUT["B1"], (-4.0, -0.6, 2.8)), (CUT["B2"], (-5.5, -0.8, 2.6))])
camB2, tB2 = camera("camB2", (-14.6, 1.8, 3.6), (-10.5, -0.2, 2.9), lens=30)
move(camB2, [(CUT["B2"], (-14.8, 2.0, 3.7)), (CUT["C1"], (-14.3, 1.6, 3.5))])
camC1, tC1 = camera("camC1", (-8.2, 0.2, 3.6), (-1300, -1500, 300), lens=26)
move(camC1, [(CUT["C1"], (-8.2, 0.4, 3.5)), (CUT["C2"], (-8.6, -0.4, 3.6))])
camC2, tC2 = camera("camC2", (-10.1, -5.0, 3.45), (-9.2, -2.6, 3.4), lens=40, dof=(None, 2.8))
move(camC2, [(CUT["C2"], (-10.3, -5.3, 3.4)), (CUT["D"], (-9.95, -4.75, 3.45))])
camC2.data.dof.focus_object = cap["head"]
camD, tD = camera("camD", (-4.2, 2.6, 2.6), (-6.0, 0.0, 15.5), lens=20)
move(camD, [(CUT["D"], (-3.9, 2.9, 2.5)), (END, (-4.6, 2.2, 2.9))])
for c in (camA, camB1, camB2, camC1, camC2, camD):
    c.parent = None
for t in (tA, tB1, tB2, tC1, tC2, tD):
    pass
# goyang kamera saat petir
for f in STRIKES:
    for fr, dx in ((f - 1, 0), (f, 0.08), (f + 2, -0.06), (f + 4, 0.03), (f + 7, 0)):
        camD.delta_location = (dx, -dx, dx * 0.5); camD.keyframe_insert("delta_location", frame=fr)
for name, f in CUT.items():
    m = scn.timeline_markers.new(name, frame=f); m.camera = {"A": camA, "B1": camB1, "B2": camB2, "C1": camC1, "C2": camC2, "D": camD}[name]
scn.camera = camA
bloom(strength=0.5, threshold=1.2)

# ---------- render ----------
os.makedirs(OUT, exist_ok=True)
print("membakar partikel…")
override = {"scene": scn}
scn.frame_start = -120
try:
    with bpy.context.temp_override(**override):
        bpy.ops.ptcache.bake_all(bake=True)
except Exception as e:
    print("bake gagal:", e)
scn.frame_start = 1
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "adegan_loudon.blend"))
if "--still" in argv:
    for f in [int(x) for x in opt("--still").split(",")]:
        scn.frame_set(f)
        for mk in sorted(scn.timeline_markers, key=lambda m: m.frame):
            if mk.frame <= f: scn.camera = mk.camera
        scn.render.filepath = os.path.join(OUT, f"still_{f:04d}.png")
        bpy.ops.render.render(write_still=True)
        print("still", f)
if "--anim" in argv:
    scn.render.image_settings.file_format = "PNG"
    scn.render.filepath = os.path.join(OUT, "frames", "f_")
    bpy.ops.render.render(animation=True)
