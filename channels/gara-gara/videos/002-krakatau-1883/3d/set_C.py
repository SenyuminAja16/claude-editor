"""Set C — Selat Sunda & Krakatau (laut terbuka). Satuan 1 = ±10 m (kartun, tinggi dilebihkan ±1,5×).

Pulau dibangun dari peta tinggi tiga puncak (Rakata selatan, Danan tengah, Perboewatan utara) dan dipotong jadi tiga bagian:
  utara (Danan + Perboewatan)  → lenyap saat ledakan 10.02 (16a)
  rakata_utara (separuh utara Rakata) → longsor ke laut di 20a
  rakata_selatan + tebing → bertahan sampai hari ini (36a–37a), bersama Sertung, Panjang, dan Anak Krakatau (lahir 1927).
Sumatra (Teluk Lampung) di +Y jauh, Jawa di +X jauh. Suasana (langit, matahari, laut) berganti per shot (umum.per_shot).
"""
import math, random, bmesh
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(lebar_pandang=1200, bloom_kuat=0.5, bloom_ambang=1.0)
R = random.Random(11)
OBJ = {}
SH = SET_SHOTS

# ---------------------------------------------------------------- suasana per shot
#            langit (bawah, tengah, atas, kuat)                 matahari (energi, warna, elevasi°, azimut°)   laut
SUASANA = {
    "3c":  (("#e9d9b8", "#9cc2de", "#5d8fc4", 1.0), (3.6, "#fff0d8", 48, 120), "#1d5a6e"),
    "3d":  (("#d9c3a0", "#93a9bf", "#5a7598", 1.0), (3.2, "#ffe6c8", 40, 120), "#1c5468"),
    "5a":  (("#efe2c2", "#a6cbe6", "#5b93cc", 1.1), (4.0, "#fff3e0", 58, 140), "#1f6276"),
    "8d":  (("#ff9a5a", "#b45a4a", "#3a2a40", 1.0), (2.4, "#ff9a5a", 6, 265), "#2a2a3a"),
    "13b": (("#b9aca2", "#7f8a96", "#4a5566", 0.8), (1.0, "#d8ccc0", 6, 80), "#2a3a44"),
    "13c": (("#b0a294", "#7a828c", "#454e5c", 0.8), (1.0, "#d8ccc0", 9, 80), "#2a3a44"),
    "16a": (("#c9b8a4", "#8e98a2", "#56606e", 0.9), (1.6, "#e8dccc", 25, 100), "#26414c"),
    "19e": (("#9a8068", "#6a5a50", "#3e3632", 0.95), (1.8, "#e0aa80", 20, 100), "#24363c"),
    "20a": (("#967c64", "#66564c", "#3a322e", 0.95), (1.8, "#e0aa80", 22, 100), "#24363c"),
    "32a": (("#6a625a", "#4a4642", "#2e2c2a", 0.85), (0.7, "#c0b0a0", 15, 100), "#1e2628"),
    "33a": (("#e6ddd0", "#b8bec4", "#8a96a4", 1.0), (2.2, "#f2e8da", 18, 90), "#3a5560"),
    "33b": (("#e9dfd0", "#bcc2c8", "#8e9aa8", 1.0), (2.2, "#f2e8da", 22, 90), "#3a5560"),
    "36a": (("#f2e6c8", "#9fcbe8", "#4f8fd0", 1.15), (4.4, "#fff3e0", 55, 135), "#1a6a80"),
    "36b": (("#3a4a6a", "#24304a", "#121a2e", 0.9), (1.1, "#a8bce8", 35, 220), "#14223a"),
    "37a": (("#4a3a4a", "#2e2e44", "#161a2c", 1.0), (1.5, "#a8bce8", 35, 220), "#18223a"),
}


def atur_suasana():
    L = Langit(*SUASANA["3c"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 3.5, "#fff0d8", (math.radians(42), 0, math.radians(120)), sudut=0.02); OBJ["sun"] = sun
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    return sun


# ---------------------------------------------------------------- pulau
def tinggi(x, y, era="1883"):
    """Peta tinggi pulau (satuan). era 1883 = tiga puncak; bentuk pantai dari elips berderau."""
    def kerucut(cx, cy, h, r, p=1.35):
        d = math.hypot(x - cx, y - cy) / r
        return h * max(0.0, 1 - d) ** p
    nz = (math.sin(x * 0.021 + 1.3) * math.cos(y * 0.017) + 0.6 * math.sin(x * 0.047 - y * 0.039) + 0.35 * math.sin(x * 0.11 + y * 0.09)) * 2.2
    e = (x / 235.0) ** 2 + ((y + 20) / 470.0) ** 2
    dasar = 9.0 * (1 - e) + nz * 0.6
    h = max(kerucut(25, -215, 125, 240, 1.25), kerucut(-5, 40, 72, 210), kerucut(-20, 270, 30, 170, 1.1), dasar)
    if h > 2: h += nz * min(1.0, h / 20)
    return h


def pulau_heightfield(nama, x0, x1, y0, y1, nx, ny, fh, potong=None):
    """Mesh peta tinggi; potong(cx, cy) → nama bagian untuk tiap muka (None = buang). Kembalikan {bagian: objek}."""
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
    H = [[fh(x, y) for x in xs] for y in ys]
    bagian = {}
    for j in range(ny):
        for i in range(nx):
            hs = (H[j][i], H[j][i + 1], H[j + 1][i + 1], H[j + 1][i])
            if max(hs) < -1.5: continue
            cx, cy = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2
            b = potong(cx, cy) if potong else "semua"
            if b is None: continue
            bagian.setdefault(b, []).append((i, j))
    out = {}
    for b, faces in bagian.items():
        bm = bmesh.new(); vmap = {}
        def v(i, j):
            if (i, j) not in vmap:
                vmap[(i, j)] = bm.verts.new((xs[i], ys[j], max(-6.0, H[j][i])))
            return vmap[(i, j)]
        for i, j in faces:
            bm.faces.new((v(i, j), v(i + 1, j), v(i + 1, j + 1), v(i, j + 1)))
        me = bpy.data.meshes.new(f"{nama}_{b}"); bm.to_mesh(me); bm.free()
        ob = link(bpy.data.objects.new(f"{nama}_{b}", me))
        for p in me.polygons: p.use_smooth = True
        out[b] = ob
    return out


def mat_pulau(nama="tanah_pulau"):
    """Pasir di tepi, hutan di lereng landai, batu di lereng curam/puncak (dari tinggi & kemiringan)."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.9
    geo = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Position"], sp.inputs[0])
    nsp = N.new("ShaderNodeSeparateXYZ"); L.new(geo.outputs["Normal"], nsp.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.08; L.new(geo.outputs["Position"], nz.inputs["Vector"])
    hutan = N.new("ShaderNodeMix"); hutan.data_type = "RGBA"; L.new(nz.outputs["Fac"], hutan.inputs["Factor"])
    hutan.inputs[6].default_value = (*lin("#3f7a34"), 1); hutan.inputs[7].default_value = (*lin("#6f9e48"), 1)
    batu_t = N.new("ShaderNodeMapRange"); L.new(nsp.outputs["Z"], batu_t.inputs["Value"])
    batu_t.inputs["From Min"].default_value = 0.55; batu_t.inputs["From Max"].default_value = 0.75
    batu_t.inputs["To Min"].default_value = 1.0; batu_t.inputs["To Max"].default_value = 0.0
    tinggi_ = N.new("ShaderNodeMapRange"); L.new(sp.outputs["Z"], tinggi_.inputs["Value"])
    tinggi_.inputs["From Min"].default_value = 95; tinggi_.inputs["From Max"].default_value = 125
    mx = N.new("ShaderNodeMath"); mx.operation = "MAXIMUM"; L.new(batu_t.outputs["Result"], mx.inputs[0]); L.new(tinggi_.outputs["Result"], mx.inputs[1])
    batu = N.new("ShaderNodeMix"); batu.data_type = "RGBA"; L.new(mx.outputs[0], batu.inputs["Factor"])
    L.new(hutan.outputs[2], batu.inputs[6]); batu.inputs[7].default_value = (*lin("#6e6358"), 1)
    pasir_t = N.new("ShaderNodeMapRange"); L.new(sp.outputs["Z"], pasir_t.inputs["Value"])
    pasir_t.inputs["From Min"].default_value = 1.0; pasir_t.inputs["From Max"].default_value = 3.5
    pasir_t.inputs["To Min"].default_value = 1.0; pasir_t.inputs["To Max"].default_value = 0.0
    pasir = N.new("ShaderNodeMix"); pasir.data_type = "RGBA"; L.new(pasir_t.outputs["Result"], pasir.inputs["Factor"])
    L.new(batu.outputs[2], pasir.inputs[6]); pasir.inputs[7].default_value = (*lin("#d8c59a"), 1)
    L.new(pasir.outputs[2], b.inputs["Base Color"])
    return m


def pohon_koleksi():
    """Tiga pohon kartun (mahkota bola) sebagai koleksi untuk sebaran partikel."""
    if "pohon" in bpy.data.collections: return bpy.data.collections["pohon"]
    col = bpy.data.collections.new("pohon"); scn.collection.children.link(col)
    BT = mat("batang_pohon", "#5a3b22", rough=0.9)
    for i, (c, s) in enumerate((("#3f7a34", 1.0), ("#5a8f3c", 0.85), ("#2f6a30", 1.15))):
        D = mat(f"daun_pohon{i}", c, rough=0.85)
        root = empty(f"pohon{i}", (0, 0, -9000))
        cyl(f"pohon{i}_batang", 0.25 * s, 2.0 * s, (0, 0, 1.0 * s), BT, parent=root, bevel=0)
        for k, (dx, dy, dz, r) in enumerate(((0, 0, 2.6, 1.5), (0.7, 0.3, 2.2, 1.0), (-0.6, -0.4, 2.3, 1.1), (0.1, -0.2, 3.4, 1.0))):
            sphere(f"pohon{i}_daun{k}", r * s, (dx * s, dy * s, dz * s), D, seg=10, parent=root)
        for o in [root] + list(root.children):
            for c_ in o.users_collection: c_.objects.unlink(o)
            col.objects.link(o)
        root.location = (0, 0, 0)
    col.hide_render = False
    return col


def sebar_pohon(ob, jumlah, ukuran=2.4, h_min=3.5, h_maks=105, curam=0.62, seed=1):
    """Pohon di lereng landai di antara h_min..h_maks (vertex group bobot)."""
    vg = ob.vertex_groups.new(name="hutan")
    for v in ob.data.vertices:
        z = v.co.z; n = v.normal.z
        w = 1.0 if (h_min < z < h_maks and n > curam) else 0.0
        if w: vg.add([v.index], w, "REPLACE")
    md = ob.modifiers.new("pohon", "PARTICLE_SYSTEM"); ps = md.particle_system
    st = ps.settings; st.type = "HAIR"; st.count = jumlah; st.use_advanced_hair = True
    st.render_type = "COLLECTION"; st.instance_collection = pohon_koleksi(); st.use_collection_pick_random = True
    st.particle_size = ukuran; st.size_random = 0.45; st.use_rotations = True; st.rotation_mode = "GLOB_Z"
    st.phase_factor_random = 2.0
    st.emit_from = "FACE"; st.use_emit_random = True; st.hair_length = 1.0
    ps.vertex_group_density = "hutan"; ps.seed = seed
    ob.show_instancer_for_render = True
    return ps


def tebing(nama, xs, y, fh, m, z_bawah=-8.0):
    """Dinding tebing vertikal di sepanjang garis y (muka menghadap +Y), puncak mengikuti peta tinggi."""
    bm = bmesh.new()
    top = [bm.verts.new((x, y, max(z_bawah + 1, fh(x, y)))) for x in xs]
    bot = [bm.verts.new((x, y, z_bawah)) for x in xs]
    for i in range(len(xs) - 1):
        bm.faces.new((bot[i], bot[i + 1], top[i + 1], top[i]))
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); me.materials.append(m)
    return ob


def mat_tebing():
    m = bpy.data.materials.new("tebing_kaldera"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.95
    tc = N.new("ShaderNodeTexCoord"); wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Z"
    wv.inputs["Scale"].default_value = 0.08; wv.inputs["Distortion"].default_value = 4.0; L.new(tc.outputs["Object"], wv.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); L.new(wv.outputs["Fac"], cr.inputs["Fac"])
    cr.color_ramp.elements[0].color = (*lin("#3e3a38"), 1); cr.color_ramp.elements[1].color = (*lin("#6a625a"), 1)
    L.new(cr.outputs["Color"], b.inputs["Base Color"])
    return m


def pulau_kecil(nama, cx, cy, rx, ry, h, rot=0.0, seed=3):
    r_ = random.Random(seed)
    def fh(x, y):
        xr = (x - cx) * math.cos(rot) + (y - cy) * math.sin(rot); yr = -(x - cx) * math.sin(rot) + (y - cy) * math.cos(rot)
        e = (xr / rx) ** 2 + (yr / ry) ** 2
        q = 1 - e
        return h * (q ** 0.8 if q > 0 else max(-0.4, q)) + 1.6 * math.sin(x * 0.05 + seed) * math.cos(y * 0.04) - (0 if e < 1 else 4)
    pad = max(rx, ry) * 1.25
    ob = pulau_heightfield(nama, cx - pad, cx + pad, cy - pad, cy + pad, 60, 60, fh)["semua"]
    ob.data.materials.append(mat_pulau())
    return ob


def anak_krakatau(nama, cx, cy):
    """Anak Krakatau (gunung abu-abu muda berkawah) + lereng barat daya yang bisa longsor (36b) + aliran lava (37a)."""
    root = empty(nama, (cx, cy, 0))
    ABU = mat_textured("abu_vulkan", "#6a625c", "#4a4440", "cloth", 0.15, rough=0.95)
    G(cyl(nama + "_kerucut", 70, 32, (0, 0, 12), ABU, r2=14, parent=root, seg=48, bevel=1.0), 1.0)
    G(cyl(nama + "_dasar", 95, 6, (0, 0, 1), mat("pasir_hitam", "#3a3532", rough=0.95), r2=80, parent=root, seg=48, bevel=1.0), 1.0)
    kawah = cyl(nama + "_kawah", 10, 1.0, (0, 0, 28.2), mat("kawah_ak", "#4a2a20", emit="#ff5a10", strength=0.0), parent=root, seg=24, bevel=0)
    lereng = empty(nama + "_lereng", (-30, -30, 0), root)
    G(sphere(nama + "_lereng_m", 1.0, (0, 0, 6), ABU, scale=(42, 30, 22), seg=24, parent=lereng, cut=lambda c: c.z < -0.2), 1.0)
    lereng.rotation_euler = (0, 0, math.radians(45))
    lava = []
    LAVA = mat("lava_pijar", "#ff7a2a", emit="#ff4a10", strength=25)
    for i, (dx, dy) in enumerate(((0.3, -1.0), (0.9, -0.5), (-0.7, -0.8))):
        pts = []
        for k in range(9):
            u = k / 8; r_ = 12 + u * 72
            pts.append((r_ * dx / math.hypot(dx, dy) + 6 * math.sin(u * 5 + i), r_ * dy / math.hypot(dx, dy) + 5 * math.cos(u * 4 + i),
                        28 - u * 27 + 1.0))
        cd = bpy.data.curves.new(f"{nama}_lava{i}", "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 2.2; cd.bevel_resolution = 2
        sp = cd.splines.new("POLY"); sp.points.add(len(pts) - 1)
        for k, p in enumerate(pts): sp.points[k].co = (*p, 1)
        cd.materials.append(LAVA); cd.bevel_factor_mapping_end = "SPLINE"
        ob = link(bpy.data.objects.new(f"{nama}_lava{i}", cd)); ob.parent = root; lava.append(ob)
    return {"root": root, "kawah": kawah, "lereng": lereng, "lava": lava}


# ---------------------------------------------------------------- efek
def cincin_gelombang(nama, pusat, m_warna="#f2f6f8"):
    """Torus pipih putih di permukaan laut, membesar (gelombang kejut / gelombang udara)."""
    m = mat(nama + "_m", m_warna, rough=0.4, emit=m_warna, strength=0.8)
    t = torus(nama, 1.0, 0.035, (pusat[0], pusat[1], 0.8), m, seg=96)
    t.scale = (1, 1, 0.25)
    return t


def cincin_lewat_kamera(ring, shot, cam_xy, sisa=None):
    """Sembunyikan cincin sebelum menyapu kamera (dulu: pita pipih abu-abu menutup setengah layar 2 frame, QA 3d/16a).
    Dipanggil SESUDAH cam(...) & tampak_shot: kunci hide_render=True mulai frame radius ≥ jarak kamera − sisa."""
    a, b, _ = RANGE[shot]
    d = (Vector(cam_xy[:2]) - Vector(tuple(ring.location)[:2])).length
    if sisa is None: sisa = 0.035 * d + 25.0                 # lebar tabung torus ikut membesar (0,035 × skala) + jarak aman
    fc = next(fc for fc in ring.animation_data.action.fcurves if fc.data_path == "scale" and fc.array_index == 0)
    f_h = next((f for f in range(a, b + 1) if fc.evaluate(f) >= d - sisa), None)
    if f_h is None: return
    ring.hide_render = True; ring.keyframe_insert("hide_render", frame=f_h)
    U._konstan(ring, "hide_render")


def kilatan(nama, loc, r, warna="#fff4d6"):
    m = mat(nama + "_m", warna, emit=warna, strength=60)
    s = sphere(nama, r, loc, m, seg=24)
    l = lampu(nama + "_cahaya", "POINT", 0.0, warna, loc, ukuran=r)
    return s, l


def percikan(nama, pusat, n=26, r=12, sebar=120, tinggi=160, f=1, lama=40, seed=5):
    rr = random.Random(seed); m = mat(nama + "_m", "#eef4f6", rough=0.5)
    out = []
    for i in range(n):
        a = rr.uniform(0, 6.283); d = rr.uniform(0.2, 1.0) * sebar; hz = rr.uniform(0.4, 1.0) * tinggi
        o = sphere(f"{nama}{i}", r * rr.uniform(0.6, 1.4), (pusat[0], pusat[1], 0), m, seg=12)
        fi = f + rr.randint(0, 6)
        kunci(o, "location", [(1, (pusat[0], pusat[1], -20)), (fi, (pusat[0], pusat[1], -2)),
                              (fi + lama // 2, (pusat[0] + d * math.cos(a) * 0.7, pusat[1] + d * math.sin(a) * 0.7, hz)),
                              (fi + lama, (pusat[0] + d * math.cos(a), pusat[1] + d * math.sin(a), 0))])
        kunci(o, "scale", [(1, (0.001,) * 3), (fi, (0.001,) * 3), (fi + 4, (1, 1, 1)), (fi + lama, (1.6, 1.6, 0.4))])
        out.append(o)
    return Gs(out, 1.2)


# ---------------------------------------------------------------- bangun
def bangun():
    atur_suasana()
    L = P.laut("laut", pusat=(300, 700), spasial=240, ulang=15, resolusi=9, warna="#1d5a6e", warna_jauh="#184a5a", tinggi=0.22, angin=11,
               pilin=0.9, z=0.0)
    OBJ["laut"] = L
    bs = L["mat"].node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    per_shot(bs, "default_value", {n: (*lin(v[2]), 1) for n, v in SUASANA.items()})
    bj = L["jauh"].data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Base Color"]
    per_shot(bj, "default_value", {n: (*lin(v[2]), 1) for n, v in SUASANA.items()})
    # cakrawala: Sumatra (utara, +Y) dan Jawa (timur, +X)
    P.bukit_cakrawala("sumatra", (0, 0), 3600, math.radians(55), math.radians(130), n=16, tinggi=(60, 150), lebar=(260, 420), warna="#33493a", seed=4)
    P.bukit_cakrawala("jawa", (0, 0), 3800, math.radians(-40), math.radians(35), n=14, tinggi=(50, 120), lebar=(260, 420), warna="#3a4d3e", seed=6)
    # pantai Sumatra dekat (33b): daratan rendah + bukit di y ≥ 2500
    PS = mat("pantai_sumatra", "#d8c59a", rough=0.95)
    box("sumatra_pantai", (9000, 600, 6), (0, 2800, 1), PS, bevel=0)
    HUT = mat_textured("hutan_jauh", "#3f6a34", "#2f5a2a", "cloth", 0.02, rough=0.9)
    for i in range(22):
        x = -3000 + i * 290 + R.uniform(-60, 60)
        sphere(f"sumatra_bukit{i}", 1.0, (x, 3100 + R.uniform(0, 300), 0), HUT, scale=(R.uniform(200, 320), 180, R.uniform(60, 140)), seg=20)
    bangun_pulau()
    bangun_efek()
    for fn in SHOT_FN:
        fn()


PULAU = {}
def bangun_pulau():
    def potong(cx, cy):
        if cy > -70: return "utara"
        if cy > -215: return "rakata_utara"
        return "rakata_selatan"
    bag = pulau_heightfield("krakatau", -330, 330, -560, 560, 150, 250, tinggi, potong)
    m = mat_pulau()
    for b, ob in bag.items():
        ob.data.materials.append(m)
        G(ob, 1.2)
    sebar_pohon(bag["utara"], 1400, seed=1); sebar_pohon(bag["rakata_utara"], 700, seed=2); sebar_pohon(bag["rakata_selatan"], 900, seed=3)
    tb = tebing("tebing_rakata", [-180 + 4 * i for i in range(91)], -215.0, tinggi, mat_tebing())
    G(tb, 1.2)
    PULAU.update(bag); PULAU["tebing"] = tb
    # Sertung (barat) & Panjang (timur laut): sudah ada 1883 dan masih ada
    PULAU["sertung"] = pulau_kecil("sertung", -420, 120, 70, 260, 30, rot=0.15, seed=3)
    PULAU["panjang"] = pulau_kecil("panjang", 380, 260, 55, 190, 26, rot=-0.5, seed=5)
    for k in ("sertung", "panjang"):
        G(PULAU[k], 1.2); sebar_pohon(PULAU[k], 500, seed=7)
    PULAU["anak"] = anak_krakatau("anak_krakatau", -30, 110)
    # kawah menyala (1883)
    kw = mat("kawah1883", "#ff6a1f", emit="#ff5a10", strength=0.0); OBJ["kawah_m"] = kw
    KAWAH = {}
    for n, (x, y, z, r) in (("perbuwatan", (-20, 270, 31, 14)), ("danan", (-5, 40, 72, 10)), ("rakata", (25, -215, 125, 9))):
        KAWAH[n] = cyl("kawah_" + n, r, 1.5, (x, y, z), kw, seg=24, bevel=0)
    lk = lampu("cahaya_kawah", "POINT", 0.0, "#ff6a20", (-10, 200, 80), ukuran=30); OBJ["cahaya_kawah"] = lk
    try: lk.data.volume_factor = 0.0
    except Exception: pass
    # tampil per era
    sebelum = [n for n in SH if RANGE[n][0] < RANGE["16a"][0]] + ["16a"]
    sesudah_rakata_runtuh = [n for n in SH if RANGE[n][0] > RANGE["20a"][0]]
    tampak_shot(bag["utara"], sebelum)
    tampak_shot(bag["rakata_utara"], [n for n in SH if RANGE[n][0] <= RANGE["20a"][0]])
    tampak_shot(tb, ["20a"] + sesudah_rakata_runtuh)
    tampak_shot(PULAU["anak"]["root"], ("36a", "36b", "37a"))
    # kawah ikut lenyap bersama pulaunya (kalau tidak, cakramnya melayang di shot sesudah 1883)
    tampak_shot(KAWAH["perbuwatan"], sebelum); tampak_shot(KAWAH["danan"], sebelum)
    tampak_shot(KAWAH["rakata"], [n for n in SH if RANGE[n][0] <= RANGE["20a"][0]])


def bangun_efek():
    pass


# ================================================================ shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


def mat_abu_pijar(nama, warna, pijar, kuat):
    """Abu yang disinari lava dari bawah: emisi hanya di sisi yang menghadap ke bawah (normal dunia z < 0), atas tetap abu kelabu."""
    m = mat(nama, warna, rough=1.0, emit=pijar, strength=0.0)
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]
    ge = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); L.new(ge.outputs["Normal"], sp.inputs[0])
    mr = N.new("ShaderNodeMapRange"); L.new(sp.outputs["Z"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = 0.25; mr.inputs["From Max"].default_value = -0.85
    mr.inputs["To Min"].default_value = 0.0; mr.inputs["To Max"].default_value = kuat
    mr.interpolation_type = "SMOOTHSTEP"
    L.new(mr.outputs["Result"], bs.inputs["Emission Strength"])
    return m


def kolom(nama, shots, pusat, tinggi_, r0, r1, n=24, payung=0, f_mulai=None, durasi=0, warna="#5a524c", bawah=None, seed=9, noise=(90, 10), kuat_pijar=6.0):
    m = mat(nama + "_m", warna, rough=1.0)
    mb = mat_abu_pijar(nama + "_mb", warna, bawah, kuat_pijar) if bawah else None
    k = P.kolom_abu(nama, pusat, tinggi_, r0, r1, n=n, payung=payung, m=m, m_bawah=mb, f_mulai=f_mulai, durasi=durasi, seed=seed, noise=noise, garis=2.0)
    for o in k: tampak_shot(o, shots)
    return k, m


@shot
def s_awal():
    """3c pulau tiga puncak, kepulan dari utara · 3d kolom abu menyembur + gelombang udara · 5a Mei, asap tipis + kapal layar."""
    a, b, _ = RANGE["3c"]
    kolom("abu3c", ("3c",), (-20, 270, 28), 260, 22, 70, n=16, warna="#7a706a", seed=3)
    cam("3c", (1250, -150, 9), (0, 20, 70), 24, keys_loc=[(1.0, (1210, -120, 9))], goyang=0.0015)
    a, b, _ = RANGE["3d"]
    k, m = kolom("abu3d", ("3d",), (-20, 270, 28), 820, 45, 190, n=30, payung=9, f_mulai=a - 2, durasi=int((b - a) * 0.7), warna="#5e5650",
                 bawah="#ff6a2a", seed=4)
    ring = cincin_gelombang("gel_udara3d", (-20, 270))
    kunci(ring, "scale", [(1, (1, 1, 0.25)), (a + 6, (1, 1, 0.25)), (b, (1300, 1300, 0.25))])
    tampak_shot(ring, ("3d",))
    cam("3d", (760, 180, 3.5), (-20, 270, 230), 18, keys_tgt=[(1.0, (-20, 270, 300))], goyang=0.002)
    cincin_lewat_kamera(ring, "3d", (760, 180))
    # 5a: Mei — asap tipis, kapal layar lewat di latar depan
    a, b, _ = RANGE["5a"]
    kolom("asap5a", ("5a",), (-20, 270, 28), 180, 12, 45, n=12, warna="#cfc8c0", seed=5, noise=(120, 8))
    kl = P.kapal_layar("kapal_layar5a", panjang=34, tiang=3, garis_tepi=0.05)
    r = kl["root"]; r.scale = (0.1 * 3.0,) * 3
    kunci(r, "location", [(1, (980, -520, 0.2)), (a, (980, -520, 0.2)), (b, (1060, -430, 0.2))])
    r.rotation_euler = (0, 0, math.radians(48))
    P.bergoyang(r, amp_rot=(0.03, 0.02, 0), amp_z=0.3, periode=90)
    tampak_shot(r, ("5a",))
    cam("5a", (1140, -760, 13), (300, 60, 50), 24, keys_loc=[(1.0, (1130, -735, 13))], goyang=0.0015)


@shot
def s_8d_13():
    """8d senja: kilat di kolom abu · 13b fajar kelabu dari Teluk Lampung, kilatan jauh · 13c kilatan kedua, kolom naik."""
    a, b, _ = RANGE["8d"]
    k, m = kolom("abu8d", ("8d",), (-20, 270, 28), 900, 50, 210, n=30, payung=10, warna="#4e4644", bawah="#ff7a2a", seed=6)
    N = m.node_tree.nodes["Principled BSDF"]
    N.inputs["Emission Color"].default_value = (*lin("#d8c8ff"), 1)
    fr = [a + 8, a + 30, a + 47, b - 12]
    keys = [(1, 0.0)]
    for f in fr: keys += [(f - 1, 0.0), (f, 4.0), (f + 2, 0.5), (f + 3, 2.5), (f + 6, 0.0)]
    kunci(N.inputs["Emission Strength"], "default_value", keys)
    pt, pm = P.petir("petir8d", (-60, 300, 700), (10, 250, 160), seg=9, acak=0.1, tebal=2.5, seed=3)
    P.kedip_petir(pt, fr[:2] + fr[3:])
    per_shot(OBJ["kawah_m"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value",
             lambda n: 30.0 if n in ("8d", "13b", "13c", "16a") else 0.0)
    per_shot(OBJ["cahaya_kawah"].data, "energy", lambda n: 4e6 if n == "8d" else 0.0)
    cam("8d", (1150, 380, 14), (-20, 260, 260), 24, keys_loc=[(1.0, (1120, 370, 14))], goyang=0.0015)
    # 13b/13c dari Teluk Lampung (jauh di utara)
    a, b, _ = RANGE["13b"]; a2, b2, _ = RANGE["13c"]
    f1 = K("13b", "ledakan") + 2
    s1, l1 = kilatan("kilat13b", (-20, 270, 40), 40, warna="#fff4d6")
    kunci(s1, "scale", [(1, (0.001,) * 3), (f1 - 1, (0.001,) * 3), (f1, (1, 1, 1)), (f1 + 3, (1.6,) * 3), (f1 + 7, (0.001,) * 3)])
    kunci(l1.data, "energy", [(1, 0.0), (f1 - 1, 0.0), (f1, 2e7), (f1 + 10, 0.0)])
    f2 = K("13c", "ledakan") + 2
    s2, l2 = kilatan("kilat13c", (-5, 60, 60), 70)
    kunci(s2, "scale", [(1, (0.001,) * 3), (f2 - 1, (0.001,) * 3), (f2, (1, 1, 1)), (f2 + 4, (1.8,) * 3), (f2 + 9, (0.001,) * 3)])
    kunci(l2.data, "energy", [(1, 0.0), (f2 - 1, 0.0), (f2, 4e7), (f2 + 14, 0.0)])
    kolom("abu13b", ("13b",), (-20, 270, 28), 400, 30, 90, n=16, warna="#5a524c", seed=7)
    kolom("abu13c", ("13c",), (-10, 150, 40), 700, 45, 170, n=26, payung=6, f_mulai=f2 + 2, durasi=int((b2 - f2) * 0.8), warna="#57504a", seed=8)
    cam("13b", (120, 2350, 22), (0, 0, 70), 28, goyang=0.0012)
    cam("13c", (60, 1750, 22), (0, 60, 120), 24, goyang=0.0012, keys_loc=[(1.0, (55, 1700, 22))])


@shot
def s_16a():
    """Layar memutih → pulau meledak, gelombang kejut melingkar di laut."""
    a, b, _ = RANGE["16a"]
    fl = a + 2
    vs = scn.view_settings; ev = vs.exposure
    kunci(vs, "exposure", [(1, ev), (a, 6.0), (fl + 6, 6.0), (fl + 16, ev)])
    per_shot(vs, "exposure", lambda n: None if n == "16a" else ev)
    k, m = kolom("abu16a", ("16a",), (-5, 60, 10), 1100, 90, 260, n=34, payung=10, f_mulai=fl + 6, durasi=int((b - fl) * 0.6), warna="#5a524c",
                 bawah="#ff8a3a", seed=12, noise=(60, 20))
    ring = cincin_gelombang("gel_kejut16a", (-5, 60))
    kunci(ring, "scale", [(1, (1, 1, 0.3)), (fl + 6, (1, 1, 0.3)), (b, (1600, 1600, 0.3))])
    tampak_shot(ring, ("16a",))
    s, l = kilatan("kilat16a", (-5, 60, 80), 90, warna="#fff8e8")
    kunci(s, "scale", [(1, (0.001,) * 3), (fl - 1, (0.001,) * 3), (fl, (1, 1, 1)), (fl + 5, (2.0,) * 3), (fl + 9, (0.001,) * 3)])
    kunci(l.data, "energy", [(1, 0.0), (fl - 1, 0.0), (fl, 8e7), (fl + 20, 0.0)])
    # bagian utara lenyap di balik layar putih
    ut = PULAU["utara"]
    for o in [ut] + list(ut.children_recursive):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=fl + 4)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=fl + 5)
        U._konstan(o, "hide_render")
    c, _, _ = cam("16a", (950, 920, 4), (0, 60, 160), 18, goyang=0.002)
    cincin_lewat_kamera(ring, "16a", (950, 920))
    getar(c, fl + 6, 0.03, 16)


@shot
def s_19e_20a():
    """19e pulau tinggal Rakata, kolom abu raksasa · 20a separuh Rakata longsor ke laut, percikan raksasa."""
    a, b, _ = RANGE["19e"]; a2, b2, _ = RANGE["20a"]
    kolom("abu19e", ("19e", "20a"), (-5, 80, 0), 1250, 120, 300, n=36, payung=12, warna="#4f4844", bawah="#ff7a2a", seed=14, noise=(70, 16), kuat_pijar=3.5)
    cam("19e", (980, -420, 10), (-40, -40, 260), 20, keys_loc=[(1.0, (960, -400, 10))], goyang=0.0015)
    ru = PULAU["rakata_utara"]
    f0 = a2 + int((b2 - a2) * 0.25)
    kunci(ru, "location", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 50, (0, 70, -140))])
    kunci(ru, "rotation_euler", [(1, (0, 0, 0)), (f0, (0, 0, 0)), (f0 + 50, (math.radians(22), 0, 0))])
    for fc in ru.animation_data.action.fcurves:
        for kk in fc.keyframe_points:
            if int(kk.co[0]) == f0: kk.interpolation = "QUAD"; kk.easing = "EASE_IN"
    sp = percikan("percikan20a", (10, -120), n=34, r=14, sebar=260, tinggi=230, f=f0 + 18, lama=50, seed=7)
    for o in sp: tampak_shot(o, ("20a",))
    cam("20a", (720, 260, 9), (20, -150, 70), 24, goyang=0.0018, keys_loc=[(1.0, (700, 240, 9))])



def tekstur_apung_gambar(N=512, sel=70, ubin=20.0, seed=33):
    """Batu apung 33b sebagai GAMBAR (numpy, tanpa render): Voronoi prosedural di EEVEE GPU kadang bernilai 0 di
    frame tertentu → seluruh lapisan jadi air licin (QA 33b, frame 27–30 & 37–39). Tile mulus N×N selebar `ubin` meter
    (koordinat Object), plus sampel kedua berskala lain untuk memecah pola ulang."""
    import numpy as np
    rng = np.random.default_rng(seed)
    pts = rng.random((sel, 2)); warna = rng.random(sel)
    yy, xx = np.mgrid[0:N, 0:N] / N
    d1 = np.full((N, N), 9.0); d2 = np.full((N, N), 9.0); idx = np.zeros((N, N), int)
    for i, (px, py) in enumerate(pts):
        dx = np.abs(xx - px); dx = np.minimum(dx, 1 - dx); dy = np.abs(yy - py); dy = np.minimum(dy, 1 - dy)
        d = np.sqrt(dx * dx + dy * dy)
        lebih = d < d1
        d2 = np.where(lebih, d1, np.minimum(d2, d)); idx = np.where(lebih, i, idx); d1 = np.where(lebih, d, d1)
    tepi = np.clip(((d2 - d1) - 0.004) / 0.012, 0, 1)                       # 0 di celah, 1 di tengah batu
    a_ = np.array(lin("#a89c86")); b_ = np.array(lin("#6e6656")); celah = np.array(lin("#3e3a32"))
    w = warna[idx][..., None]; kulit = a_ * (1 - w) + b_ * w
    rgb = celah * (1 - tepi[..., None]) + kulit * tepi[..., None]
    # colorspace diatur SEBELUM isi piksel (mengganti colorspace mengosongkan buffer gambar buatan)
    img = bpy.data.images.new("apung33b_tex", N, N, alpha=False, float_buffer=True)
    for cs in ("Linear Rec.709", "Linear"):
        try: img.colorspace_settings.name = cs; break
        except TypeError: pass
    img.pixels.foreach_set(np.concatenate([rgb, np.ones((N, N, 1))], axis=2).astype(np.float32).ravel()); img.update()
    tinggi = bpy.data.images.new("apung33b_tinggi", N, N, alpha=False, float_buffer=True)
    tinggi.colorspace_settings.name = "Non-Color"
    tinggi.pixels.foreach_set(np.concatenate([np.repeat(tepi[..., None], 3, 2), np.ones((N, N, 1))], axis=2).astype(np.float32).ravel())
    tinggi.update()
    m = bpy.data.materials.new("batu_apung_33b"); m.use_nodes = True
    N_ = m.node_tree.nodes; L = m.node_tree.links; bs = N_["Principled BSDF"]
    bs.inputs["Roughness"].default_value = 0.95
    uv = N_.new("ShaderNodeTexCoord")
    def sampel(gbr, skala, putar):
        mp = N_.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1 / skala, 1 / skala, 1); mp.inputs["Rotation"].default_value = (0, 0, putar)
        L.new(uv.outputs["Object"], mp.inputs["Vector"])
        t = N_.new("ShaderNodeTexImage"); t.image = gbr; t.interpolation = "Linear"; t.extension = "REPEAT"
        L.new(mp.outputs["Vector"], t.inputs["Vector"]); return t
    w1 = sampel(img, ubin, 0.0); w2 = sampel(img, ubin / 0.37, 0.7)
    mx = N_.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 0.35
    L.new(w1.outputs["Color"], mx.inputs[6]); L.new(w2.outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], bs.inputs["Base Color"])
    h = sampel(tinggi, ubin, 0.0)
    bp = N_.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6
    L.new(h.outputs["Color"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
    return m


@shot
def s_32_33():
    """32a selat gelap, satu lentera kapal jauh · 33a laut tertutup batu apung, kapal membelah · 33b timbunan batu apung dekat Sumatra."""
    a, b, _ = RANGE["32a"]
    kp = P.kapal_uap("kapal32a", muatan=False, lentera=False, garis_tepi=0.0)
    r = kp["root"]; r.scale = (0.18,) * 3; r.location = (400, 1100, 0.2); r.rotation_euler = (0, 0, math.radians(200))
    l = mat("lentera_jauh", "#ffcf87", emit="#ffb357", strength=120)
    sphere("lentera32a", 2.2, (0, 0, 6.0), l, seg=12, parent=r)
    lampu("lentera32a_cahaya", "POINT", 4000.0, "#ffb357", (0, 0, 6.0), ukuran=1.0, parent=r)
    tampak_shot(r, ("32a",))
    kolom("abu32a", ("32a",), (-5, 80, 0), 1200, 140, 320, n=24, payung=10, warna="#2e2a28", seed=15)
    cam("32a", (540, 1210, 6), (400, 1100, 3), 40, keys_loc=[(1.0, (523, 1197, 5.6))], goyang=0.001)   # v2: dorong pelan (9 dtk, bukan diam)
    # batu apung: lapisan berderau di atas air (tampak hanya 33a/33b)
    m = bpy.data.materials.new("batu_apung"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.95
    try: m.surface_render_method = "DITHERED"
    except Exception: pass
    tc = N.new("ShaderNodeTexCoord"); vr = N.new("ShaderNodeTexVoronoi"); vr.inputs["Scale"].default_value = 1.4
    vr.feature = "DISTANCE_TO_EDGE"; L.new(tc.outputs["Object"], vr.inputs["Vector"])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.01; L.new(tc.outputs["Object"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMapRange"); L.new(nz.outputs["Fac"], mr.inputs["Value"]); mr.inputs["From Min"].default_value = 0.30; mr.inputs["From Max"].default_value = 0.40
    mr2 = N.new("ShaderNodeMapRange"); L.new(vr.outputs["Distance"], mr2.inputs["Value"]); mr2.inputs["From Min"].default_value = 0.03; mr2.inputs["From Max"].default_value = 0.07
    ml = N.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; L.new(mr.outputs["Result"], ml.inputs[0]); L.new(mr2.outputs["Result"], ml.inputs[1])
    # lapisan PADAT (bukan alpha): transparansi DITHERED membuat seluruh lapisan berkedip hilang di beberapa frame (QA 33b);
    # celah antar-batu = warna air, bukan lubang tembus pandang
    nw = N.new("ShaderNodeTexNoise"); nw.inputs["Scale"].default_value = 0.35; L.new(tc.outputs["Object"], nw.inputs["Vector"])
    cr = N.new("ShaderNodeValToRGB"); L.new(nw.outputs["Fac"], cr.inputs["Fac"])
    cr.color_ramp.elements[0].color = (*lin("#a89c86"), 1); cr.color_ramp.elements[1].color = (*lin("#6e6656"), 1)
    cm = N.new("ShaderNodeMix"); cm.data_type = "RGBA"; L.new(ml.outputs[0], cm.inputs["Factor"])
    cm.inputs[6].default_value = (*lin("#2c5563"), 1); L.new(cr.outputs["Color"], cm.inputs[7])
    L.new(cm.outputs[2], bs.inputs["Base Color"])
    rm = N.new("ShaderNodeMapRange"); L.new(ml.outputs[0], rm.inputs["Value"]); rm.inputs["To Min"].default_value = 0.15; rm.inputs["To Max"].default_value = 0.95
    L.new(rm.outputs["Result"], bs.inputs["Roughness"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; L.new(vr.outputs["Distance"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], bs.inputs["Normal"])
    ap = box("lapisan_batu_apung", (5000, 5000, 0.4), (300, 900, 0.35), m, bevel=0)
    tampak_shot(ap, ("33a",))
    # 33b: lapisan raksasa yang membentang ke belakang kamera hilang utuh di frame tertentu (QA 33b: frame 27–30 & 37–39,
    # sama untuk kotak, grid, material prosedural maupun gambar) → di 33b diganti grid hanya di area terlihat, seluruhnya
    # DI DEPAN kamera (kamera y≈2180–2190, pantai y≈2470); laut berombak tetap disembunyikan.
    me = bpy.data.meshes.new("lapisan_batu_apung_33b"); bm = bmesh.new(); bm.loops.layers.uv.new("UVMap")
    bmesh.ops.create_grid(bm, x_segments=120, y_segments=32, size=1.0, calc_uvs=True)
    bmesh.ops.scale(bm, vec=(1500.0, 164.0, 1.0), verts=bm.verts); bm.to_mesh(me); bm.free()
    ap2 = bpy.data.objects.new("lapisan_batu_apung_33b", me); bpy.context.scene.collection.objects.link(ap2)
    ap2.location = (-120, 2356, 0.55); me.materials.append(tekstur_apung_gambar())
    tampak_shot(ap2, ("33b",))
    # Akar masalah 33b (QA, frame 27–30 & 37–39 tetap rusak walau lapisan diganti): laut jauh (kotak 60 km, 12 segitiga)
    # terpotong bidang dekat kamera → kedalamannya meleset >1 m di posisi kamera tertentu dan tergambar DI ATAS batu apung.
    # Di 33b seluruh bingkai = batu apung + pantai + bukit, jadi kedua bidang laut disembunyikan (shot lain tidak berubah).
    for lt in (OBJ["laut"]["laut"], OBJ["laut"]["jauh"]):
        fc = lt.animation_data.action.fcurves.find("hide_render") if lt.animation_data and lt.animation_data.action else None
        asal = {n: bool(fc.evaluate(RANGE[n][0])) if fc else lt.hide_render for n in SET_SHOTS}
        per_shot(lt, "hide_render", lambda n, asal=asal: True if n == "33b" else asal[n])
    # 33a: kapal uap pelan membelah batu apung
    a, b, _ = RANGE["33a"]
    kp2 = P.kapal_uap("kapal33a", muatan=True, lentera=False, garis_tepi=0.0)
    r2 = kp2["root"]; r2.scale = (0.18,) * 3; r2.rotation_euler = (0, 0, math.radians(-100))
    kunci(r2, "location", [(1, (120, 820, 0.15)), (a, (120, 820, 0.15)), (b, (112, 780, 0.15))])
    tampak_shot(r2, ("33a",))
    P.asap_cerobong("asap33a", kp2, a, b, tebal=1.0, warna="#4a4644")
    cam("33a", (138, 776, 3), (115, 797, 1.6), 35, keys_loc=[(1.0, (134, 764, 3))], keys_tgt=[(1.0, (112, 783, 1.6))], goyang=0.0012)
    # 33b: timbunan batu apung di pantai Sumatra
    TB = mat("timbunan_apung", "#bdb4a2", rough=0.95)
    tim = []
    for i in range(40):
        x = -600 + i * 32 + R.uniform(-10, 10); y = 2470 - R.uniform(0, 70)
        tim.append(sphere(f"timbunan{i}", 1.0, (x, y, 0.5), TB, scale=(R.uniform(18, 34), R.uniform(12, 24), R.uniform(2.5, 5)), seg=14))
    Gs(tim, 0.6)
    for o in tim: tampak_shot(o, ("33b",))
    cam("33b", (-180, 2180, 55), (-120, 2480, 0), 20, keys_loc=[(1.0, (-120, 2190, 52))], goyang=0.0012)


@shot
def s_36_37():
    """36a hari ini: perahu nelayan lewat, Anak Krakatau berasap · 36b Desember 2018 malam: lereng longsor, gelombang · 37a lava pijar."""
    a, b, _ = RANGE["36a"]
    AK = PULAU["anak"]
    kolom("asap36a", ("36a",), (-30, 110, 28), 160, 10, 32, n=12, warna="#d8d2ca", seed=21, noise=(140, 6))
    for i, (x, y, rz, c, p) in enumerate(((620, 380, 2.4, "#2f7fb8", "#e8c23a"), (560, 470, 2.2, "#c8402a", "#f2f2f2"), (690, 520, 2.6, "#3a9a5a", "#f2d23a"))):
        pr = P.perahu_nelayan(f"perahu{i}", warna=c, pita=p, panjang=8.0)
        pr.scale = (0.1 * 1.6,) * 3; pr.rotation_euler = (0, 0, rz)
        d = Vector((math.cos(rz), math.sin(rz), 0)) * 40
        kunci(pr, "location", [(1, (x, y, 0.15)), (a, (x, y, 0.15)), (b, (x + d.x, y + d.y, 0.15))])
        tampak_shot(pr, ("36a",))
    cam("36a", (820, 600, 9), (0, 80, 30), 24, keys_loc=[(1.0, (800, 580, 9))], goyang=0.0015)
    # 36b: malam, lereng barat daya longsor, gelombang menjalar
    a, b, _ = RANGE["36b"]
    lr = AK["lereng"]; f0 = a + 30
    kunci(lr, "location", [(1, (-30, -30, 0)), (f0, (-30, -30, 0)), (f0 + 40, (-70, -70, -26))])
    per_shot(lr, "hide_render", lambda n: n == "37a")
    ring = cincin_gelombang("gel36b", (-90, 30))
    kunci(ring, "scale", [(1, (1, 1, 0.3)), (f0 + 20, (1, 1, 0.3)), (b, (520, 520, 0.3))])
    tampak_shot(ring, ("36b",))
    kw = AK["kawah"].data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    per_shot(kw, "default_value", lambda n: 20.0 if n in ("36b", "37a") else 0.0)
    gl = lampu("cahaya_ak", "POINT", 0.0, "#ff6a20", (-30, 110, 60), ukuran=20)
    per_shot(gl.data, "energy", lambda n: 7e5 if n == "36b" else (2.5e6 if n == "37a" else 0.0))
    cam("36b", (720, 640, 14), (-40, 100, 20), 28, keys_loc=[(1.0, (644, 586, 14.6))], goyang=0.0012)   # v2: dorong pelan
    # 37a: lava pijar mengalir
    a, b, _ = RANGE["37a"]
    for i, lv in enumerate(AK["lava"]):
        kunci(lv.data, "bevel_factor_end", [(1, 0.0), (a, 0.15 + 0.1 * i), (b, 0.9)], interp="LINEAR")
        tampak_shot(lv, ("37a",))
    kolom("asap37a", ("37a",), (-30, 110, 28), 260, 14, 50, n=14, warna="#3a3030", bawah="#ff5a2a", seed=23)
    cam("37a", (-200, 640, 9), (-30, 100, 30), 24, keys_loc=[(1.0, (-180, 575, 11.5))], goyang=0.0015)   # v2: dorong lebih terasa
