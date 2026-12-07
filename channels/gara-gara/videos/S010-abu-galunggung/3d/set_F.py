"""Set F — gunung api Jawa (3c, 6b, 7a). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

3c  "Gunung Galunggung sedang meletus" (malam 1982): kolom abu menjulang dari kawah berpijar merah, kilat di dalam kolom,
    kampung kecil berlampu di kaki gunung, sawah & padi di depan lensa; jauh di atas kolom, titik lampu pesawat kecil melintas.
6b  "Letusan harus dilaporkan" (1987): pengamat di pos kayu menunjuk gunung berasap di jendela sambil bicara ke radio.
7a  "setiap kali gunung di Indonesia meletus" (siang 2026): letusan siang, abu kelabu ke langit biru jenuh, sawah hijau.
Satuan meter: gunung tinggi ±900 m (relatif lembah), jari-jari dasar ±2600 m; kawah di (0, 0, 900). Lembah z 0.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK
import pesawat as PS

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.9, vinyet=0.42, hangat=0.0, hidup=0.3)
KAWAH = (0.0, 0.0, 900.0)


def gunung_api(nama):
    """Kerucut gunung berpunggung (noise), lereng hijau-cokelat, kawah cekung, alur lahar gelap."""
    import bmesh
    from mathutils import noise
    me = bpy.data.meshes.new(nama); bm = bmesh.new()
    R0, H, nr, na = 2600.0, 900.0, 60, 120
    vs = []
    for i in range(nr + 1):
        r = R0 * i / nr; row = []
        for j in range(na):
            a = 2 * math.pi * j / na
            x, y = r * math.cos(a), r * math.sin(a)
            u = r / R0
            h = H * (1 - u) ** 1.6
            if u < 0.06: h = H - 60 * (1 - u / 0.06)              # kawah cekung
            h += noise.noise(Vector((x / 500, y / 500, 3.3))) * 70 * u * (1 - u) * 4
            h += abs(math.sin(a * 9)) * 25 * u * (1 - u) * 3     # punggung & alur
            row.append(bm.verts.new((x, y, max(h, 0))))
        vs.append(row)
    for i in range(nr):
        for j in range(na):
            bm.faces.new((vs[i][j], vs[i][(j + 1) % na], vs[i + 1][(j + 1) % na], vs[i + 1][j]))
    for f in bm.faces: f.smooth = True
    bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    m = bpy.data.materials.new(nama + "_m"); m.use_nodes = True
    N = m.node_tree.nodes; Lk = m.node_tree.links; b = N["Principled BSDF"]
    geo = N.new("ShaderNodeNewGeometry"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(geo.outputs["Position"], sp.inputs[0])
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.01; Lk.new(geo.outputs["Position"], nz.inputs["Vector"])
    mr = N.new("ShaderNodeMath"); mr.operation = "MULTIPLY_ADD"; mr.inputs[1].default_value = 1 / 900.0
    Lk.new(sp.outputs["Z"], mr.inputs[0])
    nm = N.new("ShaderNodeMath"); nm.operation = "MULTIPLY"; nm.inputs[1].default_value = 0.3; Lk.new(nz.outputs["Fac"], nm.inputs[0]); Lk.new(nm.outputs[0], mr.inputs[2])
    cr = N.new("ShaderNodeValToRGB"); el = cr.color_ramp.elements
    el[0].position = 0.25; el[0].color = (*lin("#3e6a32"), 1); el[1].position = 0.85; el[1].color = (*lin("#5a4a3e"), 1)
    e2 = el.new(0.55); e2.color = (*lin("#4a5a30"), 1)
    Lk.new(mr.outputs[0], cr.inputs[0]); Lk.new(cr.outputs[0], b.inputs["Base Color"]); b.inputs["Roughness"].default_value = 0.9
    ob.data.materials.append(m)
    return ob


def petir(nama, a, b, f, lama=4, kuat=60.0):
    """Kilat bercabang (rod emisi zigzag) yang menyala sesaat di frame f + lampu kilat."""
    rr = random.Random(hash(nama) % 997)
    m = mat("petir_m", "#000000", emit="#dfe6ff", strength=kuat)
    root = empty(nama, (0, 0, 0))
    p = Vector(a); B = Vector(b); n = 9
    for k in range(n):
        q = p.lerp(B, (k + 1) / n) + Vector((rr.uniform(-60, 60), rr.uniform(-30, 30), rr.uniform(-20, 20)))
        rod(f"{nama}_{k}", tuple(p), tuple(q), 3.0, m, parent=root)
        if rr.random() < 0.4:
            c = q + Vector((rr.uniform(-140, 140), rr.uniform(-40, 40), rr.uniform(-120, -40)))
            rod(f"{nama}_c{k}", tuple(q), tuple(c), 1.6, m, parent=root)
        p = q
    tampak(root, 1, False); tampak(root, f, True); tampak(root, f + lama, False)
    L = lampu(nama + "_L", "POINT", 0.0, "#cfd8ff", tuple(Vector(a).lerp(B, 0.5)), ukuran=80)
    kunci(L.data, "energy", [(f - 1, 0.0), (f, 8e8), (f + 2, 3e8), (f + lama, 0.0)])
    return root


def kampung_dekat(nama, cam_xy, tgt_xy, shots, malam=False, seed=1):
    """Lapisan tengah di depan kamera (pemilik 2026-11-22: latar harus kaya objek, tempat terbaca): jalan desa melintang,
    tiang listrik berkabel, deret rumah genteng/seng, kelapa & pisang, pagar bambu. Jendela menyala hanya bila malam."""
    rr = random.Random(seed)
    c = Vector((*cam_xy, 0)); d = (Vector((*tgt_xy, 0)) - c).normalized(); n = Vector((-d.y, d.x, 0))
    rz = math.atan2(d.y, d.x) + math.pi / 2              # rumah menghadap kamera
    dind = [mat(f"dk_dinding{i}", h, rough=0.85) for i, h in enumerate(("#e8dcc0", "#d8e0d0", "#e8d0b0", "#c8d4e0", "#f0e8d8"))]
    atap = [mat("dk_genteng", "#9a4a2a", rough=0.7), mat("dk_seng", "#8a8e90", metal=0.4, rough=0.5), mat("dk_genteng2", "#7a3a24", rough=0.7)]
    jl = mat("dk_jalan", "#5a5046", rough=0.95); tiang_m = mat("dk_tiang", "#9a9a94", rough=0.6)
    terang = mat("dk_jendela", "#000000", emit="#ffc070", strength=8.0)
    obj = []
    # jalan desa melintang di jarak 55 m
    p = c + d * 55
    j = box(nama + "_jalan", (500, 6, 0.1), (p.x, p.y, 0.06), jl, rot=(0, 0, rz), bevel=0); obj.append(j)
    # tiang listrik di tepi jalan + kabel
    prev = None
    for k in range(-5, 6):
        q = c + d * 51 + n * (k * 40 + rr.uniform(-3, 3))
        r, ujung = tiang_listrik(f"{nama}_tiang{k}", (q.x, q.y, 0), tiang_m, tinggi=9.0); r.rotation_euler.z = rz; obj.append(r)
        if prev:
            for i in range(3): obj.append(kabel(f"{nama}_kbl{k}{i}", prev[i], ujung[i], kendur=1.2, r=0.02))
        prev = ujung
        if malam and k % 2 == 0:   # lampu jalan
            lj = sphere(f"{nama}_lj{k}", 0.25, (q.x, q.y, 7.6), mat("dk_lampu_jalan", "#000000", emit="#ffd08a", strength=30), seg=10)
            obj.append(lj)
            L_ = lampu(f"{nama}_ljL{k}", "POINT", 2500, "#ffc87a", (q.x, q.y, 7.4), ukuran=0.3); obj.append(L_)
    # deret rumah di balik jalan (2 lapis), sela-sela kelapa & pisang
    for lap, (j0, j1) in enumerate(((70, 95), (110, 170))):
        for k in range(30 if lap == 0 else 50):
            lat = rr.uniform(-170, 170)
            if abs(lat) < 14 and lap == 0: continue      # celah pandang ke gunung di tengah
            q = c + d * rr.uniform(j0, j1) + n * lat
            w, dd, h = rr.uniform(6, 10), rr.uniform(5, 8), rr.uniform(2.8, 3.6)
            r = rumah(f"{nama}_rm{lap}{k}", (q.x, q.y, 0), w, dd, h, dind[rr.randint(0, 4)], atap[rr.randint(0, 2)], rotz=rz + rr.uniform(-0.15, 0.15),
                      genteng=rr.random() < 0.6); obj.append(r)
            if malam:
                for sx in (-0.25, 0.25):
                    jj = q - d * (dd / 2 + 0.05) + n * (sx * w)
                    obj.append(box(f"{nama}_jn{lap}{k}{sx}", (0.9, 0.05, 0.8), (jj.x, jj.y, 1.5), terang, rot=(0, 0, rz), bevel=0))
            if rr.random() < 0.7:
                t = q + n * rr.uniform(-8, 8) + d * rr.uniform(-6, 4)
                if rr.random() < 0.6: obj.append(kelapa(f"{nama}_klp{lap}{k}", (t.x, t.y, 0), tinggi=rr.uniform(10, 16), angin=False))
                else: obj.append(pisang(f"{nama}_psg{lap}{k}", (t.x, t.y, 0), s=rr.uniform(1.6, 2.4), angin=False))
    # pagar bambu di tepi jalan sisi kamera
    bb = mat("bambu", "#b8a060", rough=0.7)
    for k in range(-30, 31):
        q = c + d * 48 + n * (k * 2.0)
        obj.append(rod(f"{nama}_pg{k}", (q.x, q.y, 0), (q.x, q.y, 1.1), 0.04, bb))
    # rumpun pohon di lembah antara kampung & gunung (kedalaman berlapis: pohon makin kecil menjauh)
    hijau = [mat(f"dk_rimbun{i}", h, rough=0.9) for i, h in enumerate(("#2e5a26", "#3a6a2c", "#24481e", "#4a7a34"))]
    for k in range(260):
        jr = 180 + (rr.random() ** 1.5) * 2200
        q = c + d * jr + n * rr.uniform(-0.45, 0.45) * jr
        if (q - Vector((300, 3400, 0))).length < 40: continue
        rad = rr.uniform(5, 11) * (1 + jr / 2000)
        o = sphere(f"{nama}_rb{k}", rad, (q.x, q.y, rad * 0.7), hijau[k % 4], scale=(1.2, 1.2, 0.85), seg=10)
        PK._lumpy(o, kuat=rad * 0.25, skala=rad * 0.5, seed=k); obj.append(o)
    for o in obj: tampak_shot(o, shots)
    return obj


def bangun():
    rr = random.Random(31)
    scn.eevee.volumetric_end = 9000; scn.eevee.volumetric_tile_size = "4"; scn.eevee.volumetric_samples = 96
    LG = Langit("#1a1430", "#0e0c26", "#04040e", 1.0)
    LG.atur({"3c": ("#3a2622", "#151628", "#05060e", 1.0), "6b": ("#d8d4c8", "#b8c4cc", "#8a9cb0", 1.2),
             "7a": ("#e4ecf2", "#9cc0e4", "#5a8cc8", 1.2)})     # langit wajar, bukan neon (pemilik 2026-11-22)
    mt = matahari("matahari", 4.0, "#fff2dc", (math.radians(55), 0, math.radians(30)))
    per_shot(mt.data, "energy", {"3c": 3.5, "6b": 3.5, "7a": 4.5})
    per_shot(mt.data, "color", {"3c": lin("#7a90ff")}, bawaan=lin("#fff2dc"))
    gunung_api("galunggung")
    # lembah sawah: petak hijau + pematang + air memantul langit
    box("lembah", (16000, 16000, 0.2), (0, 0, -0.1), mat("tanah_lembah", "#4a6a2e", rough=0.95), bevel=0)
    sawah_m = [mat(f"sawah{i}", c, rough=0.8) for i, c in enumerate(("#5c9a3a", "#76b048", "#4a8a2e", "#8ab858"))]
    air = mat("air_sawah", "#6a8ab0", rough=0.05, metal=0.2)
    for i in range(-14, 15):
        for j in range(14, 40):
            x, y = i * 90 + rr.uniform(-10, 10), j * 70
            if math.hypot(x, y) < 2400: continue
            box(f"petak{i}_{j}", (84, 64, 0.3), (x, y, 0.15), air if rr.random() < 0.18 else sawah_m[(i + j) % 4], bevel=0)
    # kampung kecil di kaki gunung: rumah berlampu + pohon kelapa
    dinding = mat("dinding_kampung", "#e8dcc0", rough=0.8); atap = mat("genteng", "#9a4a2a", rough=0.7)
    lampu_rumah = mat("jendela_kampung", "#000000", emit="#ffc070", strength=6.0)
    for k in range(70):
        a = rr.uniform(math.radians(60), math.radians(120)); r = rr.uniform(2550, 3200)
        x, y = r * math.cos(a), r * math.sin(a)
        rz = rr.uniform(0, 3)
        G(box(f"rumah{k}", (12, 9, 6), (x, y, 3), dinding, rot=(0, 0, rz), bevel=0.3), 0.3)
        G(box(f"atap{k}", (13, 10, 0.8), (x, y, 7.2), atap, rot=(0.3, 0, rz), bevel=0.2), 0.3)
        box(f"jdl{k}", (2.2, 0.3, 1.6), (x + math.cos(rz) * 3, y + math.sin(rz) * -4.6, 3.2), lampu_rumah, rot=(0, 0, rz), bevel=0)
        if k % 2 == 0:
            kelapa(f"klp{k}", (x + rr.uniform(-15, 15), y + rr.uniform(8, 20), 0), tinggi=rr.uniform(14, 20), angin=False)
    # ---------------- letusan: pijar kawah + kolom abu + volume abu
    for n in SET_SHOTS:
        a_, b_, _ = RANGE[n]
        malam = n == "3c"
        PK.api_sisa("kawah_" + n, KAWAH, a_, b_, n=16 if malam else 6, skala=40.0, lebar=(2.0, 2.0), lampu_kuat=6e3 if malam else 1e3, seed=len(n))
    import b747 as BJ
    for n in SET_SHOTS:
        a_, b_, _ = RANGE[n]
        malam = n == "3c"
        kg = BJ.kolom_gumpal("kolom_" + n, (KAWAH[0], KAWAH[1], KAWAH[2] - 30), 2600, 170, 620, a_, b_, n=190, seed=ord(n[0]) + 2,
                             warna=("#4e4440", "#5e524c", "#3e3632", "#6a5e56") if malam else ("#8e8a84", "#a8a29a", "#7a7670", "#bcb6ae"),
                             pijar="#ff6a1a" if malam else None)
        tampak_shot(kg, [n])
    if "3c" in SET_SHOTS:
        L_ = lampu("pijar_kawah_atas", "POINT", 1.5e8, "#ff7a2a", (KAWAH[0], KAWAH[1] + 300, KAWAH[2] + 150), ukuran=200)
        tampak_shot(L_, ["3c"])
        L2 = lampu("isi_bulan", "AREA", 1e8, "#8a94b8", (0, 2600, 2600), ukuran=1500); arahkan(L2, (0, 0, 1800)); tampak_shot(L2, ["3c"])
        L3 = lampu("isi_kampung", "AREA", 4e6, "#ffb060", (0, 3300, 60), ukuran=300); arahkan(L3, (0, 3700, 0)); tampak_shot(L3, ["3c"])
    # ---------------- 3c: kilat + pesawat kecil jauh di atas
    if "3c" in SET_SHOTS:
        a, b, _ = RANGE["3c"]
        petir("kilat1", (80, 0, 1500), (-200, 40, 2300), a + 18)
        petir("kilat2", (-60, 0, 1300), (260, -20, 2100), K("3c", "meletus"))
        pl = empty("pesawat_titik", (-2600, 400, 3600))
        sphere("ps_merah", 6, (0, 0, 0), mat("ps_merah", "#000000", emit="#ff2a2a", strength=40), parent=pl)
        sphere("ps_hijau", 6, (0, 60, 0), mat("ps_hijau", "#000000", emit="#2aff5a", strength=40), parent=pl)
        kunci(pl, "location", [(a, (-2600, 400, 3600)), (b, (-600, 400, 3600))], interp="LINEAR")
        # padi di depan lensa
        padi = mat("padi", "#7ab048", rough=0.8)
        for k in range(160):
            x, y = rr.uniform(-6, 6), 3600 + rr.uniform(-4, 3)
            h = rr.uniform(0.6, 1.1)
            rod(f"padi{k}", (x, y, 0), (x + rr.uniform(-0.15, 0.15), y + rr.uniform(-0.1, 0.1), h), 0.012, padi)
        for k in range(8):
            rod(f"bambu{k}", (-3 + k * 0.9, 3602, 0), (-3 + k * 0.9, 3602, 1.2), 0.03, mat("bambu", "#b8a060", rough=0.7))
        rod("bambu_h", (-3.2, 3602, 0.9), (3.6, 3602, 0.9), 0.025, mat("bambu", "#b8a060", rough=0.7))
    # ---------------- 6b: pos pengamat (gubuk kayu menghadap gunung)
    if "6b" in SET_SHOTS:
        a, b, _ = RANGE["6b"]
        pos = empty("pos", (300, 3400, 0))
        kayu = mat_foto("papan_pos", "Planks037A", 1.4, tint="#8a6a48", tint_kuat=0.3, kotor=0.3)
        G(box("pos_lantai", (4, 4, 0.1), (0, 0, 0.05), kayu, parent=pos, bevel=0), 0.004)
        for sx in (-1, 1):
            G(box(f"pos_dinding{sx}", (0.1, 4, 2.6), (sx * 2, 0, 1.3), kayu, parent=pos, bevel=0), 0.004)
        G(box("pos_belakang", (4, 0.1, 2.6), (0, 2, 1.3), kayu, parent=pos, bevel=0), 0.004)
        for z, h in ((0.5, 1.0), (2.45, 0.3)):                       # dinding depan berjendela lebar
            G(box(f"pos_depan{z}", (4, 0.1, h), (0, -2, z), kayu, parent=pos, bevel=0), 0.004)
        for x in (-1.95, 1.95, 0):
            G(box(f"pos_kusen{x}", (0.1, 0.12, 1.4), (x, -2, 1.6), mat("kusen_pos", "#5a3e28", rough=0.6), parent=pos, bevel=0.01), 0.003)
        G(box("pos_atap", (4.6, 4.6, 0.12), (0, 0, 2.7), mat("seng_pos", "#8a8e90", metal=0.4, rough=0.5), parent=pos, bevel=0), 0.004)
        G(box("pos_meja", (1.6, 0.7, 0.06), (0.4, -1.4, 0.85), kayu, parent=pos, bevel=0.01), 0.003)
        G(box("radio", (0.42, 0.28, 0.22), (0.7, -1.45, 0.99), mat("radio_m", "#3a4a3a", rough=0.5), parent=pos, bevel=0.02), 0.002)
        sphere("radio_lampu", 0.012, (0.6, -1.6, 1.05), mat("radio_led", "#000000", emit="#ff3a2a", strength=8), parent=pos)
        rod("radio_antena", (0.85, -1.45, 1.1), (0.95, -1.45, 1.6), 0.006, mat("antena", "#c0c4c8", metal=0.8), parent=pos)
        G(box("buku_catat", (0.3, 0.22, 0.03), (0.15, -1.35, 0.9), mat("buku", "#c8b890", rough=0.8), parent=pos, bevel=0.005), 0.002)
        for k in range(2):
            cyl(f"teropong{k}", 0.04, 0.16, (-0.1 + k * 0.1, -1.5, 0.94), mat("teropong", "#1a1a1c", rough=0.4), rot=(math.pi / 2, 0, 0), parent=pos)
        pg = T("Pengamat", (299.75, 3399.05, 0), -0.3, kulit="#a8754f", baju="#5a6a3a", celana="#3a3a30",
               gaya_rambut="short", kumis="#2a2018", topi=None)
        tampak_shot(pg["root"], ["6b"])
        gagang = box("gagang_radio", (0.05, 0.04, 0.17), (0, 0, 0), mat("radio_m", "#3a4a3a", rough=0.5), bevel=0.01)
        scn.frame_set(a); bpy.context.view_layer.update()
        seketika(pg, a, shR=(-1.9, -0.4, 0.3), elR=2.0, shL=(-1.3, 0.2, 0), elL=0.2)
        scn.frame_set(a); bpy.context.view_layer.update()
        pegang(pg, "R", gagang, dz=0.0)
        pose(pg, a + 8, shL=(-1.55, 0.3, 0), elL=0.05, dur=8)                 # menunjuk ke gunung
        ekspresi(pg, a + 6, "fokus")
        tampak_shot(gagang, ["6b"])
    # ---------------- lapisan tengah: kampung di depan kamera (3c malam, 7a siang)
    if "3c" in SET_SHOTS: kampung_dekat("kd3c", (0, 3608), (0, 0), ["3c"], malam=True, seed=3)
    if "7a" in SET_SHOTS: kampung_dekat("kd7a", (-1200, 3800), (0, 0), ["7a"], malam=False, seed=7)
    # ---------------- 7a: pisang di depan lensa (lapisan depan)
    if "7a" in SET_SHOTS:
        pisang("pisang_depan", (-1205, 3794, 0), s=2.2, angin=True)

    # ---------------- kamera
    cam("3c", (0, 3608, 1.0), (0, 0, 1300), 35, keys_loc=[(1.0, (0, 3608, 2.4))], keys_tgt=[(1.0, (0, 0, 1700))], dof=None, goyang=0.0015)
    cam("6b", (300.6, 3400.4, 1.05), (100, 0, 1100), 24, keys_loc=[(1.0, (300.55, 3400.0, 1.05))], dof=None, goyang=0.0015)
    if "6b" in SET_SHOTS:
        L_ = lampu("pos_isi", "AREA", 400, "#ffe0b0", (300.5, 3401.5, 2.5), ukuran=1.0); arahkan(L_, (300, 3399, 1))
    cam("7a", (-1200, 3800, 6), (0, 0, 1300), 30, keys_loc=[(1.0, (-1200, 3800, 12))], keys_tgt=[(1.0, (0, 0, 1700))], dof=None, goyang=0.0012)
