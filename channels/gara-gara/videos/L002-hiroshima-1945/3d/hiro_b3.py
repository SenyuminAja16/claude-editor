"""HIRO babak 3 (6 Agustus 1945): pagi biasa → sirene → pelajar merobohkan rumah → ledakan → kota rata & terbakar → hujan hitam.
Dipanggil dari set_HIRO.bangun() sesudah kota utuh dibangun.

Keadaan kota per shot: POST = sesudah ledakan. Blok kota dalam radius 2 km dari hiposentrum + jalan 9i dipasang ke empty
`kota_dalam` yang diturunkan −400 m di shot POST; puing (`kota_puing`) naik ke 0 di shot POST. Debu kota = volume oranye-cokelat.
Tempat terpisah (dunia sendiri, jauh dari kota): JALAN PELAJAR di (PX, PY) · close-up genteng/hujan di (QX, QY).
Tanpa korban tergambar: jalan pelajar sesudahnya hanya tali & topi sekolah tergeletak."""
import math, random
import bpy
from mathutils import Vector
from umum import *
import zaman as Z
import pustaka as PK
import jamur as J
import b29 as B
from suasana import kabut

HY = (-40.0, 160.0)                              # hiposentrum (±250 m tenggara jembatan T)
PX, PY = -9000.0, 0.0                            # jalan pelajar (sekat api)
QX, QY = -9000.0, 3000.0                         # close-up: genteng meleleh (16k), hujan hitam (18d, 18e)
BUKIT = (1760.0, 2480.0, 372.0)                  # titik pandang dari bukit (14a, 16h, 16j, 18a)


def _ada(*nn):
    return [n for n in nn if n in RANGE and RANGE[n][2] == SET]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def _tali(nama, akar, target, r=0.012, m=None, parent=None):
    """Tali lentur: silinder panjang 1 sepanjang +Y dengan origin di ujung akar, STRETCH_TO ke target."""
    import bmesh
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=8, radius1=r, radius2=r, depth=1.0)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=__import__("mathutils").Matrix.Rotation(-math.pi / 2, 3, "X"))
    bmesh.ops.translate(bm, verts=bm.verts, vec=(0, 0.5, 0))
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    o = link(bpy.data.objects.new(nama, me)); o.location = akar
    if parent: o.parent = parent
    o.data.materials.append(m or mat("tali_rami", "#b8a27a", rough=0.9))
    c = o.constraints.new("STRETCH_TO"); c.target = target; c.rest_length = 1.0; c.volume = "NO_VOLUME"
    return o


def _pelajar(nama, loc, rz, putri=False, **k):
    if putri:
        return T(nama, loc, rz, kulit="#d6ae86", baju="#e8e4d8", celana="#3a4050", rambut="#1a1410", tinggi=0.9, **k)
    return T(nama, loc, rz, kulit="#d0a880", baju="#eeeae0", celana="#2a2a30", rambut="#1a1410", topi="captain", warna_topi="#1c1c22",
             tinggi=0.9, **k)


def _rumah(nama, loc, rz, kayu, atap, rr, d=6.5, w=7.0):
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    h = 3.0 if rr.random() < 0.65 else 5.4
    box(nama + "_badan", (w - 0.2, d, h), (0, 0, h / 2), kayu, parent=root, bevel=0.03)
    tr = 0.45
    for sy in (-1, 1):
        box(f"{nama}_atap{sy}", (w + 0.5, (d / 2) / math.cos(tr) + 0.5, 0.14), (0, sy * d / 4, h + d / 4 * math.tan(tr)), atap,
            rot=(sy * -tr, 0, 0), parent=root, bevel=0.02)
    box(nama + "_pintu", (1.6, 0.08, 2.0), (0, -d / 2 - 0.02, 1.0), mat("pintu_geser", "#9a8c70", rough=0.8), parent=root, bevel=0.01)
    return root


def bangun3(sky, bg, sun, mats):
    kayu, atap = mats["kayu"], mats["atap"]
    rr = random.Random(806)
    POST = [n for n in SET_SHOTS if n in ("16i", "16j", "16l", "18a", "18b", "18c", "18f") or n[:2] in ("23", "24")]
    HUJAN = [n for n in SET_SHOTS if n in ("18d", "18e", "18f")]
    # ---------------------------------------------------------------- langit & matahari per shot (menimpa nilai bawaan set)
    elev = {"12i": math.radians(14)}; kuat = {"12i": 1.4}; en = {"12i": 0.6}; wr = {"12i": lin("#d8dce4")}
    for n in POST: elev[n] = math.radians(30); kuat[n] = 0.6; en[n] = 2.4; wr[n] = lin("#ffb070")
    for n in HUJAN: elev[n] = math.radians(30); kuat[n] = 0.35; en[n] = 0.8; wr[n] = lin("#8a8a92")
    for n in _ada("16k"): kuat[n] = 0.55; en[n] = 5.0; wr[n] = lin("#ffd0a0")
    for n in _ada("14a", "14b", "14c", "14e", "14f", "14g", "14h", "14i", "14j", "16h"): elev[n] = math.radians(28)
    per_shot(sky, "sun_elevation", elev, bawaan=math.radians(52))
    per_shot(bg.inputs["Strength"], "default_value", kuat, 1.1)
    per_shot(sun.data, "energy", en, bawaan=4.0)
    per_shot(sun.data, "color", wr, bawaan=lin("#fff2dc"))

    # ---------------------------------------------------------------- kota utuh ↔ puing
    dalam = empty("kota_dalam", (0, 0, 0)); puing = empty("kota_puing", (0, 0, -400))
    prefiks = ("toko", "tiang_hiro", "kabel_hiro", "trem", "sepeda9i", "Warga9i", "Pedagang", "bangku_pd", "keranjang_pd", "isi_pd", "rel",
               "kawat_trem", "kastel", "jalan_9i", "Pesepeda9i")
    for o in list(bpy.data.objects):
        if o.parent is not None or o.type not in ("MESH", "EMPTY"): continue
        if o.name.startswith(("blk", "phn")):
            if math.hypot(o.location.x - HY[0], o.location.y - HY[1]) < 2000: o.parent = dalam
        elif o.name.startswith(prefiks):
            o.parent = dalam
    per_shot(dalam, "location", {n: (0, 0, -400) for n in POST}, (0, 0, 0))
    per_shot(puing, "location", {n: (0, 0, 0) for n in POST}, (0, 0, -400))
    per_shot(puing, "scale", {n: (1, 1, 1) for n in POST}, (0.0001, 0.0001, 0.0001))
    kol = bpy.data.collections.new("kota_puing_kol"); bpy.context.scene.collection.children.link(kol)
    mp = [mat("puing_abu", "#4a4440", rough=0.95), mat("puing_hangus", "#2a2422", rough=0.95), mat("puing_bata", "#6a5248", rough=0.95)]
    ME = []
    for k in range(5):
        o = sphere(f"puing_dasar{k}", 1.0, (0, 0, -900), mp[k % 3], scale=(rr.uniform(14, 20), rr.uniform(12, 18), rr.uniform(1.5, 3.5)), seg=14)
        PK._lumpy(o, kuat=0.35, skala=0.5, seed=k); bpy.context.view_layer.update()
        o.data.transform(o.matrix_basis); o.matrix_basis.identity(); o.location = (0, 0, -900); ME.append(o.data)
    tiang_me = cyl("tiang_hangus_dasar", 0.25, 6, (0, 0, -900), mp[1], seg=6).data
    api_m = mat("api_kota", "#000000", emit="#ffa040", strength=2, rough=1.0)
    api_me = sphere("api_kota_dasar", 6, (0, 0, -900), api_m, scale=(1, 1, 1.8), seg=10).data
    from set_HIRO import _instans, jarak_sungai
    gr = 0.06; cg, sg = math.cos(gr), math.sin(gr); n = 0; api_pos = []
    for i in range(-46, 47):
        for j in range(-46, 50):
            u, v = i * 46.0, j * 46.0
            x, y = u * cg - v * sg, u * sg + v * cg
            if math.hypot(x - HY[0], y - HY[1]) > 2000 or y < -2700 or jarak_sungai((x, y)) < 34: continue
            if math.hypot(x - (-60), y - 345) < 40: continue
            o = _instans(f"pg{n}", ME[rr.randrange(5)], (x + rr.uniform(-8, 8), y + rr.uniform(-8, 8), 0), rr.uniform(0, 6.3), koleksi=kol); o.parent = puing
            if rr.random() < 0.35:
                t = _instans(f"tg{n}", tiang_me, (x + rr.uniform(-15, 15), y + rr.uniform(-15, 15), 2.5), 0, koleksi=kol); t.parent = puing
                t.rotation_euler = (rr.uniform(-0.4, 0.4), rr.uniform(-0.4, 0.4), 0)
            if rr.random() < 0.015 and math.hypot(x - HY[0], y - HY[1]) > 500:
                a_ = _instans(f"ap{n}", api_me, (x, y, 3), 0, (rr.uniform(1.2, 2.4),) * 3, koleksi=kol); a_.parent = puing; api_pos.append((x, y))
            n += 1
    for k, (x, y) in enumerate(rr.sample(api_pos, min(14, len(api_pos)))):
        l_ = lampu(f"api_kota_L{k}", "POINT", 0, "#ff7a30", (x, y, 25), ukuran=20); per_shot(l_.data, "energy", {n_: 8.0e5 for n_ in POST}, 0)
    print("HIRO puing:", n)
    debu = kabut("debu_kota", (12000, 12000, 1600), (0, 300, 800), kepadatan=0.00045, warna="#9a7a5a", anis=0.4)
    tampak_shot(debu, [n_ for n_ in POST if n_ not in HUJAN])
    asap_hitam = ("#6a6866", "#7c7976", "#8e8a86")
    m_asap = [mat(f"asap_kota_m{k}", c, rough=1.0) for k, c in enumerate(asap_hitam)]
    for c in range(7):                                               # kolom asap kota terbakar (diam, ikut `kota_puing`)
        x, y = rr.choice([p_ for p_ in api_pos if math.hypot(p_[0] - HY[0], p_[1] - HY[1]) < 1300]); kol_ = empty(f"kolom_asap{c}", (x, y, 0), puing); H = rr.uniform(500, 1100)
        for q in range(60):
            t = rr.random() ** 0.8; r = (28 + 110 * t * t) * rr.uniform(0.7, 1.2)
            o = sphere(f"kolom_asap{c}_{q}", r, (rr.uniform(-1, 1) * (15 + 160 * t * t) + 200 * t * t, rr.uniform(-1, 1) * (15 + 160 * t * t), t * H), m_asap[q % 3],
                       seg=14, parent=kol_)
            PK._lumpy(o, kuat=r * 0.25, skala=r * 0.5, seed=c * 20 + q); o.visible_shadow = False
    # ---------------------------------------------------------------- dari bukit: dahan hijau (pagi) / hangus (siang) di latar depan
    bx, by, bz = BUKIT
    hijau = mat("daun_bukit", "#3e5a2e", rough=0.9); batang = mat("batang_bukit", "#3a2a1e", rough=0.9)
    hangus = mat("dahan_hangus", "#1a1614", rough=0.95)

    def dahan(nama, kam, daun):
        root = empty(nama, (-1.05, 0.62, -2.6), kam); root.rotation_euler = (0, 0, -0.5)
        for k in range(2):
            p1 = Vector((-0.6 + k * 0.1, 0.05 * k, -0.1 * k)); p2 = p1 + Vector((rr.uniform(0.8, 1.2), rr.uniform(-0.15, 0.1), rr.uniform(-0.2, 0.1)))
            rod(f"{nama}_r{k}", tuple(p1), tuple(p2), 0.025 if daun else 0.035, batang if daun else hangus, parent=root)
            for q in range(0 if daun else 4):                             # ranting gundul hangus
                p = p1.lerp(p2, 0.25 + q * 0.2); u = p + Vector((rr.uniform(0.1, 0.25), rr.uniform(-0.1, 0.1), rr.choice((-1, 1)) * rr.uniform(0.12, 0.25)))
                rod(f"{nama}_t{k}{q}", tuple(p), tuple(u), 0.012, hangus, parent=root)
            for q in range(3 if daun else 0):
                p = p1.lerp(p2, q / 4)
                sphere(f"{nama}_d{k}{q}", rr.uniform(0.09, 0.15), tuple(p + Vector((0, 0.05, 0))), hijau, scale=(1.5, 1, 0.5), seg=10, parent=root)
        return root
    dind_b = mat("dinding_bukit", "#8a7a64", rough=0.9)
    for k in range(3):                                                # rumah di kaki bukit (LD 14a): dinding + atap pelana
        h = empty(f"rumah_bukit{k}", (bx - 30 - k * 12, by - 40 - k * 5, bz - 17 - k * 2)); h.rotation_euler.z = 0.3
        box(f"dinding_bukit{k}", (8, 6, 3), (0, 0, 1.5), dind_b, parent=h, bevel=0.02)
        for sx in (-1, 1):
            box(f"atap_bukit{k}_{sx}", (9, 3.6, 0.2), (0, sx * 1.6, 3.9), atap, rot=(-sx * 0.5, 0, 0), parent=h, bevel=0.02)
    # asap dapur pagi (14a)
    for n_ in _ada("14a"):
        a, b = _rg(n_)
        for c in range(9):
            x, y = rr.uniform(-1800, 1800), rr.uniform(-1500, 2000)
            obs = PK.asap_terus(f"asap_dapur{c}", (x, y, 6), a - 120, b + 5, tiap=4, skala=6, seed=c + 30, naik=3, lebar=0.6,
                                warna=("#d8d4cc", "#c8c4bc", "#e4e0d8"), pijar=False, lembut=True, garis_asap=False)
            for o in obs or []: tampak_shot(o, [n_])
    if "14a" in RANGE:
        c_ = cam("14a", (bx, by, bz), (-300, 200, 0), 24, keys_tgt=[(1.0, (100, -100, 0))], goyang=0.0008)[0]; c_.data.clip_end = 60000
        tampak_shot(dahan("dahan_14a", c_, True), ["14a"])

    # ---------------------------------------------------------------- JALAN 9i pagi (14b–14g)
    SX, SY = 180.0, -200.0
    jl = empty("jalan_pagi", (0, 0, 0), dalam)
    tiang_m = mat("bambu", "#a89a5a", rough=0.6)
    for x in (SX + 94, SX + 100):
        rod(f"tiang_jemur{x}", (x, SY + 6.3, 0), (x, SY + 6.3, 2.0), 0.03, tiang_m, parent=jl)
    rod("galah_jemur", (SX + 94, SY + 6.3, 1.95), (SX + 100, SY + 6.3, 1.95), 0.025, tiang_m, parent=jl)
    kain = [mat_textured(f"jemuran{k}", c, c2, "cloth", 8, rough=0.9) for k, (c, c2) in enumerate((("#e8e4d8", "#d8d4c8"), ("#4a5a7a", "#3a4a6a"), ("#c8b48a", "#b8a47a")))]
    for k in range(5):
        bidang(f"jemuran{k}", 0.9, rr.uniform(0.7, 1.1), (SX + 94.7 + k * 1.15, SY + 6.3, 1.45), kain[k % 3], rot=(0, 0, math.pi), parent=jl)
    IB = T("IbuJemur", (SX + 97.5, SY + 5.6, 0), math.pi, kulit="#d6ae86", baju="#d8d0bc", celana="#3a4050", rambut="#1a1410")
    IB["root"].parent = jl
    sirene = empty("sirene", (SX + 122, SY + 13, 5.7), jl)
    rod("sirene_tiang", (0, 0, 0), (0, 0, 4.0), 0.12, mat("besi_sirene", "#4a4a48", metal=0.6, rough=0.5), parent=sirene)
    for k in range(4):
        G(cyl(f"sirene_corong{k}", 0.15, 0.9, (0.45 * math.cos(k * math.pi / 2), 0.45 * math.sin(k * math.pi / 2), 4.1), mat("besi_sirene", "#4a4a48", metal=0.6, rough=0.5),
              r2=0.38, rot=(0, math.pi / 2, k * math.pi / 2), parent=sirene, seg=16), 0.01)
    cyl("sirene_atap", 0.5, 0.2, (0, 0, 4.55), mat("besi_sirene", "#4a4a48", metal=0.6, rough=0.5), parent=sirene)
    sp_ = empty("pengeras", (SX + 104, SY - 5.9, 6.3), jl)
    G(cyl("pengeras_corong", 0.12, 0.7, (0, 0.35, 0), mat("pengeras_m", "#2e3230", metal=0.5, rough=0.5), r2=0.4, rot=(-math.pi / 2, 0, 0), parent=sp_, seg=20), 0.01)
    # warga & pelajar berjalan sepanjang 14b–14g
    a0 = RANGE["14b"][0] if "14b" in RANGE else 0
    W = []
    for k in range(8):
        sy = rr.choice((-1, 1)); y0 = SY + sy * rr.uniform(2.0, 4.4); x0 = SX + rr.uniform(50, 150); arah = rr.choice((-1, 1))
        if k < 3:
            P = _pelajar(f"PelajarJalan{k}", (x0, y0, 0), 0.0)
        else:
            P = T(f"WargaPagi{k}", (x0, y0, 0), 0.0, kulit="#d6ae86", baju=rr.choice(("#e8e4d8", "#5a5a4a", "#7a6a52", "#4a5a6a")),
                  celana=rr.choice(("#3a4050", "#5a5246")), rambut="#1a1410", topi="straw" if rr.random() < 0.3 else None)
        P["root"].parent = jl
        if "14b" in RANGE:
            PK.rute(P, a0 + rr.randint(0, 30), [(x0, y0, 0), (x0 + arah * 55, y0, 0)], kec=rr.uniform(0.7, 1.0))
        W.append(P)
    if "14b" in RANGE:
        a, b = _rg("14b")
        for f in range(a, b, 30):
            pose(IB, f, dur=14, shL=(0, 2.7, 0), shR=(0, -2.7, 0), elL=0.4, elR=0.4); pose(IB, f + 15, dur=14, shL=(-0.6, 1.2, 0), shR=(-0.6, -1.2, 0), elL=0.8, elR=0.8)
        tr_ = bpy.data.objects.get("trem")
        if tr_: kunci(tr_, "location", [(a - 1, (SX - 30, SY, 0.08)), (b + 10, (SX + 70, SY, 0.08))], interp="LINEAR")
        cam("14b", (SX + 82, SY - 5.6, 1.5), (SX + 98, SY + 4, 1.6), 32, keys_loc=[(1.0, (SX + 86, SY - 5.6, 1.5))], keys_tgt=[(1.0, (SX + 104, SY + 4, 1.7))], goyang=0.0015)
    # pesawat cuaca tinggi di langit (14c, 14f)
    pc = B.b29("pesawat_cuaca", (SX + 200, SY + 900, 3000), math.pi / 2 + 0.3, s=1.0)
    tampak_shot(pc["root"], _ada("14c", "14f"))
    kilat = sphere("kilau_pesawat", 3.0, (0, 0, 1.6), mat("kilau_p", "#000000", emit="#ffffff", strength=40), parent=pc["root"], seg=8)
    if "14c" in RANGE:
        a, b = _rg("14c")
        kunci(pc["root"], "location", [(a, (SX - 400, SY + 700, 3000)), (b, (SX + 100, SY + 900, 3000))], interp="LINEAR")
        for P in W + [IB]:
            lihat(P, a + 50 + rr.randint(0, 20), pitch=-0.7, dur=12)
            lihat(P, b + 2, pitch=0.0, dur=1)
        cam("14c", (SX + 112, SY - 1.5, 1.3), (SX + 122, SY + 13, 8.5), 35, keys_tgt=[(0.35, (SX + 122, SY + 13, 9.5)), (1.0, (SX - 100, SY + 800, 2900))],
            keys_lens=[(0.35, 35), (1.0, 50)], goyang=0.0015)
    if "14e" in RANGE:
        a, b = _rg("14e")
        pd = bpy.data.objects.get("Pedagang1")
        cam("14e", (SX + 64, SY + 6.2, 1.05), (SX + 75, SY - 2.0, 1.3), 35, keys_loc=[(1.0, (SX + 67, SY + 6.1, 1.05))], keys_tgt=[(1.0, (SX + 82, SY - 2.0, 1.3))],
            goyang=0.0015)
    if "14f" in RANGE:
        a, b = _rg("14f")
        kunci(pc["root"], "location", [(a, (SX - 250, SY + 1300, 3200)), (b, (SX + 500, SY + 1500, 3200))], interp="LINEAR")
        cam("14f", (SX + 88, SY + 2.6, 1.2), (0, 0, 0), 50, target_parent=pc["root"], goyang=0.0015)
    if "14g" in RANGE:
        cam("14g", (SX + 100.5, SY - 2.0, 1.1), (SX + 104, SY - 5.9, 6.3), 40, goyang=0.0012)

    # ---------------------------------------------------------------- JALAN PELAJAR (sekat api) di (PX, PY)
    Z.tanah("tanah_pelajar", (400, 400), loc=(PX, PY, 0), aid="Ground054", tint="#8a7c64", kuat=0.75, skala=0.3)
    jp = empty("jalan_pelajar", (PX, PY, 0))
    for side in (-1, 1):
        for baris, off in ((0, 7.0), (1, 22.0)):
            x = -110.0; k = 0
            while x < 110:
                w = 7.0
                kosong = side == 1 and baris == 0 and -40 < x < 34
                if not kosong and not (side == 1 and baris == 0 and 34 <= x < 41):
                    _rumah(f"rp{side}{baris}_{k}", (PX + x + w / 2, PY + side * (off + 3.25), 0), 0 if side < 0 else math.pi, kayu, atap, rr)
                x += w + rr.uniform(0.2, 0.6); k += 1
    papan = mat_textured("papan_bongkar", "#8a6a48", "#6a4e34", "planks", 1.5)
    for k in range(9):                                                 # tumpukan papan & genteng di lahan kosong
        cx, cy = PX + rr.uniform(-36, 30), PY + rr.uniform(9, 14)
        for j in range(rr.randint(4, 8)):
            box(f"papan_tumpuk{k}_{j}", (rr.uniform(2.5, 4.0), 0.25, 0.04), (cx + rr.uniform(-0.3, 0.3), cy + rr.uniform(-0.4, 0.4), 0.03 + j * 0.05),
                papan, rot=(0, 0, rr.uniform(-0.3, 0.3)), bevel=0.005)
    # rumah yang sedang dirobohkan: dinding depan berengsel di bawah, rebah ke jalan
    rb = _rumah("rumah_roboh", (PX + 37.5, PY + 10.25, 0), math.pi, kayu, atap, random.Random(3))
    dind = empty("dinding_roboh", (PX + 37.5, PY + 6.95, 0))
    box("dinding_roboh_o", (6.6, 0.12, 3.0), (0, 0, 1.5), kayu, parent=dind, bevel=0.02)
    for k in range(3): rod(f"rangka_dr{k}", (-3 + k * 3, -0.08, 0), (-3 + k * 3, -0.08, 3.0), 0.06, mat("kayu_tiang", "#4a3a2a"), parent=dind)
    akar = empty("akar_tali", (0, -0.1, 2.8), dind)
    S = []
    for k in range(6):
        x = PX + 35.5 + (k % 3) * 2.0; y = PY + 1.5 - (k // 3) * 1.4
        P = _pelajar(f"Pelajar{k}", (x, y, 0), 0.0, putri=k == 4)
        S.append(P)
    tali = []
    for k, P in enumerate(S[:3]):
        tali.append(_tali(f"tali{k}", (0, 0, 0), P["handR"], parent=akar))
    tumpuk = empty("debu_robohan", (PX + 37.5, PY + 4, 0))
    if "14h" in RANGE:
        a, b = _rg("14h")
        fj = a + 50
        for P in S:
            pose(P, a - 1, dur=1, overshoot=0, shR=(-1.35, 0.1, 0), elR=0.25, shL=(-1.35, -0.1, 0), elL=0.25, spine=(-0.25, 0, 0))
            for f in range(a, fj, 14):
                pose(P, f, dur=7, overshoot=0, spine=(-0.35, 0, 0)); pose(P, f + 7, dur=7, overshoot=0, spine=(-0.2, 0, 0))
        kunci(dind, "rotation_euler", [(a, (0, 0, 0)), (fj - 10, (0.12, 0, 0)), (fj + 12, (1.5, 0, 0))])
        for fc in dind.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "QUAD"; kp.easing = "EASE_IN"
        for k, P in enumerate(S):
            kunci(P["root"], "location", [(fj, tuple(P["root"].location)), (fj + 20, tuple(P["root"].location + Vector((0, -0.8, 0))))])
        obs = PK.asap_terus("debu_robohan_a", (PX + 37.5, PY + 4.5, 0.3), fj + 10, b + 5, tiap=3, skala=0.7, seed=5, naik=1.0, lebar=3.0,
                            warna=("#b8a888", "#a89878", "#c8b898"), pijar=False, lembut=True, garis_asap=False)
        for o in obs or []: tampak_shot(o, _ada("14h"))
        cam("14h", (PX + 16, PY - 2.5, 1.7), (PX + 37, PY + 4, 1.6), 28, keys_loc=[(1.0, (PX + 21, PY - 2.0, 1.7))], goyang=0.0015)
    if "14i" in RANGE:
        cam("14i", (PX + 5, PY + 2, 85), (PX + 5, PY + 2.1, 0), 28, goyang=0.0006)
    if "14j" in RANGE:
        a, b = _rg("14j")
        for P in S:
            for f in range(a, b, 16):
                pose(P, f, dur=8, overshoot=0, spine=(-0.4, 0, 0)); pose(P, f + 8, dur=8, overshoot=0, spine=(-0.2, 0, 0))
        fk = empty("fokus_tali", (PX + 35.5, PY + 0.9, 1.0))
        cam("14j", (PX + 31.6, PY + 0.9, 1.15), (PX + 35.6, PY + 0.9, 1.0), 50, keys_loc=[(1.0, (PX + 31.8, PY + 0.9, 1.15))], dof=(fk, 2.8), goyang=0.0015)
    # sesudahnya (18b api menjalar · 18c tali & topi tergeletak)
    for P in S: tampak_shot(P["root"], _ada("14h", "14i", "14j"))
    for t_ in tali: tampak_shot(t_, _ada("14h", "14i", "14j"))
    if "18b" in RANGE:
        a, b = _rg("18b")
        for k in range(8):
            x = PX - 60 + k * 9.0
            PK.api_sisa(f"api_rumah{k}", (x, PY - 10.0, 1.0), a - 80 + k * 12, b + 5, n=10, skala=2.2, seed=k, lebar=(1.6, 1.2), lampu_kuat=900)
            obs = PK.asap_terus(f"asap_rumah{k}", (x, PY - 10.0, 4.0), a - 120, b + 5, tiap=4, skala=2.5, seed=k + 40, naik=4, lebar=1.2,
                                warna=asap_hitam, pijar=False, lembut=True, garis_asap=False)
            for o in obs or []: tampak_shot(o, ["18b"])
        cam("18b", (PX - 72, PY + 3, 1.7), (PX - 50, PY - 9, 3.0), 28, keys_tgt=[(1.0, (PX - 28, PY - 9, 3.0))], goyang=0.0015)
    if "18c" in RANGE:
        tg = rod("tali_tergeletak", (PX + 35, PY + 0.8, 0.02), (PX + 37.6, PY + 3.5, 0.02), 0.014, mat("tali_rami", "#b8a27a", rough=0.9))
        tp = empty("topi_tergeletak", (PX + 34.6, PY + 0.2, 0.06)); tp.rotation_euler = (0.25, 0, 0.6)
        cyl("topi_sekolah", 0.13, 0.08, (0, 0, 0), mat("topi_sekolah_m", "#1c1c22", rough=0.6), parent=tp, seg=20)
        box("topi_pet", (0.16, 0.08, 0.01), (0, -0.15, -0.03), mat("topi_sekolah_m", "#1c1c22", rough=0.6), parent=tp, bevel=0.004)
        for o in (tg, tp): tampak_shot(o, ["18c"])
        kb = kabut("debu_pelajar", (160, 160, 30), (PX, PY, 15), kepadatan=0.025, warna="#a8865e", anis=0.4); tampak_shot(kb, ["18c"])
        fk = empty("fokus_topi", (PX + 34.6, PY + 0.2, 0.06))
        cam("18c", (PX + 32.4, PY - 1.4, 0.45), (PX + 35.2, PY + 0.9, 0.1), 40, keys_loc=[(1.0, (PX + 33.0, PY - 1.0, 0.42))], dof=(fk, 2.8), goyang=0.0012)

    # ---------------------------------------------------------------- LEDAKAN dari bukit (16h) & grafis Monas (16i) & kota (16j, 16l)
    if "16h" in RANGE:
        a, b = _rg("16h")
        f0 = a + 12
        bola, Lb = J.bola_api("bola_api", (HY[0], HY[1], 600), f0, r1=230, naik=200, lama=150, seed=4)
        tampak(bola, b + 1, False)
        for o in bola.children_recursive: tampak(o, b + 1, False)
        kunci(Lb.data, "energy", [(b + 1, 0)])
        cincin = empty("gelombang_debu", (HY[0], HY[1], 5))
        md = mat("debu_gelombang", "#b8a080", rough=1.0)
        for k in range(70):
            a_ = k / 70 * 2 * math.pi
            o = sphere(f"gd{k}", rr.uniform(0.05, 0.08), (math.cos(a_), math.sin(a_), 0), md, scale=(1, 1, 0.6), seg=12, parent=cincin)
            o.visible_shadow = False
        kunci(cincin, "scale", [(f0, (1, 1, 1)), (f0 + 3, (300, 300, 300)), (b, (1800, 1800, 900))])
        tampak(cincin, 1, False); tampak(cincin, f0 + 3, True); tampak(cincin, b + 1, False)
        c16 = cam("16h", (bx, by, bz), (HY[0], HY[1], 420), 24, goyang=0.001)[0]
        c16.data.clip_end = 60000; tampak_shot(dahan("dahan_16h", c16, True), ["16h"])
        getar(c16, f0 + 2, kuat=0.03, lama=20)
    if "16i" in RANGE:
        gf = empty("grafis_monas", (HY[0], HY[1], 0))
        putih = mat("grafis_putih", "#f2efe6", emit="#f2efe6", strength=1.2, rough=0.6)
        emas = mat("grafis_emas", "#d8b04a", emit="#d8b04a", strength=1.5, rough=0.4)
        rod("garis_600", (0, 0, 0), (0, 0, 600), 2.0, putih, parent=gf)
        sphere("titik_ledak", 12, (0, 0, 600), mat("titik_ledak_m", "#000000", emit="#ffe8b0", strength=25), parent=gf)
        for z in (0, 600): box(f"tanda_{z}", (40, 4, 2), (0, 0, z), putih, parent=gf, bevel=0)
        H = 132.0
        for k in range(5):
            mn = empty(f"monas{k}", (140, 0, k * H), gf)
            box(f"monas{k}_alas", (46, 46, 8), (0, 0, 4), putih, parent=mn, bevel=0.5)
            cyl(f"monas{k}_cawan", 24, 9, (0, 0, 12.5), putih, r2=40, parent=mn, seg=4, bevel=0.3).rotation_euler.z = math.pi / 4
            pj = 100 if k < 4 else 49
            cyl(f"monas{k}_tugu", 5.5, pj, (0, 0, 17 + pj / 2), putih, r2=3.8 if k < 4 else 4.7, parent=mn, seg=4, bevel=0.2).rotation_euler.z = math.pi / 4
            if k < 4:
                cyl(f"monas{k}_lidah", 4.5, 4, (0, 0, 119), emas, parent=mn, seg=12)
                sphere(f"monas{k}_api", 6, (0, 0, 126), emas, scale=(1, 1, 1.6), parent=mn, seg=14)
        tampak_shot(gf, ["16i"])
        cam("16i", (HY[0] + 950, HY[1] - 1050, 80), (HY[0] + 70, HY[1], 120), 35, keys_loc=[(1.0, (HY[0] + 900, HY[1] - 1000, 420))],
            keys_tgt=[(1.0, (HY[0] + 70, HY[1], 420))], goyang=0.0008)
    if "16j" in RANGE:
        cam("16j", (bx, by, bz), (HY[0] + 150, HY[1] - 200, 150), 35, goyang=0.0008)[0].data.clip_end = 60000
    if "16l" in RANGE:
        cam("16l", (HY[0] + 250, HY[1] - 1400, 1100), (HY[0], HY[1], 0), 24, keys_loc=[(1.0, (HY[0] + 380, HY[1] - 2100, 1650))], goyang=0.0008)[0].data.clip_end = 60000
    if "18a" in RANGE:
        sd = sphere("surya_redup", 90, (-740, -1500, 820), mat("surya_redup_m", "#000000", emit="#ff8a3a", strength=30), seg=24)
        sd.visible_shadow = False; tampak_shot(sd, ["18a"])
        c_ = cam("18a", (bx, by, bz), (-400, 0, 200), 24, keys_tgt=[(1.0, (-150, -250, 200))], goyang=0.0008)[0]; c_.data.clip_end = 60000
        pass                                                            # dahan hangus 18a dibuang (terlihat seperti tongkat melayang)

    # ---------------------------------------------------------------- CLOSE-UP di (QX, QY): genteng meleleh (16k), hujan hitam (18d, 18e)
    if "16k" in RANGE:
        a, b = _rg("16k")
        gt = empty("genteng_leleh", (QX, QY, 0.9)); gt.rotation_euler.x = 0.41      # atap miring, +Y naik
        mg = mat("genteng_panas", "#3a3e46", rough=0.28, spec=0.8)
        box("atap_dasar16k", (2.8, 2.2, 0.04), (0, 0.9, -0.03), mat("atap_dasar_m", "#24262a", rough=0.6), parent=gt, bevel=0)
        for i in range(11):                                             # kawara: lajur cembung, tiap keping 0,3 m bertumpuk
            for j in range(7):
                o = cyl(f"gtg{i}_{j}", 0.125, 0.31, (i * 0.25 - 1.25, j * 0.3 + 0.15, 0.01 + 0.012 * (j % 2)), mg, rot=(math.pi / 2, 0, 0), seg=20, bevel=0.008, parent=gt)
                o.scale = (1, 1, 0.55)
        mb = mat("buih_leleh", "#2a1e18", rough=0.15, spec=0.9, emit="#ff7a2a", strength=1.2)
        for k in range(30):
            p = (rr.uniform(-1.2, 1.2), rr.uniform(0.05, 2.0), 0.09)
            o = sphere(f"buih{k}", rr.uniform(0.012, 0.03), p, mb, seg=12, parent=gt)
            f_ = a + rr.randint(0, b - a - 20)
            kunci(o, "scale", [(f_, (0.1,) * 3), (f_ + 12, (1.2,) * 3), (f_ + 16, (0.2,) * 3)])
        tanah_p = box("tanah_berpendar", (8, 8, 0.1), (QX, QY - 2, 0), mat("tanah_pijar", "#2a1a10", emit="#ff6a20", strength=0.8, rough=0.9), bevel=0)
        tampak_shot(tanah_p, [])
        l_ = lampu("panas_16k", "AREA", 45, "#ff9a50", (QX, QY - 1.5, 3), ukuran=3); arahkan(l_, (QX, QY + 0.5, 1)); per_shot(l_.data, "energy", {"16k": 45}, 0)
        cam("16k", (QX + 1.2, QY - 2.3, 1.75), (QX - 0.1, QY + 0.7, 1.25), 40, keys_loc=[(1.0, (QX + 1.0, QY - 2.0, 1.65))], goyang=0.0012)
    if "18d" in RANGE or "18e" in RANGE:
        Z.tanah("tanah_hujan", (20, 20), loc=(QX + 30, QY, 0), aid="Ground054", tint="#4a443e", kuat=0.8, skala=0.5)
        lh = lampu("langit_hujan", "AREA", 60, "#9aa0aa", (QX + 30, QY + 1, 3), ukuran=4); arahkan(lh, (QX + 30, QY + 1, 0))
        per_shot(lh.data, "energy", {n: 60 for n in _ada("18d", "18e")}, 0)
        gen = cyl("genangan", 0.9, 0.01, (QX + 30, QY, 0.012), mat("genangan_m", "#141618", rough=0.03, spec=1.0), seg=40, bevel=0)
        tetes_m = mat("tetes_hitam", "#141414", rough=0.1, spec=0.9)
        cincin_m = mat("riak", "#3a3c40", rough=0.1, spec=0.9)
        if "18d" in RANGE:
            a, b = _rg("18d")
            for k in range(14):
                f_ = a + rr.randint(0, b - a - 6); x, y = QX + 30 + rr.uniform(-0.5, 0.5), QY + rr.uniform(-0.4, 0.4)
                o = sphere(f"tetes{k}", 0.012, (x, y, 1.2), tetes_m, scale=(1, 1, 2.6), seg=10)
                kunci(o, "location", [(f_ - 8, (x, y, 1.3)), (f_, (x, y, 0.02))], interp="LINEAR")
                tampak(o, 1, False); tampak(o, f_ - 8, True); tampak(o, f_ + 1, False)
                r_ = torus(f"riak{k}", 1.0, 0.004, (x, y, 0.015), cincin_m, seg=24)
                kunci(r_, "scale", [(f_, (0.01, 0.01, 1)), (f_ + 25, (0.12, 0.12, 1))], interp="LINEAR")
                tampak(r_, 1, False); tampak(r_, f_, True); tampak(r_, f_ + 26, False)
            cam("18d", (QX + 30.9, QY - 1.3, 0.35), (QX + 30, QY, 0.05), 60, goyang=0.001)
        if "18e" in RANGE:
            a, b = _rg("18e")
            lg = empty("lengan_putih", (QX + 32, QY + 2, 0.9))
            cyl("lengan_baju", 0.07, 0.6, (0, 0, 0), mat("baju_putih", "#ecebe6", rough=0.9), rot=(0, math.pi / 2, 0), parent=lg, seg=24)
            sphere("tangan_lengan", 0.06, (0.34, 0, 0), mat("kulit_lengan", "#d2a27a", rough=0.55), scale=(1.2, 1, 0.7), parent=lg, seg=16)
            noda = mat("noda_kelabu", "#5a5a5c", rough=0.95)
            for k in range(6):
                f_ = a + 6 + k * 9; x = rr.uniform(-0.22, 0.18); ang = rr.uniform(0.6, 1.2)
                o = sphere(f"tetes_l{k}", 0.008, (QX + 32 + x, QY + 2, 1.6), tetes_m, scale=(1, 1, 2.4), seg=10)
                zt = 0.9 + 0.07 * math.sin(ang)
                kunci(o, "location", [(f_ - 8, (QX + 32 + x, QY + 2 - 0.07 * math.cos(ang) * 0.2, 1.5)), (f_, (QX + 32 + x, QY + 2 - 0.07 * math.cos(ang) * 0.2, zt))], interp="LINEAR")
                tampak(o, 1, False); tampak(o, f_ - 8, True); tampak(o, f_ + 1, False)
                nd = cyl(f"noda{k}", 0.018, 0.002, (x, -0.07 * math.cos(ang) * 0.2, 0.0715 * 1.0), noda, parent=lg, seg=16, bevel=0)
                nd.location = (x, -0.0715 * math.cos(ang), 0.0715 * math.sin(ang)); nd.rotation_euler = (-(math.pi / 2 - ang), 0, 0)
                kunci(nd, "scale", [(f_, (0.2, 0.2, 1)), (f_ + 10, (1.0 + 0.3 * rr.random(), 1.0, 1))])
                tampak(nd, 1, False); tampak(nd, f_, True)
            cam("18e", (QX + 32.05, QY + 1.55, 1.2), (QX + 32.0, QY + 2, 0.93), 60, goyang=0.001)
        tampak_shot(gen, _ada("18d"))
    if "18f" in RANGE:
        a, b = _rg("18f")
        cl = (HY[0] + 800, HY[1] - 1600, 500)
        hj = empty("hujan_18f", (0, 0, 0))
        dv = (Vector(HY + (0,)) - Vector(cl)).normalized()
        mh = mat("hujan_hitam", "#5a5a60", rough=0.3, spec=0.6)
        for k in range(700):
            d = rr.uniform(6, 120); p = Vector(cl) + dv * d + Vector((rr.uniform(-1, 1) * d * 0.5, 0, rr.uniform(-1, 1) * d * 0.4)).normalized() * 0 + \
                Vector((rr.uniform(-0.45, 0.45) * d, rr.uniform(-0.2, 0.2) * d, rr.uniform(-0.35, 0.35) * d))
            o = cyl(f"tetes_h{k}", 0.012 + d * 0.0003, 1.2 + d * 0.01, tuple(p), mh, seg=6, bevel=0, parent=hj); o.visible_shadow = False
        kunci(hj, "location", [(a, (0, 0, 30)), (b, (0, 0, 30 - 9.0 * (b - a) / 30))], interp="LINEAR")
        tampak_shot(hj, ["18f"])
        cam("18f", cl, (HY[0], HY[1], 0), 24, goyang=0.0008)[0].data.clip_end = 60000
