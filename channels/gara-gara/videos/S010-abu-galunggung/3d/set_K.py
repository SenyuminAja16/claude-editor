"""Set K — ruang sidang badan penerbangan dunia, Montreal 1987 (6a). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

6a  "badan penerbangan dunia membuat aturan baru tahun 1987": meja sidang melengkung, delegasi berjas beragam bangsa mengangkat
    tangan (setuju), ketua mengetuk palu, map aturan baru ditutup & distempel. Jendela tinggi bersalju, lampu gantung hangat.
    Tanpa logo ICAO persis; papan nama negara polos berwarna.
Ruang di titik asal; meja ketua di y +4 menghadap −Y, meja delegasi melengkung di depannya; jendela di dinding x −8.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pesawat as PS

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.4, hangat=0.06, hidup=0.3)


def bangun():
    rr = random.Random(121)
    a, b, _ = RANGE["6a"]
    Langit("#e8eef4", "#c8d4e0", "#a0b4c8", 1.2)
    matahari("siang_salju", 2.0, "#e8f0ff", (math.radians(35), 0, math.radians(-80)))
    kayu = mat_foto("panel_kayu", "PaintedWood008C", 1.0, tint="#7a4a2a", tint_kuat=0.5, kotor=0.1)
    box("lantai", (18, 16, 0.1), (0, 0, -0.05), mat("karpet_sidang", "#2e2a36", rough=0.95), bevel=0)
    box("plafon", (18, 16, 0.1), (0, 0, 6), mat("plafon_sidang", "#efe8dc", rough=0.8), bevel=0)
    G(box("dinding_bl", (18, 0.2, 6), (0, 7, 3), kayu, bevel=0), 0.004)
    G(box("dinding_ka", (0.2, 16, 6), (8, 0, 3), kayu, bevel=0), 0.004)
    # dinding belakang delegasi (−Y): panel kayu, bilik penerjemah berjendela menyala, jam, lambang bola dunia polos
    G(box("dinding_dp", (18, 0.2, 6), (0, -6.0, 3), kayu, bevel=0), 0.004)
    for k in range(9):
        G(box(f"panel_v{k}", (0.08, 0.12, 2.6), (-8 + k * 2, -5.88, 1.3), mat("bilah_kayu", "#5a3418", rough=0.5), bevel=0.01), 0.002)
    G(box("lis_dp", (18, 0.15, 0.12), (0, -5.86, 2.65), mat("bilah_kayu", "#5a3418", rough=0.5), bevel=0.01), 0.002)
    for k in range(5):                           # bilik penerjemah: jendela kaca hangat, siluet penerjemah
        x = -6 + k * 3
        G(box(f"bilik{k}", (2.4, 0.6, 1.4), (x, -5.75, 3.9), mat("bilik_bingkai", "#3a2a1e", rough=0.5), bevel=0.03), 0.004)
        box(f"bilik_kaca{k}", (2.1, 0.05, 1.0), (x, -5.43, 3.95), mat("bilik_kaca", "#ffe6b8", emit="#ffd9a0", strength=1.4), bevel=0)
        sphere(f"penerjemah{k}", 0.22, (x + rr.uniform(-0.5, 0.5), -5.5, 3.75), mat("siluet", "#1a120c", rough=0.8), scale=(1, 1, 1.2), seg=12)
    jam = cyl("jam_dinding", 0.45, 0.06, (5.5, -5.85, 2.0), mat("jam_muka", "#f4efe2", rough=0.4), rot=(math.pi / 2, 0, 0), seg=32)
    for k, (pj, sd) in enumerate(((0.28, 0.9), (0.2, 2.6))):
        rod(f"jarum_jam{k}", (5.5, -5.80, 2.0), (5.5 + pj * math.sin(sd), -5.80, 2.0 + pj * math.cos(sd)), 0.015, mat("jarum_h", "#1a1a1a"))
    # lambang bola dunia polos (bukan logo ICAO) di atas meja ketua
    bola = sphere("lambang_bola", 0.9, (0, 6.85, 3.6), mat("lambang_m", "#c9a54a", metal=0.7, rough=0.35), scale=(1, 0.15, 1), seg=32)
    for k in range(5):
        torus(f"lambang_garis{k}", 0.9 * math.cos(math.radians(-60 + k * 30)), 0.02, (0, 6.7, 3.6 + 0.9 * math.sin(math.radians(-60 + k * 30))),
              mat("lambang_g", "#8a6a2a", metal=0.7), rot=(math.pi / 2, 0, 0), seg=32)
    # plafon: panel lampu berderet + lis kayu
    for i in range(6):
        for j in range(4):
            box(f"plafon_l{i}{j}", (1.2, 1.2, 0.04), (-7.5 + i * 3, -4.5 + j * 3.4, 5.96), mat("plafon_lampu", "#fff4dc", emit="#ffe8c0", strength=3), bevel=0)
    # dinding kiri berjendela tinggi bersalju
    for k in range(5):
        y = -5 + k * 3
        G(box(f"tiang_j{k}", (0.3, 0.4, 6), (-8, y - 1.5, 3), kayu, bevel=0.02), 0.004)
        box(f"kaca_j{k}", (0.05, 2.6, 4.2), (-8, y, 3.0), mat("kaca_salju", "#e8f0f8", emit="#e8f0ff", strength=1.6), bevel=0)
        for j in range(30):
            sphere(f"salju{k}{j}", 0.02, (-8.1, y + rr.uniform(-1.2, 1.2), rr.uniform(1, 5)), mat("salju_b", "#ffffff", emit="#ffffff", strength=2), seg=6)
    # bendera-bendera polos di belakang meja ketua
    warna_b = ["#c0392b", "#2a6ab0", "#f2c14e", "#2a9d5f", "#ffffff", "#8a3a8a", "#e8762a"]
    for k, c in enumerate(warna_b):
        x = -3 + k * 1.0
        rod(f"tiang_b{k}", (x, 6.6, 0), (x, 6.6, 3.2), 0.025, mat("tiang_b", "#c9a54a", metal=0.8, rough=0.3))
        box(f"bendera{k}", (0.6, 0.02, 0.9), (x + 0.32, 6.6, 2.7), mat(f"bendera{k}", c, rough=0.7), rot=(0, 0, 0.15), bevel=0)
    # meja ketua + palu + map
    G(box("meja_ketua", (5, 1.0, 0.74), (0, 4.2, 0.37), kayu, bevel=0.03), 0.006)
    G(box("map", (0.5, 0.35, 0.06), (0.4, 3.95, 0.77), mat("map_biru", "#1f3354", rough=0.6), bevel=0.01), 0.003)
    # lembar aturan di atas map: kertas putih bergaris teks (terbaca sebagai dokumen)
    G(box("aturan_kertas", (0.42, 0.3, 0.006), (0.4, 3.95, 0.803), mat("kertas", "#f4f2ea", rough=0.8), bevel=0), 0.001)
    for k in range(8):
        box(f"aturan_baris{k}", (0.32 if k % 3 else 0.2, 0.008, 0.002), (0.4 - (0.06 if k % 3 == 0 else 0), 4.06 - k * 0.028, 0.807),
            mat("tinta", "#2a2a30", rough=0.6), bevel=0)
    sampul = empty("map_sampul", (0.4, 3.78, 0.808))
    G(box("map_sampul_b", (0.5, 0.35, 0.012), (0, 0.175, 0), mat("map_biru", "#1f3354", rough=0.6), parent=sampul, bevel=0.004), 0.002)
    sampul.rotation_euler = (2.6, 0, 0); sampul.keyframe_insert("rotation_euler", frame=a)
    f_aturan = K("6a", "aturan")
    sampul.keyframe_insert("rotation_euler", frame=f_aturan - 4)
    sampul.rotation_euler = (0, 0, 0); sampul.keyframe_insert("rotation_euler", frame=f_aturan + 4)
    stempel = empty("stempel", (0.4, 3.95, 1.15))
    cyl("stempel_g", 0.03, 0.12, (0, 0, 0.06), mat("stempel_kayu", "#6a3a1a", rough=0.5), parent=stempel, seg=12)
    cyl("stempel_k", 0.05, 0.03, (0, 0, 0.0), mat("stempel_karet", "#c0392b", rough=0.6), parent=stempel, seg=16)
    kunci(stempel, "location", [(1, (0.85, 3.95, 0.755)), (f_aturan + 4, (0.85, 3.95, 0.755)), (f_aturan + 8, (0.4, 3.95, 1.0)),
                                (f_aturan + 12, (0.4, 3.95, 0.835)), (f_aturan + 18, (0.62, 3.95, 0.95)), (f_aturan + 24, (0.85, 3.95, 0.755))])
    cap = cyl("cap_merah", 0.05, 0.002, (0.4, 3.95, 0.8165), mat("cap_tinta", "#c0392b", rough=0.6), seg=24)   # bekas cap di sampul
    tampak(cap, 1, False); tampak(cap, f_aturan + 12, True)
    palu = empty("palu", (-0.6, 3.95, 0.89))
    cyl("palu_kepala", 0.04, 0.16, (0, 0, 0), mat("palu_kayu", "#5a3a1a", rough=0.4), rot=(0, math.pi / 2, 0), parent=palu, seg=12)
    rod("palu_gagang", (0, 0, 0), (0, -0.25, 0.05), 0.012, mat("palu_kayu", "#5a3a1a", rough=0.4), parent=palu)
    f_tok = K("6a", "tahun")
    kunci(palu, "rotation_euler", [(f_tok - 8, (0.9, 0, 0)), (f_tok, (0.0, 0, 0)), (f_tok + 6, (0.6, 0, 0)), (f_tok + 10, (0.0, 0, 0))])
    ketua = T("Ketua", (-0.4, 4.75, 0), math.pi, kulit="#e0b896", baju="#2a2e3a", celana="#2a2e3a", gaya_rambut="side", rambut="#a8a8a8")
    PS.duduk(ketua, 1)
    # meja delegasi melengkung (3 baris) + delegasi + papan nama
    kulit = ["#e0b896", "#8d5b3c", "#c99a76", "#a8754f", "#f0d0b0", "#6a4028"]
    jas = ["#2a2e3a", "#3a3a40", "#1f3354", "#4a3a2a", "#2a3a2a"]
    papan_w = ["#c0392b", "#2a6ab0", "#f2c14e", "#2a9d5f", "#8a3a8a", "#e8762a", "#ffffff"]
    delegasi = []
    for r_i, (R0, R1, zt) in enumerate(((4.3, 5.9, 0.0), (5.9, 7.6, 0.3))):     # undakan baris 2
        if zt == 0: continue
        for k in range(14):
            ang = math.radians(-66 + 132 * k / 13); x = (R0 + R1) / 2 * math.sin(ang); y = 4.2 - (R0 + R1) / 2 * math.cos(ang)
            G(box(f"undak{r_i}{k}", (1.45, R1 - R0, zt), (x, y, zt / 2), mat("undak_karpet", "#3a2a5a", rough=0.9), rot=(0, 0, -ang), bevel=0.01), 0.003)
    box("lorong", (1.1, 9, 0.012), (0, -1.0, 0.006), mat("lorong_merah", "#7a1f24", rough=0.9), bevel=0)
    for r_i, R in enumerate((5.0, 6.6)):
        n = 9 if r_i == 0 else 11
        for k in range(n):
            ang = math.radians(-60 + 120 * k / (n - 1))
            x = R * math.sin(ang); y = 4.2 - R * math.cos(ang)
            rz = -ang
            zz = 0.3 * r_i
            G(box(f"mejad{r_i}{k}", (1.1, 0.5, 0.62), (x, y, zz + 0.31), kayu, rot=(0, 0, rz), bevel=0.02), 0.004)
            # perlengkapan meja: mikrofon leher angsa + lampu merah, headphone penerjemah, kertas, gelas air
            ca, sa = math.cos(ang), math.sin(ang)
            mk = (x + 0.25 * ca, y + 0.25 * sa, zz + 0.62)
            rod(f"mik_t{r_i}{k}", mk, (mk[0] - 0.05 * sa, mk[1] + 0.05 * ca, mk[2] + 0.32), 0.008, mat("mik_hitam", "#1a1a1c", metal=0.5))
            sphere(f"mik_l{r_i}{k}", 0.012, (mk[0] - 0.05 * sa, mk[1] + 0.05 * ca, mk[2] + 0.34), mat("mik_merah", "#000000", emit="#ff3020", strength=4), seg=8)
            G(box(f"kertas_d{r_i}{k}", (0.21, 0.3, 0.004), (x - 0.2 * ca, y - 0.2 * sa, zz + 0.622), mat("kertas", "#f4f2ea", rough=0.8),
                  rot=(0, 0, rz + rr.uniform(-0.3, 0.3)), bevel=0), 0.001)
            cyl(f"gelas{r_i}{k}", 0.03, 0.1, (x + 0.38 * ca, y + 0.38 * sa, zz + 0.67), mat_alpha("gelas_air", "#d8ecff", 0.3), seg=12)
            torus(f"headphone{r_i}{k}", 0.07, 0.012, (x - 0.38 * ca, y - 0.38 * sa, zz + 0.64), mat("mik_hitam", "#1a1a1c", metal=0.5), seg=14)
            box(f"papan_n{r_i}{k}", (0.3, 0.03, 0.1), (x, y + 0.15 * math.cos(ang), 0.3 * r_i + 0.66),
                mat(f"papan_n{k % 7}", papan_w[(k + r_i) % 7], rough=0.5), rot=(0, 0, rz), bevel=0.005)
            px = (R + 0.7) * math.sin(ang); py = 4.2 - (R + 0.7) * math.cos(ang)
            P_ = T(f"Del{r_i}{k}", (px, py, 0.3 + 0.3 * r_i), math.pi + ang, kulit=kulit[(k + r_i) % 6], baju=jas[(k * 2 + r_i) % 5], celana="#2a2a30",
                   gaya_rambut=rr.choice(["short", "side", "bun"]), seed=k + 10 * r_i)
            PS.duduk(P_, 1)
            delegasi.append(P_)
            kk = mat("kursi_kulit", "#5a2a1a", rough=0.5)
            G(box(f"kursi_d{r_i}{k}", (0.55, 0.12, 0.75), (px + 0.42 * math.sin(ang), py - 0.42 * math.cos(ang), 0.3 * r_i + 0.75), kk, rot=(0, 0, rz), bevel=0.04), 0.004)
    # delegasi mengangkat tangan (setuju) bergelombang sebelum palu
    for i, P_ in enumerate(delegasi):
        f = a + 10 + (i % 7) * 3
        if rr.random() < 0.85:
            pose(P_, f, shR=(-2.7, -0.8, 0.0), elR=0.1, dur=8)     # ab negatif = lengan kanan membuka keluar, tangan tampak di samping kepala besar
            pose(P_, f_tok - 4, shR=(0, 0, 0), elR=0.0, dur=10)
        lihat(P_, f, pitch=0.1, dur=10)
    # lampu gantung hangat
    for k, (x, y) in enumerate(((-3, 0), (3, 0), (0, 3), (-3, 4), (3, 4))):
        rod(f"rantai_l{k}", (x, y, 6), (x, y, 4.6), 0.01, mat("rantai_kuning", "#c9a54a", metal=0.8))
        sphere(f"bola_l{k}", 0.35, (x, y, 4.4), mat("kaca_lampu", "#fff2d8", emit="#ffd9a0", strength=6), seg=16)
        L_ = lampu(f"lampu_g{k}", "POINT", 800, "#ffd9a0", (x, y, 4.2), ukuran=0.4)
    L_ = lampu("isi_jendela", "AREA", 3000, "#dfe8ff", (-7.5, 0, 3), ukuran=8.0); arahkan(L_, (0, 1, 1))
    # kamera dari balkon, turun pelan ke meja ketua; lampu gantung di depan lensa
    cam("6a", (1.6, 6.4, 3.4), (0, -1.0, 0.9), 30, keys_loc=[(0.6, (1.4, 5.6, 2.6)), (1.0, (1.2, 5.0, 1.75))], keys_tgt=[(0.6, (0.2, 1.0, 0.9)), (1.0, (0.3, 3.6, 0.85))],
        dof=None, goyang=0.0015)

