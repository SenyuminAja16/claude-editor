"""Set F — kantor pemerintah, Washington, Nov 1982 (5a). Satuan meter, permukaan meja z 0,76.

Ruang kerja berpanel kayu: meja dengan mesin tik (kertas terselip), telepon putar, tumpukan berkas, lampu meja hijau, bendera di tiang,
jendela dengan siluet kubah gedung di kejauhan (generik). Tangan berkemeja (tanpa wajah) menaruh dokumen "PERATURAN KEMASAN OBAT",
lalu menekan stempel "DISAHKAN". Tanpa logo lembaga.
"""
import math, random
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}
Z = 0.76
DOK = Vector((0.02, 0.02, Z + 0.0055))       # di atas alas tulis (tebal 4 mm)
KULIT, KEMEJA = "#e0b08c", "#eef0f2"


def rot_dari(xw, yw, zw):
    return Matrix((xw, yw, zw)).transposed().to_euler()


def mesin_tik(nama, loc, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    hm = mat("tik_badan", "#3a4a42", rough=0.35, metal=0.3)
    G(box(nama + "_badan", (0.36, 0.3, 0.1), (0, 0, 0.05), hm, parent=root, bevel=0.02), 0.004)
    G(box(nama + "_atas", (0.36, 0.12, 0.06), (0, 0.1, 0.12), hm, parent=root, bevel=0.02), 0.004)
    G(cyl(nama + "_rol", 0.025, 0.42, (0, 0.12, 0.17), mat("rol", "#1a1a1a", rough=0.4), rot=(0, math.pi / 2, 0), parent=root, bevel=0, seg=20), 0.003)
    kertas = mat("kertas_tik", "#f7f4ea", rough=0.8)
    bidang(nama + "_kertas", 0.21, 0.2, (0, 0.135, 0.27), kertas, rot=(-0.25, 0, 0), parent=root)
    tm = mat("tombol_tik", "#e8e2d0", rough=0.4)
    for j in range(4):
        for i in range(10):
            cyl(nama + "_t", 0.009, 0.012, (-0.13 + i * 0.029 + j * 0.006, -0.1 + j * 0.03, 0.1 + j * 0.008), tm, parent=root, bevel=0.002, seg=10)
    return root


def telepon_putar(nama, loc, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    hm = mat("telepon_hitam", "#1c1c1e", rough=0.3)
    G(box(nama + "_badan", (0.2, 0.22, 0.08), (0, 0, 0.04), hm, parent=root, bevel=0.03), 0.003)
    G(cyl(nama + "_putar", 0.055, 0.012, (0, -0.03, 0.085), mat("dial", "#e8e2d0", rough=0.3), rot=(0.35, 0, 0), parent=root, bevel=0.002, seg=24), 0.002)
    G(box(nama + "_gagang", (0.24, 0.05, 0.04), (0, 0.06, 0.12), hm, parent=root, bevel=0.02), 0.003)
    for sx in (-1, 1):
        G(sphere(nama + "_ujung", 0.035, (sx * 0.11, 0.06, 0.12), hm, scale=(1, 1, 0.7), parent=root, seg=16), 0.003)
    return root


def bangun_dunia():
    Langit("#9aa4ae", "#aab2ba", "#b8c0c8", 0.45)
    panel = mat_textured("panel_kayu", "#6a4a2e", "#56391f", "wood", 3, rough=0.5)
    box("lantai", (6, 6, 0.02), (0, 0.5, -0.01), mat_textured("karpet", "#4a3a3a", "#3e3030", "cloth", 30, rough=0.95), bevel=0)
    box("dinding_blk", (6, 0.05, 3.0), (0, 1.6, 1.5), panel, bevel=0)
    box("dinding_ki", (0.05, 6, 3.0), (-1.4, 0.5, 1.5), panel, bevel=0)
    for i in range(9):
        box("lis_panel", (0.02, 0.02, 3.0), (-1.3 + i * 0.33, 1.57, 1.5), mat("lis_kayu", "#4a321c", rough=0.5), bevel=0)
    # jendela + siluet kubah generik di kejauhan (langit mendung)
    box("langit_jendela", (1.2, 0.01, 1.1), (0.55, 1.565, 1.65), mat("langit_mendung", "#c8ccd0", emit="#d4d8dc", strength=1.4), bevel=0)
    sil = mat("siluet_gedung", "#8a9098", emit="#8a9098", strength=0.6)
    sphere("kubah", 0.16, (0.62, 1.555, 1.42), sil, scale=(1, 0.02, 1.15), cut=lambda c: c.z < 0)
    box("badan_gedung", (0.7, 0.01, 0.22), (0.62, 1.556, 1.31), sil, bevel=0)
    cyl("menara_kubah", 0.03, 0.12, (0.62, 1.554, 1.66), sil, rot=(math.pi / 2, 0, 0), bevel=0, seg=10)
    kus = mat("kusen_kantor", "#e8e2d4", rough=0.5)
    for sx in (-1, 1): G(box("kusen", (0.06, 0.08, 1.2), (0.55 + sx * 0.62, 1.53, 1.65), kus, bevel=0.005), 0.004)
    for sz in (-1, 0, 1): G(box("kusen_h", (1.3, 0.08, 0.06), (0.55, 1.53, 1.65 + sz * 0.57), kus, bevel=0.005), 0.004)
    G(box("kusen_v", (0.04, 0.06, 1.1), (0.55, 1.53, 1.65), kus, bevel=0), 0.003)
    # bendera di tiang (kiri belakang)
    rod("tiang_bendera", (-0.9, 1.25, 0), (-0.9, 1.25, 2.2), 0.018, mat("kuningan", "#c8a24a", metal=0.8, rough=0.3))
    sphere("pucuk_tiang", 0.035, (-0.9, 1.25, 2.22), mat("kuningan", "#c8a24a", metal=0.8, rough=0.3))
    bd = bidang("bendera", 0.7, 0.4, (-0.55, 1.25, 1.95), mat_gambar("bendera", tekstur("bendera.png"), rough=0.8))
    sm = bd.modifiers.new("lipat", "SIMPLE_DEFORM"); sm.deform_method = "BEND"; sm.angle = 0.6; sm.deform_axis = "Z"
    # meja kerja
    kd = mat_textured("meja_kantor", "#4a2e1a", "#3a2212", "wood", 2.5, rough=0.4)
    G(box("meja", (1.6, 0.85, 0.05), (0.0, 0.25, Z - 0.025), kd, bevel=0.01), 0.006)
    G(box("meja_badan", (1.55, 0.8, Z - 0.05), (0.0, 0.27, (Z - 0.05) / 2), kd, bevel=0.01), 0.006)
    box("alas_tulis", (0.6, 0.42, 0.004), (0.02, 0.05, Z + 0.002), mat("alas_hijau", "#2e4a3a", rough=0.7), bevel=0)
    mesin_tik("mesin_tik", (-0.5, 0.35, Z), 0.25)
    telepon_putar("telepon", (0.55, 0.42, Z), -0.3)
    rr = random.Random(3)
    for k in range(2):
        for i in range(rr.randint(6, 9)):
            box("berkas", (0.24, 0.31, 0.012), (0.55 + k * 0.05, 0.05 + k * 0.08, Z + 0.006 + i * 0.013),
                mat("map_berkas" + str(i % 3), ("#d8c8a0", "#c8b088", "#e8dcc0")[i % 3], rough=0.8), rot=(0, 0, rr.uniform(-0.08, 0.08)), bevel=0.001)
    # lampu meja kuningan bertudung hijau
    lm = empty("lampu_hijau", (-0.3, 0.55, Z))
    kn = mat("kuningan", "#c8a24a", metal=0.8, rough=0.3)
    G(cyl("lh_alas", 0.08, 0.02, (0, 0, 0.01), kn, parent=lm, seg=24), 0.003)
    G(rod("lh_tiang", (0, 0, 0.02), (0, 0, 0.32), 0.008, kn, parent=lm), 0.002)
    G(cyl("lh_tudung", 0.03, 0.34, (0.0, -0.04, 0.34), mat("tudung_hijau", "#1e6a3e", rough=0.15, emit="#3a8a5a", strength=0.6),
          rot=(0, math.pi / 2, 0), parent=lm, seg=24), 0.003)
    lh = lampu("lh_cahaya", "AREA", 30, "#ffe0a8", (-0.3, 0.5, Z + 0.3), ukuran=0.3); arahkan(lh, (0.0, 0.1, Z))
    lw = lampu("jendela_kantor", "AREA", 160, "#c8d4e0", (0.55, 1.4, 1.65), ukuran=1.2); arahkan(lw, (0.0, 0.2, Z))
    li = lampu("isi_kantor", "AREA", 70, "#d8dce4", (0.6, -1.4, 1.7), ukuran=2.0); arahkan(li, (0.0, 0.2, Z))


def bangun_aksi():
    a, b, _ = RANGE["5a"]
    # dokumen meluncur masuk dari kanan bawah, ditaruh di atas alas tulis
    dk = empty("dokumen", (0, 0, 0))
    bidang("dokumen_muka", 0.215, 0.28, (0, 0, 0), mat_gambar("dokumen_aturan", tekstur("dokumen_aturan.png"), rough=0.8), rot=(-math.pi / 2, 0, 0), parent=dk)
    f_taruh = a + 22
    P.gerak(dk, [(a, tuple(DOK + Vector((0.06, -0.36, 0.08)))), (f_taruh - 4, tuple(DOK + Vector((0.01, -0.01, 0.01)))), (f_taruh, tuple(DOK))])
    P.gerak(dk, [(a, (0.15, 0, -0.5)), (f_taruh, (0, 0, -0.04))], "rotation_euler")
    # tangan kanan berkemeja: menaruh dokumen (ujung jari di tepi kanan bawah dokumen), lalu memegang stempel & menekan
    Tg = P.tangan("tgn5a", (0, 0, 0), kulit=KULIT, lengan=KEMEJA, lengan_tekstur="cloth", r_lengan=0.042, jempol_y=1)
    X = Vector((-0.75, 0.6, -0.28)).normalized(); Zl = Vector((0.12, 0.3, 0.95)); Zl = (Zl - X * X.dot(Zl)).normalized()
    Tg["root"].rotation_euler = rot_dari(X, Zl.cross(X), Zl)
    R = Tg["root"].rotation_euler.to_matrix()
    telapak = lambda p: tuple(Vector(p) - R @ Vector((0.045, 0, 0)))
    P.jari_pose(Tg, 1, (0.3, 0.3, 0.3, 0.3), dur=1, jempol=(0.0, 0.2, 0.3))
    # stempel di tatakan (kanan) — diambil, ditekan, diangkat
    st_root = empty("stempel", (0.3, -0.05, Z + 0.0045))
    G(cyl("stempel_kayu", 0.022, 0.07, (0, 0, 0.065), mat_textured("kayu_stempel", "#7a4a2a", "#5e3820", "wood", 3), parent=st_root, bevel=0.004, seg=20), 0.0015)
    G(sphere("stempel_kenop", 0.025, (0, 0, 0.11), mat("kenop", "#2a2a2a", rough=0.3), parent=st_root, seg=16), 0.0015)
    G(box("stempel_alas", (0.07, 0.04, 0.03), (0, 0, 0.015), mat("karet_stempel", "#3a2a2a", rough=0.7), parent=st_root, bevel=0.004), 0.0015)
    f_tekan = K("5a", "mewajibkan")
    f_ambil = f_tekan - 26
    st0 = Vector(st_root.location); tekan = DOK + Vector((0.03, -0.05, 0.0))
    P.gerak(Tg["root"], [(a, telapak(DOK + Vector((0.35, -0.3, 0.1)))), (f_taruh, telapak(DOK + Vector((0.11, -0.14, 0.042)))),
                         (f_taruh + 8, telapak(DOK + Vector((0.2, -0.2, 0.08)))), (f_ambil - 7, telapak(st0 + Vector((0.01, -0.01, 0.2)))), (f_ambil, telapak(st0 + Vector((0, 0, 0.13)))),   # turun dari atas, tidak menyapu gagang
                         (f_tekan - 8, telapak(tekan + Vector((0, 0, 0.2)))), (f_tekan, telapak(tekan + Vector((0, 0, 0.13)))),
                         (f_tekan + 6, telapak(tekan + Vector((0, 0, 0.135)))), (f_tekan + 16, telapak(tekan + Vector((0, 0, 0.24)))),
                         (b, telapak(tekan + Vector((0.12, -0.05, 0.3))))])
    P.jari_pose(Tg, f_ambil - 1, (0.7, 0.72, 0.72, 0.66), dur=5, jempol=(0.3, 0.6, 0.6))
    # stempel ikut tangan sejak diambil (salinan di tangan), yang di tatakan hilang
    scn.frame_set(f_ambil); bpy.context.view_layer.update()
    st_t = st_root.copy(); scn.collection.objects.link(st_t)
    for c in st_root.children:
        cc = c.copy(); cc.data = c.data; scn.collection.objects.link(cc); cc.parent = st_t; G(cc, 0.0015)
    st_t.location = st0 + Vector((0, 0, 0.0))
    bpy.context.view_layer.update()
    mw = st_t.matrix_world.copy(); st_t.parent = Tg["root"]; st_t.matrix_parent_inverse = Tg["root"].matrix_world.inverted(); st_t.matrix_world = mw
    for ob, on, off in ((st_root, None, f_ambil), (st_t, f_ambil, None)):
        k = [(1, (0.0001,) * 3 if on else (1,) * 3)]
        if on: k += [(on - 1, (0.0001,) * 3), (on, (1,) * 3)]
        if off: k += [(off - 1, (1,) * 3), (off, (0.0001,) * 3)]
        P.gerak(ob, k, "scale", interp="CONSTANT")
    # bekas stempel merah muncul saat ditekan
    cap = bidang("cap_disahkan", 0.11, 0.068, tuple(tekan + Vector((0, 0, 0.0015))), mat_gambar("stempel_img", tekstur("stempel.png"), alpha=True, rough=0.7),
                 rot=(-math.pi / 2, 0, 0.1))
    P.gerak(cap, [(1, (0.0001,) * 3), (f_tekan + 1, (0.0001,) * 3), (f_tekan + 2, (1, 1, 1))], "scale", interp="CONSTANT")
    OBJ["tekan"] = tekan


def bangun():
    bangun_dunia(); bangun_aksi()
    # 5a: sedang → dekat, dorong ke dokumen
    cam("5a", (0.25, -1.2, 1.45), (0.0, 0.25, Z + 0.15), 35,
        keys_loc=[(0.55, (0.16, -0.75, 1.22)), (1.0, (0.1, -0.42, 1.08))],
        keys_tgt=[(0.55, tuple(DOK + Vector((0.0, 0.08, 0.02)))), (1.0, tuple(DOK + Vector((0.01, 0.0, 0.0))))])
