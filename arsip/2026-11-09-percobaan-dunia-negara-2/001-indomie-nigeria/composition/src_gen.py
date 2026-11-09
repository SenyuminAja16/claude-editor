# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 001-indomie-nigeria (Cuma di Negara Ini, tema terang).
Kepatuhan merek: bungkus mi GENERIK (tanpa logo/desain kemasan asli), nama hanya lewat teks font channel."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NAVY, RED, HI, TEAL, CARD, WASHI, GREY, SEA, ORANGE = "#14213D", "#D62828", "#FFC93C", "#2A9D8F", "#fffaf1", "#F4A261", "#9AA5B1", "#9ED8E6", "#E4572E"
NOODLE = "#F2C14E"
k = Kit({"ink": NAVY, "accent": RED, "hi": HI, "card": CARD, "good": TEAL, "muted": GREY})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def noodles(x0, y0, w, rows=4, amp=12, gap=22, sw=9):
    out = []
    for r in range(rows):
        y = y0 + r * gap
        d = f"M{x0} {y} " + " ".join(f"q{w / 16:.0f} {(-amp if i % 2 == 0 else amp)} {w / 8:.0f} 0" for i in range(8))
        out.append(f'<path d="{d}" fill="none" stroke="{NOODLE}" stroke-width="{sw}" stroke-linecap="round"/>')
    return "".join(out)


def bowl(g, x, y, s=1.0, egg=False):
    """Mangkuk mi + uap (anak: -st0..2 uap)."""
    eg = (f'<g transform="translate(40 -40)"><ellipse rx="62" ry="44" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>'
          f'<circle cx="6" cy="-4" r="22" fill="{HI}" stroke="{NAVY}" stroke-width="4"/></g>') if egg else ""
    steam = "".join(f'<path id="{g}-st{i}" d="M{-60 + i * 60} -90 q-20 -30 0 -60 q20 -30 0 -60" fill="none" stroke="{GREY}" stroke-width="8" stroke-linecap="round" opacity="0.8"/>' for i in range(3))
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  {steam}
  <ellipse cx="0" cy="-30" rx="170" ry="40" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
  <g transform="translate(-150 -48)">{noodles(0, 0, 300, 3, 10, 16, 8)}</g>
  {eg}
  <path d="M-170 -30 Q-160 110 0 120 Q160 110 170 -30 Z" fill="{TEAL}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M-120 20 Q0 40 120 20" fill="none" stroke="{CARD}" stroke-width="6" opacity="0.6"/>
  <rect x="-60" y="112" width="120" height="22" rx="8" fill="{TEAL}" stroke="{NAVY}" stroke-width="5"/>
</g></g>'''


def steam_js(g, at=0.2):
    return "\n      ".join(f'tl.fromTo("#{g}-st{i}", {{ y: 20, opacity: 0 }}, {{ y: -20, opacity: 0.8, duration: 0.9, repeat: 3, yoyo: true, ease: "sine.inOut" }}, {at + i * 0.25:.2f});' for i in range(3))


def pack(g, x, y, s=1.0, col=WASHI, label="MI INSTAN", flag=None, rot=0):
    """Bungkus mi generik berbentuk bantal (bukan kemasan asli)."""
    fl = f'{{{{FLAG "{flag}", 60, -30, 80}}}}' if flag else ""
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g id="{g}">
  <path d="M-150 -95 L150 -95 L160 -80 L150 -65 L150 65 L160 80 L150 95 L-150 95 L-160 80 L-150 65 L-150 -65 L-160 -80 Z" fill="{col}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
  <g stroke="{NAVY}" stroke-width="3" opacity="0.35">{''.join(f'<line x1="{-150 + i * 20}" y1="-95" x2="{-150 + i * 20}" y2="-82"/><line x1="{-150 + i * 20}" y1="82" x2="{-150 + i * 20}" y2="95"/>' for i in range(16))}</g>
  <g transform="translate(-120 -10)">{noodles(0, 0, 150, 3, 9, 18, 7)}</g>
  <text x="-120" y="70" font-family="Jakarta" font-weight="800" font-size="34" fill="{NAVY}">{label}</text>
  {fl}
</g></g>'''


def bubble(g, x, y, w, h, text, fs=56, tail=-1, font="Caveat"):
    tx = -w / 2 + 60 if tail < 0 else w / 2 - 60
    return (f'<g transform="translate({x} {y})"><g id="{g}"><rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="40" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>'
            f'<path d="M{tx - 30} {h / 2 - 4} L{tx - 10 * tail} {h / 2 + 70} L{tx + 30} {h / 2 - 4}" fill="{CARD}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
            f'<text y="{fs * 0.35:.0f}" text-anchor="middle" font-family="{font}" font-weight="700" font-size="{fs}" fill="{NAVY}">{text}</text></g></g>')


# ---------- h00: hook — dua mangkuk, dua bendera, satu pertanyaan ----------
k.add("h00", k.scene("h00", f'''
  <g stroke="{NAVY}" stroke-width="6"><rect x="50" y="560" width="470" height="620" rx="22" fill="{CARD}"/><rect x="560" y="560" width="470" height="620" rx="22" fill="{CARD}"/></g>
  {k.hand(285, 640, "di sini")}{k.hand(795, 640, "di Nigeria")}
  <g id="h00-f1">{{{{FLAG "id", 285, 740, 120}}}}</g><g id="h00-f2">{{{{FLAG "ng", 795, 740, 120}}}}</g>
  {bowl("h00-b1", 285, 1010, 1.15)}{bowl("h00-b2", 795, 1010, 1.15, egg=True)}
  {k.tag("h00-tag", 540, 1235, "PUNYA SIAPA?", 420, RED, -4, 50)}
''', js=[steam_js("h00-b1", 0.0), steam_js("h00-b2", 0.15),
         'tl.fromTo("#h00-b2", { rotation: 0 }, { rotation: 4, duration: 0.12, yoyo: true, repeat: 5, transformOrigin: "50% 100%" }, 1.2);',
         pop("#h00-tag", 1.8, "back.out(2.5)", 0.35), shake("#h00-tag", 2.2, 8, 5)], hook=True, src=True))

# ---------- h02: bungkus dari Indonesia ditolak di gerbang ----------
k.add("h02", k.scene("h02", f'''
  <g transform="translate(800 1000)"><rect x="-40" y="-330" width="80" height="560" rx="14" fill="{GREY}" stroke="{NAVY}" stroke-width="6"/>
    <g id="h02-bar"><rect x="-470" y="-120" width="440" height="56" rx="20" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
    {''.join(f'<rect x="{-460 + i * 88}" y="-114" width="44" height="44" fill="{RED}"/>' for i in range(5))}</g>
    <g transform="translate(140 -260)">{{{{FLAG "ng", 0, 0, 110}}}}</g></g>
  <g id="h02-pkw">{pack("h02-pk", 300, 1000, 1.0, WASHI, "MI INSTAN", "id", -8)}</g>
  {k.stamp("h02-st", 520, 1180, "DILARANG", 520, 140, RED, -6, 80, fill="#fffaf1")}
''', js=[slide("#h02-pkw", 0.0, -420, 0, 0.5), shake("#h02-pk", 0.9, 10, 5), slam("#h02-st", 1.15), shake("#h02-st", 1.4, 6, 3)], src=True))

# ---------- s01: kontainer dari sini? BUKAN ----------
cont = "".join(f'<rect x="{-150 + i * 100}" y="-120" width="92" height="70" fill="{c}" stroke="{NAVY}" stroke-width="5"/>' for i, c in enumerate((ORANGE, TEAL, HI)))
k.add("s01", k.scene("s01", f'''
  <path id="s01-route" d="M180 1150 C 380 820, 700 820, 900 640" fill="none" stroke="{NAVY}" stroke-width="8" stroke-dasharray="22 16" stroke-linecap="round" data-norough="1"/>
  <g id="s01-fa">{{{{FLAG "id", 170, 1190, 130}}}}</g><g id="s01-fb">{{{{FLAG "ng", 920, 610, 130}}}}</g>
  <g transform="translate(540 960)"><g id="s01-ship">{cont}
    <path d="M-230 -50 L230 -50 L180 60 L-180 60 Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M-260 70 q40 -24 80 0 t80 0 t80 0 t80 0 t80 0 t80 0 t80 0" fill="none" stroke="{SEA}" stroke-width="10" stroke-linecap="round"/></g></g>
  {k.xmark("s01-x", 540, 930, 150, 30)}
''', js=['tl.fromTo("#s01-route", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 1.2, ease: "power1.inOut" }, 0.2);',
         slide("#s01-ship", 0.3, -300, 120, 0.9), pop("#s01-fa", 0.1), pop("#s01-fb", 1.2),
         'tl.fromTo("#s01-x", { scale: 3, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.25, ease: "power4.in" }, D * 0.62);',
         shake("#s01-x", "D * 0.62 + 0.25", 8, 4)]))

# ---------- s04: dikira cacing ----------
k.add("s04", k.scene("s04", f'''
  {bowl("s04-b", 540, 1080, 1.35)}
  {bubble("s04-bub", 720, 690, 420, 200, "", 10, -1)}
  <g id="s04-w">{{{{ICON "fluent:worm", 650, 690, 150}}}}</g>
  <text id="s04-q" x="820" y="725" font-family="Jakarta" font-weight="800" font-size="110" fill="{RED}" stroke="{NAVY}" stroke-width="5" paint-order="stroke">?!</text>
  <g id="s04-run">{k.hand(230, 760, "kabur~", 64, RED)}
    <g stroke="{NAVY}" stroke-width="7" stroke-linecap="round"><line x1="120" y1="800" x2="40" y2="800"/><line x1="140" y1="840" x2="70" y2="840"/></g></g>
''', js=[steam_js("s04-b", 0.1), pop("#s04-bub", 0.5, "back.out(2.5)"), pop("#s04-w", 0.8, "back.out(3)"),
         'tl.fromTo("#s04-w", { rotation: -8 }, { rotation: 8, duration: 0.25, yoyo: true, repeat: 7, transformOrigin: "50% 50%" }, 1.1);',
         pop("#s04-q", 1.2), slide("#s04-run", "D * 0.55", 120, 0, 0.35)]))

# ---------- s08: semua mi = Indomie ----------
cols = [(WASHI, 230, 820, -10), (SEA, 560, 760, 6), (HI, 880, 840, -4), ("#C9E4CA", 380, 1110, 8), ("#F7C6C7", 730, 1120, -7)]
k.add("s08", k.scene("s08", "".join(pack(f"s08-p{i}", x, y, 0.85, c, "MI ?", None, r) for i, (c, x, y, r) in enumerate(cols))
   + "".join(k.tag(f"s08-t{i}", x, y - 120, "Indomie", 250, RED, r, 42) for i, (c, x, y, r) in enumerate(cols)),
   js=[pop(f"#s08-p{i}", 0.1 + i * 0.12) for i in range(5)] + [slam(f"#s08-t{i}", f"D * 0.45 + {i * 0.18:.2f}", 1.8) for i in range(5)]))

# ---------- s09: penghargaan anak pemberani ----------
k.add("s09", k.scene("s09", f'''
  <circle id="s09-glow" cx="540" cy="900" r="300" fill="{HI}" opacity="0.35"/>
  <g id="s09-tr">{{{{ICON "fluent:trophy", 540, 880, 380}}}}</g>
  <g id="s09-fl">{{{{FLAG "ng", 830, 650, 130}}}}</g>
  {k.chip("s09-c1", 540, 1180, "sejak 2008", 340, 86, HI, 46)}
  {k.hand(230, 700, "anak ≤ 15 thn", 54, TEAL, gid="s09-h")}
''', js=[pop("#s09-glow", 0.1, "power2.out", 0.5), pop("#s09-tr", 0.3, "back.out(2)", 0.45),
         'tl.fromTo("#s09-tr", { y: 0 }, { y: -18, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.9);',
         pop("#s09-fl", 0.8), pop("#s09-c1", 1.4), slide("#s09-h", 2.0, -60, 0, 0.4)], src=True))

# ---------- s10b: kios, satu Indomie satu telur ----------
k.add("s10b", k.scene("s10b", f'''
  <g transform="translate(540 980)"><g id="s10b-kiosk">
    <rect x="-330" y="-300" width="660" height="70" rx="10" fill="{ORANGE}" stroke="{NAVY}" stroke-width="6"/>
    {''.join(f'<path d="M{-330 + i * 110} -230 q55 60 110 0" fill="{HI if i % 2 else ORANGE}" stroke="{NAVY}" stroke-width="5"/>' for i in range(6))}
    <rect x="-300" y="-230" width="18" height="430" fill="{GREY}" stroke="{NAVY}" stroke-width="5"/><rect x="282" y="-230" width="18" height="430" fill="{GREY}" stroke="{NAVY}" stroke-width="5"/>
    <rect x="-340" y="120" width="680" height="110" rx="12" fill="{TEAL}" stroke="{NAVY}" stroke-width="6"/></g></g>
  {bowl("s10b-b", 430, 1050, 0.9, egg=True)}
  <g transform="translate(740 1000)"><g id="s10b-egg"><path d="M-80 0 q-10 -60 40 -70 q40 -40 80 0 q60 10 30 70 q-10 50 -80 40 q-80 10 -70 -40z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/><circle cx="0" cy="-10" r="34" fill="{HI}" stroke="{NAVY}" stroke-width="5"/></g></g>
  {k.hand(540, 640, "satu Indomie, satu telur!", 64, NAVY, gid="s10b-h")}
''', js=[pop("#s10b-kiosk", 0.0, "back.out(1.6)", 0.4), steam_js("s10b-b", 0.3), pop("#s10b-b", 0.4), pop("#s10b-egg", 0.9),
         slide("#s10b-h", 1.3, 0, 30, 0.4)], src=True))

# ---------- s11: bekal — "diekspor?" → JUSTRU DILARANG ----------
k.add("s11", k.scene("s11", f'''
  {bubble("s11-bub", 540, 680, 820, 180, "“Indomie kita diekspor ke Nigeria”", 52, -1)}
  <line id="s11-strike" x1="170" y1="690" x2="910" y2="672" stroke="{RED}" stroke-width="14" stroke-linecap="round" data-norough="1"/>
  {pack("s11-pk", 540, 1040, 1.15, "#C9E4CA", "BUATAN NIGERIA", "ng", 4)}
  {k.stamp("s11-st", 600, 880, "JUSTRU DILARANG", 640, 130, RED, -9, 62)}
''', js=[pop("#s11-bub", 0.1, "back.out(2)"), 'tl.fromTo("#s11-strike", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.35, ease: "power2.in" }, D * 0.45);',
         slam("#s11-st", "D * 0.45 + 0.4"), slide("#s11-pk", 0.6, 0, 200, 0.5)]))

# ---------- s10: dibuat di Nigeria → dimasak ala Nigeria ----------
k.add("s10", k.scene("s10", f'''
  <g id="s10-fac">{{{{ICON "fluent:factory", 290, 860, 300}}}}</g>
  {k.hand(290, 1100, "dibuat di Nigeria", 54, NAVY, gid="s10-h1")}
  <path id="s10-arr" d="M450 860 C 560 800, 620 800, 700 860" fill="none" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round" data-norough="1"/>
  <path id="s10-tip" d="M680 830 L712 868 L668 884" fill="none" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
  {bowl("s10-b", 800, 920, 0.95, egg=True)}
  {k.hand(800, 1100, "dimasak ala Nigeria", 54, RED, gid="s10-h2")}
  <g id="s10-fl">{{{{FLAG "ng", 540, 1210, 110}}}}</g>
''', js=[pop("#s10-fac", 0.1, "back.out(2)", 0.4), slide("#s10-h1", 0.5, 0, 30, 0.35),
         'tl.fromTo("#s10-arr", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.5 }, 1.0);', pop("#s10-tip", 1.45),
         pop("#s10-b", 1.6), steam_js("s10-b", 1.8), slide("#s10-h2", 2.0, 0, 30, 0.35), pop("#s10-fl", 2.5)]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
