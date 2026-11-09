# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 002-rendang-australia (Aturan Teraneh, tema kertas dokumen).
Kepatuhan: pelaku kasus tidak digambar; merek roti sarapan tidak digambar (roti generik); hewan sehat, tanpa luka."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NAVY, RED, HI, PURPLE, CARD, GREY, TEAL = "#1D3557", "#D62828", "#FFE066", "#7B2CBF", "#FAF7F0", "#A7B0BC", "#2A9D8F"
BROWN, BROWN2, ORANGE = "#7A3E1D", "#A0522D", "#E4572E"
k = Kit({"ink": NAVY, "accent": RED, "hi": HI, "card": "#FFFFFF", "good": TEAL, "muted": GREY})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def rendang(g, x, y, s=1.0):
    """Wadah rendang: kotak makan + potongan daging cokelat + bumbu (anak -st0..2 uap)."""
    chunks = "".join(f'<path d="M{cx - 38} {cy} q10 -34 42 -30 q34 6 30 34 q-6 26 -40 22 q-30 -4 -32 -26z" fill="{BROWN if i % 2 else BROWN2}" stroke="{NAVY}" stroke-width="4"/>'
                     for i, (cx, cy) in enumerate([(-80, -10), (10, -20), (95, -8), (-35, 22), (55, 24)]))
    steam = "".join(f'<path id="{g}-st{i}" d="M{-60 + i * 60} -60 q-18 -26 0 -52 q18 -26 0 -52" fill="none" stroke="{GREY}" stroke-width="7" stroke-linecap="round" opacity="0.8"/>' for i in range(3))
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">{steam}
  <rect x="-170" y="-50" width="340" height="140" rx="26" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <rect x="-155" y="-40" width="310" height="96" rx="18" fill="#E9A23B" opacity="0.55"/>
  {chunks}
  <g fill="{RED}"><circle cx="-120" cy="30" r="6"/><circle cx="-10" cy="40" r="6"/><circle cx="120" cy="34" r="6"/></g>
</g></g>'''


def steam_js(g, at=0.2):
    return "\n      ".join(f'tl.fromTo("#{g}-st{i}", {{ y: 16, opacity: 0 }}, {{ y: -16, opacity: 0.8, duration: 0.9, repeat: 3, yoyo: true, ease: "sine.inOut" }}, {at + i * 0.25:.2f});' for i in range(3))


def card_arrival(g, x, y, ya, rot=0):
    """Kartu kedatangan generik: 'Bawa makanan?' YA / TIDAK, satu tercentang."""
    tick_x = -90 if ya else 150
    return f'''<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">
  <rect x="-300" y="-190" width="600" height="380" rx="16" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <rect x="-300" y="-190" width="600" height="74" rx="16" fill="{NAVY}"/>
  <text y="-140" text-anchor="middle" font-family="Mono" font-weight="700" font-size="34" fill="#FFFFFF" letter-spacing="3">KARTU KEDATANGAN</text>
  <text x="-250" y="-40" font-family="Jakarta" font-weight="800" font-size="46" fill="{NAVY}">Bawa makanan/daging?</text>
  <rect x="-170" y="40" width="70" height="70" rx="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <text x="-80" y="94" font-family="Jakarta" font-weight="800" font-size="50" fill="{NAVY}">YA</text>
  <rect x="70" y="40" width="70" height="70" rx="8" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <text x="160" y="94" font-family="Jakarta" font-weight="800" font-size="50" fill="{NAVY}">TIDAK</text>
  <path id="{g}-tick" d="M{tick_x - 70} 72 L{tick_x - 50} 98 L{tick_x - 6} 46" fill="none" stroke="{TEAL if ya else RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round" data-norough="1"/>
</g></g>'''


# ---------- h00: koper berisi rendang → Rp26 juta ----------
k.add("h00", k.scene("h00", f'''
  <g transform="translate(540 1010)"><g id="h00-case">
    <rect x="-330" y="-190" width="660" height="400" rx="36" fill="{PURPLE}" stroke="{NAVY}" stroke-width="7"/>
    <rect x="-300" y="-160" width="600" height="340" rx="24" fill="#EDE4F7" stroke="{NAVY}" stroke-width="5"/>
    <rect x="-90" y="-240" width="180" height="60" rx="20" fill="none" stroke="{NAVY}" stroke-width="10"/>
  </g></g>
  {rendang("h00-r", 540, 1010, 1.2)}
  <g transform="translate(830 760) rotate(10)"><g id="h00-tagk"><rect x="-90" y="-50" width="180" height="100" rx="12" fill="{HI}" stroke="{NAVY}" stroke-width="5"/>
    <text y="16" text-anchor="middle" font-family="Mono" font-weight="700" font-size="44" fill="{NAVY}">AUS</text></g></g>
  {k.stamp("h00-st", 540, 1150, "Rp26 JUTA", 520, 120, RED, -6, 70, fill="#FFFFFF")}
''', js=[steam_js("h00-r", 0.0), 'tl.fromTo("#h00-tagk", { rotation: -6 }, { rotation: 6, duration: 0.3, yoyo: true, repeat: 5, transformOrigin: "50% 0%" }, 0.2);',
         slam("#h00-st", 1.3), shake("#h00-case", 1.55, 8, 4)], hook=True, src=True))

# ---------- h01: visa dibatalkan, pesawat pulang ----------
k.add("h01", k.scene("h01", f'''
  <g transform="translate(400 930) rotate(-5)"><g id="h01-pp">
    <rect x="-250" y="-260" width="500" height="520" rx="22" fill="#FFFFFF" stroke="{NAVY}" stroke-width="7"/>
    <text x="-200" y="-180" font-family="Mono" font-weight="700" font-size="40" fill="{NAVY}">VISA · AUSTRALIA</text>
    <g fill="{GREY}"><rect x="-200" y="-120" width="380" height="20" rx="10"/><rect x="-200" y="-70" width="300" height="20" rx="10"/><rect x="-200" y="-20" width="340" height="20" rx="10"/></g>
  </g></g>
  {k.stamp("h01-st", 400, 1060, "DIBATALKAN", 470, 130, RED, -14, 62)}
  <g id="h01-pl">{{{{ICON "fluent:airplane", 800, 700, 200}}}}</g>
  <g id="h01-fl">{{{{FLAG "id", 900, 860, 120}}}}</g>
''', js=[pop("#h01-pp", 0.0, "back.out(2)", 0.35), slam("#h01-st", 0.7), shake("#h01-pp", 0.92, 6, 3),
         'tl.fromTo("#h01-pl", { x: -500, y: 120, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.8, ease: "power2.out" }, 1.2);', pop("#h01-fl", 1.8)], src=True))

# ---------- s01: kan sudah dimasak lama? ----------
k.add("s01", k.scene("s01", f'''
  <g transform="translate(540 1000)"><g id="s01-pan">
    <path d="M-300 -60 Q-290 130 0 150 Q290 130 300 -60 Z" fill="{NAVY}" stroke="{NAVY}" stroke-width="6"/>
    <rect x="300" y="-80" width="200" height="40" rx="20" fill="{BROWN}" stroke="{NAVY}" stroke-width="6"/>
  </g></g>
  {rendang("s01-r", 540, 930, 1.3)}
  {k.hand(540, 640, "dimasak berjam-jam...", 62, NAVY, gid="s01-h")}
  <g font-family="Jakarta" font-weight="800" fill="{HI}" stroke="{NAVY}" stroke-width="6" paint-order="stroke">
    <text id="s01-q1" x="160" y="820" font-size="120">?</text><text id="s01-q2" x="860" y="800" font-size="100">?</text></g>
''', js=[steam_js("s01-r", 0.1), slide("#s01-h", 0.3, 0, 30, 0.4), pop("#s01-q1", 1.6), pop("#s01-q2", 1.9)]))

# ---------- s02: kaca pembesar → virus PMK ----------
virus = "".join(f'<g id="s02-v{i}">{{{{ICON "fluent:microbe", {x}, {y}, {sz}}}}}</g>' for i, (x, y, sz) in enumerate([(470, 930, 120), (600, 1010, 90), (560, 860, 70)]))
k.add("s02", k.scene("s02", f'''
  {rendang("s02-r", 540, 980, 1.5)}
  <circle id="s02-lens-bg" cx="540" cy="950" r="190" fill="#FFFFFF" opacity="0.92"/>
  {virus}
  <g id="s02-lens"><circle cx="540" cy="950" r="190" fill="none" stroke="{NAVY}" stroke-width="16"/>
    <rect x="660" y="1090" width="60" height="200" rx="20" transform="rotate(-40 690 1190)" fill="{PURPLE}" stroke="{NAVY}" stroke-width="6"/></g>
  {k.tag("s02-tag", 830, 720, "PMK", 200, RED, 6, 56)}
  <g id="s02-cow">{{{{ICON "fluent:cow", 220, 700, 170}}}}</g>
''', js=[pop("#s02-lens-bg", 0.4, "power2.out", 0.3), pop("#s02-lens", 0.4, "back.out(2)", 0.35)]
     + [pop(f"#s02-v{i}", 0.9 + i * 0.2) for i in range(3)]
     + ['tl.fromTo("#s02-v0", { rotation: -10 }, { rotation: 10, duration: 0.3, yoyo: true, repeat: 6, transformOrigin: "50% 50%" }, 1.4);',
        slam("#s02-tag", 1.8), pop("#s02-cow", 2.4)], src=True))

# ---------- s07: keset sanitasi ----------
steps = "".join(f'<g id="s07-f{i}" transform="translate({330 + i * 140} {1060 - (i % 2) * 70}) rotate(80)"><ellipse rx="44" ry="24" fill="{NAVY}" opacity="0.8"/></g>' for i in range(4))
k.add("s07", k.scene("s07", f'''
  <g id="s07-mat"><rect x="160" y="900" width="760" height="260" rx="20" fill="{TEAL}" stroke="{NAVY}" stroke-width="7"/>
    {''.join(f'<line x1="{200 + i * 60}" y1="920" x2="{200 + i * 60}" y2="1140" stroke="#FFFFFF" stroke-width="6" opacity="0.4"/>' for i in range(12))}
    <text x="540" y="1230" text-anchor="middle" font-family="Mono" font-weight="700" font-size="40" fill="{NAVY}">KESET SANITASI · 2022</text></g>
  {steps}
  <g id="s07-pl">{{{{ICON "fluent:airplane-arrival", 300, 720, 170}}}}</g>
  <g id="s07-fl">{{{{FLAG "id", 820, 720, 130}}}}</g>
''', js=[pop("#s07-mat", 0.0, "back.out(1.6)", 0.4), slide("#s07-pl", 0.2, -200, 0, 0.5), pop("#s07-fl", 0.5)]
     + [pop(f"#s07-f{i}", 1.0 + i * 0.35, "power2.out", 0.2) for i in range(4)]))

# ---------- s08: anjing pelacak + dua roti sosis ----------
bun = lambda g, x, y: (f'<g transform="translate({x} {y})"><g id="{g}"><ellipse rx="110" ry="46" fill="#E9B872" stroke="{NAVY}" stroke-width="5"/>'
                       f'<rect x="-115" y="-6" width="230" height="26" rx="12" fill="{BROWN2}" stroke="{NAVY}" stroke-width="4"/>'
                       f'<ellipse cy="34" rx="108" ry="28" fill="#E9B872" stroke="{NAVY}" stroke-width="5"/></g></g>')
k.add("s08", k.scene("s08", f'''
  <g transform="translate(700 1000)"><g id="s08-bag"><rect x="-220" y="-150" width="440" height="300" rx="40" fill="{ORANGE}" stroke="{NAVY}" stroke-width="7"/>
    <path d="M-120 -150 Q0 -260 120 -150" fill="none" stroke="{NAVY}" stroke-width="12"/></g></g>
  {bun("s08-b1", 640, 760)}{bun("s08-b2", 820, 690)}
  <g id="s08-dog">{{{{ICON "fluent:service-dog", 260, 1040, 300}}}}</g>
  <g stroke="{NAVY}" stroke-width="6" stroke-linecap="round" id="s08-sn"><path d="M420 960 q20 -20 40 0" fill="none"/><path d="M430 920 q24 -24 48 0" fill="none"/></g>
  {k.tag("s08-tag", 800, 1230, "A$2.664", 300, RED, -4, 52)}
''', js=[slide("#s08-dog", 0.0, -300, 0, 0.5), pop("#s08-bag", 0.2), 'tl.fromTo("#s08-sn", { opacity: 0 }, { opacity: 1, duration: 0.2, yoyo: true, repeat: 5 }, 0.8);',
         slide("#s08-b1", 1.4, 0, 200, 0.4), slide("#s08-b2", 1.6, 0, 200, 0.4), slam("#s08-tag", "D * 0.6")]))

# ---------- s09: kartu kedatangan — menjawab TIDAK ----------
k.add("s09", k.scene("s09", f'''
  {card_arrival("s09-c", 540, 930, False, -3)}
  {k.stamp("s09-st", 640, 1180, "DIDENDA", 420, 120, RED, -10, 72, fill="#FFFFFF")}
''', js=[pop("#s09-c", 0.0, "back.out(1.8)", 0.4), 'tl.fromTo("#s09-c-tick", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.35 }, 1.2);',
         slam("#s09-st", "D * 0.6"), shake("#s09-c", "D * 0.6 + 0.22", 6, 3)]))

# ---------- s10: kartu — menjawab YA → disita, tanpa denda ----------
k.add("s10", k.scene("s10", f'''
  {card_arrival("s10-c", 540, 860, True, 2)}
  {rendang("s10-r", 330, 1170, 0.6)}
  <path id="s10-arr" d="M450 1170 L640 1170" stroke="{NAVY}" stroke-width="10" stroke-linecap="round" data-norough="1"/>
  {k.chip("s10-c1", 830, 1170, "disita", 260, 86, HI, 44)}
  {k.check("s10-ok", 870, 640, 50, 18)}
''', js=[pop("#s10-c", 0.0, "back.out(1.8)", 0.4), 'tl.fromTo("#s10-c-tick", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.35 }, 0.8);',
         pop("#s10-r", 1.3), 'tl.fromTo("#s10-arr", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.3 }, 1.6);', pop("#s10-c1", 1.9),
         pop("#s10-ok", "D * 0.6", "back.out(3)", 0.35)], src=True))

# ---------- s11: bekal — LAPOR ✓ / BOHONG ✗ ----------
k.add("s11", k.scene("s11", f'''
  <g id="s11-l">{k.card(90, 650, 430, 520)}<text x="305" y="760" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="62" fill="{TEAL}">LAPOR</text>
    {k.check("s11-ok", 305, 940, 90, 26)}<text x="305" y="1120" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{NAVY}">tanpa denda</text></g>
  <g id="s11-r">{k.card(560, 650, 430, 520)}<text x="775" y="760" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="62" fill="{RED}">BOHONG</text>
    {k.xmark("s11-x", 775, 940, 90, 26)}<text x="775" y="1120" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="40" fill="{NAVY}">didenda</text></g>
''', js=[slide("#s11-l", 0.0, -120, 0, 0.4), slide("#s11-r", 0.6, 120, 0, 0.4), pop("#s11-ok", 0.4, "back.out(3)"), pop("#s11-x", 1.0, "back.out(3)")]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
