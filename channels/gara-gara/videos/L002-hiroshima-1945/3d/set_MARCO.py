"""Set MARCO — Jembatan Marco Polo (Lugou), dekat Beijing, Juli 1937.
2e  ekstra lebar dari tepi sungai → dorong ke satu singa batu di pagar jembatan; di belakangnya kilatan tembakan menembus kabut fajar.
2g  dari atas jembatan, tinggi: asap di banyak titik di pedesaan, barisan tentara panjang bergerak — perang melebar.
Jembatan sepanjang X (−70…70), lantai z=7, sungai di y∈(−60,60) z=0, tepi sungai berpasir + alang-alang.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.9, vinyet=0.4, hangat=0.08, hidup=0.26)
ZL = 7.0           # tinggi lantai jembatan
PJ = 140.0         # panjang
LB = 8.0           # lebar


def _singa(nama, loc, m, rz=0.0, s=1.0):
    """Singa batu kartun duduk di atas tiang pagar: badan, kepala besar, surai bergelombang, kaki depan, bola di bawah cakar."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz); root.scale = (s, s, s)
    G(sphere(nama + "_badan", 0.22, (0, 0.05, 0.22), m, scale=(0.9, 1.1, 1.0), parent=root, seg=16), 0.004)
    G(sphere(nama + "_surai", 0.2, (0, -0.06, 0.5), m, scale=(1.1, 0.9, 1.0), parent=root, seg=16), 0.004)
    for k in range(8):                                     # gumpal surai keriting
        a = k / 8 * 2 * math.pi
        sphere(f"{nama}_kr{k}", 0.06, (0.19 * math.cos(a), -0.06 + 0.05 * math.sin(a) * 0.3, 0.5 + 0.17 * math.sin(a)), m, parent=root, seg=8)
    G(sphere(nama + "_muka", 0.12, (0, -0.2, 0.47), m, scale=(1.0, 0.8, 0.9), parent=root, seg=14), 0.003)
    for sx in (-1, 1):
        G(cyl(f"{nama}_kaki{sx}", 0.05, 0.3, (sx * 0.1, -0.15, 0.15), m, parent=root, seg=8), 0.002)
        sphere(f"{nama}_mata{sx}", 0.022, (sx * 0.05, -0.3, 0.5), mat("mata_singa", "#2a2622", rough=0.6), parent=root, seg=8)
    G(sphere(nama + "_bola", 0.08, (0.12, -0.24, 0.07), m, parent=root, seg=10), 0.002)
    return root


def _jembatan(m_batu, m_lantai):
    n_lengkung = 11; L = PJ / n_lengkung
    root = empty("jembatan", (0, 0, 0))
    # badan lengkung: pilar + lengkung (torus setengah) + dinding samping
    for k in range(n_lengkung + 1):
        x = -PJ / 2 + k * L
        G(box(f"pilar{k}", (3.2, LB + 1.2, ZL - 0.4), (x, 0, (ZL - 0.4) / 2 - 0.6), m_batu, parent=root, bevel=0.1), 0.01)
        # pemecah arus runcing di hulu
        G(cyl(f"pemecah{k}", 1.6, ZL * 0.5, (x, -(LB / 2 + 1.2), ZL * 0.25 - 0.6), m_batu, parent=root, seg=3, bevel=0.05), 0.008)
    for k in range(n_lengkung):
        x = -PJ / 2 + (k + 0.5) * L
        r = (L - 3.2) / 2
        for sy in (-1, 1):
            # dinding di atas lengkung (spandrel) dengan lubang setengah lingkaran: kotak + torus tebal sebagai alur lengkung
            G(box(f"spandrel{k}{sy}", (L - 3.2, 0.8, ZL - r - 0.6 + 0.4), (x, sy * (LB / 2 + 0.2), ZL - (ZL - r - 0.6 + 0.4) / 2), m_batu, parent=root, bevel=0.05), 0.008)
            o = torus(f"lengkung{k}{sy}", r, 0.35, (x, sy * (LB / 2 + 0.55), r * 0.0 + (ZL - r - 0.6)), m_batu, rot=(math.pi / 2, 0, 0), parent=root, seg=32)
            G(o, 0.006)
        # langit-langit lengkung (setengah silinder dalam) — gelap
        cyl(f"rongga{k}", r, LB + 0.8, (x, 0, ZL - r - 0.6), mat("rongga", "#2a2a26", rough=0.9), rot=(math.pi / 2, 0, 0), parent=root, seg=24, bevel=0)
    # lantai batu + jalur kereta kuda (alur)
    G(box("lantai_jembatan", (PJ + 3.2, LB, 0.6), (0, 0, ZL - 0.3), m_lantai, parent=root, bevel=0.05), 0.0)
    # pagar: tiang batu dengan singa tiap ±2,6 m + panel batu berukir di antaranya
    m_pagar = Z.mat_foto("batu_pagar", "Concrete034", 1.0, tint="#b8b0a2", tint_kuat=0.45, kotor=0.6)
    singa = []
    nt = int(PJ / 2.6)
    for sy in (-1, 1):
        for k in range(nt + 1):
            x = -PJ / 2 + k * 2.6
            G(box(f"tiang_pagar{sy}{k}", (0.32, 0.32, 1.3), (x, sy * (LB / 2 - 0.2), ZL + 0.65), m_pagar, parent=root, bevel=0.03), 0.004)
            singa.append(_singa(f"singa{sy}_{k}", (x, sy * (LB / 2 - 0.2), ZL + 1.3), m_pagar, rz=(0 if sy < 0 else math.pi) + (k % 3 - 1) * 0.5, s=1.0))
            if k < nt:
                G(box(f"panel_pagar{sy}{k}", (2.25, 0.18, 0.75), (x + 1.3, sy * (LB / 2 - 0.2), ZL + 0.42), m_pagar, parent=root, bevel=0.03), 0.003)
                box(f"ukir{sy}{k}", (1.6, 0.2, 0.4), (x + 1.3, sy * (LB / 2 - 0.2), ZL + 0.42), mat("ukir_gelap", "#7a7468", rough=0.9), parent=root, bevel=0.02)
    return root, singa


def _prajurit_jauh(nama, loc, m_badan, m_topi, rz=0.0):
    """Siluet prajurit sederhana untuk jarak jauh (tanpa rig): badan, kepala, topi, senapan."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    cyl(nama + "_b", 0.22, 1.1, (0, 0, 0.95), m_badan, parent=root, seg=8, bevel=0)
    cyl(nama + "_k", 0.13, 0.9, (0, 0, 0.45), m_badan, r2=0.16, parent=root, seg=8, bevel=0)
    sphere(nama + "_h", 0.2, (0, 0, 1.7), mat("kulit_jauh", "#c9a07a"), parent=root, seg=10)
    sphere(nama + "_t", 0.21, (0, 0, 1.76), m_topi, parent=root, seg=10, cut=lambda c: c.z < 0.0)
    rod(nama + "_s", (0.18, 0.1, 0.9), (0.24, 0.12, 2.2), 0.02, mat("senapan_jauh", "#2a2420"), parent=root)
    return root


def bangun():
    rr = random.Random(37)
    Z.langit_nishita("pagi", kuat=1.6)
    matahari("mentari", 3.4, "#ffd8ac", (math.radians(74), 0, math.radians(-60)), sudut=0.03)
    m_batu = Z.mat_foto("batu_jembatan", "Concrete034", 0.6, tint="#a49c8e", tint_kuat=0.45, kotor=0.6, kotor_bawah=0.9, lumut=0.25)
    m_lantai = Z.mat_foto("lantai_batu", "PavingStones138", 0.8, tint="#8a8478", tint_kuat=0.5, kotor=0.5)
    jb, singa = _jembatan(m_batu, m_lantai)
    # sungai Yongding (keruh, tenang) + tepi berpasir + alang-alang
    LT.laut("sungai", pusat=(0, 0), spasial=40, ulang=6, resolusi=9, warna="#4a5048", warna_jauh="#454a42", tinggi=0.08, angin=3, z=0.0)
    for sy in (-1, 1):
        pass
    Z.tanah("tepi", (900, 600), loc=(0, 0, 0.6), aid="Ground054", tint="#8a7e64", kuat=0.5, skala=0.2)
    bpy.data.objects["tepi"].location.z = 0.45
    # tanah tepi hanya di ujung-ujung (sungai di tengah): dua tanggul miring di x=±80
    for sx in (-1, 1):
        G(box(f"tanggul{sx}", (3000, 4000, ZL), (sx * (PJ / 2 - 1.6 + 1500), 1000, ZL / 2 - 0.6), Z.mat_foto("tanggul_m", "Ground054", 0.08, tint="#7a7a52", tint_kuat=0.6), bevel=0.0), 0.0)
    # petak ladang (sorgum hijau, gandum kuning, tanah bajak) + pohon di pematang — pedesaan Hebei
    warna_ladang = ["#6a7a3a", "#8a8a42", "#a89a58", "#7a6a4a", "#5a6a34"]
    m_ladang = [Z.mat_foto(f"ladang{i}", "Ground054", 0.15, tint=c, tint_kuat=0.75) for i, c in enumerate(warna_ladang)]
    for i in range(14):
        for j in range(16):
            x = PJ / 2 + 14 + i * 26; y = -150 + j * 30
            if abs((x - 105) * math.cos(math.atan2(80, 360)) - (y - 170) * math.sin(math.atan2(80, 360))) < 9: continue
            box(f"petak{i}_{j}", (24, 28, 0.08), (x, y, ZL - 0.6 + 0.04), m_ladang[(i * 7 + j * 3) % 5], rot=(0, 0, 0.02 * ((i + j) % 3 - 1)), bevel=0)
    m_pohon = mat("daun_desa", "#4a5a2e", rough=0.85)
    for k in range(160):
        x = PJ / 2 + 10 + rr.uniform(0, 380); y = rr.uniform(-160, 340)
        r_ = rr.uniform(2.2, 3.6)
        cyl(f"btg_desa{k}", 0.3, 3.0, (x, y, ZL - 0.6 + 1.5), mat("batang_desa", "#3a2e22"), r2=0.2, seg=6, bevel=0)
        G(sphere(f"pohon_desa{k}", r_, (x, y, ZL - 0.6 + 2.6 + r_ * 0.9), m_pohon, scale=(1, 1, 1.15), seg=14), 0.01)
    for k in range(12):                                     # perbukitan Barat di cakrawala
        G(sphere(f"bukit_jauh{k}", rr.uniform(250, 420), (rr.uniform(500, 1400), rr.uniform(600, 1600), -120), mat("bukit_jauh", "#7a8278", rough=0.95),
                 scale=(1.8, 1.0, 0.45), seg=24), 0.0)
    bpy.data.objects["tepi"].hide_render = True
    # gosong pasir di tengah sungai (tempat kamera 2e) + alang-alang depan
    G(sphere("gosong", 1.0, (-30, -34, -1.2), Z.mat_foto("pasir_gosong", "Ground054", 0.4, tint="#9a8e70", tint_kuat=0.55), scale=(26, 12, 2.0), seg=32), 0.0)
    Z.rumput("alang", (-30, -32, 0.5), (34, 10), n=520, tinggi=(0.6, 1.6), warna=("#8a8048", "#6a6a38", "#a8985a"), seed=8)
    # pohon willow di ujung barat & kampung kecil (tembok abu) di ujung timur
    m_daun = mat("daun_willow", "#5a6a3a", rough=0.85); m_btg = mat("batang_willow", "#3e3226", rough=0.8)
    for k in range(10):
        x, y = rr.uniform(-110, -80), rr.uniform(-40, 30)
        cyl(f"willow_b{k}", 0.35, 7, (x, y, ZL + 3), m_btg, r2=0.2, bevel=0)
        G(sphere(f"willow_d{k}", 3.2, (x, y, ZL + 8), m_daun, scale=(1, 1, 1.3), seg=16), 0.01)
    for k in range(6):
        Z.rumah_bata(f"kampung{k}", (90 + (k % 3) * 11, -20 + (k // 3) * 14, ZL - 0.6), 9, 6, 3.2, rz=rr.uniform(-0.1, 0.1))
    # tembok kota Wanping (benteng bata abu) di ujung timur
    G(box("tembok_wanping", (6, 120, 9), (120, 30, ZL - 0.6 + 4.5), Z.mat_foto("bata_wanping", "Bricks097", 1.6, tint="#6a6a64", tint_kuat=0.8, kotor=0.5), bevel=0.1), 0.01)
    for k in range(20):
        box(f"merlon{k}", (6.2, 2.0, 1.2), (120, -28 + k * 6, ZL - 0.6 + 9.6), Z.mat_foto("bata_wanping", "Bricks097", 0.6), bevel=0.05)
    # kabut fajar di atas sungai
    Z.kabut("kabut_sungai", (520, 520, 22), (0, 60, 6), kepadatan=0.006, warna="#f0e6da", anis=0.5)
    # prajurit di kedua ujung (siluet; Tiongkok di timur, Jepang di barat)
    m_jp = mat("seragam_jauh_jp", "#8a7d55"); m_cn = mat("seragam_jauh_cn", "#5f6a72")
    for k in range(10):
        _prajurit_jauh(f"jp_jauh{k}", (-62 + (k % 5) * 1.4, -2 + (k // 5) * 1.6, ZL), m_jp, m_jp, rz=-math.pi / 2)
        _prajurit_jauh(f"cn_jauh{k}", (60 - (k % 5) * 1.4, -2 + (k // 5) * 1.6, ZL), m_cn, m_cn, rz=math.pi / 2)
    # kilatan tembakan menembus kabut (2e, paruh akhir): kilat kecil + lampu titik berkedip di ujung barat & timur
    a, b, _ = RANGE["2e"]
    kil = mat("kilat_tembak", "#000000", emit="#ffd27a", strength=40)
    for k in range(14):
        x = rr.choice((-1, 1)) * rr.uniform(52, 66); y = rr.uniform(-3, 3); z = ZL + 1.5
        o = sphere(f"kilat{k}", 0.25, (x, y, z), kil, scale=(1.8, 0.6, 0.6), seg=8)
        l = lampu(f"kilat_L{k}", "POINT", 0, "#ffc070", (x, y, z), ukuran=0.2)
        f = int(a + (b - a) * (0.45 + 0.5 * k / 14)) + rr.randint(-6, 6)
        tampak(o, 1, False); tampak(o, f, True); tampak(o, f + 2, False)
        kunci(l.data, "energy", [(f - 1, 0), (f, 6000), (f + 3, 0)], "CONSTANT")
    # 2g: pedesaan berasap & barisan panjang tentara di jalan tanah
    a2, b2, _ = RANGE["2g"]
    ZD = ZL - 0.6                                           # permukaan daratan
    for k, (x, y) in enumerate(((150, 160), (130, 380), (320, 200), (260, 40), (90, 520), (230, 330))):
        PK.asap_terus(f"asap_desa{k}", (x, y, ZD + 1), a2, b2, tiap=7, skala=7.5, seed=k + 11, naik=9, lebar=3,
                      warna=("#3e3a36", "#55504a", "#2e2b28"), pijar=False, lembut=True, garis_asap=False)
        for j in range(3):                                  # rumah terbakar di kaki asap
            Z.rumah_bata(f"rumah_desa{k}_{j}", (x + j * 10 - 10, y - 8 + (j % 2) * 6, ZD), 8, 6, 3.0, rz=rr.uniform(-0.2, 0.2))
    sud = math.atan2(80, 360)
    box("jalan_desa", (8, 600, 0.05), (105, 170, ZD + 0.03), Z.mat_foto("jalan_desa_m", "Ground054", 0.3, tint="#6a5a3e", tint_kuat=0.6), rot=(0, 0, -sud), bevel=0)
    barisan = empty("barisan", (0, 0, 0))
    for k in range(90):
        t = -150 + k * 2.6
        x = 105 + math.sin(sud) * t; y = 170 + math.cos(sud) * t
        p = _prajurit_jauh(f"brs{k}", (x + (k % 2) * 1.2, y, ZD), m_jp, m_jp, rz=math.pi - sud)
        p.parent = barisan
    kunci(barisan, "location", [(a2, (0, 0, 0)), (b2, (math.sin(sud) * 12, math.cos(sud) * 12, 0))], "LINEAR")
    for k in range(4):
        tr = Z.truk_tua(f"truk_brs{k}", (105 + math.sin(sud) * (60 + k * 14) - 4, 170 + math.cos(sud) * (60 + k * 14), ZD), rz=math.pi - sud)
        tr.parent = barisan
    for o in list(bpy.data.objects):
        if o.name.startswith(("brs", "asap_desa", "jalan_desa")): pass
    # kamera
    singa_target = bpy.data.objects["singa-1_22"].matrix_world.translation.copy() if "singa-1_22" in bpy.data.objects else Vector((-2.8, -3.8, ZL + 1.6))
    fokus = empty("fokus_singa", (-2.4, -3.8, ZL + 1.8))
    cam("2e", (-46, -44, 1.6), (-4, 0, ZL + 0.5), 24, keys_loc=[(0.5, (-30, -26, 3.2)), (1.0, (-4.0, -8.6, ZL + 2.0))],
        keys_tgt=[(0.5, (-6, -2, ZL + 1.0)), (1.0, (-2.4, -3.8, ZL + 1.8))], keys_lens=[(0.5, 30), (1.0, 50)], dof=(fokus, 4.0), goyang=0.002)
    cam("2g", (64, 4.0, ZL + 22), (118, 150, ZL), 26, keys_loc=[(1.0, (64, 4.0, ZL + 32))], keys_tgt=[(1.0, (125, 170, ZL + 2))], goyang=0.002)
