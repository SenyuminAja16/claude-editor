"""Set M — kantor badan penerbangan Eropa, siang kelabu berhujan (6b), dan close-up kalender meja (6d, M-kalender: 2016 → 2026 → MEI)."""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.42, hangat=-0.02)


def bangun():
    rr = random.Random(27)
    Langit("#b8c0c8", "#9aa4b0", "#7a8490", 0.6)
    box("lantai", (12, 12, 0.1), (0, 0, -0.05), mat_textured("karpet_kantor", "#5a6068", "#4e545c", "cloth", 20, rough=0.95), bevel=0)
    box("dinding_jdl", (12, 0.1, 3.2), (0, -3.0, 1.6), mat("jdl_kantor", "#000000", emit="#c8d0dc", strength=1.6), bevel=0)
    for k in range(7): box(f"tiang_jdl{k}", (0.1, 0.14, 3.2), (-4.5 + k * 1.5, -2.95, 1.6), mat("tiang_jdl", "#3a3e44", metal=0.5), bevel=0)
    # tetes hujan di kaca: bola kecil bening
    kaca_hujan = mat_alpha("tetes", "#dfe6ee", 0.5)
    for k in range(260): sphere(f"tetes{k}", rr.uniform(0.006, 0.014), (rr.uniform(-4, 4), -2.93, rr.uniform(0.6, 3.0)), kaca_hujan, scale=(1, 0.4, 1.6), seg=6)
    lj = lampu("siang_kelabu", "AREA", 400, "#c8d4e4", (0, -2.7, 1.8), ukuran=6); arahkan(lj, (0, 0, 0.8))
    box("plafon", (12, 12, 0.08), (0, 0, 3.2), mat("plafon_k", "#e8eaec"), bevel=0)
    for x in (-2, 0, 2): box(f"neon{x}", (0.6, 0.6, 0.03), (x, 0, 3.15), mat("neon_kt", "#ffffff", emit="#f4f6ff", strength=3.0), bevel=0)
    # meja + monitor dokumen + staf
    meja = mat("meja_putih", "#e8e6e0", rough=0.4)
    box("meja", (1.6, 0.8, 0.04), (0, -1.6, 0.5), meja, bevel=0.01)
    box("monitor", (0.62, 0.04, 0.38), (0.1, -1.85, 0.82), mat("monitor", "#1e2024", rough=0.3), bevel=0.01)
    rod("monitor_kaki", (0.1, -1.86, 0.52), (0.1, -1.86, 0.65), 0.02, mat("monitor", "#1e2024"))
    bidang("layar", 0.58, 0.34, (0.1, -1.828, 0.82), mat_gambar("layar_dok_m", tekstur("layar_dok.png"), emit=1.5), rot=(0, 0, math.pi))
    box("keyboard", (0.4, 0.14, 0.015), (0.05, -1.45, 0.53), mat("kb", "#2a2c30"), bevel=0.004)
    lm = lampu("lampu_meja_k", "SPOT", 40, "#ffe2b0", (-0.6, -1.7, 1.0), ukuran=0.05); lm.data.spot_size = 1.2; arahkan(lm, (-0.2, -1.5, 0.5))
    staf = T("Staf", (0.05, -1.0, 0), 0.0, kulit="#e2bc98", baju="#3a4a6a", gaya_rambut="bun", rambut="#6a4a30")
    __import__("pesawat").duduk(staf, 1, shL=(-1.1, 0.1, 0), elL=1.3, shR=(-1.1, -0.1, 0), elR=1.3)
    G(box("kursi_kantor", (0.5, 0.48, 0.08), (0.05, -0.95, 0.27), mat("kursi_kantor", "#2a2e36", rough=0.6), bevel=0.03), 0.004)
    G(box("kursi_kantor_s", (0.48, 0.08, 0.6), (0.05, -0.68, 0.62), mat("kursi_kantor", "#2a2e36", rough=0.6), bevel=0.04), 0.004)
    for k in range(4):   # rak map di kiri
        box(f"rak{k}", (0.9, 0.35, 0.03), (-2.2, -2.6, 0.4 + k * 0.45), mat("rak", "#c8c4bc"), bevel=0.005)
        for j in range(6): box(f"map{k}{j}", (0.08, 0.28, 0.32), (-2.55 + j * 0.13, -2.6, 0.58 + k * 0.45), mat(f"mapk{j % 3}", ("#3a5a8a", "#8a3a3a", "#c8a83a")[j % 3]), bevel=0.004)
    # papan bukti (gabus + kertas tersemat + benang merah), kerai, tumpukan berkas, cangkir kopi, lampu meja, tanaman, papan nama staf
    gabus = mat_textured("gabus", "#b08a5a", "#9a7448", "cloth", 40, rough=0.95)
    G(box("papan_bukti", (1.3, 0.04, 0.85), (-0.95, -2.85, 1.6), gabus, bevel=0.01), 0.004)
    G(box("bingkai_bukti", (1.36, 0.03, 0.91), (-0.95, -2.87, 1.6), mat("bingkai_al", "#a8aeb4", metal=0.7, rough=0.35), bevel=0.005), 0.003)
    titik = []
    for k in range(9):
        x = -1.38 + (k % 3) * 0.43 + rr.uniform(-0.06, 0.06); z = 1.86 - (k // 3) * 0.27 + rr.uniform(-0.04, 0.04)
        w, h = rr.choice([(0.18, 0.24), (0.21, 0.15), (0.15, 0.15)])
        box(f"kertas_b{k}", (w, 0.004, h), (x, -2.825, z), mat(f"kertas_b{k % 3}", ("#f4f2ea", "#e8eef4", "#f4ecc8")[k % 3], rough=0.7), rot=(0, rr.uniform(-0.08, 0.08), 0), bevel=0)
        for j in range(4):
            box(f"baris_b{k}{j}", (w * 0.7, 0.002, 0.008), (x, -2.822, z + h * 0.3 - j * h * 0.18), mat("baris_tulisan", "#8a9098"), bevel=0)
        sphere(f"pin_b{k}", 0.012, (x, -2.815, z + h / 2 - 0.02), mat("pin_merah", "#d0302a", rough=0.3), seg=8); titik.append((x, -2.812, z + h / 2 - 0.02))
    for (p, q) in ((0, 4), (4, 8), (1, 4), (4, 6)):
        rod(f"benang{p}{q}", titik[p], titik[q], 0.0025, mat("benang", "#c0201a"))
    for k in range(18):                                    # kerai horizontal di jendela kiri (garis cahaya)
        box(f"kerai{k}", (2.6, 0.05, 0.012), (-2.2, -2.88, 1.2 + k * 0.1), mat("kerai_k", "#e4e6e8", rough=0.5), rot=(0.6, 0, 0), bevel=0)
    for k in range(5):
        box(f"berkas{k}", (0.24, 0.32, 0.03), (0.55, -1.55, 0.535 + k * 0.03), mat(f"berkas{k % 2}", ("#e8d8a8", "#c8d8e8")[k % 2], rough=0.6), rot=(0, 0, rr.uniform(-0.1, 0.1)), bevel=0.003)
    G(cyl("cangkir_kopi", 0.04, 0.09, (-0.15, -1.75, 0.565), mat("cangkir_putih_k", "#f4f2ee", rough=0.3), seg=18), 0.002)
    cyl("kopi", 0.036, 0.005, (-0.15, -1.75, 0.607), mat("kopi", "#3a2014", rough=0.1), seg=18, bevel=0)
    torus("pegangan_cangkir", 0.022, 0.006, (-0.105, -1.75, 0.565), mat("cangkir_putih_k", "#f4f2ee"), rot=(math.pi / 2, 0, 0), seg=14)
    G(cyl("lampu_meja_kaki", 0.06, 0.02, (-0.6, -1.85, 0.53), mat("lampu_hitam", "#2a2c30", metal=0.5), seg=18), 0.002)
    rod("lampu_meja_lengan", (-0.6, -1.85, 0.54), (-0.58, -1.75, 0.95), 0.008, mat("lampu_hitam", "#2a2c30"))
    G(cyl("lampu_meja_tudung", 0.07, 0.1, (-0.58, -1.72, 0.97), mat("lampu_hitam", "#2a2c30"), r2=0.04, rot=(0.7, 0, 0), seg=18), 0.002)
    G(cyl("pot_k", 0.12, 0.3, (2.6, -2.4, 0.15), mat("pot_k", "#e8e4dc", rough=0.4), seg=20), 0.003)
    for k in range(9):
        sphere(f"daun_k{k}", 0.14, (2.6 + math.cos(k * 0.8) * 0.12, -2.4 + math.sin(k * 0.8) * 0.12, 0.42 + (k % 4) * 0.12), mat("daun_k", "#3a7a42", rough=0.6), scale=(1, 0.4, 1.6), seg=10)
    for k in range(3):                                     # tumpukan map di lantai
        box(f"kardus{k}", (0.45, 0.35, 0.3), (-2.5 + k * 0.05, -1.6 + k * 0.4, 0.15), mat_textured("kardus", "#b89060", "#a88050", "cloth", 18, rough=0.9), rot=(0, 0, k * 0.2), bevel=0.01)
    # partisi kaca berembun (lapisan depan 6b)
    kaca = mat_alpha("partisi", "#e8eef4", 0.12, rough=0.12)
    rim = lampu("isi_staf", "AREA", 90, "#ffe2c0", (0.9, 0.2, 2.2), ukuran=1.2); arahkan(rim, (0.05, -1.0, 0.9))
    box("partisi", (2.4, 0.02, 1.6), (1.4, 0.4, 0.8), kaca, bevel=0)
    box("partisi_rangka", (2.4, 0.04, 0.04), (1.4, 0.4, 1.6), mat("rangka_p", "#8a9098", metal=0.6), bevel=0)
    # kalender meja (6d): tiga halaman bertumpuk bergantian
    kz = 0.52
    G(box("kal_dudukan", (0.22, 0.12, 0.02), (-0.5, -1.55, kz + 0.01), mat("kal_dd", "#2a2a2c"), bevel=0.004), 0.002)
    tampil = {}
    a6, b6, _ = RANGE.get("6d", (0, 0, 0)) if "6d" in RANGE else (0, 0, 0)
    for k, g in enumerate(("kal_2016.png", "kal_2026.png", "kal_mei.png")):
        ob = bidang(f"kal{k}", 0.2, 0.233, (-0.5, -1.55 + 0.002 * k, kz + 0.135), mat_gambar(f"kal_m{k}", tekstur(g), rough=0.6), rot=(-0.25, 0, math.pi))
        tampil[g] = ob
    if "6d" in SET_SHOTS:
        a, b, _ = RANGE["6d"]
        jadwal = {"kal_2016.png": (a, a + 30), "kal_2026.png": (a + 30, a + 60), "kal_mei.png": (a + 60, b + 1)}
        for g, (f0, f1) in jadwal.items():
            ob = tampil[g]
            ob.hide_render = True; ob.keyframe_insert("hide_render", frame=a - 1)
            ob.hide_render = False; ob.keyframe_insert("hide_render", frame=f0)
            ob.hide_render = True; ob.keyframe_insert("hide_render", frame=f1)
        dok = box("dok_baru", (0.21, 0.297, 0.004), (-0.15, -1.2, kz + 0.002), mat("dok_baru", "#f6f6f2"), bevel=0.001)
        dok.hide_render = True; dok.keyframe_insert("hide_render", frame=1)
        dok.hide_render = False; dok.keyframe_insert("hide_render", frame=a + 79)
        kunci(dok, "location", [(a + 80, (-0.15, -1.1, kz + 0.15)), (a + 100, (-0.2, -1.5, kz + 0.002))])
        per_shot(lj.data, "energy", {"6d": 400}, bawaan=400)
        kunci(lj.data, "energy", [(a + 60, 400), (b, 900)])
        kunci(lj.data, "color", [(a + 60, tuple(lin("#c8d4e4"))), (b, tuple(lin("#fff0d8")))])
    tampak_shot(staf["root"], ["6b"])
    if "6b" in SET_SHOTS:
        a, b, _ = RANGE["6b"]
        for f in range(a, b, 8):
            pose(staf, f, dur=4, elL=1.2 + 0.1 * (f // 8 % 2), elR=1.35 - 0.1 * (f // 8 % 2))
    cam("6b", (1.6, 1.4, 1.25), (0.0, -1.6, 0.8), 35, keys_loc=[(1.0, (0.8, 1.4, 1.25))], dof=(staf["head"], 2.6), goyang=0.0012)
    cam("6d", (-0.5, -1.02, 0.78), (-0.5, -1.55, 0.64), 50, dof=(tampil["kal_mei.png"], 0.5), goyang=0.0006)
