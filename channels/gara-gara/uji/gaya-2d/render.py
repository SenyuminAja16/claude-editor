"""Uji gaya 2D datar (2026-11-21): 15 dtk pembuka Short 004 dengan narasi asli Finn.

Aset Codex di codex/, potongan di bagian/. Render CPU (PIL) → ffmpeg; tanpa CU.
  python3 render.py              # video penuh → uji-gaya-2d.mp4
  python3 render.py --still 1.0 3.2 6 12   # still uji ke scratchpad
"""
import json, math, subprocess, sys, argparse
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
W, H, FPS = 1080, 1920, 30
DUR = 15.0
FONT = str(ROOT / "library/hf-base/assets/fonts/plus-jakarta-sans-latin-800-normal.woff2")
JINGGA = (255, 140, 40)
S004 = ROOT / "channels/gara-gara/videos/S004-segel-obat"
SFX = ROOT / "library/sfx"
HSFX = ROOT / "library/hf-base/assets/sfx"


def rgba(p):
    return Image.open(p).convert("RGBA")


def ease(t):
    t = min(1.0, max(0.0, t))
    return t * t * (3 - 2 * t)


def seg(t, a, b):
    return ease((t - a) / (b - a))


# ---------- aset ----------
B = D / "bagian"
A = {n: rgba(B / f"{n}.png") for n in ("badan-polos", "lengan", "mata-buka", "mata-pejam", "alis-netral",
                                         "alis-naik", "botol-utuh", "botol-sobek", "jari", "depan-tiang", "depan-dahan")}
INFO = json.loads((B / "info.json").read_text())
WS = 2  # skala dunia: piksel latar Codex ×2 agar zoom kamera tetap tajam


def latar(n):
    im = rgba(D / "codex" / f"{n}.png")
    return im.resize((im.width * WS, im.height * WS), Image.LANCZOS)


DAPUR, CHI, RAK = latar("dapur"), latar("chicago"), latar("rak")
MEJA_Y = 1208 * WS  # garis atas meja di dapur.png
MEJA_DEPAN = DAPUR.crop((0, MEJA_Y, DAPUR.width, DAPUR.height))
DAPUR_BLUR = rgba(D / "codex" / "dapur.png").resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(22))
DAPUR_BLUR = Image.blend(DAPUR_BLUR, Image.new("RGBA", (W, H), (20, 14, 10, 255)), 0.35)


def tempel(dst, im, cx, cy, s=1.0, rot=0.0, pivot=None):
    """Tempel im ke dst; (cx,cy) = posisi pivot di dst. pivot default = tengah im."""
    if pivot is None:
        pivot = (im.width / 2, im.height / 2)
    if s != 1.0:
        im = im.resize((max(1, round(im.width * s)), max(1, round(im.height * s))), Image.BICUBIC)
        pivot = (pivot[0] * s, pivot[1] * s)
    if rot:
        # putar di sekitar pivot: perbesar kanvas agar pivot di tengah
        r = math.ceil(math.hypot(max(pivot[0], im.width - pivot[0]), max(pivot[1], im.height - pivot[1])))
        can = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
        can.paste(im, (round(r - pivot[0]), round(r - pivot[1])))
        im = can.rotate(-rot, resample=Image.BICUBIC)
        pivot = (r, r)
    dst.alpha_composite(im, (round(cx - pivot[0]), round(cy - pivot[1])))


def kamera(world, zoom, cx, cy):
    """Ambil potongan dunia di sekitar (cx,cy) dengan zoom (1 = lebar dunia memenuhi layar)."""
    s = W / world.width * zoom  # px layar per px dunia
    a = 1 / s
    return world.transform((W, H), Image.AFFINE, (a, 0, cx - W / 2 * a, 0, a, cy - H / 2 * a), Image.BICUBIC)


# ---------- tokoh (wayang potongan) ----------
MATA_C, ALIS_C, FS = (194, 241), (193.5, 196), 1.05
BAHU_BADAN, BAHU_LENGAN = (38, 425), (42, 232)


def tokoh(t, kedip_at=(1.25, 3.4), angkat=(0.25, 1.05), naik_at=None):
    bd = A["badan-polos"].copy()
    nap = 1 + 0.006 * math.sin(t * 2.4)
    kedip = any(0 <= t - k < 0.13 for k in kedip_at)
    tempel(bd, A["mata-pejam" if kedip else "mata-buka"], MATA_C[0], MATA_C[1] + (2 if kedip else 0), FS)
    alis = "alis-naik" if (naik_at and t >= naik_at) else "alis-netral"
    tempel(bd, A[alis], ALIS_C[0], ALIS_C[1] - (4 if alis == "alis-naik" else 0), FS)
    # lengan: dari turun (70°) ke terangkat (18°), sedikit overshoot
    u = seg(t, *angkat)
    rot = 70 - 52 * u + 4 * math.sin(math.pi * u) * (1 - u)
    can = Image.new("RGBA", (bd.width + 200, bd.height + 200), (0, 0, 0, 0))
    can.alpha_composite(bd, (100, 0))
    tempel(can, A["lengan"], 100 + BAHU_BADAN[0], BAHU_BADAN[1], 1.0, rot, BAHU_LENGAN)
    return can, nap


def shot_dapur(t):
    w = DAPUR.copy()
    tk, nap = tokoh(t)
    s = 0.78 * WS
    tk = tk.resize((round(tk.width * s), round(tk.height * s * nap)), Image.BICUBIC)
    # pinggang (y≈620 badan) tepat di garis meja; tengah badan di x≈470
    w.alpha_composite(tk, (round(470 * WS - (100 + 207) * s), round(MEJA_Y - 640 * s * nap)))
    w.alpha_composite(MEJA_DEPAN, (0, MEJA_Y))
    z = 1.18 + 0.10 * seg(t, 0, 2.2)
    return kamera(w, z, 470 * WS, (955 - 20 * seg(t, 0, 2.2)) * WS)


def shot_botol(t):
    """t lokal 0..; jari turun, tusuk di 0.95 dtk."""
    f = DAPUR_BLUR.copy()
    z = 1.0 + 0.05 * t
    TUSUK = 0.95
    b = A["botol-sobek" if t >= TUSUK else "botol-utuh"]
    goyang = 6 * math.sin(t * 60) * max(0, 1 - (t - TUSUK) / 0.25) if t >= TUSUK else 0
    tempel(f, b, W / 2 + goyang, 1180, 1.45 * z)
    # jari: dari atas layar turun ke foil, lalu naik lagi
    turun = seg(t, 0.15, TUSUK) - seg(t, TUSUK + 0.35, TUSUK + 0.9)
    ytip = -250 + (180 + 690 * z - 160) * turun + 250 * turun
    tempel(f, A["jari"], W / 2 + 40, ytip, 1.25 * z, 0, (A["jari"].width / 2, A["jari"].height))
    return f


DAUN = np.random.default_rng(7).uniform(size=(26, 4))


def shot_chicago(t):
    w = CHI.copy()
    z = 1.08 + 0.14 * seg(t, 0, 4.6)
    cx, cy = (470 - 30 * seg(t, 0, 4.6)) * WS, (900 + 40 * seg(t, 0, 4.6)) * WS
    f = kamera(w, z, cx, cy)
    # daun jatuh (layar)
    d = ImageDraw.Draw(f)
    for i, (x0, y0, sp, ph) in enumerate(DAUN):
        y = (y0 * H + t * (120 + 140 * sp)) % (H + 80) - 40
        x = x0 * W + 40 * math.sin(t * 1.5 + ph * 6)
        r = 8 + 6 * sp
        col = (214, 112 + int(50 * ph), 40, 255)
        a = t * 3 + ph * 6
        d.polygon([(x + r * math.cos(a), y + r * 0.5 * math.sin(a)), (x - r * math.sin(a) * .4, y + r),
                   (x - r * math.cos(a), y - r * 0.5 * math.sin(a)), (x + r * math.sin(a) * .4, y - r)], fill=col)
    # lapisan depan parallax (bergerak 1.6× kamera)
    dep = Image.new("RGBA", (941 * WS, 1672 * WS), (0, 0, 0, 0))
    for n in ("depan-tiang", "depan-dahan"):
        im = A[n].resize((A[n].width * WS, A[n].height * WS), Image.LANCZOS)
        dep.alpha_composite(im, (INFO[n]["x"] * WS, INFO[n]["y"] * WS))
    p = 1.6
    zd = 1.04 + (z - 1.08) * p
    lay = kamera(dep, zd * 1.06, 470 * WS + (cx - 470 * WS) * p, 836 * WS + (cy - 900 * WS) * p * 0.5)
    f.alpha_composite(lay)
    return f


BOTOL_RAK = (474, 785)  # botol yang lebih maju, koordinat rak.png


def shot_rak(t, sorot_at):
    z = 1.05 + 0.55 * seg(t, 0, 5.4)
    cx = (470 + (BOTOL_RAK[0] - 470) * seg(t, 0, 5.4)) * WS
    cy = (836 + (BOTOL_RAK[1] - 836) * seg(t, 0, 5.4)) * WS
    f = kamera(RAK, z, cx, cy)
    if t >= sorot_at:
        u = seg(t, sorot_at, sorot_at + 0.35)
        s = W / RAK.width * z
        bx, by = W / 2 + (BOTOL_RAK[0] * WS - cx) * s, H / 2 + (BOTOL_RAK[1] * WS - cy) * s
        yy, xx = np.mgrid[0:H, 0:W]
        rad = 230 * z / 1.6
        dist = np.hypot(xx - bx, yy - by)
        m = np.clip((dist - rad) / 60, 0, 1) * 0.78 * u
        arr = np.asarray(f.convert("RGB")).astype(np.float32) * (1 - m[..., None])
        arr[..., 0] *= 1 + 0.08 * u * (1 - m)  # sedikit hangat di dalam sorot
        f = Image.fromarray(arr.clip(0, 255).astype(np.uint8)).convert("RGBA")
    return f


# ---------- teks ----------
def font(px):
    return ImageFont.truetype(FONT, px)


KATA = json.loads((S004 / "audio/narasi/timing.json").read_text())["kata"]
GRUP = [  # (mulai, selesai, teks, kata kunci jingga)
    (0.08, 2.05, "Kenapa botol obatmu disegel,", {"disegel,"}),
    (2.08, 4.55, "padahal isinya cuma obat sakit kepala?", set()),
    (4.64, 5.62, "Gara-gara tujuh orang", {"tujuh", "orang"}),
    (5.68, 9.15, "di Chicago, tahun 1982.", {"Chicago,", "1982."}),
    (9.21, 10.82, "Mereka minum obat pereda sakit,", set()),
    (10.84, 12.58, "yang dibeli dari rak toko…", set()),
    (12.60, 15.0, "dan sudah diberi racun.", {"diberi", "racun."}),
]


def bungkus(words, f, maxw):
    baris, cur = [], []
    for w in words:
        test = " ".join(cur + [w])
        if cur and f.getlength(test) > maxw:
            baris.append(cur); cur = [w]
        else:
            cur.append(w)
    baris.append(cur)
    return baris


def teks_bawah(img, t):
    for a, b, s, kunci in GRUP:
        if not (a <= t < b):
            continue
        f = font(66)
        words = s.split()
        u = seg(t, a, a + 0.12)
        d = ImageDraw.Draw(img)
        y = 1330 + 20 * (1 - u)
        for line in bungkus(words, f, 780):
            lw = f.getlength(" ".join(line))
            x = W / 2 - lw / 2
            # stabilo krem di belakang baris
            d.rounded_rectangle((x - 22, y - 10, x + lw + 22, y + 82), 18, fill=(250, 238, 214, int(235 * u)))
            for w in line:
                col = JINGGA if w in kunci else (34, 28, 40)
                d.text((x, y), w, font=f, fill=col + (int(255 * u),))
                x += f.getlength(w + " ")
            y += 100


def judul(img, t):
    if t >= 4.55:
        return
    f = font(150)
    s = "kok disegel?"
    u = seg(t, 0, 0.2)
    pop = 1 + 0.12 * math.sin(math.pi * seg(t, 0, 0.25))
    lay = Image.new("RGBA", (W, 260), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    lw = f.getlength(s)
    d.text((W / 2 - lw / 2, 40), s, font=f, fill=JINGGA + (255,), stroke_width=12, stroke_fill=(30, 20, 30, 255))
    if pop != 1:
        lay = lay.resize((round(W * pop), round(260 * pop)), Image.BICUBIC)
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * u)))
    img.alpha_composite(lay, (round(W / 2 - lay.width / 2), round(330 - lay.height / 2)))


def tag(img, t, a, b, s):
    if not (a <= t < b):
        return
    u = seg(t, a + 0.2, a + 0.5) * (1 - seg(t, b - 0.3, b))
    f = font(46)
    lw = f.getlength(s)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    x, y = W / 2 - lw / 2, 250 - 30 * (1 - u)
    d.rounded_rectangle((x - 30, y - 16, x + lw + 30, y + 70), 12, fill=(30, 26, 44, 230))
    d.rounded_rectangle((x - 30, y + 62, x + lw + 30, y + 70), 4, fill=JINGGA + (255,))
    d.text((x, y), s, font=f, fill=(250, 238, 214, 255))
    lay.putalpha(lay.getchannel("A").point(lambda v: int(v * u)))
    img.alpha_composite(lay)


# ---------- urutan ----------
T_BOTOL, T_CHI, T_RAK = 2.05, 4.55, 9.15
IRIS = 0.4


def adegan(t):
    if t < T_BOTOL:
        return shot_dapur(t)
    if t < T_CHI:
        return shot_botol(t - T_BOTOL)
    if t < T_RAK:
        return shot_chicago(t - T_CHI)
    return shot_rak(t - T_RAK, 13.64 - T_RAK)


def iris(old, new, u, cx=W / 2, cy=H / 2):
    r = ease(u) * math.hypot(W, H) * 0.55
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    out = old.copy()
    out.paste(new, (0, 0), m)
    # cincin tipis krem di tepi lingkaran
    if 0 < u < 1:
        ImageDraw.Draw(out).ellipse((cx - r, cy - r, cx + r, cy + r), outline=(250, 238, 214, 255), width=10)
    return out


def frame(t):
    f = adegan(t)
    # transisi lingkaran (iris) ke Chicago & ke rak; potong keras ke close-up botol
    for tc, prev in ((T_CHI, lambda: shot_botol(T_CHI - T_BOTOL - 0.01)), (T_RAK, lambda: shot_chicago(T_RAK - T_CHI - 0.01))):
        if tc <= t < tc + IRIS:
            f = iris(prev(), f, (t - tc) / IRIS)
    f = f.convert("RGBA")
    judul(f, t)
    tag(f, t, T_CHI, T_RAK, "CHICAGO · SEP 1982")
    teks_bawah(f, t)
    # vinyet lembut
    f.alpha_composite(VIGNET)
    if t > DUR - 0.5:
        f = Image.blend(f, Image.new("RGBA", (W, H), (0, 0, 0, 255)), seg(t, DUR - 0.5, DUR))
    return f.convert("RGB")


yy, xx = np.mgrid[0:H, 0:W]
_v = np.clip((np.hypot((xx - W / 2) / W, (yy - H / 2) / H) - 0.38) / 0.4, 0, 1) ** 1.6 * 110
VIGNET = Image.fromarray(np.dstack([np.zeros((H, W, 3)), _v]).astype(np.uint8), "RGBA")
del yy, xx, _v


def audio(out):
    """Narasi 0–14,39 dtk + SFX (tanpa ducking)."""
    lap = [  # (file, mulai, durasi, volume dB, fade)
        (SFX / "crickets-night-fs451946.mp3", 0, 4.6, -20),
        (SFX / "fridge-hum-fs426885.mp3", 0, 4.6, -24),
        (SFX / "tinfoil-fs337524.mp3", T_BOTOL + 0.93, 0.7, -6),
        (HSFX / "whoosh3.mp3", T_CHI - 0.2, 0.8, -10),
        (SFX / "busy-street-fs538952.mp3", T_CHI, 4.7, -18),
        (SFX / "car-horn-distant-fs553149.mp3", T_CHI + 2.2, 1.5, -16),
        (HSFX / "whoosh1.mp3", T_RAK - 0.2, 0.8, -10),
        (SFX / "vending-hum-fs261136.mp3", T_RAK, DUR - T_RAK, -20),
        (HSFX / "thunk.mp3", 13.64, 1.0, -4),
    ]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(S004 / "audio/narasi/narasi.wav")]
    for p, *_ in lap:
        cmd += ["-i", str(p)]
    fc = ["[0:a]atrim=0:14.39,afade=t=out:st=14.33:d=0.06,aformat=sample_rates=48000:channel_layouts=stereo[n]"]
    for i, (p, st, du, db) in enumerate(lap, 1):
        fc.append(f"[{i}:a]atrim=0:{du},asetpts=PTS-STARTPTS,afade=t=in:d=0.08,afade=t=out:st={max(0, du - 0.3)}:d=0.3,"
                  f"volume={db}dB,aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(st * 1000)}:all=1[s{i}]")
    fc.append("[n]" + "".join(f"[s{i}]" for i in range(1, len(lap) + 1)) +
              f"amix=inputs={len(lap) + 1}:normalize=0,apad,atrim=0:{DUR},afade=t=out:st={DUR - 0.5}:d=0.5[a]")
    subprocess.run(cmd + ["-filter_complex", ";".join(fc), "-map", "[a]", "-c:a", "pcm_s16le", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", type=float, nargs="*")
    ap.add_argument("--out", default=str(D / "uji-gaya-2d.mp4"))
    a = ap.parse_args()
    if a.still:
        sp = Path("/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/4eb06634-f71a-4c32-a18f-087db6ca6ce5/scratchpad")
        ims = [frame(t).resize((360, 640)) for t in a.still]
        sheet = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            sheet.paste(im, (360 * i, 0))
        sheet.save(sp / "g2d-still.jpg", quality=88)
        print(sp / "g2d-still.jpg")
        return
    wav = D / "uji-gaya-2d.wav"
    audio(wav)
    n = round(DUR * FPS)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-crf", "18", "-preset", "medium",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", a.out],
                         stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 30 == 0:
            print(f"{i}/{n}", flush=True)
    p.stdin.close(); p.wait()
    wav.unlink()
    print("SELESAI", a.out)


if __name__ == "__main__":
    main()
