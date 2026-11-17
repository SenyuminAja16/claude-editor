"""Set A — dapur rumah Indonesia, malam hari ini (1a, 1b, 6a). Satuan meter, skala nyata (botol ±10 cm).

Hanya tangan "Kamu" (lengan hoodie abu-hijau, kulit sawo matang) — tangan close-up skala nyata (pustaka.tangan), bukan rig tokoh.
Botol obat Indonesia (tutup biru, foil perak) berdiri di meja dapur di titik asal (permukaan meja z = MEJA).
1a: tangan kiri memegang badan botol, tangan kanan memutar tutup lalu mengangkatnya → foil terlihat.
1b: makro — telunjuk kanan menusuk foil (*kres*), foil sobek.
6a: botol kedua (tutup sudah lepas, tergeletak), tangan kiri memiringkan botol ke lampu, telunjuk berhenti di atas foil utuh, memeriksa,
    lalu menusuk di akhir kalimat.
"""
import math
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
MEJA = 0.9
OBJ = {}
KULIT, HOODIE = "#8d5b3c", "#6f8a6a"


def rot_dari(xw, yw, zw):
    """Euler dari sumbu lokal X, Y, Z yang dipetakan ke vektor dunia (kolom matriks)."""
    return Matrix((xw, yw, zw)).transposed().to_euler()


def bangun_dunia():
    Langit("#0b0f18", "#101828", "#0a0e17", 0.3)
    # ---- meja dapur keramik, dinding ubin, rak piring, jendela berteralis
    ubin = P.mat_ubin("ubin_meja", "#e9e4da", "#e2dccf", "#b8b0a0", 0.15, rough=0.2)
    G(box("meja_dapur", (2.4, 0.7, 0.05), (0.2, 0.2, MEJA - 0.025), ubin, bevel=0.004), 0.004)
    G(box("lemari_bawah", (2.4, 0.66, MEJA - 0.05), (0.2, 0.22, (MEJA - 0.05) / 2), mat_textured("lemari", "#8a6446", "#76543a", "wood", 3, rough=0.5), bevel=0.01), 0.006)
    dind = P.mat_ubin("ubin_dinding", "#cfe1dc", "#c4d8d2", "#9fb3ad", 0.2, rough=0.25, bidang_="xz")
    box("dinding", (3.4, 0.05, 2.0), (0.2, 0.58, MEJA + 0.95), dind, bevel=0)
    box("dinding_bwh", (3.4, 0.05, MEJA), (0.2, 0.58, MEJA / 2), mat("cat_dapur", "#d9cfb5", rough=0.85), bevel=0)
    # jendela berteralis (kiri belakang) — malam di luar
    G(box("kusen", (0.8, 0.06, 0.7), (-0.55, 0.55, MEJA + 0.75), mat("kusen", "#e8e2d6", rough=0.5), bevel=0.01), 0.004)
    box("kaca_malam", (0.72, 0.01, 0.62), (-0.55, 0.53, MEJA + 0.75), mat("malam", "#14213a", emit="#1b2c4c", strength=0.5), bevel=0)
    for i in range(5):
        rod("teralis", (-0.85 + i * 0.15, 0.51, MEJA + 0.45), (-0.85 + i * 0.15, 0.51, MEJA + 1.05), 0.006, mat("besi", "#2d2f33", metal=0.6))
    # magic com, termos, galon, rak piring, gelas, kotak P3K, sendok di gelas
    G(cyl("magic_com", 0.13, 0.2, (0.85, 0.32, MEJA + 0.1), mat("mc", "#f1efe9", rough=0.35), bevel=0.03), 0.004)
    G(sphere("mc_tutup", 0.13, (0.85, 0.32, MEJA + 0.2), mat("mc2", "#e7a2b4", rough=0.35), scale=(1, 1, 0.45)), 0.004)
    G(cyl("termos", 0.065, 0.32, (0.55, 0.38, MEJA + 0.16), mat("termos", "#c94f3d", rough=0.35), bevel=0.01), 0.004)
    G(cyl("termos_tutup", 0.05, 0.05, (0.55, 0.38, MEJA + 0.345), mat("termos2", "#e8e2d6", rough=0.35), bevel=0.01), 0.004)
    G(cyl("galon", 0.14, 0.38, (1.25, 0.3, MEJA + 0.19), mat_alpha("galon", "#bfe0f2", 0.45), bevel=0.03), 0.004)
    rp = mat("rak_piring", "#d8dde2", metal=0.6, rough=0.3)
    for i in range(6):
        G(cyl("piring", 0.11, 0.012, (-0.5 + i * 0.03, 0.42, MEJA + 0.13), mat("piring", "#f6f4ee", rough=0.3), rot=(0, math.pi / 2 - 0.25, 0), bevel=0.003), 0.003)
    box("rak_piring", (0.3, 0.2, 0.02), (-0.43, 0.42, MEJA + 0.02), rp, bevel=0.003)
    gls = mat_alpha("gelas", "#e8f0f2", 0.3, rough=0.05)
    G(cyl("gelas_air", 0.033, 0.1, (0.17, 0.12, MEJA + 0.05), gls, bevel=0), 0.002)
    cyl("air", 0.03, 0.07, (0.17, 0.12, MEJA + 0.037), mat_alpha("air", "#cfe8f4", 0.25), bevel=0)
    G(box("p3k", (0.2, 0.12, 0.09), (-0.28, 0.2, MEJA + 0.045), mat("p3k", "#f4f4ef", rough=0.4), bevel=0.008), 0.003)
    box("p3k_tanda", (0.06, 0.002, 0.045), (-0.28, 0.139, MEJA + 0.05), mat("p3k_hijau", "#2fa84f", rough=0.5), bevel=0)
    box("p3k_tutup", (0.2, 0.12, 0.004), (-0.28, 0.26, MEJA + 0.15), mat("p3k", "#f4f4ef", rough=0.4), rot=(1.2, 0, 0), bevel=0.002)
    # ---- cahaya: lampu dapur kuning hangat (atas), jendela biru, isi lemah
    la = lampu("lampu_dapur", "AREA", 55, "#ffd39a", (0.15, -0.15, MEJA + 1.1), ukuran=0.5); arahkan(la, (0, 0.05, MEJA))
    lj = lampu("jendela", "AREA", 12, "#7f9fe0", (-0.55, 0.45, MEJA + 0.75), ukuran=0.6); arahkan(lj, (0.1, -0.2, MEJA + 0.1))
    l1b = lampu("isi_1b", "AREA", 0, "#ffe2c0", (0.2, -0.35, MEJA + 0.3), ukuran=0.4); arahkan(l1b, (0, 0, MEJA + 0.11))   # makro 1b: ujung jari tidak gelap
    per_shot(l1b.data, "energy", {"1b": 9.0}, 0.0)
    li = lampu("isi", "AREA", 14, "#9aa6c8", (0.6, -0.9, MEJA + 0.6), ukuran=1.5); arahkan(li, (0, 0, MEJA + 0.05))
    OBJ["lampu"] = la


HADAP = -0.96        # botol diputar supaya muka label (+X lokal) menghadap kamera di kanan-depan; tangan kiri di sisi belakang-kiri


def tangan_kiri_pegang(nama, botol_root, z=0.035):
    """Tangan kiri menggenggam badan botol dari kiri: telapak ke botol (+X), jari ke depan (−Y) lalu melingkar, jempol ke atas."""
    Tg = P.tangan(nama, (0, 0, 0), kulit=KULIT, lengan=HOODIE, jempol_y=1)
    Tg["root"].rotation_euler = rot_dari((0, -1, 0), (0, 0, 1), (-1, 0, 0))   # X→−Y, Y→+Z (jempol atas), Z→−X (telapak → +X)
    Tg["root"].location = (-0.047, 0.06, z)
    Tg["root"].parent = botol_root
    P.jari_pose(Tg, 1, (0.85, 0.9, 0.9, 0.85), dur=1, jempol=(0.3, 0.5, 0.6))
    return Tg


def telunjuk(nama, f0):
    """Tangan kanan dari kanan-atas, telunjuk lurus miring ke kiri-bawah (terlihat dari samping), telapak ke bawah. → (Tg, akar(target, dz))."""
    Tg = P.tangan(nama, (0, 0, 0), kulit=KULIT, lengan=HOODIE, jempol_y=1)
    X = Vector((-0.64, 0, -0.77)); Y = Vector((0, -1, 0)); Tg["root"].rotation_euler = rot_dari(X, Y, X.cross(Y))
    P.jari_pose(Tg, f0, (0.0, 1.0, 1.0, 1.0), dur=1, jempol=(0.6, 0.7, -0.5))
    ujung = Vector((0.127, 0.027, 0)); R = Tg["root"].rotation_euler.to_matrix()
    return Tg, (lambda tgt, dz: tuple(Vector(tgt) + Vector((0, 0, dz)) - R @ ujung))


def bangun_1a_1b():
    B = P.botol_obat("botol1", (0, 0, MEJA + 0.001), jenis="id", segel=True); OBJ["b1"] = B
    B["root"].rotation_euler.z = HADAP
    TgL = tangan_kiri_pegang("tgnL1", B["root"])
    a, b, _ = RANGE["1a"]
    # tangan kanan menggenggam tutup dari atas: ujung jari di sisi jauh, jempol di sisi dekat; berputar di poros tutup
    tutup = B["tutup"]; mulut = B["mulut"]
    poros = empty("poros_tutup", (0, 0, mulut), B["root"])
    TgR = P.tangan("tgnR1", (0, 0, 0), kulit=KULIT, lengan=HOODIE, jempol_y=1)
    TgR["root"].parent = poros
    rz = math.pi - 0.4 - HADAP                                         # jari ke kiri-belakang, lengan dari kanan, jempol di depan
    TgR["root"].rotation_euler = (0, 0, rz)
    TgR["root"].location = Vector((0, 0, 0.034)) - Matrix.Rotation(rz, 3, "Z") @ Vector((0.068, 0, 0))
    P.jari_pose(TgR, a, (0.7, 0.75, 0.75, 0.7), dur=1, jempol=(0.6, 0.3, 1.2))
    # putar: tiga puntiran pergelangan (maju memutar tutup, balik mengambil pegangan baru) — lengan tetap datang dari kanan, tidak mengitari botol
    # (pemilik 2026-11-17: lengan yang ikut berputar 170° tampak seperti tangan terlepas dari badan)
    f_lepas = K("1a", "padahal") - 3
    tgn = [(a, 0.15), (a + 11, 0.8), (a + 16, 0.15), (a + 27, 0.8), (a + 32, 0.15), (f_lepas, 0.8)]
    ttp = [(a, 0.0), (a + 11, 0.65), (a + 16, 0.65), (a + 27, 1.3), (a + 32, 1.3), (f_lepas, 1.95)]
    for ob, putar in ((poros, tgn), (tutup, ttp)):
        P.gerak(ob, [(f, (0, 0, v)) for f, v in putar], "rotation_euler")
        z0 = ob.location.z
        P.gerak(ob, [(f_lepas, (0, 0, z0)), (f_lepas + 12, (0.1, -0.06, z0 + 0.15))])
    # 1b: makro — telunjuk menusuk foil
    a2, b2, _ = RANGE["1b"]
    TgT, akar = telunjuk("tgnR1b", a2)
    tgt = (0.002, 0.0, MEJA + mulut + 0.0004)
    f_tusuk = K("1b", "sakit")
    P.gerak(TgT["root"], [(a2, akar(tgt, 0.07)), (f_tusuk - 6, akar(tgt, 0.012)), (f_tusuk, akar(tgt, -0.006)),
                          (f_tusuk + 8, akar(tgt, -0.004)), (b2, akar(tgt, 0.035))])
    P.sobekkan(B["foil"], f_tusuk)
    U.tampak_shot(TgR["root"], ["1a"]); U.tampak_shot(tutup, ["1a"]); U.tampak_shot(TgL["root"], ["1a", "1b"])
    U.tampak_shot(TgT["root"], ["1b"]); U.tampak_shot(B["root"], ["1a", "1b"])
    OBJ["t1b"] = f_tusuk
    return B


def bangun_6a():
    B = P.botol_obat("botol6", (0, 0, MEJA + 0.001), jenis="id", segel=True); OBJ["b6"] = B
    B["tutup"].parent = None
    B["tutup"].location = (0.13, -0.05, MEJA + 0.0195); B["tutup"].rotation_euler = (math.pi / 2, 0, 0.6)   # tutup tergeletak
    a, b, _ = RANGE["6a"]
    TgL = tangan_kiri_pegang("tgnL6", B["root"])
    # angkat & miringkan botol ke arah lampu (memeriksa foil), tahan, turunkan lagi, lalu telunjuk menusuk
    f_periksa = K("6a", "memeriksa"); f_tusuk = K("6a", "tidak", akhir=True) - 4
    rest = (0, 0, MEJA + 0.001)
    P.gerak(B["root"], [(a, rest), (a + 14, (0.0, -0.01, MEJA + 0.07)), (f_periksa + 18, (0.0, -0.01, MEJA + 0.07)),
                        (f_periksa + 32, rest)])
    P.gerak(B["root"], [(a, (0, 0, HADAP)), (a + 14, (-0.35, 0.2, HADAP)), (f_periksa + 18, (-0.38, 0.25, HADAP + 0.15)),
                        (f_periksa + 32, (0, 0, HADAP))], "rotation_euler")
    TgT, akar = telunjuk("tgnR6", a)
    tgt = (0.002, 0.0, MEJA + B["mulut"] + 0.0004)
    luar = lambda dz: tuple(Vector(akar(tgt, dz)) + Vector((0.64, 0, 0.77)) * 0.34)   # di luar bingkai (kanan-atas) sampai botol diturunkan
    P.gerak(TgT["root"], [(a, luar(0.05)), (f_periksa + 20, luar(0.05)), (f_periksa + 34, akar(tgt, 0.05)), (f_tusuk - 8, akar(tgt, 0.012)),
                          (f_tusuk, akar(tgt, -0.006)), (b, akar(tgt, -0.004))])
    P.sobekkan(B["foil"], f_tusuk)
    U.tampak_shot(B["root"], ["6a"]); U.tampak_shot(B["tutup"], ["6a"])
    U.tampak_shot(TgL["root"], ["6a"]); U.tampak_shot(TgT["root"], ["6a"])


def bangun():
    bangun_dunia()
    bangun_1a_1b()
    bangun_6a()
    z = MEJA
    cam("1a", (0.21, -0.31, z + 0.17), (0.0, 0.0, z + 0.08), 50, keys_loc=[(1.0, (0.19, -0.28, z + 0.16))])
    cam("1b", (0.03, -0.2, z + 0.13), (0.0, 0.0, z + 0.1), 85, keys_loc=[(1.0, (0.025, -0.18, z + 0.125))])
    cam("6a", (0.25, -0.36, z + 0.28), (0.0, 0.0, z + 0.09), 50, keys_loc=[(1.0, (0.21, -0.31, z + 0.25))])
