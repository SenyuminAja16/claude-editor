"""Set G — dalam mesin jet, potongan (4b, 4c, 4d). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

4b  G-makro "abu gunung sebenarnya serpihan kaca": serpihan abu dekat sekali — kaca bening bersudut tajam berkilau, berguling pelan.
4c  "Mesin jet lebih panas dari titik leleh kaca": potongan mesin, ruang bakar menyala jingga-putih (kartu angka ditempel di komposisi).
4d  "abu itu meleleh, lalu menempel dan menyumbat": butir abu terisap → di ruang bakar jadi tetes kaca berpijar → menempel & mengeras
    di bilah turbin (kerak bertambah) → nyala api berkedip lalu padam, kipas melambat.
Mesin sepanjang sumbu X (depan/kipas di x −3,2, buang di x +3,2), dipotong: separuh dekat kamera (y < 0) dibuang. Latar biru gelap.
"""
import math, random
import bpy, bmesh
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK

SELESAI = dict(bloom_kuat=0.75, bloom_ambang=0.8, vinyet=0.45, hangat=-0.03, hidup=0.3)
SUMBU = (0, math.pi / 2, 0)        # silinder (default sumbu Z) → sumbu X


def kulit_setengah(nama, profil, m, m_tepi, seg=40):
    """Cangkang putar separuh (y ≥ 0) dari profil [(x, r), …]; tepi potongan diberi pita warna (gaya gambar potongan)."""
    me = bpy.data.meshes.new(nama); bm = bmesh.new(); rows = []
    for x, r in profil:
        rows.append([bm.verts.new((x, r * math.sin(math.pi * j / seg), r * math.cos(math.pi * j / seg))) for j in range(seg + 1)])
    for i in range(len(rows) - 1):
        for j in range(seg):
            bm.faces.new((rows[i][j], rows[i][j + 1], rows[i + 1][j + 1], rows[i + 1][j]))
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); ob.data.materials.append(m)
    sol = ob.modifiers.new("tebal", "SOLIDIFY"); sol.thickness = 0.04; sol.material_offset_rim = 1
    ob.data.materials.append(m_tepi)
    return ob


def tingkat(nama, x, r0, r1, n, m, chord=0.08, puntir=0.5, tebal=0.012):
    """Satu tingkat bilah (kompresor/turbin): cakram + n bilah radial berpuntir. Kembalikan empty (putar di sumbu X)."""
    e = empty(nama, (x, 0, 0))
    cyl(nama + "_cakram", r0, chord * 0.8, (0, 0, 0), m, rot=SUMBU, parent=e, seg=32)
    L = r1 - r0
    for k in range(n):
        a = 2 * math.pi * k / n
        b = empty(f"{nama}_p{k}", (0, 0, 0), e); b.rotation_euler = (a, 0, 0)
        box(f"{nama}_b{k}", (chord, tebal, L), (0, 0, r0 + L / 2), m, rot=(0, 0, puntir), parent=b, bevel=0.004)
    return e


def putar_x(e, f0, f1, rpm0, rpm1):
    """Putar empty di sumbu X: kecepatan rata-rata (rpm0 + rpm1)/2 dalam putaran 'tampak' (diperlambat supaya terbaca)."""
    ang0 = e.rotation_euler[0]
    ang1 = ang0 + 2 * math.pi * (rpm0 + rpm1) / 2 / 60 * (f1 - f0) / 30
    kunci(e, "rotation_euler", [(f0, (ang0, 0, 0)), (f1, (ang1, 0, 0))], interp="LINEAR")


def serpihan(nama, loc, r, m, seed):
    """Butir kaca bersudut: ikosfer kasar yang verteksnya digeser acak (tajam, tidak bulat)."""
    rr = random.Random(seed)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2 if r > 0.2 else 1, radius=r, location=loc)
    ob = bpy.context.active_object; ob.name = nama
    for v in ob.data.vertices:
        v.co *= rr.uniform(0.45, 1.35)
    ob.scale = (rr.uniform(0.6, 1.4), rr.uniform(0.4, 0.9), rr.uniform(0.8, 1.6))
    ob.data.materials.append(m)
    return ob


def bangun():
    rr = random.Random(51)
    Langit("#0e1a34", "#0a1228", "#04070f", 0.6)
    logam = mat("logam_mesin", "#a8b0ba", metal=0.85, rough=0.32)
    tepi = mat("tepi_potong", "#e0703a", rough=0.5)
    kipas_m = mat("kipas_m", "#c4ccd4", metal=0.9, rough=0.25)
    turbin_m = mat("turbin_m", "#b8925a", metal=0.85, rough=0.3)
    gelap = mat("poros_m", "#3a3e44", metal=0.7, rough=0.4)
    # ---------------- cangkang luar + inti, dipotong separuh
    kulit_setengah("nasel", [(-3.4, 1.5), (-3.2, 1.62), (-2.6, 1.66), (-1.0, 1.6), (1.0, 1.45), (2.6, 1.2), (3.3, 1.0)], logam, tepi)
    kulit_setengah("inti", [(-2.3, 0.72), (-1.2, 0.62), (-0.2, 0.68), (0.4, 0.82), (1.3, 0.82), (2.0, 0.7), (3.0, 0.5)], gelap, tepi)
    cyl("poros", 0.12, 6.0, (0, 0, 0), gelap, rot=SUMBU, seg=20)
    sphere("spinner", 0.42, (-3.05, 0, 0), mat("spinner_m", "#2a2e34", metal=0.6, rough=0.3), scale=(1.4, 1, 1), seg=32)
    # kipas besar
    kipas = tingkat("kipas", -2.85, 0.4, 1.55, 22, kipas_m, chord=0.32, puntir=0.7, tebal=0.02)
    komp = [tingkat(f"komp{k}", -2.1 + k * 0.22, 0.25, 0.66 - k * 0.025, 30, kipas_m, chord=0.08, puntir=0.55) for k in range(8)]
    turb = [tingkat(f"turb{k}", 1.45 + k * 0.32, 0.3, 0.72 + k * 0.03, 34, turbin_m, chord=0.12, puntir=-0.6, tebal=0.016) for k in range(3)]
    # ruang bakar (cincin) + nyala
    rb = kulit_setengah("ruang_bakar", [(-0.1, 0.5), (0.2, 0.62), (0.9, 0.62), (1.25, 0.52)], mat("dinding_rb", "#5a3a2a", metal=0.5, rough=0.5), tepi)
    api_m = [mat("api_rb_k", "#000000", emit="#fff4d0", strength=4.0), mat("api_rb_j", "#000000", emit="#ffc060", strength=3.0),
             mat("api_rb_m", "#000000", emit="#ff8a30", strength=2.0)]
    api = empty("api", (0, 0, 0)); obs_api = []
    for k in range(26):
        a = math.pi * rr.uniform(0.05, 0.95); x = rr.uniform(0.1, 1.1)
        o = PK._lumpy(sphere(f"api{k}", rr.uniform(0.05, 0.09), (x, 0.42 * math.sin(a), 0.42 * math.cos(a)), api_m[k % 3], scale=(3.2, 0.7, 0.7), seg=14, parent=api),
                      kuat=0.03, skala=0.05, seed=k)
        obs_api.append(o)
    L_api = lampu("api_L", "POINT", 600.0, "#ff8a30", (0.6, 0.2, 0.0), ukuran=0.4)
    # cahaya: kunci biru dingin dari depan-atas + pantulan
    L_ = lampu("kunci", "AREA", 600, "#cfe0ff", (-1.0, -4.0, 3.0), ukuran=3.0); arahkan(L_, (0, 0, 0))
    L_ = lampu("rim", "AREA", 300, "#6a8aff", (2.0, 3.0, 2.5), ukuran=3.0); arahkan(L_, (0, 0, 0))

    # ---------------- 4b: serpihan kaca makro (jauh dari mesin)
    if "4b" in SET_SHOTS:
        a, b, _ = RANGE["4b"]
        kaca = bpy.data.materials.new("kaca_abu"); kaca.use_nodes = True
        bb = kaca.node_tree.nodes["Principled BSDF"]; bb.inputs["Base Color"].default_value = (*lin("#e8f0f4"), 1)
        setin(bb, "Transmission Weight", 0.6); bb.inputs["Roughness"].default_value = 0.12; bb.inputs["IOR"].default_value = 1.5
        try: kaca.surface_render_method = "DITHERED"
        except Exception: pass
        sp = serpihan("serpihan", (0, 0, 40), 0.5, kaca, 7)
        kunci(sp, "rotation_euler", [(a, (0.3, 0.2, 0.0)), (b, (0.9, 0.6, 0.7))], interp="LINEAR")
        abu_m = mat("abu_kecil", "#9a9288", rough=0.5)
        for k in range(14):                                  # bokeh latar
            sphere(f"bokeh{k}", rr.uniform(0.05, 0.15), (rr.uniform(-3, 3), rr.uniform(6, 10), 40 + rr.uniform(-2.5, 2.5)),
                   mat("bokeh", "#000000", emit="#ffb870", strength=4.0), seg=12)
        for k in range(30):
            serpihan(f"serp_jauh{k}", (rr.uniform(-2, 2), rr.uniform(1, 5), 40 + rr.uniform(-1.5, 1.5)), rr.uniform(0.04, 0.12), abu_m if k % 3 else kaca, k + 20)
        L_ = lampu("sorot_makro", "SPOT", 2500, "#ffffff", (-2.0, -1.5, 41.2), ukuran=0.05); arahkan(L_, (0, 0, 40)); L_.data.spot_size = 0.5
        L_ = lampu("sorot_makro2", "AREA", 400, "#7aa8ff", (2.0, 1.0, 40.5), ukuran=1.0); arahkan(L_, (0, 0, 40))

    # ---------------- 4d: abu terisap → meleleh → menempel di turbin → api padam
    if "4d" in SET_SHOTS:
        a, b, _ = RANGE["4d"]
        f_leleh = K("4d", "meleleh"); f_tempel = K("4d", "menempel"); f_sumbat = K("4d", "menyumbat")
        abu_m = mat("butir_abu", "#c8c0b0", emit="#8a8070", strength=0.6, rough=0.4)
        tetes_m = mat("tetes_kaca", "#ffb060", emit="#ff8a20", strength=6.0, rough=0.1)
        keras_m = mat("kerak_kaca", "#8a8478", metal=0.0, rough=0.15)
        for k in range(110):
            ang = math.pi * rr.uniform(0.15, 0.85); r = rr.uniform(0.3, 0.55)
            p = lambda x: (x, r * math.sin(ang), r * math.cos(ang))
            fs = a + rr.randint(0, max(1, f_leleh - a))                     # mulai di depan kompresor
            fm = fs + rr.randint(14, 22)                                      # tiba di ruang bakar
            g = serpihan(f"butir{k}", p(-2.6), rr.uniform(0.035, 0.06), abu_m, 100 + k)
            kunci(g, "location", [(fs, p(-2.6)), (fm, p(0.3))], interp="LINEAR")
            tampak(g, 1, False); tampak(g, fs, True); tampak(g, fm, False)
            t = sphere(f"tetes{k}", rr.uniform(0.025, 0.04), p(0.3), tetes_m, seg=10)
            ft = fm + rr.randint(8, 14)
            rt = rr.uniform(0.35, 0.68)
            kunci(t, "location", [(fm, p(0.3)), (ft, (1.42, rt * math.sin(ang), rt * math.cos(ang)))], interp="LINEAR")
            tampak(t, 1, False); tampak(t, fm, True); tampak(t, ft + 1, False)
        # kerak kaca di bilah turbin tingkat pertama: tumbuh dari f_tempel, berpijar lalu mendingin kelabu
        kerak = empty("kerak", (1.42, 0, 0))
        for k in range(110):
            ang = math.pi * rr.uniform(0.05, 0.95); r = rr.uniform(0.32, 0.72)
            o = serpihan(f"kerak{k}", (-0.08, r * math.sin(ang), r * math.cos(ang)), rr.uniform(0.05, 0.09), tetes_m if k % 2 else keras_m, 300 + k)
            o.parent = kerak
            f_ = f_tempel + rr.randint(-10, 30)
            s0 = tuple(o.scale)
            kunci(o, "scale", [(f_, (0.001,) * 3), (f_ + 12, s0)])
        tetes_in = tetes_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        kunci(tetes_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", [(a, 6.0), (f_sumbat, 6.0), (b, 1.0)])
        # api berkedip mulai "menempel", padam tepat di "menyumbat"
        fk = f_tempel; fp = min(b - 2, f_sumbat + 14)
        keys = [(a, 600.0), (fk, 600.0)]
        for n_, f in enumerate(range(fk + 3, fp - 2, 3)):
            u = (f - fk) / max(1, fp - fk)
            keys.append((f, 600.0 * (1 - u) * (0.35 if n_ % 2 else 1.0)))
        keys.append((fp, 0.0))
        kunci(L_api.data, "energy", keys)
        for m in api_m:
            inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]; v = inp.default_value
            kunci(inp, "default_value", [(f, v * e / 600.0) for f, e in keys])
        putar_x(kipas, a, b, 30, 12)
        for e in komp + turb: putar_x(e, a, b, 40, 10)
    else:
        for e in [kipas] + komp + turb: putar_x(e, 1, END, 30, 30)

    # ---------------- kamera
    cam("4b", (0.0, -4.6, 40.1), (0, 0, 40), 85, keys_loc=[(1.0, (0.3, -4.2, 40.15))], dof=None, goyang=0.001)
    cam("4c", (0.4, -3.6, 0.8), (0.6, 0, 0.1), 35, keys_loc=[(1.0, (0.55, -2.6, 0.6))], dof=None, goyang=0.0015)
    cam("4d", (-1.4, -2.4, 0.7), (-0.8, 0.2, 0.2), 40, keys_loc=[(0.45, (0.3, -2.3, 0.6)), (1.0, (0.9, -1.5, 0.7))], keys_tgt=[(0.45, (0.6, 0.2, 0.2)), (1.0, (1.45, 0.3, 0.35))], dof=None, goyang=0.0015)
