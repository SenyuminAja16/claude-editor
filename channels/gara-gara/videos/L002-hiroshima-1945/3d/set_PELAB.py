"""Set PELAB — pelabuhan Amerika 1941, siang terang (Pantai Barat).
3a  pembuka ekstra lebar dari atas dermaga: kapal tanker, deretan tangki minyak putih & drum, crane memuat ke kapal dagang, tumpukan baja.
    LD rantai & bollard. Label: 1941 · AMERIKA SERIKAT.
3b  crane mengangkat batang baja & drum minyak ke palka kapal (yang menuju Jepang — tanpa tulisan); kamera rendah di bawah crane, naik mengikuti muatan.
Dermaga sepanjang X di y=0 (permukaan z=1.5), laut y>0. Gudang & tangki di y<0.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
from set_NAGA import _derek_kisi, DZ

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2, vinyet=0.3, hangat=0.03, hidup=0.32)


def _tangki(nama, loc, r=9, h=11):
    """Tangki timbun minyak: silinder putih, atap kerucut landai, tangga melingkar, sabuk pelat."""
    root = empty(nama, loc)
    putih = mat_textured("cat_tangki", "#d8d4ca", "#bab4a8", "cloth", 3, rough=0.5)
    G(cyl(nama + "_badan", r, h, (0, 0, h / 2), putih, parent=root, seg=48, bevel=0.05), 0.012)
    G(cyl(nama + "_atap", r + 0.2, 1.4, (0, 0, h + 0.7), putih, r2=1.0, parent=root, seg=48, bevel=0.02), 0.01)
    for z in (h * 0.33, h * 0.66):
        torus(f"{nama}_sabuk{z:.0f}", r + 0.03, 0.06, (0, 0, z), mat("sabuk_tangki", "#6a6660", metal=0.4), parent=root, seg=64)
    besi = mat("tangga_tangki", "#4a4a48", metal=0.5)
    n = 14
    for k in range(n):                                       # tangga spiral (anak tangga diagonal di dinding)
        a = 0.1 + k * 0.09; z = 0.6 + k * (h - 0.6) / n
        x, y = (r + 0.35) * math.cos(a), (r + 0.35) * math.sin(a)
        box(f"{nama}_tg{k}", (0.9, 0.35, 0.06), (x, y, z), besi, rot=(0, 0, a + math.pi / 2), parent=root, bevel=0)
        rod(f"{nama}_pg{k}", (x, y, z), (x, y, z + 1.0), 0.025, besi, parent=root, seg=4)
    return root


def _gudang(nama, loc, w, d, h, rz=0.0, warna="#8a5a44"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    dind = Z.mat_foto(f"gudang_{warna}", "Bricks097", 1.6, tint=warna, tint_kuat=0.5, kotor=0.4)
    G(box(nama + "_d", (w, d, h), (0, 0, h / 2), dind, parent=root, bevel=0.05), 0.01)
    atap = Z.mat_foto("seng_gudang", "CorrugatedSteel005", 0.25, tint="#6a6c6e", tint_kuat=0.8, karat=0.25)
    tr = math.atan2(1.6, d / 2)
    for sy in (-1, 1):
        a = box(f"{nama}_a{sy}", (w + 0.6, d / 2 / math.cos(tr) + 0.4, 0.12), (0, sy * d / 4, h + 0.8), atap, rot=(sy * -tr, 0, 0), parent=root, bevel=0.01)
        G(a, 0.008)
    for k in range(int(w / 8)):                              # pintu gulung besar ke arah dermaga
        box(f"{nama}_p{k}", (4.0, 0.1, 4.5), (-w / 2 + 4 + k * 8, d / 2 + 0.03, 2.25), mat("pintu_gulung", "#5a6066", metal=0.4, rough=0.5), parent=root, bevel=0)
    return root


def bangun():
    rr = random.Random(41)
    Z.langit_nishita("siang", kuat=1.5)
    matahari("mentari", 4.0, "#fff4e0", (math.radians(40), 0, math.radians(150)), sudut=0.02)
    LT.laut("laut", pusat=(0, 120), spasial=60, ulang=8, resolusi=10, warna="#2a4e5e", warna_jauh="#2a4a58", tinggi=0.3, angin=7, z=0.0)
    batu = Z.mat_foto("dermaga_beton", "Concrete034", 0.4, tint="#9a968e", tint_kuat=0.35, kotor=0.5, kotor_bawah=0.8)
    Z.tanah("darat", (900, 400), loc=(0, -200, DZ), aid="Asphalt031", tint="#5a5856", kuat=0.8, skala=0.3)
    G(box("dermaga", (420, 2.0, DZ + 3), (40, -1.0, (DZ - 3) / 2), batu, bevel=0.05), 0.0)
    # bolard + rantai tambat (LD)
    besi_g = mat("bolard_as", "#2a2a2a", metal=0.5)
    for k in range(40):
        G(cyl(f"bolard{k}", 0.25, 0.6, (-160 + k * 10, -0.6, DZ + 0.3), besi_g, seg=12), 0.004)
    for k in range(28):                                       # rantai: mata rantai torus bergantian arah
        x = 9.2 + k * 0.13
        torus(f"rantai{k}", 0.07, 0.02, (x, -0.6 + 0.02 * math.sin(k), DZ + 0.4 - 0.25 * math.sin(math.pi * k / 27)),
              mat("rantai_besi", "#3a3634", metal=0.7, rough=0.45), rot=((k % 2) * math.pi / 2, math.pi / 2, 0))
    # kapal tanker (hitam-merah, rumah di buritan) + kapal dagang menerima muatan
    T_ = LT.kapal_uap("tanker", lambung="#2a2c30", bawah="#7a2a22", garis_putih=False, rumah="#e8e2d4", lentera=False, layar=False, muatan=False)
    T_["root"].location = (-36, 10.0, 0.2); T_["root"].scale = (1.2, 1.1, 1.0)
    K = LT.kapal_uap("dagang_as", lambung="#3a4048", bawah="#6a2a22", garis_putih=True, rumah="#e0dccc", lentera=False, layar=False, muatan=False)
    K["root"].location = (30, 9.0, 0.2)
    # palka terbuka di kapal dagang (lubang gelap)
    box("palka", (5.0, 4.0, 0.3), (22, 9.0, K["DK"] + 0.25), mat("palka_gelap", "#0e0e0e"), bevel=0)
    # crane kisi di dermaga, kait membawa ikatan batang baja (3a–3b)
    dr, kait = _derek_kisi("crane", (22, -3.0, DZ), tinggi=20, lengan=13, rz=math.pi / 2)
    baja = mat("baja_batang", "#5a5856", metal=0.75, rough=0.4)
    ikat = empty("ikatan_baja", (0, 0, 0)); ikat.parent = kait
    for i in range(3):
        for j in range(3):
            G(box(f"batang{i}{j}", (0.2, 6.0, 0.2), (-0.25 + i * 0.25, 0, -1.4 - j * 0.25), baja, parent=ikat, bevel=0.01), 0.002)
    for sx in (-1, 1):
        rod(f"sling{sx}", (0, 0, 0), (0, sx * 2.0, -1.25), 0.02, mat("sling", "#1a1a1a"), parent=ikat)
    a, b, _ = RANGE["3a"]; a2, b2, _ = RANGE["3b"]
    # kait (lokal derek: x=lengan-1 di atas dermaga→kapal): naik dari dermaga lalu berayun ke atas palka
    kunci(kait, "location", [(1, (12, 0, 20 - 17)), (a2, (12, 0, 20 - 17)), (a2 + int((b2 - a2) * 0.7), (12, 0, 20 - 8)), (b2 + 10, (12, 0, 20 - 7))])
    kunci(dr, "rotation_euler", [(a, (0, 0, math.pi / 2 - 0.25)), (a2 + int((b2 - a2) * 0.4), (0, 0, math.pi / 2 - 0.25)), (b2 + 20, (0, 0, math.pi / 2 - 0.12))])
    # tumpukan batang baja & drum di dermaga
    for k in range(5):
        for j in range(4 - k % 2):
            G(box(f"tumpuk_baja{k}{j}", (8, 0.22, 0.22), (8 + j * 0.0, -5.5 - k * 0.3, DZ + 0.11 + j * 0.23), baja, bevel=0.01), 0.002)
    m_drum = [mat(f"drum_as{i}", c, rough=0.5, metal=0.4) for i, c in enumerate(("#3a5a3a", "#8a2a22", "#5a5a5e", "#2a3a5a"))]
    for k in range(72):
        i, j, t = k % 12, (k // 12) % 3, k // 36
        G(cyl(f"drum{k}", 0.3, 0.88, (30 + i * 0.66, -5 - j * 0.66, DZ + 0.44 + t * 0.9), m_drum[(k * 5) % 4], seg=16, bevel=0.02), 0.003)
    # deretan tangki minyak & gudang di belakang dermaga, rel kereta, menara air, kota di bukit jauh
    for k in range(5):
        _tangki(f"tangki{k}", (34 + k * 22, -34 - (k % 2) * 7, DZ))
    pipa = mat("pipa_minyak", "#3a3a38", metal=0.5, rough=0.5)
    for k in range(3):                                         # jalur pipa dari tangki ke dermaga tanker
        y = -22 - k * 0.6; z = DZ + 0.5 + k * 0.05
        rod(f"pipa_a{k}", (40, y, z), (-30 + k * 0.6, y, z), 0.18, pipa, seg=12)
        rod(f"pipa_b{k}", (-30 + k * 0.6, y, z), (-30 + k * 0.6, -1.5, z), 0.18, pipa, seg=12)
        for x in range(-28, 40, 6):
            box(f"penyangga{k}{x}", (0.3, 0.4, 0.5), (x, y, DZ + 0.25), mat("beton_kecil", "#7a7670"), bevel=0.02)
    for k in range(3):                                         # tumpukan peti & drum tambahan di lapangan
        for j in range(10):
            G(cyl(f"drum_l{k}{j}", 0.3, 0.88, (8 + j * 0.66, -14 - k * 0.66, DZ + 0.44), m_drum[(j + k) % 4], seg=16, bevel=0.02), 0.003)
    kayu_p = Z.mat_foto("peti_as", "Planks037A", 1.4, tint="#a08058", tint_kuat=0.4)
    for k in range(12):
        G(box(f"peti_as{k}", (1.2, 1.2, 1.0), (16 + (k % 4) * 1.3, -16 - (k // 4) * 1.3, DZ + 0.5), kayu_p, bevel=0.02), 0.004)
    for k in range(4):
        _gudang(f"gudang{k}", (-150 + k * 36, -24, DZ), 30, 14, 8, warna=("#8a5a44", "#7a6a5a", "#9a6a4a", "#6a5a4a")[k])
    Z.rel("rel_dermaga", (-150, -8), (200, -8))
    for k in range(6):                                        # gerbong tangki di rel
        x = -40 + k * 11
        G(cyl(f"gerbong{k}", 1.3, 9.5, (x, -8, DZ + 2.0), mat("gerbong_tangki", "#1e1e1e", metal=0.4, rough=0.5), rot=(0, math.pi / 2, 0), seg=24, bevel=0.05), 0.006)
        for dx in (-3.5, 3.5):
            G(cyl(f"roda_gb{k}{dx}", 0.45, 1.6, (x + dx, -8, DZ + 0.75), mat("roda_gb", "#2a2a2a", metal=0.6), rot=(math.pi / 2, 0, 0), seg=16), 0.004)
    mt = empty("menara_air", (70, -60, DZ))
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(f"kaki_air{sx}{sy}", (sx * 3, sy * 3, 0), (sx * 2.2, sy * 2.2, 18), 0.18, mat("besi_menara_air", "#5a5450", metal=0.4), parent=mt)
    G(cyl("tong_air", 3.6, 5, (0, 0, 20.5), mat_textured("kayu_tong", "#7a5a3a", "#5a4028", "wood", 2), parent=mt, seg=32), 0.01)
    G(cyl("atap_air", 3.9, 1.5, (0, 0, 23.7), mat("atap_air", "#4a4a46"), r2=0.2, parent=mt, seg=32), 0.01)
    for k in range(40):                                       # kota bata di bukit jauh
        x, y = rr.uniform(-250, 250), rr.uniform(-260, -180)
        h = rr.uniform(10, 40)
        G(box(f"kota{k}", (rr.uniform(12, 25), 15, h), (x, y, DZ + h / 2), Z.mat_foto(f"kota_{k % 3}", "Bricks097", 0.5, tint=("#9a7a62", "#c8b89a", "#7a6a5a")[k % 3], tint_kuat=0.6), bevel=0.1), 0.006)
    G(sphere("bukit_kota", 1.0, (0, -420, -40), mat("bukit_kering", "#9a8a5a", rough=0.95), scale=(600, 200, 110), seg=48), 0.0)
    # pekerja dermaga (overall biru, topi) + forklift? (1941: kereta dorong & truk)
    for k in range(8):
        P = T(f"Buruh{k}", (6 + k * 4.2 + (5.0 if 19 < 6 + k * 4.2 < 25 else 0), -3.2 - (k % 3) * 1.1, DZ), rr.uniform(0, 6.28), kulit=("#d8b090", "#b8865e", "#8a5a3a")[k % 3],
              baju=("#3a5a7a", "#5a6a7a", "#c9b89a")[k % 3], celana="#2a3240", topi="cap" if k % 2 else "straw")
    Z.truk_tua("truk_as", (12, -12, DZ), rz=math.pi / 2, warna="#6a2a22", terpal=False)
    # burung camar
    m_c = mat("camar", "#f0f0ec", rough=0.6)
    for k in range(6):
        c = empty(f"camar{k}", (rr.uniform(-20, 50), rr.uniform(0, 30), rr.uniform(14, 26)))
        sphere(f"camar_b{k}", 0.18, (0, 0, 0), m_c, scale=(1.5, 0.6, 0.6), parent=c, seg=10)
        for sx in (-1, 1):
            box(f"camar_s{k}{sx}", (0.25, 0.7, 0.03), (0, sx * 0.4, 0.05), m_c, rot=(sx * 0.3, 0, 0), parent=c, bevel=0)
        kunci(c, "location", [(a - 20, tuple(c.location)), (b2 + 20, (c.location.x + rr.uniform(20, 40), c.location.y + rr.uniform(-10, 10), c.location.z))], "LINEAR")
    # kamera
    cam("3a", (-4, -52, 26), (26, 2, 2), 24, keys_loc=[(1.0, (8, -54, 26))], keys_tgt=[(1.0, (38, 2, 2))], goyang=0.002)
    fokus = empty("fokus_baja", (0, 0, 0)); fokus.parent = ikat; fokus.location = (0, 0, -1.6)
    cam("3b", (25, -7.5, DZ + 1.2), (24, 6, DZ + 6), 32, keys_tgt=[(0.7, (26, 7, DZ + 13)), (1.0, (25, 8, DZ + 14))],
        keys_loc=[(1.0, (25, -7.0, DZ + 2.5))], dof=(fokus, 5.6), goyang=0.002)
