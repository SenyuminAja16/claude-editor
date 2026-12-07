"""Set K — Pegunungan Alpen pagi (5g): punggung gunung bersalju, lembah berkabut, pinus bersalju di depan; pesawat kecil jauh menghilang
lalu menukik ke balik punggung gunung; sesaat kemudian cahaya api dan asap tebal mengepul dari balik punggung itu (pemilik 2026-11-21:
"shot pesawat jatuh benaran dengan asap yang mengepul"). Tanpa puing, tanpa korban terlihat."""
import math, random
import bpy
from umum import *
import umum as U
import luar as LR
import pustaka as PK

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.45, hangat=-0.05)


def bangun():
    rr = random.Random(150)
    Langit("#e8eef4", "#a8c0d8", "#5a7aa0", 1.0)
    box("lembah", (6000, 6000, 0.1), (0, 0, -0.05), mat("lembah", "#8a9aa8", rough=1.0), bevel=0)
    LR.pegunungan("alpen", -5000, 5000, -5200, -400, tinggi=2200, nx=360, ny=230, seed=7, lembah_y=(-900, 700))
    for k in range(70):
        LR.pinus(f"pl{k}", (rr.uniform(-1200, 1200), rr.uniform(-1100, -450), 0), h=rr.uniform(25, 45), warna="#2a4a3a", salju=True)
    kabut_rendah("kabut_lembah", (8000, 3000, 500), (0, -1300, 250), 0.002, "#e4ecf4")
    # dahan pinus bersalju sangat dekat (lapisan depan, kiri atas)
    dahan = LR.pinus("dahan", (-345, -880, 40), h=300.0, warna="#2a4a3a", salju=True)   # pinus dekat di tepi kiri (lapisan depan, buram)
    p = LR.pesawat("pswt", (0, 0, 0), math.pi * 0.9, s=8.0, nav=False)
    a, b, _ = RANGE["5g"]
    JATUH = a + 40                                        # hilang di balik punggung gunung
    P0, P1, P2 = (560, -2150, 2300), (300, -1980, 1550), (20, -1800, 840)
    kunci(p, "location", [(a, P0), (a + 22, P1), (JATUH + 2, P2)])
    kunci(p, "rotation_euler", [(a, (0, 0.12, math.pi * 0.9)), (a + 22, (0.15, 0.45, math.pi * 0.92)), (JATUH + 2, (0.3, 0.75, math.pi * 0.95))])
    for o in [p] + list(p.children_recursive):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=a)
        o.hide_render = True; o.keyframe_insert("hide_render", frame=JATUH + 3)
    # cahaya api di balik punggung gunung + asap gelap mengepul tinggi
    BASIS = (0, -1800, 800)
    PK.api_sisa("api_jatuh", BASIS, JATUH + 2, b + 2, n=10, skala=26.0, lebar=(1.6, 1.0), lampu_kuat=9000.0)
    PK.asap_terus("asap_jatuh", BASIS, JATUH + 4, b + 2, tiap=2, skala=46.0, naik=11.0, lebar=1.4,
                  warna=("#2e2a28", "#4a4541", "#6a645e", "#8a847e"), pijar=False, garis_asap=False, lembut=True)
    matahari("pagi_dingin", 4.5, "#fff2e0", (math.radians(-55), 0, math.radians(-20)))   # dari belakang kamera: lereng tempat jatuh tersinari
    cam("5g", (-300, -820, 300), (90, -1800, 1120), 32, keys_loc=[(1.0, (-295, -860, 298))], dof=None, goyang=0.0006)
