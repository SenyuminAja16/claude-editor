"""Set ROMUSHA — proyek rel kereta di bukit hutan Jawa, 1942–1945.
5d  dari jauh: lereng bukit dipotong, pekerja kurus memikul batu & bantalan rel, mandor berseragam; LD daun pisang; siang berkabut.
5e  dekat: tangan & kaki mengangkat keranjang batu (tanpa wajah dekat).
5f  deretan nisan kayu sederhana di samping rel di bawah pohon, seorang ibu menunduk dari jauh; sore redup.
5g  desa & sawah Jawa senja, rel jauh di kaki bukit; kamera mundur pelan.
Rel memanjang di X pada y=0 (tanggul z=0..1), bukit naik ke +Y, sawah & desa di −Y.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
from suasana import kelapa, pisang, rumah, kabut

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.0, vinyet=0.4, hangat=0.08, hidup=0.22)
TZ = 1.0   # puncak tanggul rel


def _keranjang(nama, loc=(0, 0, 0), parent=None):
    root = empty(nama, loc, parent)
    G(cyl(nama + "_b", 0.24, 0.28, (0, 0, 0.14), mat_textured("anyaman", "#a88a58", "#7a6038", "cloth", 40, rough=0.9), r2=0.3, parent=root, seg=16), 0.003)
    for k in range(6):
        sphere(f"{nama}_batu{k}", 0.08, (0.12 * math.cos(k), 0.12 * math.sin(k), 0.28), mat("batu_kali", "#7a7670", rough=0.9), parent=root, seg=8)
    return root


def _pekerja(nama, loc, rz, rr, beban="keranjang"):
    P = T(nama, loc, rz, kulit=rr.choice(("#8a5a3a", "#7a4e30", "#9a6a46")),
          baju=rr.choice(("#8a7a5a", "#6a5e48", "#a09070")), celana=rr.choice(("#6a5a44", "#4a4038", "#7a6a50")), rambut="#1a1410", tinggi=0.95, topi="straw" if rr.random() < 0.4 else None)
    if beban == "keranjang":
        kr = _keranjang(nama + "_kr", (0, 0, 0)); kr.parent = P["head"]; kr.location = (0, 0, 0.22)
        pose(P, 1, dur=1, overshoot=0, tahan=False, shL=(0, 0, -2.6), shR=(0, 0, 2.6), elL=1.0, elR=1.0)
    elif beban == "bantalan":
        bt = box(nama + "_bantalan", (2.0, 0.22, 0.14), (0, 0, 0), mat_textured("kayu_bantalan", "#6a4a2e", "#3e2a18", "wood", 3), bevel=0.01)
        bt.parent = P["head"]; bt.location = (0, 0, 0.2)
        pose(P, 1, dur=1, overshoot=0, tahan=False, shL=(0, 0, -2.5), shR=(0, 0, 2.5), elL=1.1, elR=1.1)
    return P


def _rel(nama, x0, x1, y=0.0, z=TZ):
    besi = mat("rel_besi", "#5a5450", metal=0.8, rough=0.4)
    kayu = mat_textured("kayu_bantalan", "#6a4a2e", "#3e2a18", "wood", 3)
    for sy in (-0.53, 0.53):
        box(f"{nama}_rel{sy}", (x1 - x0, 0.07, 0.12), ((x0 + x1) / 2, y + sy, z + 0.2), besi, bevel=0.005)
    x = x0
    while x < x1:
        box(f"{nama}_bt{int(x * 10)}", (0.22, 2.0, 0.14), (x, y, z + 0.07), kayu, bevel=0.01); x += 0.75


def bangun():
    rr = random.Random(45)
    w = Z.langit_nishita("siang", kuat=1.1)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    per_shot(sky, "sun_elevation", {"5f": math.radians(14), "5g": math.radians(7)}, bawaan=math.radians(60))
    sun = matahari("mentari", 4.0, "#fff2dc", (math.radians(30), 0, math.radians(30)), sudut=0.03)
    per_shot(sun, "rotation_euler", {"5f": (math.radians(76), 0, math.radians(-60)), "5g": (math.radians(82), 0, math.radians(-80))},
             bawaan=(math.radians(30), 0, math.radians(30)))
    per_shot(sun.data, "energy", {"5f": 3.2, "5g": 3.4}, bawaan=4.0)
    per_shot(sun.data, "color", {"5f": (1.0, 0.75, 0.5), "5g": (1.0, 0.5, 0.25)}, bawaan=(1.0, 0.95, 0.85))
    # tanah: sawah di −Y, tanggul rel, lereng bukit di +Y (dipotong)
    Z.tanah("dataran", (900, 600), loc=(0, -300, 0), aid="Ground054", tint="#6a6a3a", kuat=0.6, skala=0.12)
    tg = Z.mat_foto("tanah_tanggul", "Ground054", 0.3, tint="#8a6a48", tint_kuat=0.6)
    G(box("tanggul", (900, 6, TZ * 2), (0, 0, 0), tg, bevel=0.4), 0.0)
    _rel("rel", -150, 150)
    G(box("potongan_lereng", (900, 4, 5), (0, 5.2, 0.5), tg, rot=(0.5, 0, 0), bevel=0.3), 0.0)
    from set_PEARL import _gunung_hijau
    gn = _gunung_hijau("bukit_hutan", -900, 900, 6, 700, tinggi=320, nx=140, ny=60, seed=11)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    def tinggi_di(x, y):
        hit, loc, *_ = scn.ray_cast(dg, Vector((x, y, 2000)), Vector((0, 0, -1)))
        return loc.z if hit else 0.0
    m_daun = [mat(f"daun_hutan{i}", c, rough=0.85) for i, c in enumerate(("#3a6a2e", "#2e5a26", "#4a7a34", "#56803a"))]
    m_btg = mat("batang_hutan", "#4a3a2a")
    for k in range(700):                                       # hutan di lereng (ikut permukaan bukit)
        x, y = rr.uniform(-200, 200), rr.uniform(9, 140)
        z = tinggi_di(x, y) - 0.5
        cyl(f"btg{k}", 0.3, 6, (x, y, z + 3), m_btg, r2=0.2, bevel=0, seg=8)
        G(sphere(f"daun{k}", rr.uniform(3, 5.5), (x, y, z + 7.5), m_daun[k % 4], scale=(1, 1, 0.8), seg=12), 0.006)
    pisang("pisang_LD", (-24, -12, 0.0), s=1.7)
    kb = kabut("kabut_siang", (900, 900, 120), (0, 100, 50), kepadatan=0.0025, warna="#e0dccc"); tampak_shot(kb, ["5d", "5e"])
    for k in range(10):
        pisang(f"pisang{k}", (rr.uniform(-60, 60), rr.uniform(-12, -6), 0.0), s=rr.uniform(1.0, 1.4))
    # tumpukan batu & bantalan
    for k in range(4):
        for j in range(12):
            sphere(f"tumpuk{k}_{j}", rr.uniform(0.2, 0.35), (-30 + k * 20 + rr.uniform(-1, 1), 3.2 + rr.uniform(-0.6, 0.6), TZ + rr.uniform(0, 0.6)),
                   mat("batu_kali", "#7a7670", rough=0.9), seg=8)
    # pekerja: barisan memikul batu & bantalan sepanjang tanggul; mandor
    import tokoh as TK
    a, b, _ = RANGE["5d"]
    for k in range(22):
        x0 = -40 + k * 3.6 + rr.uniform(-0.8, 0.8); y0 = rr.choice((-1.8, 2.2)) + rr.uniform(-0.3, 0.3)
        arah = 1 if k % 2 else -1
        P = _pekerja(f"Romusha{k}", (x0, y0, TZ), -arah * math.pi / 2, rr, beban="bantalan" if k % 5 == 0 else "keranjang")
        TK.jalan(P, a - 20, b + 20, (x0, y0, TZ), (x0 + arah * 7, y0, TZ), langkah=20, lengan=False)
    MD = Z.tentara("Mandor", (6, -3.6, TZ), math.pi * 0.85, "jp", senjata=False)
    pose(MD, 1, dur=1, overshoot=0, tahan=False, shR=(-0.6, 0.3, 0), elR=1.4, shL=(0.2, 0, 0))
    # 5e: pekerja dekat (tangan & kaki mengangkat keranjang)
    a2, b2, _ = RANGE["5e"]
    PE = T("RomushaDekat", (40, 1.9, TZ), 0.0, kulit="#7a4e30", baju="#6a5e48", celana="#4a4038", rambut="#1a1410")
    kr = _keranjang("kr_dekat", (40.0, 1.45, TZ))
    pose(PE, a2, dur=1, overshoot=0, tahan=False, spine=(0.7, 0, 0), knL=0.9, knR=0.9, hipL=(-0.8, 0, 0), hipR=(-0.8, 0, 0), shL=(-1.3, 0, 0), shR=(-1.3, 0, 0),
         elL=0.2, elR=0.2, tinggi=-0.25)
    pose(PE, a2 + int((b2 - a2) * 0.45), dur=24, spine=(0.15, 0, 0), knL=0.1, knR=0.1, hipL=(-0.1, 0, 0), hipR=(-0.1, 0, 0), shL=(-0.9, 0, 0), shR=(-0.9, 0, 0),
         elL=0.6, elR=0.6, tinggi=0)
    kunci(kr, "location", [(a2 + int((b2 - a2) * 0.45), (40.0, 1.45, TZ)), (a2 + int((b2 - a2) * 0.45) + 24, (40.0, 1.5, TZ + 0.55))])
    # 5f: nisan kayu di samping rel di bawah pohon, ibu menunduk dari jauh
    NX = 110.0
    cyl("pohon_besar_b", 0.9, 9, (NX - 9, -10, 4.5), m_btg, r2=0.6, seg=14)
    G(sphere("pohon_besar_d", 7.0, (NX - 9, -10, 11), mat("daun_beringin", "#2e4a26", rough=0.85), scale=(1.2, 1.2, 0.75), seg=20), 0.01)
    kayu_n = mat_textured("kayu_nisan", "#c8b490", "#9a8460", "wood", 4, rough=0.9)
    for k in range(9):
        x = NX - 4 + k * 1.3 + rr.uniform(-0.15, 0.15)
        G(box(f"nisan{k}", (0.22, 0.07, 0.95), (x, -4.2 + rr.uniform(-0.2, 0.2), 0.47), kayu_n, rot=(rr.uniform(-0.08, 0.08), rr.uniform(-0.1, 0.1), 0), bevel=0.01), 0.002)
        G(sphere(f"gundukan{k}", 1.0, (x, -4.9, 0), mat("tanah_gundukan", "#6a5038"), scale=(0.45, 1.0, 0.2), seg=12), 0.002)
    IB = T("Ibu", (NX - 7, -7.5, 0), -math.pi * 0.35, kulit="#8a5a3a", baju="#5a4a6a", celana="#6a4a3a", rambut="#1a1410")
    pose(IB, 1, dur=1, overshoot=0, tahan=False, spine=(0.35, 0, 0), shL=(-0.5, 0, 0), shR=(-0.5, 0, 0), elL=1.4, elR=1.4)
    # 5g: desa & sawah senja
    for k in range(20):
        x, y = rr.uniform(-110, 110), rr.uniform(-115, -65)
        rumah(f"desa{k}", (x, y, 0), rr.uniform(6, 9), rr.uniform(5, 7), 3.0,
              mat_textured("bilik_bambu", "#b09a6a", "#8a7448", "cloth", 6), Z.mat_foto("genteng_desa", "RoofingTiles006", 1.2, tint="#8a4a32", tint_kuat=0.5),
              rotz=rr.uniform(-0.3, 0.3), genteng=True)
        kelapa(f"kelapa_d{k}", (x + rr.uniform(-6, 6), y + rr.uniform(4, 8), 0), tinggi=rr.uniform(8, 12), condong=0.2, arah=rr.uniform(0, 6.28))
    air = mat("air_sawah", "#4e6a6a", rough=0.12, spec=0.5)
    pmt = box("pematang_dasar", (300, 46, 0.12), (0, -33, 0.0), Z.mat_foto("pematang", "Ground054", 0.2, tint="#6a5a3a", tint_kuat=0.6), bevel=0)
    for i in range(10):
        for j in range(3):
            c = (-135 + i * 30, -17 - j * 15.5)
            if (i + j) % 3:
                box(f"petak{i}_{j}", (28.6, 14.2, 0.05), (c[0], c[1], 0.08), air, bevel=0)
                Z.rumput(f"padi{i}_{j}", (c[0], c[1], 0.05), (27, 13), n=700, tinggi=(0.25, 0.45), warna=("#6a9a3a", "#7aaa44", "#5a8a32"), seed=i * 7 + j)
            else:
                box(f"petak{i}_{j}", (28.6, 14.2, 0.05), (c[0], c[1], 0.08), mat("padi_tua", "#8a9a3a", rough=0.85), bevel=0)
                Z.rumput(f"padi{i}_{j}", (c[0], c[1], 0.05), (27, 13), n=420, tinggi=(0.5, 0.8), warna=("#a0a040", "#8a9a3a", "#b0a848"), seed=i * 7 + j)
    # kamera
    cam("5d", (-30, -15, 5), (4, 3, 2.5), 30, keys_loc=[(1.0, (-27, -15.5, 5))], goyang=0.002)
    fk = empty("fokus_kr", (40, 1.45, TZ + 0.2))
    cam("5e", (41.2, 0.75, TZ + 0.5), (40.0, 1.45, TZ + 0.2), 40, dof=(fk, 2.8), goyang=0.003)
    cam("5f", (NX + 6, -9.5, 1.3), (NX - 2, -4.6, 0.7), 32, keys_loc=[(1.0, (NX + 5.4, -9.2, 1.3))], goyang=0.002)
    cam("5g", (10, -125, 14), (0, 0, 30), 26, keys_loc=[(1.0, (10, -165, 20))], goyang=0.002)
