"""Set KOKURA — kota industri Kokura, 9 Agustus 1945 & hari ini (babak 4).
20a kota pabrik tertutup awan rendah & asap (di titik asal) · 20c di atas awan: B-29 berputar, jejak lingkaran tiga putaran
(pusat (0, 0), awan z ±1800, pesawat z 2300) · 24j Kokura hari ini di bawah langit berawan (kota modern di (MX, 0)).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import b29 as B
from suasana import kabut
from set_TOKYO import rumah_jp
from set_NAGA import _pabrik, _cerobong

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.38, hangat=0.02, hidup=0.25)
MX = 20000.0
ZA = 1800.0                 # alas hamparan awan 20c
ZP = 2300.0                 # ketinggian pesawat 20c
RP = 420.0                  # jari-jari putaran


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def bangun():
    rr = random.Random(9)
    L = Langit("#9a9a98", "#8a8c90", "#6a6e76", 0.7)
    L.atur({"20a": ("#c4c4c2", "#aeb0b4", "#8e929a", 1.5), "20c": ("#f2f2f0", "#a8c4e4", "#3a6aac", 1.5),
            "24j": ("#d8dce0", "#c4c8ce", "#a2aab4", 1.3)})
    sun = matahari("surya_kokura", 1.0, "#f4f0e8", (math.radians(40), 0, math.radians(-30)), sudut=0.05)
    per_shot(sun.data, "energy", {"20a": 2.5, "20c": 4.5, "24j": 2.2}, 1.0)
    kota1945(rr)
    di_atas_awan(rr)
    kota_kini(rr)


# ==================================================================== 20a kota pabrik tertutup awan & asap
def kota1945(rr):
    if not _ada("20a"): return
    root = empty("kokura45", (0, 0, 0))
    box("tanah_kokura", (3000, 3000, 0.2), (0, 0, -0.1), mat_textured("tanah_kokura_p", "#7a766e", "#6a665e", "noise", 30, rough=0.95), bevel=0, parent=root)
    box("teluk_kokura", (3000, 900, 1), (0, 1500, -0.6), mat("air_teluk_k", "#4a5860", rough=0.25, spec=0.6), bevel=0, parent=root)
    kayu = mat_textured("kayu_kokura_p", "#8a7058", "#6a523e", "wood", 2, rough=0.8)
    atap = mat("kawara_kp", "#5e626a", rough=0.5)
    jdl = mat("shoji_siang_k", "#c8bca0", rough=0.9)
    n = 0
    for i in range(-14, 15):
        for j in range(-10, 14):
            x, y = i * 26 + rr.uniform(-3, 3), j * 22 + rr.uniform(-3, 3)
            if abs(i) % 5 == 0 or abs(j) % 6 == 0: continue                           # jalan
            if -60 < x < 260 and 60 < y < 280: continue                                # kawasan pabrik
            for q in range(2):
                o = rumah_jp(f"rk{n}_{q}", (x + q * 11, y, 0), rr.uniform(7, 10), rr.uniform(6, 8), rr.uniform(2.6, 3.2), rr.choice((0, math.pi / 2)),
                             kayu, atap, jdl, lantai2=rr.random() < 0.2, rr=rr)
                o.parent = root
            n += 1
    for k, (x, y, w, d, h) in enumerate(((0, 120, 70, 34, 12), (110, 110, 60, 30, 11), (40, 210, 80, 36, 13), (190, 220, 50, 28, 10), (210, 130, 40, 26, 10))):
        _pabrik(f"pabrik_k{k}", (x, y, 0), w, d, h).parent = root
    puncak = []
    for k, (x, y) in enumerate(((-30, 160), (60, 170), (150, 180), (230, 170), (90, 250), (20, 260), (170, 260), (250, 100))):
        puncak.append(_cerobong(f"cerobong_k{k}", (x, y), tinggi=28 + k % 3 * 6))
    m_asap = [mat(f"asap_k{k}", c, rough=1.0) for k, c in enumerate(("#5a5856", "#6c6a66", "#7e7a76"))]
    for k, p in enumerate(puncak):                                                     # asap pabrik condong ke kanan, bergabung ke awan
        for q in range(26):
            t = q / 25; r = 3 + 30 * t
            o = sphere(f"asap_cer{k}_{q}", r * rr.uniform(0.8, 1.2), (p[0] + 160 * t * t + rr.uniform(-4, 4), p[1] + 40 * t + rr.uniform(-4, 4), p[2] + 130 * t),
                       m_asap[q % 3], scale=(1.3, 1, 0.9), seg=14)
            o.visible_shadow = False
    m_aw = [mat(f"awan_rendah{k}", c, rough=1.0, emit=c, strength=0.05) for k, c in enumerate(("#a8a8a6", "#bcbcba", "#949492"))]
    for c in range(260):                                                               # awan rendah tebal menutup kota
        cx, cy, R0 = rr.uniform(-900, 900), rr.uniform(-700, 1100), rr.uniform(40, 110)
        for q in range(4):
            o = sphere(f"awan_rendah{c}_{q}", R0 * rr.uniform(0.6, 1.0), (cx + rr.gauss(0, R0), cy + rr.gauss(0, R0 * 0.7), 240 + rr.uniform(-10, 40)),
                       m_aw[(c + q) % 3], scale=(1.4, 1.1, 0.5), seg=14)
            o.visible_shadow = False
    kb = kabut("kabut_kokura", (2400, 2400, 220), (0, 200, 110), kepadatan=0.0009, warna="#b8b6b2", anis=0.3)
    tampak_shot(kb, ["20a"])
    cam("20a", (-260, -330, 85), (80, 160, 10), 24, keys_loc=[(1.0, (-200, -350, 84))], keys_tgt=[(1.0, (140, 160, 30))], goyang=0.0015)
    K = bpy.data.objects.get("K20a")
    if K: K.data.clip_end = 8000


# ==================================================================== 20c di atas awan: pesawat berputar 3 kali
def di_atas_awan(rr):
    if not _ada("20c"): return
    a, b = RANGE["20c"][0], RANGE["20c"][1]
    m_aw = [mat(f"awan_atas{k}", c, rough=1.0, emit=c, strength=0.12) for k, c in enumerate(("#f4f4f2", "#e2e4e6", "#d0d2d4"))]
    grup = empty("awan_20c", (0, 0, 0))
    for c in range(900):
        cx, cy, R0 = rr.uniform(-6000, 6000), rr.uniform(-6000, 6000), rr.uniform(60, 200)
        for q in range(4):
            o = sphere(f"awan_atas{c}_{q}", R0 * rr.uniform(0.6, 1.0), (cx + rr.gauss(0, R0), cy + rr.gauss(0, R0 * 0.7), ZA + rr.uniform(0, R0 * 0.6)),
                       m_aw[(c + q) % 3], scale=(1.3, 1.1, 0.6), seg=14, parent=grup)
            o.visible_shadow = False
    tampak_shot(grup, ["20c"])
    al = box("alas_awan_atas", (200000, 200000, 1), (0, 0, ZA - 30), mat("alas_awan_m", "#dcdee2", rough=1.0, emit="#d0d4d8", strength=0.2), bevel=0)
    al.visible_shadow = False; tampak_shot(al, ["20c"])
    E = B.b29("b29_kokura", (RP, 0, ZP), 0.0)
    B.putar_prop(E, a - 5, b + 5)
    th0, th1 = -2.9, -0.9                                                               # sudut sepanjang shot (rad)
    keys_l, keys_r = [], []
    for k in range(13):
        u = k / 12; th = th0 + (th1 - th0) * u; f = a + int((b - a) * u)
        keys_l.append((f, (RP * math.cos(th), RP * math.sin(th), ZP)))
        keys_r.append((f, (0, -0.35, th + math.pi)))
    kunci(E["root"], "location", keys_l, "LINEAR"); kunci(E["root"], "rotation_euler", keys_r, "LINEAR")
    putih = mat("jejak_putih", "#ffffff", rough=1.0, emit="#ffffff", strength=0.6)
    for k in range(3):                                                                 # tiga lingkaran jejak (putaran sebelumnya)
        o = torus(f"jejak{k}", RP + k * 9, 2.2 - k * 0.5, (k * 6, -k * 5, ZP + 4 - k * 6), putih, seg=96)
        o.visible_shadow = False
    cam("20c", (-560, -760, ZP + 160), (0, 0, 0), 40, keys_loc=[(1.0, (-700, -600, ZP + 155))], goyang=0.0012, target_parent=E["root"])
    K = bpy.data.objects.get("K20c")
    if K: K.data.clip_end = 60000; K.data.clip_start = 1.0


# ==================================================================== 24j Kokura hari ini, berawan
def kota_kini(rr):
    if not _ada("24j"): return
    root = empty("kokura_kini", (MX, 0, 0))
    box("aspal_kini", (2400, 2400, 0.2), (0, 0, -0.1), Z.mat_foto("aspal_k", "Asphalt031", 4.0, tint="#9a9a98", tint_kuat=0.6), bevel=0, parent=root)
    box("teluk_kini", (3000, 800, 1), (0, 1500, -0.5), mat("air_kini", "#5a6a74", rough=0.2, spec=0.6), bevel=0, parent=root)
    fas = [mat_gambar(f"fasad_{c}_m", tekstur(f"fasad_{c}.png"), rough=0.6) for c in "abc"]
    atap = mat("atap_gedung", "#7a7c80", rough=0.8)
    hijau = mat("pohon_kini", "#4a6a3a", rough=0.9)
    for i in range(-12, 13):
        for j in range(-8, 12):
            if i % 4 == 0 or j % 4 == 0:
                if rr.random() < 0.12 and i % 4 == 0 and j % 4:
                    o = sphere(f"pohon_kini{i}_{j}", rr.uniform(3, 5), (i * 40 + 12, j * 40, 4), hijau, scale=(1, 1, 1.2), seg=12, parent=root)
                continue
            x, y = i * 40 + rr.uniform(-4, 4), j * 40 + rr.uniform(-4, 4)
            dkt = math.hypot(x, y - 200)
            h = rr.uniform(10, 26) if dkt > 400 else rr.uniform(18, 60)
            w, d = rr.uniform(16, 30), rr.uniform(16, 30)
            G(box(f"gedung_k{i}_{j}", (w, d, h), (x, y, h / 2), rr.choice(fas), parent=root, bevel=0.1), 0.02)
            box(f"atap_k{i}_{j}", (w + 0.4, d + 0.4, 0.6), (x, y, h + 0.3), atap, parent=root, bevel=0.05)
    for k in range(9):                                                                 # bukit hijau di belakang
        G(sphere(f"bukit_kini{k}", rr.uniform(300, 600), (MX + rr.uniform(-2200, 2200), -1400 - rr.uniform(0, 600), -150), mat("bukit_kini", "#6a8266", rough=0.95),
                 scale=(1.6, 1.0, 0.45), seg=20), 0.0)
    m_aw = [mat(f"awan_kini{k}", c, rough=1.0, emit=c, strength=0.5) for k, c in enumerate(("#e8eaec", "#d6d8dc", "#c4c8cc"))]
    for c in range(140):
        cx, cy, R0 = MX + rr.uniform(-5000, 5000), rr.uniform(-6000, 1500), rr.uniform(250, 500)
        for q in range(4):
            o = sphere(f"awan_kini{c}_{q}", R0 * rr.uniform(0.6, 1.0), (cx + rr.gauss(0, R0), cy + rr.gauss(0, R0 * 0.7), 1400 + rr.uniform(0, 200)),
                       m_aw[(c + q) % 3], scale=(1.8, 1.4, 0.3), seg=14)
            o.visible_shadow = False
    cam("24j", (MX + 380, 760, 160), (MX - 60, -200, 20), 28, keys_loc=[(1.0, (MX + 260, 780, 158))], goyang=0.0012)
    K = bpy.data.objects.get("K24j")
    if K: K.data.clip_end = 20000
