"""Set F — peron stasiun Chicago, senja musim dingin Des 1903 (5c). Satuan meter. Klaim 9 (Prinzler hendak pulang naik kereta).

Rel di x 0 sepanjang +Y; peron x 1,1…5,0 (tinggi 0,45) beratap seng di tiang besi; lokomotif uap di y 17 menghadap +Y, tiga gerbong kayu
y −10…14 (jendela kuning menyala). Prinzler bermantel + bowler berjalan dari y −2,6 ke pintu gerbong di y 0,2, mengangkat tiket kecil
ke kondektur (generik, topi pet biru) lalu naik selangkah. Uap putih mengepul dari bawah gerbong & cerobong.
Kamera rendah dari ujung peron, sorot balik langit senja jingga-ungu, 28 mm, diam.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z
import teater as TT

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=1.0)
OBJ = {}
rr = random.Random(76)
ZP = 0.45


def M_(n, c, **k):
    return P.M(n, c, **k)


def uap(nama, pusat, f0, f1, r=0.3, naik=1.6, lebar=0.6, seed=1, tiap=3):
    """Uap putih tembus pandang: gumpal bening naik & melebar, memudar lewat skala."""
    rr_ = random.Random(seed); p0 = Vector(pusat)
    m = mat_alpha(nama + "_m", "#f2f2f4", 0.22, rough=1.0)
    hidup_ = 54
    for k, fa in enumerate(range(f0 - hidup_, f1, tiap)):
        o = P._lumpy(sphere(f"{nama}{k}", r * rr_.uniform(0.8, 1.3), tuple(p0), m, seg=14), kuat=0.25 * r, skala=0.6 * r, seed=k + 30)
        d = Vector((rr_.uniform(-1, 1) * lebar, rr_.uniform(-1, 1) * lebar, 0))
        kunci(o, "location", [(fa, tuple(p0)), (fa + hidup_, tuple(p0 + d + Vector((0, 0, naik))))])
        kunci(o, "scale", [(fa, (0.4,) * 3), (fa + hidup_ * 0.5, (1.4,) * 3), (fa + hidup_, (2.2,) * 3)])
        tampak(o, 1, False); tampak(o, max(fa, f0 - 1), True); tampak(o, fa + hidup_, False)


def gerbong(nama, y0, panjang=7.6):
    root = empty(nama, (0, y0 + panjang / 2, 0))
    kayu = mat_textured("kayu_gerbong", "#5a2a1a", "#4a2214", "wood", 3, rough=0.5)
    G(box(nama + "_badan", (2.6, panjang, 2.3), (0, 0, 1.95), kayu, parent=root, bevel=0.04), 0.01)
    G(box(nama + "_atap", (2.8, panjang + 0.2, 0.3), (0, 0, 3.2), M_("atap_gerbong", "#2a2622", rough=0.6), parent=root, bevel=0.12), 0.01)
    G(box(nama + "_lis", (2.65, panjang, 0.08), (0, 0, 1.15), M_("lis_emas", "#b8923a", metal=0.6, rough=0.4), parent=root, bevel=0), 0.004)
    jd = mat("jendela_gerbong", "#3a2a12", emit="#ffc070", strength=2.2)
    for k in range(int(panjang / 0.9)):
        box(nama + "_jendela", (0.03, 0.55, 0.7), (1.31, -panjang / 2 + 0.6 + k * 0.9, 2.3), jd, parent=root, bevel=0)
    G(box(nama + "_rangka", (2.2, panjang - 0.6, 0.35), (0, 0, 0.62), M_("besi_rangka", "#1a1a1a", rough=0.6), parent=root, bevel=0), 0.006)
    for sy in (-1, 1):
        for d in (-0.6, 0.6):
            Z.roda(nama + "_roda", (1.0, sy * (panjang / 2 - 1.3) + d, 0.45), r=0.4, w=0.12, parent=root)
    return root


def lokomotif(y0):
    root = empty("lokomotif", (0, y0, 0))
    hit = M_("besi_lok", "#1a1a1c", metal=0.5, rough=0.45)
    G(cyl("lok_ketel", 0.85, 5.2, (0, 2.6, 1.9), hit, rot=(math.pi / 2, 0, 0), parent=root, seg=32), 0.01)
    G(box("lok_kabin", (2.6, 2.2, 2.6), (0, -0.6, 2.2), M_("kabin_lok", "#2a1a14", rough=0.5), parent=root, bevel=0.05), 0.01)
    G(cyl("lok_cerobong", 0.28, 1.0, (0, 4.4, 3.1), hit, r2=0.4, parent=root, seg=20), 0.006)
    G(cyl("lok_kubah", 0.32, 0.4, (0, 2.6, 2.9), M_("kuningan_lok", "#c8a03a", metal=0.85, rough=0.3), parent=root, seg=20), 0.004)
    lm = mat("lampu_lok", "#3a2a12", emit="#ffe0a0", strength=8.0)
    G(cyl("lok_lampu", 0.22, 0.3, (0, 5.35, 2.9), lm, rot=(math.pi / 2, 0, 0), parent=root, seg=16), 0.004)
    for k in range(3):
        Z.roda("lok_roda", (1.0, 0.8 + k * 1.3, 0.75), r=0.72, w=0.14, parent=root)
    return root


def bangun_dunia():
    Langit("#ffb070", "#a0608a", "#3a2a4a", 1.6)
    G(box("tanah", (40, 60, 0.1), (0, 5, -0.05), M_("kerikil_rel", "#3a3632", rough=0.95), bevel=0))
    besi = M_("rel_besi", "#5a5650", metal=0.8, rough=0.35)
    for x in (-0.72, 0.72): rod("rel", (x, -30, 0.08), (x, 40, 0.08), 0.04, besi)
    for y in range(-30, 40): box("bantalan", (2.2, 0.22, 0.08), (0, y + 0.5, 0.03), M_("bantalan_kayu", "#3a2a1c", rough=0.9), bevel=0)
    # peron + salju tipis di tepi
    G(box("peron", (3.9, 40, ZP), (3.05, 5, ZP / 2), mat_textured("peron_batu", "#8a8478", "#7a746a", "cloth", 10, rough=0.85), bevel=0.01), 0.008)
    G(box("peron_tepi", (0.25, 40, 0.04), (1.22, 5, ZP + 0.02), M_("tepi_kuning", "#d8c890", rough=0.7), bevel=0), 0.003)
    sj = M_("salju", "#eef2f6", rough=0.9)
    for k in range(18):
        G(P._lumpy(sphere("salju_tepi", rr.uniform(0.15, 0.35), (4.8, -8 + k * 2.2, ZP), sj, scale=(1, 2, 0.35), seg=12), kuat=0.1, skala=0.3, seed=k), 0.004)
    # atap peron
    hit = M_("tiang_peron", "#2a3a32", metal=0.5, rough=0.4)
    for y in range(-8, 26, 4):
        G(rod("tiang_peron", (4.2, y, ZP), (4.2, y, 4.4), 0.07, hit), 0.004)
        G(rod("kuda2", (4.2, y, 4.4), (1.6, y, 4.9), 0.05, hit), 0.003)
        lampu("lampu_peron", "POINT", 320, "#ffc070", (3.0, y, 3.6), ukuran=0.15)
        G(sphere("bohlam_peron", 0.12, (3.0, y, 3.7), mat("bohlam_peron", "#ffe0a0", emit="#ffd080", strength=8.0), seg=12), 0.003)
    G(box("atap_peron", (4.2, 36, 0.08), (3.2, 9, 4.7), M_("seng_atap", "#3a3a38", metal=0.4, rough=0.5), rot=(0, -0.18, 0), bevel=0), 0.006)
    # tiang jam
    G(rod("tiang_jam", (3.6, 6.0, ZP), (3.6, 6.0, 3.0), 0.06, hit), 0.003)
    G(cyl("jam_peron", 0.32, 0.12, (3.6, 6.0, 3.2), mat("muka_jam", "#f2ecd8", emit="#f2ecd8", strength=0.8), rot=(math.pi / 2, 0, 0), seg=24), 0.004)
    # kopor-kopor & penumpang lain (instance siluet)
    for k, (x, y) in enumerate(((3.9, 3.2), (4.3, 4.0), (3.4, 9.0))):
        P.koper(f"kopor{k}", (x, y, ZP), warna=("#5a3a22", "#3a2a1a", "#6a4a2a")[k], rotz=rr.uniform(-0.5, 0.5))
    for k, y in enumerate((5.5, 8.5, 11.0, 14.0)):
        Q = T(f"Penumpang{k}", (3.4 + (k % 2) * 0.7, y, ZP), math.pi + rr.uniform(-0.4, 0.4), baju=("#3a3430", "#2a2a32", "#4a3a2a", "#3a2a2a")[k],
              celana="#24242a", kulit="#e8bc98", rambut="#2a1e16", seed=760 + k)
        TT.topi_bowler(Q, "#1e1a18")
    # kereta
    for k, y0 in enumerate((-10.0, -2.0, 6.0)):
        gerbong(f"gerbong{k}", y0)
    lokomotif(15.0)
    pintu_g = box("pintu_gerbong", (0.04, 0.8, 1.9), (1.32, 0.2, 1.75), mat("pintu_gerbong_terang", "#5a3a1a", emit="#ffc070", strength=1.4), bevel=0)
    G(box("tangga_gerbong", (0.4, 0.8, 0.08), (1.45, 0.2, 0.62), M_("besi_tangga", "#1a1a1a", metal=0.5), bevel=0), 0.003)
    # cahaya senja dari belakang (ujung jauh peron) + isi biru dingin
    sb = lampu("senja", "SUN", 3.2, "#ffa860", (0, 0, 10)); sb.rotation_euler = (math.radians(78), 0, math.radians(180))
    isi = lampu("isi_dingin", "AREA", 3200, "#8a96c0", (4.5, -9, 4), ukuran=8.0); arahkan(isi, (2.5, 0, 1.2))
    box("langit_ujung", (40, 0.1, 18), (0, 45, 6), mat("langit_senja", "#ffb070", emit="#ffa060", strength=1.6), bevel=0)
    # uap
    a, b, _ = RANGE["5c"]
    uap("uap_bawah", (1.0, 3.5, 0.35), a, b + 2, r=0.22, naik=1.4, lebar=0.4, seed=11)
    uap("uap_cerobong", (0, 19.4, 4.0), a, b + 2, r=0.6, naik=5.0, lebar=1.0, seed=12)


def bangun_tokoh():
    a, b, _ = RANGE["5c"]
    Q = TT.prinzler("Prinzler_peron", (2.2, -2.6, ZP), math.pi, T, mantel=True, seed=1905)
    jalan(Q, a, a + 50, (2.2, -2.6, ZP), (2.05, -0.2, ZP), langkah=9, lengan=False)
    P.koper("kopor_prinzler", (0, 0, 0), warna="#4a3020")
    kp = bpy.data.objects["kopor_prinzler"]; kp.scale = (0.55, 0.55, 0.55)
    scn.frame_set(a); bpy.context.view_layer.update(); U.pegang(Q, "L", kp, dz=-0.42)
    tiket = box("tiket", (0.06, 0.002, 0.04), (0, 0, 0), mat("tiket_krem", "#f0e6c8", rough=0.6), bevel=0)
    scn.frame_set(a); bpy.context.view_layer.update(); U.pegang(Q, "R", tiket, dz=-0.03)
    P.raih(Q, "R", (1.65, 0.45, ZP + 0.95), a + 58, dur=10, ujung=(0, 0, -0.04))
    putar(Q, a + 46, math.radians(235), dur=10)
    K_ = T("Kondektur", (1.85, 1.0, ZP), math.radians(-120), baju="#1e2a4a", celana="#1e2a4a", kulit="#d8a882", rambut="#3a2a1e", kumis="#5a4a3a", seed=770)
    cap = M_("topi_kondektur", "#1e2a4a", rough=0.6)
    G(sphere("pet_kondektur", 0.3, (0, 0.02, 0.24), cap, scale=(1.05, 1.08, 0.55), parent=K_["head"], seg=20, cut=lambda v: v.z < 0), 0.004)
    G(box("pet_kondektur_lidah", (0.34, 0.22, 0.03), (0, -0.33, 0.22), M_("lidah_hitam", "#111111", rough=0.4), parent=K_["head"], bevel=0.02), 0.003)
    lihat(K_, a + 50, yaw=-0.3, pitch=-0.15, dur=8)
    for X in (Q, K_): tampak_shot(X["root"], ["5c"])


def bangun_kamera():
    cam("5c", (3.3, -6.2, ZP + 1.25), (1.8, 3.0, ZP + 1.05), 28, goyang=0.001)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
