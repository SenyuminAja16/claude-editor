"""Set A — koridor servis & tangga darurat mal Indonesia, siang hari ini (2, 6d, 6f, 7a, 7b). Satuan meter, skala tokoh rig.

Dinding pemisah di y = 0: koridor servis di y < 0 (x −1,6…1,6, plafon 2,8, neon putih), ruang tangga di y > 0 (lebih redup, kehijauan).
Pintu darurat ATAS di x 0 (engsel x −0,5) membuka ke +Y (ke tangga = arah keluar, klaim 2); palang perak di muka koridor (−Y).
Bordes atas y 0…1,7 (z 0) → anak tangga turun sepanjang +Y (18 × 0,167 m) → bordes bawah z −3 (y 6,74…8,6) → pintu darurat BAWAH
di dinding y 8,6 membuka ke +Y ke koridor bawah yang terang (bidang emisi).
2 Kamu (gelas es di tangan kiri) berjalan menyusuri koridor, tangan kanan mendorong palang, daun mengayun menjauh ke tangga, ia melangkah
masuk · 6d dekat palang + garis ukur (palang ≥ ½ lebar daun) · 6f dari atas tangga: Kamu turun, mendorong palang pintu bawah ·
7a dari bordes (sisi luar) rendah: pintu mengayun ke arah kamera, Kamu lewat · 7b dari koridor: pintu menutup sendiri, palang & EXIT.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import pintu as PN

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}; TKH = {}
rr = random.Random(81)
NAIK, JEJAK, NANAK = 0.1667, 0.28, 18
BORDES = 1.7
Y_BAWAH = BORDES + NANAK * JEJAK          # 6,74
Y_PINTU2 = Y_BAWAH + 1.86                 # 8,6


def bangun_dunia():
    Langit("#d8d8d0", "#d8d8d0", "#c8c8c0", 0.4)
    # ---------------- koridor servis (y < 0)
    vinil = P.mat_ubin("vinil_abu", "#b9bcbc", "#b0b3b3", "#8e9292", 0.6, rough=0.35, bintik="#a2a6a6")
    G(box("lantai_koridor", (3.4, 14, 0.1), (0, -7, -0.05), vinil, bevel=0))
    box("garis_lantai", (0.08, 13.5, 0.004), (-1.25, -7, 0.002), M_("kuning_lantai", "#e2b522"), bevel=0)
    box("garis_lantai2", (0.08, 13.5, 0.004), (1.25, -7, 0.002), M_("kuning_lantai", "#e2b522"), bevel=0)
    krem = mat_textured("dinding_krem", "#e6dfcf", "#ddd5c4", "cloth", 6, rough=0.85)
    for sx in (-1, 1):
        G(box("dinding_koridor", (0.12, 14, 2.9), (sx * 1.66, -7, 1.45), krem, bevel=0), 0.01)
        G(box("plint_koridor", (0.03, 14, 0.12), (sx * 1.59, -7, 0.06), M_("plint", "#6a6e70"), bevel=0), 0.004)
        box("lis_benturan", (0.04, 14, 0.18), (sx * 1.58, -7, 0.85), M_("lis_benturan", "#8a8e8a", rough=0.5), bevel=0.01)
    box("plafon_koridor", (3.4, 14, 0.06), (0, -7, 2.83), M_("plafon", "#e8e8e4", rough=0.9), bevel=0)
    neon = M_("neon_panel", "#ffffff", emit="#f2f6ff", strength=6.0)
    for y in (-1.6, -4.6, -7.6, -10.6):
        G(box("panel_neon", (0.6, 1.2, 0.04), (0, y, 2.79), neon, bevel=0.005), 0.004)
        L = lampu("neon", "AREA", 260, "#eef3ff", (0, y, 2.74), ukuran=1.0); arahkan(L, (0, y, 0))
    # pipa & kabel tray di plafon kiri
    for k, (x, z, r) in enumerate(((-1.35, 2.62, 0.05), (-1.2, 2.66, 0.035))):
        G(rod("pipa", (x, -13.8, z), (x, -0.1, z), r, M_("pipa", ("#c8ccd0", "#d04a3a")[k], metal=0.4, rough=0.4)), 0.004)
    G(box("tray_kabel", (0.3, 13.8, 0.05), (1.2, -7, 2.62), M_("tray", "#9ea2a6", metal=0.5, rough=0.4), bevel=0.005), 0.004)
    # dinding ujung (y 0) sisi koridor + pintu darurat atas
    for nm, sz, lc in (("dp_kiri", (1.1, 0.14, 2.9), (-1.1, 0, 1.45)), ("dp_kanan", (1.1, 0.14, 2.9), (1.1, 0, 1.45)),
                       ("dp_atas", (1.0, 0.14, 0.73), (0, 0, 2.535))):
        G(box(nm, sz, lc, krem, bevel=0), 0.008)
    OBJ["pintu"] = PN.pintu_darurat("pintu_atas", (0, 0, 0))
    exit_ = bidang("exit", 0.42, 0.16, (0, -0.1, 2.48), mat_gambar("exit_m", tekstur("exit.png"), emit=3.0), rot=(0, 0, 0))
    G(box("exit_kotak", (0.46, 0.06, 0.2), (0, -0.065, 2.48), M_("exit_bodi", "#e8ece8", rough=0.4), bevel=0.01), 0.004)
    lampu("exit_cahaya", "POINT", 6, "#3aff8a", (0, -0.35, 2.4), ukuran=0.2)
    # papan arah, APAR, tombol alarm, troli, kardus, pintu utilitas, CCTV
    bidang("arah_tangga", 1.0, 0.2, (1.595, -3.2, 1.95), mat_gambar("arah_m", tekstur("arah_tangga.png")), rot=(0, 0, math.pi / 2 + math.pi))
    apar = empty("apar", (-1.48, -2.4, 0))
    G(box("apar_kotak", (0.2, 0.36, 0.9), (0, 0, 1.15), M_("apar_kotak", "#c8261e", rough=0.4), parent=apar, bevel=0.02), 0.005)
    box("apar_kaca", (0.012, 0.28, 0.7), (0.1, 0, 1.15), mat_alpha("kaca_apar", "#e8f0f0", 0.3), parent=apar, bevel=0)
    G(cyl("apar_tabung", 0.07, 0.5, (0.02, 0, 1.0), M_("apar_tabung", "#d42a1e", rough=0.3), parent=apar, seg=16), 0.003)
    G(box("tombol_alarm", (0.06, 0.13, 0.13), (-1.58, -1.4, 1.4), M_("alarm_merah", "#d42a1e", rough=0.35), bevel=0.01), 0.003)
    sphere("tombol_alarm_k", 0.03, (-1.55, -1.4, 1.4), M_("alarm_kaca", "#f2f2f2", rough=0.2), seg=10)
    tr = empty("troli", (1.15, -5.2, 0)); tr.rotation_euler = (0, 0, 0.15)
    kuning = M_("troli_kuning", "#e8c020", rough=0.4)
    G(box("troli_ember", (0.45, 0.35, 0.3), (0, 0, 0.3), kuning, parent=tr, bevel=0.03), 0.004)
    G(rod("troli_gagang", (0, 0.18, 0.4), (0, 0.22, 1.0), 0.015, M_("abu_logam", "#8a8e92", metal=0.6, rough=0.3), parent=tr), 0.003)
    G(cyl("pel_tongkat", 0.012, 1.2, (0.12, -0.1, 0.8), M_("pel", "#3a6ab0"), parent=tr, seg=8), 0.002)
    for i, (x, y, z, s) in enumerate(((-1.25, -6.4, 0.2, 0.42), (-1.2, -6.9, 0.2, 0.38), (-1.24, -6.6, 0.58, 0.34))):
        G(box("kardus", (s, s * 1.2, s), (x, y, z), M_("kardus", "#b88a58", rough=0.85), rot=(0, 0, rr.uniform(-0.2, 0.2)), bevel=0.01), 0.005)
    for y in (-8.8, -11.6):
        G(box("pintu_utilitas", (0.05, 0.95, 2.1), (1.59, y, 1.05), M_("pintu_util", "#b8bcbe", rough=0.5), bevel=0.01), 0.006)
        G(box("kenop_util", (0.05, 0.12, 0.04), (1.555, y + 0.35, 1.0), M_("abu_logam", "#8a8e92", metal=0.6, rough=0.3), bevel=0.01), 0.002)
    G(sphere("cctv", 0.07, (-1.4, -0.6, 2.72), M_("cctv", "#1c1c1e", rough=0.2), scale=(1, 1, 0.8), seg=14), 0.003)
    box("dinding_ujung_jauh", (3.4, 0.1, 2.9), (0, -14, 1.45), krem, bevel=0)
    # ---------------- ruang tangga (y > 0)
    tg = mat_textured("dinding_tangga", "#c8d0c4", "#bcc4b8", "cloth", 6, rough=0.9)
    beton = mat_textured("beton", "#9a9a96", "#8e8e8a", "cloth", 5, rough=0.85)
    for nm, sz, lc in (("dp_kiri_t", (1.1, 0.12, 2.9), (-1.1, 0.13, 1.45)), ("dp_kanan_t", (1.1, 0.12, 2.9), (1.1, 0.13, 1.45)),
                       ("dp_atas_t", (1.0, 0.12, 0.73), (0, 0.13, 2.535))):
        box(nm, sz, lc, tg, bevel=0)
    G(box("bordes_atas", (2.6, BORDES, 0.2), (0, BORDES / 2 + 0.07, -0.1), beton, bevel=0), 0.008)
    kn = M_("tepi_kuning", "#f0c419", rough=0.5); hit = M_("tepi_hitam", "#1c1c1c", rough=0.5)
    for i in range(NANAK):
        y0 = BORDES + i * JEJAK; z = -(i + 1) * NAIK
        G(box("anak_tangga", (1.3, JEJAK, NAIK), (-0.55, y0 + JEJAK / 2, z + NAIK / 2), beton, bevel=0.004), 0.006)
        box("tepi", (1.3, 0.05, 0.012), (-0.55, y0 + 0.025, z + NAIK + 0.002), kn if i % 2 == 0 else hit, bevel=0)
    G(box("bordes_bawah", (2.6, Y_PINTU2 - Y_BAWAH, 0.2), (0, (Y_BAWAH + Y_PINTU2) / 2, -3.1), beton, bevel=0), 0.008)
    for sx in (-1, 1):
        G(box("dinding_tangga_s", (0.12, Y_PINTU2 + 0.2, 6.2), (sx * 1.36, Y_PINTU2 / 2, -0.2), tg, bevel=0), 0.01)
    G(box("lis_tangga_hijau", (0.02, Y_PINTU2, 0.9), (-1.29, Y_PINTU2 / 2, 0.45), M_("cat_hijau_tua", "#3e6a52", rough=0.6), bevel=0), 0.004)
    # sisi kanan tangga: lubang tangga + railing (tangga balik ke atas di x > 0 di belakang railing)
    G(box("tangga_naik_dinding", (0.12, Y_BAWAH - BORDES, 3.0), (0.1, (BORDES + Y_BAWAH) / 2, -1.6), tg, bevel=0), 0.01)
    rel = M_("rel_besi", "#2e5a44", metal=0.4, rough=0.4)
    a = Vector((0.0, BORDES, 0.95)); b = Vector((0.0, Y_BAWAH, -3 + 0.95))
    G(rod("pegangan", tuple(a), tuple(b), 0.025, rel), 0.004)
    for k in range(7):
        t = k / 6; p = a.lerp(b, t); G(rod("tiang_rel", tuple(p), tuple(p - Vector((0, 0, 0.95))), 0.015, rel), 0.003)
    G(rod("pegangan_dinding", (-1.27, BORDES, 0.9), (-1.27, Y_BAWAH, -2.1), 0.02, rel), 0.003)
    box("plafon_tangga", (2.8, Y_PINTU2 + 0.3, 0.1), (0, Y_PINTU2 / 2, 2.9), tg, bevel=0)
    box("dinding_ujung_tangga", (2.8, 0.1, 2.0), (0, Y_PINTU2 + 0.1, 1.0), tg, bevel=0)
    # lampu tangga redup kehijauan + lampu darurat
    for y, z in ((0.9, 2.6), (Y_BAWAH + 0.6, -0.6)):
        G(box("lampu_tangga", (0.4, 0.12, 0.08), (-1.25, y, z), M_("lampu_tangga", "#f4fff4", emit="#e0ffe8", strength=4.0), bevel=0.01), 0.003)
        lampu("cahaya_tangga", "POINT", 90, "#d8f0dc", (-1.0, y, z - 0.2), ukuran=0.4)
    box("nomor_lantai", (0.01, 0.3, 0.3), (-1.29, 1.2, 1.7), M_("papan_lantai", "#1c3a2a", rough=0.4), bevel=0)
    # pintu bawah di y Y_PINTU2 (membuka ke +Y ke koridor bawah terang)
    for nm, sz, lc in (("dpb_kiri", (0.85, 0.14, 2.9), (-0.93, Y_PINTU2, -1.55)), ("dpb_kanan", (0.85, 0.14, 2.9), (0.93, Y_PINTU2, -1.55)),
                       ("dpb_atas", (1.0, 0.14, 0.73), (0, Y_PINTU2, -0.465))):
        G(box(nm, sz, lc, tg, bevel=0), 0.008)
    OBJ["pintu2"] = PN.pintu_darurat("pintu_bawah", (0, Y_PINTU2, -3.0), kaca=True)
    bidang("exit2", 0.42, 0.16, (0, Y_PINTU2 - 0.1, -0.52), mat_gambar("exit_m", tekstur("exit.png"), emit=3.0))
    G(box("koridor_bawah_lantai", (6, 6, 0.1), (0, Y_PINTU2 + 3, -3.05), vinil, bevel=0))
    box("koridor_bawah_terang", (6, 0.1, 4), (0, Y_PINTU2 + 4.5, -1.0), M_("terang_bawah", "#ffffff", emit="#fff8ec", strength=3.5), bevel=0)
    L = lampu("koridor_bawah_L", "AREA", 900, "#fff4e0", (0, Y_PINTU2 + 2.5, -0.4), ukuran=3.0); arahkan(L, (0, Y_PINTU2, -2.5))
    isi = lampu("isi_tangga", "AREA", 70, "#c8e0d0", (0.5, 3.5, 1.5), ukuran=3.0); arahkan(isi, (0, 3, -2))
    # garis ukur 6d (palang ≥ ½ lebar daun): putih = lebar daun, jingga = panjang palang
    D = OBJ["pintu"]
    w = D["w"]; y = -0.2
    g1 = PN.garis_ukur("ukur_daun", (-w / 2 + 0.01, y, 0.62), (w / 2 - 0.01, y, 0.62), warna="#ffffff", kuat=3.0)
    g2 = PN.garis_ukur("ukur_palang", (-w / 2 + D["palang_x0"] + 0.05, y, 1.13), (-w / 2 + D["palang_x1"] - 0.05, y, 1.13), warna="#ff9a2e")
    for g in (g1, g2): tampak_shot(g, ["6d"])


def teleport(Q, f, loc, rotz=None):
    """pindah() mengunci nilai SEKARANG di f−1; raih() memanggil frame_set → nilai sekarang bisa nilai frame lain. Evaluasi dulu f−1."""
    scn.frame_set(f - 1); bpy.context.view_layer.update()
    U.pindah(Q, f, loc, rotz=rotz)


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun_tokoh():
    K_ = T("Kamu", (0, -4.0, 0), math.pi, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    TKH["kamu"] = K_
    D = OBJ["pintu"]; D2 = OBJ["pintu2"]
    # gelas es di tangan kiri sepanjang set
    a2, b2, _ = RANGE["2"]
    pose(K_, a2 - 30, dur=1, overshoot=0, shL=(-0.55, 0.12, 0.1), elL=1.55)
    scn.frame_set(a2 - 20); bpy.context.view_layer.update()
    gl = PN.gelas_es("gelas"); U.pegang(K_, "L", gl, dz=-0.05)
    # ---------- 2: berjalan → dorong palang → melangkah ke bordes
    tiba = P.rute(K_, a2 - 6, [(0.12, -3.3, 0), (0.12, -0.62, 0)], kec=1.15, jeda=0, lengan=False)
    f_dorong = K(  "2", "membuka") - 4
    tiba = min(tiba, f_dorong - 2)
    P.raih(K_, "R", PN.titik_palang(D, 0, dx=0.05), f_dorong - 9, dur=8, ujung=(0, 0, -0.06))
    PN.tekan_palang(D, f_dorong, lepas=f_dorong + 16)
    PN.buka(D, [(f_dorong, 0), (f_dorong + 8, 36), (f_dorong + 16, 78), (f_dorong + 30, 93), (f_dorong + 44, 96)])
    # Kamu ikut melangkah sambil tangan tetap di palang 10 frame pertama
    jalan(K_, f_dorong + 2, f_dorong + 46, (0.12, -0.62, 0), (0.1, 1.15, 0), langkah=9, lengan=False)
    P.raih(K_, "R", PN.titik_palang(D, 30, dx=0.05), f_dorong + 2, dur=7, ujung=(0, 0, -0.06))
    pose(K_, f_dorong + 13, dur=10, shR=(0.0, 0.05, 0), elR=0.15)
    putar(K_, f_dorong + 40, math.pi + 0.0, dur=8)
    # ---------- 6d: tidak ada Kamu (dekat palang) — sembunyikan dengan teleport jauh
    a6d, _, _ = RANGE["6d"]
    teleport(K_, a6d, (0, -20, 0), rotz=math.pi)
    # ---------- 6f: turun tangga lalu dorong palang pintu bawah
    a6f, b6f, _ = RANGE["6f"]
    p0 = Vector((-0.55, BORDES + 6 * JEJAK, -6 * NAIK)); teleport(K_, a6f, tuple(p0), rotz=math.pi)
    f = a6f
    for i in range(6, NANAK):
        y = BORDES + (i + 1) * JEJAK; z = -(i + 1) * NAIK
        jalan(K_, f, f + 7, tuple(K_["root"].location), (-0.55, y, z), langkah=7, lengan=False)
        K_["root"].location = (-0.55, y, z); f += 7
    jalan(K_, f, f + 26, (-0.55, Y_BAWAH, -3.0), (0.12, Y_PINTU2 - 0.6, -3.0), langkah=9, lengan=False)
    f_dorong2 = f + 24
    P.raih(K_, "R", PN.titik_palang(D2, 0, dx=0.05), f_dorong2 - 8, dur=8, ujung=(0, 0, -0.06))
    PN.tekan_palang(D2, f_dorong2, lepas=f_dorong2 + 14)
    PN.buka(D2, [(1, 0), (f_dorong2, 0), (f_dorong2 + 6, 38), (f_dorong2 + 13, 80), (f_dorong2 + 26, 93)])
    jalan(K_, f_dorong2 + 6, min(b6f, f_dorong2 + 54), (0.12, Y_PINTU2 - 0.6, -3.0), (-0.05, Y_PINTU2 + 1.2, -3.0), langkah=9, lengan=False)
    pose(K_, f_dorong2 + 8, dur=10, shR=(0.0, 0.05, 0), elR=0.15)
    # pintu atas tertutup di 6d, 6f, awal 7a
    PN.buka(D, [(a6d - 1, 96), (a6d, 0)], interp="CONSTANT")
    # ---------- 7a: dari bordes, pintu atas mengayun ke kamera, Kamu lewat ke tangga
    a7, b7, _ = RANGE["7a"]
    teleport(K_, a7, (0.12, -1.3, 0), rotz=math.pi)
    f_d7 = a7 + 26
    P.rute(K_, a7 + 4, [(0.12, -1.3, 0), (0.12, -0.62, 0)], kec=1.0, jeda=0, lengan=False)
    P.raih(K_, "R", PN.titik_palang(D, 0, dx=0.05), f_d7 - 9, dur=8, ujung=(0, 0, -0.06))
    PN.tekan_palang(D, f_d7, lepas=f_d7 + 14)
    PN.buka(D, [(f_d7, 0), (f_d7 + 10, 34), (f_d7 + 20, 76), (f_d7 + 34, 94), (f_d7 + 50, 96)])
    # lewat sedikit lebih jauh dari kamera (x −0.12, pratinjau Colab: wajah raksasa terpotong di x 0.0)
    jalan(K_, f_d7 + 2, f_d7 + 46, (0.12, -0.62, 0), (-0.12, 1.5, 0), langkah=9, lengan=False)
    jalan(K_, f_d7 + 47, f_d7 + 64, (-0.12, 1.5, 0), (-0.45, 2.5, -0.5), langkah=9, lengan=False)
    P.raih(K_, "R", PN.titik_palang(D, 30, dx=0.05), f_d7 + 2, dur=7, ujung=(0, 0, -0.06))
    pose(K_, f_d7 + 13, dur=10, shR=(0.0, 0.05, 0), elR=0.15)
    # ---------- 7b: pintu menutup sendiri (pengatup), Kamu sudah pergi
    a7b, b7b, _ = RANGE["7b"]
    teleport(K_, a7b, (0, -20, 0), rotz=math.pi)
    PN.buka(D, [(a7b - 1, 96), (a7b, 88), (a7b + 30, 60), (a7b + 70, 14), (a7b + 84, 0), (a7b + 88, 1.2), (a7b + 92, 0)])
    pv = D["palang"]
    for f_, v in ((a7b, 0.0), (a7b + 84, 0.0), (a7b + 86, 0.012), (a7b + 92, 0.0)):
        pv.location = (0, v, 0); pv.keyframe_insert("location", index=1, frame=f_)


def bangun_kamera():
    K_ = TKH["kamu"]
    # 2: sisi koridor, 3/4 belakang-kanan, Kamu masuk bingkai lalu mendorong; daun menjauh ke tangga
    cam("2", (1.3, -2.2, 1.5), (-0.15, 0.2, 1.05), 28, keys_loc=[(1.0, (1.1, -1.5, 1.45))], keys_tgt=[(1.0, (-0.1, 1.0, 0.9))], goyang=0.0015)
    # 6d: dekat palang dari koridor, lurus
    cam("6d", (0.12, -1.9, 1.12), (0.0, 0.0, 1.02), 35, goyang=0.0008)
    # 6f: dari atas tangga, ikut turun
    cam("6f", (-0.2, BORDES + 0.1, 1.45), (-0.4, BORDES + 2.5, -1.2), 26,
        keys_loc=[(0.6, (-0.2, BORDES + 2.6, -0.4)), (1.0, (-0.2, BORDES + 4.0, -1.3))],
        keys_tgt=[(0.6, (-0.3, Y_BAWAH + 0.6, -2.4)), (1.0, (-0.1, Y_PINTU2 + 0.6, -2.2))], goyang=0.002)
    # 7a: bordes, rendah, sisi luar pintu
    cam("7a", (0.62, 1.45, 0.45), (-0.05, -0.6, 1.25), 22, keys_loc=[(1.0, (0.7, 1.6, 0.5))], goyang=0.0012)
    # 7b: koridor, dekat, pintu menutup ke arah kamera; palang & EXIT
    cam("7b", (0.18, -1.75, 1.25), (0.0, 0.0, 1.55), 30, keys_loc=[(1.0, (0.15, -1.45, 1.22))], goyang=0.0008)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
