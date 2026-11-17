"""Set B — loket bioskop malam (1b). Satuan meter, skala tokoh rig.

Kaca loket di y = 0 (lobi −Y, bilik kasir +Y). Kertas A4 peringatan ditempel selotip di sisi luar kaca (x 0,28). Di balik kaca:
kasir duduk (buram, DOF), monitor, mesin popcorn & papan menu polos di dinding belakang bilik. Tangan pengunjung membawa ember
popcorn lewat di depan kamera (hanya tangan + ember, tepi bawah bingkai). Tanpa nama/logo bioskop atau film.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}; TKH = {}
KERTAS = (0.28, -0.014, 1.33)


def bangun_dunia():
    Langit("#1a0f10", "#221416", "#120a0b", 0.25)
    karpet = mat_textured("karpet_bioskop", "#7a1c22", "#5f141a", "cloth", 10, rough=0.95)
    G(box("lantai_lobi", (8, 6, 0.1), (0, -3, -0.05), karpet, bevel=0))
    G(box("lantai_bilik", (8, 3, 0.1), (0, 1.5, -0.05), mat("lantai_bilik", "#3a3230", rough=0.8), bevel=0))
    dind = mat_textured("dinding_lobi", "#3b2a2c", "#33242a", "cloth", 3, rough=0.8)
    panel = mat_textured("panel_kayu", "#6a3f2a", "#57331f", "wood", 3, rough=0.5)
    # dinding depan bilik dengan bukaan kaca x −0,75…0,75, z 0,8…1,95
    G(box("dinding_bawah", (4.0, 0.2, 0.8), (0, 0, 0.4), panel, bevel=0.01), 0.008)
    G(box("dinding_kiri", (1.6, 0.2, 2.9), (-1.55, 0, 1.45), dind, bevel=0), 0.008)
    G(box("dinding_kanan", (1.6, 0.2, 2.9), (1.55, 0, 1.45), dind, bevel=0), 0.008)
    G(box("dinding_atas", (1.5, 0.2, 0.95), (0, 0, 2.425), dind, bevel=0), 0.008)
    G(box("ambang_meja", (1.7, 0.36, 0.05), (0, -0.12, 0.8), mat("marmer_meja", "#d9d2c8", rough=0.2), bevel=0.01), 0.006)
    alu = mat("aluminium", "#a9adb3", rough=0.3, metal=0.8)
    for x in (-0.76, 0.76): G(box("mulion", (0.05, 0.06, 1.15), (x, 0, 1.375), alu, bevel=0.005), 0.005)
    for z in (0.82, 1.94): G(box("transom", (1.56, 0.06, 0.04), (0, 0, z), alu, bevel=0.005), 0.005)
    kaca = mat_alpha("kaca_loket", "#dfeef2", 0.1, rough=0.03)
    box("kaca_loket", (1.5, 0.012, 1.1), (0, 0, 1.38), kaca, bevel=0)
    # lubang bicara (cincin + titik-titik) dan celah uang di bawah
    torus("lubang_bicara", 0.07, 0.008, (-0.38, -0.008, 1.3), alu, rot=(math.pi / 2, 0, 0))
    for i in range(3):
        for j in range(3):
            if (i - 1) ** 2 + (j - 1) ** 2 <= 2:
                cyl("titik_bicara", 0.009, 0.014, (-0.38 + (i - 1) * 0.03, -0.004, 1.3 + (j - 1) * 0.03), mat("lubang", "#141414"), rot=(math.pi / 2, 0, 0), bevel=0)
    G(box("celah_uang", (0.36, 0.08, 0.05), (-0.2, 0.0, 0.84), mat("celah_uang", "#2a2a2c", rough=0.5), bevel=0.01), 0.005)
    # kertas peringatan + selotip
    kertas = bidang("kertas_peringatan", 0.27, 0.382, KERTAS, mat_gambar("img_kertas_bioskop", tekstur("kertas_bioskop.png"), emit=0.12, rough=0.8))
    kertas.rotation_euler = (0, 0.012, 0)
    sel = mat_alpha("selotip", "#f4f0dc", 0.45, rough=0.2)
    for sx in (-1, 1):
        for sz in (-1, 1):
            bidang("selotip", 0.07, 0.022, (KERTAS[0] + sx * 0.128, KERTAS[1] - 0.001, KERTAS[2] + sz * 0.185), sel, rot=(0, sx * sz * 0.75, 0))
    # papan lampu di atas loket (polos, tanpa tulisan)
    G(box("papan_atas", (1.6, 0.12, 0.32), (0, -0.14, 2.15), mat("papan_atas", "#e8b33c", emit="#ffcf6a", strength=1.2), bevel=0.02), 0.008)
    # bilik kasir: meja dalam, monitor, printer tiket, mesin popcorn, papan menu polos, lampu hangat
    G(box("meja_dalam", (1.6, 0.6, 0.06), (0, 0.35, 0.78), mat("meja_dalam", "#cfc6b8", rough=0.4), bevel=0.01), 0.006)
    G(box("meja_dalam_badan", (1.6, 0.4, 0.75), (0, 0.32, 0.375), panel, bevel=0.01), 0.006)
    mon = empty("monitor_kasir", (-0.05, 0.4, 0.81)); mon.rotation_euler = (0, 0, 0.6)
    G(box("monitor_kaki", (0.06, 0.06, 0.2), (0, 0, 0.1), mat("hitam", "#1a1a1c", rough=0.4), parent=mon, bevel=0.01), 0.004)
    G(box("monitor_layar", (0.42, 0.04, 0.28), (0, 0, 0.32), mat("hitam", "#1a1a1c"), parent=mon, bevel=0.01), 0.004)
    box("monitor_cahaya", (0.38, 0.005, 0.24), (0, 0.022, 0.32), mat("layar_kasir", "#bcd6ff", emit="#bcd6ff", strength=2.0), parent=mon, bevel=0)
    G(box("printer_tiket", (0.2, 0.25, 0.14), (-0.45, 0.35, 0.88), mat("printer", "#2a2c30", rough=0.4), bevel=0.02), 0.004)
    G(box("dinding_bilik", (4, 0.1, 2.9), (0, 2.1, 1.45), mat("dinding_bilik", "#4a2f2a", rough=0.8), bevel=0))
    pc = empty("mesin_popcorn", (0.55, 1.7, 0.9))
    G(box("popcorn_meja", (0.9, 0.5, 0.9), (0, 0, -0.45), mat("popcorn_meja", "#7a1c22", rough=0.5), parent=pc, bevel=0.02), 0.006)
    G(box("popcorn_kotak", (0.6, 0.4, 0.62), (0, 0, 0.31), mat_alpha("kaca_popcorn", "#fff6dc", 0.25), parent=pc, bevel=0.01), 0.006)
    G(box("popcorn_atap", (0.66, 0.46, 0.08), (0, 0, 0.66), mat("popcorn_merah", "#c8261d", rough=0.4), parent=pc, bevel=0.02), 0.006)
    rr = random.Random(5); jag = mat("jagung", "#f6e3a6", emit="#ffd98a", strength=0.6, rough=0.8)
    for i in range(70):
        sphere("popcorn_isi", 0.028, (rr.uniform(-0.26, 0.26), rr.uniform(-0.16, 0.16), rr.uniform(0.02, 0.2)), jag, seg=8, parent=pc)
    lampu("popcorn_lampu", "POINT", 25, "#ffd08a", (0.55, 1.7, 1.5), ukuran=0.1)
    for i, (x, c) in enumerate(((0.1, "#2a4a7a"), (0.75, "#5a2a6a"), (1.4, "#2a5a4a"))):
        box("papan_menu", (0.6, 0.03, 0.42), (x, 2.04, 1.95), mat(f"menu{i}", c, emit=c, strength=0.8), bevel=0.01)
    lampu("bilik_lampu", "AREA", 90, "#ffd9a8", (0, 1.0, 2.6), ukuran=1.5)
    # lobi: lampu sorot di atas loket, isi merah redup, poster di dinding samping (buram)
    ls = lampu("sorot_loket", "SPOT", 140, "#ffe2b8", (0.2, -1.2, 2.8)); arahkan(ls, KERTAS); ls.data.spot_size = 0.9; ls.data.spot_blend = 0.6
    lampu("isi_lobi", "AREA", 60, "#c86a5a", (0, -2.2, 2.6), ukuran=3.0)
    for i, x in enumerate((-1.25, 1.25)):
        bidang(f"poster_samping{i}", 0.62, 0.9, (x, -0.11, 1.45), mat_gambar(f"img_poster{i}", tekstur(f"poster{i}.png"), emit=0.5))
        G(box("bingkai_poster", (0.68, 0.03, 0.96), (x, -0.1, 1.45), mat("bingkai_poster", "#1a1214", rough=0.4), bevel=0.01), 0.004)


def bangun_tokoh():
    TKH["kasir"] = Q = T("Kasir", (-0.42, 1.12, 0), 0.0, kulit="#a8714a", baju="#7a1c22", celana="#2c2c34", rambut="#141210",
                        gaya_rambut="bun", seed=41)
    seketika(Q, F0, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=0.14, shL=(-0.5, 0.1, 0), elL=0.7,
             shR=(-0.5, 0.1, 0), elR=0.7, neck=(0.25, 0, -0.35))
    G(cyl("kursi_kasir", 0.2, 0.06, (-0.42, 1.12, 0.5), mat("kursi", "#2a2a2c", rough=0.5), bevel=0.01), 0.006)
    cyl("kursi_tiang", 0.03, 0.47, (-0.42, 1.12, 0.24), mat("kursi", "#2a2a2c"), bevel=0)
    ekspresi_seketika(Q, F0, "fokus")
    # tangan pengunjung + ember popcorn (benda sendiri; lengan baju keluar dari tepi bawah bingkai)
    h = empty("tangan_popcorn", (-0.45, -0.52, 1.1)); OBJ["tangan"] = h
    em = mat_textured("ember", "#c8261d", "#f4f1ea", "brick", 10, rough=0.5)
    G(cyl("ember", 0.085, 0.2, (0, 0, 0), em, r2=0.11, parent=h, bevel=0.005), 0.006)
    rr = random.Random(9); jag = mat("jagung_e", "#f6e3a6", rough=0.8)
    for i in range(26):
        a_ = rr.uniform(0, 2 * math.pi); r_ = rr.uniform(0, 0.09)
        sphere("popcorn_e", 0.026, (r_ * math.cos(a_), r_ * math.sin(a_), 0.1 + rr.uniform(0, 0.05)), jag, seg=8, parent=h)
    sk = mat("kulit_#e0b08c", "#e0b08c", rough=0.55)
    G(sphere("tangan_e", 0.07, (0.0, -0.1, -0.02), sk, scale=(0.75, 0.62, 1.0), parent=h), 0.008)
    G(rod("lengan_e", (0.03, -0.12, -0.08), (0.18, -0.25, -0.75), 0.06, mat("baju_e", "#2f8f6f", rough=0.8), parent=h, seg=16), 0.008)


def bangun_shot():
    a, b, _ = RANGE["1b"]
    lihat(TKH["kasir"], a + 4, yaw=-0.25, pitch=0.3, dur=10)
    h = OBJ["tangan"]
    kunci(h, "location", [(1, (-0.42, -0.62, 1.05)), (a + 3, (-0.42, -0.62, 1.05)), (b - 2, (0.55, -0.6, 1.07))], interp="LINEAR")   # lewat ±0,9 dtk di bingkai
    kunci(h, "rotation_euler", [(a + 5, (0.0, 0, 0.0)), (a + 14, (0.03, 0, -0.04)), (b - 2, (0.0, 0, 0.02))])
    cam("1b", (0.02, -1.22, 1.42), (0.1, 0.0, 1.34), 38, keys_loc=[(1.0, (0.1, -1.2, 1.42))], keys_tgt=[(1.0, (0.18, 0.0, 1.34))],
        dof=(bpy.data.objects["kertas_peringatan"], 4.0))


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
