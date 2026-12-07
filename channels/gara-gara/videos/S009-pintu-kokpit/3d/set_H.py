"""Set H — maket potongan pintu kokpit di meja studio (4b): lapisan tebal di potongan, tiga baut keluar-masuk, figur kayu kecil
memukul dari luar, pintu tak bergerak. Skala meja (cm)."""
import math
import bpy
from umum import *
import umum as U
import pustaka as PK

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.55, hangat=0.08)


def bangun():
    Langit("#1a1612", "#221c16", "#120e0a", 0.2)
    kayu = mat_textured("meja_kayu", "#8a5a34", "#6a4426", "wood", 5)
    box("meja", (1.6, 1.0, 0.05), (0, 0, 0.75), kayu, bevel=0.01)
    box("tembok", (4, 0.1, 3), (0, -1.2, 1.5), mat("tembok_studio", "#121316", rough=0.95), bevel=0)
    z0 = 0.775
    # maket: kusen + daun pintu dipotong sehingga lapisan tampak (logam – inti kuning – logam)
    rg = mat("rangka_maket", "#6a7078", metal=0.6, rough=0.4)
    box("kusen_kiri", (0.03, 0.08, 0.4), (-0.15, 0, z0 + 0.2), rg, bevel=0.003)
    box("kusen_atas", (0.33, 0.08, 0.03), (0, 0, z0 + 0.415), rg, bevel=0.003)
    box("alas_maket", (0.5, 0.5, 0.015), (0, 0.1, z0 + 0.0075), mat("alas", "#2a2a2c"), bevel=0.003)
    for k, (w, c) in enumerate(((0.012, "#9aa2ac"), (0.03, "#d8b83a"), (0.012, "#9aa2ac"))):
        y = -0.027 + sum((0.012, 0.03, 0.012)[:k]) + w / 2
        box(f"lapis{k}", (0.27, w, 0.39), (0, y, z0 + 0.2), mat(f"lapis_m{k}", c, metal=0.5 if k != 1 else 0.0, rough=0.4 if k != 1 else 0.8), bevel=0.002)
    baut = []
    for k in range(3):
        b_ = cyl(f"baut{k}", 0.008, 0.06, (0.125, 0.0, z0 + 0.08 + k * 0.12), mat("baut_m", "#e0e4e8", metal=0.9, rough=0.2), rot=(0, math.pi / 2, 0), bevel=0)
        baut.append(b_)
    fig, _ = PK.figur("figur", (0.0, 0.2, z0 + 0.018), s=1.3)
    fig.rotation_euler.z = math.pi
    a, b, _ = RANGE["4b"]
    for k, b_ in enumerate(baut):
        f = a + 15 + k * 4
        kunci(b_, "location", [(f, (0.125, 0, b_.location.z)), (f + 5, (0.165, 0, b_.location.z))])
    for k in range(3):   # figur maju-mundur memukul; pintu diam
        f = a + 50 + k * 18
        kunci(fig, "location", [(f, (0.0, 0.2, z0 + 0.018)), (f + 4, (0.0, 0.095, z0 + 0.018)), (f + 10, (0.0, 0.2, z0 + 0.018))])
    # alas potong hijau bergaris + penggaris logam + pensil + pisau potong (meja kerja pembuat maket)
    G(box("alas_potong", (1.0, 0.7, 0.004), (0.05, 0.15, 0.777), PK.mat_ubin("alas_potong", "#2f5a48", "#2f5a48", "#7fa898", ukuran=0.05, rough=0.6), bevel=0), 0.001)
    G(box("penggaris", (0.5, 0.04, 0.004), (0.25, 0.42, z0 + 0.004), mat("penggaris", "#c9ced4", metal=0.85, rough=0.25), rot=(0, 0, 0.12), bevel=0.001), 0.001)
    for k in range(25):
        box(f"skala{k}", (0.002, 0.012 if k % 5 else 0.02, 0.001), (0.03 + k * 0.018, 0.41, z0 + 0.0065), mat("skala", "#2a2a2a"), rot=(0, 0, 0.12), bevel=0)
    G(cyl("pensil", 0.006, 0.17, (-0.28, 0.35, z0 + 0.008), mat("pensil", "#e8b020", rough=0.5), rot=(0, math.pi / 2, 0.5), seg=6, bevel=0), 0.001)
    G(box("pisau", (0.13, 0.018, 0.012), (-0.22, -0.12, z0 + 0.008), mat("pisau", "#e8582a", rough=0.4), rot=(0, 0, -0.3), bevel=0.004), 0.001)
    for k in range(6):
        cyl(f"baut_cadangan{k}", 0.008, 0.05, (0.28 + (k % 3) * 0.025, -0.05 + (k // 3) * 0.03, z0 + 0.01), mat("baut_m", "#e0e4e8", metal=0.9, rough=0.2), rot=(0, math.pi / 2, k * 0.4), bevel=0)
    tepi = lampu("tepi_dingin", "SPOT", 160, "#8ab4ff", (-0.5, -0.8, 1.25), ukuran=0.08); tepi.data.spot_size = 0.8; arahkan(tepi, (0, 0.05, z0 + 0.2))
    lm = lampu("lampu_meja", "SPOT", 220, "#ffd59a", (0.55, 0.45, 1.5), ukuran=0.1); lm.data.spot_size = 0.9; lm.data.spot_blend = 0.6
    arahkan(lm, (0, 0, z0 + 0.15))
    isi = lampu("isi", "AREA", 6, "#9ab0d0", (-0.8, 0.6, 1.2), ukuran=1.0); arahkan(isi, (0, 0, z0))
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_meja", (0.2, 0.2, 1.1), (0.8, 0.8, 0.6), n=40, warna="#ffe2b8")
    cam("4b", (0.62, 0.36, z0 + 0.3), (0.05, 0.1, z0 + 0.18), 38, keys_loc=[(1.0, (0.6, 0.4, z0 + 0.3))], dof=(baut[1], 3.0), goyang=0.0006)
