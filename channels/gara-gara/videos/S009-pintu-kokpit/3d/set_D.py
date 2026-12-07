"""Set D — kokpit 1990-an, sore (3a, 3b). Kit pesawat.py era "lama": panel jarum analog, pintu kayu TIPIS, gantungan kunci.

3a  dari dalam kokpit ke pintu: pintu tipis setengah terbuka, pramugari masuk membawa dua cangkir kopi tanpa mengetuk, pilot tertawa
3b  close-up pintu tipis: kunci kecil di gantungan, jari mengetuk daun pintu, pintu bergoyang tipis
"""
import math
import bpy
from umum import *
import umum as U
import pesawat as PS
import kabin as KB
from mathutils import Vector

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.45, hangat=0.08)
OBJ = {}


def bangun():
    global OBJ
    OBJ = KB.bangun("lama", baris=3, isi=0.5, langit="#ffd9a8", kuat_langit=2.0, terang=0.5, lampu_baca=0.3, jendela_kosong=True,
                    dunia=("#ffe0b8", "#f0b880", "#7a6a9a", 0.9), seed=90)
    kp = OBJ["kokpit"]
    mt = matahari("matahari_sore", 3.0, "#ffc98a", (math.radians(70), 0, math.radians(200)))
    for nm in ("kaca", "isi"):
        kp[nm].data.color = lin("#ffd9a8")
    kp["kaca"].data.energy = 300
    # gantungan kunci di sekat (sisi kokpit, kiri pintu) + kunci kecil
    gk = empty("gantungan", (-0.62, -0.075, 1.45))
    kuning = mat("kuningan_kunci", "#c9a54a", metal=0.85, rough=0.3)
    G(box("gk_papan", (0.16, 0.02, 0.05), (0, 0, 0), mat("kayu_gk", "#7a5a3a", rough=0.7), parent=gk, bevel=0.005), 0.002)
    for k, dx in enumerate((-0.04, 0.03)):
        torus(f"cincin{k}", 0.018, 0.003, (dx, -0.012, -0.04), kuning, rot=(math.pi / 2, 0, 0), parent=gk, seg=14)
        G(box(f"kunci{k}", (0.012, 0.004, 0.05), (dx, -0.012, -0.085), kuning, parent=gk, bevel=0.002), 0.001)
    # cangkir kopi untuk pramugari
    cg = [cyl(f"cangkir{k}", 0.04, 0.07, (0, 0, 0), mat("cangkir_putih", "#f4efe4", rough=0.3), seg=14) for k in range(2)]
    bpy.context.view_layer.update()
    kk = kp["kursi"]["kanan"].matrix_world.translation; ki = kp["kursi"]["kiri"].matrix_world.translation
    p1 = PS.pilot("PilotLama1", (ki.x, ki.y - 0.06, 0), 0.0, kulit="#e2bc98", rambut="#5a4030", kumis="#5a4030"); PS.duduk(p1, 1)
    p2 = PS.pilot("PilotLama2", (kk.x, kk.y - 0.06, 0), 0.0, kulit="#a8754f", rambut="#1b1b1b"); PS.duduk(p2, 1)
    pr = PS.pramugari("PramLama", (0.05, 0.55, 0), math.pi * 0.0, warna="#7a2a3a", kulit="#e0b896", rambut="#6a3a20")
    e = OBJ["sekat"]["engsel"]
    e.rotation_euler = (0, 0, -0.9); e.keyframe_insert("rotation_euler", frame=1)
    if "3a" in SET_SHOTS:
        a, b, _ = RANGE["3a"]
        pindah(pr, a, (0.05, 0.75, 0), 0.0)
        seketika(pr, a, shL=(-1.1, 0.25, 0), elL=1.2, shR=(-1.1, -0.25, 0), elR=1.2)
        for k, c in enumerate(cg):
            bpy.context.scene.frame_set(a); PK_tempel = None
        scn.frame_set(a); bpy.context.view_layer.update()
        for k, (c, s) in enumerate(zip(cg, "LR")):
            h = pr["hand" + s]; c.location = h.matrix_world.translation + Vector((0, 0, 0.02))
            bpy.context.view_layer.update(); mw = c.matrix_world.copy(); c.parent = h; c.matrix_parent_inverse = h.matrix_world.inverted(); c.matrix_world = mw
        jalan(pr, a + 6, a + 50, (0.05, 0.75, 0), (0.15, 0.45, 0), langkah=8, rotz=0.0, lengan=False)
        ekspresi(pr, a + 20, "senyum")
        lihat(p1, a + 30, yaw=1.1, dur=10); ekspresi(p1, a + 36, "senyum")
        lihat(p2, a + 38, yaw=-1.0, dur=10); ekspresi(p2, a + 44, "senyum")
        pose(p1, a + 50, spine=(0, 0, 0.12), dur=6); pose(p1, a + 58, spine=(0, 0, -0.05), dur=6)
    if "3b" in SET_SHOTS:
        a, b, _ = RANGE["3b"]
        pindah(pr, a, (-0.45, 0.42, 0), -0.3)
        f = a + 10
        for k in range(3):   # ketukan ringan: daun pintu bergoyang
            pose(pr, f + k * 9, dur=3, overshoot=0, shR=(-1.25, -0.1, 0), elR=0.35)
            pose(pr, f + k * 9 + 4, dur=4, overshoot=0, shR=(-0.9, -0.1, 0), elR=0.9)
            e.keyframe_insert("rotation_euler", frame=f + k * 9 + 2)
            e.rotation_euler.z = -0.95; e.keyframe_insert("rotation_euler", frame=f + k * 9 + 4)
            e.rotation_euler.z = -0.9; e.keyframe_insert("rotation_euler", frame=f + k * 9 + 8)
    cam("3a", (0.05, -2.1, 1.75), (0.0, 0.4, 1.0), 28, keys_loc=[(1.0, (0.05, -1.95, 1.72))], dof=(pr["head"], 2.4), goyang=0.0015)
    cam("3b", (-0.15, -0.62, 1.5), (-0.55, -0.08, 1.38), 40, keys_loc=[(1.0, (-0.17, -0.5, 1.4))], dof=(OBJ["sekat"]["engsel"], 2.0), goyang=0.001)
