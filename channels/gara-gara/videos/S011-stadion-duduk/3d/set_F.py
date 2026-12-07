"""Set F — diorama tribun Leppings Lane di meja studio (3g, 4d, 4e dari atas; 5c, 5d potongan samping).
Skala atas ±1:100 (kedalaman teras dibesarkan ×2 agar terbaca): kandang 1–7, terowongan di tengah belakang, gerbang C & loket
di belakang kiri. Orang kecil = instans figur. Potongan samping (x = 2): kiri teras berdiri, kanan barisan kursi."""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=0.9, vinyet=0.45, hangat=0.1, hidup=0.25)
BAJU = ["#c8202a", "#c8202a", "#e8e6e0", "#3a5a8a", "#5a5e66", "#20242c"]
PAGAR = [-0.36, -0.25, -0.12, -0.035, 0.035, 0.12, 0.25, 0.36]     # batas kandang 1..7 (x, m)
D0, D1 = 0.0, 0.26                                                # depan, belakang teras (y)


def figur_kecil(nama, titik, s=0.011, amp=0.0):
    return SD.sebar(nama, SD.sumber_orang("SRC_berdiri", "berdiri"), titik, amp=amp)


def isi_kandang(nama, i, n, seed, rapat=0.012):
    """n figur acak di kandang ke-i (1..7)."""
    rr = random.Random(seed); x0, x1 = PAGAR[i - 1] + 0.006, PAGAR[i] - 0.006
    pts = []
    for _ in range(n):
        x, y = rr.uniform(x0, x1), rr.uniform(D0 + 0.01, D1 - 0.01)
        pts.append((x, y, 0.004 + y * 0.12, rr.uniform(-0.3, 0.3), rr.choice(BAJU), "#e9cdb4", rr.uniform(0, 6), 0.011))
    return figur_kecil(nama, pts)


def bangun():
    rr = random.Random(33)
    Langit("#1c1816", "#141210", "#0c0b0a", 0.2)
    meja = mat_textured("meja_studio", "#6e4c30", "#3e2a1a", "wood", 2.5, rough=0.5)
    box("meja_f", (4.0, 1.6, 0.06), (0.8, 0.1, -0.03), meja, bevel=0.01)
    # ---------------- model atas
    box("alas_model", (0.95, 0.75, 0.01), (0, 0.12, 0.005), mat("alas_model", "#d9d2c2", rough=0.8), bevel=0.003)
    box("rumput_model", (0.95, 0.18, 0.004), (0, -0.1, 0.012), mat("rumput_model", "#5f8f4a", rough=0.8), bevel=0)
    gw = mat("putih_model", "#f4f4ee")
    box("garis_gawang_m", (0.07, 0.002, 0.002), (0, -0.065, 0.015), gw, bevel=0)
    beton = mat("beton_model", "#b9b4aa", rough=0.8)
    teras = box("teras_model", (0.74, D1 - D0, 0.03), (0, (D0 + D1) / 2, 0.012), beton, rot=(math.radians(7), 0, 0), bevel=0.002)
    G(teras, 0.0015)
    for r in range(1, 14):                                       # garis undak
        y = D0 + r * (D1 - D0) / 14
        box(f"undak_m{r}", (0.74, 0.0015, 0.0015), (0, y, 0.028 + y * 0.12), mat("garis_undak", "#8e8a80"), bevel=0)
    pm = mat("pagar_model", "#3d5a6e", metal=0.5, rough=0.4)
    for k, x in enumerate(PAGAR):
        box(f"pagar_r{k}", (0.003, D1 - D0, 0.02), (x, (D0 + D1) / 2, 0.04 + (D0 + D1) / 2 * 0.12), pm, bevel=0)
    box("pagar_depan_m", (0.74, 0.003, 0.03), (0, D0 - 0.002, 0.03), pm, bevel=0)
    # dinding belakang + terowongan + halaman + loket + gerbang C
    for sx in (-1, 1):
        box(f"dinding_b_m{sx}", (0.35, 0.012, 0.06), (sx * 0.195, D1 + 0.006, 0.06), beton, bevel=0)
    gelap = mat("tw_model", "#1a1814", rough=1)
    for sx in (-1, 1): box(f"tw_dinding_m{sx}", (0.006, 0.18, 0.04), (sx * 0.02, D1 + 0.09, 0.05), beton, bevel=0)
    box("tw_atap_m", (0.046, 0.18, 0.004), (0, D1 + 0.09, 0.072), mat("tw_atap_m", "#a8a49a", rough=0.8), bevel=0)
    box("tw_lantai_m", (0.034, 0.18, 0.002), (0, D1 + 0.09, 0.031), gelap, bevel=0)
    box("halaman_m", (0.9, 0.12, 0.004), (0, D1 + 0.24, 0.012), mat("halaman_m", "#c9c2b2", rough=0.8), bevel=0)
    bata = mat("bata_model", "#9a5038", rough=0.8)
    box("dinding_luar_m", (0.9, 0.012, 0.05), (0, D1 + 0.31, 0.035), bata, bevel=0)
    for k in range(9):
        box(f"loket_m{k}", (0.012, 0.02, 0.05), (-0.42 + k * 0.022, D1 + 0.31, 0.04), mat("loket_m", "#6a4a2e"), bevel=0)
    gerbangC = box("gerbangC_m", (0.05, 0.004, 0.04), (-0.16, D1 + 0.31, 0.03), mat("gerbang_m", "#3a4a52", metal=0.5), bevel=0)
    # kandang samping longgar, kandang tengah (3 & 4) penuh — 4d: bertambah terus sampai meluber
    for i in (1, 2, 5, 6, 7): isi_kandang(f"kandang{i}", i, 22 + 6 * (i in (2, 5)), seed=i)
    tengah = [isi_kandang("kandang3_dasar", 3, 140, 103), isi_kandang("kandang4_dasar", 4, 140, 104)]
    if "4d" in SET_SHOTS:
        a, b, _ = RANGE["4d"]
        for j in range(6):
            for i in (3, 4):
                o = isi_kandang(f"kandang{i}_tambah{j}", i, 45, 200 + j * 10 + i)
                tampak(o, 1, False); tampak(o, a + 8 + j * int((b - a - 20) / 6), True)
    # sorot merah pada kandang 3 & 4 (3g, 4d) — naik pelan
    merah = bpy.data.materials.new("sorot_merah"); merah.use_nodes = True
    N = merah.node_tree.nodes; em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*lin("#ff2a2a"), 1)
    tr = N.new("ShaderNodeBsdfTransparent"); mx = N.new("ShaderNodeMixShader"); mx.inputs[0].default_value = 0.22
    merah.node_tree.links.new(tr.outputs[0], mx.inputs[1]); merah.node_tree.links.new(em.outputs[0], mx.inputs[2])
    merah.node_tree.links.new(mx.outputs[0], N["Material Output"].inputs["Surface"])
    try: merah.surface_render_method = "BLENDED"
    except Exception: merah.blend_method = "BLEND"
    sm = box("sorot_kandang", (PAGAR[4] - PAGAR[2] - 0.004, D1 - D0 - 0.01, 0.035), (0, (D0 + D1) / 2, 0.035 + 0.016), merah,
             rot=(math.radians(7), 0, 0), bevel=0)
    em.inputs["Strength"].default_value = 0.0; em.inputs["Strength"].keyframe_insert("default_value", frame=1)
    for n in ("3g", "4d"):
        if n in SET_SHOTS:
            f = K("3g", "sudah penuh") if n == "3g" else RANGE[n][0]
            em.inputs["Strength"].default_value = 0.0; em.inputs["Strength"].keyframe_insert("default_value", frame=f - 8)
            em.inputs["Strength"].default_value = 1.6; em.inputs["Strength"].keyframe_insert("default_value", frame=f + 10)
    # panah jalur gerbang C → terowongan → kandang tengah (3g), digambar bertahap
    cv = bpy.data.curves.new("panah", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.004; cv.bevel_resolution = 2
    sp = cv.splines.new("BEZIER")
    jalur = [(-0.16, D1 + 0.36, 0.09), (-0.08, D1 + 0.24, 0.09), (0.0, D1 + 0.22, 0.09), (0.0, D1 + 0.02, 0.09), (0.0, 0.1, 0.09)]
    sp.bezier_points.add(len(jalur) - 1)
    for p, c in zip(sp.bezier_points, jalur):
        p.co = c; p.handle_left_type = p.handle_right_type = "AUTO"
    panah = link(bpy.data.objects.new("panah", cv)); panah.data.materials.append(mat("panah_kuning", "#ffd23a", emit="#ffd23a", strength=3.0))
    kep = cyl("ujung_panah", 0.012, 0.025, (0.0, 0.09, 0.09), mat("panah_kuning", "#ffd23a"), rot=(math.pi / 2, 0, 0), r2=0.0, bevel=0)
    cv.bevel_factor_end = 0.0; cv.keyframe_insert("bevel_factor_end", frame=1)
    tampak(kep, 1, False)
    if "3g" in SET_SHOTS:
        a, b, _ = RANGE["3g"]
        cv.bevel_factor_end = 0.0; cv.keyframe_insert("bevel_factor_end", frame=a + 4)
        cv.bevel_factor_end = 1.0; cv.keyframe_insert("bevel_factor_end", frame=K("3g", "dua kandang"))
        tampak(kep, K("3g", "dua kandang"), True)
    tampak_shot(panah, ["3g"]); tampak_shot(kep, ["3g"])
    # 4e: palang kecil di mulut terowongan tetap terbuka + garis putus-putus "seharusnya ditutup" berdenyut pelan
    pal = empty("palang_tw", (0.024, D1 + 0.17, 0.05))
    box("palang_m", (0.05, 0.003, 0.004), (-0.025, 0, 0), mat("palang_merah_putih", "#d43a2a", rough=0.4), parent=pal, bevel=0)
    pal.rotation_euler.z = math.radians(80)
    gm = mat("garis_putus", "#ffffff", emit="#ff4a3a", strength=0.0)
    for k in range(6):
        box(f"putus{k}", (0.005, 0.002, 0.003), (-0.017 + k * 0.007, D1 + 0.17, 0.076), gm, bevel=0)
    st = gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    st.default_value = 0.0; st.keyframe_insert("default_value", frame=1)
    if "4e" in SET_SHOTS:
        a, b, _ = RANGE["4e"]
        for j, f in enumerate(range(a + 6, b, 24)):
            st.default_value = 4.0; st.keyframe_insert("default_value", frame=f)
            st.default_value = 0.6; st.keyframe_insert("default_value", frame=f + 12)
    # ---------------- potongan samping (x = 2.0), dilihat dari −Y: pagar depan di tengah, kiri teras berdiri naik ke −X,
    # kanan barisan kursi naik ke +X (bercermin). Dorongan merambat dari belakang (luar) ke depan (tengah).
    X = 2.0
    kiri, kanan, kotak = [], [], []
    for sisi, arah in (("kiri", -1), ("kanan", 1)):
        for r in range(7):
            x = X + arah * (0.05 + r * 0.07 + 0.035)
            box(f"undak_{sisi}{r}", (0.07, 0.24, 0.03 + r * 0.03), (x, 0.0, (0.03 + r * 0.03) / 2), beton, bevel=0.002)
        box(f"pagar_{sisi}", (0.006, 0.24, 0.11), (X + arah * 0.045, 0.0, 0.055), pm, bevel=0)
    for r in range(7):
        for c in range(3):
            y = -0.07 + c * 0.07
            z = 0.03 + r * 0.03
            o, _ = PK.figur(f"fk{r}_{c}", (X - (0.05 + r * 0.07 + 0.035) + rr.uniform(-0.006, 0.006), y, z), s=0.75)
            kiri.append((r, o))
            cx = X + 0.05 + r * 0.07 + 0.035
            km = mat("kursi_model", "#c41a24", rough=0.4)
            G(box(f"kursi_m{r}_{c}", (0.035, 0.045, 0.012), (cx, y, z + 0.012), km, bevel=0.003), 0.001)
            G(box(f"sand_m{r}_{c}", (0.006, 0.045, 0.035), (cx + 0.02, y, z + 0.032), km, bevel=0.002), 0.001)
            o, _ = PK.figur(f"fd{r}_{c}", (cx - 0.003, y, z + 0.008), s=0.62)
            kanan.append((r, o))
            if c == 0:
                kb = box(f"kotak{r}", (0.066, 0.21, 0.12), (cx, 0.0, z + 0.06), mat("garis_kotak", "#ffffff", emit="#9ad8ff", strength=2.5),
                         bevel=0)
                wf = kb.modifiers.new("w", "WIREFRAME"); wf.thickness = 0.0012
                kotak.append((r, kb))
    if "5c" in SET_SHOTS:
        a, b, _ = RANGE["5c"]
        for i, (r, kb) in enumerate(kotak):
            tampak(kb, 1, False); tampak(kb, a + 8 + i * 6, True)
    else:
        for r, kb in kotak: tampak(kb, 1, False)
    if "5d" in SET_SHOTS:
        a, b, _ = RANGE["5d"]
        for r, kb in kotak: tampak(kb, a, True)
        for r, o in kiri:                                       # gelombang: baris 6 (belakang) → baris 0 (pagar)
            f = a + 8 + (6 - r) * 7
            PK.gerak(o, [(f, (0, 0, 0)), (f + 6, (0, math.radians(26), 0)), (f + 22, (0, math.radians(16), 0))], path="rotation_euler")
        for r, o in kanan:                                      # berhenti di baris belakang
            if r == 6:
                f = a + 8
                PK.gerak(o, [(f, (0, 0, 0)), (f + 6, (0, math.radians(-22), 0)), (f + 18, (0, 0, 0))], path="rotation_euler")
    # lampu meja
    L_ = lampu("lampu_meja_f", "SPOT", 160, "#ffd9a0", (-0.3, -0.5, 1.0)); arahkan(L_, (0, 0.1, 0)); L_.data.spot_size = math.radians(55)
    L_.data.spot_blend = 0.7
    L2 = lampu("lampu_meja_f2", "SPOT", 160, "#ffd9a0", (X - 0.2, -0.8, 0.8)); arahkan(L2, (X, 0.0, 0.1)); L2.data.spot_size = math.radians(60)
    lampu("isi_f", "AREA", 40, "#c9d8ff", (0.8, 1.0, 1.0), ukuran=2.0)
    lampu("isi_f2", "AREA", 30, "#ffe8d0", (X, -0.6, 0.6), ukuran=0.8)
    # ---------------- kamera
    cam("3g", (0.0, 0.05, 1.25), (0.0, 0.2, 0.0), 40, keys_loc=[(1.0, (0.0, 0.08, 0.75))], keys_tgt=[(1.0, (0.0, 0.17, 0.0))], goyang=0.0004)
    cam("4d", (0.0, 0.02, 0.42), (0.0, 0.12, 0.02), 45, keys_loc=[(1.0, (0.0, 0.04, 0.34))], goyang=0.0004)
    cam("4e", (0.07, D1 + 0.42, 0.11), (0.0, D1 + 0.15, 0.05), 50, keys_loc=[(1.0, (0.05, D1 + 0.34, 0.1))], goyang=0.0004)
    cam("5c", (X + 0.26, -0.75, 0.2), (X + 0.26, 0.0, 0.12), 40, keys_loc=[(1.0, (X + 0.3, -0.72, 0.2))], goyang=0.0004)
    cam("5d", (X - 0.12, -1.05, 0.22), (X - 0.12, 0.0, 0.12), 40, keys_loc=[(1.0, (X + 0.12, -1.05, 0.22))],
        keys_tgt=[(1.0, (X + 0.12, 0.0, 0.12))], goyang=0.0004)
