"""Set KONGRES — ruang sidang Kongres AS, 8 Desember 1941 (kit ruang40 + anggota sederhana).
4g  ruang penuh, presiden di podium (dari belakang), deretan mikrofon radio; kamera dari belakang podium, dorong pelan; LD bahu ajudan.
4h  dekat mikrofon radio, tangan presiden mencengkeram tepi podium; lampu sorot.
4i  anggota bangkit dari kursi, ruangan berdiri; dari balkon, 24 mm.
4j  sangat dekat dari atas: tangan menandatangani dokumen di meja, pena diletakkan.
Podium di (0, 6) menghadap −Y; kursi anggota setengah lingkaran berpusat (0, 6) radius 5–14 m ke arah −Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
from set_PETA import tangan

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.4, hangat=0.06, hidup=0.28)
PZ = 1.4       # lantai podium presiden


def _anggota(nama, loc, rz, jas, kulit, rr):
    """Anggota Kongres sederhana (jarak menengah-jauh): badan berjas, kepala, rambut, lengan — bisa berdiri (naik ±0,45 m)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    mj = mat("jas_" + jas, jas, rough=0.7); mk = mat("kulit_" + kulit, kulit, rough=0.55)
    G(cyl(nama + "_badan", 0.24, 0.7, (0, 0, 0.85), mj, r2=0.2, parent=root, seg=12, bevel=0), 0.004)
    box(nama + "_kemeja", (0.12, 0.02, 0.22), (0, -0.21, 1.08), mat("kemeja_putih", "#efeae0"), parent=root, bevel=0)
    G(sphere(nama + "_kepala", 0.2, (0, 0, 1.42), mk, parent=root, seg=14), 0.004)
    rambut = rr.choice(("#2a2420", "#5a4a3a", "#8a8680", "#c8c4bc", "#1a1410"))
    sphere(nama + "_rambut", 0.205, (0, 0.03, 1.46), mat("rambut_" + rambut, rambut, rough=0.8), parent=root, seg=14, cut=lambda c: c.z < 0.02 or c.y < -0.12)
    mata = mat("mata_agt", "#1a1410", rough=0.5)
    for sx in (-1, 1):
        sphere(f"{nama}_mata{sx}", 0.028, (sx * 0.07, -0.18, 1.45), mata, scale=(1, 0.6, 1.3), parent=root, seg=8)
        box(f"{nama}_alis{sx}", (0.07, 0.015, 0.015), (sx * 0.07, -0.185, 1.52), mat("rambut_" + rambut, rambut), parent=root, bevel=0)
    for sx in (-1, 1):
        G(cyl(f"{nama}_lengan{sx}", 0.07, 0.55, (sx * 0.28, -0.05, 0.9), mj, rot=(0.25, 0, 0), parent=root, seg=8), 0.003)
        sphere(f"{nama}_tangan{sx}", 0.06, (sx * 0.29, -0.13, 0.62), mk, parent=root, seg=8)
    return root


def _mik(nama, loc, jenis=0):
    """Mikrofon radio 1941 di tiang pendek: kepala kotak/bulat krom dengan pelat tanpa logo."""
    root = empty(nama, loc)
    krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15); hitam = mat("bakelit", "#121212", rough=0.2, metal=0.1)
    rod(nama + "_tiang", (0, 0, 0), (0, 0, 0.32), 0.01, krom, parent=root)
    if jenis == 0:
        G(box(nama + "_kepala", (0.08, 0.05, 0.13), (0, 0, 0.4), krom, parent=root, bevel=0.02), 0.0015)
        for k in range(6):
            box(f"{nama}_kisi{k}", (0.065, 0.052, 0.006), (0, 0, 0.35 + k * 0.018), hitam, parent=root, bevel=0)
    else:
        G(sphere(nama + "_kepala", 0.05, (0, 0, 0.4), krom, scale=(1, 0.7, 1.2), parent=root, seg=16), 0.0015)
        torus(nama + "_cincin", 0.05, 0.006, (0, 0, 0.4), hitam, rot=(math.pi / 2, 0, 0), parent=root)
    box(nama + "_pelat", (0.07, 0.01, 0.04), (0, -0.04, 0.27), mat(f"pelat_mik{jenis}", ("#1e2a4a", "#6a1a1a")[jenis]), parent=root, bevel=0.003)
    return root


def bangun():
    rr = random.Random(8)
    Langit("#1a1814", "#141210", "#100e0c", 0.3)
    W, D, H = 30.0, 26.0, 11.0
    R4.ruang("kongres", W, D, H, dinding="#d8c8a8", panel="#5a3e28", pusat=(0, 0), lantai="#4a2a22")
    R4.karpet("karpet_sidang", (0, -2), 24, 18, warna="#5a1e1a", tepi="#b8943a")
    # dinding belakang podium: pilaster, bendera besar, galeri/balkon di sisi
    pl = mat("pilaster", "#e8dcc4", rough=0.6)
    for k in range(9):
        G(box(f"pilaster{k}", (0.6, 0.4, H - 1), (-12 + k * 3, 12.7, (H - 1) / 2), pl, bevel=0.04), 0.006)
    bidang("bendera_dinding", 5.6, 3.4, (0, 12.75, 6.2), mat_gambar("kain_bendera_as.png", tekstur("bendera_as.png"), rough=0.85))
    G(box("bingkai_bendera", (6.0, 0.15, 0.2), (0, 12.7, 8.0), mat("emas", "#c9a227", metal=0.9, rough=0.25), bevel=0.03), 0.003)
    for sx in (-1, 1):
        G(box(f"balkon{sx}", (4.0, D - 4, 0.4), (sx * (W / 2 - 2.0), -1, 5.0), mat_textured("kayu_balkon", "#5a3a22", "#3a2414", "wood", 2), bevel=0.05), 0.008)
        G(box(f"balkon_pagar{sx}", (0.2, D - 4, 1.0), (sx * (W / 2 - 4.0), -1, 5.7), mat_textured("kayu_balkon", "#5a3a22", "#3a2414", "wood", 2), bevel=0.03), 0.006)
        for k in range(10):                                   # penonton di balkon
            _anggota(f"galeri{sx}_{k}", (sx * (W / 2 - 2.0), -11 + k * 2.2, 5.2), -sx * math.pi / 2, rr.choice(("#3a3a40", "#4a3a30", "#2a2a30")),
                     rr.choice(("#e0b898", "#d8a880", "#c89a78")), rr)
    # podium bertingkat (rostrum): tiga tingkat kayu, presiden di tingkat atas
    kayu = mat_textured("kayu_podium", "#6a4428", "#3e2614", "wood", 3, rough=0.45)
    for k, (w, d, z) in enumerate(((10, 4.5, 0.5), (7, 3.0, 1.0), (4, 2.0, PZ))):
        G(box(f"rostrum{k}", (w, d, z), (0, 7.5 + k * 0.6, z / 2), kayu, bevel=0.03), 0.006)
    G(box("mimbar", (1.4, 0.7, 1.15), (0, 6.6, PZ + 0.575), kayu, bevel=0.04), 0.005)
    G(box("mimbar_atas", (1.6, 0.85, 0.06), (0, 6.6, PZ + 1.17), kayu, bevel=0.02), 0.003)
    box("mimbar_panel", (1.0, 0.02, 0.6), (0, 6.24, PZ + 0.6), mat("panel_mimbar", "#4a2a18"), bevel=0.01)
    for k, (x, j) in enumerate(((-0.42, 0), (-0.22, 1), (0.0, 0), (0.22, 1), (0.42, 0), (-0.1, 1))):
        _mik(f"mik{k}", (x, 6.2 - (k == 5) * 0.06, PZ + 1.2), jenis=j)
    # meja juru tulis di depan rostrum (4j) dengan dokumen & pena
    R4.meja_besar("meja_tulis", (0, 4.2, 0), w=2.6, d=0.9)
    dok = Z.kertas_gambar("deklarasi", 0.21, 0.28, (0.0, 4.15, 0.78 + 0.008), "dokumen0.png", rot=(-math.pi / 2, 0, 0.08))
    R4.berkas("berkas_k", (0.7, 4.25, 0.78), n=4, rz=-0.1, tali=False, gambar="dokumen2.png")
    R4.lampu_meja("lampu_k", (-0.9, 4.45, 0.78), energi=10)
    G(cyl("tinta_k", 0.04, 0.06, (0.35, 4.4, 0.81), mat("kaca_tinta", "#1a2030", rough=0.05), seg=16), 0.0015)
    # anggota Kongres: kursi & meja setengah lingkaran, ±90 orang
    a3, b3, _ = RANGE["4i"]
    meja_m = mat_textured("meja_anggota", "#5a3a22", "#3a2414", "wood", 1.2)
    kursi_m = mat_textured("kursi_anggota", "#4a1e18", "#2a100c", "cloth", 10, rough=0.6)
    org = []
    for r_i, rad in enumerate((6.0, 8.0, 10.0, 12.0, 14.0)):
        n = 12 + r_i * 3
        for k in range(n):
            a = math.radians(-75 + 150 * (k + 0.5) / n)
            x, y = rad * math.sin(a), 6.0 - rad * math.cos(a)
            if y < -12.5: continue
            G(box(f"meja_a{r_i}_{k}", (1.1, 0.45, 0.75), (x - 0.35 * math.sin(a), y + 0.35 * math.cos(a), 0.375), meja_m, rot=(0, 0, a), bevel=0.02), 0.003)
            G(box(f"kursi_a{r_i}_{k}", (0.55, 0.55, 0.9), (x + 0.45 * math.sin(a), y - 0.45 * math.cos(a), 0.45), kursi_m, rot=(0, 0, a), bevel=0.05), 0.003)
            P = _anggota(f"agt{r_i}_{k}", (x, y, -0.45), a + math.pi, rr.choice(("#2a2a30", "#3a3a40", "#3a3028", "#2a3040", "#4a4a4a")),
                         rr.choice(("#e0b898", "#d8a880", "#c89a78", "#e8c0a0")), rr)
            org.append(P)
            fu = a3 + int((b3 - a3) * rr.uniform(0.05, 0.45))     # berdiri bergelombang
            kunci(P, "location", [(1, (x, y, -0.45)), (fu, (x, y, -0.45)), (fu + 12, (x, y, 0.0))])
    # ajudan di belakang presiden (LD bahu 4g)
    AJ = T("Ajudan", (0.95, 8.0, PZ), 0.0, kulit="#e0b898", baju="#2a2a30", celana="#2a2a30", rambut="#2a2420")
    # presiden di mimbar, menghadap −Y (dari belakang di 4g), tangan mencengkeram tepi mimbar (4h)
    PR = R4.presiden("Presiden", (0.0, 7.45, PZ), 0.0)
    pose(PR, 1, dur=1, overshoot=0, tahan=False, shL=(-0.9, -0.25, 0), shR=(-0.9, 0.25, 0), elL=0.5, elR=0.5, spine=(0.12, 0, 0))
    a2, b2, _ = RANGE["4h"]
    pose(PR, a2 + 20, dur=10, shR=(-0.95, 0.28, 0), elR=0.45)
    # lampu: lampu gantung besar, skylight, sorot ke mimbar
    for k, (x, y) in enumerate(((-7, -2), (7, -2), (0, -6), (0, 2))):
        R4.lampu_gantung(f"gantung{k}", (x, y, H - 2.0), energi=2500, lengan=10, r=0.9)
    sky = lampu("skylight", "AREA", 20000, "#f0ece4", (0, -2, H - 0.2), ukuran=12); arahkan(sky, (0, -2, 0))
    box("skylight_kaca", (12, 10, 0.05), (0, -2, H - 0.02), mat("kaca_skylight", "#f4efe4", emit="#fff6e8", strength=2.0), bevel=0)
    sorot = lampu("sorot_mimbar", "SPOT", 1500, "#fff1d8", (0, -4, 6)); sorot.data.spot_size = 0.5; sorot.data.spot_blend = 0.5
    arahkan(sorot, (0, 6.6, PZ + 1.2))
    blk = lampu("isi_belakang", "AREA", 900, "#ffe6c8", (1.2, 10.5, PZ + 3.5), ukuran=2.5); arahkan(blk, (0.3, 7.2, PZ + 1.4))
    # kamera
    fokus = empty("fokus_mimbar", (0, 6.6, PZ + 1.4))
    cam("4g", (2.0, 10.6, PZ + 3.0), (-0.6, -4, 0.4), 28, keys_loc=[(1.0, (1.7, 9.9, PZ + 2.8))], goyang=0.002)
    fk = empty("fokus_mik", (0.0, 6.2, PZ + 1.6))
    cam("4h", (0.5, 5.0, PZ + 1.65), (0.0, 6.4, PZ + 1.5), 50, dof=(fk, 2.8), goyang=0.002)
    cam("4i", (-10.5, -11.0, 7.8), (1, 3, 0.6), 24, goyang=0.002)
    fd = empty("fokus_dok", (0.0, 4.15, 0.79))
    cam("4j", (0.05, 3.95, 1.4), (0.0, 4.16, 0.78), 60, dof=(fd, 5.6), goyang=0.002)
    # 4j: tangan menandatangani lalu meletakkan pena
    a4, b4, _ = RANGE["4j"]
    TG = tangan("tangan_ttd", (0.6, 3.3, 1.3), (0.03, 4.1, 0.81), warna_jas="#2a2a30")
    pn = empty("pena_k", (0, 0, 0)); pn.parent = TG; pn.location = (-0.02, 0, 0.0); pn.rotation_euler = (0, -0.6, 0)
    G(cyl("pena_k_b", 0.008, 0.14, (0, 0, 0.05), mat("pena_hitam", "#141414", metal=0.3, rough=0.2), parent=pn, seg=10), 0.001)
    keys = []
    for k, f in enumerate(range(a4, a4 + int((b4 - a4) * 0.6), 6)):
        keys.append((f, (0.03 + 0.012 * k - 0.004 * (k % 2), 4.1 + 0.008 * math.sin(k * 1.3), 0.81)))
    keys.append((b4 - 10, (0.3, 3.95, 0.95)))
    kunci(TG, "location", keys)
    tampak_shot(TG, ["4j"])
