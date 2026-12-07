"""Set C — kokpit dalam (2b, 4f, 6c = C-modern siang di atas awan; 5d = C-2015 pagi redup dengan pegunungan jauh).

2b  dari depan kursi kiri ke pintu: pramugari masuk, duduk di kursi lipat; pintu menutup; pilot kanan menoleh & mengangguk
4f  close-up dari bahu pilot: tangan memutar sakelar pintu ke UNLOCK, fokus pindah ke pintu
5d  close-up sakelar bergeser ke LOCK + lampu merah; kursi kanan dalam bayangan TANPA sosok (aturan: kopilot tak terlihat)
6c  lebar dari panel atas ke belakang: satu pilot di kursi, pramugari di kursi lipat — dua orang di kokpit
"""
import math
import bpy
from umum import *
import umum as U
import pesawat as PS
import kabin as KB

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.4, hangat=0.06)
OBJ = {}


def awan(name, y=-40, n=26, z=-6):
    m = mat("awan", "#ffffff", rough=1.0)
    for i in range(n):
        x = (i % 9 - 4) * 9 + (i * 7 % 5); yy = y - (i // 9) * 18
        sphere(f"{name}{i}", 5 + (i * 3 % 4), (x, yy, z - (i % 3)), m, scale=(1.6, 1.0, 0.45), seg=16)


def gunung(name, y=-70):
    salju = mat("salju_gunung", "#eef2f6", rough=0.8); batu = mat("batu_gunung", "#5a6270", rough=0.9)
    for i, (x, h, r) in enumerate(((-30, 22, 20), (-8, 30, 24), (18, 26, 22), (40, 20, 18), (6, 18, 26))):
        cyl(f"{name}{i}", r, h, (x, y - i * 6, h / 2 - 20), batu, r2=0.5, seg=7, bevel=0)
        cyl(f"{name}s{i}", r * 0.4, h * 0.38, (x, y - i * 6, h * 0.81 - 20), salju, r2=0.4, seg=7, bevel=0)


def bangun():
    global OBJ
    OBJ = KB.bangun("kini", baris=2, isi=0.0, terang=0.4)
    kp = OBJ["kokpit"]
    L = Langit("#ffffff", "#cfe4f8", "#3f7cc8", 1.2)
    L.atur({"5d": ("#c9d2dc", "#8ea4bc", "#40587a", 0.45)}, bawaan=("#ffffff", "#cfe4f8", "#3f7cc8", 1.2))
    awan("awan")
    g = empty("gunung_root"); gunung("gn");
    for o in bpy.data.objects:
        if o.name.startswith("gn"): o.parent = g
    tampak_shot(g, ["5d"])
    per_shot(kp["kaca"].data, "energy", {"5d": 120}, bawaan=420)
    per_shot(kp["isi"].data, "energy", {"5d": 22}, bawaan=60)
    mt = matahari("matahari", 3.5, "#fff4e0", (math.radians(55), 0, math.radians(160)))
    per_shot(mt.data, "energy", {"5d": 0.8}, bawaan=3.5)
    per_shot(mt.data, "color", {"5d": tuple(lin("#b8c8e0"))}, bawaan=tuple(lin("#fff4e0")))
    # pilot kanan (duduk, menghadap −Y) + pilot kiri (hanya 6c) + pramugari
    bpy.context.view_layer.update()
    kk = kp["kursi"]["kanan"].matrix_world.translation; ki = kp["kursi"]["kiri"].matrix_world.translation
    pk = PS.pilot("PilotKanan", (kk.x, kk.y - 0.06, 0), 0.0, kulit="#b8865e", rambut="#1b1b1b")
    PS.duduk(pk, 1)
    pl = PS.pilot("PilotKiri", (ki.x, ki.y - 0.06, 0), 0.0, kulit="#c99a76", rambut="#2a2018", kumis="#2a2018")
    PS.duduk(pl, 1)
    pr = PS.pramugari("PramC", (0.0, 0.6, 0), math.pi * 0.0)
    tampak_shot(pk["root"], ["2b", "4f"]); tampak_shot(pl["root"], ["6c"]); tampak_shot(pr["root"], ["2b", "6c"])
    e = OBJ["sekat"]["engsel"]
    for n in SET_SHOTS:
        a = RANGE[n][0]
        e.rotation_euler = (0, 0, -1.5 if n == "2b" else 0.0); e.keyframe_insert("rotation_euler", frame=a)
        U.atur_interp(e, "rotation_euler", [a], "CONSTANT")
    sk = kp["sakelar"]
    for n in SET_SHOTS:
        a = RANGE[n][0]
        sk.rotation_euler.x = {"5d": 0.0, "4f": 0.0}.get(n, 0.0); sk.keyframe_insert("rotation_euler", index=0, frame=a)
        U.atur_interp(sk, "rotation_euler", [a], "CONSTANT")
    # lampu kecil di samping sakelar (merah saat LOCK)
    bpy.context.view_layer.update()
    sp = sk.matrix_world.translation
    m_l = bpy.data.materials.new("led_sakelar"); m_l.use_nodes = True
    bsdf = m_l.node_tree.nodes["Principled BSDF"]; bsdf.inputs["Base Color"].default_value = (*lin("#3a0a0a"), 1)
    setin(bsdf, ["Emission Color", "Emission"], (*lin("#ff2a2a"), 1)); bsdf.inputs["Emission Strength"].default_value = 0.0
    sphere("led_sakelar", 0.01, (sp.x + 0.06, sp.y + 0.03, sp.z + 0.005), m_l, seg=10)
    # pelindung sakelar (dua sirip) + strip label kuning-hitam (tanpa teks) + cahaya panel hangat di pedestal (terbaca di 5d)
    lg = mat("pelindung_sakelar", "#3a3e44", metal=0.5, rough=0.35)
    for sx in (-1,):                                       # sisi kanan dibiarkan terbuka: tangan pilot meraih dari situ (4f)
        G(box(f"sirip_sakelar{sx}", (0.006, 0.05, 0.035), (sp.x + sx * 0.05, sp.y, sp.z + 0.01), lg, bevel=0.002), 0.001)
    for k in range(6):
        box(f"strip_label{k}", (0.012, 0.004, 0.008), (sp.x - 0.03 + k * 0.012, sp.y + 0.032, sp.z - 0.012), mat("strip_" + ("k" if k % 2 else "h"), "#e8c020" if k % 2 else "#1a1a1a"), bevel=0)
    for k in range(4):
        sphere(f"lampu_tombol{k}", 0.004, (sp.x - 0.05 + k * 0.03, sp.y - 0.04, sp.z - 0.005), mat("lampu_tombol_kuning", "#000000", emit="#ffb030", strength=4.0), seg=8)
    glow = lampu("panel_glow", "AREA", 0.0, "#9fe0b0", (sp.x, sp.y - 0.15, sp.z + 0.35), ukuran=0.4); arahkan(glow, (sp.x, sp.y, sp.z))
    per_shot(glow.data, "energy", {"5d": 6.0}, bawaan=0.0)

    if "2b" in SET_SHOTS:
        a, b, _ = RANGE["2b"]
        pindah(pr, a, (0.05, 0.55, 0), math.pi * 0.0)
        jalan(pr, a + 2, a + 24, (0.05, 0.55, 0), (0.03, -0.2, 0), langkah=7, rotz=0.0)
        jalan(pr, a + 24, a + 33, (0.03, -0.2, 0), (0.35, -0.62, 0), langkah=3, rotz=0.66)
        jalan(pr, a + 33, a + 41, (0.35, -0.62, 0), (0.78, -0.7, 0), langkah=2, rotz=1.75)
        putar(pr, a + 41, 0.0, dur=7)
        kle = kp["kl_engsel"]
        kunci(kle, "rotation_euler", [(a, (-1.57, 0, 0)), (a + 43, (-1.57, 0, 0)), (a + 48, (0, 0, 0))])
        kunci(pr["root"], "location", [(a + 47, (0.78, -0.7, 0)), (a + 52, (0.78, -0.72, 0))]); PS.duduk(pr, a + 50)
        e.keyframe_insert("rotation_euler", frame=a + 40)
        U.atur_interp(e, "rotation_euler", [a + 40], "BEZIER")   # tanpa ini pintu menutup seketika di a+58 (v2 QA 2b)
        kunci(e, "rotation_euler", [(a + 58, (0, 0, 0))])
        lihat(pk, a + 46, yaw=-1.2, pitch=0.0, dur=10); ekspresi(pk, a + 50, "senyum")
        pose(pk, a + 62, neck=(0.25, 0, -1.0), dur=6); pose(pk, a + 70, neck=(0.0, 0, -1.0), dur=6)
    if "4f" in SET_SHOTS:
        a, b, _ = RANGE["4f"]
        f = K("4f", "dibuka")
        import pustaka as PK
        PK.raih(pk, "L", (sp.x, sp.y, sp.z + 0.06), f - 12, dur=8, ujung=(0, 0, -0.06))
        kunci(sk, "rotation_euler", [(f, sk.rotation_euler.copy())])
        PS.sakelar_ke(sk, f, "unlock", dur=4)
        PS.sakelar_ke(sk, f + 18, "normal", dur=5)
    if "5d" in SET_SHOTS:
        a, b, _ = RANGE["5d"]
        f = K("5d", "mengunci")
        PS.sakelar_ke(sk, f, "lock", dur=5)
        bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=f + 4)
        bsdf.inputs["Emission Strength"].default_value = 6.0
        bsdf.inputs["Emission Strength"].keyframe_insert("default_value", frame=f + 5)
    if "6c" in SET_SHOTS:
        a, b, _ = RANGE["6c"]
        kp["kl_engsel"].rotation_euler = (0, 0, 0); kp["kl_engsel"].keyframe_insert("rotation_euler", frame=a)
        U.atur_interp(kp["kl_engsel"], "rotation_euler", [a], "CONSTANT")
        pindah(pr, a, (0.78, -0.72, 0), 0.0); PS.duduk(pr, a)
        lihat(pr, a + 10, yaw=0.5, dur=10); lihat(pl, a + 18, yaw=-0.6, dur=10); ekspresi(pl, a + 20, "senyum")

    pd = (pr["head"], 2.2)
    cam("2b", (-0.45, -2.0, 1.4), (0.6, -0.4, 1.0), 24, keys_loc=[(1.0, (-0.38, -1.95, 1.4))], dof=pd, goyang=0.0015)
    cam("4f", (-0.38, -1.62, 1.08), (0.0, -1.25, 0.62), 42, dof=(sk, 1.6), goyang=0.0012)
    cam("5d", (-0.35, -0.85, 0.98), (0.0, -1.3, 0.66), 50, keys_loc=[(1.0, (-0.32, -0.92, 0.96))], dof=(sk, 1.8), goyang=0.0008)
    cam("6c", (-0.42, -1.7, 1.9), (0.62, -0.55, 1.05), 16, keys_loc=[(1.0, (-0.4, -1.66, 1.89))], dof=(pr["head"], 2.2), goyang=0.0012)
