"""Set PETA — meja peta di ruang kerja gelap 1940-an (lampu meja hijau). Dua lembar peta: Asia Timur (kiri) & Pasifik (kanan).
2h  label JEPANG·JERMAN·ITALIA diikat pita; panah kayu Jepang didorong turun ke Indocina, berhenti di label VIETNAM.
2j  kamera menyusur Pasifik ke pantai Amerika; pion kapal berbendera AS.
3j  dua tangan: panah ditarik mundur dari Tiongkok, ATAU panah baru diarahkan ke selatan (MUNDUR? · CARI MINYAK?).
3k  kamera turun ke Hindia Belanda: menara minyak mini menyala di Sumatra & Kalimantan.
3l  deretan kapal perang mini AS di Hawaii menghadang panah Jepang.
Meja z=0.9 (permukaan). Utara = +Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.5, hangat=0.08, hidup=0.26)
ZM = 0.9
A_W, A_H, A_C = 1.5, 1.5 * 3073 / 3000, Vector((-0.9, 0.0))
P_W, P_H, P_C = 2.6, 2.6 * 1688 / 3600, Vector((1.25, 0.1))


def asia(lon, lat, z=0.0):
    return Vector((A_C.x + ((lon - 88) / 64 - 0.5) * A_W, A_C.y + ((lat + 12) / 62 - 0.5) * A_H, ZM + 0.002 + z))


def pas(lon, lat, z=0.0):
    if lon < -30: lon += 360
    return Vector((P_C.x + ((lon - 100) / 150 - 0.5) * P_W, P_C.y + ((lat + 10) / 65 - 0.5) * P_H, ZM + 0.002 + z))


def panah(nama, L, warna, m=None):
    """Panah kayu bercat (akar di ekor, menunjuk +X lokal), tebal 1,2 cm."""
    root = empty(nama, (0, 0, 0))
    m = m or mat(f"{nama}_cat", warna, rough=0.45)
    G(box(nama + "_batang", (L - 0.07, 0.028, 0.012), ((L - 0.07) / 2, 0, 0.006), m, parent=root, bevel=0.003), 0.0015)
    G(cyl(nama + "_kepala", 0.05, 0.012, (L - 0.05, 0, 0.006), m, seg=3, parent=root, bevel=0.002), 0.0015)
    return root


def tangan(nama, lengan_dari, ujung, warna_jas="#2e3038", tunjuk=True):
    """Lengan berjas + tangan kartun dari luar bingkai menuju `ujung` (ujung jari). Kembalikan root (bisa dianimasikan)."""
    a, b = Vector(lengan_dari), Vector(ujung); d = (b - a).normalized()
    root = empty(nama, tuple(b))
    rz = math.atan2(d.y, d.x); ry = -math.asin(max(-1, min(1, d.z)))
    root.rotation_euler = (0, ry, rz)
    L = (b - a).length
    jas = mat(f"jas_{warna_jas}", warna_jas, rough=0.7); kulit = mat("kulit_tangan", "#d2a27a", rough=0.55)
    G(cyl(nama + "_lengan", 0.045, L - 0.12, (-(L - 0.12) / 2 - 0.12, 0, 0), jas, rot=(0, math.pi / 2, 0), parent=root, seg=16), 0.002)
    torus(nama + "_manset", 0.04, 0.008, (-0.125, 0, 0), mat("manset", "#e8e4da"), rot=(0, math.pi / 2, 0), parent=root)
    G(sphere(nama + "_telapak", 0.045, (-0.075, 0, 0), kulit, scale=(1.1, 0.95, 0.6), parent=root, seg=16), 0.0015)
    if tunjuk:
        G(cyl(nama + "_jari", 0.011, 0.07, (-0.03, 0, 0.004), kulit, rot=(0, math.pi / 2, 0), parent=root, seg=10), 0.001)
        sphere(nama + "_jempol", 0.014, (-0.07, 0.04, 0.0), kulit, scale=(1.6, 1, 1), parent=root, seg=10)
    else:
        for k in range(4):
            G(cyl(f"{nama}_jari{k}", 0.01, 0.05, (-0.03, -0.027 + k * 0.018, -0.004), kulit, rot=(0, math.pi / 2, 0), parent=root, seg=8), 0.001)
    return root


def label(nama, gambar, loc, lebar, rz=0.0, z=0.0):
    im = bpy.data.images.load(tekstur(gambar), check_existing=True); w, h = im.size
    return Z.kertas_gambar(nama, lebar, lebar * h / w, (loc[0], loc[1], ZM + 0.003 + z), gambar, rot=(-math.pi / 2, 0, rz))


def menara_minyak(nama, loc, f0, f1, seed=1):
    """Menara bor minyak mini (kisi kawat) + nyala api kecil berkedip di puncak."""
    root = empty(nama, tuple(loc)); h = 0.13; w = 0.035
    m = mat("kawat_menara", "#3a3632", metal=0.6, rough=0.4)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(f"{nama}_k{sx}{sy}", (sx * w, sy * w, 0), (sx * 0.008, sy * 0.008, h), 0.0025, m, parent=root, seg=4)
    for k in range(4):
        z = 0.025 + k * 0.028; ww = w - (w - 0.008) * z / h
        for (x0, y0, x1, y1) in ((-ww, -ww, ww, -ww), (ww, -ww, ww, ww), (ww, ww, -ww, ww), (-ww, ww, -ww, -ww)):
            rod(f"{nama}_s{k}{x0}{y0}", (x0, y0, z), (x1, y1, z), 0.0015, m, parent=root, seg=4)
    api = sphere(nama + "_api", 0.012, (0, 0, h + 0.012), mat("api_menara", "#000000", emit="#ff9a30", strength=10), scale=(1, 1, 1.6), parent=root, seg=10)
    l = lampu(nama + "_L", "POINT", 1.5, "#ff9a40", (0, 0, h + 0.03), ukuran=0.01, parent=root)
    rr = random.Random(seed); keys = []
    for f in range(f0, f1, 4):
        keys.append((f, rr.uniform(1.0, 2.2)))
    kunci(l.data, "energy", keys)
    kunci(api, "scale", [(f, (1, 1, 1.3 + v * 0.3)) for f, v in keys])
    return root


def kapal_mini(nama, loc, rz=0.0, bendera=False):
    """Pion kapal perang mini (timah abu) ±16 cm: lambung runcing, anjungan, dua menara meriam, tiang; bendera AS opsional."""
    root = empty(nama, tuple(loc)); root.rotation_euler = (0, 0, rz)
    m = mat("timah_kapal", "#a8aeb4", metal=0.3, rough=0.45); g = mat("timah_gelap", "#70767c", metal=0.3, rough=0.5)
    G(box(nama + "_lambung", (0.12, 0.034, 0.018), (0, 0, 0.009), m, parent=root, bevel=0.004), 0.001)
    G(cyl(nama + "_haluan", 0.024, 0.018, (0.064, 0, 0.009), m, seg=3, parent=root, bevel=0.002), 0.001)
    G(box(nama + "_anjungan", (0.03, 0.02, 0.022), (-0.005, 0, 0.029), g, parent=root, bevel=0.002), 0.001)
    for x in (0.035, -0.04):
        G(cyl(f"{nama}_menara{x}", 0.009, 0.007, (x, 0, 0.0215), g, parent=root, seg=12), 0.0008)
        rod(f"{nama}_meriam{x}", (x, 0, 0.022), (x + (0.02 if x > 0 else -0.02), 0, 0.023), 0.0016, g, parent=root)
    rod(nama + "_tiang", (-0.005, 0, 0.04), (-0.005, 0, 0.075), 0.0015, g, parent=root)
    if bendera:
        bidang(nama + "_bendera", 0.038, 0.02, (0.014, 0, 0.065), mat_gambar("bendera_as_m", tekstur("bendera_as.png"), rough=0.8), parent=root)
    return root


def _ruang():
    """Ruang kerja gelap: dinding panel kayu, rak buku, jendela tertutup tirai, lampu meja hijau."""
    pan = Z.mat_foto("panel_kayu", "PaintedWood008C", 1.2, tint="#3a2a1e", tint_kuat=0.75, kotor=0.3)
    box("lantai_ruang", (14, 12, 0.1), (0.5, 0, -0.05), mat_textured("parket", "#4a3424", "#2e2016", "planks", 2.0), bevel=0)
    box("dinding_blk", (14, 0.2, 4), (0.5, 3.4, 2), pan, bevel=0)
    box("dinding_kiri", (0.2, 12, 4), (-4.5, 0, 2), pan, bevel=0)
    box("dinding_kanan", (0.2, 12, 4), (5.5, 0, 2), pan, bevel=0)
    for k in range(3):                                         # rak buku di dinding belakang
        x = -2.5 + k * 2.6
        G(box(f"rak{k}", (2.2, 0.35, 2.4), (x, 3.12, 1.2), mat_textured("rak_kayu", "#3e2a1c", "#2a1c12", "wood", 3), bevel=0.02), 0.004)
        rr = random.Random(k)
        for j in range(4):
            xx = x - 1.0
            while xx < x + 1.0:
                tb = rr.uniform(0.04, 0.08); tg = rr.uniform(0.22, 0.32)
                box(f"buku{k}_{j}_{xx:.2f}", (tb, 0.24, tg), (xx + tb / 2, 3.0, 0.15 + j * 0.58 + tg / 2),
                    mat(f"sampul{rr.randint(0, 5)}", ("#5a2a22", "#2a3a4a", "#3a4a2a", "#6a5a3a", "#3a2a3a", "#7a6a4a")[rr.randint(0, 5)], rough=0.7), bevel=0.003)
                xx += tb + 0.004
    # jendela bertirai tipis di kanan (sedikit cahaya siang biru di sela tirai)
    box("tirai", (0.05, 2.2, 2.6), (5.35, -1.0, 1.9), mat_textured("tirai", "#5a4a32", "#3a2e20", "cloth", 6), bevel=0)
    sela = lampu("sela_tirai", "AREA", 60, "#c8d8f0", (5.2, -1.0, 2.2), ukuran=0.3); arahkan(sela, (0, -0.5, 0.9))
    # meja besar
    kayu = mat_textured("meja_peta", "#4a3222", "#2e1e14", "wood", 4)
    G(box("meja_atas", (4.8, 2.1, 0.06), (0.45, 0, ZM - 0.03), kayu, bevel=0.01), 0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            G(box(f"meja_kaki{sx}{sy}", (0.12, 0.12, ZM - 0.06), (0.45 + sx * 2.25, sy * 0.95, (ZM - 0.06) / 2), kayu, bevel=0.01), 0.003)
    # lampu meja bankir (kap hijau) di tepi utara meja
    for k, x in enumerate((-0.9, 1.4)):
        kun = mat("kuningan", "#b08a44", metal=0.85, rough=0.3)
        cyl(f"lampu_dasar{k}", 0.08, 0.02, (x, 0.95, ZM + 0.01), kun)
        rod(f"lampu_tiang{k}", (x, 0.95, ZM + 0.02), (x, 0.95, ZM + 0.38), 0.012, kun)
        G(sphere(f"lampu_kap{k}", 0.16, (x, 0.88, ZM + 0.44), mat("kap_hijau", "#1e5a3a", rough=0.25),
                 scale=(1.1, 0.5, 0.45), seg=24, cut=lambda c: c.z < 0), 0.003)
        cyl(f"lampu_bohlam{k}", 0.02, 0.24, (x, 0.88, ZM + 0.43), mat("bohlam_meja", "#000000", emit="#ffd9a0", strength=14), rot=(0, math.pi / 2, 0))
        l = lampu(f"lampu_meja{k}", "AREA", 26, "#ffd9a0", (x, 0.86, ZM + 0.4), ukuran=0.25); l.data.shape = "RECTANGLE"
        l.data.size = 0.3; l.data.size_y = 0.1; arahkan(l, (x, 0.0, ZM))
    isi = lampu("isi_ruang", "AREA", 18, "#8a96b0", (0.5, -2.5, 3.0), ukuran=3); arahkan(isi, (0.5, 0, 0.9))


def bangun():
    rr = random.Random(41)
    Langit("#0e0f12", "#0c0d10", "#0a0b0d", 0.2)
    _ruang()
    # dua lembar peta (sedikit menggulung di tepi: diabaikan) + kertas di bawahnya
    Z.kertas_gambar("peta_asia", A_W, A_H, (A_C.x, A_C.y, ZM + 0.001), "peta_asia.png", rot=(-math.pi / 2, 0, 0))
    Z.kertas_gambar("peta_pasifik", P_W, P_H, (P_C.x, P_C.y, ZM + 0.0012), "peta_pasifik.png", rot=(-math.pi / 2, 0, 0.012))
    # LD: cangkir teh, pensil, kaca pembesar, penggaris
    porselen = mat("porselen", "#ece6da", rough=0.2)
    G(cyl("cangkir", 0.045, 0.07, (-1.72, -0.62, ZM + 0.035), porselen, r2=0.035, seg=24), 0.0015)
    cyl("teh", 0.042, 0.004, (-1.72, -0.62, ZM + 0.064), mat("teh", "#6a3a1a", rough=0.1), seg=24)
    G(torus("gagang", 0.022, 0.006, (-1.672, -0.62, ZM + 0.04), porselen, rot=(math.pi / 2, 0, 0)), 0.001)
    G(cyl("lepek", 0.075, 0.008, (-1.72, -0.62, ZM + 0.004), porselen, seg=28), 0.001)
    Z.pensil("pensil_meja", (-1.5, -0.68, ZM + 0.006), rz=0.4)
    G(box("penggaris", (0.5, 0.04, 0.004), (0.2, -0.75, ZM + 0.003), mat_textured("penggaris", "#b8945a", "#8a6a3a", "wood", 20), rot=(0, 0, -0.08), bevel=0.001), 0.0008)
    kk = empty("kaca_pembesar", (2.2, -0.55, ZM + 0.01))
    G(torus("kaca_bingkai", 0.06, 0.007, (0, 0, 0), mat("kuningan", "#b08a44", metal=0.85, rough=0.3), parent=kk), 0.001)
    cyl("kaca_lensa", 0.058, 0.004, (0, 0, 0), mat("lensa_kaca", "#d8e0e0", rough=0.02, spec=0.9), parent=kk, seg=32)
    G(cyl("kaca_gagang", 0.012, 0.12, (0.12, 0, 0), mat("gagang_hitam", "#1a1a1a"), rot=(0, math.pi / 2, 0), parent=kk), 0.001)
    # --- label JEPANG · JERMAN · ITALIA diikat pita merah (di laut timur Jepang)
    p0 = asia(146, 33)
    for k, (g, dz) in enumerate((("label_jepang.png", 0.0), ("label_jerman.png", 0.002), ("label_italia.png", 0.004))):
        label(f"lbl_poros{k}", g, (p0.x + 0.03 * k, p0.y - 0.05 * k), 0.2, rz=0.15 - 0.15 * k, z=dz)
    pita = mat("pita_merah", "#a01e22", rough=0.5)
    G(torus("pita_ikat", 0.03, 0.006, (p0.x - 0.075, p0.y - 0.05, ZM + 0.012), pita, rot=(0.3, 0, 0)), 0.001)
    for k in range(2):
        rod(f"pita_ujung{k}", (p0.x - 0.075, p0.y - 0.05, ZM + 0.006), (p0.x - 0.14 - 0.03 * k, p0.y - 0.12 + 0.05 * k, ZM + 0.003), 0.005, pita)
    label("lbl_vietnam", "label_vietnam.png", asia(101.5, 14.0), 0.15, rz=0.05)
    label("lbl_hindia", "label_hindia.png", asia(110.5, -8.5), 0.22, rz=-0.03)
    # panah Jepang J1: 2h Tiongkok → Indocina; 3j ditarik mundur ke utara
    J1 = panah("J1", 0.26, "#8a2a22")
    a, b, _ = RANGE["2h"]; a3, b3, _ = RANGE["3j"]
    t0 = asia(112, 32); t1 = asia(107.5, 18.5)
    arah = math.atan2(t1.y - t0.y, t1.x - t0.x)
    J1.rotation_euler = (0, 0, arah)
    ekor = lambda tip: (tip.x - 0.26 * math.cos(arah), tip.y - 0.26 * math.sin(arah), ZM + 0.002)
    kunci(J1, "location", [(1, ekor(t0)), (a + int((b - a) * 0.25), ekor(t0)), (a + int((b - a) * 0.7), ekor(t1)),
                           (a3 + int((b3 - a3) * 0.3), ekor(t1)), (a3 + int((b3 - a3) * 0.75), ekor(asia(113.5, 35)))])
    # tangan pendorong 2h (mengikuti ekor panah)
    H1 = tangan("tangan_dorong", (-0.7, 0.0, 0.4), (0, 0, 0), tunjuk=False)
    H1.parent = J1; H1.location = (-0.005, 0, 0.03)
    tampak_shot(H1, ["2h", "3j"])
    # 3j: tangan kedua menunjuk ke selatan + panah baru J2 (dari Taiwan ke Hindia Belanda)
    J2 = panah("J2", 0.3, "#8a2a22")
    s0 = asia(119, 18); s1 = asia(114, 2)
    ar2 = math.atan2(s1.y - s0.y, s1.x - s0.x); J2.rotation_euler = (0, 0, ar2); J2.location = (s0.x, s0.y, ZM + 0.002)
    tampak_shot(J2, ["3j", "3k"])
    H2 = tangan("tangan_tunjuk", (1.0, -1.2, ZM + 0.55), (s1.x + 0.02, s1.y + 0.03, ZM + 0.03), warna_jas="#3a3a34")
    tampak_shot(H2, ["3j"])
    kunci(H2, "location", [(a3, (s1.x + 0.25, s1.y - 0.3, ZM + 0.12)), (a3 + 30, (s1.x + 0.02, s1.y + 0.03, ZM + 0.03))])
    label("lbl_mundur", "label_mundur.png", asia(118, 41), 0.17, rz=0.1)
    label("lbl_minyak", "label_minyak.png", asia(124, 6), 0.2, rz=-0.08)
    for n in ("lbl_mundur", "lbl_minyak"):
        tampak_shot(bpy.data.objects[n], ["3j"])
    # 3k: menara minyak mini di Sumatra & Kalimantan
    a4, b4, _ = RANGE["3k"]
    for k, (lo, la) in enumerate(((98.6, 4.0), (104.2, -2.6), (103.3, -1.5), (117.6, 3.3), (116.8, -1.3), (115.6, -0.2))):
        tampak_shot(menara_minyak(f"menara{k}", asia(lo, la), a4 - 10, b4 + 10, seed=k), ["3k"])
    # pion kapal berbendera AS di pantai Amerika (2j) + armada mini di Hawaii (3l) + panah Jepang J3 ke Hawaii
    kapal_mini("pion_as", pas(-126, 37.5), rz=math.pi, bendera=True)
    hw = pas(-157.8, 21.3)
    for k in range(7):
        kapal_mini(f"armada{k}", (hw.x - 0.03 + (k % 2) * 0.02, hw.y - 0.13 + k * 0.045, hw.z), rz=math.pi + 0.05 * (k % 3 - 1), bendera=k == 3)
    J3 = panah("J3", 0.95, "#8a2a22")
    u0 = pas(142, 33.5); u1 = pas(-168, 23.5)
    ar3 = math.atan2(u1.y - u0.y, u1.x - u0.x); J3.rotation_euler = (0, 0, ar3); J3.location = (u0.x, u0.y, ZM + 0.002)
    tampak_shot(J3, ["3l"])
    a5, b5, _ = RANGE["3l"]
    kunci(J3, "location", [(a5, (u0.x - 0.12 * math.cos(ar3), u0.y - 0.12 * math.sin(ar3), ZM + 0.002)), (a5 + int((b5 - a5) * 0.6), (u0.x, u0.y, ZM + 0.002))])
    # ------------------------------------------------ kamera
    # 2h: dari utara peta, atas-serong, dorong ke Indocina
    c0 = asia(104, -6); cz = ZM + 0.7
    cam("2h", (c0.x, c0.y - 0.15, cz), tuple(asia(114, 24)), 35, keys_loc=[(1.0, (c0.x + 0.03, c0.y + 0.1, cz - 0.18))],
        keys_tgt=[(1.0, tuple(asia(110, 20)))], goyang=0.002)
    # 2j: menyusur Pasifik dari Jepang ke Amerika
    q0 = pas(150, 22); q1 = pas(-138, 28)
    cam("2j", (q0.x, q0.y - 0.45, ZM + 0.32), (q0.x + 0.3, q0.y + 0.1, ZM), 35, keys_loc=[(1.0, (q1.x, q1.y - 0.45, ZM + 0.3))],
        keys_tgt=[(1.0, tuple(pas(-124, 37)))], goyang=0.002)
    # 3j: dari atas, statis, melihat Tiongkok–Indocina–Hindia
    m0 = asia(114, 18)
    cam("3j", (m0.x + 0.05, m0.y - 0.45, ZM + 1.15), (m0.x + 0.05, m0.y + 0.02, ZM), 28, goyang=0.002)
    # 3k: turun rendah ke Hindia Belanda, 50 mm
    n0 = asia(108, -1)
    fokus3k = empty("fokus3k", tuple(asia(110, 0)))
    cam("3k", (n0.x - 0.05, n0.y - 0.55, ZM + 0.35), (n0.x + 0.02, n0.y, ZM + 0.02), 50, keys_loc=[(1.0, (n0.x - 0.02, n0.y - 0.36, ZM + 0.12))],
        keys_tgt=[(1.0, (n0.x + 0.04, n0.y + 0.03, ZM + 0.03))], dof=(fokus3k, 5.6), goyang=0.002)
    # 3l: rendah di belakang panah Jepang, dorong ke armada di Hawaii
    fokus3l = empty("fokus3l", tuple(hw))
    cam("3l", (u0.x - 0.2, u0.y - 0.12, ZM + 0.16), (hw.x, hw.y, ZM + 0.02), 40, keys_loc=[(1.0, (u0.x + 0.4, u0.y - 0.1, ZM + 0.12))],
        dof=(fokus3l, 4.0), goyang=0.002)
