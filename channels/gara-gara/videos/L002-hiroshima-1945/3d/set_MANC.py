"""Set MANC — dataran Manchuria. 2a: pagi 1931, rel lurus ke cakrawala, kampung bata, tentara Jepang berbaris menyeberang rel, truk tua.
19d/19e (tank Soviet 1945, sudut kamera SAMA dengan 2a) ditambahkan saat babak 3 dibangun.
Rel sepanjang sumbu X (y=0). Kamera rendah di pinggir rel menatap ke +X (cakrawala). Matahari pagi rendah dari kanan-belakang.
"""
import math, random
import bpy
from umum import *
import umum as U
import zaman as Z

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2, vinyet=0.35, hangat=0.06, hidup=0.3)


def bangun():
    rr = random.Random(31)
    w = Z.langit_nishita("pagi", kuat=1.6)
    sun = matahari("mentari", 3.2, "#ffd9a8", (math.radians(78), 0, math.radians(-120)), sudut=0.02)
    sky = [n for n in w.node_tree.nodes if n.type == "TEX_SKY"]; bg = w.node_tree.nodes["Background"]
    if sky: per_shot(sky[0], "sun_elevation", {"19d": math.radians(-0.5), "19e": math.radians(5)}, math.radians(14))
    per_shot(bg.inputs["Strength"], "default_value", {"19d": 0.5, "19e": 0.7}, 0.56)
    per_shot(sun.data, "energy", {"19d": 0.0, "19e": 3.0}, 3.2)
    per_shot(sun.data, "color", {"19d": tuple(lin("#8aa0e0")), "19e": tuple(lin("#ffb880"))}, tuple(lin("#ffd9a8")))
    Z.tanah("tanah", (1200, 1200), aid="Ground054", tint="#9a8a62", kuat=0.45, skala=0.3)
    Z.rel("rel", (-30, 0), (900, 0))
    # jalan tanah menyilang rel + truk tua berhenti menunggu barisan
    box("jalan_tanah", (7, 400, 0.04), (13, 0, 0.0), Z.mat_foto("jalan_tanah", "Ground054", 0.4, tint="#7a6a4a", tint_kuat=0.6), bevel=0)
    tr = Z.truk_tua("truk", (16.5, -12, 0), rz=0.0)
    tr2 = Z.truk_tua("truk2", (16.5, -20, 0), rz=0.0, warna="#555a40")
    for t_ in (tr, tr2):
        if t_ is not None: tampak_shot(t_ if not isinstance(t_, tuple) else t_[0], ["2a"])
    # tiang telegraf sepanjang rel (kanan kamera) + kabel melendut
    m_tiang = Z.mat_foto("tiang_kayu", "Planks037A", 1.0, tint="#4a3a2a", tint_kuat=0.5)
    ujung = []
    for k in range(24):
        x = -10 + k * 38
        r, pts = Z.tiang_listrik(f"tiang{k}", (x, -4.2, 0), m_tiang, tinggi=7.0)
        ujung.append(pts)
    for k in range(len(ujung) - 1):
        for j in range(3):
            Z.kabel(f"kbl{k}_{j}", ujung[k][j], ujung[k + 1][j], kendur=0.7, r=0.012)
    # kampung bata di seberang rel + pohon
    for k, (x, y, w, d, rz) in enumerate(((42, 16, 9, 6, 0.1), (55, 21, 8, 6, -0.05), (36, 27, 10, 6, 0.0), (64, 12, 7, 5, 0.15),
                                          (75, 25, 9, 6, 0.0), (48, 34, 8, 6, 0.05))):
        Z.rumah_bata(f"rumah{k}", (x, y, 0), w, d, 3.0, rz=rz)
    m_daun = mat("daun_poplar", "#5a6a32", rough=0.8); m_btg = mat("batang", "#4a3a2a", rough=0.8)
    for k in range(14):
        x, y = rr.uniform(30, 120), rr.uniform(10, 45)
        cyl(f"pohon_b{k}", 0.25, 6, (x, y, 3), m_btg, r2=0.15, bevel=0)
        G(sphere(f"pohon_d{k}", 2.2, (x, y, 7.5), m_daun, scale=(0.8, 0.8, 1.6), seg=16), 0.01)
    # bukit jauh (kedalaman)
    for k in range(9):
        G(sphere(f"bukit{k}", rr.uniform(120, 220), (rr.uniform(500, 900), rr.uniform(-500, 500), -60), mat("bukit", "#7a7a5a", rough=0.95),
                 scale=(1.6, 1.2, 0.35), seg=24), 0.0)
    # ilalang lapisan depan di sekitar kamera
    Z.rumput("ilalang", (2, -6.5, 0), (10, 5), n=260, tinggi=(0.3, 0.9), seed=5, hindari=lambda x, y: y > -4.5)
    Z.rumput("ilalang2", (30, 10, 0), (60, 12), n=500, tinggi=(0.3, 0.8), seed=6, hindari=lambda x, y: 9 < x < 17)
    # barisan tentara Jepang 1931 (2 kolom × 6) menyeberang rel ke arah +Y
    a, b, _ = RANGE["2a"]
    pasukan = []
    for i in range(6):
        for j in range(2):
            P = Z.tentara(f"Prajurit{i}{j}", (12.4 + j * 1.3, -8.5 - i * 1.6, 0), math.pi, "jp")
            pasukan.append(P)
    Z.baris_jalan(pasukan, a - 30, b + 10, (0, 1), 14.0, langkah=9)
    # perwira berkuda? tidak — satu perwira berjalan di depan barisan, menunjuk
    pw = Z.tentara("Perwira", (13.1, -5.6, 0), math.pi, "jp", senjata=False, baju="#7a6e4a")
    Z.baris_jalan([pw], a - 30, b + 10, (0, 1), 14.0, langkah=9)
    for P in pasukan + [pw]: tampak_shot(P["root"], ["2a"])
    babak4()
    # kamera: rendah di pinggir rel, menatap ke cakrawala, geser pelan ke kanan
    cam("2a", (0.5, -3.0, 1.55), (60, 1.5, 1.2), 26, keys_loc=[(1.0, (1.2, -2.6, 1.6))], keys_tgt=[(1.0, (60, 4.0, 1.2))], goyang=0.002)


def babak4():
    """19d malam: barisan tank berlampu melaju di jalan tanah (+Y). 19e fajar: tank menyeberang rel, sudut kamera SAMA dengan 2a."""
    import tank as TK
    if "19d" in SET_SHOTS:
        a, b, _ = RANGE["19d"]
        for k in range(7):
            r, tur, L = TK.tank(f"tankM{k}", (13.0, -40 - k * 15, 0), 0.0, lampu_nyala=30000)
            TK.jalankan(r, a - 5, b + 5, (13.0 + (k % 2) * 0.6, -40 - k * 15, 0), (13.0 + (k % 2) * 0.6, -40 - k * 15 + 7.5 * (b - a + 10) / 30, 0))
            tampak_shot(r, ["19d"])
        bln = lampu("bulan_19d", "SUN", 0, "#9ab0e8", (0, 0, 50)); bln.rotation_euler = (math.radians(60), 0, math.radians(40))
        per_shot(bln.data, "energy", {"19d": 1.2}, 0.0)
        from suasana import kabut
        kb = kabut("debu_tank", (40, 140, 8), (13, -60, 4), kepadatan=0.01, warna="#c8b8a0", anis=0.6); tampak_shot(kb, ["19d"])
        cam("19d", (-3.0, -22, 0.7), (13, -40, 1.6), 24, keys_loc=[(1.0, (-3.0, -12, 0.7))], keys_tgt=[(1.0, (13, -26, 1.6))], goyang=0.0015)
    if "19e" in SET_SHOTS:
        a, b, _ = RANGE["19e"]
        for k in range(5):
            r, tur, L = TK.tank(f"tankF{k}", (13.5, -14 - k * 14, 0), 0.0)
            TK.jalankan(r, a - 30, b + 5, (13.5, -14 - k * 14, 0), (13.5, -14 - k * 14 + 6.5 * (b - a + 35) / 30, 0))
            tampak_shot(r, ["19e"])
        cam("19e", (0.5, -3.0, 1.55), (60, 1.5, 1.2), 26, keys_loc=[(1.0, (1.2, -2.6, 1.6))], keys_tgt=[(1.0, (60, 4.0, 1.2))], goyang=0.002)
