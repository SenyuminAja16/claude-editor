"""Set C — ruang keluarga apartemen Jepang, Desember 1997 (3a, 3b) & 1998 (1c, 5c) + C′ luar apartemen malam 1997 (2a, 3c).
Satuan meter, skala tokoh rig (tokoh dewasa ±2,1 m dengan kepala besar; anak = skala 0,68).

DALAM (titik asal): TV tabung di atas lemari rendah (y −1,6) menghadap +Y; anak duduk di zabuton dekat TV (y −0,85, 1997) atau
lebih jauh (1998); chabudai (0,35, 0,35) dengan makan malam, ayah (timur, membaca koran) & ibu (barat). Shoji di dinding belakang
(y 2,4), jendela + kalender Desember 1997 di dinding kiri (x −2,4), lampu gantung bulat bertali tarik di atas chabudai.
LUAR (x0 = 60): blok apartemen 5 lantai (fasad y 0), balkon, jalan sempit, tiang listrik & kabel, mesin minuman, lampu jalan,
ambulans putih bergaris merah (lampu atap MENYALA TETAP), petugas medis, tetangga di balkon.
ATURAN TANPA KEDIP: 3b = semburat merah ↔ biru LAMBAT (±1,5 perubahan/dtk, warna lembut, kuat cahaya tetap) dari layar TV yang
tidak terlihat (kamera di balik TV). Lampu ambulans tidak berkedip.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}; TKH = {}
X0 = 60.0                                            # luar apartemen
TV = Vector((0.0, -1.6, 0.0)); TV_Z = 0.3            # lemari TV rendah (layar setinggi mata anak duduk)
CHAB = Vector((0.3, 0.8, 0.0))
LAMPU_G = Vector((0.3, 0.8, 2.05))
TALI = Vector((0.12, 0.58, 1.02))                     # ujung tali tarik (bisa dijangkau tokoh berdiri: bahu ±0,93)
LANTAI = dict(hipL=(-1.9, 0, 0.25), hipR=(-1.9, 0, -0.25), knL=1.3, knR=1.3, tinggi=-0.32)    # duduk di zabuton 0,07
ANAK_DEKAT = (0.0, -0.85, 0.0); ANAK_JAUH = (0.15, -0.32, 0.0)
DALAM = ["1c", "3a", "3b", "5c"]; LUAR = ["2a", "3c"]
FOKUS = (X0 + 1.6, 6.0)                              # jendela lantai 3 tempat siluet anak (2a)


def zabuton(nama, loc, rz=0.0, s=1.0, warna="#7a3b5a"):
    """Bantal duduk di bawah pinggul, digeser ke belakang tokoh (kaki tokoh di lantai, di depan bantal). rz = arah tokoh."""
    loc = (loc[0] + 0.16 * s * math.sin(rz + math.pi), loc[1] - 0.16 * s * math.cos(rz + math.pi))
    G(box(nama, (0.5 * s, 0.42 * s, 0.07 * s), (loc[0], loc[1], 0.035 * s), mat_textured("zabuton_" + warna, warna, "#5f2c46", "cloth", 9, rough=0.9),
          rot=(0, 0, rz), bevel=0.025 * s), 0.006)


# ================================================================ dalam
def bangun_dalam():
    L = Langit("#0c1220", "#152038", "#0b1120", 0.3); OBJ["langit"] = L
    tat = P.mat_ubin("tatami", "#c9c48a", "#c1bb7f", "#3f4a2a", 0.9, rough=0.85)
    G(box("tatami", (4.8, 4.8, 0.1), (0, 0.05, -0.05), tat, bevel=0))
    plester = mat_textured("plester", "#e6dcc6", "#ddd2ba", "cloth", 3, rough=0.9)
    box("dinding_depan", (4.8, 0.1, 2.6), (0, -2.35, 1.3), plester, bevel=0)
    box("dinding_kiri", (0.1, 4.8, 2.6), (-2.4, 0.05, 1.3), plester, bevel=0)
    box("dinding_kanan", (0.1, 4.8, 2.6), (2.4, 0.05, 1.3), plester, bevel=0)
    box("dinding_blk_kiri", (1.4, 0.1, 2.6), (-1.7, 2.45, 1.3), plester, bevel=0)
    box("dinding_blk_kanan", (1.4, 0.1, 2.6), (1.7, 2.45, 1.3), plester, bevel=0)
    box("dinding_blk_atas", (2.0, 0.1, 0.6), (0, 2.45, 2.3), plester, bevel=0)
    box("plafon", (4.8, 4.8, 0.06), (0, 0.05, 2.62), mat_textured("plafon_kayu", "#b08a5f", "#9c774f", "wood", 2, rough=0.7), bevel=0)
    kayu = mat_textured("kayu_rumah", "#7a5232", "#654229", "wood", 4, rough=0.55)
    for nm, sz, lc in (("nageshi_depan", (4.8, 0.06, 0.1), (0, -2.29, 2.0)), ("nageshi_kiri", (0.06, 4.8, 0.1), (-2.34, 0.05, 2.0)),
                       ("nageshi_kanan", (0.06, 4.8, 0.1), (2.34, 0.05, 2.0)), ("nageshi_blk", (4.8, 0.06, 0.1), (0, 2.39, 2.0))):
        G(box(nm, sz, lc, kayu, bevel=0.005), 0.006)
    for x in (-2.33, 2.33):
        for y in (-2.28, 2.38): G(box("tiang_rumah", (0.1, 0.1, 2.6), (x, y, 1.3), kayu, bevel=0.005), 0.006)
    for nm, sz, lc in (("habaki_depan", (4.8, 0.02, 0.06), (0, -2.3, 0.03)), ("habaki_kiri", (0.02, 4.8, 0.06), (-2.35, 0.05, 0.03)),
                       ("habaki_kanan", (0.02, 4.8, 0.06), (2.35, 0.05, 0.03))):
        box(nm, sz, lc, kayu, bevel=0)
    # ---- shoji (dinding belakang, x −1…1): kertas putih bercahaya hangat dari ruang sebelah + kisi kayu
    kertas = mat("kertas_shoji", "#f4efe2", rough=0.9, emit="#ffe8c4", strength=0.5)
    for i, x in enumerate((-0.5, 0.5)):
        sj = empty(f"shoji{i}", (x, 2.44 - i * 0.04, 0))
        box(f"shoji{i}_kertas", (1.0, 0.01, 2.0), (0, 0, 1.0), kertas, parent=sj, bevel=0)
        for k in range(5): G(box("kisi_v", (0.025, 0.03, 2.0), (-0.5 + k * 0.25, -0.01, 1.0), kayu, parent=sj, bevel=0), 0.004)
        for k in range(9): G(box("kisi_h", (1.0, 0.03, 0.025), (0, -0.01, 0.02 + k * 0.245), kayu, parent=sj, bevel=0), 0.004)
    lampu("ruang_sebelah", "AREA", 60, "#ffd9a8", (0, 3.2, 1.3), ukuran=2.0)
    # ---- jendela kiri (tirai) + kalender Desember 1997
    G(box("kusen_jendela", (0.08, 1.5, 1.2), (-2.36, -1.1, 1.35), kayu, bevel=0.01), 0.006)
    jw = box("kaca_jendela", (0.02, 1.4, 1.1), (-2.34, -1.1, 1.35), mat("luar_jendela", "#1b2a48", emit="#22365c", strength=0.6), bevel=0)
    OBJ["kaca_jendela"] = jw
    trs = mat_textured("tirai_jp", "#a8b89a", "#97a889", "cloth", 16, rough=0.95)
    for sy in (-1, 1):
        for k in range(4): G(cyl("tirai", 0.045, 1.5, (-2.28, -1.1 + sy * (0.62 + k * 0.06), 1.3), trs, bevel=0), 0.006)
    kal = bidang("kalender", 0.42, 0.574, (-2.34, 0.35, 1.45), mat_gambar("img_kalender", tekstur("kalender_1997.png"), emit=0.08), rot=(0, 0, -math.pi / 2))
    OBJ["kalender"] = kal
    # ---- TV tabung + lemari rendah + rak kaset
    lem = mat_textured("lemari_tv", "#5e4330", "#4c3524", "wood", 3, rough=0.5)
    G(box("lemari_tv", (1.1, 0.5, TV_Z), (TV.x, TV.y - 0.05, TV_Z / 2), lem, bevel=0.02), 0.008)
    for x in (-0.27, 0.27): box("pintu_lemari", (0.5, 0.01, TV_Z - 0.1), (TV.x + x, TV.y + 0.205, TV_Z / 2), mat("pintu_lemari", "#6a4c37", rough=0.5), bevel=0.005)
    Tv = P.tv_tabung("tv", (TV.x, TV.y, TV_Z), rotz=math.pi, s=1.0); OBJ["tv"] = Tv
    Ly = P.layar_multi("tv_layar", Tv["w"], Tv["h"], (0, 0, 0), ["kartun.png", "kartun_ledak.png", "kartun_teks.png"], parent=Tv["layar"], kuat=1.3)
    OBJ["layar"] = Ly
    rk = mat_textured("rak_jp", "#8a6a4a", "#76583c", "wood", 3, rough=0.6)
    for z in (0.02, 0.4, 0.78): G(box("rak_kaset", (0.5, 0.3, 0.03), (1.15, -2.1, z), rk, bevel=0.005), 0.005)
    for sx in (-0.25, 0.25): G(box("rak_kaset_sisi", (0.03, 0.3, 0.8), (1.15 + sx, -2.1, 0.4), rk, bevel=0.005), 0.005)
    rr = random.Random(11)
    for z in (0.05, 0.43):
        for k in range(7):
            box("kaset", (0.03, 0.19, 0.11), (0.95 + k * 0.06, -2.08, z + 0.055), mat(f"kaset{k % 3}", ("#1d1d20", "#2a3a6a", "#7a2a2a")[k % 3], rough=0.5), bevel=0.003)
    P.tanaman("tanaman_jp", (-1.15, -2.0, 0), s=0.6, pot="#8a5a3a")
    G(sphere("daruma", 0.09, (1.15, -2.1, 0.92), mat("daruma", "#c8261d", rough=0.4), scale=(1, 0.95, 1.05)), 0.004)
    # ---- chabudai + makan malam, zabuton, mainan
    P.chabudai("chabudai", tuple(CHAB), 0.0)
    for nm, (x, y), w, rz in (("zab_ayah", (1.1, 0.83), "#3a5a7a", -math.pi / 2), ("zab_ibu", (-0.55, 1.05), "#7a3b5a", math.pi / 2 + 0.3),
                              ("zab_anak_meja", (0.3, 1.62), "#5a7a3a", math.pi)):
        zabuton(nm, (x, y), rz, warna=w)
    mn = mat("balok_mainan", "#e2a04a", rough=0.5)
    for i, (x, y, c) in enumerate(((-0.75, -0.5, "#e2a04a"), (-0.68, -0.38, "#2a62b5"), (-0.72, -0.44, "#c8261d"))):
        G(box("balok", (0.09, 0.09, 0.09), (x, y, 0.045 + (0.09 if i == 2 else 0)), mat(f"balok{i}", c, rough=0.5), rot=(0, 0, i * 0.4), bevel=0.01), 0.004)
    G(sphere("bola_mainan", 0.1, (0.85, -0.7, 0.1), mat_textured("bola", "#c8261d", "#f4f1ea", "brick", 6, rough=0.4)), 0.004)
    mb = empty("mobil_mainan", (-0.4, 1.6, 0)); mb.rotation_euler = (0, 0, 0.8)
    G(box("mobil_mainan_b", (0.2, 0.1, 0.06), (0, 0, 0.05), mat("mobil_mainan", "#2a62b5", rough=0.4), parent=mb, bevel=0.015), 0.004)
    for sx in (-0.06, 0.06):
        for sy in (-0.05, 0.05): cyl("roda_mainan", 0.022, 0.02, (sx, sy, 0.022), mat("ban", "#1d1d1f"), rot=(math.pi / 2, 0, 0), parent=mb, bevel=0)
    # ---- lampu gantung bulat (kertas) + tali tarik
    kab = mat("kabel_gantung", "#2a2a2c")
    rod("kabel_lampu", (LAMPU_G.x, LAMPU_G.y, 2.62), (LAMPU_G.x, LAMPU_G.y, LAMPU_G.z + 0.18), 0.008, kab)
    mt = mat("kap_gantung", "#f6efe0", rough=0.9, emit="#ffe2b0", strength=0.0)
    G(sphere("kap_gantung", 0.26, tuple(LAMPU_G), mt, scale=(1, 1, 0.82), seg=32), 0.008)
    for z in (-0.12, 0.0, 0.12): torus("rusuk_kap", 0.262 * math.sqrt(1 - (z / (0.26 * 0.82)) ** 2), 0.004, (LAMPU_G.x, LAMPU_G.y, LAMPU_G.z + z), mat("rusuk", "#d9cdb4"))
    tali = rod("tali_gantung", (TALI.x, TALI.y, LAMPU_G.z - 0.12), (TALI.x, TALI.y, TALI.z + 0.02), 0.004, mat("tali_g", "#c9b07a"))
    cyl("bandul_g", 0.014, 0.04, (TALI.x, TALI.y, TALI.z), mat("bandul_g", "#c9b07a", metal=0.5), parent=tali, bevel=0)
    OBJ["tali"] = tali
    lg = lampu("lampu_gantung", "POINT", 60, "#ffd9a8", (LAMPU_G.x, LAMPU_G.y, LAMPU_G.z - 0.05), ukuran=0.2)
    OBJ["lg"] = lg; OBJ["kap_emisi"] = mt.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    # ---- cahaya: TV (biru; 3b semburat merah↔biru lambat), jendela, isi
    lt = lampu("cahaya_tv", "AREA", 40, "#8fb4ff", (TV.x, TV.y + 0.32, TV_Z + 0.27), ukuran=0.45); arahkan(lt, (0, 0.5, 0.8))
    lt.data.specular_factor = 0.3; OBJ["lt"] = lt
    lj = lampu("cahaya_jendela", "AREA", 25, "#7f9fdc", (-2.9, -1.1, 1.4), ukuran=1.4); arahkan(lj, (0, -0.4, 0.6)); OBJ["lj"] = lj
    isi = lampu("isi_dalam", "AREA", 35, "#c9b8a0", (0.6, 0.8, 2.5), ukuran=3.0); arahkan(isi, (0, -0.3, 0.5)); OBJ["isi"] = isi


BAJU_ANAK = "#d9583b"


def bangun_tokoh_dalam():
    TKH["anak"] = A = T("Anak", ANAK_DEKAT, 0.0, kulit="#f0c8a0", baju=BAJU_ANAK, celana="#2f3b6e", rambut="#141210", tinggi=0.68, seed=61)
    TKH["ayah"] = Y = T("Ayah", (1.1, 0.83, 0), -math.pi / 2, kulit="#e8bf98", baju="#c9cfd6", celana="#3b3f4a", rambut="#1b1b1b", seed=62)
    TKH["ibu"] = I = T("Ibu", (-0.55, 1.05, 0), math.pi / 2 + 0.3, kulit="#f0c8a0", baju="#b07a8a", celana="#4a3a4a", rambut="#141210",
                       gaya_rambut="bun", seed=63)
    for Q, extra in ((A, dict(shR=(-0.7, 0.1, 0), elR=1.2, shL=(-0.3, 0.1, 0), elL=0.5)),
                     (Y, dict(shL=(-1.35, 0.2, 0.1), elL=0.8, shR=(-1.35, 0.2, -0.1), elR=0.8, neck=(0.2, 0, 0))),
                     (I, dict(shL=(-0.9, 0.1, 0), elL=1.3, shR=(-0.8, 0.1, 0), elR=1.1, neck=(0.25, 0, 0)))):
        seketika(Q, F0, **LANTAI, **extra)
    # celemek ibu
    G(sphere("celemek", 1.0, (0, -0.06, 0.12), mat("celemek", "#f2e6c8", rough=0.8), scale=(0.2, 0.15, 0.25), parent=I["spine"]), 0.008)
    # sumpit di tangan anak, mangkuk di tangan ibu, koran ayah
    scn.frame_set(F0 + 2); bpy.context.view_layer.update()
    sp = rod("sumpit_anak", (0, 0, 0), (0, -0.2, 0.05), 0.006, mat("sumpit", "#5a3a22")); P.pegang(A, "R", sp, dz=-0.03)
    mk = cyl("mangkuk_ibu", 0.07, 0.06, (0, 0, 0), mat("mangkuk_ibu", "#f2ede4", rough=0.3), r2=0.045); P.pegang(I, "L", mk, dz=-0.02)
    hL = Y["handL"].matrix_world.translation; hR = Y["handR"].matrix_world.translation
    kr = bidang("koran", 0.62, 0.44, tuple((hL + hR) / 2 + Vector((0, 0, 0.12))), mat_textured("koran", "#e8e4da", "#cfcabd", "brick", 18, rough=0.9))
    P.hadapkan(kr, Y["head"].matrix_world.translation)
    kr.rotation_euler.rotate_axis("Z", math.pi)                     # sisi depan koran ke arah luar (kamera), bukan ke wajah ayah
    P.tempel_tangan(Y, "R", kr, F0 + 2); OBJ["koran"] = kr
    ekspresi_seketika(Y, F0, "fokus"); ekspresi_seketika(I, F0, "senyum"); ekspresi_seketika(A, F0, "terpana")
    # zabuton anak ikut bergeser bersama anak (5c)
    zabuton("zab_anak", ANAK_DEKAT, 0.0, s=0.68, warna="#c86f3a")
    zb = bpy.data.objects["zab_anak"]; scn.frame_set(F0); bpy.context.view_layer.update()
    mw = zb.matrix_world.copy(); zb.parent = A["root"]; zb.matrix_parent_inverse = A["root"].matrix_world.inverted(); zb.matrix_world = mw


# ================================================================ luar (C′)
def bangun_luar():
    x0 = X0
    asp = mat_textured("aspal_jp", "#3a3c40", "#2f3135", "cloth", 3, rough=0.9)
    box("jalan", (60, 9.0, 0.1), (x0, -6.0, -0.05), asp, bevel=0)
    box("trotoar_jp", (60, 1.6, 0.02), (x0, -1.9, 0.0), mat("trotoar_jp", "#8a8780", rough=0.85), bevel=0)
    putih = mat("marka_jp", "#e8e6e0", rough=0.6)
    for y in (-2.85, -9.2): box("garis_tepi", (60, 0.12, 0.01), (x0, y, 0.005), putih, bevel=0)
    box("tanah_seberang", (60, 8, 0.1), (x0, -14.5, -0.04), mat("tanah_seberang", "#2a2c28", rough=0.95), bevel=0)
    # ---- blok apartemen 5 lantai × 8 teluk
    beton = mat_textured("beton_apt", "#c9c4b8", "#bbb5a8", "cloth", 2, rough=0.85)
    # badan gedung di belakang (y 3…10) + dinding muka berupa kisi (ambang, tiang antar-jendela): jendela fokus terbuka ke ruang di baliknya
    G(box("apt_badan", (26.0, 7.0, 15.6), (x0, 6.5, 7.8), beton, bevel=0.05), 0.03)
    for sx in (-1, 1): G(box("apt_sisi", (0.2, 3.0, 15.6), (x0 + sx * 12.9, 1.5, 7.8), beton, bevel=0.02), 0.02)
    for lt in range(5):
        z0 = lt * 3.0
        box("ambang_bawah", (26.0, 0.2, 0.25), (x0, 0.1, z0 + 0.125), beton, bevel=0)
        box("ambang_atas", (26.0, 0.2, 0.75), (x0, 0.1, z0 + 2.625), beton, bevel=0)
        for k in range(9): box("tiang_muka", (0.8, 0.2, 2.0), (x0 - 12.8 + k * 3.2, 0.1, z0 + 1.25), beton, bevel=0)
    G(box("apt_atap", (26.4, 10.4, 0.4), (x0, 5.0, 15.8), mat("atap_apt", "#8a8f96", rough=0.7), bevel=0.05), 0.02)
    pagar = mat("pagar_balkon", "#d9d6cf", rough=0.6)
    rr = random.Random(17)
    jendela = mat("jendela_gelap", "#141a24", rough=0.2)
    for lt in range(5):
        z0 = lt * 3.0
        if lt > 0:
            G(box("balkon_lantai", (26.0, 1.3, 0.18), (x0, -0.65, z0), beton, bevel=0.02), 0.012)
            for zr in (0.35, 0.65, 0.98):                          # pagar besi berjeruji (tembus pandang, siluet jendela terlihat)
                rod("pagar_rel", (x0 - 13, -1.27, z0 + zr), (x0 + 13, -1.27, z0 + zr), 0.025 if zr > 0.9 else 0.012, pagar, seg=8)
            for k in range(27): G(box("pagar_tiang", (0.05, 0.05, 1.0), (x0 - 13 + k, -1.27, z0 + 0.5), pagar, bevel=0.005), 0.005)
            box("pagar_dasar", (26.0, 0.1, 0.18), (x0, -1.27, z0 + 0.09), beton, bevel=0.01)
            for k in range(9): G(box("sekat_balkon", (0.12, 1.3, 1.8), (x0 - 12.8 + k * 3.2, -0.65, z0 + 1.0), beton, bevel=0.01), 0.008)
        for bay in range(8):
            x = x0 + (bay - 3.5) * 3.2
            fokus = (lt == 2 and bay == 4)
            if lt == 0 and bay in (2, 3):
                continue
            w = rr.random()
            if fokus:
                c, kuat = "#6f9cff", 0.0
            elif w < 0.55:
                c, kuat = ("#6f9cff", rr.uniform(1.2, 2.2))       # cahaya TV biru (malam itu jutaan rumah menonton)
            elif w < 0.8:
                c, kuat = ("#ffcf8a", rr.uniform(1.0, 1.8))
            else:
                c, kuat = ("#141a24", 0.0)
            mk = mat("kusen_apt", "#9aa0a6", rough=0.4, metal=0.5)
            if fokus:                                               # bingkai saja (lubang terbuka ke ruang di baliknya)
                for dx, dz, w, h in ((0, 1.0, 2.5, 0.06), (0, -1.0, 2.5, 0.06), (-1.22, 0, 0.06, 2.06), (1.22, 0, 0.06, 2.06), (0, 0, 0.05, 2.0)):
                    box("kusen_fokus", (w, 0.08, h), (x + dx, -0.02, z0 + 1.25 + dz), mk, bevel=0.005)
            else:
                box("kusen_apt", (2.5, 0.08, 2.1), (x, -0.02, z0 + 1.25), mk, bevel=0.01)
            if not fokus:
                box("kaca_apt", (2.4, 0.02, 2.0), (x, -0.07, z0 + 1.25), mat(f"jendela_{c}_{round(kuat, 1)}", c, emit=c if kuat else None, strength=kuat, rough=0.3), bevel=0)
                if rr.random() < 0.4:                           # tirai setengah
                    box("tirai_apt", (1.0, 0.02, 1.9), (x + rr.choice((-0.65, 0.65)), -0.09, z0 + 1.28), mat("tirai_apt", "#d9cbb0", rough=0.9, emit="#ffd9a0", strength=0.4 if kuat else 0.0), bevel=0)
            if lt > 0 and rr.random() < 0.45 and not fokus:    # jemuran
                rod("galah", (x - 1.2, -1.05, z0 + 2.3), (x + 1.2, -1.05, z0 + 2.3), 0.015, mat("galah", "#b9bec4", metal=0.7))
                for j in range(rr.randint(2, 4)):
                    bidang("cucian", 0.35, 0.5, (x - 0.9 + j * 0.55, -1.06, z0 + 1.98), mat(f"cucian{j % 4}", ("#e8e6e0", "#8fb4d9", "#e2a04a", "#c86f8f")[j % 4], rough=0.9), rot=(0, 0, rr.uniform(-0.1, 0.1)))
    # pintu masuk (lantai dasar teluk 2–3)
    G(box("lobi_apt", (5.0, 0.2, 2.6), (x0 - 1.6, -0.05, 1.3), mat("lobi_apt", "#ffe2b0", emit="#ffd9a0", strength=1.6), bevel=0), 0.01)
    G(box("kanopi_apt", (5.6, 1.8, 0.2), (x0 - 1.6, -0.9, 2.8), beton, bevel=0.02), 0.01)
    lampu("lampu_lobi", "AREA", 300, "#ffd9a0", (x0 - 1.6, -1.2, 2.6), ukuran=2.0)
    # ---- jendela fokus (lantai 3, teluk 4): ruang dalam kecil, TV menghadap +X, anak duduk dekat TV (siluet)
    fx, fz = FOKUS
    box("kaca_fokus", (2.4, 0.02, 2.0), (fx, -0.07, fz + 1.25), mat_alpha("kaca_fokus", "#cfe0f0", 0.12, rough=0.05), bevel=0)
    box("ruang_fokus_lantai", (3.0, 3.0, 0.05), (fx, 1.5, fz + 0.02), mat("tatami_luar", "#a8a070", rough=0.9), bevel=0)
    box("ruang_fokus_blk", (3.0, 0.05, 2.6), (fx, 2.8, fz + 1.3), mat("dinding_fokus", "#cfc6b0", rough=0.9), bevel=0)
    for sx in (-1, 1): box("ruang_fokus_sisi", (0.05, 3.0, 2.6), (fx + sx * 1.48, 1.5, fz + 1.3), mat("dinding_fokus", "#cfc6b0"), bevel=0)
    box("ruang_fokus_plafon", (3.0, 3.0, 0.05), (fx, 1.5, fz + 2.6), mat("dinding_fokus", "#cfc6b0"), bevel=0)
    G(box("lemari_fokus", (0.45, 0.8, 0.5), (fx - 1.15, 1.3, fz + 0.25), mat("lemari_fokus", "#4c3524", rough=0.5), bevel=0.02), 0.006)
    Tf = P.tv_tabung("tv_fokus", (fx - 1.1, 1.3, fz + 0.5), rotz=math.pi / 2, s=0.8)
    P.layar_multi("tv_fokus_layar", Tf["w"], Tf["h"], (0, 0, 0), ["kartun.png"], parent=Tf["layar"], kuat=1.6)
    lampu("isi_fokus", "POINT", 25, "#9fb8ff", (fx + 0.6, 1.8, fz + 2.2), ukuran=0.4)
    lf = lampu("cahaya_tv_fokus", "AREA", 160, "#7fa8ff", (fx - 0.75, 1.3, fz + 0.75), ukuran=0.5); arahkan(lf, (fx + 1.0, 1.6, fz + 0.9))
    TKH["anak_fokus"] = Af = T("AnakFokus", (fx - 0.3, 1.25, fz), -math.pi / 2, kulit="#f0c8a0", baju=BAJU_ANAK, celana="#2f3b6e", tinggi=0.68, seed=71)
    seketika(Af, F0, **LANTAI, shR=(-0.4, 0.1, 0), elR=0.8, shL=(-0.4, 0.1, 0), elL=0.8)
    G(box("zab_fokus", (0.5 * 0.68, 0.42 * 0.68, 0.048), (fx - 0.3 - 0.11, 1.25, fz + 0.024), mat("zab_fokus", "#c86f3a", rough=0.9), bevel=0.015), 0.005)
    # ---- tiang listrik + kabel, lampu jalan, mesin minuman, sepeda
    tiang = mat("tiang_listrik", "#9a9890", rough=0.8)
    kabel = mat("kabel_listrik", "#1a1a1c", rough=0.6)
    tiangs = [x0 - 14, x0 - 2.5, x0 + 9, x0 + 20]
    for tx in tiangs:
        G(cyl("tiang_listrik", 0.16, 10.0, (tx, -3.2, 5.0), tiang, r2=0.12, seg=16), 0.015)
        G(box("lengan_tiang", (1.4, 0.1, 0.1), (tx, -3.2, 9.2), tiang, bevel=0.01), 0.008)
        G(cyl("trafo", 0.25, 0.7, (tx + 0.3, -3.0, 7.6), mat("trafo", "#7a7f86", rough=0.5)), 0.008) if tx == x0 - 2.5 else None
        ll = lampu("lampu_jalan", "SPOT", 700, "#ffcf8a", (tx - 0.9, -3.6, 5.4)); arahkan(ll, (tx - 0.6, -4.8, 0)); ll.data.spot_size = 1.6; ll.data.spot_blend = 0.7
        G(box("kap_lampu_jalan", (0.4, 0.18, 0.1), (tx - 0.9, -3.6, 5.5), mat("kap_jalan", "#3a3a3e"), bevel=0.02), 0.006)
        box("bohlam_jalan", (0.3, 0.1, 0.02), (tx - 0.9, -3.6, 5.44), mat("bohlam", "#fff1c8", emit="#ffd99a", strength=10), bevel=0)
        rod("lengan_lampu", (tx, -3.2, 5.6), (tx - 0.9, -3.6, 5.55), 0.03, tiang)
    for z, dy in ((9.0, 0.0), (8.6, 0.2), (8.2, -0.25), (7.4, 0.35)):
        for t0, t1 in zip(tiangs, tiangs[1:]):
            for k in range(6):                                   # kabel melengkung (6 ruas)
                u0, u1 = k / 6, (k + 1) / 6
                sag = lambda u: -0.45 * 4 * u * (1 - u)
                rod("kabel", (t0 + (t1 - t0) * u0, -3.2 + dy, z + sag(u0)), (t0 + (t1 - t0) * u1, -3.2 + dy, z + sag(u1)), 0.012, kabel, seg=6)
    OBJ["vending"] = P.vending("vending", (x0 - 5.0, -2.2, 0), rotz=0.0)
    P.vending("vending2", (x0 - 6.0, -2.2, 0), rotz=0.0)
    for i, x in enumerate((x0 + 4.2, x0 + 4.9, x0 + 5.6)):          # sepeda (sederhana)
        sb = empty("sepeda", (x, -1.8, 0)); sb.rotation_euler = (0, 0, math.pi / 2 + 0.15)
        for sy in (-0.5, 0.5): torus("roda_sepeda", 0.33, 0.025, (0, sy, 0.35), mat("ban", "#1d1d1f"), rot=(0, math.pi / 2, 0), parent=sb)
        rod("rangka_sepeda", (0, -0.5, 0.35), (0, 0.5, 0.35), 0.025, mat(f"sepeda{i}", ("#c8261d", "#2a62b5", "#e8e6e0")[i], metal=0.4), parent=sb)
        rod("stang", (0, -0.45, 0.35), (0, -0.4, 1.0), 0.02, mat("stang", "#9aa0a6", metal=0.7), parent=sb)
        G(box("sadel", (0.12, 0.25, 0.06), (0, 0.25, 0.85), mat("sadel", "#1d1d1f"), parent=sb, bevel=0.02), 0.004)
        rod("tiang_sadel", (0, 0.25, 0.35), (0, 0.25, 0.82), 0.02, mat("stang", "#9aa0a6"), parent=sb)
    # gedung seberang (latar 2a gelap), pagar
    for i, x in enumerate(range(-24, 30, 9)):
        h = 6 + (i * 5) % 7
        G(box("seberang_jp", (8, 6, h), (x0 + x, -21.0, h / 2), mat(f"seberang_jp{i % 2}", ("#3a3c44", "#44464e")[i % 2], rough=0.8), bevel=0.05), 0.02)
    # ---- ambulans + petugas (3c)
    Am = P.ambulans("ambulans", (x0 + 2.4, -5.6, 0), rotz=math.pi / 2); OBJ["ambulans"] = Am
    lampu("isi_luar", "AREA", 1800, "#5a6a90", (x0, -16, 14), ukuran=14)
    # ---- langit malam: bulan
    bulan = sphere("bulan", 1.2, (x0 + 30, 60, 38), mat("bulan", "#f4f1e6", emit="#f4f1e6", strength=4.0))


def bangun_tokoh_luar():
    x0 = X0
    # ibu menggendong anak berselimut, petugas medis, tetangga di balkon (semua tampak di 3c saja)
    TKH["ibu_l"] = I = T("IbuLuar", (x0 - 1.6, -1.4, 0), 0.15, kulit="#f0c8a0", baju="#b07a8a", celana="#4a3a4a", rambut="#141210",
                         gaya_rambut="bun", seed=63)
    G(sphere("celemek_l", 1.0, (0, -0.06, 0.12), mat("celemek", "#f2e6c8"), scale=(0.2, 0.15, 0.25), parent=I["spine"]), 0.008)
    seketika(I, F0, shL=(-1.25, 0.25, 0.3), elL=1.5, shR=(-1.15, 0.2, -0.4), elR=1.6, spine=(-0.08, 0, 0))
    TKH["anak_l"] = A = T("AnakGendong", (0, 0, 0), 0.0, kulit="#f0c8a0", baju=BAJU_ANAK, celana="#2f3b6e", tinggi=0.68, seed=72, parent=I["spine"])
    A["root"].location = (0.12, -0.42, -0.05); A["root"].rotation_euler = (0.0, -1.25, 0.15)
    seketika(A, F0, hipL=(-1.4, 0, 0), hipR=(-1.4, 0, 0), knL=1.7, knR=1.7, shL=(-0.4, 0.1, 0), elL=1.2, shR=(-0.6, 0.1, 0), elR=1.4, neck=(0.2, 0.3, 0))
    ekspresi_seketika(A, F0, "meringis")
    G(sphere("selimut", 1.0, (0.05, 0.0, 0.35), mat_textured("selimut", "#e9d8a6", "#d9c690", "cloth", 8, rough=0.95), scale=(0.27, 0.24, 0.52), parent=A["body"]), 0.008)
    # petugas medis: seragam abu-biru, helm putih
    TKH["medis"] = []
    for i, (x, y, rz) in enumerate(((x0 - 1.25, -5.95, math.pi - 0.3), (x0 - 0.45, -6.95, -0.9))):
        Q = T(f"Medis{i}", (x, y, 0), rz, kulit=("#e8bf98", "#d9a87c")[i], baju="#5f7a94", celana="#3b4a5a", rambut="#1b1b1b", seed=80 + i)
        G(sphere(f"helm{i}", 0.37, (0, 0.01, 0.06), mat("helm", "#f4f4f2", rough=0.3), parent=Q["head"], cut=lambda c: c.z < 0.02), 0.008)
        G(sphere(f"pita_seragam{i}", 1.0, (0, -0.02, 0.2), mat("pita_reflektif", "#d9d9d0", rough=0.3, emit="#9a9a90", strength=0.3), scale=(0.255, 0.2, 0.03), parent=Q["spine"]), 0.004)
        TKH["medis"].append(Q)
    seketika(TKH["medis"][0], F0, shL=(-0.9, 0.15, 0), elL=0.8, shR=(-0.9, 0.15, 0), elR=0.8)
    # tetangga di balkon (lantai 2 & 3), menengok ke bawah
    TKH["tetangga"] = []
    for i, (bay, lt, kul, bj) in enumerate(((1, 1, "#e8bf98", "#4f7cac"), (3, 2, "#f0c8a0", "#7a5c8e"), (6, 1, "#d9a87c", "#2f8f6f"))):
        x = x0 + (bay - 3.5) * 3.2 + 0.3
        Q = T(f"Tetangga{i}", (x, -0.75, lt * 3.0 + 0.09), 0.0, kulit=kul, baju=bj, celana="#3b3f4a", rambut="#1b1b1b",
              gaya_rambut=("short", "bun", "side")[i], seed=90 + i)
        seketika(Q, F0, shL=(-0.6, 0.1, 0), elL=0.9, shR=(-0.6, 0.1, 0), elR=0.9, spine=(0.15, 0, 0), neck=(0.35, 0, 0.0))
        ekspresi_seketika(Q, F0, "khawatir")
        TKH["tetangga"].append(Q)


# ================================================================ shot
def bangun_shot():
    A, Y, I = TKH["anak"], TKH["ayah"], TKH["ibu"]; Ly = OBJ["layar"]; Tv = OBJ["tv"]
    Lg = OBJ["langit"]
    # langit per shot (malam 1997 / siang-sore 1998)
    Lg.atur({"1c": ("#c9d9ea", "#9fc3e6", "#6f9fd0", 0.9), "5c": ("#e6c9a0", "#c9b6a0", "#8f9fc0", 0.6),
             "2a": ("#1a2440", "#22325a", "#101830", 0.6), "3c": ("#1a2440", "#22325a", "#101830", 0.6)}, bawaan=("#0c1220", "#152038", "#0b1120", 0.3))
    jw = OBJ["kaca_jendela"].data.materials[0].node_tree.nodes["Principled BSDF"]
    per_shot(jw.inputs["Emission Color"], "default_value", lambda n: (*lin("#bcd6f2" if n in ("1c", "5c") else "#22365c"), 1))
    per_shot(jw.inputs["Emission Strength"], "default_value", lambda n: 1.4 if n in ("1c", "5c") else 0.6)
    per_shot(OBJ["lj"].data, "energy", lambda n: 160 if n in ("1c", "5c") else 25)
    per_shot(OBJ["lj"].data, "color", lambda n: lin("#fff1dc") if n in ("1c", "5c") else lin("#7f9fdc"))
    per_shot(OBJ["isi"].data, "energy", lambda n: 90 if n == "1c" else (55 if n == "5c" else 35))
    per_shot(OBJ["lt"].data, "energy", lambda n: {"3a": 30, "3b": 14}.get(n, 12))
    # lampu gantung: 1997 menyala hangat; 1c terang; 5c padam lalu ditarik ibu
    lg = OBJ["lg"].data; ke = OBJ["kap_emisi"]
    a5, b5, _ = RANGE["5c"]; f_tarik = K("5c", "diingatkan") - 4
    kunci(lg, "energy", [(1, 60), (RANGE["1c"][0], 170), (RANGE["3a"][0], 60), (a5, 0), (f_tarik, 170)], interp="CONSTANT")
    P.kunci_nilai(ke, [(1, 1.2), (RANGE["1c"][0], 3.0), (RANGE["3a"][0], 1.2), (a5, 0.0), (f_tarik, 3.0)], konstan=True)
    tampak_shot(OBJ["kalender"], ["3a", "3b"])
    # layar TV: 1c/5c kartun + tulisan pojok; 3a kartun; 3b ledakan (layar tak terlihat dari balik TV)
    P.tampil(Ly, 2, RANGE["1c"][0]); P.tampil(Ly, 0, RANGE["3a"][0]); P.tampil(Ly, 1, RANGE["3b"][0])
    P.tampil(Ly, 0, a5); P.lebur(Ly, 2, K("5c", "tonton") - 6, K("5c", "tonton") + 10)      # tulisan pojok muncul pelan (gema 1c)
    # ---------- 1c (1998): anak duduk agak jauh, TV dengan ikon ⚠ + tulisan di pojok
    a, b, _ = RANGE["1c"]
    pindah(A, a, ANAK_JAUH, 0.0); seketika(A, a, shR=(-0.3, 0.1, 0), elR=0.5)
    ekspresi_seketika(A, a, "senyum")
    tampak_shot(I["root"], ["3a", "5c"])
    cam("1c", (1.0, 0.6, 1.1), (-0.15, -1.0, 0.5), 35, keys_loc=[(1.0, (0.92, 0.48, 1.06))], dof=(Tv["layar"], 5.6))
    # ---------- 3a: makan malam; dolly dari orang tua ke anak yang menonton dekat sekali
    a, b, _ = RANGE["3a"]
    pindah(A, a, ANAK_DEKAT, 0.0); seketika(A, a, shR=(-0.7, 0.1, 0), elR=1.2); ekspresi_seketika(A, a, "terpana")
    lihat_seketika(A, a, yaw=0.0, pitch=-0.15)
    lihat(I, a + 30, yaw=-0.5, pitch=0.1, dur=12); ekspresi(I, a + 34, "senyum", dur=8)
    pose(Y, a + 60, dur=20, overshoot=0, neck=(0.15, 0, 0))
    lihat(I, a + 100, yaw=0.0, pitch=0.25, dur=12)
    # dari balik bantal anak yang kosong (utara), maju di antara ayah & ibu (jarak kepala ≥ 0,95 m) ke anak di depan TV
    cam("3a", (0.3, 2.25, 2.15), (0.25, 0.2, 0.45), 28, keys_loc=[(1.0, (0.5, -0.05, 1.5))], keys_tgt=[(1.0, (0.0, -0.95, 0.6))],
        dof=(A["head"], 6.0))
    # ---------- 3b: dari balik TV — semburat merah↔biru LAMBAT di wajah & dinding; mengerjap, menyipit, memegang kening
    a, b, _ = RANGE["3b"]
    lt = OBJ["lt"].data
    f_m = K("3b", "berkedip") - 6                                   # mulai semburat saat "layar berkedip merah dan biru"
    keys = [(a, lin("#8fb4ff"))]
    f = f_m; merah = True
    while f < b:
        keys.append((f, (1.0, 0.62, 0.66) if merah else (0.6, 0.7, 1.0))); merah = not merah; f += 16   # 1,5 perubahan/dtk
    kunci(lt, "color", [(1, lin("#8fb4ff"))] + keys + [(b + 1, lin("#8fb4ff"))])
    lihat_seketika(A, a, yaw=0.0, pitch=-0.15); ekspresi_seketika(A, a, "terpana")
    for k, df in enumerate((6, 16)): kedip(A, f_m + df)
    ekspresi(A, f_m + 18, "meringis", dur=10)
    # tunduk sedikit dulu (wajah tetap kena cahaya TV), lalu tangan naik pelan ke pelipis dan ditahan sampai akhir shot
    pose(A, f_m + 24, dur=14, overshoot=0, neck=(0.12, 0, 0.05))
    scn.frame_set(f_m + 44); bpy.context.view_layer.update()
    kening = A["head"].matrix_world @ Vector((0.27, -0.14, 0.02))     # pelipis (lengan anak pendek, kepala kartun besar)
    P.raih(A, "R", kening, f_m + 26, dur=16, ujung=(0, 0, -0.06), spine=(0.06, 0, 0))
    cam("3b", (0.75, -1.75, 0.75), (0.0, -0.82, 0.64), 42, dof=(A["head"], 2.8))
    # ---------- 5c (1998): ibu menarik tali lampu (kamar terang), anak bergeser mundur menjauh dari TV
    a, b, _ = RANGE["5c"]
    pindah(I, a, (-0.2, 0.22, 0), 2.45)                               # berdiri di samping chabudai, dekat tali lampu
    seketika(I, a, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0, knR=0, tinggi=0.0, shL=(-0.2, 0.1, 0), elL=0.3, shR=(-0.2, 0.1, 0), elR=0.3, neck=(0, 0, 0))
    ekspresi_seketika(I, a, "senyum")
    scn.frame_set(a); bpy.context.view_layer.update()
    tl = OBJ["tali"]; ujung = TALI.copy()
    lihat(I, a + 2, yaw=0.0, pitch=-0.5, dur=10)
    P.raih(I, "R", ujung, f_tarik - 16, dur=12, ujung=(0, 0, -0.06), spine=(0.05, 0, -0.3))
    P.raih(I, "R", ujung + Vector((0, 0, -0.06)), f_tarik - 3, dur=3, ujung=(0, 0, -0.06), overshoot=0)
    kunci(tl, "location", [(1, tuple(tl.location)), (f_tarik - 3, tuple(tl.location)), (f_tarik, tuple(tl.location + Vector((0, 0, -0.06)))),
                           (f_tarik + 6, tuple(tl.location))])
    pose(I, f_tarik + 6, dur=14, shR=(-0.2, 0.1, 0), elR=0.3)
    # sesudah menarik: berbalik (langkah di tempat) menghadap anak, menunduk menatapnya
    jalan(I, f_tarik + 20, f_tarik + 32, (-0.2, 0.22, 0), (-0.2, 0.22, 0), langkah=6, ayun=0.15, lengan=False, rotz=0.57)
    lihat(I, f_tarik + 22, yaw=0.0, pitch=0.35, dur=12)
    pindah(A, a, ANAK_DEKAT, 0.0); seketika(A, a, shR=(-0.3, 0.1, 0), elR=0.5, shL=(-0.3, 0.1, 0), elL=0.5); ekspresi_seketika(A, a, "netral")
    f_g = K("5c", "jauh") - 30
    kunci(A["root"], "location", [(f_g, ANAK_DEKAT), (f_g + 36, ANAK_JAUH)])     # bergeser mundur (duduk)
    pose(A, f_g, dur=8, overshoot=0, shL=(-0.1, 0.3, 0), elL=0.2, shR=(-0.1, 0.3, 0), elR=0.2, spine=(-0.12, 0, 0))
    pose(A, f_g + 36, dur=10, shL=(-0.3, 0.1, 0), elL=0.5, shR=(-0.3, 0.1, 0), elR=0.5, spine=(0, 0, 0))
    ekspresi(A, f_g + 40, "senyum", dur=10)
    tampak_shot(Y["root"], ["3a"]); tampak_shot(OBJ["koran"], ["3a"])        # 1998 sore: ayah belum pulang
    # dari timur: tali tampak di samping wajah ibu (bukan memotongnya); anak, TV, ibu satu bingkai
    cam("5c", (2.2, 0.95, 1.45), (-0.15, -0.35, 0.75), 26, keys_loc=[(1.0, (2.1, 0.75, 1.4))], keys_tgt=[(1.0, (-0.2, -0.38, 0.65))])


def bangun_shot_luar():
    x0 = X0; fx, fz = FOKUS
    I = TKH["ibu_l"]; Am = OBJ["ambulans"]
    ikut = [TKH["ibu_l"]["root"]] + [Q["root"] for Q in TKH["medis"]] + [Q["root"] for Q in TKH["tetangga"]] + [Am["root"]]
    for r in ikut: tampak_shot(r, ["3c"])
    tampak_shot(TKH["anak_fokus"]["root"], ["2a"])
    # ---------- 2a: blok apartemen malam, jendela biru TV; kamera naik & mendekat ke satu jendela (siluet anak dekat TV)
    a, b, _ = RANGE["2a"]
    lihat(TKH["anak_fokus"], a + 40, yaw=0.0, pitch=-0.1, dur=10)
    cam("2a", (fx - 0.6, -16.0, 1.7), (fx, 0.0, 6.6), 24, keys_loc=[(0.45, (fx - 0.3, -11.0, 5.0)), (1.0, (fx + 0.1, -3.7, 7.75))],
        keys_tgt=[(1.0, (fx - 0.35, 1.2, fz + 0.72))])
    # ---------- 3c: ambulans berhenti (lampu tetap), ibu menggendong anak ke petugas; tetangga menengok
    a, b, _ = RANGE["3c"]
    P.rute(I, a + 4, [(x0 - 1.6, -1.4, 0), (x0 - 1.25, -3.6, 0), (x0 - 1.45, -4.85, 0)], kec=0.75, jeda=6, lengan=False)
    M0, M1 = TKH["medis"]
    lihat(M0, a + 30, yaw=0.4, pitch=0.1, dur=10)
    pose(M0, a + 70, dur=14, shL=(-1.3, 0.2, 0), elL=0.6, shR=(-1.3, 0.2, 0), elR=0.6)        # menyambut
    lihat(M1, a + 20, yaw=0.8, dur=12)
    kunci(Am["pintu"], "rotation_euler", [(1, (0, 0, 0)), (a + 6, (0, 0, 0)), (a + 30, (0, 0, -1.0))])
    for i, Q in enumerate(TKH["tetangga"]): lihat(Q, a + 10 + i * 14, yaw=(0.3, -0.2, -0.5)[i], pitch=0.4, dur=12)
    cam("3c", (x0 - 5.0, -10.5, 3.0), (x0 - 0.7, -3.9, 1.3), 28, keys_loc=[(1.0, (x0 - 4.8, -10.3, 3.6))], keys_tgt=[(1.0, (x0 - 0.7, -3.7, 1.8))])


def bangun():
    bangun_dalam(); bangun_tokoh_dalam(); bangun_luar(); bangun_tokoh_luar(); bangun_shot(); bangun_shot_luar()
