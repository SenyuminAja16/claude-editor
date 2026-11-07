"""Assemble CC0 characters from library/characters (Humaaans full body, Open Peeps bust) as inline SVG.

Every body part sits in its own <g class="..."> so GSAP can animate it (head nod, torso turn, legs).

  python3 tools/characters.py humaaan <head> <torso> <bottom> [--sitting] [--flip] [-o out.svg]
  python3 tools/characters.py bust <body> <head> <face> [--beard X] [--accessory X] [-o out.svg]
  python3 tools/characters.py catalog          # writes library/characters/catalog.html (browse all parts)

From Python:  from characters import humaaan, peep_bust;  svg = humaaan("Hijab", "PointingUp", "SkinnyJeans")
Recolor with recolor(svg, {"#B28B67": "#8d5a3b"}).
"""
import argparse, json, pathlib, re

LIB = pathlib.Path(__file__).resolve().parent.parent / "library" / "characters"


def inner(path):
    s = path.read_text()
    return s[s.index(">", s.index("<svg")) + 1: s.rindex("</svg>")]


def recolor(svg, mapping):
    for old, new in mapping.items():
        svg = re.sub(re.escape(old), new, svg, flags=re.I)
    return svg


def humaaan(head, torso, bottom, sitting=False, flip=False, cls="humaaan"):
    hu = LIB / "humaaans"
    h = 400 if sitting else 480
    parts = [("bottom", hu / ("sitting" if sitting else "standing") / f"{bottom}.svg"),
             ("torso", hu / "torso" / f"{torso}.svg"),
             ("head", hu / "head" / f"{head}.svg")]
    # Humaaans' own draw order: head, bottom, torso (torso covers the neck and waist joins)
    order = [parts[2], parts[0], parts[1]]
    body = "".join(f'<g class="{c}">{inner(p)}</g>' for c, p in order)
    if flip:
        body = f'<g transform="translate(380,0) scale(-1,1)">{body}</g>'
    return f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 380 {h}">{body}</svg>'


def peep_bust(body, head, face, beard=None, accessory=None, cls="peep"):
    op = LIB / "open-peeps"
    off = json.loads((op / "manifest.json").read_text())["effigy_offsets"]

    def nudge(kind, name, content):
        t = off.get(kind, {}).get(name)
        return f'<g transform="{t}">{content}</g>' if t else content

    head_g = (f'<g class="hair" transform="translate(342 190)">{nudge("head", head, inner(op / "head" / f"{head}.svg"))}</g>'
              f'<g class="face" transform="translate(531 366)">{inner(op / "face" / f"{face}.svg")}</g>')
    if beard:
        head_g += f'<g class="beard" transform="translate(495 518)">{nudge("beard", beard, inner(op / "beard" / f"{beard}.svg"))}</g>'
    if accessory:
        head_g += (f'<g class="accessory" transform="translate(419 421)">'
                   f'{nudge("accessory", accessory, inner(op / "accessory" / f"{accessory}.svg"))}</g>')
    head_g = nudge("body", body, f'<g class="head">{head_g}</g>')
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" overflow="visible" '
            f'viewBox="184.2 210.8 940.3 1130.6"><g class="body" transform="translate(147 639)">'
            f'{inner(op / "body" / "effigy" / f"{body}.svg")}</g>{head_g}</svg>')


def catalog():
    cards = []
    for sub in sorted(p for p in LIB.rglob("*") if p.is_dir() and any(p.glob("*.svg"))):
        rel = sub.relative_to(LIB)
        items = "".join(f'<figure><img src="{rel}/{f.name}" loading="lazy"><figcaption>{f.stem}</figcaption></figure>'
                        for f in sorted(sub.glob("*.svg")))
        cards.append(f"<h2>{rel}</h2><div class=grid>{items}</div>")
    demo = [humaaan("Hijab", "PointingUp", "SkinnyJeans"), humaaan("Turban", "LongSleeve", "Sprint", flip=True),
            humaaan("Short", "Hoodie", "SweatPants", sitting=True),
            peep_bust("Explaining", "Hijab", "Smile"), peep_bust("Coffee", "Turban", "Calm", beard="Full")]
    html = ("<!doctype html><meta charset=utf-8><title>Character parts</title><style>"
            "body{font:14px system-ui;background:#f4f1ea;margin:24px}h2{margin:28px 0 8px}"
            ".grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px}"
            "figure{margin:0;background:#fff;border-radius:8px;padding:8px;text-align:center}"
            "img{width:100%;height:120px;object-fit:contain}figcaption{font-size:11px;color:#555}"
            ".demo{display:flex;gap:16px;align-items:end}.demo svg{height:260px;width:auto;background:#fff;border-radius:8px}"
            "</style><h1>Character parts (CC0: Humaaans, Open Peeps by Pablo Stanley)</h1>"
            f"<h2>Assembled examples</h2><div class=demo>{''.join(demo)}</div>{''.join(cards)}")
    (LIB / "catalog.html").write_text(html)
    return LIB / "catalog.html"


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    a = sp.add_parser("humaaan"); a.add_argument("head"); a.add_argument("torso"); a.add_argument("bottom")
    a.add_argument("--sitting", action="store_true"); a.add_argument("--flip", action="store_true"); a.add_argument("-o")
    b = sp.add_parser("bust"); b.add_argument("body"); b.add_argument("head"); b.add_argument("face")
    b.add_argument("--beard"); b.add_argument("--accessory"); b.add_argument("-o")
    sp.add_parser("catalog")
    x = ap.parse_args()
    if x.cmd == "catalog":
        print("wrote", catalog()); raise SystemExit
    svg = (humaaan(x.head, x.torso, x.bottom, x.sitting, x.flip) if x.cmd == "humaaan"
           else peep_bust(x.body, x.head, x.face, x.beard, x.accessory))
    if x.o:
        pathlib.Path(x.o).write_text(svg + "\n"); print("wrote", x.o)
    else:
        print(svg)
