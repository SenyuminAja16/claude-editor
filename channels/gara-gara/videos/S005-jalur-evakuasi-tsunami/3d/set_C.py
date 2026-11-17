"""Set C — meja diorama peta, studio redup + lampu meja hangat (3a, 3b, 3c, 4b, 5a). Satuan meter, permukaan meja z 0,75.

Peta Samudra Hindia dari kertas (tekstur/peta_hindia.png, garis pantai Natural Earth):
3a titik gempa di barat Sumatra berdenyut merah, meja bergetar · 3b cincin gelombang merambat ke Aceh, jarum jam maju ±20 menit ·
3c cincin melebar menyentuh Thailand → Sri Lanka → India (label kertas berkedut), jarum jam berputar berjam-jam ·
5a (2005) pelampung & stasiun miniatur muncul satu per satu, benang penghubung menyala.
4b: peta dua samudra (tekstur/peta_dua.png): Pasifik penuh pelampung & benang menyala, Samudra Hindia kosong dan gelap.
Gelombang HANYA berupa cincin di atas peta (storyboard.md "Aturan khusus"). Posisi stasiun ilustratif (tekstur.py).
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.1)
OBJ = {}
Z = 0.75
TP = json.load(open(tekstur("titik_peta.json")))
PUSAT = Vector((0.1, 0.1, Z + 0.003))
PW = 1.5; PH = PW / TP["hindia"]["rasio"]
PW2 = 2.2; PH2 = PW2 / TP["dua"]["rasio"]
SH_H = ["3a", "3b", "3c", "5a"]


def di_peta(uv, w=PW, h=PH, dz=0.0):
    return PUSAT + Vector(((uv[0] - 0.5) * w, (uv[1] - 0.5) * h, dz))


def titik(nama): return di_peta(TP["hindia"]["uv"][nama])
def titik2(nama): return di_peta(TP["dua"]["uv"][nama], PW2, PH2)


def bangun_dunia():
    Langit("#1c140e", "#261a12", "#140e0a", 0.5)
    lampu("lampu_rak", "AREA", 45, "#ffcf9a", (0.2, 1.0, 2.3), ukuran=1.5)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (2.9, 1.5, 0.06), (0.1, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    for sx in (-1.25, 1.45):
        for sy in (-0.55, 0.75): G(box("kaki_meja", (0.08, 0.08, Z - 0.06), (sx, sy, (Z - 0.06) / 2), kayu, bevel=0.01), 0.005)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    box("dinding", (8, 0.1, 4), (0.3, 1.8, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0)
    rk = mat_textured("rak_studio", "#4a3424", "#3c2a1c", "wood", 3, rough=0.6)
    rr = random.Random(21)
    for z in (1.1, 1.55):
        G(box("rak_dinding", (2.2, 0.25, 0.03), (0.2, 1.65, z), rk, bevel=0.005), 0.005)
        x = -0.85
        while x < 1.25:
            w = rr.uniform(0.04, 0.07); hgt = rr.uniform(0.22, 0.32)
            box("buku_studio", (w, 0.18, hgt), (x + w / 2, 1.65, z + 0.015 + hgt / 2),
                mat(f"buku_s{int(x * 100) % 5}", rr.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#4a2a4a")), rough=0.7), bevel=0.003)
            x += w + 0.008
    lm = empty("lampu_meja", (-1.5, 0.95, Z))
    hit = mat("lampu_meja_logam", "#2a2a2e", rough=0.35, metal=0.6)
    G(cyl("lm_alas", 0.09, 0.025, (0, 0, 0.012), hit, parent=lm), 0.004)
    G(rod("lm_lengan1", (0, 0, 0.02), (0.08, -0.05, 0.42), 0.012, hit, parent=lm), 0.004)
    G(rod("lm_lengan2", (0.08, -0.05, 0.42), (0.32, -0.22, 0.48), 0.012, hit, parent=lm), 0.004)
    G(cyl("lm_tudung", 0.1, 0.13, (0.36, -0.25, 0.44), mat("lm_tudung", "#2f4a3a", rough=0.4, metal=0.3, emit="#ffd9a0", strength=0.6),
          r2=0.04, rot=(0.5, -0.5, 0), parent=lm, seg=24), 0.004)
    # benda meja: kaca pembesar, pensil, gulungan peta, kompas
    G(torus("kaca_pembesar", 0.05, 0.006, (-1.0, -0.38, Z + 0.008), mat("kuningan", "#b8923a", rough=0.3, metal=0.8)), 0.003)
    G(rod("kaca_gagang", (-0.95, -0.38, Z + 0.008), (-0.83, -0.42, Z + 0.008), 0.008, mat("kayu_gagang", "#5a3a22", rough=0.5)), 0.003)
    for i in range(3): G(rod("pensil", (1.32, -0.3 + i * 0.03, Z + 0.006), (1.47, -0.36 + i * 0.05, Z + 0.006), 0.005, mat("pensil%d" % i, ("#e8b030", "#c8241f", "#2f6fa8")[i], rough=0.5)), 0.002)
    G(cyl("gulungan", 0.03, 0.5, (1.4, 0.55, Z + 0.03), mat("gulungan", "#e2d6b8", rough=0.8), rot=(math.pi / 2, 0, 0.3), seg=16), 0.004)
    G(cyl("kompas", 0.045, 0.014, (-1.05, 0.2, Z + 0.007), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), seg=24), 0.003)
    # cahaya: sorot utama ke sisi timur peta (Sumatra–India), isi lembut; per shot
    sp = lampu("sorot_timur", "SPOT", 60, "#ffd9a0", (0.45, -0.25, Z + 1.3)); arahkan(sp, (0.42, 0.15, Z)); sp.data.spot_size = 1.1; sp.data.spot_blend = 0.7
    per_shot(sp.data, "energy", {"3a": 60, "3b": 60, "3c": 75, "4b": 0, "5a": 50})
    sb = lampu("sorot_barat", "SPOT", 0, "#ffd9a0", (-0.3, -0.3, Z + 1.4)); arahkan(sb, (-0.3, 0.1, Z)); sb.data.spot_size = 1.2; sb.data.spot_blend = 0.7
    per_shot(sb.data, "energy", {"5a": 55}, 0.0)
    spc = lampu("sorot_pasifik", "SPOT", 0, "#ffd9a0", (0.55, -0.3, Z + 1.4)); arahkan(spc, (0.5, 0.1, Z)); spc.data.spot_size = 1.25; spc.data.spot_blend = 0.6
    per_shot(spc.data, "energy", {"4b": 90}, 0.0)
    isi = lampu("isi_studio", "AREA", 26, "#ffcf9a", (0.3, -1.6, 1.9), ukuran=2.0)
    per_shot(isi.data, "energy", {"4b": 13}, 26.0)
    lampu("pinggir", "AREA", 14, "#9ab0d8", (1.5, 0.9, Z + 0.6), ukuran=0.8)


def peta(nama, gambar, w, h, shots):
    m = mat_gambar(nama, tekstur(gambar), rough=0.75)
    o = bidang(nama, w, h, tuple(PUSAT), m, rot=(-math.pi / 2, 0, 0))
    al = G(box(nama + "_alas", (w + 0.03, h + 0.03, 0.003), tuple(PUSAT - Vector((0, 0, 0.002))), mat("karton_peta", "#d8cdb0", rough=0.8), bevel=0), 0.0015)
    for x in (o, al): U.tampak_shot(x, shots)


def label(nama, loc, shots, s=1.0):
    """Label kertas kecil bertiang pin, condong menghadap kamera (dari −Y, atas). Kembalikan root."""
    root = empty("lbl_" + nama, tuple(loc))
    rod(f"lbl_{nama}_pin", (0, 0, 0), (0, 0.012, 0.03 * s), 0.0012, mat("jarum", "#c8c8c8", metal=0.9, rough=0.2), parent=root, seg=6)
    m = mat_gambar("lbl_" + nama, tekstur(f"lbl_{nama}.png"), rough=0.8)
    b = bidang(f"lbl_{nama}_kertas", 0.09 * s, 0.0277 * s, (0, 0.012, 0.042 * s), m, rot=(-0.75, 0, 0), parent=root)
    G(box(f"lbl_{nama}_alas", (0.092 * s, 0.0015, 0.0295 * s), (0, 0.0135, 0.0415 * s), mat("karton_peta", "#d8cdb0", rough=0.8), rot=(-0.75, 0, 0), parent=root, bevel=0), 0.001)
    U.tampak_shot(root, shots)
    return root


def kedut(root, f):
    P.gerak(root, [(f - 2, (1, 1, 1)), (f + 2, (1.35, 1.35, 1.35)), (f + 6, (0.92, 0.92, 0.92)), (f + 10, (1, 1, 1))], "scale")


def pelampung(nama, loc, s=1.0):
    """Pelampung/stasiun miniatur: badan kuning, tiang, lampu kecil. Kembalikan (root, input emisi lampu)."""
    root = empty(nama, tuple(Vector(loc) + Vector((0, 0, 0.0015))))
    G(cyl(nama + "_badan", 0.011 * s, 0.01 * s, (0, 0, 0.005 * s), mat("pelampung", "#f2c230", rough=0.4), parent=root, seg=14, bevel=0.001), 0.0012)
    rod(nama + "_tiang", (0, 0, 0.01 * s), (0, 0, 0.032 * s), 0.0015 * s, mat("jarum", "#c8c8c8", metal=0.9, rough=0.2), parent=root, seg=6)
    m = mat("lampu_" + nama, "#ff7a3a", rough=0.3, emit="#ffb060", strength=0.0)
    sphere(nama + "_lampu", 0.0045 * s, (0, 0, 0.034 * s), m, seg=10, parent=root)
    return root, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def benang(nama, p0, p1, m, lengkung=0.02, n=8):
    obs = []
    for i in range(n):
        a = p0.lerp(p1, i / n) + Vector((0, 0, 0.012 + lengkung * math.sin(math.pi * i / n)))
        b = p0.lerp(p1, (i + 1) / n) + Vector((0, 0, 0.012 + lengkung * math.sin(math.pi * (i + 1) / n)))
        obs.append(rod(f"{nama}_{i}", a, b, 0.0011, m, seg=5))
    return obs


def titik_gempa(loc, shots, f0, f1, kuat=3.0):
    m = mat("gempa", "#c8241f", rough=0.4, emit="#ff3a22", strength=kuat)
    root = empty("gempa", tuple(loc + Vector((0, 0, 0.002))))
    cyl("gempa_titik", 0.008, 0.002, (0, 0, 0), m, parent=root, seg=20, bevel=0)
    for i in range(2):
        t = torus(f"gempa_denyut{i}", 1.0, 0.07, (0, 0, 0.001), m, parent=root, seg=40); t.scale = (0.012, 0.012, 0.002)
        f = f0 + i * 9; keys = [(1, (0.0001,) * 3)]
        while f < f1:
            keys += [(f, (0.008, 0.008, 0.003)), (f + 17, (0.03, 0.03, 0.001)), (f + 18, (0.0001,) * 3)]; f += 18
        P.gerak(t, keys, "scale", interp="LINEAR")
    U.tampak_shot(root, shots)
    return root


def jam_meja(loc):
    """Jam meja bundar berdiri condong (muka menghadap kamera di −Y atas). Kembalikan (root, poros menit, poros jam)."""
    root = empty("jam", tuple(loc)); root.rotation_euler = (-0.75, 0, 0)
    R = 0.042
    G(cyl("jam_badan", R + 0.006, 0.02, (0, 0.012, R + 0.004), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), rot=(math.pi / 2, 0, 0), parent=root, seg=40, bevel=0.002), 0.003)
    bidang("jam_muka", R * 2, R * 2, (0, 0.0015, R + 0.004), mat_gambar("jam_muka", tekstur("jam_muka.png"), rough=0.6, alpha=True), parent=root)
    hit = mat("jarum_jam", "#1b1b1e", rough=0.4)
    pm = empty("jam_menit", (0, 0.0, R + 0.004), root); pj = empty("jam_jam", (0, 0.0005, R + 0.004), root)
    box("jarum_menit", (0.004, 0.001, R * 0.8), (0, 0, R * 0.36), hit, parent=pm, bevel=0)
    box("jarum_jamnya", (0.006, 0.001, R * 0.52), (0, 0, R * 0.22), mat("jarum_merah", "#c8241f", rough=0.4), parent=pj, bevel=0)
    G(box("jam_kaki", (0.05, 0.05, 0.006), (0, 0.05, 0.02), mat("kuningan", "#b8923a", rough=0.3, metal=0.8), rot=(0.75, 0, 0), parent=root, bevel=0.001), 0.002)
    return root, pm, pj


def bangun_hindia():
    peta("peta_hindia", "peta_hindia.png", PW, PH, SH_H)
    g = titik("gempa"); OBJ["g"] = g
    a3, b3 = RANGE["3a"][0], RANGE["3c"][1]
    titik_gempa(g, ["3a", "3b", "3c"], K("3a", "mengguncang") - 4, b3)
    # 3a: benda di meja bergetar
    jam, pm, pj = jam_meja(di_peta(((99.0 - 30) / 82, (-6.5 + 24) / 54))); U.tampak_shot(jam, ["3a", "3b", "3c"]); OBJ["jam"] = jam
    L = {n: label(n, titik(n) + off, ["3a", "3b", "3c"]) for n, off in (("aceh", Vector((-0.012, 0.035, 0))), ("thailand", Vector((0.06, 0.045, 0))),
                                                                       ("srilanka", Vector((-0.035, -0.05, 0))), ("india", Vector((-0.06, 0.03, 0))))}
    f0, f1 = K("3a", "mengguncang") - 3, RANGE["3a"][1] - 6
    r = random.Random(8)
    for ob in [jam] + list(L.values()):
        base = Vector(ob.location); keys = [(RANGE["3a"][0], tuple(base))]
        for f in range(f0, f1, 2):
            k = min(1.0, (f - f0) / 6) * min(1.0, (f1 - f) / 14)
            keys.append((f, tuple(base + Vector((r.uniform(-1, 1) * 0.004 * k, r.uniform(-1, 1) * 0.004 * k, abs(r.uniform(0, 1)) * 0.003 * k)))))
        keys.append((f1 + 2, tuple(base))); P.gerak(ob, keys, interp="LINEAR")
    OBJ["getar"] = (f0, f1)
    # cincin gelombang: lahir di awal 3b, sampai Aceh, lalu Thailand → Sri Lanka → India (3c)
    D = lambda n: (titik(n) - g).length
    f_lahir = RANGE["3b"][0] + 4
    kunci_r = [(f_lahir, 0.004), (K("3b", "Aceh"), D("aceh")), (K("3c", "Thailand"), D("thailand")), (K("3c", "Sri"), D("srilanka")),
               (K("3c", "India"), D("india")), (b3 + 4, D("india") * 1.12)]
    cm = mat("cincin_gelombang", "#ffffff", rough=0.3, emit="#bfeaff", strength=2.2)
    for i, (frac, tunda) in enumerate(((1.0, 0), (0.72, 0), (0.45, 0))):
        t = torus(f"cincin{i}", 1.0, 0.012, tuple(g + Vector((0, 0, 0.004))), cm, seg=72)
        P.gerak(t, [(1, (0.0001,) * 3), (f_lahir - 1, (0.0001,) * 3)] + [(f, (rr * frac, rr * frac, 0.03)) for f, rr in kunci_r], "scale", interp="LINEAR")
        U.tampak_shot(t, ["3b", "3c"])
    kedut(L["aceh"], K("3b", "Aceh")); kedut(L["thailand"], K("3c", "Thailand")); kedut(L["srilanka"], K("3c", "Sri")); kedut(L["india"], K("3c", "India"))
    # jam: 3b jarum menit maju 20 menit; 3c jarum berputar berjam-jam
    fa = K("3b", "Aceh"); c0, c1 = RANGE["3c"][0], RANGE["3c"][1]
    P.gerak(pm, [(1, (0, 0, 0)), (f_lahir, (0, 0, 0)), (fa, (0, math.radians(120), 0)), (c0, (0, math.radians(126), 0)), (c1, (0, math.radians(120 + 360 * 2 + 40), 0))],
            "rotation_euler", interp="LINEAR")
    P.gerak(pj, [(1, (0, 0, 0)), (f_lahir, (0, 0, 0)), (fa, (0, math.radians(10), 0)), (c0, (0, math.radians(10.5), 0)), (c1, (0, math.radians(10 + 63), 0))],
            "rotation_euler", interp="LINEAR")


def bangun_5a():
    a, b, _ = RANGE["5a"]
    st = [di_peta(uv) for uv in TP["hindia"]["stasiun"]]
    f0, f1 = K("5a", "negara-negara") - 6, K("5a", "bersama,", akhir=True)
    hub = di_peta(((77 - 30) / 82, (-6 + 24) / 54))
    bm = mat("benang_hindia", "#f2efe6", rough=0.5, emit="#ffd070", strength=0.0)
    em_b = bm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    P.redup(em_b, [(1, 0.0), (f1 - 8, 0.0), (f1 + 10, 3.0)])
    urut = sorted(range(len(st)), key=lambda i: -st[i].x)                   # dari timur (Indonesia) ke barat (Afrika)
    for k, i in enumerate(urut):
        f = int(f0 + (f1 - f0 - 10) * k / (len(urut) - 1))
        root, em = pelampung(f"st{i}", st[i], s=1.25)
        P.gerak(root, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 4, (1.4,) * 3), (f + 8, (1, 1, 1))], "scale")
        P.redup(em, [(1, 0.0), (f + 4, 0.0), (f + 8, 6.0)])
        U.tampak_shot(root, ["5a"])
        if not k: continue
        dekat = min(urut[:k], key=lambda j: (st[j] - st[i]).length)          # sambung ke stasiun terdekat yang sudah ada
        for o in benang(f"bn{i}", st[i], st[dekat], bm, lengkung=0.012, n=6):
            P.gerak(o, [(1, (0.0001,) * 3), (f + 3, (0.0001,) * 3), (f + 9, (1, 1, 1))], "scale"); U.tampak_shot(o, ["5a"])


def bangun_4b():
    a, b, _ = RANGE["4b"]
    peta("peta_dua", "peta_dua.png", PW2, PH2, ["4b"])
    st = [di_peta(uv, PW2, PH2) for uv in TP["dua"]["stasiun"]]
    hw = titik2("hawaii")
    bm = mat("benang_pasifik", "#f2efe6", rough=0.5, emit="#ffd070", strength=3.0)
    for i, p in enumerate(st):
        root, em = pelampung(f"ps{i}", p, s=1.5); em.default_value = 6.0; U.tampak_shot(root, ["4b"])
        ayun(root, "scale", (0.06, 0.06, 0.06), 30 + i % 7, f0=a, f1=b, fase=i, langkah=5, dasar=(1, 1, 1))
        if i:
            for o in benang(f"bp{i}", p, hw, bm, lengkung=0.03, n=7): U.tampak_shot(o, ["4b"])
    label("hawaii", hw + Vector((0.0, 0.05, 0)), ["4b"], s=1.3)
    g2 = titik2("gempa")
    m = mat("gempa2", "#7a1a14", rough=0.5, emit="#ff3a22", strength=0.9)
    d = cyl("gempa2_titik", 0.012, 0.002, tuple(g2 + Vector((0, 0, 0.002))), m, seg=20, bevel=0); U.tampak_shot(d, ["4b"])
    lg = lampu("merah_hindia", "POINT", 0.0, "#ff4a30", tuple(g2 + Vector((0, 0, 0.12))), ukuran=0.05); per_shot(lg.data, "energy", {"4b": 0.6}, 0.0)
    OBJ["hindia2"] = titik2("hindia"); OBJ["pasifik2"] = titik2("pasifik")


def bangun():
    bangun_dunia(); bangun_hindia(); bangun_5a(); bangun_4b()
    g = OBJ["g"]; jam = Vector(OBJ["jam"].location)
    # 3a: sedang, 35 mm, dari atas miring; getar kamera saat gempa
    c, _, _ = cam("3a", (g.x - 0.06, -0.3, Z + 0.86), (g.x - 0.05, 0.1, Z), 35, keys_loc=[(1.0, (g.x - 0.05, -0.26, Z + 0.78))])
    f0, f1 = OBJ["getar"]
    if c:
        for f in range(f0, f1 - 12, 9): getar(c, f, kuat=0.012, lama=9)
    # 3b: dekat ke Sumatra, 50 mm, dorong pelan
    cam("3b", (g.x - 0.01, -0.3, Z + 0.52), (g.x - 0.01, 0.06, Z), 50, keys_loc=[(1.0, (g.x - 0.01, -0.26, Z + 0.46))])
    # 3c: lebar, 28 mm, mundur pelan (Sumatra → India)
    cam("3c", (g.x - 0.13, -0.28, Z + 0.86), (g.x - 0.13, 0.14, Z), 28, keys_loc=[(1.0, (g.x - 0.15, -0.36, Z + 1.08))])
    # 4b: geser dari Pasifik (terang, penuh) ke Samudra Hindia (kosong, gelap)
    pa, hi = OBJ["pasifik2"], OBJ["hindia2"]
    cam("4b", (pa.x, -0.45, Z + 1.15), (pa.x, 0.12, Z), 28, keys_loc=[(0.25, (pa.x, -0.45, Z + 1.15)), (0.8, (hi.x + 0.1, -0.45, Z + 1.15))],
        keys_tgt=[(0.25, (pa.x, 0.12, Z)), (0.8, (hi.x + 0.1, 0.1, Z))])
    # 5a: lebar → sedang, mengitari pelan seluruh Samudra Hindia
    cam("5a", (0.48, -0.4, Z + 0.95), (0.46, 0.1, Z), 28, keys_loc=[(0.15, (0.48, -0.4, Z + 0.95)), (0.8, (-0.22, -0.42, Z + 1.05))],
        keys_tgt=[(0.15, (0.46, 0.1, Z)), (0.8, (-0.22, 0.1, Z))])
