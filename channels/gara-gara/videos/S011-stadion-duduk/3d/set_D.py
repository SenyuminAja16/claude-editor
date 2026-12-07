"""Set D — meja dapur Inggris pagi, 1989 (4a): tumpukan koran (judul buram tak terbaca), foto kerumunan di halaman depan,
tangan meletakkan cangkir teh di atasnya. Jendela berembun, cahaya pagi pucat."""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.4, hangat=-0.02, hidup=0.22)


def mat_koran(nama, judul=True, foto=True):
    """Halaman koran: blok kolom abu (teks buram), judul hitam tebal buram, kotak foto kerumunan gelap."""
    if nama in bpy.data.materials: return bpy.data.materials[nama]
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(tc.outputs["UV"], sp.inputs[0])
    wv = N.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = "Y"; wv.inputs["Scale"].default_value = 60
    wv.inputs["Distortion"].default_value = 2.0; wv.inputs["Detail"].default_value = 4; Lk.new(tc.outputs["UV"], wv.inputs["Vector"])
    teks = N.new("ShaderNodeMapRange"); Lk.new(wv.outputs["Fac"], teks.inputs["Value"])
    teks.inputs["To Min"].default_value = 0.55; teks.inputs["To Max"].default_value = 0.92
    hasil = teks.outputs["Result"]
    def kotak(x0, x1, y0, y1, nilai, src):
        a1 = N.new("ShaderNodeMath"); a1.operation = "COMPARE"
        cx = N.new("ShaderNodeMath"); cx.operation = "SUBTRACT"; Lk.new(sp.outputs["X"], cx.inputs[0]); cx.inputs[1].default_value = (x0 + x1) / 2
        cy = N.new("ShaderNodeMath"); cy.operation = "SUBTRACT"; Lk.new(sp.outputs["Y"], cy.inputs[0]); cy.inputs[1].default_value = (y0 + y1) / 2
        ax = N.new("ShaderNodeMath"); ax.operation = "ABSOLUTE"; Lk.new(cx.outputs[0], ax.inputs[0])
        ay = N.new("ShaderNodeMath"); ay.operation = "ABSOLUTE"; Lk.new(cy.outputs[0], ay.inputs[0])
        lx = N.new("ShaderNodeMath"); lx.operation = "LESS_THAN"; Lk.new(ax.outputs[0], lx.inputs[0]); lx.inputs[1].default_value = (x1 - x0) / 2
        ly = N.new("ShaderNodeMath"); ly.operation = "LESS_THAN"; Lk.new(ay.outputs[0], ly.inputs[0]); ly.inputs[1].default_value = (y1 - y0) / 2
        mm = N.new("ShaderNodeMath"); mm.operation = "MULTIPLY"; Lk.new(lx.outputs[0], mm.inputs[0]); Lk.new(ly.outputs[0], mm.inputs[1])
        mx = N.new("ShaderNodeMix"); mx.data_type = "FLOAT"; Lk.new(mm.outputs[0], mx.inputs["Factor"]); Lk.new(src, mx.inputs[2])
        if isinstance(nilai, float): mx.inputs[3].default_value = nilai
        else: Lk.new(nilai, mx.inputs[3])
        return mx.outputs[0]
    if judul: hasil = kotak(0.06, 0.94, 0.82, 0.95, 0.12, hasil)
    if foto:
        nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 40; Lk.new(tc.outputs["UV"], nz.inputs["Vector"])
        fm = N.new("ShaderNodeMapRange"); Lk.new(nz.outputs["Fac"], fm.inputs["Value"]); fm.inputs["To Min"].default_value = 0.1
        fm.inputs["To Max"].default_value = 0.45
        hasil = kotak(0.06, 0.62, 0.38, 0.78, fm.outputs["Result"], hasil)
    cr = N.new("ShaderNodeValToRGB"); Lk.new(hasil, cr.inputs["Fac"])
    cr.color_ramp.elements[0].color = (*lin("#1a1816"), 1); cr.color_ramp.elements[1].color = (*lin("#ece6d6"), 1)
    Lk.new(cr.outputs["Color"], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.9
    return m


def bangun():
    Langit("#d8dde2", "#c4ccd4", "#a8b4c0", 0.9)
    box("dinding_dapur", (3, 0.1, 2), (0, 0.66, 0.6), mat("dinding_dapur", "#d9cfb8"), bevel=0)
    meja = mat_textured("meja_dapur", "#9a7650", "#6a4a2e", "wood", 2.0, rough=0.5)
    box("meja_dapur", (1.6, 1.0, 0.05), (0, 0, -0.025), meja, bevel=0.01)
    box("taplak", (0.5, 1.0, 0.004), (-0.5, 0, 0.002), mat_textured("taplak_kotak", "#c8d6c0", "#8aa890", "cloth", 18), bevel=0)
    rr = random.Random(7)
    for k in range(5):
        o = bidang(f"koran{k}", 0.38, 0.55, (rr.uniform(-0.03, 0.03), rr.uniform(-0.02, 0.02), 0.002 + k * 0.003),
                   mat_koran(f"koran_m{k % 2}", foto=(k == 4)), rot=(-math.pi / 2, 0, rr.uniform(-0.12, 0.12)))
    # cangkir teh
    cg = empty("cangkir", (0.12, -0.05, 0.4))
    cm = mat("porselen", "#f2efe8", rough=0.25)
    G(cyl("cg_badan", 0.042, 0.08, (0, 0, 0.04), cm, r2=0.036, parent=cg, seg=32), 0.0015)
    cyl("cg_teh", 0.039, 0.002, (0, 0, 0.074), mat("teh", "#7a4422", rough=0.1), parent=cg, bevel=0)
    G(torus("cg_gagang", 0.022, 0.006, (0.05, 0, 0.045), cm, rot=(math.pi / 2, 0, 0), parent=cg), 0.0015)
    G(cyl("piring_cg", 0.075, 0.008, (0.12, -0.05, 0.016), cm, bevel=0.003), 0.0015)
    tg = PK.tangan("tangan_teh", (0.12, -0.05, 0.45), rot=(0, 0.2, math.pi), kulit="#e9cdb4", lengan="#8a9aaa")
    if "4a" in SET_SHOTS:
        a, b, _ = RANGE["4a"]; f = K("4a", "disalahkan")
        PK.gerak(cg, [(a, (0.15, -0.12, 0.25)), (f, (0.12, -0.05, 0.024))])
        PK.gerak(tg["root"], [(a, (0.2, -0.12, 0.29)), (f, (0.17, -0.05, 0.07)), (f + 14, (0.17, -0.05, 0.07)), (b, (0.5, -0.2, 0.35))])
        PK.jari_pose(tg, a, (0.75, 0.8, 0.85, 0.9), dur=1); PK.jari_pose(tg, f + 4, (0.2, 0.2, 0.3, 0.3), dur=8)
    # radio, roti, jendela berembun
    G(box("radio", (0.28, 0.1, 0.16), (-0.55, 0.35, 0.08), mat("radio_krem", "#d8c8a4", rough=0.45), bevel=0.02), 0.002)
    box("jendela", (1.2, 0.05, 0.9), (0.1, 0.62, 0.55), mat("embun", "#e8eef2", emit="#e8eef4", strength=1.6, rough=0.9), bevel=0)
    L_ = lampu("pagi", "AREA", 30, "#dfe8f2", (0.1, 0.55, 0.6), ukuran=1.0); L_.rotation_euler = (math.radians(-70), 0, 0)
    cam("4a", (-0.12, -0.62, 0.42), (0.03, 0.0, 0.02), 45, keys_loc=[(1.0, (0.06, -0.6, 0.4))], goyang=0.0006)
