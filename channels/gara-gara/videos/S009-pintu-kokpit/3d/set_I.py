"""Set I — apron senja (4c): deretan pesawat maskapai fiktif (warna ekor beda), garbarata, menara jauh, satu pesawat mundur.
Lampu navigasi berkedip, kerucut lalu lintas di depan (lapisan depan)."""
import math, random
import bpy
from umum import *
import umum as U
import luar as LR

SELESAI = dict(bloom_kuat=0.6, bloom_ambang=0.8, vinyet=0.45, hangat=0.12)


def bangun():
    Langit("#ffb070", "#e8806a", "#3a3a6a", 1.0)
    box("apron", (400, 400, 0.1), (0, 0, -0.05), mat_foto("aspal", "Asphalt031", 6.0, tint="#6a6a70", tint_kuat=0.3), bevel=0)
    garis = mat("garis_kuning", "#e8c040", rough=0.6)
    for k in range(5): box(f"garis{k}", (0.3, 60, 0.02), (-20 + k * 22, 0, 0.01), garis, bevel=0)
    ekor = ("#c8402a", "#2a6ac8", "#2aa86a", "#e8a020", "#7a3ac8")
    psw = []
    for k, c in enumerate(ekor):
        p = LR.pesawat(f"p{k}", (-55 + k * 30, -18 - (k % 2) * 3, 3.2), math.pi / 2 + 0.02 * k, ekor=c); psw.append(p)
    gedung = box("terminal", (200, 14, 12), (0, 34, 6), mat("terminal", "#5a6070", rough=0.6), bevel=0)
    for k in range(40): box(f"kt{k}", (3.5, 0.1, 1.2), (-95 + k * 5, 26.9, 7), mat("kaca_terminal", "#000000", emit="#ffd8a0", strength=2.5), bevel=0)
    m = box("menara", (3, 3, 40), (60, -120, 20), mat("menara", "#6a6a78"), bevel=0); box("menara_kepala", (8, 8, 4), (60, -120, 42), mat("menara_k", "#3a4a5a", emit="#a0c0ff", strength=1.0), bevel=0.2)
    a, b, _ = RANGE["4c"]
    kunci(psw[2], "location", [(a, psw[2].location.copy()), (b, (psw[2].location.x, psw[2].location.y - 6, 3.2))])
    # kedip lampu (beacon merah di atas badan)
    for k, p in enumerate(psw):
        bc = sphere(f"beacon{k}", 0.25, (0, 0, 2.0), mat(f"beacon{k}", "#000000", emit="#ff2020", strength=0.0), seg=10, parent=p)
        inp = bc.active_material.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
        for f in range(a, b, 30):
            inp.default_value = 0.0; inp.keyframe_insert("default_value", frame=f + (k * 7) % 30)
            inp.default_value = 30.0; inp.keyframe_insert("default_value", frame=f + (k * 7) % 30 + 2)
            inp.default_value = 0.0; inp.keyframe_insert("default_value", frame=f + (k * 7) % 30 + 5)
    oranye = mat("kerucut", "#ff6a1a", rough=0.6); putih = mat("kerucut_p", "#f4f4f4")
    for k, (x, y) in enumerate(((6.0, 15.6), (7.4, 16.2), (9.4, 15.0))):
        cyl(f"kerucut{k}", 0.25, 0.7, (x, y, 0.35), oranye, r2=0.04, seg=16, bevel=0)
        cyl(f"kerucutp{k}", 0.17, 0.12, (x, y, 0.4), putih, r2=0.12, seg=16, bevel=0)
    mt = matahari("senja", 3.0, "#ffa060", (math.radians(84), 0, math.radians(250)))
    kabut("kabut_apron", (200, 200, 30), (0, -20, 15), 0.003, "#ffb888")
    cam("4c", (8, 18, 1.4), (-6, -18, 4.0), 24, keys_loc=[(1.0, (3, 18, 1.4))], dof=None, goyang=0.0012)
