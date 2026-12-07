"""Uji tokoh 2D potongan (cutout) dari lembar Codex — bagian/*.png digerakkan seperti wayang di depan latar kantor.

blender -b -P adegan2d.py -- [--f 1,90] [--anim] [--res 1080x1920] [--out DIR]
"""
import sys, os, math, json
import bpy
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
_ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
RES = tuple(int(x) for x in opt("--res", "1080x1920").split("x"))
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/uji-2d/anim"))
LATAR = os.path.join(_ROOT, "tools/.cache/b3d/uji-2d/cek_0001.png")
INFO = json.load(open(os.path.join(HERE, "bagian", "info.json")))
END, FPS = 180, 24
S = 0.00157                       # meter per piksel lembar
TINGGI = 4.0                      # tinggi bingkai kamera ortografis (m)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE_NEXT"
sc.render.resolution_x, sc.render.resolution_y = RES
sc.render.fps = FPS; sc.frame_start, sc.frame_end = 1, END
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = "Standard"     # warna gambar tampil apa adanya
sc.render.film_transparent = False


def link(ob):
    sc.collection.objects.link(ob); return ob


def empty(name, loc=(0, 0, 0), parent=None):
    o = link(bpy.data.objects.new(name, None)); o.location = loc
    if parent: o.parent = parent
    return o


def bahan_gambar(nama, path, kuat=1.0):
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; N.clear(); L = m.node_tree.links
    tex = N.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(path); tex.interpolation = "Cubic"
    tex.extension = "CLIP"
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = kuat
    tr = N.new("ShaderNodeBsdfTransparent"); mix = N.new("ShaderNodeMixShader")
    out = N.new("ShaderNodeOutputMaterial")
    L.new(tex.outputs["Color"], em.inputs["Color"]); L.new(tex.outputs["Alpha"], mix.inputs[0])
    L.new(tr.outputs[0], mix.inputs[1]); L.new(em.outputs[0], mix.inputs[2]); L.new(mix.outputs[0], out.inputs[0])
    m.surface_render_method = "BLENDED"; m.use_transparency_overlap = False
    return m


def bidang(nama, w, h, px, py, m):
    """Bidang di bidang XZ (menghadap −Y) seukuran w×h meter; titik (px,py) [piksel dari kiri-atas] = asal objek."""
    me = bpy.data.meshes.new(nama)
    x0, x1 = -px * S, (w / S - px) * S if False else (w - px * S)
    vs = [(-px * S, 0, py * S - h), (w - px * S, 0, py * S - h), (w - px * S, 0, py * S), (-px * S, 0, py * S)]
    me.from_pydata(vs, [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new();
    for i, c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]): uv.data[i].uv = c
    ob = link(bpy.data.objects.new(nama, me)); ob.data.materials.append(m)
    return ob


B = {}       # nama → (empty sendi, info)


def bagian(nama, piv, induk=None, di=(0.5, 0.5), dalam=0.0):
    """piv = sendi di bagian ini (pecahan w,h dari kiri-atas); di = letak sendi itu pada bagian induk (pecahan induk)."""
    inf = INFO[nama]; w, h = inf["w"], inf["h"]
    if induk:
        pi = INFO[induk]; ppx, ppy = B[induk][1]
        loc = ((di[0] * pi["w"] - ppx) * S, dalam, (ppy - di[1] * pi["h"]) * S)
        sendi = empty(nama + "_sendi", loc, B[induk][0])
    else:
        sendi = empty(nama + "_sendi")
    px, py = piv[0] * w, piv[1] * h
    ob = bidang(nama, w * S, h * S, px, py, bahan_gambar("m_" + nama, os.path.join(HERE, "bagian", nama + ".png")))
    ob.parent = sendi
    B[nama] = (sendi, (px, py), ob)
    return sendi


# ---- latar
th, tw = TINGGI, TINGGI * RES[0] / RES[1]
lt = bidang("latar", tw, th, 0, 0, bahan_gambar("m_latar", LATAR))
lt.location = (-tw / 2, 3.0, th / 2)
cam_d = bpy.data.cameras.new("kam"); cam_d.type = "ORTHO"; cam_d.ortho_scale = TINGGI
cam = link(bpy.data.objects.new("kam", cam_d)); cam.location = (0, -10, 0); cam.rotation_euler = (math.pi / 2, 0, 0)
sc.camera = cam

# ---- tokoh (kedalaman: −y = lebih depan)
akar = empty("akar")
badan = bagian("badan", (0.5, 0.9));  badan.parent = akar
bagian("kepala", (0.5, 0.95), "badan", (0.5, 0.06), 0.010)
for sisi, sx in (("KL", 0.11), ("KK", 0.89)):
    bagian("lenganA_" + sisi, (0.5, 0.13), "badan", (sx, 0.16), -0.020)
    bagian("lenganB_" + sisi, (0.5, 0.07), "lenganA_" + sisi, (0.5, 0.84), 0.004)        # di belakang ujung lengan atas: sambungan tertutup
    bagian("paha_" + sisi, (0.5, 0.10), "badan", ({"KL": 0.28, "KK": 0.72}[sisi], 0.90), -0.001)   # menutup pangkal celana di badan
    bagian("betis_" + sisi, (0.5, 0.07), "paha_" + sisi, (0.5, 0.80), 0.003)        # di belakang ujung paha: lutut tertutup
WAJAH = {"mata": 0.455, "alis": 0.335}
EKS = ("netral", "kaget", "khawatir", "senyum")
for e in EKS:
    for sisi, fx in (("KL", 0.335), ("KK", 0.665)):
        bagian(f"mata_{e}_{sisi}", (0.5, 0.5), "kepala", (fx, WAJAH["mata"]), -0.004)
        bagian(f"alis_{e}_{sisi}", (0.5, 0.5), "kepala", (fx, WAJAH["alis"]), -0.005)
    bagian(f"mulut_{e}", (0.5, 0.5), "kepala", (0.5, 0.80), -0.006)

# kaki di lantai: titik terendah sepatu → z lantai (78% tinggi bingkai dari atas)
bpy.context.view_layer.update()
bawah = min((B[n][2].matrix_world @ Vector(v.co)).z for n in ("betis_KL", "betis_KK") for v in B[n][2].data.vertices)
LANTAI = TINGGI / 2 - 0.80 * TINGGI
akar.location = (0.05, 0, LANTAI - bawah + 0.01)
# bayangan lunak di kaki
bm = bpy.data.materials.new("bayang"); bm.use_nodes = True; N = bm.node_tree.nodes; N.clear()
g = N.new("ShaderNodeTexGradient"); g.gradient_type = "SPHERICAL"; mp = N.new("ShaderNodeMapping"); co = N.new("ShaderNodeTexCoord")
mp.inputs["Scale"].default_value = (2.0, 2.0, 2.0)
cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (0, 0, 0, 0); cr.color_ramp.elements[1].color = (0, 0, 0, 0.45)
cr.color_ramp.elements[1].position = 0.6
tr = N.new("ShaderNodeBsdfTransparent"); em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (0.05, 0.03, 0.02, 1)
mx = N.new("ShaderNodeMixShader"); out = N.new("ShaderNodeOutputMaterial"); Lk = bm.node_tree.links
Lk.new(co.outputs["Object"], mp.inputs[0]); Lk.new(mp.outputs[0], g.inputs[0]); Lk.new(g.outputs[1], cr.inputs[0])
Lk.new(cr.outputs[1], mx.inputs[0]); Lk.new(tr.outputs[0], mx.inputs[1]); Lk.new(em.outputs[0], mx.inputs[2]); Lk.new(mx.outputs[0], out.inputs[0])
bm.surface_render_method = "BLENDED"
me = bpy.data.meshes.new("bayang"); me.from_pydata([(-0.5, 0, -0.5), (0.5, 0, -0.5), (0.5, 0, 0.5), (-0.5, 0, 0.5)], [], [(0, 1, 2, 3)])
bay = link(bpy.data.objects.new("bayang", me)); bay.data.materials.append(bm)
bay.scale = (0.75, 1, 0.09); bay.location = (0.05, 0.05, LANTAI + 0.01)

# ---- animasi
J = lambda n: B[n][0]


def kunci(ob, path, f, nilai, idx=None):
    if idx is None: setattr(ob, path, nilai); ob.keyframe_insert(path, frame=f)
    else:
        getattr(ob, path)[idx] = nilai; ob.keyframe_insert(path, index=idx, frame=f)


def putar(n, f, sudut, dur=8, lewat=0.12):
    """Putar sendi di bidang gambar (sumbu Y) dengan antisipasi kecil + overshoot."""
    ob = J(n); lama = ob.rotation_euler.y
    kunci(ob, "rotation_euler", f, lama, 1)
    d = sudut - lama
    if abs(d) > 0.3: kunci(ob, "rotation_euler", f + max(2, dur // 4), lama - 0.08 * d, 1)
    kunci(ob, "rotation_euler", f + int(dur * 0.8) + 1, sudut + lewat * d, 1)
    kunci(ob, "rotation_euler", f + dur + dur // 2, sudut, 1)


def ekspresi(f, nama):
    for e in EKS:
        for part in [f"mata_{e}_KL", f"mata_{e}_KK", f"alis_{e}_KL", f"alis_{e}_KK", f"mulut_{e}"]:
            o = B[part][2]; o.hide_render = (e != nama); o.keyframe_insert("hide_render", frame=f)


def kedip(f):
    for e in EKS:
        for sisi in ("KL", "KK"):
            o = J(f"mata_{e}_{sisi}")
            for df, s in ((0, 1.0), (2, 0.12), (3, 0.12), (5, 1.0)):
                o.scale = (1, 1, s); o.keyframe_insert("scale", frame=f + df)


ekspresi(1, "netral")
for f in (40, 128, 170): kedip(f)
# napas & goyang kepala halus
for f in range(1, END + 1, 12):
    ph = 2 * math.pi * f / 72
    kunci(J("badan"), "scale", f, (1 + 0.006 * math.sin(ph), 1, 1 + 0.012 * math.sin(ph)))
    kunci(J("kepala"), "rotation_euler", f, 0.03 * math.sin(ph * 0.7 + 1), 1) if f < 60 else None
for n, a in (("lenganA_KL", 0.06), ("lenganA_KK", -0.06)):
    kunci(J(n), "rotation_euler", 1, a, 1)
# menoleh ke telepon (kanan layar): kepala miring + mata bergeser
putar("kepala", 60, -0.08, dur=10)
for sisi in ("KL", "KK"):
    for e in EKS:
        o = J(f"mata_{e}_{sisi}"); x0 = o.location.x
        kunci(o, "location", 58, x0, 0); kunci(o, "location", 63, x0 + 0.03, 0)
        kunci(o, "location", 140, x0 + 0.03, 0); kunci(o, "location", 146, x0, 0)
ekspresi(70, "netral")
# KAGET (frame 84): lompat kecil, lengan terangkat, wajah kaget
ekspresi(84, "kaget")
kunci(akar, "location", 84, akar.location.z, 2)
kunci(akar, "location", 87, akar.location.z + 0.09, 2)
kunci(akar, "location", 93, akar.location.z, 2)
kunci(J("badan"), "scale", 84, (1, 1, 1)); kunci(J("badan"), "scale", 86, (0.95, 1, 1.07)); kunci(J("badan"), "scale", 93, (1.04, 1, 0.95))
kunci(J("badan"), "scale", 98, (1, 1, 1))
for n, a in (("lenganA_KL", 0.9), ("lenganA_KK", -0.9)): putar(n, 84, a, dur=4, lewat=0.05)
for n, a in (("lenganB_KL", 0.7), ("lenganB_KK", -0.7)): putar(n, 85, a, dur=4, lewat=0.05)
putar("kepala", 84, 0.0, dur=4)
# cemas lalu meraih telepon dengan lengan kanan layar
ekspresi(104, "khawatir")
for n, a in (("lenganA_KL", 0.06), ("lenganB_KL", 0.0)): putar(n, 100, a, dur=10)
putar("lenganA_KK", 110, -1.15, dur=12); putar("lenganB_KK", 112, -0.35, dur=12)
putar("kepala", 108, -0.1, dur=10)
putar("lenganA_KK", 136, -0.06, dur=10); putar("lenganB_KK", 137, 0.0, dur=10)
# angkat bahu + senyum
ekspresi(150, "senyum")
putar("lenganA_KL", 150, 0.45, dur=8); putar("lenganB_KL", 152, 1.1, dur=8)
putar("lenganA_KK", 150, -0.45, dur=8); putar("lenganB_KK", 152, -1.1, dur=8)
putar("kepala", 150, 0.1, dur=8)
kunci(J("badan"), "scale", 150, (1, 1, 1)); kunci(J("badan"), "scale", 156, (1.01, 1, 1.03)); kunci(J("badan"), "scale", 164, (1, 1, 1))

os.makedirs(OUT, exist_ok=True)
if "--anim" in argv:
    sc.render.filepath = os.path.join(OUT, "f_"); sc.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
elif opt("--f"):
    for f in opt("--f").split(","):
        sc.frame_set(int(f)); sc.render.filepath = os.path.join(OUT, f"cek_{int(f):04d}.png"); bpy.ops.render.render(write_still=True)
