"""Set INDY — USS Indianapolis, Juli 1945 (kapal penjelajah kartun, haluan +X, garis air z=0).
11a laut terbuka siang: kapal melaju, buih haluan, kamera ikut dari laut · 11b geladak: peti kayu & tabung logam berantai dijaga marinir; LD pagar
11c lepas pantai Tinian: derek menurunkan peti ke perahu, pulau & landasan di belakang; dari tiang kapal, LD tali derek
11d malam: kapal melaju gelap, periskop muncul di depan · 11e jejak torpedo, ledakan di lambung depan, api · 11f kapal miring, buritan naik, awak melompat
11g siang terik: kelompok awak berpelampung, sirip hiu berputar (tanpa serangan) · 11i pesawat patroli melintas rendah, orang melambai
11k senja: laut kosong, satu pelampung sendirian.
Kapal hanya tampak 11a–11f; awak terapung 11g–11i; pulau Tinian hanya 11c.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK
from set_PEARL import kapal_perang
from set_JAWA import _kapal_pendarat

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=0.9, vinyet=0.4, hangat=0.06, hidup=0.24)
L = 150.0
MALAM = ("11d", "11e", "11f")


def pby(nama):
    """Pesawat amfibi patroli kartun (badan perahu, sayap payung di atas, dua mesin, pelampung ujung sayap), menghadap +X."""
    root = empty(nama, (0, 0, 0))
    abu = mat("pby_biru", "#5a6a80", rough=0.5, metal=0.2); putih = mat("pby_bawah", "#d8dce0", rough=0.5)
    G(sphere(nama + "_badan", 1.0, (0, 0, 0), abu, scale=(10, 1.5, 1.6), parent=root, seg=24), 0.03)
    G(sphere(nama + "_lunas", 1.0, (0.5, 0, -0.7), putih, scale=(8.5, 1.3, 0.9), parent=root, seg=20), 0.03)
    G(box(nama + "_sayap", (3.0, 32, 0.4), (0.5, 0, 3.2), abu, parent=root, bevel=0.15), 0.03)
    rod(nama + "_tiang_sayap", (0.5, 0, 1.3), (0.5, 0, 3.0), 0.6, abu, parent=root)
    for sy in (-1, 1):
        G(cyl(f"{nama}_mesin{sy}", 0.8, 3.2, (1.6, sy * 4.0, 3.2), abu, rot=(0, math.pi / 2, 0), parent=root, seg=16), 0.02)
        G(sphere(f"{nama}_pelampung{sy}", 1.0, (0.6, sy * 15.0, 1.4), abu, scale=(1.6, 0.35, 0.35), parent=root, seg=12), 0.02)
        rod(f"{nama}_kaki_pl{sy}", (0.6, sy * 15.0, 1.7), (0.6, sy * 15.0, 3.0), 0.08, abu, parent=root)
        bl = empty(f"{nama}_baling{sy}", (3.25, sy * 4.0, 3.2), root)
        cyl(f"{nama}_cakram{sy}", 1.6, 0.03, (0, 0, 0), mat("baling_kabur", "#2a2a2a", rough=0.6), rot=(0, math.pi / 2, 0), parent=bl, seg=24)
    G(box(nama + "_ekor_v", (2.2, 0.25, 3.2), (-9.5, 0, 2.0), abu, parent=root, bevel=0.1), 0.02)
    G(box(nama + "_ekor_h", (1.8, 7.0, 0.25), (-9.8, 0, 1.2), abu, parent=root, bevel=0.08), 0.02)
    for sy in (-1, 1):
        cyl(f"{nama}_bintang{sy}", 1.1, 0.05, (0.5, sy * 10.0, 3.42), mat("bintang_putih", "#f2f0ea", rough=0.5), parent=root, seg=5)
    G(sphere(nama + "_kokpit", 1.0, (6.5, 0, 1.0), mat("kaca_kokpit", "#3a4a58", rough=0.05), scale=(1.6, 1.0, 0.7), parent=root, seg=16), 0.01)
    return root


def bangun():
    rr = random.Random(35)
    w = Z.langit_nishita("siang", kuat=0.9)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    bg = w.node_tree.nodes["Background"]
    per_shot(sky, "sun_elevation", {"11k": math.radians(3), "11d": math.radians(-4), "11e": math.radians(-4), "11f": math.radians(-4)}, bawaan=math.radians(58))
    per_shot(bg.inputs["Strength"], "default_value", {"11d": 0.0, "11e": 0.0, "11f": 0.0, "11k": 0.9}, 0.9)
    sun = matahari("mentari", 4.4, "#fff4e4", (math.radians(32), 0, math.radians(-50)), sudut=0.02)
    per_shot(sun.data, "energy", {"11d": 1.4, "11e": 1.4, "11f": 1.4, "11k": 2.6, "11g": 4.6}, bawaan=3.6)
    per_shot(sun.data, "color", {"11d": lin("#8aa0d8"), "11e": lin("#8aa0d8"), "11f": lin("#8aa0d8"), "11k": (1.0, 0.55, 0.3)}, bawaan=(1.0, 0.96, 0.9))
    per_shot(sun, "rotation_euler", {"11k": (math.radians(84), 0, math.radians(100)), "11d": (math.radians(50), 0, math.radians(130)),
                                     "11e": (math.radians(50), 0, math.radians(130)), "11f": (math.radians(50), 0, math.radians(130))},
             bawaan=(math.radians(32), 0, math.radians(-50)))
    OC = LT.laut("laut", pusat=(0, 0), spasial=80, ulang=10, resolusi=10, warna="#18485a", warna_jauh="#204a5e", tinggi=0.6, angin=9, z=0.0)
    per_shot(OC["mat"].node_tree.nodes["Principled BSDF"].inputs["Base Color"], "default_value",
             {"11d": (*lin("#0a1a26"), 1), "11e": (*lin("#0a1a26"), 1), "11f": (*lin("#0a1a26"), 1), "11k": (*lin("#2a3448"), 1)}, (*lin("#18485a"), 1))
    # ------------------------------------------------ kapal
    K = kapal_perang("indianapolis", (0, 0, 0), L=L, rz=0.0)
    R = K["root"]; zd = K["zd"]; B = K["B"]
    a = {n: RANGE[n] for n in ("11a", "11b", "11c", "11d", "11e", "11f", "11g")}
    keys = [(1, (-70, 0, 0)), (a["11a"][0], (-70, 0, 0)), (a["11a"][1], (40, 0, 0)), (a["11b"][0], (0, 0, 0)), (a["11c"][1], (0, 0, 0)),
            (a["11d"][0], (-80, 0, 0)), (a["11d"][1], (-40, 0, 0)), (a["11e"][0], (-40, 0, 0)), (a["11e"][1], (-14, 0, 0)), (a["11f"][0], (-14, 0, 0)),
            (a["11f"][1], (-10, 0, -9))]
    kunci(R, "location", keys, interp="LINEAR")
    kunci(R, "rotation_euler", [(a["11f"][0] - 1, (0, 0, 0)), (a["11f"][0], (0.12, 0.08, 0)), (a["11f"][1], (0.32, 0.36, 0))], interp="LINEAR")
    tampak_shot(R, ["11a", "11b", "11c", "11d", "11e", "11f"])
    # buih haluan & jejak (hanya saat melaju)
    putih = mat("buih", "#f4f6f8", rough=0.9)
    bu = empty("buih_haluan", (L * 0.5, 0, 0.2), R)
    for k in range(18):
        sy = 1 if k % 2 else -1
        o = sphere(f"buih{k}", rr.uniform(0.8, 1.6), (rr.uniform(-6, 2), sy * (B * 0.25 + rr.uniform(0, 3)), rr.uniform(-0.2, 0.6)), putih, scale=(1.6, 1, 0.5), parent=bu, seg=12)
        PK._lumpy(o, kuat=0.4, skala=0.6, seed=k)
    jk = empty("jejak", (-L * 0.5, 0, 0.05), R)
    for k in range(14):
        for sy in (-1, 1):
            o = sphere(f"jejak{k}{sy}", 1.0, (-k * 9, sy * (3 + k * 0.9), 0), putih, scale=(5, 1.2 + k * 0.1, 0.12), parent=jk, seg=10)
    for o in (bu, jk):
        tampak_shot(o, ["11a", "11d", "11e"])
    # ------------------------------------------------ 11b peti & tabung di geladak, marinir
    pk = mat_textured("kayu_peti", "#a8845a", "#7a5e3e", "planks", 1.2)
    px, py = -L * 0.16, B * 0.22
    peti = box("peti_muatan", (3.2, 1.8, 1.6), (px, py, zd + 0.8), pk, parent=R, bevel=0.05)
    for k in range(3):
        box(f"peti_bilah{k}", (0.12, 1.85, 1.65), (px - 1.2 + k * 1.2, py, zd + 0.8), mat("kayu_peti_gelap", "#6a4e30"), parent=R, bevel=0.01)
    tb = cyl("tabung_logam", 0.4, 1.4, (px + 3.0, py - 0.4, zd + 0.7), mat("logam_tabung", "#8a8e90", metal=0.8, rough=0.35), parent=R, seg=24)
    rantai = mat("rantai", "#4a4a48", metal=0.8, rough=0.4)
    for k in range(3):
        torus(f"rantai{k}", 0.42, 0.03, (px + 3.0, py - 0.4, zd + 0.3 + k * 0.45), rantai, parent=R)
    rod("rantai_ikat", (px + 3.0, py - 0.82, zd + 1.2), (px + 3.0, py - 1.4, zd + 0.05), 0.03, rantai, parent=R)
    for o in [peti, tb] + [bpy.data.objects[f"peti_bilah{k}"] for k in range(3)] + [bpy.data.objects[f"rantai{k}"] for k in range(3)] + [bpy.data.objects["rantai_ikat"]]:
        tampak_shot(o, ["11a", "11b", "11c", "11d", "11e", "11f"])
    for k, (dx, dy, rz_) in enumerate(((-2.6, -1.6, 0.3), (4.4, -1.5, -0.4), (1.0, 1.6, math.pi))):
        M_ = Z.tentara(f"Marinir{k}", (px + dx, py + dy, zd), rz_, negara="us", senjata=True)
        tampak_shot(M_["root"], ["11b"])
        lihat(M_, a["11b"][0] + 1, yaw=rr.uniform(-0.4, 0.4), pitch=0.0, dur=4)
    # ------------------------------------------------ 11c Tinian: pulau datar + landasan, derek & perahu
    pul = empty("tinian_pulau", (0, 0, 0))
    hijau = mat_textured("tinian_hijau", "#5a7a3e", "#3e5a2a", "cloth", 0.01, rough=0.95)
    G(box("tinian_darat", (4200, 1400, 14), (300, 1250, 4), hijau, parent=pul, bevel=6), 0.5)
    box("tinian_pantai", (4200, 60, 3), (300, 545, 0.3), mat("pasir_putih", "#e8dcc0", rough=0.95), parent=pul, bevel=1)
    for k in range(4):
        box(f"tinian_landasan{k}", (2600, 60, 0.4), (200, 900 + k * 140, 11.2), mat("landasan_koral", "#d8d4c8", rough=0.9), parent=pul, bevel=0)
    for k in range(120):
        x, y = rr.uniform(-1700, 2300), rr.uniform(600, 1900)
        if 860 < y < 1350: continue
        o = sphere(f"tinian_pohon{k}", rr.uniform(8, 16), (x, y, 14), mat("pohon_tinian", "#3a5a2a", rough=0.95), scale=(1, 1, 0.7), parent=pul, seg=10)
    tampak_shot(pul, ["11c"])
    a11c, b11c, _ = RANGE["11c"]
    pr = _kapal_pendarat("perahu_muat", (-L * 0.1, -B / 2 - 7, 0.35), rz=0.0)
    tampak_shot(pr, ["11c"])
    dx_, dy_ = -L * 0.16, -B / 2 - 4
    rod("derek_tiang", (-L * 0.16, 0, zd), (-L * 0.16, 0, zd + 14), 0.35, mat("abu_gelap", "#4e555a", rough=0.5, metal=0.3))
    rod("derek_lengan", (-L * 0.16, 0, zd + 12), (dx_, dy_, zd + 16), 0.25, mat("abu_gelap", "#4e555a", rough=0.5, metal=0.3))
    beban = empty("beban_derek", (dx_, dy_, zd + 6))
    box("peti_turun", (2.4, 1.4, 1.3), (0, 0, 0), pk, parent=beban, bevel=0.05)
    tali = rod("tali_derek", (dx_, dy_, zd + 16), (dx_, dy_, zd + 6.6), 0.03, mat("tali", "#3a3228", rough=0.9))
    kunci(beban, "location", [(a11c, (dx_, dy_, zd + 6)), (b11c, (dx_, dy_, 2.0))])
    kunci(tali, "scale", [(a11c, (1, 1, 1)), (b11c, (1, 1, (zd + 16 - 2.6) / (16 - 6.6)))])
    for o in ("derek_tiang", "derek_lengan"):
        tampak_shot(bpy.data.objects[o], ["11c"])
    tampak_shot(beban, ["11c"]); tampak_shot(tali, ["11c"])
    # ------------------------------------------------ 11d–11f malam: periskop, torpedo, ledakan, tenggelam
    a11d, b11d, _ = RANGE["11d"]; a11e, b11e, _ = RANGE["11e"]; a11f, b11f, _ = RANGE["11f"]
    per = empty("periskop", (60, -40, -3))
    hitam = mat("periskop_hitam", "#1a1c1e", metal=0.5, rough=0.4)
    rod("periskop_batang", (0, 0, 0), (0, 0, 5.5), 0.14, hitam, parent=per)
    G(box("periskop_kepala", (0.5, 0.3, 0.5), (-0.1, 0, 5.6), hitam, parent=per, bevel=0.05), 0.002)
    kunci(per, "location", [(a11d, (60, -40, -3.5)), (a11d + 30, (60, -40, -1.5)), (b11d, (60, -40, -1.2))])
    tampak_shot(per, ["11d"])
    for k in range(3):                                            # jejak torpedo putih menuju haluan
        tor = empty(f"torpedo_jejak{k}", (0, 0, 0.1))
        for j in range(16):
            o = sphere(f"tj{k}_{j}", 1.0, (-j * 3.0, 0, 0), putih, scale=(2.4, 0.6 + j * 0.04, 0.12), parent=tor, seg=8)
        p0 = Vector((-14 + L * 0.3 + 70 * math.cos(-1.3 + k * 0.08), -140 + k * 6, 0.1)); p1 = Vector((-14 + L * 0.3 - k * 10, -B / 2, 0.1))
        d = (p1 - p0).normalized(); tor.rotation_euler = (0, 0, math.atan2(d.y, d.x))
        kunci(tor, "location", [(a11e, tuple(p0)), (a11e + 40 + k * 6, tuple(p1))], interp="LINEAR")
        tampak(tor, 1, False); tampak(tor, a11e, True); tampak(tor, a11e + 40 + k * 6, False)
    f_led = a11e + 40
    PK.ledakan("ledakan_lambung", (-14 + L * 0.3, -B / 2, 2.0), f_led, skala=3.0, seed=11, arah=(0, -1, 0.6), kaca=False, cincin=False, n_kaca=0, lampu_kuat=60000,
               warna_puing=("#6e767c", "#4e555a", "#3a3a3a", "#2a2a2a"))
    api_k = PK.api_sisa("api_haluan", (L * 0.26, 0, zd + 1), f_led + 4, b11f + 10, n=14, skala=2.6, seed=13, lampu_kuat=12000)
    for o in api_k or []:
        if o.parent is None: o.parent = R
        tampak(o, b11f + 1, False)
    asap_h = PK.asap_terus("asap_haluan", (-14 + L * 0.28, 0, zd + 4), f_led + 4, b11f, tiap=4, skala=3.0, seed=15, naik=14, lebar=4,
                  warna=("#1e1c1a", "#2e2a28", "#3a3632"), pijar=True, lembut=True, garis_asap=False)
    for o in asap_h:
        tampak(o, b11f + 1, False)
    for o in bpy.data.objects:
        if o.name.startswith(("ledakan_lambung", "api_haluan", "asap_haluan")):
            tampak(o, b11f + 1, False)
    # 11f: awak melompat ke laut (figur sederhana, jatuh balistik)
    badan_m = mat("awak_putih", "#d8d4c8", rough=0.8); kulit_m = mat("kulit_awak", "#d8b090")
    for k in range(10):
        bx = -L * 0.3 + k * 9 + rr.uniform(-2, 2)
        o = cyl(f"awak_lompat{k}", 0.22, 1.2, (0, 0, 0), badan_m, r2=0.16, seg=8)
        sphere(f"awak_kepala{k}", 0.15, (0, 0, 0.75), kulit_m, parent=o, seg=8)
        f0 = a11f + 10 + k * 9
        PK._balistik(o, (bx - 10, -B / 2 - 0.5, zd - 1.5 + 0.03 * bx), (rr.uniform(-1, 1), -rr.uniform(2.5, 4), rr.uniform(1, 3)), f0, 60, g=9.8, lantai=-0.6,
                     putar=Vector((rr.uniform(-3, 3), rr.uniform(-2, 2), 0)))
        tampak(o, 1, False); tampak(o, f0, True); tampak(o, b11f + 1, False)
        for c_ in o.children: tampak(c_, 1, False); tampak(c_, f0, True); tampak(c_, b11f + 1, False)
    # ------------------------------------------------ 11g–11i awak terapung berpelampung + sirip hiu + pesawat patroli
    oranye = mat("pelampung_oranye", "#e07a2a", rough=0.7)
    apung = empty("awak_terapung", (0, 0, 0))
    gugus = [(0, 0), (22, 14), (-26, 10), (8, -24), (-12, -18)]
    n = 0
    for gi, (gx, gy) in enumerate(gugus):
        for k in range(10 if gi == 0 else 7):
            a_ = rr.uniform(0, 2 * math.pi); d_ = rr.uniform(0.6, 3.2)
            x, y = gx + d_ * math.cos(a_), gy + d_ * math.sin(a_)
            h = sphere(f"apung_kepala{n}", 0.22, (x, y, 0.35), kulit_m, parent=apung, seg=12)
            sphere(f"apung_rambut{n}", 0.225, (0, 0, 0.07), mat("rambut_awak", rr.choice(("#2a2420", "#6a5040", "#1a1410"))), scale=(1, 1, 0.6), parent=h, seg=10)
            G(torus(f"apung_rompi{n}", 0.3, 0.12, (0, 0, -0.27), oranye, parent=h), 0.004)
            LT.bergoyang(h, amp_rot=(0.0, 0.0, 0.0), amp_z=0.12, periode=60 + rr.randint(0, 40), f0=RANGE["11g"][0] - 30, f1=RANGE["11i"][1] + 5, fase=rr.uniform(0, 6))
            n += 1
    tampak_shot(apung, ["11g", "11i"])
    hiu = empty("hiu_putar", (0, 0, 0))
    sirip_m = mat("sirip_hiu", "#4a525a", rough=0.5)
    for k in range(6):
        a_ = k / 6 * 2 * math.pi; r_ = 9 + (k % 3) * 5
        s_ = cyl(f"sirip{k}", 1.1, 1.8, (r_ * math.cos(a_), r_ * math.sin(a_), 0.55), sirip_m, r2=0.02, seg=3, parent=hiu)
        s_.scale = (1.6, 0.18, 1.0); s_.rotation_euler = (0, -0.3, a_ + math.pi / 2)
    a11g, b11g, _ = RANGE["11g"]
    kunci(hiu, "rotation_euler", [(a11g, (0, 0, 0)), (RANGE["11i"][1], (0, 0, 1.6))], interp="LINEAR")
    tampak_shot(hiu, ["11g"])
    a11i, b11i, _ = RANGE["11i"]
    pl = pby("pby")
    kunci(pl, "location", [(a11i, (-220, 140, 30)), (b11i, (240, 110, 26))], interp="LINEAR")
    pl.rotation_euler = (0, 0.04, math.atan2(-30, 460))
    tampak_shot(pl, ["11i"])
    for k in range(4):                                             # melambai
        x, y = 4 + k * 1.3, -6 + k * 0.6
        P = T(f"Melambai{k}", (x, y, -0.55), rr.uniform(-0.5, 0.5), kulit="#d8b090", baju="#d8d4c8", celana="#d8d4c8", rambut="#2a2420")
        G(torus(f"melambai_rompi{k}", 0.34, 0.12, (0, 0, 0.42), oranye, parent=P["spine"]), 0.003)
        for j, f in enumerate(range(a11i, b11i, 12)):
            sgn = 1 if j % 2 else -1
            pose(P, f, dur=10, overshoot=0, shR=(0.0, 2.85 + 0.25 * sgn, 0), elR=0.2, shL=(0.0, 2.85 - 0.25 * sgn, 0) if k % 2 else (-0.3, -0.3, 0), elL=0.3)
        kain = bidang(f"kain_isyarat{k}", 0.5, 0.4, (0.12, 0, -0.42), mat("kain_isyarat", "#f4f2ea", rough=0.9), rot=(0, 0, 0), parent=P["elR"])
        lihat(P, a11i + 1, yaw=0.0, pitch=0.6, dur=6)
        tampak_shot(P["root"], ["11i"])
    # 11k: satu pelampung
    ring = empty("pelampung_sendiri", (0, 0, 0.05))
    G(torus("ring_oranye", 0.45, 0.12, (0, 0, 0), oranye, parent=ring), 0.003)
    for k in range(4):
        a_ = k * math.pi / 2
        box(f"ring_pita{k}", (0.14, 0.27, 0.27), (0.45 * math.cos(a_), 0.45 * math.sin(a_), 0), mat("ring_putih", "#f0ece4"), rot=(0, 0, a_), parent=ring, bevel=0.03)
    LT.bergoyang(ring, amp_rot=(0.06, 0.05, 0.0), amp_z=0.15, periode=70, f0=RANGE["11k"][0] - 20, f1=RANGE["11k"][1] + 5)
    tampak_shot(ring, ["11k"])
    isi_m = lampu("isi_malam", "AREA", 0, "#6a80b8", (0, -60, 120), ukuran=200); arahkan(isi_m, (0, 0, 0))
    per_shot(isi_m.data, "energy", {"11d": 2.5e6, "11e": 2.5e6, "11f": 2.5e6}, 0)
    # ------------------------------------------------ kamera
    a11a, b11a, _ = RANGE["11a"]
    cam("11a", (-40, -95, 3.0), (-70, 0, 8), 24, keys_loc=[(1.0, (70, -95, 3.2))], keys_tgt=[(1.0, (40, 0, 8))], goyang=0.003)
    cam("11b", (px + 6.5, -B / 2 + 0.6, zd + 1.7), (px + 0.5, py, zd + 1.0), 35, keys_loc=[(1.0, (px + 5.6, -B / 2 + 1.1, zd + 1.65))], goyang=0.002)
    cam("11c", (-L * 0.17 + 2.0, 2.0, zd + 20), (dx_ + 1, dy_ - 6, 1), 24, keys_tgt=[(1.0, (dx_ + 30, 600, 6))], goyang=0.002)
    cam("11d", (75, -55, 0.7), (-60, 0, 7), 28, goyang=0.002)
    c11e, _, _ = cam("11e", (20, -95, 1.6), (-14 + L * 0.3, -B / 2, 3), 32, goyang=0.003)
    if c11e: getar(c11e, f_led, kuat=0.02, lama=20)
    cam("11f", (110, -170, 6), (-14, 0, 8), 28, goyang=0.002)
    cam("11g", (1.5, -9, 6.5), (0, 1, 0), 28, keys_loc=[(1.0, (1.5, -12, 9))], goyang=0.0015)
    cam("11i", (3.0, -14.0, 1.0), (-14, 40, 9), 24, keys_tgt=[(1.0, (26, 40, 8))], goyang=0.002)
    cam("11k", (0.4, -6.0, 0.35), (0, 0, 0.2), 35, goyang=0.0015)
