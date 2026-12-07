"""Kit pesawat Short 009: kabin lorong tunggal, kursi 3+3, bagasi atas, dapur & toilet depan, sekat + pintu kokpit + papan tombol,
dan kokpit (modern / 1990-an). Satuan meter, skala tokoh rig (pinggul 0,47 m, duduk = tinggi −0,2 → dudukan z 0,27).

Sumbu: hidung pesawat ke −Y. Sekat kokpit di y = 0: kokpit y −2,5…0, kabin y > 0. Lantai z = 0. Lebar kabin 3,0, plafon ±2,15.
Kiri pesawat = −X (pintu L1 & dapur), kanan = +X (toilet depan). Kursi baris 1 di y 2,7, jarak baris 0,78.
Semua maskapai fiktif tanpa logo (storyboard.md "Aturan khusus").
"""
import math, random
import bpy, bmesh
from mathutils import Vector
from umum import *
from suasana import _gelapkan
import umum as U

R_BADAN = 1.62          # jari-jari tegak dinding kabin (penampang elips, pusat z 0,95)
RX_BADAN = 2.12         # jari-jari mendatar (kabin dilebarkan: kepala tokoh besar, 2026-11-21)
Z_PUSAT = 0.95
LEBAR_LANTAI = 3.9
DUDUK_Z = 0.27
rr = random.Random(9)


def M_(nama, warna, **k):
    return mat(f"{nama}_{warna}", warna, **k)


def mat_kain(name, dasar, motif, skala=55.0, rough=0.9, karpet=False):
    """Kain kursi (anyaman bata kecil + serat) atau karpet (titik motif berulang) — koordinat objek, jadi pola tetap rapat di jarak dekat."""
    if name in bpy.data.materials: return bpy.data.materials[name]
    m = bpy.data.materials.new(name); m.use_nodes = True
    N = m.node_tree.nodes; L = m.node_tree.links; b = N["Principled BSDF"]
    tc = N.new("ShaderNodeTexCoord"); mp = N.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (skala, skala, skala)
    L.new(tc.outputs["Object"], mp.inputs["Vector"])
    if karpet:
        vr = N.new("ShaderNodeTexVoronoi"); vr.feature = "F1"; vr.inputs["Scale"].default_value = 0.5
        L.new(mp.outputs["Vector"], vr.inputs["Vector"])
        cr = N.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].position = 0.08; cr.color_ramp.elements[1].position = 0.1
        cr.color_ramp.elements[0].color = (*lin(motif), 1); cr.color_ramp.elements[1].color = (*lin(dasar), 1)
        L.new(vr.outputs["Distance"], cr.inputs["Fac"]); warna = cr.outputs["Color"]
    else:
        br = N.new("ShaderNodeTexBrick"); br.inputs["Scale"].default_value = 1.0; br.inputs["Mortar Size"].default_value = 0.015
        br.inputs["Color1"].default_value = (*lin(dasar), 1); br.inputs["Color2"].default_value = (*lin(motif), 1)
        br.inputs["Mortar"].default_value = (*lin(_gelapkan(dasar, 0.6)), 1)
        L.new(mp.outputs["Vector"], br.inputs["Vector"]); warna = br.outputs["Color"]
    nz = N.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 8.0
    L.new(mp.outputs["Vector"], nz.inputs["Vector"])
    mx = N.new("ShaderNodeMixRGB"); mx.blend_type = "MULTIPLY"; mx.inputs["Fac"].default_value = 0.25
    L.new(warna, mx.inputs["Color1"]); L.new(nz.outputs["Color"], mx.inputs["Color2"]); L.new(mx.outputs["Color"], b.inputs["Base Color"])
    bp = N.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.25
    L.new(nz.outputs["Fac"], bp.inputs["Height"]); L.new(bp.outputs["Normal"], b.inputs["Normal"])
    b.inputs["Roughness"].default_value = rough
    return m


def mats(era="kini"):
    """Bahan per era: kini (abu-putih bersih, kursi biru tua), 2015 (krem, kursi abu-biru), lama (1990-an: krem kekuningan, kursi bermotif)."""
    if era == "lama":
        return dict(dinding=mat_textured("dinding_lama", "#e2d6bc", "#d8cbae", "cloth", 7, rough=0.8),
                    karpet=mat_kain("karpet_lama", "#7a4a3a", "#c9a46a", skala=4.0, karpet=True),
                    kursi=mat_kain("kursi_lama", "#8a6a4a", "#a07a52", skala=50.0),
                    bin=M_("bin_lama", "#e8dcc2", rough=0.6), plafon=M_("plafon_lama", "#efe4cc", rough=0.7))
    if era == "2015":
        return dict(dinding=mat_textured("dinding_15", "#e9e6de", "#e1ddd3", "cloth", 7, rough=0.7),
                    karpet=mat_kain("karpet_15", "#4a4f60", "#9aa4b8", skala=4.0, karpet=True),
                    kursi=mat_kain("kursi_15", "#4b5a78", "#56688a", skala=60.0),
                    bin=M_("bin_15", "#ecebe6", rough=0.45), plafon=M_("plafon_15", "#f2f1ec", rough=0.6))
    return dict(dinding=mat_textured("dinding_kini", "#eceef0", "#e4e7ea", "cloth", 7, rough=0.6),
                karpet=mat_kain("karpet_kini", "#2c3850", "#c79a3c", skala=4.0, karpet=True),
                kursi=mat_kain("kursi_kini", "#26406e", "#2f4c80", skala=60.0),
                bin=M_("bin_kini", "#f3f4f5", rough=0.35), plafon=M_("plafon_kini", "#f6f7f8", rough=0.5))


def _cangkang(name, y0, y1, m, sudut0=-62, sudut1=242, seg=48):
    """Dinding + plafon kabin: busur lingkaran (normal ke dalam) diekstrusi sepanjang Y."""
    bm = bmesh.new()
    ring = []
    for y in (y0, y1):
        r = []
        for i in range(seg + 1):
            a = math.radians(sudut0 + (sudut1 - sudut0) * i / seg)
            r.append(bm.verts.new((RX_BADAN * math.cos(a), y, Z_PUSAT + R_BADAN * math.sin(a))))
        ring.append(r)
    for i in range(seg):
        bm.faces.new((ring[0][i], ring[0][i + 1], ring[1][i + 1], ring[1][i]))
    from kit import _mesh_from_bm
    ob = _mesh_from_bm(name, bm)
    ob.data.materials.append(m)
    for p in ob.data.polygons: p.use_smooth = True
    return ob


def titik_dinding(sisi, z):
    """x dinding kabin pada tinggi z (sisi −1 kiri / +1 kanan)."""
    dz = z - Z_PUSAT
    return sisi * RX_BADAN * math.sqrt(max(0.0, 1 - (dz / R_BADAN) ** 2))


def jendela(name, sisi, y, z=1.12, langit="#cfe3f5", kuat=2.2, tirai=0.0, parent=None):
    """Jendela kabin: bingkai putih membulat + panel langit bercahaya + kerai (tirai 0..1 turun)."""
    x = titik_dinding(sisi, z) - sisi * 0.035
    root = empty(name, (x, y, z), parent)
    root.rotation_euler = (0, sisi * -0.28, 0)
    G(box(name + "_bingkai", (0.04, 0.3, 0.4), (0, 0, 0), M_("bingkai_jendela", "#f4f4f2", rough=0.35), parent=root, bevel=0.06), 0.004)
    box(name + "_lis", (0.03, 0.26, 0.35), (-sisi * 0.008, 0, 0), M_("lis_jendela", "#d8dadc", rough=0.4), parent=root, bevel=0.06)
    p = box(name + "_langit", (0.02, 0.22, 0.31), (sisi * 0.012, 0, 0), M_("langit_jendela_" + langit, langit, emit=langit, strength=kuat),
            parent=root, bevel=0.05)
    p.visible_shadow = False
    if tirai > 0:
        box(name + "_kerai", (0.022, 0.23, 0.31 * tirai), (-sisi * 0.004, 0, 0.155 - 0.155 * tirai), M_("kerai", "#e6e6e0", rough=0.6),
            parent=root, bevel=0.02)
    return root


def kursi(name, loc, m, parent=None, sandaran=0.12, layar=False, sarung="#f4f4f2"):
    """Satu kursi ekonomi menghadap −Y (ke depan pesawat). loc = tengah dudukan di lantai."""
    root = empty(name, loc, parent)
    rangka = M_("rangka_kursi", "#3a3d42", metal=0.5, rough=0.4)
    G(box(name + "_dudukan", (0.52, 0.46, 0.1), (0, 0, DUDUK_Z - 0.02), m, parent=root, bevel=0.035), 0.006)
    sd = empty(name + "_sd", (0, 0.22, DUDUK_Z), root); sd.rotation_euler = (sandaran, 0, 0)
    G(box(name + "_sandaran", (0.52, 0.1, 0.72), (0, 0.02, 0.38), m, parent=sd, bevel=0.04), 0.006)
    G(box(name + "_kepala", (0.48, 0.105, 0.16), (0, 0.022, 0.66), M_("sarung_kepala", sarung, rough=0.8), parent=sd, bevel=0.03), 0.004)
    if layar:
        box(name + "_layar", (0.16, 0.01, 0.1), (0, -0.035, 0.5), M_("layar_kursi", "#1a2a44", emit="#3a6aa8", strength=0.8), parent=sd, bevel=0.005)
    for sx in (-1, 1):
        G(box(name + "_lengan", (0.05, 0.4, 0.04), (sx * 0.28, 0.02, DUDUK_Z + 0.17), rangka, parent=root, bevel=0.015), 0.004)
    G(box(name + "_kaki", (0.36, 0.05, DUDUK_Z - 0.07), (0, 0.0, (DUDUK_Z - 0.07) / 2), rangka, parent=root, bevel=0.01), 0.004)
    # sabuk pengaman terkulai di dudukan + gesper logam
    sabuk = M_("sabuk", "#3a3f48", rough=0.7); gesper = M_("gesper", "#c4c9ce", metal=0.9, rough=0.2)
    for sx in (-1, 1):
        box(name + f"_sabuk{sx}", (0.17, 0.045, 0.006), (sx * 0.12, -0.05, DUDUK_Z + 0.035), sabuk, rot=(0, sx * 0.12, 0.25 * sx), parent=root, bevel=0)
    box(name + "_gesper", (0.06, 0.05, 0.012), (0.0, -0.06, DUDUK_Z + 0.04), gesper, parent=root, bevel=0.004)
    # belakang sandaran (menghadap +Y): meja lipat + kait, kantong + kartu keselamatan & majalah
    tepi = M_("meja_lipat", "#c9ccd0", rough=0.45)
    box(name + "_meja", (0.4, 0.008, 0.3), (0, 0.072, 0.42), tepi, parent=sd, bevel=0.01)
    box(name + "_kait", (0.04, 0.012, 0.02), (0, 0.078, 0.58), M_("kait_meja", "#6a6f75", metal=0.5, rough=0.4), parent=sd, bevel=0.004)
    box(name + "_kantong", (0.42, 0.02, 0.17), (0, 0.08, 0.16), M_("kantong_kursi", "#2a2e36", rough=0.85), parent=sd, bevel=0.008)
    box(name + "_kartu", (0.16, 0.006, 0.22), (-0.08, 0.072, 0.2), M_("kartu_kesel", "#f0e6c8", rough=0.6), parent=sd, rot=(0, 0, 0.03), bevel=0.002)
    box(name + "_majalah", (0.18, 0.006, 0.2), (0.09, 0.074, 0.19), M_("majalah", ("#3a7ab8", "#c85a3a", "#4a9a6a")[hash(name) % 3], rough=0.4), parent=sd, rot=(0, 0.05, 0), bevel=0.002)
    return root


def baris_kursi(name, y, m, parent=None, layar=False, kosong=()):
    """Satu baris 3+3, lorong 0,56 di tengah. kosong = indeks kursi (0..5 dari kiri) yang tidak dibuat."""
    out = []
    xs = [-1.7, -1.16, -0.62, 0.62, 1.16, 1.7]
    for i, x in enumerate(xs):
        if i in kosong: out.append(None); continue
        out.append(kursi(f"{name}_{i}", (x, y, 0), m, parent=parent, sandaran=0.12 + rr.uniform(-0.02, 0.06), layar=layar))
    return out


def lantai(name, y0, y1, m):
    return box(name, (LEBAR_LANTAI, y1 - y0, 0.06), (0, (y0 + y1) / 2, -0.03), m, bevel=0)


def bagasi(name, y0, y1, m):
    """Bagasi atas kiri & kanan (y0..y1), lampu baca & ventilasi di bawahnya."""
    for sx in (-1, 1):
        G(box(f"{name}_{sx}", (0.62, y1 - y0, 0.42), (sx * 1.42, (y0 + y1) / 2, 1.83), m, rot=(0, sx * 0.22, 0), bevel=0.05), 0.006)
        box(f"{name}_panel{sx}", (0.5, y1 - y0, 0.04), (sx * 1.3, (y0 + y1) / 2, 1.56), M_("panel_bawah_bin", "#d9dcdf", rough=0.5),
            rot=(0, sx * 0.15, 0), bevel=0.01)
        for k in range(int((y1 - y0) / 0.78)):   # PSU: dua lampu baca + ventilasi + tanda per baris
            yk = y0 + 0.39 + 0.78 * k
            for j in (-0.12, 0.12):
                cyl(f"{name}_psu{sx}{k}{j}", 0.028, 0.015, (sx * 1.18, yk + j, 1.53), M_("lampu_baca_bodi", "#e6e8ea", rough=0.3), rot=(0, sx * 0.15, 0), seg=12, bevel=0)
                cyl(f"{name}_vent{sx}{k}{j}", 0.018, 0.02, (sx * 1.33, yk + j, 1.52), M_("ventilasi", "#9aa0a6", metal=0.5, rough=0.3), rot=(0, sx * 0.15, 0), seg=10, bevel=0)
            box(f"{name}_gagang{sx}{k}", (0.12, 0.03, 0.02), (sx * 1.15, yk, 1.66), M_("gagang_bin", "#8a9096", metal=0.4, rough=0.35), rot=(0, sx * 0.22, 0), bevel=0.005)
        for k in range(int((y1 - y0) / 0.78)):   # garis pintu bagasi
            box(f"{name}_garis{sx}{k}", (0.6, 0.008, 0.38), (sx * 1.43, y0 + 0.78 * (k + 1), 1.83), M_("garis_bin", "#b9bdc2"),
                rot=(0, sx * 0.22, 0), bevel=0)


def plafon_lampu(name, y0, y1, warna="#f4f7ff", kuat=3.0, energi=60, tiap=1.6):
    """Strip lampu plafon (emisi) + lampu area agar kabin terang merata tapi tidak datar."""
    G(box(name + "_strip", (0.08, y1 - y0, 0.02), (0, (y0 + y1) / 2, 2.16), M_("strip_" + warna, warna, emit=warna, strength=kuat), bevel=0), 0.0)
    y = y0 + tiap / 2
    out = []
    while y < y1:
        L = lampu(f"{name}_a{y:.1f}", "AREA", energi, warna, (0, y, 2.1), ukuran=0.9); arahkan(L, (0, y, 0)); out.append(L)
        y += tiap
    return out


def sekat_kokpit(name, era="kini"):
    """Sekat di y = 0 (sisi kabin), lubang pintu 1,0 × 1,85 di x 0 (lebar kartun: kepala tokoh ±0,8 m). Mengembalikan dict pintu/daun/engsel/led."""
    m = mats(era)["dinding"]
    root = empty(name, (0, 0, 0))
    for nm, sz, lc in ((name + "_ki", (1.65, 0.12, 2.6), (-1.325, 0, 1.3)), (name + "_ka", (1.65, 0.12, 2.6), (1.325, 0, 1.3)),
                       (name + "_atas", (1.0, 0.12, 0.75), (0, 0, 2.225))):
        G(box(nm, sz, lc, m, parent=root, bevel=0), 0.008)
    # kusen
    kusen = M_("kusen_pintu", "#9ea3a8", metal=0.3, rough=0.4)
    for sx in (-1, 1):
        G(box(name + f"_kusen{sx}", (0.05, 0.14, 1.85), (sx * 0.525, 0, 0.925), kusen, parent=root, bevel=0.01), 0.004)
    G(box(name + "_kusen_atas", (1.1, 0.14, 0.05), (0, 0, 1.875), kusen, parent=root, bevel=0.01), 0.004)
    # daun pintu (engsel di x −0,4, membuka ke −Y = ke dalam kokpit)
    tebal = 0.07 if era != "lama" else 0.025
    warna_daun = {"kini": "#8e959c", "2015": "#9aa0a6", "lama": "#c9b48e"}[era]
    engsel = empty(name + "_engsel", (-0.5, 0, 0), root)
    daun = M_("daun_pintu_" + era, warna_daun, rough=0.45, metal=0.15 if era != "lama" else 0.0)
    G(box(name + "_daun", (1.0, tebal, 1.84), (0.5, 0, 0.92), daun, parent=engsel, bevel=0.012), 0.006)
    if era != "lama":
        for zz in (0.5, 1.35):   # panel bertekstur kesan tebal/berlapis
            box(name + f"_panel{zz}", (0.82, 0.005, 0.5), (0.5, tebal / 2 + 0.002, zz), M_("panel_daun", "#848b92", rough=0.5),
                parent=engsel, bevel=0.01)
        bidang(name + "_plakat", 0.22, 0.14, (0.5, tebal / 2 + 0.004, 1.22), mat_gambar("plakat_pintu", tekstur("plakat_pintu.png"), rough=0.5),
               rot=(0, 0, math.pi), parent=engsel)
        G(cyl(name + "_intip", 0.018, 0.012, (0.5, tebal / 2 + 0.006, 1.5), M_("intip", "#1a1a1e", rough=0.1), rot=(math.pi / 2, 0, 0),
              parent=engsel, seg=14), 0.002)
        G(box(name + "_gagang", (0.16, 0.04, 0.035), (0.88, tebal / 2 + 0.03, 1.0), M_("gagang", "#c9ccd0", metal=0.8, rough=0.25),
              parent=engsel, bevel=0.01), 0.002)
    else:
        G(cyl(name + "_kenop", 0.03, 0.04, (0.9, tebal / 2 + 0.02, 1.0), M_("kenop_kuning", "#c9a54a", metal=0.8, rough=0.3),
              rot=(math.pi / 2, 0, 0), parent=engsel, seg=14), 0.002)
    out = {"root": root, "engsel": engsel}
    if era != "lama":
        # papan tombol di dinding kanan pintu (sisi kabin), LED merah & hijau yang bisa dinyalakan per frame
        pt = empty(name + "_papan", (0.74, 0.065, 1.14), root)
        G(box(name + "_papan_bodi", (0.13, 0.015, 0.19), (0, 0, 0), M_("papan_bodi", "#2b2e33", rough=0.4), parent=pt, bevel=0.008), 0.002)
        tmb = M_("tombol", "#c8ccd0", rough=0.35)
        for r_ in range(4):
            for c_ in range(3):
                box(name + f"_tmb{r_}{c_}", (0.026, 0.01, 0.022), (-0.034 + c_ * 0.034, 0.011, 0.035 - r_ * 0.03), tmb, parent=pt, bevel=0.004)
        led = {}
        for nm, warna, x in (("merah", "#ff2a2a", -0.03), ("hijau", "#2aff6a", 0.03)):
            m_led = bpy.data.materials.new(f"{name}_led_{nm}"); m_led.use_nodes = True
            b = m_led.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*lin(_gelapkan(warna, 0.25)), 1)
            setin(b, ["Emission Color", "Emission"], (*lin(warna), 1)); b.inputs["Emission Strength"].default_value = 0.0
            sphere(name + "_led_" + nm, 0.009, (x, 0.011, 0.078), m_led, parent=pt, seg=10)
            Lp = lampu(name + "_ledc_" + nm, "POINT", 0.0, warna, (x, 0.06, 0.078), ukuran=0.01, parent=pt)
            led[nm] = (b.inputs["Emission Strength"], Lp.data)
        out.update(papan=pt, led=led)
        _detail_sekat(name, root, engsel, tebal, pt, era)
    else:
        lama_kayu = mat_textured("daun_kayu_lama", "#c4ad86", "#b39a72", "wood", 16, rough=0.5)
        od = bpy.data.objects[name + "_daun"]; od.data.materials.clear(); od.data.materials.append(lama_kayu)
        for zz in (0.25, 1.6):                                   # engsel kuningan
            G(box(name + f"_engselL{zz}", (0.03, 0.02, 0.09), (0.0, tebal / 2 + 0.008, zz), M_("kuningan_engsel", "#b8954a", metal=0.85, rough=0.3), parent=engsel, bevel=0.004), 0.001)
    return out


def _sekrup(name, loc, parent, r=0.006, rot=(math.pi / 2, 0, 0)):
    m = M_("sekrup", "#aab0b6", metal=0.85, rough=0.3)
    cyl(name, r, 0.004, loc, m, rot=rot, parent=parent, seg=10, bevel=0.001)


def _detail_sekat(name, root, engsel, tebal, pt, era):
    """Detail kecil sisi kabin (pemilik 2026-11-21: 'sedetail mungkin'): sambungan panel + sekrup, pelat tendang, kamera pengawas
    di atas pintu, telepon awak, pemadam api, pelat & sekrup pintu, bingkai papan tombol. Tanpa tulisan terbaca."""
    samb = M_("sambungan_sekat", "#9ca2a8", rough=0.6)
    yf = 0.061
    for x in (-2.0, -1.2, 1.2, 2.0):                                  # sambungan panel tegak
        box(name + f"_samb{x}", (0.008, 0.004, 2.55), (x, yf, 1.3), samb, parent=root, bevel=0)
        for z in (0.3, 0.9, 1.5, 2.1):
            _sekrup(name + f"_skr{x}{z}", (x + 0.018, yf + 0.002, z), root)
    for sx in (-1, 1):
        box(name + f"_sambH{sx}", (1.6, 0.004, 0.008), (sx * 1.33, yf, 2.02), samb, parent=root, bevel=0)
        G(box(name + f"_tendang{sx}", (1.6, 0.012, 0.14), (sx * 1.33, yf + 0.004, 0.07), M_("pelat_tendang", "#5d636a", metal=0.4, rough=0.5),
              parent=root, bevel=0.003), 0.002)
    # pelat tendang + list tepi + sekrup di daun pintu
    sikat = M_("pelat_sikat", "#b4bac0", metal=0.85, rough=0.32)
    G(box(name + "_pintu_tendang", (0.92, 0.004, 0.22), (0.5, tebal / 2 + 0.003, 0.14), sikat, parent=engsel, bevel=0.003), 0.001)
    for zz, w_ in ((0.5, 0.82), (1.35, 0.82)):
        for dx in (-0.39, 0.39):
            for dz in (-0.23, 0.23):
                _sekrup(name + f"_ps{zz}{dx}{dz}", (0.5 + dx, tebal / 2 + 0.006, zz + dz), engsel, r=0.005)
    box(name + "_list_kiri", (0.012, 0.004, 1.8), (0.03, tebal / 2 + 0.003, 0.92), M_("list_pintu", "#6e757c", rough=0.4), parent=engsel, bevel=0)
    # kamera pengawas (kubah gelap) di atas pintu — dipasang sesudah 2001
    G(cyl(name + "_cctv_dasar", 0.05, 0.02, (0.0, yf + 0.01, 2.12), M_("cctv_dasar", "#e4e6e8", rough=0.4), rot=(math.pi / 2, 0, 0), parent=root, seg=20), 0.002)
    sphere(name + "_cctv", 0.04, (0.0, yf + 0.03, 2.12), M_("cctv_kubah", "#14181e", rough=0.05), scale=(1, 0.8, 1), seg=20, parent=root)
    # piktogram di atas pintu (tanpa teks): dilarang merokok + kenakan sabuk
    for k, x in enumerate((-0.32, 0.32)):
        G(box(name + f"_rambu{k}", (0.13, 0.008, 0.13), (x, yf + 0.004, 2.0), M_("rambu_dasar", "#f2f2ee", rough=0.5), parent=root, bevel=0.01), 0.0015)
        torus(name + f"_rambu_c{k}", 0.045, 0.007, (x, yf + 0.01, 2.0), M_("rambu_merah" if k == 0 else "rambu_gelap", "#d0302a" if k == 0 else "#2a2e33", rough=0.4),
              rot=(math.pi / 2, 0, 0), parent=root, seg=24)
        if k == 0:
            box(name + "_rambu_garis", (0.09, 0.004, 0.012), (x, yf + 0.011, 2.0), M_("rambu_merah", "#d0302a", rough=0.4), rot=(0, 0.785, 0), parent=root, bevel=0)
            box(name + "_rambu_rokok", (0.05, 0.004, 0.012), (x, yf + 0.009, 2.0), M_("rambu_gelap", "#2a2e33", rough=0.4), parent=root, bevel=0)
        else:
            box(name + "_rambu_sabuk", (0.06, 0.004, 0.014), (x, yf + 0.011, 2.0), M_("rambu_gelap", "#2a2e33", rough=0.4), parent=root, bevel=0.003)
    # telepon awak (interphone) di kiri pintu
    tp = empty(name + "_telp", (-0.78, yf + 0.02, 1.32), root)
    G(box(name + "_telp_dudukan", (0.1, 0.03, 0.24), (0, 0, 0), M_("telp_dudukan", "#d8dbde", rough=0.45), parent=tp, bevel=0.01), 0.002)
    G(box(name + "_telp_gagang", (0.055, 0.04, 0.2), (0, 0.03, 0.0), M_("telp_gagang", "#2a2d31", rough=0.35), parent=tp, bevel=0.018), 0.002)
    rod(name + "_telp_kabel", (0.0, 0.03, -0.1), (0.04, 0.035, -0.22), 0.004, M_("telp_gagang", "#2a2d31", rough=0.35), parent=tp)
    for k in range(3):
        sphere(name + f"_telp_tmb{k}", 0.006, (0.032, 0.018, 0.08 - k * 0.025), M_("telp_tombol", "#4a4f55"), parent=tp, seg=8)
    # pemadam api kecil di braket (kiri bawah)
    pa = empty(name + "_pemadam", (-0.82, yf + 0.06, 0.45), root)
    G(cyl(name + "_pemadam_tabung", 0.045, 0.32, (0, 0, 0), M_("pemadam_merah", "#c42a22", rough=0.3), parent=pa, seg=20), 0.003)
    G(cyl(name + "_pemadam_kepala", 0.02, 0.05, (0, 0, 0.18), M_("logam_hitam", "#2a2c30", metal=0.6, rough=0.35), parent=pa, seg=12), 0.002)
    rod(name + "_pemadam_tuas", (0, 0, 0.2), (0.05, 0, 0.21), 0.006, M_("logam_hitam", "#2a2c30", metal=0.6, rough=0.35), parent=pa)
    box(name + "_pemadam_label", (0.004, 0.06, 0.1), (0, -0.045, 0.0), M_("label_putih", "#eeeeea", rough=0.6), parent=pa, rot=(0, 0, math.pi / 2), bevel=0)
    for z in (-0.08, 0.08):
        box(name + f"_braket{z}", (0.1, 0.06, 0.015), (0, -0.03, z), M_("braket", "#8a9096", metal=0.6, rough=0.4), parent=pa, bevel=0.002)
    # papan tombol: bingkai logam + 4 sekrup + tanda lonceng (ikon) + bekas pakai di tombol tengah
    G(box(name + "_papan_bingkai", (0.16, 0.008, 0.22), (0, -0.006, 0), M_("bingkai_papan", "#9aa0a6", metal=0.7, rough=0.3), parent=pt, bevel=0.006), 0.002)
    for dx in (-0.068, 0.068):
        for dz in (-0.098, 0.098):
            _sekrup(name + f"_pk{dx}{dz}", (dx, 0.0, dz), pt, r=0.004)
    sphere(name + "_lonceng", 0.008, (0.0, 0.011, -0.088), M_("ikon_lonceng", "#e8c14a", rough=0.4), scale=(1, 0.4, 1), parent=pt, seg=10)
    aus = M_("tombol_aus", "#aeb3b8", rough=0.6)
    for r_, c_ in ((1, 1), (2, 0), (0, 2)):
        box(name + f"_aus{r_}{c_}", (0.016, 0.004, 0.012), (-0.034 + c_ * 0.034, 0.017, 0.035 - r_ * 0.03), aus, parent=pt, bevel=0.003)




def led_atur(led, keys):
    """keys = [(frame, 'merah'|'hijau'|'mati'|'kedip_hijau')] — CONSTANT; kedip hijau berkedip 3×/dtk sampai key berikutnya."""
    keys = sorted(keys)
    for i, (f, st) in enumerate(keys):
        f2 = keys[i + 1][0] if i + 1 < len(keys) else U.END
        for nm, (emit, L) in led.items():
            on = (st == nm) or (st == "kedip_hijau" and nm == "hijau")
            emit.default_value = 6.0 if on else 0.0; emit.keyframe_insert("default_value", frame=f)
            L.energy = 0.6 if on else 0.0; L.keyframe_insert("energy", frame=f)
            if st == "kedip_hijau" and nm == "hijau":
                g = f
                while g + 10 < f2:
                    for dg, v in ((5, 0.0), (10, 6.0)):
                        emit.default_value = v; emit.keyframe_insert("default_value", frame=g + dg)
                        L.energy = v / 10; L.keyframe_insert("energy", frame=g + dg)
                    g += 10
    for nm, (emit, L) in led.items():
        for o in (emit, L):
            ad = o.id_data.animation_data
            if ad and ad.action:
                for fc in ad.action.fcurves:
                    for k in fc.keyframe_points: k.interpolation = "CONSTANT"


def dapur(name, y0=0.15, y1=1.55, era="kini"):
    """Dapur pesawat kiri depan (−X): lemari logam bertingkat, troli, oven, tirai di ujung kabin."""
    logam = M_("logam_dapur", "#b9bec4", metal=0.6, rough=0.35)
    gelap = M_("logam_gelap", "#7d838a", metal=0.5, rough=0.4)
    root = empty(name, (-1.45, (y0 + y1) / 2, 0))
    G(box(name + "_lemari", (0.62, y1 - y0, 2.0), (-0.12, 0, 1.0), logam, parent=root, bevel=0.01), 0.006)
    for r_ in range(4):
        for c_ in range(int((y1 - y0) / 0.32)):
            box(name + f"_laci{r_}{c_}", (0.01, 0.29, 0.22), (0.195, -(y1 - y0) / 2 + 0.17 + c_ * 0.32, 0.35 + r_ * 0.27), gelap,
                parent=root, bevel=0.006)
            box(name + f"_pegangan{r_}{c_}", (0.015, 0.1, 0.02), (0.205, -(y1 - y0) / 2 + 0.17 + c_ * 0.32, 0.43 + r_ * 0.27),
                M_("pegangan_merah", "#c0392b"), parent=root, bevel=0.004)
    box(name + "_meja", (0.66, y1 - y0, 0.04), (-0.08, 0, 1.45), M_("meja_dapur", "#d9dde0", metal=0.3, rough=0.3), parent=root, bevel=0.005)
    for k, (dy, w) in enumerate(((-0.4, "#f0e6d8"), (-0.25, "#ffffff"), (0.1, "#d0e4f0"))):
        cyl(name + f"_cangkir{k}", 0.035, 0.08, (0.05, dy, 1.51), M_("cangkir", w, rough=0.3), parent=root, seg=12)
    L = lampu(name + "_lampu", "AREA", 25, "#fff1dd", (0.25, 0, 1.95), ukuran=0.6, parent=root); L.rotation_euler = (0, 0, 0)
    # tirai pemisah dapur ↔ kabin (di y1, sisi kiri lorong)
    tirai = M_("tirai_" + era, {"kini": "#2c3f66", "2015": "#56627a", "lama": "#8a5a3a"}[era], rough=0.9)
    lipat = []
    for k in range(9):
        o = box(name + f"_tirai{k}", (0.11, 0.025, 1.6), (-0.35 + k * 0.1, (y1 - y0) / 2 + 0.25 + (k % 2) * 0.03, 1.15), tirai,
                parent=root, rot=(0, 0, 0.35 * (1 if k % 2 else -1)), bevel=0.01)
        lipat.append(G(o, 0.004))
    G(rod(name + "_rel", (-0.45, (y1 - y0) / 2 + 0.26, 1.97), (0.6, (y1 - y0) / 2 + 0.26, 1.97), 0.012, gelap, parent=root), 0.002)
    return {"root": root, "tirai": lipat}


def toilet_depan(name, y0=0.15, y1=1.25):
    """Blok toilet kanan depan (+X) dengan pintu lipat & tanda kecil."""
    m = M_("dinding_toilet", "#e6e8ea", rough=0.5)
    root = empty(name, (1.4, (y0 + y1) / 2, 0))
    G(box(name + "_blok", (0.75, y1 - y0, 2.05), (0.05, 0, 1.02), m, parent=root, bevel=0.01), 0.006)
    G(box(name + "_pintu", (0.02, 0.62, 1.75), (-0.33, 0.05, 0.9), M_("pintu_toilet", "#d4d8dc", rough=0.45), parent=root, bevel=0.01), 0.004)
    box(name + "_tanda", (0.01, 0.12, 0.06), (-0.345, 0.05, 1.82), M_("tanda_toilet", "#3a3d42", emit="#9adf9a", strength=1.2), parent=root, bevel=0.003)
    return root


def pintu_l1(name, y=0.85, matahari_masuk=True):
    """Pintu keluar L1 di dinding kiri dapur: jendela kecil terang (sorot matahari masuk lewat situ)."""
    x = titik_dinding(-1, 1.3) + 0.06
    root = empty(name, (x - 0.02, y, 0))
    G(box(name + "_daun", (0.06, 0.9, 1.9), (0, 0, 0.98), M_("pintu_l1", "#e2e4e6", rough=0.5), parent=root, bevel=0.03), 0.006)
    G(box(name + "_tuas", (0.05, 0.3, 0.05), (0.05, 0.1, 1.05), M_("tuas_l1", "#9ea3a8", metal=0.7, rough=0.3), parent=root, bevel=0.01), 0.003)
    box(name + "_kaca", (0.02, 0.2, 0.26), (0.03, 0, 1.45), M_("kaca_l1", "#fff4dc", emit="#fff1d0", strength=4.0), parent=root, bevel=0.04)
    return root


def kokpit(name, era="kini", y_depan=-2.45, lampu_panel=1.0):
    """Kokpit di y −2,45…0. Mengembalikan dict: kursi kiri/kanan (empty dudukan), sakelar pintu (empty berputar), pedestal, layar."""
    root = empty(name, (0, 0, 0))
    lama = era == "lama"
    dinding = M_("dinding_kokpit_" + era, "#8a9098" if not lama else "#8a8270", rough=0.6)
    panel_m = M_("panel_" + era, "#2a2d32" if not lama else "#3e3d38", rough=0.45)
    # lantai, dinding samping miring, plafon, panel atas
    box(name + "_lantai", (2.8, 2.5, 0.06), (0, -1.25, -0.03), M_("lantai_kokpit", "#3a3d42", rough=0.9), parent=root, bevel=0)
    for sx in (-1, 1):
        G(box(name + f"_dinding{sx}", (0.1, 2.5, 2.1), (sx * 1.37, -1.25, 1.05), dinding, rot=(0, 0, sx * 0.1), parent=root, bevel=0), 0.006)
    G(box(name + "_plafon", (2.8, 2.5, 0.08), (0, -1.25, 2.12), dinding, parent=root, bevel=0), 0.006)
    # panel instrumen + pelindung silau
    G(box(name + "_panel", (2.0, 0.5, 0.55), (0, y_depan + 0.35, 0.82), panel_m, rot=(-0.25, 0, 0), parent=root, bevel=0.02), 0.006)
    G(box(name + "_silau", (2.1, 0.32, 0.08), (0, y_depan + 0.42, 1.14), M_("silau", "#1c1e22", rough=0.7), parent=root, bevel=0.02), 0.006)
    layar = []
    if not lama:
        gb = ("layar_pfd.png", "layar_nd.png", "layar_mesin.png", "layar_nd.png", "layar_pfd.png")
        for k, x in enumerate((-0.75, -0.42, 0.0, 0.42, 0.75)):
            G(box(name + f"_bezel{k}", (0.31, 0.015, 0.29), (x, y_depan + 0.585, 0.86), M_("bezel", "#16181c", rough=0.4), rot=(-0.25, 0, 0), parent=root, bevel=0.006), 0.002)
            ly = bidang(name + f"_layar{k}", 0.27, 0.25, (x, y_depan + 0.598, 0.862), mat_gambar("lyr_" + gb[k], tekstur(gb[k]), emit=1.6 * lampu_panel, rough=0.25),
                        rot=(0.25, 0, math.pi), parent=root)
            layar.append(ly)
            for j in range(4):   # tombol kecil di bawah layar
                box(name + f"_tl{k}{j}", (0.035, 0.012, 0.02), (x - 0.09 + j * 0.06, y_depan + 0.62, 0.7), M_("tombol_layar", "#c8ccd0", rough=0.4), rot=(-0.25, 0, 0), parent=root, bevel=0.003)
    else:
        emas = M_("bingkai_jarum", "#c9b48e", metal=0.6, rough=0.4)
        for i in range(14):
            x = -0.85 + (i % 7) * 0.28; z = 0.95 - (i // 7) * 0.2
            cyl(name + f"_jarum{i}", 0.07, 0.02, (x, y_depan + 0.58 - (0.95 - z) * 0.25, z), M_("muka_jarum", "#101010", emit="#e8e0c0", strength=0.4 * lampu_panel),
                rot=(math.pi / 2 - 0.25, 0, 0), parent=root, seg=18)
            torus(name + f"_cincin{i}", 0.072, 0.008, (x, y_depan + 0.575 - (0.95 - z) * 0.25, z), emas, rot=(math.pi / 2 - 0.25, 0, 0), parent=root, seg=18)
    # kaca depan (bingkai) — dunia/langit terlihat di baliknya
    bingkai = M_("bingkai_kaca", "#2e3136", rough=0.5)
    for x in (-0.95, -0.35, 0.0, 0.35, 0.95):
        G(box(name + f"_tiang{x}", (0.09 if x else 0.06, 0.08, 0.62), (x, y_depan + 0.25, 1.5), bingkai, rot=(0.35, 0, -x * 0.25), parent=root, bevel=0.015), 0.004)
    G(box(name + "_ambang", (2.2, 0.12, 0.1), (0, y_depan + 0.12, 1.82), bingkai, parent=root, bevel=0.015), 0.004)
    G(box(name + "_dasar_kaca", (2.2, 0.12, 0.06), (0, y_depan + 0.36, 1.2), bingkai, parent=root, bevel=0.015), 0.004)
    if not lama:
        bidang(name + "_mcp", 1.6, 0.07, (0, y_depan + 0.585, 1.12), mat_gambar("panel_mcp", tekstur("panel_mcp.png"), emit=0.6 * lampu_panel, rough=0.4),
               rot=(0, 0, math.pi), parent=root)
    wiper = M_("wiper", "#141416", rough=0.5)
    for x in (-0.62, 0.62):   # wiper menempel di kaca bawah, pelindung matahari menggantung di atas
        rod(name + f"_wiper{x}", (x - 0.18 * (1 if x < 0 else -1), y_depan + 0.33, 1.24), (x + 0.12 * (1 if x < 0 else -1), y_depan + 0.2, 1.52), 0.008, wiper, parent=root)
        G(box(name + f"_visor{x}", (0.5, 0.01, 0.2), (x, y_depan + 0.2, 1.68), M_("visor", "#2a2418", rough=0.3), rot=(0.4, 0, 0), parent=root, bevel=0.01), 0.002)
    for sx in (-1, 1):   # jendela samping kokpit (langit terang)
        box(name + f"_jsamping{sx}", (0.02, 0.55, 0.32), (sx * 1.3, y_depan + 0.55, 1.42), M_("langit_samping", "#dfeaf6", emit="#e8f2ff", strength=2.5),
            rot=(0, 0, sx * 0.1), parent=root, bevel=0.03)
        G(box(name + f"_jsbingkai{sx}", (0.03, 0.62, 0.05), (sx * 1.29, y_depan + 0.55, 1.6), bingkai, rot=(0, 0, sx * 0.1), parent=root, bevel=0.01), 0.002)
    # panel atas miring dengan tombol
    pa = empty(name + "_pa", (0, y_depan + 0.75, 2.0), root); pa.rotation_euler = (0.5, 0, 0)
    G(box(name + "_pa_bodi", (1.0, 0.9, 0.05), (0, 0, 0), panel_m, parent=pa, bevel=0.01), 0.004)
    if not lama:
        bidang(name + "_pa_gambar", 0.98, 0.88, (0, 0, -0.027), mat_gambar("panel_atas", tekstur("panel_atas.png"), emit=0.35 * lampu_panel, rough=0.5),
               rot=(math.pi / 2, 0, 0), parent=pa)
    tmb = M_("tombol_pa", "#d8dce0", rough=0.4)
    for i in range(36):
        box(name + f"_pat{i}", (0.05, 0.035, 0.02), (-0.42 + (i % 9) * 0.105, -0.36 + (i // 9) * 0.2, -0.03), tmb, parent=pa, bevel=0.004)
        if i % 5 == 0:
            sphere(name + f"_pal{i}", 0.01, (-0.42 + (i % 9) * 0.105, -0.33 + (i // 9) * 0.2, -0.04),
                   M_("lampu_kecil", "#ffd27a", emit="#ffb64a", strength=3.0 * lampu_panel), parent=pa, seg=8)
    # kursi pilot (empty "dudukan" untuk tokoh) & pedestal
    kursi_m = M_("kursi_pilot_" + era, "#3a3d44" if not lama else "#6a5a44", rough=0.8)
    dudukan = {}
    for sx, k in ((-1, "kiri"), (1, "kanan")):
        kr = empty(name + "_kursi_" + k, (sx * 0.55, -1.5, 0), root)
        G(box(name + f"_kd{k}", (0.5, 0.5, 0.14), (0, 0, DUDUK_Z - 0.02), kursi_m, parent=kr, bevel=0.04), 0.006)
        G(box(name + f"_ks{k}", (0.5, 0.14, 0.85), (0, 0.27, DUDUK_Z + 0.4), kursi_m, rot=(0.12, 0, 0), parent=kr, bevel=0.05), 0.006)
        G(box(name + f"_kk{k}", (0.32, 0.14, 0.2), (0, 0.33, DUDUK_Z + 0.92), kursi_m, rot=(0.12, 0, 0), parent=kr, bevel=0.05), 0.004)
        for s2 in (-1, 1):
            G(box(name + f"_kl{k}{s2}", (0.06, 0.4, 0.05), (s2 * 0.28, 0.02, DUDUK_Z + 0.2), kursi_m, parent=kr, bevel=0.02), 0.003)
        G(cyl(name + f"_kt{k}", 0.06, DUDUK_Z - 0.08, (0, 0, (DUDUK_Z - 0.08) / 2), M_("tiang_kursi", "#2a2c30", metal=0.6, rough=0.3),
              parent=kr, seg=12), 0.003)
        dudukan[k] = kr
    ped = empty(name + "_pedestal", (0, -1.55, 0), root)
    G(box(name + "_ped_bodi", (0.38, 0.9, 0.55), (0, 0, 0.32), panel_m, parent=ped, bevel=0.02), 0.005)
    if not lama:
        for k, yy in enumerate((-0.32, 0.12)):   # panel radio & layar kecil di atas pedestal
            bidang(name + f"_ped_p{k}", 0.34, 0.2, (0, yy, 0.598), mat_gambar("panel_atas", tekstur("panel_atas.png"), emit=0.35 * lampu_panel, rough=0.5),
                   rot=(-math.pi / 2, 0, 0), parent=ped)
        for sx in (-1, 1):   # tongkat kendali samping di konsol luar tiap kursi
            G(box(name + f"_konsol{sx}", (0.22, 0.7, 0.6), (sx * 1.08, -1.65, 0.3), panel_m, parent=root, bevel=0.02), 0.004)
            rod(name + f"_stik{sx}", (sx * 1.04, -1.85, 0.6), (sx * 1.04, -1.87, 0.76), 0.02, M_("stik", "#1a1a1c", rough=0.5), parent=root)
            sphere(name + f"_stik_k{sx}", 0.035, (sx * 1.04, -1.87, 0.78), M_("stik", "#1a1a1c", rough=0.5), parent=root, seg=12)
    tuas = []
    for k, x in enumerate((-0.07, 0.07)):
        t = empty(name + f"_tuas{k}", (x, -0.15, 0.6), ped)
        G(box(name + f"_tuas_b{k}", (0.03, 0.03, 0.18), (0, 0, 0.09), M_("tuas", "#1a1a1c", rough=0.4), parent=t, bevel=0.008), 0.002)
        G(box(name + f"_tuas_k{k}", (0.07, 0.05, 0.04), (0, 0, 0.19), M_("kepala_tuas", "#e8e8e8", rough=0.4), parent=t, bevel=0.01), 0.002)
        tuas.append(t)
    # sakelar pintu di pedestal belakang (dekat penonton kamera 4f/5d), label teks kecil
    sk = empty(name + "_sakelar", (0.0, 0.3, 0.6), ped)
    G(box(name + "_sk_dasar", (0.16, 0.12, 0.02), (0, 0, 0), M_("dasar_sakelar", "#3a3d42", rough=0.4), parent=ped if False else sk, bevel=0.005), 0.002)
    tuas_sk = empty(name + "_sk_tuas", (0, 0, 0.01), sk)
    G(box(name + "_sk_batang", (0.018, 0.018, 0.07), (0, 0, 0.035), M_("batang_sakelar", "#e6e6e6", metal=0.6, rough=0.3), parent=tuas_sk, bevel=0.005), 0.0015)
    sphere(name + "_sk_kepala", 0.016, (0, 0, 0.075), M_("kepala_sakelar", "#f2f2f2", rough=0.3), parent=tuas_sk, seg=10)
    # kursi lipat dekat pintu (sisi kanan belakang)
    kl = empty(name + "_kursi_lipat", (0.8, -0.52, 0), root)
    kl_e = empty(name + "_kl_engsel", (0, 0.16, DUDUK_Z - 0.1), kl)   # dudukan berengsel: −π/2 = terlipat ke sandaran
    G(box(name + "_kl_d", (0.42, 0.35, 0.06), (0, -0.16, 0), kursi_m, parent=kl_e, bevel=0.02), 0.004)
    G(box(name + "_kl_s", (0.42, 0.08, 0.6), (0, 0.2, DUDUK_Z + 0.4), kursi_m, parent=kl, bevel=0.02), 0.004)
    # cahaya panel ke wajah + lampu baca
    L1 = lampu(name + "_cahaya_panel", "AREA", 30 * lampu_panel, "#9fc4ff" if not lama else "#ffd9a0", (0, y_depan + 0.6, 0.9), ukuran=1.6, parent=root)
    arahkan(L1, (0, -1.0, 1.0))
    L2 = lampu(name + "_cahaya_kaca", "AREA", 420, "#f4f8ff" if not lama else "#ffe6c0", (0, y_depan + 0.1, 1.7), ukuran=2.0, parent=root)
    arahkan(L2, (0, -1.0, 0.7))
    L3 = lampu(name + "_isi", "AREA", 60, "#dfe8f4", (0, -0.6, 2.0), ukuran=1.2, parent=root); arahkan(L3, (0, -1.2, 0.5))
    return {"kaca": L2, "isi": L3, "root": root, "kursi": dudukan, "pedestal": ped, "tuas": tuas, "sakelar": tuas_sk, "kursi_lipat": kl, "kl_engsel": kl_e, "layar": layar}


def sakelar_ke(sk, f, posisi, dur=4):
    """Sakelar pintu: 'lock' (miring ke depan), 'normal' (tegak), 'unlock' (miring ke belakang)."""
    sudut = {"lock": -0.5, "normal": 0.0, "unlock": 0.5}[posisi]
    sk.keyframe_insert("rotation_euler", index=0, frame=f)
    sk.rotation_euler.x = sudut; sk.keyframe_insert("rotation_euler", index=0, frame=f + dur)


# ---------------------------------------------------------------- tokoh pesawat
def _dada(x, z):
    """Titik di permukaan depan torso (koordinat spine): elipsoid pusat (0,0,0.22), jari-jari (0.25, 0.195, 0.31)."""
    t = 1 - (x / 0.25) ** 2 - ((z - 0.22) / 0.31) ** 2
    return (x, -0.195 * math.sqrt(max(t, 0.0)) - 0.004, z)


def _tempel_dada(nama, P_, x, z, ukuran, m, garis=0.002):
    import mathutils
    p = mathutils.Vector(_dada(x, z)); p2 = mathutils.Vector(_dada(x, z + 0.01))
    miring = math.atan2(p2.y - p.y, 0.01)
    o = box(nama, ukuran, tuple(p), m, rot=(-miring, 0, 0), parent=P_["spine"], bevel=min(ukuran) * 0.3)
    if garis: G(o, garis)
    return o


def pilot(nama, loc, rz, kulit="#c99a76", pangkat=None, **k):
    P_ = T(nama, loc, rz, kulit=kulit, baju="#f4f4f2", celana="#1f2a44", sepatu="#141414", rambut=k.pop("rambut", "#2a2018"), **k)
    pangkat = pangkat or (4 if "kapten" in nama.lower() or nama.endswith("Kiri") or nama.endswith("1") else 3)
    hitam = M_("epolet", "#16181c", rough=0.5); emas = M_("emas_pangkat", "#d8b04a", metal=0.85, rough=0.3)
    sp = P_["spine"]
    for sx in (-1, 1):                                       # epolet di bahu: 4 garis kapten, 3 kopilot
        ep = empty(f"{nama}_epolet{sx}", (sx * 0.2, 0, 0.462), sp); ep.rotation_euler = (0, sx * 0.42, 0)
        G(box(f"{nama}_ep{sx}", (0.15, 0.075, 0.012), (0, 0, 0), hitam, parent=ep, bevel=0.004), 0.002)
        for j in range(pangkat):
            box(f"{nama}_garis{sx}{j}", (0.009, 0.077, 0.014), (sx * (0.055 - j * 0.02), 0, 0.001), emas, parent=ep, bevel=0)
        sphere(f"{nama}_kancing_ep{sx}", 0.009, (-sx * 0.06, 0, 0.008), emas, parent=ep, seg=10)
    # dasi (simpul + bilah mengikuti lengkung dada), lencana sayap, papan nama polos, kancing kemeja
    dasi = M_("dasi", "#1c2540", rough=0.55)
    pts = [_dada(0, z) for z in (0.45, 0.39, 0.31, 0.22, 0.14)]
    sphere(f"{nama}_simpul", 0.026, (0, pts[0][1] - 0.012, 0.448), dasi, scale=(1, 0.7, 1.1), parent=sp, seg=14)
    for j in range(1, 4):
        a_, b_ = pts[j], pts[j + 1]
        tengah = ((a_[1] + b_[1]) / 2 - 0.004, (a_[2] + b_[2]) / 2)
        sudut = math.atan2(b_[1] - a_[1], a_[2] - b_[2])
        lebar = 0.042 + 0.012 * j
        G(box(f"{nama}_dasi{j}", (lebar, 0.008, abs(a_[2] - b_[2]) + 0.012), (0, tengah[0], tengah[1]), dasi, rot=(sudut, 0, 0), parent=sp, bevel=0.003), 0.002)
    _tempel_dada(f"{nama}_sayap", P_, 0.095, 0.38, (0.075, 0.006, 0.016), emas)
    _tempel_dada(f"{nama}_sayap_tengah", P_, 0.095, 0.38, (0.02, 0.008, 0.024), emas, garis=0)
    _tempel_dada(f"{nama}_nama", P_, -0.095, 0.37, (0.07, 0.006, 0.02), M_("papan_nama", "#c9ced4", metal=0.7, rough=0.3))
    for j, z in enumerate((0.33, 0.26, 0.19)):
        _tempel_dada(f"{nama}_saku{j}", P_, 0.1, 0.31, (0.08, 0.005, 0.09), M_("saku_kemeja", "#e8e8e4", rough=0.8), garis=0.0015) if j == 0 else None
    return P_


def pramugari(nama, loc, rz, kulit="#c08a64", warna="#1f3354", **k):
    P_ = T(nama, loc, rz, kulit=kulit, baju=warna, celana=warna, sepatu="#1a1a1a", gaya_rambut="bun", rambut=k.pop("rambut", "#1d1410"), **k)
    # syal kecil di leher
    G(box(nama + "_syal", (0.16, 0.05, 0.06), (0, -0.1, 0.0), M_("syal", "#d4a24a", rough=0.8), parent=P_["neck"], bevel=0.02), 0.004)
    G(sphere(nama + "_syal_simpul", 0.03, (0.05, -0.13, -0.03), M_("syal", "#d4a24a", rough=0.8), scale=(1, 0.6, 1.3), parent=P_["neck"], seg=12), 0.003)
    emas = M_("emas_pangkat", "#d8b04a", metal=0.85, rough=0.3)
    for j, z in enumerate((0.36, 0.28, 0.2)):                # kancing jas
        p = _dada(0.0, z); sphere(f"{nama}_kancing{j}", 0.011, (0, p[1] - 0.004, z), emas, scale=(1, 0.5, 1), parent=P_["spine"], seg=10)
    _tempel_dada(f"{nama}_pin", P_, 0.1, 0.38, (0.05, 0.006, 0.014), emas)
    _tempel_dada(f"{nama}_nama", P_, -0.1, 0.37, (0.065, 0.006, 0.018), M_("papan_nama", "#c9ced4", metal=0.7, rough=0.3))
    for sx in (-1, 1):                                       # kerah jas (lapel)
        G(_tempel_dada(f"{nama}_lapel{sx}", P_, sx * 0.05, 0.41, (0.05, 0.008, 0.1), M_("lapel_" + warna, warna, rough=0.6), garis=0) , 0.002)
    return P_


def penumpang(nama, kursi_root, kulit=None, baju=None, **k):
    """Penumpang duduk di kursi (menghadap −Y). Pose duduk langsung di frame 1."""
    acak = random.Random(sum(map(ord, nama)))
    kulit = kulit or acak.choice(["#c99a76", "#a8754f", "#8d5b3c", "#e0b896", "#b8865e"])
    baju = baju or acak.choice(["#c85a3a", "#3a7a5a", "#5a5a8a", "#d8c8a8", "#2a2a30", "#8a3a5a", "#4a8ab0", "#e8e0d0"])
    rambut = acak.choice(["#1b1b1b", "#2a2018", "#4a3020", "#1b1b1b"])
    kursi_root.matrix_world  # noqa
    bpy.context.view_layer.update()
    loc = kursi_root.matrix_world.translation
    P_ = T(nama, (loc.x, loc.y - 0.03, loc.z), 0.0, kulit=kulit, baju=baju, rambut=rambut,
           gaya_rambut=k.pop("gaya_rambut", acak.choice(["short", "short", "side", "bun"])), **k)
    duduk(P_, 1)
    return P_


DUDUK = dict(hipL=(-1.57, 0, 0), hipR=(-1.57, 0, 0), knL=1.57, knR=1.57, tinggi=-0.2)


def duduk(P_, f, **ubah):
    pose(P_, f, dur=1, overshoot=0, tahan=False, **dict(DUDUK, **ubah))
