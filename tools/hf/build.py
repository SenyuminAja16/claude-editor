#!/usr/bin/env python3
"""Shared HyperFrames build for every video (all pillars/series).

Usage:  python3 tools/hf/build.py <composition-dir> id|en [--voice id-ardi] [--quiet]

Reads   <comp>/script.json, <comp>/assets/vo/<set>/words.json (optional: scenes without narration use "dur"),
        <comp>/sfx.json, series theme channels/<pilar>/assets/<seri>/theme.py, channel.json (handle).
Writes  <comp>/index.html, compositions/*.html, build-<lang>.json (timing + caption groups for SRT/upload).

script.json (keys used here):
  episode, series, country {iso2, num, lat, lon, name_id, name_en}, voices, brand? (override), stamp? {id, en},
  order {id: [...], en: [...]}, music? (file in assets/music), globe_from? [lat, lon]
  scenes[]: {id, lang?, type?, p?, vo {id, en}, say?, text {id, en, <key>_id, <key>_en}, hold?, dur?}
     type = title|compare|counter|timeline|list|map|world|doc|outro (tools/hf/scenes.py) or "globe" (root Three.js),
     no type = hand-written src/<id>.html with {{T}}, {{D}}, {{KEY}}, {{PELANCONG ...}}, {{PERSON ...}},
     {{STAMP ...}}, {{FLAG iso2, x, y, w}}, {{ICON "set:name", x, y, size[, color]}}, {{STAMP1}}/{{STAMP2}}.
     Typed scenes pick a layout variant + entrance per episode (deterministic); force with p.v / p.enter.
"""
import argparse, html, json, pathlib, re, runpy, shutil, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / "tools"))
sys.path.insert(0, str(HERE))
from characters import humaaan, recolor  # noqa: E402
import scenes as SC  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("comp")
ap.add_argument("lang", choices=["id", "en"])
ap.add_argument("--voice", "--idvoice", dest="voice", default=None, help="voice set for ID (default: first id* set)")
ap.add_argument("--quiet", action="store_true")
a = ap.parse_args()
ROOT = pathlib.Path(a.comp).resolve()
LANG = a.lang
cfg = json.loads((ROOT / "script.json").read_text())
if LANG == "id":
    VSET = a.voice or cfg.get("default_voice", {}).get("id") or next((k for k in cfg["voices"] if k.startswith("id")), "id")
else:
    VSET = "en"

PILAR = REPO / "channels" / cfg["pillar"] if cfg.get("pillar") else ROOT.parents[2]
THEME = runpy.run_path(str(PILAR / "assets" / cfg["series"] / "theme.py"))["THEME"]
# kulit visual lepas dari bahasa (keputusan 2026-11-09: fokus channel ID, kulit eks-EN dipakai seri ID):
# script.json "skin" > tema seri "skin" (string, atau {"id": ...} per bahasa) > kunci bahasa. Kunci kulit = "id" | "en".
_pick = lambda v: v.get(LANG) if isinstance(v, dict) else v
SKIN_KEY = _pick(cfg.get("skin")) or _pick(THEME.get("skin")) or LANG
if SKIN_KEY not in THEME["skins"]:
    sys.exit(f"kulit '{SKIN_KEY}' tidak ada di tema {cfg['series']} (pilihan: {list(THEME['skins'])})")
SKIN = THEME["skins"][SKIN_KEY]
C = THEME["colors"]
chan = next((json.loads(p.read_text()) for p in PILAR.glob("*/channel.json") if json.loads(p.read_text())["language"] == LANG), {})
brand = {"kicker": SC.Ctx(LANG, C, "").L(THEME.get("kicker", "")), "handle": chan.get("handle", "")}
brand.update(cfg.get("brand", {}).get(LANG, {}))
COUNTRY = cfg.get("country", {})
ISO2 = COUNTRY.get("iso2", "").lower()
cx = SC.Ctx(LANG, C, SKIN.get("stamp", THEME.get("stamp", "ring")), seed=str(cfg["episode"]), icon_set=SKIN.get("icon_set"))
cx.outro = THEME.get("outro")  # bentuk penutup per seri (scenes.OUTRO_KINDS); default ikut jenis lencana
cx.world = THEME.get("world")  # gaya peta dunia 2D per seri: atlas | dossier | radar (scenes.t_world)

wfile = ROOT / "assets/vo" / VSET / "words.json"
words = json.loads(wfile.read_text()) if wfile.exists() else {}
LEAD, TAIL, END_HOLD = 0.2, 0.3, 1.8
# format kanvas: script.json "format" = "9:16" (Shorts, default) | "16:9" (video panjang, 2026-11-11)
FMT = cfg.get("format", "9:16")
W, H = {"9:16": (1080, 1920), "16:9": (1920, 1080)}.get(FMT, (1080, 1920))
WIDE = W > H

# ---------- scenes for this language (own order, own timing) ----------
SCN = {x["id"]: x for x in cfg["scenes"] if x.get("lang", LANG) == LANG}
cfg["scenes"] = [SCN[i] for i in cfg.get("order", {}).get(LANG, list(SCN))]
timing, t = [], 0.0
for i, s in enumerate(cfg["scenes"]):
    w = words.get(s["id"])
    speech = w[-1]["end"] if w else float(s.get("dur", 3.0)) - LEAD - TAIL
    dur = round(LEAD + speech + TAIL + s.get("hold", 0) + (END_HOLD if i == len(cfg["scenes"]) - 1 else 0), 2)
    timing.append({"id": s["id"], "start": round(t, 2), "dur": dur})
    t += dur
TOTAL = round(t, 2)
T = {x["id"]: x for x in timing}
missing_vo = [s["id"] for s in cfg["scenes"] if s["id"] not in words]

# ---------- characters ----------
HAT = ('<g class="hat"><path d="M150 72 C150 30 238 28 240 72 Z" fill="#E9B949" stroke="#14213D" stroke-width="5" '
       'stroke-linejoin="round"/><path d="M128 76 C150 62 240 62 262 76 C248 86 142 86 128 76 Z" fill="#D9A53A" '
       'stroke="#14213D" stroke-width="5" stroke-linejoin="round"/></g>')
PACK = ('<g class="pack"><rect x="118" y="150" width="62" height="118" rx="20" fill="#E4572E" stroke="#14213D" '
        'stroke-width="5"/><rect x="126" y="200" width="46" height="34" rx="8" fill="#c94a25" stroke="#14213D" '
        'stroke-width="4"/></g>')


def strip_ids(svg):
    return re.sub(r'\sid="[^"]*"', "", svg)


def pelancong(pid, x, y, h=430, flip=False, pose="walk"):
    bottom = {"walk": "SkinnyJeansWalk", "stand": "SkinnyJeans"}.get(pose, "SkinnyJeans")
    torso = {"point": "PointingUp"}.get(pose, "Jacket")
    svg = recolor(humaaan("Short", torso, bottom), {"#2B44FF": "#2A9D8F", "#1F28CF": "#21867a", "#2F3676": "#14213D", "#191847": "#14213D"})
    inner = strip_ids(svg[svg.index(">") + 1: svg.rindex("</svg>")])
    w = h * 380 / 480
    flip_g = ('<g transform="translate(380,0) scale(-1,1)">', "</g>") if flip else ("", "")
    return (f'<svg id="{pid}" x="{x - w / 2:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h}" viewBox="0 0 380 480" '
            f'overflow="visible">{flip_g[0]}{PACK}{inner}{HAT}{flip_g[1]}</svg>')


def person(pid, x, y, h, head="Short2", torso="LongSleeve", bottom="SkinnyJeans", shirt="#3d6fd6", flip=False):
    svg = recolor(humaaan(head, torso, bottom), {"#2B44FF": shirt, "#1F28CF": shirt, "#2F3676": "#14213D", "#191847": "#14213D"})
    inner = strip_ids(svg[svg.index(">") + 1: svg.rindex("</svg>")])
    w = h * 380 / 480
    if flip:
        inner = f'<g transform="translate(380,0) scale(-1,1)">{inner}</g>'
    return f'<svg id="{pid}" x="{x - w / 2:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h}" viewBox="0 0 380 480" overflow="visible">{inner}</svg>'


def stamp(sid, cx_, cy, r, line1, line2, rot=-8, kind=None):
    return SC.stamp(cx, sid, cx_, cy, r, line1, line2, rot, flag=ISO2 or None, kind=kind)


def flag(iso2, x, y, w, rot=0):
    ensure_flag(iso2)
    return SC.flag(cx, iso2, x, y, w, rot)


def icon(spec, x, y, size, color=None, gid=None, rot=0):
    return cx.icon(spec, x, y, size, color, gid, rot)


def ensure_flag(iso2):
    dst = ROOT / "assets/flags" / f"{iso2}.svg"
    if iso2 and not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy(REPO / "library/flags/4x3" / f"{iso2}.svg", dst)


ensure_flag(ISO2)

# ---------- stamp text ----------
EP = cfg["episode"]
G = next((x for x in cfg["scenes"] if x.get("type") == "globe"), None)
GW = G or next((x for x in cfg["scenes"] if x.get("type") == "world"), None)   # sumber teks lencana negara
st_cfg = cfg.get("stamp") or {}
line1 = cx.L(st_cfg) if st_cfg else (GW and GW["text"].get("stamp_" + LANG)) or cx.L(THEME.get("stamp_text", "")) \
    or COUNTRY.get("name_" + LANG, "").upper()
NO = (cfg.get("nomor") or {}).get(LANG, EP)   # nomor episode per channel (new_video.py), cadangan: nomor folder
STAMP_TXT = (line1, f"No. {NO}" if LANG == "id" else f"#{NO}")


# ---------- scenes ----------
def expand(src, s):
    tm = T[s["id"]]
    txt = s.get("text", {})
    rep = {"D": f'{tm["dur"]}', "STAMP1": html.escape(STAMP_TXT[0]), "STAMP2": html.escape(STAMP_TXT[1])}
    for k, v in txt.items():
        if k not in ("id", "en") and k.endswith("_" + LANG):
            rep[k[: -len(LANG) - 1].upper()] = html.escape(v)
    rep["T"] = html.escape(txt.get(LANG, ""))
    out = src.replace("{{STAMP1}}", rep["STAMP1"]).replace("{{STAMP2}}", rep["STAMP2"])
    for name, fn in (("PELANCONG", "pelancong"), ("PERSON", "person"), ("STAMP", "stamp"), ("FLAG", "flag"), ("ICON", "icon")):
        out = re.sub(r"\{\{" + name + r" ([^}]*)\}\}", lambda m: eval(f"{fn}({m.group(1)})", globals()), out)
    for k, v in rep.items():
        out = out.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{[^}]*\}\}", out)
    if left:
        raise SystemExit(f"{s['id']}: unexpanded {left}")
    return out


(ROOT / "compositions").mkdir(exist_ok=True)
for old in (ROOT / "compositions").glob("*.html"):
    old.unlink()
SCENE_INFO = []
for s in cfg["scenes"]:
    typ = s.get("type")
    if typ == "globe":
        SCENE_INFO.append({"id": s["id"], "type": "globe", "dur": T[s["id"]]["dur"], "icons": []})
        continue
    SC.LAST.clear()
    if typ:
        if WIDE:   # pustaka adegan bertipe (scenes.py) masih dirancang 9:16
            raise SystemExit(f"{s['id']}: adegan bertipe '{typ}' belum mendukung 16:9 — gambar sendiri di src/ (Turis/Kit fmt 16:9)")
        if typ not in SC.TYPES:
            raise SystemExit(f"{s['id']}: unknown scene type {typ!r} (choices: {', '.join(SC.TYPES)})")
        kw = {}
        if typ in ("doc", "outro"):
            kw["stamp_txt"] = STAMP_TXT
        if typ == "outro":
            kw["iso2"] = ISO2 or None
        if typ == "world":
            kw.update(stamp_txt=(s.get("text", {}).get("stamp_" + LANG) or STAMP_TXT[0], STAMP_TXT[1]), country=COUNTRY, src=html.escape(s.get("text", {}).get("src_" + LANG, "")),
                      origin=SC.JAKARTA if LANG == "id" and ISO2 != "id" else None)
        cx.D = T[s["id"]]["dur"]
        if s.get("p", {}).get("flag"):
            ensure_flag(s["p"]["flag"])
        body = SC.TYPES[typ](cx, s["id"], s.get("p", {}), html.escape(s.get("text", {}).get(LANG, "")), **kw)
    else:
        src = ROOT / "src" / f"{s['id']}.html"
        if not src.exists():
            raise SystemExit(f"{s['id']}: no type and no src/{s['id']}.html")
        body = src.read_text()
    out_html = expand(body, s)
    (ROOT / "compositions" / f"{s['id']}.html").write_text(out_html)
    SCENE_INFO.append({"id": s["id"], "type": typ or "custom", "dur": T[s["id"]]["dur"], "variant": SC.LAST.get("variant"),
                       "enter": SC.LAST.get("enter"), "icons": sorted(set(SC.IC.used_in(out_html)))})

# ---------- captions ----------
abs_w = []
for s in cfg["scenes"]:
    for w in words.get(s["id"], []):
        st = T[s["id"]]["start"] + LEAD
        abs_w.append({"text": w["text"], "start": round(st + w["start"], 3), "end": round(st + w["end"], 3), "scene": s["id"]})
FUNC = {"di", "ke", "dan", "yang", "dari", "the", "a", "an", "to", "of", "in", "and", "on", "by", "your", "their"}
NW, NC = SKIN.get("cap_split", (4, 20))
groups, cur = [], []
for i, w in enumerate(abs_w):
    cur.append(i)
    nx = abs_w[i + 1] if i + 1 < len(abs_w) else None
    chars = sum(len(abs_w[k]["text"]) + 1 for k in cur)
    hard = nx is None or nx["scene"] != w["scene"] or re.search(r"[.,!?:]$", w["text"]) or nx["start"] - w["end"] >= 0.15
    soft = len(cur) >= NW or chars >= NC
    if soft and not hard:
        orphan = nx is not None and re.search(r"[.,!?:]$", nx["text"]) and len(cur) < 4 and chars + len(nx["text"]) < 24
        if (orphan or w["text"].lower() in FUNC) and chars < 24:
            soft = False
    if hard or soft:
        groups.append(cur); cur = []
cg = []
for gi, g in enumerate(groups):
    st = abs_w[g[0]]["start"] - 0.05
    nst = abs_w[groups[gi + 1][0]]["start"] - 0.05 if gi + 1 < len(groups) else TOTAL
    en = abs_w[g[-1]]["end"] + 0.4
    if gi + 1 < len(groups) and nst - en < 0.7 and abs_w[groups[gi + 1][0]]["scene"] == abs_w[g[-1]]["scene"]:
        en = nst - 0.02
    en = min(en, nst - 0.02)
    cg.append((g, round(st, 3), round(en, 3)))

ON, OFF = json.dumps(SKIN["cap_on"]), json.dumps(SKIN["cap_off"])
# 9:16: caption y 1280 (isi adegan ≤ 1265) · 16:9: caption y 930, satu baris lebar, huruf lebih kecil (isi adegan ≤ 900)
CAP_X, CAP_W, CAP_Y = (360, 1200, 930) if WIDE else (150, 770, 1280)
CAP_WIDE_CSS = "\n    .cw { font-size: 54px !important; }" if WIDE else ""
cap_html, cap_js = [], []
# video panjang (16:9): default tanpa caption karaoke di layar (spesifikasi v1: label kata kunci + SRT sebagai CC); "captions": true untuk memaksa
SHOW_CAPS = cfg.get("captions", not WIDE)
for gi, (g, st, en) in enumerate(cg if SHOW_CAPS else []):
    spans = " ".join(f'<span class="cw" id="cw{k}"><b id="cwb{k}"></b><span id="cwt{k}">{html.escape(abs_w[k]["text"])}</span></span>' for k in g)
    cap_html.append(f'<div class="cg" id="cg{gi}"><div class="cline">{spans}</div></div>')
    cap_js.append(f'tl.set("#cg{gi}", {{ visibility: "visible" }}, {st});')
    cap_js.append(f'tl.fromTo("#cg{gi}", {{ opacity: 0, y: 14, scale: 0.96 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.16, ease: "back.out(2)" }}, {st});')
    for k in g:
        ws, we = abs_w[k]["start"], abs_w[k]["end"]
        cap_js.append(f'tl.fromTo("#cwb{k}", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.08, ease: "power3.out" }}, {ws});')
        cap_js.append(f'tl.set("#cwt{k}", {ON}, {ws});')
        cap_js.append(f'tl.to("#cwb{k}", {{ opacity: 0, duration: 0.06 }}, {max(we, ws + 0.12)});')
        cap_js.append(f'tl.set("#cwt{k}", {OFF}, {max(we, ws + 0.12) + 0.06});')
    cap_js.append(f'tl.to("#cg{gi}", {{ opacity: 0, duration: 0.1, ease: "power2.in" }}, {round(max(en - 0.1, st + 0.17), 3)});')
    cap_js.append(f'tl.set("#cg{gi}", {{ opacity: 0, visibility: "hidden" }}, {round(max(en, st + 0.27), 3)});')

(ROOT / "compositions/captions.html").write_text(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
    .cg {{ position: absolute; left: {CAP_X}px; width: {CAP_W}px; top: {CAP_Y}px; display: flex; justify-content: center;
      opacity: 0; visibility: hidden; overflow: visible; }}
    .cline {{ max-width: {CAP_W}px; display: flex; flex-wrap: wrap; justify-content: center; gap: 0 6px; }}
{SKIN["cap_css"]}{CAP_WIDE_CSS}
  </style>
  <div id="root" data-composition-id="captions" data-width="{W}" data-height="{H}">
    {chr(10).join(cap_html)}
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {chr(10).join("    " + j for j in cap_js)}
    window.__timelines["captions"] = tl;
  </script>
</template>
''')

# ---------- chrome: kicker + handle ----------
CHROME_WIDE_CSS = "\n    #kick { left: 70px !important; top: 56px !important; }\n    #handle { right: 70px !important; top: 64px !important; }" if WIDE else ""
flag_img = f'<img src="assets/flags/{ISO2}.svg" alt="" />' if ISO2 else ""
# script.json "chrome": {"kicker": false} → tanpa selotip kicker (adegan layar penuh gaya bebas; label tempat digambar per adegan)
KICK = (f'<div id="kick"><div class="tape">{flag_img}<span>{html.escape(brand["kicker"])}</span></div></div>'
        if cfg.get("chrome", {}).get("kicker", True) else "")
(ROOT / "compositions/chrome.html").write_text(f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; pointer-events: none; }}
{SKIN["chrome_css"]}{CHROME_WIDE_CSS}
  </style>
  <div id="root" data-composition-id="chrome" data-width="{W}" data-height="{H}">
    {KICK}
    <div id="handle">{html.escape(brand["handle"])}</div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
    {'tl.fromTo("#kick", { opacity: 0, x: -40 }, { opacity: 1, x: 0, duration: 0.35, ease: "back.out(2)" }, 0.05);' if KICK else ""}
    tl.fromTo("#handle", {{ opacity: 0 }}, {{ opacity: 0.55, duration: 0.4 }}, 0.3);
    window.__timelines["chrome"] = tl;
  </script>
</template>
''')

# ---------- root: hosts, narration, sfx, music ----------
hosts, audio = [], []
for s in cfg["scenes"]:
    tm = T[s["id"]]
    if s.get("type") == "globe":
        continue
    hosts.append(f'<div id="{s["id"]}" class="clip" data-composition-id="{s["id"]}" data-composition-src="compositions/{s["id"]}.html" '
                 f'data-start="{tm["start"]}" data-duration="{tm["dur"]}" data-track-index="1" data-track-kind="graphics" '
                 f'data-width="{W}" data-height="{H}" style="z-index:1"></div>')
for k, s in enumerate(cfg["scenes"]):
    if s["id"] not in words:
        continue
    tm = T[s["id"]]
    dur = round(words[s["id"]][-1]["end"] + 0.3, 2)
    audio.append(f'<audio id="vo-{s["id"]}" class="clip" src="assets/vo/{VSET}/{s["id"]}.mp3" data-start="{round(tm["start"] + LEAD, 2)}" '
                 f'data-duration="{dur}" data-track-index="{10 + k % 2}" data-volume="1"></audio>')
sfx = json.loads((ROOT / "sfx.json").read_text()) if (ROOT / "sfx.json").exists() else []
for k, x in enumerate(sfx):
    if x["scene"] not in T:
        continue
    st = round(T[x["scene"]]["start"] + x.get("at", 0) + x.get("atD", 0) * T[x["scene"]]["dur"], 2)
    audio.append(f'<audio id="sfx-{k}" class="clip" src="assets/sfx/{x["file"]}" data-start="{st}" data-duration="{x.get("dur", 1)}" '
                 f'data-media-start="{x.get("from", 0)}" data-track-index="{20 + k % 4}" data-volume="{x.get("vol", 0.6)}" '
                 f'data-fade-in="0" data-fade-out="{x.get("fade", 0.08)}"></audio>')

NO_MUSIC = cfg.get("music") == "none" or ("music_pool" in THEME and not THEME["music_pool"] and not cfg.get("music"))
MFILE = None
mus = []
if not NO_MUSIC:
    POOL = THEME.get("music_pool") or [THEME.get("music", "happy_acoustic_guitar.mp3")]
    if cfg.get("music"):
        MFILE = cfg["music"]
    else:  # rotate through the series pool by episode number (consecutive episodes of a series get different tracks)
        MFILE = POOL[int(re.sub(r"\D", "", str(cfg["episode"])) or 0) // 3 % len(POOL)]
    if not (ROOT / "assets/music" / MFILE).exists():
        src = REPO / "library/music" / MFILE
        if not src.exists():
            raise SystemExit(f"musik {MFILE} tidak ada di library/music")
        shutil.copy(src, ROOT / "assets/music" / MFILE)
    MVOL = cfg.get("music_vol", 0.16)
    try:
        MLEN = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                     str(ROOT / "assets/music" / MFILE)], capture_output=True, text=True).stdout.strip())
    except ValueError:
        MLEN = 1e9
    XF, M2OFF = 2.0, 8.0
    m_at, k = 0.0, 0
    while m_at < TOTAL - 0.01:
        off = 0 if k == 0 else M2OFF
        seg = min(TOTAL - m_at, MLEN - off)
        last = m_at + seg >= TOTAL - 0.01
        mus.append(f'<audio id="music{k or ""}" class="clip" src="assets/music/{MFILE}" data-start="{round(m_at, 2)}" data-duration="{round(seg, 2)}" '
                   f'data-media-start="{off}" data-track-index="{30 + k % 2}" data-volume="{MVOL}" data-fade-in="{0.6 if k == 0 else XF}" '
                   f'data-fade-out="{1.6 if last else XF}"></audio>')
        if last:
            break
        m_at += seg - XF; k += 1
MUSIC = "\n      ".join(mus)  # kosong bila tema/seri tanpa musik (mis. Kisah Islami: ambience + SFX saja)

# ---------- globe (Three.js in the root) ----------
GLOBE_HTML = GLOBE_JS = GLOBE_MOD = ""
if G:
    g = T[G["id"]]
    gl = THEME.get("globe", {})
    glat, glon = COUNTRY.get("lat", 0), COUNTRY.get("lon", 0)
    flat, flon = cfg.get("globe_from", [10, 60])
    gtitle = html.escape(G["text"][LANG]).replace("#1", '<span class="n">#1</span>')
    GLOBE_HTML = f'''<div id="globe" class="clip" data-start="{g["start"]}" data-duration="{g["dur"]}" data-track-index="1" style="z-index:1">
        <canvas id="globe-canvas" width="{W}" height="{H}"></canvas>
        <img id="globe-tex" src="assets/globe-texture.png" alt="" style="display:none" />
        <div id="g-title">{gtitle}</div>
        <div id="g-src">{html.escape(G["text"].get("src_" + LANG, ""))}</div>
        <svg id="g-stamp" viewBox="0 0 {W} {H}">{stamp("gst", W - 300, H * 0.48, 150, STAMP_TXT[0], STAMP_TXT[1], -10)}</svg>
      </div>'''
    GLOBE_JS = f'''
      window.__globeState = {{ lat: {flat}, lon: {flon}, z: 6.2 }};
      const G = window.__globeState;
      const draw = () => window.__globeRender && window.__globeRender();
      const g0 = {g["start"]}, gd = {g["dur"]};
      tl.fromTo("#globe", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, ease: "power2.out" }}, g0);
      tl.fromTo("#globe-canvas", {{ scale: 0.82 }}, {{ scale: 1, duration: 0.6, ease: "power3.out", onUpdate: draw }}, g0);
      tl.to(G, {{ lat: {glat}, lon: {glon}, duration: 1.6, ease: "power2.inOut", onUpdate: draw }}, g0 + 0.1);
      tl.to(G, {{ z: 2.6, duration: 1.4, ease: "power3.inOut", onUpdate: draw }}, g0 + 1.2);
      tl.fromTo("#g-title", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }}, g0 + 0.15);
      tl.fromTo("#g-src", {{ opacity: 0 }}, {{ opacity: 0.8, duration: 0.4 }}, g0 + 0.5);
      tl.fromTo("#gst", {{ opacity: 0, scale: 2.2, svgOrigin: "{W - 300} {H * 0.48:.0f}" }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, g0 + 2.55);
      tl.fromTo("#globe-canvas", {{ x: 0, y: 0 }}, {{ x: 6, y: -5, duration: 0.05, yoyo: true, repeat: 3 }}, g0 + 2.77);
      tl.to("#globe", {{ opacity: 0, duration: 0.3, ease: "power2.in" }}, g0 + gd - 0.3);'''
    GLOBE_MOD = f'''
    <script type="module">
      import * as THREE from "./assets/vendor/three.module.min.js";
      const canvas = document.getElementById("globe-canvas");
      const renderer = new THREE.WebGLRenderer({{ canvas, antialias: true, alpha: true, preserveDrawingBuffer: true }});
      renderer.setPixelRatio(1); renderer.setSize({W}, {H}, false);
      const scene = new THREE.Scene();
      const camera = new THREE.PerspectiveCamera(30, {W} / {H}, 0.1, 100);
      camera.setViewOffset({W}, {H}, 0, {0 if WIDE else -150}, {W}, {H});
      const img = document.getElementById("globe-tex");
      const tex = new THREE.Texture(img); tex.colorSpace = THREE.SRGBColorSpace; tex.anisotropy = 8;
      const tilt = new THREE.Group(), spin = new THREE.Group(); tilt.add(spin); scene.add(tilt);
      spin.add(new THREE.Mesh(new THREE.SphereGeometry(1, 128, 96), new THREE.MeshLambertMaterial({{ map: tex }})));
      const ring = new THREE.Mesh(new THREE.SphereGeometry(1.012, 64, 48), new THREE.MeshBasicMaterial({{ color: {gl.get("ring", "0x14213d")}, side: THREE.BackSide }}));
      scene.add(ring);
      scene.add(new THREE.AmbientLight(0xffffff, 2.3));
      const sun = new THREE.DirectionalLight(0xffffff, 0.9); sun.position.set(-3, 2, 4); scene.add(sun);
      const d2r = Math.PI / 180, S = window.__globeState;
      function render() {{
        tilt.rotation.x = S.lat * d2r; spin.rotation.y = (-90 - S.lon) * d2r;
        camera.position.set(0, 0, S.z); camera.lookAt(0, 0, 0);
        ring.visible = S.z > 3.0;
        renderer.render(scene, camera);
      }}
      window.__globeRender = render;
      const ready = () => {{ tex.needsUpdate = true; render(); }};
      if (img.complete && img.naturalWidth) ready(); else img.addEventListener("load", ready);
      render();
    </script>'''

PAPER_SVG = f'<rect width="{W}" height="{H}" fill="{C["paper"]}"/>' if WIDE else SKIN["paper_svg"]   # kertas bergaris kulit = 9:16
cvars = " ".join(f"--c-{k.replace('_', '-')}: {v};" for k, v in C.items())
LEGACY = f"--navy: {C['ink']}; --ink: {C['accent']}; --paper: {C['paper']}; --sea: {C['sea']}; --land: {C['land']}; " \
         f"--teal: {C['focus']}; --hi: {C['hi']}; --grey: {C['muted']}; --washi: {C.get('washi', C['hi'])};"
FONTS = "\n".join(
    f'      @font-face {{ font-family: "{fam}"; font-weight: {wt}; src: url("assets/fonts/{fn}") format("woff2");{ur} }}'
    for fam, wt, fn, ur in [
        ("Jakarta", 700, "plus-jakarta-sans-latin-700-normal.woff2", ""),
        ("Jakarta", 800, "plus-jakarta-sans-latin-800-normal.woff2", ""),
        ("Jakarta", 800, "plus-jakarta-sans-latin-ext-800-normal.woff2", " unicode-range: U+0100-024F, U+1E00-1EFF, U+20A0-20CF;"),
        ("Hand", 400, "kalam-latin-400-normal.woff2", ""), ("Hand", 700, "kalam-latin-700-normal.woff2", ""),
        ("Hand", 800, "kalam-latin-700-normal.woff2", ""), ("Caveat", 700, "caveat-latin-700-normal.woff2", ""),
        ("Mono", 700, "space-mono-latin-700-normal.woff2", ""), ("Mono", 800, "space-mono-latin-700-normal.woff2", "")]
    # font tambahan per kulit/tema: "fonts": [["Judul", "lilita-one", 400], ...] → semua subset (latin, latin-ext, arabic)
    # yang ada di library/hf-base/assets/fonts/<slug>-<subset>-<berat>-normal.woff2
    + [x for f in SKIN.get("fonts", []) + THEME.get("fonts", []) for x in (
        (f[0], wa, f"{f[1]}-{sub}-{f[2]}-normal.woff2", ur) for wa in (f[3] if len(f) > 3 else [f[2]]) for sub, ur in (
            ("latin", ""), ("latin-ext", " unicode-range: U+0100-024F, U+1E00-1EFF, U+20A0-20CF;"),
            ("arabic", " unicode-range: U+0600-06FF, U+0750-077F, U+08A0-08FF, U+FB50-FDFF, U+FE70-FEFF;")))
       if (REPO / "library/hf-base/assets/fonts" / x[2]).exists()])
_need = [ln.split('url("assets/fonts/')[1].split('"')[0] for ln in FONTS.splitlines()]
for _fn in _need:
    _dst = ROOT / "assets/fonts" / _fn
    if not _dst.exists():
        _src = REPO / "library/hf-base/assets/fonts" / _fn
        if not _src.exists():
            raise SystemExit(f"font tidak ada: {_src}")
        shutil.copy(_src, _dst)

(ROOT / "index.html").write_text(f'''<!doctype html>
<html lang="{LANG}" data-resolution="{"landscape" if WIDE else "portrait"}">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <script src="assets/vendor/DrawSVGPlugin.min.js"></script>
    <script src="assets/vendor/MorphSVGPlugin.min.js"></script>
    <style>
{FONTS}
      :root {{ --font: {SKIN["font"]}; --hand: "Caveat", cursive; --mono: "{SKIN.get("mono", "Mono")}", monospace;
        --cap-font: {SKIN.get("cap_font", SKIN["font"])};
        --title: {C["title"]}; --card-ink: {C["card_ink"]}; {cvars}
        {LEGACY} }}
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {C["paper"]}; }}
      #root {{ position: relative; width: {W}px; height: {H}px; font-family: var(--font); overflow: hidden; }}
      #paper {{ position: absolute; inset: 0; }}
      #globe {{ position: absolute; inset: 0; }}
      #globe-canvas {{ position: absolute; left: 0; top: 0; width: {W}px; height: {H}px; }}
      #g-title {{ position: absolute; left: 80px; right: 120px; top: 320px; font: 800 74px/1.06 var(--font); color: var(--title); letter-spacing: -0.02em;
        -webkit-text-stroke: 14px {C["paper"]}; paint-order: stroke fill; }}  /* halo warna kertas: terbaca di atas daratan globe (tema gelap) */
      #g-title .n {{ color: {C["accent"]}; }}
      #g-src {{ position: absolute; left: 80px; right: 120px; top: 470px; font: 700 36px/1.2 var(--hand); color: var(--title); opacity: 0.8;
        -webkit-text-stroke: 8px {C["paper"]}; paint-order: stroke fill; }}
      #g-stamp {{ position: absolute; inset: 0; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <svg id="paper" viewBox="0 0 {W} {H}" aria-hidden="true">{PAPER_SVG}</svg>
      {chr(10).join("      " + h for h in hosts)}
      {GLOBE_HTML}
      <div id="chrome" class="clip" data-composition-id="chrome" data-composition-src="compositions/chrome.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:5"></div>
      <div id="captions" class="clip" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:6"></div>
      {chr(10).join("      " + x for x in audio)}
      {MUSIC}
    </div>
    <script>
      gsap.registerPlugin(DrawSVGPlugin, MorphSVGPlugin);
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;{GLOBE_JS}
    </script>{GLOBE_MOD}
  </body>
</html>
''')

# ---------- skin post-process (EN doodle etc.) ----------
if SKIN.get("doodle"):
    subprocess.run(["node", str(REPO / "tools/doodle.cjs"), str(ROOT / "compositions"), "--skip", "chrome,captions",
                    "--ink", SKIN.get("ink", "#1D3557")], check=True, stdout=subprocess.DEVNULL if a.quiet else None)
PAL = SKIN.get("pal", {})
# rasa gerak per kulit: "ease": "precise" | "bouncy" | "calm" | {"back.out(2)": "expo.out", ...}
EASE_PRESETS = {
    "precise": [(r'"back\.out\([\d.]*\)"', '"expo.out"'), (r'"bounce\.out"', '"expo.out"'), (r'"elastic\.out[^"]*"', '"expo.out"')],
    "bouncy": [(r'"power[23]\.out"', '"back.out(1.7)"')],
    "calm": [(r'"back\.out\([\d.]*\)"', '"sine.inOut"'), (r'"bounce\.out"', '"sine.inOut"'), (r'"power4\.(in|out)"', '"power2.inOut"')],
}
_e = SKIN.get("ease")
EASE = EASE_PRESETS.get(_e, []) if isinstance(_e, str) else [(re.escape(f'"{k}"'), f'"{v}"') for k, v in (_e or {}).items()]
SVG_FONT = SKIN.get("svg_font") or ("Hand" if "Hand" in SKIN["font"] else None)  # font teks SVG pustaka adegan
if PAL or SVG_FONT or EASE or SKIN.get("mono"):
    for f in list((ROOT / "compositions").glob("*.html")) + [ROOT / "index.html"]:
        t = f.read_text()
        for k, v in PAL.items():
            t = re.sub(re.escape(k), v, t, flags=re.I)
        if f.parent.name == "compositions":
            for pat, rep in EASE:
                t = re.sub(pat, rep, t)
        if SKIN.get("mono"):
            t = t.replace('font-family="Mono"', f'font-family="{SKIN["mono"]}"')
        if SVG_FONT:
            t = t.replace('font-family="Jakarta"', f'font-family="{SVG_FONT}"')
            if SVG_FONT == "Hand":
                t = t.replace("letter-spacing: -0.02em", "letter-spacing: 0")
        f.write_text(t)

# ---------- build manifest (for SRT, upload pack, QA) ----------
(ROOT / f"build-{LANG}.json").write_text(json.dumps({
    "lang": LANG, "format": FMT, "width": W, "height": H, "skin": SKIN_KEY, "voice": VSET, "total": TOTAL, "timing": timing, "missing_vo": missing_vo,
    "series": cfg["series"], "music": MFILE, "scenes": SCENE_INFO,
    "hook": (cfg["scenes"][0].get("vo", {}).get(LANG, "") if cfg["scenes"] else ""),
    "captions": [{"start": st, "end": en, "text": " ".join(abs_w[k]["text"] for k in g)} for g, st, en in cg],
}, ensure_ascii=False, indent=1))

if not a.quiet:
    print(f"{LANG} ({VSET}, {cfg['series']}, kulit {SKIN_KEY}): total {TOTAL}s, {len(hosts)} scene hosts, {len(cg)} caption groups")
    for x in timing:
        print(f'  {x["id"]} {x["start"]:6.2f} +{x["dur"]}')
if missing_vo:
    print(f"  ! tanpa narasi (durasi dari 'dur'): {', '.join(missing_vo)}")
