"""Tekstur 2D Short 009: papan tulis kapur "tenang · turuti · tunda" (kelas awak 1990-an), layar TV 2001 (langit kota generik + asap jauh,
TANPA menara/gedung yang bisa dikenali, tanpa pesawat), halaman kalender 2016 / 2026 / MEI, layar kantor (dokumen tanpa teks terbaca),
foto pintu kokpit (meja penyelidik), jendela kota malam. python3 -I tekstur.py → ./tekstur/*.png
"""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
NOTO = "/usr/share/fonts/truetype/noto/"
NB = lambda px: ImageFont.truetype(NOTO + "NotoSans-Bold.ttf", px)
NR = lambda px: ImageFont.truetype(NOTO + "NotoSans-Regular.ttf", px)


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def tengah(d, cx, y, t, f, w):
    d.text((cx - d.textlength(t, font=f) / 2, y), t, font=f, fill=w)


def papan_tulis():
    rr = random.Random(2)
    im = Image.new("RGB", (1600, 800), "#2f4a3c"); d = ImageDraw.Draw(im)
    for _ in range(9000):   # debu kapur
        x, y = rr.randrange(1600), rr.randrange(800); d.point((x, y), fill=(70 + rr.randint(0, 30), 95 + rr.randint(0, 25), 80 + rr.randint(0, 20)))
    for _ in range(14):     # bekas hapusan
        x, y = rr.randrange(1600), rr.randrange(800)
        d.ellipse([x, y, x + rr.randint(200, 500), y + rr.randint(40, 120)], outline=None, fill=(62, 88, 74))
    im = im.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(im)
    f = NB(150)
    for i, t in enumerate(("TENANG", "TURUTI", "TUNDA")):
        y = 70 + i * 230
        for k in range(3):
            d.text((260 + k, y + k), t, font=f, fill=(236, 236, 226))
        d.ellipse([140, y + 60, 190, y + 110], fill=(236, 236, 226))
    d.line([(980, 120), (1460, 200)], fill=(236, 230, 200), width=6)
    d.line([(980, 420), (1460, 480)], fill=(236, 230, 200), width=6)
    simpan(im.filter(ImageFilter.GaussianBlur(1.2)), "papan_tulis.png")


def tv_langit():
    rr = random.Random(7)
    W, H = 800, 600
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):   # langit pagi biru cerah
        t = y / H; d.line([(0, y), (W, y)], fill=(int(90 + 90 * t), int(150 + 70 * t), int(220 + 20 * t)))
    # siluet kota generik di bawah (blok-blok rendah beragam, tanpa menara kembar)
    x = 0
    while x < W:
        w = rr.randint(25, 70); h = rr.randint(40, 150)
        d.rectangle([x, H - h, x + w, H], fill=(70, 80, 95)); x += w + rr.randint(0, 6)
    # asap jauh: gumpalan abu naik miring ke kanan, dari balik siluet (sumber tak terlihat)
    asap = Image.new("L", (W, H), 0); da = ImageDraw.Draw(asap)
    for i in range(90):
        t = i / 90; cx = 380 + t * 300 + rr.randint(-30, 30); cy = H - 120 - t * 380; r = 30 + t * 90
        da.ellipse([cx - r, cy - r * 0.7, cx + r, cy + r * 0.7], fill=int(150 - 60 * t))
    asap = asap.filter(ImageFilter.GaussianBlur(18))
    abu = Image.new("RGB", (W, H), (120, 118, 116)); im = Image.composite(abu, im, asap)
    # garis pindai TV + pita berita tanpa teks
    d = ImageDraw.Draw(im)
    for y in range(0, H, 3): d.line([(0, y), (W, y)], fill=None)
    d.rectangle([0, H - 70, W, H - 30], fill=(150, 20, 24)); d.rectangle([0, H - 30, W, H], fill=(20, 20, 30))
    for k in range(8): d.rectangle([30 + k * 95, H - 58, 30 + k * 95 + rr.randint(40, 80), H - 44], fill=(230, 230, 230))
    simpan(im, "tv_langit.png")


def kalender(teks, nama, bulan=None):
    im = Image.new("RGB", (600, 700), "#f6f3ec"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 600, 170], fill="#b8322a")
    for k in range(8): d.ellipse([40 + k * 70, 20, 64 + k * 70, 44], fill="#3a3a3a")
    tengah(d, 300, 50, bulan or "", NB(90), "#ffffff")
    tengah(d, 300, 200 if bulan else 230, teks, NB(170), "#2a2a2a")
    rr = random.Random(len(teks))
    if bulan:
        for r in range(5):
            for c in range(7):
                x, y = 50 + c * 74, 420 + r * 52
                d.text((x, y), str(r * 7 + c + 1) if r * 7 + c < 31 else "", font=NR(30), fill="#555555")
    simpan(im, nama)


def layar_dok():
    im = Image.new("RGB", (900, 600), "#eef2f6"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 900, 60], fill="#1f3a66")
    d.rectangle([60, 100, 500, 130], fill="#1f3a66")
    rr = random.Random(4)
    for k in range(12):
        d.rectangle([60, 170 + k * 32, 60 + rr.randint(500, 780), 182 + k * 32], fill="#9aa4b0")
    d.rectangle([60, 560, 300, 580], fill="#c0392b")
    simpan(im, "layar_dok.png")


def foto_pintu():
    im = Image.new("RGB", (500, 640), "#f4f4f0"); d = ImageDraw.Draw(im)
    d.rectangle([30, 30, 470, 560], fill="#5a6068")
    d.rectangle([140, 80, 360, 540], fill="#9aa0a6"); d.rectangle([150, 100, 350, 300], outline="#848b92", width=4)
    d.ellipse([240, 140, 260, 160], fill="#1a1a1e"); d.rectangle([300, 330, 345, 345], fill="#c9ccd0")
    d.rectangle([380, 280, 420, 340], fill="#2b2e33"); d.ellipse([388, 288, 398, 298], fill="#ff3030")
    simpan(im.filter(ImageFilter.GaussianBlur(0.8)), "foto_pintu.png")


def kota_malam():
    rr = random.Random(9)
    im = Image.new("RGB", (1200, 700), (14, 20, 36)); d = ImageDraw.Draw(im)
    x = 0
    while x < 1200:
        w = rr.randint(50, 130); h = rr.randint(200, 560)
        d.rectangle([x, 700 - h, x + w, 700], fill=(24, 30, 46))
        for yy in range(700 - h + 12, 700, 22):
            for xx in range(x + 8, x + w - 8, 16):
                if rr.random() < 0.35: d.rectangle([xx, yy, xx + 7, yy + 10], fill=(255, 214, 140) if rr.random() < 0.8 else (200, 220, 255))
        x += w + rr.randint(4, 20)
    simpan(im.filter(ImageFilter.GaussianBlur(2.5)), "kota_malam.png")


def _bingkai_layar(im):
    d = ImageDraw.Draw(im); w, h = im.size
    d.rectangle([0, 0, w - 1, h - 1], outline=(40, 44, 52), width=6)
    return d


def layar_pfd():
    """Layar sikap pesawat generik: langit biru / tanah cokelat, garis horizon, tangga pitch, pita kecepatan & ketinggian (tanpa angka terbaca)."""
    w, h = 600, 560
    im = Image.new("RGB", (w, h), (10, 12, 18)); d = ImageDraw.Draw(im)
    d.rectangle([110, 60, 490, 290], fill=(46, 124, 214)); d.rectangle([110, 290, 490, 500], fill=(138, 86, 44))
    d.line([(110, 290), (490, 290)], fill=(255, 255, 255), width=4)
    for k in (-2, -1, 1, 2):
        y = 290 - k * 44; L = 70 if k % 2 else 40
        d.line([(300 - L, y), (300 + L, y)], fill=(240, 240, 240), width=3)
    d.polygon([(220, 300), (300, 290), (380, 300), (300, 296)], fill=(255, 214, 60))
    d.rectangle([290, 284, 310, 296], fill=(255, 214, 60))
    for x0 in (20, 500):
        d.rectangle([x0, 60, x0 + 80, 500], fill=(46, 52, 62))
        for y in range(70, 500, 26): d.line([(x0 + (50 if x0 > 300 else 0), y), (x0 + (80 if x0 > 300 else 30), y)], fill=(220, 220, 220), width=2)
        d.rectangle([x0 - 4, 268, x0 + 84, 312], outline=(255, 255, 255), width=3, fill=(0, 0, 0))
        for i in range(3): d.rectangle([x0 + 10 + i * 22, 280, x0 + 24 + i * 22, 300], fill=(110, 255, 140))
    d.arc([180, 470, 420, 640], 200, 340, fill=(240, 240, 240), width=3)
    for i in range(5): d.rectangle([130 + i * 75, 18, 180 + i * 75, 38], fill=(110, 255, 140) if i % 2 else (90, 200, 255))
    _bingkai_layar(im); simpan(im, "layar_pfd.png")


def layar_nd():
    """Layar navigasi generik: busur kompas, garis rute magenta, titik-titik, simbol pesawat."""
    w, h = 600, 560
    im = Image.new("RGB", (w, h), (8, 10, 16)); d = ImageDraw.Draw(im)
    for r_ in (420, 300, 180):
        d.arc([300 - r_, 500 - r_, 300 + r_, 500 + r_], 215, 325, fill=(230, 230, 230), width=3)
    import math as _m
    for a in range(215, 326, 5):
        x, y = 300 + 420 * _m.cos(_m.radians(a)), 500 + 420 * _m.sin(_m.radians(a))
        x2, y2 = 300 + (400 if a % 15 else 385) * _m.cos(_m.radians(a)), 500 + (400 if a % 15 else 385) * _m.sin(_m.radians(a))
        d.line([(x, y), (x2, y2)], fill=(230, 230, 230), width=2)
    pts = [(300, 470), (330, 330), (310, 220), (380, 120)]
    d.line(pts, fill=(230, 90, 230), width=5)
    for p in pts[1:]: d.polygon([(p[0], p[1] - 10), (p[0] + 10, p[1]), (p[0], p[1] + 10), (p[0] - 10, p[1])], outline=(230, 90, 230))
    for x, y in ((170, 260), (450, 300), (220, 150)): d.ellipse([x - 7, y - 7, x + 7, y + 7], outline=(90, 220, 255), width=3)
    d.polygon([(300, 460), (285, 500), (315, 500)], outline=(255, 255, 255), width=3)
    d.rectangle([20, 20, 140, 44], fill=(110, 255, 140)); d.rectangle([460, 20, 580, 44], fill=(90, 200, 255))
    _bingkai_layar(im); simpan(im, "layar_nd.png")


def layar_mesin():
    """Layar mesin generik: empat busur jarum + batang-batang kecil."""
    w, h = 600, 560
    im = Image.new("RGB", (w, h), (8, 10, 16)); d = ImageDraw.Draw(im)
    for i, (cx, cy) in enumerate(((160, 140), (440, 140), (160, 330), (440, 330))):
        d.arc([cx - 90, cy - 90, cx + 90, cy + 90], 160, 380, fill=(230, 230, 230), width=4)
        d.pieslice([cx - 86, cy - 86, cx + 86, cy + 86], 160, 250 + i * 12, fill=(40, 70, 60))
        d.arc([cx - 90, cy - 90, cx + 90, cy + 90], 350, 380, fill=(230, 60, 60), width=6)
        d.rectangle([cx - 40, cy + 20, cx + 40, cy + 52], outline=(230, 230, 230), width=2)
        for k in range(3): d.rectangle([cx - 30 + k * 22, cy + 28, cx - 18 + k * 22, cy + 44], fill=(110, 255, 140))
    for k in range(10):
        d.rectangle([60 + k * 50, 440, 90 + k * 50, 520], outline=(200, 200, 200), width=2)
        d.rectangle([62 + k * 50, 470 + (k * 7) % 40, 88 + k * 50, 518], fill=(90, 200, 255))
    _bingkai_layar(im); simpan(im, "layar_mesin.png")


def panel_atas():
    """Panel atas kokpit: kotak-kotak panel abu, sakelar, tombol-lampu kuning/putih, garis pemisah putih (tanpa teks terbaca)."""
    rr = random.Random(5)
    w, h = 1400, 1000
    im = Image.new("RGB", (w, h), (64, 70, 78)); d = ImageDraw.Draw(im)
    for gx in range(4):
        for gy in range(5):
            x0, y0 = 30 + gx * 345, 30 + gy * 192
            d.rectangle([x0, y0, x0 + 325, y0 + 172], fill=(54, 60, 68), outline=(210, 214, 220), width=3)
            for k in range(rr.randint(3, 6)):
                x = x0 + 30 + k * 52; y = y0 + rr.choice((50, 100))
                if rr.random() < 0.5:
                    d.rectangle([x - 16, y - 14, x + 16, y + 14], fill=(28, 30, 34), outline=(150, 150, 150))
                    d.rectangle([x - 12, y - 10, x + 12, y - 2], fill=(255, 200, 80) if rr.random() < 0.3 else (230, 230, 230))
                else:
                    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(30, 32, 36), outline=(170, 170, 170), width=2)
                    d.line([(x, y), (x + 8, y - 16)], fill=(230, 230, 230), width=5)
                d.rectangle([x - 18, y + 30, x + 18, y + 34], fill=(200, 200, 200))
    simpan(im, "panel_atas.png")


def panel_mcp():
    """Strip panel kendali otomatis di pelindung silau: jendela angka oranye + kenop."""
    w, h = 1600, 200
    im = Image.new("RGB", (w, h), (58, 62, 70)); d = ImageDraw.Draw(im)
    for k in range(6):
        x = 70 + k * 255
        d.rectangle([x, 40, x + 130, 100], fill=(12, 12, 14), outline=(160, 160, 160), width=2)
        for i in range(3): d.rectangle([x + 12 + i * 38, 52, x + 40 + i * 38, 88], fill=(255, 150, 40))
        d.ellipse([x + 150, 40, x + 210, 100], fill=(30, 32, 36), outline=(200, 200, 200), width=3)
        d.rectangle([x, 125, x + 210, 160], fill=(40, 44, 50), outline=(180, 180, 180))
    simpan(im, "panel_mcp.png")


def plakat_pintu():
    """Stiker peringatan kecil di pintu kokpit (piktogram, tanpa teks terbaca)."""
    im = Image.new("RGB", (400, 260), (250, 248, 240)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 399, 259], outline=(200, 30, 30), width=18)
    d.rectangle([40, 40, 360, 80], fill=(200, 30, 30))
    d.rectangle([150, 110, 250, 220], outline=(40, 40, 40), width=10); d.arc([165, 70, 235, 150], 180, 360, fill=(40, 40, 40), width=10)
    for k in range(3): d.rectangle([40, 120 + k * 35, 120, 132 + k * 35], fill=(120, 120, 120)); d.rectangle([280, 120 + k * 35, 360, 132 + k * 35], fill=(120, 120, 120))
    simpan(im, "plakat_pintu.png")


if __name__ == "__main__":
    papan_tulis(); tv_langit(); kalender("2016", "kal_2016.png"); kalender("2026", "kal_2026.png"); kalender("2026", "kal_mei.png", bulan="MEI")
    layar_dok(); foto_pintu(); kota_malam()
    layar_pfd(); layar_nd(); layar_mesin(); panel_atas(); panel_mcp(); plakat_pintu()
