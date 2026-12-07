"""Set B — Wimpole Street, London, subuh Minggu 10 Nov 1935 (2b, 3a, 3c, 3d, 3e). Satuan meter. Jalan GENERIK bergaya
Georgia, bukan rekonstruksi rumah nyata (storyboard.md "Aturan khusus": tanpa sosok di jendela, tanpa korban).

Jalan membujur di sumbu X (y −4…4), trotoar y ±4…±6. Deret rumah utara (y 6, depan menghadap −Y) dengan rumah dokter di x 0
(pintu nomor 27, jendela lantai dasar berpijar jingga, asap keluar dari jendela atas). Deret selatan (y −6, menghadap +Y) =
rumah tetangga di x 1,8 (jendela lantai 1 menyala, siluet pria memegang telepon di 3c). Tiang alarm kebakaran di trotoar utara x −7.
2b lebar rendah menyusuri jalan · 3a rumah dokter dari seberang, dorong · 3c mobil pemadam datang dari barat, kamera geser mengikuti ·
3d dekat tiang alarm, tangan memecah kaca & menarik tuas (pudar warna di komposisi) · 3e pagi kelabu dari jendela rumah seberang.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P
import zaman as Z

SELESAI = dict(bloom_kuat=0.35, bloom_ambang=1.2)
OBJ = {}
rr = random.Random(35)
DOKTER_X = 0.0
TETANGGA_X = 1.8
ALARM = Vector((-7.0, 4.6, 0.12))


def kabut(kuat=0.018):
    """Kabut London: volume tipis di seluruh jalan (EEVEE volumetrik)."""
    m = bpy.data.materials.new("kabut"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    for n in list(N): N.remove(n)
    out = N.new("ShaderNodeOutputMaterial"); vol = N.new("ShaderNodeVolumePrincipled")
    vol.inputs["Color"].default_value = (*lin("#b8c0c8"), 1); vol.inputs["Density"].default_value = kuat
    vol.inputs["Emission Color"].default_value = (*lin("#8a96a6"), 1); vol.inputs["Emission Strength"].default_value = 0.03
    OBJ["kabut_emisi"] = vol.inputs["Emission Strength"]
    L.new(vol.outputs[0], out.inputs["Volume"])
    o = box("kabut_volume", (90, 40, 22), (0, 0, 10.5), m, bevel=0)
    o.visible_shadow = False
    OBJ["kabut"] = vol.inputs["Density"]
    try:
        scn.eevee.volumetric_end = 80; scn.eevee.volumetric_tile_size = "4"
    except Exception: pass


def bangun_dunia():
    L = Langit("#b4bcc4", "#94a2b2", "#6a7a92", 1.3); OBJ["langit"] = L
    L.atur({"3e": ("#d4d8dc", "#bcc2c8", "#9aa4b0", 1.5)}, ("#b4bcc4", "#94a2b2", "#6a7a92", 1.3))
    bulan = matahari("subuh", 1.6, "#b8c8e0", (math.radians(68), 0, math.radians(30)), sudut=0.2)
    per_shot(bulan.data, "energy", {"3e": 2.6}, 1.6)
    isi = lampu("isi_langit", "AREA", 4000, "#c0cce0", (0, 0, 20), ukuran=50); arahkan(isi, (0, 0, 0))
    jalan = mat_textured("jalan_batu", "#5a5a5c", "#4a4a4e", "cloth", 1.6, rough=0.55, extra_dark="#3a3a3e")
    G(box("jalan", (100, 8, 0.1), (0, 0, -0.05), jalan, bevel=0))
    tr = P.mat_ubin("trotoar", "#9a968e", "#8e8a82", "#6a665e", 0.9, rough=0.7)
    for sy in (-1, 1):
        G(box("trotoar", (100, 2.2, 0.16), (0, sy * 5.1, 0.08), tr, bevel=0), 0.01)
        G(box("kerb", (100, 0.2, 0.18), (0, sy * 4.05, 0.09), mat("kerb", "#b8b2a6", rough=0.7), bevel=0.01), 0.008)
    # deret rumah utara (dokter di tengah) & selatan (tetangga)
    bata = ["#8a4a32", "#7a4030", "#946048", "#6e3a2c", "#8a5a40", "#7e4a36"]
    pintu = ["#1e3a2a", "#2a2a4a", "#5a1e1e", "#1c1c1c", "#2a4a5a"]
    x = -30.0; i = 0
    while x < 34:
        dok = abs(x - DOKTER_X) < 0.1
        nyala = {(0, 1), (0, 2)} if dok else ({(1, 1)} if i % 3 == 0 else set())
        R = Z.rumah_georgia(f"utara{i}", (x, 6.2, 0.16), 0.0, w=6.0, lantai=4, bata=bata[i % 6], pintu=pintu[i % 5], seed=i,
                            nyala=nyala, tex_nomor="nomor_27.png" if dok else None)
        if dok: OBJ["dokter"] = R
        Z.pagar_besi(f"pagar_u{i}", (x - 2.3, 6.0, 0.16), (x + 2.6, 6.0, 0.16))
        x += 6.0; i += 1
    x = -28.2; i = 0
    while x < 36:
        teta = abs(x - TETANGGA_X) < 0.1
        nyala = {(1, 1)} if teta else ({(0, 2)} if i % 4 == 1 else set())
        R = Z.rumah_georgia(f"selatan{i}", (x, -6.2, 0.16), math.pi, w=6.0, lantai=4, bata=bata[(i + 3) % 6], pintu=pintu[(i + 2) % 5], seed=40 + i, nyala=nyala)
        if teta: OBJ["tetangga"] = R
        Z.pagar_besi(f"pagar_s{i}", (x - 2.6, -6.0, 0.16), (x + 2.3, -6.0, 0.16))
        x += 6.0; i += 1
    for k, xx in enumerate((-18, -6, 6, 18)):
        for sy in (-1, 1):
            Z.lampu_gas(f"gas{k}{sy}", (xx + (3 if sy < 0 else 0), sy * 4.4, 0.16), nyala=True, kuat=40)
    OBJ["alarm"] = Z.tiang_alarm("alarm", tuple(ALARM), rotz=0.0)
    # kotak pos merah, tong sampah, gerobak susu
    mr = mat("merah_pos", "#b8221a", rough=0.35)
    G(cyl("kotak_pos", 0.28, 1.3, (9.5, 4.7, 0.81), mr, parent=None, seg=20), 0.008)
    G(sphere("kotak_pos_atas", 0.3, (9.5, 4.7, 1.46), mr, scale=(1, 1, 0.45)), 0.006)
    for k, (xx, yy) in enumerate(((-12, 5.6), (13, -5.6), (4.5, 5.6))):
        G(cyl(f"tong{k}", 0.25, 0.7, (xx, yy, 0.51), mat("tong_seng", "#7a7e80", metal=0.6, rough=0.4), seg=16), 0.006)
    gerobak = empty("gerobak_susu", (14.0, 2.5, 0)); OBJ["gerobak"] = gerobak
    G(box("gerobak_bak", (1.4, 0.8, 0.5), (0, 0, 0.75), mat_textured("kayu_gerobak", "#3a5a8a", "#2e4a74", "wood", 3), parent=gerobak, bevel=0.02), 0.006)
    for sy in (-1, 1): Z.roda("gerobak_roda", (0, sy * 0.45, 0.4), r=0.4, w=0.06, parent=gerobak).rotation_euler = (math.pi / 2, 0, 0)
    for k in range(8): G(cyl("botol_susu", 0.04, 0.2, (-0.5 + k * 0.14, 0, 1.1), mat("botol_susu", "#f4f2ea", rough=0.2), parent=gerobak, seg=10), 0.002)
    rod("gerobak_gagang", (-0.7, 0, 0.9), (-1.3, 0, 1.0), 0.02, mat("kayu_gagang", "#5a3a22"), parent=gerobak)


def abu(obs):
    """Asap rumah tinggal: ganti gumpal 'pijar' (jingga) bawaan asap_terus dengan abu tua."""
    m = bpy.data.materials.get("asap_abu_tua") or mat("asap_abu_tua", "#3e3a37", rough=1.0)
    for o in obs:
        if o.data.materials and o.data.materials[0].name.endswith("_pijar"): o.data.materials[0] = m
    return obs


def bangun_api():
    """Rumah dokter: pijar jingga berkedip di lantai dasar, asap keluar dari jendela atas (3a, 3c); 3e asap tipis, jendela gelap."""
    R = OBJ["dokter"]; root = R["root"]
    a0 = RANGE["3a"][0]; a1 = RANGE["3d"][1]; e0, e1, _ = RANGE["3e"]
    for k in (1, 2):
        x, z = R["jendela"][(0, k)]
        L = lampu(f"api_dalam{k}", "POINT", 0, "#ff7a2a", (x, 0.8, z - 0.2), ukuran=0.5, parent=root)
        keys = [(1, 0.0), (a0 - 1, 0.0)] + [(f, rr.uniform(380, 700)) for f in range(a0, a1, 3)] + [(e0, 0.0)]
        kunci(L.data, "energy", keys)
    bpy.context.view_layer.update()
    for (lt, k) in ((3, 1), (3, 2), (2, 1), (0, 1), (0, 2)):
        x, z = R["jendela"][(lt, k)]
        wp = root.matrix_world @ Vector((x, -0.35, z + (0.7 if lt == 0 else 0.4)))
        abu(P.asap_terus(f"asap{lt}{k}", tuple(wp), a0, a1, tiap=5, skala=0.5 if lt else 0.4, seed=lt * 7 + k, naik=6.0, lebar=0.5,
                         warna=("#4a4643", "#5e5955", "#75706b")))
        if lt:
            abu(P.asap_terus(f"asap_tipis{lt}{k}", tuple(wp), e0, e1, tiap=8, skala=0.35, seed=lt * 9 + k, naik=5.0, lebar=0.4,
                             warna=("#8a8682", "#9a9692", "#aaa6a2")))
    # bahan jendela lantai dasar → berpijar jingga di 3a–3d, gelap di 3e
    for k in (1, 2):
        ob = bpy.data.objects[f"{root.name}_kaca0{k}"]
        ob.data = ob.data.copy(); m = mat(f"kaca_api{k}", "#2a1a14", rough=0.3, emit="#ff7a2a", strength=4.0)
        ob.data.materials.clear(); ob.data.materials.append(m)
        inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        P.kunci_nilai(inp, [(1, 4.0)] + [(f, rr.uniform(2.5, 5.0)) for f in range(a0, a1, 4)] + [(e0, 0.05)])


def bangun_tetangga_jendela():
    """Siluet pria memegang telepon tiang di jendela lantai 1 rumah tetangga (3c, dari jauh)."""
    R = OBJ["tetangga"]; root = R["root"]; x, z = R["jendela"][(1, 1)]
    s = empty("siluet", (x, -0.06, z - 0.7), root)
    hit = mat("siluet_hitam", "#141414", rough=1.0)
    sphere("siluet_kepala", 0.2, (0, 0, 0.95), hit, parent=s)
    sphere("siluet_bahu", 1.0, (0, 0, 0.45), hit, scale=(0.36, 0.08, 0.38), parent=s)
    cyl("siluet_lengan", 0.06, 0.4, (0.22, 0, 0.78), hit, rot=(0, 0.5, 0), parent=s)
    cyl("siluet_gagang", 0.04, 0.12, (0.2, 0, 1.0), hit, parent=s)
    tampak_shot(s, ["3c"])


def bangun_mobil():
    Mb = Z.mobil_pemadam("pemadam", (-40, -1.6, 0), rotz=-math.pi / 2); OBJ["mobil"] = Mb
    root = Mb["root"]
    a, b, _ = RANGE["3c"]; e0, e1, _ = RANGE["3e"]
    tiba = b - 10
    P.gerak(root, [(1, (-60, -1.6, 0)), (a - 1, (-60, -1.6, 0)), (a, (-26, -1.6, 0)), (tiba, (-1.0, -1.8, 0)), (b, (-0.6, -1.8, 0)),
                   (e0, (-4.0, -2.0, 0))])
    for o in Mb["roda"]:
        P.gerak(o, [(a, (0, math.pi / 2, 0)), (tiba, (-28, math.pi / 2, 0)), (b, (-28.4, math.pi / 2, 0))], "rotation_euler")
    lon = Mb["lonceng"]
    for f in range(a, b, 4):
        lon.rotation_euler = (0.35 * (1 if (f // 4) % 2 else -1), 0, 0); lon.keyframe_insert("rotation_euler", frame=f)
    # awak: dua pemadam duduk di kursi depan (3c), dua berdiri di samping mobil (3e)
    awak = []
    for k, x in enumerate((-0.45, 0.45)):
        Q = T(f"Pemadam{k}", (x, 1.0, 1.05), math.pi, parent=root, kulit=("#e8b896", "#d9a47e")[k], baju="#1e2430", celana="#1e2430", seed=500 + k)
        Z.helm_pemadam(Q)
        seketika(Q, F0, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, shL=(-0.9, 0, 0), shR=(-0.9, 0, 0), elL=0.9, elR=0.9)
        tampak_shot(Q["root"], ["3c"]); awak.append(Q)
    for k, (p, rz) in enumerate((((1.0, -4.4, 0.16), math.radians(170)), ((-1.6, -3.0, 0.0), math.radians(200)))):
        Q = T(f"PemadamB{k}", p, rz, kulit=("#e0ae8a", "#c99470")[k], baju="#1e2430", celana="#1e2430", seed=520 + k)
        Z.helm_pemadam(Q); tampak_shot(Q["root"], ["3e"])
    # selang di trotoar basah (3e)
    sg = empty("selang_3e", (0, 0, 0))
    pts = [Vector((-3.2, -1.2, 0.06)), Vector((-2.2, 0.8, 0.06)), Vector((-1.0, 3.0, 0.06)), Vector((-0.5, 4.6, 0.2)), Vector((-1.2, 6.0, 0.3))]
    for p0, p1 in zip(pts, pts[1:]): G(rod("selang", tuple(p0), tuple(p1), 0.06, mat("selang_kanvas", "#c9b48a", rough=0.9), parent=sg), 0.005)
    G(box("genangan", (6, 3, 0.005), (0, 3.4, 0.17), mat("air_genang", "#3a4450", rough=0.05, spec=0.8), parent=sg, bevel=0))
    tampak_shot(sg, ["3e"])


def bangun_susu():
    """Tukang susu dengan gerobak di kejauhan, membelakangi kamera, berhenti saat melihat asap (3a)."""
    a, b, _ = RANGE["3a"]
    Q = T("TukangSusu", (11.0, 2.8, 0), P.arah_rz(Vector((1, 0, 0))), kulit="#e4b08c", baju="#e8e2d0", celana="#2a2a30", topi="captain",
          warna_topi="#2a2a34", seed=610)
    gb = OBJ["gerobak"]; gb.location = (12.4, 2.8, 0)
    P.rute(Q, a, [(8.5, 2.8, 0), (11.0, 2.8, 0)], kec=0.9)
    P.gerak(gb, [(a, (9.9, 2.8, 0)), (a + 66, (12.4, 2.8, 0))])
    lihat(Q, a + 80, yaw=-0.9, pitch=0.2, dur=12)
    tampak_shot(Q["root"], ["3a"]); tampak_shot(gb, ["3a", "2b"])


def bangun_3d():
    """Tangan (tanpa wajah) memecah kaca kecil tiang alarm lalu menarik tuas."""
    a, b, _ = RANGE["3d"]
    Al = OBJ["alarm"]
    Tg = P.tangan("tangan_alarm", tuple(ALARM + Vector((0.45, -0.25, 1.62))), rot=(0, 0, math.radians(160)), kulit="#e0b08e", lengan="#3a3a44")
    jari_pose = P.jari_pose
    jari_pose(Tg, a, (0.9, 0.95, 0.95, 0.95), dur=1, jempol=(0, 0, 0.3))         # kepalan
    kaca = Al["kaca"]
    target_kaca = ALARM + Vector((0.0, -0.17, 1.6))
    P.gerak(Tg["root"], [(a, tuple(ALARM + Vector((0.45, -0.3, 1.62)))), (a + 14, tuple(ALARM + Vector((0.2, -0.26, 1.6)))),
                          (a + 18, tuple(target_kaca + Vector((0.12, -0.02, 0)))), (a + 24, tuple(ALARM + Vector((0.25, -0.32, 1.52))))])
    tampak(kaca, 1, True); tampak(kaca, a + 18, False)
    pecah = []
    for k in range(7):
        sh = box(f"pecahan{k}", (0.05, 0.004, 0.04), tuple(target_kaca), mat("kaca_pecah", "#e8f0f2", rough=0.05), rot=(rr.uniform(0, 3), rr.uniform(0, 3), 0), bevel=0)
        P.gerak(sh, [(a + 18, tuple(target_kaca)), (a + 30, tuple(target_kaca + Vector((rr.uniform(-0.2, 0.2), rr.uniform(-0.3, -0.1), -1.45))))])
        tampak(sh, 1, False); tampak(sh, a + 18, True); pecah.append(sh)
    # tarik tuas
    tuas = Al["tuas"]
    jari_pose(Tg, a + 30, (0.6, 0.7, 0.8, 0.85), dur=6, jempol=(0, 0, 0.2))
    P.gerak(Tg["root"], [(a + 38, tuple(ALARM + Vector((0.11, -0.21, 1.38)))), (a + 50, tuple(ALARM + Vector((0.11, -0.233, 1.41))))])
    P.gerak(tuas, [(a + 40, (0, 0, 0)), (a + 50, (-0.9, 0, 0))], "rotation_euler")
    tampak_shot(Tg["root"], ["3d"])


def bangun_kamera():
    # 2b: lebar rendah menyusuri jalan ke timur, diam
    cam("2b", (-16, -2.2, 1.1), (6, 1.0, 2.4), 24, keys_loc=[(1.0, (-15.5, -2.15, 1.13))], goyang=0.001)            # dorong sangat pelan: tidak beku
    # 3a: rumah dokter dari seberang, dorong pelan
    cam("3a", (2.6, -3.8, 1.5), (DOKTER_X - 0.3, 6.2, 6.0), 24, keys_loc=[(1.0, (2.2, -2.8, 1.6))], goyang=0.0015)
    # 3c: dari ujung jalan timur, rendah, geser mengikuti mobil
    cam("3c", (9.5, -3.4, 0.7), (-14, -1.6, 1.4), 24, keys_tgt=[(0.7, (-3.0, -1.6, 1.5)), (1.0, (-1.2, -0.8, 1.8))], goyang=0.0015)
    # 3d: dekat tiang alarm, samping, diam
    cam("3d", tuple(ALARM + Vector((0.85, -1.35, 1.5))), tuple(ALARM + Vector((0.05, -0.1, 1.5))), 50, dof=(OBJ["alarm"]["root"], 3.2), goyang=0.001)
    # 3e: tinggi dari jendela rumah tetangga di seberang, mundur sangat pelan; bingkai jendela di depan lensa
    c, r, t = cam("3e", (TETANGGA_X + 0.3, -5.7, 6.4), (DOKTER_X - 0.5, 3.0, 1.2), 35, keys_loc=[(1.0, (TETANGGA_X + 0.3, -5.9, 6.42))], goyang=0.0008)
    bk = empty("bingkai_3e", (0, 0, -0.6), c)                       # bingkai jendela menempel di kamera (−Z = arah pandang)
    putih = mat("cat_bingkai_dalam", "#e4ddd0", rough=0.5)
    for sx in (-1, 1): G(box("bingkai_v", (0.035, 0.6, 0.03), (sx * 0.175, 0, 0), putih, parent=bk, bevel=0.004), 0.003)
    G(box("bingkai_bawah", (0.4, 0.03, 0.06), (0, -0.3, 0.02), putih, parent=bk, bevel=0.004), 0.003)
    trs = mat_textured("tirai_renda", "#e8e0d0", "#d8d0c0", "cloth", 20, rough=0.95)
    G(cyl("tirai_3e", 0.03, 0.62, (-0.19, 0.0, 0.03), trs, rot=(math.pi / 2, 0, 0), parent=bk), 0.002)
    tampak_shot(bk, ["3e"])


def bangun():
    kabut(); bangun_dunia(); bangun_api(); bangun_tetangga_jendela(); bangun_mobil(); bangun_susu(); bangun_3d(); bangun_kamera()
    per_shot(OBJ["kabut"], "default_value", {"3e": 0.006, "3d": 0.012}, 0.018)
    per_shot(OBJ["kabut_emisi"], "default_value", {"3e": 0.008, "3d": 0.015}, 0.03)
