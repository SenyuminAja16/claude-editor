"""Set M — pos pengamatan gunung api (PVMBG), siang 2026 (7b). Kejadian ditunjukkan langsung (pemilik 2026-11-22):

7b  "PVMBG mengirim peringatan untuk penerbangan": petugas di meja pos; seismograf drum menggores garis besar; di layar komputer
    pesan VONA kode MERAH; ia menekan KIRIM. Di jendela besar di belakang layar, gunung meletus mengepulkan abu kelabu.
Ruang di sekitar titik asal, jendela besar di y = −3 menghadap gunung (gunung di y −2600). Tanpa logo instansi.
"""
import math, random
import bpy
from mathutils import Vector
from umum import *
import umum as U
import pustaka as PK
import b747 as BJ
import set_F as SF

SELESAI = dict(bloom_kuat=0.45, bloom_ambang=1.0, vinyet=0.38, hangat=0.0, hidup=0.3)


def bangun():
    rr = random.Random(61)
    Langit("#cfe6ff", "#7ab0f0", "#2a68d0", 1.5)
    matahari("matahari", 4.0, "#fff2dc", (math.radians(50), 0, math.radians(200)))
    # ---------------- luar: gunung meletus + lereng hijau
    g = SF.gunung_api("gunung"); g.location = (-1000, -3200, -40); g.scale = (0.8, 0.8, 0.8)
    box("lereng_depan", (4000, 3000, 0.2), (0, -1500, -1.2), mat("rumput_lereng", "#5a9a3a", rough=0.9), bevel=0)
    a7, b7, _ = RANGE["7b"]
    BJ.kolom_gumpal("kolom_7b", (-1000, -3200, 680), 1500, 140, 480, a7, b7, n=170, seed=9,
                    warna=("#8e8a84", "#a8a29a", "#7a7670", "#bcb6ae"))
    for k in range(40):
        LR_x = rr.uniform(-500, 300); LR_y = rr.uniform(-60, -400)
        cyl(f"pohon_b{k}", 0.4, 6, (LR_x, LR_y, 2), mat("batang", "#5a4030", rough=0.8), seg=8)
        sphere(f"pohon_d{k}", rr.uniform(3, 5), (LR_x, LR_y, 7), mat("daun_lereng", "#3a7a2a", rough=0.8), scale=(1, 1, 0.8), seg=12)
    # ---------------- ruang: lantai, dinding belakang & samping, dinding depan berjendela lebar
    dind = mat_foto("dinding_pos", "Plaster007", 1.0, tint="#e8e4d8", tint_kuat=0.5, kotor=0.2)
    box("lantai", (8, 7, 0.1), (0, 0, -0.05), PK.mat_ubin("ubin_pos", "#c8c0b0", "#bcb4a4", "#a89c8c", ukuran=0.4, rough=0.4), bevel=0)
    box("plafon", (8, 7, 0.1), (0, 0, 3.0), mat("plafon_pos", "#f0ece4", rough=0.8), bevel=0)
    G(box("dinding_bl", (8, 0.15, 3), (0, 3.5, 1.5), dind, bevel=0), 0.004)
    for sx in (-1, 1): G(box(f"dinding_s{sx}", (0.15, 7, 3), (sx * 4, 0, 1.5), dind, bevel=0), 0.004)
    G(box("dinding_dpn_bawah", (8, 0.2, 0.9), (0, -3.5, 0.45), dind, bevel=0), 0.004)
    G(box("dinding_dpn_atas", (8, 0.2, 0.4), (0, -3.5, 2.8), dind, bevel=0), 0.004)
    kusen = mat("kusen_alu", "#6a7078", metal=0.6, rough=0.35)
    for x in (-4, -2, 0, 2, 4):
        G(box(f"kusen{x}", (0.08, 0.15, 1.7), (x, -3.5, 1.75), kusen, bevel=0.01), 0.003)
    box("kaca_pos", (8, 0.02, 1.7), (0, -3.5, 1.75), mat_alpha("kaca_pos", "#dfeef8", 0.08), bevel=0)
    # meja panjang di bawah jendela + layar + seismograf + teropong
    kayu = mat("meja_pos", "#8a6a4a", rough=0.5)
    G(box("meja", (5.0, 0.9, 0.06), (0, -2.7, 0.76), kayu, bevel=0.01), 0.004)
    for sx in (-2.3, 2.3): G(box(f"kaki_meja{sx}", (0.06, 0.8, 0.74), (sx, -2.7, 0.37), kayu, bevel=0.005), 0.003)
    # monitor (layar VONA)
    mon = empty("monitor", (0.45, -2.85, 0.79)); mon.rotation_euler = (0, 0, 0.35)
    G(box("mon_kaki", (0.25, 0.18, 0.02), (0, 0, 0.01), mat("mon_hitam", "#1a1a1c", rough=0.4), parent=mon, bevel=0.005), 0.002)
    G(box("mon_tiang", (0.05, 0.04, 0.25), (0, 0.02, 0.13), mat("mon_hitam", "#1a1a1c", rough=0.4), parent=mon, bevel=0.005), 0.002)
    G(box("mon_bodi", (0.72, 0.04, 0.46), (0, 0.0, 0.5), mat("mon_hitam", "#1a1a1c", rough=0.4), parent=mon, bevel=0.01), 0.002)
    bidang("mon_layar", 0.68, 0.43, (0, 0.022, 0.5), mat_gambar("vona_m", tekstur("vona.png"), emit=1.5, rough=0.3), rot=(0, 0, math.pi), parent=mon)
    G(box("keyboard", (0.45, 0.15, 0.02), (0.25, -2.45, 0.8), mat("kb", "#2a2a2e", rough=0.5), rot=(0, 0, 0.35), bevel=0.005), 0.002)
    mouse = G(box("mouse", (0.06, 0.1, 0.03), (0.6, -2.4, 0.8), mat("kb", "#2a2a2e", rough=0.5), bevel=0.012), 0.002)
    # seismograf drum (kertas bergaris berputar pelan, jarum pena bergetar)
    sz = empty("seismo", (-0.9, -2.75, 0.79))
    G(box("seismo_dasar", (0.7, 0.35, 0.08), (0, 0, 0.04), mat("seismo_m", "#3a4a5a", metal=0.4, rough=0.4), parent=sz, bevel=0.01), 0.002)
    drum = empty("drum", (0, 0, 0.25), sz)
    m_kertas = mat_gambar("kertas_seismo", tekstur("seismograf.png"), rough=0.8)
    cyl("drum_kertas", 0.13, 0.6, (0, 0, 0), m_kertas, rot=(0, math.pi / 2, 0), parent=drum, seg=40)
    kunci(drum, "rotation_euler", [(a7, (0, 0, 0)), (b7, (-1.2, 0, 0))], interp="LINEAR")
    pena = empty("pena", (0.0, -0.18, 0.3), sz)
    rod("pena_lengan", (0, 0.0, 0.0), (0, 0.06, -0.05), 0.004, mat("pena_m", "#c0c4c8", metal=0.8), parent=pena)
    for f in range(a7, b7, 2):
        pena.location.x = rr.uniform(-0.06, 0.06) * (1.0 if f > a7 + 20 else 0.3); pena.keyframe_insert("location", index=0, frame=f)
    G(box("buku_log", (0.3, 0.22, 0.02), (-0.3, -2.45, 0.8), mat("buku_log", "#2a4a8a", rough=0.7), rot=(0, 0, -0.2), bevel=0.004), 0.002)
    for k in range(2):
        cyl(f"teropong{k}", 0.05, 0.22, (1.6 + k * 0.12, -2.85, 0.9), mat("teropong", "#1a1a1c", rough=0.4), rot=(math.pi / 2, 0, 0), seg=16)
    G(box("radio_pos", (0.32, 0.2, 0.18), (-1.8, -2.8, 0.88), mat("radio_m", "#3a4a3a", rough=0.5), bevel=0.02), 0.002)
    # kursi + petugas (kemeja + rompi lapangan oranye, tanpa tulisan)
    kursi_m = mat("kursi_kantor", "#2a2e34", rough=0.6)
    G(box("kursi_d", (0.5, 0.5, 0.08), (0.2, -1.8, 0.2), kursi_m, bevel=0.03), 0.004)
    G(box("kursi_s", (0.48, 0.08, 0.6), (0.2, -1.45, 0.6), kursi_m, rot=(-0.1, 0, 0), bevel=0.03), 0.004)
    cyl("kursi_t", 0.04, 0.16, (0.2, -1.8, 0.08), mat("kursi_tiang", "#8a8e94", metal=0.7, rough=0.3), seg=12)
    import pesawat as PS
    pt = T("Petugas", (0.2, -1.88, 0), 0.0, kulit="#a8754f", baju="#e8e4dc", celana="#2a3040", gaya_rambut="short", kumis="#2a2018")
    PS.duduk(pt, 1)
    rompi = mat("rompi", "#e8762a", rough=0.7)
    sp = pt["spine"]
    for sx in (-1, 1):
        G(box(f"rompi{sx}", (0.17, 0.42, 0.42), (sx * 0.12, 0.0, 0.28), rompi, parent=sp, bevel=0.06), 0.004)
    for sx in (-1, 1):
        box(f"rompi_strip{sx}", (0.172, 0.425, 0.03), (sx * 0.12, 0.0, 0.2), mat("strip_reflek", "#e8e8e0", metal=0.3, rough=0.2), parent=sp, bevel=0)
    lihat_seketika(pt, 1, yaw=-0.3, pitch=0.05)
    f_kirim = K("7b", "peringatan")
    ekspresi(pt, a7 + 2, "fokus")
    pose(pt, a7 + 4, shR=(-0.9, 0.0, 0.2), elR=0.9, dur=10)
    lihat(pt, a7 + 8, yaw=0.15, pitch=-0.1, dur=10)                       # lirik ke gunung
    lihat(pt, f_kirim - 6, yaw=-0.35, pitch=0.05, dur=8)                  # kembali ke layar
    pose(pt, f_kirim, shR=(-1.0, 0.0, 0.25), elR=0.75, dur=4)             # klik KIRIM
    # cahaya: matahari masuk lewat jendela + isi dari plafon
    L_ = lampu("isi_plafon", "AREA", 250, "#fff4e4", (0, -1.0, 2.9), ukuran=3.0); arahkan(L_, (0, -1.0, 0))
    L_ = lampu("jendela_isi", "AREA", 900, "#dfeeff", (0, -3.8, 1.8), ukuran=6.0); arahkan(L_, (0, 0, 1.0))

    # ---------------- kamera: dari belakang bahu kanan petugas → layar VONA, gunung meletus di jendela
    cam("7b", (1.0, -0.75, 1.45), (0.25, -3.2, 1.25), 32, keys_loc=[(1.0, (0.9, -1.05, 1.42))], keys_tgt=[(1.0, (0.35, -3.2, 1.3))],
        dof=(mon, 2.2), goyang=0.0015)
