"""Benda 1930-an & properti baru Short 007 (generik, tanpa merek GPO/BT; storyboard.md "Aturan khusus").
Semua dari primitif kit.py; garis tepi lewat umum.G. Depan benda = −Y lokal kecuali disebut lain.

rumah_georgia · pagar_besi · lampu_gas · tiang_alarm · mobil_pemadam · telepon_tiang · telepon_piringan · papan_colokan ·
kepala_set · topi_fedora · helm_pemadam · meja_khusus · rak_pemilih · bangku_parlemen · kios_telepon · bus_tingkat ·
tiang_kabel · kabel_kendur · meja_kantor · monitor · kursi_kantor · lampu_kecil (emisi yang bisa di-key)
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as P

M = P.M


def lampu_kecil(nama, loc, warna="#fff4d0", kuat=0.0, r=0.012, parent=None, seg=10):
    """Bola lampu kecil dengan bahan sendiri: kembalikan (obj, input Emission Strength) agar bisa dinyalakan per frame."""
    m = mat(nama + "_m", warna, rough=0.3, emit=warna, strength=kuat)
    ob = sphere(nama, r, loc, m, seg=seg, parent=parent)
    return ob, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]


# ---------------------------------------------------------------- jalan London
def rumah_georgia(nama, loc, rotz=0.0, w=6.0, d=9.0, lantai=4, bata="#8a4a32", pintu="#1e3a2a", seed=1, nyala=(), tex_nomor=None,
                  asap_jendela=None):
    """Rumah bata Georgia bertingkat: jendela geser bingkai putih, pintu dengan kaca kipas, anak tangga, lis atap.
    nyala = daftar (lantai, kolom) jendela berlampu kuning; kembalikan dict root + titik jendela (dunia)."""
    r = random.Random(seed)
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    hl = 3.1
    h = lantai * hl + 0.6
    bm = mat_textured("bata_" + bata, bata, "#6a3424", "cloth", 22, rough=0.9)
    G(box(nama + "_badan", (w, d, h), (0, d / 2, h / 2), bm, parent=root, bevel=0.02), 0.016)
    putih = M("cat_putih", "#ece6d8", rough=0.5)
    G(box(nama + "_lis", (w + 0.25, 0.35, 0.35), (0, -0.1, h - 0.2), putih, parent=root, bevel=0.02), 0.012)
    G(box(nama + "_dasar", (w + 0.05, 0.2, 1.0), (0, -0.05, 0.5), M("batu_dasar", "#c9c0ae", rough=0.8), parent=root, bevel=0.01), 0.012)
    kaca_gelap = M("kaca_jendela_gelap", "#25303a", rough=0.15)
    kaca_nyala = M("kaca_jendela_nyala", "#ffd48a", rough=0.3, emit="#ffc46a", strength=2.2)
    jendela = {}
    kol = 3
    for lt in range(lantai):
        z = 0.6 + lt * hl + 1.55 + (0.2 if lt == 0 else 0)
        tinggi = 2.0 if lt < lantai - 1 else 1.4
        for k in range(kol):
            x = -w / 2 + w * (k + 0.5) / kol
            if lt == 0 and k == 0: continue                                        # pintu
            kc = kaca_nyala if (lt, k) in nyala else kaca_gelap
            box(f"{nama}_kaca{lt}{k}", (1.0, 0.05, tinggi), (x, -0.02, z), kc, parent=root, bevel=0)
            G(box(f"{nama}_bkt{lt}{k}", (1.12, 0.07, 0.07), (x, -0.04, z + tinggi / 2), putih, parent=root, bevel=0.005), 0.005)
            G(box(f"{nama}_bkb{lt}{k}", (1.2, 0.14, 0.09), (x, -0.07, z - tinggi / 2), putih, parent=root, bevel=0.005), 0.005)
            for sx in (-1, 1): G(box(f"{nama}_bks{lt}{k}", (0.06, 0.07, tinggi), (x + sx * 0.53, -0.04, z), putih, parent=root, bevel=0.003), 0.004)
            box(f"{nama}_bkm{lt}{k}", (1.0, 0.07, 0.04), (x, -0.045, z), putih, parent=root, bevel=0)
            for gx in (-0.17, 0.17): box(f"{nama}_bkv{lt}{k}", (0.025, 0.06, tinggi), (x + gx, -0.045, z), putih, parent=root, bevel=0)
            jendela[(lt, k)] = (x, z)
    # pintu + kaca kipas + tangga
    xp = -w / 2 + w / (2 * kol)
    G(box(nama + "_pintu", (1.1, 0.12, 2.3), (xp, -0.03, 1.75), M("pintu_" + pintu, pintu, rough=0.4), parent=root, bevel=0.01), 0.008)
    G(cyl(nama + "_kipas", 0.55, 0.08, (xp, -0.04, 2.95), M("kaca_kipas", "#e8d8a8", rough=0.3, emit="#ffd48a", strength=0.4), rot=(math.pi / 2, 0, 0),
          parent=root, seg=24), 0.006)
    for k in range(3):
        G(box(nama + "_tangga", (1.6, 0.4, 0.2), (xp, -0.35 - k * 0.38, 0.5 - k * 0.2 - 0.1), M("batu_tangga", "#bdb5a5", rough=0.85), parent=root, bevel=0.01), 0.008)
    cyl(nama + "_gagang", 0.04, 0.05, (xp + 0.35, -0.12, 1.65), M("kuningan", "#c8a03a", metal=0.9, rough=0.3), rot=(math.pi / 2, 0, 0), parent=root)
    if tex_nomor:
        bidang(nama + "_nomor", 0.3, 0.3, (xp, -0.1, 3.6), mat_gambar("tex_" + tex_nomor, tekstur(tex_nomor), emit=0.3), parent=root)
    # cerobong di atap
    for k in range(2):
        G(box(nama + "_cerobong", (0.9, 0.6, 1.4), (-w / 2 + 0.8 + k * (w - 1.6), d * 0.4, h + 0.7), bm, parent=root, bevel=0.02), 0.012)
        for j in range(3): G(cyl(nama + "_pot", 0.12, 0.35, (-w / 2 + 0.55 + k * (w - 1.6) + j * 0.25, d * 0.4, h + 1.55), M("pot_cerobong", "#b0603a"), parent=root, seg=10), 0.006)
    G(box(nama + "_atap", (w, d * 0.8, 0.2), (0, d * 0.45, h + 0.1), M("atap_abu", "#4a4a50", rough=0.7), parent=root, bevel=0.01), 0.01)
    return {"root": root, "jendela": jendela, "w": w, "h": h}


def pagar_besi(nama, p0, p1, tinggi=1.0, jarak=0.16, parent=None):
    p0, p1 = Vector(p0), Vector(p1); n = int((p1 - p0).length / jarak)
    hit = M("besi_hitam", "#151515", rough=0.4, metal=0.6)
    root = empty(nama, (0, 0, 0), parent)
    for i in range(n + 1):
        p = p0.lerp(p1, i / max(n, 1))
        cyl(f"{nama}_jeruji", 0.013, tinggi, (p.x, p.y, p.z + tinggi / 2), hit, parent=root, seg=6, bevel=0)
        sphere(f"{nama}_ujung", 0.025, (p.x, p.y, p.z + tinggi + 0.02), hit, scale=(1, 1, 1.8), seg=6, parent=root)
    for z in (0.12, tinggi - 0.08):
        G(rod(f"{nama}_rel", (p0.x, p0.y, p0.z + z), (p1.x, p1.y, p1.z + z), 0.018, hit, parent=root, seg=6), 0.004)
    return root


def lampu_gas(nama, loc, nyala=True, kuat=60, parent=None):
    root = empty(nama, loc, parent)
    hit = M("besi_hitam", "#151515", rough=0.4, metal=0.6)
    G(cyl(nama + "_tiang", 0.07, 3.2, (0, 0, 1.6), hit, r2=0.05, parent=root, seg=12), 0.008)
    G(cyl(nama + "_alas", 0.16, 0.4, (0, 0, 0.2), hit, r2=0.1, parent=root, seg=12), 0.008)
    G(box(nama + "_palang", (0.7, 0.05, 0.05), (0, 0, 2.85), hit, parent=root, bevel=0.005), 0.004)
    kaca = M("kaca_lampu_gas", "#ffe0a0", rough=0.2, emit="#ffcf7a", strength=6.0 if nyala else 0.2)
    G(cyl(nama + "_kaca", 0.2, 0.45, (0, 0, 3.45), kaca, r2=0.12, parent=root, seg=6), 0.006)
    G(cyl(nama + "_tudung", 0.25, 0.15, (0, 0, 3.74), hit, r2=0.05, parent=root, seg=6), 0.006)
    if nyala: lampu(nama + "_cahaya", "POINT", kuat, "#ffc878", (0, 0, 3.4), ukuran=0.15, parent=root)
    return root


def tiang_alarm(nama, loc, rotz=0.0):
    """Tiang alarm kebakaran jalanan: tiang merah berleher, kepala kotak dengan kaca kecil + tuas."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    mr = M("merah_alarm", "#b8221a", rough=0.35)
    G(cyl(nama + "_alas", 0.18, 0.25, (0, 0, 0.12), mr, r2=0.13, parent=root, seg=16), 0.008)
    G(cyl(nama + "_tiang", 0.08, 1.15, (0, 0, 0.8), mr, r2=0.07, parent=root, seg=16), 0.008)
    G(box(nama + "_kepala", (0.32, 0.26, 0.4), (0, 0, 1.55), mr, parent=root, bevel=0.04), 0.008)
    G(sphere(nama + "_kubah", 0.16, (0, 0, 1.78), mr, scale=(1, 0.8, 0.6), parent=root), 0.006)
    box(nama + "_kaca", (0.18, 0.02, 0.16), (0, -0.135, 1.6), M("kaca_alarm", "#e8f0f2", rough=0.05), parent=root, bevel=0)
    tuas = empty(nama + "_tuas_poros", (0.0, -0.15, 1.46), root)
    G(box(nama + "_tuas", (0.05, 0.04, 0.16), (0, 0, -0.06), M("kuningan", "#c8a03a", metal=0.9, rough=0.3), parent=tuas, bevel=0.01), 0.004)
    bidang(nama + "_tulisan", 0.22, 0.06, (0, -0.136, 1.42), M("tulisan_alarm_putih", "#efe6d0"), parent=root)
    return {"root": root, "tuas": tuas, "kaca": bpy.data.objects[nama + "_kaca"]}


def roda(nama, loc, r=0.42, w=0.22, parent=None):
    o = cyl(nama, r, w, loc, M("ban_hitam", "#161616", rough=0.8), rot=(0, math.pi / 2, 0), parent=parent, seg=20)
    G(o, 0.008)
    cyl(nama + "_velg", r * 0.55, w + 0.02, loc, M("velg_merah", "#9a1a14", rough=0.4), rot=(0, math.pi / 2, 0), parent=parent, seg=16)
    return o


def mobil_pemadam(nama, loc, rotz=0.0):
    """Mobil pemadam 1930-an: kap panjang, kabin terbuka, bak dengan tangga kayu & gulungan selang, lonceng kuningan di depan.
    Depan = +Y lokal (maju ke +Y). Kembalikan dict root + lonceng + roda."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    mr = M("merah_pemadam", "#c0231b", rough=0.3, spec=0.6); hit = M("besi_hitam", "#151515", rough=0.4, metal=0.6)
    kn = M("kuningan", "#c8a03a", metal=0.9, rough=0.3); ky = mat_textured("kayu_tangga", "#b08a5a", "#8a6a42", "wood", 4, rough=0.6)
    G(box(nama + "_sasis", (1.9, 6.4, 0.35), (0, 0, 0.75), mr, parent=root, bevel=0.04), 0.012)
    G(box(nama + "_kap", (1.4, 1.8, 0.85), (0, 2.3, 1.35), mr, parent=root, bevel=0.12), 0.012)
    G(box(nama + "_radiator", (1.2, 0.12, 1.0), (0, 3.25, 1.3), kn, parent=root, bevel=0.03), 0.008)
    for sx in (-1, 1):
        G(cyl(nama + "_lampu", 0.17, 0.2, (sx * 0.75, 3.35, 1.55), kn, rot=(math.pi / 2, 0, 0), parent=root, seg=16), 0.006)
        sphere(nama + "_lampu_kaca", 0.13, (sx * 0.75, 3.46, 1.55), M("kaca_lampu_mobil", "#fff4d0", emit="#fff0c0", strength=3.0), scale=(1, 0.4, 1), parent=root)
        G(box(nama + "_spakbor", (0.45, 1.3, 0.12), (sx * 0.95, 2.4, 1.0), hit, rot=(0.25, 0, 0), parent=root, bevel=0.04), 0.008)
    G(box(nama + "_kursi", (1.7, 0.7, 0.5), (0, 1.0, 1.2), M("jok_kulit", "#3a2418", rough=0.5), parent=root, bevel=0.06), 0.008)
    G(box(nama + "_kaca_depan", (1.5, 0.05, 0.6), (0, 1.45, 1.95), M("kaca_depan", "#c8d8e0", rough=0.05), rot=(-0.15, 0, 0), parent=root, bevel=0.01), 0.004)
    G(cyl(nama + "_setir", 0.22, 0.04, (0.4, 1.35, 1.55), hit, rot=(1.1, 0, 0), parent=root, seg=16), 0.004)
    G(box(nama + "_bak", (1.9, 3.4, 0.5), (0, -1.5, 1.15), mr, parent=root, bevel=0.03), 0.012)
    G(cyl(nama + "_selang", 0.45, 0.9, (0, -0.6, 1.75), M("selang_kanvas", "#c9b48a", rough=0.9), rot=(0, math.pi / 2, 0), parent=root, seg=20), 0.008)
    for sx in (-0.45, 0.45): G(box(nama + "_tangga_rel", (0.08, 5.6, 0.08), (sx, -0.6, 2.35), ky, parent=root, bevel=0.01), 0.006)
    for k in range(14): box(nama + "_tangga_anak", (0.9, 0.05, 0.05), (0, -3.2 + k * 0.4, 2.35), ky, parent=root, bevel=0.005)
    lon = empty(nama + "_lonceng", (0.6, 1.9, 1.95), root)
    G(cyl(nama + "_lonceng_badan", 0.14, 0.2, (0, 0, 0), kn, r2=0.06, parent=lon, seg=16), 0.005)
    rr = []
    for (x, y) in ((-0.95, 2.4), (0.95, 2.4), (-0.95, -2.0), (0.95, -2.0)):
        rr.append(roda(nama + "_roda", (x, y, 0.45), parent=root))
    return {"root": root, "lonceng": lon, "roda": rr}


# ---------------------------------------------------------------- telepon
def telepon_tiang(nama, loc, parent=None, rotz=0.0):
    """Telepon tiang (candlestick): alas bulat, batang, corong bicara di atas; gagang dengar tergantung di pengait (obj terpisah,
    bisa diangkat). Kembalikan dict root + gagang + kabel_titik."""
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    hit = M("bakelit_hitam", "#141414", rough=0.25, spec=0.6); kn = M("kuningan", "#c8a03a", metal=0.9, rough=0.3)
    G(cyl(nama + "_alas", 0.075, 0.035, (0, 0, 0.018), hit, r2=0.06, parent=root, seg=24), 0.003)
    G(cyl(nama + "_batang", 0.016, 0.26, (0, 0, 0.16), hit, parent=root, seg=12), 0.003)
    G(cyl(nama + "_corong", 0.035, 0.06, (0, -0.03, 0.31), hit, r2=0.022, rot=(-1.2, 0, 0), parent=root, seg=16), 0.003)
    G(rod(nama + "_pengait", (0.016, 0, 0.24), (0.06, 0, 0.25), 0.006, kn, parent=root), 0.002)
    gg = empty(nama + "_gagang", (0.07, 0, 0.2), root)
    G(cyl(nama + "_gagang_badan", 0.02, 0.12, (0, 0, 0), hit, parent=gg, seg=12), 0.003)
    G(cyl(nama + "_gagang_mangkuk", 0.032, 0.03, (0, 0, -0.07), hit, r2=0.02, parent=gg, seg=16), 0.003)
    return {"root": root, "gagang": gg}


def telepon_piringan(nama, loc, parent=None, rotz=0.0, s=1.0):
    """Telepon meja bakelit hitam 1930-an dengan piringan putar (tekstur piringan.png di bawah cincin berlubang).
    Piringan = empty 'putar' (rotasi Y lokal di bidang muka miring). Kembalikan dict root, putar, muka (pusat dunia), lubang(angka)."""
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz); root.scale = (s, s, s)
    hit = M("bakelit_piringan", "#121212", rough=0.4, spec=0.35)
    G(box(nama + "_badan", (0.22, 0.24, 0.1), (0, 0, 0.05), hit, parent=root, bevel=0.03), 0.004)
    G(box(nama + "_atas", (0.18, 0.16, 0.06), (0, 0.02, 0.12), hit, parent=root, bevel=0.025), 0.004)
    for sx in (-1, 1): G(box(nama + "_cagak", (0.03, 0.04, 0.05), (sx * 0.07, 0.02, 0.17), hit, parent=root, bevel=0.01), 0.003)
    gg = empty(nama + "_gagang", (0, 0.02, 0.2), root)
    G(cyl(nama + "_gagang_badan", 0.022, 0.2, (0, 0, 0), hit, rot=(0, math.pi / 2, 0), parent=gg, seg=12), 0.003)
    for sx in (-1, 1): G(cyl(nama + "_gagang_ujung", 0.04, 0.05, (sx * 0.11, 0, -0.015), hit, parent=gg, seg=16), 0.003)
    # muka depan miring 35° (normal ke depan-atas); piringan di depan badan, tidak terbenam
    G(box(nama + "_dahi", (0.2, 0.05, 0.13), (0, -0.115, 0.07), hit, rot=(math.radians(-35), 0, 0), parent=root, bevel=0.015), 0.003)
    muka = empty(nama + "_muka", (0, -0.15, 0.08), root); muka.rotation_euler = (math.radians(-35), 0, 0)
    bidang(nama + "_piringan_tex", 0.13, 0.13, (0, -0.001, 0), mat_gambar("tex_piringan", tekstur("piringan.png"), alpha=True), parent=muka)
    putar = empty(nama + "_putar", (0, -0.006, 0), muka)
    logam = mat("cincin_piringan", "#d8d4cc", rough=0.2, metal=0.8)
    lubang = {}
    for i, k in enumerate("1234567890"):
        a = math.radians(60 + i * 30); lubang[k] = (0.047 * math.cos(a), 0.047 * math.sin(a))
    # roda jari: bingkai luar + cincin tiap lubang (angka di pelat bawah tetap terlihat lewat lubang, seperti piringan asli)
    G(torus(nama + "_bingkai", 0.064, 0.0035, (0, 0, 0), logam, rot=(math.pi / 2, 0, 0), parent=putar), 0.0015)
    G(torus(nama + "_bingkai_dalam", 0.03, 0.003, (0, 0, 0), logam, rot=(math.pi / 2, 0, 0), parent=putar), 0.0015)
    for k, (x, z) in lubang.items():
        G(torus(nama + f"_lubang{k}", 0.0115, 0.0024, (x, 0, z), logam, rot=(math.pi / 2, 0, 0), parent=putar), 0.001)
    for k in range(10):                                            # jari-jari tipis penghubung antar-lubang
        a = math.radians(45 + k * 30)
        if 330 < (45 + k * 30) % 360 or (45 + k * 30) % 360 < 45: continue
        rod(nama + "_jari", (0.034 * math.cos(a), 0, 0.034 * math.sin(a)), (0.061 * math.cos(a), 0, 0.061 * math.sin(a)), 0.0022, logam, parent=putar, seg=6)
    G(box(nama + "_penahan", (0.02, 0.012, 0.012), (0.066, -0.01, 0.0),
          M("logam_penahan", "#c0c0c0", metal=0.9, rough=0.3), parent=muka, bevel=0.002), 0.002)
    return {"root": root, "putar": putar, "muka": muka, "lubang": lubang, "gagang": gg}


def sudut_putar(angka):
    return math.radians(60 + "1234567890".index(angka) * 30)


def titik_lubang(Tp, angka, theta=0.0, dy=-0.012):
    """Posisi dunia lubang `angka` setelah piringan diputar theta (rad) — untuk menuntun ujung jari."""
    x, z = Tp["lubang"][angka]
    xr = x * math.cos(theta) + z * math.sin(theta); zr = -x * math.sin(theta) + z * math.cos(theta)
    return Tp["muka"].matrix_world @ Vector((xr, dy, zr))


def putar_piringan(Tp, f, angka, dur_putar=8, dur_balik=10):
    """Animasikan piringan: diputar searah jarum jam dari lubang `angka` sampai penahan, lalu kembali. Kembalikan frame selesai."""
    i = "1234567890".index(angka)
    sudut = math.radians(60 + i * 30)             # jarak lubang ke penahan (0°)
    pt = Tp["putar"]
    pt.rotation_euler = (0, 0, 0); pt.keyframe_insert("rotation_euler", index=1, frame=f)
    pt.rotation_euler = (0, sudut, 0); pt.keyframe_insert("rotation_euler", index=1, frame=f + dur_putar)
    pt.rotation_euler = (0, 0, 0); pt.keyframe_insert("rotation_euler", index=1, frame=f + dur_putar + dur_balik)
    return f + dur_putar + dur_balik


def papan_colokan(nama, loc, rotz=0.0, w=1.6, h=1.5, kol=16, baris=7, seed=1, parent=None):
    """Papan colokan sentral manual: panel kayu tegak berisi lampu-lampu panggilan kecil (bahan bersama 'lampu_panggil'), lubang colokan,
    meja depan dengan deretan colokan + kabel melengkung. Kembalikan dict root, lampu (list (obj, input)), titik_meja."""
    r = random.Random(seed)
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    ky = mat_textured("kayu_papan", "#6a4428", "#55361f", "wood", 3, rough=0.5)
    G(box(nama + "_panel", (w, 0.2, h), (0, 0.1, 0.9 + h / 2), ky, parent=root, bevel=0.02), 0.008)
    G(box(nama + "_muka", (w - 0.12, 0.02, h - 0.2), (0, -0.01, 0.9 + h / 2 + 0.03), M("muka_papan", "#2a1e14", rough=0.6), parent=root, bevel=0), 0.004)
    G(box(nama + "_meja", (w, 0.5, 0.06), (0, -0.25, 0.85), ky, parent=root, bevel=0.01), 0.006)
    G(box(nama + "_kaki", (w, 0.45, 0.8), (0, -0.05, 0.42), ky, parent=root, bevel=0.01), 0.006)
    mati = mat("lampu_panggil_mati", "#4a4236", rough=0.4)
    lubang = M("lubang_colok", "#0a0a0a", rough=0.8)
    lampu_ = []
    for b in range(baris):
        for k in range(kol):
            x = -w / 2 + 0.12 + (w - 0.24) * k / (kol - 1); z = 0.98 + 0.12 + (h - 0.4) * b / (baris - 1)
            cyl(f"{nama}_lub", 0.011, 0.01, (x, -0.022, z - 0.035), lubang, rot=(math.pi / 2, 0, 0), parent=root, seg=8, bevel=0)
            ob = sphere(f"{nama}_lampu{b}_{k}", 0.012, (x, -0.022, z), mati, seg=8, parent=root)
            lampu_.append(ob)
    # colokan & kabel di meja
    for k in range(10):
        x = -w / 2 + 0.2 + (w - 0.4) * k / 9
        G(cyl(f"{nama}_colok", 0.012, 0.07, (x, -0.35, 0.91), M("colok_kuningan", "#b8923a", metal=0.8, rough=0.3), parent=root, seg=8), 0.002)
    kb = M("kabel_kain", "#3a2a1e", rough=0.8)
    for k in range(6):
        x0 = -w / 2 + 0.25 + r.uniform(0, w - 0.5); x1 = -w / 2 + 0.15 + r.uniform(0, w - 0.3); z1 = 1.0 + r.uniform(0, h - 0.4)
        p0 = Vector((x0, -0.35, 0.95)); p1 = Vector((x1, -0.03, z1)); mid = (p0 + p1) / 2 + Vector((0, -0.06, -0.25))
        pts = [p0, mid, p1]
        for a, b_ in zip(pts, pts[1:]): rod(f"{nama}_kabel", tuple(a), tuple(b_), 0.006, kb, parent=root, seg=5)
    bidang(nama + "_nomor", w - 0.15, 0.08, (0, -0.012, 0.9 + h - 0.06), mat_gambar("tex_papan_sentral", tekstur("papan_sentral.png")), parent=root)
    return {"root": root, "lampu": lampu_}


def nyalakan(obs, nama_bahan, warna, kuat, keys):
    """Ganti bahan beberapa lampu ke bahan emisi bersama `nama_bahan`; keys = [(frame, kuat)] (CONSTANT). Kembalikan input kekuatan."""
    m = bpy.data.materials.get(nama_bahan) or mat(nama_bahan, warna, rough=0.3, emit=warna, strength=kuat)
    for o in obs:
        o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    P.kunci_nilai(inp, keys, konstan=True)
    return inp


def kepala_set(Pk, nama=None):
    """Kepala-set operator 1930-an: bando logam + satu earpiece + corong bicara di dada (tergantung tali)."""
    nama = nama or Pk["name"] + "_ks"
    hd = Pk["head"]; hit = M("bakelit_hitam", "#141414", rough=0.25, spec=0.6); lg = M("logam_bando", "#5a5a5e", metal=0.7, rough=0.3)
    G(torus(nama + "_bando", 0.33, 0.012, (0, 0.0, 0.05), lg, rot=(0, math.pi / 2, 0), parent=hd), 0.003)
    G(cyl(nama + "_earpiece", 0.07, 0.05, (0.34, 0.0, 0.0), hit, rot=(0, math.pi / 2, 0), parent=hd, seg=16), 0.003)
    sp = Pk["spine"]
    G(cyl(nama + "_corong", 0.045, 0.06, (0, -0.2, 0.38), hit, r2=0.03, rot=(-1.3, 0, 0), parent=sp, seg=16), 0.003)
    G(rod(nama + "_tali", (0.1, -0.12, 0.62), (0.0, -0.2, 0.4), 0.006, hit, parent=sp), 0.002)


def topi_fedora(Pk, warna="#3a3530"):
    hd = Pk["head"]; m = M("fedora_" + warna, warna, rough=0.7)
    G(cyl(Pk["name"] + "_fedora_tepi", 0.46, 0.03, (0, 0, 0.3), m, parent=hd, seg=32), 0.006)
    G(cyl(Pk["name"] + "_fedora_puncak", 0.29, 0.22, (0, 0, 0.42), m, r2=0.25, parent=hd, seg=32), 0.006)
    cyl(Pk["name"] + "_fedora_pita", 0.295, 0.05, (0, 0, 0.34), M("pita_topi", "#151515"), parent=hd, seg=32)


def helm_pemadam(Pk):
    hd = Pk["head"]; m = M("helm_kuningan", "#c8a03a", metal=0.85, rough=0.3)
    G(sphere(Pk["name"] + "_helm", 0.37, (0, 0.02, 0.14), m, scale=(1, 1.08, 0.8), parent=hd, cut=lambda v: v.z < -0.05), 0.006)
    G(cyl(Pk["name"] + "_helm_tepi", 0.42, 0.03, (0, 0.06, 0.05), m, parent=hd, seg=32), 0.006)
    G(box(Pk["name"] + "_helm_jambul", (0.06, 0.5, 0.1), (0, 0.02, 0.44), m, parent=hd, bevel=0.03), 0.004)


def meja_khusus(nama, loc, rotz=0.0):
    """Meja operator darurat 1937: meja kayu kecil, papan dengan lampu merah besar + klakson logam di atasnya."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    ky = mat_textured("kayu_papan", "#6a4428", "#55361f", "wood", 3, rough=0.5)
    G(box(nama + "_meja", (1.0, 0.6, 0.06), (0, -0.2, 0.85), ky, parent=root, bevel=0.01), 0.006)
    G(box(nama + "_kaki", (1.0, 0.5, 0.8), (0, -0.05, 0.42), ky, parent=root, bevel=0.01), 0.006)
    G(box(nama + "_panel", (1.0, 0.18, 1.0), (0, 0.1, 1.4), ky, parent=root, bevel=0.02), 0.006)
    lmp, inp = lampu_kecil(nama + "_merah", (0, -0.02, 1.62), warna="#ff2a1a", kuat=0.0, r=0.09, parent=root, seg=20)
    G(lmp, 0.004)
    G(cyl(nama + "_cincin", 0.11, 0.04, (0, 0.0, 1.62), M("kuningan", "#c8a03a", metal=0.9, rough=0.3), rot=(math.pi / 2, 0, 0), parent=root, seg=20), 0.003)
    sorot = lampu(nama + "_sorot_merah", "POINT", 0, "#ff3a2a", (0, -0.25, 1.62), ukuran=0.1, parent=root)
    kl = empty(nama + "_klakson", (0, 0.05, 2.0), root)
    lg = M("logam_klakson", "#8a8a8e", metal=0.85, rough=0.25)
    G(cyl(nama + "_klakson_corong", 0.16, 0.3, (0, -0.12, 0), lg, r2=0.04, rot=(math.pi / 2, 0, 0), parent=kl, seg=24), 0.004)
    G(cyl(nama + "_klakson_badan", 0.07, 0.12, (0, 0.06, 0), lg, rot=(math.pi / 2, 0, 0), parent=kl, seg=16), 0.004)
    for sx in (-0.38, 0.38):
        G(cyl(nama + "_colok", 0.012, 0.07, (sx, -0.35, 0.91), M("colok_kuningan", "#b8923a", metal=0.8, rough=0.3), parent=root, seg=8), 0.002)
    return {"root": root, "merah": inp, "sorot": sorot, "klakson": kl}


def rak_pemilih(nama, loc, rotz=0.0, panjang=4.0, tinggi=2.6, seed=1):
    """Rak mesin sentral otomatis: rangka logam abu, rak bertingkat berisi deretan pemilih (silinder + sikat) dan lampu kecil kuning.
    Kembalikan dict root + pemilih (list objek silinder untuk diangkat/diputar) + lampu (list obj)."""
    r = random.Random(seed)
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    abu = M("rangka_abu", "#7a8088", metal=0.5, rough=0.45); gelap = M("rak_gelap", "#3a3e44", metal=0.4, rough=0.5)
    pm = M("pemilih_logam", "#b8bcc2", metal=0.85, rough=0.25); kb = M("berkas_kabel", "#c9b48a", rough=0.8)
    for x in (-panjang / 2, panjang / 2): G(box(nama + "_tiang", (0.08, 0.3, tinggi), (x, 0, tinggi / 2), abu, parent=root, bevel=0.01), 0.006)
    G(box(nama + "_atas", (panjang, 0.3, 0.08), (0, 0, tinggi), abu, parent=root, bevel=0.01), 0.006)
    box(nama + "_belakang", (panjang, 0.04, tinggi), (0, 0.14, tinggi / 2), gelap, parent=root, bevel=0)
    pemilih = []; lampu_ = []
    n_tingkat = 5
    for t in range(n_tingkat):
        z = 0.35 + t * (tinggi - 0.5) / n_tingkat
        G(box(nama + "_rak", (panjang, 0.3, 0.04), (0, 0, z - 0.04), abu, parent=root, bevel=0.005), 0.004)
        x = -panjang / 2 + 0.15
        while x < panjang / 2 - 0.1:
            o = cyl(f"{nama}_pem{t}", 0.045, 0.32, (x, -0.02, z + 0.16), pm, parent=root, seg=12)
            G(o, 0.003); pemilih.append(o)
            if r.random() < 0.35:
                ob = sphere(f"{nama}_lmp{t}", 0.012, (x, -0.13, z + 0.36), mat("lampu_rak_mati", "#5a5030", rough=0.4), seg=8, parent=root)
                lampu_.append(ob)
            x += 0.13
    for k in range(4):
        rod(nama + "_berkas", (-panjang / 2, 0.1, 0.4 + k * 0.5), (panjang / 2, 0.1, 0.4 + k * 0.5), 0.03, kb, parent=root, seg=8)
    return {"root": root, "pemilih": pemilih, "lampu": lampu_}


def bangku_parlemen(nama, loc, rotz=0.0, panjang=8.0, tingkat=4):
    """Bangku kulit hijau bertingkat (menghadap −Y lokal, naik ke +Y). Kembalikan dict root + tinggi duduk per tingkat (y, z)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    hj = mat_textured("kulit_hijau", "#2f5a3a", "#244a2e", "cloth", 8, rough=0.55); ky = mat_textured("kayu_gelap", "#3a2414", "#2c1a0e", "wood", 3, rough=0.5)
    duduk = []
    for t in range(tingkat):
        y = t * 0.9; z = t * 0.38
        G(box(nama + f"_undak{t}", (panjang, 0.9, z + 0.02 if z else 0.02), (0, y + 0.45, (z + 0.02) / 2), ky, parent=root, bevel=0.01), 0.006)
        G(box(nama + f"_dudukan{t}", (panjang, 0.5, 0.22), (0, y + 0.3, z + 0.31), hj, parent=root, bevel=0.06), 0.008)
        G(box(nama + f"_sandaran{t}", (panjang, 0.14, 0.6), (0, y + 0.6, z + 0.62), hj, parent=root, bevel=0.05), 0.008)
        duduk.append((y + 0.32, z + 0.42))
    return {"root": root, "duduk": duduk}


def kios_telepon(nama, loc, rotz=0.0):
    """Kios telepon merah generik (tanpa mahkota/lambang): kotak dengan jendela berkisi kecil, atap kubah, papan atas krem bertulisan
    tak terbaca, pintu di depan (−Y). Di dalam: telepon dinding + kotak koin. Kembalikan dict root + telepon (dari telepon_piringan)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    mr = M("merah_kios", "#c0231b", rough=0.35, spec=0.5)
    s = 1.0; w = 0.95; h = 2.5
    for sx in (-1, 1):
        for sy in (-1, 1): G(box(nama + "_tiang", (0.1, 0.1, h), (sx * w / 2, sy * w / 2, h / 2 + 0.1), mr, parent=root, bevel=0.01), 0.006)
    G(box(nama + "_alas", (w + 0.15, w + 0.15, 0.12), (0, 0, 0.06), M("beton_kios", "#9a948a", rough=0.9), parent=root, bevel=0.01), 0.006)
    G(box(nama + "_kepala", (w + 0.1, w + 0.1, 0.35), (0, 0, h + 0.27), mr, parent=root, bevel=0.03), 0.008)
    G(sphere(nama + "_kubah", (w + 0.1) / 2, (0, 0, h + 0.45), mr, scale=(1, 1, 0.35), parent=root), 0.008)
    kaca = mat_alpha("kaca_kios", "#dfe9ec", 0.25, rough=0.05)
    for i, (rot, off) in enumerate(((0, (0, -w / 2, 0)), (math.pi / 2, (w / 2, 0, 0)), (math.pi, (0, w / 2, 0)), (-math.pi / 2, (-w / 2, 0, 0)))):
        sisi = empty(f"{nama}_sisi{i}", off, root); sisi.rotation_euler = (0, 0, rot)
        box(nama + "_kaca", (w - 0.1, 0.02, h - 0.55), (0, 0, (h - 0.55) / 2 + 0.35), kaca, parent=sisi, bevel=0)
        for k in range(1, 3): box(nama + "_kisi_v", (0.025, 0.04, h - 0.55), (-w / 2 + 0.05 + (w - 0.1) * k / 3, 0, (h - 0.55) / 2 + 0.35), mr, parent=sisi, bevel=0)
        for k in range(1, 8): box(nama + "_kisi_h", (w - 0.1, 0.04, 0.025), (0, 0, 0.35 + (h - 0.55) * k / 8), mr, parent=sisi, bevel=0)
        box(nama + "_bawah", (w - 0.1, 0.05, 0.3), (0, 0, 0.25), mr, parent=sisi, bevel=0)
        bidang(nama + "_papan", w - 0.2, 0.16, (0, -0.06, h + 0.27), M("papan_kios_krem", "#efe6cc", emit="#fff0c8", strength=0.4), parent=sisi)
    Tp = telepon_piringan(nama + "_tel", (0, w / 2 - 0.2, 1.15), parent=root, s=1.1)
    G(box(nama + "_koin", (0.18, 0.1, 0.3), (0.28, w / 2 - 0.12, 1.45), M("kotak_koin", "#1c1c1c", metal=0.4, rough=0.4), parent=root, bevel=0.02), 0.004)
    return {"root": root, "tel": Tp}


def bus_tingkat(nama, loc, rotz=0.0, warna="#b8221a"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    mr = M("bus_" + warna, warna, rough=0.35); kc = M("kaca_bus", "#cfe0e6", rough=0.05); kr = M("krem_bus", "#e9dfc6", rough=0.5)
    G(box(nama + "_bawah", (2.4, 8.0, 1.9), (0, 0, 1.4), mr, parent=root, bevel=0.1), 0.012)
    G(box(nama + "_atas", (2.4, 7.6, 1.8), (0, -0.2, 3.25), mr, parent=root, bevel=0.15), 0.012)
    box(nama + "_lis", (2.45, 7.8, 0.18), (0, -0.1, 2.32), kr, parent=root, bevel=0.02)
    for z in (1.75, 3.35):
        for k in range(6): box(nama + "_jendela", (2.46, 0.95, 0.75), (0, -3.0 + k * 1.15, z), kc, parent=root, bevel=0.02)
    for (x, y) in ((-1.1, 2.8), (1.1, 2.8), (-1.1, -2.6), (1.1, -2.6)): roda(nama + "_roda", (x, y, 0.5), r=0.5, parent=root)
    return root


def tiang_kabel(nama, loc, tinggi=8.0, palang=3, parent=None):
    """Tiang telepon kayu dengan beberapa palang penyangga isolator. Kembalikan dict root + titik isolator (dunia, sebelum rotasi root)."""
    root = empty(nama, loc, parent)
    ky = mat_textured("kayu_tiang", "#6a5238", "#55402a", "wood", 6, rough=0.85)
    G(cyl(nama + "_btg", 0.13, tinggi, (0, 0, tinggi / 2), ky, r2=0.1, parent=root, seg=12), 0.01)
    iso = []
    for p in range(palang):
        z = tinggi - 0.3 - p * 0.55
        G(box(nama + "_palang", (1.8, 0.1, 0.1), (0, 0, z), ky, parent=root, bevel=0.01), 0.006)
        for k in range(5):
            x = -0.8 + k * 0.4
            cyl(nama + "_iso", 0.035, 0.1, (x, 0, z + 0.1), M("isolator", "#e8e4d8", rough=0.2), parent=root, seg=10)
            iso.append((x, z + 0.15))
    return {"root": root, "iso": iso}


def kabel_kendur(nama, p0, p1, m, kendur=0.4, n=10, r=0.008, parent=None):
    """Kabel udara melengkung dari p0 ke p1 (lengkung parabola). Kembalikan empty induk (bisa digoyang)."""
    root = empty(nama, (0, 0, 0), parent)
    p0, p1 = Vector(p0), Vector(p1)
    pts = [p0.lerp(p1, k / n) - Vector((0, 0, kendur * 4 * (k / n) * (1 - k / n))) for k in range(n + 1)]
    for a, b in zip(pts, pts[1:]): rod(nama + "_s", tuple(a), tuple(b), r, m, parent=root, seg=5)
    return root, pts


# ---------------------------------------------------------------- kantor
def meja_kantor(nama, loc, rotz=0.0, w=1.4, d=0.7, warna="#d9d4c8"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = M("meja_" + warna, warna, rough=0.5); kk = M("kaki_meja_logam", "#5a5e66", metal=0.6, rough=0.4)
    G(box(nama + "_atas", (w, d, 0.04), (0, 0, 0.74), m, parent=root, bevel=0.01), 0.005)
    for sx in (-1, 1): G(box(nama + "_kaki", (0.04, d - 0.1, 0.72), (sx * (w / 2 - 0.05), 0, 0.36), kk, parent=root, bevel=0.005), 0.004)
    G(box(nama + "_sekat", (w, 0.03, 0.45), (0, d / 2, 0.98), M("sekat_biru", "#4a6a8a", rough=0.8), parent=root, bevel=0.01), 0.004)
    return root


def monitor(nama, loc, rotz=0.0, gambar="monitor_petugas.png", w=0.56, parent=None, kuat=1.3):
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz)
    hit = M("plastik_hitam", "#1c1e22", rough=0.4)
    h = w * 1000 / 1600
    G(box(nama + "_bingkai", (w + 0.03, 0.03, h + 0.03), (0, 0.01, 0.32 + h / 2), hit, parent=root, bevel=0.005), 0.003)
    bidang(nama + "_layar", w, h, (0, -0.007, 0.32 + h / 2), mat_gambar("tex_" + gambar, tekstur(gambar), emit=kuat), parent=root)
    G(cyl(nama + "_leher", 0.02, 0.28, (0, 0.03, 0.16), hit, parent=root, seg=8), 0.003)
    G(box(nama + "_kaki", (0.22, 0.16, 0.02), (0, 0.03, 0.01), hit, parent=root, bevel=0.005), 0.003)
    return root


def kursi_kantor(nama, loc, rotz=0.0, warna="#2a3a5a"):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    m = M("jok_" + warna, warna, rough=0.6); hit = M("plastik_hitam", "#1c1e22", rough=0.4)
    G(box(nama + "_duduk", (0.5, 0.48, 0.08), (0, 0, 0.46), m, parent=root, bevel=0.03), 0.005)
    G(box(nama + "_sandar", (0.46, 0.07, 0.55), (0, 0.24, 0.8), m, parent=root, bevel=0.03), 0.005)
    G(cyl(nama + "_tiang", 0.03, 0.4, (0, 0, 0.22), hit, parent=root, seg=8), 0.003)
    for k in range(5):
        a = k * 2 * math.pi / 5
        rod(nama + "_kaki", (0, 0, 0.04), (0.28 * math.cos(a), 0.28 * math.sin(a), 0.04), 0.02, hit, parent=root)
    return root


# ---------------------------------------------------------------- jari memutar piringan (5c, 6b, 6e)
def tangan_piringan(nama, Tp, kulit="#e8bca0", lengan="#3a3530", miring=-0.2):
    """Tangan rig detail yang telunjuknya menusuk muka piringan Tp. Kembalikan dict tangan + 'ujung' (offset ujung jari dunia),
    'maju' (ke dalam muka), 'atas' (atas muka). Posisi diatur dengan jari_ke()."""
    from mathutils import Matrix
    bpy.context.view_layer.update()
    Tg = P.tangan(nama, (0, 0, 0), kulit=kulit, lengan=lengan)
    muka = Tp["muka"].matrix_world.to_3x3().normalized()
    maju = muka @ Vector((0, 1, 0)); atas = muka @ Vector((0, 0, 1))
    X = (maju * 0.9 + atas * miring).normalized(); Zv = (atas - X * atas.dot(X)).normalized(); Yv = Zv.cross(X)
    R = Matrix((X, Yv, Zv)).transposed()
    Tg["root"].rotation_euler = R.to_euler()
    Tg["ujung"] = R @ Vector((0.127, 0.027, 0)); Tg["maju"] = maju; Tg["atas"] = atas
    return Tg


def jari_ke(Tg, p, f, angkat=0.0, mundur=0.0):
    """Ujung telunjuk ke titik dunia p pada frame f (angkat/mundur = jarak dari muka)."""
    Tg["root"].location = Vector(p) - Tg["ujung"] + Tg["atas"] * angkat - Tg["maju"] * mundur
    Tg["root"].keyframe_insert("location", frame=f)


def putar_dengan_jari(Tg, Tp, angka, f, durp=9, jeda=3, durb=9, datang=4):
    """Jari datang ke lubang `angka`, memutar piringan sampai penahan (jari ikut), melepas; piringan kembali sendiri.
    Kembalikan frame selesai."""
    th = sudut_putar(angka); pt = Tp["putar"]
    for ff, v in ((f, 0.0), (f + datang, 0.0), (f + datang + durp, th), (f + datang + durp + jeda, th), (f + datang + durp + jeda + durb, 0.0)):
        pt.rotation_euler = (0, v, 0); pt.keyframe_insert("rotation_euler", index=1, frame=ff)
    jari_ke(Tg, titik_lubang(Tp, angka, 0.0), f, angkat=0.05)
    jari_ke(Tg, titik_lubang(Tp, angka, 0.0), f + datang)
    for j in range(1, durp + 1):
        jari_ke(Tg, titik_lubang(Tp, angka, th * j / durp), f + datang + j)
    jari_ke(Tg, titik_lubang(Tp, angka, th), f + datang + durp + jeda + 2, angkat=0.04, mundur=0.03)
    jari_ke(Tg, titik_lubang(Tp, angka, 0.0), f + datang + durp + jeda + durb, angkat=0.06, mundur=0.05)
    return f + datang + durp + jeda + durb
