"""Pembangun bersama set laut Krakatau: laut (Ocean), bukit cakrawala, kolom abu kartun, petir, kapal uap (Loudon, dari
uji-3d/adegan_loudon.py), kapal layar, perahu nelayan, lentera. Satuan: meter di ruang lokal kapal; set besar boleh
menskala induk. Diimpor sesudah umum (butuh scn, F0, F1, G)."""
import math, random, bmesh
import bpy
from mathutils import Vector
from umum import *
import umum as U


# ---------------------------------------------------------------- laut
def laut(nama, pusat=(0, 0), spasial=120, ulang=9, resolusi=12, warna="#0f2a33", warna_jauh="#0c222b", tinggi=0.9, angin=14,
         pilin=1.1, z=-0.2, f0=None, f1=None, rough=0.12, seed=3, jauh=True):
    """Laut ber-ombak (modifier Ocean, waktu berjalan sepanjang rentang set) + bidang laut jauh sampai cakrawala."""
    f0 = U.F0 if f0 is None else f0; f1 = U.F1 if f1 is None else f1
    bpy.ops.mesh.primitive_plane_add(size=2)
    sea = bpy.context.active_object; sea.name = nama
    oc = sea.modifiers.new("ombak", "OCEAN"); oc.geometry_mode = "GENERATE"
    oc.resolution = resolusi; oc.spatial_size = spasial; oc.repeat_x = oc.repeat_y = ulang; oc.wave_scale = tinggi
    oc.choppiness = pilin; oc.wind_velocity = angin; oc.random_seed = seed
    oc.time = f0 / FPS; oc.keyframe_insert("time", frame=f0); oc.time = f1 / FPS; oc.keyframe_insert("time", frame=f1)
    for fc in sea.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
    half = spasial * ulang / 2
    sea.location = (pusat[0] - half, pusat[1] - half, z)
    m = mat(nama + "_m", warna, rough=rough, spec=0.6)
    sea.data.materials.append(m)
    for p in sea.data.polygons: p.use_smooth = True
    out = {"laut": sea, "mat": m, "oc": oc}
    if jauh:
        # bidang grid bersegmen (bukan kotak 60 km 1 sisi): segitiga raksasa terpotong near-plane kamera → kedip seluruh laut (S010 2b, Krakatau 33b)
        bpy.ops.mesh.primitive_grid_add(x_subdivisions=240, y_subdivisions=240, size=60000, location=(pusat[0], pusat[1], z - 0.6))
        jh = bpy.context.active_object; jh.name = nama + "_jauh"
        jh.data.materials.append(mat(nama + "_jauh_m", warna_jauh, rough=0.4, spec=0.3))
        out["jauh"] = jh
    return out


def bukit_cakrawala(nama, pusat, jarak, sudut0, sudut1, n=14, tinggi=(40, 90), lebar=(160, 260), warna="#2a3a2e", seed=4):
    """Deret bukit (ellipsoid) di cakrawala antara sudut0..sudut1 (radian, dari +X berlawanan jarum jam)."""
    r = random.Random(seed); m = mat(nama + "_m", warna, rough=0.95); out = []
    for i in range(n):
        a = sudut0 + (sudut1 - sudut0) * (i + r.uniform(0.2, 0.8)) / n
        d = jarak * r.uniform(0.95, 1.08)
        x, y = pusat[0] + d * math.cos(a), pusat[1] + d * math.sin(a)
        out.append(sphere(f"{nama}{i}", 1.0, (x, y, -5), m, scale=(r.uniform(*lebar), r.uniform(*lebar) * 0.6, r.uniform(*tinggi)), seg=20))
    return out


# ---------------------------------------------------------------- abu, petir, kilatan
def mat_abu(nama, warna="#4a423d", bawah=None, kuat_bawah=0.0):
    m = mat(nama, warna, rough=1.0, emit=bawah or "#000000", strength=kuat_bawah)
    return m


def kolom_abu(nama, pusat, tinggi, r0, r1, n=26, payung=0, m=None, m_bawah=None, f_mulai=None, durasi=0, seed=9, noise=(90, 14),
              garis=None, rata_atas=0.8):
    """Kolom abu kartun dari gumpalan bola. f_mulai/durasi: gumpalan muncul berurutan dari bawah ke atas (tumbuh).
    noise = (skala, kuat) goyang lokasi. Kembalikan daftar gumpalan."""
    rp = random.Random(seed); out = []
    m = m or mat_abu(nama + "_m")
    for i in range(n):
        t = i / max(1, n - 1); z = pusat[2] + r0 * 0.6 + t * tinggi
        r = r0 + (r1 - r0) * t + rp.uniform(-0.15, 0.15) * r0
        x = pusat[0] + rp.uniform(-1, 1) * (r0 * 0.3 + t * r1 * 0.6); y = pusat[1] + rp.uniform(-1, 1) * (r0 * 0.3 + t * r1 * 0.6)
        mm = m_bawah if (m_bawah is not None and i < max(2, n // 7)) else m
        out.append(sphere(f"{nama}{i}", r, (x, y, z), mm, scale=(1, 1, rata_atas), seg=20))
    for k in range(payung):
        a = k / payung * 6.283; R_ = r1 * 1.9
        out.append(sphere(f"{nama}_p{k}", r1 * rp.uniform(0.8, 1.15), (pusat[0] + R_ * math.cos(a), pusat[1] + R_ * math.sin(a),
                                                                     pusat[2] + tinggi + rp.uniform(-0.1, 0.1) * r1), m, scale=(1, 1, 0.6), seg=20))
    for i, o in enumerate(out):
        o.keyframe_insert("location", frame=1)
        for fc in o.animation_data.action.fcurves:
            md = fc.modifiers.new("NOISE"); md.scale = noise[0]; md.strength = noise[1]; md.phase = i * 7.3 + seed
        if f_mulai is not None:
            ti = (i if i < n else n + (i - n) * 0.3) / max(1, n + payung * 0.3)
            fa = int(f_mulai + ti * durasi)
            s1 = tuple(o.scale)
            o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=1); o.keyframe_insert("scale", frame=fa)
            o.scale = tuple(v * 1.12 for v in s1); o.keyframe_insert("scale", frame=fa + 8)
            o.scale = s1; o.keyframe_insert("scale", frame=fa + 16)
    if garis:
        Gs(out, garis)
    return out


def tumbuh(objs, f0, durasi, urut=True):
    """Objek muncul (skala 0 → 1) berurutan dari f0 selama `durasi` frame."""
    for i, o in enumerate(objs):
        fa = int(f0 + (i / max(1, len(objs) - 1)) * durasi) if urut else f0
        s1 = tuple(o.scale)
        o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=1); o.keyframe_insert("scale", frame=fa)
        o.scale = tuple(v * 1.12 for v in s1); o.keyframe_insert("scale", frame=fa + 6)
        o.scale = s1; o.keyframe_insert("scale", frame=fa + 12)


def petir(nama, p0, p1, seg=9, acak=0.12, tebal=0.25, warna="#e8eeff", kuat=60, seed=1, cabang=2):
    """Petir kartun: kurva zig-zag dari p0 ke p1 (+ cabang). Kembalikan (objek-objek, bahan)."""
    r = random.Random(seed)
    m = mat(nama + "_m", warna, emit=warna, strength=kuat)
    p0 = Vector(p0); p1 = Vector(p1); L = (p1 - p0).length
    def garis(a, b, n, nm, t_):
        pts = []
        for i in range(n + 1):
            u = i / n; p = a.lerp(b, u)
            if 0 < i < n: p += Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-0.3, 0.3))) * acak * L
            pts.append(p)
        cd = bpy.data.curves.new(nm, "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = t_; cd.bevel_resolution = 1
        sp = cd.splines.new("POLY"); sp.points.add(len(pts) - 1)
        for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
        cd.materials.append(m)
        return link(bpy.data.objects.new(nm, cd)), pts
    ob, pts = garis(p0, p1, seg, nama, tebal); out = [ob]
    for c in range(cabang):
        i = r.randint(2, seg - 2); a = pts[i]
        b = a + (p1 - p0).normalized() * L * 0.25 + Vector((r.uniform(-1, 1), r.uniform(-1, 1), 0)) * L * 0.18
        o2, _ = garis(a, b, 4, f"{nama}_c{c}", tebal * 0.6); out.append(o2)
    return out, m


def kedip_petir(objs, frames, lama=4):
    """Petir tampil sekejap di setiap frame dalam `frames` (hide_render konstan)."""
    for o in objs:
        keys = [(1, True)]
        for f in frames:
            keys += [(f, False), (f + 1, True), (f + 2, False), (f + lama, True)]
        for f, v in sorted(keys):
            o.hide_render = v; o.keyframe_insert("hide_render", frame=f)


# ---------------------------------------------------------------- kapal uap (Loudon) — dari uji-3d/adegan_loudon.py
def kapal_uap(nama, lambung="#25262b", bawah="#7b2e22", garis_putih=True, cerobong="#1b1b1d", cincin="#c9a24a", rumah="#e9e2d0",
              muatan=True, lentera=True, sekoci=True, garis_tepi=0.028, f0=None, f1=None, layar=True):
    """Kapal uap pos ±40 m (haluan +X, geladak z = DK). Kembalikan dict: root, DK, MAIN_TOP, FORE_TOP, LANTERNS, jendela, ..."""
    f0 = U.F0 if f0 is None else f0; f1 = U.F1 if f1 is None else f1
    WOOD_DECK = mat_textured("deck", "#b07a48", "#8a5a33", "planks", 1.6, extra_dark="#3b2615")
    WOOD = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)
    WOOD_DARK = mat_textured("wood_dark", "#5e3b22", "#432814", "wood", 3)
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    HULL_TOP = mat(nama + "_hull_top", lambung, rough=0.5, metal=0.3)
    HULL_RED = mat(nama + "_hull_bawah", bawah, rough=0.6)
    WHITE = mat(nama + "_putih", rumah, rough=0.55)
    CREAM = mat("canvas", "#d8ccaa", rough=0.9)
    ROPE = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
    GLASS = mat("lamp_glass", "#ffcf87", rough=0.1, emit="#ffb357", strength=12)
    WINDOW = mat(nama + "_jendela", "#ffcf87", rough=0.3, emit="#ffae4d", strength=6)
    BLACK = mat(nama + "_cerobong", cerobong, rough=0.6)
    BAND = mat(nama + "_cincin", cincin, rough=0.5)
    DECK, KOTOR = mat_dirt_mix(WOOD_DECK, "#6a6058", nama + "_kotor")
    ship = empty(nama)
    L0, L1 = -20.0, 20.0
    def half_w(x):
        if x > 6: return 4.0 * max(0.0, 1 - ((x - 6) / 14) ** 2) ** 0.6
        if x < -15: return 4.0 * max(0.15, 1 - ((x + 15) / 5.5) ** 2) ** 0.5
        return 4.0
    bm = bmesh.new(); prof = [(-1, 2.0), (-0.97, 0.6), (-0.9, -0.2), (-0.65, -1.4), (0, -1.9), (0.65, -1.4), (0.9, -0.2), (0.97, 0.6), (1, 2.0)]
    st = []
    for i in range(41):
        x = L0 + (L1 - L0) * i / 40; wv = max(half_w(x), 0.02)
        st.append([bm.verts.new((x, sy * wv, z if wv > 0.05 else max(z, 0.4 * z))) for sy, z in prof])
    for i in range(40):
        for j in range(len(prof) - 1):
            bm.faces.new((st[i][j], st[i + 1][j], st[i + 1][j + 1], st[i][j + 1]))
    bm.faces.new(st[0][::-1])
    hull = bpy.data.meshes.new(nama + "_lambung"); bm.to_mesh(hull); bm.free()
    ho = link(bpy.data.objects.new(nama + "_lambung", hull)); ho.parent = ship
    ho.data.materials.append(HULL_TOP); ho.data.materials.append(HULL_RED)
    for p in ho.data.polygons:
        p.use_smooth = True; p.material_index = 1 if p.center.z < 0.15 else 0
    garis = [ho]
    if garis_putih:
        for x0 in range(-19, 19):
            xm = x0 + 0.5; wv = half_w(xm)
            if wv > 0.3:
                for sy in (-1, 1):
                    box(nama + "_garis", (1.02, 0.03, 0.12), (xm, sy * (wv * 0.985 + 0.02), 1.55), WHITE, bevel=0.0, parent=ship)
    bm = bmesh.new()
    xs = [L0 + (L1 - L0) * i / 40 for i in range(41)]
    pts = [(x, -half_w(x)) for x in xs] + [(x, half_w(x)) for x in reversed(xs)]
    vs = [bm.verts.new((x, y, 2.0)) for x, y in pts]
    bm.faces.new(vs); bmesh.ops.solidify(bm, geom=bm.faces[:], thickness=0.12)
    deck = bpy.data.meshes.new(nama + "_geladak"); bm.to_mesh(deck); bm.free()
    do = link(bpy.data.objects.new(nama + "_geladak", deck)); do.parent = ship; do.data.materials.append(DECK)
    for side in (-1, 1):
        prev = None
        for x in [L0 + 0.6 + 1.25 * i for i in range(32)]:
            if x > L1 - 0.8: break
            y = side * (half_w(x) - 0.08)
            garis.append(box(nama + "_tiang_pagar", (0.1, 0.1, 0.95), (x, y, 2.5), WOOD_DARK, parent=ship, bevel=0.015))
            p = Vector((x, y, 2.98))
            if prev: rod(nama + "_pegangan", prev, p, 0.055, WOOD, parent=ship, seg=10)
            prev = p
        for xx in range(-18, 18, 2):
            xm = xx + 1; y = side * (half_w(xm) - 0.06)
            garis.append(box(nama + "_papan_pagar", (2.0, 0.05, 0.35), (xm, y, 2.25), WOOD_DARK, parent=ship, bevel=0.01))
    garis += [box(nama + "_rumah", (9, 5.2, 2.5), (6.5, 0, 3.3), WHITE, parent=ship, bevel=0.06),
              box(nama + "_atap_rumah", (9.6, 5.8, 0.15), (6.5, 0, 4.62), WOOD_DARK, parent=ship, bevel=0.03)]
    jendela = []
    for x in (3.0, 4.6, 6.2, 7.8, 9.4):
        for sy in (-1, 1):
            jendela.append(box(nama + "_jendela", (0.7, 0.06, 0.6), (x, sy * 2.62, 3.6), WINDOW, parent=ship, bevel=0.02))
            box(nama + "_bingkai", (0.85, 0.05, 0.75), (x, sy * 2.6, 3.6), WOOD_DARK, parent=ship, bevel=0.01)
    garis.append(box(nama + "_pintu", (0.06, 1.0, 1.9), (1.98, 0, 3.0), WOOD, parent=ship, bevel=0.02))
    garis += [box(nama + "_anjungan", (3.2, 5.0, 1.6), (9.5, 0, 5.5), WHITE, parent=ship, bevel=0.05),
              box(nama + "_atap_anjungan", (3.8, 6.4, 0.12), (9.5, 0, 6.38), WOOD_DARK, parent=ship, bevel=0.02)]
    for sy in (-1, 0, 1):
        box(nama + "_jendela_anj", (0.06, 1.2, 0.6), (7.88, sy * 1.5, 5.7), WINDOW, parent=ship, bevel=0.02)
    # kemudi roda di anjungan (atap terbuka di belakang anjungan)
    garis += [cyl(nama + "_cerobong", 1.0, 6.0, (4.0, 0, 7.6), BLACK, parent=ship),
              cyl(nama + "_cincin_cerobong", 1.03, 0.8, (4.0, 0, 9.4), BAND, parent=ship),
              cyl(nama + "_bibir_cerobong", 1.1, 0.25, (4.0, 0, 10.55), BLACK, parent=ship)]
    for x, sy in ((0.8, -1.4), (0.8, 1.4), (-12.6, -3.0)):
        garis.append(cyl(nama + "_vent", 0.22, 1.4, (x, sy, 2.7), WHITE, parent=ship))
        sphere(nama + "_vent_mulut", 0.38, (x - 0.15, sy, 3.5), WHITE, scale=(1, 1, 0.9), parent=ship, cut=lambda c: c.x < -0.12)
        cyl(nama + "_vent_dalam", 0.27, 0.05, (x - 0.33, sy, 3.5), mat("vent_in", "#7a2a20"), rot=(0, math.pi / 2, 0), parent=ship)
    def mast(nm, x, h):
        garis.append(cyl(nm, 0.2, h, (x, 0, 2.0 + h / 2), WOOD, r2=0.1, parent=ship))
        for zf, ln in ((0.62, 7.0), (0.85, 5.0)):
            z = 2.0 + h * zf
            cyl(nm + "_yard", 0.09, ln, (x, 0, z), WOOD, rot=(math.pi / 2, 0, 0), r2=0.06, parent=ship)
            if layar:
                cyl(nm + "_layar", 0.18, ln * 0.92, (x + 0.05, 0, z - 0.18), CREAM, rot=(math.pi / 2, 0, 0), parent=ship)
        top = Vector((x, 0, 2.0 + h))
        cyl(nm + "_pucuk", 0.12, 0.25, (x, 0, 2.0 + h + 0.1), WOOD_DARK, parent=ship)
        for sy in (-1, 1):
            for dx in (-1.2, 0.0, 1.2):
                rod(nm + "_tali", (x, 0, 2.0 + h * 0.9), (x + dx, sy * (half_w(x) - 0.1), 2.95), 0.02, ROPE, parent=ship, seg=6)
        rod(nm + "_stag", top, (x + (12 if x < 10 else 8), 0, 3.0 if x < 10 else 2.9), 0.022, ROPE, parent=ship, seg=6)
        return top
    MAIN_TOP = mast(nama + "_tiang_utama", -6.0, 15.0)
    FORE_TOP = mast(nama + "_tiang_depan", 14.0, 13.0)
    garis += [box(nama + "_palka", (2.4, 2.0, 0.55), (-12.0, 0, 2.3), WOOD_DARK, parent=ship, bevel=0.04)]
    box(nama + "_palka_lubang", (1.9, 1.5, 0.05), (-12.0, 0, 2.58), mat("gelap", "#0b0806", rough=1), parent=ship, bevel=0.0)
    garis.append(box(nama + "_tutup_palka", (1.0, 1.8, 0.08), (-13.55, 0, 2.65), WOOD, rot=(0, math.radians(-20), 0), parent=ship))
    for i in range(4):
        box(nama + "_anak_tangga", (0.08, 1.2, 0.06), (-11.2 - i * 0.18, 0, 2.5 - i * 0.22), WOOD, parent=ship, bevel=0.0)
    if sekoci:
        for sy in (-1, 1):
            garis.append(sphere(nama + "_sekoci", 1.0, (-1.5, sy * 3.4, 4.2), WOOD, scale=(2.6, 0.75, 0.45), parent=ship, cut=lambda c: c.z > 0.15))
            garis.append(box(nama + "_kanvas_sekoci", (4.8, 1.3, 0.12), (-1.5, sy * 3.4, 4.3), CREAM, parent=ship, bevel=0.05))
            for dx in (-2.3, 1.2):
                rod(nama + "_davit", (-1.5 + dx, sy * 3.6, 2.9), (-1.5 + dx, sy * 3.5, 5.2), 0.06, IRON, parent=ship)
    DK = 2.06
    if muatan:
        for i, (x, y, rz) in enumerate([(-4.2, -2.4, 0.2), (-4.9, -2.6, 0.9), (-3.0, 2.75, 0.4), (-2.2, 3.0, 0.0), (-15.5, -2.0, 0.3)]):
            s = 0.85 if i % 2 else 1.0
            crate(f"{nama}_peti{i}", (x, y, DK + s / 2), s, WOOD, WOOD_DARK, rot=(0, 0, rz))
        crate(nama + "_peti_atas", (-4.5, -2.5, DK + 1.0 + 0.35), 0.7, WOOD, WOOD_DARK, rot=(0, 0, 0.5))
        for i, (x, y) in enumerate([(-7.3, -2.6), (-7.9, -2.0), (-8.6, -2.7), (-16.2, 2.2), (-15.4, 2.6), (0.5, 2.9)]):
            barrel(f"{nama}_tong{i}", (x, y, DK + 0.45), WOOD, IRON)
        barrel(nama + "_tong_rebah", (-9.4, -2.5, DK + 0.33), WOOD, IRON, rot=(math.pi / 2, 0, 0.6))
        for x, y in ((-5.0, 1.5), (-10.5, -1.0), (12.5, 2.0), (-17.0, 0.0)):
            rope_coil(nama + "_gulungan", (x, y, DK), ROPE)
    garis.append(cyl(nama + "_jangkar_derek", 0.45, 1.6, (16.0, 0, 2.8), IRON, rot=(math.pi / 2, 0, 0), parent=ship))
    rod(nama + "_rantai", (16.5, 1.0, 2.6), (20.5, 1.2, -0.5), 0.05, IRON, parent=ship)
    LANTERNS = []
    if lentera:
        for i, (x, y, z) in enumerate([(-6.0, 0.35, 4.3), (-14.2, -1.7, 3.6), (-2.0, -2.9, 3.4), (1.6, 0.9, 3.9), (-15.0, -3.0, 3.4), (12.0, -2.0, 3.4)]):
            lr, ll = lantern(f"{nama}_lentera{i}", (x, y, z), IRON, GLASS, energy=90)
            LANTERNS.append((lr, ll))
            rod(nama + "_gantungan", (x, y, z + 0.27), (x, y, z + 0.7), 0.012, IRON)
            ayun(lr, "rotation_euler", (0.12, 0.08, 0), 70 + i * 7, f0=f0, f1=f1, fase=i, langkah=18, dasar=(0, 0, 0))
    for o in list(bpy.data.objects):
        if o.parent is None and o.name.startswith((nama + "_peti", nama + "_tong", nama + "_gulungan", nama + "_lentera", nama + "_gantungan")):
            o.parent = ship
    Gs([o for o in ship.children_recursive if o.type == "MESH" and o.name.split(".")[0].startswith(
        tuple(nama + s for s in ("_peti", "_tong", "_gulungan")))], garis_tepi)
    Gs(garis, garis_tepi)
    return {"root": ship, "DK": DK, "MAIN_TOP": MAIN_TOP, "FORE_TOP": FORE_TOP, "LANTERNS": LANTERNS, "jendela": jendela,
            "KOTOR": KOTOR, "WINDOW": WINDOW, "half_w": half_w, "lambung": ho}


def asap_cerobong(nama, kapal, f0, f1, tebal=1.0, warna="#3a3634", n=14, arah=(-1.0, 0.0)):
    """Kepulan asap cerobong: bola-bola yang terus naik & membesar (loop), anak kapal."""
    m = mat(nama + "_m", warna, rough=1.0)
    out = []
    per = 72
    for i in range(n):
        o = sphere(f"{nama}{i}", 0.9 * tebal, (4.0, 0, 11.0), m, seg=14, parent=kapal["root"])
        out.append(o)
        fase = int(i * per / n)
        f = f0 - per + fase
        while f < f1 + per:
            for u, (dx, dz, s) in ((0.0, (0, 0, 0.4)), (1.0, (14 * tebal, 9 * tebal, 2.6))):
                fr = int(f + u * per)
                o.location = (4.0 + arah[0] * dx, arah[1] * dx, 11.0 + dz); o.keyframe_insert("location", frame=fr)
                o.scale = (s * tebal,) * 3; o.keyframe_insert("scale", frame=fr)
            f += per
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
    return out


# ---------------------------------------------------------------- kapal layar & perahu
def kapal_layar(nama, panjang=30.0, tiang=3, lambung="#3a2a1e", layar_warna="#e8dfc6", garis_tepi=0.02, pita="#e9e2d0"):
    """Kapal layar dagang (barque) sederhana: lambung kayu, 2–3 tiang, layar persegi bertingkat. Haluan +X, geladak z≈1.6."""
    root = empty(nama)
    s = panjang / 30.0
    HUL = mat_textured(nama + "_lambung", lambung, "#1e140c", "planks", 2.5, rough=0.7)
    KAYU = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)
    LYR = mat_textured(nama + "_layar", layar_warna, "#cfc2a0", "cloth", 8, rough=0.95)
    TALI = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
    def hw(x):
        u = x / (15 * s)
        return 3.2 * s * max(0.05, 1 - max(0, u) ** 2 * 1.0) ** 0.7 * (1 if u > -0.85 else 0.75)
    bm = bmesh.new(); prof = [(-1, 1.6), (-0.95, 0.4), (-0.7, -0.9), (0, -1.6), (0.7, -0.9), (0.95, 0.4), (1, 1.6)]
    st = []
    for i in range(31):
        x = -15 * s + 30 * s * i / 30; w = hw(x)
        st.append([bm.verts.new((x, sy * w, z * s + (0.6 * s * (abs(x) / (15 * s)) ** 2))) for sy, z in prof])
    for i in range(30):
        for j in range(len(prof) - 1):
            bm.faces.new((st[i][j], st[i + 1][j], st[i + 1][j + 1], st[i][j + 1]))
    bm.faces.new(st[0][::-1]); bm.faces.new(st[-1])
    me = bpy.data.meshes.new(nama + "_lambung"); bm.to_mesh(me); bm.free()
    ho = link(bpy.data.objects.new(nama + "_lambung", me)); ho.parent = root; me.materials.append(HUL)
    for p in me.polygons: p.use_smooth = True
    out = [ho]
    box(nama + "_pita", (28 * s, 6.5 * s, 0.25 * s), (0, 0, 1.2 * s), mat(nama + "_pita_m", pita), parent=root, bevel=0)
    out.append(box(nama + "_dek", (28 * s, 5.8 * s, 0.15 * s), (0, 0, 1.55 * s), mat_textured("deck", "#b07a48", "#8a5a33", "planks", 1.6), parent=root, bevel=0))
    rod(nama + "_cucur", (14 * s, 0, 2.0 * s), (22 * s, 0, 5.0 * s), 0.18 * s, KAYU, parent=root)
    xs = [9.0, 0.0, -9.0][:tiang] if tiang == 3 else [6.0, -6.0]
    tops = []
    for k, x in enumerate(xs):
        h = (22 - 2 * k) * s
        out.append(cyl(f"{nama}_tiang{k}", 0.3 * s, h, (x * s, 0, 1.6 * s + h / 2), KAYU, r2=0.15 * s, parent=root))
        for j, (zf, w) in enumerate(((0.3, 13), (0.52, 11), (0.72, 8.5), (0.88, 6))):
            z = 1.6 * s + h * zf
            cyl(f"{nama}_yard{k}{j}", 0.12 * s, w * s, (x * s, 0, z), KAYU, rot=(math.pi / 2, 0, 0), parent=root)
            hl = h * (0.2 if j < 3 else 0.14)
            ly = sphere(f"{nama}_layar{k}{j}", 1.0, (x * s + 0.4 * s, 0, z - hl / 2), LYR, scale=(0.5 * s, w * s * 0.47, hl * 0.52), seg=16,
                        parent=root, cut=lambda c: c.x < 0.0)
            out.append(ly)
        tops.append(Vector((x * s, 0, 1.6 * s + h)))
        for sy in (-1, 1):
            rod(f"{nama}_tali{k}", (x * s, 0, 1.6 * s + h * 0.9), ((x - 1) * s, sy * hw(x * s) * 0.95, 1.8 * s), 0.04 * s, TALI, parent=root, seg=6)
    for a, b in zip(tops, tops[1:]):
        rod(nama + "_stag", a, b - Vector((0, 0, 3 * s)), 0.04 * s, TALI, parent=root, seg=6)
    rod(nama + "_stag_depan", tops[0], (21 * s, 0, 4.8 * s), 0.04 * s, TALI, parent=root, seg=6)
    Gs(out, garis_tepi)
    return {"root": root, "tops": tops, "dek_z": 1.6 * s}


def perahu_nelayan(nama, warna="#2f7fb8", pita="#e8c23a", panjang=7.0, cadik=True):
    root = empty(nama); s = panjang / 7.0
    m = mat(nama + "_m", warna, rough=0.5); p = mat(nama + "_pita", pita, rough=0.5)
    out = [sphere(nama + "_lambung", 1.0, (0, 0, 0.3 * s), m, scale=(3.5 * s, 0.7 * s, 0.55 * s), seg=20, parent=root, cut=lambda c: c.z > 0.35)]
    box(nama + "_pita", (6.4 * s, 1.3 * s, 0.1 * s), (0, 0, 0.42 * s), p, parent=root, bevel=0)
    out.append(box(nama + "_atap", (1.8 * s, 1.2 * s, 0.08 * s), (-0.8 * s, 0, 1.6 * s), mat("terpal_biru", "#3a6fb0", rough=0.8), parent=root, bevel=0.02))
    for x in (-1.6, 0.0):
        rod(nama + "_tiang", (x * s, -0.5 * s, 0.4 * s), (x * s, -0.5 * s, 1.6 * s), 0.04 * s, mat("kayu_perahu", "#8a6a44"), parent=root)
        rod(nama + "_tiang", (x * s, 0.5 * s, 0.4 * s), (x * s, 0.5 * s, 1.6 * s), 0.04 * s, mat("kayu_perahu", "#8a6a44"), parent=root)
    if cadik:
        for sy in (-1, 1):
            out.append(cyl(nama + "_cadik", 0.12 * s, 5.0 * s, (0, sy * 2.2 * s, 0.15 * s), mat("bambu", "#c9b27a"), rot=(0, math.pi / 2, 0), parent=root))
            for x in (-1.2, 1.2):
                rod(nama + "_lengan", (x * s, 0, 0.6 * s), (x * s, sy * 2.2 * s, 0.25 * s), 0.05 * s, mat("bambu", "#c9b27a"), parent=root)
    Gs(out, 0.02 * s)
    return root


def bergoyang(ob, amp_rot=(0.02, 0.012, 0.0), amp_z=0.12, periode=110, f0=None, f1=None, fase=0.0, langkah=12):
    """Benda terapung bergoyang di ombak (rotasi + naik turun) sepanjang rentang set."""
    f0 = U.F0 if f0 is None else f0; f1 = U.F1 if f1 is None else f1
    base_r = tuple(ob.rotation_euler); base_l = tuple(ob.location)
    for f in range(f0, f1 + 1, langkah):
        ph = 2 * math.pi * (f - f0) / periode + fase
        ob.rotation_euler = (base_r[0] + amp_rot[0] * math.sin(ph), base_r[1] + amp_rot[1] * math.sin(ph * 0.73 + 1), base_r[2] + amp_rot[2] * math.sin(ph * 0.5))
        ob.location = (base_l[0], base_l[1], base_l[2] + amp_z * math.sin(ph + 0.6))
        ob.keyframe_insert("rotation_euler", frame=f); ob.keyframe_insert("location", frame=f)
