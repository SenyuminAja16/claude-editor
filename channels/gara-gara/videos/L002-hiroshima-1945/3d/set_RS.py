"""Set RS — Rumah Sakit Palang Merah Hiroshima, 6–7 Agustus 1945 (babak 3).
LUAR (asal): gedung beton 3 lantai, muka di y +20, pintu masuk bertangga di x 0, halaman + gerbang di y −16.
  14k Sasaki (jas putih, kacamata) masuk dari gerbang · 14l naik tangga, kamera ikut dari belakang · 14m kamera naik ke langit biru
  18g malam: orang berdatangan, lilin, langit jingga kota terbakar.
BELAKANG (y 36…): halaman belakang + pintu belakang di (8, 35) — 18k subuh Sasaki tidur di tikar, orang menghampiri · 18l bangun, masuk lagi.
KORIDOR di (KX, 0): lorong sepanjang Y (−15…+15), lebar 2,6, jendela di dinding −X, pintu di +X, pintu lab di ujung +Y.
  16a pagi biasa, perawat lewat · 16b Sasaki membawa botol darah · 16c kaki melewati jendela, cahaya putih membanjir
  16d sesudah kilat: berlutut, kaca berhamburan, debu · 16e kacamata & botol pecah di lantai · 16f bangkit tanpa luka
  16g pintu lab setengah terbuka, ruang gelap berdebu (tanpa jasad)
  18h malam: lorong penuh orang berbaring tertutup kain, lilin · 18i Sasaki berkacamata pinjaman merawat · 18j jam dinding berputar cepat.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
from suasana import kabut

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.38, hangat=0.04, hidup=0.25)
KX = 200.0                 # koridor
JX = KX - 1.3              # dinding jendela (−X)
LUAR = ("14k", "14l", "14m", "18g")
PAGI_K = ("16a", "16b", "16c")
RUSAK = ("16d", "16e", "16f", "16g", "18h", "18i", "18j")
MALAM_K = ("18h", "18i", "18j")
BLK = ("18k", "18l")


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def kacamata(P, nama, besar=1.0):
    h = P["head"]; logam = mat("kacamata_rs", "#1e1e1c", metal=0.6, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"{nama}{sx}", 0.075 * besar, 0.01, (sx * 0.12 * (0.9 + 0.1 * besar), -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=h), 0.0015)
    rod(f"{nama}_jembatan", (-0.04, -0.315, 0.06), (0.04, -0.315, 0.06), 0.007, logam, parent=h)


def dokter(nama, loc, rz, kcm=1.0):
    P = T(nama, loc, rz, kulit="#d8b08a", baju="#eeeae2", celana="#3a3a40", sepatu="#2a1e16", rambut="#151210", gaya_rambut="short")
    sp = P["spine"]                                     # kerah & kancing jas dokter
    for k in range(3):
        sphere(f"{nama}_kancing{k}", 0.014, (0, -0.25, 0.12 + k * 0.12), mat("kancing_jas", "#9a968e"), parent=sp, seg=8)
    if kcm: kacamata(P, nama + "_kcm", kcm)
    return P


def berbaring(nama, loc, rz, rr, kain=None):
    """Orang berbaring tertutup kain sampai kepala (tak terlihat luka)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kain = kain or rr.choice(KAIN)
    o = sphere(nama + "_kain", 1.0, (0, 0, 0.13), kain, scale=(0.85, 0.28, 0.16), parent=root, seg=18)
    PK._lumpy(o, kuat=0.04, skala=0.25, seed=rr.randint(0, 99))
    sphere(nama + "_kaki", 0.1, (0.72, 0.08 * rr.choice((-1, 1)), 0.12), kain, scale=(1, 0.9, 0.8), parent=root, seg=10)
    if rr.random() < 0.6:                                   # rambut di ujung kepala
        sphere(nama + "_rambut", 0.11, (-0.9, 0, 0.12), mat("rambut_rs", "#151210", rough=0.8), scale=(0.8, 1, 0.8), parent=root, seg=12)
    return root


KAIN = []


def bangun():
    rr = random.Random(45)
    KAIN.extend([mat(f"kain_rs{k}", c, rough=0.95) for k, c in enumerate(("#d8d0c0", "#c8c0b0", "#b8b0a2", "#a8a294"))])
    L = Langit("#e8e0cc", "#9cc0e4", "#3f74b8", 1.0)
    tab = {n: ("#e8e0cc", "#9cc0e4", "#3f74b8", 1.0) for n in ("14k", "14l", "14m")}
    tab.update({n: ("#d8dce4", "#a8c4e0", "#4a7cbe", 0.9) for n in PAGI_K})
    tab.update({n: ("#8a8070", "#6a6660", "#4a4a4c", 0.35) for n in ("16d", "16e", "16f", "16g")})
    tab.update({n: ("#8a5a40", "#3a3a48", "#1c2232", 0.45) for n in ("18g",) + MALAM_K})
    tab.update({n: ("#e0c8b8", "#8aa0c0", "#3a4e7a", 1.0) for n in BLK})
    L.atur(tab)
    sun = matahari("surya_rs", 4.0, "#ffe6c4", (math.radians(55), 0, math.radians(-35)), sudut=0.02)
    per_shot(sun.data, "energy", {"14k": 4.0, "14l": 4.0, "14m": 4.0, "16a": 3.0, "16b": 3.0, "16c": 3.0, "18k": 1.6, "18l": 1.8, "18g": 0.3}, 0.0)
    per_shot(sun.data, "color", {"18k": tuple(lin("#c8d0ff")), "18l": tuple(lin("#e0d0e0")), "18g": tuple(lin("#8aa0d8"))}, tuple(lin("#ffe6c4")))
    luar()
    koridor()
    kamera_rs()


# ==================================================================== LUAR: gedung, halaman, gerbang, halaman belakang
def luar():
    rr = random.Random(7)
    beton = mat_textured("beton_rs", "#cfc8b8", "#bab2a2", "concrete", 4, rough=0.85)
    gelap = mat("kaca_rs", "#1e2a30", rough=0.1, spec=0.7); kusen = mat("kusen_rs", "#5a5a56", rough=0.6)
    Z.tanah("halaman_rs", (120, 120), loc=(0, 10, 0), aid="Ground054", tint="#a89a80", kuat=0.5, skala=0.3)
    G(box("gedung_rs", (56, 15, 13), (0, 27.5, 6.5), beton, bevel=0.05), 0.02)
    box("tepi_atap_rs", (57, 15.6, 0.5), (0, 27.5, 13.2), beton, bevel=0.05)
    for lt in range(3):                                                     # jendela 3 lantai (kecuali tengah lantai 0)
        z = 2.2 + lt * 4.0
        box(f"lis_lantai{lt}", (56.4, 0.3, 0.18), (0, 19.9, z - 1.25), beton, bevel=0.02)
        for i in range(-12, 13):
            x = i * 2.2
            if lt == 0 and abs(x) < 4.5: continue
            box(f"jdl{lt}_{i}", (1.3, 0.1, 1.9), (x, 19.98, z), gelap, bevel=0)
            box(f"jdlk{lt}_{i}", (0.06, 0.12, 1.9), (x, 19.94, z), kusen, bevel=0)
            box(f"jdlh{lt}_{i}", (1.3, 0.12, 0.06), (x, 19.94, z + 0.3), kusen, bevel=0)
    # pintu masuk: serambi bertiang, tangga, pintu ganda, tanda palang merah
    G(box("serambi_atap", (8.4, 4.2, 0.4), (0, 18.0, 4.2), beton, bevel=0.03), 0.006)
    for sx in (-1, 1):
        G(cyl(f"tiang_serambi{sx}", 0.28, 4.0, (sx * 3.6, 16.4, 2.1), beton, seg=20), 0.004)
    for k in range(5):
        G(box(f"tangga_rs{k}", (7.0, 3.0 - k * 0.5, 0.18), (0, 18.5 + k * 0.25 - 0.4, 0.09 + k * 0.18), beton, bevel=0.01), 0.003)
    box("lantai_serambi", (7.0, 1.4, 0.06), (0, 19.3, 0.93), beton, bevel=0)
    pintu = mat_textured("pintu_rs", "#5a3e28", "#3a2616", "wood", 3, rough=0.5)
    for sx in (-1, 1):
        G(box(f"pintu_rs{sx}", (1.1, 0.1, 2.6), (sx * 0.58, 19.97, 2.25), pintu, bevel=0.01), 0.003)
    box("kusen_pintu_rs", (2.6, 0.14, 0.2), (0, 19.95, 3.65), kusen, bevel=0.01)
    putih = mat("papan_putih_rs", "#f2efe8", rough=0.6); merah = mat("palang_merah", "#c42020", rough=0.5)
    cyl("cakram_palang", 0.75, 0.06, (0, 15.85, 4.25), putih, rot=(math.pi / 2, 0, 0), seg=40)
    box("palang_v", (0.28, 0.05, 1.0), (0, 15.8, 4.25), merah, bevel=0); box("palang_h", (1.0, 0.05, 0.28), (0, 15.8, 4.25), merah, bevel=0)
    # pagar + gerbang + pohon (LD 14k)
    pg = mat("pagar_rs", "#8a8478", rough=0.8)
    for sx in (-1, 1):
        G(box(f"tiang_gerbang{sx}", (0.7, 0.7, 2.4), (sx * 3.2, -16, 1.2), beton, bevel=0.03), 0.004)
        for k in range(14):
            box(f"pagar{sx}_{k}", (2.0, 0.25, 1.3), (sx * (4.6 + k * 2.05), -16, 0.65), pg, bevel=0.02)
    daun = [mat(f"daun_rs{k}", c, rough=0.9) for k, c in enumerate(("#4a6a34", "#3e5c2c", "#587a3c"))]
    batang = mat("batang_rs", "#4a3626", rough=0.9)
    for k, (x, y) in enumerate(((-9, -12), (-14, -4), (10, -11), (15, -2), (-20, 8), (21, 9), (-6, -14.5), (7.5, -14))):
        s = rr.uniform(0.8, 1.2)
        cyl(f"pohon_rs{k}_b", 0.22 * s, 3.2 * s, (x, y, 1.6 * s), batang, seg=10)
        for q in range(6):
            o = sphere(f"pohon_rs{k}_d{q}", rr.uniform(1.0, 1.6) * s, (x + rr.uniform(-1, 1), y + rr.uniform(-1, 1), (3.6 + rr.uniform(0, 1.6)) * s), daun[q % 3], seg=14)
            PK._lumpy(o, kuat=0.25, skala=0.6, seed=k * 9 + q)
    for k in range(10):                                                     # bangunan kota di belakang pagar (sisi jalan)
        Z.rumah_bata(f"rumah_seberang{k}", (-30 + k * 6.5 + rr.uniform(-1, 1), -26 - rr.uniform(0, 4), 0), 5.2, 6, rr.uniform(3, 5.5), rz=rr.uniform(-0.05, 0.05),
                     atap=rr.choice(("#3a3c40", "#4a4440", "#2e3034")))
    # ---- 18g malam: orang berdatangan, lilin di serambi, cahaya kota terbakar di cakrawala
    if _ada("18g"):
        a, b = _rg("18g")
        for k in range(14):
            x0 = -2.2 + k * 0.32; P = T(f"Datang{k}", (x0, -15 - (k % 4) * 2.2, 0), 0.0, kulit="#c8a07a",
                                               baju=rr.choice(("#8a8478", "#6a6458", "#a8a090", "#4a4640")), celana=rr.choice(("#4a4640", "#5a5448", "#3a3632")),
                                               rambut="#141210", tinggi=rr.uniform(0.92, 1.04))
            p0 = P["root"].location.copy()
            p1 = Vector((-6.5 + k * 1.0, 4 + (k % 4) * 2.5, 0))
            pose(P, a - 20, dur=1, overshoot=0, tahan=False, spine=(0.25, 0, 0.0), shL=(-0.4, 0, 0), elL=0.4)
            PK.rute(P, a - 30, [tuple(p0), tuple(p1)], kec=0.45, langkah=12, lengan=False)
            tampak_shot(P["root"], ["18g"])
        for k in range(16):                                                 # yang sudah sampai: duduk/berbaring di halaman dekat serambi
            o = berbaring(f"halaman_baring{k}", (rr.uniform(-10, 10), rr.uniform(8, 15), 0), rr.uniform(-0.3, 0.3) + math.pi / 2, rr)
            tampak_shot(o, ["18g"])
        lilin_m = mat("lilin_rs", "#efe6d0", rough=0.5); nyala = mat("nyala_lilin", "#000000", emit="#ffb050", strength=30)
        for k, (x, y) in enumerate(((-2.8, 18.6), (2.8, 18.6), (-1.2, 19.4), (1.4, 19.4), (-6, 14), (5, 12))):
            z = 0.95 if y > 18 else 0
            c = cyl(f"lilin_l{k}", 0.025, 0.14, (x, y, z + 0.07), lilin_m, seg=10); f_ = sphere(f"nyala_l{k}", 0.018, (x, y, z + 0.17), nyala, scale=(1, 1, 1.8), seg=8)
            l_ = lampu(f"lampu_lilin_l{k}", "POINT", 0, "#ffa040", (x, y, z + 0.3), ukuran=0.05)
            per_shot(l_.data, "energy", {"18g": 150.0}, 0.0); l_.data.color = lin("#ffb870")
            for o in (c, f_): tampak_shot(o, ["18g"])
        kota = lampu("cahaya_kota_terbakar", "AREA", 0, "#ff6a24", (-40, -50, 40), ukuran=60); arahkan(kota, (0, 10, 0))
        per_shot(kota.data, "energy", {"18g": 15000.0}, 0.0); kota.data.color = lin("#ffc8a0")
        bl = lampu("bulan_18g", "AREA", 0, "#9ab0e0", (0, -12, 18), ukuran=30); arahkan(bl, (0, 6, 0))
        per_shot(bl.data, "energy", {"18g": 6000.0}, 0.0)
        asap = mat("asap_jauh_rs", "#3a2e2a", rough=1.0)
        for k in range(10):                                                 # asap kota terbakar di atas atap (cakrawala)
            o = sphere(f"asap_jauh{k}", rr.uniform(25, 45), (rr.uniform(-80, 80), 120 + rr.uniform(0, 60), rr.uniform(30, 70)), asap, scale=(1.6, 1, 0.8), seg=14)
            tampak_shot(o, ["18g"])
    # ---- BELAKANG 18k/18l: pintu belakang, tikar, Sasaki tidur lalu bangun
    box("pintu_belakang", (1.4, 0.1, 2.4), (8, 35.03, 1.2), pintu, bevel=0.01)
    box("anak_tangga_blk", (2.4, 1.0, 0.2), (8, 35.5, 0.1), beton, bevel=0.01)
    for k in range(6):
        box(f"jdl_blk{k}", (1.3, 0.1, 1.9), (-6 + k * 4.4, 35.03, 2.2), gelap, bevel=0)
    for k in range(5):                                                      # gudang & jemuran sederhana di halaman belakang
        Z.rumah_bata(f"gudang_blk{k}", (-12 + k * 7, 52 + rr.uniform(0, 3), 0), 5, 4, 3, rz=math.pi, atap="#3a3c40")
    if _ada("18k", "18l"):
        tikar = mat_textured("tikar", "#b09a6a", "#8a7448", "cloth", 14, rough=0.95)
        box("tikar_blk", (1.0, 2.0, 0.02), (11, 38.5, 0.01), tikar, bevel=0)
        S = dokter("SasakiB", (11, 37.7, 0.16), math.pi, kcm=1.6)
        a, b = _rg("18k")
        S["root"].rotation_euler = (-math.pi / 2, 0, math.pi / 2)      # berbaring telentang, kepala ke −Y
        S["root"].location = (11, 37.6, 0.16)
        kunci(S["root"], "rotation_euler", [(a - 1, (-math.pi / 2, 0, math.pi / 2))], "CONSTANT")
        kunci(S["root"], "location", [(a - 1, (11, 37.6, 0.16))], "CONSTANT")
        lb = lampu("isi_belakang", "AREA", 0, "#b8c4e0", (15, 44, 6), ukuran=6); arahkan(lb, (10, 37, 0.5))
        per_shot(lb.data, "energy", {"18k": 900.0, "18l": 900.0}, 0.0)
        pose(S, a - 1, dur=1, overshoot=0, tahan=False, shL=(0.1, -0.1, 0), shR=(0.1, 0.1, 0), elL=0.3, elR=0.3)
        for k in range(3):                                                  # orang-orang menghampiri
            P = T(f"Penjemput{k}", (16 + k * 1.2, 44 + k, 0), math.pi, kulit="#c8a07a", baju=("#8a8478", "#eeeae2", "#5a5448")[k],
                  celana="#3a3632", rambut="#141210")
            PK.rute(P, a + 10 + k * 12, [(16 + k * 1.2, 44 + k, 0), (12.4 + k * 0.7, 39.6 + k * 0.5, 0)], kec=0.9)
            tampak_shot(P["root"], ["18k"])
        if "18l" in SET_SHOTS:
            a2, b2 = _rg("18l")
            kunci(S["root"], "rotation_euler", [(a2, (0, 0, math.pi))], "CONSTANT")
            kunci(S["root"], "location", [(a2, (11, 38.0, 0))], "CONSTANT")
            pose(S, a2, dur=1, overshoot=0, tahan=False, spine=(0.5, 0, 0), hipL=(-1.2, 0, 0), hipR=(-1.2, 0, 0), knL=1.8, knR=1.8, tinggi=-0.35,
                 shL=(0, 0, 0), shR=(0, 0, 0), elL=0, elR=0)
            pose(S, a2 + 8, dur=16, spine=(0.05, 0, 0), hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0)
            PK.rute(S, a2 + 26, [(11, 38.0, 0), (8.6, 36.2, 0), (8, 34.0, 0)], kec=1.0)
        tampak_shot(S["root"], ["18k", "18l"])
        tampak_shot(bpy.data.objects["tikar_blk"], ["18k", "18l"])
    # ---- 14k/14l Sasaki tiba & naik tangga
    if _ada("14k", "14l"):
        S = dokter("SasakiL", (1.0, -15.0, 0), 0.0)
        a, b = _rg("14k")
        fx = PK.rute(S, a + 5, [(1.0, -15.0, 0), (0.7, -9.5, 0)], kec=1.25)
        if "14l" in SET_SHOTS:
            a2, b2 = _rg("14l")
            f0 = a2
            step = [(0.3, 14.4, 0), (0.3, 15.6, 0)] + [(0.3, 16.6 + k * 0.5, 0.18 * (k + 1)) for k in range(5)] + [(0.3, 19.35, 0.96)]
            PK.rute(S, f0, step, kec=0.9, jeda=0)
        tampak_shot(S["root"], ["14k", "14l"])
        tas = box("tas_dokter", (0.32, 0.14, 0.22), (0, 0, 0), mat("tas_kulit_rs", "#3a2618", rough=0.5), bevel=0.02)
        scn.frame_set(a + 5); bpy.context.view_layer.update(); pegang(S, "R", tas, dz=-0.14)
    # tonggeret & burung: tak perlu benda; kamera langit 14m memakai langit gradien + awan tipis
    tipis = mat("awan_tipis_rs", "#ffffff", rough=1.0, emit="#f4f6fa", strength=0.6)
    for k in range(3):
        o = sphere(f"awan_tipis{k}", 40, (rr.uniform(-120, 120), 260 + k * 60, 160 + rr.uniform(0, 60)), tipis, scale=(2.5, 1.0, 0.25), seg=16)
        o.visible_shadow = False; tampak_shot(o, ["14m"])


# ==================================================================== KORIDOR (pagi → kilat → rusak → malam)
def koridor():
    rr = random.Random(16)
    plester = mat("plester_rs", "#dcd6c8", rough=0.85); bawah = mat("cat_bawah_rs", "#8a9a8a", rough=0.6)
    lantai = PK.mat_ubin("ubin_rs", "#b8b0a0", "#a49c8c", "#8a8478", ukuran=0.4, rough=0.45)
    box("lantai_kor", (2.6, 34, 0.1), (KX, 0, -0.05), lantai, bevel=0)
    box("plafon_kor", (2.6, 34, 0.1), (KX, 0, 3.25), mat("plafon_rs", "#e8e4da", rough=0.8), bevel=0)
    box("dinding_kanan_kor", (0.2, 34, 3.3), (KX + 1.4, 0, 1.65), plester, bevel=0)
    box("dinding_kanan_bawah", (0.04, 34, 1.1), (KX + 1.29, 0, 0.55), bawah, bevel=0)
    box("dinding_kiri_bawah", (0.04, 34, 1.1), (JX + 0.11, 0, 0.55), bawah, bevel=0)
    # dinding jendela: pilar di antara jendela (jendela berlubang sungguhan → pemandangan di luar)
    ys = [-12 + 3 * k for k in range(9)]
    box("dinding_kiri_ambang", (0.2, 34, 0.95), (JX, 0, 0.475), plester, bevel=0)
    box("dinding_kiri_atas", (0.2, 34, 0.75), (JX, 0, 2.9), plester, bevel=0)
    for k in range(10):
        y0 = -17 if k == 0 else ys[k - 1] + 0.8; y1 = ys[k] - 0.8 if k < 9 else 17
        box(f"pilar_kor{k}", (0.2, y1 - y0, 1.6), (JX, (y0 + y1) / 2, 1.75), plester, bevel=0)
    box("dinding_ujung_kiri", (1.25, 0.2, 3.3), (KX - 0.775, 17, 1.65), plester, bevel=0)      # lubang pintu lab x KX−0,15…KX+0,95
    box("dinding_ujung_kanan", (0.45, 0.2, 3.3), (KX + 1.175, 17, 1.65), plester, bevel=0)
    box("dinding_ujung_atas", (1.1, 0.2, 1.1), (KX + 0.4, 17, 2.75), plester, bevel=0)
    putih = mat("kusen_kor", "#e8e4da", rough=0.5); kaca = mat_alpha("kaca_kor", "#cfe0e6", 0.25)
    utuh = empty("kaca_utuh", (0, 0, 0)); pecah = empty("kaca_pecah", (0, 0, 0))
    for k, y in enumerate(ys):
        box(f"ambang_kor{k}", (0.32, 1.7, 0.06), (JX + 0.06, y, 0.95), putih, bevel=0.01)
        for s, sy in enumerate((-1, 1)):                                    # daun jendela terbuka ke dalam
            h = empty(f"engsel_kor{k}{s}", (JX + 0.1, y + sy * 0.78, 1.75), utuh)
            h.rotation_euler.z = sy * 1.2
            box(f"daun_kor{k}{s}", (0.04, 0.76, 1.56), (0, -sy * 0.38, 0), putih, parent=h, bevel=0.005)
            box(f"kaca_d{k}{s}", (0.01, 0.62, 1.4), (0, -sy * 0.38, 0), kaca, parent=h, bevel=0)
            # rusak: daun terlepas, tergeletak / miring
            d = box(f"daun_rusak{k}{s}", (0.04, 0.76, 1.56), (JX + 0.5 + rr.uniform(0, 0.6), y + sy * 0.5 + rr.uniform(-0.4, 0.4), 0.06), putih, bevel=0.005, parent=pecah)
            d.rotation_euler = (rr.uniform(-1.62, -1.52), 0, rr.uniform(-0.6, 0.6))
    # luar jendela: halaman & kota (bidang bergambar + latar terang)
    luar_m = mat_gambar("luar_kor_m", tekstur("langit_jendela.png"), emit=1.6, rough=1.0)
    bdg = bidang("luar_kor", 40, 9, (JX - 14, 0, 2.0), luar_m, rot=(0, 0, -math.pi / 2))
    em = luar_m.node_tree.nodes.get("Principled BSDF") or luar_m.node_tree.nodes.get("Emission")
    malam = bidang("luar_kor_malam", 40, 9, (JX - 13.8, 0, 2.0), mat("kota_terbakar_m", "#000000", emit="#ffa060", strength=0.9), rot=(0, 0, -math.pi / 2))
    tampak_shot(bdg, PAGI_K + ("16d", "16e", "16f", "16g")); tampak_shot(malam, MALAM_K)
    hitam = mat("siluet_kota", "#0e0a0a", rough=1.0)
    for k in range(16):                                                     # siluet reruntuhan kota di jendela malam
        o = box(f"siluet_kota{k}", (0.5, rr.uniform(2, 5), rr.uniform(0.6, 3.0)), (JX - 13, -18 + k * 2.4 + rr.uniform(-0.5, 0.5), -0.6 + rr.uniform(0, 1)), hitam, bevel=0)
        tampak_shot(o, MALAM_K)
    # cahaya jendela: siang → kilat
    LJ = []
    for k, y in enumerate(ys):
        l_ = lampu(f"cahaya_jdl{k}", "AREA", 0, "#fff2dc", (JX - 0.4, y, 1.75), ukuran=1.5); arahkan(l_, (KX + 1.4, y, 0.6))
        LJ.append(l_)
        per_shot(l_.data, "energy", {**{n: 220.0 for n in PAGI_K}, **{n: 70.0 for n in ("16d", "16e", "16f", "16g")}, **{n: 40.0 for n in MALAM_K}}, 0.0)
        per_shot(l_.data, "color", {n: tuple(lin("#ff8a40")) for n in MALAM_K}, tuple(lin("#fff2dc")))
        per_shot(l_.data, "color", {**{n: tuple(lin("#ffb070")) for n in MALAM_K}, **{n: tuple(lin("#d8c8b0")) for n in ("16d", "16e", "16f", "16g")}},
                 tuple(lin("#fff2dc")))
    isi = lampu("isi_kor", "AREA", 0, "#f4ece0", (KX + 0.6, 0, 3.1), ukuran=2.0); arahkan(isi, (KX, 0, 0))
    per_shot(isi.data, "energy", {**{n: 60.0 for n in PAGI_K}, **{n: 30.0 for n in ("16d", "16e", "16f", "16g")}}, 6.0)
    per_shot(isi.data, "color", {n: tuple(lin("#a8b8d8")) for n in MALAM_K}, tuple(lin("#f4ece0")))
    if "16c" in SET_SHOTS:                                                  # kilat di ujung 16c
        a, b = _rg("16c"); fk = b - 14
        for l_ in LJ:
            kunci(l_.data, "energy", [(a, 220.0), (fk, 220.0), (fk + 6, 60000.0), (b, 90000.0)])
            kunci(l_.data, "energy", [(b + 1, 70.0)], "CONSTANT")
        kunci(l_.data, "color", [(fk, tuple(lin("#fff2dc"))), (fk + 6, tuple(lin("#ffffff")))])
    # pintu-pintu kamar di +X, lampu gantung, papan, bangku
    pintu = mat_textured("pintu_kor", "#6a4a30", "#4a321e", "wood", 3, rough=0.5)
    for k, y in enumerate(ys[::2]):
        box(f"pintu_kamar{k}", (0.08, 1.0, 2.2), (KX + 1.28, y + 1.5, 1.1), pintu, bevel=0.01)
        box(f"papan_kamar{k}", (0.03, 0.3, 0.12), (KX + 1.26, y + 1.5, 2.45), mat("papan_nomor_rs", "#f2efe8"), bevel=0)
    for k, y in enumerate(ys[::2]):
        cyl(f"tali_lampu{k}", 0.006, 0.6, (KX, y, 2.95), mat("kabel_rs", "#1a1a1a"), seg=6)
        cyl(f"kap_lampu{k}", 0.2, 0.12, (KX, y, 2.6), mat("kap_rs", "#e8e4da", rough=0.4), r2=0.05, seg=20)
    box("bangku_kor", (0.4, 1.6, 0.45), (KX + 1.05, -10.5, 0.225), pintu, bevel=0.01)
    # troli obat (LD 16a)
    troli = empty("troli_obat", (KX + 1.0, -9.0, 0))
    logam = mat("logam_troli", "#b8bcbc", metal=0.8, rough=0.3)
    for z in (0.3, 0.8):
        box(f"troli_rak{z}", (0.5, 0.8, 0.03), (0, 0, z), logam, parent=troli, bevel=0.005)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"troli_kaki{sx}{sy}", 0.012, 0.8, (sx * 0.23, sy * 0.38, 0.4), logam, parent=troli, seg=8)
    for k in range(6):
        PK.botol(f"botol_troli{k}", (KX + 0.9 + (k % 2) * 0.18, -9.3 + (k // 2) * 0.25, 0.82), h=0.14, r=0.03, tutup="#8a6a3a")
    # ---- kerusakan (16d …): plester runtuh, kaca, kertas, debu
    rusak = empty("kor_rusak", (0, 0, 0))
    pecah.parent = rusak
    kaca_p = mat("pecahan_kaca", "#d8e8ec", rough=0.05, spec=0.9)
    for k in range(160):
        o = box(f"serpih_kaca{k}", (rr.uniform(0.03, 0.12), rr.uniform(0.03, 0.12), 0.004), (KX + rr.uniform(-1.1, 1.1), rr.uniform(-14, 14), 0.004), kaca_p, bevel=0, parent=rusak)
        o.rotation_euler.z = rr.uniform(0, 3.14)
    pl_m = mat("plester_runtuh", "#cfc8b8", rough=0.95)
    for k in range(40):
        o = sphere(f"plester_jatuh{k}", rr.uniform(0.05, 0.2), (KX + rr.uniform(-1.1, 1.1), rr.uniform(-14, 14), 0.03), pl_m, scale=(1, 0.8, 0.35), seg=8, parent=rusak)
        PK._lumpy(o, kuat=0.03, skala=0.1, seed=k)
    kertas = mat("kertas_rs", "#efe8d8", rough=0.9)
    for k in range(30):
        o = box(f"kertas_rs{k}", (0.21, 0.29, 0.002), (KX + rr.uniform(-1.1, 1.1), rr.uniform(-14, 14), 0.012), kertas, bevel=0, parent=rusak)
        o.rotation_euler.z = rr.uniform(0, 3.14)
    tampak_shot(rusak, RUSAK); tampak_shot(utuh, PAGI_K)
    for k, y in enumerate(ys[::2]):                                         # kap lampu jatuh (rusak)
        tampak_shot(bpy.data.objects[f"kap_lampu{k}"], PAGI_K)
        o = cyl(f"kap_jatuh{k}", 0.2, 0.12, (KX + rr.uniform(-0.6, 0.6), y + rr.uniform(-0.5, 0.5), 0.1), bpy.data.materials["kap_rs"], r2=0.05, seg=20)
        o.rotation_euler = (rr.uniform(1.2, 1.9), 0, rr.uniform(0, 3)); tampak_shot(o, RUSAK)
    kb = kabut("debu_kor", (2.6, 34, 3.2), (KX, 0, 1.6), kepadatan=0.05, warna="#c8b89a", anis=0.3)
    per_shot(kb, "hide_render", lambda n: n not in ("16d", "16e", "16f", "16g"))
    kb2 = kabut("asap_kor_malam", (2.6, 34, 3.2), (KX, 0, 1.6), kepadatan=0.02, warna="#8a6a50", anis=0.3)
    tampak_shot(kb2, MALAM_K)
    # ---- Sasaki & perawat (pagi)
    if _ada("16a"):
        a, b = _rg("16a")
        N = T("Perawat", (KX + 0.5, -6, 0), math.pi, kulit="#d8b08a", baju="#f2efe8", celana="#f2efe8", sepatu="#e8e4da", rambut="#151210",
              gaya_rambut="short")
        PK.rute(N, a, [(KX + 0.5, -6, 0), (KX + 0.4, 6, 0)], kec=0.9)
        sphere("Perawat_topi", 0.16, (0, 0, 0.32), mat("topi_perawat", "#ffffff", rough=0.6), scale=(1.2, 1, 0.45), parent=N["head"], seg=14)
        tampak_shot(N["root"], ["16a"])
    S = None
    if _ada("16a", "16b", "16c"):
        S = dokter("SasakiK", (KX + 0.2, -14, 0), math.pi)
        botol = cyl("botol_darah", 0.018, 0.07, (0, 0, 0), mat("botol_darah_kaca", "#5a1a1a", rough=0.1, spec=0.8), seg=12)
        cyl("botol_darah_tutup", 0.02, 0.015, (0, 0, 0.04), mat("tutup_botol", "#2a2a2a"), parent=botol, seg=12)
        pose(S, 1, dur=1, overshoot=0, tahan=False, shR=(-0.9, 0.1, 0), elR=1.2)
        scn.frame_set(1); bpy.context.view_layer.update(); pegang(S, "R", botol, dz=0.02)
        f0 = RANGE[_ada("16a", "16b", "16c")[0]][0]
        b16c = RANGE["16c"][1] if "16c" in SET_SHOTS else f0 + 300
        a16b = RANGE["16b"][0] if "16b" in SET_SHOTS else f0
        # 16a jauh di ujung; 16b mulai dari y −8; 16c melewati jendela y −3 tepat saat kilat
        kunci(S["root"], "location", [(f0, (KX + 0.2, -14, 0))], "CONSTANT")
        fk = b16c - 14
        n = fk - a16b
        jalan(S, a16b, fk + 4, (KX + 0.25, -3 - n / 30 * 0.95, 0), (KX + 0.25, -3 + 4 / 30 * 0.95, 0), langkah=9, lengan=False, rotz=math.pi)
        tampak_shot(S["root"], ("16b", "16c")); tampak_shot(botol, ("16b", "16c"))
    # ---- 16d–16f: Sasaki berlutut lalu bangkit
    if _ada("16d", "16e", "16f"):
        S2 = dokter("SasakiR", (KX + 0.3, -2.6, 0), -0.15, kcm=0)
        a, b = _rg(_ada("16d", "16e", "16f")[0])
        pose(S2, a, dur=1, overshoot=0, tahan=False, spine=(0.3, 0, 0), shL=(-1.2, -0.3, 0), shR=(-1.2, 0.3, 0), elL=1.8, elR=1.8)
        pose(S2, a + 6, dur=10, spine=(0.75, 0, 0), hipL=(-1.3, 0, 0), hipR=(-0.3, 0, 0), knL=1.9, knR=1.6, tinggi=-0.18,
             shL=(-1.6, -0.4, 0), shR=(-1.6, 0.4, 0), elL=2.2, elR=2.2)
        lihat(S2, a + 6, yaw=0, pitch=0.6, dur=6)
        getar_kor = []
        if "16f" in SET_SHOTS:
            a3, b3 = _rg("16f")
            pose(S2, a3 + 8, dur=26, spine=(0.1, 0, 0), hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0, shL=(-0.2, -0.1, 0), shR=(-0.6, 0.2, 0),
                 elL=0.3, elR=1.4)
            lihat(S2, a3 + 30, yaw=-0.4, pitch=0.2, dur=12)
        tampak_shot(S2["root"], ("16d", "16f"))
        # kaca berhamburan saat 16d dibuka (pecahan beterbangan dari jendela)
        a, b = _rg("16d")
        for k in range(60):
            o = box(f"kaca_terbang{k}", (rr.uniform(0.03, 0.1), rr.uniform(0.03, 0.1), 0.004), (0, 0, 0), kaca_p, bevel=0)
            y = rr.choice(ys) + rr.uniform(-0.6, 0.6)
            PK._balistik(o, (JX + 0.1, y, rr.uniform(1.0, 2.5)), (rr.uniform(4, 9), rr.uniform(-1.5, 1.5), rr.uniform(-0.5, 2)), a, 40, lantai=0.005,
                         putar=Vector((rr.uniform(-20, 20), rr.uniform(-20, 20), rr.uniform(-20, 20))))
            tampak_shot(o, ["16d"])
        for k in range(30):                                                 # plester jatuh dari plafon
            o = sphere(f"plester_terbang{k}", rr.uniform(0.03, 0.1), (0, 0, 0), pl_m, scale=(1, 0.8, 0.4), seg=8)
            PK._balistik(o, (KX + rr.uniform(-1, 1), rr.uniform(-8, 4), 3.1), (rr.uniform(-0.5, 0.5), rr.uniform(-0.5, 0.5), 0), a + rr.randint(0, 30), 45,
                         lantai=0.03)
            tampak_shot(o, ["16d"])
        lk = lampu("kilat_sisa_16d", "AREA", 0, "#ffffff", (JX - 0.5, -3, 1.8), ukuran=4); arahkan(lk, (KX + 1.4, -3, 1))
        kunci(lk.data, "energy", [(a - 1, 0), (a, 40000), (a + 4, 30000), (a + 16, 0)])
    # ---- 16e: kacamata & botol pecah di lantai
    if _ada("16e"):
        gk = empty("kcm_lantai", (KX + 0.6, -1.9, 0.012)); gk.rotation_euler = (0.0, 0.25, 0.7)
        logam = mat("kacamata_rs", "#1e1e1c", metal=0.6, rough=0.3)
        for sx in (-1, 1):
            torus(f"kcm_lantai{sx}", 0.04, 0.006, (sx * 0.05, 0, 0), logam, parent=gk)
        rod("kcm_lantai_jembatan", (-0.012, 0, 0), (0.012, 0, 0), 0.003, logam, parent=gk)
        rod("kcm_lantai_tangkai", (0.074, 0, 0), (0.13, 0.06, 0), 0.003, logam, parent=gk)
        box("noda_botol", (0.004, 0.25, 0.32), (KX + 1.29, -1.2, 0.55), mat("noda_gelap", "#3a1414", rough=0.7), bevel=0)
        kb_ = mat("kaca_botol_pecah", "#5a2020", rough=0.1, spec=0.8)
        for k in range(10):
            o = box(f"botol_pecahan{k}", (rr.uniform(0.01, 0.03),) * 2 + (0.004,), (KX + 1.15 + rr.uniform(-0.12, 0.08), -1.2 + rr.uniform(-0.2, 0.2), 0.004), kb_, bevel=0)
            o.rotation_euler.z = rr.uniform(0, 3)
        sandal = mat("sandal_rs", "#5a4030", rough=0.7)
        box("sandal_lepas", (0.11, 0.26, 0.025), (KX + 0.3, -1.5, 0.013), sandal, rot=(0, 0, 0.4), bevel=0.01)
        for o in [gk] + [ob for ob in bpy.data.objects if ob.name.startswith(("botol_pecahan", "noda_botol", "sandal_lepas"))]:
            tampak_shot(o, ["16e", "16f"])
    # ---- 16g: lab gelap di balik pintu ujung
    if _ada("16g"):
        dl = mat("dinding_lab", "#9a9488", rough=0.9)
        for nm, sz, lc in (("lab_dinding_kiri", (0.2, 8, 3.3), (KX - 2.1, 21, 1.65)), ("lab_dinding_kanan", (0.2, 8, 3.3), (KX + 2.9, 21, 1.65)),
                           ("lab_dinding_blk", (5.2, 0.2, 3.3), (KX + 0.4, 25, 1.65)), ("lab_plafon", (5.2, 8, 0.1), (KX + 0.4, 21, 3.3))):
            tampak_shot(box(nm, sz, lc, dl, bevel=0), ["16g"])
        h = empty("engsel_lab", (KX - 0.1, 16.85, 1.1)); h.rotation_euler.z = -1.25
        box("pintu_lab", (1.0, 0.06, 2.2), (0.5, 0, 0), pintu, parent=h, bevel=0.01)
        box("papan_lab", (0.4, 0.02, 0.14), (KX + 0.9, 16.88, 2.4), mat("papan_lab_m", "#f2efe8"), bevel=0)
        lab = empty("lab", (KX + 0.4, 21, 0))
        box("lab_lantai", (5, 8, 0.05), (0, 0, 0), lantai, parent=lab, bevel=0)
        box("lab_meja", (2.6, 0.8, 0.9), (0.2, 1.5, 0.45), mat("meja_lab", "#2a2a2c", rough=0.5), parent=lab, bevel=0.02)
        for k in range(3):
            cyl(f"lab_tabung{k}", 0.03, 0.18, (-0.6 + k * 0.25, 1.4, 0.99), kaca_p, parent=lab, seg=10)
        G(box("lab_rak", (0.4, 2.2, 2.0), (-1.6, 1.0, 1.0), pintu, parent=lab, bevel=0.01), 0.003)
        o = box("lab_kursi_roboh", (0.4, 0.4, 0.05), (0.6, -0.8, 0.2), pintu, parent=lab, bevel=0.01); o.rotation_euler = (1.3, 0, 0.4)
        for k in range(12):
            o = box(f"lab_kertas{k}", (0.21, 0.29, 0.002), (rr.uniform(-1.5, 1.5), rr.uniform(-1.5, 1.5), 0.03), kertas, parent=lab, bevel=0)
            o.rotation_euler.z = rr.uniform(0, 3)
        lj = lampu("lab_cahaya_jendela", "AREA", 0, "#c8b8a0", (KX + 2.6, 22.5, 2.2), ukuran=1.2); arahkan(lj, (KX, 20, 0.6))
        per_shot(lj.data, "energy", {"16g": 120.0}, 0.0)
        lu = lampu("ujung_kor_16g", "AREA", 0, "#d8c8b0", (KX, 14.0, 3.0), ukuran=2.0); arahkan(lu, (KX + 0.3, 16.5, 0.8))
        per_shot(lu.data, "energy", {"16g": 150.0}, 0.0)
        kbl = kabut("debu_lab", (5, 8, 3), (KX + 0.4, 21, 1.5), kepadatan=0.08, warna="#b8a888", anis=0.4)
        for o in (lab, h, kbl): tampak_shot(o, ["16g"])
    # ---- 18h/18i: lorong penuh orang berbaring, lilin, Sasaki berkacamata pinjaman
    if _ada("18h", "18i", "18j"):
        nyala = mat("nyala_lilin", "#000000", emit="#ffb050", strength=30); lilin_m = mat("lilin_rs", "#efe6d0", rough=0.5)
        baring = empty("baring_kor", (0, 0, 0))
        for k in range(30):
            sisi = k % 2; y = -14 + (k // 2) * 1.9 + rr.uniform(-0.2, 0.2)
            x = KX + (-0.75 if sisi == 0 else 0.8) + rr.uniform(-0.05, 0.05)
            if -1.6 < y < 0.6 and sisi == 1: continue                      # ruang kerja Sasaki (18i)
            o = berbaring(f"kor_baring{k}", (x, y, 0), rr.uniform(-0.08, 0.08), rr); o.parent = baring
            o.rotation_euler.z += math.pi / 2
        tampak_shot(baring, MALAM_K)
        LL = []
        for k, (x, y) in enumerate(((KX + 1.1, -9), (KX - 1.0, -4), (KX + 1.1, -0.2), (KX - 1.0, 4), (KX + 1.1, 9), (KX + 1.05, 0.7))):
            c = cyl(f"lilin_k{k}", 0.025, 0.14, (x, y, 0.07), lilin_m, seg=10); f_ = sphere(f"nyala_k{k}", 0.018, (x, y, 0.17), nyala, scale=(1, 1, 1.8), seg=8)
            l_ = lampu(f"lampu_lilin_k{k}", "POINT", 0, "#ffa040", (x, y, 0.32), ukuran=0.05)
            per_shot(l_.data, "energy", {n: 10.0 for n in MALAM_K}, 0.0); l_.data.color = lin("#ffc890")
            for o in (c, f_): tampak_shot(o, MALAM_K)
        S3 = dokter("SasakiM", (KX + 0.35, -0.5, 0), math.pi / 2 + 0.35, kcm=1.5)
        pose(S3, 1, dur=1, overshoot=0, tahan=False, spine=(0.3, 0, 0), hipL=(-1.4, 0, 0), hipR=(-0.4, 0, 0), knL=2.0, knR=1.4, tinggi=-0.42,
             shL=(-1.1, -0.2, 0), shR=(-1.0, 0.2, 0), elL=0.6, elR=0.9)
        P0 = berbaring("pasien_sasaki", (KX + 0.85, -0.5, 0), math.pi / 2 + 0.05, rr, kain=KAIN[0])
        f_s = RANGE["18i"][0] if "18i" in SET_SHOTS else 1
        for k in range(0, 300, 40):                                         # tangan bekerja (balut, periksa)
            pose(S3, f_s + k, dur=14, shR=(-1.0 - 0.25 * (k % 80 == 0), 0.2, 0), elR=0.9 + 0.4 * (k % 80 == 0), shL=(-1.1, -0.2 + 0.15 * (k % 80 != 0), 0))
        tampak_shot(S3["root"], MALAM_K); tampak_shot(P0, MALAM_K)
        lw = lampu("lilin_wajah_18i", "POINT", 0, "#ffc890", (KX + 0.75, -1.15, 0.45), ukuran=0.05)
        per_shot(lw.data, "energy", {"18i": 6.0}, 0.0)
        c_ = cyl("lilin_wajah_c", 0.025, 0.14, (KX + 0.75, -1.15, 0.07), lilin_m, seg=10); f_ = sphere("nyala_wajah", 0.018, (KX + 0.75, -1.15, 0.17), nyala, scale=(1, 1, 1.8), seg=8)
        for o in (c_, f_): tampak_shot(o, MALAM_K)
        # 18j: jam dinding bundar, jarum berputar cepat
        jm = empty("jam_rs", (KX + 1.28, 3.6, 2.2)); jm.rotation_euler.z = -math.pi / 2
        cyl("jam_rs_bingkai", 0.24, 0.05, (0, 0, 0), mat("bingkai_jam_rs", "#3a2a1e", rough=0.4), rot=(math.pi / 2, 0, 0), parent=jm, seg=40)
        cyl("jam_rs_muka", 0.21, 0.01, (0, -0.03, 0), mat("muka_jam_rs", "#ece6d4", rough=0.6), rot=(math.pi / 2, 0, 0), parent=jm, seg=40)
        for k in range(12):
            a_ = k / 12 * 2 * math.pi
            box(f"jam_rs_tanda{k}", (0.012, 0.004, 0.035), (0.175 * math.sin(a_), -0.037, 0.175 * math.cos(a_)), mat("hitam_jam", "#1a1a1a"), rot=(0, -a_, 0),
                parent=jm, bevel=0)
        hm = mat("jarum_jam_rs", "#141414")
        jp = empty("jarum_panjang", (0, -0.042, 0), jm); jk = empty("jarum_pendek", (0, -0.045, 0), jm)
        box("jarum_p", (0.01, 0.003, 0.16), (0, 0, 0.07), hm, parent=jp, bevel=0); box("jarum_k", (0.016, 0.003, 0.1), (0, 0, 0.045), hm, parent=jk, bevel=0)
        if "18j" in SET_SHOTS:
            a, b = _rg("18j"); putar = 19 * 2 * math.pi * 0.25            # 19 jam dipadatkan: jarum panjang berputar ±5 kali
            kunci(jp, "rotation_euler", [(a, (0, -0.8, 0)), (b, (0, -0.8 + putar * 1.0, 0))], "LINEAR")
            kunci(jk, "rotation_euler", [(a, (0, 1.2, 0)), (b, (0, 1.2 + putar / 12, 0))], "LINEAR")
        tampak_shot(jm, MALAM_K)


# ==================================================================== kamera
def kamera_rs():
    cam("14k", (1.6, -24, 1.1), (0.5, 0, 2.6), 28, keys_loc=[(1.0, (1.4, -20.5, 1.15))], goyang=0.0015)
    if "14l" in SET_SHOTS:
        c, r, t = cam("14l", (0.9, 11.5, 1.65), (0.3, 19, 1.9), 35, keys_loc=[(1.0, (0.7, 15.6, 2.0))], keys_tgt=[(1.0, (0.3, 21, 2.2))], goyang=0.0015)
    cam("14m", (-6, 4, 1.4), (0, 20, 12), 28, keys_tgt=[(1.0, (2, 60, 80))], goyang=0.001)
    cam("18g", (0.5, -24, 2.6), (0, 10, 2.4), 28, keys_loc=[(1.0, (0.4, -21, 2.5))], goyang=0.0015)
    cam("16a", (KX + 0.9, -16.4, 1.55), (KX - 0.1, 8, 1.4), 28, keys_loc=[(1.0, (KX + 0.85, -14.4, 1.55))], goyang=0.0012)
    if "16b" in SET_SHOTS:
        a, b = _rg("16b")
        n = RANGE["16c"][1] - 14 - a if "16c" in SET_SHOTS else 300
        y0 = -3 - n / 30 * 0.95; y1 = y0 + (b - a) / 30 * 0.95
        cam("16b", (KX + 0.95, y0 + 2.6, 1.45), (KX + 0.25, y0, 1.15), 35, keys_loc=[(1.0, (KX + 0.95, y1 + 2.6, 1.45))],
            keys_tgt=[(1.0, (KX + 0.25, y1, 1.15))], goyang=0.0015)
    if "16c" in SET_SHOTS:
        a, b = _rg("16c"); fk = b - 14
        ya = -3 - (fk - a) / 30 * 0.95
        cam("16c", (KX + 1.1, ya - 2.0, 0.35), (KX + 0.1, ya + 0.6, 0.6), 35, keys_loc=[(1.0, (KX + 1.1, -3.8, 0.35))], keys_tgt=[(1.0, (KX - 0.6, -2.4, 0.9))],
            goyang=0.0012)
    c = cam("16d", (KX + 0.7, 1.2, 0.75), (KX + 0.25, -2.6, 0.6), 28, goyang=0.002)[0]
    if c:
        a, b = _rg("16d"); getar(c, a, kuat=0.05, lama=18); getar(c, a + 26, kuat=0.02, lama=10)
    cam("16e", (KX + 0.95, -2.5, 0.5), (KX + 0.7, -1.8, 0.0), 40, keys_loc=[(1.0, (KX + 1.0, -2.35, 0.48))], keys_tgt=[(1.0, (KX + 0.85, -1.55, 0.05))], goyang=0.001)
    cam("16f", (KX - 0.6, -5.8, 0.8), (KX + 0.3, -2.6, 1.0), 35, goyang=0.0012)
    cam("16g", (KX + 0.3, 12.5, 1.5), (KX + 0.4, 17, 1.2), 40, keys_loc=[(1.0, (KX + 0.35, 13.6, 1.5))], goyang=0.001)
    cam("18h", (KX + 1.05, -15.5, 2.7), (KX, -4, 0.2), 24, keys_loc=[(1.0, (KX - 0.9, -15.5, 2.7))], goyang=0.001)
    cam("18i", (KX + 1.15, -2.2, 0.72), (KX + 0.3, -0.5, 0.75), 35, keys_loc=[(1.0, (KX + 1.12, -1.9, 0.75))], goyang=0.0012)
    if "18j" in SET_SHOTS:
        fk = empty("fokus_jam", (KX + 1.25, 3.6, 2.2))
        cam("18j", (KX - 0.7, 2.7, 1.9), (KX + 1.25, 3.6, 2.2), 50, dof=(fk, 2.0), goyang=0.0008)
    cam("18k", (7.6, 41.6, 0.8), (11, 38, 0.2), 35, goyang=0.001)
    cam("18l", (13.6, 42.6, 1.6), (9, 36, 1.2), 35, keys_loc=[(1.0, (11.6, 40.2, 1.6))], keys_tgt=[(1.0, (8, 34, 1.4))], goyang=0.0015)
    for o in bpy.data.objects:
        if o.type == "CAMERA" and o.name[1:] in ("14m", "18g"): o.data.clip_end = 2000
