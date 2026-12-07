"""Set KOMITE — Washington 1945.
Ruang rapat (pusat 0,0): 9a pembuka lebar dari sudut (peta Jepang di meja, perwira & ilmuwan, asap rokok, jendela; LD lampu gantung)
9b papan tulis: tiga syarat muncul satu per satu · 9c tangan melingkari Hiroshima dengan pensil merah · 9d close peta lima lingkaran, geser
9e tangan tua (Stimson) mencoret Kyoto · 9f Stimson menatap foto kuil Kyoto lalu meletakkannya terbalik · 9g Nagasaki ditambahkan.
Ruang sandi & kantor (pusat SX,0): 12f operator radio berheadset mengetik · 12g perintah distempel & ditandatangani · 12h 'visual bombing' distabilo.
Peta: utara = +Y, varian gambar berganti per frame (satu bidang per varian).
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
from set_LAB39 import mesin_ketik

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.42, hangat=0.08, hidup=0.24)
MH = 0.78
MX, MY = 0.0, 0.3                      # pusat peta di meja
PJ = (128.3, 142.3, 30.6, 41.9, 2400, 2402)   # sama dengan tekstur.PJ (+ tinggi gambar)
SW = 1.4; SH = SW * PJ[5] / PJ[4]
SX = 40.0                              # pusat ruang sandi/kantor


def kota(lon, lat, dz=0.0):
    lon0, lon1, lat0, lat1, W, H = PJ
    u = (lon - lon0) / (lon1 - lon0); v = (lat1 - lat) / (lat1 - lat0)
    return Vector((MX + (u - 0.5) * SW, MY + (0.5 - v) * SH, MH + 0.004 + dz))


def ganti(objs, jadwal):
    """objs = {kunci: obj}; jadwal = [(frame, kunci), ...] → hanya satu terlihat sejak frame itu."""
    for o in objs.values():
        tampak(o, 1, False)
    for f, k in jadwal:
        for kk, o in objs.items():
            tampak(o, f, kk == k)


def stimson(nama, loc, rz):
    P = T(nama, loc, rz, kulit="#e8c4a8", baju="#22242a", celana="#1e2026", sepatu="#141010", rambut="#e8e6e0", gaya_rambut="side", kumis="#e0ded8")
    box(nama + "_kemeja", (0.2, 0.02, 0.12), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=P["spine"], bevel=0.01)
    box(nama + "_dasi", (0.07, 0.02, 0.3), (0, -0.25, 0.32), mat("dasi_abu", "#3a3a44"), parent=P["spine"], bevel=0.01)
    return P


def duduk(P, f=1, **k):
    pose(P, f, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3, **k)


def pensil_di(nama, root, warna="#c0392b"):
    """Pensil di genggaman tangan(): ujung tepat di titik root (ujung jari), batang condong ke arah lengan & ke atas."""
    rod(nama + "_b", (0.004, 0, -0.004), (-0.1, 0, 0.07), 0.0045, mat("pensil_" + warna, warna, rough=0.5), parent=root)
    cyl(nama + "_u", 0.002, 0.012, (0.006, 0, -0.006), mat("grafit", "#2a2a2a"), parent=root, seg=6)


def meja_rapat(nama, loc, w, d):
    kayu = mat_textured("kayu_rapat", "#4a2e1c", "#2e1c10", "wood", 2.5, rough=0.35)
    G(box(nama + "_atas", (w, d, 0.06), (loc[0], loc[1], MH - 0.03), kayu, bevel=0.02), 0.004)
    for sx in (-1, 1):
        for sy in (-1, 1):
            G(cyl(f"{nama}_kaki{sx}{sy}", 0.05, MH - 0.06, (loc[0] + sx * (w / 2 - 0.2), loc[1] + sy * (d / 2 - 0.2), (MH - 0.06) / 2), kayu, r2=0.035, seg=12), 0.003)
    box(nama + "_rok", (w - 0.3, d - 0.3, 0.12), (loc[0], loc[1], MH - 0.12), kayu, bevel=0.01)


def bangun():
    rr = random.Random(9)
    Langit("#cfd8e0", "#b8c4cc", "#9aa8b2", 0.4)
    # ================================================================ ruang rapat
    R4.ruang("komite", 9.0, 7.0, 3.4, dinding="#d2cab4", panel="#4a3a2a")
    R4.jendela("jendela_komite", (1.6, 3.4, 1.9), 1.4, 2.0, cahaya=520, tirai="#5a3a2a")
    R4.jendela("jendela_komite2", (-1.6, 3.4, 1.9), 1.4, 2.0, cahaya=420, tirai="#5a3a2a")
    R4.lampu_gantung("lampu_rapat", (0, 0.3, 2.75), energi=90)
    R4.jam_dinding("jam_komite", (4.37, 1.0, 2.2), rz=math.pi / 2)
    R4.lukisan("lukisan_komite", (4.38, -1.2, 1.9), rz=math.pi / 2)
    isi = lampu("isi_komite", "AREA", 240, "#fff2e0", (0, -1.2, 3.25), ukuran=3.0); arahkan(isi, (0, 0.4, 0))
    meja_rapat("meja", (MX, MY, 0), 3.6, 1.8)
    for k, x in enumerate((-1.2, 0.0, 1.2)):
        R4.kursi(f"kursi_b{k}", (x, MY + 1.25, 0), rz=0.0, kulit="#5a2a1e")
    for k, x in enumerate((-1.2, 1.2)):
        R4.kursi(f"kursi_d{k}", (x, MY - 1.25, 0), rz=math.pi, kulit="#5a2a1e")
    R4.kursi("kursi_ujung", (-2.25, MY, 0), rz=-math.pi / 2, kulit="#5a2a1e")
    # peta: satu bidang per varian
    V = {}
    for n in ("0", "1", "5", "coret", "nagasaki"):
        V[n] = Z.kertas_gambar(f"peta_{n}", SW, SH, (MX, MY, MH + 0.003), f"peta_komite_{n}.png", rot=(-math.pi / 2, 0, 0))
    a9c, b9c, _ = RANGE["9c"]; a9e, b9e, _ = RANGE["9e"]; a9g, b9g, _ = RANGE["9g"]
    f_lingkar = a9c + int((b9c - a9c) * 0.55); f_coret = a9e + int((b9e - a9e) * 0.55); f_naga = a9g + int((b9g - a9g) * 0.6)
    ganti(V, [(1, "0"), (f_lingkar, "1"), (RANGE["9d"][0], "5"), (f_coret, "coret"), (f_naga, "nagasaki")])
    # benda di meja: asbak + asap rokok, berkas, gelas air, pensil, kacamata
    for k, (x, y) in enumerate(((-1.25, MY + 0.55), (1.3, MY - 0.55), (0.6, MY + 0.6))):
        sphere(f"asbak{k}", 0.07, (x, y, MH + 0.01), mat("kaca_asbak", "#8a9a9a", rough=0.1), scale=(1, 1, 0.3), seg=16)
        cyl(f"rokok{k}", 0.004, 0.07, (x + 0.03, y, MH + 0.03), mat("kertas_rokok", "#efeae0"), rot=(0, math.pi / 2 - 0.2, 0.4), seg=8)
        PK.asap_terus(f"asap_rokok{k}", (x + 0.06, y + 0.01, MH + 0.05), F0, F1, tiap=22, skala=0.028, naik=26, lebar=0.4,
                      warna=("#d8d6d2", "#e4e2de", "#cfcdca"), pijar=False, garis_asap=False, lembut=True, seed=k)
    for k in range(4):
        R4.berkas(f"berkas_k{k}", ((-1.5, 1.05, 1.5, -1.05)[k], (MY - 0.55, MY - 0.6, MY + 0.55, MY + 0.62)[k], MH), n=3 + k, rz=rr.uniform(-0.2, 0.2), tali=k % 2 == 0)
    for k, (x, y) in enumerate(((-0.5, MY + 0.7), (1.55, MY + 0.5))):
        G(cyl(f"gelas{k}", 0.035, 0.11, (x, y, MH + 0.055), mat("kaca_gelas", "#dde8ea", rough=0.03), seg=16), 0.001)
    # papan tulis berdiri di depan dinding kiri: varian 0..3
    G(box("papan_bingkai", (0.06, 2.6, 1.35), (-4.3, 0.2, 1.7), mat("kayu_baki", "#5a3a22"), bevel=0.01), 0.002)
    PT = {}
    for n in range(4):
        PT[n] = bidang(f"papan_syarat{n}", 2.5, 1.25, (-4.265, 0.2, 1.7), mat_gambar(f"papan_syarat_{n}.png", tekstur(f"papan_syarat_{n}.png"), rough=0.9), rot=(0, 0, math.pi / 2))
    a9b, b9b, _ = RANGE["9b"]
    ganti(PT, [(1, 0)] + [(a9b + int((b9b - a9b) * u), n + 1) for n, u in enumerate((0.12, 0.42, 0.72))])
    G(box("baki_kapur_k", (0.08, 2.5, 0.04), (-4.25, 0.2, 1.0), mat("kayu_baki", "#5a3a22"), bevel=0.005), 0.001)
    # peserta rapat (perwira & ilmuwan), duduk
    orang = []
    spec = [("Perwira1", (-1.2, MY + 1.3), 0.0, "us"), ("Ilmuwan_k1", (0.0, MY + 1.3), 0.0, None), ("Perwira2", (1.2, MY + 1.3), 0.0, "us"),
            ("Ilmuwan_k2", (-2.2, MY), -math.pi / 2, None), ("Perwira3", (1.2, MY - 1.3), math.pi, "us")]
    for nm, (x, y), rz, ng in spec:
        if ng:
            P = T(nm, (x, y, 0.3), rz, kulit="#e0b898", baju="#6a6a4a", celana="#5a5a40", sepatu="#2a1c12", rambut=rr.choice(("#3a2a1e", "#6a5a4a", "#2a2420")))
            box(nm + "_dasi", (0.07, 0.02, 0.28), (0, -0.25, 0.32), mat("dasi_zaitun", "#3a3a2a"), parent=P["spine"], bevel=0.01)
        else:
            P = T(nm, (x, y, 0.3), rz, kulit="#e8c0a0", baju=rr.choice(("#5a5a62", "#7a6a52")), celana="#3a3a40", rambut=rr.choice(("#3a2a1e", "#8a7a6a")))
        duduk(P, spine=(0.25, 0, 0), shR=(-0.9, 0.15, 0), elR=1.3, shL=(-0.9, -0.15, 0), elL=1.3)
        orang.append(P)
    lihat(orang[1], RANGE["9a"][0] + 20, yaw=-0.3, pitch=0.2, dur=14)
    lihat(orang[0], RANGE["9a"][0] + 50, yaw=0.4, pitch=0.0, dur=12)
    # Stimson duduk di sisi depan kiri (9f)
    STM = stimson("StimsonK", (-1.2, MY - 1.3, 0.3), math.pi)
    a9f, b9f, _ = RANGE["9f"]
    duduk(STM, spine=(0.2, 0, 0), shR=(-1.35, 0.1, 0), elR=1.25, shL=(-0.9, -0.15, 0), elL=1.3)
    foto_h = Z.kertas_gambar("foto_kuil_tangan", 0.18, 0.14, (0, 0, 0), "foto_kuil.png", rot=(math.pi / 2 - 0.5, 0, math.pi))
    scn.frame_set(a9f); bpy.context.view_layer.update(); pegang(STM, "R", foto_h, dz=0.06, dy=0.03)
    taruh = a9f + int((b9f - a9f) * 0.62)
    lihat(STM, a9f + 1, yaw=0.0, pitch=-0.35, dur=4)
    pose(STM, taruh - 14, dur=14, shR=(-0.85, 0.1, 0), elR=0.5)
    lihat(STM, taruh + 4, yaw=0.0, pitch=0.05, dur=14)
    foto_meja = box("foto_kuil_terbalik", (0.18, 0.14, 0.003), (-1.0, MY - 0.68, MH + 0.004), mat("punggung_foto", "#e8e2d2", rough=0.9), rot=(0, 0, 0.25), bevel=0.0005)
    tampak(foto_h, 1, False); tampak(foto_h, a9f, True); tampak(foto_h, taruh, False)
    tampak(foto_meja, 1, False); tampak(foto_meja, taruh, True)
    # 9c: tangan berjas + pensil merah melingkari Hiroshima
    hi = kota(132.46, 34.39)
    TH = tangan("tangan_lingkar", tuple(hi + Vector((0.55, -0.55, 0.45))), tuple(hi), warna_jas="#5a5a62", tunjuk=False)
    pensil_di("pensil_lingkar", TH)
    keys = [(a9c, tuple(hi + Vector((0.18, -0.12, 0.06))))]
    n = 18
    for i in range(n + 1):
        a = -0.6 + i / n * 2 * math.pi * 1.05
        keys.append((a9c + 8 + int(i / n * (f_lingkar - a9c - 8)), tuple(hi + Vector((0.035 * math.cos(a), 0.03 * math.sin(a), 0.0)))))
    keys.append((b9c, tuple(hi + Vector((0.12, -0.08, 0.05)))))
    kunci(TH, "location", keys)
    tampak_shot(TH, ["9c"])
    # 9e: tangan tua mencoret Kyoto
    ky = kota(135.77, 35.01)
    TS = tangan("tangan_coret", tuple(ky + Vector((0.4, -0.6, 0.45))), tuple(ky), warna_jas="#22242a", tunjuk=False)
    pensil_di("pensil_coret", TS, warna="#2a2a30")
    kunci(TS, "location", [(a9e, tuple(ky + Vector((-0.04, -0.03, 0.03)))), (a9e + 6, tuple(ky + Vector((-0.04, -0.017, 0.0)))),
                           (f_coret, tuple(ky + Vector((0.065, 0.012, 0.0)))), (b9e, tuple(ky + Vector((0.09, 0.0, 0.04))))])
    tampak_shot(TS, ["9e"])
    # 9g: tangan menulis Nagasaki
    ng = kota(129.87, 32.75)
    TN = tangan("tangan_naga", tuple(ng + Vector((0.5, -0.55, 0.45))), tuple(ng), warna_jas="#5a5a62", tunjuk=False)
    pensil_di("pensil_naga", TN)
    kk = [(a9g, tuple(ng + Vector((0.0, -0.02, 0.03))))]
    for i in range(10):
        kk.append((a9g + 5 + int(i / 9 * (f_naga - a9g - 5)), tuple(ng + Vector((0.008 + i * 0.006, -0.025 + 0.006 * (i % 2), 0.0)))))
    kk.append((b9g, tuple(ng + Vector((0.08, -0.05, 0.05)))))
    kunci(TN, "location", kk)
    tampak_shot(TN, ["9g"])
    # ================================================================ ruang sandi & kantor (12f–12h)
    R4.ruang("sandi", 6.0, 5.0, 3.0, dinding="#c8c4b0", panel="#4a4a3a", lantai="#5a5650", pusat=(SX, 0))
    meja_rapat("meja_sandi", (SX - 1.0, 1.2, 0), 1.8, 0.8)
    MK = mesin_ketik("mk_sandi", (SX - 1.0, 1.05, MH), rz=0.0)
    radio = empty("radio", (SX - 1.0, 1.45, MH))
    G(box("radio_badan", (0.9, 0.35, 0.45), (0, 0, 0.225), mat("radio_abu", "#5a5e5a", metal=0.3, rough=0.5), parent=radio, bevel=0.02), 0.002)
    for k in range(5):
        G(cyl(f"radio_knop{k}", 0.03, 0.03, (-0.3 + k * 0.15, -0.18, 0.12), mat("knop_hitam", "#1a1a1a", rough=0.3), rot=(math.pi / 2, 0, 0), parent=radio, seg=16), 0.001)
    for k in range(2):
        cyl(f"radio_meter{k}", 0.06, 0.01, (-0.2 + k * 0.4, -0.176, 0.32), mat("meter_kaca", "#000000", emit="#e8d8a0", strength=1.4), rot=(math.pi / 2, 0, 0), parent=radio, seg=20)
    R4.lampu_meja("lampu_sandi", (SX - 1.7, 1.35, MH), energi=30)
    OP = T("Operator", (SX - 1.0, 0.45, 0.3), math.pi, kulit="#e0b898", baju="#7a7a5a", celana="#5a5a40", rambut="#2a2420")
    duduk(OP, spine=(0.3, 0, 0), shR=(-1.05, 0.1, 0), elR=1.2, shL=(-1.05, -0.1, 0), elL=1.2)
    h = OP["head"]; hm = mat("headset", "#1a1a1a", rough=0.4)
    torus("headset_band", 0.36, 0.015, (0, 0, 0.02), hm, rot=(0, math.pi / 2, 0), parent=h)
    for sx in (-1, 1):
        G(cyl(f"headset_cup{sx}", 0.09, 0.06, (sx * 0.36, 0, -0.02), hm, rot=(0, math.pi / 2, 0), parent=h, seg=16), 0.001)
    a12f, b12f, _ = RANGE["12f"]
    for k in range(0, b12f - a12f, 5):
        sx = 1 if (k // 5) % 2 else -1
        pose(OP, a12f + k, dur=3, overshoot=0, shR=(-1.05 - 0.06 * (sx > 0), 0.1, 0), elR=1.2 - 0.08 * (sx > 0), shL=(-1.05 - 0.06 * (sx < 0), -0.1, 0), elL=1.2 - 0.08 * (sx < 0))
    for k, t in enumerate(MK["tuts"][::2]):
        f = a12f + 3 + k * 4; z0 = t.location.z
        kunci(t, "location", [(f - 1, tuple(t.location)), (f, (t.location.x, t.location.y, z0 - 0.008)), (f + 2, (t.location.x, t.location.y, z0))])
    # meja kantor militer: perintah, stempel, pena
    meja_rapat("meja_perintah", (SX + 1.3, 1.0, 0), 1.6, 0.9)
    R4.lampu_meja("lampu_perintah", (SX + 1.9, 1.25, MH), energi=22)
    R4.bendera_tiang("bendera_kantor", (SX + 2.4, 2.1, 0), rz=-0.3)
    DX, DY = SX + 1.25, 0.9
    dok = Z.kertas_gambar("perintah", 0.216, 0.28, (DX, DY, MH + 0.004), "perintah.png", rot=(-math.pi / 2, 0, 0))
    a12g, b12g, _ = RANGE["12g"]; a12h, b12h, _ = RANGE["12h"]
    cap_m = mat_gambar("cap_rahasia", tekstur("cap_rahasia.png"), rough=0.6, alpha=True)
    cap = bidang("cap_perintah", 0.1, 0.036, (DX - 0.05, DY - 0.085, MH + 0.0055), cap_m, rot=(-math.pi / 2, 0, -0.05))
    f_cap = a12g + 22
    tampak(cap, 1, False); tampak(cap, f_cap, True)
    st = empty("stempel_k", (DX - 0.05, DY - 0.085, MH + 0.25))
    for nm, sz, z in (("gagang", (0.03, 0.12), 0.12), ):
        G(cyl(f"stempel_k_{nm}", sz[0], sz[1], (0, 0, z), mat("kayu_stempel", "#5a3a22", rough=0.4), parent=st, seg=16), 0.0015)
    G(box("stempel_k_dasar", (0.11, 0.045, 0.04), (0, 0, 0.04), mat("kayu_stempel", "#5a3a22", rough=0.4), parent=st, bevel=0.005), 0.0015)
    kunci(st, "location", [(a12g, (DX - 0.05, DY - 0.085, MH + 0.22)), (f_cap - 4, (DX - 0.05, DY - 0.085, MH + 0.14)), (f_cap, (DX - 0.05, DY - 0.085, MH + 0.006)),
                           (f_cap + 8, (DX - 0.05, DY - 0.085, MH + 0.12)), (f_cap + 20, (DX + 0.3, DY + 0.25, MH + 0.25))])
    tampak_shot(st, ["12g"])
    TT = tangan("tangan_tt", (DX + 0.6, DY - 0.6, MH + 0.45), (DX + 0.05, DY - 0.1, MH + 0.006), warna_jas="#6a6a4a", tunjuk=False)
    rod("pena_tt", (0.004, 0, -0.004), (-0.11, 0, 0.07), 0.006, mat("pena_hitam", "#141414", metal=0.3, rough=0.2), parent=TT)
    tt0 = f_cap + 26
    ktt = [(a12g, (DX + 0.25, DY - 0.25, MH + 0.12)), (tt0, (DX + 0.02, DY - 0.105, MH + 0.03))]
    for i in range(12):
        ktt.append((tt0 + 3 + i * 3, (DX + 0.02 + i * 0.007, DY - 0.105 + 0.008 * math.sin(i * 1.9), MH + 0.006)))
    ktt.append((b12g, (DX + 0.18, DY - 0.2, MH + 0.08)))
    kunci(TT, "location", ktt)
    tampak_shot(TT, ["12g"])
    tt = bidang("tanda_tangan", 0.09, 0.025, (DX + 0.06, DY - 0.105, MH + 0.0055), mat_gambar("ttd_m", tekstur("ttd.png"), rough=0.6, alpha=True), rot=(-math.pi / 2, 0, 0))
    tampak(tt, 1, False); tampak(tt, tt0 + 36, True)
    # 12h: stabilo menyapu 'visual bombing' (baris 12 perintah): u 0.29→0.53, v 0.438→0.465 dari atas
    w, hgt = 0.216, 0.28
    x0 = DX - w / 2 + 0.289 * w; x1 = DX - w / 2 + 0.533 * w; yc = DY + hgt / 2 - 0.452 * hgt
    eng = empty("stabilo_eng", (x0, yc, MH + 0.0058))
    bidang("stabilo_jejak", x1 - x0, 0.0085, ((x1 - x0) / 2, 0, 0), mat_gambar("stabilo_m", tekstur("stabilo.png"), rough=0.5, alpha=True), rot=(-math.pi / 2, 0, 0), parent=eng)
    f_s0, f_s1 = a12h + 15, a12h + 45
    kunci(eng, "scale", [(1, (0.001, 1, 1)), (f_s0, (0.001, 1, 1)), (f_s1, (1, 1, 1))])
    spidol = empty("spidol", (x0, yc, MH + 0.006))
    G(cyl("spidol_b", 0.009, 0.12, (0.0, 0.0, 0.07), mat("spidol_kuning", "#e8c830", rough=0.4), rot=(0.35, 0, 0), parent=spidol, seg=14), 0.001)
    cyl("spidol_u", 0.006, 0.012, (0, 0, 0.006), mat("ujung_spidol", "#f0d840"), parent=spidol, seg=10)
    kunci(spidol, "location", [(a12h, (x0 - 0.03, yc - 0.03, MH + 0.04)), (f_s0, (x0, yc, MH + 0.006)), (f_s1, (x1, yc, MH + 0.006)), (b12h, (x1 + 0.05, yc - 0.04, MH + 0.05))])
    tampak_shot(spidol, ["12h"])
    isi2 = lampu("isi_sandi", "AREA", 140, "#fff0d8", (SX, -1.2, 2.9), ukuran=2.5); arahkan(isi2, (SX, 1.0, 0.8))
    # ================================================================ kamera
    cam("9a", (3.6, -2.6, 2.5), (-0.2, 0.6, 0.9), 28, keys_loc=[(1.0, (3.1, -2.1, 2.4))], goyang=0.002)
    cam("9b", (-2.5, -1.75, 1.75), (-4.3, -0.3, 1.7), 40, goyang=0.0015)
    fc = empty("fokus_lingkar", tuple(hi))
    cam("9c", (hi.x + 0.05, hi.y - 0.32, MH + 0.42), tuple(hi), 50, keys_loc=[(1.0, (hi.x + 0.02, hi.y - 0.28, MH + 0.38))], dof=(fc, 4.0), goyang=0.0015)
    c5 = [kota(*ll) for ll in ((132.46, 34.39), (135.77, 35.01), (139.64, 35.44), (130.88, 33.88), (139.04, 37.92))]
    cam("9d", (c5[3].x + 0.05, c5[3].y - 0.3, MH + 0.55), tuple(c5[3]), 60, keys_tgt=[(0.3, tuple(c5[0])), (0.55, tuple(c5[1])), (0.8, tuple(c5[2])), (1.0, tuple(c5[4]))],
        keys_loc=[(0.3, (c5[0].x + 0.05, c5[0].y - 0.3, MH + 0.55)), (0.55, (c5[1].x + 0.05, c5[1].y - 0.3, MH + 0.55)), (0.8, (c5[2].x + 0.05, c5[2].y - 0.3, MH + 0.55)),
                  (1.0, (c5[4].x + 0.05, c5[4].y - 0.3, MH + 0.55))], goyang=0.0012)
    cam("9e", (ky.x + 0.03, ky.y - 0.22, MH + 0.34), tuple(ky), 60, goyang=0.0012)
    fs = empty("fokus_stimson", (-1.2, MY - 1.3, 1.25))
    cam("9f", (-0.6, MY + 2.2, 1.75), (-1.2, MY - 1.25, 1.15), 45, keys_loc=[(1.0, (-0.65, MY + 1.95, 1.7))], dof=(fs, 3.5), goyang=0.0015)
    cam("9g", (ng.x + 0.06, ng.y - 0.28, MH + 0.36), tuple(ng + Vector((0.03, -0.02, 0))), 55, goyang=0.0012)
    cam("12f", (SX + 1.6, -0.3, 1.5), (SX - 1.0, 0.75, 1.1), 40, goyang=0.0015)
    cam("12g", (DX + 0.02, DY - 0.38, MH + 0.45), (DX + 0.02, DY, MH), 50, keys_loc=[(1.0, (DX + 0.02, DY - 0.3, MH + 0.38))], goyang=0.0012)
    cam("12h", ((x0 + x1) / 2 - 0.02, yc - 0.1, MH + 0.13), ((x0 + x1) / 2, yc, MH), 60, keys_loc=[(1.0, ((x0 + x1) / 2 + 0.02, yc - 0.1, MH + 0.13))], goyang=0.001)
