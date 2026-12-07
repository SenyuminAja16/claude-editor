"""Set B — auditorium teater Chicago 1903 (1a api · 3b, 3c pertunjukan). Satuan meter. GENERIK bergaya Iroquois (emas & merah,
dua balkon), bukan rekonstruksi persis (storyboard.md "Aturan khusus": tanpa korban; anak hanya dari belakang & jauh).

Lengkung proscenium di y = 0 (lubang x −6…6, z 1,1…10); panggung y 0…11 (lantai z 1,1), latar malam bulan di y 10.
Lantai bawah: 16 baris (y −2,8…−17), tiga blok dipisah dua lorong (x ±3,2). Balkon 1: tepi y −13, z 5,5; balkon 2: tepi y −17, z 10.
Lampu gantung kristal di (0, −8, 13). Dinding samping x ±11, plafon z 16, dinding belakang y −27.
1a (B-api): tirai & border di atas panggung terbakar, asap merambat di bawah plafon ke arah penonton, cahaya jingga; siluet berdiri.
3b: lampu ruang diredupkan, panggung biru; dari belakang balkon 1, geser menyusuri balkon. 3c: dari barisan depan, para pemain bernyanyi.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import teater as TT

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.1)
OBJ = {}; TKH = {}
rr = random.Random(1903)
PANGGUNG_Z = 1.1
BARIS = [(-2.8 - i * 0.95, i * 0.06) for i in range(16)]            # (y, z) lantai bawah
BLOK = [(-8.6, 9), (-2.52, 9), (3.88, 9)]                            # (x awal, jumlah kursi)


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun_dunia():
    L = Langit("#1a1410", "#1a1410", "#120e0c", 0.2)
    emas = TT.EMAS(); bl = TT.BELUDRU()
    damask = mat_textured("damask", "#6a1a1e", "#561418", "cloth", 22, rough=0.85)
    krem = mat_textured("plester_krem", "#d8c49a", "#c8b48a", "cloth", 8, rough=0.8)
    karpet = mat_textured("karpet_merah", "#5a1418", "#481014", "cloth", 18, rough=0.95)
    # ---- lantai bawah berundak + karpet lorong
    for i, (y, z) in enumerate(BARIS):
        box("undak", (22, 0.95, 0.2 + z), (0, y, (z - 0.2) / 2 + 0.1 - 0.1), karpet, bevel=0)
    G(box("lantai_depan", (22, 3, 0.1), (0, -1.2, -0.05), karpet, bevel=0))
    box("lantai_belakang", (22, 12, 0.2), (0, -22, 0.9), karpet, bevel=0)
    # ---- dinding samping, loge, pilaster
    for sx in (-1, 1):
        G(box("dinding_samping", (0.3, 30, 16), (sx * 11, -12, 8), damask, bevel=0), 0.02)
        for y in range(-3, -27, -4):
            G(box("pilaster", (0.4, 0.5, 16), (sx * 10.8, y, 8), emas, bevel=0.05), 0.012)
            lampu_dinding = sphere("lampu_dinding", 0.16, (sx * 10.5, y - 2, 4.2), mat("bohlam_dinding", "#fff0d0", emit="#ffd890", strength=3.0), seg=10)
            OBJ.setdefault("bohlam", []).append(lampu_dinding)
        for z in (3.2, 7.0):                                          # loge di dekat panggung
            lg = empty("loge", (sx * 9.6, -4.2, z))
            G(box("loge_lantai", (2.4, 3.4, 0.3), (0, 0, 0), emas, parent=lg, bevel=0.05), 0.012)
            G(box("loge_depan", (0.2, 3.4, 1.0), (-sx * 1.1, 0, 0.6), bl, parent=lg, bevel=0.05), 0.01)
            G(box("loge_lis", (0.3, 3.5, 0.12), (-sx * 1.1, 0, 1.15), emas, parent=lg, bevel=0.04), 0.008)
            TT.tirai_lipit("loge_tirai", 3.0, 2.2, (sx * 0.6, 0, 0.2), bl, rotz=math.pi / 2, parent=lg, seed=int(z * 10))
    G(box("dinding_belakang", (22.4, 0.3, 16), (0, -27.2, 8), damask, bevel=0))
    plafon = box("plafon", (22.4, 30, 0.3), (0, -12, 16.1), krem, bevel=0)
    for y in range(-2, -27, -3):                                      # kaset plafon emas
        G(box("balok_plafon", (21.6, 0.3, 0.4), (0, y, 15.8), emas, bevel=0.04), 0.01)
    for x in (-7, -3.5, 0, 3.5, 7):
        G(box("balok_plafon_x", (0.3, 28, 0.4), (x, -12, 15.8), emas, bevel=0.04), 0.01)
    G(cyl("kubah", 4.0, 0.3, (0, -8, 15.7), M_("kubah_biru", "#3a5a7a", rough=0.6), seg=40), 0.01)
    G(torus("kubah_lis", 4.0, 0.15, (0, -8, 15.55), emas, seg=48), 0.008)
    OBJ["kristal"] = TT.lampu_kristal("kristal", (0, -8, 13.2), s=1.3, kuat=1.2)
    # ---- balkon 1 & 2 (berundak, tepi melengkung kecil diwakili lis emas)
    for b, (y0, z0, nb, naik) in enumerate(((-13.0, 4.5, 10, 0.38), (-19.0, 11.0, 8, 0.5))):
        for i in range(nb):
            y = y0 - i * 0.95; z = z0 + i * naik
            box(f"balkon{b}_undak", (21.4, 0.95, 0.4), (0, y - 0.475, z - 0.2), karpet, bevel=0)
            OBJ.setdefault("baris_balkon", []).append((b, y - 0.45, z))
        G(box(f"balkon{b}_tepi", (21.4, 0.25, 1.0), (0, y0 + 0.1, z0 + 0.3), bl, bevel=0.05), 0.012)
        G(box(f"balkon{b}_lis", (21.6, 0.4, 0.18), (0, y0 + 0.12, z0 + 0.85), emas, bevel=0.05), 0.01)
        G(box(f"balkon{b}_lis_bawah", (21.6, 0.5, 0.3), (0, y0 + 0.1, z0 - 0.35), emas, bevel=0.05), 0.012)
        box(f"balkon{b}_bawah", (21.4, nb * 0.95 + 1, 0.2), (0, y0 - nb * 0.475, z0 - 0.5), krem, bevel=0)
        for x in range(-9, 10, 3):
            sphere(f"balkon{b}_bohlam", 0.08, (x, y0 + 0.25, z0 + 0.95), mat("bohlam_balkon", "#fff0d0", emit="#ffd890", strength=3.0), seg=8)
    # ---- proscenium
    for sx in (-1, 1):
        G(box("pros_tiang", (1.6, 1.0, 11.5), (sx * 6.8, -0.3, 5.75), emas, bevel=0.08), 0.014)
        G(box("pros_tiang_dalam", (0.4, 1.2, 10.4), (sx * 6.05, -0.3, 5.2), M_("emas_tua", "#a87a2a", metal=0.7, rough=0.4), bevel=0.05), 0.01)
        G(cyl("pros_tiang_bundar", 0.35, 9.5, (sx * 7.2, -0.9, 5.4), emas, seg=20), 0.012)
        for z in (2.5, 5.5, 8.5):
            G(sphere("pros_medali", 0.4, (sx * 6.8, -0.85, z), emas, scale=(1, 0.4, 1), seg=16), 0.008)
    G(box("pros_atas", (15.2, 1.0, 2.2), (0, -0.3, 11.1), emas, bevel=0.1), 0.016)
    G(box("pros_atas_lis", (15.6, 1.2, 0.3), (0, -0.35, 12.3), emas, bevel=0.06), 0.012)
    for x in range(-6, 7, 2):
        G(sphere("pros_ukir", 0.32, (x, -0.85, 11.1), emas, scale=(1, 0.4, 1), seg=12), 0.006)
    # lambrekin merah di atas lubang + tirai utama tersibak
    TT.tirai_lipit("lambrekin", 12.4, 1.4, (0, 0.2, 8.7), bl, lipit=0.3, r=0.16, seed=3)
    for sx in (-1, 1):
        TT.tirai_lipit("tirai_utama", 1.6, 8.9, (sx * 5.4, 0.35, PANGGUNG_Z), bl, lipit=0.16, r=0.13, seed=5 + sx)
    # ---- panggung, lubang orkestra, lampu kaki
    lp = mat_textured("lantai_panggung", "#6a4a30", "#5a3e26", "wood", 3, rough=0.6)
    G(box("panggung", (18, 11, PANGGUNG_Z), (0, 5.5, PANGGUNG_Z / 2), lp, bevel=0), 0.012)
    G(box("panggung_muka", (12.4, 0.2, PANGGUNG_Z), (0, -0.05, PANGGUNG_Z / 2), M_("muka_panggung", "#3a1a12", rough=0.6), bevel=0), 0.01)
    G(box("pit_dinding", (14, 0.2, 0.9), (0, -2.3, 0.45), bl, bevel=0.03), 0.008)
    box("pit_lantai", (14, 2.2, 0.1), (0, -1.2, -0.6), M_("pit", "#1a1410"), bevel=0)
    kaki = mat("lampu_kaki", "#fff0d0", emit="#ffcf8a", strength=4.0)
    for x in [i * 0.5 - 5.75 for i in range(24)]:
        sphere("lampu_kaki", 0.05, (x, 0.12, PANGGUNG_Z + 0.04), kaki, seg=8)
    OBJ["lampu_kaki"] = kaki
    # pemusik di pit (siluet duduk) + kursi pit
    for i, x in enumerate([-4.5, -3.0, -1.5, 0.0, 1.5, 3.0, 4.5]):
        P.instance("pemusik", TT.penonton_src("pria", i % 5), (x, -1.2, -0.55), rotz=math.pi)
    # latar panggung: kain lukis malam bulan + sayap
    bidang("latar", 16, 9.6, (0, 10.0, PANGGUNG_Z + 4.8), mat_gambar("latar_bulan_m", tekstur("latar_bulan.png"), emit=0.6))
    for sx in (-1, 1):
        for k, y in enumerate((2.5, 5.0, 7.5)):
            G(box("sayap", (1.6, 0.1, 8.0), (sx * (6.4 - k * 0.3), y, PANGGUNG_Z + 4.0), M_("sayap", ("#1a2a4a", "#16243e", "#121e34")[k], rough=0.8), bevel=0), 0.01)
    # border (tirai kain tipis di atas panggung) — yang terbakar di 1a
    muslin = mat_textured("muslin", "#a89c84", "#8e836e", "cloth", 10, rough=0.9)
    for k, y in enumerate((1.4, 3.6, 6.0)):
        TT.tirai_lipit(f"border{k}", 13.0, 2.0, (0, y, 7.0 - k * 0.2), muslin, lipit=0.16, r=0.07, seed=20 + k)
    # ---- penonton duduk
    rr2 = random.Random(77)
    for i, (y, z) in enumerate(BARIS):
        for b, (x0, n) in enumerate(BLOK):
            TT.isi_kursi(f"baris{i}_{b}", (x0, y, z), n, rr=rr2)
    for b, y, z in OBJ["baris_balkon"]:
        TT.isi_kursi(f"balkon{b}", (-10.2, y, z), 37, rr=rr2)
    # penonton berdiri di lorong & belakang (penuh melebihi kursi)
    OBJ["berdiri"] = []
    for sx in (-1, 1):
        for k in range(10):
            y = -4.5 - k * 1.25 + rr2.uniform(-0.2, 0.2); z = 0.06 * (k * 1.25 / 0.95)
            src = TT.penonton_src(("wanita_b", "pria_b", "anak_b")[k % 3], k % 5)
            OBJ["berdiri"].append(P.instance("berdiri", src, (sx * 3.2 + rr2.uniform(-0.25, 0.25), y, z), rotz=math.pi + rr2.uniform(-0.3, 0.3)))
    for k in range(26):
        src = TT.penonton_src(("wanita_b", "pria_b", "anak_b", "pria_b")[k % 4], k % 5)
        P.instance("berdiri_blk", src, (-10 + k * 0.78, -18.3 + rr2.uniform(-0.3, 0.3), 1.0), rotz=math.pi + rr2.uniform(-0.3, 0.3))
    for b, (y0, z0) in enumerate(((-13.0 - 10 * 0.95, 4.5 + 10 * 0.38), (-19.0 - 8 * 0.95, 11.0 + 8 * 0.5))):
        for k in range(22):
            src = TT.penonton_src(("pria_b", "wanita_b", "anak_b")[k % 3], (k + b) % 5)
            P.instance("berdiri_balkon", src, (-9.8 + k * 0.92, y0 - 0.3, z0 - 0.4), rotz=math.pi + rr2.uniform(-0.3, 0.3))
    # ---- cahaya: tenang (3b, 3c) vs api (1a)
    a1, b1, _ = RANGE["1a"]
    tenang = ["3b", "3c"]
    biru = lampu("panggung_biru", "AREA", 14000, "#5a7aff", (0, -2.0, 10.0), ukuran=8.0); arahkan(biru, (0, 4.0, PANGGUNG_Z))
    biru2 = lampu("panggung_biru2", "SPOT", 40000, "#7a9aff", (0, 1.5, 11.0), ukuran=0.3); arahkan(biru2, (0, 4.5, PANGGUNG_Z))
    biru2.data.spot_size = math.radians(60); biru2.data.spot_blend = 0.6
    ruang = lampu("ruang_redup", "AREA", 9000, "#ffcf9a", (0, -12, 15.2), ukuran=14.0); arahkan(ruang, (0, -12, 0))
    balkon_isi = lampu("isi_balkon", "AREA", 4000, "#ffcf9a", (0, -22, 14.0), ukuran=10.0); arahkan(balkon_isi, (0, -18, 5))
    per_shot(biru.data, "energy", {"1a": 800.0}, 14000.0)
    per_shot(biru2.data, "energy", {"1a": 0.0}, 40000.0)
    per_shot(ruang.data, "energy", {"1a": 2500.0}, 9000.0)
    # api 1a: border di atas panggung & tirai kanan menyala (lidah api kartun), asap pipih di bawah plafon
    api = []
    for k, (x, y, z, h) in enumerate(((-4.2, 1.3, 6.0, 2.6), (-1.4, 1.3, 6.2, 3.0), (1.6, 1.4, 6.0, 2.8), (4.3, 1.2, 5.8, 2.6),
                                      (5.3, 0.6, 4.2, 2.4), (5.4, 0.6, 1.8, 2.0), (-2.6, 3.5, 6.6, 2.4), (2.6, 3.5, 6.6, 2.4),
                                      (-5.2, 0.7, 4.6, 1.6))):
        api += TT.api_kartun(f"api{k}", (x, y, z - 0.6), 1, b1 + 2, n=5, tinggi=h * 1.45, lebar=(1.5, 0.3), seed=k + 5, lampu_kuat=2500.0, emit=1.0)
    api_besar = lampu("api_isi", "AREA", 0.0, "#ff7a2a", (0, -3.0, 8.0), ukuran=12.0); arahkan(api_besar, (0, -10, 2))
    kunci(api_besar.data, "energy", [(1, 0.0)] + [(f, rr.uniform(9000, 13000)) for f in range(a1, b1 + 2, 2)] + [(b1 + 2, 0.0)])
    asap = TT.lapisan_asap("asap_plafon", 13.8, 1.0, -9.0, a1, b1 + 2)
    # border muslin menyala jingga di 1a
    for mm in [bpy.data.materials.get("muslin")]:
        if mm:
            bsdf = mm.node_tree.nodes.get("Principled BSDF")
            if bsdf:
                bsdf.inputs["Emission Color"].default_value = (*lin("#ff7a20"), 1)
                per_shot(bsdf.inputs["Emission Strength"], "default_value", {"1a": 0.35}, 0.0)
    a3 = RANGE["3b"][0]
    for o in asap: tampak(o, 1, True); tampak(o, a3, False)
    for o in api:                                   # bidang api punya key kedip sendiri: sembunyikan lewat skala 0 di 3b/3c
        if o.type == "EMPTY":
            o.keyframe_insert("scale", frame=b1 + 2); o.scale = (0.0001,) * 3; o.keyframe_insert("scale", frame=b1 + 3)


def bangun_tokoh():
    """Para pemain (3b, 3c): kostum dongeng, berdiri berkelompok di bawah cahaya biru, bernyanyi (mulut 'o' bergantian, badan berayun)."""
    a3, b3, _ = RANGE["3b"]
    pos = [(-3.6, 4.2), (-2.4, 3.4), (-1.2, 4.6), (0.0, 3.6), (1.2, 4.6), (2.4, 3.4), (3.6, 4.2), (0.0, 5.6)]
    warna = ["#5a2a6a", "#2a4a7a", "#7a2a2a", "#d8c8a8", "#2a5a4a", "#6a4a2a", "#4a2a5a", "#8a6a2a"]
    root_pemain = empty("pemain_root", (0, 0, PANGGUNG_Z))
    for i, (x, y) in enumerate(pos):
        Q = T(f"Pemain{i}", (x, y, 0), rr.uniform(-0.25, 0.25), parent=root_pemain,
              kulit=TT.KULIT[i % 4], baju=warna[i], celana=warna[i], rambut=rr.choice(("#2a1a12", "#5a3a22", "#8a6a3a")), seed=900 + i)
        TT.jubah(Q, warna[i])
        if i in (3, 7): TT.mahkota(Q)
        f = a3
        while f < RANGE["3c"][1]:
            ekspresi(Q, f + (i * 5) % 17, "senyum", dur=8, mu={"buka": 0.7, "senyum": 0.4})
            ekspresi(Q, f + (i * 5) % 17 + 26, "senyum", dur=8)
            f += 52
        pose(Q, a3, dur=1, overshoot=0, shL=(-0.4, 0.5, 0), shR=(-0.4, 0.5, 0), elL=0.6, elR=0.6)
        TKH[f"p{i}"] = Q
    tampak_shot(root_pemain, ["3b", "3c"])


def bangun_kamera():
    # 1a: dari balkon atas ke panggung terbakar, dorong cepat
    cam("1a", (1.6, -12.4, 7.4), (0.0, 1.5, 4.6), 24, keys_loc=[(1.0, (1.1, -9.6, 6.8))], keys_tgt=[(1.0, (0.0, 1.5, 4.9))], goyang=0.004)
    # 3b: dari belakang balkon 1, geser menyusuri balkon ke panggung
    cam("3b", (-6.5, -17.6, 9.9), (-1.0, -6.0, 3.0), 24, keys_loc=[(1.0, (-3.0, -17.8, 10.0))], keys_tgt=[(1.0, (2.5, -4.0, 3.4))], goyang=0.0015)
    # 3c: dari barisan depan, rendah, ke panggung (kepala penonton di bawah bingkai)
    cam("3c", (1.12, -4.35, 1.78), (0.0, 4.2, 2.7), 36, keys_loc=[(1.0, (1.12, -3.95, 1.76))], goyang=0.0012)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
