"""Set J — bandara pagi (Barcelona, 5b): pesawat putih polos lepas landas melewati bukit kering & pinus, laut jauh. Kamera samping landasan
ikut pesawat naik; rumput & pagar di depan."""
import math, random
import bpy
from umum import *
import umum as U
import luar as LR

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.9, vinyet=0.4, hangat=0.1)


def bangun():
    rr = random.Random(24)
    Langit("#ffe2b0", "#9ac4e8", "#3a78c0", 1.1)
    box("tanah", (2000, 2000, 0.1), (0, 0, -0.05), mat("tanah_kering", "#b8a46a", rough=1.0), bevel=0)
    box("landasan", (2000, 45, 0.05), (0, -60, 0.0), mat_foto("aspal_j", "Asphalt031", 10.0, tint="#5a5a60", tint_kuat=0.3), bevel=0)
    for k in range(60): box(f"tengah{k}", (12, 0.8, 0.02), (-500 + k * 30, -60, 0.03), mat("garis_putih", "#f0f0f0"), bevel=0)
    box("laut", (3000, 600, 0.05), (0, -1600, 0.2), mat("laut", "#3a7ab0", rough=0.15, metal=0.2), bevel=0)
    for k in range(9):
        LR.bukit(f"bk{k}", (-600 + k * 160, -450 - rr.uniform(0, 120), 0), rr.uniform(90, 150), rr.uniform(40, 80), rr.choice(["#a89060", "#8a8050", "#9a7a50"]))
    for k in range(40):
        LR.pinus(f"pn{k}", (rr.uniform(-300, 300), rr.uniform(-320, -140), 0), h=rr.uniform(8, 14), warna="#3a5a30")
    p = LR.pesawat("pswt", (-120, -60, 3.1), 0.0)
    a, b, _ = RANGE["5b"]
    kunci(p, "location", [(a, (-140, -60, 3.25)), (a + 50, (-20, -60, 3.25)), (a + 66, (8, -60, 5.5)), (b, (110, -60, 45))])
    kunci(p, "rotation_euler", [(a + 50, (0, 0, 0)), (a + 75, (0, -0.2, 0)), (b, (0, -0.22, 0))])
    # rumput & pagar di depan kamera
    rps = [mat(f"rumput{j}", c, rough=1.0) for j, c in enumerate(("#a8a050", "#8a8a40", "#c0b060", "#7a8a3a", "#b8a868"))]
    for k in range(900):                                   # rumpun rumput rapat, warna bervariasi
        x, y = rr.uniform(-7, 7), rr.uniform(-2.8, 1.4)
        h = rr.uniform(0.12, 0.6) * (1.0 if y > -2 else 0.7)
        cyl(f"rm{k}", 0.012, h, (x, y, h / 2), rps[k % 5], r2=0.0, rot=(rr.uniform(-0.4, 0.4), rr.uniform(-0.4, 0.4), 0), seg=3, bevel=0)
    for k in range(40):                                    # bunga liar kecil + batu
        sphere(f"bunga{k}", 0.02, (rr.uniform(-6, 6), rr.uniform(-2.5, 1.0), rr.uniform(0.15, 0.35)), mat("bunga", rr.choice(["#f0e070", "#ffffff", "#e8a040"])), seg=8)
    for k in range(25):
        sphere(f"batu{k}", rr.uniform(0.03, 0.09), (rr.uniform(-6, 6), rr.uniform(-2.8, 1.0), 0.0), mat("batu_j", "#9a9080", rough=0.9), scale=(1.3, 1, 0.6), seg=10)
    # kantong angin oranye-putih di tepi landasan + lampu tepi landasan
    tiang = rod("kantong_tiang", (14, -36, 0), (14, -36, 6), 0.06, mat("tiang_ka", "#c9ced4", metal=0.6))
    for j in range(5):
        cyl(f"kantong{j}", 0.5 - j * 0.07, 0.7, (14 + 0.35 + j * 0.7, -36, 5.8 - j * 0.08), mat("ka_" + ("o" if j % 2 == 0 else "p"), "#ff6a1a" if j % 2 == 0 else "#f4f4f4", rough=0.7),
            r2=0.5 - (j + 1) * 0.07, rot=(0, math.pi / 2 + 0.08, 0), seg=16, bevel=0)
    for k in range(40):
        for sy in (-1, 1):
            cyl(f"lampu_tepi{k}{sy}", 0.08, 0.3, (-300 + k * 15, -60 + sy * 24, 0.15), mat("lampu_tepi", "#d8d0a0", emit="#ffe8a0", strength=2.0), seg=8, bevel=0)
    for k in range(9):                                     # semak di kaki bukit
        for j in range(6):
            LR.bukit(f"semak{k}{j}", (-600 + k * 160 + rr.uniform(-60, 60), -360 - rr.uniform(0, 80), 0), rr.uniform(6, 14), rr.uniform(4, 9), rr.choice(["#6a7a3a", "#5a6a30", "#7a8a48"]))
    pg = mat("pagar", "#9aa0a6", metal=0.6, rough=0.4)
    for k in range(10): rod(f"pagar{k}", (-12 + k * 2.6, -3, 0), (-12 + k * 2.6, -3, 2.2), 0.04, pg)
    for z in (0.7, 1.4, 2.1): rod(f"kawat{z}", (-12, -3, z), (12, -3, z), 0.01, pg)
    matahari("pagi", 4.0, "#ffd8a0", (math.radians(70), 0, math.radians(120)))
    kabut("kabut_j", (900, 900, 120), (0, -200, 60), 0.0008, "#ffe8c8")
    cam("5b", (0, 2.5, 1.2), (-140, -60, 4), 30, keys_tgt=[(0.3, (-20, -60, 4)), (1.0, (110, -60, 42))], dof=None, goyang=0.001)
