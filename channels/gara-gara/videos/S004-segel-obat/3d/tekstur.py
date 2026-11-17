"""Tekstur 2D Short 004 "Kok Disegel?": label botol 1982 (generik, tanpa merek), label botol & kotak obat Indonesia hari ini,
papan toko obat 1982, label rak, kalender Sep 1982, peta Amerika (titik pabrik & toko), dokumen aturan Nov 1982, map UU 1983,
tulisan kotak surat. python3 -I tekstur.py → PNG di ./tekstur/ + titik_peta.json (posisi UV titik di peta).
Semua dari bentuk dasar, tanpa merek/logo (storyboard.md "Aturan khusus").
"""
import os, json, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
JAK7 = lambda px: font("plus-jakarta-sans-latin-700-normal.woff2", px)
COUR = lambda px: font("courier-prime-latin-700-normal.woff2", px)
SLAB = lambda px: font("alfa-slab-one-latin-400-normal.woff2", px)
BASK = lambda px: font("libre-baskerville-latin-700-normal.woff2", px)
MERAH82 = "#c8241f"


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def kertas(W, H, dasar="#efe6d2", seed=1, bintik=900):
    im = Image.new("RGB", (W, H), dasar); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(bintik):
        x, y = r.randrange(W), r.randrange(H); c = r.randint(-12, 6)
        b = tuple(max(0, min(255, int(dasar[i:i + 2], 16) + c)) for i in (1, 3, 5))
        d.point((x, y), fill=b)
    return im


# ---------------------------------------------------------------- botol 1982 (generik, tanpa merek): pita label merah
def label_1982():
    """Dibungkus melingkar di badan botol (u = keliling). Teks di tengah u 0,25–0,75 (menghadap depan)."""
    W, H = 2048, 512
    im = Image.new("RGB", (W, H), "#f6f3ec"); d = ImageDraw.Draw(im)
    d.rectangle((0, 70, W, H - 70), fill=MERAH82)
    d.rectangle((0, 84, W, 92), fill="#f6f3ec"); d.rectangle((0, H - 92, W, H - 84), fill="#f6f3ec")
    cx = W // 2
    d.text((cx, 140), "EXTRA", font=JAK(96), fill="#ffffff", anchor="ma")
    d.text((cx, 236), "STRENGTH", font=JAK(70), fill="#ffffff", anchor="ma")
    d.text((cx, 318), "PAIN RELIEVER", font=JAK7(42), fill="#ffe7c9", anchor="ma")
    d.text((cx, 372), "50 CAPSULES", font=JAK7(30), fill="#ffffff", anchor="ma")
    for x in (cx - 330, cx + 330):
        d.ellipse((x - 34, 220, x + 34, 288), outline="#ffffff", width=6)
    simpan(im, "label_1982.png")


# ---------------------------------------------------------------- botol obat Indonesia hari ini (biru, logo obat bebas)
def lingkaran_obat_bebas(d, cx, cy, r):
    """Tanda golongan obat bebas Indonesia: lingkaran hijau bergaris tepi hitam (tanda umum, bukan merek)."""
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill="#111111")
    d.ellipse((cx - r * 0.84, cy - r * 0.84, cx + r * 0.84, cy + r * 0.84), fill="#2fa84f")


def label_modern():
    W, H = 2048, 512
    im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 120), fill="#1f63b8"); d.rectangle((0, H - 90, W, H), fill="#1f63b8")
    cx = W // 2
    d.text((cx, 170), "PARASETAMOL", font=JAK(74), fill="#173a6b", anchor="ma")
    d.text((cx, 262), "500 mg · 30 tablet", font=JAK7(40), fill="#3c4a5c", anchor="ma")
    lingkaran_obat_bebas(d, cx, 360, 34)
    simpan(im, "label_modern.png")


def kotak_obat(sobek=False):
    """Satu muka depan kotak obat bebas Indonesia (generik). Segel stiker dimodelkan terpisah di 3D."""
    W, H = 1024, 640
    im = Image.new("RGB", (W, H), "#fbfbf7"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 150), fill="#e8572a")
    d.polygon([(0, H), (W, H - 220), (W, H)], fill="#f4b23e")
    d.text((60, 75), "PEREDA NYERI", font=JAK(78), fill="#ffffff", anchor="lm")
    d.text((60, 250), "Parasetamol", font=JAK(88), fill="#2b2b2b", anchor="lm")
    d.text((60, 345), "500 mg · 10 kaplet", font=JAK7(46), fill="#555555", anchor="lm")
    lingkaran_obat_bebas(d, W - 120, 300, 64)
    d.text((60, H - 70), "Simpan di tempat sejuk & kering", font=JAK7(30), fill="#6a4a12", anchor="lm")
    simpan(im, "kotak_obat.png")


# ---------------------------------------------------------------- toko obat Chicago 1982
def papan_toko():
    W, H = 2048, 400
    im = Image.new("RGB", (W, H), "#2d4a3e"); d = ImageDraw.Draw(im)
    d.rectangle((14, 14, W - 14, H - 14), outline="#e9d8a6", width=10)
    d.text((W // 2, H // 2 + 6), "DRUGS · COSMETICS · SUNDRIES", font=SLAB(120), fill="#f2e3b3", anchor="mm")
    simpan(im, "papan_toko.png")


def papan_lorong():
    W, H = 1024, 360
    im = Image.new("RGB", (W, H), "#f3efe2"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 90), fill="#b3332c")
    d.text((W // 2, 45), "AISLE 4", font=JAK(56), fill="#ffffff", anchor="mm")
    d.text((W // 2, 160), "PAIN RELIEF", font=JAK(92), fill="#2a2a2a", anchor="mm")
    d.text((W // 2, 270), "COLD · COUGH · VITAMINS", font=JAK7(50), fill="#555555", anchor="mm")
    simpan(im, "papan_lorong.png")


def label_harga_82():
    W, H = 512, 128
    im = Image.new("RGB", (W, H), "#fff6d8"); d = ImageDraw.Draw(im)
    for i, x in enumerate(range(10, W, 128)):
        d.text((x + 54, 64), ("$2.49", "$1.99", "$3.19", "$2.79")[i % 4], font=COUR(40), fill="#7a1b14", anchor="mm")
    simpan(im, "harga_82.png")


def kalender_1982():
    W, H = 600, 800
    im = kertas(W, H, "#fbf8ef", seed=3, bintik=300); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 300), fill="#7d9a63")
    d.ellipse((150, 40, 450, 260), fill="#d9c27a")
    d.text((W // 2, 350), "SEPTEMBER 1982", font=JAK(48), fill="#3a3a3a", anchor="mm")
    x0, y0, cw, ch = 40, 410, 74, 62
    for i, h in enumerate("SMTWTFS"):
        d.text((x0 + i * cw + 37, y0), h, font=JAK7(28), fill="#a23a2c" if i == 0 else "#444444", anchor="mm")
    hari = 1; awal = 3                       # 1 Sep 1982 = Rabu
    for k in range(35):
        if k < awal or hari > 30: continue
        r_, c_ = divmod(k, 7)
        d.text((x0 + c_ * cw + 37, y0 + 50 + r_ * ch), str(hari), font=JAK7(30), fill="#333333", anchor="mm"); hari += 1
    simpan(im, "kalender_1982.png")


def us_mail():
    W, H = 512, 160
    im = Image.new("RGB", (W, H), "#2c4f86"); d = ImageDraw.Draw(im)
    d.text((W // 2, H // 2), "U.S. MAIL", font=JAK(80), fill="#f3f3f3", anchor="mm")
    simpan(im, "us_mail.png")


# ---------------------------------------------------------------- peta Amerika (diorama 4a)
GARIS_LUAR = [  # (bujur, lintang) — garis besar daratan AS bagian bawah, disederhanakan
    (-124.7, 48.4), (-124.0, 46.2), (-124.4, 42.0), (-122.4, 37.8), (-120.6, 34.6), (-117.1, 32.5), (-114.7, 32.7), (-111.0, 31.3),
    (-108.2, 31.3), (-106.5, 31.8), (-104.5, 29.6), (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.4, 26.0), (-97.4, 27.8),
    (-94.5, 29.5), (-91.0, 29.2), (-89.4, 29.0), (-89.0, 30.3), (-85.5, 30.0), (-84.0, 30.1), (-82.7, 28.0), (-81.8, 26.1),
    (-80.4, 25.2), (-80.0, 26.8), (-81.4, 30.7), (-79.2, 33.2), (-76.5, 34.7), (-75.5, 35.5), (-76.0, 37.0), (-75.0, 38.8),
    (-74.0, 40.5), (-71.9, 41.3), (-70.0, 41.7), (-70.7, 43.0), (-67.0, 44.8), (-68.0, 47.4), (-69.2, 47.4), (-71.5, 45.0),
    (-74.9, 45.0), (-76.5, 44.0), (-79.0, 43.3), (-82.5, 42.4), (-82.4, 45.3), (-84.6, 46.5), (-88.0, 48.0), (-89.6, 48.0),
    (-95.2, 49.0), (-123.0, 49.0)]
DANAU_MICHIGAN = [(-87.8, 42.0), (-87.5, 41.6), (-86.6, 41.8), (-86.2, 43.5), (-85.5, 45.5), (-86.9, 45.8), (-87.9, 44.5)]
TITIK = {"pennsylvania": (-75.2, 40.1), "texas": (-97.7, 30.5), "chicago": (-87.8, 41.85)}
PW, PH = 2400, 1500


def proyeksi(lon, lat):
    k = PW / 62.0
    return (lon + 128.0) * k, (51.5 - lat) * k * 1.22


def peta():
    im = kertas(PW, PH, "#cfe0e4", seed=5, bintik=2500); d = ImageDraw.Draw(im)
    luar = [proyeksi(*p) for p in GARIS_LUAR]
    d.polygon([(x + 10, y + 12) for x, y in luar], fill="#a9c2c8")          # bayangan tepi
    d.polygon(luar, fill="#efe3c4", outline="#7a6a4a")
    d.line(luar + [luar[0]], fill="#7a6a4a", width=6, joint="curve")
    d.polygon([proyeksi(*p) for p in DANAU_MICHIGAN], fill="#cfe0e4", outline="#7a6a4a")
    r = random.Random(9)
    ars = Image.new("RGB", (PW, PH), "#e9dcba"); mask = Image.new("L", (PW, PH), 0); dm = ImageDraw.Draw(mask)
    for _ in range(40):                                                     # arsir halus daratan (hanya di darat)
        x, y = r.uniform(300, 2100), r.uniform(300, 1200)
        dm.ellipse((x - 60, y - 30, x + 60, y + 30), fill=255)
    darat = Image.new("L", (PW, PH), 0); ImageDraw.Draw(darat).polygon(luar, fill=255)
    from PIL import ImageChops
    im.paste(ars, (0, 0), ImageChops.multiply(mask, darat))
    d = ImageDraw.Draw(im)
    d.polygon([proyeksi(*p) for p in DANAU_MICHIGAN], fill="#cfe0e4", outline="#7a6a4a")
    d.line(luar + [luar[0]], fill="#7a6a4a", width=6, joint="curve")
    for nm, (lon, lat), dx, dy in (("PENNSYLVANIA", TITIK["pennsylvania"], -330, 0), ("TEXAS", TITIK["texas"], 0, -85),
                                   ("CHICAGO", TITIK["chicago"], -250, 0)):
        x, y = proyeksi(lon, lat)
        d.text((x + dx, y + dy), nm, font=JAK(54), fill="#3b3226", anchor="mm")
    simpan(im, "peta_usa.png")
    uv = {k: (proyeksi(*v)[0] / PW, 1 - proyeksi(*v)[1] / PH) for k, v in TITIK.items()}
    json.dump({"uv": uv, "rasio": PW / PH}, open(os.path.join(OUT, "titik_peta.json"), "w"), indent=2)


# ---------------------------------------------------------------- kantor pemerintah (5a) & UU 1983 (5c)
def dokumen_aturan():
    W, H = 850, 1100
    im = kertas(W, H, "#f7f4ea", seed=7, bintik=500); d = ImageDraw.Draw(im)
    d.text((W // 2, 110), "PERATURAN", font=COUR(60), fill="#222222", anchor="mm")
    d.text((W // 2, 180), "KEMASAN OBAT", font=COUR(60), fill="#222222", anchor="mm")
    d.text((W // 2, 250), "Washington · November 1982", font=COUR(30), fill="#444444", anchor="mm")
    d.line((90, 300, W - 90, 300), fill="#333333", width=3)
    r = random.Random(2)
    y = 350
    while y < 900:                                                          # baris ketikan (abu-abu, tanpa kalimat palsu)
        w = r.randint(420, 670) if (y // 46) % 6 else r.randint(200, 380)
        d.rectangle((90, y, 90 + w, y + 14), fill="#9a978f"); y += 46
    simpan(im, "dokumen_aturan.png")
    st = Image.new("RGBA", (420, 220), (0, 0, 0, 0)); ds = ImageDraw.Draw(st)
    ds.rounded_rectangle((10, 10, 410, 210), 24, outline="#c0241e", width=14)
    ds.text((210, 110), "DISAHKAN", font=JAK(74), fill="#c0241e", anchor="mm")
    st = st.rotate(-8, expand=True, resample=Image.BICUBIC)
    st.save(os.path.join(OUT, "stempel.png")); print("→ stempel.png", st.size)


def map_uu():
    W, H = 800, 1000
    im = Image.new("RGB", (W, H), "#c9a86a"); d = ImageDraw.Draw(im)
    d.rectangle((140, 300, W - 140, 520), fill="#f3ead2", outline="#6a4a22", width=6)
    d.text((W // 2, 375), "UNDANG-UNDANG", font=JAK(64), fill="#3a2a14", anchor="mm")
    d.text((W // 2, 460), "1983", font=JAK(80), fill="#9a241c", anchor="mm")
    simpan(im, "map_uu.png")


def label_harga_id():
    W, H = 1024, 128
    im = Image.new("RGB", (W, H), "#ffe14a"); d = ImageDraw.Draw(im)
    for i, x in enumerate(range(0, W, 256)):
        d.text((x + 128, 64), ("Rp 12.500", "Rp 8.900", "Rp 15.000", "Rp 6.500")[i], font=JAK(44), fill="#1b1b1b", anchor="mm")
    simpan(im, "harga_id.png")


def papan_apotek():
    W, H = 1600, 300
    im = Image.new("RGB", (W, H), "#1d8a5b"); d = ImageDraw.Draw(im)
    d.text((W // 2, H // 2), "OBAT BEBAS", font=JAK(130), fill="#ffffff", anchor="mm")
    lingkaran_obat_bebas(d, 150, H // 2, 70)
    simpan(im, "papan_apotek.png")


VARIAN = [("#e8572a", "#f4b23e", "PEREDA NYERI", "Parasetamol", "500 mg · 10 kaplet"),
          ("#2a7de1", "#8fc4f2", "OBAT BATUK", "Sirup Herbal", "100 ml"),
          ("#7a4cc2", "#d0b8f0", "OBAT FLU", "Tablet Flu", "4 strip · 16 tablet"),
          ("#1f9d6a", "#a6e3c4", "VITAMIN C", "Vitamin C 500", "30 tablet hisap"),
          ("#d23a5a", "#f6b0be", "OBAT MAAG", "Antasida", "10 tablet kunyah")]


def kotak_varian():
    """Muka depan kotak obat bebas generik, 5 varian warna (rak apotek set B). kotak_obat_0 = kotak utama 7a–7b."""
    for i, (w1, w2, kat, nm, isi) in enumerate(VARIAN):
        W, H = 1024, 640
        im = Image.new("RGB", (W, H), "#fbfbf7"); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W, 150), fill=w1)
        d.polygon([(0, H), (W, H - 220), (W, H)], fill=w2)
        d.text((60, 75), kat, font=JAK(78), fill="#ffffff", anchor="lm")
        d.text((60, 250), nm, font=JAK(84), fill="#2b2b2b", anchor="lm")
        d.text((60, 345), isi, font=JAK7(46), fill="#555555", anchor="lm")
        lingkaran_obat_bebas(d, W - 120, 300, 64)
        simpan(im, f"kotak_obat_{i}.png")
    # stiker segel kotak (utuh): putih-perak bergaris merah, tulisan SEGEL
    W, H = 400, 240
    im = Image.new("RGB", (W, H), "#eef1f3"); d = ImageDraw.Draw(im)
    for x in range(-H, W, 36): d.line((x, H, x + H, 0), fill="#dfe4e8", width=12)
    d.rectangle((0, 0, W, 34), fill="#c8241f"); d.rectangle((0, H - 34, W, H), fill="#c8241f")
    d.text((W // 2, H // 2), "SEGEL", font=JAK(84), fill="#c8241f", anchor="mm")
    simpan(im, "stiker_segel.png")



def bendera():
    """Bendera bergaris merah-putih dengan kanton biru bertitik (bendera AS, simbol publik), untuk tiang di kantor 5a."""
    W, H = 760, 400
    im = Image.new("RGB", (W, H), "#f4f1ea"); d = ImageDraw.Draw(im)
    sh = H / 13
    for i in range(13):
        if i % 2 == 0: d.rectangle((0, i * sh, W, (i + 1) * sh), fill="#b22234")
    d.rectangle((0, 0, W * 0.4, sh * 7), fill="#3c3b6e")
    for r_ in range(9):
        for c in range(11 if r_ % 2 == 0 else 10):
            x = 14 + c * 27 + (13 if r_ % 2 else 0); y = 12 + r_ * 23
            if x < W * 0.4 - 8: d.ellipse((x - 4, y - 4, x + 4, y + 4), fill="#f4f1ea")
    simpan(im, "bendera.png")


if __name__ == "__main__":
    label_1982(); label_modern(); kotak_obat(); papan_toko(); papan_lorong(); label_harga_82(); kalender_1982(); us_mail()
    peta(); dokumen_aturan(); map_uu(); label_harga_id(); papan_apotek(); kotak_varian(); bendera()
