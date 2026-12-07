"""Kit stadion Short 011: mangkuk tribun berundak (oval lintasan / persegi membulat / lurus), kursi & penonton instans (Geometry Nodes),
lapangan bergaris, lintasan atletik, menara lampu.

Bentuk denah (bidang XY, lapangan di pusat, sumbu panjang = X):
- "oval"  : discorectangle lintasan atletik 400 m (lurus ±L, setengah lingkaran jari-jari R) → GBK, Kanjuruhan
- "persegi": persegi panjang bersudut membulat (setengah ukuran a×b, jari-jari sudut rc) → stadion Inggris modern, JIS
Offset `o` = jarak keluar dari garis dasar denah. Tribun = barisan undak (tread + riser) yang disapu sepanjang keliling.

Kursi & penonton: satu objek sumber (kursi / orang duduk / orang berdiri) di koleksi tersembunyi, diinstans di titik-titik mesh
lewat Geometry Nodes. Atribut titik: rz (hadap), warna (FLOAT_COLOR, dibaca bahan lewat Attribute INSTANCER), kulit, fase (goyang),
s (skala). Goyang penonton: offset Z = amp·sin(waktu·w + fase) di GN (tanpa kunci per orang).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as PK


# ---------------------------------------------------------------- denah
def denah(kind, o, a=52.5, b=34.0, rc=6.0, L=42.195, R=36.5, n_busur=40):
    """Titik keliling denah (closed) pada offset o: [(x, y, nx, ny)] dengan normal keluar."""
    pts = []
    if kind == "oval":
        r = R + o
        for i in range(n_busur + 1):                       # busur kanan (x = +L), sudut -90°…+90°
            t = -math.pi / 2 + math.pi * i / n_busur
            pts.append((L + r * math.cos(t), r * math.sin(t), math.cos(t), math.sin(t)))
        for i in range(n_busur + 1):                       # busur kiri
            t = math.pi / 2 + math.pi * i / n_busur
            pts.append((-L + r * math.cos(t), r * math.sin(t), math.cos(t), math.sin(t)))
    else:
        A, B, rr = a + o, b + o, rc + o
        cx, cy = A - rr, B - rr
        n = max(6, n_busur // 4)
        for (sx, sy, t0) in ((1, -1, -math.pi / 2), (1, 1, 0.0), (-1, 1, math.pi / 2), (-1, -1, math.pi)):
            for i in range(n + 1):
                t = t0 + (math.pi / 2) * i / n
                pts.append((sx * cx + rr * math.cos(t), sy * cy + rr * math.sin(t), math.cos(t), math.sin(t)))
    return pts


def _rapatkan(pts, jarak):
    """Sampel ulang keliling tertutup dengan jarak seragam (untuk kursi). Kembalikan [(x, y, nx, ny)]."""
    seg = []
    tot = 0.0
    for i in range(len(pts)):
        p, q = pts[i], pts[(i + 1) % len(pts)]
        d = math.hypot(q[0] - p[0], q[1] - p[1])
        if d > 1e-6: seg.append((p, q, d)); tot += d
    out, t, acc = [], 0.0, 0.0
    for p, q, d in seg:
        while t <= acc + d:
            u = (t - acc) / d
            nx, ny = p[2] + (q[2] - p[2]) * u, p[3] + (q[3] - p[3]) * u
            ln = math.hypot(nx, ny) or 1
            out.append((p[0] + (q[0] - p[0]) * u, p[1] + (q[1] - p[1]) * u, nx / ln, ny / ln))
            t += jarak
        acc += d
    return out


# ---------------------------------------------------------------- mangkuk berundak
def tribun_sapu(nama, kind, o0, baris, dalam=0.8, naik=0.4, z0=0.0, m=None, dinding_depan=1.1, dinding_belakang=2.5,
                tebal_bawah=True, **dk):
    """Undak tribun mengelilingi denah. Kembalikan info baris [(o_tengah, z_tapak)] untuk kursi."""
    prof = []                                              # profil (o, z) dari depan ke belakang
    prof.append((o0, z0 - 0.3)); prof.append((o0, z0 + dinding_depan))      # dinding depan (parapet)
    prof.append((o0 + 0.25, z0 + dinding_depan)); prof.append((o0 + 0.25, z0))
    for r in range(baris):
        oa, ob = o0 + 0.25 + r * dalam, o0 + 0.25 + (r + 1) * dalam
        z = z0 + r * naik
        prof.append((oa, z)); prof.append((ob, z))
        prof.append((ob, z + naik))
    oe = o0 + 0.25 + baris * dalam
    ze = z0 + baris * naik
    prof.append((oe, ze + dinding_belakang)); prof.append((oe + 0.4, ze + dinding_belakang))
    if tebal_bawah: prof.append((oe + 0.4, z0 - 0.3))
    keliling = denah(kind, 0.0, **dk)
    verts, faces = [], []
    npf = len(prof)
    for (x, y, nx, ny) in keliling:
        for (o, z) in prof:
            verts.append((x + nx * o, y + ny * o, z))
    nk = len(keliling)
    for i in range(nk):
        j = (i + 1) % nk
        for k in range(npf - 1):
            faces.append((i * npf + k, j * npf + k, j * npf + k + 1, i * npf + k + 1))
    me = bpy.data.meshes.new(nama); me.from_pydata(verts, [], faces); me.validate()
    ob = link(bpy.data.objects.new(nama, me))
    if m: ob.data.materials.append(m)
    info = [(o0 + 0.25 + (r + 0.45) * dalam, z0 + r * naik) for r in range(baris)]
    return ob, info


def tribun_lurus(nama, x0, x1, y0, baris, dalam=0.8, naik=0.4, z0=0.0, arah=1, m=None, dinding_depan=1.1, dinding_belakang=2.5):
    """Tribun lurus sejajar X dari x0..x1; depan di y0, naik ke arah `arah` (+1 = +Y). Kembalikan (obj, info [(y_tengah, z)])."""
    prof = [(0, z0 - 0.3), (0, z0 + dinding_depan), (0.25, z0 + dinding_depan), (0.25, z0)]
    for r in range(baris):
        oa, ob = 0.25 + r * dalam, 0.25 + (r + 1) * dalam
        z = z0 + r * naik
        prof += [(oa, z), (ob, z), (ob, z + naik)]
    oe = 0.25 + baris * dalam; ze = z0 + baris * naik
    prof += [(oe, ze + dinding_belakang), (oe + 0.4, ze + dinding_belakang), (oe + 0.4, z0 - 0.3)]
    verts, faces = [], []
    for x in (x0, x1):
        for (o, z) in prof:
            verts.append((x, y0 + arah * o, z))
    n = len(prof)
    for k in range(n - 1):
        f = (k, n + k, n + k + 1, k + 1)
        faces.append(f if arah > 0 else tuple(reversed(f)))
    # tutup ujung
    me = bpy.data.meshes.new(nama); me.from_pydata(verts, [], faces); me.validate()
    ob = link(bpy.data.objects.new(nama, me))
    if m: ob.data.materials.append(m)
    info = [(y0 + arah * (0.25 + (r + 0.45) * dalam), z0 + r * naik) for r in range(baris)]
    return ob, info


# ---------------------------------------------------------------- bahan atribut instans
def mat_instans(nama, attr="warna", rough=0.5, spec=0.3, gelap=1.0):
    """Bahan yang mengambil Base Color dari atribut instans `attr` (FLOAT_COLOR)."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    at = N.new("ShaderNodeAttribute"); at.attribute_type = "INSTANCER"; at.attribute_name = attr
    if gelap != 1.0:
        mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1.0
        Lk.new(at.outputs["Color"], mx.inputs[6]); mx.inputs[7].default_value = (gelap, gelap, gelap, 1)
        Lk.new(mx.outputs[2], b.inputs["Base Color"])
    else:
        Lk.new(at.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    setin(b, ["Specular IOR Level", "Specular"], spec)
    return m


def _gabung(nama, objs):
    """Gabung objek-objek mesh jadi satu (posisi dunia dipertahankan)."""
    import bmesh
    bpy.context.view_layer.update()
    bm = bmesh.new(); mats = []
    for o in objs:
        me = o.data.copy()
        me.transform(o.matrix_world)
        peta = []
        for m in me.materials:
            if m not in mats: mats.append(m)
            peta.append(mats.index(m))
        n0 = len(bm.faces)
        bm.from_mesh(me)
        bm.faces.ensure_lookup_table()
        for f in bm.faces[n0:]:
            f.material_index = peta[f.material_index] if peta else 0
        bpy.data.meshes.remove(me)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    for m in mats: me.materials.append(m)
    for o in objs: bpy.data.objects.remove(o, do_unlink=True)
    return link(bpy.data.objects.new(nama, me))


def sumber_kursi(nama="SRC_kursi", w=0.46, sandaran=0.36):
    """Kursi tunggal stadion (dudukan + sandaran plastik, satu bahan atribut) menghadap −Y, alas di z 0."""
    c = PK.sumber_koleksi(nama)
    if c.objects: return c.objects[0]
    m = mat_instans("kursi_inst", rough=0.38, spec=0.5)
    a = box(nama + "_dd", (w, 0.40, 0.06), (0, 0.0, 0.42), m, bevel=0.02)
    s = box(nama + "_sd", (w, 0.05, sandaran), (0, 0.2, 0.42 + sandaran / 2), m, rot=(-0.18, 0, 0), bevel=0.02)
    kaki = box(nama + "_kk", (0.08, 0.3, 0.42), (0, 0.06, 0.21), mat("kaki_kursi", "#3a3e44", metal=0.6, rough=0.4), bevel=0.01)
    ob = _gabung(nama, [a, s, kaki])
    PK.pindah_ke(ob, c)
    return ob


def sumber_orang(nama, pose="duduk"):
    """Orang sederhana untuk kerumunan jauh: badan (warna baju), kepala & tangan (kulit), celana gelap. Menghadap −Y, alas z 0.
    pose: duduk (pinggul di z 0.45, untuk ditaruh di titik kursi) · berdiri · angkat (berdiri, kedua tangan terangkat)."""
    c = PK.sumber_koleksi(nama)
    if c.objects: return c.objects[0]
    mb = mat_instans("baju_inst", "warna", rough=0.75)
    mk = mat_instans("kulit_inst", "kulit", rough=0.55)
    mc = mat("celana_kerumunan", "#24262c", rough=0.8)
    mr = mat("rambut_kerumunan", "#1a1614", rough=0.7)
    ob = []
    if pose == "duduk":
        ob.append(cyl(nama + "_paha", 0.09, 0.42, (0, -0.2, 0.5), mc, rot=(math.pi / 2, 0, 0), bevel=0))
        ob.append(cyl(nama + "_betis", 0.075, 0.45, (0, -0.4, 0.24), mc, bevel=0))
        zb = 0.52
    else:
        ob.append(cyl(nama + "_kaki", 0.13, 0.86, (0, 0, 0.43), mc, r2=0.1, bevel=0))
        zb = 0.86
    ob.append(cyl(nama + "_badan", 0.2, 0.6, (0, 0, zb + 0.3), mb, r2=0.17, bevel=0.05))
    ob.append(sphere(nama + "_kepala", 0.115, (0, -0.01, zb + 0.75), mk, seg=12))
    ob.append(sphere(nama + "_rambut", 0.118, (0, 0.02, zb + 0.79), mr, scale=(1, 1, 0.75), seg=12))
    if pose == "angkat":
        for sx in (-1, 1):
            ob.append(cyl(nama + f"_lengan{sx}", 0.04, 0.55, (sx * 0.27, -0.02, zb + 0.85), mb, rot=(0, sx * 0.35, 0), bevel=0))
            ob.append(sphere(nama + f"_tgn{sx}", 0.055, (sx * 0.38, -0.02, zb + 1.15), mk, seg=8))
    else:
        for sx in (-1, 1):
            ob.append(cyl(nama + f"_lengan{sx}", 0.05, 0.5, (sx * 0.22, -0.08, zb + 0.32), mb, rot=(0.35, 0, 0), bevel=0))
    o = _gabung(nama, ob)
    PK.pindah_ke(o, c)
    return o


def _gn_instans(nama, sumber, amp=0.0, w=6.0):
    """Node group: instans `sumber` di tiap titik, rotasi Z = atribut rz, skala = atribut s, goyang Z = amp·sin(t·w + fase)."""
    ng = bpy.data.node_groups.new(nama, "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes; Lk = ng.links
    gi = N.new("NodeGroupInput"); go = N.new("NodeGroupOutput")
    geo = gi.outputs[0]
    if amp:
        st = N.new("GeometryNodeInputSceneTime")
        fa = N.new("GeometryNodeInputNamedAttribute"); fa.data_type = "FLOAT"; fa.inputs["Name"].default_value = "fase"
        mul = N.new("ShaderNodeMath"); mul.operation = "MULTIPLY"; mul.inputs[1].default_value = w
        Lk.new(st.outputs["Seconds"], mul.inputs[0])
        add = N.new("ShaderNodeMath"); add.operation = "ADD"; Lk.new(mul.outputs[0], add.inputs[0]); Lk.new(fa.outputs["Attribute"], add.inputs[1])
        sn = N.new("ShaderNodeMath"); sn.operation = "SINE"; Lk.new(add.outputs[0], sn.inputs[0])
        ab = N.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; Lk.new(sn.outputs[0], ab.inputs[0])   # loncat-loncat (tak pernah di bawah 0)
        am = N.new("GeometryNodeInputNamedAttribute"); am.data_type = "FLOAT"; am.inputs["Name"].default_value = "amp"
        m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY"; Lk.new(ab.outputs[0], m2.inputs[0]); Lk.new(am.outputs["Attribute"], m2.inputs[1])
        cx = N.new("ShaderNodeCombineXYZ"); Lk.new(m2.outputs[0], cx.inputs["Z"])
        sp = N.new("GeometryNodeSetPosition"); Lk.new(geo, sp.inputs["Geometry"]); Lk.new(cx.outputs[0], sp.inputs["Offset"])
        geo = sp.outputs["Geometry"]
    oi = N.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = sumber
    try: oi.inputs["As Instance"].default_value = True
    except Exception: pass
    rz = N.new("GeometryNodeInputNamedAttribute"); rz.data_type = "FLOAT"; rz.inputs["Name"].default_value = "rz"
    cr = N.new("ShaderNodeCombineXYZ"); Lk.new(rz.outputs["Attribute"], cr.inputs["Z"])
    sc = N.new("GeometryNodeInputNamedAttribute"); sc.data_type = "FLOAT"; sc.inputs["Name"].default_value = "s"
    ip = N.new("GeometryNodeInstanceOnPoints")
    Lk.new(geo, ip.inputs["Points"]); Lk.new(oi.outputs["Geometry"], ip.inputs["Instance"])
    Lk.new(cr.outputs[0], ip.inputs["Rotation"]); Lk.new(sc.outputs["Attribute"], ip.inputs["Scale"])
    Lk.new(ip.outputs["Instances"], go.inputs[0])
    return ng


def sebar(nama, sumber, titik, amp=0.0, w=6.0, parent=None):
    """titik = [(x, y, z, rz, warna_hex, kulit_hex, fase, s[, amp])] → objek ber-GN yang menginstans `sumber`."""
    me = bpy.data.meshes.new(nama)
    me.vertices.add(len(titik))
    me.vertices.foreach_set("co", [c for t in titik for c in (t[0], t[1], t[2])])
    me.update()
    cache = {}
    warna = lambda h: cache.setdefault(h, (*lin(h), 1.0))
    for nm, tipe, nilai in (("rz", "FLOAT", [t[3] for t in titik]), ("fase", "FLOAT", [t[6] for t in titik]),
                            ("s", "FLOAT", [t[7] for t in titik]), ("amp", "FLOAT", [t[8] if len(t) > 8 else amp for t in titik])):
        me.attributes.new(nm, tipe, "POINT").data.foreach_set("value", nilai)
    me.attributes.new("warna", "FLOAT_COLOR", "POINT").data.foreach_set("color", [c for t in titik for c in warna(t[4])])
    me.attributes.new("kulit", "FLOAT_COLOR", "POINT").data.foreach_set("color", [c for t in titik for c in warna(t[5])])
    ob = link(bpy.data.objects.new(nama, me))
    md = ob.modifiers.new("inst", "NODES"); md.node_group = _gn_instans("gn_" + nama, sumber, amp=1.0 if amp or any(len(t) > 8 for t in titik) else 0.0, w=w)
    if parent: ob.parent = parent
    return ob


def rz_ke_dalam(nx, ny):
    """Rotasi Z agar benda yang menghadap −Y menghadap ke dalam (lawan normal keluar)."""
    return math.atan2(nx, -ny) + math.pi


# ---------------------------------------------------------------- isi kursi & penonton di tribun sapu
def isi_tribun(nama, kind, info, jarak=0.5, warna_kursi=lambda i, r, x, y: "#c0202a", penonton=0.0, berdiri=0.0,
               baju=None, kulit=None, seed=1, sektor=None, amp=0.0, kursi=True, tanpa_orang=None, **dk):
    """Kursi di tiap baris `info` + penonton (proporsi duduk `penonton`, sebagian `berdiri`). sektor(x, y) → False = kosong."""
    rr = random.Random(seed)
    baju = baju or ["#c8202a", "#d8d8d8", "#20242c", "#c8202a", "#3a5a8a"]
    kulit = kulit or ["#e9cdb4", "#d2ab8c", "#b98a68", "#f2dcc8"]
    ks, dd, bd = [], [], []
    for r, (o, z) in enumerate(info):
        for i, (x, y, nx, ny) in enumerate(_rapatkan(denah(kind, o, **dk), jarak)):
            if sektor and not sektor(x, y): continue
            rz = rz_ke_dalam(nx, ny)
            if kursi:
                ks.append((x, y, z, rz, warna_kursi(i, r, x, y), "#000000", 0.0, 1.0))
            u = rr.random()
            if tanpa_orang and tanpa_orang(x, y): continue
            if u < penonton:
                t = (x + nx * 0.05, y + ny * 0.05, z, rz + rr.uniform(-0.15, 0.15), rr.choice(baju), rr.choice(kulit), rr.uniform(0, 6.28),
                     rr.uniform(0.92, 1.06))
                (bd if rr.random() < berdiri else dd).append(t)
    obs = {}
    if ks: obs["kursi"] = sebar(nama + "_kursi", sumber_kursi(), ks)
    if dd: obs["duduk"] = sebar(nama + "_duduk", sumber_orang("SRC_duduk", "duduk"), dd, amp=amp * 0.3)
    if bd: obs["berdiri"] = sebar(nama + "_berdiri", sumber_orang("SRC_berdiri", "berdiri"), bd, amp=amp)
    return obs


# ---------------------------------------------------------------- lapangan, lintasan, lampu
def mat_rumput(nama="rumput_garis", c1="#3f8a32", c2="#4f9e3c", lebar=0.09):
    """Rumput dengan garis potong (pita bergantian sepanjang X)."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["Object"], sep.inputs[0])
    wv = N.new("ShaderNodeMath"); wv.operation = "MULTIPLY"; wv.inputs[1].default_value = lebar; Lk.new(sep.outputs["X"], wv.inputs[0])
    fl = N.new("ShaderNodeMath"); fl.operation = "FLOOR"; Lk.new(wv.outputs[0], fl.inputs[0])
    md = N.new("ShaderNodeMath"); md.operation = "MODULO"; md.inputs[1].default_value = 2.0; Lk.new(fl.outputs[0], md.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; Lk.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; Lk.new(md.outputs[0], mx.inputs["Factor"])
    mx.inputs[6].default_value = (*lin(c1), 1); mx.inputs[7].default_value = (*lin(c2), 1)
    mx2 = N.new("ShaderNodeMix"); mx2.data_type = "RGBA"; mx2.blend_type = "MULTIPLY"; mx2.inputs["Factor"].default_value = 0.25
    Lk.new(mx.outputs[2], mx2.inputs[6]); Lk.new(nz.outputs["Color"], mx2.inputs[7])
    Lk.new(mx2.outputs[2], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.85
    return m


def lapangan(nama="lapangan", panjang=105, lebar=68, luas=(130, 90), gawang=True):
    """Rumput bergaris + garis putih (tepi, tengah, lingkaran, kotak penalti) + gawang. Pusat (0,0), panjang sepanjang X."""
    root = empty(nama)
    box(nama + "_rumput", (luas[0], luas[1], 0.1), (0, 0, -0.05), mat_rumput(), parent=root, bevel=0)
    wm = mat("garis_lapangan", "#f4f4ee", rough=0.7, emit="#f4f4ee", strength=0.05)
    t = 0.12; z = 0.006
    hx, hy = panjang / 2, lebar / 2
    for sy in (-1, 1): box(f"{nama}_gs{sy}", (panjang, t, 0.01), (0, sy * hy, z), wm, parent=root, bevel=0)
    for sx in (-1, 1): box(f"{nama}_gg{sx}", (t, lebar, 0.01), (sx * hx, 0, z), wm, parent=root, bevel=0)
    box(nama + "_gt", (t, lebar, 0.01), (0, 0, z), wm, parent=root, bevel=0)
    o = torus(nama + "_lingkar", 9.15, t / 2, (0, 0, z), wm, parent=root, seg=64); o.scale = (1, 1, 0.1)
    for sx in (-1, 1):
        x0 = sx * hx
        box(f"{nama}_kp{sx}a", (t, 40.3, 0.01), (x0 - sx * 16.5, 0, z), wm, parent=root, bevel=0)
        for sy in (-1, 1): box(f"{nama}_kp{sx}{sy}", (16.5, t, 0.01), (x0 - sx * 8.25, sy * 20.15, z), wm, parent=root, bevel=0)
        box(f"{nama}_kk{sx}a", (t, 18.3, 0.01), (x0 - sx * 5.5, 0, z), wm, parent=root, bevel=0)
        for sy in (-1, 1): box(f"{nama}_kk{sx}{sy}", (5.5, t, 0.01), (x0 - sx * 2.75, sy * 9.15, z), wm, parent=root, bevel=0)
        if gawang: gawang_bola(f"{nama}_gw{sx}", (x0, 0, 0), sx, parent=root)
    return root


def gawang_bola(nama, loc, sisi, parent=None):
    root = empty(nama, loc, parent)
    pm = mat("tiang_gawang", "#f6f6f2", rough=0.3)
    jm = mat_alpha("jaring", "#f0f0f0", 0.35, rough=0.8)
    for sy in (-1, 1): rod(f"{nama}_t{sy}", (0, sy * 3.66, 0), (0, sy * 3.66, 2.44), 0.06, pm, parent=root)
    rod(nama + "_mistar", (0, -3.66, 2.44), (0, 3.66, 2.44), 0.06, pm, parent=root)
    box(nama + "_jaring_b", (0.02, 7.3, 2.4), (sisi * 2.0, 0, 1.2), jm, parent=root, bevel=0)
    box(nama + "_jaring_a", (2.0, 7.3, 0.02), (sisi * 1.0, 0, 2.42), jm, parent=root, bevel=0)
    for sy in (-1, 1): box(f"{nama}_jaring_s{sy}", (2.0, 0.02, 2.4), (sisi * 1.0, sy * 3.66, 1.2), jm, parent=root, bevel=0)
    return root


def lintasan(nama, o_dalam=0.0, o_luar=9.8, warna="#b8432e", **dk):
    """Lintasan atletik merah di denah oval antara offset o_dalam..o_luar + garis lajur putih."""
    a = denah("oval", o_dalam, **dk); b = denah("oval", o_luar, **dk)
    verts = [(x, y, 0.01) for x, y, _, _ in a] + [(x, y, 0.01) for x, y, _, _ in b]
    n = len(a)
    faces = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new(nama); me.from_pydata(verts, [], faces)
    ob = link(bpy.data.objects.new(nama, me))
    ob.data.materials.append(mat("lintasan_" + warna, warna, rough=0.85))
    wm = mat("garis_lajur", "#efe8e0", rough=0.6)
    for k in range(1, 8):
        o = o_dalam + k * (o_luar - o_dalam) / 8
        pts = denah("oval", o, **dk)
        cv = bpy.data.curves.new(f"{nama}_lj{k}", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.025; cv.bevel_resolution = 0
        sp = cv.splines.new("POLY"); sp.points.add(len(pts)); sp.use_cyclic_u = True
        for i, (x, y, _, _) in enumerate(pts + [pts[0]]): sp.points[i].co = (x, y, 0.02, 1)
        lo = link(bpy.data.objects.new(f"{nama}_lj{k}", cv)); lo.data.materials.append(wm); lo.scale = (1, 1, 0.2)
    return ob


def menara_lampu(nama, loc, tinggi=40, arah_ke=(0, 0, 0), energi=0.0, warna="#f4f6ff"):
    root = empty(nama, loc)
    lg = mat("menara_baja", "#c8ccd0", metal=0.7, rough=0.35)
    G(cyl(nama + "_tiang", 0.6, tinggi, (0, 0, tinggi / 2), lg, r2=0.35, parent=root, seg=12), 0.02)
    kp = box(nama + "_kepala", (7, 0.6, 4), (0, 0, tinggi + 1.5), lg, parent=root, bevel=0.1)
    d = Vector(arah_ke) - Vector(loc); kp.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.pi / 2)
    lm = mat("lampu_sorot", "#ffffff", emit=warna, strength=8.0 if energi else 0.6)
    for i in range(4):
        for j in range(3):
            box(f"{nama}_l{i}{j}", (1.3, 0.15, 0.9), (-2.4 + i * 1.6, -0.35, tinggi + 0.3 + j * 1.2), lm, parent=kp, bevel=0)
    if energi:
        L_ = lampu(nama + "_sorot", "SPOT", energi, warna, (loc[0], loc[1], tinggi + 1.5)); arahkan(L_, arah_ke)
        L_.data.spot_size = math.radians(70); L_.data.spot_blend = 0.6
    return root


def papan_reklame(nama, x0, x1, y, rz=0.0, tinggi=0.9, warna=("#1d4e89", "#e8e8e8", "#c8202a", "#f2c14e"), seed=3):
    """Deret papan reklame rendah tanpa tulisan merek (blok warna & garis)."""
    rr = random.Random(seed)
    root = empty(nama, (0, 0, 0))
    x = x0
    k = 0
    while x < x1:
        w = rr.uniform(5, 9)
        c = rr.choice(warna)
        G(box(f"{nama}{k}", (w, 0.12, tinggi), (x + w / 2, y, tinggi / 2), mat("rek_" + c, c, rough=0.4, emit=c, strength=0.15), parent=root,
              bevel=0.01), 0.004)
        box(f"{nama}{k}_g", (w * 0.6, 0.13, 0.12), (x + w / 2, y, tinggi * 0.55), mat("rek_garis", "#ffffff", emit="#ffffff", strength=0.3),
            parent=root, bevel=0)
        x += w + 0.05; k += 1
    root.rotation_euler.z = rz
    return root


def isi_lurus(nama, x0, x1, info, jarak=0.5, peluang=1.0, baju=None, kulit=None, pose="berdiri", seed=1, rz=0.0, amp=0.0,
              kepadatan=None, parent=None, acak_x=0.12):
    """Penonton di tribun lurus (info [(y, z)] dari tribun_lurus, x0..x1). kepadatan(x, baris) → peluang (menimpa `peluang`)."""
    rr = random.Random(seed)
    baju = baju or ["#c8202a", "#e8e6e0", "#3a5a8a", "#c9b48a", "#5a5e66", "#20242c"]
    kulit = kulit or ["#e9cdb4", "#dcb89c", "#c9a283", "#f2dcc8"]
    pts = []
    for r, (y, z) in enumerate(info):
        x = x0 + rr.uniform(0, jarak)
        while x < x1:
            p = kepadatan(x, r) if kepadatan else peluang
            if rr.random() < p:
                pts.append((x + rr.uniform(-acak_x, acak_x), y + rr.uniform(-0.08, 0.08), z, rz + rr.uniform(-0.35, 0.35), rr.choice(baju),
                            rr.choice(kulit), rr.uniform(0, 6.28), rr.uniform(0.9, 1.07)))
            x += jarak * rr.uniform(0.85, 1.15)
    src = sumber_orang("SRC_" + pose, pose)
    return sebar(nama, src, pts, amp=amp, parent=parent) if pts else None


def pagar_kawat(nama, titik_bawah, tinggi, m_tiang, m_kawat, tiap=2.5, mata=0.12, parent=None, condong=None):
    """Pagar kawat: polyline titik_bawah [(x,y,z)], panel kawat (wireframe) + tiang tiap `tiap` m. condong=(dx,dy,dz) = bagian atas
    melengkung (pagar depan Hillsborough: puncak condong ke arah tribun)."""
    root = empty(nama, (0, 0, 0), parent)
    rapat = []
    for i in range(len(titik_bawah) - 1):
        a, b = Vector(titik_bawah[i]), Vector(titik_bawah[i + 1]); m_ = max(1, int((b - a).length / mata))
        rapat += [tuple(a + (b - a) * (j / m_)) for j in range(m_)]
    rapat.append(tuple(titik_bawah[-1]))
    verts, faces = [], []
    n = len(rapat)
    tingkat = max(2, int(tinggi / mata))
    for i, p in enumerate(rapat):
        for k in range(tingkat + 1):
            verts.append((p[0], p[1], p[2] + tinggi * k / tingkat))
    for i in range(n - 1):
        for k in range(tingkat):
            a = i * (tingkat + 1) + k; b = (i + 1) * (tingkat + 1) + k
            faces.append((a, b, b + 1, a + 1))
    me = bpy.data.meshes.new(nama + "_kw"); me.from_pydata(verts, [], faces)
    kw = link(bpy.data.objects.new(nama + "_kw", me)); kw.parent = root; kw.data.materials.append(m_kawat)
    # subdiv horizontal: mesh sudah tiap `mata` vertikal; tambahkan potongan horizontal lewat subdivide sederhana
    wf = kw.modifiers.new("kawat", "WIREFRAME"); wf.thickness = 0.012; wf.use_replace = True
    # tiang & rel atas
    for i in range(len(titik_bawah) - 1):
        a, b = Vector(titik_bawah[i]), Vector(titik_bawah[i + 1])
        d = (b - a).length; k = 0
        while k * tiap <= d:
            p = a + (b - a) * (k * tiap / d)
            rod(f"{nama}_t{i}_{k}", p, p + Vector((0, 0, tinggi)), 0.06, m_tiang, parent=root)
            if condong:
                rod(f"{nama}_c{i}_{k}", p + Vector((0, 0, tinggi)), p + Vector((0, 0, tinggi)) + Vector(condong), 0.03, m_tiang, parent=root)
            k += 1
        rod(f"{nama}_ra{i}", a + Vector((0, 0, tinggi)), b + Vector((0, 0, tinggi)), 0.035, m_tiang, parent=root)
        rod(f"{nama}_rb{i}", a + Vector((0, 0, 0.05)), b + Vector((0, 0, 0.05)), 0.035, m_tiang, parent=root)
        if condong:
            rod(f"{nama}_rc{i}", a + Vector((0, 0, tinggi)) + Vector(condong), b + Vector((0, 0, tinggi)) + Vector(condong), 0.03, m_tiang, parent=root)
    return root


# ---------------------------------------------------------------- cincin, atap, lingkungan
def cincin(nama, kind, o0, o1, z0, z1, m, tebal=0.0, n_busur=48, **dk):
    """Pita datar/miring mengelilingi denah antara offset o0 (tinggi z0) dan o1 (tinggi z1)."""
    a = denah(kind, o0, n_busur=n_busur, **dk); b = denah(kind, o1, n_busur=n_busur, **dk)
    verts = [(x, y, z0) for x, y, _, _ in a] + [(x, y, z1) for x, y, _, _ in b]
    n = len(a)
    faces = [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    me = bpy.data.meshes.new(nama); me.from_pydata(verts, [], faces)
    ob = link(bpy.data.objects.new(nama, me)); ob.data.materials.append(m)
    if tebal:
        sl = ob.modifiers.new("tebal", "SOLIDIFY"); sl.thickness = tebal
    return ob


def rangka_ruang(nama, kind, o0, o1, z0, z1, m, sel=4.0, tebal=0.09, lapis=2.2, **dk):
    """Rangka baja ruang (space frame): dua lapis kisi (wireframe) di atas pita cincin, sel ±`sel` m."""
    obs = []
    for k, (dz, geser) in enumerate(((0.0, 0.0), (-lapis, 0.5))):
        a = SD_rapat(kind, o0, sel, geser, **dk)
        nk = len(a)
        nr = max(2, int(abs(o1 - o0) / sel))
        verts, faces = [], []
        for r in range(nr + 1):
            o = o0 + (o1 - o0) * (r + geser * (r < nr)) / nr
            z = z0 + (z1 - z0) * (o - o0) / (o1 - o0) + dz
            for (x, y, nx, ny) in a:
                verts.append((x + nx * (o - o0), y + ny * (o - o0), z))
        for r in range(nr):
            for i in range(nk):
                j = (i + 1) % nk
                faces.append((r * nk + i, r * nk + j, (r + 1) * nk + j, (r + 1) * nk + i))
        me = bpy.data.meshes.new(f"{nama}{k}"); me.from_pydata(verts, [], faces)
        ob = link(bpy.data.objects.new(f"{nama}{k}", me)); ob.data.materials.append(m)
        wf = ob.modifiers.new("kisi", "WIREFRAME"); wf.thickness = tebal; wf.use_replace = True
        obs.append(ob)
    return obs


def SD_rapat(kind, o, jarak, geser=0.0, **dk):
    p = _rapatkan(denah(kind, o, **dk), jarak)
    if geser:
        p = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, a[2], a[3]) for a, b in zip(p, p[1:] + p[:1])]
    return p


def sumber_pohon(nama="SRC_pohon"):
    c = PK.sumber_koleksi(nama)
    if c.objects: return c.objects[0]
    md = mat_instans("daun_inst", "warna", rough=0.85)
    bt = mat("batang_pohon", "#5a4632", rough=0.9)
    ob = [cyl(nama + "_btg", 0.35, 5.0, (0, 0, 2.5), bt, r2=0.25, bevel=0)]
    for (dx, dy, dz, r) in ((0, 0, 6.5, 3.2), (1.8, 0.6, 5.6, 2.4), (-1.6, -0.8, 5.8, 2.5), (0.3, 1.5, 7.6, 2.2)):
        ob.append(sphere(f"{nama}_d{dx}", r, (dx, dy, dz), md, seg=10))
    o = _gabung(nama, ob); PK.pindah_ke(o, c)
    return o


def hutan(nama, n, area, hindari, seed=5, hijau=("#3d6b2e", "#4d7d34", "#2f5a28", "#5a8a3a"), skala=(0.8, 1.5)):
    """Pohon instans acak di area (x0, x1, y0, y1); hindari(x, y) → True = jangan tanam."""
    rr = random.Random(seed); pts = []
    while len(pts) < n:
        x, y = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3])
        if hindari(x, y): continue
        pts.append((x, y, 0, rr.uniform(0, 6.28), rr.choice(hijau), "#000000", 0, rr.uniform(*skala)))
    return sebar(nama, sumber_pohon(), pts)


def mat_gedung(nama, dasar="#8fa3b5", jendela="#d8e4ee", lantai=3.4, kolom=2.0):
    """Fasad gedung kaca: kisi jendela prosedural (koordinat objek, proyeksi kotak)."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); br = N.new("ShaderNodeTexBrick")
    br.inputs["Scale"].default_value = 1.0; br.offset = 0.0
    br.inputs["Brick Width"].default_value = kolom; br.inputs["Row Height"].default_value = lantai
    br.inputs["Mortar Size"].default_value = 0.35
    br.inputs["Color1"].default_value = (*lin(jendela), 1); br.inputs["Color2"].default_value = (*lin(dasar), 1)
    br.inputs["Mortar"].default_value = (*lin("#e8e8e4"), 1)
    mp = N.new("ShaderNodeMapping"); Lk.new(tc.outputs["Object"], mp.inputs["Vector"])
    sx = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["Object"], sx.inputs[0])
    ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; Lk.new(sx.outputs["X"], ad.inputs[0]); Lk.new(sx.outputs["Y"], ad.inputs[1])
    cx = N.new("ShaderNodeCombineXYZ"); Lk.new(ad.outputs[0], cx.inputs["X"]); Lk.new(sx.outputs["Z"], cx.inputs["Y"])
    Lk.new(cx.outputs[0], br.inputs["Vector"])
    Lk.new(br.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.2
    setin(b, ["Specular IOR Level", "Specular"], 0.6); b.inputs["Metallic"].default_value = 0.3
    return m


def kota(nama, n, area, hindari, seed=9, tinggi=(25, 160)):
    rr = random.Random(seed)
    ms = [mat_gedung("gedung_a"), mat_gedung("gedung_b", "#b9b2a4", "#7e8c98"), mat_gedung("gedung_c", "#e8e6e0", "#6f8aa2", 3.2, 1.6)]
    k = 0
    while k < n:
        x, y = rr.uniform(area[0], area[1]), rr.uniform(area[2], area[3])
        if hindari(x, y): continue
        w, d, h = rr.uniform(18, 40), rr.uniform(18, 35), rr.uniform(*tinggi)
        box(f"{nama}{k}", (w, d, h), (x, y, h / 2), rr.choice(ms), rot=(0, 0, rr.uniform(-0.3, 0.3)), bevel=0)
        k += 1


def langit_awan(bawah, tengah, atas, awan="#f4f4f2", cakupan=0.5, kuat=1.0, skala=2.2, gelap_awan="#b9bec6"):
    """Langit gradien + awan noise (arah pandang). cakupan 0..1 (mendung Malang ±0.7, cerah Jakarta ±0.35)."""
    w = bpy.data.worlds.new("langit_awan"); scn.world = w; w.use_nodes = True
    N = w.node_tree.nodes; Lk = w.node_tree.links; bg = N["Background"]
    tc = N.new("ShaderNodeTexCoord"); sep = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["Generated"], sep.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.05; mr.inputs["From Max"].default_value = 0.55
    Lk.new(sep.outputs["Z"], mr.inputs["Value"])
    rp = N.new("ShaderNodeValToRGB"); Lk.new(mr.outputs["Result"], rp.inputs["Fac"])
    el = rp.color_ramp.elements; el.new(0.22)
    for e, c in zip(el, (bawah, tengah, atas)): e.color = (*lin(c), 1)
    # awan: noise pada arah pandang dibagi z (langit "datar"), memudar dekat cakrawala
    dv = N.new("ShaderNodeVectorMath"); dv.operation = "DIVIDE"
    zz = N.new("ShaderNodeMath"); zz.operation = "MAXIMUM"; Lk.new(sep.outputs["Z"], zz.inputs[0]); zz.inputs[1].default_value = 0.08
    cz = N.new("ShaderNodeCombineXYZ"); Lk.new(zz.outputs[0], cz.inputs["X"]); Lk.new(zz.outputs[0], cz.inputs["Y"]); Lk.new(zz.outputs[0], cz.inputs["Z"])
    Lk.new(tc.outputs["Generated"], dv.inputs[0]); Lk.new(cz.outputs[0], dv.inputs[1])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = skala; nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.62; Lk.new(dv.outputs[0], nz.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); Lk.new(nz.outputs["Fac"], cr.inputs["Fac"])
    e = cr.color_ramp.elements; e[0].position = 1.0 - cakupan * 0.55 - 0.15; e[1].position = e[0].position + 0.18
    e[0].color = (0, 0, 0, 1); e[1].color = (1, 1, 1, 1)
    # bayangan dalam awan
    sh = N.new("ShaderNodeValToRGB"); Lk.new(nz.outputs["Fac"], sh.inputs["Fac"])
    sh.color_ramp.elements[0].position = 0.45; sh.color_ramp.elements[1].position = 0.75
    sh.color_ramp.elements[0].color = (*lin(gelap_awan), 1); sh.color_ramp.elements[1].color = (*lin(awan), 1)
    hz = N.new("ShaderNodeMapRange"); Lk.new(sep.outputs["Z"], hz.inputs["Value"]); hz.inputs["From Min"].default_value = 0.0
    hz.inputs["From Max"].default_value = 0.12
    mm = N.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; Lk.new(cr.outputs["Color"], mm.inputs[0]); Lk.new(hz.outputs["Result"], mm.inputs[1])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; Lk.new(mm.outputs[0], mx.inputs["Factor"])
    Lk.new(rp.outputs["Color"], mx.inputs[6]); Lk.new(sh.outputs["Color"], mx.inputs[7])
    Lk.new(mx.outputs[2], bg.inputs["Color"]); bg.inputs["Strength"].default_value = kuat
    return w


def gunung(nama, n, jarak, tinggi=(250, 700), warna="#7f8fa3", seed=4, sudut=(0, 360)):
    """Siluet pegunungan jauh (kerucut tumpul diratakan) di cincin `jarak`."""
    rr = random.Random(seed); m = mat("gunung_" + warna, warna, rough=1.0)
    for k in range(n):
        a = math.radians(rr.uniform(*sudut)); h = rr.uniform(*tinggi); r = h * rr.uniform(2.0, 3.2)
        o = cyl(f"{nama}{k}", r, h, (jarak * math.cos(a), jarak * math.sin(a), h / 2 - 5), m, r2=r * 0.12, seg=24, bevel=0)
        o.scale = (1.0, rr.uniform(0.6, 1.0), 1.0)


def busur_panel(nama, pusat, r0, r1, a0, a1, m, n=24):
    """Panel lengkung (cincin sebagian) tegak di bidang XZ, menghadap +Y — ornamen fasad Kanjuruhan."""
    verts, faces = [], []
    for i in range(n + 1):
        t = a0 + (a1 - a0) * i / n
        for r in (r0, r1):
            verts.append((pusat[0] + r * math.cos(t), pusat[1], pusat[2] + r * math.sin(t) * 0.55))
    for i in range(n):
        faces.append((2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2))
    me = bpy.data.meshes.new(nama); me.from_pydata(verts, [], faces)
    ob = link(bpy.data.objects.new(nama, me)); ob.data.materials.append(m)
    sl = ob.modifiers.new("t", "SOLIDIFY"); sl.thickness = 0.08
    return ob


def mat_berlubang(nama, warna, skala=9.0):
    """Pelat berlubang (perforated): titik gelap teratur di atas warna dasar."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); vr = N.new("ShaderNodeTexVoronoi"); vr.inputs["Scale"].default_value = skala
    vr.inputs["Randomness"].default_value = 0.0; Lk.new(tc.outputs["Object"], vr.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); Lk.new(vr.outputs["Distance"], cr.inputs["Fac"])
    cr.color_ramp.elements[0].position = 0.18; cr.color_ramp.elements[1].position = 0.22
    cr.color_ramp.elements[0].color = (*lin("#20283a"), 1); cr.color_ramp.elements[1].color = (*lin(warna), 1)
    Lk.new(cr.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.4; b.inputs["Metallic"].default_value = 0.3
    return m
