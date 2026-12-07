"""Set C — tribun Leppings Lane, Hillsborough, 15 Apr 1989 (1b, 3b, 3c, 3f, 3h, 3i, 3j).

Teras beton berundak di belakang gawang (tanpa kursi), dibagi pagar radial jadi kandang 1–6 (kandang 3 & 4 di tengah, di depan
mulut terowongan); crush barrier; pagar depan tinggi berkawat yang puncaknya condong ke arah tribun; tribun atas berkursi (West Stand)
beratap di atas bagian belakang teras. Lapangan: sumbu panjang Y, gawang Leppings Lane di y = +52.5, teras mulai y = 56.
Storyboard (pemilik 2026-11-24): kerumunan boleh dekat & terhimpit di pagar, memanjat; korban tertutup kain; tanpa darah/luka/wajah
korban tewas; suporter kacau, tidak rusuh. Jersey merah polos kerah putih gaya 1989 tanpa lambang/sponsor.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK
import stadion as SD

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.3, vinyet=0.4, hangat=0.06, hidup=0.28)
Y0 = 59.0                                   # depan teras (6,5 m di belakang garis gawang)
BARIS, DALAM, NAIK = 30, 0.42, 0.17
PAGAR_X = (-21.0, -9.0, 0.0, 9.0, 21.0)     # pagar radial → kandang 1..6
BAJU89 = ["#c8202a", "#c8202a", "#c8202a", "#c8202a", "#e8e6e0", "#3a5a8a", "#4a6a9a", "#5a5e66", "#20242c", "#7a3a2a"]


def z_teras(y):
    r = max(0, min(BARIS - 1, int((y - Y0 - 0.25) / DALAM)))
    return 0.0 + r * NAIK


def PR_tubuh(parent, loc):
    """Orang di atas tandu, tertutup jaket (tanpa wajah)."""
    if loc is None:
        bpy.data.objects.remove(parent, do_unlink=True); return None
    import properti as PR
    t = PR.tubuh_tertutup("tubuh_tandu", loc, 0.0, warna="#5a6a7e", parent=parent)
    return t


def bangun():
    rr = random.Random(89)
    # ---------------- langit sore musim semi Inggris: kelabu-hangat
    Langit("#d9cbb6", "#b7bcc4", "#8a96a8", 1.15, tengah_pos=0.3)
    sun = matahari("matahari_89", 3.0, "#ffe0b8", (math.radians(55), 0, math.radians(-25)), sudut=0.15)
    per_shot(sun.data, "energy", lambda n: 1.8 if n == "3j" else 3.0)
    lap = SD.lapangan("lapangan89"); lap.rotation_euler.z = math.pi / 2
    box("tanah89", (400, 400, 0.1), (0, 0, -0.12), mat("tanah89", "#4a4c4a", rough=0.9), bevel=0)
    beton = mat_foto("beton89", "Concrete034", 0.5, tint="#a8a49a", tint_kuat=0.55, kotor=0.25, kotor_bawah=0.3)
    baja = mat("baja89", "#6f8fa4", metal=0.5, rough=0.4)                  # pagar dicat biru-kelabu
    kawat = mat("kawat89", "#55707f", metal=0.6, rough=0.4)
    # ---------------- teras Leppings Lane (lurus sepanjang X, naik ke +Y)
    teras, info = SD.tribun_lurus("teras_LL", -36, 36, Y0, BARIS, dalam=DALAM, naik=NAIK, z0=0.0, arah=1, m=beton,
                                  dinding_depan=0.8, dinding_belakang=0.0)
    yb = Y0 + 0.25 + BARIS * DALAM                                         # dinding belakang teras
    # mulut terowongan di tengah dinding belakang (gelap) + lintel beton
    gelap = mat("terowongan_gelap", "#0b0b0d", rough=1.0)
    zt = (BARIS - 1) * NAIK                                                # lantai mulut terowongan = undak teratas
    for sx in (-1, 1):                                                      # dinding belakang teras, celah di tengah
        box(f"dinding_blk{sx}", (34.2, 0.4, 3.2), (sx * 19.1, yb + 0.2, zt + 1.6), beton, bevel=0)
    G(box("lintel", (4.6, 0.6, 0.6), (0, yb + 0.1, zt + 2.9), beton, bevel=0.03), 0.01)
    # lorong terowongan (±20 m, naik pelan ke belakang), lampu bohlam redup
    PJ = 20.0; NAIK_T = 1.2
    tw = mat_foto("beton_terowongan", "Concrete034", 0.7, tint="#8a867e", tint_kuat=0.5, kotor=0.4, kotor_bawah=0.5)
    akar = empty("terowongan"); akar.location = (0, yb, zt); akar.rotation_euler.x = math.atan2(NAIK_T, PJ)
    box("tw_lantai", (3.6, PJ, 0.3), (0, PJ / 2, -0.15), tw, parent=akar, bevel=0)
    box("tw_atap", (4.4, PJ, 0.4), (0, PJ / 2, 2.8), tw, parent=akar, bevel=0)
    for sx in (-1, 1): box(f"tw_dinding{sx}", (0.4, PJ, 3.0), (sx * 2.0, PJ / 2, 1.3), tw, parent=akar, bevel=0)
    for k in range(4):
        sphere(f"tw_bohlam{k}", 0.07, (0, 3 + k * 5, 2.5), mat("bohlam", "#fff2d0", emit="#ffd9a0", strength=12), parent=akar, seg=10)
        L_ = lampu(f"tw_lampu{k}", "POINT", 60, "#ffd9a0", (0, 3 + k * 5, 2.4), parent=akar); L_.data.shadow_soft_size = 0.2
    box("tw_ujung", (4.4, 0.3, 3.0), (0, PJ + 0.1, 1.3), mat("cahaya_halaman", "#fff1dc", emit="#ffe8c8", strength=1.2), parent=akar,
        bevel=0)
    # pagar radial (mengikuti undak), dari pagar depan sampai dinding belakang
    for k, x in enumerate(PAGAR_X):
        ys = [Y0 + 0.25 + i * DALAM for i in range(BARIS + 1)]
        tb = []
        for y in ys:
            z = z_teras(y + 0.01); tb.append((x, y, z))
        SD.pagar_kawat(f"radial{k}", tb, 2.1, baja, kawat, tiap=3.0, mata=0.14)
    # crush barrier: rel horizontal setinggi ±1 m tiap 6 baris, terputus-putus
    for r in range(4, BARIS - 2, 6):
        y = Y0 + 0.25 + (r + 0.8) * DALAM; z = r * NAIK
        x = -35.0
        while x < 35:
            w = rr.uniform(3.0, 5.0)
            rod(f"cb{r}_{x:.0f}", (x, y, z + 1.05), (x + w, y, z + 1.05), 0.045, baja)
            for xx in (x + 0.2, x + w - 0.2): rod(f"cbk{r}_{xx:.1f}", (xx, y, z), (xx, y, z + 1.05), 0.04, baja)
            x += w + rr.uniform(1.0, 2.2)
    # pagar depan tinggi (perimeter) dengan puncak condong ke tribun
    SD.pagar_kawat("pagar_depan", [(-36, Y0 - 0.05, 0.0), (36, Y0 - 0.05, 0.0)], 2.7, baja, kawat, tiap=2.4, mata=0.12, condong=(0, 0.55, 0.35))
    for k, x in enumerate((-15.0, 4.5, 15.0)):                             # gerbang kecil di pagar depan (tertutup)
        G(box(f"gerbang_kecil{k}", (0.9, 0.08, 2.0), (x, Y0 - 0.12, 1.0), baja, bevel=0.01), 0.004)
    # tribun atas berkursi (West Stand) di atas bagian belakang teras + atap
    ys2 = Y0 + 7.5
    atas, info2 = SD.tribun_lurus("west_stand", -40, 40, ys2, 14, dalam=0.8, naik=0.45, z0=9.5, arah=1,
                                  m=mat("beton_ws", "#b9b4aa", rough=0.8), dinding_depan=1.0, dinding_belakang=3.0)
    G(box("fasad_ws", (80, 0.4, 1.6), (0, ys2 - 0.1, 9.2), mat("fasad_ws", "#e9e4d8", rough=0.6), bevel=0.02), 0.01)
    box("plafon_ws", (80, 9.0, 0.3), (0, ys2 + 3.0, 8.6), mat("plafon_ws", "#6a6660", rough=0.9), bevel=0)
    atap = box("atap_ws", (84, 24, 0.4), (0, ys2 + 9, 20.9), SD.mat_seng("atap_ws", karat=0.3, warna="#7f878c") if hasattr(SD, "mat_seng")
               else mat_seng("atap_ws", karat=0.3, warna="#7f878c"), rot=(math.radians(-4), 0, 0), bevel=0)
    for k, x in enumerate(range(-34, 36, 8)):
        box(f"neon_ws{k}", (2.4, 0.12, 0.06), (x, ys2 + 3.0, 8.4), mat("neon_ws", "#ffffff", emit="#e8f0ff", strength=6.0), bevel=0)
    L_ = lampu("isi_kolong", "AREA", 9000, "#fff2e0", (0, ys2 + 3.0, 8.3)); L_.data.shape = "RECTANGLE"; L_.data.size = 70; L_.data.size_y = 8
    L_.rotation_euler = (0, 0, 0)
    for x in range(-36, 40, 12):
        rod(f"kolom_ws{x}", (x, ys2 + 0.5, 0), (x, ys2 + 0.5, 9.3), 0.18, mat("kolom", "#c9c4b8"))
    # kursi tribun atas (biru tua) + penonton duduk
    pts_k, pts_o = [], []
    for r, (y, z) in enumerate(info2):
        x = -39.5
        while x < 39.5:
            pts_k.append((x, y, z, 0.0, "#2f3f86", "#000000", 0, 1.0))
            if rr.random() < 0.85:
                pts_o.append((x, y + 0.05, z, rr.uniform(-0.15, 0.15), rr.choice(BAJU89), rr.choice(["#e8c4a0", "#d9b08c", "#f0d0b0"]),
                              rr.uniform(0, 6), rr.uniform(0.92, 1.05)))
            x += 0.5
    SD.sebar("ws_kursi", SD.sumber_kursi(), pts_k); SD.sebar("ws_duduk", SD.sumber_orang("SRC_duduk", "duduk"), pts_o, amp=0.02)
    # ---------------- penonton teras: kandang tengah (3 & 4) padat, kandang samping longgar
    def padat(x, r):
        if r < 2 and -4.4 < x < 4.4: return 0.0          # tempat tokoh rig barisan depan (3h)
        if -9 < x < 9: return 0.97 if r < 22 else 0.85
        if -21 < x < 21: return 0.3
        return 0.18
    SD.isi_lurus("teras_org", -35.5, 35.5, info, jarak=0.48, kepadatan=padat, baju=BAJU89, pose="berdiri", seed=7, rz=0.0, amp=0.03)
    # tribun samping (kiri/kanan lapangan): beratap, kursi & penonton
    for sx in (-1, 1):
        root = empty(f"samping{sx}", (0, 0, 0)); root.rotation_euler.z = -sx * math.pi / 2
        t, inf = SD.tribun_lurus(f"tribun_s{sx}", -50, 50, 41, 22, dalam=0.8, naik=0.4, z0=0.4, arah=1, m=beton)
        t.parent = root
        box(f"atap_s{sx}", (104, 20, 0.4), (0, 52, 13.5), mat_seng(f"atap_s{sx}", karat=0.4, warna="#8a9094"), parent=root, bevel=0)
        SD.isi_lurus(f"samping_org{sx}", -49, 49, inf, jarak=0.55, peluang=0.8, baju=BAJU89, pose="duduk", seed=20 + sx, rz=0.0, parent=root)
    # rumah & pepohonan di luar (terlihat lewat celah sudut)
    for k in range(14):
        rumah(f"rumah89_{k}", (rr.uniform(-120, 120), rr.uniform(95, 150), 0), rr.uniform(6, 10), rr.uniform(6, 9), rr.uniform(5, 8),
              mat_foto("bata89", "Bricks097", 0.8, tint="#9a4a36", tint_kuat=0.3), mat("atap89", "#3a3532"), rotz=rr.uniform(-0.2, 0.2))

    # ---------------- tokoh dekat pagar (3h): barisan depan kandang 3/4 terhimpit
    depan = []
    for k, x in enumerate((-3.6, -2.7, -1.8, -0.9, 0.9, 1.8, 2.7, 3.6)):
        P_ = T(f"Depan{k}", (x + rr.uniform(-0.1, 0.1), Y0 + 0.55, 0.0), rr.uniform(-0.2, 0.2), baju=rr.choice(BAJU89),
               kulit=rr.choice(["#e8c4a0", "#d9b08c", "#f0d0b0"]), celana=rr.choice(["#2c3a5a", "#24262c", "#4a4a52"]),
               gaya_rambut=rr.choice(["short", "side"]))
        depan.append(P_)
    tampak_shot_ = [n for n in ("3h", "3i") if n in SET_SHOTS]
    for P_ in depan:
        tampak_shot(P_["root"], ["3h", "3i"])
    if "3h" in SET_SHOTS:
        a, b, _ = RANGE["3h"]
        for k, P_ in enumerate(depan):
            ekspresi_seketika(P_, a, rr.choice(["takut", "meringis", "tegang"]))
            seketika(P_, a, shL=(-1.9, 0.25, 0), elL=0.5, shR=(-1.9, 0.25, 0), elR=0.5, spine=(-0.25, 0, rr.uniform(-0.15, 0.15)))
            pose(P_, a + 10 + k * 3, dur=14, overshoot=0, spine=(-0.32, 0, rr.uniform(-0.2, 0.2)))

    # ---------------- 3f: arus orang di terowongan menuju cahaya tribun
    if "3f" in SET_SHOTS:
        a, b, _ = RANGE["3f"]
        for k, (dx, dy) in enumerate(((-0.6, 2.0), (0.7, 3.2), (-0.2, 4.6), (0.9, 6.0), (-0.9, 7.2), (0.3, 8.6))):
            p0 = Vector((dx, dy + 3.0, 0.0)); p1 = Vector((dx, dy - 2.5, 0.0))
            P_ = T(f"Tw{k}", tuple(p0), 0.0, parent=akar, baju=rr.choice(BAJU89), kulit=rr.choice(["#e9cdb4", "#dcb89c", "#f2dcc8"]),
                   celana=rr.choice(["#2c3a5a", "#24262c", "#4a4a52"]))
            tampak_shot(P_["root"], ["3f"])
            jalan(P_, a - 10, b + 10, tuple(p0), tuple(p1), langkah=8)
        pts = []
        for i in range(40):
            pts.append((rr.uniform(-1.5, 1.5), rr.uniform(-1.0, 3.0), 0.0, rr.uniform(-0.2, 0.2), rr.choice(BAJU89), "#dcb89c",
                        rr.uniform(0, 6), rr.uniform(0.92, 1.05)))
        o = SD.sebar("tw_depan", SD.sumber_orang("SRC_berdiri", "berdiri"), pts, amp=0.05, parent=akar)
        tampak_shot(o, ["3f"])

    # ---------------- 3h: beberapa orang memanjat pagar depan
    for k, x in enumerate((-6.5, 5.8)):
        P_ = T(f"Panjat{k}", (x, Y0 - 0.05, 1.5), 0.0, baju=BAJU89[k * 4], kulit="#e9cdb4", celana="#2c3a5a")
        seketika(P_, 1, shL=(-2.7, 0.3, 0), elL=0.4, shR=(-2.5, 0.2, 0), elR=0.6, hipL=(-1.1, 0, 0), knL=1.5, hipR=(-0.4, 0, 0), knR=0.9,
                 spine=(-0.25, 0, 0))
        tampak_shot(P_["root"], ["3h", "3i"])
        if "3h" in SET_SHOTS:
            a, b, _ = RANGE["3h"]
            PK.gerak(P_["root"], [(a, (x, Y0 - 0.05, 1.3)), (b, (x, Y0 - 0.05, 1.75))])

    # ---------------- 3i: pemain berhenti di lapangan (latar)
    for k, (x, y, bj) in enumerate(((-8, Y0 - 16, "#c8202a"), (-3, Y0 - 22, "#f2f2ee"), (4, Y0 - 18, "#c8202a"), (10, Y0 - 25, "#f2f2ee"),
                                     (-14, Y0 - 27, "#c8202a"))):
        P_ = T(f"Pemain{k}", (x, y, 0), rr.uniform(-0.4, 0.4), baju=bj, celana="#f2f2ee" if bj == "#c8202a" else "#20242c",
               kulit=rr.choice(["#e9cdb4", "#c9a283", "#8a5a3c"]))
        tampak_shot(P_["root"], ["3i"])
        seketika(P_, 1, shL=(0.1, 0.2, 0), shR=(0.1, -0.2, 0))

    # ---------------- 3j: sesudahnya — tandu papan reklame, tubuh tertutup kain, orang berlutut, syal di rumput (tanpa darah/wajah korban)
    if "3j" in SET_SHOTS:
        a, b, _ = RANGE["3j"]
        sebelum = set(bpy.data.objects)
        papan = empty("tandu", (12.5, Y0 - 4.0, 0))
        G(box("tandu_papan", (0.9, 2.4, 0.06), (0, 0, 0.78), mat("papan_rek_tandu", "#1d4e89", emit="#1d4e89", strength=0.05), parent=papan,
              bevel=0.01), 0.004)
        tt = PR_tubuh(papan, (0, 0, 0.82))
        pemb = []
        for k, (dx, dy) in enumerate(((-0.6, -1.0), (0.6, -1.0), (-0.6, 1.0), (0.6, 1.0))):
            P_ = T(f"Bawa{k}", (dx, dy, 0), 0.0, parent=papan, baju=rr.choice(BAJU89), kulit="#e9cdb4", celana="#2c3a5a")
            seketika(P_, 1, shL=(-0.3, -0.05, 0), elL=0.25, shR=(-0.3, -0.05, 0), elR=0.25)
            jalan(P_, a, b, (dx, dy, 0), (dx, dy - 0.01, 0), langkah=7)
            pemb.append(P_)
        PK.gerak(papan, [(a, (13.5, Y0 - 3.8, 0)), (b, (11.0, Y0 - 8.0, 0))])
        for k, (x, y, rz, w) in enumerate(((7.0, Y0 - 2.2, 1.5, "#7a8aa0"), (9.8, Y0 - 3.0, 1.2, "#a8946e"), (12.4, Y0 - 2.4, 1.7, "#6e7684"))):
            import properti as PR
            PR.tubuh_tertutup(f"tertutup{k}", (x, y, 0), rz, warna=w)
        for k, (x, y, rz) in enumerate(((7.7, Y0 - 3.4, math.pi * 0.9), (11.0, Y0 - 4.0, math.pi * 1.05))):
            P_ = T(f"Lutut{k}", (x, y, 0), rz, baju=rr.choice(BAJU89), kulit="#e9cdb4", celana="#2c3a5a")
            seketika(P_, 1, tinggi=-0.44, hipL=(-0.2, 0, 0), knL=1.55, hipR=(-0.2, 0, 0), knR=1.55, spine=(-0.22, 0, 0), neck=(-0.25, 0, 0),
                     shL=(-0.6, 0.1, 0), elL=0.6, shR=(-0.5, 0.1, 0), elR=0.5)
        for k in range(5):
            s_ = box(f"syal_rumput{k}", (0.18, 1.1, 0.02), (rr.uniform(5, 16), Y0 - rr.uniform(1.5, 7), 0.02), mat("syal_merah", "#b8141e", rough=0.8),
                     rot=(0, 0, rr.uniform(0, 3)), bevel=0.01)
        pts = []
        for i in range(260):
            x, y = rr.uniform(-25, 25), Y0 - rr.uniform(1.2, 30)
            if (9 < x < 16 and y > Y0 - 10) or (4 < x < 15 and y > Y0 - 7) or math.hypot(x - 15.5, y - (Y0 - 10)) < 5: continue
            pts.append((x, y, 0, rr.uniform(-3.1, 3.1), rr.choice(BAJU89), "#dcb89c", rr.uniform(0, 6), rr.uniform(0.92, 1.05)))
        SD.sebar("lapangan_ramai", SD.sumber_orang("SRC_berdiri", "berdiri"), pts, amp=0.01)
        for o in set(bpy.data.objects) - sebelum:
            if o.parent is None and not o.name.startswith("SRC_"): tampak_shot(o, ["3j"])

    # ---------------- kamera
    Y = Y0
    cam("1b", (-14.0, Y - 16.0, 1.5), (4.0, Y + 6.0, 4.5), 26, keys_loc=[(1.0, (-13.0, Y - 15.0, 2.0))])
    cam("3b", (6.0, Y - 12.0, 1.4), (0.0, Y + 8.0, 4.0), 28, keys_loc=[(1.0, (5.0, Y - 9.0, 1.5))])
    cam("3c", (-5.0, Y - 9.0, 17.0), (-1.0, Y + 6.0, 1.5), 22, keys_loc=[(1.0, (3.0, Y - 9.0, 17.0))], keys_tgt=[(1.0, (2.0, Y + 6.0, 1.5))])
    cam("3f", (0.3, 17.0, 1.65), (0.0, 0.0, 1.2), 28, keys_loc=[(1.0, (0.2, 14.5, 1.6))], parent=akar, target_parent=akar)
    cam("3h", (1.5, Y - 2.2, 1.55), (0.0, Y + 1.0, 1.6), 40, keys_loc=[(1.0, (1.2, Y - 1.6, 1.55))], goyang=0.004)
    cam("3i", (-6.0, Y - 0.7, 1.9), (2.0, Y - 0.05, 2.3), 50)
    cam("3j", (15.5, Y - 10.0, 2.0), (9.6, Y - 2.6, 0.2), 32, keys_loc=[(1.0, (14.5, Y - 9.6, 1.8))])
