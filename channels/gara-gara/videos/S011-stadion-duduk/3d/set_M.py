"""Set M — Stadion Kanjuruhan, Malang, sesudah dibangun ulang (7f fasad, 7g tribun). Bentuk asli (sumber/ref-visual/kanj_sheet.jpg):
mangkuk oval rendah satu tingkat, lintasan atletik merah, hanya tribun barat beratap (kanopi biru miring, rangka baja di bawahnya,
dua lantai dengan ruang kaca), kursi tunggal motif gelombang biru tua–biru muda–putih dengan garis kuning, pagar putih rendah di depan,
empat menara lampu, papan skor di seberang; fasad luar putih dengan ornamen lengkung biru-putih berlubang, papan "PINTU GATE 1".
Tanpa adegan tragedi 2022 (storyboard): stadion kosong, bersih, siang mendung terang, pegunungan samar.
Tribun barat = sisi −Y.
"""
import math, random
import bpy
from umum import *
import umum as U
import pustaka as PK
import stadion as SD

SELESAI = dict(bloom_kuat=0.2, bloom_ambang=1.4, vinyet=0.28, hangat=0.0, hidup=0.3)
DK = dict(L=42.195, R=36.5)
O0, BARIS, DALAM, NAIK, Z0 = 12.0, 24, 0.8, 0.42, 0.8


def gelombang(i, r, x, y):
    a = math.atan2(y, x)
    v = math.sin(a * 7 + r * 0.32) + 0.35 * math.sin(a * 17 - r * 0.2)
    if v > 1.05: return "#f2c418"
    if v > 0.55: return "#eef2f6"
    if v > -0.1: return "#3d93e6"
    return ("#1f45b0", "#2350c0")[(i + r) % 2]


def bangun():
    rr = random.Random(65)
    SD.langit_awan("#e6e9ec", "#c8d0d8", "#9fb0c2", awan="#f6f6f4", cakupan=0.78, kuat=1.15, skala=1.6, gelap_awan="#a5adb6")
    matahari("matahari_mlg", 2.2, "#f4f6ff", (math.radians(30), 0, math.radians(60)), sudut=0.25)   # mendung: bayangan lembut
    SD.lapangan("lapangan_kj")
    SD.lintasan("lintasan_kj", 0.0, 9.8, warna="#a95a48", **DK)
    SD.cincin("apron_kj", "oval", 9.8, O0, 0.01, 0.01, mat("apron_kj", "#3f8a40", rough=0.85), **DK)
    beton = mat("beton_kj", "#d6d6d2", rough=0.75)
    t, inf = SD.tribun_sapu("kj", "oval", O0, BARIS, dalam=DALAM, naik=NAIK, z0=Z0, m=beton, dinding_depan=1.0, dinding_belakang=1.6, **DK)
    aisle = lambda x, y: (int((math.atan2(y, x) + math.pi) / (2 * math.pi) * 150) % 10) != 0
    SD.isi_tribun("kj", "oval", inf, jarak=0.5, warna_kursi=gelombang, sektor=aisle, **DK)
    # pagar putih rendah melengkung di depan tribun: tiang instans + dua rel
    putih = mat("pagar_putih_kj", "#f4f5f6", metal=0.3, rough=0.35)
    for k, z in enumerate((Z0 + 1.0 + 0.1, Z0 + 1.0 + 1.1)):
        pts = SD.denah("oval", O0 - 0.15, **DK)
        cv = bpy.data.curves.new(f"rel_kj{k}", "CURVE"); cv.dimensions = "3D"; cv.bevel_depth = 0.03
        sp = cv.splines.new("POLY"); sp.points.add(len(pts)); sp.use_cyclic_u = True
        for i, (x, y, _, _) in enumerate(pts + [pts[0]]): sp.points[i].co = (x, y, z, 1)
        link(bpy.data.objects.new(f"rel_kj{k}", cv)).data.materials.append(putih)
    src = PK.sumber_koleksi("SRC_tiang_pagar")
    if not src.objects:
        o = cyl("SRC_tiang_pagar_o", 0.025, 1.1, (0, 0, 0.55), putih, bevel=0); PK.pindah_ke(o, src)
    tiang = [(x, y, Z0 + 1.0, 0, "#ffffff", "#000000", 0, 1.0) for x, y, _, _ in SD._rapatkan(SD.denah("oval", O0 - 0.15, **DK), 1.2)]
    SD.sebar("tiang_pagar_kj", src.objects[0], tiang)
    zb = Z0 + BARIS * NAIK
    # tribun barat (−Y): lantai dua (ruang kaca) + tribun atas lurus + kanopi biru miring berangka
    yb = -(DK["R"] + O0 + 0.25 + BARIS * DALAM)
    G(box("gedung_barat", (88, 12, 9), (0, yb - 6.0, zb + 2.5), mat("gedung_barat", "#e9ebec", rough=0.6), bevel=0.05), 0.01)
    for k in range(14):
        box(f"kaca_barat{k}", (5.2, 0.1, 2.4), (-39 + k * 6, yb + 0.02, zb + 1.8), mat("kaca_kj", "#6a8aa8", metal=0.4, rough=0.08), bevel=0)
    t2, inf2 = SD.tribun_lurus("barat_atas", -44, 44, yb + 0.1, 12, dalam=0.8, naik=0.5, z0=zb + 4.0, arah=-1, m=beton, dinding_belakang=3.0)
    pts = []
    for r, (y, z) in enumerate(inf2):
        x = -43.5
        while x < 43.5:
            if int((x + 44) / 0.5) % 24: pts.append((x, y, z, math.pi, gelombang(int(x * 2), r + 30, x, -40), "#000000", 0, 1.0))
            x += 0.5
    SD.sebar("barat_kursi", SD.sumber_kursi(), pts)
    kan = mat("kanopi_kj", "#1f4fc4", metal=0.3, rough=0.35)
    zk = zb + 4.0 + 12 * 0.5 + 7.0
    k_ = box("kanopi_barat", (96, 34, 0.5), (0, yb - 10.0, zk), kan, rot=(math.radians(-7), 0, 0), bevel=0.05)
    G(box("lis_kanopi", (96.4, 0.6, 1.4), (0, yb + 7.0, zk + 2.0), kan, bevel=0.05), 0.01)
    rk = mat("rangka_kanopi", "#d9dde2", metal=0.6, rough=0.3)
    for k in range(13):
        x = -42 + k * 7
        rod(f"rusuk_kj{k}", (x, yb + 6.5, zk + 1.2), (x, yb - 26.0, zk - 2.8), 0.22, rk)
        rod(f"diag_kj{k}", (x, yb + 3.0, zk + 0.5), (x, yb - 22.0, zk - 6.5), 0.14, rk)
        rod(f"kolom_kj{k}", (x, yb - 22.0, 0), (x, yb - 22.0, zk - 2.4), 0.5, mat("kolom_kj", "#e6e8ea", rough=0.5))
    rod("gording_kj", (-45, yb - 4.0, zk + 0.3), (45, yb - 4.0, zk + 0.3), 0.15, rk)
    # empat menara lampu di sudut & papan skor timur
    for k, (x, y) in enumerate(((95, 72), (-95, 72), (95, -78), (-95, -78))):
        SD.menara_lampu(f"menara_kj{k}", (x, y, 0), tinggi=42, arah_ke=(0, 0, 0))
    G(box("papan_skor", (14, 1.0, 6), (DK["L"] + DK["R"] + O0 + 20.5, 0, zb + 5.0), mat("skor_kj", "#14161a", rough=0.3,
          emit="#24313f", strength=0.3), rot=(0, 0, math.pi / 2), bevel=0.05), 0.01)
    # fasad luar putih (sisi utara +Y = gerbang 1) dengan ornamen lengkung biru-putih
    o_f = O0 + 0.25 + BARIS * DALAM + 0.4
    SD.cincin("fasad_kj", "oval", o_f, o_f, 0.0, zb + 2.6, mat("fasad_kj", "#f1f2f1", rough=0.6), **DK)
    SD.cincin("lis_fasad_kj", "oval", o_f + 0.3, o_f + 0.3, zb + 1.6, zb + 2.8, mat("lis_kj", "#e2e4e4", rough=0.5), **DK)
    yf = DK["R"] + o_f + 0.05
    rro = random.Random(8)
    box("pita_orn", (92, 0.05, 3.6), (0, yf + 0.03, 6.6), SD.mat_berlubang("pita_orn", "#cfe0f2", skala=14), bevel=0)
    for k in range(16):
        x = -42 + k * 5.6 + rro.uniform(-0.8, 0.8)
        for j, (c, r0) in enumerate((("#2f63c8", 3.4), ("#eef3fa", 2.6), ("#5a8ae0", 1.9))):
            a0 = math.radians(rro.choice((10, 30, 190, 210)) + j * 15)
            SD.busur_panel(f"orn{k}{j}", (x + j * 1.1, yf + 0.08 + j * 0.03, 6.6 + rro.uniform(-0.5, 0.5)), r0, r0 + 0.7,
                           a0, a0 + math.radians(rro.uniform(110, 160)), SD.mat_berlubang("orn_" + c, c))
    for k in range(10):
        G(box(f"kolom_luar{k}", (0.8, 0.8, 3.6), (-40 + k * 9, yf + 0.5, 1.8), mat("kolom_luar", "#f4f4f2"), bevel=0.03), 0.01)
    for k in range(12):
        x = -40 + k * 7.0
        if abs(x - 4.5) < 2: continue
        G(box(f"jendela_kj{k}", (2.2, 0.1, 1.9), (x, yf + 0.06, 1.6), SD.mat_berlubang("kisi_jendela", "#8fb0d0", skala=30), bevel=0.01), 0.004)
        box(f"pintu_kj{k}", (1.2, 0.1, 2.4), (x + 2.2, yf + 0.06, 1.2), mat("pintu_kj", "#3a4048", rough=0.4), bevel=0.01)
    gate = box("papan_gate1", (1.4, 0.15, 2.6), (4.5, yf + 1.0, 1.8), mat("gate_biru", "#1f4fc4", rough=0.4), bevel=0.03)
    for txt, z, s in (("PINTU", 2.65, 0.26), ("GATE", 2.35, 0.26), ("1", 1.65, 0.75)):
        tc = bpy.data.curves.new(f"t_{txt}", "FONT"); tc.body = txt; tc.align_x = "CENTER"; tc.size = s; tc.extrude = 0.01
        to = link(bpy.data.objects.new(f"t_{txt}", tc)); to.location = (4.5, yf + 1.09, z); to.rotation_euler = (math.pi / 2, 0, math.pi)
        to.data.materials.append(mat("teks_gate", "#ffffff", emit="#ffffff", strength=0.2))
    box("pondasi_batu", (90, 0.8, 0.7), (0, yf + 2.2, 0.35), mat_foto("batu_kj", "PavingStones138", 1.2, tint="#77777a", tint_kuat=0.3), bevel=0)
    # lingkungan: halaman, pohon, pegunungan samar
    box("halaman_kj", (1400, 1400, 0.1), (0, 0, -0.06), mat_foto("paving_kj", "PavingStones138", 1.6, tint="#b4b2ac", tint_kuat=0.6, kotor=0.05), bevel=0)
    SD.hutan("pohon_kj", 500, (-400, 400, -400, 400), lambda x, y: abs(x) < 125 and abs(y) < 115, seed=12)
    SD.gunung("gunung_kj", 16, 3800, tinggi=(120, 330), warna="#b7c1cd", seed=4)

    # ---------------- kamera
    cam("7f", (6.0, yf + 22.0, 1.7), (2.0, yf, 5.0), 28, keys_loc=[(1.0, (6.5, yf + 26.0, 1.9))], goyang=0.001)
    import math as _m
    a0, a1 = _m.radians(-35), _m.radians(-20)
    pc = lambda a, r, z: (DK["L"] + r * _m.cos(a), r * _m.sin(a), z)
    cam("7g", pc(a0, DK["R"] + O0 + 19.8, Z0 + 23 * NAIK + 2.2), (-15.0, -52.0, 6.0), 28,
        keys_loc=[(1.0, pc(a1, DK["R"] + O0 + 19.8, Z0 + 23 * NAIK + 2.2))], keys_tgt=[(1.0, (-30.0, -50.0, 6.0))], goyang=0.001)
