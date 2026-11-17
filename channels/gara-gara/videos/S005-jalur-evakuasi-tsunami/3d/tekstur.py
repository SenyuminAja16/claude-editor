"""Tekstur 2D Short 005 "Kok Ada Rambu Ini?": rambu hijau jalur evakuasi & titik kumpul (piktogram digambar sendiri), peta
Samudra Hindia + peta dua samudra (garis pantai Natural Earth 50m dari library/hf-base), label kertas, layar pemantau Jakarta,
angka jam hitung, daftar kontak, layar berita, kertas seismograf, kalender tanggal 26, papan warung.
python3 -I tekstur.py → PNG di ./tekstur/ + titik_peta.json (posisi UV titik di tiap peta).
Tanpa logo lembaga asli (storyboard.md "Aturan khusus").
"""
import os, json, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
JAK7 = lambda px: font("plus-jakarta-sans-latin-700-normal.woff2", px)
COUR = lambda px: font("courier-prime-latin-700-normal.woff2", px)
HIJAU = "#0d8a4c"


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def kertas(W, H, dasar="#efe6d2", seed=1, bintik=900):
    im = Image.new("RGB", (W, H), dasar); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(bintik):
        x, y = r.randrange(W), r.randrange(H); c = r.randint(-12, 6)
        d.point((x, y), fill=tuple(max(0, min(255, int(dasar[i:i + 2], 16) + c)) for i in (1, 3, 5)))
    return im


# ---------------------------------------------------------------- rambu
def orang_lari(d, cx, cy, s, arah=1, w="#ffffff"):
    """Piktogram orang berlari (kepala bulat + anggota badan garis tebal). arah 1 = ke kanan."""
    L = lambda pts, t=0.16: d.line([(cx + arah * x * s, cy + y * s) for x, y in pts], fill=w, width=int(t * s), joint="curve")
    r = 0.13 * s; hx, hy = cx + arah * 0.2 * s, cy - 0.62 * s
    d.ellipse((hx - r, hy - r, hx + r, hy + r), fill=w)
    L([(0.12, -0.42), (-0.1, 0.02)], 0.2)                                   # badan condong
    L([(0.1, -0.36), (0.36, -0.2), (0.5, -0.36)], 0.11)                     # lengan depan
    L([(0.06, -0.36), (-0.2, -0.3), (-0.34, -0.1)], 0.11)                   # lengan belakang
    L([(-0.08, 0.0), (0.2, 0.18), (0.16, 0.5)], 0.13)                       # kaki depan
    L([(-0.1, 0.0), (-0.3, 0.26), (-0.56, 0.3)], 0.13)                      # kaki belakang


def ombak(d, x0, y0, s, arah=1, w="#ffffff"):
    """Ombak bergulung (siluet berisi dengan pucuk melengkung ke arah orang) + riak di bawahnya."""
    rel = [(-0.75, 0), (-0.6, -0.2), (-0.4, -0.42), (-0.15, -0.58), (0.1, -0.66), (0.32, -0.62), (0.47, -0.5), (0.52, -0.36), (0.45, -0.27),
           (0.38, -0.36), (0.27, -0.44), (0.12, -0.45), (0.0, -0.36), (-0.03, -0.2), (0.05, -0.05), (0.2, 0)]
    d.polygon([(x0 + arah * x * s, y0 + y * s) for x, y in rel], fill=w)


def panah(d, x0, y, x1, t, w="#ffffff"):
    a = 1 if x1 > x0 else -1
    d.line([(x0, y), (x1 - a * t * 1.2, y)], fill=w, width=int(t))
    d.polygon([(x1, y), (x1 - a * t * 2.0, y - t * 1.5), (x1 - a * t * 2.0, y + t * 1.5)], fill=w)


def rambu(arah, nama):
    """Rambu arah evakuasi: dasar hijau, lambang & tulisan putih (Peraturan BNPB 3/2025; gambar sendiri). arah −1 = panah ke kiri."""
    W, H = 1024, 1280
    im = Image.new("RGB", (W, H), HIJAU); d = ImageDraw.Draw(im)
    d.rounded_rectangle((26, 26, W - 26, H - 26), radius=60, outline="#ffffff", width=18)
    cx = W // 2
    ombak(d, cx - arah * 215, 600, 270, arah)
    orang_lari(d, cx + arah * 170, 470, 330, arah)
    d.line([(110, 705), (W - 110, 705)], fill="#ffffff", width=14)
    panah(d, cx - arah * 330, 820, cx + arah * 330, 62)
    d.text((cx, 965), "JALUR EVAKUASI", font=JAK(104), fill="#ffffff", anchor="ma")
    d.text((cx, 1085), "TSUNAMI", font=JAK(124), fill="#ffffff", anchor="ma")
    simpan(im, nama)


def rambu_kumpul():
    W, H = 1024, 1024
    im = Image.new("RGB", (W, H), HIJAU); d = ImageDraw.Draw(im)
    d.rounded_rectangle((26, 26, W - 26, H - 26), radius=60, outline="#ffffff", width=18)
    cx, cy = W // 2, 420
    for dx, sc in ((-95, 0.8), (95, 0.8), (0, 1.0)):                        # tiga orang berdiri
        r = 44 * sc; y = cy - 110 * sc
        d.ellipse((cx + dx - r, y - r, cx + dx + r, y + r), fill="#ffffff")
        d.rounded_rectangle((cx + dx - 58 * sc, y + 54 * sc, cx + dx + 58 * sc, y + 250 * sc), radius=int(30 * sc), fill="#ffffff")
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):                     # empat panah ke tengah
        x0, y0 = cx + sx * 380, cy + sy * 300; x1, y1 = cx + sx * 250, cy + sy * 200
        d.line([(x0, y0), (x1, y1)], fill="#ffffff", width=30)
        d.polygon([(x1 - sx * 10, y1 - sy * 10), (x1 + sx * 70, y1 - sy * 14), (x1 - sx * 14, y1 + sy * 62)], fill="#ffffff")
    d.text((cx, 770), "TITIK KUMPUL", font=JAK(112), fill="#ffffff", anchor="ma")
    simpan(im, "rambu_kumpul.png")


# ---------------------------------------------------------------- peta (Natural Earth 50m, TopoJSON)
def daratan():
    """Poligon daratan [(lon, lat), …] dari countries-50m.json (objek land)."""
    t = json.load(open(os.path.join(ROOT, "library/hf-base/assets/data/countries-50m.json"), encoding="utf-8"))
    sc, tr = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    def cincin(idx):
        out = []
        for i in idx:
            p = arcs[i] if i >= 0 else arcs[~i][::-1]
            out += p if not out else p[1:]
        res = [out[0]]; off = 0                                              # luruskan lompatan ±360 (Eurasia melewati garis tanggal)
        for (a, _), (b, la) in zip(out, out[1:]):
            if b - a > 180: off -= 360
            elif b - a < -180: off += 360
            res.append((b + off, la))
        return res
    polys = []
    def jalan(g):
        if g["type"] == "GeometryCollection":
            for x in g["geometries"]: jalan(x)
        elif g["type"] == "Polygon": polys.append([cincin(r) for r in g["arcs"]])
        elif g["type"] == "MultiPolygon":
            for p in g["arcs"]: polys.append([cincin(r) for r in p])
    jalan(t["objects"]["land"])
    return polys


def gambar_peta(nama, lon0, lon1, lat0, lat1, PW, laut, darat, tepi, titik, label=(), geser360=False, seed=5, tebal=5, bayang="#a9c2c8"):
    """Peta sama-jarak (equirectangular). geser360: bujur negatif +360 (peta melewati garis tanggal). Kembalikan UV titik."""
    k = PW / (lon1 - lon0); PH = int((lat1 - lat0) * k)
    pr = lambda lon, lat: ((lon - lon0) * k, (lat1 - lat) * k)
    im = kertas(PW, PH, laut, seed=seed, bintik=PW * 2); d = ImageDraw.Draw(im)
    for poly in POLY:
        for pas in ((0, 360, -360) if geser360 else (0,)):
            luar = [(lo + pas, la) for lo, la in poly[0]]
            if max(p[0] for p in luar) < lon0 or min(p[0] for p in luar) > lon1: continue
            px = [pr(*p) for p in luar]
            if len(px) < 3: continue
            if bayang: d.polygon([(x + 7, y + 9) for x, y in px], fill=bayang)
    for poly in POLY:
        for pas in ((0, 360, -360) if geser360 else (0,)):
            luar = [(lo + pas, la) for lo, la in poly[0]]
            if max(p[0] for p in luar) < lon0 or min(p[0] for p in luar) > lon1: continue
            px = [pr(*p) for p in luar]
            if len(px) < 3: continue
            d.polygon(px, fill=darat)
            d.line(px + [px[0]], fill=tepi, width=tebal, joint="curve")
    for teks, (lon, lat), fnt, warna in label:
        d.text(pr(lon, lat), teks, font=fnt, fill=warna, anchor="mm")
    simpan(im, nama)
    return {n: (pr(*p)[0] / PW, 1 - pr(*p)[1] / PH) for n, p in titik.items()}, PW / PH


TITIK_HINDIA = {"gempa": (95.6, 3.3), "aceh": (95.32, 5.55), "thailand": (98.3, 8.0), "srilanka": (81.85, 7.3), "india": (80.3, 13.1),
                "afrika": (45.4, 2.1), "jakarta": (106.8, -6.2)}
# stasiun sistem Samudra Hindia sesudah 2005 (posisi ilustratif di pesisir & laut lepas; bukan daftar resmi)
STASIUN_HINDIA = [(96.8, 1.5), (99.6, -1.5), (103.0, -5.6), (108.5, -8.2), (92.7, 11.6), (97.6, 15.5), (90.5, 21.0), (85.5, 18.5),
                  (80.3, 13.1), (79.9, 6.9), (73.5, 4.2), (72.8, 18.9), (66.9, 24.8), (58.5, 23.5), (55.0, 16.5), (45.4, 2.1),
                  (39.7, -4.0), (49.3, -15.5), (57.5, -20.2), (88.5, 5.5), (86.0, -2.0), (91.0, -6.5), (76.0, -5.0), (63.0, 6.0)]
# pelampung & stasiun Pasifik 2004 (posisi ilustratif di sepanjang lingkar Pasifik)
STASIUN_PASIFIK = [(202.1, 21.3), (190, 51), (176, 49), (164, 46), (152, 40), (145, 30), (142, 14), (150, -8), (165, -18), (178, -18),
                   (184, -36), (200, -15), (212, -17), (230, -25), (250, -27), (272, -12), (278, 0), (262, 14), (250, 20), (238, 32),
                   (232, 42), (228, 50), (215, 55), (200, 54), (188, 30), (170, 20), (215, 35), (225, 10), (205, 0), (180, 8)]


def peta_peta():
    gelap = "#3b3226"
    uv, rasio = gambar_peta("peta_hindia.png", 30, 112, -24, 30, 3000, "#cfe0e4", "#efe3c4", "#7a6a4a", dict(TITIK_HINDIA),
                            label=[("SAMUDRA HINDIA", (76, -9), JAK(70), "#8fb0b8"), ("SUMATRA", (102.3, -1.7), JAK7(26), gelap),
                                   ("AFRIKA", (38, 8.5), JAK(50), gelap)])
    out = {"hindia": {"uv": uv, "rasio": rasio, "per_derajat": 1 / 82.0,
                      "stasiun": [((lo - 30) / 82.0, (la + 24) / 54.0) for lo, la in STASIUN_HINDIA]}}
    titik2 = {"hawaii": (202.1, 21.3), "gempa": (95.6, 3.3), "hindia": (75, -5), "pasifik": (190, 10)}
    uv2, rasio2 = gambar_peta("peta_dua.png", 28, 292, -48, 62, 4096, "#cfe0e4", "#efe3c4", "#7a6a4a", titik2, geser360=True, tebal=4,
                              label=[("SAMUDRA PASIFIK", (195, -30), JAK(64), "#8fb0b8"), ("SAMUDRA HINDIA", (76, -28), JAK(54), "#8fb0b8"),
                                     ("HAWAII", (202.1, 26.5), JAK7(34), gelap)])
    out["dua"] = {"uv": uv2, "rasio": rasio2, "stasiun": [((lo - 28) / 264.0, (la + 48) / 110.0) for lo, la in STASIUN_PASIFIK]}
    # peta dinding ruang Hawaii: Pasifik dengan titik-titik sensor merah
    k = 1800 / 170.0
    uv3, r3 = gambar_peta("peta_dinding.png", 120, 290, -50, 62, 1800, "#b9d3dc", "#e9dfc4", "#6a5e46", {}, geser360=True, tebal=3, bayang=None)
    im = Image.open(os.path.join(OUT, "peta_dinding.png")); d = ImageDraw.Draw(im)
    for lo, la in STASIUN_PASIFIK:
        x, y = (lo - 120) * k, (62 - la) * k
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill="#d43a2a", outline="#7a1a12", width=2)
    d.rectangle((0, 0, im.width - 1, im.height - 1), outline="#5a4a34", width=14)
    d.text((im.width // 2, 40), "PACIFIC OCEAN — TSUNAMI WARNING STATIONS", font=JAK7(34), fill="#3b3226", anchor="ma")
    simpan(im, "peta_dinding.png"); out["dinding"] = {"rasio": r3}
    # layar pemantau Jakarta: Indonesia menyala di latar gelap + titik sensor
    uv4, r4 = gambar_peta("layar_indonesia.png", 93, 142, -12.5, 8.5, 2800, "#07131c", "#123a44", "#3fd0c0", {"jakarta": (106.8, -6.2), "gempa": (99.2, -2.6)},
                          tebal=4, bayang=None, seed=3)
    im = Image.open(os.path.join(OUT, "layar_indonesia.png")).convert("RGB"); d = ImageDraw.Draw(im); kk = 2800 / 49.0
    for lo in range(95, 142, 5): d.line([((lo - 93) * kk, 0), ((lo - 93) * kk, im.height)], fill="#0e2733", width=2)
    for la in range(-10, 9, 5): d.line([(0, (8.5 - la) * kk), (im.width, (8.5 - la) * kk)], fill="#0e2733", width=2)
    r = random.Random(11)
    darat = Image.new("L", im.size, 0); dd = ImageDraw.Draw(darat)
    for poly in POLY:
        px = [((lo - 93) * kk, (8.5 - la) * kk) for lo, la in poly[0]]
        if max(p[0] for p in px) < 0 or min(p[0] for p in px) > im.width or len(px) < 3: continue
        dd.polygon(px, fill=255)
    n = 0
    while n < 260:                                                          # titik sensor (ilustratif) di daratan
        x, y = r.randrange(im.width), r.randrange(im.height)
        if darat.getpixel((x, y)):
            c = "#ffd24a" if n % 3 else "#6fe0ff"; d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=c); n += 1
    d.text((40, 30), "PEMANTAUAN GEMPA & TSUNAMI", font=JAK7(46), fill="#7fe6d8")
    simpan(im, "layar_indonesia.png"); out["layar"] = {"uv": uv4, "rasio": r4}
    # layar berita 4d: peta Samudra Hindia + pita berita (tanpa gambar korban, tanpa logo stasiun)
    im = Image.open(os.path.join(OUT, "peta_hindia.png")).convert("RGB").resize((1000, 659)).crop((180, 0, 1000, 615))
    im = Image.blend(im, Image.new("RGB", im.size, "#1c3f6e"), 0.35); d = ImageDraw.Draw(im)
    gx, gy = uv["gempa"][0] * 1000 - 180, (1 - uv["gempa"][1]) * 659
    for rr in (26, 60, 100): d.ellipse((gx - rr, gy - rr, gx + rr, gy + rr), outline="#ff3b2a", width=7)
    d.rectangle((0, 470, im.width, 560), fill="#c21f1a"); d.text((24, 482), "BREAKING NEWS", font=JAK(54), fill="#ffffff")
    d.rectangle((0, 560, im.width, 615), fill="#f4f1ea"); d.text((24, 568), "TSUNAMI · INDIAN OCEAN", font=JAK7(36), fill="#1b1b1e")
    simpan(im, "tv_berita.png")
    json.dump(out, open(os.path.join(OUT, "titik_peta.json"), "w"), indent=2)


def label_tempat():
    for nama, teks in (("aceh", "ACEH"), ("thailand", "THAILAND"), ("srilanka", "SRI LANKA"), ("india", "INDIA"), ("afrika", "AFRIKA TIMUR"),
                       ("hawaii", "HAWAII")):
        im = kertas(520, 160, "#f4ecd6", seed=len(teks), bintik=300); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 519, 159), outline="#7a6a4a", width=8)
        d.text((260, 80), teks, font=COUR(74 if len(teks) < 9 else 56), fill="#3b3226", anchor="mm")
        simpan(im, f"lbl_{nama}.png")


def jam_muka():
    S = 512; im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S / 2
    d.ellipse((6, 6, S - 6, S - 6), fill="#f1e9d4", outline="#3b3226", width=12)
    for i in range(60):
        a = math.radians(i * 6); r0 = 0.8 if i % 5 == 0 else 0.87
        d.line([(c + math.sin(a) * c * r0, c - math.cos(a) * c * r0), (c + math.sin(a) * c * 0.93, c - math.cos(a) * c * 0.93)], fill="#3b3226",
               width=10 if i % 5 == 0 else 4)
    for i in range(1, 13):
        a = math.radians(i * 30); d.text((c + math.sin(a) * c * 0.66, c - math.cos(a) * c * 0.66), str(i), font=JAK(54), fill="#3b3226", anchor="mm")
    simpan(im, "jam_muka.png")


def angka_jam():
    """Angka jam hitung digital 0:00 … 2:45 (5c) — merah menyala di latar hitam."""
    for i, dtk in enumerate(range(0, 180, 15)):
        im = Image.new("RGB", (640, 256), "#0a0606"); d = ImageDraw.Draw(im)
        d.text((320, 128), f"{dtk // 60}:{dtk % 60:02d}", font=COUR(210), fill="#ff4a2a", anchor="mm")
        simpan(im, f"hitung_{i:02d}.png")
    im = Image.new("RGB", (640, 256), "#061008"); d = ImageDraw.Draw(im)
    d.text((320, 128), "TERKIRIM", font=JAK(112), fill="#49f08a", anchor="mm"); simpan(im, "hitung_kirim.png")


def daftar_kontak():
    for nama, judul, isi in (("kontak_pasifik.png", "PACIFIC OCEAN", True), ("kontak_hindia.png", "INDIAN OCEAN", False)):
        im = kertas(900, 1200, "#f6f1e2", seed=len(judul), bintik=1200); d = ImageDraw.Draw(im); r = random.Random(len(judul))
        d.text((450, 60), "CONTACT LIST", font=COUR(44), fill="#6a5e4a", anchor="ma")
        d.text((450, 120), judul, font=JAK(78), fill="#26221c", anchor="ma")
        d.line([(60, 230), (840, 230)], fill="#26221c", width=6)
        for i in range(15):
            y = 280 + i * 58
            d.line([(60, y + 44), (840, y + 44)], fill="#b9b09a", width=3)
            if isi:
                d.rectangle((70, y + 8, 70 + r.randint(190, 330), y + 30), fill="#3a3530")
                d.rectangle((520, y + 8, 520 + r.randint(180, 290), y + 30), fill="#5a544c")
        simpan(im, nama)


def seismogram():
    """Kertas perekam: garis tenang di kiri (u<0,55), lalu lonjakan besar. Kertas bergeser ke −X melewati jarum."""
    W, H = 3000, 420
    im = kertas(W, H, "#f4efe0", seed=4, bintik=2500); d = ImageDraw.Draw(im); r = random.Random(4)
    for x in range(0, W, 60): d.line([(x, 0), (x, H)], fill="#d9d2bd", width=2)
    for y in range(30, H, 60): d.line([(0, y), (W, y)], fill="#d9d2bd", width=2)
    pts = []
    for x in range(0, W, 3):
        u = x / W
        amp = 5 if u < 0.55 else (5 + 190 * min(1, (u - 0.55) / 0.035)) * math.exp(-(max(0, u - 0.6)) * 2.2)
        pts.append((x, H / 2 + amp * math.sin(x * (0.11 if u < 0.55 else 0.33)) * r.uniform(0.55, 1.0)))
    d.line(pts, fill="#1d1a16", width=4, joint="curve")
    simpan(im, "seismogram.png")
    im = Image.new("RGB", (640, 480), "#06140a"); d = ImageDraw.Draw(im)      # layar monitor tabung: jejak hijau
    for k in range(4):
        y0 = 70 + k * 110; pts = [(x, y0 + (4 + (60 if x > 380 else 0) * math.exp(-(x - 380) / 160)) * math.sin(x * 0.35 + k) * r.uniform(0.5, 1)) for x in range(20, 620, 4)]
        d.line(pts, fill="#52f07a", width=3)
    simpan(im, "layar_seismo.png")


def kalender_26():
    W, H = 600, 800
    im = kertas(W, H, "#f8f4ea", seed=26, bintik=700); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill="#c8241f"); d.text((W // 2, 75), "KALENDER", font=JAK(70), fill="#ffffff", anchor="mm")
    d.text((W // 2, 430), "26", font=JAK(400), fill="#26221c", anchor="mm")
    d.text((W // 2, 700), "uji sirine 10.00", font=COUR(46), fill="#c8241f", anchor="mm")
    simpan(im, "kalender_26.png")


def papan_warung():
    W, H = 1400, 360
    im = Image.new("RGB", (W, H), "#f2d24a"); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, W - 10, H - 10), outline="#2f7a4a", width=18)
    d.text((W // 2, 130), "WARUNG", font=JAK(120), fill="#2f7a4a", anchor="mm")
    d.text((W // 2, 262), "ES KELAPA MUDA", font=JAK(96), fill="#c8241f", anchor="mm")
    simpan(im, "papan_warung.png")


if __name__ == "__main__":
    POLY = daratan()
    rambu(-1, "rambu_kiri.png"); rambu(1, "rambu_kanan.png"); rambu_kumpul()
    peta_peta(); label_tempat(); jam_muka(); angka_jam(); daftar_kontak(); seismogram(); kalender_26(); papan_warung()
