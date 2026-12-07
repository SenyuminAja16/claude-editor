"""Set PERS — ruang pers Tokyo, akhir Juli 1945.
12d PM tua berkumis putih (Suzuki, kartun generik) di balik meja bermikrofon, wartawan dengan kamera berlampu kilat; LD kamera wartawan buram.
12e close: kuas menulis dua kanji mokusatsu (黙殺) di kertas washi (varian gambar 0/1/2 bergantian).
Ruang 9×7: dinding belakang +Y (tirai, jendela), meja pidato di (0, 1.6), wartawan di y −0.5…−2.5 menghadap +Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
from set_KONGRES import _mik
from set_PETA import tangan

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.9, vinyet=0.42, hangat=0.05, hidup=0.22)
MH = 0.78
KX, KY = 20.0, 0.0      # meja kaligrafi 12e


def kamera_pers(nama, parent=None, loc=(0, 0, 0)):
    """Kamera pers 1940-an: badan kotak hitam, lensa di depan (−Y), reflektor lampu kilat bundar di samping."""
    root = empty(nama, loc, parent)
    hitam = mat("kamera_hitam", "#161616", rough=0.35, metal=0.2); krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15)
    G(box(nama + "_badan", (0.16, 0.12, 0.14), (0, 0, 0), hitam, parent=root, bevel=0.01), 0.001)
    G(cyl(nama + "_lensa", 0.035, 0.08, (0, -0.09, 0), hitam, rot=(math.pi / 2, 0, 0), parent=root, seg=16), 0.001)
    G(cyl(nama + "_reflektor", 0.09, 0.06, (0.13, -0.04, 0.06), krom, r2=0.02, rot=(math.pi / 2, 0, 0), parent=root, seg=20), 0.001)
    bohlam = sphere(nama + "_bohlam", 0.018, (0.13, -0.06, 0.06), mat("bohlam_kilat_mati", "#e8e8e8", rough=0.2), parent=root, seg=10)
    return root, bohlam


def bangun():
    rr = random.Random(12)
    Langit("#cfd2d8", "#b8bcc4", "#9aa0aa", 0.4)
    R4.ruang("pers", 9.0, 7.0, 3.3, dinding="#d8d0bc", panel="#3a2a1c")
    R4.jendela("jendela_pers", (2.6, 3.4, 1.9), 1.3, 1.9, cahaya=300, tirai="#5a5a4a")
    G(box("tirai_latar", (3.4, 0.08, 2.9), (-0.4, 3.35, 1.45), mat_textured("tirai_ungu", "#4a2e3a", "#2e1a24", "cloth", 8, rough=0.85), bevel=0.01), 0.003)
    R4.bendera_tiang("bendera_jp", (-1.9, 2.9, 0), gambar="bendera_jp.png", rz=0.3)
    isi = lampu("isi_pers", "AREA", 420, "#fff2e0", (0, -1.0, 3.2), ukuran=3.0); arahkan(isi, (0, 1.6, 1.0))
    # meja pidato + mikrofon + gelas
    kayu = mat_textured("kayu_pers", "#5a3a22", "#3a2414", "wood", 3, rough=0.4)
    G(box("meja_pers", (2.2, 0.8, MH), (0, 1.6, MH / 2), kayu, bevel=0.02), 0.004)
    G(box("meja_pers_kain", (2.24, 0.02, 0.5), (0, 1.19, MH - 0.27), mat_textured("kain_meja_pers", "#e8e4d8", "#c8c4b8", "cloth", 10, rough=0.85), bevel=0.005), 0.002)
    for k, x in enumerate((-0.35, -0.12, 0.12, 0.36)):
        _mik(f"mik_pers{k}", (x, 1.35, MH), jenis=k % 2)
    G(cyl("gelas_pers", 0.035, 0.11, (0.7, 1.5, MH + 0.055), mat("kaca_gelas", "#dde8ea", rough=0.03), seg=16), 0.001)
    R4.berkas("berkas_pers", (-0.7, 1.55, MH), n=3, tali=False)
    # Suzuki: tua, kumis putih, jas hitam formal; duduk di balik meja
    SZ = T("Suzuki", (0, 2.2, 0.3), 0.0, kulit="#d8b494", baju="#1e1e22", celana="#1a1a1e", sepatu="#141010", rambut="#d8d6d0",
           gaya_rambut="side", kumis="#f0eee8")
    box("Suzuki_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=SZ["spine"], bevel=0.01)
    pose(SZ, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
         spine=(0.15, 0, 0), shR=(-0.9, 0.15, 0), elR=1.3, shL=(-0.9, -0.15, 0), elL=1.3)
    R4.kursi("kursi_suzuki", (0, 2.4, 0), rz=0.0, kulit="#3a2a1e", tinggi_sandar=1.0)
    a12d, b12d, _ = RANGE["12d"]
    lihat(SZ, a12d + 1, yaw=0.0, pitch=0.05, dur=4)
    lihat(SZ, a12d + int((b12d - a12d) * 0.55), yaw=0.15, pitch=0.0, dur=14)
    # pejabat berdiri di samping
    for k, x in enumerate((-1.5, 1.4)):
        P = T(f"Pejabat{k}", (x, 2.5, 0), 0.25 * (1 if x < 0 else -1), kulit="#d0a880", baju="#2a2a2e", celana="#222226", rambut="#1a1410")
    # wartawan + kamera berlampu kilat (kilatan bergiliran)
    kilat = []
    for k in range(8):
        r_, c_ = divmod(k, 4)
        x = (-2.0, -1.05, 1.05, 2.0)[c_] + rr.uniform(-0.15, 0.15); y = -0.2 - r_ * 1.1 + (0.3 if c_ in (1, 2) else 0)
        P = T(f"Wartawan{k}", (x, y, 0), math.pi + rr.uniform(-0.2, 0.2), kulit="#d0a880",
              baju=rr.choice(("#e8e4d8", "#5a5a4a", "#3a3a3e", "#7a6a52")), celana=rr.choice(("#3a3a3e", "#5a5246", "#2a2a2e")), rambut="#1a1410",
              topi="straw" if rr.random() < 0.25 else None)
        if k % 2 == 0:
            kp, bh = kamera_pers(f"kamera_w{k}")
            pose(P, 1, dur=1, overshoot=0, tahan=False, shR=(-1.5, 0.1, 0), elR=0.9, shL=(-1.5, -0.1, 0), elL=0.9)
            scn.frame_set(1); bpy.context.view_layer.update(); pegang(P, "R", kp, dz=0.05, dy=-0.05)
            kp.rotation_euler = (0, 0, math.pi)
            kilat.append((P, bh))
        else:
            buku = box(f"buku_w{k}", (0.1, 0.02, 0.15), (0, 0, 0), mat("buku_catatan", "#d8d0b8"), bevel=0.003)
            pose(P, 1, dur=1, overshoot=0, tahan=False, shR=(-0.9, 0.1, 0), elR=1.4, shL=(-0.9, -0.1, 0), elL=1.4)
            scn.frame_set(1); bpy.context.view_layer.update(); pegang(P, "L", buku, dz=0.04)
    terang = mat("bohlam_kilat_nyala", "#000000", emit="#ffffff", strength=60)
    for i, (P, bh) in enumerate(kilat):
        L_ = lampu(f"kilat_L{i}", "POINT", 0, "#f4f6ff", tuple(bh.matrix_world.translation), ukuran=0.05)
        for f in range(a12d + 8 + i * 23, b12d, 47):
            kunci(L_.data, "energy", [(f - 1, 0), (f, 2500), (f + 2, 600), (f + 4, 0)], interp="LINEAR")
    # LD: kamera wartawan buram di depan lensa kita (12d)
    ld, _ = kamera_pers("kamera_ld", loc=(1.0, -2.35, 1.5)); ld.rotation_euler = (0.1, 0, math.pi + 0.3)
    # ================================================================ 12e meja kaligrafi
    G(box("meja_kaligrafi", (1.2, 0.7, 0.35), (KX, KY, 0.175), mat_textured("kayu_kaligrafi", "#5a3a22", "#3a2414", "wood", 3, rough=0.4), bevel=0.01), 0.002)
    box("alas_kaligrafi", (0.6, 0.42, 0.006), (KX, KY, 0.353), mat("alas_hitam", "#161616", rough=0.8), bevel=0)
    V = {}
    for n in range(3):
        V[n] = Z.kertas_gambar(f"washi{n}", 0.5, 0.32, (KX, KY, 0.358 + n * 0.0002), f"mokusatsu_{n}.png", rot=(-math.pi / 2, 0, 0))
    a12e, b12e, _ = RANGE["12e"]
    f1, f2 = a12e + int((b12e - a12e) * 0.3), a12e + int((b12e - a12e) * 0.65)
    for o in V.values(): tampak(o, 1, False)
    for f, n in ((1, 0), (f1, 1), (f2, 2)):
        for nn, o in V.items(): tampak(o, f, nn == n)
    batu = box("batu_tinta", (0.12, 0.2, 0.03), (KX + 0.42, KY + 0.1, 0.365), mat("batu_tinta", "#1e1e22", rough=0.3), bevel=0.01)
    kuas = empty("kuas", (KX, KY, 0.5))
    G(cyl("kuas_batang", 0.008, 0.24, (0, 0, 0.14), mat("bambu_kuas", "#b89a5a", rough=0.5), parent=kuas, seg=10), 0.001)
    cyl("kuas_bulu", 0.012, 0.04, (0, 0, 0.0), mat("bulu_kuas", "#141414", rough=0.7), r2=0.002, parent=kuas, seg=10)
    kx0 = KX - 0.12; kx1 = KX + 0.12
    kk = [(a12e, (kx0 - 0.05, KY + 0.06, 0.42))]
    for i in range(8):
        kk.append((a12e + 6 + int(i / 7 * (f1 - a12e - 6)), (kx0 - 0.04 + 0.08 * (i % 3) / 2, KY + 0.07 - i * 0.02, 0.38 + 0.004 * (i % 2))))
    for i in range(8):
        kk.append((f1 + 6 + int(i / 7 * (f2 - f1 - 6)), (kx1 - 0.04 + 0.08 * (i % 3) / 2, KY + 0.07 - i * 0.02, 0.38 + 0.004 * (i % 2))))
    kk.append((b12e, (KX + 0.3, KY - 0.05, 0.47)))
    kunci(kuas, "location", kk)
    kuas.rotation_euler = (0.25, -0.15, 0)
    TK = tangan("tangan_kuas", (KX + 0.4, KY - 0.4, 0.7), (KX, KY, 0.5), warna_jas="#2a2a2e", tunjuk=False)
    TK.parent = kuas; TK.location = (0, 0, 0.12); TK.rotation_euler = (0, -0.6, -2.4)
    lampu("lampu_kaligrafi", "AREA", 40, "#ffe8c8", (KX - 0.3, KY - 0.4, 1.2), ukuran=0.8)
    # ================================================================ kamera
    fk = empty("fokus_suzuki", (0, 2.2, 1.35))
    cam("12d", (0.2, -3.0, 1.55), (0, 2.1, 1.3), 35, keys_loc=[(1.0, (0.15, -2.4, 1.52))], dof=(fk, 2.8), goyang=0.002)
    cam("12e", (KX, KY - 0.3, 0.92), (KX, KY, 0.36), 45, goyang=0.0012)
