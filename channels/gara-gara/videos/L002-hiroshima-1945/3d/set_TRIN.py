"""Set TRIN — uji Trinity, gurun New Mexico, subuh 16 Juli 1945.
10a pembuka gurun gelap: menara besi berlampu, kabel, truk, bintang; LD semak · 10b kamera naik menyusur menara ke bilik puncak (bola terbungkus kabel, umum)
10c papan kayu JORNADA DEL MUERTO, fokus pindah ke menara · 10d dalam bunker: orang tengkurap berkacamata gelap, pengeras suara
10e dari bunker: gurun mendadak terang, bola api naik di cakrawala · 10f ilmuwan menutup mata, cahaya kuat dari depan
10g awan jamur di langit subuh, manusia kecil di depan · 10h siluet Oppenheimer bertopi dari belakang menatap awan.
Menara di (0,0); bunker pengamat di (0, BY) menghadap +Y (dipersingkat dari 9 km agar terbaca); interior bunker di (IX, 0).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import ruang40 as R4
import pustaka as PK
import jamur as J
from set_PEARL import _gunung_hijau
from set_LA import semak, jip

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.85, vinyet=0.42, hangat=0.04, hidup=0.22)
BY = -1500.0
IX = 6000.0
MT = 30.0           # tinggi platform menara


def menara(nama):
    besi = mat("besi_menara_t", "#5a5650", metal=0.7, rough=0.45)
    for sx in (-1, 1):
        for sy in (-1, 1):
            rod(f"{nama}_kaki{sx}{sy}", (sx * 5.5, sy * 5.5, 0), (sx * 2.0, sy * 2.0, MT), 0.16, besi)
            box(f"{nama}_pondasi{sx}{sy}", (1.2, 1.2, 0.6), (sx * 5.5, sy * 5.5, 0.3), mat("beton_t", "#a8a294", rough=0.9), bevel=0.05)
    n = 6
    for i in range(n):
        z0, z1 = MT * i / n, MT * (i + 1) / n
        r0, r1 = 5.5 - 3.5 * i / n, 5.5 - 3.5 * (i + 1) / n
        for k in range(4):
            a = k * math.pi / 2; b = a + math.pi / 2
            c = lambda r, ang, z: (r * math.copysign(1, math.cos(ang + math.pi / 4)), r * math.copysign(1, math.sin(ang + math.pi / 4)), z)
            p0, p1 = c(r0, a, z0), c(r1, b, z1); q0, q1 = c(r0, b, z0), c(r1, a, z1)
            rod(f"{nama}_x{i}{k}a", p0, p1, 0.05, besi); rod(f"{nama}_x{i}{k}b", q0, q1, 0.05, besi)
            rod(f"{nama}_h{i}{k}", c(r1, a, z1), c(r1, b, z1), 0.07, besi)
    G(box(f"{nama}_platform", (5.0, 5.0, 0.25), (0, 0, MT + 0.12), besi, bevel=0.02), 0.01)
    for sx in (-1, 1):                                       # tangga di satu sisi
        rod(f"{nama}_tangga{sx}", (sx * 0.3 + 4.8, -4.8, 0), (sx * 0.3 + 1.6, -1.6, MT), 0.04, besi)
    for i in range(40):
        t = i / 40
        rod(f"{nama}_anak_tangga{i}", (-0.3 + 4.8 - 3.2 * t, -4.8 + 3.2 * t, MT * t), (0.3 + 4.8 - 3.2 * t, -4.8 + 3.2 * t, MT * t), 0.02, besi)
    # bilik seng di puncak, sisi −Y terbuka
    seng = mat_textured("seng_bilik", "#8a8e8e", "#6a6e6e", "planks", 6, rough=0.5)
    for nm, sz, loc in (("blk", (3.2, 0.06, 2.6), (0, 1.6, MT + 1.55)), ("kiri", (0.06, 3.2, 2.6), (-1.6, 0, MT + 1.55)), ("kanan", (0.06, 3.2, 2.6), (1.6, 0, MT + 1.55))):
        G(box(f"{nama}_bilik_{nm}", sz, loc, seng, bevel=0.01), 0.005)
    G(box(f"{nama}_bilik_atap", (3.6, 3.6, 0.1), (0, 0, MT + 2.9), seng, rot=(0.08, 0, 0), bevel=0.01), 0.005)
    # perangkat bulat terbungkus kabel (bentuk umum, tanpa detail dalam)
    dev = empty(f"{nama}_perangkat", (0, 0.2, MT + 1.2))
    G(sphere(f"{nama}_bola", 0.75, (0, 0, 0), mat("logam_kusam_bola", "#6a6a66", metal=0.6, rough=0.45), parent=dev, seg=32), 0.004)
    kab = [mat("kabel_hitam", "#141414", rough=0.5), mat("kabel_merah", "#7a1a1a", rough=0.5), mat("kabel_kuning", "#a08a2a", rough=0.5)]
    rr = random.Random(16)
    for k in range(12):
        a = k / 12 * math.pi
        torus(f"{nama}_lilit{k}", 0.77, 0.015, (0, 0, 0), kab[k % 3], rot=(a, rr.uniform(-0.3, 0.3), 0), parent=dev)
    for k in range(10):
        a = rr.uniform(0, 2 * math.pi)
        rod(f"{nama}_kabel_turun{k}", (0.7 * math.cos(a), 0.7 * math.sin(a), 0.1), (1.4 * math.cos(a) * 0.8, 1.4 * math.sin(a) * 0.8, -1.05), 0.018, kab[k % 3], parent=dev)
    G(box(f"{nama}_dudukan", (1.4, 1.4, 0.3), (0, 0.2, MT + 0.4), besi, bevel=0.02), 0.004)
    lb = lampu(f"{nama}_lampu_bilik", "POINT", 60, "#ffe0a8", (0.8, -0.6, MT + 2.5), ukuran=0.1)
    sphere(f"{nama}_bohlam_bilik", 0.07, (0.8, -0.6, MT + 2.55), mat("bohlam_bilik", "#000000", emit="#ffe0a8", strength=20), seg=10)
    # lampu-lampu di kaki menara
    for i in range(1, 6):
        z = MT * i / 6; r = 5.5 - 3.5 * i / 6
        for sx in (-1, 1):
            sphere(f"{nama}_lampu_kaki{i}{sx}", 0.12, (sx * r, -r, z), mat("lampu_merah_menara" if i % 2 else "lampu_putih_menara", "#000000",
                   emit="#ff3a24" if i % 2 else "#fff0d0", strength=30), seg=8)


def bangun():
    rr = random.Random(16)
    LG = Langit("#2a3450", "#1a2240", "#0a0e1e", 1.0)
    LG.atur({"10e": ("#fff4e0", "#ffe8c8", "#f0d8c0", 2.2), "10f": ("#ffe0c0", "#ffc890", "#e0b090", 1.8),
             "10g": ("#f0b090", "#b88aa0", "#5a5a8a", 1.3), "10h": ("#f0b090", "#b88aa0", "#5a5a8a", 1.3)})
    bulan = matahari("bulan_t", 5.0, "#a8bce8", (math.radians(60), 0, math.radians(-40)))
    per_shot(bulan.data, "energy", {"10g": 2.2, "10h": 2.2, "10e": 0.0, "10f": 0.0}, 5.0)
    per_shot(bulan.data, "color", {"10g": lin("#ffb090"), "10h": lin("#ffb090")}, lin("#9ab0e0"))
    per_shot(bulan, "rotation_euler", {"10g": (math.radians(87), 0, math.radians(95)), "10h": (math.radians(87), 0, math.radians(95))},
             (math.radians(60), 0, math.radians(-40)))
    # tanah & gunung
    Z.tanah("gurun_t", (9000, 9000), (0, -1000, 0), tint="#a89474", kuat=0.45, skala=0.15)
    g1 = _gunung_hijau("oscura", -9000, 9000, 3500, 9000, tinggi=900, nx=120, ny=40, seed=21)
    g1.data.materials[0] = mat_textured("gunung_t_m", "#6a5a4a", "#4a3e34", "cloth", 0.004, rough=0.95)
    for k in range(600):
        x, y = rr.uniform(-600, 600), rr.uniform(-1700, 400)
        if abs(x) < 12 and abs(y) < 12: continue
        if abs(x) < 25 and abs(y - BY) < 25: continue
        semak(f"semak_t{k}", (x, y, 0), rr.uniform(0.35, 0.9), rr).active_material = mat("semak_gurun", "#5a5a40", rough=0.95)
    # bintang (kubah) untuk shot malam
    bm = mat("bintang_t", "#000000", emit="#e8f0ff", strength=40)
    bt = empty("bintang", (0, BY, 0))
    for k in range(500):
        a = rr.uniform(0, 2 * math.pi); e = rr.uniform(0.08, 1.3)
        r = 7000
        sphere(f"bintang{k}", rr.uniform(3, 7), (r * math.cos(e) * math.cos(a), r * math.cos(e) * math.sin(a), r * math.sin(e)), bm, parent=bt, seg=6)
    tampak_shot(bt, ["10a", "10b", "10c"])
    # menara, kabel, truk, lampu sorot
    menara("menara")
    kab = mat("kabel_tanah", "#1a1a1a", rough=0.5)
    for k in range(4):
        x = -1.5 + k
        pts = [(x, -2, 0.1)] + [(x + 0.3 * math.sin(i), -20 - i * 60, 0.6 + 0.4 * (i % 2)) for i in range(1, 25)]
        for i, (p, q) in enumerate(zip(pts, pts[1:])):
            rod(f"kabel_t{k}_{i}", p, q, 0.035, kab)
    for i in range(1, 25):
        rod(f"tiang_kabel{i}", (-2.2, -20 - i * 60, 0), (-2.2, -20 - i * 60, 1.2), 0.05, mat("tiang_pagar", "#6a5a42"))
    Z.truk_tua("truk_t1", (14, -18, 0), rz=0.6, warna="#4e5636")
    Z.truk_tua("truk_t2", (-16, -22, 0), rz=-0.4, warna="#5a5a4a")
    jip("jip_t", (8, -30, 0), rz=0.2)
    for k, (x, y) in enumerate(((-35, -45), (38, -40), (0, -60))):
        G(cyl(f"sorot{k}", 0.6, 0.8, (x, y, 1.2), mat("lampu_sorot_badan", "#3a3a3a", metal=0.5, rough=0.4), seg=20), 0.003)
        L_ = lampu(f"sorot_L{k}", "SPOT", 2.0e6, "#fff2d8", (x, y, 1.5), ukuran=0.3)
        L_.data.spot_size = 0.12; arahkan(L_, (0, 0, MT * 0.55 + k * 2))
        per_shot(L_.data, "energy", {"10e": 0, "10f": 0, "10g": 0, "10h": 0}, 2.0e6)
    # papan Jornada del Muerto (10c)
    SX_, SY_ = 8.0, -262.0
    for sx in (-1, 1):
        rod(f"papan_j_tiang{sx}", (SX_ + sx * 0.9, SY_ + 0.05, 0), (SX_ + sx * 0.9, SY_ + 0.05, 1.55), 0.06, mat("kayu_tua", "#5a4632", rough=0.95))
    bidang("papan_jornada", 2.2, 0.69, (SX_, SY_, 1.15), mat_gambar("papan_jornada.png", tekstur("papan_jornada.png"), rough=0.95), rot=(0, 0.04, 0.05))
    # bunker pengamat
    gund = sphere("bunker_gundukan", 1.0, (0, BY - 6, 0), mat("tanah_bunker", "#8a7458", rough=0.95), scale=(14, 10, 3.2), seg=32)
    PK._lumpy(gund, kuat=0.06, skala=0.4, seed=3)
    beton = mat_textured("beton_bunker", "#9a948a", "#7a746a", "cloth", 0.6, rough=0.9)
    G(box("bunker_muka", (10, 0.8, 2.6), (0, BY + 2.0, 1.3), beton, bevel=0.05), 0.01)
    box("bunker_celah", (6, 0.85, 0.25), (0, BY + 2.0, 1.9), mat("celah_gelap", "#140c08"), bevel=0)
    for k in range(6):
        karung = sphere(f"karung_b{k}", 0.5, (-4.5 + k * 1.8, BY + 2.8, 0.3), mat("karung_pasir", "#a89470", rough=0.95), scale=(1.2, 0.7, 0.5), seg=12)
    # pengamat di luar bunker (10e–10h)
    pengamat = []
    for k in range(6):
        x = (-9, -7, -5, 6, 8, 10)[k] + rr.uniform(-0.4, 0.4)
        P = T(f"Pengamat{k}", (x, BY + 5.5 + rr.uniform(-0.6, 0.6), 0), math.pi + rr.uniform(-0.2, 0.2), kulit="#e0b898",
              baju=rr.choice(("#8a7a5a", "#e8e4d8", "#6a6a4a", "#5a5a62")), celana=rr.choice(("#4a4a40", "#3a3a3e")), rambut="#2a2420")
        pengamat.append(P)
        tampak_shot(P["root"], ["10e", "10g"])
    # 10f: ilmuwan menutup mata
    a10f, b10f, _ = RANGE["10f"]
    IL = T("IlmuwanSilau", (1.5, BY + 6.0, 0), math.pi, kulit="#e8c0a0", baju="#e8e4d8", celana="#4a4a50", rambut="#3a2a1e")
    pose(IL, a10f, dur=1, overshoot=0, tahan=False, shR=(-2.35, -0.3, 0), elR=1.7, shL=(-2.3, -0.3, 0), elL=1.75, spine=(0.05, 0, 0))
    pose(IL, a10f + 30, dur=20, shR=(-2.45, -0.32, 0), elR=1.8, shL=(-2.4, -0.32, 0), elL=1.85, spine=(0.18, 0, 0))
    ekspresi(IL, a10f, "meringis", dur=3)                     # mata terpejam rapat, wajah meringis silau
    for E in IL["eyes"]:
        kunci(E, "scale", [(a10f, (1, 1, 0.12)), (b10f, (1, 1, 0.12))])
    tampak_shot(IL["root"], ["10f"])
    # 10h: Oppenheimer dari belakang
    OP = T("OppT", (0.4, BY + 7.0, 0), math.pi, kulit="#e8c4a4", baju="#8a7a62", celana="#5a5246", sepatu="#2a1c12", rambut="#2a2420", tinggi=1.05)
    OP["spine"].scale = (0.82, 0.85, 1.0)
    h = OP["head"]; topi_m = mat("topi_porkpie", "#4a4038", rough=0.7)
    G(cyl("OppT_topi_tepi", 0.46, 0.03, (0, 0, 0.26), topi_m, parent=h, seg=32), 0.002)
    G(cyl("OppT_topi_mahkota", 0.3, 0.2, (0, 0, 0.36), topi_m, r2=0.27, parent=h, seg=32), 0.002)
    lihat(OP, RANGE["10h"][0] + 1, yaw=0.0, pitch=0.35, dur=4)
    tampak_shot(OP["root"], ["10h"])
    # bola api (10e–10f) & awan jamur (10g–10h)
    a10e, b10e, _ = RANGE["10e"]
    BA, BL = J.bola_api("bola_api_t", (0, 0, 60), a10e + 3, r1=170, naik=300, lama=(b10f - a10e), lampu_kuat=4.0e8, seed=7)
    for o in [BA] + list(BA.children_recursive):
        per_shot(o, "hide_render", lambda n: n not in ("10e", "10f"))
    kunci(LG.bg.inputs["Strength"], "default_value", [(a10e + 2, 0.5), (a10e + 4, 6.0), (a10e + 40, 2.2)], interp="LINEAR")
    a10g, b10g, _ = RANGE["10g"]
    AW = J.awan_jamur("awan_t", (0, 0, 0), tinggi=1300, lebar_topi=760, seed=5, warna=("#f0dcd4", "#d8c0bc", "#b0a0a8"), pijar="#ff9a60",
                      pijar_kuat=2.5, f_tumbuh=a10g - 30, lama_tumbuh=(RANGE["10h"][1] - a10g) + 30)
    tampak_shot(AW, ["10g", "10h"])
    lp = lampu("pijar_awan", "POINT", 1.5e7, "#ffb080", (0, 0, 1000), ukuran=200)
    per_shot(lp.data, "energy", {"10g": 1.5e7, "10h": 1.5e7}, 0)
    # interior bunker (10d)
    R4.ruang("bunker_dalam", 5.0, 4.0, 2.3, dinding="#9a968e", panel="#6a665e", lantai="#6a665e", pusat=(IX, 0))
    G(box("panel_instrumen", (2.4, 0.4, 1.1), (IX + 0.6, 1.75, 0.55), mat("panel_abu", "#5a5e5a", metal=0.3, rough=0.5), bevel=0.02), 0.003)
    for k in range(6):
        cyl(f"meter_b{k}", 0.07, 0.02, (IX - 0.4 + k * 0.4, 1.54, 0.85), mat("meter_kaca", "#000000", emit="#e8d8a0", strength=1.4), rot=(math.pi / 2, 0, 0), seg=20)
        sphere(f"lampu_ind{k}", 0.025, (IX - 0.4 + k * 0.4, 1.54, 0.6), mat("ind_merah" if k % 2 else "ind_hijau", "#000000", emit="#ff3020" if k % 2 else "#40ff60", strength=8), seg=8)
    sp = empty("pengeras_suara", (IX - 2.3, 1.2, 1.9))
    G(cyl("ps_corong", 0.25, 0.4, (0, 0, 0), mat("corong_abu", "#4a4e4a", metal=0.4, rough=0.5), r2=0.06, rot=(0, math.pi / 2, 0), parent=sp, seg=20), 0.002)
    sp.rotation_euler = (0, 0, -0.5)
    sphere("bohlam_bunker", 0.06, (IX, 0, 2.15), mat("bohlam_bunker_m", "#000000", emit="#ffe2b0", strength=25), seg=10)
    lampu("lampu_bunker", "POINT", 220, "#ffe2b0", (IX, 0, 2.05), ukuran=0.1)
    for k in range(4):
        P = T(f"Tengkurap{k}", (IX - 1.6 + k * 1.05, 0.75 + 0.2 * (k % 2), 0.32), math.pi + 0.15 * (k - 1.5), kulit="#e0b898",
              baju=rr.choice(("#8a7a5a", "#e8e4d8", "#6a6a4a")), celana="#4a4a40", rambut=rr.choice(("#2a2420", "#6a5040")))
        P["root"].rotation_euler = (-math.pi / 2 + 0.15, 0, math.pi + 0.15 * (k - 1.5))
        h = P["head"]
        G(box(f"kacamata_las{k}", (0.42, 0.08, 0.13), (0, -0.3, 0.06), mat("kacamata_las", "#0a0a0c", rough=0.1, metal=0.3), parent=h, bevel=0.03), 0.0015)
        pose(P, 1, dur=1, overshoot=0, tahan=False, shR=(-2.6, 0.3, 0), elR=1.6, shL=(-2.6, -0.3, 0), elL=1.6)
    # ================================================================ kamera
    per_shot(scn.view_settings, "exposure", {"10a": 1.3, "10b": 0.8, "10c": 1.4, "10d": 1.0}, bawaan=scn.view_settings.exposure)   # malam gurun terbaca
    lj = lampu("lampu_jip_papan", "SPOT", 0, "#ffe6b8", (SX_ + 3.5, SY_ - 9, 1.0), ukuran=0.2); arahkan(lj, (SX_, SY_, 1.2))
    lj.data.spot_size = math.radians(40); lj.data.spot_blend = 0.5
    per_shot(lj.data, "energy", {"10c": 2500}, 0)
    cam("10a", (-7, -27, 1.1), (0, 0, 14), 24, keys_loc=[(1.0, (-6.3, -24, 1.15))], goyang=0.0015)
    cam("10b", (4.5, -11, 2.0), (0, 0, 6), 35, keys_loc=[(1.0, (3.2, -8.0, MT + 1.0))], keys_tgt=[(1.0, (0, 0.2, MT + 1.2))], goyang=0.002)
    pj = empty("fokus_jornada", (SX_, SY_, 1.15))
    kunci(pj, "location", [(RANGE["10c"][0] + 40, (SX_, SY_, 1.15)), (RANGE["10c"][0] + 110, (0, 0, 15))])
    cam("10c", (SX_ + 2.2, SY_ - 3.6, 0.75), (SX_ - 1.2, SY_ + 30, 3.0), 40, dof=(pj, 2.0), goyang=0.0015)
    isi_d = lampu("isi_bunker_depan", "AREA", 0, "#ffd8a0", (IX + 2.4, -1.8, 1.2), ukuran=0.8); arahkan(isi_d, (IX - 0.5, 0.4, 0.4))
    per_shot(isi_d.data, "energy", {"10d": 40}, 0)
    cam("10d", (IX + 2.0, -1.5, 0.4), (IX - 0.6, 0.3, 0.45), 28, goyang=0.0015)
    c10e, _, _ = cam("10e", (2.5, BY + 3.8, 1.3), (0, 0, 170), 24, goyang=0.002)
    if c10e: getar(c10e, a10e + 3, kuat=0.01, lama=30)
    fi = empty("fokus_silau", (1.5, BY + 6.0, 1.9))
    cam("10f", (1.8, BY + 9.3, 1.6), (1.5, BY + 6.0, 1.45), 50, dof=(fi, 4.0), goyang=0.0015)
    cam("10g", (-1.5, BY + 3.8, 0.5), (0, 0, 650), 20, keys_tgt=[(1.0, (0, 0, 760))], goyang=0.0015)
    cam("10h", (1.0, BY + 3.6, 1.35), (0, 0, 650), 50, keys_loc=[(1.0, (0.9, BY + 4.6, 1.35))], goyang=0.0015)
