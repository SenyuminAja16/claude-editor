#!/usr/bin/env python3
"""Ikon untuk adegan HyperFrames (library/icons, semua MIT).

Set:  fluent  Fluent Emoji Flat (Microsoft) — objek berwarna, flat   [default kulit ID]
      tabler  Tabler Icons — garis                                    [default kulit EN doodle]
      ph      Phosphor duotone · phf Phosphor fill — satu warna (ikut warna tema)
Spec:  "trash" (set default kulit) · "fluent:wastebasket" · {"id": "fluent:wastebasket", "en": "tabler:trash"}

CLI:   python3 tools/hf/icons.py cari <kata> [<kata> ...] [--set fluent] [--html out.html]
       Cari nama ikon (bahasa Inggris). --html membuat katalog visual untuk dibuka di browser.
"""
import html as H, json, pathlib, re, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
LIB = REPO / "library/icons"
FILES = {"fluent": "fluent.json", "tabler": "tabler.json", "ph": "phosphor-duotone.json", "phf": "phosphor-fill.json"}
_cache = {}
_n = [0]


def _set(name):
    if name not in _cache:
        _cache[name] = json.loads((LIB / FILES[name]).read_text())
    return _cache[name]


def resolve(spec, lang="id", default_set=None):
    if isinstance(spec, dict):
        spec = spec.get(lang) or next(iter(spec.values()))
    st, _, name = spec.partition(":") if ":" in spec else (default_set or ("fluent" if lang == "id" else "tabler"), "", spec)
    if st not in FILES:
        raise SystemExit(f"ikon: set tidak dikenal {st!r} (pilihan {list(FILES)})")
    d = _set(st)
    name = d["aliases"].get(name, name)
    if name not in d["icons"]:
        near = [k for k in d["icons"] if name.split("-")[0] in k][:8]
        raise SystemExit(f"ikon: {st}:{name} tidak ada. Mirip: {near}")
    return st, name


def svg(spec, x, y, size, color="#14213D", lang="id", default_set=None, gid=None, rot=0):
    """<g> centred at (x, y), `size` px wide. Single-colour sets take `color`; fluent keeps its own colours."""
    st, name = resolve(spec, lang, default_set)
    d = _set(st)
    ic = d["icons"][name]
    w, h = ic.get("w", d["w"]), ic.get("h", d["h"])
    body = ic["body"]
    if "id=" in body:  # make gradient/clip ids unique per instance
        _n[0] += 1
        pre = f"i{_n[0]}-"
        body = re.sub(r'id="([^"]+)"', lambda m: f'id="{pre}{m.group(1)}"', body)
        body = re.sub(r'url\(#([^)]+)\)', lambda m: f"url(#{pre}{m.group(1)})", body)
        body = re.sub(r'href="#([^"]+)"', lambda m: f'href="#{pre}{m.group(1)}"', body)
    s = size / max(w, h)
    paint = "" if st == "fluent" else f' fill="{color}" color="{color}"'
    idattr = f' id="{gid}"' if gid else ""
    return (f'<g transform="translate({x:.0f} {y:.0f})"><g{idattr} data-icon="{st}:{name}">'
            f'<g transform="rotate({rot}) scale({s:.4f}) translate({-w / 2} {-h / 2})"{paint}>{body}</g></g></g>')


def used_in(text):
    """Ikon yang dipakai di sebuah HTML hasil build (atribut data-icon)."""
    return re.findall(r'data-icon="([^"]+)"', text)


def _cli():
    args = sys.argv[2:]
    out = None; only = None
    if "--html" in args:
        i = args.index("--html"); out = args[i + 1]; del args[i:i + 2]
    if "--set" in args:
        i = args.index("--set"); only = args[i + 1]; del args[i:i + 2]
    hits = []
    for st in FILES:
        if only and st != only:
            continue
        d = _set(st)
        for k in list(d["icons"]) + list(d["aliases"]):
            if all(w.lower() in k for w in args):
                hits.append((st, k))
    for st in FILES:
        names = [k for s, k in hits if s == st]
        if names:
            print(f"{st} ({len(names)}): " + ", ".join(names[:40]) + (" …" if len(names) > 40 else ""))
    if out:
        cells = "".join(f'<figure><svg viewBox="-60 -60 120 120" width="96" height="96">{svg(f"{s}:{k}", 0, 0, 100)}</svg>'
                        f'<figcaption>{H.escape(s)}:{H.escape(k)}</figcaption></figure>' for s, k in hits[:600])
        pathlib.Path(out).write_text(f'<!doctype html><meta charset="utf-8"><title>Ikon: {H.escape(" ".join(args))}</title>'
                                     '<style>body{font:13px sans-serif;display:flex;flex-wrap:wrap;gap:8px;padding:12px}'
                                     'figure{margin:0;width:120px;text-align:center}figcaption{word-break:break-all}</style>' + cells)
        print(out)


if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "cari":
    _cli()
