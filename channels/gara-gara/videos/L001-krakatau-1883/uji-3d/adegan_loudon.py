"""Adegan uji 3D v2: geladak kapal Loudon di Teluk Lampung, Minggu 26 Agustus 1883 (naskah v3 bagian 3, narasi Finn).
blender -b --gpu-backend vulkan -P adegan_loudon.py -- [--still N,N,...] [--shots] [--res 960x540] [--samples 16] [--out DIR] [--anim]

v2 (2026-11-13, masukan pemilik): kamera menurut kaidah layout (shot lebar → sedang → dekat, lensa sesuai ukuran shot,
garis 180°, latar depan, kamera bergerak sesudah tokoh), tokoh rig v2 ekspresif (tools/b3d/tokoh.py), waktu dari
timing-bagian3.json (narasi Finn + 0,5 dtk di depan). Gunung di SELATAN (+Y), Telukbetung di UTARA (−Y).
"""
import sys, math, os, json
_ROOT = os.environ.get("STUDIO_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))  # jalan juga di Colab (STUDIO_ROOT)
import bpy
from mathutils import Vector
from kit import *
from tokoh import *

HERE = os.path.dirname(os.path.abspath(__file__)) if "__file__" in dir() else "/home/ahmad-mafaza-afnani/Documents/claude-editor/channels/gara-gara/videos/L001-krakatau-1883/uji-3d"
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/loudon-v2"))  # /tmp = RAM 7 GB: jangan render frame ke sana
RES = tuple(int(x) for x in opt("--res", "1920x1080").split("x"))
FPS = 24
LEAD = 0.5                                     # detik hening sebelum narasi
F = lambda sec: int(round(sec * FPS)) + 1      # detik video → frame
TM = json.load(open(os.path.join(HERE, "timing-bagian3.json")))
WORDS = TM["kata"]
def W(kata, n=1, akhir=False):
    """Waktu video (detik) kata ke-n yang diawali `kata` di narasi."""
    hit = [w for w in WORDS if w["kata"].strip(".,…").lower() == kata.lower()]
    w = hit[n - 1]; return (w["selesai"] if akhir else w["mulai"]) + LEAD
DUR = TM["durasi"] + LEAD + 1.5
END = F(DUR) - 1
SHOTS = [("S1", 0.0), ("S2", W("Betung", akhir=True) + 0.25), ("S3", W("Abu") - 0.3), ("S4", W("Hujan") - 0.3),
         ("S5", W("Dalam") - 0.2), ("S6", W("Dan") - 0.1), ("S7", W("Sekali") - 0.2), ("S8", W("Sampai") - 0.15),
         ("S9", W("Malam", 2) - 0.3), ("S10", W("Padahal") - 0.25)]
CUT = {k: F(t) for k, t in SHOTS}
simpan_shots(OUT, SHOTS, DUR, FPS)                  # shots.json untuk QA (tools/b3d/lembar_qa.py --shots)
STRIKE_T = [W("kena"), W("lagi"), W("Sampai") + 0.1, W("enam"), W("tujuh", 2), W("kali", 2), W("kali", 2, akhir=True) + 0.15]
STRIKES = [F(t) for t in STRIKE_T]
JAUH_T = [W("selatan") + 0.4, W("naik") + 0.2, W("Gunung"), W("menyambar"), W("itu") + 0.3, W("Sunda"), W("semua"), W("baru")]

reset()
scn = setup_render(RES, FPS, samples=int(opt("--samples", 48)), frames=(1, END))
scn.view_settings.exposure = 0.75

# ===== kapal, laut, langit (sama dengan v1) =====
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
DECK, KOTOR = mat_dirt_mix(WOOD_DECK, "#6a6058", "deck_kotor")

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
glow = bpy.data.lights.new("cahaya_gunung", "SUN"); glow.energy = 1.4; glow.color = lin("#ff8a4a")
go = link(bpy.data.objects.new("cahaya_gunung", glow)); go.rotation_mode = "QUATERNION"; go.rotation_quaternion = Vector((0.15, -0.95, -0.3)).to_track_quat("-Z", "Y")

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
box("laut_jauh", (9000, 9000, 0.1), (0, 0, -0.75), mat("laut_jauh", "#0c222b", rough=0.45, spec=0.3), bevel=0)  # sampai cakrawala, agar pulau & gunung tidak melayang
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
for x, sy in ((0.8, -1.4), (0.8, 1.4), (-12.6, -3.0)):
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
for i, (x, y, rz) in enumerate([(-4.2, -2.4, 0.2), (-4.9, -2.6, 0.9), (-3.0, 2.75, 0.4), (-2.2, 3.0, 0.0), (-15.5, -2.0, 0.3)]):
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
for i, (x, y, z) in enumerate([(-6.0, 0.35, 4.3), (-14.2, -1.7, 3.6), (-2.0, -2.9, 3.4), (1.6, 0.9, 3.9), (-15.0, -3.0, 3.4), (12.0, -2.0, 3.4)]):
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

# ===== v2 =====
# garis tepi kartun untuk kapal & muatan (tokoh sudah punya sendiri)
OUTL = ("lambung", "rumah_geladak", "atap_rumah", "anjungan", "atap_anjungan", "cerobong", "cincin_cerobong", "bibir_cerobong",
        "vent", "tiang_utama", "tiang_depan", "palka", "tutup_palka", "sekoci", "kanvas_sekoci", "peti", "tong", "gulungan",
        "jangkar_derek", "tiang_pagar", "papan_pagar", "pintu")
outline_objek([o for o in bpy.data.objects if o.type == "MESH" and o.name.split(".")[0].startswith(OUTL) and not o.name.startswith("vent_dalam")], 0.028)

# ---------- pantai Telukbetung (utara, −Y) ----------
import random as _r
HILL = mat("bukit", "#1d2c22", rough=0.95)
for i in range(14):
    x = -620 + i * 70; sphere("bukit", 1, (x, -420 - (i % 3) * 30, -10), HILL, scale=(70 + (i % 4) * 15, 50, 28 + (i % 5) * 9))
HOUSE = mat_textured("dinding_kampung", "#8d6a48", "#6d4f33", "wood", 2)
ROOF = mat("atap_kampung", "#5a3324", rough=0.9)
rr = _r.Random(4)
for i in range(70):
    x = -600 + i * 13 + rr.uniform(-4, 4); y = -330 - rr.uniform(0, 30); s = rr.uniform(3, 5)
    box("rumah", (s, s * 0.8, s * 0.7), (x, y, 1.5), HOUSE, bevel=0.1)
    box("atap", (s * 1.2, s, 0.5), (x, y, 1.5 + s * 0.45), ROOF, bevel=0.1)
    if rr.random() < 0.6:
        box("jendela_kampung", (0.9, 0.1, 0.8), (x, y + s * 0.41, 1.4), WINDOW, bevel=0.0)
# pulau-pulau di cakrawala selatan (kedalaman untuk shot ke arah gunung)
ISLE = mat("pulau_jauh", "#2b2a33", rough=1.0)
for i, (x, y, sx, sz) in enumerate([(-900, 1250, 160, 45), (420, 1350, 210, 38), (900, 1600, 140, 60), (-1500, 1900, 220, 70)]):
    sphere("pulau", 1, (x, y, -8), ISLE, scale=(sx, sx * 0.6, sz))

# ---------- Krakatau di selatan (+Y) + kolom abu kartun ----------
VX, VY = -300.0, 1700.0
cyl("gunung", 260, 160, (VX, VY, 60), mat("gunung", "#2a221f", rough=0.95), r2=40, seg=48, bevel=0)
KAWAH = mat("kawah", "#ff6a1f", emit="#ff5a10", strength=40)
cyl("kawah", 45, 4, (VX, VY, 141), KAWAH, seg=32, bevel=0)
KAWAH_E = KAWAH.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
kl = bpy.data.lights.new("lampu_kawah", "POINT"); kl.energy = 3.0e6; kl.color = lin("#ff6a20"); kl.shadow_soft_size = 40
try: kl.volume_factor = 0.0
except Exception: pass
link(bpy.data.objects.new("lampu_kawah", kl)).location = (VX, VY, 230)
rp = _r.Random(9)
PUFF = mat("abu_gumpal", "#4a423d", rough=1.0)
PUFF_LOW = mat("abu_gumpal_bawah", "#5a4033", rough=1.0, emit="#ff6a2a", strength=0.6)
PUFF_KILAT = bpy.data.materials.new("abu_kilat"); PUFF_KILAT.use_nodes = True
pk = PUFF_KILAT.node_tree.nodes["Principled BSDF"]; pk.inputs["Base Color"].default_value = (*lin("#4a423d"), 1)
pk.inputs["Roughness"].default_value = 1.0; pk.inputs["Emission Color"].default_value = (*lin("#d8c8ff"), 1)
EMIT_ABU = pk.inputs["Emission Strength"]; EMIT_ABU.default_value = 0.0
PUFFS = []
for i in range(30):
    tz = i / 29; z = 170 + tz * 780
    r = 70 + tz * 150 + rp.uniform(-25, 25)
    x = VX + rp.uniform(-1, 1) * (40 + tz * 160); y = VY + rp.uniform(-1, 1) * (40 + tz * 160)
    m_ = PUFF_LOW if i < 4 else (PUFF_KILAT if i % 4 == 2 else PUFF)
    PUFFS.append(sphere("gumpal_abu", r, (x, y, z), m_, scale=(1, 1, 0.8), seg=20))
for k_ in range(11):
    ang = k_ / 11 * 6.283; R_ = 340
    PUFFS.append(sphere("payung_abu", 160 + rp.uniform(-30, 30), (VX + R_ * math.cos(ang), VY + R_ * math.sin(ang), 920 + rp.uniform(-40, 40)), PUFF, scale=(1, 1, 0.6), seg=20))
outline_objek(PUFFS + [bpy.data.objects["gunung"]], 3.0)
# kolom abu bergolak pelan (tidak diam)
for i, o in enumerate(PUFFS):
    o.keyframe_insert("location", frame=1)
    for fc in o.animation_data.action.fcurves:
        md = fc.modifiers.new("NOISE"); md.scale = 90; md.strength = 14; md.phase = i * 7.3
# kilat di dalam awan abu (jauh)
for t in JAUH_T:
    f = F(t)
    for fr, v in ((f - 1, 0.0), (f, 3.5), (f + 2, 0.4), (f + 3, 2.5), (f + 6, 0.0)):
        EMIT_ABU.default_value = v; EMIT_ABU.keyframe_insert("default_value", frame=fr)
# kawah makin terang di akhir ("baru pemanasan")
for fr, v in ((1, 40), (CUT["S10"], 40), (END - 10, 140)):
    KAWAH_E.default_value = v; KAWAH_E.keyframe_insert("default_value", frame=fr)
    kl.energy = 3.0e6 * v / 40; kl.keyframe_insert("energy", frame=fr)

# ---------- hujan lumpur: mulai tepat sebelum kata "Hujan" ----------
DROP = mat("lumpur", "#8b847e", rough=0.9)
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=6, v_segments=4, radius=1)
bmesh.ops.scale(bm, vec=(0.22, 0.025, 0.025), verts=bm.verts)
dme = bpy.data.meshes.new("tetes"); bm.to_mesh(dme); bm.free()
drop = link(bpy.data.objects.new("tetes", dme)); drop.data.materials.append(DROP); drop.location = (0, 0, -200)
bpy.ops.mesh.primitive_plane_add(size=1, location=(-4, 0, 26))
em = bpy.context.active_object; em.name = "awan_lumpur"; em.scale = (60, 34, 1)
em.modifiers.new("hujan", "PARTICLE_SYSTEM"); ps = em.particle_systems[0].settings
RAIN0 = F(W("Hujan") - 2.6)
ps.count = 80000; ps.frame_start = RAIN0; ps.frame_end = END; ps.lifetime = 110
ps.emit_from = "FACE"; ps.normal_factor = -9.0; ps.object_align_factor = (0.6, 0.2, 0)
ps.effector_weights.gravity = 0.25; ps.render_type = "OBJECT"; ps.instance_object = drop
ps.particle_size = 1.0; ps.size_random = 0.6; ps.use_rotations = True; ps.rotation_mode = "VEL"
em.show_instancer_for_render = False
em.particle_systems[0].point_cache.frame_start = 1; em.particle_systems[0].point_cache.frame_end = END
for fr, v in ((1, 0.0), (F(W("Hujan")), 0.0), (F(W("Lumpur")), 0.18), (F(W("Dalam")), 0.25), (F(W("sejengkal", akhir=True)), 1.0)):
    KOTOR.outputs[0].default_value = v; KOTOR.outputs[0].keyframe_insert("default_value", frame=fr)

# ---------- jangkar dibuang (kata "jangkar") ----------
IRON_D = mat("besi_gelap", "#222326", rough=0.5, metal=0.5)
cat = empty("katrol_jangkar", (18.3, 2.75, 2.6), ship)
anc = empty("jangkar", (0, 0, -0.1), cat)
cyl("jangkar_batang", 0.08, 1.2, (0, 0, -0.6), IRON_D, parent=anc)
torus("jangkar_lengan", 0.42, 0.07, (0, 0, -1.15), IRON_D, rot=(math.pi / 2, 0, 0), parent=anc)
box("jangkar_palang", (0.9, 0.12, 0.12), (0, 0, -0.08), IRON_D, parent=anc)
chain = empty("rantai_skala", (0, 0, 0), cat)
cyl("rantai_jangkar", 0.045, 1.0, (0, 0, -0.5), IRON_D, parent=chain, bevel=0)
fa = F(W("jangkar")); fb = fa + 12
for fr, z in ((1, -0.1), (fa, -0.1), (fb, -6.5)):
    anc.location.z = z; anc.keyframe_insert("location", index=2, frame=fr)
    chain.scale.z = max(0.1, -z); chain.keyframe_insert("scale", index=2, frame=fr)
for fc in (anc.animation_data.action.fcurves[0], chain.animation_data.action.fcurves[0]):
    for k in fc.keyframe_points: k.interpolation = "QUAD"; k.easing = "EASE_IN"
SPRAY = mat("cipratan", "#e8f1f4", rough=0.3)
fs = fa + 9
for i in range(14):
    a = i / 14 * 6.283; sp_ = sphere("cipratan", 0.18, (18.3, 2.75, -0.05), SPRAY, parent=ship)
    for fr, sc, dz, dr in ((fs - 1, 0.0, 0, 0), (fs, 0.6, 0.0, 0.1), (fs + 5, 1.0, 0.9, 0.7), (fs + 12, 0.0, 0.2, 1.1)):
        sp_.scale = (sc,) * 3; sp_.location = (18.3 + dr * math.cos(a), 2.75 + dr * math.sin(a), -0.05 + dz * (0.6 + 0.4 * math.sin(i)))
        sp_.keyframe_insert("scale", frame=fr); sp_.keyframe_insert("location", frame=fr)

# ---------- cahaya isi untuk wajah (pantulan lentera) ----------
fl = bpy.data.lights.new("isi_wajah", "AREA"); fl.energy = 260; fl.size = 5; fl.color = lin("#ffc590")
flo = link(bpy.data.objects.new("isi_wajah", fl)); flo.location = (-8.6, 1.2, 7.2); flo.parent = ship

# ---------- tokoh ----------
DKZ = DK
def T(nama, x, y, rz, **k):
    P = tokoh(nama, (x, y, DKZ), rotz=rz, **k); P["root"].parent = ship; return P
cap = T("Lindemann", -8.0, 2.75, math.pi / 2, kulit="#e2b08c", baju="#1f2b45", celana="#1a1f2e", rambut="#9a9a96", gaya_rambut="side",
        jenggot="#b3b0aa", kumis="#b3b0aa", topi="captain", alis="#77736e", seed=11)
crew = T("Juru", -6.7, 2.45, -math.pi / 2, kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="peci", warna_topi="#161616", seed=12)
ibu = T("Ibu", -9.7, 1.5, math.pi, kulit="#8f6141", baju="#e8d7b0", celana="#2a2a2a", gaya_rambut="bun", sarung="#8a3b22", pipi="#c9705a", tinggi=0.96, seed=13)
anak = T("Anak", -10.25, 0.95, math.pi * 0.95, kulit="#86583a", baju="#5b7a5a", celana="#30302c", tinggi=0.72, pipi="#c06a52", seed=14)
pria = T("Pria", -10.9, 2.35, math.pi * 1.05, kulit="#e0b08c", baju="#efe9dc", celana="#d9d2c0", topi="straw", seed=15)
juru2 = T("Juru2", -13.3, 2.3, math.pi * 0.92, kulit="#7a4e30", baju="#c9c2ae", celana="#3a3a40", topi="peci", warna_topi="#3a2a1a", seed=16)
ALL = (cap, crew, ibu, anak, pria, juru2)
for P in ALL:
    hidup(P, 1, END); kedip_acak(P, 1, END, rata=62)
s = lambda t: F(t)

# S1 (0–4.5): rutinitas — kapten memberi aba-aba, juru menggulung tali, ibu-anak mengobrol, pria bersandar di pagar
pose(cap, 1, dur=1, overshoot=0, shL=(0.05, 0.08, 0), shR=(-0.35, 0.1, 0), elR=1.3)
for t in (0.9, 2.4):
    pose(cap, s(t), dur=7, shR=(-0.9, 0.35, -0.2), elR=0.7)
    pose(cap, s(t) + 14, dur=8, shR=(-0.35, 0.1, 0), elR=1.3)
ekspresi(cap, 1, "fokus", dur=1)
for t in (0.2, 1.3, 2.4, 3.5):  # menggulung tali: tangan berputar
    pose(crew, s(t), dur=6, overshoot=0, shL=(-0.9, 0.1, 0), elL=1.2, shR=(-0.5, 0.15, 0), elR=1.6, spine=(0.3, 0, 0), neck=(0.25, 0, 0))
    pose(crew, s(t) + 12, dur=6, overshoot=0, shL=(-0.5, 0.15, 0), elL=1.6, shR=(-0.9, 0.1, 0), elR=1.2)
ekspresi(crew, 1, "netral", dur=1)
lihat(ibu, s(0.3), yaw=-0.55, pitch=0.35, dur=8); ekspresi(ibu, 1, "senyum", dur=1)
pose(ibu, s(0.4), dur=8, shL=(-0.35, 0.25, 0), elL=0.6)
lihat(anak, s(0.8), yaw=0.4, pitch=-0.35, dur=8); ekspresi(anak, 1, "senyum", dur=1)
pose(anak, s(0.9), dur=8, shR=(-0.45, 0.3, 0), elR=0.4)
pose(pria, 1, dur=1, overshoot=0, spine=(0.18, 0, 0), shL=(-0.6, 0.15, 0), elL=1.3, shR=(-0.6, 0.15, 0), elR=1.3)
ekspresi(pria, 1, "netral", dur=1)
pose(juru2, 1, dur=1, overshoot=0, spine=(0.35, 0, 0), shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0), elL=0.6, elR=0.6, knL=0.3, knR=0.3, tinggi=-0.04)

# S2 "Tapi langit di arah selatan… sudah tidak normal." — semua menoleh ke selatan, satu per satu (tidak serempak)
t0 = W("langit")
lihat(cap, s(t0 - 0.35), yaw=0.9, pitch=-0.1, dur=9); putar(cap, s(t0 - 0.05), math.pi, dur=12)
pose(cap, s(t0), dur=8, shR=(0.0, 0.08, 0), elR=0.2, shL=(0.0, 0.08, 0))
ekspresi(cap, s(t0), "khawatir", dur=8); ekspresi(cap, s(W("normal")), "terpana", dur=10)
lihat(cap, s(W("normal")) - 4, yaw=0.0, pitch=-0.35, dur=12)
lihat(crew, s(t0 + 0.3), yaw=-0.8, pitch=-0.2, dur=10); putar(crew, s(t0 + 0.45), math.pi * 0.98, dur=12)
pose(crew, s(t0 + 0.3), dur=8, spine=(0, 0, 0), neck=(0, 0, 0), shL=(0, 0.1, 0), shR=(0, 0.1, 0), elL=0.3, elR=0.3)
ekspresi(crew, s(t0 + 0.5), "takut", dur=8)
lihat(ibu, s(t0 + 0.6), yaw=0.0, pitch=-0.3, dur=10); ekspresi(ibu, s(t0 + 0.7), "khawatir", dur=8)
pose(ibu, s(t0 + 0.8), dur=10, shL=(-0.2, 0.35, 0), elL=0.9)
lihat(anak, s(t0 + 1.0), yaw=0.0, pitch=-0.45, dur=10); ekspresi(anak, s(t0 + 1.1), "terpana", dur=8)
pose(pria, s(t0 + 0.2), dur=10, spine=(-0.05, 0, 0), shL=(0, 0.1, 0), shR=(0, 0.1, 0), elL=0.2, elR=0.2)
lihat(pria, s(t0 + 0.2), yaw=0.1, pitch=-0.3, dur=10); ekspresi(pria, s(t0 + 0.4), "kaget", dur=7)
pose(juru2, s(t0 + 0.9), dur=10, spine=(0, 0, 0), shL=(0, 0.1, 0), shR=(0, 0.1, 0), elL=0.2, elR=0.2, knL=0, knR=0, tinggi=0)
lihat(juru2, s(t0 + 1.1), yaw=0.6, pitch=-0.3, dur=10); ekspresi(juru2, s(t0 + 1.2), "khawatir", dur=8)

# S3 "Abu … dua puluh tujuh kilometer. Tiga kali tinggi Gunung Everest." — pria menunjuk kolom abu, mata ikut naik
ta = W("naik")
pose(pria, s(ta - 0.2), dur=9, shR=(-2.3, 0.15, 0), elR=0.15)
ekspresi(pria, s(ta), "terpana", dur=8)
lihat(cap, s(W("Tiga")), yaw=0.0, pitch=-0.55, dur=14); lihat(anak, s(W("Tiga")) + 6, yaw=0.0, pitch=-0.6, dur=14)
pose(anak, s(ta), dur=10, shL=(-0.6, 0.1, 0.4), elL=0.5)          # anak memegang sarung ibu
pose(pria, s(W("Everest", akhir=True)), dur=10, shR=(-0.2, 0.1, 0), elR=0.4)

# S4 "Hujan mulai turun. Tapi bukan air. Lumpur." — ibu menadahkan tangan, lumpur di telapak, jijik
th = W("Hujan")
lihat(ibu, s(th + 0.1), yaw=0.0, pitch=-0.55, dur=9); ekspresi(ibu, s(th + 0.1), "fokus", dur=8)
pose(ibu, s(th + 0.5), dur=10, shR=(-1.05, 0.2, 0.0), elR=0.85, handR=(0.0, 0.0, 0.0))
lihat(ibu, s(W("bukan")), yaw=0.15, pitch=0.5, dur=10)
blob = sphere("lumpur_telapak", 0.07, (0, -0.06, -0.06), mat("lumpur_tangan", "#6e655d", rough=0.9), scale=(1, 0.5, 0.8), parent=ibu["handR"])
for fr, sc in ((1, 0.0), (s(th + 0.9), 0.0), (s(W("Lumpur")), 1.0)):
    blob.scale = (sc, sc * 0.5, sc * 0.8); blob.keyframe_insert("scale", frame=fr)
ekspresi(ibu, s(W("Lumpur")) - 2, "jijik", dur=5, mu={"meringis": 0.8})
for k, t in enumerate((0.25, 0.4, 0.55, 0.7)):  # mengibas tangan
    pose(ibu, s(W("Lumpur") + t), dur=3, overshoot=0, handR=(0.0, 0.5 if k % 2 else -0.5, 0.0))
lihat(anak, s(th + 0.6), yaw=-0.4, pitch=-0.2, dur=10); ekspresi(anak, s(th + 0.6), "takut", dur=8)
lihat(cap, s(th + 0.3), yaw=0.0, pitch=-0.7, dur=10); ekspresi(cap, s(th + 0.4), "tegang", dur=8)
pose(pria, s(th + 0.4), dur=8, shR=(-2.6, 0.25, 0), elR=1.6)      # pria memegangi topinya
ekspresi(pria, s(th + 0.5), "meringis", dur=6); ekspresi(pria, s(th + 1.5), "jijik", dur=8)

# S5 "Dalam sepuluh menit, geladak … tertutup lumpur hampir sejengkal." — kapten berteriak & memberi isyarat, penumpang berlindung
td = W("Dalam")
ekspresi(cap, s(td), "tegang", dur=6, mu={"buka": 0.9})
lihat(cap, s(td), yaw=0.9, pitch=0.0, dur=8)
for k in range(3):
    pose(cap, s(td + 0.2 + k * 0.9), dur=6, shL=(-0.4, 1.3, 0), elL=0.25)
    pose(cap, s(td + 0.65 + k * 0.9), dur=6, shL=(-0.9, 0.8, 0), elL=0.9)
ekspresi(cap, s(td + 2.9), "tegang", dur=8)
pose(ibu, s(td - 0.1), dur=8, shR=(-2.5, 0.35, 0), elR=1.9, shL=(-2.5, 0.35, 0), elL=1.9, handR=(0, 0, 0))
ekspresi(ibu, s(td), "takut", dur=6)
jalan(ibu, s(td + 0.4), s(td + 4.0), (-9.7, 1.5, DKZ), (-4.6, 0.55, DKZ), langkah=8, lengan=False, rotz=math.pi / 2 + 0.15)
pose(anak, s(td), dur=8, shR=(-2.5, 0.35, 0), elR=1.9, shL=(-2.5, 0.35, 0), elL=1.9)
jalan(anak, s(td + 0.5), s(td + 4.0), (-10.25, 0.95, DKZ), (-5.3, 0.1, DKZ), langkah=6, lengan=False, rotz=math.pi / 2 + 0.2)
jalan(pria, s(td + 0.7), s(td + 4.2), (-10.9, 2.35, DKZ), (-5.4, 1.5, DKZ), langkah=8, lengan=False, rotz=math.pi / 2 + 0.1)
pose(crew, s(td + 0.3), dur=8, shR=(-2.4, 0.4, 0), elR=1.7, spine=(0.2, 0, 0))
lihat(crew, s(td + 0.3), yaw=0.5, pitch=-0.4, dur=10); ekspresi(crew, s(td + 0.3), "meringis", dur=6)
pose(juru2, s(td + 0.4), dur=8, shL=(-2.4, 0.4, 0), elL=1.8, spine=(0.25, 0, 0))
ekspresi(juru2, s(td + 0.5), "tegang", dur=6)

# S6–S8 petir: semua kaget di setiap sambaran; kapten menatap tiang
lihat(cap, s(W("Dan")), yaw=-0.5, pitch=-0.75, dur=10); ekspresi(cap, s(W("petir")), "fokus", dur=6)
pose(cap, s(W("Dan")), dur=8, shL=(0, 0.1, 0), elL=0.2)
for k, f in enumerate(STRIKES[:3]):   # sambaran 3–7 beruntun: satu refleks panjang, bukan tujuh yang bertumpuk
    for P in ALL:
        kaget(P, f + (0 if P is cap else 1 + len(P["name"]) % 3), tutup_kepala=P is not cap, pulih=42 if k == 2 else 16)
ekspresi(cap, STRIKES[1] + 20, "tegang", dur=6)
lihat(cap, STRIKES[2] + 46, yaw=-0.35, pitch=-0.8, dur=10)

# ---------- petir ke tiang utama ----------
def bolt(name, top, bottom, seed):
    rr2 = _r.Random(seed); pts = [Vector(top)]
    n = 14
    for i in range(1, n):
        t = i / n; p = Vector(top).lerp(Vector(bottom), t)
        p.x += rr2.uniform(-1.6, 1.6) * (1 - t * 0.6); p.y += rr2.uniform(-1.6, 1.6) * (1 - t * 0.6)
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
    b = bolt(f"petir{k}", (TOP[0] + 4 - (k % 4) * 2.5, TOP[1] + 3 - (k % 3) * 2.2, 60), TOP, 11 + k)
    b.parent = ship
    for fr, hid in ((1, True), (f, False), (f + 2, True), (f + 3, False), (f + 5, True)):
        b.hide_render = hid; b.keyframe_insert("hide_render", frame=fr)
    for fr, e, ws in ((f - 1, 0.0, 1.1), (f, 14.0, 3.0), (f + 2, 2.0, 1.3), (f + 3, 10.0, 2.4), (f + 7, 0.0, 1.1)):
        flash.energy = e; flash.keyframe_insert("energy", frame=fr)
        WSTR.default_value = ws; WSTR.keyframe_insert("default_value", frame=fr)
    # percikan api di pucuk tiang
    spk = sphere(f"percik{k}", 0.35, TOP, mat("percik", "#fff3c4", emit="#ffe08a", strength=80), parent=ship)
    for fr, sc in ((f - 1, 0.0), (f, 1.4), (f + 4, 0.5), (f + 8, 0.0)):
        spk.scale = (sc,) * 3; spk.keyframe_insert("scale", frame=fr)
# kilat jauh menerangi wajah dari selatan
for t in JAUH_T:
    f = F(t)
    for fr, e in ((f - 1, 1.4), (f, 4.0), (f + 3, 1.4)):
        glow.energy = e; glow.keyframe_insert("energy", frame=fr)

# ---------- kamera (rig: badan kamera menjejak target, kamera anak untuk roll & getar tangan) ----------
def kamera(name, loc, target, lens, roll=0.0, parent=None, target_parent=None, dof=None, goyang=0.004):
    rig = empty(name + "_rig", loc, parent)
    tg = empty(name + "_tgt", target, target_parent)
    c = rig.constraints.new("TRACK_TO"); c.target = tg; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 6000; cd.sensor_width = 36
    cam = link(bpy.data.objects.new(name, cd)); cam.parent = rig; cam.rotation_euler = (0, 0, roll)
    if dof:
        cd.dof.use_dof = True; cd.dof.focus_object = dof[0]; cd.dof.aperture_fstop = dof[1]
    if goyang:
        cam.keyframe_insert("rotation_euler", frame=1)
        for fc in cam.animation_data.action.fcurves:
            if fc.array_index < 2:
                md = fc.modifiers.new("NOISE"); md.scale = 40; md.strength = goyang; md.phase = len(name) * 3.1 + fc.array_index * 17
    return cam, rig, tg

def jalan_kamera(ob, keys):
    for f, p in keys:
        ob.location = p; ob.keyframe_insert("location", frame=f)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "location":
            for k in fc.keyframe_points: k.interpolation = "BEZIER"; k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"

C = {}
# S1 establishing: 3/4 depan kapal dari permukaan laut, Telukbetung di belakang, dorong pelan + turun
C["S1"], r, t = kamera("S1", (31, 34, 3.2), (1, 0, 5.5), 30)
jalan_kamera(r, [(CUT["S1"], (31, 34, 3.2)), (CUT["S2"], (26, 28.5, 2.7))])
jalan_kamera(t, [(CUT["S1"], (2, 0, 5.5)), (CUT["S2"], (4, 0, 4.8))])
# S2 reaksi: dari arah gunung (di luar pagar, sedikit di atas laut) ke wajah-wajah; pagar jadi latar depan
C["S2"], r, t = kamera("S2", (-9.3, 7.9, 4.15), (-9.1, 1.9, 3.2), 36, parent=ship, target_parent=ship, dof=(cap["head"], 4.0))
jalan_kamera(r, [(CUT["S2"] + 10, (-9.3, 7.9, 4.15)), (CUT["S3"], (-9.2, 7.2, 4.05))])
# S3 kebalikan: di belakang kelompok, rendah, menatap kolom abu; tilt naik mengikuti abu
C["S3"], r, t = kamera("S3", (-11.6, -2.4, 2.8), (VX, VY, 330), 22, parent=ship, goyang=0.003)
jalan_kamera(t, [(CUT["S3"] + 8, (VX, VY, 330)), (CUT["S4"], (VX, VY, 640))])
# S4 MCU ibu: lensa 55, DOF, dari depan-samping
C["S4"], r, t = kamera("S4", (-9.55, 3.75, 3.4), (-9.75, 1.3, 3.12), 38, parent=ship, target_parent=ship, dof=(ibu["head"], 2.8))
jalan_kamera(r, [(CUT["S4"], (-9.55, 3.7, 3.35)), (CUT["S5"], (-9.6, 3.45, 3.3))])
# S5 sudut tinggi: geladak memutih lumpur, orang berlindung; crane turun pelan
C["S5"], r, t = kamera("S5", (-1.5, -8.5, 12.5), (-7.6, 1.2, 2.3), 26, parent=ship, target_parent=ship)
jalan_kamera(r, [(CUT["S5"], (-1.5, -8.5, 12.5)), (CUT["S6"], (-2.5, -7.6, 10.0))])
# S6 sudut rendah ke tiang utama, kelompok di kiri bawah, Dutch 5°
C["S6"], r, t = kamera("S6", (-1.3, 0.2, 2.3), (-6.0, 0.5, 7.2), 14, roll=math.radians(5), parent=ship, target_parent=ship)
jalan_kamera(t, [(CUT["S6"], (-6.0, 0.4, 6.6)), (CUT["S7"], (-6.0, 0.4, 7.8))])
# S7 MCU kapten disinari kilat, sedikit dari bawah (lensa 60)
C["S7"], r, t = kamera("S7", (-8.6, 5.8, 3.35), (-8.0, 2.75, 3.3), 50, parent=ship, target_parent=ship, dof=(cap["head"], 2.8))
jalan_kamera(r, [(CUT["S7"], (-8.6, 5.8, 3.35)), (CUT["S8"], (-8.55, 5.45, 3.35))])
# S8 luar kapal dari laut, 3/4 belakang rendah: petir beruntun
C["S8"], r, t = kamera("S8", (-46, 26, 1.4), (-5, 0, 8.5), 28)
jalan_kamera(r, [(CUT["S8"], (-46, 26, 1.4)), (CUT["S9"], (-42, 23.5, 1.6))])
# S9 sangat lebar: teluk, kota di kiri, kapal kecil di tengah, gunung & abu di kanan; mundur & naik
C["S9"], r, t = kamera("S9", (250, -150, 45), (-58, 244, 115), 24, goyang=0.0015)
jalan_kamera(r, [(CUT["S9"], (250, -150, 45)), (CUT["S10"], (290, -180, 55))])
# S10 dorong ke kawah dengan lensa panjang dari permukaan laut ("baru pemanasan")
C["S10"], r, t = kamera("S10", (-12, 30, 2.2), (VX, VY, 260), 50, goyang=0.002)
cd10 = C["S10"].data
for fr, ln in ((CUT["S10"], 45), (END, 75)):
    cd10.lens = ln; cd10.keyframe_insert("lens", frame=fr)
jalan_kamera(t, [(CUT["S10"], (VX, VY, 300)), (END, (VX, VY, 190))])
# getar kamera saat sambaran (kamera di geladak)
for f in STRIKES:
    for cam in (C["S6"], C["S7"], C["S8"]):
        for fr, dx in ((f - 1, 0), (f, 0.06), (f + 2, -0.045), (f + 4, 0.02), (f + 7, 0)):
            cam.delta_location = (dx, -dx, dx * 0.5); cam.keyframe_insert("delta_location", frame=fr)
for name, f in CUT.items():
    m = scn.timeline_markers.new(name, frame=f); m.camera = C[name]
scn.camera = C["S1"]
bloom(strength=0.5, threshold=1.2)

# ---------- render ----------
os.makedirs(OUT, exist_ok=True)
print("membakar partikel…")
try:
    with bpy.context.temp_override(scene=scn):
        bpy.ops.ptcache.bake_all(bake=True)
except Exception as e:
    print("bake gagal:", e)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "adegan_loudon.blend"))
print("CUT", {k: v for k, v in CUT.items()}, "STRIKES", STRIKES, "END", END)
stills = [int(x) for x in opt("--still", "").split(",") if x]
if "--shots" in argv:  # satu frame di tengah tiap shot + frame kunci
    ks = sorted(CUT.values()) + [END]
    stills += [(a + b) // 2 for a, b in zip(ks, ks[1:])]
for f in stills:
    scn.frame_set(f)
    for mk in sorted(scn.timeline_markers, key=lambda m: m.frame):
        if mk.frame <= f: scn.camera = mk.camera
    scn.render.filepath = os.path.join(OUT, f"still_{f:04d}.png")
    bpy.ops.render.render(write_still=True)
    print("still", f)
if "--anim" in argv:
    if "--range" in argv:  # render ulang sebagian: --range 461,923
        a_, b_ = (int(x) for x in opt("--range").split(",")); scn.frame_start, scn.frame_end = a_, b_
    scn.render.image_settings.file_format = "PNG"
    scn.render.filepath = os.path.join(OUT, "frames", "f_")
    bpy.ops.render.render(animation=True)
