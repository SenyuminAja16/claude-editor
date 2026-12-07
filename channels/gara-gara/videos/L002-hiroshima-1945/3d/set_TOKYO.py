"""Set TOKYO — serangan bom pembakar, 9–10 Maret 1945.
TOKYO-malam: 6d pembuka dari atap: lautan rumah kayu beratap genteng, lampu redup, sirene di tiang; LD jemuran & tiang listrik
             6e dari jalan menengadah: pengebom besar terbang rendah, pintu bom terbuka, lampu sorot.
TOKYO-api:   6f dari gang: batang bom pembakar berjatuhan, atap menyala, api melompat dari rumah ke rumah
             6g dari bukit: lautan api di bawah langit asap merah.
TOKYO-pagi:  6h pagi kelabu: kota rata berasap, sungai, beberapa cerobong & gudang batu tegak.
Kota: grid rumah di sekitar (0,0); sungai memanjang di X pada y≈120; bukit kamera 6g di (−420, −520).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import pustaka as PK
from b29 import b29, putar_prop
from suasana import tiang_listrik, kabel

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.9, vinyet=0.45, hangat=0.06, hidup=0.25)
MALAM = ("6d", "6e"); API = ("6f", "6g"); PAGI = ("6h",)


def _mat_kota():
    kayu = Z.mat_foto("kayu_tokyo", "Planks037A", 0.6, tint="#5a4430", tint_kuat=0.65, kotor=0.4)
    atap = Z.mat_foto("kawara", "RoofingTiles006", 1.5, tint="#585c64", tint_kuat=0.97, kotor=0.2)
    jendela = mat("shoji_malam", "#d8c8a0", emit="#ffb860", strength=3.0, rough=0.9)
    return kayu, atap, jendela


def rumah_jp(nama, loc, w, d, h, rz, kayu, atap, jendela, lantai2=False, rr=None):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    hh = h * (1.7 if lantai2 else 1.0)
    box(nama + "_dinding", (w, d, hh), (0, 0, hh / 2), kayu, parent=root, bevel=0.02)
    tr = 0.42
    for sy in (-1, 1):
        box(f"{nama}_atap{sy}", (w + 0.7, (d / 2) / math.cos(tr) + 0.5, 0.14), (0, sy * d / 4, hh + d / 4 * math.tan(tr)), atap,
            rot=(sy * -tr, 0, 0), parent=root, bevel=0.02)
    box(nama + "_bubungan", (w + 0.8, 0.3, 0.2), (0, 0, hh + d / 2 * math.tan(tr)), mat("bubungan_jp", "#2a2c30"), parent=root, bevel=0.03)
    if rr is None or rr.random() < 0.55:
        box(nama + "_shoji", (w * 0.45, 0.05, 0.8), (rr.uniform(-0.2, 0.2) * w if rr else 0, -d / 2 - 0.03, 1.3), jendela, parent=root, bevel=0)
    return root


def bangun():
    rr = random.Random(45)
    L = Langit("#2a3048", "#1a2038", "#0a0e1c", 0.9)
    L.atur({"6d": ("#3a4260", "#28304c", "#121a30", 1.3), "6e": ("#4a5272", "#343c5c", "#1c2440", 1.5), "6f": ("#4a1a0a", "#2a0e08", "#100606", 0.8), "6g": ("#6a2410", "#3a120a", "#140806", 1.0), "6h": ("#b4b2ae", "#a4a4a2", "#8a8c90", 1.4)})
    bulan = matahari("bulan", 0.35, "#a8b8ff", (math.radians(50), 0, math.radians(30)), sudut=0.01)
    per_shot(bulan.data, "energy", {"6h": 3.2, "6f": 0.3, "6g": 0.3}, bawaan=10.0)
    per_shot(bulan.data, "color", {"6h": (0.9, 0.9, 0.92)}, bawaan=(0.75, 0.8, 1.0))
    kayu, atap, jendela = _mat_kota()
    per_shot(jendela.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", {"6d": 3.0, "6e": 3.0}, bawaan=0.0)
    # tanah & jalan & sungai
    Z.tanah("tanah_kota", (2400, 2400), loc=(0, 0, 0), aid="Ground054", tint="#4a4440", kuat=0.7, skala=0.2)
    air = mat("sungai", "#2a3438", rough=0.08, spec=0.7)
    box("sungai", (2400, 40, 0.3), (0, 120, -0.1), air, bevel=0)
    for sy in (-1, 1):
        box(f"tanggul_sungai{sy}", (2400, 3, 1.2), (0, 120 + sy * 21.5, 0.3), mat("batu_tanggul", "#6a6660"), bevel=0.05)
    rumah_jp_list = []
    # rumah dekat (detail) — grid gang sempit
    for i in range(-14, 15):
        for j in range(-12, 9):
            x, y = i * 9.0 + rr.uniform(-0.6, 0.6), j * 8.5 + rr.uniform(-0.5, 0.5)
            if abs(i) == 0 or j == -2: continue                 # jalan utama (x≈0) & jalan melintang (y≈−17)
            w, d = rr.uniform(5.5, 7.5), rr.uniform(5.0, 6.8)
            r = rumah_jp(f"rmh{i}_{j}", (x, y, 0), w, d, 2.8, rr.choice((0, math.pi)) + rr.uniform(-0.04, 0.04), kayu, atap, jendela,
                         lantai2=rr.random() < 0.3, rr=rr)
            rumah_jp_list.append((r, x, y))
    # kota jauh (murah): balok rendah beratap gelap sampai cakrawala
    jauh_m = mat("atap_jauh", "#2e3034", rough=0.8)
    jauh_api = mat("atap_jauh_api", "#2e3034", emit="#ff6a1a", strength=0.0, rough=0.8)
    per_shot(jauh_api.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", {"6g": 2.2, "6f": 1.0}, bawaan=0.0)
    for k in range(2600):
        x, y = rr.uniform(-1100, 1100), rr.uniform(-1100, 1100)
        if abs(x) < 140 and -110 < y < 80: continue
        if abs(y - 120) < 26: continue
        w, d = rr.uniform(6, 12), rr.uniform(6, 10)
        box(f"jauh{k}", (w, d, rr.uniform(3, 6)), (x, y, 1.5), jauh_api if rr.random() < 0.5 else jauh_m, rot=(0, 0, rr.uniform(-0.1, 0.1)), bevel=0)
    for k in range(24):                                      # lampu rumah & jalan (cahaya hangat malam)
        x, y = rr.uniform(-60, 60), rr.uniform(-60, 40)
        pl = lampu(f"lampu_rumah{k}", "POINT", 400, "#ffb060", (x, y, 3.0), ukuran=0.4)
        per_shot(pl.data, "energy", {"6d": 400, "6e": 400}, bawaan=0.0)
    # tiang listrik, kabel, sirene, jemuran (LD 6d)
    mtiang = mat("kayu_tiang", "#4a3a2a")
    tiangs = []
    for k in range(12):
        t = tiang_listrik(f"tiang{k}", (3.2, -100 + k * 15, 0), mtiang, tinggi=8)
        tiangs.append(t)
    for k in range(11):
        kabel(f"kabel{k}", Vector((3.2, -100 + k * 15, 7.6)), Vector((3.2, -85 + k * 15, 7.6)), kendur=0.5, m=mat("kabel_hitam", "#111111"))
    sir = empty("sirene", (3.2, -40, 8.4))
    G(cyl("sirene_b", 0.35, 0.6, (0, 0, 0), mat("sirene_abu", "#7a7e80", metal=0.6), parent=sir, seg=16), 0.004)
    G(cyl("sirene_c", 0.5, 0.25, (0, -0.4, 0), mat("sirene_abu", "#7a7e80", metal=0.6), r2=0.3, rot=(math.pi / 2, 0, 0), parent=sir, seg=16), 0.004)
    jem = mat_textured("kain_jemur", "#c8c0b0", "#9a9080", "cloth", 8)
    rod("tali_jemur", (-12.5, -9.2, 7.3), (-9.0, -9.2, 7.3), 0.01, mat("tali", "#2a2a2a"))
    for k in range(3):
        bidang(f"jemuran{k}", 0.55, 0.8, (-11.6 + k * 0.75, -9.2, 6.85), jem, rot=(0, 0, rr.uniform(-0.1, 0.1)))
    tampak_shot(bpy.data.objects["tali_jemur"], MALAM)
    # ------------------------------------------------ 6e pengebom rendah + lampu sorot
    a, b, _ = RANGE["6e"]; a2, b2, _ = RANGE["6f"]; a3, b3, _ = RANGE["6g"]
    pesawat = []
    for k in range(9):
        E = b29(f"bom{k}", (0, 0, 0), s=1.0)
        x0 = -40 + (k % 3) * 70 + rr.uniform(-15, 15); z0 = 260 + (k // 3) * 60 + rr.uniform(-20, 20); y0 = -520 - (k // 3) * 160
        kunci(E["root"], "location", [(a - 60, (x0, y0, z0)), (b + 60, (x0, y0 + 1100, z0))], "LINEAR")
        E["root"].rotation_euler = (0, 0, 0)
        for p in E["pintu"]:
            p.rotation_euler = (0, 1.2 * (1 if p.location.x > 0 else -1), 0)
        putar_prop(E, a - 10, b + 10)
        tampak_shot(E["root"], ["6e"])
        pesawat.append(E)
    sorot = bpy.data.materials.new("sorot_cahaya"); sorot.use_nodes = True
    N = sorot.node_tree.nodes; Lk = sorot.node_tree.links; N.remove(N["Principled BSDF"])
    em = N.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*lin("#dce8ff"), 1); em.inputs["Strength"].default_value = 0.035
    tr = N.new("ShaderNodeBsdfTransparent"); ad = N.new("ShaderNodeAddShader")
    Lk.new(em.outputs[0], ad.inputs[0]); Lk.new(tr.outputs[0], ad.inputs[1]); Lk.new(ad.outputs[0], N["Material Output"].inputs["Surface"])
    try: sorot.surface_render_method = "BLENDED"
    except Exception: pass
    for k in range(5):
        x = -260 + k * 130
        o = cyl(f"sorot{k}", 1.0, 900, (0, 0, 450), sorot, r2=14, seg=20, bevel=0); o.visible_shadow = False
        piv = empty(f"sorot_piv{k}", (x, 60 + rr.uniform(-80, 80), 0)); o.parent = piv
        kunci(piv, "rotation_euler", [(a, (rr.uniform(-0.5, 0.5), rr.uniform(-0.4, 0.4), 0)), (b, (rr.uniform(-0.5, 0.5), rr.uniform(-0.4, 0.4), 0))])
        tampak_shot(o, ["6e"])
    # ------------------------------------------------ 6f bom pembakar berjatuhan, atap menyala berurutan
    m_bom = mat("bom_bakar", "#4a4e52", metal=0.6, rough=0.4); m_pita = mat("pita_bom", "#e8e4da", rough=0.8)
    for k in range(40):
        x, y = rr.uniform(-30, 30), rr.uniform(-60, 20)
        f0 = a2 - 20 + rr.randint(0, (b2 - a2) + 10)
        o = cyl(f"batang_bom{k}", 0.08, 0.55, (0, 0, 0), m_bom, seg=6, bevel=0)
        pt = bidang(f"pita{k}", 0.08, 0.9, (0, 0, 0.7), m_pita); pt.parent = o
        kunci(o, "location", [(f0, (x, y, 90)), (f0 + 30, (x + rr.uniform(-2, 2), y, 2.5))], "LINEAR")
        tampak(o, 1, False); tampak(o, f0, True); tampak(o, f0 + 30, False)
        tampak_shot(o, ["6f"])
    nyala = sorted(rumah_jp_list, key=lambda t: math.hypot(t[1] - 0, t[2] + 20))
    for k, (r, x, y) in enumerate(nyala[:30]):
        f0 = a2 - 60 + k * 3
        PK.api_sisa(f"api_r{k}", (x, y, 4.0), f0, b3 + 10, n=8, skala=1.6, seed=k + 3, lampu_kuat=3000)
        if k % 4 == 0:
            PK.asap_terus(f"asap_r{k}", (x, y, 6), f0, b3 + 10, tiap=6, skala=2.2, seed=k + 50, naik=10, lebar=2,
                          warna=("#2a1a14", "#3a2420", "#4a2e22"), pijar=True, lembut=True, garis_asap=False)
    # 6g: kolom asap merah di atas kota jauh
    for k in range(10):
        x, y = rr.uniform(-700, 700), rr.uniform(-200, 900)
        PK.asap_terus(f"asap_kota{k}", (x, y, 20), a3 - 90, b3 + 10, tiap=3, skala=22, seed=k + 80, naik=14, lebar=1.0,
                      warna=("#5a2416", "#3a1a12", "#7a3a20"), pijar=True, lembut=True, garis_asap=False)
    lm = lampu("cahaya_api", "AREA", 400000, "#ff6a20", (0, 200, 40), ukuran=900); arahkan(lm, (0, 200, 200))
    per_shot(lm.data, "energy", {"6g": 400000}, bawaan=0.0)
    lf = lampu("cahaya_gang", "AREA", 0, "#ff7a30", (0, -30, 25), ukuran=40); arahkan(lf, (0, -20, 0))
    per_shot(lf.data, "energy", {"6f": 60000}, bawaan=0.0)
    f6h = RANGE["6h"][0]
    for o in [o for o in bpy.data.objects if o.name.startswith(("api_r", "asap_r", "asap_kota"))]:
        tampak(o, f6h, False)
    # ------------------------------------------------ 6h pagi: kota rata — rumah disembunyikan, puing & cerobong
    for r, x, y in rumah_jp_list:
        tampak_shot(r, MALAM + API)
    for o in [o for o in bpy.data.objects if o.name.startswith("jauh")]:
        per_shot(o, "scale", {"6h": (1, 1, 0.12)}, bawaan=(1, 1, 1))
    puing = [mat(f"puing{i}", c, rough=0.95) for i, c in enumerate(("#3a3634", "#2a2826", "#5a524c", "#6a625a"))]
    for k in range(900):
        x, y = rr.uniform(-150, 150), rr.uniform(-120, 90)
        o = box(f"puing{k}", (rr.uniform(0.5, 3), rr.uniform(0.5, 3), rr.uniform(0.1, 0.6)), (x, y, 0.15), puing[k % 4],
                rot=(rr.uniform(-0.3, 0.3), rr.uniform(-0.3, 0.3), rr.uniform(0, 3.1)), bevel=0)
        tampak_shot(o, PAGI)
    batu = Z.mat_foto("bata_gudang", "Bricks097", 0.8, tint="#7a6a5a", tint_kuat=0.5, kotor=0.6)
    for k in range(8):
        x, y = rr.uniform(-120, 120), rr.uniform(-100, 70)
        if k < 4:
            o = cyl(f"cerobong_batu{k}", 1.2, rr.uniform(14, 22), (x, y, 9), batu, r2=0.9, seg=12)
        else:
            o = box(f"gudang_batu{k}", (8, 6, 6), (x, y, 3), mat("kura_putih", "#bab4a8", rough=0.9), bevel=0.1)
        tampak_shot(o, PAGI)
    for k in range(6):
        PK.asap_terus(f"asap_pagi{k}", (rr.uniform(-120, 120), rr.uniform(-100, 70), 1), RANGE["6h"][0], RANGE["6h"][1] + 10, tiap=8, skala=2.5,
                      seed=k + 90, naik=10, lebar=1.5, warna=("#6a6866", "#7a7876", "#5a5856"), pijar=False, lembut=True, garis_asap=False)
    # kamera
    cam("6d", (-9, -10.5, 7.2), (40, 80, 2), 24, keys_loc=[(1.0, (-7, -11.0, 7.2))], keys_tgt=[(1.0, (60, 70, 2))], goyang=0.002)
    cam("6e", (1.0, -40, 1.6), (10, 20, 280), 24, keys_tgt=[(1.0, (10, 160, 280))], goyang=0.004)
    cam("6f", (0.6, -6, 1.7), (0, -30, 5), 32, keys_loc=[(1.0, (0.6, -2, 1.7))], goyang=0.004)
    cam("6g", (-420, -520, 120), (100, 300, 30), 24, goyang=0.002)
    cam("6h", (-60, -150, 70), (20, 20, 0), 28, keys_loc=[(1.0, (-75, -175, 78))], goyang=0.002)
