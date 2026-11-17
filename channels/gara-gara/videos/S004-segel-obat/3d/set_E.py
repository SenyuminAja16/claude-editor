"""Set E — meja diorama penjelasan, studio redup + lampu meja hangat (4a, 4c, 5b, 5c). Satuan meter, permukaan meja z 0,75.

Kiri: peta Amerika dari kertas (tekstur/peta_usa.png) — pabrik miniatur di Pennsylvania & Texas menyala, jalur titik-titik ke Chicago,
lalu 5 pin toko di Chicago menyala satu per satu (tanpa nama).
Kanan: botol 1982 besar (skala 3,2) di tatakan putar. 4c: tutup polos tanpa segel, terangkat sendiri sedikit lalu turun.
5b: tiga lapis dipasang berurutan mengikuti narasi — kotak (menutup & dilem) → pita plastik di leher (menyusut) → foil di mulut.
5c: palu sidang kecil diketuk di atas map "UNDANG-UNDANG 1983" di samping botol bersegel.
"""
import math, random, json
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1)
OBJ = {}
Z = 0.75
PETA = Vector((-0.32, 0.08, Z + 0.003)); PW, PH = 0.84, 0.525
TATAKAN = Vector((0.5, 0.12, Z + 0.001))
SB = 3.2                                                           # skala botol besar


def titik_peta(nama):
    uv = json.load(open(tekstur("titik_peta.json")))["uv"][nama]
    return PETA + Vector(((uv[0] - 0.5) * PW, (uv[1] - 0.5) * PH, 0))


def pabrik(nama, loc):
    """Pabrik miniatur (±7 cm): badan, atap gigi gergaji, cerobong; jendela menyala (kembalikan input emisi)."""
    root = empty(nama, loc)
    bd = mat("pabrik_bata", "#9a5a44", rough=0.8)
    G(box(nama + "_badan", (0.07, 0.05, 0.035), (0, 0, 0.0175), bd, parent=root, bevel=0.002), 0.002)
    for i in range(3):
        G(box(nama + "_gigi", (0.024, 0.05, 0.004), (-0.024 + i * 0.024, 0, 0.041), mat("atap_pabrik", "#5a5a5e", rough=0.6),
              rot=(0, 0.6, 0), parent=root, bevel=0), 0.0015)
    G(cyl(nama + "_cerobong", 0.006, 0.07, (0.026, 0.012, 0.07), bd, parent=root, bevel=0, seg=12), 0.0015)
    jm = mat("jendela_" + nama, "#3a3020", emit="#ffcf6a", strength=0.0)
    for i in range(4):
        box(nama + "_jendela", (0.009, 0.002, 0.008), (-0.026 + i * 0.017, -0.026, 0.018), jm, parent=root, bevel=0)
    return root, jm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def pin(nama, loc, warna="#e8572a"):
    root = empty(nama, loc)
    rod(nama + "_jarum", (0, 0, 0), (0, 0, 0.04), 0.0015, mat("jarum", "#c8c8c8", metal=0.9, rough=0.2), parent=root, seg=6)
    m = mat("pin_" + nama, warna, rough=0.3, emit=warna, strength=0.0)
    G(sphere(nama + "_kepala", 0.009, (0, 0, 0.045), m, parent=root, seg=16), 0.0015)
    return root, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


def jalur(nama, p0, p1, f0, f1, n=14):
    """Titik-titik dari p0 ke p1 yang muncul berurutan (f0 → f1)."""
    m = mat("jalur", "#c8241f", rough=0.4, emit="#ff5a3a", strength=0.6)
    for i in range(n):
        u = (i + 1) / (n + 1)
        p = p0 + (p1 - p0) * u + Vector((0, 0, 0.004 + 0.03 * math.sin(math.pi * u)))
        d = sphere(f"{nama}_{i}", 0.0035, tuple(p), m, seg=8)
        f = int(f0 + (f1 - f0) * i / n)
        P.gerak(d, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 3, (1.3,) * 3), (f + 6, (1, 1, 1))], "scale")


def palu(nama, loc, rotz=0.0):
    """Palu sidang kecil + alas bundar. Kembalikan (root palu berengsel di ujung gagang, alas)."""
    kd = mat_textured("kayu_palu", "#6a3a1e", "#4e2a14", "wood", 3, rough=0.35)
    alas = cyl(nama + "_alas", 0.05, 0.018, (loc[0] + 0.03, loc[1], Z + 0.009), kd, bevel=0.003, seg=32); G(alas, 0.002)
    eng = empty(nama + "_engsel", (loc[0] + 0.2, loc[1] + 0.02, Z + 0.03)); eng.rotation_euler = (0, 0, rotz)
    G(rod(nama + "_gagang", (0, 0, 0), (-0.15, -0.015, 0.0), 0.006, kd, parent=eng, seg=12), 0.0015)
    G(cyl(nama + "_kepala", 0.018, 0.09, (-0.17, -0.017, 0.0), kd, rot=(math.pi / 2, 0, 0), parent=eng, bevel=0.003, seg=20), 0.0018)
    for dy in (-0.03, 0.03):
        torus(nama + "_cincin", 0.0185, 0.002, (-0.17, -0.017 + dy, 0.0), mat("emas", "#d8a93a", rough=0.3, metal=0.8), rot=(math.pi / 2, 0, 0), parent=eng)
    return eng


def bangun_dunia():
    Langit("#120c08", "#1a120c", "#0c0806", 0.25)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (2.4, 1.3, 0.06), (0.1, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    for sx in (-1.0, 1.2):
        for sy in (-0.45, 0.65): G(box("kaki_meja", (0.08, 0.08, Z - 0.06), (sx, sy, (Z - 0.06) / 2), kayu, bevel=0.01), 0.005)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    box("dinding", (8, 0.1, 4), (0.3, 1.6, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0)
    rk = mat_textured("rak_studio", "#4a3424", "#3c2a1c", "wood", 3, rough=0.6)
    rr = random.Random(21)
    for z in (1.1, 1.55):
        G(box("rak_dinding", (1.6, 0.25, 0.03), (0.2, 1.45, z), rk, bevel=0.005), 0.005)
        x = -0.55
        while x < 0.95:
            w = rr.uniform(0.04, 0.07); hgt = rr.uniform(0.22, 0.32)
            box("buku_studio", (w, 0.18, hgt), (x + w / 2, 1.45, z + 0.015 + hgt / 2),
                mat(f"buku_s{int(x * 100) % 5}", rr.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#4a2a4a")), rough=0.7), bevel=0.003)
            x += w + 0.008
    # lampu meja berlengan (kiri belakang)
    lm = empty("lampu_meja", (-1.3, 0.92, Z))
    hit = mat("lampu_meja_logam", "#2a2a2e", rough=0.35, metal=0.6)
    G(cyl("lm_alas", 0.09, 0.025, (0, 0, 0.012), hit, parent=lm), 0.004)
    G(rod("lm_lengan1", (0, 0, 0.02), (0.08, -0.05, 0.42), 0.012, hit, parent=lm), 0.004)
    G(rod("lm_lengan2", (0.08, -0.05, 0.42), (0.32, -0.22, 0.48), 0.012, hit, parent=lm), 0.004)
    G(cyl("lm_tudung", 0.1, 0.13, (0.36, -0.25, 0.44), mat("lm_tudung", "#2f4a3a", rough=0.4, metal=0.3, emit="#ffd9a0", strength=0.6),
          r2=0.04, rot=(0.5, -0.5, 0), parent=lm, seg=24), 0.004)
    sp = lampu("lm_cahaya", "SPOT", 30, "#ffd9a0", (-0.72, 0.5, Z + 0.5)); arahkan(sp, (-0.25, 0.05, Z)); sp.data.spot_size = 1.6; sp.data.spot_blend = 0.6
    lk = lampu("lampu_kanan", "SPOT", 30, "#ffd9a0", (0.55, -0.35, Z + 1.0)); arahkan(lk, tuple(TATAKAN)); lk.data.spot_size = 1.0; lk.data.spot_blend = 0.7
    lampu("isi_studio", "AREA", 22, "#ffcf9a", (0.3, -1.4, 1.8), ukuran=2.0)
    lr = lampu("pinggir", "AREA", 30, "#9ab0d8", (1.1, 0.8, Z + 0.6), ukuran=0.8); arahkan(lr, tuple(TATAKAN + Vector((0, 0, 0.15))))


def bangun_peta():
    a, b, _ = RANGE["4a"]
    m = mat_gambar("peta_usa", tekstur("peta_usa.png"), rough=0.75)
    bidang("peta", PW, PH, tuple(PETA), m, rot=(-math.pi / 2, 0, 0))
    G(box("peta_alas", (PW + 0.02, PH + 0.02, 0.003), tuple(PETA - Vector((0, 0, 0.002))), mat("karton_peta", "#d8cdb0", rough=0.8), bevel=0), 0.0015)
    pa, tx, ch = titik_peta("pennsylvania"), titik_peta("texas"), titik_peta("chicago")
    f_pabrik = K("4a", "pabrik", n=2)
    f_toko = K("4a", "toko")
    for nm, p in (("pabrik_pa", pa), ("pabrik_tx", tx)):
        r_, inp = pabrik(nm, tuple(p))
        P.kunci_nilai(inp, [(1, 0.0), (f_pabrik - 1, 0.0), (f_pabrik + 6, 4.0)])
        P.gerak(r_, [(1, (1, 1, 1)), (f_pabrik, (1, 1, 1)), (f_pabrik + 4, (1.15, 1.15, 1.15)), (f_pabrik + 9, (1, 1, 1))], "scale")
        jalur("jalur_" + nm, p + Vector((0, 0, 0.02)), ch + Vector((0, 0, 0.01)), f_pabrik + 8, f_pabrik + 40)
    rr = random.Random(4)
    for i in range(5):
        p = ch + Vector((rr.uniform(-0.03, 0.03), rr.uniform(-0.035, 0.0), 0))
        r_, inp = pin(f"pin{i}", tuple(p))
        f = f_toko + 4 + i * 9
        P.kunci_nilai(inp, [(1, 0.0), (f - 1, 0.0), (f + 2, 6.0), (f + 10, 2.5)])
        P.gerak(r_, [(1, (0.0001,) * 3), (f - 1, (0.0001,) * 3), (f + 3, (1.25,) * 3), (f + 7, (1, 1, 1))], "scale")
    OBJ["ch"] = ch


def bangun_botol():
    tt = empty("tatakan_putar", tuple(TATAKAN))
    G(cyl("tatakan", 0.17, 0.025, (0, 0, 0.0125), mat("tatakan", "#2a2a2e", rough=0.3, metal=0.5), parent=tt, bevel=0.004, seg=48), 0.003)
    torus("tatakan_tepi", 0.17, 0.004, (0, 0, 0.025), mat("emas", "#d8a93a", rough=0.3, metal=0.8), parent=tt)
    B = P.botol_obat("botol_besar", (0, 0, 0.026), jenis="82", parent=tt, s=SB, segel=True); OBJ["B"] = B
    B["root"].rotation_euler.z = -math.pi / 2                         # muka label (+X lokal) → −Y (ke kamera) di awal
    a4c, b4c, _ = RANGE["4c"]; a5b, b5b, _ = RANGE["5b"]; a5c, b5c, _ = RANGE["5c"]
    # tatakan berputar pelan di 4c dan 5b (setengah putaran), diam di 5c
    P.gerak(tt, [(a4c, (0, 0, 0.5)), (b4c, (0, 0, -0.4)), (a5b, (0, 0, -1.1)), (b5b, (0, 0, 1.1)), (a5c, (0, 0, -0.35)), (b5c, (0, 0, -0.35))],
            "rotation_euler")
    P.gerak(tt, [(b5b, (0, 0, 1.1)), (a5c, (0, 0, -0.35))], "rotation_euler", interp="CONSTANT")
    # 4c: tanpa segel — foil tersembunyi; tutup terangkat sedikit lalu turun (mudah dibuka)
    tutup = B["tutup"]; z0 = tutup.location.z
    f_buka = K("4c", "dibuka")
    P.gerak(tutup, [(a4c, (0, 0, z0)), (f_buka - 6, (0, 0, z0)), (f_buka + 4, (0, 0, z0 + 0.012)), (f_buka + 10, (0, 0, z0 + 0.012)),
                    (f_buka + 18, (0, 0, z0))])
    # 5b: tutup melayang di atas selama pemasangan, foil muncul di mulut, tutup kembali di akhir
    f_kotak, f_plastik, f_foil = K("5b", "Kotak"), K("5b", "plastik"), K("5b", "foil")
    P.gerak(tutup, [(a5b, (0, 0, z0)), (a5b + 10, (0, 0, z0 + 0.03)), (f_foil + 14, (0, 0, z0 + 0.03)), (f_foil + 24, (0, 0, z0))])
    P.gerak(tutup, [(a5b, (0, 0, 0)), (a5b + 10, (0, 0, 0.4)), (f_foil + 14, (0, 0, 0.4)), (f_foil + 24, (0, 0, 0))], "rotation_euler")
    utuh = B["foil"]["utuh"]
    P.gerak(utuh, [(1, (0.0001,) * 3), (f_foil - 1, (0.0001,) * 3), (f_foil + 3, (1.15, 1.15, 1)), (f_foil + 6, (1, 1, 1))], "scale")
    # lapis 2: pita plastik bening di leher — turun & menyusut
    pl = empty("plastik_poros", (0, 0, B["h"] - 0.005), B["root"])
    P.pita_leher("pita_plastik", pl, 0.0, 0.034)
    P.gerak(pl, [(1, (0.0001,) * 3), (f_plastik - 1, (0.0001,) * 3), (f_plastik, (1.35, 1.35, 1.0)), (f_plastik + 10, (1, 1, 1))], "scale")
    P.gerak(pl, [(f_plastik, (0, 0, B["h"] + 0.03)), (f_plastik + 8, (0, 0, B["h"] - 0.005))])
    # lapis 1: kotak kardus di samping botol (ikut berputar) — muncul, kedua tutup atas menutup, "dilem"
    Kt = P.kotak_karton("kotak_lapis", (0.215, 0.2, Z + 0.001), w=0.064 * SB * 0.95, d=0.064 * SB * 0.95, h=0.12 * SB * 0.95)
    Kt["root"].rotation_euler.z = 0.0
    P.gerak(Kt["root"], [(1, (0.0001,) * 3), (f_kotak - 1, (0.0001,) * 3), (f_kotak + 4, (1.08, 1.08, 1.08)), (f_kotak + 8, (1, 1, 1))], "scale")
    for e, sy in ((Kt["tutupA"], -1), (Kt["tutupB"], 1)):
        P.gerak(e, [(f_kotak, (sy * -1.9, 0, 0)), (f_kotak + 10 + (sy > 0) * 4, (0, 0, 0))], "rotation_euler")
    OBJ["kotak"] = Kt; OBJ["tt"] = tt
    # 5c: palu sidang & map UU 1983 di samping botol
    mp = mat_gambar("map_uu", tekstur("map_uu.png"), rough=0.6)
    bidang("map_uu", 0.2, 0.25, (0.85, 0.0, Z + 0.004), mp, rot=(-math.pi / 2, 0, 0.12))
    G(box("map_uu_tebal", (0.205, 0.255, 0.004), (0.85, 0.0, Z + 0.0015), mat("map_coklat", "#b8945a", rough=0.6), rot=(0, 0, 0.12), bevel=0), 0.0015)
    eng = palu("palu", (0.6, -0.16), rotz=0.15)                       # alas palu di kiri map, tulisan map tetap terbaca
    f_tok = K("5c", "kejahatan")
    P.gerak(eng, [(a5c, (0, 0.5, 0.15)), (f_tok - 8, (0, 0.75, 0.15)), (f_tok, (0, 0.03, 0.15)), (f_tok + 4, (0, 0.15, 0.15)),
                  (f_tok + 8, (0, 0.04, 0.15)), (f_tok + 16, (0, 0.4, 0.15))], "rotation_euler")
    U.tampak_shot(eng, ["5c"]); U.tampak_shot(bpy.data.objects["map_uu"], ["5c"]); U.tampak_shot(bpy.data.objects["map_uu_tebal"], ["5c"])
    U.tampak_shot(bpy.data.objects["palu_alas"], ["5c"])
    U.tampak_shot(Kt["root"], ["5b"])


def bangun():
    bangun_dunia(); bangun_peta(); bangun_botol()
    ch = OBJ["ch"]
    # 4a: lebar → sedang, dari atas miring, dorong ke Chicago
    cam("4a", tuple(PETA + Vector((0.0, -0.75, 1.3))), tuple(PETA + Vector((0, 0.03, 0))), 35,
        keys_loc=[(0.45, tuple(PETA + Vector((0.03, -0.7, 1.1)))), (1.0, tuple(ch + Vector((0.0, -0.32, 0.32))))],
        keys_tgt=[(0.45, tuple(PETA + Vector((0.03, 0.03, 0)))), (1.0, tuple(ch + Vector((0, 0.0, 0))))])
    tb = TATAKAN + Vector((0, 0, 0.026 + 0.05 * SB))
    # 4c: dekat 50 mm, kamera mengitari pelan (tatakan juga berputar)
    cam("4c", tuple(tb + Vector((0.22, -0.62, 0.12))), tuple(tb + Vector((0, 0, 0.04))), 50,
        keys_loc=[(1.0, tuple(tb + Vector((-0.1, -0.64, 0.14))))])
    # 5b: sedang 45 mm (botol + kotak di sampingnya)
    cam("5b", tuple(tb + Vector((-0.1, -1.2, 0.24))), tuple(tb + Vector((-0.13, 0.05, -0.02))), 45,
        keys_loc=[(1.0, tuple(tb + Vector((-0.16, -1.15, 0.26))))])
    # 5c: dekat 50 mm, rendah — palu & map di depan, botol bersegel di belakang
    cam("5c", (1.2, -1.0, Z + 0.34), (0.68, -0.03, Z + 0.07), 40, keys_loc=[(1.0, (1.14, -0.92, Z + 0.31))])
