"""Set H — Inggris 1990–1994. H-parlemen-1990 (5f): ruang sidang berbangku hijau berhadapan, menteri berdiri di kotak mimbar
membacakan pernyataan, anggota mengangguk; dari galeri. H-bongkar-teras (5g, x = 200): teras beton dibongkar ekskavator, pekerja
memasang kursi plastik merah baris demi baris (selang waktu), kalender AUGUST 1994 di pos proyek; akhir: tribun penuh kursi."""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.36, hangat=0.07, hidup=0.27)
KULIT = ["#e9cdb4", "#dcb89c", "#f2dcc8", "#c9a283"]


def bangun():
    rr = random.Random(94)
    Langit("#cfe0f0", "#9cc0e4", "#5a8cc8", 1.1)
    sun = matahari("matahari_h", 3.5, "#fff2dc", (math.radians(40), 0, math.radians(30)), sudut=0.03)
    per_shot(sun.data, "energy", lambda n: 0.0 if n == "5f" else 3.5)
    # ---------------- parlemen (pusat 0,0): lorong tengah sepanjang Y, bangku hijau bertingkat di kedua sisi
    kayu = mat_textured("kayu_parlemen", "#6a4426", "#3a2414", "wood", 3, rough=0.45)
    hijau = mat("kulit_hijau_p", "#2e6a44", rough=0.5)
    box("lantai_p", (20, 26, 0.1), (0, 0, -0.05), mat_textured("karpet_p", "#2a4a34", "#1e3626", "cloth", 8), bevel=0)
    for sx in (-1, 1):
        for r in range(5):
            x = sx * (2.2 + r * 0.9); z = r * 0.35
            G(box(f"bangku_p{sx}{r}", (0.6, 18, 0.45), (x, 0, z + 0.22), hijau, bevel=0.06), 0.004)
            G(box(f"sand_p{sx}{r}", (0.12, 18, 0.55), (x + sx * 0.33, 0, z + 0.72), hijau, bevel=0.04), 0.004)
            box(f"undak_p{sx}{r}", (0.9, 18, z + 0.01), (x, 0, z / 2), kayu, bevel=0)
        box(f"dinding_p{sx}", (0.3, 26, 9), (sx * 7.5, 0, 4.5), kayu, bevel=0)
    box("plafon_p", (20, 26, 0.3), (0, 0, 9.2), kayu, bevel=0)
    box("dinding_ujung_p", (20, 0.3, 9), (0, 13, 4.5), kayu, bevel=0)
    G(box("meja_p", (1.8, 4.0, 0.85), (0, 0, 0.42), kayu, bevel=0.03), 0.006)
    for sy in (-1, 1): G(box(f"kotak_mimbar{sy}", (0.5, 0.35, 0.3), (sx * 0, sy * 1.5, 1.0), kayu, bevel=0.02), 0.004)
    G(box("kursi_ketua", (1.2, 1.0, 2.6), (0, 10.5, 1.3), kayu, bevel=0.05), 0.006)
    # galeri kayu di ujung (lapisan depan kamera)
    G(box("galeri_p", (14, 2.0, 0.15), (0, -11.0, 5.2), kayu, bevel=0.02), 0.004)
    for k in range(-6, 7):
        rod(f"jeruji_gal{k}", (k * 1.0, -10.05, 5.27), (k * 1.0, -10.05, 6.2), 0.04, kayu)
    rod("rel_gal", (-7, -10.05, 6.2), (7, -10.05, 6.2), 0.06, kayu)
    # lampu gantung hangat
    for k in range(4):
        y = -7.5 + k * 5
        cyl(f"lampu_p{k}", 0.4, 0.3, (0, y, 7.2), mat("kap_p", "#f4e0b0", emit="#ffd79a", strength=5.0), bevel=0.03)
        rod(f"rantai_p{k}", (0, y, 7.35), (0, y, 9.1), 0.01, mat("kuningan", "#b8902a"))
        lampu(f"lampu_gantung{k}", "POINT", 700, "#ffd79a", (0, y, 6.9))
    # anggota parlemen duduk; menteri berdiri di kotak mimbar kanan (sisi pemerintah)
    anggota = []
    for sx in (-1, 1):
        for r in range(4):
            for k in range(12):
                if rr.random() < 0.25: continue
                x = sx * (2.2 + r * 0.9); y = -7.5 + k * 1.3 + rr.uniform(-0.2, 0.2)
                P_ = T(f"MP{sx}{r}{k}", (x, y, r * 0.35 + 0.0), sx * -math.pi / 2, baju=rr.choice(["#1e2230", "#2a2c34", "#3a3e4a", "#4a3a2e"]),
                       kulit=rr.choice(KULIT), gaya_rambut=rr.choice(["short", "side", "bun"]), rambut=rr.choice(["#1b1b1b", "#6a5a4a", "#a8a49c"]))
                seketika(P_, 1, hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.02)
                tampak_shot(P_["root"], ["5f"])
                anggota.append(P_)
    men = T("Menteri", (1.15, 1.5, 0.0), math.pi / 2, baju="#1a1e2a", celana="#1a1e2a", kulit="#e9cdb4", gaya_rambut="side",
            rambut="#5a4a3a")
    tampak_shot(men["root"], ["5f"])
    kertas = box("kertas_menteri", (0.22, 0.02, 0.3), (0, 0, 0), mat("kertas", "#f0eadc"), bevel=0.002)
    if "5f" in SET_SHOTS:
        a, b, _ = RANGE["5f"]
        pose(men, a, dur=2, overshoot=0, shL=(-1.2, 0.1, 0), elL=1.1, shR=(-0.3, 0.1, 0), elR=0.3, neck=(-0.15, 0, 0))
        PK.tempel_tangan(men, "L", kertas, a) if hasattr(PK, "tempel_tangan") else None
        fm = K("5f", "memaksa")
        pose(men, fm - 6, dur=10, shR=(-1.0, 0.2, 0), elR=0.6, neck=(0.05, 0, 0))
        for k, P_ in enumerate(anggota):
            if k % 3 == 0:
                f = fm + rr.randint(0, 20)
                pose(P_, f, dur=8, overshoot=0, neck=(-0.25, 0, 0)); pose(P_, f + 10, dur=8, overshoot=0, neck=(0.0, 0, 0))
    # ---------------- bongkar teras (x = 200): teras beton, ekskavator, pekerja, kursi baris demi baris, pos proyek
    X = 200.0
    beton = mat_foto("beton_bongkar", "Concrete034", 0.5, tint="#b8b4aa", tint_kuat=0.6, kotor=0.05)
    box("tanah_proyek", (120, 120, 0.1), (X, 0, -0.06), mat("tanah_proyek", "#8a7a5e", rough=0.95), bevel=0)
    lap = SD.lapangan("lapangan_h"); lap.location.x = X; lap.location.y = -60
    BAR, DL, NK = 20, 0.8, 0.4
    t, info = SD.tribun_lurus("teras_bongkar", X - 25, X + 25, 0.0, BAR, dalam=DL, naik=NK, z0=0, arah=1, m=beton, dinding_belakang=3)
    box("atap_h", (54, 20, 0.4), (X, 10, 13), mat_seng("atap_h", karat=0.2, warna="#8a9298"), bevel=0)
    for k in range(-24, 26, 12): rod(f"kolom_h{k}", (X + k, 18, 0), (X + k, 18, 13), 0.18, mat("kolom_h", "#8a8e90", metal=0.4))
    # puing di sisi kiri (bagian yang sedang dibongkar)
    for k in range(40):
        box(f"puing{k}", (rr.uniform(0.3, 0.9),) * 2 + (rr.uniform(0.2, 0.5),), (X - 21 + rr.uniform(-3, 3), rr.uniform(-4, 1), 0.2), beton,
            rot=(rr.uniform(0, 1), rr.uniform(0, 1), rr.uniform(0, 3)), bevel=0.05)
    ek, bd, bm, lg = PR.ekskavator("ekskavator", (X - 19, -6.5, 0), rz=math.pi * 0.8)
    # kursi muncul baris demi baris (selang waktu)
    baris_kursi = []
    for r, (y, z) in enumerate(info):
        pts = [(x, y, z, 0.0, "#c41a24", "#000000", 0, 1.0) for x in [X - 24.5 + i * 0.5 for i in range(99)]]
        o = SD.sebar(f"kursi_baris{r}", SD.sumber_kursi(), pts)
        baris_kursi.append(o)
    if "5g" in SET_SHOTS:
        a, b, _ = RANGE["5g"]
        for r, o in enumerate(baris_kursi):
            tampak(o, 1, False); tampak(o, a + 6 + int(r * (b - a - 40) / BAR), True)
        PK.gerak(bm, [(a, (-0.7, 0, 0)), (a + 30, (-0.3, 0, 0)), (a + 60, (-0.8, 0, 0)), (a + 90, (-0.35, 0, 0))], path="rotation_euler")
        PK.gerak(bd, [(a, (0, 0, 0)), (a + 45, (0, 0, 0.5)), (a + 90, (0, 0, -0.2))], path="rotation_euler")
    # pekerja (helm, rompi) di barisan depan
    for k in range(6):
        r = k % 4; y, z = info[r]
        P_ = T(f"Pekerja{k}", (X - 12 + k * 4.5, y + 0.05, z), rr.uniform(-0.4, 0.4), baju="#e87a22", celana="#3a4a6a", kulit=rr.choice(KULIT),
               topi="captain", warna_topi="#f2d020")
        tampak_shot(P_["root"], ["5g"])
        if "5g" in SET_SHOTS:
            a, b, _ = RANGE["5g"]
            for j, f in enumerate(range(a + 4 + k * 5, b - 10, 22)):
                pose(P_, f, dur=10, spine=(-0.6 if j % 2 else -0.2, 0, 0), shL=(-1.4, 0.1, 0), elL=0.6, shR=(-1.2, -0.1, 0), elR=0.8)
    # pos proyek + kalender
    pos = empty("pos_proyek", (X + 31, -3, 0))
    G(box("pos_badan", (3.5, 2.5, 2.6), (0, 0, 1.3), mat("pos_hijau", "#5a7a5a", rough=0.6), parent=pos, bevel=0.03), 0.006)
    G(box("kalender", (0.5, 0.03, 0.7), (-0.5, -1.27, 1.6), mat("kalender_kertas", "#f2efe6"), parent=pos, bevel=0.005), 0.002)
    for txt, z, sz in (("AUGUST", 1.82, 0.075), ("1994", 1.7, 0.085)):
        tc = bpy.data.curves.new(f"kal_{txt}", "FONT"); tc.body = txt; tc.align_x = "CENTER"; tc.size = sz; tc.extrude = 0.002
        to = link(bpy.data.objects.new(f"kal_{txt}", tc)); to.parent = pos; to.location = (-0.5, -1.29, z); to.rotation_euler = (math.pi / 2, 0, 0)
        to.data.materials.append(mat("tinta_merah", "#b81e1e"))
    for i in range(5):
        for j in range(7):
            box(f"kal_kotak{i}{j}", (0.05, 0.005, 0.05), (-0.5 - 0.18 + j * 0.06, -1.29, 1.55 - i * 0.065), mat("kal_garis", "#9a9a9a"),
                parent=pos, bevel=0)
    # ---------------- kamera
    cam("5f", (0.5, -10.45, 7.1), (1.0, 1.5, 1.2), 35, keys_loc=[(1.0, (0.5, -10.45, 6.6))], goyang=0.0008)
    cam("5g", (X - 2, -22.0, 3.5), (X - 13, 0.0, 2.6), 28, keys_loc=[(0.75, (X - 2, -26.0, 4.0)), (1.0, (X - 2, -29.0, 4.4))],
        goyang=0.0012)
