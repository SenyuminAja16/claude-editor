"""Set D — ruang rapat stasiun TV, Tokyo, 8 April 1998, siang (5a, 5b). Satuan meter, skala tokoh rig (berdiri ±1,66 m).

Meja panjang sepanjang X (0, 0), tinggi 0,45 (kursi 0,19 — tokoh duduk tinggi −0,2). Dinding belakang (y 2,0): jendela besar
x −2,4…1,0 dengan kota siang & dahan sakura; papan tulis di kanan (x 1,9). Tiga orang berjas + satu dokter berjas putih
(tanpa nama/logo). 5a: ketua di ujung meja mencap map "Pedoman" (cap merah muncul sekali). 5b: dokter menulis di papan:
gambar papan_tulis.png terungkap dari kiri ke kanan mengikuti tangan (kotak "1 detik", 3 kedip, "maks. 3×", kotak merah dilingkari, ⚠).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.25, bloom_ambang=1.3)
OBJ = {}; TKH = {}
MEJA_Z = 0.45
DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)
PAPAN = Vector((1.75, 1.75, 0.0))
MAP = Vector((-1.46, 0.06, MEJA_Z + 0.004))


def kursi(nama, loc, rz):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    k = mat("kursi_rapat", "#2a3a5a", rough=0.7); rk = mat("rangka_kursi", "#9aa0a6", rough=0.3, metal=0.7)
    G(box(nama + "_dudukan", (0.5, 0.48, 0.06), (0, 0, 0.16), k, parent=root, bevel=0.02), 0.006)
    G(box(nama + "_sandaran", (0.48, 0.06, 0.48), (0, 0.27, 0.42), k, parent=root, bevel=0.03), 0.006)
    cyl(nama + "_tiang", 0.025, 0.12, (0, 0, 0.07), rk, parent=root, bevel=0)
    for i in range(5):
        a = i * 2 * math.pi / 5
        rod(nama + "_kaki", (0, 0, 0.02), (0.22 * math.cos(a), 0.22 * math.sin(a), 0.02), 0.012, rk, parent=root)
    return root


def bangun_dunia():
    Langit("#e9eef4", "#bcd6f0", "#7fb0e0", 1.0)
    matahari("matahari", 3.2, "#fff4e0", (math.radians(50), 0, math.radians(160)), sudut=0.03)
    G(box("lantai", (5.4, 4.6, 0.1), (0.1, -0.2, -0.05), mat_textured("karpet_rapat", "#6a7480", "#5f6974", "cloth", 12, rough=0.95), bevel=0))
    dd = mat("dinding_rapat", "#e9e6df", rough=0.85)
    box("dinding_depan", (5.4, 0.1, 2.6), (0.1, -2.5, 1.3), dd, bevel=0)
    box("dinding_kiri", (0.1, 4.6, 2.6), (-2.6, -0.2, 1.3), dd, bevel=0)
    box("dinding_kanan", (0.1, 4.6, 2.6), (2.8, -0.2, 1.3), dd, bevel=0)
    box("dinding_blk_kanan", (1.8, 0.1, 2.6), (1.9, 2.1, 1.3), dd, bevel=0)
    box("dinding_blk_bawah", (3.6, 0.1, 0.6), (-0.8, 2.1, 0.3), dd, bevel=0)
    box("dinding_blk_atas", (3.6, 0.1, 0.3), (-0.8, 2.1, 2.45), dd, bevel=0)
    box("plafon", (5.4, 4.6, 0.06), (0.1, -0.2, 2.62), mat("plafon_rapat", "#f2f1ee", rough=0.9), bevel=0)
    pl = mat("panel_neon", "#ffffff", emit="#f2f6ff", strength=4.0)
    for x in (-1.4, 0.0, 1.4):
        for y in (-1.2, 0.6): box("panel_neon", (0.9, 0.4, 0.02), (x, y, 2.58), pl, bevel=0)
    l = lampu("isi_neon", "AREA", 260, "#f2f6ff", (0, -0.3, 2.5), ukuran=3.5)
    # jendela besar + kota siang + dahan sakura
    alu = mat("alu_rapat", "#b9bec4", rough=0.3, metal=0.8)
    for x in (-2.6, -1.4, -0.2, 1.0): G(box("mulion_rapat", (0.06, 0.1, 1.85), (x, 2.08, 1.525), alu, bevel=0.005), 0.005)
    for z in (0.62, 2.43): G(box("transom_rapat", (3.62, 0.1, 0.05), (-0.8, 2.08, z), alu, bevel=0.005), 0.005)
    box("kaca_rapat", (3.6, 0.02, 1.8), (-0.8, 2.1, 1.52), mat_alpha("kaca_rapat", "#e6f2f8", 0.08, rough=0.03), bevel=0)
    bidang("kota", 22, 12.4, (-0.8, 14.0, 3.5), mat_gambar("img_kota", tekstur("kota_siang.png"), emit=1.0), rot=(0, 0, math.pi))
    lj = lampu("cahaya_jendela", "AREA", 500, "#fff6e6", (-0.8, 2.6, 1.6), ukuran=3.5); arahkan(lj, (-0.5, 0, 0.5))
    rr = random.Random(4)
    batang = mat_textured("batang_sakura", "#5a3a2a", "#4a2e20", "wood", 6, rough=0.8)
    bunga = [mat(f"sakura{i}", c, rough=0.7, emit=c, strength=0.15) for i, c in enumerate(("#f6c6d6", "#f3b2c6", "#fbe0e8"))]
    for i, (x0, z0, x1, z1) in enumerate(((-2.8, 2.6, -1.0, 1.9), (-0.3, 2.9, 0.9, 2.2), (-2.2, 1.0, -1.4, 1.3))):
        rod("dahan", (x0, 2.9, z0), (x1, 2.7, z1), 0.04, batang, seg=8)
        for k in range(22):
            u = rr.random()
            sphere("bunga", rr.uniform(0.07, 0.13), (x0 + (x1 - x0) * u + rr.uniform(-0.12, 0.12), 2.7 + rr.uniform(-0.1, 0.2), z0 + (z1 - z0) * u + rr.uniform(-0.1, 0.12)),
                   rr.choice(bunga), seg=10)
    # meja panjang + kursi + benda di meja
    kayu = mat_textured("meja_rapat", "#6b4a32", "#5a3c28", "wood", 3, rough=0.4)
    G(box("meja_rapat", (3.2, 1.05, 0.05), (0, 0, MEJA_Z - 0.025), kayu, bevel=0.015), 0.008)
    G(box("rok_meja_rapat", (3.0, 0.85, 0.3), (0, 0, MEJA_Z - 0.2), kayu, bevel=0.01), 0.006)
    for i, x in enumerate((-0.9, 0.0, 0.9)):
        kursi(f"kursi_blk{i}", (x, 0.82, 0), 0.0)
    kursi("kursi_ketua", (-1.86, 0.0, 0), math.pi / 2)
    hit = mat("hitam_mik", "#1d1d20", rough=0.4)
    for x in (-0.9, 0.0, 0.9, -1.5):
        y = 0.38 if x > -1.2 else 0.34; x = -1.42 if x < -1.2 else x
        G(box("alas_mik", (0.12, 0.08, 0.025), (x, y, MEJA_Z + 0.012), hit, bevel=0.008), 0.004)
        rod("leher_mik", (x, y, MEJA_Z + 0.02), (x, y - 0.12, MEJA_Z + 0.2), 0.006, hit)
        sphere("kepala_mik", 0.018, (x, y - 0.12, MEJA_Z + 0.21), hit, scale=(1, 1, 1.6), seg=10)
    termos = mat("termos", "#c8c2b4", rough=0.3, metal=0.3)
    G(cyl("termos", 0.06, 0.22, (0.45, 0.05, MEJA_Z + 0.11), termos, bevel=0.01), 0.004)
    G(cyl("tutup_termos", 0.045, 0.05, (0.45, 0.05, MEJA_Z + 0.245), mat("tutup_termos", "#3a3a3e"), bevel=0.01), 0.004)
    cg = mat("cangkir", "#f2ede4", rough=0.3)
    for x, y in ((-0.85, 0.22), (0.05, 0.22), (0.95, 0.22), (-1.48, -0.3)):
        G(cyl("cangkir", 0.035, 0.07, (x, y, MEJA_Z + 0.035), cg, r2=0.03, bevel=0.005), 0.003)
        cyl("teh_hijau", 0.031, 0.01, (x, y, MEJA_Z + 0.062), mat("teh_hijau", "#8a9a3a", rough=0.2), bevel=0)
    for i, (x, y) in enumerate(((-0.6, 0.15), (0.3, 0.12), (1.15, 0.18))):
        G(box("map_rapat", (0.24, 0.32, 0.012), (x, y, MEJA_Z + 0.006), mat(f"map_rapat{i}", ("#2a4a7a", "#7a2a2a", "#2a5a3a")[i], rough=0.6), rot=(0, 0, 0.1 * i), bevel=0.003), 0.003)
    # map "Pedoman" di depan ketua + bantalan tinta + cap merah (muncul saat dicap)
    mp = bidang("map_pedoman", 0.27, 0.36, tuple(MAP), mat_gambar("img_map_pedoman", tekstur("map_pedoman.png"), emit=0.05), rot=(-math.pi / 2, 0, 0))
    OBJ["map"] = mp
    G(box("bantalan_tinta", (0.08, 0.06, 0.015), (-1.3, -0.24, MEJA_Z + 0.008), mat("bantalan", "#7a1a1a", rough=0.6), bevel=0.004), 0.003)
    cap = bidang("cap_merah", 0.06, 0.06, (MAP.x + 0.04, MAP.y + 0.04, MAP.z + 0.002), mat("cap_merah", "#d0201a", rough=0.6),
                 rot=(-math.pi / 2, 0, 0.3))
    OBJ["cap"] = cap
    # papan tulis + gambar terungkap
    pr, tt = P.papan_tulis_berdiri("papan", tuple(PAPAN), 0.0)
    m, kemajuan = P.mat_tulisan("tulisan_papan", "papan_tulis.png")
    bidang("tulisan", 1.56, 0.8775, (0, -0.002, 0), m, parent=tt)
    OBJ["kemajuan"] = kemajuan; OBJ["papan_titik"] = tt
    P.tanaman("tanaman_rapat", (2.45, -2.1, 0), s=0.9, pot="#d9d4ca")
    G(cyl("jam_rapat", 0.17, 0.03, (-0.2, -2.44, 2.0), mat("jam", "#f4f1ea", rough=0.4), rot=(math.pi / 2, 0, 0), bevel=0.01), 0.005)


JAS = ["#2a3346", "#3a3f4a", "#24304a"]


def dasi(Q, warna):
    G(box(Q["name"] + "_dasi", (0.05, 0.02, 0.26), (0, -0.19, 0.27), mat("dasi_" + warna, warna, rough=0.5), parent=Q["spine"], bevel=0.01), 0.004)
    G(sphere(Q["name"] + "_kemeja", 1.0, (0, -0.1, 0.42), mat("kemeja", "#f4f4f2", rough=0.6), scale=(0.09, 0.09, 0.06), parent=Q["spine"]), 0.004)


def bangun_tokoh():
    for i, (x, kul, rmb, gr) in enumerate(((-0.9, "#e8bf98", "#1b1b1b", "short"), (0.0, "#f0c8a0", "#3a3a3a", "side"))):
        Q = T(f"Jas{i}", (x, 0.82, 0), 0.0, kulit=kul, baju=JAS[i], celana="#2c2c34", rambut=rmb, gaya_rambut=gr, seed=110 + i)
        dasi(Q, ("#8a2a2a", "#2a4a8a")[i]); TKH[f"jas{i}"] = Q
        seketika(Q, F0, **DUDUK, shL=(-1.0, 0.1, 0.1), elL=1.0, shR=(-1.0, 0.1, -0.1), elR=1.0)
    D = T("Dokter", (0.9, 0.82, 0), 0.0, kulit="#e8bf98", baju="#f4f4f2", celana="#3b3f4a", rambut="#8a8a8a", kumis="#8a8a8a", seed=120)
    torus("stetoskop", 0.17, 0.01, (0, -0.02, 0.43), mat("stetoskop", "#3a3a3e", rough=0.4), rot=(0.35, 0, 0), parent=D["spine"])
    TKH["dokter"] = D
    seketika(D, F0, **DUDUK, shL=(-1.0, 0.1, 0.1), elL=1.0, shR=(-1.0, 0.1, -0.1), elR=1.0)
    Kt = T("Ketua", (-1.86, 0.0, 0), math.pi / 2, kulit="#e0b08c", baju=JAS[2], celana="#2c2c34", rambut="#cfcfcf", gaya_rambut="side", seed=130)
    dasi(Kt, "#3a2a5a"); TKH["ketua"] = Kt
    for sx in (-1, 1):
        torus("kacamata", 0.05, 0.008, (sx * 0.12, -0.3, 0.05), mat("kacamata", "#2a2a2c", metal=0.5), rot=(math.pi / 2, 0, 0), parent=Kt["head"])
    seketika(Kt, F0, **DUDUK, shL=(-1.0, 0.1, 0.1), elL=1.0, shR=(-1.0, 0.1, -0.1), elR=1.0)
    for Q in TKH.values(): ekspresi_seketika(Q, F0, "fokus")


def bangun_shot():
    Kt, D = TKH["ketua"], TKH["dokter"]; cap = OBJ["cap"]
    # ---------- 5a: ketua mencap map "Pedoman"; yang lain melihat
    a, b, _ = RANGE["5a"]
    scn.frame_set(a); bpy.context.view_layer.update()
    hanko = cyl("hanko", 0.022, 0.08, (0, 0, 0), mat("hanko", "#e8dcc0", rough=0.4), bevel=0.004)
    cyl("hanko_ujung", 0.023, 0.01, (0, 0, -0.04), mat("hanko_merah", "#c8261d", rough=0.5), parent=hanko, bevel=0)
    titik = Vector((MAP.x + 0.04, MAP.y + 0.04, MAP.z))
    f_cap = K("5a", "baru") + 2
    lihat_seketika(Kt, a, yaw=0.0, pitch=0.45)
    P.raih(Kt, "R", titik + Vector((0, 0, 0.18)), a + 4, dur=12, ujung=(0, 0, -0.1), spine=(0.1, 0, 0))
    scn.frame_set(a + 4 + 12 + 6 + 1); bpy.context.view_layer.update()
    h = Kt["handR"]; hanko.location = h.matrix_world @ Vector((0, 0, -0.06)); hanko.rotation_euler = (0, 0, 0)
    P.tempel_tangan(Kt, "R", hanko, a + 4 + 12 + 6 + 1)
    tampak_shot(hanko, ["5a"])
    P.raih(Kt, "R", titik + Vector((0, 0, 0.17)), f_cap - 14, dur=8, ujung=(0, 0, -0.1), overshoot=0)
    P.raih(Kt, "R", titik + Vector((0, 0, 0.09)), f_cap - 3, dur=3, ujung=(0, 0, -0.1), overshoot=0)
    P.raih(Kt, "R", titik + Vector((0, 0, 0.2)), f_cap + 5, dur=8, ujung=(0, 0, -0.1))
    cap.hide_render = True; cap.keyframe_insert("hide_render", frame=1); cap.keyframe_insert("hide_render", frame=f_cap - 1)
    cap.hide_render = False; cap.keyframe_insert("hide_render", frame=f_cap); U._konstan(cap, "hide_render")
    for i, k in enumerate(("jas0", "jas1", "dokter")):
        lihat(TKH[k], a + 6 + i * 8, yaw=(0.7, 0.9, 1.1)[i], pitch=0.3, dur=12)
    ekspresi(Kt, f_cap + 8, "senyum", dur=10, an=0.006)
    cam("5a", (2.3, -1.5, 1.55), (-0.6, 0.3, 0.55), 28, keys_loc=[(0.4, (0.2, -1.25, 1.3)), (1.0, (-0.45, -1.05, 1.18))],
        keys_tgt=[(0.4, (-1.3, 0.1, 0.5)), (1.0, (-1.4, 0.05, 0.5))])
    # ---------- 5b: dokter berdiri di papan; tulisan terungkap mengikuti tangan kanan (berjalan kecil ke kanan)
    a, b, _ = RANGE["5b"]
    tt = OBJ["papan_titik"]; scn.frame_set(a); bpy.context.view_layer.update()
    pc = tt.matrix_world.translation                                   # pusat permukaan papan
    x_kiri = pc.x - 0.78; lebar = 1.56
    y_d = PAPAN.y - 0.42; x_d0 = x_kiri + 0.3; x_d1 = x_kiri + lebar + 0.2
    RZ = -0.45                                                          # menghadap kamera, sedikit ke papan; menulis dengan tangan kiri
    pindah(D, a, (x_d0, y_d, 0), RZ)
    seketika(D, a, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0.0, shR=(-0.3, 0.1, 0), elR=0.4, spine=(0, 0, 0), neck=(0, 0, 0))
    ekspresi_seketika(D, a, "fokus")
    spidol = cyl("spidol", 0.012, 0.11, (0, 0, 0), mat("spidol", "#c8261d", rough=0.4), bevel=0.003)
    P.raih(D, "L", Vector((x_d0 - 0.3, pc.y - 0.06, pc.z + 0.1)), a - 1, dur=1, ujung=(0, 0, -0.08), overshoot=0, neck=(0.0, 0, 0.6))
    scn.frame_set(a + 1); bpy.context.view_layer.update()
    spidol.location = D["handL"].matrix_world @ Vector((0, 0, -0.07)); spidol.rotation_euler = (math.pi / 2, 0, 0)
    P.tempel_tangan(D, "L", spidol, a + 1); tampak_shot(spidol, ["5b"])
    f0, f1 = a + 6, b - 10
    jalan(D, f0, f1, (x_d0, y_d, 0), (x_d1, y_d, 0), langkah=18, ayun=0.15, lengan=False, rotz=RZ)
    for j, f in enumerate(range(f0, f1, 10)):                          # tangan naik-turun kecil (menulis baris)
        pose(D, f, dur=8, overshoot=0, handL=(0.2 * (j % 2), 0, 0))
    lihat(D, f0 + 40, yaw=0.0, pitch=0.0, dur=14); lihat(D, f1 - 30, yaw=0.6, dur=12)
    # kemajuan tulisan = posisi x tangan di papan
    kp = OBJ["kemajuan"]
    for f in (a, f0, (f0 + f1) // 2, f1, b):
        scn.frame_set(f); bpy.context.view_layer.update()
        hx = (D["handL"].matrix_world @ Vector((0, 0, -0.08))).x
        P._key(kp, f, max(0.0, min(1.02, (hx - x_kiri) / lebar)), False)
    P._key(kp, 1, 0.0, True); P._key(kp, RANGE["5a"][0], 0.0, True); P._key(kp, a - 1, 0.0, True)
    lihat(TKH["jas1"], a + 4, yaw=-0.8, dur=12)
    cam("5b", (pc.x - 1.0, pc.y - 2.7, 1.2), (pc.x - 0.05, pc.y, 1.05), 35, keys_loc=[(1.0, (pc.x - 0.85, pc.y - 2.6, 1.2))])


def bangun():
    bangun_dunia(); bangun_tokoh(); bangun_shot()
