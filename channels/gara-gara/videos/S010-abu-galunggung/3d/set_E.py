"""Set E — kokpit 747 tahun 1982, malam (3d, 3e, 3g, 3h, 4a) + E-1987 siang (6c). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

3d  "bau listrik": juru mesin mengangkat kepala, mengendus, menoleh ke panel; kapten melirik.
3e  "asap tipis masuk ke kokpit": asap tipis merembes dari ventilasi panel atas, melayang menembus sorot lampu panel.
3g  "mesinnya mati, satu per satu": panel juru mesin 3D — 4 pasang jarum turun SATU PER SATU, lampu OUT merah menyala satu per satu,
    tangan juru mesin meraih tuas. Kamera dari bahu juru mesin, geser mengikuti jarum.
3h  "Kaptennya mengumumkan ke kabin": kapten mengangkat mikrofon PA bergagang, wajah tenang; perwira pertama memegang kemudi.
4a  "tak terlihat, bahkan oleh radar": layar radar cuaca hijau kosong → fokus ke kaca: abu kecokelatan menggesek kaca.
6c  "pilot diperingatkan" (1987, siang): pilot menekan headset, mengangguk, mencatat.
Kokpit dari pesawat.kokpit(era="lama"): y −2,45 (kaca) … 0; panel juru mesin di dinding kanan (x ≈ 1,28), menghadap −X.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pesawat as PS
import pustaka as PK

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.85, vinyet=0.42, hangat=-0.05, hidup=0.3)
PX = 1.25     # bidang panel juru mesin (x)
PY = -0.95    # tengah panel (y)
PZ = 1.12     # tengah panel (z)


def _malam():
    return any(n in SET_SHOTS for n in ("3d", "3e", "3g", "3h", "4a"))


def panel_juru_mesin(rr):
    """Panel 3D: 4 kolom (mesin 1–4) × 2 jarum (N1 atas, EGT bawah) + lampu OUT; mengembalikan {jarum: [[e_atas, e_bawah]×4], lampu: [m×4]}."""
    root = empty("pjm", (PX, PY, PZ)); root.rotation_euler = (0, 0, -math.pi / 2)    # sumbu lokal x → −Y dunia? (lihat bawah)
    # setelah rotz +90°: lokal +X → dunia +Y, lokal −Y → dunia +X.  Muka panel menghadap −X dunia = lokal +Y.
    badan = mat("panel_jm", "#4a4c46", rough=0.5)
    G(box("pjm_badan", (1.35, 0.08, 0.82), (0, 0.04, 0), badan, parent=root, bevel=0.02), 0.004)
    G(box("pjm_meja", (1.35, 0.42, 0.05), (0, -0.18, -0.48), badan, rot=(0.15, 0, 0), parent=root, bevel=0.01), 0.003)
    emas = mat("cincin_jm", "#c9b48e", metal=0.6, rough=0.35)
    muka = mat("muka_jm", "#0c0d0c", emit="#2a2a20", strength=0.3, rough=0.4)
    skala = mat("skala_jm", "#000000", emit="#f0e6c0", strength=2.0)
    jarum_m = mat("jarum_jm", "#000000", emit="#fff6e0", strength=4.0)
    jarum = []; lampu_out = []
    for i in range(4):
        x = -0.48 + i * 0.32
        kol = []
        for j, z in enumerate((0.2, -0.08)):
            c = (x, -0.005, z)
            cyl(f"pjm_muka{i}{j}", 0.11, 0.02, c, muka, rot=(math.pi / 2, 0, 0), parent=root, seg=28)
            torus(f"pjm_cin{i}{j}", 0.115, 0.012, (x, -0.015, z), emas, rot=(math.pi / 2, 0, 0), parent=root, seg=28)
            for t in range(0, 271, 27):
                a = math.radians(225 - t)
                p0 = (x + 0.078 * math.cos(a), -0.018, z + 0.078 * math.sin(a)); p1 = (x + 0.098 * math.cos(a), -0.018, z + 0.098 * math.sin(a))
                rod(f"pjm_sk{i}{j}{t}", p0, p1, 0.004, skala, parent=root)
            e = empty(f"pjm_poros{i}{j}", (x, -0.03, z), root)          # rotasi y = sudut jarum (0 = kiri bawah / nol)
            rod(f"pjm_jarum{i}{j}", (0, 0, 0), (-0.085, 0, 0), 0.006, jarum_m, parent=e)
            sphere(f"pjm_pusat{i}{j}", 0.014, (0, -0.002, 0), mat("pusat_jm", "#c8c8c8", metal=0.7, rough=0.3), parent=e, seg=10)
            kol.append(e)
        jarum.append(kol)
        G(box(f"pjm_label{i}", (0.06, 0.01, 0.05), (x, -0.012, 0.36), mat("label_jm", "#e8e2cc", rough=0.6), parent=root, bevel=0.005), 0.001)
        m = mat(f"out_jm{i}", "#3a1a14", emit="#ff2a1a", strength=0.0, rough=0.3)
        G(box(f"pjm_out{i}", (0.14, 0.03, 0.06), (x, -0.015, -0.3), m, parent=root, bevel=0.01), 0.002)
        lampu_out.append(m)
        # tuas bahan bakar di meja
        t = empty(f"pjm_tuas{i}", (x, -0.25, -0.44), root)
        G(box(f"pjm_tuas_b{i}", (0.025, 0.025, 0.12), (0, 0, 0.06), mat("tuas_jm", "#1a1a1c", rough=0.4), parent=t, bevel=0.006), 0.002)
        G(box(f"pjm_tuas_k{i}", (0.05, 0.04, 0.035), (0, 0, 0.13), mat("tuas_k_jm", "#c83a2a", rough=0.4), parent=t, bevel=0.008), 0.002)
    # baris sakelar kecil
    for k in range(12):
        box(f"pjm_sak{k}", (0.03, 0.03, 0.03), (-0.6 + k * 0.11, -0.01, 0.34), mat("sak_jm", "#d8dce0", rough=0.4), parent=root, bevel=0.004)
    return {"root": root, "jarum": jarum, "out": lampu_out}


def jarum_ke(e, keys):
    """keys = [(frame, nilai 0..1)] → sudut jarum (0 = nol di kiri bawah, 1 = penuh)."""
    kunci(e, "rotation_euler", [(f, (0, math.radians(-45 + 270 * v), 0)) for f, v in keys])


def bangun():
    rr = random.Random(41)
    malam = _malam()
    LG = Langit("#0e1838", "#0a1430", "#040814", 0.5)
    LG.atur({"6c": ("#d8e8f8", "#8ab8f0", "#3a78d8", 1.6)})
    mt = matahari("bulan", 1.0, "#8aa0ff", (math.radians(40), 0, math.radians(160)))
    per_shot(mt.data, "energy", {"6c": 4.0}); per_shot(mt.data, "color", {"6c": lin("#fff2dc")}, bawaan=lin("#8aa0ff"))
    K_ = PS.kokpit("kp", era="lama", lampu_panel=1.6)
    # malam: langit di jendela samping & cahaya kaca gelap kebiruan
    for o in bpy.data.objects:
        if o.name.startswith("kp_jsamping"):
            b_ = o.data.materials[0].node_tree.nodes["Principled BSDF"]
            b_.inputs["Emission Strength"].default_value = 0.4 if malam else 2.5
            if malam: b_.inputs["Base Color"].default_value = (*lin("#0a1430"), 1); b_.inputs["Emission Color"].default_value = (*lin("#1a2a60"), 1)
    K_["kaca"].data.energy = 40 if malam else 420
    K_["kaca"].data.color = lin("#6a80d0") if malam else lin("#ffe6c0")
    for o in K_["kursi_lipat"].children_recursive: o.hide_render = True
    # panel juru mesin + kursinya (menghadap +X)
    PJ = panel_juru_mesin(rr)
    kr = mat("kursi_pilot_lama", "#6a5a44", rough=0.8)
    G(box("kursi_jm_d", (0.5, 0.5, 0.14), (0.55, -0.55, PS.DUDUK_Z - 0.02), kr, bevel=0.04), 0.006)
    G(box("kursi_jm_s", (0.14, 0.5, 0.85), (0.27, -0.55, PS.DUDUK_Z + 0.4), kr, rot=(0, -0.12, 0), bevel=0.05), 0.006)
    # tokoh: kapten (kiri), perwira pertama (kanan), juru mesin (menghadap panel kanan)
    bpy.context.view_layer.update()      # matrix_world kursi belum terhitung tanpa ini (kapten sempat jatuh ke titik asal)
    kap = PS.pilot("Kapten1", K_["kursi"]["kiri"].matrix_world.translation + Vector((0, 0.04, 0)), 0.0, kulit="#e0b896", rambut="#5a4a3a", kumis="#4a3a2a")
    fo = PS.pilot("Perwira2", K_["kursi"]["kanan"].matrix_world.translation + Vector((0, 0.04, 0)), 0.0, kulit="#e8c0a0", rambut="#8a6a40")
    jm = PS.pilot("JuruMesin3", (0.55, -0.55, 0), math.pi / 2, kulit="#d8a888", rambut="#2a2018", pangkat=2)
    for P_ in (kap, fo, jm): PS.duduk(P_, 1)
    # headset besar 1980-an
    hs = mat("headset", "#1a1a1c", rough=0.5)
    for P_ in (kap, fo, jm):
        h = P_["head"]
        torus(P_["name"] + "_hs_band", 0.33, 0.018, (0, 0.0, 0.05), hs, rot=(0, math.pi / 2, 0), parent=h, seg=24)
        for sx in (-1, 1):
            cyl(P_["name"] + f"_hs_cup{sx}", 0.09, 0.07, (sx * 0.33, 0, -0.02), hs, rot=(0, math.pi / 2, 0), parent=h, seg=20)
    # lampu panel jingga hangat yang menyinari wajah & asap
    L_ = lampu("sorot_pjm", "AREA", 18, "#ffd8a8", (PX - 0.2, PY, PZ + 0.2), ukuran=0.9); arahkan(L_, (0.4, PY, 1.2))
    L_ = lampu("lampu_baca", "SPOT", 25, "#fff0d8", (0.0, -1.2, 2.05)); arahkan(L_, (0, -1.6, 0.9)); L_.data.spot_size = 1.0

    # ---------------- aksi per shot
    if "3d" in SET_SHOTS:
        a, b, _ = RANGE["3d"]; f = K("3d", "bau")
        lihat(jm, a + 2, yaw=0.0, pitch=0.15, dur=8)
        ekspresi(jm, f, "fokus"); lihat(jm, f + 6, yaw=-0.5, pitch=0.0, dur=10)
        lihat(kap, f + 10, yaw=0.6, pitch=0.0, dur=10); ekspresi(kap, f + 10, "khawatir")
    if "3e" in SET_SHOTS:
        a, b, _ = RANGE["3e"]
        asap = PK.asap_terus("asap_vent", (0.0, -1.7, 1.95), a, b, tiap=3, skala=0.12, naik=-4.0, lebar=3.0, lembut=True, garis_asap=False,
                             warna=("#b8b0a8", "#a8a098", "#c8c0b8"), pijar=False)
        tampak_shot(kabut("kabut_kokpit", (2.6, 2.4, 2.0), (0, -1.2, 1.1), 0.25, "#d8c8b0", anis=0.6), ["3e", "3g"])   # kabut hanya sesudah asap masuk
    if "3g" in SET_SHOTS:
        a, b, _ = RANGE["3g"]
        f0 = K("3g", "mati")
        langkah = max(10, (b - f0 - 6) // 4)
        for i in range(4):
            fm = f0 + i * langkah
            for j, e in enumerate(PJ["jarum"][i]):
                v0 = 0.82 - 0.05 * j + rr.uniform(-0.03, 0.03)
                jarum_ke(e, [(a, v0), (fm, v0 - 0.02), (fm + 12, 0.05 + 0.02 * j), (b, 0.03 + 0.02 * j)])
            kunci(PJ["out"][i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"], "default_value", [(a, 0.0), (fm + 2, 0.0), (fm + 5, 14.0)])
        ekspresi(jm, f0, "tegang"); pose(jm, f0 + 4, shR=(-1.2, 0.0, 0.2), elR=0.9, dur=10)
        L_ = lampu("alarm_merah", "POINT", 0.0, "#ff2a1a", (PX - 0.4, PY, 1.4), ukuran=0.2)
        kunci(L_.data, "energy", [(a, 0.0), (f0 + 4, 0.0)] + [(f0 + 5 + k * 8, 25.0 if k % 2 == 0 else 6.0) for k in range(max(1, (b - f0) // 8))])
    else:
        for i in range(4):
            for j, e in enumerate(PJ["jarum"][i]):
                v = 0.04 if ("3h" in SET_SHOTS or "4a" in SET_SHOTS) else 0.8
                jarum_ke(e, [(1, v)])
            PJ["out"][i].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 14.0 if ("3h" in SET_SHOTS or "4a" in SET_SHOTS) else 0.0
    if "3h" in SET_SHOTS:
        a, b, _ = RANGE["3h"]
        mik = G(box("mik_pa", (0.07, 0.05, 0.17), (0, 0, 0), mat("mik", "#5a5e66", rough=0.35, metal=0.3), bevel=0.012), 0.002)
        scn.frame_set(a); bpy.context.view_layer.update()
        seketika(kap, a, shR=(-1.9, -0.55, 0.0), elR=2.0); pegang(kap, "R", mik, dz=0.0)      # tangan + mik di samping kepala, tampak dari belakang-kanan
        ekspresi(kap, a + 4, "fokus"); lihat_seketika(kap, a, yaw=0.5, pitch=0.0)
        pose(fo, a, shL=(-0.9, 0, 0), elL=0.4, shR=(-0.9, 0, 0), elR=0.4)
        tampak_shot(mik, ["3h"])
    if "6c" in SET_SHOTS:
        a, b, _ = RANGE["6c"]
        pose(kap, a + 2, shL=(-2.4, 0.4, 0.0), elL=2.2, dur=8)       # tangan menekan headset
        lihat_seketika(kap, a, yaw=0.5, pitch=0.0); ekspresi(kap, a + 4, "fokus"); lihat(kap, a + 4, yaw=0.5, pitch=0.2, dur=8)
        for k in range(3): lihat(kap, a + 20 + k * 10, yaw=0.5, pitch=0.25 if k % 2 == 0 else 0.1, dur=5)

    # radar cuaca kosong (4a) di panel tengah bawah
    G(box("radar_bezel", (0.3, 0.03, 0.28), (0.0, -1.83, 0.86), mat("radar_bz", "#1a1a1a", rough=0.4), bevel=0.01), 0.002)
    bidang("radar_layar", 0.25, 0.25, (0.0, -1.81, 0.86), mat_gambar("radar_m", tekstur("radar_kosong.png"), emit=2.2, rough=0.3), rot=(0, 0, math.pi))
    if "4a" in SET_SHOTS:
        a, b, _ = RANGE["4a"]
        g = PK.asap_terus("abu_kaca", (0.0, -3.1, 1.5), a, b, tiap=2, skala=0.1, naik=0.6, lebar=4.0, lembut=True, garis_asap=False,
                          warna=("#7a746c", "#6a645c", "#8a847a"), pijar=False)
        # butir abu menghantam & menyapu kaca depan (pesawat melaju): garis-garis cokelat pendek meluncur ke atas di luar kaca
        mb = [mat(f"butir_abu{i}", c, rough=0.9, emit=c, strength=0.5) for i, c in enumerate(("#b8a488", "#d0bca0", "#9a8670"))]
        for k in range(70):
            x = rr.uniform(-1.0, 1.0); lama = rr.randint(5, 9); f = a + rr.randint(0, lama)
            o = rod(f"butir{k}", (0, 0, 0), (0, -0.01, 0.05), 0.004, mb[k % 3])
            keys = []
            while f < b:
                z0 = rr.uniform(0.95, 1.4)
                keys += [(f, (x + rr.uniform(-0.05, 0.05), -2.52, z0)), (f + lama - 1, (x + rr.uniform(-0.1, 0.1), -2.62, z0 + 0.9))]
                f += lama
            kunci(o, "location", keys, "LINEAR")
            tampak_shot(o, ["4a"])
        L_ = lampu("sorot_abu_luar", "AREA", 0.0, "#e0d4c0", (0, -2.7, 0.9), ukuran=2.5); arahkan(L_, (0, -4.0, 1.8))   # lampu pesawat menerangi abu di luar
        kunci(L_.data, "energy", [(a, 0.0), (a + 1, 60.0)], "CONSTANT")
        tampak_shot(kabut("kabut_luar_abu", (4.0, 2.0, 2.0), (0, -3.6, 1.4), 0.8, "#b89068", anis=0.3), ["4a"])

    # ---------------- kamera
    cam("3d", (1.15, -1.6, 1.45), (0.5, -0.55, 1.15), 26, keys_loc=[(1.0, (1.12, -1.5, 1.43))], dof=(jm["head"], 1.25), goyang=0.0015)
    cam("3e", (0.0, -0.25, 1.5), (0.0, -1.8, 1.75), 26, keys_loc=[(1.0, (0.0, -0.45, 1.5))], dof=None, goyang=0.0015)
    cam("3g", (0.8, 0.2, 1.68), (PX, PY + 0.2, PZ), 30, keys_loc=[(1.0, (0.78, 0.05, 1.66))], keys_tgt=[(1.0, (PX, PY - 0.15, PZ))],
        dof=(PJ["root"], 2.2), goyang=0.002)
    cam("3h", (0.6, -0.45, 1.85), (-0.5, -1.6, 1.25), 30, keys_loc=[(1.0, (0.52, -0.55, 1.82))], dof=(kap["head"], 4.0), goyang=0.0015)
    cam("4a", (0.0, -1.15, 1.2), (0.0, -1.83, 0.86), 35, keys_tgt=[(0.45, (0.0, -1.83, 0.86)), (0.7, (-0.3, -2.6, 1.35))], dof=None, goyang=0.0015)
    cam("6c", (0.6, -0.45, 1.85), (-0.5, -1.6, 1.25), 32, keys_loc=[(1.0, (0.52, -0.57, 1.82))], dof=(kap["head"], 4.0), goyang=0.0015)
