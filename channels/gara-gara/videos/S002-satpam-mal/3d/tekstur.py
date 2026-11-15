"""Tekstur 2D Short 002 "Cuma Mau Belanja": layar X-ray, papan "Khusus Karyawan", papan pemeriksaan, nomor kamar/lantai.
python3 -I tekstur.py → PNG di ./tekstur/ (dipakai set_A … set_D). Semua dibuat dari bentuk dasar, tanpa merek.
"""
import os, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
JAK7 = lambda px: font("plus-jakarta-sans-latin-700-normal.woff2", px)
COUR = lambda px: font("courier-prime-latin-700-normal.woff2", px)


def botol_poly(cx, cy, w, h):
    bw, nw = w / 2, w * 0.18
    top = cy - h / 2; bot = cy + h / 2; sh = top + h * 0.28; nk = top + h * 0.1
    pts = [(cx - nw, top), (cx + nw, top), (cx + nw, nk)]
    for i in range(9):
        a = i / 8; pts.append((cx + nw + (bw - nw) * math.sin(a * math.pi / 2), nk + (sh - nk) * a))
    pts += [(cx + bw, bot - w * 0.08), (cx + bw - w * 0.08, bot), (cx - bw + w * 0.08, bot), (cx - bw, bot - w * 0.08)]
    for i in range(9):
        a = 1 - i / 8; pts.append((cx - nw - (bw - nw) * math.sin(a * math.pi / 2), nk + (sh - nk) * a))
    pts.append((cx - nw, nk))
    return pts


def layar_xray():
    """Ransel 'Kamu' di X-ray warna palsu (konvensi Short 001): organik oranye, logam biru, campuran hijau.
    Isi: dompet, ponsel, botol minum, kunci, earphone, buku catatan. Layar hampir persegi (monitor 4:3)."""
    W, H = 1600, 1200
    im = Image.new("RGB", (W, H), "#eef1f4"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 80), fill="#26323f")
    d.text((34, 40), "XR-1 · PINTU UTARA", font=COUR(42), fill="#b8c7d6", anchor="lm")
    d.ellipse((W - 76, 22, W - 40, 58), fill="#5fd17a")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    g.rounded_rectangle((200, 200, 1400, 1080), 110, fill=(120, 190, 110, 105), outline=(60, 140, 70, 230), width=16)   # ransel
    g.rounded_rectangle((560, 120, 1040, 230), 50, outline=(60, 140, 70, 230), width=18)                                  # tali gantung
    g.rounded_rectangle((330, 820, 1270, 1040), 60, outline=(60, 140, 70, 200), width=12)                                 # saku depan
    g.rounded_rectangle((300, 300, 760, 700), 22, fill=(236, 150, 60, 150))                                               # buku catatan (organik)
    g.polygon(botol_poly(1130, 560, 230, 640), fill=(236, 140, 50, 190))                                                  # botol minum
    g.rounded_rectangle((820, 330, 960, 600), 20, fill=(35, 70, 165, 225))                                                # ponsel (logam/baterai)
    g.rectangle((842, 360, 938, 560), fill=(25, 50, 135, 240))
    g.rounded_rectangle((430, 860, 700, 1000), 26, fill=(236, 160, 70, 170))                                              # dompet
    g.rectangle((560, 890, 640, 960), fill=(40, 90, 170, 200))                                                            # koin/kartu
    g.ellipse((790, 900, 880, 990), fill=(30, 60, 150, 235)); g.line((880, 945, 1010, 925), fill=(30, 60, 150, 235), width=14)  # kunci
    for i in range(14):                                                                                                   # earphone (kabel)
        a = i / 13; g.ellipse((1060 + 90 * math.cos(a * 6) - 7, 900 + 50 * math.sin(a * 6) - 7, 1060 + 90 * math.cos(a * 6) + 7, 900 + 50 * math.sin(a * 6) + 7), fill=(30, 70, 160, 220))
    lay = lay.filter(ImageFilter.GaussianBlur(2.5))
    im.paste(lay, (0, 0), lay)
    im.save(os.path.join(OUT, "layar_xray.png"))


def papan(nama, teks, bawah=None, W=1600, H=520, isi="#1f3354", huruf="#ffffff", ikon=None):
    im = Image.new("RGB", (W, H), isi); d = ImageDraw.Draw(im)
    d.rounded_rectangle((14, 14, W - 14, H - 14), 30, outline=huruf, width=8)
    x0 = 110
    if ikon == "orang":                                 # piktogram orang berjalan
        d.ellipse((70, 110, 170, 210), fill=huruf); d.rounded_rectangle((90, 220, 150, 360), 26, fill=huruf)
        d.line((120, 360, 70, 450), fill=huruf, width=34); d.line((120, 360, 170, 450), fill=huruf, width=34)
        x0 = 230
    elif ikon == "gerbang":                             # piktogram gerbang detektor
        d.rectangle((60, 110, 90, 440), fill=huruf); d.rectangle((190, 110, 220, 440), fill=huruf); d.rectangle((60, 100, 220, 140), fill=huruf)
        d.ellipse((115, 180, 165, 230), fill=huruf); d.rounded_rectangle((118, 240, 162, 360), 18, fill=huruf)
        x0 = 280
    d.text((x0, H / 2 - (45 if bawah else 0)), teks, font=JAK(150 if len(teks) < 14 else 120), fill=huruf, anchor="lm")
    if bawah: d.text((x0 + 4, H / 2 + 110), bawah, font=JAK7(64), fill=huruf, anchor="lm")
    im.save(os.path.join(OUT, nama + ".png"))


def kartu_kunci():
    im = Image.new("RGB", (540, 340), "#f3efe6"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 540, 90), fill="#7a5a2a"); d.rounded_rectangle((40, 150, 200, 260), 14, fill="#c9a24a")
    im.save(os.path.join(OUT, "kartu_kunci.png"))


layar_xray()
papan("papan_karyawan", "Khusus Karyawan", "Selain karyawan dilarang masuk", isi="#7a1f1f", ikon="orang")
papan("papan_periksa", "Pemeriksaan", "Siapkan tas Anda", ikon="gerbang")
kartu_kunci()
print("tekstur ok:", sorted(os.listdir(OUT)))
