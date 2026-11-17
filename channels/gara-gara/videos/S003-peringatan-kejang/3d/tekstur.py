"""Tekstur 2D Short 003 "Pernah Baca Ini?": layar peringatan (HP, TV, konsol), kertas bioskop, kartun & anime karangan sendiri,
papan tulis, pita film, map pedoman, kalender, tag kertas. python3 -I tekstur.py → PNG di ./tekstur/.
Semua dibuat dari bentuk dasar, tanpa merek/logo. Pengikat visual (pemilik 2026-11-15): ikon ⚠ kuning bertanda seru yang SAMA di
setiap layar peringatan (ikon()). Tanpa pola garis/spiral penuh layar (aturan kedip video ini).
"""
import os, math, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
JAK7 = lambda px: font("plus-jakarta-sans-latin-700-normal.woff2", px)
COUR = lambda px: font("courier-prime-latin-700-normal.woff2", px)
KUNING = "#FFC21A"


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def ikon(d, cx, cy, s, isi=KUNING, garis="#1a1a1a"):
    """Ikon peringatan umum: segitiga kuning bersudut bulat + tanda seru hitam (bukan kilat — kilat = bahaya listrik/PLN). s = tinggi segitiga (px)."""
    w = s * 1.15
    p = [(cx, cy - s / 2), (cx + w / 2, cy + s / 2), (cx - w / 2, cy + s / 2)]
    d.polygon(p, fill=isi)
    d.line(p + [p[0]], fill=isi, width=int(s * 0.12), joint="curve")
    for q in p: d.ellipse((q[0] - s * 0.06, q[1] - s * 0.06, q[0] + s * 0.06, q[1] + s * 0.06), fill=isi)
    k = s / 100.0; ox, oy = cx, cy + s * 0.1                       # tanda seru (ISO 7010 W001, peringatan umum)
    d.polygon([(ox - 7.5 * k, oy - 30 * k), (ox + 7.5 * k, oy - 30 * k), (ox + 4.5 * k, oy + 10 * k), (ox - 4.5 * k, oy + 10 * k)], fill=garis)
    d.ellipse((ox - 7.5 * k, oy - 37.5 * k, ox + 7.5 * k, oy - 22.5 * k), fill=garis)
    d.ellipse((ox - 7 * k, oy + 17 * k, ox + 7 * k, oy + 31 * k), fill=garis)


def bungkus(d, teks, f, lebar):
    baris, cur = [], ""
    for w in teks.split():
        c = (cur + " " + w).strip()
        if d.textlength(c, font=f) <= lebar: cur = c
        else: baris.append(cur); cur = w
    if cur: baris.append(cur)
    return baris


def tulis_tengah(d, teks, f, cx, y, lebar, isi, spasi=1.25):
    for b in bungkus(d, teks, f, lebar):
        d.text((cx, y), b, font=f, fill=isi, anchor="ma"); y += f.size * spasi
    return y


# ---------------------------------------------------------------- HP: peringatan gaya aplikasi film (1a, 7a)
def hp_peringatan(tekan=False):
    W, H = 1080, 2340
    im = Image.new("RGB", (W, H), "#060607"); d = ImageDraw.Draw(im)
    d.text((70, 140), "21.47", font=JAK7(46), fill="#d9d9de", anchor="lm")                       # bilah status
    for i in range(4): d.rectangle((W - 230 + i * 26, 160 - i * 10, W - 214 + i * 26, 170), fill="#d9d9de")
    d.rounded_rectangle((W - 110, 128, W - 50, 168), 8, outline="#d9d9de", width=4); d.rectangle((W - 104, 134, W - 70, 162), fill="#d9d9de")
    d.text((70, 280), "‹", font=JAK(90), fill="#e9e9ee", anchor="lm")
    ikon(d, W / 2, 820, 260)
    y = tulis_tengah(d, "Beberapa adegan mengandung efek cahaya berkedip yang dapat memengaruhi penonton yang peka cahaya.",
                     JAK7(64), W / 2, 1030, W - 180, "#f4f4f6", 1.3)
    d.rounded_rectangle((90, 1900, W - 90, 1912), 6, fill="#3a3a40"); d.rounded_rectangle((90, 1900, 130, 1912), 6, fill="#e8e8ec")
    d.ellipse((112, 1888, 148, 1924), fill="#ffffff")
    d.text((90, 1960), "0:00", font=JAK7(38), fill="#9c9ca4", anchor="lm"); d.text((W - 90, 1960), "1:52:08", font=JAK7(38), fill="#9c9ca4", anchor="rm")
    bx = (W / 2 - 250, 1580, W / 2 + 250, 1720)
    if tekan:
        d.rounded_rectangle(bx, 70, fill="#f4f4f6"); d.text((W / 2, 1650), "Lanjutkan", font=JAK(60), fill="#111114", anchor="mm")
    else:
        d.rounded_rectangle(bx, 70, outline="#f4f4f6", width=8); d.text((W / 2, 1650), "Lanjutkan", font=JAK(60), fill="#f4f4f6", anchor="mm")
    simpan(im, "hp_peringatan_tekan.png" if tekan else "hp_peringatan.png")


def hp_film():
    """Film yang sedang diputar (7b, akhir): pemandangan senja tenang, tanpa kedip."""
    W, H = 1080, 2340
    im = Image.new("RGB", (W, H), "#000000"); d = ImageDraw.Draw(im)
    fr = Image.new("RGB", (W, 610)); g = ImageDraw.Draw(fr)
    for y in range(610):
        a = y / 610; g.line((0, y, W, y), fill=(int(240 - 120 * a), int(150 - 60 * a), int(110 + 30 * a)))
    g.ellipse((640, 300, 820, 480), fill="#ffd58a")
    for i, (x, h) in enumerate(((0, 260), (260, 330), (520, 240), (760, 310))):
        g.polygon([(x - 120, 610), (x + 140, 610 - h), (x + 400, 610)], fill=(70 - i * 8, 60 - i * 6, 90 - i * 5))
    im.paste(fr, (0, 860))
    simpan(im, "hp_film.png")


def anime(ledakan):
    """Anime laga karangan sendiri di HP (6a): dua tokoh di atap kota senja; ledakan bulat oranye (tanpa garis-garis kilat)."""
    W, H = 1080, 2340
    im = Image.new("RGB", (W, H), "#000000")
    fr = Image.new("RGB", (W, 610)); g = ImageDraw.Draw(fr)
    for y in range(610):
        a = y / 610; g.line((0, y, W, y), fill=(int(70 + 120 * a), int(60 + 50 * a), int(120 - 20 * a)))
    for i in range(14):
        x = i * 82; h = 120 + (i * 53) % 170
        g.rectangle((x, 610 - h, x + 70, 610), fill=(40, 36, 60))
        for wy in range(610 - h + 14, 600, 28):
            g.rectangle((x + 12, wy, x + 24, wy + 10), fill=(255, 214, 120)); g.rectangle((x + 44, wy, x + 56, wy + 10), fill=(255, 214, 120))
    for cx, c, rambut in ((300, "#3a6fd8", "#1d1d2a"), (780, "#d84a3a", "#f1d36b")):
        g.ellipse((cx - 38, 330, cx + 38, 406), fill="#f2c9a0"); g.pieslice((cx - 44, 318, cx + 44, 400), 180, 360, fill=rambut)
        g.polygon([(cx - 46, 410), (cx + 46, 410), (cx + 60, 560), (cx - 60, 560)], fill=c)
    if ledakan:
        lay = Image.new("RGBA", (W, 610), (0, 0, 0, 0)); h = ImageDraw.Draw(lay)
        for r, col in ((330, (255, 120, 40, 200)), (250, (255, 170, 60, 230)), (170, (255, 220, 120, 255)), (90, (255, 248, 210, 255))):
            h.ellipse((540 - r, 330 - r, 540 + r, 330 + r), fill=col)
        lay = lay.filter(ImageFilter.GaussianBlur(14)); fr.paste(lay, (0, 0), lay)
    im.paste(fr, (0, 860))
    simpan(im, "anime_ledakan.png" if ledakan else "anime_normal.png")


# ---------------------------------------------------------------- bioskop (1b)
def kertas_bioskop():
    W, H = 1240, 1754
    im = Image.new("RGB", (W, H), "#fbfaf6"); d = ImageDraw.Draw(im)
    ikon(d, W / 2, 330, 330)
    d.text((W / 2, 600), "PERINGATAN", font=JAK(130), fill="#c8261d", anchor="ma")
    y = tulis_tengah(d, "Film ini menggunakan efek lampu flash dan strobo yang bisa menimbulkan kekambuhan pada penderita epilepsi photosensitive.",
                     JAK7(66), W / 2, 830, W - 200, "#1b1b1d", 1.35)
    d.line((140, H - 230, W - 140, H - 230), fill="#c9c6bf", width=4)
    d.text((W / 2, H - 170), "Terima kasih atas perhatian Anda", font=JAK7(46), fill="#6d6a64", anchor="ma")
    simpan(im, "kertas_bioskop.png")


def poster_generik(i):
    """Poster film buram tanpa judul nyata."""
    W, H = 700, 1000; r = random.Random(i)
    c1, c2 = (("#2a1f3d", "#d4553a"), ("#0f2b3a", "#e0b84a"), ("#3a1212", "#8fb4d9"))[i % 3]
    im = Image.new("RGB", (W, H), c1); d = ImageDraw.Draw(im)
    for k in range(7):
        x, y, s = r.randint(0, W), r.randint(100, H - 300), r.randint(120, 380)
        d.ellipse((x - s, y - s, x + s, y + s), fill=c2 if k % 2 else "#f1e6d0")
    d.rectangle((0, H - 260, W, H), fill="#111111")
    for k in range(3): d.rectangle((80, H - 210 + k * 60, W - 80 - r.randint(0, 220), H - 180 + k * 60), fill="#cfcfcf")
    im = im.filter(ImageFilter.GaussianBlur(5))
    simpan(im, f"poster{i}.png")


# ---------------------------------------------------------------- TV Jepang: kartun karangan sendiri (1c, 3a, 4a, 5c)
def kartun(teks=False, ledak=False):
    """Kartun abstrak karangan sendiri (BUKAN Pokémon): padang hijau, makhluk bulat oranye bermata besar, awan. 4:3."""
    W, H = 960, 720
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        a = y / H; d.line((0, y, W, y), fill=(int(120 + 80 * a), int(190 + 30 * a), int(250 - 20 * a)))
    d.ellipse((-200, 470, 700, 1000), fill="#5cbf5a"); d.ellipse((380, 500, 1250, 1050), fill="#4aa84c")
    for x, y in ((150, 120), (640, 90)):
        for dx, r_ in ((0, 46), (50, 60), (110, 44)): d.ellipse((x + dx - r_, y - r_, x + dx + r_, y + r_), fill="#ffffff")
    if ledak:   # ledakan kartun membeku (4a): gumpalan merah & biru lembut tak beraturan — BUKAN lingkaran konsentris/garis (pedoman 1998)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay); r = random.Random(9)
        for k in range(26):
            a = r.uniform(0, 2 * math.pi); dist = r.uniform(0, 190); s = r.randint(70, 150)
            x, y = 480 + dist * math.cos(a), 370 + dist * math.sin(a) * 0.8
            col = (226, 52, 42, 235) if k % 2 else (58, 91, 224, 235)
            g.ellipse((x - s, y - s, x + s, y + s), fill=col)
        g.ellipse((400, 290, 560, 450), fill=(255, 216, 74, 255))
        lay = lay.filter(ImageFilter.GaussianBlur(10)); im.paste(lay, (0, 0), lay)
    else:
        cx, cy = 470, 470                                             # makhluk bulat
        d.ellipse((cx - 120, cy - 120, cx + 120, cy + 110), fill="#ff9a3c")
        d.ellipse((cx - 70, cy - 60, cx - 20, cy), fill="#ffffff"); d.ellipse((cx + 20, cy - 60, cx + 70, cy), fill="#ffffff")
        d.ellipse((cx - 55, cy - 45, cx - 30, cy - 15), fill="#222"); d.ellipse((cx + 35, cy - 45, cx + 60, cy - 15), fill="#222")
        d.arc((cx - 40, cy + 10, cx + 40, cy + 60), 10, 170, fill="#7a3510", width=8)
        d.ellipse((cx - 150, cy - 10, cx - 100, cy + 40), fill="#ff9a3c"); d.ellipse((cx + 100, cy - 10, cx + 150, cy + 40), fill="#ff9a3c")
    if teks:    # tulisan pojok sesudah 1998 (1c, 5c)
        f = JAK7(30); lw = max(d.textlength(b, font=f) for b in ("Tonton di ruangan terang,", "jauh dari TV"))
        x0 = W - 22 - (lw + 150)
        d.rounded_rectangle((x0, 24, W - 22, 160), 18, fill=(0, 0, 0))
        ikon(d, x0 + 58, 92, 70)
        y = 46
        for b in ("Tonton di ruangan terang,", "jauh dari TV"):
            d.text((x0 + 112, y), b, font=f, fill="#ffffff"); y += 42
    simpan(im, "kartun" + ("_teks" if teks else "") + ("_ledak" if ledak else "") + ".png")


def kalender():
    W, H = 600, 820
    im = Image.new("RGB", (W, H), "#fdfbf5"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 300), fill="#c9d9c2")
    d.polygon([(120, 300), (300, 70), (480, 300)], fill="#6f8fb0"); d.polygon([(245, 140), (300, 70), (355, 140), (325, 125), (300, 145), (272, 125)], fill="#ffffff")   # gunung bersalju
    d.text((40, 330), "1997", font=JAK7(54), fill="#333"); d.text((W - 40, 330), "12", font=JAK(110), fill="#c8261d", anchor="ra")
    hari = 1; start = 1   # 1 Des 1997 = Senin
    for r_ in range(5):
        for c in range(7):
            i = r_ * 7 + c
            if i < start or hari > 31: continue
            x, y = 50 + c * 74, 480 + r_ * 64
            d.text((x, y), str(hari), font=JAK7(34), fill="#c8261d" if c == 0 else "#333")
            if hari == 16: d.ellipse((x - 14, y - 12, x + 54, y + 50), outline="#2a62b5", width=4)
            hari += 1
    simpan(im, "kalender_1997.png")


# ---------------------------------------------------------------- konsol 1993 (6b)
def konsol_peringatan():
    W, H = 960, 720
    im = Image.new("RGB", (W, H), "#05060a"); d = ImageDraw.Draw(im)
    ikon(d, W / 2, 150, 150)
    d.text((W / 2, 270), "PERINGATAN KESEHATAN", font=JAK(58), fill="#ffffff", anchor="ma")
    tulis_tengah(d, "Sebagian kecil orang dapat mengalami kejang karena kilatan cahaya atau pola tertentu di layar.",
                 JAK7(36), W / 2, 370, W - 160, "#e6e6ea", 1.35)
    d.text((W / 2, 640), "Tekan tombol apa saja", font=COUR(32), fill="#9ea0a8", anchor="ma")
    simpan(im, "konsol_peringatan.png")


# ---------------------------------------------------------------- rapat 1998 (5a, 5b) & diorama (6c)
def papan_tulis():
    """Isi papan tulis 5b (digambar dokter): kotak '1 detik' dengan tiga tanda kedip + kotak merah dilingkari + ⚠."""
    W, H = 1600, 900
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    biru, merah = (35, 70, 160, 255), (200, 38, 29, 255)
    d.rounded_rectangle((90, 170, 980, 520), 20, outline=biru, width=10)
    d.text((535, 20), "1 detik", font=font("kalam-latin-700-normal.woff2", 80), fill=biru, anchor="ma")
    for i in range(3):                                                                   # tiga lampu
        x = 240 + i * 270
        d.ellipse((x - 70, 260, x + 70, 400), outline=biru, width=10)
        for a in range(8):
            t = a * math.pi / 4; d.line((x + 92 * math.cos(t), 330 + 92 * math.sin(t), x + 118 * math.cos(t), 330 + 118 * math.sin(t)), fill=biru, width=8)
    d.text((535, 560), "maks. 3×", font=font("kalam-latin-700-normal.woff2", 110), fill=biru, anchor="ma")
    d.rectangle((1170, 220, 1400, 450), fill=merah)                                      # warna merah dilingkari
    d.ellipse((1100, 150, 1470, 520), outline=merah, width=12)
    ikon(d, 1285, 680, 170, garis=(26, 26, 26, 255))
    simpan(im, "papan_tulis.png")


def map_pedoman():
    W, H = 900, 1200
    im = Image.new("RGB", (W, H), "#e9dfc8"); d = ImageDraw.Draw(im)
    d.rectangle((60, 60, W - 60, H - 60), outline="#8a7a5c", width=6)
    d.text((W / 2, 220), "PEDOMAN", font=JAK(110), fill="#2b2b2b", anchor="ma")
    tulis_tengah(d, "Teknik Visual Animasi dan Sejenisnya", JAK7(56), W / 2, 380, W - 200, "#3b3b3b")
    d.text((W / 2, 620), "April 1998", font=COUR(56), fill="#3b3b3b", anchor="ma")
    d.ellipse((560, 820, 800, 1060), outline="#c8261d", width=14)                        # cap merah (hanko) tanpa nama
    d.ellipse((610, 870, 750, 1010), outline="#c8261d", width=8)
    d.line((640, 940, 720, 940), fill="#c8261d", width=10); d.line((680, 900, 680, 980), fill="#c8261d", width=10)
    simpan(im, "map_pedoman.png")


def tag(teks, sub, nama):
    """Tag kertas bertali (gaya label channel): angka tahun serif besar + keterangan mesin tik."""
    W, H = 700, 360
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(70, 0), (W, 0), (W, H), (70, H), (0, H / 2)], fill="#f3e6c8")
    d.ellipse((40, H / 2 - 18, 76, H / 2 + 18), fill="#b98a4a")
    d.text((W / 2 + 30, 60), teks, font=font("fraunces-latin-900-normal.woff2", 150) if os.path.exists(os.path.join(FD, "fraunces-latin-900-normal.woff2")) else JAK(150), fill="#2a2016", anchor="ma")
    d.text((W / 2 + 30, 250), sub, font=COUR(52), fill="#5a4630", anchor="ma")
    simpan(im, nama)


def pita_film():
    """Pita film: bingkai bergantian merah & biru (4b). Bergeser pelan di adegan — tidak pernah berkedip."""
    n, fw, H = 10, 300, 300
    W = n * fw
    im = Image.new("RGB", (W, H), "#1a1716"); d = ImageDraw.Draw(im)
    for i in range(n):
        x = i * fw
        d.rectangle((x + 22, 52, x + fw - 22, H - 52), fill="#e2342a" if i % 2 == 0 else "#3a5be0")
        for k in range(5):
            hx = x + 20 + k * 56; d.rounded_rectangle((hx, 12, hx + 30, 34), 5, fill="#efe8dc"); d.rounded_rectangle((hx, H - 34, hx + 30, H - 12), 5, fill="#efe8dc")
    simpan(im, "pita_film.png")


def kota_siang():
    """Pemandangan jendela ruang rapat Tokyo, siang musim semi: gedung pucat + bunga sakura di depan."""
    W, H = 1600, 900; r = random.Random(4)
    im = Image.new("RGB", (W, H)); d = ImageDraw.Draw(im)
    for y in range(H):
        a = y / H; d.line((0, y, W, y), fill=(int(150 + 80 * a), int(195 + 40 * a), int(235 + 10 * a)))
    for i in range(16):
        x = i * 105 + r.randint(-20, 20); h = r.randint(260, 640); c = r.choice(("#d9dde2", "#c7ccd3", "#e6e2da", "#b9c2cc"))
        d.rectangle((x, H - h, x + 95, H), fill=c)
        for wy in range(H - h + 20, H - 10, 34):
            for wx in range(x + 10, x + 85, 22): d.rectangle((wx, wy, wx + 12, wy + 18), fill="#8fa7bd")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    for k in range(260):
        x, y = r.randint(0, W), r.randint(int(H * 0.55), H); s = r.randint(18, 46)
        g.ellipse((x - s, y - s, x + s, y + s), fill=(r.randint(240, 255), r.randint(170, 205), r.randint(195, 220), 235))
    lay = lay.filter(ImageFilter.GaussianBlur(2)); im.paste(lay, (0, 0), lay)
    simpan(im, "kota_siang.png")


if __name__ == "__main__":
    hp_peringatan(False); hp_peringatan(True); hp_film(); anime(False); anime(True)
    kertas_bioskop(); [poster_generik(i) for i in range(3)]
    kartun(); kartun(teks=True); kartun(ledak=True); kalender()
    konsol_peringatan(); papan_tulis(); map_pedoman(); pita_film(); kota_siang()
    tag("1993", "game", "tag_1993.png"); tag("1997", "TV Jepang", "tag_1997.png")
