"""Set H — landasan Jakarta (Halim), malam 24 Jun 1982 (4f). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

4f  "Pesawatnya selamat mendarat di Jakarta": 747 turun di landasan malam berlampu kuning & hijau; roda menyentuh landasan
    dengan kepul asap ban; kamera dari tepi landasan, ikut pesawat. Lampu landasan buram di depan lensa.
Landasan sepanjang +X (pesawat mendarat ke +X), tengah landasan y 0, lantai z 0.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import b747 as BJ
import pustaka as PK

SELESAI = dict(bloom_kuat=0.7, bloom_ambang=0.8, vinyet=0.42, hangat=0.0, hidup=0.3)


def roda747(E):
    """Roda pendarat sederhana (hidung + 4 bogie utama) di bawah badan."""
    root = E["root"]; ban = mat("ban", "#141414", rough=0.8); kaki = mat("kaki_roda", "#b8bec6", metal=0.7, rough=0.3)
    for (x, y) in ((19.0, 0.0), (-2.0, 2.2), (-2.0, -2.2), (-5.0, 5.5), (-5.0, -5.5)):
        rod(f"kaki{x}{y}", (x, y, -2.2), (x, y, -4.6), 0.18, kaki, parent=root)
        for dx in ((0.0,) if x > 10 else (-0.7, 0.7)):
            for dy in (-0.45, 0.45):
                cyl(f"ban{x}{y}{dx}{dy}", 0.6, 0.35, (x + dx, y + dy, -4.9), ban, rot=(math.pi / 2, 0, 0), parent=root, seg=20)


def bangun():
    rr = random.Random(91)
    a, b, _ = RANGE["4f"]
    Langit("#8a6a54", "#3a3040", "#0c0e1a", 1.6, tengah_pos=0.12)   # pendar lampu Jakarta di cakrawala
    scn.eevee.volumetric_end = 4000; scn.eevee.volumetric_tile_size = "4"
    # bintang samar (polusi cahaya kota: sedikit & redup)
    rb = random.Random(5); mb = mat("bintang_h", "#000000", emit="#e8ecff", strength=2.0)
    for k in range(260):
        th = rb.uniform(math.radians(20), math.radians(160)); ph = math.acos(rb.uniform(0.12, 0.9))
        R = 3500; o = sphere(f"bintang{k}", rb.uniform(1.5, 3.5), (R * math.sin(ph) * math.cos(th), R * math.sin(ph) * math.sin(th), R * math.cos(ph)), mb, seg=6)
        o.visible_shadow = False
     # malam wajar, cakrawala sedikit berpendar lampu kota (bukan biru neon)
    matahari("bulan", 2.2, "#c8ccd8", (math.radians(40), 0, math.radians(-60)))
    # landasan + rumput + garis tengah
    box("landasan", (4000, 60, 0.1), (0, 0, -0.05), mat_foto("aspal", "Asphalt031", 0.08, tint="#3a3a3e", tint_kuat=0.4, kotor=0.2), bevel=0)
    box("rumput", (6000, 3000, 0.1), (0, 0, -0.12), mat("rumput_malam", "#1c2616", rough=0.95), bevel=0)
    putih = mat("garis_landasan", "#e8e8e8", emit="#c8c8c8", strength=0.2, rough=0.6)
    for k in range(80):
        box(f"garis{k}", (30, 0.9, 0.02), (-1600 + k * 45, 0, 0.01), putih, bevel=0)
    # lampu tepi landasan (kuning) + ambang (hijau) + lampu pendekatan
    ku = mat("lampu_kuning", "#000000", emit="#ffc860", strength=14); hj = mat("lampu_hijau", "#000000", emit="#40ff70", strength=14)
    for k in range(120):
        x = -1500 + k * 30
        for sy in (-1, 1):
            sphere(f"ltepi{k}{sy}", 0.3, (x, sy * 31, 0.4), ku, seg=8)
    for k in range(14):
        sphere(f"lamb{k}", 0.35, (-1530, -26 + k * 4, 0.4), hj, seg=8)
    for k in range(18):
        sphere(f"ldek{k}", 0.35, (-1600 - k * 30, 0, 0.6), mat("lampu_putih", "#000000", emit="#ffffff", strength=30), seg=8)
    # menara kontrol jauh + gedung terminal berlampu
    G(box("menara_b", (8, 8, 36), (100, 420, 18), mat("menara_h", "#8a8e94", rough=0.6), bevel=0.3), 0.05)
    box("menara_k", (14, 14, 6), (100, 420, 39), mat("menara_kaca", "#000000", emit="#9fd0ff", strength=3), bevel=0.3)
    for k in range(12):
        box(f"gedung{k}", (60, 30, 14), (-700 + k * 70, 420, 7), mat("gedung_h", "#2a2e36", rough=0.7), bevel=0.2)
        for j in range(6):
            box(f"gj{k}{j}", (6, 0.2, 2), (-720 + k * 70 + j * 8, 404.9, 8), mat("jendela_gedung", "#000000", emit="#ffd890", strength=4), bevel=0)
    # bandara hidup: lampu sorot apron (sodium) bertiang, pesawat parkir, truk & tangga, lampu taksi biru, kota berpendar di cakrawala
    sod = mat("lampu_sodium", "#000000", emit="#ffb860", strength=25)
    tiang = mat("tiang_apron", "#6a6e74", metal=0.5, rough=0.5)
    DX = -380                       # apron & terminal di belakang jalur pesawat dari sudut kamera
    for k in range(9):
        x = DX - 200 + k * 90
        rod(f"tiang_apron{k}", (x, 300, 0), (x, 300, 30), 0.5, tiang)
        box(f"kepala_apron{k}", (6, 2, 1.2), (x, 299, 30.5), sod, bevel=0.1)
        L_ = lampu(f"sorot_apron{k}", "SPOT", 6e5, "#ffc078", (x, 298, 29), ukuran=2); arahkan(L_, (x, 240, 0)); L_.data.spot_size = 1.4
        L_.data.volume_factor = 0.25
    box("apron", (900, 160, 0.1), (DX + 150, 260, -0.03), mat_foto("aspal_apron", "Asphalt031", 0.08, tint="#4a4a4e", tint_kuat=0.4, kotor=0.2), bevel=0)
    for k, (x, wr) in enumerate(((-120, ("#f2f2ee", "#c8c4bc", "#c0392b", "#1f3354", "#c0392b")), (40, ("#f6f3ea", "#c8c4bc", "#2a7a4a", "#2a7a4a", "#2a7a4a")),
                                 (200, ("#eeeeea", "#b8bcc4", "#d8a030", "#1f3354", "#d8a030")))):
        P_ = BJ.pesawat747(f"parkir{k}", (DX + x, 250, 5.5), -math.pi / 2, s=1.0, badan=wr[0], perut=wr[1], garis=wr[2], aksen=wr[3], ekor=wr[4], jendela_nyala=1.2)
        roda747(P_)
    for k in range(6):
        x = DX - 160 + k * 70 + rr.uniform(-10, 10)
        G(box(f"truk{k}", (7, 2.5, 3), (x, 200 + rr.uniform(-15, 15), 1.5), mat(f"truk_m{k % 2}", ("#e8c440", "#e8e4dc")[k % 2], rough=0.5), bevel=0.2), 0.05)
        sphere(f"truk_lampu{k}", 0.3, (x + 3.6, 200, 2.5), mat("lampu_oranye", "#000000", emit="#ff9a2a", strength=20), seg=8)
    biru = mat("lampu_taksi", "#000000", emit="#3a7aff", strength=14)
    for k in range(60):
        x = -1200 + k * 40
        sphere(f"ltaksi{k}", 0.3, (x, 95, 0.4), biru, seg=8)
        if k % 6 == 0:
            for j in range(5): sphere(f"ltaksi_s{k}{j}", 0.3, (x, 40 + j * 11, 0.4), biru, seg=8)
    # siluet kota Jakarta di cakrawala: gedung gelap berjendela menyala
    gd = mat("gedung_kota", "#1a1c22", rough=0.8)
    jm = [mat(f"jendela_kota{i}", "#000000", emit=c, strength=st) for i, (c, st) in enumerate((("#ffd890", 5), ("#fff0d0", 3), ("#ffb870", 4)))]
    for k in range(110):
        x = rr.uniform(-3200, 2200); y = rr.uniform(1500, 2400); h = rr.uniform(15, 110) * (1.6 if rr.random() < 0.12 else 1.0); w = rr.uniform(25, 60)
        box(f"kota_g{k}", (w, w * 0.8, h), (x, y, h / 2), gd, bevel=0)
        for j in range(int(h // 8)):
            if rr.random() < 0.55:
                box(f"kota_j{k}_{j}", (w * rr.uniform(0.3, 0.9), 0.3, 1.6), (x, y - w * 0.4 - 0.2, 4 + j * 8), jm[(k + j) % 3], bevel=0)
    BJ.lampu_kota("kota_jkt", 0, ukuran=(9000, 3000), n=2200, kelompok=60, seed=12).location = (0, 2600, 0)
    # 747 mendarat: turun, roda menyentuh di "mendarat"
    E = BJ.pesawat747("ba_darat", (0, 0, 0), 0.0, s=1.0, jendela_nyala=2.0)
    roda747(E)
    for i in range(4):
        BJ.pijar_ke(E, i, [(a, 0.3)]); BJ.elmo_ke(E, i, [(a, 0.0)], kedip=False); BJ.putar_kipas(E, i, a, b, 400, 300)
    f_sentuh = K("4f", "mendarat")
    root = E["root"]
    kunci(root, "location", [(a, (-260, 0, 22)), (f_sentuh, (-60, 0, 5.5)), (b, (40, 0, 5.5))], interp="LINEAR")
    kunci(root, "rotation_euler", [(a, (0, -0.07, 0)), (f_sentuh, (0, -0.05, 0)), (f_sentuh + 10, (0, 0, 0))])
    # lampu pendaratan di sayap + kepul asap ban saat menyentuh
    for sy in (-1, 1):
        L_ = lampu(f"lampu_darat{sy}", "SPOT", 6e5, "#fff4dc", (8, sy * 6, -1.5), ukuran=0.3, parent=root); L_.rotation_euler = (0, math.radians(100), 0)
        L_.data.spot_size = 0.5
    for k, (dx, dy) in enumerate(((-2, 2.2), (-2, -2.2), (-5, 5.5), (-5, -5.5))):
        PK.asap_terus(f"asap_ban{k}", (-60 + dx, dy, 0.6), f_sentuh, min(b, f_sentuh + 40), tiap=2, skala=0.9, naik=1.2, lebar=1.2, lembut=True,
                      garis_asap=False, warna=("#c8c8cc", "#b8b8bc", "#d8d8dc"), pijar=False, seed=k + 3)
    L_ = lampu("isi_apron", "AREA", 3.5e6, "#d8d0c4", (-60, -200, 120), ukuran=200); arahkan(L_, (-60, 0, 0))
    kabut("kabut_lembap", (1200, 400, 30), (0, 0, 15), 0.002, "#b8c0d0", anis=0.6)
    # lapisan depan: papan rambu taksi (kuning-hitam menyala), antena ILS, rumput liar di dekat lensa
    for k, (x, y) in enumerate(((-150, -90), (-95, -89), (-40, -91), (10, -90))):
        G(box(f"rambu{k}", (2.4, 0.4, 1.1), (x, y, 0.9), mat("rambu_kotak", "#1a1a1a", rough=0.5), bevel=0.05), 0.01)
        box(f"rambu_l{k}", (1.0, 0.05, 0.8), (x - 0.6, y - 0.21, 0.9), mat("rambu_kuning", "#000000", emit="#ffd23a", strength=3), bevel=0)
        box(f"rambu_h{k}", (1.0, 0.05, 0.8), (x + 0.6, y - 0.21, 0.9), mat("rambu_hitam", "#000000", emit="#ffd23a", strength=0.15), bevel=0)
        for j in range(2): rod(f"rambu_k{k}{j}", (x - 0.9 + j * 1.8, y, 0), (x - 0.9 + j * 1.8, y, 0.4), 0.05, mat("tiang_apron", "#6a6e74", metal=0.5))
    for k in range(12):
        rod(f"ils{k}", (-300 + k * 4, -45, 0), (-300 + k * 4, -45, 3), 0.08, mat("ils_m", "#c8c8c0", metal=0.4))
        sphere(f"ils_l{k}", 0.15, (-300 + k * 4, -45, 3.1), mat("lampu_merah", "#000000", emit="#ff2a2a", strength=20), seg=8)
    rumput = [mat(f"rumput_liar{i}", h, rough=0.9) for i, h in enumerate(("#3a4a26", "#4a5a2e", "#2e3a20"))]
    for k in range(220):
        x = rr.uniform(-160, -40); y = -92 + rr.uniform(0, 4); h = rr.uniform(0.3, 0.9)
        rod(f"rumput{k}", (x, y, 0), (x + rr.uniform(-0.1, 0.1), y, h), 0.015, rumput[k % 3])
    L_ = lampu("isi_depan", "AREA", 6e4, "#ffd8a0", (-100, -40, 6), ukuran=40); arahkan(L_, (-100, -85, 0)); L_.data.volume_factor = 0.0
    # taxiway sejajar (biru tepi, kuning tengah) + penghubung ke landasan + jalan patroli & pagar perimeter
    tx = mat_foto("aspal_tx", "Asphalt031", 0.08, tint="#34343a", tint_kuat=0.4, kotor=0.2)
    box("taxiway", (4000, 24, 0.1), (0, -72, -0.04), tx, bevel=0)
    kun = mat("garis_tx", "#d8b020", emit="#d8b020", strength=0.3, rough=0.6)
    box("tx_tengah", (4000, 0.4, 0.02), (0, -72, 0.02), kun, bevel=0)
    for k in range(-6, 6):
        box(f"tx_hub{k}", (22, 40, 0.1), (k * 300 + 60, -46, -0.035), tx, bevel=0)
    for k in range(100):
        for sy in (-1, 1):
            sphere(f"ltx{k}{sy}", 0.25, (-1500 + k * 30, -72 + sy * 12.5, 0.35), biru, seg=8)
    box("jalan_patroli", (4000, 6, 0.08), (0, -100, -0.04), mat("jalan_m", "#3a3834", rough=0.9), bevel=0)
    for k in range(200):
        rod(f"pagar{k}", (-1500 + k * 15, -106, 0), (-1500 + k * 15, -106, 2.4), 0.05, mat("pagar_m", "#7a7e84", metal=0.5))
    # mobil pemadam siaga di tepi landasan (pendaratan darurat) — lampu rotator jingga/merah berkedip pelan (aman PSE: kecil, ±2 Hz)
    merah = mat("damkar_m", "#a01818", rough=0.5); putih_d = mat("damkar_p", "#e8e8e4", rough=0.5)
    for k, x in enumerate((-185, -130, -80)):
        y = -72
        G(box(f"damkar{k}", (9, 2.6, 2.8), (x, y, 1.6), merah, bevel=0.15), 0.03)
        box(f"damkar_kab{k}", (2.4, 2.6, 0.9), (x + 3.3, y, 3.45), merah, bevel=0.15)
        box(f"damkar_garis{k}", (9.05, 2.65, 0.2), (x, y, 1.3), putih_d, bevel=0)
        for dx in (-3, 0, 3):
            for sy in (-1, 1): cyl(f"damkar_rd{k}{dx}{sy}", 0.55, 0.4, (x + dx, y + sy * 1.25, 0.55), mat("ban", "#141414", rough=0.8), rot=(math.pi / 2, 0, 0), seg=16)
        sphere(f"rotator_tutup{k}", 0.24, (x + 3.3, y, 4.05), mat("rotator_gelap", "#5a1a10", rough=0.3), seg=10)
        nyala = sphere(f"rotator{k}", 0.26, (x + 3.3, y, 4.05), mat("rotator_nyala", "#000000", emit="#ff3a1a", strength=12), seg=10)
        L_ = lampu(f"rotatorL{k}", "POINT", 0.0, "#ff4a20", (x + 3.3, y - 1.5, 4.0), ukuran=0.3); L_.data.volume_factor = 0.0
        keys = []; f = a + k * 5; tampak(nyala, 1, False)
        while f < b:
            tampak(nyala, f + 2, True); tampak(nyala, f + 10, False); f += 15
        L_.data.energy = 600   # pendar tetap & redup: kedip merah area luas = risiko PSE (qa_kedip 4f v2) → hanya bola kecil yang berkedip
    # lampu tepi buram di depan lensa
    for k in range(5):
        sphere(f"ldepan{k}", 0.25, (-160 + k * 30, -82, 0.4), ku, seg=8)   # 13 m dari lensa: buram kecil, bukan bola raksasa
    u = (f_sentuh - a) / max(1, b - a)
    cam("4f", (-150, -110, 30), (-250, 0, 18), 30, keys_tgt=[(u, (-60, 20, 4)), (1.0, (40, 30, 4))], keys_loc=[(1.0, (-70, -110, 24))],
        dof=None, goyang=0.002)
