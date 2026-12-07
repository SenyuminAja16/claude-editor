"""Set A — langit malam di luar 747, 24 Jun 1982 (1a, 3b, 3j, 4e, 8b). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

1a  "keempat mesin … mati": dekat dua mesin sayap kiri, pendar St. Elmo biru-ungu + nyala jingga di corong, lalu nyala meredup
    dan kipas melambat satu per satu (mesin 1 → 2 terlihat; 3, 4 ikut padam), abu tipis berkilat melintas.
3b  "terbang tinggi di atas Jawa": 747 utuh melaju tenang di atas lautan awan malam, lampu kota Jawa di celah awan, mesin normal.
3j  "meluncur turun seperti pesawat layang": keempat mesin gelap, hidung menunduk, kabut abu melintas di depan lensa.
4e  "hidup lagi … keluar dari awan abu": dari bawah, pesawat keluar dari dasar awan abu ke udara bersih, mesin menyala satu per satu.
8b  "abunya … meleleh di dalam mesin": cermin 1a — abu melintas, pendar menguat (menyambung ke frame pertama).
"""
import math, random
import bpy
from umum import *
import umum as U
import b747 as BJ

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.8, vinyet=0.4, hangat=-0.04, hidup=0.3)
E = {}


def _rentang(n):
    return RANGE[n][:2] if n in RANGE and RANGE[n][2] == SET else None


def bangun():
    global E
    scn.eevee.volumetric_tile_size = "2"; scn.eevee.volumetric_samples = 96; scn.eevee.volumetric_end = 9000
    # malam di atas Jawa — tampilan bersama set I (pemilik 2026-11-22: langit jangan neon; tempat harus terbaca)
    LM = BJ.langit_malam_jawa("lm", awan_z=-1500, seed=3, kota_z=-2600, kilat_shot=None)
    tampak_shot(LM["awan"], ["1a", "3b", "3j", "8b"])
    rim = matahari("rim", 1.6, "#c4c8d8", (math.radians(-60), 0, math.radians(20)))
    E = BJ.pesawat747("ba", (0, 0, 0), 0.0, s=1.0, jendela_nyala=2.6)
    root = E["root"]
    # sinar bulan lembut dari sisi kamera samping (3b, 3j): badan pesawat terbaca tanpa langit dibuat terang
    isi = lampu("isi_bulan_samping", "AREA", 0.0, "#b8c0d8", (40, -110, 40), ukuran=60); arahkan(isi, (20, 0, -5))
    per_shot(isi.data, "energy", {"3b": 2.5e5, "3j": 2.5e5}, bawaan=0.0); isi.data.volume_factor = 0.0   # tak menerangi kabut abu & awan

    # ---- keadaan mesin per shot (0-based: 0 = mesin 1 luar kiri … 3 = mesin 4 luar kanan)
    for n in ("1a", "3b", "3j", "4e", "8b"):
        r = _rentang(n)
        if not r: continue
        a, b = r
        if n == "3b":                       # jelajah normal: nyala kecil, tanpa St. Elmo
            for i in range(4):
                BJ.pijar_ke(E, i, [(a, 0.18)]); BJ.elmo_ke(E, i, [(a, 0.0)], kedip=False)
                BJ.putar_kipas(E, i, a, b, 900, 900)
        elif n == "1a":                     # pendar aneh → padam satu per satu (urut sampai kata "mati")
            mati = [K("1a", "keempat"), K("1a", "mesin"), K("1a", "jet"), K("1a", "mati")]
            for i in range(4):
                BJ.elmo_ke(E, i, [(a, 1.0), (mati[i], 1.0), (mati[i] + 10, 0.35), (b, 0.25)])
                BJ.pijar_ke(E, i, [(a, 1.0), (mati[i] - 2, 1.0), (mati[i] + 8, 0.0)])
                BJ.putar_kipas(E, i, a, mati[i], 900, 760); BJ.putar_kipas(E, i, mati[i] + 2, b, 600, 120)
        elif n == "3j":                     # semua gelap, kipas hanya berputar ditiup angin
            for i in range(4):
                BJ.pijar_ke(E, i, [(a, 0.0)]); BJ.elmo_ke(E, i, [(a, 0.2)])
                BJ.putar_kipas(E, i, a, b, 140, 120)
        elif n == "4e":                     # keluar dari dasar awan abu → menyala satu per satu (4, 3, 1, 2)
            nyala = [K("4e", "keluar"), K("4e", "awan") + 4, K("4e", "dari"), K("4e", "akhirnya")]
            for i in range(4):
                BJ.elmo_ke(E, i, [(a, 0.25), (nyala[i], 0.0)], kedip=False)
                BJ.pijar_ke(E, i, [(a, 0.0), (nyala[i], 0.0), (nyala[i] + 12, 0.9), (b, 0.6)])
                BJ.putar_kipas(E, i, a, nyala[i], 120, 160); BJ.putar_kipas(E, i, nyala[i] + 2, b, 300, 900)
        elif n == "8b":                     # abu masuk, pendar & nyala menguat (gema 1a)
            for i in range(4):
                BJ.elmo_ke(E, i, [(a, 0.3), (K("8b", "meleleh"), 1.0), (b, 1.0)])
                BJ.pijar_ke(E, i, [(a, 0.4), (K("8b", "meleleh"), 1.0), (b, 1.1)])
                BJ.putar_kipas(E, i, a, b, 800, 900)

    # ---- sikap pesawat per shot: datar (1a, 3b, 8b), hidung menunduk (3j), keluar dari awan (4e)
    per_shot(root, "rotation_euler", {"3j": (0.0, 0.10, 0.0), "4e": (0.0, 0.07, 0.0)}, bawaan=(0, 0, 0))
    per_shot(root, "location", {"4e": (0, 0, -420)}, bawaan=(0, 0, 0))
    if _rentang("3j"):
        a, b = _rentang("3j")
        kunci(root, "location", [(a, (0, 0, 0)), (b, (60, 0, -10))])
    if _rentang("4e"):
        a, b = _rentang("4e")
        kunci(root, "location", [(a, (0, 0, -420)), (b, (80, 0, -470))])

    # ---- awan abu tipis kecokelatan di sekitar pesawat (1a, 3j, 8b) — DASAR awan abu di z −430 untuk 4e
    abu = BJ.awan_volume("awan_abu", (0, 0, -10), (500, 500, 160), kepadatan=0.006, warna="#a89480", skala=12.0, ambang=0.42, tajam=4.0, seed=2.0)
    per_shot(abu, "hide_render", {"3b": True, "4e": True}, bawaan=False)
    dasar = BJ.awan_volume("dasar_abu", (0, 0, -300), (5000, 5000, 140), kepadatan=0.008, warna="#8a7a6a", skala=8.0, ambang=0.45, tajam=5.0, seed=5.0, emisi="#2a241e", emisi_kuat=0.06)
    tampak_shot(dasar, ["4e"])
    for n, pusat, arah in (("1a", (8, 14, -2), (-1, 0.1, 0)), ("8b", (8, 14, -2), (-1, 0.1, 0)), ("3j", (-30, -50, 0), (-1, 0, 0.15))):
        r = _rentang(n)
        if not r: continue
        g = BJ.abu_lewat("abu_" + n, pusat, (22, 18, 8), r[0], r[1], arah=arah, kecepatan=70, n=420, seed=len(n) + ord(n[0]))
        tampak_shot(g, [n])

    # ---- kamera
    # 1a / 8b: dari belakang sayap kiri, menyusuri sayap ke dua mesin kiri; ujung sayap & lampu navigasi di tepi
    cam("1a", (34, 30, -1.0), (3.0, 15.0, -3.2), 32, keys_loc=[(1.0, (28, 27, -1.6))], keys_tgt=[(1.0, (2.0, 16.0, -3.4))],
        dof=(E["mesin"][1]["bibir"], 5.6), goyang=0.003, roll=0.04)
    cam("8b", (28, 27, -1.6), (2.0, 16.0, -3.4), 32, keys_loc=[(1.0, (34, 30, -1.0))], keys_tgt=[(1.0, (3.0, 15.0, -3.2))],
        dof=(E["mesin"][1]["bibir"], 5.6), goyang=0.003, roll=0.04)
    # 3b: samping depan, ikut pesawat pelan; awan & lampu kota di bawah
    cam("3b", (95, -120, 18), (0, 0, -6), 50, keys_loc=[(1.0, (70, -128, 14))], dof=None, goyang=0.0015)
    # 3j: samping, ikut turun; kabut abu melintas di depan lensa
    cam("3j", (-10, -105, 6), (5, 0, -4), 50, keys_loc=[(1.0, (40, -105, -6))], keys_tgt=[(1.0, (60, 0, -14))], dof=None, goyang=0.002, roll=-0.05)
    # 4e: dari bawah depan, kamera naik pelan; lampu kota terang di bawah
    cam("4e", (60, -115, -400), (5, 0, -440), 35, keys_loc=[(1.0, (95, -112, -415))], keys_tgt=[(1.0, (70, 0, -470))], dof=None, goyang=0.0015)
