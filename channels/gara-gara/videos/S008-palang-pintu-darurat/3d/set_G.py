"""Set G — toko perkakas Indianapolis 1903 (5b siang) + G-belakang: ruang belakang toko, malam (5e). Satuan meter.
Toko GENERIK tanpa nama Vonnegut (papan "HARDWARE" saja). Klaim 9–10. Prinzler & DuPont generik (teater.prinzler/dupont).

Toko: konter kayu panjang di y 0,6 (sumbu X), Prinzler di belakang konter (y 1,2, menghadap −Y), rak laci berlabel di dinding y 2,4,
rak engsel/gembok/kunci, lampu gantung; jendela etalase di y −3,2 (cahaya siang). Papan HARDWARE di atas etalase (dalam, terbalik tidak
ditampilkan). 5b: Prinzler menata kunci & engsel kuningan di konter.
Ruang belakang di x 20: meja gambar miring dengan kertas gambar teknik (palang melintang), lampu meja hijau, maket pintu kecil;
Prinzler & DuPont membungkuk, pensil menggores (5e).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import teater as TT

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(1910)
BX = 20.0


def M_(n, c, **k):
    return P.M(n, c, **k)


def rak_laci(nama, loc, kol=12, baris=8, w=3.6, h=2.2):
    root = empty(nama, loc)
    ky = mat_textured("kayu_laci", "#6a4428", "#5a3820", "wood", 3, rough=0.5)
    G(box(nama + "_badan", (w, 0.4, h), (0, 0, h / 2 + 0.6), ky, parent=root, bevel=0.01), 0.008)
    lbl = mat_gambar("label_laci_m", tekstur("label_laci.png"))
    kn = M_("kenop_laci", "#c8a03a", metal=0.85, rough=0.3)
    dw = w / kol; dh = h / baris
    for i in range(kol):
        for j in range(baris):
            x = -w / 2 + (i + 0.5) * dw; z = 0.6 + (j + 0.5) * dh
            G(box(nama + "_laci", (dw - 0.02, 0.03, dh - 0.02), (x, -0.21, z), ky, parent=root, bevel=0.004), 0.002)
            bidang(nama + "_label", dw * 0.55, dh * 0.22, (x, -0.228, z + dh * 0.18), lbl, parent=root)
            sphere(nama + "_kenop", 0.012, (x, -0.235, z - dh * 0.12), kn, seg=8, parent=root)
    return root


def bangun_toko():
    Langit("#e8e0d0", "#e8e0d0", "#d8d0c0", 0.6)
    lantai = mat_textured("lantai_papan_toko", "#7a5a3a", "#6a4a2e", "wood", 3, rough=0.6)
    G(box("lantai", (10, 8, 0.1), (0, -0.4, -0.05), lantai, bevel=0))
    dd = mat_textured("dinding_toko", "#d8cba8", "#c8bb98", "cloth", 6, rough=0.85)
    G(box("dinding_blk", (10, 0.1, 4), (0, 2.65, 2), dd, bevel=0))
    for sx in (-1, 1): G(box("dinding_s", (0.1, 8, 4), (sx * 5, -0.4, 2), dd, bevel=0))
    box("plafon", (10, 8, 0.1), (0, -0.4, 4.0), mat_textured("plafon_seng", "#c8c0a8", "#b8b098", "cloth", 12, rough=0.6), bevel=0)
    rak_laci("laci", (-1.0, 2.4, 0))
    ky = mat_textured("kayu_konter", "#5a3a22", "#4a2e1a", "wood", 3, rough=0.45)
    G(box("konter", (5.2, 0.6, 0.7), (0, 0.6, 0.35), ky, bevel=0.02), 0.008)
    G(box("konter_atas", (5.4, 0.7, 0.05), (0, 0.6, 0.725), mat_textured("kayu_konter_atas", "#6a4428", "#5a3820", "wood", 3, rough=0.35), bevel=0.01), 0.006)
    # barang di konter: kunci, engsel, gembok kuningan, timbangan, kotak
    ku = M_("kuningan", "#c8a03a", metal=0.85, rough=0.3)
    OBJ["barang"] = []
    for k in range(9):
        x = -1.6 + k * 0.32
        if k % 3 == 0:
            o = G(box(f"engsel{k}", (0.1, 0.012, 0.14), (x, 0.5, 0.755), ku, rot=(math.pi / 2, 0, rr.uniform(-0.3, 0.3)), bevel=0.003), 0.002)
        elif k % 3 == 1:
            o = G(box(f"gembok{k}", (0.07, 0.03, 0.08), (x, 0.5, 0.785), ku, bevel=0.012), 0.002)
            G(torus(f"gembok_lengkung{k}", 0.025, 0.006, (x, 0.5, 0.835), M_("besi_lengkung", "#8a8a8e", metal=0.8, rough=0.3), rot=(math.pi / 2, 0, 0), seg=12), 0.001)
        else:
            o = G(box(f"kunci_pintu{k}", (0.12, 0.08, 0.03), (x, 0.5, 0.76), M_("besi_kunci", "#5a5650", metal=0.7, rough=0.35), bevel=0.006), 0.002)
        OBJ["barang"].append(o)
    G(box("kotak_kayu", (0.5, 0.35, 0.22), (1.8, 0.62, 0.86), mat_textured("kotak", "#a88a5a", "#98784a", "wood", 4, rough=0.7), bevel=0.01), 0.004)
    G(cyl("timbangan", 0.15, 0.02, (2.2, 0.6, 1.1), ku, seg=20), 0.003)
    G(box("timbangan_badan", (0.2, 0.2, 0.35), (2.2, 0.6, 0.92), M_("timbangan_hitam", "#2a2a2a", rough=0.4), bevel=0.02), 0.004)
    # rak gantung alat di dinding kiri
    for j in range(6):
        for i in range(4):
            G(cyl("alat_gantung", 0.02, 0.4, (-4.9, -1.5 + i * 0.5, 1.4 + j * 0.3), M_("gagang_alat", ("#8a5a32", "#5a5a5e")[(i + j) % 2], rough=0.5),
                  rot=(math.pi / 2, 0, 0.3), seg=8), 0.002)
    # etalase + cahaya siang
    G(box("etalase_kusen", (10, 0.15, 0.6), (0, -3.2, 0.3), ky, bevel=0.01), 0.006)
    box("etalase_kaca", (8, 0.05, 2.6), (0, -3.25, 1.9), mat_alpha("kaca_etalase", "#e8f0f0", 0.12), bevel=0)
    box("luar", (14, 0.1, 6), (0, -5, 2.5), mat("luar_siang", "#ffffff", emit="#f4f0e4", strength=2.2), bevel=0)
    bidang("papan_hardware", 2.4, 0.45, (0, -3.1, 3.5), mat_gambar("hardware_m", tekstur("hardware.png"), emit=0.2), rot=(0, 0, math.pi))
    sun = lampu("siang", "AREA", 1800, "#fff4e0", (0, -3.6, 2.6), ukuran=6.0); arahkan(sun, (0, 1.0, 0.6))
    for x in (-2.0, 0.5, 2.8):
        G(cyl("lampu_gantung_tali", 0.008, 1.0, (x, 0.4, 3.5), M_("tali_lampu", "#2a2a2a"), seg=6), 0.001)
        G(cyl("lampu_gantung", 0.22, 0.18, (x, 0.4, 2.95), M_("tudung_lampu", "#2f4a3a", metal=0.3, rough=0.4), r2=0.06, seg=20), 0.004)
        lampu("lampu_gantung_L", "POINT", 60, "#ffd08a", (x, 0.4, 2.8), ukuran=0.2)
    lampu("isi_toko", "AREA", 400, "#fff0d8", (0, -1, 3.8), ukuran=6.0)


def bangun_belakang():
    root = empty("belakang", (BX, 0, 0))
    dd = mat_textured("dinding_belakang", "#a89878", "#988868", "cloth", 6, rough=0.85)
    G(box("b_lantai", (6, 6, 0.1), (0, 0, -0.05), mat_textured("lantai_belakang", "#5a4028", "#4a3420", "wood", 3, rough=0.6), parent=root, bevel=0))
    for nm, sz, lc in (("b_dinding_blk", (6, 0.1, 3.2), (0, 2.0, 1.6)), ("b_dinding_k", (0.1, 6, 3.2), (-2.4, 0, 1.6))):
        G(box(nm, sz, lc, dd, parent=root, bevel=0))
    box("b_jendela", (0.05, 1.0, 1.2), (-2.34, 0.2, 1.7), mat("jendela_malam", "#1a2a4a", emit="#2a3a6a", strength=0.4), parent=root, bevel=0)
    ky = mat_textured("kayu_meja_gambar", "#7a5a3a", "#6a4a2e", "wood", 3, rough=0.5)
    mg = empty("meja_gambar", (0, 0.6, 0), root)
    G(box("mg_papan", (1.5, 1.0, 0.04), (0, 0, 0.74), ky, rot=(math.radians(18), 0, 0), parent=mg, bevel=0.01), 0.006)
    bidang("mg_kertas", 1.3, 0.93, (0, -0.007, 0.783), mat_gambar("gambar_teknik_m", tekstur("gambar_teknik.png")), rot=(math.radians(-72), 0, 0), parent=mg)
    for x in (-0.65, 0.65):
        for y in (-0.4, 0.4): G(box("mg_kaki", (0.06, 0.06, 0.7), (x, y, 0.35), ky, parent=mg, bevel=0.01), 0.004)
    G(box("mg_penggaris", (1.0, 0.04, 0.008), (0.05, -0.25, 0.83), M_("penggaris", "#d8c8a0", rough=0.5), rot=(math.radians(18), 0, 0.2), parent=mg, bevel=0.002), 0.001)
    G(cyl("lm_tudung", 0.16, 0.14, (0.95, 1.05, 1.75), M_("tudung_hijau", "#2f5a3a", metal=0.3, rough=0.4, emit="#ffd9a0", strength=0.4), r2=0.05,
          rot=(0.4, 0.4, 0), parent=root, seg=20), 0.004)
    G(rod("lm_tiang", (1.05, 1.3, 0.0), (1.0, 1.1, 1.8), 0.015, M_("tiang_lampu", "#2a2a2a", metal=0.5), parent=root), 0.002)
    lc = lampu("lm_cahaya", "SPOT", 160, "#ffd9a0", (BX + 0.85, 0.95, 1.65), ukuran=0.1); arahkan(lc, (BX, 0.55, 0.75))
    lampu("isi_malam", "AREA", 60, "#8a9ac8", (BX - 1.5, -1.5, 2.8), ukuran=3.0)
    # maket pintu kecil di meja samping
    G(box("meja_samping", (0.8, 0.5, 0.8), (-1.2, 0.9, 0.4), ky, parent=root, bevel=0.01), 0.004)
    G(box("maket_pintu", (0.18, 0.02, 0.32), (-1.2, 0.85, 0.96), M_("maket_pintu", "#8a5a32", rough=0.5), parent=root, bevel=0.003), 0.001)
    G(box("maket_palang", (0.14, 0.02, 0.015), (-1.2, 0.83, 0.92), M_("kuningan", "#c8a03a", metal=0.85, rough=0.3), parent=root, bevel=0.002), 0.001)


def bangun_tokoh():
    a, b, _ = RANGE["5b"]
    Q = TT.prinzler("Prinzler", (0.0, 1.08, 0), 0.0, T)
    for k, o in enumerate(OBJ["barang"][:3]):
        pass
    P.raih(Q, "R", (0.05, 0.7, 0.83), a + 6, dur=12, ujung=(0, 0, -0.04), spine=(0.25, 0, 0))
    P.raih(Q, "L", (-0.3, 0.7, 0.83), a + 10, dur=12, ujung=(0, 0, -0.06))
    lihat(Q, a + 4, yaw=0.0, pitch=-0.35, dur=10)
    P.raih(Q, "R", (0.28, 0.68, 0.84), a + 40, dur=12, ujung=(0, 0, -0.06))
    lihat(Q, a + 90, yaw=0.15, pitch=-0.05, dur=12)
    ekspresi(Q, a + 92, "senyum", dur=10)
    tampak_shot(Q["root"], ["5b"])
    # 5e: ruang belakang
    a5, b5, _ = RANGE["5e"]
    Q2 = TT.prinzler("Prinzler2", (BX - 1.0, 0.2, 0), math.radians(112), T, seed=1904)
    D = TT.dupont("DuPont", (BX + 1.0, 0.2, 0), math.radians(-112), T)
    for X in (Q2, D):
        pose(X, a5 - 2, dur=1, overshoot=0, spine=(0.22, 0, 0), neck=(0.35, 0, 0))
    pensil = G(rod("pensil_gambar", (0, 0, -0.08), (0, 0, 0.08), 0.007, M_("pensil_kuning", "#e8b030", rough=0.5)), 0.001)
    P.raih(D, "R", (BX + 0.5, 0.35, 0.86), a5 - 6, dur=4, ujung=(0, 0, -0.06), spine=(0.22, 0, 0))
    scn.frame_set(a5); bpy.context.view_layer.update(); U.pegang(D, "R", pensil, dz=-0.05)
    for k, f in enumerate(range(a5 + 6, b5, 10)):
        P.raih(D, "R", (BX + 0.42 + 0.05 * (k % 4), 0.33 + 0.03 * (k % 2), 0.86), f, dur=8, ujung=(0, 0, -0.06), spine=(0.22, 0, 0))
    P.raih(Q2, "R", (BX - 0.5, 0.35, 0.86), a5 + 20, dur=12, ujung=(0, 0, -0.06), spine=(0.22, 0, 0))
    lihat(Q2, a5 + 50, yaw=0.5, pitch=-0.1, dur=10); ekspresi(Q2, a5 + 52, "fokus", dur=8)
    tampak_shot(Q2["root"], ["5e"]); tampak_shot(D["root"], ["5e"])


def bangun_kamera():
    cam("5b", (0.9, -2.0, 1.55), (-0.05, 1.0, 1.25), 38, keys_loc=[(1.0, (0.7, -1.6, 1.52))], goyang=0.0012)
    cam("5e", (BX + 0.2, -2.3, 2.3), (BX + 0.0, 0.45, 0.95), 34, keys_loc=[(1.0, (BX + 0.1, -2.0, 2.2))], goyang=0.0012)


def bangun():
    bangun_toko(); bangun_belakang(); bangun_tokoh(); bangun_kamera()
