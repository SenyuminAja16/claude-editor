"""Set RADIO45 — Jepang, siang 15 Agustus 1945: siaran suara Kaisar (babak 4).
HALAMAN (titik asal): halaman kampung di depan balai, pengeras suara corong di tiang kayu, warga berdiri menunduk; LD pagar bambu.
  22a ekstra lebar tinggi, geser · 22c warga bingung saling pandang · 22e warga mulai berlutut & menunduk, kamera mundur.
RUMAH (HX, 0): ruang tatami 5×4, radio kayu di rak rendah, keluarga duduk bersimpuh; jendela shoji terang siang.
  22b radio & keluarga, rendah, dorong · 22d nenek menutup mulut, anak menatap ibunya.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import ruang40 as R4
from set_TOKYO import rumah_jp

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.36, hangat=0.07, hidup=0.22)
HX = 80.0
SP = (0.0, 7.0)                 # tiang pengeras suara


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


SIMPUH = dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=2.85, knR=2.85, tinggi=-0.3, spine=(0.1, 0, 0))
LUTUT = dict(hipL=(-0.15, 0, 0), hipR=(-0.15, 0, 0), knL=1.6, knR=1.6, tinggi=-0.04)


def _warga(nama, loc, rz, rr, anak=False, perem=None):
    perem = rr.random() < 0.45 if perem is None else perem
    return T(nama, loc, rz, kulit=rr.choice(("#d8b08a", "#d0a880", "#c8a078")),
             baju=rr.choice(("#5a5a50", "#6a6a5a", "#4a4e5a", "#7a6e5a", "#8a8070")) if not perem else rr.choice(("#5a4a5a", "#6a5a4a", "#4a5a6a")),
             celana=rr.choice(("#3a3a36", "#4a4a40")) if not perem else rr.choice(("#3a3a4a", "#5a4a3a")),
             rambut=rr.choice(("#141210", "#2a2622", "#8a8884")) if not anak else "#141210", gaya_rambut=("bun" if perem else "short"),
             topi=(None if perem or anak or rr.random() < 0.6 else "captain"), warna_topi="#4a4a3a", tinggi=(0.72 if anak else rr.uniform(0.92, 1.0)))


def bangun():
    L = Langit("#e8e4d4", "#b8d0e4", "#6a98c8", 1.4)
    sun = matahari("surya_radio", 0.0, "#fff4e0", (math.radians(25), 0, math.radians(-20)), sudut=0.02)
    per_shot(sun.data, "energy", {"22a": 4.2, "22c": 4.2, "22e": 4.2}, 0.0)
    if _ada("22a", "22c", "22e"): halaman()
    if _ada("22b", "22d"): rumah()


# ==================================================================== HALAMAN
def halaman():
    rr = random.Random(815)
    tanah = mat_textured("tanah_radio", "#a8987a", "#968668", "noise", 5, rough=0.95)
    box("halaman_radio", (300, 300, 0.2), (0, 0, -0.1), tanah, bevel=0)
    kayu = mat_textured("kayu_radio_rumah", "#6e5844", "#5e4a38", "noise", 3, rough=0.85)
    atap = mat("kawara_radio", "#5a5e66", rough=0.5)
    shoji = mat("shoji_radio", "#e8dcc0", rough=0.9)
    # balai di belakang & deretan rumah di kiri-kanan
    rumah_jp("balai_radio", (0, 14, 0), 14, 8, 3.6, 0, kayu, atap, shoji, rr=rr)
    for k in range(10):
        for sx in (-1, 1):
            rumah_jp(f"rumah_radio{k}{sx}", (sx * (14 + rr.uniform(0, 2)), 12 - k * 9, 0), rr.uniform(7, 9), rr.uniform(6, 8), rr.uniform(2.8, 3.2),
                     math.pi / 2 * sx, kayu, atap, shoji, lantai2=rr.random() < 0.2, rr=rr)
    # tiang + pengeras suara corong
    tiang = mat_textured("tiang_radio", "#6a5440", "#4a3a2a", "wood", 3)
    cyl("tiang_spk", 0.12, 5.0, (SP[0], SP[1], 2.5), tiang, seg=10)
    abu = mat("corong_abu", "#7a7c78", rough=0.4, metal=0.5)
    for sx in (-1, 1):
        sp = empty(f"corong{sx}", (SP[0] + sx * 0.2, SP[1] - 0.1, 4.5)); sp.rotation_euler = (math.radians(100), 0, sx * 0.35)
        G(cyl(f"corong_badan{sx}", 0.38, 0.75, (0, 0, 0.38), abu, r2=0.08, parent=sp, seg=24), 0.008)
        cyl(f"corong_ujung{sx}", 0.1, 0.25, (0, 0, -0.1), mat("corong_gelap", "#2a2a28", metal=0.4), parent=sp, seg=16)
    rod("kabel_spk", (SP[0], SP[1], 4.8), (SP[0] + 6, SP[1] + 6, 4.0), 0.01, mat("kabel_radio", "#1a1a1a"))
    # meja kecil dengan radio di bawah tiang (sumber siaran)
    G(box("meja_radio_luar", (0.9, 0.5, 0.05), (SP[0], SP[1] - 0.6, 0.8), kayu, bevel=0.01), 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"kaki_meja_rl{sx}{sy}", 0.025, 0.8, (SP[0] + sx * 0.4, SP[1] - 0.6 + sy * 0.2, 0.4), kayu, seg=8)
    radio_kecil("radio_luar", (SP[0], SP[1] - 0.6, 0.825), 0.0)
    # isi halaman: pohon, jemuran, sepeda, gerobak, tong air pemadam, lentera batu, karung pasir
    daun = [mat(f"daun_radio{k}", c, rough=0.85) for k, c in enumerate(("#4a6a3a", "#5a7a44", "#3e5a32"))]
    for k, (x, y) in enumerate(((-11, 6), (10.5, 5), (-10, -4), (11, -6), (-6, 11), (7, 11))):
        cyl(f"btg_radio{k}", 0.22, 4.5, (x, y, 2.25), mat("batang_radio", "#5a4a3a"), r2=0.15, bevel=0)
        for q in range(3):
            G(sphere(f"daun_radio{k}_{q}", rr.uniform(1.6, 2.2), (x + rr.uniform(-0.8, 0.8), y + rr.uniform(-0.8, 0.8), 4.6 + q * 0.6), daun[(k + q) % 3],
                     scale=(1, 1, 0.75), seg=14), 0.008)
    for k in range(2):                                                      # jemuran
        x0 = -12.5 + k * 22
        for sy in (-1, 1): cyl(f"tiang_jemur{k}{sy}", 0.05, 2.0, (x0, 1 + sy * 2.5, 1.0), kayu, seg=8)
        rod(f"tali_jemur{k}", (x0, -1.5, 1.95), (x0, 3.5, 1.95), 0.008, mat("tali_jemur", "#d8d0bc"))
        for q in range(5):
            box(f"kain_jemur{k}{q}", (0.02, 0.6, 0.7), (x0, -1.0 + q * 0.95, 1.6), mat(f"kain_jemur{q % 3}", ("#e8e2d4", "#6a7a9a", "#c8b890")[q % 3], rough=0.9), bevel=0)
    besi = mat("besi_sepeda", "#2a2a2a", metal=0.5, rough=0.4)
    for k, (x, y, rz) in enumerate(((-9.5, -8.5, 0.3), (-8.6, -8.8, 0.2), (9, 9.5, -0.4))):
        sp = empty(f"sepeda_radio{k}", (x, y, 0)); sp.rotation_euler.z = rz
        for sx in (-1, 1): torus(f"roda_sp{k}{sx}", 0.33, 0.025, (sx * 0.55, 0, 0.35), besi, rot=(math.pi / 2, 0, 0), parent=sp, seg=24)
        rod(f"rangka_sp{k}", (-0.55, 0, 0.35), (0.3, 0, 0.75), 0.02, besi, parent=sp); rod(f"rangka2_sp{k}", (0.55, 0, 0.35), (0.3, 0, 0.75), 0.02, besi, parent=sp)
        rod(f"rangka3_sp{k}", (-0.55, 0, 0.35), (-0.2, 0, 0.8), 0.02, besi, parent=sp)
    G(box("gerobak_radio", (1.6, 1.0, 0.4), (10.5, -9, 0.6), kayu, bevel=0.02), 0.004)
    for sy in (-1, 1): torus(f"roda_gerobak{sy}", 0.4, 0.05, (10.5, -9 + sy * 0.55, 0.4), kayu, rot=(math.pi / 2, 0, 0), seg=20)
    for k in range(3):
        G(cyl(f"tong_air{k}", 0.35, 0.8, (-7 + k * 0.8, 9.5, 0.4), mat("tong_kayu", "#6a5038", rough=0.7), seg=20), 0.004)
        cyl(f"air_tong{k}", 0.33, 0.01, (-7 + k * 0.8, 9.5, 0.78), mat("air_tong", "#3a4a4a", rough=0.1), seg=20)
    batu = mat("batu_lentera", "#8a8680", rough=0.9)
    for k, (x, y) in enumerate(((-3.5, 9.8), (3.5, 9.8))):
        cyl(f"lentera_kaki{k}", 0.15, 0.9, (x, y, 0.45), batu, seg=8); box(f"lentera_kepala{k}", (0.5, 0.5, 0.35), (x, y, 1.07), batu, bevel=0.03)
        G(cyl(f"lentera_atap{k}", 0.45, 0.2, (x, y, 1.35), batu, r2=0.1, seg=6), 0.004)
    for k in range(12):
        G(sphere(f"karung_pasir{k}", 0.3, (-4.5 + (k % 6) * 0.5, 11.2 + (k // 6) * 0.05, 0.18 + (k // 6) * 0.3), mat("karung", "#a89870", rough=0.95),
                 scale=(1, 0.6, 0.5), seg=10), 0.003)
    # pagar bambu (LD) di depan
    bambu = mat_textured("bambu_radio", "#a89a5a", "#8a7a44", "wood", 8, rough=0.5)
    for k in range(70):
        x = -17 + k * 0.5
        cyl(f"pagar_bambu{k}", 0.04, 1.3, (x, -12, 0.65), bambu, seg=8)
    for z in (0.5, 1.1):
        rod(f"pagar_bambu_h{z}", (-17, -12.05, z), (18, -12.05, z), 0.03, bambu)
    # warga berdiri menghadap pengeras suara
    W = []
    for k in range(90):
        x = rr.uniform(-8.5, 8.5); y = rr.uniform(-6.5, 4.5)
        if abs(x - SP[0]) < 1.5 and y > 3.5: continue
        if any((Vector((x, y)) - Vector((p["root"].location.x, p["root"].location.y))).length < 1.0 for p in W): continue
        anak = rr.random() < 0.12
        rz = math.atan2(-(SP[0] - x), (SP[1] - y)) + math.pi + rr.uniform(-0.15, 0.15)        # rz=π menghadap +Y
        P = _warga(f"Warga{k}", (x, y, 0), rz, rr, anak=anak)
        pose(P, 1, dur=1, overshoot=0, tahan=False, spine=(rr.uniform(0.1, 0.3), 0, 0), shR=(0.05, 0.1, 0), shL=(0.05, -0.1, 0))
        lihat(P, 2, yaw=0.0, pitch=rr.uniform(0.3, 0.6), dur=4)
        W.append(P)
    if "22c" in SET_SHOTS:                                                 # bingung: menoleh ke tetangga
        a, b = _rg("22c")
        for k, P in enumerate(W):
            f = a + 6 + (k % 6) * 5
            lihat(P, f, yaw=rr.choice((-0.8, -0.5, 0.5, 0.8)), pitch=0.0, dur=12)
            if k % 3 == 0:
                pose(P, f + 10, dur=12, shR=(-0.6, 0.3, 0), elR=1.4)                       # berbisik / menunjuk
            lihat(P, f + 50, yaw=rr.choice((-0.4, 0.4)), pitch=0.1, dur=12)
    if "22e" in SET_SHOTS:                                                 # mengerti: berlutut & menunduk bergelombang
        a, b = _rg("22e")
        for k, P in enumerate(W):
            f = a + 8 + int(rr.uniform(0, 50))
            if k % 4 == 3:
                pose(P, f, dur=16, spine=(0.6, 0, 0), shR=(-0.3, 0.1, 0), elR=1.9)          # berdiri, tangan ke wajah
            else:
                pose(P, f, dur=22, **LUTUT, spine=(0.75, 0, 0), shR=(-0.4, 0.1, 0), elR=0.6, shL=(-0.4, -0.1, 0), elL=0.6)
            lihat(P, f, yaw=0.0, pitch=0.7, dur=16)
    cam("22a", (-12, -16, 8.5), (0, 2, 1.0), 24, keys_loc=[(1.0, (-6, -17, 8.3))], keys_tgt=[(1.0, (2, 2, 1.0))], goyang=0.0012)
    cam("22c", (-3.5, -7.6, 1.55), (1.0, 0.0, 1.35), 35, keys_loc=[(1.0, (-1.5, -7.9, 1.55))], goyang=0.0015)
    cam("22e", (4, -10, 6.5), (0, 1, 0.6), 28, keys_loc=[(1.0, (6, -14, 8.0))], goyang=0.001)
    for n in ("22a", "22c", "22e"):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 600


def radio_kecil(nama, loc, rz=0.0):
    """Radio meja Jepang 1940-an: kotak kayu, kain pengeras suara bundar, skala kecil, dua kenop."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kayu = mat_textured("kayu_radio_jp", "#6a4428", "#4a2c18", "wood", 6, rough=0.35)
    G(box(nama + "_badan", (0.42, 0.24, 0.34), (0, 0, 0.17), kayu, parent=root, bevel=0.03), 0.003)
    cyl(nama + "_kain", 0.1, 0.01, (0, -0.121, 0.21), mat("kain_radio_jp", "#b8a07a", rough=0.95), rot=(math.pi / 2, 0, 0), parent=root, seg=24)
    box(nama + "_skala", (0.16, 0.01, 0.04), (0, -0.121, 0.07), mat("skala_jp", "#e8c880", emit="#ffc870", strength=1.5), parent=root, bevel=0)
    for sx in (-1, 1):
        cyl(f"{nama}_kenop{sx}", 0.025, 0.02, (sx * 0.15, -0.125, 0.07), mat("kenop_jp", "#1a1a1a"), rot=(math.pi / 2, 0, 0), parent=root, seg=12)
    return root


# ==================================================================== RUMAH tatami
def rumah():
    rr = random.Random(22)
    a_b, b_b = _rg("22b") if "22b" in SET_SHOTS else (0, 0)
    tikar = mat_textured("tatami", "#c8c08a", "#b0a874", "cloth", 30, rough=0.9)
    tepi = mat("tepi_tatami", "#2a3a2a", rough=0.8)
    for i in range(4):
        for j in range(3):
            box(f"tatami{i}{j}", (1.78, 0.88, 0.05), (HX - 2.7 + i * 1.8, -0.9 + j * 0.9, 0.025), tikar, bevel=0.005)
            box(f"tatami_tepi{i}{j}", (1.8, 0.04, 0.052), (HX - 2.7 + i * 1.8, -0.9 + j * 0.9 - 0.44, 0.026), tepi, bevel=0)
    box("lantai_rumah_bawah", (8, 6, 0.1), (HX, 0, -0.05), mat("lantai_kayu_bawah", "#5a4430"), bevel=0)
    kayu = mat_textured("kayu_rumah_jp", "#8a6a4a", "#6a4e34", "wood", 4, rough=0.6)
    plester = mat("plester_rumah_jp", "#d8ccb0", rough=0.9)
    box("rmh_blk", (7.4, 0.15, 2.5), (HX, 1.6, 1.25), plester, bevel=0)
    box("rmh_kiri", (0.15, 4.4, 2.5), (HX - 3.7, -0.6, 1.25), plester, bevel=0)
    dp = box("rmh_depan", (7.4, 0.12, 2.5), (HX, -2.85, 1.25), mat("fusuma_depan", "#d8c8a4", rough=0.9), bevel=0)
    tampak_shot(dp, ["22d"])
    box("rmh_plafon", (7.4, 4.4, 0.08), (HX, -0.6, 2.5), mat_textured("plafon_jp", "#a8865a", "#8a6a44", "wood", 3), bevel=0)
    for k in range(6):                                                     # tiang kayu
        box(f"rmh_tiang{k}", (0.12, 0.12, 2.5), (HX - 3.6 + k * 1.44, 1.5, 1.25), kayu, bevel=0.01)
    # shoji terang di dinding kanan (+X) & balok atas
    sj = mat("shoji_siang", "#f4ecd8", rough=0.9, emit="#fff4e0", strength=1.6)
    box("rmh_shoji", (0.04, 4.0, 1.8), (HX + 3.7, -0.6, 0.95), sj, bevel=0)
    for k in range(9):
        box(f"shoji_kisi_v{k}", (0.05, 0.025, 1.8), (HX + 3.67, -2.6 + k * 0.5, 0.95), kayu, bevel=0)
    for k in range(5):
        box(f"shoji_kisi_h{k}", (0.05, 4.0, 0.025), (HX + 3.67, -0.6, 0.15 + k * 0.4), kayu, bevel=0)
    box("rmh_balok_atas", (0.15, 4.4, 0.7), (HX + 3.7, -0.6, 2.15), plester, bevel=0)
    jendela_l = lampu("cahaya_shoji", "AREA", 600, "#fff2dc", (HX + 3.4, -0.6, 1.0), ukuran=3.5); arahkan(jendela_l, (HX - 1, -0.6, 0.4))
    # tokonoma: gulungan & vas
    box("tokonoma", (1.6, 0.5, 0.15), (HX - 2.5, 1.3, 0.12), kayu, bevel=0.01)
    Z.kertas_gambar("gulungan_dinding", 0.45, 1.2, (HX - 2.5, 1.51, 1.4), "teks_pendek.png")
    G(cyl("vas_tokonoma", 0.08, 0.3, (HX - 2.2, 1.3, 0.35), mat("vas_biru", "#3a4a6a", rough=0.3), r2=0.05, seg=16), 0.002)
    # rak rendah + radio
    G(box("rak_radio", (0.9, 0.4, 0.5), (HX + 0.3, 1.3, 0.25), kayu, bevel=0.01), 0.003)
    radio_kecil("radio_rumah", (HX + 0.3, 1.3, 0.5), 0.0)
    # keluarga bersimpuh menghadap radio (+Y): nenek, ibu, anak, kakek
    keluarga = []
    for k, (nm, x, y, rz, kw) in enumerate((("Nenek", HX - 0.6, -0.1, math.pi - 0.3, dict(rambut="#d8d6d0", gaya_rambut="bun", baju="#4a4a5a", celana="#4a4a5a")),
                                            ("Ibu", HX + 0.6, -0.4, math.pi + 0.3, dict(rambut="#141210", gaya_rambut="bun", baju="#6a5a4a", celana="#5a4a3a")),
                                            ("AnakJP", HX + 1.35, -0.2, math.pi + 0.5, dict(rambut="#141210", baju="#d8d0bc", celana="#3a3a40", tinggi=0.72)),
                                            ("Kakek", HX - 1.5, -0.6, math.pi - 0.5, dict(rambut="#d8d6d0", baju="#5a5a50", celana="#4a4a44", kumis="#d8d6d0")))):
        P = T(nm, (x, y, 0.05), rz, kulit="#d0a880", **kw)
        pose(P, 1, dur=1, overshoot=0, tahan=False, **SIMPUH, shR=(-0.4, 0.15, 0), elR=1.2, shL=(-0.4, -0.15, 0), elL=1.2)
        lihat(P, 2, yaw=0.0, pitch=0.3, dur=4)
        keluarga.append(P)
    nen, ibu, an, kak = keluarga
    if "22d" in SET_SHOTS:
        a, b = _rg("22d")
        pose(nen, a + 12, dur=14, shR=(-2.0, 0.55, 0), elR=2.5, spine=(0.3, 0, 0))                # menutup mulut
        lihat(nen, a + 12, yaw=0.0, pitch=0.1, dur=10)
        lihat(an, a + 20, yaw=0.9, pitch=-0.2, dur=12)                                           # anak menatap ibu
        lihat(ibu, a + 40, yaw=0.0, pitch=0.45, dur=14)
        pose(kak, a + 30, dur=20, spine=(0.6, 0, 0))
        ekspresi(nen, a + 10, "kaget", dur=6)
    if "22b" in SET_SHOTS:
        pose(kak, a_b + 30, dur=20, spine=(0.35, 0, 0))
    isi = lampu("isi_rumah_jp", "AREA", 150, "#ffe8cc", (HX - 1, -3.5, 2.2), ukuran=3); arahkan(isi, (HX, 0.5, 0.6))
    fk = empty("fokus_radio_jp", (HX + 0.3, 1.3, 0.7))
    cam("22b", (HX - 0.3, -3.8, 1.15), (HX + 0.2, 1.0, 0.55), 30, keys_loc=[(1.0, (HX - 0.2, -3.1, 1.1))], dof=(fk, 4.0), goyang=0.001)
    fk2 = empty("fokus_nenek", (HX - 0.6, -0.1, 0.95))
    cam("22d", (HX + 0.7, 1.35, 1.05), (HX - 0.2, -0.3, 0.75), 40, dof=(fk2, 2.8), goyang=0.0008)
    for n in ("22b", "22d"):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 60
