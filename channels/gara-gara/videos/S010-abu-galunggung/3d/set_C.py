"""Set C — Selat Sunda, Anak Krakatau meletus, Sep 2026 (2b). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

2b  "abu Anak Krakatau menutup Soekarno-Hatta… padahal gunungnya ada di tengah laut": pulau gunung kecil di tengah laut
    meletus — kolom abu tebal berkilat; kamera mundur & naik dari buih ombak dekat sampai terlihat laut luas, perahu nelayan kecil,
    dan garis pantai Jawa jauh di cakrawala tempat abu diseret angin (ke timur = +X).
Pulau di titik asal (kawah z ±150), laut z 0, pantai Jawa di +X jauh (±9 km).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import b747 as BJ
import laut as LT
import set_F as SF
import pustaka as PK

SELESAI = dict(bloom_kuat=0.55, bloom_ambang=0.9, vinyet=0.38, hangat=0.04, hidup=0.3)


def bangun():
    rr = random.Random(81)
    a, b, _ = RANGE["2b"]
    Langit("#d8c8b0", "#a8b4c0", "#6a84a8", 1.3, tengah_pos=0.3)     # siang berabu wajar, tidak jenuh
    scn.eevee.volumetric_tile_size = "4"; scn.eevee.volumetric_samples = 64; scn.eevee.volumetric_end = 16000
    matahari("matahari", 3.5, "#ffd8a8", (math.radians(45), 0, math.radians(205)), sudut=0.08)
    # laut biru kehijauan jenuh + laut jauh
    LAUT = LT.laut("laut", pusat=(0, -2700), spasial=160, ulang=14, resolusi=10,   # 12: render berurutan + motion blur → seluruh gambar/laut hilang (kedip) di sebagian frame
            warna="#2a7a80", warna_jauh="#2a7a80", tinggi=0.9, f0=a, f1=b)
    # laut jauh dibuat sekilap laut dekat: tepi petak ombak tak terlihat sebagai kotak terang dari kamera tinggi
    bj = LAUT["jauh"].active_material.node_tree.nodes["Principled BSDF"]; bj.inputs["Roughness"].default_value = 0.12
    # pulau: kerucut kecil gelap (bekas lava) + pantai pasir hitam + vegetasi tipis
    g = SF.gunung_api("anak_krakatau"); g.scale = (0.5, 0.5, 0.2); g.location = (0, 0, -2)
    for n in g.data.materials[0].node_tree.nodes:
        if n.type == "VALTORGB":
            el = n.color_ramp.elements; el[0].color = (*lin("#3a3430"), 1); el[1].color = (*lin("#5a524a"), 1); el[2].color = (*lin("#4a6a3a"), 1)
    box("pantai", (1, 1, 1), (0, 0, -0.5), mat("pasir_hitam", "#2e2a28", rough=0.9), bevel=0).scale = (1050, 1050, 1.5)
    bpy.data.objects["pantai"].hide_render = True
    sphere("pantai_cincin", 1.0, (0, 0, -6), mat("pasir_hitam", "#2e2a28", rough=0.9), scale=(1360, 1360, 8), seg=48)
    # kolom abu tebal + pijar kawah + kilat
    BJ.kolom_gumpal("kolom_ak", (0, 0, 140), 1900, 90, 420, a, b, n=180, seed=21, warna=("#8a827a", "#9a928a", "#76706a", "#a8a098"), pijar="#ff6a1a", payung=1.9)
    # abu diseret angin ke timur (ke Jawa): gumpal rendah memanjang
    seret = BJ.kolom_gumpal("seret_abu", (0, 0, 1900), 7500, 380, 600, a, b, n=150, seed=23, naik=0.01, payung=1.0,
                            warna=("#9a9088", "#a89e94", "#8a8078", "#b4aaa0"))
    seret.rotation_euler = (0, math.pi / 2 - 0.08, 0)      # memanjang ke timur (+X, ke Jawa), sedikit turun
    for k, (p0, p1, f) in enumerate((((40, 0, 500), (-160, 30, 1100), a + 25), ((-30, 0, 700), (180, -20, 1300), K("2b", "tengah")),
                                     ((20, 0, 600), (220, 10, 1000), a + 110))):
        SF.petir(f"kilat_ak{k}", p0, p1, f, lama=4, kuat=40.0)
    # garis pantai Jawa jauh + bukit
    LT.bukit_cakrawala("jawa", (0, 0), 9000, math.radians(-40), math.radians(40), n=18, tinggi=(220, 420), lebar=(600, 1100), warna="#4a6a50", seed=8)
    # pulau-pulau sisa kaldera Krakatau (Rakata, Sertung, Panjang) mengelilingi Anak Krakatau — tempat terbaca sebagai gugusan pulau
    hutan = [mat(f"hutan_pulau{i}", c, rough=0.9) for i, c in enumerate(("#4a8a3a", "#5a9a44", "#3a7a30"))]
    tebing = mat("tebing_pulau", "#5a5048", rough=0.9)
    for k, (x, y, r, h) in enumerate(((2600, 1800, 1300, 520), (-2400, 1400, 1100, 160), (-1500, -900, 600, 120), (2900, -1100, 500, 90))):
        o = sphere(f"pulau{k}", 1.0, (x, y, -h * 0.25), tebing, scale=(r, r * 0.6, h), seg=40)
        for j in range(90):
            a_ = rr.uniform(0, 2 * math.pi); u = math.sqrt(rr.uniform(0, 0.85))
            px, py = x + r * u * math.cos(a_), y + r * 0.6 * u * math.sin(a_)
            pz = -h * 0.25 + h * math.sqrt(max(0.0, 1 - u * u)) - 4
            rad = rr.uniform(25, 60)
            PK._lumpy(sphere(f"pohon_p{k}_{j}", rad, (px, py, pz), hutan[j % 3], scale=(1, 1, 0.7), seg=10), kuat=rad * 0.3, skala=rad * 0.5, seed=j)
    # kapal kargo melintas di jauh + burung camar
    kp = empty("kapal_kargo", (-700, -1500, 0)); kp.rotation_euler.z = 0.15
    G(box("kk_lambung", (140, 22, 14), (0, 0, 5), mat("kk_merah", "#7a2a22", rough=0.6), parent=kp, bevel=1.0), 0.1)
    G(box("kk_dek", (140, 22, 3), (0, 0, 13.5), mat("kk_hitam", "#2a2a2e", rough=0.6), parent=kp, bevel=0.5), 0.1)
    G(box("kk_anjungan", (18, 20, 20), (-55, 0, 25), mat("kk_putih", "#e8e8e4", rough=0.5), parent=kp, bevel=0.5), 0.1)
    for j in range(6):
        G(box(f"kk_peti{j}", (12, 18, rr.uniform(6, 14)), (-30 + j * 15, 0, 18), mat(f"kk_peti{j % 3}", ("#2a6a9a", "#c0582a", "#3a8a4a")[j % 3], rough=0.6),
              parent=kp, bevel=0.2), 0.05)
    kunci(kp, "location", [(a, (-700, -1500, 0)), (b, (-560, -1480, 0))], interp="LINEAR")
    import pustaka as PK2
    burung = mat("burung", "#2a2a2e", rough=0.8)
    for j in range(14):
        bd = empty(f"camar{j}", (rr.uniform(-25, 25), -2900 + rr.uniform(-40, 60), rr.uniform(8, 30)))
        for sx in (-1, 1):
            w = box(f"camar_s{j}{sx}", (1.0, 0.1, 0.04), (sx * 0.5, 0, 0), burung, parent=bd, bevel=0)
            kunci(w, "rotation_euler", [(a + t, (0, sx * (0.5 if (t // 6) % 2 else -0.3), 0)) for t in range(0, b - a, 6)])
        p0 = bd.location.copy()
        kunci(bd, "location", [(a, tuple(p0)), (b, tuple(p0 + Vector((rr.uniform(60, 140), rr.uniform(-40, 40), rr.uniform(-10, 10)))))], interp="LINEAR")
    # perahu nelayan kecil
    for k, (x, y, rz) in enumerate(((180, -1400, 0.4), (-260, -1900, 2.2), (520, -2400, 1.1), (-12, -2945, 0.8), (20, -2915, 2.6), (-32, -2870, 1.9))):
        p = LT.perahu_nelayan(f"perahu{k}", warna=("#2f7fb8", "#c0392b", "#2a9d8f", "#e8c440", "#2f7fb8", "#c0392b")[k], panjang=9.0)
        p.location = (x, y, 0.6); p.rotation_euler = (0, 0, rz)
        LT.bergoyang(p, f0=a, f1=b, fase=k)
    # buih ombak dekat lensa (lapisan depan awal)
    buih = mat("buih", "#eef4f4", rough=0.7)
    for k in range(60):
        sphere(f"buih{k}", rr.uniform(0.2, 0.6), (rr.uniform(-12, 12), -2970 + rr.uniform(-6, 6), 0.3), buih, scale=(2.5, 1, 0.25), seg=10)
    cam("2b", (0, -3000, 3), (0, 0, 700), 28, keys_loc=[(1.0, (-300, -3500, 260))], keys_tgt=[(1.0, (1800, 0, 600))], dof=None, goyang=0.0015)

