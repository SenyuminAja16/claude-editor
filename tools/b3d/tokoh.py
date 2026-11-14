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
          sarung=None, tinggi=1.0, alis=None, pipi=None, garis=0.011, seed=1):
    M = lambda n, c, **k: mat(f"{n}_{c}", c, **k)
    SK = M("kulit", kulit, rough=0.55)
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz); root.scale = (tinggi,) * 3
    body = empty(name + "_body", (0, 0, 0), root)
    P = {"name": name, "root": root, "body": body, "rand": random.Random(seed), "_state": {}, "parts": []}
    add = lambda ob: (P["parts"].append(ob), ob)[1]
    # kaki
    for sx, k in ((-1, "L"), (1, "R")):
        hip = empty(f"{name}_hip{k}", (sx * 0.1, 0, 0.47), body)
        add(cyl(f"{name}_paha{k}", 0.078, 0.24, (0, 0, -0.11), M("celana", celana), parent=hip, bevel=0))
        knee = empty(f"{name}_lutut{k}", (0, 0, -0.22), hip)
        add(cyl(f"{name}_betis{k}", 0.07, 0.22, (0, 0, -0.1), M("celana", celana), r2=0.062, parent=knee, bevel=0))
        add(sphere(f"{name}_sepatu{k}", 0.088, (0, -0.045, -0.215), M("sepatu", sepatu, rough=0.4), scale=(1, 1.45, 0.62), parent=knee))
        P["hip" + k] = hip; P["kn" + k] = knee
    if sarung:
        add(cyl(name + "_sarung", 0.23, 0.46, (0, 0, 0.29), mat_textured(f"sarung_{sarung}", sarung, "#3a1d12", "cloth", 9), r2=0.2, parent=body))
    spine = empty(name + "_spine", (0, 0, 0.5), body); P["spine"] = spine
    add(sphere(name + "_torso", 1.0, (0, 0, 0.22), M("baju", baju), scale=(0.25, 0.195, 0.31), seg=32, parent=spine))
    add(sphere(name + "_kerah", 1.0, (0, -0.02, 0.47), M("baju", baju), scale=(0.13, 0.11, 0.05), parent=spine))
    # lengan: bahu → siku → tangan
    for sx, k in ((-1, "L"), (1, "R")):
        sh = empty(f"{name}_sh{k}", (sx * 0.265, 0, 0.43), spine)
        add(sphere(f"{name}_bahu{k}", 0.066, (0, 0, -0.02), M("baju", baju), parent=sh))
        add(cyl(f"{name}_lenganA{k}", 0.066, 0.21, (0, 0, -0.1), M("baju", baju), r2=0.06, parent=sh, bevel=0))
        el = empty(f"{name}_siku{k}", (0, 0, -0.205), sh)
        add(cyl(f"{name}_lenganB{k}", 0.058, 0.19, (0, 0, -0.095), M("baju", baju), r2=0.052, parent=el, bevel=0))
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
    if garis: outline_objek(P["parts"], garis * tinggi)
    # nilai awal kontrol
    P["_state"] = dict(NETRAL_POSE)
    P["_expr"] = dict(EXPR["netral"])
    _apply_expr(P, EXPR["netral"])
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
    for k, v in ctl.items():
        old = st.get(k, NETRAL_POSE[k])
        if tahan: _set(P, k, old, f)
        if overshoot and dur >= 5:
            if isinstance(v, tuple): ov = tuple(n + (n - o) * overshoot for n, o in zip(v, old))
            else: ov = v + (v - old) * overshoot
            _set(P, k, ov, f + int(dur * 0.75))
            _set(P, k, v, f + dur + int(dur * 0.5))
        else:
            _set(P, k, v, f + dur)
        st[k] = v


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


def jalan(P, f0, f1, p0, p1, langkah=8, ayun=0.45, lengan=True, rotz=None):
    """Jalan dari p0 ke p1 (koordinat induk). Pinggul & lutut berayun, badan naik-turun, condong sedikit."""
    r = P["root"]
    if rotz is not None:  # tahan arah lama, lalu berbalik sebelum melangkah
        r.keyframe_insert("rotation_euler", index=2, frame=f0 - 12)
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
        P["body"].location.z = 0.0; P["body"].keyframe_insert("location", index=2, frame=f)
        P["body"].location.z = 0.035; P["body"].keyframe_insert("location", index=2, frame=f + langkah // 2)
        f += langkah; s = -s
    for k in ("hipL", "hipR"):
        P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 5)
    for k in ("knL", "knR"):
        P[k].rotation_euler = (0, 0, 0); P[k].keyframe_insert("rotation_euler", frame=f1 + 5)
    P["body"].location.z = 0.0; P["body"].keyframe_insert("location", index=2, frame=f1 + 5)
    P["_state"].update(hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0.0, knR=0.0, tinggi=0.0)
    pose(P, f1, dur=6, overshoot=0.2, spine=sp)
    if lengan:
        P["_state"].update(shL=(0, 0, 0), shR=(0, 0, 0))
        pose(P, f1 + 1, dur=6, shL=(0, 0.05, 0), shR=(0, 0.05, 0))


def putar(P, f, rotz, dur=10):
    """Putar badan (root) dengan ease + sedikit overshoot."""
    r = P["root"]; old = r.rotation_euler.z
    r.keyframe_insert("rotation_euler", index=2, frame=f)
    r.rotation_euler.z = rotz + (rotz - old) * 0.06; r.keyframe_insert("rotation_euler", index=2, frame=f + int(dur * 0.8))
    r.rotation_euler.z = rotz; r.keyframe_insert("rotation_euler", index=2, frame=f + dur + 4)
