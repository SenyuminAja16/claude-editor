"""Set JKT — Jakarta, pagi 17 Agustus 1945, halaman rumah di Pegangsaan Timur (babak 4).
22f lebar: rumah berberanda, tiang bambu di halaman, kerumunan kecil; LD pagar & pohon; dorong.
22g dekat: mikrofon tua & kertas teks pendek dibacakan, dari belakang si pembaca (tanpa wajah).
22h tiang bambu: bendera merah putih naik, kerumunan memberi hormat; kamera rendah menengadah, naik.
Rumah di (0, 12) menghadap −Y; beranda y≈5; tiang bambu di (−3.5, −2); kerumunan y −3…−8.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
from suasana import rumah

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.1, vinyet=0.34, hangat=0.06, hidup=0.3)
TB = (-3.5, -2.0)               # tiang bambu
TT = 7.5                        # tinggi tiang


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def bendera_kain(nama, parent, w=1.5, h=1.0):
    me = bpy.data.meshes.new(nama + "_m"); n = 10; vs = []; fs = []
    for i in range(n + 1):
        u = i / n
        for z in (0, -h):
            vs.append((0.05 + u * w, 0.12 * math.sin(u * 5) * u, z - 0.15 * u * u))
    for i in range(n): a = i * 2; fs.append((a, a + 2, a + 3, a + 1))
    me.from_pydata(vs, [], fs); me.update()
    uv = me.uv_layers.new()
    for p in me.polygons:
        for li in p.loop_indices:
            vi = me.loops[li].vertex_index; uv.data[li].uv = ((vi // 2) / n, 1 - vi % 2)
    o = link(bpy.data.objects.new(nama, me)); o.parent = parent
    mm = mat_gambar("kain_bendera_mp", tekstur("bendera_mp.png"), rough=0.85); mm.use_backface_culling = False; o.data.materials.append(mm)
    for p in o.data.polygons: p.use_smooth = True
    return o


def bangun():
    rr = random.Random(1945)
    L = Langit("#e8e0cc", "#b0cce4", "#5a8ac0", 1.3)
    matahari("surya_jkt", 3.6, "#fff0d8", (math.radians(55), 0, math.radians(-25)), sudut=0.03)
    Z.tanah("halaman_jkt", (160, 160), loc=(0, 0, 0), aid="Ground054", tint="#7a7a4a", kuat=0.55, skala=0.2)
    Z.rumput("rumput_jkt", (0, -12, 0), (30, 10), n=500, tinggi=(0.15, 0.35), warna=("#6a7a3a", "#5a6a32", "#7a8a44"), seed=4)
    # rumah berberanda bergaya kolonial
    dind = mat_textured("plester_jkt", "#efe8d8", "#d8d0bc", "cloth", 1.5, rough=0.8)
    gent = Z.mat_foto("genteng_jkt", "RoofingTiles006", 1.2, tint="#8a4a32", tint_kuat=0.5, kotor=0.3)
    rumah("rumah_pegangsaan", (0, 12, 0), 16, 10, 4.2, dind, gent, genteng=True)
    tegel = mat_textured("tegel_jkt", "#c8b8a0", "#a89880", "noise", 4, rough=0.6)
    G(box("beranda_jkt", (12, 4, 0.45), (0, 5.0, 0.225), tegel, bevel=0.02), 0.004)
    G(box("tangga_jkt", (3, 0.8, 0.22), (0, 2.6, 0.11), tegel, bevel=0.02), 0.004)
    G(box("atap_beranda_jkt", (12.6, 4.6, 0.2), (0, 5.0, 4.0), gent, rot=(0.1, 0, 0), bevel=0.02), 0.004)
    for k, x in enumerate((-5.5, -3.0, 3.0, 5.5)):
        G(cyl(f"tiang_beranda_jkt{k}", 0.15, 3.5, (x, 3.3, 2.2), mat("tiang_putih", "#efeae0"), seg=16), 0.004)
    for sx in (-1, 1):                                                   # jendela krepyak hijau
        for j in range(2):
            box(f"krepyak{sx}{j}", (1.1, 0.08, 1.6), (sx * (4.5 + j * 2.0), 6.98, 2.0), mat("krepyak_hijau", "#3a6a4a", rough=0.6), bevel=0.01)
    # pagar & pohon (LD)
    kayu = mat("pagar_jkt", "#e8e2d4", rough=0.7)
    for k in range(40):
        x = -20 + k * 1.0
        if -2 < x < 2: continue
        box(f"pagar_jkt{k}", (0.08, 0.08, 1.1), (x, -14, 0.55), kayu, bevel=0.01)
    box("pagar_palang", (40, 0.06, 0.08), (0, -14, 0.9), kayu, bevel=0)
    daun = [mat(f"daun_jkt{k}", c, rough=0.85) for k, c in enumerate(("#3e6a2e", "#4a7a36", "#2e5a28"))]
    for k, (x, y, s) in enumerate(((-13, -6, 1.2), (12, -4, 1.0), (-15, 8, 1.4), (15, 10, 1.3), (-9, -16, 0.9), (8, -17, 1.0))):
        cyl(f"btg_jkt{k}", 0.25 * s, 5 * s, (x, y, 2.5 * s), mat("batang_jkt", "#5a4a3a"), r2=0.18 * s, bevel=0)
        for q in range(3):
            G(sphere(f"daun_jkt{k}_{q}", rr.uniform(2.0, 2.8) * s, (x + rr.uniform(-1, 1), y + rr.uniform(-1, 1), (5.5 + q * 0.8) * s), daun[(k + q) % 3],
                     scale=(1, 1, 0.75), seg=14), 0.008)
    # tiang bambu: ruas-ruas berbuku
    bambu = mat_textured("bambu_jkt", "#a89a5a", "#8a7a44", "wood", 8, rough=0.5)
    tb = empty("tiang_bambu", (TB[0], TB[1], 0))
    for k in range(9):
        cyl(f"bambu_ruas{k}", 0.05 - k * 0.002, TT / 9 - 0.02, (0, 0, k * TT / 9 + TT / 18), bambu, parent=tb, seg=12)
        torus(f"bambu_buku{k}", 0.052 - k * 0.002, 0.008, (0, 0, (k + 1) * TT / 9), mat("buku_bambu", "#7a6a3a"), parent=tb, seg=16)
    rod("tali_bendera", (0.06, 0, 0.9), (0.06, 0, TT), 0.006, mat("tali_jkt", "#d8d0bc"), parent=tb)
    kain = empty("bendera_naik", (TB[0], TB[1], 1.6))
    bendera_kain("bendera_mp_kain", kain)
    a, b = _rg("22h")
    kunci(kain, "location", [(1, (TB[0], TB[1], 1.6)), (a + 6, (TB[0], TB[1], 1.6)), (b - 6, (TB[0], TB[1], TT - 0.1))])
    tampak_shot(kain, ("22h",))
    # pengerek bendera: dua orang di kaki tiang
    for k, (dx, dy) in enumerate(((-0.5, -0.25), (-0.65, 0.65))):            # keduanya di sisi −X: kain naik ke +X
        P = T(f"Pengerek{k}", (TB[0] + dx, TB[1] + dy, 0), math.pi * 0.0 + (0.5 if k else -0.5), kulit="#a87850", baju=("#e8e2d4", "#c8b890")[k],
              celana="#3a3a32", topi="peci", warna_topi="#1a1a1a")
        if k == 0:
            pose(P, 1, dur=1, overshoot=0, tahan=False, shR=(-2.2, -0.3, 0), elR=0.4, shL=(-1.8, 0.2, 0), elL=0.6)
            for q, f in enumerate(range(a + 6, b - 6, 18)):              # menarik tali tangan berganti
                pose(P, f, dur=9, shR=(-2.4 + 0.8 * (q % 2), -0.3, 0), elR=0.4 + 0.5 * (q % 2), shL=(-1.6 - 0.8 * (q % 2), 0.2, 0), elL=0.9 - 0.4 * (q % 2))
    # kerumunan kecil di halaman (pakaian putih/khaki, peci) menghadap beranda/tiang
    orang = []
    for k in range(34):
        x = rr.uniform(-9, 9); y = rr.uniform(-8.5, -3.2)
        if abs(x - TB[0]) < 1.4 and abs(y - TB[1]) < 1.6: continue
        if -1.5 < x < 1.5 and y > -5.0: continue                             # lorong ke tangga (mikrofon)
        if any((Vector((x, y)) - Vector((q["root"].location.x, q["root"].location.y))).length < 0.85 for q in orang): continue
        perem = rr.random() < 0.3
        P = T(f"Hadirin{k}", (x, y, 0), math.pi + rr.uniform(-0.3, 0.3), kulit=rr.choice(("#a87850", "#b8875a", "#9a6a44")),
              baju=rr.choice(("#efeae0", "#e8e2d4", "#c8b890", "#d8d0bc")) if not perem else rr.choice(("#c84a5a", "#5a7a9a", "#e8d8b8")),
              celana=rr.choice(("#3a3a32", "#5a5040", "#e8e2d4")), rambut="#141210", gaya_rambut=("bun" if perem else "short"),
              topi=(None if perem or rr.random() < 0.3 else "peci"), warna_topi="#1a1a1a", tinggi=rr.uniform(0.94, 1.02))
        orang.append(P)
    for k, P in enumerate(orang):                                         # 22h: hormat bendera
        f = a + 4 + (k % 5) * 3
        pose(P, f, dur=8, shR=(-2.3, -0.75, 0), elR=2.3)
        lihat(P, f, yaw=0.0, pitch=-0.45, dur=10)
    # mikrofon tua & pembaca (dari belakang) di tangga beranda
    logam = mat("mik_jkt", "#8a8a84", metal=0.85, rough=0.3)
    mk = empty("mik_jkt", (0, 2.15, 0.45))
    cyl("mik_jkt_dasar", 0.14, 0.03, (0, 0, 0.015), mat("mik_dasar_hitam", "#1a1a1a"), parent=mk, seg=20)
    rod("mik_jkt_tiang", (0, 0, 0.03), (0, 0, 1.25), 0.012, logam, parent=mk)
    torus("mik_jkt_cincin", 0.1, 0.008, (0, 0, 1.35), logam, rot=(math.pi / 2, 0, 0), parent=mk, seg=24)
    G(box("mik_jkt_kepala", (0.08, 0.05, 0.11), (0, 0, 1.35), logam, parent=mk, bevel=0.012), 0.002)
    PB = T("Pembaca", (0, 3.0, 0.45), 0.0, kulit="#a87850", baju="#efeae0", celana="#efeae0", rambut="#141210", topi="peci", warna_topi="#1a1a1a")
    teks = Z.kertas_gambar("teks_dibaca", 0.21, 0.28, (0, 0, 0), "teks_pendek.png")
    box("teks_punggung", (0.21, 0.002, 0.28), (0, 0.003, 0), mat("kertas_punggung", "#e8e2d2", rough=0.9), parent=teks, bevel=0)   # sisi belakang kertas
    pose(PB, 1, dur=1, overshoot=0, tahan=False, shR=(-1.0, 0.55, 0), elR=0.6, shL=(-1.0, 0.1, 0), elL=1.1)
    teks.location = (0.4, 2.62, 1.3); teks.rotation_euler = (-0.25, 0, math.pi + 0.5)          # dipegang dua tangan di depan dada, muka ke pembaca
    lihat(PB, 2, yaw=0.15, pitch=0.6, dur=4)
    for k in range(4):                                                    # pendamping di beranda
        Q = T(f"Pendamping{k}", (-2.6 + k * 1.6 + (0.8 if k > 1 else 0), 4.2, 0.45), 0.0, kulit="#a87850", baju=("#efeae0", "#c8b890")[k % 2],
              celana="#3a3a32", topi=("peci" if k % 2 else None), warna_topi="#1a1a1a", rambut="#141210")
        if k in (1, 2):
            tampak_shot(Q["root"], ("22f", "22h"))
    # kamera
    cam("22f", (2.5, -15.5, 2.4), (-0.6, 4.0, 1.6), 28, keys_loc=[(1.0, (2.2, -12.5, 2.3))], goyang=0.0012)
    fk = empty("fokus_teks", (0.4, 2.62, 1.3))
    cam("22g", (1.25, 4.9, 1.95), (0.25, 2.3, 1.35), 40, dof=(fk, 2.8), goyang=0.0008)
    cam("22h", (TB[0] + 2.6, TB[1] - 4.2, 0.6), (TB[0], TB[1], 3.2), 35, keys_tgt=[(1.0, (TB[0], TB[1], 6.4))], goyang=0.0008)
    for n in ("22f", "22g", "22h"):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 600
