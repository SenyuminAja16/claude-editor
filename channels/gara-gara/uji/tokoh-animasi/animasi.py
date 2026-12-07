"""Uji gerak tokoh potongan 2D 'Mas Bayu' di set kantor 3D (12 dtk).

  python3 animasi.py [--still 1.0 3.2 ...]   → uji-tokoh-animasi.mp4
Jalan masuk (samping) → berbalik → melambai → bicara (sinkron mulut, narasi Finn S004) → kaget melompat → tertawa + jempol → idle.
"""
import json, math, subprocess, argparse, re
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
import rig2d

D = Path(__file__).resolve().parent
ROOT = D.parents[3]
W, H, FPS, DUR = 1080, 1920, 30, 12.0
BG = Image.open(ROOT / "tools/.cache/b3d/uji-tokoh-animasi/cek_0090.png").convert("RGBA")
S004 = ROOT / "channels/gara-gara/videos/S004-segel-obat"
SFX, HSFX = ROOT / "library/sfx", ROOT / "library/hf-base/assets/sfx"
SKALA, KAKI_Y, X_AKHIR = 0.80, 1560, 470
T_BALIK, T_BICARA, T_KAGET, T_TAWA = 2.25, 3.0, 7.75, 8.75


def ease(t):
    t = min(1.0, max(0.0, t)); return t * t * (3 - 2 * t)


def seg(t, a, b):
    return ease((t - a) / (b - a))


def kunci(t, keys, default=0.0):
    """keys: [(t, nilai)] → interpolasi halus antar kunci."""
    if not keys or t <= keys[0][0]:
        return keys[0][1] if keys else default
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t0 <= t < t1:
            return v0 + (v1 - v0) * ease((t - t0) / (t1 - t0))
    return keys[-1][1]


def tangga(t, keys):
    v = keys[0][1]
    for t0, v0 in keys:
        if t >= t0: v = v0
    return v


# ---------- sinkron mulut ----------
KATA = json.loads((S004 / "audio/narasi/timing.json").read_text())["kata"]
KATA = [k for k in KATA if k["mulai"] < 4.4]
VOK = {"a": "mulut-A", "e": "mulut-E", "i": "mulut-I", "o": "mulut-O", "u": "mulut-U"}


def mulut_bicara(t):
    tl = t - T_BICARA
    for k in KATA:
        if k["mulai"] <= tl < k["selesai"]:
            w = re.sub(r"[^a-z]", "", k["kata"].lower().replace("syi", "si"))
            # suku kata: tiap vokal satu bentuk; konsonan bibir b/m/p sebelum vokal → M sebentar
            vok = [(i, c) for i, c in enumerate(w) if c in VOK]
            if not vok:
                return "mulut-M"
            u = (tl - k["mulai"]) / (k["selesai"] - k["mulai"])
            j = min(len(vok) - 1, int(u * len(vok)))
            i, c = vok[j]
            frac = u * len(vok) - j
            if frac < 0.25 and i > 0 and w[i - 1] in "bmp":
                return "mulut-M"
            if frac > 0.8:
                return "mulut-E" if c in "ie" else "mulut-O" if c in "ou" else "mulut-E"
            return VOK[c]
    return "mulut-M"


def bicara_aktif(t):
    tl = t - T_BICARA
    return any(k["mulai"] - 0.05 <= tl < k["selesai"] + 0.05 for k in KATA)


# ---------- pose per waktu ----------
KEDIP = [1.1, 3.6, 5.9, 10.3, 11.3]


def pose(t):
    P = {}
    if t < T_BALIK + 0.12:  # ---- jalan masuk, tampak samping
        view = "samping"
        jalan = 1 - seg(t, T_BALIK - 0.35, T_BALIK)
        phi = 2 * math.pi * 0.95 * t
        a = 28 * jalan
        P.update({"paha-d": -a * math.sin(phi), "paha-j": a * math.sin(phi),
                  "betis-d": 30 * jalan * max(0, math.sin(phi + 1.2)), "betis-j": 30 * jalan * max(0, -math.sin(phi + 1.2)),
                  "sepatu-d": -10 * jalan * math.sin(phi), "sepatu-j": 10 * jalan * math.sin(phi),
                  "lenA-d": 24 * jalan * math.sin(phi), "lenA-j": -24 * jalan * math.sin(phi),
                  "lenB-d": -18 * jalan - 8 * jalan * math.sin(phi), "lenB-j": -18 * jalan + 8 * jalan * math.sin(phi),
                  "badan": 4 * jalan, "kepala": -3 * jalan + 2 * math.sin(2 * phi) * jalan,
                  "y": -16 * jalan * (1 - abs(math.sin(phi)))})
        # paha kanan & kiri di tumpuan: kaki depan mendarat → kompensasi tinggi kecil
        x = -300 + (X_AKHIR + 300) * min(1, t / (T_BALIK - 0.05)) ** 0.9 - X_AKHIR
        P["_x"] = x
        if t >= T_BALIK - 0.15:  # antisipasi berbalik: sedikit turun
            P["sy"] = 1 - 0.05 * math.sin(math.pi * seg(t, T_BALIK - 0.15, T_BALIK + 0.12))
        P["img:mata"] = "matapro-pejam" if any(0 <= t - k < 0.12 for k in KEDIP) else "matapro-buka"
        return view, P
    view = "depan"
    # napas idle selalu jalan
    P["badan"] = 1.2 * math.sin(t * 2.2)
    P["kepala"] = 1.5 * math.sin(t * 1.7 + 1)
    P["y"] = -4 * (0.5 + 0.5 * math.sin(t * 2.2))
    # pop sesudah berbalik
    u = seg(t, T_BALIK + 0.12, T_BALIK + 0.45)
    P["sy"] = 1 + 0.06 * math.sin(math.pi * u) * (1 - u) - 0.04 * (1 - u)
    P["sx"] = 1 - 0.03 * math.sin(math.pi * u) * (1 - u)
    # lengan: kunci per segmen waktu (ka = kiri layar, + = keluar; ki = kanan layar, - = keluar)
    LA_KA = [(0, 6), (T_BICARA + 1.4, 6), (T_BICARA + 1.8, 22), (T_KAGET - 0.35, 22), (T_KAGET - 0.15, -8),
             (T_KAGET, 155), (T_KAGET + 0.55, 150), (T_KAGET + 0.8, 10), (T_TAWA + 0.6, 10), (T_TAWA + 0.9, 30), (11.2, 30), (11.6, 6)]
    LB_KA = [(0, 4), (T_BICARA + 1.4, 4), (T_BICARA + 1.8, 85), (T_KAGET - 0.35, 85), (T_KAGET - 0.15, 10),
             (T_KAGET, 10), (T_KAGET + 0.55, 10), (T_KAGET + 0.8, 4), (T_TAWA + 0.6, 4), (T_TAWA + 0.9, 125), (11.2, 125), (11.6, 4)]
    LA_KI = [(0, -6), (T_BALIK + 0.3, -6), (T_BALIK + 0.5, -95), (T_BICARA - 0.1, -95), (T_BICARA + 0.1, -55),
             (T_BICARA + 1.2, -55), (T_BICARA + 1.6, -22), (T_KAGET - 0.35, -22), (T_KAGET - 0.15, 8),
             (T_KAGET, -155), (T_KAGET + 0.55, -150), (T_KAGET + 0.8, -6), (12, -6)]
    LB_KI = [(0, -4), (T_BALIK + 0.3, -4), (T_BALIK + 0.5, -75), (T_BICARA - 0.1, -75), (T_BICARA + 0.1, -95),
             (T_BICARA + 1.2, -95), (T_BICARA + 1.6, -85), (T_KAGET - 0.35, -85), (T_KAGET - 0.15, -10),
             (T_KAGET, -10), (T_KAGET + 0.55, -10), (T_KAGET + 0.8, -4), (12, -4)]
    P["lenA-ka"], P["lenB-ka"] = kunci(t, LA_KA), kunci(t, LB_KA)
    P["lenA-ki"], P["lenB-ki"] = kunci(t, LA_KI), kunci(t, LB_KI)
    # melambai
    if T_BALIK + 0.5 <= t < T_BICARA - 0.1:
        P["lenB-ki"] += 22 * math.sin((t - T_BALIK - 0.5) * 2 * math.pi * 3.2)
        P["tangan-ki"] = 10 * math.sin((t - T_BALIK - 0.5) * 2 * math.pi * 3.2 + 0.6)
    P["img:tangan-ki"] = tangga(t, [(0, "tk-buka"), (T_BALIK + 0.35, "tk-buka"), (T_BICARA, "tk-tunjuk"),
                                    (T_BICARA + 1.4, "tk-buka"), (T_KAGET - 0.2, "tk-buka")])
    P["img:tangan-ka"] = tangga(t, [(0, "t-buka"), (T_BICARA + 1.5, "t-miring"), (T_KAGET - 0.2, "t-buka"),
                                    (T_TAWA + 0.7, "t-jempol"), (11.35, "t-buka")])
    # bicara: kepala mengangguk mengikuti kata, badan condong
    if bicara_aktif(t):
        P["kepala"] += 4 * math.sin((t - T_BICARA) * 2 * math.pi * 2.1)
        P["badan"] += 2 * math.sin((t - T_BICARA) * 2 * math.pi * 0.7)
    if T_BICARA + 1.6 <= t < T_KAGET - 0.4:  # "padahal…": angkat bahu, kepala miring
        P["kepala"] += -9 * seg(t, T_BICARA + 1.6, T_BICARA + 2.0)
        P["y"] -= 10 * seg(t, T_BICARA + 1.6, T_BICARA + 1.9)
    # wajah
    alis = tangga(t, [(0, "alis-netral"), (T_BALIK + 0.3, "alis-naik"), (T_BICARA + 0.2, "alis-netral"),
                      (T_BICARA + 1.7, "alis-heran"), (T_KAGET - 0.35, "alis-naik"), (T_TAWA, "alis-netral")])
    mata = tangga(t, [(0, "mata-buka"), (T_BALIK + 0.4, "mata-senang"), (T_BICARA, "mata-buka"),
                      (T_BICARA + 2.4, "mata-curiga"), (T_BICARA + 3.6, "mata-buka"), (T_KAGET - 0.35, "mata-kaget"),
                      (T_TAWA, "mata-senang"), (10.2, "mata-buka")])
    mulut = tangga(t, [(0, "mulut-netral"), (T_BALIK + 0.35, "mulut-senyum"), (T_BICARA, "mulut-netral"),
                       (T_KAGET - 0.35, "mulut-kaget"), (T_TAWA, "mulut-tawa"), (10.2, "mulut-senyum")])
    if bicara_aktif(t):
        mulut = mulut_bicara(t)
    if mata in ("mata-buka", "mata-curiga") and any(0 <= t - k < 0.12 for k in KEDIP):
        mata = "mata-pejam"
    P["img:alis"], P["img:mata"], P["img:mulut"] = alis, mata, mulut
    P["alis"] = 0
    # ---- kaget: antisipasi jongkok → lompat meregang → mendarat gepeng
    ta = T_KAGET - 0.35
    if ta <= t < T_KAGET + 1.0:
        if t < T_KAGET:
            u = seg(t, ta, T_KAGET)
            P["sy"], P["sx"] = 1 - 0.12 * u, 1 + 0.07 * u
            P["y"] += 0
        elif t < T_KAGET + 0.5:
            u = (t - T_KAGET) / 0.5
            P["y"] -= 150 * 4 * u * (1 - u)
            st = 0.12 * (1 - u) ** 1.5
            P["sy"], P["sx"] = 1 + st, 1 - st * 0.6
            P["kepala"] += -6 * math.sin(math.pi * u)
        else:
            u = seg(t, T_KAGET + 0.5, T_KAGET + 1.0)
            k = math.sin(math.pi * min(1, (t - T_KAGET - 0.5) / 0.3)) * (1 - u)
            P["sy"], P["sx"] = 1 - 0.14 * k, 1 + 0.08 * k
    # ---- tertawa: badan berguncang, kepala mendongak
    if T_TAWA <= t < 10.2:
        e = 1 - seg(t, 9.8, 10.2)
        P["y"] -= 7 * abs(math.sin((t - T_TAWA) * 2 * math.pi * 4)) * e
        P["kepala"] += -7 * e
        P["badan"] += -3 * e
    return view, P


def bayangan(img, x, lebar, angkat):
    """Elips bayangan di lantai; mengecil saat melompat."""
    k = max(0.45, 1 - angkat / 400)
    w, h = lebar * k, 46 * k
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(lay).ellipse((x - w / 2, KAKI_Y - h / 2 + 6, x + w / 2, KAKI_Y + h / 2 + 6), fill=(40, 20, 10, int(120 * k)))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(10)))


def frame(t):
    view, P = pose(t)
    xk = X_AKHIR + P.pop("_x", 0)
    tk = rig2d.render(P, view, kanvas=(1000, 1900), asal=(500, 1830))
    tk = tk.resize((round(tk.width * SKALA), round(tk.height * SKALA)), Image.LANCZOS)
    # kamera: dorong pelan + geser mengikuti tokoh saat masuk
    z = 1.28 + 0.12 * seg(t, 2.0, 12)
    cx = X_AKHIR - 70 * (1 - seg(t, 0, T_BALIK))
    f = BG.copy()
    bayangan(f, xk, 260, -P.get("y", 0) * SKALA)
    f.alpha_composite(tk, (round(xk - 500 * SKALA), round(KAKI_Y - 1830 * SKALA)))
    a = 1 / z
    f = f.transform((W, H), Image.AFFINE, (a, 0, cx - W / 2 * a, 0, a, 1250 - 1250 * a), Image.BICUBIC)
    return f.convert("RGB")


def audio(out):
    lap = [(S004 / "audio/narasi/narasi.wav", T_BICARA, 4.39, 0),
           (SFX / "footsteps-wood-fs557199.mp3", 0.1, 2.1, -10),
           (HSFX / "pop_mouth.mp3", T_BALIK + 0.15, 0.5, -8),
           (HSFX / "whoosh4.mp3", T_KAGET - 0.05, 0.6, -8),
           (HSFX / "thunk.mp3", T_KAGET + 0.48, 0.6, -6),
           (HSFX / "pop_bubble.mp3", T_TAWA + 0.75, 0.5, -8),
           (SFX / "room-tone-apartment-night-fs635732.mp3", 0, DUR, -26)]
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for p, *_ in lap:
        cmd += ["-i", str(p)]
    fc = []
    for i, (p, st, du, db) in enumerate(lap):
        fc.append(f"[{i}:a]atrim=0:{du},asetpts=PTS-STARTPTS,afade=t=out:st={max(0, du - 0.05)}:d=0.05,volume={db}dB,"
                  f"aformat=sample_rates=48000:channel_layouts=stereo,adelay={int(st * 1000)}:all=1[s{i}]")
    fc.append("".join(f"[s{i}]" for i in range(len(lap))) + f"amix=inputs={len(lap)}:normalize=0,apad,atrim=0:{DUR}[a]")
    subprocess.run(cmd + ["-filter_complex", ";".join(fc), "-map", "[a]", "-c:a", "pcm_s16le", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--still", type=float, nargs="*")
    ap.add_argument("--out", default=str(D / "uji-tokoh-animasi.mp4"))
    a = ap.parse_args()
    if a.still:
        ims = [frame(t).resize((360, 640)) for t in a.still]
        sh = Image.new("RGB", (360 * len(ims), 640))
        for i, im in enumerate(ims):
            sh.paste(im, (360 * i, 0))
        p = "/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/4eb06634-f71a-4c32-a18f-087db6ca6ce5/scratchpad/anim-still.jpg"
        sh.save(p, quality=88); print(p); return
    wav = D / "uji.wav"; audio(wav)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", str(wav), "-c:v", "libx264", "-crf", "18", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart", a.out], stdin=subprocess.PIPE)
    n = round(DUR * FPS)
    for i in range(n):
        p.stdin.write(frame(i / FPS).tobytes())
        if i % 60 == 0: print(f"{i}/{n}", flush=True)
    p.stdin.close(); p.wait(); wav.unlink()
    print("SELESAI", a.out)


if __name__ == "__main__":
    main()
