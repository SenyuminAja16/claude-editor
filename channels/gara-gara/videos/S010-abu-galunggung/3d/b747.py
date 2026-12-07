"""Kit 747 dari luar (Short 010): badan lebar + punuk dek atas, sayap menyapu, EMPAT mesin yang bisa berpendar & padam.

Generik tanpa logo/tulisan (storyboard.md "Aturan khusus"). Hidung ke +X, sayap di ±Y, satuan meter (±70 m panjang → s skala).
Mesin diberi nomor 1–4 dari kiri ke kanan pesawat (1 = luar kiri, 4 = luar kanan), seperti di kokpit.

Kendali per mesin (dict dari pesawat747()["mesin"][i]):
  "kipas"  empty berputar (sumbu X lokal)       → putar_kipas(E, i, keys)
  "pijar"  socket emisi nyala jingga di corong   → kunci_nilai / pijar_ke()
  "elmo"   socket emisi pendar biru-ungu di bibir (St. Elmo) + kedip noise
  "lampu"  lampu titik jingga di corong (energi ikut pijar)
"""
import math, random
import bpy
from mathutils import Vector
from umum import *


def _m_emisi(nama, dasar, warna, kuat=0.0, rough=0.4):
    """Bahan unik (bukan dari cache mat()) supaya emisinya bisa dikunci per mesin."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin(dasar), 1); b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = (*lin(warna), 1); b.inputs["Emission Strength"].default_value = kuat
    return m, b.inputs["Emission Strength"]


def _mesin(nama, root, p, k, mb, mg):
    """Nacelle + muka mesin (bibir, kipas berbilah, spinner) + nyala di corong + pendar St. Elmo. p = pusat muka mesin."""
    x, y, z = p
    rn = 1.25
    G(cyl(nama + "_nacelle", rn, 4.6, (x - 2.3, y, z), mg, r2=rn * 0.82, rot=(0, math.pi / 2, 0), seg=32, bevel=0.05, parent=root), 0.03)
    cyl(nama + "_knalpot", rn * 0.55, 1.4, (x - 5.2, y, z), mat("knalpot", "#3a3c40", rough=0.35, metal=0.7), r2=rn * 0.35,
        rot=(0, math.pi / 2, 0), seg=24, bevel=0, parent=root)
    # pylon ke sayap
    G(box(nama + "_pylon", (3.4, 0.35, 1.3), (x - 2.0, y, z + rn * 0.95), mg, bevel=0.08, parent=root), 0.02)
    bpy.ops.mesh.primitive_torus_add(major_radius=rn, minor_radius=0.11, major_segments=48, minor_segments=10,
                                     location=(x + 0.02, y, z), rotation=(0, math.pi / 2, 0))
    lip = bpy.context.active_object; lip.name = nama + "_bibir"; lip.parent = root
    lip.data.materials.append(mat("bibir_mesin", "#d4d8dc", rough=0.22, metal=0.85)); bpy.ops.object.shade_smooth()
    # pendar St. Elmo: cincin tipis di depan bibir (emisi biru-ungu, kedip)
    bpy.ops.mesh.primitive_torus_add(major_radius=rn * 1.02, minor_radius=0.05, major_segments=48, minor_segments=8,
                                     location=(x + 0.12, y, z), rotation=(0, math.pi / 2, 0))
    el = bpy.context.active_object; el.name = nama + "_elmo"; el.parent = root
    m_el, s_el = _m_emisi(f"elmo_{k}", "#000000", "#9a7cff", 0.0); el.data.materials.append(m_el); el.visible_shadow = False
    # percik St. Elmo: lidah-lidah cahaya pendek di sekeliling bibir, ikut bahan elmo (ikut kedip)
    rr = random.Random(hash(nama) % 999)
    for j in range(14):
        sd = j * 2 * math.pi / 14 + rr.uniform(-0.15, 0.15)
        o = box(f"{nama}_percik{j}", (rr.uniform(0.5, 1.4), 0.03, 0.03), (x + 0.5, y + math.cos(sd) * rn * 1.08, z + math.sin(sd) * rn * 1.08), None, bevel=0, parent=root)
        o.rotation_euler = (sd, rr.uniform(-0.6, 0.6), rr.uniform(-0.4, 0.4)); o.data.materials.append(m_el); o.visible_shadow = False
    # dalam corong: piringan nyala (emisi jingga di belakang kipas)
    m_pj, s_pj = _m_emisi(f"pijar_{k}", "#101114", "#ff8a2a", 0.0, rough=0.6)
    cyl(nama + "_dalam", rn * 0.94, 0.02, (x - 0.35, y, z), m_pj, rot=(0, math.pi / 2, 0), seg=32, bevel=0, parent=root)
    lp = lampu(nama + "_lampu", "POINT", 0.0, "#ff9a40", (x - 0.1, y, z), ukuran=0.6, parent=root)
    # kipas berputar (empty di sumbu mesin, bilah anak)
    kp = empty(nama + "_kipas", (x - 0.15, y, z), root)
    kipas = mat("kipas_mesin747", "#7a8088", rough=0.28, metal=0.8)
    for j in range(22):
        a = j * 2 * math.pi / 22
        box(f"{nama}_bilah{j}", (0.025, 0.18, rn * 0.72), (0, math.cos(a) * rn * 0.52, math.sin(a) * rn * 0.52), kipas,
            rot=(a - math.pi / 2, 0.55, 0), bevel=0, parent=kp)
    cyl(nama + "_spinner", 0.32, 0.45, (0.25, 0, 0), mat("spinner", "#2a2d33", rough=0.3, metal=0.5), r2=0.02,
        rot=(0, math.pi / 2, 0), seg=20, bevel=0, parent=kp)
    # garis spiral putih di spinner (terlihat berputar)
    box(nama + "_spiral", (0.02, 0.05, 0.5), (0.34, 0, 0.1), mat("spiral_putih", "#f2f2f2", rough=0.4), rot=(0.4, 0, 0), bevel=0, parent=kp)
    return {"kipas": kp, "pijar": s_pj, "elmo": s_el, "lampu": lp.data, "muka": Vector((x, y, z)), "bibir": lip}


def pesawat747(nama, loc, rotz=0.0, s=1.0, badan="#f2f4f6", perut="#aab2bc", garis="#1f3354", aksen="#c0392b", ekor="#1f3354",
               parent=None, nav=True, jendela_nyala=0.0):
    """747 generik. jendela_nyala > 0 = jendela kabin berpendar kuning (malam)."""
    root = empty(nama, loc, parent); root.rotation_euler = (0, 0, rotz); root.scale = (s, s, s)
    mb = mat(f"badan747_{badan}", badan, rough=0.32); mp = mat(f"perut747_{perut}", perut, rough=0.4)
    mg = mat(f"nacelle747_{badan}", "#dfe3e7", rough=0.35, metal=0.2)
    mgr = mat(f"garis747_{garis}", garis, rough=0.4); mak = mat(f"aksen747_{aksen}", aksen, rough=0.4)
    me = mat(f"ekor747_{ekor}", ekor, rough=0.4)
    R = 3.2; Lb = 46
    G(cyl(nama + "_badan", R, Lb, (0, 0, 0), mb, rot=(0, math.pi / 2, 0), seg=48, bevel=0, parent=root), 0.04)
    G(sphere(nama + "_perut", R * 1.002, (0, 0, -0.05), mp, scale=(Lb / 2 / R * 0.98, 1, 0.55), seg=48, parent=root, cut=None), 0.0)
    G(sphere(nama + "_hidung", R, (Lb / 2, 0, 0), mb, scale=(1.75, 1, 0.98), seg=48, parent=root), 0.04)
    # punuk dek atas (ciri 747)
    G(sphere(nama + "_punuk", R * 0.78, (Lb / 2 - 7.5, 0, R * 0.62), mb, scale=(5.2, 1.0, 0.75), seg=40, parent=root), 0.04)
    G(cyl(nama + "_buntut", R, 10, (-Lb / 2 - 5, 0, 0.7), mb, r2=0.5, rot=(0, -math.pi / 2 - 0.09, 0), seg=48, bevel=0, parent=root), 0.04)
    # garis livery generik: biru tua tebal + merah tipis sepanjang jendela (tanpa tulisan)
    for sy in (-1, 1):
        box(f"{nama}_garis{sy}", (Lb + 4, 0.03, 0.42), (0, sy * (R - 0.04), -0.55), mgr, bevel=0, parent=root).rotation_euler = (sy * 0.18, 0, 0)
        box(f"{nama}_aksen{sy}", (Lb + 4, 0.03, 0.1), (0, sy * (R - 0.01), -0.18), mak, bevel=0, parent=root).rotation_euler = (sy * 0.06, 0, 0)
    # jendela kabin (dua sisi) + jendela dek atas
    jm = mat(f"jendela747_{jendela_nyala}", "#141c26", rough=0.1, emit="#ffd78a" if jendela_nyala else None, strength=jendela_nyala)
    zj = 0.55; yj = math.sqrt(R * R - zj * zj)
    for sy in (-1, 1):
        for k in range(36):
            x = -Lb / 2 + 2.5 + k * 1.18
            if k in (2, 15, 30): continue
            o = box(f"{nama}_jd{sy}{k}", (0.32, 0.03, 0.44), (x, sy * (yj + 0.01), zj), jm, bevel=0.1, parent=root)
            o.rotation_euler = (math.atan2(zj, yj) * -sy, 0, 0)
        for k in range(9):
            x = Lb / 2 - 11 + k * 1.15
            box(f"{nama}_ja{sy}{k}", (0.3, 0.03, 0.4), (x, sy * 2.35, R + 0.9), jm, bevel=0.1, parent=root).rotation_euler = (sy * -0.75, 0, 0)
    # kaca kokpit (dek atas depan)
    kaca = mat("kaca_kokpit747", "#0d141c", rough=0.06)
    for sy in (-1, 1):
        for j, (dx, w) in enumerate(((0, 0.7), (-0.8, 0.6))):
            box(f"{nama}_kk{sy}{j}", (w, 0.04, 0.42), (Lb / 2 - 2.6 + dx, sy * (0.55 + j * 0.55), R + 0.75), kaca, bevel=0.08,
                parent=root).rotation_euler = (sy * -0.55, 0.45, sy * (0.25 + j * 0.3))
    # sayap menyapu + empat mesin
    mesin = []
    for sy in (-1, 1):
        w = box(f"{nama}_sayap{sy}", (8.0, 30, 0.55), (-3.0, sy * 16.5, -1.6), mb, rot=(sy * -0.07, 0, sy * 0.62), bevel=0.15, parent=root)
        G(w, 0.04)
        G(box(f"{nama}_ujungsayap{sy}", (2.2, 0.3, 0.3), (-12.2, sy * 31.0, -0.6), mb, bevel=0.1, parent=root), 0.02)
        G(box(f"{nama}_ekordatar{sy}", (4.0, 8.5, 0.32), (-Lb / 2 - 7.5, sy * 4.4, 1.4), mb, rot=(0, 0, sy * 0.55), bevel=0.08, parent=root), 0.03)
        if nav:
            sphere(f"{nama}_nav{sy}", 0.2, (-12.4, sy * 31.3, -0.55), mat(f"nav747{sy}", "#000000", emit=("#ff2a2a" if sy < 0 else "#2aff5a"),
                                                                            strength=14), seg=10, parent=root)
    # posisi mesin: 1 luar kiri (+Y = kiri bila hidung +X), 2 dalam kiri, 3 dalam kanan, 4 luar kanan
    for k, (yy, xx) in enumerate(((22.0, -2.6), (11.5, 3.2), (-11.5, 3.2), (-22.0, -2.6)), start=1):
        mesin.append(_mesin(f"{nama}_m{k}", root, (xx + 2.0, yy, -3.4), f"{nama}{k}", mb, mg))
    detail_sayap(nama, {"root": root}, mb)
    G(box(nama + "_ekortegak", (7.0, 0.45, 9.0), (-Lb / 2 - 6.4, 0, 5.6), me, rot=(0, -0.55, 0), bevel=0.15, parent=root), 0.04)
    sphere(nama + "_bcn", 0.2, (0, 0, R + 0.1), mat("bcn747", "#000000", emit="#ff3020", strength=10), seg=10, parent=root)
    return {"root": root, "mesin": mesin, "R": R, "Lb": Lb}


# ---------------------------------------------------------------- animasi mesin
def _kunci(sock, keys, interp="BEZIER"):
    for f, v in keys:
        sock.default_value = v; sock.keyframe_insert("default_value", frame=f)


def pijar_ke(E, i, keys, kuat=22.0):
    """keys = [(frame, 0..1)] → nyala corong + lampu mesin i (0-based)."""
    m = E["mesin"][i]
    _kunci(m["pijar"], [(f, v * kuat) for f, v in keys])
    for f, v in keys:
        m["lampu"].energy = v * 900 * kuat / 6; m["lampu"].keyframe_insert("energy", frame=f)


def elmo_ke(E, i, keys, kuat=30.0, kedip=True):
    """Pendar St. Elmo di bibir mesin i; kedip = noise pada kurva supaya menari."""
    m = E["mesin"][i]
    _kunci(m["elmo"], [(f, v * kuat) for f, v in keys])
    if kedip:
        nt = m["elmo"].id_data
        for fc in nt.animation_data.action.fcurves:
            if fc.data_path.endswith("default_value"):
                if fc.modifiers: break
                md = fc.modifiers.new("NOISE"); md.scale = 2.5; md.strength = kuat * 0.6; md.phase = i * 7.3
                break


def putar_kipas(E, i, f0, f1, rpm0, rpm1, fps=30):
    """Kipas mesin i berputar dari rpm0 ke rpm1 (linier) antara f0..f1; dikunci tiap 2 frame (cukup halus + motion blur)."""
    kp = E["mesin"][i]["kipas"]
    sudut = kp.rotation_euler.x
    for f in range(f0, f1 + 1, 2):
        u = (f - f0) / max(1, f1 - f0)
        rpm = rpm0 + (rpm1 - rpm0) * u
        sudut += rpm / 60 * 2 * math.pi * 2 / fps
        kp.rotation_euler.x = sudut; kp.keyframe_insert("rotation_euler", index=0, frame=f)
    for fc in kp.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"


def abu_lewat(nama, pusat, ukuran, f0, f1, arah=(-1, 0, 0), kecepatan=60.0, n=260, seed=4, warna="#b89a78", r=(0.05, 0.14)):
    """Butir/serpih abu berkilat yang melintas cepat (bukan bintik debu putih: kecil, kelabu-cokelat, sedikit mengilap)."""
    rr = random.Random(seed)
    mk = mat("abu_butir_" + warna, warna, rough=0.25, metal=0.35, spec=0.8)
    root = empty(nama, pusat)
    ar = Vector(arah).normalized()
    for j in range(n):
        p0 = Vector((rr.uniform(-ukuran[0], ukuran[0]), rr.uniform(-ukuran[1], ukuran[1]), rr.uniform(-ukuran[2], ukuran[2])))
        o = sphere(f"{nama}_{j}", rr.uniform(*r), tuple(p0), mk, scale=(2.6, 1, 0.8), seg=6, parent=root)
        o.visible_shadow = False
        jarak = kecepatan * (f1 - f0) / 30.0
        mulai = p0 - ar * jarak * rr.uniform(0.2, 0.8)
        akhir = mulai + ar * jarak
        o.location = mulai; o.keyframe_insert("location", frame=f0)
        o.location = akhir; o.keyframe_insert("location", frame=f1)
        for fc in o.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
    return root


def lautan_awan(nama, z, ukuran=(6000, 6000), warna="#4a5a7a", terang=0.0, seed=2, kasar=60.0, jumlah=900, r=(30, 110)):
    """Lautan awan: bantalan bulat besar yang rapat di ketinggian z (dilihat dari atas, malam = biru keunguan)."""
    rr = random.Random(seed)
    m = mat(f"awan_{warna}_{terang}", warna, rough=1.0, emit=warna if terang else None, strength=terang)
    root = empty(nama, (0, 0, z))
    for j in range(jumlah):
        x = rr.uniform(-ukuran[0] / 2, ukuran[0] / 2); y = rr.uniform(-ukuran[1] / 2, ukuran[1] / 2)
        rad = rr.uniform(*r)
        o = sphere(f"{nama}_{j}", rad, (x, y, rr.uniform(-kasar, kasar * 0.3)), m, scale=(1.4, 1.2, 0.45), seg=14, parent=root)
        o.visible_shadow = False
    return root


def lampu_kota(nama, z, ukuran=(8000, 8000), n=1400, seed=5, warna=("#ffcf7a", "#ffe8b0", "#ffb050"), kelompok=40):
    """Titik lampu kota/kampung jauh di bawah (bergerombol)."""
    rr = random.Random(seed)
    ms = [mat(f"lampukota_{c}", "#000000", emit=c, strength=rr.uniform(6, 12)) for c in warna]
    root = empty(nama, (0, 0, z))
    pusat = [(rr.uniform(-ukuran[0] / 2, ukuran[0] / 2), rr.uniform(-ukuran[1] / 2, ukuran[1] / 2), rr.uniform(60, 400)) for _ in range(kelompok)]
    for j in range(n):
        cx, cy, sb = rr.choice(pusat)
        o = sphere(f"{nama}_{j}", rr.uniform(1.5, 4.0), (cx + rr.gauss(0, sb), cy + rr.gauss(0, sb), 0), ms[j % len(ms)], seg=6, parent=root)
        o.visible_shadow = False
    return root


def awan_volume(nama, pusat, ukuran, kepadatan=0.02, warna="#c8d4f0", skala=0.006, ambang=0.48, tajam=7.0, seed=0.0, emisi=None, emisi_kuat=0.0):
    """Lapisan awan volumetrik (Principled Volume + noise): gumpalan bertekstur, dasar lebih padat, puncak bergelombang.
    ukuran = (lebar X, lebar Y, tebal Z) meter. Pakai untuk lautan awan dan awan abu (warna cokelat)."""
    ob = box(nama, ukuran, pusat, None, bevel=0)
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    N.remove(N["Principled BSDF"]); out = N["Material Output"]
    v = N.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value = (*lin(warna), 1)
    setin(v, "Anisotropy", 0.35)
    if emisi:
        v.inputs["Emission Color"].default_value = (*lin(emisi), 1); v.inputs["Emission Strength"].default_value = emisi_kuat
    tc = N.new("ShaderNodeTexCoord")
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = skala / 1000.0   # skala = gumpalan per km
    nz.inputs["Detail"].default_value = 8.0; nz.inputs["Roughness"].default_value = 0.6
    try: nz.inputs["W"].default_value = seed; nz.noise_dimensions = "4D"
    except Exception: pass
    L.new(tc.outputs["Object"], nz.inputs["Vector"])
    # tinggi: 0 di puncak → 1 di dasar (dasar awan lebih padat; puncak tergerus noise)
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    tg = N.new("ShaderNodeMapRange"); tg.inputs["From Min"].default_value = ukuran[2] / 2; tg.inputs["From Max"].default_value = -ukuran[2] / 2
    tg.inputs["To Min"].default_value = 0.0; tg.inputs["To Max"].default_value = 1.0
    L.new(sp.outputs["Z"], tg.inputs["Value"])
    # density = clamp((noise + 0.35*tinggi - ambang) * tajam) * kepadatan
    a1 = N.new("ShaderNodeMath"); a1.operation = "MULTIPLY_ADD"; a1.inputs[1].default_value = 0.35
    L.new(tg.outputs["Result"], a1.inputs[0]); L.new(nz.outputs["Fac"], a1.inputs[2])
    a2 = N.new("ShaderNodeMath"); a2.operation = "SUBTRACT"; a2.inputs[1].default_value = ambang; L.new(a1.outputs[0], a2.inputs[0])
    a3 = N.new("ShaderNodeMath"); a3.operation = "MULTIPLY"; a3.inputs[1].default_value = tajam; a3.use_clamp = True; L.new(a2.outputs[0], a3.inputs[0])
    a4 = N.new("ShaderNodeMath"); a4.operation = "MULTIPLY"; a4.inputs[1].default_value = kepadatan; L.new(a3.outputs[0], a4.inputs[0])
    L.new(a4.outputs[0], v.inputs["Density"])
    L.new(v.outputs["Volume"], out.inputs["Volume"])
    ob.data.materials.append(m); ob.visible_shadow = False
    return ob


def detail_sayap(nama, E, mb):
    """Rumah rel flap (pod di bawah sayap) + garis bilah depan & flap: sayap tidak lagi papan polos."""
    root = E["root"]
    pod = mat("pod_flap", "#c9ced4", rough=0.4)
    garis = mat("garis_sayap", "#7d858e", rough=0.5)
    for sy in (-1, 1):
        for k, t in enumerate((0.2, 0.38, 0.56, 0.74)):
            yy = sy * (4 + t * 26); xx = -3.0 - (abs(yy) - 16.5) * 0.716 - 4.2
            G(sphere(f"{nama}_pod{sy}{k}", 0.45, (xx, yy, -2.1), pod, scale=(3.2, 0.7, 0.8), seg=16, parent=root), 0.015)
        for t in (0.15, 0.5, 0.85):                    # garis panel melintang
            yy = sy * (4 + t * 26); xx = -3.0 - (abs(yy) - 16.5) * 0.716
            box(f"{nama}_gp{sy}{t}", (8.2, 0.06, 0.02), (xx, yy, -1.6 + 0.3 - abs(yy) * 0.07 * 0 + 0.0), garis, bevel=0, parent=root).rotation_euler = (sy * -0.07, 0, 0)
        # garis flap (belakang) & slat (depan) sepanjang bentang
        for dx in (-3.0, 3.2):
            o = box(f"{nama}_gl{sy}{dx}", (0.06, 30, 0.02), (-3.0 + dx, sy * 16.5, -1.3), garis, bevel=0, parent=root)
            o.rotation_euler = (sy * -0.07, 0, sy * 0.62)


def kolom_volume(nama, pusat, tinggi, r_bawah, r_atas, warna="#5a4e48", kepadatan=0.01, skala=3.0, pijar=None, pijar_kuat=0.0,
                 naik_dtk=0.0, payung=1.6):
    """Kolom letusan volumetrik: silinder mengembang ke atas (r_bawah → r_atas, ujung atas melebar seperti payung `payung`×),
    tepi bergumpal (noise), bagian bawah berpijar (pijar = warna emisi) — dilihat dari jauh terasa seperti asap tebal sungguhan.
    naik_dtk > 0: noise bergeser ke atas (gumpalan terlihat naik) lewat kunci lokasi tekstur."""
    R = max(r_atas * payung, r_bawah) * 1.2
    ob = box(nama, (2 * R, 2 * R, tinggi), (pusat[0], pusat[1], pusat[2] + tinggi / 2), None, bevel=0)
    m = bpy.data.materials.new(nama); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links
    N.remove(N["Principled BSDF"]); out = N["Material Output"]
    v = N.new("ShaderNodeVolumePrincipled"); v.inputs["Color"].default_value = (*lin(warna), 1); setin(v, "Anisotropy", 0.2)
    tc = N.new("ShaderNodeTexCoord")
    mp = N.new("ShaderNodeMapping"); L.new(tc.outputs["Object"], mp.inputs["Vector"])
    if naik_dtk:
        mp.inputs["Location"].default_value = (0, 0, 0); mp.inputs["Location"].keyframe_insert("default_value", frame=1)
        mp.inputs["Location"].default_value = (0, 0, -naik_dtk * 120); mp.inputs["Location"].keyframe_insert("default_value", frame=1 + 30 * 120)
        for fc in m.node_tree.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = skala / 1000.0; nz.inputs["Detail"].default_value = 10.0
    nz.inputs["Roughness"].default_value = 0.62; L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(tc.outputs["Object"], sp.inputs[0])
    # u = 0 (dasar) … 1 (puncak)
    u = N.new("ShaderNodeMapRange"); u.inputs["From Min"].default_value = -tinggi / 2; u.inputs["From Max"].default_value = tinggi / 2
    L.new(sp.outputs["Z"], u.inputs["Value"])
    # jari-jari di ketinggian u: r_bawah + (r_atas - r_bawah)*u, lalu payung di 25 % teratas
    rr_ = N.new("ShaderNodeMapRange"); rr_.inputs["To Min"].default_value = r_bawah; rr_.inputs["To Max"].default_value = r_atas
    L.new(u.outputs["Result"], rr_.inputs["Value"])
    py = N.new("ShaderNodeMapRange"); py.inputs["From Min"].default_value = 0.72; py.inputs["From Max"].default_value = 0.95
    py.inputs["To Min"].default_value = 1.0; py.inputs["To Max"].default_value = payung; L.new(u.outputs["Result"], py.inputs["Value"])
    rad = N.new("ShaderNodeMath"); rad.operation = "MULTIPLY"; L.new(rr_.outputs["Result"], rad.inputs[0]); L.new(py.outputs["Result"], rad.inputs[1])
    # jarak horizontal dari sumbu (dengan goyangan noise supaya tepi bergumpal)
    xy = N.new("ShaderNodeCombineXYZ"); L.new(sp.outputs["X"], xy.inputs["X"]); L.new(sp.outputs["Y"], xy.inputs["Y"])
    ln = N.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; L.new(xy.outputs[0], ln.inputs[0])
    gy = N.new("ShaderNodeMath"); gy.operation = "MULTIPLY_ADD"; gy.inputs[1].default_value = 1.6
    L.new(nz.outputs["Fac"], gy.inputs[0]); L.new(rad.outputs[0], gy.inputs[2])         # radius efektif = rad + 1.6*noise*?
    gy2 = N.new("ShaderNodeMath"); gy2.operation = "MULTIPLY"; L.new(gy.outputs[0], gy2.inputs[0]); gy2.inputs[1].default_value = 0.62
    d = N.new("ShaderNodeMath"); d.operation = "SUBTRACT"; L.new(gy2.outputs[0], d.inputs[0]); L.new(ln.outputs["Value"], d.inputs[1])
    tepi = N.new("ShaderNodeMath"); tepi.operation = "DIVIDE"; L.new(d.outputs[0], tepi.inputs[0]); L.new(rad.outputs[0], tepi.inputs[1])
    cl = N.new("ShaderNodeMath"); cl.operation = "MULTIPLY"; cl.inputs[1].default_value = 4.0; cl.use_clamp = True; L.new(tepi.outputs[0], cl.inputs[0])
    # memudar di puncak
    atas = N.new("ShaderNodeMapRange"); atas.inputs["From Min"].default_value = 0.85; atas.inputs["From Max"].default_value = 1.0
    atas.inputs["To Min"].default_value = 1.0; atas.inputs["To Max"].default_value = 0.0; L.new(u.outputs["Result"], atas.inputs["Value"])
    dn = N.new("ShaderNodeMath"); dn.operation = "MULTIPLY"; L.new(cl.outputs[0], dn.inputs[0]); L.new(atas.outputs["Result"], dn.inputs[1])
    dk = N.new("ShaderNodeMath"); dk.operation = "MULTIPLY"; dk.inputs[1].default_value = kepadatan; L.new(dn.outputs[0], dk.inputs[0])
    L.new(dk.outputs[0], v.inputs["Density"])
    if pijar:
        v.inputs["Emission Color"].default_value = (*lin(pijar), 1)
        em = N.new("ShaderNodeMapRange"); em.inputs["From Min"].default_value = 0.0; em.inputs["From Max"].default_value = 0.3
        em.inputs["To Min"].default_value = pijar_kuat; em.inputs["To Max"].default_value = 0.0; L.new(u.outputs["Result"], em.inputs["Value"])
        e2 = N.new("ShaderNodeMath"); e2.operation = "MULTIPLY"; L.new(em.outputs["Result"], e2.inputs[0]); L.new(cl.outputs[0], e2.inputs[1])
        L.new(e2.outputs[0], v.inputs["Emission Strength"])
    L.new(v.outputs["Volume"], out.inputs["Volume"])
    ob.data.materials.append(m); ob.visible_shadow = False
    return ob


def kolom_gumpal(nama, pusat, tinggi, r_bawah, r_atas, f0, f1, warna=("#5a4e48", "#6e625a", "#4a403a", "#7a6e66"), n=170, seed=7,
                 naik=0.08, payung=1.7, pijar=None):
    """Kolom letusan dari gumpalan asap bergelombang yang rapat (gaya 3D kartun): jari-jari membesar ke atas, payung melebar di puncak.
    Tiap gumpal naik pelan & membesar selama f0..f1 (naik = bagian tinggi per detik). pijar = warna emisi lemah untuk gumpal dasar."""
    import pustaka as PK
    rr = random.Random(seed)
    ms = [mat(f"{nama}_m{i}", c, rough=1.0, spec=0.1) for i, c in enumerate(warna)]
    mp = mat(f"{nama}_pijar", "#3a2018", emit=pijar, strength=3.0, rough=1.0) if pijar else None
    root = empty(nama, pusat); obs = []
    for k in range(n):
        u = (k / n) ** 0.8
        z = u * tinggi
        r = r_bawah + (r_atas - r_bawah) * u
        if u > 0.75: r *= 1 + (payung - 1) * (u - 0.75) / 0.25
        a = rr.uniform(0, 2 * math.pi); d = r * rr.uniform(0.0, 0.75)
        rad = r * rr.uniform(0.45, 0.8)
        m = mp if (mp and u < 0.05) else ms[k % len(ms)]
        o = PK._lumpy(sphere(f"{nama}{k}", rad, (math.cos(a) * d, math.sin(a) * d, z), m, scale=(1, 1, 0.85), seg=20, parent=root),
                      kuat=rad * 0.35, skala=rad * 0.5, seed=k + 3)
        o.visible_shadow = True
        dz = naik * tinggi * (f1 - f0) / 30.0
        kunci(o, "location", [(f0, o.location.copy()), (f1, o.location + Vector((rr.uniform(-0.05, 0.05) * r, 0, dz * (0.6 + u))))], interp="LINEAR")
        s0 = rr.uniform(0.9, 1.0); kunci(o, "scale", [(f0, (s0, s0, s0 * 0.85)), (f1, (s0 * 1.12, s0 * 1.12, s0 * 0.95))], interp="LINEAR")
        obs.append(o)
    return root


def langit_malam_jawa(nama, awan_z=-1500, seed=3, kota_z=-2600, bulan_arah=(55, 140), bulan_pos=(-2600, 3000, 1500), menara=False, kilat_shot=None):
    """Malam di atas Jawa, 1982 — tampilan SAMA untuk semua shot langit (pemilik 2026-11-22: langit jangan neon, tempat harus terbaca).
    Langit biru tua kehitaman + bintang + bulan kecil, cahaya bulan perak redup, lautan awan kelabu-perak bercelah, lampu kota
    jingga di sela awan, menara awan cumulonimbus jauh di cakrawala (kilat lembut sesekali di dalamnya)."""
    rr = random.Random(seed)
    Langit("#1a2236", "#0c1226", "#03050c", 1.0, tengah_pos=0.28)
    el, az = bulan_arah
    matahari(nama + "_bulan", 3.2, "#d4d8e8", (math.radians(el), 0, math.radians(az)), sudut=0.02)
    sphere(nama + "_bulan_cakram", 40, bulan_pos, mat(nama + "_bulan_m", "#000000", emit="#f2f0e8", strength=5), seg=24)
    # bintang: kubah setengah bola, ukuran & terang beragam
    mb = [mat(f"{nama}_bintang{i}", "#000000", emit=c, strength=s) for i, (c, s) in enumerate((("#ffffff", 3.0), ("#dfe8ff", 2.0), ("#fff2d8", 1.6)))]
    for k in range(700):
        th = rr.uniform(0, 2 * math.pi); ph = math.acos(rr.uniform(0.06, 1.0))
        R = 4800
        p = (R * math.sin(ph) * math.cos(th), R * math.sin(ph) * math.sin(th), R * math.cos(ph))
        o = sphere(f"{nama}_bt{k}", rr.uniform(2.0, 5.5), p, mb[k % 3], seg=6); o.visible_shadow = False
    # pantulan bulan dari awan (redup, netral) + lautan awan kelabu-perak bercelah
    L_ = lampu(nama + "_pantul", "AREA", 9000, "#8a92a8", (0, 0, awan_z + 1200), ukuran=200); arahkan(L_, (0, 0, awan_z + 2000))
    awan = awan_volume(nama + "_awan", (0, 0, awan_z), (14000, 14000, 500), kepadatan=0.045, warna="#a4a8b4", skala=1.6, ambang=0.6, tajam=6.0,
                       emisi="#20242e", emisi_kuat=0.05, seed=float(seed))
    kota = lampu_kota(nama + "_kota", kota_z, ukuran=(10000, 10000), n=3600, kelompok=90, seed=seed + 2)
    out = {"awan": awan, "kota": kota, "menara": []}
    if menara:   # menara awan jauh di cakrawala (siluet diterangi bulan) — memberi kedalaman & skala
        for k in range(6):
            ang = rr.uniform(0, 2 * math.pi); jarak = rr.uniform(3200, 4400)
            x, y = jarak * math.cos(ang), jarak * math.sin(ang)
            h = rr.uniform(900, 1700)
            t = awan_volume(f"{nama}_menara{k}", (x, y, awan_z + 250 + h / 2), (rr.uniform(500, 900), rr.uniform(500, 900), h), kepadatan=0.05,
                            warna="#9a9eaa", skala=4.0, ambang=0.45, tajam=4.0, seed=float(seed * 10 + k))
            out["menara"].append(t)
            if kilat_shot:   # kilat lembut di dalam menara (cuaca tropis Jawa) — kecil di layar, lambat (aman PSE)
                a, b = kilat_shot
                Lk = lampu(f"{nama}_kilat{k}", "POINT", 0.0, "#c8d4ff", (x, y, awan_z + 250 + h * 0.4), ukuran=60)
                keys = [(a, 0.0)]
                f = a + rr.randint(10, 60)
                while f < b - 6:
                    keys += [(f, 0.0), (f + 1, 4e7), (f + 3, 1e7), (f + 6, 0.0)]
                    f += rr.randint(45, 90)
                kunci(Lk.data, "energy", keys)
    return out
