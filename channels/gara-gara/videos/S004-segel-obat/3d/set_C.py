"""Set C — toko obat Chicago 1982 (2a, 2b siang; 4b menjelang tutup). Satuan meter.

Lorong sepanjang Y (y 0…3): rak kiri x −0,75 (menghadap +X) berisi deretan botol putih bertutup merah (instance koleksi),
rak kanan x +0,75 (menghadap −X) berisi kotak & kaleng. Ujung lorong: meja kasir + mesin kasir mekanik, papan toko, kalender 1982.
2a: kamera dorong pelan ke deretan botol; satu botol di tengah sedikit lebih maju.
2b: tangan bermantel musim gugur (tanpa wajah) mengambil satu botol, memasukkannya ke keranjang kawat.
4b: lampu setengah mati; siluet abu-abu memunggungi kamera menaruh satu botol (bahu saja), lalu berjalan pergi. Tanpa tangan/botol terlihat.
"""
import math
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P
from tokoh import lihat, pose, jalan

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
RAK_X = 0.75
Y_RAK = 1.5                      # pusat rak (panjang 3,0 → y 0…3)
TINGKAT_BOTOL = (1, 2, 3)
SLOT_2B = -0.62                  # x lokal rak kiri botol 2b → y dunia 0,88
SLOT_4B = 0.31                   # x lokal botol yang ditaruh siluet 4b → y dunia 1,81
SLOT_MAJU = 0.0                  # botol "sedikit lebih maju" 2a (tingkat 2)
Y_LOK_BOTOL = -0.21 + 0.03       # baris depan (rak menghadap −Y lokal)


def x_slot(i): return -1.45 + i * 0.062


def isi_kiri(src):
    def isi(nama, z, root, r):
        zi = int(round((z - 0.011 - 0.16) / (1.5 / 4)))
        if zi in TINGKAT_BOTOL:
            for i in range(47):
                x = x_slot(i)
                for baris, dy in ((0, 0.0), (1, 0.065)):
                    if baris == 0 and zi == 2 and (abs(x - SLOT_2B) < 0.02 or abs(x - SLOT_4B) < 0.02): continue
                    maju = -0.012 if (baris == 0 and zi == 2 and abs(x - SLOT_MAJU) < 0.02) else 0.0
                    P.instance(f"{nama}_b", src, (x + r.uniform(-0.003, 0.003), Y_LOK_BOTOL + dy + maju, z), rotz=-math.pi / 2 + r.uniform(-0.25, 0.25),
                               parent=root)
        else:
            kotak(nama, z, root, r)
    return isi


def kotak(nama, z, root, r, warna=("#c8a24a", "#4a6fa8", "#b0423a", "#5b8a5a", "#e2d6b8")):
    x = -1.42
    while x < 1.4:
        w = r.choice((0.1, 0.12, 0.14)); h = r.choice((0.12, 0.16, 0.2)); c = r.choice(warna)
        G(box(f"{nama}_kt", (w, 0.08, h), (x + w / 2, -0.21 + 0.05, z + h / 2), P.M("kt82_" + c, c, rough=0.6), parent=root, bevel=0.004), 0.003)
        bidang(f"{nama}_pita", w * 0.9, h * 0.22, (x + w / 2, -0.21 + 0.0095, z + h * 0.55), P.M("pita82", "#f4efe2", rough=0.6), parent=root)
        x += w + 0.012


def isi_kanan(nama, z, root, r):
    if r.random() < 0.5:
        kotak(nama, z, root, r, warna=("#d8c27a", "#7a9ac8", "#c86a4a", "#e8e0c8", "#6a8a6a"))
    else:
        x = -1.42
        while x < 1.4:
            c = r.choice(("#b8323a", "#d8b04a", "#3a6aa8", "#e8e4d8"))
            G(cyl(f"{nama}_klg", 0.04, 0.11, (x + 0.045, -0.21 + 0.06, z + 0.055), P.M("kaleng_" + c, c, rough=0.35, metal=0.4), parent=root, seg=16), 0.003)
            x += 0.095


def bangun_dunia():
    L = Langit("#e8dcc0", "#e9dfc8", "#efe6d2", 0.5); OBJ["langit"] = L
    L.atur({"4b": ("#2a3242", "#2e3648", "#343c50", 0.25)})
    box("lantai", (5, 9, 0.02), (0, 1.5, -0.01), P.mat_catur("linoleum", "#e9e2cf", "#9c4a3a", 0.3, rough=0.3), bevel=0)
    dind = mat("dinding82", "#e6d8b4", rough=0.85)
    for x in (-1.25, 1.25): box("dinding", (0.05, 9, 3.0), (x, 1.5, 1.5), dind, bevel=0)
    box("dinding_blk", (5, 0.05, 3.0), (0, 4.4, 1.5), dind, bevel=0)
    box("plafon", (5, 9, 0.04), (0, 1.5, 2.8), mat("plafon82", "#efe7d4", rough=0.9), bevel=0)
    src = P.botol82_ringan()
    rk, zs = P.rak_toko("rak_kiri", (-RAK_X, Y_RAK, 0), math.pi / 2, panjang=3.0, tinggi=1.8, dalam=0.42, warna="#d9d4c6", isi=isi_kiri(src), seed=3)
    P.rak_toko("rak_kanan", (RAK_X, Y_RAK, 0), -math.pi / 2, panjang=3.0, tinggi=1.8, dalam=0.42, warna="#d9d4c6", isi=isi_kanan, seed=8)
    OBJ["rak"] = rk; OBJ["src"] = src; OBJ["z2"] = zs[2] + 0.011
    for o in bpy.data.objects:                                         # papan rak kayu (gaya 80-an)
        if o.name.startswith("rak_k") and "_papan" in o.name: o.data.materials[0] = mat_textured("kayu_rak", "#9a6e44", "#7e5634", "wood", 4, rough=0.5)
    # papan lorong tergantung & papan toko di dinding ujung
    pl = mat_gambar("papan_lorong", tekstur("papan_lorong.png"), rough=0.6)
    bidang("papan_lorong", 0.85, 0.3, (0, 0.2, 2.25), pl)
    for sx in (-1, 1): rod("tali_papan", (sx * 0.38, 0.2, 2.4), (sx * 0.38, 0.2, 2.8), 0.004, mat("tali", "#3a3a3a"))
    pt = mat_gambar("papan_toko", tekstur("papan_toko.png"), emit=0.3, rough=0.5)
    bidang("papan_toko", 2.2, 0.43, (0, 4.37, 2.3), pt)
    bidang("kalender", 0.36, 0.48, (-0.75, 4.37, 1.55), mat_gambar("kalender_1982", tekstur("kalender_1982.png"), rough=0.8))
    G(box("meja_kasir", (1.3, 0.55, 0.95), (0.35, 3.75, 0.475), mat_textured("kayu_kasir", "#8a5e3a", "#6e4a2c", "wood", 3, rough=0.5), bevel=0.02), 0.008)
    P.kasir_lama("kasir", (0.5, 3.75, 0.95), math.pi)
    # pintu kaca di dinding kanan dekat kamera (cahaya luar)
    box("pintu_kaca", (0.02, 1.0, 2.1), (1.23, -0.6, 1.05), mat("kaca_luar", "#dfe9ef", emit="#e8f0f4", strength=1.2), bevel=0)
    # neon: 4 baris; 4b: dua terdekat ke kamera mati, sisanya redup
    neon_m = mat("neon82", "#ffffff", emit="#fff1d0", strength=5.0); OBJ["neon_m"] = neon_m
    em = neon_m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    per_shot(em, "default_value", {"2a": 5.0, "2b": 5.0, "4b": 2.2})
    mati = mat("neon_mati", "#d8d4c8", rough=0.4)
    for i, y in enumerate((-0.4, 0.8, 2.0, 3.2)):
        on = box(f"neon{i}", (0.25, 1.1, 0.04), (0, y, 2.76), neon_m, bevel=0)
        l = lampu(f"neon_l{i}", "AREA", 70, "#fff0cc", (0, y, 2.7), ukuran=0.9); arahkan(l, (0, y, 0))
        if i < 2:
            off = box(f"neon_off{i}", (0.25, 1.1, 0.04), (0, y, 2.759), mati, bevel=0)
            per_shot(off, "hide_render", {"4b": False}, True); per_shot(on, "hide_render", {"4b": True}, False)
            per_shot(l.data, "energy", {"4b": 0.0}, 70.0)
        else:
            per_shot(l.data, "energy", {"4b": 26.0}, 70.0)
    li = lampu("isi82", "AREA", 120, "#ffe8c0", (0.9, -1.6, 1.8), ukuran=2.5); arahkan(li, (-0.4, 1.0, 1.0))
    per_shot(li.data, "energy", {"4b": 18.0}, 120.0)
    lb = lampu("senja", "AREA", 0, "#6f86c8", (1.2, -0.6, 1.4), ukuran=1.2); arahkan(lb, (-0.6, 1.0, 1.0))
    per_shot(lb.data, "energy", {"4b": 40.0}, 0.0)


def pos_slot(x_lok):
    rk = OBJ["rak"]; bpy.context.view_layer.update()
    return rk.matrix_world @ Vector((x_lok, Y_LOK_BOTOL, OBJ["z2"]))


def botol_lepas(nama, loc):
    """Botol 1982 bukan-instance (bisa ditempel ke tangan)."""
    B = P.botol_obat(nama, loc, jenis="82")
    return B


def bangun_2b():
    a, b, _ = RANGE["2b"]
    bp = pos_slot(SLOT_2B)
    rak_b = botol_lepas("b2b_rak", tuple(bp)); rak_b["root"].rotation_euler.z = 0.0       # label (+X lokal) ke lorong
    # tangan kanan bermantel: jari ke −X (ke rak), telapak ke +Y (ke botol), jempol ke atas
    Tg = P.tangan("tgn2b", (0, 0, 0), kulit="#e8bf98", lengan="#7a5a3c", lengan_tekstur="cloth", r_lengan=0.05, jempol_y=-1)
    X, Z = Vector((-1, 0, 0)), Vector((0, -1, 0)); Tg["root"].rotation_euler = Matrix((X, Z.cross(X), Z)).transposed().to_euler()
    genggam = bp + Vector((0.035, -0.047, 0.034))                     # pusat telapak di sisi −Y botol, sedikit ke lorong
    akar = lambda p: tuple(Vector(p) - Tg["root"].rotation_euler.to_matrix() @ Vector((0.045, 0, 0)))
    f_ambil = K("2b", "dari")
    f_masuk = K("2b", "racun") - 6
    keranjang = Vector((-0.12, bp.y - 0.32, 0.55))
    P.gerak(Tg["root"], [(a, akar(genggam + Vector((0.5, -0.15, 0.08)))), (f_ambil - 4, akar(genggam + Vector((0.004, 0, 0.0)))),
                         (f_ambil + 6, akar(genggam)), (f_ambil + 16, akar(genggam + Vector((0.12, -0.02, 0.05)))),
                         (f_masuk, akar(keranjang + Vector((0.11, -0.03, 0.32)))), (f_masuk + 8, akar(keranjang + Vector((0.11, -0.03, 0.29)))),   # lengan di atas bibir keranjang (0,2), tidak menembus kawat
                         (b, akar(keranjang + Vector((0.3, -0.2, 0.35))))])
    P.jari_pose(Tg, a, (0.15, 0.15, 0.15, 0.15), dur=1, jempol=(0.0, 0.3, 0.0))
    P.jari_pose(Tg, f_ambil, (0.62, 0.68, 0.68, 0.62), dur=6, jempol=(0.1, 0.2, 0.15))
    P.jari_pose(Tg, f_masuk + 8, (0.15, 0.15, 0.15, 0.15), dur=6, jempol=(0.0, 0.3, 0.0))
    # botol di tangan (anak tangan, ditempel saat genggam), lalu botol di keranjang
    tg_b = botol_lepas("b2b_tgn", tuple(bp)); tg_b["root"].rotation_euler.z = 0.0
    scn.frame_set(f_ambil + 6); bpy.context.view_layer.update()
    mw = tg_b["root"].matrix_world.copy(); tg_b["root"].parent = Tg["root"]
    tg_b["root"].matrix_parent_inverse = Tg["root"].matrix_world.inverted(); tg_b["root"].matrix_world = mw
    Kr = P.keranjang_kawat("keranjang82", tuple(keranjang - Vector((0, 0, 0.0))), rotz=0.15)
    kb_b = botol_lepas("b2b_krj", tuple(keranjang + Vector((0.09, -0.03, 0.006)))); kb_b["root"].rotation_euler = (0.25, 0.3, 0.4)
    for ob, on, off in ((rak_b["root"], None, f_ambil + 6), (tg_b["root"], f_ambil + 6, f_masuk + 10), (kb_b["root"], f_masuk + 10, None)):
        k = [(1, (0.0001,) * 3 if on else (1,) * 3)]
        if on: k += [(on - 1, (0.0001,) * 3), (on, (1,) * 3)]
        if off: k += [(off - 1, (1,) * 3), (off, (0.0001,) * 3)]
        P.gerak(ob, k, "scale", interp="CONSTANT")
    # lengan kiri bermantel memegang keranjang dari atas (keluar bingkai)
    TgK = P.tangan("tgn2b_kiri", (0, 0, 0), kulit="#e8bf98", lengan="#7a5a3c", lengan_tekstur="cloth", r_lengan=0.05, jempol_y=1)
    X2, Z2 = Vector((0, 0.25, -0.97)).normalized(), Vector((1, 0, 0)); TgK["root"].rotation_euler = Matrix((X2, Z2.cross(X2), Z2)).transposed().to_euler()
    TgK["root"].location = keranjang + Vector((-0.02, 0, 0.33)) - TgK["root"].rotation_euler.to_matrix() @ Vector((0.07, 0, 0))
    P.jari_pose(TgK, 1, (0.9, 0.95, 0.95, 0.9), dur=1, jempol=(0.3, 0.6, 0.5))
    for o in (Tg["root"], TgK["root"], Kr, tg_b["root"], kb_b["root"], rak_b["root"]): U.tampak_shot(o, ["2b"])
    OBJ["bp"] = bp; OBJ["keranjang"] = keranjang


def bangun_4b():
    a, b, _ = RANGE["4b"]
    bp = pos_slot(SLOT_4B)
    # botol tempat siluet menaruh: tersembunyi sampai ditaruh (tertutup badan siluet dari kamera)
    taruh = botol_lepas("b4b_rak", tuple(bp)); taruh["root"].rotation_euler.z = 0.0
    abu = "#a4a8b0"
    S = T("Siluet", (-0.02, bp.y - 0.26, 0), 3.93, kulit=abu, baju="#9a9ea6", celana="#8e929a", sepatu="#80848c", rambut="#969aa2",
          gaya_rambut="short", seed=77)
    f_taruh = K("4b", "lalu")
    pose(S, a + 4, dur=10, spine=(0.08, 0, 0), neck=(0.15, 0, 0))
    P.raih(S, "R", bp + Vector((0.06, 0, 0.1)), f_taruh - 14, dur=12, ujung=(0, 0, -0.06), overshoot=0)
    pose(S, f_taruh + 8, dur=12, shR=(0.0, 0.08, 0), elR=0.12, spine=(0, 0, 0), neck=(0, 0, 0))
    P.gerak(taruh["root"], [(1, (0.0001,) * 3), (f_taruh - 1, (0.0001,) * 3), (f_taruh, (1, 1, 1))], "scale", interp="CONSTANT")
    f_jalan = K("4b", "Dan tak") if False else f_taruh + 24
    p0 = Vector(S["root"].location); p1 = Vector((0.12, 3.2, 0))
    jalan(S, f_jalan, b + 30, tuple(p0), tuple(p1), langkah=9, rotz=math.pi + 0.05)
    for o in (S["root"], taruh["root"]): U.tampak_shot(o, ["4b"])
    OBJ["bp4"] = bp


def bangun():
    bangun_dunia()
    bangun_2b()
    bangun_4b()
    by = pos_slot(SLOT_MAJU)
    # 2a: lebar → sedang, dorong pelan di lorong ke deretan botol (rak kiri)
    cam("2a", (0.35, -1.5, 1.5), (-0.45, 1.2, 1.0), 28, keys_loc=[(1.0, (0.05, by.y - 0.85, 1.12))], keys_tgt=[(1.0, tuple(by + Vector((0, 0.05, 0.05))))])
    # 2b: dekat, 45 mm, sejajar rak (dari lorong, sedikit ke depan botol)
    bp = OBJ["bp"]
    kr = OBJ["keranjang"]                                              # kamera ikut turun ke keranjang kawat saat botol dimasukkan
    cam("2b", tuple(bp + Vector((0.42, -0.62, 0.12))), tuple(bp + Vector((0.0, 0.08, -0.06))), 45,
        keys_loc=[(0.5, tuple(bp + Vector((0.42, -0.62, 0.12)))), (0.82, tuple(kr + Vector((0.55, -0.5, 0.36))))],
        keys_tgt=[(0.5, tuple(bp + Vector((0.0, 0.08, -0.06)))), (0.82, tuple(kr + Vector((0.0, 0.0, 0.1))))])
    # 4b: lebar, 35 mm, dari ujung lorong, diam
    cam("4b", (0.3, -1.4, 1.55), (-0.15, 1.6, 1.0), 35)
