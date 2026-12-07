"""Tokoh kartun ekspresif (rig v2, 2026-11-13) untuk Blender 4.5.

Beda dari kit.person (v1, kaku): kelopak mata + pupil yang bisa melirik, alis yang naik/turun/miring, mulut dengan
shape key (senyum, sedih, buka, o, meringis), siku & lutut, tulang punggung, garis tepi kartun (inverted hull),
gerak diam yang tidak monoton (napas + noise), dan pose ber-ease dengan overshoot.

Arah: tokoh menghadap −Y lokal. Satuan: tinggi ±1,66 (kepala besar, gaya Feedz-ish tapi milik sendiri).

Pakai:
    from tokoh import tokoh, ekspresi, lihat, pose, kedip_acak, hidup, kaget, outline_objek
    P = tokoh("Kapten", (0,0,0), rotz=0, kulit="#e3b391", baju="#1f2b45", topi="captain", ...)
    ekspresi(P, 40, "khawatir"); lihat(P, 40, yaw=0.5); pose(P, 50, shR=(-1.2, 0.2, 0), elR=0.8)
"""
import bpy, bmesh, math, random
from mathutils import Vector
from kit import mat, mat_textured, lin, link, empty, sphere, cyl, torus, box

# ---------- garis tepi ----------
def _outline_mat():
    m = bpy.data.materials.get("garis_tepi")
    if m: return m
    m = bpy.data.materials.new("garis_tepi"); m.use_nodes = True
    N = m.node_tree.nodes; N.clear()
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*lin("#1c130d"), 1); em.inputs["Strength"].default_value = 1.0
    out = N.new("ShaderNodeOutputMaterial"); m.node_tree.links.new(em.outputs[0], out.inputs[0])
    m.use_backface_culling = True
    try: m.use_backface_culling_shadow = True
    except Exception: pass
    return m


def outline_objek(objs, tebal=0.012):
    """Inverted hull: tebal = lebar garis dalam satuan dunia."""
    bpy.context.view_layer.update()
    om = _outline_mat()
    for ob in objs:
        if ob.type != "MESH" or not ob.data.materials: continue
        if any(md.name == "garis" for md in ob.modifiers): continue
        sc = ob.matrix_world.to_scale(); s = max(abs(sc.x), abs(sc.y), abs(sc.z)) or 1
        if om.name not in [m.name for m in ob.data.materials if m]: ob.data.materials.append(om)
        md = ob.modifiers.new("garis", "SOLIDIFY")
        md.thickness = tebal / s; md.offset = 1.0; md.use_flip_normals = True; md.use_rim = False
        md.material_offset = len(ob.data.materials) - 1
        md.use_quality_normals = True


# ---------- bagian wajah ----------
def _mouth_outline(w, s, op, p=0.8, th=0.012, K=12):
    """Kontur mulut di bidang x-z (titik atas kiri→kanan lalu bawah kanan→kiri). s>0 senyum, s<0 sedih, op = bukaan."""
    top, bot = [], []
    for i in range(K + 1):
        u = -1 + 2 * i / K; x = u * w
        f = max(0.0, 1 - u * u) ** p
        zc = s * (u * u - 0.45) * 0.03
        top.append((x, zc + th / 2 * f + op * 0.35 * f))
        bot.append((x, zc - th / 2 * f - op * f))
    return top + bot[::-1][1:-1]


MOUTHS = {  # nama: (setengah lebar, senyum, bukaan, kotak)
    "netral": (0.050, 0.25, 0.0, 0.8),
    "senyum": (0.068, 1.00, 0.006, 0.8),
    "sedih": (0.045, -0.90, 0.0, 0.8),
    "buka": (0.045, -0.35, 0.065, 0.7),
    "o": (0.026, 0.0, 0.05, 0.6),
    "meringis": (0.072, -0.25, 0.022, 0.18),
}


def _mouth(name, head, R, zc, m):
    """Mesh mulut menempel di permukaan kepala (bola jari-jari R), dengan shape key per bentuk."""
    base = _mouth_outline(*_mw("netral"))
    bm = bmesh.new()
    vs = [bm.verts.new(_on_sphere(x, z + zc, R)) for x, z in base]
    bm.faces.new(vs)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(name, me)); ob.parent = head; ob.data.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    ob.shape_key_add(name="Basis")
    for k in MOUTHS:
        if k == "netral": continue
        sk = ob.shape_key_add(name=k, from_mix=False)
        for i, (x, z) in enumerate(_mouth_outline(*_mw(k))):
            sk.data[i].co = _on_sphere(x, z + zc, R)
    return ob


def _mw(k):
    w, s, op, p = MOUTHS[k]; return (w, s, op, p)


def _on_sphere(x, z, R, lift=0.006):
    y = -math.sqrt(max(1e-6, R * R - x * x - z * z)) - lift
    return (x, y, z)


def _brow(name, parent, loc, m, w=0.075, arch=0.018, r=0.019):
    bm = bmesh.new(); rings = []; n = 9; seg = 8
    for i in range(n):
        u = -1 + 2 * i / (n - 1); c = Vector((u * w, 0, arch * (1 - u * u)))
        rr = r * (0.55 + 0.45 * (1 - abs(u)) ** 0.5)
        rings.append([bm.verts.new(c + Vector((0, rr * math.cos(2 * math.pi * j / seg), rr * math.sin(2 * math.pi * j / seg)))) for j in range(seg)])
    for i in range(n - 1):
        for j in range(seg):
            bm.faces.new((rings[i][j], rings[i + 1][j], rings[i + 1][(j + 1) % seg], rings[i][(j + 1) % seg]))
    bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    piv = empty(name + "_piv", loc, parent)
    ob = link(bpy.data.objects.new(name, me)); ob.parent = piv; ob.data.materials.append(m)
    for p in me.polygons: p.use_smooth = True
    return piv


# ---------- tokoh ----------
def tokoh(name, loc, rotz=0.0, kulit="#9c6a45", baju="#3d5f8a", celana="#2c2c34", sepatu="#2a1c14",
          rambut="#1b1b1b", gaya_rambut="short", jenggot=None, kumis=None, topi=None, warna_topi="#1e2a44",
          sarung=None, tinggi=1.0, alis=None, pipi=None, garis=0.011, seed=1, mulus=False, halus=False):
    M = lambda n, c, **k: mat(f"{n}_{c}", c, **k)
    SK = M("kulit", kulit, rough=0.55)
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz); root.scale = (tinggi,) * 3
    body = empty(name + "_body", (0, 0, 0), root)
    P = {"name": name, "root": root, "body": body, "rand": random.Random(seed), "_state": {}, "parts": [], "mulus": mulus, "halus": halus}
    add = lambda ob: (P["parts"].append(ob), ob)[1]
    # kaki
    for sx, k in ((-1, "L"), (1, "R")):
        hip = empty(f"{name}_hip{k}", (sx * 0.1, 0, 0.47), body)
        if not mulus: add(cyl(f"{name}_paha{k}", 0.078, 0.24, (0, 0, -0.11), M("celana", celana), parent=hip, bevel=0))
        knee = empty(f"{name}_lutut{k}", (0, 0, -0.22), hip)
        if not mulus: add(cyl(f"{name}_betis{k}", 0.07, 0.22, (0, 0, -0.1), M("celana", celana), r2=0.062, parent=knee, bevel=0))
        add(sphere(f"{name}_sepatu{k}", 0.088, (0, -0.045, -0.215), M("sepatu", sepatu, rough=0.4), scale=(1, 1.45, 0.62), parent=knee))
        P["hip" + k] = hip; P["kn" + k] = knee
    if sarung:
        add(cyl(name + "_sarung", 0.23, 0.46, (0, 0, 0.29), mat_textured(f"sarung_{sarung}", sarung, "#3a1d12", "cloth", 9), r2=0.2, parent=body))
    spine = empty(name + "_spine", (0, 0, 0.5), body); P["spine"] = spine
    if not mulus:
        add(sphere(name + "_torso", 1.0, (0, 0, 0.22), M("baju", baju), scale=(0.25, 0.195, 0.31), seg=32, parent=spine))
        add(sphere(name + "_kerah", 1.0, (0, -0.02, 0.47), M("baju", baju), scale=(0.13, 0.11, 0.05), parent=spine))
    # lengan: bahu → siku → tangan
    for sx, k in ((-1, "L"), (1, "R")):
        sh = empty(f"{name}_sh{k}", (sx * 0.265, 0, 0.43), spine)
        if not mulus: add(sphere(f"{name}_bahu{k}", 0.066, (0, 0, -0.02), M("baju", baju), parent=sh))
        if not mulus: add(cyl(f"{name}_lenganA{k}", 0.066, 0.21, (0, 0, -0.1), M("baju", baju), r2=0.06, parent=sh, bevel=0))
        el = empty(f"{name}_siku{k}", (0, 0, -0.205), sh)
        if not mulus: add(cyl(f"{name}_lenganB{k}", 0.058, 0.19, (0, 0, -0.095), M("baju", baju), r2=0.052, parent=el, bevel=0))
        hand = empty(f"{name}_tangan{k}", (0, 0, -0.2), el)
        add(sphere(f"{name}_telapak{k}", 0.07, (0, 0, -0.045), SK, scale=(0.85, 0.62, 1.0), parent=hand))
        add(sphere(f"{name}_jempol{k}", 0.03, (-sx * 0.05, -0.03, -0.02), SK, scale=(1, 1, 1.3), parent=hand))
        P["sh" + k] = sh; P["el" + k] = el; P["hand" + k] = hand
    neck = empty(name + "_neck", (0, 0, 0.48), spine); P["neck"] = neck
    hidle = empty(name + "_headIdle", (0, 0, 0), neck); P["hidle"] = hidle
    R = 0.34
    head = add(sphere(name + "_head", R, (0, 0, 0.34), SK, seg=40, parent=hidle)); P["head"] = head
    for sx in (-1, 1):
        add(sphere(f"{name}_telinga", 0.07, (sx * 0.33, 0.02, 0), SK, scale=(0.6, 1, 1), parent=head))
    # mata: E (posisi, kedip) → W (melebar) → S (bentuk) → sklera, pupil (Pv berputar), kelopak
    P["eyes"], P["eyeW"], P["pv"], P["lid"] = [], [], [], []
    for sx in (-1, 1):
        E = empty(f"{name}_eye", (sx * 0.122, -0.262, 0.045), head)
        W = empty(f"{name}_eyeW", (0, 0, 0), E)
        S = empty(f"{name}_eyeS", (0, 0, 0), W); S.scale = (0.092, 0.07, 0.108)
        sphere(f"{name}_sklera", 1.0, (0, 0, 0), mat("sklera", "#f8f4ec", rough=0.3), seg=24, parent=S)
        pv = empty(f"{name}_pv", (0, 0, 0), S)
        pu = sphere(f"{name}_pupil", 0.52, (0, -0.74, -0.02), mat("pupil", "#17110c", rough=0.15), scale=(1, 0.62, 1.05), seg=20, parent=pv)
        sphere(f"{name}_kilau", 0.15, (0.2 * -sx + 0.0, -1.06, 0.26), mat("kilau", "#ffffff", emit="#ffffff", strength=1.2), seg=12, parent=pv)
        lid = sphere(f"{name}_kelopak", 1.09, (0, 0, 0), SK, seg=24, parent=S, cut=lambda c: c.z < -0.02)
        torus(f"{name}_bulu", 1.09, 0.07, (0, 0, 0), mat("bulu_mata", "#1c130d"), parent=lid, seg=24)
        lid.rotation_euler = (-1.35, 0, 0)
        P["eyes"].append(E); P["eyeW"].append(W); P["pv"].append(pv); P["lid"].append(lid)
    # alis
    P["brow"] = []
    for sx in (-1, 1):
        P["brow"].append(_brow(f"{name}_alis", head, (sx * 0.125, -0.282, 0.178), M("alis", alis or rambut, rough=0.8)))
    add(sphere(name + "_hidung", 0.058, (0, -0.338, -0.065), SK, scale=(1.05, 0.8, 0.85), parent=head))
    if pipi:
        for sx in (-1, 1):
            sphere(f"{name}_pipi", 0.05, (sx * 0.19, -0.27, -0.09), mat(f"pipi_{pipi}", pipi, rough=0.8), scale=(1.2, 0.4, 0.8), parent=head)
    P["mouth"] = _mouth(name + "_mulut", head, R, -0.165, mat("mulut", "#4a1d18", rough=0.5))
    # rambut & atribut
    H = M("rambut", rambut, rough=0.85)
    if gaya_rambut == "short":
        add(sphere(name + "_rambut", 0.356, (0, 0.012, 0.02), H, seg=40, parent=head, cut=lambda c: c.z < -0.03 or (c.y < -0.1 and c.z < 0.21)))
    elif gaya_rambut == "bun":
        add(sphere(name + "_rambut", 0.356, (0, 0.012, 0.02), H, seg=40, parent=head, cut=lambda c: c.z < -0.1 or (c.y < -0.14 and c.z < 0.19)))
        add(sphere(name + "_sanggul", 0.13, (0, 0.25, 0.1), H, parent=head))
    elif gaya_rambut == "side":
        add(sphere(name + "_rambut", 0.35, (0, 0.025, 0.0), H, seg=40, parent=head, cut=lambda c: c.z > 0.1 or c.z < -0.14 or c.y < 0.02))
    if jenggot:
        add(sphere(name + "_jenggot", 0.22, (0, -0.15, -0.25), M("jenggot", jenggot, rough=0.9), scale=(1.18, 0.85, 0.7), parent=head, cut=lambda c: c.z > -0.03 and abs(c.x) < 0.17))
    if kumis:
        for sx in (-1, 1):
            add(sphere(name + "_kumis", 0.06, (sx * 0.055, -0.33, -0.115), M("jenggot", kumis, rough=0.9), scale=(1.45, 0.5, 0.55), parent=head))
    if topi == "captain":
        add(cyl(name + "_topi", 0.31, 0.13, (0, 0.02, 0.29), M("topi", warna_topi), parent=head))
        add(cyl(name + "_topiAtas", 0.345, 0.075, (0, 0.03, 0.375), M("topi", warna_topi), parent=head))
        add(sphere(name + "_pet", 1.0, (0, -0.235, 0.235), mat("pet", "#121212", rough=0.25), scale=(0.25, 0.21, 0.028), parent=head, cut=lambda c: c.y > 0.05))
        torus(name + "_pita", 0.316, 0.013, (0, 0.02, 0.25), mat("emas", "#d8a93a", rough=0.3, metal=0.8), parent=head)
    elif topi == "straw":
        st = mat_textured("jerami", "#d9b56a", "#b48a42", "cloth", 30)
        add(cyl(name + "_tepi", 0.5, 0.03, (0, 0, 0.27), st, parent=head))
        add(cyl(name + "_mahkota", 0.26, 0.16, (0, 0, 0.35), st, r2=0.22, parent=head))
    elif topi == "peci":
        add(cyl(name + "_peci", 0.3, 0.16, (0, 0.01, 0.27), M("topi", warna_topi, rough=0.8), parent=head))
    if mulus:
        add(_badan_mulus(P, M("baju", baju), M("celana", celana)))
        sabuk = add(torus(name + "_sabuk", 0.198, 0.024, (0, 0, 0.452), mat("sabuk", "#2a1a10", rough=0.45), parent=body, seg=40))
        sabuk.scale = (1, 0.8, 0.9)
    if garis: outline_objek(P["parts"], garis * tinggi)
    # nilai awal kontrol
    P["_state"] = dict(NETRAL_POSE)
    P["_expr"] = dict(EXPR["netral"])
    _apply_expr(P, EXPR["netral"])
    return P


# ---------- badan mulus (rig v3, 2026-11-21) ----------
_K = 0.78   # metaball kekakuan 10, ambang 0,6: permukaan di 0,78 × jari-jari pengaruh (dikalibrasi di Blender 4.5)


def _nol():
    o = bpy.data.objects.get("_nol_dunia")
    return o or empty("_nol_dunia", (0, 0, 0))


def _seg_dist(p, a, b):
    ab = b - a; t = max(0.0, min(1.0, (p - a).dot(ab) / max(1e-9, ab.length_squared)))
    return (p - (a + ab * t)).length


def _badan_mulus(P, m_baju, m_celana, res=0.008, halus=24):
    """Badan + lengan + kaki sebagai SATU kulit (metaball → mesh) yang melentur di bahu/siku/pinggul/lutut.
    Kulit dibangun dalam pose-A (lengan & kaki terbuka supaya tidak menyatu), lalu tiap tulang armatur mengikuti
    empty v2 lewat Child Of → semua fungsi gerak lama (pose, jalan, lihat, kaget, hidup) tetap berlaku tanpa diubah.
    Kulit & armatur jadi anak root (ikut sembunyi per shot & cek tabrakan) tapi dikunci ke titik nol dunia (Copy Transforms)."""
    import numpy as np
    name, s = P["name"], P["root"].scale.x
    simpan = {k: tuple(P[k].rotation_euler) for k in ("shL", "shR", "hipL", "hipR")}
    for sx, k in ((-1, "L"), (1, "R")):                       # pose-A
        P["sh" + k].rotation_euler = (0, -sx * 0.8, 0)
        P["hip" + k].rotation_euler = (0, -sx * 0.2, 0)
    bpy.context.view_layer.update()
    W = lambda ob, v=(0, 0, 0): ob.matrix_world @ Vector(v)
    J = {}
    for k in "LR":
        J["hip" + k] = W(P["hip" + k]); J["kn" + k] = W(P["kn" + k]); J["ank" + k] = W(P["kn" + k], (0, 0, -0.2))
        J["sh" + k] = W(P["sh" + k], (0, 0, -0.015)); J["el" + k] = W(P["el" + k]); J["wr" + k] = W(P["hand" + k], (0, 0, 0.015))
    rot = P["spine"].matrix_world.to_quaternion()
    # --- metaball
    mb = bpy.data.metaballs.new(name + "_kulitMB"); mb.resolution = mb.render_resolution = res * s; mb.threshold = 0.6
    mbo = link(bpy.data.objects.new(name + "_kulitMB", mb))
    def ell(c, ext, q=rot):
        e = mb.elements.new(type="ELLIPSOID"); e.co = c; e.radius = 0.3 * s; e.stiffness = 10
        e.size_x, e.size_y, e.size_z = (x / (_K * 0.3) for x in ext); e.rotation = q
    def cap(a, b, r):
        d = b - a; e = mb.elements.new(type="CAPSULE"); e.co = (a + b) / 2; e.radius = r * s / _K; e.stiffness = 10
        e.size_x = d.length / 2; e.rotation = Vector((1, 0, 0)).rotation_difference(d)
    ell(W(P["spine"], (0, 0, 0.22)), (0.245, 0.19, 0.30))                 # dada-perut
    ell(W(P["body"], (0, 0, 0.47)), (0.2, 0.16, 0.12), P["body"].matrix_world.to_quaternion())   # panggul
    ell(W(P["spine"], (0, -0.01, 0.46)), (0.12, 0.1, 0.06))               # kerah
    for k in "LR":
        e = mb.elements.new(type="BALL"); e.co = W(P["sh" + k], (0, 0, -0.02)); e.radius = 0.07 * s / _K; e.stiffness = 10
        cap(J["sh" + k], J["el" + k], 0.062); cap(J["el" + k], J["wr" + k], 0.055)
        cap(J["hip" + k], J["kn" + k], 0.08); cap(J["kn" + k], J["ank" + k], 0.068)
    bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(mbo.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    me.name = name + "_kulit"; bpy.data.objects.remove(mbo); bpy.data.metaballs.remove(mb)
    bm = bmesh.new(); bm.from_mesh(me)                        # buang riak kecil metaball (sumber bercak garis tepi)
    for _ in range(4): bmesh.ops.smooth_vert(bm, verts=bm.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(name + "_kulit", me))
    for pg in me.polygons: pg.use_smooth = True
    ob.data.materials.append(m_baju); ob.data.materials.append(m_celana)
    # --- tulang: (nama, empty, a, b, jari-jari)
    seg = [("panggul", P["body"], W(P["body"], (-0.1, 0, 0.47)), W(P["body"], (0.1, 0, 0.47)), 0.14),
           ("badan", P["spine"], W(P["spine"]), W(P["spine"], (0, 0, 0.42)), 0.22),
           ("leher", P["neck"], W(P["neck"], (0, 0, -0.04)), W(P["neck"], (0, 0, 0.06)), 0.08)]
    for k in "LR":
        seg += [("paha" + k, P["hip" + k], J["hip" + k], J["kn" + k], 0.08), ("betis" + k, P["kn" + k], J["kn" + k], J["ank" + k], 0.068),
                ("lenganA" + k, P["sh" + k], J["sh" + k], J["el" + k], 0.062), ("lenganB" + k, P["el" + k], J["el" + k], J["wr" + k], 0.055)]
    nv, nb = len(me.vertices), len(seg)
    Wt = np.zeros((nv, nb))
    for i, v in enumerate(me.vertices):
        Wt[i, min(range(nb), key=lambda j: _seg_dist(v.co, seg[j][2], seg[j][3]) - seg[j][4] * s)] = 1.0
    ed = np.array([e.vertices[:] for e in me.edges]); deg = np.bincount(ed.ravel(), minlength=nv).astype(float)[:, None]
    for _ in range(halus):                                    # haluskan bobot lewat sambungan mesh: sendi melentur lembut
        acc = np.zeros_like(Wt); np.add.at(acc, ed[:, 0], Wt[ed[:, 1]]); np.add.at(acc, ed[:, 1], Wt[ed[:, 0]])
        Wt = 0.5 * Wt + 0.5 * acc / np.maximum(deg, 1)
    Wt[Wt < 0.01] = 0; Wt /= Wt.sum(1, keepdims=True)
    for j, sg in enumerate(seg):
        vg = ob.vertex_groups.new(name=sg[0])
        for i in np.nonzero(Wt[:, j])[0]: vg.add([int(i)], float(Wt[i, j]), "REPLACE")
    # bahan: kaki & bagian bawah panggul = celana
    inv = P["body"].matrix_world.inverted(); dom = Wt.argmax(1)
    for pg in me.polygons:
        b = seg[np.bincount(dom[list(pg.vertices)]).argmax()][0]
        pg.material_index = 1 if (b.startswith(("paha", "betis")) or (b in ("panggul", "badan") and (inv @ pg.center).z / 1 < 0.45 * 1)) else 0
    # --- armatur
    ad = bpy.data.armatures.new(name + "_rig3"); arm = link(bpy.data.objects.new(name + "_rig3", ad))
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
    for sg in seg:
        eb = ad.edit_bones.new(sg[0]); eb.head = sg[2]; eb.tail = sg[3] if (sg[3] - sg[2]).length > 1e-4 else sg[2] + Vector((0, 0, 0.05))
    bpy.ops.object.mode_set(mode="OBJECT")
    for sg in seg:
        c = arm.pose.bones[sg[0]].constraints.new("CHILD_OF"); c.target = sg[1]
        c.inverse_matrix = sg[1].matrix_world.inverted()
    md = ob.modifiers.new("rig3", "ARMATURE"); md.object = arm; md.use_deform_preserve_volume = True
    cs = ob.modifiers.new("rapikan", "CORRECTIVE_SMOOTH")      # kulit di sendi yang menekuk tidak kusut
    cs.iterations = 10; cs.factor = 0.5; cs.rest_source = "ORCO"; cs.smooth_type = "LENGTH_WEIGHTED"
    nol = _nol()
    for o in (arm, ob):
        o.parent = P["root"]; c = o.constraints.new("COPY_TRANSFORMS"); c.target = nol
    for k, v in simpan.items(): P[k].rotation_euler = v
    bpy.context.view_layer.update()
    P["kulit"], P["rig3"] = ob, arm
    return ob


# ---------- tokoh dari model jadi (image-to-3D, 2026-11-21) ----------
def tokoh_model(name, loc, model_blend, sendi, rotz=0.0, tinggi=1.0, seed=1, garis=0.0, halus=20, buka=0.2):
    """Tokoh dari model mesh jadi (mis. desain Codex → TRELLIS.2 → uji/tokoh-codex/model/siapkan.py: objek "model", tinggi 1,66,
    kaki z=0, menghadap −Y, pose-A). sendi = JSON (x,z) sisi kiri: leher, kepala_atas, bahu, siku, pergelangan, ujung_jari, pinggul,
    lutut, mata_kaki. Dibangun dengan kerangka empty yang SAMA dengan tokoh() → pose/jalan/lihat/kaget/hidup berlaku apa adanya
    (nilai 0 = lengan turun, terbuka `buka` rad agar tangan tidak menembus pinggul lebar). Bobot kulit otomatis (segmen terdekat + dihaluskan lewat sambungan mesh). Wajah belum bisa berekspresi."""
    import json, numpy as np
    from mathutils import Matrix
    S = json.load(open(sendi)) if isinstance(sendi, str) else sendi
    with bpy.data.libraries.load(model_blend, link=False) as (src, dst):
        dst.objects = ["model"]
    ob = link(dst.objects[0]); ob.name = name + "_kulit"; me = ob.data
    V = np.array([v.co[:] for v in me.vertices])
    def yt(x, z, r=0.035):
        m = (np.abs(V[:, 0] - x) < r) & (np.abs(V[:, 2] - z) < r)
        return float((V[m, 1].min() + V[m, 1].max()) / 2) if m.sum() > 3 else 0.0
    J = {}
    for sx, k in ((-1, "L"), (1, "R")):
        for n in ("bahu", "siku", "pergelangan", "ujung_jari", "pinggul", "lutut", "mata_kaki"):
            x = sx * abs(S[n][0]); z = S[n][1]; J[n + k] = Vector((x, yt(x, z), z))
        a = J["mata_kaki" + k]; m = (np.abs(V[:, 0] - a.x) < 0.07) & (V[:, 2] < a.z + 0.02)
        J["jari_kaki" + k] = Vector((a.x, float(V[m, 1].min()) + 0.03, 0.04)) if m.sum() else a + Vector((0, -0.12, -0.04))
    J["leher"] = Vector((0, yt(0, S["leher"][1], 0.05), S["leher"][1])); J["kepala_atas"] = Vector((0, J["leher"].y, S["kepala_atas"][1]))
    pz = J["pinggulL"].z + 0.03; J["panggul"] = Vector((0, yt(0, pz, 0.05), pz))
    # --- kerangka empty (urutan & nama sama dengan tokoh())
    root = empty(name, (0, 0, 0)); body = empty(name + "_body", (0, 0, 0), root)
    P = {"name": name, "root": root, "body": body, "rand": random.Random(seed), "parts": [ob], "mulus": True,
         "eyes": [], "eyeW": [], "pv": [], "lid": [], "brow": [], "mouth": None}
    spine = empty(name + "_spine", J["panggul"], body); P["spine"] = spine
    neck = empty(name + "_neck", J["leher"] - J["panggul"], spine); P["neck"] = neck
    P["hidle"] = empty(name + "_headIdle", (0, 0, 0), neck)
    sudut = {}
    for sx, k in ((-1, "L"), (1, "R")):
        hip = empty(f"{name}_hip{k}", J["pinggul" + k], body); P["hip" + k] = hip
        P["kn" + k] = empty(f"{name}_lutut{k}", J["lutut" + k] - J["pinggul" + k], hip)
        d = J["siku" + k] - J["bahu" + k]; sudut[k] = math.atan2(abs(d.x), -d.z) - buka   # pose-A → netral sedikit terbuka (`buka`)
        sh = empty(f"{name}_sh{k}", J["bahu" + k] - J["panggul"], spine); sh.rotation_euler = (0, -sx * sudut[k], 0); P["sh" + k] = sh
        bpy.context.view_layer.update()
        el = empty(f"{name}_siku{k}", sh.matrix_world.inverted() @ J["siku" + k], sh); P["el" + k] = el
        bpy.context.view_layer.update()
        P["hand" + k] = empty(f"{name}_tangan{k}", el.matrix_world.inverted() @ J["pergelangan" + k], el)
    bpy.context.view_layer.update()
    # --- tulang & bobot
    up = Vector((0, 0, 1))
    seg = [("kepala", P["hidle"], J["leher"] + up * 0.06, J["kepala_atas"], 0.2),
           ("leher", neck, J["leher"] - up * 0.04, J["leher"] + up * 0.04, 0.08),
           ("badan", spine, J["panggul"] + up * 0.06, J["leher"] - up * 0.03, 0.2),
           ("panggul", body, J["pinggulL"], J["pinggulR"], 0.13)]
    for k in "LR":
        seg += [("paha" + k, P["hip" + k], J["pinggul" + k], J["lutut" + k], 0.085),
                ("betis" + k, P["kn" + k], J["lutut" + k], J["mata_kaki" + k], 0.07),
                ("kaki" + k, P["kn" + k], J["mata_kaki" + k], J["jari_kaki" + k], 0.06),
                ("lenganA" + k, P["sh" + k], J["bahu" + k], J["siku" + k], 0.065),
                ("lenganB" + k, P["el" + k], J["siku" + k], J["pergelangan" + k], 0.055),
                ("tangan" + k, P["hand" + k], J["pergelangan" + k], J["ujung_jari" + k], 0.05)]
    nv, nb = len(me.vertices), len(seg)
    A = np.array([sg[2][:] for sg in seg]); B = np.array([sg[3][:] for sg in seg]); R = np.array([sg[4] for sg in seg])
    AB = B - A; L2 = np.maximum((AB ** 2).sum(1), 1e-9)
    t = np.clip(np.einsum("vbk,bk->vb", V[:, None, :] - A[None], AB) / L2, 0, 1)
    dist = np.linalg.norm(V[:, None, :] - (A[None] + t[..., None] * AB[None]), axis=2) - R[None]
    Wt = np.zeros((nv, nb)); Wt[np.arange(nv), dist.argmin(1)] = 1.0
    ed = np.array([e.vertices[:] for e in me.edges]); deg = np.bincount(ed.ravel(), minlength=nv).astype(float)[:, None]
    for _ in range(halus):
        acc = np.zeros_like(Wt); np.add.at(acc, ed[:, 0], Wt[ed[:, 1]]); np.add.at(acc, ed[:, 1], Wt[ed[:, 0]])
        Wt = 0.5 * Wt + 0.5 * acc / np.maximum(deg, 1)
    from mathutils import kdtree                       # titik berdekatan (jahitan UV yang tidak tersatukan) wajib berbobot sama → tidak retak
    kd = kdtree.KDTree(nv)
    for i, v in enumerate(me.vertices): kd.insert(v.co, i)
    kd.balance()
    W2 = Wt.copy()
    for i, v in enumerate(me.vertices):
        dekat = [j for _, j, _ in kd.find_range(v.co, 0.002)]
        if len(dekat) > 1: W2[i] = Wt[dekat].mean(0)
    Wt = W2
    Wt[Wt < 0.01] = 0; Wt /= np.maximum(Wt.sum(1, keepdims=True), 1e-9)
    for j, sg in enumerate(seg):
        vg = ob.vertex_groups.new(name=sg[0]); idx = np.nonzero(Wt[:, j])[0]
        for i in idx: vg.add([int(i)], float(Wt[i, j]), "REPLACE")
    ad = bpy.data.armatures.new(name + "_rig3"); arm = link(bpy.data.objects.new(name + "_rig3", ad))
    bpy.context.view_layer.objects.active = arm; bpy.ops.object.mode_set(mode="EDIT")
    for sg in seg:
        eb = ad.edit_bones.new(sg[0]); eb.head = sg[2]; eb.tail = sg[3] if (sg[3] - sg[2]).length > 1e-4 else sg[2] + up * 0.05
    bpy.ops.object.mode_set(mode="OBJECT")
    for sg in seg:
        c = arm.pose.bones[sg[0]].constraints.new("CHILD_OF"); c.target = sg[1]; c.inverse_matrix = sg[1].matrix_world.inverted()
    md = ob.modifiers.new("rig3", "ARMATURE"); md.object = arm; md.use_deform_preserve_volume = True
    cs = ob.modifiers.new("rapikan", "CORRECTIVE_SMOOTH"); cs.iterations = 6; cs.factor = 0.5; cs.rest_source = "ORCO"
    nol = _nol()
    for o in (arm, ob):
        o.parent = root; c = o.constraints.new("COPY_TRANSFORMS"); c.target = nol
    for k in "LR": P["sh" + k].rotation_euler = (0, 0, 0)          # nilai 0 = lengan turun (pose netral API)
    root.location = loc; root.rotation_euler = (0, 0, rotz); root.scale = (tinggi,) * 3
    bpy.context.view_layer.update()
    if garis: outline_objek([ob], garis * tinggi)
    P["_state"] = dict(NETRAL_POSE); P["_expr"] = dict(EXPR["netral"])
    P["kulit"], P["rig3"], P["sudut_A"] = ob, arm, sudut
    return P


# ---------- ekspresi ----------
EXPR = {  # alis_naik, alis_miring(+ = dalam naik), kelopak (rot x), mata (skala), mulut {shape: nilai}
    "netral":   dict(an=0.0, am=0.0, kl=-1.30, mt=1.0, mu={}),
    "senyum":   dict(an=0.006, am=0.05, kl=-1.15, mt=1.0, mu={"senyum": 1.0}),
    "khawatir": dict(an=0.014, am=0.55, kl=-1.25, mt=1.04, mu={"sedih": 0.7}),
    "takut":    dict(an=0.03, am=0.6, kl=-1.55, mt=1.18, mu={"buka": 0.8}),
    "kaget":    dict(an=0.04, am=0.1, kl=-1.6, mt=1.22, mu={"o": 1.0}),
    "jijik":    dict(an=-0.01, am=-0.35, kl=-0.75, mt=0.95, mu={"meringis": 0.6, "sedih": 0.4}),
    "tegang":   dict(an=-0.014, am=-0.5, kl=-0.95, mt=1.0, mu={"sedih": 0.3}),
    "fokus":    dict(an=-0.008, am=-0.3, kl=-1.0, mt=1.0, mu={}),
    "meringis": dict(an=-0.02, am=-0.45, kl=1.45, mt=0.9, mu={"meringis": 1.0}),
    "terpana":  dict(an=0.025, am=0.35, kl=-1.45, mt=1.12, mu={"buka": 0.35, "o": 0.3}),
}


def _apply_expr(P, e, frame=None):
    for i, piv in enumerate(P["brow"]):
        sx = -1 if i == 0 else 1
        piv.location.z = 0.178 + e["an"]; piv.rotation_euler = (0, sx * e["am"], 0)
        if frame is not None: piv.keyframe_insert("location", index=2, frame=frame); piv.keyframe_insert("rotation_euler", index=1, frame=frame)
    for lid in P["lid"]:
        lid.rotation_euler.x = e["kl"]
        if frame is not None: lid.keyframe_insert("rotation_euler", index=0, frame=frame)
    for W in P["eyeW"]:
        W.scale = (e["mt"],) * 3
        if frame is not None: W.keyframe_insert("scale", frame=frame)
    if P.get("mouth") is None: return            # tokoh_model: wajah tercetak di tekstur (belum ada kontrol wajah)
    kb = P["mouth"].data.shape_keys.key_blocks
    for k in MOUTHS:
        if k == "netral": continue
        kb[k].value = e["mu"].get(k, 0.0)
        if frame is not None: kb[k].keyframe_insert("value", frame=frame)


def ekspresi(P, f, nama, dur=6, **ubah):
    """Ganti ekspresi: tahan yang lama di f, capai yang baru di f+dur (alis bergerak sedikit lebih dulu)."""
    new = dict(EXPR[nama]); new.update(ubah)
    _apply_expr(P, P["_expr"], f)
    _apply_expr(P, new, f + dur)
    P["_expr"] = new


def kedip(P, f):
    for E in P["eyes"]:
        for df, s in ((0, 1.0), (2, 0.08), (3, 0.08), (6, 1.0)):
            E.scale = (1, 1, s); E.keyframe_insert("scale", frame=f + df)


def kedip_acak(P, f0, f1, rata=70):
    r = P["rand"]; f = f0 + r.randint(5, rata)
    while f < f1 - 6:
        kedip(P, f); f += int(r.uniform(0.5, 1.6) * rata)


# ---------- pose ----------
NETRAL_POSE = {"shL": (0, 0, 0), "shR": (0, 0, 0), "elL": 0.12, "elR": 0.12, "spine": (0, 0, 0), "neck": (0, 0, 0),
               "hipL": (0, 0, 0), "hipR": (0, 0, 0), "knL": 0.0, "knR": 0.0, "tinggi": 0.0, "handL": (0, 0, 0), "handR": (0, 0, 0)}


def _set(P, k, v, f):
    if k in ("shL", "shR"):
        sx = -1 if k == "shL" else 1; x, ab, tw = v  # x<0 angkat ke depan, ab>0 buka ke samping, tw putar
        P[k].rotation_euler = (x, -sx * ab, tw); P[k].keyframe_insert("rotation_euler", frame=f)
    elif k in ("elL", "elR"):
        P[k].rotation_euler = (-v, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f)
    elif k in ("knL", "knR"):
        P[k].rotation_euler = (v, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f)
    elif k in ("spine", "neck", "hipL", "hipR", "handL", "handR"):
        P[k].rotation_euler = v; P[k].keyframe_insert("rotation_euler", frame=f)
    elif k == "tinggi":
        P["body"].location.z = v; P["body"].keyframe_insert("location", index=2, frame=f)


def pose(P, f, dur=8, overshoot=0.12, tahan=True, **ctl):
    """Pose baru dari f ke f+dur dengan overshoot kecil lalu mengendap (follow-through)."""
    st = P["_state"]
    if _lentur(P) and dur >= 6:
        _seret_tangan(P, f, dur, ctl)
    for k, v in ctl.items():
        old = st.get(k, NETRAL_POSE[k])
        if tahan: _set(P, k, old, f)
        if _lentur(P) and dur >= 6 and k not in ("tinggi", "handL", "handR"):    # antisipasi: tarik balik sedikit dulu
            d = [n - o for n, o in zip(v, old)] if isinstance(v, tuple) else [v - old]
            if max(abs(x) for x in d) > 0.3:
                _set(P, k, tuple(o - 0.08 * (n - o) for n, o in zip(v, old)) if isinstance(v, tuple) else old - 0.08 * (v - old), f + max(2, dur // 4))
        if overshoot and dur >= 5:
            if isinstance(v, tuple): ov = tuple(n + (n - o) * overshoot for n, o in zip(v, old))
            else: ov = v + (v - old) * overshoot
            _set(P, k, ov, f + int(dur * 0.75))
            _set(P, k, v, f + dur + int(dur * 0.5))
        else:
            _set(P, k, v, f + dur)
        st[k] = v


def _lentur(P):
    """Gerak lentur (antisipasi, tangan terseret, siku & badan berputar saat jalan): rig v3 atau tokoh lama dengan halus=True."""
    return bool(P.get("mulus") or P.get("halus"))


def _seret_tangan(P, f, dur, ctl):
    """v3: pergelangan tertinggal saat lengan diayun (drag), lalu menyusul & mengendap (follow-through)."""
    st = P["_state"]
    for k in "LR":
        if "sh" + k not in ctl or "hand" + k in ctl: continue
        d = ctl["sh" + k][0] - st.get("sh" + k, (0, 0, 0))[0]
        if abs(d) < 0.25: continue
        h = st.get("hand" + k, (0, 0, 0))
        _set(P, "hand" + k, h, f + 1)
        _set(P, "hand" + k, (h[0] - 0.35 * d, h[1], h[2]), f + int(dur * 0.55))
        _set(P, "hand" + k, (h[0] + 0.08 * d, h[1], h[2]), f + dur + 2)
        _set(P, "hand" + k, h, f + dur + int(dur * 0.8) + 2)


def lihat(P, f, yaw=0.0, pitch=0.0, dur=10, mata_dulu=3):
    """Mata melirik dulu, kepala menyusul, lalu mata kembali ke tengah (kepala yang menanggung arah)."""
    for pv in P["pv"]:
        pv.keyframe_insert("rotation_euler", frame=f)
        pv.rotation_euler = (max(-0.28, min(0.3, pitch * 0.6)), 0, max(-0.5, min(0.5, yaw * 0.7))); pv.keyframe_insert("rotation_euler", frame=f + mata_dulu)
        pv.rotation_euler = (max(-0.15, pitch * 0.15), 0, yaw * 0.12); pv.keyframe_insert("rotation_euler", frame=f + mata_dulu + dur)
    sp = P["_state"].get("spine", (0, 0, 0))
    pose(P, f + mata_dulu - 1, dur=dur, neck=(pitch, 0, yaw * 0.8))
    pose(P, f + mata_dulu + 2, dur=dur + 4, spine=(sp[0], sp[1], yaw * 0.25))
    kedip(P, f + 1)  # kedip saat menoleh: kebiasaan alami


def hidup(P, f0, f1, napas=1.0, goyang=1.0):
    """Gerak diam: napas (dada), goyang badan & kepala lewat noise → tidak pernah benar-benar diam."""
    r = P["rand"]; period = r.uniform(70, 95)
    tor = P["spine"]
    for f in range(f0, f1 + 1, int(period / 4)):
        ph = 2 * math.pi * (f - f0) / period
        tor.scale = (1 + 0.012 * napas * math.sin(ph), 1 + 0.018 * napas * math.sin(ph), 1 + 0.014 * napas * math.sin(ph))
        tor.keyframe_insert("scale", frame=f)
    for ob, amp in ((P["hidle"], 0.05 * goyang), (P["body"], 0.02 * goyang)):
        ob.rotation_euler = (0, 0, 0); ob.keyframe_insert("rotation_euler", frame=f0)
        for fc in ob.animation_data.action.fcurves:
            if fc.data_path != "rotation_euler": continue
            md = fc.modifiers.new("NOISE"); md.scale = r.uniform(35, 60); md.strength = amp * (1.4 if fc.array_index == 2 else 0.8)
            md.phase = r.uniform(0, 100)


def kaget(P, f, tutup_kepala=False, pulih=18):
    """Refleks kaget (petir): badan menciut cepat tanpa antisipasi, mata terpejam, lalu pulih dengan overshoot."""
    old_expr = P["_expr"]; old = dict(P["_state"])
    ekspresi(P, f, "meringis", dur=2)
    ctl = dict(spine=(0.22, 0, old["spine"][2]), neck=(0.25, 0, old["neck"][2]), tinggi=-0.06, knL=0.35, knR=0.35, hipL=(-0.18, 0, 0), hipR=(-0.18, 0, 0))
    if tutup_kepala:
        ctl.update(shL=(-2.5, 0.35, 0), shR=(-2.5, 0.35, 0), elL=1.9, elR=1.9)
    else:
        ctl.update(shL=(-0.5, 0.25, 0), shR=(-0.5, 0.25, 0), elL=1.2, elR=1.2)
    pose(P, f, dur=3, overshoot=0, **ctl)
    back = {k: old[k] for k in ctl}
    pose(P, f + pulih, dur=12, overshoot=0.15, **back)
    P["_expr"] = EXPR["meringis"]; ekspresi(P, f + pulih - 2, "takut", dur=8)
    return old_expr


def _rz_pada(r, f):
    """Arah hadap (rotation_euler.z) root menurut kurva animasinya di frame f; tanpa kurva → nilai properti."""
    ad = r.animation_data
    if ad and ad.action:
        for c in ad.action.fcurves:
            if c.data_path == "rotation_euler" and c.array_index == 2 and len(c.keyframe_points):
                return c.evaluate(f)
    return r.rotation_euler.z


def jalan(P, f0, f1, p0, p1, langkah=8, ayun=0.45, lengan=True, rotz=None):
    """Jalan dari p0 ke p1 (koordinat induk). Pinggul & lutut berayun, badan naik-turun, condong sedikit."""
    r = P["root"]
    if rotz is not None:  # tahan arah lama, lalu berbalik sebelum melangkah
        # 2026-11-21 (S009 dtk 7): arah lama dibaca dari KURVA di f0-12, bukan dari properti (yang mungkin sudah ditimpa
        # `putar`/`jalan` sesudahnya) → tanpa itu tokoh menyentak berbalik di tengah langkah sebelumnya.
        r.rotation_euler.z = _rz_pada(r, f0 - 12); r.keyframe_insert("rotation_euler", index=2, frame=f0 - 12)
        r.rotation_euler.z = rotz; r.keyframe_insert("rotation_euler", index=2, frame=f0 - 2)
    r.location = p0; r.keyframe_insert("location", frame=f0)
    r.location = p1; r.keyframe_insert("location", frame=f1)
    fc = [c for c in r.animation_data.action.fcurves if c.data_path == "location"]
    for c in fc:
        for k in c.keyframe_points:
            if k.co[0] in (f0, f1): k.interpolation = "LINEAR"
    sp = P["_state"].get("spine", (0, 0, 0))
    pose(P, f0 - 3, dur=5, overshoot=0, spine=(sp[0] + 0.08, sp[1], sp[2]))
    f, s = f0, 1
    while f <= f1:
        for k, sg in (("hipL", 1), ("hipR", -1)):
            P[k].rotation_euler = (-s * sg * ayun, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f)
        for k, sg in (("knL", 1), ("knR", -1)):  # lutut menekuk pada kaki yang terayun ke belakang
            P[k].rotation_euler = (0.55 if s * sg < 0 else 0.08, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f)
        if lengan:
            for k, sg in (("shL", -1), ("shR", 1)):
                sx = -1 if k == "shL" else 1
                P[k].rotation_euler = (-s * sg * ayun * 0.7, -sx * 0.08, 0); P[k].keyframe_insert("rotation_euler", frame=f)
                if _lentur(P):                    # v3/halus: siku menekuk saat lengan di depan, pergelangan tertinggal
                    el = "el" + k[-1]; maju = -s * sg < 0
                    P[el].rotation_euler = (-(0.5 if maju else 0.15), 0, 0); P[el].keyframe_insert("rotation_euler", frame=f + 1)
                    hd = "hand" + k[-1]
                    P[hd].rotation_euler = ((0.2 if maju else -0.15), 0, 0); P[hd].keyframe_insert("rotation_euler", frame=f + 2)
        if _lentur(P):                            # badan atas berputar melawan pinggul
            P["spine"].rotation_euler = (sp[0] + 0.08, sp[1], sp[2] + 0.07 * s); P["spine"].keyframe_insert("rotation_euler", frame=f)
        if P.get("halus"):                        # pinggul bergoyang & berat badan pindah ke kaki tumpu
            P["body"].rotation_euler = (0, 0.045 * s, -0.05 * s); P["body"].keyframe_insert("rotation_euler", frame=f + langkah // 2)
            P["body"].location.x = 0.018 * s; P["body"].keyframe_insert("location", index=0, frame=f + langkah // 2)
        P["body"].location.z = 0.0; P["body"].keyframe_insert("location", index=2, frame=f)
        P["body"].location.z = 0.035; P["body"].keyframe_insert("location", index=2, frame=f + langkah // 2)
        f += langkah; s = -s
    for k in ("hipL", "hipR"):
        P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 5)
    for k in ("knL", "knR"):
        P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 5)
    if P.get("halus"):
        P["body"].rotation_euler = (0, 0, 0); P["body"].keyframe_insert("rotation_euler", frame=f1 + 6)
        P["body"].location.x = 0.0; P["body"].keyframe_insert("location", index=0, frame=f1 + 6)
    if _lentur(P) and lengan:
        for k in ("elL", "elR"):
            P[k].rotation_euler = (-0.12, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 6)
        for k in ("handL", "handR"):
            P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 7)
        P["_state"].update(elL=0.12, elR=0.12, handL=(0, 0, 0), handR=(0, 0, 0))
    P["body"].location.z = 0.0; P["body"].keyframe_insert("location", index=2, frame=f1 + 5)
    P["_state"].update(hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0.0, knR=0.0, tinggi=0.0)
    pose(P, f1, dur=6, overshoot=0.2, spine=sp)
    if lengan:
        P["_state"].update(shL=(0, 0, 0), shR=(0, 0, 0))
        pose(P, f1 + 1, dur=6, shL=(0, 0.05, 0), shR=(0, 0.05, 0))


def putar(P, f, rotz, dur=10):
    """Putar badan (root) dengan ease + sedikit overshoot."""
    r = P["root"]; old = _rz_pada(r, f)
    r.rotation_euler.z = old; r.keyframe_insert("rotation_euler", index=2, frame=f)
    r.rotation_euler.z = rotz + (rotz - old) * 0.06; r.keyframe_insert("rotation_euler", index=2, frame=f + int(dur * 0.8))
    r.rotation_euler.z = rotz; r.keyframe_insert("rotation_euler", index=2, frame=f + dur + 4)
