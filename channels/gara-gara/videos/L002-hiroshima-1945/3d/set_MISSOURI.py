"""Set MISSOURI — Teluk Tokyo, pagi 2 September 1945 (babak 4).
24a kapal perang besar di tengah teluk, banyak kapal di sekitarnya; kamera turun dari jauh ke meja berselimut kain di geladak:
    tangan menandatangani dokumen (24→50 mm). Kapal (L 200) di titik asal, haluan +X; meja di geladak (−40, 4).
24c teluk tenang, kapal-kapal, matahari menembus awan; kamera mundur.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import pustaka as PK
from set_PEARL import kapal_perang, _gunung_hijau

SELESAI = dict(bloom_kuat=0.4, bloom_ambang=1.0, vinyet=0.36, hangat=0.03, hidup=0.22)
LK = 200.0
MJ = (-40.0, 4.0)


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def bangun():
    rr = random.Random(902)
    L = Langit("#c8ccd0", "#a4b4c4", "#6a7e98", 1.1)
    sun = matahari("surya_teluk", 3.2, "#fff0d8", (math.radians(50), 0, math.radians(-30)), sudut=0.03)
    box("teluk_tokyo", (40000, 40000, 1), (0, 0, -0.5), mat("air_teluk_tokyo", "#6a8090", rough=0.12, spec=0.7), bevel=0)
    g = _gunung_hijau("pantai_teluk", -9000, 9000, 4000, 9000, tinggi=500, seed=3)
    for n in g.active_material.node_tree.nodes:                             # bukit jauh: hijau keabuan (jarak udara)
        if n.type == "VALTORGB":
            n.color_ramp.elements[0].color = (*lin("#7a907e"), 1); n.color_ramp.elements[1].color = (*lin("#6a8070"), 1)
    E = kapal_perang("missouri", (0, 0, 0), L=LK, rz=0.0)
    zd = E["zd"]
    # kapal-kapal lain di teluk
    for k in range(16):
        x = rr.uniform(-3000, 3000); y = rr.choice((-1, 1)) * rr.uniform(500, 2500)
        kapal_perang(f"kapal_teluk{k}", (x, y, 0), L=rr.uniform(90, 170), rz=rr.uniform(-0.3, 0.3) + (math.pi if rr.random() < 0.3 else 0))
    for k in range(12):                                                     # kapal kecil
        x = rr.uniform(-1200, 1200); y = rr.uniform(-1500, 1500)
        if abs(y) < 120 and abs(x) < 200: continue
        G(box(f"kapal_kecil{k}", (rr.uniform(25, 45), 6, 4), (x, y, 1.5), mat("kapal_kecil_abu", "#7a8086", rough=0.5), rot=(0, 0, rr.uniform(0, 3)), bevel=0.4), 0.02)
    # awan & berkas sinar
    m_aw = [mat(f"awan_teluk{k}", c, rough=1.0, emit=c, strength=0.3) for k, c in enumerate(("#e4e6e8", "#cfd2d6", "#b8bcc2"))]
    for c in range(70):
        cx, cy, R0 = rr.uniform(-7000, 7000), rr.uniform(0, 12000), rr.uniform(200, 380)
        for q in range(7):
            o = sphere(f"awan_teluk{c}_{q}", R0 * rr.uniform(0.5, 1.0), (cx + rr.gauss(0, R0 * 1.2), cy + rr.gauss(0, R0 * 0.8), 2400 + rr.uniform(0, R0 * 0.8)),
                       m_aw[(c + q) % 3], scale=(1.3, 1.15, 0.7), seg=14)
            o.visible_shadow = False
    from suasana import kabut
    kb = kabut("kabut_teluk", (20000, 20000, 1600), (0, 3000, 800), kepadatan=0.00012, warna="#d8dce0", anis=0.6)
    # meja penandatanganan di geladak: kain hijau, dokumen, pena; perwira berbaris
    mx, my = MJ
    G(box("meja_ttd", (2.2, 1.1, 0.05), (mx, my, zd + 0.76), mat_textured("kain_hijau_ttd", "#2e4a36", "#26402e", "cloth", 30, rough=0.9), bevel=0.01), 0.002)
    G(box("meja_ttd_rok", (2.2, 1.1, 0.7), (mx, my, zd + 0.4), mat_textured("kain_hijau_ttd", "#2e4a36", "#26402e", "cloth", 30, rough=0.9), bevel=0.01), 0.002)
    dok = Z.kertas_gambar("dokumen_serah_meja", 0.3, 0.42, (mx + 0.25, my - 0.1, zd + 0.79), "dokumen_serah.png", rot=(-math.pi / 2, 0, 0.1))
    Z.kertas_gambar("dokumen_serah_2", 0.3, 0.42, (mx - 0.5, my + 0.05, zd + 0.788), "dokumen_serah.png", rot=(-math.pi / 2, 0, -0.08))
    R4 = __import__("ruang40")
    R4.kursi("kursi_ttd", (mx + 0.25, my - 0.97, zd), rz=math.pi, kulit="#3a3a3a", tinggi_sandar=0.8)
    a, b = _rg("24a")
    PT = T("Penandatangan", (mx + 0.25, my - 0.87, zd + 0.3), math.pi, kulit="#d0a880", baju="#1e1e22", celana="#1e1e22", rambut="#2a2622")
    pose(PT, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.17, spine=(0.35, 0, 0),
         shR=(-1.0, 0.25, 0), elR=1.2, shL=(-0.9, -0.3, 0), elL=1.4)
    pena = Z.pensil("pena_ttd", (0, 0, 0), warna="#1a1a1a")
    scn.frame_set(1); bpy.context.view_layer.update(); pegang(PT, "R", pena, dz=0.0)
    for k, f in enumerate(range(a + int((b - a) * 0.6), b, 6)):           # menulis: tangan bergeser kecil
        pose(PT, f, dur=5, shR=(-1.0 - 0.05 * (k % 2), 0.25 + 0.06 * (k % 3), 0), elR=1.2 + 0.05 * (k % 2))
    lihat(PT, 2, yaw=0.0, pitch=0.6, dur=4)
    for k in range(14):                                                     # perwira & pelaut berbaris di sekitar meja
        sisi = k % 2; j = k // 2
        x = mx - 3.0 + j * 0.9; y = my + (2.4 if sisi else -2.6)
        Q = T(f"Saksi{k}", (x, y, zd), (0.0 if sisi else math.pi), kulit=rr.choice(("#e0b898", "#d8b090", "#c89878")),
              baju=rr.choice(("#b8a478", "#c8b888", "#a89868")), celana=rr.choice(("#b8a478", "#a89868")), rambut=rr.choice(("#3a2a1a", "#8a6a3a")),
              topi="captain", warna_topi=rr.choice(("#b8a478", "#e8e4dc")))
        lihat(Q, 2, yaw=0.0, pitch=0.35, dur=4)
    for k in range(5):                                                      # delegasi berjas gelap
        Q = T(f"Delegasi{k}", (mx + 3.3 + k * 0.85, my - 1.6 - (k % 2) * 0.4, zd), math.pi / 2 + 0.3, kulit="#d0a880", baju="#1e1e22", celana="#1e1e22",
              rambut="#1a1a1a", topi=("captain" if k % 2 else None), warna_topi="#1a1a1a")
        lihat(Q, 2, yaw=0.0, pitch=0.3, dur=4)
    # kamera
    tgt_m = (mx + 0.2, my - 0.1, zd + 0.82)
    isi = lampu("isi_meja_ttd", "AREA", 300, "#fff0dc", (mx + 2.0, my - 1.5, zd + 3.0), ukuran=2); arahkan(isi, (mx, my, zd + 0.8))
    cam("24a", (-260, -330, 110), (-20, 0, 15), 24,
        keys_loc=[(0.45, (-120, -150, 50)), (0.8, (mx + 2.0, my + 3.0, zd + 3.2)), (1.0, (mx + 0.55, my + 0.8, zd + 1.5))],
        keys_tgt=[(0.45, (mx, my, zd + 2)), (0.8, tgt_m), (1.0, tgt_m)], keys_lens=[(0.6, 30), (1.0, 50)], goyang=0.0008)
    cam("24c", (250, -600, 18), (-100, 600, 40), 28, keys_loc=[(1.0, (320, -800, 22))], goyang=0.0006)
    for n in ("24a", "24c"):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 40000; c.data.clip_start = 0.05
