"""Benda teater & zaman 1903 Short 008 (generik, bukan rekonstruksi Teater Iroquois yang persis; storyboard.md "Aturan khusus").

Penonton = koleksi instance ringan (bukan rig): duduk (pria topi bowler, wanita topi lebar berbulu, anak topi pet) & berdiri.
Depan penonton/kursi = −Y lokal (menghadap panggung bila diputar). Semua dari primitif kit.py.

kursi_src · penonton_src · isi_kursi (baris kursi + penonton instance) · tirai_lipit · lampu_sorot_busur · lampu_kristal ·
asap_plafon (asap merambat di bawah plafon) · topi_bowler/topi_lebar/topi_pet/mahkota (untuk rig) · jubah (rok panjang rig)
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as P

M = P.M
EMAS = lambda: M("emas_ukir", "#c89a3a", metal=0.8, rough=0.35)
BELUDRU = lambda: mat_textured("beludru_merah", "#8a1a22", "#6a1018", "cloth", 14, rough=0.85)


def kursi_src():
    c = bpy.data.collections.get("SRC_kursi")
    if c: return c
    c = P.sumber_koleksi("SRC_kursi")
    root = empty("src_kursi", (0, 0, 0)); bl = BELUDRU()
    G(box("src_kursi_duduk", (0.5, 0.48, 0.1), (0, 0, 0.45), bl, parent=root, bevel=0.04), 0.004)
    G(box("src_kursi_sandar", (0.5, 0.1, 0.55), (0, 0.24, 0.78), bl, rot=(-0.12, 0, 0), parent=root, bevel=0.04), 0.004)
    besi = M("besi_kursi", "#2a2420", metal=0.5, rough=0.45)
    for sx in (-1, 1):
        G(box("src_kursi_kaki", (0.05, 0.4, 0.42), (sx * 0.26, 0.05, 0.21), besi, parent=root, bevel=0.01), 0.003)
        box("src_kursi_lengan", (0.05, 0.35, 0.04), (sx * 0.26, 0.05, 0.62), M("kayu_lengan", "#4a2a18", rough=0.5), parent=root, bevel=0.01)
    P.pindah_ke(root, c)
    return c


WARNA_JAS = ("#2a2a30", "#3a3028", "#1e2430", "#4a3a2a", "#2e3a2e")
WARNA_GAUN = ("#6a2a3a", "#2a3a5a", "#5a4a2a", "#3a2a4a", "#7a5a4a", "#2a4a4a")
KULIT = ("#f0c8a8", "#e8bc98", "#d8a882", "#f2d0b4")


def penonton_src(jenis, k):
    """jenis: pria | wanita | anak | pria_b (berdiri) | wanita_b (berdiri). k = varian warna. Duduk: pinggul z 0,5."""
    nama = f"SRC_{jenis}{k}"
    c = bpy.data.collections.get(nama)
    if c: return c
    c = P.sumber_koleksi(nama); rr = random.Random(hash(nama) % 9973)
    root = empty("src_" + nama, (0, 0, 0))
    berdiri = jenis.endswith("_b"); dasar = jenis.replace("_b", "")
    s = 0.72 if dasar == "anak" else 1.0
    z0 = 0.0 if berdiri else 0.5
    kulit = M("kulit_p", KULIT[k % len(KULIT)], rough=0.55)
    baju = M("baju_p", (WARNA_GAUN if dasar == "wanita" else WARNA_JAS)[k % 5], rough=0.8)
    if berdiri:
        if dasar == "wanita":
            G(cyl("src_rok", 0.3 * s, 0.85 * s, (0, 0, 0.42 * s), baju, r2=0.2 * s, parent=root, seg=16), 0.006)
        else:
            for sx in (-1, 1): G(cyl("src_kaki", 0.075 * s, 0.85 * s, (sx * 0.1 * s, 0, 0.42 * s), M("celana_p", "#22222a"), parent=root, seg=10), 0.004)
        zt = 0.85 * s
    else:
        if dasar == "wanita":
            G(box("src_pangkuan", (0.4 * s, 0.4 * s, 0.14), (0, -0.14, z0 + 0.04), baju, parent=root, bevel=0.06), 0.004)
        else:
            G(box("src_pangkuan", (0.34 * s, 0.38 * s, 0.13), (0, -0.14, z0 + 0.04), M("celana_p", "#22222a"), parent=root, bevel=0.05), 0.004)
        zt = z0
    G(sphere("src_badan", 1.0, (0, 0.02, zt + 0.28 * s), baju, scale=(0.22 * s, 0.16 * s, 0.3 * s), seg=16, parent=root), 0.006)
    G(sphere("src_kepala", 0.13 * s, (0, 0.0, zt + 0.68 * s), kulit, seg=16, parent=root), 0.005)
    rambut = M("rambut_p", rr.choice(("#2a1a12", "#5a3a22", "#1a1410", "#8a6a3a")), rough=0.7)
    sphere("src_rambut", 0.135 * s, (0, 0.02, zt + 0.7 * s), rambut, scale=(1, 1, 0.9), seg=14, parent=root, cut=lambda v: v.z < -0.02)
    if dasar == "pria":
        m = M("topi_bowler", rr.choice(("#1a1a1a", "#3a2a1e", "#2a2a2a")), rough=0.6)
        G(sphere("src_bowler", 0.13 * s, (0, 0, zt + 0.8 * s), m, scale=(1, 1, 0.75), seg=16, parent=root, cut=lambda v: v.z < 0), 0.004)
        G(cyl("src_bowler_tepi", 0.18 * s, 0.015, (0, 0, zt + 0.79 * s), m, parent=root, seg=20), 0.004)
    elif dasar == "wanita":
        m = M("topi_wanita", rr.choice(("#4a2a3a", "#2a2a3a", "#6a5a3a", "#3a4a3a")), rough=0.7)
        G(cyl("src_topi_lebar", 0.3 * s, 0.03, (0, 0, zt + 0.8 * s), m, parent=root, seg=24), 0.004)
        G(cyl("src_topi_puncak", 0.14 * s, 0.1, (0, 0, zt + 0.86 * s), m, parent=root, seg=16), 0.004)
        bulu = M("bulu_topi", rr.choice(("#f2ead8", "#c84a4a", "#3a3a3a", "#d8b85a")), rough=0.9)
        G(sphere("src_bulu", 0.09, (0.12 * s, 0.05, zt + 0.95 * s), bulu, scale=(0.5, 1.6, 0.6), seg=12, parent=root), 0.003)
    else:
        m = M("topi_pet", rr.choice(("#3a3a4a", "#5a3a2a", "#2a4a3a")), rough=0.75)
        G(sphere("src_pet", 0.135 * s, (0, 0.01, zt + 0.74 * s), m, scale=(1.05, 1.05, 0.55), seg=14, parent=root, cut=lambda v: v.z < 0), 0.003)
        box("src_pet_lidah", (0.16 * s, 0.1 * s, 0.015), (0, -0.14 * s, zt + 0.73 * s), m, parent=root, bevel=0.01)
    P.pindah_ke(root, c)
    return c


def acak_penonton(rr, anak=0.25):
    u = rr.random()
    if u < anak: return penonton_src("anak", rr.randrange(5))
    return penonton_src("wanita" if rr.random() < 0.5 else "pria", rr.randrange(5))


def isi_kursi(nama, p0, n, jarak=0.56, rotz=math.pi, rr=None, isi=1.0, anak=0.25, parent=None):
    """Satu baris kursi mulai titik p0 sepanjang sumbu x lokal induk. rotz π → kursi & penonton menghadap +Y (panggung)."""
    rr = rr or random.Random(1)
    ks = kursi_src(); out = []
    for i in range(n):
        p = Vector(p0) + Vector((i * jarak, 0, 0))
        P.instance(f"{nama}_k{i}", ks, tuple(p), rotz=rotz, parent=parent)
        if rr.random() < isi:
            e = P.instance(f"{nama}_p{i}", acak_penonton(rr, anak), tuple(p + Vector((rr.uniform(-0.03, 0.03), 0, 0))), rotz=rotz + rr.uniform(-0.15, 0.15), parent=parent)
            out.append(e)
    return out


def tirai_lipit(nama, w, h, loc, m, lipit=0.18, r=0.11, rotz=0.0, parent=None, seed=1, latar=True):
    """Tirai berlipit: deret tabung tegak rapat (bidang x–z lokal)."""
    rr = random.Random(seed)
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    n = max(2, int(w / lipit))
    if latar:                                        # kain di belakang lipatan: tidak ada celah antar tabung
        box(nama + "_latar", (w, 0.02, h), (0, 0.04, h / 2), m, parent=root, bevel=0)
    for i in range(n):
        x = -w / 2 + (i + 0.5) * w / n
        G(cyl(f"{nama}_l{i}", r * rr.uniform(0.85, 1.1), h, (x, rr.uniform(-0.03, 0.03), h / 2), m, parent=root, seg=10, bevel=0), 0.008)
    return root


def lampu_sorot_busur(nama, loc, arah, parent=None):
    """Lampu sorot busur 1900-an: rumah silinder besi hitam + cerobong kecil + lensa, di atas sanggurdi. −Z lampu menghadap `arah`."""
    root = empty(nama, loc, parent)
    besi = M("besi_lampu", "#1e1c1a", metal=0.6, rough=0.4)
    G(cyl(nama + "_rumah", 0.22, 0.6, (0, 0, 0), besi, rot=(math.pi / 2, 0, 0), seg=20, parent=root), 0.006)
    G(cyl(nama + "_cerobong", 0.06, 0.2, (0, 0.1, 0.3), besi, seg=10, parent=root), 0.004)
    G(cyl(nama + "_topi_cerobong", 0.09, 0.03, (0, 0.1, 0.41), besi, seg=10, parent=root), 0.003)
    lensa = mat("lensa_" + nama, "#a8c8ff", emit="#9ec0ff", strength=6.0)
    cyl(nama + "_lensa", 0.19, 0.02, (0, -0.31, 0), lensa, rot=(math.pi / 2, 0, 0), seg=20, parent=root)
    for sx in (-1, 1): G(rod(nama + "_sanggurdi", (sx * 0.25, 0, 0), (sx * 0.25, 0, -0.35), 0.02, besi, parent=root), 0.003)
    G(box(nama + "_dudukan", (0.55, 0.12, 0.05), (0, 0, -0.36), besi, parent=root, bevel=0.01), 0.003)
    d = Vector(arah) - Vector(loc)
    root.rotation_mode = "QUATERNION"; root.rotation_quaternion = (-d).to_track_quat("Y", "Z")
    return {"root": root, "lensa": lensa}


def lampu_kristal(nama, loc, s=1.0, kuat=2.0):
    root = empty(nama, loc)
    kr = mat("kristal_" + nama, "#fff2d8", emit="#ffe6b0", strength=kuat)
    em = EMAS()
    G(cyl(nama + "_rantai", 0.03 * s, 2.0 * s, (0, 0, 1.0 * s), em, parent=root, seg=8), 0.003)
    for k, (r, z) in enumerate(((0.9, 0.0), (0.6, -0.35), (0.3, -0.65))):
        G(torus(nama + f"_cincin{k}", r * s, 0.03 * s, (0, 0, z * s), em, parent=root, seg=32), 0.004)
        n = int(10 * r) + 4
        for i in range(n):
            a = 2 * math.pi * i / n
            sphere(nama + "_bola", 0.07 * s, (math.cos(a) * r * s, math.sin(a) * r * s, (z - 0.12) * s), kr, seg=8, parent=root)
    sphere(nama + "_inti", 0.18 * s, (0, 0, -0.85 * s), kr, seg=12, parent=root)
    return root


def asap_plafon(nama, p0, p1, f0, f1, z=12.0, tiap=3, skala=1.0, seed=7, lebar=6.0):
    """Asap tebal merambat di bawah plafon dari p0 ke p1 (x,y) — gumpal baru tiap `tiap` frame, hidup ±2,5 dtk."""
    rr = random.Random(seed); obs = []
    ms = [mat(f"{nama}_m{i}", c, rough=1.0) for i, c in enumerate(("#2a2624", "#3e3834", "#55504a"))]
    ms.append(mat(f"{nama}_pijar", "#3a2418", emit="#ff6a10", strength=0.8))
    hidup_ = 60; a = Vector((p0[0], p0[1], z)); b = Vector((p1[0], p1[1], z))
    for k, fa in enumerate(range(f0 - hidup_ + tiap, f1, tiap)):
        if fa + hidup_ <= f0 + 2: continue
        dx = Vector((rr.uniform(-1, 1) * lebar, 0, rr.uniform(-0.8, 0.4)))
        r = rr.uniform(1.0, 1.8) * skala
        o = G(P._lumpy(sphere(f"{nama}{k}", r, tuple(a + dx), ms[k % len(ms)], seg=14), kuat=0.3 * skala, skala=0.6 * skala, seed=k + 31), 0.02 * skala)
        kunci(o, "location", [(fa, tuple(a + dx)), (fa + hidup_, tuple(b + dx + Vector((0, 0, rr.uniform(-0.6, 0.2)))))])
        kunci(o, "scale", [(fa, (0.5,) * 3), (fa + hidup_ * 0.5, (1.2,) * 3), (fa + hidup_, (1.6,) * 3)])
        tampak(o, 1, False); tampak(o, max(fa, f0), True); tampak(o, fa + hidup_, False)
        obs.append(o)
    return obs


# ---------------------------------------------------------------- busana 1903 untuk rig
def topi_bowler(Pk, warna="#1a1a1a"):
    hd = Pk["head"]; m = M("bowler_" + warna, warna, rough=0.6)
    G(sphere(Pk["name"] + "_bowler", 0.3, (0, 0, 0.3), m, scale=(1, 1, 0.8), parent=hd, seg=24, cut=lambda v: v.z < 0), 0.006)
    G(cyl(Pk["name"] + "_bowler_tepi", 0.42, 0.03, (0, 0, 0.3), m, parent=hd, seg=32), 0.006)


def mahkota(Pk, warna="#d8b040"):
    hd = Pk["head"]; m = M("mahkota", warna, metal=0.8, rough=0.3)
    G(cyl(Pk["name"] + "_mahkota", 0.28, 0.14, (0, 0, 0.36), m, parent=hd, seg=24), 0.004)
    for i in range(6):
        a = 2 * math.pi * i / 6
        G(sphere(Pk["name"] + "_mahkota_ujung", 0.04, (math.cos(a) * 0.27, math.sin(a) * 0.27, 0.46), m, scale=(1, 1, 1.6), parent=hd, seg=8), 0.002)


def jubah(Pk, warna="#5a2a6a", lis="#d8b040"):
    """Jubah/kostum dongeng: rok panjang lebar dari pinggang + kerah emas."""
    sp = Pk["spine"]; m = mat_textured("jubah_" + warna, warna, "#2a1a2a", "cloth", 10, rough=0.8)
    G(cyl(Pk["name"] + "_jubah", 0.3, 0.62, (0, 0, -0.3), m, r2=0.24, parent=sp, seg=20), 0.008)
    G(torus(Pk["name"] + "_kerah", 0.17, 0.035, (0, 0, 0.5), M("lis_emas", lis, metal=0.7, rough=0.35), parent=sp, seg=20), 0.003)


def lidah_api(nama, pusat, f0, f1, n=10, tinggi=1.6, lebar=(1.2, 0.4), seed=1, kuat=1.0, lampu_kuat=3000.0):
    """Api kartun berlidah: kerucut emisi kuning-jingga yang berdenyut & bergoyang + bara pipih di dasar + lampu berkedip.
    Lebih terbaca sebagai api daripada gumpal bulat (dipakai untuk hook 1a, momen paling dramatis)."""
    rr = random.Random(seed); p0 = Vector(pusat); obs = []
    ms = [mat(nama + "_kuning", "#000000", emit="#ffe070", strength=3.2 * kuat, rough=1.0, spec=0.0),
          mat(nama + "_jingga", "#000000", emit="#ff9a20", strength=2.6 * kuat, rough=1.0, spec=0.0),
          mat(nama + "_merah", "#000000", emit="#ff5a10", strength=2.0 * kuat, rough=1.0, spec=0.0)]
    for i in range(n):
        off = Vector((rr.uniform(-1, 1) * lebar[0], rr.uniform(-1, 1) * lebar[1], rr.uniform(-0.1, 0.2)))
        h = tinggi * rr.uniform(0.55, 1.15); r = h * rr.uniform(0.18, 0.28)
        m = ms[0] if i % 3 == 0 else (ms[1] if i % 3 == 1 else ms[2])
        root = empty(f"{nama}_akar{i}", tuple(p0 + off))
        o = cyl(f"{nama}{i}", r, h, (0, 0, h / 2), m, r2=0.0, rot=(math.pi, 0, 0), seg=10, bevel=0, smooth=True, parent=root)
        bs = sphere(f"{nama}_dasar{i}", r * 1.05, (0, 0, 0.0), m, seg=10, parent=root)
        ph = rr.uniform(0, 6.28); per = rr.uniform(6, 11)
        for f in range(f0, f1 + 1, 2):
            t = (f - f0) / per + ph
            sz = 0.75 + 0.35 * math.sin(t * 2.1) + 0.12 * math.sin(t * 5.3)
            root.scale = (1.0 + 0.12 * math.sin(t * 3.1), 1.0, sz); root.keyframe_insert("scale", frame=f)
            root.rotation_euler = (0.12 * math.sin(t * 1.7), 0.18 * math.sin(t * 2.3), 0); root.keyframe_insert("rotation_euler", frame=f)
        obs += [root, o, bs]
    L = lampu(nama + "_L", "POINT", 0.0, "#ff8a3a", tuple(p0 + Vector((0, -0.6, tinggi * 0.6))), ukuran=1.2)
    kunci(L.data, "energy", [(1, 0.0)] + ([(f0 - 1, 0.0)] if f0 > 2 else []) + [(f, lampu_kuat * rr.uniform(0.7, 1.0)) for f in range(max(f0, 2), f1 + 1, 2)] + [(f1 + 1, 0.0)])
    obs.append(L)
    return obs


def lapisan_asap(nama, z, y0, y1, f0, f1, x=(-10, 10), seed=9, tebal=0.9):
    """Lapisan asap gelap di bawah plafon yang maju dari y0 ke y1 (gumpal pipih lebar, bukan bola)."""
    rr = random.Random(seed); obs = []
    ms = [mat_alpha(f"{nama}_m{i}", c, 0.92, rough=1.0, spec=0.0) for i, c in enumerate(("#2a2420", "#3a332e", "#4a423a"))]
    pj = mat(f"{nama}_pijar", "#3a2418", emit="#ff6a20", strength=0.5)
    for k in range(46):
        xx = rr.uniform(*x); r = rr.uniform(1.4, 2.6)
        o = G(P._lumpy(sphere(f"{nama}{k}", r, (xx, y0, z), ms[k % 3] if k % 7 else pj, scale=(1.6, 1.2, tebal * 0.45), seg=16),
                      kuat=0.25, skala=0.8, seed=k + 3), 0.01)
        fa = f0 + rr.randint(-30, 10); jauh = rr.uniform(0.5, 1.0)
        kunci(o, "location", [(fa, (xx, y0 + rr.uniform(-1, 1), z + rr.uniform(-0.4, 0.3))),
                              (f1, (xx + rr.uniform(-1, 1), y0 + (y1 - y0) * jauh, z - rr.uniform(0.3, 1.0)))])
        obs.append(o)
    return obs


def mat_api(nama, path, kuat=1.0):
    """Bahan sprite api: emisi murni (tanpa BSDF, tidak ikut disinari) dicampur transparan lewat alpha — warna tetap pekat di AgX."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); tx = N.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path)
    em = N.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = kuat
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader")
    Lk.new(tx.outputs["Color"], em.inputs["Color"]); Lk.new(tx.outputs["Alpha"], mx.inputs["Fac"])
    Lk.new(tr.outputs[0], mx.inputs[1]); Lk.new(em.outputs[0], mx.inputs[2]); Lk.new(mx.outputs[0], out.inputs["Surface"])
    for a_, v in (("surface_render_method", "BLENDED"), ("use_transparent_shadow", True)):
        try: setattr(m, a_, v)
        except Exception: pass
    return m


def api_kartun(nama, pusat, f0, f1, n=6, tinggi=2.4, lebar=(1.4, 0.3), seed=1, lampu_kuat=6000.0, emit=2.2, putar=0.0):
    """Api kartun dari sprite berlapis (tekstur api0–3.png): tiap lidah = 4 bidang bergantian tiap 3 frame (berkedip) + skala bergoyang.
    Bidang menghadap −Y lokal (diputar `putar` rad di Z). Kembalikan semua objek akar (untuk tampak/sembunyi)."""
    rr = random.Random(seed); p0 = Vector(pusat); obs = []
    ms = [mat_api(f"api_sprite{k}", tekstur(f"api{k}.png"), emit) for k in range(4)]
    for i in range(n):
        off = Vector((rr.uniform(-1, 1) * lebar[0], rr.uniform(-1, 1) * lebar[1], rr.uniform(-0.15, 0.1)))
        h = tinggi * rr.uniform(0.6, 1.1); w = h * 0.6
        root = empty(f"{nama}_akar{i}", tuple(p0 + off)); root.rotation_euler = (0, 0, putar + rr.uniform(-0.15, 0.15))
        pl = []
        for k in range(4):
            b = bidang(f"{nama}_{i}_{k}", w, h, (0, -0.01 * k, h / 2), ms[(k + i) % 4], parent=root)
            b.visible_shadow = False; pl.append(b)
        off_f = rr.randrange(12)
        for k, b in enumerate(pl):
            b.hide_render = True; b.keyframe_insert("hide_render", frame=1)
            for f in range(f0, f1 + 1, 3):
                b.hide_render = (((f - f0) // 3 + off_f) % 4) != k; b.keyframe_insert("hide_render", frame=f)
            for fc in b.animation_data.action.fcurves:
                for kp in fc.keyframe_points: kp.interpolation = "CONSTANT"
        ph = rr.uniform(0, 6.28)
        for f in range(f0, f1 + 1, 2):
            t = (f - f0) / 7.0 + ph
            root.scale = (1.0 + 0.08 * math.sin(t * 2.3), 1.0, 0.85 + 0.2 * math.sin(t * 1.9) + 0.06 * math.sin(t * 5.1))
            root.keyframe_insert("scale", frame=f)
        obs.append(root)
    L = lampu(nama + "_L", "POINT", 0.0, "#ff8a3a", tuple(p0 + Vector((0, -0.8, tinggi * 0.5))), ukuran=1.2)
    kunci(L.data, "energy", [(1, 0.0)] + ([(f0 - 1, 0.0)] if f0 > 2 else []) + [(f, lampu_kuat * rr.uniform(0.7, 1.0)) for f in range(max(f0, 2), f1 + 1, 2)] + [(f1 + 1, 0.0)])
    obs.append(L)
    return obs


# ---------------------------------------------------------------- tokoh tetap Short 008 (generik, tidak meniru foto)
def prinzler(nama, loc, rz, T, mantel=False, seed=1903):
    """Carl Prinzler (generik): ±40 th, jas gelap, kumis, rambut tersisir. mantel=True: mantel wol panjang + topi bowler."""
    Q = T(nama, loc, rz, kulit="#f0c8a8", baju="#2a2a32", celana="#24242a", rambut="#3a2a1e", kumis="#3a2a1e", seed=seed)
    G(box(nama + "_kerah", (0.16, 0.05, 0.12), (0, -0.19, 0.5), M("kemeja_putih", "#f2efe6", rough=0.6), parent=Q["spine"], bevel=0.02), 0.003)
    G(box(nama + "_dasi", (0.05, 0.03, 0.16), (0, -0.215, 0.4), M("dasi", "#6a1a22", rough=0.6), parent=Q["spine"], bevel=0.01), 0.002)
    if mantel:
        sphere(nama + "_mantel", 1.0, (0, 0.01, 0.12), mat_textured("mantel_prinzler", "#3a3430", "#2e2a26", "cloth", 16, rough=0.9),
               scale=(0.29, 0.23, 0.44), seg=24, parent=Q["spine"])
        topi_bowler(Q, "#2a2420")
    return Q


def dupont(nama, loc, rz, T, seed=1908):
    """Henry DuPont (generik): ±35 th, kemeja + rompi, lengan digulung, kacamata bundar."""
    Q = T(nama, loc, rz, kulit="#e8bc98", baju="#e8e2d4", celana="#3a3428", rambut="#6a4a2a", seed=seed)
    sphere(nama + "_rompi", 1.0, (0, 0.012, 0.22), mat_textured("rompi_dupont", "#4a4a3a", "#3e3e30", "cloth", 14, rough=0.9),
           scale=(0.255, 0.2, 0.25), seg=24, parent=Q["spine"])
    km = M("kacamata", "#2a2420", metal=0.6, rough=0.3)
    for sx in (-1, 1):
        G(torus(nama + "_kacamata", 0.075, 0.008, (sx * 0.12, -0.33, 0.05), km, rot=(math.pi / 2, 0, 0), parent=Q["head"], seg=20), 0.001)
    return Q
