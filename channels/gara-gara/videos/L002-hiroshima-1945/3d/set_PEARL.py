"""Set PEARL — Pearl Harbor, Minggu pagi 7 Desember 1941.
PEARL-pagi:  4a pembuka dari bukit (gunung hijau, kapal perang berjajar, kelapa, laut tenang) · 4b geladak: pelaut berseragam putih menaikkan bendera
             · 4c dari dermaga: titik-titik pesawat di atas pegunungan utara, pesawat torpedo turun rendah di atas air menuju deretan kapal.
PEARL-serang: 4e torpedo menghantam lambung: kolom air, ledakan, asap hitam, kapal miring · 4f pelabuhan penuh asap, kapal terbakar, perahu penolong.
Deretan kapal perang di y=0 sepanjang X (haluan +X), Pulau Ford di y>25, pegunungan hijau jauh di +Y, dermaga kamera di y<−40.
Tanpa korban terlihat.
"""
import math, random
import bpy
from mathutils import Vector, noise
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK
from suasana import kelapa

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.35, hangat=0.04, hidup=0.32)
KAPAL_X = (-230, -120, -10, 100, 210)


def _gunung_hijau(nama, x0, x1, y0, y1, tinggi=700, nx=120, ny=60, seed=7):
    import bmesh
    me = bpy.data.meshes.new(nama); bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            h = noise.ridged_multi_fractal(Vector((x / 1400 + seed, y / 1400 + seed * 2, 0)), 1.0, 2.1, 6, 1.0, 2.0, noise_basis="PERLIN_ORIGINAL")
            fade = min(1.0, (y - y0) / ((y1 - y0) * 0.35))
            row.append(bm.verts.new((x, y, max(0.0, h - 0.3) * tinggi * fade - 2)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    ob.data.materials.append(mat_textured(nama + "_m", "#3e6a32", "#2a4a24", "cloth", 0.004, rough=0.9))
    return ob


def kapal_perang(nama, loc, L=80.0, rz=0.0):
    """Kapal tempur 1941 kartun: lambung abu runcing, geladak kayu, 4 menara meriam ×3 laras, anjungan bertingkat, tiang sangkar/tripod,
    cerobong, bendera di buritan. Haluan +X lokal, garis air z=0."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    abu = mat("cat_kapal_perang", "#7c848a", rough=0.5, metal=0.25); gelap = mat("abu_gelap", "#4e555a", rough=0.5, metal=0.3)
    B = L * 0.13; Hh = L * 0.07
    G(box(nama + "_lambung", (L * 0.78, B, Hh), (-L * 0.06, 0, Hh / 2 - L * 0.025), abu, parent=root, bevel=0.3), 0.04)
    hl = cyl(nama + "_haluan", B / 2 / math.cos(math.pi / 6), Hh, (L * 0.33, 0, Hh / 2 - L * 0.025), abu, seg=3, parent=root, bevel=0.2)
    hl.scale = (2.4, 1.0, 1.0); G(hl, 0.04)
    G(cyl(nama + "_buritan", B / 2, Hh, (-L * 0.45, 0, Hh / 2 - L * 0.025), abu, parent=root, seg=24, bevel=0.2), 0.04)
    dek = mat_textured("geladak_kayu", "#b49a72", "#8a7454", "planks", 1.0)
    box(nama + "_geladak", (L * 0.78, B - 0.4, 0.1), (-L * 0.06, 0, Hh - L * 0.025 + 0.05), dek, parent=root, bevel=0)
    zd = Hh - L * 0.025 + 0.1
    for k, (x, tinggi_) in enumerate(((0.28, 0.0), (0.17, 1.4), (-0.27, 1.4), (-0.38, 0.0))):
        t = empty(f"{nama}_menara{k}", (L * x, 0, zd + tinggi_), root)
        G(cyl(f"{nama}_mbar{k}", B * 0.28, 1.2, (0, 0, 0.6), gelap, parent=t, seg=24), 0.02)
        G(box(f"{nama}_mrum{k}", (B * 0.5, B * 0.42, 1.6), (0, 0, 1.6), abu, parent=t, bevel=0.2), 0.02)
        arah = 1 if x > 0 else -1
        for j in (-1, 0, 1):
            rod(f"{nama}_laras{k}{j}", (arah * B * 0.2, j * 0.5, 1.7), (arah * (B * 0.2 + L * 0.13), j * 0.5, 1.85), 0.18, gelap, parent=t, seg=8)
        if tinggi_:
            G(box(f"{nama}_mbase{k}", (B * 0.6, B * 0.6, tinggi_), (L * x, 0, zd + tinggi_ / 2), abu, parent=root, bevel=0.1), 0.02)
    for k, (w, d, h, z) in enumerate(((L * 0.16, B * 0.7, 3.0, 0), (L * 0.12, B * 0.55, 2.6, 3.0), (L * 0.08, B * 0.4, 2.4, 5.6), (L * 0.05, B * 0.3, 2.0, 8.0))):
        G(box(f"{nama}_anjungan{k}", (w, d, h), (L * 0.05, 0, zd + z + h / 2), abu, parent=root, bevel=0.15), 0.02)
        for j in range(int(w / 1.6)):                          # jendela anjungan
            box(f"{nama}_jdl{k}{j}", (0.6, d + 0.05, 0.35), (L * 0.05 - w / 2 + 0.8 + j * 1.6, 0, zd + z + h * 0.65), mat("kaca_anjungan", "#1e2428", rough=0.1), parent=root, bevel=0)
    G(cyl(nama + "_cerobong", B * 0.16, 6.5, (-L * 0.06, 0, zd + 3.25), abu, parent=root, seg=20, bevel=0.1), 0.02)
    cyl(nama + "_cerobong_top", B * 0.17, 0.6, (-L * 0.06, 0, zd + 6.6), mat("hitam_cerobong", "#1a1a1a"), parent=root, seg=20)
    # tiang tripod depan & belakang + platform pengamat
    for k, x in enumerate((L * 0.08, -L * 0.17)):
        for a in (0, 2.1, 4.2):
            rod(f"{nama}_tripod{k}{a}", (x + 1.6 * math.cos(a), 1.6 * math.sin(a), zd), (x, 0, zd + 20 - 5 * k), 0.15, gelap, parent=root, seg=6)
        G(cyl(f"{nama}_platform{k}", 2.2, 1.6, (x, 0, zd + 20 - 5 * k), abu, parent=root, seg=16), 0.02)
        rod(f"{nama}_ujung{k}", (x, 0, zd + 20.8 - 5 * k), (x, 0, zd + 26 - 5 * k), 0.08, gelap, parent=root)
    # tiang bendera buritan + bendera (dinaikkan di 4b)
    rod(nama + "_tiangbdr", (-L * 0.47, 0, zd), (-L * 0.47, 0, zd + 6), 0.06, mat("tiang_putih", "#e8e4da"), parent=root)
    bdr = empty(nama + "_bendera", (-L * 0.47, 0, zd + 5.4), root)
    bidang(nama + "_bendera_kain", 2.2, 1.2, (-1.15, 0, 0), mat_gambar("kain_bendera_as.png", tekstur("bendera_as.png"), rough=0.85), rot=(0, 0, math.pi / 2), parent=bdr)
    # sekoci & pagar
    for sy in (-1, 1):
        for k in range(2):
            G(sphere(f"{nama}_sekoci{sy}{k}", 1.0, (-L * 0.12 + k * 5, sy * (B / 2 - 0.9), zd + 1.0), mat("sekoci_putih", "#e8e4da"), scale=(2.6, 0.7, 0.5), parent=root, seg=12), 0.01)
        rod(f"{nama}_pagar{sy}", (-L * 0.44, sy * (B / 2 - 0.1), zd + 0.9), (L * 0.32, sy * (B / 2 - 0.1), zd + 0.9), 0.03, mat("pagar_kapal", "#d8d4ca"), parent=root, seg=4)
    return dict(root=root, zd=zd, bendera=bdr, B=B)


def pesawat_jp(nama, s=1.0, negara="jp", torpedo=True):
    """Pesawat kartun bermesin satu (sayap rendah, kokpit kaca panjang), menghadap +X lokal.
    negara="jp": hijau + bundar merah · "as": biru laut + lingkaran biru tua berbintang putih (pengebom tukik)."""
    root = empty(nama, (0, 0, 0)); root.scale = (s, s, s)
    if negara == "jp":
        hijau = mat("cat_pesawat_jp", "#5a6a48", rough=0.45, metal=0.2); merah = mat("bundar_merah", "#c01e1e", rough=0.5)
    else:
        hijau = mat("cat_pesawat_as", "#3e5670", rough=0.45, metal=0.2); merah = mat("bundar_as", "#1e2a50", rough=0.5)
    G(cyl(nama + "_badan", 0.6, 9.5, (0, 0, 0), hijau, r2=0.25, rot=(0, -math.pi / 2, 0), parent=root, seg=16), 0.01)
    G(sphere(nama + "_hidung", 0.62, (4.8, 0, 0), mat("mesin_hitam", "#2a2a2a", metal=0.4), scale=(0.6, 1, 1), parent=root, seg=16), 0.01)
    G(sphere(nama + "_kokpit", 0.5, (0.8, 0, 0.45), mat("kaca_kokpit", "#9ab4c0", rough=0.05, spec=0.9), scale=(3.2, 0.8, 0.7), parent=root, seg=16), 0.008)
    G(box(nama + "_sayap", (2.2, 15.0, 0.25), (1.2, 0, -0.4), hijau, parent=root, bevel=0.1), 0.01)
    for sy in (-1, 1):
        cyl(f"{nama}_bundar{sy}", 0.75, 0.27, (1.2, sy * 5.0, -0.4), merah, parent=root, seg=24)
        if negara != "jp":
            bt = cyl(f"{nama}_bintang{sy}", 0.55, 0.28, (1.2, sy * 5.0, -0.4), mat("bintang_putih", "#f2f0ea", rough=0.5), parent=root, seg=5)
    G(box(nama + "_stab", (1.2, 5.0, 0.15), (-4.4, 0, 0.1), hijau, parent=root, bevel=0.05), 0.008)
    G(box(nama + "_sirip", (1.4, 0.15, 1.6), (-4.5, 0, 0.8), hijau, parent=root, bevel=0.05), 0.008)
    tp = empty(nama + "_torpedo", (1.2, 0, -0.85), root)
    if torpedo: G(cyl(nama + "_torpedo_b", 0.25, 5.0, (0, 0, 0), mat("torpedo", "#3a3e40", metal=0.5), rot=(0, math.pi / 2, 0), parent=tp, seg=12), 0.006)
    prop = cyl(nama + "_baling", 1.6, 0.03, (5.2, 0, 0), mat("baling_kabur", "#2a2a2a", rough=0.6), rot=(0, math.pi / 2, 0), parent=root, seg=24)
    prop.color = (1, 1, 1, 0.3)
    return dict(root=root, torpedo=tp)


def bangun():
    rr = random.Random(41)
    Z.langit_nishita("pagi", kuat=1.5)
    matahari("mentari", 4.0, "#ffe8c8", (math.radians(62), 0, math.radians(-150)), sudut=0.02)
    LT.laut("laut", pusat=(0, -50), spasial=60, ulang=10, resolusi=10, warna="#1e5a62", warna_jauh="#2a5a68", tinggi=0.15, angin=4, z=0.0)
    # Pulau Ford (dataran rendah berumput, landasan, hanggar) & tanggul tambat beton
    pf = box("pulau_ford", (900, 260, 2.0), (0, 160, 0.4), Z.mat_foto("rumput_ford", "Ground054", 0.05, tint="#6a8a4a", tint_kuat=0.7), bevel=0)
    box("landasan_ford", (700, 40, 0.1), (0, 150, 1.45), mat("aspal_ford", "#5a5a58", rough=0.8), bevel=0)
    for k in range(5):
        G(box(f"hanggar{k}", (40, 30, 12), (-200 + k * 90, 230, 7.4), Z.mat_foto("seng_hanggar", "CorrugatedSteel005", 0.2, tint="#9a9a94", tint_kuat=0.7), bevel=0.5), 0.02)
    for k, x in enumerate(KAPAL_X):
        G(box(f"tambat{k}", (6, 6, 3.0), (x, 14, 0.5), mat("beton_tambat", "#9a968e"), bevel=0.1), 0.01)
    _gunung_hijau("pegunungan", -3500, 3500, 1200, 5000, tinggi=900)
    # tepi dermaga kamera (selatan) + kelapa + gudang kecil
    G(box("dermaga_selatan", (600, 40, 2.0), (0, -80, 0.5), Z.mat_foto("beton_selatan", "Concrete034", 0.2, tint="#a8a49c", tint_kuat=0.5), bevel=0), 0.0)
    for k in range(30):
        x = -280 + k * 19 + rr.uniform(-4, 4)
        kelapa(f"kelapa{k}", (x, -95 + rr.uniform(-6, 6), 1.5), tinggi=rr.uniform(9, 14), condong=rr.uniform(0.1, 0.3), arah=rr.uniform(0, 6.28))
    for k in range(8):                                        # bukit dekat (tempat kamera 4a/4f) — kelapa LD
        kelapa(f"kelapa_bukit{k}", (-235 + rr.uniform(-25, 25), -195 + rr.uniform(-6, 6), 38), tinggi=rr.uniform(10, 13), condong=0.25, arah=rr.uniform(0, 6.28))
    G(sphere("bukit_kamera", 1.0, (-260, -300, -40), mat_textured("bukit_hijau_m", "#4a7a3a", "#3a5a2a", "cloth", 0.05), scale=(160, 120, 80), seg=40), 0.0)
    # deretan kapal perang
    K = [kapal_perang(f"kapal{k}", (x, 0, 0.0)) for k, x in enumerate(KAPAL_X)]
    # 4b: pelaut berseragam putih di geladak kapal 2, bendera dinaikkan
    a_b, b_b, _ = RANGE["4b"]
    k2 = K[2]; zd = k2["zd"]
    kunci(k2["bendera"], "location", [(1, (-80 * 0.47, 0, zd + 1.0)), (a_b, (-80 * 0.47, 0, zd + 1.0)), (b_b, (-80 * 0.47, 0, zd + 5.4))])
    for k in range(7):
        P = T(f"Pelaut{k}", (0, 0, 0), math.pi, kulit=rr.choice(("#e0b898", "#d8a880", "#b8865e")), baju="#f2f0ea", celana="#f2f0ea",
              sepatu="#1a1a1a", rambut="#2a2420", tinggi=0.95)
        P["root"].parent = k2["root"]; P["root"].location = (-35.4 + k * 0.72, -3.9, zd)
        G(cyl(f"Pelaut{k}_topi", 0.2, 0.14, (0, 0, 0.32), mat("topi_pelaut", "#f8f6f0", rough=0.6), parent=P["head"], seg=20), 0.002)
        if k in (1, 5):
            ember = cyl(f"ember{k}", 0.12, 0.25, (0, 0, 0), mat("ember_seng", "#9aa0a4", metal=0.6), r2=0.1, seg=14)
            scn.frame_set(a_b); bpy.context.view_layer.update(); pegang(P, "R", ember)
        else:
            pose(P, a_b + 10, dur=12, shR=(0.0, 0.1, 0), elR=1.9, shL=(0, -0.1, 0))   # hormat
    # 4c: titik-titik pesawat di atas pegunungan + pesawat torpedo turun rendah menuju kapal 2
    a_c, b_c, _ = RANGE["4c"]; a_e, b_e, _ = RANGE["4e"]; a_f, b_f, _ = RANGE["4f"]
    gel = []
    for k in range(40):
        p = pesawat_jp(f"jauh{k}", s=3.0)
        x0, y0, z0 = rr.uniform(-1500, 1500), rr.uniform(2200, 3200), rr.uniform(1000, 1500)
        kunci(p["root"], "location", [(a_c - 30, (x0, y0, z0)), (b_f, (x0 * 0.4, y0 - 2800, z0 * 0.6))], "LINEAR")
        p["root"].rotation_euler = (0, 0, -math.pi / 2)
        tampak_shot(p["root"], ["4c", "4e", "4f"])
    TP = pesawat_jp("torpedo1", s=1.0)
    TP["root"].rotation_euler = (0, 0, -math.pi / 2)             # datang dari utara (pegunungan), menghadap −Y
    f_lepas = a_c + int((b_c - a_c) * 0.75)
    kunci(TP["root"], "location", [(a_c, (-10, 900, 220)), (a_c + int((b_c - a_c) * 0.45), (-10, 260, 12)), (f_lepas, (-10, 110, 10)),
                                   (b_c + 40, (-14, -200, 60))])
    tampak_shot(TP["root"], ["4c"])
    # 4e: torpedo menghantam kapal 2 — kolom air, ledakan, asap, kapal miring
    f_hit = a_e + 12
    air = mat("kolom_air", "#e8f0f0", rough=0.3)
    for k in range(26):
        o = sphere(f"kolom_air{k}", rr.uniform(1.5, 3.0), (-10 + rr.uniform(-4, 4), 6.0, 0), air, seg=12)
        o = PK._lumpy(o, kuat=0.3, skala=0.5, seed=k)
        top = rr.uniform(10, 34)
        kunci(o, "location", [(f_hit, (o.location.x, 6.0, 0.5)), (f_hit + 18, (o.location.x + rr.uniform(-3, 3), 6.0 + rr.uniform(-2, 2), top)),
                              (f_hit + 50, (o.location.x + rr.uniform(-4, 4), 7.0, top * 0.4))])
        kunci(o, "scale", [(f_hit, (0.3,) * 3), (f_hit + 18, (1.2,) * 3), (f_hit + 50, (0.2,) * 3)])
        tampak(o, 1, False); tampak(o, f_hit, True); tampak(o, f_hit + 52, False)
    PK.ledakan("ledak_k2", (-10, 5.5, 4.0), f_hit + 4, skala=2.2, seed=3, arah=(0, 1, 0.6), n_kaca=0, kaca=False, cincin=False, lampu_kuat=20000)
    for k, (x, sk) in enumerate(((-10, 4.5), (100, 3.5), (-120, 3.0), (210, 2.8))):
        f0 = f_hit + 10 if k == 0 else a_f - 20
        PK.asap_terus(f"asap_k{k}", (x, 0, 12), f0, b_f, tiap=4, skala=sk * 1.8, seed=k + 21, naik=22, lebar=6,
                      warna=("#1e1c1a", "#2e2a28", "#3a3632"), pijar=False, lembut=True, garis_asap=False)
        PK.api_sisa(f"api_k{k}", (x, 0, 9), f0, b_f, n=10, skala=2.5, seed=k + 5, lampu_kuat=8000)
    kunci(K[2]["root"], "rotation_euler", [(f_hit, (0, 0, 0)), (b_e + 10, (-0.08, 0, 0)), (b_f, (-0.16, 0, 0))])
    kunci(K[2]["root"], "location", [(f_hit, (-10, 0, 0)), (b_f, (-10, 0, -2.5))])
    # 4f: perahu penolong kecil
    for k in range(6):
        pb = LT.perahu_nelayan(f"penolong{k}", warna="#e8e4da", pita="#7a2a22", panjang=7.0, cadik=False)
        x0 = rr.uniform(-200, 200)
        kunci(pb["root"] if isinstance(pb, dict) else pb, "location", [(a_f, (x0, -30 - k * 6, 0.2)), (b_f, (x0 + rr.uniform(-10, 10), -14, 0.2))])
    # kamera
    cam("4a", (-230, -210, 60), (-20, 30, 8), 24, keys_loc=[(1.0, (-200, -220, 60))], keys_tgt=[(1.0, (10, 30, 8))], goyang=0.002)
    cam("4b", (-38, -15, zd + 5), (-46, 0, zd + 2.5), 35, keys_loc=[(1.0, (-40, -13, zd + 4.6))], goyang=0.002)
    cam("4c", (-30, -62, 3.0), (-10, 600, 120), 28, keys_tgt=[(0.45, (-10, 300, 30)), (0.8, (-10, 60, 10)), (1.0, (-14, -60, 20))], goyang=0.002)
    cam("4e", (-60, -55, 2.5), (-10, 2, 8), 28, keys_loc=[(1.0, (-58, -54, 2.6))], goyang=0.006)
    cam("4f", (-230, -210, 60), (0, 20, 18), 24, goyang=0.002)
