"""Set D — hotel Jakarta, pagi 17 Juli 2009 (6a, 6b, 6c). Satuan meter. Hotel fiktif tanpa nama/logo.

Tiga ruang dalam satu adegan, berjauhan: lobi & resepsionis di sekitar (0, 0); dok bongkar muat "Khusus Karyawan" di x 40;
restoran sarapan berjendela besar di x −40 (jendela di y +6, menghadap taman pagi).
6a: tamu palsu hanya dari belakang (bahu, tangan menyerahkan kartu), koper beroda; wajah tak pernah terlihat.
6b: kardus bunga diturunkan dari mobil bak terbuka, didorong troli lewat pintu karyawan (tanpa isi bom).
6c: restoran tenang tanpa orang; kilat tepat sebelum potong → kursi & meja terlempar, jendela pecah keluar, asap.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.3)
OBJ = {}; TKH = {}
DOK = Vector((40, 0, 0)); RESTO = Vector((-40, 0, 0))
TROLI_RZ = math.atan2(1.3, 0.38)                      # troli lurus ke pintu karyawan (gagang di −X lokal)
PEMASOK_RZ = math.atan2(0.38, -1.3)                    # pemasok menghadap arah dorong (tokoh rz 0 menghadap −Y)
F_LEDAK = None


def lobi():
    marmer = P.mat_ubin("marmer_2009", "#f1ebe0", "#e7dece", "#cbbba0", 1.0, rough=0.08, bintik="#d6c8b0")
    G(box("lantai_lobi", (20, 16, 0.1), (0, 2, -0.05), marmer, bevel=0))
    box("plafon_lobi", (20, 16, 0.1), (0, 2, 5.0), mat("plafon_2009", "#f5f1e8", rough=0.9), bevel=0)
    box("dinding_blk", (20, 0.3, 5), (0, 6.6, 2.5), mat("dinding_kayu", "#8a5a36", rough=0.5), bevel=0)
    for k in range(-19, 20):                                  # bilah kayu vertikal
        box("bilah_kayu", (0.18, 0.06, 5), (k * 0.5, 6.42, 2.5), mat("bilah", "#6e4428", rough=0.5), bevel=0.01)
    for sx in (-1, 1): box("dinding_sisi", (0.3, 16, 5), (sx * 10, 2, 2.5), mat("dinding_krem", "#ece2cf", rough=0.7), bevel=0)
    # meja resepsionis marmer melengkung (tiga segmen)
    mm = mat("marmer_meja", "#e9e1d2", rough=0.12); hitam = mat("marmer_hitam", "#2a2622", rough=0.15)
    for i, (x, rz) in enumerate(((-2.4, 0.18), (0, 0), (2.4, -0.18))):
        G(box(f"resep{i}", (2.45, 0.9, 1.15), (x, 4.0 - abs(x) * 0.12, 0.575), mm, rot=(0, 0, rz), bevel=0.04), 0.012)
        G(box(f"resep_atas{i}", (2.55, 1.0, 0.06), (x, 4.0 - abs(x) * 0.12, 1.18), hitam, rot=(0, 0, rz), bevel=0.01), 0.008)
    G(box("monitor_resep", (0.5, 0.05, 0.34), (-0.8, 4.3, 1.45), mat("monitor", "#23262b", rough=0.4), bevel=0.01), 0.008)
    box("lampu_meja", (6.5, 0.04, 0.05), (0, 3.5, 0.15), mat("led_hangat", "#ffd9a0", emit="#ffcf8a", strength=6), bevel=0)
    # lift (dua pintu baja) di dinding belakang kanan
    for i, x in enumerate((6.0, 8.0)):
        G(box(f"lift{i}", (1.5, 0.1, 2.5), (x, 6.42, 1.25), mat("baja_lift", "#b8bcc2", rough=0.25, metal=0.9), bevel=0.01), 0.008)
        box(f"lift_garis{i}", (0.02, 0.11, 2.5), (x, 6.41, 1.25), mat("besi_hitam", "#222222", rough=0.4, metal=0.6), bevel=0)
        box(f"lift_lampu{i}", (0.3, 0.05, 0.1), (x, 6.38, 2.75), mat("led_hangat", "#ffd9a0"), bevel=0)
    # jendela tinggi kiri (cahaya pagi), lampu gantung, sofa, karpet, bunga besar di meja bundar
    for i, y in enumerate((-3.5, -0.5, 2.5)):
        box(f"jendela_lobi{i}", (0.05, 2.2, 3.8), (-9.84, y, 2.3), mat("langit_pagi", "#ffe8c0", emit="#ffe2b0", strength=2.2), bevel=0)
    lampu("pagi_lobi", "AREA", 900, "#ffd8a0", (-9.5, -0.5, 2.6), ukuran=6).rotation_euler = (0, -math.pi / 2, 0)
    sphere("lampu_gantung_2009", 0.9, (0, 0.5, 4.2), mat("kristal", "#fff4d8", emit="#ffe8b8", strength=5), scale=(1, 1, 0.5), seg=24)
    G(box("panggung_resep", (7.5, 1.6, 0.22), (0, 5.4, 0.11), mat("marmer_hitam", "#2a2622"), bevel=0.01), 0.008)
    lampu("lobi09_L", "AREA", 500, "#ffe8c8", (0, 1, 4.8), ukuran=8).data.use_shadow = False
    G(cyl("meja_bunga", 0.9, 0.75, (-4.5, -1.5, 0.375), mat_textured("kayu_resep", "#7a5233", "#5e3e26", "wood", 3)), 0.012)
    for k in range(9):
        a = k * 0.7
        G(sphere(f"bunga_lobi{k}", 0.22, (-4.5 + 0.3 * math.cos(a), -1.5 + 0.3 * math.sin(a), 1.25 + 0.15 * (k % 3)),
                 mat(f"bunga{k % 3}", ("#e8507a", "#f2c84a", "#f4f0ea")[k % 3], rough=0.6), seg=12), 0.008)
    cyl("karpet", 3.2, 0.01, (0, 0.5, 0.005), mat("karpet", "#7a3b2e", rough=0.95), bevel=0)


def bak_terbuka(nama, loc, rotz, warna="#d8d4cc"):
    """Mobil bak terbuka generik (kabin + bak), hadap +X lokal. Tanpa merek."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    cat = mat("cat_bak", warna, rough=0.3); kaca = mat("kaca_mobil", "#2a3a4a", rough=0.08, spec=0.9)
    hitam = mat("ban_#141414", "#141414", rough=0.7); velg = mat("velg_#b8bcc2", "#b8bcc2", rough=0.3, metal=0.8)
    G(box(nama + "_sasis", (4.6, 1.7, 0.5), (0, 0, 0.6), cat, parent=root, bevel=0.08))
    G(box(nama + "_kabin", (1.5, 1.68, 1.0), (1.45, 0, 1.35), cat, parent=root, bevel=0.14))
    box(nama + "_kaca_dpn", (0.04, 1.4, 0.55), (2.18, 0, 1.5), kaca, rot=(0, -0.3, 0), parent=root, bevel=0.02)
    for sy in (-1, 1): box(f"{nama}_jdl{sy}", (0.8, 0.02, 0.45), (1.5, sy * 0.845, 1.5), kaca, parent=root, bevel=0.02)
    for sy in (-1, 1): G(box(f"{nama}_bak_sisi{sy}", (2.8, 0.06, 0.45), (-0.85, sy * 0.82, 1.08), cat, parent=root, bevel=0.02))
    G(box(nama + "_bak_dpn", (0.06, 1.7, 0.45), (0.55, 0, 1.08), cat, parent=root, bevel=0.02))
    G(box(nama + "_bak_blk", (0.06, 1.7, 0.45), (-2.25, 0, 1.08), cat, parent=root, bevel=0.02))
    for x in (1.45, -1.4):
        for sy in (-1, 1):
            G(cyl(f"{nama}_ban{x}{sy}", 0.36, 0.26, (x, sy * 0.8, 0.36), hitam, rot=(math.pi / 2, 0, 0), parent=root, bevel=0.04))
            cyl(f"{nama}_velg{x}{sy}", 0.2, 0.27, (x, sy * 0.8, 0.36), velg, rot=(math.pi / 2, 0, 0), parent=root, bevel=0.01)
    return root


def kardus_bunga(nama, loc, parent=None, rr=None):
    """Kardus terbuka berisi bunga potong (hanya bunga yang terlihat)."""
    rr = rr or random.Random(1)
    root = empty(nama, loc, parent)
    G(box(nama + "_kotak", (0.55, 0.4, 0.38), (0, 0, 0.19), mat_textured("kardus", "#c49a62", "#b08850", "cloth", 12, rough=0.9), parent=root, bevel=0.01), 0.008)
    for k in range(6):
        c = rr.choice(("#e8507a", "#f2c84a", "#f4f0ea", "#e8783a", "#c84a8a"))
        G(sphere(f"{nama}_b{k}", rr.uniform(0.07, 0.1), (rr.uniform(-0.18, 0.18), rr.uniform(-0.12, 0.12), 0.45 + rr.uniform(0, 0.1)),
                 mat(f"bunga_{c}", c, rough=0.6), seg=10, parent=root), 0.006)
        rod(f"{nama}_tk{k}", (0, 0, 0.3), (rr.uniform(-0.15, 0.15), rr.uniform(-0.1, 0.1), 0.45), 0.008, mat("tangkai", "#4f8a3c"), parent=root)
    return root


def dok():
    o = DOK
    beton = mat_textured("beton_dok", "#a8a49c", "#96928a", "cloth", 4, rough=0.9)
    G(box("lantai_dok", (24, 22, 0.1), (o.x, o.y - 4, -0.05), mat_textured("aspal_dok", "#5a5c60", "#4c4e52", "cloth", 3, rough=0.85), bevel=0))
    G(box("platform_dok", (12, 3.0, 1.1), (o.x, o.y + 3.5, 0.55), beton, bevel=0.03), 0.015)
    box("tepi_kuning", (12, 0.2, 0.12), (o.x, o.y + 2.0, 1.1), mat("pita_kuning", "#f2c230", rough=0.4), bevel=0)
    G(box("dinding_dok", (16, 0.4, 7), (o.x, o.y + 5.2, 3.5), mat("dinding_dok", "#d9d2c4", rough=0.85), bevel=0.02), 0.02)
    G(box("rolling_door", (3.6, 0.1, 3.0), (o.x - 3.5, o.y + 4.95, 2.6), mat_textured("rolling", "#9aa0a8", "#8a9098", "brick", 6, rough=0.4), bevel=0.01), 0.012)
    # pintu karyawan (baja, setengah terbuka) + papan "Khusus Karyawan"
    G(box("kusen_karyawan", (1.5, 0.3, 2.5), (o.x + 2.2, o.y + 5.0, 2.35), mat("kusen", "#4a4e54", rough=0.4, metal=0.5), bevel=0.02), 0.012)
    box("lubang_karyawan", (1.2, 0.32, 2.2), (o.x + 2.2, o.y + 5.0, 2.2), mat("gelap_dalam", "#1c1d20", rough=1.0), bevel=0)
    pv = empty("engsel_karyawan", (o.x + 1.6, o.y + 4.85, 1.1))
    G(box("daun_pintu", (1.2, 0.06, 2.2), (0.6, 0, 1.1), mat("baja_pintu", "#7c8590", rough=0.35, metal=0.6), parent=pv, bevel=0.01), 0.012)
    pv.rotation_euler = (0, 0, -1.95); OBJ["pintu_karyawan"] = pv     # terbuka lebar (2026-11-15: −1,1 → daun pintu menghalangi troli)
    bidang("papan_karyawan", 1.6, 0.52, (o.x + 2.2, o.y + 4.78, 3.95), mat_gambar("img_karyawan", tekstur("papan_karyawan.png"), emit=0.3))
    for x in (-6, 6): lampu(f"dok_L{x}", "AREA", 250, "#fff0d8", (o.x + x * 0.5, o.y + 3.5, 6.5), ukuran=3)
    G(box("tangga_dok", (1.2, 1.6, 0.55), (o.x + 4.6, o.y + 1.4, 0.27), beton, bevel=0.02), 0.012)
    # bak terbuka mundur ke dok, kardus bunga di bak
    bt = bak_terbuka("bak_bunga", (o.x + 0.8, o.y - 1.6, 0), -math.pi / 2)
    rr = random.Random(9)
    OBJ["kardus_bak"] = [kardus_bunga(f"kardus_bak{i}", ((-0.4 - (i // 2) * 0.62), (-0.35 + (i % 2) * 0.62), 0.86), parent=bt, rr=rr) for i in range(6)]
    for k in OBJ["kardus_bak"]: k.rotation_euler = (0, 0, math.pi / 2)
    # troli dengan kardus bunga di platform
    tr = empty("troli", (o.x + 1.75, o.y + 3.0, 1.1))
    G(box("troli_dasar", (0.9, 0.6, 0.06), (0, 0, 0.18), mat("troli", "#3a6aa8", rough=0.4), parent=tr, bevel=0.01), 0.008)
    rod("troli_gagang", (-0.45, -0.28, 0.2), (-0.45, -0.28, 1.0), 0.02, mat("besi_hitam", "#222222"), parent=tr)
    rod("troli_gagang2", (-0.45, 0.28, 0.2), (-0.45, 0.28, 1.0), 0.02, mat("besi_hitam", "#222222"), parent=tr)
    rod("troli_gagang3", (-0.45, -0.28, 1.0), (-0.45, 0.28, 1.0), 0.02, mat("besi_hitam", "#222222"), parent=tr)
    for sx in (-0.38, 0.38):
        for sy in (-0.25, 0.25): cyl("troli_roda", 0.07, 0.04, (sx, sy, 0.07), mat("ban_#141414", "#141414"), rot=(math.pi / 2, 0, 0), parent=tr)
    for i in range(3):
        kardus_bunga(f"kardus_troli{i}", (0.05, -0.1 + (i % 2) * 0.2, 0.21 + (i // 2) * 0.38), parent=tr, rr=rr)
    OBJ["troli"] = tr
    tr.rotation_euler = (0, 0, TROLI_RZ)


def restoran():
    o = RESTO
    lantai = P.mat_ubin("parket", "#b08458", "#a4784e", "#7a5434", 0.45, rough=0.35)
    G(box("lantai_resto", (18, 14, 0.1), (o.x, o.y, -0.05), lantai, bevel=0))
    box("plafon_resto", (18, 14, 0.1), (o.x, o.y, 4.2), mat("plafon_2009", "#f5f1e8"), bevel=0)
    box("dinding_resto_blk", (18, 0.3, 4.2), (o.x, o.y - 7, 2.1), mat("dinding_krem", "#ece2cf"), bevel=0)
    for sx in (-1, 1): box("dinding_resto_sisi", (0.3, 14, 4.2), (o.x + sx * 9, o.y, 2.1), mat("dinding_krem", "#ece2cf"), bevel=0)
    # dinding jendela besar (y +7) menghadap taman pagi
    kp = mat_alpha("kaca_resto", "#e2f2f8", 0.15, rough=0.03); rangka = mat("rangka_resto", "#2e3136", rough=0.35, metal=0.6)
    OBJ["kaca_resto"] = []
    for i, x in enumerate(range(-8, 9, 2)):
        G(box(f"mulion_resto{i}", (0.1, 0.18, 4.2), (o.x + x, o.y + 7, 2.1), rangka, bevel=0.01), 0.008)
        if x < 8: OBJ["kaca_resto"].append(box(f"kaca_resto{i}", (1.9, 0.04, 4.1), (o.x + x + 1, o.y + 7, 2.1), kp, bevel=0))
    G(box("kusen_bawah", (18, 0.25, 0.15), (o.x, o.y + 7, 0.07), rangka, bevel=0.01))
    # taman pagi di luar jendela
    G(box("rumput_resto", (60, 30, 0.1), (o.x, o.y + 22, -0.06), mat_textured("rumput_pagi", "#78a64e", "#64923e", "cloth", 8, rough=0.9), bevel=0))
    for i, x in enumerate(range(-14, 15, 5)):
        G(cyl(f"palem_resto{i}", 0.16, 5.5, (o.x + x, o.y + 14, 2.75), mat("batang", "#6a4a32", rough=0.8)), 0.01)
        for k in range(6):
            a = k * 1.05
            G(sphere(f"daun_palem{i}{k}", 0.4, (o.x + x + 1.3 * math.cos(a), o.y + 14 + 1.3 * math.sin(a), 5.4), mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7),
                     scale=(2.6, 0.6, 0.3), seg=12), 0.01)
            bpy.data.objects[f"daun_palem{i}{k}"].rotation_euler = (0, 0.35, a)
    G(box("gedung_jauh", (40, 6, 22), (o.x, o.y + 34, 11), mat("gedung_jauh", "#c9d3dc", rough=0.8), bevel=0.05), 0.02)
    # meja bertaplak putih & kursi (3×3), prasmanan di belakang
    taplak = mat("taplak", "#fbfaf6", rough=0.8); kursi_m = mat("kursi_resto", "#6b3f2a", rough=0.6)
    piring = mat("piring", "#ffffff", rough=0.3); gelas = mat_alpha("gelas", "#e8f6fb", 0.35)
    OBJ["meja"] = []; OBJ["kursi"] = []
    rr = random.Random(17)
    for ix in range(3):
        for iy in range(3):
            cx, cy = o.x - 4.5 + ix * 4.5, o.y - 3.0 + iy * 3.2
            m = empty(f"meja{ix}{iy}", (cx, cy, 0))
            G(cyl(f"meja{ix}{iy}_atas", 0.6, 0.76, (0, 0, 0.38), taplak, parent=m, bevel=0.02), 0.01)
            for k in range(2):
                a = k * math.pi
                cyl(f"meja{ix}{iy}_piring{k}", 0.13, 0.02, (0.32 * math.cos(a), 0.32 * math.sin(a), 0.77), piring, parent=m, bevel=0.004)
                cyl(f"meja{ix}{iy}_gelas{k}", 0.035, 0.12, (0.25 * math.cos(a + 0.6), 0.25 * math.sin(a + 0.6), 0.83), gelas, parent=m, bevel=0.003)
            G(sphere(f"meja{ix}{iy}_vas", 0.06, (0, 0, 0.86), mat("bunga0", "#e8507a"), seg=10, parent=m), 0.005)
            OBJ["meja"].append(m)
            for k in range(2):
                a = k * math.pi + rr.uniform(-0.15, 0.15)
                kr = empty(f"kursi{ix}{iy}{k}", (cx + 0.85 * math.cos(a), cy + 0.85 * math.sin(a), 0)); kr.rotation_euler = (0, 0, a)
                G(box(f"kursi{ix}{iy}{k}_duduk", (0.45, 0.45, 0.06), (0, 0, 0.46), kursi_m, parent=kr, bevel=0.02), 0.008)
                G(box(f"kursi{ix}{iy}{k}_sandar", (0.06, 0.45, 0.5), (0.22, 0, 0.72), kursi_m, parent=kr, bevel=0.02), 0.008)
                for sx in (-0.18, 0.18):
                    for sy in (-0.18, 0.18): cyl(f"kursi_k", 0.02, 0.45, (sx, sy, 0.225), kursi_m, parent=kr, bevel=0)
                OBJ["kursi"].append(kr)
    G(box("prasmanan", (7, 0.9, 0.9), (o.x, o.y - 6.2, 0.45), mat("taplak", "#fbfaf6"), bevel=0.03), 0.01)
    for k in range(5):
        G(sphere(f"tudung{k}", 0.35, (o.x - 2.8 + k * 1.4, o.y - 6.2, 0.92), mat("baja_lift", "#b8bcc2", rough=0.25, metal=0.9), scale=(1, 0.8, 0.6),
                 seg=16, cut=lambda c: c.z < 0), 0.008)
    lampu("resto_L", "AREA", 400, "#ffe8c8", (o.x, o.y, 4.0), ukuran=12).data.use_shadow = False


def bangun_dunia():
    L = Langit("#ffe6c0", "#f0d8b8", "#9ec4e6", 1.2); OBJ["langit"] = L
    matahari("matahari_pagi", 4.0, "#ffd9a0", (math.radians(68), 0, math.radians(195)), sudut=0.03)   # rendah dari arah taman (+Y)
    lobi(); dok(); restoran()


def bangun_tokoh():
    # 6a: tamu palsu dari belakang (tanpa wajah), resepsionis, porter
    TKH["tamu"] = T("TamuPalsu", (0.35, 2.85, 0), math.pi, kulit="#9c6a45", baju="#e9e6de", celana="#3b3f4a", rambut="#151515", seed=91)
    OBJ["koper"] = P.koper("koper_tamu", (-0.2, 2.7, 0), "#2f3742", rotz=0.0)
    TKH["resep"] = R = T("Resepsionis", (0.0, 4.95, 0.22), 0.0, kulit="#a8714a", baju="#6a1f2a", celana="#2a2e3a", gaya_rambut="bun", rambut="#141210", seed=92)
    P.hijab(R, "#e8d8c0")
    TKH["porter"] = T("Porter", (5.2, 1.0, 0), math.pi * 0.7, kulit="#7a4e30", baju="#6a1f2a", celana="#2a2e3a", topi="peci", warna_topi="#6a1f2a", seed=93)
    seketika(TKH["tamu"], F0, shR=(-0.6, -0.1, 0.1), elR=0.4)
    seketika(R, F0, shL=(-1.2, 0.1, 0), elL=0.6)
    scn.frame_set(F0); bpy.context.view_layer.update()
    kartu = bidang("kartu_kunci", 0.085, 0.054, (0, 0, 0), mat_gambar("img_kartu", tekstur("kartu_kunci.png"), rough=0.4), rot=(math.pi / 2, 0, 0))
    P.pegang(TKH["tamu"], "R", kartu, dz=0.0)
    # 6b: pekerja pemasok mendorong troli (seragam kerja polos)
    TKH["pemasok"] = W = T("Pemasok", (DOK.x + 1.5, DOK.y + 2.13, 1.1), PEMASOK_RZ, kulit="#7a4e30", baju="#4a6a3a", celana="#3a3a44", topi="peci",
                           warna_topi="#2f4a2a", seed=94)
    seketika(W, F0, shL=(-1.25, 0, 0), elL=0.3, shR=(-1.25, 0, 0), elR=0.3, spine=(0.18, 0, 0))
    TKH["pemasok2"] = T("Pemasok2", (DOK.x - 0.65, DOK.y - 3.3, 0), math.pi, kulit="#6f4529", baju="#4a6a3a", celana="#3a3a44", seed=95)


def bangun_shot():
    global F_LEDAK
    # ---------- 6a: dari belakang bahu tamu (wajah tak pernah terlihat)
    a, b, _ = RANGE["6a"]
    ekspresi_seketika(TKH["resep"], a, "senyum")
    Tm = TKH["tamu"]; kp = OBJ["koper"]
    jalan(Tm, a + 2, a + 30, (0.35, 1.7, 0), (0.35, 2.85, 0), langkah=10, lengan=False)
    P.netral_kaki(Tm, a - 1); P.netral_kaki(Tm, a + 36)
    kunci(kp, "location", [(a + 2, (-0.2, 1.55, 0)), (a + 30, (-0.2, 2.7, 0))])
    pose(Tm, a + 34, dur=12, shR=(-1.45, -0.1, 0.1), elR=0.25)                    # menyerahkan kartu
    pose(TKH["resep"], a + 44, dur=10, shL=(-1.45, 0.1, 0), elL=0.3)
    lihat(TKH["resep"], a + 20, yaw=0.0, pitch=-0.15, dur=8)
    P.mondar(TKH["porter"], a - 10, b, (5.2, 1.0, 0), (6.6, 5.2, 0), kec=0.8)
    cam("6a", (2.0, -0.4, 1.95), (-0.1, 4.6, 1.25), 40, keys_loc=[(1.0, (1.85, -0.2, 1.92))])
    # ---------- 6b: troli kardus bunga masuk pintu karyawan; sudut rendah
    a, b, _ = RANGE["6b"]
    tr = OBJ["troli"]; W = TKH["pemasok"]
    # 2026-11-15: dulu pemasok menghadap ke samping (jalan mundur) dan troli tidak lurus ke pintu; kini mendorong dari gagang, lurus ke pintu
    kunci(tr, "location", [(a, (DOK.x + 1.75, DOK.y + 3.0, 1.1)), (b, (DOK.x + 2.13, DOK.y + 4.3, 1.1))])
    jalan(W, a, b, (DOK.x + 1.5, DOK.y + 2.13, 1.1), (DOK.x + 1.88, DOK.y + 3.43, 1.1), langkah=12, rotz=PEMASOK_RZ)
    W2 = TKH["pemasok2"]
    seketika(W2, a, shL=(-1.3, 0.25, 0), elL=0.45, shR=(-1.3, -0.25, 0), elR=0.45)
    kb = kardus_bunga("kardus_angkat", (0, -0.42, 0.12), parent=W2["spine"], rr=random.Random(4))
    jalan(W2, a + 4, b, (DOK.x - 0.65, DOK.y - 3.3, 0), (DOK.x - 0.75, DOK.y + 1.25, 0), langkah=11, lengan=False, rotz=math.pi)   # sisi kiri bak (dulu menembus mobil)
    tampak_shot(W2["root"], ["6b"])
    cam("6b", (DOK.x - 3.2, DOK.y - 3.2, 0.6), (DOK.x + 1.6, DOK.y + 4.0, 2.2), 35, keys_loc=[(1.0, (DOK.x - 2.8, DOK.y - 3.0, 0.62))])
    # ---------- 6c: restoran tenang → kilat, meja & kursi terlempar, jendela pecah keluar, asap
    a, b, _ = RANGE["6c"]
    F_LEDAK = fl = min(F(59.4), b - 10)
    pusat = RESTO + Vector((0.0, 0.4, 1.0))
    LD = P.ledakan("ledak_resto", tuple(pusat), fl, skala=1.0, seed=11, arah=(0, 1, 0.2), lantai=0.02, lampu_kuat=2000, n_kaca=60, terang=0.55,
                   warna_puing=("#6b3f2a", "#fbfaf6", "#b08458", "#d8d2c6"))
    rr = random.Random(23)
    for ob in OBJ["meja"] + OBJ["kursi"]:                  # terlempar menjauh dari pusat (tanpa melewati dinding)
        d = (ob.location - pusat); d.z = 0; jarak = d.length; d = d.normalized()
        if jarak > 7.5: continue
        kuat = max(0.0, 1.0 - jarak / 7.5)
        p0 = ob.location.copy(); f0 = fl + int(jarak * 0.6)
        v = d * (6 + 8 * kuat) + Vector((0, 0, 3 + 5 * kuat))
        ob.keyframe_insert("location", frame=f0 - 1); ob.keyframe_insert("rotation_euler", frame=f0 - 1)
        P._balistik(ob, tuple(p0), tuple(v), f0, b - f0 + 2, lantai=0.0,
                    putar=Vector((rr.uniform(-8, 8), rr.uniform(-8, 8), rr.uniform(-4, 4))) * kuat)
    for kc in OBJ["kaca_resto"]:
        tampak(kc, 1, True); tampak(kc, fl + 1, False)
    kunci(scn.view_settings, "exposure", [(1, 0.0), (fl - 1, 0.0), (fl, 1.0), (fl + 3, 0.35), (fl + 8, 0.0)])
    c, r, t = cam("6c", (RESTO.x + 3.2, RESTO.y - 6.2, 2.4), (RESTO.x - 0.6, RESTO.y + 4.0, 1.4), 24, keys_loc=[(1.0, (RESTO.x + 3.1, RESTO.y - 6.0, 2.4))])
    if c: getar(c, fl + 1, kuat=0.06, lama=16)


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
