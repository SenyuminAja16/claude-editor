# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 006-oklo-reaktor-alami (Passport Doodle EN, seri Tempat Misterius; kulit doodle malam memetakan hex seri).
Kepatuhan: nuklir tanpa nada menakut-nakuti (tanpa bom, korban, simbol bahaya besar); tanpa wajah orang nyata.
Kulit doodle: JANGAN pakai drawSVG (tidak tampil) — pakai opacity/scale."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NIGHT, CREAM, CYAN, ORANGE, SUN = "#0B1D2E", "#F6EFE3", "#5EEAD4", "#E4572E", "#FFD166"
LAND, LAND2, WATER, MUTED, ORE = "#3A506B", "#2B3E56", "#4F9BD9", "#8FB8C9", "#B5D86A"
k = Kit({"ink": NIGHT, "accent": ORANGE, "hi": CYAN, "card": CREAM, "good": "#2A9D8F", "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def rock(g, glow=False):
    """Penampang batuan berlapis + lensa bijih uranium `{g}-ore` + cahaya `{g}-glow` (mulai opacity 0)."""
    lay = "".join(f'<path d="M60 {y} Q540 {y - 30} 1020 {y} L1020 {y + 110} Q540 {y + 80} 60 {y + 110} Z" fill="{c}" stroke="{CREAM}" stroke-width="4"/>'
                  for y, c in ((760, LAND), (870, LAND2), (980, LAND), (1090, LAND2)))
    return f'''<g id="{g}">{lay}
    <g id="{g}-glow" opacity="{1 if glow else 0}"><ellipse cx="540" cy="1000" rx="300" ry="120" fill="{SUN}" opacity="0.45"/></g>
    <g id="{g}-ore"><path d="M330 1000 Q380 930 540 935 Q700 930 750 1000 Q700 1070 540 1065 Q380 1070 330 1000 Z" fill="{ORE}" stroke="{CREAM}" stroke-width="5"/>
      <text x="540" y="1015" text-anchor="middle" font-family="Mono" font-weight="700" font-size="34" fill="{NIGHT}">URANIUM ORE</text></g></g>'''


def drops(g, n=5):
    return "".join(f'<g id="{g}{i}"><path d="M{380 + i * 80} 720 q-18 30 0 44 q18 -14 0 -44 Z" fill="{WATER}" stroke="{CREAM}" stroke-width="3"/></g>' for i in range(n))


# ---------- h00: uranium "sudah terpakai" ----------
k.add("h00", k.scene("h00", f'''
  <g transform="translate(400 980)"><g id="h00-jar"><rect x="-150" y="-200" width="300" height="400" rx="40" fill="{CREAM}" stroke="{NIGHT}" stroke-width="7"/>
    <rect x="-170" y="-240" width="340" height="60" rx="16" fill="{MUTED}" stroke="{NIGHT}" stroke-width="6"/>
    <path d="M-120 60 Q0 20 120 60 L120 170 L-120 170 Z" fill="{ORE}"/>
    <text y="-90" text-anchor="middle" font-family="Mono" font-weight="700" font-size="38" fill="{NIGHT}">OKLO ORE</text>
    <text y="-40" text-anchor="middle" font-family="Mono" font-weight="700" font-size="30" fill="{NIGHT}">1972</text></g></g>
  <g font-family="Jakarta" font-weight="800" fill="{SUN}" stroke="{NIGHT}" stroke-width="6" paint-order="stroke">
    <text id="h00-q" x="700" y="900" font-size="200">?</text></g>
  {k.stamp("h00-st", 640, 1180, "USED", 320, 110, ORANGE, -10, 70, oval=True, fill=NIGHT)}
''', js=[pop("#h00-jar", 0.0, "back.out(1.6)", 0.3), shake("#h00-jar", 0.8, 6, 4), pop("#h00-q", 1.2, "back.out(3)"), slam("#h00-st", 2.2)], hook=True, src=True))

# ---------- h01: dua miliar tahun lalu ----------
k.add("h01", k.scene("h01", f'''
  <g id="h01-hg">{{{{ICON "fluent:hourglass-not-done", 300, 960, 260}}}}</g>
  {k.chip("h01-c", 700, 900, "2,000,000,000", 460, 96, SUN, 52)}
  {k.hand(700, 1040, "years ago", 70, CREAM, gid="h01-h")}
''', js=[pop("#h01-hg", 0.0, "back.out(2)", 0.3), 'tl.fromTo("#h01-hg", { rotation: 0, transformOrigin: "50% 50%" }, { rotation: -360, duration: 1.2, ease: "power2.inOut" }, 0.4);',
         pop("#h01-c", 0.9, "back.out(2)", 0.35), slide("#h01-h", 1.4, 0, 30, 0.3)]))

# ---------- s01: reaktor butuh insinyur? ----------
k.add("s01", k.scene("s01", f'''
  <g id="s01-r"><path d="M200 1200 L240 860 Q300 800 360 860 L400 1200 Z" fill="{MUTED}" stroke="{CREAM}" stroke-width="6"/>
    <path d="M460 1200 L460 960 Q620 820 780 960 L780 1200 Z" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
    <rect x="560" y="1040" width="120" height="160" fill="{LAND}" stroke="{NIGHT}" stroke-width="5"/></g>
  <g id="s01-p">{{{{ICON "fluent:gear", 880, 860, 140}}}}</g>
  <g id="s01-t">{{{{ICON "fluent:test-tube", 880, 1070, 110}}}}</g>
''', js=[pop("#s01-r", 0.0, "back.out(1.5)", 0.35), pop("#s01-p", 0.6), 'tl.fromTo("#s01-p", { rotation: 0, transformOrigin: "50% 50%" }, { rotation: 180, duration: 2.5, ease: "none" }, 0.8);', pop("#s01-t", 1.2)]))

# ---------- s02: 0,720 vs 0,717 ----------
k.add("s02", k.scene("s02", f'''
  <g id="s02-a">{k.card(100, 700, 400, 520)}
    <rect x="230" y="820" width="140" height="300" fill="{MUTED}" stroke="{NIGHT}" stroke-width="5"/>
    <text x="300" y="1180" text-anchor="middle" font-family="Mono" font-weight="700" font-size="44" fill="{NIGHT}">0.720%</text>
    <text x="300" y="780" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="36" fill="{NIGHT}">everywhere</text></g>
  <g id="s02-b">{k.card(580, 700, 400, 520)}
    <rect x="710" y="840" width="140" height="280" fill="{ORE}" stroke="{NIGHT}" stroke-width="5"/>
    <text x="780" y="1180" text-anchor="middle" font-family="Mono" font-weight="700" font-size="44" fill="{ORANGE}">0.717%</text>
    <text x="780" y="780" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="36" fill="{NIGHT}">Oklo</text></g>
  <g id="s02-m"><path d="M700 840 L860 840" stroke="{ORANGE}" stroke-width="8" stroke-dasharray="14 10"/></g>
''', js=[slide("#s02-a", 0.0, -100, 0, 0.4), slide("#s02-b", 2.5, 100, 0, 0.4), pop("#s02-m", 3.6, "back.out(3)")], src=True))

# ---------- s03: dulu ±3% ----------
def jar(g, x, fill_h, label, col):
    return f'''<g id="{g}"><rect x="{x - 110}" y="760" width="220" height="400" rx="26" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
    <rect x="{x - 96}" y="{1146 - fill_h}" width="192" height="{fill_h}" rx="12" fill="{col}"/>
    <text x="{x}" y="1220" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{CREAM}">{label}</text></g>'''


k.add("s03", k.scene("s03", f'''
  {jar("s03-a", 320, 120, "2 billion yrs ago", SUN)}
  {jar("s03-b", 760, 120, "reactor fuel today", CYAN)}
  {k.tag("s03-t", 540, 900, "≈ 3%", 200, ORANGE, -4, 56)}
''', js=[pop("#s03-a", 0.0, "back.out(1.6)", 0.35), pop("#s03-b", 2.6, "back.out(1.6)", 0.35), slam("#s03-t", 3.4)], src=True))

# ---------- s04: air masuk → reaksi berantai ----------
neut = "".join(f'<circle id="s04-n{i}" cx="{420 + i * 70}" cy="{990 + (i % 2) * 30}" r="12" fill="{CYAN}"/>' for i in range(5))
k.add("s04", k.scene("s04", f'''
  {rock("s04")}
  {drops("s04-d")}
  {neut}
''', js=[pop("#s04", 0.0, "power2.out", 0.3)] + [slide(f"#s04-d{i}", 0.4 + i * 0.2, 0, -120, 0.5) for i in range(5)]
     + [pop(f"#s04-n{i}", 2.6 + i * 0.15) for i in range(5)] + ['tl.fromTo("#s04-glow", { opacity: 0 }, { opacity: 1, duration: 0.6 }, 3.6);']))

# ---------- s05: mendidih → berhenti → mulai lagi ----------
steam = "".join(f'<g id="s05-s{i}"><circle cx="{420 + i * 120}" cy="760" r="{40 + (i % 2) * 12}" fill="{CREAM}" opacity="0.8"/></g>' for i in range(3))
k.add("s05", k.scene("s05", f'''
  {rock("s05", glow=True)}
  {steam}
  <g id="s05-off">{k.chip("s05-c1", 840, 700, "OFF", 180, 76, MUTED, 44)}</g>
  <g id="s05-on">{k.chip("s05-c2", 240, 700, "ON", 160, 76, SUN, 44)}</g>
''', js=[pop("#s05", 0.0, "power2.out", 0.3), pop("#s05-on", 0.3)] + [slide(f"#s05-s{i}", 0.8 + i * 0.2, 0, 80, 0.6) for i in range(3)]
     + ['tl.to("#s05-glow", { opacity: 0, duration: 0.5 }, 1.8);', pop("#s05-off", 1.9), 'tl.to("#s05-glow", { opacity: 1, duration: 0.6 }, 3.6);', fade("#s05-off", 3.6)]))

# ---------- s06: 30 menit nyala, 2,5 jam mati ----------
k.add("s06", k.scene("s06", f'''
  <g transform="translate(540 980)"><g id="s06-clk"><circle r="260" fill="{CREAM}" stroke="{NIGHT}" stroke-width="8"/>
    <path d="M0 0 L0 -250 A250 250 0 0 1 216.5 -125 Z" fill="{SUN}" stroke="{NIGHT}" stroke-width="5"/>
    <path d="M0 0 L216.5 -125 A250 250 0 1 1 0 -250 Z" fill="{LAND}" opacity="0.55"/>
    <text x="80" y="-130" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{NIGHT}">30 min</text>
    <text x="-60" y="110" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="52" fill="{NIGHT}">2.5 h off</text>
    <circle r="16" fill="{NIGHT}"/></g></g>
  <g transform="translate(540 980)"><g id="s06-hand"><line x1="0" y1="0" x2="0" y2="-210" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/></g></g>
''', js=[pop("#s06-clk", 0.0, "back.out(1.6)", 0.35), 'tl.fromTo("#s06-hand", { rotation: 0, svgOrigin: "0 0" }, { rotation: 360, svgOrigin: "0 0", duration: 3.6, ease: "none" }, 0.6);']))

# ---------- s07: ratusan ribu tahun, lebih dari selusin zona ----------
dots = [(220, 860), (330, 960), (460, 880), (560, 1010), (680, 900), (790, 990), (880, 870), (260, 1100), (420, 1120), (600, 1140), (760, 1110), (900, 1150)]
zones = "".join(f'<g id="s07-z{i}"><circle cx="{x}" cy="{y}" r="30" fill="{SUN}" stroke="{NIGHT}" stroke-width="5"/></g>' for i, (x, y) in enumerate(dots))
k.add("s07", k.scene("s07", f'''
  <g id="s07-map">{k.card(100, 760, 880, 460, LAND2)}
    <text x="140" y="820" font-family="Mono" font-weight="700" font-size="34" fill="{CREAM}">OKLO · OKELOBONDO</text></g>
  {zones}
''', js=[pop("#s07-map", 0.0, "back.out(1.4)", 0.3)] + [pop(f"#s07-z{i}", 0.6 + i * 0.25, "back.out(3)", 0.25) for i in range(len(dots))]))

# ---------- s08: sebagian "limbah" tak pernah pergi ----------
k.add("s08", k.scene("s08", f'''
  {rock("s08")}
  {''.join(f'<g id="s08-w{i}"><rect x="{410 + i * 90}" y="{950 + (i % 2) * 40}" width="40" height="40" rx="6" fill="{ORANGE}" stroke="{CREAM}" stroke-width="4" transform="rotate(20 {430 + i * 90} {970 + (i % 2) * 40})"/></g>' for i in range(4))}
  <g id="s08-lk">{{{{ICON "fluent:locked", 860, 820, 140}}}}</g>
''', js=[pop("#s08", 0.0, "power2.out", 0.3)] + [pop(f"#s08-w{i}", 1.2 + i * 0.2) for i in range(4)] + [pop("#s08-lk", 2.6, "back.out(3)", 0.35)], src=True))

# ---------- s09: terkunci di mineral 2 miliar tahun ----------
k.add("s09", k.scene("s09", f'''
  <g transform="translate(400 980)"><g id="s09-cr"><path d="M0 -240 L170 -80 L120 200 L-120 200 L-170 -80 Z" fill="{CYAN}" stroke="{CREAM}" stroke-width="7" opacity="0.85"/>
    <path d="M0 -240 L0 200 M-170 -80 L170 -80" stroke="{CREAM}" stroke-width="3" opacity="0.6"/>
    {''.join(f'<circle cx="{x}" cy="{y}" r="16" fill="{ORANGE}" stroke="{NIGHT}" stroke-width="4"/>' for x, y in ((-50, 0), (40, 60), (-20, 120), (60, -40)))}</g></g>
  <g id="s09-ar"><path d="M640 1150 L960 1150 M930 1120 L960 1150 L930 1180" fill="none" stroke="{SUN}" stroke-width="10" stroke-linecap="round"/></g>
  {k.hand(800, 1110, "2 billion yrs", 56, SUN, gid="s09-h")}
''', js=[pop("#s09-cr", 0.0, "back.out(1.6)", 0.4), 'tl.fromTo("#s09-cr", { rotation: -6, transformOrigin: "50% 50%" }, { rotation: 6, duration: 1.2, yoyo: true, repeat: 2, ease: "sine.inOut" }, 0.5);',
         pop("#s09-ar", 1.6), slide("#s09-h", 2.0, 0, 20, 0.3)], src=True))

# ---------- s10: pelajaran untuk limbah kita ----------
k.add("s10", k.scene("s10", f'''
  <rect x="60" y="760" width="960" height="460" rx="14" fill="{LAND}" stroke="{CREAM}" stroke-width="5"/>
  <g id="s10-tun"><rect x="360" y="980" width="600" height="130" rx="60" fill="{LAND2}" stroke="{CREAM}" stroke-width="5"/>
    {''.join(f'<rect x="{430 + i * 130}" y="1010" width="80" height="70" rx="10" fill="{MUTED}" stroke="{NIGHT}" stroke-width="4"/>' for i in range(4))}</g>
  <g id="s10-sh"><rect x="380" y="760" width="50" height="220" fill="{LAND2}" stroke="{CREAM}" stroke-width="4"/></g>
  <g id="s10-ok">{k.chip("s10-c", 220, 880, "Oklo →", 260, 80, SUN, 44)}</g>
''', js=[pop("#s10-sh", 0.0), slide("#s10-tun", 0.4, -200, 0, 0.6), pop("#s10-ok", 1.8, "back.out(2)", 0.35)], src=True))

# ---------- s11: bekal — batu + air ----------
k.add("s11", k.scene("s11", f'''
  <g transform="translate(250 1020)"><g id="s11-r"><path d="M-150 120 L-120 -60 L-20 -130 L120 -90 L160 60 L100 130 Z" fill="{LAND}" stroke="{CREAM}" stroke-width="6"/></g></g>
  <text id="s11-p" x="450" y="1050" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="110" fill="{CREAM}">+</text>
  <g transform="translate(620 1010)"><g id="s11-w"><path d="M0 -130 Q-90 0 -90 50 A90 90 0 0 0 90 50 Q90 0 0 -130 Z" fill="{WATER}" stroke="{CREAM}" stroke-width="6"/></g></g>
  <g id="s11-at">{{{{ICON "fluent:atom-symbol", 880, 840, 150}}}}</g>
  {k.passport("s11-pp", 880, 1100, 0.7, "#2A9D8F")}
''', js=[pop("#s11-r", 0.0, "back.out(2)", 0.3), pop("#s11-p", 0.6), pop("#s11-w", 1.0, "back.out(2)", 0.3), pop("#s11-at", 2.0, "back.out(3)", 0.35), k.blink("s11-pp", 2.6)]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
