"""Set E — kapal uap Loudon (eksterior + geladak) dan varian Norham Castle (16c). Satuan meter, ruang lokal kapal:
haluan +X, geladak z = DK (2,06), atap rumah geladak = anjungan terbuka (kemudi, meja peta, buku kapal) z = RZ (4,70).
Darat selalu di −Y (Anyer: dermaga di sisi kanan kapal; Telukbetung: kota ±330 m); arah Krakatau di +Y.

Kapal diam di titik asal (kecuali 4c berlayar, 7f berangkat, 14d berbalik). Yang berganti per shot (umum.per_shot):
suasana (langit, matahari, laut, eksposur), darat yang tampak, ombak, goyang kapal, lentera, tokoh yang hadir.
Dasar: uji 3D v2 (uji-3d/adegan_loudon.py) yang disetujui pemilik — tokoh rig v2, hujan lumpur, jangkar, petir.
Tokoh orang nyata dari sumber (Lindemann, mualim satu, awak, penumpang; research.md); wajah generik, bukan potret.
Tulisan buku kapal = tekstur/buku_kapal.png (kutipan catatan Lindemann, klaim 25), muncul di ujung pena saat menulis.
"""
import math, random, bmesh
import bpy
from mathutils import Vector, Matrix, Euler, Quaternion
from umum import *
import umum as U
import pustaka as PU
import tokoh as TK

SELESAI = dict(lebar_pandang=40, bloom_kuat=0.45, bloom_ambang=1.1)
R = random.Random(5)
SH = SET_SHOTS
DK, RZ, PZ = 2.06, 4.70, 1.745            # geladak, atap rumah geladak, dermaga Anyer
VX, VY = -300.0, 1800.0                    # Krakatau (selalu ke arah +Y)
OBJ, VIS, IKLOG = {}, [], []
TKH = {}                                   # tokoh: kunci → rig
HADIR = {}                                 # kunci tokoh → set shot (tokoh hanya dirender di shot tempat dia diatur)


def fr(n, u):
    a, b, _ = RANGE[n]
    return a + int(round((b - a) * u))


def antara(n0, n1):
    return SH[SH.index(n0):SH.index(n1) + 1]


def shot_di(f):
    for n in SH:
        if RANGE[n][0] <= f <= RANGE[n][1]: return n
    return SH[0]


def hadap(dari, ke):
    """rotz tokoh agar menghadap titik `ke` (tokoh menghadap −Y lokal)."""
    return math.atan2(ke[0] - dari[0], -(ke[1] - dari[1]))


def _wrap(a):
    return (a + math.pi) % (2 * math.pi) - math.pi


# ---------------------------------------------------------------- suasana per shot
def _s(langit, sun, laut, ev=0.0, lentera=0.0, jendela=0.0, kota=0.0, gunung=0.0, ombak=0.5, goyang=0.4):
    return dict(langit=langit, sun=sun, laut=laut, ev=ev, lentera=lentera, jendela=jendela, kota=kota, gunung=gunung,
                ombak=ombak, goyang=goyang)

#            langit (bawah, tengah, atas, kuat)       matahari (energi, warna, elevasi°, azimut° dari +X)   laut
SIANG = _s(("#efe2c2", "#a6cbe6", "#5b93cc", 1.1), (4.0, "#fff3e0", 50, -70), "#1f6276", ombak=0.45, goyang=0.3)
SENJA = _s(("#ff9a5a", "#a8686a", "#33304a", 0.95), (2.0, "#ff9a5a", 5, 0), "#2c3040", ev=0.3, lentera=1, jendela=6, kota=8,
           gunung=0.5, goyang=0.5)
MALAM = _s(("#6a5a5e", "#3a4462", "#1c2438", 1.0), (1.2, "#9fb4e0", 50, 250), "#141e2c", ev=0.8, lentera=1, jendela=6, kota=5,
           gunung=0.9, goyang=0.6)
PAGI = _s(("#c4b4a4", "#8e949c", "#5a6470", 0.95), (1.7, "#e8d8c4", 12, 180), "#2f4a54", ev=0.15, ombak=0.9, goyang=0.9)
NORHAM = _s(("#a89482", "#76685e", "#463e3a", 0.9), (1.5, "#e8bc90", 30, 160), "#2c3a3e", ev=0.2, ombak=0.8, goyang=0.7)
ABU = _s(("#8a7a6a", "#5e544a", "#38322c", 0.85), (0.9, "#c8a888", 40, 170), "#262c2c", ev=0.45, ombak=0.8, goyang=0.8)
GELAP = _s(("#4a4038", "#2c2a2c", "#18171a", 0.9), (0.8, "#9aa6c0", 50, 230), "#121616", ev=0.9, lentera=1, jendela=4,
           ombak=1.0, goyang=1.0)
PAGI2 = _s(("#e8d8be", "#c4beb4", "#9a9ea4", 1.05), (2.8, "#ffe2c0", 18, 180), "#3a5660", ev=0.05, ombak=0.45, goyang=0.4)

SUASANA = {"4c": dict(SIANG, sun=(4.0, "#fff3e0", 50, 60), goyang=0.7)}
for _n in ("7a", "7b", "7c", "7d", "7f"): SUASANA[_n] = dict(SIANG)
SUASANA["7e"] = dict(SIANG, ombak=1.0, goyang=1.0)
SUASANA["10a"] = dict(SENJA); SUASANA["10b"] = dict(SENJA)
SUASANA["10c"] = dict(SENJA, langit=("#b0583e", "#6a3c3c", "#26202e", 0.9), sun=(1.3, "#ff8a50", 3, 0), gunung=1.6)
for _n in ("11a", "11c", "12a"): SUASANA[_n] = dict(MALAM)
for _n in ("14a", "14c", "14d"): SUASANA[_n] = dict(PAGI)
SUASANA["14c"]["goyang"] = 1.4
SUASANA["16c"] = dict(NORHAM)
SUASANA["23a"] = dict(ABU)
SUASANA["23b"] = dict(GELAP, lentera=0)            # lentera dinyalakan satu per satu di dalam shot
SUASANA["23c"] = dict(GELAP, goyang=1.2)
for _n in ("24a", "24b", "25a", "25b"): SUASANA[_n] = dict(GELAP, langit=("#6a5c50", "#34302e", "#18171a", 0.95), ombak=2.2, goyang=1.6)
SUASANA["25b"]["ombak"] = 0.8                         # ombak 2,2 naik melewati geladak & menutupi kamera di awal 25b (QA)
for _n in ("26a", "26b", "26c", "26d"): SUASANA[_n] = dict(GELAP, ombak=1.3, goyang=1.3)
SUASANA["34a"] = dict(PAGI2); SUASANA["34b"] = dict(PAGI2)
assert set(SH) <= set(SUASANA), set(SH) - set(SUASANA)    # SUASANA boleh memuat shot dibuang (storyboard v2)


def atur_suasana():
    L = Langit(*SUASANA[SH[0]]["langit"]); OBJ["langit"] = L
    L.atur({n: v["langit"] for n, v in SUASANA.items()})
    sun = matahari("matahari", 3.0, "#ffffff", (0, 0, 0), sudut=0.03); OBJ["sun"] = sun
    per_shot(sun.data, "energy", {n: v["sun"][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v["sun"][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v["sun"][2]), 0, math.radians(v["sun"][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v["ev"] for n, v in SUASANA.items()})
    fl = matahari("kilat", 0.0, "#dfe8ff", (math.radians(25), 0, math.radians(150)), sudut=0.05); OBJ["kilat"] = fl
    per_shot(fl, "rotation_euler", lambda n: (math.radians(50), 0, math.radians(120)) if n == "26d" else (math.radians(25), 0, math.radians(150)))
    go = matahari("cahaya_gunung", 0.0, "#ff8a4a", (0, 0, 0)); go.rotation_mode = "QUATERNION"
    go.rotation_quaternion = Vector((0.15, -0.95, -0.3)).to_track_quat("-Z", "Y")
    per_shot(go.data, "energy", {n: v["gunung"] for n, v in SUASANA.items()})


def kilat(f, e=14.0, kuat=2.6):
    """Kilat: matahari putih sesaat + langit menyala (relatif ke kuat langit shot itu)."""
    fl = OBJ["kilat"]; bg = OBJ["langit"].bg.inputs["Strength"]
    base = SUASANA[shot_di(f)]["langit"][3]
    for f_, v in ((f - 1, 0.0), (f, e), (f + 2, e * 0.15), (f + 3, e * 0.7), (f + 7, 0.0)):
        fl.data.energy = v; fl.data.keyframe_insert("energy", frame=f_)
    for f_, v in ((f - 1, base), (f, base * kuat), (f + 2, base * 1.2), (f + 3, base * kuat * 0.8), (f + 7, base)):
        bg.default_value = v; bg.keyframe_insert("default_value", frame=f_)


def isi(n, loc, ke, energi=260.0, ukuran=3.0, warna="#ffc590", parent=None):
    """Cahaya isi (pantulan lentera/langit) khusus satu shot, menempel di kapal."""
    l = lampu(f"isi_{n}", "AREA", 0.0, warna, loc, ukuran=ukuran, parent=OBJ["kapal"] if parent is None else parent)
    arahkan(l, ke)
    per_shot(l.data, "energy", lambda s: energi if s == n else 0.0)
    return l


def kunci_shot(ob, path, tabel, bawaan):
    """Nilai per shot dengan gerak di dalam shot: tabel = {shot: [(u, nilai), ...]}; key terakhir tiap shot CONSTANT
    (potongan berikutnya meloncat, tidak meluncur di antara shot)."""
    for n in SH:
        keys = tabel.get(n, [(0.0, bawaan)])
        last = None
        for u, v in keys:
            setattr(ob, path, v); ob.keyframe_insert(path, frame=fr(n, u)); last = fr(n, u)
        if keys[-1][0] < 1.0:
            ob.keyframe_insert(path, frame=RANGE[n][1]); last = RANGE[n][1]
        U._konstan(ob, path, {last})


# ---------------------------------------------------------------- penampil (urutan: umum dulu, khusus menimpa)
def tampil(ob, shots):
    VIS.append((ob, list(shots)))


KECUALI = set()                            # objek ber-hide_render sendiri (petir): tak ikut penampil induk


def terapkan_tampil():
    for ob, shots in VIS:
        if ob is None: continue
        shots = set(shots)
        for o in [ob] + list(ob.children_recursive):
            if o in KECUALI or any(p in KECUALI for p in _induk(o)): continue
            per_shot(o, "hide_render", lambda n: n not in shots)


def _induk(o):
    while o.parent is not None:
        o = o.parent; yield o


# ---------------------------------------------------------------- FK/IK lengan rig v2 (ruang induk root tokoh)
def _ev(ob, path, n, f):
    ad = ob.animation_data
    cur = list(getattr(ob, path))
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == path and fc.array_index < n:
                cur[fc.array_index] = fc.evaluate(f)
    return cur


def m_lokal(ob, f):
    loc = _ev(ob, "location", 3, f); sc = _ev(ob, "scale", 3, f)
    if ob.rotation_mode == "QUATERNION":
        rot = Quaternion(_ev(ob, "rotation_quaternion", 4, f))
    else:
        rot = Euler(_ev(ob, "rotation_euler", 3, f), ob.rotation_mode)
    return ob.matrix_parent_inverse @ Matrix.LocRotScale(Vector(loc), rot, Vector(sc))


def m_rantai(ob, f, sampai):
    m = Matrix.Identity(4); o = ob
    while o is not None and o != sampai:
        m = m_lokal(o, f) @ m; o = o.parent
    return m


def titik_kepala(Pp, lokal, f):
    return m_rantai(Pp["head"], f, Pp["root"].parent) @ Vector(lokal)


def fk(Pp, sisi, prm, f, titik, ms=None, tangan=(0, 0, 0)):
    x, ab, el = prm; sx = -1 if sisi == "L" else 1
    ms = ms or m_rantai(Pp["spine"], f, Pp["root"].parent)
    sh = Pp["sh" + sisi]
    m = (ms @ Matrix.Translation(sh.location) @ Euler((x, -sx * ab, 0.0)).to_matrix().to_4x4() @ Matrix.Translation(Pp["el" + sisi].location)
         @ Euler((-el, 0, 0)).to_matrix().to_4x4() @ Matrix.Translation(Pp["hand" + sisi].location) @ Euler(tangan).to_matrix().to_4x4())
    return m @ Vector(titik)


def _nm(fun, x0, step=0.3, it=140):
    n = len(x0)
    pts = [list(x0)] + [[x0[j] + (step if j == i else 0.0) for j in range(n)] for i in range(n)]
    vals = [fun(p) for p in pts]
    for _ in range(it):
        o = sorted(range(n + 1), key=lambda i: vals[i]); pts = [pts[i] for i in o]; vals = [vals[i] for i in o]
        c = [sum(p[j] for p in pts[:-1]) / n for j in range(n)]
        xr = [2 * c[j] - pts[-1][j] for j in range(n)]; fr_ = fun(xr)
        if fr_ < vals[0]:
            xe = [3 * c[j] - 2 * pts[-1][j] for j in range(n)]; fe = fun(xe)
            pts[-1], vals[-1] = (xe, fe) if fe < fr_ else (xr, fr_)
        elif fr_ < vals[-2]:
            pts[-1], vals[-1] = xr, fr_
        else:
            xc = [0.5 * (c[j] + pts[-1][j]) for j in range(n)]; fc_ = fun(xc)
            if fc_ < vals[-1]:
                pts[-1], vals[-1] = xc, fc_
            else:
                for i in range(1, n + 1):
                    pts[i] = [0.5 * (pts[0][j] + pts[i][j]) for j in range(n)]; vals[i] = fun(pts[i])
    i = min(range(n + 1), key=lambda i: vals[i])
    return pts[i], vals[i]


BATAS = ((-3.1, 1.3), (-0.4, 1.7), (0.0, 2.5))


def ik(Pp, sisi, tgt, f, titik=(0, 0, -0.05), awal=None, tangan=(0, 0, 0), ab_suka=0.15):
    """Sudut bahu (angkat, buka) + siku agar `titik` (ruang tangan) jatuh di `tgt` (ruang induk root) pada frame f."""
    tgt = Vector(tgt); ms = m_rantai(Pp["spine"], f, Pp["root"].parent)
    def fun(p):
        pen = sum(max(0.0, lo - v, v - hi) ** 2 for v, (lo, hi) in zip(p, BATAS)) * 50
        q = [min(hi, max(lo, v)) for v, (lo, hi) in zip(p, BATAS)]
        return (fk(Pp, sisi, q, f, titik, ms, tangan) - tgt).length_squared + pen + 0.0004 * (q[1] - ab_suka) ** 2
    mulai = [awal] if awal else [(-1.0, 0.2, 0.8), (-2.0, 0.3, 1.6), (-0.5, 0.1, 0.3), (-1.6, 0.9, 1.2)]
    best = None
    for s in mulai:
        p, v = _nm(fun, list(s), step=0.08 if awal else 0.35, it=90 if awal else 140)
        if best is None or v < best[1]: best = (p, v)
    p = [min(hi, max(lo, v)) for v, (lo, hi) in zip(best[0], BATAS)]
    err = (fk(Pp, sisi, p, f, titik, ms, tangan) - tgt).length
    IKLOG.append((Pp["name"], sisi, f, round(err, 3)))
    return p, err


def raih(Pp, sisi, tgt, f, dur=6, titik=(0, 0, -0.05), awal=None, overshoot=0.0, tahan=True, tangan=None):
    """Tangan mencapai tgt di frame f+dur (IK dihitung pada pose badan di frame itu)."""
    p, err = ik(Pp, sisi, tgt, f + dur, titik, awal, tangan or (0, 0, 0))
    ctl = {"sh" + sisi: (p[0], p[1], 0.0), "el" + sisi: p[2]}
    if tangan is not None: ctl["hand" + sisi] = tangan
    pose(Pp, f, dur=dur, overshoot=overshoot, tahan=tahan, **ctl)
    return p


def lihat_ke(Pp, f, tgt, dur=10):
    m = m_rantai(Pp["root"], f, Pp["root"].parent)
    pos = m.translation; rz = Pp["root"].rotation_euler.z if not Pp["root"].animation_data else _ev(Pp["root"], "rotation_euler", 3, f)[2]
    kep = m @ Vector((0, 0, 1.32))
    d = Vector(tgt) - kep
    yaw = max(-1.25, min(1.25, _wrap(math.atan2(d.x, -d.y) - rz)))
    pitch = max(-0.75, min(0.75, math.atan2(-d.z, max(0.05, math.hypot(d.x, d.y)))))
    lihat(Pp, f, yaw=yaw, pitch=pitch, dur=dur)


def bicara(Pp, f0, f1, ekspr="netral", buka=0.55, laju=5, seed=1, **ubah):
    r = random.Random(seed); base = dict(TK.EXPR[ekspr]); base.update(ubah); mu0 = dict(base["mu"])
    f, terbuka = f0, True
    while f < f1 - 3:
        mu = dict(mu0)
        mu["buka"] = min(1.0, mu0.get("buka", 0.0) + buka * r.uniform(0.45, 1.0)) if terbuka else mu0.get("buka", 0.0) * 0.3
        ekspresi(Pp, f, ekspr, dur=2, **dict(ubah, mu=mu))
        f += laju + r.randint(-1, 2); terbuka = not terbuka
    ekspresi(Pp, f1 - 2, ekspr, dur=3, **ubah)


def angguk(Pp, f, kuat=0.28):
    nk = Pp["_state"].get("neck", (0, 0, 0))
    pose(Pp, f, dur=4, overshoot=0, neck=(nk[0] + kuat, nk[1], nk[2]))
    pose(Pp, f + 5, dur=6, overshoot=0.1, neck=nk)


def atur(n, **isi_):
    """Pasang tokoh di awal shot n (teleport + pose + ekspresi + arah pandang, satu kali kunci per kanal)."""
    a = RANGE[n][0]
    for k, d in isi_.items():
        Pp = TKH[k]; HADIR.setdefault(k, set()).add(n)
        loc = d["loc"]; rz = d.get("rz", 0.0)
        pindah(Pp, a, loc, rz)
        ctl = dict(TK.NETRAL_POSE); ctl.update(d.get("pose", {}))
        yaw, pitch = d.get("lihat", (0.0, 0.0))
        if yaw or pitch:
            sp = ctl["spine"]
            ctl["neck"] = (ctl["neck"][0] + pitch, 0, yaw * 0.8); ctl["spine"] = (sp[0], sp[1], sp[2] + yaw * 0.25)
        seketika(Pp, a, **ctl)
        for pv in Pp["pv"]:
            pv.keyframe_insert("rotation_euler", frame=a - 1)
            pv.rotation_euler = (max(-0.15, pitch * 0.15), 0, yaw * 0.12); pv.keyframe_insert("rotation_euler", frame=a)
        ekspresi_seketika(Pp, a, d.get("ekspr", "netral"), **d.get("ubah", {}))


def jalan_ke(Pp, f0, f1, p0, p1, langkah=8, lengan=True, putar_dulu=True):
    """Jalan p0 → p1; berbalik dulu (6 frame) ke arah jalan bila perlu."""
    rz = hadap(p0, p1)
    if putar_dulu:
        putar(Pp, f0 - 6, rz, dur=5)
    jalan(Pp, f0, f1, p0, p1, langkah=langkah, lengan=lengan)


# ---------------------------------------------------------------- bahan & benda kecil
def mat_kaca(nama, kuat=12.0):
    return mat(nama, "#ffcf87", rough=0.1, emit="#ffb357", strength=kuat)


LENTERA = []
def lentera(nama, loc, parent, energi=90.0, gantung=True, ikut=True):
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    gm = mat_kaca(nama + "_kaca")
    lr, ll = lantern(nama, loc, IRON, gm, energy=energi, parent=parent)
    if gantung:
        rod(nama + "_gantungan", (loc[0], loc[1], loc[2] + 0.27), (loc[0], loc[1], loc[2] + 0.7), 0.012, IRON, parent=parent)
    d = dict(root=lr, lampu=ll, emit=gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], e=energi, nyala={})
    if ikut: LENTERA.append(d)
    return d


def tetes(nama, ukuran, warna, rough=0.9, emit=None, kuat=0.0, bentuk="tetes"):
    """Bentuk satu butir hujan (disembunyikan jauh di bawah laut; dipakai node Object Info)."""
    bm = bmesh.new()
    if bentuk == "kerikil":
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1)
        rr = random.Random(len(nama))
        for v in bm.verts: v.co *= rr.uniform(0.75, 1.15)
    else:
        bmesh.ops.create_uvsphere(bm, u_segments=6, v_segments=4, radius=1)
    bmesh.ops.scale(bm, vec=ukuran, verts=bm.verts)
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me)); ob.location = (0, 0, -9000)
    ob.data.materials.append(mat(nama + "_m", warna, rough=rough, emit=emit, strength=kuat))
    return ob


def _m(N, L, op, a, b=None, c=None):
    n = N.new("ShaderNodeMath"); n.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: L.new(v, n.inputs[i])
    return n.outputs[0]


def hujan(nama, butir, n, lebar, panjang, tinggi, laju, miring=0.0, z0=0.0, pusat=(0.0, 0.0), seed=0, acak_rot=False,
          acak_skala=0.5):
    """Hujan deterministik (geometry nodes, waktu adegan): n butir jatuh berulang di kotak lebar×panjang×tinggi,
    tergeser angin `miring` (m per m jatuh). Tanpa simulasi/bake → frame mana pun bisa dirender langsung."""
    me = bpy.data.meshes.new(nama); ob = link(bpy.data.objects.new(nama, me)); ob.location = (pusat[0], pusat[1], z0)
    md = ob.modifiers.new("hujan", "NODES")
    ng = bpy.data.node_groups.new(nama, "GeometryNodeTree"); md.node_group = ng
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    N = ng.nodes; L = ng.links
    go = N.new("NodeGroupOutput")
    pt = N.new("GeometryNodePoints"); pt.inputs["Count"].default_value = n
    rv = N.new("FunctionNodeRandomValue"); rv.data_type = "FLOAT_VECTOR"
    rv.inputs[0].default_value = (0, 0, 0); rv.inputs[1].default_value = (1, 1, 1); rv.inputs["Seed"].default_value = seed
    sx = N.new("ShaderNodeSeparateXYZ"); L.new(rv.outputs[0], sx.inputs[0])
    tm = N.new("GeometryNodeInputSceneTime")
    u = _m(N, L, "FRACT", _m(N, L, "ADD", sx.outputs["Z"], _m(N, L, "MULTIPLY", tm.outputs["Seconds"], laju / tinggi)))
    z = _m(N, L, "MULTIPLY_ADD", u, -tinggi, tinggi)
    x = _m(N, L, "ADD", _m(N, L, "MULTIPLY_ADD", sx.outputs["X"], lebar, -lebar / 2), _m(N, L, "MULTIPLY", u, miring * tinggi))
    y = _m(N, L, "MULTIPLY_ADD", sx.outputs["Y"], panjang, -panjang / 2)
    cb = N.new("ShaderNodeCombineXYZ"); L.new(x, cb.inputs[0]); L.new(y, cb.inputs[1]); L.new(z, cb.inputs[2])
    L.new(cb.outputs[0], pt.inputs["Position"])
    oi = N.new("GeometryNodeObjectInfo"); oi.inputs["Object"].default_value = butir
    ip = N.new("GeometryNodeInstanceOnPoints")
    L.new(pt.outputs[0], ip.inputs["Points"]); L.new(oi.outputs["Geometry"], ip.inputs["Instance"])
    if acak_rot:
        r2 = N.new("FunctionNodeRandomValue"); r2.data_type = "FLOAT_VECTOR"
        r2.inputs[0].default_value = (0, 0, 0); r2.inputs[1].default_value = (6.28, 6.28, 6.28); r2.inputs["Seed"].default_value = seed + 7
        L.new(r2.outputs[0], ip.inputs["Rotation"])
    else:
        ip.inputs["Rotation"].default_value = (0.0, -math.atan(miring), 0.0)
    r3 = N.new("FunctionNodeRandomValue"); r3.data_type = "FLOAT"
    fin = [s for s in r3.inputs if s.enabled]
    fin[0].default_value = 1.0 - acak_skala; fin[1].default_value = 1.0; r3.inputs["Seed"].default_value = seed + 3
    L.new([s for s in r3.outputs if s.enabled][0], ip.inputs["Scale"])
    L.new(ip.outputs[0], go.inputs[0])
    return ob


def gelombang(nama, w_depan=13.0, w_belakang=30.0, panjang=460.0, warna="#20323a"):
    """Punggung gelombang raksasa: profil Gauss miring (depan curam) sepanjang X lokal, membentang di Y lokal.
    Tinggi = skala Z (z lokal ±1); bergerak ke −X lokal. Pinggang di bawah muka laut agar menyatu dengan Ocean."""
    nx, ny = 200, 30; x0, x1 = -90.0, 120.0
    bm = bmesh.new(); vs = []
    for j in range(ny + 1):
        y = -panjang / 2 + panjang * j / ny; row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx
            row.append(bm.verts.new((x, y, profil_gel(x) * (1 + 0.07 * math.sin(y * 0.045 + x * 0.08)) - 0.08)))
        vs.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((vs[j][i], vs[j][i + 1], vs[j + 1][i + 1], vs[j + 1][i]))
    me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
    ob = link(bpy.data.objects.new(nama, me))
    for p in me.polygons: p.use_smooth = True
    m = bpy.data.materials.new(nama + "_m"); m.use_nodes = True
    Nn = m.node_tree.nodes; Ln = m.node_tree.links; bs = Nn["Principled BSDF"]
    bs.inputs["Roughness"].default_value = 0.15; bs.inputs["Base Color"].default_value = (*lin(warna), 1)
    tc = Nn.new("ShaderNodeTexCoord"); sp = Nn.new("ShaderNodeSeparateXYZ"); Ln.new(tc.outputs["Object"], sp.inputs[0])
    mr = Nn.new("ShaderNodeMapRange"); Ln.new(sp.outputs["Z"], mr.inputs["Value"])
    mr.inputs["From Min"].default_value = 0.6; mr.inputs["From Max"].default_value = 0.92
    nz = Nn.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.25; Ln.new(tc.outputs["Object"], nz.inputs["Vector"])
    ml = Nn.new("ShaderNodeMath"); ml.operation = "MULTIPLY"; Ln.new(mr.outputs["Result"], ml.inputs[0]); Ln.new(nz.outputs["Fac"], ml.inputs[1])
    ml2 = Nn.new("ShaderNodeMath"); ml2.operation = "MULTIPLY"; ml2.inputs[1].default_value = 2.2; ml2.use_clamp = True
    Ln.new(ml.outputs[0], ml2.inputs[0])
    mx = Nn.new("ShaderNodeMix"); mx.data_type = "RGBA"; Ln.new(ml2.outputs[0], mx.inputs["Factor"])
    mx.inputs[6].default_value = (*lin(warna), 1); mx.inputs[7].default_value = (*lin("#dfe8ea"), 1)
    Ln.new(mx.outputs[2], bs.inputs["Base Color"])
    rg = Nn.new("ShaderNodeMapRange"); Ln.new(ml2.outputs[0], rg.inputs["Value"]); rg.inputs["To Min"].default_value = 0.4
    rg.inputs["To Max"].default_value = 0.7; Ln.new(rg.outputs["Result"], bs.inputs["Roughness"])
    me.materials.append(m)
    return ob, mx.inputs[6]


def profil_gel(x, w_depan=13.0, w_belakang=30.0):
    w = w_depan if x < 0 else w_belakang
    return math.exp(-(x / w) ** 2)


def _interp(keys, f):
    if f <= keys[0][0]: return keys[0][1:]
    for k0, k1 in zip(keys, keys[1:]):
        if k0[0] <= f <= k1[0]:
            t = (f - k0[0]) / max(1, k1[0] - k0[0])
            return tuple(a + (b - a) * t for a, b in zip(k0[1:], k1[1:]))
    return keys[-1][1:]


GEL = {}                                   # nama → dict(keys=[(f, pusat, H)], sumbu="x"|"y")


def gelombang_kapal(f):
    """Angkat (dz), oleng (rot x) dan angguk (rot y) kapal dari gelombang raksasa yang lewat di bawahnya."""
    dz = droll = dpitch = 0.0
    for g in GEL.values():
        ks = g["keys"]
        if not (ks[0][0] <= f <= ks[-1][0]): continue
        c, H = _interp(ks, f)
        pts = (-16, -8, 0, 8, 16) if g["sumbu"] == "x" else (-4, -2, 0, 2, 4)
        hs = [H * profil_gel(p - c) for p in pts]
        mean = sum(hs) / len(hs)
        slope = sum(p * (h - mean) for p, h in zip(pts, hs)) / sum(p * p for p in pts)
        dz += mean
        if g["sumbu"] == "x": dpitch += -math.atan(slope) * 0.85
        else: droll += math.atan(slope) * 0.8
    return dz, droll, dpitch


def percik(nama, pusat, f, n=16, r=0.35, sebar=3.0, tinggi=4.0, lama=26, parent=None, warna="#e8f1f4", seed=3):
    rr = random.Random(seed); m = mat(nama + "_m", warna, rough=0.35)
    out = []
    for i in range(n):
        a = rr.uniform(0, 6.283); d = rr.uniform(0.3, 1.0) * sebar; hz = rr.uniform(0.5, 1.0) * tinggi
        o = sphere(f"{nama}{i}", r * rr.uniform(0.6, 1.4), pusat, m, seg=10, parent=parent)
        fi = f + rr.randint(0, 4); p0 = Vector(pusat)
        kunci(o, "location", [(fi, tuple(p0)), (fi + lama // 2, tuple(p0 + Vector((d * math.cos(a) * 0.6, d * math.sin(a) * 0.6, hz)))),
                              (fi + lama, tuple(p0 + Vector((d * math.cos(a), d * math.sin(a), -0.5))))])
        kunci(o, "scale", [(1, (0.001,) * 3), (fi - 1, (0.001,) * 3), (fi + 2, (1, 1, 1)), (fi + lama, (0.3, 0.3, 0.3)), (fi + lama + 1, (0.001,) * 3)])
        out.append(o)
    return out


def petir_tiang(nama, top, bottom, seed, parent=None):
    """Petir kartun (kurva) dari langit ke pucuk tiang (dari uji v2)."""
    rr = random.Random(seed); pts = [Vector(top)]
    for i in range(1, 14):
        t = i / 14; p = Vector(top).lerp(Vector(bottom), t)
        p.x += rr.uniform(-1.6, 1.6) * (1 - t * 0.6); p.y += rr.uniform(-1.6, 1.6) * (1 - t * 0.6); pts.append(p)
    pts.append(Vector(bottom))
    cu = bpy.data.curves.new(nama, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.16; cu.bevel_resolution = 2
    sp = cu.splines.new("POLY"); sp.points.add(len(pts) - 1)
    for i, p in enumerate(pts): sp.points[i].co = (*p, 1)
    ob = link(bpy.data.objects.new(nama, cu)); ob.data.materials.append(mat("petir", "#e8f0ff", emit="#cfe0ff", strength=60))
    if parent: ob.parent = parent
    return ob


def sambar(nama, f, top, parent, seed):
    """Sambaran ke pucuk tiang utama: petir 2× berkedip, kilat, percikan api di pucuk."""
    b = petir_tiang(nama, (top[0] + 4 - seed % 4 * 2.5, top[1] + 3 - seed % 3 * 2.2, 60), top, seed, parent)
    for f_, hid in ((1, True), (f, False), (f + 2, True), (f + 3, False), (f + 5, True)):
        b.hide_render = hid; b.keyframe_insert("hide_render", frame=f_)
    KECUALI.add(b)
    spk = sphere(nama + "_api", 0.35, top, mat("percik_api", "#fff3c4", emit="#ffe08a", strength=80), parent=parent)
    kunci(spk, "scale", [(1, (0.001,) * 3), (f - 1, (0.001,) * 3), (f, (1.4,) * 3), (f + 4, (0.5,) * 3), (f + 8, (0.001,) * 3)])
    kilat(f)
    return b


# ---------------------------------------------------------------- kapal Loudon + anjungan terbuka
def bangun_kapal():
    KP = PU.kapal_uap("loudon", lentera=False, garis_tepi=0.028)
    pos = empty("loudon_pos"); gy = empty("loudon_goyang", parent=pos)
    KP["root"].parent = gy
    OBJ.update(KP=KP, kapal=KP["root"], pos=pos, gy=gy)
    S = KP["root"]
    # pintu di pagar kanan (tangga kapal di dermaga Anyer): buang dua papan, satu tiang, dua pegangan
    hapus = []
    for o in S.children:
        nm = o.name.split(".")[0]; x, y = o.location.x, o.location.y
        if y < 0 and ((nm == "loudon_papan_pagar" and abs(x + 10.0) < 1.2) or (nm == "loudon_tiang_pagar" and abs(x + 10.65) < 0.1)
                      or (nm == "loudon_pegangan" and -11.6 < x < -9.8)):
            hapus.append(o)
    for obs in U.GARIS.values():
        obs[:] = [o for o in obs if o not in hapus]
    for o in hapus: bpy.data.objects.remove(o)
    WD = mat_textured("wood_dark", "#5e3b22", "#432814", "wood", 3)
    WO = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    BR = mat("kuningan", "#c99a3e", rough=0.3, metal=0.8)
    # pagar atap (anjungan terbuka)
    tiang = []
    for sy in (-1, 1):
        xs = [1.9, 2.9, 3.9, 4.9, 5.9, 6.9, 7.75]
        for x in xs: tiang.append(G(box("atap_tiang", (0.08, 0.08, 0.85), (x, sy * 2.82, RZ + 0.425), WD, parent=S, bevel=0.01), 0.012))
        for x0, x1 in zip(xs, xs[1:]):
            for z in (0.85, 0.45): rod("atap_pegangan", (x0, sy * 2.82, RZ + z), (x1, sy * 2.82, RZ + z), 0.03, WO, parent=S)
    ys = [-2.82, -1.2, 0.0, 1.2, 2.82]
    for y in ys[1:-1]: tiang.append(G(box("atap_tiang", (0.08, 0.08, 0.85), (1.85, y, RZ + 0.425), WD, parent=S, bevel=0.01), 0.012))
    for y0, y1 in zip(ys[1:], ys[2:]):
        for z in (0.85, 0.45): rod("atap_pegangan", (1.85, y0, RZ + z), (1.85, y1, RZ + z), 0.03, WO, parent=S)
    # tangga ke atap (sisi belakang kanan)
    for sy_ in (-2.3, -1.7):
        rod("tangga_atap", (1.35, sy_, DK), (1.88, sy_, RZ + 0.8), 0.035, WD, parent=S)
    for i in range(7):
        t = (i + 1) / 8; rod("anak_tangga_atap", (1.35 + 0.53 * t, -2.3, DK + (RZ - DK) * t), (1.35 + 0.53 * t, -1.7, DK + (RZ - DK) * t), 0.025, WO, parent=S)
    # kemudi: roda di bidang YZ, poros sejajar X (nakhoda berdiri di x≈6,78 menghadap haluan)
    G(box("kemudi_tiang", (0.22, 0.22, 0.72), (7.32, 0, RZ + 0.36), WD, parent=S, bevel=0.02), 0.012)
    roda = empty("kemudi", (7.15, 0, RZ + 0.72), S)
    G(torus("kemudi_lingkar", 0.38, 0.028, (0, 0, 0), WO, rot=(0, math.pi / 2, 0), parent=roda), 0.008)
    cyl("kemudi_hub", 0.07, 0.12, (0, 0, 0), BR, rot=(0, math.pi / 2, 0), parent=roda)
    for k in range(8):
        a = k / 8 * 6.283
        rod("kemudi_jari", (0, 0, 0), (0, 0.5 * math.cos(a), 0.5 * math.sin(a)), 0.018, WO, parent=roda)
    OBJ["roda"] = roda
    # meja peta + lentera meja
    G(box("meja_peta", (1.0, 0.5, 0.05), (5.6, -2.12, RZ + 0.695), WD, parent=S, bevel=0.01), 0.01)
    box("meja_kaki", (0.9, 0.4, 0.66), (5.6, -2.14, RZ + 0.34), WD, parent=S, bevel=0.01)
    rod("lentera_meja_tiang", (6.2, -2.45, RZ), (6.2, -2.45, RZ + 1.98), 0.03, WD, parent=S)
    rod("lentera_meja_lengan", (6.2, -2.45, RZ + 1.95), (5.8, -2.45, RZ + 1.95), 0.025, WD, parent=S)
    OBJ["lentera_meja"] = lentera("lentera_meja", (5.8, -2.45, RZ + 1.68), S, energi=70)
    # lentera geladak (di atas kepala tokoh)
    for i, p in enumerate([(-6.0, 0.35, 4.3), (-14.2, -1.7, 3.95), (-2.0, -2.9, 3.95), (1.6, 0.9, 3.95), (-15.0, 3.0, 3.9),
                           (12.0, -2.0, 3.9), (14.0, 0.35, 3.95)]):
        OBJ[f"lentera{i}"] = lentera(f"lentera{i}", p, S)
    per_shot(KP["WINDOW"].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value",
             {n: v["jendela"] for n, v in SUASANA.items()})
    # jangkar (uji v2) di katrol haluan kiri
    IRON_D = mat("besi_gelap", "#222326", rough=0.5, metal=0.5)
    cat = empty("katrol_jangkar", (18.3, 2.75, 2.6), S)
    anc = empty("jangkar", (0, 0, -0.1), cat)
    cyl("jangkar_batang", 0.08, 1.2, (0, 0, -0.6), IRON_D, parent=anc)
    torus("jangkar_lengan", 0.42, 0.07, (0, 0, -1.15), IRON_D, rot=(math.pi / 2, 0, 0), parent=anc)
    box("jangkar_palang", (0.9, 0.12, 0.12), (0, 0, -0.08), IRON_D, parent=anc)
    chain = empty("rantai_skala", (0, 0, 0), cat)
    cyl("rantai_jangkar", 0.045, 1.0, (0, 0, -0.5), IRON_D, parent=chain, bevel=0)
    OBJ.update(jangkar=anc, rantai=chain, derek=bpy.data.objects["loudon_jangkar_derek"])
    # buih haluan (saat berlayar)
    BUIH = mat("buih", "#eef3f2", rough=0.6)
    buih = empty("buih", (0, 0, 0), S)
    for i, (x, y, sx_, sy_) in enumerate([(19.6, 0, 1.6, 2.4), (18.2, 1.8, 2.2, 0.7), (18.2, -1.8, 2.2, 0.7), (14, 3.1, 3.5, 0.5),
                                         (14, -3.1, 3.5, 0.5), (7, 4.1, 4.0, 0.45), (7, -4.1, 4.0, 0.45), (-3, 4.2, 4.5, 0.4),
                                         (-3, -4.2, 4.5, 0.4), (-21, 0, 3.0, 2.6)]):
        sphere(f"buih{i}", 1.0, (x, y, 0.02), BUIH, scale=(sx_, sy_, 0.12), seg=14, parent=buih)
    OBJ["buih"] = buih
    return KP


def bangun_buku():
    """Buku kapal terbuka di meja peta (atas halaman menjauhi nakhoda). Tulisan muncul menurut nilai 'tulis' (baris.pecahan)."""
    W_, H_ = 0.44, 0.286
    S = OBJ["kapal"]
    root = empty("buku_kapal", (5.6, -2.07, RZ + 0.722), S); root.rotation_euler = (0, 0, math.pi)
    KUL = mat("sampul_buku", "#4a2a1c", rough=0.6)
    box("buku_sampul_kanan", (W_ / 2 + 0.012, H_ + 0.02, 0.012), (W_ / 4, 0, 0.006), KUL, parent=root, bevel=0.003)
    engsel = empty("buku_engsel", (0, 0, 0), root)
    box("buku_sampul_kiri", (W_ / 2 + 0.012, H_ + 0.02, 0.012), (-W_ / 4, 0, 0.006), KUL, parent=engsel, bevel=0.003)
    box("buku_isi_kanan", (W_ / 2 - 0.004, H_ - 0.004, 0.012), (W_ / 4, 0, 0.016), mat("tepi_kertas", "#e9dcb8", rough=0.9), parent=root, bevel=0.002)
    box("buku_isi_kiri", (W_ / 2 - 0.004, H_ - 0.004, 0.012), (-W_ / 4, 0, 0.016), mat("tepi_kertas", "#e9dcb8", rough=0.9), parent=engsel, bevel=0.002)
    # bahan halaman: kosong ↔ tertulis menurut baris
    m = bpy.data.materials.new("halaman_buku"); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; bs = N["Principled BSDF"]; bs.inputs["Roughness"].default_value = 0.85
    tk = N.new("ShaderNodeTexImage"); tk.image = bpy.data.images.load(tekstur("buku_kapal_kosong.png"))
    tp = N.new("ShaderNodeTexImage"); tp.image = bpy.data.images.load(tekstur("buku_kapal.png"))
    uv = N.new("ShaderNodeUVMap"); L.new(uv.outputs[0], tk.inputs[0]); L.new(uv.outputs[0], tp.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(uv.outputs[0], sp.inputs[0])
    X = _m(N, L, "MULTIPLY", sp.outputs["X"], 2000.0)
    Y = _m(N, L, "MULTIPLY_ADD", sp.outputs["Y"], -1300.0, 1300.0)
    pg = _m(N, L, "GREATER_THAN", X, 1000.0)
    xl = _m(N, L, "MULTIPLY_ADD", pg, -1000.0, X)
    k = _m(N, L, "ADD", _m(N, L, "FLOOR", _m(N, L, "DIVIDE", _m(N, L, "SUBTRACT", Y, 108.0), 128.0)), _m(N, L, "MULTIPLY", pg, 7.0))
    xf = _m(N, L, "MINIMUM", _m(N, L, "MAXIMUM", _m(N, L, "DIVIDE", _m(N, L, "SUBTRACT", xl, 60.0), 900.0), 0.0), 0.999)
    val = N.new("ShaderNodeValue"); val.name = "tulis"; val.outputs[0].default_value = 1.0
    tampak_ = _m(N, L, "LESS_THAN", _m(N, L, "ADD", k, xf), val.outputs[0])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(tampak_, mx.inputs["Factor"])
    L.new(tk.outputs["Color"], mx.inputs[6]); L.new(tp.outputs["Color"], mx.inputs[7]); L.new(mx.outputs[2], bs.inputs["Base Color"])
    def halaman(nama, u0, u1, x0, x1, parent):
        nx = 24; bm = bmesh.new(); uvl = bm.loops.layers.uv.new()
        vs = []
        for i in range(nx + 1):
            t = i / nx; x = x0 + (x1 - x0) * t
            vs.append((bm.verts.new((x, -H_ / 2, z_hal(x))), bm.verts.new((x, H_ / 2, z_hal(x)))))
        for i in range(nx):
            f_ = bm.faces.new((vs[i][0], vs[i + 1][0], vs[i + 1][1], vs[i][1]))
            for lp in f_.loops:
                co = lp.vert.co; lp[uvl].uv = (u0 + (u1 - u0) * (co.x - x0) / (x1 - x0), 0.0 if co.y < 0 else 1.0)
        me = bpy.data.meshes.new(nama); bm.to_mesh(me); bm.free()
        ob = link(bpy.data.objects.new(nama, me)); ob.parent = parent; me.materials.append(m)
        for p in me.polygons: p.use_smooth = True
        return ob
    halaman("buku_halaman_kiri", 0.0, 0.5, -W_ / 2, 0.0, engsel)
    halaman("buku_halaman_kanan", 0.5, 1.0, 0.0, W_ / 2, root)
    OBJ["buku"] = dict(root=root, engsel=engsel, tulis=val.outputs[0], W=W_, H=H_)


def z_hal(x, W_=0.44):
    t = min(1.0, abs(x) / (W_ / 2))
    return 0.018 + 0.016 * math.sin(min(1.0, t * 1.6) * math.pi / 2) - 0.006 * t


def ujung_pena(pv, angkat=0.0):
    """Titik tulis (ruang kapal) untuk progres pv (baris.pecahan) di buku kapal."""
    B = OBJ["buku"]; k = math.floor(pv); xf = pv - k
    hal = 1 if k >= 7 else 0; kk = k - 7 * hal
    X = 1000 * hal + 60 + xf * 900; Y = 142 + 128 * kk
    x = (X / 2000 - 0.5) * B["W"]; y = (0.5 - Y / 1300) * B["H"]
    r = B["root"]
    m = Matrix.LocRotScale(r.location, r.rotation_euler, r.scale)
    return m @ Vector((x, y, z_hal(x) + 0.003 + angkat))


PENA = (0.0, -0.035, -0.125)              # ujung pena di ruang tangan


def tulis(Pp, f0, f1, p0, p1, sisi="L", kata=5):
    """Menulis dari baris p0 ke p1: tulisan muncul tepat di ujung pena; jeda antarkata (pena terangkat)."""
    B = OBJ["buku"]
    def prog(g):
        t = min(1.0, max(0.0, (g - f0) / (f1 - f0)))
        kk = kata * max(1, round(p1 - p0))
        return p0 + (p1 - p0) * (t - math.sin(2 * math.pi * kk * t) / (2 * math.pi * kk)), (1 + math.cos(2 * math.pi * kk * t)) / 2
    keys = []
    awal = None
    for g in range(f0, f1 + 1, 2):
        pv, jeda = prog(g); xf = pv - math.floor(pv)
        ang = 0.006 * jeda + (0.012 if (xf > 0.985 or xf < 0.015) else 0.0)
        tgt = ujung_pena(pv, ang) + Vector((0, 0.0025 * math.sin(g * 1.9), 0))
        if awal is None:
            p = raih(Pp, sisi, tgt, g - 8, dur=8, titik=PENA)
        else:
            p, _ = ik(Pp, sisi, tgt, g, PENA, awal)
            pose(Pp, g - 2, dur=2, overshoot=0, tahan=False, **{"sh" + sisi: (p[0], p[1], 0.0), "el" + sisi: p[2]})
        awal = p
        keys.append((g, pv))
    for g, pv in keys:
        B["tulis"].default_value = pv; B["tulis"].keyframe_insert("default_value", frame=g)
    ad = B["tulis"].id_data.animation_data
    for fc in ad.action.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"
    return awal


# ---------------------------------------------------------------- darat & laut
def bangun_laut():
    L = PU.laut("laut", pusat=(0, 0), spasial=120, ulang=9, resolusi=13, warna="#1f6276", warna_jauh="#184e5e", tinggi=0.45,
                angin=14, pilin=1.1, z=-0.05)
    OBJ["laut"] = L
    per_shot(L["oc"], "wave_scale", {n: v["ombak"] for n, v in SUASANA.items()})
    for ob_m in (L["mat"], L["jauh"].data.materials[0]):
        bs = ob_m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
        per_shot(bs, "default_value", {n: (*lin(v["laut"]), 1) for n, v in SUASANA.items()})
    a1 = PU.bukit_cakrawala("cakrawala_a", (0, 0), 2900, math.radians(128), math.radians(270), n=14, tinggi=(50, 130),
                            lebar=(260, 420), warna="#3c4c46", seed=4)
    a2 = PU.bukit_cakrawala("cakrawala_b", (0, 0), 2900, math.radians(270), math.radians(412), n=14, tinggi=(50, 120),
                            lebar=(260, 420), warna="#3a4a44", seed=6)
    for o in a1 + a2: tampil(o, [n for n in SH if n != "16c"])


def rumah(nama, x, y, s, dinding, atap, z=1.0, jendela=None, garis=False):
    out = [box(nama, (s, s * 0.8, s * 0.7), (x, y, z + s * 0.35), dinding, bevel=0.08),
           box(nama + "_atap", (s * 1.2, s, 0.5), (x, y, z + s * 0.7 + 0.2), atap, bevel=0.08)]
    if jendela is not None:
        out.append(box(nama + "_jendela", (0.9, 0.1, 0.8), (x, y + s * 0.41, z + s * 0.32), jendela, bevel=0.0))
    if garis: Gs(out[:2], 0.05)
    return out


def palem(nama, x, y, z, h, seed):
    r = random.Random(seed)
    BT = mat("batang_palem", "#7a6248", rough=0.9); DN = mat("daun_palem", "#3f7a34", rough=0.85)
    top = Vector((x + r.uniform(-1, 1), y + r.uniform(-1, 1), z + h))
    out = [rod(nama, (x, y, z), top, 0.22, BT, seg=8)]
    for k in range(7):
        a = k / 7 * 6.283 + r.uniform(-0.2, 0.2)
        d = sphere(f"{nama}_daun{k}", 1.0, top + Vector((math.cos(a) * 1.4, math.sin(a) * 1.4, -0.3)), DN, scale=(1.9, 0.35, 0.1), seg=10)
        d.rotation_euler = (0, 0.35, a); out.append(d)
    return out


def bangun_anyer():
    """Dermaga Anyer (siang 26 Agustus): dermaga kayu di sisi kanan kapal, tangga kapal, tali tambat, kota & palem di −Y."""
    out = []; a7 = antara("7a", "7f")
    KY = mat_textured("kayu_dermaga", "#8a6a48", "#5e4630", "planks", 1.2)
    TG = mat_textured("tiang_dermaga", "#4a3a2c", "#2e241a", "wood", 2)
    IRON = mat("iron", "#2b2c30", rough=0.45, metal=0.6)
    out.append(G(box("dermaga", (64, 3.2, 0.25), (-4, -6.2, PZ - 0.125), KY, bevel=0.02), 0.03))
    for x in range(-34, 29, 5):
        for y in (-4.85, -7.55):
            out.append(cyl("dermaga_tiang", 0.18, 5.4, (x, y, PZ - 2.75), TG, bevel=0))
    out.append(G(box("dermaga_lengan", (4, 56, 0.25), (-34, -34, PZ - 0.125), KY, bevel=0.02), 0.03))
    for y in range(-60, -8, 6):
        for x in (-35.6, -32.4): out.append(cyl("dermaga_tiang", 0.18, 5.4, (x, y, PZ - 2.75), TG, bevel=0))
    for x in (-17.5, 12.5):
        out.append(G(cyl("tambatan", 0.16, 0.42, (x, -5.0, PZ + 0.21), IRON), 0.012))
    # peti & karung di dermaga
    WO = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3); WD = mat_textured("wood_dark", "#5e3b22", "#432814", "wood", 3)
    KR = mat_textured("karung", "#c9b48a", "#a8915e", "cloth", 12)
    for i, (x, y) in enumerate(((-24, -7.0), (-25.1, -6.6), (-24.5, -7.2), (-21.5, -7.1))):
        crate(f"peti_dermaga{i}", (x, y, PZ + 0.45), 0.9, WO, WD, rot=(0, 0, 0.3 * i)); out.append(bpy.data.objects[f"peti_dermaga{i}"])
    for i in range(5):
        out.append(sphere(f"karung{i}", 1.0, (-27 + i * 0.7, -7.3 + (i % 2) * 0.4, PZ + 0.25), KR, scale=(0.4, 0.3, 0.25), seg=12))
    # tangga kapal (dermaga → pintu pagar kanan)
    A = Vector((-10.65, -5.25, PZ + 0.04)); B = Vector((-10.65, -3.55, DK + 0.04)); d = B - A
    tg = box("tangga_kapal", (0.9, d.length, 0.07), tuple((A + B) / 2), KY, rot=(math.atan2(d.z, d.y), 0, 0), bevel=0.01)
    G(tg, 0.012); OBJ["tangga_kapal"] = [tg]
    for sx in (-0.42, 0.42):
        OBJ["tangga_kapal"].append(rod("tangga_kapal_pegangan", A + Vector((sx, 0, 0.8)), B + Vector((sx, 0, 0.8)), 0.025, WO))
        for p in (A, B): OBJ["tangga_kapal"].append(rod("tangga_kapal_tiang", p + Vector((sx, 0, 0)), p + Vector((sx, 0, 0.8)), 0.025, WO))
    for o in OBJ["tangga_kapal"]: tampil(o, antara("7a", "7e"))
    # tali tambat (lepas di 7f)
    TL = mat_textured("rope", "#bfa06a", "#8d7144", "cloth", 40, rough=0.95)
    OBJ["tali"] = [rod("tali_buritan", (-17.5, -5.0, PZ + 0.38), (-17.6, -3.95, 2.95), 0.035, TL),
                   rod("tali_haluan", (12.5, -5.0, PZ + 0.38), (12.6, -3.42, 2.95), 0.035, TL)]
    # pantai, kota, palem, bukit
    PS = mat("pasir_anyer", "#d8c59a", rough=0.95)
    out.append(box("pantai_anyer", (420, 80, 2), (0, -100, 0.0), PS, bevel=0))
    DIN = [mat("dinding_putih", "#ece4d2", rough=0.8), mat_textured("dinding_kampung", "#8d6a48", "#6d4f33", "wood", 2)]
    ATP = [mat("atap_genteng", "#a8432e", rough=0.8), mat("atap_rumbia", "#8a6a3a", rough=0.95)]
    rr = random.Random(21)
    for i in range(46):
        x = -150 + i * 6.5 + rr.uniform(-1.5, 1.5); y = -84 - rr.uniform(0, 42); s = rr.uniform(4.0, 7.5); k = rr.random() < 0.45
        out += rumah(f"rumah_anyer{i}", x, y, s, DIN[0 if k else 1], ATP[0 if k else 1], z=1.0, garis=(y > -95))
    for i in range(3):                                              # gudang
        out.append(G(box(f"gudang{i}", (16, 8, 5), (-60 + i * 22, -72, 3.5), DIN[0], bevel=0.1), 0.05))
        out.append(G(box(f"gudang{i}_atap", (17, 9, 0.6), (-60 + i * 22, -72, 6.2), ATP[0], bevel=0.1), 0.05))
    for i in range(22):
        out += palem(f"palem{i}", -110 + i * 10 + rr.uniform(-3, 3), -64 - rr.uniform(0, 12), 1.0, rr.uniform(7, 11), i)
    BK = mat("bukit_anyer", "#3f6a3a", rough=0.95)
    for i in range(12):
        out.append(sphere(f"bukit_anyer{i}", 1.0, (-320 + i * 60, -230 - rr.uniform(0, 60), -10), BK,
                          scale=(rr.uniform(60, 90), 50, rr.uniform(35, 70)), seg=20))
    # perahu kecil di ujung lorong kapal–dermaga
    pr = PU.perahu_nelayan("perahu_anyer", warna="#2f7fb8", pita="#e8c23a", panjang=5.5)
    pr.location = (-25.5, -3.3, 0.05); pr.rotation_euler = (0, 0, 0.25); OBJ["perahu_anyer"] = pr
    out.append(pr)
    for o in out: tampil(o, a7)
    return out


def bangun_telukbetung():
    """Telukbetung (uji v2): kota ±330 m di −Y, jendela berkelip malam hari, bukit di belakang."""
    out = []; sh = antara("10a", "14d")
    out.append(box("pantai_tb", (1600, 70, 2), (0, -365, -0.4), mat("pasir_tb", "#5e5446", rough=0.95), bevel=0))
    HILL = mat("bukit_tb", "#1d2c22", rough=0.95)
    for i in range(14):
        x = -620 + i * 70; out.append(sphere("bukit_tb", 1, (x, -440 - (i % 3) * 30, -10), HILL, scale=(70 + (i % 4) * 15, 50, 28 + (i % 5) * 9)))
    HOUSE = mat_textured("dinding_kampung", "#8d6a48", "#6d4f33", "wood", 2); ROOF = mat("atap_kampung", "#5a3324", rough=0.9)
    JM = []
    for j in range(4):
        m = mat(f"jendela_kota{j}", "#ffcf87", rough=0.3, emit="#ffae4d", strength=0.0)
        inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        per_shot(inp, "default_value", {n: v["kota"] for n, v in SUASANA.items()})
        for fc in m.node_tree.animation_data.action.fcurves:
            md = fc.modifiers.new("NOISE"); md.scale = 6 + j * 2; md.strength = 2.5; md.phase = j * 11
        JM.append(m)
    rr = random.Random(4)
    for i in range(70):
        x = -600 + i * 13 + rr.uniform(-4, 4); y = -330 - rr.uniform(0, 30); s = rr.uniform(3, 5)
        out += rumah(f"rumah_tb{i}", x, y, s, HOUSE, ROOF, z=0.6, jendela=JM[i % 4] if rr.random() < 0.6 else None)
    for o in out: tampil(o, sh)


def kolom_gunung(nama, shots, tinggi_, r0, r1, n, payung=0, warna="#4a423d", bawah=None, seed=9, noise=(90, 12)):
    m = mat(nama + "_m", warna, rough=1.0)
    mb = mat(nama + "_mb", warna, rough=1.0, emit=bawah, strength=0.8) if bawah else None
    k = PU.kolom_abu(nama, (VX, VY, 140), tinggi_, r0, r1, n=n, payung=payung, m=m, m_bawah=mb, seed=seed, noise=noise, garis=3.0)
    for o in k: tampil(o, shots)
    return k, m


def bangun_gunung():
    gun = cyl("gunung", 260, 160, (VX, VY, 60), mat("gunung", "#2a221f", rough=0.95), r2=40, seg=48, bevel=0)
    G(gun, 3.0)
    km = mat("kawah", "#ff6a1f", emit="#ff5a10", strength=0.0)
    cyl("kawah", 45, 4, (VX, VY, 141), km, seg=32, bevel=0)
    per_shot(km.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", {n: 40 * v["gunung"] for n, v in SUASANA.items()})
    kl = lampu("lampu_kawah", "POINT", 0.0, "#ff6a20", (VX, VY, 230), ukuran=40)
    try: kl.data.volume_factor = 0.0
    except Exception: pass
    per_shot(kl.data, "energy", {n: 3.0e6 * v["gunung"] for n, v in SUASANA.items()})
    for o in (gun, bpy.data.objects["kawah"]): tampil(o, [n for n in SH if n < "23"] if False else [n for n in SH if SH.index(n) < SH.index("23a")])
    kolom_gunung("uap", ["4c"] + antara("7a", "7f"), 520, 35, 120, 18, warna="#ece8e0", seed=3, noise=(120, 8))
    k, m = kolom_gunung("abu_malam", antara("10a", "12a"), 820, 60, 200, 30, payung=11, warna="#4a423d", bawah="#ff6a2a", seed=4)
    m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (*lin("#d8c8ff"), 1)
    OBJ["abu_malam_m"] = m
    kolom_gunung("abu_pagi", antara("14a", "14d"), 1000, 80, 280, 30, payung=12, warna="#5e5650", seed=5)


def kilat_kolom(m, frames):
    inp = m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    keys = [(1, 0.0)]
    for f in frames: keys += [(f - 1, 0.0), (f, 1.3), (f + 2, 0.2), (f + 3, 0.9), (f + 6, 0.0)]
    kunci(inp, "default_value", keys)


def sekoci_dayung():
    root = empty("sekoci_dayung", (-7.5, -6.3, 0.0))
    WO = mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3)
    G(sphere("sekoci_d_lambung", 1.0, (0, 0, 0.3), WO, scale=(2.6, 0.95, 0.55), seg=24, parent=root, cut=lambda c: c.z > 0.25), 0.02)
    for x in (-1.6, 0.0, 1.2):
        box("sekoci_d_bangku", (0.3, 1.6, 0.06), (x, 0, 0.36), WO, parent=root, bevel=0.01)
    rod("sekoci_d_galah", (2.0, 0, 0.3), (2.0, 0, 1.75), 0.025, WO, parent=root)
    lt = lentera("lentera_sekoci", (2.0, 0, 1.5), root, energi=80, gantung=False, ikut=False)
    per_shot(lt["lampu"].data, "energy", lambda n: 220.0 if n == "11a" else 0.0)
    piv = []
    for sy in (1, -1):
        p = empty(f"dayung_piv{sy}", (-0.1, sy * 0.92, 0.48), root)
        rod("dayung", (0, -sy * 0.55, 0.12), (0, sy * 2.6, -0.42), 0.03, WO, parent=p)
        box("dayung_daun", (0.12, 0.6, 0.03), (0, sy * 2.75, -0.47), WO, parent=p, bevel=0.0)
        piv.append((p, sy))
    OBJ["sekoci"] = dict(root=root, piv=piv)
    return root


# ---------------------------------------------------------------- tokoh
def bangun_tokoh():
    S = OBJ["kapal"]
    def t(k, nama, loc=(0, 0, DK), rz=0.0, parent=S, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    t("cap", "Lindemann", kulit="#e2b08c", baju="#1f2b45", celana="#1a1f2e", rambut="#9a9a96", gaya_rambut="side", jenggot="#b3b0aa",
      kumis="#b3b0aa", topi="captain", alis="#77736e", seed=11)
    t("mualim", "Mualim", kulit="#e6b896", baju="#1c2232", celana="#1e2330", rambut="#5a3a22", kumis="#5a3a22", topi="captain",
      warna_topi="#2a3550", seed=21)
    t("juru", "Juru", kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="peci", warna_topi="#161616", seed=12)
    t("juru2", "Juru2", kulit="#7a4e30", baju="#c9c2ae", celana="#3a3a40", topi="peci", warna_topi="#3a2a1a", seed=16)
    t("kelasi", "Kelasi", kulit="#e8bc98", baju="#3c5a8a", celana="#e6e0d0", rambut="#c9a66b", seed=17)
    t("ibu", "Ibu", kulit="#8f6141", baju="#e8d7b0", celana="#2a2a2a", gaya_rambut="bun", sarung="#8a3b22", pipi="#c9705a", tinggi=0.96, seed=13)
    t("anak", "Anak", kulit="#86583a", baju="#5b7a5a", celana="#30302c", tinggi=0.72, pipi="#c06a52", seed=14)
    t("dagang", "Pedagang", kulit="#e0b08c", baju="#efe9dc", celana="#d9d2c0", topi="straw", seed=15)
    t("pejabat", "Pejabat", kulit="#e8c09a", baju="#f4f1e8", celana="#f0ece0", rambut="#4a3a2a", kumis="#4a3a2a", gaya_rambut="side", seed=18)
    t("kuli1", "Kuli1", loc=(-18.2, -6.1, PZ), parent=None, kulit="#7e5232", baju="#d8cdb4", celana="#4a3a2a", topi="straw", seed=19)
    t("kuli2", "Kuli2", loc=(-22.0, -6.9, PZ), parent=None, kulit="#6e4628", baju="#3a4a5a", celana="#2a2a2a", topi="peci", warna_topi="#222222", seed=20)
    B = OBJ["sekoci"]["root"]
    t("kelasi_d", "KelasiDayung", loc=(0.0, 0, -0.09), rz=-math.pi / 2, parent=B, kulit="#7a4e30", baju="#c9c2ae", celana="#3a3a40",
      topi="peci", warna_topi="#3a2a1a", seed=22)
    t("mualim_d", "MualimDayung", loc=(-1.6, 0, -0.09), rz=math.pi / 2, parent=B, kulit="#e6b896", baju="#1c2232", celana="#1e2330",
      rambut="#5a3a22", kumis="#5a3a22", topi="captain", warna_topi="#2a3550", seed=23)
    NH = OBJ["NH"]["root"]
    t("n1", "Norham1", parent=NH, kulit="#e8bc98", baju="#2e3440", celana="#22262e", rambut="#6a4a2a", jenggot="#6a4a2a", seed=31)
    t("n2", "Norham2", parent=NH, kulit="#7a4e30", baju="#d8d0bc", celana="#3a3a40", topi="peci", warna_topi="#8a2a2a", seed=32)
    t("n3", "Norham3", parent=NH, kulit="#e2b08c", baju="#5a5a62", celana="#2a2a30", rambut="#c9a66b", kumis="#c9a66b", seed=33)
    # properti di tangan
    EMAS = mat("emas_jam", "#d8a93a", rough=0.3, metal=0.8)
    jam = empty("jam_saku", (0, -0.065, -0.085), TKH["cap"]["handL"]); jam.rotation_euler = (math.pi / 2, 0, 0)
    cyl("jam_saku_badan", 0.045, 0.014, (0, 0, 0), EMAS, parent=jam)
    cyl("jam_saku_muka", 0.038, 0.016, (0, 0, 0.001), mat("muka_jam_saku", "#f4efe2", rough=0.4), parent=jam)
    OBJ["jam"] = jam
    pena = empty("pena", (0, 0, 0), TKH["cap"]["handL"])
    rod("pena_batang", (0, -0.025, 0.05), PENA, 0.006, mat("pena_m", "#1a1612", rough=0.4), parent=pena)
    OBJ["pena"] = pena
    kj = empty("keranjang", (0, 0.0, -0.16), TKH["ibu"]["handL"])
    G(cyl("keranjang_badan", 0.15, 0.17, (0, 0, -0.06), mat_textured("anyaman", "#c9a465", "#9a7a44", "cloth", 30), parent=kj, r2=0.17), 0.006)
    torus("keranjang_gagang", 0.12, 0.012, (0, 0, 0.05), mat("anyaman_gagang", "#9a7a44"), rot=(math.pi / 2, 0, 0), parent=kj)
    OBJ["keranjang"] = kj
    pt = empty("peti_dagang", (0, 0, -0.2), TKH["dagang"]["handR"])
    G(box("peti_dagang_b", (0.34, 0.2, 0.24), (0, 0, -0.08), mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3), parent=pt, bevel=0.01), 0.006)
    OBJ["peti_dagang"] = pt
    KAIN = mat("kain_mulut", "#d8d2c4", rough=0.95)
    OBJ["kain"] = []
    for k in ("juru", "juru2"):
        o = box(f"kain_{k}", (0.17, 0.05, 0.13), (0, -0.07, -0.07), KAIN, parent=TKH[k]["handR"], bevel=0.02)
        OBJ["kain"].append(o)
    SKOP = mat("besi_sekop", "#5a5a5e", rough=0.5, metal=0.6)
    OBJ["sekop"] = {}
    for k in ("juru", "juru2", "kelasi"):
        s = empty(f"sekop_{k}", (0, 0, 0), TKH[k]["handR"])
        rod(f"sekop_{k}_gagang", (0, 0, 0.3), (0, -0.02, -0.75), 0.022, mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3), parent=s)
        box(f"sekop_{k}_daun", (0.24, 0.05, 0.3), (0, -0.05, -0.88), SKOP, parent=s, bevel=0.01)
        blob = sphere(f"sekop_{k}_lumpur", 0.13, (0, -0.1, -0.86), mat("lumpur_sekop", "#5a5048", rough=0.95), scale=(1, 0.6, 0.9), parent=s)
        OBJ["sekop"][k] = (s, blob)
    sk = empty("sikat", (0, 0, 0), TKH["juru"]["handR"])
    rod("sikat_gagang", (0, 0, 0.25), (0, -0.02, -0.85), 0.02, mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3), parent=sk)
    box("sikat_bulu", (0.35, 0.1, 0.06), (0, -0.03, -0.9), mat("bulu_sikat", "#c9b07a", rough=0.95), parent=sk, bevel=0.01)
    OBJ["sikat"] = sk


def tangan_netral(*keys):
    return {k: v for k, v in TK.NETRAL_POSE.items() if k[:2] in ("sh", "el")}


# ================================================================ shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


POS_LOC, POS_ROT = {}, {}                  # gerak kapal per shot: {shot: [(u, nilai)]}
RODA = []                                  # (frame, sudut) kemudi


@shot
def s_4c():
    """Loudon berlayar di laut siang, asap cerobong, Lindemann kecil di kemudi (judul di atas)."""
    n = "4c"
    POS_LOC[n] = [(0.0, (-8, 0, 0)), (1.0, (6, 0, 0))]
    atur(n, cap=dict(loc=(6.78, 0, RZ), rz=math.pi / 2, pose=dict(shL=(-1.05, 0.12, 0), elL=0.55, shR=(-1.05, 0.12, 0), elR=0.55)),
         juru=dict(loc=(15.0, -1.4, DK), rz=0.3), kelasi=dict(loc=(-13.0, 3.35, DK), rz=math.pi, pose=dict(spine=(0.15, 0, 0))),
         ibu=dict(loc=(-8.6, 3.4, DK), rz=math.pi, ekspr="senyum"), anak=dict(loc=(-8.0, 3.45, DK), rz=math.pi, ekspr="senyum"),
         dagang=dict(loc=(-4.6, 3.3, DK), rz=math.pi * 0.9), pejabat=dict(loc=(-10.6, 3.2, DK), rz=math.pi * 1.1))
    pose(TKH["anak"], fr(n, 0.3), dur=8, shR=(-2.2, 0.3, 0), elR=0.3)          # anak menunjuk laut
    lihat(TKH["ibu"], fr(n, 0.35), yaw=-0.4, pitch=0.3)
    cam(n, (-10, 50, 7), (-7, 0, 5.5), 28, keys_loc=[(1.0, (4, 48.5, 7.2))], keys_tgt=[(1.0, (6, 0, 5.2))], goyang=0.0015)


@shot
def s_7a():
    """Lindemann di anjungan memeriksa jam saku, menutupnya, mengangguk ke kelasi."""
    n = "7a"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(6.55, -2.25, RZ), rz=0.0, pose=dict(shL=(-0.9, 0.05, 0.3), elL=1.6), lihat=(-0.2, 0.5), ekspr="fokus"),
         juru=dict(loc=(4.6, -2.4, RZ), rz=math.pi / 2, lihat=(0.1, 0.0)),
         kuli1=dict(loc=(-18.2, -6.1, PZ), rz=0.2), kuli2=dict(loc=(-27.0, -6.6, PZ), rz=-math.pi / 2),
         ibu=dict(loc=(-13.6, -6.3, PZ), rz=math.pi / 2, ekspr="senyum", pose=dict(elL=0.1)), anak=dict(loc=(-14.3, -6.0, PZ), rz=math.pi / 2),
         dagang=dict(loc=(-16.5, -6.3, PZ), rz=math.pi / 2, pose=dict(elR=0.1)), pejabat=dict(loc=(-11.8, -5.9, PZ), rz=math.pi / 2))
    cap = TKH["cap"]; f1 = K(n, "biasa") - 6
    pose(cap, f1, dur=8, shL=(-0.15, 0.05, 0), elL=0.3)
    lihat_ke(cap, f1 + 2, (4.6, -2.4, RZ + 1.3), dur=10)
    ekspresi(cap, f1 + 4, "netral", dur=6)
    angguk(cap, f1 + 16)
    angguk(TKH["juru"], f1 + 22, 0.22)
    jalan_ke(TKH["kuli2"], a + 10, b, (-27.0, -6.6, PZ), (-20.5, -6.7, PZ), putar_dulu=False)
    cam(n, (5.4, -6.9, 6.1), (5.9, -2.2, 5.85), 40, keys_loc=[(1.0, (5.5, -6.7, 6.08))], goyang=0.0012)


@shot
def s_7b():
    """Penumpang naik tangga kapal: pejabat berjas putih, ibu berkeranjang dan anak, pedagang."""
    n = "7b"; a, b, _ = RANGE[n]
    up = math.pi                                                       # menghadap +Y (naik tangga)
    atur(n, pejabat=dict(loc=(-10.65, -4.6, PZ + 0.2), rz=up), ibu=dict(loc=(-13.4, -6.3, PZ), rz=math.pi / 2, ekspr="senyum"),
         anak=dict(loc=(-14.1, -6.2, PZ), rz=math.pi / 2, ekspr="senyum"), dagang=dict(loc=(-16.6, -6.3, PZ), rz=math.pi / 2, ekspr="senyum"),
         juru=dict(loc=(-9.95, -3.35, DK), rz=-0.3, ekspr="senyum"), cap=dict(loc=(5.6, -1.58, RZ), rz=0.0),
         kuli1=dict(loc=(-18.2, -6.1, PZ), rz=0.2), kuli2=dict(loc=(-20.5, -6.7, PZ), rz=-math.pi / 2))
    pj, ib, an, dg = (TKH[k] for k in ("pejabat", "ibu", "anak", "dagang"))
    jalan(pj, a + 2, a + 22, (-10.65, -4.6, PZ + 0.2), (-10.65, -3.45, DK), langkah=7)
    jalan_ke(pj, a + 30, a + 70, (-10.65, -3.45, DK), (-8.6, -1.2, DK))
    jalan(ib, a + 2, a + 38, (-13.4, -6.3, PZ), (-10.65, -5.35, PZ), langkah=8, lengan=False)
    jalan_ke(ib, a + 46, a + 72, (-10.65, -5.35, PZ), (-10.65, -3.5, DK), lengan=False)
    jalan_ke(ib, a + 82, b, (-10.65, -3.5, DK), (-9.7, -2.3, DK), lengan=False)
    jalan(an, a + 10, a + 46, (-14.1, -6.2, PZ), (-11.2, -5.5, PZ), langkah=6)
    jalan_ke(an, a + 56, a + 82, (-11.2, -5.5, PZ), (-10.8, -3.7, DK), langkah=6)
    jalan(dg, a + 20, b - 8, (-16.6, -6.3, PZ), (-12.0, -6.1, PZ), langkah=8, lengan=False)
    lihat_ke(TKH["juru"], a + 40, (-10.65, -5.0, DK + 0.8))
    raih(TKH["juru"], "L", (-10.5, -3.72, DK + 0.95), a + 50, dur=10)           # mengulurkan tangan ke ibu
    pose(TKH["juru"], a + 84, dur=10, shL=(0, 0, 0), elL=0.12)
    cam(n, (-7.2, 0.9, 3.55), (-11.0, -4.6, 2.8), 24, keys_loc=[(1.0, (-7.4, 0.6, 3.5))], parent=OBJ["kapal"], target_parent=OBJ["kapal"],
        goyang=0.0015)


@shot
def s_7c():
    """Tangan Lindemann menulis di buku kapal: jam & tanggal di pinggir, dua hal aneh (awan putih, laut naik-turun)."""
    n = "7c"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(5.86, -1.66, RZ), rz=0.0, pose=dict(spine=(0.42, 0, 0), neck=(0.45, 0, 0)), ekspr="fokus"))
    cap = TKH["cap"]
    raih(cap, "R", (5.88, -1.99, RZ + 0.765), a - 1, dur=1, tahan=False, titik=(0, -0.03, -0.06))   # tangan kiri menahan tepi halaman
    tulis(cap, a + 10, b - 8, 1.0, 3.92, sisi="L")
    focus = empty("fokus_buku", (5.7, -2.05, RZ + 0.75), OBJ["kapal"])
    cam(n, (4.2, -2.35, 6.05), (5.65, -2.08, 5.5), 55, keys_loc=[(1.0, (4.28, -2.3, 6.02))], dof=(focus, 2.8), parent=OBJ["kapal"],
        target_parent=OBJ["kapal"], goyang=0.0008)


@shot
def s_7d():
    """Lindemann menurunkan teropong: jauh di arah gunung, awan putih naik."""
    n = "7d"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(6.3, 2.35, RZ), rz=math.pi, pose=dict(neck=(-0.08, 0, 0)), ekspr="fokus"))
    cap = TKH["cap"]; S = OBJ["kapal"]
    BR = mat("kuningan", "#c99a3e", rough=0.3, metal=0.8)
    tp = empty("teropong", (0, 0, 0), S); tp.rotation_mode = "QUATERNION"
    for i, (y, r_, h) in enumerate(((0.06, 0.022, 0.12), (0.2, 0.028, 0.18), (0.36, 0.034, 0.18))):
        G(cyl(f"teropong{i}", r_, h, (0, -y, 0), BR, rot=(math.pi / 2, 0, 0), parent=tp), 0.004)
    OBJ["teropong"] = tp
    mh = lambda f: m_rantai(cap["head"], f, S)
    def pose_tp(f, u):
        m = mh(f); mata = m @ Vector((0.122, -0.31, 0.045)); maju = (m.to_3x3() @ Vector((0, -1, 0))).normalized()
        mr = m_rantai(cap["root"], f, S)
        turun = mr @ Vector((0.2, -0.2, 0.72)); arah_t = (mr.to_3x3() @ Vector((0.1, -0.6, -0.8))).normalized()
        p = mata.lerp(turun, u); d = maju.lerp(arah_t, u).normalized()
        return p + d * 0.2, d
    GRIP = (0, -0.02, -0.06)
    awal = None
    for f, u in ((a, 0.0), (a + 7, 0.0), (a + 10, 0.2), (a + 13, 0.5), (a + 16, 0.8), (a + 20, 1.0)):
        tgt, d = pose_tp(f, u)
        p, _ = ik(cap, "R", tgt, f, GRIP, awal)
        IKLOG.pop()                                    # lengan kartun pendek: teropong mengikuti tangan, bukan sebaliknya
        pose(cap, f - (1 if f == a else 3), dur=1 if f == a else 3, overshoot=0, tahan=f != a, shR=(p[0], p[1], 0), elR=p[2])
        awal = p
        grip = fk(cap, "R", p, f, GRIP)
        tp.location = grip - d * 0.2; tp.rotation_quaternion = d.to_track_quat("-Y", "Z")
        tp.keyframe_insert("location", frame=f); tp.keyframe_insert("rotation_quaternion", frame=f)
    ekspresi(cap, a + 12, "terpana", dur=8)
    lihat(cap, a + 12, yaw=0.0, pitch=-0.2, dur=10)
    cam(n, (6.85, 1.5, 6.05), (VX, VY, 250), 50, keys_loc=[(1.0, (7.0, 0.9, 6.25))], keys_lens=[(0.25, 50), (0.75, 30)],
        parent=S, goyang=0.001)


@shot
def s_7e():
    """Air di lorong antara lambung dan dermaga naik-turun tak beraturan; perahu kecil terayun di ujung."""
    n = "7e"
    # kamera di atas puncak ombak (dulu z 0,75: air naik sampai ±1,5 → 30 frame pertama kamera di bawah air)
    cam(n, (-1.2, -4.42, 1.95), (-25.5, -3.6, -2.2), 35, keys_loc=[(1.0, (-1.6, -4.42, 1.9))], goyang=0.002)


@shot
def s_7f():
    """Lindemann memberi aba-aba; tali dilepas; Loudon berangkat dengan asap tebal."""
    n = "7f"; a, b, _ = RANGE[n]
    POS_LOC[n] = [(0.0, (0, 0, 0)), (0.5, (0, 0, 0)), (1.0, (13, 2.2, 0))]
    POS_ROT[n] = [(0.0, (0, 0, 0)), (0.5, (0, 0, 0)), (1.0, (0, 0, 0.08))]
    atur(n, cap=dict(loc=(6.78, 0, RZ), rz=math.pi / 2), kuli1=dict(loc=(-18.2, -6.0, PZ), rz=0.0), kuli2=dict(loc=(12.0, -6.0, PZ), rz=0.0),
         ibu=dict(loc=(-6.2, -3.5, DK), rz=0.0, ekspr="senyum"), anak=dict(loc=(-5.6, -3.45, DK), rz=0.0, ekspr="senyum"),
         pejabat=dict(loc=(-3.0, -3.45, DK), rz=0.0), dagang=dict(loc=(-8.0, -3.45, DK), rz=0.0),
         juru=dict(loc=(15.0, -2.6, DK), rz=0.0), kelasi=dict(loc=(-16.5, -3.0, DK), rz=0.0))
    cap = TKH["cap"]; fp = K(n, "Pukul")
    pose(cap, fp - 4, dur=8, shR=(-2.7, 0.3, 0), elR=0.15); pose(cap, fp + 22, dur=10, shR=(0, 0.05, 0), elR=0.12)
    ekspresi(cap, fp - 4, "tegang", dur=6, mu={"buka": 0.6})
    for k, fl in (("kuli1", fr(n, 0.2)), ("kuli2", fr(n, 0.26))):
        Pk = TKH[k]
        pose(Pk, fl, dur=8, spine=(0.6, 0, 0), knL=0.5, knR=0.5, tinggi=-0.08, shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0))
        pose(Pk, fl + 18, dur=8, spine=(0, 0, 0), knL=0, knR=0, tinggi=0, shL=(-2.2, 0.2, 0), shR=(-2.2, 0.2, 0), elL=0.2, elR=0.2)
        pose(Pk, fl + 34, dur=10, shL=(0, 0.05, 0), shR=(0, 0.05, 0), elL=0.12, elR=0.12)
    for o, f_ in zip(OBJ["tali"], (fr(n, 0.36), fr(n, 0.33))):
        tampil(o, antara("7a", "7f"))
        o.hide_render = False; o.keyframe_insert("hide_render", frame=f_ - 1); o.hide_render = True; o.keyframe_insert("hide_render", frame=f_)
        OBJ.setdefault("sembunyi_nanti", []).append((o, f_))
    for k, f_ in (("pejabat", fr(n, 0.45)), ("anak", fr(n, 0.5)), ("ibu", fr(n, 0.55))):       # melambai ke dermaga
        Pk = TKH[k]; pose(Pk, f_, dur=6, shR=(-2.6, 0.35, 0), elR=0.3)
        for j in range(4): pose(Pk, f_ + 8 + j * 8, dur=4, overshoot=0, shR=(-2.6, 0.35, 0.45 if j % 2 else -0.45))
    # peluit uap
    PT = mat("uap_peluit", "#f4f4f2", rough=0.8)
    for i in range(6):
        o = sphere(f"peluit{i}", 0.5, (4.6, 0, 10.9), PT, seg=12, parent=OBJ["kapal"]); f_ = fp + 6 + i * 2
        kunci(o, "location", [(f_, (4.6, 0, 10.9)), (f_ + 20, (4.0 - i * 0.6, 0, 12.5 + i * 0.4))])
        kunci(o, "scale", [(1, (0.001,) * 3), (f_ - 1, (0.001,) * 3), (f_, (0.6,) * 3), (f_ + 20, (2.2,) * 3), (f_ + 26, (0.001,) * 3)])
        tampil(o, [n])
    cam(n, (-25.5, -8.3, 3.3), (-4, 0, 5.2), 28, keys_tgt=[(1.0, (4, 1, 5.2))], goyang=0.0015)


@shot
def s_10a():
    """Senja: Loudon membuang jangkar di depan Telukbetung, lampu kota berkelip."""
    n = "10a"
    atur(n, kelasi=dict(loc=(16.3, -1.45, DK), rz=math.pi, pose=dict(spine=(0.3, 0, 0))), cap=dict(loc=(6.78, 0, RZ), rz=math.pi / 2),
         juru=dict(loc=(-4.0, -3.5, DK), rz=0.0), ibu=dict(loc=(-8.6, 3.4, DK), rz=math.pi), anak=dict(loc=(-8.0, 3.45, DK), rz=math.pi))
    fa = K(n, "jangkar")
    pose(TKH["kelasi"], fa - 8, dur=6, shR=(-1.2, 0.2, 0), elR=0.4, spine=(0.4, 0, 0))
    pose(TKH["kelasi"], fa + 4, dur=6, shR=(-0.3, 0.2, 0), elR=0.4, spine=(0.1, 0, 0))
    OBJ["jangkar_turun"] = [fa]
    cam(n, (31, 34, 3.2), (2, 0, 5.5), 30, keys_loc=[(1.0, (26, 28.5, 2.7))], keys_tgt=[(1.0, (4, 0, 4.8))], goyang=0.0015)


@shot
def s_10b():
    """Kelasi bersandar di pagar memandang ke darat: tak ada satu perahu pun datang."""
    n = "10b"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-3.0, -3.52, DK), rz=0.0, pose=dict(spine=(0.15, 0, 0)), ekspr="netral"),
         juru2=dict(loc=(-6.4, -3.5, DK), rz=0.05, pose=dict(spine=(0.12, 0, 0)), ekspr="netral"))
    for k in ("juru", "juru2"):
        Pk = TKH[k]; x = Pk["root"].location.x
        raih(Pk, "L", (x - 0.3, -3.9, 2.99), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06)); raih(Pk, "R", (x + 0.3, -3.9, 2.99), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06))
    ekspresi(TKH["juru2"], K(n, "tidak"), "khawatir", dur=8)
    lihat_ke(TKH["juru"], K(n, "perahu"), (-6.4, -3.5, DK + 1.3), dur=12)
    ekspresi(TKH["juru"], K(n, "perahu") + 6, "khawatir", dur=8)
    cam(n, (1.2, -3.0, 3.25), (-5.0, -4.6, 3.0), 40, keys_loc=[(1.0, (1.0, -3.05, 3.24))], parent=OBJ["kapal"], target_parent=OBJ["kapal"],
        goyang=0.0012)


@shot
def s_10c():
    """Langit selatan merah-cokelat dengan kilat; Lindemann memandang dari geladak."""
    n = "10c"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(-9.0, 3.4, DK), rz=math.pi, pose=dict(shL=(0.35, 0.05, 0), elL=0.9, shR=(0.35, 0.05, 0), elR=0.9),
                     lihat=(0.05, -0.3), ekspr="khawatir"),
         juru2=dict(loc=(-12.6, 3.3, DK), rz=math.pi * 0.95, lihat=(0, -0.35), ekspr="takut"))
    ekspresi(TKH["cap"], K(n, "normal"), "terpana", dur=10)
    kilat_kolom(OBJ["abu_malam_m"], [a + 14, a + 40, b - 14] + [fr("11a", 0.4), fr("12a", 0.3), fr("12a", 0.8)])
    cam(n, (-10.4, 0.2, 2.5), (VX, VY, 380), 20, parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_11a():
    """Tengah malam: sekoci berlentera didayung menjauhi Loudon ke darat."""
    n = "11a"; a, b, _ = RANGE[n]
    sk = OBJ["sekoci"]; root = sk["root"]; root.rotation_euler = (0, 0, -math.pi / 2)
    keys = []
    for f in range(a - 2, b + 3, 3):
        u = (f - a) / (b - a)
        keys.append(f)
        root.location = (-7.5 - 1.6 * u, -6.3 - 8.5 * u, 0.04 * math.sin(f * 0.21))
        root.rotation_euler = (0.035 * math.sin(f * 0.17), 0.02 * math.sin(f * 0.13 + 1), -math.pi / 2 + 0.06 * math.sin(f * 0.05))
        root.keyframe_insert("location", frame=f); root.keyframe_insert("rotation_euler", frame=f)
    duduk = dict(hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.45, knR=1.45)
    atur(n, kelasi_d=dict(loc=(0.0, 0, -0.09), rz=-math.pi / 2, pose=dict(duduk)), mualim_d=dict(loc=(-1.6, 0, -0.09), rz=math.pi / 2,
                                                                                               pose=dict(duduk, shR=(-0.6, 0.2, 0), elR=0.8)),
         juru=dict(loc=(-6.4, -3.45, DK), rz=0.1, pose=dict(spine=(0.15, 0, 0), shL=(-1.2, 0.1, 0), shR=(-1.2, 0.1, 0), elL=0.4, elR=0.4)))
    kd = TKH["kelasi_d"]; per = 40
    for f in range(a - 6, b + 2, per):
        pose(kd, f, dur=14, overshoot=0, spine=(-0.2, 0, 0), shL=(-0.8, 0.3, 0), shR=(-0.8, 0.3, 0), elL=1.6, elR=1.6)
        pose(kd, f + 16, dur=22, overshoot=0, spine=(0.4, 0, 0), shL=(-1.4, 0.2, 0), shR=(-1.4, 0.2, 0), elL=0.15, elR=0.15)
        for p, sy in sk["piv"]:
            for df, th, ph in ((0, -0.5, 0.0), (14, 0.5, 0.0), (18, 0.5, 0.25), (36, -0.5, 0.25), (40, -0.5, 0.0)):
                p.rotation_euler = (sy * ph, 0, sy * th); p.keyframe_insert("rotation_euler", frame=f + df)
    cam(n, (-5.4, -3.1, 3.95), (-8.0, -11.0, 0.4), 28, keys_tgt=[(1.0, (-8.8, -14.0, 0.4))], parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_11c():
    """Mualim basah kuyup melapor ke Lindemann di bawah lentera: tidak bisa mendarat, arus kuat, ombak tinggi."""
    n = "11c"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(-7.0, 1.55, DK), rz=0.0, ekspr="fokus"), mualim=dict(loc=(-7.0, 0.35, DK), rz=math.pi, ekspr="khawatir"))
    cap, mu = TKH["cap"], TKH["mualim"]
    bicara(mu, a + 4, b - 6, "khawatir", buka=0.55, seed=4)
    fk1 = K(n, "tidak"); pose(mu, fk1, dur=4, overshoot=0, neck=(0, 0, 0.25)); pose(mu, fk1 + 5, dur=4, overshoot=0, neck=(0, 0, -0.25))
    pose(mu, fk1 + 10, dur=4, neck=(0, 0, 0))
    # v2: shot ini berakhir sebelum "Arusnya…" (arus & ombak tampil di 11b/11d) → isyarat pada "tidak bisa mendarat"
    fa = K(n, "mendarat"); pose(mu, fa - 2, dur=8, shR=(-1.2, 1.0, 0), elR=0.4)                # menunjuk ke darat
    fo = min(fa + 18, b - 22); pose(mu, fo - 2, dur=8, shR=(-2.4, 0.5, 0), elR=0.5)           # tinggi ombak
    pose(mu, b - 16, dur=10, shR=(0, 0.05, 0), elR=0.12)
    ekspresi(cap, fa, "khawatir", dur=8)
    lihat_ke(cap, fa + 4, (-7.0, -12.0, 1.0), dur=10); lihat_ke(cap, fo + 6, (-7.0, 0.35, DK + 1.3), dur=10)
    angguk(cap, b - 20)
    # air menetes dari mualim
    AIR = mat("tetes_air", "#cfe6f0", rough=0.1)
    for i, (x, y, z) in enumerate(((0.3, 0.0, 0.8), (-0.3, 0.0, 0.8), (0.2, -0.15, 1.62), (-0.18, 0.1, 1.6), (0.05, -0.2, 0.55), (-0.25, 0.05, 0.6))):
        o = sphere(f"tetes_mualim{i}", 0.014, (x, y, z), AIR, scale=(1, 1, 1.6), seg=8, parent=mu["root"])
        keys = [(a - 1, (x, y, z))]
        f = a + (i * 7) % 20
        while f < b:
            keys += [(f, (x, y, z)), (f + 9, (x, y, 0.0))]; f += 18 + (i * 5) % 9
        for f_, p in keys:
            o.location = p; o.keyframe_insert("location", frame=f_)
        for fc in o.animation_data.action.fcurves:
            for kp in fc.keyframe_points: kp.interpolation = "CONSTANT" if kp.co[1] == 0.0 else "LINEAR"
        tampil(o, [n])
    isi(n, (-4.2, 2.6, 4.6), (-7.0, 0.95, 3.3), 220, 2.5)
    cam(n, (-3.7, 0.95, 3.55), (-7.0, 0.95, 3.3), 45, keys_loc=[(1.0, (-3.85, 0.95, 3.52))], parent=OBJ["kapal"], target_parent=OBJ["kapal"],
        goyang=0.001)


@shot
def s_12a():
    """Lindemann sendirian di pagar, lentera, memandang kota yang gelap; kamera mendorong pelan sampai ke mata."""
    n = "12a"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(-3.2, -3.52, DK), rz=0.0, pose=dict(spine=(0.1, 0, 0)), lihat=(0.0, 0.08), ekspr="khawatir", ubah=dict(kl=-1.1)))
    cap = TKH["cap"]
    raih(cap, "L", (-3.5, -3.92, 2.99), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06)); raih(cap, "R", (-2.9, -3.92, 2.99), a - 1, dur=1, tahan=False, titik=(0, -0.02, -0.06))
    fp = K(n, "belum"); ekspresi(cap, fp, "khawatir", dur=12, kl=-1.0, an=0.006)
    lihat(cap, fp + 10, yaw=0.0, pitch=-0.05, dur=16)
    head = empty("fokus_12a", (0, -0.1, 0.0), cap["head"])
    isi(n, (-1.6, -5.4, 4.0), (-3.2, -3.6, 3.4), 160, 2.0)
    cam(n, (-3.05, -7.6, 3.62), (-3.2, -3.55, 3.4), 50, keys_loc=[(1.0, (-3.15, -4.8, 3.44))], dof=(head, 2.8), parent=OBJ["kapal"],
        target_parent=OBJ["kapal"], goyang=0.0008)


@shot
def s_14a():
    """07.00: dari anjungan, laut sangat tinggi bergulung masuk ke teluk (balik bahu Lindemann)."""
    n = "14a"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(7.0, 2.5, RZ), rz=math.pi, pose=dict(spine=(0.08, 0, 0)), ekspr="terpana"))
    cap = TKH["cap"]
    raih(cap, "L", (7.3, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False); raih(cap, "R", (6.7, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False)
    cam(n, (6.45, 0.9, 6.6), (10, 220, 6), 28, parent=OBJ["kapal"], goyang=0.002)


@shot
def s_14c():
    """Wajah Lindemann tak berdaya; kelasi mencengkeram pagar di belakang."""
    n = "14c"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(7.0, 2.5, RZ), rz=math.pi, lihat=(0.1, -0.05), ekspr="khawatir", ubah=dict(mu={"sedih": 0.5, "buka": 0.25})),
         juru=dict(loc=(5.3, 2.5, RZ), rz=math.pi, pose=dict(spine=(0.2, 0, 0), knL=0.25, knR=0.25), ekspr="takut"))
    cap, ju = TKH["cap"], TKH["juru"]
    raih(cap, "L", (7.3, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False); raih(cap, "R", (6.7, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False)
    raih(ju, "L", (5.6, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False); raih(ju, "R", (5.0, 2.82, RZ + 0.85), a - 1, dur=1, tahan=False)
    lihat(cap, fr(n, 0.55), yaw=0.05, pitch=0.25, dur=14)
    head = empty("fokus_14c", (0, -0.1, 0.0), cap["head"])
    cam(n, (7.1, 4.45, 6.0), (7.0, 2.6, 6.0), 50, dof=(head, 2.8), parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.002)


@shot
def s_14d():
    """07.30: rantai jangkar naik, Loudon berbalik menuju Anyer, asap tebal (dari haluan)."""
    n = "14d"; a, b, _ = RANGE[n]
    POS_LOC[n] = [(0.0, (0, 0, 0)), (0.45, (0, 0, 0)), (1.0, (5, 4, 0))]
    POS_ROT[n] = [(0.0, (0, 0, 0)), (0.45, (0, 0, 0)), (1.0, (0, 0, 0.75))]
    atur(n, kelasi=dict(loc=(16.0, -1.4, DK), rz=math.pi, pose=dict(spine=(0.35, 0, 0))), juru2=dict(loc=(16.0, 1.4, DK), rz=0.0,
                                                                                                    pose=dict(spine=(0.35, 0, 0))),
         cap=dict(loc=(6.78, 0, RZ), rz=math.pi / 2))
    for k, fase in (("kelasi", 0), ("juru2", 12)):
        Pk = TKH[k]
        for f in range(a + 2 + fase, fr(n, 0.5), 24):
            pose(Pk, f, dur=10, overshoot=0, spine=(0.5, 0, 0), shL=(-0.6, 0.15, 0), shR=(-0.6, 0.15, 0), elL=0.3, elR=0.3)
            pose(Pk, f + 12, dur=10, overshoot=0, spine=(0.15, 0, 0), shL=(-1.5, 0.15, 0), shR=(-1.5, 0.15, 0), elL=1.0, elR=1.0)
    cam(n, (20.5, -3.0, 4.4), (16.8, 1.2, 2.8), 35, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_16c():
    """Geladak Norham Castle: gendang telinga awak pecah — menutup telinga, kesakitan."""
    n = "16c"; a, b, _ = RANGE[n]
    atur(n, n1=dict(loc=(-2.2, 1.0, DK), rz=2.0, pose=dict(spine=(0.3, 0, 0), shL=(-0.9, 0.1, 0), shR=(-0.9, 0.1, 0), elL=0.8, elR=0.8)),
         n2=dict(loc=(-3.6, -0.6, DK), rz=1.2, lihat=(0.3, -0.2)), n3=dict(loc=(-1.0, -1.0, DK), rz=1.6))
    f0 = K(n, "gendang") - 4
    for i, k in enumerate(("n2", "n1", "n3")):
        Pk = TKH[k]; f = f0 + i * 2
        ekspresi(Pk, f, "meringis", dur=3)
        pose(Pk, f, dur=4, overshoot=0, spine=(0.3, 0, 0), knL=0.4, knR=0.4, tinggi=-0.08, neck=(0.25, 0, 0))
        for s in ("L", "R"):
            sx = -1 if s == "L" else 1
            tgt = titik_kepala(Pk, (sx * 0.36, 0.0, 0.0), f + 4)
            raih(Pk, s, tgt, f, dur=4, titik=(0, -0.02, -0.05))
        for j in range(5):                                            # menggeleng kesakitan
            pose(Pk, f + 12 + j * 9, dur=5, overshoot=0, neck=(0.25, 0, 0.18 if j % 2 else -0.18))
    pose(TKH["n2"], f0 + 40, dur=14, knL=0.9, knR=0.9, tinggi=-0.3, spine=(0.5, 0, 0))     # jatuh berlutut
    c, _, _ = cam(n, (1.7, 0.0, 3.65), (-2.2, 0.1, 3.2), 35, parent=OBJ["NH"]["root"], target_parent=OBJ["NH"]["root"], goyang=0.0015)
    getar(c, f0, 0.025, 14)


@shot
def s_23a():
    """10.00: hujan abu tebal, jangkar diturunkan di tengah teluk, awak menutup mulut dengan kain."""
    n = "23a"; a, b, _ = RANGE[n]
    tunduk = dict(spine=(0.15, 0, 0), neck=(0.25, 0, 0))
    atur(n, juru=dict(loc=(-8.2, -1.3, DK), rz=math.pi / 2, pose=tunduk, ekspr="meringis"),
         juru2=dict(loc=(-10.4, 1.4, DK), rz=1.2, pose=tunduk, ekspr="meringis"),
         kelasi=dict(loc=(16.3, -1.45, DK), rz=math.pi, pose=dict(spine=(0.3, 0, 0))), cap=dict(loc=(6.78, 0, RZ), rz=math.pi / 2),
         mualim=dict(loc=(-4.6, 2.0, DK), rz=math.pi / 2, pose=dict(shR=(-2.4, 0.4, 0), elR=1.8)))
    for k in ("juru", "juru2"):
        Pk = TKH[k]
        raih(Pk, "R", titik_kepala(Pk, (0, -0.37, -0.15), a), a - 1, dur=1, tahan=False, titik=(0, -0.06, -0.06))
        for j in range(3):                                            # batuk
            f = a + 30 + j * 55 + (12 if k == "juru2" else 0)
            pose(Pk, f, dur=3, overshoot=0, spine=(0.35, 0, 0)); pose(Pk, f + 5, dur=6, overshoot=0, spine=(0.15, 0, 0))
    fa = K(n, "membuang"); OBJ["jangkar_turun"].append(fa)
    pose(TKH["kelasi"], fa - 8, dur=6, shR=(-1.2, 0.2, 0), elR=0.4, spine=(0.4, 0, 0))
    cam(n, (-17.6, -2.9, 5.1), (2.0, 0.6, 3.1), 24, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.0015)


@shot
def s_23b():
    """Langit gelap total; lentera dinyalakan satu per satu dengan galah api."""
    n = "23b"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-6.0, 1.15, DK), rz=0.0, ekspr="fokus"), juru2=dict(loc=(-14.2, -0.9, DK), rz=0.0, ekspr="fokus"))
    nyala = {0: a + 18, 1: a + 30, 4: a + 44, 2: a + 56, 3: a + 62, 5: a + 66, 6: a + 70}
    OBJ["nyala_23b"] = nyala
    S = OBJ["kapal"]; API = mat("api_galah", "#ffd27a", emit="#ffb040", strength=40)
    for k, li in (("juru", 0), ("juru2", 1)):
        Pk = TKH[k]; lt = OBJ[f"lentera{li}"]["root"].location
        g = empty(f"galah_{k}", (0, 0, 0), S); g.rotation_mode = "QUATERNION"
        rod(f"galah_{k}_batang", (0, 0, 0), (0, 0, 1.25), 0.018, mat_textured("wood", "#9c6b3f", "#74492a", "wood", 3), parent=g)
        sphere(f"galah_{k}_api", 0.05, (0, 0, 1.3), API, seg=10, parent=g)
        ujung = Vector((lt.x, lt.y, lt.z - 0.2))
        fn = nyala[li]; awal = None
        for f, u in ((a, 0.0), (fn - 10, 0.0), (fn - 4, 1.0), (fn + 6, 1.0), (fn + 14, 0.0)):
            mr = m_rantai(Pk["root"], f, S)
            base_bawah = mr @ Vector((0.25, -0.25, 0.75)); ujung_bawah = base_bawah + Vector((0, 0, 1.25))
            base_atas = mr @ Vector((0.2, -0.3, 1.05)); d_atas = (ujung - base_atas).normalized(); base_atas = ujung - d_atas * 1.3
            base = base_bawah.lerp(base_atas, u); d = (ujung_bawah - base_bawah).normalized().lerp(d_atas, u).normalized()
            g.location = base; g.rotation_quaternion = d.to_track_quat("Z", "Y")
            g.keyframe_insert("location", frame=f); g.keyframe_insert("rotation_quaternion", frame=f)
            p, _ = ik(Pk, "R", base + d * 0.15, f, (0, -0.02, -0.05), awal); awal = p
            pose(Pk, f - (1 if f == a else 6), dur=1 if f == a else 6, overshoot=0, tahan=f != a, shR=(p[0], p[1], 0), elR=p[2])
        lihat_ke(Pk, fn - 14, ujung, dur=8)
        tampil(g, [n])
    isi(n, (-2.0, 3.0, 4.2), (-8.0, -0.5, 3.4), 120, 3.0)
    cam(n, (-1.4, 2.7, 3.55), (-9.0, -0.6, 3.6), 35, parent=S, target_parent=S, goyang=0.0012)


@shot
def s_23c():
    """Lindemann menulis di buku kapal di bawah lentera: gelapnya seperti malam yang sangat gelap."""
    n = "23c"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(5.6, -1.66, RZ), rz=0.0, pose=dict(spine=(0.42, 0, 0), neck=(0.45, 0, 0)), ekspr="tegang"))
    cap = TKH["cap"]
    raih(cap, "R", ujung_pena(10.0) + Vector((-0.05, 0.03, -0.02)), a, dur=4, titik=(0, -0.03, -0.06))
    tulis(cap, a + 10, b - 10, 11.0, 11.96, sisi="L", kata=4)
    isi(n, (4.6, -3.4, 6.6), (5.5, -1.9, 5.8), 60, 1.5)
    head = empty("fokus_23c", (0, -0.1, 0.0), cap["head"])
    cam(n, (4.45, -3.55, 6.25), (5.55, -1.9, 5.6), 40, dof=(head, 4.0), parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.0012)


@shot
def s_24a():
    """Angin badai, lentera berayun, dinding air naik di depan haluan (sudut rendah dari geladak depan)."""
    n = "24a"; a, b, _ = RANGE[n]
    atur(n, kelasi=dict(loc=(16.0, -1.22, DK), rz=math.pi, pose=dict(spine=(0.3, 0, 0), knL=0.35, knR=0.35, tinggi=-0.07),
                        lihat=(0.7, -0.1), ekspr="takut"))
    kl = TKH["kelasi"]
    raih(kl, "L", (16.22, -0.84, 3.0), a - 1, dur=1, tahan=False); raih(kl, "R", (15.78, -0.84, 3.0), a - 1, dur=1, tahan=False)
    for f in (a + 18, fr(n, 0.75)): kilat(f, 12)
    isi(n, (13.5, -2.5, 4.6), (16.0, -1.2, 3.0), 180, 2.5)
    cam(n, (12.8, -2.6, 3.0), (60, 12.0, 9.0), 20, parent=OBJ["kapal"], goyang=0.003)


@shot
def s_24b():
    """Lindemann memutar kemudi sekuat tenaga, berteriak memberi aba (getar kamera)."""
    n = "24b"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(6.84, 0, RZ), rz=math.pi / 2, pose=dict(spine=(0.15, 0, 0), knL=0.2, knR=0.2), ekspr="tegang"))
    cap = TKH["cap"]; roda = OBJ["roda"]; hub = roda.location
    sudut = lambda f: -2.4 * min(1.0, max(0.0, (f - a - 4) / (b - a - 10))) ** 0.8
    RODA.extend([(a - 1, 0.0), (a + 4, 0.0)] + [(f, sudut(f)) for f in range(a + 6, b + 1, 4)])
    awal = {"L": None, "R": None}; pegang = {"L": 2.9, "R": 1.2}                     # sudut genggam awal di roda
    for f in range(a, b + 1, 3):
        for s in ("L", "R"):
            th = pegang[s] + sudut(f)
            if s == "R" and th < -0.2: pegang[s] += 1.6; th += 1.6                    # genggam ulang
            if s == "L" and th < 1.5: pegang[s] += 1.5; th += 1.5
            tgt = hub + Vector((-0.03, 0.38 * math.cos(th), 0.38 * math.sin(th)))
            p, _ = ik(cap, s, tgt, f, (0, -0.03, -0.06), awal[s]); awal[s] = p
            pose(cap, f - (1 if f == a else 3), dur=1 if f == a else 3, overshoot=0, tahan=f != a, **{"sh" + s: (p[0], p[1], 0), "el" + s: p[2]})
    bicara(cap, a + 8, b - 4, "tegang", buka=0.85, laju=6, seed=9)
    lihat(cap, fr(n, 0.35), yaw=1.1, pitch=0.1, dur=8); lihat(cap, fr(n, 0.7), yaw=0.0, pitch=0.0, dur=8)
    c, _, _ = cam(n, (7.3, 2.9, 6.1), (6.7, 0.0, 5.95), 35, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.004)
    for f in range(a + 6, b - 8, 22): getar(c, f, 0.015, 10)
    isi(n, (8.6, 2.2, 6.6), (6.78, 0, 5.9), 160, 2.0)
    pc = percik("percik24b", (19.5, 0, 2.6), fr(n, 0.85), n=22, r=0.5, sebar=6, tinggi=7, lama=30, parent=OBJ["kapal"])
    for o in pc: tampil(o, ["24b", "25a"])


@shot
def s_25a():
    """Loudon mendaki punggung gelombang, haluan menunjuk langit, lalu turun (kamera di laut ikut terangkat)."""
    n = "25a"; a, b, _ = RANGE[n]
    kilat(fr(n, 0.2), 6)
    c, r, t = cam(n, (-4, 60, 4.5), (0, 0, 6), 24, parent=None, target_parent=OBJ["gy"], goyang=0.003)
    for f in range(a, b + 1, 2):
        c_, H = _interp(GEL["gel24"]["keys"], f)
        r.location = (-4 + 0.03 * (f - a), 60, 4.5 + H * profil_gel(-4 - c_) * 0.9); r.keyframe_insert("location", frame=f)


@shot
def s_25b():
    """Kelasi menggiring penumpang turun lewat palka."""
    n = "25b"; a, b, _ = RANGE[n]
    w = -math.pi / 2                                                   # menghadap −X (ke palka)
    atur(n, ibu=dict(loc=(-10.3, -0.35, DK), rz=w, ekspr="takut", pose=dict(shR=(-1.0, 0.3, 0), elR=1.2)),
         anak=dict(loc=(-9.7, 0.4, DK), rz=w, ekspr="takut"), dagang=dict(loc=(-8.8, -0.5, DK), rz=w, ekspr="khawatir", pose=dict(elR=0.1)),
         pejabat=dict(loc=(-8.2, 0.6, DK), rz=w, ekspr="takut"),
         juru=dict(loc=(-11.2, 1.35, DK), rz=0.45, ekspr="tegang"), kelasi=dict(loc=(-12.9, -1.3, DK), rz=-2.4, ekspr="tegang"))
    def turun(k, f0, f1, p0, f2):
        Pk = TKH[k]
        jalan(Pk, f0, f1, p0, (-11.0, 0.0, DK), langkah=6, lengan=k != "dagang")
        kunci(Pk["root"], "location", [(f1 + 2, (-11.0, 0.0, DK)), (f1 + 7, (-11.5, 0.0, DK + 0.22)), (f2, (-12.3, 0.0, DK - 1.9))])
    turun("ibu", a + 1, a + 12, (-10.3, -0.35, DK), a + 34)
    turun("anak", a + 4, a + 18, (-9.7, 0.4, DK), a + 40)
    turun("dagang", a + 12, a + 34, (-8.8, -0.5, DK), a + 56)
    turun("pejabat", a + 28, a + 52, (-8.2, 0.6, DK), b + 14)
    ju = TKH["juru"]
    for j in range(3):
        pose(ju, a + 4 + j * 20, dur=8, shR=(-1.2, 1.1, 0), elR=0.3); pose(ju, a + 14 + j * 20, dur=8, shR=(-1.0, 0.2, -0.5), elR=0.9)
    bicara(ju, a + 4, b - 4, "tegang", buka=0.8, seed=6)
    isi(n, (-7.6, 3.2, 4.8), (-11.0, 0.0, 3.0), 160, 3.0)
    cam(n, (-8.0, 3.1, 4.05), (-12.1, -0.1, 2.55), 35, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.003)


@shot
def s_26a():
    """Batu apung hangat berjatuhan, memantul di papan geladak (dekat, rendah)."""
    n = "26a"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-9.4, 1.3, DK), rz=-2.2, pose=dict(shL=(-2.5, 0.35, 0), shR=(-2.5, 0.35, 0), elL=1.9, elR=1.9, spine=(0.2, 0, 0)),
                      ekspr="meringis"))
    APU = mat("batu_apung_hangat", "#b8ae9a", rough=0.95, emit="#ff7a3a", strength=0.35)
    rr = random.Random(26); S = OBJ["kapal"]
    for i in range(46):
        x = rr.uniform(-9.5, -4.8); y = rr.uniform(-1.4, 2.3); s = rr.uniform(0.03, 0.08)
        o = sphere(f"apung{i}", 1.0, (x, y, DK + 8), APU, scale=(s * 1.2, s, s * 0.8), seg=8, parent=S)
        t0 = a + rr.randint(-10, int((b - a) * 0.85)); jatuh = 18
        x2, y2 = x + rr.uniform(-0.4, 0.4), y + rr.uniform(-0.4, 0.4)
        keys = [(a - 1, (x, y, DK + 9)), (t0 - jatuh, (x, y, DK + 9)), (t0, (x, y, DK + s * 0.8)),
                (t0 + 5, ((x + x2) / 2, (y + y2) / 2, DK + 0.25)), (t0 + 10, (x2, y2, DK + s * 0.8)),
                (t0 + 13, (x2 + (x2 - x) * 0.2, y2 + (y2 - y) * 0.2, DK + 0.06)), (t0 + 16, (x2 + (x2 - x) * 0.3, y2 + (y2 - y) * 0.3, DK + s * 0.8))]
        for f_, p in keys:
            o.location = p; o.keyframe_insert("location", frame=f_)
        tampil(o, [n])
    focus = empty("fokus_26a", (-6.6, 0.6, DK + 0.1), S)
    isi(n, (-3.0, 2.6, 3.6), (-7.0, 0.4, 2.1), 140, 2.5)
    cam(n, (-4.0, 2.2, 2.95), (-7.1, 0.35, 2.1), 45, dof=(focus, 4.0), parent=S, target_parent=S, goyang=0.002)


@shot
def s_26b():
    """Hujan lumpur: geladak tertutup lumpur hampir sejengkal, kelasi menyekop ke laut."""
    n = "26b"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-7.4, -2.3, DK), rz=0.0, ekspr="tegang"), kelasi=dict(loc=(-10.0, -2.0, DK), rz=-0.3, ekspr="tegang"),
         juru2=dict(loc=(-5.6, 1.2, DK), rz=2.3, ekspr="jijik"))
    for k, fase in (("juru", 0), ("kelasi", 17)):
        Pk = TKH[k]; s, blob = OBJ["sekop"][k]
        kunci(blob, "scale", [(1, (0.001,) * 3)])
        for f in range(a + fase, b, 44):
            pose(Pk, f, dur=10, overshoot=0, spine=(0.55, 0, 0), knL=0.3, knR=0.3, tinggi=-0.05, shR=(-0.5, 0.1, 0), elR=0.2,
                 shL=(-0.9, 0.15, 0.3), elL=0.6)
            pose(Pk, f + 14, dur=8, overshoot=0, spine=(0.25, 0, 0), knL=0.1, knR=0.1, tinggi=0, shR=(-1.2, 0.1, 0), elR=0.6,
                 shL=(-1.3, 0.15, 0.3), elL=0.9)
            pose(Pk, f + 24, dur=6, overshoot=0.1, spine=(0.1, 0, 0.45), shR=(-1.9, 0.2, 0), elR=0.2, shL=(-1.9, 0.2, 0.3), elL=0.4)
            pose(Pk, f + 34, dur=8, overshoot=0, spine=(0.3, 0, 0), shR=(-0.8, 0.1, 0), elR=0.3, shL=(-1.0, 0.15, 0.3), elL=0.6)
            kunci(blob, "scale", [(f + 8, (0.001,) * 3), (f + 12, (1, 0.6, 0.9)), (f + 25, (1, 0.6, 0.9)), (f + 28, (0.001,) * 3)])
    ju2 = TKH["juru2"]
    pose(ju2, a + 6, dur=8, shR=(-2.3, 0.2, 0), elR=2.0)                     # mengusap lumpur di wajah
    for j in range(4): pose(ju2, a + 16 + j * 8, dur=4, overshoot=0, handR=(0, 0.5 if j % 2 else -0.5, 0))
    pose(ju2, a + 52, dur=10, shR=(0, 0.05, 0), elR=0.12)
    isi(n, (-2.0, 2.4, 4.6), (-8.0, -0.8, 2.8), 160, 3.0)
    cam(n, (-2.2, 2.85, 3.75), (-8.2, -0.4, 2.65), 35, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.002)


@shot
def s_26c():
    """Petir mulai menyambar; tiang utama Loudon kena (sudut rendah ke tiang)."""
    n = "26c"; a, b, _ = RANGE[n]
    atur(n, juru2=dict(loc=(-7.4, -1.0, DK), rz=0.6, lihat=(0, -0.5), ekspr="takut"), kelasi=dict(loc=(-7.0, 1.5, DK), rz=2.5, lihat=(0, -0.5),
                                                                                                 ekspr="takut"))
    top = OBJ["KP"]["MAIN_TOP"]; tp = (top.x, top.y, top.z + 0.2)
    kilat(K(n, "petir") + 4, 8)
    fk_ = K(n, "kena"); OBJ["sambar"] = [fk_]
    sambar("petir26c", fk_, tp, OBJ["kapal"], 11)
    for k in ("juru2", "kelasi"): kaget(TKH[k], fk_ + 1, tutup_kepala=True, pulih=30)
    isi(n, (-3.0, 2.8, 3.4), (-7.2, 0.3, 3.0), 90, 3.0, warna="#b8c8ff")
    c, _, _ = cam(n, (-1.7, 0.65, 2.42), (-6.0, 0.35, 9.8), 20, roll=math.radians(5), parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.002)
    for cc in (c,):
        for fr_, dx in ((fk_ - 1, 0), (fk_, 0.06), (fk_ + 2, -0.045), (fk_ + 4, 0.02), (fk_ + 7, 0)):
            cc.delta_location = (dx, -dx, dx * 0.5); cc.keyframe_insert("delta_location", frame=fr_)


@shot
def s_26d():
    """Sekali, lagi, sampai enam, tujuh kali: wajah-wajah kelasi diterangi kilat."""
    n = "26d"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-6.9, 1.4, DK), rz=2.6, lihat=(-0.5, -0.55), ekspr="takut"), juru2=dict(loc=(-7.6, 0.55, DK), rz=2.2,
                                                                                                  lihat=(-0.3, -0.6), ekspr="takut"),
         kelasi=dict(loc=(-6.5, 2.25, DK), rz=2.9, lihat=(-0.7, -0.5), ekspr="takut", pose=dict(spine=(0.15, 0, 0))))
    top = OBJ["KP"]["MAIN_TOP"]; tp = (top.x, top.y, top.z + 0.2)
    fs = [K(n, "Sekali"), K(n, "lagi"), K(n, "enam"), K(n, "tujuh")]
    for i, f in enumerate(fs):
        sambar(f"petir26d_{i}", f, tp, OBJ["kapal"], 12 + i)
    for k in ("juru", "juru2", "kelasi"):
        Pk = TKH[k]
        for i, f in enumerate(fs[:3]):
            kaget(Pk, f + 1 + len(k) % 3, tutup_kepala=k != "juru", pulih=40 if i == 2 else 16)
    isi(n, (-3.0, 3.6, 3.6), (-7.0, 1.4, 3.3), 70, 2.0, warna="#c8d4ff")
    c, _, _ = cam(n, (-3.6, 3.3, 3.35), (-7.0, 1.35, 3.35), 40, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.002)
    for f in fs:
        for fr_, dx in ((f - 1, 0), (f, 0.05), (f + 2, -0.04), (f + 4, 0.02), (f + 7, 0)):
            c.delta_location = (dx, -dx, dx * 0.5); c.keyframe_insert("delta_location", frame=fr_)


@shot
def s_34a():
    """Pagi: lumpur mengering di geladak, awak membersihkan, penumpang keluar dari palka menyipitkan mata."""
    n = "34a"; a, b, _ = RANGE[n]
    atur(n, juru=dict(loc=(-5.3, -1.6, DK), rz=math.pi / 2, pose=dict(spine=(0.5, 0, 0))), juru2=dict(loc=(-8.4, 2.1, DK), rz=math.pi),
         ibu=dict(loc=(-12.2, 0.0, DK - 1.9), rz=math.pi / 2, ekspr="netral", ubah=dict(kl=-0.6)),
         anak=dict(loc=(-12.2, 0.3, DK - 1.9), rz=math.pi / 2, ubah=dict(kl=-0.6)),
         pejabat=dict(loc=(-12.2, -0.3, DK - 1.9), rz=math.pi / 2, ubah=dict(kl=-0.7)))
    ju = TKH["juru"]
    for f in range(a, b, 16):
        pose(ju, f, dur=7, overshoot=0, shR=(-1.3, 0.1, 0), elR=0.2, shL=(-1.1, 0.15, 0.3), elL=0.5)
        pose(ju, f + 8, dur=7, overshoot=0, shR=(-0.7, 0.1, 0), elR=0.8, shL=(-0.6, 0.15, 0.3), elL=1.0)
    for k, f0 in (("ibu", a + 4), ("anak", a + 16), ("pejabat", a + 30)):
        Pk = TKH[k]; y = Pk["root"].location.y
        kunci(Pk["root"], "location", [(f0, (-12.2, y, DK - 1.9)), (f0 + 14, (-11.5, y, DK + 0.22)), (f0 + 19, (-11.0, y, DK))])
        pose(Pk, f0 + 14, dur=8, shR=(-2.1, 0.5, 0), elR=2.1)                    # menaungi mata
        ekspresi(Pk, f0 + 14, "meringis", dur=6, kl=-0.4, mu={"meringis": 0.4})
        lihat(Pk, f0 + 16, yaw=0.3, pitch=-0.15, dur=10)
    cam(n, (-0.6, -1.2, 4.9), (-11.5, 0.6, 2.6), 28, parent=OBJ["kapal"], target_parent=OBJ["kapal"], goyang=0.0012)


@shot
def s_34b():
    """Lindemann menutup buku kapal dan memasukkannya ke amplop (teks 'Batavia → London' ditumpuk di komposisi)."""
    n = "34b"; a, b, _ = RANGE[n]
    atur(n, cap=dict(loc=(5.45, -1.66, RZ), rz=0.0, pose=dict(spine=(0.4, 0, 0), neck=(0.45, 0, 0)), ekspr="netral"))
    cap = TKH["cap"]; B = OBJ["buku"]; S = OBJ["kapal"]; br = B["root"]
    W_ = B["W"]
    # amplop di meja (sisi −X kapal), mulut menghadap +X
    AMP = mat("amplop", "#e8dcc0", rough=0.85)
    amp = empty("amplop", (4.98, -2.1, RZ + 0.722), S)
    box("amplop_bawah", (0.3, 0.37, 0.003), (0, 0, 0.002), AMP, parent=amp, bevel=0.0)
    box("amplop_atas", (0.3, 0.37, 0.003), (0, 0, 0.045), AMP, parent=amp, bevel=0.0)
    box("amplop_sisi", (0.3, 0.004, 0.045), (0, 0.185, 0.023), AMP, parent=amp, bevel=0.0)
    box("amplop_sisi2", (0.3, 0.004, 0.045), (0, -0.185, 0.023), AMP, parent=amp, bevel=0.0)
    box("amplop_ujung", (0.004, 0.37, 0.045), (-0.15, 0, 0.023), AMP, parent=amp, bevel=0.0)
    cyl("amplop_segel", 0.025, 0.006, (-0.02, 0, 0.049), mat("lak_merah", "#8a1f1a", rough=0.4), parent=amp)
    G(bpy.data.objects["amplop_atas"], 0.003)
    tampil(amp, ["34b"])
    eg = B["engsel"]
    kunci(eg, "rotation_euler", [(1, (0, 0, 0)), (a + 8, (0, 0, 0)), (a + 34, (0, math.pi, 0))])
    mb = Matrix.LocRotScale(br.location, br.rotation_euler, br.scale)
    awal = None
    for f in range(a + 6, a + 22, 3):                                 # tangan kanan (sisi +X) mengangkat sampul, lalu dilepas
        th = min(math.pi, max(0.0, (f - a - 8) / 26 * math.pi))
        tepi = mb @ Vector((-W_ / 2 * math.cos(th), 0.0, 0.03 + W_ / 2 * math.sin(th)))
        p, _ = ik(cap, "R", tepi, f, (0, -0.03, -0.06), awal); awal = p
        pose(cap, f - 3, dur=3, overshoot=0, tahan=f != a + 6, shR=(p[0], p[1], 0), elR=p[2])
    pose(cap, a + 30, dur=10, shR=(-0.3, 0.05, 0), elR=0.5)
    # buku tertutup (di x 5,38–5,60) digeser tangan kiri masuk amplop
    f0, f1 = a + 44, a + 74
    kunci(br, "location", [(1, tuple(br.location)), (f0, tuple(br.location)), (f1, (5.1, -2.07, RZ + 0.722))])
    awal = None
    for f in range(f0 - 6, f1 + 1, 3):
        u = min(1.0, max(0.0, (f - f0) / (f1 - f0))); bx = 5.6 + (5.1 - 5.6) * u
        tgt = Vector((bx - 0.11, -2.07, RZ + 0.722 + 0.05))
        if awal is None:
            awal = raih(cap, "L", tgt, f - 8, dur=8, titik=(0, -0.03, -0.06)); continue
        p, _ = ik(cap, "L", tgt, f, (0, -0.03, -0.06), awal); awal = p
        pose(cap, f - 3, dur=3, overshoot=0, tahan=False, shL=(p[0], p[1], 0), elL=p[2])
    raih(cap, "L", Vector((4.98, -2.1, RZ + 0.79)), f1 + 6, dur=10, titik=(0, -0.03, -0.06))     # menepuk amplop
    ekspresi(cap, f1 + 8, "senyum", dur=10, mu={"senyum": 0.35})
    focus = empty("fokus_34b", (5.3, -2.1, RZ + 0.75), S)
    cam(n, (5.15, -3.8, 6.0), (5.25, -2.0, 5.6), 45, keys_loc=[(1.0, (5.12, -3.72, 5.97))], dof=(focus, 4.0), parent=S, target_parent=S,
        goyang=0.0008)


# ---------------------------------------------------------------- bangun
def goyang_kapal():
    gy = OBJ["gy"]
    for n in SH:
        a, b, _ = RANGE[n]; A = SUASANA[n]["goyang"]; cepat = 1.0 + 0.5 * max(0.0, A - 1.0)
        fs = list(range(a, b + 1, 2 if A > 1.2 or n in ("14a", "25a") else 4))
        if fs[-1] != b: fs.append(b)
        for f in fs:
            w = f * cepat
            rx = 0.022 * A * math.sin(w * 0.05); ry = 0.012 * A * math.sin(w * 0.037 + 1); z = 0.12 * A * math.sin(w * 0.05 + 0.6)
            if n == "7e":
                rx += 0.012 * math.sin(f * 0.23) * math.sin(f * 0.041); z += 0.16 * math.sin(f * 0.19) * math.sin(f * 0.057 + 1)
            dz, droll, dpitch = gelombang_kapal(f)
            gy.rotation_euler = (rx + droll, ry + dpitch, 0.0); gy.location = (0, 0, z + dz)
            gy.keyframe_insert("rotation_euler", frame=f); gy.keyframe_insert("location", frame=f)
    # perahu Anyer terayun (tak beraturan di 7e)
    pr = OBJ["perahu_anyer"]
    for n in antara("7a", "7f"):
        a, b, _ = RANGE[n]; k = 2.5 if n == "7e" else 1.0
        for f in range(a, b + 1, 3):
            pr.location = (-25.5, -3.3, 0.05 + 0.08 * k * math.sin(f * 0.21) * math.sin(f * 0.05 + 2))
            pr.rotation_euler = (0.05 * k * math.sin(f * 0.17), 0.03 * k * math.sin(f * 0.11 + 1), 0.25)
            pr.keyframe_insert("location", frame=f); pr.keyframe_insert("rotation_euler", frame=f)


def lentera_shot():
    for i, L_ in enumerate(LENTERA):
        ob = L_["root"]
        for n in SH:
            a, b, _ = RANGE[n]; A = SUASANA[n]["goyang"]
            for f in list(range(a, b + 1, 6)) + [b]:
                ph = f * (0.09 + 0.03 * min(A, 2.0)) + i
                ob.rotation_euler = (0.1 * A * math.sin(ph), 0.07 * A * math.cos(ph * 0.8), 0); ob.keyframe_insert("rotation_euler", frame=f)
        per_shot(L_["lampu"].data, "energy", lambda n: L_["e"] * SUASANA[n]["lentera"])
        per_shot(L_["emit"], "default_value", lambda n: 12.0 * SUASANA[n]["lentera"])
    # 23b: dinyalakan satu per satu
    nyala = OBJ.get("nyala_23b", {})
    for li, f in nyala.items():
        L_ = OBJ[f"lentera{li}"]
        kunci(L_["lampu"].data, "energy", [(f - 1, 0.0), (f + 2, L_["e"] * 0.6), (f + 3, L_["e"] * 0.3), (f + 6, L_["e"])])
        kunci(L_["emit"], "default_value", [(f - 1, 0.0), (f + 2, 8.0), (f + 3, 4.0), (f + 6, 12.0)])
    lm = OBJ["lentera_meja"]
    kunci(lm["lampu"].data, "energy", [(RANGE["23b"][0], 0.0), (RANGE["23b"][1] - 6, 0.0), (RANGE["23b"][1], lm["e"])])


def jangkar_shot():
    anc, ch, dr = OBJ["jangkar"], OBJ["rantai"], OBJ["derek"]
    keys = [(1, -0.1)]
    t10, t23 = OBJ["jangkar_turun"]
    a14 = fr("14d", 0.05); b14 = fr("14d", 0.45)
    keys += [(t10, -0.1), (t10 + 12, -6.5), (a14, -6.5), (b14, -0.1), (t23, -0.1), (t23 + 12, -6.5)]
    keys.sort()
    for f, z in keys:
        anc.location.z = z; anc.keyframe_insert("location", index=2, frame=f)
        ch.scale.z = max(0.1, -z); ch.keyframe_insert("scale", index=2, frame=f)
        dr.rotation_euler.y = -z * 2.0; dr.keyframe_insert("rotation_euler", index=1, frame=f)
    for ob in (anc, ch, dr):
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = "QUAD" if int(k.co[0]) in (t10, t23) else "LINEAR"
                if k.interpolation == "QUAD": k.easing = "EASE_IN"
    for t in (t10, t23):
        sp = percik(f"cipratan_jangkar{t}", (18.3, 2.75, -0.05), t + 9, n=14, r=0.18, sebar=1.1, tinggi=0.9, lama=12, parent=OBJ["kapal"])
        for o in sp: tampil(o, [shot_di(t)])


def bangun():
    atur_suasana()
    bangun_laut()
    KP = bangun_kapal()
    NH = PU.kapal_uap("norham", lambung="#5d6166", bawah="#6e2a20", cerobong="#a8322a", cincin="#e9e2d0", rumah="#ece6d6",
                      lentera=False, garis_tepi=0.028)
    NH["root"].parent = OBJ["gy"]; OBJ["NH"] = NH
    bangun_buku()
    sekoci_dayung()
    bangun_anyer(); bangun_telukbetung(); bangun_gunung()
    # gelombang raksasa
    g14, c14 = gelombang("gel14", warna="#5a7e88"); g14.rotation_euler = (0, 0, math.pi / 2)
    GEL["gel14"] = dict(sumbu="y", keys=[(RANGE["14a"][0], 230.0, 7.0), (RANGE["14a"][1], 48.0, 8.5)])
    g24, c24 = gelombang("gel24", warna="#1c2a30")
    GEL["gel24"] = dict(sumbu="x", keys=[(RANGE["24a"][0], 90.0, 7.0), (RANGE["24a"][1], 40.0, 11.0), (RANGE["24b"][1], 16.0, 11.5),
                                         (RANGE["25a"][1], -75.0, 9.0), (RANGE["25b"][1], -160.0, 6.0)])
    for ob, nm, sumbu in ((g14, "gel14", 1), (g24, "gel24", 0)):
        for f, c_, H in GEL[nm]["keys"]:
            loc = [0.0, 0.0, 0.0]; loc[sumbu] = c_
            ob.location = loc; ob.keyframe_insert("location", frame=f)
            ob.scale = (1, 1, H); ob.keyframe_insert("scale", frame=f)
        for fc in ob.animation_data.action.fcurves:
            for k in fc.keyframe_points: k.interpolation = "LINEAR"
    tampil(g14, ["14a"]); tampil(g24, ["24a", "24b", "25a"])
    # hujan: abu (23a–25b), batu apung (26a), lumpur (26b–26d)
    t_abu = tetes("butir_abu", (0.03, 0.03, 0.008), "#8a837a", rough=1.0)
    abu = hujan("hujan_abu", t_abu, 60000, 70, 40, 24, 2.2, miring=0.35, seed=1, acak_rot=True)
    t_apu = tetes("butir_apung", (0.06, 0.05, 0.045), "#b8ae9a", rough=0.95, emit="#ff7a3a", kuat=0.3, bentuk="kerikil")
    apu = hujan("hujan_apung", t_apu, 3500, 60, 34, 26, 9.0, miring=0.1, seed=2, acak_rot=True)
    t_lum = tetes("butir_lumpur", (0.012, 0.012, 0.16), "#4a4440", rough=0.9)
    lum = hujan("hujan_lumpur", t_lum, 80000, 60, 34, 26, 11.0, miring=0.2, seed=3)
    for t_ in (t_abu, t_apu, t_lum): tampil(t_, [])
    for ob in (abu, apu, lum): ob.parent = None
    tampil(abu, antara("23a", "25b")); tampil(apu, ["26a"]); tampil(lum, ["26b", "26c", "26d"])
    bangun_tokoh()
    # kotoran geladak (abu → lumpur → kering)
    KOT = KP["KOTOR"]
    dek = bpy.data.materials["loudon_kotor"]
    mix = [nd for nd in dek.node_tree.nodes if nd.type == "MIX" and nd.data_type == "RGBA"][-1]
    per_shot(mix.inputs[7], "default_value", lambda n: (*lin("#5a5048" if n in ("26b", "26c", "26d") else ("#6f6658" if n in ("34a", "34b") else "#7a746c")), 1))
    for fn in SHOT_FN: fn()
    kot = [(1, 0.0), (RANGE["23a"][0], 0.04), (RANGE["23a"][1], 0.22), (RANGE["26a"][0], 0.28), (K("26b", "lumpur"), 0.34),
           (K("26b", "sejengkal", akhir=True), 1.0), (RANGE["34a"][0], 0.85)]
    kunci(KOT.outputs[0], "default_value", kot)
    U._konstan(KOT.outputs[0], "default_value", {RANGE["34a"][0]})
    goyang_kapal(); lentera_shot(); jangkar_shot()
    kunci_shot(OBJ["pos"], "location", POS_LOC, (0, 0, 0))
    kunci_shot(OBJ["pos"], "rotation_euler", POS_ROT, (0, 0, 0))
    if RODA:
        r = OBJ["roda"]
        for f, th in [(1, 0.0)] + RODA:
            r.rotation_euler.x = th; r.keyframe_insert("rotation_euler", index=0, frame=f)
    # buih haluan saat berlayar
    bh = OBJ["buih"]
    kunci(bh, "scale", [(1, (0.001,) * 3), (RANGE["4c"][0], (1, 1, 1)), (RANGE["4c"][1] + 1, (0.001,) * 3), (fr("7f", 0.5), (0.001,) * 3),
                        (fr("7f", 0.75), (1, 1, 1)), (RANGE["7f"][1] + 1, (0.001,) * 3), (fr("14d", 0.5), (0.001,) * 3),
                        (fr("14d", 0.8), (1, 1, 1)), (RANGE["14d"][1] + 1, (0.001,) * 3)], interp="LINEAR")
    # buku kapal: tulisan sebelum 7c = tanggal saja; sesudah 23c ditulis penuh (34)
    tl = OBJ["buku"]["tulis"]
    for f, v in ((1, 1.0), (RANGE["10a"][0], 7.0), (RANGE["23a"][0], 11.0), (RANGE["34a"][0], 14.0)):
        tl.default_value = v; tl.keyframe_insert("default_value", frame=f)
    U._konstan(tl, "default_value", {1, RANGE["10a"][0], RANGE["23a"][0], RANGE["34a"][0]})
    # asap cerobong per kelompok shot
    for nm, shots, tebal, warna in (("asap4c", ["4c"], 1.2, "#3a3634"), ("asap7", antara("7a", "7e"), 0.8, "#4a4644"),
                                    ("asap7f", ["7f"], 1.8, "#2e2a28"), ("asap10", antara("10a", "12a"), 0.6, "#3a3634"),
                                    ("asap14", ["14a", "14c"], 0.8, "#3a3634"), ("asap14d", ["14d"], 1.8, "#2e2a28"),
                                    ("asap23", antara("23a", "26d"), 1.0, "#2a2826"), ("asap34", ["34a", "34b"], 0.6, "#4a4644")):
        f0 = min(RANGE[s][0] for s in shots); f1 = max(RANGE[s][1] for s in shots)
        for o in PU.asap_cerobong(nm, KP, f0, f1, tebal=tebal, warna=warna, arah=(-1.0, 0.25 if nm.startswith("asap2") else 0.0)):
            tampil(o, shots)
    an = PU.asap_cerobong("asap_norham", NH, RANGE["16c"][0], RANGE["16c"][1], tebal=1.0, warna="#4a4644")
    # urutan penampil: kapal → darat (sudah di daftar) → tokoh → properti (menimpa yang umum)
    VIS.insert(0, (KP["root"], [n for n in SH if n != "16c"]))
    VIS.insert(1, (NH["root"], ["16c"]))
    VIS.insert(2, (OBJ["sekoci"]["root"], ["11a"]))
    for k, Pk in TKH.items():
        VIS.append((Pk["root"], sorted((n for n in HADIR.get(k, set()) if n in SH), key=SH.index)))
    for o in an: VIS.append((o, ["16c"]))
    VIS.append((OBJ["jam"], ["7a"])); VIS.append((OBJ["pena"], ["7c", "23c"])); VIS.append((OBJ["keranjang"], antara("7a", "7f")))
    VIS.append((OBJ["peti_dagang"], antara("7a", "7f"))); VIS.append((OBJ.get("teropong"), ["7d"]))
    for o in OBJ["kain"]: VIS.append((o, ["23a"]))
    for k, (s, blob) in OBJ["sekop"].items(): VIS.append((s, ["26b"] if k != "juru2" else []))
    VIS.append((OBJ["sikat"], ["34a"]))
    for i in range(7): VIS.append((OBJ[f"lentera{i}"]["root"], [n for n in SH if n != "16c"]))
    terapkan_tampil()
    for o, f_ in OBJ.get("sembunyi_nanti", []):
        o.hide_render = False; o.keyframe_insert("hide_render", frame=f_ - 1); o.hide_render = True; o.keyframe_insert("hide_render", frame=f_)
    laporan()


def laporan():
    besar = [x for x in IKLOG if x[3] > 0.03]
    print(f"IK: {len(IKLOG)} hitungan, meleset > 3 cm: {len(besar)}")
    grup = {}
    for nm, sisi, f, e in IKLOG:
        g = grup.setdefault((nm, sisi, shot_di(f)), [0, 0, 0.0]); g[0] += 1; g[1] += e > 0.03; g[2] = max(g[2], e)
    for (nm, sisi, n), (c, bad, mx) in grup.items():
        if bad: print(f"  IK {n} {nm} {sisi}: {bad}/{c} meleset, maks {mx:.3f} m")
    for k, v in sorted(HADIR.items()): print("  hadir", k, sorted((n for n in v if n in SH), key=SH.index))
