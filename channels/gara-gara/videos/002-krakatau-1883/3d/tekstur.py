"""Tekstur 2D buatan sendiri untuk adegan 3D Krakatau 1883 (meja cerita dan properti kertas).
python3 -I tekstur.py [nama ...]   → PNG ke ./tekstur/ (dibundel ke Colab bersama skrip adegan).

Peta: Natural Earth 50m (domain publik, library/hf-base/assets/data/countries-50m.json) → relief diorama (peta tinggi +
peta warna) dan globe. Relief = garis pantai sungguhan, tinggi bukit dari jarak ke pantai + derau (gaya diorama, bukan DEM).
Teks kertas: hanya kutipan bersumber dari research.md (klaim 6, 11, 25) atau keterangan umum; tanpa logo/merek.
"""
import os, sys, math, json, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
FELL = lambda px: font("im-fell-english-latin-400-normal.woff2", px)        # cetakan abad ke-19
BASK = lambda px: font("libre-baskerville-latin-700-normal.woff2", px)
TANGAN = lambda px: font("caveat-latin-700-normal.woff2", px)              # tulisan tangan
KALAM = lambda px: font("kalam-latin-400-normal.woff2", px)
COUR = lambda px: font("courier-prime-latin-700-normal.woff2", px)
FRAUN = lambda px: font("fraunces-latin-700-normal.woff2", px)
TINTA = "#2b2118"; KERTAS = "#efe3c4"; KERTAS_TUA = "#e2cf9f"


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("tekstur", nama, im.size)


# ---------------------------------------------------------------- peta
def _topo():
    tj = json.load(open(os.path.join(ROOT, "library/hf-base/assets/data/countries-50m.json")))
    sx, sy = tj["transform"]["scale"]; tx, ty = tj["transform"]["translate"]
    arcs = []
    for a in tj["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)
    def ring(idx):
        out = []
        for i in idx:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts[1:] if out else pts)
        return out
    cincin = []                                                 # (pts, lubang?)
    for g in tj["objects"]["countries"]["geometries"]:
        polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] if g["type"] == "MultiPolygon" else []
        for poly in polys:
            for k, r in enumerate(poly):
                cincin.append((ring(r), k > 0))
    return cincin


def masker(lon0, lon1, lat0, lat1, W, H, tambah=()):
    """Masker daratan (L, 255 = darat) untuk kotak lon/lat. tambah = [(lon, lat, r_km)] pulau kecil buatan (bulatan)."""
    im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im)
    xy = lambda lo, la: ((lo - lon0) / (lon1 - lon0) * W, (lat1 - la) / (lat1 - lat0) * H)
    for pts, lubang in _topo():
        los = [p[0] for p in pts]; las = [p[1] for p in pts]
        if max(los) < lon0 - 2 or min(los) > lon1 + 2 or max(las) < lat0 - 2 or min(las) > lat1 + 2: continue
        if max(los) - min(los) > 300: continue
        d.polygon([xy(*p) for p in pts], fill=0 if lubang else 255)
    kmpx = W / ((lon1 - lon0) * 111.0 * math.cos(math.radians((lat0 + lat1) / 2)))
    for lo, la, rk in tambah:
        x, y = xy(lo, la); r = max(1.5, rk * kmpx)
        d.ellipse((x - r, y - r, x + r, y + r), fill=255)
    return im


def relief(nama, lon0, lon1, lat0, lat1, W, tambah=(), bukit=1.0, seed=1, buang=(), pedalaman=28):
    """nama_tinggi.png (16-bit-ish L: 0 = dasar laut terdalam, 96 = garis pantai, 255 = puncak) + nama_warna.png.
    buang = [(lon, lat, r_km)] daratan yang dihapus (pulau yang dibangun terpisah di Blender, mis. Krakatau)."""
    H = int(round(W * (lat1 - lat0) / (lon1 - lon0) / math.cos(math.radians((lat0 + lat1) / 2))))
    m = masker(lon0, lon1, lat0, lat1, W, H, tambah)
    if buang:
        d = ImageDraw.Draw(m)
        xy = lambda lo, la: ((lo - lon0) / (lon1 - lon0) * W, (lat1 - la) / (lat1 - lat0) * H)
        kmpx = W / ((lon1 - lon0) * 111.0 * math.cos(math.radians((lat0 + lat1) / 2)))
        for lo, la, rk in buang:
            x, y = xy(lo, la); r = rk * kmpx; d.ellipse((x - r, y - r, x + r, y + r), fill=0)
    m = m.filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 127 else 0)
    s = W / 2048.0
    jauh_darat = m.filter(ImageFilter.GaussianBlur(pedalaman * s))           # makin ke pedalaman makin tinggi
    dekat = m.filter(ImageFilter.GaussianBlur(5 * s))
    random.seed(seed)
    nz = Image.effect_noise((W // 8, H // 8), 64).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(6 * s))
    nz2 = Image.effect_noise((W // 3, H // 3), 48).resize((W, H), Image.BICUBIC).filter(ImageFilter.GaussianBlur(2 * s))
    # tinggi darat: 96 + bukit
    darat = ImageChops.multiply(jauh_darat, jauh_darat)
    darat = Image.blend(darat, ImageChops.multiply(darat, nz.point(lambda v: min(255, v * 2))), 0.55)
    darat = ImageChops.add(darat, nz2.point(lambda v: max(0, v - 120) // 3))
    darat = darat.point(lambda v: 100 + int(min(155, v * 0.62 * bukit)))
    darat = ImageChops.multiply(darat, dekat.point(lambda v: min(255, int(v * 1.25))))
    darat = darat.point(lambda v: max(v, 0))
    # dasar laut: dangkal di dekat pantai, turun ke 0 di laut lepas
    laut_jauh = m.filter(ImageFilter.GaussianBlur(40 * s))
    laut = laut_jauh.point(lambda v: int(30 + min(255, v * 2.2) * 0.25))
    laut = ImageChops.add(laut, dekat.point(lambda v: int(v * 0.12)))
    tinggi = Image.composite(darat.point(lambda v: max(98, v)), laut, m)
    tinggi = tinggi.filter(ImageFilter.GaussianBlur(1.0 * s))
    simpan(tinggi, nama + "_tinggi.png")
    # warna: laut dari dangkal ke dalam, darat dari pasir ke hijau ke cokelat
    def lut(stops):
        out = []
        for v in range(256):
            for (a, ca), (b, cb) in zip(stops, stops[1:]):
                if a <= v <= b:
                    t = (v - a) / max(1, b - a)
                    out.append(tuple(int(ca[i] + (cb[i] - ca[i]) * t) for i in range(3))); break
            else:
                out.append(stops[-1][1] if v > stops[-1][0] else stops[0][1])
        return out
    hx = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
    L_LAUT = lut([(0, hx("#1f4e6b")), (40, hx("#2c6f8c")), (70, hx("#4f9bb0")), (96, hx("#8fcfc8"))])
    L_DARAT = lut([(96, hx("#e7d6a1")), (106, hx("#9fbf6a")), (135, hx("#6f9e4c")), (175, hx("#58833f")),
                   (215, hx("#8a7a4c")), (255, hx("#b9a27a"))])
    rgb = Image.new("RGB", tinggi.size)
    px_t = tinggi.load(); px_m = m.load(); px = rgb.load()
    for y in range(tinggi.size[1]):
        for x in range(tinggi.size[0]):
            v = px_t[x, y]
            px[x, y] = L_DARAT[max(96, v)] if px_m[x, y] else L_LAUT[min(96, v)]
    # garis pantai tipis lebih gelap + bintik hutan
    tepi = m.filter(ImageFilter.FIND_EDGES).filter(ImageFilter.GaussianBlur(0.8 * s))
    rgb = Image.composite(Image.new("RGB", rgb.size, "#5b7f4a"), rgb, tepi.point(lambda v: min(130, v)))
    bintik = Image.effect_noise((W // 2, H // 2), 90).resize((W, H)).point(lambda v: 90 if v > 205 else 0)
    rgb = Image.composite(Image.new("RGB", rgb.size, "#3f6b32"), rgb, ImageChops.multiply(bintik, m))
    simpan(rgb, nama + "_warna.png")
    meta = {"lon": [lon0, lon1], "lat": [lat0, lat1], "px": [W, H], "pantai": 96}
    json.dump(meta, open(os.path.join(OUT, nama + ".json"), "w"), indent=2)


def globe():
    W, H = 4096, 2048
    im = Image.new("RGB", (W, H), "#6f9aa3"); d = ImageDraw.Draw(im)
    xy = lambda lo, la: ((lo + 180) / 360 * W, (90 - la) / 180 * H)
    for lo in range(-180, 181, 15):
        d.line([xy(lo, -90), xy(lo, 90)], fill="#5f8a93", width=2)
    for la in range(-75, 90, 15):
        d.line([xy(-180, la), xy(180, la)], fill="#5f8a93", width=2)
    for pts, lubang in _topo():
        los = [p[0] for p in pts]; geser = [0]
        if max(los) - min(los) > 300:
            pts = [(lo + 360 if lo < 0 else lo, la) for lo, la in pts]; geser = [0, -360]
        for g_ in geser:
            d.polygon([xy(lo + g_, la) for lo, la in pts], fill="#6f9aa3" if lubang else "#e6d4a3", outline="#8c7650")
    im = im.filter(ImageFilter.GaussianBlur(0.6))
    nz = Image.effect_noise((W // 4, H // 4), 18).resize((W, H)).convert("RGB")
    im = ImageChops.multiply(im, Image.eval(nz, lambda v: 215 + v // 6))
    simpan(im, "globe.png")


# ---------------------------------------------------------------- kertas
def kertas(W, H, warna=KERTAS, tua=0.35, seed=1):
    random.seed(seed)
    im = Image.new("RGB", (W, H), warna)
    nz = Image.effect_noise((W // 6, H // 6), 30).resize((W, H), Image.BICUBIC).convert("RGB")
    im = ImageChops.multiply(im, Image.eval(nz, lambda v: 222 + v // 8))
    # tepi menguning
    tp = Image.new("L", (W, H), 0); dt = ImageDraw.Draw(tp)
    dt.rectangle((0, 0, W, H), outline=255, width=int(min(W, H) * 0.05))
    tp = tp.filter(ImageFilter.GaussianBlur(min(W, H) * 0.05)).point(lambda v: int(v * tua))
    im = Image.composite(Image.new("RGB", (W, H), "#b7955a"), im, tp)
    return Image.eval(im, lambda v: int(v * 0.9))             # sedikit lebih gelap: kertas tidak memutih di bawah lampu


def baris_teks(d, x, y, w, teks, f, isi=TINTA, jarak=1.35):
    """Tulis teks membungkus di lebar w. Kembalikan y akhir."""
    kata = teks.split(); baris = ""
    for k in kata:
        uji = (baris + " " + k).strip()
        if d.textlength(uji, font=f) > w and baris:
            d.text((x, y), baris, font=f, fill=isi); y += int(f.size * jarak); baris = k
        else:
            baris = uji
    if baris:
        d.text((x, y), baris, font=f, fill=isi); y += int(f.size * jarak)
    return y


def cap_pos(d, cx, cy, r, atas, bawah, warna="#6a2a2a", rot=0):
    for rr, wd in ((r, 5), (r * 0.72, 3)):
        d.ellipse((cx - rr, cy - rr, cx + rr, cy + rr), outline=warna, width=wd)
    f = COUR(int(r * 0.26))
    for i, ch in enumerate(atas):
        a = math.radians(-150 + i * (120 / max(1, len(atas) - 1)))
        d.text((cx + r * 0.86 * math.cos(a), cy + r * 0.86 * math.sin(a)), ch, font=f, fill=warna, anchor="mm")
    d.text((cx, cy), bawah, font=COUR(int(r * 0.24)), fill=warna, anchor="mm")


def label_tag(nama, teks, sub=None, W=640, H=300):
    """Label kertas tag barang (lubang tali di kiri), angka Fraunces, keterangan Courier."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(70, 0), (W, 0), (W, H), (70, H), (0, H * 0.72), (0, H * 0.28)], fill="#f3e6c6", outline="#b49a68")
    d.ellipse((34, H / 2 - 18, 70, H / 2 + 18), fill=(0, 0, 0, 0), outline="#8a6f45", width=6)
    if sub:
        f = FRAUN(int(H * 0.36)); fs = COUR(int(H * 0.15))
        while d.textlength(teks, font=f) > W - 170: f = FRAUN(f.size - 4)
        while d.textlength(sub, font=fs) > W - 170: fs = COUR(fs.size - 2)
        d.text((W / 2 + 40, H * 0.40), teks, font=f, fill="#2a1f16", anchor="mm")
        d.text((W / 2 + 40, H * 0.76), sub, font=fs, fill="#5a4630", anchor="mm")
    else:
        f = FRAUN(int(H * 0.40))
        while d.textlength(teks, font=f) > W - 170: f = FRAUN(f.size - 4)
        d.text((W / 2 + 40, H / 2), teks, font=f, fill="#2a1f16", anchor="mm")
    nz = Image.effect_noise((W // 4, H // 4), 22).resize((W, H)).convert("L")
    a = im.split()[3]
    rgb = ImageChops.multiply(im.convert("RGB"), Image.merge("RGB", [nz.point(lambda v: 225 + v // 8)] * 3))
    out = rgb.convert("RGBA"); out.putalpha(a)
    simpan(out, nama)


def muka_jam(nama="muka_jam.png", latar="#f4ecd8", tinta="#1e1a17", garis="#2a2420", tebal=0, vinyet=None):
    """Muka jam saku. Varian (pemilik 2026-11-13: v1 terlalu silau, angka kurang terbaca): latar lebih gelap/hangat,
    angka lebih tebal (`tebal` = stroke px), vinyet = warna tepi (gelap ke pinggir, kesan enamel tua)."""
    S = 1024; im = Image.new("RGB", (S, S), latar); d = ImageDraw.Draw(im); c = S / 2
    nz = Image.effect_noise((S // 8, S // 8), 14).resize((S, S)).convert("RGB")
    im = ImageChops.multiply(im, Image.eval(nz, lambda v: 230 + v // 10)); d = ImageDraw.Draw(im)
    d.ellipse((24, 24, S - 24, S - 24), outline="#b08d4a", width=10)
    for i in range(60):
        a = math.radians(i * 6 - 90); r0 = c - 64 if i % 5 else c - 92
        d.line([(c + r0 * math.cos(a), c + r0 * math.sin(a)), (c + (c - 48) * math.cos(a), c + (c - 48) * math.sin(a))],
               fill=garis, width=(8 if i % 5 == 0 else 3) + tebal)
    rom = ["XII", "I", "II", "III", "IIII", "V", "VI", "VII", "VIII", "IX", "X", "XI"]
    for i, t in enumerate(rom):
        if t == "VI": continue                                   # tempat sub-detik
        a = math.radians(i * 30 - 90); r = c - 170
        d.text((c + r * math.cos(a), c + r * math.sin(a)), t, font=FELL(96 + 8 * (tebal > 0)), fill=tinta, anchor="mm",
               stroke_width=tebal, stroke_fill=tinta)
    d.ellipse((c - 110, c + 160, c + 110, c + 380), outline="#6b5a44", width=4)              # sub-detik
    for i in range(12):
        a = math.radians(i * 30 - 90)
        d.line([(c + 95 * math.cos(a), c + 270 + 95 * math.sin(a)), (c + 110 * math.cos(a), c + 270 + 110 * math.sin(a))], fill="#3a3028", width=3)
    if vinyet:
        m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((90, 90, S - 90, S - 90), fill=255)
        m = m.filter(ImageFilter.GaussianBlur(120))
        im = Image.composite(im, ImageChops.multiply(im, Image.new("RGB", (S, S), vinyet)), m)
    simpan(im, nama)


def catatan_310():
    W, H = 900, 640; im = kertas(W, H, "#f2e7c9", seed=3); d = ImageDraw.Draw(im)
    for y in range(110, H, 70): d.line([(40, y), (W - 40, y)], fill="#b9c6d6", width=3)
    d.text((W / 2, 250), "310 desibel?", font=TANGAN(150), fill="#1d2a44", anchor="mm")
    simpan(im, "catatan_310.png")
    # tulisan pensil merah "perkiraan modern" (RGBA, muncul dengan sapuan saat ditulis di 17c)
    t = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dt = ImageDraw.Draw(t)
    dt.text((W / 2, 470), "perkiraan modern", font=TANGAN(118), fill="#b8281e", anchor="mm")
    simpan(t, "catatan_merah.png")


def laporan(i, judul, isi, seed):
    W, H = 1100, 1500; im = kertas(W, H, KERTAS if i % 2 else "#ece0c0", seed=seed); d = ImageDraw.Draw(im)
    d.text((W / 2, 120), judul, font=FELL(64), fill=TINTA, anchor="mm")
    d.line([(160, 180), (W - 160, 180)], fill=TINTA, width=3)
    y = 230
    for par in isi:
        y = baris_teks(d, 110, y, W - 220, par, FELL(40)) + 26
    simpan(im, f"laporan_{i}.png")


def surat(i, tempat, kalimat, seed):
    W, H = 1000, 1300; im = kertas(W, H, "#efe5cf" if i % 2 else "#e9dcc0", seed=seed); d = ImageDraw.Draw(im)
    random.seed(seed)
    cap_pos(d, W - 190, 170, 120, tempat.upper() if tempat else "· · · · ·", "27·8·83",
            warna=random.choice(["#6a2a2a", "#2a3a6a", "#3a3a3a"]))
    d.text((90, 140), "27th August 1883", font=KALAM(44), fill=TINTA)
    y = 340
    for par in kalimat:
        y = baris_teks(d, 90, y, W - 180, par, KALAM(46), jarak=1.5) + 20
    simpan(im, f"surat_{i}.png")


def jurnal():
    W, H = 1200, 1600; im = kertas(W, H, "#f1e8d2", tua=0.2, seed=8); d = ImageDraw.Draw(im)
    d.text((W / 2, 110), "PROCEEDINGS OF THE ROYAL SOCIETY · 1883", font=FELL(44), fill=TINTA, anchor="mm")
    d.line([(100, 150), (W - 100, 150)], fill=TINTA, width=2)
    d.text((W / 2, 230), "Extract from the Log-book of the", font=FELL(50), fill=TINTA, anchor="mm")
    d.text((W / 2, 295), "Steam-ship “Governor-General Loudon”", font=FELL(56), fill=TINTA, anchor="mm")
    y = 400
    for par in ("“We resolved to await daylight.”",
                "“… total darkness, just the same as on a very dark night.”",
                "“In the space of ten minutes the mud lay half a foot deep.”",
                "“The lightning struck the mainmast conductor six or seven times, but no damage.”",
                "“The darkness however remained as before, as did also the mud rain.”"):
        y = baris_teks(d, 120, y, W - 240, par, FELL(46), jarak=1.45) + 34
    simpan(im, "jurnal.png")


def buku_kapal():
    """Dua halaman buku kapal terbuka (kiri-kanan), tulisan tangan dari catatan Lindemann (klaim 25)."""
    W, H = 2000, 1300; im = kertas(W, H, "#efe2c2", tua=0.25, seed=11); d = ImageDraw.Draw(im)
    d.line([(W / 2, 0), (W / 2, H)], fill="#a88a58", width=6)
    for x0 in (0, W // 2):
        for y in range(160, H - 60, 64): d.line([(x0 + 60, y), (x0 + W / 2 - 60, y)], fill="#c7b8a0", width=2)
        d.line([(x0 + 200, 100), (x0 + 200, H - 60)], fill="#c98c84", width=2)
    simpan(im.copy(), "buku_kapal_kosong.png")      # kertas & garis yang sama tanpa tulisan (set E: tulisan muncul saat menulis)
    kiri = [("26 Aug.", ""), ("2.0 p.m.", "Anjer. White cloud rising"), ("", "from the mountain; sea rising"), ("", "and falling irregularly."),
            ("2.45", "Left for Telok Betong."), ("evening", "Anchored off Telok Betong."), ("", "No boat came from shore.")]
    kanan = [("27 Aug.", ""), ("7.0 a.m.", "Very high seas poured"), ("", "out upon the shore."), ("7.30", "Weighed anchor for Anjer."),
             ("10.30", "Total darkness."), ("", "Violent mud rain."), ("", "Mud half a foot deep.")]
    for x0, isi in ((0, kiri), (W // 2, kanan)):
        y = 108
        for jam, t in isi:
            d.text((x0 + 70, y + 8), jam, font=KALAM(40), fill="#2a2a4a")
            d.text((x0 + 215, y + 8), t, font=KALAM(44), fill="#2a2a4a"); y += 128
    simpan(im, "buku_kapal.png")


def peta_morris():
    """Peta tangan Kapten Morris (Chyebassa), 2 Sep 1883: garis pantai Selat Sunda + catatan pinggir (klaim 11)."""
    W, H = 1800, 1300; im = kertas(W, H, "#eadcb6", tua=0.4, seed=12); d = ImageDraw.Draw(im)
    lon0, lon1, lat0, lat1 = 104.9, 106.5, -6.95, -5.35
    xy = lambda lo, la: (120 + (lo - lon0) / (lon1 - lon0) * (W - 240), 100 + (lat1 - la) / (lat1 - lat0) * (H - 200))
    for pts, lubang in _topo():
        los = [p[0] for p in pts]; las = [p[1] for p in pts]
        if max(los) < lon0 or min(los) > lon1 or max(las) < lat0 or min(las) > lat1: continue
        q = [xy(*p) for p in pts]
        d.line(q + [q[0]], fill="#3a2a1a", width=4)
    for k in range(12):                                         # arsiran laut di sepanjang pantai
        pass
    kx, ky = xy(105.42, -6.10)
    for r in (16, 10): d.ellipse((kx - r, ky - r, kx + r, ky + r), outline="#3a2a1a", width=3)
    d.text((kx + 30, ky - 10), "Krakatoa", font=FELL(40), fill="#3a2a1a")
    ax, ay = xy(105.88, -6.06)
    d.text((ax + 60, ay - 70), "Anjer", font=FELL(40), fill="#3a2a1a")
    d.line([(ax + 50, ay - 40), (ax + 8, ay - 4)], fill="#3a2a1a", width=3)
    d.text((120, H - 110), "Sunda Strait · 2nd Sept. 1883", font=FELL(44), fill="#3a2a1a")
    d.rectangle((40, 40, W - 40, H - 40), outline="#5a4630", width=4)
    kosong = im.copy()                                          # set G (28b–28c): sebelum catatan pinggir ditulis
    d.text((W - 640, H - 330), "Anjer and Anjer", font=KALAM(48), fill="#2b2b55")
    d.text((W - 640, H - 268), "lighthouse is completely", font=KALAM(48), fill="#2b2b55")
    d.text((W - 640, H - 206), "swept away.", font=KALAM(48), fill="#2b2b55")
    simpan(im, "peta_morris.png")
    polos = kertas(W, H, "#eadcb6", tua=0.4, seed=12)          # pantai sekitar Anjer juga belum digambar ulang
    x0, y0 = xy(105.70, -5.92); x1, y1 = xy(106.05, -6.30)
    kotak = {"pantai": [int(x0), int(y0), int(x1), int(y1)], "W": W, "H": H,
             "baris_y": [H - 330, H - 268, H - 206], "baris_tinggi": 62, "teks_x0": W - 640, "teks_lebar": 600}
    bx = kotak["pantai"]; kosong.paste(polos.crop(tuple(bx)), tuple(bx[:2]))
    g = im.convert("L"); jalur = []                             # posisi tinta pantai per baris (untuk ujung pena)
    for y in range(bx[1], bx[3], 6):
        xs = [x for x in range(bx[0], bx[2]) if g.getpixel((x, y)) < 110]
        if xs: jalur.append([y, sum(xs) / len(xs)])
    kotak["pantai_jalur"] = jalur
    kosong.save(os.path.join(OUT, "peta_morris_kosong.png"))
    json.dump(kotak, open(os.path.join(OUT, "peta_morris.json"), "w"), indent=2)


def kertas_grafik():
    """Gulungan kertas barograf: kisi ungu muda, garis jam."""
    W, H = 2400, 600; im = Image.new("RGB", (W, H), "#f3efe4"); d = ImageDraw.Draw(im)
    for x in range(0, W, 40): d.line([(x, 0), (x, H)], fill="#d8cfe6" if x % 200 else "#b9a9d6", width=2 if x % 200 else 3)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill="#d8cfe6" if y % 200 else "#b9a9d6", width=2 if y % 200 else 3)
    simpan(im, "kertas_grafik.png")


def potongan():
    """Potongan kertas berdiri (RGBA): Everest, kolom abu 27 km, gedung 10 lantai, gelombang 30 m."""
    W, H = 600, 900
    def dasar(): return Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ev = dasar(); d = ImageDraw.Draw(ev)
    d.polygon([(20, H - 10), (190, H * 0.38), (260, H * 0.5), (320, H * 0.12), (420, H * 0.45), (580, H - 10)], fill="#8f9aa6", outline="#3b4048")
    d.polygon([(250, H * 0.31), (320, H * 0.12), (380, H * 0.33), (345, H * 0.29), (320, H * 0.35), (290, H * 0.28)], fill="#f4f6f8")
    simpan(ev, "potong_everest.png")
    W2, H2 = 500, 1800
    ab = Image.new("RGBA", (W2, H2), (0, 0, 0, 0)); d = ImageDraw.Draw(ab)
    random.seed(4)
    for i in range(26):
        t = i / 25; y = H2 - 80 - t * (H2 - 260); r = 70 + 90 * t + random.uniform(-15, 15)
        x = W2 / 2 + random.uniform(-40, 40) * t
        d.ellipse((x - r, y - r * 0.8, x + r, y + r * 0.8), fill="#6d645d", outline="#3a3430", width=5)
    for k in range(5):
        x = W2 / 2 + (k - 2) * 75; d.ellipse((x - 120, 60, x + 120, 260), fill="#6d645d", outline="#3a3430", width=5)
    d.polygon([(W2 / 2 - 70, H2), (W2 / 2 - 40, H2 - 200), (W2 / 2 + 40, H2 - 200), (W2 / 2 + 70, H2)], fill="#4a3a33")
    simpan(ab, "potong_abu.png")
    gd = Image.new("RGBA", (300, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(gd)
    d.rectangle((20, 60, 280, 890), fill="#c9cfd6", outline="#3b4048", width=6)
    for lt in range(10):
        y = 890 - (lt + 1) * 82
        for x in (45, 115, 185):
            d.rectangle((x, y + 18, x + 52, y + 62), fill="#6f8fb0", outline="#3b4048", width=3)
    simpan(gd, "potong_gedung.png")
    gl = Image.new("RGBA", (900, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
    pts = [(0, 890)]
    for i in range(0, 61):
        x = i * 15; t = i / 60
        y = 890 - 820 * math.sin(math.pi * min(1, t * 1.15)) ** 1.6 if t < 0.87 else 890 - 820 * (1 - (t - 0.87) / 0.13) * 0.9
        pts.append((x, y))
    pts += [(900, 890)]
    d.polygon(pts, fill="#3f86b8", outline="#1f3f5a")
    for k in range(5):                                      # buih di puncak
        x = 520 + k * 40; y = 120 + k * 25; d.ellipse((x - 40, y - 30, x + 40, y + 30), fill="#e8f3f8", outline="#1f3f5a", width=4)
    simpan(gl, "potong_gelombang.png")


def label_soda():
    W, H = 1000, 360; im = kertas(W, H, "#f0e2bf", tua=0.25, seed=14); d = ImageDraw.Draw(im)
    d.rectangle((14, 14, W - 14, H - 14), outline="#7a2a22", width=8)
    d.text((W / 2, H * 0.42), "AIR SODA", font=FELL(130), fill="#7a2a22", anchor="mm")
    d.text((W / 2, H * 0.78), "· berkarbonasi ·", font=FELL(54), fill="#3a2a1a", anchor="mm")
    simpan(im, "label_soda.png")


def punggung_buku():
    """Deretan punggung buku untuk rak latar (tanpa judul terbaca)."""
    W, H = 2048, 512; im = Image.new("RGB", (W, H), "#2a1d14"); d = ImageDraw.Draw(im); random.seed(7)
    x = 0
    while x < W:
        w = random.randint(34, 80); c = random.choice(["#6b2a22", "#2f4a3a", "#3a3f5e", "#7a5a2a", "#4a2f3e", "#5e4a2e", "#2b2b2b"])
        h = random.randint(int(H * 0.72), H - 6)
        d.rectangle((x, H - h, x + w - 3, H), fill=c)
        for yy in (H - h + 30, H - 40): d.line([(x + 4, yy), (x + w - 7, yy)], fill="#c9a24a", width=4)
        x += w
    simpan(im, "punggung_buku.png")


def papan_bandara():
    """Papan keberangkatan bandara (generik, tanpa logo): dua versi status — TERTUNDA (kuning) & DIBATALKAN (merah).
    papan_bandara.json menyimpan baris untuk shader pergantian baris demi baris."""
    W, H = 2048, 1024
    SG = lambda px: font("space-grotesk-latin-700-normal.woff2", px); SM = lambda px: font("space-mono-latin-700-normal.woff2", px)
    BARIS = [("10.05", "DENPASAR", "ZZ 402", "A3"), ("10.20", "SURABAYA", "ZZ 117", "B1"), ("10.30", "MEDAN", "ZZ 815", "A7"),
             ("10.45", "MAKASSAR", "ZZ 236", "C2"), ("10.55", "YOGYAKARTA", "ZZ 551", "B4"), ("11.10", "SINGAPURA", "ZZ 908", "D1"),
             ("11.25", "BALIKPAPAN", "ZZ 344", "A2"), ("11.40", "PADANG", "ZZ 760", "C5"), ("11.50", "KUALA LUMPUR", "ZZ 682", "D3")]
    y0, rh = 230, 82; KOL = (70, 330, 1000, 1330, 1560)
    def gambar(status, warna):
        im = Image.new("RGB", (W, H), "#0b1424"); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 120), fill="#14254a")
        d.text((70, 60), "KEBERANGKATAN", font=SG(70), fill="#f2f4f8", anchor="lm")
        d.text((W - 70, 60), "DEPARTURES", font=SG(48), fill="#8aa0c8", anchor="rm")
        for x, t in zip(KOL, ("JAM", "TUJUAN", "PENERBANGAN", "GERBANG", "STATUS")):
            d.text((x, 175), t, font=SG(36), fill="#8aa0c8", anchor="lm")
        for i, (j, tj, pn, g) in enumerate(BARIS):
            y = y0 + i * rh
            if i % 2 == 0: d.rectangle((0, y, W, y + rh), fill="#101c34")
            yc = y + rh / 2
            for x, t in zip(KOL, (j, tj, pn, g)):
                d.text((x, yc), t, font=SM(46) if x in (KOL[0], KOL[2], KOL[3]) else SG(50), fill="#f2f4f8", anchor="lm")
            d.rounded_rectangle((KOL[4] - 14, y + 12, W - 60, y + rh - 12), 8, fill=warna[0])
            d.text(((KOL[4] - 14 + W - 60) / 2, yc), status, font=SG(48), fill=warna[1], anchor="mm")
        return im
    simpan(gambar("TERTUNDA", ("#3a3010", "#ffd24a")), "papan_tunda.png")
    simpan(gambar("DIBATALKAN", ("#5a1414", "#ff5a4a")), "papan_batal.png")
    json.dump(dict(W=W, H=H, y0=y0, rh=rh, n=len(BARIS)), open(os.path.join(OUT, "papan_bandara.json"), "w"), indent=2)


SEMUA = {
    "globe": globe,
    "samudra": lambda: relief("relief_samudra", 52.0, 146.0, -33.0, 13.0, 2048, tambah=[(63.42, -19.72, 30), (57.55, -20.25, 40)], bukit=0.8, seed=2),
    "selat": lambda: relief("relief_selat", 104.55, 107.15, -7.05, -5.15, 2048, bukit=0.75, seed=3, pedalaman=110,
                            tambah=[(106.55, -5.55, 2.2), (106.6, -5.68, 1.8), (106.5, -5.75, 1.6), (106.62, -5.82, 1.6), (106.45, -5.62, 1.5), (106.7, -5.6, 1.4)],
                            buang=[(105.42, -6.12, 9)]),
    "jam": muka_jam,
    "jam_krem": lambda: muka_jam("muka_jam_krem.png", latar="#e4d4ae", tinta="#100c09", garis="#16110d", tebal=3),
    "jam_tua": lambda: muka_jam("muka_jam_tua.png", latar="#dcc596", tinta="#140e09", garis="#1a130d", tebal=3, vinyet="#cdb48c"), "catatan": catatan_310, "jurnal": jurnal, "buku": buku_kapal, "morris": peta_morris,
    "grafik": kertas_grafik, "potongan": potongan, "soda": label_soda, "rak": punggung_buku,
    "laporan": lambda: [laporan(1, "Report on the Eruption · 1883", ["Sounds as of distant heavy guns were heard on the morning of the 27th.",
                                                                     "The barometer was seen to oscillate in a most remarkable manner.",
                                                                     "Ships in the Strait report showers of pumice and total darkness."], 21),
                        laporan(2, "Observations at Batavia", ["At the gasworks the pressure gauge was seen to move of its own accord.",
                                                               "Windows rattled and lamps were set swinging."], 22),
                        laporan(3, "Notes from distant stations", ["Reports were received from places more than three thousand kilometres away.",
                                                                   "In each the sound was taken for the firing of guns at sea."], 23)],
    "surat": lambda: [surat(i, t, k, 30 + i) for i, (t, k) in enumerate([
        ("Rodrigues", ["Sir, this morning we heard reports like the firing of heavy guns from the eastward."]),
        ("Perth", ["We heard what we took to be guns, as of a ship in distress."]),
        ("", ["Loud reports were heard at intervals during the morning, like cannon."]),
        ("", ["The natives believed a vessel was firing signals of distress."]),
        ("", ["Distant guns were heard; no ship was seen."]),
        ("", ["We heard the sound of cannon, though the sea was empty."])])],
    "papan": papan_bandara,
    "label": lambda: [label_tag(f"tag_{n}.png", t, s) for n, t, s in (
        ("4800", "±4.800 km", "Selat Sunda ke Rodrigues"), ("sabang", "±5.250 km", "Sabang ke Merauke"), ("27km", "27 km", "kolom abu"),
        ("perth", "±3.100 km", "Perth"), ("rodrigues", "±4.800 km", "Rodrigues"), ("7kali", "7 kali", "dalam 5 hari"),
        ("30m", "30 m", "gelombang"), ("seribu", "Kepulauan Seribu", None), ("hektare", "+32,8 ha", "Anak Krakatau 2026"))],
}

if __name__ == "__main__":
    pilih = sys.argv[1:] or list(SEMUA)
    for n in pilih:
        SEMUA[n]()
