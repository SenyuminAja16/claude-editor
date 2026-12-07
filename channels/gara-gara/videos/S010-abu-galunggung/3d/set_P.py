"""Set P — diorama peta Jawa Barat di meja studio (3k, 6d). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

3k  "Padahal gunungnya sekitar 150 kilometer jauhnya": relief Jawa Barat, Galunggung dengan gumpalan abu kapas yang melebar ke barat;
    benang merah ditarik dari gunung ke pesawat kecil (angka ±150 km ditempel di komposisi). Kamera dari atas miring, mundur pelan.
6d  "jalur udara yang kena abu ditutup": garis jalur udara merah menembus gumpalan abu dicoret (X), lalu garis baru hijau tergambar
    memutar menghindari gumpalan.
Meja di z 0.8; peta di bidang XY, barat = −X, utara = +Y. Satuan meter (peta ±1,8 m).
"""
import math, random
import bpy, bmesh
from mathutils import Vector, noise
from umum import *
import umum as U
import pustaka as PK
import set_G as SG

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.42, hangat=0.06, hidup=0.3)
Z = 0.82
GUNUNG = Vector((0.35, -0.12, Z))
PESAWAT = Vector((-0.32, -0.3, Z + 0.16))


def _di_daratan(x, y):
    """Garis besar pulau Jawa Barat yang disederhanakan (bentuk elips memanjang + tanjung)."""
    u = x / 0.95; v = (y + 0.02 * math.sin(x * 4)) / 0.32
    return u * u + v * v < 1.0 or ((x + 0.9) ** 2 / 0.02 + (y - 0.15) ** 2 / 0.03 < 1)


def relief(nama):
    me = bpy.data.meshes.new(nama); bm = bmesh.new(); n = 120; vs = {}
    for i in range(n + 1):
        for j in range(n // 2 + 1):
            x = -1.0 + 2.0 * i / n; y = -0.5 + 1.0 * j / (n // 2)
            h = 0.0
            if _di_daratan(x, y):
                h = 0.022 + 0.03 * max(0.0, noise.noise(Vector((x * 3, y * 3, 1.7)))) + 0.02 * (1 - abs(y + 0.1) / 0.4)
                d = math.hypot(x - GUNUNG.x, y - GUNUNG.y)
                h += 0.09 * max(0.0, 1 - d / 0.12) ** 1.5
            vs[i, j] = bm.verts.new((x, y, Z + h))
    for i in range(n):
        for j in range(n // 2):
            bm.faces.new((vs[i, j], vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]))
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    m = bpy.data.materials.new(nama + "_m"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    geo = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sp.inputs[0])
    mr = N.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = Z + 0.002; mr.inputs["From Max"].default_value = Z + 0.09
    L.new(sp.outputs["Z"], mr.inputs["Value"])
    cr = N.new("ShaderNodeValToRGB"); el = cr.color_ramp.elements
    el[0].position = 0.0; el[0].color = (*lin("#1a6ab8"), 1)          # laut biru (cat)
    e1 = el.new(0.12); e1.color = (*lin("#e8dcb0"), 1)                # pantai
    e2 = el.new(0.2); e2.color = (*lin("#3e9a32"), 1)                 # dataran hijau
    el[1].position = 0.8; el[1].color = (*lin("#8a6a4a"), 1)          # pegunungan cokelat
    L.new(mr.outputs["Result"], cr.inputs[0]); L.new(cr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.75
    ob.data.materials.append(m)
    return ob


def garis_putus(nama, titik, m, f0, f1, tebal=0.004, z=0.0):
    """Garis dari potongan rod sepanjang titik[]; tiap potongan muncul berurutan f0..f1 (tergambar)."""
    seg = []
    for k in range(len(titik) - 1):
        p, q = Vector(titik[k]), Vector(titik[k + 1])
        o = rod(f"{nama}{k}", tuple(p), tuple(q), tebal, m)
        f = f0 + int((f1 - f0) * k / max(1, len(titik) - 2))
        tampak(o, 1, False); tampak(o, f, True)
        seg.append(o)
    return seg


def pesawat_kecil(nama, loc, rz):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    putih = mat("model_putih", "#f2f2ee", rough=0.4)
    cyl(nama + "_badan", 0.012, 0.11, (0, 0, 0), putih, rot=(0, math.pi / 2, 0), parent=root, seg=14)
    box(nama + "_sayap", (0.035, 0.12, 0.003), (-0.005, 0, -0.003), putih, rot=(0, 0, 0), parent=root, bevel=0.001)
    box(nama + "_ekor", (0.02, 0.002, 0.025), (-0.05, 0, 0.012), mat("model_ekor", "#1f3354", rough=0.4), parent=root, bevel=0.001)
    rod(nama + "_tiang", (0, 0, -0.16), (0, 0, -0.01), 0.0015, mat("kawat", "#c0c4c8", metal=0.8), parent=root)
    return root


def bangun():
    rr = random.Random(111)
    Langit("#2a2420", "#1a1614", "#0c0a08", 0.4)
    # meja kayu + kain gelap di sekitar + dinding studio
    G(box("meja", (2.6, 1.6, 0.06), (0, 0, Z - 0.04), mat_foto("meja_kayu", "PaintedWood008C", 1.0, tint="#7a5a3a", tint_kuat=0.4, kotor=0.2), bevel=0.01), 0.004)
    box("bingkai_peta", (2.06, 1.06, 0.03), (0, 0, Z - 0.005), mat("bingkai_peta", "#3a2a1e", rough=0.6), bevel=0.005)
    relief("relief_jawa")
    box("dinding_studio", (8, 0.1, 4), (0, 2.5, 2), mat("dinding_studio", "#3a3430", rough=0.9), bevel=0)
    # Galunggung: kawah kecil + gumpalan abu kapas melebar ke barat
    kapas = [mat(f"kapas{i}", c, rough=1.0) for i, c in enumerate(("#d8d0c8", "#c4bab0", "#e8e2da", "#b0a69c"))]
    for k in range(55):
        t = k / 55.0
        x = GUNUNG.x - t * 0.62 + rr.uniform(-0.03, 0.03); y = GUNUNG.y - t * 0.12 + rr.uniform(-0.06, 0.06)
        z = GUNUNG.z + 0.13 + 0.03 * math.sin(t * 3) + rr.uniform(-0.02, 0.03)
        r = 0.016 + 0.022 * t + rr.uniform(0, 0.008)
        PK._lumpy(sphere(f"kapas{k}", r, (x, y, z), kapas[k % 4], scale=(1.4, 1, 0.75), seg=16), kuat=r * 0.3, skala=r * 0.4, seed=k)
    for k in range(10):
        sphere(f"kapas_tiang{k}", 0.012 + k * 0.0015, (GUNUNG.x, GUNUNG.y, GUNUNG.z + 0.09 + k * 0.012), kapas[k % 4], seg=12)
    # papan nama kecil (tanpa teks di 3D; label di komposisi)
    for nm, p in (("pin_galunggung", GUNUNG + Vector((0, 0, 0.1))), ("pin_jakarta", Vector((-0.55, 0.22, Z + 0.03)))):
        rod(nm + "_t", tuple(p - Vector((0, 0, 0.06))), tuple(p + Vector((0, 0, 0.04))), 0.002, mat("pin_logam", "#c0c4c8", metal=0.8))
        sphere(nm + "_k", 0.012, tuple(p + Vector((0, 0, 0.045))), mat("pin_merah", "#d62828", rough=0.3), seg=12)
    ps = pesawat_kecil("ba_model", tuple(PESAWAT), math.radians(200))
    # 3k: benang merah ditarik dari gunung ke pesawat
    if "3k" in SET_SHOTS:
        a, b, _ = RANGE["3k"]
        p0 = GUNUNG + Vector((0, 0, 0.1)); p1 = PESAWAT
        n = 20; titik = [tuple(p0.lerp(p1, i / n) + Vector((0, 0, 0.02 * math.sin(math.pi * i / n)))) for i in range(n + 1)]
        for o in garis_putus("benang", titik, mat("benang_merah", "#e02a2a", rough=0.6), a + 8, a + 50, tebal=0.0018):
            tampak(o, b + 1, False)
        jari = empty("jari", tuple(p0)); jari.keyframe_insert("location", frame=a + 8)
        jari.location = p1; jari.keyframe_insert("location", frame=a + 50)
        sphere("ujung_jari", 0.018, (0, 0, 0.02), mat("kulit_jari", "#c99a76", rough=0.5), scale=(1, 1.6, 0.9), parent=jari, seg=12)
        tampak(jari, 1, False); tampak(jari, a + 4, True); tampak(jari, a + 60, False)
    # 6d: jalur udara merah menembus abu → dicoret X → jalur hijau baru memutar ke selatan
    if "6d" in SET_SHOTS:
        a, b, _ = RANGE["6d"]
        zz = Z + 0.2
        lama = [(-0.9, 0.05, zz), (-0.3, -0.05, zz), (0.2, -0.12, zz), (0.9, -0.2, zz)]
        merah = mat("jalur_merah", "#ff2a2a", emit="#ff2a2a", strength=1.5)
        for k in range(len(lama) - 1): tampak_shot(rod(f"jalur_lama{k}", lama[k], lama[k + 1], 0.005, merah), ["6d"])
        f_x = K("6d", "kena") if K("6d", "kena") else a + 15
        for k, (p, q) in enumerate((((-0.12, -0.16, zz + 0.01), (0.04, 0.0, zz + 0.01)), ((-0.12, 0.0, zz + 0.01), (0.04, -0.16, zz + 0.01)))):
            o = rod(f"coret{k}", p, q, 0.008, mat("coret_hitam", "#1a1a1a", rough=0.5)); tampak(o, 1, False); tampak(o, f_x + k * 4, True); tampak(o, b + 1, False)
        baru = [(-0.9, 0.05, zz)] + [(-0.6 + 0.12 * i, -0.15 - 0.28 * math.sin(math.pi * i / 10), zz) for i in range(11)] + [(0.9, -0.2, zz)]
        for o in garis_putus("jalur_baru", baru, mat("jalur_hijau", "#2aff7a", emit="#2aff7a", strength=1.5), K("6d", "ditutup") - 10, b - 4, tebal=0.006):
            tampak(o, b + 1, False)
    # cahaya: lampu meja hangat
    L_ = lampu("lampu_meja", "SPOT", 400, "#ffd9a0", (0.6, -0.9, 2.2), ukuran=0.2); arahkan(L_, (0, 0, Z)); L_.data.spot_size = 1.2; L_.data.spot_blend = 0.6
    L_ = lampu("isi_meja", "AREA", 40, "#c8d8ff", (-1.2, 1.0, 2.0), ukuran=1.5); arahkan(L_, (0, 0, Z))
    G(cyl("kap_lampu", 0.12, 0.15, (0.6, -0.9, 2.3), mat("kap", "#2a4a3a", rough=0.4), r2=0.04, seg=20), 0.003)
    cam("3k", (0.03, -0.45, 1.55), (0.03, -0.18, Z), 35, keys_loc=[(1.0, (0.03, -0.6, 1.95))], dof=None, goyang=0.001, roll=math.pi / 2)
    cam("6d", (0.0, -0.4, 1.8), (0.0, -0.15, Z), 35, keys_loc=[(1.0, (0.06, -0.4, 1.8))], dof=None, goyang=0.001, roll=math.pi / 2)
