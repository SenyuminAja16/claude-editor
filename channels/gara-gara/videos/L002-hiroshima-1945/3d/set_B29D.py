"""Set B29D — dalam B-29 (malam/pagi 6 Agustus 1945). Babak 1: 1a 1c 1d (ruang bom) · 1f 1g 1h (meja navigator).
Shot B29D lain (13i, 13j, 15a… 20d) ditambahkan saat babak 3 dibangun.

Sumbu: badan pesawat sepanjang Y (hidung ke −Y), lantai z=0, jari-jari dalam 1,42 m, pusat lingkaran z=1,05.
  Kabin navigator y −8,8…−3,4 · sekat depan bulat y −3,3 · ruang bom y −3,2…+3,2 · sekat belakang y +3,3 · lorong belakang y +3,4…+6.
Aturan: awak siluet tanpa wajah (selalu dari belakang/samping gelap), bentuk bom hanya umum (silinder gelap + sirip kotak), tanpa detail teknis.
Cahaya bersumber: lampu merah kabin, senter, lampu meja navigator, bulan lewat jendela. Langit di jendela navy gelap (bukan neon).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.45, hangat=0.02, hidup=0.28)
R_IN, ZC = 1.42, 1.05


def _cincin_rangka(nama, y, m, tebal=0.05, dalam=0.07):
    """Rangka melingkar (frame) di posisi y: torus pipih, bagian bawah tertutup lantai/pintu bom."""
    o = torus(nama, R_IN - dalam / 2, tebal / 2, (0, y, ZC), m, rot=(math.pi / 2, 0, 0), seg=48)
    o.scale = (1, 1, dalam / tebal)
    return o


def _badan(m_kulit, m_rangka, m_primer):
    # kulit badan pesawat (silinder terbuka, dilihat dari dalam)
    G(cyl("kulit", R_IN + 0.02, 15.0, (0, -1.4, ZC), m_kulit, rot=(math.pi / 2, 0, 0), seg=64, bevel=0, smooth=True), 0.0)
    rr = random.Random(3)
    for k, y in enumerate([v * 0.5 for v in range(-17, 13)]):
        G(_cincin_rangka(f"rangka{k}", y, m_primer if k % 4 == 0 else m_rangka), 0.003)
    for k in range(14):                                     # gading memanjang (stringer)
        a = math.radians(20 + k * (140 / 13)) if k < 7 else math.radians(200 - (k - 7) * (140 / 13) - 180 + 180)
        a = math.radians(15 + k * 11.5)
        for sx in (-1, 1):
            x = sx * (R_IN - 0.03) * math.cos(a); z = ZC + (R_IN - 0.03) * math.sin(a)
            if z < 0.25: continue
            rod(f"stringer{k}_{sx}", (x, -8.8, z), (x, 6.0, z), 0.012, m_rangka, seg=6)
    # lantai kabin depan & lorong belakang (papan kayu lapis) — ruang bom tanpa lantai
    kayu = mat_textured("lantai_kayu_b29", "#5a4a36", "#3e3226", "wood", 6)
    for nm, y0, y1 in (("dpn", -8.8, -3.3), ("blk", 3.3, 6.0)):
        G(box("lantai_" + nm, (2.0, y1 - y0, 0.04), (0, (y0 + y1) / 2, 0.02), kayu, bevel=0.005), 0.003)
    # sekat bulat depan & belakang dengan lubang palka (cincin + daun pintu terbuka)
    for nm, y in (("dpn", -3.3), ("blk", 3.3)):
        for sx in (-1, 1):
            G(box(f"sekat_{nm}{sx}", (0.95, 0.05, 2.6), (sx * 0.98, y, 1.1), m_primer, bevel=0.01), 0.004)
        G(box(f"sekat_{nm}_atas", (1.1, 0.05, 0.7), (0, y, 2.15), m_primer, bevel=0.01), 0.004)
        G(box(f"sekat_{nm}_bawah", (1.1, 0.05, 0.62), (0, y, 0.31), m_primer, bevel=0.01), 0.004)
        G(torus(f"palka_{nm}", 0.5, 0.035, (0, y, 1.21), m_rangka, rot=(math.pi / 2, 0, 0)), 0.003)
        for k in range(8):                                  # paku keling di sekat
            a = k / 8 * 2 * math.pi
            sphere(f"keling_{nm}{k}", 0.012, (0.62 * math.cos(a), y - 0.03 * (1 if y > 0 else -1), 1.21 + 0.62 * math.sin(a)), m_rangka, seg=8)


def _ruang_bom(m_rangka, m_primer):
    hitam = mat("bom_cat", "#3c4138", rough=0.38, metal=0.35)
    besi = mat("besi_rak", "#4a4c48", rough=0.5, metal=0.6)
    # rak: tiang I di kiri-kanan + balok atas dengan kait
    for y in (-2.2, -0.6, 1.0, 2.4):
        for sx in (-1, 1):
            G(box(f"tiang_rak{y}{sx}", (0.08, 0.14, 2.1), (sx * 0.62, y, 1.15), besi, bevel=0.01), 0.003)
            for z in (0.6, 1.2, 1.8):
                box(f"lubang_rak{y}{sx}{z}", (0.085, 0.06, 0.06), (sx * 0.62, y, z), mat("gelap_lubang", "#151515"), bevel=0)
    G(box("balok_atas", (0.16, 1.4, 0.12), (0, -0.2, 1.62), besi, bevel=0.01), 0.003)
    G(box("kait", (0.1, 0.18, 0.2), (0, -0.2, 1.47), besi, bevel=0.01), 0.003)
    # bom (bentuk umum): silinder gelap, hidung bulat, ekor kotak bersirip — tanpa detail teknis
    bom = empty("bom", (0, -0.2, 1.08))
    G(cyl("bom_badan", 0.36, 2.4, (0, 0, 0), hitam, rot=(math.pi / 2, 0, 0), parent=bom, seg=40, bevel=0.02), 0.006)
    G(sphere("bom_hidung", 0.36, (0, -1.2, 0), hitam, scale=(1, 0.75, 1), parent=bom, seg=40), 0.006)
    G(box("bom_ekor", (0.62, 0.55, 0.62), (0, 1.45, 0), hitam, parent=bom, bevel=0.02), 0.005)
    for k in range(4):
        G(box(f"bom_sirip{k}", (0.025, 0.5, 0.7), (0, 1.45, 0), hitam, rot=(0, k * math.pi / 4 + math.pi / 8, 0), parent=bom, bevel=0.005), 0.003)
    for y in (-0.6, 0.4):
        torus(f"bom_sabuk{y}", 0.365, 0.012, (0, y, 0), mat("sabuk_bom", "#5a5c56", metal=0.6, rough=0.4), rot=(math.pi / 2, 0, 0), parent=bom)
    # sambungan pelat, paku keling, kait angkat, pelat data kecil (tanpa tulisan teknis)
    garis_m = mat("sambungan_bom", "#22251f", rough=0.5)
    for y in (-0.9, -0.1, 0.8):
        torus(f"bom_sambung{y}", 0.361, 0.004, (0, y, 0), garis_m, rot=(math.pi / 2, 0, 0), parent=bom, seg=48)
        for k in range(16):
            a = k / 16 * 2 * math.pi
            sphere(f"bom_keling{y}_{k}", 0.008, (0.362 * math.cos(a), y + 0.03, 0.362 * math.sin(a)), garis_m, parent=bom, seg=6)
    G(torus("bom_lug", 0.05, 0.012, (0, -0.2, 0.37), mat("sabuk_bom", "#5a5c56", metal=0.6, rough=0.4), rot=(0, math.pi / 2, 0), parent=bom), 0.002)
    box("bom_pelat", (0.005, 0.16, 0.09), (-0.362, -0.5, 0.05), mat("pelat_kuningan", "#a88a4a", metal=0.8, rough=0.35), parent=bom, bevel=0.002)
    # panel akses kecil terbuka di sisi belakang badan bom (tempat kantong dimasukkan)
    G(box("bom_panel", (0.02, 0.22, 0.16), (-0.37, 0.65, 0.12), hitam, rot=(0, 0, -0.9), parent=bom, bevel=0.004), 0.002)
    box("bom_lubang", (0.01, 0.2, 0.14), (-0.355, 0.75, 0.12), mat("gelap_lubang", "#151515"), parent=bom, bevel=0)
    # lorong (catwalk) kiri + pegangan, pintu bom tertutup di bawah
    G(box("catwalk", (0.32, 6.4, 0.04), (-0.98, 0.0, 0.42), mat_textured("catwalk_kayu", "#6a5a42", "#4a3e2e", "wood", 8), bevel=0.005), 0.003)
    for y in [v * 0.8 - 2.8 for v in range(8)]:
        rod(f"kaki_catwalk{y}", (-0.98, y, 0.4), (-1.15, y, 0.0), 0.015, besi)
    rod("pegangan", (-0.72, -3.1, 1.25), (-0.72, 3.1, 1.25), 0.016, besi)
    G(box("pintu_bom", (1.8, 6.2, 0.04), (0, 0.0, -0.15), m_primer, bevel=0.01), 0.003)
    # papan jepit & kotak alat di catwalk
    G(box("kotak_alat", (0.3, 0.2, 0.16), (-0.98, 1.2, 0.52), mat("kotak_alat", "#5a3a22", rough=0.6), bevel=0.01), 0.003)
    G(box("papan_jepit", (0.22, 0.3, 0.012), (-0.92, -1.6, 0.45), mat("papan_jepit", "#8a6a44"), rot=(0, 0, 0.3), bevel=0.003), 0.002)
    Z.kertas_gambar("jepit_kertas", 0.2, 0.26, (-0.92, -1.6, 0.457), "tahun_1945.png", rot=(-math.pi / 2, 0, 0.3))
    return bom


def _kabel_dinding(m):
    """Berkas kabel & pipa sepanjang dinding atas + klem — bergetar halus."""
    rr = random.Random(7)
    warna = ["#2a2a2a", "#6a5a3a", "#3a4a3a", "#7a2a22"]
    for sx in (-1, 1):
        for k in range(5):
            z = 2.05 + k * 0.035; x = sx * (math.sqrt(max(0, R_IN ** 2 - (z - ZC) ** 2)) - 0.08)
            rod(f"kabel{sx}{k}", (x, -8.6, z), (x, 5.8, z), 0.011, mat(f"kabel_{warna[k % 4]}", warna[k % 4], rough=0.5), seg=6)
        for y in [v * 0.5 - 8.5 for v in range(29)]:
            x = sx * (math.sqrt(R_IN ** 2 - (2.12 - ZC) ** 2) - 0.08)
            box(f"klem{sx}{y}", (0.04, 0.03, 0.2), (x, y, 2.12), m, bevel=0.003)
    # pipa oksigen & tabung oksigen kuning di lorong belakang dan kabin depan
    kuning = mat("tabung_oks", "#c9a227", rough=0.4, metal=0.3)
    for k, (x, y) in enumerate(((1.05, 4.3), (1.05, 4.75), (1.1, -4.0), (1.1, -4.5))):
        G(cyl(f"oksigen{k}", 0.13, 0.55, (x, y, 0.9), kuning, seg=20), 0.004)
        box(f"tali_oks{k}", (0.29, 0.29, 0.03), (x, y, 1.0), mat("tali", "#3a3328"), bevel=0.005)


def _navigator(m_primer):
    """Meja navigator di sisi kanan kabin depan (y ≈ −6,2): peta, pensil, jangka, buku catatan tahun, lampu meja, jendela bulat."""
    root = empty("nav", (0, 0, 0))
    kayu = mat_textured("meja_nav", "#5a4632", "#3a2c1e", "wood", 7)
    G(box("meja_nav", (0.62, 1.05, 0.04), (1.0, -6.2, 0.82), kayu, bevel=0.01), 0.003)
    G(box("meja_nav_kaki", (0.04, 0.9, 0.8), (0.72, -6.2, 0.41), kayu, bevel=0.005), 0.002)
    G(box("rak_nav", (0.3, 0.5, 0.04), (1.15, -5.5, 1.35), kayu, bevel=0.005), 0.002)
    for k in range(4):                                       # buku & kotak instrumen di rak
        G(box(f"buku_rak{k}", (0.22, 0.05, 0.2 + 0.03 * k), (1.15, -5.72 + k * 0.08, 1.47), mat(f"buku{k}", ("#5a2a22", "#2a3a4a", "#3a4a2a", "#6a5a3a")[k], rough=0.7), bevel=0.004), 0.002)
    G(box("kotak_jam", (0.2, 0.22, 0.12), (1.15, -5.36, 1.43), mat("kotak_jam", "#2a2420", rough=0.5), bevel=0.01), 0.002)
    cyl("jam_kaca", 0.07, 0.01, (1.04, -5.36, 1.44), mat("jam_muka", "#e8e0c8", emit="#fff0c8", strength=0.4), rot=(0, math.pi / 2, 0))
    # peta (rebah di meja), pensil merah, jangka, buku catatan dengan halaman tahun
    Z.kertas_gambar("peta_nav", 0.56, 0.42, (1.0, -6.35, 0.842), "peta_navigator.png", rot=(-math.pi / 2, 0, -math.pi / 2))
    pen = Z.pensil("pensil_nav", (0.92, -6.1, 0.85), rz=0.6)
    Z.jangka("jangka_nav", (1.12, -6.55, 0.845))
    G(box("buku_cat", (0.26, 0.2, 0.02), (0.98, -5.82, 0.85), mat("sampul_buku", "#3a2a1e", rough=0.7), bevel=0.003), 0.002)
    halaman = {}
    for th in range(1931, 1946):
        halaman[th] = Z.kertas_gambar(f"hal_{th}", 0.19, 0.24, (0.98, -5.82, 0.862 + (1945 - th) * 0.0001), f"tahun_{th}.png",
                                      rot=(-math.pi / 2, 0, -math.pi / 2))
    # lampu meja leher angsa (cahaya hangat redup) + lampu merah kabin
    m_lp = mat("lampu_meja", "#2a2a28", metal=0.6, rough=0.4)
    cyl("lampu_dasar", 0.05, 0.02, (1.22, -6.68, 0.85), m_lp)
    rod("lampu_leher", (1.22, -6.68, 0.86), (1.08, -6.6, 1.12), 0.008, m_lp)
    G(cyl("lampu_kap", 0.05, 0.08, (1.05, -6.58, 1.12), m_lp, r2=0.025, rot=(0.5, -0.4, 0)), 0.002)
    l = lampu("lampu_nav", "SPOT", 24, "#ffd9a0", (1.02, -6.5, 1.02)); l.data.spot_size = 1.3; l.data.spot_blend = 0.7
    l.data.shadow_soft_size = 0.03; arahkan(l, (1.0, -6.25, 0.84))
    Z.lampu_merah("merah_nav", (0.3, -6.2, 2.35))
    # jendela bulat di dinding kanan atas meja + langit malam & awan bergerak di luar
    xw = math.sqrt(R_IN ** 2 - (1.55 - ZC) ** 2)
    G(torus("bingkai_jendela", 0.17, 0.03, (xw - 0.01, -6.25, 1.55), mat("bingkai_jendela", "#6a6e6a", metal=0.6, rough=0.4),
            rot=(0, math.pi / 2, 0)), 0.003)
    langit_m = mat_gambar("langit_jendela_m", tekstur("langit_jendela.png"), emit=1.6, rough=1.0)
    _b = langit_m.node_tree.nodes["Principled BSDF"]                 # hanya cahaya sendiri: tidak memantulkan lampu merah kabin (jadi merah muda)
    for l_ in list(_b.inputs["Base Color"].links): langit_m.node_tree.links.remove(l_)
    _b.inputs["Base Color"].default_value = (0, 0, 0, 1); _b.inputs["Specular IOR Level"].default_value = 0.0
    lg = cyl("langit_cakram", 0.16, 0.004, (xw - 0.035, -6.25, 1.55), langit_m, rot=(0, math.pi / 2, 0), seg=32, bevel=0)
    awan_m = mat_gambar("awan_jendela_m", tekstur("awan_jendela.png"), rough=1.0, alpha=True, emit=0.12)
    aw = cyl("awan_cakram", 0.16, 0.004, (xw - 0.045, -6.25, 1.55), awan_m, rot=(0, math.pi / 2, 0), seg=32, bevel=0)
    mp = None
    nt = awan_m.node_tree
    tx = next(n for n in nt.nodes if n.type == "TEX_IMAGE")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping")
    nt.links.new(tc.outputs["UV"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], tx.inputs["Vector"])
    mp.inputs["Scale"].default_value = (0.45, 1.0, 1.0)
    for o in (lg, aw):                                       # UV cakram: proyeksi datar (sumbu lokal x,y = muka cakram)
        uv = o.data.uv_layers.new() if not o.data.uv_layers else o.data.uv_layers[0]
        for i, lp in enumerate(o.data.loops):
            v = o.data.vertices[lp.vertex_index].co
            uv.data[i].uv = (0.5 - v.y / 0.32, 0.5 - v.x / 0.32)
    bulan = lampu("bulan_masuk", "AREA", 30, "#b8c8e8", (1.2, -6.25, 1.6), ukuran=0.3); arahkan(bulan, (1.0, -6.3, 0.84))
    awan = mp
    return dict(pensil=pen, halaman=halaman, awan=awan, bulan=bulan)


def bangun():
    LG = Langit("#141a26", "#10141e", "#0a0c12", 0.6)
    m_kulit = mat("alu_kulit", "#8e9496", metal=0.75, rough=0.42)
    m_rangka = mat("alu_rangka", "#a2a8aa", metal=0.8, rough=0.35)
    m_primer = mat("primer_zinc", "#5c6450", rough=0.6, metal=0.1)        # cat dasar zinc-kromat hijau-kuning
    _badan(m_kulit, m_rangka, m_primer)
    bom = _ruang_bom(m_rangka, m_primer)
    _kabel_dinding(m_rangka)
    for k, y in enumerate((-7.5, -4.5, -2.4, 0.4, 2.6, 4.6)):
        Z.lampu_merah(f"merah{k}", (0.0 if k % 2 else 0.4, y, 2.38), energi=22)
    for k, y in enumerate((-7.0, -4.0, -1.0, 2.0, 5.0)):      # pantulan redup kabin (cahaya merah & senter memantul di aluminium)
        f_ = lampu(f"pantul{k}", "AREA", 380, "#b4b8c4", (0, y, 2.3), ukuran=1.6); arahkan(f_, (0, y, 0))
    nav = _navigator(m_primer)
    # lampu kerja ruang bom (bohlam kuning bersangkar di rangka) — warna aluminium & bom terbaca, tidak semua merah
    for k, (x, y) in enumerate(((0.75, -1.8), (-0.75, 1.6), (0.75, 2.6))):
        sphere(f"bohlam{k}", 0.03, (x, y, 2.15), mat("bohlam", "#000000", emit="#ffcf8a", strength=12), seg=10)
        torus(f"sangkar{k}", 0.045, 0.004, (x, y, 2.15), mat("sangkar", "#3a3a38", metal=0.6), rot=(math.pi / 2, 0, 0))
        lampu(f"kerja{k}", "POINT", 160, "#ffd59a", (x, y, 2.08), ukuran=0.05)

    # --- awak (siluet): dua orang di ruang bom (1c/1d), satu navigator duduk (1f–1h)
    a1, b1, _ = RANGE["1c"]
    A1 = Z.awak("AwakBom1", (-1.0, 0.6, 0.44), 0.64, tinggi=0.78)
    A2 = Z.awak("AwakBom2", (-0.97, 1.72, 0.44), 0.8, baju="#3e4234", tinggi=0.78)
    for A in (A1, A2):                                         # berlutut/merangkak di catwalk
        seketika(A, 1, hipL=(-1.3, 0, 0), hipR=(-1.0, 0, 0), knL=2.1, knR=2.2, tinggi=-0.33, spine=(0.45, 0, 0))
    for A in (A1, A2): tampak_shot(A["root"], [n for n in SET_SHOTS if n in ("1c", "1d", "1f", "1g", "1h")])     # 1a: lorong kosong, fokus ke bom
    s1, sl1 = Z.senter("senter1", A1["handR"])
    pose(A1, a1, dur=1, overshoot=0, shR=(-1.2, 0.15, 0), elR=0.6, shL=(-0.9, -0.1, 0), elL=0.9)
    # awak 1 merangkak maju sepanjang catwalk lalu berhenti dekat ekor bom
    kunci(A1["root"], "location", [(a1, (-0.98, 1.8, 0.44)), (a1 + 70, (-0.98, 0.85, 0.44))])
    kunci(A2["root"], "location", [(a1, (-0.95, 2.9, 0.44)), (a1 + 85, (-0.95, 1.85, 0.44))])
    # awak 2: tangan kanan membawa kantong ke panel akses bom
    kantong = sphere("kantong", 0.07, (0, 0, 0), mat("kantong_kain", "#8a7a5a", rough=0.95), scale=(1, 0.8, 1.4), seg=14); G(kantong, 0.002)
    scn.frame_set(a1 + 90); bpy.context.view_layer.update()
    pose(A2, a1 + 88, dur=14, shR=(-1.35, 0.25, 0), elR=0.5, spine=(0.55, 0, -0.2))
    pegang(A2, "R", kantong)
    tampak(kantong, 1, True); tampak(kantong, a1 + 120, False)
    pose(A2, a1 + 120, dur=12, shR=(-0.9, 0.1, 0), elR=0.9)
    # kunci pas di tangan kiri awak 2
    kpas = box("kunci_pas", (0.025, 0.2, 0.012), (0, 0, 0), mat("baja_kunci", "#8a8c88", metal=0.85, rough=0.3), bevel=0.003); G(kpas, 0.002)
    scn.frame_set(1); pegang(A2, "L", kpas)

    # senter 1d: sorot bergerak menyusur bom (lampu sorot bebas dipegang di luar bingkai)
    a2, b2, _ = RANGE["1d"]
    sorot = lampu("sorot_1d", "SPOT", 380, "#fff1d8", (-0.6, -1.6, 1.5)); sorot.data.spot_size = 0.7; sorot.data.spot_blend = 0.5
    tg = empty("sorot_tgt", (0, -1.4, 1.08)); c = sorot.constraints.new("TRACK_TO"); c.target = tg; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    kunci(tg, "location", [(a2, (0, -1.35, 1.1)), (b2, (0, 1.45, 1.1))])
    kunci(sorot, "location", [(a2, (0.7, -1.9, 1.6)), (b2, (0.7, 1.0, 1.6))])
    tampak(sorot, 1, False); tampak(sorot, a2, True); tampak(sorot, b2 + 1, False)

    # navigator duduk menghadap meja (+X), tangan kanan melingkari kota dengan pensil (1f)
    a3, b3, _ = RANGE["1f"]
    kursi = empty("kursi_nav", (0.45, -6.45, 0))
    G(box("kursi_dudukan", (0.45, 0.45, 0.06), (0, 0, 0.46), mat("kursi_kulit", "#3a2a1e", rough=0.6), parent=kursi, bevel=0.02), 0.003)
    G(box("kursi_sandaran", (0.06, 0.45, 0.55), (-0.22, 0, 0.78), mat("kursi_kulit", "#3a2a1e", rough=0.6), parent=kursi, bevel=0.02), 0.003)
    rod("kursi_tiang", (0, 0, 0), (0, 0, 0.44), 0.03, m_rangka, parent=kursi)
    NV = Z.awak("Navigator", (0.47, -6.45, 0.3), math.pi / 2, tinggi=0.78)
    pose(NV, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2,
         spine=(0.35, 0, 0), shR=(-1.0, 0.1, 0), elR=0.9, shL=(-0.8, -0.1, 0), elL=1.1)
    pen = nav["pensil"]
    scn.frame_set(a3); pegang(NV, "R", pen, dz=-0.05)
    for k, f in enumerate(range(a3 + 10, b3, 16)):            # gerak melingkar kecil (menggambar lingkaran)
        pose(NV, f, dur=8, overshoot=0, shR=(-1.0 - 0.06 * math.sin(k), 0.1 + 0.06 * math.cos(k), 0), elR=0.9 + 0.05 * math.cos(k))
    kunci(pen, "scale", [(RANGE["1g"][0] - 1, (1, 1, 1)), (RANGE["1g"][0], (0.001, 0.001, 0.001))], "CONSTANT")
    # 1g: awan melintas menutup bulan lalu membuka
    a4, b4, _ = RANGE["1g"]
    mp = nav["awan"]
    kunci(mp.inputs["Location"], "default_value", [(1, (0.6, 0, 0)), (a4, (0.6, 0, 0)), (b4, (-0.15, 0, 0))])
    kunci(nav["bulan"].data, "energy", [(a4, 30), (a4 + 45, 8), (b4 - 10, 30)])
    # 1h: halaman tahun berganti mundur 1945 → 1931
    a5, b5, _ = RANGE["1h"]
    tahun = list(range(1945, 1930, -1))
    t0, t1 = a5 + 20, a5 + 20 + 14 * 14
    for k, th in enumerate(tahun):
        o = nav["halaman"][th]
        tampak(o, 1, th == 1945)
        f_on = t0 + k * 14
        if th != 1945: tampak(o, f_on, True)
        if th != 1931: tampak(o, f_on + 14, False)

    # ------------------------------------------------ kamera
    a0, b0, _ = RANGE["1a"]
    cam("1a", (0.3, 4.6, 1.3), (-0.15, -1.0, 1.0), 24, keys_loc=[(1.0, (0.22, 3.55, 1.28))], goyang=0.004)
    fokus_bom = empty("fokus_bom", (-0.3, 0.6, 1.0))
    cam("1c", (0.7, 3.0, 2.05), (-0.45, 0.3, 0.85), 22, keys_loc=[(1.0, (0.65, 2.7, 2.0))], dof=(fokus_bom, 2.8), goyang=0.003)
    cam("1d", (0.95, -2.1, 1.5), (0.0, -1.0, 1.05), 35, keys_loc=[(1.0, (0.95, 0.7, 1.5))], keys_tgt=[(1.0, (0.0, 1.6, 1.05))],
        goyang=0.003)
    fokus_peta = empty("fokus_peta", (1.0, -6.3, 0.84))
    cam("1f", (1.18, -5.85, 1.55), (0.98, -6.3, 0.84), 30, keys_loc=[(1.0, (1.16, -5.95, 1.45))], dof=(fokus_peta, 2.8), goyang=0.003)
    fokus_j = empty("fokus_jendela", (1.3, -6.25, 1.55))
    kunci(fokus_j, "location", [(a4, (1.3, -6.25, 1.55)), (b4 - 20, (1.0, -6.3, 0.85))])
    cam("1g", (0.8, -5.92, 1.62), (1.33, -6.25, 1.55), 40, keys_loc=[(1.0, (0.86, -5.98, 1.6))], dof=(fokus_j, 4.0), goyang=0.003)
    cam("1h", (1.15, -5.7, 1.2), (0.98, -5.82, 0.85), 40, keys_loc=[(1.0, (-0.6, -4.2, 1.5))], keys_tgt=[(1.0, (0.9, -6.0, 0.95))],
        keys_lens=[(1.0, 28)], goyang=0.003)

    import b29d_b3
    b29d_b3.bangun3(LG, bom); b29d_b3.bangun20d()
