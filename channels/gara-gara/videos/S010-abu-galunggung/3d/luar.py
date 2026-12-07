"""Pesawat dari luar (kartun, tanpa logo/nama) + pohon pinus + bukit — dipakai set G, I, J, K. Badan pesawat di sumbu +X (hidung ke +X)."""
import math, random
import bpy
from umum import *


def _di_permukaan(nama, root, pusat, sumbu, y, z, ukuran, m, sisi=1, tonjol=0.006):
    """Panel tipis tepat di permukaan elipsoid (pusat, sumbu a,b,c) pada (y, z) — menghadap normal permukaan."""
    from mathutils import Vector as V
    a, b, c = sumbu
    t = 1 - (y / b) ** 2 - (z / c) ** 2
    if t <= 0: return None
    x = pusat[0] + sisi * a * math.sqrt(t)
    n = V(((x - pusat[0]) / a ** 2, y / b ** 2, z / c ** 2)).normalized()
    p = V((x, y, z)) + n * tonjol
    ob = box(nama, (ukuran[2], ukuran[0], ukuran[1]), tuple(p), m, bevel=min(ukuran[:2]) * 0.18, parent=root)
    ob.rotation_mode = "QUATERNION"; ob.rotation_quaternion = n.to_track_quat("X", "Z")
    return ob


def _detail_pesawat(nama, root, R, Lb, mb, mg):
    """Detail kecil (pemilik 2026-11-21: 'pesawatnya belum ada kaca depan'): kaca kokpit 6 panel ber-bingkai, jendela kabin
    menonjol ber-bingkai, garis pintu, lampu pendaratan, perut sayap, antena. Tanpa logo/nama."""
    kaca = mat("kaca_kokpit_luar2", "#0d141c", rough=0.06, metal=0.0)
    bingkai = mat("bingkai_kaca", "#3a4048", rough=0.4)
    jdl = mat("jendela_luar2", "#141c26", rough=0.08)
    garis_pintu = mat("garis_pintu_luar", "#8a929c", rough=0.5)
    hidung = ((Lb / 2, 0, 0), (R * 1.5, R, R * 0.95))
    # kaca depan: 3 panel per sisi (depan, samping depan, samping), bingkai gelap di belakangnya
    for sy in (-1, 1):
        for k, (y, z, w, h) in enumerate(((0.3, 0.95, 0.55, 0.42), (0.85, 0.9, 0.5, 0.4), (1.3, 0.8, 0.42, 0.36))):
            _di_permukaan(f"{nama}_bk{sy}{k}", root, *hidung, sy * y, z, (w + 0.1, h + 0.1, 0.03), bingkai, tonjol=0.004)
            _di_permukaan(f"{nama}_kc{sy}{k}", root, *hidung, sy * y, z, (w, h, 0.03), kaca, tonjol=0.014)
    # jendela kabin: bingkai + kaca di permukaan silinder
    zj = 0.45; yj = math.sqrt(R * R - zj * zj)
    for sy in (-1, 1):
        for k in range(22):
            x = -Lb / 2 + 2 + k * 1.05
            if k in (1, 20): continue                       # tempat pintu
            for nm_, ukr, m_, d in (("jb", (0.36, 0.48), bingkai, 0.006), ("jd", (0.26, 0.38), jdl, 0.016)):
                o = box(f"{nama}_{nm_}{sy}{k}", (ukr[0], 0.02, ukr[1]), (x, sy * (yj + d), zj), m_, bevel=0.09, parent=root)
                o.rotation_euler = (math.atan2(zj, yj) * -sy, 0, 0)
        # garis pintu depan & belakang
        for x in (-Lb / 2 + 2 + 1.05, -Lb / 2 + 2 + 20 * 1.05):
            for dx, dz, w, h in ((-0.45, 0, 0.04, 1.9), (0.45, 0, 0.04, 1.9), (0, 0.95, 0.94, 0.04), (0, -0.95, 0.94, 0.04)):
                zz = 0.15 + dz; yy = math.sqrt(max(0.01, R * R - zz * zz)) + 0.008
                o = box(f"{nama}_pt{sy}{x:.0f}{dx}{dz}", (w, 0.015, h), (x + dx, sy * yy, zz), garis_pintu, bevel=0, parent=root)
                o.rotation_euler = (math.atan2(zz, yy) * -sy, 0, 0)
            box(f"{nama}_jp{sy}{x:.0f}", (0.24, 0.02, 0.32), (x, sy * (math.sqrt(R * R - 0.5 ** 2) + 0.016), 0.5), jdl, bevel=0.08, parent=root).rotation_euler = (math.atan2(0.5, 1.83) * -sy, 0, 0)
    # lampu pendaratan di kaki depan + lampu anti-tabrakan merah di atas & bawah
    for nm_, p_, w_ in (("ll", (Lb / 2 - 1.2, 0, -R - 0.35), "#fff4d8"), ("bcn_a", (0, 0, R + 0.05), "#ff3020"), ("bcn_b", (2, 0, -R - 0.05), "#ff3020")):
        sphere(f"{nama}_{nm_}", 0.12, p_, mat(f"lampu_{nm_}", "#000000", emit=w_, strength=8), seg=12, parent=root)
    # perut sayap (belly fairing) + antena kecil
    G(sphere(nama + "_perut", 1.0, (-1.0, 0, -R + 0.25), mb, scale=(4.5, 1.6, 0.6), seg=32, parent=root), 0.03)
    box(nama + "_antena", (0.35, 0.04, 0.3), (4.0, 0, R + 0.12), mg, rot=(0, -0.4, 0), bevel=0.01, parent=root)
    # garis sambungan hidung (radome)
    sphere(nama + "_radome", R * 0.42, (Lb / 2 + R * 1.5 * 0.95, 0, -0.2), mat("radome", "#eceef0", rough=0.45), scale=(0.55, 1, 0.95), seg=32, parent=root)


def _mesin_depan(nama, root, p):
    """Muka mesin: bibir logam, kipas berbilah, kerucut spiral di tengah."""
    x, y, z = p
    bpy.ops.mesh.primitive_torus_add(major_radius=0.9, minor_radius=0.08, major_segments=40, minor_segments=10, location=(x + 0.05, y, z), rotation=(0, math.pi / 2, 0))
    lip = bpy.context.active_object; lip.name = nama + "_bibir"; lip.parent = root
    lip.data.materials.append(mat("bibir_mesin", "#c9ced4", rough=0.25, metal=0.8)); bpy.ops.object.shade_smooth()
    cyl(nama + "_dalam", 0.86, 0.02, (x + 0.02, y, z), mat("dalam_mesin", "#121418", rough=0.6), rot=(0, math.pi / 2, 0), seg=32, bevel=0, parent=root)
    kipas = mat("kipas_mesin", "#6a7078", rough=0.3, metal=0.75)
    for k in range(18):
        a = k * 2 * math.pi / 18
        box(f"{nama}_bilah{k}", (0.02, 0.13, 0.62), (x + 0.045, y + math.cos(a) * 0.48, z + math.sin(a) * 0.48), kipas, rot=(a - math.pi / 2, 0.5, 0), bevel=0, parent=root)
    cyl(nama + "_spinner", 0.24, 0.32, (x + 0.2, y, z), mat("spinner", "#2a2d33", rough=0.3, metal=0.5), r2=0.02, rot=(0, math.pi / 2, 0), seg=20, bevel=0, parent=root)


def pesawat(nama, loc, rotz=0.0, s=1.0, ekor="#c8d0d8", badan="#f4f6f8", garis="#9aa4ae", parent=None, nav=True):
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz); root.scale = (s, s, s)
    mb = mat(f"badan_{badan}", badan, rough=0.35); mg = mat(f"garis_{garis}", garis, rough=0.4); me = mat(f"ekor_{ekor}", ekor, rough=0.4)
    kaca = mat("kaca_kokpit_luar", "#1c2836", rough=0.1, metal=0.3)
    R = 1.9; Lb = 26
    G(cyl(nama + "_badan", R, Lb, (0, 0, 0), mb, rot=(0, math.pi / 2, 0), seg=40, bevel=0, parent=root), 0.03)
    G(sphere(nama + "_hidung", R, (Lb / 2, 0, 0), mb, scale=(1.5, 1, 0.95), seg=40, parent=root), 0.03)
    G(cyl(nama + "_buntut", R, 6, (-Lb / 2 - 3, 0, 0.5), mb, r2=0.35, rot=(0, -math.pi / 2 - 0.08, 0), seg=40, bevel=0, parent=root), 0.03)
    box(nama + "_garis", (Lb, 0.02, 0.18), (0, -R + 0.03, -0.25), mg, bevel=0, parent=root)
    box(nama + "_garisB", (Lb, 0.02, 0.18), (0, R - 0.03, -0.25), mg, bevel=0, parent=root)
    _detail_pesawat(nama, root, R, Lb, mb, mg)
    for sy in (-1, 1):
        # sayap + mesin
        w = box(f"{nama}_sayap{sy}", (4.2, 13, 0.3), (-1.0, sy * 7.5, -1.1), mb, rot=(sy * 0.06, 0, sy * -0.35), bevel=0.1, parent=root)
        G(w, 0.03)
        G(cyl(f"{nama}_mesin{sy}", 0.95, 3.2, (1.2, sy * 5.0, -2.0), mg, rot=(0, math.pi / 2, 0), seg=28, bevel=0.05, parent=root), 0.03)
        _mesin_depan(f"{nama}_m{sy}", root, (2.8, sy * 5.0, -2.0))
        # winglet di ujung sayap
        G(box(f"{nama}_winglet{sy}", (1.4, 0.18, 1.8), (-3.2, sy * 13.9, -0.2), mb, rot=(sy * -0.35, 0.35, 0), bevel=0.06, parent=root), 0.03)
        G(box(f"{nama}_ekordatar{sy}", (2.4, 5.0, 0.2), (-Lb / 2 - 4, sy * 2.6, 0.9), mb, rot=(0, 0, sy * -0.4), bevel=0.06, parent=root), 0.03)
        if nav:
            sphere(f"{nama}_nav{sy}", 0.12, (-2.6, sy * 13.8, -0.5), mat(f"nav{sy}", "#000000", emit=("#ff2a2a" if sy > 0 else "#2aff5a"), strength=12), seg=10, parent=root)
    G(box(nama + "_ekortegak", (4.0, 0.3, 5.2), (-Lb / 2 - 3.6, 0, 3.4), me, rot=(0, -0.5, 0), bevel=0.1, parent=root), 0.03)
    for sx, z in ((Lb / 2 - 1.5, -R - 0.9), (-1.5, -R - 0.9)):
        rod(nama + "_roda_t", (sx, 0, -R + 0.2), (sx, 0, z + 0.3), 0.12, mg, parent=root)
        cyl(nama + "_roda", 0.45, 0.4, (sx, 0, z + 0.1), mat("ban", "#1d1d20", rough=0.8), rot=(math.pi / 2, 0, 0), seg=20, parent=root)
    return root


def pinus(nama, loc, h=6.0, warna="#2f5a3a", salju=False, parent=None):
    root = empty(nama, loc, parent)
    cyl(nama + "_btg", 0.15 * h / 6, h * 0.3, (0, 0, h * 0.15), mat("btg_pinus", "#5a3e2a", rough=0.9), seg=8, bevel=0, parent=root)
    for k in range(3):
        cyl(f"{nama}_d{k}", (1.3 - k * 0.33) * h / 6, h * 0.38, (0, 0, h * (0.28 + k * 0.22)), mat(f"daun_pinus_{warna}", warna, rough=0.85), r2=0.05, seg=9, bevel=0, parent=root)
        if salju:
            cyl(f"{nama}_s{k}", (1.0 - k * 0.27) * h / 6, h * 0.12, (0, 0, h * (0.36 + k * 0.22)), mat("salju_pinus", "#eef3f8", rough=0.8), r2=0.05, seg=9, bevel=0, parent=root)
    return root


def bukit(nama, loc, r, h, warna, parent=None):
    return sphere(nama, r, loc, mat(f"bukit_{warna}", warna, rough=0.95), scale=(1, 0.8, h / r), seg=24, parent=parent)


def gunung(nama, loc, r, h, salju=0.5, batu="#56606e", parent=None):
    root = empty(nama, loc, parent)
    cyl(nama + "_b", r, h, (0, 0, h / 2), mat("batu_gn", batu, rough=0.95), r2=r * 0.04, seg=16, bevel=0, parent=root)
    cyl(nama + "_s", r * salju * 1.03, h * salju, (0, 0, h * (1 - salju / 2) + 1), mat("salju_gn", "#f2f5f9", rough=0.8), r2=r * 0.03, seg=16, bevel=0, parent=root)
    return root


def pegunungan(nama, x0, x1, y0, y1, tinggi=1600, nx=160, ny=110, seed=3, lembah_y=None, salju_z=0.55):
    """Medan pegunungan (grid ber-noise ridged) dengan salju di puncak lewat shader berdasarkan tinggi.
    lembah_y = (y, lebar) membuat lembah datar memanjang di X."""
    import bmesh
    from mathutils import noise, Vector as V
    me = bpy.data.meshes.new(nama); bm = bmesh.new()
    vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            p = V((x / 2600 + seed, y / 2600 + seed * 2, 0))
            h = noise.ridged_multi_fractal(p, 1.0, 2.1, 6, 1.0, 2.0, noise_basis="PERLIN_ORIGINAL")
            h = max(0.0, h - 0.35) * tinggi
            if lembah_y:
                d = abs(y - lembah_y[0]) / lembah_y[1]; h *= min(1.0, d ** 1.6)
            row.append(bm.verts.new((x, y, h)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    m = bpy.data.materials.new(nama + "_m"); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    geo = N.new("ShaderNodeNewGeometry"); sep = N.new("ShaderNodeSeparateXYZ"); Lk.new(geo.outputs["Position"], sep.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.004
    tc = N.new("ShaderNodeTexCoord"); Lk.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMath"); mr.operation = "MULTIPLY_ADD"; mr.inputs[1].default_value = 1.0 / tinggi
    Lk.new(sep.outputs["Z"], mr.inputs[0])
    nm = N.new("ShaderNodeMath"); nm.operation = "MULTIPLY"; nm.inputs[1].default_value = 0.25
    Lk.new(nz.outputs["Fac"], nm.inputs[0]); Lk.new(nm.outputs[0], mr.inputs[2])
    # kemiringan: lereng curam tetap batu
    dz = N.new("ShaderNodeSeparateXYZ"); Lk.new(geo.outputs["Normal"], dz.inputs[0])
    tambah = N.new("ShaderNodeMath"); tambah.operation = "MULTIPLY"
    Lk.new(mr.outputs[0], tambah.inputs[0]); Lk.new(dz.outputs["Z"], tambah.inputs[1])
    cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = salju_z * 0.62; cr.color_ramp.elements[1].position = salju_z * 0.7
    cr.color_ramp.elements[0].color = (*lin("#4a5562"), 1); cr.color_ramp.elements[1].color = (*lin("#f2f6fa"), 1)
    hutan = N.new("ShaderNodeValToRGB"); hutan.color_ramp.elements[0].position = 0.05; hutan.color_ramp.elements[1].position = 0.16
    hutan.color_ramp.elements[0].color = (*lin("#2e4a3c"), 1); hutan.color_ramp.elements[1].color = (1, 1, 1, 1)
    Lk.new(tambah.outputs[0], cr.inputs[0]); Lk.new(mr.outputs[0], hutan.inputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 1.0
    Lk.new(cr.outputs[0], mx.inputs[6]); Lk.new(hutan.outputs[0], mx.inputs[7]); Lk.new(mx.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.85
    ob.data.materials.append(m)
    return ob
