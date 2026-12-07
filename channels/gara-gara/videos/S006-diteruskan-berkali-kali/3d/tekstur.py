"""Tekstur 2D Short 006 "Kok Diteruskan Berkali-kali?":
layar chat bergaya WhatsApp Android mode terang (pemilik 2026-11-18: "dibuat persis agar familiar") — grup "Keluarga Besar"
dengan gelembung berlabel panah dobel "Diteruskan berkali-kali", mode pilih pesan (tombol teruskan), layar "Teruskan ke…";
layar HP warga India 2018 (gelembung peringatan tanpa teks terbaca); kartu gelembung kertas (polos / panah tunggal / panah dobel);
layar HP miniatur; label angka; peta India kertas + globe (garis pantai Natural Earth 50m dari library/hf-base).
python3 -I tekstur.py → PNG di ./tekstur/ + titik_peta.json.
Tanpa logo aplikasi, isi pesan = garis abu (storyboard.md "Aturan khusus"). Huruf UI: Noto Sans (mirip Roboto Android).
"""
import os, json, random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, *[".."] * 5))
OUT = os.path.join(HERE, "tekstur"); os.makedirs(OUT, exist_ok=True)
FD = os.path.join(ROOT, "library/hf-base/assets/fonts")
NOTO = "/usr/share/fonts/truetype/noto/"
def font(nama, px): return ImageFont.truetype(os.path.join(FD, nama), px)
JAK = lambda px: font("plus-jakarta-sans-latin-800-normal.woff2", px)
JAK7 = lambda px: font("plus-jakarta-sans-latin-700-normal.woff2", px)
NR = lambda px: ImageFont.truetype(NOTO + "NotoSans-Regular.ttf", px)
NB = lambda px: ImageFont.truetype(NOTO + "NotoSans-Bold.ttf", px)
NI = lambda px: ImageFont.truetype(NOTO + "NotoSans-Italic.ttf", px)

# warna WhatsApp Android mode terang (perkiraan dari tampilan umum; sesuaikan bila pemilik mengirim tangkapan layar)
WA_HIJAU = "#1DAA61"; WA_HIJAU_TUA = "#008069"; WA_LATAR = "#EFEAE2"; WA_KELUAR = "#D9FDD3"; WA_MASUK = "#FFFFFF"
WA_ABU = "#8696A0"; WA_TEKS = "#111B21"; WA_CENTANG = "#53BDEB"
W, H = 1080, 2340


def simpan(im, nama):
    im.save(os.path.join(OUT, nama)); print("→", nama, im.size)


def kertas(W_, H_, dasar="#efe6d2", seed=1, bintik=900):
    im = Image.new("RGB", (W_, H_), dasar); d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(bintik):
        x, y = r.randrange(W_), r.randrange(H_); c = r.randint(-12, 6)
        d.point((x, y), fill=tuple(max(0, min(255, int(dasar[i:i + 2], 16) + c)) for i in (1, 3, 5)))
    return im


# ---------------------------------------------------------------- ikon
def panah_terus(d, x, y, s, warna):
    """Ikon 'diteruskan': panah melengkung ke kanan (ekor melengkung dari kiri bawah, kepala segitiga di kanan atas).
    (x, y) = pojok kiri atas kotak ikon, s = sisi kotak."""
    t = s * 0.2
    # ekor: busur dari kiri bawah naik ke tengah kanan
    kotak = (x + s * 0.08, y + s * 0.38, x + s * 0.08 + s * 1.1, y + s * 0.38 + s * 1.15)
    d.arc(kotak, 180, 270, fill=warna, width=int(t))
    # batang lurus ke kepala
    yb = y + s * 0.38 + t / 2
    d.line([(x + s * 0.63, yb), (x + s * 0.72, yb)], fill=warna, width=int(t))
    # kepala
    d.polygon([(x + s * 0.98, yb), (x + s * 0.62, yb - s * 0.34), (x + s * 0.62, yb + s * 0.34)], fill=warna)


def panah_dobel(d, x, y, s, warna):
    """Ikon 'Diteruskan berkali-kali': dua panah melengkung bertumpuk (yang belakang sedikit ke kiri)."""
    panah_terus(d, x, y, s * 0.92, warna)
    panah_terus(d, x + s * 0.42, y, s * 0.92, warna)


def ikon_garis(d, x, y, s, warna, jenis):
    """Ikon UI sederhana (garis tebal): kembali, video, telepon, menu, emoji, lampiran, kamera, mik, cari, balas, bintang, hapus."""
    w = max(3, int(s * 0.11))
    if jenis == "kembali":
        d.line([(x + s * 0.85, y + s / 2), (x + s * 0.15, y + s / 2)], fill=warna, width=w)
        d.line([(x + s * 0.45, y + s * 0.18), (x + s * 0.13, y + s / 2), (x + s * 0.45, y + s * 0.82)], fill=warna, width=w, joint="curve")
    elif jenis == "video":
        d.rounded_rectangle((x + s * 0.05, y + s * 0.25, x + s * 0.66, y + s * 0.75), radius=s * 0.1, outline=warna, width=w)
        d.polygon([(x + s * 0.7, y + s * 0.5), (x + s * 0.95, y + s * 0.3), (x + s * 0.95, y + s * 0.7)], outline=warna, width=w)
    elif jenis == "telepon":
        d.arc((x + s * 0.12, y + s * 0.1, x + s * 1.25, y + s * 1.23), 180, 270, fill=warna, width=int(w * 1.7))
        d.rounded_rectangle((x + s * 0.08, y + s * 0.55, x + s * 0.36, y + s * 0.92), radius=s * 0.08, fill=warna)
        d.rounded_rectangle((x + s * 0.55, y + s * 0.06, x + s * 0.92, y + s * 0.34), radius=s * 0.08, fill=warna)
    elif jenis == "menu":
        for k in range(3):
            cy = y + s * (0.2 + 0.3 * k); r = s * 0.07
            d.ellipse((x + s / 2 - r, cy - r, x + s / 2 + r, cy + r), fill=warna)
    elif jenis == "emoji":
        d.ellipse((x + s * 0.08, y + s * 0.08, x + s * 0.92, y + s * 0.92), outline=warna, width=w)
        for ex in (0.36, 0.64): d.ellipse((x + s * ex - s * 0.05, y + s * 0.36, x + s * ex + s * 0.05, y + s * 0.46), fill=warna)
        d.arc((x + s * 0.28, y + s * 0.35, x + s * 0.72, y + s * 0.74), 20, 160, fill=warna, width=w)
    elif jenis == "lampiran":
        d.arc((x + s * 0.3, y + s * 0.05, x + s * 0.7, y + s * 0.5), 180, 360, fill=warna, width=w)
        d.line([(x + s * 0.3, y + s * 0.28), (x + s * 0.3, y + s * 0.8)], fill=warna, width=w)
        d.line([(x + s * 0.7, y + s * 0.28), (x + s * 0.7, y + s * 0.7)], fill=warna, width=w)
        d.arc((x + s * 0.3, y + s * 0.6, x + s * 0.7, y + s * 0.95), 0, 180, fill=warna, width=w)
    elif jenis == "kamera":
        d.rounded_rectangle((x + s * 0.06, y + s * 0.28, x + s * 0.94, y + s * 0.85), radius=s * 0.12, outline=warna, width=w)
        d.ellipse((x + s * 0.33, y + s * 0.38, x + s * 0.67, y + s * 0.72), outline=warna, width=w)
        d.rectangle((x + s * 0.35, y + s * 0.18, x + s * 0.65, y + s * 0.28), fill=warna)
    elif jenis == "mik":
        d.rounded_rectangle((x + s * 0.36, y + s * 0.08, x + s * 0.64, y + s * 0.6), radius=s * 0.14, fill=warna)
        d.arc((x + s * 0.22, y + s * 0.3, x + s * 0.78, y + s * 0.78), 0, 180, fill=warna, width=w)
        d.line([(x + s * 0.5, y + s * 0.78), (x + s * 0.5, y + s * 0.92)], fill=warna, width=w)
    elif jenis == "cari":
        d.ellipse((x + s * 0.1, y + s * 0.1, x + s * 0.68, y + s * 0.68), outline=warna, width=w)
        d.line([(x + s * 0.6, y + s * 0.6), (x + s * 0.9, y + s * 0.9)], fill=warna, width=w)
    elif jenis == "balas":
        d.arc((x + s * 0.15, y + s * 0.3, x + s * 1.1, y + s * 1.3), 200, 270, fill=warna, width=w)
        d.polygon([(x + s * 0.08, y + s * 0.45), (x + s * 0.42, y + s * 0.15), (x + s * 0.42, y + s * 0.75)], fill=warna)
    elif jenis == "bintang":
        pts = []
        for k in range(10):
            a = -math.pi / 2 + k * math.pi / 5; r = s * (0.45 if k % 2 == 0 else 0.19)
            pts.append((x + s / 2 + r * math.cos(a), y + s * 0.53 + r * math.sin(a)))
        d.polygon(pts, outline=warna, width=w)
    elif jenis == "hapus":
        d.rectangle((x + s * 0.22, y + s * 0.3, x + s * 0.78, y + s * 0.9), outline=warna, width=w)
        d.line([(x + s * 0.12, y + s * 0.24), (x + s * 0.88, y + s * 0.24)], fill=warna, width=w)
        d.line([(x + s * 0.38, y + s * 0.1), (x + s * 0.62, y + s * 0.1)], fill=warna, width=w)


def garis_teks(d, x, y, lebar, baris, warna="#c9cfd3", tinggi=22, sela=46, seed=1):
    """Isi pesan sebagai garis-garis abu (tak terbaca). Kembalikan y bawah."""
    r = random.Random(seed)
    for k in range(baris):
        w = lebar * (r.uniform(0.55, 0.8) if k == baris - 1 else r.uniform(0.86, 1.0))
        d.rounded_rectangle((x, y + k * sela, x + w, y + k * sela + tinggi), radius=tinggi / 2, fill=warna)
    return y + (baris - 1) * sela + tinggi


def avatar(d, cx, cy, r, warna, huruf=None, f=None):
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=warna)
    if huruf: d.text((cx, cy), huruf, font=f or NB(int(r * 0.9)), fill="#ffffff", anchor="mm")
    else:                                                          # siluet kepala-bahu (avatar bawaan)
        d.ellipse((cx - r * 0.34, cy - r * 0.55, cx + r * 0.34, cy + r * 0.1), fill="#ffffff")
        d.chord((cx - r * 0.7, cy + r * 0.15, cx + r * 0.7, cy + r * 1.4), 180, 360, fill="#ffffff")


def doodle(im, seed=4, warna="#e4ddd2"):
    """Motif latar chat (doodle tipis, bukan gambar asli WhatsApp)."""
    d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(170):
        x, y = r.randrange(im.width), r.randrange(im.height); s = r.randint(26, 54); k = r.randrange(5)
        if k == 0: d.ellipse((x, y, x + s, y + s), outline=warna, width=4)
        elif k == 1: d.rounded_rectangle((x, y, x + s, y + s * 0.7), radius=8, outline=warna, width=4)
        elif k == 2: d.arc((x, y, x + s, y + s), 200, 340, fill=warna, width=4)
        elif k == 3: d.line([(x, y + s), (x + s / 2, y), (x + s, y + s)], fill=warna, width=4)
        else:
            for j in range(3): d.ellipse((x + j * 14, y, x + j * 14 + 8, y + 8), fill=warna)


def status_bar(d, gelap=False):
    c = "#ffffff" if gelap else WA_TEKS
    d.text((60, 52), "21.14", font=NB(42), fill=c, anchor="lm")
    for k in range(4): d.rectangle((W - 250 + k * 18, 66 - k * 9, W - 238 + k * 18, 70), fill=c)           # sinyal
    d.rounded_rectangle((W - 150, 38, W - 78, 68), radius=7, outline=c, width=4); d.rectangle((W - 146, 42, W - 108, 64), fill=c)   # baterai
    d.rectangle((W - 76, 47, W - 70, 59), fill=c)


def kepala_grup(d, nama="Keluarga Besar", sub="Mama, Papa, Om Budi, Tante…"):
    d.rectangle((0, 0, W, 250), fill="#ffffff")
    status_bar(d)
    ikon_garis(d, 28, 128, 70, WA_TEKS, "kembali")
    avatar(d, 168, 163, 52, "#6FA88E", huruf="K")
    d.text((240, 140), nama, font=NB(46), fill=WA_TEKS, anchor="lm")
    d.text((240, 196), sub, font=NR(32), fill=WA_ABU, anchor="lm")
    ikon_garis(d, W - 300, 128, 72, WA_TEKS, "video"); ikon_garis(d, W - 190, 132, 64, WA_TEKS, "telepon"); ikon_garis(d, W - 92, 128, 72, WA_TEKS, "menu")
    d.line([(0, 250), (W, 250)], fill="#e3e3e3", width=2)


def kolom_ketik(d):
    y0 = H - 190
    d.rounded_rectangle((24, y0, W - 170, y0 + 128), radius=64, fill="#ffffff")
    ikon_garis(d, 58, y0 + 28, 72, WA_ABU, "emoji")
    d.text((150, y0 + 64), "Pesan", font=NR(44), fill=WA_ABU, anchor="lm")
    ikon_garis(d, W - 390, y0 + 24, 76, WA_ABU, "lampiran"); ikon_garis(d, W - 282, y0 + 26, 76, WA_ABU, "kamera")
    d.ellipse((W - 150, y0, W - 22, y0 + 128), fill=WA_HIJAU); ikon_garis(d, W - 124, y0 + 26, 76, "#ffffff", "mik")


def gelembung(d, x, y, w, isi_baris, warna=WA_MASUK, pengirim=None, warna_pengirim="#C0398A", label=None, jam="21.12", keluar=False,
              seed=1, sorot=False, k=1.0):
    """Gelembung chat. label None / 'satu' / 'dobel'. k = skala huruf/ikon (pesan utama dibesarkan agar terbaca di video).
    Kembalikan y bawah."""
    pad = int(34 * k)
    h = pad + int((54 if pengirim else 0) * k) + int((58 if label else 0) * k) + (isi_baris - 1) * 46 + 22 + int(64 * k)
    ekor = [(x + w - 6, y), (x + w + 26, y), (x + w - 6, y + 34)] if keluar else [(x + 6, y), (x - 26, y), (x + 6, y + 34)]
    d.polygon(ekor, fill=warna)
    d.rounded_rectangle((x, y, x + w, y + h), radius=26, fill=warna)
    cy = y + pad
    if pengirim:
        d.text((x + pad, cy + 4), pengirim, font=NB(int(36 * k)), fill=warna_pengirim, anchor="lt"); cy += int(54 * k)
    if label:
        s_ = int(40 * k)
        if label == "dobel":
            panah_dobel(d, x + pad, cy + 2, s_, WA_ABU if k < 1.2 else "#5E6E78"); tx = x + pad + int(s_ * 1.75); teks = "Diteruskan berkali-kali"
        else:
            panah_terus(d, x + pad, cy + 2, s_, WA_ABU); tx = x + pad + int(s_ * 1.25); teks = "Diteruskan"
        d.text((tx, cy + s_ * 0.55), teks, font=NI(int(36 * k)), fill=WA_ABU if k < 1.2 else "#5E6E78", anchor="lm"); cy += int(58 * k)
    garis_teks(d, x + pad, cy + 8, w - pad * 2, isi_baris, seed=seed)
    d.text((x + w - pad, y + h - int(30 * k)), jam, font=NR(int(30 * k)), fill=WA_ABU, anchor="rm")
    if keluar:
        for k in range(2): d.line([(x + w - pad - 120 + k * 16, y + h - 32), (x + w - pad - 110 + k * 16, y + h - 22), (x + w - pad - 92 + k * 16, y + h - 44)], fill=WA_CENTANG, width=5)
    if sorot:
        d.rounded_rectangle((x - 6, y - 6, x + w + 6, y + h + 6), radius=30, outline=WA_HIJAU, width=6)
    return y + h


def layar_grup(nama, pilih=False):
    """Chat grup: pesan menempel ke bawah (yang terbaru tepat di atas kolom ketik), seperti WhatsApp sungguhan."""
    def isi(d, y):
        y = gelembung(d, 70, y, 560, 1, pengirim="Dimas", warna_pengirim="#7A4FD0", jam="19.30", seed=1) + 28
        y = gelembung(d, 70, y, 700, 2, pengirim="Tante Rina", warna_pengirim="#C0398A", jam="20.41", seed=3) + 28
        y = gelembung(d, 310, y, 700, 1, warna=WA_KELUAR, keluar=True, jam="20.45", seed=4) + 28
        y = gelembung(d, 70, y, 620, 1, pengirim="Om Budi", warna_pengirim="#1F7AEC", jam="20.58", seed=5) + 40
        yb0 = y
        yb = gelembung(d, 60, y, 900, 4, pengirim="Mama", warna_pengirim="#D35400", label="dobel", jam="21.12", seed=7, k=1.45)
        return yb0, yb
    _, yb = isi(ImageDraw.Draw(Image.new("RGB", (W, H))), 0)
    y0 = (H - 240) - yb                                             # geser supaya pesan terakhir tepat di atas kolom ketik
    im = Image.new("RGB", (W, H), WA_LATAR); doodle(im); d = ImageDraw.Draw(im, "RGBA")
    yb0, yb = isi(d, y0)
    if pilih:
        d.rectangle((0, yb0 - 18, W, yb + 18), fill=(29, 170, 97, 46))
    if pilih:
        d.rectangle((0, 0, W, 250), fill="#ffffff"); status_bar(d)
        ikon_garis(d, 28, 128, 70, WA_TEKS, "kembali"); d.text((140, 163), "1", font=NB(52), fill=WA_TEKS, anchor="lm")
        for x, j in zip((W - 600, W - 490, W - 380, W - 140), ("balas", "bintang", "hapus", "menu")):
            ikon_garis(d, x, 128, 70, WA_TEKS, j)
        xt = W - 270                                                # tombol teruskan, disorot (sasaran jempol 8b)
        d.ellipse((xt - 22, 106, xt + 92, 220), fill=(29, 170, 97, 40))
        d.polygon([(xt + 6, 178), (xt + 6, 150), (xt + 40, 150), (xt + 40, 128), (xt + 72, 164), (xt + 40, 200), (xt + 40, 178)], fill=WA_TEKS)
        d.line([(0, 250), (W, 250)], fill="#e3e3e3", width=2)
    else:
        kepala_grup(d)
    d.rounded_rectangle((W / 2 - 110, 290, W / 2 + 110, 350), radius=16, fill="#ffffff")
    d.text((W / 2, 320), "Hari ini", font=NR(32), fill="#54656F", anchor="mm")
    kolom_ketik(d)
    simpan(im, nama)
    return yb0, yb


def layar_teruskan(nama, terpilih=(), terkirim=()):
    """Layar 'Teruskan ke…': daftar chat + centang; tombol kirim hijau bila ada yang dipilih."""
    im = Image.new("RGB", (W, H), "#ffffff"); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 250), fill="#ffffff"); status_bar(d)
    ikon_garis(d, 28, 128, 70, WA_TEKS, "kembali"); d.text((140, 163), "Teruskan ke…", font=NB(50), fill=WA_TEKS, anchor="lm")
    ikon_garis(d, W - 120, 128, 72, WA_TEKS, "cari")
    d.text((50, 310), "Chat terbaru", font=NB(34), fill=WA_HIJAU_TUA, anchor="lm")
    chat = [("Grup Arisan RT 05", "#E8913A", "A"), ("Teman Kantor", "#5B8DEF", "T"), ("Dimas", "#8E6FD8", "D"), ("Alumni SMA", "#D45B7A", "S"),
            ("Pak RT", "#3FA34D", "P"), ("Kakak", "#E06D3A", "K"), ("Grup Futsal", "#2F9C9C", "F"), ("Bu Siti", "#B9792E", "B")]
    for i, (nm, c, hf) in enumerate(chat):
        cy = 420 + i * 176
        avatar(d, 120, cy, 66, c, huruf=hf)
        d.text((230, cy - 22), nm, font=NB(44), fill=WA_TEKS, anchor="lm")
        if nm in terkirim:
            d.text((230, cy + 34), "Terkirim", font=NR(34), fill=WA_HIJAU_TUA, anchor="lm")
        else:
            garis_teks(d, 230, cy + 24, 420, 1, warna="#e1e5e8", tinggi=20, seed=i)
        if nm in terpilih:
            d.ellipse((150, cy + 22, 196, cy + 68), fill=WA_HIJAU, outline="#ffffff", width=5)
            d.line([(162, cy + 45), (171, cy + 55), (186, cy + 36)], fill="#ffffff", width=6, joint="curve")
            d.rectangle((0, cy - 86, W, cy + 86), outline=None)
        d.line([(230, cy + 88), (W, cy + 88)], fill="#eef0f1", width=2)
    if terpilih:
        d.rectangle((0, H - 210, W, H), fill="#f6f8f9")
        d.text((60, H - 115), ", ".join(terpilih), font=NR(40), fill=WA_TEKS, anchor="lm")
        d.ellipse((W - 190, H - 200, W - 40, H - 50), fill=WA_HIJAU)
        d.polygon([(W - 150, H - 160), (W - 70, H - 125), (W - 150, H - 90), (W - 140, H - 125)], fill="#ffffff")
    simpan(im, nama)


def layar_hoaks(nama, seed=1):
    """HP warga India 2018: chat generik, gelembung peringatan (tanda seru merah + siluet anak + garis abu), tanpa teks terbaca,
    tanpa label 'Diteruskan' (label baru ada 10 Jul 2018, klaim 11)."""
    im = Image.new("RGB", (W, H), WA_LATAR); doodle(im, seed=seed + 9); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, 250), fill="#ffffff"); status_bar(d)
    ikon_garis(d, 28, 128, 70, WA_TEKS, "kembali"); avatar(d, 168, 163, 52, "#9aa5ad")
    d.rounded_rectangle((240, 128, 600, 160), radius=14, fill="#3c4a52"); d.rounded_rectangle((240, 186, 520, 208), radius=11, fill="#c3cad0")
    y = 330
    y = gelembung(d, 70, y, 640, 1, jam="10.02", seed=seed) + 34
    # gelembung peringatan
    x0, y0, w, h = 70, y, 860, 820
    d.polygon([(x0 + 6, y0), (x0 - 26, y0), (x0 + 6, y0 + 34)], fill="#ffffff")
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=26, fill="#ffffff")
    d.rounded_rectangle((x0 + 26, y0 + 26, x0 + w - 26, y0 + 470), radius=18, fill="#fbe3df")
    cx, cy = x0 + 250, y0 + 250
    d.polygon([(cx, cy - 150), (cx + 160, cy + 130), (cx - 160, cy + 130)], fill="#d8342a")
    d.rounded_rectangle((cx - 16, cy - 70, cx + 16, cy + 50), radius=12, fill="#ffffff"); d.ellipse((cx - 18, cy + 72, cx + 18, cy + 108), fill="#ffffff")
    ax, ay = x0 + 600, y0 + 260                                    # siluet anak
    d.ellipse((ax - 52, ay - 160, ax + 52, ay - 56), fill="#5a3a34")
    d.rounded_rectangle((ax - 70, ay - 48, ax + 70, ay + 150), radius=40, fill="#5a3a34")
    garis_teks(d, x0 + 34, y0 + 520, w - 68, 5, warna="#c9cfd3", seed=seed + 2)
    d.text((x0 + w - 34, y0 + h - 30), "10.05", font=NR(30), fill=WA_ABU, anchor="rm")
    kolom_ketik(d)
    simpan(im, nama)


def kartu_gelembung(nama, label=None):
    """Gelembung chat sebagai kartu kertas (ber-alpha) untuk meja diorama: putih tebal, ekor kiri, garis abu, label opsional."""
    w, h = 1200, 760
    im = Image.new("RGBA", (w + 120, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = 80, 20
    d.polygon([(x0 + 10, y0), (x0 - 70, y0), (x0 + 10, y0 + 90)], fill="#fbfaf6")
    d.rounded_rectangle((x0, y0, x0 + w, y0 + h), radius=70, fill="#fbfaf6")
    cy = y0 + 90
    if label == "dobel":
        panah_dobel(d, x0 + 80, cy, 96, "#7f8f99"); d.text((x0 + 250, cy + 52), "Diteruskan berkali-kali", font=NI(84), fill="#7f8f99", anchor="lm")
    elif label == "satu":
        panah_terus(d, x0 + 80, cy, 96, "#7f8f99"); d.text((x0 + 200, cy + 52), "Diteruskan", font=NI(84), fill="#7f8f99", anchor="lm")
    yy = cy + (170 if label else 60)
    garis_teks(d, x0 + 80, yy, w - 160, 4 if label else 5, warna="#c4ccd1", tinggi=46, sela=96, seed=11)
    simpan(im, nama)


def hp_mini():
    """Layar HP miniatur untuk diorama: menyala (gelembung + titik merah) dan mati."""
    im = Image.new("RGB", (360, 780), WA_LATAR); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 360, 90), fill="#ffffff")
    d.rounded_rectangle((30, 230, 330, 560), radius=30, fill="#ffffff")
    d.polygon([(70, 290), (130, 400), (10 + 0, 400)], fill="#d8342a")
    garis_teks(d, 150, 300, 150, 3, warna="#c9cfd3", tinggi=18, sela=36)
    garis_teks(d, 60, 440, 240, 2, warna="#c9cfd3", tinggi=18, sela=36, seed=4)
    simpan(im, "hp_mini_nyala.png")
    simpan(Image.new("RGB", (360, 780), "#0c0f12"), "hp_mini_mati.png")


def kartu_angka():
    for teks in ("20", "5", "1"):
        im = kertas(420, 300, "#f3ecd8", seed=len(teks) * 7, bintik=500); d = ImageDraw.Draw(im)
        d.rectangle((0, 0, 419, 299), outline="#b7a780", width=8)
        d.text((210, 150), teks, font=JAK(200), fill="#2a2420", anchor="mm")
        simpan(im, f"angka_{teks}.png")
    im = kertas(420, 520, "#f6f1e4", seed=3, bintik=400); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 420, 130), fill="#c8382c"); d.text((210, 66), "APRIL", font=JAK(70), fill="#ffffff", anchor="mm")
    d.text((210, 330), "2020", font=JAK(130), fill="#2a2420", anchor="mm")
    simpan(im, "kalender_2020.png")


# ---------------------------------------------------------------- peta (Natural Earth 50m, TopoJSON)
def _arcs(t):
    sc, tr = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        x = y = 0; pts = []
        for dx, dy in a:
            x += dx; y += dy; pts.append((x * sc[0] + tr[0], y * sc[1] + tr[1]))
        arcs.append(pts)
    return arcs


def _cincin(arcs, idx):
    out = []
    for i in idx:
        p = arcs[i] if i >= 0 else arcs[~i][::-1]
        out += p if not out else p[1:]
    return out


TJ = json.load(open(os.path.join(ROOT, "library/hf-base/assets/data/countries-50m.json"), encoding="utf-8"))
ARCS = _arcs(TJ)


def negara(id_):
    """Cincin luar poligon negara (ISO numerik) [[(lon, lat)…], …]."""
    out = []
    for g in TJ["objects"]["countries"]["geometries"]:
        if str(g.get("id")) != str(id_): continue
        polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] if g["type"] == "MultiPolygon" else []
        for p in polys: out.append(_cincin(ARCS, p[0]))
    return out


def semua_darat():
    out = []
    for g in TJ["objects"]["countries"]["geometries"]:
        polys = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"] if g["type"] == "MultiPolygon" else []
        for p in polys: out.append((str(g.get("id")), _cincin(ARCS, p[0])))
    return out


# titik HP di peta India (ilustratif; tersebar di daratan) + titik awal (Dhule, Maharashtra: 20,9 LU, 74,8 BT)
DHULE = (74.77, 20.9)


def peta_india():
    lon0, lon1, lat0, lat1 = 64.0, 98.0, 5.0, 37.0
    PW = 2600; k = PW / (lon1 - lon0); PH = int((lat1 - lat0) * k)
    pr = lambda lo, la: ((lo - lon0) * k, (lat1 - la) * k)
    im = kertas(PW, PH, "#cfe0e4", seed=5, bintik=PW * 2); d = ImageDraw.Draw(im)
    masker = Image.new("L", (PW, PH), 0); dm = ImageDraw.Draw(masker)
    for id_, ring in semua_darat():
        if max(p[0] for p in ring) < lon0 or min(p[0] for p in ring) > lon1 or len(ring) < 3: continue
        px = [pr(*p) for p in ring]
        d.polygon([(x + 7, y + 9) for x, y in px], fill="#a9c2c8")
    for id_, ring in semua_darat():
        if max(p[0] for p in ring) < lon0 or min(p[0] for p in ring) > lon1 or len(ring) < 3: continue
        px = [pr(*p) for p in ring]
        india = id_ == "356"
        d.polygon(px, fill="#f2e2bd" if india else "#e2dccb")
        d.line(px + [px[0]], fill="#7a6a4a" if india else "#a8a08a", width=5 if india else 3, joint="curve")
        if india: dm.polygon(px, fill=255)
    d.text(pr(81.5, 24.5), "INDIA", font=JAK(110), fill="#8a7650", anchor="mm")
    d.text(pr(71.0, 11.0), "LAUT ARAB", font=JAK7(54), fill="#8fb0b8", anchor="mm")
    d.text(pr(88.5, 14.5), "TELUK BENGGALA", font=JAK7(54), fill="#8fb0b8", anchor="mm")
    simpan(im, "peta_india.png")
    r = random.Random(17); titik = []
    while len(titik) < 46:                                         # HP miniatur
        x, y = r.randrange(PW), r.randrange(PH)
        if masker.getpixel((x, y)) and all((x - a) ** 2 + (y - b) ** 2 > 150 ** 2 for a, b in titik): titik.append((x, y))
    merah = []
    while len(merah) < 24:                                         # titik merah 3f (ilustratif, tanpa jumlah)
        x, y = r.randrange(PW), r.randrange(PH)
        if masker.getpixel((x, y)) and all((x - a) ** 2 + (y - b) ** 2 > 120 ** 2 for a, b in merah + titik): merah.append((x, y))
    uv = lambda p: (p[0] / PW, 1 - p[1] / PH)
    dx, dy = pr(*DHULE)
    titik.sort(key=lambda p: (p[0] - dx) ** 2 + (p[1] - dy) ** 2)
    return {"rasio": PW / PH, "hp": [uv(p) for p in titik], "merah": [uv(p) for p in merah], "dhule": uv((dx, dy))}


def peta_dunia():
    """Globe (equirectangular 4096×2048): dunia krem · India disorot jingga · Indonesia disorot jingga."""
    Wd, Hd = 4096, 2048
    xy = lambda lo, la: ((lo + 180) / 360 * Wd, (90 - la) / 180 * Hd)
    for nama, sorot in (("dunia.png", None), ("dunia_india.png", "356"), ("dunia_id.png", "360")):
        im = Image.new("RGB", (Wd, Hd), "#3f86b8"); d = ImageDraw.Draw(im)
        for id_, ring in semua_darat():
            lons = [q[0] for q in ring]; geser = [0]
            if max(lons) - min(lons) > 300:
                ring = [(lo + 360 if lo < 0 else lo, la) for lo, la in ring]; geser = [0, -360]
            for g_ in geser:
                d.polygon([xy(lo + g_, la) for lo, la in ring], fill="#f08a24" if id_ == sorot else "#efe2b8", outline="#c9b98a")
        simpan(im, nama)


if __name__ == "__main__":
    yb = layar_grup("hp_grup.png")
    layar_grup("hp_grup_pilih.png", pilih=True)
    layar_teruskan("hp_teruskan_0.png")
    layar_teruskan("hp_teruskan_1.png", terpilih=("Grup Arisan RT 05",))
    layar_teruskan("hp_teruskan_2.png", terpilih=("Teman Kantor",), terkirim=("Grup Arisan RT 05",))
    for i in range(3): layar_hoaks(f"hp_hoaks_{i}.png", seed=i + 1)
    kartu_gelembung("kartu_polos.png"); kartu_gelembung("kartu_satu.png", "satu"); kartu_gelembung("kartu_dobel.png", "dobel")
    hp_mini(); kartu_angka()
    info = {"india": peta_india(), "gelembung_grup": {"atas": 1 - yb[0] / H, "bawah": 1 - yb[1] / H}}
    peta_dunia()
    json.dump(info, open(os.path.join(OUT, "titik_peta.json"), "w"), indent=2)
