"""Set B — pasar mingguan desa di Maharashtra, siang 1 Juli 2018 (3a–3d) dan pasar yang sama sore mendung, kosong (3e). Satuan meter.

Jalan tanah membujur ke +Y (lebar ±4 m, x −2…2); kios bambu beratap terpal di kiri (x −3) dan kanan (x +3), rumah bata berplester
di belakangnya, balai desa kecil di ujung jalan (y 30). Desa GENERIK, bukan rekonstruksi tempat nyata.
3a pedagang (kios kiri) membaca HP: gelembung peringatan tanpa teks terbaca · 3b warga di beberapa kios menunduk ke HP, layar menyala
satu per satu · 3c warga mengangkat kepala & menoleh ke ujung jalan (tidak serempak) · 3d lima pendatang membawa tas kain berjalan dari
ujung jalan; beberapa warga berdiri dan mulai berjalan ke arah mereka — JARAK TETAP ±10 m, tidak pernah bertemu (potong sebelum
apa pun) · 3e sore mendung: kios tertutup terpal, jalan sepi, satu tas kain tergeletak. TANPA kekerasan, tanpa karikatur
(storyboard.md "Aturan khusus").
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import alam as A
from tokoh import lihat, pose, jalan, ekspresi, putar

SELESAI = dict(bloom_kuat=0.25, bloom_ambang=1.6)
OBJ = {}; TKH = {}
SIANG = ("3a", "3b", "3c", "3d")
rr = random.Random(31)


def M_(n, c, **k): return mat(n, c, **k)


def kios(nama, loc, sisi, terpal="#2f6fb5", isi="sayur"):
    """Kios bambu: 4 tiang, atap terpal miring, meja dagangan menghadap jalan (sisi −1 = kios di kiri, menghadap +X)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, -sisi * math.pi / 2)    # depan kios (−Y lokal) menghadap jalan
    bb = mat_textured("bambu", "#c9b46a", "#a8944e", "wood", 8, rough=0.6)
    for x in (-1.1, 1.1):
        for y in (-0.7, 0.7): G(cyl(nama + "_tiang", 0.045, 2.35 if y < 0 else 2.0, (x, y, (2.35 if y < 0 else 2.0) / 2), bb, parent=root, seg=10), 0.008)
    tp = mat_textured("terpal_" + terpal, terpal, terpal, "cloth", 6, rough=0.85)
    G(box(nama + "_atap", (2.6, 1.8, 0.04), (0, 0, 2.2), tp, rot=(0.18, 0, 0), parent=root, bevel=0.01), 0.01)
    ky = mat_textured("kayu_kios", "#9a6e44", "#7e5634", "wood", 4, rough=0.7)
    G(box(nama + "_meja", (2.2, 0.8, 0.05), (0, -0.25, 0.72), ky, parent=root, bevel=0.01), 0.008)
    for x in (-1.0, 1.0):
        for y in (-0.55, 0.05): G(box(nama + "_kaki", (0.05, 0.05, 0.7), (x, y, 0.35), ky, parent=root, bevel=0.005), 0.005)
    warna = {"sayur": ("#4f9a3a", "#d8452a", "#7a3a8a", "#e8b030", "#5aa04a"), "buah": ("#e8b030", "#d86a2a", "#8ab03a", "#c8241f"),
             "karung": ("#d8c9a0",)}[isi]
    if isi == "karung":
        for i, x in enumerate((-0.7, 0.0, 0.7)):
            G(cyl(nama + "_karung", 0.26, 0.5, (x, -0.25, 0.99), M_("karung", "#d8c9a0", rough=0.95), r2=0.22, parent=root, seg=14), 0.006)
            sphere(nama + "_beras", 0.22, (x, -0.25, 1.22), M_("beras" + str(i % 2), ("#f2ead6", "#c99a5a")[i % 2], rough=0.9), scale=(1, 1, 0.35), parent=root, seg=12)
    else:
        for k in range(5):
            x = -0.85 + k * 0.42; c = warna[k % len(warna)]
            for j in range(7):
                sphere(nama + "_isi", 0.07, (x + rr.uniform(-0.12, 0.12), -0.25 + rr.uniform(-0.22, 0.22), 0.8 + rr.uniform(0, 0.08)),
                       M_("dagangan" + c, c, rough=0.6), seg=10, parent=root)
    G(box(nama + "_peti", (0.5, 0.4, 0.35), (0.7, 0.45, 0.18), ky, parent=root, bevel=0.01), 0.006)
    return root


def rumah(nama, loc, rotz=0.0, w=4.0, d=3.5, h=3.0, cat="#e6d6b0", pintu="#2f6f8a"):
    """Rumah bata berplester beratap datar dengan tembok pembatas atap; pintu & jendela berkusen warna."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rotz)
    pl = mat_textured("plester_" + cat, cat, cat, "cloth", 3, rough=0.9)
    G(box(nama + "_badan", (w, d, h), (0, 0, h / 2), pl, parent=root, bevel=0.03), 0.014)
    G(box(nama + "_pembatas", (w + 0.1, d + 0.1, 0.3), (0, 0, h + 0.15), pl, parent=root, bevel=0.02), 0.012)
    km = M_("kusen_" + pintu, pintu, rough=0.5)
    G(box(nama + "_pintu", (0.9, 0.06, 1.9), (-w * 0.2, -d / 2 - 0.02, 0.95), km, parent=root, bevel=0.01), 0.008)
    G(box(nama + "_jendela", (0.8, 0.06, 0.8), (w * 0.22, -d / 2 - 0.02, 1.7), M_("jendela_gelap", "#2a3238", rough=0.4), parent=root, bevel=0.01), 0.008)
    G(box(nama + "_kusen_j", (0.95, 0.04, 0.95), (w * 0.22, -d / 2 - 0.005, 1.7), km, parent=root, bevel=0.01), 0.006)
    box(nama + "_lis", (w + 0.02, 0.05, 0.25), (0, -d / 2 - 0.01, 0.12), M_("lis_bawah", "#8a7a62", rough=0.9), parent=root, bevel=0)
    return root


def sepeda(nama, loc, rotz=0.0):
    root = empty(nama, loc); root.rotation_euler = (0.12, 0, rotz)
    hit = mat("ban", "#1e1e20", rough=0.7); rk = mat("rangka_sepeda", "#2a2a30", rough=0.4, metal=0.4)
    for x in (-0.5, 0.5): G(torus(nama + "_roda", 0.3, 0.02, (x, 0, 0.32), hit, rot=(math.pi / 2, 0, 0), parent=root), 0.006)
    for a, b in (((-0.5, 0, 0.32), (-0.15, 0, 0.75)), ((-0.15, 0, 0.75), (0.35, 0, 0.75)), ((0.35, 0, 0.75), (0.5, 0, 0.32)), ((-0.15, 0, 0.75), (0.0, 0, 0.32)),
                 ((0.0, 0, 0.32), (-0.5, 0, 0.32)), ((0.35, 0, 0.75), (0.32, 0, 0.98)), ((-0.15, 0, 0.75), (-0.18, 0, 0.9))):
        G(rod(nama + "_rangka", a, b, 0.016, rk, parent=root), 0.005)
    G(rod(nama + "_setang", (0.32, -0.22, 0.98), (0.32, 0.22, 0.98), 0.014, hit, parent=root), 0.005)
    G(box(nama + "_sadel", (0.2, 0.1, 0.04), (-0.19, 0, 0.92), hit, parent=root, bevel=0.01), 0.005)
    return root


def balai(loc):
    root = empty("balai", loc)
    pl = mat_textured("plester_balai", "#efe4c8", "#e6d9b9", "cloth", 3, rough=0.9)
    G(box("balai_badan", (7, 4, 3.4), (0, 0, 1.7), pl, parent=root, bevel=0.03), 0.02)
    G(box("balai_atap", (7.6, 4.6, 0.3), (0, 0, 3.55), M_("atap_balai", "#b8664a", rough=0.8), parent=root, bevel=0.03), 0.02)
    for x in (-2.4, -0.8, 0.8, 2.4): G(cyl("balai_tiang", 0.16, 3.2, (x, -2.3, 1.6), pl, parent=root, seg=12), 0.012)
    G(box("balai_teras", (7.4, 1.2, 0.25), (0, -2.6, 0.12), M_("teras", "#a8a090", rough=0.9), parent=root, bevel=0.02), 0.012)
    G(box("balai_pintu", (1.2, 0.06, 2.2), (0, -2.02, 1.1), M_("kusen_#2f6f8a", "#2f6f8a", rough=0.5), parent=root, bevel=0.01), 0.008)
    return root


def bangun_dunia():
    L = Langit("#e8d2a8", "#bcd3e0", "#6f9cc8", 1.0); OBJ["langit"] = L
    L.atur({"3e": ("#bdb8ad", "#a9adb0", "#8a929b", 0.75)}, ("#e8d2a8", "#bcd3e0", "#6f9cc8", 1.0))
    mh = matahari("matahari", 4.2, "#ffe2b0", (math.radians(48), 0, math.radians(-35)), sudut=0.05)
    per_shot(mh.data, "energy", {"3e": 1.4}, 4.2)
    per_shot(mh.data, "color", {"3e": tuple(lin("#c8ccd2"))}, tuple(lin("#ffe2b0")))
    isi = lampu("isi_langit", "AREA", 1200, "#cfe0f0", (0, 8, 25), ukuran=40); arahkan(isi, (0, 8, 0))
    per_shot(isi.data, "energy", {"3e": 2600}, 1200.0)
    tanah = mat_textured("tanah", "#c9a77a", "#b08e62", "cloth", 1.2, rough=0.95)
    G(box("tanah", (80, 90, 0.2), (0, 15, -0.1), tanah, bevel=0))
    jl = mat_textured("jalan_tanah", "#b9946a", "#a3805a", "cloth", 2.0, rough=0.98)
    box("jalan", (4.2, 60, 0.02), (0, 15, 0.005), jl, bevel=0)
    for k in range(40):                                                        # kerikil & jejak
        sphere("kerikil", rr.uniform(0.03, 0.07), (rr.uniform(-2, 2), rr.uniform(-4, 30), 0.0), M_("kerikil", "#8a7a62", rough=0.9),
               scale=(1, 1, 0.5), seg=8)
    # kios kiri & kanan
    jenis = ["sayur", "buah", "karung", "sayur", "buah", "sayur"]
    terpal = ["#2f6fb5", "#d86a2a", "#3f8a5a", "#c8382c", "#2f6fb5", "#e8b030"]
    OBJ["kios"] = []
    for i, y in enumerate((1.0, 4.0, 7.0, 10.0, 13.0, 16.0)):
        for sisi in (-1, 1):
            j = (i * 2 + (sisi > 0)) % 6
            OBJ["kios"].append(kios(f"kios{i}{'L' if sisi < 0 else 'R'}", (sisi * 3.3, y, 0), sisi, terpal[j], jenis[j]))
    # rumah di belakang kios + deret jauh
    warna = ["#e6d6b0", "#b8cfe0", "#f0dcc0", "#d8e2c8", "#e8c8b0", "#c8d8e8"]
    pintu = ["#2f6f8a", "#8a3a2a", "#3f6a3a", "#5a4a8a"]
    for i, y in enumerate(range(-2, 30, 5)):
        for sisi in (-1, 1):
            rumah(f"rumah{i}{sisi}", (sisi * 7.5, y + 1, 0), rotz=-sisi * math.pi / 2, w=4.4, d=3.6, h=rr.uniform(2.8, 3.6),
                  cat=warna[(i + (sisi > 0) * 3) % 6], pintu=pintu[(i + sisi) % 4])
    balai((0, 33, 0))
    for i, (x, y, s) in enumerate(((-5.2, 2.5, 1.5), (5.6, 8.5, 1.7), (-5.4, 14.0, 1.6), (5.2, 20.0, 1.5), (-4.8, 24.5, 1.4),
                                     (6.0, 27.0, 1.6), (-9.5, 30.0, 1.8), (9.0, 32.0, 1.8))):
        A.pohon(f"nimba{i}", (x, y, 0), s=s, seed=i + 3)
    for i, (x, y) in enumerate(((-1.75, 0.6), (1.8, 1.9), (-1.8, 4.9), (1.85, 7.0))):          # pedagang lesehan: kain + dagangan
        box(f"kain{i}", (1.0, 1.2, 0.01), (x, y, 0.012), mat_textured("kain_lesehan" + str(i % 2), ("#c8382c", "#2f6fb5")[i % 2], "#8a2a22", "cloth", 7, rough=0.95), bevel=0)
        for j in range(10):
            c = ("#4f9a3a", "#d8452a", "#e8b030", "#7a3a8a")[(i + j) % 4]
            sphere(f"lesehan{i}", 0.08, (x + rr.uniform(-0.4, 0.4), y + rr.uniform(-0.5, 0.5), 0.06), M_("dagangan" + c, c, rough=0.6), seg=10)
    P.motor("motor1", (1.75, 4.25, 0), rotz=math.pi / 2 + 0.1, warna="#c8382c")
    P.motor("motor2", (-1.7, 11.5, 0), rotz=-math.pi / 2 + 0.2, warna="#2a2a30")
    P.motor("motor3", (1.7, 18.0, 0), rotz=math.pi / 2, warna="#2a62b5")
    sepeda("sepeda1", (-1.8, 2.2, 0), rotz=math.pi / 2 - 0.2)
    sepeda("sepeda2", (1.9, 14.6, 0), rotz=math.pi / 2 + 0.3)
    for i in range(4):                                                        # tumpukan karung & keranjang di tepi jalan
        G(cyl(f"keranjang{i}", 0.25, 0.3, ((-1.9 if i % 2 else 1.95), 3.0 + i * 3.4, 0.15), mat_textured("anyaman", "#c8a868", "#a8884e", "cloth", 9, rough=0.9),
              r2=0.3, seg=16), 0.008)
    # 3e: terpal penutup kios + tas kain tergeletak di jalan
    tutup = []
    for k in OBJ["kios"]:
        t = G(box(k.name + "_tutup", (2.5, 1.0, 0.9), (0, -0.25, 1.15), mat_textured("terpal_tutup", "#7f93a8", "#6f8398", "cloth", 6, rough=0.9),
                  parent=k, bevel=0.08), 0.008)
        tutup.append(t)
    for t in tutup: tampak_shot(t, ["3e"])
    tas = empty("tas_kain", (0.4, 9.0, 0.0)); tas.rotation_euler = (0.32, 0, 0.6)          # tas kain berdiri, agak rebah
    kt = mat_textured("kain_tas", "#b8a07a", "#9a845e", "cloth", 8, rough=0.95)
    G(box("tas_badan", (0.4, 0.16, 0.36), (0, 0, 0.2), kt, parent=tas, bevel=0.05), 0.008)
    G(box("tas_lipat", (0.41, 0.17, 0.05), (0, 0, 0.36), mat_textured("kain_tas2", "#9a845e", "#8a744e", "cloth", 8, rough=0.95), parent=tas, bevel=0.02), 0.005)
    for sx in (-0.09, 0.09):
        G(torus("tas_tali", 0.1, 0.012, (sx, 0, 0.4), mat("tali_tas", "#6a5432", rough=0.9), rot=(math.pi / 2, 0, 0), parent=tas), 0.004)
    tampak_shot(tas, ["3e"])
    OBJ["tas"] = tas


def pegang_hp(Q, gambar, f, kuat=1.1, tinggi=1.0, maju=0.5):
    """HP di tangan kiri tokoh `Q`, setinggi dada di depan badan, layar menghadap mata. Kembalikan (H, layar_multi)."""
    scn.frame_set(f); bpy.context.view_layer.update()
    r = Q["root"]; fw = r.matrix_world.to_3x3() @ Vector((0, -1, 0)); kiri = r.matrix_world.to_3x3() @ Vector((-1, 0, 0))
    pos = r.matrix_world.translation + fw * maju + kiri * 0.06 + Vector((0, 0, tinggi))
    mata = r.matrix_world.translation + Vector((0, 0, 1.3)) + fw * 0.12
    H = P.hp(Q["name"] + "_hp", loc=tuple(pos)); bpy.context.view_layer.update()
    P.hadapkan(H["root"], mata); bpy.context.view_layer.update()
    n = (mata - pos).normalized(); atas = H["root"].matrix_world.to_3x3() @ Vector((0, 0, 1))
    P.raih(Q, "L", pos - n * 0.06 - atas * 0.12, f, dur=1, ujung=(0, 0, -0.05), overshoot=0)
    P.tempel_tangan(Q, "L", H["root"], f + 3)
    Ly = P.layar_multi(Q["name"] + "_layar", H["w"], H["h"], (0, 0, 0), gambar, parent=H["layar"], kuat=kuat)
    tampak_shot(H["root"], SIANG)                                        # HP menempel lewat constraint, bukan anak tokoh
    return H, Ly


def bangun_tokoh():
    kulit = ["#8d5b3c", "#7a4a30", "#9c6a45", "#6e4430", "#8a5838", "#a0704a", "#74462e"]
    baju = ["#e8e2d0", "#3f6f9a", "#c8873a", "#6f8a5a", "#b84a4a", "#f2efe6", "#5a5a8a"]
    # pedagang kios kiri (3a) — berdiri di belakang meja kios1L, menghadap jalan (+X)
    TKH["pedagang"] = T("Pedagang", (-3.85, 3.7, 0), math.pi / 2, kulit=kulit[0], baju="#f2efe6", celana="#5a4a3a", rambut="#1b1b1b", kumis="#1b1b1b", seed=3)
    # warga di kios-kios & tepi jalan (3b–3d): (nama, loc, rz, perempuan?)
    data = [("Ibu", (-1.2, 6.7, 0), math.pi / 2 + 0.3, True), ("Pemuda1", (1.5, 5.9, 0), -math.pi / 2 - 0.2, False),
            ("Bapak", (-1.4, 9.6, 0), math.pi / 2, False), ("Pemuda2", (1.4, 10.2, 0), -math.pi / 2 + 0.3, False),
            ("Nenek", (-2.0, 3.0, 0), math.pi / 2 - 0.4, True)]
    TKH["warga"] = []
    for i, (nm, loc, rz, pr) in enumerate(data):
        Q = T(nm, loc, rz, kulit=kulit[(i + 1) % 7], baju=baju[(i + 2) % 7], celana="#3a3a44" if not pr else baju[(i + 4) % 7],
              rambut="#1b1b1b" if nm != "Nenek" else "#b8b4ac", seed=40 + i)
        if pr: P.hijab(Q, ("#c86f5a", "#8a6a9a")[i % 2])            # dupatta menutup kepala (bukan simbol mencolok)
        TKH["warga"].append(Q)
    # lima pendatang di ujung jalan (3d) — pakaian sederhana, tas kain di bahu; hanya dari jauh
    TKH["pendatang"] = []
    for i in range(5):
        Q = T(f"Pendatang{i}", (-1.2 + i * 0.6, 27.5 + (i % 2) * 0.7, 0), math.pi, kulit=kulit[(i + 3) % 7], baju=("#9a8a6a", "#6a6a5a", "#8a7a5a", "#5a6a6a", "#7a6a5a")[i],
              celana="#4a4238", rambut="#1b1b1b", seed=70 + i)
        G(sphere(f"tas_pdt{i}", 0.2, (0.22, 0.12, 0.25), mat_textured("kain_tas", "#b8a07a", "#9a845e", "cloth", 8, rough=0.95), scale=(0.8, 0.6, 1.1), parent=Q["spine"], seg=12), 0.006)
        TKH["pendatang"].append(Q)
    TKH["latar"] = []
    for i, (x, y, rz) in enumerate(((-1.45, 13.3, 1.4), (1.9, 13.4, -1.7), (-1.9, 15.6, 1.2), (1.9, 16.6, -1.4), (-0.9, 19.0, 3.0),
                                     (1.0, 18.4, 2.6), (-1.9, 8.5, 1.6), (1.9, 7.9, -1.5))):
        Q = T(f"Latar{i}", (x, y, 0), rz, kulit=kulit[i % 7], baju=baju[(i + 3) % 7], celana="#3a3a44", rambut="#1b1b1b", seed=90 + i)
        if i in (2, 5): P.hijab(Q, ("#d8a03a", "#5a8a7a")[i % 2])
        TKH["latar"].append(Q)
    for Q in [TKH["pedagang"]] + TKH["warga"] + TKH["pendatang"] + TKH["latar"]:
        tampak_shot(Q["root"], SIANG)
    # HP: pedagang + 4 warga (layar mati → menyala bergantian)
    OBJ["hp"] = {}
    H, Ly = pegang_hp(TKH["pedagang"], ["hp_mini_mati.png", "hp_hoaks_0.png"], F0 - 12, kuat=1.1)   # genggaman jadi sebelum frame pertama set
    OBJ["hp"]["pedagang"] = (H, Ly)
    for i, Q in enumerate(TKH["warga"][:4]):
        OBJ["hp"][Q["name"]] = pegang_hp(Q, ["hp_mini_mati.png", f"hp_hoaks_{i % 3}.png"], F0 - 12, kuat=1.2)


def menunduk(Q, f, pitch=0.5):
    pose(Q, f, dur=8, overshoot=0, neck=(pitch, 0, 0))


def bangun_shot():
    pd = TKH["pedagang"]; wg = TKH["warga"]; pdt = TKH["pendatang"]
    Hp, Lyp = OBJ["hp"]["pedagang"]
    # ---------- 3a: POV pedagang membaca HP (pesan peringatan, teks tak terbaca)
    a, b, _ = RANGE["3a"]
    P.tampil(Lyp, 1, 1)
    menunduk(pd, a - 1, 0.5); ekspresi_seketika(pd, a, "fokus")
    ekspresi(pd, K("3a", "penculik") - 2, "khawatir", dur=8, an=0.012)
    scn.frame_set(a); bpy.context.view_layer.update()
    # POV pedagang: kepalanya tepat di atas HP (menunduk) sehingga sudut bahu selalu terhalang → kepala disembunyikan di 3a saja (seperti 1b)
    obs = [pd["hidle"]] + list(pd["hidle"].children_recursive)
    for f, on in ((1, True), (a, False), (RANGE["3b"][0], True)):
        for o in obs: o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
    for o in obs: U._konstan(o, "hide_render")
    ctr = Hp["layar"].matrix_world.translation.copy()
    mata = pd["root"].matrix_world.translation + Vector((0.12, 0, 1.3))   # titik yang dihadapi layar (pegang_hp)
    loc0 = ctr + (mata - ctr) * 0.95
    cam("3a", tuple(loc0), tuple(ctr + Vector((0, 0, 0.01))), 46, keys_loc=[(1.0, tuple(ctr + (mata - ctr) * 0.88))], dof=(Hp["root"], 2.8), goyang=0.0025)
    # ---------- 3b: warga di beberapa kios menunduk ke HP; layar menyala satu per satu (grup ke grup)
    a, b, _ = RANGE["3b"]
    for i, Q in enumerate(wg[:4]):
        H, Ly = OBJ["hp"][Q["name"]]
        P.tampil(Ly, 0, 1); P.tampil(Ly, 1, a + 4 + i * 11)
        menunduk(Q, a - 1, 0.15); menunduk(Q, a + 6 + i * 11, 0.5)
        ekspresi(Q, a + 10 + i * 11, "fokus", dur=8)
    cam("3b", (0.7, 2.2, 1.0), (-0.5, 8.5, 1.15), 35, keys_loc=[(1.0, (0.2, 2.5, 1.35))], keys_tgt=[(1.0, (0.5, 8.8, 1.05))])
    # ---------- 3c: kepala terangkat, menoleh ke ujung jalan (+Y) tidak serempak
    a, b, _ = RANGE["3c"]
    for i, Q in enumerate(wg):
        rz = Q["root"].rotation_euler.z
        f = a + 4 + i * 6
        d = Vector((0, 28, 0)) - Q["root"].location
        target = P.arah_rz(d)
        selisih = (target - rz + math.pi) % (2 * math.pi) - math.pi
        lihat(Q, f, yaw=max(-1.2, min(1.2, selisih)), pitch=0.05, dur=10, mata_dulu=4)
        ekspresi(Q, f + 6, "khawatir", dur=8)
    lihat(pd, a + 8, yaw=0.9, pitch=0.05, dur=12)
    cam("3c", (0.2, 1.4, 1.05), (0.0, 12.0, 1.25), 38, keys_loc=[(1.0, (0.2, 1.6, 1.35))], dof=(wg[2]["head"], 6.0))
    # ---------- 3d: pendatang berjalan dari ujung jalan; beberapa warga berdiri & mulai melangkah — jarak tetap ±10 m
    a, b, _ = RANGE["3d"]
    for i, Q in enumerate(pdt):
        p0 = Q["root"].location.copy()
        P.rute(Q, a + 2 + i * 3, [tuple(p0), (p0.x, p0.y - 3.2, 0)], kec=0.75)
    for i, Q in enumerate(wg[:4]):
        p0 = Q["root"].location.copy()
        tuju = (p0.x * 0.4, p0.y + 2.2, 0)
        P.rute(Q, a + 40 + i * 9, [tuple(p0), tuju], kec=0.9)
    cam("3d", (0.5, 1.8, 0.95), (0.0, 22.0, 1.5), 30, goyang=0.0015)
    # ---------- 3e: sore mendung, pasar kosong, tas kain di jalan
    a, b, _ = RANGE["3e"]
    cam("3e", (1.2, 5.6, 0.95), (0.3, 9.0, 0.35), 35, keys_loc=[(1.0, (1.1, 5.9, 0.92))], dof=(OBJ["tas"], 4.0))


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
