"""Set O — ruang kendali/rapat Kemenhub, Jakarta, siang 2026 (7d). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

7d  "Lalu Kemenhub memutuskan, bandara mana yang ditutup": ruang rapat — layar besar peta sebaran abu dengan bandara merah;
    pejabat berdiri menunjuk satu bandara di layar; petugas berseragam biru mengangkat telepon & menekan tombol.
    Botol air & kertas di depan lensa. Tanpa logo kementerian.
Ruang di titik asal; layar di y −4 menghadap +Y, meja rapat memanjang sepanjang Y.
"""
import math, random
import bpy
from umum import *
import umum as U
import pesawat as PS

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.38, hangat=0.0, hidup=0.3)


def bangun():
    rr = random.Random(141)
    a, b, _ = RANGE["7d"]
    Langit("#dfe8f0", "#c0d0e0", "#90a8c0", 1.0)
    box("lantai", (10, 12, 0.1), (0, 0, -0.05), mat("karpet_rapat", "#5a6a7a", rough=0.9), bevel=0)
    box("plafon", (10, 12, 0.1), (0, 0, 3.0), mat("plafon_rapat", "#eceae4", rough=0.8), bevel=0)
    dind = mat_foto("dinding_rapat", "PaintedPlaster017", 1.0, tint="#e8e2d6", tint_kuat=0.5, kotor=0.1)
    for nm, sz, loc in (("bl", (10, 0.2, 3), (0, 6, 1.5)), ("ki", (0.2, 12, 3), (-5, 0, 1.5)), ("dp", (10, 0.2, 3), (0, -4.2, 1.5))):
        G(box("dinding_" + nm, sz, loc, dind, bevel=0), 0.004)
    # jendela kanan (siang)
    box("jendela_ka", (0.1, 8, 1.8), (5, 0, 1.6), mat("jendela_siang", "#e8f2ff", emit="#e8f2ff", strength=2.0), bevel=0)
    for k in range(5): G(box(f"kusen{k}", (0.15, 0.1, 1.8), (4.95, -4 + k * 2, 1.6), mat("kusen_r", "#8a8e94", metal=0.5), bevel=0.01), 0.003)
    # neon di plafon
    for k in range(3):
        for sx in (-1, 1):
            box(f"neon{k}{sx}", (0.3, 1.2, 0.04), (sx * 1.5, -2 + k * 3, 2.96), mat("neon_r", "#ffffff", emit="#f4f8ff", strength=6), bevel=0)
            L_ = lampu(f"neonL{k}{sx}", "AREA", 220, "#f4f8ff", (sx * 1.5, -2 + k * 3, 2.9), ukuran=1.2); arahkan(L_, (sx * 1.5, -2 + k * 3, 0))
    # layar besar peta abu
    G(box("bingkai_peta", (3.4, 0.1, 1.95), (0, -4.05, 1.65), mat("bingkai_lyr", "#141416", rough=0.4), bevel=0.02), 0.004)
    bidang("layar_peta", 3.25, 1.83, (0, -3.99, 1.65), mat_gambar("peta_m", tekstur("peta_abu.png"), emit=1.4, rough=0.3), rot=(0, 0, math.pi))
    # penanda bandara yang ditunjuk: lingkaran berkedip di layar (CGK di tekstur: x 470/1600, y 470/900)
    u, v = 470 / 1600, 470 / 900
    px = 1.625 - u * 3.25; pz = 1.65 + 0.915 - v * 1.83
    cin = torus("penanda", 0.08, 0.012, (px, -3.97, pz), mat("penanda_m", "#000000", emit="#ffffff", strength=6), rot=(math.pi / 2, 0, 0), seg=24)
    f_tunjuk = K("7d", "mana")
    tampak(cin, 1, False)
    for k in range(6):
        tampak(cin, f_tunjuk + k * 8, k % 2 == 0)
    # isi ruang: rak arsip & map, tanaman pot, jam dinding, peta Indonesia berbingkai, bendera merah-putih, papan tulis, dispenser
    rak_m = mat("rak_kayu", "#6a4a2e", rough=0.6)
    for j, y in enumerate((1.0, 3.2)):
        G(box(f"rak{j}", (0.45, 1.8, 2.0), (-4.65, y, 1.0), rak_m, bevel=0.01), 0.004)
        for t in range(4):
            box(f"rak_papan{j}{t}", (0.42, 1.76, 0.03), (-4.6, y, 0.25 + t * 0.5), mat("rak_papan", "#8a6a46", rough=0.6), bevel=0)
            x0 = y - 0.8
            while x0 < y + 0.75:
                w = rr.uniform(0.05, 0.09)
                box(f"map{j}{t}{x0:.2f}", (0.3, w, rr.uniform(0.3, 0.38)), (-4.55, x0 + w / 2, 0.27 + t * 0.5 + 0.17),
                    mat(f"map_w{rr.randint(0, 4)}", ("#2a4a7a", "#c0392b", "#e8c440", "#3a7a4a", "#e8e4dc")[rr.randint(0, 4)], rough=0.7), bevel=0.004)
                x0 += w + 0.005
    for k, (x, y) in enumerate(((-4.4, -3.6), (4.4, -3.6), (-4.4, 5.4))):
        G(cyl(f"pot{k}", 0.22, 0.4, (x, y, 0.2), mat("pot_m", "#8a5a3a", rough=0.6), r2=0.16, seg=20), 0.003)
        for d in range(9):
            ang = d * 0.7; L_ = rr.uniform(0.5, 0.9)
            rod(f"daun{k}{d}", (x, y, 0.4), (x + 0.35 * math.cos(ang), y + 0.35 * math.sin(ang), 0.4 + L_), 0.03,
                mat("daun_m", ("#2e6a2a", "#3e8a34")[d % 2], rough=0.6))
    cyl("jam_dinding", 0.25, 0.05, (-3.0, -4.08, 2.45), mat("jam_muka", "#f4efe2", rough=0.4), rot=(math.pi / 2, 0, 0), seg=32)
    rod("jarum_j0", (-3.0, -4.04, 2.45), (-3.0 + 0.1, -4.04, 2.45 + 0.12), 0.012, mat("jarum_h", "#1a1a1a"))
    rod("jarum_j1", (-3.0, -4.04, 2.45), (-3.0 - 0.17, -4.04, 2.45 + 0.03), 0.008, mat("jarum_h", "#1a1a1a"))
    G(box("peta_dinding", (2.2, 0.05, 1.1), (-4.88, -1.6, 1.7), mat("bingkai_lyr", "#141416", rough=0.4), rot=(0, 0, math.pi / 2), bevel=0.02), 0.003)
    bidang("peta_dinding_g", 2.1, 1.0, (-4.84, -1.6, 1.7), mat_gambar("peta_dind_m", tekstur("peta_abu.png"), emit=0.15, rough=0.5), rot=(0, 0, -math.pi / 2))
    rod("tiang_bendera", (3.9, -3.7, 0), (3.9, -3.7, 2.2), 0.02, mat("pin_logam", "#c0c4c8", metal=0.8))
    box("bendera_m", (0.02, 0.6, 0.2), (3.9, -3.4, 2.05), mat("merah_b", "#d01c1f", rough=0.7), bevel=0)
    box("bendera_p", (0.02, 0.6, 0.2), (3.9, -3.4, 1.85), mat("putih_b", "#f4f4f0", rough=0.7), bevel=0)
    G(box("papan_tulis", (0.05, 1.6, 1.0), (4.85, 3.6, 1.5), mat("papan_putih", "#f2f2ee", rough=0.3), bevel=0.01), 0.002)
    for k in range(5):
        box(f"tulisan{k}", (0.01, rr.uniform(0.5, 1.2), 0.03), (4.81, 3.6, 1.8 - k * 0.15), mat("spidol", "#1f3a7a", rough=0.5), bevel=0)
    G(box("dispenser", (0.35, 0.35, 1.0), (4.5, 5.3, 0.5), mat("disp_m", "#e8e8e4", rough=0.4), bevel=0.02), 0.003)
    cyl("galon", 0.16, 0.45, (4.5, 5.3, 1.25), mat_alpha("galon_m", "#a8d0ff", 0.4), seg=20)
    # meja rapat + kursi + barang
    kayu = mat_foto("meja_rapat", "PaintedWood008C", 1.0, tint="#6a4a2e", tint_kuat=0.4, kotor=0.1)
    G(box("meja", (1.8, 6.0, 0.07), (0, 0.6, 0.76), kayu, bevel=0.02), 0.004)
    for sx in (-0.7, 0.7):
        for sy in (-2.2, 3.4): G(box(f"kaki_m{sx}{sy}", (0.08, 0.08, 0.74), (sx, sy, 0.37), kayu, bevel=0.005), 0.002)
    for k in range(4):
        for sx in (-1, 1):
            y = -1.6 + k * 1.3
            G(box(f"kursi{k}{sx}", (0.55, 0.55, 0.08), (sx * 1.3, y, 0.2), mat("kursi_rapat", "#2a2e36", rough=0.6), bevel=0.03), 0.004)
            G(box(f"sandaran{k}{sx}", (0.08, 0.5, 0.5), (sx * 1.66, y, 0.55), mat("kursi_rapat", "#2a2e36", rough=0.6), bevel=0.03), 0.004)
            botol = cyl(f"botol{k}{sx}", 0.035, 0.22, (sx * 0.6, y - 0.2, 0.9), mat_alpha("botol_air", "#cfe8ff", 0.35), seg=14)
            if (k + (sx > 0)) % 2 == 0:
                G(box(f"laptop{k}{sx}", (0.32, 0.24, 0.02), (sx * 0.45, y + 0.35, 0.81), mat("laptop_m", "#3a3c42", metal=0.5, rough=0.4), bevel=0.005), 0.002)
                bidang(f"laptop_l{k}{sx}", 0.3, 0.2, (sx * 0.45, y + 0.47, 0.92), mat("laptop_layar", "#000000", emit="#bcd4f0", strength=1.2), rot=(0.2, 0, 0))
            G(box(f"kertas{k}{sx}", (0.21, 0.297, 0.004), (sx * 0.55, y + 0.1, 0.8), mat("kertas", "#f4f4f0", rough=0.8),
                  rot=(0, 0, rr.uniform(-0.2, 0.2)), bevel=0), 0.001)
    # telepon meja di dekat petugas
    tel = empty("telepon", (0.55, -1.25, 0.8))
    G(box("tel_badan", (0.22, 0.2, 0.07), (0, 0, 0.035), mat("tel_m", "#2a2a2e", rough=0.4), parent=tel, bevel=0.02), 0.002)
    gagang = G(box("tel_gagang", (0.06, 0.22, 0.05), (0, 0, 0), mat("tel_m", "#2a2a2e", rough=0.4), bevel=0.02), 0.002)
    gagang.location = (0.55, -1.25, 0.9)
    # tokoh: pejabat berdiri di dekat layar menunjuk, petugas berseragam duduk menelepon, peserta lain
    pj = T("Pejabat", (1.45, -3.1, 0), -0.9, kulit="#a8754f", baju="#e8e4dc", celana="#2a2e3a", gaya_rambut="side", kumis="#2a2018", topi="peci")
    pg = T("PetugasHub", (1.25, -1.3, 0), -math.pi / 2, kulit="#c99a76", baju="#2a4a7a", celana="#1f2a44", gaya_rambut="short")
    PS.duduk(pg, 1)
    for k, (x, y, rz) in enumerate(((-1.25, -1.6, math.pi / 2), (1.25, 1.3, -math.pi / 2), (-1.25, 1.3, math.pi / 2))):
        P_ = T(f"Peserta{k}", (x, y, 0), rz, kulit=("#e0b896", "#8d5b3c", "#b8865e")[k], baju=("#e8e4dc", "#2a4a7a", "#f4f0e8")[k],
               celana="#2a2e3a", gaya_rambut=("bun", "short", "side")[k])
        PS.duduk(P_, 1); lihat(P_, a + 6 + k * 4, yaw=(0.9 if rz < 0 else -0.9), pitch=0.15, dur=10)
        if k == 0:
            import pustaka as PK; PK.hijab(P_, "#3a6a8a")
    # aksi: pejabat menunjuk layar; petugas mengangkat telepon lalu menekan tombol
    pose(pj, a + 4, shR=(-1.9, -0.3, 0.0), elR=0.1, dur=10); lihat(pj, a + 2, yaw=0.3, pitch=0.2, dur=10)
    lihat(pj, f_tunjuk + 10, yaw=1.2, dur=10); ekspresi(pj, a + 6, "fokus")
    scn.frame_set(a); bpy.context.view_layer.update()
    f_tel = K("7d", "ditutup") - 20
    seketika(pg, a, shR=(-0.6, 0.0, 0.0), elR=0.6)
    pose(pg, f_tel - 8, shR=(-0.9, 0.0, 0.2), elR=1.2, dur=8)
    pose(pg, f_tel + 2, shR=(-1.5, 0.1, 0.5), elR=2.3, dur=10)
    lihat(pg, a + 4, yaw=0.9, pitch=0.15, dur=10); lihat(pg, f_tel, yaw=0.0, pitch=-0.2, dur=8); ekspresi(pg, f_tel, "fokus")
    ambil(gagang, pg, "R", f_tel)
    cam("7d", (-2.9, 0.6, 1.6), (0.07, -2.08, 1.35), 22, keys_loc=[(1.0, (-2.6, 0.3, 1.58))], dof=(pj["head"], 4.5), goyang=0.0015)
