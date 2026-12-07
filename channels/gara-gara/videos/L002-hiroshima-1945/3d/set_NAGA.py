"""Set NAGA — pelabuhan & galangan Jepang 1930-an (babak 1: 2b 2c 2d). Shot Nagasaki 1945 (20f–20l, 24g–24h) ditambahkan di babak 3/4.

2b  "Jepang negeri yang lagi kuat-kuatnya. Pabriknya banyak, tentaranya besar": galangan dari bukit — lambung kapal perang di landasan
    luncur + perancah, derek kisi, cerobong pabrik berasap, pekerja; LD atap genteng rumah pekerja.
2c  "minyak, besi, baja … dibeli dari luar": dermaga — kapal dagang asing menurunkan drum minyak & bijih besi, buruh mendorong gerobak.
2d  "mengambil tanah tetangganya. Manchuria diduduki": dermaga yang sama — tentara naik kapal angkut, peti berlabel 満洲 MANCHURIA.
Dermaga sepanjang X di y=0 (permukaan z=1.5), laut y>0, darat y<0. Galangan di x −140…−60.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2, vinyet=0.35, hangat=0.05, hidup=0.3)
DZ = 1.5


def _derek_kisi(nama, loc, tinggi=24, lengan=18, rz=0.0, m=None):
    """Derek menara kisi (gaya galangan 1930-an): tiang kisi + lengan kisi + kabel & kait."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = m or mat("besi_derek", "#4a4038", rough=0.6, metal=0.4)
    w = 1.6
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(f"{nama}_kaki{sx}{sy}", (sx * w / 2, sy * w / 2, 0), (sx * w / 2, sy * w / 2, tinggi), 0.09, m, parent=root, seg=6)
    for k in range(int(tinggi / 2)):
        z0, z1 = k * 2, k * 2 + 2
        for sx, sy, tx, ty in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
            rod(f"{nama}_sil{k}{sx}{sy}", (sx * w / 2, sy * w / 2, z0), (tx * w / 2, ty * w / 2, z1), 0.04, m, parent=root, seg=4)
    for s in (-0.5, 0.5):
        rod(f"{nama}_lengan{s}", (0, s, tinggi), (lengan, s * 0.3, tinggi + 1.5), 0.08, m, parent=root, seg=6)
    rod(f"{nama}_lengan_b", (-5, 0, tinggi), (0, 0, tinggi), 0.12, m, parent=root, seg=6)
    G(box(f"{nama}_pemberat", (2.5, 2.0, 2.0), (-5.5, 0, tinggi - 0.5), mat("beton_derek", "#6a6660", rough=0.8), parent=root, bevel=0.05), 0.01)
    G(box(f"{nama}_kabin", (2.2, 2.2, 2.0), (0.8, 0, tinggi - 1.5), m, parent=root, bevel=0.05), 0.01)
    kait = empty(f"{nama}_kait", (lengan - 1, 0, tinggi - 10), root)
    rod(f"{nama}_kabel", (lengan - 1, 0, tinggi + 1.2), (lengan - 1, 0, tinggi - 10), 0.025, mat("kabel_baja", "#1a1a1a"), parent=root)
    return root, kait


def _cerobong(nama, loc, tinggi=32, r=1.6):
    m = Z.mat_foto("bata_cerobong", "Bricks105", 2.5, tint="#6a4a3c", tint_kuat=0.5, kotor=0.5)
    G(cyl(nama, r, tinggi, (loc[0], loc[1], tinggi / 2), m, r2=r * 0.75, seg=24, bevel=0), 0.01)
    torus(nama + "_cincin", r * 0.78, 0.15, (loc[0], loc[1], tinggi - 1.0), mat("besi_cincin", "#2a2622"))
    return (loc[0], loc[1], tinggi + 1)


def _pabrik(nama, loc, w, d, h, rz=0.0):
    """Gedung pabrik bata beratap gergaji (saw-tooth) dengan jendela kaca di sisi tegak."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    m = Z.mat_foto("bata_pabrik", "Bricks097", 2.0, tint="#7a5a4a", tint_kuat=0.45, kotor=0.5)
    G(box(nama + "_dinding", (w, d, h), (0, 0, h / 2), m, parent=root, bevel=0.05), 0.012)
    atap = Z.mat_foto("seng_pabrik", "CorrugatedSteel005", 0.5, tint="#5a5450", tint_kuat=0.5, karat=0.4)
    n = max(2, int(w / 6)); lw = w / n
    for k in range(n):
        x = -w / 2 + lw * (k + 0.5)
        G(box(f"{nama}_gigi{k}", (lw, d, 0.15), (x - lw * 0.1, 0, h + 1.2), atap, rot=(0, -0.42, 0), parent=root, bevel=0.02), 0.008)
        box(f"{nama}_kaca{k}", (0.1, d * 0.98, 2.2), (x + lw * 0.42, 0, h + 1.1), mat("kaca_pabrik", "#6a7a7e", rough=0.2), parent=root, bevel=0)
    for k in range(int(w / 3)):
        box(f"{nama}_jdl{k}", (1.4, 0.1, 2.2), (-w / 2 + 1.5 + k * 3, -d / 2 - 0.02, h * 0.55), mat("kaca_pabrik_gelap", "#2a3234", rough=0.2), parent=root, bevel=0)
    return root


def _lambung_perang(nama, loc, L=120, B=16, H=11, rz=0.0, miring=0.035):
    """Lambung kapal perang abu-abu yang sedang dibangun di landasan luncur (haluan +X), sebagian pelat belum terpasang."""
    root = empty(nama, loc); root.rotation_euler = (0, -miring, rz)
    abu = mat("cat_perang", "#8a9094", rough=0.45, metal=0.2); merah = mat("antikarat", "#7a3a2a", rough=0.6)
    me = bpy.data.meshes.new(nama + "_m")
    prof = [(-L / 2, 0.45), (-L * 0.3, 1.0), (L * 0.25, 1.0), (L * 0.42, 0.6), (L / 2, 0.0)]
    v = []; f = []
    for i, (x, sb) in enumerate(prof):
        for (yy, zz) in ((-B / 2 * sb, H), (-B / 2 * sb * 0.7, 1.5), (0, 0), (B / 2 * sb * 0.7, 1.5), (B / 2 * sb, H)):
            v.append((x, yy, zz))
    for i in range(len(prof) - 1):
        for j in range(4):
            a = i * 5 + j; f.append((a, a + 1, a + 6, a + 5))
    me.from_pydata(v, [], f); me.update()
    o = link(bpy.data.objects.new(nama + "_lambung", me)); o.parent = root
    o.data.materials.append(abu); o.data.materials.append(merah)
    for p in o.data.polygons:
        p.material_index = 1 if p.center.z < 4 else 0
    sol = o.modifiers.new("tebal", "SOLIDIFY"); sol.thickness = 0.4
    G(o, 0.03)
    # rusuk yang belum ditutup pelat di bagian buritan (terlihat 'sedang dibangun')
    for k in range(10):
        x = -L / 2 + 3 + k * 2.4
        torus(f"{nama}_rusuk{k}", B / 2 * 0.62, 0.18, (x, 0, H * 0.55), merah, rot=(0, math.pi / 2, 0), parent=root).scale = (1, 1, 1.25)
    # perancah kayu di kedua sisi
    kayu = Z.mat_foto("perancah", "Planks037A", 1.0, tint="#6a5038", tint_kuat=0.5)
    for sy in (-1, 1):
        for k in range(16):
            x = -L / 2 + 4 + k * 7.5
            rod(f"{nama}_tiang{sy}{k}", (x, sy * (B / 2 + 2.5), -2), (x, sy * (B / 2 + 2.5), H + 3), 0.15, kayu, parent=root, seg=5)
        for z in (2, 5.5, 9, 12):
            G(box(f"{nama}_papan{sy}{z}", (L - 6, 1.2, 0.12), (0, sy * (B / 2 + 2.0), z), kayu, parent=root, bevel=0), 0.008)
    return root


def bangun():
    rr = random.Random(77)
    w_ = Z.langit_nishita("siang", kuat=1.4)
    sun_ = matahari("mentari", 3.4, "#fff0d8", (math.radians(48), 0, math.radians(-140)), sudut=0.02)
    sky_ = ([n for n in w_.node_tree.nodes if n.type == "TEX_SKY"] or [None])[0]
    LT.laut("laut", pusat=(0, 120), spasial=60, ulang=8, resolusi=10, warna="#2a4a4e", warna_jauh="#2a4448", tinggi=0.25, angin=6, z=0.0)
    # darat & dermaga batu
    Z.tanah("darat", (900, 400), loc=(0, -200, 0.0), aid="PavingStones138", tint="#5a5650", kuat=0.75, skala=1.2)
    for o in bpy.data.objects:
        if o.name == "darat": o.location.z = DZ - 0.1
    batu = Z.mat_foto("dinding_dermaga", "Concrete034", 0.5, tint="#7a746a", tint_kuat=0.3, kotor=0.5, kotor_bawah=0.8)
    G(box("dermaga", (420, 2.0, DZ + 3), (40, -1.0, (DZ - 3) / 2), batu, bevel=0.05), 0.0)
    for k in range(40):
        x = -160 + k * 10
        G(cyl(f"bolard{k}", 0.25, 0.6, (x, -0.6, DZ + 0.3), mat("bolard", "#2a2a2a", metal=0.5), seg=12), 0.004)
    # galangan: landasan luncur + lambung kapal perang + derek + pabrik + cerobong
    G(box("landasan", (150, 30, 1.0), (-100, 8, DZ - 1.4), batu, rot=(0, -0.035, 0), bevel=0.1), 0.0)
    _lambung_perang("perang", (-100, 8, DZ + 0.5))
    for k, x in enumerate((-150, -115, -80)):
        _derek_kisi(f"derek_g{k}", (x, -6 if k % 2 else 24, DZ), tinggi=30, lengan=20, rz=math.pi / 2 if k % 2 else -math.pi / 2)
    baja_pelat = mat("pelat_baja", "#4a4a4c", rough=0.5, metal=0.5)
    for k in range(8):
        G(box(f"pelat{k}", (6, 2.5, 0.12 * (3 + k % 4)), (-75 - (k % 4) * 7, -14 - (k // 4) * 4, DZ + 0.06 * (3 + k % 4)), baja_pelat, bevel=0.02), 0.004)
    for k in range(6):
        P = T(f"PekerjaG{k}", (-78 - k * 4.5, -10.5 - (k % 2) * 1.0, DZ), rr.uniform(0, 6.2), kulit="#b8865e", baju=("#3a4a5a", "#5a5a4a")[k % 2], celana="#2a2a30", topi="cap")
    for k, (x, y, w, d, h) in enumerate(((-120, -40, 60, 24, 12), (-50, -45, 45, 22, 10), (-170, -60, 40, 20, 10), (10, -48, 50, 20, 9))):
        _pabrik(f"pabrik{k}", (x, y, DZ), w, d, h)
    a_all = RANGE["2b"][0]; b_all = RANGE["2d"][1]
    for k, (x, y) in enumerate(((-135, -55), (-128, -55), (-60, -60), (-180, -72))):
        top = _cerobong(f"cerobong{k}", (x, y), tinggi=30 + k * 2)
        PK.asap_terus(f"asap{k}", (top[0], top[1], DZ + top[2]), a_all, b_all, tiap=6, skala=2.2, seed=k + 3, naik=10, lebar=2.5,
                      warna=("#6a6660", "#7e7a74", "#58544e"), pijar=False, lembut=True, garis_asap=False)
    # rumah pekerja beratap genteng di bukit (LD 2b) + bukit
    G(sphere("bukit", 1.0, (-210, -200, -20), mat_textured("bukit_hijau", "#3e5030", "#2e3c24", "cloth", 0.6, rough=0.95), scale=(140, 90, 70), seg=40), 0.0)
    gent = Z.mat_foto("genteng_jp", "RoofingTiles006", 1.3, tint="#3a3a40", tint_kuat=0.6, kotor=0.3)
    dind = Z.mat_foto("kayu_rumah_jp", "PaintedWood008C", 0.9, tint="#6a5a48", tint_kuat=0.6, kotor=0.4)
    for k in range(10):
        x, y = -205 + rr.uniform(-25, 25), -150 + rr.uniform(-20, 20)
        z = -20 + 70 * math.sqrt(max(0, 1 - ((x + 210) / 140) ** 2 - ((y + 200) / 90) ** 2)) - 0.5
        Z.rumah(f"rumah_bukit{k}", (x, y, z), 7, 6, 3, dind, gent, rotz=rr.uniform(-0.3, 0.3), genteng=True)
    # --- dermaga: kapal dagang asing (tanpa bendera/tulisan) menurunkan drum & bijih besi
    K = LT.kapal_uap("dagang", lambung="#2a2c30", bawah="#6a2a22", garis_putih=False, rumah="#d8d0bc", lentera=False, layar=False, muatan=False)
    K["root"].location = (42, 9.0, 0.2)
    dr, kait = _derek_kisi("derek_d", (39, -3.5, DZ), tinggi=18, lengan=12, rz=math.pi / 2)
    # drum minyak bertumpuk & bijih besi di dermaga, gerobak dorong, buruh
    m_drum = [mat(f"drum{i}", c, rough=0.5, metal=0.4) for i, c in enumerate(("#6a2a22", "#3a4a3a", "#5a5a5e", "#2a3a5a"))]
    for k in range(48):
        i, j, t = k % 8, (k // 8) % 3, k // 24
        G(cyl(f"drum{k}", 0.3, 0.88, (35 + i * 0.66, -5 - j * 0.66, DZ + 0.44 + t * 0.9), m_drum[(k * 7) % 4], seg=16, bevel=0.02), 0.003)
    bijih = mat_textured("bijih_besi", "#5a3a2a", "#3a2a22", "cloth", 14, rough=0.95)
    for k in range(3):
        G(sphere(f"gunung_bijih{k}", 3.0, (48 + k * 7, -6, DZ - 0.6), bijih, scale=(1.4, 1.0, 0.6), seg=20), 0.006)
    drum_naik = cyl("drum_derek", 0.3, 0.88, (0, 0, 0), m_drum[0], seg=16, bevel=0.02); G(drum_naik, 0.003)
    drum_naik.parent = kait; drum_naik.location = (0, 0, -0.6)
    a2, b2, _ = RANGE["2c"]
    kunci(kait, "location", [(a2, (11, 0, 18 - 16)), (b2, (11, 0, 18 - 9))])
    m_kayu = mat_textured("kayu_gerobak", "#7a5a3a", "#5a4028", "wood", 5)
    buruh = []
    for k, (x0, x1, y) in enumerate(((20, 30, -3.2), (34, 24, -4.6), (44, 34, -3.0), (14, 22, -6.5))):
        g = empty(f"gerobak{k}", (x0, y, DZ))
        G(box(f"gerobak_b{k}", (1.2, 0.8, 0.4), (0.4, 0, 0.55), m_kayu, parent=g, bevel=0.02), 0.003)
        G(cyl(f"gerobak_r{k}", 0.3, 0.1, (0.9, 0, 0.3), mat("roda_kayu", "#4a3420"), rot=(math.pi / 2, 0, 0), parent=g, seg=16), 0.003)
        cyl(f"gerobak_isi{k}", 0.28, 0.8, (0.4, 0, 0.95), m_drum[k % 4], rot=(0, math.pi / 2, 0), parent=g, seg=14)
        g.rotation_euler.z = 0 if x1 > x0 else math.pi
        kunci(g, "location", [(a2 - 20, (x0, y, DZ)), (b2 + 10, (x1, y, DZ))], "LINEAR")
        P = T(f"Buruh{k}", (x0 - (0.9 if x1 > x0 else -0.9), y, DZ), -math.pi / 2 if x1 > x0 else math.pi / 2, kulit="#b8865e", baju=("#e8e0d0", "#5a6a7a", "#c9b89a", "#7a6a5a")[k],
              celana="#3a3a40", gaya_rambut="short", topi="straw" if k % 2 else None)
        p0 = (x0 - (0.9 if x1 > x0 else -0.9), y, DZ); p1 = (x1 - (0.9 if x1 > x0 else -0.9), y, DZ)
        import tokoh as TK
        TK.jalan(P, a2 - 20, b2 + 10, p0, p1, langkah=11)
        pose(P, a2 - 22, dur=1, overshoot=0, shL=(-0.9, 0.1, 0), shR=(-0.9, -0.1, 0), elL=0.3, elR=0.3)
        buruh.append(P)
    # LD 2c: gulungan tali tambat & drum dekat kamera
    rope_coil("tali_ld", (10.5, -1.6, DZ + 0.05), mat_textured("tali", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95), r=0.45)
    # --- 2d: peti 満洲 MANCHURIA, titian, tentara naik kapal
    label = mat_gambar("label_manchuria_m", tekstur("label_manchuria.png"), rough=0.9, alpha=True)
    kayu_peti = Z.mat_foto("kayu_peti", "Planks037A", 1.4, tint="#9a7a52", tint_kuat=0.4, kotor=0.4)
    for k in range(8):
        x, y, z = 32.2 + (k % 4) * 0.95, -2.3, DZ + 0.45 + (k // 4) * 0.92
        G(box(f"peti{k}", (0.9, 0.9, 0.9), (x, y, z), kayu_peti, bevel=0.02), 0.004)
        bidang(f"peti_label{k}", 0.78, 0.55, (x, y - 0.46, z), label)
    tit = empty("titian", (31, 1.5, DZ))
    G(box("titian_papan", (1.2, 9.0, 0.12), (0, 3.8, 1.6), kayu_peti, rot=(0.36, 0, 0), parent=tit, bevel=0.01), 0.004)
    for sx in (-0.6, 0.6):
        rod(f"titian_pegangan{sx}", (sx, -0.5, 1.0), (sx, 8.2, 5.2), 0.03, mat("pegangan_titian", "#3a3a38", metal=0.5), parent=tit)
    a3, b3, _ = RANGE["2d"]
    pasukan = []
    import tokoh as TK
    # antre di dermaga menghadap +X (rz=π/2), maju pelan 3 m sepanjang shot
    for i in range(8):
        x0 = 29.6 - i * 1.25
        P = Z.tentara(f"PrajuritD{i}", (x0, -1.8, DZ), math.pi / 2, "jp")
        TK.jalan(P, a3 - 10 + i * 4, b3 + 10, (x0, -1.8, DZ), (x0 + 1.3, -1.8, DZ), langkah=12)
        pasukan.append(P)
    # tiga orang sudah di titian, naik ke geladak (menghadap +Y, rz=π); z mengikuti kemiringan papan
    for i in range(3):
        y0 = 1.6 + i * 1.6; y1 = y0 + 2.0
        z = lambda y: DZ + (y - 1.0) * 0.376 + 0.05
        P = Z.tentara(f"PrajuritT{i}", (31.0, y0, z(y0)), math.pi, "jp")
        TK.jalan(P, a3 - 10, b3 + 10, (31.0, y0, z(y0)), (31.0, y1, z(y1)), langkah=12)
        pasukan.append(P)
    for P in pasukan: tampak_shot(P["root"], ["2d"])
    for k in range(4):                                     # buruh & gerobak tidak ikut di 2d (peti tetap terlihat)
        tampak_shot(bpy.data.objects[f"gerobak{k}"], ["2b", "2c"]); tampak_shot(buruh[k]["root"], ["2b", "2c"])
    pw = Z.tentara("PerwiraD", (29.0, -3.6, DZ), 0.4, "jp", senjata=False, baju="#7a6e4a")
    pose(pw, a3, dur=10, shR=(-1.3, 0.6, 0), elR=0.2); tampak_shot(pw["root"], ["2d"])
    # kamera
    cam("2b", (-40, 48, 26), (-110, -22, 10), 28, keys_loc=[(1.0, (-48, 50, 26))], keys_tgt=[(1.0, (-118, -22, 10))], goyang=0.002)
    cam("2c", (22.0, -12.0, DZ + 2.4), (40, 6, DZ + 4.0), 30, keys_loc=[(1.0, (24.0, -12.5, DZ + 2.4))], goyang=0.002)
    cam("2d", (24.0, -9.0, DZ + 1.4), (31.5, 0.0, DZ + 2.4), 28, keys_loc=[(1.0, (25.0, -8.6, DZ + 1.45))], goyang=0.002)
    import naga_b4
    naga_b4.bangun4(sky_, sun_)
