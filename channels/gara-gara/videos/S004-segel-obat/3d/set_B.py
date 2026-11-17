"""Set B — apotek/minimarket Indonesia siang (7a, 7b, akhir). Satuan meter.

Lorong sepanjang Y: rak obat kiri (x −0,7, menghadap +X) dan kanan (x +0,8, menghadap −X), kasir di ujung (y +4,5, buram).
"Kamu" berdiri di lorong menghadap rak kiri, keranjang hijau tergantung di tangan kiri.
Ganti tangan tanpa ganti induk: tiap kotak punya salinan di rak, di tangan, dan di keranjang; yang tampak diatur lewat skala (tampil_antara).
7a: ambil kotak (segel sobek) → angkat ke depan wajah → balik, lihat segelnya sobek → mengernyit.
7b: kembalikan kotak sobek ke rak → ambil kotak sebelahnya (segel utuh) → masukkan ke keranjang.
akhir: tahan keranjang berisi kotak bersegel utuh.
"""
import math
import bpy
from mathutils import Vector, Matrix
from umum import *
import umum as U
import pustaka as P
from tokoh import ekspresi, lihat, pose

SELESAI = dict(bloom_kuat=0.25, bloom_ambang=1.4)
OBJ, TKH = {}, {}
RAK_KIRI = Vector((-0.7, 0.5, 0.0))
TINGKAT = 2                       # tingkat rak kotak utama (z 0,91)
SLOT_SOBEK, SLOT_UTUH = -0.05, -0.175  # x lokal rak kiri → y dunia 0,45 dan 0,325
KAMU = Vector((-0.05, 0.3, 0.0))
ARAH_KAM = Vector((0.07, -0.33, 0.06))   # dari kotak (7a dekat) ke kamera
HADAP = -0.6                      # Kamu menghadap (−0,56, −0,83): serong ke lorong/kamera; tangan "L" (−X lokal) di sisi rak


def tampil_antara(ob, f_on=None, f_off=None):
    """Objek (skala 1) hanya tampak antara f_on dan f_off (None = sejak awal / sampai akhir)."""
    k = [(1, (0.0001,) * 3 if f_on else (1,) * 3)]
    if f_on: k += [(f_on - 1, (0.0001,) * 3), (f_on, (1,) * 3)]
    if f_off: k += [(f_off - 1, (1,) * 3), (f_off, (0.0001,) * 3)]
    P.gerak(ob, k, "scale", interp="CONSTANT")


def rak_isi(dilewati):
    def isi(nama, z, root, r):
        x = -1.5 + 0.075
        while x < 1.5 - 0.06:
            lewat = any(abs(x - s) < 0.05 for s in dilewati.get(round(z, 3), ()))
            if not lewat:
                v = r.randrange(5)
                b = P.kotak_obat3d(f"{nama}_k", (x + r.uniform(-0.004, 0.004), -0.21 + 0.035 / 2 + 0.008, z), v, parent=root,
                                   rotz=r.uniform(-0.03, 0.03), segel=None)
            x += 0.125
    return isi


def bangun_dunia():
    Langit("#e8eef0", "#eef3f5", "#f4f7f8", 0.6)
    lantai = P.mat_ubin("lantai_apotek", "#f2f2ee", "#ecece7", "#c9c9c2", 0.6, rough=0.18)
    box("lantai", (6, 12, 0.02), (0, 2, -0.01), lantai, bevel=0)
    dinding = mat("dinding_apotek", "#eef0ea", rough=0.85)
    box("dinding_ki", (0.05, 12, 3.2), (-1.4, 2, 1.6), dinding, bevel=0)
    box("dinding_ka", (0.05, 12, 3.2), (1.5, 2, 1.6), dinding, bevel=0)
    box("dinding_blk", (6, 0.05, 3.2), (0, 7.5, 1.6), dinding, bevel=0)
    box("plafon", (6, 12, 0.04), (0, 2, 3.0), mat("plafon", "#f6f6f2", rough=0.9), bevel=0)
    # neon plafon (panel menyala) + lampu area di baliknya
    neon = mat("neon_panel", "#ffffff", emit="#f2f7ff", strength=6.0)
    for y in (-1.0, 0.6, 2.2, 3.8, 5.4):
        box("neon", (0.3, 1.2, 0.03), (0.05, y, 2.97), neon, bevel=0)
        l = lampu("neon_l", "AREA", 90, "#eef4ff", (0.05, y, 2.9), ukuran=1.0); arahkan(l, (0.05, y, 0))
    # rak kiri (tokoh) & kanan
    zs_kiri = [round(0.16 + i * 1.5 / 4 + 0.011, 3) for i in range(5)]
    dil = {zs_kiri[TINGKAT]: (SLOT_SOBEK, SLOT_UTUH)}
    rk, zs = P.rak_toko("rak_kiri", tuple(RAK_KIRI), math.pi / 2, panjang=3.0, tinggi=1.8, dalam=0.42, warna="#f1f1ec",
                        isi=rak_isi(dil), seed=4)
    OBJ["rak_kiri"] = rk; OBJ["z_tingkat"] = zs[TINGKAT] + 0.011
    P.rak_toko("rak_kanan", (0.8, 0.9, 0), -math.pi / 2, panjang=3.0, tinggi=1.8, dalam=0.42, warna="#f1f1ec", isi=rak_isi({}), seed=9)
    # label harga Rupiah di tepi tingkat (ganti label 1982 bawaan rak)
    hrg = mat_gambar("harga_id", tekstur("harga_id.png"), rough=0.6)
    for o in list(bpy.data.objects):
        if o.name.startswith("rak_kiri_harga") or o.name.startswith("rak_kanan_harga"):
            o.data.materials[0] = hrg
    # papan "OBAT BEBAS" di atas rak kiri
    pp = mat_gambar("papan_apotek", tekstur("papan_apotek.png"), emit=0.4, rough=0.5)
    bidang("papan_obat", 1.6, 0.3, (-0.62, 0.5, 2.15), pp, rot=(0, 0, math.pi / 2))
    # kasir di ujung lorong (buram di latar)
    G(box("meja_kasir", (1.4, 0.6, 1.0), (0.4, 4.6, 0.5), mat("kasir", "#2f6d4f", rough=0.5), bevel=0.02), 0.01)
    G(box("mesin_kasir", (0.35, 0.3, 0.25), (0.6, 4.55, 1.12), mat("mesin_kasir", "#2b2b2e", rough=0.4), bevel=0.02), 0.008)
    box("layar_kasir", (0.25, 0.02, 0.16), (0.6, 4.39, 1.3), mat("layar_kasir", "#9fd8ff", emit="#9fd8ff", strength=2.0), bevel=0)
    for i in range(3):
        G(box("tumpuk_keranjang", (0.42, 0.28, 0.06), (-0.8, 3.6, 0.03 + i * 0.07), mat("keranjang_hijau2", "#2f9e4f", rough=0.45),
              bevel=0.01), 0.006)
    # kulkas minuman menyala di dinding kanan belakang
    G(box("kulkas", (0.5, 0.7, 1.9), (1.2, 3.2, 0.95), mat("kulkas", "#d9dde0", rough=0.4), bevel=0.02), 0.01)
    box("kulkas_kaca", (0.02, 0.6, 1.6), (0.94, 3.2, 1.0), mat("kulkas_kaca", "#d8f0ff", emit="#e4f6ff", strength=1.6), bevel=0)
    li = lampu("isi_toko", "AREA", 160, "#fff7ec", (1.2, -2.2, 2.0), ukuran=3.0); arahkan(li, (-0.3, 0.4, 1.0))


def kotak_hero():
    """Salinan kotak utama: sobek & utuh, masing-masing di rak / tangan / keranjang."""
    rk = OBJ["rak_kiri"]; z = OBJ["z_tingkat"]; y_lok = -0.21 + 0.035 / 2 + 0.008
    kb = {}
    for nm, x, seg in (("sobek", SLOT_SOBEK, "sobek"), ("utuh", SLOT_UTUH, "utuh")):
        kb[nm + "_rak"] = P.kotak_obat3d(f"kotak_{nm}_rak", (x, y_lok, z), 0, parent=rk, segel=seg)["root"]
        kb[nm + "_tgn"] = P.kotak_obat3d(f"kotak_{nm}_tgn", (x, y_lok, z), 0, parent=rk, segel=seg)["root"]
    kb["utuh_krj"] = P.kotak_obat3d("kotak_utuh_krj", (0, 0, 0), 0, segel="utuh")["root"]
    return kb


def bangun_tokoh_dan_aksi():
    a7, b7, _ = RANGE["7a"]; a8, b8, _ = RANGE["7b"]
    TKH["kamu"] = K_ = T("Kamu", tuple(KAMU), HADAP, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    maju = Vector((math.sin(HADAP), -math.cos(HADAP), 0))            # arah hadap tokoh (−Y lokal)
    kiri = Vector((-math.cos(HADAP), -math.sin(HADAP), 0))            # sisi tangan "L" (−X lokal di dunia) = sisi rak
    # keranjang di tangan "R" (sisi lorong): lengan turun, siku sedikit menekuk
    seketika(K_, F0, shR=(-0.1, 0.38, 0), elR=0.25, shL=(0.0, 0.1, 0), elL=0.15)
    scn.frame_set(F0); bpy.context.view_layer.update()
    hR = K_["handR"].matrix_world @ Vector((0, 0, -0.05))
    Kr = P.keranjang_hijau("keranjang", (0, 0, 0), rotz=HADAP + math.pi / 2)   # memanjang searah hadap
    Kr["root"].location = hR - Vector((0, 0, 0.33)); bpy.context.view_layer.update()
    P.tempel_tangan(K_, "R", Kr["root"], F0)
    OBJ["keranjang"] = Kr
    kb = kotak_hero(); OBJ["kb"] = kb
    bpy.context.view_layer.update()
    pos = {k: v.matrix_world.translation.copy() for k, v in kb.items() if k.endswith("_rak")}
    depan = lambda p: p + Vector((0.012, 0, 0.035))                   # titik genggam: tengah kotak (telapak menjepit kotak)
    # ---- 7a: ambil kotak sobek, angkat ke depan wajah, balik, lihat segel
    f_ambil = a7 + 6 + 14 + 8                                          # tangan sudah diam di kotak (raih tanpa overshoot)
    lihat(K_, a7 + 2, yaw=0.15, pitch=0.35, dur=10)
    pose(K_, a7 + 6 - 4, dur=10, overshoot=0, spine=(0.12, 0, 0.1))
    P.raih(K_, "L", depan(pos["sobek_rak"]), a7 + 6, dur=14, ujung=(0, 0, -0.06), overshoot=0)
    P.tempel_tangan(K_, "L", kb["sobek_tgn"], f_ambil); OBJ["tatap"] = KAMU + maju * 0.42 + kiri * 0.04 + Vector((0, 0, 0.82))
    tatap = KAMU + maju * 0.42 + kiri * 0.04 + Vector((0, 0, 0.82))   # depan perut (lengan pendek, kepala besar → menunduk)
    pose(K_, f_ambil + 2 - 4, dur=10, overshoot=0, spine=(0.02, 0, 0.05))
    P.raih(K_, "L", tatap, f_ambil + 2, dur=16, ujung=(0, 0, -0.06))
    lihat(K_, f_ambil + 10, yaw=0.0, pitch=0.5, dur=10)
    f_balik = K("7a", "memberitahumu")
    # kotak diputar di genggaman: muka depan & tepi atas (segel) menghadap kamera dekat (arah ARAH_KAM dari kotak)
    kt_ob = kb["sobek_tgn"]
    for f in (f_balik - 1,):
        scn.frame_set(f); bpy.context.view_layer.update()
        kt_ob.keyframe_insert("location", frame=f); kt_ob.keyframe_insert("rotation_euler", frame=f)
    OBJ["kotak_awal"] = (kt_ob.location.copy(), kt_ob.rotation_euler.copy())
    f_hadap = f_balik + 12
    scn.frame_set(f_hadap); bpy.context.view_layer.update()
    d = ARAH_KAM.normalized(); nf = (d + Vector((0, 0, 0.12))).normalized()   # muka depan kotak menghadap kamera, tegak
    Y = -nf; Z = (Vector((0, 0, 1)) - Y * Y.dot(Vector((0, 0, 1)))).normalized(); X = Y.cross(Z)
    hp = K_["handL"].matrix_world @ Vector((0, 0, -0.06))
    m = Matrix((X, Y, Z)).transposed().to_4x4()
    m.translation = hp + d * 0.1 + Vector((0, 0, 0.035)) - m.to_3x3() @ Vector((0, 0, 0.035))   # di depan kepalan (ke kamera), tidak tertelan tangan
    kt_ob.matrix_world = m
    kt_ob.keyframe_insert("location", frame=f_hadap); kt_ob.keyframe_insert("rotation_euler", frame=f_hadap)
    kt_ob.keyframe_insert("location", frame=a8 - 1); kt_ob.keyframe_insert("rotation_euler", frame=a8 - 1)   # tahan sampai akhir 7a (tanpa ini kotak pelan-pelan kembali masuk kepalan)
    f_lihat = K("7a", "pernah")
    ekspresi(K_, f_lihat, "tegang", dur=8)
    lihat(K_, f_lihat + 2, yaw=-0.05, pitch=0.55, dur=8)
    # ---- 7b: kembalikan kotak sobek → ambil kotak utuh → masuk keranjang
    lo, ro = OBJ["kotak_awal"]
    kt_ob.location = lo; kt_ob.rotation_euler = ro
    kt_ob.keyframe_insert("location", frame=a8 + 10); kt_ob.keyframe_insert("rotation_euler", frame=a8 + 10)
    pose(K_, a8 + 2 - 4, dur=10, overshoot=0, spine=(0.12, 0, 0.1))
    P.raih(K_, "L", depan(pos["sobek_rak"]), a8 + 2, dur=12, ujung=(0, 0, -0.06), overshoot=0)
    f_taruh = a8 + 2 + 12 + 1
    pose(K_, f_taruh + 3 - 4, dur=10, overshoot=0, spine=(0.12, 0, 0.1))
    P.raih(K_, "L", depan(pos["utuh_rak"]), f_taruh + 3, dur=9, ujung=(0, 0, -0.06), overshoot=0)
    f_ambil2 = f_taruh + 3 + 9 + 5
    P.tempel_tangan(K_, "L", kb["utuh_tgn"], f_ambil2)
    # keranjang diangkat ke depan badan (tangan "R"), tangan dikompensasi supaya keranjang tetap tegak
    pose(K_, f_ambil2 - 6, dur=12, shR=(-0.7, -0.3, 0), elR=1.2, handR=(1.9, 0, 0))
    scn.frame_set(f_ambil2 + 8); bpy.context.view_layer.update()
    isi_krj = Kr["root"].matrix_world @ Vector((0.02, 0, 0.12))
    pose(K_, f_ambil2 + 3 - 4, dur=10, overshoot=0, spine=(0.08, 0, -0.05))
    P.raih(K_, "L", isi_krj + Vector((0, 0, 0.12)), f_ambil2 + 3, dur=12, ujung=(0, 0, -0.06))
    f_masuk = f_ambil2 + 3 + 12
    ekspresi(K_, f_masuk, "netral", dur=10)
    lihat(K_, f_ambil2, yaw=-0.2, pitch=0.45, dur=10)
    pose(K_, f_masuk + 6, dur=14, shL=(0.0, 0.1, 0), elL=0.15, spine=(0, 0, 0))
    pose(K_, f_masuk + 10, dur=16, shR=(-0.1, 0.38, 0), elR=0.25, handR=(0, 0, 0))
    # kotak di keranjang: rebah di alas, menempel pada keranjang
    scn.frame_set(f_masuk); bpy.context.view_layer.update()
    kk = kb["utuh_krj"]; kk.parent = Kr["root"]; kk.matrix_parent_inverse = Matrix()
    kk.location = (0.03, -0.03, 0.028); kk.rotation_euler = (-math.pi / 2 + 0.25, 0, 0.3)   # rebah, muka & segel ke atas
    # ---- siapa tampak kapan (skala)
    tampil_antara(kb["sobek_rak"], None, f_ambil); tampil_antara(kb["sobek_tgn"], f_ambil, f_taruh)
    P.gerak(kb["sobek_rak"], [(f_taruh, (1, 1, 1))], "scale", interp="CONSTANT")
    tampil_antara(kb["utuh_rak"], None, f_ambil2); tampil_antara(kb["utuh_tgn"], f_ambil2, f_masuk); tampil_antara(kk, f_masuk, None)
    OBJ["f"] = dict(ambil=f_ambil, balik=f_balik, lihat=f_lihat, taruh=f_taruh, ambil2=f_ambil2, masuk=f_masuk)
    return maju, kiri


def bangun():
    bangun_dunia()
    maju, kiri = bangun_tokoh_dan_aksi()
    dada = KAMU + Vector((0, 0, 1.2))
    # 7a: dari lorong (depan-kanan tokoh), sedang → dekat ke kotak & wajah
    # dari lorong sisi rak: kotak di tangan "L" di latar depan, wajah menunduk di belakangnya
    scn.frame_set(OBJ["f"]["lihat"] + 10); bpy.context.view_layer.update()
    kt = OBJ["kb"]["sobek_tgn"].matrix_world @ Vector((0, 0, 0.035))     # pusat kotak di tangan saat segel dilihat
    wajah = KAMU + maju * 0.2 + Vector((0, 0, 1.25))
    tt = kt + (wajah - kt) * 0.1
    p0, p1 = Vector((0.15, -1.55, 1.42)), kt + ARAH_KAM.normalized() * 0.55
    cam("7a", tuple(p0), tuple(dada + Vector((-0.05, 0, 0.0))), 40,
        keys_loc=[(0.35, tuple(p0 + (p1 - p0) * 0.3)), (1.0, tuple(p1))],
        keys_tgt=[(0.35, tuple(dada + (tt - dada) * 0.4)), (1.0, tuple(tt))])
    # 7b: sedang, diam (rak + tokoh + keranjang)
    cam("7b", (0.75, -1.45, 1.3), (-0.25, 0.4, 0.95), 35)
    # akhir: keranjang berisi kotak bersegel utuh, diam
    bpy.context.view_layer.update()
    a, b, _ = RANGE["akhir"]; scn.frame_set(a)
    kr = OBJ["keranjang"]["root"].matrix_world.translation.copy()
    cam("akhir", tuple(kr + Vector((0.18, -0.36, 0.52))), tuple(kr + Vector((0.02, -0.02, 0.03))), 45, dof=(OBJ["kb"]["utuh_krj"], 2.8))
