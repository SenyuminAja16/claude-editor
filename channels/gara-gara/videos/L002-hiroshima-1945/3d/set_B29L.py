"""Set B29L — B-29 dari luar. Babak 1: 1b (malam di atas Pasifik) · 1e (menjelang fajar 6 Agustus 1945).
Shot B29L lain (12j, 13k, 14f…, 15c…, 17d, 17e, 20b, 20e) ditambahkan saat babaknya dibangun.
Pesawat diam di titik asal (hidung −Y); laut & awan bergeser +Y ±97 m/dtk (jelajah B-29) supaya terasa melaju.
Langit malam: biru tua kehitaman, bintang, bulan kecil, awan kelabu-perak (pemilik 2026-11-22: bukan neon).
"""
import math
import bpy
from umum import *
import umum as U
import b29 as B

SELESAI = dict(bloom_kuat=0.55, bloom_ambang=0.9, vinyet=0.4, hangat=-0.03, hidup=0.28)


def bangun():
    scn.eevee.volumetric_end = 9000
    LM = B.langit_malam_pasifik("lp", awan_z=-900, laut_z=-3000)
    LM["langit"].atur({"1e": ("#6a4050", "#141a34", "#04060e", 1.0)})       # garis fajar ungu-jingga tipis di cakrawala
    E = B.b29("enola", (0, 0, 0), 0.0)
    B.putar_prop(E, 1, END, rpm=1500)
    # rim cahaya bulan di badan perak + sedikit isi dari sisi kamera
    isi = lampu("isi_bulan", "AREA", 1.2e5, "#b8c0d8", (60, -40, 60), ukuran=40); arahkan(isi, (0, 0, 0))
    # awan & laut melaju ke belakang
    gerak = empty("gerak_dunia", (0, 0, 0))
    LM["awan"].parent = gerak; LM["laut"].parent = gerak
    kunci(gerak, "location", [(1, (0, 0, 0)), (END, (0, 97.0 * END / 30, 0))], "LINEAR")
    # gugus awan dekat (LD) yang lewat di bawah/samping kamera
    import b747 as BJ
    dekat = BJ.awan_volume("awan_dekat", (0, 0, -70), (1500, 3000, 60), kepadatan=0.03, warna="#9a9eaa", skala=6.0, ambang=0.62, tajam=5.0, seed=9.0)
    dekat.parent = gerak
    # kamera
    cam("1b", (70, 10, 28), (0, 0, -2), 35, keys_loc=[(1.0, (68, 2, 27))], goyang=0.002)
    cam("1e", (-48, -95, 22), (0, 0, 0), 28, keys_loc=[(1.0, (-62, -125, 30))], goyang=0.002)

    import b29l_siang
    b29l_siang.bangun_siang(LM, E, [n for n in SET_SHOTS if n in ("1b", "1e")])
