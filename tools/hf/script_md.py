#!/usr/bin/env python3
"""Tulis script.id.md / script.en.md dari composition/script.json (satu sumber naskah).

Usage: python3 tools/hf/script_md.py <video-dir>
Durasi diambil dari composition/build-<lang>.json bila ada (setelah build dengan narasi).
"""
import json, pathlib, sys

vid = pathlib.Path(sys.argv[1]).resolve()
comp = vid / "composition"
cfg = json.loads((comp / "script.json").read_text())
meta = json.loads((vid / "meta.json").read_text()) if (vid / "meta.json").exists() else {}
PILAR = pathlib.Path(__file__).resolve().parents[2] / "channels" / (cfg.get("pillar") or meta.get("pillar") or vid.parents[1].name)
_ch = {c["language"]: c["name"] for c in (json.loads(f.read_text()) for f in PILAR.glob("*/channel.json"))}
NAMES = {"id": f"Naskah ID — {_ch.get('id', '')}", "en": f"Script EN — {_ch.get('en', '')}"}


def L(v, lang):
    return v.get(lang, "") if isinstance(v, dict) else (v or "")


for lang in cfg.get("bahasa") or meta.get("bahasa") or ["id", "en"]:
    scn = {s["id"]: s for s in cfg["scenes"] if s.get("lang", lang) == lang}
    order = cfg.get("order", {}).get(lang, list(scn))
    bj = comp / f"build-{lang}.json"
    tm = {x["id"]: x for x in json.loads(bj.read_text())["timing"]} if bj.exists() else {}
    total = json.loads(bj.read_text())["total"] if bj.exists() else None
    out = [f"# {NAMES[lang]}",
           "",
           "> **Dibuat otomatis** dari `composition/script.json` oleh `tools/hf/script_md.py`. Jangan edit file ini;",
           "> ubah `script.json` lalu jalankan ulang (atau `tools/produce.sh`).",
           "",
           f"Judul: **{L(meta.get('title', {}), lang)}** · Episode {cfg.get('episode', '')} · Seri `{cfg.get('series', '')}`"
           + (f" · Durasi ±{total:.0f} dtk" if total else ""),
           "",
           "| # | Adegan | Tipe | Mulai | Narasi | Teks layar |",
           "|---|---|---|---|---|---|"]
    for i, sid in enumerate([x for x in order if x in scn], 1):
        s = scn[sid]
        txt = s.get("text", {})
        extra = [f"{k[:-3]}: {v}" for k, v in txt.items() if k.endswith("_" + lang) and not k.startswith("src")]
        screen = " · ".join([x for x in [txt.get(lang, "")] + extra if x])
        start = f"{tm[sid]['start']:.1f}" if sid in tm else ""
        vo = L(s.get("vo", {}), lang).replace("|", "/")
        out.append(f"| {i} | `{sid}` | {s.get('type', 'custom')} | {start} | {vo} | {screen.replace('|', '/')} |")
    srcs = [f"- {L(s['text'].get('src_' + lang, ''), lang) or s['text'].get('src_' + lang)}" for s in cfg["scenes"]
            if s.get("text", {}).get("src_" + lang)]
    if srcs:
        out += ["", "## Sumber di layar", *srcs]
    out += ["", f"Total kata narasi: {sum(len(L(scn[i].get('vo', {}), lang).split()) for i in order)}", ""]
    (vid / f"script.{lang}.md").write_text("\n".join(out))
    print(vid / f"script.{lang}.md")

# ---- kredit musik otomatis di CREDITS.md (dari build manifest + library/music/tracks.json)
cred = vid / "CREDITS.md"
tracks = {t["file"]: t for t in json.loads((pathlib.Path(__file__).resolve().parents[2] / "library/music/tracks.json").read_text())}
for lang in ("id", "en"):
    bj = comp / f"build-{lang}.json"
    if not (bj.exists() and cred.exists()):
        continue
    mf = json.loads(bj.read_text()).get("music")
    t = tracks.get(mf)
    if t and t["url"] not in cred.read_text():
        with cred.open("a") as fh:
            fh.write(f"| Musik \"{t['title']}\" (`{mf}`) | Freesound, {t['creator']} — {t['url']} | CC0 1.0 |\n")
