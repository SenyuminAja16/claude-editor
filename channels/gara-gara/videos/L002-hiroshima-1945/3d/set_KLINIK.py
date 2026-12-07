"""Set KLINIK — klinik kayu kecil di desa pegunungan (Mukaihara), sesudah perang (babak 4).
24f dokter tua berjas putih memeriksa pasien lansia dengan stetoskop; rak botol obat, jendela siang ke bukit hijau; kamera dorong.
Ruang 5×4 di titik asal, dinding belakang +Y berjendela.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import pustaka as PK

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.36, hangat=0.08, hidup=0.25)


def bangun():
    rr = random.Random(24)
    L = Langit("#d8e0d0", "#b0cce0", "#6a98c8", 1.2)
    matahari("surya_klinik", 2.5, "#fff0d8", (math.radians(50), 0, math.radians(160)), sudut=0.03)
    kayu = mat_textured("kayu_klinik", "#8a6a4a", "#76583c", "noise", 6, rough=0.7)
    lantai = mat_textured("lantai_klinik", "#7a5a3a", "#6a4c30", "noise", 8, rough=0.6)
    box("klinik_lantai", (5, 6, 0.1), (0, -1, -0.05), lantai, bevel=0)
    box("klinik_plafon", (5, 6, 0.1), (0, -1, 2.65), kayu, bevel=0)
    box("klinik_kiri", (0.15, 6, 2.7), (-2.5, -1, 1.35), kayu, bevel=0)
    box("klinik_kanan", (0.15, 6, 2.7), (2.5, -1, 1.35), kayu, bevel=0)
    # dinding belakang berjendela (bukaan nyata) → bukit di luar
    for nm, sz, loc in (("kiri", (1.4, 0.15, 2.7), (-1.8, 2.0, 1.35)), ("kanan", (1.4, 0.15, 2.7), (1.8, 2.0, 1.35)),
                        ("bawah", (2.2, 0.15, 0.9), (0, 2.0, 0.45)), ("atas", (2.2, 0.15, 0.5), (0, 2.0, 2.45))):
        box(f"klinik_blk_{nm}", sz, loc, kayu, bevel=0)
    kusen = mat("kusen_klinik", "#e8e2d4", rough=0.5)
    for k in range(3):
        box(f"kusen_v{k}", (0.05, 0.08, 1.3), (-1.1 + k * 1.1, 2.0, 1.55), kusen, bevel=0)
    box("kusen_h", (2.2, 0.08, 0.05), (0, 2.0, 1.55), kusen, bevel=0)
    for k in range(9):                                                    # papan dinding vertikal
        for sx in (-1, 1):
            box(f"papan_dinding{k}{sx}", (0.02, 0.04, 2.6), (sx * 2.42, -3.6 + k * 0.7, 1.3), mat("garis_papan", "#5a4430"), bevel=0)
    # luar: bukit hijau, sawah bertingkat, pohon, rumah desa
    box("luar_tanah", (400, 400, 0.2), (0, 200, -0.3), mat_textured("tanah_desa", "#6a8a4a", "#5a7a40", "noise", 40, rough=0.95), bevel=0)
    hijau = [mat(f"bukit_desa{k}", c, rough=0.95) for k, c in enumerate(("#5a7a4a", "#4a6a40", "#6a8a56"))]
    for k in range(8):
        G(sphere(f"bukit_desa{k}", rr.uniform(40, 80), (rr.uniform(-120, 120), rr.uniform(90, 200), -20), hijau[k % 3], scale=(1.6, 1.0, 0.6), seg=20), 0.0)
    daun = mat("daun_desa", "#3e6a32", rough=0.85)
    for k in range(14):
        x, y = rr.uniform(-30, 30), rr.uniform(8, 40)
        cyl(f"btg_desa{k}", 0.2, 4, (x, y, 2), mat("batang_desa", "#5a4a3a"), seg=8)
        G(sphere(f"daun_desa{k}", rr.uniform(1.5, 2.4), (x, y, 4.6), daun, scale=(1, 1, 0.8), seg=12), 0.006)
    from set_TOKYO import rumah_jp
    atap = mat("atap_desa", "#4a4e56", rough=0.5)
    for k in range(5):
        rumah_jp(f"rumah_desa{k}", (rr.uniform(-25, 25), rr.uniform(15, 35), 0), 7, 6, 2.8, rr.uniform(-0.3, 0.3), kayu, atap, mat("shoji_desa", "#e8dcc0"), rr=rr)
    # perabot: rak botol obat, meja kecil, ranjang periksa, kursi pasien
    rak = mat_textured("rak_klinik", "#6a4a30", "#5a3e28", "noise", 6)
    G(box("rak_obat", (0.35, 1.4, 1.8), (-2.2, 0.6, 0.9), rak, bevel=0.01), 0.003)
    for j in range(4):
        box(f"rak_papan{j}", (0.36, 1.4, 0.03), (-2.1, 0.6, 0.3 + j * 0.42), rak, bevel=0)
        for q in range(6):
            PK.botol(f"botol_obat{j}{q}", (-2.05, 0.1 + q * 0.2, 0.32 + j * 0.42), h=0.16 + 0.04 * (q % 2), r=0.035,
                     tutup=("#2a2a2a", "#e8e2d4", "#8a3a2a")[q % 3], isi=mat(f"isi_obat{q % 3}", ("#6a3a1a", "#c8b880", "#3a5a3a")[q % 3], rough=0.3))
    G(box("ranjang_periksa", (0.8, 1.9, 0.08), (1.7, 0.3, 0.6), mat("kasur_putih", "#ece8e0", rough=0.9), bevel=0.03), 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"ranjang_kaki{sx}{sy}", 0.03, 0.6, (1.7 + sx * 0.35, 0.3 + sy * 0.85, 0.3), mat("besi_ranjang", "#d8d8d0", metal=0.5), seg=8)
    G(box("meja_dokter", (1.0, 0.6, 0.05), (-0.9, 1.3, 0.76), kayu, bevel=0.01), 0.003)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl(f"meja_dokter_kaki{sx}{sy}", 0.025, 0.76, (-0.9 + sx * 0.45, 1.3 + sy * 0.25, 0.38), kayu, seg=8)
    Z.kertas_gambar("catatan_klinik", 0.21, 0.28, (-1.05, 1.25, 0.79), "dokumen2.png", rot=(-math.pi / 2, 0, 0.2))
    G(box("tas_dokter", (0.4, 0.2, 0.25), (-0.6, 1.35, 0.91), mat("tas_kulit", "#3a2418", rough=0.4), bevel=0.04), 0.003)
    cyl("bangku_pasien", 0.22, 0.05, (0.2, -0.1, 0.45), kayu, seg=16)
    cyl("bangku_pasien_kaki", 0.04, 0.43, (0.2, -0.1, 0.22), kayu, seg=8)
    # pasien lansia duduk, dokter tua membungkuk memeriksa dengan stetoskop
    PS = T("PasienTua", (0.06, -0.07, 0.25), -math.pi / 2 + 0.35, kulit="#d0a880", baju="#7a7a6a", celana="#4a4a44", rambut="#d8d6d0", gaya_rambut="bun",
           tinggi=0.95)
    pose(PS, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.18, spine=(0.15, 0, 0),
         shR=(-0.5, 0.2, 0), elR=1.3, shL=(-0.5, -0.2, 0), elL=1.3)
    DK = T("DokterTua", (-1.1, 0.0, 0), math.pi / 2 - 0.15, kulit="#d0a880", baju="#f2f0ea", celana="#4a4a50", rambut="#c8c6c0", gaya_rambut="side",
           kumis="#c8c6c0")
    logam = mat("kacamata_dokter", "#2a2a28", metal=0.6, rough=0.3)
    for sx in (-1, 1):
        G(torus(f"DK_kcm{sx}", 0.08, 0.01, (sx * 0.12, -0.31, 0.05), logam, rot=(math.pi / 2, 0, 0), parent=DK["head"]), 0.0015)
    pose(DK, 1, dur=1, overshoot=0, tahan=False, spine=(0.3, 0, 0), shR=(-1.45, 0.1, 0), elR=0.3, shL=(-0.6, -0.2, 0), elL=1.4)
    st = empty("stetoskop", (0, 0, 0))
    hitam = mat("selang_stetoskop", "#1a1a1a", rough=0.5)
    cyl("stetoskop_kepala", 0.03, 0.015, (0, 0, 0), mat("logam_steto", "#c8c8c0", metal=0.9, rough=0.25), parent=st, seg=16)
    rod("stetoskop_selang", (0, 0, 0.01), (0.05, 0.25, 0.3), 0.006, hitam, parent=st)
    scn.frame_set(1); bpy.context.view_layer.update(); pegang(DK, "R", st, dz=-0.04)
    a, b = RANGE["24f"][0], RANGE["24f"][1]
    lihat(DK, 2, yaw=0.0, pitch=0.35, dur=4)
    lihat(PS, a + 20, yaw=-0.3, pitch=0.0, dur=12)
    pose(DK, a + int((b - a) * 0.5), dur=16, shR=(-1.2, 0.0, 0), elR=0.55)
    ekspresi(PS, a + 30, "senyum", dur=12)
    jendela_l = lampu("cahaya_jendela_klinik", "AREA", 300, "#fff2dc", (0, 1.8, 1.55), ukuran=2.0); arahkan(jendela_l, (0, -1, 0.6))
    isi = lampu("isi_klinik", "AREA", 120, "#ffe8cc", (1.5, -3.2, 2.3), ukuran=2.5); arahkan(isi, (0, 0.2, 0.9))
    cam("24f", (0.1, -3.0, 1.4), (-0.4, 0.2, 1.0), 35, keys_loc=[(1.0, (0.0, -2.3, 1.35))], goyang=0.0012)
    c = bpy.data.objects.get("K24f")
    if c: c.data.clip_end = 800
