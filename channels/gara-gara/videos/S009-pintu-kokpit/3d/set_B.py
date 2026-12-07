"""Set B — kabin pesawat masa kini, siang (2a, 4d, 4e, 5a, 7a, 7b). Sumbu & ukuran: pesawat.py (pintu kokpit di y 0, kabin y > 0).

2a  pilot keluar dari kokpit ke toilet depan, pramugari bersiap di samping pintu (diintip dari baris 6 lewat sela kursi)
4d  pintu kokpit tertutup di ujung lorong, LED merah
4e  close-up: tangan pramugari menekan papan tombol, LED hijau berkedip menunggu
5a  sudut rendah dari lantai lorong: pintu tebal kokoh, penumpang lewat menuju toilet
7a  cermin 2a: pilot keluar, pramugari masuk, pintu menutup
7b  close-up papan tombol: hijau → merah, tahan
Tanpa logo maskapai; tombol tak terbaca (storyboard.md "Aturan khusus").
"""
import math
import bpy
from umum import *
import umum as U
import pesawat as PS
import pustaka as PK
import kabin as KB

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.42, hangat=0.12)
OBJ = {}
TOILET = (0.5, 0.75, 0)
DEPAN_PINTU = (0.0, 0.55, 0)


def bangun():
    global OBJ
    OBJ = KB.bangun("kini", baris=9, isi=0.62, langit="#e4eefa", terang=0.42, lampu_baca=0.35)
    for k in range(11):   # sinar matahari miring dari jendela kiri: genangan cahaya hangat di kursi & lorong
        y = 2.55 + k * 0.78
        s_ = lampu(f"sinar{k}", "SPOT", 160, "#ffdcae", (-1.45, y, 1.15), ukuran=0.05); s_.data.spot_size = 0.42; s_.data.spot_blend = 0.35
        arahkan(s_, (0.35, y + 0.45, 0.1))
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_kabin", (0, 3.5, 1.2), (2.4, 5, 1.6), n=60, warna="#ffffff")
    led = OBJ["sekat"]["led"]
    pil = PS.pilot("PilotKini", (0.0, -0.6, 0), math.pi, kulit="#b8865e", kumis="#2a2018")
    pr = PS.pramugari("PramKini", (-0.45, 1.1, 0), 0.0)
    OBJ["pilot"], OBJ["pram"] = pil, pr
    jalan_p = PS.penumpang  # noqa (penumpang berjalan dibuat terpisah di 5a)
    pj = T("PnJalan", (0.0, 3.0, 0), 0.0, kulit="#a8754f", baju="#4a8ab0", celana="#3a3a40")
    OBJ["pj"] = pj
    tampak_shot(pil["root"], ["2a", "7a"])
    tampak_shot(pj["root"], ["5a"])
    keys_led = [(1, "merah")]

    # ---------------- 2a
    if "2a" in SET_SHOTS:
        a, b, _ = RANGE["2a"]
        pindah(pil, a, (0.03, -0.72, 0), math.pi); pindah(pr, a, (-0.62, 1.2, 0), 0.0)
        ekspresi_seketika(pil, a, "netral"); lihat_seketika(pr, a, yaw=0.3)
        keys_led += [(a, "hijau")]
        KB.buka_pintu(OBJ, a - 2, dur=1)
        jalan(pil, a + 10, a + 52, (0.03, -0.72, 0), (0.05, 0.62, 0), langkah=9, rotz=math.pi)
        putar(pil, a + 52, math.pi / 2, dur=10)
        jalan(pil, a + 62, a + 86, (0.05, 0.62, 0), TOILET, langkah=9, rotz=math.pi / 2)
        lihat(pr, a + 30, yaw=0.5, dur=10); ekspresi(pr, a + 34, "senyum")
        pose(pr, a + 60, shR=(-0.5, 0.1, 0), elR=0.6)
    # ---------------- 4d, 4e, 5a: pintu tertutup
    for n in ("4d", "4e", "5a"):
        if n in SET_SHOTS:
            a = RANGE[n][0]
            e = OBJ["sekat"]["engsel"]; e.rotation_euler = (0, 0, 0); e.keyframe_insert("rotation_euler", frame=a)
            U.atur_interp(e, "rotation_euler", [a], "CONSTANT")
    if "4d" in SET_SHOTS:
        a, b, _ = RANGE["4d"]
        pindah(pr, a, (-1.0, 1.3, 0), -1.2)
        keys_led += [(a, "merah")]
    if "4e" in SET_SHOTS:
        a, b, _ = RANGE["4e"]
        pindah(pr, a, (0.3, 0.44, 0), -0.6); lihat_seketika(pr, a, yaw=0.0, pitch=-0.1)
        fp = K("4e", "menekan")
        PK.raih(pr, "R", (0.72, 0.085, 1.13), fp - 10, dur=10, ujung=(0, 0, -0.07))
        keys_led += [(a, "merah"), (fp + 4, "kedip_hijau")]
        pose(pr, fp + 30, shR=(-0.95, 0.05, 0), elR=0.8)
    if "5a" in SET_SHOTS:
        a, b, _ = RANGE["5a"]
        keys_led += [(a, "merah")]
        pindah(pr, a, (-0.8, 1.0, 0), -0.6)
        jalan(pj, a + 2, b, (0.05, 3.0, 0), (0.05, 1.55, 0), langkah=10, rotz=0.0)
    # ---------------- 7a
    if "7a" in SET_SHOTS:
        a, b, _ = RANGE["7a"]
        e = OBJ["sekat"]["engsel"]; e.rotation_euler = (0, 0, 0); e.keyframe_insert("rotation_euler", frame=a - 1)
        U.atur_interp(e, "rotation_euler", [a - 1], "CONSTANT")
        pindah(pil, a, (0.03, -0.72, 0), math.pi); pindah(pr, a, (-0.75, 1.0, 0), 0.0)
        lihat_seketika(pr, a, yaw=0.2)
        keys_led += [(a, "hijau")]
        KB.buka_pintu(OBJ, a - 2, dur=1)
        jalan(pil, a + 8, a + 46, (0.03, -0.72, 0), (0.05, 0.62, 0), langkah=9, rotz=math.pi)
        putar(pil, a + 46, math.pi / 2, dur=9)
        jalan(pil, a + 55, a + 78, (0.05, 0.62, 0), TOILET, langkah=9, rotz=math.pi / 2)
        putar(pr, a + 44, 0.45, dur=8)
        jalan(pr, a + 56, a + 76, (-0.75, 1.0, 0), (0.03, 0.2, 0), langkah=6, rotz=0.78)
        jalan(pr, a + 76, a + 84, (0.03, 0.2, 0), (0.05, -0.25, 0), langkah=3, rotz=0.0)
        jalan(pr, a + 84, a + 94, (0.05, -0.25, 0), (0.35, -0.62, 0), langkah=3, rotz=0.66)
        jalan(pr, a + 94, a + 104, (0.35, -0.62, 0), (0.78, -0.7, 0), langkah=3, rotz=1.75)
        putar(pr, a + 104, 0.0, dur=6)
        kle = OBJ["kokpit"]["kl_engsel"]
        kunci(kle, "rotation_euler", [(a, (-1.57, 0, 0)), (a + 106, (-1.57, 0, 0)), (a + 111, (0, 0, 0))])
        kunci(pr["root"], "location", [(a + 109, (0.78, -0.7, 0)), (a + 114, (0.78, -0.72, 0))]); PS.duduk(pr, a + 112)
        KB.tutup_pintu(OBJ, min(b - 18, a + 112), dur=16)
        keys_led += [(min(b - 18, a + 112) + 16, "merah")]
    # ---------------- 7b
    if "7b" in SET_SHOTS:
        a, b, _ = RANGE["7b"]
        OBJ["kokpit"]["kl_engsel"].rotation_euler = (0, 0, 0); OBJ["kokpit"]["kl_engsel"].keyframe_insert("rotation_euler", frame=a)
        U.atur_interp(OBJ["kokpit"]["kl_engsel"], "rotation_euler", [a], "CONSTANT")
        e = OBJ["sekat"]["engsel"]; e.rotation_euler = (0, 0, 0); e.keyframe_insert("rotation_euler", frame=a)
        U.atur_interp(e, "rotation_euler", [a], "CONSTANT")
        pindah(pr, a, (0.78, -0.72, 0), 0.0); PS.duduk(pr, a)
        keys_led += [(a, "hijau"), (a + int(1.4 * FPS), "merah")]
    PS.led_atur(led, keys_led)

    # ---------------- kamera
    dof_pil = (pil["head"], 2.8)
    cam("2a", (0.1, 5.9, 1.85), (0.05, 0.3, 1.0), 40, keys_loc=[(1.0, (0.08, 5.1, 1.82))], dof=dof_pil, goyang=0.0015)
    cam("4d", (0.05, 3.9, 1.55), (0.0, 0.0, 1.15), 45, keys_loc=[(1.0, (0.05, 3.5, 1.52))], dof=(OBJ["sekat"]["papan"], 2.8), goyang=0.0015)
    cam("4e", (0.98, 0.62, 1.36), (0.74, 0.07, 1.13), 40, keys_loc=[(1.0, (0.97, 0.58, 1.35))], dof=(OBJ["sekat"]["papan"], 2.0), goyang=0.001)
    cam("5a", (0.32, 2.3, 0.22), (0.0, 0.0, 1.25), 28, keys_loc=[(1.0, (0.3, 2.0, 0.24))], dof=(OBJ["sekat"]["papan"], 4.0), goyang=0.0015)
    cam("7a", (-0.1, 5.6, 1.85), (0.0, 0.3, 1.0), 40, keys_loc=[(1.0, (-0.08, 4.8, 1.82))], dof=dof_pil, goyang=0.0015)
    cam("7b", (0.36, 0.36, 1.18), (0.73, 0.066, 1.14), 55, keys_loc=[(1.0, (0.4, 0.33, 1.17))], dof=(OBJ["sekat"]["papan"], 2.0), goyang=0.001)
