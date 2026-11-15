"""Set C — hotel mewah Jakarta, siang Agustus 2003 (3d, 4a–4f) + C′ hotel yang sama sesudah 2003 (5a, 5b). Satuan meter.

Menara kaca x −12…12, y 10…24; lobi kaca di y 8 (pintu x 0, gerbang detektor tepat di balik pintu); kanopi lobi (porte-cochère)
y 0…8. Jalur taksi berbentuk U (elips pusat (0, −4), rx 14, ry 7) dari gerbang kiri (−14, −18) ke depan lobi (0, 3) lalu keluar
kanan. Pos pemeriksaan mobil di gerbang kiri (palang, satpam, cermin kolong). Jalan raya y −22.
Hotel fiktif tanpa nama/logo (nama JW Marriott hanya di narasi). Mobil 2003 = minibus kotak generik tanpa merek.
C′ (5a–5b): pot beton & bollard menutup jalur di depan kanopi, gerbang detektor kedua di trotoar dekat jalan.
Batas pemilik: tidak ada orang di bingkai saat ledakan 4f; satpam yang mendekati mobil hanya dari jauh & belakang (4e).
"""
import math, random
import bpy, bmesh
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.3)
OBJ = {}; TKH = {}
C_SHOT = ["3d", "4a", "4b", "4c", "4d", "4e", "4f"]; C2_SHOT = ["5a", "5b"]
PUSAT, RX, RY = Vector((0, -4)), 14.0, 7.0
LEBAR_JALUR = 6.0


def jalur(n=80):
    """Titik jalur taksi (tengah lajur): naik lurus dari jalan (−14, −20) → elips U → turun ke (14, −20)."""
    pts = [Vector((-RX, -20 + k)) for k in range(0, 16)]
    for i in range(n + 1):
        a = math.pi - math.pi * i / n
        pts.append(Vector((PUSAT.x + RX * math.cos(a), PUSAT.y + RY * math.sin(a))))
    pts += [Vector((RX, -4 - k)) for k in range(1, 17)]
    return pts


def pita(nama, pts, lebar, z, m):
    bm = bmesh.new(); kiri = []; kanan = []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); nrm = Vector((-d.y, d.x))
        kiri.append(bm.verts.new((*(p + nrm * lebar / 2), z))); kanan.append(bm.verts.new((*(p - nrm * lebar / 2), z)))
    for i in range(len(pts) - 1):
        bm.faces.new((kiri[i], kanan[i], kanan[i + 1], kiri[i + 1]))
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(nama, me)); me.materials.append(m)
    return o


def di_jalur(pts, u):
    """Posisi & arah (rotz, hadap +X lokal) pada fraksi panjang u (0…1)."""
    L = [0.0]
    for a, b in zip(pts, pts[1:]): L.append(L[-1] + (b - a).length)
    t = u * L[-1]
    for i in range(len(pts) - 1):
        if L[i + 1] >= t:
            k = (t - L[i]) / max(L[i + 1] - L[i], 1e-6); p = pts[i].lerp(pts[i + 1], k); d = pts[i + 1] - pts[i]
            return p, math.atan2(d.y, d.x)
    d = pts[-1] - pts[-2]
    return pts[-1], math.atan2(d.y, d.x)


def bangun_dunia():
    L = Langit("#f4ead2", "#d9e4ea", "#9dbfdc", 1.25); OBJ["langit"] = L
    matahari("matahari", 4.8, "#fff1d6", (math.radians(22), 0, math.radians(-35)), sudut=0.02)
    rr = random.Random(5)
    aspal = mat_textured("aspal_hotel", "#55575b", "#46484c", "cloth", 3, rough=0.85)
    paving = P.mat_ubin("paving", "#c9b9a0", "#bfae94", "#8f826e", 0.5, rough=0.7)
    G(box("halaman", (60, 34, 0.1), (0, -6, -0.06), mat_textured("rumput_hotel", "#6a9a48", "#58863c", "cloth", 8, rough=0.9), bevel=0))
    box("jalan_raya", (120, 10, 0.1), (0, -26.5, -0.05), aspal, bevel=0)
    for x in range(-58, 60, 6): box("marka", (3.0, 0.18, 0.01), (x, -26.5, 0.005), mat("marka_putih", "#e8e6e0"), bevel=0)
    G(box("trotoar", (120, 3.2, 0.18), (0, -20.4, 0.09), mat("trotoar_h", "#bdb5a8", rough=0.8), bevel=0.02), 0.012)
    pts = jalur(); OBJ["pts"] = pts
    pita("jalur_taksi", pts, LEBAR_JALUR, 0.02, aspal)
    pita("kerb_luar", pts, LEBAR_JALUR + 0.5, 0.0, mat("kerb", "#d8d2c6", rough=0.7))
    # garis jingga mekanisme (4d): kurva menyala di tengah jalur, tumbuh dari gerbang ke lobi
    cd = bpy.data.curves.new("garis_mekanisme", "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 0.22; cd.bevel_resolution = 3
    half = [p for p in pts if not (p.x > 0.5 and p.y < 2.0)]
    sp = cd.splines.new("POLY"); sp.points.add(len(half) - 1)
    for i, p in enumerate(half): sp.points[i].co = (p.x, p.y, 0.25, 1)
    cd.materials.append(mat("garis_jingga", "#000000", emit="#ff8a1e", strength=6))
    OBJ["garis"] = link(bpy.data.objects.new("garis_mekanisme", cd))
    # pelataran depan lobi (paving) di dalam U
    G(box("pelataran", (17, 2.4, 0.16), (0, 7.0, 0.08), paving, bevel=0.02), 0.012)
    taman = mat_textured("taman", "#5f9a42", "#4c8636", "cloth", 8, rough=0.9)
    sphere("taman_tengah", 1.0, (0, -5.5, 0), taman, scale=(9.5, 4.2, 0.35), seg=32)
    for i in range(7):
        a = i / 6 * math.pi
        G(P._lumpy(sphere(f"semak{i}", 0.8, (8.5 * math.cos(a), -5.5 + 2.4 * math.sin(a) - 1.2, 0.5), mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7), seg=14), 0.2, 0.6, i), 0.015)
    # air mancur kecil di taman tengah
    G(cyl("kolam", 1.6, 0.4, (0, -5.0, 0.2), mat("kolam_tepi", "#e2dccf", rough=0.5)), 0.012)
    cyl("air_kolam", 1.45, 0.05, (0, -5.0, 0.38), mat("air_kolam", "#6fb6d6", rough=0.05, spec=0.8), bevel=0)
    # ---- menara hotel
    kaca = mat("kaca_hotel", "#6f9cbf", rough=0.05, spec=0.9, metal=0.2)
    rangka = mat("rangka_hotel", "#d9d4c8", rough=0.5)
    G(box("menara", (24, 14, 46), (0, 17, 29), kaca, bevel=0.05), 0.03)
    for x in range(-12, 13, 2):
        G(box("sirip_v", (0.25, 0.5, 46), (x, 9.95, 29), rangka, bevel=0.01), 0.012)
    for z in range(10, 52, 4):
        box("sirip_h", (24.3, 0.45, 0.35), (0, 9.95, z), rangka, bevel=0.01)
    G(box("mahkota", (25, 15, 2.2), (0, 17, 53.1), rangka, bevel=0.05), 0.03)
    G(box("lantai_lobi_atas", (24.4, 14.4, 0.4), (0, 17, 6.0), mat("podium", "#e8e2d4"), bevel=0.03), 0.02)
    dl = mat("dinding_lobi", "#efe6d6", rough=0.7)
    box("dinding_lobi_blk", (24, 0.3, 6), (0, 23.9, 3), dl, bevel=0)
    for sx in (-1, 1): box("dinding_lobi_sisi", (0.3, 16, 6), (sx * 11.9, 16, 3), dl, bevel=0)
    for sx in (-1, 1): box("dinding_lobi_dpn", (4.8, 0.3, 6), (sx * 9.6, 8.0, 3), dl, bevel=0)
    # podium & lobi kaca
    G(box("podium_kiri", (10, 8, 6), (-13, 13.5, 3), mat("podium", "#e8e2d4", rough=0.6), bevel=0.04), 0.02)
    G(box("podium_kanan", (10, 8, 6), (13, 13.5, 3), mat("podium", "#e8e2d4"), bevel=0.04), 0.02)
    kp = mat_alpha("kaca_lobi", "#d6ecf6", 0.2, rough=0.03)
    rl = mat("rangka_lobi", "#c9a85a", rough=0.3, metal=0.8)
    OBJ["kaca_lobi"] = []
    for i, x in enumerate(range(-7, 8, 2)):
        G(box(f"mulion_lobi{i}", (0.12, 0.2, 5.6), (x, 8.0, 2.8), rl, bevel=0.01), 0.01)
        if x < 7 and x != -1:
            OBJ["kaca_lobi"].append(box(f"kaca_lobi{i}", (1.88, 0.04, 5.5), (x + 1, 8.0, 2.75), kp, bevel=0))
    G(box("balok_lobi", (14.3, 0.3, 0.3), (0, 8.0, 5.65), rl, bevel=0.01), 0.01)
    # dalam lobi: marmer, pilar, meja resepsionis, lampu gantung, sofa
    marmer = P.mat_ubin("marmer_lobi", "#efe7da", "#e6dccc", "#c9b89c", 1.2, rough=0.1, bintik="#d2c4ad")
    G(box("lantai_lobi", (24, 14, 0.1), (0, 15, 0.0), marmer, bevel=0))
    box("plafon_lobi", (24, 14, 0.1), (0, 15, 5.8), mat("plafon_lobi", "#f4efe4", rough=0.9), bevel=0)
    for x in (-4, 4):
        G(cyl(f"pilar_lobi{x}", 0.45, 5.8, (x, 13.0, 2.9), mat("pilar", "#e8dcc4", rough=0.4)), 0.012)
    G(box("resepsionis", (5.0, 1.0, 1.15), (0, 18.5, 0.575), mat_textured("kayu_resep", "#7a5233", "#5e3e26", "wood", 3), bevel=0.04), 0.012)
    G(box("resepsionis_atas", (5.2, 1.1, 0.06), (0, 18.5, 1.18), mat("marmer_hitam", "#2a2622", rough=0.15), bevel=0.01))
    for i, x in enumerate((-3, 0, 3)):
        sphere(f"lampu_gantung{i}", 0.6, (x, 14.5, 4.6), mat("kristal", "#fff4d8", emit="#ffe8b8", strength=6), scale=(1, 1, 0.6), seg=20)
        rod(f"rantai{i}", (x, 14.5, 4.9), (x, 14.5, 5.8), 0.015, rl)
    lampu("lobi_L", "AREA", 700, "#ffe8c8", (0, 14.5, 5.6), ukuran=10).data.use_shadow = False
    for i, x in enumerate((-5.5, 5.5)):
        G(box(f"sofa{i}", (2.2, 0.9, 0.45), (x, 11.0, 0.3), mat("sofa", "#7a3b2e", rough=0.8), bevel=0.08), 0.012)
        G(box(f"sofa_sandar{i}", (2.2, 0.25, 0.5), (x, 11.4, 0.7), mat("sofa", "#7a3b2e"), bevel=0.08), 0.012)
        P.tanaman(f"tanaman_lobi{i}", (x + (1.6 if x < 0 else -1.6), 9.0, 0), s=1.2, pot="#c9a85a")
    # gerbang detektor di balik pintu lobi
    OBJ["gerbang"] = P.gerbang_detektor("gerbang_lobi", (0, 9.3, 0), rotz=0.0, warna="#bfc4ca")
    # ---- kanopi porte-cochère
    kn = empty("kanopi", (0, 4.0, 5.6))
    G(box("kanopi_atap", (15, 8.6, 0.55), (0, 0, 0), mat("kanopi_h", "#f2ede2", rough=0.5), parent=kn, bevel=0.06), 0.02)
    G(box("kanopi_les", (15.2, 0.3, 0.75), (0, -4.3, 0), rl, parent=kn, bevel=0.03), 0.015)
    lm = mat("downlight_h", "#ffffff", emit="#fff1d8", strength=10)
    for x in (-5, -2.5, 0, 2.5, 5):
        for y in (-2, 1.5): cyl("downlight_h", 0.13, 0.02, (x, y, -0.29), lm, parent=kn, bevel=0)
    OBJ["kanopi"] = kn
    for x in (-7.0, 7.0):
        for y in (0.6, 7.2):
            G(cyl(f"tiang_kanopi{x}{y}", 0.3, 5.4, (x, y, 2.7), mat("pilar", "#e8dcc4")), 0.012)
    lampu("kanopi_L", "AREA", 450, "#fff1d8", (0, 4, 5.2), ukuran=12).data.use_shadow = False
    # ---- pos pemeriksaan di gerbang masuk (kiri)
    gx, gy = -RX, -13.0
    OBJ["palang"] = P.palang("palang_hotel", (gx - 3.4, gy, 0), rotz=0.0, panjang=6.0)
    pos = empty("pos_hotel", (gx - 4.6, gy - 0.5, 0))
    G(box("pos_h_badan", (1.8, 2.0, 2.6), (0, 0, 1.3), mat("pos_h", "#efe9dc", rough=0.6), parent=pos, bevel=0.04), 0.015)
    box("pos_h_jdl", (0.03, 1.5, 0.9), (0.91, 0, 1.6), mat("kaca_mobil", "#2a3a4a", rough=0.08, spec=0.9), parent=pos, bevel=0)
    G(box("pos_h_atap", (2.4, 2.6, 0.2), (0, 0, 2.7), rl, parent=pos, bevel=0.03), 0.015)
    for i, y in enumerate((gy - 2.5, gy + 2.0)):
        G(box(f"pagar_gerbang{i}", (0.5, 0.5, 2.2), (gx - 3.8, y, 1.1), mat("pagar_bata", "#b8704a", rough=0.8), bevel=0.03), 0.015)
    # pagar hotel sepanjang trotoar
    for x in list(range(-40, -19, 3)) + list(range(20, 41, 3)) + [-9.5, -6.5, -3.5, 3.5, 6.5, 9.5]:
        G(box("pagar", (0.35, 0.35, 1.4), (x, -18.6, 0.7), mat("pagar_bata", "#b8704a"), bevel=0.02), 0.012)
    for x0, x1 in ((-40, -17.5), (-10.5, 10.5), (17.5, 40)):           # celah di gerbang masuk & keluar jalur taksi
        box("pagar_besi", (x1 - x0, 0.06, 0.06), ((x0 + x1) / 2, -18.6, 1.25), mat("besi_hitam", "#222222", rough=0.4, metal=0.6), bevel=0)
    # gedung tetangga & pohon
    for i, (x, w, h, c) in enumerate(((-36, 14, 30, "#cfc7b8"), (-24, 10, 18, "#b8c6cf"), (28, 12, 34, "#d6cfbf"), (40, 10, 22, "#c2cbd3"),
                                      (-10, 16, 60, "#a9bccc"), (14, 12, 52, "#c9c0ae"))):
        y = 40 if abs(x) < 20 else 22
        G(box(f"tetangga{i}", (w, 12, h), (x, y, h / 2), mat(f"tetangga{i % 4}", c, rough=0.7), bevel=0.05), 0.03)
    for i, x in enumerate(range(-44, 46, 7)):
        if abs(x + RX) < 4 or abs(x - RX) < 4: continue
        G(cyl(f"pohon_b{i}", 0.2, 3.0, (x, -19.8, 1.5), mat("batang", "#6a4a32", rough=0.8)), 0.01)
        G(P._lumpy(sphere(f"pohon_d{i}", 1.9, (x, -19.8, 4.2), mat_textured("daun", "#4f8a3c", "#2f6a2c", "cloth", 6, rough=0.7), seg=16), 0.25, 0.8, i), 0.02)
    # lalu lintas jalan raya
    for i, (x, c, j, rz) in enumerate(((-30, "#c43b3b", "sedan", 0), (-8, "#7fb8e0", "taksi", 0), (12, "#f2f2f0", "minibus", math.pi),
                                       (34, "#1f2328", "sedan", math.pi), (24, "#2a62b5", "sedan", 0))):
        Mb = P.mobil(f"lalin_h{i}", (x, -25.0 if rz == 0 else -28.0, 0), rotz=rz, warna=c, jenis=j)
        d = 1 if rz == 0 else -1
        P.jalankan_mobil(Mb, [(F0, (x, -25.0 if rz == 0 else -28.0), rz), (F1, (x + d * 0.35 * (F1 - F0) / 24 * 2.5, -25.0 if rz == 0 else -28.0), rz)])
    # taksi menunggu di lobi (2003)
    OBJ["taksi_lobi"] = P.mobil("taksi_lobi", (-5.5, 3.0, 0), rotz=0.08, warna="#7fb8e0", jenis="taksi")
    # ---- C′: pot beton, bollard, gerbang detektor di trotoar
    c2 = empty("C2", (0, 0, 0))
    for j, u in enumerate((0.31, 0.69)):                   # dua baris pot melintang jalur: mobil tak bisa masuk ke depan lobi
        p, rz = di_jalur(OBJ["pts"], u); nrm = Vector((-math.sin(rz), math.cos(rz)))
        for i in range(5):
            q = p + nrm * (-2.6 + 1.3 * i)
            o = P.pot_beton(f"pot_c2_{j}_{i}", (q.x, q.y, 0), s=1.0); o.parent = c2
    for i, x in enumerate(range(-6, 7, 2)):
        P.bollard(f"bollard_c2_{i}", (x, 3.0))
        for nm in (f"bollard_c2_{i}", f"bollard_c2_{i}_pita"): bpy.data.objects[nm].parent = c2
    g2 = P.gerbang_detektor("gerbang_trotoar", (4.0, -20.2, 0.18), rotz=0.0, warna="#c9ced4"); g2["root"].parent = c2
    G(box("tenda_trotoar", (3.2, 2.6, 0.12), (4.0, -20.2, 2.75), mat("tenda_putih", "#f2f0ea", rough=0.6), bevel=0.02), 0.012)
    bpy.data.objects["tenda_trotoar"].parent = c2
    for sx in (-1.5, 1.5):
        for sy in (-1.2, 1.2):
            o = cyl("tiang_tenda", 0.04, 2.6, (4.0 + sx, -20.2 + sy, 1.48), mat("tiang_antre", "#b9bec4", rough=0.25, metal=0.85), bevel=0); o.parent = c2
    OBJ["c2"] = c2


def bangun_tokoh():
    # satpam hotel 2003 (safari gelap) di pos & lobi; pekerja pemasang gerbang (3d); tamu bersetelan
    safari = dict(baju="#2e3b4c", celana="#2e3b4c", sepatu="#121212", rambut="#151515")
    TKH["satpam_lobi"] = T("SatpamLobi", (1.4, 9.0, 0.05), math.pi / 2 + 0.3, kulit="#7a4e30", seed=61, **safari)
    TKH["satpam_pos1"] = T("SatpamPos1", (-RX - 1.75, -15.0, 0), math.pi / 2, kulit="#6f4529", seed=62, **safari)
    TKH["satpam_pos2"] = T("SatpamPos2", (-RX + 0.4, -18.4, 0), math.pi, kulit="#8d5b3c", seed=63, **safari)
    TKH["pekerja1"] = T("Pekerja1", (-1.45, 9.3, 0.05), math.pi / 2, kulit="#7a4e30", baju="#2f5f9a", celana="#2c2c34", seed=64)
    TKH["pekerja2"] = T("Pekerja2", (0.55, 8.3, 0.05), math.pi, kulit="#6f4529", baju="#2f5f9a", celana="#2c2c34", seed=65)
    TKH["tamu1"] = T("Tamu1", (0, 7.4, 0.16), math.pi, kulit="#e0b08c", baju="#2a2e3a", celana="#2a2e3a", rambut="#3a2a1c", seed=66)
    TKH["tamu2"] = T("Tamu2", (-2.5, 6.6, 0.16), math.pi + 0.5, kulit="#9c6a45", baju="#e8e2d2", celana="#3b3f4a", seed=67)
    P.koper("koper_tamu2", (-2.1, 6.4, 0.16), "#3c6e8f", rotz=0.5)
    TKH["tamu_c2"] = T("TamuC2", (3.3, -21.2, 0.18), math.pi, kulit="#a8714a", baju="#3a3f4f", celana="#3a3f4f", rambut="#141210", seed=68)
    OBJ["koper_c2"] = P.koper("koper_c2", (3.3, -21.65, 0.18), "#b5473a", rotz=0.0)
    seketika(TKH["pekerja1"], F0, hipL=(-1.3, 0, 0), hipR=(-1.3, 0, 0), knL=2.0, knR=2.0, tinggi=-0.42, spine=(0.35, 0, 0),
             shL=(-1.0, 0, 0), elL=0.6, shR=(-1.2, 0, 0), elR=0.4)
    seketika(TKH["pekerja2"], F0, shL=(-1.6, 0.2, 0), elL=0.3, shR=(-1.6, -0.2, 0), elR=0.3)
    # satpam pos 1 menyorot kolong dengan cermin; satpam pos 2 membuka bagasi
    S1 = TKH["satpam_pos1"]
    seketika(S1, F0, shR=(-0.7, 0.1, 0), elR=0.4, spine=(0.35, 0, 0), neck=(0.25, 0, 0))
    scn.frame_set(F0); bpy.context.view_layer.update()
    cm = P.cermin_kolong("cermin_h"); cm.rotation_euler = (-0.5, 0, math.pi / 2); P.pegang(S1, "R", cm, dz=0.0)   # 2026-11-15: dulu ke samping & di bawah aspal
    seketika(TKH["satpam_pos2"], F0, shL=(-2.2, 0, 0), elL=0.2, shR=(-2.2, 0, 0), elR=0.2)


def bangun_shot():
    pts = OBJ["pts"]
    fl = K("4f", "meledak")
    # set C (2003) vs C′ (sesudah): tampak per shot
    tampak_shot(OBJ["c2"], C2_SHOT)
    tampak_shot(OBJ["taksi_lobi"]["root"], ["3d", "4a", "4b"])
    for k, sh in (("satpam_lobi", ["3d", "4a", "4b"]), ("pekerja1", ["3d"]), ("pekerja2", ["3d"]), ("tamu1", ["4a", "4b"]), ("tamu2", ["3d", "4a", "4b"])):
        tampak_shot(TKH[k]["root"], sh)
    tampak_shot(bpy.data.objects["koper_tamu2"], ["3d", "4a", "4b"])
    tampak_shot(TKH["satpam_pos1"]["root"], ["4a", "4c", "4d", "4e"]); tampak_shot(TKH["satpam_pos2"]["root"], ["4a", "4c", "4d"])
    tampak_shot(TKH["tamu_c2"]["root"], ["5b"]); tampak_shot(OBJ["koper_c2"], ["5b"])
    # ---------- 3d: pekerja memasang gerbang di pintu lobi
    a, b, _ = RANGE["3d"]
    g = OBJ["gerbang"]["root"]
    kunci(g, "location", [(1, (0.0, 9.3, 0.05))])     # 2026-11-15: dulu digeser dari x −0,45 → tiang menembus pekerja yang berlutut
    W2 = TKH["pekerja2"]
    for j in range(4):                                             # memegang & meluruskan tiang kanan
        pose(W2, a + 6 + j * 14, dur=8, overshoot=0, shL=(-1.5 - 0.12 * (j % 2), 0.2, 0), elL=0.35, shR=(-1.6 + 0.1 * (j % 2), -0.2, 0), elR=0.3)
    W1 = TKH["pekerja1"]
    for j in range(5):                                             # mengencangkan baut (lengan kanan berputar kecil)
        pose(W1, a + 34 + j * 9, dur=5, overshoot=0, shR=(-1.2 - 0.15 * (j % 2), 0, 0.2 * (j % 2)), elR=0.4)
    lihat(TKH["satpam_lobi"], a + 20, yaw=-0.5, dur=10)
    hj = OBJ["gerbang"]["hijau"]
    kunci(hj.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", [(1, 0.0), (a + 60, 0.0), (a + 62, 8.0)])
    cam("3d", (2.4, 4.6, 1.5), (-0.2, 9.0, 1.0), 35, keys_loc=[(1.0, (1.8, 4.5, 1.5))])
    # ---------- 4a: fasad menara, sudut rendah, naik ke puncak
    a, b, _ = RANGE["4a"]
    tl = OBJ["taksi_lobi"]; keys = []
    for k in range(0, b - a + 1, 6):
        u = 0.5 + 0.5 * (k / (b - a)) ** 1.3
        p, rz = di_jalur(pts, u); keys.append((a + k, (p.x, p.y), rz))
    P.jalankan_mobil(tl, keys)
    cam("4a", (-6.0, -17.0, 1.2), (-1.0, 6.0, 5.0), 20, keys_tgt=[(1.0, (0.0, 12.0, 30.0))])
    # ---------- 4b: dari dalam lobi, tamu melewati gerbang (lampu hijau)
    a, b, _ = RANGE["4b"]
    T1 = TKH["tamu1"]; pindah(T1, a, (0, 7.2, 0.16), rotz=math.pi)
    jalan(T1, a + 2, b + 4, (0, 7.2, 0.16), (0, 11.0, 0.05), langkah=9)
    cam("4b", (1.6, 13.4, 1.45), (0.0, 9.3, 1.35), 50, keys_loc=[(1.0, (1.5, 13.0, 1.45))])
    # ---------- 4c: satpam menyorot kolong mobil, rekannya membuka bagasi
    mb_cek = P.mobil("mobil_cek", (-RX, -15.6, 0), rotz=math.pi / 2, warna="#2a3a5a", jenis="sedan")
    a, b, _ = RANGE["4c"]
    bg = empty("bagasi", (-1.25, 0, 0.95), mb_cek["root"])
    G(box("bagasi_m", (0.9, 1.62, 0.06), (-0.45, 0, 0), mat("cat_#2a3a5a", "#2a3a5a"), parent=bg, bevel=0.03), 0.01)
    kunci(bg, "rotation_euler", [(1, (0, 0, 0)), (a + 4, (0, 0, 0)), (a + 18, (0, 1.15, 0)), (a + 22, (0, 1.05, 0))])
    tampak_shot(mb_cek["root"], ["4a", "4c"])
    S1 = TKH["satpam_pos1"]
    jalan(S1, a + 2, b - 2, (-RX - 1.75, -15.0, 0), (-RX - 1.75, -16.6, 0), langkah=14, ayun=0.18, lengan=False)
    cam("4c", (-RX - 3.6, -18.6, 0.75), (-RX - 1.2, -15.4, 0.45), 35, keys_loc=[(1.0, (-RX - 3.45, -18.4, 0.75))])
    lg = OBJ["palang"]["lengan"]
    per_shot(lg, "rotation_euler", lambda n: (0, -1.35, 0) if n in ("4e", "4f", "5a", "5b") else (0, 0, 0))
    # ---------- 4d: dari atas, garis jingga dari gerbang sampai depan lobi
    a, b, _ = RANGE["4d"]
    g = OBJ["garis"].data
    kunci(g, "bevel_factor_end", [(1, 0.0), (a + 6, 0.0), (b - 18, 1.0)])
    tampak_shot(OBJ["garis"], ["4d"])
    cam("4d", (0.0, -10.0, 46.0), (0.0, -3.5, 0.0), 28, keys_loc=[(1.0, (0.0, -9.0, 40.0))])
    # ---------- 4e: minibus melaju di jalur taksi, kamera mengejar dari belakang
    a, b, _ = RANGE["4e"]
    mb = P.mobil("minibus", (0, 0, 0), warna="#e8e2d0", jenis="minibus"); OBJ["minibus"] = mb
    u0, u1 = 0.08, 0.5                               # dari gerbang sampai tengah U (depan lobi)
    keys = []
    for k in range(0, fl - a + 1, 4):
        u = u0 + (u1 - u0) * (1 - (1 - k / (fl - a)) ** 1.15)
        p, rz = di_jalur(pts, u); keys.append((a + k, (p.x, p.y), rz))
    p, rz = di_jalur(pts, u1); keys.append((fl, (p.x, p.y), rz))
    P.jalankan_mobil(mb, keys)
    tampak_shot(mb["root"], ["4e", "4f"]); tampak(mb["root"], fl, False)
    # kamera mengejar: di belakang mobil, rendah, makin dekat
    ck = empty("kejar", (0, 0, 0))
    for f, xy, rz in keys:
        d = Vector((math.cos(rz), math.sin(rz)))
        jarak = 9.0 - 4.5 * (f - a) / max(fl - a, 1)
        ck.location = (xy[0] - d.x * jarak + d.y * 1.2, xy[1] - d.y * jarak - d.x * 1.2, 1.3); ck.keyframe_insert("location", frame=f)
    tg = empty("kejar_t", (0, 0, 0))
    for f, xy, rz in keys:
        d = Vector((math.cos(rz), math.sin(rz)))
        tg.location = (xy[0] + d.x * 6, xy[1] + d.y * 6, 1.4); tg.keyframe_insert("location", frame=f)
    cam("4e", (0, 0, 0), (0, 0, 0), 35, parent=ck, target_parent=tg)
    # satpam lobi berjalan mendekati mobil (jauh, dari belakang)
    rz_s = math.atan2(1.6 - 2.5, -(5.4 - 7.6))                     # hadap arah jalan (tokoh rz 0 menghadap −Y); 2026-11-15: dulu jalan mundur
    S = TKH["satpam_lobi"]; pindah(S, a, (2.5, 7.6, 0.16), rotz=rz_s)
    f_tepi = a + 30 + int((fl - 4 - a - 30) * 0.8)                 # tetap di atas pelataran (0,16) sampai tepinya, lalu turun ke jalur (0,02)
    jalan(S, a + 30, f_tepi, (2.5, 7.6, 0.16), (1.77, 5.84, 0.16), langkah=10, rotz=rz_s)
    jalan(S, f_tepi, fl - 4, (1.77, 5.84, 0.16), (1.6, 5.4, 0.02), langkah=10)
    tampak_shot(S["root"], ["3d", "4a", "4b", "4e"])
    # ---------- 4f: ledakan di depan lobi; kaca lobi pecah ke luar, kanopi terlipat
    p_l, _ = di_jalur(pts, u1)
    LD = P.ledakan("ledak_lobi", (p_l.x, p_l.y + 0.5, 1.2), fl, skala=1.5, seed=7, arah=(0, -1, 0.15), lantai=0.02, lampu_kuat=5000,
                   n_kaca=70, sebar=(1.3, 0.9, 0.7))
    # kaca lobi tambahan: pecahan dari tiap panel menyembur keluar (−Y)
    for i, kc in enumerate(OBJ["kaca_lobi"]):
        tampak(kc, 1, True); tampak(kc, fl + 1, False); tampak(kc, RANGE["5a"][0], True)
    kn = OBJ["kanopi"]
    kunci(kn, "rotation_euler", [(fl, (0, 0, 0)), (fl + 4, (-0.12, 0.02, 0)), (fl + 12, (-0.08, 0.015, 0)), (RANGE["5a"][0] - 1, (-0.08, 0.015, 0)), (RANGE["5a"][0], (0, 0, 0))])
    kunci(kn, "location", [(fl, (0, 4.0, 5.6)), (fl + 4, (0, 3.8, 5.3)), (fl + 12, (0, 3.85, 5.35)), (RANGE["5a"][0] - 1, (0, 3.85, 5.35)), (RANGE["5a"][0], (0, 4.0, 5.6))])
    sisa = P.api_sisa("api_lobi", (p_l.x, p_l.y, 0.3), fl + 16, RANGE["4f"][1] - 2, n=14, skala=1.3, lebar=(2.2, 1.6))
    sisa += P.asap_terus("asap_lobi", (p_l.x, p_l.y + 1.0, 3.0), fl + 24, RANGE["4f"][1] - 2, skala=1.6, naik=16, lebar=2.0)
    for o in P.semua_ledakan(LD) + sisa:                  # C′ (5a–5b) = hotel yang sudah pulih: semua sisa ledakan hilang
        tampak(o, RANGE["5a"][0], False)
    bpy.data.objects["api_lobi_L"].data.energy = 0.0; kunci(bpy.data.objects["api_lobi_L"].data, "energy", [(RANGE["5a"][0], 0.0)])
    kunci(scn.view_settings, "exposure", [(1, 0.0), (fl - 1, 0.0), (fl, 1.3), (fl + 3, 0.7), (fl + 12, 0.1), (fl + 30, 0.0)])
    c, r, t = cam("4f", (1.6, -29.5, 2.2), (0.0, 3.0, 4.6), 30, keys_loc=[(1.0, (1.6, -29.2, 2.3))])
    if c: getar(c, fl + 2, kuat=0.045, lama=24)
    # ---------- 5a (C′): pot beton & bollard; taksi mendekat, tak bisa ke lobi, berbelok pergi
    a, b, _ = RANGE["5a"]
    tx = P.mobil("taksi_c2", (0, 0, 0), warna="#7fb8e0", jenis="taksi")
    P.jalankan_mobil(tx, [(a, (-24.0, -23.15), 0.0), (a + 30, (-16.0, -23.15), 0.0), (a + 50, (-13.0, -22.95), 0.12), (a + 62, (-11.5, -22.95), 0.0), (b, (1.0, -23.15), 0.0)])   # lajur dekat trotoar (lalu lintas di y −25)
    tampak_shot(tx["root"], ["5a", "5b"])
    cam("5a", (-3.0, -35.0, 14.0), (0.0, -1.0, 0.0), 24, keys_loc=[(1.0, (-2.6, -34.4, 13.7))])
    # ---------- 5b (C′): tamu turun di tepi jalan, menarik koper lewat gerbang di trotoar
    a, b, _ = RANGE["5b"]
    kunci(tx["root"], "location", [(a, (1.0, -23.15, 0))])
    Tm = TKH["tamu_c2"]
    # 2026-11-15: dulu jalan miring dari x 3,0 → menembus tiang kiri gerbang; kini ke depan gerbang dulu, lalu lurus lewat tengahnya
    P.rute(Tm, a + 10, [(3.3, -21.2, 0.18), (4.0, -21.25, 0.18), (4.0, -19.2, 0.18)], kec=1.15, jeda=4)   # x 3,3: koper menjauhi tiang tenda (2,5; −21,4)
    seketika(Tm, a, shR=(-0.35, 0.25, 0), elR=0.1)
    kp = OBJ["koper_c2"]                                             # koper beroda ditarik tepat di belakang tamu (ikut arah hadapnya)
    for f in range(a, b + 6, 2):
        scn.frame_set(f); r = Tm["root"].matrix_world
        maju = r.to_3x3() @ Vector((0, -1, 0)); maju.z = 0; maju.normalize(); kanan = Vector((-maju.y, maju.x, 0)) * -1
        q = r.translation - maju * 0.5 + kanan * 0.1
        rz = math.atan2(maju.x, -maju.y)
        kp.location = (q.x, q.y, 0.2); kp.keyframe_insert("location", frame=f)
        kp.rotation_euler = (-0.35 if f >= a + 12 else 0.0, 0, rz); kp.keyframe_insert("rotation_euler", frame=f)
    cam("5b", (7.5, -24.5, 1.5), (3.6, -20.4, 1.3), 35, keys_loc=[(1.0, (7.6, -23.6, 1.5))], keys_tgt=[(1.0, (3.9, -19.6, 1.3))])


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
