"""Set E — ruang pelatihan awak 1990-an (3c): pengajar menunjuk papan kapur "TENANG · TURUTI · TUNDA", awak berseragam lama mencatat,
sorot proyektor berdebu. Kamera dari belakang kelas, geser pelan menyusuri barisan (kepala awak buram di depan)."""
import math, random
import bpy
from umum import *
import umum as U
import pesawat as PS

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.45, hangat=0.06)


def bangun():
    rr = random.Random(5)
    Langit("#d8d0bc", "#d8d0bc", "#c8c0aa", 0.3)
    lantai = mat_foto("lantai_kelas", "Planks037A", 0.6, tint="#a08060", tint_kuat=0.3, kotor=0.4)
    box("lantai", (9, 9, 0.1), (0, 0, -0.05), lantai, bevel=0)
    dinding = mat("dinding_kelas", "#cfc3a8", rough=0.85)
    for nm, sz, lc in (("d_depan", (9, 0.15, 3.2), (0, -3.5, 1.6)), ("d_kiri", (0.15, 9, 3.2), (-3.6, 0, 1.6)), ("d_kanan", (0.15, 9, 3.2), (3.6, 0, 1.6)),
                       ("d_belakang", (9, 0.15, 3.2), (0, 4.0, 1.6))):
        G(box(nm, sz, lc, dinding, bevel=0), 0.006)
    box("plafon", (9, 9, 0.08), (0, 0, 3.2), mat("plafon_kelas", "#e8e2d0", rough=0.9), bevel=0)
    # papan kapur + bingkai kayu
    pt = bidang("papan", 2.6, 1.3, (0, -3.39, 1.55), mat_gambar("papan_m", tekstur("papan_tulis.png"), rough=0.85), rot=(0, 0, math.pi))
    kayu = mat_textured("kayu_bingkai", "#7a5634", "#6a4a2c", "wood", 6)
    G(box("bingkai_papan", (2.75, 0.06, 1.45), (0, -3.44, 1.55), kayu, bevel=0.01), 0.008)
    # neon + jendela tinggi kiri berkerai
    for x in (-1.5, 1.5):
        box(f"neon{x}", (0.25, 1.6, 0.05), (x, 0, 3.14), mat("neon_k", "#ffffff", emit="#f0f4ff", strength=4.0), bevel=0)
        L = lampu(f"neon_l{x}", "AREA", 90, "#eef2ff", (x, 0, 3.05), ukuran=1.2); arahkan(L, (x, 0, 0))
    for y in (-1.5, 1.0):
        box(f"jendela{y}", (0.04, 1.2, 1.1), (-3.52, y, 1.9), mat("jendela_k", "#f6e8c8", emit="#ffe8c0", strength=2.5), bevel=0)
        for k in range(9):
            box(f"kerai{y}_{k}", (0.03, 1.22, 0.04), (-3.48, y, 1.4 + k * 0.12), mat("kerai_k", "#e8dcc0"), rot=(0.5, 0, 0), bevel=0)
    # proyektor overhead di meja depan + sorotnya (spot + kabut berdebu)
    box("meja_depan", (1.2, 0.6, 0.6), (1.2, -2.2, 0.3), kayu, bevel=0.02)
    G(box("ohp", (0.35, 0.35, 0.2), (1.2, -2.2, 0.7), mat("ohp", "#5a5a60", rough=0.4), bevel=0.02), 0.004)
    sp = lampu("sorot_ohp", "SPOT", 250, "#fff6e0", (1.2, -2.2, 1.05), ukuran=0.03); sp.data.spot_size = 0.5; sp.data.spot_blend = 0.4
    arahkan(sp, (0.0, -3.4, 1.6))
    kabut("kabut_kelas", (7, 7, 3), (0, 0, 1.5), 0.012, "#fff4e0")
    pass  # debu dibuang (pemilik 2026-11-21: tanpa pernik putih) — debu("debu_kelas", (1.0, -2.8, 1.6), (1.2, 1.2, 1.0), n=60, warna="#fff4e0")
    # kursi lipat + awak (pakaian lama: biru tua & krem), pengajar berkemeja + dasi
    kursi_m = mat("kursi_lipat", "#6a6e74", rough=0.5, metal=0.3)
    awak = []
    for r_ in range(3):
        for c_ in range(4):
            x = -1.65 + c_ * 1.1; y = -0.6 + r_ * 1.1
            G(box(f"kl{r_}{c_}", (0.45, 0.42, 0.04), (x, y, 0.15), kursi_m, bevel=0.01), 0.003)
            G(box(f"kls{r_}{c_}", (0.45, 0.04, 0.45), (x, y + 0.22, 0.43), kursi_m, bevel=0.01), 0.003)
            if (r_, c_) in ((2, 1), (1, 3)): continue
            P_ = T(f"Awak{r_}{c_}", (x, y + 0.02, 0), 0.0, kulit=rr.choice(["#e2bc98", "#c99a76", "#a8754f", "#8d5b3c"]),
                   baju=rr.choice(["#24345a", "#24345a", "#d8cbb0", "#f2f2ee"]), celana="#24345a",
                   gaya_rambut=rr.choice(["short", "bun", "side"]), rambut=rr.choice(["#1b1b1b", "#5a4030", "#2a2018"]))
            PS.duduk(P_, 1, shR=(-0.7, 0.05, 0), elR=1.3)
            awak.append(P_)
    guru = T("Pengajar", (-0.6, -2.9, 0), 0.6, kulit="#c99a76", baju="#e8e4dc", celana="#3a3a40", kumis="#3a2a20", rambut="#3a2a20")
    a, b, _ = RANGE["3c"]
    seketika(guru, a, shL=(-1.6, 0.3, 0.2), elL=0.1, neck=(0, 0, 0.6)); ekspresi_seketika(guru, a, "fokus")
    for k in range(3):
        pose(guru, a + 30 + k * 50, dur=10, shL=(-1.5 - 0.15 * k, 0.25, 0.2), elL=0.12)
    for j, P_ in enumerate(awak):
        f = a + 10 + (j * 13) % 70
        lihat(P_, f, yaw=0, pitch=-0.35, dur=8); lihat(P_, f + 40, yaw=0.2, pitch=0.1, dur=10)
    cam("3c", (1.7, 3.3, 2.25), (-0.1, -3.2, 1.35), 32, keys_loc=[(1.0, (0.7, 3.3, 2.2))], dof=(guru["head"], 2.8), goyang=0.0015)
