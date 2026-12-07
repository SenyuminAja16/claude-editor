"""Properti & tokoh era 1930–45 untuk L002 (dipakai banyak set): awak siluet, senter, lampu meja, kertas bergambar, tumpukan tahun.
Aturan: awak bom siluet tanpa wajah (kepala tertutup topi terbang + kacamata, kamera dari belakang/samping gelap).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *


def M(nama, warna, **k):
    return mat(f"{nama}_{warna}", warna, **k)


def awak(nama, loc, rz, baju="#4a4a3a", **k):
    """Awak pesawat 1945: overall zaitun gelap, topi terbang kulit + kacamata di dahi. Wajah tertutup bayangan/tak pernah dihadapkan kamera."""
    P = T(nama, loc, rz, kulit=k.pop("kulit", "#b58a66"), baju=baju, celana=baju, sepatu="#1c1612", rambut="#1a1410", **k)
    h = P["head"]
    # topi terbang kulit (gaya A-11/B-6): menutup kepala belakang & pipi, bukaan hanya di wajah, jahitan timbul, pinggir bulu domba
    kulit = mat_textured("topi_terbang", "#4a3222", "#2e1e14", "cloth", 18, rough=0.6)
    G(sphere(f"{nama}_topi", 0.36, (0, 0.03, 0.02), kulit, parent=h, seg=40,
             cut=lambda c: (c.y < -0.17 and -0.26 < c.z < 0.16) or c.z < -0.3), 0.004)
    jahit = M("jahitan_topi", "#21160e", rough=0.5)
    torus(f"{nama}_jahit_tengah", 0.362, 0.01, (0, 0.03, 0.02), jahit, rot=(0, math.pi / 2, 0), parent=h, seg=48)
    for sx in (-1, 1):
        torus(f"{nama}_jahit_sisi{sx}", 0.3, 0.008, (sx * 0.17, 0.05, 0.05), jahit, rot=(0, math.pi / 2, 0), parent=h, seg=40)
        G(sphere(f"{nama}_telinga{sx}", 0.11, (sx * 0.35, 0.0, -0.06), kulit, scale=(0.35, 1, 1.2), parent=h, seg=16), 0.003)
        rod(f"{nama}_tali_dagu{sx}", (sx * 0.3, -0.05, -0.18), (sx * 0.12, -0.2, -0.33), 0.012, jahit, parent=h)
    bulu = M("bulu_domba", "#cbb89a", rough=1.0)
    o = torus(f"{nama}_bulu", 0.27, 0.035, (0, -0.28, -0.03), bulu, rot=(math.pi / 2, 0, 0), parent=h, seg=36)
    o.scale = (1.15, 0.8, 1.0)
    # wajah tak terlihat (aturan siluet): mata/alis/hidung/mulut disembunyikan, diganti kacamata terbang turun + masker oksigen
    for o in h.children_recursive:
        if any(k in o.name for k in ("sklera", "pupil", "kilau", "kelopak", "bulu", "alis", "hidung", "mulut")):
            o.hide_render = True; o.hide_viewport = True
    logam = M("logam_kcm", "#4a4a48", metal=0.7, rough=0.35); lensa = M("lensa_kcm", "#1c2626", rough=0.06, spec=0.9)
    for sx in (-1, 1):
        G(torus(f"{nama}_kcm{sx}", 0.075, 0.018, (sx * 0.12, -0.29, 0.05), logam, rot=(math.pi / 2 - 0.25, 0, 0), parent=h), 0.003)
        sphere(f"{nama}_lensa{sx}", 0.072, (sx * 0.12, -0.295, 0.05), lensa, scale=(1, 0.35, 1), parent=h, seg=16)
    box(f"{nama}_kcm_tali", (0.66, 0.05, 0.035), (0, -0.05, 0.05), kulit, parent=h, bevel=0.01)
    masker = M("masker_oks", "#4e5a3e", rough=0.6)
    G(sphere(f"{nama}_masker", 0.14, (0, -0.3, -0.13), masker, scale=(1, 0.75, 0.9), parent=h, seg=20), 0.003)
    sphere(f"{nama}_katup", 0.035, (0, -0.4, -0.16), M("katup", "#2a2a28", rough=0.5), parent=h, seg=12)
    rod(f"{nama}_selang", (0, -0.4, -0.2), (0.12, -0.25, -0.55), 0.022, M("selang", "#3a3a34", rough=0.7), parent=h)
    sp = P["spine"]                                          # parasut punggung & sabuk harness
    G(box(f"{nama}_harness", (0.06, 0.4, 0.06), (0.12, 0, 0.3), M("harness", "#8a7a5a", rough=0.8), rot=(0, 0.5, 0), parent=sp, bevel=0.01), 0.002)
    return P


def senter(nama, parent_hand, energi=400.0, warna="#fff1d8", sudut=0.45, arah=(0, -1, 0)):
    """Senter di tangan: tabung + lampu sorot. Kembalikan (objek, lampu)."""
    root = empty(nama, (0, 0, -0.08), parent_hand)
    cyl(f"{nama}_badan", 0.022, 0.18, (0, 0, 0), M("senter", "#2b2b2b", metal=0.6, rough=0.4), rot=(math.pi / 2, 0, 0), parent=root)
    cyl(f"{nama}_kepala", 0.032, 0.05, (0, -0.1, 0), M("senter", "#2b2b2b", metal=0.6, rough=0.4), rot=(math.pi / 2, 0, 0), parent=root)
    cyl(f"{nama}_kaca", 0.028, 0.004, (0, -0.126, 0), mat("kaca_senter", "#000000", emit=warna, strength=6), rot=(math.pi / 2, 0, 0), parent=root)
    ld = bpy.data.lights.new(nama + "_L", "SPOT"); ld.energy = energi; ld.color = lin(warna); ld.spot_size = sudut; ld.spot_blend = 0.6
    ld.shadow_soft_size = 0.02
    lo = link(bpy.data.objects.new(nama + "_L", ld)); lo.parent = root; lo.location = (0, -0.135, 0); lo.rotation_euler = (-math.pi / 2, 0, 0)   # −Z lampu → −Y senter
    return root, lo


def lampu_merah(nama, loc, energi=90.0, parent=None, warna="#ff3a24"):
    """Lampu kabin kecil merah (kubah kaca + cahaya titik)."""
    o = sphere(nama, 0.035, loc, mat("kubah_merah", "#000000", emit=warna, strength=8), scale=(1, 1, 0.6), parent=parent, seg=12)
    l = lampu(nama + "_L", "POINT", energi, warna, (0, 0, -0.1), ukuran=0.05, parent=o)
    return o, l


def kertas_gambar(nama, w, h, loc, gambar, rot=(0, 0, 0), parent=None, rough=0.85, emit=0.0):
    """Lembar kertas (bidang tegak menghadap −Y) bertekstur gambar dari ./tekstur. Putar rot=(−π/2,0,0) agar rebah menghadap atas."""
    return bidang(nama, w, h, loc, mat_gambar("kg_" + gambar, tekstur(gambar), rough=rough, emit=emit), rot=rot, parent=parent)


def pensil(nama, loc, rz=0.0, parent=None, warna="#c0392b"):
    o = empty(nama, loc, parent); o.rotation_euler = (0, math.pi / 2, rz)
    cyl(nama + "_b", 0.0045, 0.16, (0, 0, 0), M("pensil", warna, rough=0.5), seg=6, parent=o)
    cyl(nama + "_u", 0.0045, 0.018, (0, 0, 0.089), M("kayu_pensil", "#e0c08a"), r2=0.0008, seg=6, parent=o)
    return o


def jangka(nama, loc, parent=None):
    o = empty(nama, loc, parent)
    m = M("kuningan", "#b8923a", metal=0.85, rough=0.3)
    rod(nama + "_a", (0, 0, 0.002), (0.05, 0.02, 0.006), 0.002, m, parent=o)
    rod(nama + "_b", (0, 0, 0.002), (0.05, -0.02, 0.006), 0.002, m, parent=o)
    return o


# ================================================================ darat: tentara, truk, rel, rumput, rumah bata (Manchuria, Jawa, dst.)
from suasana import mat_foto, tiang_listrik, kabel, rumah, langit as langit_nishita

SERAGAM = {"jp": ("#8a7d55", "#6f6444"), "us": ("#6f6a4a", "#5a5640"), "cn": ("#5f6a72", "#4c565e"), "nl": ("#5a6a4a", "#4a5a3e"),
           "su": ("#7a7a52", "#5e5e40")}


def senapan(nama, parent=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    o = empty(nama, loc, parent); o.rotation_euler = rot
    kayu = M("popor", "#5a3a22", rough=0.55); baja = M("laras", "#2a2c2e", metal=0.8, rough=0.35)
    G(box(nama + "_popor", (0.05, 0.05, 0.7), (0, 0, -0.1), kayu, parent=o, bevel=0.012), 0.002)
    G(cyl(nama + "_laras", 0.012, 0.55, (0, 0, 0.5), baja, parent=o, seg=8), 0.0015)
    cyl(nama + "_bayonet", 0.006, 0.3, (0, 0, 0.92), M("bayonet", "#b8bcbe", metal=0.9, rough=0.25), r2=0.001, parent=o, seg=6)
    return o


def tentara(nama, loc, rz, negara="jp", senjata=True, **k):
    """Prajurit 1930–45: seragam khaki/zaitun per negara, topi lapangan/helm, ransel kecil, senapan dipikul di bahu kanan."""
    b, c = SERAGAM[negara]
    b = k.pop("baju", b); c = k.pop("celana", c)
    P = T(nama, loc, rz, kulit=k.pop("kulit", "#c9a07a" if negara in ("jp", "cn") else "#d8b090"), baju=b, celana=c, sepatu="#2a1c12",
          rambut="#1a1410", **k)
    h = P["head"]
    if negara in ("jp", "cn"):                               # topi lapangan berpet + kain leher (jp)
        G(sphere(f"{nama}_topi", 0.36, (0, 0.02, 0.06), M(f"topi_{negara}", b, rough=0.8), parent=h, seg=32,
                 cut=lambda c: c.z < (0.15 if c.y < -0.12 else (0.06 if c.y < 0.05 else -0.1))), 0.004)   # depan di atas alis, belakang menutup rambut
        G(sphere(f"{nama}_pet", 1.0, (0, -0.31, 0.215), M(f"pet_{negara}", c, rough=0.7), scale=(0.2, 0.13, 0.018), parent=h, cut=lambda c: c.y > 0.0), 0.002)
        sphere(f"{nama}_bintang", 0.028, (0, -0.34, 0.3), M("bintang_topi", "#e0b030", metal=0.6), scale=(1, 0.3, 1), parent=h, seg=6)
    else:                                                    # helm bundar
        G(sphere(f"{nama}_helm", 0.39, (0, 0.0, 0.08), M(f"helm_{negara}", c, rough=0.5, metal=0.2), parent=h, seg=28, cut=lambda c: c.z < -0.02), 0.004)
    sp = P["spine"]
    G(box(f"{nama}_ransel", (0.32, 0.16, 0.3), (0, 0.24, 0.26), M("ransel", "#5a5038", rough=0.85), parent=sp, bevel=0.03), 0.003)
    box(f"{nama}_sabuk", (0.52, 0.42, 0.05), (0, 0, 0.02), M("sabuk_kulit", "#3a2a1a", rough=0.5), parent=sp, bevel=0.01)
    if senjata:
        s = senapan(f"{nama}_sen", sp, (0.2, 0.16, 0.45), (0.25, 0, 0.08))
        P["senapan"] = s
    return P


def baris_jalan(Ps, f0, f1, arah, jarak, langkah=9):
    """Barisan berjalan bersama sejauh `jarak` m ke arah (dx, dy) — tiap tokoh dari posisinya sekarang."""
    import tokoh as TK
    for i, P in enumerate(Ps):
        p0 = P["root"].location.copy()
        p1 = p0 + Vector((arah[0] * jarak, arah[1] * jarak, 0))
        TK.jalan(P, f0 + (i % 3), f1, tuple(p0), tuple(p1), langkah=langkah)


def truk_tua(nama, loc, rz=0.0, warna="#4a5038", terpal=True):
    """Truk militer 1930-an: kap panjang, spatbor melengkung, lampu bulat, bak berterpal."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = M("truk_" + warna, warna, rough=0.55, metal=0.2); gelap = M("ban", "#161616", rough=0.8); kaca = M("kaca_truk", "#2a3238", rough=0.1)
    G(box(nama + "_kap", (1.0, 1.4, 0.7), (0, -2.0, 1.0), m, parent=root, bevel=0.08), 0.008)
    G(box(nama + "_kabin", (1.7, 1.2, 1.2), (0, -0.8, 1.35), m, parent=root, bevel=0.06), 0.008)
    box(nama + "_kaca", (1.5, 0.04, 0.45), (0, -1.42, 1.65), kaca, parent=root, bevel=0.01)
    G(box(nama + "_bak", (2.0, 3.0, 0.6), (0, 1.4, 0.95), M("bak_kayu", "#5a4a32", rough=0.8), parent=root, bevel=0.03), 0.008)
    if terpal:
        G(cyl(nama + "_terpal", 1.0, 3.0, (0, 1.4, 1.25), M("terpal_truk", "#6a6448", rough=0.95), rot=(math.pi / 2, 0, 0), seg=20, parent=root), 0.008)
    G(box(nama + "_gril", (0.8, 0.06, 0.6), (0, -2.72, 0.95), M("gril", "#2a2a28", metal=0.6), parent=root, bevel=0.02), 0.004)
    for sx in (-1, 1):
        sphere(f"{nama}_lampu{sx}", 0.12, (sx * 0.55, -2.65, 1.25), M("lampu_truk", "#d8d2b8", metal=0.6, rough=0.2), parent=root, seg=14)
        G(cyl(f"{nama}_spatbor{sx}", 0.55, 0.36, (sx * 0.85, -2.0, 0.55), m, rot=(0, math.pi / 2, 0), parent=root, seg=20), 0.004)
        for y in (-2.0, 0.8, 2.2):
            G(cyl(f"{nama}_roda{sx}{y}", 0.45, 0.28, (sx * 0.9, y, 0.45), gelap, rot=(0, math.pi / 2, 0), parent=root, seg=24), 0.004)
            cyl(f"{nama}_velg{sx}{y}", 0.2, 0.3, (sx * 0.9, y, 0.45), m, rot=(0, math.pi / 2, 0), parent=root, seg=16)
    return root


def rel(nama, p0, p1, lebar=1.435, m_kayu=None):
    """Rel kereta lurus dari p0 ke p1 (x,y) di z=0: bantalan kayu tiap 0,65 m + dua batang baja + batu kerikil."""
    a, b = Vector((*p0, 0)), Vector((*p1, 0)); d = (b - a); L = d.length; u = d.normalized(); n = Vector((-u.y, u.x, 0))
    root = empty(nama, (0, 0, 0))
    rz = math.atan2(u.y, u.x)
    kk = mat_foto("kerikil_rel", "Ground054", 0.6, tint="#8a8070", tint_kuat=0.4)
    tengah = (a + b) / 2
    box(nama + "_kerikil", (L, lebar + 1.4, 0.25), (tengah.x, tengah.y, 0.05), kk, rot=(0, 0, rz), parent=root, bevel=0.1)
    mk = m_kayu or mat_foto("bantalan", "Planks037A", 1.0, tint="#4a3828", tint_kuat=0.5, kotor=0.5)
    baja = M("rel_baja", "#5a5450", metal=0.8, rough=0.45)
    k = 0; t = 0.3
    while t < L:
        p = a + u * t
        box(f"{nama}_bt{k}", (0.22, lebar + 0.9, 0.12), (p.x, p.y, 0.21), mk, rot=(0, 0, rz), parent=root, bevel=0.01)
        k += 1; t += 0.65
    for s in (-1, 1):
        q = tengah + n * s * lebar / 2
        G(box(f"{nama}_baja{s}", (L, 0.07, 0.14), (q.x, q.y, 0.34), baja, rot=(0, 0, rz), parent=root, bevel=0.01), 0.003)
    return root


def rumput(nama, pusat, ukuran, n=600, tinggi=(0.4, 1.0), warna=("#9a8a4a", "#7a7a3a", "#b0a060"), seed=3, hindari=None):
    """Ilalang/rumput tinggi: kerucut tipis berkelompok (dipakai sebagai lapisan depan & tepi jalan)."""
    rr = random.Random(seed)
    root = empty(nama, pusat)
    ms = [M(f"rumput{i}", c, rough=0.9) for i, c in enumerate(warna)]
    for k in range(n):
        x = rr.uniform(-ukuran[0] / 2, ukuran[0] / 2); y = rr.uniform(-ukuran[1] / 2, ukuran[1] / 2)
        if hindari and hindari(pusat[0] + x, pusat[1] + y): continue
        h = rr.uniform(*tinggi)
        o = cyl(f"{nama}_{k}", 0.02, h, (x, y, h / 2), ms[k % 3], r2=0.002, seg=4, bevel=0, smooth=False, parent=root)
        o.rotation_euler = (rr.uniform(-0.25, 0.25), rr.uniform(-0.25, 0.25), 0)
    return root


def rumah_bata(nama, loc, w, d, h, rz=0.0, atap="#5a4a3a", tinggi_atap=1.2):
    """Rumah bata Tiongkok utara: dinding bata, atap pelana genteng abu, pintu kayu, jendela kisi kertas."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    bata = mat_foto("bata_manc", "Bricks097", 0.8, tint="#9a7a62", tint_kuat=0.3, kotor=0.4)
    G(box(nama + "_dinding", (w, d, h), (0, 0, h / 2), bata, parent=root, bevel=0.02), 0.006)
    gent = mat_foto("genteng_abu", "RoofingTiles006", 1.2, tint="#6a6a6a", tint_kuat=0.6, kotor=0.4)
    tr = math.atan2(tinggi_atap, d / 2)
    for sy in (-1, 1):
        G(box(f"{nama}_atap{sy}", (w + 0.5, (d / 2) / math.cos(tr) + 0.4, 0.12), (0, sy * d / 4, h + tinggi_atap / 2), gent,
              rot=(sy * -tr, 0, 0), parent=root, bevel=0.02), 0.006)
    G(box(nama + "_bubungan", (w + 0.6, 0.25, 0.18), (0, 0, h + tinggi_atap), M("bubungan", "#4a4a4a", rough=0.6), parent=root, bevel=0.03), 0.004)
    kayu = mat_foto("kayu_pintu_manc", "PaintedWood008C", 0.8, tint="#6a3a22", tint_kuat=0.6, kotor=0.5)
    box(nama + "_pintu", (0.9, 0.06, 1.9), (0, -d / 2 - 0.02, 0.95), kayu, parent=root, bevel=0.01)
    for sx in (-1, 1):
        box(f"{nama}_jendela{sx}", (0.8, 0.05, 0.7), (sx * w * 0.3, -d / 2 - 0.02, 1.4), M("kertas_jendela", "#d8ccaa", rough=0.9), parent=root, bevel=0)
        for j in range(3):
            box(f"{nama}_kisi{sx}{j}", (0.03, 0.06, 0.7), (sx * w * 0.3 - 0.27 + j * 0.27, -d / 2 - 0.03, 1.4), kayu, parent=root, bevel=0)
    return root


def tanah(nama, ukuran, loc=(0, 0, 0), aid="Ground054", tint="#8a7a5a", kuat=0.4, skala=0.25):
    return box(nama, (*ukuran, 0.2), (loc[0], loc[1], loc[2] - 0.1), mat_foto(nama + "_m", aid, skala, tint=tint, tint_kuat=kuat, kotor=0.3), bevel=0)
