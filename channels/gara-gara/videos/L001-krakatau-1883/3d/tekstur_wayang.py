"""Tekstur uji gaya B (wayang kontemporer): potongan wayang PNG beralpha → tekstur/wayang_*.png (+ wayang.json sendi).
python3 -I tekstur_wayang.py
Gambar disusun dari poligon halus (Catmull-Rom), gradien sunggingan, garis prada emas, dan tatahan (lubang, alpha 0).
Mega mendung = gabungan lingkaran yang dikecilkan berlapis (pita konsentris). Semua dibuat di sini, tanpa aset luar.
"""
import json, math, os, random
from PIL import Image, ImageDraw, ImageFilter

SINI = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(SINI, "tekstur")
SS = 2                                     # supersampel
EMAS = (222, 172, 64); EMAS_TUA = (150, 104, 30); HITAM = (24, 16, 12)


def rgb(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def halus(pts, n=10, tutup=True):
    """Catmull-Rom → titik rapat."""
    P = list(pts); out = []
    m = len(P)
    rng = range(m) if tutup else range(m - 1)
    for i in rng:
        p0 = P[(i - 1) % m] if (tutup or i > 0) else P[i]; p1 = P[i]; p2 = P[(i + 1) % m]
        p3 = P[(i + 2) % m] if (tutup or i + 2 < m) else P[(i + 1) % m]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 +
                                    (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    if not tutup: out.append(P[-1])
    return out


class Kanvas:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
        self.lubang = Image.new("L", (w * SS, h * SS), 255)   # 0 = dilubangi
        self.d = ImageDraw.Draw(self.im)

    def s(self, pts): return [(x * SS, y * SS) for x, y in pts]

    def masker(self, pts, smooth=True):
        m = Image.new("L", self.im.size, 0)
        ImageDraw.Draw(m).polygon(self.s(halus(pts) if smooth else pts), fill=255)
        return m

    def isi(self, pts, c1, c2=None, garis=EMAS, lebar=5, smooth=True, arah="v", m=None):
        """Bidang bergradien (sunggingan) + garis prada."""
        m = m or self.masker(pts, smooth)
        c1 = rgb(c1) if isinstance(c1, str) else c1; c2 = rgb(c2) if isinstance(c2, str) else (c2 or c1)
        bb = m.getbbox()
        if not bb: return m
        g = Image.new("RGBA", self.im.size)
        gd = ImageDraw.Draw(g)
        x0, y0, x1, y1 = bb
        L = (y1 - y0) if arah == "v" else (x1 - x0)
        for k in range(L):
            t = k / max(1, L - 1); c = tuple(int(c1[j] + (c2[j] - c1[j]) * t) for j in range(3)) + (255,)
            if arah == "v": gd.line([(x0, y0 + k), (x1, y0 + k)], fill=c)
            else: gd.line([(x0 + k, y0), (x0 + k, y1)], fill=c)
        self.im.paste(g, (0, 0), m)
        if garis and pts is not None:
            q = self.s(halus(pts) if smooth else pts)
            self.d.line(q + [q[0]], fill=garis, width=lebar * SS, joint="curve")
        return m

    def garis(self, pts, warna=EMAS, lebar=4, smooth=True):
        q = self.s(halus(pts, tutup=False) if smooth else pts)
        self.d.line(q, fill=warna, width=lebar * SS, joint="curve")

    def bulat(self, cx, cy, r, warna, garis=None, lebar=3):
        self.d.ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=warna, outline=garis, width=lebar * SS)

    def tatah(self, m, jarak=22, r=4, tepi=14, pola="grid", seed=1, bentuk="bulat"):
        """Lubang tatahan di dalam masker m (tidak dekat tepi)."""
        rr = random.Random(seed); dl = ImageDraw.Draw(self.lubang)
        W, H = self.im.size; J = jarak * SS; T = tepi * SS; R_ = r * SS
        px = m.load()
        y = 0; baris = 0
        while y < H:
            x = (J // 2 if (pola == "grid" and baris % 2) else 0)
            while x < W:
                ok = all(0 <= x + dx < W and 0 <= y + dy < H and px[x + dx, y + dy] > 128 for dx, dy in ((0, 0), (T, 0), (-T, 0), (0, T), (0, -T)))
                if ok:
                    if bentuk == "bulat":
                        dl.ellipse([x - R_, y - R_, x + R_, y + R_], fill=0)
                    else:                                   # tetes (sumbulan)
                        dl.polygon([(x, y - R_ * 1.8), (x + R_, y), (x, y + R_), (x - R_, y)], fill=0)
                x += J
            y += J; baris += 1

    def simpan(self, nama):
        a = self.im.split()[3]
        from PIL import ImageChops
        a = ImageChops.multiply(a, self.lubang)
        self.im.putalpha(a)
        out = self.im.resize((self.w, self.h), Image.LANCZOS)
        os.makedirs(OUT, exist_ok=True)
        p = os.path.join(OUT, f"wayang_{nama}.png"); out.save(p)
        print("tulis", os.path.relpath(p, SINI), out.size)


# ---------------------------------------------------------------- Lindemann (profil menghadap kanan)
def lindemann():
    K = Kanvas(1000, 2200)
    # kaki belakang + depan (celana krem bertatah garis)
    kb = [(410, 1440), (520, 1440), (500, 1700), (455, 2035), (380, 2040), (405, 1720)]
    kd = [(560, 1440), (660, 1440), (725, 1690), (780, 2030), (705, 2040), (640, 1720), (575, 1520)]
    for pts in (kb, kd):
        m = K.isi(pts, "#f1e4c4", "#c9b48a", lebar=4); K.tatah(m, jarak=26, r=3, tepi=16, seed=2)
    # sepatu bot runcing
    K.isi([(360, 2030), (470, 2025), (480, 2080), (330, 2085), (300, 2070)], "#2a1c16", "#120c0a", lebar=3)
    K.isi([(690, 2025), (800, 2025), (880, 2065), (870, 2085), (690, 2085)], "#2a1c16", "#120c0a", lebar=3)
    # jas kapten panjang (dada membusung khas wayang, ujung melebar)
    jas = [(455, 495), (590, 495), (665, 590), (672, 760), (640, 900), (655, 1090), (712, 1300), (740, 1460),
           (600, 1480), (470, 1475), (320, 1460), (370, 1260), (410, 1010), (395, 800), (400, 640)]
    m = K.isi(jas, "#2c3f86", "#141c44", lebar=6)
    K.tatah(m, jarak=24, r=3.5, tepi=22, seed=3, bentuk="tetes")
    # tepi depan & kelim emas, kancing ganda, motif kawung di kelim
    K.garis([(600, 520), (655, 700), (630, 900), (648, 1100), (705, 1320), (730, 1455)], EMAS, 10)
    K.garis([(330, 1400), (520, 1420), (735, 1405)], EMAS, 9)
    for i in range(6):
        y = 610 + i * 70
        for dx in (-8, 32):
            K.bulat(570 + dx + (i % 2) * 2, y, 11, EMAS, EMAS_TUA, 2)
    for i in range(7):
        cx = 380 + i * 52; cy = 1440
        for a in range(4):
            ang = a * math.pi / 2 + math.pi / 4
            K.bulat(cx + 12 * math.cos(ang), cy + 12 * math.sin(ang), 8, (190, 140, 50), EMAS_TUA, 1)
    # epolet berumbai
    K.isi([(450, 505), (560, 495), (585, 530), (540, 550), (455, 548)], "#e2b04a", "#a87420", garis=EMAS_TUA, lebar=3)
    for i in range(8):
        K.garis([(462 + i * 14, 548), (458 + i * 14, 590)], EMAS, 4, smooth=False)
    # kerah putih & leher
    K.isi([(500, 455), (585, 460), (600, 505), (470, 505)], "#d9a53a", "#b07a22", garis=EMAS_TUA, lebar=3)
    K.isi([(470, 490), (600, 488), (615, 520), (585, 545), (500, 548), (460, 520)], "#f6efe0", "#d8ccb4", lebar=3)
    # kepala profil: wajah prada (emas), hidung runcing, mata gabahan
    muka = [(430, 268), (612, 266), (624, 300), (645, 334), (700, 376), (652, 382), (658, 396), (642, 404),
            (652, 428), (628, 452), (560, 458), (500, 450), (452, 420), (430, 380), (424, 320)]
    K.isi(muka, "#f0c45a", "#c48a26", garis=EMAS_TUA, lebar=4)
    K.isi([(588, 322), (640, 314), (628, 330), (596, 334)], "#fbf3dc", garis=HITAM, lebar=2, smooth=False)   # mata
    K.bulat(616, 323, 6, HITAM)
    K.garis([(575, 300), (610, 292), (645, 300)], HITAM, 5)                                             # alis
    K.garis([(640, 384), (612, 392), (590, 384), (575, 400), (590, 412)], (60, 40, 30), 6)              # kumis ikal
    # rambut di belakang telinga, lalu telinga + sumping kecil
    K.isi([(424, 285), (462, 280), (455, 380), (436, 405), (420, 360)], "#3a2a22", "#1c1410", lebar=3)
    K.isi([(470, 330), (500, 322), (510, 360), (495, 395), (468, 385)], "#e2b04a", "#b07a22", garis=EMAS_TUA, lebar=3)
    K.bulat(488, 405, 10, (200, 60, 50), EMAS, 3)
    # topi kapten profil: mahkota putih, pita biru, pelindung hitam, lencana emas
    K.isi([(408, 236), (398, 190), (450, 160), (620, 158), (655, 188), (622, 236)], "#f4efe4", "#cfc6b4", lebar=4)
    K.isi([(412, 232), (624, 232), (618, 270), (418, 270)], "#24346e", "#141c44", lebar=4, smooth=False)
    K.isi([(612, 254), (710, 272), (702, 290), (608, 278)], "#1a1210", lebar=3, smooth=False)
    K.bulat(548, 238, 14, EMAS, EMAS_TUA, 2)
    K.simpan("lindemann")
    return {"bahu": [520, 540], "ukuran": [1000, 2200]}


def lengan(nama, panjang=600, lebar=170, tangan=False, teropong=False):
    W = 260; H = panjang + (230 if tangan else 40)
    K = Kanvas(W, H)
    cx = W / 2
    lengan_ = [(cx - lebar / 2, 40), (cx + lebar / 2, 40), (cx + lebar * 0.36, panjang), (cx - lebar * 0.36, panjang)]
    m = K.isi(lengan_, "#2c3f86", "#141c44", lebar=5, smooth=False)
    K.tatah(m, jarak=22, r=3, tepi=18, seed=5, bentuk="tetes")
    K.bulat(cx, 40, lebar / 2, "#2c3f86", EMAS, 5)                         # bahu/siku bulat
    if tangan:
        K.isi([(cx - lebar * 0.4, panjang - 50), (cx + lebar * 0.4, panjang - 50), (cx + lebar * 0.42, panjang + 10),
               (cx - lebar * 0.42, panjang + 10)], "#e2b04a", "#a87420", garis=EMAS_TUA, lebar=3, smooth=False)   # manset
        # tangan wayang: jari panjang lentik
        K.isi([(cx - 36, panjang + 8), (cx + 34, panjang + 8), (cx + 40, panjang + 70), (cx + 26, panjang + 200),
               (cx + 8, panjang + 214), (cx - 4, panjang + 150), (cx - 30, panjang + 120), (cx - 44, panjang + 60)],
              "#f0c45a", "#c48a26", garis=EMAS_TUA, lebar=3)
        if teropong:
            K.isi([(cx - 110, panjang + 70), (cx + 120, panjang + 52), (cx + 124, panjang + 104), (cx - 108, panjang + 116)],
                  "#d9a53a", "#8a5a18", garis=HITAM, lebar=3, smooth=False, arah="h")
            for x in (-60, 10, 80): K.garis([(cx + x, panjang + 60), (cx + x + 2, panjang + 110)], EMAS_TUA, 5, smooth=False)
    K.simpan(nama)
    return {"sendi_atas": [cx, 40], "sendi_bawah": [cx, panjang - 10], "ukuran": [W, H]}


# ---------------------------------------------------------------- kapal Loudon (potongan wayang)
def kapal():
    K = Kanvas(1600, 1000)
    # asap mega mendung kecil dari cerobong
    mega(K, [(820, 230, 70), (760, 170, 60), (690, 120, 55), (610, 95, 45), (870, 170, 50)], ["#2b2622", "#4a423c", "#6e655c", "#968c80"], 12)
    # tiang & tali
    for x in (450, 1160):
        K.isi([(x, 110), (x + 14, 110), (x + 14, 565), (x, 565)], "#8a5a2a", "#5a3a1a", garis=EMAS_TUA, lebar=2, smooth=False)
    K.garis([(457, 110), (170, 560)], EMAS, 3, smooth=False); K.garis([(457, 110), (1160, 120)], EMAS, 3, smooth=False)
    K.garis([(1167, 120), (1470, 545)], EMAS, 3, smooth=False)
    K.isi([(1168, 110), (1250, 110), (1250, 132), (1168, 132)], "#c8302a", garis=None, smooth=False)
    K.isi([(1168, 132), (1250, 132), (1250, 154), (1168, 154)], "#f4efe4", garis=None, smooth=False)
    K.isi([(1168, 154), (1250, 154), (1250, 176), (1168, 176)], "#2a4aa0", garis=EMAS_TUA, lebar=2, smooth=False)
    # cerobong
    K.isi([(760, 250), (850, 250), (850, 470), (760, 470)], "#1c1614", "#0c0a08", lebar=4, smooth=False)
    K.isi([(758, 300), (852, 300), (852, 336), (758, 336)], "#b83226", garis=EMAS, lebar=3, smooth=False)
    # rumah geladak berjendela (lubang)
    m = K.isi([(560, 470), (1040, 470), (1040, 565), (560, 565)], "#f1e4c4", "#c9b48a", lebar=4, smooth=False)
    for i in range(8):
        K.d.rectangle([(590 + i * 56) * SS, 495 * SS, (620 + i * 56) * SS, 530 * SS], fill=(60, 40, 30))
        ImageDraw.Draw(K.lubang).rectangle([(594 + i * 56) * SS, 499 * SS, (616 + i * 56) * SS, 526 * SS], fill=0)
    # lambung: haluan tajam, sunggingan merah tua, pita emas & kawung, jendela bulat
    lb = [(130, 560), (1340, 560), (1490, 535), (1420, 690), (1330, 728), (300, 735), (175, 690)]
    m = K.isi(lb, "#6a2418", "#2a0e0a", lebar=7)
    K.garis([(160, 600), (1440, 590)], EMAS, 8); K.garis([(200, 690), (1400, 680)], EMAS, 6)
    for i in range(14):
        cx = 260 + i * 80
        K.bulat(cx, 640, 15, (40, 20, 14), EMAS, 4)
        ImageDraw.Draw(K.lubang).ellipse([(cx - 9) * SS, (640 - 9) * SS, (cx + 9) * SS, (640 + 9) * SS], fill=0)
    for i in range(16):
        cx = 240 + i * 70; cy = 708
        for a in range(4):
            ang = a * math.pi / 2 + math.pi / 4
            K.bulat(cx + 10 * math.cos(ang), cy + 10 * math.sin(ang), 7, (190, 140, 50), EMAS_TUA, 1)
    K.simpan("kapal")
    return {"ukuran": [1600, 1000]}


# ---------------------------------------------------------------- mega mendung (abu) & gunung
def mega(K, lingkar, warna, langkah, garis=EMAS):
    """Gabungan lingkaran; pita konsentris = lingkaran yang dikecilkan berulang (luar gelap → dalam terang)."""
    for k, c in enumerate(warna):
        m = Image.new("L", K.im.size, 0); dm = ImageDraw.Draw(m)
        for cx, cy, r in lingkar:
            rr = r - k * langkah
            if rr > 2: dm.ellipse([(cx - rr) * SS, (cy - rr) * SS, (cx + rr) * SS, (cy + rr) * SS], fill=255)
        K.im.paste(Image.new("RGBA", K.im.size, rgb(c) + (255,)), (0, 0), m)
        if k == 0 and garis:
            e = m.filter(ImageFilter.FIND_EDGES).point(lambda v: 255 if v > 40 else 0).filter(ImageFilter.MaxFilter(5))
            K.im.paste(Image.new("RGBA", K.im.size, garis + (255,)), (0, 0), e)


def abu():
    K = Kanvas(2000, 1500)
    rr = random.Random(4); L = []
    for i in range(26):                                     # kolom naik lalu mengembang (kembang kol)
        t = i / 25; y = 1450 - t * 1150; lebar_ = 60 + t ** 1.4 * 520
        for j in range(2 + int(t * 4)):
            x = 1000 + rr.uniform(-1, 1) * lebar_
            L.append((x, y + rr.uniform(-40, 40), 70 + t * 150 + rr.uniform(-20, 30)))
    mega(K, L, ["#1e1a18", "#332c28", "#4a413a", "#655a50", "#82766a", "#a39686"], 22)
    # kilat emas di dalam awan
    K.garis([(820, 420), (880, 520), (845, 560), (930, 690)], (255, 236, 160), 7, smooth=False)
    K.garis([(1240, 380), (1190, 470), (1230, 500), (1170, 610)], (255, 236, 160), 6, smooth=False)
    K.simpan("abu")
    return {"ukuran": [2000, 1500]}


def gunung():
    K = Kanvas(2000, 900)
    g = [(0, 900), (250, 760), (520, 560), (760, 330), (900, 230), (1100, 230), (1240, 330), (1480, 560), (1760, 760), (2000, 900)]
    m = K.isi(g, "#5a3a26", "#1e1410", lebar=8, smooth=False)
    K.tatah(m, jarak=30, r=4, tepi=26, seed=7, bentuk="tetes")
    # punggung bukit berlapis (garis prada) & aliran lava
    for k in range(3):
        K.garis([(200 + k * 120, 900), (560 + k * 70, 600 - k * 40), (880, 280 + k * 40)], EMAS, 4)
        K.garis([(1800 - k * 120, 900), (1440 - k * 70, 600 - k * 40), (1120, 280 + k * 40)], EMAS, 4)
    for x0, x1 in ((960, 700), (1040, 1290)):
        K.garis([(x0, 250), ((x0 + x1) / 2, 520), (x1, 820)], (255, 110, 40), 14)
        K.garis([(x0, 250), ((x0 + x1) / 2, 520), (x1, 820)], (255, 210, 120), 5)
    # lidah api di kawah
    api = [(880, 240), (900, 120), (930, 200), (965, 40), (1000, 170), (1040, 70), (1070, 190), (1100, 110), (1120, 240)]
    K.isi(api, (255, 120, 40), (200, 40, 20), garis=EMAS, lebar=5)
    K.isi([(920, 238), (950, 160), (985, 215), (1020, 140), (1050, 220), (1080, 238)], (255, 220, 120), (255, 140, 40), garis=None)
    K.simpan("gunung")
    return {"ukuran": [2000, 900]}


def ombak(nama, warna1, warna2, seed=1, tinggi=420, n=9):
    W = 3200; K = Kanvas(W, tinggi)
    pts = [(0, tinggi)]
    lebar_ = W / n
    for i in range(n + 1):
        x = i * lebar_
        pts += [(x, 170), (x + lebar_ * 0.25, 95), (x + lebar_ * 0.5, 80), (x + lebar_ * 0.7, 120), (x + lebar_ * 0.85, 165)]
    pts += [(W, tinggi)]
    m = K.isi(pts, warna1, warna2, lebar=6)
    K.tatah(m, jarak=26, r=3.5, tepi=20, seed=seed)
    for i in range(n + 1):                               # buih ikal (spiral) di tiap puncak
        cx = i * lebar_ + lebar_ * 0.5; cy = 130
        for k in range(5):
            r = 46 - k * 9
            K.d.arc([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], start=200 + k * 25, end=520, fill=(244, 236, 214), width=7 * SS)
        K.garis([(cx - lebar_ * 0.4, 230), (cx, 250), (cx + lebar_ * 0.4, 230)], EMAS, 4)
    K.simpan(nama)
    return {"ukuran": [W, tinggi]}


if __name__ == "__main__":
    meta = {"lindemann": lindemann(), "lengan_atas": lengan("lengan_atas", 520, 150),
            "lengan_bawah": lengan("lengan_bawah", 470, 120, tangan=True),
            "lengan_teropong": lengan("lengan_teropong", 470, 120, tangan=True, teropong=True),
            "kapal": kapal(), "abu": abu(), "gunung": gunung(),
            "ombak_belakang": ombak("ombak_belakang", "#2a5a8a", "#0e2a4a", 1),
            "ombak_depan": ombak("ombak_depan", "#1f7a8a", "#0a3440", 2, tinggi=380, n=7)}
    json.dump(meta, open(os.path.join(OUT, "wayang.json"), "w"), indent=2)
