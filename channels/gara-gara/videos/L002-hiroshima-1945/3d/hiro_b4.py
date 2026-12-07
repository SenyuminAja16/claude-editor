"""HIRO babak 4 — Hiroshima sesudahnya & hari ini (wilayah sendiri di (MX, 0), jauh dari kota 1945). Dipanggil dari set_HIRO.bangun().
Sungai memanjang di Y (x = MX), tepi timur: Kubah Bom Atom (kerangka) + jalan trem + gedung modern; tepi barat: taman berpohon.
  23a sungai senja, lentera kertas mengapung, kota samar · 23b lentera lebih dekat
  24d Kubah dari seberang sungai, siang, trem & orang lewat · 24e dekat rangka kubah, burung hinggap
  24i langit biru berawan tipis di atas kota modern (menengadah) · 24k langit cerah, matahari · 24l sungai sore, perahu kecil, burung.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import zaman as Z
import pustaka as PK

MX = 30000.0
KB = (MX + 52.0, 40.0)          # Kubah Bom Atom
SENJA = ("23a", "23b")
KINI = ("24d", "24e", "24i", "24k", "24l")


def _ada(*nn):
    return [n for n in nn if n in SET_SHOTS]


def _rg(n):
    return RANGE[n][0], RANGE[n][1]


def _timpa(owner, path, d):
    fs = set()
    for n, v in d.items():
        if n in SET_SHOTS:
            setattr(owner, path, v); owner.keyframe_insert(path, frame=RANGE[n][0]); fs.add(RANGE[n][0])
    if fs: U._konstan(owner, path, fs)


def bangun4(sky, bg, sun):
    if not _ada(*SENJA, *KINI): return
    rr = random.Random(2024)
    # ---- langit per shot (menimpa nilai babak 3 untuk shot ini saja)
    elev = {"23a": math.radians(1.5), "23b": math.radians(1.5), "24d": math.radians(55), "24e": math.radians(55), "24i": math.radians(60),
            "24k": math.radians(30), "24l": math.radians(12)}
    kuat = {"23a": 0.6, "23b": 0.6, "24d": 0.8, "24e": 0.8, "24i": 0.9, "24k": 0.9, "24l": 0.8}
    en = {"23a": 0.5, "23b": 0.5, "24d": 3.0, "24e": 3.0, "24i": 3.0, "24k": 3.2, "24l": 2.6}
    wr = {"23a": lin("#ff9a60"), "23b": lin("#ff9a60"), "24d": lin("#fff2dc"), "24e": lin("#fff2dc"), "24i": lin("#fff2dc"), "24k": lin("#fff6e8"),
          "24l": lin("#ffc890")}
    for owner, path, d in ((sky, "sun_elevation", elev), (bg.inputs["Strength"], "default_value", kuat), (sun.data, "energy", en), (sun.data, "color", wr)):
        _timpa(owner, path, d)                                            # babak 3 sudah memberi kunci di awal SETIAP shot → cukup timpa shot ini
    rot = {n: (math.radians(90 - max(math.degrees(v), 3)), 0, math.radians(-30 if n != "24l" else -150)) for n, v in elev.items()}
    K24 = Vector((MX - 40, 60, 1.6)); E24 = math.radians(30); P24 = math.atan2(500, 440)          # 24k: matahari tepat di depan kamera
    arah24 = Vector((math.cos(E24) * math.cos(P24), math.cos(E24) * math.sin(P24), math.sin(E24)))
    rot["24k"] = tuple((-arah24).to_track_quat("-Z", "Y").to_euler())
    mt = sphere("cakram_matahari", 70, tuple(K24 + arah24 * 9000), mat("cakram_m", "#fff6e0", emit="#fff6e0", strength=40), seg=24)
    mt.visible_shadow = False; tampak_shot(mt, ["24k"])
    per_shot(sun, "rotation_euler", rot, tuple(sun.rotation_euler))
    # ---- sungai & tanggul
    box("sungai_kini", (60, 3000, 1), (MX, 0, -1.6), mat("air_sungai_kini", "#4a6670", rough=0.06, spec=0.8), bevel=0)
    batu = mat_textured("tanggul_kini", "#a8a498", "#948f84", "noise", 3, rough=0.85)
    rumput = mat_textured("rumput_kini", "#6a8a4a", "#5a7a40", "noise", 10, rough=0.95)
    paving = mat_textured("paving_kini", "#c8c0b0", "#b4ac9c", "noise", 6, rough=0.8)
    for sx in (-1, 1):
        box(f"tanggul_kini{sx}", (4, 3000, 2.2), (MX + sx * 32, 0, -1.1), batu, bevel=0.05)
        box(f"tangga_air{sx}", (3, 3000, 0.6), (MX + sx * 29.5, 0, -1.4), batu, bevel=0.03)
        box(f"promenade{sx}", (10, 3000, 0.2), (MX + sx * 39, 0, -0.1), paving, bevel=0)
        box(f"taman_rumput{sx}", (400, 3000, 0.2), (MX + sx * 244, 0, -0.12), rumput, bevel=0)
    # ---- pohon di kedua tepi (hijau; LD untuk 24d)
    daun = [mat(f"daun_kini{k}", c, rough=0.85) for k, c in enumerate(("#4a7a3a", "#5a8a44", "#3e6a32"))]
    btg = mat("batang_kini", "#5a4a3a", rough=0.9)
    for k in range(130):
        sx = -1 if k % 2 else 1
        x = MX + sx * rr.uniform(36, 75); y = rr.uniform(-400, 400)
        if sx > 0 and abs(y - KB[1]) < 25 and x < MX + 75: continue
        cyl(f"pohon_kini_btg{k}", 0.3, 5, (x, y, 2.4), btg, r2=0.2, seg=8)
        for q in range(3):
            G(sphere(f"pohon_kini_daun{k}_{q}", rr.uniform(2.2, 3.2), (x + rr.uniform(-1.2, 1.2), y + rr.uniform(-1.2, 1.2), 5.5 + q * 0.9), daun[(k + q) % 3],
                     scale=(1, 1, 0.8), seg=14), 0.01)
    # ---- Kubah Bom Atom (kerangka)
    kubah_kerangka("kubah_bom", (KB[0], KB[1], 0))
    # ---- jalan trem & gedung modern di timur, kota jauh
    box("jalan_kini", (16, 3000, 0.1), (MX + 92, 0, -0.04), mat("aspal_kini_h", "#4a4a4c", rough=0.8), bevel=0)
    for k in range(2):
        rod(f"rel_trem{k}", (MX + 90 + k * 1.4, -1500, 0.02), (MX + 90 + k * 1.4, 1500, 0.02), 0.05, mat("rel_kini", "#8a8a88", metal=0.8))
    from set_HIRO import trem
    tr = trem("trem_kini", (MX + 90.7, -120, 0), rz=math.pi / 2)
    a0 = RANGE["24d"][0] if "24d" in SET_SHOTS else 1
    kunci(tr, "location", [(a0 - 30, (MX + 90.7, -140, 0)), (a0 + 300, (MX + 90.7, 140, 0))], "LINEAR")
    fas = [mat_gambar(f"fasad_{c}_m", tekstur(f"fasad_{c}.png"), rough=0.6) for c in "abc"]
    atap = mat("atap_gedung_kini", "#7a7c80", rough=0.8)
    for i in range(-14, 15):
        for j in range(6):
            x = MX + 120 + j * 45 + rr.uniform(-5, 5); y = i * 45 + rr.uniform(-5, 5)
            h = rr.uniform(14, 40) if j < 3 else rr.uniform(20, 70)
            w, d = rr.uniform(20, 34), rr.uniform(20, 34)
            G(box(f"gedung_hk{i}_{j}", (w, d, h), (x, y, h / 2), rr.choice(fas), bevel=0.1), 0.02)
            box(f"atap_hk{i}_{j}", (w + 0.4, d + 0.4, 0.5), (x, y, h + 0.25), atap, bevel=0.05)
    for i in range(-10, 11):                                                # kota jauh di barat, di balik taman
        for j in range(3):
            x = MX - 480 - j * 60 + rr.uniform(-8, 8); y = i * 60
            h = rr.uniform(18, 60)
            G(box(f"gedung_hb{i}_{j}", (30, 30, h), (x, y, h / 2), rr.choice(fas), bevel=0.1), 0.02)
    # jembatan T di utara
    jb = mat("jembatan_kini", "#c8c4bc", rough=0.6)
    box("jembatan_aioi", (72, 14, 1.2), (MX, 220, 0.4), jb, bevel=0.1)
    for sx in (-1, 0, 1):
        box(f"jembatan_pilar{sx}", (2, 10, 3), (MX + sx * 20, 220, -1.6), jb, bevel=0.1)
    # ---- orang di promenade (24d) & pejalan
    for k in range(10):
        sx = 1 if k % 2 else -1
        x = MX + sx * 39 + rr.uniform(-2, 2); y0 = rr.uniform(-40, 80)
        P = T(f"PejalanKini{k}", (x, y0, 0), 0.0, kulit=rr.choice(("#e0b898", "#d0a880", "#c89878")),
              baju=rr.choice(("#e8e4dc", "#5a7a9a", "#c84a4a", "#3a3a40", "#d8c890")), celana=rr.choice(("#3a3a40", "#5a6a7a", "#2a2a2a")),
              rambut=rr.choice(("#141210", "#3a2a1a")), gaya_rambut=rr.choice(("short", "bun")), tinggi=rr.uniform(0.92, 1.0))
        arah = 1 if k % 3 else -1
        a = RANGE[_ada(*KINI, *SENJA)[0]][0]
        jalan(P, F0, F1, (x, y0, 0), (x, y0 + arah * (F1 - F0) / 30 * 1.0, 0), langkah=10, rotz=(math.pi if arah > 0 else 0.0))
        tampak_shot(P["root"], ("24d", "24l"))
    # ---- lentera kertas mengapung (senja)
    if _ada(*SENJA):
        a, b = min(RANGE[n][0] for n in _ada(*SENJA)), max(RANGE[n][1] for n in _ada(*SENJA))
        kertas = [mat(f"lentera_kertas{k}", c, rough=0.9, emit=c, strength=6.0) for k, c in enumerate(("#ffd8a0", "#ffc890", "#ffe4b8"))]
        kayu_l = mat("lentera_alas", "#3a2a1a", rough=0.8)
        L_ = []
        for k in range(110):
            x = MX + rr.uniform(-26, 26); y = rr.uniform(-140, 60)
            o = empty(f"lentera{k}", (x, y, -1.1))
            box(f"lentera_alas{k}", (0.42, 0.42, 0.06), (0, 0, 0.03), kayu_l, parent=o, bevel=0.01)
            box(f"lentera_badan{k}", (0.34, 0.34, 0.42), (0, 0, 0.27), kertas[k % 3], parent=o, bevel=0.01)
            dy = rr.uniform(10, 18)
            kunci(o, "location", [(a - 10, (x, y, -1.1)), (b + 10, (x + rr.uniform(-1.5, 1.5), y + dy, -1.1))], "LINEAR")
            kunci(o, "rotation_euler", [(a - 10, (0, 0, rr.uniform(0, 3))), (b + 10, (0, 0, rr.uniform(0, 3)))], "LINEAR")
            if k % 9 == 0:
                lampu(f"lentera_cahaya{k}", "POINT", 40, "#ffc890", (0, 0, 0.5), ukuran=0.3, parent=o)
            tampak_shot(o, SENJA)
            L_.append(o)
    # ---- perahu kecil & burung (24l)
    if "24l" in SET_SHOTS:
        a, b = _rg("24l")
        for k, (x, y, dy) in enumerate(((MX - 10, -60, 30), (MX + 12, 40, -22))):
            pr = empty(f"perahu_kini{k}", (x, y, -1.2))
            G(sphere(f"perahu_lambung{k}", 1.0, (0, 0, 0), mat("perahu_putih", "#e8e4dc", rough=0.4), scale=(1.0, 3.2, 0.5), parent=pr, seg=16,
                     cut=lambda c: c.z > 0.1), 0.01)
            box(f"perahu_kabin{k}", (1.2, 1.8, 0.9), (0, -0.6, 0.6), mat("perahu_kabin", "#5a7a9a", rough=0.3), parent=pr, bevel=0.1)
            kunci(pr, "location", [(a - 10, (x, y, -1.2)), (b + 10, (x, y + dy, -1.2))], "LINEAR")
        burung = mat("burung_gelap", "#2a2a2e", rough=0.6)
        for k in range(7):
            bd = empty(f"burung_sungai{k}", (0, 0, 0))
            sphere(f"burung_badan{k}", 0.12, (0, 0, 0), burung, scale=(1, 2, 0.8), parent=bd, seg=8)
            for sx in (-1, 1):
                w = box(f"burung_sayap{k}{sx}", (0.4, 0.16, 0.01), (sx * 0.22, 0, 0), burung, parent=bd, bevel=0)
                kunci(w, "rotation_euler", [(f, (0, sx * (0.5 if (f // 4) % 2 else -0.3), 0)) for f in range(a, b, 4)], "CONSTANT")
            x0, y0, z0 = MX + rr.uniform(-20, 20), rr.uniform(-30, 30), rr.uniform(8, 18)
            kunci(bd, "location", [(a - 10, (x0, y0, z0)), (b + 10, (x0 + rr.uniform(-40, 40), y0 + rr.uniform(30, 80), z0 + rr.uniform(-3, 4)))], "LINEAR")
            tampak_shot(bd, ["24l"])
    # ---- awan tipis (24i) — hilang di 24k
    m_aw = [mat(f"awan_tipis{k}", c, rough=1.0, emit=c, strength=0.45) for k, c in enumerate(("#f4f6f8", "#e4e8ec"))]
    grp = empty("awan_tipis_grp", (0, 0, 0))
    for c in range(26):
        cx, cy, R0 = MX + rr.uniform(-2500, 2500), rr.uniform(-1500, 1500), rr.uniform(120, 260)
        for q in range(5):
            o = sphere(f"awan_tipis{c}_{q}", R0 * rr.uniform(0.5, 1.0), (cx + rr.gauss(0, R0 * 1.4), cy + rr.gauss(0, R0 * 0.7), 1800 + rr.uniform(0, 120)),
                       m_aw[(c + q) % 2], scale=(1.6, 1.2, 0.45), seg=24, parent=grp)
            o.visible_shadow = False
    if "24i" in SET_SHOTS:
        a, b = _rg("24i"); kunci(grp, "location", [(a - 5, (0, 0, 0)), (b + 5, (60, 30, 0))], "LINEAR")
    tampak_shot(grp, ["24i"])
    # ---- kamera
    cam("23a", (MX - 26, -150, 1.2), (MX + 10, 40, 4), 28, keys_loc=[(1.0, (MX - 22, -146, 1.2))], goyang=0.0008)
    fk = empty("fokus_lentera", (MX - 4, -118, -0.9))
    cam("23b", (MX - 8, -126, 0.1), (MX - 2, -110, -0.9), 50, dof=(fk, 2.8), goyang=0.0006)
    cam("24d", (MX - 42, -30, 2.2), (KB[0], KB[1], 12), 28, keys_loc=[(1.0, (MX - 42, -12, 2.2))], goyang=0.0008)
    fk2 = empty("fokus_kubah", (KB[0], KB[1], 20))
    cam("24e", (KB[0] - 10, KB[1] - 17, 21), (KB[0], KB[1], 19.5), 50, keys_tgt=[(1.0, (KB[0], KB[1], 21.0))], dof=(fk2, 5.6), goyang=0.0006)
    cam("24i", (MX - 40, 60, 1.6), (MX + 300, 600, 900), 24, keys_tgt=[(1.0, (MX + 300, 600, 1050))], goyang=0.0005)
    cam("24k", tuple(K24), tuple(K24 + arah24 * 1000 - Vector((0, 0, 260))), 24, goyang=0.0004)
    cam("24l", (MX - 34, -80, 2.0), (MX + 10, 60, 2), 28, keys_loc=[(1.0, (MX - 34, -70, 2.0))], goyang=0.0006)
    for n in (*SENJA, *KINI):
        c = bpy.data.objects.get("K" + n)
        if c: c.data.clip_end = 20000


def kubah_kerangka(nama, loc):
    """Gedung berkubah sesudah ledakan: dinding plester-bata berlubang setengah runtuh, menara tangga berjendela kosong,
    kubah tinggal rusuk baja (meridian + cincin)."""
    rr = random.Random(66)
    root = empty(nama, loc); root.rotation_euler.z = math.pi / 2 + 0.12
    pl = mat_textured("kubah_kini_plester", "#c8bca4", "#a89c84", "noise", 2, rough=0.9)
    bt = mat_textured("kubah_kini_bata", "#8a6a54", "#6a4e3e", "noise", 3, rough=0.9)
    gelap = mat("kubah_kini_rongga", "#2a2624", rough=0.9)
    baja = mat("kubah_kini_baja", "#4a4440", rough=0.5, metal=0.6)
    # sayap: dinding luar tanpa atap, tinggi berundak (runtuh)
    for sy in (-1, 1):
        for k in range(11):
            h = 11 - (rr.uniform(1.5, 4.5) if rr.random() < 0.35 else rr.uniform(0, 0.6))
            G(box(f"{nama}_dinding{sy}{k}", (3.2, 0.6, h), (-16 + k * 3.2, sy * 7, h / 2), pl, parent=root, bevel=0.15), 0.02)
            for lv in (3.0, 6.4, 9.4):
                if lv < h - 1:
                    box(f"{nama}_lubang{sy}{k}{lv}", (1.4, 0.65, 1.8), (-16 + k * 3.2, sy * 7, lv), gelap, parent=root, bevel=0)
    for sx in (-1, 1):
        G(box(f"{nama}_ujung{sx}", (0.6, 14, rr.uniform(5, 8)), (sx * 17.6, 0, 3.2), pl, parent=root, bevel=0.15), 0.02)
    G(box(nama + "_dasar", (38.4, 14.4, 1.4), (0, 0, 0.7), bt, parent=root, bevel=0.05), 0.02)
    for k in range(24):                                                     # puing di dalam sayap
        G(box(f"{nama}_puing{k}", (rr.uniform(0.6, 2), rr.uniform(0.6, 2), rr.uniform(0.3, 1)), (rr.uniform(-15, 15), rr.uniform(-5, 5), 1.6), bt,
              rot=(rr.uniform(-0.4, 0.4), rr.uniform(-0.4, 0.4), rr.uniform(0, 3)), parent=root, bevel=0.1), 0.01)
    # menara: dinding segi delapan dengan jendela kosong
    for k in range(8):
        a = k / 8 * 2 * math.pi + math.pi / 8
        G(box(f"{nama}_menara{k}", (4.6, 0.8, 16), (5.9 * math.cos(a), -2 + 5.9 * math.sin(a), 8), pl, rot=(0, 0, a + math.pi / 2), parent=root, bevel=0.1), 0.02)
        for lv in (4.0, 8.5, 13.0):
            box(f"{nama}_mjdl{k}{lv}", (1.3, 0.85, 2.2), (5.9 * math.cos(a), -2 + 5.9 * math.sin(a), lv), gelap, rot=(0, 0, a + math.pi / 2), parent=root, bevel=0)
    torus(nama + "_cincin_bawah", 5.4, 0.18, (0, -2, 16.4), baja, parent=root, seg=48)
    # kerangka kubah: 16 rusuk meridian (busur elips) + 3 cincin
    for k in range(16):
        a = k / 16 * 2 * math.pi
        pts = []
        for j in range(9):
            t = j / 8 * math.pi / 2
            r = 5.2 * math.cos(t); z = 16.6 + 6.4 * math.sin(t)
            pts.append((r * math.cos(a), -2 + r * math.sin(a), z))
        for j in range(8):
            rod(f"{nama}_rusuk{k}_{j}", pts[j], pts[j + 1], 0.09, baja, parent=root, seg=6)
    for j, t in enumerate((0.35, 0.75, 1.15)):
        torus(f"{nama}_cincin{j}", 5.2 * math.cos(t), 0.08, (0, -2, 16.6 + 6.4 * math.sin(t)), baja, parent=root, seg=48)
    cyl(nama + "_puncak", 0.6, 0.3, (0, -2, 23.0), baja, parent=root, seg=12)
    # burung hinggap di rusuk (24e)
    bd = empty(nama + "_burung", (0, 0, 0))
    burung = mat("burung_kubah", "#3a3a3e", rough=0.6)
    sphere(nama + "_burung_badan", 0.14, (0, 0, 0), burung, scale=(1, 1.6, 0.9), parent=bd, seg=10)
    sphere(nama + "_burung_kepala", 0.08, (0, -0.2, 0.1), burung, parent=bd, seg=8)
    cyl(nama + "_burung_paruh", 0.02, 0.06, (0, -0.29, 0.1), mat("paruh", "#d8a040"), rot=(math.pi / 2, 0, 0), parent=bd, seg=6)
    t = 0.75; a = 12 / 16 * 2 * math.pi; r = 5.2 * math.cos(t)
    bd.parent = root; bd.location = (r * math.cos(a), -2 + r * math.sin(a), 16.6 + 6.4 * math.sin(t) + 0.2)
    tampak_shot(bd, ["24e"])
    return root
