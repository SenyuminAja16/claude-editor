"""Set L — studio bioskop Indonesia hari ini (6c). Satuan meter. Tanpa merek / judul film.

Layar lebar di y 12 (x −7…7, z 1,5…7,5) memancarkan biru berkedip; 9 baris kursi merah bertingkat y −1…−9 (naik 0,3/baris),
penuh siluet penonton (kepala & bahu gelap, instance). Lampu tangga kecil di lorong x 0. Pintu keluar darurat di dinding samping
kanan depan (x 8, y 9) berpalang, dengan lampu hijau EXIT (piktogram) di atasnya. Kamera tinggi dari belakang, 24 mm, berbelok ke pintu.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import pintu as PT

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.9)
OBJ = {}
rr = random.Random(103)


def M_(n, c, **k):
    return P.M(n, c, **k)


def bangun():
    a, b, _ = RANGE["6c"]
    Langit("#06060a", "#06060a", "#040406", 0.1)
    kar = M_("karpet_bioskop", "#2a1418", rough=0.95)
    G(box("lantai_depan", (17, 6, 0.1), (0, 9.5, -0.05), kar, bevel=0))
    dd = M_("dinding_akustik", "#1a1418", rough=0.95)
    for sx in (-1, 1): box("dinding_samping", (0.2, 26, 9), (sx * 8.6, 1, 4.5), dd, bevel=0)
    box("dinding_layar", (17.4, 0.2, 9), (0, 12.6, 4.5), dd, bevel=0)
    box("plafon", (17.4, 26, 0.2), (0, 1, 9.5), dd, bevel=0)
    # layar
    lay = mat_gambar("layar_film_m", tekstur("layar_film.png"), emit=1.6)
    bidang("layar", 14, 6, (0, 12.4, 4.5), lay)
    inp = lay.node_tree.nodes.get("Emission") or None
    bl = lampu("cahaya_layar", "AREA", 6000, "#6a8aff", (0, 11.8, 4.5), ukuran=12.0); arahkan(bl, (0, -6, 2))
    pr = lampu("proyektor", "SPOT", 9000, "#c8d8ff", (0, -11.5, 7.5), ukuran=0.3); arahkan(pr, (0, 12, 4.5)); pr.data.spot_size = math.radians(30); pr.data.spot_blend = 0.5
    lampu("isi_ruang", "AREA", 700, "#4a5a9a", (0, -4, 8.8), ukuran=10.0)
    kunci(bl.data, "energy", [(f, rr.choice((4500.0, 6000.0, 5200.0, 7500.0))) for f in range(1, b + 3, 5)])
    # tribun & kursi
    km = M_("kursi_merah", "#9a1a22", rough=0.7)
    sil = M_("siluet", "#0c0c10", rough=0.9)
    src_k = P.sumber_koleksi("kursi_bioskop_src")
    o = G(box("kb_dudukan", (0.5, 0.5, 0.15), (0, 0, 0.45), km, bevel=0.04), 0.004); P.pindah_ke(o, src_k)
    o = G(box("kb_sandaran", (0.5, 0.12, 0.6), (0, 0.24, 0.8), km, bevel=0.05), 0.004); P.pindah_ke(o, src_k)
    src_s = P.sumber_koleksi("siluet_src")
    o = sphere("sil_kepala", 0.13, (0, 0.05, 1.32), sil, seg=14); P.pindah_ke(o, src_s)
    o = box("sil_bahu", (0.42, 0.2, 0.35), (0, 0.1, 1.0), sil, bevel=0.08); P.pindah_ke(o, src_s)
    for j in range(9):
        y = -1.0 - j * 1.0; z = j * 0.3
        G(box("anak_tangga", (17, 1.0, z + 0.1), (0, y, (z + 0.1) / 2 - 0.05), kar, bevel=0))
        for i in range(22):
            x = -7.0 + i * 0.64
            if abs(x) < 0.5: continue
            P.instance("kursi", src_k, (x, y, z + 0.05), rotz=math.pi)
            if rr.random() < 0.85:
                P.instance("penonton", src_s, (x + rr.uniform(-0.03, 0.03), y, z + 0.05 + rr.uniform(-0.05, 0.05)), rotz=math.pi)
        for sx in (-0.35, 0.35):
            sphere("lampu_tangga", 0.03, (sx, y - 0.45, z + 0.12), mat("lampu_tangga", "#ffe0a0", emit="#ffc070", strength=8.0), seg=8)
    # pintu keluar darurat di dinding kanan depan (membuka ke luar, +X)
    D = PT.pintu_darurat("pintu_exit", (8.5, 9.0, 0), math.radians(90), w=1.1, h=2.2, warna="#3a2a2e", kaca=False)
    ex = mat_gambar("exit_m", tekstur("exit.png"), emit=3.0)
    G(box("exit_kotak", (0.06, 0.62, 0.28), (8.44, 9.0, 2.55), M_("kotak_exit", "#e8e8e8", rough=0.4), bevel=0.01), 0.003)
    bidang("exit_tanda", 0.56, 0.22, (8.405, 9.0, 2.55), ex, rot=(0, 0, -math.pi / 2))
    gl = lampu("cahaya_exit", "POINT", 120, "#2aff6a", (8.1, 9.0, 2.5), ukuran=0.2)
    isg = lampu("isi_samping", "AREA", 300, "#3a8a4a", (6.8, 8.0, 3.2), ukuran=2.0); arahkan(isg, (8.5, 9.0, 1.0))
    cam("6c", (-1.5, -10.5, 5.2), (0.0, 12.0, 2.6), 24, keys_loc=[(0.3, (-0.5, -9.0, 5.0)), (1.0, (3.8, 0.5, 3.4))], keys_tgt=[(0.3, (0.8, 12.0, 2.6)), (1.0, (8.4, 9.0, 1.5))], goyang=0.0015)
