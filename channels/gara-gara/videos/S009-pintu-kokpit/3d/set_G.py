"""Set G — hanggar malam 2002 (4a): dua teknisi memasang daun pintu tebal di depan hidung pesawat; percikan las; lampu kerja hangat."""
import math, random
import bpy
from umum import *
import umum as U
import luar as LR

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.8, vinyet=0.5, hangat=0.06)


def bangun():
    rr = random.Random(2)
    Langit("#0c1018", "#141a26", "#0a0d14", 0.15)
    box("lantai", (60, 60, 0.1), (0, 0, -0.05), mat_foto("lantai_hanggar", "Concrete034", 2.0, tint="#7a7a78", tint_kuat=0.3), bevel=0)
    box("dinding_blk", (60, 0.3, 18), (0, -16, 9), mat("dinding_hg", "#2a3038", rough=0.8), bevel=0)
    for k in range(7):   # rangka atap
        box(f"rangka{k}", (60, 0.3, 0.5), (0, -14 + k * 4, 14), mat("rangka", "#3a4048", metal=0.6, rough=0.5), bevel=0)
    LR.pesawat("pswt", (-10.5, -2.0, 3.1), 0.0)
    # perancah di depan kamera (lapisan depan) + di samping hidung
    besi = mat("perancah", "#c89a2a", metal=0.5, rough=0.4)
    for x, y in ((1.8, 4.6), (1.8, 5.8), (3.0, 4.6), (3.0, 5.8), (-0.6, 1.2), (-0.6, 2.4), (0.6, 1.2), (0.6, 2.4)):
        rod(f"tiang{x}{y}", (x, y, 0), (x, y, 3.2), 0.04, besi)
    for z in (0.9, 1.9, 2.9):
        rod(f"pal{z}", (1.8, 4.6, z), (3.0, 4.6, z), 0.03, besi); rod(f"palb{z}", (-0.6, 1.2, z), (0.6, 1.2, z), 0.03, besi)
    # daun pintu tebal berlapis, diangkat dua teknisi
    pintu = empty("pintu_baru", (1.2, 0.6, 0.0))
    G(box("pintu_daun", (0.85, 0.18, 1.85), (0, 0, 1.0), mat("pintu_baru_m", "#8a929c", metal=0.5, rough=0.35), parent=pintu, bevel=0.02), 0.01)
    box("pintu_lapis", (0.86, 0.06, 1.86), (0, 0, 1.0), mat("lapis_kuning", "#d8b83a", rough=0.7), parent=pintu, bevel=0.005)
    for k in range(3): cyl(f"baut{k}", 0.03, 0.12, (0.45, 0, 0.5 + k * 0.5), mat("baut", "#d0d4d8", metal=0.9, rough=0.2), rot=(0, math.pi / 2, 0), parent=pintu, bevel=0)
    t1 = T("Teknisi1", (0.42, 0.6, 0), math.pi / 2, kulit="#c99a76", baju="#3a5a8a", celana="#2a3a5a", rambut="#1b1b1b")
    t2 = T("Teknisi2", (1.98, 0.6, 0), -math.pi / 2, kulit="#8d5b3c", baju="#3a5a8a", celana="#2a3a5a", rambut="#2a2018")
    t3 = T("Pengelas", (-0.9, -0.6, 0), -0.6, kulit="#e2bc98", baju="#5a5a5a", celana="#3a3a3a", rambut="#5a4030")
    a, b, _ = RANGE["4a"]
    seketika(t1, a, shR=(-1.2, 0, 0), elR=0.3, shL=(-1.2, 0, 0), elL=0.3); seketika(t2, a, shR=(-1.2, 0, 0), elR=0.3, shL=(-1.2, 0, 0), elL=0.3)
    seketika(t3, a, shL=(-1.2, 0.2, 0), elL=1.0, shR=(-1.2, -0.2, 0), elR=1.0, neck=(0.3, 0, 0))
    kunci(pintu, "location", [(a, (1.2, 0.6, 0.0)), (b, (1.2, 0.6, 0.06))])
    # percikan las (bola emisi kecil acak, berkedip) + sorot oranye
    perc = mat("percikan", "#000000", emit="#ffb040", strength=40)
    for k in range(40):
        p = sphere(f"perc{k}", 0.012, (-1.3 + rr.uniform(-0.3, 0.3), -1.1 + rr.uniform(-0.3, 0.3), 1.0 + rr.uniform(-0.4, 0.4)), perc, seg=6)
        p.hide_render = True
        for f in range(a, b, 3):
            p.hide_render = rr.random() > 0.35; p.keyframe_insert("hide_render", frame=f)
    las = lampu("las", "POINT", 30, "#ffb860", (-1.3, -1.1, 1.0), ukuran=0.05)
    for f in range(a, b, 2):
        las.data.energy = rr.uniform(5, 60); las.data.keyframe_insert("energy", frame=f)
    for x, y in ((-4, 6), (5, 3)):
        s = lampu(f"kerja{x}", "SPOT", 6000, "#ffcf8a", (x, y, 6), ukuran=0.3); s.data.spot_size = 0.9; s.data.spot_blend = 0.4; arahkan(s, (0, -0.5, 1))
    kabut("kabut_hg", (16, 16, 8), (0, 0, 4), 0.01, "#ffe2b8")
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_hg", (0.5, 0.5, 2), (5, 5, 3), n=80, warna="#ffe2b8")
    cam("4a", (2.6, 4.4, 0.8), (0.4, -0.5, 1.6), 26, keys_loc=[(1.0, (2.4, 3.9, 0.85))], dof=(t1["head"], 6.0), goyang=0.0015)
