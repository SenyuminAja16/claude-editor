"""Kerangka bersama adegan 3D Short 011 "Kok Duduk Semua?" (9:16, 30 fps; storyboard.md 2026-11-24). Disalin dari Short 010.
Disalin dari kerangka Short 009 (upgrade visual 2026-11-21) + pemilik 2026-11-22: warna lebih hidup (`grade(hidup=…)`) dan setiap shot
memperlihatkan kejadian yang dibacakan narasinya (gaya-visual.md "Adegan = isi naskah & warna lebih hidup").
ATURAN VIDEO INI (storyboard.md "Aturan khusus"): Hillsborough tanpa darah/luka/wajah korban tewas; suporter kacau, tidak rusuh;
jersey mirip asli tanpa lambang/sponsor; GBK/JIS/Kanjuruhan bentuk asli (sumber/ref-visual/).

Dipakai lewat adegan.py (satu set = satu proses Blender). Waktu shot dari ../shots-rencana.json, kata dari ../audio/narasi/timing.json.
Frame bernomor GLOBAL f_0001.png … ke OUT/frames.
"""
import sys, os, math, json, random, re
_ROOT = os.environ.get("STUDIO_ROOT") or os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 5))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))
import bpy
from mathutils import Vector, Euler, Matrix
from kit import *
from tokoh import *
from suasana import *
from suasana import _gelapkan

HERE = os.path.dirname(os.path.abspath(__file__))
V = os.path.dirname(HERE)                                   # folder video
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
SET = opt("--set", "A")
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/stadion-duduk"))   # bukan /tmp (RAM)
RES = tuple(int(x) for x in opt("--res", "1080x1920").split("x"))
FPS = 30                                                    # upgrade visual 2026-11-21
F = lambda s: int(round(s * FPS)) + 1                       # detik video → frame (1-based)

# ---------------------------------------------------------------- shot
PLAN = json.load(open(os.path.join(V, "shots-rencana.json"), encoding="utf-8"))
DUR = PLAN["durasi"]
END = F(DUR) - 1
SHOTS = [(s["id"], s["mulai"], s["set"]) for s in PLAN["shots"]]
RANGE = {}
for i, (n, s, st) in enumerate(SHOTS):
    e = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else DUR
    RANGE[n] = (F(s), F(e) - 1, st)
# shot lama yang tidak dipakai lagi (storyboard v2: "dibuang") → rentang hantu sesudah akhir video: fungsi shot-nya tetap jalan
# tanpa galat, tapi tidak pernah dirender (bukan anggota SET_SHOTS, kamera & kunci di luar rentang frame)
for n, st in PLAN.get("dibuang", {}).items():
    RANGE.setdefault(n, (END + 2, END + 3, st))
SET_SHOTS = [n for n, s, st in SHOTS if st == SET]          # semua shot set ini (urut)
MINE = [x for x in opt("--shot").split(",")] if opt("--shot") else list(SET_SHOTS)
for n in MINE:
    if n not in RANGE or RANGE[n][2] != SET:
        raise SystemExit(f"shot {n} bukan milik set {SET}")
F0 = min(RANGE[n][0] for n in SET_SHOTS)                    # rentang frame set ini (untuk gerak hidup, ombak, dst.)
F1 = max(RANGE[n][1] for n in SET_SHOTS)
simpan_shots(OUT, SHOTS, DUR, FPS)                          # shots.json + kolom set (lembar_qa --set)

TM = json.load(open(os.path.join(V, "audio", "narasi", "timing.json"), encoding="utf-8"))
KATA = TM["kata"]
EJAAN = {}


def _norm(t):
    t = re.sub(r"[^0-9a-z\-]", "", t.lower())
    return EJAAN.get(t, t)


def K(shot, frasa=None, akhir=False, n=1, geser=0.0):
    """Frame kata `frasa` (satu kata atau beberapa) yang ke-n di dalam shot. frasa None = frame awal shot.
    akhir=True → frame selesai kata terakhir frasa. geser = detik tambahan."""
    a, b, _ = RANGE[shot]
    if frasa is None:
        return a + int(round(geser * FPS))
    t0, t1 = (a - 1) / FPS - 0.35, b / FPS + 0.35
    kk = [k for k in KATA if t0 <= k["mulai"] <= t1]
    cari = [_norm(x) for x in frasa.split()]
    hit = 0
    for i in range(len(kk) - len(cari) + 1):
        if all(_norm(kk[i + j]["kata"]) == c for j, c in enumerate(cari)):
            hit += 1
            if hit == n:
                w = kk[i + len(cari) - 1] if akhir else kk[i]
                return F((w["selesai"] if akhir else w["mulai"]) + geser)
    if shot not in MINE:   # shot lain di set ini tidak dirender sekarang (mis. --shot 1a,1b sesudah narasi berubah): cukup peringatan
        print(f"PERINGATAN: kata '{frasa}' tidak ada di shot {shot} (tidak dirender sekarang) → awal shot dipakai")
        return a
    raise SystemExit(f"kata '{frasa}' (ke-{n}) tidak ada di shot {shot}: " + " ".join(k["kata"] for k in kk))


# ---------------------------------------------------------------- render
reset()
scn = setup_render(RES, FPS, samples=int(opt("--samples", 64)), frames=(1, END))   # mutu Short 001 final (s64), pemilik: jangan diturunkan
try:
    scn.eevee.use_raytracing = True; scn.eevee.ray_tracing_method = "SCREEN"
    scn.eevee.ray_tracing_options.resolution_scale = "2"
except Exception as e: print("raytracing:", e)
scn.render.film_transparent = False
mode_halus(FPS, blur=float(opt("--blur", 0.5)))            # motion blur + AgX (suasana.py)

GARIS = {}                                                  # tebal garis tepi → [objek]
def G(ob, tebal=0.012):
    GARIS.setdefault(tebal, []).append(ob); return ob


def Gs(obs, tebal=0.012):
    for o in obs: G(o, tebal)
    return obs


# ---------------------------------------------------------------- nilai per shot
def _konstan(owner, path, frames=None):
    """Interpolasi CONSTANT untuk key di `frames` (None = semua key path itu)."""
    idd = owner.id_data
    ad = getattr(idd, "animation_data", None)
    if not ad or not ad.action: return
    try: full = owner.path_from_id(path)
    except Exception: full = path
    for fc in ad.action.fcurves:
        if fc.data_path == full:
            for k in fc.keyframe_points:
                if frames is None or int(round(k.co[0])) in frames: k.interpolation = "CONSTANT"


def per_shot(owner, path, nilai, bawaan=None):
    """Kunci `owner.path` di frame pertama setiap shot set ini, berganti seketika di potongan (interpolasi CONSTANT).
    nilai = {shot: v} (shot lain memakai `bawaan`) atau fungsi shot → v. Key frame 1 ikut dipasang (lihat jebakan hide_render)."""
    keys = []
    for n in SET_SHOTS:
        v = nilai(n) if callable(nilai) else nilai.get(n, bawaan)
        if v is None: continue
        keys.append((RANGE[n][0], v))
    if not keys: return
    if keys[0][0] != 1: keys.insert(0, (1, keys[0][1]))
    for f, v in keys:
        setattr(owner, path, v); owner.keyframe_insert(path, frame=f)
    _konstan(owner, path, {f for f, _ in keys})


def tampak_shot(root, shots):
    """Objek (dan anaknya) hanya dirender di shot-shot ini."""
    shots = set(shots)
    for o in [root] + list(root.children_recursive):
        per_shot(o, "hide_render", lambda n: n not in shots)


# ---------------------------------------------------------------- langit (dunia gradien)
class Langit:
    """Dunia gradien vertikal 3 warna + kekuatan; warna bisa berganti per shot: L.atur({shot: (bawah, tengah, atas, kuat)})."""
    def __init__(self, bawah="#d9c7a8", tengah="#8fb4d9", atas="#4f7fb8", kuat=1.0, tengah_pos=0.22):
        w = bpy.data.worlds.new("langit"); scn.world = w; w.use_nodes = True
        N = w.node_tree.nodes; L = w.node_tree.links
        self.bg = N["Background"]
        tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs[0])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.05; mr.inputs["From Max"].default_value = 0.55
        L.new(sep.outputs["Z"], mr.inputs["Value"])
        self.ramp = N.new("ShaderNodeValToRGB"); L.new(mr.outputs["Result"], self.ramp.inputs["Fac"])
        el = self.ramp.color_ramp.elements
        el[0].position = 0.0; el.new(tengah_pos); el[2].position = 1.0
        L.new(self.ramp.outputs["Color"], self.bg.inputs["Color"])
        self.set(bawah, tengah, atas, kuat)

    def set(self, bawah, tengah, atas, kuat):
        el = self.ramp.color_ramp.elements
        for e, c in zip(el, (bawah, tengah, atas)): e.color = (*lin(c), 1)
        self.bg.inputs["Strength"].default_value = kuat
        self.awal = (bawah, tengah, atas, kuat)

    def atur(self, tabel, bawaan=None):
        el = self.ramp.color_ramp.elements
        bawaan = bawaan or self.awal          # shot yang tak disebut memakai warna konstruktor (dulu: ikut shot pertama yang disebut)
        ambil = lambda n: tabel.get(n, bawaan)
        for i in range(3):
            per_shot(el[i], "color", lambda n, i=i: None if ambil(n) is None else (*lin(ambil(n)[i]), 1))
        per_shot(self.bg.inputs["Strength"], "default_value", lambda n: None if ambil(n) is None else ambil(n)[3])


def matahari(nama, energi_, warna, rot, sudut=0.03):
    ld = bpy.data.lights.new(nama, "SUN"); ld.energy = energi_; ld.color = lin(warna); ld.angle = sudut
    o = link(bpy.data.objects.new(nama, ld)); o.rotation_euler = rot
    return o


def lampu(nama, jenis, energi_, warna, loc, ukuran=1.0, parent=None):
    ld = bpy.data.lights.new(nama, jenis); ld.energy = energi_; ld.color = lin(warna)
    if jenis == "AREA": ld.size = ukuran
    else: ld.shadow_soft_size = ukuran
    o = link(bpy.data.objects.new(nama, ld)); o.location = loc
    if parent: o.parent = parent
    return o


def arahkan(ob, ke):
    """Putar objek (lampu/area) agar −Z menghadap titik `ke`."""
    d = Vector(ke) - ob.location
    ob.rotation_mode = "QUATERNION"; ob.rotation_quaternion = d.to_track_quat("-Z", "Y")


# ---------------------------------------------------------------- kamera
CAM = {}
def cam(shot, loc, tgt, lens, keys_loc=None, keys_tgt=None, dof=None, goyang=0.002, roll=0.0, parent=None, target_parent=None,
        keys_lens=None):
    """Kamera shot: keys_loc/keys_tgt = [(u 0..1 sepanjang shot, (x,y,z)), ...]; keys_lens = [(u, mm), ...]."""
    if shot not in RANGE or RANGE[shot][2] != SET:
        return None, None, None
    a, b, _ = RANGE[shot]
    c, r, t = kamera("K" + shot, loc, tgt, lens, roll=roll, parent=parent, target_parent=target_parent, dof=dof, goyang=goyang)
    c.data.clip_start = 0.02 if lens >= 40 else 0.05
    if keys_loc: jalan_kamera(r, [(a, loc)] + [(a + int((b - a) * u), p) for u, p in keys_loc])
    if keys_tgt: jalan_kamera(t, [(a, tgt)] + [(a + int((b - a) * u), p) for u, p in keys_tgt])
    if keys_lens:
        c.data.lens = lens; c.data.keyframe_insert("lens", frame=a)
        for u, mm in keys_lens:
            c.data.lens = mm; c.data.keyframe_insert("lens", frame=a + int((b - a) * u))
    CAM[shot] = c
    return c, r, t


def getar(c, f, kuat=0.02, lama=10):
    """Getar kamera sesaat (ledakan, sambaran) pada kamera dari cam()."""
    for k in range(lama + 1):
        s = kuat * (1 - k / lama)
        c.rotation_euler = (s * math.sin(k * 2.7), s * math.cos(k * 3.3), c.rotation_euler.z)
        c.keyframe_insert("rotation_euler", index=0, frame=f + k); c.keyframe_insert("rotation_euler", index=1, frame=f + k)


# ---------------------------------------------------------------- pembantu animasi (dari Short 001)
def atur_interp(ob, path, frames, interp=None):
    """Interpolasi HANYA untuk kunci di `frames` (bawaan BEZIER). Kunci baru di Blender mewarisi interpolasi kunci sebelumnya,
    jadi tanpa ini satu reset CONSTANT membuat seluruh animasi sesudahnya patah-patah (S008 7a/7b/5f, 2026-11-20)."""
    ad = ob.id_data.animation_data
    if not (ad and ad.action): return
    try: full = ob.path_from_id(path)
    except Exception: full = path
    fs = {round(f) for f in frames}
    for fc in ad.action.fcurves:
        if fc.data_path == full:
            for k in fc.keyframe_points:
                if round(k.co.x) in fs: k.interpolation = interp or "BEZIER"


def kunci(ob, path, keys, interp=None):
    for f, v in keys:
        setattr(ob, path, v); ob.keyframe_insert(path, frame=f)
    atur_interp(ob, path, [f for f, _ in keys], interp)


def seketika(P, f, **ctl):
    """Pose langsung terpasang DI frame f (awal shot) tanpa gerak yang terlihat."""
    pose(P, f - 1, dur=1, overshoot=0, **ctl)


def ekspresi_seketika(P, f, nama, **ubah):
    ekspresi(P, f - 1, nama, dur=1, **ubah)


def lihat_seketika(P, f, yaw=0.0, pitch=0.0):
    for pv in P["pv"]:
        pv.keyframe_insert("rotation_euler", frame=f - 1)
        pv.rotation_euler = (max(-0.15, pitch * 0.15), 0, yaw * 0.12); pv.keyframe_insert("rotation_euler", frame=f)
    sp = P["_state"].get("spine", (0, 0, 0))
    pose(P, f - 1, dur=1, overshoot=0, neck=(pitch, 0, yaw * 0.8), spine=(sp[0], sp[1], yaw * 0.25))


def tampak(root, f, on):
    """Kunci hide_render di frame f. Key pertama berlaku mundur sampai frame 1 — mulai dengan key di frame 1."""
    for o in [root] + list(root.children_recursive):
        o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)


def pindah(P, f, loc, rotz=None):
    """Teleport tokoh di potongan shot (tanpa transisi)."""
    r = P["root"]
    r.keyframe_insert("location", frame=f - 1); r.location = loc; r.keyframe_insert("location", frame=f)
    if rotz is not None:
        r.keyframe_insert("rotation_euler", index=2, frame=f - 1); r.rotation_euler.z = rotz; r.keyframe_insert("rotation_euler", index=2, frame=f)


def ambil(ob, P, sisi, f, tegak=False):
    scn.frame_set(f); bpy.context.view_layer.update()
    h = P["hand" + sisi]
    c = ob.constraints.new("CHILD_OF"); c.target = h
    if tegak:
        c.use_rotation_x = c.use_rotation_y = c.use_rotation_z = False
        c.use_scale_x = c.use_scale_y = c.use_scale_z = False
        c.inverse_matrix = Matrix.Translation(h.matrix_world.translation).inverted()
    else:
        c.inverse_matrix = h.matrix_world.inverted()
    c.influence = 0.0; c.keyframe_insert("influence", frame=f - 1)
    c.influence = 1.0; c.keyframe_insert("influence", frame=f)
    return c


def tangan_di(P, sisi, f):
    scn.frame_set(f); bpy.context.view_layer.update()
    return P["hand" + sisi].matrix_world.translation.copy()


def pegang(P, sisi, ob, dz=-0.07, dy=0.0):
    """Taruh benda di telapak pada frame sekarang lalu ikut tangan (parent)."""
    bpy.context.view_layer.update(); scn.frame_set(scn.frame_current)
    h = P["hand" + sisi]; ob.location = h.matrix_world.translation + Vector((0, dy, dz))
    bpy.context.view_layer.update()
    mw = ob.matrix_world.copy(); ob.parent = h; ob.matrix_parent_inverse = h.matrix_world.inverted(); ob.matrix_world = mw


def ayun(ob, path, amp, periode, f0=None, f1=None, fase=0.0, langkah=6, index=None, dasar=None):
    """Gerak sinus berulang (lentera berayun, kapal terayun): key tiap `langkah` frame di rentang set."""
    f0 = F0 if f0 is None else f0; f1 = F1 if f1 is None else f1
    base = list(getattr(ob, path)) if dasar is None else list(dasar)
    for f in range(f0, f1 + 1, langkah):
        v = list(base)
        for i, a in enumerate(amp):
            v[i] = base[i] + a * math.sin(2 * math.pi * (f - f0) / periode + fase + i * 1.3)
        setattr(ob, path, v); ob.keyframe_insert(path, frame=f)


def mat_alpha(name, color, alpha, rough=0.08, spec=0.6):
    m = mat(name, color, rough=rough, spec=spec)
    b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Alpha"].default_value = alpha
    for a, v in (("surface_render_method", "DITHERED"), ("use_transparent_shadow", True)):
        try: setattr(m, a, v)
        except Exception: pass
    return m


def bidang(name, w, h, loc, m, rot=(0, 0, 0), parent=None):
    """Bidang ber-UV di bidang x–z menghadap −Y (gambar tegak). Untuk kertas, label, layar."""
    me = bpy.data.meshes.new(name)
    me.from_pydata([(-w / 2, 0, -h / 2), (w / 2, 0, -h / 2), (w / 2, 0, h / 2), (-w / 2, 0, h / 2)], [], [(0, 1, 2, 3)])
    uv = me.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = c
    ob = link(bpy.data.objects.new(name, me)); ob.location = loc; ob.rotation_euler = rot
    ob.data.materials.append(m)
    if parent: ob.parent = parent
    return ob


def mat_gambar(name, path, emit=0.0, rough=0.7, alpha=False):
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    tx = N.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path)
    L.new(tx.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = rough
    if alpha:
        L.new(tx.outputs["Alpha"], b.inputs["Alpha"])
        try: m.surface_render_method = "DITHERED"
        except Exception: pass
    if emit:
        L.new(tx.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    return m


def tekstur(nama):
    return os.path.join(HERE, "tekstur", nama)


# ---------------------------------------------------------------- tokoh
TOKOH = []
def T(nama, loc, rz, parent=None, **k):
    """Tokoh rig v2 + napas/goyang + kedip acak sepanjang rentang set. Berdiri di z lokal induk."""
    k.setdefault("seed", sum(map(ord, nama)) % 997)          # deterministik
    k.setdefault("halus", True); k.setdefault("garis", 0.014)
    P = tokoh(nama, loc, rotz=rz, **k)
    if parent is not None:
        P["root"].parent = parent
    hidup(P, F0, F1); kedip_acak(P, F0, F1, rata=64)
    TOKOH.append(P)
    return P


# ---------------------------------------------------------------- akhir: garis, bloom, marker, render
def kamera_di(f):
    for mk in sorted(scn.timeline_markers, key=lambda m: m.frame):
        if mk.frame <= f: scn.camera = mk.camera


def _skala_penuh(ob):
    """Skala dunia 'normal' objek: untuk tiap induk (dan dirinya) pakai skala key terbesar bila skalanya dianimasikan
    (benda yang tumbuh dari 0,001 jangan dipakai saat kecil — garis tepi jadi raksasa)."""
    s = 1.0
    o = ob
    while o is not None:
        v = max(abs(x) for x in o.scale)
        ad = o.animation_data
        if ad and ad.action:
            ks = [k.co[1] for fc in ad.action.fcurves if fc.data_path == "scale" for k in fc.keyframe_points]
            if ks: v = max(abs(x) for x in ks)
        s *= v or 1.0
        o = o.parent
    return s


def garis_tepi(objs, tebal):
    """Garis tepi kartun (inverted hull, tokoh.outline_objek) dengan tebal dunia dari skala penuh, bukan skala frame ini."""
    om = U_outline_mat()
    for ob in objs:
        if ob.type != "MESH" or not ob.data.materials: continue
        if any(md.name == "garis" for md in ob.modifiers): continue
        if om.name not in [m.name for m in ob.data.materials if m]: ob.data.materials.append(om)
        md = ob.modifiers.new("garis", "SOLIDIFY")
        md.thickness = tebal / _skala_penuh(ob); md.offset = 1.0; md.use_flip_normals = True; md.use_rim = False
        md.material_offset = len(ob.data.materials) - 1
        md.use_quality_normals = True


def U_outline_mat():
    import tokoh as _t
    return _t._outline_mat()


def selesai(bloom_kuat=0.35, bloom_ambang=1.3, lebar_pandang=1.0, vinyet=0.35, hangat=0.0, hidup=0.3):
    gy = {"garis": 1.0, "pasca": None}
    if opt("--gaya"):                       # gaya alternatif (tools/b3d/gaya.py): bahan, garis, kamera, compositor
        import gaya
        gy = gaya.terapkan(opt("--gaya"), lebar_pandang=lebar_pandang, out=OUT)
    if gy["garis"] > 0:
        for tebal, obs in GARIS.items():
            garis_tepi([o for o in obs if o.type == "MESH"], tebal * gy["garis"])
    bloom(strength=bloom_kuat, threshold=bloom_ambang)
    if vinyet or hangat or hidup: grade(vinyet=vinyet, hangat=hangat, hidup=hidup)   # suasana.py: vinyet + warna per set; hidup = pemilik 2026-11-22
    if gy["pasca"]: gy["pasca"]()
    scn.view_settings.exposure = float(opt("--ev", scn.view_settings.exposure))
    hilang = [n for n in SET_SHOTS if n not in CAM]
    if hilang:
        print("PERINGATAN: shot tanpa kamera:", hilang)
    for n, c in CAM.items():
        mk = scn.timeline_markers.new(n, frame=RANGE[n][0]); mk.camera = c
    if CAM:
        scn.camera = CAM[next(n for n in SET_SHOTS if n in CAM)]
    if "--tabrakan" in argv:                # cek benda saling tembus (tools/b3d/tabrakan.py), tanpa render
        import tabrakan
        tabrakan.periksa(scn, {P["root"].name for P in TOKOH}, {n: RANGE[n][:2] for n in MINE if n in CAM}, kamera_di, OUT, SET,
                         langkah=int(opt("--langkah", 3)))
    if "--simpan" in argv:
        os.makedirs(OUT, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"adegan_{SET}.blend"))

    def tulis(f, nama):
        scn.frame_set(f); kamera_di(f)
        scn.render.filepath = os.path.join(OUT, "cek", nama); bpy.ops.render.render(write_still=True)

    if "--cek" in argv:
        os.makedirs(os.path.join(OUT, "cek"), exist_ok=True)
        for n in MINE:
            if n not in CAM: continue
            a, b, _ = RANGE[n]
            for tag, f in ((("a", a + 1), ("b", (a + b) // 2), ("c", b - 1)) if "--tiga" in argv else (("b", (a + b) // 2),)):
                tulis(f, f"{n}{tag}_{f:05d}.png")
    if opt("--f"):
        os.makedirs(os.path.join(OUT, "cek"), exist_ok=True)
        for f in [int(x) for x in opt("--f").split(",")]:
            tulis(f, f"f_{f:05d}.png")
    if "--anim" in argv:
        scn.render.image_settings.file_format = "PNG"
        scn.render.filepath = os.path.join(OUT, "frames", "f_")
        if opt("--range"):
            rentang = [tuple(int(x) for x in opt("--range").split(","))]
        else:
            rentang = [RANGE[n][:2] for n in MINE]
        for a, b in rentang:
            scn.frame_start, scn.frame_end = a, b
            bpy.ops.render.render(animation=True)
            print("selesai", a, b)
