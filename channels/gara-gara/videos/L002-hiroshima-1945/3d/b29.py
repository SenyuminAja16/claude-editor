"""Model B-29 Superfortress dari bentuk dasar (bentuk umum, tanpa tanda unit) + langit malam Pasifik.
Hidung ke −Y, sayap sepanjang X, z=0 = sumbu badan. Ukuran nyata kira-kira: panjang 30 m, bentang 43 m, Ø badan 2,9 m.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import b747 as BJ


def _m(nama, warna, **k):
    return mat(f"b29_{nama}", warna, **k)


def b29(nama, loc=(0, 0, 0), rz=0.0, s=1.0, nama_hidung=False):
    """Kembalikan dict: root, prop[4] (empty baling-baling, putar sumbu Y lokal), pintu[2] (empty engsel pintu bom, putar Y),
    lampu_nav (objek), hidung_kaca."""
    perak = _m("perak", "#c9ced2", metal=0.85, rough=0.28)
    perak2 = _m("perak2", "#aeb4b8", metal=0.8, rough=0.34)
    gelap = _m("gelap", "#1e2226", rough=0.4, metal=0.3)
    kaca = _m("kaca", "#22303a", rough=0.05, metal=0.0, spec=0.9)
    root = empty(nama, loc); root.rotation_euler = (0, 0, rz); root.scale = (s,) * 3
    # badan: silinder panjang + hidung kaca setengah bola + ekor meruncing
    G(cyl(f"{nama}_badan", 1.45, 22.0, (0, 0.5, 0), perak, rot=(math.pi / 2, 0, 0), seg=48, bevel=0.0, parent=root), 0.03)
    G(sphere(f"{nama}_hidung", 1.45, (0, -10.5, 0), perak, scale=(1, 1.2, 1), seg=48, parent=root), 0.03)
    hk = sphere(f"{nama}_hidung_kaca", 1.46, (0, -10.52, 0.02), kaca, scale=(1, 1.2, 1), seg=48, parent=root,
                cut=lambda c: c.y > -0.55 or c.z < -0.9)
    for k in range(7):                                       # rangka kaca hidung
        a = math.radians(-60 + k * 20)
        torus(f"{nama}_rk{k}", 1.475, 0.025, (0, -10.5, 0), gelap, rot=(0, a, 0), parent=root).scale = (1, 1.2, 1)
    for k in range(3):
        o = torus(f"{nama}_rkh{k}", 1.47 * math.cos(math.radians(15 + k * 22)), 0.025, (0, -10.5 - 1.75 * math.sin(math.radians(15 + k * 22)), 0),
                  gelap, rot=(math.pi / 2, 0, 0), parent=root)
    G(cyl(f"{nama}_ekor", 1.45, 6.0, (0, 14.5, 0.35), perak, r2=0.45, rot=(math.pi / 2 + 0.06, 0, 0), seg=40, bevel=0, parent=root), 0.03)
    sphere(f"{nama}_kaca_ekor", 0.55, (0, 17.4, 0.55), kaca, scale=(1, 1.1, 1), parent=root, seg=24)
    # gelembung kaca penembak (atas & samping) + jendela kecil
    for (x, y, z) in ((0, -5.5, 1.45), (0, 6.5, 1.45), (1.4, 8.5, 0.4), (-1.4, 8.5, 0.4)):
        sphere(f"{nama}_blister{x}{y}", 0.45, (x, y, z), kaca, scale=(1, 1, 0.6) if x == 0 else (0.6, 1, 1), parent=root, seg=20)
    for k in range(5):
        for sx in (-1, 1):
            sphere(f"{nama}_jdl{k}{sx}", 0.12, (sx * 1.43, -7.5 + k * 0.5, 0.45), kaca, scale=(0.3, 1, 1), parent=root, seg=10)
    # garis panel (sambungan) melingkar badan
    for k in range(10):
        torus(f"{nama}_panel{k}", 1.452, 0.012, (0, -8 + k * 2.2, 0), perak2, rot=(math.pi / 2, 0, 0), parent=root, seg=48)
    # sayap: trapesium tipis (bentang 43 m), sedikit dihedral
    for sx in (-1, 1):
        sy = empty(f"{nama}_sayap{sx}", (sx * 1.2, -1.5, -0.4), root); sy.rotation_euler = (0, -sx * 0.045, 0)
        me = bpy.data.meshes.new(f"{nama}_sayap_m{sx}")
        akar, ujung, L = 5.4, 2.0, 20.3
        tb, tu = 0.55, 0.18
        v = [(0, -0.3, tb / 2), (0, akar - 0.3, tb / 3), (sx * L, 1.6 + ujung, tu / 3), (sx * L, 1.6, tu / 2),
             (0, -0.3, -tb / 2), (0, akar - 0.3, -tb / 3), (sx * L, 1.6 + ujung, -tu / 3), (sx * L, 1.6, -tu / 2)]
        f = [(0, 1, 2, 3), (4, 7, 6, 5), (0, 3, 7, 4), (1, 5, 6, 2), (3, 2, 6, 7), (0, 4, 5, 1)]
        me.from_pydata(v, [], f); me.update()
        o = link(bpy.data.objects.new(f"{nama}_sayap_o{sx}", me)); o.parent = sy; o.data.materials.append(perak)
        if sx < 0:
            for p in o.data.polygons: p.flip()
        G(o, 0.03)
        # lampu navigasi ujung sayap: kiri merah, kanan hijau
        warna = "#ff2a1a" if sx < 0 else "#2aff6a"
        sphere(f"{nama}_navlamp{sx}", 0.12, (sx * (L + 0.05), 2.4, 0), mat(f"b29_nav{sx}", "#000000", emit=warna, strength=40), parent=sy, seg=10)
        lampu(f"{nama}_navL{sx}", "POINT", 800, warna, (sx * (L + 0.3), 2.4, 0), ukuran=0.1, parent=sy)
    # mesin: 4 nacelle + baling-baling 4 bilah
    prop = []
    for k, x in enumerate((-12.0, -5.6, 5.6, 12.0)):
        n = empty(f"{nama}_mesin{k}", (x, -2.2, -0.35 if abs(x) < 8 else -0.15), root)
        G(cyl(f"{nama}_nacelle{k}", 0.85, 5.2, (0, 1.3, 0), perak, r2=0.55, rot=(math.pi / 2, 0, 0), seg=28, bevel=0, parent=n), 0.025)
        G(torus(f"{nama}_cowl{k}", 0.82, 0.08, (0, -1.25, 0), perak2, rot=(math.pi / 2, 0, 0), parent=n, seg=28), 0.01)
        cyl(f"{nama}_cowlgelap{k}", 0.78, 0.05, (0, -1.28, 0), gelap, rot=(math.pi / 2, 0, 0), parent=n, seg=28)
        p = empty(f"{nama}_prop{k}", (0, -1.55, 0), n)
        sphere(f"{nama}_spinner{k}", 0.32, (0, -0.1, 0), perak, scale=(1, 1.4, 1), parent=p, seg=20)
        for j in range(4):
            bl = empty(f"{nama}_bilah{k}{j}", (0, 0, 0), p); bl.rotation_euler = (0, j * math.pi / 2, 0)
            G(box(f"{nama}_bilah_o{k}{j}", (0.28, 0.06, 2.1), (0, 0, 1.15), gelap, rot=(0, 0.0, 0), parent=bl, bevel=0.03), 0.01)
            box(f"{nama}_ujung{k}{j}", (0.29, 0.065, 0.2), (0, 0, 2.15), _m("ujung_kuning", "#d8b02a", rough=0.5), parent=bl, bevel=0.02)
        prop.append(p)
    # ekor: sirip tegak tinggi + stabilisator datar
    me = bpy.data.meshes.new(f"{nama}_sirip_m")
    v = [(0, 11.5, 1.0), (0, 17.2, 1.2), (0, 17.6, 8.4), (0, 15.8, 8.4)]
    me.from_pydata([(x - 0.12, y, z) for x, y, z in v] + [(x + 0.12, y, z) for x, y, z in v], [],
                   [(0, 1, 2, 3), (7, 6, 5, 4), (0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0)]); me.update()
    so = link(bpy.data.objects.new(f"{nama}_sirip", me)); so.parent = root; so.data.materials.append(perak); G(so, 0.03)
    for sx in (-1, 1):
        G(box(f"{nama}_stab{sx}", (6.0, 2.8, 0.18), (sx * 3.6, 15.8, 0.7), perak, rot=(0, 0, -sx * 0.12), parent=root, bevel=0.05), 0.02)
    lampu(f"{nama}_ekorL", "POINT", 300, "#ffffff", (0, 17.8, 8.0), ukuran=0.1, parent=root)
    sphere(f"{nama}_ekorlamp", 0.1, (0, 17.75, 8.4), mat("b29_putih", "#000000", emit="#ffffff", strength=30), parent=root, seg=8)
    # roda pendarat (hanya dipakai di darat; tersembunyi saat terbang) — pintu ruang bom di perut
    pintu = []
    for sx in (-1, 1):
        e = empty(f"{nama}_pintu{sx}", (sx * 0.9, -1.0, -1.3), root)
        G(box(f"{nama}_pintu_o{sx}", (0.9, 5.5, 0.05), (sx * -0.45, 0, -0.05), perak2, parent=e, bevel=0.01), 0.01)
        pintu.append(e)
    box(f"{nama}_ruang_bom_gelap", (1.75, 5.5, 0.4), (0, -1.0, -1.15), gelap, parent=root, bevel=0)
    return {"root": root, "prop": prop, "pintu": pintu, "hidung_kaca": hk}


def putar_prop(E, f0, f1, rpm=1500, fps=30, langkah=1):
    """Baling-baling berputar (sumbu Y lokal). rpm tinggi + motion blur → cakram kabur."""
    for p in E["prop"]:
        for f in range(f0, f1 + 1, max(1, (f1 - f0) // 40 or 1)):
            p.rotation_euler = (0, (f - f0) / fps * rpm / 60 * 2 * math.pi * 0.11, 0)   # diperlambat (aliasing → 'berputar' terbaca)
            p.keyframe_insert("rotation_euler", index=1, frame=f)


def langit_malam_pasifik(nama, awan_z=-1200, laut_z=-3200, seed=4, fajar=0.0):
    """Malam di atas Samudra Pasifik, 1945: langit biru tua kehitaman + bintang + bulan kecil (bukan neon), gugus awan rendah
    kelabu-perak bercelah, laut gelap berkilau bulan jauh di bawah. fajar > 0 = garis ungu-jingga tipis di cakrawala timur."""
    rr = random.Random(seed)
    L = Langit("#1a2236" if not fajar else "#3a2a44", "#0c1226", "#03050c", 1.0, tengah_pos=0.28)
    matahari(nama + "_bulan", 2.6, "#d4d8e8", (math.radians(55), 0, math.radians(150)), sudut=0.02)
    sphere(nama + "_bulan_cakram", 40, (-2400, 3200, 1500), mat(nama + "_bulan_m", "#000000", emit="#f2f0e8", strength=5), seg=24)
    mb = [mat(f"{nama}_bintang{i}", "#000000", emit=c, strength=s) for i, (c, s) in enumerate((("#ffffff", 3.0), ("#dfe8ff", 2.0), ("#fff2d8", 1.6)))]
    for k in range(600):
        th = rr.uniform(0, 2 * math.pi); ph = math.acos(rr.uniform(0.08, 1.0)); R = 4800
        o = sphere(f"{nama}_bt{k}", rr.uniform(2.0, 5.0), (R * math.sin(ph) * math.cos(th), R * math.sin(ph) * math.sin(th), R * math.cos(ph)),
                   mb[k % 3], seg=6); o.visible_shadow = False
    laut = box(nama + "_laut", (400000, 400000, 1), (0, 0, laut_z), mat(nama + "_laut_m", "#060c18", rough=0.1, spec=0.8), bevel=0)
    awan = BJ.awan_volume(nama + "_awan", (0, 0, awan_z), (16000, 16000, 450), kepadatan=0.04, warna="#a4a8b4", skala=1.4, ambang=0.62,
                          tajam=6.0, emisi="#20242e", emisi_kuat=0.05, seed=float(seed))
    L_ = lampu(nama + "_pantul", "AREA", 6000, "#8a92a8", (0, 0, awan_z + 900), ukuran=200); arahkan(L_, (0, 0, awan_z + 2000))
    return {"langit": L, "laut": laut, "awan": awan}
