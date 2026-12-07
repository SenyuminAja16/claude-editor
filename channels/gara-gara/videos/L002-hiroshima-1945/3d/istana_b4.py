"""ISTANA babak 4 — rapat istana 9–10 Agustus & malam kudeta 14–15 Agustus 1945. Dipanggil dari set_ISTANA.bangun().
BUNKER (BX, 0): ruang beton bawah tanah, meja panjang sepanjang X; menteri berjas di sisi −Y, perwira di sisi +Y, Kaisar (siluet) di ujung +X.
  21a lebar dorong · 21b dua kubu (menyusur meja) · 21c PM tua berdiri & membungkuk ke ujung meja · 21d Kaisar siluet jauh, semua menunduk.
REKAM (BX, RY): 21e mikrofon tua & piringan rekaman berputar.
LORONG (BX, LY): 21f perwira bersenjata bersenter menggeledah lemari · 21g kotak lak hitam di balik tumpukan kertas (ruang kecil)
  · 21h dari dalam ruang kecil: sorot senter lewat di celah pintu lalu menjauh.
LUAR (QX, 0): 21i fajar di atas tembok batu istana & parit.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import ruang40 as R4

BX = 100.0
RY = 30.0
LY = 60.0
QX = 600.0
MH = 0.76


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def bangun4():
    if _ada("21a", "21b", "21c", "21d"): bunker()
    if _ada("21e"): rekam()
    if _ada("21f", "21g", "21h"): lorong()
    if _ada("21i"): luar()


def _duduk(P, **k):
    d = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.17, spine=(0.05, 0, 0),
             shR=(-0.95, 0.1, 0), elR=0.75, shL=(-0.95, -0.1, 0), elL=0.75)
    d.update(k)
    pose(P, 1, dur=1, overshoot=0, tahan=False, **d)


# ==================================================================== BUNKER
def bunker():
    rr = random.Random(21)
    R4.ruang("bunker", 14.0, 8.0, 3.0, dinding="#8a8478", panel="#3a3028", lantai="#3a3430", plafon="#6e6a64", pusat=(BX, 0))
    beton = mat_textured("beton_bunker", "#7a756c", "#6a655c", "noise", 6, rough=0.9)
    for k in range(4):                                                    # tiang beton (latar depan)
        for sy in (-1, 1):
            G(box(f"tiang_bunker{k}{sy}", (0.5, 0.5, 3.0), (BX - 5.4 + k * 3.6, sy * 3.5 + 0.1, 1.5), beton, bevel=0.02), 0.004)
    for k in range(5):                                                    # balok plafon
        box(f"balok_bunker{k}", (0.4, 8, 0.35), (BX - 6 + k * 3, 0, 2.82), beton, bevel=0.01)
    # meja panjang berkain gelap + map & cangkir
    kain = mat_textured("kain_meja_bunker", "#2e2a26", "#24201c", "cloth", 20, rough=0.85)
    box("meja_panjang", (7.6, 1.4, 0.05), (BX, 0.5, MH - 0.025), kain, bevel=0.01)
    box("meja_panjang_rok", (7.6, 1.4, 0.55), (BX, 0.5, MH - 0.3), kain, bevel=0.01)
    xs = [BX - 3.0 + k * 1.2 for k in range(5)]
    for k, x in enumerate(xs):
        for sy, yy in ((-1, -0.7), (1, 1.7)):
            R4.kursi(f"kursi_b{k}{sy}", (x, yy, 0), rz=(math.pi if sy < 0 else 0.0), kulit="#3a2a20", tinggi_sandar=0.9)
            R4.berkas(f"berkas_b{k}{sy}", (x + 0.15, 0.5 + sy * 0.38, MH), n=2, tali=False, gambar="dokumen1.png")
    R4.kursi("kursi_kaisar", (BX + 4.35, 0.5, 0), rz=-math.pi / 2, kulit="#2a2018", tinggi_sandar=1.2)
    # sekat lipat emas di belakang Kaisar + lampu di belakangnya (membuat siluet)
    emas = mat("byobu_emas", "#b8944a", rough=0.4, metal=0.3, emit="#c8a050", strength=0.25)
    for k in range(4):
        box(f"byobu{k}", (0.03, 0.7, 1.7), (BX + 5.6 + (k % 2) * 0.12, -0.55 + k * 0.7, 0.85), emas, rot=(0, 0, (0.25 if k % 2 else -0.25)), bevel=0)
    bl = lampu("lampu_belakang_kaisar", "AREA", 900, "#ffd8a0", (BX + 5.35, 0.5, 1.6), ukuran=1.2); arahkan(bl, (BX + 3.5, 0.5, 1.1))
    for k in range(3):
        R4.lampu_gantung(f"lampu_bunker{k}", (BX - 2.5 + k * 2.5, 0.5, 2.3), energi=160, lengan=4, r=0.3)
    isi = lampu("isi_bunker", "AREA", 500, "#ffe0b8", (BX - 2, -3.2, 2.6), ukuran=4); arahkan(isi, (BX, 0.5, 0.9))
    # menteri berjas (−Y) & perwira berseragam (+Y)
    menteri, perwira = [], []
    for k, x in enumerate(xs):
        if k == 1:
            continue                                                      # kursi PM (diisi PM)
        P = T(f"Menteri{k}", (x, -0.6, 0.3), 0.0 + math.pi, kulit="#d0a880", baju=("#26282e", "#2e2c2a", "#22242a")[k % 3], celana="#1e1e22",
              rambut=("#2a2622", "#8a8884", "#4a4642")[k % 3])
        _duduk(P); menteri.append(P)
        Q = Z.tentara(f"PerwiraR{k}", (x, 1.54, 0.3), 0.0, negara="jp", senjata=False)
        _duduk(Q); perwira.append(Q)
    Q = Z.tentara("PerwiraR1", (xs[1], 1.54, 0.3), 0.0, negara="jp", senjata=False); _duduk(Q); perwira.append(Q)
    PM = T("PerdanaMenteri", (xs[1], -0.6, 0.3), math.pi, kulit="#d0a880", baju="#22242a", celana="#1e1e22", rambut="#8a8884")
    _duduk(PM)
    # Kaisar: sosok gelap duduk di ujung, membelakangi lampu (siluet)
    K = T("SosokKaisar", (BX + 4.26, 0.5, 0.3), -math.pi / 2, kulit="#3a3430", baju="#121214", celana="#121214", rambut="#0a0a0a")
    _duduk(K, spine=(0.0, 0, 0))
    gelap = mat("siluet_kaisar", "#0e0c0c", rough=0.9)
    for o in bpy.data.objects:                                            # siluet: mata/alis/mulut digelapkan (tanpa wajah)
        if o.name.startswith("SosokKaisar_") and o.type == "MESH" and any(t in o.name for t in ("sklera", "pupil", "kilau", "bulu", "alis", "mulut", "kelopak")):
            for sl in o.material_slots:
                sl.link = "OBJECT"; sl.material = gelap
    tampak_shot(K["root"], ("21a", "21c", "21d"))
    # 21b: dua kubu saling menatap
    if "21b" in SET_SHOTS:
        a, b = _rg("21b")
        for P in menteri: lihat(P, a + 4, yaw=0.0, pitch=0.05, dur=10)
        for Q in perwira: lihat(Q, a + 8, yaw=0.0, pitch=0.05, dur=10)
        pose(perwira[2], a + 30, dur=12, shR=(-1.5, 0.2, 0), elR=0.3, spine=(0.35, 0, 0))           # perwira condong, tangan di meja
    # 21c: PM berdiri, berbalik ke ujung meja, membungkuk dalam
    if "21c" in SET_SHOTS:
        a, b = _rg("21c")
        fs = a + 30
        kunci(PM["root"], "location", [(fs, (xs[1], -0.6, 0.3)), (fs + 20, (xs[1], -1.45, 0.0))])
        kb_ = bpy.data.objects["kursi_b1-1"]                             # kursi PM didorong mundur saat ia berdiri
        kunci(kb_, "location", [(fs - 2, tuple(kb_.location)), (fs + 12, (kb_.location.x - 0.4, -2.0, 0.0))])
        kunci(kb_, "rotation_euler", [(fs - 2, tuple(kb_.rotation_euler)), (fs + 12, (0, 0, math.pi - 0.3))])
        pose(PM, fs, dur=20, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0, spine=(0.05, 0, 0), shR=(-0.1, 0.1, 0), elR=0.1,
             shL=(-0.1, -0.1, 0), elL=0.1)
        kunci(PM["root"], "rotation_euler", [(fs + 22, (0, 0, math.pi)), (fs + 36, (0, 0, math.pi / 2))])
        pose(PM, fs + 50, dur=26, spine=(0.95, 0, 0), shR=(0.1, 0.1, 0), shL=(0.1, -0.1, 0))
        lihat(PM, fs + 50, yaw=0.0, pitch=0.5, dur=20)
        for P in menteri + perwira: lihat(P, fs + 10, yaw=0.0, pitch=0.0, dur=14)
    # 21d: semua menunduk ke arah Kaisar
    if "21d" in SET_SHOTS:
        a, b = _rg("21d")
        pindah(PM, a, (xs[1], -1.45, 0.0), rotz=math.pi / 2)
        seketika(PM, a, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0, spine=(0.95, 0, 0), shR=(0.1, 0.1, 0), shL=(0.1, -0.1, 0))
        for k, P in enumerate(menteri + perwira):
            pose(P, a + 20 + k * 4, dur=20, spine=(0.3, 0, 0), shR=(-0.6, 0.1, 0), elR=1.5, shL=(-0.6, -0.1, 0), elL=1.5)
            lihat(P, a + 20 + k * 4, yaw=0.0, pitch=0.6, dur=18)
    # ---- kamera
    cam("21a", (BX - 6.4, -1.8, 2.15), (BX + 2.5, 0.5, 0.9), 28, keys_loc=[(1.0, (BX - 5.7, -1.6, 2.1))], goyang=0.0012)
    cam("21b", (BX - 3.2, -2.3, 1.35), (BX - 1.0, 0.5, 1.15), 35, keys_loc=[(1.0, (BX - 0.4, -2.3, 1.35))], keys_tgt=[(1.0, (BX + 1.6, 0.5, 1.15))], goyang=0.0012)
    cam("21c", (xs[1] - 1.0, -3.0, 1.3), (xs[1] + 0.4, -1.3, 1.05), 32, goyang=0.0008)
    kpm = lampu("kunci_pm", "AREA", 0, "#ffe0b8", (xs[1] + 1.2, -2.6, 2.2), ukuran=1.0); arahkan(kpm, (xs[1], -1.05, 1.2))
    per_shot(kpm.data, "energy", {"21c": 120.0}, 0.0)
    cam("21d", (BX - 6.4, 0.5, 1.85), (BX + 4.35, 0.5, 1.15), 50, goyang=0.0006)
    for n in ("21a", "21b", "21c", "21d"):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 60


# ==================================================================== REKAM
def rekam():
    a, b = _rg("21e")
    R4.ruang("rekam", 5.0, 4.0, 2.8, dinding="#c8bca4", panel="#4a3424", pusat=(BX, RY))
    kayu = mat_textured("kayu_rekam", "#4a3020", "#2e1c10", "wood", 4, rough=0.45)
    G(box("meja_rekam", (1.6, 0.8, 0.05), (BX, RY + 0.6, MH), kayu, bevel=0.01), 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"kaki_rekam{sx}{sy}", 0.03, MH, (BX + sx * 0.72, RY + 0.6 + sy * 0.32, MH / 2), kayu, seg=8)
    logam = mat("logam_mik", "#9a9890", metal=0.9, rough=0.3)
    hitam = mat("bakelit_rekam", "#141414", rough=0.3)
    # mikrofon tua berdiri di depan (kotak berkisi di dalam cincin pegas)
    mk = empty("mik_tua", (BX - 0.25, RY + 0.1, 0))
    cyl("mik_dasar", 0.14, 0.03, (0, 0, 0.015), hitam, parent=mk, seg=24)
    rod("mik_tiang", (0, 0, 0.03), (0, 0, 1.35), 0.012, logam, parent=mk)
    torus("mik_cincin", 0.11, 0.008, (0, 0, 1.45), logam, rot=(math.pi / 2, 0, 0), parent=mk, seg=32)
    G(box("mik_kepala", (0.09, 0.05, 0.12), (0, 0, 1.45), logam, parent=mk, bevel=0.015), 0.002)
    for k in range(5):
        box(f"mik_kisi{k}", (0.07, 0.002, 0.004), (0, -0.026, 1.41 + k * 0.02), hitam, parent=mk, bevel=0)
    for k in range(4):
        rod(f"mik_pegas{k}", (math.cos(k * 1.57) * 0.05, 0, 1.45 + math.sin(k * 1.57) * 0.06), (math.cos(k * 1.57) * 0.11, 0, 1.45 + math.sin(k * 1.57) * 0.11),
            0.002, logam, parent=mk)
    # mesin rekam piringan: kotak kayu, piringan hitam berputar, lengan pemotong
    G(box("mesin_rekam", (0.6, 0.5, 0.2), (BX + 0.35, RY + 0.6, MH + 0.1), kayu, bevel=0.01), 0.003)
    pir = empty("piringan_poros", (BX + 0.35, RY + 0.6, MH + 0.205))
    cyl("piringan_rekam", 0.2, 0.006, (0, 0, 0.003), mat("piringan_m", "#101010", rough=0.15, spec=0.8), parent=pir, seg=48)
    cyl("piringan_label", 0.06, 0.007, (0, 0, 0.004), mat("label_piringan", "#a8302a", rough=0.6), parent=pir, seg=24)
    box("piringan_tanda", (0.05, 0.01, 0.001), (0.03, 0, 0.0075), mat("tanda_putih", "#e8e0d0"), parent=pir, bevel=0)
    kunci(pir, "rotation_euler", [(a - 5, (0, 0, 0)), (b + 5, (0, 0, -(b - a + 10) / 30 * 2 * math.pi * 78 / 60))], "LINEAR")
    rod("lengan_rekam", (BX + 0.58, RY + 0.78, MH + 0.24), (BX + 0.42, RY + 0.6, MH + 0.215), 0.006, logam)
    lampu_m = R4.lampu_meja("lampu_rekam", (BX - 0.6, RY + 0.85, MH), energi=30)
    for k in range(3):
        G(box(f"kotak_alat{k}", (0.35, 0.3, 0.25), (BX - 2.0 + k * 0.4, RY + 1.7, 0.125), mat("alat_abu", "#4a4a44", rough=0.6), bevel=0.01), 0.002)
        cyl(f"kenop_alat{k}", 0.025, 0.02, (BX - 2.0 + k * 0.4, RY + 1.54, 0.18), hitam, rot=(math.pi / 2, 0, 0), seg=12)
    isi = lampu("isi_rekam", "AREA", 300, "#ffe0b8", (BX, RY - 1.5, 2.4), ukuran=2); arahkan(isi, (BX, RY + 0.6, 0.9))
    fk = empty("fokus_rekam", (BX - 0.25, RY + 0.1, 1.45))
    cam("21e", (BX + 0.95, RY - 0.85, 1.35), (BX - 0.05, RY + 0.4, 1.2), 45, keys_loc=[(1.0, (BX + 0.75, RY - 0.6, 1.3))], dof=(fk, 2.4), goyang=0.0008)
    c = bpy.data.objects.get("K21e")
    if c: c.data.clip_end = 40


# ==================================================================== LORONG
def lorong():
    rr = random.Random(22)
    W, D = 3.0, 18.0
    R4.ruang("lorong_ist", W, D, 3.0, dinding="#b8ac94", panel="#3a2818", pusat=(BX, LY))
    for nm in ("dinding", "wainscot", "listkursi", "listplafon", "plint"):     # dinding kanan dibuat ulang dengan bukaan pintu
        o = bpy.data.objects.get(f"lorong_ist_{nm}_kanan")
        if o: o.location.z -= 500; o.hide_render = True; o.hide_viewport = True      # (dihapus merusak daftar garis)
    pl_l = mat("plester_lorong", "#b8ac94", rough=0.9)
    y0, y1 = LY - D / 2 - 6, LY + D / 2
    for nm, ya, yb in (("a", y0, LY + 2.05), ("b", LY + 3.91, y1)):
        box(f"lorong_kanan_{nm}", (0.2, yb - ya, 3.0), (BX + W / 2, (ya + yb) / 2, 1.5), pl_l, bevel=0)
    kayu = mat_textured("kayu_lorong", "#4a3020", "#2e1c10", "wood", 4, rough=0.5)
    for k in range(5):                                                    # lemari berlaci di kedua sisi
        for sx in (-1, 1):
            y = LY - 6 + k * 3.2
            if k == 3 and sx == 1: continue                               # di depan pintu ruang kecil
            G(box(f"lemari_lr{k}{sx}", (0.5, 1.4, 1.6), (BX + sx * (W / 2 - 0.35), y, 0.8), kayu, bevel=0.01), 0.003)
            for q in range(4):
                box(f"laci_lr{k}{sx}{q}", (0.02, 1.2, 0.3), (BX + sx * (W / 2 - 0.61), y, 0.25 + q * 0.36), kayu, bevel=0.005)
    # laci yang ditarik & kertas berserak (21f)
    kertas = mat("kertas_lorong", "#e8e0cc", rough=0.9)
    for k in range(30):
        o = box(f"kertas_lr{k}", (0.21, 0.29, 0.002), (BX + rr.uniform(-1.0, 1.0), LY - 6 + rr.uniform(0, 12), 0.004), kertas, bevel=0)
        o.rotation_euler.z = rr.uniform(0, 3)
    laci = box("laci_ditarik", (0.5, 1.2, 0.3), (BX - W / 2 + 0.85, LY - 2.8, 0.97), kayu, bevel=0.005)
    # ruang kecil di ujung +X dari lorong: pintu bercelah di dinding kanan (x = BX + W/2), ruang di belakangnya
    SX = BX + W / 2 + 2.0
    plester = mat("plester_kecil", "#9a907c", rough=0.9)
    box("rk_lantai", (4, 4, 0.1), (SX, LY + 3, -0.05), mat("tatami_rk", "#8a7a52", rough=0.9), bevel=0)
    box("rk_plafon", (4, 4, 0.1), (SX, LY + 3, 2.6), plester, bevel=0)
    box("rk_blk", (4, 0.2, 2.6), (SX, LY + 5, 1.3), plester, bevel=0)
    box("rk_dpn", (4, 0.2, 2.6), (SX, LY + 1, 1.3), plester, bevel=0)
    box("rk_kanan", (0.2, 4, 2.6), (SX + 2, LY + 3, 1.3), plester, bevel=0)
    # pintu geser bercelah di dinding lorong (x = BX + W/2) pada y LY+3
    pintu = mat("pintu_rk", "#7a5a3c", rough=0.6)
    box("rk_pintu_a", (0.06, 0.9, 2.0), (BX + W / 2 + 0.02, LY + 2.5, 1.0), pintu, bevel=0.005)
    box("rk_pintu_b", (0.06, 0.9, 2.0), (BX + W / 2 + 0.02, LY + 3.52, 1.0), pintu, bevel=0.005)          # celah 6 cm
    box("rk_ambang", (0.2, 2.0, 0.6), (BX + W / 2 + 0.02, LY + 3, 2.3), plester, bevel=0)
    # tumpukan kertas & kotak lak hitam tersembunyi di baliknya
    rak = mat_textured("rak_rk", "#5a4430", "#3a2a1a", "wood", 4)
    G(box("rk_rak", (0.5, 1.6, 1.4), (SX + 1.6, LY + 3.4, 0.7), rak, bevel=0.01), 0.003)
    for k in range(9):
        G(box(f"rk_tumpuk{k}", (0.32, 0.42, rr.uniform(0.15, 0.3)), (SX + 0.6 + (k % 3) * 0.36, LY + 2.6 + (k // 3) * 0.48, 0.1 + rr.uniform(0, 0.05)),
              kertas, rot=(0, 0, rr.uniform(-0.1, 0.1)), bevel=0.005), 0.002)
    lak = mat("lak_hitam", "#0c0a0a", rough=0.12, spec=0.9)
    G(box("kotak_lak", (0.42, 0.32, 0.16), (SX + 0.2, LY + 3.8, 0.08), lak, bevel=0.015), 0.002)
    G(box("kotak_lak_tutup", (0.44, 0.34, 0.03), (SX + 0.2, LY + 3.8, 0.17), lak, bevel=0.01), 0.002)
    for sx in (-1, 1):
        box(f"kotak_lak_tali{sx}", (0.015, 0.36, 0.2), (SX + 0.2 + sx * 0.1, LY + 3.8, 0.09), mat("tali_ungu", "#5a2a5a", rough=0.7), bevel=0)
    for k in range(4):                                                    # kertas menutup sebagian kotak
        o = box(f"rk_kertas_tutup{k}", (0.25, 0.32, 0.03), (SX + 0.3 + k * 0.07, LY + 3.62 + rr.uniform(-0.05, 0.05), 0.2 + k * 0.03), kertas, bevel=0.003)
        o.rotation_euler = (rr.uniform(-0.15, 0.15), rr.uniform(-0.2, 0.2), rr.uniform(-0.3, 0.3))
    garis = lampu("celah_cahaya", "SPOT", 0, "#c8d4ff", (BX + W / 2 + 0.1, LY + 3.0, 1.3), ukuran=0.02); arahkan(garis, (SX + 0.2, LY + 3.8, 0.1))
    garis.data.spot_size = 0.25; garis.data.spot_blend = 0.5
    per_shot(garis.data, "energy", {"21g": 250.0, "21h": 0.0}, 0.0)
    rk_isi = lampu("rk_isi", "AREA", 0, "#8a9ac0", (SX, LY + 3, 2.4), ukuran=2); arahkan(rk_isi, (SX, LY + 3, 0))
    per_shot(rk_isi.data, "energy", {"21g": 70.0, "21h": 150.0}, 0.0)
    # ---- perwira bersenjata bersenter (21f) & senter yang lewat (21h)
    pr = []
    for k in range(3):
        Q = Z.tentara(f"PerwiraKudeta{k}", (BX + 0.15 + (k % 2) * 0.25, LY - 8 + k * 0.9, 0), math.pi, negara="jp", senjata=True)
        pr.append(Q)
        tampak_shot(Q["root"], ["21f"])
    senter_m = mat("senter_logam", "#3a3a36", metal=0.7, rough=0.4)
    for k, Q in enumerate(pr):
        s = empty(f"senter{k}", (0, 0, 0))
        cyl(f"senter_badan{k}", 0.03, 0.2, (0, 0, 0), senter_m, rot=(math.pi / 2, 0, 0), parent=s, seg=12)
        sp = lampu(f"senter_sorot{k}", "SPOT", 2500, "#e8f0ff", (0, 0.11, 0), ukuran=0.03, parent=s)
        sp.data.spot_size = 0.45; sp.data.spot_blend = 0.4; sp.rotation_euler = (-math.pi / 2, 0, 0)       # −Z lampu → +Y
        pose(Q, 1, dur=1, overshoot=0, tahan=False, shL=(-1.3, -0.1, 0), elL=0.3)
        scn.frame_set(1); bpy.context.view_layer.update(); pegang(Q, "L", s, dz=0.0)
        s.rotation_euler = (0.25, 0, rr.uniform(-0.3, 0.3))
        tampak_shot(s, ["21f"])
    if "21f" in SET_SHOTS:
        a, b = _rg("21f")
        for k, Q in enumerate(pr):
            x0 = BX + 0.15 + (k % 2) * 0.25
            jalan(Q, a - 10, b + 10, (x0, LY - 8 + k * 0.9, 0), (x0, LY - 1 + k * 0.9, 0), langkah=12, rotz=math.pi)
        kunci(laci, "location", [(a + 40, (BX - W / 2 + 0.85, LY - 2.8, 0.97)), (a + 50, (BX - W / 2 + 1.0, LY - 2.8, 0.97))])
    sorot = lampu("senter_lewat", "SPOT", 0, "#e8f0ff", (BX - 0.6, LY - 2, 1.3), ukuran=0.03)
    sorot.data.spot_size = 0.5; sorot.data.spot_blend = 0.3
    if "21h" in SET_SHOTS:
        a, b = _rg("21h")
        kunci(sorot.data, "energy", [(a - 1, 0.0), (a, 30000.0), (b, 30000.0), (b + 1, 0.0)], "CONSTANT")
        pend = lampu("senter_pendar", "AREA", 0, "#e8f0ff", (BX + 0.9, LY + 0.5, 1.0), ukuran=0.4); arahkan(pend, (BX + 1.6, LY + 3.0, 0.8))
        kunci(pend.data, "energy", [(a - 1, 0.0), (a, 400.0), (b, 400.0), (b + 1, 0.0)], "CONSTANT")
        kunci(pend, "location", [(a, (BX + 0.9, LY + 0.5, 1.0)), (a + int((b - a) * 0.5), (BX + 0.9, LY + 3.0, 1.0)), (b, (BX + 0.9, LY + 6.0, 1.0))])
        kunci(sorot, "location", [(a, (BX - 0.6, LY + 0.5, 1.3)), (a + int((b - a) * 0.5), (BX - 0.6, LY + 3.0, 1.3)), (b, (BX - 0.6, LY + 7.0, 1.3))])
        for f, tgt in ((a, (BX + 2.4, LY + 4.6, 0.0)), (a + int((b - a) * 0.5), (BX + 2.4, LY + 2.95, 0.0)), (b, (BX + 2.4, LY + 0.8, 0.0))):
            scn.frame_set(f); bpy.context.view_layer.update(); arahkan(sorot, tgt); sorot.keyframe_insert("rotation_euler", frame=f)
    # cahaya lorong: bulan dari jendela tinggi, sangat redup
    bl = lampu("bulan_lorong", "AREA", 600, "#9aaad0", (BX, LY, 2.8), ukuran=6); arahkan(bl, (BX, LY, 0))
    # ---- kamera
    c = cam("21f", (BX + 0.6, LY + 1.8, 0.7), (BX - 0.2, LY - 5, 1.3), 32, keys_loc=[(1.0, (BX + 0.6, LY + 3.2, 0.7))], goyang=0.0018)[0]
    fk = empty("fokus_lak", (SX + 0.2, LY + 3.8, 0.12))
    cam("21g", (SX - 0.95, LY + 2.45, 0.6), (SX + 0.2, LY + 3.75, 0.12), 50, keys_loc=[(1.0, (SX - 0.75, LY + 2.7, 0.55))], dof=(fk, 2.4), goyang=0.0008)
    cam("21h", (SX + 1.4, LY + 2.4, 1.0), (BX + W / 2, LY + 3.0, 0.55), 28, goyang=0.0006)
    for n in ("21f", "21g", "21h"):
        k_ = bpy.data.objects.get("K" + n)
        if k_: k_.data.clip_end = 60


# ==================================================================== LUAR 21i fajar
def luar():
    rr = random.Random(23)
    batu = mat_textured("batu_istana", "#a49e92", "#8c867a", "noise", 3, rough=0.9)
    air = mat("parit_istana", "#3a4a52", rough=0.08, spec=0.8)
    box("parit_air", (900, 60, 1), (QX, 30, -1.3), air, bevel=0)
    box("parit_tepi_dekat", (900, 40, 2), (QX, -20, -1.0), mat("rumput_tepi", "#6a7a4a", rough=0.95), bevel=0)
    # tembok batu miring (ishigaki): balok-balok batu bertingkat
    tembok = empty("ishigaki", (QX, 60, -1.0))
    for i in range(-60, 61):
        for j in range(7):
            w = rr.uniform(1.3, 2.0)
            o = box(f"batu_ist{i}_{j}", (w, 1.6, 1.15), (i * 1.75 + (j % 2) * 0.8, j * 0.55, j * 1.1 + 0.55), batu, parent=tembok, bevel=0.12)
            o.rotation_euler.x = -0.25
    # dinding putih beratap genteng di atas tembok + menara sudut
    putih = mat("dinding_putih_ist", "#e8e4da", rough=0.85)
    genteng = mat("genteng_ist", "#3a3e44", rough=0.5)
    box("dinding_atas", (220, 0.8, 2.4), (QX, 64.5, 5.2), putih, bevel=0.02)
    box("atap_dinding", (221, 1.8, 0.3), (QX, 64.5, 6.6), genteng, bevel=0.1)
    yk = empty("yagura", (QX + 18, 68, 4.0))
    box("yagura_b1", (12, 8, 5), (0, 0, 2.5), putih, parent=yk, bevel=0.05)
    box("yagura_atap1", (15, 11, 0.5), (0, 0, 5.3), genteng, parent=yk, bevel=0.2)
    box("yagura_b2", (8, 5.5, 3.6), (0, 0, 7.3), putih, parent=yk, bevel=0.05)
    G(box("yagura_atap2", (11, 8.5, 1.6), (0, 0, 9.6), genteng, parent=yk, bevel=0.6), 0.02)
    for k in range(4):
        box(f"yagura_jendela{k}", (1.0, 0.1, 0.8), (-4.5 + k * 3, -4.02, 3.0), mat("jendela_yagura", "#2a2a2a"), parent=yk, bevel=0)
    hijau = [mat(f"pinus_ist{k}", c, rough=0.9) for k, c in enumerate(("#2e4a32", "#3a5a3a", "#24402a"))]
    coklat = mat("batang_pinus", "#4a3a2e", rough=0.9)
    for k in range(22):                                                   # pinus di atas tembok & di tepi dekat
        x = QX + rr.uniform(-80, 80); y = 70.0 + rr.uniform(0, 8); z = 4.0 if y > 0 else 1.0
        if y > 0 and abs(x - QX - 18) < 9: continue
        h = rr.uniform(5, 9)
        cyl(f"pinus_btg{k}", 0.25, h * 0.6, (x, y, z + h * 0.3), coklat, rot=(rr.uniform(-0.15, 0.15), rr.uniform(-0.15, 0.15), 0), seg=8)
        for q in range(3):
            sphere(f"pinus_daun{k}_{q}", rr.uniform(1.6, 2.6), (x + rr.uniform(-1.5, 1.5), y + rr.uniform(-1, 1), z + h * (0.55 + q * 0.17)),
                   hijau[(k + q) % 3], scale=(1.4, 1.1, 0.5), seg=12)
    fajar = lampu("matahari_fajar", "SUN", 0, "#ffb880", (QX, 0, 50)); fajar.rotation_euler = (math.radians(76), 0, math.radians(-35))
    per_shot(fajar.data, "energy", {"21i": 5.0}, 0.0)
    kb = __import__("suasana").kabut("kabut_parit", (400, 80, 12), (QX, 30, 2), kepadatan=0.004, warna="#e8c8b0", anis=0.5)
    tampak_shot(kb, ["21i"])
    cam("21i", (QX - 30, -2, 1.4), (QX + 10, 64, 4.5), 28, goyang=0.0006)
    c = bpy.data.objects.get("K21i")
    if c: c.data.clip_end = 3000
