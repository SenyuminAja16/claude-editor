"""Overlay v2 (2026-11-13): label tanggal-lokasi milik Gara-Gara + teks layar per frasa yang ikut kata narasi.

  python3 -I overlay.py <keluaran.mov> [--dur DETIK]

Label: kertas tag barang dengan tali merah, turun berayun dari atas, tinggal ±4,5 dtk, lalu naik pergi.
       (Sengaja beda dari HUD kotak gelap tetap di pojok ala kanal referensi.)
Teks:  potongan frasa 2–4 kata, huruf biasa (bukan kapital semua), kata yang sedang diucapkan menyala kuning & sedikit
       membesar, kata kunci jingga. Masuk naik-pudar 5 frame, keluar pudar 4 frame. Waktu dari timing-bagian3.json.
Keluaran: video RGBA (qtrle .mov) 1920x1080 24 fps untuk di-overlay ffmpeg.
"""
import json, math, pathlib, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = pathlib.Path(__file__).resolve().parent
FONTS = pathlib.Path("/home/ahmad-mafaza-afnani/Documents/claude-editor/library/hf-base/assets/fonts")
W, H, FPS, LEAD = 1920, 1080, 24, 0.5
out = sys.argv[1]
TM = json.loads((HERE / "timing-bagian3.json").read_text())
DUR = float(sys.argv[sys.argv.index("--dur") + 1]) if "--dur" in sys.argv else TM["durasi"] + LEAD + 1.5
font = lambda n, s: ImageFont.truetype(str(FONTS / n), s)
F_SUB = font("plus-jakarta-sans-latin-800-normal.woff2", 60)
F_DATE = font("fraunces-latin-900-normal.woff2", 60)
F_TYPE = font("courier-prime-latin-700-normal.woff2", 25)
F_TYPE_S = font("courier-prime-latin-700-normal.woff2", 23)
INK, PAPER, RED = (58, 36, 20, 255), (243, 230, 200, 255), (196, 52, 40, 255)

# ---------- label tanggal ----------
def make_tag():
    tw, th = 660, 210
    im = Image.new("RGBA", (tw + 40, th + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    ox, oy = 20, 20; cut = 34
    poly = [(ox + cut, oy), (ox + tw, oy), (ox + tw, oy + th), (ox + cut, oy + th), (ox, oy + th - cut), (ox, oy + cut)]
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).polygon([(x + 6, y + 9) for x, y in poly], fill=(0, 0, 0, 120))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(7))); d = ImageDraw.Draw(im)
    d.polygon(poly, fill=PAPER)
    d.line(poly + [poly[0]], fill=(170, 140, 100, 255), width=2)
    hx, hy = ox + 34, oy + th // 2
    d.ellipse((hx - 15, hy - 15, hx + 15, hy + 15), fill=(214, 196, 160, 255)); d.ellipse((hx - 9, hy - 9, hx + 9, hy + 9), fill=(0, 0, 0, 0))
    d.ellipse((hx - 9, hy - 9, hx + 9, hy + 9), outline=(150, 120, 80, 255), width=2)
    x0 = ox + 72
    d.text((x0, oy + 22), "MINGGU  ·  MENJELANG MALAM", font=F_TYPE, fill=(150, 70, 45, 255))
    d.text((x0, oy + 52), "26 Agustus 1883", font=F_DATE, fill=INK)
    d.line((x0, oy + 140, ox + tw - 30, oy + 140), fill=(170, 140, 100, 255), width=2)
    px, py = x0 + 10, oy + 168  # pin lokasi
    d.ellipse((px - 10, py - 22, px + 10, py - 2), fill=RED); d.polygon([(px - 9, py - 9), (px + 9, py - 9), (px, py + 8)], fill=RED)
    d.ellipse((px - 4, py - 16, px + 4, py - 8), fill=PAPER)
    d.text((x0 + 32, oy + 152), "Teluk Lampung, kapal Loudon", font=F_TYPE_S, fill=INK)
    return im, (hx, hy)

TAG, HOLE = make_tag()
T_IN, T_OUT = 0.45, 5.6


def tag_frame(canvas, t):
    if t < T_IN or t > T_OUT + 0.6: return
    if t < T_IN + 0.5:  # turun (ease-out back)
        u = (t - T_IN) / 0.5; drop = 1 - (1 - u) ** 3 * (1 + 2.2 * u)
        off = -330 * (1 - drop)
    elif t > T_OUT:     # naik pergi
        u = (t - T_OUT) / 0.6; off = -380 * (u ** 2)
    else: off = 0
    tt = max(0.0, t - T_IN)
    ang = 7.5 * math.exp(-tt / 0.9) * math.cos(2 * math.pi * tt / 1.25) + 0.6 * math.sin(tt * 1.7)  # ayun mengendap
    pivot = (150, 0)
    rot = TAG.rotate(ang, resample=Image.BICUBIC, center=HOLE, expand=False)
    x = 70; y = 120 + off
    d = ImageDraw.Draw(canvas)
    d.line((pivot[0], pivot[1] - 10, x + HOLE[0], y + HOLE[1]), fill=RED, width=4)
    canvas.alpha_composite(rot, (int(x), int(y)))


# ---------- teks layar ----------
GABUNG = [(["Teluk", "Betung."], "Telukbetung."), (["dua", "puluh", "tujuh"], "27"), (["sepuluh"], "10")]
GANTI = {"Laudon": "Loudon"}
KUNCI = {"Krakatau", "27", "kilometer.", "Everest.", "Lumpur.", "sejengkal.", "petir", "Tiang", "utama", "enam,", "tujuh", "kali.", "pemanasan.", "selatan…", "10"}


def tokens():
    ws = TM["kata"]; out = []; i = 0
    while i < len(ws):
        for src, dst in GABUNG:
            if [w["kata"] for w in ws[i:i + len(src)]] == src:
                out.append({"t": dst, "a": ws[i]["mulai"], "b": ws[i + len(src) - 1]["selesai"]}); i += len(src); break
        else:
            w = ws[i]; out.append({"t": GANTI.get(w["kata"], w["kata"]), "a": w["mulai"], "b": w["selesai"]}); i += 1
    for o in out: o["a"] += LEAD; o["b"] += LEAD
    # "tujuh" di "enam, tujuh kali" tetap kata kunci; "27" & "10" sudah angka
    return out


NO_END = {"di", "ke", "dari", "yang", "dan", "tapi", "depan", "arah", "selat", "gunung", "tiang", "teluk", "kapal", "tiga", "dua",
          "sampai", "lalu", "padahal", "dalam"}


def chunks(tk):
    """Potong per frasa: kalimat/jeda selalu memotong; koma memotong bila frasa sudah ≥14 huruf; bila terlalu panjang,
    potong sebelum kata sekarang tapi jangan sampai frasa berakhir di kata depan/sambung/angka/awal nama."""
    cs, cur = [], []
    L = lambda c: sum(len(x["t"]) + 1 for x in c) - 1
    for k, o in enumerate(tk):
        if cur:
            prev = cur[-1]
            hard = prev["t"][-1] in ".?!…" or (prev["t"].endswith(",") and L(cur) >= 14) or o["a"] - prev["b"] > 0.6
            if hard:
                cs.append(cur); cur = []
            elif len(cur) >= 5 or L(cur + [o]) > 32:
                carry = []
                while len(cur) > 1 and (cur[-1]["t"].strip(".,…").lower() in NO_END or cur[-1]["t"].strip(".,").isdigit()):
                    carry.insert(0, cur.pop())
                cs.append(cur); cur = carry
        cur.append(o)
    if cur: cs.append(cur)
    res = []
    for i, c in enumerate(cs):
        a = c[0]["a"] - 0.12; b = c[-1]["b"] + 0.3
        if i + 1 < len(cs): b = min(b, cs[i + 1][0]["a"] - 0.12)
        res.append({"w": c, "a": a, "b": b})
    return res


CH = chunks(tokens())


def draw_word(canvas, x, y, txt, fill, scale, alpha):
    f = F_SUB if abs(scale - 1) < 0.01 else font("plus-jakarta-sans-latin-800-normal.woff2", int(60 * scale))
    lay = Image.new("RGBA", canvas.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    bb = d.textbbox((0, 0), txt, font=f); w = bb[2] - bb[0]; hgt = bb[3] - bb[1]
    cx = x; cy = y - (hgt * (scale - 1)) / 2
    sh = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((cx + 3, cy + 5), txt, font=f, fill=(0, 0, 0, int(150 * alpha)), stroke_width=7, stroke_fill=(0, 0, 0, int(150 * alpha)))
    canvas.alpha_composite(sh.filter(ImageFilter.GaussianBlur(5)))
    d.text((cx, cy), txt, font=f, fill=fill[:3] + (int(255 * alpha),), stroke_width=6, stroke_fill=(26, 18, 12, int(235 * alpha)))
    canvas.alpha_composite(lay)


def sub_frame(canvas, t):
    for c in CH:
        if not (c["a"] <= t <= c["b"] + 0.17): continue
        fin = min(1.0, (t - c["a"]) / 0.21); fout = 1.0 if t <= c["b"] else max(0.0, 1 - (t - c["b"]) / 0.17)
        alpha = (1 - (1 - fin) ** 3) * fout; rise = 16 * (1 - fin) ** 3
        d = ImageDraw.Draw(canvas)
        space = d.textlength(" ", font=F_SUB) + 12
        widths = [d.textlength(o["t"], font=F_SUB) for o in c["w"]]
        total = sum(widths) + space * (len(widths) - 1)
        x = (W - total) / 2; y = 905 + rise
        for o, wdt in zip(c["w"], widths):
            active = o["a"] - 0.04 <= t <= o["b"] + 0.06
            spoken = t > o["b"]
            pop = 0.0
            if active:
                u = (t - o["a"] + 0.04) / 0.16; pop = max(0.0, math.sin(min(1.0, u) * math.pi)) * 0.09
            key = o["t"] in KUNCI
            if active: col = (255, 214, 74, 255)
            elif key: col = (255, 160, 70, 255)
            elif spoken: col = (255, 255, 255, 255)
            else: col = (232, 228, 220, 255)
            draw_word(canvas, x - wdt * pop / 2, y, o["t"], col, 1 + pop, alpha)
            x += wdt + space


if "--frasa" in sys.argv:
    for c in CH: print(f"  {c['a']:5.2f}-{c['b']:5.2f}  " + " ".join(o["t"] for o in c["w"]))
    sys.exit(0)
if "--cek" in sys.argv:  # simpan beberapa frame PNG (di atas latar abu) untuk diperiksa
    for t in [float(x) for x in sys.argv[sys.argv.index("--cek") + 1].split(",")]:
        cv = Image.new("RGBA", (W, H), (70, 80, 100, 255)); tag_frame(cv, t); sub_frame(cv, t)
        cv.convert("RGB").save(f"{out}_{t:05.2f}.jpg", quality=85)
    sys.exit(0)
n = int(round(DUR * FPS))
ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "qtrle", out], stdin=subprocess.PIPE)
for i in range(n):
    t = i / FPS
    cv = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    tag_frame(cv, t); sub_frame(cv, t)
    ff.stdin.write(cv.tobytes())
ff.stdin.close(); ff.wait()
print("overlay", out, n, "frame,", len(CH), "frasa")
for c in CH: print(f"  {c['a']:5.2f}-{c['b']:5.2f}  " + " ".join(o["t"] for o in c["w"]))
