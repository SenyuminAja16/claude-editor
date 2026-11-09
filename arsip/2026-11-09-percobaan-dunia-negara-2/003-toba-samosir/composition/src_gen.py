# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 003-toba-samosir (Tempat Misterius, tema malam ekspedisi).
Kepatuhan: legenda Batak digambar hormat (buku cerita); magma digambar lembut, tanpa nada kiamat; tanpa wajah orang nyata."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NIGHT, CREAM, CYAN, ORANGE, SUN = "#0B1D2E", "#F6EFE3", "#5EEAD4", "#E4572E", "#FFD166"
LAND, LAND2, SEA, WATER, MUTED, SAND = "#3A506B", "#2B3E56", "#0B3954", "#1F6F95", "#8FB8C9", "#C9A66B"
k = Kit({"ink": NIGHT, "accent": ORANGE, "hi": CYAN, "card": CREAM, "good": "#2A9D8F", "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade

SURF = 900  # permukaan air di penampang


def section(g, magma=True, glow=False):
    """Penampang kaldera: dinding, air (permukaan y 900), pulau `{g}-isl` (puncak y 1040, terendam), magma `{g}-mag`.
    Pulau dinaikkan dengan tl y -270 (puncak ±770, di atas air). Semua diklip di y 1262 (caption mulai 1280)."""
    stripes = "".join(f'<path d="M{430 + i * 6} {1080 + i * 34} L{650 - i * 6} {1080 + i * 34}" stroke="{NIGHT}" stroke-width="4" opacity="0.35"/>' for i in range(5))
    dots = "".join(f'<circle cx="{460 + (i * 37) % 170}" cy="{1095 + (i * 23) % 120}" r="5" fill="{CYAN}" opacity="0.7"/>' for i in range(9))
    mag = (f'<g id="{g}-mag"><ellipse cx="540" cy="1262" rx="260" ry="90" fill="{ORANGE}" opacity="{0.9 if glow else 0.75}"/>'
           f'<ellipse cx="540" cy="1262" rx="160" ry="50" fill="{SUN}" opacity="0.8"/></g>') if magma else ""
    return f'''<defs><clipPath id="{g}-clip"><rect x="40" y="560" width="1000" height="702"/></clipPath></defs>
  <g clip-path="url(#{g}-clip)"><g id="{g}">
    <path d="M232 {SURF} L848 {SURF} Q780 1196 540 1196 Q300 1196 232 {SURF} Z" fill="{WATER}"/>
    <g id="{g}-isl"><path d="M380 1500 L430 1080 Q540 1030 650 1080 L700 1500 Z" fill="{SAND}" stroke="{CREAM}" stroke-width="5"/>{stripes}{dots}</g>
    <path d="M40 760 L210 760 Q290 1215 540 1215 Q790 1215 870 760 L1040 760 L1040 1262 L40 1262 Z" fill="{LAND}" stroke="{CREAM}" stroke-width="5"/>
    <path id="{g}-surf" d="M232 {SURF} L848 {SURF}" stroke="{CYAN}" stroke-width="6" stroke-dasharray="26 16"/>
    {mag}
  </g></g>'''


def rise_js(g, at, d=2.2, dy=-270):
    return f'tl.fromTo("#{g}-isl", {{ y: 0 }}, {{ y: {dy}, duration: {d}, ease: "power1.inOut" }}, {at});'


def glow_js(g, at, n=3):
    return f'tl.fromTo("#{g}-mag", {{ opacity: 0.55 }}, {{ opacity: 1, duration: 0.6, yoyo: true, repeat: {n}, ease: "sine.inOut" }}, {at});'


def lake_top(g, x, y, s=1.0):
    """Danau Toba dari atas (memanjang barat laut–tenggara) + Samosir `{g}-sam`."""
    return f'''<g transform="translate({x} {y}) scale({s}) rotate(-35)"><g id="{g}">
    <ellipse rx="420" ry="190" fill="{LAND2}" stroke="{CREAM}" stroke-width="5"/>
    <ellipse rx="370" ry="150" fill="{WATER}"/>
    <g id="{g}-sam"><path d="M-250 -10 Q-200 -95 -40 -90 Q150 -80 230 -30 Q260 30 150 70 Q0 105 -140 80 Q-260 55 -250 -10 Z" fill="{SAND}" stroke="{CREAM}" stroke-width="5"/>
      <path d="M-120 0 Q-40 -40 60 -10 Q120 10 160 0" fill="none" stroke="#7a9a5a" stroke-width="10" opacity="0.7"/></g>
  </g></g>'''


# ---------- h00: Samosir dari atas, "bukan pulau biasa" ----------
k.add("h00", k.scene("h00", f'''
  {lake_top("h00-l", 540, 930, 1.0)}
  {k.chip("h00-c", 540, 1190, "PULAU SAMOSIR", 420, 84, CREAM, 40)}
  <g font-family="Jakarta" font-weight="800" fill="{CYAN}" stroke="{NIGHT}" stroke-width="6" paint-order="stroke">
    <text id="h00-q1" x="180" y="760" font-size="120">?</text><text id="h00-q2" x="860" y="1120" font-size="100">?</text></g>
''', js=[pop("#h00-l", 0.0, "back.out(1.6)", 0.35), 'tl.fromTo("#h00-l-sam", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.12, duration: 0.25, yoyo: true, repeat: 3, ease: "sine.inOut" }, 0.6);',
         pop("#h00-c", 0.4), pop("#h00-q1", 1.4), pop("#h00-q2", 1.7), shake("#h00-l", 2.4, 6, 3)], hook=True))

# ---------- h01: dulu di dasar danau ----------
bub = "".join(f'<circle id="h01-b{i}" cx="{500 + i * 40}" cy="{1010 - i * 30}" r="{10 + i * 3}" fill="none" stroke="{CREAM}" stroke-width="4"/>' for i in range(3))
k.add("h01", k.scene("h01", f'''
  {section("h01", magma=False)}
  {bub}
  {k.hand(820, 700, "dulu di sini", 64, SUN, gid="h01-h")}
  <path id="h01-arr" d="M760 720 Q660 820 600 1010" fill="none" stroke="{SUN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="18 14"/>
''', js=[pop("#h01", 0.0, "power2.out", 0.3)] + [slide(f"#h01-b{i}", 0.5 + i * 0.3, 0, 60, 0.6) for i in range(3)]
     + [slide("#h01-h", 1.2, 40, 0, 0.4), 'tl.fromTo("#h01-arr", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.5 }, 1.5);'], src=True))

# ---------- s01: legenda (buku cerita) ----------
waves = "".join(f'<path id="s01-w{i}" d="M140 {1150 - i * 36} q50 -24 100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0 t100 0" fill="none" stroke="{CYAN}" stroke-width="7" opacity="{0.9 - i * 0.2}"/>' for i in range(3))
k.add("s01", k.scene("s01", f'''
  <g id="s01-book">{k.card(110, 640, 860, 600, CREAM)}
    <line x1="540" y1="660" x2="540" y2="1220" stroke="{NIGHT}" stroke-width="4" opacity="0.3"/></g>
  <g id="s01-fish">{{{{ICON "fluent:fish", 330, 820, 190}}}}</g>
  {k.hand(330, 1000, "ikan & janji", 54, NIGHT, gid="s01-h1")}
  <g id="s01-isl"><path d="M650 1090 Q700 1000 790 1010 Q870 1020 880 1090 Z" fill="{SAND}" stroke="{NIGHT}" stroke-width="5"/></g>
  {k.hand(765, 880, "Samosir", 58, NIGHT, gid="s01-h2")}
  {waves}
''', js=[pop("#s01-book", 0.0, "back.out(1.5)", 0.35), pop("#s01-fish", 0.5), slide("#s01-h1", 0.8, 0, 20, 0.3)]
     + [slide(f"#s01-w{i}", 1.8 + i * 0.3, -80, 30, 0.7) for i in range(3)] + [pop("#s01-isl", 2.8), slide("#s01-h2", 3.1, 0, 20, 0.3)], src=True))

# ---------- s02: legenda vs geologi ----------
layers = "".join(f'<rect x="600" y="{820 + i * 70}" width="330" height="70" fill="{c}" stroke="{NIGHT}" stroke-width="4"/>' for i, c in enumerate([SAND, "#A9855A", LAND, "#5d4b6b"]))
k.add("s02", k.scene("s02", f'''
  <g id="s02-l">{k.card(130, 760, 360, 400, CREAM)}<g>{{{{ICON "fluent:books", 310, 900, 170}}}}</g>
    <text x="310" y="1100" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{NIGHT}">LEGENDA</text></g>
  <g id="s02-r">{k.card(580, 760, 370, 400, CREAM)}{layers}
    <text x="765" y="1120" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{NIGHT}">GEOLOGI</text></g>
  <g id="s02-d">{{{{ICON "fluent:droplet", 540, 1230, 90}}}}</g>
''', js=[slide("#s02-l", 0.0, -120, 0, 0.4), slide("#s02-r", 0.7, 120, 0, 0.4), pop("#s02-d", 2.0, "back.out(3)", 0.35)]))

# ---------- s03: letusan super ----------
ash = "".join(f'<circle id="s03-a{i}" cx="{540 + dx}" cy="{780 - dy}" r="{r}" fill="{MUTED}" stroke="{CREAM}" stroke-width="4"/>'
              for i, (dx, dy, r) in enumerate([(0, 0, 90), (-120, 30, 70), (120, 30, 75), (-60, 110, 80), (70, 120, 85), (0, 190, 70)]))
k.add("s03", k.scene("s03", f'''
  <g id="s03-m"><path d="M140 1250 L470 880 L610 880 L940 1250 Z" fill="{LAND}" stroke="{CREAM}" stroke-width="6"/>
    <path d="M470 880 L610 880 L580 940 L500 940 Z" fill="{ORANGE}"/></g>
  {ash}
  {k.stamp("s03-st", 540, 1150, "74.000 TH", 420, 120, SUN, -8, 64, oval=True, fill=NIGHT)}
''', js=[pop("#s03-m", 0.0, "back.out(1.4)", 0.35)] + [pop(f"#s03-a{i}", 0.5 + i * 0.18, "back.out(2)", 0.35) for i in range(6)]
     + [shake("#s03-m", 0.6, 8, 8), slam("#s03-st", 2.4)], src=True))

# ---------- s04: runtuh → kaldera → terisi air ----------
k.add("s04", k.scene("s04", f'''
  <g id="s04-rain">{{{{ICON "fluent:cloud-with-rain", 820, 760, 150}}}}</g>
  <g id="s04-cone"><path d="M140 1250 L470 820 L610 820 L940 1250 Z" fill="{LAND}" stroke="{CREAM}" stroke-width="6" opacity="0.9"/></g>
  <g id="s04-bowl"><path d="M100 900 L240 900 Q320 1230 540 1230 Q760 1230 840 900 L980 900 L980 1250 L100 1250 Z" fill="{LAND}" stroke="{CREAM}" stroke-width="6"/></g>
  <g id="s04-w"><path d="M262 990 L818 990 Q760 1212 540 1212 Q320 1212 262 990 Z" fill="{WATER}"/></g>
  {k.tag("s04-tag", 540, 820, "KALDERA", 320, ORANGE, -4, 52)}
''', js=['tl.fromTo("#s04-cone", { y: 0, opacity: 1 }, { y: 120, opacity: 0, duration: 0.7, ease: "power2.in" }, 0.6);',
         pop("#s04-bowl", 1.1, "power2.out", 0.3), shake("#s04-bowl", 1.4, 8, 4),
         'tl.fromTo("#s04-w", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 1.2, ease: "sine.out" }, 2.2);',
         slam("#s04-tag", 2.0), pop("#s04-rain", 2.0)], src=True))

# ---------- s05: panjang ±100 km, terbesar di dunia ----------
k.add("s05", k.scene("s05", f'''
  {lake_top("s05-l", 540, 930, 0.95)}
  <g transform="translate(560 900) rotate(-35)"><g id="s05-rul"><path d="M-330 230 L330 230" stroke="{SUN}" stroke-width="8" stroke-linecap="round"/>
    <path d="M-330 205 L-330 255 M330 205 L330 255" stroke="{SUN}" stroke-width="8" stroke-linecap="round"/>
    <text y="300" text-anchor="middle" font-family="Mono" font-weight="700" font-size="52" fill="{SUN}">±100 km</text></g></g>
  <g id="s05-tr">{{{{ICON "fluent:1st-place-medal", 860, 700, 150}}}}</g>
''', js=[pop("#s05-l", 0.0, "back.out(1.5)", 0.35), 'tl.fromTo("#s05-rul", { scaleX: 0, transformOrigin: "50% 50%" }, { scaleX: 1, duration: 0.6, ease: "power2.out" }, 0.6);',
         pop("#s05-tr", 2.0, "back.out(3)", 0.35)], src=True))

# ---------- s06: magma mendorong dasar danau ----------
k.add("s06", k.scene("s06", f'''
  {section("s06", glow=True)}
  <path id="s06-up" d="M540 1250 L540 1120 M500 1160 L540 1120 L580 1160" fill="none" stroke="{SUN}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>
''', js=[pop("#s06", 0.0, "power2.out", 0.3), glow_js("s06", 0.3, 5), pop("#s06-up", 1.4, "back.out(3)", 0.3), fade("#s06-up", 2.4), rise_js("s06", 2.0, 2.6)], src=True))

# ---------- s07: lumpur danau di bukit, ±1.600 m ----------
diat = "".join(f'<g id="s07-d{i}" transform="translate({x} {y})"><g><ellipse rx="{r}" ry="{r * 0.45:.0f}" fill="none" stroke="{CYAN}" stroke-width="5"/>'
               f'<line x1="-{r - 6}" y1="0" x2="{r - 6}" y2="0" stroke="{CYAN}" stroke-width="3"/></g></g>' for i, (x, y, r) in enumerate([(300, 930, 40), (360, 1010, 30), (250, 1040, 26)]))
k.add("s07", k.scene("s07", f'''
  <g id="s07-hill"><path d="M500 1250 L660 760 Q720 720 790 770 L1000 1250 Z" fill="{SAND}" stroke="{CREAM}" stroke-width="6"/>
    {''.join(f'<path d="M{560 + i * 18} {1050 - i * 60} L{930 - i * 26} {1050 - i * 60}" stroke="{NIGHT}" stroke-width="5" opacity="0.35"/>' for i in range(5))}</g>
  <path id="s07-lv" d="M500 1150 L1000 1150" stroke="{CYAN}" stroke-width="5" stroke-dasharray="20 14"/>
  <text id="s07-t9" x="1000" y="1130" text-anchor="end" font-family="Mono" font-weight="700" font-size="34" fill="{CYAN}">air ±900 m</text>
  <g id="s07-pin"><circle cx="720" cy="780" r="14" fill="{ORANGE}" stroke="{CREAM}" stroke-width="4"/>
    <text x="720" y="720" text-anchor="middle" font-family="Mono" font-weight="700" font-size="40" fill="{SUN}">±1.600 m</text></g>
  <g id="s07-lens"><circle cx="300" cy="990" r="140" fill="{NIGHT}" stroke="{CREAM}" stroke-width="12"/>
    <path d="M400 1090 L480 1170" stroke="{CREAM}" stroke-width="22" stroke-linecap="round"/></g>
  {diat}
  <path id="s07-link" d="M430 960 Q560 860 700 790" fill="none" stroke="{CREAM}" stroke-width="5" stroke-dasharray="12 12"/>
  {k.hand(300, 1215, "lumpur dasar danau", 46, CREAM, gid="s07-h")}
  <g id="s07-mic">{{{{ICON "fluent:microscope", 170, 760, 110}}}}</g>
''', js=[pop("#s07-hill", 0.0, "back.out(1.4)", 0.35), pop("#s07-pin", 0.6), pop("#s07-lens", 1.2, "back.out(2)", 0.35)]
     + [pop(f"#s07-d{i}", 1.5 + i * 0.2) for i in range(3)]
     + ['tl.fromTo("#s07-link", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.5 }, 2.2);', slide("#s07-h", 2.4, 0, 20, 0.3), pop("#s07-mic", 1.0),
        'tl.fromTo(["#s07-lv", "#s07-t9"], { opacity: 0 }, { opacity: 1, duration: 0.4 }, 3.2);'], src=True))

# ---------- s10: twist — Toba belum mati ----------
k.add("s10", k.scene("s10", f'''
  {section("s10", glow=True)}
  {k.stamp("s10-st", 540, 760, "BELUM MATI", 480, 130, CYAN, -8, 66, oval=True, fill=NIGHT)}
''', js=['tl.set("#s10-isl", { y: -270 }, 0);', pop("#s10", 0.0, "power2.out", 0.3), glow_js("s10", 0.4, 7), slam("#s10-st", 2.0)], src=True))

# ---------- s11: jawaban — dasar danau yang naik ----------
k.add("s11", k.scene("s11", f'''
  {section("s11")}
  {k.chip("s11-c", 300, 700, "dulu dasar danau", 400, 80, CREAM, 38)}
  <path id="s11-ar" d="M360 760 Q420 900 470 960" fill="none" stroke="{SUN}" stroke-width="8" stroke-linecap="round" stroke-dasharray="16 12"/>
''', js=[pop("#s11", 0.0, "power2.out", 0.25), rise_js("s11", 0.4, 1.6), pop("#s11-c", 2.2), 'tl.fromTo("#s11-ar", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.4 }, 2.5);']))

# ---------- s12: bekal — kamu berdiri di atas dasar danau ----------
k.add("s12", k.scene("s12", f'''
  <g id="s12-g"><path d="M80 1000 Q300 930 540 950 Q800 930 1000 1000 L1000 1262 L80 1262 Z" fill="{SAND}" stroke="{CREAM}" stroke-width="6"/>
    {''.join(f'<path d="M100 {1040 + i * 50} Q540 {1000 + i * 50} 980 {1040 + i * 50}" fill="none" stroke="{NIGHT}" stroke-width="5" opacity="0.35"/>' for i in range(4))}
    {''.join(f'<circle cx="{180 + (i * 97) % 760}" cy="{1060 + (i * 41) % 180}" r="6" fill="{CYAN}" opacity="0.7"/>' for i in range(12))}</g>
  <g id="s12-p">{{{{PELANCONG "s12-pel", 540, 968, 400, False, "stand"}}}}</g>
  {k.tag("s12-tag", 820, 1180, "dasar danau purba", 380, NIGHT, -3, 38, CYAN)}
''', js=[pop("#s12-g", 0.0, "power2.out", 0.3), slide("#s12-p", 0.3, 0, -60, 0.5), slam("#s12-tag", 1.6)]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
