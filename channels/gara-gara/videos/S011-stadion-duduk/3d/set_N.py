"""Set N — relief Inggris di meja studio (2a): pulau Britania timbul (bentuk disederhanakan dari garis pantai), laut biru, titik kota,
pin merah ditancapkan di Sheffield. Lampu meja hangat. Kamera turun & dorong ke pin."""
import math, random
import bpy, bmesh
from umum import *
import umum as U
import pustaka as PK
import stadion as SD
import properti as PR

SELESAI = dict(bloom_kuat=0.3, bloom_ambang=1.1, vinyet=0.45, hangat=0.1, hidup=0.25)
GB = [(-5.7, 50.05), (-4.2, 50.35), (-3.5, 50.6), (-2.0, 50.6), (-1.0, 50.75), (0.3, 50.75), (1.4, 51.15), (0.9, 51.45), (1.75, 52.5),
      (1.6, 52.9), (0.3, 52.95), (0.1, 53.5), (-0.1, 54.1), (-0.6, 54.5), (-1.3, 54.9), (-1.6, 55.6), (-2.0, 56.0), (-2.6, 56.3),
      (-1.8, 57.5), (-3.2, 57.7), (-4.0, 57.6), (-3.1, 58.6), (-5.0, 58.6), (-5.6, 57.9), (-5.8, 57.0), (-5.6, 56.3), (-5.6, 55.4),
      (-5.0, 54.8), (-3.6, 54.6), (-3.2, 54.0), (-2.9, 53.3), (-3.3, 53.35), (-4.6, 53.3), (-4.2, 52.9), (-4.1, 52.3), (-5.2, 51.9),
      (-4.1, 51.6), (-3.0, 51.5), (-3.4, 51.2), (-4.5, 51.0)]
SKALA = 0.11                                   # m per derajat lintang
KOTA = {"London": (-0.12, 51.5), "Sheffield": (-1.47, 53.38), "Manchester": (-2.24, 53.48), "Liverpool": (-2.98, 53.41),
        "Birmingham": (-1.9, 52.48), "Leeds": (-1.55, 53.8), "Newcastle": (-1.61, 54.97), "Bristol": (-2.59, 51.45),
        "Nottingham": (-1.15, 52.95)}


def xy(lon, lat):
    return ((lon + 2.0) * SKALA * math.cos(math.radians(54)), (lat - 54.0) * SKALA)


def bangun():
    Langit("#2a2320", "#1e1a18", "#141210", 0.25)
    meja = mat_textured("meja_studio", "#6e4c30", "#3e2a1a", "wood", 2.5, rough=0.5)
    box("meja", (2.4, 1.6, 0.06), (0, 0, -0.03), meja, bevel=0.01)
    box("laut", (0.9, 1.25, 0.012), (0.0, 0.02, 0.006), mat("laut_peta", "#5c8fb0", rough=0.35), bevel=0.004)
    # pulau: poligon → isi, ekstrusi, permukaan atas dibagi & diberi gundukan (Pennine, Wales, Skotlandia)
    bm = bmesh.new()
    vs = [bm.verts.new((*xy(lo, la), 0.012)) for lo, la in GB]
    f = bm.faces.new(vs)
    bmesh.ops.triangulate(bm, faces=[f])
    r = bmesh.ops.extrude_face_region(bm, geom=bm.faces[:])
    for v in [e for e in r["geom"] if isinstance(e, bmesh.types.BMVert)]: v.co.z += 0.012
    me = bpy.data.meshes.new("pulau"); bm.to_mesh(me); bm.free()
    pulau = link(bpy.data.objects.new("pulau", me))
    pulau.data.materials.append(mat_textured("tanah_peta2", "#5f9a62", "#7fa86a", "noise", 25, rough=0.8))
    G(pulau, 0.002)
    rr = random.Random(4)
    titik = mat("titik_kota", "#2a2622", rough=0.5)
    for n, (lo, la) in KOTA.items():
        x, y = xy(lo, la)
        cyl("kota_" + n, 0.006, 0.004, (x, y, 0.026), titik, bevel=0)
    # pin Sheffield: turun & tertancap saat "1989"
    x, y = xy(*KOTA["Sheffield"])
    pin = empty("pin", (x, y, 0.024))
    rod("pin_jarum", (0, 0, 0), (0, 0, 0.06), 0.0015, mat("jarum", "#cfd3d6", metal=0.9, rough=0.2), parent=pin)
    G(sphere("pin_kepala", 0.011, (0, 0, 0.066), mat("pin_merah", "#d41f26", rough=0.25), parent=pin, seg=16), 0.0015)
    if "2a" in SET_SHOTS:
        a, b, _ = RANGE["2a"]; ft = K("2a", "1989") if True else a
        PK.gerak(pin, [(a, (x, y, 0.15)), (ft - 6, (x, y, 0.15)), (ft, (x, y, 0.024))])
    # lampu meja & properti
    L_ = lampu("lampu_meja", "SPOT", 140, "#ffe0b0", (-0.45, -0.35, 0.9)); arahkan(L_, (0.0, 0.05, 0)); L_.data.spot_size = math.radians(60)
    L_.data.spot_blend = 0.8; L_.data.shadow_soft_size = 0.15
    lampu("isi_studio", "AREA", 25, "#d9e4ff", (0.6, 0.8, 0.8), ukuran=1.0)
    G(cyl("cangkir_pena", 0.03, 0.1, (0.55, 0.45, 0.05), mat("cangkir_pena", "#2f4a3a", rough=0.4)), 0.002)
    for k in range(4):
        rod(f"pensil{k}", (0.55 + 0.01 * k, 0.45, 0.08), (0.53 + 0.02 * k, 0.46 - 0.01 * k, 0.17), 0.004, mat("pensil", "#e8b030"))
    box("buku_peta", (0.3, 0.22, 0.03), (-0.6, 0.45, 0.015), mat("buku_merah", "#7a2a24", rough=0.6), rot=(0, 0, 0.3), bevel=0.004)
    x0, y0 = xy(*KOTA["Sheffield"])
    cam("2a", (0.02, -0.75, 1.05), (0.0, 0.03, 0.0), 40, keys_loc=[(0.35, (0.02, -0.7, 0.95)), (1.0, (x0 + 0.02, y0 - 0.22, 0.2))],
        keys_tgt=[(0.35, (0.0, 0.03, 0.0)), (1.0, (x0, y0, 0.02))], goyang=0.0005)
