"""Set B — Hillsborough dari luar, 15 Apr 1989 (2b udara, 3a jalan, 3d pintu putar, 3e gerbang C).
Stadion tua: empat tribun beratap seng, dinding bata; Leppings Lane (tribun barat) di +Y. Jalan Leppings Lane sejajar X di y ≈ 112,
dinding keliling bata di y = 100 dengan deretan pintu putar sempit (x −32…−12) dan gerbang C (gerbang besi geser lebar, x ≈ −6).
Halaman dalam y 90…100. Rumah bata bersambung di seberang jalan & sekeliling. Polisi berkuda mengatur, tidak kasar.
Arus suporter dari belakang / berlawan cahaya (tanpa wajah jelas).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3, vinyet=0.38, hangat=0.08, hidup=0.28)
BAJU = ["#c8202a", "#c8202a", "#c8202a", "#e8e6e0", "#3a5a8a", "#4a6a9a", "#5a5e66", "#20242c", "#6a4a3a", "#8a7a5a"]
KULIT = ["#e9cdb4", "#dcb89c", "#f2dcc8", "#c9a283"]
YW = 100.0              # dinding keliling
YJ = 112.0              # sumbu jalan


def kerumunan(nama, x0, x1, y0, y1, rapat=0.55, seed=1, rz=0.0, acak_rz=0.4, angkat=0.0, amp=0.03, parent=None, kosong=None):
    rr = random.Random(seed); b, a = [], []
    x = x0
    while x < x1:
        y = y0
        while y < y1:
            if kosong and (x - kosong[0]) ** 2 / kosong[2] ** 2 + (y - kosong[1]) ** 2 / kosong[3] ** 2 < 1:
                y += rapat; continue
            t = (x + rr.uniform(-0.2, 0.2), y + rr.uniform(-0.2, 0.2), 0, rz + rr.uniform(-acak_rz, acak_rz), rr.choice(BAJU), rr.choice(KULIT),
                 rr.uniform(0, 6.28), rr.uniform(0.9, 1.07))
            (a if rr.random() < angkat else b).append(t)
            y += rapat * rr.uniform(0.85, 1.15)
        x += rapat * rr.uniform(0.85, 1.15)
    obs = []
    if b: obs.append(SD.sebar(nama + "_b", SD.sumber_orang("SRC_berdiri", "berdiri"), b, amp=amp, parent=parent))
    if a: obs.append(SD.sebar(nama + "_a", SD.sumber_orang("SRC_angkat", "angkat"), a, amp=amp, parent=parent))
    return obs


def bangun():
    rr = random.Random(15)
    Langit("#e2cfb2", "#bdbcb6", "#8e98a6", 1.15, tengah_pos=0.3)
    matahari("matahari_89b", 2.6, "#ffdcb0", (math.radians(60), 0, math.radians(-150)), sudut=0.12)   # sore dari barat (+Y), hangat
    box("tanah_sheff", (1400, 1400, 0.1), (0, 0, -0.06), mat("halaman_sheff", "#6d7559", rough=0.95), bevel=0)
    asp = mat_foto("aspal_sheff", "Asphalt031", 0.25, tint="#5a5a5c", tint_kuat=0.4, kotor=0.05)
    box("jalan_ll", (400, 15, 0.05), (0, YJ, 0.0), asp, bevel=0)
    for k, yy in enumerate((142, 167, 192, 217, 242)): box(f"jalan_b{k}", (400, 7, 0.05), (0, yy, 0.0), asp, bevel=0)
    box("halaman_stadion", (200, 230, 0.05), (0, -10, -0.035), asp, bevel=0)
    # ---------------- stadion tua (untuk udara): lapangan + empat tribun beratap seng
    lap = SD.lapangan("lapangan_hb"); lap.rotation_euler.z = math.pi / 2
    beton = mat("beton_hb", "#a8a49a", rough=0.85)
    seng = mat_seng("seng_hb", karat=0.35, warna="#7d858a")
    bata = PR.BATA()
    sisi = [  # (nama, rotz, jarak depan, panjang, baris, atap)
        ("barat", 0.0, 59.0, 80, 30, True), ("kop", math.pi, 59.0, 90, 60, True),
        ("utara", math.pi / 2, 40.0, 110, 26, True), ("selatan", -math.pi / 2, 40.0, 110, 30, True)]
    for nm, rz, y0, pj, br, atap in sisi:
        root = empty("hb_" + nm); root.rotation_euler.z = rz
        t, inf = SD.tribun_lurus("hb_tr_" + nm, -pj / 2, pj / 2, y0, br, dalam=0.6, naik=0.3, z0=0, arah=1, m=beton, dinding_belakang=3)
        t.parent = root
        yb = y0 + 0.25 + br * 0.6
        box("hb_dind_" + nm, (pj, 0.5, br * 0.3 + 4), (0, yb + 0.3, (br * 0.3 + 4) / 2), bata, parent=root, bevel=0)
        if atap:
            box("hb_atap_" + nm, (pj + 2, br * 0.6 + 6, 0.3), (0, y0 + br * 0.3 + 2, br * 0.3 + 9), seng, parent=root,
                rot=(math.radians(-5), 0, 0), bevel=0)
            for k in range(-int(pj / 2), int(pj / 2) + 1, 10):
                rod(f"hb_kol_{nm}{k}", (k, y0 + 2, 0), (k, y0 + 2, br * 0.3 + 8.8), 0.15, mat("kolom_hb", "#8a8e90", metal=0.4))
        SD.isi_lurus("hb_org_" + nm, -pj / 2 + 1, pj / 2 - 1, inf, jarak=0.7, peluang=0.45, baju=BAJU, seed=hash(nm) % 99, rz=0.0, parent=root)
    # ---------------- dinding keliling + pintu putar + gerbang C
    for (xa, xb) in ((-70, -33.0), (-11.0, -8.4), (-3.6, 60)):
        box(f"dinding_{xa}", (xb - xa, 0.45, 3.6), ((xa + xb) / 2, YW, 1.8), bata, bevel=0)
    G(box("lis_dinding", (130, 0.6, 0.25), (-5, YW, 3.7), mat("batu_lis", "#9a948a"), bevel=0.02), 0.006)
    loket = []
    for k in range(11):
        x = -32.4 + k * 1.95
        r_, rot_ = PR.pintu_putar(f"pp{k}", (x, YW, 0), rz=0.0)
        loket.append(rot_)
        if k < 10: box(f"pp_bata{k}", (0.55, 0.5, 3.6), (x + 0.98, YW, 1.8), bata, bevel=0)
    G(box("papan_pp", (21.5, 0.15, 0.6), (-22.6, YW - 0.3, 3.0), mat("papan_pp", "#e8e4d8", rough=0.6), bevel=0.01), 0.005)
    groot, dk, dn = PR.gerbang_lipat("gerbang_C", (-6.0, YW + 0.42, 0), lebar=4.8, tinggi=3.4)
    G(box("pilar_C1", (0.6, 0.6, 4.0), (-8.7, YW, 2.0), bata, bevel=0.02), 0.006)
    G(box("pilar_C2", (0.6, 0.6, 4.0), (-3.3, YW, 2.0), bata, bevel=0.02), 0.006)
    G(box("papan_C", (1.0, 0.1, 0.7), (-8.7, YW - 0.36, 3.2), mat("papan_C", "#e6e0d0", rough=0.5), bevel=0.01), 0.004)
    tc = bpy.data.curves.new("huruf_C", "FONT"); tc.body = "C"; tc.align_x = "CENTER"; tc.size = 0.55; tc.extrude = 0.01
    to = link(bpy.data.objects.new("huruf_C", tc)); to.location = (-8.7, YW - 0.42, 3.0); to.rotation_euler = (math.pi / 2, 0, 0)
    to.data.materials.append(mat("huruf_hitam", "#151515"))
    # halaman dalam + belakang tribun barat (dinding bata tinggi, mulut terowongan)
    box("halaman_dalam", (100, 10, 0.06), (-5, 95, 0.0), mat_foto("beton_halaman", "Concrete034", 0.5, tint="#a8a49c", tint_kuat=0.6, kotor=0.05), bevel=0)
    box("terowongan_luar", (4.0, 0.3, 3.0), (0, 90.4, 1.5), mat("terowongan_gelap", "#0b0b0d", rough=1), bevel=0)
    G(box("papan_terowongan", (3.0, 0.1, 0.5), (0, 90.2, 3.5), mat("papan_tw", "#e6e0d0"), bevel=0.01), 0.004)
    # ---------------- jalan Leppings Lane & rumah
    box("trotoar1", (300, 4.0, 0.15), (0, YW + 3.0, 0.07), mat("trotoar", "#8e8a84", rough=0.85), bevel=0)
    box("trotoar2", (300, 4.0, 0.15), (0, YJ + 7.5, 0.07), mat("trotoar", "#8e8a84", rough=0.85), bevel=0)
    PR.deret_rumah("rumah_ll", -120, 60, YJ + 9.6, detail=True, seed=2)
    for k, yy in enumerate((150, 175, 200, 225)):
        PR.deret_rumah(f"rumah_b{k}", -160, 120, yy, detail=False, seed=k + 5)
    for k, xx in enumerate((-95, -125, 95, 125)):
        PR.deret_rumah(f"rumah_s{k}", -80, 80, abs(xx), rz=math.copysign(math.pi / 2, -xx) if xx else 0, detail=False, seed=k + 9)
    for k, yy in enumerate((-110, -135, -160)):
        PR.deret_rumah(f"rumah_u{k}", -150, 150, -yy, rz=math.pi, detail=False, seed=k + 15)
    SD.hutan("pohon_sheff", 160, (-300, 300, -300, 300), lambda x, y: abs(x) < 140 and abs(y) < 240, seed=3,
             hijau=("#5e6e3c", "#6e7a48", "#4e5e34"), skala=(0.7, 1.2))
    # lapak syal (3a) + spanduk polos
    lp = PR.meja_kayu("lapak_syal", (-46.0, YW + 2.6, 0.15), w=1.8, d=0.7, h=0.9)
    for k in range(7):
        PR.bendera_kain(f"syal_g{k}", 0.18, 1.2, (-46.8 + k * 0.26, YW + 2.35, 1.35), "#c8202a", kuat=0.02, garis="#f2f2ee")
    rod("gantungan_syal", (-47, YW + 2.35, 1.95), (-45, YW + 2.35, 1.95), 0.02, mat("besi_hitam", "#222222"))
    PR.bendera_kain("spanduk_polos", 4.0, 0.9, (-40.0, YW + 0.32, 2.4), "#f2f0e8", kuat=0.03, garis="#c8202a")

    # ---------------- 2b udara: kerumunan berjalan di jalan-jalan
    for k, (xa, xb) in enumerate(((-120, -40), (-40, 30))):
        ob = kerumunan(f"jalan_ramai{k}", xa, xb, YJ - 4, YJ + 4, rapat=1.1, seed=k + 3, rz=-math.pi / 2, acak_rz=0.3, amp=0.05)
        for o in ob: tampak_shot(o, ["2b"]); PK.gerak(o, [(RANGE["2b"][0], (0, 0, 0)), (RANGE["2b"][1], (-4.0, 0, 0))])
    cam("2b", (70.0, 200.0, 95.0), (-15.0, 85.0, 0.0), 24, keys_loc=[(1.0, (52.0, 172.0, 62.0))], goyang=0.0008)

    # ---------------- 3a jalan: rombongan berjalan ke arah −X, kamera mundur di depan
    if "3a" in SET_SHOTS:
        a, b, _ = RANGE["3a"]
        grp = []
        for k, (dx, dy, tg, bj) in enumerate(((0, 0, 1.0, "#c8202a"), (0.5, 0.75, 0.68, "#c8202a"), (-0.9, 1.2, 1.0, "#3a5a8a"),
                                               (1.2, -0.6, 1.0, "#e8e6e0"), (-1.6, -0.4, 1.0, "#c8202a"), (2.2, 0.7, 1.0, "#5a5e66"))):
            P_ = T(f"Jalan{k}", (-26 + dx, YJ - 3.5 + dy, 0), -math.pi / 2, baju=bj, kulit=rr.choice(KULIT), tinggi=tg,
                   celana=rr.choice(["#2c3a5a", "#3a3f4a", "#24262c"]), gaya_rambut=rr.choice(["short", "side"]))
            tampak_shot(P_["root"], ["3a"])
            jalan(P_, a - 20, b + 10, (-26 + dx, YJ - 3.5 + dy, 0), (-26 + dx - 9.0, YJ - 3.5 + dy, 0), langkah=8)
            grp.append(P_)
        # ayah menggandeng anak
        pose(grp[0], a, dur=2, overshoot=0, shL=(-0.2, 0.25, 0), elL=0.2)
        pose(grp[1], a, dur=2, overshoot=0, shR=(-0.3, -0.35, 0), elR=0.1)
        for o in kerumunan("ramai_3a", -23, -8, YJ - 6, YJ + 4, rapat=0.9, seed=31, rz=-math.pi / 2, acak_rz=0.25, amp=0.05):
            tampak_shot(o, ["3a"]); PK.gerak(o, [(a, (0, 0, 0)), (b, (-7.0, 0, 0))])
        hb = T("Penjual", (-45.6, YW + 3.3, 0.15), math.pi, baju="#4a4038", kulit="#e9cdb4", topi="captain", warna_topi="#3a3530")
        tampak_shot(hb["root"], ["3a"])
        pose(hb, a + 10, dur=10, shR=(-1.2, 0.2, 0), elR=0.6)
    cam("3a", (-34.5, YJ - 2.5, 1.55), (-26.0, YJ - 3.2, 1.45), 35, keys_loc=[(1.0, (-42.0, YJ - 2.7, 1.55))],
        keys_tgt=[(1.0, (-33.0, YJ - 3.3, 1.45))], goyang=0.002)

    # ---------------- 3d antrean padat di depan pintu putar, polisi berkuda di tengah
    for o in kerumunan("antre_3d", -36, -2, YW + 1.0, YJ - 0.5, rapat=0.5, seed=41, rz=0.0, acak_rz=0.25, angkat=0.08, amp=0.035,
                       kosong=(-18.5, YW + 8.5, 2.2, 1.3)):
        tampak_shot(o, ["3d", "3e"])
    kd, kp, lh = PR.kuda("kuda_polisi", (-18.5, YW + 8.5, 0), rz=math.pi * 0.72)
    pol = PR.penunggang("PolisiKuda", kd, kulit="#e9cdb4")
    tampak_shot(kd, ["3d"])
    if "3d" in SET_SHOTS:
        a, b, _ = RANGE["3d"]
        PK.gerak(lh, [(a, (-0.6, 0, 0)), (a + 30, (-0.45, 0, 0)), (a + 60, (-0.62, 0, 0)), (b, (-0.5, 0, 0))], path="rotation_euler")
        pose(pol, a + 15, dur=12, shR=(-1.6, 0.4, 0), elR=0.3)
        for k, r_ in enumerate(loket):
            PK.gerak(r_, [(a + k * 3, (0, 0, 0)), (b, (0, 0, math.radians(90 * (2 + k % 3))))], path="rotation_euler")
    cam("3d", (-15.0, YJ + 4.0, 3.4), (-20.5, YW, 1.2), 35, keys_loc=[(1.0, (-15.8, YJ + 2.6, 3.3))], goyang=0.002)

    # ---------------- 3e gerbang C dibuka, arus masuk (berlawan cahaya)
    if "3e" in SET_SHOTS:
        a, b, _ = RANGE["3e"]
        fb = K("3e", "dibuka")
        PK.gerak(dk, [(fb - 10, (-1.2, 0, 0)), (fb + 30, (-3.4, 0, 0))])
        PK.gerak(dn, [(fb - 10, (1.2, 0, 0)), (fb + 30, (3.4, 0, 0))])
        for o in kerumunan("arus_C", -9.5, -2.5, YW + 0.6, YW + 14, rapat=0.55, seed=51, rz=math.pi, acak_rz=0.2, amp=0.06):
            tampak_shot(o, ["3e"]); PK.gerak(o, [(fb + 8, (0, 0, 0)), (b, (0, -4.5, 0))])
        for k in range(2):
            pt = T(f"Petugas{k}", (-8.2 + k * 4.4, YW - 0.8, 0), math.pi, baju="#1c2333", celana="#1c2333", topi="captain",
                   warna_topi="#14161e", kulit="#e9cdb4")
            tampak_shot(pt["root"], ["3e"])
            pose(pt, fb - 12, dur=14, shL=(-1.2, 0.3, 0), elL=0.4, shR=(-1.2, -0.3, 0), elR=0.4)
    cam("3e", (-5.0, 91.0, 0.8), (-6.0, YW, 2.0), 32, keys_loc=[(0.55, (-5.0, 91.0, 0.8)), (1.0, (-5.2, 92.0, 1.0))], goyang=0.002)
