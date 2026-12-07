"""Set M — lobi gedung kantor Jakarta, siang hari ini (6b buram · 6e). Satuan meter. Tanpa nama gedung / logo.

Lobi lantai granit mengilap, dinding panel kayu di y 6 dengan meja resepsionis, sofa, tanaman, lampu gantung hangat.
Pintu kaca darurat berpalang di dinding samping x −5 (y 2), membuka KE LUAR (−X) ke selasar terang. 6b: latar buram (DOF) untuk
kartu peraturan HTML. 6e: karyawan berkemeja membawa map mendorong palang dengan pinggul, pintu terbuka, ia keluar.
Kamera 6e: sedang, sejajar, dari samping dalam, 40 mm, ikut gerak.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import pintu as PT

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
rr = random.Random(110)
DX, DY = -5.0, 2.0


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun():
    Langit("#d8d4cc", "#d8d4cc", "#c8c4bc", 0.6)
    G(box("lantai", (14, 12, 0.1), (0, 1, -0.05), P.mat_ubin("granit_lobi", "#d8d0c4", "#ccc4b8", "#b8b0a4", ukuran=1.0, rough=0.08), bevel=0))
    G(box("lantai_luar", (6, 12, 0.1), (DX - 3.0, 1, -0.06), M_("selasar_luar", "#c8c4bc", rough=0.6), bevel=0))
    panel = mat_textured("panel_kayu", "#8a5a32", "#7a4e2a", "wood", 2, rough=0.4)
    box("dinding_blk", (14, 0.2, 4.5), (0, 6, 2.25), panel, bevel=0)
    putih = M_("dinding_putih", "#ece8e0", rough=0.6)
    for nm, sz, lc in (("dk_a", (0.2, 4.1, 4.5), (DX, 4.65, 2.25)), ("dk_b", (0.2, 5.8, 4.5), (DX, -1.53, 2.25)), ("dk_atas", (0.2, 1.2, 2.2), (DX, DY, 3.4))):
        box(nm, sz, lc, putih, bevel=0)
    box("dinding_kanan", (0.2, 12, 4.5), (6.5, 1, 2.25), putih, bevel=0)
    box("plafon", (14, 12, 0.1), (0, 1, 4.5), M_("plafon_lobi", "#f2efe8"), bevel=0)
    # meja resepsionis, sofa, tanaman, lampu gantung
    G(box("meja_resepsionis", (3.2, 0.8, 1.1), (1.2, 4.8, 0.55), M_("resepsionis", "#2a2a2e", rough=0.3), bevel=0.04), 0.008)
    G(box("meja_atas", (3.3, 0.9, 0.05), (1.2, 4.8, 1.12), M_("marmer_atas", "#f0ece4", rough=0.15), bevel=0.01), 0.004)
    P.sofa("sofa", (3.5, 1.0, 0), rotz=math.pi / 2, warna="#4a5a6a")
    for k, (x, y) in enumerate(((-3.8, 5.3), (4.8, 5.3), (5.6, -1.5))): P.tanaman(f"tanaman{k}", (x, y, 0), s=1.4, pot="#3a3a3a")
    for x in (-1.5, 1.2, 3.8):
        G(cyl("lampu_gantung", 0.35, 0.12, (x, 2.5, 3.6), mat("lampu_gantung_lobi", "#f4e8d0", emit="#ffe2b0", strength=4.0), seg=28), 0.004)
        rod("tali_lampu", (x, 2.5, 3.66), (x, 2.5, 4.45), 0.006, M_("tali_hitam", "#1a1a1a"))
        lampu("lampu_gantung_L", "POINT", 220, "#ffd8a0", (x, 2.5, 3.4), ukuran=0.3)
    lampu("isi_lobi", "AREA", 500, "#fff0dc", (0, 1, 4.3), ukuran=8.0)
    # pintu kaca darurat (buka ke −X): rotz −90° → lokal +Y = dunia −X
    D = PT.pintu_darurat("pintu_kaca", (DX, DY, 0), math.radians(90), w=1.1, h=2.25, warna="#7a8288", kaca=False)
    kaca = mat_alpha("kaca_pintu_darurat", "#c8e0e8", 0.25, rough=0.05)
    D["daun"].data.materials[0] = kaca
    eng = D["engsel"]
    al = M_("bingkai_daun", "#7a8288", metal=0.7, rough=0.3)
    for nm, sz, lc in (("bd_k", (0.06, 0.06, 2.24), (0.03, 0, 1.12)), ("bd_n", (0.06, 0.06, 2.24), (1.07, 0, 1.12)),
                       ("bd_b", (1.1, 0.06, 0.12), (0.55, 0, 0.06)), ("bd_a", (1.1, 0.06, 0.06), (0.55, 0, 2.22))):
        G(box("pintu_kaca_" + nm, sz, lc, al, parent=eng, bevel=0.004), 0.003)
    ex = mat_gambar("exit_m", tekstur("exit.png"), emit=2.5)
    G(box("exit_kotak", (0.06, 0.6, 0.26), (DX + 0.12, DY, 2.6), M_("kotak_exit", "#e8e8e8", rough=0.4), bevel=0.01), 0.003)
    bidang("exit_tanda", 0.54, 0.2, (DX + 0.155, DY, 2.6), ex, rot=(0, 0, math.pi / 2))
    box("luar_terang", (0.1, 12, 6), (DX - 2.6, 1, 3), mat("luar_siang", "#ffffff", emit="#f4f0e4", strength=2.4), bevel=0)
    cl = lampu("cahaya_luar", "AREA", 1200, "#fff4e0", (DX - 1.8, DY, 2.6), ukuran=2.5); arahkan(cl, (DX - 0.5, DY, 0))
    # karyawan lain (latar)
    for k, (x, y, rz) in enumerate(((1.0, 5.6, math.pi), (2.6, 2.8, 2.3), (-1.8, 4.6, 0.6))):
        Q = T(f"Staf{k}", (x, y, 0), rz, baju=("#e8eef4", "#2a3a5a", "#f2e8d8")[k], celana="#2a2a32", kulit=("#c8956a", "#8d5b3c", "#b07a52")[k], rambut="#141210", seed=1100 + k)
        if k == 2: P.hijab(Q, "#6a4a6a")
    # 6e: karyawan berkemeja + map mendorong palang dengan pinggul
    a, b, _ = RANGE["6e"]
    Q = T("Karyawan", (DX + 2.4, DY - 0.15, 0), math.radians(-90), baju="#dfe8f2", celana="#2a2a32", kulit="#a8714a", rambut="#141210", seed=1110)
    G(box("dasi_karyawan", (0.05, 0.03, 0.16), (0, -0.215, 0.4), M_("dasi_biru", "#1e3a6a", rough=0.6), parent=Q["spine"], bevel=0.01), 0.002)
    mp = G(box("map", (0.24, 0.03, 0.32), (0, 0, 0), M_("map_biru", "#2a5a9a", rough=0.5), bevel=0.01), 0.002)
    scn.frame_set(a); bpy.context.view_layer.update(); U.pegang(Q, "L", mp, dz=-0.12)
    pose(Q, a - 2, dur=1, overshoot=0, shL=(-0.9, 0.3, 0), elL=1.6)
    fp = a + 26
    jalan(Q, a, fp, (DX + 2.4, DY - 0.15, 0), (DX + 0.5, DY + 0.05, 0), langkah=9, lengan=False)
    putar(Q, fp - 8, math.radians(-60), dur=8)                       # pinggul kanan ke palang
    PT.tekan_palang(D, fp + 1)
    PT.buka(D, [(1, 0), (fp + 2, 0), (fp + 18, 75), (b + 2, 82)])
    jalan(Q, fp + 4, b + 30, (DX + 0.5, DY + 0.05, 0), (DX - 2.2, DY + 0.35, 0), langkah=9, lengan=False)
    tampak_shot(Q["root"], ["6e"])
    # kamera
    fk = empty("fokus_6b", (0.3, -3.2, 1.4))
    cam("6b", (0.3, -3.8, 1.5), (0.2, 4.0, 1.3), 35, dof=(fk, 1.2), goyang=0.0008)
    cam("6e", (DX + 2.9, DY - 4.2, 1.4), (DX + 1.4, DY, 1.1), 40, keys_loc=[(1.0, (DX + 1.8, DY - 3.6, 1.4))], keys_tgt=[(1.0, (DX - 0.6, DY + 0.1, 1.1))], goyang=0.0015)
