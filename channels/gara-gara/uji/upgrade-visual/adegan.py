"""Uji upgrade visual (2026-11-21): gang pasar sore, 12,5 dtk @30 fps, 4 shot.

Tokoh lama (tools/b3d/tokoh.py) dengan halus=True + set usang berlapis (tools/b3d/suasana.py).
  blender -b -P adegan.py -- [--cek 45,150,250,330] [--anim] [--res 1080x1920] [--samples 48] [--out DIR] [--simpan]
"""
import sys, os, math
_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), *[".."] * 4))
sys.path.insert(0, os.path.join(_ROOT, "tools/b3d"))
import bpy
from mathutils import Vector
from kit import *
from tokoh import *
from suasana import *

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
opt = lambda k, d=None: argv[argv.index(k) + 1] if k in argv else d
RES = tuple(int(x) for x in opt("--res", "1080x1920").split("x"))
OUT = opt("--out", os.path.join(_ROOT, "tools/.cache/b3d/uji-upgrade-visual"))
END = 375
SHOT = {"udara": (1, 90), "gang": (91, 210), "seng": (211, 285), "dongak": (286, END)}

reset()
setup_render(res=RES, samples=int(opt("--samples", 48)), frames=(1, END))
mode_halus(30, 0.5)
scn = bpy.context.scene

# ---------------- bahan usang ----------------
M_PAVING = mat_foto("paving", "PavingStones138", 0.9, kotor=0.5, tint="#c9b48f", tint_kuat=0.25)
M_ASPAL = mat_foto("aspal", "Asphalt031", 0.6, kotor=0.4)
M_TEMBOK = mat_foto("tembok", "Plaster007", 0.5, tint="#e8d8b8", tint_kuat=0.4, kotor=0.5, kotor_bawah=0.8, lumut=0.4)
M_TEMBOK2 = mat_foto("tembok_hijau", "PaintedPlaster017", 0.6, tint="#9fc7a8", tint_kuat=0.65, kotor=0.55, kotor_bawah=0.7)
M_TEMBOK3 = mat_foto("tembok_biru", "Concrete034", 0.5, tint="#8fb3cf", tint_kuat=0.6, kotor=0.6, kotor_bawah=0.9, lumut=0.3)
M_BATA = mat_foto("bata", "Bricks097", 0.8, kotor=0.35, kotor_bawah=0.6)
M_SENG = mat_seng("biasa", karat=0.55)
M_SENG2 = mat_seng("karat", karat=1.0, warna="#8f8f88")
M_GENTENG = mat_foto("genteng", "RoofingTiles006", 1.2, kotor=0.6)
M_KAYU = mat_foto("kayu_lapuk", "Planks037A", 0.7, kotor=0.4)
M_TIANG = mat_foto("tiang_beton", "Concrete034", 1.0, tint="#b9b3a6", tint_kuat=0.4, kotor=0.6, kotor_bawah=0.8)
M_BAMBU = mat_foto("bambu", "Bamboo002C", 1.0, kotor=0.3)

# ---------------- tanah & jalan gang (y ke belakang menjauh dari kamera) ----------------
box("jalan", (5.0, 40, 0.1), (0, 14, -0.05), M_PAVING, bevel=0)
box("got_ki", (0.35, 40, 0.12), (-2.65, 14, -0.04), mat("got", "#2d2a24", rough=0.4), bevel=0)
box("got_ka", (0.35, 40, 0.12), (2.65, 14, -0.04), mat("got", "#2d2a24", rough=0.4), bevel=0)
box("tanah_luar", (80, 80, 0.1), (0, 30, -0.1), mat_foto("tanah", "Ground054", 0.25, kotor=0.5), bevel=0)

# ---------------- deret kiri: kios / rumah tembok usang ----------------
x_ki = -4.6
deret = [(2.0, M_TEMBOK, M_SENG), (7.0, M_TEMBOK3, M_SENG2), (12.0, M_TEMBOK2, M_SENG), (17.0, M_BATA, M_GENTENG), (22.5, M_TEMBOK, M_SENG2)]
for i, (y, md, ma) in enumerate(deret):
    rumah(f"rumah_ki{i}", (x_ki, y, 0), 4.6, 3.6, 3.0 + 0.3 * (i % 2), md, ma, rotz=math.pi / 2, genteng=(ma == M_GENTENG), emper=(ma != M_GENTENG))
# deret kanan: lapak di depan tembok bata
x_ka = 4.7
for i, (y, md, ma) in enumerate([(3.0, M_BATA, M_SENG2), (8.5, M_TEMBOK2, M_SENG), (14.0, M_TEMBOK, M_SENG2), (19.5, M_TEMBOK3, M_GENTENG)]):
    rumah(f"rumah_ka{i}", (x_ka, y, 0), 5.0, 3.6, 3.4, md, ma, rotz=-math.pi / 2, genteng=(ma == M_GENTENG), emper=(ma != M_GENTENG))
LAPAK = [lapak("lapak0", (2.0, 1.6, 0), -math.pi / 2, m_kayu=M_KAYU, m_seng=M_SENG2),
         lapak("lapak1", (2.0, 5.2, 0), -math.pi / 2, m_kayu=M_KAYU, kanopi=("#2f6fb5", "#f2efe6")),
         lapak("lapak2", (2.0, 9.0, 0), -math.pi / 2, m_kayu=M_KAYU, kanopi="#d35400"),
         lapak("lapak3", (-2.1, 9.5, 0), math.pi / 2, m_kayu=M_KAYU, m_seng=M_SENG),
         lapak("lapak4", (-2.1, 4.0, 0), math.pi / 2, m_kayu=M_KAYU, kanopi=("#2e8b57", "#f2efe6")),
         lapak("lapak5", (2.0, 13.0, 0), -math.pi / 2, m_kayu=M_KAYU, m_seng=M_SENG)]

# ---------------- latar belakang berlapis: atap-atap kampung & kelapa ----------------
for i in range(26):
    x = RS.uniform(-16, 16); y = RS.uniform(26, 46)
    if abs(x) < 3 and y < 30: continue
    w, d, h = RS.uniform(3, 6), RS.uniform(3, 5), RS.uniform(2.6, 4.2)
    rumah(f"latar{i}", (x, y, 0), w, d, h, RS.choice([M_TEMBOK, M_TEMBOK2, M_TEMBOK3, M_BATA]),
          RS.choice([M_SENG, M_SENG2, M_GENTENG]), rotz=RS.choice([0, math.pi / 2]) + RS.uniform(-0.1, 0.1),
          genteng=RS.random() < 0.3, jendela=False, pintu=False)
for i in range(22):   # cincin rumah di belakang deret (isi kekosongan dari udara)
    x = RS.choice([-1, 1]) * RS.uniform(8.5, 20); y = RS.uniform(-6, 26)
    rumah(f"cincin{i}", (x, y, 0), RS.uniform(3, 5.5), RS.uniform(3, 4.5), RS.uniform(2.6, 3.8),
          RS.choice([M_TEMBOK, M_TEMBOK2, M_TEMBOK3, M_BATA]), RS.choice([M_SENG, M_SENG2, M_GENTENG]),
          rotz=RS.choice([0, math.pi / 2]) + RS.uniform(-0.15, 0.15), genteng=RS.random() < 0.35, jendela=False, pintu=False)
for i in range(12):
    x = RS.choice([-1, 1]) * RS.uniform(6.5, 18); y = RS.uniform(4, 40)
    kelapa(f"kelapa{i}", (x, y, 0), RS.uniform(6.5, 9.5), RS.uniform(0.08, 0.22), RS.uniform(0, 6.28))
for i, (x, y) in enumerate([(-6.8, 5.5), (6.9, 11.5), (-7.2, 15.0), (7.0, 0.5)]):
    pisang(f"pisang{i}", (x, y, 0), RS.uniform(1.0, 1.3))

# ---------------- tiang listrik + kabel kusut melintang ----------------
t1, u1 = tiang_listrik("tiang1", (2.75, 0.4, 0), M_TIANG)
t2, u2 = tiang_listrik("tiang2", (-2.75, 11.0, 0), M_TIANG)
t3, u3 = tiang_listrik("tiang3", (2.75, 21.0, 0), M_TIANG)
for a, b in ((u1, u2), (u2, u3)):
    for i in range(3):
        kabel(f"kabel{i}", a[i], b[2 - i], kendur=RS.uniform(0.5, 1.1))
for i in range(5):   # kabel ke rumah-rumah
    a = RS.choice(u1 + u2 + u3); b = Vector((RS.choice([x_ki + 2.3, x_ka - 2.5]), RS.uniform(0, 22), 3.0))
    kabel(f"kabel_rumah{i}", a, b, kendur=RS.uniform(0.3, 0.8), r=0.008)
jemuran("jemur1", Vector((-2.4, 13.5, 2.6)), Vector((2.4, 14.4, 2.8)), ["#c0392b", "#f1c40f", "#ecf0f1", "#2980b9", "#8e44ad"])
jemuran("jemur2", Vector((-2.4, 18.5, 2.7)), Vector((2.4, 18.0, 2.6)), ["#27ae60", "#e67e22", "#ecf0f1"])

# properti lantai gang (ember, karung, galon, peti)
for i in range(10):
    x = RS.choice([-1, 1]) * RS.uniform(2.0, 2.4); y = RS.uniform(0.5, 18)
    k = RS.random()
    if k < 0.3: ember(f"ember{i}", (x, y, 0), RS.choice(["#2f6fb5", "#d35400", "#27ae60", "#c0392b"]))
    elif k < 0.6: karung(f"karung{i}", (x, y, 0), RS.uniform(0.8, 1.1), RS.uniform(0, 3))
    elif k < 0.8: galon(f"galon{i}", (x, y, 0))
    else: crate(f"peti{i}", (x, y, 0.2), 0.4, M_KAYU, mat("besi_peti", "#4a4038"))

# ---------------- tokoh ----------------
P = tokoh("Pak", (0.3, 10.0, 0), 0.0, kulit="#9c6a45", baju="#c8a24a", celana="#3a3a44", rambut="#1b1b1b", kumis="#1b1b1b",
          seed=3, halus=True, garis=0.016)
hidup(P, 1, END, napas=1.0, goyang=0.8)
kedip_acak(P, 1, END, rata=75)
jalan(P, 40, 240, (0.3, 10.0, 0), (0.3, 2.6, 0), langkah=9, ayun=0.42)
lihat(P, 120, yaw=0.5, dur=10); lihat(P, 175, yaw=-0.15, dur=10)    # melirik lapak lalu kembali
ekspresi(P, 130, "senyum", dur=8)
lihat(P, 296, yaw=0.15, pitch=-0.45, dur=12)                         # mendongak ke atap seng
ekspresi(P, 300, "khawatir", dur=8)
pose(P, 320, dur=10, shR=(-1.3, 1.45, 0), elR=0.15)                  # tangan menunjuk ke atas
ekspresi(P, 340, "kaget", dur=4)
pose(P, 340, dur=6, tinggi=0.03)
TOKOH = [P]
# figuran: penjual & pembeli (dibuat sederhana, buram oleh DOF)
FIG = [("Jual1", (2.55, 5.4, 0), -math.pi / 2 + 0.3, "#8e2f2f", "kerudung"), ("Jual2", (-2.65, 9.6, 0), math.pi / 2 - 0.3, "#2f5f8e", None),
       ("Beli1", (1.15, 5.0, 0), math.pi / 2, "#3a7a4a", None), ("Beli2", (-1.0, 12.5, 0), 0.4, "#7a4a8a", None),
       ("Beli3", (-1.25, 4.2, 0), -math.pi / 2 + 0.2, "#d0a040", None), ("Beli4", (0.8, 16.0, 0), 3.0, "#406080", None)]
for i, (n, loc, rz, baju, _) in enumerate(FIG):
    F = tokoh(n, loc, rz, kulit=RS.choice(["#9c6a45", "#b07a52", "#8a5a38"]), baju=baju, celana=RS.choice(["#2c2c34", "#4a3a2a", "#2a3a4a"]),
              gaya_rambut=RS.choice(["short", "bun", "short"]), seed=10 + i, halus=True, garis=0.012, tinggi=RS.uniform(0.92, 1.02))
    hidup(F, 1, END, napas=1.0, goyang=1.2); kedip_acak(F, 1, END)
    if n == "Beli4":
        jalan(F, 1, 300, (0.8, 16.0, 0), (-0.6, 22.0, 0), langkah=10, ayun=0.38)
    else:   # menawar: tangan bergerak berkala
        for f in range(10 + 17 * i, END, 70):
            pose(F, f, dur=10, shR=(-0.7, 0.2, 0), elR=1.2); pose(F, f + 30, dur=10, shR=(0, 0.05, 0), elR=0.12)

# ---------------- atmosfer ----------------
langit("sore", kuat=1.2)
sun = bpy.data.objects.new("matahari", bpy.data.lights.new("matahari", "SUN")); link(sun)
sun.data.energy = 4.0; sun.data.color = lin("#ffc98a"); sun.rotation_euler = (math.radians(72), 0, math.radians(205)); sun.data.angle = 0.05
isi = bpy.data.objects.new("isi", bpy.data.lights.new("isi", "SUN")); link(isi)
isi.data.energy = 0.6; isi.data.color = lin("#9fb6ff"); isi.rotation_euler = (math.radians(40), 0, math.radians(20))
kabut("kabut_gang", (14, 40, 7), (0, 22, 3.5), kepadatan=0.035, warna="#f0d6ae", anis=0.6)
kabut("kabut_jauh", (60, 30, 14), (0, 45, 7), kepadatan=0.09, warna="#e9c9a0", anis=0.4)
debu("debu", (0.3, 4.5, 0.2), (4, 8, 2.8), n=70)
for i, y in enumerate((3.0, 8.5)):  # lampu bohlam kios (hangat)
    lp = bpy.data.objects.new(f"bohlam{i}", bpy.data.lights.new(f"bohlam{i}", "POINT")); link(lp)
    lp.data.energy = 25; lp.data.color = lin("#ffb25a"); lp.location = (2.0, y, 2.1)

# ---------------- kamera ----------------
CAM = {}
c, rig, tg = kamera("k_udara", (7.5, -7.0, 12.5), (0.0, 8.0, 0.5), 30, goyang=0.0015)
jalan_kamera(rig, [(1, (7.5, -7.0, 12.5)), (90, (4.8, -4.2, 9.0))]); CAM["udara"] = c
c, rig, tg = kamera("k_gang", (0.9, -1.2, 0.55), (0.1, 6.0, 1.7), 26, dof=(P["head"], 2.2), goyang=0.002)
jalan_kamera(rig, [(91, (0.9, -1.2, 0.55)), (210, (0.75, -2.0, 0.6))]); CAM["gang"] = c
# lapisan depan shot gang: tiang1 di kanan + ujung kanopi lapak4 di kiri sudah ada di set; tambah bambu & karung dekat lensa
box("bambu_depan", (0.09, 0.09, 3.0), (-0.75, -0.4, 1.5), M_BAMBU, bevel=0)
crate("peti_depan", (1.55, -0.45, 0.22), 0.45, M_KAYU, mat("besi_peti", "#4a4038"))
ember("ember_depan", (1.5, -0.4, 0.45), "#2f6fb5")
# shot seng: close-up tepi atap seng lapak0 yang bergetar
c, rig, tg = kamera("k_seng", (0.35, 0.1, 1.55), (1.35, 1.8, 2.45), 45, dof=(bpy.data.objects["lapak0_atap"], 2.4), goyang=0.003)
jalan_kamera(rig, [(211, (0.35, 0.1, 1.55)), (285, (0.5, 0.35, 1.65))]); CAM["seng"] = c
atap0 = bpy.data.objects["lapak0_atap"]
for f in range(232, 262, 2):   # seng bergetar
    atap0.rotation_euler.x = 0.15 + 0.02 * math.sin(f * 2.1) * (1 - (f - 232) / 30); atap0.keyframe_insert("rotation_euler", index=0, frame=f)
c, rig, tg = kamera("k_dongak", (1.6, 0.4, 1.0), (0.3, 2.6, 1.75), 35, roll=0.07, dof=(P["head"], 2.0), goyang=0.0025)
jalan_kamera(rig, [(286, (1.6, 0.4, 1.0)), (END, (1.25, 1.0, 1.15))]); CAM["dongak"] = c
for n, cc in CAM.items():
    mk = scn.timeline_markers.new(n, frame=SHOT[n][0]); mk.camera = cc
scn.camera = CAM["udara"]

if "--cari" in argv: exec(open(opt("--cari")).read())
bloom(0.35, 1.2)
grade(vinyet=0.35, hangat=0.05)
if "--simpan" in argv:
    os.makedirs(OUT, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "uji.blend"))
os.makedirs(OUT, exist_ok=True)
if opt("--cek"):
    for f in [int(x) for x in opt("--cek").split(",")]:
        scn.frame_set(f)
        scn.camera = next(CAM[n] for n, (a, b) in SHOT.items() if a <= f <= b)
        scn.render.filepath = os.path.join(OUT, f"cek_{f:04d}.png"); bpy.ops.render.render(write_still=True)
if "--anim" in argv:
    scn.render.filepath = os.path.join(OUT, "f_"); scn.render.image_settings.file_format = "PNG"
    bpy.ops.render.render(animation=True)
