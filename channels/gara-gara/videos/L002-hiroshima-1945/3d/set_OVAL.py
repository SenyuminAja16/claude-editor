"""Set OVAL — ruang kerja Presiden AS, musim panas 1941 (kit ruang40).
3e  Roosevelt (kartun generik) menandatangani dokumen di meja kayu besar; bendera; jendela taman. Kamera dari depan meja, dorong pelan; LD tepi kursi tamu.
3f  sangat dekat dari atas: stempel menghantam dokumen (cap DIBEKUKAN), tumpukan berkas bertali merah; kamera geser ke baris kedua.
Ruang 8×7 m, dinding belakang (jendela) di +Y. Meja di (0, 1.2), presiden duduk di belakang meja menghadap −Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.4, hangat=0.06, hidup=0.3)
MH = 0.78


def bangun():
    Langit("#cfd8e0", "#b8c4cc", "#9aa8b2", 0.4)
    R4.ruang("oval", 8.0, 7.0, 3.6, dinding="#d8d0b8", panel="#6a4a30")
    isi = lampu("isi_plafon", "AREA", 260, "#fff2e0", (0, 0.2, 3.4), ukuran=3.0); arahkan(isi, (0, 0.6, 0))
    isi2 = lampu("isi_depan", "AREA", 120, "#e8eef8", (0.5, -3.0, 2.2), ukuran=2.0); arahkan(isi2, (0, 1.4, 1.0))
    R4.karpet("karpet", (0, 0.6), 5.0, 4.0, warna="#2a3a5a", tepi="#c9a24a")
    for k, x in enumerate((-1.7, 1.7)):
        R4.jendela(f"jendela{k}", (x, 3.3, 1.9), 1.3, 2.1, cahaya=500)
    R4.meja_besar("meja", (0, 1.2, 0), w=2.1, d=1.0)
    R4.kursi("kursi_pres", (0, 2.0, 0), rz=0.0, kulit="#3a2a1e", tinggi_sandar=1.1)
    R4.bendera_tiang("bendera", (-1.3, 2.7, 0), rz=0.25)
    R4.bendera_tiang("bendera2", (1.3, 2.7, 0), gambar="bendera_as.png", rz=-0.25)
    R4.lampu_meja("lampu_meja", (0.75, 1.45, MH), energi=14)
    R4.telepon("telepon", (-0.75, 1.4, MH), rz=0.3)
    R4.jam_dinding("jam", (-3.85, 1.5, 1.8), rz=-math.pi / 2)
    R4.lukisan("lukisan", (3.88, 1.0, 2.0), rz=math.pi / 2)
    rak = mat_textured("rak_oval", "#4a3020", "#2e1c12", "wood", 3)
    G(box("rak_kiri", (0.4, 1.6, 2.2), (-3.7, -0.8, 1.1), rak, bevel=0.02), 0.004)
    rr = random.Random(5)
    for j in range(4):
        y = -1.55
        while y < -0.05:
            tb = rr.uniform(0.04, 0.08)
            box(f"buku_o{j}_{y:.2f}", (0.24, tb, rr.uniform(0.22, 0.3)), (-3.62, y + tb / 2, 0.3 + j * 0.5 + 0.13),
                mat(f"sampul{rr.randint(0, 5)}", ("#5a2a22", "#2a3a4a", "#3a4a2a", "#6a5a3a", "#3a2a3a", "#7a6a4a")[rr.randint(0, 5)], rough=0.7), bevel=0.003)
            y += tb + 0.004
    R4.kursi("kursi_tamu", (1.15, -0.1, 0), rz=math.pi + 0.4, kulit="#6a2a1e")
    R4.kursi("kursi_tamu2", (-1.2, -0.1, 0), rz=math.pi - 0.4, kulit="#6a2a1e")
    # benda kecil di meja: berkas bertali, tinta & pena, asbak, foto berbingkai
    R4.berkas("berkas_a", (-0.55, 1.05, MH), n=7, rz=0.1)
    R4.berkas("berkas_b", (0.45, 0.95, MH), n=4, rz=-0.08, gambar="dokumen2.png")
    dok = Z.kertas_gambar("dok_tanda", 0.21, 0.28, (0.0, 0.95, MH + 0.008), "dokumen0.png", rot=(-math.pi / 2, 0, 0))
    G(cyl("tinta", 0.04, 0.06, (0.3, 1.35, MH + 0.03), mat("kaca_tinta", "#1a2030", rough=0.05), seg=16), 0.0015)
    sphere("asbak", 0.07, (-0.35, 1.45, MH + 0.01), mat("kaca_asbak", "#8a9a9a", rough=0.1), scale=(1, 1, 0.3), seg=16)
    G(box("foto_bingkai", (0.16, 0.02, 0.2), (-0.85, 1.6, MH + 0.1), mat("bingkai_perak", "#b8bcbe", metal=0.8, rough=0.3), rot=(0.2, 0, 0.4), bevel=0.005), 0.001)
    # presiden duduk, tangan kanan memegang pena menandatangani (3e)
    a, b, _ = RANGE["3e"]
    PR = R4.presiden("Presiden", (0.0, 1.95, 0.3), 0.0)
    pose(PR, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
         spine=(0.35, 0, 0), shR=(-1.05, 0.15, 0), elR=1.0, shL=(-0.9, -0.2, 0), elL=1.2)
    pena = empty("pena", (0, 0, 0))
    G(cyl("pena_b", 0.008, 0.14, (0, 0, 0), mat("pena_hitam", "#141414", metal=0.3, rough=0.2), parent=pena, seg=10), 0.001)
    cyl("pena_ujung", 0.005, 0.03, (0, 0, -0.08), mat("emas", "#c9a227", metal=0.9, rough=0.25), r2=0.001, parent=pena, seg=8)
    scn.frame_set(a); bpy.context.view_layer.update(); pegang(PR, "R", pena, dz=-0.04)
    for k, f in enumerate(range(a + 20, b, 10)):                 # coretan tanda tangan: tangan bergeser kecil kiri-kanan
        pose(PR, f, dur=6, overshoot=0, shR=(-1.05 - 0.03 * math.sin(k * 1.7), 0.15 + 0.05 * math.cos(k), 0), elR=1.0 + 0.04 * math.sin(k))
    # 3f: stempel menghantam dokumen (dua kali), cap muncul; deretan berkas kedua
    a2, b2, _ = RANGE["3f"]
    st = empty("stempel", (0.05, 0.85, MH + 0.25))
    G(cyl("stempel_gagang", 0.03, 0.12, (0, 0, 0.12), mat("kayu_stempel", "#5a3a22", rough=0.4), parent=st, seg=16), 0.0015)
    G(sphere("stempel_kenop", 0.045, (0, 0, 0.2), mat("kayu_stempel", "#5a3a22", rough=0.4), parent=st, seg=16), 0.0015)
    G(box("stempel_dasar", (0.12, 0.05, 0.04), (0, 0, 0.04), mat("kayu_stempel", "#5a3a22", rough=0.4), parent=st, bevel=0.005), 0.0015)
    box("stempel_karet", (0.11, 0.045, 0.01), (0, 0, 0.015), mat("karet_merah", "#7a1a1a"), parent=st, bevel=0)
    h1, h2 = a2 + 14, a2 + 38
    kunci(st, "location", [(a2, (0.05, 0.85, MH + 0.25)), (h1 - 4, (0.05, 0.85, MH + 0.16)), (h1, (0.05, 0.85, MH + 0.01)),
                           (h1 + 8, (0.05, 0.85, MH + 0.12)), (h2 - 4, (-0.32, 0.8, MH + 0.16)), (h2, (-0.32, 0.8, MH + 0.112)),
                           (h2 + 10, (-0.32, 0.8, MH + 0.25))])
    cap_m = mat_gambar("cap_m", tekstur("cap_dibekukan.png"), rough=0.6, alpha=True)
    for k, (x, y, z, f) in enumerate(((0.05, 0.85, MH + 0.0095, h1), (-0.32, 0.8, MH + 0.1065, h2))):
        c = bidang(f"cap{k}", 0.11, 0.04, (x, y, z), cap_m, rot=(-math.pi / 2, 0, 0))
        tampak(c, 1, False); tampak(c, f, True)
    berkas2 = R4.berkas("berkas_c", (-0.32, 0.8, MH), n=7, rz=0.0, gambar="dokumen1.png")
    for k in range(3):
        R4.berkas(f"berkas_baris{k}", (-0.95 + k * 0.32, 0.55, MH), n=5 + k, rz=0.05 * (k - 1), gambar=f"dokumen{k % 3}.png")
    tampak_shot(st, ["3f"])
    # kamera
    fokus = empty("fokus_pres", (0, 1.2, 1.15))
    cam("3e", (0.55, -2.4, 1.35), (0, 1.4, 1.05), 35, keys_loc=[(1.0, (0.45, -1.7, 1.3))], dof=(fokus, 4.0), goyang=0.002)
    fokus2 = empty("fokus_cap", (0.05, 0.85, MH))
    cam("3f", (0.06, 0.68, MH + 0.62), (0.05, 0.86, MH), 60, keys_loc=[(0.6, (0.06, 0.68, MH + 0.62)), (1.0, (-0.3, 0.62, MH + 0.66))],
        keys_tgt=[(0.6, (0.05, 0.86, MH)), (1.0, (-0.32, 0.8, MH + 0.08))], dof=(fokus2, 5.6), goyang=0.002)

    # ================================================================ 7h (1939, malam) · 8g–8i (April 1945, siang mendung)
    T39, T45 = ["7h"], ["8g", "8h", "8i"]
    tampak_shot(PR["root"], ["3e", "3f", "7h"]); tampak_shot(pena, ["3e", "3f"])
    tampak_shot(dok, ["3e", "3f", "8g"])
    # pemandangan jendela per zaman: panel baru tepat di depan panel siang
    for k, x in enumerate((-1.7, 1.7)):
        asli = bpy.data.objects[f"jendela{k}_luar"]
        tampak_shot(asli, ["3e", "3f"])
        for g, sh, e in (("taman_malam.png", T39, 0.9), ("taman_mendung_bendera.png", T45, 1.6)):
            o = bidang(f"jendela{k}_{g[:-4]}", 1.3, 2.1, (x, 3.335, 1.9), mat_gambar("pemandangan_" + g, tekstur(g), emit=e, rough=1.0))
            if k == 0 and g == "taman_mendung_bendera.png":
                o.scale.x = -1                                       # jendela kiri: cermin, tiang bendera di sisi lain
            tampak_shot(o, sh)
        per_shot(bpy.data.objects[f"jendela{k}_siang"].data, "energy", {"7h": 25, "8g": 260, "8h": 220, "8i": 220}, 500)
    per_shot(isi.data, "energy", {"7h": 50, "8g": 200}, 260)
    per_shot(isi2.data, "energy", {"7h": 30, "8g": 110}, 120)
    per_shot(bpy.data.objects["lampu_meja_L"].data, "energy", {"7h": 45, "8g": 0, "8h": 30, "8i": 30}, 14)
    bohlam = bpy.data.objects["lampu_meja_bohlam"]
    per_shot(bohlam, "hide_render", lambda n: n == "8g")
    # perapian kecil menyala di 7h (dinding kanan), memberi cahaya hangat dari samping
    bata = mat_textured("bata_perapian", "#8a4a32", "#5a2e1e", "bricks", 6)
    G(box("perapian", (0.5, 1.5, 1.2), (3.68, -1.6, 0.6), bata, bevel=0.02), 0.003)
    box("perapian_lubang", (0.52, 0.8, 0.6), (3.68, -1.6, 0.35), mat("lubang_gelap", "#0e0a08"), bevel=0)
    G(box("perapian_rak", (0.6, 1.7, 0.08), (3.65, -1.6, 1.24), mat("marmer", "#e8e2d6", rough=0.3), bevel=0.01), 0.002)
    api = cyl("perapian_api", 0.18, 0.25, (3.55, -1.6, 0.2), mat("api_perapian", "#000000", emit="#ff8a30", strength=12), r2=0.03, seg=12)
    l_api = lampu("perapian_L", "POINT", 120, "#ff9a48", (3.3, -1.6, 0.45))
    tampak_shot(api, T39); per_shot(l_api.data, "energy", {"7h": 120}, 0)
    # --- 7h: tamu (Sachs) menyerahkan map; Roosevelt membaca lalu mengangkat kepala & bicara
    a7, b7, _ = RANGE["7h"]
    tamu = T("Tamu39", (0.15, 0.05, 0), math.pi, kulit="#e0b898", baju="#2e3038", celana="#2a2c32", rambut="#4a3a2e", sepatu="#1a1410")
    pose(tamu, a7, dur=1, overshoot=0, tahan=False, shR=(-1.1, 0.1, 0), elR=0.4)
    pose(tamu, a7 + 40, dur=18, shR=(-0.2, 0, 0), elR=0.2)
    tampak_shot(tamu["root"], T39)
    map39 = Z.kertas_gambar("map39", 0.23, 0.31, (0, 0, 0), "map_bersegel.png", rot=(-math.pi / 2, 0, 0))
    kunci(map39, "location", [(a7, (0.12, 0.62, 1.02)), (a7 + 36, (0.0, 1.0, MH + 0.02))])
    kunci(map39, "rotation_euler", [(a7, (-math.pi / 2 + 0.5, 0, 0)), (a7 + 36, (-math.pi / 2, 0, math.pi))])
    tampak_shot(map39, T39)
    pose(PR, a7, dur=1, overshoot=0, tahan=False, spine=(0.42, 0, 0), shR=(-0.95, 0.1, 0), elR=1.25, shL=(-0.95, -0.1, 0), elL=1.25)
    lihat(PR, a7 + 1, yaw=0.0, pitch=0.35, dur=4)
    lihat(PR, a7 + int((b7 - a7) * 0.6), yaw=0.15, pitch=-0.05, dur=12)
    pose(PR, a7 + int((b7 - a7) * 0.6), dur=12, spine=(0.15, 0, 0), shR=(-0.7, 0.2, 0), elR=1.5)
    # --- 8h/8i: Truman di kursi yang sama, berkas menumpuk; 8i Stimson meletakkan map bersegel
    TR = T("Truman", (0.0, 1.95, 0.3), 0.0, kulit="#e8c0a0", baju="#3c4250", celana="#30343e", sepatu="#1a1410", rambut="#9a948a", gaya_rambut="short")
    h = TR["head"]; logam = mat("kacamata_logam", "#2a2a28", metal=0.7, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"Truman_kcm{sx}", 0.085, 0.011, (sx * 0.125, -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=h), 0.0015)
    rod("Truman_kcm_jembatan", (-0.045, -0.315, 0.06), (0.045, -0.315, 0.06), 0.007, logam, parent=h)
    box("Truman_dasi", (0.08, 0.02, 0.32), (0, -0.25, 0.32), mat("dasi_merah", "#6a1e22"), parent=TR["spine"], bevel=0.01)
    box("Truman_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=TR["spine"], bevel=0.01)
    pose(TR, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
         spine=(0.3, 0, 0), shR=(-1.0, 0.15, 0), elR=1.1, shL=(-0.95, -0.15, 0), elL=1.2)
    tampak_shot(TR["root"], ["8h", "8i"])
    for k in range(4):
        b_ = R4.berkas(f"berkas45_{k}", (-0.85 + k * 0.5 + (0.3 if k > 1 else 0), 0.95 + 0.12 * (k % 2), MH), n=6 + 2 * k, rz=0.08 * (k - 1.5), gambar=f"dokumen{k % 3}.png")
        tampak_shot(b_, ["8h", "8i"])
    a8h, b8h, _ = RANGE["8h"]
    lihat(TR, a8h + 1, yaw=0.0, pitch=0.3, dur=4)
    pose(TR, a8h + int((b8h - a8h) * 0.5), dur=10, shR=(-1.15, 0.3, 0), elR=0.9)       # membalik kertas
    a8, b8, _ = RANGE["8i"]
    ST = T("Stimson", (1.0, 0.5, 0), math.pi + 0.6, kulit="#e8c4a8", baju="#22242a", celana="#1e2026", sepatu="#141010", rambut="#e8e6e0",
           gaya_rambut="side", kumis="#e0ded8")
    tampak_shot(ST["root"], ["8i"])
    pose(ST, a8, dur=1, overshoot=0, tahan=False, shR=(-1.2, 0.15, 0), elR=0.35, spine=(0.18, 0, 0))
    pose(ST, a8 + 40, dur=16, shR=(-0.25, 0, 0), elR=0.2, spine=(0.05, 0, 0))
    segel = empty("map45", (0.62, 0.8, 1.0))
    sampul = Z.kertas_gambar("map45_sampul", 0.23, 0.31, (0, 0, 0.004), "map_bersegel.png", rot=(-math.pi / 2, 0, 0), parent=segel)
    Z.kertas_gambar("map45_isi", 0.21, 0.29, (0, 0, 0.001), "dokumen2.png", rot=(-math.pi / 2, 0, 0), parent=segel)
    engsel = empty("map45_engsel", (-0.115, 0, 0.005), segel)
    sampul.parent = engsel; sampul.location = (0.115, 0, 0)
    kunci(segel, "location", [(a8, (0.62, 0.8, 1.0)), (a8 + 34, (0.05, 0.92, MH + 0.03))])
    kunci(segel, "rotation_euler", [(a8, (0.35, 0, 0.5)), (a8 + 34, (0, 0, 0.05))])
    buka = a8 + int((b8 - a8) * 0.55)
    kunci(engsel, "rotation_euler", [(buka, (0, 0, 0)), (buka + 14, (0, -2.6, 0))])
    tampak_shot(segel, ["8i"])
    lihat(TR, a8 + 1, yaw=-0.35, pitch=-0.15, dur=4)
    lihat(TR, a8 + 36, yaw=0.0, pitch=0.35, dur=10)
    pose(TR, buka - 8, dur=10, shR=(-1.2, 0.0, 0), elR=0.7, shL=(-1.2, 0.0, 0), elL=0.7)
    pose(TR, buka + 30, dur=20, spine=(0.12, 0, 0), shR=(-0.9, 0.1, 0), elR=1.2, shL=(-0.9, -0.1, 0), elL=1.2)   # bersandar, terdiam
    # kamera
    cam("7h", (1.5, -1.5, 1.85), (0.0, 1.95, 1.15), 35, keys_loc=[(1.0, (1.4, -1.1, 1.8))], dof=(fokus, 4.0), goyang=0.002)
    cam("8g", (-0.4, -3.4, 1.6), (0.2, 2.2, 1.2), 28, keys_loc=[(1.0, (-0.3, -2.8, 1.58))], goyang=0.002)
    cam("8h", (0.15, -1.25, 1.3), (0, 1.6, 1.0), 35, dof=(fokus, 4.0), goyang=0.002)
    fk8 = empty("fokus_truman", (0, 1.7, 1.05))
    cam("8i", (0.9, -1.2, 1.9), (0.0, 1.8, 0.95), 45, keys_loc=[(1.0, (0.8, -0.95, 1.85))], dof=(fk8, 3.2), goyang=0.002)
