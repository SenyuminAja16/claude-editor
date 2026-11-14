"""Set J — Ketimbang, pantai selatan Sumatra, Senin 27 Agustus 1883 (29a, 30a–30c). Satuan meter.

Laut di +Y (ke arah Krakatau), pantai y≈0, darat naik ke −Y.
  29a: awan panas (dinding gumpalan abu dengan dasar membara) meluncur di atas laut menuju pantai.
  30a: rumah kontrolir Willem Beyerinck di lereng bukit (−25, −66), dahan bergoyang, langit berabu.
  30b: pondok di bukit (60, −150): siluet keluarga berlindung, cahaya jingga dari luar, abu turun.
  30c: wajah Nyonya Beyerinck berselendang, lelah — tanpa luka yang diperlihatkan.
Willem & Nyonya Beyerinck orang nyata dari sumber; wajah generik.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PU
from dunia import *
import dunia as D

SELESAI = dict(lebar_pandang=60, bloom_kuat=0.5, bloom_ambang=1.0)
PANTAI = dict(y_darat=-80.0, y_laut=20.0, z_darat=2.0, z_laut=-0.8)
zp = lambda y: z_pantai(y, **PANTAI)
RUMAH = Vector((-25, -66, 11.6))
PONDOK = Vector((60, -150, 21.6))

#        langit (bawah, tengah, atas, kuat)              matahari (E, warna, elev, az)  laut, ev
SUASANA = {
    "29a": (("#b8683a", "#5a4a42", "#2a2624", 1.0), (1.2, "#ffb080", 14, 90), "#2a3434", 0.3),
    "30a": (("#9a8a78", "#6a6058", "#3a3632", 1.0), (2.2, "#e8c8a0", 30, 60), "#2a3a3c", 0.7),
    "30b": (("#6a3a24", "#2a201c", "#100c0c", 0.6), (0.2, "#ff8a50", 6, 90), "#1a1c1c", 0.6),
    "30c": (("#6a3a24", "#2a201c", "#100c0c", 0.6), (0.2, "#ff8a50", 6, 90), "#1a1c1c", 0.6),
}


def atur_suasana():
    L = Langit(*SUASANA["29a"][0]); OBJ["langit"] = L
    L.atur({n: v[0] for n, v in SUASANA.items()})
    sun = matahari("matahari", 1.0, "#ffffff", (0, 0, 0), sudut=0.05)
    per_shot(sun.data, "energy", {n: v[1][0] for n, v in SUASANA.items()})
    per_shot(sun.data, "color", {n: lin(v[1][1]) for n, v in SUASANA.items()})
    per_shot(sun, "rotation_euler", {n: (math.radians(90 - v[1][2]), 0, math.radians(v[1][3] + 90)) for n, v in SUASANA.items()})
    per_shot(scn.view_settings, "exposure", {n: v[3] for n, v in SUASANA.items()})
    Ls = PU.laut("laut", pusat=(0, 300), spasial=90, ulang=9, resolusi=12, warna="#2a3434", warna_jauh="#222a2a", tinggi=0.45, angin=12, z=-0.05)
    for mm in (Ls["mat"], Ls["jauh"].data.materials[0]):
        per_shot(mm.node_tree.nodes["Principled BSDF"].inputs["Base Color"], "default_value", {n: (*lin(v[2]), 1) for n, v in SUASANA.items()})
    OBJ["laut"] = Ls


def bangun_dunia():
    pantai("pantai", -300, 300, PANTAI["y_darat"], PANTAI["y_laut"], PANTAI["z_darat"], PANTAI["z_laut"], warna="#8a7a64", warna_basah="#5a5044",
           seed=11, kasar=0.12)
    box("dataran", (700, 400, 2), (0, -280, PANTAI["z_darat"] - 1.05), mat("dataran_m", "#4a5a3a", rough=0.95), bevel=0)
    G(bukit("bukit_rumah", (-25, -70, -10), 60, 40, 22, warna="#3f5a34"), 0.05)
    G(bukit("bukit_pondok", (60, -150, -30), 70, 50, 52, warna="#3a5232"), 0.05)
    deret_bukit("bukit_jauh", -500, 500, -320, 9, tinggi=(60, 120), lebar=(90, 150), warna="#2e4430", seed=13)
    r = random.Random(29); TAJUK = []
    for i in range(18):                                               # palem pantai
        x = -200 + i * 24 + r.uniform(-5, 5); y = -12 - r.uniform(0, 14)
        _, m = palem(f"palem{i}", x, y, zp(y) - 0.1, r.uniform(7, 11), 50 + i); TAJUK.append(m)
    for i in range(6):                                                # perahu ditarik ke pasir
        y = -4 - r.uniform(0, 4)
        p = PU.perahu_nelayan(f"perahu{i}", warna=["#2f7fb8", "#c4402a", "#2f8a5a", "#e8c23a", "#3a6a8a", "#8a5a3a"][i], pita="#f2f0ea", panjang=5.5)
        p.location = (-60 + i * 22 + r.uniform(-3, 3), y, zp(y) - 0.05); p.rotation_euler = (0, 0, r.uniform(1.2, 1.9))
    for i in range(7):                                                # rumah kampung pantai
        x = -150 + i * 45 + r.uniform(-6, 6); y = -34 - r.uniform(0, 6)
        rumah_kampung(f"kampung{i}", x, y, zp(y), s=r.uniform(0.85, 1.0), rz=r.uniform(-0.2, 0.2), panggung=0.8)
    # rumah kontrolir di lereng + pepohonan berayun
    rumah_kolonial("rumah_kontrolir", RUMAH.x, RUMAH.y, RUMAH.z, s=1.0, rz=0.15, panggung=0.8)
    for i, (dx, dy, h) in enumerate(((-11, 4, 9), (10, 6, 10), (14, -6, 8), (-14, -8, 11), (3, 10, 7))):
        x, y = RUMAH.x + dx, RUMAH.y + dy
        zb = -10 + 22 * math.sqrt(max(0.0, 1 - (dx / 60) ** 2 - ((y + 70) / 40) ** 2)) - 0.3
        if i % 2:
            _, t = pohon(f"pohon_rumah{i}", x, y, zb, h, h * 0.36, 60 + i, warna="#3a5a30")
        else:
            _, t = palem(f"palem_rumah{i}", x, y, zb, h, 70 + i)
        TAJUK.append(t)
    for t_ in TAJUK:
        goyang_pohon(t_, F0, F1, kuat=0.07, periode=34, fase=r.uniform(0, 6))
    bangun_pondok()


def bangun_pondok():
    root = empty("pondok", tuple(PONDOK)); root.rotation_euler = (0, 0, 0.25)
    BB = mat_textured("bambu", "#a88a5a", "#7a6040", "planks", 3.5, rough=0.85); AT = mat_textured("atap_ijuk", "#3a3028", "#2a2018", "cloth", 6, rough=0.95)
    box("pondok_lantai", (3.6, 3.0, 0.12), (0, 0, 0.6), BB, parent=root, bevel=0.02)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cyl("pondok_tiang", 0.07, 2.9, (sx * 1.7, sy * 1.4, 1.45), kayu_gelap(), parent=root, bevel=0)
    box("pondok_belakang", (3.6, 0.08, 2.2), (0, -1.45, 1.7), BB, parent=root, bevel=0.01)
    for sx in (-1, 1): box("pondok_sisi", (0.08, 3.0, 1.9), (sx * 1.78, 0, 1.55), BB, parent=root, bevel=0.01)
    for sy in (-1, 1):
        a = box("pondok_atap", (4.4, 2.2, 0.12), (0, sy * 0.85, 3.25), AT, parent=root, bevel=0.03); a.rotation_euler = (sy * 0.55, 0, 0); G(a, 0.02)
    cyl("pondok_kolong", 1.0, 0.6, (0, 0, 0.3), mat("kolong_gelap", "#2a2420"), seg=4, parent=root, bevel=0).scale = (2.4, 2.0, 1)
    # tikar, kendi, buntelan
    box("pondok_tikar", (2.6, 2.0, 0.02), (0, -0.2, 0.67), mat_textured("tikar", "#c9b07a", "#a8905a", "cloth", 14), parent=root, bevel=0)
    sphere("pondok_kendi", 0.12, (1.2, -1.0, 0.8), mat("tanah_liat", "#8a4a2a", rough=0.7), scale=(1, 1, 1.2), parent=root)
    sphere("pondok_buntel", 0.25, (-1.3, -1.05, 0.85), mat_textured("buntel", "#6a3a2a", "#4a2a1a", "cloth", 8), scale=(1.2, 0.8, 0.7), parent=root)
    OBJ["pondok"] = root
    # cahaya jingga dari luar (awan panas di kejauhan) + bara redup di dalam
    jg = lampu("pondok_jingga", "AREA", 500.0, "#ff7a3a", tuple(PONDOK + Vector((-1.5, 8, 3))), ukuran=5.0); arahkan(jg, PONDOK + Vector((0, 0, 1.2)))
    dl = lampu("pondok_dalam", "POINT", 8.0, "#ffb070", tuple(PONDOK + Vector((0.4, -0.6, 2.2))), ukuran=0.3)
    for f in range(RANGE["30b"][0], RANGE["30c"][1] + 1, 6):            # cahaya berdenyut
        jg.data.energy = 500 * (1 + 0.25 * math.sin(f * 0.37) + 0.12 * math.sin(f * 1.3)); jg.data.keyframe_insert("energy", frame=f)
    tampil(jg, ["30b", "30c"]); tampil(dl, ["30b", "30c"])


# ---------------------------------------------------------------- awan panas (29a)
def bangun_awan_panas():
    a, b, _ = RANGE["29a"]
    root = empty("awan_panas", (0, 1800, 0)); OBJ["awan_panas"] = root
    kunci(root, "location", [(a, (0, 1500, 0)), (b, (0, 520, 0))], interp="LINEAR")
    kunci(root, "scale", [(a, (1, 1, 0.8)), (b, (1.15, 1, 1.25))], interp="LINEAR")
    r = random.Random(30)
    abu = mat("awan_panas_abu", "#6a5a50", rough=1.0)
    abu_atas = mat("awan_panas_atas", "#8a7a6e", rough=1.0)
    bara = mat("awan_panas_bara", "#7a4a34", rough=1.0, emit="#ff6a2a", strength=1.6)
    gump = []
    G(sphere("awan_panas_dasar", 1.0, (0, 20, 10), bara, scale=(760, 90, 38), seg=32, parent=root), 0.6)
    for i in range(170):
        x = r.uniform(-720, 720); y = r.uniform(-20, 200)
        lap = r.random()
        if lap < 0.25:
            z = r.uniform(10, 50); rr = r.uniform(55, 90); m = bara
        elif lap < 0.7:
            z = r.uniform(50, 190); rr = r.uniform(70, 130); m = abu
        else:
            z = r.uniform(180, 380) * (1.0 - 0.5 * abs(x) / 720); rr = r.uniform(80, 150); m = abu_atas
        o = sphere(f"awan_panas{i}", rr, (x, y, z), m, scale=(1.2, 1.0, 0.85), seg=16, parent=root)
        G(o, 0.6)
        ayun(o, "location", (6.0, 6.0, 8.0), r.randint(50, 90), a, b, fase=r.uniform(0, 6), langkah=6)
        kunci(o, "scale", [(a, (1.1, 0.95, 0.8)), (b, (1.35, 1.1, 1.05))], interp="LINEAR")
        gump.append(o)
    # uap di depan dasar (laut mendidih)
    uap = mat("uap_laut", "#c8bcb0", rough=1.0)
    for i in range(30):
        o = sphere(f"uap_laut{i}", r.uniform(15, 30), (r.uniform(-650, 650), r.uniform(-90, -50), r.uniform(0, 8)), uap, scale=(1.6, 1, 0.5), seg=12, parent=root)
        ayun(o, "location", (4.0, 3.0, 4.0), r.randint(40, 70), a, b, fase=r.uniform(0, 6), langkah=6)
    tampil(root, ["29a"])


# ---------------------------------------------------------------- tokoh
def bangun_tokoh():
    def t(k, nama, loc, rz=0.0, parent=None, **look):
        TKH[k] = T(nama, loc, rz, parent=parent, **look)
    P0 = tuple(PONDOK)
    t("nyonya", "NyBeyerinck", P0, kulit="#eac0a0", baju="#e8e0d0", celana="#e8e0d0", sarung="#d8d0c0", gaya_rambut="bun", rambut="#6a4a2a",
      alis="#5a3a22", pipi="#e89a8a", seed=101)
    t("anak1", "AnakB1", P0, kulit="#eac0a0", baju="#c8d8e8", celana="#3a4a5a", rambut="#8a6a3a", tinggi=0.7, seed=102)
    t("anak2", "AnakB2", P0, kulit="#eac0a0", baju="#e8c8c8", celana="#e8c8c8", sarung="#e8c8c8", gaya_rambut="bun", rambut="#8a6a3a", tinggi=0.62, seed=103)
    t("pengasuh", "Pengasuh", P0, kulit="#8a5a38", baju="#6a3a2a", celana="#3a2a1a", sarung="#4a3a5a", gaya_rambut="bun", seed=104)
    t("pelayan", "Pelayan", P0, kulit="#8a5a38", baju="#e8e2d2", celana="#2c3550", topi="peci", warna_topi="#161616", seed=105)
    # selendang Nyonya: kain di atas bahu, ujung terjuntai di depan
    ny = TKH["nyonya"]; SL = mat_textured("selendang", "#5a6a7a", "#3a4a5a", "cloth", 12, rough=0.95)
    G(sphere("NyBeyerinck_selendang", 1.0, (0, 0.01, 0.42), SL, scale=(0.31, 0.24, 0.1), seg=24, parent=ny["spine"]), 0.011)
    for sx in (-1, 1):
        G(box("NyBeyerinck_selendang_ujung", (0.1, 0.03, 0.3), (sx * 0.12, -0.19, 0.28), SL, rot=(0.12, 0, sx * 0.1), parent=ny["spine"], bevel=0.02), 0.009)


# ---------------------------------------------------------------- shot
SHOT_FN = []
def shot(fn):
    SHOT_FN.append(fn); return fn


@shot
def s_29a():
    """Awan panas meluncur di atas laut menuju pantai Ketimbang."""
    n = "29a"; a, b, _ = RANGE[n]
    c, rg, tg = cam(n, (6, -16, zp(-16) + 4.5), (-20, 600, 110), 22, goyang=0.0025)
    kunci(rg, "location", [(a, (6, -16, zp(-16) + 4.5)), (b, (4, -18, zp(-18) + 4.2))])
    kunci(tg, "location", [(a, (-20, 600, 110)), (b, (-20, 600, 170))])


@shot
def s_30a():
    """Rumah kontrolir di lereng bukit; dahan bergoyang di bawah langit berabu."""
    n = "30a"; a, b, _ = RANGE[n]
    c, rg, tg = cam(n, (-6, -30, 8.5), (-25, -66, 14.5), 28, goyang=0.0015)
    kunci(rg, "location", [(a, (-6, -30, 8.5)), (b, (-9, -34, 9.2))])


DUDUK_PELUK = dict(hipL=(-2.0, 0, 0), hipR=(-2.0, 0, 0), knL=2.3, knR=2.3, tinggi=-0.4, shL=(-0.9, -0.05, 0), shR=(-0.9, -0.05, 0), elL=1.25, elR=1.25,
                   spine=(0.35, 0, 0))
DUDUK_SELONJOR = dict(hipL=(-1.5, 0, 0), hipR=(-1.5, 0, 0), knL=0.1, knR=0.1, tinggi=-0.4)


def di_pondok(x, y):
    rz = OBJ["pondok"].rotation_euler.z
    return PONDOK + Vector((x * math.cos(rz) - y * math.sin(rz), x * math.sin(rz) + y * math.cos(rz), 0.66))


@shot
def s_30b():
    """Pondok di bukit: siluet keluarga berlindung berdesakan; cahaya jingga dari luar, abu turun."""
    n = "30b"; a, b, _ = RANGE[n]
    rz0 = OBJ["pondok"].rotation_euler.z + math.pi         # menghadap ke depan pondok (+Y lokal)
    atur(n,
         nyonya=dict(loc=tuple(di_pondok(-0.25, -0.55)), rz=rz0 + 0.15, pose=dict(DUDUK_SELONJOR, spine=(0.25, 0, 0), shL=(-0.5, 0.25, 0), elL=0.9,
                                                                                    shR=(-0.6, 0.1, 0), elR=1.0), ekspr="takut"),
         anak1=dict(loc=tuple(di_pondok(0.2, -0.45)), rz=rz0 - 0.3, pose=dict(DUDUK_PELUK), ekspr="takut"),
         anak2=dict(loc=tuple(di_pondok(-0.55, -0.15)), rz=rz0 + 0.5, pose=dict(DUDUK_PELUK, spine=(0.5, 0, 0)), ekspr="takut"),
         pengasuh=dict(loc=tuple(di_pondok(0.85, -0.85)), rz=rz0 - 0.5, pose=dict(DUDUK_PELUK, spine=(0.45, 0, 0)), ekspr="khawatir"),
         pelayan=dict(loc=tuple(di_pondok(-1.25, 0.4)), rz=rz0 + 0.9, pose=dict(DUDUK_SELONJOR, spine=(0.15, 0, 0)), lihat=(0.3, 0.1), ekspr="tegang"))
    for i, k in enumerate(("anak1", "anak2", "pengasuh")):                # gemetar / meringkuk lebih rapat
        ulang(TKH[k], a + 4 + i * 5, b, 26 + i * 4, [(0.0, dict(spine=(0.45 + i * 0.05, 0, 0))), (0.5, dict(spine=(0.38 + i * 0.05, 0, 0)))])
    lihat(TKH["pelayan"], a + 40, yaw=0.6, pitch=0.15, dur=14)
    lihat(TKH["nyonya"], K(n, "selamat") - 6, yaw=0.0, pitch=0.05, dur=12)
    po = di_pondok(0, 0)
    c, rg, tg = cam(n, tuple(di_pondok(1.2, 8.0) + Vector((0, 0, 1.5))), tuple(po + Vector((-0.1, -0.3, 0.9))), 35, goyang=0.0015)
    kunci(rg, "location", [(a, tuple(di_pondok(1.2, 8.0) + Vector((0, 0, 1.5)))), (b, tuple(di_pondok(0.9, 7.0) + Vector((0, 0, 1.4))))])


@shot
def s_30c():
    """Wajah Nyonya Beyerinck berselendang, lelah: 'Saya tidak tahu bahwa saya terbakar.'"""
    n = "30c"; a, b, _ = RANGE[n]
    rz0 = OBJ["pondok"].rotation_euler.z + math.pi
    atur(n, nyonya=dict(loc=tuple(di_pondok(-0.25, -0.55)), rz=rz0 + 0.15, pose=dict(DUDUK_SELONJOR, spine=(0.22, 0, 0), neck=(0.12, 0, 0),
                                                                                       shL=(-0.5, 0.25, 0), elL=0.9, shR=(-0.6, 0.1, 0), elR=1.0),
                        lihat=(-0.15, -0.05), ekspr="khawatir", ubah=dict(kl=-0.85)))
    ny = TKH["nyonya"]; ft = K(n, "terbakar")
    lihat(ny, a + 50, yaw=0.0, pitch=0.0, dur=24)
    ekspresi(ny, ft - 10, "terpana", dur=14, kl=-1.0, mu={"sedih": 0.5})
    kedip(ny, ft + 14)
    head = empty("fokus_30c", (0, -0.1, 0), ny["head"])
    muka = ny["root"].location + Vector((0, 0, 0))
    po = di_pondok(-0.25, -0.55)
    arah = Vector((math.sin(rz0 + 0.15), -math.cos(rz0 + 0.15), 0))
    mata = po + Vector((0, 0, 0.95)) + arah * 0.25
    c, rg, tg = cam(n, tuple(mata + arah * 2.6 + Vector((0.3, 0, 0.05))), tuple(mata - Vector((0, 0, 0.12))), 50, dof=(head, 2.4), goyang=0.0008)
    kunci(rg, "location", [(a, tuple(mata + arah * 2.6 + Vector((0.3, 0, 0.05)))), (b, tuple(mata + arah * 2.25 + Vector((0.25, 0, 0.04))))])


def bangun():
    atur_suasana()
    bangun_dunia(); bangun_awan_panas()
    bangun_tokoh()
    for fn in SHOT_FN: fn()
    tampilkan_tokoh()
    # abu turun di pondok (30b, 30c) & di lereng (30a)
    t_abu = tetes("butir_abu_j", (0.03, 0.03, 0.008), "#8a837a", rough=1.0)
    k30b = (di_pondok(1.05, 7.5) + Vector((0, 0, 1.45)))                 # tengah lintasan kamera 30b: jangan ada serpih di depan lensa
    abu = hujan("hujan_abu_j", t_abu, 26000, 40, 40, 18, 1.4, miring=0.25, seed=9, acak_rot=True, pusat=(PONDOK.x, PONDOK.y + 6), z0=PONDOK.z,
                bebas=[((k30b.x, k30b.y, k30b.z), 2.0)])
    abu2 = hujan("hujan_abu_j2", t_abu, 26000, 80, 80, 30, 1.6, miring=0.3, seed=10, acak_rot=True, pusat=(RUMAH.x + 5, RUMAH.y + 25), z0=0)
    tampil(t_abu, []); tampil(abu, ["30b", "30c"]); tampil(abu2, ["30a"])
    tampil(OBJ["laut"]["laut"], ["29a", "30a", "30b"]); tampil(OBJ["laut"]["jauh"], ["29a", "30a", "30b"])
    terapkan_tampil()
    laporan_ik()
