"""Set E — ruang sidang parlemen Inggris, Des 1935 (5a). GENERIK: bangku kulit hijau bertingkat, panel kayu gelap, meja tengah,
kursi ketua berkanopi — bukan rekonstruksi ruang nyata; anggota parlemen tokoh generik (bukan potret Cunningham-Reid/Tryon).

Lorong di sumbu X. Bangku utara (y +1,6, naik ke +Y) dan selatan (y −1,6, naik ke −Y), diskalakan 0,6 untuk tokoh rig.
Seorang anggota berdiri di baris depan utara membaca pertanyaan dari kertas; yang lain menoleh; menteri di meja tengah mencatat.
Kamera dari bangku selatan: lebar → sedang, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
rr = random.Random(1935)
S = 0.8
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
Y_UTARA = 1.5; Y_SELATAN = -1.5


def duduk_titik(t, sisi):
    """(y, z akar) tokoh duduk di baris t bangku sisi (+1 utara / −1 selatan)."""
    y = (t * 0.9 + 0.22) * S; z = (t * 0.38 + 0.42) * S - 0.2
    return (Y_UTARA + y) if sisi > 0 else (Y_SELATAN - y), z


def bangun_dunia():
    Langit("#3a2c20", "#3a2c20", "#2a2018", 0.5)
    G(box("lantai", (20, 12, 0.1), (0, 0, -0.05), mat_textured("karpet_hijau", "#2f4a36", "#26402c", "cloth", 9, rough=0.95), bevel=0))
    ky = mat_textured("panel_kayu", "#4a2e1a", "#3a2414", "wood", 2, rough=0.45)
    for nm, sz, lc in (("dinding_u", (20, 0.2, 6), (0, 5.2, 3)), ("dinding_s", (20, 0.2, 6), (0, -5.2, 3)), ("dinding_t", (0.2, 12, 6), (8.0, 0, 3)),
                       ("dinding_b", (0.2, 12, 6), (-8.0, 0, 3))):
        box(nm, sz, lc, ky, bevel=0)
    # panel berkisi vertikal (gaya gotik sederhana) di dinding utara & selatan
    lis = mat("lis_kayu", "#5a3a22", rough=0.4)
    for sy in (-1, 1):
        for k in range(26):
            x = -7.5 + k * 0.6
            box("kisi", (0.06, 0.08, 3.2), (x, sy * 5.08, 3.6), lis, bevel=0)
        box("galeri", (16, 1.2, 0.12), (0, sy * 4.5, 3.0), ky, bevel=0)
        G(box("galeri_pagar", (16, 0.08, 0.5), (0, sy * 3.92, 3.3), lis, bevel=0.01), 0.008)
    box("plafon", (20, 12, 0.1), (0, 0, 6), mat("plafon_kayu", "#3a2414", rough=0.6), bevel=0)
    for k in range(5):
        G(box("balok", (0.25, 11, 0.3), (-6 + k * 3, 0, 5.8), lis, bevel=0.01), 0.008)
    for sisi, rz, y in ((1, 0.0, Y_UTARA), (-1, math.pi, Y_SELATAN)):
        for seg, x in enumerate((-4.4, 0.0, 4.4)):
            B = Z.bangku_parlemen(f"bangku{sisi}_{seg}", (x, y, 0), rotz=rz, panjang=4.2, tingkat=4)
            B["root"].scale = (S, S, S)
    # meja tengah (meja panjang dengan kotak kiriman & buku)
    G(box("meja_tengah", (3.2, 1.0, 0.06), (0.5, 0, 0.55), ky, bevel=0.01), 0.008)
    G(box("meja_tengah_badan", (3.0, 0.36, 0.5), (0.5, 0, 0.27), ky, bevel=0.01), 0.008)                 # badan sempit: ruang kaki
    for sx in (-1, 1):
        G(box("kotak_kiriman", (0.32, 0.22, 0.2), (0.5 + sx * 0.9, sx * 0.25, 0.68), mat("kotak_kuningan", "#a88a3a", metal=0.7, rough=0.35), bevel=0.02), 0.004)
    for k in range(4):
        G(box("buku_meja", (0.18, 0.26, 0.05), (-0.6 + k * 0.25, 0.3, 0.61 + 0.0), mat(f"buku_m{k}", ("#5a1e1e", "#1e3a2a", "#2a2a4a", "#5a4a1e")[k], rough=0.6), bevel=0.005), 0.003)
    # kursi ketua berkanopi di ujung timur
    kt = empty("kursi_ketua", (6.8, 0, 0))
    G(box("ketua_dudukan", (0.9, 0.9, 0.5), (0, 0, 0.25), mat_textured("kulit_hijau2", "#2f5a3a", "#244a2e", "cloth", 8), parent=kt, bevel=0.05), 0.008)
    G(box("ketua_sandaran", (0.2, 1.0, 2.6), (0.5, 0, 1.3), ky, parent=kt, bevel=0.02), 0.008)
    G(box("ketua_kanopi", (1.1, 1.3, 0.3), (0.1, 0, 2.7), ky, parent=kt, bevel=0.03), 0.008)
    # cahaya: lampu gantung hangat + jendela tinggi kelabu di galeri
    for k in range(4):
        x = -5 + k * 3.3
        rod("tali_lampu", (x, 0, 6), (x, 0, 4.2), 0.01, mat("besi_hitam", "#151515", metal=0.6, rough=0.4))
        G(torus("cincin_lampu", 0.5, 0.03, (x, 0, 4.2), mat("kuningan", "#c8a03a", metal=0.9, rough=0.3)), 0.004)
        for j in range(6):
            a = j * math.pi / 3
            sphere("bola_lampu", 0.06, (x + 0.5 * math.cos(a), 0.5 * math.sin(a), 4.28), mat("bola_lampu_e", "#fff0c8", emit="#ffe0a0", strength=6.0))
        lampu(f"gantung{k}", "POINT", 220, "#ffd8a0", (x, 0, 4.0), ukuran=0.6)
    isi = lampu("isi", "AREA", 1600, "#ffe8c8", (0, 0, 5.6), ukuran=12); arahkan(isi, (0, 0, 0))
    jd = lampu("jendela_galeri", "AREA", 500, "#c8d4e4", (0, 4.6, 4.6), ukuran=8); arahkan(jd, (0, 0, 0.5))


def anggota(nama, x, t, sisi, i, shots=("5a",)):
    y, z = duduk_titik(t, sisi)
    Q = T(nama, (x, y, z), math.pi if sisi < 0 else 0.0, kulit=("#f0c8a8", "#e4b896", "#e8bca0", "#d9a682")[i % 4],
          baju=("#22242c", "#2a2a30", "#1e2230", "#30302e")[i % 4], celana="#202028",
          rambut=("#3a2a1e", "#8a8a88", "#c8c4bc", "#1a1410", "#6a4a2a")[i % 5], gaya_rambut="short",
          kumis=("#5a4a3a" if i % 3 == 0 else None), seed=900 + i)
    seketika(Q, F0, **DUDUK, shL=(-0.5, 0.1, 0), shR=(-0.5, 0.1, 0), elL=1.2, elR=1.2)
    # kerah putih & dasi gelap
    sphere(nama + "_kerah", 1.0, (0, -0.2, 0.62), mat("kerah_putih", "#f2efe6", rough=0.6), scale=(0.12, 0.05, 0.06), parent=Q["spine"])
    tampak_shot(Q["root"], list(shots))
    return Q


def bangun_tokoh():
    a, b, _ = RANGE["5a"]
    # pembicara: baris depan utara, berdiri dengan kertas
    y0, _z = duduk_titik(0, 1)
    Ps = T("Pembicara", (0.6, y0 - 0.32, 0.0), 0.0, kulit="#ecc2a2", baju="#22242c", celana="#202028", rambut="#4a3a2a", kumis="#4a3a2a", seed=950)
    sphere("Pembicara_kerah", 1.0, (0, -0.2, 0.62), mat("kerah_putih", "#f2efe6", rough=0.6), scale=(0.12, 0.05, 0.06), parent=Ps["spine"])
    seketika(Ps, F0, shR=(-1.0, 0.15, 0), elR=1.0, shL=(-0.8, 0.0, 0), elL=1.1)
    lihat_seketika(Ps, F0, yaw=0.0, pitch=0.3)
    ekspresi_seketika(Ps, a, "tegang")
    scn.frame_set(F0); bpy.context.view_layer.update()
    kertas = box("kertas_pembicara", (0.3, 0.012, 0.4), (0, 0, 0), mat("kertas", "#f4f0e4", rough=0.8), bevel=0)
    U.pegang(Ps, "R", kertas, dz=-0.03)
    # angkat kepala dari kertas ke arah menteri, tangan kiri menunjuk sebentar
    lihat(Ps, a + 50, yaw=0.0, pitch=-0.05, dur=12)
    pose(Ps, a + 54, dur=10, shL=(-1.2, 0.3, 0), elL=0.4)
    pose(Ps, a + 92, dur=12, shL=(-0.8, 0.0, 0), elL=1.1)
    lihat(Ps, a + 96, yaw=0.0, pitch=0.3, dur=12)
    OBJ["pembicara"] = Ps
    # anggota lain: utara (di samping & belakang pembicara) + selatan (dekat kamera, dari belakang)
    i = 0; ang = []
    for (x, t, sisi) in ((-1.4, 0, 1), (-0.6, 0, 1), (1.8, 0, 1), (2.6, 0, 1), (-1.0, 1, 1), (0.2, 1, 1), (1.4, 1, 1), (2.4, 2, 1),
                         (-2.0, 1, 1), (-0.2, 2, 1), (3.4, 1, 1), (-2.8, 0, 1),
                         (1.0, 0, -1), (2.2, 1, -1), (3.2, 0, -1)):
        Q = anggota(f"MP{i}", x, t, sisi, i); ang.append(Q)
        dx = 0.6 - x
        # menoleh ke pembicara (sisi utara) / ke arah utara (sisi selatan)
        yaw = (1 if dx > 0 else -1) * min(abs(dx) * 0.35, 0.9) if sisi > 0 else 0.0
        lihat(Q, a + 10 + rr.randint(0, 30), yaw=yaw, pitch=0.05, dur=10)
        ekspresi_seketika(Q, a, ("netral", "fokus", "khawatir")[i % 3])
        i += 1
    # menteri di meja tengah (sisi selatan meja), menulis
    Mn = T("Menteri", (0.9, -0.62, 0.0), 0.0, kulit="#e8bca0", baju="#1e2230", celana="#202028", rambut="#9a9894", gaya_rambut="short", kumis="#9a9894", seed=970)
    sphere("Menteri_kerah", 1.0, (0, -0.2, 0.62), mat("kerah_putih", "#f2efe6", rough=0.6), scale=(0.12, 0.05, 0.06), parent=Mn["spine"])
    G(box("kursi_menteri", (0.5, 0.4, 0.4), (0.9, -0.82, 0.2), mat_textured("kulit_hijau3", "#2f5a3a", "#244a2e", "cloth", 8), bevel=0.04), 0.006)
    # menteri: duduk menghadap meja (+Y), duduk lebih tinggi agar tangan sampai meja 0,55
    pindah(Mn, F0, (0.9, -0.6, 0.22), math.pi)
    seketika(Mn, F0, **DUDUK, spine=(0.3, 0, 0), shR=(-1.0, 0.1, 0), elR=0.9, shL=(-0.9, -0.1, 0), elL=1.0)
    lihat_seketika(Mn, F0, yaw=0.0, pitch=0.45)
    bpy.context.view_layer.update()
    pena = cyl("pena", 0.008, 0.14, (0, 0, 0), mat("pena_hitam", "#151515"), seg=8)
    U.pegang(Mn, "R", pena, dz=-0.03)
    box("kertas_menteri", (0.3, 0.22, 0.004), (0.85, -0.1, 0.585), mat("kertas", "#f4f0e4", rough=0.8), bevel=0)
    for f in range(a, b, 10):
        pose(Mn, f, dur=5, overshoot=0, shR=(-1.0 + 0.06 * ((f // 10) % 2), 0.1 + 0.05 * ((f // 10) % 3), 0), elR=0.9)
    lihat(Mn, a + 70, yaw=0.0, pitch=0.05, dur=10)                      # menatap pembicara sebentar
    lihat(Mn, a + 110, yaw=0.0, pitch=0.45, dur=10)
    ekspresi_seketika(Mn, a, "fokus")


def bangun_kamera():
    Ps = OBJ["pembicara"]
    cam("5a", (-2.2, -3.4, 1.6), (0.6, 1.5, 0.9), 28, keys_loc=[(1.0, (-1.2, -2.5, 1.45))], keys_tgt=[(1.0, (0.65, 1.3, 0.95))],
        dof=(Ps["head"], 4.0), goyang=0.0015)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
