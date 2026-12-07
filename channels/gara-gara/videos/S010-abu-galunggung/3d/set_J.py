"""Set J — hanggar perawatan, 1982 (5c). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

5c  "Sejak itu dunia tahu, abu bisa menyebabkan kecelakaan besar": mesin jet dilepas di dudukan; teknisi mengangkat bilah turbin
    berkerak kelabu-kaca ke bawah lampu sorot kerja; rekannya mengusap kaca kokpit 747 yang bergores di latar; rantai kerekan buram di depan lensa.
Lantai z 0, mesin di dudukan di titik asal (sumbu X), hidung 747 di belakang (+Y).
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import b747 as BJ
import pesawat as PS
import set_G as SG

SELESAI = dict(bloom_kuat=0.5, bloom_ambang=0.95, vinyet=0.42, hangat=0.05, hidup=0.3)


def bangun():
    rr = random.Random(101)
    a, b, _ = RANGE["5c"]
    Langit("#3a3e48", "#2a2e3a", "#181a22", 1.0)
    # lantai beton bergaris kuning, dinding seng, rangka atap
    box("lantai", (80, 80, 0.1), (0, 0, -0.05), mat_foto("beton_hanggar", "Concrete034", 0.3, tint="#8a8a86", tint_kuat=0.4, kotor=0.4), bevel=0)
    for k in range(6):
        box(f"garis_k{k}", (0.2, 40, 0.01), (-12 + k * 5, 0, 0.005), mat("garis_kuning_h", "#e8c030", rough=0.6), bevel=0)
    seng = mat_foto("seng_hanggar", "CorrugatedSteel005", 0.5, tint="#8a9098", tint_kuat=0.4, kotor=0.3, metal=0.5)
    box("dinding_b", (80, 0.2, 20), (0, 30, 10), seng, bevel=0); box("dinding_k", (0.2, 80, 20), (-25, 0, 10), seng, bevel=0)
    rangka = mat("rangka_atap", "#4a4e56", metal=0.6, rough=0.4)
    for k in range(10):
        G(box(f"balok{k}", (80, 0.4, 0.8), (0, -20 + k * 5, 18), rangka, bevel=0.02), 0.01)
    # hidung 747 di latar (badan masuk ke hanggar dari +Y), kaca kokpit bergores
    E = BJ.pesawat747("hgr", (8, 40, 0), -math.pi / 2, s=1.0)
    E["root"].location.z = 5.5
    for o in bpy.data.objects:
        if o.name.startswith("hgr_kk"):
            o.data.materials[0] = mat("kaca_gores", "#8a8a86", rough=0.65)
    # mesin di dudukan: badan mesin (potongan set G tanpa separuh cangkang tertutup) diskalakan
    m_root = empty("mesin_root", (0, 0, 1.9))
    SG.kulit_setengah("hg_nasel", [(-3.4, 1.5), (-3.2, 1.62), (-2.6, 1.66), (-1.0, 1.6), (1.0, 1.45), (2.6, 1.2), (3.3, 1.0)],
                      mat("logam_mesin_h", "#9aa2ac", metal=0.85, rough=0.35), mat("tepi_h", "#8a8e94", metal=0.6, rough=0.4)).parent = m_root
    tm = mat("turbin_kerak", "#7a7268", metal=0.3, rough=0.25)
    for k in range(3):
        SG.tingkat(f"hg_turb{k}", 1.45 + k * 0.32, 0.3, 0.72, 30, tm, chord=0.12, puntir=-0.6, tebal=0.016).parent = m_root
    for k in range(6):
        SG.tingkat(f"hg_komp{k}", -2.1 + k * 0.25, 0.25, 0.62, 26, mat("komp_h", "#b8c0c8", metal=0.85, rough=0.3), chord=0.08, puntir=0.55).parent = m_root
    kaki = mat("dudukan", "#c8a030", rough=0.5)
    for x in (-2.2, 2.0):
        for sy in (-1, 1):
            rod(f"dudukan{x}{sy}", (x, sy * 1.0, 0), (x, sy * 0.4, 1.2), 0.08, kaki)
        G(box(f"dudukan_b{x}", (0.3, 2.4, 0.2), (x, 0, 0.1), kaki, bevel=0.03), 0.004)
    # kerekan + rantai di depan lensa
    rod("kerek_tiang", (-4.5, -2.5, 0), (-4.5, -2.5, 6), 0.12, kaki)
    rod("kerek_lengan", (-4.5, -2.5, 6), (-1.5, -3.5, 6), 0.1, kaki)
    for k in range(18):
        torus(f"rantai{k}", 0.04, 0.012, (-1.5, -3.5, 5.8 - k * 0.1), mat("rantai_m", "#5a5e64", metal=0.8, rough=0.4),
              rot=(0, (k % 2) * math.pi / 2, 0), seg=10)
    # teknisi: mengangkat bilah turbin berkerak ke lampu sorot
    tk = T("Teknisi", (0.6, -1.9, 0), 0.25, kulit="#d8a888", baju="#2a5a8a", celana="#2a5a8a", gaya_rambut="short", kumis="#3a2a20")
    bilah = empty("bilah_angkat", (0, 0, 0))
    G(box("bilah_b", (0.12, 0.03, 0.42), (0, 0, 0), mat("turbin_m2", "#b8925a", metal=0.85, rough=0.3), rot=(0, 0, 0.3), parent=bilah, bevel=0.01), 0.002)
    for k in range(22):
        o = SG.serpihan(f"kerak_b{k}", (rr.uniform(-0.05, 0.05), rr.uniform(-0.03, 0.03), rr.uniform(-0.18, 0.2)), rr.uniform(0.015, 0.03),
                        mat("kerak_kaca2", "#9a948a", rough=0.12), 400 + k)
        o.parent = bilah
    bilah.scale = (2.4, 2.4, 2.4)
    scn.frame_set(a); bpy.context.view_layer.update()
    seketika(tk, a, shR=(-1.2, 0.0, 0.2), elR=0.8)
    pegang(tk, "R", bilah, dz=0.0)
    pose(tk, a + 10, shR=(-1.9, 0.0, 0.35), elR=1.1, dur=18)          # mengangkat ke arah lampu
    lihat(tk, a + 12, pitch=0.4, dur=12); ekspresi(tk, a + 16, "terpana")
    # rekan teknisi di tangga, mengusap kaca kokpit (latar)
    rk = T("Rekan", (8.0, 17.6, 7.6), math.pi, kulit="#a8754f", baju="#2a5a8a", celana="#2a5a8a", gaya_rambut="short")
    G(box("platform", (3, 2, 0.15), (8.0, 17.6, 7.5), kaki, bevel=0.02), 0.004)
    for sx in (-1, 1): rod(f"platform_k{sx}", (8.0 + sx * 1.3, 17.6, 0), (8.0 + sx * 1.3, 17.6, 7.5), 0.06, kaki)
    seketika(rk, a, shR=(-1.8, 0.2, 0.0), elR=0.6)
    for k in range(4):
        pose(rk, a + 6 + k * 14, shR=(-1.8, 0.5 if k % 2 else -0.1, 0.0), elR=0.6, dur=10)
    # cahaya: lampu sorot kerja + lampu atap hangat
    so = lampu("sorot_kerja", "SPOT", 9000, "#ffe8c0", (-1.0, -3.0, 4.5), ukuran=0.1); arahkan(so, (0.6, -1.6, 2.4)); so.data.spot_size = 0.7
    G(cyl("sorot_rumah", 0.25, 0.4, (-1.0, -3.0, 4.6), mat("lampu_rumah", "#2a2a2e", rough=0.4), rot=(0.6, 0, 0), seg=16), 0.003)
    for k in range(4):
        L_ = lampu(f"atap{k}", "AREA", 6000, "#ffd9a0", (-10 + k * 7, 5, 17), ukuran=3.0); arahkan(L_, (-10 + k * 7, 5, 0))
    L_ = lampu("sorot_hidung", "SPOT", 6000, "#ffe8c0", (2, 10, 14), ukuran=0.2); arahkan(L_, (8, 19, 9))
    L_ = lampu("isi_depan", "AREA", 400, "#bcd0ff", (3.5, -8, 2.5), ukuran=3.0); arahkan(L_, (0.6, -1.9, 1.5))
    L_ = lampu("dalam_mesin", "POINT", 300, "#ffd0a0", (0, 0.6, 1.9), ukuran=0.5)
    cam("5c", (1.9, -4.6, 1.2), (0.6, -1.6, 1.9), 30, keys_loc=[(1.0, (1.7, -4.0, 1.3))], dof=(bilah, 2.0), goyang=0.0015)
