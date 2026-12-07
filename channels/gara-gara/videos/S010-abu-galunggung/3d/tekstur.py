"""Tekstur 2D Short 010: papan keberangkatan terminal (normal → DIBATALKAN bertahap), layar radar cuaca kosong (1982),
layar VONA kode merah (PVMBG), layar satelit abu (Darwin), peta abu & bandara (ruang kendali), kertas seismograf, panel mesin 1982.
Maskapai & kode penerbangan fiktif ("JS"), tanpa logo. python3 -I tekstur.py → ./tekstur/*.png
"""
import os, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
NOTO = "/usr/share/fonts/truetype/noto/"
NB = lambda px: ImageFont.truetype(NOTO + "NotoSans-Bold.ttf", px)
NR = lambda px: ImageFont.truetype(NOTO + "NotoSans-Regular.ttf", px)
MONO = lambda px: ImageFont.truetype(NOTO + "NotoSansMono-Bold.ttf", px) if os.path.exists(NOTO + "NotoSansMono-Bold.ttf") else NB(px)


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


TUJUAN = [("06.10", "JS 210", "DENPASAR"), ("06.25", "JS 118", "SURABAYA"), ("06.40", "JS 307", "MEDAN"), ("07.05", "JS 422", "MAKASSAR"),
          ("07.20", "JS 095", "YOGYAKARTA"), ("07.35", "JS 516", "BALIKPAPAN"), ("07.50", "JS 803", "SINGAPURA"), ("08.15", "JS 640", "KUALA LUMPUR")]


def papan(n_batal, nama):
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), "#0b1424"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 110], fill="#f2b705")
    d.text((40, 18), "KEBERANGKATAN", font=NB(64), fill="#0b1424")
    d.text((W - 520, 30), "DEPARTURES", font=NB(48), fill="#0b1424")
    hdr = ("JAM", "PENERBANGAN", "TUJUAN", "STATUS"); xs = (40, 250, 640, 1130)
    for x, t in zip(xs, hdr): d.text((x, 128), t, font=NB(34), fill="#8fa6c8")
    for i, (jam, kode, tuj) in enumerate(TUJUAN):
        y = 190 + i * 88
        d.rectangle([20, y - 6, W - 20, y + 70], fill="#101c32" if i % 2 == 0 else "#0d1729")
        for x, t in zip(xs[:3], (jam, kode, tuj)): d.text((x, y), t, font=MONO(52), fill="#f4f6fa")
        if i < n_batal:
            d.rectangle([1110, y - 2, W - 40, y + 66], fill="#d62828")
            d.text((1135, y), "DIBATALKAN", font=MONO(52), fill="#ffffff")
        else:
            st, c = (("TEPAT WAKTU", "#36d27a") if i % 3 else ("TERTUNDA", "#ffb703"))
            d.text((1130, y), st, font=MONO(52), fill=c)
    simpan(im, nama)


def radar_kosong():
    W = 800
    im = Image.new("RGB", (W, W), "#020a04"); d = ImageDraw.Draw(im)
    cx, cy = W // 2, W - 60
    for r in (180, 340, 500, 660):
        d.arc([cx - r, cy - r, cx + r, cy + r], 200, 340, fill="#1f8a3a", width=3)
    for a in range(200, 341, 20):
        t = math.radians(a); d.line([(cx, cy), (cx + 700 * math.cos(t), cy + 700 * math.sin(t))], fill="#145a26", width=2)
    t = math.radians(292); d.line([(cx, cy), (cx + 700 * math.cos(t), cy + 700 * math.sin(t))], fill="#5cff8a", width=6)
    d.polygon([(cx - 14, cy), (cx + 14, cy), (cx, cy - 26)], fill="#5cff8a")
    d.text((30, 24), "WX", font=NB(54), fill="#5cff8a"); d.text((W - 230, 24), "RNG 80", font=NB(44), fill="#5cff8a")
    simpan(im.filter(ImageFilter.GaussianBlur(1.4)), "radar_kosong.png")


def vona():
    W, H = 1400, 900
    im = Image.new("RGB", (W, H), "#eef1f5"); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, W, 120], fill="#1d3557")
    d.text((40, 26), "VONA", font=NB(72), fill="#ffffff")
    d.text((290, 46), "Volcano Observatory Notice for Aviation", font=NR(40), fill="#cfe0f5")
    d.rectangle([40, 170, W - 40, 330], fill="#d62828")
    d.text((80, 200), "AVIATION COLOUR CODE: RED", font=NB(80), fill="#ffffff")
    baris = ["Issued: 2026 · Pusat Vulkanologi dan Mitigasi Bencana Geologi", "Volcanic activity: ERUPTION WITH ASH",
             "Ash cloud top: above 6000 m above sea level", "Ash cloud moving: to the WEST", "Send to: MWO · VAAC DARWIN · ATS"]
    for i, t in enumerate(baris): d.text((60, 380 + i * 92), t, font=NR(44), fill="#1b2430")
    d.rounded_rectangle([W - 380, H - 130, W - 40, H - 40], 20, fill="#2a9d8f")
    d.text((W - 330, H - 115), "KIRIM", font=NB(56), fill="#ffffff")
    simpan(im, "vona.png")


def _pulau_jawa(d, ox, oy, s, warna):
    pts = [(0, 60), (80, 40), (180, 50), (260, 30), (360, 45), (470, 40), (560, 60), (640, 55), (700, 80), (690, 110), (600, 120),
           (520, 105), (420, 115), (320, 100), (220, 110), (120, 100), (30, 95)]
    d.polygon([(ox + x * s, oy + y * s) for x, y in pts], fill=warna)
    sm = [(-200, -260), (-60, -60), (10, 40), (-40, 50), (-160, -40), (-300, -230)]
    d.polygon([(ox + x * s, oy + y * s) for x, y in sm], fill=warna)


def satelit_abu():
    W, H = 1600, 900
    rr = random.Random(11)
    im = Image.new("RGB", (W, H), "#0a2a4a"); d = ImageDraw.Draw(im)
    for _ in range(80):   # awan putih tersebar
        x, y = rr.randrange(W), rr.randrange(H); r = rr.randint(20, 70)
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(200, 210, 225))
    _pulau_jawa(d, 360, 460, 1.4, "#3a6a3a")
    # gumpalan abu cokelat dari Selat Sunda
    for k in range(40):
        x = 420 - k * 9 + rr.randint(-20, 20); y = 470 - k * 3 + rr.randint(-20, 20); r = 30 + k * 2
        d.ellipse([x - r, y - r // 2, x + r, y + r // 2], fill=(150 - k, 110 - k, 70 - k // 2))
    im = im.filter(ImageFilter.GaussianBlur(3)); d = ImageDraw.Draw(im)
    d.line([(240, 330), (420, 300), (520, 380), (470, 520), (230, 520), (160, 420), (240, 330)], fill="#ff4d4d", width=5)
    d.text((40, 30), "VAAC DARWIN · VA ADVISORY", font=NB(46), fill="#ffffff")
    d.text((40, 90), "OBS VA CLD  FL350", font=NB(38), fill="#ffd166")
    simpan(im, "satelit_abu.png")


def peta_abu():
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), "#0d1b2a"); d = ImageDraw.Draw(im)
    _pulau_jawa(d, 300, 420, 1.6, "#2c4a3a")
    d.ellipse([180, 300, 760, 640], outline="#ff4d4d", width=8)
    im2 = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d2 = ImageDraw.Draw(im2)
    d2.ellipse([180, 300, 760, 640], fill=(255, 77, 77, 70)); im = Image.alpha_composite(im.convert("RGBA"), im2).convert("RGB"); d = ImageDraw.Draw(im)
    for nama, x, y, tutup in (("CGK", 470, 470, True), ("HLP", 510, 490, True), ("BDO", 610, 540, True), ("TKG", 330, 360, True),
                              ("KJT", 700, 520, False), ("SRG", 1000, 500, False), ("SUB", 1300, 520, False)):
        c = "#ff4d4d" if tutup else "#36d27a"
        d.ellipse([x - 16, y - 16, x + 16, y + 16], fill=c); d.text((x + 22, y - 26), nama, font=NB(40), fill="#ffffff")
    d.text((40, 30), "SEBARAN ABU VULKANIK", font=NB(56), fill="#ffffff")
    d.text((40, 100), "BANDARA DITUTUP SEMENTARA", font=NB(40), fill="#ff8080")
    simpan(im, "peta_abu.png")


def seismograf():
    W, H = 2000, 400
    rr = random.Random(3)
    im = Image.new("RGB", (W, H), "#f4efe0"); d = ImageDraw.Draw(im)
    for y in range(0, H, 40): d.line([(0, y), (W, y)], fill="#d8cdb0", width=1)
    for x in range(0, W, 80): d.line([(x, 0), (x, H)], fill="#e2d8bd", width=1)
    pts = []
    for x in range(0, W, 3):
        amp = 10 + (180 if 900 < x < 1500 else 0) * math.exp(-((x - 1050) / 260) ** 2)
        pts.append((x, H / 2 + rr.uniform(-1, 1) * amp))
    d.line(pts, fill="#1b2430", width=3)
    simpan(im, "seismograf.png")


def panel_mesin_lama(n_mati, nama):
    """Panel juru mesin 1982: 4 kolom jarum (N1, EGT) + lampu peringatan; n_mati jarum di nol & lampu merah."""
    W, H = 1200, 700
    im = Image.new("RGB", (W, H), "#3a3d3a"); d = ImageDraw.Draw(im)
    for i in range(4):
        cx = 170 + i * 290
        for j, cy in enumerate((190, 450)):
            d.ellipse([cx - 110, cy - 110, cx + 110, cy + 110], fill="#0e0f0e", outline="#b9a679", width=8)
            for t in range(0, 271, 30):
                a = math.radians(135 + t); d.line([(cx + 85 * math.cos(a), cy + 85 * math.sin(a)), (cx + 100 * math.cos(a), cy + 100 * math.sin(a))], fill="#e8e2cc", width=4)
            mati = i < n_mati
            a = math.radians(135 + (10 if mati else 200 + j * 20))
            d.line([(cx, cy), (cx + 80 * math.cos(a), cy + 80 * math.sin(a))], fill="#ffffff", width=7)
            d.ellipse([cx - 12, cy - 12, cx + 12, cy + 12], fill="#cfcfcf")
        d.text((cx - 18, 10), str(i + 1), font=NB(44), fill="#e8e2cc")
        d.rounded_rectangle([cx - 70, 600, cx + 70, 660], 8, fill="#ff2a1a" if i < n_mati else "#3a2a20")
        d.text((cx - 48, 606), "OUT", font=NB(40), fill="#ffffff" if i < n_mati else "#6a5040")
    simpan(im, nama)


if __name__ == "__main__":
    for n in range(0, 9):
        papan(n, f"papan_{n}.png")
    radar_kosong(); vona(); satelit_abu(); peta_abu(); seismograf()
    for n in range(0, 5):
        panel_mesin_lama(n, f"panel_mesin_{n}.png")
