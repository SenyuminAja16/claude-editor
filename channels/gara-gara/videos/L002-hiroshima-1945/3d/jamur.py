"""Bola api & awan jamur kartun (gumpalan, bukan volume) untuk Trinity (TRIN) dan babak 3 (Hiroshima).
Dipakai sesudah `from umum import *`. Semua ukuran dalam meter; animasi dikunci per frame.
Tidak menggambarkan korban atau detail teknis senjata — hanya gejala yang tampak dari jauh (cahaya, bola api, awan).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import pustaka as PK


def _kunci_input(inp, keys, interp="LINEAR"):
    for f, v in keys:
        inp.default_value = v; inp.keyframe_insert("default_value", frame=f)
    nt = inp.id_data
    ad = nt.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            for k in fc.keyframe_points:
                k.interpolation = interp


def mat_api(nama):
    """Bahan bola api: emisi kuat (warna & kekuatan dianimasikan lewat kunci_api)."""
    m = bpy.data.materials.new(nama); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*lin("#2a1a10"), 1)
    b.inputs["Emission Color"].default_value = (*lin("#ffffff"), 1)
    b.inputs["Emission Strength"].default_value = 80.0
    return m


def bola_api(nama, pusat, f0, r1=140.0, naik=260.0, lama=150, seed=1, lampu_kuat=4.0e9):
    """Kilat → bola api putih membesar → kuning → jingga → merah gelap sambil naik. Kembalikan (root, lampu)."""
    rr = random.Random(seed); p = Vector(pusat)
    root = empty(nama, tuple(p))
    m = mat_api(nama + "_m")
    inti = sphere(nama + "_inti", 1.0, (0, 0, 0), m, parent=root, seg=48)
    PK._lumpy(inti, kuat=0.12, skala=0.35, seed=seed)
    for k in range(10):                                      # gumpal permukaan (tepi bergolak)
        a, b = rr.uniform(0, 2 * math.pi), rr.uniform(-0.3, 1.0)
        o = sphere(f"{nama}_gumpal{k}", rr.uniform(0.35, 0.55), (0.75 * math.cos(a) * math.cos(b), 0.75 * math.sin(a) * math.cos(b), 0.75 * math.sin(b)), m, parent=root, seg=24)
        PK._lumpy(o, kuat=0.15, skala=0.3, seed=seed + k)
    kunci(root, "scale", [(f0 - 1, (0.001,) * 3), (f0, (r1 * 0.15,) * 3), (f0 + 6, (r1 * 0.6,) * 3), (f0 + 30, (r1 * 0.95,) * 3), (f0 + lama, (r1 * 1.25,) * 3)])
    kunci(root, "location", [(f0, tuple(p)), (f0 + 30, tuple(p + Vector((0, 0, naik * 0.15)))), (f0 + lama, tuple(p + Vector((0, 0, naik))))])
    b = m.node_tree.nodes["Principled BSDF"]
    _kunci_input(b.inputs["Emission Color"], [(f0, (1, 1, 1, 1)), (f0 + 12, (*lin("#fff2c0"), 1)), (f0 + 40, (*lin("#ffb040"), 1)),
                                              (f0 + 90, (*lin("#ff5a1a"), 1)), (f0 + lama, (*lin("#a02a10"), 1))])
    _kunci_input(b.inputs["Emission Strength"], [(f0, 400.0), (f0 + 10, 120.0), (f0 + 40, 40.0), (f0 + lama, 12.0)])
    L = lampu(nama + "_L", "POINT", 0, "#fff4e0", tuple(p), ukuran=20)
    L.parent = root; L.location = (0, 0, 0)
    kunci(L.data, "energy", [(f0 - 1, 0), (f0, lampu_kuat), (f0 + 8, lampu_kuat * 0.35), (f0 + 40, lampu_kuat * 0.1), (f0 + lama, lampu_kuat * 0.03)], interp="LINEAR")
    kunci(L.data, "color", [(f0, (1, 1, 1)), (f0 + 40, lin("#ffb060")), (f0 + lama, lin("#ff6a2a"))], interp="LINEAR")
    tampak(root, 1, False); tampak(root, f0, True)
    for o in root.children_recursive:
        tampak(o, 1, False); tampak(o, f0, True)
    return root, L


def awan_jamur(nama, pusat, tinggi=1200.0, lebar_topi=520.0, seed=3, warna=("#c8b8b0", "#a89890", "#8a7a78"), pijar="#ff7a3a",
               pijar_kuat=3.0, f_tumbuh=None, lama_tumbuh=240):
    """Awan jamur kartun: batang bergumpal + topi cincin + kubah, rok debu di tanah, inti bawah topi berpijar.
    f_tumbuh=(f0) → tumbuh dari 40% ke 100% selama lama_tumbuh frame (naik & melebar). Kembalikan root."""
    rr = random.Random(seed); p = Vector(pusat)
    root = empty(nama, tuple(p))
    ms = []
    for i, c in enumerate(warna):
        m = mat(f"{nama}_m{i}", c, rough=1.0, emit=pijar, strength=0.0)
        ms.append(m)
    mp = mat(f"{nama}_pijar", "#5a2a1a", rough=1.0, emit=pijar, strength=pijar_kuat)
    H = tinggi; R = lebar_topi / 2
    n_b = 22
    for k in range(n_b):                                      # batang
        t = k / (n_b - 1); z = t * H * 0.78
        r = H * (0.06 + 0.03 * t) * rr.uniform(0.85, 1.15)
        o = sphere(f"{nama}_batang{k}", r, (rr.uniform(-0.2, 0.2) * r, rr.uniform(-0.2, 0.2) * r, z), mp if t > 0.75 else ms[k % 3], parent=root, seg=20)
        PK._lumpy(o, kuat=r * 0.25, skala=r * 0.6, seed=seed + k)
    for k in range(26):                                       # topi: cincin besar menggulung
        a = k / 26 * 2 * math.pi + rr.uniform(-0.05, 0.05)
        r = R * rr.uniform(0.32, 0.42)
        o = sphere(f"{nama}_cincin{k}", r, (R * 0.72 * math.cos(a), R * 0.72 * math.sin(a), H * 0.83 + rr.uniform(-0.04, 0.04) * H), ms[k % 3], parent=root, seg=20)
        PK._lumpy(o, kuat=r * 0.3, skala=r * 0.5, seed=seed + 40 + k)
    for k in range(14):                                       # kubah atas
        a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0, R * 0.55)
        r = R * rr.uniform(0.35, 0.5)
        o = sphere(f"{nama}_kubah{k}", r, (d * math.cos(a), d * math.sin(a), H * 0.93 + rr.uniform(0, 0.08) * H), ms[(k + 1) % 3], parent=root, seg=20)
        PK._lumpy(o, kuat=r * 0.3, skala=r * 0.5, seed=seed + 80 + k)
    for k in range(6):                                        # inti berpijar di bawah topi
        a = k / 6 * 2 * math.pi
        o = sphere(f"{nama}_inti{k}", R * 0.3, (R * 0.3 * math.cos(a), R * 0.3 * math.sin(a), H * 0.8), mp, parent=root, seg=16)
        PK._lumpy(o, kuat=R * 0.08, skala=R * 0.2, seed=seed + 120 + k)
    for k in range(30):                                       # rok debu di tanah
        a = k / 30 * 2 * math.pi; d = rr.uniform(0.6, 1.0) * H * 0.35
        r = H * rr.uniform(0.05, 0.09)
        o = sphere(f"{nama}_rok{k}", r, (d * math.cos(a), d * math.sin(a), r * 0.4), ms[2], parent=root, seg=16)
        PK._lumpy(o, kuat=r * 0.3, skala=r * 0.6, seed=seed + 160 + k)
    if f_tumbuh is not None:
        kunci(root, "scale", [(f_tumbuh, (0.55, 0.55, 0.4)), (f_tumbuh + lama_tumbuh, (1.0, 1.0, 1.0))])
        kunci(root, "rotation_euler", [(f_tumbuh, (0, 0, 0)), (f_tumbuh + lama_tumbuh, (0, 0, 0.12))])
    return root
