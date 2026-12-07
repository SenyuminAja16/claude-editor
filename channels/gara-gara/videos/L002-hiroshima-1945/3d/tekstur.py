"""Tekstur 2D L002 Hiroshima: peta kertas era 1940-an (navigator B-29, meja peta Asia & Pasifik), halaman buku catatan tahun,
dokumen ketikan. Garis pantai dari library/hf-base/assets/data/countries-50m.json (Natural Earth, domain publik, TopoJSON).
python3 -I tekstur.py → ./tekstur/*.png
"""
import os, json, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
NOTO = "/usr/share/fonts/truetype/noto/"
SERIF = lambda px: ImageFont.truetype(NOTO + "NotoSerif-Bold.ttf", px)
SERIF_R = lambda px: ImageFont.truetype(NOTO + "NotoSerif-Regular.ttf", px)
SERIF_I = lambda px: ImageFont.truetype(NOTO + "NotoSerif-Italic.ttf", px)
MONO = lambda px: ImageFont.truetype(NOTO + "NotoSansMono-Bold.ttf", px)
MONO_R = lambda px: ImageFont.truetype(NOTO + "NotoSansMono-Regular.ttf", px)


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


# ---------------------------------------------------------------- TopoJSON → poligon (lon, lat)
_TOPO = json.load(open(os.path.join(ROOT, "library/hf-base/assets/data/countries-50m.json")))
_SC, _TR = _TOPO["transform"]["scale"], _TOPO["transform"]["translate"]
_ARCS = []
for arc in _TOPO["arcs"]:
    x = y = 0; pts = []
    for dx, dy in arc:
        x += dx; y += dy; pts.append((x * _SC[0] + _TR[0], y * _SC[1] + _TR[1]))
    _ARCS.append(pts)


def _cincin(idx):
    out = []
    for i in idx:
        a = _ARCS[i] if i >= 0 else _ARCS[~i][::-1]
        out.extend(a if not out else a[1:])
    return out


def _poligon(obj="land"):
    """Daftar cincin luar (lon, lat) daratan (obj='land') atau tiap negara (obj='countries', dengan nama)."""
    hasil = []
    for g in _TOPO["objects"][obj]["geometries"]:
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]] if g["type"] == "Polygon" else []
        for p in polys:
            hasil.append((g.get("properties", {}).get("name", ""), [_cincin(r) for r in p]))
    return hasil


LAND = _poligon("land")
NEGARA = _poligon("countries")


def kertas(W, H, dasar=(226, 211, 176), seed=1, noda=40):
    """Kertas peta tua: warna dasar + serat + noda kopi + tepi menggelap."""
    rr = random.Random(seed)
    im = Image.new("RGB", (W, H), dasar)
    px = im.load()
    n = Image.effect_noise((W // 4, H // 4), 28).resize((W, H), Image.BICUBIC)
    im = Image.blend(im, Image.merge("RGB", (n, n, n)).point(lambda v: v * 0.9), 0.08)
    d = ImageDraw.Draw(im, "RGBA")
    for _ in range(noda):
        x, y, r = rr.uniform(0, W), rr.uniform(0, H), rr.uniform(W * 0.01, W * 0.07)
        d.ellipse([x - r, y - r, x + r, y + r], fill=(120, 90, 50, rr.randint(2, 8)))
    v = Image.new("L", (W, H), 0); dv = ImageDraw.Draw(v)
    for k in range(40):
        dv.rectangle([k * W / 160, k * H / 160, W - k * W / 160, H - k * H / 160], outline=int(255 * (1 - k / 40) ** 2))
    v = v.filter(ImageFilter.GaussianBlur(W / 60))
    gelap = Image.new("RGB", (W, H), (90, 66, 38))
    return Image.composite(gelap, im, v.point(lambda a: int(a * 0.55)))


def peta(nama, lon0, lon1, lat0, lat1, W=2400, laut=(196, 206, 196), darat=(226, 208, 168), batas=True, grid=5,
         label=(), kota=(), lingkar=(), panah=(), seed=3, judul=None, geser360=False):
    H = int(W * (lat1 - lat0) / (lon1 - lon0) / math.cos(math.radians((lat0 + lat1) / 2)))
    im = kertas(W, H, laut, seed=seed)
    d = ImageDraw.Draw(im, "RGBA")
    def P(lon, lat):
        if geser360 and lon < -30: lon += 360      # Amerika & ujung Chukotka ke kanan; Eropa/Afrika tetap
        return ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)
    def gambar(rings, isi, garis, tebal):
        for k, ring in enumerate(rings):
            pts = [P(*p) for p in ring]
            xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
            if max(xs) < -50 or min(xs) > W + 50 or max(ys) < -50 or min(ys) > H + 50: continue
            d.polygon(pts, fill=isi if k == 0 else laut, outline=None)
            d.line(pts + [pts[0]], fill=garis, width=tebal)
    # garis pantai berganda (gaya peta lama): bayangan biru di laut
    for _, rings in LAND:
        for ring in rings[:1]:
            pts = [P(*p) for p in ring]
            d.line(pts + [pts[0]], fill=(120, 150, 150, 90), width=max(6, W // 220))
    for _, rings in LAND: gambar(rings, darat, (70, 52, 34, 255), max(2, W // 900))
    if batas:
        for _, rings in NEGARA:
            for ring in rings[:1]:
                pts = [P(*p) for p in ring]
                for i in range(0, len(pts) - 1, 2):
                    d.line([pts[i], pts[i + 1]], fill=(110, 70, 50, 120), width=max(1, W // 1600))
    # garis lintang/bujur tipis
    for lo in range(int(math.ceil(lon0 / grid) * grid), int(lon1) + 1, grid):
        x = P(lo if lo <= 180 or not geser360 else lo - 360, 0)[0]
        d.line([(x, 0), (x, H)], fill=(90, 70, 50, 55), width=1)
    for la in range(int(math.ceil(lat0 / grid) * grid), int(lat1) + 1, grid):
        y = P(lon0, la)[1]; d.line([(0, y), (W, y)], fill=(90, 70, 50, 55), width=1)
    for teks, lon, lat, px in label:
        x, y = P(lon, lat); f = SERIF_I(px)
        d.text((x, y), teks, font=f, fill=(70, 46, 30, 210), anchor="mm")
    for teks, lon, lat in kota:
        x, y = P(lon, lat); r = W / 260
        d.ellipse([x - r, y - r, x + r, y + r], fill=(40, 30, 20, 255))
        d.text((x + r * 2, y - r * 1.5), teks, font=SERIF_R(int(W / 80)), fill=(40, 30, 20, 255), anchor="lm")
    for lon, lat, rad in lingkar:                               # lingkaran pensil merah tangan (tiga kali, tak rapi)
        x, y = P(lon, lat); rr = random.Random(int(lon * 10))
        for k in range(3):
            r = W * rad * (1 + rr.uniform(-0.06, 0.06))
            d.arc([x - r + rr.uniform(-3, 3), y - r * 0.85, x + r, y + r * 0.85], rr.uniform(0, 40), 360 + rr.uniform(-30, 20),
                  fill=(178, 34, 34, 200), width=max(3, W // 500))
    for (a, b) in panah:
        (x0, y0), (x1, y1) = P(*a), P(*b)
        d.line([(x0, y0), (x1, y1)], fill=(150, 30, 30, 200), width=W // 300)
    if judul:
        d.text((W * 0.04, H * 0.05), judul, font=SERIF(int(W / 45)), fill=(60, 40, 25, 220))
    simpan(im, nama)


def peta_navigator():
    """1f: peta navigasi Jepang selatan, tiga kota dilingkari pensil merah (Hiroshima, Kokura, Nagasaki)."""
    peta("peta_navigator.png", 127.0, 141.5, 29.5, 38.5, W=2400, laut=(214, 220, 206), darat=(232, 220, 188), grid=1,
         kota=(("HIROSHIMA", 132.46, 34.39), ("KOKURA", 130.88, 33.88), ("NAGASAKI", 129.87, 32.75)),
         lingkar=((132.46, 34.39, 0.035), (130.88, 33.88, 0.03), (129.87, 32.75, 0.03)), seed=11)


def peta_asia():
    """Meja peta 2h/3j/3k: Asia Timur & Hindia Belanda, label nama tempat zaman itu (bahasa Indonesia)."""
    peta("peta_asia.png", 88.0, 152.0, -12.0, 50.0, W=3000, grid=10, seed=5,
         label=(("JEPANG", 138.5, 37.5, 60), ("MANCHURIA", 125.5, 45.5, 58), ("TIONGKOK", 108.0, 32.0, 72),
                ("INDOCINA", 105.5, 15.5, 48), ("HINDIA BELANDA", 112.0, -3.5, 60), ("FILIPINA", 123.0, 13.0, 40),
                ("Samudra Pasifik", 145.0, 20.0, 50)))


def peta_pasifik():
    """Meja peta 2j/3l/6c: Pasifik dari Jepang sampai pantai barat Amerika (Hawaii di tengah)."""
    peta("peta_pasifik.png", 100.0, 250.0, -10.0, 55.0, W=3600, grid=10, seed=7, geser360=True, batas=False,
         label=(("JEPANG", 138.0, 40.0, 60), ("AMERIKA SERIKAT", -118.0, 44.0, 64), ("HAWAII", -157.0, 23.5, 44),
                ("SAMUDRA PASIFIK", 175.0, 28.0, 80), ("HINDIA BELANDA", 114.0, -2.0, 48), ("TIONGKOK", 110.0, 33.0, 60)))


def halaman_tahun():
    """1h: halaman buku catatan navigator berangka tahun 1945 → 1931 (satu gambar per tahun)."""
    for th in range(1931, 1946):
        im = kertas(900, 1200, (236, 228, 205), seed=th, noda=12); d = ImageDraw.Draw(im, "RGBA")
        for k in range(26): d.line([(60, 200 + k * 38), (840, 200 + k * 38)], fill=(110, 140, 170, 90), width=2)
        d.line([(140, 0), (140, 1200)], fill=(190, 80, 80, 110), width=3)
        d.text((450, 110), str(th), font=SERIF(170), fill=(40, 32, 28, 235), anchor="mm")
        rr = random.Random(th)
        for k in range(18):                                    # coretan tulisan tangan tak terbaca
            y = 236 + k * 38; x = 170
            while x < 800:
                w = rr.randint(30, 110); d.line([(x, y), (x + w, y - rr.randint(0, 6))], fill=(50, 50, 70, 120), width=3); x += w + 18
        simpan(im, f"tahun_{th}.png")


def langit_jendela():
    """Langit malam di balik jendela B-29 (pemilik 2026-11-22: navy hampir hitam, bintang, bulan kecil — bukan neon) + awan RGBA."""
    W, H = 1600, 1000; rr = random.Random(21)
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(6 + 14 * t), int(9 + 18 * t), int(20 + 26 * t)))
    for _ in range(420):
        x, y = rr.uniform(0, W), rr.uniform(0, H * 0.8); b = rr.randint(90, 230); r = rr.choice((0.6, 0.8, 1.2))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(b, b, min(255, b + 10)))
    halo = Image.new("L", (W, H), 0); ImageDraw.Draw(halo).ellipse([1040, 140, 1300, 400], fill=60)
    halo = halo.filter(ImageFilter.GaussianBlur(60))
    im = Image.composite(Image.new("RGB", (W, H), (70, 80, 105)), im, halo)
    d = ImageDraw.Draw(im); d.ellipse([1135, 235, 1205, 305], fill=(232, 230, 214))
    d.ellipse([1150, 250, 1168, 266], fill=(205, 203, 190)); d.ellipse([1176, 272, 1188, 284], fill=(210, 208, 195))
    simpan(im, "langit_jendela.png")
    aw = Image.new("RGBA", (2400, 1000), (0, 0, 0, 0)); da = ImageDraw.Draw(aw)
    for _ in range(140):
        x, y = rr.uniform(0, 2400), rr.gauss(560, 110); rx, ry = rr.uniform(60, 220), rr.uniform(30, 80); g = rr.randint(70, 115)
        da.ellipse([x - rx, y - ry, x + rx, y + ry], fill=(g, g + 4, g + 14, rr.randint(120, 220)))
    aw = aw.filter(ImageFilter.GaussianBlur(14))
    simpan(aw, "awan_jendela.png")


def label_peti():
    """Stensil peti kayu 1931: 満洲 (Manchuria) + 'MANCHURIA', cat hitam pudar di papan."""
    CJK = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", 230, index=0)
    im = Image.new("RGBA", (800, 560), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((400, 220), "満洲", font=CJK, fill=(236, 230, 214, 235), anchor="mm")
    d.text((400, 450), "MANCHURIA", font=MONO(96), fill=(236, 230, 214, 235), anchor="mm")
    rr = random.Random(2); px = im.load()
    for _ in range(9000):                                   # cat pudar/terkelupas
        x, y = rr.randrange(800), rr.randrange(560); r, g, b, a = px[x, y]
        if a: px[x, y] = (r, g, b, int(a * rr.uniform(0.1, 0.7)))
    simpan(im, "label_manchuria.png")


def label_meja():
    """Label kertas kecil di meja peta (tulisan tangan tinta / ketik), digantung tali: JEPANG, JERMAN, ITALIA, VIETNAM, dst."""
    for teks, slug, warna in (("JEPANG", "jepang", (150, 30, 30)), ("JERMAN", "jerman", (30, 30, 30)), ("ITALIA", "italia", (30, 90, 50)),
                              ("VIETNAM", "vietnam", (30, 30, 30)), ("HINDIA BELANDA", "hindia", (30, 30, 30)),
                              ("MUNDUR?", "mundur", (30, 30, 30)), ("CARI MINYAK?", "minyak", (150, 30, 30))):
        W = 260 + 64 * len(teks)
        im = kertas(W, 300, (238, 230, 208), seed=len(teks), noda=4); d = ImageDraw.Draw(im, "RGBA")
        d.rectangle([8, 8, W - 9, 291], outline=(90, 70, 50, 180), width=6)
        d.ellipse([34, 122, 70, 158], outline=(90, 70, 50, 220), width=6)        # lubang tali
        d.text((W / 2 + 26, 150), teks, font=SERIF(110), fill=(*warna, 240), anchor="mm")
        simpan(im, f"label_{slug}.png")


def bendera_as():
    """Bendera kecil AS 1941 (48 bintang disederhanakan jadi titik) untuk pion kapal di meja peta."""
    W, H = 380, 200; im = Image.new("RGB", (W, H), (240, 236, 226)); d = ImageDraw.Draw(im)
    for k in range(13):
        if k % 2 == 0: d.rectangle([0, k * H / 13, W, (k + 1) * H / 13], fill=(178, 34, 52))
    d.rectangle([0, 0, W * 0.4, H * 7 / 13], fill=(40, 50, 100))
    for i in range(8):
        for j in range(6):
            x, y = 10 + i * 18.5, 9 + j * 17; d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=(240, 236, 226))
    simpan(im, "bendera_as.png")


def pom():
    """Perumpamaan motor & pom bensin: stiker JEPANG (tangki), papan AMERIKA (pompa), muka jarum bensin E–F."""
    im = Image.new("RGBA", (700, 260), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([6, 6, 694, 254], 40, fill=(244, 240, 230, 255), outline=(170, 30, 30, 255), width=14)
    d.text((350, 132), "JEPANG", font=SERIF(140), fill=(170, 30, 30, 255), anchor="mm")
    simpan(im, "stiker_jepang.png")
    im = Image.new("RGB", (900, 300), (30, 52, 110)); d = ImageDraw.Draw(im)
    d.rectangle([12, 12, 888, 288], outline=(236, 230, 214), width=12)
    d.text((450, 156), "AMERIKA", font=SERIF(170), fill=(236, 230, 214), anchor="mm")
    for k in range(5): d.ellipse([60 + k * 190 - 7, 34 - 7, 60 + k * 190 + 7, 34 + 7], fill=(236, 230, 214))
    simpan(im, "papan_amerika.png")
    W = 600; im = Image.new("RGB", (W, W), (236, 228, 205)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, W - 10, W - 10], outline=(30, 30, 30), width=16)
    c = W / 2
    for k in range(9):                                     # garis skala busur atas (−60°…+60°)
        a = math.radians(210 - k * 30)                     # E (210°) … F (−30°)
        r0, r1 = (180, 240) if k % 4 == 0 else (205, 240)
        d.line([(c + r0 * math.cos(a), c - r0 * math.sin(a)), (c + r1 * math.cos(a), c - r1 * math.sin(a))], fill=(30, 30, 30), width=12 if k % 4 == 0 else 6)
    d.text((c + 150 * math.cos(math.radians(210)), c - 150 * math.sin(math.radians(210))), "E", font=SERIF(90), fill=(170, 30, 30), anchor="mm")
    d.text((c + 150 * math.cos(math.radians(-30)), c - 150 * math.sin(math.radians(-30))), "F", font=SERIF(90), fill=(30, 30, 30), anchor="mm")
    d.text((c, c + 150), "BENSIN", font=SERIF(50), fill=(60, 50, 40), anchor="mm")
    simpan(im, "jarum_bensin.png")


def kantor():
    """Ruang kerja 1941: dokumen ketikan (baris tak terbaca), cap DIBEKUKAN, pemandangan taman di jendela, lukisan pemandangan."""
    for k in range(3):
        rr = random.Random(30 + k)
        im = kertas(850, 1100, (240, 236, 224), seed=30 + k, noda=3); d = ImageDraw.Draw(im, "RGBA")
        d.rectangle([300, 80, 550, 96], fill=(40, 40, 40, 200))            # kop: garis tebal & lambang bulat
        d.ellipse([395, 120, 455, 180], outline=(40, 40, 40, 200), width=5)
        y = 230
        while y < 900:
            x = 90 if (y // 34) % 7 else 130
            while x < 760:
                w = rr.randint(18, 90)
                if x + w > 760: break
                d.rectangle([x, y, x + w, y + 9], fill=(50, 50, 50, rr.randint(150, 210))); x += w + 12
            y += 34
        d.line([(480, 990), (760, 990)], fill=(40, 40, 40, 200), width=3)
        if k == 0:                                         # tanda tangan cakar ayam
            pts = [(500 + i * 9, 975 - 25 * math.sin(i * 0.9) * rr.uniform(0.4, 1)) for i in range(28)]
            d.line(pts, fill=(20, 30, 80, 230), width=4)
        simpan(im, f"dokumen{k}.png")
    im = Image.new("RGBA", (900, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([10, 10, 890, 310], outline=(178, 30, 36, 230), width=16)
    d.text((450, 165), "DIBEKUKAN", font=MONO(150), fill=(178, 30, 36, 230), anchor="mm")
    rr = random.Random(9); px = im.load()
    for _ in range(26000):
        x, y = rr.randrange(900), rr.randrange(320); r, g, b, a = px[x, y]
        if a: px[x, y] = (r, g, b, int(a * rr.uniform(0.2, 1.0)))
    simpan(im, "cap_dibekukan.png")
    W, H = 1200, 900; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):                                     # langit siang → rumput
        t = y / H
        c = (int(170 + 60 * t), int(205 + 30 * t), int(235 - 10 * t)) if t < 0.55 else (int(110 - 30 * (t - .55)), int(150 - 30 * (t - .55)), int(80 - 20 * (t - .55)))
        d.line([(0, y), (W, y)], fill=c)
    rr = random.Random(4)
    for k in range(30):
        x, y, r = rr.uniform(-50, W + 50), rr.uniform(380, 520), rr.uniform(50, 120)
        d.ellipse([x - r, y - r * 1.2, x + r, y + r * 0.6], fill=(rr.randint(50, 80), rr.randint(95, 125), rr.randint(45, 65)))
    d.rectangle([0, 600, W, 640], fill=(196, 186, 160))                    # jalan setapak
    im = im.filter(ImageFilter.GaussianBlur(5)); simpan(im, "taman_jendela.png")
    W, H = 900, 640; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        t = y / H; d.line([(0, y), (W, y)], fill=(int(200 - 70 * t), int(180 - 40 * t), int(140 - 60 * t)))
    d.polygon([(0, 420), (200, 260), (380, 380), (560, 220), (900, 400), (900, 640), (0, 640)], fill=(90, 100, 70))
    d.polygon([(0, 520), (300, 470), (620, 520), (900, 480), (900, 640), (0, 640)], fill=(70, 80, 50))
    im = im.filter(ImageFilter.GaussianBlur(3)); simpan(im, "lukisan.png")


def bendera_nl():
    im = Image.new("RGB", (450, 300)); d = ImageDraw.Draw(im)
    for k, c in enumerate(((174, 28, 40), (240, 236, 226), (33, 70, 139))):
        d.rectangle([0, k * 100, 450, (k + 1) * 100], fill=c)
    simpan(im, "bendera_nl.png")


def lab39():
    """Ruang ilmuwan 1939: papan tulis berumus + inti atom membelah, koran peta Eropa (panah Jerman, tanpa simbol), surat bertanda tangan
    (frasa 'bombs of a new type' disorot), pemandangan kota malam di jendela, label kotak U."""
    # papan tulis
    W, H = 2000, 1000; rr = random.Random(39)
    im = Image.new("RGB", (W, H), (38, 58, 46)); n = Image.effect_noise((W // 4, H // 4), 22).resize((W, H), Image.BICUBIC)
    im = Image.blend(im, Image.merge("RGB", (n, n, n)), 0.06); d = ImageDraw.Draw(im, "RGBA")
    for _ in range(60):                                          # bekas hapusan
        x, y = rr.uniform(0, W), rr.uniform(0, H)
        d.ellipse([x - 160, y - 40, x + 160, y + 40], fill=(200, 210, 200, rr.randint(4, 10)))
    kapur = (236, 236, 226, 225)
    baris = ["E = mc²", "²³⁵U + n  →  ¹⁴¹Ba + ⁹²Kr + 3n", "Δm = 0.2 u  ≈  200 MeV", "n → 2n → 4n → 8n …", "k > 1 ?"]
    for k, t in enumerate(baris):
        d.text((90 + (k % 2) * 40, 90 + k * 150), t, font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf", 80 if k else 112), fill=kapur)
    cx, cy = 1520, 420                                           # inti atom membelah
    for i in range(26):
        a = rr.uniform(0, 6.28); r = rr.uniform(0, 120)
        d.ellipse([cx + r * math.cos(a) - 26, cy + r * math.sin(a) - 26, cx + r * math.cos(a) + 26, cy + r * math.sin(a) + 26], outline=kapur, width=5)
    d.line([(1220, 420), (1370, 420)], fill=kapur, width=7); d.polygon([(1370, 400), (1400, 420), (1370, 440)], fill=kapur)
    d.text((1180, 380), "n", font=SERIF_I(70), fill=kapur, anchor="rm")
    for dy in (-1, 1):
        d.line([(1680, 420 + dy * 30), (1820, 420 + dy * 220)], fill=kapur, width=6)
        d.ellipse([1800, 400 + dy * 220 - 70, 1940, 400 + dy * 220 + 70], outline=kapur, width=6)
    for k in range(3):
        a = -0.4 + k * 0.4; d.line([(1660, 420), (1660 + 200 * math.cos(a), 420 + 200 * math.sin(a))], fill=kapur, width=4)
    d.rectangle([0, 0, W, H], outline=(92, 64, 40), width=36)
    simpan(im, "papan_rumus.png")
    # koran: kop, judul, peta Eropa dengan panah dari Jerman
    peta("_eropa_koran.png", -10, 40, 35, 62, W=900, laut=(206, 206, 198), darat=(232, 228, 214), batas=True, grid=10,
         panah=(((13.4, 52.5), (21.0, 52.2)), ((13.4, 52.5), (16.4, 48.2)), ((13.4, 52.5), (14.4, 50.1))), seed=5)
    W, H = 1100, 1500
    im = kertas(W, H, (226, 222, 206), seed=41, noda=6); d = ImageDraw.Draw(im, "RGBA")
    d.text((W / 2, 80), "THE EVENING CHRONICLE", font=SERIF(76), fill=(25, 25, 25, 255), anchor="mm")
    d.line([(40, 130), (W - 40, 130)], fill=(25, 25, 25), width=4); d.line([(40, 142), (W - 40, 142)], fill=(25, 25, 25), width=2)
    d.text((W / 2, 220), "EUROPE ON THE BRINK", font=SERIF(84), fill=(15, 15, 15, 255), anchor="mm")
    d.text((W / 2, 300), "Germany masses troops on its borders", font=SERIF_I(40), fill=(30, 30, 30, 255), anchor="mm")
    pe = Image.open(os.path.join(OUT, "_eropa_koran.png")).convert("L").convert("RGB").resize((700, 560))
    im.paste(pe, (60, 360)); d.rectangle([60, 360, 760, 920], outline=(30, 30, 30), width=3)
    G_ = lambda lon, lat: (60 + (lon + 10) / 50 * 700, 360 + (62 - lat) / 27 * 560)
    for tujuan in ((21.0, 52.2), (16.4, 48.2), (14.4, 50.1), (19.5, 54.5)):
        (x0, y0), (x1, y1) = G_(13.4, 52.5), G_(*tujuan)
        d.line([(x0, y0), (x1, y1)], fill=(10, 10, 10, 255), width=12)
        a = math.atan2(y1 - y0, x1 - x0)
        d.polygon([(x1 + 22 * math.cos(a), y1 + 22 * math.sin(a)), (x1 + 18 * math.cos(a + 2.3), y1 + 18 * math.sin(a + 2.3)),
                   (x1 + 18 * math.cos(a - 2.3), y1 + 18 * math.sin(a - 2.3))], fill=(10, 10, 10, 255))
    d.text(G_(10.0, 51.0), "GERMANY", font=SERIF(26), fill=(10, 10, 10, 255), anchor="mm")
    for col in (0, 1):
        x0 = 800
        for y in range(380 if col == 0 else 380, 1440, 26):
            if col == 0 and y < 950: continue
            xe = (520 if col == 0 else 1040) - rr.randint(0, 40)
            d.line([(x0 if col else 60, y), (xe if col == 0 else W - 60, y)], fill=(70, 70, 70, 170), width=7)
    simpan(im, "koran_eropa.png")
    # surat
    W, H = 1700, 2200
    im = kertas(W, H, (242, 238, 226), seed=42, noda=4); d = ImageDraw.Draw(im, "RGBA")
    f = MONO_R(40); y = 140
    for t in ("Albert Einstein", "Old Grove Rd.", "Peconic, Long Island", "", "August 2nd, 1939", "", "F.D. Roosevelt,",
              "President of the United States,", "White House", "Washington, D.C.", "", "Sir:"):
        d.text((160, y), t, font=f, fill=(30, 30, 30, 235)); y += 58
    y += 30
    teks = ["Some recent work by E.Fermi and L. Szilard, which has", "been communicated to me in manuscript, leads me to expect",
            "that the element uranium may be turned into a new and", "important source of energy in the immediate future.", "",
            "This new phenomenon would also lead to the construction", "of bombs, and it is conceivable - though much less certain -",
            "that extremely powerful bombs of a new type may thus be", "constructed."]
    for t in teks:
        if "bombs of a new type" in t:
            i = t.index("extremely"); x0 = 160 + d.textlength(t[:i], font=f); x1 = 160 + d.textlength(t[:t.index(" may")], font=f)
            d.rectangle([x0 - 6, y - 4, x1 + 6, y + 50], fill=(250, 220, 60, 150))
        d.text((160, y), t, font=f, fill=(30, 30, 30, 235)); y += 58
    for _ in range(9):
        xe = 160 + rr.randint(900, 1380); d.line([(160, y + 22), (xe, y + 22)], fill=(60, 60, 60, 150), width=12); y += 58
    d.text((1000, y + 80), "Yours very truly,", font=f, fill=(30, 30, 30, 235))
    d.text((1020, y + 170), "A. Einstein", font=SERIF_I(92), fill=(20, 30, 90, 235))
    simpan(im, "surat_einstein.png")
    # jendela kota malam
    W, H = 1200, 900; im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for yy in range(H):
        t = yy / H; d.line([(0, yy), (W, yy)], fill=(int(20 + 20 * t), int(28 + 22 * t), int(60 + 20 * t)))
    for k in range(40):
        x = rr.uniform(-40, W); w = rr.uniform(60, 160); h = rr.uniform(200, 560)
        d.rectangle([x, H - h, x + w, H], fill=(14, 16, 26))
        for j in range(int(h // 40)):
            for i in range(int(w // 30)):
                if rr.random() < 0.35:
                    d.rectangle([x + 8 + i * 30, H - h + 12 + j * 40, x + 22 + i * 30, H - h + 30 + j * 40], fill=(255, 210, 130))
    d.ellipse([920, 90, 990, 160], fill=(240, 236, 210))
    simpan(im.filter(ImageFilter.GaussianBlur(3)), "kota_malam.png")
    im = Image.new("RGB", (400, 300), (230, 222, 196)); d = ImageDraw.Draw(im)
    d.rectangle([8, 8, 392, 292], outline=(40, 40, 40), width=8); d.text((200, 150), "U", font=SERIF(200), fill=(30, 30, 30), anchor="mm")
    simpan(im, "label_u.png")


def oval_extra():
    """Pemandangan jendela Ruang Oval: malam (1939) dan siang mendung dengan bendera setengah tiang (April 1945)."""
    src = Image.open(os.path.join(OUT, "taman_jendela.png")).convert("RGB")
    W, H = src.size
    malam = Image.blend(src, Image.new("RGB", (W, H), (10, 16, 40)), 0.82)
    d = ImageDraw.Draw(malam); rr = random.Random(7)
    for _ in range(14):
        x, y = rr.uniform(0, W), rr.uniform(380, 560); d.ellipse([x - 8, y - 8, x + 8, y + 8], fill=(255, 214, 140))
    simpan(malam.filter(ImageFilter.GaussianBlur(2)), "taman_malam.png")
    abu = src.convert("L").convert("RGB"); mendung = Image.blend(abu, Image.new("RGB", (W, H), (150, 156, 162)), 0.45)
    d = ImageDraw.Draw(mendung)
    d.rectangle([W * 0.62, 120, W * 0.62 + 10, 640], fill=(220, 220, 214))
    bd = Image.open(os.path.join(OUT, "bendera_as.png")).convert("RGB").resize((210, 120))
    mendung.paste(bd, (int(W * 0.62) + 10, 360))                 # setengah tiang
    simpan(mendung.filter(ImageFilter.GaussianBlur(2)), "taman_mendung_bendera.png")
    # map bersegel (sampul manila + segel lilin merah + cap TOP SECRET)
    im = kertas(900, 1200, (214, 190, 140), seed=8, noda=10); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([60, 60, 840, 1140], outline=(120, 90, 50, 200), width=6)
    d.text((450, 300), "TOP SECRET", font=MONO(110), fill=(170, 30, 30, 220), anchor="mm")
    d.text((450, 420), "S-1", font=MONO(90), fill=(40, 30, 20, 220), anchor="mm")
    d.ellipse([370, 760, 530, 920], fill=(150, 20, 24, 255)); d.ellipse([395, 785, 505, 895], outline=(110, 10, 14, 255), width=6)
    simpan(im, "map_bersegel.png")


def la_extra():
    """Papan peringatan gerbang Los Alamos & cetak biru (siluet luar bom saja, tanpa detail dalam)."""
    im = Image.new("RGB", (1200, 800), (236, 232, 220)); d = ImageDraw.Draw(im)
    d.rectangle([20, 20, 1180, 780], outline=(170, 30, 30), width=18)
    d.text((600, 150), "RESTRICTED AREA", font=SERIF(120), fill=(170, 30, 30), anchor="mm")
    d.text((600, 330), "U.S. ARMY", font=SERIF(96), fill=(30, 30, 30), anchor="mm")
    d.text((600, 480), "NO ADMITTANCE", font=SERIF(80), fill=(30, 30, 30), anchor="mm")
    d.text((600, 600), "WITHOUT PASS", font=SERIF(80), fill=(30, 30, 30), anchor="mm")
    im = Image.blend(im, kertas(1200, 800, (220, 214, 196), seed=4, noda=20), 0.25)
    simpan(im, "papan_peringatan.png")
    W, H = 1600, 1100
    im = Image.new("RGB", (W, H), (28, 70, 140)); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line([x, 0, x, H], fill=(46, 90, 160), width=1)
    for y in range(0, H, 40): d.line([0, y, W, y], fill=(46, 90, 160), width=1)
    g = (220, 232, 250)
    cx, cy = 640, 560
    d.ellipse([cx - 330, cy - 300, cx + 330, cy + 300], outline=g, width=6)          # badan bulat
    d.polygon([(cx + 300, cy - 120), (cx + 560, cy - 230), (cx + 560, cy + 230), (cx + 300, cy + 120)], outline=g, width=6)   # ekor kotak
    d.rectangle([cx + 540, cy - 240, cx + 600, cy + 240], outline=g, width=5)
    for k in (-1, 1):
        d.line([cx - 330, cy + k * 360, cx + 330, cy + k * 360], fill=g, width=3)
    d.line([cx - 330, cy + 340, cx - 330, cy + 380], fill=g, width=3); d.line([cx + 330, cy + 340, cx + 330, cy + 380], fill=g, width=3)
    d.text((cx, cy + 410), "60 in.", font=MONO_R(36), fill=g, anchor="mm")
    d.rectangle([1180, 900, 1580, 1080], outline=g, width=4)
    d.text((1380, 950), "PROJECT Y", font=MONO(44), fill=g, anchor="mm")
    d.text((1380, 1020), "SHEET 4 OF 12", font=MONO_R(30), fill=g, anchor="mm")
    d.text((60, 60), "ASSEMBLY  -  GENERAL OUTLINE", font=MONO(44), fill=g)
    simpan(im, "cetak_biru.png")


KOTA_KOMITE = (("TOKYO", 139.69, 35.69), ("YOKOHAMA", 139.64, 35.44), ("NIIGATA", 139.04, 37.92), ("OSAKA", 135.50, 34.69),
               ("KYOTO", 135.77, 35.01), ("HIROSHIMA", 132.46, 34.39), ("KOKURA", 130.88, 33.88), ("NAGOYA", 136.91, 35.18))
PJ = (128.3, 142.3, 30.6, 41.9, 2400)       # lon0, lon1, lat0, lat1, W peta komite (dipakai juga set_KOMITE untuk posisi kota)


def _pj(lon, lat, H):
    lon0, lon1, lat0, lat1, W = PJ
    return ((lon - lon0) / (lon1 - lon0) * W, (lat1 - lat) / (lat1 - lat0) * H)


def _lingkar(d, x, y, r, seed, warna=(178, 34, 34, 215), w=7):
    rr = random.Random(seed)
    for k in range(3):
        rk = r * (1 + rr.uniform(-0.07, 0.07))
        d.arc([x - rk + rr.uniform(-4, 4), y - rk * 0.85, x + rk, y + rk * 0.85], rr.uniform(0, 40), 360 + rr.uniform(-30, 20), fill=warna, width=w)


def komite():
    """9a–9g peta Jepang komite sasaran (varian: tanpa/1/5 lingkaran, Kyoto dicoret, Nagasaki ditambah pensil); papan tiga syarat;
    foto kuil Kyoto; 12g/12h perintah 25 Juli 1945 (teks publik) dengan frasa 'visual bombing' disorot."""
    lon0, lon1, lat0, lat1, W = PJ
    peta("peta_komite_0.png", lon0, lon1, lat0, lat1, W=W, laut=(206, 214, 204), darat=(234, 222, 190), grid=2, seed=21,
         kota=KOTA_KOMITE, label=(("JAPAN", 138.2, 37.0, 70), ("PACIFIC OCEAN", 140.5, 32.0, 52), ("SEA OF JAPAN", 134.5, 39.5, 52)),
         judul="TARGET COMMITTEE - APRIL 1945")
    base = Image.open(os.path.join(OUT, "peta_komite_0.png")).convert("RGB"); H = base.size[1]
    d0 = ImageDraw.Draw(base); x, y = _pj(129.87, 32.75, H); r = W / 260
    d0.ellipse([x - r, y - r, x + r, y + r], fill=(40, 30, 20)); simpan(base, "peta_komite_0.png")
    lima = ("HIROSHIMA", "KYOTO", "YOKOHAMA", "KOKURA", "NIIGATA")
    for n in (1, 5):
        im = base.copy(); d = ImageDraw.Draw(im, "RGBA")
        for k, nm in enumerate(lima[:n]):
            lon, lat = next((a, b) for t, a, b in KOTA_KOMITE if t == nm)
            _lingkar(d, *_pj(lon, lat, H), W * 0.028, seed=k)
        simpan(im, f"peta_komite_{n}.png")
    im = Image.open(os.path.join(OUT, "peta_komite_5.png")).convert("RGB"); d = ImageDraw.Draw(im, "RGBA")
    x, y = _pj(135.77, 35.01, H)
    d.line([(x - 95, y + 40), (x + 150, y - 30)], fill=(40, 40, 46, 235), width=11)
    d.line([(x - 90, y + 55), (x + 155, y - 14)], fill=(40, 40, 46, 200), width=7)
    simpan(im, "peta_komite_coret.png")
    d = ImageDraw.Draw(im, "RGBA"); x, y = _pj(129.87, 32.75, H)
    _lingkar(d, x, y, W * 0.028, seed=9)
    d.text((x + 30, y + 75), "NAGASAKI", font=SERIF_I(54), fill=(170, 30, 30, 235), anchor="lm")
    simpan(im, "peta_komite_nagasaki.png")
    # papan tulis: tiga syarat, ditulis satu per satu
    rr = random.Random(2)
    papan = Image.new("RGB", (2000, 1000), (34, 52, 42)); d = ImageDraw.Draw(papan)
    for _ in range(60):
        x, y = rr.uniform(0, 2000), rr.uniform(0, 1000); d.ellipse([x - 160, y - 30, x + 160, y + 30], fill=(40, 60, 48))
    papan = papan.filter(ImageFilter.GaussianBlur(18)); d = ImageDraw.Draw(papan)
    d.rectangle([0, 0, 1999, 999], outline=(90, 62, 40), width=30)
    d.text((110, 110), "TARGETS - REQUIREMENTS", font=SERIF_R(84), fill=(228, 228, 218))
    d.line([(110, 215), (1150, 215)], fill=(228, 228, 218), width=5)
    simpan(papan, "papan_syarat_0.png")
    baris = ("1.  LARGE URBAN AREA", "2.  CAN BE DAMAGED BY BLAST", "3.  NOT YET BOMBED")
    for k, b in enumerate(baris):
        d.text((130, 330 + k * 190), b, font=SERIF_R(96), fill=(232, 232, 222)); simpan(papan, f"papan_syarat_{k + 1}.png")
    # foto kuil kayu (sepia, generik: pagoda lima tingkat di antara pohon)
    im = Image.new("RGB", (800, 600), (196, 176, 140)); d = ImageDraw.Draw(im)
    for y in range(600): d.line([(0, y), (800, y)], fill=(int(214 - 40 * y / 600), int(198 - 46 * y / 600), int(160 - 50 * y / 600)))
    for k in range(9):
        x = 60 + k * 90; d.ellipse([x - 80, 330, x + 80, 520], fill=(92, 76, 56))
    cx = 400
    for t in range(5):
        w = 230 - t * 34; yb = 520 - t * 70
        d.rectangle([cx - w * 0.32, yb - 52, cx + w * 0.32, yb], fill=(70, 54, 38))
        d.polygon([(cx - w / 2, yb - 44), (cx + w / 2, yb - 44), (cx + w * 0.3, yb - 72), (cx - w * 0.3, yb - 72)], fill=(46, 34, 24))
    d.line([(cx, 170), (cx, 70)], fill=(46, 34, 24), width=8)
    for k in range(7): d.ellipse([cx - 10, 90 + k * 12, cx + 10, 98 + k * 12], outline=(46, 34, 24), width=3)
    d.rectangle([0, 520, 800, 600], fill=(150, 130, 100))
    im = im.filter(ImageFilter.GaussianBlur(1.5))
    bingkai = Image.new("RGB", (880, 680), (238, 232, 216)); bingkai.paste(im, (40, 40)); simpan(bingkai, "foto_kuil.png")
    # perintah 25 Juli 1945 (teks publik), dengan & tanpa stabilo
    teks = ["WAR DEPARTMENT", "WASHINGTON", "", "25 July 1945", "", "TO: General Carl Spaatz", "    Commanding General", "    United States Army Strategic Air Forces", "",
            "1. The 509 Composite Group, 20th Air Force will",
            "deliver its first special bomb as soon as weather",
            "will permit visual bombing after about 3 August",
            "1945 on one of the targets: Hiroshima, Kokura,",
            "Niigata and Nagasaki.", "", "2. Additional bombs will be delivered on the", "above targets as soon as made ready by the", "project staff.",
            "", "", "                       THOS. T. HANDY", "                       General, G.S.C.", "                       Acting Chief of Staff"]
    for nama, stabilo in (("perintah.png", False), ("perintah_stabilo.png", True)):
        im = kertas(1700, 2200, (240, 236, 222), seed=44, noda=4); d = ImageDraw.Draw(im, "RGBA")
        f = MONO_R(48)
        for k, t in enumerate(teks):
            y = 150 + k * 74
            if stabilo and k == 11:
                x0 = 150 + d.textlength("will permit ", font=f); x1 = x0 + d.textlength("visual bombing", font=f)
                d.rectangle([x0 - 6, y - 4, x1 + 6, y + 60], fill=(250, 226, 60, 150))
            d.text((150, y), t, font=f, fill=(30, 30, 34, 235))
        d.text((1250, 160), "TOP SECRET", font=MONO(64), fill=(170, 30, 30, 220))
        simpan(im, nama)
    im = Image.new("RGBA", (600, 120), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 599, 119], fill=(250, 226, 60, 140)); simpan(im, "stabilo.png")
    im = Image.new("RGBA", (900, 320), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([10, 10, 890, 310], outline=(178, 30, 36, 230), width=16)
    d.text((450, 165), "TOP SECRET", font=MONO(140), fill=(178, 30, 36, 230), anchor="mm")
    rr = random.Random(10); px = im.load()
    for _ in range(26000):
        x, y = rr.randrange(900), rr.randrange(320); r, g, b, a_ = px[x, y]
        if a_: px[x, y] = (r, g, b, int(a_ * rr.uniform(0.2, 1.0)))
    simpan(im, "cap_rahasia.png")
    im = Image.new("RGBA", (900, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(im); rr = random.Random(12)
    pts = [(40 + i * 30, 125 - 70 * math.sin(i * 0.8) * rr.uniform(0.4, 1)) for i in range(28)]
    d.line(pts, fill=(20, 30, 80, 235), width=9); simpan(im, "ttd.png")


def bendera_lain():
    """Bendera Inggris (Union Jack sederhana), Uni Soviet, Republik Tiongkok, Jepang."""
    im = Image.new("RGB", (600, 400), (240, 238, 232)); d = ImageDraw.Draw(im); d.ellipse([180, 80, 420, 320], fill=(188, 0, 45))
    simpan(im, "bendera_jp.png")
    im = Image.new("RGB", (600, 300), (1, 33, 105)); d = ImageDraw.Draw(im)
    for w, c in ((60, (255, 255, 255)), (20, (200, 16, 46))):
        d.line([(0, 0), (600, 300)], fill=c, width=w); d.line([(0, 300), (600, 0)], fill=c, width=w)
    d.rectangle([250, 0, 350, 300], fill=(255, 255, 255)); d.rectangle([0, 100, 600, 200], fill=(255, 255, 255))
    d.rectangle([270, 0, 330, 300], fill=(200, 16, 46)); d.rectangle([0, 120, 600, 180], fill=(200, 16, 46))
    simpan(im, "bendera_uk.png")
    im = Image.new("RGB", (600, 300), (204, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(95, 30), (102, 50), (124, 50), (106, 62), (113, 82), (95, 70), (77, 82), (84, 62), (66, 50), (88, 50)], outline=(255, 215, 0), width=3)
    d.arc([60, 80, 140, 160], 120, 400, fill=(255, 215, 0), width=10); d.line([(70, 160), (130, 95)], fill=(255, 215, 0), width=10)
    simpan(im, "bendera_su.png")
    im = Image.new("RGB", (600, 400), (254, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 300, 200], fill=(0, 0, 149))
    for k in range(12):
        a = k * math.pi / 6; d.polygon([(150 + 30 * math.cos(a - 0.2), 100 + 30 * math.sin(a - 0.2)), (150 + 80 * math.cos(a), 100 + 80 * math.sin(a)),
                                        (150 + 30 * math.cos(a + 0.2), 100 + 30 * math.sin(a + 0.2))], fill=(255, 255, 255))
    d.ellipse([105, 55, 195, 145], fill=(0, 0, 149)); d.ellipse([112, 62, 188, 138], fill=(255, 255, 255))
    simpan(im, "bendera_roc.png")


def potsdam():
    """10k telegram 'operated on this morning' (teks publik) & 12a–12c Deklarasi Potsdam (kutipan publik, frasa disorot)."""
    im = kertas(1700, 1100, (236, 226, 196), seed=51, noda=6); d = ImageDraw.Draw(im, "RGBA")
    d.rectangle([60, 60, 1640, 200], fill=(196, 170, 120, 120))
    d.text((850, 130), "WAR DEPARTMENT  -  CLASSIFIED MESSAGE CENTER", font=MONO(52), fill=(40, 36, 30, 230), anchor="mm")
    baris = ["TOP SECRET   OPERATIONAL PRIORITY", "", "OPERATED ON THIS MORNING. DIAGNOSIS NOT YET",
             "COMPLETE BUT RESULTS SEEM SATISFACTORY AND", "ALREADY EXCEED EXPECTATIONS.", "", "                                 HARRISON"]
    for k, t in enumerate(baris):
        d.text((120, 280 + k * 96), t, font=MONO(58) if k in (2, 3, 4) else MONO_R(50), fill=(28, 28, 30, 240))
    simpan(im, "telegram.png")
    teks = ["PROCLAMATION DEFINING TERMS", "FOR JAPANESE SURRENDER", "Issued at Potsdam, July 26, 1945", "",
            "We - the President of the United States, the", "President of the National Government of the",
            "Republic of China, and the Prime Minister of", "Great Britain ... have conferred and agree that",
            "Japan shall be given an opportunity to end this war.", "", "...", "",
            "13. We call upon the government of Japan to", "proclaim now the unconditional surrender of all",
            "Japanese armed forces ... The alternative for", "Japan is prompt and utter destruction."]
    for nama, stabilo in (("deklarasi.png", False), ("deklarasi_stabilo.png", True)):
        im = kertas(1700, 2200, (242, 238, 226), seed=52, noda=3); d = ImageDraw.Draw(im, "RGBA")
        for k, t in enumerate(teks):
            f = SERIF(64) if k < 2 else SERIF_I(46) if k == 2 else SERIF_R(52)
            y = 140 + k * 92 + (0 if k < 3 else 60)
            if stabilo and k == 15:
                x0 = 120 + d.textlength("Japan is ", font=f); x1 = x0 + d.textlength("prompt and utter destruction", font=f)
                d.rectangle([x0 - 6, y - 2, x1 + 6, y + 66], fill=(250, 226, 60, 150))
            d.text((850 if k < 3 else 120, y), t, font=f, fill=(28, 28, 32, 240), anchor="ma" if k < 3 else "la")
        simpan(im, nama)


def pers():
    """12e: dua kanji mokusatsu ditulis kuas (tahap 0/1/2) di kertas washi."""
    cjk = ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", 520, index=0)
    for n in range(3):
        im = kertas(1400, 900, (238, 230, 210), seed=61, noda=2); d = ImageDraw.Draw(im, "RGBA")
        for k, ch in enumerate("黙殺"[:n]):
            d.text((420 + k * 560, 450), ch, font=cjk, fill=(20, 18, 18, 245), anchor="mm")
        simpan(im.filter(ImageFilter.GaussianBlur(0.6)), f"mokusatsu_{n}.png")


def trin():
    """10c papan kayu tua bertuliskan JORNADA DEL MUERTO (cat putih pudar)."""
    rr = random.Random(16)
    im = Image.new("RGB", (1600, 500), (120, 92, 64)); d = ImageDraw.Draw(im)
    for k in range(5):
        y = k * 100; c = rr.randint(100, 140)
        d.rectangle([0, y, 1600, y + 96], fill=(c, int(c * 0.76), int(c * 0.54)))
        for _ in range(40):
            x = rr.uniform(0, 1600); d.line([(x, y + rr.uniform(5, 90)), (x + rr.uniform(60, 300), y + rr.uniform(5, 90))], fill=(c - 25, int((c - 25) * 0.76), int((c - 25) * 0.54)), width=2)
        d.line([(0, y + 97), (1600, y + 97)], fill=(50, 36, 24), width=5)
    t = Image.new("RGBA", im.size, (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
    dt.text((800, 250), "JORNADA DEL MUERTO", font=SERIF(150), fill=(236, 230, 214, 230), anchor="mm")
    px = t.load()
    for _ in range(60000):
        x, y = rr.randrange(1600), rr.randrange(500); r, g, b, a = px[x, y]
        if a: px[x, y] = (r, g, b, int(a * rr.uniform(0.0, 1.0)))
    im = im.convert("RGBA"); im.alpha_composite(t); simpan(im.convert("RGB"), "papan_jornada.png")


def hiro():
    """HIRO: papan nomor rumah (12i), papan tujuan trem, papan toko vertikal (9i/14b)."""
    cjk = lambda px: ImageFont.truetype("/usr/share/fonts/opentype/noto/NotoSerifCJK-Bold.ttc", px, index=0)
    rr = random.Random(45)
    im = Image.new("RGB", (600, 800), (236, 232, 220)); d = ImageDraw.Draw(im)
    d.rectangle([14, 14, 586, 786], outline=(40, 60, 120), width=16)
    d.text((300, 130), "広島市", font=cjk(110), fill=(40, 60, 120), anchor="mm")
    d.text((300, 250), "中島町", font=cjk(90), fill=(40, 60, 120), anchor="mm")
    d.text((300, 530), "12", font=SERIF(330), fill=(30, 30, 34), anchor="mm")
    px = im.load()
    for _ in range(9000):
        x, y = rr.randrange(600), rr.randrange(800); r, g, b = px[x, y]; k = rr.randint(-22, 6)
        px[x, y] = (max(0, r + k), max(0, g + k), max(0, b + k))
    simpan(im, "papan_nomor.png")
    im = Image.new("RGB", (800, 220), (24, 24, 26)); d = ImageDraw.Draw(im)
    d.text((400, 110), "広島駅", font=cjk(150), fill=(240, 236, 224), anchor="mm"); simpan(im, "trem_tujuan.png")
    for k, (t, bg, fg) in enumerate((("米", (120, 86, 52), (240, 232, 212)), ("茶", (40, 36, 30), (236, 226, 200)),
                                      ("薬", (232, 222, 196), (30, 28, 26)), ("本屋", (150, 40, 32), (244, 236, 220)))):
        im = Image.new("RGB", (300, 900), bg); d = ImageDraw.Draw(im)
        d.rectangle([10, 10, 290, 890], outline=tuple(max(0, c - 40) for c in bg), width=12)
        for j, ch in enumerate(t):
            d.text((150, 450 if len(t) == 1 else 270 + j * 360), ch, font=cjk(250), fill=fg, anchor="mm")
        simpan(im, f"papan_toko_{k}.png")


def tinian():
    """13d peta briefing Jepang selatan (tiga kota sasaran berlabel) · 13g tulisan ENOLA GAY (huruf hitam, latar transparan)."""
    peta("peta_briefing.png", 128.8, 134.6, 31.2, 35.6, W=2400, laut=(200, 210, 206), darat=(232, 220, 188), grid=1, seed=31,
         kota=(("HIROSHIMA", 132.46, 34.39), ("KOKURA", 130.88, 33.88), ("NAGASAKI", 129.87, 32.75)),
         label=(("KYUSHU", 130.9, 32.3, 60), ("HONSHU", 133.6, 34.95, 60)), judul="509TH COMPOSITE GROUP - 6 AUG 1945")
    im = Image.new("RGBA", (1600, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 210)
    d.text((800, 150), "ENOLA GAY", font=f, fill=(20, 20, 22, 255), anchor="mm"); simpan(im, "enola_gay.png")


def b29d():
    """15b kertas pesan sandi operator radio (huruf kelompok-lima, tulisan tangan pensil di bawahnya) ·
    17h/17i halaman buku catatan kopilot (coretan tangan tak terbaca, satu baris lebih tebal)."""
    rr = random.Random(45)
    im = kertas(1200, 900, (232, 226, 206), seed=45, noda=10); d = ImageDraw.Draw(im, "RGBA")
    d.text((80, 70), "RADIO LOG  -  6 AUG 45", font=MONO(44), fill=(40, 36, 34, 230))
    d.line([(80, 130), (1120, 130)], fill=(60, 60, 70, 140), width=3)
    abj = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    for b in range(5):
        y = 180 + b * 70
        for g in range(6):
            d.text((80 + g * 175, y), "".join(rr.choice(abj) for _ in range(5)), font=MONO_R(46), fill=(30, 30, 40, 225))
    for k in range(4):                                         # salinan pensil (coretan miring, tak terbaca)
        y = 560 + k * 70; x = 90
        while x < 1080:
            w = rr.randint(40, 140); d.line([(x, y), (x + w, y - rr.randint(0, 8))], fill=(70, 70, 80, 170), width=4); x += w + 22
    simpan(im, "sandi_radio.png")
    im = kertas(900, 1200, (238, 232, 212), seed=46, noda=8); d = ImageDraw.Draw(im, "RGBA")
    for k in range(26): d.line([(50, 160 + k * 40), (850, 160 + k * 40)], fill=(110, 140, 170, 90), width=2)
    for k in range(17):
        y = 196 + k * 40; x = 70; tebal = 6 if k == 13 else 3; ak = 200 if k == 13 else 120
        if k in (11, 12): continue
        while x < 820:
            w = rr.randint(30, 120); d.line([(x, y), (x + w, y - rr.randint(0, 7))], fill=(40, 40, 70, ak), width=tebal); x += w + 16
    simpan(im, "catatan_lewis.png")


def hiro_udara():
    """15c/15f/15j/17d: Hiroshima dari 9 km — delta tujuh sungai (koordinat SUNGAI set_HIRO), blok kota, jembatan T Aioi, kastel.
    Wilayah x −4000…4000, y −3500…4500 m → 2048 px (±4 m/px)."""
    N = 2048; rr = random.Random(77)
    P = lambda x, y: ((x + 4000) / 8000 * N, (4500 - y) / 8000 * N)
    m = N / 8000
    im = Image.new("RGB", (N, N), (122, 118, 92)); d = ImageDraw.Draw(im, "RGBA")
    for _ in range(900):                                       # petak sawah/ladang
        x, y = rr.uniform(-4000, 4000), rr.uniform(-3500, 4500); w, h = rr.uniform(60, 220), rr.uniform(60, 220)
        c = rr.choice(((118, 128, 84), (134, 128, 92), (104, 116, 78), (140, 136, 104)))
        d.rectangle([*P(x, y), *P(x + w, y - h)], fill=c)
    for _ in range(140):                                       # perbukitan utara/timur/barat
        x, y = rr.uniform(-4000, 4000), rr.uniform(2200, 4500)
        if rr.random() < 0.4: x, y = rr.choice((-1, 1)) * rr.uniform(2800, 4000), rr.uniform(-2000, 4500)
        r = rr.uniform(150, 500) * m; cx, cy = P(x, y)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=rr.choice(((66, 86, 56), (58, 78, 50), (74, 92, 60))))
    d.rectangle([*P(-4000, -2800), *P(4000, -3500)], fill=(58, 96, 124))   # laut (Teluk Hiroshima)
    sungai = [[(-260, 3200), (-160, 2000), (0, 1100)], [(0, 1100), (-700, 760), (-1250, -300), (-1450, -2800)],
              [(-450, 880), (-700, 0), (-820, -2800)], [(0, 1100), (-150, 300), (-300, -800), (-360, -2800)],
              [(-150, 300), (60, -500), (160, -2800)], [(0, 1100), (500, 500), (700, -400), (900, -2800)],
              [(320, 1400), (1300, 760), (1600, -400), (1720, -2800)]]
    lebar = [130, 120, 80, 95, 85, 90, 85]
    def dekat_sungai(x, y):
        best = 1e9
        for pts, w in zip(sungai, lebar):
            for (ax, ay), (bx, by) in zip(pts, pts[1:]):
                vx, vy = bx - ax, by - ay; t = max(0, min(1, ((x - ax) * vx + (y - ay) * vy) / (vx * vx + vy * vy)))
                best = min(best, math.hypot(ax + vx * t - x, ay + vy * t - y) - w / 2)
        return best
    for _ in range(26000):                                     # blok kota padat (atap kelabu-cokelat) di delta
        x, y = rr.uniform(-2300, 2600), rr.uniform(-2700, 2300)
        if math.hypot(x / 2500, (y + 200) / 2600) > 1.0 or dekat_sungai(x, y) < 12: continue
        w, h = rr.uniform(14, 40), rr.uniform(14, 40)
        c = rr.choice(((96, 92, 88), (112, 104, 96), (84, 80, 78), (128, 118, 104), (70, 68, 66), (140, 132, 118)))
        d.rectangle([*P(x, y), *P(x + w, y - h)], fill=c)
    for k in range(-24, 26):                                   # jalan (garis terang tipis)
        d.line([P(-2500, k * 110), P(2700, k * 110 + 60)], fill=(150, 144, 128, 90), width=1)
    for pts, w in zip(sungai, lebar):
        d.line([P(*q) for q in pts], fill=(66, 102, 112), width=max(2, int(w * m)), joint="curve")
        for q in pts: r = w * m / 2; cx, cy = P(*q); d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(66, 102, 112))
    for pts in sungai:                                         # jembatan
        for (ax, ay), (bx, by) in zip(pts, pts[1:]):
            L = math.hypot(bx - ax, by - ay)
            for t in [i / max(1, int(L / 650)) for i in range(1, max(1, int(L / 650)))]:
                x, y = ax + (bx - ax) * t, ay + (by - ay) * t; nx, ny = -(by - ay) / L, (bx - ax) / L
                d.line([P(x - nx * 80, y - ny * 80), P(x + nx * 80, y + ny * 80)], fill=(196, 190, 172), width=3)
    ax, ay = -150, 300                                         # jembatan T Aioi
    d.line([P(ax - 170, ay + 40), P(ax + 170, ay - 40)], fill=(226, 220, 204), width=6)
    d.line([P(ax, ay), P(ax - 40, ay - 190)], fill=(226, 220, 204), width=6)
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    simpan(im, "hiro_udara.png")


def fasad():
    """Fasad gedung modern (Hiroshima/Kokura masa kini): 6 lajur × 8 lantai per tekstur. a kaca biru, b beton krem, c apartemen berbalkon."""
    rr = random.Random(24)
    for nama, dinding, kaca, gaya in (("fasad_a.png", (176, 184, 190), (70, 96, 120), "kaca"), ("fasad_b.png", (214, 204, 186), (60, 72, 82), "beton"),
                                      ("fasad_c.png", (226, 222, 214), (84, 100, 112), "balkon")):
        W, H = 768, 1024; im = Image.new("RGB", (W, H), dinding); d = ImageDraw.Draw(im)
        bw, fh = W / 6, H / 8
        for f in range(8):
            for b_ in range(6):
                x0, y0 = b_ * bw, f * fh
                if gaya == "kaca":
                    c = tuple(max(0, min(255, v + rr.randint(-14, 14))) for v in kaca)
                    d.rectangle((x0 + 6, y0 + 10, x0 + bw - 6, y0 + fh - 8), fill=c)
                    d.line((x0 + bw / 2, y0 + 10, x0 + bw / 2, y0 + fh - 8), fill=(150, 160, 166), width=3)
                else:
                    c = tuple(max(0, min(255, v + rr.randint(-10, 10))) for v in kaca)
                    if rr.random() < 0.3: c = (200, 190, 160)            # jendela bertirai terang
                    d.rectangle((x0 + 18, y0 + 26, x0 + bw - 18, y0 + fh - 30), fill=c)
                    if gaya == "balkon":
                        d.rectangle((x0 + 4, y0 + fh - 30, x0 + bw - 4, y0 + fh - 12), fill=(236, 234, 228))
                        d.line((x0 + 4, y0 + fh - 30, x0 + bw - 4, y0 + fh - 30), fill=(150, 150, 146), width=2)
            d.line((0, f * fh + fh - 2, W, f * fh + fh - 2), fill=tuple(v - 30 for v in dinding), width=4)
        simpan(im.filter(ImageFilter.GaussianBlur(0.6)), nama)


def babak4():
    """Koran AS 1945 (judul berupa balok, tak terbaca), teks pendek tulisan tangan (coretan tak terbaca), dokumen penyerahan, layar radio."""
    rr = random.Random(45)
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), (232, 226, 210)); d = ImageDraw.Draw(im)
    d.rectangle((40, 40, W - 40, 150), fill=(40, 38, 36))                      # kepala koran (balok)
    d.rectangle((40, 160, W - 40, 166), fill=(60, 58, 54))
    for k, w in enumerate((0.92, 0.78)):                                       # judul besar 2 baris (balok tebal)
        d.rectangle((40, 190 + k * 120, 40 + (W - 80) * w, 290 + k * 120), fill=(26, 24, 22))
    d.rectangle((40, 440, 520, 760), fill=(150, 146, 138))                     # foto kabur
    for c in range(3):
        x0 = 40 + c * 280
        for r in range(28 if c else 12):
            y = (780 if c == 0 else 440) + r * 24 + (0 if c == 0 else 0)
            if y > H - 60: break
            if c == 0 and y < 780: continue
            d.rectangle((x0 if c else 40, y, (x0 if c else 40) + rr.randint(200, 250), y + 9), fill=(96, 92, 86))
    for r in range(13):
        d.rectangle((560, 440 + r * 24, 560 + rr.randint(260, 300), 449 + r * 24), fill=(96, 92, 86))
    simpan(im.filter(ImageFilter.GaussianBlur(0.8)), "koran_as.png")
    # teks pendek tulisan tangan: kertas bergaris, coretan bergelombang
    W, H = 800, 1000
    im = kertas(W, H, dasar=(236, 230, 214), seed=8, noda=10); d = ImageDraw.Draw(im)
    for r in range(11):
        y = 120 + r * 62
        d.line((60, y + 22, W - 60, y + 22), fill=(170, 186, 200), width=2)
        if r in (1, 9, 10) and rr.random() < 0.5: continue
        x = 80 + (40 if r == 0 else 0)
        x1 = W - 80 - (rr.randint(0, 260) if r in (2, 6, 8) else rr.randint(0, 40))
        pts = []
        while x < x1:
            pts.append((x, y + rr.uniform(-7, 7))); x += rr.uniform(5, 11)
            if rr.random() < 0.08: d.line(pts, fill=(40, 40, 60), width=3) if len(pts) > 1 else None; pts = []; x += 14
        if len(pts) > 1: d.line(pts, fill=(40, 40, 60), width=3)
    simpan(im, "teks_pendek.png")
    # dokumen penyerahan: kertas putih, dua kolom ketikan (balok), tanda tangan
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), (240, 236, 226)); d = ImageDraw.Draw(im)
    d.rectangle((250, 60, 650, 90), fill=(40, 40, 40))
    for r in range(30):
        d.rectangle((80, 140 + r * 26, 80 + rr.randint(600, 740), 149 + r * 26), fill=(80, 80, 80))
    for k in range(4):
        x, y = 100 + (k % 2) * 400, 960 + (k // 2) * 100
        d.line((x, y + 40, x + 280, y + 40), fill=(60, 60, 60), width=2)
    simpan(im, "dokumen_serah.png")
    im = Image.new("RGB", (600, 400), (240, 238, 232)); ImageDraw.Draw(im).rectangle((0, 0, 600, 200), fill=(206, 17, 38))
    simpan(im, "bendera_mp.png")


if __name__ == "__main__":
    babak4()
    fasad()
    hiro_udara(); b29d(); tinian(); hiro(); trin()
    komite(); bendera_lain(); potsdam(); pers()
    la_extra()
    oval_extra()
    lab39()
    bendera_nl()
    kantor()
    pom()
    bendera_as()
    label_meja()
    label_peti()
    peta_navigator(); peta_asia(); peta_pasifik(); halaman_tahun(); langit_jendela()
