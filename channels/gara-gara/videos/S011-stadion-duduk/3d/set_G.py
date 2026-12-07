"""Set G — ruang kerja hakim Taylor, London, Januari 1990 (5a meja, 5b halaman). Malam: meja kayu penuh berkas, lampu meja hijau,
rak buku hukum, laporan tebal bersampul biru; hakim (pria ±60 th, kacamata, jas gelap, generik) menulis lalu menutup laporan.
5b: close-up halaman ketikan, jari berhenti di satu paragraf, sketsa pensil kursi di margin."""
import math, random, os
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.45, hangat=0.1, hidup=0.25)


def bangun():
    rr = random.Random(90)
    Langit("#0e1424", "#0a0f1c", "#060912", 0.3)
    kayu = mat_textured("kayu_kerja", "#5a3a22", "#2e1c10", "wood", 3, rough=0.45)
    box("lantai_kerja", (8, 8, 0.1), (0, 0, -0.05), mat_textured("karpet_kerja", "#5a2a24", "#3a1a16", "cloth", 6), bevel=0)
    box("dinding_blk", (8, 0.2, 3.4), (0, 2.6, 1.7), mat("dinding_kerja", "#4a5a4a"), bevel=0)
    box("dinding_kr", (0.2, 8, 3.4), (-3.2, 0, 1.7), mat("dinding_kerja", "#4a5a4a"), bevel=0)
    # jendela London biru gelap
    box("jendela_kerja", (1.4, 0.05, 1.6), (1.6, 2.48, 1.7), mat("kaca_malam", "#1a2848", emit="#22345e", strength=0.6), bevel=0)
    for k in range(3): box(f"kusen{k}", (0.06, 0.08, 1.6), (0.9 + k * 0.7, 2.46, 1.7), kayu, bevel=0)
    # rak buku hukum (punggung buku warna-warni gelap)
    for k in range(5):
        box(f"rak{k}", (2.2, 0.35, 0.03), (-1.6, 2.3, 0.4 + k * 0.5), kayu, bevel=0)
        x = -2.65
        while x < -0.6:
            w = rr.uniform(0.04, 0.08); h = rr.uniform(0.3, 0.42)
            c = rr.choice(["#5a1e1e", "#1e2e4a", "#2a3a22", "#6a4a22", "#3a1a2a"])
            box(f"buku{k}_{x:.2f}", (w, 0.26, h), (x + w / 2, 2.3, 0.415 + k * 0.5 + h / 2), mat("buku_" + c, c, rough=0.6), bevel=0.003)
            x += w + 0.004
    # meja kerja + berkas + lampu hijau + laporan biru
    meja = PR.meja_kayu("meja_hakim", (0, 0.6, 0), w=1.8, d=0.9, h=0.78, warna="#5a3a22")
    for k in range(6):
        box(f"berkas{k}", (0.3, 0.4, 0.03 + k * 0.004), (-0.55 + rr.uniform(-0.05, 0.05), 0.75 + rr.uniform(-0.05, 0.05), 0.79 + k * 0.03),
            mat("map_berkas", "#d8c8a0", rough=0.8), rot=(0, 0, rr.uniform(-0.2, 0.2)), bevel=0.004)
    lampu_g = empty("lampu_hijau", (0.6, 0.9, 0.78))
    G(cyl("lh_kaki", 0.08, 0.03, (0, 0, 0.015), mat("kuningan", "#b8902a", metal=0.9, rough=0.25), parent=lampu_g), 0.002)
    rod("lh_tiang", (0, 0, 0.02), (0, 0, 0.35), 0.01, mat("kuningan", "#b8902a"), parent=lampu_g)
    kap = cyl("lh_kap", 0.07, 0.24, (0, -0.02, 0.38), mat("kaca_hijau", "#1f6a3a", rough=0.15, emit="#2a8a4a", strength=1.2),
              rot=(0, math.pi / 2, 0), parent=lampu_g)
    G(kap, 0.002)
    L_ = lampu("sorot_lampu_hijau", "SPOT", 120, "#ffe2a8", (0.55, 0.83, 1.06)); arahkan(L_, (0.1, 0.5, 0.78))
    L_.data.spot_size = math.radians(110); L_.data.spot_blend = 0.9; L_.data.shadow_soft_size = 0.05
    lampu("isi_kerja", "AREA", 60, "#9fb4e8", (1.6, 2.0, 1.8), ukuran=1.2)
    lampu("pantul_meja", "AREA", 25, "#ffd9a0", (-0.3, 0.3, 1.6), ukuran=1.0)
    lap = empty("laporan", (0.0, 0.45, 0.785))
    G(box("lap_sampul_b", (0.22, 0.3, 0.004), (0, 0, 0.002), mat("sampul_biru", "#1e3a7a", rough=0.5), parent=lap, bevel=0.002), 0.0015)
    G(box("lap_isi", (0.21, 0.29, 0.045), (0, 0, 0.026), mat("kertas", "#f0eadc", rough=0.9), parent=lap, bevel=0.001), 0.0015)
    eng = empty("lap_engsel", (-0.11, 0, 0.049), lap)
    G(box("lap_sampul_a", (0.22, 0.3, 0.004), (0.11, 0, 0.002), mat("sampul_biru", "#1e3a7a"), parent=eng, bevel=0.002), 0.0015)
    hal = bidang("halaman_atas", 0.2, 0.28, (0.0, 0.0, 0.0495), mat_gambar("halaman_taylor", os.path.join(os.path.dirname(__file__), "gambar",
                 "halaman_taylor.png")), rot=(-math.pi / 2, 0, 0), parent=lap)
    pena = rod("pena", (0, 0, 0), (0.13, 0, 0), 0.005, mat("pena_hitam", "#151515", rough=0.2))
    # hakim
    H = T("Hakim", (0.0, 1.35, 0.0), 0.0, baju="#1e2230", celana="#1e2230", kulit="#e9cdb4", gaya_rambut="side", rambut="#b8b4ac",
          sepatu="#111111")
    seketika(H, 1, hipL=(-1.5, 0, 0), knL=1.5, hipR=(-1.5, 0, 0), knR=1.5, tinggi=-0.0, spine=(-0.25, 0, 0), neck=(-0.3, 0, 0),
             shL=(-1.0, 0.1, 0), elL=1.1, shR=(-1.1, -0.1, 0), elR=1.2)
    G(box("kursi_hakim", (0.6, 0.55, 0.48), (0, 1.35, 0.24), mat("kulit_kursi", "#3a1e14", rough=0.4), bevel=0.05), 0.004)
    G(box("sandaran_hakim", (0.6, 0.12, 0.9), (0, 1.66, 0.9), mat("kulit_kursi", "#3a1e14"), bevel=0.05), 0.004)
    kp = H["head"]; R = kp.dimensions.x / 2
    for sx in (-1, 1):
        G(torus(f"kacamata{sx}", 0.04, 0.005, (sx * 0.075, -R * 0.98, 0.03), mat("bingkai_kacamata", "#202020", metal=0.5), rot=(math.pi / 2, 0, 0),
                parent=kp), 0.001)
    rod("kacamata_jembatan", (-0.035, -R * 0.95, 0.025), (0.035, -R * 0.95, 0.025), 0.004, mat("bingkai_kacamata", "#202020"), parent=kp)
    if "5a" in SET_SHOTS:
        a, b, _ = RANGE["5a"]; ft = K("5a", "Januari")
        PK.pegang(H, "R", pena) if hasattr(PK, "pegang") else None
        for j, f in enumerate(range(a, ft - 20, 10)):           # menulis: tangan kanan bergerak kecil
            pose(H, f, dur=8, overshoot=0, shR=(-1.1 + 0.05 * (j % 2), -0.1 + 0.06 * (j % 3), 0), elR=1.2 - 0.05 * (j % 2))
        # menutup sampul & meletakkan
        PK.gerak(eng, [(1, (0, math.radians(-178), 0)), (ft - 10, (0, math.radians(-178), 0)), (ft + 10, (0, 0, 0))], path="rotation_euler")
        pose(H, ft - 12, dur=14, shL=(-1.05, 0.3, 0), elL=1.0, spine=(-0.1, 0, 0))
        pose(H, ft + 16, dur=16, shL=(-0.8, 0.1, 0), elL=1.0, spine=(-0.05, 0, 0), neck=(-0.05, 0, 0))
    # 5b: tangan & jari di halaman
    tg = PK.tangan("jari_hakim", (0.12, 0.5, 0.86), rot=(0, 0.35, math.pi * 0.85), kulit="#e9cdb4", lengan="#1e2230", jempol_y=-1)
    tampak_shot(tg["root"], ["5b"])
    if "5b" in SET_SHOTS:
        a, b, _ = RANGE["5b"]; fk = K("5b", "kursi")
        PK.jari_pose(tg, a, (0.0, 0.85, 0.9, 0.9), dur=1, jempol=(0, 0, 0.5))
        PK.gerak(tg["root"], [(a, (0.12, 0.56, 0.875)), (fk, (0.115, 0.5, 0.862)), (b, (0.115, 0.498, 0.862))])
        PK.gerak(eng, [(a, (0, math.radians(-178), 0))], path="rotation_euler")
    # ---------------- kamera
    cam("5a", (-1.2, -1.3, 1.35), (0.05, 1.0, 0.85), 35, keys_loc=[(1.0, (-0.95, -0.95, 1.3))], goyang=0.0008)
    cam("5b", (0.0, 0.36, 1.3), (0.0, 0.45, 0.79), 50, keys_loc=[(1.0, (0.02, 0.4, 1.18))], keys_tgt=[(1.0, (0.03, 0.46, 0.79))],
        goyang=0.0004)
