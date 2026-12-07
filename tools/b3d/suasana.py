"""Upgrade visual 2026-11-21 (arah: set ramai, berlapis, usang; atmosfer; kamera aktif). Dipakai SESUDAH kit/tokoh.

- mat_foto(): bahan dari tekstur foto CC0 (library/tekstur/<id>/), proyeksi kotak (tanpa UV), + kotoran/karat/lumut.
- seng(), atap_seng(), terpal(), tiang_listrik(), kabel(), kelapa(), pisang(), lapak(), rumah(), ember(), karung(),
  galon(), keranjang(), jemuran(): kit properti kampung/pasar Indonesia (milik sendiri, dari primitif).
- langit(), kabut(), debu(): atmosfer.   mode_halus(): 30 fps + motion blur + filmic grade + vinyet & butiran.
"""
import bpy, bmesh, math, random, os
from mathutils import Vector
from kit import *
from kit import _mesh_from_bm

_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
TEKS = os.path.join(_ROOT, "library", "tekstur")
RS = random.Random(11)


# ---------- bahan foto ----------
def _img(aid, peta, non_color=False):
    p = os.path.join(TEKS, aid, f"{peta}.jpg")
    if not os.path.exists(p):
        return None
    im = bpy.data.images.load(p, check_existing=True)
    if non_color:
        im.colorspace_settings.name = "Non-Color"
    return im


def _tex(N, im, vec, proj="BOX"):
    t = N.new("ShaderNodeTexImage"); t.image = im; t.projection = proj; t.projection_blend = 0.25
    N.id_data.links.new(vec, t.inputs["Vector"])
    return t


def mat_foto(name, aid, skala=1.0, tint=None, tint_kuat=0.0, terang=1.0, rough_add=0.0, normal=0.6,
             karat=0.0, lumut=0.0, kotor=0.35, kotor_bawah=0.0, metal=0.0, rot90=False):
    """Bahan tekstur foto. skala = ulangan per meter. karat/lumut/kotor = kekuatan lapisan usang (0..1).
    kotor_bawah = noda air/lumut menebal di bagian bawah (koordinat objek z < 0.5 m)."""
    key = f"foto_{name}"
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key); m.use_nodes = True
    nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N["Principled BSDF"]; b.inputs["Metallic"].default_value = metal
    setin(b, ["Specular IOR Level", "Specular"], 0.3)
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping")
    L.new(tc.outputs["Object"], mp.inputs["Vector"]); mp.inputs["Scale"].default_value = (skala,) * 3
    if rot90: mp.inputs["Rotation"].default_value = (0, 0, math.pi / 2)
    vec = mp.outputs["Vector"]
    col = _tex(N, _img(aid, "color"), vec)
    c = col.outputs["Color"]
    if tint:
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = tint_kuat
        L.new(c, mx.inputs[6]); mx.inputs[7].default_value = (*lin(tint), 1); c = mx.outputs[2]
    if terang != 1.0:
        bc = N.new("ShaderNodeBrightContrast"); bc.inputs["Bright"].default_value = terang - 1.0
        L.new(c, bc.inputs["Color"]); c = bc.outputs["Color"]
    # lapisan usang: noise skala besar → kotoran gelap, karat (tekstur Metal041B), lumut hijau di bawah
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; setin(nz, "Detail", 6.0); setin(nz, "Roughness", 0.65)
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    def lapis(c, warna_or_socket, fac_socket, kuat, blend="MIX"):
        if kuat <= 0: return c
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.55 - 0.25 * kuat; mr.inputs["From Max"].default_value = 0.75 - 0.2 * kuat
        L.new(fac_socket, mr.inputs["Value"])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = blend
        L.new(mr.outputs["Result"], mx.inputs["Factor"]); L.new(c, mx.inputs[6])
        if isinstance(warna_or_socket, str): mx.inputs[7].default_value = (*lin(warna_or_socket), 1)
        else: L.new(warna_or_socket, mx.inputs[7])
        return mx.outputs[2]
    c = lapis(c, "#3b2f25", nz.outputs["Fac"], kotor, "MULTIPLY")
    if karat > 0:
        kr = _img("Metal041B", "color")
        if kr:
            kt = _tex(N, kr, vec)
            nz2 = N.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 3.5; setin(nz2, "Detail", 8.0)
            L.new(tc.outputs["Object"], nz2.inputs["Vector"])
            c = lapis(c, kt.outputs["Color"], nz2.outputs["Fac"], karat)
    if lumut > 0 or kotor_bawah > 0:
        sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sep.inputs["Vector"])
        ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(sep.outputs["Z"], ad.inputs[0])
        L.new(nz.outputs["Fac"], ad.inputs[1])                             # tepi noda bergerigi
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 1.1; mr.inputs["From Max"].default_value = 0.6
        L.new(ad.outputs[0], mr.inputs["Value"])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"
        mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = max(lumut, kotor_bawah)
        L.new(mr.outputs["Result"], mul.inputs[0]); L.new(mul.outputs[0], mx.inputs["Factor"])
        L.new(c, mx.inputs[6]); mx.inputs[7].default_value = (*lin("#5d6b3a" if lumut >= kotor_bawah else "#4a3d30"), 1)
        c = mx.outputs[2]
    L.new(c, b.inputs["Base Color"])
    rim = _img(aid, "roughness", True)
    if rim:
        rt = _tex(N, rim, vec)
        if rough_add:
            ma = N.new("ShaderNodeMath"); ma.operation = "ADD"; ma.use_clamp = True; ma.inputs[1].default_value = rough_add
            L.new(rt.outputs["Color"], ma.inputs[0]); L.new(ma.outputs[0], b.inputs["Roughness"])
        else:
            L.new(rt.outputs["Color"], b.inputs["Roughness"])
    nim = _img(aid, "normalgl", True)
    if nim and normal:
        ntx = _tex(N, nim, vec); nm = N.new("ShaderNodeNormalMap"); nm.inputs["Strength"].default_value = normal
        L.new(ntx.outputs["Color"], nm.inputs["Color"]); L.new(nm.outputs["Normal"], b.inputs["Normal"])
    return m


# ---------- geometri ----------
def mat_seng(name, karat=0.6, warna="#9aa1a3"):
    """Seng galvanis prosedural: guratan memanjang + bercak karat foto (Metal041B) + kotor."""
    key = f"seng_{name}"
    if key in bpy.data.materials:
        return bpy.data.materials[key]
    m = bpy.data.materials.new(key); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    b.inputs["Metallic"].default_value = 0.55; b.inputs["Roughness"].default_value = 0.42
    tc = N.new("ShaderNodeTexCoord")
    mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (6.0, 0.4, 6.0); L.new(tc.outputs["Object"], mp.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.0; setin(nz, "Detail", 6.0); L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    ramp = N.new("ShaderNodeValToRGB"); L.new(nz.outputs["Fac"], ramp.inputs["Fac"])
    ramp.color_ramp.elements[0].color = (*lin(_gelapkan(warna, 0.72)), 1); ramp.color_ramp.elements[1].color = (*lin(warna), 1)
    c = ramp.outputs["Color"]
    kr = _img("Metal041B", "color")
    if kr and karat > 0:
        mp2 = N.new("ShaderNodeMapping"); mp2.inputs["Scale"].default_value = (0.6,) * 3; L.new(tc.outputs["Object"], mp2.inputs["Vector"])
        kt = _tex(N, kr, mp2.outputs["Vector"])
        # bagian putih tekstur karat = seng bersih → pakai luminans terbalik sebagai faktor karat
        inv = N.new("ShaderNodeRGBToBW"); L.new(kt.outputs["Color"], inv.inputs["Color"])
        mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.85; mr.inputs["From Max"].default_value = 0.85 - 0.5 * karat
        L.new(inv.outputs["Val"], mr.inputs["Value"])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(mr.outputs["Result"], mx.inputs["Factor"])
        L.new(c, mx.inputs[6]); L.new(kt.outputs["Color"], mx.inputs[7]); c = mx.outputs[2]
        rr = N.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.42; rr.inputs["To Max"].default_value = 0.85
        L.new(mr.outputs["Result"], rr.inputs["Value"]); L.new(rr.outputs["Result"], b.inputs["Roughness"])
        mm = N.new("ShaderNodeMapRange"); mm.inputs["To Min"].default_value = 0.55; mm.inputs["To Max"].default_value = 0.05
        L.new(mr.outputs["Result"], mm.inputs["Value"]); L.new(mm.outputs["Result"], b.inputs["Metallic"])
    L.new(c, b.inputs["Base Color"])
    return m


def seng(name, lebar, panjang, loc, m, rot=(0, 0, 0), gelombang=0.076, tinggi=0.018, parent=None, lengkung=0.0):
    """Lembar seng bergelombang (sumbu gelombang = x, panjang = y)."""
    bm = bmesh.new()
    nx = max(8, int(lebar / gelombang * 6)); ny = 4
    vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = -lebar / 2 + lebar * i / nx; y = -panjang / 2 + panjang * j / ny
            z = tinggi * math.sin(2 * math.pi * x / gelombang) - lengkung * (y / panjang) ** 2
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    if parent: ob.parent = parent
    sd = ob.modifiers.new("tebal", "SOLIDIFY"); sd.thickness = 0.004
    for p in ob.data.polygons: p.use_smooth = True
    ob.data.materials.append(m)
    return ob


def atap_seng(name, w, d, loc, m, miring=0.18, rotz=0.0, lembar=0.9, acak=0.008, parent=None):
    """Atap seng berlembar-lembar (sedikit tidak rata) pada bidang w×d, kemiringan `miring` rad ke -y."""
    root = empty(name, loc, parent); root.rotation_euler = (miring, 0, rotz)
    n = max(1, int(round(w / lembar)))
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n
        seng(f"{name}_{i}", w / n + 0.08, d, (x, 0, i % 2 * 0.012), m,          # lembar bertumpuk rapi, sedikit melengkung
             rot=(RS.uniform(-acak, acak), RS.uniform(-acak, acak), 0), parent=root, lengkung=RS.uniform(0.0, 0.03))
    return root


def terpal(name, w, d, loc, warna, rot=(0, 0, 0), kendur=0.08, parent=None, angin=None):
    """Kanopi terpal kendur (kain) — warna biru/oranye/hijau-putih bergaris."""
    bm = bmesh.new(); n = 12
    vs = [[bm.verts.new((-w / 2 + w * i / n, -d / 2 + d * j / n,
                          -kendur * math.sin(math.pi * i / n) * (0.4 + 0.6 * math.sin(math.pi * j / n)))) for i in range(n + 1)] for j in range(n + 1)]
    for j in range(n):
        for i in range(n): bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    ob = _mesh_from_bm(name, bm); ob.location = loc; ob.rotation_euler = rot
    if parent: ob.parent = parent
    for p in ob.data.polygons: p.use_smooth = True
    sd = ob.modifiers.new("tebal", "SOLIDIFY"); sd.thickness = 0.006
    if isinstance(warna, tuple):  # garis-garis
        m = bpy.data.materials.new(f"terpal_{name}"); m.use_nodes = True
        N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
        tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.inputs["Scale"].default_value = 3.0
        setin(wv, "Distortion", 0.0); wv.bands_direction = "X"
        L.new(tc.outputs["Object"], wv.inputs["Vector"])
        cr = N.new("ShaderNodeMath"); cr.operation = "GREATER_THAN"; cr.inputs[1].default_value = 0.5; L.new(wv.outputs["Fac"], cr.inputs[0])
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(cr.outputs[0], mx.inputs["Factor"])
        mx.inputs[6].default_value = (*lin(warna[0]), 1); mx.inputs[7].default_value = (*lin(warna[1]), 1)
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4
        mk = N.new("ShaderNodeMix"); mk.data_type = "RGBA"; mk.blend_type = "MULTIPLY"; mk.inputs["Factor"].default_value = 0.35
        L.new(mx.outputs[2], mk.inputs[6]); L.new(nz.outputs["Color"], mk.inputs[7]); L.new(mk.outputs[2], b.inputs["Base Color"])
        b.inputs["Roughness"].default_value = 0.8
        try: b.inputs["Subsurface Weight"].default_value = 0.0
        except Exception: pass
    else:
        m = mat_textured(f"terpal_{warna}", warna, _gelapkan(warna, 0.75), "cloth", 6, rough=0.8)
    ob.data.materials.append(m)
    if angin:  # kain berkibar pelan: wave modifier
        wm = ob.modifiers.new("angin", "WAVE"); wm.height = angin; wm.width = 0.9; wm.speed = 0.02; wm.use_normal = False
    return ob


def _gelapkan(h, f):
    h = h.lstrip("#"); return "#" + "".join(f"{int(int(h[i:i + 2], 16) * f):02x}" for i in (0, 2, 4))


def tiang_listrik(name, loc, m, tinggi=7.5):
    root = empty(name, loc)
    cyl(name + "_t", 0.11, tinggi, (0, 0, tinggi / 2), m, r2=0.08, parent=root, bevel=0)
    box(name + "_lengan", (1.3, 0.09, 0.09), (0, 0, tinggi - 0.5), m, parent=root, bevel=0.01)
    for x in (-0.55, 0.0, 0.55):
        cyl(name + "_iso", 0.035, 0.1, (x, 0, tinggi - 0.4), mat("isolator", "#d8d4c8", rough=0.3), parent=root, bevel=0)
    box(name + "_trafo", (0.4, 0.35, 0.6), (0, 0.25, tinggi - 1.6), mat("trafo", "#7d827c", rough=0.6, metal=0.4), parent=root, bevel=0.02)
    return root, [Vector(loc) + Vector((x, 0, tinggi - 0.36)) for x in (-0.55, 0.0, 0.55)]


def kabel(name, a, b, kendur=0.6, r=0.012, m=None):
    """Kabel melendut antara dua titik (kurva bevel)."""
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 1
    sp = cu.splines.new("POLY"); n = 16; sp.points.add(n)
    for i in range(n + 1):
        t = i / n; p = a.lerp(b, t); p.z -= kendur * 4 * t * (1 - t)
        sp.points[i].co = (*p, 1)
    ob = link(bpy.data.objects.new(name, cu)); ob.data.materials.append(m or mat("kabel", "#121212", rough=0.5))
    return ob


def _daun_mesh(name, panjang, lebar, lengkung, seg=10, pinnate=True):
    """Pelepah: tulang daun melengkung + helai daun (anak daun) ke dua sisi — satu mesh."""
    bm = bmesh.new()
    for i in range(seg):
        t0, t1 = i / seg, (i + 1) / seg
        def P(t, side):
            x = panjang * t; z = -lengkung * t * t * panjang
            w = lebar * math.sin(math.pi * min(1, t * 1.15)) * (1.0 if pinnate else 1.0)
            return Vector((x, side * w, z - (0.12 * w if pinnate else 0)))
        a, b2 = P(t0, 0), P(t1, 0)
        for side in (-1, 1):
            c, d = P(t1, side), P(t0, side)
            v = [bm.verts.new(q) for q in (a, b2, c, d)]
            bm.faces.new(v)
    ob = _mesh_from_bm(name, bm)
    for p in ob.data.polygons: p.use_smooth = True
    return ob


def kelapa(name, loc, tinggi=6.0, condong=0.18, arah=0.0, m_batang=None, m_daun=None, angin=True):
    root = empty(name, loc); root.rotation_euler = (0, 0, arah)
    mb = m_batang or mat_textured("batang_kelapa", "#7a6a55", "#5b4c3c", "wood", 18, rough=0.9)
    md = m_daun or mat("daun_kelapa", "#5d8a35", rough=0.7)
    n = 8; pts = []
    for i in range(n + 1):
        t = i / n; pts.append(Vector((condong * tinggi * t * t, 0, tinggi * t)))
    for i in range(n):
        rod(f"{name}_b{i}", pts[i], pts[i + 1], 0.16 - 0.05 * i / n, mb, parent=root)
    top = empty(name + "_pucuk", pts[-1], root)
    for k in range(11):
        d = _daun_mesh(f"{name}_d{k}", RS.uniform(2.2, 2.9), 0.42, RS.uniform(0.18, 0.32))
        d.data.materials.append(md); d.parent = top
        d.rotation_euler = (0, RS.uniform(-0.35, 0.15), 2 * math.pi * k / 11 + RS.uniform(-0.15, 0.15))
        if angin:
            for idx in (0, 1):
                d.keyframe_insert("rotation_euler", index=idx, frame=1)
            for fc in d.animation_data.action.fcurves:
                mo = fc.modifiers.new("NOISE"); mo.scale = RS.uniform(30, 55); mo.strength = 0.07; mo.phase = RS.uniform(0, 99)
    for k in range(5):
        sphere(f"{name}_buah{k}", 0.12, (math.cos(k * 1.3) * 0.18, math.sin(k * 1.3) * 0.18, -0.2), mat("buah_kelapa", "#6f6a2c", rough=0.6), parent=top)
    return root


def pisang(name, loc, s=1.0, angin=True):
    root = empty(name, loc); root.scale = (s,) * 3
    cyl(name + "_b", 0.12, 2.0, (0, 0, 1.0), mat_textured("batang_pisang", "#7f8a4c", "#5e6a38", "cloth", 8), r2=0.09, parent=root)
    md = mat("daun_pisang", "#6f9a3a", rough=0.6)
    for k in range(7):
        d = _daun_mesh(f"{name}_d{k}", RS.uniform(1.3, 1.7), 0.32, RS.uniform(0.3, 0.6), pinnate=False)
        d.data.materials.append(md); d.parent = root; d.location = (0, 0, 2.0)
        d.rotation_euler = (0, RS.uniform(-0.9, -0.3), 2 * math.pi * k / 7)
        if angin:
            d.keyframe_insert("rotation_euler", index=1, frame=1)
            mo = d.animation_data.action.fcurves[0].modifiers.new("NOISE"); mo.scale = 40; mo.strength = 0.08; mo.phase = RS.uniform(0, 99)
    return root


def ember(name, loc, warna="#2f6fb5", s=1.0, parent=None):
    cyl(name, 0.15 * s, 0.26 * s, (loc[0], loc[1], loc[2] + 0.13 * s), mat(f"ember_{warna}", warna, rough=0.35), r2=0.12 * s, parent=parent)


def karung(name, loc, s=1.0, rotz=0.0, parent=None):
    ob = sphere(name, 0.25 * s, (loc[0], loc[1], loc[2] + 0.22 * s), mat_textured("karung", "#cdbb8f", "#a8956a", "cloth", 40, rough=0.95),
                scale=(1, 0.75, 1.15), parent=parent)
    ob.rotation_euler.z = rotz
    return ob


def keranjang(name, loc, s=1.0, isi="#c0392b", parent=None):
    m = mat_textured("anyaman", "#b98a4e", "#8a6232", "planks", 30)
    cyl(name, 0.22 * s, 0.16 * s, (loc[0], loc[1], loc[2] + 0.08 * s), m, r2=0.17 * s, parent=parent)
    if isi:
        for i in range(6):
            sphere(f"{name}_isi{i}", 0.055 * s, (loc[0] + math.cos(i) * 0.1 * s, loc[1] + math.sin(i) * 0.1 * s, loc[2] + 0.17 * s),
                   mat(f"buah_{isi}", isi, rough=0.4), parent=parent)


def galon(name, loc, parent=None):
    cyl(name, 0.14, 0.42, (loc[0], loc[1], loc[2] + 0.21), mat("galon", "#7fb6d9", rough=0.1, spec=0.6), parent=parent)
    cyl(name + "_tutup", 0.05, 0.05, (loc[0], loc[1], loc[2] + 0.45), mat("tutup_galon", "#2f6fb5"), parent=parent)


def lapak(name, loc, rotz=0.0, w=2.2, d=1.4, m_kayu=None, m_seng=None, kanopi=None, barang=True):
    """Lapak kayu: meja + tiang + atap seng atau terpal; barang dagangan di atas meja."""
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz)
    mk = m_kayu or mat_foto("kayu_lapuk", "Planks037A", 0.7, kotor=0.4)
    box(name + "_meja", (w, d * 0.6, 0.06), (0, -d * 0.15, 0.82), mk, parent=root, bevel=0.01)
    box(name + "_rok", (w, 0.03, 0.75), (0, -d * 0.45, 0.42), mk, parent=root, bevel=0)
    for x in (-w / 2 + 0.06, w / 2 - 0.06):
        for y in (-d / 2 + 0.06, d / 2 - 0.06):
            box(name + "_tiang", (0.07, 0.07, 2.3), (x, y, 1.15), mk, parent=root, bevel=0.005)
    if kanopi:
        terpal(name + "_terpal", w + 0.5, d + 0.7, (0, -0.2, 2.35), kanopi, rot=(0.12, 0, 0), parent=root, angin=0.02)
    else:
        atap_seng(name + "_atap", w + 0.4, d + 0.6, (0, -0.1, 2.32), m_seng, miring=0.15, parent=root)
    if barang:
        for i in range(4):
            keranjang(f"{name}_k{i}", (-w / 2 + 0.35 + i * (w - 0.7) / 3, -d * 0.2, 0.85), 0.9,
                      RS.choice(["#c0392b", "#e67e22", "#7cb342", "#f1c40f", "#8e44ad"]), parent=root)
        karung(name + "_karung", (w / 2 - 0.2, d * 0.1, 0), 1.0, parent=root)
        ember(name + "_ember", (-w / 2 + 0.2, -d * 0.6, 0), RS.choice(["#2f6fb5", "#d35400", "#27ae60"]), parent=root)
    return root


def rumah(name, loc, w, d, h, m_dinding, m_atap, rotz=0.0, jendela=True, pintu=True, genteng=False, emper=False):
    """Rumah/kios sederhana: dinding bertekstur, atap pelana seng/genteng (atau emper: satu bidang miring ke depan
    dengan teritis lebar), jendela & pintu kayu."""
    root = empty(name, loc); root.rotation_euler = (0, 0, rotz)
    box(name + "_dinding", (w, d, h), (0, 0, h / 2), m_dinding, parent=root, bevel=0.01)
    tr = math.atan2(0.9, d / 2)
    if emper:
        atap_seng(name + "_atap", w + 0.6, d + 0.9, (0, -0.3, h + 0.2), m_atap, miring=0.2, parent=root)
        box(name + "_lis", (w + 0.6, 0.12, 0.1), (0, -d / 2 - 0.7, h + 0.08), mat_foto("kayu_lapuk", "Planks037A", 0.7, kotor=0.4), parent=root, bevel=0)
    for sy in (() if emper else (-1, 1)):
        if genteng:
            box(name + "_atap", (w + 0.5, d / 2 / math.cos(tr) + 0.35, 0.06), (0, sy * d / 4, h + 0.45), m_atap,
                rot=(sy * -tr, 0, 0), parent=root, bevel=0)
        else:
            a = atap_seng(f"{name}_atap{sy}", w + 0.5, d / 2 / math.cos(tr) + 0.35, (0, sy * d / 4, h + 0.45), m_atap,
                          miring=0, parent=root)
            a.rotation_euler = (sy * -tr, 0, 0)
    mk = mat_foto("kayu_cat", "PaintedWood008C", 0.8, kotor=0.4)
    if pintu:
        box(name + "_pintu", (0.85, 0.06, 1.95), (w * 0.2, -d / 2 - 0.02, 0.98), mk, parent=root, bevel=0.01)
    if jendela:
        box(name + "_jendela", (0.9, 0.05, 0.8), (-w * 0.22, -d / 2 - 0.02, 1.55), mat("kaca_gelap", "#2b2f33", rough=0.15), parent=root, bevel=0)
        for dx in (-0.47, 0.47):
            box(name + "_kusen", (0.06, 0.08, 0.9), (-w * 0.22 + dx, -d / 2 - 0.03, 1.55), mk, parent=root, bevel=0)
    return root


def jemuran(name, a, b, warna, angin=0.06):
    kabel(name + "_tali", a, b, kendur=0.15, r=0.006, m=mat("tali", "#d8d0c0"))
    for i, c in enumerate(warna):
        t = (i + 1) / (len(warna) + 1); p = a.lerp(b, t); p.z -= 0.15 * 4 * t * (1 - t)
        ob = box(f"{name}_kain{i}", (0.45, 0.01, 0.6), (p.x, p.y, p.z - 0.3), mat(f"kain_{c}", c, rough=0.85), bevel=0)
        ob.rotation_euler.z = math.atan2(b.y - a.y, b.x - a.x)
        ob.keyframe_insert("rotation_euler", index=0, frame=1)
        mo = ob.animation_data.action.fcurves[0].modifiers.new("NOISE"); mo.scale = 25; mo.strength = angin; mo.phase = i * 7.0


# ---------- atmosfer ----------
def langit(jam="sore", kuat=1.0, kabut_dunia=0.0):
    """Langit Nishita (sore/siang/mendung) + (opsional) kabut volume dunia."""
    w = bpy.context.scene.world or bpy.data.worlds.new("dunia"); bpy.context.scene.world = w
    w.use_nodes = True; N = w.node_tree.nodes; L = w.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputWorld"); bg = N.new("ShaderNodeBackground")
    sky = N.new("ShaderNodeTexSky")
    try:
        sky.sky_type = "NISHITA"
        sky.sun_elevation = {"sore": math.radians(9), "siang": math.radians(55), "pagi": math.radians(14), "mendung": math.radians(30)}[jam]
        sky.sun_rotation = math.radians(150); sky.air_density = 1.4 if jam == "sore" else 1.0; sky.dust_density = 2.5
        sky.sun_disc = False
    except Exception:
        pass
    L.new(sky.outputs["Color"], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 0.35 * kuat
    L.new(bg.outputs["Background"], out.inputs["Surface"])
    if kabut_dunia:
        vs = N.new("ShaderNodeVolumePrincipled"); vs.inputs["Density"].default_value = kabut_dunia
        vs.inputs["Color"].default_value = (*lin("#e8d2b0"), 1); setin(vs, "Anisotropy", 0.55)
        L.new(vs.outputs["Volume"], out.inputs["Volume"])
    return w


def kabut(name, ukuran, loc, kepadatan=0.02, warna="#e9d6b8", anis=0.5):
    """Kotak volume kabut (lapisan haze antara tengah & belakang; god rays dari matahari)."""
    ob = box(name, ukuran, loc, None, bevel=0)
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    N.remove(N["Principled BSDF"]); out = N["Material Output"]
    v = N.new("ShaderNodeVolumePrincipled"); v.inputs["Density"].default_value = kepadatan
    v.inputs["Color"].default_value = (*lin(warna), 1); setin(v, "Anisotropy", anis)
    L.new(v.outputs["Volume"], out.inputs["Volume"])
    ob.data.materials.append(m)
    ob.visible_shadow = False
    return ob


def debu(name, pusat, ukuran, n=160, warna="#fff1d6", f_akhir=400):
    """Butir debu melayang tertimpa cahaya (titik kecil bercahaya, gerak noise)."""
    m = mat("debu", warna, emit=warna, strength=0.9)
    for i in range(n):
        p = Vector(pusat) + Vector((RS.uniform(-1, 1) * ukuran[0] / 2, RS.uniform(-1, 1) * ukuran[1] / 2, RS.uniform(0, ukuran[2])))
        ob = sphere(f"{name}{i}", RS.uniform(0.003, 0.006), p, m, seg=6)
        ob.visible_shadow = False
        ob.keyframe_insert("location", frame=1)
        for fc in ob.animation_data.action.fcurves:
            mo = fc.modifiers.new("NOISE"); mo.scale = RS.uniform(60, 120); mo.strength = 0.25; mo.phase = RS.uniform(0, 99)


def gedek(name, w, h, loc, rot=(0, 0, 0), parent=None, celah=None, warna="#b9925a"):
    """Dinding anyaman bambu (gedek). celah = (x, lebar, z0, z1) → celah bergerigi untuk shot mengintip."""
    m = mat_foto(f"gedek_{warna}", "Bamboo002C", 2.2, tint=warna, tint_kuat=0.35, kotor=0.45, kotor_bawah=0.6)
    if not celah:
        return box(name, (w, 0.04, h), loc, m, rot=rot, parent=parent, bevel=0)
    root = empty(name, loc, parent); root.rotation_euler = rot
    cx, cw, z0, z1 = celah
    box(name + "_ki", (cx - cw / 2 + w / 2, 0.04, h), ((-w / 2 + cx - cw / 2) / 2, 0, 0), m, parent=root, bevel=0)
    box(name + "_ka", (w / 2 - cx - cw / 2, 0.04, h), ((w / 2 + cx + cw / 2) / 2, 0, 0), m, parent=root, bevel=0)
    for k in range(int((z1 - z0) / 0.06)):   # serpihan bilah di tepi celah (bergerigi)
        z = z0 + k * 0.06 - h / 2
        for sx in (-1, 1):
            box(f"{name}_bilah{k}{sx}", (RS.uniform(0.01, 0.05), 0.03, 0.05), (cx + sx * (cw / 2 - 0.01), 0, z), m, parent=root, bevel=0)
    box(name + "_bawah", (cw, 0.04, z0), (cx, 0, -h / 2 + z0 / 2), m, parent=root, bevel=0)
    box(name + "_atas", (cw, 0.04, h - z1), (cx, 0, h / 2 - (h - z1) / 2), m, parent=root, bevel=0)
    return root


def api(name, loc, s=1.0, energi=60, warna="#ff9a3c", parent=None, f_akhir=2000):
    """Nyala api kecil (teplok/obor): lidah api emisi + lampu titik yang berkedip (noise)."""
    fl = sphere(name + "_lidah", 0.035 * s, loc, mat("api_" + warna, warna, emit=warna, strength=18.0), scale=(0.7, 0.7, 1.9), parent=parent)
    fl.visible_shadow = False
    lp = bpy.data.objects.new(name + "_cahaya", bpy.data.lights.new(name + "_cahaya", "POINT")); link(lp)
    lp.data.energy = energi; lp.data.color = lin(warna); lp.data.shadow_soft_size = 0.05
    lp.location = (loc[0], loc[1], loc[2] + 0.06 * s)
    if parent: lp.parent = parent
    lp.data.keyframe_insert("energy", frame=1)
    mo = lp.data.animation_data.action.fcurves[0].modifiers.new("NOISE"); mo.scale = 4; mo.strength = energi * 0.35; mo.phase = RS.uniform(0, 99)
    fl.keyframe_insert("scale", index=2, frame=1)
    mo = fl.animation_data.action.fcurves[0].modifiers.new("NOISE"); mo.scale = 3; mo.strength = 0.4; mo.phase = RS.uniform(0, 99)
    return fl, lp


def teplok(name, loc, parent=None, energi=35):
    """Lampu minyak (teplok) dinding/meja: tabung kaca, tangki kuningan, api kecil hangat."""
    root = empty(name, loc, parent)
    cyl(name + "_tangki", 0.06, 0.08, (0, 0, 0.04), mat("kuningan", "#b8892f", rough=0.35, metal=0.8), parent=root)
    cyl(name + "_kaca", 0.045, 0.16, (0, 0, 0.17), mat_alpha_kaca(), r2=0.03, parent=root, bevel=0)
    api(name, (0, 0, 0.14), 0.8, energi, "#ffb04a", parent=root)
    return root


def mat_alpha_kaca():
    if "kaca_teplok" in bpy.data.materials:
        return bpy.data.materials["kaca_teplok"]
    m = mat("kaca_teplok", "#fff4dd", rough=0.05, spec=0.8)
    b = m.node_tree.nodes["Principled BSDF"]
    try: b.inputs["Transmission Weight"].default_value = 0.9
    except Exception: pass
    return m


def obor(name, loc, tinggi=1.6, parent=None, energi=120):
    root = empty(name, loc, parent)
    cyl(name + "_bambu", 0.025, tinggi, (0, 0, tinggi / 2), mat_foto("bambu", "Bamboo002C", 1.0, kotor=0.3), parent=root, bevel=0)
    cyl(name + "_kain", 0.04, 0.12, (0, 0, tinggi + 0.04), mat("kain_obor", "#2a1d14", rough=0.9), parent=root, bevel=0)
    api(name, (0, 0, tinggi + 0.16), 2.2, energi, "#ff8a2a", parent=root)
    return root


def kabut_rendah(name, ukuran, loc, kepadatan=0.12, warna="#c9d4e0"):
    """Kabut menempel tanah: kotak volume pendek, kepadatan menipis ke atas (gradien z)."""
    ob = box(name, (ukuran[0], ukuran[1], ukuran[2]), (loc[0], loc[1], loc[2] + ukuran[2] / 2), None, bevel=0)
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    N.remove(N["Principled BSDF"]); out = N["Material Output"]
    v = N.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value = (*lin(warna), 1); setin(v, "Anisotropy", 0.3)
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Generated"], sep.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 2.5; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 1.0; mr.inputs["From Max"].default_value = 0.0
    mr.inputs["To Max"].default_value = kepadatan; L.new(sep.outputs["Z"], mr.inputs["Value"])
    mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; L.new(mr.outputs["Result"], mul.inputs[0]); L.new(nz.outputs["Fac"], mul.inputs[1])
    L.new(mul.outputs[0], v.inputs["Density"]); L.new(v.outputs["Volume"], out.inputs["Volume"])
    ob.data.materials.append(m); ob.visible_shadow = False
    return ob


def kunang(name, pusat, ukuran, n=40, warna="#d8ff8a"):
    """Kunang-kunang/bara melayang: titik bercahaya yang berkedip pelan."""
    for i in range(n):
        p = Vector(pusat) + Vector((RS.uniform(-1, 1) * ukuran[0] / 2, RS.uniform(-1, 1) * ukuran[1] / 2, RS.uniform(0.2, ukuran[2])))
        m = mat(f"kunang{i % 4}", warna, emit=warna, strength=6.0)
        ob = sphere(f"{name}{i}", 0.008, p, m, seg=6); ob.visible_shadow = False
        ob.keyframe_insert("location", frame=1); ob.keyframe_insert("scale", frame=1)
        for fc in ob.animation_data.action.fcurves:
            mo = fc.modifiers.new("NOISE")
            if fc.data_path == "location": mo.scale = RS.uniform(50, 90); mo.strength = 0.4
            else: mo.scale = RS.uniform(8, 20); mo.strength = 0.9
            mo.phase = RS.uniform(0, 99)


def mode_halus(fps=30, blur=0.5):
    s = bpy.context.scene; s.render.fps = fps
    try:
        s.render.use_motion_blur = True; s.render.motion_blur_shutter = blur
        s.eevee.motion_blur_steps = 1
    except Exception:
        pass
    try:
        s.view_settings.view_transform = "AgX"; s.view_settings.look = "AgX - Medium High Contrast"
    except Exception:
        pass


def grade(nt=None, vinyet=0.35, hangat=0.06, butir=0.025, hidup=0.0):
    """Pasca: vinyet + sedikit hangat (ditaruh sesudah bloom di compositor).

    hidup (pemilik 2026-11-22: "kontras warnanya lebih diidupkan lagi"): 0 = seperti dulu (render lama tetap sama);
    0.2–0.35 = warna lebih jenuh + kontras naik untuk video baru (S010 dst). Saturasi ×(1+hidup), kontras +hidup×40."""
    s = bpy.context.scene; s.use_nodes = True; nt = s.node_tree; N = nt.nodes; L = nt.links
    comp = N.get("Composite"); src = comp.inputs["Image"].links[0].from_socket
    if hidup > 0:
        hs = N.new("CompositorNodeHueSat")
        hs.inputs["Saturation"].default_value = 1.0 + hidup
        L.new(src, hs.inputs["Image"])
        bc = N.new("CompositorNodeBrightContrast")
        bc.inputs["Contrast"].default_value = hidup * 40
        L.new(hs.outputs["Image"], bc.inputs["Image"])
        src = bc.outputs["Image"]
    cb = N.new("CompositorNodeColorBalance"); cb.correction_method = "LIFT_GAMMA_GAIN"
    cb.gain = (1 + hangat, 1.0, 1 - hangat); cb.lift = (1.0, 1.0, 1.02)
    L.new(src, cb.inputs["Image"])
    el = N.new("CompositorNodeEllipseMask"); el.width = 0.95; el.height = 0.85
    bl = N.new("CompositorNodeBlur"); bl.size_x = bl.size_y = 220; bl.filter_type = "GAUSS"
    L.new(el.outputs["Mask"], bl.inputs["Image"])
    mx = N.new("CompositorNodeMixRGB"); mx.blend_type = "MULTIPLY"
    mr = N.new("CompositorNodeMapRange"); mr.inputs["From Min"].default_value = 0; mr.inputs["From Max"].default_value = 1
    mr.inputs["To Min"].default_value = 1 - vinyet; mr.inputs["To Max"].default_value = 1
    L.new(bl.outputs["Image"], mr.inputs["Value"])
    L.new(cb.outputs["Image"], mx.inputs[1]); L.new(mr.outputs["Value"], mx.inputs[2])
    L.new(mx.outputs["Image"], comp.inputs["Image"])
