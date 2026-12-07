"""Set L — Jakarta International Stadium (7e). Bentuk asli (sumber/ref-visual/jis1.jpg, jis2.jpg): mangkuk persegi bersudut
membulat tanpa lintasan, tribun tiga tingkat curam dekat lapangan, kursi jingga, fasad abu antar-tingkat, balkon kaca, atap rangka
baja putih (space frame) menaungi semua tribun, tengah terbuka; cahaya sore masuk dari bukaan atap, bayangan rangka di kursi.
"""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2, vinyet=0.32, hangat=0.06, hidup=0.3)
DK = dict(a=60.0, b=42.0, rc=11.0)


def jingga(i, r, x, y):
    return ("#f2843a", "#f58f45", "#ec7a30", "#f69a52")[(i * 3 + r) % 4]


def bangun():
    SD.langit_awan("#f2dcc0", "#c9d8e6", "#7fa6cc", cakupan=0.4, kuat=1.0)
    matahari("matahari_jis", 4.5, "#ffe2b8", (math.radians(52), 0, math.radians(15)), sudut=0.015)
    SD.lapangan("lapangan_jis", luas=(124, 88))
    beton = mat("beton_jis", "#b7b8b8", rough=0.75)
    fas = mat("fasad_tingkat_jis", "#cfd0d0", rough=0.6)
    aisle = lambda x, y: (int((math.atan2(y, x) + math.pi) / (2 * math.pi) * 160) % 8) != 0
    tingkat = [(0.0, 20, 0.8, 0.45, 1.0), (14.0, 16, 0.85, 0.62, 14.0), (25.5, 22, 0.9, 0.72, 27.5)]
    zt_top = 0
    for k, (o0, br, dl, nk, z0) in enumerate(tingkat):
        t, inf = SD.tribun_sapu(f"jis{k}", "persegi", o0, br, dalam=dl, naik=nk, z0=z0, m=beton, dinding_depan=1.1 if k == 0 else 1.4,
                                dinding_belakang=3.0, **DK)
        SD.isi_tribun(f"jis{k}", "persegi", inf, jarak=0.5, warna_kursi=jingga, sektor=aisle, **DK)
        if k:
            SD.cincin(f"fasad_jis{k}", "persegi", o0 - 0.05, o0 - 0.05, z0 - 3.4, z0 + 0.4, fas, **DK)
        zt_top = z0 + br * nk
    # balkon VIP kaca di antara tingkat 2 dan 3
    SD.cincin("balkon_kaca", "persegi", 25.3, 25.3, 24.6, 27.0, mat("kaca_jis", "#8fb0c4", metal=0.4, rough=0.08,
              emit="#fff2d8", strength=0.4), **DK)
    # dinding belakang tingkat 3 dengan kisi
    SD.cincin("dinding_jis", "persegi", 46.0, 46.0, 27.0, 60.0, mat_foto("kisi_jis", "Metal041B", 0.4, tint="#c9cacb", tint_kuat=0.5), **DK)
    # atap: penutup buram di luar, rangka ruang putih menjorok sampai di atas tepi lapangan
    rk = mat("rangka_jis", "#f2f3f4", metal=0.55, rough=0.28)
    SD.cincin("penutup_jis", "persegi", 18.0, 47.0, 61.5, 60.0, mat("penutup_jis", "#c9cdd2", metal=0.2, rough=0.5), tebal=0.4, **DK)
    SD.rangka_ruang("rangka_jis", "persegi", -6.0, 47.0, 62.0, 60.5, rk, sel=4.0, tebal=0.14, lapis=3.0, **DK)
    for k, (x, y, nx, ny) in enumerate(SD._rapatkan(SD.denah("persegi", 6.0, **DK), 7.0)):
        box(f"sorot_jis{k}", (1.0, 0.5, 0.45), (x, y, 58.6), mat("sorot_jis", "#ffffff", emit="#fff6e0", strength=2.5), bevel=0.05)
    # kolom penopang tepi luar
    for k, (x, y, nx, ny) in enumerate(SD._rapatkan(SD.denah("persegi", 46.5, **DK), 16.0)):
        rod(f"kolom_jis{k}", (x, y, 0), (x, y, 61.5), 0.9, mat("kolom_jis", "#e2e3e4", rough=0.4))
    # pinggir lapangan: rel & tangga baja seperti foto acuan
    SD.cincin("tepi_jis", "persegi", -3.0, -0.2, 0.02, 0.02, mat("tepi_jis", "#3a4248", rough=0.8), **DK)

    # ---------------- kamera: rendah dari lapangan, naik menyusuri tingkat tribun utara (+Y)
    cam("7e", (-12.0, 18.0, 1.3), (6.0, 60.0, 18.0), 24, keys_loc=[(1.0, (-8.0, 22.0, 5.0))], keys_tgt=[(1.0, (10.0, 62.0, 34.0))],
        goyang=0.0012)
