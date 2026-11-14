#!/usr/bin/env python3
"""Maskot Turis Apes — "Om Apes" (om-om liburan yang selalu sial), sebagai SVG inline yang bisa dianimasikan.

Dipilih pemilik 2026-11-09 (konsep B: topi pancing, kumis, kaos "I ♥ …", kresek oleh-oleh, sandal jepit, pasrah).
Setiap bagian ada di <g class="..."> sendiri (legs, shorts, torso, arm-l, arm-r, head, face, hat, fx) agar GSAP bisa
menggerakkannya. Garis tepi putih ala stiker (filter "stk") menjaga Om Apes terbaca di atas latar ilustrasi/foto.

  from om_apes import om_apes
  svg = om_apes(expr="kaget", arms="angkat", kaos="I ♥ HELSINKI")
  svg = om_apes(expr="nangis", arms="pegang", prop="DENDA €54.000")

  python3 tools/om_apes.py --sheet out.html     # lembar semua ekspresi & pose (untuk review)

expr : pasrah | kaget | senang | nangis | kesal | gosong | basah
arms : kresek | angkat | garuk | tunjuk | pegang
"""
import argparse, html, pathlib

INK, SKIN, SKIN_GOSONG = "#1D3557", "#C68642", "#7A3E22"
BLUE, PINK, YELLOW, KHAKI, WATER = "#4D96FF", "#FF6F91", "#FFE66D", "#EDE6D3", "#7FC8F8"
EXPRS = ("pasrah", "kaget", "senang", "nangis", "kesal", "gosong", "basah")
ARMS = ("kresek", "angkat", "garuk", "tunjuk", "pegang")
_n = 0


def _bag(x, y, fill, label=""):
    t = (f'<text x="{x + 18}" y="{y + 38}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="15" '
         f'fill="{PINK}" stroke="none">{label}</text>') if label else ""
    return (f'<path d="M{x + 4} {y} L{x} {y + 56} Q{x + 20} {y + 68} {x + 40} {y + 56} L{x + 34} {y} Z" fill="{fill}"/>'
            f'<path d="M{x + 8} {y} q10 -16 22 0"/>{t}')


def _hand(x, y, skin):
    return f'<circle cx="{x}" cy="{y}" r="11" fill="{skin}"/>'


def _arms(kind, skin, prop):
    L = R = ""
    if kind == "kresek":
        L = f'<path d="M78 230 Q50 262 54 300"/>{_hand(54, 306, skin)}' + _bag(36, 312, "#fff", "oleh²")
        R = f'<path d="M222 230 Q250 262 246 300"/>{_hand(246, 306, skin)}' + _bag(226, 312, YELLOW)
    elif kind == "angkat":
        L = f'<path d="M78 222 Q48 182 44 132"/>{_hand(44, 124, skin)}'
        R = f'<path d="M222 222 Q252 182 256 132"/>{_hand(256, 124, skin)}'
    elif kind == "garuk":
        L = f'<path d="M78 230 Q50 262 54 300"/>{_hand(54, 306, skin)}' + _bag(36, 312, "#fff", "oleh²")
        R = (f'<path d="M222 222 Q262 170 214 104"/>{_hand(210, 98, skin)}'
             f'<path d="M224 80 l8 -8 M232 92 l10 -4" stroke-width="3"/>')
    elif kind == "tunjuk":
        L = f'<path d="M78 230 Q50 262 54 300"/>{_hand(54, 306, skin)}' + _bag(36, 312, "#fff", "oleh²")
        R = f'<path d="M222 224 Q254 214 280 196"/>{_hand(286, 192, skin)}<path d="M294 186 l14 -8" stroke-width="6"/>'
    elif kind == "pegang":
        txt = html.escape(prop or "DENDA")
        fit = f' textLength="126" lengthAdjust="spacingAndGlyphs"' if len(txt) > 8 else ""
        L = f'<path d="M78 230 Q74 268 100 276"/>'
        R = (f'<path d="M222 230 Q226 268 200 276"/>'
             f'<g class="prop" transform="rotate(-4 150 262)"><rect x="78" y="218" width="144" height="80" rx="4" fill="#fff"/>'
             f'<path d="M88 232 h70 M88 286 h46" stroke-width="3" opacity=".5"/>'
             f'<text x="150" y="268" text-anchor="middle" font-family="Hand" font-weight="700" font-size="26"{fit} '
             f'fill="#E63946" stroke="none">{txt}</text></g>{_hand(96, 278, skin)}{_hand(204, 278, skin)}')
    return f'<g class="arm-l">{L}</g>', f'<g class="arm-r">{R}</g>'


def _face(expr):
    eyes = {
        "pasrah": '<path d="M126 122 q8 6 16 0 M158 122 q8 6 16 0" stroke-width="5"/>',
        "kaget": ('<circle cx="134" cy="118" r="13" fill="#fff"/><circle cx="166" cy="118" r="13" fill="#fff"/>'
                  '<circle cx="134" cy="118" r="4" fill="#1D3557"/><circle cx="166" cy="118" r="4" fill="#1D3557"/>'
                  '<path d="M120 96 q12 -8 24 -2 M156 94 q12 -6 24 2" stroke-width="4"/>'),
        "senang": '<path d="M126 124 q8 -10 16 0 M158 124 q8 -10 16 0" stroke-width="5"/>'
                  '<ellipse cx="118" cy="140" rx="9" ry="5" fill="#FF6F91" stroke="none" opacity=".6"/>'
                  '<ellipse cx="182" cy="140" rx="9" ry="5" fill="#FF6F91" stroke="none" opacity=".6"/>',
        "nangis": ('<path d="M126 120 q8 -6 16 0 M158 120 q8 -6 16 0" stroke-width="5"/>'
                   f'<path d="M130 126 q-4 24 -2 44 M170 126 q4 24 2 44" stroke="{WATER}" stroke-width="7"/>'),
        "kesal": ('<path d="M124 104 l20 8 M176 104 l-20 8" stroke-width="5"/>'
                  '<path d="M126 122 h16 M158 122 h16" stroke-width="5"/>'),
        "gosong": ('<circle cx="134" cy="120" r="7" fill="#fff"/><circle cx="166" cy="120" r="7" fill="#fff"/>'
                   '<circle cx="134" cy="120" r="2.5" fill="#1D3557"/><circle cx="166" cy="120" r="2.5" fill="#1D3557"/>'),
        "basah": '<path d="M126 124 q8 4 16 0 M158 124 q8 4 16 0" stroke-width="5"/><path d="M124 114 h18 M158 114 h18" stroke-width="3"/>',
    }[expr]
    mouth = {
        "pasrah": '<ellipse cx="150" cy="168" rx="6" ry="5"/>',
        "kaget": '<ellipse cx="150" cy="170" rx="10" ry="13" fill="#1D3557"/>',
        "senang": '<path d="M134 164 q16 18 32 0 Z" fill="#fff"/>',
        "nangis": '<path d="M136 172 q14 -12 28 0"/>',
        "kesal": '<path d="M136 170 l7 -5 l7 5 l7 -5 l7 5"/>',
        "gosong": '<path d="M140 168 h20"/>',
        "basah": '<path d="M138 170 q12 -6 24 0"/>',
    }[expr]
    nose = '<circle cx="150" cy="140" r="9" fill="#FF6F91"/>' if expr != "gosong" else '<circle cx="150" cy="140" r="9" fill="#5A2C18"/>'
    kumis = '<path d="M124 156 q14 -10 26 -2 q12 -8 26 2 q-12 8 -26 2 q-14 6 -26 -2 Z" fill="#1D3557"/>'
    return f'<g class="face">{eyes}{nose}{kumis}{mouth}</g>'


def _fx(expr):
    if expr == "kaget":
        return '<path d="M86 70 l-14 -14 M214 70 l14 -14 M150 46 v-18" stroke-width="4"/>'
    if expr == "kesal":
        return ('<path d="M94 92 q-10 -8 -4 -18 q10 -2 8 -12 M206 92 q10 -8 4 -18 q-10 -2 -8 -12" stroke="#9AA5B1" stroke-width="5"/>')
    if expr == "gosong":
        return ('<path d="M120 50 q-8 -12 2 -22 q10 -10 0 -22 M150 44 q-8 -12 2 -22 q10 -10 0 -22 M180 50 q-8 -12 2 -22 q10 -10 0 -22" '
                'stroke="#9AA5B1" stroke-width="5"/>')
    if expr == "basah":
        d = "".join(f'<path d="M{x} {y} q6 10 0 14 q-6 -4 0 -14 Z" fill="{WATER}" stroke-width="3"/>'
                    for x, y in ((92, 150), (212, 170), (80, 210), (226, 120), (110, 96)))
        return d + f'<ellipse cx="150" cy="398" rx="96" ry="10" fill="{WATER}" stroke="none" opacity=".7"/>'
    if expr == "senang":
        return f'<path d="M222 70 l4 10 l10 4 l-10 4 l-4 10 l-4 -10 l-10 -4 l10 -4 Z" fill="{YELLOW}" stroke-width="3"/>'
    return ""


def om_apes(expr="pasrah", arms="kresek", kaos="I ♥ ???", prop="", hat=True, sticker=True, cls="om-apes", flip=False):
    """SVG Om Apes (viewBox 300×410). kaos = tulisan di kaos (pakai nama tempat episode), prop = teks kertas untuk arms="pegang"."""
    global _n
    if expr not in EXPRS or arms not in ARMS:
        raise ValueError(f"expr {EXPRS}, arms {ARMS}")
    _n += 1
    fid = f"stk{_n}"
    skin = SKIN_GOSONG if expr == "gosong" else SKIN
    al, ar = _arms(arms, skin, prop)
    kfs = 26 if len(kaos) <= 9 else max(16, int(26 * 9 / len(kaos)) + 2)
    hat_y = "-26" if expr == "kaget" else "0"
    hat_rot = "-14" if expr == "kaget" else ("6" if expr == "basah" else "0")
    hat_svg = (f'<g class="hat" transform="translate(0 {hat_y}) rotate({hat_rot} 150 96)">'
               f'<path d="M96 100 Q150 30 204 100 Z" fill="{BLUE}"/><path d="M84 102 Q150 86 216 102" stroke-width="6"/>'
               + ('<path d="M100 104 q2 10 0 16 M200 104 q2 10 0 16" stroke="#7FC8F8" stroke-width="4"/>' if expr == "basah" else "")
               + '</g>') if hat else ""
    body = f"""
 <g class="legs">
  <path d="M128 340 L126 376"/><path d="M172 340 L174 376"/>
  <ellipse cx="118" cy="382" rx="24" ry="8" fill="{BLUE}"/><ellipse cx="182" cy="382" rx="24" ry="8" fill="{BLUE}"/>
  <path d="M118 375 l6 -8 M182 375 l-6 -8" stroke-width="4"/>
 </g>
 <g class="shorts"><path d="M96 300 L204 300 L206 346 L156 346 L150 326 L144 346 L94 346 Z" fill="{KHAKI}"/>
  <rect x="104" y="316" width="22" height="16" rx="3" stroke-width="3"/><rect x="176" y="316" width="22" height="16" rx="3" stroke-width="3"/></g>
 <g class="torso"><ellipse cx="150" cy="248" rx="80" ry="72" fill="#fff"/>
  <text x="150" y="252" display="{'none' if arms == 'pegang' else 'inline'}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{kfs}" fill="{INK}" stroke="none">{html.escape(kaos).replace('♥', f'<tspan fill="{PINK}">♥</tspan>')}</text></g>
 {al}{ar}
 <g class="head"><circle cx="150" cy="128" r="52" fill="{skin}"/>{_face(expr)}{hat_svg}</g>
 <g class="fx">{_fx(expr)}</g>"""
    if flip:
        body = f'<g transform="translate(300 0) scale(-1 1)">{body}</g>'
    filt = (f'<defs><filter id="{fid}" x="-10%" y="-10%" width="120%" height="120%"><feMorphology in="SourceAlpha" operator="dilate" radius="5" result="d"/>'
            f'<feFlood flood-color="#fff"/><feComposite in2="d" operator="in" result="o"/>'
            f'<feMerge><feMergeNode in="o"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>') if sticker else ""
    return (f'<svg class="{cls}" xmlns="http://www.w3.org/2000/svg" viewBox="-10 0 320 410">{filt}'
            f'<g fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"'
            f'{f" filter=\"url(#{fid})\"" if sticker else ""}>{body}</g></svg>')


def sheet(out):
    font = (pathlib.Path(__file__).resolve().parent.parent / "library/hf-base/assets/fonts/kalam-latin-700-normal.woff2").as_uri()
    cells = [(e, a, k, p) for e, a, k, p in (
        ("pasrah", "kresek", "I ♥ ???", ""), ("kaget", "angkat", "I ♥ TOKYO", ""), ("senang", "tunjuk", "I ♥ BALI", ""),
        ("nangis", "pegang", "I ♥ FINLANDIA", "DENDA €54.000"), ("kesal", "garuk", "I ♥ MACET", ""),
        ("gosong", "kresek", "I ♥ DUBAI", ""), ("basah", "kresek", "I ♥ BOGOR", ""), ("pasrah", "pegang", "I ♥ ???", "TILANG"))]
    figs = "".join(f'<figure>{om_apes(e, a, k, p)}<figcaption>{e} · {a}</figcaption></figure>' for e, a, k, p in cells)
    pathlib.Path(out).write_text(f"""<!doctype html><meta charset="utf-8"><style>
@font-face {{ font-family: Hand; src: url({font}); font-weight: 700; }}
body {{ margin:0; width:1600px; font-family: Hand; color:{INK}; background:#cfd8e3; }}
h1 {{ margin:0; padding:24px 40px 0; font-size:48px; }}
.g {{ display:grid; grid-template-columns: repeat(4, 1fr); gap: 10px; padding: 10px 30px 30px; }}
figure {{ margin:0; background: linear-gradient(#6b8fb3, #2c4a6b); border-radius: 16px; text-align:center; padding: 8px 0 4px; }}
figure:nth-child(2n) {{ background: linear-gradient(#e9c79a, #b7834f); }}
svg {{ width: 360px; height: 460px; }} figcaption {{ font-size: 30px; color:#fff; }}
</style><h1>Om Apes — lembar ekspresi & pose</h1><div class="g">{figs}</div>""")
    print(out)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--sheet", required=True)
    sheet(ap.parse_args().sheet)
