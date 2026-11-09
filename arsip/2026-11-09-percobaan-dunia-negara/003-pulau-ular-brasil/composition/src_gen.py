# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""003-pulau-ular-brasil — adegan buatan sendiri (palet seri Tempat Misterius: malam, krem, oranye, cyan; bukan horor)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NIGHT, DEEP, CREAM, ORANGE, CYAN, FOG, CONTOUR, GOLD, GOOD = "#0B1D2E", "#0B3954", "#F6EFE3", "#E4572E", "#5EEAD4", "#3A506B", "#8FB8C9", "#FFD166", "#2A9D8F"
GREEN, GREEN2, SNAKE, SNAKE2 = "#3E8E5A", "#2E6B45", "#D9A441", "#9C6B1E"
k = Kit({"ink": NIGHT, "accent": ORANGE, "hi": CYAN, "card": CREAM, "good": GOOD, "muted": CONTOUR})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def H(x, y, t, fs=48, col=CREAM, gid=""):
    return k.hand(x, y, t, fs, col, gid=gid)


def snake(g, x, y, s=1.0, flip=False):
    """Ular emas melingkar, kepala di kanan atas — waspada-lucu, bukan monster."""
    body = "M-150 70 C-150 -10 -40 -10 -40 50 C-40 110 70 110 70 40 C70 -10 110 -40 150 -50"
    blot = "".join(f'<circle cx="{cx}" cy="{cy}" r="9" fill="{SNAKE2}"/>' for cx, cy in ((-140, 40), (-100, 10), (-55, 30), (-30, 90), (20, 100), (60, 70), (95, -15)))
    sx = -s if flip else s
    return f'''<g transform="translate({x} {y}) scale({sx} {s})"><g id="{g}">
  <path d="{body}" fill="none" stroke="{NIGHT}" stroke-width="46" stroke-linecap="round"/>
  <path d="{body}" fill="none" stroke="{SNAKE}" stroke-width="32" stroke-linecap="round"/>
  {blot}
  <g id="{g}-hd" transform="translate(160 -55) rotate(-18)">
    <path id="{g}-tg" d="M44 4 L74 4 L84 -6 M74 4 L84 14" fill="none" stroke="{ORANGE}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
    <path d="M-26 -22 Q30 -34 50 0 Q30 34 -26 22 Q-38 0 -26 -22 Z" fill="{SNAKE}" stroke="{NIGHT}" stroke-width="7" stroke-linejoin="round"/>
    <circle cx="16" cy="-8" r="10" fill="#FFFFFF" stroke="{NIGHT}" stroke-width="4"/><circle cx="19" cy="-8" r="4" fill="{NIGHT}"/>
  </g>
</g></g>'''


def tongue(g, at, n=3):
    return f'tl.fromTo("#{g}-tg", {{ scaleX: 0.3, transformOrigin: "44px 4px" }}, {{ scaleX: 1, duration: 0.15, yoyo: true, repeat: {n * 2 - 1}, ease: "sine.inOut" }}, {at});'


def sway(g, at, n=3, r=4):
    return f'tl.fromTo("#{g}-hd", {{ rotation: -18 }}, {{ rotation: {-18 + r}, duration: 0.5, yoyo: true, repeat: {n * 2 - 1}, ease: "sine.inOut", svgOrigin: "160 -55" }}, {at});'


def island(g, x, y, s=1.0, light=True):
    lh = (f'<g transform="translate(70 -150)"><rect x="-14" y="-70" width="28" height="74" fill="{CREAM}" stroke="{NIGHT}" stroke-width="5"/>'
          f'<rect x="-14" y="-46" width="28" height="12" fill="{ORANGE}"/><path d="M-20 -70 L0 -94 L20 -70 Z" fill="{ORANGE}" stroke="{NIGHT}" stroke-width="5" stroke-linejoin="round"/>'
          f'<polygon id="{g}-beam" points="0,-82 200,-130 200,-34" fill="{GOLD}" opacity="0.35"/></g>') if light else ""
    trees = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GREEN}" stroke="{NIGHT}" stroke-width="5"/>' for cx, cy, r in ((-120, -60, 48), (-60, -110, 58), (10, -90, 52), (-170, -10, 38), (120, -40, 40)))
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  {lh}
  <path d="M-260 30 Q-230 -40 -160 -60 Q-40 -170 60 -120 Q170 -90 230 -10 Q260 20 250 40 Z" fill="{GREEN2}" stroke="{NIGHT}" stroke-width="6" stroke-linejoin="round"/>
  {trees}
  <path d="M-260 30 L250 40 L230 70 L-240 66 Z" fill="#6B7B8C" stroke="{NIGHT}" stroke-width="6" stroke-linejoin="round"/>
</g></g>'''


def sea(y0=1000, y1=1250, gid="sea"):
    waves = "".join(f'<path d="M{x} {y} q 30 -16 60 0 t 60 0" fill="none" stroke="{CONTOUR}" stroke-width="4" opacity="0.5"/>'
                    for y in range(y0 + 50, y1 - 20, 70) for x in range(100 + (y // 70 % 2) * 60, 960, 240))
    return f'<g id="{gid}"><rect x="60" y="{y0}" width="960" height="{y1 - y0}" rx="24" fill="{DEEP}" stroke="{CONTOUR}" stroke-width="4"/>{waves}</g>'


def phone(x, y, w=440, h=640):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="46" fill="{NIGHT}" stroke="{CREAM}" stroke-width="7"/>'
            f'<rect x="{x + 22}" y="{y + 60}" width="{w - 44}" height="{h - 110}" rx="16" fill="{CREAM}"/>'
            f'<rect x="{x + w / 2 - 50}" y="{y + 24}" width="100" height="14" rx="7" fill="{FOG}"/>')


def shield(g, x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path id="{g}" d="M0 -230 L190 -160 Q190 90 0 210 Q-190 90 -190 -160 Z" '
            f'fill="{CYAN}" fill-opacity="0.14" stroke="{CYAN}" stroke-width="12" stroke-linejoin="round"/></g>')


# ---------- h00: hook — pulau tertutup; perisai pindah dari "kamu" ke ular ----------
k.add("h00", k.scene("h00", f'''{sea(930, 1250)}
{island("h00-is", 600, 960, 1.0)}
<g id="h00-sign"><rect x="182" y="860" width="16" height="200" fill="{CREAM}" stroke="{NIGHT}" stroke-width="4"/>
  <rect x="90" y="760" width="200" height="120" rx="12" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
  <text x="190" y="812" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="34" fill="{ORANGE}">DILARANG</text>
  <text x="190" y="852" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="30" fill="{NIGHT}">MENDARAT</text></g>
<g id="h00-boat">{{{{ICON "fluent:man-rowing-boat", 820, 1150, 180}}}}</g>
<g id="h00-sh">{shield("h00-shp", 820, 1080, 0.55)}</g>
{snake("h00-sn", 560, 870, 0.55)}''', js=[
    'tl.fromTo("#h00-boat", { x: 0 }, { x: 70, duration: D, ease: "none" }, 0);',
    'tl.fromTo("#h00-is-beam", { opacity: 0.1 }, { opacity: 0.45, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0);',
    shake("#h00-sign", 0.5, 4, 3),
    'tl.fromTo("#h00-sh", { opacity: 1 }, { opacity: 0.25, duration: 0.15, yoyo: true, repeat: 3 }, 1.0);',
    'tl.to("#h00-sh", { x: -260, y: -200, scale: 1, duration: 0.6, ease: "power3.inOut" }, D * 0.62);',
    pop("#h00-sn", "D * 0.62 + 0.3", "back.out(2)"), tongue("h00-sn", "D * 0.62 + 0.6", 2)], hook=True))

# ---------- h01: ularnya yang dilindungi — dari kita ----------
k.add("h01", k.scene("h01", f'''{shield("h01-sh", 540, 900, 1.25)}
{snake("h01-sn", 520, 920, 1.0)}
<g id="h01-ppl">{{{{ICON "fluent:man-rowing-boat", 180, 1170, 170}}}}</g>
<path id="h01-ar" d="M260 1100 Q300 1020 340 1000" fill="none" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>
{k.xmark("h01-x", 350, 990, 26, 12)}''', js=[
    'tl.fromTo("#h01-sh", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.7, ease: "power2.out" }, 0.1);',
    pop("#h01-sn", 0.2, "back.out(2)"), sway("h01-sn", 0.6, 2), tongue("h01-sn", 0.9, 2),
    slide("#h01-ppl", 1.2, dx=-80),
    'tl.fromTo("#h01-ar", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.3 }, 1.6);',
    pop("#h01-x", 1.9), shake("#h01-ppl", 2.0, 5, 3)]))

# ---------- s01: kata internet ----------
posts = [("s01-p1", 690, "5 ular / m²!!"), ("s01-p2", 820, "bisa MELELEHKAN daging!"), ("s01-p3", 950, "pulau PALING mematikan!")]
ps = "".join(f'<g id="{g}"><rect x="260" y="{y - 46}" width="520" height="92" rx="18" fill="#FFFFFF" stroke="{NIGHT}" stroke-width="4"/>'
             f'<circle cx="302" cy="{y}" r="22" fill="{FOG}"/><text x="338" y="{y + 11}" font-family="Jakarta" font-weight="800" font-size="{31 if len(t) > 16 else 36}" fill="{NIGHT}">{t}</text></g>'
             for g, y, t in posts)
k.add("s01", k.scene("s01", f'''{phone(230, 580, 600, 640)}
{ps}
<g id="s01-fx">{{{{ICON "fluent:face-screaming-in-fear", 920, 640, 140}}}}</g>
{k.stamp("s01-st", 560, 1090, "MITOS?", 360, 150, ORANGE, -10, 64, oval=True, fill=CREAM)}''', src=True, js=[
    *[pop(f"#{g}", f"{0.35 + i * 0.55:.2f}", "back.out(2)") for i, (g, _, _) in enumerate(posts)],
    pop("#s01-fx", 1.0, "back.out(2)"), shake("#s01-fx", 1.3, 6, 5),
    slam("#s01-st", "D * 0.7")]))

# ---------- s04: bisa terkuat? mitos — antibisa biasa bekerja ----------
k.add("s04", k.scene("s04", f'''{k.card(70, 600, 440, 520)}
{snake("s04-sn", 270, 840, 0.62)}
{k.hand(290, 1060, "bisa jararaca-ilhoa", 40)}
<g id="s04-cr">{{{{ICON "fluent:crown", 290, 650, 110}}}}</g>{k.xmark("s04-cx", 290, 650, 40, 14)}
<path id="s04-ar" d="M530 860 L590 860" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
<path id="s04-arh" d="M570 838 L596 860 L570 882" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<g id="s04-R">{k.card(610, 600, 400, 520, "#E6F7F4")}
  {{{{ICON "fluent:test-tube", 810, 830, 200}}}}
  {k.hand(810, 1060, "antibisa Bothrops", 40)}</g>
{k.check("s04-ok", 930, 690, 36, 14)}''', src=True, js=[
    slide("#s04-sn", 0.1, dx=-60), tongue("s04-sn", 0.5, 2), pop("#s04-cr", 0.8, "back.out(2)"), pop("#s04-cx", 1.6),
    'tl.fromTo("#s04-ar", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.3 }, D * 0.55);',
    'tl.fromTo("#s04-arh", { opacity: 0 }, { opacity: 1, duration: 0.1 }, D * 0.55 + 0.25);',
    slide("#s04-R", "D * 0.6", dx=80), pop("#s04-ok", "D * 0.6 + 0.5")]))

# ---------- s05: kenapa cuma di sini? (sapuan senter) ----------
k.add("s05", k.scene("s05", f'''{sea(960, 1250)}
{island("s05-is", 540, 990, 1.05, light=False)}
<polygon id="s05-beam" points="90,1240 380,640 620,640" fill="{GOLD}" opacity="0.28"/>
<g font-family="Jakarta" font-weight="800" fill="{CYAN}" stroke="{NIGHT}" stroke-width="6" paint-order="stroke">
  <text id="s05-q1" x="300" y="780" font-size="110">?</text><text id="s05-q2" x="760" y="720" font-size="90">?</text><text id="s05-q3" x="840" y="900" font-size="120">?</text></g>
<g id="s05-fl">{{{{ICON "fluent:flashlight", 150, 1180, 140}}}}</g>''', js=[
    'tl.fromTo("#s05-beam", { rotation: -18 }, { rotation: 22, duration: 2.2, ease: "sine.inOut", svgOrigin: "90 1240", yoyo: true, repeat: 1 }, 0);',
    pop("#s05-q1", 0.5), pop("#s05-q2", 0.9), pop("#s05-q3", 1.3)]))

# ---------- s06: laut naik, ular terjebak ----------
k.add("s06", k.scene("s06", f'''<rect x="60" y="600" width="960" height="650" rx="24" fill="{NIGHT}" stroke="{CONTOUR}" stroke-width="4"/>
<path d="M60 1250 L60 820 Q200 790 330 840 Q430 900 520 1060 Q600 1120 660 1030 Q720 900 820 880 Q930 870 1020 920 L1020 1250 Z" fill="{GREEN2}" stroke="{NIGHT}" stroke-width="6"/>
{H(200, 780, "daratan", 50)}{H(830, 840, "pulau", 50)}
{snake("s06-s1", 830, 960, 0.35)}{snake("s06-s2", 210, 900, 0.32, flip=True)}
<rect id="s06-w" x="62" y="980" width="956" height="268" rx="0" fill="{DEEP}" opacity="0.92"/>
<g id="s06-wv" opacity="0">{"".join(f'<path d="M{x} 990 q 30 -16 60 0 t 60 0" fill="none" stroke="{CONTOUR}" stroke-width="5"/>' for x in range(90, 1000, 160))}</g>
<g id="s06-lock">{k.chip("s06-c", 830, 1150, "terjebak", 260, 76, GOLD, 40)}</g>''', src=True, js=[
    'tl.fromTo("#s06-w", { scaleY: 0.05, transformOrigin: "50% 100%" }, { scaleY: 1, duration: D * 0.5, ease: "power1.inOut" }, 0.5);',
    'tl.fromTo("#s06-wv", { opacity: 0, y: 260 }, { opacity: 1, y: 0, duration: D * 0.5, ease: "power1.inOut" }, 0.5);',
    'tl.to("#s06-s2", { opacity: 0, duration: 0.5 }, D * 0.4);',
    tongue("s06-s1", 1.0, 3), pop("#s06-lock", "D * 0.68", "back.out(2.5)")]))

# ---------- s07: tidak ada tikus → burung migran ----------
k.add("s07", k.scene("s07", f'''<g id="s07-rat">{k.card(70, 600, 300, 300)}{{{{ICON "fluent:rat", 220, 740, 170}}}}</g>{k.xmark("s07-rx", 220, 750, 80, 18)}
{H(220, 950, "tikus: nol", 46)}
<path d="M560 1250 Q600 1000 540 820" fill="none" stroke="#7A5230" stroke-width="30" stroke-linecap="round"/>
<path d="M560 980 Q700 950 820 990" fill="none" stroke="#7A5230" stroke-width="18" stroke-linecap="round"/>
<circle cx="540" cy="780" r="110" fill="{GREEN}" stroke="{NIGHT}" stroke-width="5"/>
{snake("s07-sn", 700, 950, 0.42)}
<g id="s07-bird">{{{{ICON "fluent:bird", 940, 650, 130}}}}</g>
<path id="s07-path" d="M980 600 Q860 560 800 720" fill="none" stroke="{CONTOUR}" stroke-width="5" stroke-dasharray="12 10"/>
{H(880, 1160, "burung migran", 46)}''', src=True, js=[
    pop("#s07-rat", 0.1, "back.out(2)"), pop("#s07-rx", 0.6),
    'tl.fromTo("#s07-path", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.8 }, 1.4);',
    'tl.fromTo("#s07-bird", { x: 200, y: -60, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 1.0, ease: "sine.out" }, 1.4);',
    'tl.to("#s07-bird", { y: -14, duration: 0.3, yoyo: true, repeat: 5, ease: "sine.inOut" }, 2.4);',
    sway("s07-sn", 2.0, 2, 8), tongue("s07-sn", 2.6, 2)]))

# ---------- s08: dugaan — bisa melemah untuk mamalia ----------
k.add("s08", k.scene("s08", f'''{snake("s08-sn", 290, 880, 0.75)}
{k.card(600, 600, 410, 560)}
{{{{ICON "fluent:mouse", 805, 720, 150}}}}
<text x="805" y="860" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{NIGHT}">efek ke mamalia</text>
<rect x="660" y="900" width="290" height="60" rx="30" fill="#FFFFFF" stroke="{NIGHT}" stroke-width="5"/>
<rect id="s08-bar" x="668" y="908" width="274" height="44" rx="22" fill="{ORANGE}"/>
<text id="s08-q" x="805" y="1080" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="110" fill="{ORANGE}">?</text>
{k.chip("s08-ch", 540, 1210, "salah satu dugaan", 470, 80, GOLD, 40)}''', src=True, js=[
    pop("#s08-sn", 0.1, "back.out(2)"), tongue("s08-sn", 0.6, 2),
    'tl.fromTo("#s08-bar", { scaleX: 1, transformOrigin: "0% 50%" }, { scaleX: 0.3, duration: 1.4, ease: "power2.inOut" }, D * 0.4);',
    pop("#s08-q", "D * 0.4 + 1.3"), pop("#s08-ch", 0.9, "back.out(2)")]))

# ---------- s10: mitos seram → perburuan naik ----------
k.add("s10", k.scene("s10", f'''{phone(80, 600, 360, 560)}
<g id="s10-p"><rect x="110" y="740" width="300" height="90" rx="16" fill="#FFFFFF" stroke="{NIGHT}" stroke-width="4"/>
  <text x="260" y="798" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="30" fill="{NIGHT}">PALING seram!</text></g>
<g id="s10-v">{k.chip("s10-vc", 260, 930, "jutaan views", 260, 70, GOLD, 34)}</g>
<path id="s10-ar" d="M470 900 L560 900" stroke="{CREAM}" stroke-width="10" stroke-linecap="round"/>
<path id="s10-arh" d="M540 878 L566 900 L540 922" fill="none" stroke="{CREAM}" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
<g id="s10-R">{k.card(600, 600, 410, 560)}
  {{{{ICON "fluent:pirate-flag", 700, 720, 110}}}}{{{{ICON "fluent:money-with-wings", 900, 720, 110}}}}
  <path d="M660 1080 L740 1010 L810 1040 L940 880" fill="none" stroke="{ORANGE}" stroke-width="14" stroke-linecap="round" stroke-linejoin="round" id="s10-ln"/>
  <text x="805" y="1130" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{NIGHT}">perdagangan ilegal</text></g>''', src=True, js=[
    pop("#s10-p", 0.2, "back.out(2)"), pop("#s10-v", 0.7, "back.out(2)"),
    'tl.fromTo("#s10-ar", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.3 }, 1.4);',
    'tl.fromTo("#s10-arh", { opacity: 0 }, { opacity: 1, duration: 0.1 }, 1.65);',
    slide("#s10-R", 1.6, dx=80),
    'tl.fromTo("#s10-ln", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.9, ease: "power2.out" }, 2.1);']))

k.write(sys.argv[1])
