"""Set JAWA — Maret 1942.
5a  JAWA-pantai: pantai utara Jawa subuh: kapal pendarat, tentara Jepang turun ke air dangkal, kelapa, perahu nelayan ditarik ke darat;
    LD jaring nelayan & perahu cadik; fajar jingga. (pantai di x≈0, laut y>0)
5b  JAWA-kalijati: rumah perwira berberanda di lapangan udara Kalijati, meja perundingan; perwira Belanda menandatangani di depan perwira Jepang.
5c  bendera Belanda diturunkan pelan dari tiang di halaman.  (Kalijati di x≈3000)
Matahari & langit berganti per shot (subuh 5a, siang 5b–5c).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import ruang40 as R4
from suasana import kelapa, pisang, rumah

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.35, hangat=0.08, hidup=0.32)
KX = 3000.0     # pusat Kalijati


def _kapal_pendarat(nama, loc, rz=0.0):
    """Perahu pendarat kayu-baja (gaya Daihatsu): lambung kotak, pintu rampa di haluan, rumah kemudi kecil di buritan."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = mat("pendarat_abu", "#5e665e", rough=0.6, metal=0.3)
    G(box(nama + "_lambung", (11, 3.4, 1.6), (0, 0, 0.5), m, parent=root, bevel=0.15), 0.01)
    box(nama + "_dalam", (9.6, 2.9, 0.3), (0.3, 0, 1.2), mat("lantai_pendarat", "#3a3a36"), parent=root, bevel=0)
    rp = empty(nama + "_rampa", (5.6, 0, 0.0), root)
    G(box(nama + "_rampa_b", (0.15, 3.2, 1.8), (0, 0, 0.9), m, parent=rp, bevel=0.03), 0.006)
    rp.rotation_euler = (0, 1.3, 0)                           # rampa sudah diturunkan
    G(box(nama + "_kemudi", (1.6, 1.8, 1.4), (-4.6, 0, 1.9), m, parent=root, bevel=0.06), 0.006)
    return root


def _bendera_tiang_tinggi(nama, loc, tinggi=9.0):
    root = empty(nama, loc)
    rod(nama + "_tiang", (0, 0, 0), (0, 0, tinggi), 0.07, mat("tiang_putih", "#e8e4da"), parent=root, seg=10)
    sphere(nama + "_bola", 0.14, (0, 0, tinggi + 0.1), mat("emas", "#c9a227", metal=0.9, rough=0.25), parent=root, seg=12)
    G(cyl(nama + "_alas", 0.8, 0.4, (0, 0, 0.2), mat("beton_alas", "#b8b4aa"), parent=root, seg=16), 0.004)
    kain = empty(nama + "_kain", (0, 0, tinggi - 0.9), root)
    me = bpy.data.meshes.new(nama + "_kain_m"); n = 12; w, h = 2.4, 1.6; vs = []; fs = []
    for i in range(n + 1):
        u = i / n
        for z in (0, -h):
            vs.append((0.06 + u * w, 0.18 * math.sin(u * 5) * u, z - 0.25 * u * u))
    for i in range(n): a = i * 2; fs.append((a, a + 2, a + 3, a + 1))
    me.from_pydata(vs, [], fs); me.update()
    uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = ((vi // 2) / n, 1 - vi % 2)
    o = link(bpy.data.objects.new(nama + "_kain_o", me)); o.parent = kain
    mm = mat_gambar("kain_bendera_nl", tekstur("bendera_nl.png"), rough=0.85); mm.use_backface_culling = False; o.data.materials.append(mm)
    for p in o.data.polygons: p.use_smooth = True
    rod(nama + "_tali", (0.05, 0, 0.3), (0.05, 0, tinggi), 0.008, mat("tali_putih", "#d8d4ca"), parent=root)
    return root, kain


def bangun():
    rr = random.Random(42)
    w = Z.langit_nishita("pagi", kuat=1.4)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    per_shot(sky, "sun_elevation", {"5a": math.radians(6)}, bawaan=math.radians(55))
    per_shot(sky, "sun_rotation", {"5a": math.radians(80)}, bawaan=math.radians(150))
    sun = matahari("mentari", 4.0, "#fff2dc", (math.radians(35), 0, math.radians(40)), sudut=0.02)
    per_shot(sun, "rotation_euler", {"5a": (math.radians(80), 0, math.radians(-10))}, bawaan=(math.radians(35), 0, math.radians(40)))
    per_shot(sun.data, "energy", {"5a": 5.0}, bawaan=4.5)
    per_shot(sun.data, "color", {"5a": (1.0, 0.55, 0.28)}, bawaan=(1.0, 0.95, 0.88))
    # ------------------------------------------------ 5a pantai utara Jawa
    LT.laut("laut", pusat=(0, 120), spasial=50, ulang=8, resolusi=10, warna="#2a4a52", warna_jauh="#3a4a58", tinggi=0.35, angin=6, z=0.0)
    pasir = Z.mat_foto("pasir_pantai", "Ground054", 0.3, tint="#c8b088", tint_kuat=0.6, kotor=0.2)
    G(box("pantai", (600, 60, 2.0), (0, -18, -0.5), pasir, rot=(-0.035, 0, 0), bevel=0), 0.0)
    Z.tanah("darat_jawa", (600, 300), loc=(0, -190, 0.6), aid="Ground054", tint="#5a6a3a", kuat=0.6, skala=0.1)
    for k in range(40):
        kelapa(f"kelapa{k}", (-120 + k * 6 + rr.uniform(-2, 2), -16 - rr.uniform(0, 24), 0.6), tinggi=rr.uniform(7, 12), condong=rr.uniform(0.15, 0.35),
               arah=rr.uniform(-0.6, 0.6) + math.pi / 2)
    for k in range(10):
        pisang(f"pisang{k}", (-60 + k * 12 + rr.uniform(-3, 3), -40 - rr.uniform(0, 10), 0.6), s=rr.uniform(0.9, 1.3))
    # perahu nelayan & cadik ditarik ke darat, jaring dijemur (LD)
    for k in range(5):
        pb = LT.perahu_nelayan(f"perahu{k}", warna=("#2f7fb8", "#c62a22", "#e8c23a", "#2f8a5a", "#e8e4da")[k], panjang=7.0, cadik=True)
        pb.location = (-18 + k * 4.5, -9 - (k % 2) * 2.5, 0.35); pb.rotation_euler = (0, 0, math.pi / 2 + rr.uniform(-0.2, 0.2))
    jar = mat_textured("jaring", "#8a7a5a", "#5a4a32", "cloth", 30, rough=0.95)
    for k in range(3):
        rod(f"tiang_jaring{k}", (-28 + k * 4, -14, 0), (-28 + k * 4, -14, 2.2), 0.06, mat("bambu", "#a89058"))
    for k in range(33):
        rod(f"jaring_v{k}", (-28 + k * 0.25, -14, 0.5), (-28 + k * 0.25 + 0.05, -14 + 0.1 * math.sin(k), 2.1), 0.008, jar, seg=4)
    for k in range(7):
        rod(f"jaring_h{k}", (-28, -14, 0.5 + k * 0.26), (-20, -14, 0.55 + k * 0.26 - 0.15 * (k % 2)), 0.008, jar, seg=4)
    # nelayan menarik perahu ke darat (2 orang)
    a, b, _ = RANGE["5a"]
    for k in range(2):
        N = T(f"Nelayan{k}", (12 + k * 1.2, -2.5, 0.0), 0.0, kulit="#8a5a3a", baju=("#7a3a2a", "#c9b89a")[k], celana="#3a3a40", topi="straw" if k else None)
        import tokoh as TK
        TK.jalan(N, a - 20, b, (12 + k * 1.2, -2.5, 0.0), (12 + k * 1.2, -7.0, 0.0), langkah=16)
        pose(N, a - 22, dur=1, overshoot=0, shL=(-0.9, 0, 0), shR=(-0.9, 0, 0), elL=0.2, elR=0.2, spine=(0.35, 0, 0))
    pn = LT.perahu_nelayan("perahu_ditarik", warna="#2f7fb8", panjang=6.0, cadik=False)
    kunci(pn, "location", [(a - 20, (12.6, 1.5, 0.05)), (b, (12.6, -3.0, 0.05))]); pn.rotation_euler = (0, 0, math.pi / 2)
    # kapal pendarat & tentara turun ke air dangkal, kapal angkut di cakrawala
    for k, (x, y) in enumerate(((-6, 22), (14, 26), (34, 30), (-30, 34))):
        _kapal_pendarat(f"pendarat{k}", (x, y, 0.0), rz=-math.pi / 2)
    LT.kapal_uap("angkut1", lambung="#3a3e44", bawah="#5a2a22", garis_putih=False, lentera=False, layar=False, muatan=False)["root"].location = (-60, 420, 0.2)
    LT.kapal_uap("angkut2", lambung="#3a3e44", bawah="#5a2a22", garis_putih=False, lentera=False, layar=False, muatan=False)["root"].location = (80, 520, 0.2)
    import tokoh as TK
    for k in range(14):
        x0 = rr.choice((-6, 14, 34)) + rr.uniform(-1.4, 1.4); y0 = rr.uniform(10, 19)
        P = Z.tentara(f"PrajuritJ{k}", (x0, y0, -0.7), 0.0, "jp")
        TK.jalan(P, a - 10 + rr.randint(0, 40), b + 10, (x0, y0, -0.7), (x0 + rr.uniform(-1, 1), y0 - 8, -0.2), langkah=14)
        pose(P, a - 12, dur=1, overshoot=0, shR=(-1.5, 0.2, 0), elR=1.2)          # senapan diangkat di atas air
    # ------------------------------------------------ 5b–5c Kalijati: rumah perwira berberanda, halaman, tiang bendera, pesawat jauh
    Z.tanah("halaman", (400, 400), loc=(KX, 0, 0), aid="Ground054", tint="#6a7a3a", kuat=0.6, skala=0.15)
    dind = mat_textured("plester_kalijati", "#efe8d8", "#d4ccb8", "cloth", 1.5, rough=0.8)
    gent = Z.mat_foto("genteng_kalijati", "RoofingTiles006", 1.2, tint="#8a4a32", tint_kuat=0.5, kotor=0.3)
    rumah("rumah_perwira", (KX, 10, 0), 16, 10, 4.0, dind, gent, genteng=True)
    G(box("beranda_lantai", (16, 4, 0.4), (KX, 3.0, 0.2), mat_textured("tegel_beranda", "#b8a890", "#8a7a64", "planks", 1.5), bevel=0.02), 0.004)
    G(box("beranda_atap", (16.6, 4.6, 0.2), (KX, 3.0, 4.0), gent, rot=(0.1, 0, 0), bevel=0.02), 0.004)
    for k in range(6):
        G(cyl(f"tiang_beranda{k}", 0.16, 3.6, (KX - 7.5 + k * 3.0, 1.2, 2.2), mat("tiang_putih", "#e8e4da"), seg=16), 0.004)
        if k in (0, 5):
            G(cyl(f"pot{k}", 0.35, 0.6, (KX - 7.5 + k * 3.0 + 1.5, 1.0, 0.7), mat("pot_tanah", "#a85a3a"), r2=0.25, seg=16), 0.004)
            G(sphere(f"tanaman{k}", 0.55, (KX - 7.5 + k * 3.0 + 1.5, 1.0, 1.4), mat("daun_pot", "#3a6a2e", rough=0.8), seg=12), 0.004)
    # meja perundingan di beranda
    R4.meja_besar("meja_runding", (KX, 3.4, 0.4), w=2.4, d=1.1, kulit="#2a3a2a")
    Z.kertas_gambar("naskah_serah", 0.21, 0.28, (KX - 0.8, 3.4, 0.4 + 0.79), "dokumen1.png", rot=(-math.pi / 2, 0, 0))
    for k, (dx, rz) in enumerate(((-0.6, 0.0), (0.6, math.pi))):
        pass
    a2, b2, _ = RANGE["5b"]
    BL = T("PerwiraBelanda", (KX - 1.55, 3.4, 0.4 + 0.3), -math.pi / 2, kulit="#e8c0a0", baju="#5a6a4a", celana="#5a6a4a", rambut="#8a6a4a", topi="captain", warna_topi="#4a5a3e")
    pose(BL, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3, spine=(0.35, 0, 0), shR=(-1.05, 0.15, 0), elR=1.0)
    R4.kursi("kursi_bl", (KX - 1.7, 3.4, 0.4), rz=-math.pi / 2, kulit="#3a2a1e")
    for k in range(3):
        JP = Z.tentara(f"PerwiraJP{k}", (KX + 1.6 + (k % 2) * 0.35, 3.0 + k * 0.75, 0.4), -math.pi / 2, "jp", senjata=False, baju="#7a6e4a")
        pose(JP, 1, dur=1, overshoot=0, tahan=False, shL=(0.1, -0.1, 0), shR=(0.1, 0.1, 0))
    for k in range(4):                                        # pengawal di halaman
        Z.tentara(f"Pengawal{k}", (KX - 9 + k * 6, -6, 0), 0.0 if k % 2 else math.pi, "jp")
    tb, kain = _bendera_tiang_tinggi("tiang_nl", (KX + 4, -8, 0))
    a3, b3, _ = RANGE["5c"]
    kunci(kain, "location", [(1, (0, 0, 8.1)), (a3 + 10, (0, 0, 8.1)), (b3, (0, 0, 2.2))])
    # pesawat & hanggar lapangan udara di kejauhan
    for k in range(3):
        G(box(f"hanggar_k{k}", (30, 24, 10), (KX - 60 + k * 45, 120, 5), Z.mat_foto("seng_hanggar", "CorrugatedSteel005", 0.2, tint="#9a9a94", tint_kuat=0.7), bevel=0.5), 0.02)
    m_daun = mat("daun_tropis", "#3e6a2e", rough=0.85)
    for k in range(30):
        x, y = KX + rr.uniform(-120, 120), rr.uniform(20, 160)
        if abs(x - KX) < 12 and y < 30: continue
        cyl(f"btg_k{k}", 0.3, 5, (x, y, 2.5), mat("batang_k", "#4a3a2a"), r2=0.2, bevel=0)
        G(sphere(f"daun_k{k}", rr.uniform(3, 5), (x, y, 7), m_daun, scale=(1, 1, 0.8), seg=14), 0.008)
    # kamera
    cam("5a", (-34, -26, 3.2), (6, 16, 0.6), 24, keys_loc=[(1.0, (-29, -26, 3.2))], keys_tgt=[(1.0, (12, 16, 0.6))], goyang=0.002)
    cam("5b", (KX + 0.2, -2.6, 1.75), (KX + 0.2, 3.4, 1.2), 26, keys_loc=[(1.0, (KX + 0.1, -1.4, 1.7))], goyang=0.002)
    fb = empty("fokus_nl", (KX + 4, -8, 6))
    cam("5c", (KX + 1.0, -14.5, 1.0), (KX + 4.3, -8, 7.5), 40, keys_tgt=[(1.0, (KX + 4.3, -8, 3.0))], dof=(fb, 5.6), goyang=0.002)
