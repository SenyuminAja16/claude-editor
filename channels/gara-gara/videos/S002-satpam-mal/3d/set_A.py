"""Set A — pintu masuk mal Jakarta, siang hari ini (1a, 1b, 2b, 5c, 7a, 7b, 8a, 8b, akhir). Satuan meter.

Fasad mal di y = 0 (dalam mal +Y, luar −Y). Pintu kaca otomatis di x = 0. Di bawah kanopi (y −0,5…−5): meja periksa tas (x 1,5),
gerbang detektor jalan-lewat (x 0), mesin X-ray kecil (x −2,4, ban sepanjang Y). Lapis pemeriksaan disusun sepanjang −Y supaya
dalam bingkai tegak (9:16) dari kamera tinggi tampak bertumpuk: palang parkir & cermin kolong (jalur parkir x 6,5) → gerbang →
X-ray → meja tas → pintu. Jalan raya di y −24. Mal fiktif: tanpa nama, logo, atau merek toko.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.4)
OBJ = {}; TKH = {}
MEJA = (1.5, -1.9); XR = (-2.4, -2.1); GERBANG = (0.0, -2.9); PARKIR_X = 6.5; PALANG_Y = -6.2


def bangun_dunia():
    L = Langit("#f1e9d8", "#b5d3ea", "#5d97cf", 1.15); OBJ["langit"] = L
    matahari("matahari", 4.2, "#fff4e0", (math.radians(38), 0, math.radians(-28)), sudut=0.02)
    # ---- tanah: plaza granit, jalur parkir aspal, jalan raya
    plaza = P.mat_ubin("plaza", "#cfc8bc", "#c4bdb0", "#9c958a", 0.9, rough=0.35, bintik="#a9a294")
    G(box("plaza", (16, 22, 0.1), (-2, -11, -0.05), plaza, bevel=0))
    aspal = mat_textured("aspal", "#4a4c50", "#3c3e42", "cloth", 3, rough=0.9)
    box("jalur_parkir", (5.0, 24, 0.1), (PARKIR_X, -12, -0.06), aspal, bevel=0)
    box("jalan_raya", (80, 9, 0.1), (0, -26.5, -0.07), aspal, bevel=0)
    putih = mat("marka_putih", "#e8e6e0", rough=0.6)
    for x in range(-36, 40, 5): box("marka_jalan", (2.4, 0.15, 0.01), (x, -26.5, -0.01), putih, bevel=0)
    box("marka_stop", (4.6, 0.35, 0.01), (PARKIR_X, PALANG_Y - 0.6, -0.005), putih, bevel=0)
    trotoar = mat("trotoar", "#b9b2a6", rough=0.8)
    G(box("kerb_kiri", (0.3, 22, 0.18), (PARKIR_X - 2.65, -11, 0.09), trotoar, bevel=0.02))
    G(box("kerb_kanan", (0.3, 22, 0.18), (PARKIR_X + 2.65, -11, 0.09), trotoar, bevel=0.02))
    box("trotoar_jalan", (80, 2.5, 0.16), (0, -21.2, 0.08), trotoar, bevel=0)
    box("rumput_kanan", (14, 22, 0.1), (16, -11, -0.04), mat_textured("rumput", "#5f8f45", "#4b7a38", "cloth", 8, rough=0.9), bevel=0)
    # ---- gedung mal
    clad = mat_textured("panel_mal", "#e9e4da", "#dcd6ca", "brick", 1.2, rough=0.6)
    aksen = mat("aksen_mal", "#c8743a", rough=0.5)
    kaca = mat("kaca_gedung", "#7fa6c4", rough=0.06, spec=0.9)
    G(box("mal_kiri", (20, 30, 18), (-13.5, 15, 9), clad, bevel=0.05), 0.03)
    G(box("mal_kanan", (17, 30, 18), (12.0, 15, 9), clad, bevel=0.05), 0.03)
    G(box("mal_atas", (7.0, 30, 12.5), (0, 15, 11.75), clad, bevel=0.05), 0.03)
    for z in (6.5, 10.5, 14.5):
        box("pita_kaca", (37.2, 0.1, 2.2), (-1.5, -0.02, z), kaca, bevel=0)
    box("pita_aksen", (37.2, 0.14, 0.45), (-1.5, -0.04, 17.4), aksen, bevel=0)
    for x in (-22, -16, -10, 9, 15, 19):
        G(box("sirip", (0.35, 0.6, 14), (x, -0.3, 10), clad, bevel=0.03), 0.02)
    # pintu masuk parkir (lubang gelap di fasad)
    gelap = mat("lubang_parkir", "#15171a", rough=1.0)
    box("mulut_parkir", (4.6, 0.2, 3.2), (PARKIR_X, -0.12, 1.6), gelap, bevel=0)
    G(box("ambang_parkir", (5.4, 0.6, 0.5), (PARKIR_X, -0.3, 3.45), aksen, bevel=0.04))
    bidang("tanda_parkir", 0.9, 0.9, (PARKIR_X + 3.4, -0.45, 2.6), mat("tanda_p", "#2a62b5", emit="#2a62b5", strength=0.4))
    box("huruf_p", (0.14, 0.03, 0.6), (PARKIR_X + 3.25, -0.47, 2.6), mat("putih_nyala", "#ffffff", emit="#ffffff", strength=1.5), bevel=0)
    G(box("huruf_p2", (0.34, 0.03, 0.26), (PARKIR_X + 3.4, -0.47, 2.75), mat("putih_nyala", "#ffffff"), bevel=0.1))
    # ---- dinding kaca pintu masuk (x −3.5 … 3.5) + pintu geser otomatis
    rangka = mat("rangka_pintu", "#3c4046", rough=0.35, metal=0.6)
    kp = mat_alpha("kaca_pintu", "#d8ecf4", 0.18, rough=0.03)
    for x in (-3.5, -1.55, 1.55, 3.5):
        G(box("mulion_pintu", (0.12, 0.16, 5.0), (x, 0, 2.5), rangka, bevel=0.01))
    G(box("transom_pintu", (7.2, 0.18, 0.14), (0, 0, 2.6), rangka, bevel=0.01))
    G(box("atas_pintu", (7.2, 0.2, 0.14), (0, 0, 5.0), rangka, bevel=0.01))
    for x in (-2.52, 2.52): box("kaca_samping", (1.9, 0.03, 4.9), (x, 0, 2.5), kp, bevel=0)
    box("kaca_atas", (3.0, 0.03, 2.3), (0, 0, 3.8), kp, bevel=0)
    pintu = []
    for sx in (-1, 1):
        d = empty(f"pintu{sx}", (sx * 0.76, 0.05, 0))
        box(f"pintu{sx}_kaca", (1.48, 0.03, 2.5), (0, 0, 1.28), kp, parent=d, bevel=0)
        G(box(f"pintu{sx}_rangka", (1.5, 0.06, 0.08), (0, 0, 0.06), rangka, parent=d, bevel=0.01))
        box(f"pintu{sx}_pegangan", (0.04, 0.08, 0.9), (-sx * 0.62, -0.05, 1.1), rangka, parent=d, bevel=0.01)
        pintu.append(d)
    OBJ["pintu"] = pintu
    box("sensor_pintu", (0.5, 0.12, 0.1), (0, -0.12, 2.5), mat("sensor", "#222428", rough=0.4), bevel=0.02)
    # ---- kanopi
    G(box("kanopi", (9.0, 5.6, 0.45), (0, -2.6, 5.0), mat("kanopi", "#f1eee8", rough=0.5), bevel=0.06), 0.02)
    G(box("kanopi_tepi", (9.1, 0.25, 0.55), (0, -5.4, 5.0), aksen, bevel=0.04), 0.02)
    lm = mat("downlight", "#ffffff", emit="#fff3dc", strength=12)
    for x in (-3, -1, 1, 3):
        for y in (-1.3, -3.3):
            cyl("downlight", 0.11, 0.02, (x, y, 4.77), lm, bevel=0)
    for x in (-4.2, 4.2):
        G(cyl("tiang_kanopi", 0.22, 4.8, (x, -5.0, 2.4), mat("tiang_kanopi", "#d9d4ca", rough=0.4), seg=24), 0.015)
    l1 = lampu("isi_kanopi", "AREA", 520, "#fff2de", (0, -2.6, 4.6), ukuran=7)
    l1.data.shape = "RECTANGLE"; l1.data.size = 7; l1.data.size_y = 4.5
    # ---- dalam mal: lantai granit, plafon, toko-toko tanpa nama, eskalator, tanaman
    granit = P.mat_ubin("granit_dalam", "#ece8e0", "#e2ddd3", "#bdb6aa", 1.0, rough=0.12, bintik="#c9c1b3")
    G(box("lantai_dalam", (30, 28, 0.1), (0, 14, -0.05), granit, bevel=0))
    box("plafon_dalam", (30, 28, 0.1), (0, 14, 5.4), mat("plafon_dalam", "#f3f1ec", rough=0.9), bevel=0)
    pl = mat("panel_plafon", "#ffffff", emit="#eef4ff", strength=4)
    for x in (-6, -2, 2, 6):
        for y in (3, 7, 11, 15):
            box("panel_plafon", (2.4, 0.5, 0.03), (x, y, 5.33), pl, bevel=0)
    for i, (x, w, c, lampu_) in enumerate(((-8.5, 5.0, "#d9583b", "#ffe1c4"), (-3.2, 4.6, "#2f7f8f", "#dff6ff"), (2.0, 4.6, "#e8b33c", "#fff0c8"),
                                           (7.2, 5.0, "#8c4f8f", "#fbe0ff"))):
        y = 13.0
        G(box(f"toko{i}_atas", (w, 0.5, 1.1), (x, y, 4.3), mat(f"toko{i}", c, rough=0.5), bevel=0.03))
        box(f"toko{i}_etalase", (w - 0.2, 0.05, 3.5), (x, y + 0.1, 1.85), mat(f"etalase{i}", lampu_, emit=lampu_, strength=1.6), bevel=0)
        for k in range(3):
            G(box(f"toko{i}_rak{k}", (0.8, 0.5, 1.1 + 0.3 * k), (x - w / 3 + k * w / 3, y - 0.6, 0.55 + 0.15 * k), mat(f"rak{i}", c, rough=0.6), bevel=0.04))
    G(box("eskalator", (1.4, 6.0, 0.6), (-5.5, 7.5, 1.6), mat("eskalator", "#9aa3ab", rough=0.3, metal=0.6), rot=(0.42, 0, 0), bevel=0.05))
    lampu("isi_dalam", "AREA", 900, "#eef4ff", (0, 8, 5.2), ukuran=12)
    for i, (x, y) in enumerate(((-2.8, 2.2), (2.8, 2.2), (-7, 5), (7, 5))):
        P.tanaman(f"tanaman_dalam{i}", (x, y, 0), s=1.0, pot="#e6e1d8")
    # ---- plaza luar: pot tanaman, bangku, tiang bendera, papan pemeriksaan
    for i, (x, y) in enumerate(((-5.5, -6.5), (-5.5, -10), (-3.2, -6.4), (-1.6, -9.5))):
        P.tanaman(f"tanaman_plaza{i}", (x, y, 0), s=1.25)
    G(box("bangku", (2.0, 0.55, 0.45), (-5.0, -8.2, 0.225), mat_textured("kayu_bangku", "#9b7a58", "#86664a", "wood", 3), bevel=0.03))
    papan = bidang("papan_periksa", 1.3, 0.42, (-1.15, -0.55, 3.0), mat_gambar("img_periksa", tekstur("papan_periksa.png"), emit=0.4))
    rod("kawat_papan", (-1.5, -0.55, 3.21), (-1.5, -0.55, 4.77), 0.006, rangka); rod("kawat_papan", (-0.8, -0.55, 3.21), (-0.8, -0.55, 4.77), 0.006, rangka)
    # ---- pemeriksaan: meja tas, gerbang, X-ray, tali antrean
    G(box("meja_periksa", (1.3, 0.7, 0.06), (MEJA[0], MEJA[1], 0.86), mat("meja_putih", "#eef0f2", rough=0.35), bevel=0.02))
    G(box("meja_rok", (1.3, 0.04, 0.8), (MEJA[0], MEJA[1] - 0.33, 0.43), mat("rok_meja", "#1f3354", rough=0.7), bevel=0.01))
    for sx in (-0.6, 0.6): G(box("kaki_meja", (0.05, 0.6, 0.83), (MEJA[0] + sx, MEJA[1], 0.415), rangka))
    OBJ["gerbang"] = P.gerbang_detektor("gerbang", (GERBANG[0], GERBANG[1], 0), rotz=0.0)
    OBJ["xray"] = P.mesin_xray("xray", (XR[0], XR[1], 0), rotz=math.pi / 2, panjang=2.4)
    mon = OBJ["xray"]["monitor"]
    bidang("layar_xray", 0.46, 0.34, (0, -0.03, 0), mat_gambar("img_xray", tekstur("layar_xray.png"), emit=1.5), parent=mon)
    tiang_m = mat("tiang_antre", "#b9bec4", rough=0.25, metal=0.85); tali_m = mat("tali_antre", "#a52a2a", rough=0.6)
    tiang = [(-1.3, -4.2), (-1.3, -5.6), (1.3, -4.2), (1.3, -5.6)]
    for x, y in tiang:
        G(cyl("tiang_antre", 0.035, 0.95, (x, y, 0.475), tiang_m, bevel=0)); G(cyl("kaki_antre", 0.17, 0.03, (x, y, 0.015), tiang_m, bevel=0))
    for (x0, y0), (x1, y1) in (((-1.3, -4.2), (-1.3, -5.6)), ((1.3, -4.2), (1.3, -5.6))):
        rod("tali_antre", (x0, y0, 0.9), (x1, y1, 0.9), 0.022, tali_m)
    # ---- parkir: palang, pos satpam, mesin tiket, cermin cembung tikungan, antrean mobil
    OBJ["palang"] = P.palang("palang", (PARKIR_X - 2.3, PALANG_Y, 0), rotz=0.0, panjang=4.0)
    pos = empty("pos", (PARKIR_X + 3.6, PALANG_Y + 0.5, 0))
    G(box("pos_badan", (1.8, 1.8, 2.5), (0, 0, 1.25), mat("pos", "#e9e4da", rough=0.6), parent=pos, bevel=0.04))
    box("pos_jendela", (0.03, 1.4, 0.9), (-0.91, 0, 1.55), mat("kaca_mobil", "#2a3a4a", rough=0.08, spec=0.9), parent=pos, bevel=0)
    G(box("pos_atap", (2.3, 2.3, 0.2), (0, 0, 2.6), aksen, parent=pos, bevel=0.04))
    G(box("mesin_tiket", (0.4, 0.4, 1.3), (PARKIR_X + 1.9, PALANG_Y - 1.1, 0.65), mat("tiket", "#e8b923", rough=0.4), bevel=0.05))
    OBJ["mobil"] = []
    for i, (y, c, j) in enumerate(((-8.9, "#f2f2f0", "minibus"), (-14.4, "#a7adb4", "sedan"), (-19.6, "#1f2328", "sedan"))):
        Mb = P.mobil(f"mobil_parkir{i}", (PARKIR_X - 0.3, y, 0), rotz=math.pi / 2, warna=c, jenis=j, lampu_rem=True)
        OBJ["mobil"].append(Mb)
    # lalu lintas jalan raya (latar)
    for i, (x, c, j, rz) in enumerate(((-14, "#c43b3b", "sedan", 0), (3, "#7fb8e0", "taksi", 0), (20, "#f2f2f0", "minibus", math.pi),
                                       (-30, "#2a62b5", "sedan", math.pi))):
        P.mobil(f"lalin{i}", (x, -25.0 if rz == 0 else -28.0, 0), rotz=rz, warna=c, jenis=j)
    for i, x in enumerate((-9, -6.8, 12)):
        P.motor(f"motor{i}", (x, -24.2 if i < 2 else -28.8, 0), rotz=0 if i < 2 else math.pi, warna=("#c43b3b", "#1f2328", "#2a62b5")[i])
    # gedung seberang jalan & pepohonan (latar jauh, tampak di 8b/akhir dari tinggi)
    for i, x in enumerate(range(-40, 45, 12)):
        h = 10 + (i * 7) % 14
        G(box(f"seberang{i}", (10, 8, h), (x, -36, h / 2), mat(f"seberang{i % 3}", ("#d8cfc2", "#bfc8cf", "#e0d6c4")[i % 3], rough=0.8), bevel=0.05), 0.03)
    for i, x in enumerate(range(-38, 40, 6)):
        G(cyl(f"pohon_batang{i}", 0.18, 2.4, (x, -22.6, 1.2), mat("batang", "#6a4a32", rough=0.8)), 0.01)
        G(P._lumpy(sphere(f"pohon_daun{i}", 1.6, (x, -22.6, 3.4), mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7), seg=16), 0.25, 0.8, i), 0.02)


BAJU = ["#c0392b", "#e2a04a", "#4f7cac", "#7a5c8e", "#2f8f6f", "#d9d2c0", "#3d5f8a", "#b05a3c", "#c86f8f", "#5c6b3a"]
KULIT = ["#8d5b3c", "#7a4e30", "#a8714a", "#e0b08c", "#9c6a45", "#6f4529"]


def bangun_tokoh():
    TKH["kamu"] = K_ = T("Kamu", (MEJA[0] + 0.1, MEJA[1] - 0.95, 0), math.pi, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e",
                         rambut="#141210", seed=22)
    OBJ["ransel_punggung"] = P.ransel("ransel_punggung", K_["spine"], loc=(0, 0.29, 0.2))
    TKH["satpam"] = S = P.satpam("Satpam", (MEJA[0], MEJA[1] + 0.72, 0), 0.0, sarung=True, seed=31)
    TKH["satpam_gerbang"] = S2 = P.satpam("SatpamGerbang", (GERBANG[0] - 1.0, GERBANG[1] - 0.2, 0), math.pi / 2 - 0.35, kulit="#6f4529", seed=32)
    TKH["satpam_xray"] = S3 = P.satpam("SatpamXray", (XR[0] + 1.5, XR[1] + 1.15, 0), -math.pi / 2 - 0.5, kulit="#9c6a45", tinggi=0.97, seed=33)
    TKH["satpam_parkir"] = S4 = P.satpam("SatpamParkir", (PARKIR_X - 2.15, -8.2, 0), math.pi / 2 + 0.25, kulit="#7a4e30", seed=34)
    TKH["satpam_parkir2"] = S5 = P.satpam("SatpamParkir2", (PARKIR_X - 0.3, -12.0, 0), math.pi, kulit="#9c6a45", seed=35)
    # ransel di meja (1a–1b, 7a ban, 8a dikembalikan): benda sendiri, bukan di punggung; tutup atas bisa dibuka (1b)
    rs = empty("ransel_meja", (MEJA[0] - 0.1, MEJA[1], 0.89 + 0.22)); rs.rotation_euler = (0, 0, 0.25)
    m = mat("ransel_#2b3a55", "#2b3a55", rough=0.8)
    G(box("ransel_meja_badan", (0.36, 0.2, 0.42), (0, 0, -0.01), m, parent=rs, bevel=0.06))
    G(box("ransel_meja_saku", (0.26, 0.06, 0.18), (0, -0.12, -0.08), m, parent=rs, bevel=0.03))
    box("ransel_meja_dalam", (0.3, 0.14, 0.01), (0, 0, 0.2), mat("dalam_tas", "#141a26", rough=1.0), parent=rs, bevel=0)
    for k, (c, x) in enumerate((("#3a8fd0", -0.07), ("#2a2c30", 0.06), ("#c84a3a", 0.0))):     # botol minum, ponsel, dompet (mengintip)
        box(f"ransel_isi{k}", (0.07, 0.06, 0.08), (x, -0.02 + 0.03 * k, 0.19), mat(f"isi_ransel{k}", c, rough=0.5), parent=rs, bevel=0.015)
    tp = empty("ransel_tutup", (0, 0.1, 0.205), rs)
    G(box("ransel_tutup_m", (0.36, 0.2, 0.035), (0, -0.1, 0.0), m, parent=tp, bevel=0.015), 0.008)
    box("ransel_meja_resleting", (0.3, 0.012, 0.012), (0, -0.2, 0.0), mat("resleting", "#c9ccd0", rough=0.3, metal=0.8), parent=tp, bevel=0)
    OBJ["ransel_meja"] = rs; OBJ["ransel_tutup"] = tp
    # tas jinjing pengunjung lain (7c)
    OBJ["tas"] = P.tas_jinjing("tas_pengunjung", (MEJA[0] - 0.05, MEJA[1] - 0.05, 0.89), rotz=0.15)
    # tongkat di tangan kanan satpam meja
    seketika(S, F0, shR=(-0.9, 0.15, 0.2), elR=0.9, spine=(0.12, 0, 0), neck=(0.2, 0, 0))
    scn.frame_set(F0); bpy.context.view_layer.update()
    tg = P.tongkat_detektor("tongkat"); tg.rotation_euler = (math.pi / 2 - 0.3, 0, 0)
    P.pegang(S, "R", tg, dz=0.0); OBJ["tongkat"] = tg
    # cermin kolong di tangan satpam parkir; rekan di belakang mobil membuka pintu belakang
    seketika(S4, F0, shR=(-0.7, 0.1, 0), elR=0.4, shL=(-0.5, -0.1, 0), elL=0.6, spine=(0.35, 0, 0), neck=(0.25, 0, 0))
    scn.frame_set(F0); bpy.context.view_layer.update()
    cm = P.cermin_kolong("cermin"); cm.rotation_euler = (-0.4, 0, math.pi / 2 + 0.25)   # ke kolong (arah hadap satpam); 2026-11-15: dulu ke samping & di bawah aspal
    P.pegang(S4, "R", cm, dz=0.0)
    # pengunjung (latar): antre di tali, berjalan di plaza, di dalam mal
    rr = random.Random(7)
    pos_ = [(-0.3, -4.6, math.pi), (0.35, -5.3, math.pi), (-0.2, -6.1, math.pi), (-3.6, -7.5, 0.6), (3.8, -9.8, math.pi + 0.4),
            (-2.6, 4.5, 0.0), (2.6, 9.0, 0.0), (1.0, 11.4, 0.0), (-1.0, 8.0, math.pi), (XR[0] - 0.2, XR[1] - 1.9, math.pi)]
    HJ = {1: "#c8506e", 5: "#3f6f8f", 8: "#e2b04a"}
    for i, (x, y, rz) in enumerate(pos_):
        Q = T(f"Pengunjung{i}", (x, y, 0), rz, kulit=KULIT[i % len(KULIT)], baju=BAJU[i], celana=rr.choice(("#2c2c34", "#3b3f4a", "#5a4a3a", "#2f3b4e")),
              gaya_rambut=("short", "bun", "short", "side")[i % 4], rambut=rr.choice(("#141210", "#2a1c14", "#3a2a1c")), tinggi=rr.uniform(0.93, 1.04),
              seed=50 + i)
        if i in HJ: P.hijab(Q, HJ[i])
        if i % 3 == 0: P.ransel(f"ransel_p{i}", Q["spine"], rr.choice(("#7a3b2e", "#2b3a55", "#3c5a3c")), loc=(0, 0.29, 0.2))
        ekspresi_seketika(Q, F0, rr.choice(("netral", "senyum", "netral", "fokus")))
        lihat(Q, F0 + 5 + i * 9, yaw=rr.uniform(-0.4, 0.4), dur=8)
        TKH[f"p{i}"] = Q


GRUP = None


def latar():
    """Gerak latar sepanjang semua rentang set A: pengunjung dalam mal & plaza mondar-mandir, pintu otomatis membuka saat dilewati."""
    grup = [(RANGE["1a"][0], RANGE["2b"][1]), (RANGE["5c"][0], RANGE["5c"][1]), (RANGE["7a"][0], RANGE["akhir"][1])]
    # lorong mal hanya x −3,5 … 3,5 (mal_kiri/kanan); 2026-11-15: dulu jalurnya menembus dinding mal
    jalur = {"p5": ((-2.6, 4.5, 0), (-2.6, 11.0, 0)), "p6": ((2.6, 9.0, 0), (2.6, 3.2, 0)), "p7": ((1.0, 11.4, 0), (1.0, 6.0, 0)),
             "p8": ((-1.0, 8.0, 0), (-1.0, 11.4, 0)),   # rak toko di y 12,4
             "p3": ((-3.6, -7.5, 0), (-6.0, -12.0, 0)), "p4": ((3.8, -9.8, 0), (2.8, -15.0, 0))}
    for k, (p, q) in jalur.items():
        for a, b in grup:
            P.mondar(TKH[k], a, b, p, q, kec=0.9 + 0.1 * (sum(map(ord, k)) % 3))   # bukan hash(): acak per proses Blender (job paralel beda kecepatan)


def bangun_shot():
    K_, S = TKH["kamu"], TKH["satpam"]
    rs, tg, tp = OBJ["ransel_meja"], OBJ["tongkat"], OBJ["ransel_tutup"]
    latar()
    tampak_shot(K_["root"], [n for n in SET_SHOTS if n != "7c"])           # dulu: ransel punggung di bawahnya ikut diatur sesudah ini
    tampak_shot(OBJ["ransel_punggung"], ["8b", "akhir"])
    tampak_shot(rs, ["1a", "1b", "2b", "7a", "8a"])
    tampak_shot(OBJ["tas"]["root"], ["7c"])
    tampak_shot(tg, [n for n in SET_SHOTS if n != "7c"])
    tampak_shot(TKH["satpam_xray"]["root"], [n for n in SET_SHOTS if n != "7b"])
    tampak_shot(TKH["satpam_gerbang"]["root"], [n for n in SET_SHOTS if n != "7a"])     # 0,6 m dari kamera 7a, masuk tepi kanan
    # ---------- 1a: Kamu meletakkan ransel di meja, satpam menyapukan tongkat sepanjang tas
    a, b, _ = RANGE["1a"]
    seketika(K_, a, shL=(-1.05, 0.15, 0), elL=0.55, shR=(-1.05, -0.15, 0), elR=0.55)
    pose(K_, a + 12, dur=10, shL=(0.05, 0.05, 0), elL=0.15, shR=(0.05, 0.05, 0), elR=0.15)
    ekspresi_seketika(K_, a, "netral"); lihat_seketika(K_, a, yaw=0.0, pitch=0.25)
    for j, z in enumerate((-0.25, 0.45, -0.2, 0.4)):
        pose(S, a + 2 + j * 12, dur=10, overshoot=0.05, shR=(-0.95, 0.12, z), elR=0.85, spine=(0.1, 0, 0))
    lihat(S, a + 4, yaw=0.0, pitch=0.35, dur=8)
    cam("1a", (5.4, -2.9, 1.65), (1.5, -2.2, 1.0), 35, keys_loc=[(1.0, (5.2, -2.85, 1.63))])
    # ---------- 1b: satpam membuka tutup ransel; Kamu melirik ke dalam mal, alis naik
    a, b, _ = RANGE["1b"]
    pose(S, a + 2, dur=10, shL=(-1.35, 0.1, -0.25), elL=0.4, shR=(-0.6, 0.1, 0.1), elR=0.9, spine=(0.1, 0, 0))   # 2026-11-15: dulu spine 0,22 → kepala masuk ransel
    kunci(tp, "rotation_euler", [(1, (0, 0, 0)), (a + 8, (0, 0, 0)), (a + 24, (-1.75, 0, 0)), (a + 28, (-1.6, 0, 0))])
    lihat(S, a + 2, yaw=0.0, pitch=0.3, dur=8)
    lihat(K_, a + 4, yaw=-0.45, pitch=-0.05, dur=8)
    ekspresi(K_, K("1b", "cuma") - 2, "kaget", dur=6, an=0.025, mu={"o": 0.4})
    # kamera di sisi kiri-depan satpam (2026-11-15: dari belakang bahu, kepala satpam yang membungkuk menutup separuh bingkai)
    cam("1b", (0.49, -1.1, 1.42), (1.45, -2.25, 1.2), 42, keys_loc=[(1.0, (0.58, -1.21, 1.38))], dof=(K_["head"], 4.0))
    # ---------- 2b: crane mundur + naik memperlihatkan semua lapis; pengunjung lewat gerbang, satpam gerbang menoleh
    a, b, _ = RANGE["2b"]
    P.rute(TKH["p0"], a + 6, [(-0.3, -4.6, 0), (0.0, -3.6, 0), (0.0, 1.0, 0), (1.5, 4.6, 0)], kec=0.9)   # menepi: Kamu lewat x 0 di 8b
    lihat(TKH["satpam_gerbang"], a + 20, yaw=0.5, dur=10)
    cam("2b", (2.6, -4.8, 1.7), (1.0, -2.0, 1.2), 24,
        keys_loc=[(0.35, (2.0, -9.0, 3.6)), (1.0, (3.2, -17.5, 9.0))], keys_tgt=[(0.35, (1.4, -3.0, 1.2)), (1.0, (2.6, -4.6, 0.6))])
    # ---------- 5c: pintu parkir; satpam menyusuri sisi mobil dengan cermin kolong, rekannya membuka pintu belakang
    a, b, _ = RANGE["5c"]
    S4 = TKH["satpam_parkir"]
    jalan(S4, a + 4, b - 6, (PARKIR_X - 2.15, -8.2, 0), (PARKIR_X - 2.15, -10.2, 0), langkah=14, ayun=0.18, lengan=False)
    mb = OBJ["mobil"][0]["root"]
    pb = empty("pintu_blk", (-2.17, 0, 2.05), mb)
    G(box("pintu_blk_m", (0.07, 1.62, 1.55), (0, 0, -0.78), mat("cat_#f2f2f0", "#f2f2f0"), parent=pb, bevel=0.05), 0.01)
    box("pintu_blk_kaca", (0.02, 1.3, 0.55), (-0.04, 0, -0.42), mat("kaca_mobil", "#2a3a4a"), parent=pb, bevel=0.02)
    kunci(pb, "rotation_euler", [(1, (0, 0, 0)), (a + 14, (0, 0, 0)), (a + 34, (0, 1.35, 0)), (a + 40, (0, 1.25, 0))])
    S5 = TKH["satpam_parkir2"]
    seketika(S5, a, shL=(-1.0, 0.1, 0), elL=0.6, shR=(-1.0, -0.1, 0), elR=0.6)
    pose(S5, a + 14, dur=20, shL=(-2.6, 0.15, 0), elL=0.25, shR=(-2.6, -0.15, 0), elR=0.25)
    lihat(S5, a + 36, yaw=0.0, pitch=0.35, dur=10)
    for k in ("satpam_parkir", "satpam_parkir2"): tampak_shot(TKH[k]["root"], ["2b", "5c", "8b", "akhir"])
    cam("5c", (PARKIR_X - 3.6, -5.6, 0.8), (PARKIR_X - 1.6, -9.4, 0.45), 35,
        keys_loc=[(1.0, (PARKIR_X - 3.9, -6.1, 1.05))], keys_tgt=[(1.0, (PARKIR_X - 0.9, -10.9, 0.9))])
    # ---------- 7a: ransel di ban X-ray (tutup sudah ditutup lagi)
    a, b, _ = RANGE["7a"]
    xr = Vector(XR)
    kunci(tp, "rotation_euler", [(a - 1, (-1.6, 0, 0)), (a, (0, 0, 0))])
    kunci(rs, "location", [(a - 1, (MEJA[0] - 0.1, MEJA[1], 1.11)), (a, (xr.x, xr.y - 1.15, 0.72 + 0.22)), (b, (xr.x, xr.y + 0.2, 0.72 + 0.22))], interp="LINEAR")
    kunci(rs, "rotation_euler", [(a - 1, (0, 0, 0.25)), (a, (0, 0, math.pi / 2)), (b, (0, 0, math.pi / 2))])
    kunci(rs, "location", [(b + 1, (MEJA[0] - 0.1, MEJA[1], 1.11))])
    kunci(rs, "rotation_euler", [(b + 1, (0, 0, 0.25))])
    # CONSTANT hanya di kunci sebelum lompatan (a-1 → a, b → b+1); a → b tetap linear di ban (2026-11-15: dulu ransel diam)
    U._konstan(rs, "location", {a - 1, b}); U._konstan(rs, "rotation_euler", {a - 1, b})
    cam("7a", (xr.x + 1.55, xr.y - 1.9, 1.15), (xr.x, xr.y - 0.5, 0.85), 35, keys_loc=[(1.0, (xr.x + 1.5, xr.y - 1.6, 1.12))])
    # ---------- 7b: layar X-ray memenuhi bingkai (monitor menghadap +X), dorong pelan
    scn.frame_set(F0); bpy.context.view_layer.update()
    mw = OBJ["xray"]["monitor"].matrix_world.translation
    cam("7b", (mw.x + 0.9, mw.y, mw.z + 0.02), (mw.x, mw.y, mw.z), 35, keys_loc=[(1.0, (mw.x + 0.62, mw.y, mw.z + 0.02))])
    # ---------- 7c: tangan bersarung satpam membuka tas jinjing pengunjung lain
    a, b, _ = RANGE["7c"]
    pindah(S, a, (MEJA[0], MEJA[1] + 0.7, 0))   # 2026-11-15: dulu +0,48 → tutup tas menembus wajah; pindah(S, b + 1, (MEJA[0], MEJA[1] + 0.72, 0))
    seketika(S, a, shL=(-1.95, 0.2, -0.15), elL=0.2, shR=(-1.95, -0.2, 0.15), elR=0.2, spine=(0.06, 0, 0), neck=(0.1, 0, 0))   # bahu tokoh ±0,93 m: lengan naik agar tidak menembus meja
    pose(S, a + 8, dur=12, shL=(-2.05, 0.25, -0.25), elL=0.15, shR=(-1.9, -0.1, 0.2), elR=0.25, spine=(0.08, 0, 0))
    pose(S, a + 28, dur=12, shL=(-2.0, 0.15, -0.1), elL=0.2, shR=(-1.95, -0.15, 0.1), elR=0.2, spine=(0.06, 0, 0))
    kunci(OBJ["tas"]["tutup"], "rotation_euler", [(1, (0, 0, 0)), (a + 10, (0, 0, 0)), (a + 24, (-1.7, 0, 0))])
    lihat_seketika(S, a, yaw=0.0, pitch=0.3)
    cam("7c", (1.95, -3.15, 1.35), (1.45, -1.8, 1.0), 32, keys_loc=[(1.0, (1.9, -3.0, 1.33))], dof=(OBJ["tas"]["root"], 4.0))
    # ---------- 8a: ransel dikembalikan, satpam tersenyum; Kamu tersenyum kecil, mengangguk
    a, b, _ = RANGE["8a"]
    seketika(S, a, shL=(-1.1, 0.15, -0.1), elL=0.6, shR=(-0.6, 0.1, 0.1), elR=0.9, spine=(0.15, 0, 0))
    kunci(rs, "location", [(a, (MEJA[0] - 0.1, MEJA[1], 1.11)), (a + 8, (MEJA[0] - 0.1, MEJA[1], 1.11)), (a + 24, (MEJA[0] + 0.05, MEJA[1] - 0.3, 1.12))])   # 2026-11-15: dulu −0,42 → mata Kamu menyentuh ransel
    pose(S, a + 6, dur=14, shL=(-1.35, 0.15, -0.1), elL=0.3, spine=(0.2, 0, 0))
    pose(K_, a + 14, dur=10, shL=(-1.1, 0.15, 0), elL=0.5, shR=(-1.1, -0.15, 0), elR=0.5)
    ekspresi_seketika(S, a, "senyum"); ekspresi(K_, a + 18, "senyum", dur=10)
    pose(K_, a + 34, dur=6, overshoot=0, neck=(0.3, 0, 0)); pose(K_, a + 42, dur=8, overshoot=0, neck=(0.0, 0, 0))
    cam("8a", (5.3, -2.8, 1.6), (1.5, -2.2, 1.1), 35, keys_loc=[(1.0, (5.1, -2.75, 1.6))])
    # ---------- 8b + akhir: Kamu (ransel di punggung) lewat gerbang & masuk mal; pengunjung berikutnya maju ke meja
    a, b, _ = RANGE["8b"]
    seketika(K_, a, shL=(0.05, 0.05, 0), elL=0.15, shR=(0.05, 0.05, 0), elR=0.15)
    seketika(S, a, shR=(-0.9, 0.15, 0.2), elR=0.9, shL=(0.0, 0.05, 0), elL=0.1, spine=(0.12, 0, 0))
    P.rute(K_, a + 8, [(MEJA[0] + 0.1, MEJA[1] - 0.95, 0), (0.6, -3.75, 0), (0.0, -4.0, 0), (0.0, 2.6, 0)], kec=1.1, jeda=8)   # 2026-11-15: memutar ke depan gerbang (dulu memotong miring → kepala menembus tiang)
    pintu = OBJ["pintu"]
    f_pintu = a + 8 + 29 + 8 + 14 + 8 + 48                  # mulai lurus ke pintu (dua belokan rute di atas) + 2 dtk
    for d, sx in zip(pintu, (-1, 1)):
        kunci(d, "location", [(1, (sx * 0.76, 0.05, 0)), (f_pintu - 14, (sx * 0.76, 0.05, 0)), (f_pintu, (sx * 2.1, 0.05, 0))])
    P.rute(TKH["p2"], a + 30, [(-0.2, -6.1, 0), (-0.8, -5.3, 0), (0.25, -4.0, 0), (MEJA[0] + 0.1, MEJA[1] - 0.95, 0)], kec=0.9)   # memutari p1
    lihat(S, a + 70, yaw=0.3, pitch=0.2, dur=10)
    cam("8b", (1.6, -6.0, 1.8), (0.5, -1.0, 1.4), 24, keys_loc=[(1.0, (3.0, -15.5, 8.2))], keys_tgt=[(1.0, (2.2, -4.0, 0.8))])
    a, b, _ = RANGE["akhir"]
    cam("akhir", (3.0, -15.5, 8.2), (2.2, -4.0, 0.8), 24)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
