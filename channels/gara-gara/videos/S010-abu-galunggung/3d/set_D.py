"""Set D — kabin 747 tahun 1982, malam (3f D-jendela, 3i). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

3f  "Mesinnya berpendar dari dalam": dari kursi jendela — bingkai jendela & tirai di depan lensa, tangan penumpang di kaca;
    di luar, mesin 2 & 1 bercahaya jingga dari dalam corong, kilatan St. Elmo biru-ungu di bibirnya, abu tipis melintas.
    (Pesawat luar dibangun jauh dari kabin: di sekitar LUAR, terpisah dari kabin di titik asal.)
3i  "Katanya, kita punya sedikit masalah. Keempat mesin mati.": kabin redup berkabut; penumpang mendongak ke pengeras suara;
    masker oksigen jatuh & berayun; ibu memegang tangan anak; pramugari berjalan tenang. Tanpa dengung mesin.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pesawat as PS
import kabin as KB
import b747 as BJ

SELESAI = dict(bloom_kuat=0.55, bloom_ambang=0.9, vinyet=0.45, hangat=0.0, hidup=0.3)
LUAR = Vector((0.0, 40000.0, 0.0))     # pusat pesawat luar (3f)


def _luar():
    """747 + lautan awan + abu di sekitar LUAR, untuk pemandangan jendela 3f."""
    a, b, _ = RANGE["3f"]
    E = BJ.pesawat747("ba_luar", tuple(LUAR), 0.0, s=1.0, jendela_nyala=2.2)
    for i in range(4):
        BJ.elmo_ke(E, i, [(a, 0.6), (a + 20, 1.0), (b, 1.0)])
        BJ.pijar_ke(E, i, [(a, 0.6), (a + 20, 1.1), (b, 1.2)])
        BJ.putar_kipas(E, i, a, b, 900, 820)
    awan = BJ.awan_volume("awan_luar", tuple(LUAR + Vector((0, 0, -1500))), (8000, 8000, 500), kepadatan=0.05, warna="#c4d2f4", skala=1.6,
                          ambang=0.5, tajam=6.0, emisi="#4a62a8", emisi_kuat=0.12)
    BJ.awan_volume("abu_luar", tuple(LUAR + Vector((0, 10, -10))), (300, 300, 120), kepadatan=0.006, warna="#c8a07a", skala=12.0, ambang=0.42, tajam=4.0, seed=2.0)
    g = BJ.abu_lewat("abu_3f", tuple(LUAR + Vector((4, 10, -2))), (20, 14, 8), a, b, arah=(-1, 0.1, 0), kecepatan=70, n=300, seed=33)
    sphere("bulan_cakram_d", 60, tuple(LUAR + Vector((3200, 3800, 1900))), mat("bulan_m", "#000000", emit="#e8eeff", strength=6), seg=24)
    matahari("bulan_d", 4.0, "#b8c8ff", (math.radians(55), 0, math.radians(140)), sudut=0.02)
    matahari("rim_d", 2.5, "#9fb4ff", (math.radians(-60), 0, math.radians(20)))
    isi = lampu("pantul_awan_d", "AREA", 60000, "#6a86d0", tuple(LUAR + Vector((0, 0, -120))), ukuran=200); arahkan(isi, tuple(LUAR))
    # dinding kabin + bingkai jendela di depan lensa (kursi jendela kiri, x −3)
    cx, cy, cz = LUAR.x + 13.0, LUAR.y + 3.35, LUAR.z + 0.3
    tgt = LUAR + Vector((6.0, 13.5, -3.0))
    # rangka jendela menghadap arah pandang (sumbu −Z lokal = ke mesin), 0,3 m di depan lensa
    rig = empty("jendela_rig", (cx + 0.02, cy - 0.06, cz + 0.02)); arahkan(rig, tuple(tgt))
    dind = mat("dinding_kabin_d", "#d8cfc0", rough=0.7)
    w, h, zz = 0.30, 0.42, -0.3
    for nm, sz, off in (("atas", (1.4, 0.7, 0.04), (0, h / 2 + 0.35, zz)), ("bawah", (1.4, 0.7, 0.04), (0, -h / 2 - 0.35, zz)),
                        ("kiri", (0.55, 0.5, 0.04), (-w / 2 - 0.275, 0, zz)), ("kanan", (0.55, 0.5, 0.04), (w / 2 + 0.275, 0, zz))):
        G(box("jd_" + nm, sz, off, dind, parent=rig, bevel=0.0), 0.004)
    torus("jd_bingkai", 0.24, 0.035, (0, 0, zz + 0.02), mat("bingkai_jd", "#efe8dc", rough=0.5), parent=rig, seg=32).scale = (0.75, 1.0, 1)
    G(box("jd_tirai", (0.32, 0.16, 0.02), (0, 0.16, zz + 0.01), mat("tirai_jd", "#c8bca8", rough=0.8), parent=rig, bevel=0.01), 0.002)
    kulit = mat("kulit_tangan_d", "#c99a76", rough=0.55)
    th = empty("tangan_d", (-0.11, -0.1, zz + 0.03), rig)
    sphere("telapak_d", 0.05, (0, 0, 0), kulit, scale=(1, 1.2, 0.5), parent=th, seg=16)
    for k in range(4):
        sphere(f"jari_d{k}", 0.016, (-0.035 + k * 0.023, 0.065 + (0.008 if k in (1, 2) else 0), 0), kulit, scale=(1, 2.0, 1), parent=th, seg=10)
    cyl("lengan_d", 0.045, 0.4, (-0.05, -0.25, 0.1), mat("lengan_baju_d", "#4a6a8a", rough=0.7), rot=(1.2, 0, 0.2), parent=th, seg=14)
    L_ = lampu("baca_3f", "SPOT", 40, "#ffd9a0", (cx + 0.3, cy - 0.5, cz + 0.6), ukuran=0.03); arahkan(L_, (cx, cy, cz))
    cam("3f", (cx + 0.02, cy - 0.06, cz + 0.02), tuple(tgt), 30, keys_loc=[(1.0, (cx + 0.02, cy + 0.02, cz + 0.02))],
        dof=(E["mesin"][1]["bibir"], 2.8), goyang=0.002)


def masker(nama, loc, f_jatuh, rr):
    """Masker oksigen kuning + selang, jatuh dari kotak di bawah bagasi lalu berayun."""
    e = empty(nama, loc)
    m = mat("masker_m", "#f2c230", rough=0.5)
    cyl(nama + "_cup", 0.05, 0.06, (0, 0, -0.38), m, parent=e, seg=16)
    sphere(nama + "_tali", 0.045, (0, 0, -0.35), mat("tali_masker", "#e8e8e0", rough=0.7), scale=(1.1, 1.1, 0.3), parent=e, seg=12)
    rod(nama + "_selang", (0, 0, 0), (0, 0, -0.35), 0.006, mat("selang_m", "#dfe8ee", rough=0.3), parent=e)
    e.scale = (1, 1, 0.001); e.keyframe_insert("scale", frame=1); e.keyframe_insert("scale", frame=f_jatuh)
    e.scale = (1, 1, 1.12); e.keyframe_insert("scale", frame=f_jatuh + 4)
    e.scale = (1, 1, 1.0); e.keyframe_insert("scale", frame=f_jatuh + 9)
    ayun(e, "rotation_euler", (rr.uniform(0.12, 0.22), rr.uniform(0.04, 0.1), 0), rr.uniform(26, 40), f_jatuh + 4, U.END, fase=rr.random())
    return e


def bangun():
    rr = random.Random(71)
    scn.eevee.volumetric_tile_size = "2"; scn.eevee.volumetric_samples = 96; scn.eevee.volumetric_end = 9000
    OBJ = KB.bangun("lama", baris=6, isi=0.75, langit="#0e1838", kuat_langit=0.3, terang=0.35, lampu_baca=0.5, kokpit=False,
                    dunia=("#1a2448", "#101a38", "#060a1a", 0.4), seed=82)
    if "3i" in SET_SHOTS:
        a, b, _ = RANGE["3i"]
        f_pa = K("3i", "Katanya"); f_jatuh = K("3i", "masalah")
        kabut("kabut_kabin", (3.6, 7.0, 2.2), (0, 5.0, 1.1), 0.18, "#d8c8b0", anis=0.6)
        # pengeras suara di plafon lorong (berkedip kecil saat bicara)
        for k, y in enumerate((2.3, 4.6, 6.9)):
            G(cyl(f"speaker{k}", 0.09, 0.03, (0, y, 2.18), mat("speaker", "#c8c4bc", rough=0.6), seg=20), 0.002)
        # penumpang mendongak ke pengeras suara, satu-dua menoleh ke jendela
        for (bb, i, P_) in OBJ["penumpang"]:
            f = f_pa + rr.randint(2, 14)
            lihat(P_, f, yaw=rr.uniform(-0.3, 0.3), pitch=rr.uniform(0.3, 0.5), dur=10)
            if rr.random() < 0.35: ekspresi(P_, f + 4, rr.choice(["khawatir", "takut", "kaget"]))
        # masker oksigen di atas tiap kelompok kursi
        for bb, row in OBJ["kursi"].items():
            for i, kr in enumerate(row):
                if kr is None: continue
                masker(f"msk{bb}{i}", (kr.location.x, kr.location.y - 0.15, 1.78), f_jatuh + rr.randint(0, 8), rr)
        # ibu memegang tangan anak (baris 2, kursi kanan lorong)
        anak = PS.penumpang("AnakKabin", OBJ["kursi"][2][4], kulit="#d8a888", baju="#f2c14e", celana="#3a5a8a", tinggi=0.68)
        lihat(anak, f_pa + 6, yaw=0.5, pitch=0.2, dur=10); ekspresi(anak, f_pa + 8, "takut")
        # pramugari berjalan tenang sepanjang lorong (mendekati kamera)
        pr = PS.pramugari("PramKabin", (0.0, 1.4, 0), math.pi, warna="#1f3354", kulit="#e0b896", rambut="#6a3a20")
        jalan(pr, a + 4, b, (0.0, 1.4, 0), (0.0, 3.2, 0), langkah=10, rotz=math.pi)
        ekspresi(pr, a + 10, "fokus")
        L_ = lampu("darurat_lorong", "AREA", 20, "#ffe0a0", (0, 4.0, 2.1), ukuran=1.5); arahkan(L_, (0, 4.0, 0))
        cam("3i", (0.15, 6.4, 1.6), (0.0, 1.8, 1.25), 32, keys_loc=[(1.0, (0.15, 7.2, 1.62))], dof=(pr["head"], 4.0), goyang=0.0015)
    if "3f" in SET_SHOTS:
        _luar()
