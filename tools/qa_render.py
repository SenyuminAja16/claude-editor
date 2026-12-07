"""Post-render QA gate for 9:16 shorts (TikTok, YouTube Shorts, FB/IG Reels) and 16:9 long videos (auto-detected).

  python3 tools/qa_render.py renders/video.mp4 [--at 1.5,7,12] [--frames 6] [--max-dur 90]

Checks (FAIL = must fix, WARN = look at it):
  16:9      1920x1080, 3-780 s (gara-gara long: 480-720 s), + visual tempo: changes/min (ffmpeg scene>0.15) and longest still (target 4-8 s)
  spec      1080x1920, H.264 yuv420p, constant 24-60 fps, AAC stereo 48 kHz, 3-120 s (warn >90 s: FB Reels API; v2 target 45-60 s), keyframe gap <= 5 s, faststart,
            + visual tempo: changes per 10 s >= 2 and longest still <= 5 s (Shorts v2)
  loudness  integrated -14 LUFS (+-1 ok, +-2 warn), true peak <= -1 dBTP
  spikes    100 ms windows whose sample peak is >= 5 dB above the video's median peak (SFX louder than narration?) — listen there
  black     black stretches >= 0.3 s (a black first frame also makes a bad thumbnail)
  silence   silent stretches >= 1.0 s below -45 dB (dead air)
Writes <video>.qa.json and <video>.qa.png (frames with the platform UI safe zones shaded red).
Exit code 1 when anything FAILs.
"""
import argparse, json, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
# Conservative union of TikTok / Reels / Shorts overlays (no platform publishes one for organic posts):
# top bar, bottom caption + username + music strip, right action-button rail (lower half only), thin left margin.
SAFE = dict(top=130, bottom=480, right=150, right_from=700, left=40,
            sisi=100)   # sisi: kiri-kanan terpotong saat Short diperbesar penuh layar di HP 19,5:9/20:9 (iPhone 14 Pro ±97 px)
# 16:9 (YouTube watch page): bottom progress bar/controls + end-screen-free margins; set by use_landscape()
SAFE_WIDE = dict(top=60, bottom=150, right=60, right_from=60, left=60, sisi=0)


def use_landscape():
    global W, H, SAFE
    W, H, SAFE = 1920, 1080, SAFE_WIDE


def tempo(path, thr=0.15):
    """Visual changes = same method as research (reports/Video panjang Turis Apes.md): 144p, select='gt(scene,0.15)'
    (Kok Bisa? 6.7-10.7/min on this pass). Returns change timestamps."""
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-an", "-vf",
               f"scale=-2:144,select='gt(scene,{thr})',showinfo", "-f", "null", "-"]).stderr
    return [float(x) for x in re.findall(r"pts_time:([\d.]+)", err)]


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)


def probe(path):
    out = run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", str(path)])
    return json.loads(out.stdout)


def frac(s):
    a, b = (s.split("/") + ["1"])[:2]
    return float(a) / float(b) if float(b) else 0.0


def keyframe_gap(path):
    out = run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey",
               "-show_entries", "frame=pts_time", "-of", "csv=p=0", str(path)]).stdout
    ts = [float(x) for x in re.findall(r"\d+\.\d+", out)]
    return max((b - a for a, b in zip(ts, ts[1:])), default=0.0), len(ts)


def faststart(path):
    with open(path, "rb") as f:
        head = f.read(1 << 16)
    m, d = head.find(b"moov"), head.find(b"mdat")
    return m != -1 and (d == -1 or m < d)


def loudness(path):
    err = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-af",
               "loudnorm=I=-14:TP=-1:LRA=11:print_format=json", "-f", "null", "-"]).stderr
    j = json.loads(err[err.rindex("{"): err.rindex("}") + 1])
    return float(j["input_i"]), float(j["input_tp"]), float(j["input_lra"])


def detect(path, vf=None, af=None):
    args = ["ffmpeg", "-hide_banner", "-nostats", "-i", str(path)]
    args += ["-vf", vf, "-an"] if vf else ["-af", af, "-vn"]
    err = run(args + ["-f", "null", "-"]).stderr
    if vf:
        return [(float(a), float(b)) for a, b in re.findall(r"black_start:([\d.]+) black_end:([\d.]+)", err)]
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", err)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", err)]
    return list(zip(starts, ends + [None] * (len(starts) - len(ends))))


def spikes(path, over=5.0):
    """Loud transients: per-100 ms sample peak vs the median peak of the whole mix. Loudness (400 ms) hides short hits
    like a thumbtack or a bottle drop, peaks do not. Returns [(start_s, peak_dBFS, dB_over_median)] grouped within 0.3 s."""
    out = run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(path), "-vn", "-af",
               "aresample=48000,asetnsamples=n=4800:p=0,astats=metadata=1:reset=1:measure_overall=Peak_level:measure_perchannel=none,"
               "ametadata=print:key=lavfi.astats.Overall.Peak_level:file=-", "-f", "null", "-"]).stdout
    v = [(float(t), float(p)) for t, p in re.findall(r"pts_time:([\d.]+)\s*\nlavfi.astats.Overall.Peak_level=(-?[\d.]+)", out)]
    if not v:
        return []
    med = sorted(p for _, p in v)[len(v) // 2]
    hits, last = [], None
    for t, p in v:
        if p - med >= over:
            if last is not None and t - last <= 0.3:
                if p > hits[-1][1]:
                    hits[-1] = (hits[-1][0], p, p - med)
            else:
                hits.append((t, p, p - med))
            last = t
    return hits


def sheet(path, times, out):
    tiles = []
    for t in times:
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t:.3f}", "-i", str(path), "-frames:v", "1",
                            "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True)
        if not r.stdout:
            continue
        from io import BytesIO
        im = Image.open(BytesIO(r.stdout)).convert("RGBA").resize((W, H))
        ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        red = (255, 40, 40, 70)
        d.rectangle([0, 0, W, SAFE["top"]], fill=red)
        d.rectangle([0, H - SAFE["bottom"], W, H], fill=red)
        d.rectangle([W - SAFE["right"], SAFE["right_from"], W, H - SAFE["bottom"]], fill=red)
        d.rectangle([0, SAFE["top"], SAFE["left"], H - SAFE["bottom"]], fill=red)
        if SAFE.get("sisi"):                                  # pinggir yang hilang di HP panjang: garis putus jingga
            for x in (SAFE["sisi"], W - SAFE["sisi"]):
                for y in range(0, H, 40):
                    d.line([(x, y), (x, y + 22)], fill=(255, 160, 40, 255), width=3)
        d.line([(SAFE["left"], SAFE["top"]), (W, SAFE["top"]), (W, SAFE["right_from"]),
                (W - SAFE["right"], SAFE["right_from"]), (W - SAFE["right"], H - SAFE["bottom"]),
                (SAFE["left"], H - SAFE["bottom"]), (SAFE["left"], SAFE["top"])], fill=(255, 60, 60, 255), width=4)
        im = Image.alpha_composite(im, ov)
        ImageDraw.Draw(im).text((24, H - 70), f"t={t:.2f}s", fill=(255, 255, 255, 255),
                                font=ImageFont.load_default(size=48))
        tw, th = (640, 360) if W > H else (360, 640)
        tiles.append(im.resize((tw, th)).convert("RGB"))
    tw, th = (640, 360) if W > H else (360, 640)
    cols = min(len(tiles), 4) or 1
    rows = (len(tiles) + cols - 1) // cols
    canvas = Image.new("RGB", (cols * tw + (cols + 1) * 12, rows * th + (rows + 1) * 12), (24, 24, 28))
    for i, im in enumerate(tiles):
        canvas.paste(im, (12 + (i % cols) * (tw + 12), 12 + (i // cols) * (th + 12)))
    canvas.save(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--at", help="comma-separated seconds for the safe-zone sheet (default: evenly spaced)")
    ap.add_argument("--frames", type=int, default=8)
    ap.add_argument("--max-dur", type=float, default=None, help="9:16: owner max 120 s (2026-11-07; FB Reels API 90 s = warn) · 16:9: 780 s")
    a = ap.parse_args()
    path = pathlib.Path(a.video)
    res = []  # (status, check, detail)
    add = lambda s, c, d: res.append((s, c, d))

    p = probe(path)
    v = next((s for s in p["streams"] if s["codec_type"] == "video"), None)
    au = next((s for s in p["streams"] if s["codec_type"] == "audio"), None)
    dur = float(p["format"]["duration"])
    wide = bool(v) and v["width"] > v["height"]
    if wide:
        use_landscape()
    a.max_dur = a.max_dur or (780.0 if wide else 120.0)
    if not v:
        add("FAIL", "video", "no video stream")
    else:
        add("OK" if (v["width"], v["height"]) == (W, H) else "FAIL", "resolution", f'{v["width"]}x{v["height"]}')
        add("OK" if v["codec_name"] == "h264" else "FAIL", "video codec", v["codec_name"])
        add("OK" if v.get("pix_fmt") == "yuv420p" else "FAIL", "pixel format", v.get("pix_fmt"))
        r, avg = frac(v["r_frame_rate"]), frac(v["avg_frame_rate"])
        add("OK" if 24 <= r <= 60 else "FAIL", "fps", f"{r:g}")
        add("OK" if abs(r - avg) < 0.05 else "WARN", "constant fps", f"r={r:g} avg={avg:.3f}")
        gap, nk = keyframe_gap(path)
        add("OK" if gap <= 5.0 else "WARN", "keyframe gap", f"max {gap:.2f}s ({nk} keyframes)")
    if not au:
        add("FAIL", "audio", "no audio stream")
    else:
        add("OK" if au["codec_name"] == "aac" else "FAIL", "audio codec", au["codec_name"])
        add("OK" if au["sample_rate"] == "48000" else "WARN", "sample rate", au["sample_rate"])
        add("OK" if au.get("channels") == 2 else "WARN", "channels", au.get("channels"))
    if wide:   # video panjang v1 (series/panjang.md): 600-840 s, batas keras 900 s
        add("OK" if 480 <= dur <= 720 else ("WARN" if 3 <= dur <= a.max_dur else "FAIL"), "duration",
            f"{dur:.2f}s (target 480-720 s, limit {a.max_dur:g} s; channels/gara-gara/series/panjang.md)")
        ts = tempo(path)
        gaps = [(b - a_, a_) for a_, b in zip([0.0] + ts, ts + [dur])]
        g, at = max(gaps, default=(dur, 0.0))
        per_min = len(ts) / (dur / 60) if dur else 0
        add("OK" if per_min >= 8 else "WARN", "visual tempo", f"{per_min:.1f} changes/min (target 8-14; ffmpeg scene>0.15 at 144p, Kok Bisa? 6.7-10.7)")
        add("OK" if g <= 8 else "WARN", "longest still", f"{g:.1f}s from {at:.1f}s (max 8 s)")
    else:
        add("OK" if 3 <= dur <= 90 else ("WARN" if dur <= a.max_dur else "FAIL"), "duration",
            f"{dur:.2f}s (limit 3-{a.max_dur:g}s; >90 s may not post as a Facebook Reel via API)")
        # Shorts v2 (reports/Monetisasi YouTube Facebook Turis Apes.md): 0/10 high performer > 62 s; ganti komposisi tiap <= 5 s (2.0-3.2 per 10 s)
        add("OK" if 45 <= dur <= 60 else "WARN", "shorts length", f"{dur:.1f}s (target 45-60 s, hard 60 s; channels/gara-gara/series/shorts.md)")
        ts = tempo(path)
        gaps = [(b - a_, a_) for a_, b in zip([0.0] + ts, ts + [dur])]
        g, at = max(gaps, default=(dur, 0.0))
        per10 = len(ts) / (dur / 10) if dur else 0
        add("OK" if per10 >= 2 else "WARN", "visual tempo", f"{per10:.1f} changes/10 s (target >= 2; high performers 2.0-3.2, 001 Finlandia 0.1)")
        add("OK" if g <= 5 else "WARN", "longest still", f"{g:.1f}s from {at:.1f}s (max 5 s)")
    add("OK" if faststart(path) else "WARN", "faststart", "moov before mdat" if faststart(path) else "moov at end")

    if au:
        i, tp, lra = loudness(path)
        add("OK" if abs(i + 14) <= 1 else "WARN" if abs(i + 14) <= 2 else "FAIL", "loudness", f"{i:.1f} LUFS (target -14)")
        add("OK" if tp <= -1.0 else "FAIL", "true peak", f"{tp:.1f} dBTP (max -1)")
        add("OK", "loudness range", f"{lra:.1f} LU")
        sil = [(s, e if e is not None else dur) for s, e in detect(path, af="silencedetect=noise=-45dB:d=1.0")]
        add("OK" if not sil else "WARN", "silence", ", ".join(f"{s:.1f}-{e:.1f}s" for s, e in sil) or "none")
        sp = spikes(path)
        add("OK" if not sp else "WARN", "loud spikes",
            (", ".join(f"{t:.1f}s (+{d:.1f} dB)" for t, p, d in sorted(sp, key=lambda x: -x[2])[:8])
             + " — listen: SFX louder than the narration?") if sp else "none")
    blk = detect(path, vf="blackdetect=d=0.3:pix_th=0.10")
    add("OK" if not blk else "WARN", "black frames", ", ".join(f"{s:.1f}-{e:.1f}s" for s, e in blk) or "none")
    if blk and blk[0][0] < 0.05:
        add("WARN", "first frame", "starts black: bad thumbnail / feed preview")

    times = ([float(x) for x in a.at.split(",")] if a.at
             else [dur * (k + 0.5) / a.frames for k in range(a.frames)])
    png = path.with_suffix(".qa.png")
    sheet(path, times, png)

    width = max(len(c) for _, c, _ in res)
    for s, c, d in res:
        print(f"{ {'OK': '✅', 'WARN': '⚠️ ', 'FAIL': '❌'}[s]} {c:<{width}}  {d}")
    fails = sum(s == "FAIL" for s, _, _ in res); warns = sum(s == "WARN" for s, _, _ in res)
    print(f"\n{'FAIL' if fails else 'PASS'}: {fails} fail, {warns} warn  ·  safe-zone sheet: {png}")
    path.with_suffix(".qa.json").write_text(json.dumps(
        {"video": str(path), "result": "FAIL" if fails else "PASS",
         "checks": [{"status": s, "check": c, "detail": str(d)} for s, c, d in res], "sheet": str(png)}, indent=1))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
