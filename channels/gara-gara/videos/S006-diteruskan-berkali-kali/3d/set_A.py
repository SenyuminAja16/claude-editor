"""Set A — ruang tamu rumah Indonesia, malam hari ini (1a, 1b, 6a, 6b, 8a, 8b, 8c, akhir). Satuan meter, skala tokoh rig.
Disalin dari set A Short 003 (ruang keluarga + Kamu + HP), dengan lampu berdiri menyala sejak awal (hangat) dan TV menyala pelan.

Kamu duduk di sofa rendah di titik asal, menghadap −Y. HP di tangan kiri, layar menghadap mata. Shot layar (1b, 6a, 8b) memakai
kamera POV di titik mata dengan kepala disembunyikan. Sentuhan layar memakai "jari" (jempol panjang) yang bergerak bebas di bidang
layar (u, v −0,5…0,5) — bisa menjangkau baris chat di atas, tidak terikat poros seperti jempol S003.
Layar HP (layar_multi): 0 grup (pesan berlabel panah dobel) · 1 grup mode pilih (tombol teruskan) · 2 teruskan ke… ·
3 Arisan dipilih · 4 Arisan terkirim + Teman Kantor dipilih.
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}; TKH = {}
MATA = Vector((0.0, -0.3, 1.12))
HP_POS = Vector((-0.12, -0.4, 0.66))
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
TP = json.load(open(tekstur("titik_peta.json")))
GB = TP["gelembung_grup"]                                  # v (0 bawah … 1 atas) gelembung panah dobel di hp_grup.png
V_GB = (GB["atas"] + GB["bawah"]) / 2 - 0.5               # pusat gelembung (koordinat layar −0,5…0,5)
# titik sentuh di layar (u, v): dari tata letak tekstur.py (W 1080 × H 2340)
UV = {
    "label": (-0.12, GB["atas"] - 0.5 - 0.06),
    "gelembung": (-0.05, V_GB),
    "teruskan_btn": ((1080 - 234) / 1080 - 0.5, 0.5 - 164 / 2340),
    "arisan": (-0.05, 0.5 - 420 / 2340),
    "kantor": (-0.05, 0.5 - 596 / 2340),
    "kirim": ((1080 - 115) / 1080 - 0.5, 0.5 - 2215 / 2340),
}


def bangun_dunia():
    L = Langit("#0c111d", "#111a2c", "#0a0f1b", 0.45); OBJ["langit"] = L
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
        sphere("kue", 0.045, (-0.05 + rr.uniform(-0.035, 0.035), -1.1 + rr.uniform(-0.035, 0.035), 0.33 + i * 0.016),
               mat("kue", "#d9a45a", rough=0.8), scale=(1, 1, 0.3), seg=10)
    G(box("remote", (0.05, 0.16, 0.02), (0.1, -0.92, 0.31), mat("remote", "#26282c", rough=0.4), rot=(0, 0, 0.4), bevel=0.008), 0.004)
    # TV datar menyala pelan (siaran malam, warna lembut tanpa gambar terbaca)
    G(box("tv_datar", (1.3, 0.05, 0.76), (0, -2.58, 1.35), mat("bingkai_tv", "#141518", rough=0.3), bevel=0.01), 0.006)
    box("tv_kaca", (1.25, 0.01, 0.71), (0, -2.553, 1.35), mat("tv_nyala", "#2c4a6a", emit="#5a7fa8", strength=1.2), bevel=0)
    tvl = lampu("tv_cahaya", "AREA", 14, "#8fb0e0", (0, -2.45, 1.35), ukuran=1.1); arahkan(tvl, (0, 0, 0.9))
    G(box("bufet", (1.9, 0.4, 0.42), (0, -2.38, 0.21), mat_textured("bufet", "#5e4330", "#4c3524", "wood", 3, rough=0.5), bevel=0.02), 0.008)
    for x in (-0.6, 0.0, 0.6):
        box("pintu_bufet", (0.56, 0.01, 0.34), (x, -2.185, 0.21), mat("pintu_bufet", "#6a4c37", rough=0.5), bevel=0.005)
    P.tanaman("tanaman_bufet", (-0.75, -2.35, 0.42), s=0.45)
    for i, (x, c) in enumerate(((0.55, "#2a62b5"), (0.66, "#e2a04a"), (0.74, "#2f8f6f"))):
        G(box("buku_bufet", (0.06, 0.18, 0.24), (x, -2.36, 0.54), mat(f"buku{i}", c, rough=0.7), bevel=0.005), 0.004)
    OBJ["kipas"], OBJ["baling"] = P.kipas("kipas", (-1.45, -1.35, 0), rotz=2.32)
    root, cahaya, tali, emisi = P.lampu_berdiri("lampu_berdiri", (0.82, 0.12, 0), energi=150.0)
    root.rotation_euler = (0, 0, math.pi)
    P.kunci_nilai(emisi, [(1, 3.2)], konstan=True)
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
    for i, (x, z, w, h) in enumerate(((-0.9, 1.55, 0.5, 0.38), (-0.25, 1.7, 0.34, 0.44), (0.4, 1.55, 0.5, 0.38))):
        G(box("bingkai_foto", (w, 0.03, h), (x, 0.88, z), mat("bingkai_foto", "#3a2c22", rough=0.5), bevel=0.006), 0.005)
        bidang(f"foto{i}", w - 0.06, h - 0.06, (x, 0.864, z), mat(f"foto{i}", ("#8fb4d9", "#d9a46a", "#7fa77a")[i], rough=0.4), rot=(0, 0, math.pi))
    G(cyl("jam", 0.16, 0.03, (1.4, 0.88, 1.9), mat("jam", "#f4f1ea", rough=0.4), rot=(math.pi / 2, 0, 0), bevel=0.01), 0.006)
    G(box("pintu", (0.05, 0.9, 2.05), (2.56, -1.0, 1.025), mat_textured("pintu", "#8a6446", "#76543a", "wood", 3, rough=0.5), bevel=0.01), 0.006)
    box("celah_pintu", (0.02, 0.86, 0.02), (2.55, -1.0, 0.01), mat("celah", "#ffd08a", emit="#ffc070", strength=8), bevel=0)
    G(box("saklar", (0.02, 0.08, 0.12), (2.54, -0.42, 1.25), mat("saklar", "#f2f2ee", rough=0.4), bevel=0.005), 0.004)
    cyl("lampu_plafon", 0.22, 0.06, (0, -0.9, 2.74), mat("lampu_plafon_mati", "#f4f1ea", rough=0.3), bevel=0.02)
    # cahaya malam: lampu berdiri hangat (menyala), bulan dari jendela, isi lembut
    bl = lampu("bulan", "AREA", 40, "#8fb0ff", (-3.2, -1.55, 1.7), ukuran=1.2); arahkan(bl, (0.2, -0.6, 0.4))
    lr = lampu("lorong", "AREA", 18, "#ffc98a", (2.4, -1.0, 0.25), ukuran=0.8); arahkan(lr, (1.2, -1.0, 0.0))
    isi = lampu("isi_hangat", "AREA", 180, "#ffe2b8", (0.3, -1.0, 2.6), ukuran=3.0); arahkan(isi, (0, -0.6, 0.4))


def bangun_tokoh():
    TKH["kamu"] = K_ = T("Kamu", (0, 0, 0), 0.0, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    seketika(K_, F0, **DUDUK, shL=(-1.0, 0.1, 0), elL=1.0, shR=(-0.3, 0.1, 0), elR=0.6)
    H = P.hp("hp", loc=tuple(HP_POS)); OBJ["hp"] = H
    scn.frame_set(1); bpy.context.view_layer.update()
    P.hadapkan(H["root"], MATA)
    bpy.context.view_layer.update()
    n = (MATA - HP_POS).normalized(); atas = H["root"].matrix_world.to_3x3() @ Vector((0, 0, 1))
    OBJ["normal"] = n
    P.raih(K_, "L", HP_POS - n * 0.06 - atas * 0.125, F0, dur=1, ujung=(0, 0, -0.05), overshoot=0)
    P.tempel_tangan(K_, "L", H["root"], F0 + 3)
    OBJ["pegang_L"] = (K_["_state"]["shL"], K_["_state"]["elL"])
    gambar = ["hp_grup.png", "hp_grup_pilih.png", "hp_teruskan_0.png", "hp_teruskan_1.png", "hp_teruskan_2.png"]
    Ly = P.layar_multi("hp_layar", H["w"], H["h"], (0, 0, 0), gambar, parent=H["layar"], kuat=1.15); OBJ["layar"] = Ly; Ly["sat"].default_value = 1.15   # < ambang bloom 1,2: layar tidak pudar
    cl = lampu("hp_cahaya", "POINT", 3.0, "#dfe8ff", (0, -0.14, 0), ukuran=0.06, parent=H["root"]); OBJ["hp_cahaya"] = cl
    cl.data.specular_factor = 0.0
    # jari: jempol panjang di dalam ruang layar (empty 'jari' di layar: x = u·w, z = v·h, −y = angkat). Arah: dari kanan bawah.
    sk = mat("kulit_#8d5b3c", "#8d5b3c")
    jr = empty("jari", (0, -0.06, -0.2), H["layar"]); OBJ["jari"] = jr; jr.scale = (0.8,) * 3
    jr.rotation_euler = (0, 0.75, -0.35)                               # sumbu jari (+x lokal) ke kanan bawah layar, naik ke arah mata
    G(sphere("jari_ujung", 0.0165, (0, 0, 0), sk, parent=jr, seg=14), 0.005)
    sphere("jari_kuku", 0.011, (0.004, -0.012, 0), mat("kuku", "#c79a80", rough=0.3), scale=(1, 0.35, 0.8), parent=jr, seg=10)
    G(cyl("jari_ruas", 0.017, 0.09, (0.045, 0, 0), sk, rot=(0, math.pi / 2, 0), parent=jr, bevel=0), 0.005)
    G(sphere("jari_pangkal", 0.026, (0.095, 0, 0), sk, parent=jr, seg=14), 0.005)
    G(cyl("jari_tangan", 0.04, 0.16, (0.17, 0.0, 0), sk, rot=(0, math.pi / 2, 0), parent=jr, bevel=0), 0.006)
    jari([(1, "istirahat")])


def _uv_lokal(u, v, angkat):
    H = OBJ["hp"]
    return Vector((u * H["w"], -angkat, v * H["h"]))


def jari(keys):
    """keys = [(frame, titik)] — titik = nama di UV, (u, v, angkat), atau 'istirahat' (di luar layar kanan bawah)."""
    jr = OBJ["jari"]
    for f, t in keys:
        if t == "istirahat": loc = _uv_lokal(0.75, -0.75, 0.03)
        elif isinstance(t, str): u, v = UV[t]; loc = _uv_lokal(u, v, 0.022)
        else: loc = _uv_lokal(*t)
        jr.location = loc; jr.keyframe_insert("location", frame=f)


def ketuk(f, titik, datang=8, tahan=0):
    """Jari melayang di atas `titik` di f, menyentuh layar di f+3, naik di f+6+tahan. Kembalikan frame sentuh."""
    u, v = UV[titik] if isinstance(titik, str) else titik
    jari([(f, (u, v, 0.022)), (f + 3, (u, v, 0.006)), (f + 6 + tahan, (u, v, 0.022))])
    return f + 3


def titik_layar(u=0.0, v=0.0, angkat=0.0):
    H = OBJ["hp"]; bpy.context.view_layer.update()
    return H["layar"].matrix_world @ Vector((u * H["w"], -angkat, v * H["h"]))


def kepala(on_off):
    K_ = TKH["kamu"]
    obs = [K_["hidle"]] + list(K_["hidle"].children_recursive)
    for f, on in on_off:
        for o in obs:
            o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
    for o in obs: U._konstan(o, "hide_render")


def tangan_jari(on_off):
    """Jari hanya terlihat di shot POV (di shot lebar, tangan kanan tokoh sendiri yang tampak)."""
    jr = OBJ["jari"]
    for f, on in on_off:
        for o in [jr] + list(jr.children_recursive):
            o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
    for o in [jr] + list(jr.children_recursive): U._konstan(o, "hide_render")


def pose_duduk(f, **ubah):
    K_ = TKH["kamu"]; shL, elL = OBJ["pegang_L"]
    seketika(K_, f, **{**DUDUK, "shL": shL, "elL": elL, "spine": (0, 0, 0), "neck": (0.45, 0, 0), **ubah})


def cam_pov(shot, lens=50, mundur=0.0, u=0.0, v=0.02):
    ctr = titik_layar(u, v)
    loc = ctr + (MATA - titik_layar(0, 0.02)) * (1.0 + mundur)
    return cam(shot, tuple(loc), tuple(ctr), lens, dof=(OBJ["hp"]["root"], 2.8), goyang=0.0025)


def bangun_shot():
    K_ = TKH["kamu"]; Ly = OBJ["layar"]; hp_root = OBJ["hp"]["root"]
    bal = OBJ["baling"]
    kunci(bal, "rotation_euler", [(F0, (0, 0, 0)), (F1, (0, (F1 - F0) / 38.4 * 2 * math.pi, 0))], interp="LINEAR")
    POV = ("1b", "6a", "8b", "akhir")
    kepala([(1, True)] + [(RANGE[n][0], n not in POV) for n in SET_SHOTS])
    tangan_jari([(1, False)] + [(RANGE[n][0], n in POV) for n in SET_SHOTS])
    # ---------- 1a: Kamu bersandar, HP bergetar (notifikasi), dibaca; alis mengernyit pada "Diteruskan"
    a, b, _ = RANGE["1a"]
    pose_duduk(a, spine=(-0.08, 0, 0), neck=(0.3, 0, 0)); ekspresi_seketika(K_, a, "netral")
    P.tampil(Ly, 0, 1)
    scn.frame_set(a); bpy.context.view_layer.update()
    pose(K_, a + 10, dur=12, overshoot=0.04, spine=(0.02, 0, 0), neck=(0.5, 0, 0))   # condong sedikit, menunduk ke layar
    ekspresi(K_, K("1a", "diteruskan") - 4, "fokus", dur=8, an=-0.012)
    cam("1a", (0.95, -1.85, 1.02), (-0.06, -0.3, 0.86), 40, keys_loc=[(1.0, (0.82, -1.62, 1.0))], dof=(K_["head"], 3.2))
    # ---------- 1b: POV — pesan berlabel panah dobel; jari berhenti di atasnya
    a, b, _ = RANGE["1b"]
    pose_duduk(a)
    jari([(a, "istirahat")])
    cam_pov("1b", lens=70, mundur=-0.1, u=0.0, v=V_GB + 0.03)
    # ---------- 6a: POV — teruskan ke… : pilih Arisan, kirim; pilih Teman Kantor, kirim (satu per satu)
    a, b, _ = RANGE["6a"]
    pose_duduk(a)
    P.tampil(Ly, 2, a)
    jari([(a, "istirahat")])
    f1 = ketuk(a + 12, "arisan"); P.tampil(Ly, 3, f1)
    f2 = ketuk(a + 30, "kirim")
    f3 = ketuk(a + 52, "kantor"); P.tampil(Ly, 4, f3)
    ketuk(a + 72, "kirim")
    jari([(b, (0.55, -0.45, 0.04))])
    cam_pov("6a", lens=58, mundur=-0.04, v=0.04)
    # ---------- 6b: wajah dari depan — alis naik, angguk kecil ("oh, pantas")
    a, b, _ = RANGE["6b"]
    pose_duduk(a, neck=(0.35, 0, 0)); ekspresi_seketika(K_, a, "fokus")
    P.tampil(Ly, 0, a)
    ekspresi(K_, a + 6, "terpana", dur=8, an=0.02)
    pose(K_, a + 10, dur=8, overshoot=0, neck=(0.12, 0, 0.0))            # mengangkat kepala
    pose(K_, a + 22, dur=6, overshoot=0, neck=(0.3, 0, 0.0)); pose(K_, a + 30, dur=6, overshoot=0, neck=(0.12, 0, 0.0))   # angguk
    ekspresi(K_, a + 34, "senyum", dur=10)
    cam("6b", (0.32, -1.55, 1.08), (-0.02, -0.15, 1.05), 45, keys_loc=[(1.0, (0.3, -1.45, 1.08))], dof=(K_["head"], 3.2))
    # ---------- 8a: kembali menatap HP, serius
    a, b, _ = RANGE["8a"]
    pose_duduk(a); ekspresi_seketika(K_, a, "fokus")
    P.tampil(Ly, 0, a)
    ekspresi(K_, K("8a", "penting") - 4, "khawatir", dur=10, an=0.01)
    cam("8a", (0.95, -1.85, 1.02), (-0.06, -0.3, 0.86), 40, keys_loc=[(1.0, (0.78, -1.55, 0.98))], dof=(K_["head"], 3.2))
    # ---------- 8b: POV — tekan lama gelembung → mode pilih; jari melayang ke tombol teruskan, ragu, mundur
    a, b, _ = RANGE["8b"]
    pose_duduk(a)
    P.tampil(Ly, 0, a)
    jari([(a, "istirahat")])
    f_tekan = ketuk(a + 14, "gelembung", tahan=14); P.tampil(Ly, 1, f_tekan + 12)
    tb = UV["teruskan_btn"]
    jari([(a + 50, (tb[0] - 0.02, tb[1] - 0.04, 0.03)), (a + 62, (tb[0], tb[1], 0.016)), (a + 92, (tb[0] + 0.01, tb[1] - 0.01, 0.018)),
          (a + 112, (tb[0] + 0.05, tb[1] - 0.12, 0.04)), (b, (0.6, -0.5, 0.05))])
    cam_pov("8b", lens=55, mundur=-0.02, v=0.1)
    # ---------- 8c: batal meneruskan — keluar dari mode pilih, bersandar & mengangkat kepala, senyum tipis
    a, b, _ = RANGE["8c"]
    pose_duduk(a, shR=(-0.3, 0.1, 0), elR=0.6); ekspresi_seketika(K_, a, "khawatir")
    P.tampil(Ly, 1, a)
    P.tampil(Ly, 0, a + 16)                                              # keluar dari mode pilih (jempol tak terlihat dari sudut ini)
    pose(K_, a + 20, dur=14, overshoot=0, shR=(-0.3, 0.1, 0), elR=0.6, spine=(-0.1, 0, 0), neck=(0.15, 0, 0))
    ekspresi(K_, a + 26, "senyum", dur=12)
    cam("8c", (1.0, -1.75, 1.0), (-0.06, -0.3, 0.86), 38, keys_loc=[(1.0, (0.92, -1.6, 0.98))], dof=(K_["head"], 3.0))
    # ---------- akhir: tahan — POV layar, pesan berpanah dobel (teks akhir ditempel di komposisi)
    a, b, _ = RANGE["akhir"]
    pose_duduk(a, shR=(-0.3, 0.1, 0), elR=0.6)
    P.tampil(Ly, 0, a)
    jari([(a, "istirahat")])
    cam_pov("akhir", lens=60, mundur=0.0, u=0.0, v=V_GB + 0.05)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
