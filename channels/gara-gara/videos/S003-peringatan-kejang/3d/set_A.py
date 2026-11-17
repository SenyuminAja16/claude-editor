"""Set A — kamar/ruang keluarga Indonesia, malam hari ini (1a, 6a, 7a, 7b, akhir). Satuan meter, skala tokoh rig.

Kamu duduk di sofa rendah (dudukan 0,2 m — kaki tokoh 0,47 m) di titik asal, menghadap −Y (ke TV datar di dinding y −2,45).
HP di tangan kiri, layar menghadap mata. Kepala tokoh kartun besar (r 0,34) menutupi HP dari kamera "atas bahu", jadi 1a/7a/6a-awal
memakai kamera POV di titik mata dengan kepala disembunyikan (badan, lutut, sofa tetap terlihat seperti sudut pandang sendiri);
6a/7a bagian kedua memotong ke wajah. Lampu berdiri bertali tarik di kanan sofa: dinyalakan di 7b (satu kali, bukan kedip).
Layar HP (layar_multi): 0 peringatan · 1 peringatan (tombol ditekan) · 2 anime · 3 anime ledakan · 4 film.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}; TKH = {}
MATA = Vector((0.0, -0.3, 1.12))                     # titik mata Kamu (kepala sedikit menunduk) — kamera POV
HP_POS = Vector((-0.12, -0.4, 0.66))                # pusat HP di tangan kiri (setinggi perut; lengan tokoh pendek)
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
LAMPU_X = 0.82


def bangun_dunia():
    L = Langit("#0c111d", "#111a2c", "#0a0f1b", 0.35); OBJ["langit"] = L
    # ---- lantai keramik, dinding, plafon
    ubin = P.mat_ubin("keramik", "#e6dccb", "#ddd2bf", "#b9ad98", 0.4, rough=0.25)
    G(box("lantai", (5.2, 3.6, 0.1), (0, -0.85, -0.05), ubin, bevel=0))
    cat = mat_textured("cat_dinding", "#d9cfb5", "#cfc4a8", "cloth", 2.5, rough=0.85)
    cat2 = mat_textured("cat_dinding_depan", "#9fb5a4", "#93aa98", "cloth", 2.5, rough=0.85)
    box("dinding_blk", (5.2, 0.1, 2.8), (0, 0.95, 1.4), cat, bevel=0)
    box("dinding_depan", (5.2, 0.1, 2.8), (0, -2.65, 1.4), cat2, bevel=0)
    box("dinding_kiri", (0.1, 3.6, 2.8), (-2.6, -0.85, 1.4), cat, bevel=0)
    box("dinding_kanan", (0.1, 3.6, 2.8), (2.6, -0.85, 1.4), cat, bevel=0)
    box("plafon", (5.2, 3.6, 0.08), (0, -0.85, 2.8), mat("plafon", "#efeae0", rough=0.9), bevel=0)
    plint = mat("plint", "#6b5440", rough=0.6)
    for nm, sz, lc in (("plint_blk", (5.2, 0.03, 0.08), (0, 0.89, 0.04)), ("plint_depan", (5.2, 0.03, 0.08), (0, -2.59, 0.04)),
                       ("plint_kiri", (0.03, 3.6, 0.08), (-2.54, -0.85, 0.04)), ("plint_kanan", (0.03, 3.6, 0.08), (2.54, -0.85, 0.04))):
        box(nm, sz, lc, plint, bevel=0)
    # ---- sofa, karpet, meja kecil (teh, toples kerupuk)
    OBJ["sofa"] = P.sofa("sofa", (-0.45, 0.17, 0), 0.0, warna="#7a8f9c", lebar=1.8, dalam=0.56, bantal=(-0.72, -0.3))
    box("karpet", (2.2, 1.5, 0.012), (-0.3, -1.05, 0.006), mat_textured("karpet", "#a3563a", "#8a4630", "cloth", 9, rough=0.95), bevel=0)
    kayu = mat_textured("kayu_meja", "#7a5236", "#64412a", "wood", 4, rough=0.5)
    G(box("meja_kecil", (0.9, 0.5, 0.04), (-0.25, -1.05, 0.28), kayu, bevel=0.015), 0.008)
    for sx in (-0.4, 0.4):
        for sy in (-0.2, 0.2): G(box("kaki_meja", (0.04, 0.04, 0.26), (-0.25 + sx, -1.05 + sy, 0.13), kayu, bevel=0.005), 0.006)
    gls = mat_alpha("gelas", "#e8f0f2", 0.35, rough=0.05)
    G(cyl("gelas_teh", 0.04, 0.11, (-0.45, -0.95, 0.355), gls, bevel=0), 0.004)
    cyl("teh", 0.036, 0.08, (-0.45, -0.95, 0.342), mat("teh", "#8a3f12", rough=0.15), bevel=0)
    G(cyl("toples", 0.08, 0.17, (-0.05, -1.1, 0.385), mat_alpha("toples", "#eef4f4", 0.3, rough=0.05), bevel=0.01), 0.004)
    cyl("toples_tutup", 0.085, 0.03, (-0.05, -1.1, 0.485), mat("tutup_toples", "#c8261d", rough=0.4), bevel=0.005)
    rr = random.Random(3)
    for i in range(9):
        sphere("kerupuk", 0.045, (-0.05 + rr.uniform(-0.035, 0.035), -1.1 + rr.uniform(-0.035, 0.035), 0.33 + i * 0.016),
               mat("kerupuk", "#f0dca8", rough=0.8), scale=(1, 1, 0.3), seg=10)
    G(box("remote", (0.05, 0.16, 0.02), (0.1, -0.92, 0.31), mat("remote", "#26282c", rough=0.4), rot=(0, 0, 0.4), bevel=0.008), 0.004)
    # ---- dinding depan: TV datar mati di atas bufet, hiasan
    G(box("tv_datar", (1.3, 0.05, 0.76), (0, -2.58, 1.35), mat("bingkai_tv", "#141518", rough=0.3), bevel=0.01), 0.006)
    box("tv_kaca", (1.25, 0.01, 0.71), (0, -2.553, 1.35), mat("kaca_tv_mati", "#0b0c0f", rough=0.08, spec=0.8), bevel=0)
    G(box("bufet", (1.9, 0.4, 0.42), (0, -2.38, 0.21), mat_textured("bufet", "#5e4330", "#4c3524", "wood", 3, rough=0.5), bevel=0.02), 0.008)
    for i, x in enumerate((-0.6, 0.0, 0.6)):
        box("pintu_bufet", (0.56, 0.01, 0.34), (x, -2.585 + 0.4, 0.21), mat("pintu_bufet", "#6a4c37", rough=0.5), bevel=0.005)
    P.tanaman("tanaman_bufet", (-0.75, -2.35, 0.42), s=0.45)
    for i, (x, c) in enumerate(((0.55, "#2a62b5"), (0.66, "#e2a04a"), (0.74, "#2f8f6f"))):
        G(box("buku_bufet", (0.06, 0.18, 0.24), (x, -2.36, 0.54), mat(f"buku{i}", c, rough=0.7), bevel=0.005), 0.004)
    # ---- kipas angin berdiri (kiri depan, menghadap Kamu)
    OBJ["kipas"], OBJ["baling"] = P.kipas("kipas", (-1.45, -1.35, 0), rotz=2.32)
    # ---- lampu berdiri bertali (kanan sofa) — mati sampai 7b
    root, cahaya, tali, emisi = P.lampu_berdiri("lampu_berdiri", (LAMPU_X, 0.12, 0), energi=0.0)
    root.rotation_euler = (0, 0, math.pi)          # tali ke arah Kamu (x 0,70)
    OBJ["lampu"] = dict(root=root, cahaya=cahaya, tali=tali, emisi=emisi)
    # ---- dinding kiri: jendela bertirai (cahaya bulan/jalan), rak buku
    G(box("kusen_jendela", (0.08, 1.2, 1.2), (-2.56, -1.55, 1.5), mat("kusen", "#e8e2d6", rough=0.5), bevel=0.01), 0.006)
    box("kaca_jendela", (0.02, 1.1, 1.1), (-2.53, -1.55, 1.5), mat("malam_luar", "#1a2a48", emit="#22365c", strength=0.6), bevel=0)
    trs = mat_textured("tirai", "#c9a96a", "#b8975a", "cloth", 18, rough=0.95)
    for sy in (-1, 1):
        for k in range(5):
            G(cyl("tirai", 0.05, 1.7, (-2.45, -1.55 + sy * (0.5 + k * 0.07), 1.45), trs, bevel=0), 0.006)
    rod("rel_tirai", (-2.45, -2.3, 2.32), (-2.45, -0.8, 2.32), 0.012, mat("rel", "#8a8f96", metal=0.7))
    rak = empty("rak", (-2.38, 0.35, 0)); rak.rotation_euler = (0, 0, -math.pi / 2)
    rk = mat_textured("rak", "#8a6a4a", "#76583c", "wood", 3, rough=0.6)
    for z in (0.02, 0.42, 0.82, 1.22):
        G(box("rak_papan", (0.9, 0.3, 0.03), (0, 0, z), rk, parent=rak, bevel=0.005), 0.006)
    for sx in (-0.45, 0.45): G(box("rak_sisi", (0.03, 0.3, 1.24), (sx, 0, 0.62), rk, parent=rak, bevel=0.005), 0.006)
    for z in (0.04, 0.44, 0.84):
        x = -0.4
        while x < 0.38:
            w = rr.uniform(0.04, 0.07); hgt = rr.uniform(0.22, 0.32)
            box("buku", (w, 0.2, hgt), (x + w / 2, 0, z + hgt / 2), mat(f"buku_rak{int(x*100)%6}", rr.choice(("#2a62b5", "#c8261d", "#e2a04a", "#2f8f6f", "#7a5c8e", "#d9d2c0")), rough=0.7), parent=rak, bevel=0.003)
            x += w + 0.006
    P.tanaman("tanaman_sudut", (2.1, -2.15, 0), s=0.8)
    # ---- dinding belakang: foto berbingkai, jam dinding
    for i, (x, z, w, h) in enumerate(((-0.9, 1.55, 0.5, 0.38), (-0.25, 1.7, 0.34, 0.44), (0.4, 1.55, 0.5, 0.38))):
        G(box("bingkai_foto", (w, 0.03, h), (x, 0.88, z), mat("bingkai_foto", "#3a2c22", rough=0.5), bevel=0.006), 0.005)
        bidang(f"foto{i}", w - 0.06, h - 0.06, (x, 0.864, z), mat(f"foto{i}", ("#8fb4d9", "#d9a46a", "#7fa77a")[i], rough=0.4), rot=(0, 0, math.pi))
    G(cyl("jam", 0.16, 0.03, (1.4, 0.88, 1.9), mat("jam", "#f4f1ea", rough=0.4), rot=(math.pi / 2, 0, 0), bevel=0.01), 0.006)
    # ---- dinding kanan: pintu (lorong terang hangat lewat celah bawah)
    G(box("pintu", (0.05, 0.9, 2.05), (2.56, -1.0, 1.025), mat_textured("pintu", "#8a6446", "#76543a", "wood", 3, rough=0.5), bevel=0.01), 0.006)
    box("celah_pintu", (0.02, 0.86, 0.02), (2.55, -1.0, 0.01), mat("celah", "#ffd08a", emit="#ffc070", strength=8), bevel=0)
    G(box("saklar", (0.02, 0.08, 0.12), (2.54, -0.42, 1.25), mat("saklar", "#f2f2ee", rough=0.4), bevel=0.005), 0.004)
    cyl("lampu_plafon", 0.22, 0.06, (0, -0.9, 2.74), mat("lampu_plafon_mati", "#f4f1ea", rough=0.3), bevel=0.02)
    # ---- cahaya malam (lampu kamar padam): bulan/jalan dari jendela, lorong, isi lemah
    bl = lampu("bulan", "AREA", 70, "#8fb0ff", (-3.2, -1.55, 1.7), ukuran=1.2); arahkan(bl, (0.2, -0.6, 0.4))
    lr = lampu("lorong", "AREA", 18, "#ffc98a", (2.4, -1.0, 0.25), ukuran=0.8); arahkan(lr, (1.2, -1.0, 0.0))
    isi = lampu("isi_malam", "AREA", 60, "#6f7fa8", (0.6, -1.4, 2.6), ukuran=2.5); arahkan(isi, (0, -0.4, 0.6))
    # ---- sesudah lampu menyala (7b): lampu berdiri + isi hangat; dikunci di bangun_shot
    terang = lampu("isi_terang", "AREA", 0, "#ffe2b8", (0.3, -1.0, 2.6), ukuran=3.0); arahkan(terang, (0, -0.6, 0.4))
    OBJ["isi_terang"] = terang; OBJ["isi_malam"] = isi; OBJ["bulan"] = bl


def bangun_tokoh():
    TKH["kamu"] = K_ = T("Kamu", (0, 0, 0), 0.0, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    seketika(K_, F0, **DUDUK, shL=(-1.0, 0.1, 0), elL=1.0, shR=(-0.3, 0.1, 0), elR=0.6)
    # HP: pegangan tangan kiri dicari dari titik dunia; layar menghadap mata
    H = P.hp("hp", loc=tuple(HP_POS)); OBJ["hp"] = H
    scn.frame_set(1); bpy.context.view_layer.update()
    P.hadapkan(H["root"], MATA)
    bpy.context.view_layer.update()
    n = (MATA - HP_POS).normalized(); atas = H["root"].matrix_world.to_3x3() @ Vector((0, 0, 1))
    OBJ["normal"] = n
    P.raih(K_, "L", HP_POS - n * 0.065 - atas * 0.085, F0, dur=1, ujung=(0, 0, -0.05), overshoot=0)   # telapak di balik HP, bawah
    P.tempel_tangan(K_, "L", H["root"], F0 + 3)
    OBJ["pegang_L"] = (K_["_state"]["shL"], K_["_state"]["elL"])
    gambar = ["hp_peringatan.png", "hp_peringatan_tekan.png", "anime_normal.png", "anime_ledakan.png", "hp_film.png"]
    Ly = P.layar_multi("hp_layar", H["w"], H["h"], (0, 0, 0), gambar, parent=H["layar"], kuat=1.5); OBJ["layar"] = Ly
    cl = lampu("hp_cahaya", "POINT", 3.0, "#dfe8ff", (0, -0.14, 0), ukuran=0.06, parent=H["root"]); OBJ["hp_cahaya"] = cl
    cl.data.specular_factor = 0.0                                  # tanpa pantulan bulat di kaca layar
    # jempol tangan kiri (yang memegang HP) — menempel di HP, berporos di tepi kanan layar (sisi tangan pegang), menekan tombol
    sk = mat("kulit_#8d5b3c", "#8d5b3c")
    jp = empty("jempol_poros", (H["w"] / 2 + 0.006, -0.016, -0.065), H["root"]); OBJ["jempol"] = jp
    G(sphere("jempol_pangkal", 0.021, (0, 0, 0), sk, parent=jp, seg=14), 0.005)
    G(cyl("jempol_ruas", 0.016, 0.05, (-0.027, 0, 0), sk, rot=(0, math.pi / 2, 0), parent=jp, bevel=0), 0.005)
    G(sphere("jempol_ujung", 0.0165, (-0.054, 0, 0), sk, parent=jp, seg=14), 0.005)
    sphere("jempol_kuku", 0.011, (-0.056, -0.012, 0), mat("kuku", "#c79a80", rough=0.3), scale=(1, 0.35, 0.8), parent=jp, seg=10)
    jempol([(1, *JEMPOL["diam"])])


def titik_layar(u=0.0, v=0.0, angkat=0.0):
    """Titik dunia di layar HP: u, v = −0,5…0,5 (kiri→kanan, bawah→atas) + angkat (m) ke arah mata."""
    H = OBJ["hp"]; bpy.context.view_layer.update()
    mw = H["layar"].matrix_world
    return mw @ Vector((u * H["w"], -angkat, v * H["h"]))


TOMBOL = (0.0, 0.5 - 1650 / 2340)          # pusat tombol "Lanjutkan" di hp_peringatan.png


def kepala(on_off):
    """on_off = [(frame, tampak?)]; kepala & rambut disembunyikan di kamera POV."""
    K_ = TKH["kamu"]
    obs = [K_["hidle"]] + list(K_["hidle"].children_recursive)
    for f, on in on_off:
        for o in obs:
            o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
    for o in obs: U._konstan(o, "hide_render")


# jempol: (θ putar di bidang layar, φ angkat dari layar) — poros di tepi layar, ujung ±5,5 cm ke arah tengah
JEMPOL = {"diam": (1.15, 0.2), "layang": (0.31, 0.5), "tekan": (0.31, 0.04), "layang2": (0.42, 0.42), "tekan2": (0.42, 0.04)}


def jempol(keys):
    jp = OBJ["jempol"]
    for f, th, ph in keys:
        jp.rotation_euler = (0, th, ph); jp.keyframe_insert("rotation_euler", frame=f)


def ketuk(f, tekan=True, tahan=0, dur=6, kemana="", kembali=True):
    """Jempol: dari diam ke melayang di atas tombol (f−dur → f), menekan (f+3), naik (f+6+tahan), lalu diam lagi.
    Kembalikan frame tekan."""
    jempol([(f - dur, *JEMPOL["diam"]), (f, *JEMPOL["layang" + kemana])])
    if not tekan: return None
    jempol([(f + 3, *JEMPOL["tekan" + kemana]), (f + 6 + tahan, *JEMPOL["layang" + kemana])])
    if kembali: jempol([(f + 14 + tahan, *JEMPOL["diam"])])
    return f + 3


def pose_duduk(f, **ubah):
    K_ = TKH["kamu"]; shL, elL = OBJ["pegang_L"]
    seketika(K_, f, **dict(DUDUK, shL=shL, elL=elL, spine=(0, 0, 0), neck=(0.45, 0, 0), **ubah))


def cam_pov(shot, lens=50, mundur=0.0, f0=None):
    n = OBJ["normal"]; ctr = titik_layar(0, 0.02)
    loc = ctr + (MATA - ctr) * (1.0 + mundur)
    return cam(shot, tuple(loc), tuple(ctr), lens, dof=(OBJ["hp"]["root"], 2.8), goyang=0.0025)


def cam_tambah(nama, f, loc, tgt, lens, dof=None):
    """Kamera kedua di dalam satu shot (potong keras di frame f): marker sendiri."""
    c, r, t = kamera("K" + nama, loc, tgt, lens, dof=dof, goyang=0.0025); c.data.clip_start = 0.02
    mk = scn.timeline_markers.new(nama, frame=f); mk.camera = c
    return c


def bangun_shot():
    K_ = TKH["kamu"]; Ly = OBJ["layar"]; Lm = OBJ["lampu"]
    # kipas berputar pelan sepanjang set (1 putaran / 1,6 dtk, 3 sudu → 1,9 lintasan/dtk: bukan strobo)
    bal = OBJ["baling"]
    kunci(bal, "rotation_euler", [(F0, (0, 0, 0)), (F1, (0, (F1 - F0) / 38.4 * 2 * math.pi, 0))], interp="LINEAR")
    # lampu: padam s/d 7b, menyala sekali
    a7b = RANGE["7b"][0]; f_on = a7b + 27
    for inp_owner, path, off, on in ((Lm["cahaya"].data, "energy", 0.0, 160.0), (OBJ["isi_terang"].data, "energy", 0.0, 420.0),
                                     (OBJ["isi_malam"].data, "energy", 60.0, 10.0), (OBJ["bulan"].data, "energy", 70.0, 30.0)):
        kunci(inp_owner, path, [(1, off), (f_on, on)], interp="CONSTANT")
    P.kunci_nilai(Lm["emisi"], [(1, 0.0), (f_on, 3.5)], konstan=True)
    bgS = OBJ["langit"].bg.inputs["Strength"]
    P.kunci_nilai(bgS, [(1, 0.35), (f_on, 0.5)], konstan=True)
    hpc = OBJ["hp_cahaya"].data
    # ---------- 1a: POV, layar peringatan; telunjuk langsung menekan "Lanjutkan"
    a, b, _ = RANGE["1a"]
    pose_duduk(a)
    P.tampil(Ly, 0, 1)
    kepala([(1, False), (RANGE["6a"][0], False)])
    f_tekan = ketuk(a + 9, dur=7)
    P.tampil(Ly, 1, f_tekan)
    cam_pov("1a", lens=60)
    # ---------- 6a: anime di HP — ledakan tumbuh pelan, lalu sengaja diredupkan (abu-abu gelap), terang lagi; potong ke wajah
    a, b, _ = RANGE["6a"]
    pose_duduk(a); ekspresi_seketika(K_, a, "netral")
    seketika(K_, a, shR=(-0.3, 0.1, 0), elR=0.6)
    P.tampil(Ly, 2, a)
    f_l = K("6a", "ledakan"); f_r = K("6a", "redup"); f_s = K("6a", "sengaja"); f_cut = K("6a", "itu", n=1)
    P.lebur(Ly, 3, f_l - 2, f_l + 22)                                  # ledakan tumbuh ±1 dtk (tanpa kilat)
    P.kunci_nilai(Ly["kuat"], [(a, 1.5), (f_r - 8, 1.5), (f_r + 10, 0.42)])        # meredup ±0,75 dtk
    P.kunci_nilai(Ly["sat"], [(a, 1.0), (f_r - 8, 1.0), (f_r + 10, 0.18)])
    P.kunci_nilai(Ly["kuat"], [(f_s + 6, 0.42), (b - 6, 1.2)]); P.kunci_nilai(Ly["sat"], [(f_s + 6, 0.18), (b - 6, 0.9)])
    kunci(hpc, "energy", [(a, 3.0), (f_l - 2, 3.0), (f_l + 22, 5.0), (f_r - 8, 5.0), (f_r + 10, 1.3), (f_s + 6, 1.3), (b - 6, 2.8)])
    kunci(hpc, "color", [(a, (0.85, 0.9, 1.0)), (f_l - 2, (0.85, 0.9, 1.0)), (f_l + 22, (1.0, 0.72, 0.45)), (f_r + 10, (0.75, 0.75, 0.78)),
                         (b - 6, (0.9, 0.85, 0.8))])
    cam_pov("6a", lens=56, mundur=0.1)
    kepala([(f_cut, True)])
    ekspresi(K_, f_cut + 2, "fokus", dur=8)
    ketuk(K("6a", "bukan") + 2, dur=6, kemana="2", kembali=False)
    ketuk(K("6a", "bukan") + 14, dur=3, kemana="2")
    ekspresi(K_, K("6a", "sengaja") - 2, "khawatir", dur=8, an=0.012)
    pose(K_, f_cut + 4, dur=10, overshoot=0, neck=(0.42, 0.05, 0.12))
    cam_tambah("6a_wajah", f_cut, (-0.95, -1.75, 1.08), (-0.07, -0.3, 0.9), 45, dof=(K_["head"], 3.2))
    # ---------- 7a: POV gema 1a — telunjuk berhenti di atas "Lanjutkan"; potong ke wajah membaca
    a, b, _ = RANGE["7a"]
    pose_duduk(a, shR=(-0.3, 0.1, 0), elR=0.6); ekspresi_seketika(K_, a, "netral")
    P.tampil(Ly, 0, a)
    P.kunci_nilai(Ly["kuat"], [(a, 1.5)]); P.kunci_nilai(Ly["sat"], [(a, 1.0)])
    kunci(hpc, "energy", [(a, 3.0)]); kunci(hpc, "color", [(a, (0.85, 0.9, 1.0))])
    kepala([(a, False)])
    ketuk(a + 12, tekan=False, dur=10)
    cam_pov("7a", lens=52, mundur=0.12)
    f_baca = K("7a", "baca") - 3
    kepala([(f_baca, True)])
    ekspresi(K_, f_baca, "fokus", dur=6, an=0.008)
    for j, yaw in enumerate((-0.22, 0.2, -0.22, 0.2, -0.1)):            # mata menyusuri baris tulisan
        for pv in K_["pv"]:
            pv.rotation_euler = (0.25, 0, yaw); pv.keyframe_insert("rotation_euler", frame=f_baca + 2 + j * 7)
    cam_tambah("7a_wajah", f_baca, (-1.3, -2.35, 1.2), (-0.06, -0.3, 0.9), 50, dof=(K_["head"], 3.2))
    # ---------- 7b: tarik tali lampu (kamar terang), bersandar, lalu menekan "Lanjutkan" — kamera mundur
    a, b, _ = RANGE["7b"]
    kepala([(a, True)])
    pose_duduk(a, shR=(-0.6, 0.15, 0), elR=0.9); ekspresi_seketika(K_, a, "fokus")
    P.tampil(Ly, 0, a)
    scn.frame_set(a); bpy.context.view_layer.update()
    tl = Lm["tali"]; ujung_tali = Lm["root"].matrix_world @ Vector((0.12, 0, 0.99))
    pose(K_, a + 2, dur=10, neck=(-0.12, 0, 1.0))                     # menoleh ke tali lampu (tanpa lihat(): spine dipegang raih)
    for pv in K_["pv"]:
        pv.keyframe_insert("rotation_euler", frame=a + 1); pv.rotation_euler = (-0.1, 0, 0.35); pv.keyframe_insert("rotation_euler", frame=a + 4)
    P.raih(K_, "R", ujung_tali + Vector((0, 0, -0.01)), a + 4, dur=12, ujung=(0, 0, -0.06), spine=(0, 0.28, 0.25))
    P.raih(K_, "R", ujung_tali + Vector((0, 0, -0.07)), f_on - 3, dur=3, ujung=(0, 0, -0.06), overshoot=0)
    kunci(tl, "location", [(1, tuple(tl.location)), (f_on - 3, tuple(tl.location)), (f_on, tuple(tl.location + Vector((0, 0, -0.06)))),
                           (f_on + 6, tuple(tl.location))])
    for pv in K_["pv"]:
        pv.keyframe_insert("rotation_euler", frame=f_on + 6); pv.rotation_euler = (0.2, 0, 0); pv.keyframe_insert("rotation_euler", frame=f_on + 12)
    pose(K_, f_on + 6, dur=16, overshoot=0.05, shR=(-0.3, 0.1, 0), elR=0.6, spine=(-0.12, 0, 0), neck=(0.4, 0, 0))
    ekspresi(K_, f_on + 14, "senyum", dur=10)
    f_t = ketuk(b - 40, dur=8)
    P.tampil(Ly, 1, f_t); P.tampil(Ly, 4, f_t + 8)
    cam("7b", (1.45, -1.85, 1.35), (0.0, -0.15, 0.85), 28, keys_loc=[(1.0, (1.95, -2.3, 1.62))], keys_tgt=[(1.0, (-0.1, -0.1, 0.9))])
    # ---------- akhir: kamar terang, HP memutar film
    a, b, _ = RANGE["akhir"]
    cam("akhir", (1.95, -2.3, 1.62), (-0.1, -0.1, 0.9), 28)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
