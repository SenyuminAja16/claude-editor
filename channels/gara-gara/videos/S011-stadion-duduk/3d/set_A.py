"""Set A — stadion Inggris modern (1a, 5e, 6a–6c, 8a–8c). Mangkuk persegi rapat beratap, kursi merah bernomor, suporter kaus merah
generik (tanpa lambang/sponsor), papan reklame tanpa merek.

1a/8c  frame sama (loop): tribun belakang gawang penuh suporter duduk bertepuk, kamera rendah dari pinggir lapangan menyapu barisan kursi
8a     suporter duduk menonton, satu berdiri sebentar lalu duduk · 8b close-up satu kursi kosong di tengah barisan, syal diletakkan
5e     pintu putar dengan penghitung (A-pintu-putar) · 6a–6c malam, kursi berpagar, suporter berdiri bernyanyi (A-2022-berpagar)
Sumbu: lapangan di pusat, panjang sepanjang X; tribun belakang gawang kanan di x > 58.
"""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2, vinyet=0.35, hangat=0.05, hidup=0.3)
DK = dict(a=58.0, b=40.0, rc=7.0)


def bangun():
    rr = random.Random(11)
    malam = {"6a", "6b", "6c"}
    # ---------------- langit & matahari sore (dari belakang atap tribun kanan → cahaya keemasan ke lapangan)
    L = Langit("#f4d2a8", "#b9d2ea", "#6a98c8", 1.0, tengah_pos=0.3)
    L.atur({n: ("#0c1020", "#121a30", "#05070f", 0.25) for n in malam})
    sun = matahari("matahari_sore", 3.2, "#ffd9a8", (math.radians(68), 0, math.radians(-75)), sudut=0.02)
    per_shot(sun.data, "energy", lambda n: 0.0 if n in malam else 3.2)
    SD.lapangan()
    box("tanah_luar", (400, 400, 0.1), (0, 0, -0.12), mat("aspal_luar", "#55585c", rough=0.9), bevel=0)
    # ---------------- tribun dua tingkat mengelilingi
    beton = mat_foto("beton_tribun", "Concrete034", 0.35, tint="#c9c6c0", tint_kuat=0.6, kotor=0.0)
    t1, info1 = SD.tribun_sapu("tribun1", "persegi", 0.0, 24, dalam=0.8, naik=0.36, z0=0.6, m=beton, dinding_depan=0.9, **DK)
    o2 = 0.25 + 24 * 0.8 + 2.5
    t2, info2 = SD.tribun_sapu("tribun2", "persegi", o2, 18, dalam=0.85, naik=0.52, z0=0.6 + 24 * 0.36 + 3.2, m=beton, dinding_depan=1.2,
                               dinding_belakang=3.5, **DK)
    # fasad balkon antar-tingkat (pita gelap + papan LED tipis)
    fas = SD.tribun_sapu("fasad_balkon", "persegi", o2 - 0.3, 0, z0=0.6 + 24 * 0.36 + 1.0, m=mat("fasad_balkon", "#2a2e36", rough=0.4),
                         dinding_depan=2.2, dinding_belakang=0.0, tebal_bawah=False, **DK)[0]
    led = SD.tribun_sapu("led_balkon", "persegi", o2 - 0.35, 0, z0=0.6 + 24 * 0.36 + 1.6, m=mat("led_balkon", "#c8202a", emit="#ff4a4a",
                         strength=1.2), dinding_depan=0.5, dinding_belakang=0.0, tebal_bawah=False, **DK)[0]
    merah = ["#b8141e", "#c41a24", "#ad1219"]
    wk = lambda i, r, x, y: merah[(i * 7 + r * 3) % 3]
    baju = ["#c8202a"] * 6 + ["#e8e6e0", "#20242c", "#2c3e66", "#d8a030"]
    tangga = lambda x, y: (int((math.atan2(y, x) + math.pi) / (2 * math.pi) * 128) + 6) % 12 != 0   # lorong tangga ±3 m tiap ±30°
    KOSONG = [(61.0, 2.0), (62.6, -4.0)]                     # kursi tokoh rig 8a & kursi kosong 8b
    sek = tangga
    kosong = lambda x, y: any((x - a) ** 2 + (y - b) ** 2 < 0.3 ** 2 for a, b in KOSONG)
    malam_ = ["6a", "6b", "6c"]
    siang_ = [n for n in SET_SHOTS if n not in malam_]
    oa1 = SD.isi_tribun("A1", "persegi", info1, warna_kursi=wk, penonton=0.88, berdiri=0.0, baju=baju, seed=3, sektor=sek, amp=0.04, tanpa_orang=kosong, **DK)
    oa2 = SD.isi_tribun("A2", "persegi", info2, warna_kursi=wk, penonton=0.85, berdiri=0.0, baju=baju, seed=4, sektor=sek, amp=0.04, tanpa_orang=kosong, **DK)
    for o in (oa1.get("duduk"), oa2.get("duduk")): tampak_shot(o, siang_)
    # 2022: suporter berdiri di barisan kursi berpagar (kursi tetap; orang berdiri di depan kursinya)
    b1 = SD.isi_tribun("B1", "persegi", info1, penonton=0.9, berdiri=1.0, baju=baju, seed=13, sektor=sek, amp=0.07, kursi=False, **DK)
    b2 = SD.isi_tribun("B2", "persegi", info2, penonton=0.88, berdiri=1.0, baju=baju, seed=14, sektor=sek, amp=0.07, kursi=False, **DK)
    for o in (b1.get("berdiri"), b2.get("berdiri")): tampak_shot(o, malam_)
    rel = mat("rel_baris", "#b9bec4", metal=0.8, rough=0.3)
    for t_, (info, sm) in enumerate(((info1, 0.8), (info2, 0.85))):
        for r, (o, z) in enumerate(info):
            pts = SD.denah("persegi", o - 0.42, **DK)
            cv = bpy.data.curves.new(f"rel{t_}_{r}", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.022; cv.bevel_resolution = 1
            sp = cv.splines.new("POLY"); sp.points.add(len(pts)); sp.use_cyclic_u = True
            for i, (x, y, _, _) in enumerate(pts + [pts[0]]): sp.points[i].co = (x, y, z + 1.0, 1)
            ro = link(bpy.data.objects.new(f"rel{t_}_{r}", cv)); ro.data.materials.append(rel)
            tampak_shot(ro, malam_)
    # 6c: kotak garis tipis di sekeliling tiap orang berdiri (menggemakan 5c)
    src = PK.sumber_koleksi("SRC_kotak")
    if not src.objects:
        kb = box("SRC_kotak_o", (0.48, 0.7, 1.9), (0, 0, 0.95), mat("kotak_garis", "#ffffff", emit="#9ad8ff", strength=3.0), bevel=0)
        kb.modifiers.new("w", "WIREFRAME").thickness = 0.015
        PK.pindah_ke(kb, src)
    for nm, ob in (("k1", b1.get("berdiri")), ("k2", b2.get("berdiri"))):
        if ob is None: continue
        me = ob.data
        pts = [(v.co.x, v.co.y, v.co.z, me.attributes["rz"].data[i].value, "#ffffff", "#000000", 0, 1.0) for i, v in enumerate(me.vertices)]
        ko = SD.sebar("kotak_" + nm, src.objects[0], pts)
        tampak_shot(ko, ["6c"])
        if "6c" in SET_SHOTS:
            tampak(ko, K("6c", "satu tempat"), True)

    # atap: cincin datar miring dari belakang tribun 2 ke dalam (o 10 … o2+19), rangka di bawah
    atap_m = mat("atap_stadion", "#d9dde2", metal=0.4, rough=0.35)
    zt = 0.6 + 24 * 0.36 + 3.2 + 18 * 0.52 + 5.0
    a_in, a_out = SD.denah("persegi", 9.0, **DK), SD.denah("persegi", o2 + 18 * 0.85 + 1.0, **DK)
    verts = [(x, y, zt + 1.5) for x, y, _, _ in a_in] + [(x, y, zt) for x, y, _, _ in a_out]
    n = len(a_in); faces = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    me = bpy.data.meshes.new("atap"); me.from_pydata(verts, [], faces)
    atap = link(bpy.data.objects.new("atap", me)); atap.data.materials.append(atap_m)
    sl = atap.modifiers.new("tebal", "SOLIDIFY"); sl.thickness = 0.6
    rangka = mat("rangka_atap", "#9aa0a8", metal=0.7, rough=0.3)
    for i, (x, y, nx, ny) in enumerate(SD._rapatkan(SD.denah("persegi", 9.0, **DK), 12.0)):
        o_out = o2 + 18 * 0.85 + 1.0
        rod(f"rusuk{i}", (x, y, zt + 1.2), (x + nx * (o_out - 9), y + ny * (o_out - 9), zt - 0.4), 0.18, rangka)
    # tepi dalam atap: lampu sorot berderet (malam menyala)
    for i, (x, y, nx, ny) in enumerate(SD._rapatkan(SD.denah("persegi", 9.6, **DK), 9.0)):
        box(f"sorot_atap{i}", (1.2, 0.6, 0.5), (x, y, zt + 1.0), mat("sorot_atap", "#ffffff", emit="#f4f6ff", strength=0.3), bevel=0.05)
    for k, (x, y) in enumerate(((60, 42), (-60, 42), (60, -42), (-60, -42))):
        L_ = lampu(f"sorot_malam{k}", "SPOT", 0.0, "#eef2ff", (x * 0.8, y * 0.8, zt)); arahkan(L_, (0, 0, 0))
        L_.data.spot_size = math.radians(90); L_.data.spot_blend = 0.7
        per_shot(L_.data, "energy", lambda n: 7.0e5 if n in malam else 0.0)
    # papan reklame di sekeliling lapangan
    SD.papan_reklame("rek_s", -52, 52, -39.5); SD.papan_reklame("rek_n", -52, 52, 39.5, seed=5)
    r = SD.papan_reklame("rek_e", -34, 34, 0, seed=7); r.rotation_euler.z = math.pi / 2; r.location.x = 56.5
    # bendera sudut & bangku cadangan
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(f"bendera_t{sx}{sy}", (sx * 52.5, sy * 34, 0), (sx * 52.5, sy * 34, 1.5), 0.02, mat("tiang_bendera", "#f2f2f2"))
            box(f"bendera{sx}{sy}", (0.02, 0.45, 0.32), (sx * 52.5, sy * 34 + 0.23, 1.33), mat("bendera_sudut", "#f2d020", rough=0.6), bevel=0)

    # ---------------- kamera
    # 1a / 8c (loop, frame sama): rendah dari pinggir lapangan dekat sudut, menyapu tribun belakang gawang kanan
    for n in ("1a", "8c"):
        cam(n, (40.0, -26.0, 1.5), (60.0, 2.0, 9.0), 26, keys_loc=[(1.0, (41.5, -20.0, 3.2))], keys_tgt=[(1.0, (61.0, 10.0, 10.5))],
            goyang=0.0015)
    # ---------------- 8a: satu suporter berdiri saat peluang gol lalu duduk lagi
    x8, y8 = 61.0, 2.0; z8 = 0.6 + 3 * 0.36
    S = T("Suporter8a", (x8 + 0.05, y8, z8), -math.pi / 2, baju="#c8202a", kulit="#e9cdb4", celana="#2c3a5a")
    duduk = dict(hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.02)
    seketika(S, 1, **duduk)
    tampak_shot(S["root"], ["8a"])
    if "8a" in SET_SHOTS:
        a, b, _ = RANGE["8a"]
        f = a + 14
        pose(S, f, dur=10, hipL=(0, 0, 0), knL=0, hipR=(0, 0, 0), knR=0, tinggi=0.0, shL=(-2.6, 0.3, 0), shR=(-2.6, 0.3, 0), elL=0.3, elR=0.3)
        ekspresi(S, f, "kaget")
        pose(S, f + 34, dur=12, shL=(-0.3, 0.1, 0), shR=(-0.3, 0.1, 0), elL=0.6, elR=0.6, **duduk)
        ekspresi(S, f + 36, "senyum")
    # ---------------- 8b: kursi kosong bernomor, tangan meletakkan syal
    xs, ys, zs = 62.6, -4.0, 0.6 + 5 * 0.36
    nb = bpy.data.curves.new("nomor_kursi", "FONT"); nb.body = "27"; nb.align_x = "CENTER"; nb.size = 0.07; nb.extrude = 0.002
    no = link(bpy.data.objects.new("nomor_kursi", nb)); no.location = (xs + 0.19, ys, zs + 0.72); no.rotation_euler = (math.pi / 2, 0, -math.pi / 2)
    no.data.materials.append(mat("nomor_putih", "#f4f4f0"))
    syal = PR.bendera_kain("syal_8b", 1.1, 0.2, (xs - 0.05, ys, zs + 0.52), "#c8202a", rot=(math.pi / 2, 0, math.pi / 2), kuat=0.01,
                           garis="#f2f2ee")
    tg = PK.tangan("tangan_8b", (xs - 0.3, ys + 0.2, zs + 0.9), rot=(0, 0.6, 0), kulit="#e9cdb4", lengan="#c8202a")
    tampak_shot(tg["root"], ["8b"]); tampak_shot(syal, ["8b"])
    if "8b" in SET_SHOTS:
        a, b, _ = RANGE["8b"]; fs = K("8b", "tempatnya")
        PK.gerak(syal, [(a, (xs - 0.35, ys + 0.1, zs + 1.0)), (fs, (xs - 0.05, ys, zs + 0.52))])
        PK.gerak(tg["root"], [(a, (xs - 0.55, ys + 0.2, zs + 1.05)), (fs, (xs - 0.3, ys + 0.12, zs + 0.62)), (fs + 10, (xs - 0.3, ys + 0.12, zs + 0.62)),
                              (b, (xs - 0.9, ys + 0.3, zs + 1.3))])
        PK.jari_pose(tg, a, (0.6, 0.6, 0.7, 0.7), dur=1); PK.jari_pose(tg, fs + 2, (0.1, 0.1, 0.2, 0.2), dur=8)
    # ---------------- 5e: pintu putar modern + penghitung
    X5, Y5 = 0.0, -95.0
    box("dinding_pp", (14, 0.4, 4.0), (X5, Y5 + 1.2, 2.0), mat("dinding_pp", "#5a6068", rough=0.5), bevel=0)
    box("lantai_pp", (20, 12, 0.1), (X5, Y5 - 2, -0.04), mat("lantai_pp", "#8e8e8a", rough=0.7), bevel=0)
    rotor = []
    for k in range(3):
        r_, rt = PR.pintu_putar(f"ppm{k}", (X5 - 2.2 + k * 2.2, Y5, 0), rz=0.0, modern=True)
        rotor.append(rt)
        G(box(f"sekat_pp{k}", (0.12, 1.6, 1.1), (X5 - 2.2 + k * 2.2 - 0.62, Y5, 0.55), mat("stainless", "#c9ced2", metal=0.85, rough=0.22),
              bevel=0.02), 0.003)
    layar = empty("layar_hitung", (X5 + 0.9, Y5 + 0.95, 2.3))
    G(box("layar_badan", (1.3, 0.12, 0.6), (0, 0, 0), mat("layar_hitam", "#101214", rough=0.3), parent=layar, bevel=0.02), 0.003)
    angka = ["39.996", "39.997", "39.998", "39.999", "40.000"]
    teks = []
    for i, t in enumerate(angka):
        tc = bpy.data.curves.new(f"hitung{i}", "FONT"); tc.body = t; tc.align_x = "CENTER"; tc.align_y = "CENTER"; tc.size = 0.22
        to = link(bpy.data.objects.new(f"hitung{i}", tc)); to.parent = layar; to.location = (0, -0.07, 0.05); to.rotation_euler = (math.pi / 2, 0, 0)
        to.data.materials.append(mat("angka_hijau" if i < 4 else "angka_merah", "#3aff9a" if i < 4 else "#ff4a3a",
                                     emit="#3aff9a" if i < 4 else "#ff4a3a", strength=3.0))
        teks.append(to)
    tc = bpy.data.curves.new("kapasitas", "FONT"); tc.body = "KAPASITAS 40.000"; tc.align_x = "CENTER"; tc.size = 0.075
    to = link(bpy.data.objects.new("kapasitas", tc)); to.parent = layar; to.location = (0, -0.07, -0.2); to.rotation_euler = (math.pi / 2, 0, 0)
    to.data.materials.append(mat("angka_putih", "#ffffff", emit="#ffffff", strength=1.5))
    if "5e" in SET_SHOTS:
        a, b, _ = RANGE["5e"]
        step = max(10, (b - a - 20) // 5)
        for i, to in enumerate(teks):
            tampak(to, 1, False); tampak(to, a + i * step, True)
            if i < 4: tampak(to, a + (i + 1) * step, False)
        for k in range(4):                                      # suporter lewat satu per satu di loket tengah
            P_ = T(f"Lewat{k}", (X5, Y5 - 3.0, 0), math.pi, baju=rr.choice(baju), kulit="#e9cdb4", celana="#2c3a5a")
            f0 = a - 30 + k * step
            jalan(P_, f0, f0 + 40, (X5 + 0.0, Y5 - 2.6 - k * 0.0, 0), (X5, Y5 + 0.9, 0), langkah=8)
            tampak(P_["root"], 1, False); tampak(P_["root"], max(1, f0 - 1), True); tampak(P_["root"], f0 + 40, False)
            PK.gerak(rotor[1], [(f0 + 14, (0, 0, k * 2 * math.pi / 3)), (f0 + 24, (0, 0, (k + 1) * 2 * math.pi / 3))], path="rotation_euler")
    L5 = lampu("lampu_loket", "AREA", 400, "#f4f6ff", (X5, Y5 - 1.0, 3.6), ukuran=4.0)
    cam("8a", (52.0, 6.5, 3.0), (61.2, 1.8, 2.7), 50, goyang=0.001)
    cam("8b", (60.3, -4.15, 5.0), (62.6, -4.0, 2.75), 50, keys_loc=[(1.0, (60.6, -4.1, 4.75))], goyang=0.0008)
    cam("5e", (X5 + 2.6, Y5 - 2.6, 1.7), (X5 + 0.5, Y5 + 0.9, 1.6), 45, keys_loc=[(1.0, (X5 + 1.3, Y5 - 1.4, 1.75))],
        keys_tgt=[(1.0, (X5 + 0.9, Y5 + 0.95, 2.2))], goyang=0.001)
    cam("6a", (40.0, -26.0, 1.5), (60.0, 2.0, 9.0), 28, keys_loc=[(1.0, (40.5, -24.0, 3.5))], goyang=0.0015)
    cam("6b", (58.6, -12.0, 2.9), (60.5, 6.0, 2.4), 45, keys_loc=[(1.0, (58.8, -9.0, 2.9))], goyang=0.001)
    cam("6c", (49.0, -3.0, 20.0), (62.0, 0.0, 5.0), 35, keys_loc=[(1.0, (47.0, -3.0, 21.0))], goyang=0.001)
