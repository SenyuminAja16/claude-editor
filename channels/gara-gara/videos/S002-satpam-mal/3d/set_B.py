"""Set B — Jalan Legian, Kuta, malam 12 Oktober 2002 (3a, 3b, 3c). Satuan meter.

Jalan sempit sepanjang +Y (x −3…3), deretan bar & toko dua lantai di kedua sisi, papan neon tanpa nama (gelas, ombak, bintang),
kabel listrik melintang, motor terparkir, turis berjalan. Bar fiktif yang meledak di kiri (x −4,5, y 16): satu bar, bukan dua lokasi
nyata (storyboard: disederhanakan, tanpa nama Sari Club/Paddy's). Ledakan tepat kata "meledak" (13,44 dtk).
Batas pemilik: tanpa tubuh/luka; tidak ada orang di dekat bar saat ledakan; 3c hanya siluet berlari menjauh dari jauh.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.55, bloom_ambang=1.0)
OBJ = {}; TKH = {}
BAR = Vector((-4.6, 16.0, 0.0))                     # depan bar yang meledak
NEON = ["#ff3b8a", "#38d4ff", "#ffd23a", "#7dff6a", "#c56bff", "#ff7a2a"]


def deret(sisi, rr):
    """Deretan bangunan dua lantai di sisi x (−1 kiri, +1 kanan) dari y −6 sampai 60."""
    y = -6.0; i = 0
    dinding = ["#e9d9bf", "#d7c3a3", "#f0e6d2", "#c9b089", "#e2cfa9", "#bfa98a"]
    while y < 60:
        w = rr.uniform(5.0, 7.5); x0 = sisi * 3.2; d = 7.0; cx = x0 + sisi * d / 2; cy = y + w / 2
        h1 = 3.4; h2 = rr.uniform(2.6, 3.4)
        bar = (sisi < 0 and abs(cy - BAR.y) < 3.2)
        c = "#2a2230" if bar else dinding[i % len(dinding)]
        G(box(f"bgn{sisi}_{i}_bawah", (d, w - 0.1, 0.3), (cx, cy, h1 + 0.15), mat(f"lantai2_{i % 4}", "#8a6a4a", rough=0.8), bevel=0.02), 0.02)
        G(box(f"bgn{sisi}_{i}_atas", (d, w - 0.1, h2), (cx, cy, h1 + 0.3 + h2 / 2), mat(f"dinding_{c}", c, rough=0.85), bevel=0.04), 0.02)
        for sy in (-1, 1):
            G(box(f"bgn{sisi}_{i}_tiang", (0.3, 0.3, h1), (x0 + sisi * 0.15, cy + sy * (w / 2 - 0.25), h1 / 2), mat(f"dinding_{c}", c), bevel=0.02), 0.015)
        box(f"bgn{sisi}_{i}_dalam", (0.1, w - 0.6, h1), (x0 + sisi * 3.5, cy, h1 / 2), mat(f"dalam_{i % 3}", ("#ffcf8a", "#ffd9a8", "#ffe7c4")[i % 3],
            emit=("#ffcf8a", "#ffd9a8", "#ffe7c4")[i % 3], strength=1.2 if not bar else 3.0), bevel=0)
        # jendela lantai 2 (sebagian menyala)
        for k in range(2):
            jy = cy + (k - 0.5) * w * 0.45
            nyala = rr.random() < 0.6
            box(f"bgn{sisi}_{i}_jdl{k}", (0.05, 1.1, 1.2), (x0 - sisi * 0.03, jy, h1 + 0.3 + h2 * 0.55),
                mat("jdl_nyala" if nyala else "jdl_gelap", "#ffd9a0" if nyala else "#1e2230", emit="#ffc880" if nyala else None, strength=2.0), bevel=0)
        # tenda/kanopi depan
        G(box(f"bgn{sisi}_{i}_tenda", (1.4, w - 0.4, 0.12), (x0 - sisi * 0.6, cy, h1 - 0.15), mat(f"tenda_{i % 4}",
            ("#b8402f", "#2f6f8f", "#d9a43a", "#3f7a4a")[i % 4], rough=0.7), rot=(0, sisi * 0.25, 0), bevel=0.02), 0.012)
        # papan neon
        bentuk = ("gelas", "ombak", "bintang", "kotak")[(i + (sisi > 0)) % 4]
        warna = NEON[(i * 2 + (sisi > 0)) % len(NEON)]
        if bar: bentuk, warna = "gelas", "#ff3b8a"
        rz = -math.pi / 2 if sisi < 0 else math.pi / 2
        root, m = P.neon(f"neon{sisi}_{i}", bentuk, (x0 - sisi * 0.15, cy, h1 + 1.6), s=1.5 if not bar else 1.9, warna=warna, kuat=10, rotz=rz)
        if i % 2 == 0 and not bar:                              # papan neon menjorok tegak lurus jalan (terlihat dari ujung jalan)
            P.neon(f"neon_j{sisi}_{i}", ("bintang", "gelas", "ombak")[i % 3], (x0 - sisi * 0.9, cy - w * 0.3, h1 + 1.0), s=0.9,
                   warna=NEON[(i + 3) % len(NEON)], kuat=10, rotz=0.0)
        for k in range(int(w / 0.5)):                          # lampu hias berderet di bawah tenda
            sphere(f"lampu_hias{sisi}_{i}_{k}", 0.045, (x0 - sisi * 1.2, cy - w / 2 + 0.25 + k * 0.5, h1 - 0.42 - 0.08 * math.sin(k * 0.9)),
                   mat(f"hias_{k % 3}", ("#ffd27a", "#ff7ab0", "#7ad8ff")[k % 3], emit=("#ffd27a", "#ff7ab0", "#7ad8ff")[k % 3], strength=10), seg=8)
        lampu(f"neon_L{sisi}_{i}", "POINT", 120 if not bar else 250, warna, (x0 - sisi * 1.2, cy, h1 + 1.3), ukuran=0.6).data.use_shadow = False
        # lampu dalam bar menyinari jalan
        ld_ = lampu(f"dalam_L{sisi}_{i}", "AREA", 160 if not bar else 360, "#ffcf8a", (x0 + sisi * 0.5, cy, h1 - 0.3), ukuran=2.5)
        ld_.rotation_euler = (0, sisi * 1.2, 0); ld_.data.use_shadow = False
        if bar:
            OBJ["bar_neon"] = root
            for k in range(4):                                # meja & kursi bar (kosong)
                ty = cy - 1.8 + k * 1.2
                G(cyl(f"meja_bar{k}", 0.35, 0.05, (x0 + sisi * 1.6, ty, 0.95), mat("meja_bar", "#6a4a32", rough=0.6), bevel=0.01), 0.01)
                G(cyl(f"kaki_bar{k}", 0.04, 0.95, (x0 + sisi * 1.6, ty, 0.47), mat("besi_hitam", "#222222", rough=0.4, metal=0.6), bevel=0), 0.01)
            G(box("meja_panjang", (0.6, w - 1.0, 1.05), (x0 + sisi * 3.0, cy, 0.525), mat("meja_bar", "#6a4a32"), bevel=0.03), 0.012)
        y += w; i += 1


def bangun_dunia():
    rr = random.Random(12)
    L = Langit("#3a3058", "#1c2448", "#0a1028", 1.0); OBJ["langit"] = L
    matahari("bulan", 0.6, "#9fb4ff", (math.radians(50), 0, math.radians(30)), sudut=0.05)
    aspal = mat_textured("aspal_malam", "#3a3c40", "#2c2e32", "cloth", 3, rough=0.55)
    G(box("jalan", (6.4, 80, 0.1), (0, 25, -0.05), aspal, bevel=0))
    trotoar = mat("trotoar_kuta", "#8a8276", rough=0.8)
    for sx in (-1, 1): G(box("trotoar", (0.9, 80, 0.16), (sx * 3.05, 25, 0.08), trotoar, bevel=0.01), 0.012)
    box("got", (0.25, 80, 0.02), (-2.55, 25, 0.01), mat("got", "#1a1a1c"), bevel=0)
    deret(-1, rr); deret(1, rr)
    # tiang & kabel listrik melintang (melengkung)
    kabel = mat("kabel", "#121212", rough=0.6); tiang_m = mat("tiang_listrik", "#6a6a6a", rough=0.6)
    for k, y in enumerate((2.0, 13.0, 24.0, 35.0, 46.0)):
        for sx in (-1, 1):
            G(cyl(f"tiang{k}{sx}", 0.1, 7.5, (sx * 2.85, y, 3.75), tiang_m, bevel=0), 0.012)
        for j, z in enumerate((6.9, 6.5, 6.1)):
            pts = [Vector((-2.85 + 5.7 * t / 8, y + 0.3 * math.sin(t), z - 0.55 * math.sin(math.pi * t / 8))) for t in range(9)]
            for a_, b_ in zip(pts, pts[1:]): rod(f"kabel{k}{j}", tuple(a_), tuple(b_), 0.012, kabel)
        if k < 4:                                           # kabel sepanjang jalan
            for sx in (-1, 1):
                rod(f"kabel_sj{k}{sx}", (sx * 2.85, y, 6.9), (sx * 2.85, y + 11, 6.9), 0.012, kabel)
    # lampu jalan jingga
    for k, y in enumerate((7.0, 19.0, 31.0, 43.0)):
        sx = -1 if k % 2 else 1
        G(cyl(f"lampu_jalan{k}", 0.07, 5.5, (sx * 2.7, y, 2.75), tiang_m, bevel=0), 0.01)
        sphere(f"bola_lampu{k}", 0.18, (sx * 2.2, y, 5.4), mat("bola_lampu", "#ffcf80", emit="#ffb860", strength=18), seg=12)
        lampu(f"lampu_jalan_L{k}", "SPOT", 380, "#ffb468", (sx * 2.2, y, 5.3), ukuran=0.3).rotation_euler = (0, 0, 0)
    # motor terparkir di tepi jalan
    for i, y in enumerate((4.0, 5.1, 6.2, 21.5, 22.6, 27.0, 28.1)):
        sx = 1 if i % 3 else -1
        P.motor(f"motor_parkir{i}", (sx * (2.25 if sx > 0 else 2.5), y, 0.0), rotz=math.pi / 2 + sx * 1.2, warna=("#c43b3b", "#1f2328", "#2a62b5", "#e8e6e0")[i % 4])
    # motor yang lewat (3a)
    OBJ["motor_lewat"] = P.motor("motor_lewat", (1.0, -4.0, 0), rotz=math.pi / 2, warna="#d9a43a")
    # ujung jalan (latar 3a)
    G(box("ujung", (30, 2, 9), (0, 63, 4.5), mat("ujung", "#1a1c2a", rough=0.9), bevel=0))


TURIS = [("#f2c6a0", "#e2453a", "#c9a46a"), ("#e8b48c", "#3fb6d9", "#7a4e2a"), ("#f5d0b0", "#f2d14a", "#d8c08a"), ("#d9a07a", "#ffffff", "#3a2a1c"),
         ("#f2c6a0", "#2f8f6f", "#e0c070"), ("#8d5b3c", "#ff7aa8", "#141210"), ("#f0caa8", "#7a5ce0", "#a87040"), ("#e8b48c", "#f08a24", "#2a1c14"),
         ("#f5d0b0", "#4f7cac", "#e8d090"), ("#a8714a", "#e8e2d2", "#141210")]


def bangun_tokoh():
    rr = random.Random(21)
    a, b, _ = RANGE["3a"]
    for i, (kulit, baju, rambut) in enumerate(TURIS):
        arah = 1 if i % 2 else -1
        # lajur per arah (2026-11-15: dulu lajur acak → turis berpapasan saling tembus); x ≤ 0,3 menjauhi lajur motor (x 1,2)
        x = rr.choice((-0.1, 0.3) if arah > 0 else (-1.55, -1.2)) + rr.uniform(-0.1, 0.1)
        y0 = 5.0 + i * 2.6 + rr.uniform(-0.6, 0.6)
        Q = T(f"Turis{i}", (x, y0, 0), 0.0 if arah < 0 else math.pi, kulit=kulit, baju=baju, celana=rr.choice(("#d8c8a8", "#3a5a7a", "#6a7a4a", "#2c2c34")),
              rambut=rambut, gaya_rambut=("short", "bun", "side", "short")[i % 4], tinggi=rr.uniform(0.97, 1.07), seed=80 + i)
        ekspresi_seketika(Q, F0, "senyum")
        jalan(Q, F0, RANGE["3b"][0] + 20, (x, y0, 0), (x, y0 + arah * 3.2, 0), langkah=9)
        TKH[f"t{i}"] = Q
    # pelari di 3c (jauh, siluet berlari ke arah kamera)
    a, b, _ = RANGE["3c"]
    for i in range(7):
        x = (-2.1, -1.0, 0.2, 1.4, 2.2, -1.6, 0.9)[i] + rr.uniform(-0.2, 0.2); y0 = 13.5 + i * 0.9 + rr.uniform(-0.3, 0.3)
        Q = T(f"Lari{i}", (x, y0, 0), 0.0, kulit=TURIS[i][0], baju=TURIS[(i + 3) % 10][1], celana="#2c2c34", rambut=TURIS[i][2],
              gaya_rambut=("short", "bun", "side")[i % 3], seed=120 + i)
        jalan(Q, a, b + 2, (x, y0, 0), (x + rr.uniform(-0.4, 0.4), y0 - rr.uniform(4.5, 6.0), 0), langkah=5, ayun=0.75)
        ekspresi_seketika(Q, a, "takut")
        tampak_shot(Q["root"], ["3c"])
        TKH[f"l{i}"] = Q


def bangun_shot():
    fl = K("3b", "meledak")
    # turis 3a/3b disembunyikan di 3c; turis yang dekat bar disembunyikan sejak 3b (tidak ada orang di dekat ledakan)
    for k, Q in TKH.items():
        if k.startswith("t"):
            dekat = (Q["root"].location - BAR).length < 7.0
            tampak_shot(Q["root"], ["3a"])
    # motor lewat (3a)
    a, b, _ = RANGE["3a"]
    P.jalankan_mobil({"root": OBJ["motor_lewat"], "roda": []}, [(a, (1.2, 1.5), math.pi / 2), (b, (1.2, 13.0), math.pi / 2)], putar_roda=False)
    tampak_shot(OBJ["motor_lewat"], ["3a", "3b"])        # 3c: pelari lewat y 13 (dulu menembus motor yang berhenti)
    cam("3a", (0.4, -3.5, 0.9), (-0.6, 14.0, 3.2), 24, keys_loc=[(1.0, (0.4, -1.6, 0.95))])
    # ---------- 3b: dorong ke bar; ledakan tepat "meledak"
    LD = P.ledakan("ledak_kuta", (BAR.x + 0.8, BAR.y, 1.4), fl, skala=1.25, seed=4, arah=(1, 0, 0.25), lantai=0.0, lampu_kuat=4500)
    OBJ["ledak"] = LD
    # neon bar terlempar
    nb = OBJ["bar_neon"]; p0 = nb.location.copy()
    kunci(nb, "location", [(fl, tuple(p0)), (fl + 18, (p0.x + 4.5, p0.y - 1.5, p0.z - 3.0))])
    kunci(nb, "rotation_euler", [(fl, tuple(nb.rotation_euler)), (fl + 18, (nb.rotation_euler.x + 1.4, 0.8, nb.rotation_euler.z + 0.6))])
    # paparan menyentak sesaat di kilat
    kunci(scn.view_settings, "exposure", [(1, 0.0), (fl - 1, 0.0), (fl, 1.5), (fl + 3, 0.8), (fl + 12, 0.15), (fl + 30, 0.0)])
    c, r, t = cam("3b", (1.6, 3.5, 1.5), (-3.0, 15.5, 2.2), 28, keys_loc=[(0.28, (1.3, 5.6, 1.5)), (0.36, (1.6, 4.8, 1.6)), (1.0, (1.8, 4.3, 1.7))],
                  keys_tgt=[(0.36, (-3.2, 15.5, 2.6)), (1.0, (-3.4, 16.0, 4.0))])
    if c: getar(c, fl, kuat=0.06, lama=22)
    # ---------- 3c: lebar dari ujung jalan, api di kejauhan, asap, siluet berlari menjauh (ke kamera)
    a, b, _ = RANGE["3c"]
    P.api_sisa("api_kuta", (BAR.x + 0.6, BAR.y, 0.3), fl + 20, b + 5, n=18, skala=1.2, lebar=(1.6, 2.4))
    P.asap_terus("asap_kuta", (BAR.x + 0.6, BAR.y, 3.0), fl + 30, b + 5, skala=1.3, naik=10)
    cam("3c", (0.6, -1.5, 1.6), (-1.0, 16.0, 3.4), 28, keys_loc=[(1.0, (0.6, -1.5, 1.85))])


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
