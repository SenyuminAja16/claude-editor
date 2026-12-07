"""Set J — stadion lama Indonesia (generik), malam (7a teras beton, 7b tribun campuran). Oval berlintasan, tribun beton berundak.
Sisi +Y: x > 0 teras beton tanpa kursi (suporter berdiri bernyanyi, bendera besar, drum), x < 0 berkursi (penonton duduk).
Lampu sorot putih kehijauan, langit biru tua (bukan neon). Kaus warna klub generik tanpa logo."""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.38, hangat=-0.02, hidup=0.3)
DK = dict(L=42.195, R=36.5)
BAJU = ["#f08a1a", "#f08a1a", "#f08a1a", "#1f4fb0", "#20242c", "#e8e6e0", "#f08a1a", "#c8202a"]
KULIT = ["#c9a283", "#b98a68", "#a8754f", "#dcb89c", "#8a5a3c"]


def bangun():
    rr = random.Random(77)
    Langit("#3e4a6e", "#26304e", "#121a32", 3.0)
    SD.lapangan("lapangan_j")
    box("apron_j", (400, 400, 0.1), (0, 0, -0.08), mat_foto("apron_beton_j", "Concrete034", 0.5, tint="#8a8a84", tint_kuat=0.6, kotor=0.2), bevel=0)
    SD.lintasan("lintasan_j", 0.0, 9.8, warna="#8a4a3a", **DK)
    beton = mat_foto("beton_j", "Concrete034", 0.5, tint="#a8a69e", tint_kuat=0.55, kotor=0.25, kotor_bawah=0.2)
    t, inf = SD.tribun_sapu("tribun_j", "oval", 12.0, 28, dalam=0.8, naik=0.42, z0=1.0, m=beton, dinding_depan=1.4, dinding_belakang=2.0, **DK)
    duduk_sektor = lambda x, y: x < -1.0 and y > 0
    berdiri_sektor = lambda x, y: not (x < -1.0 and y > 0) and not (6.5 < x < 16.0 and y < DK["R"] + 15.5 and y > 0)
    SD.isi_tribun("j_kursi", "oval", inf, jarak=0.5, warna_kursi=lambda i, r, x, y: ("#2a5ab8", "#2452a8")[(i + r) % 2], penonton=0.45,
                  berdiri=0.0, baju=BAJU, kulit=KULIT, seed=5, sektor=duduk_sektor, amp=0.01, **DK)
    SD.isi_tribun("j_teras", "oval", inf, jarak=0.48, penonton=0.9, berdiri=1.0, baju=BAJU, kulit=KULIT, seed=6, sektor=berdiri_sektor,
                  amp=0.08, kursi=False, **DK)
    # pagar tribun (besi + kawat) di depan tribun
    pm = mat("pagar_j", "#5a6a72", metal=0.5, rough=0.45); km = mat("kawat_j", "#6a7a82", metal=0.6)
    tb = [(x, y, 1.4) for x, y, _, _ in SD.denah("oval", 11.6, n_busur=24, **DK)]
    SD.pagar_kawat("pagar_j", tb + [tb[0]], 2.2, pm, km, tiap=3.0, mata=0.2)
    # bendera besar di atas kerumunan berdiri + bendera bertiang
    yb = DK["R"] + 12.0
    PR.bendera_kain("bendera_raksasa", 16.0, 7.0, (14.0, yb + 7.0, 6.8), "#f08a1a", rot=(math.radians(-68), 0, 0), kuat=0.35, cepat=0.8,
                    garis="#1f4fb0")
    for k in range(5):
        x = 4 + k * 5.5; y = yb + 4 + (k % 2) * 4; z = 1.0 + ((y - yb) / 0.8) * 0.42
        rod(f"tiang_bendera_j{k}", (x, y, z), (x, y, z + 4.5), 0.03, mat("tiang_j", "#d8d8d8"))
        PR.bendera_kain(f"bendera_j{k}", 2.4, 1.5, (x + 1.25, y, z + 3.7), rr.choice(["#f08a1a", "#1f4fb0", "#e8e6e0"]), kuat=0.3, cepat=1.6,
                        garis=rr.choice(["#1f4fb0", "#f08a1a"]))
    # drum + penabuh di baris depan teras
    for k in range(4):
        o2, z2 = inf[2]; o1, z1 = inf[1]
        x = 8 + k * 2.2; y = DK["R"] + o2 + 0.1; z = z2
        G(cyl(f"drum{k}", 0.32, 0.5, (x, DK["R"] + o1 + 0.05, z1 + 0.33), mat("drum_" + str(k % 2), ("#c8202a", "#1f4fb0")[k % 2], rough=0.4),
              rot=(math.pi / 2, 0, 0), seg=24), 0.004)
        P_ = T(f"Penabuh{k}", (x, y, z), 0.0, baju="#f08a1a", kulit=rr.choice(KULIT), celana="#20242c")
        if "7a" in SET_SHOTS:
            a, b, _ = RANGE["7a"]
            for j, f in enumerate(range(a - 10, b + 10, 8)):
                pose(P_, f, dur=4, overshoot=0, shR=(-1.0 - 0.5 * (j % 2), 0.2, 0), elR=1.2, shL=(-1.0 - 0.5 * ((j + 1) % 2), 0.2, 0), elL=1.2)
    # menara lampu sorot (putih kehijauan)
    for k, (x, y) in enumerate(((95, 75), (-95, 75), (95, -75), (-95, -75))):
        SD.menara_lampu(f"menara_j{k}", (x, y, 0), tinggi=45, arah_ke=(0, 0, 0), energi=1.0e6, warna="#e6fff0")
    # kamera
    cam("7a", (2.0, yb - 9.0, 1.8), (10.0, yb + 6.0, 5.0), 40, keys_loc=[(1.0, (8.0, yb - 9.0, 1.9))], keys_tgt=[(1.0, (16.0, yb + 6.0, 5.0))],
        goyang=0.0015)
    cam("7b", (-12.0, DK["R"] + 1.5, 3.0), (-10.0, yb + 10.0, 6.0), 40, keys_loc=[(1.0, (8.0, DK["R"] + 1.5, 3.0))],
        keys_tgt=[(1.0, (10.0, yb + 10.0, 6.0))], goyang=0.001)
