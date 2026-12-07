"""Uji rig v3 (kulit mulus) vs v2 (bagian kaku) — gerak SAMA persis, dirender terpisah lalu disandingkan.

blender -b -P adegan.py -- --rig v2|v3 [--f 60] [--anim] [--res 720x1280] [--samples 64] [--out DIR]
"""
import sys, os, math
_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))
import bpy
from mathutils import Vector
from kit import *
from tokoh import *

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
RIG = opt("--rig", "v3"); RES = tuple(int(x) for x in opt("--res", "720x1280").split("x"))
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/uji-rig-v3", RIG))
END = 180

reset()
setup_render(res=RES, samples=int(opt("--samples", 64)), frames=(1, END))
bloom(0.3)
# ---- set: ruang kantor kecil, sore
lantai = box("lantai", (8, 8, 0.1), (0, 0, -0.05), mat_textured("lantai_kayu", "#8a5a3a", "#6b4128", "wood", 3), bevel=0)
box("dinding", (8, 0.2, 4), (0, 1.6, 2), mat("dinding", "#d9c7a6", rough=0.9), bevel=0)
box("dinding_kiri", (0.2, 8, 4), (-2.6, 0, 2), mat("dinding2", "#cdb995", rough=0.9), bevel=0)
box("lis", (8, 0.06, 0.14), (0, 1.48, 0.07), mat("lis", "#5a3a26"), bevel=0.01)
box("jendela", (1.4, 0.05, 1.1), (1.3, 1.49, 1.75), mat("kaca", "#f3dca2", emit="#ffd99a", strength=2.5), bevel=0)
for x in (0.6, 2.0): box("kusen", (0.06, 0.08, 1.2), (x, 1.47, 1.75), mat("kusen", "#4a2f1f"), bevel=0.01)
meja = mat_textured("meja", "#7a4b2c", "#5a321c", "wood", 6)
box("meja_atas", (1.2, 0.6, 0.05), (0.95, 0.15, 0.76), meja, bevel=0.01)
for dx in (-0.55, 0.55):
    for dy in (-0.25, 0.25): box("kaki_meja", (0.05, 0.05, 0.74), (0.95 + dx, 0.15 + dy, 0.37), meja, bevel=0)
telp = box("telepon", (0.22, 0.16, 0.08), (0.75, 0.05, 0.83), mat("telp", "#b3261e", rough=0.35), bevel=0.02)
box("lemari", (0.7, 0.45, 1.8), (-1.9, 1.2, 0.9), mat_textured("lemari", "#6e4529", "#4d2d19", "wood", 5), bevel=0.02)
box("pot", (0.3, 0.3, 0.35), (-1.2, 1.25, 0.18), mat("pot", "#9c5b3a"), bevel=0.03)
sphere("tanaman", 0.32, (-1.2, 1.25, 0.6), mat("daun", "#4f7a3a", rough=0.8), scale=(1, 1, 1.2))
# cahaya
sun = bpy.data.objects.new("matahari", bpy.data.lights.new("matahari", "SUN")); link(sun)
sun.data.energy = 3.2; sun.data.color = lin("#ffd9a8"); sun.rotation_euler = (math.radians(55), 0, math.radians(150)); sun.data.angle = 0.1
for nm, loc, e, c in (("isi", (-2, -3, 2.6), 260, "#c8d6ff"), ("kunci", (2.2, -2.2, 2.8), 420, "#ffe2c0")):
    L = bpy.data.objects.new(nm, bpy.data.lights.new(nm, "AREA")); link(L); L.location = loc
    L.data.energy = e; L.data.size = 2.5; L.data.color = lin(c)
    t = L.constraints.new("TRACK_TO"); t.target = empty(nm + "_t", (0, 0, 1)); t.track_axis = "TRACK_NEGATIVE_Z"; t.up_axis = "UP_Y"
w = bpy.context.scene.world or bpy.data.worlds.new("w"); bpy.context.scene.world = w; w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (*lin("#3a3040"), 1); w.node_tree.nodes["Background"].inputs[1].default_value = 0.6

if "--kosong" not in argv:
    # ---- tokoh: gerak identik untuk v2 & v3
    if RIG.startswith("pak-"):                     # model Codex → image-to-3D (uji/tokoh-codex/model)
        MD = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tokoh-codex", "model")
        P = tokoh_model("Pak", (-1.4, -0.2, 0), os.path.join(MD, RIG + ".blend"), os.path.join(MD, RIG + "-sendi.json"),
                        rotz=math.pi / 2, seed=4)
    else:
        P = tokoh("Pak", (-1.4, -0.2, 0), rotz=math.pi / 2, kulit="#c98f63", baju="#3d6e8f", celana="#2b2b35", rambut="#1e1712",
                  kumis="#1e1712", pipi="#d77a62", seed=4, mulus=(RIG == "v3"))
    hidup(P, 1, END)
    kedip_acak(P, 1, END, rata=60)
    jalan(P, 4, 52, (-1.4, -0.2, 0), (0.1, -0.2, 0), langkah=12)
    putar(P, 58, 0.25, dur=12)                         # berbalik ke arah kamera, sedikit ke meja
    lihat(P, 66, yaw=-0.6, pitch=-0.05)                 # menoleh ke telepon
    ekspresi(P, 70, "fokus")
    kaget(P, 84)                                        # telepon berdering
    lihat(P, 104, yaw=-0.75, pitch=-0.25, dur=8)
    ekspresi(P, 104, "khawatir")
    pose(P, 110, dur=12, shR=(-1.05, 0.25, 0.2), elR=0.55, spine=(0.12, 0, -0.15))   # meraih ke telepon
    pose(P, 138, dur=10, shR=(0, 0.05, 0), elR=0.12, spine=(0, 0, 0))
    lihat(P, 140, yaw=0.0, pitch=0.0)
    pose(P, 150, dur=8, shL=(-0.3, 0.45, -0.6), shR=(-0.3, 0.45, 0.6), elL=1.5, elR=1.5, neck=(0.05, 0.1, 0))  # angkat bahu
    ekspresi(P, 150, "senyum")
    # telepon bergetar saat berdering
    for f in range(84, 104, 2):
        telp.location.x = 0.75 + (0.006 if f % 4 else -0.006); telp.keyframe_insert("location", index=0, frame=f)
    telp.location.x = 0.75; telp.keyframe_insert("location", index=0, frame=104)

if opt("--glb"):                                   # uji model image-to-3D: impor GLB, tinggi disamakan dengan tokoh kita
    sebelum = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=opt("--glb"))
    baru = [o for o in bpy.data.objects if o not in sebelum]
    akar_glb = empty("glb_akar")
    for o in baru:
        if o.parent is None: o.parent = akar_glb
    bpy.context.view_layer.update()
    pts = [o.matrix_world @ Vector(c) for o in baru if o.type == "MESH" for c in o.bound_box]
    zmin = min(p.z for p in pts); zmax = max(p.z for p in pts)
    k = float(opt("--tinggi", 1.66)) / (zmax - zmin)
    akar_glb.scale = (k, k, k); akar_glb.location = (0.05, -0.2, -zmin * k); akar_glb.rotation_euler.z = math.radians(float(opt("--putar", 0)))
cam, rig, tg = kamera("kam", (0.15, -4.4, 1.15), (-0.05, 0, 0.88), 40, goyang=0.002)
bpy.context.scene.camera = cam
jalan_kamera(rig, [(1, (-0.3, -4.4, 1.15)), (180, (0.35, -4.1, 1.12))])

os.makedirs(OUT, exist_ok=True)
if "--simpan" in argv: bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "uji.blend"))
sc = bpy.context.scene
if "--anim" in argv:
    sc.render.filepath = os.path.join(OUT, "f_"); sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
elif opt("--f"):
    for f in opt("--f").split(","):
        sc.frame_set(int(f)); sc.render.filepath = os.path.join(OUT, f"cek_{int(f):04d}.png"); bpy.ops.render.render(write_still=True)
