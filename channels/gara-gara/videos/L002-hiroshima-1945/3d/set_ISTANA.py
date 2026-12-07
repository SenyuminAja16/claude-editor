"""Set ISTANA — Tokyo, 6–7 Agustus 1945 (babak 3) dan rapat istana & malam kudeta (babak 4, 21a–21i: istana_b4.py).
18m malam: kantor Kementerian Angkatan Darat — operator telegraf mengetuk, pita/kertas pesan, perwira bingung membaca, lampu meja.
18n pagi berikutnya: perwira duduk membaca laporan, map jatuh ke meja (dekat).
Ruang 8×6: dinding belakang +Y (jendela), meja telegraf di kiri (−1.9, 1.3), meja perwira di (0.7, 1.5).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=0.95, vinyet=0.42, hangat=0.06, hidup=0.22)
MH = 0.78


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def telegraf(nama, loc):
    """Kunci telegraf: alas kayu, tuas kuningan berkenop hitam (berporos), dan sounder kecil."""
    root = empty(nama, loc)
    G(box(nama + "_alas", (0.12, 0.22, 0.02), (0, 0, 0.01), mat_textured("kayu_telegraf", "#4a2e1a", "#2e1a0e", "wood", 6), parent=root, bevel=0.004), 0.001)
    kun = mat("kuningan", "#b08a44", metal=0.85, rough=0.3)
    pv = empty(nama + "_poros", (0, 0.05, 0.04), root)
    box(nama + "_tuas", (0.018, 0.16, 0.008), (0, -0.07, 0), kun, parent=pv, bevel=0.002)
    cyl(nama + "_kenop", 0.017, 0.012, (0, -0.15, 0.008), mat("bakelit", "#121212", rough=0.2, metal=0.1), parent=pv, seg=16)
    cyl(nama + "_tiang", 0.008, 0.03, (0, 0.05, 0.025), kun, parent=root, seg=8)
    G(box(nama + "_sounder", (0.08, 0.06, 0.05), (0.13, 0.05, 0.025), kun, parent=root, bevel=0.005), 0.001)
    return root, pv


def perwira(nama, loc, rz, **k):
    """Perwira AD Jepang di kantor: seragam zaitun, tanpa senapan & ransel tetap kecil."""
    return Z.tentara(nama, loc, rz, negara="jp", senjata=False, **k)


def bangun():
    rr = random.Random(18)
    L = Langit("#2a2c34", "#1c1e26", "#121418", 0.2)
    L.atur({**{n: ("#d8dce4", "#a8c0dc", "#5a7eb0", 0.6) for n in _ada("18n")},
            **{n: ("#f0b890", "#c8a0a0", "#5a6a90", 0.8) for n in _ada("21i")}})
    R4.ruang("kantor_ad", 8.0, 6.0, 3.2, dinding="#cfc6b0", panel="#3a2a1c")
    jm = R4.jendela("jendela_malam", (0.9, 2.9, 1.8), 1.3, 1.8, gambar="taman_malam.png", terang=0.6, tirai="#4a4a3a", cahaya=0)
    jp = R4.jendela("jendela_pagi", (0.9, 2.9, 1.8), 1.3, 1.8, gambar="taman_jendela.png", terang=2.2, tirai="#4a4a3a", cahaya=500)
    tampak_shot(jm, ["18m"]); tampak_shot(jp, ["18n"])
    R4.bendera_tiang("bendera_ad", (2.9, 2.5, 0), gambar="bendera_jp.png", rz=-0.4)
    R4.jam_dinding("jam_ad", (-1.1, 2.8, 2.0))
    lemari = mat_textured("kayu_lemari_ad", "#4a3020", "#2e1c10", "wood", 3, rough=0.5)
    for k in range(3):                                                   # lemari arsip berlaci di dinding kiri
        G(box(f"lemari_arsip{k}", (0.5, 0.6, 1.4), (-3.7, -1.2 + k * 0.62, 0.7), lemari, bevel=0.01), 0.003)
        for q in range(4):
            box(f"laci_arsip{k}{q}", (0.02, 0.5, 0.28), (-3.44, -1.2 + k * 0.62, 0.22 + q * 0.33), lemari, bevel=0.005)
    peta = Z.kertas_gambar("peta_dinding_ad", 1.6, 1.1, (-2.2, 2.88, 1.85), "peta_pasifik.png")
    # ---- meja telegraf + operator
    G(box("meja_telegraf", (1.4, 0.7, 0.05), (-1.9, 1.3, 0.74), lemari, bevel=0.01), 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"kaki_meja_tg{sx}{sy}", 0.025, 0.72, (-1.9 + sx * 0.62, 1.3 + sy * 0.28, 0.36), lemari, seg=8)
    tg, tuas = telegraf("telegraf", (-1.75, 1.15, 0.765))
    for k in range(5):                                                   # kertas pesan berserak
        o = Z.kertas_gambar(f"pesan_tg{k}", 0.15, 0.2, (-2.3 + k * 0.1 + rr.uniform(-0.03, 0.03), 1.35 + rr.uniform(-0.1, 0.1), 0.768 + k * 0.0005),
                            "telegram.png", rot=(-math.pi / 2, 0, rr.uniform(-0.4, 0.4)))
    R4.lampu_meja("lampu_tg", (-2.45, 1.5, 0.765), energi=25)
    R4.kursi("kursi_op", (-1.75, 0.55, 0), rz=math.pi, kulit="#3a2a1e", tinggi_sandar=0.8)
    OP = T("Operator", (-1.75, 0.62, 0.3), math.pi, kulit="#d0a880", baju="#5a5a3a", celana="#4a4a32", rambut="#141210")
    pose(OP, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
         spine=(0.2, 0, 0), shR=(-1.1, 0.1, 0), elR=1.0, shL=(-0.9, -0.2, 0), elL=1.3)
    tampak_shot(OP["root"], ["18m"])
    if "18m" in SET_SHOTS:
        a, b = RANGE["18m"][0], RANGE["18m"][1]
        f = a
        while f < b:                                                     # ketukan morse: pendek/panjang acak
            d = rr.choice((2, 2, 5))
            kunci(tuas, "rotation_euler", [(f, (0, 0, 0)), (f + 1, (-0.12, 0, 0)), (f + 1 + d, (-0.12, 0, 0)), (f + 2 + d, (0, 0, 0))], "CONSTANT")
            f += 3 + d + rr.choice((1, 2, 5))
    # ---- meja perwira + dua perwira membaca pesan (18m)
    R4.meja_besar("meja_perwira", (0.7, 1.5, 0), w=1.9, d=0.95, kulit="#2e3a2a")
    R4.lampu_meja("lampu_perwira", (1.35, 1.75, MH), energi=30)
    R4.telepon("telepon_ad", (0.05, 1.7, MH), rz=0.3)
    R4.berkas("berkas_ad", (-0.05, 1.35, MH), n=5, tali=True, gambar="dokumen1.png")
    R4.kursi("kursi_perwira", (0.7, 2.63, 0), rz=0.0, kulit="#3a2a1e", tinggi_sandar=1.0)
    if "18m" in SET_SHOTS:
        a, b = RANGE["18m"][0], RANGE["18m"][1]
        P1 = T("PerwiraA", (0.3, 0.6, 0), -0.35, kulit="#d0a880", baju="#5a5a3a", celana="#4a4a32", rambut="#141210")
        P2 = T("PerwiraB", (1.25, 0.5, 0), 0.9, kulit="#d0a880", baju="#5a5a3a", celana="#4a4a32", rambut="#2a2420")
        kp = Z.kertas_gambar("pesan_dibaca", 0.18, 0.24, (0, 0, 0), "telegram.png")
        pose(P1, 1, dur=1, overshoot=0, tahan=False, shR=(-1.2, 0.15, 0), elR=1.1, shL=(-1.2, -0.15, 0), elL=1.1, spine=(0.1, 0, 0))
        scn.frame_set(1); bpy.context.view_layer.update(); pegang(P1, "R", kp, dz=0.05)
        lihat(P1, a + 2, yaw=0.0, pitch=0.35, dur=4)
        lihat(P1, a + int((b - a) * 0.55), yaw=-0.5, pitch=0.0, dur=10)           # menoleh ke rekan: bingung
        pose(P2, a + 10, dur=12, spine=(0.2, 0, 0.2), shL=(-0.6, -0.2, 0), elL=1.4)
        lihat(P2, a + 10, yaw=0.3, pitch=0.3, dur=8)
        lihat(P2, a + int((b - a) * 0.6), yaw=-0.2, pitch=0.0, dur=10)
        for o in (P1["root"], P2["root"]): tampak_shot(o, ["18m"])
    # ---- 18n: perwira duduk membaca laporan, map jatuh ke meja
    if "18n" in SET_SHOTS:
        a, b = RANGE["18n"][0], RANGE["18n"][1]
        P3 = T("PerwiraC", (0.7, 2.38, 0.3), 0.0, kulit="#d0a880", baju="#5a5a3a", celana="#4a4a32", rambut="#141210", kumis="#1a1410")
        pose(P3, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
             spine=(0.1, 0, 0), shR=(-1.45, 0.25, 0), elR=0.45, shL=(-1.45, -0.25, 0), elL=0.45)
        mp = empty("map_laporan", (0, 0, 0))
        G(box("map_laporan_sampul", (0.24, 0.32, 0.012), (0, 0, 0), mat("manila", "#d8c08a", rough=0.8), parent=mp, bevel=0.002), 0.001)
        Z.kertas_gambar("map_laporan_isi", 0.21, 0.28, (0, 0, 0.007), "dokumen2.png", rot=(-math.pi / 2, 0, 0), parent=mp)
        fj = a + int((b - a) * 0.55)
        # dipegang terbuka di depan dada → lepas, jatuh rata ke meja
        kunci(mp, "location", [(a, (0.7, 1.62, 1.0)), (fj, (0.7, 1.62, 0.99)), (fj + 7, (0.72, 1.55, MH + 0.012))])
        kunci(mp, "rotation_euler", [(a, (1.1, 0, 0)), (fj, (1.05, 0, 0)), (fj + 7, (0.0, 0, 0.12))])
        kunci(mp, "location", [(fj + 8, (0.72, 1.55, MH + 0.012))], "CONSTANT")
        pose(P3, fj - 2, dur=8, shR=(-1.3, 0.55, 0), elR=1.0, shL=(-1.3, -0.55, 0), elL=1.0, spine=(-0.05, 0, 0))
        lihat(P3, a + 2, yaw=0.0, pitch=0.3, dur=4)
        lihat(P3, fj + 4, yaw=0.0, pitch=0.05, dur=14)                          # menatap kosong ke depan
        for o in (P3["root"], mp): tampak_shot(o, ["18n"])
    # ---- cahaya
    isi = lampu("isi_kantor", "AREA", 0, "#ffe2b8", (0, -1.2, 3.0), ukuran=3.0); arahkan(isi, (0, 1.4, 0.8))
    per_shot(isi.data, "energy", {"18m": 160.0, "18n": 160.0}, 60.0)
    # ---- kamera
    fk = empty("fokus_perwira", (0.4, 0.7, 1.55))
    cam("18m", (1.4, -2.4, 1.6), (-0.4, 1.0, 1.2), 32, keys_loc=[(1.0, (1.1, -1.7, 1.55))], dof=(fk, 2.8), goyang=0.0015)
    cam("18n", (1.25, -0.35, 1.35), (0.7, 1.8, 1.05), 45, goyang=0.001)
    import istana_b4
    istana_b4.bangun4()
