"""Build index.html, compositions/chrome.html and compositions/captions.html
from script.json + assets/vo/words.json.  Scene art lives in compositions/s1..s4.html (hand-written).

Usage: python3 tools/build.py
"""
import html, json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
cfg = json.loads((ROOT / "script.json").read_text())
words = json.loads((ROOT / "assets/vo/words.json").read_text())

W, H = 1080, 1920
VO_LEAD = 0.25      # seconds of picture before the voice starts in each scene
TAIL = 0.55         # seconds after the voice ends before the next scene
END_HOLD = 1.6      # extra hold on the last scene
BRAND = cfg.get("brand", "NAMA KANAL")
PART = cfg.get("part", "PART 1")

# ---------- timing ----------
timing, t = [], 0.0
for i, s in enumerate(cfg["scenes"]):
    ws = words[s["id"]]
    dur = VO_LEAD + ws[-1]["end"] + TAIL + s.get("hold", 0) + (END_HOLD if i == len(cfg["scenes"]) - 1 else 0)
    dur = round(dur, 2)
    timing.append({"id": s["id"], "start": round(t, 2), "dur": dur, "vo": round(t + VO_LEAD, 2)})
    t += dur
TOTAL = round(t, 2)

# ---------- captions: absolute word list + groups ----------
abs_words = []
for s, tm in zip(cfg["scenes"], timing):
    for j, w in enumerate(words[s["id"]]):
        abs_words.append({"text": w["text"], "start": round(tm["vo"] + w["start"], 3),
                          "end": round(tm["vo"] + w["end"], 3), "scene": s["id"]})

groups, cur = [], []
for i, w in enumerate(abs_words):
    cur.append(i)
    nxt = abs_words[i + 1] if i + 1 < len(abs_words) else None
    chars = sum(len(abs_words[k]["text"]) + 1 for k in cur)
    hard = (nxt is None or nxt["scene"] != w["scene"] or re.search(r"[.,!?]$", w["text"])
            or (nxt["start"] - w["end"]) >= 0.15)
    soft = len(cur) >= 4 or chars >= 24
    if soft and not hard:
        # never strand one word at a sentence end, never break right after a function word
        orphan = re.search(r"[.,!?]$", nxt["text"]) and len(cur) < 5
        function_word = w["text"].lower() in {"ke", "di", "dan", "yang", "dari", "untuk", "pada"}
        if (orphan or function_word) and chars < 32:
            soft = False
    if hard or soft:
        groups.append(cur)
        cur = []
cap_groups = []
for gi, g in enumerate(groups):
    start = abs_words[g[0]]["start"] - 0.06
    nxt_start = abs_words[groups[gi + 1][0]]["start"] - 0.06 if gi + 1 < len(groups) else TOTAL
    end = min(abs_words[g[-1]]["end"] + 0.45, nxt_start - 0.02)
    cap_groups.append({"w": g, "start": round(start, 3), "end": round(end, 3)})

# ---------- helpers ----------
COLORS = {"red": "var(--red)", "yellow": "var(--yellow)", "blue": "var(--blue)"}


def title_html(parts, sid):
    out, k = [], 0
    for p in parts:
        if isinstance(p, str):
            segs, color = p, None
        else:
            segs, color = p["hl"], COLORS[p["color"]]
        for word in segs.split():
            style = f' style="color:{color}"' if color else ""
            out.append(f'<span class="tw" id="{sid}-tw{k}"{style}>{html.escape(word)}</span>')
            k += 1
    return " ".join(out), k


# ---------- chrome.html ----------
title_blocks, chrome_js = [], []
for i, (s, tm) in enumerate(zip(cfg["scenes"], timing)):
    th, n = title_html(s["title"], s["id"])
    tag = (f'<div class="tag" id="{s["id"]}-tag">{html.escape(s["tag"])}</div>' if s.get("tag") else "")
    title_blocks.append(
        f'<div class="tblock" id="{s["id"]}-tb">\n'
        f'  <div class="kicker" id="{s["id"]}-kick">{html.escape(s["kicker"])}</div>\n'
        f'  <h1 class="title">{th}</h1>\n  {tag}\n</div>')
    a, b = tm["start"], tm["start"] + tm["dur"]
    first = i == 0
    chrome_js.append(f"""
  // {s['id']}: {a:.2f}s – {b:.2f}s
  tl.set("#{s['id']}-tb", {{ opacity: 1, visibility: "visible" }}, {a if not first else 0});
  tl.fromTo("#{s['id']}-kick", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25, ease: "power2.out" }}, {a + (0.05 if not first else 0)});
  tl.fromTo("#{s['id']}-tb .tw", {{ opacity: {1 if first else 0}, filter: "blur({0 if first else 8}px)" }},
            {{ opacity: 1, filter: "blur(0px)", duration: 0.16, ease: "power3.out", stagger: 0.07 }}, {a + 0.1});""")
    if s.get("tag"):
        chrome_js.append(f"""  tl.fromTo("#{s['id']}-tag", {{ opacity: 0, y: 8 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "expo.out" }}, {a + 0.5});""")
    if i < len(cfg["scenes"]) - 1:
        chrome_js.append(f"""  tl.to("#{s['id']}-tb", {{ opacity: 0, filter: "blur(8px)", duration: 0.18, ease: "power2.in" }}, {b - 0.2:.2f});
  tl.set("#{s['id']}-tb", {{ visibility: "hidden" }}, {b:.2f});""")

chrome = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    #chrome-top {{ position: absolute; left: 0; top: 0; width: 100%; height: 470px;
      background: linear-gradient(180deg, rgba(9,12,22,0.96) 0%, rgba(9,12,22,0.82) 52%, rgba(9,12,22,0) 100%); }}
    #chrome-row {{ position: absolute; left: 60px; right: 60px; top: 186px; height: 40px;
      display: flex; align-items: center; gap: 18px; }}
    #chrome-part {{ background: var(--red-deep); color: #fff; font: 700 26px/1 var(--mono);
      letter-spacing: 0.12em; padding: 9px 14px 8px; border-radius: 7px; }}
    #chrome-brand {{ margin-left: auto; color: #e9e9ec; font: 700 26px/1 var(--mono); letter-spacing: 0.06em;
      display: flex; align-items: center; gap: 12px; }}
    #chrome-brand i {{ width: 14px; height: 14px; border-radius: 3px; background: var(--yellow); display: block; }}
    .tblock {{ position: absolute; left: 60px; right: 60px; top: 186px; opacity: 0; visibility: hidden; }}
    .kicker {{ position: absolute; left: 170px; top: 0; height: 44px; display: flex; align-items: center;
      color: #8f95a6; font: 500 26px/1 var(--mono); letter-spacing: 0.16em; }}
    .title {{ position: absolute; left: 0; top: 60px; margin: 0; color: #f4f4f6; white-space: nowrap;
      font: 700 68px/1.1 var(--sans); letter-spacing: -0.02em; }}
    .tw {{ display: inline-block; }}
    .tag {{ position: absolute; left: 0; top: 156px; background: #5c3d0c; border: 2px solid #a8782a;
      color: #f6dfa8; font: 700 24px/1 var(--mono); letter-spacing: 0.14em; padding: 10px 18px 9px; border-radius: 999px; }}
  </style>
  <div id="root" data-composition-id="chrome" data-width="{W}" data-height="{H}">
    <div id="chrome-row">
      <div id="chrome-part">{html.escape(PART)}</div>
      <div id="chrome-brand"><i></i><span data-var-text="brand">{html.escape(BRAND)}</span></div>
    </div>
    {chr(10).join(title_blocks)}
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
  {''.join(chrome_js)}
  tl.set({{}}, {{}}, {TOTAL});
  window.__timelines["chrome"] = tl;
  </script>
</template>
"""
(ROOT / "compositions/chrome.html").write_text(chrome)

# ---------- captions.html ----------
grp_html, cap_js = [], []
for gi, g in enumerate(cap_groups):
    spans = " ".join(
        f'<span class="cw" id="cw{k}"><b id="cwb{k}"></b><span id="cwt{k}">{html.escape(abs_words[k]["text"])}</span></span>'
        for k in g["w"])
    grp_html.append(f'    <div class="cg" id="cg{gi}"><div class="cline">{spans}</div></div>')
    cap_js.append(f"""
  tl.set("#cg{gi}", {{ visibility: "visible" }}, {g['start']});
  tl.fromTo("#cg{gi}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.14, ease: "power3.out" }}, {g['start']});""")
    for n, k in enumerate(g["w"]):
        w = dict(abs_words[k])
        w["end"] = abs_words[g["w"][n + 1]]["start"] if n + 1 < len(g["w"]) else g["end"] - 0.12
        cap_js.append(
            f'  tl.fromTo("#cwb{k}", {{ opacity: 0, scale: 0.86 }}, {{ opacity: 1, scale: 1, duration: 0.09, ease: "power3.out" }}, {w["start"]});\n'
            f'  tl.fromTo("#cwt{k}", {{ color: "#8b8f9b" }}, {{ color: "#16140c", duration: 0.06 }}, {w["start"]});\n'
            f'  tl.to("#cwb{k}", {{ opacity: 0, duration: 0.08, ease: "power2.in" }}, {w["end"]});\n'
            f'  tl.to("#cwt{k}", {{ color: "#ffffff", duration: 0.08 }}, {w["end"]});')
    cap_js.append(f"""  tl.to("#cg{gi}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {g['end'] - 0.1:.3f});
  tl.set("#cg{gi}", {{ opacity: 0, visibility: "hidden" }}, {g['end']});""")

captions = f"""<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cg {{ position: absolute; left: 0; width: 100%; top: 1238px; display: flex; justify-content: center;
      opacity: 0; visibility: hidden; overflow: visible; }}
    .cline {{ max-width: 880px; display: flex; flex-wrap: wrap; justify-content: center; gap: 2px 0;
      background: rgba(18,18,24,0.86); border-radius: 12px; padding: 8px 10px; box-shadow: 0 8px 30px rgba(0,0,0,0.35); }}
    .cw {{ position: relative; display: inline-block; padding: 4px 7px 6px; font: 700 50px/1.12 var(--sans);
      letter-spacing: -0.01em; }}
    .cw b {{ position: absolute; inset: 2px 2px; background: var(--yellow); border-radius: 8px; opacity: 0; }}
    .cw span {{ position: relative; color: #8b8f9b; }}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
{chr(10).join(grp_html)}
  </div>
  <script>
  const tl = gsap.timeline({{ paused: true }});
  {''.join(cap_js)}
  tl.set({{}}, {{}}, {TOTAL});
  window.__timelines["captions"] = tl;
  </script>
</template>
"""
(ROOT / "compositions/captions.html").write_text(captions)

# ---------- index.html ----------
scene_hosts = "\n".join(
    f'      <div id="{tm["id"]}" class="clip" data-composition-id="{tm["id"]}" data-composition-src="compositions/{tm["id"]}.html"'
    f' data-start="{tm["start"]}" data-duration="{tm["dur"]}" data-track-index="1" data-track-kind="graphics"'
    f' data-width="{W}" data-height="{H}" style="z-index:1"></div>' for tm in timing)
def media_len(path):
    import os, subprocess
    ff = os.environ.get("FFMPEG", "ffmpeg")
    out = subprocess.run([ff, "-i", str(path)], capture_output=True, text=True).stderr
    h, m, s = re.search(r"Duration: (\d+):(\d+):([\d.]+)", out).groups()
    return round(int(h) * 3600 + int(m) * 60 + float(s), 2)


vo_clips = "\n".join(
    f'      <audio id="vo-{tm["id"]}" class="clip" src="assets/vo/{tm["id"]}.mp3" data-start="{tm["vo"]}" data-duration="{min(media_len(ROOT / "assets/vo" / (tm["id"] + ".mp3")), round(tm["start"] + tm["dur"] - tm["vo"], 2))}" data-track-index="{10 + i % 2}" data-volume="1"></audio>'
    for i, tm in enumerate(timing))
sfx = cfg.get("_sfx", [])  # [{id, src, start | scene+at, dur, media_start, volume, fade_in, fade_out}]
tmap = {tm["id"]: tm for tm in timing}
for x in sfx:
    if "scene" in x:   # scene-relative: survives retiming
        x["start"] = round(tmap[x["scene"]]["start"] + x["at"], 3)
    if x.get("to_end"):
        x["dur"] = round(TOTAL - x["start"], 2)
    avail = media_len(ROOT / x["src"]) - x.get("media_start", 0)
    x["dur"] = round(min(x["dur"], avail - 0.01), 2)   # never ask for more than the file holds
sfx_clips = "\n".join(
    f'      <audio id="{x["id"]}" class="clip" src="{x["src"]}" data-start="{x["start"]}" data-duration="{x["dur"]}" data-media-start="{x.get("media_start", 0)}"'
    f' data-track-index="{13 + i}" data-volume="{x.get("volume", 0.6)}" data-fade-in="{x.get("fade_in", 0)}" data-fade-out="{x.get("fade_out", 0.2)}"></audio>'
    for i, x in enumerate(sfx))
music = cfg.get("_music")
music_clip = (f'      <audio id="music" class="clip" src="{music["src"]}" data-start="0" data-duration="{TOTAL}" data-media-start="{music.get("offset", 0)}"'
              f' data-track-index="12" data-volume="{music.get("volume", 0.14)}" data-fade-in="0.8" data-fade-out="1.5"></audio>') if music else ""

index = f"""<!doctype html>
<html lang="id" data-resolution="portrait"
  data-composition-variables='[{{"id":"brand","type":"string","label":"Nama kanal","default":"{BRAND}"}}]'>
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      @font-face {{ font-family: "Amiri"; src: url("assets/fonts/amiri-arabic.woff2") format("woff2"); font-weight: 400; }}
      :root {{
        --ground: #090c16; --ink: #f4f4f6;
        --red: #ff4b3e; --red-deep: #c8202a; --yellow: #f7d548; --blue: #79aefc;
        --sans: "Poppins", sans-serif; --mono: "JetBrains Mono", monospace; --arabic: "Amiri", serif;
      }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: var(--ground); }}
      #root {{ width: 100%; height: 100%; position: relative; font-family: var(--sans); }}
      #bg {{ position: absolute; inset: 0; background: var(--ground); z-index: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="bg"></div>
{scene_hosts}
      <div id="chrome" class="clip" data-composition-id="chrome" data-composition-src="compositions/chrome.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:5"></div>
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:6"></div>
{vo_clips}
{music_clip}
{sfx_clips}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""
(ROOT / "index.html").write_text(index)
(ROOT / "timing.json").write_text(json.dumps({"total": TOTAL, "scenes": timing}, indent=1))
print("total", TOTAL)
for tm in timing:
    print(tm)
print(len(cap_groups), "caption groups:", " | ".join(" ".join(abs_words[k]["text"] for k in g["w"]) for g in cap_groups))
