"""Cek tabrakan/tembus di adegan Blender (dipanggil dari umum.selesai saat argumen `--tabrakan`), tanpa render.

Kenapa perlu: tokoh dan benda digerakkan lewat kunci koordinat, dan Blender tidak punya tabrakan otomatis.
Benda bisa saling menembus tanpa ketahuan, karena lembar QA hanya mengambil 3 frame per shot.

Cara kerja: tiap `langkah` frame di setiap shot, semua mesh yang dirender dikelompokkan per "benda". Kelompoknya:
tokoh beserta semua anaknya, termasuk barang yang dipegang; atau objek akar beserta anaknya. Lalu tiap pasang
kelompok yang kotak batasnya bersinggungan diuji tumpang-tindih segitiganya (BVH). Kedalaman tembus diperkirakan
dari titik sudut yang berada di dalam mesh lawan. Hanya yang terlihat kamera yang dilaporkan; yang tersembunyi
di belakang benda lain tetap ikut. Kaki/sepatu yang menyentuh lantai diabaikan bila dalamnya < `abai_kaki`.
Kamera di dalam benda juga dicek: sinar dari kamera mengenai sisi dalam mesh.

Hasil: <out>/tabrakan-<SET>.json + ringkasan di stdout (baris "TABRAKAN ...").
"""
import bpy, json, os, math
from mathutils import Vector
from mathutils.bvhtree import BVHTree
from bpy_extras.object_utils import world_to_camera_view

KAKI = ("sepatu", "betis", "paha", "kaki")
EFEK = ("ledak", "api", "asap", "puing", "bara", "kilat", "cincin", "kaca")


def _akar(ob, akar_tokoh):
    o = ob
    while o is not None:
        if o.name in akar_tokoh: return o.name
        if o.parent is None: return o.name
        o = o.parent
    return ob.name


def _tampak(ob):
    o = ob
    while o is not None:
        if o.hide_render: return False
        o = o.parent
    s = ob.matrix_world.to_scale()
    return min(abs(s.x), abs(s.y), abs(s.z)) > 1e-3


def _bvh(ob):
    me = ob.data
    mw = ob.matrix_world
    vs = [mw @ v.co for v in me.vertices]
    fs = [tuple(p.vertices) for p in me.polygons]
    if not fs: return None, None
    return BVHTree.FromPolygons(vs, fs, all_triangles=False), vs


def _kotak(vs):
    xs = [v.x for v in vs]; ys = [v.y for v in vs]; zs = [v.z for v in vs]
    return (min(xs), min(ys), min(zs)), (max(xs), max(ys), max(zs))


def _singgung(a, b, sela=0.0):
    return all(a[0][i] - sela <= b[1][i] and b[0][i] - sela <= a[1][i] for i in range(3))


def _dalam(bvh, titik):
    """Kedalaman titik di dalam mesh `bvh` (0 bila di luar). Normal BVH mengarah keluar bila mesh tertutup & rapi."""
    hit = bvh.find_nearest(titik)
    if hit is None or hit[0] is None: return 0.0
    p, n, _, d = hit
    return d if (titik - p).dot(n) < 0 else 0.0


def periksa(scn, tokoh_akar, rentang, kamera_di, out, set_nama, langkah=3, abai_kaki=0.03, ambang=0.015, abai=()):
    """rentang = {shot: (a, b)}; tokoh_akar = set nama objek akar tokoh; kamera_di(f) memasang kamera shot."""
    hasil = {}
    for shot, (a, b) in rentang.items():
        temuan = {}
        frames = list(range(a, b + 1, langkah))
        if frames[-1] != b: frames.append(b)
        for f in frames:
            scn.frame_set(f); kamera_di(f)
            cam = scn.camera
            if cam is None: continue
            dg = bpy.context.evaluated_depsgraph_get()
            grup = {}
            for ob in scn.objects:
                if ob.type != "MESH" or not _tampak(ob): continue
                if any(k in ob.name for k in abai): continue
                if not ob.data.polygons: continue
                grup.setdefault(_akar(ob, tokoh_akar), []).append(ob)
            # kotak dunia per objek (pakai bound_box agar murah), lalu per grup
            kotak_ob, kotak_g = {}, {}
            for g, obs in grup.items():
                for ob in obs:
                    cs = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
                    kotak_ob[ob.name] = _kotak(cs)
                lo = tuple(min(kotak_ob[o.name][0][i] for o in obs) for i in range(3))
                hi = tuple(max(kotak_ob[o.name][1][i] for o in obs) for i in range(3))
                kotak_g[g] = (lo, hi)
            nama = list(grup)
            dinamis = [g for g in nama if g in tokoh_akar or _bergerak(grup[g])]
            cache = {}

            def bv(ob):
                if ob.name not in cache: cache[ob.name] = _bvh(ob)
                return cache[ob.name]

            diuji = set()
            for g1 in dinamis:
                for g2 in nama:
                    if g1 == g2 or (g2, g1) in diuji: continue
                    diuji.add((g1, g2))
                    if not _singgung(kotak_g[g1], kotak_g[g2]): continue
                    for o1 in grup[g1]:
                        for o2 in grup[g2]:
                            if not _singgung(kotak_ob[o1.name], kotak_ob[o2.name]): continue
                            t1, v1 = bv(o1); t2, v2 = bv(o2)
                            if t1 is None or t2 is None: continue
                            pas = t1.overlap(t2)
                            if not pas: continue
                            # kedalaman: titik sudut o1 di dalam o2 dan sebaliknya (hanya titik di dekat segitiga yang beririsan)
                            i1 = {i for i, _ in pas}; i2 = {j for _, j in pas}
                            p1 = [v1[k] for i in i1 for k in o1.data.polygons[i].vertices]
                            p2 = [v2[k] for j in i2 for k in o2.data.polygons[j].vertices]
                            d = max([_dalam(t2, p) for p in p1] + [_dalam(t1, p) for p in p2] + [0.0])
                            kaki = any(k in o1.name for k in KAKI) or any(k in o2.name for k in KAKI)
                            if d < ambang or (kaki and d < abai_kaki): continue
                            # terlihat kamera?
                            pusat = sum(p1[:50], Vector()) / max(1, len(p1[:50]))
                            uv = world_to_camera_view(scn, cam, pusat)
                            if not (-0.02 <= uv.x <= 1.02 and -0.02 <= uv.y <= 1.02 and uv.z > 0): continue
                            kunci = f"{g1} × {g2}"
                            t = temuan.setdefault(kunci, {"frame": [], "maks_cm": 0.0, "bagian": set(), "layar": None})
                            if f not in t["frame"]: t["frame"].append(f)
                            if d * 100 > t["maks_cm"]:
                                t["maks_cm"] = round(d * 100, 1); t["layar"] = (round(uv.x, 2), round(1 - uv.y, 2))
                            t["bagian"].add(f"{o1.name}/{o2.name}")
            # benda bergerak yang masuk ke bawah tanah (lantai berupa bidang tipis: uji kedalaman di atas tidak mempan)
            for g in dinamis:
                if any(k in g for k in EFEK): continue      # api/asap/puing ledakan memang menembus tanah
                for ob in grup[g]:
                    zmin = kotak_ob[ob.name][0][2]
                    if zmin < -0.08:                    # kotak dari bound_box membesar bila diputar (roda): pastikan dengan titik sudut asli
                        mw = ob.matrix_world
                        zmin = min((mw @ v.co).z for v in ob.data.vertices)
                    if zmin < -0.08:
                        c = Vector([(kotak_ob[ob.name][0][i] + kotak_ob[ob.name][1][i]) / 2 for i in range(3)])
                        uv = world_to_camera_view(scn, cam, c)
                        if not (-0.02 <= uv.x <= 1.02 and -0.02 <= uv.y <= 1.02 and uv.z > 0): continue
                        t = temuan.setdefault(f"{g} DI BAWAH TANAH", {"frame": [], "maks_cm": 0.0, "bagian": set(), "layar": None})
                        if f not in t["frame"]: t["frame"].append(f)
                        if -zmin * 100 > t["maks_cm"]: t["maks_cm"] = round(-zmin * 100, 1); t["layar"] = (round(uv.x, 2), round(1 - uv.y, 2))
                        t["bagian"].add(ob.name)
            # kamera di dalam benda
            dalam = _kamera_di_dalam(scn, cam, dg)
            if dalam:
                t = temuan.setdefault(f"KAMERA × {dalam}", {"frame": [], "maks_cm": 0.0, "bagian": set(), "layar": None})
                t["frame"].append(f)
        # jalan mundur/menyamping: tokoh berpindah > 0,15 m/dtk tapi arah hadapnya (sumbu -Y lokal) tidak searah gerak
        for f0, f1 in zip(frames, frames[1:]):
            pos = {}
            for fx in (f0, f1):
                scn.frame_set(fx)
                for nm in tokoh_akar:
                    r = scn.objects.get(nm)
                    if r is None or not _tampak_akar(r): continue
                    pos.setdefault(nm, []).append((r.matrix_world.translation.copy(), (r.matrix_world.to_3x3() @ Vector((0, -1, 0)))))
            for nm, ps in pos.items():
                if len(ps) < 2: continue
                v = ps[1][0] - ps[0][0]; v.z = 0
                laju = v.length * scn.render.fps / (f1 - f0)
                if laju < 0.15: continue
                hadap = ps[0][1].copy(); hadap.z = 0
                if hadap.length < 1e-6: continue
                c = hadap.normalized().dot(v.normalized())
                if c < 0.5:
                    kunci = f"{nm} JALAN {'MUNDUR' if c < -0.3 else 'MENYAMPING'}"
                    t = temuan.setdefault(kunci, {"frame": [], "maks_cm": 0.0, "bagian": set(), "layar": None})
                    t["frame"].append(f0); t["bagian"].add(f"cos={c:.2f} laju={laju:.2f}m/dtk")
        for t in temuan.values():
            t["bagian"] = sorted(t["bagian"])[:6]
        hasil[shot] = temuan
        for k, t in sorted(temuan.items(), key=lambda kv: -kv[1]["maks_cm"]):
            print(f"TABRAKAN {shot} | {k} | maks {t['maks_cm']} cm | frame {t['frame'][0]}–{t['frame'][-1]} ({len(t['frame'])}x) "
                  f"| layar {t['layar']} | {', '.join(t['bagian'][:3])}")
        if not temuan: print(f"TABRAKAN {shot} | bersih")
    os.makedirs(out, exist_ok=True)
    p = os.path.join(out, f"tabrakan-{set_nama}.json")
    with open(p, "w", encoding="utf-8") as fh:
        json.dump(hasil, fh, indent=2, ensure_ascii=False)
    print("TABRAKAN laporan:", p)
    return hasil


def _tampak_akar(r):
    if r.hide_render: return False
    return any(_tampak(o) for o in r.children_recursive if o.type == "MESH")


def _bergerak(obs):
    """Grup dianggap dinamis bila objeknya (atau induknya) punya animasi transform."""
    for ob in obs:
        o = ob
        while o is not None:
            ad = o.animation_data
            if ad and ad.action and any(fc.data_path in ("location", "rotation_euler", "scale") for fc in ad.action.fcurves):
                return True
            o = o.parent
    return False


def _kamera_di_dalam(scn, cam, dg):
    asal = cam.matrix_world.translation
    arah = [Vector(v) for v in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
    kena_dalam = {}
    for d in arah:
        ok, loc, n, _, ob, _ = scn.ray_cast(dg, asal, d, distance=50.0)
        if ok and ob is not None and n.dot(d) > 0 and _tampak(ob):        # objek tersembunyi (hide_render) tetap kena sinar
            kena_dalam[ob.name] = kena_dalam.get(ob.name, 0) + 1
    for nama, k in kena_dalam.items():
        if k >= 4: return nama
    return None
