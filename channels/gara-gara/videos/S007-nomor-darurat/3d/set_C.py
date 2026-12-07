"""Set C — ruang depan rumah tetangga di seberang, subuh 10 Nov 1935 (3b). Satuan meter, skala tokoh rig.

Ruang bertapet hijau tua, jendela geser tinggi bertirai di dinding −X (menghadap jalan); di luar: fasad rumah dokter dengan
pijar jingga berkedip (bidang & lampu jingga), kabut. Meja kecil dekat jendela dengan telepon tiang. Kursi berlengan, perapian
dengan jam di atasnya, rak buku, permadani, lampu meja redup. Tetangga (tanpa nama, nama tak terverifikasi) berpiyama + jubah:
bergegas dari pintu ke meja, mengangkat gagang ke telinga, memegang alas telepon, menunggu; wajah makin tegang.
Kamera: sedang 40 mm, samping depan, dorong pelan ke wajah.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(53)
MEJA = Vector((-1.55, 0.2, 0))


def bangun_dunia():
    Langit("#3a3028", "#3a3028", "#2a221c", 0.8)
    lt = mat_textured("lantai_papan", "#5a3a22", "#4a2e1a", "wood", 3, rough=0.55)
    G(box("lantai", (5, 5, 0.1), (0, 0, -0.05), lt, bevel=0))
    tp = mat_textured("tapet_hijau", "#2f4a3a", "#26402f", "cloth", 14, rough=0.9)
    for nm, sz, lc in (("dinding_blk", (5, 0.1, 3.2), (0, 2.5, 1.6)), ("dinding_kanan", (0.1, 5, 3.2), (2.5, 0, 1.6)),
                       ("dinding_depan", (5, 0.1, 3.2), (0, -2.5, 1.6))):
        box(nm, sz, lc, tp, bevel=0)
    # dinding jendela (−X) dengan lubang: empat potong
    for nm, sz, lc in (("dj_kiri", (0.1, 1.6, 3.2), (-2.5, -1.7, 1.6)), ("dj_kanan", (0.1, 2.2, 3.2), (-2.5, 1.4, 1.6)),
                       ("dj_bawah", (0.1, 1.2, 0.8), (-2.5, -0.3, 0.4)), ("dj_atas", (0.1, 1.2, 0.5), (-2.5, -0.3, 2.95))):
        box(nm, sz, lc, tp, bevel=0)
    box("plafon", (5, 5, 0.08), (0, 0, 3.2), mat("plafon_krem", "#d8ccb4", rough=0.9), bevel=0)
    putih = mat("kayu_putih", "#e4ddd0", rough=0.5)
    for nm, sz, lc in (("plint", (5, 0.03, 0.18), (0, 2.44, 0.09)), ("plint_k", (0.03, 5, 0.18), (2.44, 0, 0.09)), ("lis_plafon", (5, 0.06, 0.12), (0, 2.42, 3.1))):
        box(nm, sz, lc, putih, bevel=0)
    # jendela: bingkai + kisi + kaca bening; tirai beludru merah tua
    G(box("jendela_ambang", (0.3, 1.4, 0.08), (-2.4, -0.3, 0.84), putih, bevel=0.01), 0.006)
    for y in (-0.9, 0.3): G(box("jendela_v", (0.08, 0.06, 1.9), (-2.48, y, 1.85), putih, bevel=0.005), 0.004)
    for z in (0.85, 1.85, 2.75): box("jendela_h", (0.08, 1.25, 0.05), (-2.48, -0.3, z), putih, bevel=0)
    for y in (-0.5, -0.1): box("jendela_kisi", (0.06, 0.03, 1.9), (-2.48, y, 1.85), putih, bevel=0)
    tr = mat_textured("tirai_beludru", "#6a1a1e", "#561418", "cloth", 16, rough=0.9)
    for sy in (-1, 1):
        for k in range(4): G(cyl("tirai", 0.06, 2.6, (-2.38, -0.3 + sy * (0.72 + k * 0.08), 1.6), tr, bevel=0), 0.006)
    rod("rel_tirai", (-2.38, -1.4, 2.95), (-2.38, 0.8, 2.95), 0.015, mat("kuningan", "#c8a03a", metal=0.9, rough=0.3))
    # luar jendela: rumah dokter berpijar + kabut
    luar = empty("luar", (-9.0, -0.3, 0))
    G(box("fasad_luar", (0.3, 9, 9), (0, 0, 4.5), mat_textured("bata_luar", "#5a3022", "#4a2618", "cloth", 18, rough=0.9), parent=luar, bevel=0))
    api = mat("pijar_luar", "#2a1a12", emit="#ff7a2a", strength=6.0)
    for y in (-1.4, 0.4, 1.8):
        box("jendela_api", (0.05, 1.0, 1.8), (0.16, y, 1.9), api, parent=luar, bevel=0)
    for y in (-1.4, 0.4, 1.8):
        for z in (4.6, 7.2): box("jendela_gelap", (0.05, 1.0, 1.8), (0.16, y, z), mat("kaca_gelap_luar", "#1a2026", rough=0.2), parent=luar, bevel=0)
    inp = api.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    a, b, _ = RANGE["3b"]
    P.kunci_nilai(inp, [(f, rr.uniform(3.5, 7.5)) for f in range(1, b + 2, 3)])
    la = lampu("api_luar", "AREA", 700, "#ff7a2a", (-3.2, -0.3, 1.8), ukuran=1.5); arahkan(la, (0, 0, 1.2))
    kunci(la.data, "energy", [(f, rr.uniform(450, 950)) for f in range(1, b + 2, 3)])
    box("langit_luar", (0.1, 20, 12), (-12, 0, 6), mat("langit_subuh", "#5a6a80", emit="#6a7a90", strength=0.6), bevel=0)
    # perabot
    ky = mat_textured("kayu_mahoni", "#5a2e1a", "#4a2414", "wood", 3, rough=0.45)
    G(cyl("meja_bundar", 0.36, 0.04, tuple(MEJA + Vector((0, 0, 0.72))), ky, seg=32), 0.006)
    G(cyl("meja_tiang", 0.05, 0.68, tuple(MEJA + Vector((0, 0, 0.36))), ky, seg=12), 0.006)
    G(cyl("meja_kaki", 0.22, 0.04, tuple(MEJA + Vector((0, 0, 0.02))), ky, seg=24), 0.006)
    OBJ["tel"] = Z.telepon_tiang("telepon", tuple(MEJA + Vector((0.1, 0.26, 0.74))), rotz=math.radians(-110))
    G(box("buku_telepon", (0.22, 0.3, 0.04), tuple(MEJA + Vector((-0.1, -0.12, 0.76))), mat("sampul_merah", "#7a2a22", rough=0.6), rot=(0, 0, 0.3), bevel=0.01), 0.004)
    kursi = empty("kursi", (0.6, 1.4, 0)); kursi.rotation_euler = (0, 0, math.radians(200))
    kl = mat_textured("kulit_kursi", "#6a3a22", "#5a2e1a", "cloth", 6, rough=0.5)
    G(box("kursi_dudukan", (0.8, 0.7, 0.4), (0, 0, 0.3), kl, parent=kursi, bevel=0.08), 0.008)
    G(box("kursi_sandar", (0.8, 0.2, 0.9), (0, 0.3, 0.75), kl, parent=kursi, bevel=0.08), 0.008)
    for sx in (-1, 1): G(box("kursi_lengan", (0.16, 0.7, 0.55), (sx * 0.4, 0, 0.5), kl, parent=kursi, bevel=0.07), 0.008)
    # perapian + jam + lilin
    pr = empty("perapian", (2.42, 0.4, 0)); pr.rotation_euler = (0, 0, math.pi / 2)
    marmer = mat_textured("marmer", "#d8d0c4", "#c8c0b4", "cloth", 4, rough=0.3)
    G(box("perapian_badan", (1.5, 0.3, 1.2), (0, 0, 0.6), marmer, parent=pr, bevel=0.02), 0.008)
    box("perapian_lubang", (0.8, 0.32, 0.7), (0, 0.0, 0.4), mat("lubang_gelap", "#0c0a08", rough=0.9), parent=pr, bevel=0)
    G(box("perapian_rak", (1.7, 0.36, 0.06), (0, 0, 1.23), marmer, parent=pr, bevel=0.01), 0.006)
    G(box("jam_badan", (0.3, 0.14, 0.36), (0, 0, 1.44), ky, parent=pr, bevel=0.04), 0.004)
    cyl("jam_muka", 0.1, 0.01, (0, -0.075, 1.48), mat("muka_jam", "#efe8d8", rough=0.4), rot=(math.pi / 2, 0, 0), parent=pr)
    bara = lampu("bara", "POINT", 8, "#ff6a2a", (0, -0.1, 0.25), ukuran=0.3, parent=pr)
    # rak buku di dinding belakang
    rk = empty("rak_buku", (0.9, 2.3, 0))
    for z in (0.05, 0.5, 0.95, 1.4, 1.85):
        G(box("rak_papan", (1.4, 0.32, 0.03), (0, 0, z), ky, parent=rk, bevel=0.004), 0.004)
        x = -0.65
        while x < 0.62 and z < 1.8:
            w = rr.uniform(0.04, 0.08); h = rr.uniform(0.25, 0.38)
            box("buku", (w, 0.22, h), (x + w / 2, 0, z + 0.015 + h / 2), mat(f"buku_c{int(x * 100) % 5}", rr.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#3a2a3a")), rough=0.7), parent=rk, bevel=0.003)
            x += w + 0.006
    for sx in (-0.7, 0.7): G(box("rak_sisi", (0.03, 0.32, 1.9), (sx, 0, 0.95), ky, parent=rk, bevel=0.004), 0.004)
    box("permadani", (2.6, 2.0, 0.01), (0.1, 0.3, 0.005), mat_textured("permadani", "#6a2a22", "#4a1e1a", "cloth", 7, rough=0.95), bevel=0)
    for i, (x, z) in enumerate(((1.6, 1.9), (-0.4, 2.0))):
        G(box("lukisan", (0.6, 0.04, 0.45), (x, 2.44, z), mat("bingkai_emas", "#a88a3a", metal=0.7, rough=0.4), bevel=0.01), 0.004)
        bidang(f"lukisan_isi{i}", 0.5, 0.36, (x, 2.415, z), mat(f"lukisan{i}", ("#5a6a4a", "#7a5a3a")[i], rough=0.6), rot=(0, 0, math.pi))
    # lampu meja kecil redup (baru dinyalakan)
    G(cyl("lampu_meja_kaki", 0.06, 0.4, (1.9, 1.9, 0.92), mat("kuningan", "#c8a03a", metal=0.9, rough=0.3), seg=12), 0.004)
    G(box("meja_sudut", (0.5, 0.5, 0.72), (1.9, 1.9, 0.36), ky, bevel=0.02), 0.006)
    G(cyl("lampu_meja_tudung", 0.2, 0.22, (1.9, 1.9, 1.22), mat("tudung_kain", "#e8d8a8", emit="#ffd08a", strength=1.2), r2=0.12, seg=24), 0.004)
    lampu("lampu_meja", "POINT", 120, "#ffcf8a", (1.9, 1.9, 1.2), ukuran=0.2)
    isi = lampu("isi_ruang", "AREA", 260, "#9ab0d0", (0.5, -1.5, 2.9), ukuran=2.5); arahkan(isi, (-1, 0.3, 0.9))
    kunci_ = lampu("kunci_wajah", "AREA", 90, "#ffe2c0", (-0.4, -0.9, 1.9), ukuran=0.8); arahkan(kunci_, (-1.5, 0.78, 1.3))
    lampu("pantul_lantai", "AREA", 60, "#c8b8a0", (0, 0, 0.05), ukuran=3.0).rotation_euler = (math.pi, 0, 0)


def bangun_tokoh():
    a, b, _ = RANGE["3b"]
    Q = T("Tetangga", (1.0, 1.6, 0), P.arah_rz(Vector((-1, -0.3, 0))), kulit="#e6b896", baju="#b8c4d8", celana="#b8c4d8",
          rambut="#3a2a1e", gaya_rambut="short", kumis="#3a2a1e", seed=701)
    OBJ["Q"] = Q
    # jubah tidur: badan luar bermotif garis (bola pipih di atas torso)
    jb = mat_textured("jubah_garis", "#5a2a3a", "#4a2030", "cloth", 18, rough=0.85)
    sphere("jubah", 1.0, (0, 0.01, 0.2), jb, scale=(0.27, 0.21, 0.36), seg=32, parent=Q["spine"])
    ekspresi_seketika(Q, a, "khawatir")
    # bergegas ke meja
    tiba = P.rute(Q, a - 26, [(1.0, 1.6, 0), (-0.4, 1.0, 0), (-1.42, 0.86, 0)], kec=2.2, jeda=4)
    putar(Q, tiba, P.arah_rz(Vector((0.35, -1, 0))), dur=8)
    tel = OBJ["tel"]; gg = tel["gagang"]
    scn.frame_set(tiba + 10); bpy.context.view_layer.update()
    p_gg = gg.matrix_world.translation.copy()
    P.raih(Q, "R", p_gg + Vector((0, 0, 0.02)), tiba + 4, dur=8, ujung=(0, 0, -0.05))
    # gagang di pengait disembunyikan, gagang kedua (lebih besar agar terbaca) menempel di tangan sejak saat diraih
    f_ambil = tiba + 12
    tampak(gg, 1, True); tampak(gg, f_ambil, False)
    scn.frame_set(f_ambil); bpy.context.view_layer.update()
    hit = mat("bakelit_hitam_g", "#141414", rough=0.25, spec=0.6)
    g2 = empty("gagang_tangan", (0, 0, 0))
    G(cyl("gagang_tangan_badan", 0.03, 0.24, (0, 0, 0.05), hit, parent=g2, seg=12), 0.003)
    G(cyl("gagang_tangan_mangkuk", 0.06, 0.05, (0, 0, 0.19), hit, r2=0.035, parent=g2, seg=16), 0.003)
    kab = mat("kabel_kain_c", "#2a2018", rough=0.8)
    for k in range(5): G(torus(f"gagang_kabel{k}", 0.012, 0.004, (0, 0, -0.08 - k * 0.012), kab, parent=g2), 0.001)
    P.pegang(Q, "R", g2, dz=-0.02) if hasattr(P, "pegang") else U.pegang(Q, "R", g2, dz=-0.02)
    tampak(g2, 1, False); tampak(g2, f_ambil, True)
    # kabel kain dari gagang ke batang telepon tidak dibuat (bergerak); cukup terbaca dari pose
    pose(Q, tiba + 16, dur=10, shR=(-1.3, 0.35, 0), elR=2.25)            # pose gagang-di-telinga (Short 005 set_D 4c)
    # sesampai di telinga: gagang ketiga menempel di kepala (mangkuk di telinga kanan, badan turun ke tangan) agar selalu terlihat
    f_telinga = tiba + 24
    tampak(g2, f_telinga, False)
    g3 = empty("gagang_telinga", (0.37, -0.03, -0.03), Q["head"]); g3.rotation_euler = (0.25, 0, 0)
    G(cyl("gagang_telinga_mangkuk", 0.065, 0.05, (0.0, 0, 0), hit, r2=0.04, rot=(0, math.pi / 2, 0), parent=g3, seg=16), 0.003)
    G(cyl("gagang_telinga_badan", 0.032, 0.24, (0.035, 0, -0.13), hit, parent=g3, seg=12), 0.003)
    tampak(g3, 1, False); tampak(g3, f_telinga, True)
    # tangan kiri memegang alas telepon (corong di depan mulut, gaya candlestick)
    P.raih(Q, "L", tel["root"].matrix_world.translation + Vector((0, 0, 0.18)), tiba + 20, dur=10, ujung=(0, 0, -0.05))
    # menunggu: melirik ke jendela, kembali, makin tegang
    lihat(Q, tiba + 46, yaw=-0.5, pitch=0.05, dur=10)
    lihat(Q, tiba + 78, yaw=0.0, pitch=-0.05, dur=10)
    ekspresi(Q, tiba + 82, "tegang", dur=12)
    lihat(Q, b - 30, yaw=-0.35, pitch=0.0, dur=10)


def bangun_kamera():
    a, b, _ = RANGE["3b"]
    Q = OBJ["Q"]
    cam("3b", (0.5, -2.3, 1.45), (-1.2, 0.6, 1.0), 32, keys_loc=[(0.3, (0.3, -2.1, 1.42)), (1.0, (-0.75, -1.05, 1.38))],
        keys_tgt=[(0.3, (-1.35, 0.6, 1.1)), (1.0, (-1.5, 0.75, 1.35))], dof=(Q["head"], 2.2), goyang=0.0018)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
