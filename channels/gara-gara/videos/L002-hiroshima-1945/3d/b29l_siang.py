"""B29L siang — Enola Gay dari luar, pagi 6 Agustus 1945 (babak 3).
13k di atas awan pagi · 15c kota dari atas · 15f pandangan bidikan (jembatan T) · 15g pintu bom membuka · 15i belok tajam ·
15j bom jatuh menjauh · 17d/17e awan jamur di belakang pesawat yang menjauh.
Pesawat diam di titik asal (hidung −Y). Dunia (kota, awan, jamur) bergeser +Y ±97 m/dtk; posisinya diatur per shot (C_SHOT)
supaya sudut kamera tiap shot benar. Kota = bidang bertekstur hiro_udara.png (8 km) di z −9400."""
import math, random
import bpy
from umum import *
import jamur as J
from mathutils import Vector

ZG = -9400.0
C_SHOT = {"13k": (0, 0), "15c": (300, -6200), "15f": (150, -311), "15g": (0, -5000), "15i": (0, 3000),
          "15j": (150, -900), "17d": (150, 18000), "17e": (150, 18000), "20b": (0, 0), "20e": (0, 0)}
KOKURA = ("20b", "20e")
LANGIT = {"13k": ("#f0c090", "#8aa8d0", "#2e5a9a", 1.4)}
LANGIT.update({n: ("#d8e4ee", "#8cb2dc", "#3466a6", 1.7) for n in ("15c", "15f", "15g", "15i", "15j")})
LANGIT.update({n: ("#e2e6ea", "#9cbce0", "#3a6cac", 1.8) for n in ("17d", "17e")})
LANGIT.update({n: ("#d0d4d8", "#a8bcd0", "#4a72a8", 1.5) for n in KOKURA})


def _ada(*nn):
    return [n for n in nn if n in RANGE]


def _bom(nama):
    hitam = mat("bom_luar", "#3c4138", rough=0.38, metal=0.35)
    r = empty(nama, (0, 0, 0))
    cyl(nama + "_badan", 0.36, 2.4, (0, 0, 0), hitam, rot=(math.pi / 2, 0, 0), parent=r, seg=32)
    sphere(nama + "_hidung", 0.36, (0, -1.2, 0), hitam, scale=(1, 0.75, 1), parent=r, seg=32)
    box(nama + "_ekor", (0.62, 0.55, 0.62), (0, 1.45, 0), hitam, parent=r, bevel=0.02)
    return r


def bangun_siang(LM, E, malam):
    D = _ada(*C_SHOT)
    if not D: return
    LM["langit"].atur({n: LANGIT[n] for n in D})
    # benda malam hanya di shot malam
    for o in list(bpy.data.objects):
        if (o.name.startswith("lp_") or o.name in ("gerak_dunia", "awan_dekat")) and o.parent is None:
            tampak_shot(o, malam)
    for o in list(bpy.data.objects):
        if o.type == "LIGHT" and (o.name.startswith("lp_") or o.name == "isi_bulan"):
            per_shot(o.data, "energy", {n: o.data.energy for n in malam}, 0.0)

    def surya(nama, arah, energi, warna, shots):
        d = Vector(arah).normalized()
        s = lampu(nama, "SUN", energi, warna, tuple(d * 10)); arahkan(s, (0, 0, 0)); s.data.angle = math.radians(1.2)
        per_shot(s.data, "energy", {n: energi for n in shots}, 0.0)
    surya("lsurya_pagi", (0.6, -1.0, 0.18), 4.0, "#ffd8a8", _ada("13k"))
    surya("lsurya_siang", (0.8, -0.6, 0.7), 5.0, "#fff2dc", _ada("15c", "15f", "15g", "15i", "15j", "17d", "17e", "20b", "20e"))

    # ---------------------------------------------------------------- dunia bergeser
    dunia = empty("dunia_siang", (0, 0, 0))
    for n in D:
        a, b = RANGE[n][0], RANGE[n][1]
        cx, cy = C_SHOT[n]
        kunci(dunia, "location", [(a, (cx, cy, 0)), (b, (cx, cy + 97.0 * (b - a) / 30, 0))], "LINEAR")
    lt = box("laut_siang_l", (400000, 400000, 1), (0, 0, ZG - 40), mat("laut_siang", "#35607e", rough=0.3, spec=0.5), bevel=0, parent=dunia)
    tampak_shot(lt, [n for n in D if n not in KOKURA])
    darat = box("darat_siang", (120000, 62800, 1), (0, 28600, ZG - 20), mat("darat_siang", "#7f7a5c", rough=0.9), bevel=0, parent=dunia)
    kota = bidang("kota_udara", 8000, 8000, (0, 500, ZG), mat_gambar("kota_udara_m", tekstur("hiro_udara.png"), rough=0.9),
                  rot=(-math.pi / 2, 0, 0), parent=dunia)
    tampak_shot(darat, [n for n in D if n not in ("13k",) + KOKURA]); tampak_shot(kota, [n for n in D if n not in ("13k",) + KOKURA])
    rr = random.Random(12)
    aw = empty("awan_siang", (0, 0, -7000), dunia)
    m_aw = mat("awan_kumulus_l", "#f2f4f6", rough=1.0, emit="#c8d4e4", strength=0.15)
    for c in range(320):
        cx = rr.uniform(-25000, 25000); cy = rr.uniform(-40000, 40000); R0 = rr.uniform(250, 700)
        if abs(cx) < 1600 and -2000 < cy < 1500: continue          # sasaran terbuka (awan < 3/10)
        for q in range(rr.randint(5, 9)):
            o = sphere(f"kuml{c}_{q}", R0 * rr.uniform(0.45, 0.85), (cx + rr.gauss(0, R0 * 0.7), cy + rr.gauss(0, R0 * 0.6), rr.uniform(0, R0 * 0.55)),
                       m_aw, scale=(1.15, 1.0, 0.8), seg=14, parent=aw)
            o.visible_shadow = False
    tampak_shot(aw, [n for n in D if n not in KOKURA])
    kk = _ada(*KOKURA)
    if kk:                                                          # Kokura 9 Agustus: hamparan awan rapat + asap kelabu menutup kota
        ak = empty("awan_kokura", (0, 0, -6000), dunia)
        m_k = [mat(f"awan_kokura_m{k}", c, rough=1.0, emit=c, strength=0.12) for k, c in enumerate(("#e8eaec", "#d0d2d4", "#b8b6b2"))]
        for c in range(1500):
            luas = c < 600
            cx = rr.uniform(-3500, 3500) if luas else rr.uniform(-16000, 16000); cy = rr.uniform(-5000, 2000) if luas else rr.uniform(-22000, 12000)
            R0 = rr.uniform(150, 420) if luas else rr.uniform(300, 800)
            for q in range(rr.randint(4, 7)):
                o = sphere(f"kumk{c}_{q}", R0 * rr.uniform(0.5, 0.9), (cx + rr.gauss(0, R0 * 0.7), cy + rr.gauss(0, R0 * 0.6), rr.uniform(0, R0 * 0.45)),
                           m_k[(c + q) % 3], scale=(1.2, 1.0, 0.7), seg=16, parent=ak)
                o.visible_shadow = False
        m_asap = mat("asap_kokura", "#7a7672", rough=1.0)
        for c in range(90):                                         # asap pabrik kelabu bercampur awan
            cx = rr.uniform(-3000, 3000); cy = rr.uniform(-5000, 1500); R0 = rr.uniform(150, 350)
            o = sphere(f"asapk{c}", R0, (cx, cy, rr.uniform(60, 400)), m_asap, scale=(1.6, 1.2, 0.5), seg=12, parent=ak); o.visible_shadow = False
        dasar = box("dasar_kokura", (400000, 400000, 1), (0, 0, -40), mat("dasar_awan_k", "#d4d8dc", rough=1.0, emit="#c8ccd2", strength=0.2), bevel=0, parent=ak)
        tampak_shot(ak, kk)
    if "13k" in RANGE:                                              # hamparan awan pagi tepat di bawah pesawat (13k)
        ap = empty("awan_pagi", (0, 0, -260), dunia)
        m_ap = mat("awan_pagi_m", "#fbeee2", rough=1.0, emit="#f0c8a8", strength=0.25)
        for c in range(420):
            cx = rr.uniform(-5000, 2500); cy = rr.uniform(-6000, 6000); R0 = rr.uniform(40, 140)
            if abs(cx) < 60: continue
            for q in range(rr.randint(4, 7)):
                o = sphere(f"kump{c}_{q}", R0 * rr.uniform(0.5, 0.9), (cx + rr.gauss(0, R0 * 0.7), cy + rr.gauss(0, R0 * 0.6), rr.uniform(0, R0 * 0.5)),
                           m_ap, scale=(1.2, 1.0, 0.75), seg=12, parent=ap)
                o.visible_shadow = False
        tampak_shot(ap, ["13k"])
    ada17 = _ada("17d", "17e")
    if ada17:
        jm = J.awan_jamur("jamur_l", (-150, 300, ZG), tinggi=11500, lebar_topi=6200, seed=5, pijar="#c0603a", pijar_kuat=0.35,
                          f_tumbuh=RANGE[ada17[0]][0] - 300, lama_tumbuh=600)
        jm.parent = dunia
        mpj = bpy.data.materials.get("jamur_l_pijar")
        if mpj: mpj.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin("#8a7268"), 1)
        tampak_shot(jm, ada17)

    # ---------------------------------------------------------------- aksi pesawat
    if "15g" in RANGE:
        a, b = RANGE["15g"][0], RANGE["15g"][1]
        for e, sx in zip(E["pintu"], (-1, 1)):
            kunci(e, "rotation_euler", [(a + 15, (0, 0, 0)), (a + 45, (0, -sx * 1.4, 0))])
            kunci(e, "rotation_euler", [(b + 1, (0, 0, 0))], "CONSTANT")
    if "15i" in RANGE:
        a, b = RANGE["15i"][0], RANGE["15i"][1]
        kunci(E["root"], "rotation_euler", [(a - 1, (0, 0, 0)), (a + 8, (0, 0, 0)), (a + 40, (-0.14, 0.55, 0.05)), (b, (-0.08, 1.0, 0.45))])
        kunci(E["root"], "rotation_euler", [(b + 1, (0, 0, 0))], "CONSTANT")
    if "15j" in RANGE:
        a, b = RANGE["15j"][0], RANGE["15j"][1]
        bm = _bom("bom_jatuh")
        keys = []
        for f in range(a, b + 1, 6):
            t = (f - a) / 30
            keys.append((f, (0, -1.0 + 0.8 * t, -3.5 - 0.5 * 9.8 * t * t)))
        kunci(bm, "location", keys, "LINEAR")
        kunci(bm, "rotation_euler", [(a, (0.0, 0, 0)), (b, (-0.5, 0.1, 0))])
        tampak_shot(bm, ["15j"])

    # ---------------------------------------------------------------- kamera
    if "20b" in SET_SHOTS:
        c = cam("20b", (0, -11, -1.6), (0, -11.5, -1000), 45, keys_lens=[(1.0, 55)], goyang=0.001)[0]
        hitam = mat("garis_bidik", "#000000", emit="#000000", strength=0)
        for k, (w, h) in enumerate(((0.09, 0.00025), (0.00025, 0.06))):
            box(f"silang20b{k}", (w, h, 0.0001), (0, 0, -0.1), hitam, parent=c, bevel=0)
        for k in range(-4, 5):
            if k: box(f"skala20b{k}", (0.0002, 0.0015, 0.0001), (k * 0.004, 0, -0.1), hitam, parent=c, bevel=0)
    if "20e" in SET_SHOTS:
        a, b = RANGE["20e"][0], RANGE["20e"][1]
        kunci(E["root"], "rotation_euler", [(a - 1, (0, 0, 0)), (a + 5, (0, 0, 0)), (a + 40, (0, -0.5, 0.15)), (b, (0, -0.55, 0.6))])
        if "15i" not in SET_SHOTS or True:
            kunci(E["root"], "rotation_euler", [(b + 1, (0, 0, 0))], "CONSTANT")
        cam("20e", (60, -60, 6), (0, -5, -2), 35, keys_loc=[(1.0, (70, -30, 4))], goyang=0.0015)
    if "13k" in RANGE:
        cam("13k", (-110, 8, 4), (0, -2, 0), 50, keys_loc=[(1.0, (-108, 2, 5))], goyang=0.0015)
    if "15c" in RANGE:
        cam("15c", (40, 70, 60), (0, -5700, ZG), 35, keys_loc=[(1.0, (45, 60, 64))], goyang=0.0015)
    if "15f" in RANGE:
        c = cam("15f", (0, -11, -1.6), (0, -11.5, ZG), 85, keys_lens=[(1.0, 115)], goyang=0.001)[0]
        hitam = mat("garis_bidik", "#000000", emit="#000000", strength=0)
        for k, (w, h) in enumerate(((0.09, 0.00025), (0.00025, 0.06))):
            box(f"silang{k}", (w, h, 0.0001), (0, 0, -0.1), hitam, parent=c, bevel=0)
        for k in range(-4, 5):
            if k: box(f"skala_bidik{k}", (0.0002, 0.0015, 0.0001), (k * 0.004, 0, -0.1), hitam, parent=c, bevel=0)
    if "15g" in RANGE:
        cam("15g", (-15, 6, -8), (0, -1, -1.3), 35, keys_loc=[(1.0, (-14, 3, -8.5))], goyang=0.0015)
    if "15i" in RANGE:
        cam("15i", (-75, -35, -4), (0, -2, 0), 35, keys_loc=[(1.0, (-70, -20, -2))], goyang=0.0015)
    if "15j" in RANGE:
        cam("15j", (0.2, 1.0, -2.2), (0, -6, ZG), 50, goyang=0.001)
    if "17d" in RANGE:
        cam("17d", (-55, -420, 30), (0, 15000, -2500), 24, keys_loc=[(1.0, (-65, -520, 34))], goyang=0.0015)
    if "17e" in RANGE:
        cam("17e", (250, -350, -900), (0, 16000, -1000), 24, keys_loc=[(1.0, (250, -350, -650))], goyang=0.0015)
    for o in bpy.data.objects:
        if o.type == "CAMERA" and o.name[1:4] in D: o.data.clip_end = 150000; o.data.clip_start = 0.05 if o.name[1:4] in ("15f", "20b") else 2.0
