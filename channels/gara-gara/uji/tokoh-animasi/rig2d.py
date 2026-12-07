"""Rig potongan 2D 'Mas Bayu' (uji 2026-11-21).

Bagian dari bagian/*.png (lembar Codex). Kinematika maju sederhana: tiap bagian punya pivot (px gambar),
induk, letak sendi di ruang induk (px, sebelum rotasi induk), urutan z. Pose = dict sudut sendi (derajat,
+ = searah jarum jam di layar) + akar (x, y, squash). Hasil: gambar RGBA tokoh, origin = tengah kaki di tanah.
"""
import json, math
from pathlib import Path
from PIL import Image

D = Path(__file__).resolve().parent
B = D / "bagian"
_img = {}


def img(n):
    if n not in _img:
        _img[n] = Image.open(B / f"{n}.png").convert("RGBA")
    return _img[n]


def gelap(n, f=0.82):
    """Versi lebih gelap (anggota badan sisi jauh)."""
    k = n + "~g"
    if k not in _img:
        im = img(n).copy()
        r, g, b, a = im.split()
        r, g, b = (c.point(lambda v: int(v * f)) for c in (r, g, b))
        _img[k] = Image.merge("RGBA", (r, g, b, a))
    return k


def cermin(n):
    k = n + "~m"
    if k not in _img:
        _img[k] = img(n).transpose(Image.FLIP_LEFT_RIGHT)
    return k


TANGAN_S = 0.52
WAJAH_S = 0.62

# ---------- definisi rig ----------
# bagian: nama -> dict(img, piv, induk, sendi(x,y relatif pivot induk, y ke bawah), z, s=skala, rot0)
# y ke BAWAH (koordinat gambar). Akar 'akar' di (0,0) = tanah.


def rig_depan():
    R = {}
    R["panggul"] = dict(img="panggul", piv=(144, 40), induk="akar", sendi=(0, -636), z=4)
    for s, sx in (("ka", -1), ("ki", 1)):
        R[f"paha-{s}"] = dict(img=f"paha-{s}", piv=(72, 30), induk="panggul", sendi=(62 * sx, 110), z=2)
        R[f"betis-{s}"] = dict(img=f"betis-{s}", piv=(61, 28), induk=f"paha-{s}", sendi=(0, 202), z=1.5)
        R[f"sepatu-{s}"] = dict(img=f"sepatu-{s}", piv=(85, 60), induk=f"betis-{s}", sendi=(0, 190), z=1.8)
    R["badan"] = dict(img="badan", piv=(135, 300), induk="panggul", sendi=(0, -14), z=5)
    R["leher"] = dict(img="leher", piv=(48, 135), induk="badan", sendi=(0, -270), z=4.6)
    R["kepala"] = dict(img="kepala", piv=(150, 292), induk="leher", sendi=(0, -60), z=7)
    for s, sx in (("ka", -1), ("ki", 1)):
        R[f"lenA-{s}"] = dict(img=f"lenA-{s}", piv=(70, 42), induk="badan", sendi=(150 * sx, -232), z=6)
        R[f"lenB-{s}"] = dict(img=f"lenB-{s}", piv=(56, 30), induk=f"lenA-{s}", sendi=(0, 215), z=6.1)
        R[f"tangan-{s}"] = dict(img="t-buka" if s == "ka" else "tk-buka", piv="pergelangan", induk=f"lenB-{s}",
                                sendi=(0, 182), z=6.2, s=TANGAN_S, rot0=180)
    # wajah (anak kepala, tidak berputar sendiri)
    R["mata"] = dict(img="mata-buka", piv="tengah", induk="kepala", sendi=(2, -124), z=7.2, s=WAJAH_S)
    R["alis"] = dict(img="alis-netral", piv="tengah", induk="kepala", sendi=(2, -178), z=7.3, s=WAJAH_S)
    R["mulut"] = dict(img="mulut-netral", piv="tengah", induk="kepala", sendi=(4, -42), z=7.2, s=WAJAH_S)
    return R


def rig_samping():
    """Menghadap kanan. Anggota jauh = '-j' (lebih gelap, di belakang)."""
    R = {}
    R["panggul"] = dict(img="panggul-pro", piv=(90, 40), induk="akar", sendi=(0, -636), z=4)
    for s, z0 in (("j", 0), ("d", 3)):
        g = (lambda n: gelap(n)) if s == "j" else (lambda n: n)
        R[f"paha-{s}"] = dict(img=g("paha-pro"), piv=(69, 30), induk="panggul", sendi=(0, 100), z=z0 + 1)
        R[f"betis-{s}"] = dict(img=g("betis-pro"), piv=(61, 28), induk=f"paha-{s}", sendi=(0, 202), z=z0 + 0.5)
        R[f"sepatu-{s}"] = dict(img=g("sepatu-pro"), piv=(66, 40), induk=f"betis-{s}", sendi=(0, 190), z=z0 + 0.8)
    R["badan"] = dict(img="badan-pro", piv=(79, 262), induk="panggul", sendi=(0, -10), z=5)
    R["leher"] = dict(img="leher-pro", piv=(45, 128), induk="badan", sendi=(4, -238), z=4.6)
    R["kepala"] = dict(img="kepala-pro", piv=(120, 278), induk="leher", sendi=(0, -60), z=7)
    for s, z0 in (("j", 0.2), ("d", 6)):
        g = (lambda n: gelap(n)) if s == "j" else (lambda n: n)
        R[f"lenA-{s}"] = dict(img=g("lenA-pro"), piv=(60, 40), induk="badan", sendi=(0, -215), z=z0)
        R[f"lenB-{s}"] = dict(img=g("lenB-pro"), piv=(55, 30), induk=f"lenA-{s}", sendi=(0, 212), z=z0 + 0.1)
        R[f"tangan-{s}"] = dict(img=g("t-kepal"), piv="pergelangan", induk=f"lenB-{s}", sendi=(0, 182),
                                z=z0 + 0.2, s=TANGAN_S, rot0=180)
    R["mata"] = dict(img="matapro-buka", piv="tengah", induk="kepala", sendi=(62, -142), z=7.2, s=WAJAH_S)
    R["mulut"] = dict(img="mulut-netral", piv="tengah", induk="kepala", sendi=(80, -62), z=7.2, s=WAJAH_S * 0.6)
    return R


RIG = {"depan": rig_depan(), "samping": rig_samping()}


def pivot_px(spec, im):
    p = spec["piv"]
    if p == "tengah":
        return (im.width / 2, im.height / 2)
    if p == "pergelangan":
        return (im.width / 2, im.height - 18)
    return p


def urut(R):
    done, out = {"akar"}, []
    while len(out) < len(R):
        for n, s in R.items():
            if n not in done and s["induk"] in done:
                out.append(n); done.add(n)
    return out


def render(pose, view="depan", kanvas=(900, 1500), asal=(450, 1430)):
    """pose: dict sendi->derajat; 'img:<bagian>' mengganti gambar; akar: x,y (px), sx, sy (squash), rot.
    Mengembalikan RGBA kanvas, asal = posisi tanah di kanvas."""
    R = RIG[view]
    # transformasi dunia tiap bagian: (x, y, ang) posisi pivot & sudut kumulatif; skala akar global
    sx, sy = pose.get("sx", 1.0), pose.get("sy", 1.0)
    T = {"akar": (pose.get("x", 0.0), pose.get("y", 0.0), pose.get("rot", 0.0))}
    tampil = []
    for n in urut(R):
        s = R[n]
        px, py, pa = T[s["induk"]]
        jx, jy = s["sendi"]
        if s["induk"] == "akar":
            jx, jy = jx + pose.get("pinggul_x", 0), jy + pose.get("pinggul_y", 0)
        c, si = math.cos(math.radians(pa)), math.sin(math.radians(pa))
        wx, wy = px + c * jx - si * jy, py + si * jx + c * jy
        ang = pa + pose.get(n, 0.0) + s.get("rot0", 0)
        T[n] = (wx, wy, ang - s.get("rot0", 0))
        if pose.get("sembunyi:" + n):
            continue
        tampil.append((s["z"] + pose.get("z:" + n, 0), n, wx, wy, ang))
    can = Image.new("RGBA", kanvas, (0, 0, 0, 0))
    for z, n, wx, wy, ang in sorted(tampil):
        s = R[n]
        im = img(pose.get("img:" + n, s["img"]))
        pv = pivot_px(s, im)
        sc = s.get("s", 1.0) * pose.get("s:" + n, 1.0)
        if sc != 1.0:
            im = im.resize((max(1, round(im.width * sc)), max(1, round(im.height * sc))), Image.BICUBIC)
            pv = (pv[0] * sc, pv[1] * sc)
        if pose.get("flip:" + n):
            im = im.transpose(Image.FLIP_LEFT_RIGHT); pv = (im.width - pv[0], pv[1])
        r = math.ceil(math.hypot(max(pv[0], im.width - pv[0]), max(pv[1], im.height - pv[1]))) + 2
        lay = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
        lay.paste(im, (round(r - pv[0]), round(r - pv[1])))
        if ang % 360:
            lay = lay.rotate(-ang, resample=Image.BICUBIC)
        can.alpha_composite(lay, (round(asal[0] + wx - r), round(asal[1] + wy - r)))
    if sx != 1 or sy != 1:  # squash & stretch dari tanah
        w2, h2 = round(can.width * sx), round(can.height * sy)
        big = can.resize((w2, h2), Image.BICUBIC)
        can = Image.new("RGBA", kanvas, (0, 0, 0, 0))
        can.alpha_composite(big, (round(asal[0] - asal[0] * sx), round(asal[1] - asal[1] * sy)))
    return can
