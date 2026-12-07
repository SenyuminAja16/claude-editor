"""Set I — langit malam di luar 747 kedua (Singapore Airlines), Juli 1982 (5a, 5b). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

5a  "Tiga minggu kemudian, pesawat Singapore Airlines kena juga": 747 lain (putih, garis kuning keemasan, tanpa tulisan/logo) di
    malam yang sama dengan set A (langit gelap berbintang, awan perak, lampu kota) menembus kabut abu cokelat; St. Elmo menari di keempat mesin.
5b  "Dua mesinnya mati": dari belakang atas ekor — keempat mesin terlihat; dua mesin dalam (2 & 3) padam gelap satu per satu,
    dua luar tetap menyala.
"""
import math, random
import bpy
from umum import *
import umum as U
import b747 as BJ

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.8, vinyet=0.42, hangat=0.02, hidup=0.3)


def bangun():
    scn.eevee.volumetric_tile_size = "2"; scn.eevee.volumetric_samples = 96; scn.eevee.volumetric_end = 9000
    # malam di atas Jawa — SAMA dengan set A (pemilik 2026-11-22: "ini ada dimana?" → tempat harus langsung terbaca)
    LM = BJ.langit_malam_jawa("lm", awan_z=-1100, seed=11, kota_z=-2300, bulan_arah=(50, -40), bulan_pos=(2400, -3000, 1500))
    matahari("rim", 1.6, "#c4c8d8", (math.radians(-50), 0, math.radians(160)))
    E = BJ.pesawat747("sq", (0, 0, 0), 0.0, s=1.0, badan="#f6f3ea", perut="#c8c4bc", garis="#d8a030", aksen="#1f3354", ekor="#d8a030",
                      jendela_nyala=2.0)
    # abu = kabut cokelat-kelabu yang ditembus pesawat (bukan langit merah)
    BJ.awan_volume("abu_sq", (0, 0, 0), (900, 900, 220), kepadatan=0.004, warna="#a89480", skala=10.0, ambang=0.45, tajam=4.0, seed=8.0)
    isi = lampu("isi_bulan_samping", "AREA", 2.5e5, "#b8c0d8", (90, -110, 40), ukuran=60); arahkan(isi, (0, 0, 0)); isi.data.volume_factor = 0.0
    if "5a" in SET_SHOTS:
        a, b, _ = RANGE["5a"]
        for i in range(4):
            BJ.elmo_ke(E, i, [(a, 0.6), (b, 1.0)]); BJ.pijar_ke(E, i, [(a, 0.7), (b, 0.9)]); BJ.putar_kipas(E, i, a, b, 900, 880)
        g = BJ.abu_lewat("abu_5a", (40, 0, 0), (40, 40, 12), a, b, arah=(-1, 0, 0), kecepatan=90, n=300, seed=51)
        tampak_shot(g, ["5a"])
    if "5b" in SET_SHOTS:
        a, b, _ = RANGE["5b"]
        f = K("5b", "mati")
        mati = {1: f - 10, 2: f + 2}            # satu mesin padam di tiap sayap (terlihat dari sudut kamera)
        for i in range(4):
            if i in mati:
                BJ.pijar_ke(E, i, [(a, 1.0), (mati[i], 1.0), (mati[i] + 8, 0.0)]); BJ.elmo_ke(E, i, [(a, 0.8), (mati[i] + 6, 0.2)])
                BJ.putar_kipas(E, i, a, mati[i], 900, 700); BJ.putar_kipas(E, i, mati[i] + 2, b, 500, 200)
            else:
                BJ.pijar_ke(E, i, [(a, 1.0), (b, 1.0)]); BJ.elmo_ke(E, i, [(a, 0.6), (b, 0.6)]); BJ.putar_kipas(E, i, a, b, 900, 900)
    cam("5a", (130, -90, 22), (0, 0, 0), 40, keys_loc=[(1.0, (100, -80, 18))], dof=None, goyang=0.002)
    cam("5b", (60, -6, 30), (0, 0, -4), 30, keys_loc=[(1.0, (55, -5, 27))], dof=None, goyang=0.003, roll=0.03)
