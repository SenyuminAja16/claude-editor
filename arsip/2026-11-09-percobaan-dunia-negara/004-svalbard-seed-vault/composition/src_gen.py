# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""004-svalbard-seed-vault (EN, Passport Doodle) — palet dasar seri Cuma di Negara Ini; kulit EN memetakan warna + rough.js otomatis."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NAVY, PINK, HI, BLUE, CARD, MUTED, SEA, LAND, SNOW, GOLD = "#14213D", "#E4572E", "#FFC93C", "#2A9D8F", "#fffaf1", "#9AA5B1", "#9ED8E6", "#D9CBB3", "#E9E1D2", "#D9A53A"
k = Kit({"ink": NAVY, "accent": PINK, "hi": HI, "card": CARD, "good": BLUE, "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def mountain(y=1180):
    return (f'<path d="M60 {y} L330 640 L470 820 L620 560 L1020 {y} Z" fill="{CARD}" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M290 720 L330 640 L380 705 M575 650 L620 560 L680 650" fill="none" stroke="{SEA}" stroke-width="10" stroke-linecap="round"/>')


def vault(g, x, y, s=1.0):
    """Pintu masuk brankas: baji beton dengan pintu (anak -door)."""
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  <path d="M-170 120 L-120 -120 L120 -120 L170 120 Z" fill="{MUTED}" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>
  <rect x="-70" y="-30" width="140" height="150" fill="{NAVY}"/>
  <g id="{g}-door"><rect x="-70" y="-30" width="140" height="150" fill="{LAND}" stroke="{NAVY}" stroke-width="6"/>
    <circle cx="0" cy="45" r="30" fill="none" stroke="{NAVY}" stroke-width="6"/><path d="M-30 45 H30 M0 15 V75" stroke="{NAVY}" stroke-width="5"/></g>
  <path d="M-110 -100 L110 -100" stroke="{SEA}" stroke-width="10" stroke-linecap="round"/>
</g></g>'''


def box(g, x, y, s=1.0, label="SEEDS"):
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  <rect x="-90" y="-60" width="180" height="120" rx="8" fill="{LAND}" stroke="{NAVY}" stroke-width="6"/>
  <rect x="-90" y="-14" width="180" height="26" fill="{HI}" stroke="{NAVY}" stroke-width="4"/>
  <text y="44" text-anchor="middle" font-family="Mono" font-weight="700" font-size="26" fill="{NAVY}">{label}</text>
</g></g>'''


def drawline(sel, at, d=0.5):
    return f'tl.fromTo("{sel}", {{ drawSVG: "0% 0%" }}, {{ drawSVG: "0% 100%", duration: {d}, ease: "power2.out" }}, {at});'


# ---------- h00: hook — pintu brankas terbuka, kotak benih keluar ----------
k.add("h00", k.scene("h00", f'''{mountain()}
{vault("h00-v", 540, 1060, 1.0)}
{box("h00-b", 540, 1100, 0.75, "2015")}
{k.passport("h00-pp", 170, 1080, 0.62, rot=-8)}
<g id="h00-snow">{"".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{SEA}"/>' for x, y in ((150, 600), (420, 560), (760, 620), (930, 700), (260, 760), (880, 880)))}</g>''', js=[
    'tl.fromTo("#h00-v-door", { scaleX: 1, transformOrigin: "0% 50%" }, { scaleX: 0.12, duration: 0.5, ease: "power3.inOut" }, 0.3);',
    'tl.fromTo("#h00-b", { y: -40, scale: 0.4, opacity: 0 }, { y: 60, scale: 1, opacity: 1, duration: 0.6, ease: "back.out(1.6)" }, 0.8);',
    k.blink("h00-pp", 1.0), 'tl.fromTo("#h00-pp", { rotation: 0 }, { rotation: 6, duration: 0.25, yoyo: true, repeat: 3, svgOrigin: "170 1160" }, 1.4);',
    'tl.fromTo("#h00-snow", { y: -30 }, { y: 40, duration: D, ease: "none" }, 0);'], hook=True))

# ---------- h01: bukan kiamat — perang ----------
k.add("h01", k.scene("h01", f'''{k.card(70, 620, 440, 520)}
<g id="h01-cm">{{{{ICON "fluent:comet", 290, 830, 220}}}}</g>{k.xmark("h01-x", 290, 830, 110, 20)}
{k.hand(290, 1080, "doomsday", 52)}
{k.card(570, 620, 440, 520, "#FBE9E9")}
<g id="h01-bd">{{{{ICON "fluent:classical-building", 790, 830, 200}}}}</g>
<g transform="translate(790 960) rotate(-8)"><g id="h01-cl">{k.tag("h01-tg", 0, 0, "CLOSED", 220, PINK, 0, 44)}</g></g>
{k.hand(790, 1080, "a genebank", 52)}''', js=[
    pop("#h01-cm", 0.05, "back.out(2)"), pop("#h01-x", 0.5),
    slide("#h01-bd", "D * 0.45", dx=80), slam("#h01-cl", "D * 0.45 + 0.5")]))

# ---------- s01: Norwegia bayar, tak bisa membuka ----------
k.add("s01", k.scene("s01", f'''<g id="s01-fl">{{{{FLAG "no", 230, 700, 200}}}}</g>
<g id="s01-cn">{"".join(f'<g id="s01-c{i}"><circle cx="{230 + i * 60}" cy="{900 - i * 40}" r="34" fill="{HI}" stroke="{NAVY}" stroke-width="5"/><text x="{230 + i * 60}" y="{912 - i * 40}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="34" fill="{NAVY}">kr</text></g>' for i in range(3))}</g>
{k.hand(260, 1060, "pays the bills", 48)}
{box("s01-b", 760, 880, 1.6, "SEALED")}
<g id="s01-lk">{{{{ICON "fluent:locked", 760, 740, 130}}}}</g>
{k.passport("s01-pp", 960, 1000, 0.45, rot=10)}
{k.xmark("s01-x", 600, 1100, 30, 12)}{k.hand(740, 1180, "can't open it", 48)}''', src=True, js=[
    pop("#s01-fl", 0.1, "back.out(2)"), *[pop(f"#s01-c{i}", f"{0.5 + i * 0.25:.2f}") for i in range(3)],
    pop("#s01-b", "D * 0.4", "back.out(2)"), pop("#s01-lk", "D * 0.4 + 0.4"),
    'tl.fromTo("#s01-pp", { x: 0 }, { x: -60, duration: 0.4, ease: "power2.out" }, D * 0.55);',
    shake("#s01-b", "D * 0.55 + 0.4", 6, 4), pop("#s01-x", "D * 0.55 + 0.6"), k.blink("s01-pp", "D * 0.55 + 0.9")]))

# ---------- s03: lemari deposit berisi tanaman ----------
cells = []
for i in range(9):
    x, y = 260 + (i % 3) * 280, 700 + (i // 3) * 190
    cells.append(f'<g id="s03-d{i}"><rect x="{x - 120}" y="{y - 80}" width="240" height="160" rx="10" fill="{MUTED}" stroke="{NAVY}" stroke-width="6"/>'
                 f'<circle cx="{x + 90}" cy="{y}" r="10" fill="{NAVY}"/></g><g id="s03-p{i}">{{{{ICON "{"fluent:seedling" if i % 2 == 0 else "fluent:sheaf-of-rice"}", {x - 10}, {y}, 100}}}}</g>')
k.add("s03", k.scene("s03", "".join(cells), js=[
    *[pop(f"#s03-d{i}", f"{0.05 * i:.2f}", "back.out(2)", 0.25) for i in range(9)],
    *[pop(f"#s03-p{i}", f"{0.6 + 0.12 * i:.2f}") for i in range(9)]]))

# ---------- s06: lalu mereka melakukan INI ----------
k.add("s06", k.scene("s06", f'''{k.passport("s06-pp", 540, 900, 1.25)}
<g font-family="Jakarta" font-weight="800" fill="{PINK}" stroke="{NAVY}" stroke-width="6" paint-order="stroke">
  <text id="s06-e1" x="770" y="760" font-size="140">!</text><text id="s06-e2" x="250" y="800" font-size="110">?</text></g>''', js=[
    pop("#s06-pp", 0.05, "back.out(2)"), k.blink("s06-pp", 0.6), pop("#s06-e1", 0.8, "back.out(3)"), pop("#s06-e2", 1.1),
    'tl.to("#s06-pp", { y: -30, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 1.3);']))

# ---------- s07: ditanam → tumbuh → disetor balik (siklus) ----------
nodes = [(540, 700, "fluent:package"), (780, 920, "fluent:seedling"), (540, 1140, "fluent:sheaf-of-rice"), (300, 920, "fluent:snow-capped-mountain")]
labs = [(770, 700, "withdrawn"), (930, 1050, "planted"), (770, 1170, "grown"), (170, 1050, "sent back")]
nd = "".join(f'<g id="s07-n{i}"><circle cx="{x}" cy="{y}" r="88" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>{{{{ICON "{ic}", {x}, {y - 4}, 110}}}}</g>' for i, (x, y, ic) in enumerate(nodes))
lb = "".join(k.hand(x, y, t, 44, gid=f"s07-l{i}") for i, (x, y, t) in enumerate(labs))
arcs = ['M625 730 Q730 760 760 835', 'M760 1005 Q730 1100 625 1115', 'M455 1115 Q350 1100 320 1005', 'M320 835 Q350 760 455 730']
ar = "".join(f'<path id="s07-a{i}" d="{d}" fill="none" stroke="{BLUE}" stroke-width="10" stroke-linecap="round"/>' for i, d in enumerate(arcs))
k.add("s07", k.scene("s07", f'''{ar}{nd}{lb}
{k.check("s07-ok", 540, 920, 50, 18)}''', src=True, js=[
    *[x for i in range(4) for x in (pop(f"#s07-n{i}", f"{0.3 + i * 0.85:.2f}", "back.out(2)"), pop(f"#s07-l{i}", f"{0.45 + i * 0.85:.2f}"), drawline(f"#s07-a{i}", f"{0.6 + i * 0.85:.2f}", 0.5))],
    pop("#s07-ok", "D * 0.82", "back.out(3)")]))

# ---------- s08: air lelehan masuk terowongan ----------
k.add("s08", k.scene("s08", f'''<path d="M60 1200 L60 760 Q300 600 560 620 Q820 640 1020 820 L1020 1200 Z" fill="{CARD}" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round"/>
<rect x="120" y="980" width="640" height="90" fill="{MUTED}" stroke="{NAVY}" stroke-width="6"/>
<rect x="760" y="900" width="200" height="250" rx="10" fill="{LAND}" stroke="{NAVY}" stroke-width="6"/>
{box("s08-b1", 860, 980, 0.5, "")}{box("s08-b2", 860, 1080, 0.5, "")}
<rect id="s08-w" x="126" y="1030" width="260" height="34" fill="{SEA}"/>
<g id="s08-dr">{"".join(f'<path d="M{x} {y} q -14 22 0 32 q 14 -10 0 -32 Z" fill="{SEA}" stroke="{NAVY}" stroke-width="3"/>' for x, y in ((180, 880), (250, 840), (320, 900)))}</g>
{k.hand(250, 1140, "entrance tunnel", 44)}{k.hand(860, 880, "seeds", 44)}
{k.check("s08-ok", 960, 860, 30, 12)}''', src=True, js=[
    'tl.fromTo("#s08-dr", { y: -60, opacity: 0 }, { y: 80, opacity: 1, duration: 1.0, ease: "power1.in", repeat: 1 }, 0.3);',
    'tl.fromTo("#s08-w", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: D * 0.5, ease: "power1.inOut" }, 1.0);',
    pop("#s08-ok", "D * 0.78", "back.out(3)")]))

# ---------- s09: €20 juta, kedap air; "no one thought summers would be so warm" ----------
k.add("s09", k.scene("s09", f'''<g id="s09-sun">{{{{ICON "fluent:sun", 860, 680, 170}}}}</g>
<rect x="100" y="760" width="620" height="110" rx="12" fill="{MUTED}" stroke="{NAVY}" stroke-width="7"/>
<rect id="s09-wp" x="100" y="760" width="620" height="110" rx="12" fill="none" stroke="{BLUE}" stroke-width="16"/>
{k.hand(410, 830, "waterproof tunnel", 46)}
<g id="s09-eu">{k.chip("s09-c", 300, 960, "≈ €20 million", 380, 90, HI, 46)}</g>
<g id="s09-q"><rect x="110" y="1040" width="860" height="200" rx="18" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
  {k.hand(540, 1120, '"No one thought summers', 54)}{k.hand(540, 1190, 'would be so warm."', 54)}</g>''', src=True, js=[
    pop("#s09-sun", 0.1, "back.out(2)"), 'tl.to("#s09-sun", { rotation: 20, duration: D, ease: "none", svgOrigin: "860 680" }, 0);',
    drawline("#s09-wp", 0.6, 0.9), pop("#s09-eu", 1.4, "back.out(2)"),
    slide("#s09-q", "D * 0.45", dy=60)]))

k.write(sys.argv[1])
