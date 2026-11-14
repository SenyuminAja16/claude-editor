"""Tekstur 2D untuk set Short 001 "Cuma Air?": papan, layar mesin, kartu pesawat, label bukti.
python3 -I tekstur.py  → menulis PNG ke ./tekstur/ (dipakai set_cuma_air.py). Semua gambar dibuat sendiri dari bentuk dasar.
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
TANGAN = lambda px: font("caveat-latin-700-normal.woff2", px)


def tengah(d, xy, teks, f, isi):
    d.text(xy, teks, font=f, fill=isi, anchor="mm")


def botol_poly(cx, cy, w, h):
    """Siluet botol (badan, bahu, leher, tutup) sebagai poligon, cx/cy = tengah badan."""
    bw, nw = w / 2, w * 0.18
    top = cy - h / 2; bot = cy + h / 2
    sh = top + h * 0.28; nk = top + h * 0.1
    pts = [(cx - nw, top), (cx + nw, top), (cx + nw, nk)]
    for i in range(9):  # bahu melengkung
        a = i / 8; pts.append((cx + nw + (bw - nw) * math.sin(a * math.pi / 2), nk + (sh - nk) * a))
    pts += [(cx + bw, bot - w * 0.08), (cx + bw - w * 0.08, bot), (cx - bw + w * 0.08, bot), (cx - bw, bot - w * 0.08)]
    for i in range(9):
        a = 1 - i / 8; pts.append((cx - nw - (bw - nw) * math.sin(a * math.pi / 2), nk + (sh - nk) * a))
    pts.append((cx - nw, nk))
    return pts


def papan_100ml():
    W, H = 900, 1260
    im = Image.new("RGB", (W, H), "#f4f1e8"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 230), fill="#1f3354")
    tengah(d, (W / 2, 118), "Batas cairan", JAK(96), "#ffffff")
    tengah(d, (W / 2, 470), "100 ml", JAK(250), "#e2711d")
    tengah(d, (W / 2, 640), "per wadah", JAK7(78), "#1f3354")
    # ikon: 3 botol kecil masuk kantong bening
    d.rounded_rectangle((250, 760, 650, 1080), 30, outline="#1f3354", width=10)
    d.line((250, 820, 650, 820), fill="#1f3354", width=8)
    for i, c in enumerate(("#4fa3d1", "#e2711d", "#7bb661")):
        d.polygon(botol_poly(345 + i * 105, 960, 70, 190), fill=c)
    tengah(d, (W / 2, 1170), "masukkan ke kantong bening", JAK7(50), "#1f3354")
    im.save(os.path.join(OUT, "papan_100ml.png"))


def papan_security():
    W, H = 1400, 420
    im = Image.new("RGB", (W, H), "#1d5c47"); d = ImageDraw.Draw(im)
    d.text((80, H / 2), "Security", font=JAK(190), fill="#ffffff", anchor="lm")
    # panah
    d.polygon([(1110, 150), (1250, 210), (1110, 270)], fill="#f2c94c"); d.rectangle((1000, 190, 1115, 230), fill="#f2c94c")
    im.save(os.path.join(OUT, "papan_security.png"))


def papan_pemeriksaan():
    W, H = 1900, 360
    im = Image.new("RGB", (W, H), "#1f3354"); d = ImageDraw.Draw(im)
    d.text((80, H / 2), "Pemeriksaan Keamanan", font=JAK(130), fill="#ffffff", anchor="lm")
    d.rectangle((0, H - 34, W, H), fill="#e2711d")
    im.save(os.path.join(OUT, "papan_pemeriksaan.png"))


def _layar_dasar(W, H):
    im = Image.new("RGB", (W, H), "#eef1f4"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 70), fill="#26323f")
    d.text((30, 35), "XR-2  ·  LANE 3", font=COUR(40), fill="#b8c7d6", anchor="lm")
    d.ellipse((W - 70, 20, W - 40, 50), fill="#5fd17a")
    return im, d


def layar_tas():
    """Tampilan sinar-X warna palsu: organik = oranye, logam = biru, campuran = hijau."""
    W, H = 1600, 1000
    im, d = _layar_dasar(W, H)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    g.rounded_rectangle((180, 170, 1420, 900), 60, fill=(120, 190, 110, 110), outline=(60, 140, 70, 230), width=14)  # tas
    g.rounded_rectangle((260, 260, 900, 700), 18, fill=(40, 90, 170, 150))   # laptop/buku
    g.rectangle((300, 300, 860, 660), outline=(20, 50, 120, 220), width=8)
    g.polygon(botol_poly(1130, 520, 230, 600), fill=(236, 140, 50, 200))     # botol = organik
    g.ellipse((420, 740, 540, 820), fill=(30, 60, 150, 230)); g.line((540, 780, 660, 760), fill=(30, 60, 150, 230), width=12)  # kunci
    g.rounded_rectangle((640, 730, 900, 850), 30, fill=(236, 150, 60, 170))  # dompet/kain
    lay = lay.filter(ImageFilter.GaussianBlur(2.5))
    im.paste(lay, (0, 0), lay)
    im.save(os.path.join(OUT, "layar_tas.png"))


def layar_dua():
    """Dua botol berdampingan, bayangan oranye hampir identik (klaim 9). Label 'air'/'cairan peledak' ditambah saat merakit."""
    W, H = 1600, 1000
    im, d = _layar_dasar(W, H)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    for cx, a in ((520, 205), (1080, 198)):
        g.polygon(botol_poly(cx, 520, 300, 720), fill=(236, 140, 50, a))
        g.polygon(botol_poly(cx, 560, 270, 610), fill=(220, 118, 40, a - 40))  # isi sedikit lebih pekat
    lay = lay.filter(ImageFilter.GaussianBlur(3))
    im.paste(lay, (0, 0), lay)
    im.save(os.path.join(OUT, "layar_dua.png"))


def layar_ct():
    """Sementara (gambar set): botol 3D tembus pandang berlapis + centang. Versi bergerak dirender 3D di shot 7b."""
    W, H = 1600, 1000
    im = Image.new("RGB", (W, H), "#0f1d26"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 70), fill="#16323f")
    d.text((30, 35), "CT  ·  3D VIEW", font=COUR(40), fill="#8fe0d0", anchor="lm")
    for i in range(0, W, 80): d.line((i, 70, i, H), fill="#14303c", width=2)
    for j in range(70, H, 80): d.line((0, j, W, j), fill="#14303c", width=2)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); g = ImageDraw.Draw(lay)
    g.polygon(botol_poly(760, 540, 330, 760), outline=(120, 240, 220, 255), fill=(60, 200, 190, 60), width=6)
    g.polygon(botol_poly(760, 610, 300, 600), fill=(80, 170, 240, 120))
    for k in range(5):
        y = 420 + k * 95; g.ellipse((760 - 150, y - 26, 760 + 150, y + 26), outline=(140, 250, 230, 140), width=3)
    lay = lay.filter(ImageFilter.GaussianBlur(1.2)); im.paste(lay, (0, 0), lay)
    d.ellipse((1240, 400, 1440, 600), fill="#2fbf71"); d.line((1290, 500, 1330, 545, 1400, 450), fill="#ffffff", width=26, joint="curve")
    im.save(os.path.join(OUT, "layar_ct.png"))


def kartu_pesawat():
    """7 kartu: gambar pesawat sederhana + nomor tulisan tangan. Tanpa nama maskapai/nomor penerbangan asli."""
    for n in range(1, 8):
        W, H = 600, 420
        im = Image.new("RGB", (W, H), "#f6f0de"); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, W - 1, H - 1), outline="#c9bc98", width=6)
        cx, cy = 300, 220
        d.ellipse((cx - 190, cy - 30, cx + 190, cy + 30), fill="#3b4a5c")                       # badan
        d.polygon([(cx - 40, cy), (cx + 60, cy), (cx - 10, cy - 150), (cx - 60, cy - 150)], fill="#3b4a5c")  # sayap atas
        d.polygon([(cx - 40, cy), (cx + 60, cy), (cx - 10, cy + 150), (cx - 60, cy + 150)], fill="#3b4a5c")
        d.polygon([(cx - 190, cy), (cx - 140, cy), (cx - 175, cy - 70), (cx - 205, cy - 70)], fill="#3b4a5c")
        d.text((40, 40), str(n), font=TANGAN(110), fill="#b3261e", anchor="lt")
        im.save(os.path.join(OUT, f"kartu_{n}.png"))


def label_bukti():
    W, H = 400, 220
    for n in range(1, 7):
        im = Image.new("RGB", (W, H), "#efe6cc"); d = ImageDraw.Draw(im)
        d.text((24, 30), "EVIDENCE", font=COUR(48), fill="#2a2a2a", anchor="lt")
        d.text((24, 100), f"No. {n:02d}", font=COUR(56), fill="#2a2a2a", anchor="lt")
        d.ellipse((330, 20, 370, 60), outline="#8a7f63", width=5)
        im.save(os.path.join(OUT, f"bukti_{n}.png"))


def stiker_bandara():
    """Pola papan informasi kecil di dinding (ikon tanpa teks merek)."""
    W, H = 800, 800
    im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, H), fill="#f2c94c")
    d.polygon(botol_poly(400, 420, 200, 520), fill="#1f3354")
    d.line((180, 180, 620, 660), fill="#c0392b", width=50); d.ellipse((150, 150, 650, 690), outline="#c0392b", width=50)
    im.save(os.path.join(OUT, "stiker_larangan.png"))


for fn in (papan_100ml, papan_security, papan_pemeriksaan, layar_tas, layar_dua, layar_ct, kartu_pesawat, label_bukti, stiker_bandara):
    fn()
print("tekstur →", OUT, sorted(os.listdir(OUT)))


def poster():
    """Poster wisata tanpa teks merek: pantai dan gunung, gaya datar."""
    W, H = 600, 900
    im = Image.new("RGB", (W, H), "#ffd27a"); d = ImageDraw.Draw(im)
    for i, c in enumerate(("#ffb36b", "#ff9a6b", "#ff8a7a")): d.rectangle((0, 120 + i * 90, W, 210 + i * 90), fill=c)
    d.ellipse((330, 170, 470, 310), fill="#fff3c4")
    d.rectangle((0, 470, W, 640), fill="#2fa7b8"); d.rectangle((0, 640, W, H), fill="#f2d49b")
    d.line((140, 900, 190, 520), fill="#7a4a2a", width=22)
    for a in range(6):
        import math as _m; ang = _m.pi * (0.9 + a * 0.25)
        d.line((190, 520, 190 + 150 * _m.cos(ang), 520 + 70 * _m.sin(ang)), fill="#2f8f4f", width=26)
    d.text((W / 2, 60), "Pesona Pantai", font=JAK(64), fill="#7a2e1a", anchor="mm")
    im.save(os.path.join(OUT, "poster_pantai.png"))
    im = Image.new("RGB", (W, H), "#bfe3f2"); d = ImageDraw.Draw(im)
    d.polygon([(-50, 700), (220, 300), (480, 700)], fill="#4f7a5a"); d.polygon([(150, 700), (420, 230), (680, 700)], fill="#3c6a4a")
    d.polygon([(380, 300), (420, 230), (460, 300)], fill="#ffffff")
    d.rectangle((0, 700, W, H), fill="#7fbf6a")
    for x in range(30, W, 70): d.ellipse((x, 740, x + 50, 790), fill="#e2711d")
    d.text((W / 2, 80), "Jelajah Nusantara", font=JAK(56), fill="#1f3354", anchor="mm")
    im.save(os.path.join(OUT, "poster_gunung.png"))


def layar_info():
    W, H = 1600, 900
    im = Image.new("RGB", (W, H), "#0f1f3a"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 120), fill="#1f3354")
    d.text((40, 60), "Keberangkatan", font=JAK(70), fill="#ffffff", anchor="lm")
    d.text((W - 40, 60), "10:45", font=COUR(64), fill="#f2c94c", anchor="rm")
    rows = [("GG 101", "Denpasar", "11:05", "Naik"), ("GG 214", "Medan", "11:20", "Tepat"), ("GG 330", "Makassar", "11:35", "Tepat"),
            ("GG 418", "Singapura", "11:50", "Tepat"), ("GG 502", "Balikpapan", "12:10", "Tepat"), ("GG 615", "Kuala Lumpur", "12:25", "Tunda")]
    for i, (k, kota, jam, st) in enumerate(rows):
        y = 190 + i * 115
        if i % 2 == 0: d.rectangle((0, y - 50, W, y + 55), fill="#14294a")
        d.text((40, y), k, font=COUR(54), fill="#f2c94c", anchor="lm")
        d.text((330, y), kota, font=JAK7(56), fill="#ffffff", anchor="lm")
        d.text((1050, y), jam, font=COUR(54), fill="#ffffff", anchor="lm")
        d.text((1300, y), st, font=JAK7(50), fill={"Naik": "#5fd17a", "Tunda": "#ff7a6b"}.get(st, "#9fc3ff"), anchor="lm")
    im.save(os.path.join(OUT, "layar_info.png"))


for fn in (poster, layar_info):
    fn()


def peta_dunia():
    """Tekstur globe (equirectangular 4096×2048) dari Natural Earth 50m (domain publik, library/hf-base/assets/data).
    peta_dunia.png = semua daratan krem; peta_dunia_id.png = Indonesia jingga (disorot saat aturan tiba)."""
    import json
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
    W, H = 4096, 2048
    def xy(lon, lat): return ((lon + 180) / 360 * W, (90 - lat) / 180 * H)
    geoms = tj["objects"]["countries"]["geometries"]
    for nama, sorot in (("peta_dunia.png", False), ("peta_dunia_id.png", True)):
        im = Image.new("RGB", (W, H), "#3f86b8"); d = ImageDraw.Draw(im)
        for g in geoms:
            isi = "#f08a24" if (sorot and str(g.get("id")) == "360") else "#efe2b8"
            polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] if g["type"] == "MultiPolygon" else []
            for poly in polys:
                for k, r in enumerate(poly):
                    pts = ring(r)
                    lons = [q[0] for q in pts]
                    geser = [0]
                    if max(lons) - min(lons) > 300:
                        pts = [(lo + 360 if lo < 0 else lo, la) for lo, la in pts]; geser = [0, -360]
                    for g_ in geser:
                        d.polygon([xy(lo + g_, la) for lo, la in pts], fill=isi if k == 0 else "#3f86b8", outline="#c9b98a")
        im.save(os.path.join(OUT, nama))


peta_dunia()
