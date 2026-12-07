"""Bangun kabin + sekat + kokpit satu era (dipakai set A, B, C). Lihat pesawat.py untuk sumbu & ukuran."""
import math, random
import bpy
from umum import *
import umum as U
import pesawat as PS


def bangun(era="kini", baris=9, isi=0.6, langit="#d6e8f8", kuat_langit=2.4, kokpit=True, seed=3, penumpang_maks=99,
           dunia=("#f2f5f8", "#bcd6ee", "#6f9cd0", 0.8), terang=1.0, lampu_baca=0.25, jendela_kosong=False):
    acak = random.Random(seed)
    M = PS.mats(era)
    OBJ = {"era": era}
    Langit(*dunia)
    y1 = 2.7 + baris * 0.78 + 0.6
    PS.lantai("lantai_kabin", 0.0, y1, M["karpet"])
    G(PS._cangkang("cangkang", -0.1, y1, M["dinding"]), 0.0)
    box("dinding_belakang", (4.4, 0.1, 2.8), (0, y1, 1.2), M["dinding"], bevel=0)
    PS.bagasi("bin", 1.6, y1, M["bin"])
    OBJ["lampu_plafon"] = PS.plafon_lampu("plafon", 0.3, y1, kuat=(2.0 if era != "lama" else 1.2) * terang, energi=40 * terang)
    # jendela tiap baris + cahaya siang masuk dari sisi
    for k in range(baris + 2):
        y = 2.55 + k * 0.78
        for sx in (-1, 1):
            PS.jendela(f"jdl{sx}_{k}", sx, y, langit=langit, kuat=kuat_langit, tirai=(0.6 if acak.random() < 0.2 else 0.0))
    for y in range(3, int(y1), 2):
        for sx in (-1, 1):
            L = lampu(f"siang{sx}_{y}", "AREA", 70, langit, (sx * 1.75, y, 1.15), ukuran=0.7); arahkan(L, (-sx * 0.5, y, 0.7))
    # sambungan panel dinding di antara jendela + tanda sabuk menyala di bawah bagasi
    garis = mat("sambungan", "#b9bec4", rough=0.6)
    for k in range(baris + 3):
        y = 2.16 + k * 0.78
        for sx in (-1, 1):
            x = PS.titik_dinding(sx, 1.05) - sx * 0.02
            box(f"samb{sx}_{k}", (0.012, 0.012, 0.9), (x, y, 1.05), garis, rot=(0, sx * -0.28, 0), bevel=0)
        for sx in (-1, 1):
            box(f"tanda{sx}_{k}", (0.12, 0.04, 0.02), (sx * 1.05, y + 0.39, 1.53), mat("tanda_sabuk", "#2a2e33", emit="#ffd27a", strength=1.5), bevel=0.004)
    # lampu jalur darurat di lantai tepi lorong (titik putih redup) + rel karpet
    jalur = mat("jalur_darurat", "#202326", emit="#e8f0ff", strength=0.6)
    for k in range(int((y1 - 1.6) / 0.39)):
        for sx in (-1, 1):
            box(f"jalur{sx}_{k}", (0.025, 0.06, 0.008), (sx * 0.37, 1.7 + k * 0.39, 0.005), jalur, bevel=0.002)
    for sx in (-1, 1):
        box(f"rel_kursi{sx}", (0.03, y1 - 1.8, 0.006), (sx * 0.9, 1.6 + (y1 - 1.8) / 2, 0.004), mat("rel_kursi", "#8a9096", metal=0.7, rough=0.35), bevel=0)
    # kursi + penumpang
    OBJ["kursi"] = {}
    OBJ["penumpang"] = []
    n_p = 0
    for b in range(baris):
        y = 2.7 + b * 0.78
        row = PS.baris_kursi(f"k{b + 1}", y, M["kursi"], layar=(era == "kini"))
        OBJ["kursi"][b + 1] = row
        for i, kr in enumerate(row):
            if kr is None or n_p >= penumpang_maks: continue
            if jendela_kosong and i in (0, 5): continue
            if i not in (0, 3) and any(bb == b + 1 and ii == i - 1 for bb, ii, _ in OBJ["penumpang"]): continue   # badan kartun lebar: kursi sebelah dibiarkan kosong
            if acak.random() < isi:
                P_ = PS.penumpang(f"pn{b + 1}{i}", kr)
                OBJ["penumpang"].append((b + 1, i, P_)); n_p += 1
                if acak.random() < lampu_baca:   # lampu baca hangat di atas penumpang ini
                    xk = kr.location.x
                    lb = lampu(f"baca{b}{i}", "SPOT", 18, "#ffd9a0", (xk * 0.92, y - 0.15, 1.55), ukuran=0.03)
                    lb.data.spot_size = 0.6; lb.data.spot_blend = 0.5; arahkan(lb, (xk, y - 0.1, 0.6))
                # kegiatan kecil tak serempak: menoleh, menunduk membaca
                f = acak.randint(5, 60)
                while f < U.END - 30:
                    lihat(P_, f, yaw=acak.uniform(-0.6, 0.6), pitch=acak.uniform(-0.35, 0.1), dur=12)
                    f += acak.randint(70, 200)
    # depan: dapur, toilet, pintu L1, sekat & pintu kokpit
    OBJ["dapur"] = PS.dapur("dapur", era=era)
    PS.toilet_depan("toilet")
    PS.pintu_l1("pintu_l1")
    OBJ["sekat"] = PS.sekat_kokpit("sekat", era=era)
    box("plafon_depan", (4.0, 2.0, 0.06), (0, 1.0, 2.35), M["plafon"], bevel=0)
    L = lampu("depan_hangat", "AREA", 35, "#fff0dc", (0, 0.9, 2.1), ukuran=1.0); arahkan(L, (0, 0.9, 0))
    if kokpit:
        OBJ["kokpit"] = PS.kokpit("kokpit", era="lama" if era == "lama" else ("2015" if era == "2015" else "kini"))
    return OBJ


def _z_pada(e, f):
    """Nilai rotasi-z engsel MENURUT KURVA di frame f (bukan nilai properti terakhir yang ditulis shot lain)."""
    ad = e.animation_data
    if ad and ad.action:
        for fc in ad.action.fcurves:
            if fc.data_path == "rotation_euler" and fc.array_index == 2: return fc.evaluate(f)
    return e.rotation_euler.z


def buka_pintu(OBJ, f, dur=12, sudut=-1.55):
    e = OBJ["sekat"]["engsel"]
    kunci(e, "rotation_euler", [(f, (0, 0, _z_pada(e, f))), (f + dur, (0, 0, sudut))])


def tutup_pintu(OBJ, f, dur=14):
    e = OBJ["sekat"]["engsel"]
    e.rotation_euler = (0, 0, _z_pada(e, f))                # tanpa ini kunci f memakai nilai basi (0) → pintu melompat tertutup (v2 QA 5c)
    e.keyframe_insert("rotation_euler", frame=f)
    U.atur_interp(e, "rotation_euler", [f], "BEZIER")      # kunci sisipan mewarisi CONSTANT dari reset awal shot → pintu melompat (v2 QA 5c)
    kunci(e, "rotation_euler", [(f + dur, (0, 0, 0))])
