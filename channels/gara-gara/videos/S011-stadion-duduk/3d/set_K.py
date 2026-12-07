"""Set K — Stadion Utama Gelora Bung Karno, Jakarta (7c udara, 7d tribun). Bentuk asli (sumber/ref-visual/gbk1.jpg):
mangkuk oval, lintasan atletik merah, tribun dua tingkat melingkar penuh, atap cincin "temu gelang" baja putih yang hanya
menaungi tingkat atas (tengah terbuka), garis LED putih di tepi dalam atap, kursi mosaik merah–putih–abu, pagar rendah di depan.
Sekeliling: pepohonan Senayan, gedung tinggi Jakarta. Siang tropis cerah berawan.
"""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD

SELESAI = dict(bloom_kuat=0.25, bloom_ambang=1.3, vinyet=0.3, hangat=0.03, hidup=0.3)
DK = dict(L=42.195, R=36.5)


def mosaik(i, r, x, y, tingkat=0):
    a = math.atan2(y, x)
    v = math.sin(a * 9 + r * 0.11 + tingkat * 1.3) + 0.45 * math.sin(a * 23 - r * 0.07) + random.Random(i * 131 + r).uniform(-0.35, 0.35)
    if v > 0.95: return "#eceae6"
    if v > 0.55: return "#9a9ea4"
    return ("#b8141e", "#c41a24", "#a8121a")[(i + r) % 3]


def bangun():
    SD.langit_awan("#dfe8ee", "#a9c9e6", "#4f8fd0", cakupan=0.35, kuat=1.05, skala=1.8)
    matahari("matahari_jkt", 4.0, "#fff4e2", (math.radians(28), 0, math.radians(35)), sudut=0.02)
    SD.lapangan("lapangan_gbk")
    SD.lintasan("lintasan_gbk", 0.0, 9.8, **DK)
    beton = mat("beton_gbk", "#c9c7c2", rough=0.8)
    SD.cincin("apron_gbk", "oval", 9.8, 12.0, 0.01, 0.01, mat("apron_gbk", "#9a9c9e", rough=0.85), **DK)
    # tingkat bawah & atas
    t1, i1 = SD.tribun_sapu("gbk_bawah", "oval", 12.0, 30, dalam=0.8, naik=0.38, z0=1.0, m=beton, dinding_depan=1.2, dinding_belakang=1.0, **DK)
    o2 = 12.0 + 0.25 + 30 * 0.8 - 3.0
    z2 = 1.0 + 30 * 0.38 + 4.2
    t2, i2 = SD.tribun_sapu("gbk_atas", "oval", o2, 32, dalam=0.85, naik=0.55, z0=z2, m=beton, dinding_depan=1.3, dinding_belakang=4.0, **DK)
    SD.cincin("fasad_balkon_gbk", "oval", o2 - 0.05, o2 - 0.05, z2 - 3.2, z2 + 0.6, mat("balkon_gbk", "#e6e4de", rough=0.5), **DK)
    aisle = lambda x, y: (int((math.atan2(y, x) + math.pi) / (2 * math.pi) * 180) % 9) != 0
    SEK = lambda x, y: -52 < x < -20 and y < -40                # sektor renovasi 7d (tribun bawah, sisi −Y)
    SD.isi_tribun("gbk1", "oval", i1, jarak=0.5, warna_kursi=lambda i, r, x, y: mosaik(i, r, x, y, 0),
                  sektor=lambda x, y: aisle(x, y) and not SEK(x, y), **DK)
    kayu = mat_textured("bangku_kayu", "#9a7a52", "#6a4e30", "wood", 4, rough=0.6)
    baris_k, baris_b = [], []
    for r, (o, z) in enumerate(i1):
        pts = [p for p in SD._rapatkan(SD.denah("oval", o, **DK), 0.5) if SEK(p[0], p[1]) and aisle(p[0], p[1])]
        if not pts: continue
        kt = [(x, y, z, SD.rz_ke_dalam(nx, ny), mosaik(i, r, x, y, 0), "#000000", 0, 1.0) for i, (x, y, nx, ny) in enumerate(pts)]
        ko = SD.sebar(f"gbk_sektor{r}", SD.sumber_kursi(), kt); baris_k.append(ko)
        ys = [p[1] for p in pts]; y0 = sum(ys) / len(ys)
        seg = []
        for xa, xb in ((-52, -46), (-45, -39), (-38, -32), (-31, -25), (-24, -20)):
            seg.append(box(f"bangku{r}_{xa}", (xb - xa, 0.35, 0.08), ((xa + xb) / 2, y0, z + 0.42), kayu, bevel=0.01))
            for xk in (xa + 0.3, xb - 0.3): box(f"bangku_kaki{r}_{xk}", (0.08, 0.3, 0.4), (xk, y0, z + 0.2), mat("kaki_besi", "#4a4e54", metal=0.5), bevel=0)
        baris_b.append(seg)
    for ko in baris_k: tampak(ko, 1, True)
    for sg in baris_b:
        for bo in sg: tampak(bo, 1, False)
    if "7d" in SET_SHOTS:
        a, b, _ = RANGE["7d"]
        n = len(baris_k)
        for r, (ko, bo_) in enumerate(zip(baris_k, baris_b)):
            f = a + 20 + int(r * (b - a - 60) / max(1, n))
            tampak(ko, a, False); tampak(ko, f, True)
            for bo in bo_: tampak(bo, a, True); tampak(bo, f, False)
        for k in range(4):
            r = 3 + k * 4; o, z = i1[r]
            P_ = T(f"PekerjaGBK{k}", ((-45.5, -38.5, -31.5, -24.5)[k], -(DK["R"] + o), z), 0.0, baju="#f07a1e", celana="#2a3a5a", kulit="#c9a283",
                   topi="captain", warna_topi="#f2f2ee")
            tampak_shot(P_["root"], ["7d"])
            for j, f in enumerate(range(a + 6 + k * 7, b - 8, 26)):
                pose(P_, f, dur=10, spine=(-0.7 if j % 2 else -0.25, 0, 0), shL=(-1.3, 0.1, 0), elL=0.5, shR=(-1.3, -0.1, 0), elR=0.5)
        tumpuk = empty("tumpukan_bangku", (-30.5, -46.5, 0))
        for k in range(6):
            box(f"tumpuk{k}", (4.0, 0.35, 0.08), (0, 0, 0.05 + k * 0.1), kayu, rot=(0, 0, 0.04 * (k % 3)), parent=tumpuk, bevel=0.01)
        tampak_shot(tumpuk, ["7d"])
    SD.isi_tribun("gbk2", "oval", i2, jarak=0.5, warna_kursi=lambda i, r, x, y: mosaik(i, r, x, y, 1), sektor=aisle, **DK)
    # atap cincin "temu gelang": dari belakang tribun atas menjorok ke dalam sampai di atas baris depan tingkat atas
    o_luar = o2 + 0.25 + 32 * 0.85 + 2.0
    z_atap = z2 + 32 * 0.55 + 9.0
    o_dalam = o2 - 6.0
    atap_m = mat("atap_gbk", "#eef0f2", metal=0.2, rough=0.35)
    SD.cincin("atap_gbk", "oval", o_dalam, o_luar, z_atap + 3.0, z_atap, atap_m, tebal=0.5, **DK)
    SD.rangka_ruang("rangka_gbk", "oval", o_dalam, o_luar, z_atap + 2.6, z_atap - 0.4, mat("rangka_gbk", "#f4f4f2", metal=0.5, rough=0.3),
                    sel=5.0, tebal=0.16, lapis=2.4, **DK)
    SD.cincin("led_gbk", "oval", o_dalam - 0.05, o_dalam - 0.05, z_atap + 2.3, z_atap + 2.9,
              mat("led_gbk", "#ffffff", emit="#ffffff", strength=4.0), **DK)
    # fasad luar: dinding putih + sirip tegak
    SD.cincin("fasad_gbk", "oval", o_luar - 1.0, o_luar - 1.0, 0.0, z_atap - 1.0, mat("fasad_gbk", "#ecebe6", rough=0.6), **DK)
    sirip = mat("sirip_gbk", "#f6f6f4", rough=0.5)
    for k, (x, y, nx, ny) in enumerate(SD._rapatkan(SD.denah("oval", o_luar, **DK), 6.0)):
        o = box(f"sirip{k}", (0.6, 1.4, z_atap + 1.0), (x, y, (z_atap + 1.0) / 2), sirip, bevel=0)
        o.rotation_euler.z = math.atan2(ny, nx)
    # pagar kaca/besi rendah di depan tribun bawah
    pts = SD.denah("oval", 11.6, **DK)
    cv = bpy.data.curves.new("pagar_gbk", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.035
    sp = cv.splines.new("POLY"); sp.points.add(len(pts)); sp.use_cyclic_u = True
    for i, (x, y, _, _) in enumerate(pts + [pts[0]]): sp.points[i].co = (x, y, 2.3, 1)
    link(bpy.data.objects.new("pagar_gbk", cv)).data.materials.append(mat("rel_gbk", "#d0d4d8", metal=0.7, rough=0.3))
    # lingkungan: halaman paving, pohon Senayan, gedung Jakarta
    box("rumput_senayan", (4000, 4000, 0.1), (0, 0, -0.08), mat("tanah_senayan", "#6c8c4c", rough=0.9), bevel=0)
    SD.cincin("plaza_gbk", "oval", o_luar - 1.0, o_luar + 28.0, 0.005, 0.005, mat_foto("paving_gbk", "PavingStones138", 0.25, tint="#b4b2aa",
              tint_kuat=0.5), **DK)
    jl = mat("jalan_gbk", "#55585c", rough=0.85)
    for k, (w, d, x, y) in enumerate(((1400, 14, 0, -190), (1400, 14, 0, 210), (14, 1400, -260, 0), (14, 1400, 280, 0), (10, 400, 0, -390))):
        box(f"jalan{k}", (w, d, 0.05), (x, y, 0.0), jl, bevel=0)
    jauh = lambda x, y: (abs(x) < 165 and abs(y) < 120)
    jalan = lambda x, y: jauh(x, y) or abs(y + 190) < 10 or abs(y - 210) < 10 or abs(x + 260) < 10 or abs(x - 280) < 10
    SD.hutan("pohon_senayan", 2600, (-450, 450, -420, 420), jalan, seed=7, skala=(1.1, 1.9))
    SD.kota("gedung_jkt", 90, (-1400, 1400, -1400, 1400), lambda x, y: math.hypot(x, y) < 520, seed=3, tinggi=(40, 220))

    # ---------------- kamera
    cam("7c", (-110.0, -250.0, 165.0), (0.0, 10.0, 0.0), 30, keys_loc=[(1.0, (-40.0, -268.0, 160.0))], goyang=0.0008)
    cam("7d", (-29.0, -44.0, 2.2), (-37.0, -60.0, 6.0), 32, keys_loc=[(1.0, (-27.0, -40.0, 5.0))], goyang=0.0012)
