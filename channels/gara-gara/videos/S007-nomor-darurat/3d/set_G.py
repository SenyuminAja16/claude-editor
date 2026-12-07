"""Set G — lorong ruang mesin sentral otomatis (6a). Dua deret rak pemilih abu berhadapan di sepanjang sumbu X, lorong y −0,9…0,9.
Pemilih naik-berputar acak terus (klik-klak mekanis); pada "bekerja" tiga rak berurutan (rak 1, 2, 3 sisi kiri) menyala kuning satu-satu
— kiasan tiga angka yang diteruskan tiga tahap mesin. Kamera 24 mm sepanjang lorong, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0)
OBJ = {}
rr = random.Random(6)


def bangun():
    Langit("#2a2c30", "#2a2c30", "#1a1c20", 0.4)
    G(box("lantai", (30, 6, 0.1), (6, 0, -0.05), mat_textured("lantai_linoleum", "#6a6458", "#5e584c", "cloth", 3, rough=0.6), bevel=0))
    dn = mat("dinding_mesin", "#c8c4b4", rough=0.85)
    box("plafon", (30, 6, 0.1), (6, 0, 3.4), mat("plafon_mesin", "#d8d4c8", rough=0.9), bevel=0)
    box("dinding_ujung", (0.2, 6, 3.4), (20.0, 0, 1.7), dn, bevel=0)
    box("dinding_awal", (0.2, 6, 3.4), (-6.0, 0, 1.7), dn, bevel=0)
    for sy in (-1, 1): box("dinding_sisi", (30, 0.2, 3.4), (6, sy * 2.2, 1.7), dn, bevel=0)
    raks = {-1: [], 1: []}
    for sy in (-1, 1):
        for k in range(5):
            R = Z.rak_pemilih(f"rak{sy}_{k}", (k * 4.2, sy * 1.1, 0), rotz=0.0 if sy > 0 else math.pi, panjang=4.0, tinggi=2.6, seed=k * 7 + (sy > 0))
            raks[sy].append(R)
    a, b, _ = RANGE["6a"]
    # pemilih naik-berputar acak (lompatan kecil berulang)
    for sy in (-1, 1):
        for R in raks[sy]:
            for o in R["pemilih"]:
                if rr.random() > 0.35: continue
                z0 = o.location.z; f = a + rr.randint(0, 20)
                while f < b:
                    o.location.z = z0; o.keyframe_insert("location", index=2, frame=f)
                    o.location.z = z0 + 0.03; o.keyframe_insert("location", index=2, frame=f + 3)
                    o.rotation_euler.z = rr.uniform(0, 6.28); o.keyframe_insert("rotation_euler", index=2, frame=f + 3)
                    o.location.z = z0; o.keyframe_insert("location", index=2, frame=f + 7)
                    f += rr.randint(10, 30)
    # tiga rak berurutan menyala kuning satu-satu
    f1 = K("6a", "bekerja")
    for j, R in enumerate(raks[-1][1:4]):
        fj = f1 + j * 12
        Z.nyalakan(R["lampu"], f"lampu_rak{j}", "#ffcf4a", 0.0, [(1, 0.0), (fj, 14.0)])
        L = lampu(f"sorot_rak{j}", "AREA", 0, "#ffc84a", tuple(R["root"].location + Vector((0, 0.6, 1.4))), ukuran=3.0)
        arahkan(L, tuple(R["root"].location)); kunci(L.data, "energy", [(1, 0.0), (fj, 0.0), (fj + 2, 320.0)], interp="CONSTANT")
    # sisa lampu rak: berkedip acak redup (mesin bekerja)
    sisa = [o for sy in (-1, 1) for k, R in enumerate(raks[sy]) if not (sy == -1 and 1 <= k <= 3) for o in R["lampu"]]
    rr.shuffle(sisa)
    for g in range(3):
        kel = sisa[g::3]
        ks = [(1, 0.0)] + [(f, 2.5 if (f // 7 + g) % 3 == 0 else 0.0) for f in range(a, b + 1, 7)]
        Z.nyalakan(kel, f"lampu_rak_acak{g}", "#ffe08a", 0.0, ks)
    # lampu neon di plafon
    for k in range(6):
        x = -3 + k * 4
        box("neon", (1.2, 0.1, 0.04), (x, 0, 3.32), mat("neon_e", "#f4f8ff", emit="#eef4ff", strength=5.0), bevel=0)
        L = lampu(f"neon{k}", "AREA", 160, "#eef2ff", (x, 0, 3.25), ukuran=1.2); L.data.shape = "RECTANGLE"; L.data.size_y = 0.2
    cam("6a", (-3.5, 0.15, 1.35), (8.0, -0.15, 1.2), 24, keys_loc=[(1.0, (0.2, 0.05, 1.4))], keys_tgt=[(1.0, (9.0, -0.6, 1.25))], goyang=0.0012)
