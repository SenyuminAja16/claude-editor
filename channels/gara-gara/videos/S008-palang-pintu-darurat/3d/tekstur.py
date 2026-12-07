"""Tekstur 2D Short 008 "Cukup Didorong":
papan EXIT hijau (lampu darurat), papan arah "TANGGA DARURAT", papan "CLOSED" 1904 (papan kayu dicat), papan toko "HARDWARE",
koran 1903 dengan judul tak terbaca + gambar gedung terbakar (tanpa nama koran asli), kertas gambar teknik palang pintu (sketsa garis,
bukan gambar paten asli), poster film generik bioskop (tanpa judul nyata), label laci toko perkakas.
python3 -I tekstur.py → PNG di ./tekstur/. Tanpa logo merek/instansi (storyboard.md "Aturan khusus").
"""
import os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
NOTO = "/usr/share/fonts/truetype/noto/"
NB = lambda px: ImageFont.truetype(NOTO + "NotoSans-Bold.ttf", px)
NR = lambda px: ImageFont.truetype(NOTO + "NotoSans-Regular.ttf", px)
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SB = lambda px: ImageFont.truetype(SERIF, px) if os.path.exists(SERIF) else NB(px)


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def tengah(d, cx, y, teks, f, warna):
    w = d.textlength(teks, font=f); d.text((cx - w / 2, y), teks, font=f, fill=warna)


def kertas(W_, H_, dasar="#efe6d2", seed=1, bintik=1400):
    rr = random.Random(seed); im = Image.new("RGB", (W_, H_), dasar); d = ImageDraw.Draw(im)
    for _ in range(bintik):
        x, y = rr.randrange(W_), rr.randrange(H_); c = rr.randint(-18, 8)
        b = tuple(max(0, min(255, int(dasar[i:i + 2], 16) + c)) for i in (1, 3, 5))
        d.point((x, y), fill=b)
    return im


def orang_lari(d, x, y, s, warna):
    """Piktogram orang berlari (gaya tanda keluar umum, digambar sendiri)."""
    k = lambda a, b: (x + a * s, y + b * s)
    d.ellipse([k(0.55, 0.0), k(0.8, 0.25)], fill=warna)
    w = int(0.11 * s)
    for p, q in (((0.6, 0.3), (0.45, 0.62)), ((0.45, 0.62), (0.2, 0.75)), ((0.45, 0.62), (0.6, 0.78)), ((0.6, 0.78), (0.55, 1.0)),
                 ((0.58, 0.36), (0.85, 0.5)), ((0.58, 0.36), (0.3, 0.42)), ((0.2, 0.75), (0.08, 0.95))):
        d.line([k(*p), k(*q)], fill=warna, width=w)


def papan_exit():
    im = Image.new("RGB", (800, 300), "#0f8a4a"); d = ImageDraw.Draw(im)
    d.rectangle([10, 10, 789, 289], outline="#e9fff2", width=8)
    orang_lari(d, 40, 50, 200, "#f4fff8")
    tengah(d, 530, 60, "EXIT", NB(170), "#f4fff8")
    simpan(im, "exit.png")


def papan_arah():
    im = Image.new("RGB", (1200, 240), "#f2f0ea"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1199, 239], outline="#0f8a4a", width=14)
    d.text((50, 62), "TANGGA DARURAT", font=NB(96), fill="#0f6a3a")
    d.polygon([(1150, 120), (1070, 55), (1070, 185)], fill="#0f6a3a")
    simpan(im, "arah_tangga.png")


def papan_closed():
    rr = random.Random(4); im = Image.new("RGB", (1200, 360), "#7a5a3a"); d = ImageDraw.Draw(im)
    for y in range(0, 360, 6):
        d.line([(0, y), (1200, y + rr.randint(-2, 2))], fill=rr.choice(("#6e5032", "#84623f", "#735536")), width=3)
    for x in (40, 1160):
        for y in (60, 300): d.ellipse([x - 12, y - 12, x + 12, y + 12], fill="#3a3a3a")
    tengah(d, 600, 70, "CLOSED", SB(210), "#f0e8d6")
    simpan(im, "closed.png")


def papan_hardware():
    im = Image.new("RGB", (1600, 300), "#1f3a2e"); d = ImageDraw.Draw(im)
    d.rectangle([14, 14, 1585, 285], outline="#d8c27a", width=10)
    tengah(d, 800, 50, "HARDWARE", SB(180), "#e8d9a8")
    simpan(im, "hardware.png")


def koran():
    """Halaman depan koran 1903: judul besar tak terbaca (blok huruf kabur), gambar gedung terbakar, kolom teks abu."""
    rr = random.Random(9); W_, H_ = 1000, 1400
    im = kertas(W_, H_, "#e8e0cc", seed=3, bintik=5000); d = ImageDraw.Draw(im)
    d.rectangle([40, 40, W_ - 40, 150], fill="#e8e0cc"); d.line([(40, 160), (W_ - 40, 160)], fill="#2a2620", width=4)
    for i in range(9):  # papan nama koran: goresan hitam tebal tanpa huruf
        x = 120 + i * 85; d.rectangle([x, 60, x + 60, 140], fill="#26221c")
    for k, y in enumerate((190, 290)):  # judul besar kabur
        x = 60
        while x < W_ - 90:
            w = rr.randint(60, 150); d.rectangle([x, y, x + w, y + 80], fill="#1c1a16"); x += w + 28
    # gambar gedung terbakar (ukiran kasar)
    gx0, gy0, gx1, gy1 = 80, 420, W_ - 80, 900
    d.rectangle([gx0, gy0, gx1, gy1], fill="#d8d0bc", outline="#2a2620", width=4)
    d.rectangle([260, 600, 740, 900], fill="#6a6458")
    for x in range(290, 720, 70):
        for y in (640, 740): d.rectangle([x, y, x + 36, y + 60], fill="#2a2620")
    d.polygon([(240, 600), (500, 520), (760, 600)], fill="#4a463c")
    for i in range(26):
        x = rr.randint(250, 760); y = rr.randint(430, 600); r = rr.randint(20, 60)
        d.ellipse([x - r, y - r, x + r, y + r], fill=rr.choice(("#3a3630", "#4e4a42", "#5e5a50")))
    for c in range(3):  # kolom teks
        x0 = 60 + c * 300
        for y in range(940, H_ - 60, 22):
            d.line([(x0, y), (x0 + rr.randint(220, 270), y)], fill="#5a564c", width=6)
    im = im.filter(ImageFilter.GaussianBlur(1.2))
    simpan(im, "koran.png")


def gambar_teknik():
    """Kertas gambar: daun pintu tampak depan dengan palang melintang + detail kait (sketsa garis biru-tinta)."""
    W_, H_ = 1400, 1000; im = kertas(W_, H_, "#ece6d4", seed=7, bintik=3000); d = ImageDraw.Draw(im)
    t = "#23324e"
    d.rectangle([30, 30, W_ - 30, H_ - 30], outline=t, width=4)
    d.rectangle([140, 110, 560, 900], outline=t, width=6)           # daun pintu
    d.rectangle([170, 470, 530, 520], outline=t, width=6)           # palang
    for x in (190, 510): d.line([(x, 470), (x, 430)], fill=t, width=5)
    d.line([(540, 495), (540, 160)], fill=t, width=4); d.rectangle([525, 130, 555, 165], outline=t, width=4)  # batang ke kait atas
    d.line([(140, 940), (560, 940)], fill=t, width=3); d.line([(170, 960), (530, 960)], fill=t, width=3)
    for x in (140, 560, 170, 530): d.line([(x, 930), (x, 970)], fill=t, width=3)
    # detail kait (lingkaran perbesaran)
    d.ellipse([760, 140, 1260, 640], outline=t, width=5)
    d.rectangle([900, 330, 1120, 380], outline=t, width=5); d.line([(1010, 380), (1010, 520)], fill=t, width=5)
    d.arc([940, 460, 1080, 600], 200, 340, fill=t, width=5); d.line([(1150, 280), (1100, 340)], fill=t, width=4)
    rr = random.Random(2)
    for y in range(700, 920, 34):
        d.line([(760, y), (760 + rr.randint(260, 460), y)], fill="#55607a", width=4)
    simpan(im, "gambar_teknik.png")


def poster_film():
    rr = random.Random(5); im = Image.new("RGB", (600, 900), "#1a2a4a"); d = ImageDraw.Draw(im)
    for i in range(40):
        y = rr.randint(0, 900); x0 = rr.randint(-100, 500); d.ellipse([x0, y, x0 + rr.randint(60, 300), y + rr.randint(40, 200)], fill=rr.choice(("#2a4a7a", "#3a2a5a", "#c86a3a")))
    d.ellipse([170, 260, 430, 520], fill="#f0b850")
    for y in (660, 730): d.rectangle([90, y, 510, y + 46], fill="#f2efe6")
    simpan(im.filter(ImageFilter.GaussianBlur(2)), "poster_film.png")


def label_laci():
    im = kertas(240, 90, "#efe6cf", seed=11, bintik=200); d = ImageDraw.Draw(im)
    d.rectangle([4, 4, 235, 85], outline="#3a3020", width=4)
    d.line([(40, 46), (200, 46)], fill="#3a3020", width=10)
    simpan(im, "label_laci.png")


def layar_film():
    im = Image.new("RGB", (1600, 700), "#1c3c6c"); d = ImageDraw.Draw(im)
    d.ellipse([200, 120, 700, 620], fill="#6aa0d8"); d.rectangle([0, 520, 1600, 700], fill="#122a4a")
    d.polygon([(900, 520), (1150, 220), (1400, 520)], fill="#16305a")
    simpan(im.filter(ImageFilter.GaussianBlur(6)), "layar_film.png")


def latar_bulan():
    """Latar panggung pertunjukan: langit malam biru tua, bulan sabit besar, siluet istana dongeng (kain lukis)."""
    rr = random.Random(8); W_, H_ = 2000, 1200; im = Image.new("RGB", (W_, H_), "#1a2a5a"); d = ImageDraw.Draw(im)
    for y in range(H_):
        t = y / H_; c = tuple(int(a + (b - a) * t) for a, b in ((26, 58), (42, 72), (90, 120)))
        d.line([(0, y), (W_, y)], fill=c)
    for _ in range(160):
        x, y = rr.randrange(W_), rr.randrange(int(H_ * 0.6)); r = rr.choice((2, 3, 4)); d.ellipse([x, y, x + r, y + r], fill="#e8ecff")
    d.ellipse([1300, 150, 1620, 470], fill="#f4eec8"); d.ellipse([1380, 120, 1700, 440], fill="#1e2e5e")
    d.rectangle([300, 700, 900, 1200], fill="#121c3c")
    for x in (300, 520, 760):
        d.rectangle([x, 520, x + 140, 1200], fill="#121c3c"); d.polygon([(x - 20, 520), (x + 70, 380), (x + 160, 520)], fill="#121c3c")
    for x, y in ((360, 800), (600, 760), (800, 820)): d.rectangle([x, y, x + 34, y + 56], fill="#e8c86a")
    d.polygon([(0, 1200), (0, 950), (500, 1050), (1100, 920), (1600, 1020), (2000, 900), (2000, 1200)], fill="#0e1830")
    simpan(im.filter(ImageFilter.GaussianBlur(1.5)), "latar_bulan.png")


def tetes(d, cx, by, w, h, lean, warna, n=40):
    """Satu lidah api: dasar bulat, ujung runcing melengkung (lean = geser ujung)."""
    import math
    pts = []
    for i in range(n + 1):
        t = i / n                                   # 0 = kiri bawah → 1 = kanan bawah lewat ujung
        a = math.pi * t
        x = -math.cos(a); y = math.sin(a)
        hh = h * (y ** 1.6) if y > 0 else 0
        ww = w / 2 * (1 - (hh / h) ** 0.9) if h else 0
        px = cx + x * ww + lean * (hh / h) ** 2
        pts.append((px, by - hh))
    for i in range(n + 1):                          # dasar bulat
        a = math.pi * i / n
        pts.append((cx + math.cos(a) * w / 2, by + math.sin(a) * w * 0.28))
    d.polygon(pts, fill=warna)


def api_sprite(k):
    """Api kartun berlapis (merah → jingga → kuning → inti putih-kuning), ber-alpha. 4 varian untuk berkedip."""
    rr = random.Random(100 + k); W_, H_ = 600, 1000
    im = Image.new("RGBA", (W_, H_), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lapis = (("#e2381c", 1.0), ("#ff7a1a", 0.78), ("#ffc23a", 0.55), ("#fff2b0", 0.3))
    lidah = [(rr.uniform(-110, 110), rr.uniform(0.55, 1.0), rr.uniform(-90, 90), rr.uniform(0.5, 0.8)) for _ in range(5)]
    for warna, s in lapis:
        for dx, hf, lean, wf in lidah:
            tetes(d, W_ / 2 + dx * s, H_ - 110, 330 * wf * (0.55 + 0.45 * s), 820 * hf * (0.5 + 0.5 * s), lean * s, warna)
    a = im.split()[3].filter(ImageFilter.GaussianBlur(2))
    im.putalpha(a)
    simpan(im, f"api{k}.png")


if __name__ == "__main__":
    papan_exit(); papan_arah(); papan_closed(); papan_hardware(); koran(); gambar_teknik(); poster_film(); label_laci(); layar_film(); latar_bulan()
    for k in range(4): api_sprite(k)
