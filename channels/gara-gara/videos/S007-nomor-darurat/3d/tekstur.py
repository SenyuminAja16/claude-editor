"""Tekstur 2D Short 007 "Kok Cuma Tiga Angka?":
layar kunci HP Android generik dengan tombol "Panggilan darurat", papan angka darurat (kosong / 1 / 11 / 112) + panel kontak bernomor
panjang (nomor contoh jelas palsu), kartu 999 gaya 1937 (kertas krem, bingkai merah, tanpa teks lain), label kertas 999/112 untuk globe,
layar dinding call center "112" + peta kota fiktif, monitor petugas, poster kecil kios, papan nomor sentral.
python3 -I tekstur.py → PNG di ./tekstur/. Tanpa logo merek/instansi (storyboard.md "Aturan khusus"). Huruf UI: Noto Sans.
dunia.png (globe) disalin dari S006 (garis pantai Natural Earth 50m).
"""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
NOTO = "/usr/share/fonts/truetype/noto/"
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
NR = lambda px: ImageFont.truetype(NOTO + "NotoSans-Regular.ttf", px)
NB = lambda px: ImageFont.truetype(NOTO + "NotoSans-Bold.ttf", px)
NL = lambda px: ImageFont.truetype(NOTO + "NotoSans-Light.ttf", px) if os.path.exists(NOTO + "NotoSans-Light.ttf") else NR(px)
W, H = 1080, 2340


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def tengah(d, cx, y, teks, f, warna):
    w = d.textlength(teks, font=f); d.text((cx - w / 2, y), teks, font=f, fill=warna)


def kertas(W_, H_, dasar="#efe6d2", seed=1, bintik=1400):
    im = Image.new("RGB", (W_, H_), dasar); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(bintik):
        x, y = r.randrange(W_), r.randrange(H_); c = r.randint(-14, 6)
        d.point((x, y), fill=tuple(max(0, min(255, int(dasar[i:i + 2], 16) + c)) for i in (1, 3, 5)))
    return im


def wallpaper():
    """Gradien malam biru-ungu dengan bukit lembut (wallpaper generik)."""
    im = Image.new("RGB", (W, H)); px = im.load()
    for y in range(H):
        t = y / H
        c = (int(28 + 40 * t), int(36 + 30 * t), int(78 + 20 * (1 - t)))
        for x in range(W): px[x, y] = c
    d = ImageDraw.Draw(im)
    d.ellipse((-500, 1650, 1300, 2900), fill="#2b3566"); d.ellipse((200, 1800, 1800, 3000), fill="#232b55")
    r = random.Random(7)
    for _ in range(90):
        x, y = r.randrange(W), r.randrange(1500); s = r.choice((2, 2, 3, 4))
        d.ellipse((x, y, x + s, y + s), fill="#e8ecff")
    return im.filter(ImageFilter.GaussianBlur(1.2))


def status_bar(d, warna="#ffffff"):
    d.text((60, 34), "21.08", font=NB(40), fill=warna)
    for i, h in enumerate((14, 22, 30, 38)):
        d.rectangle((830 + i * 16, 78 - h, 840 + i * 16, 78), fill=warna)
    d.rounded_rectangle((920, 44, 1000, 80), 8, outline=warna, width=4); d.rectangle((926, 50, 976, 74), fill=warna)
    d.rectangle((1002, 54, 1008, 70), fill=warna)


def bintang(d, cx, cy, r, warna, tebal=7):
    import math
    for i in range(3):
        a = math.pi / 2 + i * math.pi / 3
        d.line((cx - r * math.cos(a), cy - r * math.sin(a), cx + r * math.cos(a), cy + r * math.sin(a)), fill=warna, width=tebal)


def gagang(d, cx, cy, s, warna):
    """Ikon gagang telepon (busur tebal dengan dua ujung)."""
    d.arc((cx - s, cy - s * 0.7, cx + s, cy + s * 1.1), 200, 340, fill=warna, width=int(s * 0.32))
    for sx in (-1, 1):
        d.rounded_rectangle((cx + sx * s * 0.95 - s * 0.28, cy - s * 0.05, cx + sx * s * 0.95 + s * 0.28, cy + s * 0.45), int(s * 0.12), fill=warna)


def layar_kunci():
    im = wallpaper(); d = ImageDraw.Draw(im); status_bar(d)
    tengah(d, W / 2, 330, "21.08", NL(260), "#ffffff")
    tengah(d, W / 2, 640, "Kamis, 19 November", NR(52), "#e6e9ff")
    # ikon gembok
    d.rounded_rectangle((500, 1880, 580, 1950), 12, fill="#ffffff"); d.arc((510, 1830, 570, 1900), 180, 360, fill="#ffffff", width=10)
    tengah(d, W / 2, 1990, "Usap ke atas untuk membuka", NR(40), "#d8dcf5")
    # tombol Panggilan darurat (pil merah muda)
    d.rounded_rectangle((230, 2120, 850, 2230), 55, fill="#ffffff")
    d.ellipse((268, 2146, 324, 2202), fill="#d93025"); bintang(d, 296, 2174, 17, "#ffffff")
    d.text((346, 2140), "Panggilan darurat", font=NB(44), fill="#b3261e")
    simpan(im, "hp_kunci.png")
    return (230 + 850) / 2 / W, (2120 + 2230) / 2 / H


KEYPAD = [["1", "2", "3"], ["4", "5", "6"], ["7", "8", "9"], ["✱", "0", "#"]]
HURUF = {"2": "ABC", "3": "DEF", "4": "GHI", "5": "JKL", "6": "MNO", "7": "PQRS", "8": "TUV", "9": "WXYZ", "0": "+"}
X0, Y0, DX, DY = 230, 1150, 310, 210


def layar_darurat(nomor, nama):
    """Papan angka darurat gelap. Panel atas: kontak contoh dengan nomor panjang (jelas palsu) — pembanding 'belasan angka'."""
    im = Image.new("RGB", (W, H), "#14171c"); d = ImageDraw.Draw(im); status_bar(d)
    tengah(d, W / 2, 150, "Panggilan darurat", NB(54), "#ffb4a9")
    # panel kontak (nomor panjang)
    d.rounded_rectangle((80, 280, 1000, 520), 40, fill="#232830")
    d.ellipse((120, 320, 280, 480), fill="#5b7bd5"); tengah(d, 200, 345, "I", NB(90), "#ffffff")
    d.text((320, 330), "Ibu", font=NB(56), fill="#ffffff")
    d.text((320, 410), "+62 812-0000-0000", font=NR(52), fill="#c9ced8")
    # nomor yang diketik
    if nomor:
        tengah(d, W / 2, 700, nomor, NR(200), "#ffffff")
    else:
        tengah(d, W / 2, 790, "Masukkan nomor", NR(54), "#6f7682")
    for r, baris in enumerate(KEYPAD):
        for c, k in enumerate(baris):
            cx, cy = X0 + c * DX, Y0 + r * DY
            d.ellipse((cx - 92, cy - 92, cx + 92, cy + 92), fill="#262b33")
            if k == "✱": bintang(d, cx, cy - 10, 26, "#ffffff")
            else: tengah(d, cx, cy - 72, k, NR(84), "#ffffff")
            if k in HURUF: tengah(d, cx, cy + 22, HURUF[k], NR(30), "#9aa1ad")
    d.ellipse((W / 2 - 100, 2030, W / 2 + 100, 2230), fill="#1e8e3e")
    # ikon gagang
    gagang(d, W / 2, 2112, 58, "#ffffff")
    simpan(im, nama)


def uv_tombol():
    """Pusat tombol keypad dalam koordinat layar (u, v) −0,5…0,5 (v ke atas)."""
    out = {}
    for r, baris in enumerate(KEYPAD):
        for c, k in enumerate(baris):
            out[k] = ((X0 + c * DX) / W - 0.5, 0.5 - (Y0 + r * DY) / H)
    out["panggil"] = (0.0, 0.5 - 2130 / H)
    return out


def kartu_999(nama="kartu_999.png", teks="999", w=900, h=1200, merah="#b3261e"):
    im = kertas(w, h, "#efe4c8", seed=9); d = ImageDraw.Draw(im)
    d.rectangle((30, 30, w - 30, h - 30), outline=merah, width=22); d.rectangle((70, 70, w - 70, h - 70), outline=merah, width=6)
    f = ImageFont.truetype(NOTO + "NotoSerif-Bold.ttf", 360) if os.path.exists(NOTO + "NotoSerif-Bold.ttf") else NB(360)
    tengah(d, w / 2, h / 2 - 260, teks, f, "#1c1a18")
    # ikon gagang telepon tua di bawah
    gagang(d, w / 2, h - 300, 150, merah)
    simpan(im, nama)


def label_kertas(teks, nama, warna="#1c1a18", dasar="#f2e8cf"):
    im = kertas(520, 300, dasar, seed=len(teks)); d = ImageDraw.Draw(im)
    d.rectangle((10, 10, 510, 290), outline="#8a6a3a", width=8)
    tengah(d, 260, 40, teks, NB(190), warna)
    simpan(im, nama)


def layar_dinding_112():
    im = Image.new("RGB", (1920, 1080), "#0d2a4a"); d = ImageDraw.Draw(im)
    for x in range(0, 1920, 60): d.line((x, 0, x, 1080), fill="#123659", width=2)
    for y in range(0, 1080, 60): d.line((0, y, 1920, y), fill="#123659", width=2)
    d.rounded_rectangle((90, 90, 860, 990), 40, fill="#0a2038")
    tengah(d, 475, 150, "112", JAK(380), "#ffffff")
    tengah(d, 475, 600, "LAYANAN DARURAT", NB(70), "#9fd0ff")
    tengah(d, 475, 700, "24 JAM · BEBAS PULSA", NB(60), "#ffd36b")
    peta(d, (940, 90, 1830, 990), seed=3)
    simpan(im, "layar_112.png")


def peta(d, kotak, seed=1):
    x0, y0, x1, y1 = kotak; r = random.Random(seed)
    d.rectangle(kotak, fill="#e9eef2")
    d.polygon([(x0, y1 - 200), (x0 + 300, y1 - 260), (x1, y1 - 120), (x1, y1), (x0, y1)], fill="#a9d3ea")      # laut/sungai
    for _ in range(14):
        if r.random() < 0.5:
            y = r.uniform(y0, y1); d.line((x0, y, x1, y + r.uniform(-80, 80)), fill="#ffffff", width=r.choice((10, 16)))
        else:
            x = r.uniform(x0, x1); d.line((x, y0, x + r.uniform(-80, 80), y1), fill="#ffffff", width=r.choice((10, 16)))
    d.line((x0, y0 + 200, x1, y1 - 300), fill="#f7c948", width=24)
    for _ in range(5):
        x, y = r.uniform(x0 + 60, x1 - 60), r.uniform(y0 + 60, y1 - 280)
        d.ellipse((x - 22, y - 22, x + 22, y + 22), fill="#e53935", outline="#ffffff", width=6)


def monitor_petugas():
    im = Image.new("RGB", (1600, 1000), "#f2f4f7"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 1600, 90), fill="#1f4e8c"); d.text((40, 18), "Panggilan masuk", font=NB(52), fill="#ffffff")
    peta(d, (40, 130, 980, 960), seed=8)
    for i, (t, c) in enumerate((("Kebakaran", "#e53935"), ("Kecelakaan", "#fb8c00"), ("Medis", "#43a047"))):
        y = 140 + i * 150
        d.rounded_rectangle((1020, y, 1560, y + 120), 18, fill="#ffffff", outline="#d0d5dd", width=3)
        d.ellipse((1045, y + 35, 1095, y + 85), fill=c); d.text((1120, y + 32), t, font=NB(48), fill="#1d2939")
    simpan(im, "monitor_petugas.png")


def antrean_panggilan():
    """Layar 8b? (cadangan) — daftar panggilan, satu baris merah melompat ke atas."""
    pass


def papan_sentral():
    """Papan nomor di atas papan colokan sentral (angka pelanggan kecil, generik)."""
    im = kertas(1400, 120, "#d8c9a4", seed=4); d = ImageDraw.Draw(im)
    for i in range(20):
        d.text((20 + i * 69, 30), f"{3100 + i * 7}", font=NR(36), fill="#3a2a18")
    simpan(im, "papan_sentral.png")


def piringan():
    """Muka piringan telepon putar: cincin angka 1…0 di lubang (dicetak di bawah lubang)."""
    S = 1024; im = Image.new("RGBA", (S, S), (20, 20, 20, 0)); d = ImageDraw.Draw(im)
    d.ellipse((S / 2 - 470, S / 2 - 470, S / 2 + 470, S / 2 + 470), fill="#f1ead8")      # pelat bundar, luar = bakelit hitam
    import math
    for i, k in enumerate("1234567890"):
        a = math.radians(60 + i * 30)           # 1 di kanan atas, berputar berlawanan jarum jam ke 0 di bawah-kanan
        x, y = S / 2 + 360 * math.cos(a), S / 2 - 360 * math.sin(a)
        tengah(d, x, y - 48, k, NB(90), "#1c1a18")
    d.ellipse((S / 2 - 170, S / 2 - 170, S / 2 + 170, S / 2 + 170), fill="#f7f2e6", outline="#b3261e", width=10)
    tengah(d, S / 2, S / 2 - 40, "WELbeck 3104", NR(48), "#1c1a18")
    simpan(im, "piringan.png")


def tanda_toko(teks, nama, dasar="#1f3a2e", warna="#e8d9a8"):
    im = Image.new("RGB", (1200, 200), dasar); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(NOTO + "NotoSerif-Bold.ttf", 110) if os.path.exists(NOTO + "NotoSerif-Bold.ttf") else NB(110)
    tengah(d, 600, 28, teks, f, warna)
    simpan(im, nama)


def nomor_rumah(n, nama):
    im = Image.new("RGB", (300, 300), "#1c1c1e"); d = ImageDraw.Draw(im)
    tengah(d, 150, 40, str(n), NB(180), "#d9c58a")
    simpan(im, nama)


if __name__ == "__main__":
    import json
    uv_darurat = layar_kunci()
    for n, nm in (("", "hp_darurat_0.png"), ("1", "hp_darurat_1.png"), ("11", "hp_darurat_2.png"), ("112", "hp_darurat_3.png")):
        layar_darurat(n, nm)
    kartu_999()
    label_kertas("999", "label_999.png", warna="#b3261e"); label_kertas("112", "label_112.png", warna="#1f4e8c")
    layar_dinding_112(); monitor_petugas(); papan_sentral(); piringan()
    tanda_toko("BAKER & SONS", "toko_1.png"); tanda_toko("TEA ROOM", "toko_2.png", dasar="#5a1e1e"); tanda_toko("NEWS", "toko_3.png", dasar="#1e2f5a")
    nomor_rumah(27, "nomor_27.png")
    json.dump({"tombol_darurat": {"u": uv_darurat[0] - 0.5, "v": 0.5 - uv_darurat[1]}, "keypad": uv_tombol()},
              open(os.path.join(OUT, "titik_layar.json"), "w"), indent=2)
    print("→ titik_layar.json")
