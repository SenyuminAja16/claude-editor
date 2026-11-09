# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""005-everest-kantong-kotoran (EN, Passport Doodle) — palet dasar seri Aturan Teraneh; kulit EN (legal pad + rough.js) otomatis."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

INK, RED, PURP, HI, GOOD, CARD, MUTED, SEA, LILAC = "#1D3557", "#D62828", "#7B2CBF", "#FFE066", "#2A9D8F", "#FFFFFF", "#A7B0BC", "#DCE6F2", "#C9B6E4"
BROWN, ICE = "#B07A4A", "#BFE3F0"
k = Kit({"ink": INK, "accent": RED, "hi": HI, "card": CARD, "good": GOOD, "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def peak(y=1200):
    return (f'<path d="M80 {y} L420 720 L540 830 L700 600 L1000 {y} Z" fill="{SEA}" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M600 740 L700 600 L790 730 L740 700 L700 750 L650 705 Z" fill="{CARD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M350 820 L420 720 L480 790 L440 775 L410 810 Z" fill="{CARD}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>')


def bag(g, x, y, s=1.0, label="WASTE BAG", col=None):
    col = col or LILAC
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  <path d="M-80 -70 L80 -70 L95 110 Q0 130 -95 110 Z" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
  <path d="M-80 -70 Q-60 -110 -30 -80 Q0 -120 30 -80 Q60 -110 80 -70" fill="{col}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
  <rect x="-62" y="-10" width="124" height="44" rx="6" fill="{CARD}" stroke="{INK}" stroke-width="4"/>
  <text y="20" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{22 if len(label) > 6 else 30}" fill="{INK}">{label}</text>
</g></g>'''


def stink(g, x, y, n=3):
    return "".join(f'<path id="{g}{i}" d="M{x + i * 46} {y} q -18 -30 0 -60 q 18 -30 0 -60" fill="none" stroke="{GOOD}" stroke-width="8" stroke-linecap="round"/>' for i in range(n))


def stink_js(g, n, at):
    return "\n      ".join(f'tl.fromTo("#{g}{i}", {{ drawSVG: "0% 0%", opacity: 1 }}, {{ drawSVG: "0% 100%", duration: 0.6, ease: "sine.inOut", repeat: 2, repeatDelay: 0.3 }}, {at + i * 0.2:.2f});' for i in range(n))


# ---------- h00: puncak dunia → disodori kantong ----------
k.add("h00", k.scene("h00", f'''{peak()}
<g id="h00-fl"><line x1="700" y1="600" x2="700" y2="480" stroke="{INK}" stroke-width="7"/>{{{{FLAG "np", 735, 520, 70}}}}</g>
{k.passport("h00-pp", 560, 690, 0.55, body=PURP, rot=-6)}
{bag("h00-b", 820, 700, 0.75)}''', js=[
    k.blink("h00-pp", 0.4),
    'tl.fromTo("#h00-b", { y: -420, rotation: -20, opacity: 0 }, { y: 0, rotation: 0, opacity: 1, duration: 0.6, ease: "bounce.out" }, 0.9);',
    shake("#h00-pp", 1.5, 5, 5), 'tl.fromTo("#h00-pp-mouth", { scaleY: 1 }, { scaleY: -1, duration: 0.2, transformOrigin: "50% 50%" }, 1.5);'], hook=True))

# ---------- h01: untuk kotoranmu — diperiksa ----------
k.add("h01", k.scene("h01", f'''{bag("h01-b", 330, 920, 1.5)}
<g id="h01-po">{{{{ICON "fluent:pile-of-poo", 330, 730, 120}}}}</g>
<g id="h01-cb"><rect x="620" y="650" width="340" height="460" rx="20" fill="{CARD}" stroke="{INK}" stroke-width="6"/>
  <rect x="720" y="630" width="140" height="50" rx="12" fill="{MUTED}" stroke="{INK}" stroke-width="5"/>
  {"".join(f'<rect x="660" y="{y}" width="40" height="40" rx="6" fill="none" stroke="{INK}" stroke-width="4"/><rect x="720" y="{y + 12}" width="200" height="16" rx="8" fill="{MUTED}"/>' for y in (720, 800, 880))}</g>
{"".join(k.check(f"h01-c{i}", 680, 740 + i * 80, 18, 8) for i in range(3))}
{k.stamp("h01-st", 790, 1040, "CHECKED", 320, 110, RED, -10, 52)}''', js=[
    pop("#h01-b", 0.05, "back.out(2)"), pop("#h01-po", 0.4, "back.out(3)"), 'tl.to("#h01-po", { y: 140, opacity: 0, duration: 0.4, ease: "power2.in" }, 0.9);',
    slide("#h01-cb", 1.3, dx=80), *[pop(f"#h01-c{i}", f"{1.6 + i * 0.2:.2f}") for i in range(3)], slam("#h01-st", "D * 0.72")]))

# ---------- s01: "our mountains have begun to stink" ----------
k.add("s01", k.scene("s01", f'''{peak(1180)}
{stink("s01-w", 330, 760, 3)}{stink("s01-v", 640, 640, 3)}
<g id="s01-n">{{{{ICON "fluent:nose", 900, 1060, 150}}}}</g>
<g transform="translate(900 1060) rotate(0)"><g id="s01-q">{k.xmark("s01-x", 0, 0, 70, 14)}</g></g>''', src=True, js=[
    stink_js("s01-w", 3, 0.3), stink_js("s01-v", 3, 0.6), pop("#s01-n", 1.2, "back.out(2)"), pop("#s01-q", 1.7), shake("#s01-n", 1.9, 6, 5)]))

# ---------- s02: terlalu dingin untuk terurai; salju terlalu tipis ----------
k.add("s02", k.scene("s02", f'''{k.card(70, 620, 440, 560)}
<rect x="170" y="700" width="240" height="240" rx="24" fill="{ICE}" stroke="{INK}" stroke-width="6" opacity="0.9"/>
<g id="s02-po">{{{{ICON "fluent:pile-of-poo", 290, 820, 150}}}}</g>
<path d="M190 720 L250 760 M380 720 L340 770" stroke="#FFFFFF" stroke-width="10" stroke-linecap="round"/>
{k.hand(290, 1010, "doesn't break down", 42)}
<g id="s02-cold">{{{{ICON "fluent:cold-face", 430, 690, 100}}}}</g>
{k.card(570, 620, 440, 560)}
<path d="M600 1000 Q790 960 980 1000 L980 1060 L600 1060 Z" fill="{CARD}" stroke="{INK}" stroke-width="5"/>
<path d="M600 1060 L980 1060 L980 1130 L600 1130 Z" fill="{MUTED}" stroke="{INK}" stroke-width="5"/>
<g transform="translate(790 860) rotate(25)"><g id="s02-sh"><rect x="-10" y="-150" width="20" height="170" fill="{BROWN}" stroke="{INK}" stroke-width="4"/>
  <path d="M-50 20 L50 20 L40 100 Q0 120 -40 100 Z" fill="{MUTED}" stroke="{INK}" stroke-width="5"/></g></g>
{k.xmark("s02-x", 870, 760, 40, 14)}
{k.hand(790, 1010 + 150, "snow too thin to dig", 42)}''', src=True, js=[
    pop("#s02-po", 0.2, "back.out(2)"), pop("#s02-cold", 0.7, "back.out(2)"), shake("#s02-cold", 1.0, 4, 5),
    'tl.fromTo("#s02-sh", { y: -60 }, { y: 30, duration: 0.25, yoyo: true, repeat: 3, ease: "power2.in" }, D * 0.55);',
    pop("#s02-x", "D * 0.55 + 1.0")]))

# ---------- s04: bubuk → padat, hampir tak berbau; ±8.000 kantong ----------
k.add("s04", k.scene("s04", f'''{bag("s04-b", 260, 900, 1.25, "POWDER")}
<g id="s04-pw">{"".join(f'<circle cx="{220 + (i * 37) % 90}" cy="{700 + (i * 53) % 90}" r="9" fill="{HI}" stroke="{INK}" stroke-width="3"/>' for i in range(8))}</g>
<path id="s04-ar" d="M440 900 L540 900" stroke="{INK}" stroke-width="10" stroke-linecap="round"/>
<path id="s04-arh" d="M518 878 L544 900 L518 922" fill="none" stroke="{INK}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<g id="s04-bl"><rect x="600" y="780" width="220" height="200" rx="18" fill="{BROWN}" stroke="{INK}" stroke-width="6"/>
  <text x="710" y="895" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="44" fill="#FFFFFF">SOLID</text></g>
<g id="s04-no">{{{{ICON "fluent:nose", 920, 800, 110}}}}</g>{k.check("s04-ok", 930, 900, 30, 12)}
{k.hand(840, 1060, "almost odourless", 46)}
<g id="s04-n">{k.chip("s04-nc", 540, 1180, "≈ 8,000 bags ordered", 520, 84, HI, 42)}</g>''', src=True, js=[
    pop("#s04-b", 0.1, "back.out(2)"),
    'tl.fromTo("#s04-pw", { y: -120, opacity: 0 }, { y: 0, opacity: 1, duration: 0.6, ease: "power1.in" }, 0.5);',
    'tl.fromTo("#s04-ar", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.3 }, 1.4);', 'tl.fromTo("#s04-arh", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 1.65);',
    pop("#s04-bl", 1.8, "back.out(2)"), pop("#s04-no", 2.6), pop("#s04-ok", 3.0), pop("#s04-n", "D * 0.72", "back.out(2)")]))

# ---------- s06: lalu 2026 — makin ketat ----------
k.add("s06", k.scene("s06", f'''<g id="s06-doc" transform="rotate(-3 540 900)">{k.card(200, 620, 680, 560)}
  <rect x="200" y="620" width="680" height="90" rx="22" fill="{INK}"/>
  <text x="540" y="680" text-anchor="middle" font-family="Mono" font-weight="700" font-size="36" fill="#FFFFFF" letter-spacing="3">EVEREST RULES · 2026</text>
  <g fill="{MUTED}"><rect x="260" y="770" width="520" height="22" rx="11"/><rect x="260" y="830" width="460" height="22" rx="11"/><rect x="260" y="890" width="500" height="22" rx="11"/></g></g>
{k.stamp("s06-st", 560, 1060, "STRICTER", 440, 130, RED, -8, 66)}''', js=[slide("#s06-doc", 0.05, dy=80), slam("#s06-st", 1.2), shake("#s06-stage", 1.42, 6, 3)]))

# ---------- s07: kantong pribadi ditolak; bawa 2 kg dari atas Camp II ----------
k.add("s07", k.scene("s07", f'''{k.card(70, 620, 440, 440)}
<g id="s07-own">{{{{ICON "fluent:shopping-bags", 290, 800, 170}}}}</g>{k.xmark("s07-x", 290, 800, 90, 18)}
{k.hand(290, 1010, "your own bag", 44)}
{k.card(570, 620, 440, 440)}
{bag("s07-off", 790, 810, 0.9, "OFFICIAL")}{k.check("s07-ok", 930, 690, 30, 12)}
{k.hand(790, 1010, "official only", 44)}
<g id="s07-c2"><rect x="70" y="1100" width="940" height="140" rx="20" fill="{HI}" stroke="{INK}" stroke-width="6"/>
  {{{{ICON "fluent:wastebasket", 170, 1170, 90}}}}
  <text x="560" y="1188" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{INK}">+ 2 kg trash from above Camp II</text></g>''', src=True, js=[
    pop("#s07-own", 0.2, "back.out(2)"), pop("#s07-x", 0.9), pop("#s07-off", 1.6, "back.out(2)"), pop("#s07-ok", 2.1), slide("#s07-c2", "D * 0.6", dy=60)]))

# ---------- s08: 8 kg + 2 kg ----------
k.add("s08", k.scene("s08", f'''<rect x="140" y="1140" width="800" height="40" rx="20" fill="{MUTED}" stroke="{INK}" stroke-width="6"/>
<g id="s08-a"><rect x="260" y="760" width="300" height="380" rx="16" fill="{LILAC}" stroke="{INK}" stroke-width="7"/>
  <text x="410" y="980" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="110" fill="{INK}">8 kg</text></g>
<g id="s08-b"><rect x="600" y="1000" width="220" height="140" rx="16" fill="{HI}" stroke="{INK}" stroke-width="7"/>
  <text x="710" y="1095" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="76" fill="{RED}">+2</text></g>
{k.passport("s08-pp", 880, 860, 0.5, body=PURP, rot=8)}''', src=True, js=[
    'tl.fromTo("#s08-a", { y: -500 }, { y: 0, duration: 0.55, ease: "bounce.out" }, 0.1);',
    'tl.fromTo("#s08-b", { y: -600 }, { y: 0, duration: 0.55, ease: "bounce.out" }, 1.3);', shake("#s08-stage", 1.85, 5, 3),
    pop("#s08-pp", 2.0, "back.out(2)"), k.blink("s08-pp", 2.6)]))

k.write(sys.argv[1])
