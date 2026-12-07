"""Set H — meja telepon rumah 1930-an (6b terang · 6e gelap berasap tipis). Satuan meter (benda nyata, tanpa tokoh rig utuh).

Meja kayu di depan dinding bertapet; telepon piringan hitam (skala 1,6 agar terbaca), jam meja, buku catatan. Kabel kain dari telepon
turun ke lantai lalu ke kotak sambungan di dinding. 6b: jari memutar ke 1, lepas; satu denyut cahaya kuning "klik" berjalan
sepanjang kabel ke dinding (kamera mundur mengikuti). 6e: gelap, hanya cahaya bulan biru dari jendela; jari meraba penahan,
mundur dua lubang (0 → 9), lalu memutar 9 ("paling gampang diraba dalam gelap", klaim riset).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=1.0)
OBJ = {}
rr = random.Random(8)
TEL = Vector((0.0, 0.05, 0.785))


def asap_tipis():
    m = bpy.data.materials.new("asap_ruang"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); vol = N.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*lin("#a8b4c8"), 1); vol.inputs["Density"].default_value = 0.0
    L.new(vol.outputs[0], out.inputs["Volume"])
    box("asap_volume", (6, 6, 3.2), (0, 0, 1.6), m, bevel=0).visible_shadow = False
    per_shot(vol.inputs["Density"], "default_value", {"6e": 0.35}, 0.0)


def bangun():
    Langit("#2a2420", "#2a2420", "#1a1612", 0.4)
    G(box("lantai", (6, 6, 0.1), (0, 0, -0.05), mat_textured("lantai_papan", "#5a3a22", "#4a2e1a", "wood", 3, rough=0.55), bevel=0))
    tp = mat_textured("tapet_krem", "#c8b48a", "#b8a47a", "cloth", 16, rough=0.9)
    box("dinding", (6, 0.1, 3.2), (0, 0.7, 1.6), tp, bevel=0)
    box("dinding_kiri", (0.1, 6, 3.2), (-1.6, 0, 1.6), tp, bevel=0)
    box("plint", (6, 0.03, 0.15), (0, 0.64, 0.075), mat("kayu_putih", "#e4ddd0", rough=0.5), bevel=0)
    ky = mat_textured("kayu_mahoni", "#5a2e1a", "#4a2414", "wood", 3, rough=0.45)
    G(box("meja_atas", (1.1, 0.6, 0.04), (0, 0.1, 0.76), ky, bevel=0.01), 0.006)
    for sx in (-1, 1):
        for sy in (-1, 1): G(box("meja_kaki", (0.05, 0.05, 0.74), (sx * 0.5, 0.1 + sy * 0.25, 0.37), ky, bevel=0.005), 0.004)
    G(box("meja_laci", (1.0, 0.5, 0.12), (0, 0.1, 0.68), ky, bevel=0.01), 0.005)
    Tp = Z.telepon_piringan("tel", tuple(TEL), rotz=math.radians(-12), s=1.6); OBJ["tp"] = Tp
    # jam meja + buku catatan + pensil
    jm = empty("jam_meja", (0.36, 0.22, 0.78)); jm.rotation_euler = (0, 0, math.radians(-25))
    G(box("jam_meja_badan", (0.16, 0.07, 0.18), (0, 0, 0.09), ky, parent=jm, bevel=0.03), 0.004)
    cyl("jam_meja_muka", 0.055, 0.01, (0, -0.037, 0.1), mat("muka_jam", "#efe8d8", rough=0.4), rot=(math.pi / 2, 0, 0), parent=jm)
    pv = empty("jam_meja_jarum", (0, -0.044, 0.1), jm)
    box("jam_meja_jarum_b", (0.004, 0.003, 0.045), (0, 0, 0.02), mat("jarum_hitam", "#151515"), parent=pv, bevel=0)
    a, b, _ = RANGE["6b"]
    P.gerak(pv, [(a, (0, 0, 0)), (b, (0, -0.6, 0))], "rotation_euler")
    G(box("buku_catatan", (0.18, 0.24, 0.02), (-0.36, 0.0, 0.79), mat("sampul_buku", "#3a4a3a", rough=0.7), rot=(0, 0, 0.2), bevel=0.004), 0.003)
    G(cyl("pensil", 0.004, 0.16, (-0.3, -0.05, 0.805), mat("pensil_kuning", "#e8b83a"), rot=(0, math.pi / 2, 0.5), seg=6), 0.001)
    # kabel: dari belakang telepon → tepi meja → lantai → kotak sambungan di dinding (x 1,2)
    kb = mat("kabel_kain", "#3a2a1e", rough=0.8)
    bpy.context.view_layer.update()
    p0 = Tp["root"].matrix_world @ Vector((0.0, 0.12, 0.03))
    titik = [p0, Vector((0.28, 0.22, 0.79)), Vector((0.5, -0.1, 0.785)), Vector((0.565, -0.16, 0.75)), Vector((0.58, -0.17, 0.05)),
             Vector((0.85, -0.05, 0.015)), Vector((1.12, 0.55, 0.015)), Vector((1.2, 0.63, 0.2)), Vector((1.2, 0.63, 0.32))]
    for p_, q_ in zip(titik, titik[1:]): G(rod("kabel", tuple(p_), tuple(q_), 0.006, kb, seg=6), 0.0015)
    G(box("kotak_sambungan", (0.12, 0.05, 0.16), (1.2, 0.64, 0.38), mat("bakelit_coklat", "#4a2e1e", rough=0.35), bevel=0.015), 0.003)
    # cahaya: 6b lampu meja hangat + jendela siang; 6e bulan biru saja
    lm = lampu("lampu_meja", "AREA", 60, "#ffe2b8", (-0.6, -0.5, 1.5), ukuran=1.0); arahkan(lm, tuple(TEL))
    isi = lampu("isi", "AREA", 120, "#fff0d8", (0.3, -1.6, 2.2), ukuran=2.5); arahkan(isi, (0.2, 0.2, 0.6))
    bulan = lampu("bulan", "SPOT", 0, "#8fa8ff", (-1.4, -1.2, 1.9), ukuran=0.3); arahkan(bulan, tuple(TEL)); bulan.data.spot_size = 0.6
    per_shot(lm.data, "energy", {"6e": 0}, 60); per_shot(isi.data, "energy", {"6e": 4}, 120); per_shot(bulan.data, "energy", {"6e": 90}, 0)
    asap_tipis()
    # --- 6b: putar 1, lepas → denyut "klik" menyusuri kabel
    Tg = Z.tangan_piringan("tangan_6b", Tp, kulit="#e8bca0", lengan="#6a5a4a")
    P.jari_pose(Tg, a, (0.0, 0.85, 0.9, 0.92), dur=1, jempol=(0, 0, 0.6))
    f_klik = K("6b", "satu bunyi klik")
    f_mulai = max(a + 2, f_klik - 30)
    Z.jari_ke(Tg, Z.titik_lubang(Tp, "1", 0.0), a, angkat=0.06, mundur=0.05)
    selesai_ = Z.putar_dengan_jari(Tg, Tp, "1", f_mulai, durp=8, jeda=4, durb=10)
    Z.jari_ke(Tg, Z.titik_lubang(Tp, "1", 0.0), b, angkat=0.12, mundur=0.12)
    tampak_shot(Tg["root"], ["6b"])
    # denyut: bola emisi kuning bergerak menyusuri titik kabel, mulai saat piringan kembali
    dn, inp = Z.lampu_kecil("denyut", tuple(p0), warna="#ffd84a", kuat=0.0, r=0.04)
    Ld = lampu("denyut_L", "POINT", 0, "#ffd84a", (0, 0, 0), ukuran=0.05, parent=dn)
    panjang = [0.0]
    for p_, q_ in zip(titik, titik[1:]): panjang.append(panjang[-1] + (q_ - p_).length)
    f0d = selesai_ - 6; f1d = b - 4; nd = f1d - f0d                     # denyut memakai sisa shot penuh
    for k in range(0, nd + 1):
        u = k / nd * panjang[-1]
        j = max(i for i in range(len(panjang)) if panjang[i] <= u + 1e-9); j = min(j, len(titik) - 2)
        tt = (u - panjang[j]) / max(panjang[j + 1] - panjang[j], 1e-6)
        dn.location = titik[j].lerp(titik[j + 1], tt); dn.keyframe_insert("location", frame=f0d + k)
    P.kunci_nilai(inp, [(1, 0.0), (f0d - 1, 0.0), (f0d, 14.0), (f1d, 14.0), (f1d + 2, 0.0)], konstan=True)
    kunci(Ld.data, "energy", [(1, 0.0), (f0d - 1, 0.0), (f0d, 8.0), (f1d, 8.0), (f1d + 2, 0.0)], interp="CONSTANT")
    tampak_shot(dn, ["6b"])
    # --- 6e: meraba dalam gelap: penahan → 0 → 9, lalu putar 9
    a6, b6, _ = RANGE["6e"]
    Tg2 = Z.tangan_piringan("tangan_6e", Tp, kulit="#e8bca0", lengan="#3a3a44")
    P.jari_pose(Tg2, a6, (0.0, 0.85, 0.9, 0.92), dur=1, jempol=(0, 0, 0.6))
    bpy.context.view_layer.update()
    penahan = Tp["muka"].matrix_world @ Vector((0.058, -0.012, 0.0))
    Z.jari_ke(Tg2, penahan, a6, angkat=0.05, mundur=0.04)
    Z.jari_ke(Tg2, penahan, a6 + 12)
    Z.jari_ke(Tg2, penahan, a6 + 20)
    Z.jari_ke(Tg2, Z.titik_lubang(Tp, "0", 0.0), a6 + 32)
    Z.jari_ke(Tg2, Z.titik_lubang(Tp, "0", 0.0), a6 + 38)
    Z.jari_ke(Tg2, Z.titik_lubang(Tp, "9", 0.0), a6 + 50)
    f9 = max(a6 + 60, K("6e", "dalam gelap") - 4)
    Z.putar_dengan_jari(Tg2, Tp, "9", f9, durp=16, jeda=3, durb=14, datang=2)
    tampak_shot(Tg2["root"], ["6e"])
    # kamera
    bpy.context.view_layer.update()
    pm = Tp["muka"].matrix_world.translation
    # kamera mulai mundur saat piringan kembali (sebelum denyut), sudah lebar saat denyut menyusuri kabel; tidak menembus badan telepon
    u0 = max(0.1, min(0.8, (f0d - 16 - a) / (b - a))); u1 = min(0.97, (f0d + 10 - a) / (b - a))
    print("6b denyut", f0d, f1d, "u", round(u0, 2), round(u1, 2))
    cam("6b", tuple(pm + Vector((0.25, -0.38, 0.32))), tuple(pm + Vector((0.02, 0, 0.0))), 50,
        keys_loc=[(u0, tuple(pm + Vector((0.27, -0.42, 0.34)))), (u1, (0.54, -1.85, 1.3)), (1.0, (0.56, -1.9, 1.3))],
        keys_tgt=[(u0, tuple(pm + Vector((0.04, 0, 0.0)))), (u1, (0.52, 0.15, 0.5)), (1.0, (0.54, 0.15, 0.48))],
        keys_lens=[(u0, 50), (u1, 34), (1.0, 34)], goyang=0.0008)
    cam("6e", tuple(pm + Vector((-0.05, -0.42, 0.06))), tuple(pm + Vector((0.0, 0, 0.0))), 55, dof=(Tp["muka"], 4.0), goyang=0.0006)
