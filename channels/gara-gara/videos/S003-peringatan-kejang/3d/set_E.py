"""Set E — meja diorama penjelasan, studio redup + lampu meja hangat (4a, 4b, 4c, 6b, 6c). Satuan meter (benda kecil).

Permukaan meja z 0,75. Kiri: TV tabung mini (−0,3, 0,1) memutar kartun yang sama (gambar diam = "membeku"), pita film merah–biru
keluar PERLAHAN dari sisi kanan TV (gambar diam yang bergeser, tidak berkedip), kerumunan ±40 figur kayu di depan TV, 5 di
antaranya perlahan menyala jingga lalu "menoleh" (miring/loncat kecil). Kanan: TV kecil + konsol generik tanpa merek dengan layar
"PERINGATAN KESEHATAN" (ikon ⚠ sama) + kartu tag 1993; lalu TV tabung lebih besar + kartu tag 1997 + map "Pedoman 1998" bercap merah.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as P

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.2)
OBJ = {}
Z = 0.75
TVM = Vector((-0.3, 0.12, Z)); TVK = Vector((0.52, 0.14, Z)); TVB = Vector((1.08, 0.2, Z))
PITA_X0 = -0.21                                   # pita tersembunyi seluruhnya di dalam TV mini (lebar badan ±0,09)


def kartu(nama, gambar, loc, rz, w=0.13):
    """Kartu tag berdiri miring (penyangga kecil di belakang)."""
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz)
    h = w * 360 / 700
    bidang(nama + "_muka", w, h, (0, 0, h / 2 + 0.004), mat_gambar("img_" + nama, tekstur(gambar), emit=0.15, alpha=True), rot=(-0.25, 0, 0), parent=root)
    box(nama + "_kaki", (0.02, 0.04, 0.004), (0, 0.02, 0.002), mat("kaki_kartu", "#3a2a1e"), parent=root, bevel=0)
    return root


def bangun_dunia():
    Langit("#120c08", "#1a120c", "#0c0806", 0.25)
    kayu = mat_textured("meja_diorama", "#3a2618", "#2c1c12", "wood", 2.5, rough=0.45)
    G(box("meja", (2.8, 1.4, 0.06), (0.35, 0.1, Z - 0.03), kayu, bevel=0.02), 0.006)
    for sx in (-1.3, 1.95):
        for sy in (-0.5, 0.7): G(box("kaki_meja", (0.08, 0.08, Z - 0.06), (sx, sy, (Z - 0.06) / 2), kayu, bevel=0.01), 0.005)
    box("lantai", (8, 8, 0.1), (0.3, 0, -0.05), mat("lantai_studio", "#1a1410", rough=0.9), bevel=0)
    box("dinding", (8, 0.1, 4), (0.3, 1.6, 2), mat_textured("dinding_studio", "#2a2018", "#241a14", "cloth", 3, rough=0.9), bevel=0)
    rk = mat_textured("rak_studio", "#4a3424", "#3c2a1c", "wood", 3, rough=0.6)
    for z in (1.0, 1.45, 1.9):
        G(box("rak_dinding", (1.6, 0.25, 0.03), (-0.4, 1.45, z), rk, bevel=0.005), 0.005)
    rr = random.Random(21)
    for z in (1.015, 1.465):
        x = -1.15
        while x < 0.35:
            w = rr.uniform(0.04, 0.07); hgt = rr.uniform(0.22, 0.32)
            box("buku_studio", (w, 0.18, hgt), (x + w / 2, 1.45, z + hgt / 2), mat(f"buku_s{int(x*100)%5}", rr.choice(("#5a2a22", "#2a3a5a", "#6a5a2a", "#2a4a3a", "#4a2a4a")), rough=0.7), bevel=0.003)
            x += w + 0.008
    # ---- lampu meja (lengan) — menyala sekali di awal 4a
    lm = empty("lampu_meja", (-0.95, 0.55, Z))
    hit = mat("lampu_meja_logam", "#2a2a2e", rough=0.35, metal=0.6)
    G(cyl("lm_alas", 0.09, 0.025, (0, 0, 0.012), hit, parent=lm), 0.004)
    G(rod("lm_lengan1", (0, 0, 0.02), (0.08, -0.05, 0.42), 0.012, hit, parent=lm), 0.004)
    G(rod("lm_lengan2", (0.08, -0.05, 0.42), (0.32, -0.22, 0.48), 0.012, hit, parent=lm), 0.004)
    tud = mat("lm_tudung", "#2f4a3a", rough=0.4, metal=0.3, emit="#ffd9a0", strength=0.0)
    G(cyl("lm_tudung", 0.1, 0.13, (0.36, -0.25, 0.44), tud, r2=0.04, rot=(0.5, -0.5, 0), parent=lm, seg=24), 0.004)
    sp = lampu("lm_cahaya", "SPOT", 0, "#ffd9a0", (-0.6, 0.3, Z + 0.42)); arahkan(sp, (-0.15, -0.05, Z)); sp.data.spot_size = 1.5; sp.data.spot_blend = 0.6
    OBJ["lm"] = sp
    lampu("isi_studio", "AREA", 20, "#ffcf9a", (0.4, -1.4, 1.8), ukuran=2.0)
    lk = lampu("lampu_kanan", "SPOT", 35, "#ffd9a0", (0.75, -0.3, Z + 0.9)); arahkan(lk, (0.75, 0.15, Z)); lk.data.spot_size = 1.2; lk.data.spot_blend = 0.7
    OBJ["lk"] = lk
    # ---- TV mini + pita film
    Tm = P.tv_tabung("tv_mini", tuple(TVM), rotz=0.0, s=0.4); OBJ["tvm"] = Tm
    Lm = P.layar_multi("tv_mini_layar", Tm["w"], Tm["h"], (0, 0, 0), ["kartun.png"], parent=Tm["layar"], kuat=1.4)
    lampu("tv_mini_cahaya", "AREA", 3, "#9fc3ff", (TVM.x, TVM.y - 0.2, Z + 0.12), ukuran=0.15).rotation_euler = (math.pi / 2, 0, 0)
    # pita film: hanya bagian di kanan pusat TV (x lokal > 0) yang tampak — sisanya "di dalam" TV. Ambang UV digerakkan driver
    # dari lokasi pita, jadi pita benar-benar meluncur keluar (tidak memendek/memipih) dan tak mencuat di kiri TV.
    mp_ = mat_gambar("img_pita", tekstur("pita_film.png"), emit=0.6)
    N = mp_.node_tree.nodes; Lk = mp_.node_tree.links; b_ = N["Principled BSDF"]; tx = next(n for n in N if n.type == "TEX_IMAGE")
    uv = N.new("ShaderNodeTexCoord"); sp = N.new("ShaderNodeSeparateXYZ"); Lk.new(uv.outputs["UV"], sp.inputs[0])
    gt = N.new("ShaderNodeMath"); gt.operation = "GREATER_THAN"; Lk.new(sp.outputs["X"], gt.inputs[0])
    Lk.new(gt.outputs[0], b_.inputs["Alpha"])
    for a_, v in (("surface_render_method", "DITHERED"), ("use_transparent_shadow", True)):
        try: setattr(mp_, a_, v)
        except Exception: pass
    pita = bidang("pita_film", 0.6, 0.06, (PITA_X0, 0.0, 0.11), mp_, parent=Tm["root"])
    d_ = gt.inputs[1].driver_add("default_value").driver; d_.type = "SCRIPTED"
    va = d_.variables.new(); va.name = "x"; va.targets[0].id = pita; va.targets[0].data_path = "location.x"
    d_.expression = "(0.3 - x) / 0.6"
    OBJ["pita"] = pita
    # ---- kerumunan figur kayu (depan TV mini)
    rr = random.Random(33); FIG = []
    pos = []
    while len(pos) < 40:
        p = Vector((rr.uniform(-0.72, 0.12), rr.uniform(-0.55, -0.12), Z))
        if all((p - q).length > 0.075 for q in pos): pos.append(p)
    warna = ("#c8a070", "#b88a5a", "#d6b282", "#a87a4a")
    for i, p in enumerate(pos):
        r, m = P.figur(f"fig{i}", tuple(p), warna=warna[i % 4], s=1.0)
        r.rotation_euler = (0, 0, rr.uniform(-0.3, 0.3))
        FIG.append((r, m))
    OBJ["fig"] = FIG
    # ---- TV kecil + konsol (1993) + kartu
    Tk = P.tv_tabung("tv_konsol", tuple(TVK), rotz=0.05, s=0.36)
    P.layar_multi("tv_konsol_layar", Tk["w"], Tk["h"], (0, 0, 0), ["konsol_peringatan.png"], parent=Tk["layar"], kuat=1.4)
    P.konsol("konsol", (TVK.x + 0.02, TVK.y - 0.22, Z), rotz=0.15)
    kartu("tag1993", "tag_1993.png", (TVK.x + 0.2, TVK.y - 0.2, Z), -0.35)
    # ---- TV besar (1997) + kartu + map Pedoman 1998 bercap
    Tb = P.tv_tabung("tv_besar", tuple(TVB), rotz=-0.1, s=0.62)
    P.layar_multi("tv_besar_layar", Tb["w"], Tb["h"], (0, 0, 0), ["kartun.png"], parent=Tb["layar"], kuat=1.4)
    lampu("tv_besar_cahaya", "AREA", 6, "#9fc3ff", (TVB.x, TVB.y - 0.3, Z + 0.17), ukuran=0.25).rotation_euler = (math.pi / 2, 0, 0)
    kartu("tag1997", "tag_1997.png", (TVB.x - 0.28, TVB.y - 0.28, Z), 0.25, w=0.15)
    mp = bidang("map_pedoman_e", 0.18, 0.24, (TVB.x + 0.3, TVB.y - 0.3, Z + 0.003), mat_gambar("img_map_e", tekstur("map_pedoman.png"), emit=0.1),
                rot=(-math.pi / 2, 0, 0.25))
    G(box("map_sampul", (0.19, 0.25, 0.006), (TVB.x + 0.3, TVB.y - 0.3, Z + 0.0), mat("sampul", "#c9b98a", rough=0.6), rot=(0, 0, 0.25), bevel=0.002), 0.002)


def bangun_shot():
    sp = OBJ["lm"].data
    a4 = RANGE["4a"][0]
    kunci(sp, "energy", [(1, 0.0), (a4 + 4, 22.0)], interp="CONSTANT")         # klik lampu meja (sekali)
    # ---------- 4a: TV mini, gambar membeku; dorong pelan
    a, b, _ = RANGE["4a"]
    cam("4a", (TVM.x + 0.05, TVM.y - 0.95, Z + 0.32), (TVM.x, TVM.y, Z + 0.12), 35, keys_loc=[(1.0, (TVM.x + 0.04, TVM.y - 0.78, Z + 0.28))])
    # ---------- 4b: pita film merah–biru keluar perlahan dari sisi kanan TV (bergeser, tidak berkedip)
    a, b, _ = RANGE["4b"]
    pita = OBJ["pita"]
    kunci(pita, "location", [(1, (PITA_X0, 0.0, 0.11)), (a + 4, (PITA_X0, 0.0, 0.11)), (b - 4, (0.36, 0.0, 0.11))])
    for f in (RANGE["4c"][0], RANGE["6b"][0]): pita.keyframe_insert("location", frame=f)
    # kamera di atas kepala kerumunan (figur ±0,1 m), menunduk ke pita — tak ada kepala menutupi pita
    cam("4b", (TVM.x + 0.12, TVM.y - 0.55, Z + 0.3), (TVM.x + 0.2, TVM.y, Z + 0.11), 40,
        keys_loc=[(1.0, (TVM.x + 0.42, TVM.y - 0.55, Z + 0.3))], keys_tgt=[(1.0, (TVM.x + 0.45, TVM.y, Z + 0.1))])
    # ---------- 4c: kerumunan figur; ±5 perlahan menyala jingga, lalu "menoleh" (miring + loncat kecil)
    a, b, _ = RANGE["4c"]
    f_n = K("4c", "sebagian") - 4
    terpilih = [3, 11, 19, 27, 36]
    for j, i in enumerate(terpilih):
        r, m = OBJ["fig"][i]
        bs = m.node_tree.nodes["Principled BSDF"]
        bs.inputs["Emission Color"].default_value = (*lin("#ff9a3a"), 1)
        f0 = f_n + j * 6
        P.kunci_nilai(bs.inputs["Emission Strength"], [(1, 0.0), (f0, 0.0), (f0 + 24, 2.2)])
        rz = r.rotation_euler.z; loc = tuple(r.location)
        fk = K("4c", "tidak") - 4 + j * 3
        kunci(r, "rotation_euler", [(fk, (0, 0, rz)), (fk + 6, (0.0, 0.0, rz + 0.6)), (fk + 12, (0.0, 0, rz + 0.5))])
        kunci(r, "location", [(fk, loc), (fk + 4, (loc[0], loc[1], loc[2] + 0.025)), (fk + 9, (loc[0], loc[1], loc[2] + 0.003))])
    cam("4c", (-0.25, -1.05, Z + 0.42), (-0.28, -0.15, Z + 0.06), 28, keys_loc=[(1.0, (-0.25, -1.22, Z + 0.5))])
    # ---------- 6b: TV kecil + konsol, layar peringatan (⚠ sama) — dorong pelan
    a, b, _ = RANGE["6b"]
    kunci(OBJ["lk"].data, "energy", [(1, 35.0)])
    cam("6b", (TVK.x + 0.05, TVK.y - 0.85, Z + 0.3), (TVK.x + 0.03, TVK.y - 0.05, Z + 0.1), 35, keys_loc=[(1.0, (TVK.x + 0.05, TVK.y - 0.68, Z + 0.26))])
    # ---------- 6c: geser kanan ke TV besar bertag 1997 + map Pedoman 1998
    a, b, _ = RANGE["6c"]
    cam("6c", (TVK.x + 0.15, TVK.y - 1.0, Z + 0.4), (TVK.x + 0.25, TVK.y, Z + 0.1), 28,
        keys_loc=[(1.0, (TVB.x + 0.05, TVB.y - 1.05, Z + 0.42))], keys_tgt=[(1.0, (TVB.x + 0.02, TVB.y - 0.15, Z + 0.14))])


def bangun():
    bangun_dunia(); bangun_shot()
