"""Set D — ruang pemantau tsunami Pasifik di Hawaii, 26 Des 2004 siang waktu setempat (4a, 4c, 4d). Satuan meter.

Ruang kerja era 2000-an (generik, tanpa logo lembaga): meja panjang di dinding belakang (y 1,75) dengan dua monitor tabung, telepon
dan map daftar kontak; perekam seismograf kertas di meja samping kiri; peta Pasifik bertitik sensor di dinding; TV kecil di rak sudut
kanan; jendela siang dengan pohon palem. Petugas hanya dari belakang/samping.
4a jarum seismograf melonjak, petugas berdiri menatapnya · 4c petugas memegang gagang telepon, daftar kontak terbuka: halaman
Pasifik penuh, halaman "Indian Ocean" kosong (penyiratan "tidak ada jalur resmi", bukan benda bersumber) · 4d TV menyala: siaran
berita berupa peta (tanpa gambar korban), petugas menoleh, gagang telepon turun pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
from tokoh import lihat, pose, ekspresi

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3)
OBJ = {}
MEJA_Y, MEJA_Z = 1.75, 0.78
SEIS = Vector((-1.75, 1.35, 0.82))                       # pusat alat seismograf (atas meja samping)
TVP = Vector((1.95, 1.95, 1.62))


def bahan_geser(nama, gambar, skala_u=0.4):
    """Bahan kertas dengan jendela UV yang bisa digeser (kertas perekam berjalan). Kembalikan (material, input Location mapping)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); tx = N.new("ShaderNodeTexImage")
    tx.image = bpy.data.images.load(tekstur(gambar)); tx.extension = "EXTEND"
    mp.inputs["Scale"].default_value = (skala_u, 1, 1)
    L.new(tc.outputs["UV"], mp.inputs["Vector"]); L.new(mp.outputs["Vector"], tx.inputs["Vector"]); L.new(tx.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.8
    return m, mp.inputs["Location"]


def seismograf():
    a, b, _ = RANGE["4a"]
    root = empty("seismograf", tuple(SEIS))
    krem = mat("alat_krem", "#d9d2c0", rough=0.5); gelap = mat("alat_gelap", "#3a3a40", rough=0.4)
    G(box("seis_badan", (0.74, 0.44, 0.12), (0, 0, 0.06), krem, parent=root, bevel=0.012), 0.006)
    for x in (-0.33, 0.33): G(cyl("seis_rol", 0.03, 0.3, (x, -0.02, 0.135), gelap, rot=(math.pi / 2, 0, 0), parent=root, seg=16), 0.004)
    m, loc = bahan_geser("kertas_seismo", "seismogram.png", 0.4)
    bidang("seis_kertas", 0.62, 0.27, (0, -0.02, 0.1215), m, rot=(-math.pi / 2, 0, 0), parent=root)
    f_lonjak = K("4a", "ketahuan.") - 8
    laju = (0.58 - 0.15) / (b - f_lonjak)
    for f, v in ((a, 0.15 - laju * (f_lonjak - a)), (b, 0.58)):
        loc.default_value = (v, 0, 0); loc.keyframe_insert("default_value", frame=f)
    for fc in m.node_tree.animation_data.action.fcurves:
        for k in fc.keyframe_points: k.interpolation = "LINEAR"
    # lengan jarum: poros di belakang kanan, ujung di tepi kanan kertas, berayun melintang kertas
    poros = empty("seis_poros", (0.3, 0.2, 0.15), root)
    G(rod("seis_lengan", (0, 0, 0), (0, -0.2, -0.02), 0.004, gelap, parent=poros), 0.002)
    sphere("seis_pena", 0.007, (0, -0.2, -0.024), mat("pena", "#c8241f", rough=0.4), seg=8, parent=poros)
    r = random.Random(6); keys = []
    for f in range(a, b + 1, 2):
        if f < f_lonjak: amp = 0.012
        else: amp = 0.34 * min(1, (f - f_lonjak) / 6) * math.exp(-(f - f_lonjak) / 150)
        keys.append((f, (0, 0, amp * math.sin(f * 1.9) * r.uniform(0.6, 1.0))))
    P.gerak(poros, keys, "rotation_euler", interp="LINEAR")
    for i, c in enumerate(("#2fa84f", "#e8b030", "#c8241f")):
        mm = mat("lampu_alat%d" % i, c, rough=0.3, emit=c, strength=2.0 if i == 0 else 0.0)
        sphere("seis_lampu", 0.012, (-0.3 + i * 0.05, -0.2, 0.125), mm, seg=10, parent=root)
        if i == 2: P.redup(mm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], [(1, 0.0), (f_lonjak, 0.0), (f_lonjak + 3, 8.0)])
    OBJ["f_lonjak"] = f_lonjak


def monitor_tabung(nama, loc, rotz, gambar, s=0.75):
    tv = P.tv_tabung(nama, loc, rotz, s=s, warna="#d9d2c0")
    m, em = P.mat_layar("layar_" + nama, gambar, 1.4)
    bidang(nama + "_gambar", tv["w"], tv["h"], (0, 0, 0), m, parent=tv["layar"])
    return tv, em


def telepon(loc):
    root = empty("telepon", loc)
    G(box("telepon_badan", (0.2, 0.22, 0.06), (0, 0, 0.03), mat("telepon", "#e2dccb", rough=0.5), rot=(0.2, 0, 0), parent=root, bevel=0.012), 0.004)
    for i in range(12):
        box("telepon_tombol", (0.022, 0.022, 0.006), (-0.03 + (i % 3) * 0.032, 0.05 - (i // 3) * 0.032, 0.062 + (0.05 - (i // 3) * 0.032) * 0.2), mat("tombol_tlp", "#6a6a70", rough=0.4),
            rot=(0.2, 0, 0), parent=root, bevel=0.003)
    return root


def gagang(nama):
    root = empty(nama, (0, 0, 0)); m = mat("telepon", "#e2dccb", rough=0.5)
    G(box(nama + "_batang", (0.04, 0.03, 0.2), (0, 0, 0), m, parent=root, bevel=0.012), 0.004)
    for z in (-0.09, 0.09): G(cyl(nama + "_ujung", 0.028, 0.035, (0, -0.02, z), m, rot=(math.pi / 2, 0, 0), parent=root, seg=14, bevel=0.006), 0.004)
    return root


def bangun_dunia():
    Langit("#cfe0ee", "#b8d0e6", "#9fc0de", 0.7)
    box("lantai", (6, 6, 0.1), (0, 0, -0.05), mat_textured("karpet", "#6a7a86", "#5c6c78", "cloth", 8, rough=0.95), bevel=0)
    dind = mat("dinding_kantor", "#dfe3df", rough=0.85)
    box("dinding_blk", (6, 0.1, 3.2), (0, 2.25, 1.6), dind, bevel=0)
    box("dinding_kiri", (0.1, 6, 3.2), (-2.6, 0, 1.6), dind, bevel=0); box("dinding_kanan", (0.1, 6, 3.2), (2.6, 0, 1.6), dind, bevel=0)
    box("plafon", (6, 6, 0.1), (0, 0, 3.0), mat("plafon", "#eeeeea", rough=0.9), bevel=0)
    box("lis", (6, 0.03, 0.12), (0, 2.19, 0.06), mat("lis", "#8a8f94", rough=0.6), bevel=0)
    # peta dinding
    bidang("peta_dinding", 2.2, 1.45, (-0.55, 2.19, 1.95), mat_gambar("peta_dinding", tekstur("peta_dinding.png"), rough=0.7))
    # jendela siang + palem di luar
    box("jendela_kusen", (1.0, 0.06, 1.3), (1.75, 2.2, 1.9), mat("kusen", "#f4f1ea", rough=0.5), bevel=0.01)
    box("jendela_kaca", (0.88, 0.02, 1.18), (1.75, 2.165, 1.9), mat("langit_luar", "#bfe2f6", emit="#cfeaff", strength=2.6), bevel=0)
    for x in (1.75,): box("jendela_palang", (0.03, 0.03, 1.18), (x, 2.15, 1.9), mat("kusen", "#f4f1ea", rough=0.5), bevel=0)
    box("jendela_palang2", (0.88, 0.03, 0.03), (1.75, 2.15, 1.9), mat("kusen", "#f4f1ea", rough=0.5), bevel=0)
    lj = lampu("cahaya_jendela", "AREA", 260, "#fff4e0", (1.75, 2.0, 1.9), ukuran=1.0); arahkan(lj, (0.3, 0.0, 0.9))
    for i, x in enumerate((-1.2, 0.9)):
        box("neon", (1.1, 0.25, 0.04), (x, 0.6, 2.93), mat("neon_kantor", "#ffffff", emit="#f4f8ff", strength=4.0), bevel=0)
        l = lampu(f"neon_l{i}", "AREA", 150, "#f2f6ff", (x, 0.6, 2.85), ukuran=1.0); arahkan(l, (x, 0.6, 0))
    lampu("isi_kantor", "AREA", 90, "#fff0dc", (0, -2.2, 2.2), ukuran=2.5)
    # meja panjang + isinya
    ky = mat_textured("meja_kantor", "#b89a72", "#a08660", "wood", 3, rough=0.5)
    G(box("meja", (3.0, 0.8, 0.05), (0.35, MEJA_Y, MEJA_Z - 0.025), ky, bevel=0.01), 0.008)
    for x in (-1.05, 1.75): G(box("meja_sisi", (0.05, 0.75, MEJA_Z - 0.05), (x, MEJA_Y, (MEJA_Z - 0.05) / 2), ky, bevel=0.005), 0.008)
    G(box("laci", (0.5, 0.7, 0.55), (1.45, MEJA_Y, 0.3), mat("laci", "#8a8f94", rough=0.5, metal=0.3), bevel=0.01), 0.008)
    monitor_tabung("mon1", (-0.6, MEJA_Y + 0.12, MEJA_Z), 0.25, "layar_seismo.png")
    monitor_tabung("mon2", (0.05, MEJA_Y + 0.15, MEJA_Z), 0.0, "layar_seismo.png")
    G(box("keyboard", (0.42, 0.15, 0.025), (-0.5, MEJA_Y - 0.25, MEJA_Z + 0.012), mat("keyboard", "#d9d2c0", rough=0.6), bevel=0.005), 0.004)
    telepon((1.15, MEJA_Y + 0.05, MEJA_Z))
    G(cyl("mug", 0.04, 0.09, (-0.05, MEJA_Y - 0.22, MEJA_Z + 0.045), mat("mug", "#2f6f8a", rough=0.4), seg=16), 0.004)
    r = random.Random(3)
    for i in range(4):
        G(box("kertas_meja", (0.21, 0.29, 0.003), (1.5 + r.uniform(-0.03, 0.03), MEJA_Y + 0.05 + r.uniform(-0.03, 0.03), MEJA_Z + 0.003 + i * 0.003), mat("kertas", "#f6f1e2", rough=0.8),
              rot=(0, 0, r.uniform(-0.3, 0.3)), bevel=0), 0.002)
    # map daftar kontak terbuka di depan petugas
    bk = Vector((0.6, MEJA_Y - 0.17, MEJA_Z)); OBJ["buku"] = bk
    G(box("map_sampul", (0.6, 0.4, 0.012), tuple(bk + Vector((0, 0, 0.006))), mat("map_sampul", "#2f4a6a", rough=0.6), bevel=0.004), 0.004)
    bidang("hal_pasifik", 0.27, 0.36, tuple(bk + Vector((-0.143, 0, 0.0135))), mat_gambar("kontak_pasifik", tekstur("kontak_pasifik.png"), rough=0.8), rot=(-math.pi / 2, 0, 0))
    bidang("hal_hindia", 0.27, 0.36, tuple(bk + Vector((0.143, 0, 0.0135))), mat_gambar("kontak_hindia", tekstur("kontak_hindia.png"), rough=0.8), rot=(-math.pi / 2, 0, 0))
    for i in range(3): G(torus("map_ring", 0.012, 0.003, tuple(bk + Vector((0, -0.11 + i * 0.11, 0.018))), mat("ring", "#c8c8c8", metal=0.9, rough=0.2), rot=(math.pi / 2, 0, 0), seg=16), 0.0015)
    # meja samping seismograf + rak arsip + tanaman + kursi
    G(box("meja_seis", (1.0, 0.7, 0.05), (SEIS.x, SEIS.y, SEIS.z - 0.025), ky, bevel=0.01), 0.008)
    for sx in (-0.42, 0.42):
        for sy in (-0.28, 0.28): G(box("kaki_seis", (0.05, 0.05, SEIS.z - 0.05), (SEIS.x + sx, SEIS.y + sy, (SEIS.z - 0.05) / 2), mat("kaki_logam", "#8a8f94", rough=0.4, metal=0.5), bevel=0.004), 0.006)
    G(box("lemari_arsip", (0.55, 0.6, 1.4), (-2.2, 0.2, 0.7), mat("laci", "#8a8f94", rough=0.5, metal=0.3), bevel=0.015), 0.01)
    for i in range(3): box("arsip_laci", (0.02, 0.5, 0.38), (-1.92, 0.2, 0.25 + i * 0.45), mat("laci_muka", "#9aa0a6", rough=0.5, metal=0.3), bevel=0.005)
    P.tanaman("tanaman", (2.2, 1.0, 0), s=0.9)
    G(box("kursi_duduk", (0.5, 0.5, 0.08), (-0.4, 0.75, 0.48), mat("kursi", "#3a4a6a", rough=0.8), bevel=0.02), 0.008)
    G(box("kursi_sandar", (0.5, 0.07, 0.5), (-0.4, 0.52, 0.82), mat("kursi", "#3a4a6a", rough=0.8), bevel=0.02), 0.008)
    G(cyl("kursi_kaki", 0.03, 0.44, (-0.4, 0.75, 0.22), mat("kaki_logam", "#8a8f94", rough=0.4, metal=0.5), seg=10), 0.006)
    # rak sudut + TV kecil
    G(box("rak_tv", (0.75, 0.5, 0.04), (TVP.x, TVP.y, TVP.z - 0.02), ky, bevel=0.008), 0.008)
    G(rod("rak_tv_siku", (TVP.x, 2.2, TVP.z - 0.4), (TVP.x, TVP.y - 0.15, TVP.z - 0.04), 0.015, mat("kaki_logam", "#8a8f94", rough=0.4, metal=0.5)), 0.005)
    tv = P.tv_tabung("tv_sudut", tuple(TVP), -0.5, s=0.85, warna="#2e2e33")
    m, em = P.mat_layar("layar_tv", "tv_berita.png", 0.0)
    bidang("tv_gambar", tv["w"], tv["h"], (0, 0, 0), m, parent=tv["layar"])
    lt = lampu("cahaya_tv", "POINT", 0.0, "#9fc0ff", tuple(TVP + Vector((-0.25, -0.45, 0.25))), ukuran=0.2)
    a, b, _ = RANGE["4d"]
    f_tv = a + 10
    P.redup(em, [(1, 0.0), (f_tv - 1, 0.0), (f_tv, 2.0), (f_tv + 2, 0.4), (f_tv + 5, 1.1)])
    for f, v in ((1, 0.0), (f_tv - 1, 0.0), (f_tv + 5, 30.0)):
        lt.data.energy = v; lt.data.keyframe_insert("energy", frame=f)
    OBJ["f_tv"] = f_tv
    # jam dinding
    G(cyl("jam_dinding", 0.17, 0.03, (1.0, 2.18, 2.55), mat("jam_putih", "#f6f3ea", rough=0.5), rot=(math.pi / 2, 0, 0), seg=28), 0.008)
    box("jam_jarum1", (0.012, 0.01, 0.12), (1.0, 2.16, 2.6), mat("jarum_jam", "#1b1b1e"), bevel=0); box("jam_jarum2", (0.09, 0.01, 0.012), (1.04, 2.16, 2.55), mat("jarum_jam", "#1b1b1e"), bevel=0)


def bangun_petugas():
    Pt = T("Petugas", (-0.97, 0.88, 0), -math.pi / 2 - 0.35, kulit="#c89a72", baju="#4a8f9a", celana="#6a6252", rambut="#3a2a1c", seed=41)
    OBJ["petugas"] = Pt
    # 4a: berdiri di samping seismograf, menatapnya; kaget kecil saat jarum melonjak
    a, b, _ = RANGE["4a"]
    lihat_seketika(Pt, a, yaw=0.0, pitch=0.3); ekspresi_seketika(Pt, a, "netral")
    f = OBJ["f_lonjak"]
    pose(Pt, f + 3, dur=8, spine=(0.18, 0, 0), shL=(-0.35, 0.15, 0), shR=(-0.35, 0.15, 0), elL=0.7, elR=0.7); ekspresi(Pt, f + 2, "kaget", dur=5)
    ekspresi(Pt, f + 40, "tegang", dur=10)
    # 4c: di meja, gagang telepon di telinga kanan, menunduk ke daftar kontak
    a, b, _ = RANGE["4c"]
    bk = OBJ["buku"]
    pindah(Pt, a, (bk.x - 0.05, MEJA_Y - 0.83, 0), math.pi)
    seketika(Pt, a, spine=(0.12, 0, 0), shR=(-1.3, 0.35, 0), elR=2.25, shL=(-0.75, 0.1, 0), elL=0.9); lihat_seketika(Pt, a, yaw=0.15, pitch=0.35)
    ekspresi_seketika(Pt, a, "tegang")
    scn.frame_set(a); bpy.context.view_layer.update()
    g = gagang("gagang"); pegang(Pt, "R", g, dz=0.0); U.tampak_shot(g, ["4c", "4d"])
    f_kosong = K("4c", "resmi")
    lihat(Pt, f_kosong - 6, yaw=0.3, pitch=0.4, dur=8)                       # mata ke halaman kosong
    # 4d: TV menyala → menoleh, gagang turun pelan
    a, b, _ = RANGE["4d"]
    f_tv = OBJ["f_tv"]
    lihat(Pt, f_tv + 4, yaw=-1.05, pitch=-0.25, dur=10); ekspresi(Pt, f_tv + 8, "terpana", dur=8)
    pose(Pt, f_tv + 22, dur=26, overshoot=0, shR=(-0.35, 0.12, 0), elR=0.7)
    pose(Pt, f_tv + 10, dur=14, spine=(0.0, 0, -0.25))


def bangun():
    bangun_dunia(); seismograf(); bangun_petugas()
    bk = OBJ["buku"]
    # 4a: lebar → sedang, 35 mm, dorong ke seismograf (petugas dari belakang-samping di kanan)
    cam("4a", (0.9, -2.3, 1.6), (-1.1, 1.4, 1.2), 35, keys_loc=[(0.25, (0.9, -2.3, 1.6)), (1.0, (-0.25, -0.75, 1.7))],
        keys_tgt=[(0.25, (-1.1, 1.4, 1.2)), (1.0, tuple(SEIS + Vector((0.05, 0, 0.1))))])
    # 4c: dekat, 50 mm, dari atas bahu ke daftar kontak
    cam("4c", (bk.x + 0.78, MEJA_Y - 0.45, 1.5), tuple(bk + Vector((-0.06, 0.02, 0.05))), 35, keys_loc=[(1.0, (bk.x + 0.68, MEJA_Y - 0.42, 1.44))],
        keys_tgt=[(1.0, tuple(bk + Vector((0.02, 0.02, 0.02))))])
    # 4d: sedang, 40 mm, dari samping: petugas + TV sudut
    cam("4d", (0.6, -1.2, 1.5), (1.09, 1.3, 1.45), 28, keys_loc=[(0.35, (0.6, -1.2, 1.5)), (1.0, (1.1, 0.45, 1.55))],
        keys_tgt=[(0.35, (1.09, 1.3, 1.45)), (1.0, tuple(TVP + Vector((-0.05, 0, 0.22))))], keys_lens=[(0.35, 28), (1.0, 42)])
