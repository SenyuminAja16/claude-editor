"""Set K — ruang call center 112 GENERIK (Indonesia, 2016-an) (7c). Bukan ruang nyata/logo instansi (storyboard "Aturan khusus":
UI & ruang generik). Layar dinding besar "112" + peta kota fiktif dengan titik kejadian; 4 meja petugas berkepala-set
(kemeja biru muda), monitor dua layar. Seorang petugas di depan menerima panggilan (tangan ke kepala-set, mengetik).
Kamera lebar → sedang, depan agak serong, geser pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(112)
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
S = 0.72                      # meja & kursi diskalakan ke tokoh rig


def kepala_set_modern(Q):
    hd = Q["head"]; hit = mat("headset_hitam", "#1a1c20", rough=0.4)
    G(torus(Q["name"] + "_hs_bando", 0.34, 0.014, (0, 0.0, 0.05), hit, rot=(0, math.pi / 2, 0), parent=hd), 0.003)
    for sx in (-1, 1): G(cyl(Q["name"] + "_hs_ear", 0.08, 0.05, (sx * 0.35, 0.0, 0.0), hit, rot=(0, math.pi / 2, 0), parent=hd, seg=16), 0.003)
    G(rod(Q["name"] + "_hs_mic", (0.35, -0.05, -0.05), (0.2, -0.3, -0.18), 0.008, hit, parent=hd), 0.002)
    sphere(Q["name"] + "_hs_mic_u", 0.018, (0.2, -0.3, -0.18), hit, parent=hd)


def bangun():
    a, b, _ = RANGE["7c"]
    Langit("#1a2028", "#1a2028", "#10141a", 0.4)
    G(box("lantai", (14, 12, 0.1), (0, 0, -0.05), P.mat_ubin("karpet_kantor", "#4a5462", "#424c5a", "#3a4250", 0.6, rough=0.95), bevel=0))
    dn = mat("dinding_kantor", "#d8dce0", rough=0.85)
    box("dinding_blk", (14, 0.2, 4), (0, 4.0, 2), dn, bevel=0)
    for sx in (-1, 1): box("dinding_sisi", (0.2, 12, 4), (sx * 7, 0, 2), dn, bevel=0)
    box("plafon", (14, 12, 0.1), (0, 0, 3.6), mat("plafon_kantor", "#eceef0", rough=0.9), bevel=0)
    for k in range(4):
        for j in range(3):
            box("panel_lampu", (1.2, 0.6, 0.03), (-4.5 + k * 3, -2.5 + j * 2.5, 3.54), mat("panel_lampu_e", "#f4f8ff", emit="#f0f6ff", strength=3.0), bevel=0)
    isi = lampu("isi_kantor", "AREA", 1000, "#eef4ff", (0, -1.0, 3.4), ukuran=8); arahkan(isi, (0, -1.0, 0))
    # layar dinding besar: kiri "112", kanan peta kota fiktif dengan titik kejadian
    hit = mat("bingkai_layar", "#1a1c20", rough=0.4)
    G(box("layar_dinding_bingkai", (6.2, 0.12, 2.0), (0, 3.85, 2.2), hit, bevel=0.02), 0.008)
    bidang("layar_112", 5.9, 5.9 * 1080 / 1920, (0, 3.78, 2.2), mat_gambar("tex_layar_112", tekstur("layar_112.png"), emit=0.9, rough=0.95))   # "112" + peta kota fiktif
    for k in range(5):
        m = mat(f"titik_kejadian{k}", "#ff3a2a", emit="#ff3a2a", strength=6.0)
        o = cyl(f"titik_kejadian{k}", 0.04, 0.01, (0.3 + rr.uniform(0, 2.4), 3.76, 1.6 + rr.uniform(0, 1.2)), m, rot=(math.pi / 2, 0, 0), seg=16)
        inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        ph = rr.randint(0, 20)
        P.kunci_nilai(inp, [(f, 6.0 if ((f - a + ph) // 12) % 2 == 0 else 1.5) for f in range(a, b + 2, 6)], konstan=True)
    # empat meja petugas dalam satu deret (menghadap layar dinding +Y)
    ops = []
    for i, x in enumerate((-3.0, -1.0, 1.0, 3.0)):
        y = 0.6 if i % 2 == 0 else 0.4
        mj = Z.meja_kantor(f"meja{i}", (x, y, 0), rotz=0.0, w=1.6, d=0.75)               # sekat di sisi jauh (+Y)
        mj.scale = (S, S, S)
        for k, dx in enumerate((-0.22, 0.22)):
            Z.monitor(f"monitor{i}{k}", (x + dx, y + 0.08, 0.74 * S), rotz=(-0.2 if k == 0 else 0.2), w=0.4, kuat=1.3)            # layar menghadap petugas (−Y)
        G(box(f"keyboard{i}", (0.34, 0.12, 0.015), (x, y - 0.14, 0.74 * S + 0.01), mat("keyboard_hitam", "#22252a", rough=0.5), bevel=0.003), 0.002)
        ks = Z.kursi_kantor(f"kursi{i}", (x, y - 0.62, 0), rotz=math.pi); ks.scale = (S, S, S)
        Q = T(f"Petugas{i}", (x, y - 0.6, 0.13), math.pi, kulit=("#8d5b3c", "#a0704a", "#7a4a30", "#9c6a45")[i],
              baju="#a8c8e8", celana="#2a3040", rambut="#141210", gaya_rambut="bun" if i % 2 else "short", seed=1120 + i)
        if i == 2: P.hijab(Q, "#2a3a5a")
        kepala_set_modern(Q)
        seketika(Q, F0, **DUDUK, spine=(0.12, 0, 0), shL=(-0.85, 0.12, 0), shR=(-0.85, 0.12, 0), elL=0.85, elR=0.85)
        lihat_seketika(Q, F0, yaw=0.0, pitch=0.1)
        ekspresi_seketika(Q, F0, "fokus")
        # mengetik: lengan bergetar kecil
        for f in range(a + rr.randint(0, 6), b, 8 + i):
            pose(Q, f, dur=4, overshoot=0, shR=(-0.85 + 0.05 * ((f // 8) % 2), 0.12, 0), shL=(-0.85 - 0.05 * ((f // 8) % 2), 0.12, 0))
        ops.append(Q)
    # petugas depan (1) menerima panggilan: tangan kiri ke kepala-set, menoleh ke layar, lalu mengetik
    Q = ops[1]
    f1 = a + 18
    pose(Q, f1, dur=10, shL=(-1.6, 0.6, 0), elL=1.9)
    ekspresi(Q, f1 + 4, "tegang", dur=8)
    lihat(Q, f1 + 30, yaw=-0.7, pitch=0.1, dur=10)                     # menoleh ke rekan/kamera: wajah terlihat
    pose(Q, f1 + 70, dur=10, shL=(-0.85, 0.12, 0), elL=0.85)
    ekspresi(Q, f1 + 74, "fokus", dur=8)
    cam("7c", (-2.6, -2.9, 1.6), (-0.4, 3.0, 1.75), 28, keys_loc=[(1.0, (-2.1, -2.0, 1.45))], keys_tgt=[(1.0, (-0.6, 2.2, 1.35))], goyang=0.0012)
