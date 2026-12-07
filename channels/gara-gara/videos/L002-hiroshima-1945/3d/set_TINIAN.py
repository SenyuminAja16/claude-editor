"""Set TINIAN — North Field, Tinian, malam 5–6 Agustus 1945 (babak 2: 12k; babak 3: 13a–13h menyusul).
Landasan panjang di sumbu X (x −1400…1400, y 0, lebar 60), lampu tepi; deretan B-29 parkir di apron y +90; laut di y < −320 (pantai).
12k cuplikan: dari pantai rendah, lampu-lampu landasan di kejauhan, siluet pesawat besar, dorong pelan.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import laut as LT
import pustaka as PK
from b29 import b29
import b29 as B
from suasana import kelapa

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.8, vinyet=0.45, hangat=0.02, hidup=0.22)
PANTAI_Y = -320.0


def roda_b29(E, nama):
    """Roda pendarat sederhana (B-29 bawaan = mode terbang): kaki utama di bawah mesin dalam + roda hidung."""
    gelap = mat("roda_b29", "#1a1a1c", rough=0.6)
    for k, (x, y) in enumerate(((-4.6, 0.6), (4.6, 0.6), (0, -8.2))):
        rod(f"{nama}_kaki{k}", (x, y, -0.6), (x, y, -3.0), 0.12, gelap, parent=E["root"])
        for dx in ((-0.35, 0.35) if k < 2 else (0.0,)):
            cyl(f"{nama}_ban{k}{dx}", 0.6, 0.3, (x + dx, y, -3.0), gelap, rot=(0, math.pi / 2, 0), parent=E["root"], seg=20)


def bangun():
    rr = random.Random(806)
    LG = Langit("#34426a", "#1e2a4a", "#0a0f1e", 2.0)
    bulan = matahari("bulan_tn", 7.0, "#9ab0e0", (math.radians(55), 0, math.radians(150)))
    # bintang
    bm = mat("bintang_tn", "#000000", emit="#e8f0ff", strength=40)
    bt = empty("bintang_tn", (0, 0, 0))
    for k in range(500):
        a = rr.uniform(0, 2 * math.pi); e = math.radians(rr.uniform(6, 85)); r = 9000
        sphere(f"bintang_tn{k}", rr.uniform(12, 24), (r * math.cos(e) * math.cos(a), r * math.cos(e) * math.sin(a), r * math.sin(e)), bm, parent=bt, seg=6)
    # pulau datar karang + laut
    Z.tanah("tinian_tanah", (4560, 3000), loc=(-720, 1180, 0), aid="Ground054", tint="#7a745e", kuat=0.75, skala=0.1)
    box("tinian_pasir", (4560, 40, 1.0), (-720, PANTAI_Y + 20, -0.3), mat("pasir_tinian", "#b8ae94", rough=0.95), rot=(0.02, 0, 0), bevel=0)
    LT.laut("laut_tn", pusat=(0, PANTAI_Y - 300), spasial=60, ulang=10, resolusi=9, warna="#0c1a26", warna_jauh="#0a1620", tinggi=0.25, angin=5, z=-0.6)
    # landasan + lampu tepi
    aspal = mat_textured("landasan_tn", "#4a4a48", "#3a3a38", "cloth", 0.05, rough=0.85)
    box("landasan", (2800, 60, 0.12), (0, 0, 0.06), aspal, bevel=0)
    for k in range(-9, 10):
        box(f"garis_tengah{k}", (30, 1.2, 0.02), (k * 140, 0, 0.13), mat("cat_putih_tn", "#c8c8c0", rough=0.7), bevel=0)
    m_lmp = mat("lampu_landasan", "#000000", emit="#ffd890", strength=60)
    for k in range(-28, 29):
        for sy in (-1, 1):
            sphere(f"lmp_tepi{k}{sy}", 0.35, (k * 50, sy * 32, 0.5), m_lmp, seg=8)
    for k in range(-14, 15, 2):
        L_ = lampu(f"lampu_landasan{k}", "POINT", 3000, "#ffd08a", (k * 100, 0, 3.0), ukuran=1.0)
    for sy in (-1, 1):                                                  # lampu ujung (hijau/merah)
        for j in range(6):
            sphere(f"ujung_hijau{sy}{j}", 0.4, (-1405, sy * 6 * j, 0.5), mat("lampu_hijau", "#000000", emit="#60ff90", strength=50), seg=8)
            sphere(f"ujung_merah{sy}{j}", 0.4, (1405, sy * 6 * j, 0.5), mat("lampu_merah", "#000000", emit="#ff4030", strength=50), seg=8)
    # apron + B-29 parkir berderet
    box("apron", (900, 120, 0.1), (-200, 110, 0.05), aspal, bevel=0)
    for k in range(7):
        E = b29(f"b29_parkir{k}", (-560 + k * 110, 110, 3.6), rz=math.pi + rr.uniform(-0.03, 0.03))
        roda_b29(E, f"b29_parkir{k}")
    # sorot ke pesawat (siluet bercahaya dari belakang)
    for k, x in enumerate((-300, -80, 140)):
        sp = lampu(f"sorot_apron{k}", "SPOT", 2.0e6, "#e8eeff", (x, 190, 24), ukuran=0.5); arahkan(sp, (x, 110, 0))
        sp.data.spot_size = math.radians(55); sp.data.spot_blend = 0.6
    # barak Quonset & menara kontrol
    seng = mat("seng_quonset", "#6a6e6a", metal=0.5, rough=0.5)
    for k in range(10):
        q = cyl(f"quonset{k}", 5.0, 16, (-700 + k * 40, 260, 0), seng, rot=(math.pi / 2, 0, 0), seg=20)
        q.scale = (1, 1, 1)
        if k % 3 == 0:
            lampu(f"jendela_q{k}", "POINT", 200, "#ffc070", (-700 + k * 40, 251, 2.0), ukuran=0.4)
    G(box("menara_kontrol", (6, 6, 14), (300, 200, 7), mat("kayu_menara", "#6a5a44", rough=0.8), bevel=0.1), 0.02)
    box("menara_kaca", (6.4, 6.4, 2.6), (300, 200, 15.3), mat("kaca_menara", "#000000", emit="#ffd8a0", strength=4), bevel=0.05)
    # pohon kelapa di pantai (LD)
    for k in range(9):
        kelapa(f"kelapa_tn{k}", (rr.uniform(-60, 60), PANTAI_Y + 30 + rr.uniform(0, 40), 0), tinggi=rr.uniform(8, 12), condong=rr.uniform(0.1, 0.3),
               arah=rr.uniform(-0.6, 0.6), angin=True)
    # tebing timur (landasan berakhir di atas laut)
    G(box("tebing_timur", (30, 3000, 26), (1525, 1180, -13), mat_textured("karang_tebing", "#6a645a", "#4a463e", "planks", 0.05, rough=0.95), bevel=2.0), 0.0)
    # ------------------------------------------------ 13a kantong angin & kaca menara
    rod("tiang_angin", (279, 186, 0), (279, 186, 9), 0.08, mat("tiang_putih", "#e8e4da"))
    ka = cyl("kantong_angin", 0.45, 3.2, (280.6, 186, 8.8), mat_textured("kain_angin", "#e86a2a", "#f0e8d8", "cloth", 4, rough=0.9), r2=0.2, rot=(0, math.pi / 2, 0.4), seg=16)
    kunci(ka, "rotation_euler", [(f, (0, math.pi / 2 + 0.06 * math.sin(f / 9), 0.4 + 0.08 * math.sin(f / 13))) for f in range(RANGE["13a"][0] - 10, RANGE["13a"][1] + 10, 6)])
    for k in range(3):
        rod(f"rangka_kaca{k}", (295.6, 197.4 - 1.6 + k * 1.6, 14.2), (295.6, 197.4 - 1.6 + k * 1.6, 16.6), 0.05, mat("rangka_menara", "#2a2622"))
    # ------------------------------------------------ 13c tiga B-29 cuaca lepas landas berurutan (dari barat ke timur)
    a13c, b13c, _ = RANGE["13c"]
    def lepas_landas(E, f0, f_angkat, f1, x0=-900, x_angkat=700, x1=2600, z1=180):
        kunci(E["root"], "location", [(f0, (x0, 0, 3.6)), (f_angkat, (x_angkat, 0, 3.6)), (f1, (x1, 0, z1))])
        kunci(E["root"], "rotation_euler", [(f_angkat, (0, 0, math.pi / 2)), (f_angkat + 20, (0.0, -0.1, math.pi / 2)), (f1, (0, -0.08, math.pi / 2))])
        for fc in E["root"].animation_data.action.fcurves:
            if fc.data_path == "location":
                for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
        lp = lampu(E["root"].name + "_lampu_darat", "SPOT", 6.0e4, "#fff2d8", (0, -11.5, -1.2), ukuran=0.3, parent=E["root"])
        lp.rotation_euler = (-math.pi / 2 - 0.15, 0, 0); lp.data.spot_size = math.radians(30); lp.data.spot_blend = 0.4
        B.putar_prop(E, f0, f1, rpm=1500)
    for k in range(3):
        E = b29(f"b29_cuaca{k}", (0, 0, 3.6), rz=math.pi / 2); roda_b29(E, f"b29_cuaca{k}")
        f0 = a13c - 40 + k * 65
        lepas_landas(E, f0, f0 + 55, f0 + 130, x0=180, x_angkat=420, x1=860, z1=45)
        sphere(f"b29_cuaca{k}_lampu_glow", 0.35, (0, -11.6, -1.0), mat("glow_darat", "#000000", emit="#fff4dc", strength=80), parent=E["root"], seg=12)
        tampak_shot(E["root"], ["13c"])
    # ------------------------------------------------ 13d tenda briefing (terpisah di BX)
    BX, BY = 5000.0, 0.0
    a13d, b13d, _ = RANGE["13d"]
    tenda = mat_textured("kanvas_tenda", "#7a7a5a", "#5a5a42", "cloth", 3, rough=0.95)
    G(cyl("tenda_quonset", 4.0, 12, (BX, BY + 2, 0), tenda, rot=(math.pi / 2, 0, 0), seg=24), 0.0)
    box("lantai_tenda", (8, 12, 0.1), (BX, BY + 2, 0.05), mat_textured("papan_lantai_tn", "#7a6448", "#5a4a34", "planks", 1.2), bevel=0)
    box("dinding_depan_tenda", (8, 0.1, 4), (BX, BY + 7.9, 2), tenda, bevel=0)
    G(box("papan_peta_bingkai", (2.0, 0.08, 1.75), (BX, BY + 7.7, 1.75), mat("kayu_papan_tn", "#5a4430"), bevel=0.02), 0.003)
    MW, MHt = 1.8, 1.8 * 2180 / 2400
    bidang("peta_briefing", MW, MHt, (BX, BY + 7.64, 1.75), mat_gambar("peta_briefing.png", tekstur("peta_briefing.png"), rough=0.8))
    def titik_peta(lon, lat):
        u = (lon - 128.8) / 5.8; v = (35.6 - lat) / 4.4
        return Vector((BX + (u - 0.5) * MW, BY + 7.6, 1.75 + (0.5 - v) * MHt))
    pin_m = mat("kepala_pin", "#c82a24", rough=0.35); jarum_m = mat("jarum_pin", "#c8ccd0", metal=0.9, rough=0.2)
    for k, (lon, lat, fr) in enumerate(((132.46, 34.39, 0.12), (130.88, 33.88, 0.42), (129.87, 32.75, 0.72))):
        q = titik_peta(lon, lat)
        pn = empty(f"pin{k}", tuple(q))
        rod(f"pin_jarum{k}", (0, 0, 0), (0, -0.05, 0), 0.003, jarum_m, parent=pn)
        sphere(f"pin_kepala{k}", 0.018, (0, -0.055, 0), pin_m, parent=pn, seg=12)
        f = a13d + int((b13d - a13d) * fr)
        kunci(pn, "location", [(f - 6, tuple(q + Vector((0.05, -0.25, 0.08)))), (f, tuple(q))])
        kunci(pn, "scale", [(1, (0.001,) * 3), (f - 7, (0.001,) * 3), (f - 6, (1, 1, 1))], interp="CONSTANT")
    for k in range(6):                                                  # kursi lipat (LD) & awak duduk (dari belakang, siluet)
        x = BX - 2.4 + (k % 3) * 1.4; y = BY + 2.5 + (k // 3) * 1.4
        G(box(f"kursi_lipat{k}", (0.45, 0.45, 0.04), (x, y, 0.45), mat("kursi_lipat", "#4a4e44", metal=0.4, rough=0.5), bevel=0.01), 0.002)
        G(box(f"sandaran_lipat{k}", (0.45, 0.04, 0.4), (x, y - 0.22, 0.75), mat("kursi_lipat", "#4a4e44", metal=0.4, rough=0.5), bevel=0.01), 0.002)
        for sx in (-1, 1):
            rod(f"kaki_lipat{k}{sx}", (x + sx * 0.2, y - 0.2, 0), (x + sx * 0.2, y + 0.2, 0.45), 0.012, mat("kursi_lipat", "#4a4e44", metal=0.4, rough=0.5))
        if k >= 3:
            P = T(f"AwakBriefing{k}", (x, y + 0.05, 0.3), math.pi, kulit="#2a2420", baju="#4a4a3a", celana="#3a3a2e", rambut="#1a1410")
            pose(P, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3)
    lg = lampu("lampu_gantung_tenda", "POINT", 90, "#ffd8a0", (BX, BY + 5.5, 3.2), ukuran=0.1)
    sphere("bohlam_tenda", 0.06, (BX, BY + 5.5, 3.2), mat("bohlam_tn", "#000000", emit="#ffe0a8", strength=30), seg=10)
    rod("kabel_bohlam_tn", (BX, BY + 5.5, 3.26), (BX, BY + 5.5, 4.0), 0.006, mat("kabel_hitam", "#111111"))
    isi_t = lampu("isi_tenda", "AREA", 60, "#ffe0b0", (BX, BY + 3.5, 3.0), ukuran=2.0); arahkan(isi_t, (BX, BY + 7.6, 1.6))
    # ------------------------------------------------ 13e–13h Enola Gay di ujung barat landasan
    a13e, b13e, _ = RANGE["13e"]; a13g, b13g, _ = RANGE["13g"]; a13h, b13h, _ = RANGE["13h"]
    EG = b29("enola_gay", (-1300, 0, 3.6), rz=math.pi / 2); roda_b29(EG, "enola_gay")
    bidang("enola_tulisan", 2.4, 0.45, (-1.47, -7.6, -0.25), mat_gambar("enola_gay.png", tekstur("enola_gay.png"), rough=0.5, alpha=True), rot=(0, 0, -math.pi / 2), parent=EG["root"])
    pilot = T("PilotSiluet", (-0.35, -8.6, -0.9), 0.0, parent=EG["root"], kulit="#141414", baju="#1e1e1c", celana="#1e1e1c", rambut="#0a0a0a", topi="captain", warna_topi="#141414")
    pose(pilot, 1, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.3, shR=(-1.0, 0.1, 0), elR=0.8, shL=(-1.0, -0.1, 0), elL=0.8)
    lampu("panel_kokpit", "POINT", 25, "#ffb060", (0, -9.6, -0.5), ukuran=0.2, parent=EG["root"])
    for k, (x, y) in enumerate(((-1330, -40), (-1270, -42), (-1300, 45))):
        sp = lampu(f"sorot_enola{k}", "SPOT", 3.0e5, "#f0f2ff", (x, y, 9), ukuran=0.4); arahkan(sp, (-1300, 0, 3))
        sp.data.spot_size = math.radians(30); sp.data.spot_blend = 0.5
        per_shot(sp.data, "energy", {"13e": 3.0e5, "13g": 3.0e5}, 0)
        G(cyl(f"tiang_sorot_enola{k}", 0.5, 0.8, (x, y + (1.2 if y < 0 else -1.2) * -1, 8.6), mat("lampu_sorot_badan", "#3a3a3a", metal=0.5, rough=0.4), seg=16), 0.003)
        for sx in (-1, 1):
            rod(f"kaki_sorot_enola{k}{sx}", (x + sx * 1.2, y, 0), (x, y, 8.4), 0.06, mat("kaki_sorot", "#3a3a3a"))
    for k in range(4):                                                  # awak naik (siluet berjalan ke tangga hidung)
        Q = T(f"AwakNaik{k}", (-1300 - 8 - k * 1.3, -9, 0), 0.0, kulit="#141414", baju="#1e1e1c", celana="#1e1e1c", rambut="#0a0a0a")
        PK.rute(Q, a13e - 30 + k * 18, [(-1300 - 8 - k * 1.3, -9, 0), (-1300 + 6.5, -1.5, 0)], kec=1.2)
        tampak_shot(Q["root"], ["13e"])
    rod("tangga_hidung", (-1300 + 7.6, -0.9, 0), (-1300 + 7.9, -0.9, 2.4), 0.05, mat("tangga_logam", "#8a8e90", metal=0.7))
    # 13h lepas landas panjang (posisi awal = posisi 13e/13g, terangkat di ujung timur)
    D = b13h - a13h; fa = lambda u: a13h + int(D * u)
    kunci(EG["root"], "location", [(a13h - 3, (-1300, 0, 3.6)), (a13h - 2, (640, 0, 3.6)), (fa(0.25), (705, 0, 3.6)), (fa(0.5), (900, 0, 3.6)),
                                   (fa(0.75), (1230, 0, 3.6)), (b13h + 20, (1700, 0, 34))], interp="LINEAR")
    for fc in EG["root"].animation_data.action.fcurves:                 # lompat dari posisi 13e/13g ke tengah landasan (sebelum frame pertama 13h)
        if fc.data_path == "location": fc.keyframe_points[0].interpolation = "CONSTANT"
    kunci(EG["root"], "rotation_euler", [(fa(0.75), (0, 0, math.pi / 2)), (b13h + 20, (0, 0.1, math.pi / 2))])
    B.putar_prop(EG, a13e - 60, b13h + 20, rpm=1500)
    # ------------------------------------------------ kamera
    per_shot(scn.view_settings, "exposure", {"12k": 1.2, "13a": 1.0, "13c": 1.0, "13e": 0.6, "13g": 0.4, "13h": 1.0, "13d": 0.3}, bawaan=scn.view_settings.exposure)
    cam("13a", (296.5, 197.4, 15.4), (-200, -60, 0), 24, keys_tgt=[(0.55, (-500, 40, 4)), (1.0, (279, 186, 14))], keys_loc=[(1.0, (296.3, 197.2, 15.8))], goyang=0.0015)
    cam("13c", (560, -58, 1.4), (300, 0, 8), 28, keys_tgt=[(1.0, (700, 0, 26))], goyang=0.0015)
    cam("13d", (BX - 0.9, BY + 5.4, 1.65), (BX + 0.38, BY + 7.6, 1.92), 40, keys_tgt=[(0.35, (BX + 0.38, BY + 7.6, 1.92)), (0.55, (BX - 0.17, BY + 7.6, 1.73)), (0.75, (BX - 0.17, BY + 7.6, 1.73)), (1.0, (BX - 0.51, BY + 7.6, 1.48))],
        keys_loc=[(1.0, (BX - 0.6, BY + 5.6, 1.6))], goyang=0.0015)
    cam("13e", (-1293.5, -14, 0.9), (-1300, -1, 3.2), 28, keys_loc=[(0.6, (-1293, -13, 1.3)), (1.0, (-1296.0, -12.5, 4.2))], keys_tgt=[(0.6, (-1300, 0, 3.0)), (1.0, (-1300 + 8.6, 0, 3.4))],
        keys_lens=[(0.6, 28), (1.0, 45)], goyang=0.0015)
    cam("13g", (-1300 + 9.5, -5.2, 2.9), (-1300 + 7.6, -1.47, 3.35), 50, keys_loc=[(1.0, (-1300 + 7.4, -5.3, 2.9))], keys_tgt=[(1.0, (-1300 + 6.6, -1.47, 3.35))], goyang=0.0012)
    cam("13h", (-64, 8, -2.0), (0, -6, 0.5), 28, parent=EG["root"], target_parent=EG["root"], goyang=0.002)
    cam("12k", (-575, 25, 1.3), (-470, 110, 11), 28, keys_loc=[(1.0, (-566, 36, 1.4))], goyang=0.0015)
