"""Set OKI — Okinawa, April–Juni 1945.
OKI-1945: 6i laut penuh kapal perang AS menembak ke pulau berbukit hijau (siang mendung) · 6j dari geladak: kamikaze menukik, tembakan
          antiudara, ledakan di geladak kapal sebelah · 6k lereng berasap, tentara AS berlindung di parit, kawah peluru.
OKI-desa: 6l desa beratap genteng merah, warga mengungsi ke gua (dari bukit, sore) · 6m senja berasap, kapal masih menembak
          · 6n kamera mundur sampai pulau gelap di laut senja.
Pulau: medan di y > 150 (pantai y≈150); armada di y −200…20; parit di sekitar (260, 420); desa & gua di sekitar (−320, 520).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK
from set_PEARL import kapal_perang, pesawat_jp, _gunung_hijau
from suasana import rumah, kelapa

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.4, hangat=0.04, hidup=0.26)


def bangun():
    rr = random.Random(46)
    w = Z.langit_nishita("mendung", kuat=1.2)
    sky = next(n for n in w.node_tree.nodes if n.type == "TEX_SKY")
    per_shot(sky, "sun_elevation", {"6l": math.radians(18), "6m": math.radians(3), "6n": math.radians(-1)}, bawaan=math.radians(45))
    per_shot(sky, "sun_rotation", {"6l": math.radians(260), "6m": math.radians(265), "6n": math.radians(265)}, bawaan=math.radians(180))
    per_shot(w.node_tree.nodes["Background"].inputs["Strength"], "default_value", {"6m": 0.9, "6n": 0.6}, bawaan=1.2)
    sun = matahari("mentari", 3.0, "#eef0f4", (math.radians(45), 0, math.radians(20)), sudut=0.05)
    per_shot(sun, "rotation_euler", {"6l": (math.radians(72), 0, math.radians(110)), "6m": (math.radians(86), 0, math.radians(115)),
                                     "6n": (math.radians(89), 0, math.radians(115))}, bawaan=(math.radians(45), 0, math.radians(20)))
    per_shot(sun.data, "color", {"6l": (1.0, 0.78, 0.55), "6m": (1.0, 0.5, 0.25), "6n": (0.9, 0.4, 0.3)}, bawaan=(0.92, 0.94, 0.98))
    per_shot(sun.data, "energy", {"6l": 3.2, "6m": 2.4, "6n": 0.6}, bawaan=2.6)
    LT.laut("laut", pusat=(0, -100), spasial=80, ulang=10, resolusi=10, warna="#2a4a56", warna_jauh="#3a5462", tinggi=0.5, angin=8, z=0.0)
    # pulau: medan hijau berbukit, pantai pasir
    _gunung_hijau("pulau", -1600, 1600, 150, 2600, tinggi=520, nx=150, ny=80, seed=21)
    G(box("pantai_oki", (3200, 40, 2), (0, 160, -0.6), Z.mat_foto("pasir_oki", "Ground054", 0.3, tint="#c8b890", tint_kuat=0.6), rot=(-0.04, 0, 0), bevel=0), 0.0)
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
    def zt(x, y):
        hit, loc, *_ = scn.ray_cast(dg, Vector((x, y, 3000)), Vector((0, 0, -1)))
        return loc.z if hit else 0.0
    m_daun = [mat(f"daun_oki{i}", c, rough=0.85) for i, c in enumerate(("#3a6a2e", "#2e5a26", "#4a7a34"))]
    for k in range(500):
        x, y = rr.uniform(-700, 700), rr.uniform(190, 900)
        if math.hypot(x - 260, y - 215) < 45 or math.hypot(x + 320, y - 520) < 60: continue
        z = zt(x, y)
        G(sphere(f"semak{k}", rr.uniform(3, 7), (x, y, z + 2), m_daun[k % 3], scale=(1, 1, 0.7), seg=10), 0.004)
    # ------------------------------------------------ armada AS menembak (6i, 6m)
    a, b, _ = RANGE["6i"]; a2, b2, _ = RANGE["6j"]; a3, b3, _ = RANGE["6k"]; a5, b5, _ = RANGE["6m"]
    kapal = []
    for k in range(10):
        x, y = -700 + k * 150 + rr.uniform(-30, 30), -120 - (k % 3) * 90 + rr.uniform(-20, 20)
        kapal.append(kapal_perang(f"kapal{k}", (x, y, 0), L=rr.uniform(70, 90), rz=rr.uniform(-0.1, 0.1)))
    kilat = mat("kilat_meriam", "#000000", emit="#ffd080", strength=40.0)
    for k, K in enumerate(kapal):
        x, y = K["root"].location.x, K["root"].location.y
        for j, f in enumerate(range(a - 40 + k * 7, b5 + 20, 37 + k % 5 * 6)):
            o = sphere(f"kilat{k}_{j}", 4.0, (x + 20, y + 14, K["zd"] + 3), kilat, scale=(1.6, 1.0, 1.0), seg=10)
            tampak(o, 1, False); tampak(o, f, True); tampak(o, f + 2, False)
            PK.asap_terus(f"asap_meriam{k}_{j}", (x + 22, y + 16, K["zd"] + 3), f, f + 3, tiap=3, skala=1.6, seed=k * 30 + j, naik=2, lebar=3,
                          warna=("#c8c4bc", "#a8a49c", "#8a8680"), pijar=False, lembut=True, garis_asap=False) if j % 2 == 0 else None
            # peluru meledak di lereng pulau
            tx, ty = rr.uniform(-500, 500), rr.uniform(260, 700)
            PK.ledakan(f"tembak{k}_{j}", (tx, ty, zt(tx, ty) + 1), f + 25, skala=1.6, seed=k * 50 + j, kaca=False, cincin=False, n_kaca=0,
                       n_puing=10, n_api=10, n_asap=10, lampu_kuat=0, lama_asap=90) if j % 3 == 0 else None
    # kolom asap di pulau
    for k in range(7):
        x, y = rr.uniform(-500, 500), rr.uniform(260, 700)
        PK.asap_terus(f"asap_pulau{k}", (x, y, zt(x, y)), a - 60, RANGE["6n"][1] + 10, tiap=4, skala=8, seed=k + 70, naik=10, lebar=1.0,
                      warna=("#4a4642", "#5a5650", "#3a3632"), pijar=False, lembut=True, garis_asap=False)
    # ------------------------------------------------ 6j geladak kapal 4 + kamikaze ke kapal 5, tembakan antiudara
    K4, K5 = kapal[4], kapal[5]
    x4, y4 = K4["root"].location.x, K4["root"].location.y; x5, y5 = K5["root"].location.x, K5["root"].location.y
    zd = K4["zd"]
    kk = pesawat_jp("kamikaze", s=1.0, torpedo=False)
    f_hit = a2 + int((b2 - a2) * 0.7)
    p0 = Vector((x5 - 300, y5 + 400, 700)); p1 = Vector((x5, y5, K5["zd"] + 3))
    kunci(kk["root"], "location", [(a2 - 20, tuple(p0)), (f_hit, tuple(p1))], "LINEAR")
    d = (p1 - p0).normalized(); kk["root"].rotation_euler = (0, math.asin(-d.z), math.atan2(d.y, d.x))
    tampak(kk["root"], f_hit, False)
    for o in kk["root"].children_recursive: tampak(o, 1, True); tampak(o, f_hit, False)
    PK.ledakan("ledak_kamikaze", tuple(p1), f_hit, skala=2.4, seed=9, kaca=False, cincin=False, n_kaca=0, lampu_kuat=30000)
    PK.api_sisa("api_k5", tuple(p1), f_hit + 4, b2 + 20, n=10, skala=2.2, seed=10, lampu_kuat=6000)
    pelacak = mat("pelacak", "#000000", emit="#ffb040", strength=30.0)
    for k in range(40):
        f = a2 - 10 + k * 3
        o0 = Vector((x4 + rr.uniform(-15, 15), y4 + rr.uniform(-3, 3), zd + 3)); arah = (p0.lerp(p1, (f - a2 + 20) / max(1, f_hit - a2 + 20)) - o0).normalized()
        t = cyl(f"pelacak{k}", 0.45, 22, tuple(o0), pelacak, seg=6, bevel=0)
        t.rotation_euler = arah.to_track_quat("Z", "Y").to_euler()
        kunci(t, "location", [(f, tuple(o0)), (f + 12, tuple(o0 + arah * 500))], "LINEAR")
        tampak(t, 1, False); tampak(t, f, True); tampak(t, f + 12, False)
    for k in range(4):                                        # awak di geladak (punggung)
        P = Z.tentara(f"Awak{k}", (0, 0, 0), math.pi * 0.85, "us", senjata=False, baju="#6a7a8a", celana="#3a4a5a")
        P["root"].parent = K4["root"]; P["root"].location = (-6 + k * 2.2, -3.2 - (k % 2) * 0.8, zd)
        tampak_shot(P["root"], ["6j"])
    # ------------------------------------------------ 6k parit di lereng, tentara berlindung, kawah
    PX_, PY_ = 260.0, 205.0; pz = zt(PX_, PY_)
    tanah_m = Z.mat_foto("tanah_parit", "Ground054", 0.3, tint="#6a5a44", tint_kuat=0.6)
    G(box("galian_parit", (26, 3.0, 0.3), (PX_, PY_ + 0.3, zt(PX_, PY_ + 0.3) + 0.02), tanah_m, bevel=0.1), 0.0)
    karung = mat_textured("karung_pasir", "#a8946a", "#7a6a48", "cloth", 20)
    for k in range(30):
        G(sphere(f"karung{k}", 0.35, (PX_ - 12 + k * 0.8, PY_ + 2.3, zt(PX_ - 12 + k * 0.8, PY_ + 2.3) + 0.2 + (k % 2) * 0.28), karung, scale=(1.3, 0.8, 0.5), seg=10), 0.002)
    for k in range(7):
        xm, ym = PX_ - 8 + k * 2.4, PY_ + 1.2 + rr.uniform(-0.3, 0.3)
        P = Z.tentara(f"Marinir{k}", (xm, ym, zt(xm, ym) + 0.25), math.pi + rr.uniform(-0.3, 0.3), "us")
        pose(P, 1, dur=1, overshoot=0, tahan=False, spine=(0.5, 0, 0), knL=0.9, knR=0.9, hipL=(-0.8, 0, 0), hipR=(-0.8, 0, 0), tinggi=-0.3,
             shL=(-0.4, 0, 0), shR=(-0.6, 0, 0), elL=1.2, elR=1.0)
        tampak_shot(P["root"], ["6k"])
    kawah = mat("kawah", "#3a3028", rough=0.95)
    for k in range(16):
        x, y = PX_ + rr.uniform(-40, 40), PY_ + rr.uniform(6, 60)
        torus(f"kawah{k}", rr.uniform(1.5, 3.0), 0.5, (x, y, zt(x, y) + 0.1), kawah)
    for k in range(4):
        x, y = PX_ + rr.uniform(-25, 25), PY_ + rr.uniform(10, 40)
        PK.asap_terus(f"asap_lereng{k}", (x, y, zt(x, y)), a3 - 60, b3 + 10, tiap=5, skala=2.5, seed=k + 120, naik=6, lebar=2,
                      warna=("#7a7670", "#6a6660", "#8a8680"), pijar=False, lembut=True, garis_asap=False)
    # ------------------------------------------------ 6l desa genteng merah + warga ke gua
    DX, DY = -320.0, 520.0
    dind = Z.mat_foto("plester_oki", "Plaster007", 0.5, tint="#d8ccb4", tint_kuat=0.7, kotor=0.3)
    gent = Z.mat_foto("genteng_merah_oki", "RoofingTiles006", 1.2, tint="#b04a30", tint_kuat=0.8)
    for k in range(18):
        x, y = DX + rr.uniform(-45, 45), DY + rr.uniform(-35, 25)
        rumah(f"rumah_oki{k}", (x, y, zt(x, y) - 0.2), rr.uniform(6, 9), rr.uniform(5, 7), 2.8, dind, gent, rotz=rr.uniform(-0.3, 0.3), genteng=True)
    tebing = mat_textured("tebing_kapur", "#9a9488", "#6a665c", "cloth", 0.5, rough=0.95)
    G(box("tebing", (60, 14, 22), (DX + 10, DY + 70, zt(DX + 10, DY + 70) + 4), tebing, rot=(0.25, 0, 0), bevel=1.5), 0.0)
    G(sphere("gua", 1.0, (DX + 10, DY + 62.5, zt(DX + 10, DY + 62) + 2.5), mat("gua_gelap", "#050403"), scale=(4, 1.2, 3), seg=20), 0.0)
    a4, b4, _ = RANGE["6l"]
    import tokoh as TK
    for k in range(12):
        x0, y0 = DX - 20 + rr.uniform(-10, 10), DY + 20 + rr.uniform(-6, 6)
        x1, y1 = DX + 10 + rr.uniform(-2, 2), DY + 60
        P = T(f"Warga{k}", (x0, y0, zt(x0, y0)), 0, kulit="#c89a78", baju=rr.choice(("#5a5a6a", "#7a6a5a", "#4a4a5a", "#8a7a6a")),
              celana=rr.choice(("#3a3a40", "#5a4a3a")), rambut="#1a1410")
        f0 = a4 - 40 + k * 6
        TK.jalan(P, f0, b4 + 30, (x0, y0, zt(x0, y0)), (x1, y1, zt(x1, y1 - 4)), langkah=10)
        tampak_shot(P["root"], ["6l"])
    # kamera
    cam("6i", (-500, -420, 9), (100, 300, 60), 24, keys_loc=[(1.0, (-440, -430, 9))], goyang=0.002)
    uu = [0.0, 0.25, 0.5, 0.7]
    tg = [tuple(p0.lerp(p1, max(0.0, min(1.0, (a2 + u * (b2 - a2) - (a2 - 20)) / (f_hit - (a2 - 20))))) * 0.7 + Vector((x5, y5, K5["zd"] + 6)) * 0.3) for u in uu]
    cam("6j", (x4 - 30, y4 - 10, zd + 2.5), tg[0], 24, keys_tgt=list(zip(uu[1:], tg[1:])) + [(1.0, (x5, y5, K5["zd"] + 12))], goyang=0.005)
    cam("6k", (PX_ - 4, PY_ - 6, zt(PX_ - 4, PY_ - 6) + 1.7), (PX_ + 4, PY_ + 30, zt(PX_ + 4, PY_ + 30) + 1), 28, goyang=0.003)
    cam("6l", (DX - 90, DY - 80, zt(DX - 90, DY - 80) + 40), (DX, DY + 30, zt(DX, DY + 30)), 35, keys_loc=[(1.0, (DX - 80, DY - 90, zt(DX - 90, DY - 80) + 40))],
        goyang=0.002)
    cam("6m", (-300, -650, 20), (0, 300, 80), 24, keys_loc=[(1.0, (-320, -720, 24))], goyang=0.002)
    cam("6n", (-320, -720, 24), (0, 300, 60), 24, keys_loc=[(1.0, (-400, -1400, 90))], goyang=0.002)
