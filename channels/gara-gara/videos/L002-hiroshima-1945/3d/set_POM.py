"""Set POM — perumpamaan: motor besar retro (tangki merah-putih, stiker JEPANG) & pom bensin tua berpapan AMERIKA. Siang terang, pedesaan.
3c  motor ngebut di jalan pedesaan (kamera ikut di samping), berhenti di pom; tangan petugas memegang selang pompa → dorong ke selang & papan.
3h  sangat dekat jarum bensin di tangki → turun cepat ke E; kamera mundur: motor tersendat, batuk asap, mogok di tengah jalan.
Jalan sepanjang X (y=0), pom di x=0, y=+4.5.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import pustaka as PK

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2, vinyet=0.3, hangat=0.05, hidup=0.34)


def _roda(nama, r, parent, loc):
    w = empty(nama, loc, parent)
    G(torus(nama + "_ban", r - 0.05, 0.055, (0, 0, 0), mat("ban_motor", "#1a1a1a", rough=0.8), rot=(math.pi / 2, 0, 0), parent=w, seg=40), 0.003)
    krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15)
    torus(nama + "_velg", r - 0.1, 0.012, (0, 0, 0), krom, rot=(math.pi / 2, 0, 0), parent=w, seg=40)
    for k in range(12):
        a = k / 12 * math.pi
        rod(f"{nama}_jari{k}", (math.cos(a) * (r - 0.1), 0, math.sin(a) * (r - 0.1)), (-math.cos(a) * (r - 0.1), 0, -math.sin(a) * (r - 0.1)), 0.004, krom, parent=w, seg=4)
    cyl(nama + "_hub", 0.05, 0.12, (0, 0, 0), krom, rot=(math.pi / 2, 0, 0), parent=w, seg=16)
    return w


def motor(nama, loc):
    """Motor besar gaya 1940-an menghadap +X: tangki tetes air merah-putih, jok kulit, spakbor dalam, lampu bulat, mesin V, knalpot krom."""
    root = empty(nama, loc)
    merah = mat("cat_motor", "#b22a22", rough=0.25, metal=0.2); putih = mat("cat_motor_putih", "#efeae0", rough=0.25)
    krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15); hitam = mat("rangka_motor", "#1e1e20", metal=0.4, rough=0.35)
    R = 0.34
    rb = _roda(nama + "_rb", R, root, (-0.72, 0, R)); rd = _roda(nama + "_rd", R, root, (0.72, 0, R))
    for p0, p1 in (((-0.72, 0, R), (-0.1, 0, 0.42)), ((-0.1, 0, 0.42), (0.45, 0, 0.82)), ((-0.72, 0, R), (-0.25, 0, 0.8)),
                   ((-0.25, 0, 0.8), (0.45, 0, 0.88)), ((-0.1, 0, 0.42), (-0.25, 0, 0.8))):
        rod(f"{nama}_rgk{p0}{p1}", p0, p1, 0.022, hitam, parent=root, seg=10)
    for sy in (-0.07, 0.07):                                  # garpu depan
        rod(f"{nama}_garpu{sy}", (0.72, sy, R), (0.5, sy, 0.98), 0.02, krom, parent=root, seg=10)
    tk = G(sphere(nama + "_tangki", 0.2, (0.12, 0, 0.92), merah, scale=(1.55, 0.72, 0.62), parent=root, seg=32), 0.004)
    G(sphere(nama + "_tangki_ptih", 0.201, (0.12, 0, 0.92), putih, scale=(1.4, 0.73, 0.4), parent=root, seg=32, cut=lambda c: c.z > 0.03 or c.z < -0.12), 0.003)
    for sy in (-1, 1):
        bidang(f"{nama}_stiker{sy}", 0.17, 0.063, (0.1, sy * 0.147, 0.92), mat_gambar("stiker_jepang_m", tekstur("stiker_jepang.png"), rough=0.4, alpha=True),
               rot=(0, 0, 0 if sy < 0 else math.pi), parent=root)
    jar = cyl(nama + "_jarum_muka", 0.055, 0.012, (0.02, 0, 1.06), mat_gambar("jarum_bensin_m", tekstur("jarum_bensin.png"), rough=0.3), parent=root, seg=32)
    uv = jar.data.uv_layers.new()
    for i, lp in enumerate(jar.data.loops):
        v = jar.data.vertices[lp.vertex_index].co; uv.data[i].uv = (0.5 + v.y / 0.11, 0.5 - v.x / 0.11)          # terbaca dari kamera di depan-atas tangki (3h)
    torus(nama + "_jarum_bingkai", 0.057, 0.006, (0.02, 0, 1.066), krom, parent=root, seg=32)
    jarum = empty(nama + "_jarum", (0.02, 0, 1.069), root)
    box(nama + "_jarum_b", (0.045, 0.004, 0.002), (0.02, 0, 0), mat("jarum_merah", "#c01e1e", emit="#c01e1e", strength=0.5), parent=jarum, bevel=0)
    G(box(nama + "_jok", (0.42, 0.24, 0.08), (-0.32, 0, 0.88), mat_textured("jok_kulit", "#4a2c1a", "#2e1a10", "cloth", 20, rough=0.5), parent=root, bevel=0.04), 0.003)
    for sx, x in (("b", -0.72), ("d", 0.72)):
        sp = sphere(f"{nama}_spakbor{sx}", R + 0.07, (x, 0, R), merah, scale=(1, 0.3, 1), parent=root, seg=32,
                    cut=(lambda c: c.z < 0.02 or c.x > 0.15) if sx == "b" else (lambda c: c.z < 0.0 or c.x < -0.25))
        G(sp, 0.003)
    G(box(nama + "_mesin", (0.32, 0.2, 0.26), (-0.05, 0, 0.5), mat("mesin", "#6a6e72", metal=0.7, rough=0.35), parent=root, bevel=0.03), 0.003)
    for k, rx in enumerate((-0.45, 0.45)):                    # silinder V
        G(cyl(f"{nama}_silinder{k}", 0.07, 0.24, (-0.05 + rx * 0.2, 0, 0.7), krom, rot=(0, rx, 0), parent=root, seg=16), 0.002)
        for j in range(4):
            torus(f"{nama}_sirip{k}{j}", 0.085, 0.008, (-0.05 + rx * 0.2 + math.sin(rx) * (j * 0.04 - 0.06), 0, 0.7 + math.cos(rx) * (j * 0.04 - 0.06)),
                  hitam, rot=(0, rx, 0), parent=root)
    rod(nama + "_knalpot", (0.1, -0.14, 0.45), (-0.95, -0.16, 0.38), 0.035, krom, parent=root, seg=14)
    G(cyl(nama + "_ujung_knalpot", 0.045, 0.25, (-1.0, -0.16, 0.38), krom, rot=(0, math.pi / 2, 0), parent=root, seg=14), 0.002)
    G(sphere(nama + "_lampu", 0.1, (0.62, 0, 1.0), krom, scale=(0.8, 1, 1), parent=root, seg=20), 0.002)
    cyl(nama + "_kaca_lampu", 0.08, 0.01, (0.7, 0, 1.0), mat("kaca_lampu", "#f8f0d8", emit="#fff4d8", strength=1.5), rot=(0, math.pi / 2, 0), parent=root, seg=20)
    rod(nama + "_setang", (0.45, -0.38, 1.12), (0.45, 0.38, 1.12), 0.016, krom, parent=root)
    for sy in (-1, 1):
        G(cyl(f"{nama}_grip{sy}", 0.022, 0.12, (0.43, sy * 0.38, 1.12), hitam, rot=(math.pi / 2, 0, 0), parent=root, seg=10), 0.002)
    return dict(root=root, roda=(rb, rd), jarum=jarum, tangki=tk)


def pompa(nama, loc, rz=0.0):
    """Pompa bensin 1940-an: badan tinggi bulat-sudut, bola kaca bercahaya di puncak, jendela angka, selang hitam, papan AMERIKA."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    cat = mat("cat_pompa", "#c62a22", rough=0.35, metal=0.1); krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15)
    G(box(nama + "_badan", (0.55, 0.45, 1.6), (0, 0, 0.8), cat, parent=root, bevel=0.12), 0.005)
    G(box(nama + "_kaki", (0.7, 0.6, 0.12), (0, 0, 0.06), mat("beton_pompa", "#8a8680"), parent=root, bevel=0.02), 0.003)
    box(nama + "_jendela", (0.34, 0.02, 0.26), (0, -0.23, 1.2), mat("muka_angka", "#ece6d6", emit="#fff6e0", strength=0.2), parent=root, bevel=0.01)
    for k in range(3):
        box(f"{nama}_angka{k}", (0.06, 0.025, 0.08), (-0.1 + k * 0.1, -0.235, 1.22), mat("angka_hitam", "#1a1a1a"), parent=root, bevel=0.005)
    G(sphere(nama + "_bola", 0.2, (0, 0, 1.85), mat("bola_kaca", "#f4ece0", emit="#fff1d0", strength=1.2, rough=0.2), scale=(1, 1, 0.85), parent=root, seg=24), 0.003)
    torus(nama + "_cincin", 0.17, 0.02, (0, 0, 1.68), krom, parent=root)
    bidang(nama + "_papan", 0.48, 0.16, (0, -0.232, 0.72), mat_gambar("papan_amerika_m", tekstur("papan_amerika.png"), rough=0.4), parent=root)
    cyl(nama + "_gantung", 0.04, 0.2, (0.3, 0, 1.1), krom, rot=(0, math.pi / 2, 0), parent=root)
    return root


def bangun():
    rr = random.Random(51)
    Z.langit_nishita("siang", kuat=1.5)
    matahari("mentari", 4.2, "#fff2dc", (math.radians(42), 0, math.radians(-30)), sudut=0.02)
    Z.tanah("padang", (1600, 1600), aid="Ground054", tint="#7a8a4a", kuat=0.6, skala=0.12)
    box("jalan", (1600, 6.0, 0.06), (0, 0, 0.03), Z.mat_foto("aspal_desa", "Asphalt031", 0.3, tint="#5a5856", tint_kuat=0.6, kotor=0.4), bevel=0)
    for k in range(200):                                       # garis tengah putus-putus
        box(f"marka{k}", (2.0, 0.12, 0.005), (-800 + k * 8, 0, 0.065), mat("marka", "#e8e0c8", rough=0.6), bevel=0)
    # rumput tepi jalan (LD), pagar kayu, tiang telegraf, pohon, bukit
    Z.rumput("rumput_tepi", (-40, -4.5, 0), (120, 2.5), n=1100, tinggi=(0.2, 0.6), warna=("#7a8a3a", "#6a7a32", "#9a9a4a"), seed=3)
    Z.rumput("rumput_tepi2", (-40, 4.8, 0), (120, 2.0), n=700, tinggi=(0.2, 0.5), warna=("#7a8a3a", "#6a7a32", "#9a9a4a"), seed=4,
             hindari=lambda x, y: -8 < x < 10)
    kayu = Z.mat_foto("pagar_kayu", "Planks037A", 1.0, tint="#8a7a62", tint_kuat=0.5)
    for k in range(80):
        x = -150 + k * 3.0
        if -10 < x < 12: continue
        box(f"pagar_t{k}", (0.12, 0.12, 1.2), (x, -7.0, 0.6), kayu, bevel=0.01)
        box(f"pagar_p{k}", (3.0, 0.05, 0.12), (x + 1.5, -7.0, 0.9), kayu, bevel=0.005)
    m_tiang = Z.mat_foto("tiang_kayu", "Planks037A", 1.0, tint="#4a3a2a", tint_kuat=0.5)
    ujung = []
    for k in range(10):
        r, pts = Z.tiang_listrik(f"tiang{k}", (-160 + k * 35, 7.5, 0), m_tiang, tinggi=7.0); ujung.append(pts)
    for k in range(9):
        for j in range(3):
            Z.kabel(f"kbl{k}_{j}", ujung[k][j], ujung[k + 1][j], kendur=0.6, r=0.01)
    m_daun = mat("daun_pom", "#4a6a2e", rough=0.85); m_btg = mat("batang_pom", "#3a2e22")
    for k in range(40):
        x, y = rr.uniform(-200, 120), rr.choice((-1, 1)) * rr.uniform(14, 60)
        cyl(f"pohon_b{k}", 0.3, 4, (x, y, 2), m_btg, r2=0.18, bevel=0)
        G(sphere(f"pohon_d{k}", rr.uniform(2.4, 3.6), (x, y, 5.2), m_daun, scale=(1, 1, 1.1), seg=16), 0.008)
    for k in range(8):
        G(sphere(f"bukit{k}", rr.uniform(150, 260), (rr.uniform(-600, 600), rr.choice((-1, 1)) * rr.uniform(400, 700), -80),
                 mat("bukit_pom", "#6a8a5a", rough=0.95), scale=(1.8, 1.0, 0.5), seg=24), 0.0)
    # pom bensin tua: bangunan kecil, kanopi, dua pompa, papan
    G(box("pom_bangunan", (6, 4, 3.2), (2, 11, 1.6), Z.mat_foto("plester_pom", "PaintedPlaster017", 0.6, tint="#e8e0cc", tint_kuat=0.5, kotor=0.4), bevel=0.05), 0.008)
    G(box("pom_kanopi", (9, 6, 0.25), (1, 6.0, 3.6), mat("kanopi", "#efe8d8", rough=0.5), bevel=0.04), 0.006)
    box("pom_kanopi_list", (9.05, 6.05, 0.1), (1, 6.0, 3.47), mat("list_merah", "#b22a22"), bevel=0.01)
    for sx in (-1, 1):
        G(cyl(f"pom_tiang{sx}", 0.14, 3.5, (1 + sx * 3.8, 3.4, 1.75), mat("tiang_pom", "#e8e2d4"), seg=16), 0.004)
    box("pom_pulau", (5, 1.2, 0.18), (0, 4.6, 0.09), mat("beton_pulau", "#a8a49c"), bevel=0.03)
    P1 = pompa("pompa1", (-0.9, 4.6, 0.18)); pompa("pompa2", (1.4, 4.6, 0.18))
    box("pom_pintu", (1.0, 0.06, 2.1), (1, 8.97, 1.05), mat("pintu_hijau", "#2e5a3e"), bevel=0.01)
    box("pom_jendela", (1.8, 0.06, 1.0), (3.2, 8.97, 1.7), mat("kaca_pom", "#3a4a50", rough=0.1), bevel=0)
    for k in range(4):                                         # kaleng oli & ban bekas
        G(cyl(f"kaleng{k}", 0.15, 0.3, (4.2 + k * 0.35, 8.6, 0.15), mat(f"kaleng{k}", ("#2a5a8a", "#c62a22", "#e8c23a", "#2a5a8a")[k], metal=0.5), seg=14), 0.002)
    for k in range(3):
        G(torus(f"ban_bekas{k}", 0.3, 0.1, (-2.5, 8.4, 0.1 + k * 0.2), mat("ban_motor", "#1a1a1a", rough=0.8)), 0.003)
    # motor: 3c melaju dari barat ke pom, 3h mogok di jalan
    a, b, _ = RANGE["3c"]; a2, b2, _ = RANGE["3h"]
    MT = motor("motor", (0, 0, 0))
    m_end = a + int((b - a) * 0.55)
    kunci(MT["root"], "location", [(1, (-90, -1.5, 0.06)), (a, (-90, -1.5, 0.06)), (m_end, (-0.6, 2.8, 0.06)),
                                   (a2 - 1, (-30, -1.5, 0.06)), (a2 + int((b2 - a2) * 0.35), (-30, -1.5, 0.06)), (a2 + int((b2 - a2) * 0.8), (-24, -1.5, 0.06))])
    kunci(MT["root"], "rotation_euler", [(a, (0, 0, 0)), (m_end - 25, (0, 0, 0)), (m_end, (0, 0, 0.35)), (a2 - 1, (0, 0, 0.35)), (a2, (0, 0, 0))], "CONSTANT")
    for w in MT["roda"]:                                        # putaran roda mengikuti jarak (r=0,34 m)
        kunci(w, "rotation_euler", [(a, (0, 0, 0)), (m_end, (0, 89.4 / 0.34 * 0.8, 0)), (a2, (0, 0, 0)), (a2 + int((b2 - a2) * 0.75), (0, 6 / 0.34, 0))])
    # pengendara (kartun, kacamata di dahi) duduk; tidak terlihat di 3h close-up? (ikut motor)
    RD = T("Pengendara", (-0.3, 0, 0.42), -math.pi / 2, kulit="#c9a07a", baju="#5a3a22", celana="#3a3a40", rambut="#1a1410", tinggi=0.9)
    RD["root"].parent = MT["root"]
    pose(RD, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.2, 0.2, 0), hipR=(-1.2, -0.2, 0), knL=1.4, knR=1.4, spine=(0.35, 0, 0),
         shL=(-1.1, 0.1, 0), shR=(-1.1, -0.1, 0), elL=0.3, elR=0.3, tinggi=-0.35)
    h = RD["head"]
    for sx in (-1, 1):
        torus(f"kcm_rd{sx}", 0.07, 0.018, (sx * 0.12, -0.27, 0.2), mat("logam_kcm", "#4a4a48", metal=0.7), rot=(math.pi / 2 - 0.6, 0, 0), parent=h)
    # 3c: petugas pom memegang selang (tangan + nosel) ke tangki
    PT = T("Petugas", (0.7, 3.5, 0.18), math.pi * 0.75, kulit="#d8b090", baju="#e8e4da", celana="#2a3a5a", topi="captain", warna_topi="#2a3a5a")
    pose(PT, m_end + 5, dur=14, shR=(-1.2, 0.2, 0), elR=0.5, spine=(0.2, 0, 0))
    nosel = empty("nosel", (0, 0, 0))
    G(cyl("nosel_b", 0.03, 0.22, (0, 0, 0), mat("krom", "#d8dcdf", metal=0.95, rough=0.15), rot=(0, math.pi / 2, 0), parent=nosel, seg=12), 0.002)
    scn.frame_set(m_end + 20); bpy.context.view_layer.update(); pegang(PT, "R", nosel)
    selang = Z.kabel("selang", Vector((-0.6, 4.6, 1.3)), Vector((0.2, 3.6, 1.0)), kendur=0.5, r=0.025, m=mat("selang_hitam", "#151515", rough=0.6))
    # 3h: jarum turun ke E, lalu motor batuk asap & mogok
    kunci(MT["jarum"], "rotation_euler", [(1, (0, 0, math.radians(48))), (a2 + 8, (0, 0, math.radians(48))), (a2 + int((b2 - a2) * 0.35), (0, 0, math.radians(296)))])
    puf = a2 + int((b2 - a2) * 0.55)
    for k in range(3):
        PK.asap_terus(f"batuk{k}", (-25.2, -1.66, 0.44), puf + k * 18, puf + k * 18 + 10, tiap=4, skala=0.14, seed=k + 2, naik=1.5, lebar=0.6,
                      warna=("#4a4642", "#6a6660", "#3a3632"), pijar=False, lembut=True, garis_asap=False)
    # kamera
    cam("3c", (-88, -6.5, 1.0), (-88, 0, 0.8), 35, keys_loc=[(0.5, (-8, -6.5, 1.0)), (0.62, (-2.5, -1.2, 1.4)), (1.0, (-0.4, 1.9, 1.3))],
        keys_tgt=[(0.5, (-5, 0, 0.8)), (0.62, (-0.6, 2.8, 0.9)), (1.0, (-0.9, 4.4, 0.9))], keys_lens=[(0.55, 35), (1.0, 50)], goyang=0.002)
    fokus = empty("fokus_jarum", (0, 0, 0)); fokus.parent = MT["root"]; fokus.location = (0.02, 0, 1.07)
    cam("3h", (-29.7, -1.5, 1.45), (-29.98, -1.5, 1.07), 60, keys_loc=[(0.35, (-29.7, -1.5, 1.45)), (0.6, (-26.5, -5.5, 1.5)), (1.0, (-23, -7.5, 1.5))],
        keys_tgt=[(0.35, (-29.98, -1.5, 1.07)), (0.6, (-28.5, -1.5, 0.8)), (1.0, (-24.3, -1.5, 0.7))], keys_lens=[(0.35, 60), (0.75, 35)], dof=(fokus, 5.6), goyang=0.002)
