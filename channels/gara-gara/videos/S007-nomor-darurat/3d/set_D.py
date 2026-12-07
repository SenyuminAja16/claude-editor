"""Set D — aula sentral telepon manual London (2c, 4a, 4b, 4c 1935 · 5d, 5e, 5f 1937 siang · 6d malam). Satuan meter, skala tokoh rig
(papan & meja diskalakan 0,75 supaya pas dengan tokoh yang duduk di bangku tinggi).

Deretan 8 papan colokan berjajar di sumbu X (x −6,0…+6,0), muka ke −Y; operator duduk di bangku tinggi y 0,55 menghadap +Y.
Meja khusus 999 (lampu merah besar + klakson) di ujung timur x 8,6. Jendela tinggi di dinding belakang operator (y −3).
Lampu panggilan: bahan bersama per kelompok (nyala tetap, berkedip 2c, tiga lampu 4b) — "sama persis" = kiasan klaim 10.
Operator tidak pernah malas (storyboard "Aturan khusus"): selalu sibuk mencolok/mencabut.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.1)
OBJ = {}
rr = random.Random(37)
S = 0.75                         # skala papan & meja
PAPAN_X = [-5.25 + 1.5 * i for i in range(8)]
KHUSUS = Vector((8.6, 1.0, 0))
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
BANGKU_Z = 0.25                  # akar tokoh dinaikkan: dudukan bangku 0,45 m
OP_Y = 0.42
D1935 = ["2c", "4a", "4b", "4c"]; D1937 = ["5d", "5e", "5f"]; MALAM = ["6d"]


def keys_shot(nilai, bawaan):
    """[(frame awal shot, nilai)] untuk semua shot set ini (CONSTANT) — dipakai kunci_nilai bahan lampu."""
    ks = []
    for n in SET_SHOTS:
        v = nilai.get(n, bawaan); ks.append((RANGE[n][0], v))
    if ks[0][0] != 1: ks.insert(0, (1, ks[0][1]))
    return ks


def bangun_dunia():
    L = Langit("#6a5a48", "#5a4a3a", "#3a3028", 0.6)
    lt = mat_textured("lantai_parket", "#6a4a2e", "#5a3c24", "wood", 2, rough=0.5)
    G(box("lantai", (26, 10, 0.1), (1.5, -1, -0.05), lt, bevel=0))
    dn = mat_textured("dinding_krem", "#d8ccb0", "#cabd9e", "cloth", 10, rough=0.9)
    hj = mat("lis_hijau", "#3a5a48", rough=0.6)
    box("dinding_blk", (26, 0.2, 5), (1.5, 2.2, 2.5), dn, bevel=0)
    box("dinding_timur", (0.2, 10, 5), (11.0, -1, 2.5), dn, bevel=0)
    box("dinding_barat", (0.2, 10, 5), (-8.0, -1, 2.5), dn, bevel=0)
    box("plafon", (26, 10, 0.1), (1.5, -1, 5.0), mat("plafon_aula", "#e4dcc8", rough=0.9), bevel=0)
    box("dado", (26, 0.05, 1.0), (1.5, 2.08, 0.5), hj, bevel=0)
    # dinding jendela (−Y) dengan 6 jendela tinggi; kaca emisi (siang terang, 1935 subuh kelabu, malam biru gelap)
    kaca = mat("kaca_aula", "#c8d4dc", emit="#dfe8ee", strength=1.0)
    OBJ["kaca"] = kaca.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    OBJ["kaca_warna"] = kaca.node_tree.nodes["Principled BSDF"].inputs["Emission Color"]
    xs = [-6.0 + 3.0 * i for i in range(6)]
    for i, x in enumerate(xs):
        box(f"jendela_aula{i}", (1.4, 0.05, 2.8), (x, -3.95, 2.4), kaca, bevel=0)
        for z in (1.0, 3.8): G(box("jendela_lis", (1.6, 0.12, 0.1), (x, -3.9, z), mat("kayu_putih", "#e4ddd0", rough=0.5), bevel=0.01), 0.006)
        box("jendela_tengah", (0.06, 0.08, 2.8), (x, -3.92, 2.4), mat("kayu_putih", "#e4ddd0", rough=0.5), bevel=0)
    x0 = -8.0
    for x in xs + [11.0]:
        w = (x - 0.7) - x0
        if w > 0: box("dinding_dpn", (w, 0.2, 5), (x0 + w / 2, -4.05, 2.5), dn, bevel=0)
        x0 = x + 0.7
    box("dinding_dpn_bawah", (19, 0.2, 1.0), (1.5, -4.05, 0.5), dn, bevel=0)
    box("dinding_dpn_atas", (19, 0.2, 1.2), (1.5, -4.05, 4.4), dn, bevel=0)
    # lampu gantung bola susu
    OBJ["gantung"] = []
    for i, x in enumerate([-5.0, -1.5, 2.0, 5.5, 8.6]):
        rod("tali_lampu", (x, -0.6, 5.0), (x, -0.6, 3.4), 0.01, mat("besi_hitam", "#151515", metal=0.6, rough=0.4))
        m = mat(f"bola_susu{i}", "#f4ecd8", emit="#ffe8b8", strength=2.0)
        sphere(f"bola_lampu{i}", 0.22, (x, -0.6, 3.25), m)
        L_ = lampu(f"gantung{i}", "POINT", 160, "#ffdca0", (x, -0.6, 3.1), ukuran=0.3)
        OBJ["gantung"].append((m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], L_))
    sinar = lampu("sinar_jendela", "AREA", 1200, "#e8eef4", (2.0, -3.6, 3.0), ukuran=14); arahkan(sinar, (2.0, 1.0, 0.8))
    OBJ["sinar"] = sinar
    isi = lampu("isi_aula", "AREA", 500, "#ffe8c8", (2.0, -1.0, 4.8), ukuran=16); arahkan(isi, (2.0, -1.0, 0)); OBJ["isi"] = isi
    # jam dinding besar di atas papan (penanda waktu: 6.32 pagi 1935, siang 1937, malam)
    jm = empty("jam_aula", (1.5, 2.08, 3.7))
    G(cyl("jam_aula_bingkai", 0.42, 0.08, (0, 0, 0), mat("kayu_gelap", "#3a2414", rough=0.5), rot=(math.pi / 2, 0, 0), parent=jm, seg=40), 0.008)
    cyl("jam_aula_muka", 0.37, 0.02, (0, -0.05, 0), mat("muka_jam", "#efe8d8", rough=0.4), rot=(math.pi / 2, 0, 0), parent=jm, seg=40)
    OBJ["jarum"] = []
    for nm, ln in (("pendek", 0.2), ("panjang", 0.3)):
        pv = empty(f"jarum_{nm}", (0, -0.065, 0), jm)
        box(f"jarum_{nm}_b", (0.02, 0.01, ln), (0, 0, ln / 2 - 0.03), mat("jarum_hitam", "#151515"), parent=pv, bevel=0)
        OBJ["jarum"].append(pv)
    jam = {"2c": (6, 32), "4a": (6, 33), "4b": (6, 34), "4c": (6, 34), "5d": (12, 10), "5e": (12, 10), "5f": (12, 11), "6d": (2, 40)}
    pn, pp = OBJ["jarum"]
    per_shot(pn, "rotation_euler", {k: (0, -2 * math.pi * ((h % 12) + m / 60) / 12, 0) for k, (h, m) in jam.items()}, (0, 0, 0))
    per_shot(pp, "rotation_euler", {k: (0, -2 * math.pi * m / 60, 0) for k, (h, m) in jam.items()}, (0, 0, 0))


def bangun_papan():
    papan = []
    for i, x in enumerate(PAPAN_X):
        Pp = Z.papan_colokan(f"papan{i}", (x, 1.0, 0), seed=i + 3)
        Pp["root"].scale = (S, S, S)
        papan.append(Pp)
    OBJ["papan"] = papan
    semua = [o for Pp in papan for o in Pp["lampu"]]
    rr.shuffle(semua)
    # kelompok: nyala tetap (≈40 %), berkedip 2c (satu lampu di papan 3), tiga lampu 4b (papan 3), sisanya mati
    p3 = papan[3]["lampu"]
    kedip = [p3[3 * 16 + 9]]
    tiga = [p3[2 * 16 + 4], p3[4 * 16 + 6], p3[1 * 16 + 11]]
    khusus = set(kedip + tiga)
    nyala = [o for o in semua if o not in khusus and rr.random() < 0.42]
    # siang 1937 lebih sepi, malam gelap
    Z.nyalakan(nyala, "lampu_nyala", "#fff2c8", 4.0, keys_shot({"5d": 2.5, "5e": 2.5, "5f": 4.0, "6d": 0.0}, 4.0))
    a, b, _ = RANGE["2c"]
    kk = [(1, 4.0)] + [(f, 4.0 if (f - a) // 9 % 2 == 0 else 0.0) for f in range(a, b + 2, 9)] + [(b + 1, 4.0)]
    Z.nyalakan(kedip, "lampu_kedip", "#fff2c8", 4.0, kk)
    a4, b4, _ = RANGE["4b"]
    Z.nyalakan(tiga, "lampu_tiga", "#fff2c8", 0.0, [(1, 4.0), (a4, 0.0), (a4 + 10, 4.0), (RANGE["4c"][0], 4.0), (RANGE["5d"][0], 0.0)])
    OBJ["kedip"] = kedip[0]; OBJ["tiga"] = tiga


def bangku(nama, loc):
    root = empty(nama, loc)
    ky = mat_textured("kayu_bangku", "#5a3a22", "#4a2e1a", "wood", 3, rough=0.5)
    G(cyl(nama + "_dudukan", 0.2, 0.05, (0, 0, 0.43), ky, parent=root, seg=20), 0.004)
    for k in range(3):
        a = k * 2 * math.pi / 3
        G(rod(nama + "_kaki", (0.12 * math.cos(a), 0.12 * math.sin(a), 0.42), (0.2 * math.cos(a), 0.2 * math.sin(a), 0), 0.018, ky, parent=root), 0.003)
    G(torus(nama + "_cincin", 0.15, 0.012, (0, 0, 0.18), ky, parent=root), 0.003)
    return root


def operator(nama, x, i, shots, y=OP_Y, rz=math.pi):
    pr = i % 2 == 0
    Q = T(nama, (x, y, BANGKU_Z), rz, kulit=("#f0c8a8", "#e4b896", "#d9a682", "#f2d0b4")[i % 4],
          baju=("#e8e2d4", "#c8d4e0", "#3a3a4a", "#e0d0c8", "#d8d0b8")[i % 5], celana=("#3a3530", "#2a2a3a")[i % 2],
          rambut=("#3a2a1e", "#6a4a2a", "#1a1410", "#8a5a30")[i % 4], gaya_rambut="bun" if pr else "short", seed=800 + i)
    Z.kepala_set(Q)
    bangku(nama + "_bangku", (x, y - 0.08, 0))                        # dudukan di bawah pinggul, betis menggantung di depan
    seketika(Q, F0, **DUDUK, spine=(0.12, 0, 0), shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0), elL=0.8, elR=0.8)
    tampak_shot(Q["root"], shots)
    tampak_shot(bpy.data.objects[nama + "_bangku"], shots)
    return Q


def sibuk(Q, f0, f1, seed, cepat=1.0):
    """Lengan bergantian menjangkau papan (atas/bawah) & meja colokan; kepala ikut ke lampu. Tidak pernah diam lama."""
    r = random.Random(seed); f = f0 + r.randint(0, 10)
    while f < f1:
        sisi = r.choice("LR"); atas = r.random() < 0.55
        sh = (-1.55 if atas else -1.05, r.uniform(0.0, 0.35), 0); el = 0.35 if atas else 0.75
        dur = int(r.randint(7, 11) / cepat)
        pose(Q, f, dur=dur, **{"sh" + sisi: sh, "el" + sisi: el})
        lihat(Q, f, yaw=r.uniform(-0.35, 0.35), pitch=-0.25 if atas else 0.2, dur=6)
        pose(Q, f + dur + int(r.randint(8, 14) / cepat), dur=dur, **{"sh" + sisi: (-0.9, 0.1, 0), "el" + sisi: 0.8})
        f += int(r.randint(14, 24) / cepat)


def bangun_operator():
    ops = []
    for i, x in enumerate(PAPAN_X):
        Q = operator(f"Op{i}", x, i, [s for s in D1935 if not (i == 3 and s in ("4c", "2c"))] + (["5d", "5f"] if i >= 5 else []))
        sibuk(Q, F0, F1, seed=i * 13, cepat=1.0 + 0.1 * (i % 3))
        ekspresi_seketika(Q, F0, "fokus")
        ops.append(Q)
    OBJ["ops"] = ops
    # 4b: operator papan 3 — menoleh dari lampu ke lampu, tangan cepat
    Q = ops[3]; a, b, _ = RANGE["4b"]
    ekspresi(Q, a + 12, "tegang", dur=8)
    for k, (yaw, pitch) in enumerate(((-0.4, -0.35), (0.3, -0.1), (-0.1, -0.45), (0.35, -0.3))):
        lihat(Q, a + 14 + k * 26, yaw=yaw, pitch=pitch, dur=10)


def bangun_tangan_4c():
    """4c: tangan operator (rig tangan detail) ragu di antara dua colokan di meja papan 3; lampu di belakang tajam lalu kabur."""
    a, b, _ = RANGE["4c"]
    Pp = OBJ["papan"][3]["root"]
    bpy.context.view_layer.update()
    c1 = Pp.matrix_world @ Vector((-0.11, -0.35, 0.99)); c2 = Pp.matrix_world @ Vector((0.11, -0.35, 0.99))
    Tg = P.tangan("tangan_4c", tuple(c1 + Vector((0.0, -0.22, 0.09))), rot=(0, 0.35, math.radians(90)), kulit="#f0c8a8", lengan="#e8e2d4")
    P.jari_pose(Tg, a, (0.0, 0.7, 0.8, 0.85), dur=1, jempol=(0, 0, 0.5))
    P.gerak(Tg["root"], [(a, tuple(c1 + Vector((0.0, -0.2, 0.08)))), (a + 18, tuple(c1 + Vector((0.0, -0.13, 0.06)))),
                          (a + 34, tuple(c2 + Vector((0.0, -0.13, 0.06)))), (a + 52, tuple(c1 + Vector((0.03, -0.14, 0.07)))),
                          (b, tuple(c1 + Vector((0.08, -0.15, 0.08))))])
    tampak_shot(Tg["root"], ["4c"])
    OBJ["c1"] = c1


def bangun_khusus():
    """Meja khusus 999 (1937): lampu merah + klakson. 5d nyala pada 'lampu merah', 5e berkedip + klakson bergetar, 5f dicolok → padam.
    6d malam: menyala sejak awal, operator malam mencolok, mendengarkan saluran kosong."""
    Mk = Z.meja_khusus("meja999", tuple(KHUSUS), 0.0)
    Mk["root"].scale = (S, S, S); OBJ["mk"] = Mk
    tampak_shot(Mk["root"], D1937 + MALAM + ["4a"])
    papan_kecil = bpy.data.objects["meja999_panel"]
    bidang("label_999_meja", 0.36, 0.12, (0, -0.006, 1.3), mat_gambar("tex_label_999", tekstur("label_999.png"), emit=0.6), parent=Mk["root"])
    f5d = K("5d", "lampu merah"); a5e, b5e, _ = RANGE["5e"]; a5f, b5f, _ = RANGE["5f"]; a6, b6, _ = RANGE["6d"]
    f_colok = a5f + 22; f_colok6 = a6 + 46
    keys = [(1, 0.0), (RANGE["5d"][0], 0.0), (f5d, 9.0)]
    keys += [(f, 9.0 if (f - a5e) // 5 % 2 == 0 else 2.0) for f in range(a5e, b5e + 1, 5)]
    keys += [(a5f, 9.0), (f_colok, 9.0), (f_colok + 3, 0.0), (a6, 9.0), (f_colok6, 9.0), (f_colok6 + 3, 0.0)]
    P.kunci_nilai(Mk["merah"], keys, konstan=True)
    kunci(Mk["sorot"].data, "energy", [(f, v * 3.0) for f, v in keys], interp="CONSTANT")
    kl = Mk["klakson"]
    for f in range(a5e, b5e + 1, 2):
        kl.rotation_euler = (rr.uniform(-0.04, 0.04), 0, rr.uniform(-0.04, 0.04)); kl.keyframe_insert("rotation_euler", frame=f)
    kl.rotation_euler = (0, 0, 0); kl.keyframe_insert("rotation_euler", frame=b5e + 2)
    # operator meja khusus 1937 (siang) & operator malam
    Qk = operator("OpKhusus", KHUSUS.x, 1, ["5e", "5f"], y=KHUSUS.y - 0.58)          # 5d: meja kosong sesaat, lampu merah jadi pusat
    ekspresi_seketika(Qk, F0, "fokus")
    # 5d: masih melayani papan sebelah (bangku diputar ke barat), menoleh saat lampu merah menyala
    pindah(Qk, RANGE["5d"][0], (KHUSUS.x - 0.85, KHUSUS.y - 0.62, BANGKU_Z), math.pi + 0.9)
    sibuk(Qk, RANGE["5d"][0], f5d - 4, seed=91)
    lihat(Qk, f5d + 2, yaw=-0.9, pitch=-0.2, dur=5); ekspresi(Qk, f5d + 2, "kaget", dur=4)
    # 5f: langsung berputar (dari papan sebelah) dan mencolok
    pindah(Qk, a5f, (KHUSUS.x - 0.35, KHUSUS.y - 0.63, BANGKU_Z), math.pi - 0.6)
    putar(Qk, a5f + 4, math.pi, dur=8)
    pose(Qk, a5f + 8, dur=10, shR=(-1.2, 0.15, 0), elR=0.5, spine=(0.25, 0, 0))
    pose(Qk, f_colok + 10, dur=10, shL=(-1.0, -0.1, 0), elL=1.6)                       # tangan kiri ke kepala-set: mendengarkan
    ekspresi(Qk, f_colok, "fokus", dur=6)
    Qm = operator("OpMalam", KHUSUS.x, 4, MALAM, y=KHUSUS.y - 0.74)
    ekspresi_seketika(Qm, a6, "netral"); seketika(Qm, a6, **DUDUK, spine=(0.18, 0, 0), neck=(0.3, 0, 0), shL=(-0.5, 0.1, 0), shR=(-0.5, 0.1, 0), elL=1.4, elR=1.4)
    kedip_acak(Qm, a6, b6) if "kedip_acak" in globals() else None
    pose(Qm, a6 + 8, dur=10, spine=(0.08, 0, 0), neck=(0.0, 0, 0))                     # mengangkat kepala
    ekspresi(Qm, a6 + 10, "kaget", dur=5)
    pose(Qm, a6 + 30, dur=12, shR=(-1.2, 0.15, 0), elR=0.5)                            # meraih colokan
    pose(Qm, f_colok6 + 8, dur=10, shL=(-1.0, -0.1, 0), elL=1.6)                       # mendengarkan
    ekspresi(Qm, f_colok6 + 20, "khawatir", dur=14)
    lihat(Qm, f_colok6 + 30, yaw=0.25, pitch=0.05, dur=12)
    OBJ["Qk"] = Qk; OBJ["Qm"] = Qm
    # kabel colokan yang dimasukkan (5f / 6d): muncul tegak di depan lampu merah setelah dicolok
    bpy.context.view_layer.update()
    for nm, f, shots in (("kabel_5f", f_colok, ["5f"]), ("kabel_6d", f_colok6, MALAM)):
        o = rod(nm, tuple(Mk["root"].matrix_world @ Vector((0.38, -0.35, 0.95))), tuple(Mk["root"].matrix_world @ Vector((0.1, -0.05, 1.5))),
                0.006, mat("kabel_kain", "#3a2a1e", rough=0.8))
        tampak(o, 1, False); tampak(o, f, True)
        if nm == "kabel_5f": tampak(o, RANGE["6d"][0], False)


def bangun_cahaya_waktu():
    """1935 subuh kelabu · 1937 siang terang · malam: hanya lampu gantung ujung + bulan."""
    kc = OBJ["kaca"]; kw = OBJ["kaca_warna"]
    P.kunci_nilai(kc, keys_shot({"5d": 3.0, "5e": 3.0, "5f": 3.0, "6d": 0.25}, 1.0), konstan=True)
    for k, (s, v) in enumerate((("6d", (*lin("#2a3a6a"), 1)), )): pass
    per_shot(OBJ["sinar"].data, "energy", {"5d": 2600, "5e": 2600, "5f": 2600, "6d": 120}, 900)
    per_shot(OBJ["sinar"].data, "color", {"6d": (0.55, 0.65, 1.0)}, (0.91, 0.93, 0.96))
    per_shot(OBJ["isi"].data, "energy", {"6d": 40, "5d": 700, "5e": 700, "5f": 700}, 500)
    for i, (inp, L_) in enumerate(OBJ["gantung"]):
        malam = 1.0 if i == 4 else 0.0
        P.kunci_nilai(inp, keys_shot({"6d": 2.0 * malam, "5d": 0.6, "5e": 0.6, "5f": 0.6}, 2.0), konstan=True)
        per_shot(L_.data, "energy", {"6d": 160 * malam, "5d": 50, "5e": 50, "5f": 50}, 160)


def bangun_kamera():
    papan = OBJ["papan"]; p3 = papan[3]["root"]
    bpy.context.view_layer.update()
    kd = OBJ["kedip"].matrix_world.translation
    # 2c: dekat samping papan 3, geser pelan menyusuri lampu sampai lampu berkedip di tengah
    cam("2c", tuple(kd + Vector((0.6, -0.5, 0.1))), tuple(kd + Vector((0.1, 0, 0.0))), 50,
        keys_loc=[(1.0, tuple(kd + Vector((0.4, -0.58, 0.08))))], keys_tgt=[(1.0, tuple(kd + Vector((0.0, 0, 0.0))))], dof=(OBJ["kedip"], 1.4), goyang=0.0008)
    # tangan operator (rig tangan detail) sedang mencolok kabel lain di meja, di bawah bingkai lampu
    a, b, _ = RANGE["2c"]
    Tg = P.tangan("tangan_2c", tuple(kd + Vector((0.25, -0.42, -0.5))), rot=(0, 0.5, math.radians(90)), kulit="#f0c8a8", lengan="#e8e2d4")
    P.jari_pose(Tg, a, (0.5, 0.85, 0.9, 0.9), dur=1, jempol=(0, 0, 0.6))
    P.gerak(Tg["root"], [(a, tuple(kd + Vector((0.25, -0.42, -0.5)))), (a + 30, tuple(kd + Vector((0.18, -0.3, -0.42)))),
                          (a + 44, tuple(kd + Vector((0.18, -0.24, -0.4))))])
    tampak_shot(Tg["root"], ["2c"])
    # 4a: lebar dari atas belakang operator, geser menyusuri deretan
    cam("4a", (-6.5, -2.8, 3.6), (-3.0, 1.0, 1.0), 24, keys_loc=[(1.0, (1.5, -2.9, 3.5))], keys_tgt=[(1.0, (5.0, 1.0, 1.0))], goyang=0.001)
    # 4b: operator papan 3 dari depan-serong (kamera di celah antar-papan, setinggi kepala)
    Q = OBJ["ops"][3]
    cam("4b", (PAPAN_X[3] + 0.75, -0.75, 1.55), (PAPAN_X[3] - 0.05, 1.0, 1.2), 40, dof=(OBJ["tiga"][0], 1.9), goyang=0.0025)
    # 4c: dekat rendah samping meja colokan, fokus pindah dari lampu ke jari
    c1 = OBJ["c1"]
    c, r_, t = cam("4c", tuple(c1 + Vector((0.55, -0.42, 0.04))), tuple(c1 + Vector((-0.05, 0.1, 0.12))), 55, goyang=0.0008)
    try:
        c.data.dof.use_dof = True; c.data.dof.aperture_fstop = 1.6
        a, b, _ = RANGE["4c"]
        d_lampu = (Vector(c1 + Vector((0.55, -0.42, 0.04))) - (p3.matrix_world @ Vector((0, -0.02, 1.4)))).length
        d_jari = (Vector((0.55, -0.42 + 0.13, -0.02))).length
        kunci(c.data.dof, "focus_distance", [(a, d_lampu), (a + 20, d_lampu), (a + 36, d_jari)])
        c.data.dof.focus_object = None
    except Exception as e: print("dof 4c", e)
    # 5d: sedang rendah depan meja khusus, dorong pelan
    mk = OBJ["mk"]["root"]
    cam("5d", (KHUSUS.x - 2.0, KHUSUS.y - 1.4, 0.7), (KHUSUS.x, KHUSUS.y, 1.15), 35, keys_loc=[(1.0, (KHUSUS.x - 1.5, KHUSUS.y - 1.05, 0.75))], goyang=0.0012)
    # 5e: dekat samping klakson
    kl = OBJ["mk"]["klakson"]; bpy.context.view_layer.update(); pk = kl.matrix_world.translation
    cam("5e", tuple(pk + Vector((0.7, -0.6, -0.05))), tuple(pk + Vector((-0.05, 0, -0.12))), 55, dof=(kl, 1.4), goyang=0.002)
    # 5f: sedang tinggi dari belakang operator khusus; papan sebelah (lampu putih antre) di kiri bingkai
    cam("5f", (KHUSUS.x + 0.6, KHUSUS.y - 2.3, 2.2), (KHUSUS.x - 0.5, KHUSUS.y, 1.1), 35, goyang=0.0012)
    # 6d: sedang sejajar samping-depan, dorong pelan ke wajah operator malam
    Qm = OBJ["Qm"]
    cam("6d", (KHUSUS.x + 2.3, KHUSUS.y - 1.4, 1.25), (KHUSUS.x - 0.1, KHUSUS.y - 0.4, 1.0), 40,
        keys_loc=[(1.0, (KHUSUS.x + 1.75, KHUSUS.y - 1.1, 1.2))], dof=(Qm["head"], 2.2), goyang=0.0015)
    lm = lampu("lampu_meja_malam", "POINT", 6, "#ffd08a", (KHUSUS.x + 0.5, KHUSUS.y - 0.05, 0.95), ukuran=0.15)
    per_shot(lm.data, "energy", {"6d": 6}, 0)
    kunci_m = lampu("kunci_malam", "AREA", 0, "#9ab0e0", (KHUSUS.x + 1.8, KHUSUS.y - 1.8, 2.2), ukuran=1.5); arahkan(kunci_m, (KHUSUS.x, KHUSUS.y - 0.5, 1.0))
    per_shot(kunci_m.data, "energy", {"6d": 60}, 0)


def bangun():
    bangun_dunia(); bangun_papan(); bangun_operator(); bangun_tangan_4c(); bangun_khusus(); bangun_cahaya_waktu(); bangun_kamera()
