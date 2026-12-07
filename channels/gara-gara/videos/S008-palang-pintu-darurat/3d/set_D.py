"""Set D — jalan Chicago musim dingin (3a siang bersalju 30 Des 1903 · 5a pagi kelabu Januari 1904). Satuan meter.
Fasad teater GENERIK (batu krem, lengkung besar, kanopi berlampu), bukan rekonstruksi fasad Iroquois; tanpa nama di bangunan.

Jalan membujur sumbu X (y −4…4), trotoar y ±4…±6. Fasad teater di sisi utara (y 6, depan −Y), x −7…7, tinggi 20.
Kanopi y 3,6…6, z 4,2, tepi berderet bohlam (menyala di 3a, mati di 5a). Lima pintu kayu ganda di lantai dasar.
Deret gedung bata (rumah_georgia) mengapit; salju di trotoar, atap, & lis. Kereta kuda berhenti di depan (3a).
3a: keluarga bermantel (dari belakang) berjalan masuk; salju turun. 5a (D-1904): pintu tengah dipaku papan CLOSED, kanopi mati,
petugas kota bermantel memeriksa engsel pintu sebelah & mencatat.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z
import pintu as PN
import teater as TT

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(1230)


def M_(n, c, **k):
    return P.M(n, c, **k)


def fasad():
    root = empty("fasad", (0, 6.0, 0))
    batu = mat_textured("batu_krem", "#d8ccb4", "#c8bca4", "cloth", 10, rough=0.85)
    batu_g = mat_textured("batu_gelap", "#a89c88", "#988c78", "cloth", 10, rough=0.85)
    salju = M_("salju", "#f4f6fa", rough=0.6)
    G(box("fasad_badan", (14, 4, 20), (0, 2, 10), batu, parent=root, bevel=0.02), 0.02)
    G(box("fasad_dasar", (14.2, 0.3, 0.5), (0, -0.1, 0.25), batu_g, parent=root, bevel=0.02), 0.012)
    G(box("fasad_ambang", (14.2, 0.3, 0.6), (0, -0.1, 3.4), batu_g, parent=root, bevel=0.02), 0.012)
    # lengkung besar di atas pintu masuk
    for i in range(13):                                               # lengkung setengah lingkaran dari batu-batu
        a = math.pi * i / 12; r = 4.0
        G(box("lengkung_batu", (0.95, 0.5, 0.55), (math.cos(a) * r, -0.2, 8.0 + math.sin(a) * r), batu_g, rot=(0, -a + math.pi / 2, 0), parent=root, bevel=0.03), 0.008)
    for sx in (-1, 1): G(box("lengkung_kaki", (0.95, 0.5, 3.6), (sx * 4.0, -0.2, 6.2), batu_g, parent=root, bevel=0.03), 0.008)
    bidang("lengkung_kaca", 7.4, 3.6, (0, -0.06, 6.2), M_("kaca_lengkung", "#3a4a5a", rough=0.15), parent=root)
    G(cyl("lengkung_kaca_atas", 3.7, 0.04, (0, -0.06, 8.0), M_("kaca_lengkung", "#3a4a5a", rough=0.15), rot=(math.pi / 2, 0, 0), parent=root, seg=40), 0.004)
    for x in (-2.5, 0, 2.5): G(box("kisi_lengkung", (0.12, 0.1, 7.2), (x, -0.08, 7.9), batu_g, parent=root, bevel=0.01), 0.004)
    for sx in (-1, 1):
        for dx in (0, 1.0):
            G(cyl("tiang", 0.32, 9.0, (sx * (4.9 + dx), -0.35, 8.5), batu, parent=root, seg=20), 0.012)
            G(box("tiang_kepala", (0.85, 0.85, 0.4), (sx * (4.9 + dx), -0.35, 13.1), batu_g, parent=root, bevel=0.03), 0.008)
    for lt, z in enumerate((14.8, 17.4)):
        for k in range(5):
            x = -5.2 + k * 2.6
            box("jendela_atas", (1.2, 0.05, 1.8), (x, -0.03, z), M_("kaca_gelap", "#2a323c", rough=0.15), parent=root, bevel=0)
            G(box("jendela_lis", (1.5, 0.25, 0.15), (x, -0.12, z - 1.0), batu_g, parent=root, bevel=0.01), 0.006)
            box("salju_lis", (1.5, 0.25, 0.06), (x, -0.12, z - 0.9), salju, parent=root, bevel=0.01)
    G(box("kornis", (14.8, 1.0, 0.8), (0, -0.2, 19.8), batu_g, parent=root, bevel=0.04), 0.014)
    box("salju_kornis", (14.8, 1.0, 0.15), (0, -0.2, 20.25), salju, parent=root, bevel=0.03)
    # lima pintu
    OBJ["pintu"] = []
    for k, x in enumerate((-4.8, -2.4, 0.0, 2.4, 4.8)):
        OBJ["pintu"].append(PN.pintu_kayu_1903(f"pintu_depan{k}", (x, 5.85, 0), w=1.8, h=2.8))
    # kanopi + bohlam
    kn = empty("kanopi", (0, 0, 0))
    G(box("kanopi_badan", (12.5, 2.6, 0.5), (0, 4.75, 4.3), M_("kanopi_besi", "#3a3a34", metal=0.5, rough=0.4), parent=kn, bevel=0.03), 0.01)
    box("salju_kanopi", (12.5, 2.6, 0.12), (0, 4.75, 4.6), salju, parent=kn, bevel=0.03)
    G(box("kanopi_papan", (12.5, 0.1, 0.9), (0, 3.4, 4.3), M_("papan_emas", "#b8903a", metal=0.6, rough=0.35), parent=kn, bevel=0.02), 0.008)
    bh = mat("bohlam_kanopi", "#fff2d0", emit="#ffd890", strength=5.0)
    for x in [i * 0.35 - 6.1 for i in range(36)]:
        for z in (3.95, 4.65): sphere("bohlam", 0.06, (x, 3.32, z), bh, seg=8, parent=kn)
    inp = bh.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    per_shot(inp, "default_value", {"5a": 0.0}, 5.0)
    Lk = lampu("cahaya_kanopi", "AREA", 0, "#ffd890", (0, 4.6, 3.9), ukuran=10.0); arahkan(Lk, (0, 4.6, 0))
    per_shot(Lk.data, "energy", {"3a": 1500.0}, 0.0)
    # 5a: papan CLOSED dipaku silang di pintu tengah
    pp = empty("papan_tutup", (0, 5.72, 0))
    m_closed = mat_gambar("closed_m", tekstur("closed.png"))
    bidang("papan_closed", 1.9, 0.57, (0, -0.06, 1.7), m_closed, parent=pp)
    G(box("papan_closed_kayu", (1.95, 0.05, 0.6), (0, -0.02, 1.7), M_("papan_kayu", "#6a4a2e", rough=0.8), parent=pp, bevel=0.01), 0.004)
    for s in (-1, 1):
        G(box("papan_silang", (2.6, 0.06, 0.25), (0, -0.09, 1.3), M_("papan_kayu2", "#7a5a3a", rough=0.8), rot=(0, s * 0.85, 0), parent=pp, bevel=0.01), 0.004)
    tampak_shot(pp, ["5a"])


def kereta_kuda(nama, loc, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    cok = M_("kuda_coklat", "#5a3a22", rough=0.6); hit = M_("kereta_hitam", "#1c1c20", rough=0.4)
    kd = empty(nama + "_kuda", (2.4, 0, 0), root)
    G(sphere(nama + "_kuda_badan", 1.0, (0, 0, 1.35), cok, scale=(0.9, 0.38, 0.42), parent=kd, seg=24), 0.01)
    leher = empty(nama + "_leher", (0.7, 0, 1.55), kd); leher.rotation_euler = (0, 0.6, 0)
    G(cyl(nama + "_leher_m", 0.2, 0.8, (0, 0, 0.35), cok, parent=leher, r2=0.15, seg=16), 0.008)
    G(sphere(nama + "_kepala", 1.0, (0.12, 0, 0.82), cok, scale=(0.36, 0.15, 0.17), parent=leher, seg=16), 0.008)
    G(cyl(nama + "_surai", 0.06, 0.8, (-0.12, 0, 0.4), M_("surai", "#1a120c"), parent=leher, seg=8), 0.004)
    for x in (-0.6, 0.6):
        for y in (-0.18, 0.18):
            G(cyl(nama + "_kaki", 0.07, 1.0, (x, y, 0.5), cok, parent=kd, r2=0.055, seg=10), 0.006)
    G(cyl(nama + "_ekor", 0.07, 0.6, (-0.95, 0, 1.2), M_("surai", "#1a120c"), rot=(0, 0.6, 0), parent=kd, seg=8), 0.004)
    G(box(nama + "_selimut", (0.9, 0.82, 0.08), (0, 0, 1.75), M_("selimut_kuda", "#6a1a22", rough=0.9), parent=kd, bevel=0.03), 0.004)
    OBJ["leher"] = leher
    G(box(nama + "_kabin", (1.8, 1.4, 1.5), (0, 0, 1.6), hit, parent=root, bevel=0.1), 0.012)
    G(box(nama + "_atap", (2.0, 1.5, 0.12), (0, 0, 2.42), hit, parent=root, bevel=0.05), 0.01)
    box(nama + "_salju_atap", (1.9, 1.4, 0.08), (0, 0, 2.5), M_("salju", "#f4f6fa", rough=0.6), parent=root, bevel=0.03)
    for sy in (-1, 1): box(nama + "_jendela", (0.7, 0.03, 0.6), (0.1, sy * 0.71, 1.85), M_("kaca_kereta", "#ffd48a", emit="#ffc46a", strength=0.6), parent=root, bevel=0)
    G(box(nama + "_kusir", (0.6, 1.2, 0.3), (1.15, 0, 2.1), hit, parent=root, bevel=0.04), 0.006)
    for x, r in ((-0.6, 0.55), (0.7, 0.45)):
        for sy in (-1, 1): Z.roda(nama + "_roda", (x, sy * 0.78, r), r=r, w=0.08, parent=root)
    for sy in (-1, 1): G(rod(nama + "_tiang_tarik", (0.9, sy * 0.35, 1.0), (2.9, sy * 0.35, 1.2), 0.025, M_("kayu_tarik", "#4a2a18"), parent=root), 0.003)
    return root


def bangun_dunia():
    L = Langit("#d0d4da", "#b0b8c4", "#8a96a8", 1.4)
    L.atur({"5a": ("#c4c8cc", "#a8b0b8", "#8a929c", 1.1)}, ("#d0d4da", "#b0b8c4", "#8a96a8", 1.4))
    mh = matahari("mendung", 2.0, "#e4eaf4", (math.radians(55), 0, math.radians(-30)), sudut=0.3)
    per_shot(mh.data, "energy", {"5a": 1.4}, 2.0)
    isi = lampu("isi_langit", "AREA", 6000, "#d8e0ec", (0, 0, 25), ukuran=60); arahkan(isi, (0, 0, 0))
    salju = M_("salju", "#f4f6fa", rough=0.6)
    jl = mat_textured("jalan_salju", "#c8ccd2", "#b4b8be", "cloth", 2.0, rough=0.7, extra_dark="#8a8e94")
    G(box("jalan", (100, 8, 0.1), (0, 0, -0.05), jl, bevel=0))
    for x in range(-40, 41, 2):                                       # bekas roda di salju
        box("bekas_roda", (2.0, 0.25, 0.012), (x, -1.2, 0.002), M_("bekas_roda", "#8a8a8e", rough=0.8), bevel=0)
        box("bekas_roda", (2.0, 0.25, 0.012), (x, 1.4, 0.002), M_("bekas_roda", "#8a8a8e", rough=0.8), bevel=0)
    for sy in (-1, 1):
        G(box("trotoar", (100, 2.2, 0.16), (0, sy * 5.1, 0.08), salju, bevel=0), 0.01)
        G(box("kerb", (100, 0.2, 0.2), (0, sy * 4.05, 0.1), M_("kerb", "#9a968e", rough=0.7), bevel=0.01), 0.008)
        for x in range(-30, 31, 3):                                   # gundukan salju di tepi
            G(P._lumpy(sphere("gundukan", 0.4, (x + rr.uniform(-1, 1), sy * 4.3, 0.18), salju, scale=(2.0, 0.6, 0.45), seg=12), kuat=0.1, skala=0.3, seed=x + 50), 0.006)
    fasad()
    bata = ["#7a4030", "#8a5a40", "#6e3a2c", "#946048", "#7e4a36"]
    for k, x in enumerate((-17.5, -11.0, 11.0, 17.5, 24.0, -24.0)):
        Z.rumah_georgia(f"gedung_u{k}", (x, 6.0, 0), w=6.4, d=8, lantai=5, bata=bata[k % 5], seed=k + 3, nyala=((0, 1), (1, 2), (2, 0)))
    for k, x in enumerate(range(-24, 30, 7)):
        Z.rumah_georgia(f"gedung_s{k}", (x, -6.0, 0), rotz=math.pi, w=6.8, d=8, lantai=4, bata=bata[(k + 2) % 5], seed=k + 20, nyala=((0, 2), (1, 1)))
    for x in (-9.0, 9.0, -20.0, 20.0):
        Z.lampu_gas(f"lampu_jalan", (x, 4.5, 0.16), nyala=True, kuat=40)
    OBJ["kereta"] = kereta_kuda("kereta", (-6.5, 2.6, 0))
    tampak_shot(OBJ["kereta"], ["3a"])
    # trem listrik jauh di ujung jalan (3a)
    tr = empty("trem", (-34.0, -1.6, 0))
    G(box("trem_badan", (8, 2.4, 2.6), (0, 0, 1.8), M_("trem_hijau", "#3a5a3a", rough=0.5), parent=tr, bevel=0.1), 0.012)
    G(box("trem_atap", (8.2, 2.5, 0.2), (0, 0, 3.2), M_("trem_atap", "#2a2a2a", rough=0.5), parent=tr, bevel=0.05), 0.008)
    for k in range(6): box("trem_jendela", (0.9, 0.04, 0.9), (-3.0 + k * 1.2, -1.22, 2.2), M_("kaca_trem", "#ffd48a", emit="#ffc46a", strength=0.8), parent=tr, bevel=0)
    a3, b3, _ = RANGE["3a"]
    kunci(tr, "location", [(a3, (-34.0, -1.6, 0)), (b3, (-26.0, -1.6, 0))], interp="LINEAR")
    tampak_shot(tr, ["3a"])
    # salju turun (3a)
    s_m = M_("butir_salju", "#ffffff", emit="#ffffff", strength=0.3)
    akar = empty("salju_turun", (0, 0, 0))
    for i in range(420):
        p = Vector((rr.uniform(-8, 8), rr.uniform(-5, 7), rr.uniform(0, 9)))
        o = sphere("butir", rr.uniform(0.018, 0.035), tuple(p), s_m, seg=6, parent=akar)
        jatuh = rr.uniform(1.4, 2.4) * (b3 - a3) / 24
        kunci(o, "location", [(a3, tuple(p + Vector((0, 0, jatuh * 0.5)))), (b3, tuple(p - Vector((rr.uniform(-0.4, 0.4), 0, jatuh * 0.5))))], interp="LINEAR")
    tampak_shot(akar, ["3a"])


def bangun_tokoh():
    a3, b3, _ = RANGE["3a"]
    # keluarga & penonton masuk (instance berdiri, dari belakang): jalan dari trotoar ke pintu
    jalur = [((-3.5, -0.2), (-2.4, 5.4)), ((-2.9, -0.4), (-2.2, 5.4)), ((-2.3, -0.1), (-2.0, 5.4)),          # keluarga 1 (ayah, anak, ibu)
             ((1.0, 3.2), (0.2, 5.4)), ((1.5, 3.0), (0.5, 5.4)),                                            # pasangan
             ((3.6, 1.5), (2.6, 5.4)), ((4.1, 1.3), (2.8, 5.4)), ((4.6, 1.6), (3.0, 5.4)),                  # keluarga 2
             ((-6.0, 4.7), (-4.6, 5.4)), ((6.5, 4.6), (4.8, 5.4))]
    jenis = ["pria_b", "anak_b", "wanita_b", "wanita_b", "pria_b", "wanita_b", "anak_b", "anak_b", "pria_b", "wanita_b"]
    for i, ((x0, y0), (x1, y1)) in enumerate(jalur):
        src = TT.penonton_src(jenis[i], i % 5)
        p0 = Vector((x0, y0 + 0.0, 0.0 if y0 < 4 else 0.16)); p1 = Vector((x1, y1, 0.16))
        d = p1 - p0; rz = math.atan2(d.x, -d.y)
        e = P.instance(f"masuk{i}", src, tuple(p0), rotz=rz)
        t0 = a3 + rr.randint(0, 20); t1 = b3 + rr.randint(10, 60)
        kunci(e, "location", [(t0, tuple(p0)), (t1, tuple(p0.lerp(p1, 0.9)))], interp="LINEAR")
        for f in range(t0, t1, 6):                                   # langkah: naik-turun kecil
            e.location.z = (0.0 if f % 12 else 0.03) + (0.16 if (p0.lerp(p1, (f - t0) / (t1 - t0))).y > 4.0 else 0.0)
            e.keyframe_insert("location", index=2, frame=f)
        tampak_shot(e, ["3a"])
    # 5a: petugas kota bermantel memeriksa engsel pintu sebelah (x 2,4) & mencatat
    a5, b5, _ = RANGE["5a"]
    Q = T("Petugas", (3.0, 5.2, 0.16), math.radians(172), kulit="#e8bc98", baju="#2a2a30", celana="#22222a", rambut="#3a2a1e",
          kumis="#3a2a1e", seed=1904)
    TT.topi_bowler(Q, "#1a1a1a")
    sphere("mantel", 1.0, (0, 0.01, 0.12), mat_textured("mantel_wol", "#2e2e34", "#242428", "cloth", 16, rough=0.9), scale=(0.29, 0.23, 0.44), seg=24, parent=Q["spine"])
    bk = empty("buku_catatan", (0, 0, 0))
    G(box("buku_catatan_m", (0.12, 0.17, 0.02), (0, 0, 0), M_("sampul_buku", "#3a2a1e", rough=0.6), parent=bk, bevel=0.005), 0.002)
    box("buku_kertas", (0.11, 0.16, 0.022), (0.004, 0, 0.0), M_("kertas", "#efe8d8", rough=0.8), parent=bk, bevel=0)
    pose(Q, a5 - 2, dur=1, overshoot=0, shL=(-1.0, 0.25, 0.2), elL=1.4, neck=(0.25, 0, 0))
    scn.frame_set(a5); bpy.context.view_layer.update(); U.pegang(Q, "L", bk, dz=-0.03)
    pose(Q, a5 + 10, dur=14, shR=(-1.75, 0.15, 0.1), elR=0.35)           # meraba engsel atas
    lihat(Q, a5 + 8, yaw=0.3, pitch=0.25, dur=10)
    pose(Q, a5 + 70, dur=12, shR=(-0.9, 0.2, -0.3), elR=1.5)                             # menulis
    lihat(Q, a5 + 74, yaw=-0.2, pitch=-0.4, dur=10)
    for f in range(a5 + 84, b5, 8):
        pose(Q, f, dur=4, overshoot=0, elR=1.5 + (0.08 if (f // 8) % 2 else -0.04))
    tampak_shot(Q["root"], ["5a"])


def bangun_kamera():
    cam("3a", (2.6, -5.4, 1.35), (0.0, 6.0, 4.6), 26, keys_loc=[(1.0, (2.0, -3.9, 1.4))], goyang=0.0015)
    cam("5a", (-1.6, 1.9, 1.75), (0.2, 5.6, 1.75), 24, keys_loc=[(1.0, (-0.9, 2.0, 1.75))], keys_tgt=[(1.0, (0.9, 5.6, 1.75))], goyang=0.0012)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_kamera()
