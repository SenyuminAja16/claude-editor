"""Animasi Short 001 "Cuma Air?" — semua shot storyboard, waktu dari narasi (audio/narasi/timing.json).
blender -b --gpu-backend vulkan -P adegan_cuma_air.py -- --set A|B|C|D|G [--anim] [--cek] [--shot 1a] [--range a,b]
        [--res 1080x1920] [--samples 48] [--out DIR]

Satu set = satu proses Blender (dunia, cahaya, dan matahari berbeda per set). Frame ditulis bernomor GLOBAL
(f_0001.png … f_1344.png) ke OUT/frames, jadi hasil semua set langsung tersusun jadi satu urutan.
--cek    = satu gambar diam di tengah tiap shot set ini (OUT/cek/<shot>.png)
--anim   = render frame semua shot set ini (atau --shot / --range)
Shot 4c (layar sinar-X) dirender di sini sebagai layar di meja; label "air"/"cairan peledak" ditambah saat merakit.
"""
import sys, os, math, json
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import set_cuma_air as S          # membangun ulang adegan kosong + setup render saat diimpor
from set_cuma_air import *        # pembantu bentuk, bahan, tokoh, set
import bpy
from mathutils import Vector, Euler, Matrix

argv = S.argv; opt = S.opt; scn = S.scn
OUT = opt("--out", os.path.join(S._ROOT, "tools/.cache/b3d/cuma-air"))
FPS = 24
F = lambda s: int(round(s * FPS)) + 1
TM = json.load(open(os.path.join(HERE, "..", "audio", "narasi", "timing.json")))
KATA = TM["kata"]
def W(kata, n=1, akhir=False):
    hit = [w for w in KATA if w["kata"].strip(".,…?").lower() == kata.lower()]
    w = hit[n - 1]; return w["selesai"] if akhir else w["mulai"]
END_S = 56.0
END = F(END_S) - 1                                   # 1344
SHOTS = [("1a", 0.0, "A"), ("1b", 1.9, "A"), ("2a", 3.85, "B"), ("3a", 6.45, "B"), ("3b", 10.9, "B"), ("3c", 13.5, "B"),
         ("4a", 15.6, "A"), ("4b", 18.3, "A"), ("4c", 20.6, "A"), ("5a", 24.5, "A"), ("5b", 28.4, "A"), ("G", 33.4, "G"),
         ("5c", 35.5, "A"), ("6a", 36.85, "C"), ("6b", 39.6, "C"), ("7a", 42.25, "D"), ("7b", 45.5, "D"), ("7c", 48.6, "D"),
         ("7d", 51.4, "A")]
RANGE = {}
for i, (n, s, st) in enumerate(SHOTS):
    e = SHOTS[i + 1][1] if i + 1 < len(SHOTS) else END_S
    RANGE[n] = (F(s), F(e) - 1, st)
simpan_shots(OUT, SHOTS, END_S, FPS)                # shots.json untuk QA (tools/b3d/lembar_qa.py --shots)
SET = opt("--set", "A")
MINE = [n for n, (a, b, st) in RANGE.items() if st == SET]
S.HIDUP = (1, END)
scn.frame_start, scn.frame_end = 1, END
CAM = {}


# ---------------- pembantu animasi ----------------
def cam(shot, loc, tgt, lens, keys_loc=None, keys_tgt=None, dof=None, goyang=0.002, roll=0.0):
    a, b, _ = RANGE[shot]
    c, r, t = kamera("K" + shot, loc, tgt, lens, roll=roll, dof=dof, goyang=goyang)
    if keys_loc: jalan_kamera(r, [(a, loc)] + [(a + int((b - a) * u), p) for u, p in keys_loc])
    if keys_tgt: jalan_kamera(t, [(a, tgt)] + [(a + int((b - a) * u), p) for u, p in keys_tgt])
    CAM[shot] = c
    return c, r, t


def seketika(P, f, **ctl):
    """Pose langsung terpasang DI frame f (pose(..., dur=1) di f memasang pose lama di f dan baru di f+1 → loncat 1 frame)."""
    pose(P, f - 1, dur=1, overshoot=0, **ctl)


def ekspresi_seketika(P, f, nama, **ubah):
    ekspresi(P, f - 1, nama, dur=1, **ubah)


def lihat_seketika(P, f, yaw=0.0, pitch=0.0):
    """Arah kepala/mata langsung terpasang di frame f (untuk awal shot: tanpa gerak menoleh yang terlihat)."""
    for pv in P["pv"]:
        pv.keyframe_insert("rotation_euler", frame=f - 1)
        pv.rotation_euler = (max(-0.15, pitch * 0.15), 0, yaw * 0.12); pv.keyframe_insert("rotation_euler", frame=f)
    sp = P["_state"].get("spine", (0, 0, 0))
    pose(P, f - 1, dur=1, overshoot=0, neck=(pitch, 0, yaw * 0.8), spine=(sp[0], sp[1], yaw * 0.25))


def tampak(root, f, on):
    """Kunci hide_render di frame f. Ingat: key pertama berlaku mundur sampai frame 1 — mulai dengan key di frame 1."""
    for o in [root] + list(root.children_recursive):
        o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)


def sembunyi_sampai(root, f):
    tampak(root, 1, False); tampak(root, f, True)


def ambil(ob, P, sisi, f, tegak=False):
    """Benda ikut tangan mulai frame f (Child Of, offset saat ini dipertahankan). tegak=True: hanya ikut posisi, tidak ikut
    berputar bersama telapak (botol tetap berdiri, tidak miring menghadap kamera)."""
    scn.frame_set(f); bpy.context.view_layer.update()
    h = P["hand" + sisi]
    c = ob.constraints.new("CHILD_OF"); c.target = h
    if tegak:
        c.use_rotation_x = c.use_rotation_y = c.use_rotation_z = False
        c.use_scale_x = c.use_scale_y = c.use_scale_z = False
        c.inverse_matrix = Matrix.Translation(h.matrix_world.translation).inverted()   # hanya posisi → kebalikan posisi saja
    else:
        c.inverse_matrix = h.matrix_world.inverted()
    c.influence = 0.0; c.keyframe_insert("influence", frame=f - 1)
    c.influence = 1.0; c.keyframe_insert("influence", frame=f)
    return c


def lepas(ob, c, f, ke=None, rot_ke=None, durasi=8):
    """Lepas dari tangan di frame f (tetap di posisi dunia saat itu), lalu jatuh ke `ke`."""
    scn.frame_set(f); bpy.context.view_layer.update()
    mw = ob.matrix_world.copy()
    ob.keyframe_insert("location", frame=f - 1); ob.keyframe_insert("rotation_euler", frame=f - 1)
    c.influence = 1.0; c.keyframe_insert("influence", frame=f - 1)
    c.influence = 0.0; c.keyframe_insert("influence", frame=f)
    ob.location = mw.translation; ob.rotation_euler = mw.to_euler()
    ob.keyframe_insert("location", frame=f); ob.keyframe_insert("rotation_euler", frame=f)
    if ke is not None:
        ob.location = ke; ob.keyframe_insert("location", frame=f + durasi)
        if rot_ke is not None: ob.rotation_euler = rot_ke; ob.keyframe_insert("rotation_euler", frame=f + durasi)
        for fc in ob.animation_data.action.fcurves:
            if fc.data_path == "location":
                for k in fc.keyframe_points:
                    if k.co[0] == f: k.interpolation = "QUAD"; k.easing = "EASE_IN"


def tangan_di(P, sisi, f):
    scn.frame_set(f); bpy.context.view_layer.update()
    return P["hand" + sisi].matrix_world.translation.copy()


def kunci(ob, path, keys, interp=None):
    for f, v in keys:
        setattr(ob, path, v); ob.keyframe_insert(path, frame=f)
    if interp and ob.animation_data:
        for fc in ob.animation_data.action.fcurves:
            if fc.data_path == path:
                for k in fc.keyframe_points: k.interpolation = interp


def pindah(P, f, loc, rotz=None):
    """Teleport tokoh di potongan shot (tanpa transisi)."""
    r = P["root"]
    r.keyframe_insert("location", frame=f - 1); r.location = loc; r.keyframe_insert("location", frame=f)
    if rotz is not None:
        r.keyframe_insert("rotation_euler", index=2, frame=f - 1); r.rotation_euler.z = rotz; r.keyframe_insert("rotation_euler", index=2, frame=f)


def energi(light, keys):
    for f, e in keys:
        light.data.energy = e; light.data.keyframe_insert("energy", frame=f)


def tirai_pivot():
    """Tirai karet: induk empty di tepi atas agar strip berayun dari atas."""
    out = []
    for o in [o for o in bpy.data.objects if o.name.startswith("tirai")]:
        e = empty("piv_" + o.name, (o.location.x, o.location.y, o.location.z + 0.28))
        bpy.context.view_layer.update()   # SESUDAH empty dibuat: matrix_world empty baru masih identitas → posisi tirai dobel
        mw = o.matrix_world.copy(); o.parent = e; o.matrix_parent_inverse = e.matrix_world.inverted(); o.matrix_world = mw
        out.append(e)
    return out


# ================= SET A: bandara Indonesia =================
def bangun_A():
    set_bandara(False)
    obj = bpy.data.objects
    P = T("Petugas", (6.05, 1.55, 0), 0.0, kulit="#7e5236", baju="#eef1f4", celana="#1f2a3d", sepatu="#141414", rambut="#151515", seed=21)
    rompi(P)
    K = T("Kamu", (6.2, -0.45, 0), math.pi + 0.2, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    ransel("ransel_kamu", K["spine"], loc=(0, 0.29, 0.2))
    O = T("Operator", (0.2, 2.95, 0.05), 0.0, kulit="#6f4529", baju="#eef1f4", celana="#1f2a3d", rambut="#151515", tinggi=0.98, seed=23)
    rompi(O); seketika(O, 1, hipL=(-1.45, 0, 0), hipR=(-1.45, 0, 0), knL=1.5, knR=1.5, tinggi=-0.42,
                   shL=(-0.9, 0.1, 0), elL=1.2, shR=(-0.9, 0.1, 0), elR=1.2)
    # antrean & penumpang latar (sama dengan gambar set)
    RN = S.random.Random(3)
    baju = ["#c0392b", "#e2a04a", "#4f7cac", "#7a5c8e", "#2f8f6f", "#d9d2c0", "#e8e2d2", "#3d5f8a", "#b05a3c", "#5c6b3a", "#c86f8f"]
    kulit = ["#8d5b3c", "#7a4e30", "#a8714a", "#e0b08c", "#9c6a45", "#6f4529"]
    antre = [(-4.5, -1.7), (-5.4, -1.75), (-6.3, -1.65), (-7.2, -1.72), (-8.1, -1.7), (-9.0, -1.75), (-8.6, -3.1), (-7.7, -3.12), (-6.8, -3.08), (-5.9, -3.12), (-10.2, -2.4)]
    HJ = {1: "#c8506e", 4: "#3f6f8f", 8: "#e2b04a"}
    crowd = []
    for i, (x, y) in enumerate(antre):
        rz = (math.pi / 2 if y > -2.5 else -math.pi / 2) + RN.uniform(-0.35, 0.35)
        Q = T(f"Antre{i}", (x, y, 0), rz, kulit=kulit[i % len(kulit)], baju=baju[i], celana=RN.choice(("#2c2c34", "#3b3f4a", "#5a4a3a")),
              gaya_rambut=("short", "bun", "short", "side")[i % 4], rambut=RN.choice(("#141210", "#2a1c14", "#3a2a1c")), tinggi=RN.uniform(0.93, 1.04),
              topi="peci" if i == 6 else None, warna_topi="#161616", seed=40 + i)
        if i in HJ: hijab(Q, HJ[i])
        if i % 3 == 0: ransel(f"ransel_a{i}", Q["spine"], RN.choice(("#7a3b2e", "#2b3a55", "#3c5a3c")), loc=(0, 0.29, 0.2))
        if i % 3 == 1: koper(f"koper_a{i}", (x - 0.1, y - 0.42, 0), RN.choice(("#3c6e8f", "#b5473a", "#d2a23c", "#555b63")), rotz=rz)
        lihat(Q, 1 + i * 7, yaw=RN.uniform(-0.4, 0.4), dur=8)
        ekspresi_seketika(Q, 1, RN.choice(("netral", "senyum", "netral", "fokus")))
        crowd.append(Q)
    for i, (x, y, rz, c) in enumerate(((4.4, -2.6, math.pi * 0.6, "#c86f8f"), (7.6, -3.3, -math.pi * 0.4, "#4f7cac"), (8.6, -1.6, math.pi * 0.9, "#e2a04a"), (5.6, -4.6, 0.3, "#7a5c8e"))):
        Q = T(f"Latar{i}", (x, y, 0), rz, kulit=("#a8714a", "#7a4e30", "#e0b08c", "#8d5b3c")[i], baju=c, celana="#2c2c34", seed=60 + i,
              gaya_rambut=("bun", "short", "short", "side")[i])
        if i == 0: hijab(Q, "#5b8a72")
        if i == 1: koper(f"koper_l{i}", (x + 0.3, y - 0.2, 0), "#b5473a", rotz=rz)
        if i == 2: ransel(f"ransel_l{i}", Q["spine"], "#3c5a3c", loc=(0, 0.29, 0.2))
        lihat(Q, 30 + i * 11, yaw=0.4 - i * 0.25, dur=10)

    # ---------- 1a: tangan petugas mengangkat botol dari nampan ----------
    a, b, _ = RANGE["1a"]
    seketika(P, 1, shR=(-1.7, 0.12, 0.0), elR=0.15, spine=(0.12, 0, 0), neck=(0.28, 0, 0))
    g = a + 10                                      # frame genggam
    pose(P, g + 2, dur=14, shR=(-2.5, 0.08, 0.0), elR=0.0, spine=(0.15, 0, 0), neck=(-0.05, 0, 0.12))   # lengan lurus ke atas-depan; lengan chibi pendek → botol di samping pipi
    h = tangan_di(P, "R", g)
    MEJA = 0.89
    bt = botol("botol_air", (h.x + 0.05, h.y - 0.01, MEJA), h=0.26, r=0.04, label="#3a8fd0")   # botol di sisi luar telapak (sisi kamera), tidak tertutup kepalan
    nampan("nampan_periksa", (h.x - 0.05, h.y, MEJA - 0.005))
    c = ambil(bt, P, "R", g, tegak=True)
    lihat(K, a + 6, yaw=0.0, pitch=0.12, dur=8)
    ekspresi(K, a + 28, "khawatir", dur=8)
    # 3/4 kanan-depan petugas: botol yang diangkat di samping pipinya paling dekat ke kamera → utuh & tajam.
    # (Dicoba 2026-11-13: balik bahu petugas / balik bahu Kamu → kepala chibi besar menutupi botol. Kamu baru tampak di 1b.)
    cam("1a", (7.45, -0.25, 1.2), (6.24, 1.18, 1.02), 50, keys_loc=[(0.35, (7.45, -0.25, 1.21)), (1.0, (7.32, -0.08, 1.23))],
        keys_tgt=[(0.35, (6.26, 1.15, 1.04)), (0.65, (6.27, 1.15, 1.13)), (1.0, (6.27, 1.15, 1.15))], dof=(bt, 2.8))
    # ---------- 1b: botol dibuang ke tong, Kamu pasrah ----------
    a, b, _ = RANGE["1b"]
    lihat(P, a + 2, yaw=-0.5, dur=6)
    putar(P, a + 6, -1.83, dur=12)
    pose(P, a + 10, dur=10, shR=(-2.15, 0.15, 0.0), elR=0.05, spine=(0.05, 0, 0))   # botol di atas bibir tong (0,96) → jatuhnya terlihat
    rel = a + 23
    lepas(bt, c, rel, ke=(5.45, 1.75, 0.78), rot_ke=(1.45, 0.3, 0.6), durasi=7)   # di puncak tumpukan
    pose(P, rel + 6, dur=10, shR=(-0.2, 0.05, 0), elR=0.3, spine=(0, 0, 0))
    putar(P, rel + 10, 0.0, dur=12)
    lihat(K, a + 6, yaw=0.38, pitch=-0.1, dur=7, mata_dulu=4)
    ekspresi(K, rel + 2, "khawatir", dur=6, mu={"sedih": 0.9})
    pose(K, rel + 6, dur=6, shL=(-0.35, 0.45, 0), elL=1.5, shR=(-0.35, 0.45, 0), elR=1.5, tinggi=0.02)        # angkat bahu
    pose(K, rel + 16, dur=10, shL=(0.05, 0.05, 0), elL=0.2, shR=(0.05, 0.05, 0), elR=0.2, tinggi=-0.015, spine=(0.08, 0, 0))  # bahu turun
    # setinggi dada dari sisi tong (storyboard 1b): tong bening di kiri depan, petugas berbalik membuang botol, Kamu di kanan
    cam("1b", (3.0, 2.6, 1.2), (5.6, 1.0, 0.95), 28, keys_loc=[(1.0, (3.2, 2.45, 1.18))])
    # Kamu & Petugas tidak dibutuhkan sesudah 1b (kecuali petugas di 5a)
    pindah(K, b + 1, (14, -9, 0))

    # ---------- 4a: nampan masuk terowongan sinar-X ----------
    a, b, _ = RANGE["4a"]
    jl = empty("nampan_jalan", (-2.6, 0.8, 0.8))
    bpy.context.view_layer.update()
    for n in ("nampan2", "tas_nampan", "botol_nampan"):
        o = obj[n]; mw = o.matrix_world.copy(); o.parent = jl; o.matrix_parent_inverse = jl.matrix_world.inverted(); o.matrix_world = mw
    kunci(jl, "location", [(a, (-3.3, 0.8, 0.8)), (b, (-0.95, 0.8, 0.8))], interp="LINEAR")
    for e in tirai_pivot():
        if e.location.x < 0:
            kunci(e, "rotation_euler", [(b - 12, (0, 0, 0)), (b - 4, (0, -0.55, 0)), (b + 1, (0, -0.45, 0))])
    cam("4a", (-6.6, 0.15, 1.05), (0.2, 0.8, 1.15), 24, keys_loc=[(1.0, (-5.9, 0.2, 1.0))])
    # ---------- 4b: dari balik bahu operator ----------
    a, b, _ = RANGE["4b"]
    pose(O, a + 4, dur=10, spine=(0.18, 0, 0), neck=(0.05, 0, 0))
    ekspresi(O, a + 12, "fokus", dur=8)
    cam("4b", (0.95, 3.95, 1.95), (0.15, 2.18, 1.2), 32, keys_loc=[(1.0, (0.88, 3.8, 1.9))])
    # ---------- 4c: layar dua botol (ganti tekstur layar) ----------
    a, b, _ = RANGE["4c"]
    l2 = bidang("layar_dua", 1.08, 0.64, (0.2, 2.188, 1.25), mat_img("img_layar_dua", "layar_dua.png", emit=1.4), rotz=math.pi)
    sembunyi_sampai(l2, a)
    tampak(O["root"], 1, True); tampak(O["root"], a, False); tampak(O["root"], b + 1, True)      # key "tampak" di frame 1: tanpa itu tersembunyi sejak awal
    for n in ("kursi", "kursi_sandar"): tampak(obj[n], 1, True); tampak(obj[n], a, False); tampak(obj[n], b + 1, True)
    ekspresi(O, a + 30, "khawatir", dur=10)
    cam("4c", (0.2, 3.45, 1.3), (0.2, 2.18, 1.25), 24, keys_loc=[(1.0, (0.2, 3.3, 1.28))], goyang=0.001)
    # (dicoba 2026-11-13: pantulan wajah operator di kaca layar → terbaca sebagai gumpalan abu-abu, dibatalkan)
    # ---------- 5a: botol besar menyusut jadi 100 ml ----------
    a, b, _ = RANGE["5a"]
    besar = botol("botol_besar", (5.62, 0.7, MEJA), h=0.34, r=0.055, label="#e2711d", frac=0.85)   # kiri wajah petugas (5.82 menutupi mata)
    sembunyi_sampai(besar, a)
    s = F(W("Seratus"))
    kunci(besar, "scale", [(s - 8, (1, 1, 1)), (s - 3, (1.12, 1.12, 0.86)), (s + 3, (0.3, 0.3, 0.44)), (s + 7, (0.4, 0.4, 0.36)), (s + 11, (0.37, 0.37, 0.38))])
    pindah(P, a, (6.05, 1.55, 0), rotz=0.0)
    seketika(P, a, shR=(0.05, 0.08, 0), elR=0.3, shL=(0.05, 0.08, 0), elL=0.3, neck=(0.3, 0, 0))
    ekspresi(P, s + 2, "terpana", dur=6)
    cam("5a", (5.9, -0.85, 1.12), (5.92, 0.75, 1.02), 40, keys_loc=[(1.0, (5.9, -0.6, 1.1))])
    # ---------- 5b: botol kecil masuk kantong bening, lalu kamera naik ke pesawat ----------
    a, b, _ = RANGE["5b"]
    ktg = box("kantong_zip", (0.42, 0.3, 0.07), (5.75, 0.78, MEJA + 0.035), mat_alpha("kantong_zip", "#f4f9fb", 0.22, rough=0.1), bevel=0.02)
    zip_ = box("zip", (0.02, 0.31, 0.012), (5.56, 0.78, MEJA + 0.075), mat("zip", "#2f6fb5", rough=0.4), bevel=0.004)
    sembunyi_sampai(ktg, a); sembunyi_sampai(zip_, a)
    warna = ("#3a8fd0", "#e85d4a", "#39a96b", "#f2c94c")
    for i in range(4):
        tgt = (5.63 + i * 0.085, 0.76 + (i % 2) * 0.04, MEJA + 0.02)          # semua di dalam kantong (x 5.54–5.96, y 0.63–0.93)
        kb = botol(f"kecil{i}", (tgt[0], tgt[1], 1.5), h=0.11, r=0.022, frac=0.7, tutup=warna[i], rot=(1.5, 0, 0.12 * (i - 1.5)))
        f0 = a + 6 + i * 13
        sembunyi_sampai(kb, f0)
        kunci(kb, "location", [(f0, (tgt[0], tgt[1], 1.5)), (f0 + 8, tgt), (f0 + 10, (tgt[0], tgt[1], tgt[2] + 0.02)), (f0 + 12, tgt)])
    kunci(zip_, "location", [(a + 62, (5.56, 0.78, MEJA + 0.075)), (a + 74, (5.94, 0.78, MEJA + 0.075))])
    # storyboard 5b: dekat 45 mm, sedikit dari atas; kantong di depan, jendela + pesawat di belakang dalam satu bingkai (tanpa naik kamera)
    cam("5b", (5.76, -0.2, 1.36), (5.72, 1.6, 1.08), 45, keys_loc=[(1.0, (5.76, -0.12, 1.35))], keys_tgt=[(1.0, (5.72, 1.6, 1.1))])
    tampak(P["root"], 1, True); tampak(P["root"], a, False); tampak(P["root"], b + 1, True)   # petugas tidak terlihat → tanpa potongan wajah raksasa saat kamera naik
    # ---------- 5c: antrean ramai, kamera naik ----------
    a, b, _ = RANGE["5c"]
    for i, Q in enumerate(crowd[:6]):
        r = Q["root"]; r.keyframe_insert("location", frame=a)
        r.location.x += 0.25; r.keyframe_insert("location", frame=a + 30)
    # petugas baru saja menaruh papan "100 ml" di kepala antrean (papan turun + lengan turun dalam ±0,8 dtk)
    pp = obj["papan100"]
    kunci(pp, "location", [(1, (-3.3, -2.7, 0.0)), (a - 2, (-3.3, -2.7, 0.0)), (a - 1, (-3.25, -2.72, 0.1)), (a + 16, (-3.3, -2.7, 0.0))])   # key awal: shot lain tidak ikut terangkat
    kunci(pp, "rotation_euler", [(1, (0, 0, -0.45)), (a - 2, (0, 0, -0.45)), (a - 1, (0, -0.06, -0.45)), (a + 16, (0, 0, -0.45))])
    pindah(P, a - 1, (-2.92, -2.56, 0), rotz=-1.17)
    seketika(P, a, shR=(-1.15, 0.1, 0), elR=0.35, shL=(-1.15, -0.1, 0), elL=0.35, spine=(0.12, 0, 0), neck=(0.05, 0, 0))
    pose(P, a + 14, dur=10, shR=(0.05, 0.08, 0), elR=0.3, shL=(0.05, -0.08, 0), elL=0.3, spine=(0, 0, 0), neck=(0, 0, 0))
    lihat(P, a + 18, yaw=0.5, dur=8)
    # lebih dekat & rendah dari versi lama (antrean hanya mengisi 40 % bingkai), lalu naik pelan
    cam("5c", (-1.5, -6.9, 1.8), (-4.85, -2.0, 1.2), 24, keys_loc=[(1.0, (-1.6, -6.75, 2.6))], keys_tgt=[(1.0, (-4.85, -2.0, 1.0))])
    # ---------- 7d + akhir: botol di tumpukan tong ----------
    a, b, _ = RANGE["7d"]
    pindah(P, a - 1, (7.2, 2.6, 0))                      # badan petugas tidak masuk tepi bingkai
    # melihat ke dalam tong dari atas bibirnya (0,96 m) → botol shot 1 di puncak tumpukan, dorong pelan (storyboard 7d, 50 mm)
    cam("7d", (5.05, 1.25, 1.72), (5.52, 1.74, 0.72), 50, keys_loc=[(0.6, (5.14, 1.37, 1.56)), (1.0, (5.16, 1.39, 1.53))])
    for L in [o for o in obj if o.type == "LIGHT"]:
        energi(L, [(F(53.8), L.data.energy), (END, L.data.energy * 0.55)])


# ================= SET B: London =================
def bangun_B():
    set_london()
    obj = bpy.data.objects
    obj["gedung_seberang"].location.y = 18
    for o in obj:
        if o.name.startswith("jdl_seberang"): o.location.y = 17.48
    # ---- luar: fasad bata, jalan basah, tiang lampu, kotak telepon ----
    bata = mat_textured("bata", "#8a4a35", "#6e3a2a", "planks", 6, extra_dark="#3a2a22")
    YF = 2.8
    for (x, w_, z, h_) in ((-4.5, 11, 4.0, 10), (6.2, 7.6, 4.0, 10)):
        box("fasad", (w_, 0.2, h_), (x + (0 if x < 0 else 0), YF, z - 1), bata, bevel=0)
    box("fasad_bawah", (1.4, 0.2, 1.6), (1.7, YF, 0.2), bata, bevel=0)
    box("fasad_atas", (1.4, 0.2, 6.5), (1.7, YF, 5.75), bata, bevel=0)
    bidang("kaca_luar", 1.4, 1.5, (1.7, YF + 0.11, 1.75), mat("kaca_luar", "#ffcf87", emit="#ffb357", strength=2.2), rotz=math.pi)
    kusen = bpy.data.materials["kusen"]
    for x in (1.0, 1.7, 2.4): box("kusen_lv", (0.06, 0.12, 1.56), (x, YF + 0.12, 1.75), kusen, bevel=0.01)
    for z in (1.0, 1.75, 2.5): box("kusen_lh", (1.46, 0.12, 0.06), (1.7, YF + 0.12, z), kusen, bevel=0.01)
    hangat = bpy.data.materials["jendela_hangat"]; gelap = mat("jendela_gelap", "#1b2233", rough=0.2)
    for (x, z, on) in ((-1.6, 1.75, False), (-4.2, 1.75, True), (-1.6, 4.6, True), (1.7, 4.6, False), (4.6, 4.6, True), (4.6, 1.75, False), (-4.2, 4.6, False)):
        bidang("jdl_fasad", 1.2, 1.4, (x, YF + 0.11, z), hangat if on else gelap, rotz=math.pi)
    box("trotoar", (30, 2.2, 0.15), (0, YF + 1.2, 0.0), mat_textured("trotoar", "#5e5e62", "#4e4e52", "planks", 3, extra_dark="#2e2e30"), bevel=0)
    box("jalan", (30, 14, 0.1), (0, YF + 9.3, -0.08), mat_textured("aspal_basah", "#2b2d33", "#23252a", "cloth", 8, rough=0.12), bevel=0)
    tl = empty("tiang_lampu", (-0.6, YF + 1.9, 0))
    besi = mat("besi_hitam", "#1e2022", rough=0.4, metal=0.6)
    cyl("tl_tiang", 0.06, 3.4, (0, 0, 1.7), besi, parent=tl); box("tl_kepala", (0.32, 0.32, 0.4), (0, 0, 3.55), mat("tl_kaca", "#ffd9a0", emit="#ffc070", strength=8), parent=tl)
    pl = bpy.data.lights.new("lampu_jalan", "POINT"); pl.energy = 400; pl.color = lin("#ffc070"); pl.shadow_soft_size = 0.2
    link(bpy.data.objects.new("lampu_jalan", pl)).location = (-0.6, YF + 1.9, 3.3)
    tel = empty("telepon", (3.6, YF + 1.2, 0.08)); merah = mat("merah_telepon", "#b3221a", rough=0.45)
    box("tel_badan", (0.9, 0.9, 2.5), (0, 0, 1.25), merah, parent=tel, bevel=0.03)
    box("tel_atap", (1.0, 1.0, 0.2), (0, 0, 2.6), merah, parent=tel, bevel=0.06)
    bidang("tel_kaca", 0.6, 1.5, (0, 0.46, 1.3), mat("tel_kaca", "#ffe6b0", emit="#ffd28a", strength=1.2), rotz=math.pi, parent=tel)
    bulan = bpy.data.lights.new("bulan", "SUN"); bulan.energy = 0.8; bulan.color = lin("#8aa4d6")
    link(bpy.data.objects.new("bulan", bulan)).rotation_euler = (math.radians(50), 0, math.radians(200))
    # lampu polisi biru-merah berkedip di luar jendela
    pol = bpy.data.lights.new("polisi", "POINT"); pol.energy = 0.0; pol.shadow_soft_size = 0.5
    po = link(bpy.data.objects.new("polisi", pol)); po.location = (3.5, 6.5, 1.0)
    f = 1
    while f < RANGE["3c"][1]:
        for df, col, e in ((0, "#ff2a2a", 220), (6, "#2a5bff", 220), (12, "#ff2a2a", 0)):
            pol.color = lin(col); pol.keyframe_insert("color", frame=f + df); pol.energy = e; pol.keyframe_insert("energy", frame=f + df)
        f += 18
    # ---------- 2a: luar gedung, dorong ke jendela ----------
    cam("2a", (0.9, 13.5, 0.6), (1.7, 2.8, 2.6), 22, keys_loc=[(1.0, (1.2, 10.5, 0.9))], keys_tgt=[(1.0, (1.7, 2.8, 2.0))], goyang=0.0015)
    for (x, z, e) in ((-4.2, 1.75, 1), (-1.6, 4.6, 1), (4.6, 4.6, 1)):
        ld = bpy.data.lights.new("jdl_L", "AREA"); ld.energy = 40; ld.size = 1.0; ld.color = lin("#ffb357")
        lo = link(bpy.data.objects.new("jdl_L", ld)); lo.location = (x, YF + 0.6, z); lo.rotation_euler = (math.radians(-90), 0, 0)
    # ---------- 3a: penyidik menancapkan kartu ke-7 ----------
    a, b, _ = RANGE["3a"]
    # menghadap papan (rotz π), berdiri tepat di depan kartu 7 supaya telapak menyentuhnya (diukur: offset telapak (−0,23, +0,22, 1,33))
    RZ3A = math.pi
    P = T("Penyidik", (0.16, 2.28, 0), RZ3A, kulit="#e2b896", baju="#a88f63", celana="#3a3a40", rambut="#4a3424", seed=51)
    k7 = obj["kartu7"]
    pin7 = F(W("tujuh"))
    seketika(P, 1, shR=(-0.9, 0.1, 0), elR=1.35, neck=(0.0, 0, 0))
    lihat(P, a + 4, yaw=0.15, pitch=-0.1, dur=10)
    ekspresi_seketika(P, 1, "fokus")
    kartu_tangan = bidang("kartu_tangan", 0.42, 0.29, (0, 0, 0), mat_img("img_kartu7", "kartu_7.png", rough=0.8))
    h = tangan_di(P, "R", a)
    kartu_tangan.location = h + Vector((-0.05, 0.05, 0.08)); kartu_tangan.rotation_euler = (0.2, 0, RZ3A + math.pi)
    ambil(kartu_tangan, P, "R", a)
    pose(P, pin7 - 22, dur=16, tinggi=0.06, shR=(-2.5, 0.1, 0), elR=0.1, spine=(-0.04, 0, 0), neck=(-0.15, 0, 0.1))
    tampak(k7, 1, False); tampak(k7, pin7, True); tampak(kartu_tangan, 1, True); tampak(kartu_tangan, pin7, False)
    pose(P, pin7 + 8, dur=14, tinggi=0.0, shR=(-0.3, 0.05, 0), elR=0.4, spine=(0, 0, 0))
    lihat(P, pin7 + 18, yaw=-0.25, pitch=0.05, dur=12)
    cam("3a", (-2.9, 0.2, 1.7), (-0.25, 2.2, 1.62), 28, keys_loc=[(1.0, (-2.6, 0.5, 1.68))])   # lebih menyamping: kepala tidak menutupi kartu 7
    # ---------- 3b: meja barang bukti (penyidik disembunyikan agar tidak menutupi) ----------
    tampak(P["root"], 1, True); tampak(P["root"], RANGE["3b"][0], False)   # sebelumnya tanpa key frame 1 → penyidik hilang di 3a
    a3, b3, _ = RANGE["3b"]
    cu = bpy.data.objects["cangkir"]; tampak(cu, 1, True); tampak(cu, a3, False); tampak(cu, b3 + 1, True)   # cangkir teh di depan deretan botol bukti → mengganggu
    cam("3b", (-0.8, -0.3, 1.18), (-0.35, 0.45, 0.98), 40, keys_loc=[(1.0, (-0.25, -0.3, 1.18))], keys_tgt=[(1.0, (0.2, 0.45, 0.98))])
    # ---------- 3c: satu botol, isi bergoyang, lampu berkedip ----------
    a, b, _ = RANGE["3c"]
    bk = obj["bukti1"]
    kunci(bk, "rotation_euler", [(a, tuple(bk.rotation_euler)), (a + 10, (0.04, 0.0, bk.rotation_euler.z)), (a + 22, (-0.03, 0.02, bk.rotation_euler.z)), (a + 34, (0.0, 0.0, bk.rotation_euler.z))])
    lm = obj["lampu_meja_L"]; energi(lm, [(a + 20, 260), (a + 21, 30), (a + 23, 200), (a + 24, 40), (a + 27, 260)])
    p = bk.location
    cam("3c", (p.x + 0.05, p.y - 0.45, 1.02), (p.x, p.y, 0.98), 55, keys_loc=[(1.0, (p.x + 0.03, p.y - 0.36, 1.0))], dof=(bk, 2.0))


# ================= SET C: kamar mandi =================
def bangun_C():
    set_kamar_mandi()
    obj = bpy.data.objects
    YB = 1.25; MEJA = 0.855
    K = T("Kamu", (0.05, 0.22, 0), math.pi + 0.1, kulit="#8d5b3c", baju="#6f8a6a", celana="#2f3b4e", rambut="#141210", seed=22)
    # ---------- 6a: dekat tangan menuang sampo (tangan & lengan bawah tiruan, tubuh disembunyikan) ----------
    a, b, _ = RANGE["6a"]
    tampak(K["root"], a, False); tampak(K["root"], RANGE["6b"][0], True)
    for n in ("sampo",): tampak(obj[n], a, False); tampak(obj[n], RANGE["6b"][0], True)
    kulit = mat("kulit_#8d5b3c", "#8d5b3c", rough=0.55); lengan = mat("baju_#6f8a6a", "#6f8a6a")
    # botol travel di meja kanan wastafel (bak x ±0,26 / y 0,76–1,14; meja sampai x 0,78) — bukan di dalam bak
    TX, TY = 0.45, 0.84
    tv = botol("travel_isi", (TX, TY, MEJA), h=0.11, r=0.022, isi=mat("sampo_isi", "#f3a6c3"), frac=0.12, tutup="#3a8fd0")
    tv_tutup = [o for o in tv.children if o.name.startswith("travel_isi_tutup")][0]
    tv_tutup.location = (0.075, -0.02, 0.008)                     # tutup dilepas, tergeletak di samping kanan
    isi = [o for o in tv.children if o.name.startswith("travel_isi_isi")][0]
    t0, t1 = a + 22, b - 10                                       # sampo mengalir
    kunci(isi, "scale", [(t0, (1, 1, 1)), (t1, (1, 1, 4.6))])
    kunci(isi, "location", [(t0, tuple(isi.location)), (t1, (isi.location.x, isi.location.y, isi.location.z * 4.6))])
    # tangan kiri memegang botol travel (telapak di sisi kiri botol, lengan keluar bingkai ke kiri-depan)
    kiri = empty("tangan_kiri", (0, 0, 0))
    tk = Vector((TX - 0.04, TY + 0.012, MEJA + 0.045))           # di kiri-belakang botol (dari kamera) → botol & isinya tidak tertutup
    G(sphere("tk_telapak", 0.04, tuple(tk), kulit, scale=(0.75, 0.9, 1.05), parent=kiri))
    G(sphere("tk_jempol", 0.013, (TX - 0.018, TY - 0.016, MEJA + 0.06), kulit, parent=kiri))
    G(rod("tk_lengan", tuple(tk + Vector((-0.025, 0.0, -0.005))), (0.02, 0.62, 0.9), 0.038, lengan, parent=kiri, seg=16))
    # tangan kanan + botol sampo: pivot di telapak, berputar pada sumbu Y dunia; lengan searah sumbu putar (−Y) → tidak ikut mengayun
    TH = -2.05                                                    # sudut tuang
    mulut = Vector((0.13 * math.sin(TH), 0, 0.13 * math.cos(TH)))   # mulut botol sampo relatif telapak
    piv = Vector((TX, TY, MEJA + 0.18)) - mulut                   # mulut 8 cm di atas mulut botol travel
    kanan = empty("tangan_kanan", tuple(piv))
    sp = botol("sampo_tuang", (0, 0, -0.11), h=0.26, r=0.05, isi=None, badan=mat("sampo_badan", "#e57fa3"), tutup="#ffffff", label="#ffffff", parent=kanan)
    G(sphere("tkn_telapak", 0.05, (0.0, -0.045, -0.02), kulit, scale=(1.0, 0.7, 1.1), parent=kanan))
    for j in range(3): G(sphere("tkn_jari", 0.014, (0.035, -0.03 + j * 0.03, -0.02 + j * 0.01), kulit, parent=kanan))
    G(rod("tkn_lengan", (0.0, -0.07, -0.02), (0.03, -0.5, -0.12), 0.045, lengan, parent=kanan, seg=16))
    kunci(kanan, "rotation_euler", [(a, (0, 0, 0)), (a + 6, (0, -0.15, 0)), (t0 - 2, (0, TH, 0)), (t1, (0, TH - 0.08, 0)), (b, (0, -1.25, 0))])
    for o in (kiri, kanan): tampak(o, 1, False); tampak(o, a, True); tampak(o, RANGE["6b"][0], False)
    m0 = piv + mulut
    aliran = rod("aliran", tuple(m0 + Vector((0, 0, -0.005))), (TX, TY, MEJA + 0.09), 0.0055, mat("sampo_isi", "#f3a6c3"))
    tampak(aliran, 1, False); tampak(aliran, t0, True); tampak(aliran, t1 + 1, False)
    # depan agak kiri, 50 mm (storyboard 6a): kedua botol + kedua telapak dalam bingkai, lengan masuk dari tepi
    cam("6a", (0.24, 0.1, 1.2), (0.5, 0.86, 1.0), 50, keys_loc=[(1.0, (0.26, 0.2, 1.17))], dof=(tv, 4.0))
    # ---------- 6b: menutup kantong, menatap cermin, senyum ----------
    a, b, _ = RANGE["6b"]
    pindah(K, a, (0.0, 0.36, 0), rotz=math.pi + 0.1)              # lengan chibi pendek: maju supaya tangan sampai ke kantong
    kantong = obj["kantong_bening"]; kantong.location = (-0.02, 0.715, MEJA + 0.07); kantong.rotation_euler = (0, 0, 0)
    for i in range(3):                                            # tiga botol travel di dalam kantong
        tb = obj[f"travel{i}"]; tb.location = (-0.1 + i * 0.08, 0.715, MEJA - 0.005)
    ritsl = box("ritsleting", (0.018, 0.09, 0.016), (-0.13, 0.715, MEJA + 0.158), mat("zip_km", "#3a8fd0", rough=0.4), bevel=0.004)
    sembunyi_sampai(ritsl, a)
    kunci(ritsl, "location", [(a + 4, (-0.13, 0.715, MEJA + 0.158)), (a + 20, (0.11, 0.715, MEJA + 0.158))])
    seketika(K, a, shR=(-0.95, -0.35, 0), elR=0.9, shL=(-0.95, -0.35, 0), elL=0.9, neck=(0.3, 0, 0), spine=(0.1, 0, 0))
    pose(K, a + 4, dur=16, shR=(-0.95, 0.05, 0), elR=0.9, shL=(-0.95, -0.35, 0), elL=0.9)   # tangan kanan menarik ritsleting
    ekspresi_seketika(K, a, "fokus")
    pose(K, a + 24, dur=18, shR=(-0.4, -0.1, 0), elR=1.1, shL=(-0.4, -0.1, 0), elL=1.1, neck=(-0.08, 0, 0.05), spine=(0, 0, 0))   # pelan: angkat kepala ke cermin
    ekspresi(K, a + 36, "senyum", dur=10)
    # 3/4 depan dari sisi jendela (−X), di antara Kamu dan cermin: wajah + kantong terlihat (storyboard 6b)
    cam("6b", (-1.25, 1.13, 1.32), (0.0, 0.6, 1.07), 28, keys_loc=[(1.0, (-1.2, 1.12, 1.31))], keys_tgt=[(0.45, (0.0, 0.6, 1.07)), (0.8, (0.0, 0.45, 1.13))])


# ================= SET D: Dublin =================
def bangun_D():
    set_bandara(True)
    obj = bpy.data.objects
    MEJA = 0.82
    P = T("PenumpangDublin", (-3.75, 0.1, 0), math.pi + 0.4, kulit="#e8c2a0", baju="#e8b730", celana="#2c3550", rambut="#8a5a2e", gaya_rambut="bun", seed=31)
    PD = T("PetugasDublin", (4.3, 0.45, 0), 0.25, kulit="#e0b08c", baju="#2b2f3a", celana="#22252c", rambut="#3a2a1c", seed=32)
    # ---------- 7a: nampan + botol 2 L masuk pemindai CT ----------
    a, b, _ = RANGE["7a"]
    for o in [o for o in obj if o.name.split(".")[0] in ("nampan2", "tas_nampan", "botol_nampan", "laptop")]:
        tampak(o, 1, False)                                   # nampan bawaan set → hanya nampan Dublin (botol 2 L) yang terlihat
    jl = empty("nampan_jalan", (-2.4, 0.8, 0.8))
    nampan("nampan_d", (0, 0, 0), parent=jl)
    G(box("tas_d", (0.4, 0.26, 0.2), (0.1, 0.02, 0.12), mat("ransel_#7a3b2e", "#7a3b2e", rough=0.8), parent=jl, bevel=0.05))
    b2 = botol("botol_2l", (-0.17, -0.05, 0.02), h=0.36, r=0.055, label="#3a8fd0", frac=0.85, parent=jl)
    kunci(jl, "location", [(a, (-3.0, 0.8, 0.8)), (b, (-1.4, 0.8, 0.8))], interp="LINEAR")
    seketika(P, 1, shR=(-0.9, 0.1, 0), elR=0.6, shL=(-0.8, -0.05, 0), elL=0.6, spine=(0.12, 0, 0))
    pose(P, a + 20, dur=12, shR=(0.0, 0.05, 0), elR=0.2, shL=(0.0, 0.05, 0), elL=0.2, spine=(0, 0, 0))
    lihat(P, a + 24, yaw=0.5, dur=10); ekspresi(P, a + 30, "senyum", dur=8)
    for e in tirai_pivot():
        if e.location.x < 0:
            kunci(e, "rotation_euler", [(b - 20, (0, 0, 0)), (b - 10, (0, -0.55, 0)), (b, (0, -0.45, 0))])
    # dekat & rendah di sisi ban berjalan: nampan + botol 2 L menuju mulut pemindai CT (penumpang di belakang, tidak menutupi)
    cam("7a", (-3.55, -0.72, 0.9), (-2.55, 0.85, 1.08), 24, keys_loc=[(1.0, (-2.75, -0.65, 0.86))], keys_tgt=[(1.0, (-1.15, 0.85, 1.12))])   # ikut nampan
    # ---------- 7b: hologram botol 3D berputar (ruang gelap terpisah) ----------
    a, b, _ = RANGE["7b"]
    H = empty("holo", (0, -60, 0))
    gelap = mat("holo_gelap", "#0b151c", rough=0.9)
    box("holo_ruang", (6, 6, 6), (0, 0, 2.0), gelap, parent=H, bevel=0)
    for o in H.children: o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
    grid = mat("holo_grid", "#1d4a52", emit="#2a7f7a", strength=1.5)
    for i in range(-6, 7):
        box("gx", (3.0, 0.006, 0.006), (0, i * 0.25, -0.98), grid, parent=H, bevel=0)
        box("gy", (0.006, 3.0, 0.006), (i * 0.25, 0, -0.98), grid, parent=H, bevel=0)
    putar_ = empty("holo_putar", (0, 0, -0.95), parent=H)
    kaca = mat_alpha("holo_kaca", "#59e3cf", 0.25, rough=0.2)
    m = kaca.node_tree.nodes["Principled BSDF"]; m.inputs["Emission Color"].default_value = (*lin("#59e3cf"), 1); m.inputs["Emission Strength"].default_value = 1.2
    air = mat_alpha("holo_air", "#4aa8ff", 0.6, rough=0.2)
    m = air.node_tree.nodes["Principled BSDF"]; m.inputs["Emission Color"].default_value = (*lin("#4aa8ff"), 1); m.inputs["Emission Strength"].default_value = 2.0
    hb = botol("holo_botol", (0, 0, 0), h=1.5, r=0.3, isi=air, frac=0.8, tutup="#59e3cf", badan=kaca, parent=putar_)
    kunci(putar_, "rotation_euler", [(a, (0, 0, 0)), (b, (0, 0, math.radians(300)))], interp="LINEAR")
    cincin = torus("holo_cincin", 0.38, 0.012, (0, 0, -0.9), mat("holo_cincin", "#bffff4", emit="#bffff4", strength=12), parent=H)
    kunci(cincin, "location", [(a, (0, 0, -0.9)), (a + 30, (0, 0, 0.6)), (a + 60, (0, 0, -0.6)), (b, (0, 0, 0.2))])
    cek = empty("holo_cek", (0.36, -0.3, 0.72), parent=H)              # masuk bingkai 9:16 (sebelumnya terpotong pojok kanan atas)
    hijau = mat("holo_hijau", "#2fbf71", emit="#2fbf71", strength=3); putih = mat("holo_putih", "#ffffff", emit="#ffffff", strength=3)
    cyl("cek_bulat", 0.2, 0.03, (0, 0, 0), hijau, rot=(math.pi / 2, 0, 0), parent=cek)
    rod("cek_a", (-0.09, -0.03, 0.0), (-0.025, -0.03, -0.07), 0.025, putih, parent=cek); rod("cek_b", (-0.025, -0.03, -0.07), (0.1, -0.03, 0.08), 0.025, putih, parent=cek)
    fc = F(W("kini"))
    kunci(cek, "scale", [(1, (0.001,) * 3), (fc, (0.001,) * 3), (fc + 4, (1.2,) * 3), (fc + 8, (1.0,) * 3)])
    hl = bpy.data.lights.new("holo_L", "POINT"); hl.energy = 30; hl.color = lin("#59e3cf")
    link(bpy.data.objects.new("holo_L", hl)).location = (0.5, -61.5, 1.0)
    cam("7b", (0, -62.9, 0.0), (0, -60, -0.15), 35, keys_loc=[(1.0, (0, -62.6, 0.0))], goyang=0.0008)
    # ---------- 7c: penumpang lewat membawa botol besar, petugas mengangguk ----------
    a, b, _ = RANGE["7c"]
    pindah(P, a, (2.3, -0.25, 0), rotz=math.pi / 2)      # menghadap +X = arah jalan (sebelumnya -π/2 → jalan mundur)
    bawa = botol("botol_2l_bawa", (0, 0, 0), h=0.36, r=0.055, label="#3a8fd0", frac=0.85)
    seketika(P, a, shL=(-0.5, -0.15, 0), elL=1.3, shR=(0, 0.05, 0), elR=0.2, spine=(0, 0, 0))   # botol di tangan kiri = sisi kamera
    h = tangan_di(P, "L", a + 1)
    bawa.location = h + Vector((0, 0, -0.12)); sembunyi_sampai(bawa, a)
    ambil(bawa, P, "L", a + 1)
    tampak(b2, 1, True); tampak(b2, a, False)
    seketika(P, a, hipL=(0, 0, 0), hipR=(0, 0, 0), knL=0.0, knR=0.0)   # kaki tetap lurus sebelum melangkah
    jalan(P, a + 4, b, (2.3, -0.25, 0), (5.6, -0.7, 0), langkah=10, ayun=0.35, lengan=False)
    lihat_seketika(P, a, yaw=-0.3, pitch=0.0)                 # luruskan tolehan dari 7a, sedikit ke arah kamera
    ekspresi(P, a + 2, "senyum", dur=6)
    lihat(PD, a + 10, yaw=-0.3, dur=8); ekspresi(PD, a + 14, "senyum", dur=6)
    for k in (22, 32):                                     # sesudah penumpang lewat di depannya → anggukan terlihat
        pose(PD, a + 22 + k, dur=5, overshoot=0, neck=(0.25, 0, -0.3)); pose(PD, a + 27 + k, dur=5, overshoot=0, neck=(0.0, 0, -0.3))
    cam("7c", (3.4, -3.4, 1.35), (2.6, -0.3, 1.1), 32, keys_loc=[(1.0, (5.9, -3.3, 1.35))], keys_tgt=[(1.0, (5.2, -0.6, 1.1))])   # kamera sedikit di depan arah jalan → wajah 3/4 depan


# ================= SET G: globe di meja kayu =================
def bangun_G():
    W_ = bpy.data.worlds.new("ruang_globe"); scn.world = W_; W_.use_nodes = True
    bg = W_.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*lin("#2a2018"), 1); bg.inputs["Strength"].default_value = 0.4
    meja = mat_textured("meja_globe", "#7a4f2c", "#5e3b20", "wood", 3)
    G(box("meja", (3, 2, 0.08), (0, 0, 0.6), meja, bevel=0.02))
    box("dinding_g", (8, 0.1, 5), (0, 2.5, 2.5), mat("dinding_g", "#4a3a2c", rough=0.9), bevel=0)
    rak = mat_textured("rak", "#5a3a22", "#4a2e1a", "wood", 3)
    for z in (1.2, 1.8, 2.4):
        box("rak_papan", (3.4, 0.35, 0.05), (0, 2.3, z), rak, bevel=0.01)
        for i in range(14):
            col = ("#8a2e2a", "#2f5a7a", "#d2a23c", "#3c6a4a", "#6a4a7a")[i % 5]
            box("buku", (0.08, 0.25, 0.32 + 0.06 * (i % 3)), (-1.5 + i * 0.22, 2.25, z + 0.19 + 0.03 * (i % 3)), mat("buku_" + col, col, rough=0.7), bevel=0.01)
    emas = mat("emas_globe", "#c8a03a", rough=0.3, metal=0.9)
    G(cyl("alas_globe", 0.22, 0.05, (0, 0, 0.665), emas)); G(cyl("tiang_globe", 0.025, 0.18, (0, 0, 0.78), emas))
    poros = empty("poros", (0, 0, 1.25)); poros.rotation_euler = (0, math.radians(23), 0)
    G(torus("meridian", 0.4, 0.012, (0, 0, 0), emas, rot=(math.pi / 2, 0, 0), parent=poros))
    bola = empty("bola", (0, 0, 0), parent=poros)
    # bahan globe: koordinat objek → lintang/bujur → dua tekstur (biasa / Indonesia disorot), faktor dikunci
    m = bpy.data.materials.new("globe"); m.use_nodes = True; N = m.node_tree.nodes; L = m.node_tree.links
    b_ = N["Principled BSDF"]; b_.inputs["Roughness"].default_value = 0.35
    tc = N.new("ShaderNodeTexCoord"); nv = N.new("ShaderNodeVectorMath"); nv.operation = "NORMALIZE"; L.new(tc.outputs["Object"], nv.inputs[0])
    sp = N.new("ShaderNodeSeparateXYZ"); L.new(nv.outputs[0], sp.inputs[0])
    at = N.new("ShaderNodeMath"); at.operation = "ARCTAN2"; L.new(sp.outputs["Y"], at.inputs[0]); L.new(sp.outputs["X"], at.inputs[1])
    u = N.new("ShaderNodeMath"); u.operation = "MULTIPLY_ADD"; u.inputs[1].default_value = 1 / (2 * math.pi); u.inputs[2].default_value = 0.5; L.new(at.outputs[0], u.inputs[0])
    asn = N.new("ShaderNodeMath"); asn.operation = "ARCSINE"; L.new(sp.outputs["Z"], asn.inputs[0])
    v = N.new("ShaderNodeMath"); v.operation = "MULTIPLY_ADD"; v.inputs[1].default_value = 1 / math.pi; v.inputs[2].default_value = 0.5; L.new(asn.outputs[0], v.inputs[0])
    cb = N.new("ShaderNodeCombineXYZ"); L.new(u.outputs[0], cb.inputs["X"]); L.new(v.outputs[0], cb.inputs["Y"])
    t1 = N.new("ShaderNodeTexImage"); t1.image = bpy.data.images.load(os.path.join(TEX, "peta_dunia.png")); t1.extension = "EXTEND"
    t2 = N.new("ShaderNodeTexImage"); t2.image = bpy.data.images.load(os.path.join(TEX, "peta_dunia_id.png")); t2.extension = "EXTEND"
    L.new(cb.outputs[0], t1.inputs["Vector"]); L.new(cb.outputs[0], t2.inputs["Vector"])
    mx = N.new("ShaderNodeMix"); mx.data_type = "RGBA"; L.new(t1.outputs["Color"], mx.inputs[6]); L.new(t2.outputs["Color"], mx.inputs[7])
    L.new(mx.outputs[2], b_.inputs["Base Color"])
    G(sphere("globe", 0.36, (0, 0, 0), m, seg=64, parent=bola))
    a, b, _ = RANGE["G"]
    fac = mx.inputs["Factor"]
    fac.default_value = 0.0; fac.keyframe_insert("default_value", frame=b - 10)
    fac.default_value = 1.0; fac.keyframe_insert("default_value", frame=b - 4)
    # bujur λ menghadap kamera (−Y) bila rotasi bola = −90° − λ
    kunci(bola, "rotation_euler", [(a, (0, 0, math.radians(-90 - 0))), (b - 6, (0, 0, math.radians(-90 - 112))), (b, (0, 0, math.radians(-90 - 114)))])
    def titik(lat, lon, r=0.362):
        la, lo = math.radians(lat), math.radians(lon)
        return Vector((r * math.cos(la) * math.cos(lo), r * math.cos(la) * math.sin(lo), r * math.sin(la)))
    lon_lat = {"London": (51.5, -0.1), "NewYork": (40.7, -74.0), "Toronto": (43.7, -79.4), "Dubai": (25.2, 55.3), "Delhi": (28.6, 77.2),
               "Tokyo": (35.7, 139.7), "Singapura": (1.35, 103.8), "Sydney": (-33.9, 151.2), "Johannesburg": (-26.2, 28.0), "Moskwa": (55.8, 37.6),
               "SaoPaulo": (-23.5, -46.6), "Jakarta": (-6.2, 106.8)}
    nyala = mat("busur", "#ffd27a", emit="#ffd27a", strength=6); jingga = mat("busur_id", "#ff8a2a", emit="#ff8a2a", strength=10)
    asal = titik(*lon_lat["London"])
    urut = ["Moskwa", "NewYork", "Toronto", "Dubai", "Johannesburg", "Delhi", "SaoPaulo", "Singapura", "Tokyo", "Sydney", "Jakarta"]
    for i, kota in enumerate(urut):
        tuju = titik(*lon_lat[kota])
        cd = bpy.data.curves.new("busur_" + kota, "CURVE"); cd.dimensions = "3D"; cd.bevel_depth = 0.004 if kota != "Jakarta" else 0.007
        sp_ = cd.splines.new("POLY"); n = 24; sp_.points.add(n - 1)
        for k in range(n):
            t = k / (n - 1)
            d = asal.lerp(tuju, t).normalized() * (0.362 + 0.09 * math.sin(math.pi * t) * (asal - tuju).length / 0.7)
            sp_.points[k].co = (*d, 1)
        ob = link(bpy.data.objects.new("busur_" + kota, cd)); ob.parent = bola; cd.materials.append(jingga if kota == "Jakarta" else nyala)
        f0 = a + 2 + i * 2 if kota != "Jakarta" else a + 14
        cd.bevel_factor_end = 0.0; cd.keyframe_insert("bevel_factor_end", frame=f0)
        cd.bevel_factor_end = 1.0; cd.keyframe_insert("bevel_factor_end", frame=f0 + (10 if kota != "Jakarta" else 22))
    pin = empty("pin_jkt", titik(*lon_lat["Jakarta"], r=0.37), parent=bola)
    pin.rotation_mode = "QUATERNION"; pin.rotation_quaternion = titik(*lon_lat["Jakarta"]).to_track_quat("Z", "Y")
    G(sphere("pin_kepala", 0.022, (0, 0, 0.05), mat("pin_merah", "#d63a2a", rough=0.3), parent=pin))
    G(cyl("pin_batang", 0.005, 0.05, (0, 0, 0.025), mat("pin_besi", "#cccccc", metal=1.0, rough=0.2), parent=pin))
    kunci(pin, "scale", [(1, (0.001,) * 3), (b - 10, (0.001,) * 3), (b - 6, (1.3,) * 3), (b - 3, (1.0,) * 3)])
    for nm, loc, e, col in (("kunci_g", (1.2, -1.2, 2.2), 260, "#ffd7a0"), ("tepi_g", (-1.3, 0.8, 1.8), 120, "#9fc3ff")):
        ld = bpy.data.lights.new(nm, "AREA"); ld.energy = e; ld.size = 1.2; ld.color = lin(col)
        lo = link(bpy.data.objects.new(nm, ld)); lo.location = loc
        c_ = lo.constraints.new("TRACK_TO"); c_.target = poros; c_.track_axis = "TRACK_NEGATIVE_Z"; c_.up_axis = "UP_Y"
    cam("G", (0.0, -1.55, 1.3), (0.0, 0.0, 1.2), 50, keys_loc=[(1.0, (0.0, -1.4, 1.28))], dof=(poros, 4.0), goyang=0.001)


{"A": bangun_A, "B": bangun_B, "C": bangun_C, "D": bangun_D, "G": bangun_G}[SET]()
outline_objek(S.GARIS, 0.012)
bloom(strength=0.35, threshold=1.3)


for n, c in CAM.items():
    mk = scn.timeline_markers.new(n, frame=RANGE[n][0]); mk.camera = c
scn.camera = CAM[MINE[0]]


def kamera_di(f):
    for mk in sorted(scn.timeline_markers, key=lambda m: m.frame):
        if mk.frame <= f: scn.camera = mk.camera



if "--simpan" in argv:
    os.makedirs(OUT, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"adegan_{SET}.blend"))
if "--cek" in argv:
    os.makedirs(os.path.join(OUT, "cek"), exist_ok=True)
    for n in ([opt("--shot")] if opt("--shot") else MINE):
        a, b, _ = RANGE[n]
        for tag, f in (("a", a + 2), ("b", (a + b) // 2), ("c", b - 1)) if "--tiga" in argv else (("b", (a + b) // 2),):
            scn.frame_set(f); kamera_di(f)
            scn.render.filepath = os.path.join(OUT, "cek", f"{n}{tag}_{f:04d}.png"); bpy.ops.render.render(write_still=True)
if opt("--f"):
    os.makedirs(os.path.join(OUT, "cek"), exist_ok=True)
    for f in [int(x) for x in opt("--f").split(",")]:
        scn.frame_set(f); kamera_di(f)
        scn.render.filepath = os.path.join(OUT, "cek", f"f_{f:04d}.png"); bpy.ops.render.render(write_still=True)
if "--anim" in argv:
    scn.render.image_settings.file_format = "PNG"
    scn.render.filepath = os.path.join(OUT, "frames", "f_")
    rentang = []
    if opt("--range"):
        rentang = [tuple(int(x) for x in opt("--range").split(","))]
    else:
        rentang = [RANGE[n][:2] for n in ([opt("--shot")] if opt("--shot") else MINE)]
    for a, b in rentang:
        scn.frame_start, scn.frame_end = a, b
        bpy.ops.render.render(animation=True)
        print("selesai", a, b)
