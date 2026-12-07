"""Set E — inkues ulang, Warrington 2016 (4b ruang sidang, 4c tangga gedung). Ruang sidang kayu: bangku juri, meja koroner, map;
juri berdiri, koroner membaca; tangan keluarga saling menggenggam (tangan saja). Luar: tangga gedung bata-batu, keluarga
mengangkat syal merah & foto berbingkai (buram), dari belakang/samping; kamera wartawan berkilat."""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.38, hangat=0.08, hidup=0.25)
KULIT = ["#e9cdb4", "#dcb89c", "#f2dcc8", "#c9a283", "#8a5a3c"]


def bangun():
    rr = random.Random(16)
    L = Langit("#d4d7db", "#c0c6ce", "#a4aeba", 1.3)
    kayu = mat_textured("kayu_sidang", "#7a5432", "#4a301c", "wood", 3, rough=0.45)
    karpet = mat_textured("karpet_sidang", "#3a4a6a", "#2a3650", "cloth", 8)
    # ---------------- E-sidang (pusat 0,0): lantai, dinding panel kayu, bangku juri kanan, meja koroner di depan
    box("lantai_sidang", (14, 12, 0.1), (0, 0, -0.05), karpet, bevel=0)
    box("plafon_sidang", (14, 12, 0.1), (0, 0, 4.25), mat("plafon_sidang", "#efe8da"), bevel=0)
    for (sx, sy, w, d) in ((0, 6, 14, 0.2), (-7, 0, 0.2, 12), (7, 0, 0.2, 12)):
        box(f"dinding_s{sx}{sy}", (w, d, 4.2), (sx, sy, 2.1), mat("plester_sidang", "#e6dfd0"), bevel=0)
        box(f"panel_s{sx}{sy}", (w + 0.02 if w > 1 else 0.24, d + 0.02 if d > 1 else 0.24, 1.6), (sx, sy, 0.8), kayu, bevel=0)
    G(box("meja_koroner", (3.0, 0.9, 1.1), (0, 4.6, 0.55), kayu, bevel=0.02), 0.006)
    G(box("podium_koroner", (3.4, 1.4, 0.4), (0, 5.0, 0.2), kayu, bevel=0.02), 0.006)
    G(box("kursi_koroner", (0.7, 0.6, 1.4), (0, 5.6, 1.1), mat("kulit_hijau", "#2e4a3a", rough=0.4), bevel=0.06), 0.006)
    box("lambang_kosong", (0.9, 0.05, 0.9), (0, 5.88, 2.9), mat("kayu_gelap", "#3a2414"), bevel=0.02)
    kor = T("Koroner", (0, 5.25, 0.4), 0.0, baju="#2a2c34", celana="#2a2c34", kulit="#e9cdb4", gaya_rambut="side", rambut="#9a9a9a")
    seketika(kor, 1, hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.03, shL=(-0.9, 0.1, 0), elL=1.0, shR=(-0.9, -0.1, 0),
             elR=1.0)
    map_ = box("map_koroner", (0.35, 0.25, 0.02), (0, 4.45, 1.2), mat("map_krem", "#e8dcc0"), rot=(math.radians(-50), 0, 0), bevel=0.003)
    # bangku juri (dua baris) di sisi kanan, juri berdiri
    for r in range(2):
        G(box(f"juri_dinding{r}", (0.3, 5.0, 0.75), (4.4 + r * 1.0, 1.0, 0.375 + r * 0.3), kayu, bevel=0.02), 0.006)
        box(f"juri_lantai{r}", (1.0, 5.0, 0.3 * r + 0.01), (4.9 + r * 1.0, 1.0, 0.15 * r), kayu, bevel=0)
    juri = []
    for k in range(11):
        r = k // 6; y = -1.2 + (k % 6) * 0.85
        P_ = T(f"Juri{k}", (5.0 + r * 1.0, y, 0.3 * r), -math.pi / 2, baju=rr.choice(["#3a4a5e", "#5a3a3a", "#e8e4da", "#2a2c34", "#6a7a5a"]),
               kulit=rr.choice(KULIT), gaya_rambut=rr.choice(["short", "side", "bun"]), rambut=rr.choice(["#1b1b1b", "#5a3a22", "#9a8a6a"]))
        juri.append(P_)
    # bangku keluarga (belakang), tangan saling menggenggam
    for r in range(3):
        G(box(f"bangku_kel{r}", (6.0, 0.5, 0.45), (-1.0, -2.5 - r * 1.1, 0.22), kayu, bevel=0.02), 0.006)
        G(box(f"sandaran_kel{r}", (6.0, 0.08, 0.5), (-1.0, -2.78 - r * 1.1, 0.7), kayu, bevel=0.01), 0.004)
    for k in range(7):
        P_ = T(f"Kel{k}", (-3.2 + k * 0.75, -2.6, 0.0), math.pi, baju=rr.choice(["#2a2c34", "#4a4a52", "#5a3a3a", "#1c2333"]), kulit=rr.choice(KULIT[:4]))
        seketika(P_, 1, hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.02)
    tk = PK.tangan("tangan_k1", (0.03, -2.3, 0.62), rot=(0, 0.1, 0.0), kulit="#e9cdb4", lengan="#2a2c34")
    tk2 = PK.tangan("tangan_k2", (0.33, -2.3, 0.63), rot=(0, 0.1, math.pi), kulit="#dcb89c", lengan="#5a3a3a", jempol_y=-1)
    if "4b" in SET_SHOTS:
        a, b, _ = RANGE["4b"]; ft = K("4b", "tidak bersalah")
        for k, P_ in enumerate(juri):
            seketika(P_, 1, hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.02)
            pose(P_, a + 6 + k * 2, dur=14, overshoot=0.05, hipL=(0, 0, 0), knL=0, hipR=(0, 0, 0), knR=0, tinggi=0.0)
        PK.jari_pose(tk, a, (0.2, 0.2, 0.2, 0.2), dur=1); PK.jari_pose(tk2, a, (0.2, 0.2, 0.2, 0.2), dur=1)
        PK.jari_pose(tk, ft, (0.9, 0.9, 0.9, 0.9), dur=10); PK.jari_pose(tk2, ft, (0.9, 0.9, 0.9, 0.9), dur=10)
        PK.gerak(tk2["root"], [(ft - 10, (0.38, -2.3, 0.63)), (ft + 4, (0.24, -2.3, 0.63))])
        ekspresi(kor, a + 20, "fokus")
    for i, x in enumerate((-4.5, 0, 4.5)):
        L_ = lampu(f"lampu_sidang{i}", "AREA", 260, "#ffd9a0", (x, 0, 4.0), ukuran=2.0)
    for i, x in enumerate((-4.5, 0, 4.5)):
        cyl(f"lampu_gantung{i}", 0.35, 0.25, (x, 0, 3.6), mat("kap_lampu", "#f4e8c8", emit="#ffe0a8", strength=4.0), bevel=0.02)
    # ---------------- E-luar (x 60): tangga batu gedung, kolom, keluarga syal & foto, wartawan
    X = 60.0
    batu = mat_foto("batu_gedung", "Plaster007", 0.5, tint="#c9c0b0", tint_kuat=0.5, kotor=0.1)
    for k in range(8):
        box(f"tangga{k}", (16, 0.4, 0.17), (X, 4.0 + k * 0.4, 0.085 + k * 0.17), batu, bevel=0.01)
    box("gedung_luar", (30, 12, 14), (X, 13.4, 7.0), PR.BATA(), bevel=0)
    for k in range(6):
        G(cyl(f"kolom_gedung{k}", 0.45, 7.0, (X - 6.5 + k * 2.6, 7.6, 4.85), batu, seg=24), 0.008)
    G(box("pedimen", (17, 1.6, 1.2), (X, 7.4, 8.9), batu, bevel=0.03), 0.008)
    G(box("pintu_gedung", (2.4, 0.2, 3.2), (X, 7.35, 2.96), mat("pintu_kayu", "#3a2414", rough=0.4), bevel=0.02), 0.006)
    box("trotoar_luar", (40, 20, 0.1), (X, -6, -0.05), mat("trotoar", "#8e8a84", rough=0.85), bevel=0)
    kel = []
    for k in range(9):
        x = X - 4.0 + k * 1.0 + rr.uniform(-0.2, 0.2); y = 5.5 + (k % 3) * 0.45; z = 0.17 * (round((y - 4.0) / 0.4) + 1)
        P_ = T(f"KelLuar{k}", (x, y, z), math.pi + rr.uniform(-0.4, 0.4), baju=rr.choice(["#2a2c34", "#3a4a5e", "#5a3a3a", "#c8202a"]),
               kulit=rr.choice(KULIT[:4]), gaya_rambut=rr.choice(["short", "side", "bun"]))
        kel.append(P_)
        if k % 3 == 0:
            PR.bendera_kain(f"syal_angkat{k}", 1.3, 0.2, (0, 0, 0), "#c8202a", kuat=0.03, garis="#f2f2ee", parent=P_["root"]).location = (0, -0.25, 2.25)
        elif k % 3 == 1:
            fr = empty(f"bingkai{k}", (0, -0.35, 1.45), P_["root"])
            G(box(f"bingkai_k{k}", (0.32, 0.03, 0.4), (0, 0, 0), mat("bingkai_kayu", "#4a301c"), parent=fr, bevel=0.01), 0.003)
            box(f"foto_buram{k}", (0.26, 0.035, 0.33), (0, 0.0, 0), mat("foto_buram", "#b8a890", rough=0.8), parent=fr, bevel=0)
    if "4c" in SET_SHOTS:
        a, b, _ = RANGE["4c"]
        for k, P_ in enumerate(kel):
            if k % 3 == 0: pose(P_, a + k, dur=10, shL=(-2.8, 0.35, 0), elL=0.2, shR=(-2.8, 0.35, 0), elR=0.2)
            elif k % 3 == 1: pose(P_, a + k, dur=10, shL=(-1.6, -0.15, 0), elL=0.5, shR=(-1.6, -0.15, 0), elR=0.5)
            else: pose(P_, a + k, dur=10, shR=(-2.9, 0.2, 0), elR=0.1)
        for k in range(4):
            fx = X - 6 + k * 3.5
            lm = lampu(f"kilat{k}", "POINT", 0, "#ffffff", (fx, 0.2, 1.8)); lm.data.shadow_soft_size = 0.05
            for j, f in enumerate((a + 12 + k * 17, a + 50 + k * 9)):
                for ff, e in ((f - 1, 0), (f, 4000), (f + 2, 0)):
                    lm.data.energy = e; lm.data.keyframe_insert("energy", frame=ff)
        for k in range(3):
            w = T(f"Wartawan{k}", (X - 5 + k * 5, 0.8 + k * 0.3, 0), math.pi, baju=rr.choice(["#4a4a52", "#6a5a48"]), kulit=rr.choice(KULIT))
            pose(w, a, dur=2, overshoot=0, shL=(-1.6, -0.3, 0), elL=1.4, shR=(-1.6, 0.3, 0), elR=1.4)
            G(box(f"kamera_w{k}", (0.16, 0.12, 0.12), (0, -0.4, 1.55), mat("kamera_hitam", "#151515", rough=0.3), parent=w["root"], bevel=0.01), 0.002)
            G(box(f"mik{k}", (0.05, 0.05, 0.25), (0.35, -0.6, 1.3), mat("mik_hitam", "#222222", rough=0.4), parent=w["root"], bevel=0.01), 0.002)
    sun = matahari("matahari_e", 2.6, "#f0f2f6", (math.radians(40), 0, math.radians(160)), sudut=0.3)
    # ---------------- kamera
    cam("4b", (-4.5, -1.0, 2.3), (4.5, 1.0, 1.5), 35, keys_loc=[(0.6, (-3.5, -0.6, 1.55)), (1.0, (0.45, -1.5, 0.98))],
        keys_tgt=[(0.6, (4.5, 1.0, 1.4)), (1.0, (0.18, -2.3, 0.65))], goyang=0.001)
    cam("4c", (X + 1.5, -4.0, 0.8), (X, 5.5, 2.4), 32, keys_loc=[(1.0, (X + 1.3, -3.4, 1.6))], goyang=0.0015)
