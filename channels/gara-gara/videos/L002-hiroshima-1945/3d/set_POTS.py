"""Set POTS — Istana Cecilienhof, Potsdam, Juli 1945.
Ruang konferensi (pusat 0,0): 10i pembuka lebar dari sudut: meja bundar besar bertaplak, kursi, tiga bendera, jendela taman; LD lampu gantung
10l Truman membaca telegram, melipat, menyimpannya ke saku, kembali duduk · 12a meja tulis: deklarasi, tiga pena, tiga bendera kecil
12b close teks deklarasi, 'prompt and utter destruction' disorot · 12c kaca pembesar menyusur dokumen.
Lorong (pusat LX,0; memanjang di Y): 10j ajudan berjalan cepat membawa telegram, menyerahkannya ke Stimson · 10k close telegram.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
from set_PETA import tangan

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.4, hangat=0.06, hidup=0.26)
LX = 40.0
TZ = 0.76           # tinggi meja bundar
WX, WY, WZ = 3.2, 2.4, 0.785   # meja tulis 12a–12c


def kursi_konferensi(nama, loc, rz):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kayu = mat_textured("kayu_kursi_pots", "#4a2a1a", "#2e1a10", "wood", 3, rough=0.4); jok = mat("jok_merah_pots", "#7a2228", rough=0.8)
    G(box(nama + "_dudukan", (0.5, 0.5, 0.08), (0, 0, 0.46), jok, parent=root, bevel=0.03), 0.002)
    G(box(nama + "_sandaran", (0.48, 0.06, 0.62), (0, 0.24, 0.84), jok, parent=root, bevel=0.03), 0.002)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"{nama}_kaki{sx}{sy}", 0.022, 0.44, (sx * 0.21, sy * 0.21, 0.22), kayu, parent=root, seg=8)
    return root


def bangun():
    rr = random.Random(45)
    Langit("#d8e0e8", "#c0ccd8", "#a8b8c8", 0.4)
    # ================================================================ ruang konferensi
    R4.ruang("pots", 11.0, 9.0, 4.6, dinding="#e2dccc", panel="#4a2e1c")
    for k, x in enumerate((-3.0, 0.0, 3.0)):
        R4.jendela(f"jendela_pots{k}", (x, 4.4, 2.3), 1.6, 2.8, cahaya=700, tirai="#6a5a3a")
    R4.lampu_gantung("lampu_pots", (0, 0, 3.6), energi=140, lengan=8, r=0.7)
    # dinding depan (terlihat di 10l dari seberang meja): plester + panel + pintu ganda + lukisan
    pl = bpy.data.objects["pots_dinding_blk"].active_material; kayu = bpy.data.objects["pots_wainscot_blk"].active_material
    box("pots_dinding_depan", (11.0, 0.2, 4.6), (0, -4.6, 2.3), pl, bevel=0)
    G(box("pots_wainscot_depan", (11.0, 0.06, 1.0), (0, -4.48, 0.5), kayu, bevel=0.005), 0.003)
    G(box("pots_pintu", (1.8, 0.1, 2.8), (0, -4.47, 1.4), mat_textured("pintu_pots", "#4a2e1c", "#2e1a10", "wood", 3, rough=0.4), bevel=0.02), 0.003)
    box("pots_pintu_celah", (0.02, 0.11, 2.7), (0, -4.46, 1.4), mat("celah_gelap", "#140c08"), bevel=0)
    for k, x in enumerate((-2.8, 2.8)):
        R4.lukisan(f"lukisan_depan{k}", (x, -4.45, 2.4), w=1.3, h=0.95, rz=math.pi)
    R4.lukisan("lukisan_pots", (-5.38, 0.5, 2.4), w=1.6, h=1.1, rz=-math.pi / 2)
    R4.karpet("karpet_pots", (0, 0), 7.0, 6.0, warna="#5a2a22", tepi="#c9a24a")
    isi = lampu("isi_pots", "AREA", 300, "#fff4e4", (0, -2.5, 4.4), ukuran=4.0); arahkan(isi, (0, 0.5, 0))
    # meja bundar bertaplak merah tua + kursi
    G(cyl("meja_bundar", 1.9, 0.06, (0, 0, TZ - 0.03), mat_textured("taplak_pots", "#7a2a2a", "#5a1c1c", "cloth", 6, rough=0.85), seg=64), 0.004)
    G(cyl("meja_bundar_rok", 1.92, 0.5, (0, 0, TZ - 0.29), mat_textured("taplak_pots", "#7a2a2a", "#5a1c1c", "cloth", 6, rough=0.85), r2=1.98, seg=64), 0.004)
    for k in range(14):
        a = k / 14 * 2 * math.pi
        kursi_konferensi(f"kursi_pots{k}", (2.35 * math.cos(a), 2.35 * math.sin(a), 0), a - math.pi / 2)
    # tiga bendera di tengah meja
    for k, g in enumerate(("bendera_as.png", "bendera_uk.png", "bendera_su.png")):
        a = k / 3 * 2 * math.pi + 0.5
        R4.bendera_tiang(f"bendera_meja{k}", (0.25 * math.cos(a), 0.25 * math.sin(a), TZ), gambar=g, rz=a).scale = (0.23,) * 3
    for k in range(9):                                          # map, gelas, asbak di tiap kursi
        a = k / 9 * 2 * math.pi + 0.2
        Z.kertas_gambar(f"map_pots{k}", 0.21, 0.28, (1.5 * math.cos(a), 1.5 * math.sin(a), TZ + 0.003), "dokumen1.png", rot=(-math.pi / 2, 0, a + math.pi / 2))
        G(cyl(f"gelas_pots{k}", 0.035, 0.11, (1.3 * math.cos(a + 0.2), 1.3 * math.sin(a + 0.2), TZ + 0.055), mat("kaca_gelas", "#dde8ea", rough=0.03), seg=16), 0.001)
    for k, g in enumerate(("bendera_as.png", "bendera_uk.png", "bendera_su.png")):
        R4.bendera_tiang(f"bendera_besar{k}", (-2.0 + k * 2.0, 3.9, 0), gambar=g, tinggi=2.6, w=1.1)
    # delegasi duduk (latar)
    for k, a in enumerate((1.9, 2.3, 2.7, 0.6, 1.0)):
        P = T(f"Delegasi{k}", (2.35 * math.cos(a), 2.35 * math.sin(a), 0.3), a + math.pi / 2 + math.pi, kulit="#e0b898",
              baju=rr.choice(("#2e3038", "#3a3a40", "#5a5a4a", "#6a6a4a")), celana="#2a2a30", rambut=rr.choice(("#3a2a1e", "#8a8680", "#1a1410")))
        pose(P, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
             spine=(0.2, 0, 0), shR=(-0.9, 0.15, 0), elR=1.3, shL=(-0.9, -0.15, 0), elL=1.3)
        tampak_shot(P["root"], ["10i", "10l"])
    # 10l: Truman berdiri membaca telegram, melipat, menyimpannya ke saku, lalu duduk
    a10l, b10l, _ = RANGE["10l"]
    ta = -math.pi / 2                                          # kursi di sisi −Y meja (sudut −90°)
    TX, TY = 2.35 * math.cos(ta), 2.35 * math.sin(ta) - 0.05
    TR = R4.truman("TrumanP", (TX, TY - 0.45, 0), math.pi)
    tl = Z.kertas_gambar("telegram_truman", 0.26, 0.17, (0, 0, 0), "telegram.png", rot=(math.pi / 2 - 0.45, 0, math.pi))
    pose(TR, a10l, dur=1, overshoot=0, tahan=False, shR=(-1.25, 0.25, 0), elR=1.1, shL=(-1.25, -0.25, 0), elL=1.1, spine=(0.12, 0, 0))
    lihat(TR, a10l + 1, yaw=0.0, pitch=-0.4, dur=4)
    scn.frame_set(a10l); bpy.context.view_layer.update(); pegang(TR, "R", tl, dz=0.12, dy=0.04)
    f_lipat = a10l + 25; f_saku = a10l + 45; f_duduk = a10l + 62
    kunci(tl, "scale", [(f_lipat, (1, 1, 1)), (f_lipat + 8, (0.5, 1, 1)), (f_lipat + 14, (0.5, 0.5, 1))])
    pose(TR, f_saku - 12, dur=12, shR=(-0.6, 0.6, 0), elR=1.9, shL=(-0.1, 0, 0), elL=0.2)
    tampak(tl, 1, False); tampak(tl, a10l, True); tampak(tl, f_saku, False)
    lihat(TR, f_saku, yaw=0.0, pitch=0.0, dur=10)
    pose(TR, f_duduk, dur=12, overshoot=0, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3,
         shR=(-0.9, 0.15, 0), elR=1.3, shL=(-0.9, -0.15, 0), elL=1.3, spine=(0.2, 0, 0))
    kunci(TR["root"], "location", [(f_duduk, (TX, TY - 0.45, 0)), (f_duduk + 12, (TX, TY + 0.05, 0.3))])
    tampak_shot(TR["root"], ["10l"])
    # ================================================================ meja tulis 12a–12c (sudut kanan belakang)
    R4.meja_besar("meja_tulis_pots", (WX, WY, 0), w=1.6, d=0.85, kulit="#2a3a2a")
    R4.lampu_meja("lampu_pots_meja", (WX + 0.6, WY + 0.2, WZ), energi=14)
    dek = Z.kertas_gambar("deklarasi", 0.216, 0.28, (WX - 0.05, WY - 0.08, WZ + 0.004), "deklarasi.png", rot=(-math.pi / 2, 0, 0))
    dek_s = Z.kertas_gambar("deklarasi_s", 0.216, 0.28, (WX - 0.05, WY - 0.08, WZ + 0.0045), "deklarasi_stabilo.png", rot=(-math.pi / 2, 0, 0))
    a12b, b12b, _ = RANGE["12b"]
    f_sorot = a12b + int((b12b - a12b) * 0.45)
    tampak(dek_s, 1, False); tampak(dek_s, f_sorot, True)
    for k, (x, c) in enumerate(((0.12, "#141414"), (0.16, "#2a2a6a"), (0.2, "#4a2a1a"))):
        G(cyl(f"pena_pots{k}", 0.006, 0.14, (WX + x, WY - 0.12 + k * 0.02, WZ + 0.007), mat(f"pena_{c}", c, metal=0.3, rough=0.25), rot=(math.pi / 2, 0, 0.15 * k), seg=10), 0.0008)
    for k, g in enumerate(("bendera_as.png", "bendera_uk.png", "bendera_roc.png")):
        R4.bendera_tiang(f"bendera_kecil{k}", (WX - 0.55 + k * 0.12, WY + 0.25, WZ), gambar=g, rz=-0.2).scale = (0.13,) * 3
    G(cyl("tinta_pots", 0.035, 0.05, (WX + 0.35, WY + 0.15, WZ + 0.025), mat("kaca_tinta", "#1a2030", rough=0.05), seg=16), 0.001)
    # kaca pembesar (12c)
    kp = empty("kaca_pembesar", (WX - 0.1, WY - 0.05, WZ + 0.06))
    G(torus("kp_bingkai", 0.045, 0.006, (0, 0, 0), mat("kuningan", "#b08a44", metal=0.85, rough=0.3), parent=kp), 0.0008)
    cyl("kp_kaca", 0.044, 0.004, (0, 0, 0), mat("kp_lensa", "#ffffff", rough=0.0), parent=kp, seg=32)
    bpy.data.materials["kp_lensa"].node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"].default_value = 1.0
    G(cyl("kp_gagang", 0.009, 0.11, (0.1, 0, 0), mat("kayu_gagang", "#3a2414", rough=0.4), rot=(0, math.pi / 2, 0), parent=kp, seg=12), 0.0008)
    a12c, b12c, _ = RANGE["12c"]
    w, h = 0.216, 0.28
    p0 = (WX - 0.05 - w * 0.25, WY - 0.08 + h * 0.15, WZ + 0.05); p1 = (WX - 0.05 + w * 0.25, WY - 0.08 - h * 0.05, WZ + 0.05)
    p2 = (WX - 0.05 - w * 0.1, WY - 0.08 - h * 0.3, WZ + 0.05)
    kunci(kp, "location", [(a12c, p0), (a12c + int((b12c - a12c) * 0.5), p1), (b12c, p2)])
    tampak_shot(kp, ["12c"])
    # ================================================================ lorong istana (10j, 10k)
    R4.ruang("lorong", 3.2, 16.0, 3.8, dinding="#e2dccc", panel="#4a2e1c", pusat=(LX, 0))
    for k in range(5):
        R4.jendela(f"jendela_lorong{k}", (LX - 1.5, -5.0 + k * 3.2, 2.0), 1.1, 2.2, rz=math.pi / 2, cahaya=380, tirai="#6a5a3a")
        R4.lukisan(f"lukisan_lorong{k}", (LX + 1.48, -5.0 + k * 3.2, 2.1), w=0.9, h=0.7, rz=math.pi / 2)
    R4.karpet("karpet_lorong", (LX, 0), 1.6, 15.0, warna="#5a2a22", tepi="#c9a24a")
    for k in range(3):
        R4.lampu_gantung(f"lampu_lorong{k}", (LX, -4.0 + k * 4.5, 3.1), energi=50, lengan=4, r=0.3)
    a10j, b10j, _ = RANGE["10j"]
    STM = R4.stimson("StimsonP", (LX + 0.1, 6.0, 0), 0.0)
    AJ = T("Ajudan", (LX - 0.1, -6.5, 0), math.pi, kulit="#e0b898", baju="#6a6a4a", celana="#5a5a40", sepatu="#2a1c12", rambut="#3a2a1e")
    tg = Z.kertas_gambar("telegram_ajudan", 0.2, 0.13, (0, 0, 0), "telegram.png", rot=(math.pi / 2, 0, math.pi))
    pose(AJ, a10j - 20, dur=1, overshoot=0, tahan=False, shR=(-0.6, 0.1, 0), elR=1.2)
    scn.frame_set(a10j - 19); bpy.context.view_layer.update(); pegang(AJ, "R", tg, dz=0.03)
    selesai = PK.rute(AJ, a10j - 10, [(LX - 0.1, -6.5, 0), (LX - 0.05, 4.9, 0)], kec=2.6, lengan=False)
    pose(AJ, min(selesai, b10j - 20), dur=10, shR=(-1.4, 0.1, 0), elR=0.2)
    pose(STM, min(selesai, b10j - 20) + 4, dur=10, shR=(-1.3, -0.1, 0), elR=0.3)
    lihat(STM, a10j, yaw=0.0, pitch=0.0, dur=4)
    # telegram di tangan Stimson untuk close 10k: bidang tegak di depan dada (kamera dekat)
    a10k, b10k, _ = RANGE["10k"]
    tg2 = Z.kertas_gambar("telegram_close", 0.2, 0.13, (LX + 0.05, 5.55, 1.25), "telegram.png", rot=(-0.35, 0, 0))
    for sx in (-1, 1):
        th = tangan(f"tangan_tg{sx}", (LX + 0.05 + sx * 0.35, 5.75, 0.85), (LX + 0.05 + sx * 0.095, 5.56, 1.2), warna_jas="#22242a", tunjuk=False)
        tampak_shot(th, ["10k"])
    tampak_shot(tg2, ["10k"])
    tampak_shot(STM["root"], ["10j"])
    tampak_shot(AJ["root"], ["10j"])
    # ================================================================ kamera
    cam("10i", (4.6, -3.8, 3.0), (-0.3, 0.8, 0.8), 28, keys_loc=[(1.0, (3.4, -4.1, 2.95))], goyang=0.002)
    cam("10j", (LX + 0.3, -9.0, 1.6), (LX, -4.0, 1.2), 35, keys_loc=[(0.85, (LX + 0.3, 1.8, 1.6)), (1.0, (LX + 0.35, 2.3, 1.6))],
        keys_tgt=[(0.85, (LX, 6.0, 1.3)), (1.0, (LX + 0.05, 6.0, 1.3))], goyang=0.003)
    cam("10k", (LX - 0.02, 5.1, 1.36), (LX + 0.05, 5.55, 1.25), 60, keys_loc=[(1.0, (LX + 0.08, 5.1, 1.34))], goyang=0.0012)
    fk = empty("fokus_truman_p", (TX, TY - 0.2, 1.45))
    cam("10l", (TX + 0.3, 1.0, 1.75), (TX, TY - 0.45, 1.25), 40, dof=(fk, 4.0), goyang=0.0015)
    cam("12a", (WX + 0.2, WY - 0.95, WZ + 0.65), (WX - 0.12, WY + 0.02, WZ + 0.05), 35, keys_loc=[(1.0, (WX + 0.16, WY - 0.8, WZ + 0.57))], goyang=0.0015)
    yb = WY - 0.08 + h / 2 - 0.73 * h                           # baris "prompt and utter destruction" (v ≈ 0.73)
    cam("12b", (WX - 0.08, yb - 0.11, WZ + 0.13), (WX - 0.08, yb, WZ), 60, keys_loc=[(1.0, (WX - 0.02, yb - 0.11, WZ + 0.13))], goyang=0.001)
    cam("12c", (WX - 0.05, WY - 0.3, WZ + 0.3), (WX - 0.05, WY - 0.08, WZ), 55, keys_loc=[(1.0, (WX - 0.02, WY - 0.3, WZ + 0.28))], goyang=0.0012)
