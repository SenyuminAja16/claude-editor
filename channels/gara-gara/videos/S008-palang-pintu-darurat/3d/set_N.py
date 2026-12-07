"""Set N — belakang panggung & galeri atas, teater 1903 (3d percikan · 3e petugas gagal memadamkan). Satuan meter. Klaim 17.

Lantai panggung z 0 (x −7…7, y −1…8). Galeri/jembatan besi di z 8 (y −0,6…0,6) membentang sumbu X, rel lampu di tepinya.
Lampu sorot busur besar di (−1,5, −0,2, 8,35) menyorot ke panggung (0, 3, 0) — sinar biru terlihat lewat kabut tipis.
Border kain tipis (muslin) berlapis menggantung di y 1,0 / 2,4 / 3,8 (z 4,8…8,0); tali & karung pasir di sisi kiri (x −6).
3d: lampu berdesis, percikan jatuh ke tepi border pertama, nyala kecil merambat naik.
3e: dua petugas di sisi kiri lantai panggung memukul api dengan kain & menaburkan bubuk dari tabung (merek tak disebut);
api sudah di atas jangkauan (z 5–9), cahaya biru berganti jingga, asap mulai turun. Tanpa korban.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import teater as TT

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0)
OBJ = {}
rr = random.Random(317)
LAMPU = Vector((-1.5, 0.78, 7.55))
KENA = Vector((-1.0, 1.3, 6.85))                 # titik percikan mengenai tepi border pertama


def M_(n, c, **k):
    return P.M(n, c, **k)


def kabut():
    m = bpy.data.materials.new("kabut_panggung"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); vol = N.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*lin("#8a8a92"), 1)
    L.new(vol.outputs[0], out.inputs["Volume"])
    o = box("kabut_volume", (16, 12, 11), (0, 3, 5.5), m, bevel=0); o.visible_shadow = False
    a, b, _ = RANGE["3e"]
    kunci(vol.inputs["Density"], "default_value", [(1, 0.025), (RANGE["3d"][0], 0.025), (a, 0.03), (b, 0.09)])
    try:
        scn.eevee.volumetric_end = 30; scn.eevee.volumetric_tile_size = "4"
    except Exception: pass


def bangun_dunia():
    Langit("#0c0c12", "#0c0c12", "#08080c", 0.2)
    lp = mat_textured("lantai_panggung", "#5a3e26", "#4a321e", "wood", 3, rough=0.6)
    G(box("lantai", (16, 10, 0.2), (0, 3.5, -0.1), lp, bevel=0))
    hit = M_("besi_galeri", "#2a2826", metal=0.5, rough=0.5)
    kayu = mat_textured("kayu_galeri", "#4a3626", "#3a2a1c", "wood", 3, rough=0.7)
    # galeri: lantai papan + pagar + rangka atas
    G(box("galeri_lantai", (14, 1.2, 0.08), (0, 0, 8.0), kayu, bevel=0.01), 0.008)
    for x in range(-7, 8):
        G(rod("galeri_tiang", (x, 0.6, 8.0), (x, 0.6, 9.0), 0.025, hit), 0.003)
        G(rod("galeri_gantung", (x, 0.0, 8.0), (x, 0.0, 11.0), 0.03, hit), 0.003)
    G(rod("galeri_pagar", (-7, 0.6, 9.0), (7, 0.6, 9.0), 0.03, hit), 0.003)
    G(rod("rel_lampu", (-7, -0.45, 8.2), (7, -0.45, 8.2), 0.04, hit), 0.004)
    for y in (-0.6, 2.0, 4.5, 7.0):
        G(box("balok_atas", (15, 0.25, 0.35), (0, y, 11.0), kayu, bevel=0.02), 0.008)
    for x in (-6, -3, 0, 3, 6):
        G(box("balok_atas_x", (0.25, 9, 0.3), (x, 3.2, 11.3), kayu, bevel=0.02), 0.008)
    # tali & karung pasir (sisi kiri)
    tali = M_("tali", "#b89a6a", rough=0.9)
    for k in range(14):
        x = -6.4 + (k % 7) * 0.12; y = 1.0 + (k // 7) * 1.4
        G(rod("tali", (x, y, 0.8), (x, y, 11.0), 0.012, tali), 0.0015)
    for k in range(5):
        G(P._lumpy(sphere("karung", 0.22, (-6.2 + k * 0.18, 1.0 + (k % 2) * 1.4, 1.2 + k * 0.5), M_("karung", "#8a7a5a", rough=0.95), scale=(1, 1, 1.3), seg=12),
                   kuat=0.05, skala=0.2, seed=k), 0.004)
    G(box("rak_tali", (0.3, 3.2, 0.12), (-6.0, 1.7, 1.0), kayu, bevel=0.02), 0.006)
    # border muslin berlapis
    muslin = mat_textured("muslin_n", "#a89c84", "#8e836e", "cloth", 10, rough=0.9)
    OBJ["border"] = []
    for k, y in enumerate((1.3, 2.7, 4.1)):
        OBJ["border"].append(TT.tirai_lipit(f"border{k}", 12.0, 3.2, (0, y, 4.8), muslin, lipit=0.14, r=0.065, seed=40 + k))
    # sayap panggung & latar jauh (malam bulan, terlihat samar)
    for sx in (-1, 1):
        for k, y in enumerate((1.6, 3.6, 5.6)):
            G(box("sayap", (1.4, 0.1, 7.5), (sx * (6.6 - k * 0.3), y, 3.75), M_("sayap", ("#1a2a4a", "#16243e", "#121e34")[k], rough=0.8), bevel=0), 0.01)
    bidang("latar", 14, 8.4, (0, 7.8, 4.2), mat_gambar("latar_bulan_m", tekstur("latar_bulan.png"), emit=0.5))
    # lampu sorot busur + sinar biru
    OBJ["lampu"] = TT.lampu_sorot_busur("sorot", tuple(LAMPU), (0.2, 3.0, 0.0))
    for k, x in enumerate((2.5, 5.0)):
        TT.lampu_sorot_busur(f"sorot_lain{k}", (x, 0.78, 7.55), (x * 0.4, 3.5, 0.0))
    for x in (-1.5, 2.5, 5.0):                                         # gantungan lampu di tepi galeri
        G(rod("gantungan_lampu", (x, 0.6, 8.0), (x, 0.78, 7.95), 0.03, hit), 0.003)
    sp = lampu("sinar_biru", "SPOT", 26000, "#6a8aff", tuple(LAMPU + Vector((0, 0.25, -0.1))), ukuran=0.15); arahkan(sp, (0.2, 3.0, 0.0))
    sp.data.spot_size = math.radians(26); sp.data.spot_blend = 0.4
    a3, b3, _ = RANGE["3e"]
    kunci(sp.data, "energy", [(1, 26000.0), (a3 + 40, 20000.0), (b3, 9000.0)])
    kunci(sp.data, "color", [(1, lin("#6a8aff")), (a3 + 30, lin("#6a8aff")), (b3, lin("#ffa060"))])
    isi = lampu("isi_biru", "AREA", 3500, "#7a8ad0", (-2.0, -1.5, 7.5), ukuran=6.0); arahkan(isi, (-1, 1.5, 6.5))
    kunci(isi.data, "energy", [(1, 3500.0), (a3, 3500.0), (b3, 1200.0)])
    kabut()


def percikan_dan_api():
    a, b, _ = RANGE["3d"]
    f_p = K("3d", "memercikkan")
    # desis: lensa berkedip makin terang
    inp = OBJ["lampu"]["lensa"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    P.kunci_nilai(inp, [(1, 6.0)] + [(f, rr.uniform(5.0, 9.0) if f < f_p - 6 else rr.uniform(4.0, 14.0)) for f in range(a, f_p + 6, 2)] + [(f_p + 8, 6.0)])
    # percikan: 1 butir utama jatuh ke tepi border + beberapa kecil memantul
    m = mat("percik", "#000000", emit="#fff2a0", strength=25.0)
    p0 = LAMPU + Vector((0.05, 0.3, -0.15))
    utama = sphere("percik_utama", 0.05, tuple(p0), m, seg=8)
    kunci(utama, "location", [(f_p - 2, tuple(p0)), (f_p + 10, tuple((p0 + KENA) / 2 + Vector((0.15, 0, 0.25)))), (f_p + 18, tuple(KENA))])
    tampak(utama, 1, False); tampak(utama, f_p - 2, True); tampak(utama, f_p + 19, False)
    for i in range(8):
        o = sphere(f"percik{i}", rr.uniform(0.012, 0.02), tuple(p0), m, seg=6)
        v = Vector((rr.uniform(-1.2, 1.2), rr.uniform(-0.2, 1.2), rr.uniform(0.2, 1.4)))
        P._balistik(o, tuple(p0), tuple(v), f_p, 16)
        tampak(o, 1, False); tampak(o, f_p, True); tampak(o, f_p + 16, False)
    sl = lampu("cahaya_percik", "POINT", 0.0, "#ffd070", tuple(KENA), ukuran=0.1)
    kunci(sl.data, "energy", [(1, 0.0), (f_p - 2, 0.0), (f_p + 2, 60.0), (f_p + 18, 40.0)])
    # nyala kecil di tepi border → merambat naik (3d akhir) → api besar di atas (3e)
    a3, b3, _ = RANGE["3e"]
    kecil = TT.api_kartun("nyala_kecil", tuple(KENA + Vector((0, -0.12, -0.25))), f_p + 16, b3, n=3, tinggi=0.6, lebar=(0.2, 0.05), seed=3,
                          lampu_kuat=600.0, emit=1.0)
    root_k = empty("nyala_kecil_root", (0, 0, 0))
    for o in kecil:
        if o.parent is None: o.parent = root_k
    for o in kecil:
        if o.type == "EMPTY":
            o.keyframe_insert("scale", frame=f_p + 15); sc = tuple(o.scale)
            o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=f_p + 15)
            o.scale = (0.3, 0.3, 0.3); o.keyframe_insert("scale", frame=f_p + 17)
            o.scale = (1.0, 1.0, 1.0); o.keyframe_insert("scale", frame=b + 1)
            o.scale = (1.8, 1.8, 2.0); o.keyframe_insert("scale", frame=a3 + 30)
    besar = []
    for k, (x, y, z, h) in enumerate(((-1.0, 1.25, 6.4, 2.4), (-2.5, 1.25, 6.2, 2.6), (0.5, 1.25, 6.5, 2.4), (-1.8, 2.65, 6.6, 2.8),
                                      (-3.8, 1.25, 5.6, 2.6), (-5.0, 2.65, 6.0, 2.8), (1.8, 2.65, 6.8, 2.4), (-6.1, 1.5, 4.4, 2.8))):
        f0 = a3 + 6 + k * 9
        besar += TT.api_kartun(f"api_atas{k}", (x, y - 0.12, z), f0, b3, n=4, tinggi=h, lebar=(0.9, 0.1), seed=k + 70, lampu_kuat=2600.0, emit=1.0)
        for o in besar:
            if o.type == "EMPTY" and o.name.startswith(f"api_atas{k}_"):
                o.keyframe_insert("scale", frame=f0 + 14)
                sc = tuple(o.scale); o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=f0 - 1)
    Lj = lampu("isi_jingga", "AREA", 0.0, "#ff7a2a", (-2.0, 0.5, 8.5), ukuran=6.0); arahkan(Lj, (-3.0, 2.0, 0.0))
    kunci(Lj.data, "energy", [(1, 0.0), (a3, 200.0), (b3, 9000.0)])
    asap = P.asap_terus("asap_atas", (-2.0, 1.5, 8.5), a3, b3 + 2, tiap=4, skala=0.7, naik=2.5, lebar=3.0)


def bangun_tokoh():
    a3, b3, _ = RANGE["3e"]
    kain_m = M_("kain_lap", "#c8bca0", rough=0.9)
    TK = []
    for i, (x, y, rz) in enumerate(((-4.2, 1.6, math.radians(200)), (-3.2, 2.3, math.radians(160)))):
        Q = T(f"Petugas_panggung{i}", (x, y, 0), rz, kulit=("#e8bc98", "#d8a882")[i], baju=("#d8d0c0", "#c8c0a8")[i], celana="#3a3428",
              rambut=("#3a2a1e", "#6a4a2a")[i], kumis="#3a2a1e" if i == 0 else None, seed=310 + i)
        sphere("rompi", 1.0, (0, 0.012, 0.22), mat_textured("rompi_wol", "#3a3028", "#2e261e", "cloth", 14, rough=0.9), scale=(0.255, 0.2, 0.25), seg=24, parent=Q["spine"])
        cap = M_("topi_pet_rig", "#4a4038", rough=0.75)
        G(sphere(f"pet{i}", 0.3, (0, 0.02, 0.24), cap, scale=(1.05, 1.08, 0.55), parent=Q["head"], seg=20, cut=lambda v: v.z < 0), 0.004)
        G(box(f"pet_lidah{i}", (0.34, 0.22, 0.03), (0, -0.33, 0.22), cap, parent=Q["head"], bevel=0.02), 0.003)
        ekspresi_seketika(Q, a3, "tegang"); lihat_seketika(Q, a3, yaw=0.0, pitch=0.6)
        TK.append(Q)
    # petugas 0: memukul api dengan kain (lengan naik-turun)
    Q = TK[0]
    kain = G(box("kain_pukul", (0.08, 0.5, 0.35), (0, 0, 0), kain_m, bevel=0.02), 0.003)
    pose(Q, a3 - 4, dur=1, overshoot=0, shR=(-2.6, 0.2, 0), elR=0.4)
    scn.frame_set(a3); bpy.context.view_layer.update(); U.pegang(Q, "R", kain, dz=-0.12)
    f = a3 + 2
    while f < b3:
        pose(Q, f, dur=5, overshoot=0.1, shR=(-1.6, 0.25, 0), elR=0.9, spine=(-0.15, 0, 0))
        pose(Q, f + 7, dur=6, overshoot=0.1, shR=(-2.75, 0.2, 0), elR=0.3, spine=(-0.25, 0, 0))
        f += 15
    # petugas 1: menaburkan bubuk dari tabung ke atas
    Q = TK[1]
    tb = empty("tabung_bubuk", (0, 0, 0))
    G(cyl("tabung_badan", 0.045, 0.55, (0, 0, 0), M_("tabung_merah", "#8a2a1e", metal=0.3, rough=0.4), parent=tb, seg=16), 0.003)
    G(cyl("tabung_tutup", 0.05, 0.04, (0, 0, 0.29), M_("tabung_kuningan", "#c8a03a", metal=0.8, rough=0.3), parent=tb, seg=16), 0.002)
    pose(Q, a3 - 4, dur=1, overshoot=0, shR=(-2.3, 0.3, 0), elR=0.5, shL=(-2.0, 0.3, 0), elL=0.8)
    scn.frame_set(a3); bpy.context.view_layer.update(); U.pegang(Q, "R", tb, dz=-0.05)
    tb.rotation_euler = (0.6, 0, 0)
    bubuk_m = mat_alpha("bubuk", "#e8e4dc", 0.55, rough=1.0)
    for k in range(10):
        f0 = a3 + 8 + k * 12
        if f0 > b3 - 6: break
        pose(Q, f0, dur=4, overshoot=0.15, shR=(-2.65, 0.3, 0), elR=0.2)
        pose(Q, f0 + 6, dur=5, shR=(-2.3, 0.3, 0), elR=0.5)
        scn.frame_set(f0 + 4); bpy.context.view_layer.update()
        p = tb.matrix_world.translation.copy()
        o = sphere(f"bubuk{k}", 0.12, tuple(p), bubuk_m, seg=10)
        kunci(o, "location", [(f0 + 4, tuple(p)), (f0 + 22, tuple(p + Vector((0.4, 0.5, 1.6))))])
        kunci(o, "scale", [(f0 + 4, (0.3,) * 3), (f0 + 22, (2.4,) * 3)])
        tampak(o, 1, False); tampak(o, f0 + 4, True); tampak(o, f0 + 22, False)
    for Q in TK: tampak_shot(Q["root"], ["3e"])


def bangun_kamera():
    cam("3d", (-3.1, -0.4, 6.9), (-1.3, 1.0, 7.3), 34, keys_tgt=[(0.6, (-1.15, 1.15, 7.05)), (1.0, (-1.05, 1.25, 6.95))], goyang=0.0015)
    cam("3e", (-2.2, -1.6, 0.9), (-3.9, 2.0, 2.6), 26, keys_loc=[(1.0, (-1.4, -2.6, 0.85))], keys_tgt=[(1.0, (-3.0, 2.0, 5.2))], goyang=0.003)


def bangun():
    bangun_dunia(); percikan_dan_api(); bangun_tokoh(); bangun_kamera()
