"""Set N — ruang pengawas abu (VAAC) Darwin, Australia, malam 2026 (7c). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

7c  "Pusat pengawas abu di Darwin, Australia, menghitung ke mana abunya terbang": ruang kontrol gelap, dinding layar besar
    menampilkan citra satelit — gumpalan abu cokelat di atas Selat Sunda dengan panah arah & batas merah; petugas di meja
    menggambar batas abu di layar sentuh. Tanpa logo lembaga.
Ruang di titik asal; dinding layar di y −4 menghadap +Y.
"""
import math, random
import bpy
from umum import *
import umum as U
import pesawat as PS

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.85, vinyet=0.45, hangat=-0.04, hidup=0.3)


def bangun():
    rr = random.Random(131)
    a, b, _ = RANGE["7c"]
    Langit("#0a1020", "#080c18", "#04060c", 0.3)
    box("lantai", (12, 12, 0.1), (0, 0, -0.05), mat("karpet_ruang", "#1e2430", rough=0.9), bevel=0)
    box("plafon", (12, 12, 0.1), (0, 0, 3.4), mat("plafon_ruang", "#1a1e26", rough=0.8), bevel=0)
    dind = mat("dinding_gelap", "#22283a", rough=0.7)
    for nm, sz, loc in (("bl", (12, 0.2, 3.4), (0, 6, 1.7)), ("ki", (0.2, 12, 3.4), (-6, 0, 1.7)), ("ka", (0.2, 12, 3.4), (6, 0, 1.7)),
                        ("dp", (12, 0.2, 3.4), (0, -4.2, 1.7))):
        box("dinding_" + nm, sz, loc, dind, bevel=0)
    # dinding layar: satu layar besar satelit + 2 layar samping (peta abu & radar kosong)
    G(box("bingkai_besar", (4.4, 0.1, 2.5), (0, -4.05, 1.85), mat("bingkai_lyr", "#0c0e12", rough=0.4), bevel=0.02), 0.004)
    bidang("layar_satelit", 4.2, 2.36, (0, -3.99, 1.85), mat_gambar("satelit_m", tekstur("satelit_abu.png"), emit=1.8, rough=0.3), rot=(0, 0, math.pi))
    for sx, g in ((-1, "peta_abu.png"), (1, "vona.png")):
        G(box(f"bingkai_s{sx}", (1.9, 0.1, 1.1), (sx * 3.4, -4.05, 2.1), mat("bingkai_lyr", "#0c0e12", rough=0.4), bevel=0.02), 0.004)
        bidang(f"layar_s{sx}", 1.8, 1.0, (sx * 3.4, -3.99, 2.1), mat_gambar(f"lyr_{g}", tekstur(g), emit=1.2, rough=0.3), rot=(0, 0, math.pi))
    # panah arah abu yang bergerak di layar besar (bidang emisi kuning melintas ke kiri/barat)
    panah = empty("panah_abu", (-0.2, -3.97, 2.1))
    box("panah_b", (0.6, 0.01, 0.06), (0, 0, 0), mat("panah_kuning", "#000000", emit="#ffd166", strength=4), parent=panah, bevel=0)
    for s_ in (-1, 1):
        box(f"panah_k{s_}", (0.2, 0.01, 0.05), (0.33, 0, s_ * 0.06), mat("panah_kuning", "#000000", emit="#ffd166", strength=4),
            rot=(0, -s_ * 0.7, 0), parent=panah, bevel=0)
    kunci(panah, "location", [(a, (0.9, -3.97, 1.95)), (b, (1.5, -3.97, 2.05))])
    # meja kontrol melengkung + monitor + petugas
    kayu = mat("meja_kontrol", "#2a2e36", rough=0.5)
    G(box("meja", (4.4, 0.9, 0.06), (0, -1.6, 0.76), kayu, bevel=0.01), 0.004)
    G(box("meja_dpn", (4.4, 0.06, 0.74), (0, -2.02, 0.37), kayu, bevel=0.005), 0.003)
    for k, x in enumerate((-1.5, -0.5, 0.6, 1.6)):
        mon = empty(f"mon{k}", (x, -1.85, 0.79)); mon.rotation_euler = (0, 0, (x * -0.08))
        G(box(f"mon_b{k}", (0.6, 0.04, 0.38), (0, 0, 0.42), mat("mon_hitam", "#141416", rough=0.4), parent=mon, bevel=0.01), 0.002)
        G(box(f"mon_t{k}", (0.05, 0.04, 0.22), (0, 0.02, 0.11), mat("mon_hitam", "#141416", rough=0.4), parent=mon, bevel=0.005), 0.002)
        g = ("satelit_abu.png", "radar_kosong.png", "peta_abu.png", "seismograf.png")[k]
        bidang(f"mon_l{k}", 0.56, 0.34, (0, 0.022, 0.42), mat_gambar(f"monl_{g}", tekstur(g), emit=1.3, rough=0.3), rot=(0, 0, math.pi), parent=mon)
    # layar sentuh datar di meja: petugas menggambar batas abu (garis merah tumbuh)
    tab = empty("tablet", (0.05, -1.45, 0.8))
    G(box("tablet_b", (0.5, 0.34, 0.02), (0, 0, 0), mat("mon_hitam", "#141416", rough=0.4), parent=tab, bevel=0.01), 0.002)
    bidang("tablet_l", 0.46, 0.3, (0, 0, 0.011), mat_gambar("tab_satelit", tekstur("satelit_abu.png"), emit=1.0, rough=0.3), rot=(math.pi / 2, 0, 0), parent=tab)
    merah = mat("garis_batas", "#000000", emit="#ff4d4d", strength=4)
    pts = [(-0.12, -0.04), (-0.02, -0.09), (0.08, -0.06), (0.12, 0.03), (0.05, 0.1), (-0.08, 0.08), (-0.13, 0.01)]
    for k in range(len(pts) - 1):
        o = rod(f"batas{k}", (pts[k][0], pts[k][1], 0.014), (pts[k + 1][0], pts[k + 1][1], 0.014), 0.004, merah, parent=tab)
        f = a + 20 + k * 12; tampak(o, 1, False); tampak(o, f, True)
    pt = T("PetugasDarwin", (0.05, -0.9, 0), 0.0, kulit="#e0b896", baju="#3a5a7a", celana="#2a2e3a", gaya_rambut="side", rambut="#a87a4a")
    PS.duduk(pt, 1)
    pena = rod("pena", (0, 0, 0), (0, 0, 0.13), 0.006, mat("pena_m", "#e8e8e8", rough=0.4))
    scn.frame_set(a); bpy.context.view_layer.update()
    seketika(pt, a, shR=(-0.9, 0.0, 0.2), elR=1.0)
    pegang(pt, "R", pena, dz=0.0)
    for k in range(6):
        pose(pt, a + 20 + k * 12, shR=(-0.95 + 0.06 * math.sin(k), 0.05 * math.cos(k * 1.3), 0.2), elR=1.0 + 0.08 * math.cos(k), dur=10)
    lihat(pt, a + 4, pitch=0.15, dur=10); lihat(pt, a + 70, pitch=0.35, dur=10); ekspresi(pt, a + 10, "fokus")
    # rekan di meja sebelah dengan headset
    rk = T("RekanDarwin", (-1.5, -0.9, 0), 0.15, kulit="#8d5b3c", baju="#2a3a4a", celana="#2a2e3a", gaya_rambut="short")
    PS.duduk(rk, 1); lihat(rk, a + 30, yaw=-0.3, pitch=0.3, dur=12)
    for P_ in (pt, rk):
        torus(P_["name"] + "_hs", 0.33, 0.016, (0, 0, 0.05), mat("headset", "#1a1a1c", rough=0.5), rot=(0, math.pi / 2, 0), parent=P_["head"], seg=24)
    for k, x in enumerate((-1.4, 1.4)):
        G(box(f"kursi{k}", (0.5, 0.5, 0.08), (x if k else 0.05, -0.75, 0.46), mat("kursi_kantor", "#1a1c22", rough=0.6), bevel=0.03), 0.004)
    # cahaya: pantul layar biru-cokelat + lampu meja kecil
    L_ = lampu("pantul_layar", "AREA", 300, "#9ab8e8", (0, -3.7, 1.8), ukuran=4.0); arahkan(L_, (0, 0, 1.2))
    L_ = lampu("pantul_coklat", "AREA", 80, "#d8a070", (-0.6, -3.7, 1.6), ukuran=1.5); arahkan(L_, (0, -1, 1.2))
    L_ = lampu("meja_kecil", "SPOT", 30, "#ffd9a0", (0.4, -1.2, 1.6), ukuran=0.05); arahkan(L_, (0.05, -1.45, 0.8))
    cam("7c", (0.9, 0.6, 1.75), (0.5, -3.9, 1.6), 30, keys_loc=[(1.0, (0.6, 0.2, 1.7))], keys_tgt=[(1.0, (0.7, -3.9, 1.7))],
        dof=(pt["head"], 2.0), goyang=0.0015)
