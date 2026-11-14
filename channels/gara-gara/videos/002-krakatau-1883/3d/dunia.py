"""Benda dunia bersama untuk set kecil Krakatau (A, D, F, G, H, J, K, M, N). Satuan meter.

Rumah (kampung, panggung, kolonial, gudang, ruko, bata), palem & pohon, pantai, mercusuar, hewan sederhana berkaki empat
(anjing, kuda, kerbau) dengan langkah, kereta (delman, pedati, kereta pemadam uap), burung laut, awan.
Semua dibuat dari bentuk dasar kit (gaya kartun halus), garis tepi lewat umum.G.
"""
import math, random, bmesh
import bpy
from mathutils import Vector
from umum import *
import umum as U
import tokoh as TK


def M(nama, warna, **k):
    return mat(nama, warna, **k)


def kayu():
    return mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)


def kayu_gelap():
    return mat_textured("wood_dark", "#5e3b22", "#432814", "wood", 3)


# ---------------------------------------------------------------- tanah & pantai
def pantai(nama, x0, x1, y_darat=-60.0, y_laut=10.0, z_darat=1.2, z_laut=-0.8, warna="#e2d2a8", warna_basah="#b8a47e", nx=40, ny=24,
           seed=1, kasar=0.25):
    """Pantai miring: darat (−Y) tinggi z_darat, turun ke laut (+Y). Garis air sekitar y = 0."""
    r = random.Random(seed); bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        y = y_darat + (y_laut - y_darat) * j / ny; row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            t = (y - y_darat) / (y_laut - y_darat)
            z = z_darat + (z_laut - z_darat) * (t ** 1.6) + kasar * math.sin(x * 0.13 + seed) * math.sin(y * 0.11) * (1 - t)
            row.append(bm.verts.new((x, y, z)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    for p in me.polygons: p.use_smooth = True
    m = bpy.data.materials.new(nama + "_m"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.95
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    mr = N.new("ShaderNodeMapRange"); L.new(sp.outputs["Z"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = 0.05; mr.inputs["From Max"].default_value = 0.45
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.6; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    ad = N.new("ShaderNodeMath"); ad.operation = "ADD"; L.new(mr.outputs["Result"], ad.inputs[0])
    m2 = N.new("ShaderNodeMath"); m2.operation = "MULTIPLY_ADD"; m2.inputs[1].default_value = 0.3; m2.inputs[2].default_value = -0.15
    L.new(nz.outputs["Fac"], m2.inputs[0]); L.new(m2.outputs[0], ad.inputs[1]); ad.use_clamp = True
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(ad.outputs[0], mx.inputs["Factor"])
    mx.inputs[6].default_value = (*lin(warna_basah), 1); mx.inputs[7].default_value = (*lin(warna), 1)
    L.new(mx.outputs[2], bs.inputs["Base Color"])
    me.materials.append(m)
    return ob


def z_pantai(y, y_darat=-60.0, y_laut=10.0, z_darat=1.2, z_laut=-0.8):
    t = min(1.0, max(0.0, (y - y_darat) / (y_laut - y_darat)))
    return z_darat + (z_laut - z_darat) * (t ** 1.6)


def bukit(nama, pusat, sx, sy, sz, warna="#3f6a3a", seg=24):
    return sphere(nama, 1.0, pusat, M(nama + "_m" if warna is None else f"bukit_{warna}", warna, rough=0.95), scale=(sx, sy, sz), seg=seg)


def deret_bukit(nama, x0, x1, y, n, tinggi=(25, 55), lebar=(45, 80), warna="#3f6a3a", seed=3, z=-6.0):
    r = random.Random(seed); out = []
    for i in range(n):
        x = x0 + (x1 - x0) * (i + r.uniform(0.2, 0.8)) / n
        out.append(sphere(f"{nama}{i}", 1.0, (x, y - r.uniform(0, 25), z), M(f"bukit_{warna}", warna, rough=0.95),
                          scale=(r.uniform(*lebar), r.uniform(*lebar) * 0.6, r.uniform(*tinggi)), seg=20))
    return out


# ---------------------------------------------------------------- tumbuhan
def palem(nama, x, y, z, h, seed, condong=None, warna_daun="#3f7a34"):
    r = random.Random(seed)
    BT = M("batang_palem", "#7a6248", rough=0.9); DN = M(f"daun_palem_{warna_daun}", warna_daun, rough=0.85)
    c = condong or (r.uniform(-1.2, 1.2), r.uniform(-1.2, 1.2))
    root = empty(nama, (x, y, z))
    mid = Vector((c[0] * 0.35, c[1] * 0.35, h * 0.55)); top = Vector((c[0], c[1], h))
    rod(nama + "_batang", (0, 0, 0), mid, 0.22, BT, parent=root, seg=8)
    rod(nama + "_batang2", mid, top, 0.19, BT, parent=root, seg=8)
    mahkota = empty(nama + "_mahkota", tuple(top), root)
    for k in range(8):
        a = k / 8 * 6.283 + r.uniform(-0.2, 0.2)
        d = sphere(f"{nama}_daun{k}", 1.0, (math.cos(a) * 1.5, math.sin(a) * 1.5, -0.35), DN, scale=(2.0, 0.38, 0.1), seg=10, parent=mahkota)
        d.rotation_euler = (0, 0.4, a)
    for k in range(3):
        sphere(f"{nama}_kelapa{k}", 0.16, (math.cos(k * 2.1) * 0.25, math.sin(k * 2.1) * 0.25, -0.25), M("kelapa", "#5a4a24", rough=0.7), parent=mahkota)
    return root, mahkota


def pohon(nama, x, y, z, h, r_tajuk, seed, warna="#3a6a30", batang="#5a4434", n=5):
    """Pohon bertajuk bulat bergumpal (pohon asam/beringin kartun). Kembalikan (root, tajuk) — tajuk bisa digoyang."""
    r = random.Random(seed)
    root = empty(nama, (x, y, z))
    G(rod(nama + "_batang", (0, 0, 0), (r.uniform(-0.3, 0.3), r.uniform(-0.3, 0.3), h * 0.7), 0.06 * h + 0.1, M(f"batang_{batang}", batang, rough=0.9), parent=root, seg=10), 0.03)
    tj = empty(nama + "_tajuk", (0, 0, h * 0.72), root)
    for k in range(n):
        a = k / n * 6.283; d = r_tajuk * 0.45
        G(sphere(f"{nama}_daun{k}", r_tajuk * r.uniform(0.55, 0.75), (math.cos(a) * d, math.sin(a) * d, r.uniform(0, r_tajuk * 0.4)),
                 M(f"daun_{warna}", warna, rough=0.9), seg=16, parent=tj), 0.04)
    G(sphere(nama + "_daun_atas", r_tajuk * 0.7, (0, 0, r_tajuk * 0.55), M(f"daun_{warna}", warna, rough=0.9), seg=16, parent=tj), 0.04)
    return root, tj


def goyang_pohon(tajuk, f0, f1, kuat=0.03, periode=50, fase=0.0):
    ayun(tajuk, "rotation_euler", (kuat, kuat * 0.7, 0.0), periode, f0, f1, fase=fase, langkah=8)


# ---------------------------------------------------------------- bangunan
def rumah_kampung(nama, x, y, z, s=1.0, rz=0.0, dinding="#8d6a48", atap="#8a6a3a", panggung=0.0, jendela=None):
    """Rumah kayu/bambu beratap daun (pelana), opsional di atas tiang (panggung). jendela = bahan jendela (pelita)."""
    root = empty(nama, (x, y, z)); root.rotation_euler = (0, 0, rz)
    W, D, H = 4.6 * s, 3.6 * s, 2.4 * s; z0 = panggung
    DIN = mat_textured(f"dinding_{dinding}", dinding, "#5e4630", "wood", 2)
    ATP = M(f"atap_{atap}", atap, rough=0.95)
    G(box(nama + "_dinding", (W, D, H), (0, 0, z0 + H / 2), DIN, parent=root, bevel=0.04), 0.025)
    for sy in (-1, 1):
        a = box(nama + "_atap", (W + 0.8 * s, D * 0.62, 0.18 * s), (0, sy * D * 0.26, z0 + H + D * 0.24), ATP, parent=root, bevel=0.03)
        a.rotation_euler = (sy * -0.62, 0, 0); G(a, 0.025)
    if panggung:
        for px in (-W / 2 + 0.2, 0, W / 2 - 0.2):
            for py in (-D / 2 + 0.2, D / 2 - 0.2):
                cyl(nama + "_tiang", 0.12 * s, panggung + 0.1, (px, py, panggung / 2 - 0.05), kayu_gelap(), parent=root, bevel=0)
        for i in range(4):
            t = (i + 1) / 5
            box(nama + "_tangga", (0.8 * s, 0.25, 0.06), (W / 2 - 0.9, -D / 2 - 0.25 - (1 - t) * 0.9, panggung * t), kayu(), parent=root, bevel=0)
    box(nama + "_pintu", (0.8 * s, 0.06, 1.6 * s), (W / 2 - 0.9, -D / 2 - 0.01, z0 + 0.8 * s), M("pintu_gelap", "#3a2a1e"), parent=root, bevel=0)
    jd = []
    if jendela is not None:
        for jx in (-W / 4, W / 8):
            jd.append(box(nama + "_jendela", (0.7 * s, 0.06, 0.6 * s), (jx, -D / 2 - 0.02, z0 + 1.35 * s), jendela, parent=root, bevel=0))
    return root, jd


def rumah_kolonial(nama, x, y, z, s=1.0, rz=0.0, dinding="#ece4d2", atap="#a8432e", panggung=0.0, beranda=True):
    """Rumah kolonial: dinding putih, atap limas genteng, beranda bertiang."""
    root = empty(nama, (x, y, z)); root.rotation_euler = (0, 0, rz)
    W, D, H = 9.0 * s, 7.0 * s, 3.4 * s; z0 = panggung
    DIN = M(f"dinding_{dinding}", dinding, rough=0.8); ATP = M(f"atap_{atap}", atap, rough=0.8)
    G(box(nama + "_dinding", (W, D, H), (0, 0, z0 + H / 2), DIN, parent=root, bevel=0.05), 0.03)
    at = cyl(nama + "_atap", 1.0, 1.0, (0, 0, z0 + H + 1.3 * s), ATP, r2=0.05, seg=4, parent=root, bevel=0)
    at.scale = ((W + 2.6 * s) * 0.72, (D + 2.6 * s) * 0.72, 2.6 * s); at.rotation_euler = (0, 0, math.pi / 4); G(at, 0.03)
    if panggung:
        box(nama + "_kolong", (W, D, panggung), (0, 0, panggung / 2), M("kolong_gelap", "#3a3028"), parent=root, bevel=0)
    if beranda:
        for i in range(5):
            cyl(nama + "_tiang_beranda", 0.14 * s, H, (-W / 2 + 0.4 + i * (W - 0.8) / 4, -D / 2 - 1.1 * s, z0 + H / 2), DIN, parent=root, bevel=0)
        box(nama + "_lantai_beranda", (W, 2.4 * s, 0.2), (0, -D / 2 - 1.1 * s, z0 + 0.1), M("lantai_beranda", "#b8a890"), parent=root, bevel=0)
    for jx in (-W / 3, -W / 8, W / 8, W / 3):
        box(nama + "_jendela", (0.9 * s, 0.08, 1.4 * s), (jx, -D / 2 - 0.02, z0 + 1.7 * s), M("jendela_hijau", "#3f5a44"), parent=root, bevel=0)
    return root


def gudang(nama, x, y, z, s=1.0, rz=0.0, dinding="#c8bca4", atap="#9aa0a4"):
    """Gudang beratap seng (abu kebiruan, bergelombang lewat tekstur)."""
    root = empty(nama, (x, y, z)); root.rotation_euler = (0, 0, rz)
    W, D, H = 16 * s, 8 * s, 4.5 * s
    G(box(nama + "_dinding", (W, D, H), (0, 0, H / 2), M(f"dinding_{dinding}", dinding, rough=0.85), parent=root, bevel=0.08), 0.04)
    SENG = mat_textured("seng", atap, "#7a8084", "planks", 0.6, rough=0.45)
    for sy in (-1, 1):
        a = box(nama + "_atap", (W + 0.8, D * 0.58, 0.12), (0, sy * D * 0.25, H + D * 0.15), SENG, parent=root, bevel=0.02)
        a.rotation_euler = (sy * -0.36, 0, 0); G(a, 0.03)
    box(nama + "_pintu", (3.2 * s, 0.08, 3.4 * s), (0, -D / 2 - 0.02, 1.7 * s), M("pintu_gudang", "#5a4434"), parent=root, bevel=0)
    return root


def ruko(nama, x, y, z, s=1.0, rz=0.0, dinding="#e8dcc4", atap="#a8432e", lantai=2, jendela=None, arkade=True):
    """Rumah-toko berderet (Batavia/Jakarta): lantai bawah toko beratap teritis, lantai atas berjendela."""
    root = empty(nama, (x, y, z)); root.rotation_euler = (0, 0, rz)
    W, D, H = 6.0 * s, 10 * s, 3.4 * s * lantai
    G(box(nama + "_dinding", (W, D, H), (0, 0, H / 2), M(f"dinding_{dinding}", dinding, rough=0.85), parent=root, bevel=0.05), 0.03)
    a = box(nama + "_atap", (W + 0.3, D + 0.6, 0.3), (0, 0, H + 0.15), M(f"atap_{atap}", atap, rough=0.8), parent=root, bevel=0.05); G(a, 0.03)
    if arkade:
        box(nama + "_teritis", (W, 2.0 * s, 0.15), (0, -D / 2 - 1.0 * s, 3.2 * s), M(f"atap_{atap}", atap, rough=0.8), parent=root, bevel=0.02)
        for sx in (-1, 1):
            cyl(nama + "_tiang", 0.1 * s, 3.2 * s, (sx * (W / 2 - 0.2), -D / 2 - 1.9 * s, 1.6 * s), M(f"dinding_{dinding}", dinding), parent=root, bevel=0)
    box(nama + "_toko", (W * 0.75, 0.08, 2.4 * s), (0, -D / 2 - 0.02, 1.3 * s), M("toko_gelap", "#3a2e26"), parent=root, bevel=0)
    jd = []
    for l in range(1, lantai):
        for jx in (-W / 4, W / 4):
            jd.append(box(nama + "_jendela", (1.0 * s, 0.08, 1.5 * s), (jx, -D / 2 - 0.02, 3.4 * s * l + 1.7 * s), jendela or M("jendela_hijau", "#3f5a44"),
                          parent=root, bevel=0))
    return root, jd


def rumah_bata(nama, x, y, z, s=1.0, rz=0.0, lantai=4, warna="#7a4a36", jendela=None):
    """Rumah deret bata cokelat New York (brownstone) dengan tangga depan."""
    root = empty(nama, (x, y, z)); root.rotation_euler = (0, 0, rz)
    W, D, H = 6.5 * s, 12 * s, 3.3 * s * lantai
    BATA = mat_textured(f"bata_{warna}", warna, "#5a3426", "planks", 0.5, rough=0.9)
    G(box(nama + "_dinding", (W, D, H), (0, 0, H / 2), BATA, parent=root, bevel=0.04), 0.03)
    box(nama + "_lis", (W + 0.4, D + 0.4, 0.5), (0, 0, H + 0.25), M("lis_batu", "#4a3a32"), parent=root, bevel=0.05)
    jd = []
    for l in range(lantai):
        for jx in (-W / 3, 0, W / 3):
            if l == 0 and jx == W / 3: continue
            jd.append(box(nama + "_jendela", (1.0 * s, 0.08, 1.7 * s), (jx, -D / 2 - 0.02, 3.3 * s * l + 1.9 * s + 0.6), jendela or M("kaca_gelap", "#2a2e36"),
                          parent=root, bevel=0))
    for i in range(5):
        box(nama + "_tangga", (1.6 * s, 0.4, 0.25), (W / 3, -D / 2 - 2.0 + i * 0.35, 0.125 + i * 0.25), M("batu_tangga", "#6a5a50"), parent=root, bevel=0.02)
    return root, jd


def mercusuar(nama, x, y, z, h=24.0):
    root = empty(nama, (x, y, z))
    PT = M("putih_mercusuar", "#f2efe8", rough=0.6); MR = M("merah_mercusuar", "#a8322a", rough=0.6); KC = mat_kaca_kuning()
    G(cyl(nama + "_menara", 2.6, h, (0, 0, h / 2), PT, r2=1.6, seg=24, parent=root, bevel=0), 0.06)
    cyl(nama + "_pita", 2.05, 1.6, (0, 0, h * 0.62), MR, r2=1.95, seg=24, parent=root, bevel=0)
    G(cyl(nama + "_balkon", 2.3, 0.3, (0, 0, h + 0.15), M("besi_hitam", "#222224", rough=0.5), seg=24, parent=root, bevel=0), 0.04)
    cyl(nama + "_kaca", 1.2, 2.0, (0, 0, h + 1.3), KC, seg=16, parent=root, bevel=0)
    G(cyl(nama + "_kubah", 1.5, 1.4, (0, 0, h + 3.0), MR, r2=0.15, seg=16, parent=root, bevel=0), 0.04)
    G(cyl(nama + "_kaki", 4.0, 3.0, (0, 0, 1.5), PT, seg=24, parent=root, bevel=0), 0.06)
    return root


def mat_kaca_kuning():
    return M("kaca_mercusuar", "#ffe8b0", rough=0.15, emit="#ffd27a", strength=1.5)


def dermaga(nama, p0, p1, lebar=4.0, z=1.75, jarak_tiang=5.0, warna="#8a6a48"):
    """Dermaga kayu lurus p0→p1 (2D), lantai di z, tiang tiap jarak_tiang."""
    KY = mat_textured("kayu_dermaga", warna, "#5e4630", "planks", 1.2)
    TG = mat_textured("tiang_dermaga", "#4a3a2c", "#2e241a", "wood", 2)
    a, b = Vector((*p0, 0)), Vector((*p1, 0)); d = b - a; L = d.length; ang = math.atan2(d.y, d.x)
    root = empty(nama, tuple((a + b) / 2)); root.rotation_euler = (0, 0, ang)
    G(box(nama + "_lantai", (L, lebar, 0.25), (0, 0, z - 0.125), KY, parent=root, bevel=0.02), 0.03)
    n = int(L // jarak_tiang) + 1
    for i in range(n):
        x = -L / 2 + i * L / max(1, n - 1)
        for sy in (-1, 1):
            cyl(nama + "_tiang", 0.18, z + 5.0, (x, sy * (lebar / 2 - 0.15), (z - 5.0) / 2), TG, parent=root, bevel=0)
            if i % 2 == 0:
                cyl(nama + "_patok", 0.13, 0.7, (x, sy * (lebar / 2 - 0.15), z + 0.35), TG, parent=root, bevel=0)
    return root


# ---------------------------------------------------------------- hewan berkaki empat
def hewan(nama, loc, rz=0.0, jenis="anjing", warna=None, parent=None):
    """Hewan kartun: badan elips, leher+kepala, 4 kaki berengsel (empty kakiXX), ekor. Menghadap +X lokal.
    jenis: anjing / kuda / kerbau. Kembalikan dict root, kaki[], kepala, ekor, ukuran."""
    S = {"anjing": dict(L=0.55, T=0.42, r=0.17, kaki=0.32, kep=0.15, leher=0.12, warna="#b07a42"),
         "kuda": dict(L=1.5, T=1.25, r=0.38, kaki=0.95, kep=0.24, leher=0.55, warna="#7a4a2a"),
         "kerbau": dict(L=1.6, T=1.05, r=0.5, kaki=0.65, kep=0.3, leher=0.2, warna="#4a4644")}[jenis]
    S["T"] = S["r"] * 0.3 + S["kaki"]
    w = warna or S["warna"]; KL = M(f"bulu_{w}", w, rough=0.8); GL = M("kuku_gelap", "#2a2220", rough=0.6)
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rz)
    badan = empty(nama + "_badan", (0, 0, S["T"]), root)
    G(sphere(nama + "_tubuh", 1.0, (0, 0, 0), KL, scale=(S["L"] / 2 + S["r"] * 0.3, S["r"], S["r"] * 1.05), seg=20, parent=badan), 0.012 * (S["T"] / 0.42) ** 0.5)
    kaki = []
    for i, (sx, sy) in enumerate(((1, 1), (1, -1), (-1, 1), (-1, -1))):
        pv = empty(f"{nama}_kaki{i}", (sx * S["L"] * 0.36, sy * S["r"] * 0.55, -S["r"] * 0.3), badan)
        G(cyl(f"{nama}_kaki{i}_m", S["r"] * 0.22, S["kaki"], (0, 0, -S["kaki"] / 2), KL, r2=S["r"] * 0.17, parent=pv, bevel=0), 0.008)
        cyl(f"{nama}_kuku{i}", S["r"] * 0.2, S["kaki"] * 0.1, (0, 0, -S["kaki"] + S["kaki"] * 0.05), GL, parent=pv, bevel=0)
        kaki.append(pv)
    leher = empty(nama + "_leher", (S["L"] * 0.48, 0, S["r"] * 0.35), badan)
    if jenis == "kuda":
        G(cyl(nama + "_leher_m", S["r"] * 0.45, S["leher"], (0.15, 0, S["leher"] / 2), KL, r2=S["r"] * 0.32, rot=(0, 0.5, 0), parent=leher, bevel=0), 0.01)
        kep = empty(nama + "_kepala", (0.32, 0, S["leher"] * 0.95), leher)
        G(sphere(nama + "_kepala_m", S["kep"], (0.18, 0, -0.05), KL, scale=(1.5, 0.75, 0.8), parent=kep), 0.01)
        sphere(nama + "_moncong", S["kep"] * 0.6, (0.42, 0, -0.1), M("moncong_kuda", "#3a2a22"), scale=(1, 0.95, 0.9), parent=kep)
        box(nama + "_surai", (0.12, 0.08, S["leher"] * 0.9), (-0.02, 0, -0.1), M("surai", "#2a1c14", rough=0.9), rot=(0, 0.5, 0), parent=kep, bevel=0.03)
        for sy in (-1, 1):
            sphere(nama + "_telinga", 0.06, (0.02, sy * 0.08, 0.15), KL, scale=(0.6, 0.6, 1.4), parent=kep)
            sphere(nama + "_mata", 0.03, (0.18, sy * 0.15, 0.04), M("mata_hewan", "#111111", rough=0.2), parent=kep)
    else:
        kep = empty(nama + "_kepala", (S["kep"] * 0.6, 0, S["kep"] * 0.5), leher)
        G(sphere(nama + "_kepala_m", S["kep"], (0, 0, 0), KL, scale=(1.15, 0.95, 0.95), parent=kep), 0.01)
        sphere(nama + "_moncong", S["kep"] * 0.55, (S["kep"] * 0.95, 0, -S["kep"] * 0.2), KL if jenis == "anjing" else M("moncong_kerbau", "#6a6260"),
               scale=(1.1, 0.9, 0.8), parent=kep)
        sphere(nama + "_hidung", S["kep"] * 0.18, (S["kep"] * 1.45, 0, -S["kep"] * 0.1), GL, parent=kep)
        for sy in (-1, 1):
            sphere(nama + "_mata", S["kep"] * 0.13, (S["kep"] * 0.75, sy * S["kep"] * 0.45, S["kep"] * 0.25), M("mata_hewan", "#111111", rough=0.2), parent=kep)
            if jenis == "anjing":
                t = sphere(nama + "_telinga", S["kep"] * 0.35, (-S["kep"] * 0.1, sy * S["kep"] * 0.7, S["kep"] * 0.6), M(f"bulu_gelap_{w}", "#6a4424"),
                           scale=(0.6, 0.4, 1.0), parent=kep)
                t.rotation_euler = (sy * 0.5, 0, 0)
            else:
                tn = rod(nama + "_tanduk", (0, sy * S["kep"] * 0.6, S["kep"] * 0.6), (-S["kep"] * 0.6, sy * S["kep"] * 2.3, S["kep"] * 1.1),
                         S["kep"] * 0.12, M("tanduk", "#d8ccb4", rough=0.5), parent=kep)
    ekor = empty(nama + "_ekor", (-S["L"] * 0.5, 0, S["r"] * 0.3), badan)
    rod(nama + "_ekor_m", (0, 0, 0), (-S["L"] * 0.3, 0, -S["L"] * (0.45 if jenis != "anjing" else -0.1)), S["r"] * 0.08,
        M("surai", "#2a1c14", rough=0.9) if jenis == "kuda" else KL, parent=ekor)
    return dict(root=root, badan=badan, kaki=kaki, kepala=kep, leher=leher, ekor=ekor, S=S, jenis=jenis)


def langkah_hewan(H, f0, f1, p0=None, p1=None, laju=None, periode=None, ayun=0.5, rz=None):
    """Kaki berayun (diagonal berpasangan), badan naik turun, ekor bergoyang; jalan p0→p1 (koordinat induk) bila diberikan."""
    S = H["S"]; per = periode or (10 if H["jenis"] == "anjing" else 18)
    if p0 is not None:
        r = H["root"]
        r.location = p0; r.keyframe_insert("location", frame=f0); r.location = p1; r.keyframe_insert("location", frame=f1)
        for fc in r.animation_data.action.fcurves:
            if fc.data_path == "location":
                for k in fc.keyframe_points: k.interpolation = "LINEAR"
        if rz is None: rz = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
        r.rotation_euler.z = rz; r.keyframe_insert("rotation_euler", index=2, frame=f0)
    for f in range(f0, f1 + 1, max(2, per // 4)):
        ph = 2 * math.pi * (f - f0) / per
        for i, pv in enumerate(H["kaki"]):
            s = 1 if i in (0, 3) else -1
            pv.rotation_euler = (0, s * ayun * math.sin(ph), 0); pv.keyframe_insert("rotation_euler", frame=f)
        H["badan"].location.z = S["T"] + 0.04 * S["T"] * abs(math.sin(ph)); H["badan"].keyframe_insert("location", index=2, frame=f)
        H["ekor"].rotation_euler = (0.4 * math.sin(ph * 1.5), 0, 0); H["ekor"].keyframe_insert("rotation_euler", frame=f)
        H["kepala"].rotation_euler = (0, 0.06 * math.sin(ph * 2), 0); H["kepala"].keyframe_insert("rotation_euler", frame=f)
    for pv in H["kaki"]:
        pv.rotation_euler = (0, 0, 0); pv.keyframe_insert("rotation_euler", frame=f1 + per // 2)


# ---------------------------------------------------------------- kereta
def roda(nama, r, loc, m, parent, tebal=0.08, jari=10):
    w = empty(nama, loc, parent)
    G(torus(nama + "_lingkar", r, tebal * 0.5, (0, 0, 0), m, rot=(math.pi / 2, 0, 0), parent=w), 0.008)
    cyl(nama + "_hub", r * 0.15, tebal * 1.6, (0, 0, 0), m, rot=(math.pi / 2, 0, 0), parent=w)
    for k in range(jari):
        a = k / jari * 6.283
        rod(nama + "_jari", (0, 0, 0), (r * math.cos(a), 0, r * math.sin(a)), tebal * 0.25, m, parent=w)
    return w


def putar_roda(rodas, r, f0, f1, jarak):
    for w in rodas:
        w.rotation_euler.y = 0; w.keyframe_insert("rotation_euler", index=1, frame=f0)
        w.rotation_euler.y = jarak / r; w.keyframe_insert("rotation_euler", index=1, frame=f1)
        for fc in w.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"


def delman(nama, loc, rz=0.0, warna="#2a3a5a"):
    """Delman: kereta dua roda beratap, satu kuda di depan (+X). Kembalikan dict root, kuda, roda."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    BD = M(f"badan_{warna}", warna, rough=0.5); KY = kayu_gelap(); RD = M("roda_kuning", "#c99a3e", rough=0.5)
    G(box(nama + "_bak", (1.4, 1.2, 0.6), (0, 0, 1.0), BD, parent=root, bevel=0.06), 0.015)
    G(box(nama + "_jok", (1.0, 1.1, 0.12), (0, 0, 1.4), M("jok_merah", "#8a2a22"), parent=root, bevel=0.04), 0.01)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(nama + "_tiang_atap", (sx * 0.6, sy * 0.55, 1.3), (sx * 0.6, sy * 0.55, 2.4), 0.025, KY, parent=root)
    G(box(nama + "_atap", (1.6, 1.4, 0.08), (0, 0, 2.45), BD, parent=root, bevel=0.03), 0.012)
    rodas = [roda(nama + f"_roda{s}", 0.75, (0, s * 0.72, 0.75), RD, root) for s in (-1, 1)]
    for sy in (-1, 1):
        rod(nama + "_galah", (0.6, sy * 0.45, 1.0), (2.9, sy * 0.38, 1.05), 0.03, KY, parent=root)
    kuda = hewan(nama + "_kuda", (2.6, 0, 0), 0.0, "kuda", parent=root)
    return dict(root=root, kuda=kuda, roda=rodas, r=0.75)


def pedati(nama, loc, rz=0.0):
    """Pedati beratap rumbia ditarik kerbau (+X)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    KY = kayu(); RD = kayu_gelap()
    G(box(nama + "_bak", (2.2, 1.4, 0.15), (0, 0, 1.05), KY, parent=root, bevel=0.02), 0.012)
    for sy in (-1, 1): box(nama + "_sisi", (2.2, 0.08, 0.4), (0, sy * 0.66, 1.3), KY, parent=root, bevel=0.01)
    at = cyl(nama + "_atap", 0.85, 2.3, (0, 0, 1.5), M("atap_rumbia", "#8a6a3a", rough=0.95), rot=(0, math.pi / 2, 0), parent=root, bevel=0)
    G(at, 0.015)
    sphere(nama + "_potong", 1.0, (0, 0, 0), M("atap_rumbia", "#8a6a3a"), scale=(0.001, 0.001, 0.001), parent=root)
    rodas = [roda(nama + f"_roda{s}", 0.9, (-0.2, s * 0.82, 0.9), RD, root, tebal=0.12, jari=8) for s in (-1, 1)]
    rod(nama + "_galah", (1.1, 0, 1.0), (3.2, 0, 1.0), 0.05, RD, parent=root)
    kerbau = hewan(nama + "_kerbau", (3.0, 0, 0), 0.0, "kerbau", parent=root)
    return dict(root=root, kerbau=kerbau, roda=rodas, r=0.9)


def kereta_pemadam(nama, loc, rz=0.0):
    """Kereta pemadam uap (kartun): ketel kuningan tegak, bak merah, 4 roda merah, dua kuda (+X)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    MR = M("merah_pemadam", "#b02a22", rough=0.45); KN = M("kuningan", "#c99a3e", rough=0.3, metal=0.8); HT = M("besi_hitam", "#222224", rough=0.5)
    G(box(nama + "_bak", (3.0, 1.3, 0.5), (0, 0, 1.2), MR, parent=root, bevel=0.06), 0.015)
    G(cyl(nama + "_ketel", 0.45, 1.6, (-0.7, 0, 2.2), KN, parent=root), 0.012)
    cyl(nama + "_cerobong", 0.14, 0.9, (-0.7, 0, 3.4), HT, r2=0.2, parent=root)
    G(cyl(nama + "_pompa", 0.2, 0.9, (0.4, 0, 1.9), KN, parent=root), 0.01)
    box(nama + "_kursi", (0.6, 1.1, 0.12), (1.2, 0, 1.75), HT, parent=root, bevel=0.02)
    rodas = [roda(nama + f"_roda{i}", r, (x, s * 0.72, r), MR, root, jari=12) for i, (x, r) in enumerate(((-1.0, 0.85), (1.0, 0.6))) for s in (-1, 1)]
    kuda = [hewan(nama + f"_kuda{s}", (3.6, s * 0.45, 0), 0.0, "kuda", warna="#e8e2d8" if s < 0 else "#6a3e24", parent=root) for s in (-1, 1)]
    rod(nama + "_galah", (1.4, 0, 1.1), (3.4, 0, 1.15), 0.05, HT, parent=root)
    asap = []
    for i in range(10):
        o = sphere(f"{nama}_asap{i}", 0.3, (-0.7, 0, 3.9), M("asap_pemadam", "#d8d4cc", rough=1.0), seg=10, parent=root)
        asap.append(o)
    return dict(root=root, kuda=kuda, roda=rodas, asap=asap)


def asap_lingkar(objs, f0, f1, x0, z0, dx=-3.0, dz=3.0, per=30, s0=0.3, s1=1.6):
    for i, o in enumerate(objs):
        fase = int(i * per / len(objs)); f = f0 - per + fase
        while f < f1 + per:
            for u, (x, z, s) in ((0.0, (x0, z0, s0)), (1.0, (x0 + dx, z0 + dz, s1))):
                ff = int(f + u * per)
                o.location = (x, 0, z); o.keyframe_insert("location", frame=ff); o.scale = (s,) * 3; o.keyframe_insert("scale", frame=ff)
            f += per
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"


# ---------------------------------------------------------------- burung & awan
def burung(nama, n, pusat, sebar, z, f0, f1, seed=1, warna="#f2f2ee", besar=0.35):
    """Burung laut terbang berputar (sayap mengepak)."""
    r = random.Random(seed); out = []
    BR = M(f"burung_{warna}", warna, rough=0.6)
    for i in range(n):
        root = empty(f"{nama}{i}")
        sphere(f"{nama}{i}_badan", besar * 0.3, (0, 0, 0), BR, scale=(1.6, 0.6, 0.55), parent=root)
        sy = []
        for s in (-1, 1):
            p = empty(f"{nama}{i}_sayap{s}", (0, s * besar * 0.12, 0), root)
            sphere(f"{nama}{i}_sayap{s}_m", besar * 0.5, (0, s * besar * 0.45, 0), BR, scale=(0.45, 1.0, 0.08), parent=p); sy.append((p, s))
        cx, cy = pusat[0] + r.uniform(-sebar, sebar), pusat[1] + r.uniform(-sebar, sebar); rr = r.uniform(sebar * 0.3, sebar * 0.7)
        w = r.uniform(0.012, 0.025) * r.choice((-1, 1)); ph = r.uniform(0, 6.28); zz = z + r.uniform(-3, 3)
        for f in range(f0, f1 + 1, 4):
            a = ph + w * (f - f0)
            root.location = (cx + rr * math.cos(a), cy + rr * math.sin(a), zz + math.sin(f * 0.05 + i)); root.keyframe_insert("location", frame=f)
            root.rotation_euler = (0, 0, a + math.copysign(math.pi / 2, w)); root.keyframe_insert("rotation_euler", frame=f)
        for f in range(f0, f1 + 1, 3):
            for p, s in sy:
                p.rotation_euler = (s * 0.6 * math.sin(f * 0.6 + i), 0, 0); p.keyframe_insert("rotation_euler", frame=f)
        out.append(root)
    return out


def awan(nama, pusat, lebar, n=7, warna="#ffffff", seed=1, tinggi=0.5, emit=0.0):
    r = random.Random(seed); out = []
    m = M(f"awan_{warna}", warna, rough=1.0, emit=warna if emit else None, strength=emit)
    for i in range(n):
        x = pusat[0] + r.uniform(-lebar / 2, lebar / 2); y = pusat[1] + r.uniform(-lebar * 0.15, lebar * 0.15)
        s = lebar * r.uniform(0.12, 0.22)
        out.append(sphere(f"{nama}{i}", s, (x, y, pusat[2] + r.uniform(0, s * tinggi)), m, scale=(1.3, 0.8, 0.75), seg=16))
    return out


# ---------------------------------------------------------------- tokoh pembantu
def ulang(Pp, f0, f1, per, poses):
    """Gerak berulang (menarik jaring, mendayung, menyekop): poses = [(fraksi, dict pose), ...]."""
    f = f0
    while f < f1:
        for u, ps in poses:
            pose(Pp, int(f + u * per), dur=max(3, int(per * 0.35)), overshoot=0, **ps)
        f += per


# ================================================================ dari set E (IK, atur, penampil, hujan)
OBJ, VIS, IKLOG, TKH, HADIR = {}, [], [], {}, {}
SH = SET_SHOTS


def fr(n, u):
    a, b, _ = RANGE[n]
    return a + int(round((b - a) * u))


def antara(n0, n1):
    return SH[SH.index(n0):SH.index(n1) + 1]


def shot_di(f):
    for n in SH:
        if RANGE[n][0] <= f <= RANGE[n][1]: return n
    return SH[0]


def hadap(dari, ke):
    """rotz tokoh agar menghadap titik `ke` (tokoh menghadap −Y lokal)."""
    return math.atan2(ke[0] - dari[0], -(ke[1] - dari[1]))


def _wrap(a):
    return (a + math.pi) % (2 * math.pi) - math.pi



def kunci_shot(ob, path, tabel, bawaan):
    """Nilai per shot dengan gerak di dalam shot: tabel = {shot: [(u, nilai), ...]}; key terakhir tiap shot CONSTANT
    (potongan berikutnya meloncat, tidak meluncur di antara shot)."""
    for n in SH:
        keys = tabel.get(n, [(0.0, bawaan)])
        last = None
        for u, v in keys:
            setattr(ob, path, v); ob.keyframe_insert(path, frame=fr(n, u)); last = fr(n, u)
        if keys[-1][0] < 1.0:
            ob.keyframe_insert(path, frame=RANGE[n][1]); last = RANGE[n][1]
        U._konstan(ob, path, {last})


# ---------------------------------------------------------------- penampil (urutan: umum dulu, khusus menimpa)
def tampil(ob, shots):
    VIS.append((ob, list(shots)))


KECUALI = set()                            # objek ber-hide_render sendiri (petir): tak ikut penampil induk


def terapkan_tampil():
    for ob, shots in VIS:
        if ob is None: continue
        shots = set(shots)
        for o in [ob] + list(ob.children_recursive):
            if o in KECUALI or any(p in KECUALI for p in _induk(o)): continue
            per_shot(o, "hide_render", lambda n: n not in shots)


def _induk(o):
    while o.parent is not None:
        o = o.parent; yield o



# ---------------------------------------------------------------- FK/IK lengan rig v2 (ruang induk root tokoh)
def _ev(ob, path, n, f):
    ad = ob.animation_data
    cur = list(getattr(ob, path))
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == path and fc.array_index < n:
                cur[fc.array_index] = fc.evaluate(f)
    return cur


def m_lokal(ob, f):
    loc = _ev(ob, "location", 3, f); sc = _ev(ob, "scale", 3, f)
    if ob.rotation_mode == "QUATERNION":
        rot = Quaternion(_ev(ob, "rotation_quaternion", 4, f))
    else:
        rot = Euler(_ev(ob, "rotation_euler", 3, f), ob.rotation_mode)
    return ob.matrix_parent_inverse @ Matrix.LocRotScale(Vector(loc), rot, Vector(sc))


def m_rantai(ob, f, sampai):
    m = Matrix.Identity(4); o = ob
    while o is not None and o != sampai:
        m = m_lokal(o, f) @ m; o = o.parent
    return m


def titik_kepala(Pp, lokal, f):
    return m_rantai(Pp["head"], f, Pp["root"].parent) @ Vector(lokal)


def fk(Pp, sisi, prm, f, titik, ms=None, tangan=(0, 0, 0)):
    x, ab, el = prm; sx = -1 if sisi == "L" else 1
    ms = ms or m_rantai(Pp["spine"], f, Pp["root"].parent)
    sh = Pp["sh" + sisi]
    m = (ms @ Matrix.Translation(sh.location) @ Euler((x, -sx * ab, 0.0)).to_matrix().to_4x4() @ Matrix.Translation(Pp["el" + sisi].location)
         @ Euler((-el, 0, 0)).to_matrix().to_4x4() @ Matrix.Translation(Pp["hand" + sisi].location) @ Euler(tangan).to_matrix().to_4x4())
    return m @ Vector(titik)


def _nm(fun, x0, step=0.3, it=140):
    n = len(x0)
    pts = [list(x0)] + [[x0[j] + (step if j == i else 0.0) for j in range(n)] for i in range(n)]
    vals = [fun(p) for p in pts]
    for _ in range(it):
        o = sorted(range(n + 1), key=lambda i: vals[i]); pts = [pts[i] for i in o]; vals = [vals[i] for i in o]
        c = [sum(p[j] for p in pts[:-1]) / n for j in range(n)]
        xr = [2 * c[j] - pts[-1][j] for j in range(n)]; fr_ = fun(xr)
        if fr_ < vals[0]:
            xe = [3 * c[j] - 2 * pts[-1][j] for j in range(n)]; fe = fun(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr_ else (xr, fr_)
        elif fr_ < vals[-2]:
            pts[-1], vals[-1] = xr, fr_
        else:
            xc = [0.5 * (c[j] + pts[-1][j]) for j in range(n)]; fc_ = fun(xc)
            if fc_ < vals[-1]:
                pts[-1], vals[-1] = xc, fc_
            else:
                for i in range(1, n + 1):
                    pts[i] = [0.5 * (pts[0][j] + pts[i][j]) for j in range(n)]; vals[i] = fun(pts[i])
    i = min(range(n + 1), key=lambda i: vals[i])
    return pts[i], vals[i]


BATAS = ((-3.1, 1.3), (-0.4, 1.7), (0.0, 2.5))


def ik(Pp, sisi, tgt, f, titik=(0, 0, -0.05), awal=None, tangan=(0, 0, 0), ab_suka=0.15, atas=None):
    """Sudut bahu (angkat, buka) + siku agar `titik` (ruang tangan) jatuh di `tgt` (ruang induk root) pada frame f.
    atas (m): bila diisi, pergelangan (titik asal tangan) wajib ≥ tgt.z + atas — cegah lengan menembus meja dari bawah."""
    tgt = Vector(tgt); ms = m_rantai(Pp["spine"], f, Pp["root"].parent)
    def fun(p):
        pen = sum(max(0.0, lo - v, v - hi) ** 2 for v, (lo, hi) in zip(p, BATAS)) * 50
        q = [min(hi, max(lo, v)) for v, (lo, hi) in zip(p, BATAS)]
        if atas is not None:
            pen += 50 * max(0.0, tgt.z + atas - fk(Pp, sisi, q, f, (0, 0, 0), ms, tangan).z) ** 2
        return (fk(Pp, sisi, q, f, titik, ms, tangan) - tgt).length_squared + pen + 0.0004 * (q[1] - ab_suka) ** 2
    mulai = [awal] if awal else [(-1.0, 0.2, 0.8), (-2.0, 0.3, 1.6), (-0.5, 0.1, 0.3), (-1.6, 0.9, 1.2)]
    if awal and atas is not None:
        mulai += [(-1.0, 0.2, 0.8), (-2.0, 0.3, 1.6), (-0.5, 0.1, 0.3), (-1.6, 0.9, 1.2)]
    best = None
    for i_, s in enumerate(mulai):
        p, v = _nm(fun, list(s), step=0.08 if (awal and i_ == 0) else 0.35, it=90 if (awal and i_ == 0) else 140)
        if best is None or v < best[1]: best = (p, v)
    p = [min(hi, max(lo, v)) for v, (lo, hi) in zip(best[0], BATAS)]
    err = (fk(Pp, sisi, p, f, titik, ms, tangan) - tgt).length
    IKLOG.append((Pp["name"], sisi, f, round(err, 3)))
    return p, err


def raih(Pp, sisi, tgt, f, dur=6, titik=(0, 0, -0.05), awal=None, overshoot=0.0, tahan=True, tangan=None):
    """Tangan mencapai tgt di frame f+dur (IK dihitung pada pose badan di frame itu)."""
    p, err = ik(Pp, sisi, tgt, f + dur, titik, awal, tangan or (0, 0, 0))
    ctl = {"sh" + sisi: (p[0], p[1], 0.0), "el" + sisi: p[2]}
    if tangan is not None: ctl["hand" + sisi] = tangan
    pose(Pp, f, dur=dur, overshoot=overshoot, tahan=tahan, **ctl)
    return p


def lihat_ke(Pp, f, tgt, dur=10):
    m = m_rantai(Pp["root"], f, Pp["root"].parent)
    pos = m.translation; rz = Pp["root"].rotation_euler.z if not Pp["root"].animation_data else _ev(Pp["root"], "rotation_euler", 3, f)[2]
    kep = m @ Vector((0, 0, 1.32))
    d = Vector(tgt) - kep
    yaw = max(-1.25, min(1.25, _wrap(math.atan2(d.x, -d.y) - rz)))
    pitch = max(-0.75, min(0.75, math.atan2(-d.z, max(0.05, math.hypot(d.x, d.y)))))
    lihat(Pp, f, yaw=yaw, pitch=pitch, dur=dur)


def bicara(Pp, f0, f1, ekspr="netral", buka=0.55, laju=5, seed=1, **ubah):
    r = random.Random(seed); base = dict(TK.EXPR[ekspr]); base.update(ubah); mu0 = dict(base["mu"])
    f, terbuka = f0, True
    while f < f1 - 3:
        mu = dict(mu0)
        mu["buka"] = min(1.0, mu0.get("buka", 0.0) + buka * r.uniform(0.45, 1.0)) if terbuka else mu0.get("buka", 0.0) * 0.3
        ekspresi(Pp, f, ekspr, dur=2, **dict(ubah, mu=mu))
        f += laju + r.randint(-1, 2); terbuka = not terbuka
    ekspresi(Pp, f1 - 2, ekspr, dur=3, **ubah)


def angguk(Pp, f, kuat=0.28):
    nk = Pp["_state"].get("neck", (0, 0, 0))
    pose(Pp, f, dur=4, overshoot=0, neck=(nk[0] + kuat, nk[1], nk[2]))
    pose(Pp, f + 5, dur=6, overshoot=0.1, neck=nk)


def atur(n, **isi_):
    """Pasang tokoh di awal shot n (teleport + pose + ekspresi + arah pandang, satu kali kunci per kanal)."""
    a = RANGE[n][0]
    for k, d in isi_.items():
        Pp = TKH[k]; HADIR.setdefault(k, set()).add(n)
        loc = d["loc"]; rz = d.get("rz", 0.0)
        pindah(Pp, a, loc, rz)
        ctl = dict(TK.NETRAL_POSE); ctl.update(d.get("pose", {}))
        yaw, pitch = d.get("lihat", (0.0, 0.0))
        if yaw or pitch:
            sp = ctl["spine"]
            ctl["neck"] = (ctl["neck"][0] + pitch, 0, yaw * 0.8); ctl["spine"] = (sp[0], sp[1], sp[2] + yaw * 0.25)
        seketika(Pp, a, **ctl)
        for pv in Pp["pv"]:
            pv.keyframe_insert("rotation_euler", frame=a - 1)
            pv.rotation_euler = (max(-0.15, pitch * 0.15), 0, yaw * 0.12); pv.keyframe_insert("rotation_euler", frame=a)
        ekspresi_seketika(Pp, a, d.get("ekspr", "netral"), **d.get("ubah", {}))


def jalan_ke(Pp, f0, f1, p0, p1, langkah=8, lengan=True, putar_dulu=True):
    """Jalan p0 → p1; berbalik dulu (6 frame) ke arah jalan bila perlu."""
    rz = hadap(p0, p1)
    if putar_dulu:
        putar(Pp, f0 - 6, rz, dur=5)
    jalan(Pp, f0, f1, p0, p1, langkah=langkah, lengan=lengan)



def _m(N, L, op, a, b=None, c=None):
    n = N.new("ShaderNodeMath"); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]



def hujan(nama, butir, n, lebar, panjang, tinggi, laju, miring=0.0, z0=0.0, pusat=(0.0, 0.0), seed=0, acak_rot=False,
          acak_skala=0.5, bebas=()):
    """Hujan deterministik (geometry nodes, waktu adegan): n butir jatuh berulang di kotak lebar×panjang×tinggi,
    tergeser angin `miring` (m per m jatuh). Tanpa simulasi/bake → frame mana pun bisa dirender langsung."""
    me = bpy.data.meshes.new(nama); ob = link(bpy.data.objects.new(nama, me)); ob.location = (pusat[0], pusat[1], z0)
    md = ob.modifiers.new("hujan", "NODES")
    ng = bpy.data.node_groups.new(nama, "GeometryNodeTree"); md.node_group = ng
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes; L = ng.links
    go = N.new("NodeGroupOutput")
    pt = N.new("GeometryNodePoints"); pt.inputs["Count"].default_value = n
    rv = N.new("FunctionNodeRandomValue"); rv.data_type = "FLOAT_VECTOR"
    rv.inputs[0].default_value = (0, 0, 0); rv.inputs[1].default_value = (1, 1, 1); rv.inputs["Seed"].default_value = seed
    sx = N.new("ShaderNodeSeparateXYZ"); L.new(rv.outputs[0], sx.inputs[0])
    tm = N.new("GeometryNodeInputSceneTime")
    u = _m(N, L, "FRACT", _m(N, L, "ADD", sx.outputs["Z"], _m(N, L, "MULTIPLY", tm.outputs["Seconds"], laju / tinggi)))
    z = _m(N, L, "MULTIPLY_ADD", u, -tinggi, tinggi)
    x = _m(N, L, "ADD", _m(N, L, "MULTIPLY_ADD", sx.outputs["X"], lebar, -lebar / 2), _m(N, L, "MULTIPLY", u, miring * tinggi))
    y = _m(N, L, "MULTIPLY_ADD", sx.outputs["Y"], panjang, -panjang / 2)
    cb = N.new("ShaderNodeCombineXYZ"); L.new(x, cb.inputs[0]); L.new(y, cb.inputs[1]); L.new(z, cb.inputs[2])
    L.new(cb.outputs[0], pt.inputs["Position"])
    oi = N.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = butir
    ip = N.new("GeometryNodeInstanceOnPoints")
    sumber = pt.outputs[0]
    for (bx, by_, bz), br in bebas:                 # bola bebas butir (koordinat dunia, mis. di depan lensa kamera)
        ps = N.new("GeometryNodeInputPosition")
        dv = N.new("ShaderNodeVectorMath"); dv.operation = "DISTANCE"
        dv.inputs[1].default_value = (bx - pusat[0], by_ - pusat[1], bz - z0)
        L.new(ps.outputs[0], dv.inputs[0])
        lt = _m(N, L, "LESS_THAN", dv.outputs["Value"], br)
        dg = N.new("GeometryNodeDeleteGeometry"); dg.domain = "POINT"
        L.new(sumber, dg.inputs["Geometry"]); L.new(lt, dg.inputs["Selection"]); sumber = dg.outputs[0]
    L.new(sumber, ip.inputs["Points"]); L.new(oi.outputs["Geometry"], ip.inputs["Instance"])
    if acak_rot:
        r2 = N.new("FunctionNodeRandomValue"); r2.data_type = "FLOAT_VECTOR"
        r2.inputs[0].default_value = (0, 0, 0); r2.inputs[1].default_value = (6.28, 6.28, 6.28); r2.inputs["Seed"].default_value = seed + 7
        L.new(r2.outputs[0], ip.inputs["Rotation"])
    else:
        ip.inputs["Rotation"].default_value = (0.0, -math.atan(miring), 0.0)
    r3 = N.new("FunctionNodeRandomValue"); r3.data_type = "FLOAT"
    fin = [s for s in r3.inputs if s.enabled]
    fin[0].default_value = 1.0 - acak_skala; fin[1].default_value = 1.0; r3.inputs["Seed"].default_value = seed + 3
    L.new([s for s in r3.outputs if s.enabled][0], ip.inputs["Scale"])
    L.new(ip.outputs[0], go.inputs[0])
    return ob



def tetes(nama, ukuran, warna, rough=0.9, emit=None, kuat=0.0, bentuk="tetes"):
    """Bentuk satu butir hujan (disembunyikan jauh di bawah laut; dipakai node Object Info)."""
    bm = bmesh.new()
    if bentuk == "kerikil":
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1)
        rr = random.Random(len(nama))
        for v in bm.verts: v.co *= rr.uniform(0.75, 1.15)
    else:
        bmesh.ops.create_uvsphere(bm, u_segments=6, v_segments=4, radius=1)
    bmesh.ops.scale(bm, vec=ukuran, verts=bm.verts)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); ob.location = (0, 0, -9000)
    ob.data.materials.append(mat(nama + "_m", warna, rough=rough, emit=emit, strength=kuat))
    return ob




def laporan_ik():
    grup = {}
    for nm, sisi, f, e in IKLOG:
        g = grup.setdefault((nm, sisi, shot_di(f)), [0, 0, 0.0]); g[0] += 1; g[1] += e > 0.03; g[2] = max(g[2], e)
    print(f"IK: {len(IKLOG)} hitungan")
    for (nm, sisi, n), (c, bad, mx) in grup.items():
        if bad: print(f"  IK {n} {nm} {sisi}: {bad}/{c} meleset, maks {mx:.3f} m")
    for k, v in sorted(HADIR.items()): print("  hadir", k, sorted((n for n in v if n in SET_SHOTS), key=SET_SHOTS.index))


def tampilkan_tokoh():
    for k, Pp in TKH.items():
        VIS.append((Pp["root"], sorted((n for n in HADIR.get(k, set()) if n in SET_SHOTS), key=SET_SHOTS.index)))   # tanpa shot dibuang
