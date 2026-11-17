"""Set E — ruang pemantau gempa & tsunami di Jakarta, 2008 → sekarang (5b, 5c). Satuan meter. Tanpa logo lembaga.

Dinding layar besar (y 2,45): peta Indonesia menyala dengan titik-titik sensor (tekstur/layar_indonesia.png, titik ilustratif),
layar samping kecil, jam hitung digital, lampu peringatan. Meja operator berderet dengan monitor; dua operator berdiri dari belakang.
5b lebar, dorong pelan · 5c dekat layar: lingkaran gempa muncul, jam hitung berjalan dari 0:00 dan berhenti sebelum 3:00 →
"TERKIRIM", lampu peringatan menyala, titik pesan menyebar dari Jakarta ke pantai-pantai.
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
from tokoh import lihat, pose, ekspresi

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0)
OBJ = {}
TP = json.load(open(tekstur("titik_peta.json")))["layar"]
LW = 3.4; LH = LW / TP["rasio"]; LY = 2.44; LZ = 2.05


def di_layar(lon, lat, dy=-0.004):
    return Vector(((lon - 93) / 49.0 * LW - LW / 2, LY + dy, LZ + ((lat + 12.5) / 21.0 - 0.5) * LH))


def monitor_datar(nama, loc, gambar, rotz=0.0, w=0.5):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz); h = w * 0.6
    G(box(nama + "_panel", (w + 0.03, 0.03, h + 0.03), (0, 0, 0.12 + h / 2), mat("monitor", "#1b1c20", rough=0.4), parent=root, bevel=0.006), 0.006)
    G(box(nama + "_kaki", (0.06, 0.04, 0.12), (0, 0.01, 0.06), mat("monitor", "#1b1c20", rough=0.4), parent=root, bevel=0.004), 0.004)
    G(box(nama + "_alas", (0.2, 0.14, 0.012), (0, 0.01, 0.006), mat("monitor", "#1b1c20", rough=0.4), parent=root, bevel=0.003), 0.004)
    m, em = P.mat_layar("layar_" + gambar, gambar, 1.2)
    bidang(nama + "_gambar", w, h, (0, -0.0165, 0.12 + h / 2), m, parent=root)
    return root


def bangun_dunia():
    Langit("#0a1016", "#0c141c", "#080c12", 0.4)
    box("lantai", (9, 9, 0.1), (0, 0, -0.05), mat_textured("karpet_gelap", "#28323c", "#222a34", "cloth", 8, rough=0.9), bevel=0)
    dind = mat("dinding_kendali", "#2a323c", rough=0.8)
    box("dinding_blk", (9, 0.1, 4.2), (0, 2.55, 2.1), dind, bevel=0)
    for x in (-3.2, 3.2): box("dinding_sisi", (0.1, 9, 4.2), (x, 0, 2.1), dind, bevel=0)
    box("plafon", (9, 9, 0.1), (0, 0, 3.9), mat("plafon_gelap", "#1c2228", rough=0.9), bevel=0)
    # dinding layar
    G(box("bingkai_layar", (LW + 0.12, 0.06, LH + 0.12), (0, LY + 0.035, LZ), mat("bingkai", "#12161a", rough=0.4), bevel=0.01), 0.01)
    m, em = P.mat_layar("layar_indonesia", "layar_indonesia.png", 1.7)
    bidang("layar_besar", LW, LH, (0, LY, LZ), m)
    for i, (x, g) in enumerate(((-1.25, "layar_seismo.png"), (0.0, "tv_berita.png"), (1.25, "layar_seismo.png"))):
        G(box(f"bingkai_kecil{i}", (1.08, 0.05, 0.7), (x, LY + 0.03, 3.25), mat("bingkai", "#12161a", rough=0.4), bevel=0.01), 0.008)
        if i != 1:
            mm, _ = P.mat_layar("layar_kecil_" + g, g, 1.0); bidang(f"layar_kecil{i}", 1.0, 0.62, (x, LY, 3.25), mm)
    mm, _ = P.mat_layar("layar_kecil_peta", "peta_hindia.png", 0.7); bidang("layar_kecil1", 1.0, 0.62, (0, LY, 3.25), mm)
    # lampu peringatan (menyala di 5c)
    lm = mat("lampu_peringatan", "#7a1a14", rough=0.3, emit="#ff3a22", strength=0.0); OBJ["em_lampu"] = lm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    for x in (-1.95, 1.95):
        G(cyl("lampu_peringatan", 0.07, 0.12, (x, LY - 0.05, 2.75), lm, seg=16, bevel=0.01), 0.006)
        G(box("lampu_alas", (0.18, 0.12, 0.03), (x, LY - 0.03, 2.68), mat("bingkai", "#12161a", rough=0.4), bevel=0.005), 0.005)
    OBJ["cahaya_merah"] = lampu("cahaya_merah", "POINT", 0.0, "#ff3a22", (-1.6, LY - 0.5, 2.6), ukuran=0.3)
    # cahaya: biru layar + lampu putih redup
    lb = lampu("cahaya_layar", "AREA", 420, "#7fd8e8", (0, LY - 0.3, LZ), ukuran=3.0); arahkan(lb, (0, -2, 1.0))
    for i, x in enumerate((-1.6, 1.6)):
        box("lampu_plafon", (0.5, 0.5, 0.03), (x, -0.6, 3.83), mat("lampu_plafon", "#ffffff", emit="#eef4ff", strength=2.5), bevel=0)
        l = lampu(f"plafon_l{i}", "AREA", 110, "#eaf2ff", (x, -0.6, 3.75), ukuran=0.6); arahkan(l, (x, -0.6, 0))
    lampu("isi_kendali", "AREA", 60, "#cfe0ff", (0, -3.5, 2.4), ukuran=3.0)
    # meja operator (dua baris) + monitor + benda
    mj = mat("meja_kendali", "#3a444e", rough=0.5); at = mat_textured("meja_atas", "#6a5a4a", "#5a4c3e", "wood", 3, rough=0.5)
    r = random.Random(5)
    for bi, (y, lebar) in enumerate(((0.35, 3.6), (-1.5, 4.2))):
        G(box(f"meja{bi}", (lebar, 0.75, 0.74), (0, y, 0.37), mj, bevel=0.015), 0.01)
        G(box(f"meja_atas{bi}", (lebar + 0.06, 0.8, 0.04), (0, y, 0.76), at, bevel=0.008), 0.008)
        n = 5 if bi == 0 else 6
        for i in range(n):
            x = -lebar / 2 + 0.4 + i * (lebar - 0.8) / (n - 1)
            monitor_datar(f"mon{bi}_{i}", (x, y + 0.18, 0.78), ("layar_seismo.png", "layar_indonesia.png")[i % 2], rotz=r.uniform(-0.1, 0.1))
            G(box(f"kibor{bi}_{i}", (0.36, 0.12, 0.018), (x, y - 0.18, 0.789), mat("kibor", "#1b1c20", rough=0.5), bevel=0.004), 0.003)
    # bendera kecil merah-putih (simbol publik) di meja depan
    bx = Vector((1.45, 0.2, 0.78))
    G(cyl("bendera_alas", 0.035, 0.015, tuple(bx + Vector((0, 0, 0.007))), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), seg=14), 0.003)
    rod("bendera_tiang", tuple(bx), tuple(bx + Vector((0, 0, 0.3))), 0.004, mat("kuningan", "#b8923a", rough=0.3, metal=0.8))
    box("bendera_merah", (0.14, 0.004, 0.045), tuple(bx + Vector((0.073, 0, 0.27))), mat("merah", "#d4201c", rough=0.6), bevel=0)
    box("bendera_putih", (0.14, 0.004, 0.045), tuple(bx + Vector((0.073, 0, 0.225))), mat("putih", "#f6f3ea", rough=0.6), bevel=0)
    for i, x in enumerate((-1.0, 0.55)):
        G(cyl("mug_kendali", 0.035, 0.085, (x, 0.12, 0.823), mat("mug%d" % i, ("#c8573a", "#f2efe6")[i], rough=0.4), seg=14), 0.004)
    for x in (-1.9, 1.9):
        G(box("kursi_duduk", (0.48, 0.48, 0.08), (x, -0.55, 0.46), mat("kursi_kendali", "#28323c", rough=0.8), bevel=0.02), 0.008)
        G(box("kursi_sandar", (0.48, 0.07, 0.5), (x, -0.8, 0.8), mat("kursi_kendali", "#28323c", rough=0.8), bevel=0.02), 0.008)
        G(cyl("kursi_kaki", 0.03, 0.42, (x, -0.55, 0.21), mat("kaki_logam", "#8a8f94", rough=0.4, metal=0.5), seg=10), 0.006)


def bangun_tokoh():
    a, b, _ = RANGE["5b"]
    O1 = T("Operator1", (-0.55, -0.62, 0), math.pi + 0.1, kulit="#8d5b3c", baju="#3f6fb0", celana="#23272e", rambut="#141210", seed=51)
    O2 = T("Operator2", (0.75, -0.68, 0), math.pi - 0.15, kulit="#9c6a45", baju="#3f6fb0", celana="#23272e", rambut="#1b1b1b", gaya_rambut="short", seed=52)
    pose(O1, 0, dur=1, overshoot=0, shL=(-0.55, 0.1, 0), shR=(-0.55, 0.1, 0), elL=1.0, elR=1.0, spine=(0.1, 0, 0))
    pose(O2, 0, dur=1, overshoot=0, shL=(-0.3, 0.1, 0), elL=0.6, shR=(-1.0, 0.2, 0), elR=0.5)                      # menunjuk layar
    lihat_seketika(O1, a, yaw=0.0, pitch=0.15); lihat_seketika(O2, a, yaw=0.25, pitch=-0.25)
    lihat(O1, a + 30, yaw=-0.3, pitch=-0.3, dur=12)                          # mengangkat pandangan ke layar besar


def bangun_5c():
    a, b, _ = RANGE["5c"]
    g = di_layar(99.2, -2.6); jk = di_layar(106.8, -6.2); OBJ["g"] = g
    f_gempa = a + 5
    rm = mat("lingkaran_gempa", "#ff3a22", rough=0.4, emit="#ff4a2a", strength=5.0)
    cyl("layar_titik", 0.022, 0.002, tuple(g), rm, rot=(math.pi / 2, 0, 0), seg=20, bevel=0)
    bpy.data.objects["layar_titik"].scale = (0.0001,) * 3
    P.gerak(bpy.data.objects["layar_titik"], [(1, (0.0001,) * 3), (f_gempa - 1, (0.0001,) * 3), (f_gempa + 3, (1.5,) * 3), (f_gempa + 7, (1, 1, 1))], "scale")
    for i in range(3):
        t = torus(f"layar_cincin{i}", 1.0, 0.035, tuple(g), rm, rot=(math.pi / 2, 0, 0), seg=48)
        f = f_gempa + i * 8; keys = [(1, (0.0001,) * 3)]
        while f < b:
            keys += [(f, (0.03, 0.03, 0.03)), (f + 23, (0.2, 0.2, 0.2)), (f + 24, (0.0001,) * 3)]; f += 24
        P.gerak(t, keys, "scale", interp="LINEAR")
    # jam hitung: 0:00 … 2:45 lalu TERKIRIM (sebelum tiga menit)
    f_stop = K("5c", "tiga") - 2
    jl = di_layar(97.5, -9.3, dy=-0.02)
    G(box("hitung_bingkai", (0.56, 0.03, 0.25), tuple(jl + Vector((0, 0.012, 0))), mat("bingkai", "#12161a", rough=0.4), bevel=0.008), 0.005)
    n = 12; gbr = []
    for i in range(n):
        f0 = f_gempa + int((f_stop - f_gempa) * i / n); f1 = f_gempa + int((f_stop - f_gempa) * (i + 1) / n) - 1
        gbr.append((f"hitung_{i:02d}.png", RANGE["5b"][0] if i == 0 else f0, f1))
    gbr.append(("hitung_kirim.png", f_stop, b))
    P.layar_ganti("hitung", 0.5, 0.2, tuple(jl + Vector((0, -0.004, 0))), gbr, kuat=2.2)
    # lampu peringatan + cahaya merah
    P.redup(OBJ["em_lampu"], [(1, 0.0), (f_stop - 1, 0.0), (f_stop + 2, 9.0)])
    lr = OBJ["cahaya_merah"]
    for f, v in ((1, 0.0), (f_stop - 1, 0.0), (f_stop + 3, 160.0)):
        lr.data.energy = v; lr.data.keyframe_insert("energy", frame=f)
    # titik pesan menyebar dari Jakarta ke pantai-pantai (posisi ilustratif)
    pm = mat("pesan", "#ffe27a", rough=0.3, emit="#ffe27a", strength=6.0)
    for i, (lo, la) in enumerate(((95.3, 5.5), (100.3, -0.9), (102.3, -3.8), (105.2, -5.5), (108.5, -7.7), (110.4, -8.0), (104.8, -6.6), (98.7, 1.7))):
        d = sphere(f"pesan{i}", 0.014, tuple(jk), pm, seg=10); p1 = di_layar(lo, la)
        f = f_stop + 2 + i
        P.gerak(d, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f, (1, 1, 1)), (f + 14, (1, 1, 1)), (f + 18, (1.9,) * 3), (b, (1.5,) * 3)], "scale")
        P.gerak(d, [(f, tuple(jk)), (f + 14, tuple(p1))])
    OBJ["jl"] = jl; OBJ["jk"] = jk


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_5c()
    # 5b: lebar, 28 mm, dorong pelan dari belakang operator ke dinding layar
    cam("5b", (0.25, -4.4, 1.75), (0.0, 2.4, 2.05), 28, keys_loc=[(1.0, (0.15, -3.3, 1.7))])
    # 5c: dekat layar, 50 mm (kamera di antara meja depan dan dinding layar)
    g, jl, jk = OBJ["g"], OBJ["jl"], OBJ["jk"]
    pus = Vector(((jl.x - 0.3 + jk.x) / 2 + 0.02, LY, (g.z + jl.z) / 2 + 0.03))
    cam("5c", (pus.x + 0.12, 0.25, pus.z - 0.1), tuple(pus), 42, keys_loc=[(1.0, (pus.x + 0.1, 0.45, pus.z - 0.08))], goyang=0.001)
