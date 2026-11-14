"""Gaya visual alternatif untuk adegan Blender yang sudah dibangun (dipanggil umum.selesai bila ada --gaya NAMA).

Tidak membangun ulang adegan: mengubah bahan (node Principled), garis tepi, kamera (DOF), modifier, dan compositor.
  asli      tanpa perubahan (3D kartun halus, acuan sekarang)
  cel       cel-shading / anime: cahaya bertingkat (kuantisasi log), kilau tajam, garis tepi lebih tebal
  datar     kartun vektor 2D: hampir tanpa bayangan, garis tebal, tanpa DOF
  komik     cel kasar + titik raster (halftone) di bayangan, garis tebal, warna kuat
  clay      plastisin / claymation: kasar-lembut, gumpalan jari, tanpa garis
  miniatur  diorama mainan plastik: mengilap, jenuh, DOF sangat sempit (efek tilt-shift)
  kertas    papercraft: cel 2 tingkat, warna pastel, serat kertas
  lowpoly   low-poly: geometri disederhanakan, sisi rata, tanpa garis
  lukisan   lukisan cat (filter Kuwahara) + tekstur kanvas
  film      arsip film lama: sepia, vinyet, butiran
terapkan(nama, lebar_pandang, out) → dict(garis=faktor tebal garis tepi (0 = tanpa), pasca=fungsi sesudah bloom).
lebar_pandang = lebar bidang pandang khas set dalam satuan adegan (meja 0,6; laut 1200) — untuk skala tekstur dunia.
"""
import os, math, colorsys
import bpy

GAYA = ("asli", "cel", "datar", "komik", "clay", "miniatur", "kertas", "lowpoly", "lukisan", "film")
LEWATI = {"garis_tepi"}


# ---------------------------------------------------------------- pembantu node
def _n(nt, tipe, **sifat):
    try:
        nd = nt.nodes.new(tipe)
    except RuntimeError:
        if tipe == "ShaderNodeBsdfGlossy":
            nd = nt.nodes.new("ShaderNodeBsdfAnisotropic")
        else:
            raise
    for k, v in sifat.items():
        setattr(nd, k, v)
    return nd


def _math(nt, op, a, b=None, clamp=False):
    m = _n(nt, "ShaderNodeMath", operation=op, use_clamp=clamp)
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: nt.links.new(v, m.inputs[i])
    return m.outputs[0]


def _mix(nt, a, b, fac=1.0, blend="MIX"):
    m = _n(nt, "ShaderNodeMix", data_type="RGBA", blend_type=blend)
    m.inputs[0].default_value = fac if isinstance(fac, (int, float)) else 0
    if not isinstance(fac, (int, float)): nt.links.new(fac, m.inputs[0])
    for idx, v in ((6, a), (7, b)):
        if isinstance(v, tuple): m.inputs[idx].default_value = (*v[:3], 1) if len(v) >= 3 else v
        else: nt.links.new(v, m.inputs[idx])
    return m.outputs[2]


def _lin(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c)


def _principled(m):
    if not m or not m.use_nodes or m.name in LEWATI: return None, None
    nt = m.node_tree
    out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL" and n.is_active_output), None) or \
        next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None)
    if not out or not out.inputs["Surface"].is_linked: return None, None
    src = out.inputs["Surface"].links[0].from_node
    if src.type != "BSDF_PRINCIPLED": return None, None          # shader khusus (cincin, air, dst.) dibiarkan
    return src, out


def _fcurves(idb):
    ad = idb.animation_data
    if not ad or not ad.action: return []
    try: return list(ad.action.fcurves)
    except Exception: return []


def _sumber(nt, bs, nama_input):
    """Soket keluaran yang memberi nilai input `nama_input` (link, atau node RGB/Value baru — animasinya ikut dipindah)."""
    inp = bs.inputs[nama_input]
    if inp.is_linked: return inp.links[0].from_socket
    warna = inp.type == "RGBA"
    nd = _n(nt, "ShaderNodeRGB" if warna else "ShaderNodeValue"); nd.name = nd.label = "gaya_" + nama_input
    nd.outputs[0].default_value = tuple(inp.default_value) if warna else inp.default_value
    idx = list(bs.inputs).index(inp)
    jalur = f'nodes["{bs.name}"].inputs[{idx}].default_value'
    sumber = [fc for fc in _fcurves(nt) if fc.data_path == jalur]
    if sumber:
        frames = sorted({int(k.co[0]) for fc in sumber for k in fc.keyframe_points})
        for f in frames:
            if warna:
                v = list(nd.outputs[0].default_value)
                for fc in sumber: v[fc.array_index] = fc.evaluate(f)
                nd.outputs[0].default_value = v
            else:
                nd.outputs[0].default_value = sumber[0].evaluate(f)
            nd.outputs[0].keyframe_insert("default_value", frame=f)
        interp = {(fc.array_index, int(k.co[0])): k.interpolation for fc in sumber for k in fc.keyframe_points}
        for fc in _fcurves(nt):
            if fc.data_path == f'nodes["{nd.name}"].outputs[0].default_value':
                for k in fc.keyframe_points:
                    k.interpolation = interp.get((fc.array_index if warna else 0, int(k.co[0])), "CONSTANT")
    return nd.outputs[0]


def _nilai(bs, nama, bawaan):
    inp = bs.inputs.get(nama)
    return bawaan if (inp is None or inp.is_linked) else inp.default_value


# ---------------------------------------------------------------- shader toon (cel / datar / komik / kertas)
def _kuas(nt, skala=38.0, sudut=35.0, seed=0.0):
    """Derau sapuan kuas di ruang layar: memanjang searah `sudut`. Kembalikan soket float ±0,5."""
    L = nt.links
    tc = _n(nt, "ShaderNodeTexCoord")
    mp = _n(nt, "ShaderNodeMapping"); L.new(tc.outputs["Window"], mp.inputs["Vector"])
    mp.inputs["Rotation"].default_value = (0, 0, math.radians(sudut)); mp.inputs["Scale"].default_value = (16 / 9 * 0.35, 3.2, 1)
    mp.inputs["Location"].default_value = (seed, seed * 0.7, 0)
    nz = _n(nt, "ShaderNodeTexNoise"); L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    nz.inputs["Scale"].default_value = skala; nz.inputs["Detail"].default_value = 2.5; nz.inputs["Roughness"].default_value = 0.55
    if "Distortion" in nz.inputs: nz.inputs["Distortion"].default_value = 0.4
    return _math(nt, "SUBTRACT", nz.outputs["Fac"], 0.5)


def _toon(m, langkah=1.3, kilau=True, raster=None, pastel=0.0, serat=None, rona=0.75, warna_lantai=0.02, kuas=0.0):
    bs, out = _principled(m)
    if not bs: return False
    nt = m.node_tree; L = nt.links
    a_val = bs.inputs["Alpha"].default_value
    if _nilai(bs, "Roughness", 0.5) < 0.12 or _nilai(bs, "Transmission Weight", 0.0) > 0.5 or (not bs.inputs["Alpha"].is_linked and a_val < 0.6):
        return False                                               # kaca & air tetap realistis (pantulan), kalau di-toon jadi selaput
    warna = _sumber(nt, bs, "Base Color")
    jalur_a = f'nodes["{bs.name}"].inputs[{list(bs.inputs).index(bs.inputs["Alpha"])}].default_value'
    if bs.inputs["Alpha"].is_linked: alpha = bs.inputs["Alpha"].links[0].from_socket
    elif any(fc.data_path == jalur_a for fc in _fcurves(nt)): alpha = _sumber(nt, bs, "Alpha")   # animasi muncul/hilang ikut
    else: alpha = None
    normal = bs.inputs["Normal"].links[0].from_socket if bs.inputs["Normal"].is_linked else None
    kasar = _nilai(bs, "Roughness", 0.5); logam = _nilai(bs, "Metallic", 0.0)
    # Principled tinggal memancarkan emisinya (animasi emisi tetap di sana)
    bs.inputs["Base Color"].default_value = (0, 0, 0, 1)
    if bs.inputs["Base Color"].is_linked: L.remove(bs.inputs["Base Color"].links[0])
    for nama, v in (("Roughness", 1.0), ("Metallic", 0.0), ("Specular IOR Level", 0.0), ("Coat Weight", 0.0)):
        if nama in bs.inputs and not bs.inputs[nama].is_linked: bs.inputs[nama].default_value = v
    # cahaya diffuse → luminans L + rona cahaya
    df = _n(nt, "ShaderNodeBsdfDiffuse"); df.inputs["Color"].default_value = (1, 1, 1, 1)
    if normal: L.new(normal, df.inputs["Normal"])
    s2r = _n(nt, "ShaderNodeShaderToRGB"); L.new(df.outputs[0], s2r.inputs[0])
    bw = _n(nt, "ShaderNodeRGBToBW"); L.new(s2r.outputs["Color"], bw.inputs[0])
    lum = bw.outputs[0]
    vd = _n(nt, "ShaderNodeVectorMath", operation="DIVIDE"); L.new(s2r.outputs["Color"], vd.inputs[0])
    L.new(_math(nt, "MAXIMUM", lum, 1e-4), vd.inputs[1])
    hue = _mix(nt, (1, 1, 1), vd.outputs[0], rona)
    # kuantisasi log: 2^(round(log2 L / s) * s) — tingkat cahaya tetap pada skala aslinya (malam tetap gelap)
    lg = _math(nt, "LOGARITHM", _math(nt, "ADD", lum, 1e-4), 2.0)
    if kuas:                                                       # tepi bayangan bergerigi seperti sapuan kuas
        lg = _math(nt, "ADD", lg, _math(nt, "MULTIPLY", _kuas(nt, 34.0, 35.0), kuas * langkah * 1.6))
    # pembulatan condong ke bawah (−0,2 langkah): bidang terang tidak melonjak jadi putih
    q = _math(nt, "POWER", 2.0, _math(nt, "MULTIPLY", _math(nt, "ROUND", _math(nt, "SUBTRACT", _math(nt, "DIVIDE", lg, langkah), 0.2)), langkah))
    q = _math(nt, "MAXIMUM", q, warna_lantai)
    dasar = warna
    if pastel:
        dasar = _mix(nt, dasar, _lin("#f3ead8"), pastel)
    if logam > 0.5:                                                # logam: sedikit lebih terang (tanpa pantulan halus)
        dasar = _mix(nt, dasar, (1, 1, 1), 0.12)
    c = _mix(nt, dasar, hue, 1.0, "MULTIPLY")
    vm = _n(nt, "ShaderNodeVectorMath", operation="SCALE"); L.new(c, vm.inputs[0]); L.new(q, vm.inputs["Scale"])
    c = vm.outputs[0]
    if kuas:                                                       # warna tiap sapuan sedikit berbeda (cat tidak rata)
        mr = _n(nt, "ShaderNodeMapRange"); L.new(_kuas(nt, 22.0, -25.0, 3.1), mr.inputs["Value"])
        mr.inputs["From Min"].default_value = -0.5; mr.inputs["From Max"].default_value = 0.5
        mr.inputs["To Min"].default_value = 1 - kuas * 0.5; mr.inputs["To Max"].default_value = 1 + kuas * 0.5
        vk = _n(nt, "ShaderNodeVectorMath", operation="SCALE"); L.new(c, vk.inputs[0]); L.new(mr.outputs["Result"], vk.inputs["Scale"])
        c = vk.outputs[0]
    if raster:                                                     # titik halftone di bagian gelap (koordinat layar)
        n_, ambang = raster
        tc = _n(nt, "ShaderNodeTexCoord")
        sk = _n(nt, "ShaderNodeVectorMath", operation="MULTIPLY"); L.new(tc.outputs["Window"], sk.inputs[0])
        sk.inputs[1].default_value = (n_ * 16 / 9, n_, 0)
        rt = _n(nt, "ShaderNodeVectorRotate", rotation_type="Z_AXIS"); L.new(sk.outputs[0], rt.inputs["Vector"])
        rt.inputs["Angle"].default_value = math.radians(30)
        fr = _n(nt, "ShaderNodeVectorMath", operation="FRACTION"); L.new(rt.outputs[0], fr.inputs[0])
        sb = _n(nt, "ShaderNodeVectorMath", operation="SUBTRACT"); L.new(fr.outputs[0], sb.inputs[0]); sb.inputs[1].default_value = (0.5, 0.5, 0)
        ln = _n(nt, "ShaderNodeVectorMath", operation="LENGTH"); L.new(sb.outputs[0], ln.inputs[0])
        gelap = _math(nt, "SUBTRACT", 1.0, _math(nt, "DIVIDE", lum, ambang), clamp=True)
        jari = _math(nt, "MULTIPLY", gelap, 0.62)
        titik = _math(nt, "LESS_THAN", ln.outputs["Value"], jari)
        c = _mix(nt, c, _mix(nt, c, (0.02, 0.015, 0.03), 0.8), titik)
    if serat:                                                      # serat kertas (ruang layar → konsisten di semua jarak)
        tc = _n(nt, "ShaderNodeTexCoord")
        nz = _n(nt, "ShaderNodeTexNoise"); L.new(tc.outputs["Window"], nz.inputs["Vector"])
        nz.inputs["Scale"].default_value = serat; nz.inputs["Detail"].default_value = 12; nz.inputs["Roughness"].default_value = 0.7
        mr = _n(nt, "ShaderNodeMapRange"); L.new(nz.outputs["Fac"], mr.inputs["Value"])
        mr.inputs["From Min"].default_value = 0.3; mr.inputs["From Max"].default_value = 0.7
        mr.inputs["To Min"].default_value = 0.9; mr.inputs["To Max"].default_value = 1.05
        vm2 = _n(nt, "ShaderNodeVectorMath", operation="SCALE"); L.new(c, vm2.inputs[0]); L.new(mr.outputs["Result"], vm2.inputs["Scale"])
        c = vm2.outputs[0]
    em = _n(nt, "ShaderNodeEmission"); L.new(c, em.inputs["Color"]); em.inputs["Strength"].default_value = 1.0
    sh = em.outputs[0]
    if kilau and kasar < 0.45:                                      # kilau tajam ala anime
        gl = _n(nt, "ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = max(0.08, kasar * 0.5)
        if normal: L.new(normal, gl.inputs["Normal"])
        g2r = _n(nt, "ShaderNodeShaderToRGB"); L.new(gl.outputs[0], g2r.inputs[0])
        gbw = _n(nt, "ShaderNodeRGBToBW"); L.new(g2r.outputs["Color"], gbw.inputs[0])
        pt = _math(nt, "GREATER_THAN", gbw.outputs[0], 3.0)
        ke = _n(nt, "ShaderNodeEmission"); ke.inputs["Color"].default_value = (1, 1, 1, 1)
        L.new(_math(nt, "MULTIPLY", pt, 0.45 * (1 - kasar)), ke.inputs["Strength"])
        ad = _n(nt, "ShaderNodeAddShader"); L.new(sh, ad.inputs[0]); L.new(ke.outputs[0], ad.inputs[1]); sh = ad.outputs[0]
    ad = _n(nt, "ShaderNodeAddShader"); L.new(bs.outputs[0], ad.inputs[0]); L.new(sh, ad.inputs[1]); sh = ad.outputs[0]
    if alpha is not None or a_val < 0.999:
        tr = _n(nt, "ShaderNodeBsdfTransparent"); mx = _n(nt, "ShaderNodeMixShader")
        if alpha is not None: L.new(alpha, mx.inputs[0])
        else: mx.inputs[0].default_value = a_val
        L.new(tr.outputs[0], mx.inputs[1]); L.new(sh, mx.inputs[2]); sh = mx.outputs[0]
    L.new(sh, out.inputs["Surface"])
    return True


# ---------------------------------------------------------------- ubah Principled (clay / miniatur)
def _ubah_principled(m, kasar=None, spek=None, jenuh=1.0, benjol=None, lebar=1.0, coat=None):
    bs, out = _principled(m)
    if not bs: return False
    nt = m.node_tree; L = nt.links
    if jenuh != 1.0:
        src = _sumber(nt, bs, "Base Color")
        hs = _n(nt, "ShaderNodeHueSaturation"); hs.inputs["Saturation"].default_value = jenuh
        L.new(src, hs.inputs["Color"]); L.new(hs.outputs[0], bs.inputs["Base Color"])
    for nama, v in (("Roughness", kasar), ("Specular IOR Level", spek), ("Coat Weight", coat)):
        if v is not None and nama in bs.inputs and not bs.inputs[nama].is_linked:
            bs.inputs[nama].default_value = v
    if coat:
        if "Coat Roughness" in bs.inputs: bs.inputs["Coat Roughness"].default_value = 0.08
    if benjol:
        kuat, ukuran = benjol
        ge = _n(nt, "ShaderNodeNewGeometry")
        nz = _n(nt, "ShaderNodeTexNoise"); L.new(ge.outputs["Position"], nz.inputs["Vector"])
        nz.inputs["Scale"].default_value = 1.0 / (ukuran * lebar); nz.inputs["Detail"].default_value = 3
        nz2 = _n(nt, "ShaderNodeTexNoise"); L.new(ge.outputs["Position"], nz2.inputs["Vector"])
        nz2.inputs["Scale"].default_value = 1.0 / (ukuran * 0.18 * lebar); nz2.inputs["Detail"].default_value = 2
        h = _math(nt, "ADD", nz.outputs["Fac"], _math(nt, "MULTIPLY", nz2.outputs["Fac"], 0.35))
        bp = _n(nt, "ShaderNodeBump"); bp.inputs["Strength"].default_value = kuat
        bp.inputs["Distance"].default_value = ukuran * lebar * 0.3
        L.new(h, bp.inputs["Height"])
        if bs.inputs["Normal"].is_linked: L.new(bs.inputs["Normal"].links[0].from_socket, bp.inputs["Normal"])
        L.new(bp.outputs["Normal"], bs.inputs["Normal"])
    return True


def _semua_bahan(fn, **k):
    n = 0
    for m in list(bpy.data.materials):
        try:
            if fn(m, **k): n += 1
        except Exception as e:
            print("GAYA: bahan", m.name, "dilewati:", e)
    return n


# ---------------------------------------------------------------- kamera, geometri, compositor
def _kamera_dof(mode, b=0.014):
    s = bpy.context.scene
    for ob in s.objects:
        if ob.type != "CAMERA": continue
        cd = ob.data
        if mode == "mati":
            cd.dof.use_dof = False; continue
        tg = bpy.data.objects.get(ob.name + "_tgt")
        if not tg: continue
        d = (tg.matrix_world.translation - ob.matrix_world.translation).length
        cd.dof.use_dof = True; cd.dof.focus_object = tg
        f = cd.lens / 1000.0
        cd.dof.aperture_fstop = max(1e-5, f * f / (2 * max(d, 1e-3) * (cd.sensor_width / 1000.0) * b))


def _lowpoly():
    n = 0
    for ob in bpy.context.scene.objects:
        if ob.type != "MESH" or any(md.type == "OCEAN" for md in ob.modifiers): continue
        me = ob.data
        fc = len(me.polygons)
        if any(md.type in ("SUBSURF", "DISPLACE") for md in ob.modifiers): fc = max(fc, 4000)
        if fc > 120:
            md = ob.modifiers.new("lowpoly", "DECIMATE"); md.ratio = min(0.3, max(0.015, 260 / fc)); md.use_collapse_triangulate = True
            n += 1
        try: me.shade_flat()
        except Exception:
            for p in me.polygons: p.use_smooth = False
    return n


def _gambar_np(nama, W, H, fn, out):
    import numpy as np
    arr = fn(np, W, H)                                              # H×W×4 float 0..1
    img = bpy.data.images.new(nama, W, H, alpha=True, float_buffer=False)
    img.pixels.foreach_set(arr[::-1].astype("float32").ravel())
    p = os.path.join(out, nama + ".png"); os.makedirs(out, exist_ok=True)
    img.filepath_raw = p; img.file_format = "PNG"; img.save()
    return img


def _blur(np, a, r):
    for ax in (0, 1):
        c = np.cumsum(np.pad(a, [(r + 1, r) if i == ax else (0, 0) for i in range(a.ndim)], mode="edge"), axis=ax)
        a = (np.take(c, range(2 * r + 1, c.shape[ax]), axis=ax) - np.take(c, range(0, c.shape[ax] - 2 * r - 1), axis=ax)) / (2 * r + 1)
    return a


def _kanvas(np, W, H):
    rng = np.random.default_rng(7)
    a = rng.random((H, W)); a = 0.4 * _blur(np, a, 2) + 0.6 * _blur(np, rng.random((H, W)), 8)
    a = (a - a.mean()) / (a.std() + 1e-6)
    xs = np.arange(W)[None, :]; ys = np.arange(H)[:, None]
    tenun = 0.35 * (np.sin(xs * 1.9) + np.sin(ys * 1.9))
    v = np.clip(0.5 + 0.08 * a + 0.03 * tenun, 0, 1)
    return np.dstack([v, v, v, np.ones_like(v)])


def _butir(np, W, H):
    rng = np.random.default_rng(11)
    a = _blur(np, rng.random((H, W)), 1); a = (a - a.mean()) / (a.std() + 1e-6)
    v = np.clip(0.5 + 0.12 * a, 0, 1)
    # goresan vertikal tipis + bintik debu
    for x in rng.integers(0, W, 5): v[:, x:x + 1] = np.clip(v[:, x:x + 1] + 0.12, 0, 1)
    for _ in range(60):
        x, y = rng.integers(2, W - 2), rng.integers(2, H - 2); v[y - 1:y + 2, x - 1:x + 2] = 0.15
    return np.dstack([v, v, v, np.ones_like(v)])


def _vinyet(np, W, H):
    xs = (np.arange(W)[None, :] / W - 0.5) * 2; ys = (np.arange(H)[:, None] / H - 0.5) * 2
    r = np.sqrt((xs * 0.95) ** 2 + (ys * 1.05) ** 2)
    v = np.clip(1.08 - 0.55 * np.clip(r - 0.45, 0, None) ** 1.6, 0.35, 1)
    return np.dstack([v, v, v, np.ones_like(v)])


def _setel(nd, nama, v):
    if hasattr(nd, nama.lower()):
        try: setattr(nd, nama.lower(), v); return
        except Exception: pass
    if nama in nd.inputs: nd.inputs[nama].default_value = v


def _komp_rantai(bangun):
    """Sisipkan rantai compositor antara keluaran terakhir (bloom) dan Composite: bangun(nt, soket) → soket."""
    s = bpy.context.scene; s.use_nodes = True; nt = s.node_tree
    comp = next(n for n in nt.nodes if n.type == "COMPOSITE")
    src = comp.inputs["Image"].links[0].from_socket
    nt.links.new(bangun(nt, src), comp.inputs["Image"])
    jalur, nd = [], comp
    while nd.inputs and nd.inputs[0 if nd.type != "MIX_RGB" else 1].is_linked and len(jalur) < 12:
        nd = nd.inputs[0 if nd.type != "MIX_RGB" else 1].links[0].from_node; jalur.append(nd.bl_idname)
    print("GAYA kompositor:", " ← ".join(jalur))


def _gambar_komp(nt, img, src_mix, blend, fac):
    im = nt.nodes.new("CompositorNodeImage"); im.image = img
    sc = nt.nodes.new("CompositorNodeScale")
    try: sc.space = "RENDER_SIZE"; sc.frame_method = "CROP"
    except Exception: pass
    nt.links.new(im.outputs["Image"], sc.inputs["Image"])
    mx = nt.nodes.new("CompositorNodeMixRGB"); mx.blend_type = blend; mx.inputs[0].default_value = fac
    nt.links.new(src_mix, mx.inputs[1]); nt.links.new(sc.outputs[0], mx.inputs[2])
    return mx.outputs[0]


def _hue_sat(nt, src, sat=1.0, val=1.0):
    hs = nt.nodes.new("CompositorNodeHueSat"); nt.links.new(src, hs.inputs["Image"])
    _setel(hs, "Saturation", sat); _setel(hs, "Value", val)
    return hs.outputs["Image"]


# ---------------------------------------------------------------- gaya
def terapkan(nama, lebar_pandang=1.0, out="."):
    nama = (nama or "asli").lower()
    if nama not in GAYA: raise SystemExit(f"gaya tidak dikenal: {nama} (pilihan: {', '.join(GAYA)})")
    s = bpy.context.scene; vs = s.view_settings
    hasil = {"garis": 1.0, "pasca": None}
    W, H = s.render.resolution_x, s.render.resolution_y
    if nama == "asli":
        return hasil
    if nama == "cel":
        n = _semua_bahan(_toon, langkah=1.25, kilau=True)
        hasil["garis"] = 1.35
    elif nama == "datar":
        n = _semua_bahan(_toon, langkah=3.2, kilau=False, rona=0.5, warna_lantai=0.05)
        hasil["garis"] = 1.9
        hasil["pasca"] = lambda: _kamera_dof("mati")
    elif nama == "komik":
        n = _semua_bahan(_toon, langkah=1.8, kilau=True, raster=(80, 0.8))
        hasil["garis"] = 2.2
        def pasca():
            _kamera_dof("mati")
            _komp_rantai(lambda nt, src: _hue_sat(nt, src, sat=1.25))
        hasil["pasca"] = pasca
    elif nama == "clay":
        n = _semua_bahan(_ubah_principled, kasar=0.58, spek=0.22, jenuh=1.08, benjol=(0.9, 0.012), lebar=lebar_pandang)
        hasil["garis"] = 0.0
        hasil["pasca"] = lambda: _kamera_dof("hidup", b=0.008)
    elif nama == "miniatur":
        n = _semua_bahan(_ubah_principled, kasar=0.22, spek=0.6, jenuh=1.3, coat=0.4, lebar=lebar_pandang)
        hasil["garis"] = 0.0
        def pasca():
            _kamera_dof("hidup", b=0.05)
            vs.exposure = vs.exposure + 0.25
        hasil["pasca"] = pasca
    elif nama == "kertas":
        n = _semua_bahan(_toon, langkah=1.5, kilau=False, pastel=0.15, serat=520.0, rona=0.6)
        hasil["garis"] = 0.8
        hasil["pasca"] = lambda: _kamera_dof("hidup", b=0.004)
    elif nama == "lowpoly":
        n = _lowpoly()
        hasil["garis"] = 0.0
    elif nama == "lukisan":
        n = _semua_bahan(_toon, langkah=0.9, kilau=False, rona=0.85, kuas=0.35)
        hasil["garis"] = 0.35
        def pasca():
            img = _gambar_np("gaya_kanvas", W, H, _kanvas, os.path.join(out, "gaya"))
            def rantai(nt, src):
                kw = nt.nodes.new("CompositorNodeKuwahara")
                for k, v in (("variation", "ANISOTROPIC"), ("use_high_precision", True), ("uniformity", 4), ("sharpness", 0.6),
                             ("eccentricity", 1.2)):
                    try: setattr(kw, k, v)
                    except Exception: pass
                _setel(kw, "Size", max(8, int(W / 80)))
                if "High Precision" in kw.inputs: kw.inputs["High Precision"].default_value = True
                nt.links.new(src, kw.inputs["Image"])
                print("GAYA lukisan kuwahara:", kw.variation, {i.name: getattr(i, "default_value", None) for i in kw.inputs if i.name != "Image"})
                x = _hue_sat(nt, kw.outputs["Image"], sat=1.15)
                return _gambar_komp(nt, img, x, "OVERLAY", 0.4)
            _komp_rantai(rantai)
        hasil["pasca"] = pasca
    elif nama == "film":
        n = 0
        def pasca():
            gb = _gambar_np("gaya_butir", W, H, _butir, os.path.join(out, "gaya"))
            vn = _gambar_np("gaya_vinyet", W, H, _vinyet, os.path.join(out, "gaya"))
            def rantai(nt, src):
                x = _hue_sat(nt, src, sat=0.0)
                mx = nt.nodes.new("CompositorNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1.0
                nt.links.new(x, mx.inputs[1]); mx.inputs[2].default_value = (*[c * 1.0 for c in _lin("#f0d9ad")], 1)
                bl = nt.nodes.new("CompositorNodeBlur"); nt.links.new(mx.outputs[0], bl.inputs["Image"])
                for k, v in (("size_x", 2), ("size_y", 2), ("filter_type", "GAUSS")):
                    try: setattr(bl, k, v)
                    except Exception: pass
                _setel(bl, "Size", (2, 2)) if "Size" in bl.inputs else None
                x = _gambar_komp(nt, gb, bl.outputs[0], "OVERLAY", 0.55)
                return _gambar_komp(nt, vn, x, "MULTIPLY", 1.0)
            _komp_rantai(rantai)
        hasil["pasca"] = pasca
    print(f"GAYA {nama}: {n} bahan/objek diubah · garis ×{hasil['garis']}")
    return hasil
