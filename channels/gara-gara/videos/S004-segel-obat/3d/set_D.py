"""Set D — Elk Grove Village & Arlington Heights, Sep 1982 (3a, 3b, 3c). Satuan meter.

D  (x 0)  : dapur rumah Kellerman, pagi dini. Mary (12 th) HANYA dari belakang (rambut cokelat sebahu, sweter, syal) menuang air ke gelas
            di samping botol, lalu keluar bingkai; kamera bertahan pada gelas setengah terisi & kursi kosong.
D′ (x 20) : luar rumah Janus — rumah kayu satu lantai, kotak surat "U.S. MAIL" di tiang, tas surat pegawai pos di gantungan teras, daun gugur.
D′ (x 40) : dapur Janus — botol 1982 yang sama + tiga cangkir, kursi tertarik keluar, jaket di sandaran; cahaya sore meredup.
Keluarga Janus tidak tampil. Tanpa adegan sakit/ambulans.
"""
import math, random, sys
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P
from tokoh import lihat, pose, jalan

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
LUAR = Vector((20, 0, 0)); DAPUR2 = Vector((40, 0, 0))
MEJA_Z = 0.74


def kursi(nama, loc, rotz=0.0, warna="#8a5e3a", parent=None):
    """Kursi kayu dapur sederhana, duduk menghadap −Y lokal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    if parent: root.parent = parent
    kd = mat_textured("kursi_" + warna, warna, warna, "wood", 4, rough=0.5)
    G(box(nama + "_duduk", (0.42, 0.42, 0.04), (0, 0, 0.45), kd, parent=root, bevel=0.01), 0.005)
    for sx in (-1, 1):
        for sy in (-1, 1):
            G(cyl(nama + "_kaki", 0.018, 0.45, (sx * 0.18, sy * 0.18, 0.225), kd, parent=root, bevel=0, seg=10), 0.004)
        G(cyl(nama + "_tiang", 0.016, 0.45, (sx * 0.18, 0.19, 0.68), kd, parent=root, bevel=0, seg=10), 0.004)
    for z in (0.62, 0.78, 0.9):
        G(box(nama + "_sandaran", (0.38, 0.025, 0.05 if z < 0.9 else 0.08), (0, 0.19, z), kd, parent=root, bevel=0.006), 0.004)
    return root


def meja_bundar(nama, loc, r=0.55, warna="#a87a4e"):
    kd = mat_textured("meja_" + warna, warna, "#8a5e38", "wood", 3, rough=0.45)
    G(cyl(nama + "_atas", r, 0.04, (loc[0], loc[1], MEJA_Z - 0.02), kd, bevel=0.01, seg=48), 0.006)
    G(cyl(nama + "_tiang", 0.06, MEJA_Z - 0.08, (loc[0], loc[1], (MEJA_Z - 0.04) / 2), kd, bevel=0, seg=16), 0.005)
    G(cyl(nama + "_kaki", 0.28, 0.04, (loc[0], loc[1], 0.02), kd, bevel=0.01, seg=32), 0.005)


def gelas(nama, loc, isi=0.0):
    """Gelas bening + air (anak 'air' diskala z untuk mengisi). Kembalikan (root, air)."""
    root = empty(nama, loc)
    G(cyl(nama + "_kaca", 0.034, 0.11, (0, 0, 0.055), mat_alpha("kaca_gelas", "#e8f2f4", 0.28, rough=0.04), parent=root, bevel=0, seg=32), 0.0015)
    air = empty(nama + "_airp", (0, 0, 0.004), root)
    cyl(nama + "_air", 0.031, 0.1, (0, 0, 0.05), mat_alpha("air_gelas", "#bfe2f0", 0.4, rough=0.02), parent=air, bevel=0, seg=32)
    air.scale = (1, 1, max(isi, 0.0001))
    return root, air


def cangkir(nama, loc, warna="#f1ece0", rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = mat("cangkir_" + warna, warna, rough=0.3)
    G(cyl(nama + "_badan", 0.042, 0.085, (0, 0, 0.0425), m, parent=root, bevel=0.004, seg=32, r2=0.046), 0.0015)
    cyl(nama + "_isi", 0.04, 0.002, (0, 0, 0.07), mat("kopi", "#4a2c1a", rough=0.15), parent=root, bevel=0, seg=24)
    G(torus(nama + "_gagang", 0.024, 0.006, (0.05, 0, 0.045), m, rot=(math.pi / 2, 0, 0), parent=root), 0.0015)
    G(cyl(nama + "_tatakan", 0.07, 0.008, (0, 0, 0.004), m, parent=root, bevel=0.002, seg=32), 0.0015)
    return root


def teko(nama, loc, parent=None):
    """Teko air kaca (dipegang tangan kanan Mary). Pegangan di sisi +Y lokal, cerat di −Y lokal."""
    root = empty(nama, loc)
    if parent: root.parent = parent
    G(cyl(nama + "_badan", 0.055, 0.17, (0, 0, 0.085), mat_alpha("kaca_teko", "#e8f2f4", 0.3, rough=0.04), parent=root, bevel=0, seg=32, r2=0.048), 0.0015)
    cyl(nama + "_air", 0.05, 0.12, (0, 0, 0.065), mat_alpha("air_gelas", "#bfe2f0", 0.4, rough=0.02), parent=root, bevel=0, seg=32)
    G(torus(nama + "_pegangan", 0.045, 0.009, (0, 0.07, 0.09), mat_alpha("kaca_teko", "#e8f2f4", 0.3), rot=(0, math.pi / 2, 0), parent=root), 0.0015)
    sphere(nama + "_cerat", 0.02, (0, -0.055, 0.165), mat_alpha("kaca_teko", "#e8f2f4", 0.3), scale=(1, 1.4, 0.5), parent=root)
    return root


def jendela(nama, loc, w, h, rotz, langit_luar, kuat=1.2, daun=True):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    kus = mat("kusen80", "#f1ead8", rough=0.5)
    for sx in (-1, 1): G(box(nama + "_kv", (0.05, 0.08, h), (sx * w / 2, -0.04, 0), kus, parent=root, bevel=0.005), 0.004)
    for sz in (-1, 1): G(box(nama + "_kh", (w + 0.05, 0.08, 0.05), (0, -0.04, sz * h / 2), kus, parent=root, bevel=0.005), 0.004)
    G(box(nama + "_tengah", (0.03, 0.06, h), (0, -0.04, 0), kus, parent=root, bevel=0), 0.003)
    box(nama + "_luar", (w, 0.004, h), (0, -0.004, 0), mat("luar_" + nama, langit_luar, emit=langit_luar, strength=kuat), parent=root, bevel=0)
    if daun:
        r = random.Random(5)
        for i in range(26):                                            # tajuk pohon di kejauhan: daun kecil di sepertiga atas kaca
            c = r.choice(("#c8642a", "#d8a03a", "#a8442a", "#8a9a3a"))
            sphere(nama + "_daun", 0.025 + r.random() * 0.03, (r.uniform(-w / 2 + 0.03, w / 2 - 0.03), -0.006, r.uniform(h * 0.05, h / 2 - 0.03)),
                   mat("daun_" + c, c, emit=c, strength=0.2), scale=(1, 0.2, 0.8), parent=root, seg=10)
    return root


# ================================================================ D: dapur Kellerman
def bangun_kellerman():
    lt = P.mat_ubin("lantai_kel", "#d9c9a2", "#d2c096", "#a8966e", 0.3, rough=0.4)
    box("lantai_k", (5, 5, 0.02), (0, 0.5, -0.01), lt, bevel=0)
    dw = mat_textured("wallpaper80", "#e9dcb4", "#dccb98", "cloth", 18, rough=0.85)
    box("dinding_k_blk", (5, 0.05, 2.6), (0, 2.0, 1.3), dw, bevel=0)
    box("dinding_k_ki", (0.05, 5, 2.6), (-1.6, 0.5, 1.3), dw, bevel=0)
    jendela("jendela_k", (0.15, 1.97, 1.45), 1.1, 0.8, 0.0, "#9fb4c8", kuat=1.6)
    kb = mat_textured("kabinet80", "#9a6a3e", "#7e5430", "wood", 3, rough=0.45)
    G(box("kabinet_bwh", (2.2, 0.6, 0.9), (-0.45, 1.68, 0.45), kb, bevel=0.01), 0.006)
    G(box("meja_kabinet", (2.25, 0.64, 0.04), (-0.45, 1.68, 0.92), mat("formika", "#e8d8a8", rough=0.4), bevel=0.005), 0.004)
    G(box("kabinet_atas_ki", (0.8, 0.35, 0.7), (-1.15, 1.8, 1.85), kb, bevel=0.01), 0.006)
    G(box("kulkas", (0.75, 0.7, 1.75), (1.3, 1.6, 0.875), mat("kulkas80", "#e8dcb8", rough=0.35), bevel=0.04), 0.008)
    rod("gagang_kulkas", (1.0, 1.24, 1.0), (1.0, 1.24, 1.5), 0.012, mat("krom", "#cfcfcf", metal=0.9, rough=0.2))
    # telepon dinding berkabel spiral
    G(box("telepon", (0.12, 0.08, 0.22), (-1.56, 0.9, 1.45), mat("telepon80", "#c8a24a", rough=0.35), rot=(0, 0, math.pi / 2), bevel=0.02), 0.004)
    for i in range(18):
        torus("kabel", 0.015, 0.003, (-1.52, 0.9, 1.33 - i * 0.022), mat("telepon80", "#c8a24a"), rot=(0, 0.2, 0), seg=12)
    jam = cyl("jam_dinding", 0.13, 0.03, (0.95, 1.97, 2.0), mat("jam", "#f6f1e4", rough=0.4), rot=(math.pi / 2, 0, 0), bevel=0.006)
    G(jam, 0.004)
    meja_bundar("meja_k", (0.0, 0.62))
    OBJ["kursi_kosong"] = kursi("kursi_k1", (0.55, 0.62, 0), math.pi / 2)
    kursi("kursi_k2", (-0.5, 1.05, 0), -math.pi / 2 - 0.4)
    B = P.botol_obat("botol_kel", (-0.3, 0.3, MEJA_Z + 0.001), jenis="82"); B["root"].rotation_euler.z = -math.pi / 2 - 0.3   # label ke kamera
    g, air = gelas("gelas_kel", (-0.12, 0.2, MEJA_Z + 0.001)); OBJ["air"] = air; OBJ["gelas"] = g
    G(box("sereal", (0.19, 0.07, 0.28), (0.3, 0.85, MEJA_Z + 0.14), mat("sereal", "#d8a83a", rough=0.6), rot=(0, 0, 0.3), bevel=0.004), 0.003)
    G(cyl("mangkuk", 0.08, 0.05, (0.25, 0.45, MEJA_Z + 0.025), mat("mangkuk", "#f1ece0", rough=0.3), r2=0.05, bevel=0.003), 0.002)
    # cahaya: pagi dini biru-abu dari jendela + lampu dapur hangat
    l1 = lampu("pagi_jendela", "AREA", 180, "#a8bcd8", (0.15, 2.4, 1.5), ukuran=1.2); arahkan(l1, (0, 0.6, 0.8))
    l2 = lampu("lampu_dapur_k", "AREA", 45, "#ffd8a0", (-0.3, 0.4, 2.4), ukuran=0.6); arahkan(l2, (0, 0.6, MEJA_Z))
    l3 = lampu("isi_k", "AREA", 30, "#9aaccc", (0.5, -1.5, 1.6), ukuran=2.0); arahkan(l3, (0, 0.6, 0.8))
    for l in (l1, l2, l3): U.per_shot(l.data, "energy", {"3a": l.data.energy}, 0.0)


def mary():
    a, b, _ = RANGE["3a"]
    M_ = T("Mary", (0.06, -0.2, 0), math.pi, kulit="#f0c8a0", baju="#b5523b", celana="#3a4a6e", sepatu="#e8e4dc", rambut="#6b4428",
           gaya_rambut="short", tinggi=0.92, seed=31)
    # rambut cokelat sebahu (hanya terlihat dari belakang) + syal
    rb = P.M("rambut_mary", "#6b4428", rough=0.85)
    G(sphere("Mary_rambut_blk", 0.36, (0, 0.06, -0.05), rb, scale=(1.0, 0.95, 1.25), parent=M_["head"], seg=32, cut=lambda c: c.y < -0.05), 0.01)
    G(torus("Mary_syal", 0.15, 0.05, (0, 0, 0.47), P.M("syal", "#e8c84a", rough=0.9), parent=M_["spine"]), 0.008)
    G(sphere("Mary_syal_ujung", 0.06, (0.06, 0.13, 0.33), P.M("syal", "#e8c84a", rough=0.9), scale=(0.8, 0.5, 1.6), parent=M_["spine"]), 0.006)
    gl = OBJ["gelas"].location
    # teko di tangan kanan (sisi −X dunia) sejak awal
    seketika(M_, F0, shR=(-0.9, 0.2, 0), elR=1.5, shL=(0, 0.1, 0), elL=0.2)          # teko di depan dada, di atas meja
    scn.frame_set(F0); bpy.context.view_layer.update()
    tk = teko("teko", (0, 0, 0))
    hp = M_["handR"].matrix_world @ Vector((0, 0, -0.05))
    tk.location = hp - Vector((0, 0.07, 0.09)); tk.rotation_euler = (0, 0, 0)
    bpy.context.view_layer.update(); P.tempel_tangan(M_, "R", tk, F0)
    f_tuang = K("3a", "pertamanya")
    pose(M_, a + 2, dur=12, overshoot=0, spine=(0.05, 0, 0))
    P.raih(M_, "R", gl + Vector((0.07, -0.04, 0.24)), a + 4, dur=14, ujung=(0, 0, -0.05), overshoot=0)
    pose(M_, f_tuang, dur=10, handR=(0, -0.9, 0))                     # teko dimiringkan ke gelas
    pose(M_, f_tuang + 40, dur=10, handR=(0, 0, 0))
    # aliran air & isi gelas
    al = cyl("aliran", 0.006, 0.17, (gl.x + 0.02, gl.y, gl.z + 0.19), mat_alpha("air_gelas", "#bfe2f0", 0.45), bevel=0, seg=12)
    P.gerak(al, [(1, (0.0001,) * 3), (f_tuang + 6, (0.0001,) * 3), (f_tuang + 8, (1, 1, 1)), (f_tuang + 38, (1, 1, 1)), (f_tuang + 40, (0.0001,) * 3)],
            "scale", interp="CONSTANT")
    P.gerak(OBJ["air"], [(f_tuang + 7, (1, 1, 0.0001)), (f_tuang + 38, (1, 1, 0.55))], "scale")
    lihat(M_, a + 2, pitch=0.35, dur=10)
    # keluar bingkai ke kanan (dari kamera) — menoleh tetap memunggungi
    f_pergi = K("3a", "Dia")
    p0 = Vector(M_["root"].location)
    pose(M_, f_pergi - 8, dur=10, shR=(-0.25, 0.15, 0), elR=0.6, spine=(0, 0, 0))   # lengan turun sebelum berbalik
    p0b = p0 + Vector((0, -0.11, 0))                                    # mundur pelan setengah langkah dari meja (geser kaki, bukan jalan)
    P.gerak(M_["root"], [(f_pergi - 26, tuple(p0)), (f_pergi + 2, tuple(p0b))], interp="LINEAR")
    jalan(M_, f_pergi + 6, b + 10, tuple(p0b), tuple(p0b + Vector((1.6, -0.3, 0))), langkah=8, rotz=1.39)   # berbalik ke kanan, keluar bingkai menjauhi kamera
    for o in (M_["root"], tk, al): U.tampak_shot(o, ["3a"])
    if "--debug" in sys.argv:
        for f in (350, 370, 400, 430):
            scn.frame_set(f); bpy.context.view_layer.update()
            print("DEBUG", f, [tuple(round(c, 3) for c in M_[k].matrix_world.translation) for k in ("shR", "elR", "handR")])


# ================================================================ D′: rumah Janus (luar)
def bangun_luar():
    o = LUAR
    L = OBJ["langit"]
    rumput = mat_textured("rumput", "#7a8a4a", "#5e6e36", "noise", 8, rough=0.9)
    box("halaman", (16, 14, 0.02), tuple(o + Vector((0, 3, -0.01))), rumput, bevel=0)
    box("trotoar", (16, 1.2, 0.03), tuple(o + Vector((0, -1.2, 0.0))), mat("beton", "#b8b2a6", rough=0.9), bevel=0)
    box("jalan_setapak", (1.0, 3.6, 0.025), tuple(o + Vector((0.9, 1.2, 0.0))), mat("beton", "#b8b2a6", rough=0.9), bevel=0)
    # rumah kayu satu lantai (dinding papan horizontal)
    papan = mat_textured("papan_rumah", "#e2d6b8", "#c9bb98", "wood", 2, rough=0.7)
    G(box("rumah", (7.0, 4.0, 2.7), tuple(o + Vector((0.5, 5.2, 1.35))), papan, bevel=0.02), 0.02)
    for i in range(12):
        box("lis_papan", (7.02, 0.02, 0.012), tuple(o + Vector((0.5, 3.19, 0.15 + i * 0.22))), mat("lis", "#b8aa86", rough=0.7), bevel=0)
    atap = mat_textured("sirap", "#5a4a42", "#463a34", "noise", 12, rough=0.9)
    for sy in (-1, 1):
        a_ = box("atap", (7.6, 2.5, 0.08), tuple(o + Vector((0.5, 5.2 + sy * 1.05, 3.2))), atap, rot=(sy * 0.42, 0, 0), bevel=0.01); G(a_, 0.02)
    # teras: lantai, dua tiang, pintu, jendela, gantungan + tas surat
    G(box("teras", (3.0, 1.4, 0.18), tuple(o + Vector((0.9, 2.5, 0.09))), mat("teras", "#9a8a72", rough=0.8), bevel=0.01), 0.01)
    for sx in (-1, 1):
        G(cyl("tiang_teras", 0.05, 2.5, tuple(o + Vector((0.9 + sx * 1.35, 1.9, 1.33))), mat("tiang", "#f1ead8", rough=0.6), bevel=0, seg=12), 0.008)
    G(box("atap_teras", (3.2, 1.6, 0.08), tuple(o + Vector((0.9, 2.45, 2.6))), atap, rot=(0.12, 0, 0), bevel=0.01), 0.01)
    G(box("pintu", (0.95, 0.06, 2.05), tuple(o + Vector((0.9, 3.18, 1.2))), mat("pintu80", "#7a3a2a", rough=0.5), bevel=0.01), 0.006)
    jendela("jendela_janus", tuple(o + Vector((-1.6, 3.16, 1.5))), 1.3, 0.9, 0.0, "#4a4a48", kuat=0.4, daun=False)
    G(box("gantungan", (0.05, 0.2, 0.05), tuple(o + Vector((1.8, 3.08, 1.75))), mat("besi", "#2d2f33", metal=0.6), bevel=0.005), 0.003)
    tas = mat_textured("kulit_tas", "#6a4a2a", "#4e3620", "cloth", 20, rough=0.6)
    G(box("tas_surat", (0.4, 0.14, 0.32), tuple(o + Vector((1.8, 3.02, 1.42))), tas, rot=(0.05, 0, 0.03), bevel=0.04), 0.006)
    G(box("tas_tutup", (0.42, 0.15, 0.14), tuple(o + Vector((1.8, 2.98, 1.52))), tas, rot=(0.12, 0, 0.03), bevel=0.03), 0.006)
    rod("tali_tas", tuple(o + Vector((1.62, 3.0, 1.58))), tuple(o + Vector((1.8, 3.05, 1.76))), 0.012, tas)
    rod("tali_tas2", tuple(o + Vector((1.98, 3.0, 1.58))), tuple(o + Vector((1.8, 3.05, 1.76))), 0.012, tas)
    # kotak surat "U.S. MAIL" di tiang (latar depan)
    km = mat("kotak_surat", "#2c4f86", rough=0.4, metal=0.3)
    G(box("tiang_surat", (0.08, 0.08, 1.05), tuple(o + Vector((-0.55, 0.15, 0.52))), mat_textured("kayu_tiang", "#7a5a3a", "#5e4228", "wood", 3), bevel=0.005), 0.006)
    G(box("kotak_surat_badan", (0.26, 0.5, 0.2), tuple(o + Vector((-0.55, 0.15, 1.12))), km, bevel=0.01), 0.006)
    G(cyl("kotak_surat_atap", 0.13, 0.5, tuple(o + Vector((-0.55, 0.15, 1.22))), km, rot=(math.pi / 2, 0, 0), bevel=0.005, seg=24), 0.006)
    bidang("us_mail", 0.3, 0.095, tuple(o + Vector((-0.687, 0.15, 1.13))), mat_gambar("us_mail", tekstur("us_mail.png"), rough=0.5),
           rot=(0, 0, -math.pi / 2))
    box("bendera_surat", (0.02, 0.04, 0.16), tuple(o + Vector((-0.41, 0.3, 1.25))), mat("bendera_surat", "#c8241f"), bevel=0)
    # pohon musim gugur + daun gugur jatuh
    G(cyl("batang", 0.16, 3.2, tuple(o + Vector((-2.4, 1.2, 1.6))), mat_textured("kulit_pohon", "#5a4632", "#463626", "noise", 6), bevel=0, seg=16), 0.01)
    r = random.Random(11)
    for i in range(16):
        c = r.choice(("#c8642a", "#d8a03a", "#a8442a", "#b8782e"))
        G(sphere("tajuk", 0.6 + r.random() * 0.3, tuple(o + Vector((-2.4 + r.uniform(-1.4, 0.0), 1.2 + r.uniform(-0.9, 0.9), 3.4 + r.uniform(-0.4, 0.9)))),
                 P.M("tajuk_" + c, c, rough=0.85), seg=16), 0.02)
    a, b, _ = RANGE["3b"]
    for i in range(22):
        c = r.choice(("#c8642a", "#d8a03a", "#a8442a"))
        d = sphere("daun_jatuh", 0.035, (0, 0, 0), P.M("daun_" + c, c, rough=0.8), scale=(1, 0.15, 0.7), seg=8)
        x0, y0, z0 = r.uniform(-2.6, -0.9), r.uniform(-0.6, 1.4), r.uniform(1.4, 3.2)
        P.gerak(d, [(a - 5, tuple(o + Vector((x0, y0, z0)))), (b + 5, tuple(o + Vector((x0 + 0.5, y0 - 0.3, max(0.03, z0 - 1.9)))))])
        P.gerak(d, [(a - 5, (r.random() * 3, r.random() * 3, 0)), (b + 5, (r.random() * 9, r.random() * 9, 2))], "rotation_euler")
    mt = lampu("mendung", "AREA", 600, "#c8ccd4", tuple(o + Vector((0, -2, 8))), ukuran=10); arahkan(mt, tuple(o + Vector((0, 2, 0))))
    U.per_shot(mt.data, "energy", {"3b": 600.0}, 0.0)


# ================================================================ D′: dapur Janus
def bangun_dapur_janus():
    o = DAPUR2
    a, b, _ = RANGE["3c"]
    box("lantai_j", (5, 5, 0.02), tuple(o + Vector((0, 0.5, -0.01))), P.mat_catur("lino_j", "#e2dcc8", "#b8ae94", 0.25), bevel=0)
    dw = mat_textured("wallpaper_j", "#d8cfa8", "#c8bc90", "cloth", 18, rough=0.85)
    box("dinding_j_blk", (5, 0.05, 2.6), tuple(o + Vector((0, 2.0, 1.3))), dw, bevel=0)
    box("dinding_j_ka", (0.05, 5, 2.6), tuple(o + Vector((1.7, 0.5, 1.3))), dw, bevel=0)
    jendela("jendela_j", tuple(o + Vector((-0.5, 1.97, 1.45))), 1.0, 0.8, 0.0, "#d8b888", kuat=1.2)
    kb = mat_textured("kabinet_j", "#b08a5a", "#94703e", "wood", 3, rough=0.45)
    G(box("kabinet_j", (2.0, 0.6, 0.9), tuple(o + Vector((-0.3, 1.68, 0.45))), kb, bevel=0.01), 0.006)
    G(box("meja_kabinet_j", (2.05, 0.64, 0.04), tuple(o + Vector((-0.3, 1.68, 0.92))), mat("formika_j", "#d8d0b8", rough=0.4), bevel=0.005), 0.004)
    jam = cyl("jam_j", 0.12, 0.03, tuple(o + Vector((0.8, 1.97, 1.95))), mat("jam", "#f6f1e4", rough=0.4), rot=(math.pi / 2, 0, 0), bevel=0.006); G(jam, 0.004)
    meja_bundar("meja_j", tuple(o + Vector((0, 0.6, 0))), warna="#9a6e44")
    # tiga kursi tertarik keluar (satu dengan jaket di sandaran)
    k1 = kursi("kursi_j1", tuple(o + Vector((0.62, 0.45, 0))), math.pi / 2 + 0.35)
    kursi("kursi_j2", tuple(o + Vector((-0.66, 0.5, 0))), -math.pi / 2 - 0.2)
    kursi("kursi_j3", tuple(o + Vector((0.1, -0.12, 0))), math.pi + 0.25)
    jk = P.M("jaket", "#4a5a3a", rough=0.85)
    G(box("jaket", (0.42, 0.08, 0.36), (0, 0.23, 0.72), jk, parent=k1, bevel=0.04), 0.006)
    G(box("jaket_lengan", (0.1, 0.08, 0.34), (0.22, 0.25, 0.6), jk, parent=k1, rot=(0, 0.15, 0), bevel=0.03), 0.005)
    B = P.botol_obat("botol_janus", tuple(o + Vector((0.0, 0.66, MEJA_Z))), jenis="82"); B["root"].rotation_euler.z = -math.pi / 2 - 0.2
    for i, (dx, dy, rz) in enumerate(((-0.22, 0.5, 0.4), (0.2, 0.42, -0.8), (0.12, 0.86, 2.2))):
        cangkir(f"cangkir{i}", tuple(o + Vector((dx, dy, MEJA_Z))), rotz=rz)
    # cahaya sore yang meredup sepanjang shot
    ls = lampu("sore_j", "AREA", 260, "#ffc890", tuple(o + Vector((-0.5, 2.5, 1.6))), ukuran=1.0); arahkan(ls, tuple(o + Vector((0, 0.6, MEJA_Z))))
    li = lampu("isi_j", "AREA", 110, "#a0a8c0", tuple(o + Vector((0.6, -1.6, 1.6))), ukuran=2.0); arahkan(li, tuple(o + Vector((0, 0.6, 0.8))))
    U.per_shot(li.data, "energy", {"3c": 110.0}, 0.0)
    ls.data.energy = 0.0; ls.data.keyframe_insert("energy", frame=1); ls.data.keyframe_insert("energy", frame=a - 1)
    ls.data.energy = 260.0; ls.data.keyframe_insert("energy", frame=a)
    ls.data.energy = 70.0; ls.data.keyframe_insert("energy", frame=b - 20)
    ls.data.energy = 0.0; ls.data.keyframe_insert("energy", frame=b + 1)


def bangun():
    L = Langit("#b8c4d0", "#c8d0d8", "#d8dee4", 0.6); OBJ["langit"] = L
    L.atur({"3a": ("#6a7a90", "#7a8aa0", "#8a9ab0", 0.35), "3b": ("#b0b6be", "#c4c8ce", "#d4d6da", 1.0), "3c": ("#5a5048", "#6a5e52", "#7a6c5e", 0.3)})
    bangun_kellerman(); mary(); bangun_luar(); bangun_dapur_janus()
    # 3a: dari belakang bahu Mary → diam pada gelas & kursi kosong
    cam("3a", (-1.4, -1.15, 1.6), (-0.14, 0.24, 0.82), 35, keys_loc=[(0.6, (-1.27, -1.03, 1.52)), (1.0, (-1.2, -0.97, 1.48))],
        keys_tgt=[(0.6, (-0.15, 0.24, 0.8)), (1.0, (-0.15, 0.25, 0.8))])            # serong kiri-belakang: Mary tampak punggung, tuang air terlihat
    # 3b: sedang-lebar 28 mm, geser pelan (kotak surat di latar depan, teras & tas surat di belakang)
    o = LUAR
    cam("3b", tuple(o + Vector((-1.6, -2.4, 1.3))), tuple(o + Vector((0.4, 2.2, 1.3))), 28,
        keys_loc=[(1.0, tuple(o + Vector((-1.1, -2.3, 1.32))))], keys_tgt=[(1.0, tuple(o + Vector((0.8, 2.2, 1.3))))])
    # 3c: sedang 40 mm, mundur sangat pelan
    o = DAPUR2
    cam("3c", tuple(o + Vector((0.55, -1.0, 1.35))), tuple(o + Vector((0.0, 0.62, MEJA_Z + 0.05))), 40,
        keys_loc=[(1.0, tuple(o + Vector((0.66, -1.35, 1.42))))])
