"""Set F — ruang tamu keluarga Amerika, pagi 11 Sep 2001 (3d). TV tabung menampilkan langit kota generik dengan asap jauh
(TANPA menara/gedung yang bisa dikenali, tanpa pesawat). Ayah berhenti mengangkat cangkir, ibu menutup mulut, anak memeluk boneka.
Kamera dari belakang sofa, dorong pelan ke TV; akhir shot hening."""
import math
import bpy
from umum import *
import umum as U
import pesawat as PS
import pustaka as PK
from mathutils import Vector

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=0.9, vinyet=0.5, hangat=0.04)


def _kertas_dinding(nama, c1, c2, c3):
    """Kertas dinding bergaris tegak + motif kecil (gaya rumah Amerika akhir 1990-an)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]; b.inputs["Roughness"].default_value = 0.85
    co = N.new("ShaderNodeTexCoord").outputs["Object"]
    w = N.new("ShaderNodeTexWave"); w.wave_type = "BANDS"; w.bands_direction = "X"; w.inputs["Scale"].default_value = 6.0
    w.inputs["Distortion"].default_value = 0.0; L.new(co, w.inputs["Vector"])
    r = N.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"
    r.color_ramp.elements[0].color = (*lin(c1), 1); r.color_ramp.elements[1].position = 0.55; r.color_ramp.elements[1].color = (*lin(c2), 1)
    L.new(w.outputs["Fac"], r.inputs["Fac"])
    v = N.new("ShaderNodeTexVoronoi"); v.inputs["Scale"].default_value = 28; L.new(co, v.inputs["Vector"])
    t = N.new("ShaderNodeMath"); t.operation = "LESS_THAN"; t.inputs[1].default_value = 0.12; L.new(v.outputs["Distance"], t.inputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(t.outputs[0], mx.inputs["Factor"]); L.new(r.outputs[0], mx.inputs[6])
    mx.inputs[7].default_value = (*lin(c3), 1); L.new(mx.outputs[2], b.inputs["Base Color"])
    return m


def _dinding_belakang():
    """Sisi ruang di belakang sofa (terlihat di 3d): kertas dinding, list kayu, foto keluarga, jam, lampu berdiri menyala,
    meja samping + telepon kabel, rak kecil, selimut rajut di sandaran sofa."""
    kayu = mat_textured("kayu_list", "#7a5434", "#6a4628", "wood", 12)
    box("d_belakang", (8, 0.15, 3), (0, 2.2, 1.5), _kertas_dinding("kertas_dinding", "#e9dcc0", "#dccca8", "#c9a878"), bevel=0)
    for z, h in ((0.9, 0.05), (0.06, 0.12)):
        G(box(f"list_{z}", (8, 0.04, h), (0, 2.12, z), kayu, bevel=0.005), 0.003)
    box("panel_bawah", (8, 0.02, 0.88), (0, 2.12, 0.44), mat_textured("panel_bawah", "#d8c8a4", "#cfbe98", "planks", 3), bevel=0)
    fotos = [(-1.15, 1.75, 0.42, 0.32, "#8aa8c8"), (-0.55, 1.95, 0.28, 0.36, "#c8a070"), (0.1, 1.8, 0.5, 0.36, "#9ac090"),
             (0.75, 1.95, 0.26, 0.32, "#d0a0a0"), (0.75, 1.55, 0.26, 0.22, "#b0b8d0")]
    for k, (x, z, w, h, c) in enumerate(fotos):
        G(box(f"bingkai_b{k}", (w, 0.03, h), (x, 2.1, z), mat("bingkai_emas", "#a88a4a", metal=0.6, rough=0.35) if k % 2 else mat("bingkai_f", "#3a2a1a"), bevel=0.008), 0.003)
        isi = mat_textured(f"foto_isi{k}", c, "#f0e6d0", "cloth", 3, rough=0.4)
        box(f"foto_b{k}", (w - 0.06, 0.01, h - 0.06), (x, 2.08, z), isi, bevel=0)
        sphere(f"foto_kepala{k}", 0.035, (x - 0.03, 2.074, z - 0.02), mat("foto_kepala", "#d8b090"), scale=(1, 0.2, 1.1), seg=10)
        sphere(f"foto_kepala2{k}", 0.03, (x + 0.04, 2.074, z - 0.03), mat("foto_kepala2", "#c09070"), scale=(1, 0.2, 1.1), seg=10)
    # jam dinding
    G(cyl("jam", 0.16, 0.04, (1.6, 2.1, 2.0), mat("jam_bingkai", "#5a3a22"), rot=(math.pi / 2, 0, 0), seg=32), 0.003)
    cyl("jam_muka", 0.14, 0.01, (1.6, 2.075, 2.0), mat("jam_muka", "#f6f0e2", rough=0.5), rot=(math.pi / 2, 0, 0), seg=32, bevel=0)
    for k in range(12):
        a = k * math.pi / 6
        box(f"jam_t{k}", (0.008, 0.004, 0.022), (1.6 + 0.115 * math.sin(a), 2.068, 2.0 + 0.115 * math.cos(a)), mat("jam_jarum", "#1a1a1a"), rot=(0, a, 0), bevel=0)
    box("jam_j1", (0.008, 0.004, 0.07), (1.6 + 0.02, 2.065, 2.0 + 0.025), mat("jam_jarum", "#1a1a1a"), rot=(0, 0.75, 0), bevel=0)
    box("jam_j2", (0.006, 0.004, 0.1), (1.6 - 0.03, 2.063, 2.0 + 0.035), mat("jam_jarum", "#1a1a1a"), rot=(0, -0.8, 0), bevel=0)
    # lampu berdiri menyala hangat (sumber cahaya di frame)
    root, L_, _, emit = PK.lampu_berdiri("lampu_ruang", (1.55, 1.75, 0), energi=60.0); emit.default_value = 2.5
    # meja samping + telepon kabel + lampu kecil
    G(box("meja_samping", (0.45, 0.4, 0.55), (-1.55, 1.8, 0.275), kayu, bevel=0.015), 0.004)
    G(box("telp_badan", (0.2, 0.16, 0.07), (-1.55, 1.75, 0.59), mat("telp_krem", "#e8dcc4", rough=0.4), bevel=0.02), 0.002)
    G(box("telp_gagang", (0.22, 0.06, 0.05), (-1.55, 1.75, 0.65), mat("telp_krem", "#e8dcc4", rough=0.4), bevel=0.02), 0.002)
    rod("telp_kabel", (-1.44, 1.75, 0.6), (-1.38, 1.85, 0.0), 0.006, mat("kabel_spiral", "#d8ccb4"))
    for k in range(2):
        G(box(f"buku_m{k}", (0.22, 0.16, 0.025), (-1.6, 1.88, 0.565 + k * 0.026), mat(f"buku_m{k}", ("#7a2a2a", "#2a4a6a")[k]), rot=(0, 0, 0.2 * k), bevel=0.004), 0.001)
    # selimut rajut di sandaran sofa
    G(box("selimut", (0.7, 0.3, 0.06), (0.95, 1.33, 0.72), mat_kain_rajut(), rot=(0.4, 0, 0.1), bevel=0.03), 0.004)
    # meja kopi: remote, majalah, koran, mangkuk
    mz = 0.33
    G(box("remote", (0.05, 0.17, 0.02), (0.25, -0.35, mz), mat("remote", "#2a2a2e", rough=0.4), rot=(0, 0, 0.3), bevel=0.008), 0.0015)
    for k, c in enumerate(("#c84a3a", "#3a6a9a")):
        box(f"majalah_r{k}", (0.21, 0.28, 0.008), (-0.25 + k * 0.03, -0.45 + k * 0.02, mz - 0.005 + k * 0.009), mat(f"majalah_r{k}", c, rough=0.35), rot=(0, 0, 0.2 - k * 0.35), bevel=0.002)
    box("koran", (0.3, 0.38, 0.012), (0.05, -0.55, mz - 0.003), mat_textured("koran", "#e8e4d8", "#c8c4b8", "planks", 40, rough=0.8), rot=(0, 0, -0.1), bevel=0.002)
    G(cyl("mangkuk", 0.1, 0.06, (-0.35, -0.3, mz + 0.02), mat("mangkuk", "#d8c8a0", rough=0.3), r2=0.06, seg=24), 0.002)
    for k in range(4):
        sphere(f"apel{k}", 0.03, (-0.35 + math.cos(k * 1.6) * 0.04, -0.3 + math.sin(k * 1.6) * 0.04, mz + 0.06), mat("apel", ("#c83a2a", "#d8b030")[k % 2], rough=0.3), seg=12)


def mat_kain_rajut():
    return mat_textured("selimut_rajut", "#c86a3a", "#e8c070", "planks", 30, rough=0.95, extra_dark="#8a3a20")


def bangun():
    Langit("#fff0d8", "#cfe0f0", "#8ab0d8", 0.6)
    box("lantai", (8, 8, 0.1), (0, 0, -0.05), mat_foto("lantai_kayu", "Planks037A", 0.7, tint="#b08860", tint_kuat=0.25), bevel=0)
    box("karpet", (3.2, 2.4, 0.02), (0, -0.4, 0.01), mat_textured("karpet_r", "#8a3a3a", "#7a3030", "cloth", 10, rough=0.95), bevel=0)
    tembok = mat("tembok_rumah", "#e6d8bc", rough=0.85)
    for nm, sz, lc in (("d_depan", (8, 0.15, 3), (0, -2.6, 1.5)), ("d_kiri", (0.15, 8, 3), (-3.0, 0, 1.5)), ("d_kanan", (0.15, 8, 3), (3.0, 0, 1.5))):
        G(box(nm, sz, lc, tembok, bevel=0), 0.006)
    box("plafon", (8, 8, 0.08), (0, 0, 2.9), mat("plafon_r", "#f4efe4"), bevel=0)
    # jendela pagi di kiri (cahaya masuk) + gorden
    box("jendela", (0.04, 1.6, 1.4), (-2.92, -0.6, 1.5), mat("jendela_r", "#fff4dc", emit="#fff1d0", strength=5.0), bevel=0)
    for sy in (-1, 1):
        G(box(f"gorden{sy}", (0.06, 0.4, 2.2), (-2.86, -0.6 + sy * 0.95, 1.3), mat_textured("gorden", "#d8c090", "#c8b080", "cloth", 8, rough=0.95), bevel=0.02), 0.005)
    sp = lampu("sinar_pagi", "AREA", 500, "#ffe8c8", (-2.7, -0.6, 1.6), ukuran=1.4); arahkan(sp, (0.5, 0.2, 0.3))
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_r", (-1.2, -0.4, 1.3), (2.4, 1.6, 1.4), n=60, warna="#fff1d6")
    # rak TV + TV tabung + layar
    kayu = mat_textured("kayu_rak", "#6a4a30", "#5a3c26", "wood", 6)
    G(box("rak_tv", (1.6, 0.5, 0.5), (0, -2.25, 0.25), kayu, bevel=0.02), 0.006)
    tv = PK.tv_tabung("tv", (0, -2.2, 0.5), math.pi, s=1.4)
    bpy.context.view_layer.update()
    lp = tv["layar"].matrix_world.translation
    m_tv = mat_gambar("tv_m", tekstur("tv_langit.png"), emit=2.2, rough=0.2)
    bidang("tv_layar", tv["w"], tv["h"], (lp.x, lp.y + 0.002, lp.z), m_tv, rot=(0, 0, math.pi))
    Ltv = lampu("cahaya_tv", "AREA", 60, "#a8c8ff", (lp.x, lp.y + 0.3, lp.z), ukuran=0.6); arahkan(Ltv, (0, 1.0, 0.8))
    for k, x in enumerate((-1.0, 1.05)):
        G(box(f"bingkai_foto{k}", (0.35, 0.03, 0.45), (x, -2.5, 1.6), mat("bingkai_f", "#3a2a1a"), bevel=0.01), 0.003)
        box(f"isi_foto{k}", (0.28, 0.01, 0.36), (x, -2.48, 1.6), mat(f"isi_f{k}", ("#9ab0c8", "#c8a888")[k]), bevel=0)
    tanaman = mat("daun_r", "#3a7a3a", rough=0.7)
    G(cyl("pot", 0.18, 0.35, (2.4, -2.1, 0.17), mat("pot_r", "#b86a3a")), 0.004)
    for k in range(7):
        sphere(f"daun{k}", 0.18, (2.4 + math.cos(k) * 0.15, -2.1 + math.sin(k) * 0.15, 0.55 + (k % 3) * 0.12), tanaman, scale=(1, 0.5, 1.4))
    # sofa + keluarga (dari belakang)
    PK.sofa("sofa", (0, 0.9, 0), math.pi, warna="#7a8f9c", lebar=2.2, bantal=(-0.95, 0.95))
    _dinding_belakang()
    box("meja_kopi", (1.1, 0.55, 0.32), (0, -0.4, 0.16), kayu, bevel=0.02)
    ayah = T("Ayah", (-0.66, 1.02, 0), math.pi * 0 + math.pi, kulit="#e2bc98", baju="#5a7a9a", rambut="#5a4030")
    ibu = T("Ibu", (0.66, 1.02, 0), math.pi, kulit="#e0b896", baju="#c86a5a", gaya_rambut="bun", rambut="#6a3a20")
    anak = T("Anak", (0.0, 1.02, 0), math.pi, kulit="#e2bc98", baju="#e8c84a", tinggi=0.72, rambut="#8a6030")
    for P_ in (ayah, ibu, anak): PS.duduk(P_, 1)
    for P_ in (ayah, ibu, anak):
        P_["root"].rotation_euler.z = 0.0
    cg = cyl("cangkir_ayah", 0.04, 0.07, (0, 0, 0), mat("cangkir_r", "#f4efe4"), seg=14)
    a, b, _ = RANGE["3d"]
    seketika(ayah, a, shR=(-1.2, -0.1, 0), elR=1.4); scn.frame_set(a + 1); bpy.context.view_layer.update()
    h = ayah["handR"]; cg.location = h.matrix_world.translation + Vector((0, -0.02, 0.03))
    bpy.context.view_layer.update(); mw = cg.matrix_world.copy(); cg.parent = h; cg.matrix_parent_inverse = h.matrix_world.inverted(); cg.matrix_world = mw
    pose(ayah, a + 40, dur=16, shR=(-0.9, -0.1, 0), elR=1.1)
    f_s = K("3d", "senjata")
    seketika(ibu, a, shL=(-0.3, 0.1, 0), elL=0.3)
    pose(ibu, f_s - 20, dur=12, shL=(-2.3, 0.4, 0.3), elL=2.0)
    seketika(anak, a, shL=(-0.9, 0.3, 0.3), elL=1.6, shR=(-0.9, -0.3, -0.3), elR=1.6)
    boneka = sphere("boneka", 0.1, (0.0, 0.72, 0.62), mat("boneka", "#b08050", rough=0.95))
    lihat(anak, f_s - 10, yaw=0.6, pitch=0.2, dur=12)
    ekspresi(ayah, f_s - 24, "kaget"); ekspresi(ibu, f_s - 20, "takut"); ekspresi(anak, f_s - 12, "khawatir")
    cam("3d", (0.75, -1.75, 1.2), (-0.05, 1.0, 1.0), 28, keys_loc=[(1.0, (0.68, -1.45, 1.17))], dof=(ibu["head"], 1.8), goyang=0.0012)
