"""Pustaka 3D studio (Blender 4.5, bpy): bahan, properti, tokoh kepala bulat, kamera, cahaya.

Gaya: 3D kartun detail (acuan Feedz) — bentuk sederhana bersudut tumpul, warna hangat, tekstur prosedural ringan.
Semua aset dibuat dari primitif lewat skrip → milik sendiri, tanpa lisensi pihak ketiga.
Pakai dari skrip adegan:  import sys; sys.path.insert(0, "<repo>/tools/b3d"); from kit import *
"""
import bpy, bmesh, math, random
from mathutils import Vector, Euler, Matrix

R = random.Random(7)


# ---------- dasar ----------
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def lin(hexs):
    """'#rrggbb' sRGB → tuple linear."""
    h = hexs.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def link(ob, coll=None):
    (coll or bpy.context.scene.collection).objects.link(ob)
    return ob


def setin(node, names, val):
    for n in names if isinstance(names, (list, tuple)) else [names]:
        if n in node.inputs:
            node.inputs[n].default_value = val
            return True
    return False


# ---------- bahan ----------
_MAT = {}


def mat(name, color, rough=0.65, metal=0.0, emit=None, strength=0.0, spec=0.3):
    if name in _MAT:
        return _MAT[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(color), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    setin(b, ["Specular IOR Level", "Specular"], spec)
    if emit:
        b.inputs["Emission Color"].default_value = (*lin(emit), 1)
        b.inputs["Emission Strength"].default_value = strength
    _MAT[name] = m
    return m


def mat_textured(name, c1, c2, kind="wood", scale=4.0, rough=0.7, extra_dark=None):
    """Kayu (serat), kain (noise), atau papan (bata tipis) — warna c1↔c2."""
    if name in _MAT:
        return _MAT[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = rough
    setin(b, ["Specular IOR Level", "Specular"], 0.25)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].color = (*lin(c1), 1); ramp.color_ramp.elements[1].color = (*lin(c2), 1)
    if kind == "wood":
        w = N.new("ShaderNodeTexWave"); w.inputs["Scale"].default_value = scale
        setin(w, "Distortion", 6.0); setin(w, "Detail", 2.0)
        mp.inputs["Scale"].default_value = (0.3, 1.0, 1.0)
        L.new(mp.outputs["Vector"], w.inputs["Vector"]); L.new(w.outputs["Fac"], ramp.inputs["Fac"])
    elif kind == "planks":
        br = N.new("ShaderNodeTexBrick")
        br.inputs["Scale"].default_value = scale
        br.inputs["Mortar Size"].default_value = 0.012
        br.inputs["Brick Width"].default_value = 4.0; br.inputs["Row Height"].default_value = 0.22
        br.inputs["Color1"].default_value = (*lin(c1), 1); br.inputs["Color2"].default_value = (*lin(c2), 1)
        br.inputs["Mortar"].default_value = (*lin(extra_dark or "#3a2414"), 1)
        L.new(mp.outputs["Vector"], br.inputs["Vector"])
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 25
        mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"; mix.inputs["Factor"].default_value = 0.12
        L.new(br.outputs["Color"], mix.inputs[6]); L.new(nz.outputs["Color"], mix.inputs[7])
        L.new(mix.outputs[2], b.inputs["Base Color"])
        _MAT[name] = m
        return m
    else:  # kain / batu
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
        L.new(mp.outputs["Vector"], nz.inputs["Vector"]); L.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    L.new(ramp.outputs["Color"], b.inputs["Base Color"])
    _MAT[name] = m
    return m


def mat_dirt_mix(base, dirt_hex, name):
    """Salinan bahan + lapisan kotoran/abu yang bisa dianimasikan (nilai 'kotor' 0..1)."""
    m = base.copy(); m.name = name
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]
    src = b.inputs["Base Color"].links[0].from_socket if b.inputs["Base Color"].is_linked else None
    val = N.new("ShaderNodeValue"); val.name = "kotor"; val.outputs[0].default_value = 0.0
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0
    mr = N.new("ShaderNodeMapRange")
    L.new(nz.outputs["Fac"], mr.inputs["Value"])
    mt = N.new("ShaderNodeMath"); mt.operation = "SUBTRACT"; mt.inputs[0].default_value = 1.0
    L.new(val.outputs[0], mt.inputs[1])
    L.new(mt.outputs[0], mr.inputs["From Min"])
    ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; ad.inputs[1].default_value = 0.25  # tepi tegas: kotor=1 → tertutup penuh
    L.new(mt.outputs[0], ad.inputs[0]); L.new(ad.outputs[0], mr.inputs["From Max"])
    mix = N.new("ShaderNodeMix"); mix.data_type = "RGBA"
    L.new(mr.outputs["Result"], mix.inputs["Factor"])
    if src:
        L.new(src, mix.inputs[6])
    else:
        mix.inputs[6].default_value = b.inputs["Base Color"].default_value[:]
    mix.inputs[7].default_value = (*lin(dirt_hex), 1)
    L.new(mix.outputs[2], b.inputs["Base Color"])
    return m, val


# ---------- mesh dasar ----------
def _finish(ob, m=None, smooth=False, bevel=0.0, seg=2):
    if m:
        ob.data.materials.append(m)
    if bevel:
        md = ob.modifiers.new("bevel", "BEVEL"); md.width = bevel; md.segments = seg
        md.limit_method = "ANGLE"
    if smooth:
        for p in ob.data.polygons:
            p.use_smooth = True
    return ob


def _mesh_from_bm(name, bm):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    return link(bpy.data.objects.new(name, me))


def box(name, size, loc, m=None, rot=(0, 0, 0), bevel=0.03, parent=None):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    _finish(ob, m, bevel=bevel)
    if parent: ob.parent = parent
    return ob


def cyl(name, r, h, loc, m=None, rot=(0, 0, 0), r2=None, seg=24, bevel=0.02, smooth=True, parent=None):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=seg, radius1=r, radius2=r if r2 is None else r2, depth=h)
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    _finish(ob, m, smooth=smooth, bevel=bevel)
    if parent: ob.parent = parent
    return ob


def sphere(name, r, loc, m=None, scale=(1, 1, 1), seg=24, parent=None, cut=None):
    """cut(v) → True untuk menghapus verteks (membuat topi rambut, mangkuk, dst.)."""
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r)
    if cut:
        bmesh.ops.delete(bm, geom=[v for v in bm.verts if cut(v.co)], context="VERTS")
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.scale = scale
    _finish(ob, m, smooth=True)
    if parent: ob.parent = parent
    return ob


def torus(name, R0, r, loc, m=None, rot=(0, 0, 0), parent=None, seg=32):
    bm = bmesh.new()
    verts = []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        ring = []
        for j in range(10):
            b = 2 * math.pi * j / 10
            ring.append(bm.verts.new(((R0 + r * math.cos(b)) * math.cos(a), (R0 + r * math.cos(b)) * math.sin(a), r * math.sin(b))))
        verts.append(ring)
    for i in range(seg):
        for j in range(10):
            bm.faces.new((verts[i][j], verts[(i + 1) % seg][j], verts[(i + 1) % seg][(j + 1) % 10], verts[i][(j + 1) % 10]))
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    _finish(ob, m, smooth=True)
    if parent: ob.parent = parent
    return ob


def rod(name, p1, p2, r, m=None, parent=None, seg=8):
    p1, p2 = Vector(p1), Vector(p2); d = p2 - p1
    ob = cyl(name, r, d.length, (p1 + p2) / 2, m, seg=seg, bevel=0)
    ob.rotation_mode = "QUATERNION"; ob.rotation_quaternion = d.to_track_quat("Z", "Y")
    if parent: ob.parent = parent
    return ob


def empty(name, loc=(0, 0, 0), parent=None):
    ob = link(bpy.data.objects.new(name, None)); ob.location = loc
    if parent: ob.parent = parent
    return ob


# ---------- properti ----------
def barrel(name, loc, m_wood, m_iron, h=0.9, r=0.33, rot=(0, 0, 0)):
    bm = bmesh.new(); rings = []; n = 20; k = 7
    for i in range(k + 1):
        z = -h / 2 + h * i / k
        rr = r * (1 + 0.13 * math.sin(math.pi * i / k))
        rings.append([bm.verts.new((rr * math.cos(2 * math.pi * j / n), rr * math.sin(2 * math.pi * j / n), z)) for j in range(n)])
    for i in range(k):
        for j in range(n):
            bm.faces.new((rings[i][j], rings[i][(j + 1) % n], rings[i + 1][(j + 1) % n], rings[i + 1][j]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    _finish(ob, m_wood, smooth=True)
    for t in (0.18, 0.82):
        z = -h / 2 + h * t; rr = r * (1 + 0.13 * math.sin(math.pi * t)) + 0.005
        torus(name + "_hoop", rr, 0.018, (0, 0, z), m_iron, parent=ob)
    return ob


def crate(name, loc, s, m_wood, m_frame, rot=(0, 0, 0)):
    ob = box(name, (s, s, s), loc, m_wood, rot=rot, bevel=0.02)
    t = s * 0.09
    for sx in (-1, 1):
        for sy in (-1, 1):
            box(name + "_e", (t, t, s * 1.02), (sx * (s / 2 - t / 2), sy * (s / 2 - t / 2), 0), m_frame, parent=ob, bevel=0.01)
    for sz in (-1, 1):
        for ax in range(2):
            sz_ = (s * 1.02, t, t) if ax == 0 else (t, s * 1.02, t)
            for sgn in (-1, 1):
                off = (0, sgn * (s / 2 - t / 2), sz * (s / 2 - t / 2)) if ax == 0 else (sgn * (s / 2 - t / 2), 0, sz * (s / 2 - t / 2))
                box(name + "_e", sz_, off, m_frame, parent=ob, bevel=0.01)
    return ob


def rope_coil(name, loc, m, r=0.35, turns=4):
    root = empty(name, loc)
    for i in range(turns):
        torus(name + f"_{i}", r - i * 0.015, 0.035, (0, 0, 0.035 + i * 0.06), m, parent=root)
    return root


def lantern(name, loc, m_frame, m_glass, energy=60, color="#ffb357", parent=None):
    root = empty(name, loc, parent)
    box(name + "_top", (0.2, 0.2, 0.05), (0, 0, 0.17), m_frame, parent=root, bevel=0.01)
    box(name + "_bot", (0.22, 0.22, 0.05), (0, 0, -0.17), m_frame, parent=root, bevel=0.01)
    box(name + "_glass", (0.16, 0.16, 0.28), (0, 0, 0), m_glass, parent=root, bevel=0.01)
    torus(name + "_ring", 0.05, 0.012, (0, 0, 0.24), m_frame, rot=(math.pi / 2, 0, 0), parent=root)
    ld = bpy.data.lights.new(name + "_L", "POINT"); ld.energy = energy; ld.color = lin(color); ld.shadow_soft_size = 0.15
    lo = link(bpy.data.objects.new(name + "_L", ld)); lo.parent = root
    return root, lo


# ---------- tokoh ----------
def person(name, loc, rotz=0.0, skin="#9c6a45", shirt="#3d5f8a", pants="#2c2c34", shoes="#2a1c14",
           hair="#1b1b1b", hair_style="short", beard=None, mustache=None, hat=None, hat_color="#1e2a44",
           sarong=None, height=1.0, brows="#2a1a10"):
    """Tokoh kepala bulat ala kartun 3D. Hadap −Y lokal. Kembalikan dict bagian untuk animasi."""
    M = lambda n, c, **k: mat(f"{n}_{c}", c, **k)
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz); root.scale = (height,) * 3
    body = empty(name + "_body", (0, 0, 0), root)
    P = {"root": root, "body": body}
    # kaki (pivot di pinggul)
    for sx, k in ((-1, "L"), (1, "R")):
        hip = empty(f"{name}_hip{k}", (sx * 0.1, 0, 0.47), body)
        cyl(f"{name}_leg{k}", 0.075, 0.42, (0, 0, -0.21), M("pants", pants), parent=hip)
        sphere(f"{name}_shoe{k}", 0.085, (0, -0.04, -0.43), M("shoe", shoes, rough=0.4), scale=(1, 1.4, 0.6), parent=hip)
        P["hip" + k] = hip
    if sarong:
        cyl(name + "_sarong", 0.22, 0.5, (0, 0, 0.28), mat_textured(f"sarong_{sarong}", sarong, "#3a1d12", "cloth", 9), r2=0.2, parent=body)
    torso = sphere(name + "_torso", 1.0, (0, 0, 0.72), M("shirt", shirt), scale=(0.25, 0.19, 0.31), seg=32, parent=body)
    sphere(name + "_collar", 1.0, (0, -0.02, 0.97), M("shirt", shirt), scale=(0.13, 0.11, 0.05), parent=body)
    P["torso"] = torso
    for sx, k in ((-1, "L"), (1, "R")):
        sh = empty(f"{name}_sh{k}", (sx * 0.27, 0, 0.93), body)
        cyl(f"{name}_arm{k}", 0.062, 0.42, (0, 0, -0.2), M("shirt", shirt), parent=sh)
        sphere(f"{name}_hand{k}", 0.072, (0, 0, -0.44), M("skin", skin, rough=0.5), parent=sh)
        P["sh" + k] = sh
    neck = empty(name + "_neck", (0, 0, 0.98), body); P["neck"] = neck
    head = sphere(name + "_head", 0.34, (0, 0, 0.34), M("skin", skin, rough=0.5), seg=32, parent=neck); P["head"] = head
    for sx in (-1, 1):
        sphere(f"{name}_ear", 0.07, (sx * 0.33, 0.02, 0), M("skin", skin, rough=0.5), scale=(0.6, 1, 1), parent=head)
    eyes = []
    for sx in (-1, 1):
        e = empty(f"{name}_eye", (sx * 0.125, -0.28, 0.06), head)
        sphere(f"{name}_scl", 0.1, (0, 0, 0), mat("sclera", "#f7f3ea", rough=0.3), scale=(0.95, 0.45, 1.1), parent=e)
        sphere(f"{name}_pup", 0.055, (0, -0.04, -0.01), mat("pupil", "#15100c", rough=0.2), scale=(1, 0.5, 1.1), parent=e)
        sphere(f"{name}_hl", 0.016, (0.018 * sx, -0.06, 0.03), mat("hilite", "#ffffff", emit="#ffffff", strength=2), parent=e)
        box(f"{name}_brow", (0.12, 0.025, 0.03), (0, -0.01, 0.15), M("brow", brows), rot=(0, sx * -0.18, 0), parent=e, bevel=0.01)
        eyes.append(e)
    P["eyes"] = eyes
    sphere(name + "_nose", 0.055, (0, -0.335, -0.06), M("skin", skin, rough=0.5), scale=(1, 0.8, 0.9), parent=head)
    mouth = sphere(name + "_mouth", 0.06, (0, -0.31, -0.17), mat("mouth", "#4a1f1a", rough=0.5), scale=(1, 0.25, 0.3), parent=head)
    P["mouth"] = mouth
    if hair_style == "short":
        sphere(name + "_hair", 0.355, (0, 0.01, 0.02), M("hair", hair, rough=0.8), seg=32, parent=head,
               cut=lambda c: c.z < -0.02 or (c.y < -0.12 and c.z < 0.2))
    elif hair_style == "bun":
        sphere(name + "_hair", 0.355, (0, 0.01, 0.02), M("hair", hair, rough=0.8), seg=32, parent=head,
               cut=lambda c: c.z < -0.08 or (c.y < -0.15 and c.z < 0.17))
        sphere(name + "_bun", 0.13, (0, 0.25, 0.12), M("hair", hair, rough=0.8), parent=head)
    elif hair_style == "side":  # botak atas, rambut samping (tua)
        sphere(name + "_hair", 0.36, (0, 0.03, 0), M("hair", hair, rough=0.9), seg=32, parent=head,
               cut=lambda c: c.z > 0.12 or c.z < -0.15 or c.y < -0.05)
    if beard:
        sphere(name + "_beard", 0.24, (0, -0.17, -0.2), M("beard", beard, rough=0.9), scale=(1.15, 0.85, 0.75), parent=head,
               cut=lambda c: c.z > 0.09)
    if mustache:
        for sx in (-1, 1):
            sphere(name + "_mus", 0.06, (sx * 0.055, -0.33, -0.12), M("beard", mustache, rough=0.9), scale=(1.4, 0.5, 0.55), parent=head)
    if hat == "captain":
        cap = cyl(name + "_cap", 0.31, 0.13, (0, 0.02, 0.29), M("hat", hat_color), parent=head)
        cyl(name + "_capTop", 0.34, 0.07, (0, 0.03, 0.37), M("hat", hat_color), parent=head)
        sphere(name + "_visor", 1.0, (0, -0.24, 0.235), mat("visor", "#111111", rough=0.25), scale=(0.24, 0.2, 0.025), parent=head, cut=lambda c: c.y > 0.05)
        torus(name + "_band", 0.315, 0.012, (0, 0.02, 0.25), mat("gold", "#d8a93a", rough=0.3, metal=0.8), parent=head)
    elif hat == "straw":
        cyl(name + "_brim", 0.5, 0.03, (0, 0, 0.27), mat_textured("straw", "#d9b56a", "#b48a42", "cloth", 30), parent=head)
        cyl(name + "_crown", 0.26, 0.16, (0, 0, 0.35), mat_textured("straw", "#d9b56a", "#b48a42", "cloth", 30), r2=0.22, parent=head)
    elif hat == "peci":
        cyl(name + "_peci", 0.3, 0.16, (0, 0.01, 0.27), M("hat", hat_color, rough=0.8), parent=head)
    return P


def blink(P, frames):
    for e in P["eyes"]:
        for f in frames:
            for df, s in ((-1, 1.0), (1, 0.1), (3, 0.1), (5, 1.0)):
                e.scale = (1, 1, s); e.keyframe_insert("scale", frame=f + df)


def walk(P, f0, f1, p0, p1, step=10, swing=0.45):
    r = P["root"]; r.location = p0; r.keyframe_insert("location", frame=f0)
    r.location = p1; r.keyframe_insert("location", frame=f1)
    for fc in r.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    f = f0; s = 1
    while f <= f1:
        for k, sg in (("hipL", 1), ("hipR", -1), ("shR", 0.7), ("shL", -0.7)):
            P[k].rotation_euler = (s * sg * swing, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f)
        P["body"].location = (0, 0, 0.03 if s > 0 else 0.0); P["body"].keyframe_insert("location", frame=f)
        f += step; s = -s
    for k in ("hipL", "hipR", "shR", "shL"):
        P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 4)


def key(ob, path, frame, value, interp=None):
    setattr(ob, path, value) if not isinstance(path, tuple) else None
    ob.keyframe_insert(path, frame=frame)


# ---------- kamera & render ----------
def camera(name, loc, target, lens=35, dof=None):
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 5000
    ob = link(bpy.data.objects.new(name, cd)); ob.location = loc
    t = empty(name + "_tgt", target)
    c = ob.constraints.new("TRACK_TO"); c.target = t; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    if dof:
        cd.dof.use_dof = True; cd.dof.focus_object = dof[0]; cd.dof.aperture_fstop = dof[1]
    return ob, t


def move(ob, keys, ease="BEZIER"):
    """keys = [(frame, (x,y,z)), ...] untuk lokasi."""
    for f, p in keys:
        ob.location = p; ob.keyframe_insert("location", frame=f)
    if ob.animation_data:
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = ease


def setup_render(res=(1920, 1080), fps=24, samples=48, frames=(1, 240)):
    s = bpy.context.scene
    s.render.engine = "BLENDER_EEVEE_NEXT"
    s.render.resolution_x, s.render.resolution_y = res
    s.render.fps = fps; s.frame_start, s.frame_end = frames
    e = s.eevee
    e.taa_render_samples = samples
    for a, v in (("use_shadows", True), ("shadow_ray_count", 2), ("shadow_step_count", 8),
                 ("volumetric_end", 3000.0), ("volumetric_tile_size", "8"), ("use_volumetric_shadows", True),
                 ("fast_gi_method", "GLOBAL_ILLUMINATION"), ("use_gtao", True), ("shadow_pool_size", "1024")):
        try: setattr(e, a, v)
        except Exception: pass
    vs = s.view_settings
    try:
        vs.view_transform = "AgX"; vs.look = "AgX - Punchy"
    except Exception:
        try: vs.look = "Punchy"
        except Exception: pass
    return s


def bloom(strength=0.6, threshold=1.0, size=0.6):
    s = bpy.context.scene; s.use_nodes = True
    try: s.render.compositor_device = "CPU"   # bloom hilang bila compositor jalan di GPU Vulkan
    except Exception: pass
    nt = s.node_tree; N = nt.nodes
    rl = N.get("Render Layers") or N.new("CompositorNodeRLayers")
    comp = N.get("Composite") or N.new("CompositorNodeComposite")
    g = N.new("CompositorNodeGlare")
    try: g.glare_type = "BLOOM"
    except Exception: g.glare_type = "FOG_GLOW"
    for a, v in (("quality", "MEDIUM"), ("threshold", threshold), ("size", 7), ("mix", -0.6)):
        try: setattr(g, a, v)
        except Exception: pass
    setin(g, "Threshold", threshold); setin(g, "Strength", strength); setin(g, "Size", size)
    nt.links.new(rl.outputs["Image"], g.inputs["Image"]); nt.links.new(g.outputs["Image"], comp.inputs["Image"])
    return g


# ---------- kamera rig (dipindah dari adegan Loudon, 2026-11-12) ----------
# Short 9:16 di HP panjang (iPhone 14 Pro 19,5:9 dsb.) diperbesar YouTube sampai penuh layar → kiri-kanan terpotong
# ±50–100 px dari 1080. Kamera potret dibuat 10% lebih lebar supaya isi yang dibingkai tetap di tengah (2026-11-17).
# Video yang sudah jadi mengunci 1.0 di umum.py-nya agar render ulang sebagian tetap cocok dengan shot lama.
POTRET_LEBAR = 1.10
def kamera(name, loc, target, lens, roll=0.0, parent=None, target_parent=None, dof=None, goyang=0.004):
    """Rig: badan kamera menjejak target, kamera anak untuk roll & getar tangan (noise). Kembalikan (cam, rig, target)."""
    rig = empty(name + "_rig", loc, parent)
    tg = empty(name + "_tgt", target, target_parent)
    c = rig.constraints.new("TRACK_TO"); c.target = tg; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    cd = bpy.data.cameras.new(name); cd.lens = lens; cd.clip_end = 6000; cd.sensor_width = 36
    r = bpy.context.scene.render
    if r.resolution_y > r.resolution_x:
        cd.sensor_width = 36 * POTRET_LEBAR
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
    """keys = [(frame, (x,y,z)), ...], ease otomatis."""
    for f, p in keys:
        ob.location = p; ob.keyframe_insert("location", frame=f)
    for fc in ob.animation_data.action.fcurves:
        if fc.data_path == "location":
            for k in fc.keyframe_points: k.interpolation = "BEZIER"; k.handle_left_type = k.handle_right_type = "AUTO_CLAMPED"


# ---------- daftar shot untuk QA ----------
def simpan_shots(folder, shots, akhir_detik, fps):
    """Tulis <folder>/shots.json: batas shot yang benar-benar dirender, dibaca tools/b3d/lembar_qa.py --shots.
    shots = [(id, detik_mulai, ...), ...] berurutan; frame 1-based (sama dengan f_NNNN.png)."""
    import json, os
    F = lambda s: int(round(s * fps)) + 1
    out = []
    for i, sh in enumerate(shots):
        e = shots[i + 1][1] if i + 1 < len(shots) else akhir_detik
        out.append({"id": str(sh[0]), "mulai": F(sh[1]), "selesai": F(e) - 1, "detik": [round(sh[1], 3), round(e, 3)]})
        if len(sh) > 2 and isinstance(sh[2], str):
            out[-1]["set"] = sh[2]                       # set/adegan Blender yang merender shot ini (lembar_qa --set)
    os.makedirs(folder, exist_ok=True)
    tmp = os.path.join(folder, f".shots.{os.getpid()}.json")       # tulis-lalu-ganti: aman bila beberapa job paralel menulis
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump({"fps": fps, "akhir": F(akhir_detik) - 1, "shots": out}, fh, indent=2)
    os.replace(tmp, os.path.join(folder, "shots.json"))
