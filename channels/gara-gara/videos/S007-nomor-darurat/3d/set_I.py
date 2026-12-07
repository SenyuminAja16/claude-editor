"""Set I — malam berangin, tiang telepon kayu di pinggir kota 1930-an (6c). Satuan meter.

Tiga tiang kayu berderet di sumbu X; kabel udara kendur di antaranya, bergoyang ditiup angin. Dua kabel di bentang tengah
saling bersenggolan tiga kali; tiap senggolan memercik dan mengirim denyut kuning "klik" yang sama (seperti 6b) melesat ke arah kota
(lampu-lampu jauh di +X). Kamera rendah dari bawah tiang ke atas, getar angin. Awan bergerak di depan bulan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.9)
OBJ = {}
rr = random.Random(66)
TIANG_X = [-14.0, 0.0, 14.0]


def bangun():
    a, b, _ = RANGE["6c"]
    Langit("#6a7aa0", "#4a5a84", "#1e2a4a", 2.2)
    bl = sphere("bulan", 2.2, (-30, 70, 38), mat("bulan_e", "#f4f0e0", emit="#eef0ff", strength=4.0))
    for k in range(7):
        aw = sphere(f"awan{k}", rr.uniform(5, 9), (-60 + k * 16, 75, 34 + rr.uniform(-4, 6)), mat("awan_gelap", "#5a6484", rough=1.0, emit="#6a7494", strength=0.4),
                    scale=(2.2, 0.6, 0.6))
        P.gerak(aw, [(a, tuple(aw.location)), (b, tuple(aw.location + Vector((10, 0, 0))))])
    bn = lampu("cahaya_bulan", "SUN", 0.8, "#9ab0ff", (0, 0, 20)); bn.rotation_euler = (math.radians(55), 0, math.radians(200))
    isi = lampu("isi_malam", "AREA", 4000, "#5a6a9a", (0, -8, 20), ukuran=30); arahkan(isi, (0, 0, 0))
    G(box("tanah", (120, 60, 0.1), (0, 10, -0.05), mat_textured("rumput_malam", "#1e2a22", "#18221c", "cloth", 4, rough=0.95), bevel=0))
    G(box("jalan_tanah", (120, 4, 0.02), (0, -3.5, 0.0), mat_textured("jalan_tanah", "#3a3428", "#2e2a20", "cloth", 3, rough=0.95), bevel=0))
    # kota jauh: deretan siluet rumah + jendela kuning kecil
    for k in range(40):
        x = 20 + k * 2.2; h = rr.uniform(4, 9)
        box(f"siluet{k}", (2.0, 2.0, h), (x, 40 + rr.uniform(-3, 3), h / 2), mat("siluet_kota", "#141a28", rough=1.0), bevel=0)
        for j in range(rr.randint(0, 3)):
            box(f"jendela_kota{k}{j}", (0.3, 0.05, 0.4), (x + rr.uniform(-0.6, 0.6), 38.9, rr.uniform(1, h - 1)), mat("jendela_kota", "#ffd07a", emit="#ffc060", strength=4.0), bevel=0)
    # pepohonan bergoyang di kiri
    for k in range(5):
        tr = empty(f"pohon{k}", (-12 + k * 5.5, 6 + rr.uniform(0, 3), 0))
        G(cyl("pohon_batang", 0.2, 3.5, (0, 0, 1.75), mat("batang_gelap", "#2a2018"), parent=tr, seg=8), 0.01)
        tj = empty("pohon_tajuk", (0, 0, 3.4), tr)
        G(sphere("pohon_daun", 1.8, (0, 0, 1.0), mat("daun_malam", "#1a2e22", rough=0.9), scale=(1, 1, 1.3), parent=tj, seg=16), 0.012)
        ayun(tj, "rotation_euler", (0.0, 0.12, 0.0), 26 + k * 3, a - 30, b + 10, fase=k)
    # tiang + kabel
    kb = mat("kabel_udara", "#0e0e10", rough=0.4, metal=0.5)
    tiang = []
    for i, x in enumerate(TIANG_X):
        Tt = Z.tiang_kabel(f"tiang{i}", (x, 0, 0), tinggi=8.0, palang=2); tiang.append(Tt)
    bpy.context.view_layer.update()
    kabel = []
    for i in range(len(tiang) - 1):
        for j, (xi, zi) in enumerate(tiang[i]["iso"]):
            if abs(xi) < 0.01: continue                                       # isolator tengah = di dalam batang tiang
            p0 = Vector((TIANG_X[i] + xi * 0, 0, zi)) + Vector((0, xi, 0))     # palang tegak lurus jalan: isolator di sumbu Y
            p1 = Vector((TIANG_X[i + 1], xi, zi))
            root, pts = Z.kabel_kendur(f"kabel{i}_{j}", (0, 0, 0), (p1 - p0).to_tuple(), kb, kendur=0.6 + 0.05 * j, n=14, r=0.012)
            root.location = p0
            kabel.append((i, j, root))
    for Tt in tiang: Tt["root"].rotation_euler = (0, 0, math.pi / 2)     # palang melintang jalan
    # goyang angin: tiap kabel berayun pada sumbu bentangnya (rotasi X lokal), fase beda
    for (i, j, root) in kabel:
        ayun(root, "rotation_euler", (0.08 + 0.03 * (j % 3), 0.0, 0.0), 20 + (j * 3) % 9, a - 20, b + 10, fase=j * 0.7 + i)
    # dua kabel bentang tengah (i=1, j=1 dan j=2) bersenggolan tiga kali
    k1 = [r for (i, j, r) in kabel if i == 0 and j == 0][0]; k2 = [r for (i, j, r) in kabel if i == 0 and j == 1][0]
    f_sama = K("6c", "klik yang sama")
    tumbuk = [f_sama - 14, f_sama + 4, f_sama + 22]
    for r_, arah in ((k1, 1), (k2, -1)):
        r_.animation_data_clear()
        f = a
        r_.rotation_euler = (0, 0, 0); r_.keyframe_insert("rotation_euler", index=0, frame=a)
        for ft in tumbuk:
            r_.rotation_euler = (-arah * 0.06, 0, 0); r_.keyframe_insert("rotation_euler", index=0, frame=ft - 8)
            r_.rotation_euler = (arah * 0.09, 0, 0); r_.keyframe_insert("rotation_euler", index=0, frame=ft)
            r_.rotation_euler = (-arah * 0.04, 0, 0); r_.keyframe_insert("rotation_euler", index=0, frame=ft + 6)
    # percikan + denyut kuning melesat ke kota (sepanjang kabel j=1 ke tiang 2 lalu menjauh)
    bpy.context.view_layer.update()
    tengah = k1.location + Vector((3.0, 0.2, -0.4))                      # dekat tiang: percikan masuk bingkai
    for n_, ft in enumerate(tumbuk):
        pc, inp = Z.lampu_kecil(f"percik{n_}", tuple(tengah), warna="#fff0a0", kuat=0.0, r=0.08)
        P.kunci_nilai(inp, [(1, 0.0), (ft - 1, 0.0), (ft, 40.0), (ft + 3, 0.0)], konstan=True)
        Lp = lampu(f"percik_L{n_}", "POINT", 0, "#ffe08a", tuple(tengah), ukuran=0.1)
        kunci(Lp.data, "energy", [(1, 0.0), (ft - 1, 0.0), (ft, 400.0), (ft + 3, 0.0)], interp="CONSTANT")
        dn, inp2 = Z.lampu_kecil(f"denyut{n_}", tuple(tengah), warna="#ffd84a", kuat=0.0, r=0.1)
        ujung = Vector((60.0, 1.2, 6.5))
        # menyusuri lengkung kabel k1 (bentang 0 dari titik senggol, lalu bentang 1), lalu melesat ke arah kota
        p0 = k1.location.copy(); L_ = TIANG_X[1] - TIANG_X[0]
        def di_kabel(x):
            s_ = (x - TIANG_X[0]) % L_ / L_ if x < TIANG_X[2] else 0.0
            return Vector((x, p0.y, p0.z - 0.6 * 4 * s_ * (1 - s_)))
        xs = [TIANG_X[0] + 3.0 + (TIANG_X[2] - TIANG_X[0] - 3.0) * k / 12 for k in range(13)]
        for k, x in enumerate(xs):
            dn.location = di_kabel(x); dn.keyframe_insert("location", frame=ft + k)
        dn.location = ujung; dn.keyframe_insert("location", frame=ft + 16)
        P.kunci_nilai(inp2, [(1, 0.0), (ft - 1, 0.0), (ft, 20.0), (ft + 16, 20.0), (ft + 17, 0.0)], konstan=True)
        Ld = lampu(f"denyut_L{n_}", "POINT", 0, "#ffd84a", (0, 0, 0), ukuran=0.1, parent=dn)
        kunci(Ld.data, "energy", [(1, 0.0), (ft - 1, 0.0), (ft, 60.0), (ft + 16, 60.0), (ft + 17, 0.0)], interp="CONSTANT")
        tampak(dn, 1, False); tampak(dn, ft, True); tampak(dn, ft + 17, False)
        tampak(pc, 1, False); tampak(pc, ft, True); tampak(pc, ft + 3, False)
    # kamera: rendah di kaki tiang tengah, menengadah ke bentang yang bersenggolan, getar angin
    c, r_, t_ = cam("6c", (-9.0, -3.4, 0.9), (-11.2, 0.0, 6.4), 24, keys_loc=[(1.0, (-9.2, -3.3, 0.95))], goyang=0.005)
