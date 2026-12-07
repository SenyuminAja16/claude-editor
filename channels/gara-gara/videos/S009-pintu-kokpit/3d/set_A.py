"""Set A — lorong depan kabin A320, pagi 24 Maret 2015 (1a, 1b, 5c, 5e, 5f). Kit: pesawat.py + kabin.py (era 2015).

1a  frame 0 bergerak: kapten (dari belakang) menggedor pintu kokpit, pramugari di belakangnya menutup mulut, penumpang baris depan menoleh
1b  close-up papan tombol: LED merah tetap, jari kapten menekan (tombol tak terbaca)
5c  kapten keluar dari kokpit ke lorong, pintu menutup di belakangnya — diintip dari dapur lewat celah tirai
5e  kapten menekan papan tombol, mengetuk, lalu menggedor; pramugari mengangkat interfon
5f  lebar dari tengah kabin: kapten terdiam di depan pintu, pramugari memegang bahunya
ATURAN: kopilot tidak pernah terlihat; kapten generik dari belakang/samping (storyboard.md "Aturan khusus").
"""
import math
import bpy
from umum import *
import umum as U
import pesawat as PS
import pustaka as PK
import kabin as KB

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.5, hangat=0.10)
OBJ = {}
TOMBOL = (0.72, 0.085, 1.13)


def gedor(P, f0, f1, sisi="R", tiap=9, keras=True):
    """Pukulan sisi kepalan berulang ke pintu (lengan maju-mundur), tak serempak sedikit."""
    f = f0; k = 0
    while f + tiap < f1:
        maju = (-1.45, 0.15, 0.0) if keras else (-1.25, 0.1, 0.0)
        pose(P, f, dur=3, overshoot=0, **{"sh" + sisi: maju, "el" + sisi: 0.25})
        pose(P, f + 4, dur=4, overshoot=0, **{"sh" + sisi: (-1.0, 0.2, 0.0), "el" + sisi: 0.9})
        f += tiap + (k % 2); k += 1


def bangun():
    global OBJ
    OBJ = KB.bangun("2015", baris=7, isi=0.7, langit="#e9f1fb", kuat_langit=1.8, seed=15,
                    dunia=("#f6efe2", "#cfe0f0", "#7aa4d4", 0.5), terang=0.35, lampu_baca=0.1)
    # sorot matahari pagi miring lewat jendela pintu L1 + debu di sorotnya
    s = lampu("sorot_pagi", "SPOT", 1600, "#ffe2b0", (-1.95, 0.85, 1.6), ukuran=0.05)
    s.data.spot_size = 0.55; s.data.spot_blend = 0.6; arahkan(s, (0.4, 1.2, 0.0))
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_pagi", (-0.6, 1.0, 1.0), (1.6, 1.4, 1.6), n=70, warna="#fff3dc")
    led = OBJ["sekat"]["led"]
    kp = PS.pilot("Kapten15", (0.05, 0.5, 0), 0.0, kulit="#e2bc98", rambut="#6a4a30")
    pr = PS.pramugari("Pram15", (-0.38, 1.05, 0), -0.2, kulit="#e0b896", warna="#2a3550", rambut="#4a3020")
    OBJ["kapten"], OBJ["pram"] = kp, pr
    keys_led = [(1, "merah")]
    e = OBJ["sekat"]["engsel"]
    for n in SET_SHOTS:   # pintu tertutup di awal setiap shot (5c mulai sedikit terbuka)
        a = RANGE[n][0]
        e.rotation_euler = (0, 0, -1.55 if n == "5c" else 0.0); e.keyframe_insert("rotation_euler", frame=a)
        U.atur_interp(e, "rotation_euler", [a], "CONSTANT")
    # penumpang dua baris depan menoleh ke depan saat ribut (1a, 5e, 5f)
    depan = [P_ for b_, i, P_ in OBJ["penumpang"] if b_ <= 2]

    if "1a" in SET_SHOTS:
        a, b, _ = RANGE["1a"]
        pindah(kp, a, (0.0, 0.6, 0), 0.5); pindah(pr, a, (-0.38, 1.12, 0), -0.2)
        seketika(kp, a, shR=(-1.0, 0.2, 0), elR=0.9, spine=(0.12, 0, 0)); ekspresi_seketika(kp, a, "tegang")
        gedor(kp, a + 1, b + 2, tiap=8)
        seketika(pr, a, shL=(-2.2, 0.35, 0.3), elL=1.9); ekspresi_seketika(pr, a, "takut")
        for j, P_ in enumerate(depan):
            lihat(P_, a + 3 + j * 4, yaw=0.0, pitch=0.15, dur=8); ekspresi(P_, a + 5 + j * 4, "khawatir")
    if "1b" in SET_SHOTS:
        a, b, _ = RANGE["1b"]
        pindah(kp, a, (0.3, 0.44, 0), -0.6); ekspresi_seketika(kp, a, "tegang")
        PK.raih(kp, "R", TOMBOL, a + 2, dur=17, ujung=(0, 0, -0.07))   # lebih pelan: dulu tangan muncul dalam 2 frame (v2 QA)
        pose(kp, a + 22, dur=4, overshoot=0, elR=0.7)
        PK.raih(kp, "R", (TOMBOL[0] + 0.02, TOMBOL[1], TOMBOL[2] - 0.03), a + 30, dur=5, ujung=(0, 0, -0.07))
    if "5c" in SET_SHOTS:
        a, b, _ = RANGE["5c"]
        pindah(kp, a, (0.03, -0.8, 0), math.pi); ekspresi_seketika(kp, a, "netral")
        pindah(pr, a, (-0.85, 0.55, 0), -1.2)
        jalan(kp, a + 2, a + 40, (0.03, -0.8, 0), (0.05, 0.8, 0), langkah=9, rotz=math.pi)
        KB.tutup_pintu(OBJ, a + 42, dur=12)
    if "5e" in SET_SHOTS:
        a, b, _ = RANGE["5e"]
        pindah(kp, a, (0.05, 0.62, 0), 0.5); pindah(pr, a, (-0.4, 1.15, 0), -0.3)
        ekspresi_seketika(kp, a, "khawatir")
        f_ketuk = K("5e", "mengetuk"); f_gedor = K("5e", "menggedor")
        gedor(kp, f_ketuk, f_gedor, tiap=10, keras=False)
        ekspresi(kp, f_gedor - 4, "tegang")
        gedor(kp, f_gedor, b + 2, tiap=7)
        seketika(pr, a, shL=(-2.4, 0.5, 0.2), elL=2.1, neck=(0, 0, 0.3)); ekspresi_seketika(pr, a, "khawatir")
        for j, P_ in enumerate(depan):
            lihat(P_, f_gedor + j * 3, yaw=0.0, pitch=0.12, dur=8)
    if "5f" in SET_SHOTS:
        a, b, _ = RANGE["5f"]
        pindah(kp, a, (0.15, 0.62, 0), 0.0); pindah(pr, a, (-0.32, 0.98, 0), -0.5)
        seketika(kp, a, shR=(-0.2, 0.1, 0), elR=0.3, spine=(0.1, 0, 0), neck=(0.2, 0, 0)); ekspresi_seketika(kp, a, "khawatir")
        PK.raih(pr, "L", (-0.08, 0.7, 1.0), a + 6, dur=14, ujung=(0, 0, -0.06))
        ekspresi_seketika(pr, a, "khawatir")
    PS.led_atur(led, keys_led)

    roll = 0.04
    cam("1a", (0.98, 0.32, 1.5), (-0.1, 0.45, 1.25), 18, keys_loc=[(1.0, (0.95, 0.36, 1.48))], dof=(kp["head"], 1.4), goyang=0.004, roll=roll)
    cam("1b", (0.98, 0.62, 1.36), (0.74, 0.07, 1.13), 40, keys_loc=[(1.0, (0.97, 0.58, 1.35))], dof=(OBJ["sekat"]["papan"], 1.8), goyang=0.002)
    cam("5c", (-0.85, 2.1, 1.5), (0.05, -0.1, 1.1), 35, dof=(kp["head"], 2.8), goyang=0.0012)
    cam("5e", (0.98, 0.34, 1.0), (-0.05, 0.45, 1.3), 16, keys_loc=[(1.0, (0.95, 0.38, 1.03))], dof=(kp["head"], 1.6), goyang=0.004, roll=0.05)
    cam("5f", (0.1, 4.2, 1.6), (0.0, 0.5, 1.1), 35, keys_loc=[(1.0, (0.1, 4.7, 1.62))], dof=(kp["head"], 3.0), goyang=0.0015)
