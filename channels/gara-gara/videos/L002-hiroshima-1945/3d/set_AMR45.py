"""Set AMR45 — Amerika Serikat, 6 Agustus 1945 (babak 4).
19a ruang keluarga: radio kayu besar menyala, keluarga mendengarkan (ayah di kursi, ibu di sofa, anak di karpet); kamera di belakang mereka, dorong.
    Ruang 7×6 di titik asal, dinding belakang +Y (radio & jendela).
19b mesin cetak koran (aula di (PX, 0)): silinder berputar, pita kertas, koran terlipat berjalan di ban & menumpuk (judul tak terbaca); kamera geser.
19c jalan kota (JX, 0): gedung bata, mobil tua, anak penjual koran mengacungkan koran; kamera rendah statis.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import ruang40 as R4
import pustaka as PK

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.38, hangat=0.06, hidup=0.25)
PX = 60.0
JX = 200.0


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def bangun():
    L = Langit("#d8d4c8", "#a8c0d8", "#5a80b0", 0.8)
    L.atur({"19c": ("#e8e0d0", "#a8c4e0", "#4a78b0", 1.6)})
    sun = matahari("surya_as", 0.0, "#fff0d8", (math.radians(45), 0, math.radians(140)), sudut=0.03)
    per_shot(sun.data, "energy", {"19c": 4.5}, 0.0)
    if _ada("19a"): ruang_keluarga()
    if _ada("19b"): percetakan()
    if _ada("19c"): jalan_kota()


def radio_kabinet(nama, loc, rz=0.0, nyala=2.0):
    """Radio konsol kayu 1940-an: kabinet berpuncak lengkung, kisi kain pengeras suara, skala bercahaya, tiga kenop."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    kayu = mat_textured("kayu_radio", "#9a5e30", "#6a3a1a", "wood", 6, rough=0.35)
    G(box(nama + "_badan", (0.8, 0.4, 0.85), (0, 0, 0.425), kayu, parent=root, bevel=0.03), 0.004)
    G(cyl(nama + "_lengkung", 0.4, 0.4, (0, 0, 0.85), kayu, rot=(math.pi / 2, 0, 0), parent=root, seg=32), 0.004)
    kain = mat_textured("kain_radio", "#b8a078", "#8a7454", "cloth", 40, rough=0.95)
    box(nama + "_kisi", (0.56, 0.02, 0.42), (0, -0.205, 0.78), kain, parent=root, bevel=0.01)
    for k in range(5):
        box(f"{nama}_rusuk{k}", (0.025, 0.03, 0.44), (-0.22 + k * 0.11, -0.215, 0.78), kayu, parent=root, bevel=0.004)
    skala = mat("skala_radio", "#e8c880", rough=0.4, emit="#ffc870", strength=nyala)
    box(nama + "_skala", (0.4, 0.02, 0.08), (0, -0.205, 0.45), skala, parent=root, bevel=0.005)
    for k in range(3):
        cyl(f"{nama}_kenop{k}", 0.035, 0.03, (-0.2 + k * 0.2, -0.215, 0.3), mat("kenop_radio", "#2a1a10", rough=0.3), rot=(math.pi / 2, 0, 0), parent=root, seg=16)
    lampu(nama + "_pendar", "AREA", 6, "#ffc870", (0, -0.35, 0.45), ukuran=0.3, parent=root).rotation_euler = (-math.pi / 2, 0, 0)
    return root


# ==================================================================== 19a ruang keluarga
def ruang_keluarga():
    R4.ruang("ruang_as", 7.0, 6.0, 2.8, dinding="#d8c49a", panel="#6a4a30")
    R4.jendela("jendela_as", (1.9, 2.9, 1.55), 1.4, 1.5, gambar="taman_jendela.png", terang=2.4, tirai="#5a6a4a", cahaya=450)
    R4.karpet("karpet_as", (0, 0.4, 0.005), 3.6, 2.8, warna="#7a3a2a", tepi="#c9a24a")
    radio_kabinet("radio_as", (-0.4, 2.7, 0), 0.0)
    R4.lukisan("lukisan_as", (-2.2, 2.88, 1.75), 0.8, 0.6)
    R4.jam_dinding("jam_as", (0.9, 2.86, 2.05))
    PK.sofa("sofa_as", (-1.5, -0.3, 0), rotz=-0.5, warna="#7a6a5a", lebar=1.8)
    R4.kursi("kursi_ayah", (0.9, -0.1, 0), rz=math.pi + 0.45, kulit="#5a3a2a", tinggi_sandar=1.0)
    lr, lamp, _, em = PK.lampu_berdiri("lampu_as", (2.0, 0.4, 0), energi=60)
    em.default_value = 2.0
    meja = mat_textured("meja_kopi_as", "#5a3a20", "#3a2210", "wood", 5, rough=0.4)
    G(box("meja_kopi", (0.8, 0.5, 0.04), (-0.2, 0.6, 0.38), meja, bevel=0.01), 0.002)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"meja_kopi_kaki{sx}{sy}", 0.02, 0.36, (-0.2 + sx * 0.34, 0.6 + sy * 0.2, 0.18), meja, seg=8)
    cyl("cangkir_as", 0.04, 0.08, (-0.05, 0.62, 0.44), mat("cangkir_putih", "#f2eee6", rough=0.3), seg=16)
    # keluarga: semua menghadap radio (+Y)
    ay = T("Ayah", (0.9, -0.12, 0.3), math.pi + 0.45, kulit="#e0b898", baju="#e8e4dc", celana="#5a5450", rambut="#5a4030")
    pose(ay, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.15, spine=(0.35, 0, 0),
         shR=(-0.8, 0.2, 0), elR=1.5, shL=(-0.8, -0.2, 0), elL=1.5)
    ib = T("Ibu", (-1.5, -0.35, 0.2), math.pi - 0.5, kulit="#e8c0a0", baju="#4a6a8a", celana="#4a6a8a", rambut="#8a5a30", gaya_rambut="bun")
    pose(ib, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2, spine=(0.15, 0, 0),
         shR=(-0.6, 0.2, 0), elR=1.2, shL=(-0.6, -0.2, 0), elL=1.2)
    an = T("Anak", (-0.4, 1.4, 0.0), math.pi, kulit="#e8c0a0", baju="#c84a3a", celana="#3a4a6a", rambut="#a06a30", tinggi=0.72)
    pose(an, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0.3, 0), hipR=(-1.57, -0.3, 0), knL=2.4, knR=2.4, tinggi=-0.27, spine=(0.1, 0, 0),
         shR=(-0.4, 0.2, 0), elR=0.4, shL=(-0.4, -0.2, 0), elL=0.4)
    a, b = _rg("19a")
    pose(ay, a + int((b - a) * 0.55), dur=14, spine=(0.5, 0, 0))        # ayah condong mendekat
    lihat(ib, a + int((b - a) * 0.6), yaw=0.4, pitch=0.0, dur=12)        # ibu menoleh ke ayah
    pose(ib, a + int((b - a) * 0.6), dur=12, shR=(-1.6, 0.35, 0), elR=2.2)   # tangan ke dada
    isi = lampu("isi_as", "AREA", 380, "#ffe8cc", (0, -3.5, 2.5), ukuran=4); arahkan(isi, (0, 1.0, 0.8))
    fk = empty("fokus_radio", (-0.4, 2.6, 0.8))
    cam("19a", (0.1, -3.6, 1.95), (-0.35, 2.3, 0.75), 32, keys_loc=[(1.0, (0.0, -2.8, 1.85))], dof=(fk, 4.0), goyang=0.0012)


# ==================================================================== 19b mesin cetak
def percetakan():
    rr = random.Random(19)
    a, b = _rg("19b")
    lantai = mat_textured("lantai_cetak", "#5a5650", "#4a4640", "noise", 4, rough=0.8)
    box("cetak_lantai", (30, 20, 0.1), (PX, 0, -0.05), lantai, bevel=0)
    bata = Z.mat_foto("bata_cetak", "Bricks097", 0.8, tint="#8a5a44", tint_kuat=0.5, kotor=0.4)
    box("cetak_dinding_blk", (30, 0.3, 8), (PX, 8, 4), bata, bevel=0)
    box("cetak_dinding_kiri", (0.3, 20, 8), (PX - 15, 0, 4), bata, bevel=0)
    besi = mat("besi_cetak", "#3a3e40", rough=0.45, metal=0.6)
    hijau = mat("hijau_mesin", "#3a5248", rough=0.5, metal=0.3)
    baja = mat("baja_silinder", "#b8b8b0", rough=0.25, metal=0.9)
    # rangka mesin: dua dinding samping, silinder melintang (sumbu X) berputar
    for sx in (-1, 1):                                                    # rangka samping terbuka: tiang + balok + pelat poros
        for y in (-0.7, 2.0, 3.6):
            G(box(f"rangka_tiang{sx}{y}", (0.25, 0.25, 3.0), (PX + sx * 1.6, y, 1.5), hijau, bevel=0.03), 0.006)
        for z in (0.35, 2.9):
            G(box(f"rangka_balok{sx}{z}", (0.25, 5.7, 0.22), (PX + sx * 1.6, 2.0, z), hijau, bevel=0.03), 0.006)
    sil = []
    for k, (y, z, r) in enumerate(((0.0, 0.9, 0.35), (0.0, 1.65, 0.35), (1.4, 1.25, 0.45), (2.8, 0.9, 0.35), (2.8, 1.65, 0.35), (4.2, 2.4, 0.3))):
        pv = empty(f"silinder_pv{k}", (PX, y, z))
        c = cyl(f"silinder{k}", r, 3.0, (0, 0, 0), baja, rot=(0, math.pi / 2, 0), parent=pv, seg=32)
        for q in range(4):                                                 # garis pelat agar putaran terlihat
            box(f"silinder_garis{k}{q}", (3.0, 0.02, 0.02), (0, r * math.cos(q * 1.57), r * math.sin(q * 1.57)), besi, parent=pv, bevel=0)
        arah = 1 if k % 2 else -1
        kunci(pv, "rotation_euler", [(a - 10, (0, 0, 0)), (b + 10, (arah * (b - a + 20) / 30 * 2 * math.pi * 1.5, 0, 0))], "LINEAR")
        sil.append(pv)
    kertas = mat("pita_kertas", "#ece6d6", rough=0.85)
    for k, (p0, p1) in enumerate((((-1.0, 1.25), (0.0, 1.27)), ((0.0, 1.27), (1.4, 1.25)), ((1.4, 1.25), (2.8, 1.27)), ((2.8, 1.27), (4.2, 2.1)))):
        p0v, p1v = Vector((0, p0[0], p0[1])), Vector((0, p1[0], p1[1])); d = p1v - p0v
        o = box(f"pita{k}", (2.6, d.length, 0.004), (PX, (p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2), kertas, bevel=0)
        o.rotation_euler.x = math.atan2(d.z, d.y)
    G(cyl("gulungan_kertas", 0.7, 2.6, (PX, -1.9, 0.9), kertas, rot=(0, math.pi / 2, 0), seg=40), 0.01)
    cyl("gulungan_poros", 0.08, 3.2, (PX, -1.9, 0.9), besi, rot=(0, math.pi / 2, 0), seg=12)
    # ban berjalan keluar: koran terlipat bergerak, tumpukan di ujung
    box("ban_cetak", (1.2, 6.0, 0.08), (PX + 2.6, 4.6, 0.95), mat("ban_karet", "#1e1e1e", rough=0.7), rot=(0, 0, math.pi / 2), bevel=0.01)
    for sx in (-1, 1):
        cyl(f"ban_kaki{sx}", 0.05, 0.9, (PX + 2.6 + sx * 2.5, 4.6, 0.45), besi, seg=8)
    koran_m = mat_gambar("koran_as_m", tekstur("koran_as.png"), rough=0.85)
    for k in range(14):
        o = empty(f"koran_jalan{k}", (0, 0, 0))
        box(f"koran_badan{k}", (0.42, 0.3, 0.02), (0, 0, 0), kertas, parent=o, bevel=0.003)
        bidang(f"koran_muka{k}", 0.3, 0.42, (0, 0, 0.0105), koran_m, rot=(-math.pi / 2, 0, math.pi / 2), parent=o)
        f0 = a - 60 + k * 14
        kunci(o, "location", [(f0, (PX - 0.2, 4.6, 1.01)), (f0 + 90, (PX + 5.6, 4.6, 1.01))], "LINEAR")
    for k in range(18):
        o = box(f"tumpukan_koran{k}", (0.42, 0.3, 0.02), (PX + 6.2 + rr.uniform(-0.02, 0.02), 4.6, 0.6 + k * 0.021), kertas, bevel=0.002)
        o.rotation_euler.z = rr.uniform(-0.05, 0.05)
    atas = empty("koran_atas", (PX + 6.2, 4.6, 0.6 + 18 * 0.021 + 0.001))
    bidang("koran_atas_muka", 0.3, 0.42, (0, 0, 0), koran_m, rot=(-math.pi / 2, 0, math.pi / 2), parent=atas)
    box("meja_tumpukan", (0.8, 0.6, 0.6), (PX + 6.2, 4.6, 0.3), besi, bevel=0.02)
    for k in range(3):                                                    # pekerja (latar)
        P = T(f"Pencetak{k}", (PX + 4 + k * 2.2, 6.4 - k * 0.4, 0), math.pi + 0.5, kulit="#e0b898", baju="#8a8478", celana="#3a3a40",
              rambut="#3a2a1a", topi="peci", warna_topi="#c8c0a8")
        lihat(P, a + 10 + k * 20, yaw=0.3, pitch=0.3, dur=10)
    for k in range(4):                                                    # lampu gantung pabrik
        x = PX - 4 + k * 4
        cyl(f"kap_pabrik{k}", 0.35, 0.25, (x, 2.0, 5.0), mat("kap_hijau_p", "#2a4a3a", rough=0.4), r2=0.08, seg=20)
        l_ = lampu(f"lampu_pabrik{k}", "SPOT", 2500, "#ffe8c0", (x, 2.0, 4.85), ukuran=0.2); l_.data.spot_size = 1.3; l_.data.spot_blend = 0.6
    isi = lampu("isi_cetak", "AREA", 3000, "#c8d4e0", (PX - 4, -5, 5), ukuran=6); arahkan(isi, (PX, 2, 1))
    cam("19b", (PX + 4.8, -0.2, 2.2), (PX + 0.8, 2.4, 1.2), 40, keys_loc=[(1.0, (PX + 4.8, 3.2, 1.6))], keys_tgt=[(1.0, (PX + 3.2, 4.6, 1.1))], goyang=0.0012)
    c = bpy.data.objects.get("K19b")
    if c: c.data.clip_end = 80


# ==================================================================== 19c jalan kota
def jalan_kota():
    rr = random.Random(20)
    a, b = _rg("19c")
    aspal = mat_textured("aspal_as", "#4a4a4a", "#3e3e3e", "noise", 8, rough=0.85)
    trotoar = mat_textured("trotoar_as", "#a8a296", "#949084", "noise", 6, rough=0.9)
    box("jalan_as", (200, 10, 0.1), (JX, 0, -0.05), aspal, bevel=0)
    for sy in (-1, 1):
        box(f"trotoar_as{sy}", (200, 4, 0.2), (JX, sy * 7, 0.05), trotoar, bevel=0.02)
        box(f"kerb_as{sy}", (200, 0.2, 0.2), (JX, sy * 5.05, 0.05), mat("kerb", "#c8c2b6"), bevel=0.01)
    warna_bata = ("#9a5a44", "#8a6a54", "#a87a5a", "#7a4a3a", "#b8a488")
    jendela = mat("jendela_gedung_as", "#2a3440", rough=0.15)
    for sy in (-1, 1):
        x = JX - 70
        while x < JX + 70:
            w = rr.uniform(8, 14); h = rr.uniform(10, 22)
            m_ = Z.mat_foto(f"bata_as_{warna_bata[int(x) % 5]}", "Bricks097", 0.8, tint=warna_bata[int(x) % 5], tint_kuat=0.5, kotor=0.3)
            G(box(f"gedung_as{sy}_{int(x)}", (w - 0.3, 10, h), (x + w / 2, sy * 14, h / 2), m_, bevel=0.05), 0.01)
            for fl in range(int(h / 3.2)):
                for j in range(int((w - 1.5) / 2.2)):
                    box(f"jdl_as{sy}_{int(x)}_{fl}_{j}", (1.1, 0.1, 1.5), (x + 1.4 + j * 2.2, sy * 8.98, 3.8 + fl * 3.2), jendela, bevel=0)
            box(f"etalase_as{sy}_{int(x)}", (w - 1.2, 0.1, 2.2), (x + w / 2, sy * 8.97, 1.4), mat("etalase", "#3a4a54", rough=0.1), bevel=0)
            box(f"kanopi_as{sy}_{int(x)}", (w - 1.0, 1.6, 0.08), (x + w / 2, sy * 8.2, 2.9), mat(f"kanopi{int(x) % 3}", ("#2a5a3a", "#7a2a2a", "#2a3a6a")[int(x) % 3]),
                rot=(sy * 0.25, 0, 0), bevel=0.01)
            x += w
    for k, (x, sy, w_) in enumerate(((JX - 14, -1, "#2a2a2a"), (JX - 4, -1, "#4a5a4a"), (JX + 9, 1, "#5a3a2a"), (JX + 20, -1, "#3a3a4a"))):
        PK.mobil(f"mobil_as{k}", (x, sy * 3.9, 0), rotz=0.0 if sy < 0 else math.pi, warna=w_, jenis="sedan")
    for k in range(6):
        cyl(f"tiang_lampu_as{k}", 0.08, 4.5, (JX - 30 + k * 12, -5.6, 2.25), mat("tiang_lampu_as", "#2a3a2a", metal=0.4), seg=10)
    # anak penjual koran di trotoar mengacungkan koran
    koran_m = mat_gambar("koran_as_m", tekstur("koran_as.png"), rough=0.85)
    A = T("PenjualKoran", (JX + 1.0, -6.0, 0.15), math.pi + 0.3, kulit="#e8c0a0", baju="#d8d0bc", celana="#5a4a3a", rambut="#8a5a30", topi="peci",
          warna_topi="#5a4a3a", tinggi=0.78)
    tas = box("tas_koran", (0.35, 0.12, 0.3), (0, 0, 0), mat("tas_kanvas", "#b8a878", rough=0.9), bevel=0.02)
    tas.parent = A["body"]; tas.location = (0.22, -0.12, 0.55)
    kr = empty("koran_acung", (0, 0, 0)); kr.rotation_euler.z = math.pi + 0.3
    box("koran_acung_badan", (0.56, 0.012, 0.4), (0, 0, 0), mat("kertas_koran", "#ece6d6"), parent=kr, bevel=0.002)
    bidang("koran_acung_muka", 0.4, 0.56, (0, -0.007, 0), koran_m, rot=(0, math.pi / 2, 0), parent=kr)
    pose(A, 1, dur=1, overshoot=0, tahan=False, shR=(-3.0, 0.35, 0), elR=0.05, shL=(-0.3, -0.2, 0), elL=0.6)
    scn.frame_set(1); bpy.context.view_layer.update(); pegang(A, "R", kr, dz=0.22)
    for k, f in enumerate(range(a, b, 16)):                               # mengayun koran sambil berteriak
        pose(A, f, dur=8, shR=(-3.0 + 0.15 * (k % 2), 0.35 + 0.1 * (k % 2), 0), elR=0.05 + 0.1 * (k % 2))
    ekspresi(A, a, "kaget", dur=4)                                       # mulut terbuka: berteriak
    # orang lewat
    for k in range(7):
        x0 = JX - 18 + k * 5.5; sy = -1 if k % 2 else 1
        P = T(f"Pejalan{k}", (x0, sy * 6.8, 0.1), 0.0, kulit=("#e0b898", "#c89878", "#e8c0a0")[k % 3], baju=("#5a5a62", "#7a6a5a", "#3a4a5a", "#8a3a3a")[k % 4],
              celana=("#3a3a40", "#4a4a4a")[k % 2], rambut=("#3a2a1a", "#8a6a3a", "#1a1a1a")[k % 3], topi=("captain" if k % 3 == 0 else None), warna_topi="#4a4a4a")
        arah = 1 if k % 2 else -1
        jalan(P, a - 20, b + 20, (x0, sy * 6.8 + (0.4 if k % 3 else 0), 0.15), (x0 + arah * 9, sy * 6.8 + (0.4 if k % 3 else 0), 0.15), langkah=10,
              rotz=(math.pi / 2 if arah > 0 else -math.pi / 2))
    cam("19c", (JX + 3.4, -2.6, 0.75), (JX + 0.3, -6.6, 1.55), 35, goyang=0.0008)
    c = bpy.data.objects.get("K19c")
    if c: c.data.clip_end = 400
