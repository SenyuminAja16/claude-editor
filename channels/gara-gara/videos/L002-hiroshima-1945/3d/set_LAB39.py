"""Set LAB39 — ruang kerja ilmuwan, Amerika Serikat 1939 (malam).
7a pembuka dari pintu: meja kayu, papan tulis penuh rumus, rak buku, lampu meja, jendela kota malam; LD kusen & mantel di gantungan.
7b dua ilmuwan tegang di depan papan; satu menggambar inti atom membelah · 7c kotak timbal terbuka berisi batu uranium, label U
7d koran peta Eropa, tangan meremas · 7e mesin ketik mengetik, kertas ditarik · 7f Einstein (kartun generik) menandatangani surat
7g close surat bertanda tangan, frasa 'bombs of a new type' disorot.
Ruang 7×6×3,2: dinding belakang +Y (jendela), papan tulis di dinding kiri (x=−3,4), rak buku di kanan, pintu/kamera di −Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
from set_PETA import tangan

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=0.9, vinyet=0.45, hangat=0.12, hidup=0.24)
MH = 0.78                       # tinggi permukaan meja
DX, DY = 0.4, 0.9               # pusat meja


def mesin_ketik(nama, loc, rz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    hitam = mat("mk_hitam", "#141414", rough=0.25, metal=0.2); krom = mat("krom", "#d8dcdf", metal=0.95, rough=0.15)
    G(box(nama + "_badan", (0.42, 0.34, 0.12), (0, 0, 0.06), hitam, parent=root, bevel=0.03), 0.002)
    G(box(nama + "_atas", (0.40, 0.14, 0.08), (0, 0.1, 0.15), hitam, parent=root, bevel=0.03), 0.002)
    G(cyl(nama + "_rol", 0.035, 0.46, (0, 0.13, 0.21), hitam, rot=(0, math.pi / 2, 0), parent=root, seg=20), 0.002)
    for sx in (-1, 1):
        cyl(f"{nama}_knop{sx}", 0.03, 0.03, (sx * 0.245, 0.13, 0.21), krom, rot=(0, math.pi / 2, 0), parent=root, seg=16)
    rod(nama + "_tuas", (-0.23, 0.13, 0.24), (-0.32, 0.05, 0.26), 0.006, krom, parent=root)
    tuts = []
    tm = mat("tuts", "#e8e4da", rough=0.4)
    for r in range(4):
        for c in range(10 - (r == 3) * 2):
            o = cyl(f"{nama}_tuts{r}_{c}", 0.012, 0.012, (-0.16 + c * 0.034 + r * 0.01, -0.13 + r * 0.035, 0.11 + r * 0.012), tm, parent=root, seg=10)
            tuts.append(o)
    box(nama + "_spasi", (0.2, 0.02, 0.01), (0, -0.165, 0.105), tm, parent=root, bevel=0.003)
    return dict(root=root, tuts=tuts)


def einstein(nama, loc, rz):
    P = T(nama, loc, rz, kulit="#e8c0a0", baju="#8a8a7a", celana="#4a4a4a", sepatu="#2a1c12", rambut="#efefea", gaya_rambut="side", kumis="#e8e8e2")
    h = P["head"]; m = mat("rambut_putih_kusut", "#f2f2ee", rough=0.9)
    rr = random.Random(5)
    for k in range(14):
        a = rr.uniform(0.6, 2.55); b = rr.uniform(-0.2, 0.9)
        x, y, z = 0.33 * math.cos(a) * (1 if k % 2 else -1), 0.05 + 0.25 * math.sin(b), 0.05 + 0.25 * math.sin(a) * 0.6
        o = sphere(f"{nama}_kusut{k}", rr.uniform(0.1, 0.16), (x * 1.1, y, z + 0.05), m, parent=h, seg=10)
        PK._lumpy(o, kuat=0.03, skala=0.05, seed=k)
    sp = P["spine"]
    box(nama + "_kerah", (0.22, 0.02, 0.1), (0, -0.245, 0.45), mat("kemeja_putih", "#efeae0"), parent=sp, bevel=0.01)
    return P


def bangun():
    rr = random.Random(39)
    Langit("#1a2032", "#121828", "#0a0e18", 0.4)
    W, D, H = 7.0, 6.0, 3.2
    R4.ruang("lab", W, D, H, dinding="#c8bca0", panel="#4a3420")
    R4.jendela("jendela_lab", (0.6, D / 2 - 0.1, 1.8), 1.6, 1.5, gambar="kota_malam.png", terang=1.2, tirai="#3a4a5a", cahaya=60)
    # papan tulis di dinding kiri + kapur + penghapus
    bidang("papan_tulis", 3.0, 1.5, (-W / 2 + 0.13, 0.0, 1.75), mat_gambar("papan_rumus.png", tekstur("papan_rumus.png"), rough=0.9), rot=(0, 0, math.pi / 2))
    G(box("baki_kapur", (0.08, 3.0, 0.04), (-W / 2 + 0.16, 0.0, 0.98), mat("kayu_baki", "#5a3a22"), bevel=0.005), 0.001)
    for k in range(3):
        cyl(f"kapur{k}", 0.008, 0.07, (-W / 2 + 0.17, -0.6 + k * 0.2, 1.01), mat("kapur", "#f2f2ee"), rot=(math.pi / 2, 0, 0.2 * k), seg=8)
    # rak buku di dinding kanan
    kayu_rak = mat_textured("kayu_rak", "#5a3a22", "#3a2414", "wood", 3)
    G(box("rak", (0.4, 2.4, 2.4), (W / 2 - 0.3, 0.6, 1.2), kayu_rak, bevel=0.02), 0.003)
    warna_buku = ("#6a2a22", "#2a3a5a", "#3a4a2a", "#8a6a3a", "#4a2a3a", "#c8b48a", "#1e1e1e")
    for s in range(5):
        y = -0.5
        while y < 1.7:
            t = rr.uniform(0.25, 0.4); tb = rr.uniform(0.03, 0.07)
            G(box(f"buku{s}_{int(y * 100)}", (0.26, tb, t), (W / 2 - 0.36, y, 0.12 + s * 0.46 + t / 2), mat(f"buku_{rr.randrange(7)}", rr.choice(warna_buku), rough=0.6),
                  rot=(rr.uniform(-0.05, 0.05) if rr.random() < 0.15 else 0, 0, 0), bevel=0.004), 0.001)
            y += tb + 0.005
        box(f"rak_papan{s}", (0.38, 2.36, 0.03), (W / 2 - 0.32, 0.6, 0.1 + s * 0.46), kayu_rak, bevel=0)
    # meja, kursi, lampu, benda di meja
    R4.meja_besar("meja_lab", (DX, DY, 0), w=1.9, d=0.95, kulit="#3a2a1a")
    R4.kursi("kursi_lab", (DX, DY + 0.75, 0), rz=math.pi, kulit="#4a2a1e")
    R4.lampu_meja("lampu_lab", (DX - 0.7, DY + 0.3, MH), energi=35)
    for k in range(5):                                          # tumpukan buku & kertas
        G(box(f"buku_meja{k}", (0.24, 0.32, 0.04), (DX + 0.75, DY + 0.32, MH + 0.02 + k * 0.042), mat(f"buku_{k}", warna_buku[k], rough=0.6),
              rot=(0, 0, rr.uniform(-0.15, 0.15)), bevel=0.004), 0.001)
    for k in range(4):
        Z.kertas_gambar(f"catatan{k}", 0.21, 0.28, (DX - 0.45 + k * 0.07, DY - 0.05 + k * 0.03, MH + 0.006 + k * 0.001), "dokumen1.png",
                        rot=(-math.pi / 2, 0, rr.uniform(-0.4, 0.4)))
    # kotak timbal + batu uranium (7c)
    timbal = mat("timbal", "#5a5e62", metal=0.7, rough=0.5)
    kb = empty("kotak_timbal", (DX - 0.15, DY + 0.25, MH))
    G(box("kotak_dasar", (0.22, 0.16, 0.08), (0, 0, 0.04), timbal, parent=kb, bevel=0.008), 0.001)
    box("kotak_dalam", (0.19, 0.13, 0.01), (0, 0, 0.079), mat("dalam_gelap", "#1a1a1a"), parent=kb, bevel=0)
    tutup = empty("kotak_tutup_e", (0, 0.08, 0.08), kb); tutup.rotation_euler = (-1.9, 0, 0)
    G(box("kotak_tutup", (0.22, 0.16, 0.015), (0, -0.08, 0.0075), timbal, parent=tutup, bevel=0.004), 0.001)
    bidang("label_u", 0.08, 0.06, (0, -0.081, 0.04), mat_gambar("label_u.png", tekstur("label_u.png"), rough=0.9), parent=kb)
    batu = mat("uranium_batu", "#3a3a30", rough=0.95, metal=0.1)
    for k in range(4):
        o = sphere(f"uranium{k}", rr.uniform(0.025, 0.04), (rr.uniform(-0.06, 0.06), rr.uniform(-0.04, 0.04), 0.09), batu, parent=kb, seg=10)
        PK._lumpy(o, kuat=0.012, skala=0.03, seed=k)
    # koran (7d)
    kor = Z.kertas_gambar("koran", 0.42, 0.57, (DX + 0.1, DY - 0.05, MH + 0.006), "koran_eropa.png", rot=(-math.pi / 2, 0, -0.12))
    tampak_shot(kor, ["7a", "7b", "7c", "7d"])
    # mesin ketik (7e)
    MK = mesin_ketik("mesin_ketik", (DX + 0.45, DY - 0.05, MH), rz=0.0)
    a5, b5, _ = RANGE["7e"]
    surat_k = Z.kertas_gambar("surat_mk", 0.216, 0.28, (0, 0, 0), "surat_einstein.png", rot=(-0.25, 0, 0))
    surat_k.parent = MK["root"]
    kunci(surat_k, "location", [(1, (0, 0.17, 0.3)), (a5 + int((b5 - a5) * 0.55), (0, 0.17, 0.3)), (b5 - 5, (0, 0.17, 0.48))])
    tampak_shot(surat_k, ["7e"])
    for k, t in enumerate(MK["tuts"][::3]):
        f = a5 + 4 + k * 3
        z0 = t.location.z
        kunci(t, "location", [(f - 1, tuple(t.location)), (f, (t.location.x, t.location.y, z0 - 0.008)), (f + 2, (t.location.x, t.location.y, z0))])
    # surat di meja (7f, 7g) + pena
    surat = Z.kertas_gambar("surat_meja", 0.216, 0.28, (DX, DY + 0.12, MH + 0.009), "surat_einstein.png", rot=(-math.pi / 2, 0, 0.05))
    tampak_shot(surat, ["7f", "7g"])
    # mantel di gantungan (LD 7a)
    rod("gantungan", (-1.8, -2.8, 0), (-1.8, -2.8, 1.85), 0.025, mat("kayu_gantungan", "#4a3020"))
    G(cyl("mantel", 0.22, 1.05, (-1.8, -2.8, 1.25), mat_textured("wol_mantel", "#3a3a40", "#2a2a2e", "cloth", 12), r2=0.12, seg=14), 0.003)
    G(cyl("topi_gantung", 0.17, 0.12, (-1.8, -2.8, 1.92), mat("topi_fedora", "#2a2420"), seg=16), 0.002)
    # tokoh: dua ilmuwan di papan (7b), Einstein di meja (7f)
    a2, b2, _ = RANGE["7b"]
    S1 = T("Ilmuwan1", (-2.75, 0.35, 0), -math.pi / 2 + 0.15, kulit="#e8c0a0", baju="#5a5a62", celana="#3a3a40", rambut="#3a2a1e")
    S2 = T("Ilmuwan2", (-2.3, -0.75, 0), -math.pi / 2 - 0.35, kulit="#e0b898", baju="#7a6a52", celana="#4a4038", rambut="#1a1410", gaya_rambut="side")
    pose(S1, a2, dur=1, overshoot=0, tahan=False, shR=(-2.1, 0.2, 0), elR=0.5)
    pose(S1, a2 + 25, dur=20, shR=(-1.9, -0.1, 0), elR=0.6)
    pose(S2, a2, dur=1, overshoot=0, tahan=False, shL=(-0.4, 0, 0), elL=1.6, shR=(-0.4, 0, 0), elR=1.6, spine=(0.08, 0, 0))
    tampak_shot(S1["root"], ["7a", "7b"]); tampak_shot(S2["root"], ["7a", "7b"])
    a6, b6, _ = RANGE["7f"]
    E = einstein("Einstein", (DX, DY + 0.62, 0.3), 0.0)
    pose(E, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3, spine=(0.3, 0, 0),
         shR=(-1.0, 0.1, 0), elR=1.0, shL=(-0.9, -0.2, 0), elL=1.3)
    tampak_shot(E["root"], ["7f"])
    pn = empty("pena_e", (0, 0, 0))
    G(cyl("pena_e_b", 0.007, 0.14, (0, 0, 0.05), mat("pena_hitam", "#141414", metal=0.3, rough=0.2), parent=pn, seg=10), 0.001)
    scn.frame_set(a6); bpy.context.view_layer.update(); pegang(E, "R", pn)
    # 7d: tangan meraih & meremas koran
    a4, b4, _ = RANGE["7d"]
    TG = tangan("tangan_koran", (DX + 0.9, DY - 0.9, 1.1), (DX + 0.25, DY - 0.2, MH + 0.03), warna_jas="#5a5a62", tunjuk=False)
    kunci(TG, "location", [(a4, (DX + 0.5, DY - 0.5, MH + 0.12)), (a4 + int((b4 - a4) * 0.5), (DX + 0.27, DY - 0.22, MH + 0.03)), (b4, (DX + 0.22, DY - 0.18, MH + 0.02))])
    kunci(kor, "scale", [(a4 + int((b4 - a4) * 0.5), (1, 1, 1)), (b4, (0.9, 0.82, 1))])
    tampak_shot(TG, ["7d"])
    # cahaya isi
    isi = lampu("isi_lab", "AREA", 300, "#ffd8a8", (0.5, -2.2, 2.9), ukuran=2.5); arahkan(isi, (0, 0.8, 0.8))
    lampu("bulan_jendela", "AREA", 80, "#8aa0d0", (0.6, D / 2 - 0.4, 2.2), ukuran=1.4).rotation_euler = (-math.pi / 2 - 0.3, 0, 0)
    # kamera
    cam("7a", (1.1, -3.4, 1.65), (-0.8, 1.2, 1.2), 24, keys_loc=[(1.0, (0.9, -2.6, 1.6))], goyang=0.002)
    cam("7b", (-3.05, -2.2, 1.65), (-2.4, 0.1, 1.45), 30, keys_loc=[(1.0, (-3.0, -1.9, 1.65))], goyang=0.002)
    fk = empty("fokus_kotak", (DX - 0.15, DY + 0.25, MH + 0.08))
    cam("7c", (DX - 0.15, DY - 0.15, MH + 0.42), (DX - 0.15, DY + 0.22, MH + 0.06), 60, keys_loc=[(1.0, (DX - 0.15, DY - 0.05, MH + 0.36))], dof=(fk, 4.0), goyang=0.002)
    cam("7d", (DX + 0.12, DY - 0.32, MH + 0.75), (DX + 0.1, DY - 0.05, MH), 50, goyang=0.002)
    fm = empty("fokus_mk", (DX + 0.45, DY - 0.15, MH + 0.12))
    cam("7e", (DX + 0.2, DY - 0.55, MH + 0.18), (DX + 0.45, DY - 0.12, MH + 0.12), 60, keys_loc=[(1.0, (DX + 0.32, DY - 0.55, MH + 0.18))], dof=(fm, 2.8), goyang=0.002)
    cam("7f", (DX + 0.15, DY - 2.1, 1.4), (DX, DY + 0.4, 1.0), 40, keys_loc=[(1.0, (DX + 0.12, DY - 1.8, 1.38))], goyang=0.002)
    bpy.context.view_layer.update(); sp_ = surat.matrix_world.translation.copy()
    cam("7g", (sp_.x - 0.03, sp_.y - 0.26, MH + 0.3), (sp_.x - 0.01, sp_.y + 0.01, MH), 50, keys_loc=[(1.0, (sp_.x + 0.03, sp_.y - 0.26, MH + 0.3))], goyang=0.002)
