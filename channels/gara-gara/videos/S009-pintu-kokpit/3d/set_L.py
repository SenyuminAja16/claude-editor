"""Set L — meja penyelidik, Paris malam (6a): foto pintu kokpit, laporan tebal, tangan menggarisbawahi satu kalimat; lampu meja hijau,
jendela kota malam. Kamera dari atas bahu, dorong pelan."""
import math
import bpy
from umum import *
import umum as U
import pustaka as PK

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.9, vinyet=0.55, hangat=0.04)


def bangun():
    Langit("#0a0e18", "#0e1422", "#06080e", 0.1)
    box("lantai", (8, 8, 0.1), (0, 0, -0.05), mat_foto("lantai_l", "Planks037A", 0.7, tint="#5a4030", tint_kuat=0.3), bevel=0)
    kayu = mat_textured("meja_l", "#5a3a22", "#4a2e1a", "wood", 5)
    box("meja", (1.6, 0.9, 0.05), (0, -0.5, 0.575), kayu, bevel=0.01)
    for sx in (-1, 1):
        for sy in (-1, 1): box(f"kaki{sx}{sy}", (0.06, 0.06, 0.55), (sx * 0.72, -0.5 + sy * 0.38, 0.275), kayu, bevel=0.005)
    z = 0.6
    bidang("foto", 0.2, 0.256, (-0.25, -0.55, z + 0.002), mat_gambar("foto_m", tekstur("foto_pintu.png"), rough=0.4), rot=(-math.pi / 2, 0, 0.15))
    for k in range(4): box(f"laporan{k}", (0.3, 0.4, 0.012), (0.18, -0.25, z + 0.006 + k * 0.012), mat("kertas", "#f4f1ea", rough=0.8), rot=(0, 0, 0.05 * k), bevel=0.002)
    for k in range(9): box(f"baris{k}", (0.22, 0.008, 0.001), (0.18, -0.13 - k * 0.03, z + 0.055), mat("tinta", "#6a6a70"), bevel=0)
    stabilo = box("garis_bawah", (0.001, 0.012, 0.001), (0.07, -0.28, z + 0.056), mat("tinta_merah", "#c02a2a"), bevel=0)
    for k, c in enumerate(("#3a5a8a", "#8a3a3a", "#5a7a3a")): box(f"map{k}", (0.32, 0.24, 0.03), (0.55, -0.7 + k * 0.05, z + 0.015 + k * 0.03), mat(f"map{k}", c), rot=(0, 0, -0.2 + k * 0.1), bevel=0.004)
    # lampu meja kap hijau
    cyl("lampu_kaki", 0.06, 0.02, (-0.55, -0.75, z + 0.01), mat("kuningan", "#b8902a", metal=0.9, rough=0.3))
    rod("lampu_tiang", (-0.55, -0.75, z), (-0.55, -0.75, z + 0.32), 0.008, mat("kuningan", "#b8902a"))
    G(cyl("kap_hijau", 0.06, 0.24, (-0.48, -0.75, z + 0.36), mat("kap_hijau", "#1f6a3a", rough=0.3, emit="#3aa860", strength=0.4), rot=(0, math.pi / 2, 0), seg=24), 0.003)
    isi = lampu("isi_l", "AREA", 15, "#8aa0d0", (0.8, 0.6, 1.8), ukuran=1.0); arahkan(isi, (0, -0.5, 0.5))
    lm = lampu("lampu_meja", "SPOT", 120, "#ffe8b0", (-0.42, -0.72, z + 0.26), ukuran=0.05); lm.data.spot_size = 1.4; lm.data.spot_blend = 0.6; arahkan(lm, (0.1, -0.5, z))
    # jendela kota malam di belakang
    bidang("jendela_kota", 2.4, 1.4, (0.2, -1.6, 1.3), mat_gambar("kota_m", tekstur("kota_malam.png"), emit=1.2), rot=(0, 0, math.pi))
    box("kusen_jdl", (0.06, 0.06, 1.4), (0.2, -1.58, 1.3), mat("kusen_l", "#2a2a2c"), bevel=0)
    box("dinding_l", (6, 0.1, 3), (0, -1.65, 1.5), mat("dinding_gelap", "#1e2028", rough=0.9), bevel=0)
    pen = T("Penyelidik", (0.12, 0.3, 0.12), 0.0, kulit="#e2bc98", baju="#e8e4dc", rambut="#5a5a5a", kumis="#5a5a5a")
    PS_duduk = __import__("pesawat").duduk; PS_duduk(pen, 1)
    a, b, _ = RANGE["6a"]
    f = K("6a", "pintu")
    PK.raih(pen, "R", (0.07, -0.28, z + 0.12), a + 5, dur=10, ujung=(0, 0, -0.06), spine=(0.35, 0, 0))
    kunci(stabilo, "scale", [(f, (1, 1, 1)), (f + 25, (160, 1, 1))])
    kunci(stabilo, "location", [(f, (0.07, -0.28, z + 0.056)), (f + 25, (0.15, -0.28, z + 0.056))])
    PK.raih(pen, "R", (0.23, -0.28, z + 0.12), f, dur=25, ujung=(0, 0, -0.06), spine=(0.35, 0, 0))
    cam("6a", (0.85, -0.05, 1.38), (0.08, -0.33, 0.6), 38, keys_loc=[(1.0, (0.75, -0.15, 1.2))], dof=(stabilo, 2.5), goyang=0.0008)
