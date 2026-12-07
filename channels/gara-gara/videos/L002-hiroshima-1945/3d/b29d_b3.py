"""B29D babak 3 — pagi 6 Agustus 1945 di dalam Enola Gay.
Modul terpisah supaya tidak saling terlihat: badan lama (ruang bom, meja navigator, lorong belakang) di titik asal ·
kokpit + hidung kaca di y = −400 (hidung ke −Y) · ruang penembak ekor di y = +400 (kaca ekor ke +Y).
Dunia luar siang hanya tampak di shot babak 3: laut z −9400, awan pecah z −7000 (bergeser +Y, ±90 m/dtk), pulau di depan,
awan jamur di belakang ekor (y ≈ +18 km).
Shot: 13i steker hijau→merah · 13j interkom fajar · 15a kokpit di atas Jepang · 15b radio · 15d tombol interkom · 15e pengebom ·
15h bom lepas · 17a/17b/17f ekor (kilau, gelombang kejut, awan) · 17c lorong berguncang · 17g/17h/17i kopilot & buku catatan.
Awak tetap siluet (dari belakang/samping, wajah tak pernah dihadapkan kamera)."""
import math, random
import bpy
from mathutils import Vector, Euler
from umum import *
import zaman as Z
import b747 as BJ
import jamur as J

KY, EY = -400.0, 400.0                      # pusat kokpit, pusat ekor
RK, ZK = 1.5, 1.1                           # jari-jari & pusat kokpit
RE, ZE = 0.85, 1.05                         # jari-jari & pusat ruang ekor
F0B3 = 20000


def _ada(*nn):
    return [n for n in nn if n in RANGE]


def _rng(n):
    return RANGE[n][0], RANGE[n][1]


def _rangka_kubah(nama, pusat, r, arah, m, cincin=(0.25, 0.5, 0.72, 0.9), meridian=12, tebal=0.022, bawah=-1.0):
    """Rangka kaca berbentuk setengah bola menghadap arah (−1 = −Y, +1 = +Y): cincin + meridian."""
    px, py, pz = pusat
    for k, u in enumerate(cincin):
        yy = arah * r * u; rr_ = math.sqrt(r * r - yy * yy)
        torus(f"{nama}_cin{k}", rr_, tebal, (px, py + yy, pz), m, rot=(math.pi / 2, 0, 0), seg=48)
    for j in range(meridian):
        ph = j / meridian * 2 * math.pi
        if math.sin(ph) < bawah: continue
        pts = []
        for i in range(9):
            t = i / 8 * math.pi / 2
            pts.append((px + r * math.sin(t) * math.cos(ph), py + arah * r * math.cos(t), pz + r * math.sin(t) * math.sin(ph)))
        for i in range(8):
            rod(f"{nama}_mer{j}_{i}", pts[i], pts[i + 1], tebal, m, seg=6)
    sphere(f"{nama}_ujung", tebal * 2.5, (px, py + arah * r, pz), m, seg=10)


def _tabung(nama, r, h, loc, m, seg=48):
    """Silinder tanpa tutup sepanjang sumbu Y (dilihat dari dalam)."""
    import bmesh
    o = cyl(nama, r, h, loc, m, rot=(math.pi / 2, 0, 0), seg=seg, bevel=0)
    bm = bmesh.new(); bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if abs(f.normal.z) > 0.9], context="FACES")
    bm.to_mesh(o.data); bm.free()
    return o


def _duduk(P, f=1, **ex):
    pose(P, f, dur=1, overshoot=0, tahan=False, hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2,
         **ex)


def _mat_kejut():
    m = mat("gelombang_kejut", "#ffffff", rough=0.3, emit="#f6f4ee", strength=4.0)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.4
    cr = nt.nodes.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.55; cr.color_ramp.elements[1].position = 0.95
    nt.links.new(lw.outputs["Facing"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Alpha"])
    for a_, v in (("surface_render_method", "BLENDED"),):
        try: setattr(m, a_, v)
        except Exception: m.blend_method = "BLEND"
    return m


def bangun3(L, bom):
    B3 = _ada("13i", "13j", "15a", "15b", "15d", "15e", "15h", "17a", "17b", "17c", "17f", "17g", "17h", "17i")
    if not B3: return
    SIANG = [n for n in B3 if n not in ("13i",)]
    L.atur({"13j": ("#f0a870", "#7a86a8", "#1c2a52", 1.3),
            **{n: ("#d8e4ee", "#8cb2dc", "#3466a6", 1.7) for n in ("15a", "15b", "15d", "15e", "15h")},
            **{n: ("#e2e6ea", "#9cbce0", "#3a6cac", 1.8) for n in ("17a", "17b", "17c", "17f", "17g", "17h", "17i")}})

    # ---------------------------------------------------------------- matahari per kelompok (energi 0 di shot lain)
    def surya(nama, arah, energi, warna, shots, cakram):
        d = Vector(arah).normalized()
        s = lampu(nama, "SUN", energi, warna, tuple(d * 10)); arahkan(s, (0, 0, 0)); s.data.angle = math.radians(1.2)
        per_shot(s.data, "energy", {n: energi for n in shots}, 0.0)
        c = sphere(nama + "_cakram", 420, tuple(d * 40000), mat(nama + "_m", "#000000", emit=cakram, strength=18), seg=24)
        c.visible_shadow = False; tampak_shot(c, shots)
        return s
    surya("surya_fajar", (0.55, -1.0, 0.07), 3.0, "#ffc890", _ada("13j"), "#ffd6a0")
    surya("surya_pagi", (0.9, -0.8, 0.55), 5.0, "#fff2dc", _ada("15a", "15b", "15d", "15e", "15h"), "#fff6e6")
    surya("surya_siang", (0.7, -0.5, 1.0), 5.5, "#fff6e8", _ada("17a", "17b", "17c", "17f", "17g", "17h", "17i"), "#fffaf0")

    # ---------------------------------------------------------------- dunia luar (siang)
    rr = random.Random(11)
    luar = empty("luar_b3", (0, 0, 0))
    gerak = empty("gerak_b3", (0, 0, 0), luar)
    kunci(gerak, "location", [(F0B3, (0, 0, 0)), (F0B3 + 7200, (0, 90.0 * 7200 / 30, 0))], "LINEAR")
    box("laut_b3", (400000, 400000, 1), (0, 0, -9400), mat("laut_siang", "#35607e", rough=0.3, spec=0.5), bevel=0, parent=luar)
    aw = empty("awan_b3", (0, -20000, -7000), gerak)
    m_aw = mat("awan_kumulus", "#f2f4f6", rough=1.0, emit="#c8d4e4", strength=0.15)
    for c in range(260):                                           # kumulus kecil berdasar datar (awan < 3/10)
        cx = rr.uniform(-23000, 23000); cy = rr.uniform(-55000, 55000); R0 = rr.uniform(250, 700)
        for q in range(rr.randint(5, 9)):
            o = sphere(f"kum{c}_{q}", R0 * rr.uniform(0.45, 0.85), (cx + rr.gauss(0, R0 * 0.7), cy + rr.gauss(0, R0 * 0.6), rr.uniform(0, R0 * 0.55)),
                       m_aw, scale=(1.15, 1.0, 0.8), seg=14, parent=aw)
            o.visible_shadow = False
    darat = mat("pulau_b3", "#5c6c46", rough=0.9); pantai = mat("pantai_b3", "#a4a07a", rough=0.9)
    for k in range(9):                                             # pulau-pulau di depan (Shikoku/Honshu selatan, bentuk umum)
        x = rr.uniform(-26000, 26000); y = KY - rr.uniform(26000, 60000); sx = rr.uniform(4000, 12000); sy = rr.uniform(3000, 8000)
        sphere(f"pulau{k}", 1, (x, y, -9395), darat, scale=(sx, sy, 60), seg=20, parent=luar)
        sphere(f"pantai{k}", 1, (x, y, -9398), pantai, scale=(sx * 1.04, sy * 1.05, 40), seg=20, parent=luar)
    tampak_shot(luar, SIANG)

    # ================================================================= KOKPIT (y = KY)
    kk = empty("kokpit", (0, KY, 0))
    m_dlm = mat("kokpit_dalam", "#4c5444", rough=0.6, metal=0.1)
    m_rgk = mat("kokpit_rangka", "#26282a", rough=0.45, metal=0.5)
    m_kulit = mat("kursi_kulit_k", "#3a2a1e", rough=0.6)
    _tabung("kokpit_badan", RK, 4.0, (0, KY + 2.0, ZK), m_dlm)
    box("kokpit_lantai", (2.6, 4.6, 0.06), (0, KY + 1.0, 0.0), mat_textured("lantai_kokpit", "#3e3a32", "#2e2a24", "wood", 6), bevel=0)
    box("kokpit_sekat", (3.0, 0.05, 3.0), (0, KY + 2.6, ZK), m_dlm, bevel=0)
    _rangka_kubah("kubah", (0, KY, ZK), RK, -1, m_rgk, bawah=-0.55)
    torus("kubah_bibir", RK, 0.05, (0, KY, ZK), m_rgk, rot=(math.pi / 2, 0, 0), seg=64)
    # panel instrumen (dua belah, lorong tengah ke hidung) — muka jarum menghadap pilot (+Y)
    for sx in (-1, 1):
        box(f"panel{sx}", (0.85, 0.06, 0.36), (sx * 0.68, KY - 0.42, 0.95), mat("panel_hitam", "#1c1e1e", rough=0.5), bevel=0.01)
        for i in range(8):
            x = sx * 0.68 + (-0.3 + (i % 4) * 0.2); z = 1.04 - (i // 4) * 0.16
            cyl(f"jarum{sx}{i}", 0.05, 0.012, (x, KY - 0.385, z), mat("muka_jarum", "#1a1a1a", emit="#e8dcc0", strength=0.25),
                rot=(math.pi / 2, 0, 0), seg=20, bevel=0)
            torus(f"bingkai_jarum{sx}{i}", 0.054, 0.007, (x, KY - 0.382, z), m_rgk, rot=(math.pi / 2, 0, 0), seg=20)
            rod(f"jarum_j{sx}{i}", (x, KY - 0.377, z), (x + 0.03 * math.cos(i * 1.7), KY - 0.377, z + 0.03 * math.sin(i * 1.7)), 0.003,
                mat("jarum_putih", "#f0ece0", emit="#f0ece0", strength=0.5), seg=4)
        box(f"rak_panel{sx}", (0.9, 0.5, 0.06), (sx * 0.68, KY - 0.65, 0.76), m_dlm, bevel=0.01)
    # tuas gas di tengah
    box("tuas_dasar", (0.26, 0.5, 0.5), (0, KY - 0.05, 0.55), m_dlm, bevel=0.02)
    for i in range(4):
        rod(f"tuas{i}", (-0.09 + i * 0.06, KY - 0.05, 0.8), (-0.09 + i * 0.06, KY - 0.18, 0.98), 0.008, m_rgk)
        sphere(f"tuas_kenop{i}", 0.011, (-0.09 + i * 0.06, KY - 0.18, 0.98), mat("kenop_tuas", "#2a2622", rough=0.4))
    # kursi pilot & kopilot + kemudi
    for nm, sx in (("pilot", -1), ("kopilot", 1)):
        x = sx * 0.55
        box(f"kursi_{nm}", (0.5, 0.5, 0.08), (x, KY + 0.4, 0.5), m_kulit, bevel=0.03)
        box(f"sandaran_{nm}", (0.52, 0.08, 0.85), (x, KY + 0.68, 0.95), m_kulit, bevel=0.03)
        box(f"lapis_{nm}", (0.56, 0.03, 0.95), (x, KY + 0.74, 0.95), mat("lapis_baja", "#3e4038", metal=0.6, rough=0.45), bevel=0.01)
        rod(f"kolom_{nm}", (x, KY - 0.2, 0.05), (x, KY - 0.12, 0.92), 0.03, m_rgk)
        torus(f"kemudi_{nm}", 0.16, 0.018, (x, KY - 0.12, 0.98), mat("kemudi", "#2a2420", rough=0.4), rot=(math.pi / 2 - 0.2, 0, 0), seg=32)
        rod(f"kemudi_palang_{nm}", (x - 0.16, KY - 0.12, 0.98), (x + 0.16, KY - 0.12, 0.98), 0.012, mat("kemudi", "#2a2420", rough=0.4))
    # tombol interkom di tanduk kiri kemudi pilot (15d)
    box("kotak_interkom", (0.05, 0.04, 0.05), (-0.55 - 0.16, KY - 0.12, 1.02), m_rgk, bevel=0.006)
    tombol = cyl("tombol_interkom", 0.013, 0.014, (-0.55 - 0.16, KY - 0.12, 1.05), mat("tombol_merah", "#9a2a1c", rough=0.4), seg=16, bevel=0.002)
    # mikrofon tangan + kabel (13j)
    mik = empty("mik", (0, 0, 0))
    cyl("mik_badan", 0.025, 0.08, (0, 0, 0), mat("mik_hitam", "#1a1a1a", rough=0.4), parent=mik, seg=16)
    cyl("mik_kisi", 0.027, 0.012, (0, 0, 0.045), mat("mik_kisi", "#5a5a5a", metal=0.7), parent=mik, seg=16)
    # bidikan & kursi pengebom di hidung
    box("kursi_pengebom", (0.4, 0.4, 0.06), (0, KY - 0.62, 0.45), m_kulit, bevel=0.02)
    rod("tiang_kursi_b", (0, KY - 0.62, 0.05), (0, KY - 0.62, 0.42), 0.03, m_rgk)
    bid = empty("bidikan", (0, KY - 1.05, 0.72))
    box("bid_dasar", (0.22, 0.3, 0.14), (0, 0, 0), mat("bid_hitam", "#22241f", rough=0.45, metal=0.4), parent=bid, bevel=0.015)
    cyl("bid_lensa", 0.05, 0.22, (0, -0.05, 0.16), mat("bid_hitam", "#22241f", rough=0.45, metal=0.4), parent=bid, seg=20)
    cyl("bid_mata", 0.03, 0.08, (0, 0.12, 0.27), mat("karet", "#111111"), rot=(0.6, 0, 0), parent=bid, seg=16)
    rod("bid_tiang", (0, KY - 1.05, 0.0), (0, KY - 1.05, 0.65), 0.04, m_rgk)
    # awak: Tibbets (kiri), Lewis (kanan), Ferebee (hidung)
    TB = Z.awak("Tibbets", (-0.55, KY + 0.42, 0.3), 0.0, tinggi=0.78)
    LW = Z.awak("Lewis", (0.55, KY + 0.42, 0.3), 0.0, baju="#45473a", tinggi=0.78)
    FB = Z.awak("Ferebee", (0, KY - 0.6, 0.25), 0.0, baju="#4e4a3a", tinggi=0.78)
    tampak_shot(LW["head"], [n for n in SET_SHOTS if n not in ("17h", "17i")])
    for P in (TB, LW, FB): _duduk(P, spine=(0.12, 0, 0), shL=(-1.0, -0.05, 0), elL=0.7, shR=(-1.0, 0.05, 0), elR=0.7)
    _duduk(FB, spine=(0.5, 0, 0), shL=(-1.2, -0.1, 0), elL=0.6, shR=(-1.2, 0.1, 0), elR=0.6)
    # lampu: isi dari langit masuk kaca + pantulan lantai
    isi = lampu("isi_kokpit", "AREA", 260, "#dfe8f4", (0, KY - 1.0, 2.4), ukuran=2.0); arahkan(isi, (0, KY + 0.4, 0.6))
    per_shot(isi.data, "energy", {"13j": 90}, 260)
    belakang = lampu("isi_kokpit_blk", "AREA", 60, "#c8d0dc", (0, KY + 2.2, 1.9), ukuran=1.2); arahkan(belakang, (0, KY, 1.0))

    if "13j" in RANGE:
        a, b = _rng("13j")
        scn.frame_set(a); pose(TB, a - 1, dur=1, overshoot=0, shR=(-1.3, 0.45, 0), elR=1.7, spine=(0.12, 0, -0.1))
        scn.frame_set(a); pegang(TB, "R", mik, dz=0.0)
        for k, f in enumerate(range(a + 20, b, 22)):                   # kepala sedikit bergerak saat bicara
            pose(TB, f, dur=10, overshoot=0, spine=(0.12 + 0.03 * (k % 2), 0, -0.1 + 0.04 * (k % 2)))
        cam("13j", (0.25, KY + 1.75, 1.55), (-0.5, KY - 2.0, 1.25), 35, keys_loc=[(1.0, (0.18, KY + 1.35, 1.52))], goyang=0.002)
    if "15a" in RANGE:
        cam("15a", (0.05, KY + 2.2, 1.6), (0, KY - 3.0, 0.7), 28, keys_loc=[(1.0, (0.03, KY + 1.6, 1.55))], goyang=0.002)
    if "15d" in RANGE:
        a, b = _rng("15d")
        import set_PETA as SP
        hd = SP.tangan("tangan_15d", (-0.75, KY + 0.6, 0.85), (-0.71, KY - 0.12, 1.07), warna_jas="#3e3e30")
        tampak_shot(hd, ["15d"])
        kunci(hd, "location", [(a, (-0.71, KY - 0.03, 1.1)), (a + 30, (-0.71, KY - 0.1, 1.075)), (a + 40, (-0.71, KY - 0.11, 1.062)),
                               (b, (-0.71, KY - 0.11, 1.062))])
        kunci(tombol, "location", [(a + 38, (-0.71, KY - 0.12, 1.05)), (a + 42, (-0.71, KY - 0.12, 1.043))])
        cam("15d", (-0.95, KY + 0.15, 1.2), (-0.71, KY - 0.12, 1.05), 60, keys_loc=[(1.0, (-0.93, KY + 0.12, 1.19))], goyang=0.0015)
    if "15e" in RANGE:
        cam("15e", (0.05, KY + 0.5, 1.35), (0, KY - 1.4, 0.65), 32, keys_loc=[(1.0, (0.04, KY + 0.15, 1.28))], goyang=0.002)
    if "17g" in RANGE:
        cam("17g", (-0.45, KY + 1.3, 1.45), (0.55, KY - 0.2, 1.15), 40, keys_loc=[(1.0, (-0.42, KY + 1.25, 1.44))], goyang=0.0015)
    if "17h" in RANGE or "17i" in RANGE:
        buku = empty("buku_lewis", (0.55, KY + 0.12, 0.83))
        buku.rotation_euler = (0.35, 0, 0.12)
        box("buku_sampul", (0.2, 0.27, 0.012), (0, 0, -0.008), mat("sampul_lewis", "#2a2a3a", rough=0.7), parent=buku, bevel=0.003)
        Z.kertas_gambar("buku_hal", 0.19, 0.255, (0, 0, 0.0), "catatan_lewis.png", rot=(-math.pi / 2, 0, 0), parent=buku)
        import set_PETA as SP
        hd2 = SP.tangan("tangan_17h", (0.9, KY + 0.6, 1.0), (0.58, KY + 0.12, 0.86), warna_jas="#45473a", tunjuk=False)
        pen = Z.pensil("pensil_lewis", (0, 0, 0), parent=hd2, warna="#3a3a3a"); pen.location = (-0.02, 0, 0.01); pen.rotation_euler = (0, math.pi / 2 + 0.5, 0.2)
        tampak_shot(hd2, _ada("17h", "17i")); tampak_shot(buku, _ada("17g", "17h", "17i"))
        if "17h" in RANGE:
            a, b = _rng("17h")
            for k, f in enumerate(range(a, b + 30, 8)):
                kunci(hd2, "location", [(f, (0.58 + 0.012 * (k % 5) - 0.024, KY + 0.12 + 0.004 * (k % 2), 0.88 + 0.002 * (k % 2)))])
            cam("17h", (0.55, KY + 0.35, 1.45), (0.55, KY + 0.1, 0.84), 50, goyang=0.0015)
        if "17i" in RANGE:
            a, b = _rng("17i")
            kunci(hd2, "location", [(a, (0.66, KY + 0.12, 0.9)), (b, (0.7, KY + 0.12, 0.92))])
            fk = empty("fokus_buku", (0.53, KY + 0.12, 0.84))
            cam("17i", (0.42, KY + 0.3, 1.05), (0.55, KY + 0.08, 0.83), 60, keys_loc=[(1.0, (0.43, KY + 0.27, 1.02))], dof=(fk, 2.8), goyang=0.0015)

    # ================================================================= EKOR (y = EY), kaca ke +Y
    m_e = mat("ekor_dalam", "#50584a", rough=0.6)
    _tabung("ekor_badan", RE, 2.2, (0, EY - 1.1, ZE), m_e, seg=40)
    box("ekor_lantai", (1.4, 2.4, 0.05), (0, EY - 0.9, 0.22), m_e, bevel=0)
    box("ekor_sekat", (1.8, 0.05, 1.8), (0, EY - 2.15, ZE), m_e, bevel=0)
    _rangka_kubah("kaca_ekor", (0, EY, ZE), RE, 1, mat("ekor_rangka", "#26282a", rough=0.45, metal=0.5), cincin=(0.35, 0.65, 0.88), meridian=10,
                  tebal=0.018)
    torus("ekor_bibir", RE, 0.04, (0, EY, ZE), m_rgk, rot=(math.pi / 2, 0, 0), seg=48)
    for sx in (-1, 1):                                             # laras senapan di bawah kaca (bentuk umum)
        rod(f"laras{sx}", (sx * 0.12, EY + 0.3, 0.42), (sx * 0.12, EY + 1.4, 0.42), 0.025, mat("laras", "#1c1c1c", metal=0.6, rough=0.4))
    box("ekor_kursi", (0.42, 0.38, 0.06), (0, EY - 0.55, 0.55), m_kulit, bevel=0.02)
    box("ekor_sandaran", (0.44, 0.06, 0.5), (0, EY - 0.76, 0.83), m_kulit, bevel=0.02)
    CR = Z.awak("Caron", (0, EY - 0.5, 0.35), math.pi, tinggi=0.78, baju="#4a4636")
    _duduk(CR, spine=(0.1, 0, 0), shL=(-0.9, -0.1, 0), elL=0.8, shR=(-0.9, 0.1, 0), elR=0.8)
    # topi Caron: topi bisbol Brooklyn Dodgers yang ia pakai (siluet topi lembut saja, tanpa logo)
    isi_e = lampu("isi_ekor", "AREA", 40, "#dfe6f0", (0, EY - 1.9, 1.6), ukuran=0.8); arahkan(isi_e, (0, EY, 1.0))
    # awan jamur di belakang (arah +Y), tumbuh selama 17a→17f
    pj = (2500, EY + 18000, -9400)
    ada17 = _ada("17a", "17b", "17f", "17c")
    if ada17:
        fa = RANGE["17a"][0] if "17a" in RANGE else RANGE[ada17[0]][0]
        jm = J.awan_jamur("jamur_b3", pj, tinggi=11500, lebar_topi=6200, seed=5, pijar="#c0603a", pijar_kuat=0.35, f_tumbuh=fa - 60, lama_tumbuh=720)
        tampak_shot(jm, _ada("17a", "17b", "17f"))
        md = mat("darat_hiro", "#5e6848", rough=0.9); mg = mat("gunung_hiro", "#4a5a3c", rough=0.9)
        rd = random.Random(21)
        for k in range(14):                                       # pesisir & pegunungan di sekitar delta (bentuk umum)
            ax = pj[0] + rd.uniform(-14000, 14000); ay = pj[1] + rd.uniform(-2000, 16000)
            sphere(f"darat_hiro{k}", 1, (ax, ay, -9396), md if k % 3 else mg, scale=(rd.uniform(4000, 9000), rd.uniform(3000, 7000), 60 if k % 3 else 500),
                   seg=24, parent=luar)
        sphere("delta_hiro", 1, (pj[0], pj[1] + 1500, -9394), md, scale=(5000, 4200, 60), seg=24, parent=luar)
        mpj = bpy.data.materials.get("jamur_b3_pijar")
        if mpj: mpj.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*lin("#8a7268"), 1)
        sphere("kota_hangus", 1, (pj[0], pj[1], -9340), mat("kota_hangus", "#3a3230", rough=0.9), scale=(3200, 2800, 10), seg=24, parent=luar)
        kilau = sphere("kilau_b3", 900, (pj[0], pj[1], pj[2] + 1200), mat("kilau_b3_m", "#000000", emit="#fff4e0", strength=30), seg=24)
        kunci(kilau.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value",
              [(fa, 40), (fa + 60, 6), (fa + 150, 1.5)])
        tampak_shot(kilau, _ada("17a"))
        if "17b" in RANGE:
            a, b = _rng("17b")
            kj = sphere("kejut_b3", 1, pj, _mat_kejut(), seg=96)
            kj.visible_shadow = False
            ry = (EY + 30) - pj[1]; rjauh = math.sqrt(ry * ry + 9400 ** 2 + 2500 ** 2)
            kunci(kj, "scale", [(a, (rjauh * 0.06,) * 3), (b + 6, (rjauh * 0.5,) * 3)], "LINEAR")
            tampak_shot(kj, ["17b"])
    if "17a" in RANGE:
        cam("17a", (0.38, EY - 1.55, 1.75), pj, 32, keys_loc=[(1.0, (0.36, EY - 1.3, 1.7))], goyang=0.002)
    if "17b" in RANGE:
        cam("17b", (0.42, EY + 0.05, 1.0), (pj[0], pj[1], pj[2] + 4000), 35, goyang=0.0025)
    if "17f" in RANGE:
        cam("17f", (-0.42, EY - 1.05, 1.42), (pj[0], pj[1], pj[2] + 6000), 50, keys_loc=[(1.0, (-0.42, EY - 1.0, 1.41))], goyang=0.0015)

    # ================================================================= BADAN LAMA: steker (13i), radio (15b), bom lepas (15h), lorong (17c)
    if "13i" in RANGE:
        a, b = _rng("13i")
        box("panel_steker", (0.02, 0.2, 0.12), (-0.356, 0.2, 0.05), mat("panel_steker_m", "#2c2f2a", metal=0.4, rough=0.5), parent=bom, bevel=0.004)
        hijau = mat("steker_hijau", "#2f8a3a", rough=0.4); merah = mat("steker_merah", "#b0281e", rough=0.4)
        H_, M_ = [], []
        for i, dy in enumerate((0.14, 0.2, 0.26)):
            H_.append(cyl(f"steker_h{i}", 0.011, 0.045, (-0.38, dy, 0.05), hijau, rot=(0, math.pi / 2, 0), parent=bom, seg=12))
            M_.append(cyl(f"steker_m{i}", 0.011, 0.045, (-0.38, dy, 0.05), merah, rot=(0, math.pi / 2, 0), parent=bom, seg=12))
        import set_PETA as SP
        bw = Vector((0, -0.2, 1.08))
        uj = bw + Vector((-0.42, 0.2, 0.05))
        hd = SP.tangan("tangan_13i", tuple(uj + Vector((-0.45, 0.6, 0.25))), tuple(uj), warna_jas="#44463a", tunjuk=False)
        tampak_shot(hd, ["13i"])
        jauh = uj + Vector((-0.12, 0.14, 0.06))
        hd.rotation_euler.x = -math.pi / 2
        kunci(hd, "location", [(a, tuple(jauh)), (a + 18, tuple(uj)), (a + 38, tuple(uj)), (a + 52, tuple(jauh)),
                               (a + 70, tuple(jauh)), (a + 88, tuple(uj)), (a + 110, tuple(uj)), (b, tuple(jauh))])
        dh = cyl("steker_h_tangan", 0.014, 0.045, (-0.03, 0, 0), hijau, rot=(0, math.pi / 2, 0), parent=hd, seg=12)
        dm = cyl("steker_m_tangan", 0.014, 0.045, (-0.03, 0, 0), merah, rot=(0, math.pi / 2, 0), parent=hd, seg=12)
        for o in H_: tampak(o, 1, True); tampak(o, a + 40, False)
        for o in M_: tampak(o, 1, False); tampak(o, a + 90, True)
        tampak(dh, 1, False); tampak(dh, a + 40, True); tampak(dh, a + 54, False)
        tampak(dm, 1, False); tampak(dm, a + 60, True); tampak(dm, a + 90, False)
        st = lampu("senter_13i", "SPOT", 120, "#fff1d8", tuple(uj + Vector((-0.6, -0.4, 0.45)))); st.data.spot_size = 0.6; st.data.spot_blend = 0.6
        arahkan(st, tuple(uj)); per_shot(st.data, "energy", {"13i": 120}, 0.0)
        cam("13i", tuple(uj + Vector((-0.17, -0.36, 0.3))), tuple(uj + Vector((0.0, 0.03, -0.02))), 45,
            keys_loc=[(1.0, tuple(uj + Vector((-0.17, -0.34, 0.29))))], goyang=0.0015)
    if "15b" in RANGE:
        a, b = _rng("15b")
        kayu = mat_textured("meja_radio", "#5a4632", "#3a2c1e", "wood", 30)
        box("meja_radio", (0.7, 1.0, 0.04), (-1.05, -6.2, 0.82), kayu, bevel=0.01)
        m_rd = mat("radio_kotak", "#3a3e36", rough=0.5, metal=0.3)
        for i, (y, z, h) in enumerate(((-6.45, 1.3, 0.42), (-5.95, 1.3, 0.42), (-6.2, 1.72, 0.36))):
            box(f"radio{i}", (0.3, 0.45, h), (-1.2, y, z), m_rd, bevel=0.01)
            for j in range(3):
                cyl(f"radio_kenop{i}{j}", 0.025, 0.03, (-1.035, y - 0.13 + j * 0.13, z - h * 0.25), mat("kenop_hitam", "#151515", rough=0.4),
                    rot=(0, math.pi / 2, 0), seg=14)
            cyl(f"radio_skala{i}", 0.06, 0.01, (-1.038, y, z + h * 0.15), mat("skala_radio", "#1a1208", emit="#ffb050", strength=2.5),
                rot=(0, math.pi / 2, 0), seg=24, bevel=0)
            sphere(f"radio_lampu{i}", 0.012, (-1.038, y + 0.16, z + h * 0.32), mat("lampu_radio", "#000000", emit="#ff9a30", strength=12), seg=8)
        box("rak_radio", (0.34, 1.0, 0.03), (-1.2, -6.2, 1.075), m_rd, bevel=0.005)
        Z.kertas_gambar("kertas_sandi", 0.28, 0.21, (-0.88, -6.2, 0.843), "sandi_radio.png", rot=(-math.pi / 2, 0, math.pi / 2))
        RO = Z.awak("OpRadio", (-0.5, -6.2, 0.3), -math.pi / 2, tinggi=0.78, baju="#474838")
        _duduk(RO, spine=(0.45, 0, 0), shR=(-1.1, 0.1, 0), elR=0.8, shL=(-1.0, -0.1, 0), elL=0.9)
        tampak_shot(RO["root"], [])
        import set_PETA as SP
        hr = SP.tangan("tangan_15b", (-0.45, -5.7, 1.05), (-0.86, -6.12, 0.86), warna_jas="#474838", tunjuk=False)
        pr = Z.pensil("pensil_radio", (0, 0, 0), parent=hr, warna="#3a3a3a"); pr.location = (-0.02, 0, 0.01); pr.rotation_euler = (0, math.pi / 2 + 0.5, 0.2)
        tampak_shot(hr, ["15b"])
        for k, f in enumerate(range(a, b + 30, 8)):
            kunci(hr, "location", [(f, (-0.86 + 0.004 * (k % 2), -6.18 + 0.012 * (k % 6), 0.86 + 0.002 * (k % 2)))])
        lr = lampu("lampu_radio_L", "POINT", 18, "#ffb060", (-0.9, -6.2, 1.25), ukuran=0.1)
        dl = lampu("jendela_radio", "AREA", 90, "#dfe8f4", (-0.4, -6.0, 2.0), ukuran=0.6); arahkan(dl, (-1.0, -6.2, 0.84))
        for l_ in (lr, dl): per_shot(l_.data, "energy", {"15b": l_.data.energy}, 0.0)
        fk = empty("fokus_sandi", (-0.86, -6.2, 0.85))
        cam("15b", (-0.35, -6.2, 1.35), (-0.98, -6.2, 1.0), 35, keys_loc=[(1.0, (-0.37, -6.17, 1.33))], dof=(fk, 3.2), goyang=0.0015)
    if "15h" in RANGE:
        a, b = _rng("15h")
        pintu = bpy.data.objects["pintu_bom"]; tampak(pintu, 1, True); tampak(pintu, a, False); tampak(pintu, b + 1, True)
        prm = pintu.data.materials[0] if pintu.data.materials else None
        for sx in (-1, 1):
            e = empty(f"engsel{sx}", (sx * 0.9, 0.0, -0.13))
            box(f"pintu_buka{sx}", (0.9, 6.2, 0.04), (-sx * 0.45, 0, 0), prm, parent=e, bevel=0.01)
            kunci(e, "rotation_euler", [(a, (0, sx * 0.25, 0)), (a + 10, (0, sx * 1.35, 0))])
            tampak_shot(e, ["15h"])
        terang = box("cahaya_bawah", (60, 60, 0.1), (0, 0, -40), mat("cahaya_bawah_m", "#000000", emit="#f2f6ff", strength=6), bevel=0)
        tampak_shot(terang, ["15h"])
        lb = lampu("lampu_bawah", "AREA", 2500, "#eef2ff", (0, -0.2, -1.5), ukuran=2.0); arahkan(lb, (0, -0.2, 2))
        per_shot(lb.data, "energy", {"15h": 2500}, 0.0)
        import bmesh
        kl = bpy.data.objects["kulit"]; kb = kl.copy(); kb.data = kl.data.copy(); kb.name = "kulit_buka"; scn.collection.objects.link(kb)
        bm = bmesh.new(); bm.from_mesh(kb.data); M_ = kb.matrix_world
        bmesh.ops.delete(bm, geom=[f for f in bm.faces if (M_ @ f.calc_center_median()).z < 0.4 and abs((M_ @ f.calc_center_median()).y) < 3.2], context="FACES")
        bm.to_mesh(kb.data); bm.free()
        tampak_shot(kb, ["15h"]); tampak(kl, 1, True); tampak(kl, a, False); tampak(kl, b + 1, True)
        kunci(bom, "location", [(a + 8, (0, -0.2, 1.08)), (a + 14, (0, -0.2, 0.95)), (b, (0, -0.2, -7.0))])
        for fc in bom.animation_data.action.fcurves:
            if fc.data_path == "location":
                for kp in fc.keyframe_points: kp.interpolation = "QUAD"; kp.easing = "EASE_IN"
        kait = bpy.data.objects["kait"]; kunci(kait, "rotation_euler", [(a + 6, (0, 0, 0)), (a + 9, (0.6, 0, 0))])
        cam("15h", (0.25, -0.35, 2.25), (0.0, -0.15, -3.0), 28, goyang=0.004)
    if "17c" in RANGE:
        a, b = _rng("17c")
        cam_ = cam("17c", (0.2, 5.8, 1.45), (-0.1, 3.4, 1.15), 28, keys_loc=[(1.0, (0.18, 5.6, 1.43))], goyang=0.002)[0]
        for k in range(3):
            getar(cam_, a + 10 + k * 40, kuat=0.045 - 0.01 * k, lama=14)
        for k, y in enumerate((4.2, 5.2)):                          # jendela kecil lorong: siang
            xw = math.sqrt(1.42 ** 2 - (1.5 - 1.05) ** 2)
            for sx in (-1, 1):
                cyl(f"jendela_lorong{k}{sx}", 0.12, 0.01, (sx * (xw - 0.02), y, 1.5), mat("jendela_siang", "#000000", emit="#e4eef8", strength=3.0),
                    rot=(0, math.pi / 2, 0), seg=24, bevel=0)
            ld = lampu(f"siang_lorong{k}", "AREA", 70, "#e4eef8", (0.9, y, 1.5), ukuran=0.3); arahkan(ld, (-0.6, y, 0.6))
            per_shot(ld.data, "energy", {"17c": 70}, 0.0)
        # masker oksigen tergantung di slang: berayun tiap guncangan
        gt = empty("gantung_masker", (0.75, 4.6, 2.05))
        rod("slang", (0, 0, 0), (0, 0, -0.45), 0.012, mat("slang", "#2a2a2a", rough=0.5), parent=gt)
        sphere("masker", 0.06, (0, 0, -0.5), mat("masker_m", "#3a4a3a", rough=0.5), scale=(1, 0.7, 1.1), parent=gt, seg=14)
        keys = [(a, (0, 0, 0))]
        for k in range(3):
            f = a + 10 + k * 40
            keys += [(f, (0, 0, 0)), (f + 5, (0.45 - 0.08 * k, 0.2, 0)), (f + 14, (-0.3, -0.1, 0)), (f + 26, (0.12, 0.05, 0)), (f + 38, (0, 0, 0))]
        kunci(gt, "rotation_euler", keys)
    for o in bpy.data.objects:
        if o.type == "CAMERA" and o.name[1:4] in [n for n in B3]: o.data.clip_end = 150000


def bangun20d():
    """20d (9 Agustus, menuju Kokura): panel mekanik kokpit, jarum bensin turun mendekati E. Panel berdiri sendiri di (0, KY+1.3)."""
    if "20d" not in SET_SHOTS: return
    a, b = _rng("20d")
    px, py, pz = 0.0, KY + 1.3, 1.25
    pn = empty("panel_bensin", (px, py, pz)); pn.rotation_euler.z = math.pi          # muka ke +Y (ke kamera)
    box("panel_bensin_papan", (0.7, 0.04, 0.45), (0, 0.03, 0), mat("panel_hitam", "#1c1e1e", rough=0.5), parent=pn, bevel=0.01)
    m_rgk = mat("bingkai_jarum_b", "#3a3c3a", metal=0.7, rough=0.3)
    bidang("muka_bensin", 0.16, 0.16, (0, 0, 0), mat_gambar("muka_bensin_m", tekstur("jarum_bensin.png"), emit=0.35, rough=0.5), parent=pn)
    torus("bingkai_bensin", 0.083, 0.008, (0, -0.004, 0), m_rgk, rot=(math.pi / 2, 0, 0), parent=pn, seg=32)
    for k, (x, z) in enumerate(((-0.24, 0.1), (0.24, 0.1), (-0.24, -0.11), (0.24, -0.11))):      # jarum lain di sekitarnya
        cyl(f"jarum_lain{k}", 0.06, 0.012, (x, 0.0, z), mat("muka_jarum", "#1a1a1a", emit="#e8dcc0", strength=0.25), rot=(math.pi / 2, 0, 0), parent=pn, seg=28)
        torus(f"bingkai_lain{k}", 0.064, 0.007, (x, -0.007, z), m_rgk, rot=(math.pi / 2, 0, 0), parent=pn, seg=24)
        rod(f"jarum_lain_j{k}", (x, -0.009, z), (x + 0.04 * math.cos(k * 1.9), -0.009, z + 0.04 * math.sin(k * 1.9)), 0.003,
            mat("jarum_putih", "#f0ece0", emit="#f0ece0", strength=0.5), parent=pn, seg=4)
    pv = empty("poros_bensin", (0, -0.008, 0), pn)
    box("jarum_bensin_j", (0.062, 0.002, 0.005), (0.027, 0, 0), mat("jarum_merah", "#c02020", emit="#c02020", strength=0.3), parent=pv, bevel=0)
    cyl("poros_bensin_tutup", 0.008, 0.004, (0, -0.002, 0), m_rgk, rot=(math.pi / 2, 0, 0), parent=pv, seg=12)
    t = lambda deg: -math.radians(deg)                   # sudut gambar (CCW dari kanan) → rotasi Y poros
    kunci(pv, "rotation_euler", [(a, (0, t(172), 0)), (a + 30, (0, t(176), 0)), (b - 20, (0, t(196), 0)), (b - 14, (0, t(193), 0)), (b, (0, t(197), 0))])
    l_ = lampu("lampu_panel_bensin", "AREA", 3.0, "#ffe2b0", (px + 0.25, py + 0.35, pz + 0.3), ukuran=0.3); arahkan(l_, (px, py, pz))
    cam("20d", (px + 0.04, py + 0.42, pz + 0.03), (px, py, pz), 60, keys_loc=[(1.0, (px + 0.02, py + 0.36, pz + 0.02))], goyang=0.0008)
