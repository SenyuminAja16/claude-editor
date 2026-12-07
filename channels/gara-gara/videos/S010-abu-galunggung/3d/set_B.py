"""Set B — terminal Soekarno-Hatta, 6 Sep 2026 (2a, 3a, 8a). Generik bergaya bandara Indonesia modern, tanpa logo pengelola.

2a  "bandara bisa ditutup begitu abu gunung mendekat": papan keberangkatan berganti baris demi baris jadi DIBATALKAN merah;
    penumpang berdiri menatap papan, satu menurunkan ransel, anak duduk di koper. Kamera dorong pelan ke papan dari balik kursi.
3a  "Tapi kenapa abu yang jauh berbahaya?": close-up kaca jendela, abu halus jatuh & menempel; di balik kaca sayap pesawat diam berselimut abu.
8a  "bandara ditutup bukan karena gunungnya dekat": penumpang menatap jendela ke langit kecokelatan; papan DIBATALKAN.
Langit luar cokelat-kuning (abu) vs interior putih hangat → pemisah warna jelas (pemilik 2026-11-22: warna lebih hidup).
Sumbu: kaca depan di y = −6 (apron di y < −6), ruang tunggu y −6 … 12, lantai z 0.
"""
import math, random
import bpy
from umum import *
import umum as U
import pesawat as PS
import pustaka as PK
import luar as LR

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.38, hangat=-0.03, hidup=0.2)
OBJ = {}


def kursi_tunggu(nama, loc, n=5, rotz=0.0, warna="#2f6fb5"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    logam = mat("logam_kursi", "#b8bec6", metal=0.8, rough=0.3)
    jok = mat("jok_" + warna, warna, rough=0.55)
    G(box(nama + "_balok", (n * 0.6 + 0.1, 0.08, 0.06), (0, 0.05, 0.36), logam, parent=root, bevel=0.01), 0.004)
    for sx in (-1, 1):
        rod(nama + f"_kaki{sx}", (sx * n * 0.27, 0.05, 0), (sx * n * 0.27, 0.05, 0.36), 0.03, logam, parent=root)
        box(nama + f"_tapak{sx}", (0.08, 0.5, 0.02), (sx * n * 0.27, 0.05, 0.01), logam, parent=root, bevel=0.005)
    for k in range(n):
        x = (k - (n - 1) / 2) * 0.6
        G(box(nama + f"_dd{k}", (0.52, 0.48, 0.07), (x, 0.0, 0.43), jok, parent=root, bevel=0.03), 0.004)
        G(box(nama + f"_sd{k}", (0.52, 0.07, 0.5), (x, 0.24, 0.72), jok, rot=(-0.12, 0, 0), parent=root, bevel=0.03), 0.004)
        if k < n - 1:
            G(box(nama + f"_lg{k}", (0.05, 0.4, 0.04), (x + 0.3, 0.02, 0.62), logam, parent=root, bevel=0.01), 0.003)
    return root


def bangun():
    global OBJ
    rr = random.Random(26)
    # ---------------- langit & luar: abu Anak Krakatau — cokelat-kuning, matahari pudar
    Langit("#c8a060", "#b08850", "#7a6248", 1.6, tengah_pos=0.35)
    matahari("matahari_pudar", 1.6, "#ffcf8a", (math.radians(50), 0, math.radians(200)), sudut=0.2)
    box("apron", (900, 700, 0.1), (0, -360, -0.05), PK.mat_ubin("beton_apron", "#9a948a", "#8a847a", "#7a746a", ukuran=6.0, rough=0.8), bevel=0)
    for k in range(30):
        box(f"garis_kuning{k}", (0.25, 6, 0.02), (-80 + k * 6, -40, 0.02), mat("garis_apron", "#e8c030", rough=0.6), bevel=0)
    p1 = LR.pesawat("pswt_dekat", (6, -24, 3.1), math.pi * 0.62, s=1.0, nav=False)
    p2 = LR.pesawat("pswt_jauh", (-55, -95, 3.1), math.pi * 0.1, s=1.0, nav=False)
    LR.pesawat("pswt_jauh2", (60, -150, 3.1), math.pi * 0.95, s=1.0, nav=False)
    # garbarata (jembatan ke pesawat) + mobil tangga + menara kontrol jauh
    G(box("garbarata", (3.0, 18, 3.0), (-14, -16, 4.2), mat("garbarata", "#c9ced4", rough=0.4), bevel=0.1), 0.02)
    G(box("menara_b", (5, 5, 40), (120, -320, 20), mat("menara", "#d8dce0", rough=0.5), bevel=0.2), 0.02)
    G(box("menara_k", (12, 12, 6), (120, -320, 42), mat("kaca_menara", "#2a3a4a", rough=0.1), bevel=0.4), 0.02)
    # abu: kabut cokelat di luar + lapisan abu tipis di sayap & apron
    kabut("abu_luar", (600, 400, 120), (0, -220, 50), 0.004, "#b8905c", anis=0.5)
    abu_m = mat("abu_tempel", "#8a8478", rough=0.95)
    for k in range(40):
        box(f"abu_apron{k}", (rr.uniform(4, 14), rr.uniform(2, 6), 0.01), (rr.uniform(-60, 60), rr.uniform(-20, -120), 0.01), abu_m, bevel=0)

    # ---------------- gedung: kaca depan (rangka), lantai ubin, plafon kisi, pilar
    box("lantai", (40, 18, 0.1), (0, 3, -0.05), PK.mat_ubin("ubin_terminal", "#e8e2d6", "#ddd6c8", "#c8c0b0", ukuran=0.8, rough=0.25), bevel=0)
    G(box("plafon", (40, 18, 0.2), (0, 3, 6.0), mat("plafon_t", "#f2efe8", rough=0.7), bevel=0), 0.01)
    for k in range(30):
        box(f"kisi{k}", (40, 0.08, 0.3), (0, -5.5 + k * 0.6, 5.75), mat("kisi_kayu", "#c8a07a", rough=0.6), bevel=0)
    kaca = mat_alpha("kaca_terminal", "#cfe4f0", 0.12, rough=0.02)
    rangka = mat("rangka_kaca", "#5a626c", metal=0.7, rough=0.35)
    box("kaca_depan", (40, 0.04, 6), (0, -6, 3), kaca, bevel=0)
    for k in range(21):
        G(box(f"mullion{k}", (0.12, 0.2, 6), (-20 + k * 2, -6, 3), rangka, bevel=0.01), 0.004)
    for z in (0.15, 2.4, 4.6):
        G(box(f"transom{z}", (40, 0.18, 0.1), (0, -6, z), rangka, bevel=0.01), 0.004)
    tiang = mat_foto("pilar_t", "Concrete034", 1.2, tint="#efe8dc", tint_kuat=0.5, kotor=0.1)
    for x in (-9, 9):
        G(cyl(f"pilar{x}", 0.45, 6, (x, 1.5, 3), tiang, seg=24), 0.01)
    # kios kopi + tanaman + papan iklan polos
    G(box("kios", (3.0, 1.2, 1.1), (-12, 5, 0.55), mat("kios_kayu", "#8a5a3a", rough=0.5), bevel=0.04), 0.008)
    G(box("kios_atas", (3.2, 1.3, 0.1), (-12, 5, 2.4), mat("kios_atap", "#2a2a2e", rough=0.4), bevel=0.02), 0.006)
    bidang("kios_menu", 2.4, 0.6, (-12, 4.35, 2.0), mat("menu_kios", "#1d3557", emit="#ffe8b0", strength=1.2), rot=(0, 0, 0))
    for k, x in enumerate((-16, -6.5, 9.5, 15)):
        PK.tanaman(f"tnm{k}", (x, -4.8, 0), s=1.6)

    # ---------------- papan keberangkatan (menggantung dari plafon, menghadap +Y)
    pp = empty("papan_root", (0.0, -2.0, 3.4))
    G(box("papan_bingkai", (3.4, 0.16, 2.0), (0, 0.05, 0), mat("bingkai_papan", "#22262c", rough=0.4), parent=pp, bevel=0.03), 0.008)
    for sx in (-1.2, 1.2): rod(f"papan_tali{sx}", (sx, 0.05, 1.0), (sx, 0.05, 2.6), 0.015, rangka, parent=pp)
    papan_frames = []
    a2 = RANGE["2a"][0] if "2a" in RANGE else 1
    if "2a" in SET_SHOTS:
        a, b, _ = RANGE["2a"]
        # baris demi baris jadi DIBATALKAN mulai kata "ditutup"
        f0 = K("2a", "ditutup")
        langkah = max(3, (b - f0) // 9)
        papan_frames = [("papan_0.png", 1, f0)] + [(f"papan_{n}.png", f0 + (n - 1) * langkah + 1, f0 + n * langkah) for n in range(1, 8)]
        papan_frames.append(("papan_8.png", f0 + 7 * langkah + 1, 99999))
    else:
        papan_frames = [("papan_8.png", 1, 99999)]
    PK.layar_ganti("papan", 3.2, 1.8, (0, 0.14, 0), papan_frames, parent=pp, rot=(0, 0, math.pi), kuat=2.2)

    # ---------------- kursi tunggu (deret menghadap kaca) + penumpang
    for j, y in enumerate((1.0, 2.6, 4.2, 5.8)):
        for x in (-5.2, 0.0, 5.2):
            kursi_tunggu(f"kt{j}_{x}", (x, y, 0), n=6, rotz=0.0)
    kulit = ["#c99a76", "#a8754f", "#8d5b3c", "#b8865e", "#e0b896"]
    baju = ["#c85a3a", "#3a7a5a", "#e8e0d0", "#2a2a30", "#4a8ab0", "#d8a030", "#8a3a5a", "#5a5a8a"]
    duduk_pos = [(-6.4, 1.0), (-5.2, 2.6), (-3.4, 1.0), (1.5, 1.0), (-0.9, 2.6), (2.1, 4.2), (4.0, 2.6), (6.4, 1.0), (-4.6, 4.2), (5.2, 5.8)]
    org = []
    for k, (x, y) in enumerate(duduk_pos):
        P_ = T(f"Duduk{k}", (x, y - 0.03, 0), 0.0, kulit=kulit[k % 5], baju=baju[k % 8], celana=rr.choice(["#2a2a34", "#4a4a5a", "#3a3020"]),
               gaya_rambut=rr.choice(["short", "side", "bun"]))
        PS.duduk(P_, 1)
        if k in (1, 6): PK.hijab(P_, rr.choice(["#c86f8f", "#3a6a8a", "#8a6a4a"]))
        lihat_seketika(P_, 2, yaw=rr.uniform(-0.3, 0.3), pitch=0.25)
        org.append(P_)
    # berdiri menatap papan (dekat papan, membelakangi kamera 2a)
    berdiri = []
    for k, (x, y, rz) in enumerate(((-1.4, -0.4, 0.05), (0.6, -0.1, -0.08), (1.8, -0.7, 0.1), (-2.6, -1.0, -0.15))):
        P_ = T(f"Berdiri{k}", (x, y, 0), rz, kulit=kulit[(k + 2) % 5], baju=baju[(k + 3) % 8], celana="#2a2a34",
               gaya_rambut=rr.choice(["short", "side", "bun"]), topi=("peci" if k == 2 else None))
        if k == 0: PK.hijab(P_, "#2a5a7a")
        lihat_seketika(P_, 2, pitch=0.35)
        berdiri.append(P_)
        PK.koper(f"koper_b{k}", (x + 0.62, y + 0.15, 0), warna=rr.choice(["#3c6e8f", "#c0392b", "#2a2a2e", "#d8a030"]), rotz=rr.uniform(-0.4, 0.4))
    # anak duduk di koper
    PK.koper("koper_anak", (3.0, 0.2, 0), warna="#d84a7a", rotz=0.3)
    anak = T("Anak", (3.0, 0.02, 0.36), math.pi * 0.9, tinggi=0.66, kulit="#b8865e", baju="#f2c14e", celana="#3a5a8a", gaya_rambut="short")
    PS.duduk(anak, 1)
    # tas & koper berserakan
    for k in range(10):
        PK.koper(f"koper_s{k}", (rr.uniform(-8, 8), rr.uniform(0.2, 6.5), 0), warna=rr.choice(["#3c6e8f", "#c0392b", "#2a2a2e", "#5a8a4a"]), rotz=rr.uniform(0, 6))

    # ---------------- aksi
    if "2a" in SET_SHOTS:
        a, b, _ = RANGE["2a"]
        P_ = berdiri[1]
        f = K("2a", "ditutup")
        ekspresi(P_, f + 6, "kaget"); pose(P_, f + 8, shL=(0.1, 0.4, 0), elL=0.6)        # ransel diturunkan dari bahu
        kaget(berdiri[2], f + 12, pulih=30)
        lihat(berdiri[3], f + 4, yaw=-0.6, dur=10)
        lihat(anak, a + 10, yaw=0.5, pitch=0.3, dur=12)
    for P_ in org[:4]:
        if "8a" in SET_SHOTS: lihat(P_, RANGE["8a"][0] + 6, yaw=0.0, pitch=0.1, dur=12)
    # 8a: satu penumpang berdiri di jendela menatap keluar
    jen = T("DiJendela", (2.0, -5.0, 0), 0.1, kulit="#a8754f", baju="#3a7a5a", celana="#2a2a34", gaya_rambut="short")
    tampak_shot(jen["root"], ["8a"])
    if "8a" in SET_SHOTS:
        a, b, _ = RANGE["8a"]
        lihat(jen, a + 4, yaw=-0.2, pitch=0.25, dur=14)

    # 3a: abu halus jatuh di luar kaca + butir abu menempel di kaca
    if "3a" in SET_SHOTS:
        a, b, _ = RANGE["3a"]
        jatuh = empty("abu_jatuh", (5.2, -6.4, 0))
        mk = mat("abu_jatuh_m", "#7a7266", rough=0.8)
        for k in range(260):
            p0 = (rr.uniform(-1.6, 1.6), rr.uniform(-0.05, -1.4), rr.uniform(0.5, 3.4))
            o = sphere(f"abuj{k}", rr.uniform(0.004, 0.012), p0, mk, seg=6, parent=jatuh); o.visible_shadow = False
            kunci(o, "location", [(a, p0), (b, (p0[0] - 0.25, p0[1], p0[2] - rr.uniform(0.6, 1.1)))], interp="LINEAR")
        for k in range(500):
            o = sphere(f"abu_kaca{k}", rr.uniform(0.002, 0.006), (5.2 + rr.uniform(-0.9, 0.9), -6.03, rr.uniform(0.8, 3.0)), mk, seg=5)
            o.visible_shadow = False
    # cahaya interior: lampu plafon hangat + cahaya kelabu-jingga dari kaca
    for k, x in enumerate(range(-16, 17, 4)):
        for y in (0.0, 4.0, 8.0):
            L_ = lampu(f"plafon{k}{y}", "AREA", 320, "#eef4ff", (x, y, 5.8), ukuran=1.2); arahkan(L_, (x, y, 0))
    L_ = lampu("dari_kaca", "AREA", 900, "#e8d0b0", (0, -7.5, 3), ukuran=30); arahkan(L_, (0, 6, 1))

    # ---------------- kamera
    cam("2a", (1.2, 9.5, 1.55), (0.0, -2.0, 2.9), 32, keys_loc=[(1.0, (0.8, 5.2, 1.85))], dof=(pp, 4.0), goyang=0.0015)
    cam("3a", (5.0, -5.55, 1.7), (5.3, -6.03, 1.6), 55, keys_loc=[(1.0, (4.95, -5.5, 1.68))], keys_tgt=[(1.0, (7.0, -20, 2.6))],
        dof=None, goyang=0.001)
    cam("8a", (3.2, -1.8, 1.7), (1.6, -6.5, 1.9), 40, keys_loc=[(1.0, (2.9, -2.6, 1.68))], dof=(jen["head"], 3.0), goyang=0.0015)
