# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 004-belanda-bawah-laut (Passport Doodle EN, seri Cuma di Negara Ini; kulit doodle memetakan hex seri).
Kepatuhan: korban 1953 tidak digambar (cukup dike jebol + rumah kosong); tanpa wajah orang nyata."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NAVY, ORANGE, TEAL, HI, CARD, MUTED = "#14213D", "#E4572E", "#2A9D8F", "#FFC93C", "#fffaf1", "#9AA5B1"
SEA, LAND, GRASS, WATER, RED = "#9ED8E6", "#D9CBB3", "#9CC17A", "#5FA8D3", "#D62828"
k = Kit({"ink": NAVY, "accent": ORANGE, "hi": HI, "card": CARD, "good": TEAL, "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade
BASE = 1200  # dasar tanah penampang


def dike(g, cx, h=220, w=200):
    """Dike trapesium hijau, alas di y BASE. Anak <g id=g> → animasikan scaleY dengan transformOrigin bawah."""
    return (f'<g id="{g}"><path d="M{cx - w / 2} {BASE} L{cx - w / 6} {BASE - h} L{cx + w / 6} {BASE - h} L{cx + w / 2} {BASE} Z" '
            f'fill="{GRASS}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/></g>')


def ground():
    return f'<rect x="60" y="{BASE}" width="960" height="60" rx="10" fill="{LAND}" stroke="{NAVY}" stroke-width="6"/>'


def grow(sel, at, frm=0.4, d=0.5):
    return f'tl.fromTo("{sel}", {{ scaleY: {frm}, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: {d}, ease: "back.out(1.6)" }}, {at});'


# ---------- h00: seperempat negara di bawah laut → tembok lebih tinggi? ----------
k.add("h00", k.scene("h00", f'''
  <rect x="60" y="760" width="430" height="500" fill="{SEA}" stroke="{NAVY}" stroke-width="6"/>
  {ground()}
  <path d="M490 980 L1020 980 L1020 1200 L490 1200 Z" fill="{GRASS}" opacity="0.55"/>
  <g id="h00-house">{{{{ICON "fluent:house", 780, 1080, 150}}}}</g>
  <path id="h00-sl" d="M60 820 L1020 820" stroke="{RED}" stroke-width="6" stroke-dasharray="22 14"/>
  <text x="1000" y="800" text-anchor="end" font-family="Jakarta" font-weight="800" font-size="40" fill="{RED}">sea level</text>
  <g id="h00-wall"><rect x="470" y="700" width="60" height="500" rx="6" fill="{MUTED}" stroke="{NAVY}" stroke-width="6"/></g>
  {k.xmark("h00-x", 500, 720, 60, 20)}
''', js=[grow("#h00-wall", 0.3, 0.5, 0.8), pop("#h00-house", 0.2), 'tl.fromTo("#h00-wall", { scaleY: 1, transformOrigin: "50% 100%" }, { scaleY: 1.12, duration: 0.3, yoyo: true, repeat: 1 }, 1.3);',
         pop("#h00-x", 2.4, "back.out(3)", 0.3)], hook=True, src=True))

# ---------- h01: membuka pintu untuk air ----------
k.add("h01", k.scene("h01", f'''
  <rect x="60" y="900" width="380" height="300" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/>
  {ground()}
  <rect x="440" y="1080" width="580" height="120" fill="{GRASS}" stroke="{NAVY}" stroke-width="6"/>
  <g id="h01-in"><path d="M440 1080 Q600 1040 1000 1090 L1000 1200 L440 1200 Z" fill="{WATER}" opacity="0.85"/></g>
  {dike("h01-d", 440, 300, 160)}
  <g id="h01-gate"><rect x="410" y="900" width="60" height="180" fill="{ORANGE}" stroke="{NAVY}" stroke-width="6"/></g>
  {k.hand(730, 960, "come on in!", 70, NAVY, gid="h01-h")}
''', js=['tl.fromTo("#h01-gate", { y: 0 }, { y: -200, duration: 0.5, ease: "power2.out" }, 0.3);',
         'tl.fromTo("#h01-in", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 1.2, ease: "sine.out" }, 0.6);', slide("#h01-h", 1.4, 0, 30, 0.35)]))

# ---------- s01: air naik → dike naik (dua kali) ----------
k.add("s01", k.scene("s01", f'''
  {ground()}
  <g id="s01-w"><rect x="60" y="860" width="400" height="340" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/></g>
  {dike("s01-d", 470, 380, 200)}
  <g id="s01-house">{{{{ICON "fluent:house-with-garden", 790, 1110, 170}}}}</g>
  <g id="s01-a1"><path d="M250 1060 L250 940 M215 975 L250 940 L285 975" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/></g>
  <g id="s01-a2"><path d="M600 960 L600 830 M565 865 L600 830 L635 865" fill="none" stroke="{TEAL}" stroke-width="10" stroke-linecap="round"/></g>
''', js=[pop("#s01-house", 0.0),
         'tl.fromTo("#s01-w", { scaleY: 0.5, transformOrigin: "50% 100%" }, { scaleY: 0.75, duration: 0.6 }, 0.4);', grow("#s01-d", 0.4, 0.55, 0.01),
         'tl.fromTo("#s01-d", { scaleY: 0.55, transformOrigin: "50% 100%" }, { scaleY: 0.8, duration: 0.5, ease: "back.out(2)" }, 1.1);',
         'tl.to("#s01-w", { scaleY: 1, duration: 0.6 }, 2.0);', 'tl.to("#s01-d", { scaleY: 1, duration: 0.5, ease: "back.out(2)" }, 2.7);',
         pop("#s01-a1", 0.5), pop("#s01-a2", 1.1)]))

# ---------- s02: 1953, dike jebol ----------
waves = "".join(f'<path id="s02-wv{i}" d="M{80 + i * 40} {900 + i * 60} q45 -40 90 0 t90 0 t90 0 t90 0" fill="none" stroke="{NAVY}" stroke-width="7"/>' for i in range(3))
k.add("s02", k.scene("s02", f'''
  <rect x="60" y="850" width="420" height="350" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/>
  {waves}
  {ground()}
  <g id="s02-dl">{dike("s02-d1", 480, 300, 200)}</g>
  <path id="s02-crack" d="M470 900 L500 960 L465 1010 L505 1080" fill="none" stroke="{RED}" stroke-width="9" stroke-linecap="round"/>
  <g id="s02-flood"><path d="M520 1080 Q700 1040 1010 1100 L1010 1200 L520 1200 Z" fill="{WATER}" opacity="0.85"/></g>
  <g id="s02-house">{{{{ICON "fluent:derelict-house", 810, 1020, 170}}}}</g>
  <g id="s02-sky">{{{{ICON "fluent:cloud-with-lightning-and-rain", 240, 720, 170}}}}</g>
  {k.tag("s02-tag", 780, 780, "1 FEB 1953", 340, NAVY, 4, 46)}
''', js=[pop("#s02-sky", 0.0), pop("#s02-house", 0.1)] + [slide(f"#s02-wv{i}", 0.2 + i * 0.2, -80, 0, 0.5) for i in range(3)]
     + ['tl.fromTo("#s02-crack", { opacity: 0, scale: 0.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.35 }, 1.6);', shake("#s02-dl", 1.7, 8, 5),
        'tl.fromTo("#s02-flood", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 0.9, ease: "power2.out" }, 2.1);', slam("#s02-tag", 2.4)], src=True))

# ---------- s04: laut beres, ancaman dari belakang ----------
k.add("s04", k.scene("s04", f'''
  <rect x="60" y="700" width="300" height="540" rx="14" fill="{SEA}" stroke="{NAVY}" stroke-width="6"/>
  <text x="210" y="780" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{NAVY}">SEA</text>
  {k.check("s04-ok", 210, 900, 60, 20)}
  <rect x="360" y="700" width="660" height="540" rx="14" fill="{GRASS}" stroke="{NAVY}" stroke-width="6" opacity="0.6"/>
  <g id="s04-riv"><path d="M1020 760 C880 860 940 980 780 1040 C640 1090 640 1180 520 1240" fill="none" stroke="{WATER}" stroke-width="44" stroke-linecap="round"/></g>
  <g id="s04-pp">{k.passport("s04-p", 520, 950, 0.9, TEAL)}</g>
  <text id="s04-ex" x="720" y="830" font-family="Jakarta" font-weight="800" font-size="130" fill="{RED}" stroke="{NAVY}" stroke-width="5" paint-order="stroke">!</text>
  {k.tag("s04-tag", 870, 1170, "RIVERS", 260, WATER, -5, 46, NAVY)}
''', js=[pop("#s04-ok", 0.3, "back.out(3)"), pop("#s04-pp", 0.4), 'tl.fromTo("#s04-riv", { opacity: 0 }, { opacity: 1, duration: 1.2 }, 1.6);',
         pop("#s04-ex", 2.4, "back.out(4)"), k.blink("s04-p", 1.2), slam("#s04-tag", 2.8)], src=True))

# ---------- s06: sungai dihimpit dike → air naik ----------
k.add("s06", k.scene("s06", f'''
  {ground()}
  <g id="s06-w"><rect x="390" y="760" width="300" height="440" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/></g>
  {dike("s06-dl", 330, 460, 220)}{dike("s06-dr", 750, 460, 220)}
  <g id="s06-up"><path d="M540 1120 L540 880 M490 930 L540 880 L590 930" fill="none" stroke="{RED}" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/></g>
  <g id="s06-a"><path d="M150 1000 L280 1000 M250 970 L280 1000 L250 1030" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>
    <path d="M930 1000 L800 1000 M830 970 L800 1000 L830 1030" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/></g>
''', js=[pop("#s06-a", 0.3), 'tl.fromTo("#s06-w", { scaleY: 0.4, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 2.2, ease: "sine.inOut" }, 0.8);',
         pop("#s06-up", 1.6, "back.out(3)", 0.3)]))

# ---------- s07: rencana dibalik — dike mundur, air turun ----------
k.add("s07", k.scene("s07", f'''
  {ground()}
  <g id="s07-w"><rect x="170" y="880" width="740" height="320" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/></g>
  <g id="s07-l">{dike("s07-dl", 140, 300, 200)}</g><g id="s07-r">{dike("s07-dr", 940, 300, 200)}</g>
  <g id="s07-ch">{k.chip("s07-c", 540, 760, "room for the river", 520, 84, HI, 44)}</g>
''', js=['tl.fromTo("#s07-l", { x: 230 }, { x: 0, duration: 1.0, ease: "power2.inOut" }, 0.5);', 'tl.fromTo("#s07-r", { x: -230 }, { x: 0, duration: 1.0, ease: "power2.inOut" }, 0.5);',
         'tl.fromTo("#s07-w", { scaleX: 0.4, scaleY: 1.4, transformOrigin: "50% 100%" }, { scaleX: 1, scaleY: 0.75, duration: 1.0, ease: "power2.inOut" }, 0.5);',
         pop("#s07-ch", 1.7, "back.out(2)", 0.35)], src=True))

# ---------- s08: Nijmegen — dike mundur 350 m, kanal baru ----------
k.add("s08", k.scene("s08", f'''
  <g id="s08-map">{k.card(70, 640, 940, 620, CARD)}
    <path d="M70 820 C380 760 520 1000 1010 900" fill="none" stroke="{WATER}" stroke-width="70" stroke-linecap="round"/>
    <text x="150" y="760" font-family="Jakarta" font-weight="800" font-size="40" fill="{NAVY}">Waal</text>
    <g id="s08-city">{{{{ICON "fluent:houses", 860, 740, 120}}}}</g></g>
  <path id="s08-old" d="M120 900 C400 860 520 1080 1000 980" fill="none" stroke="{MUTED}" stroke-width="10" stroke-dasharray="20 16"/>
  <path id="s08-chan" d="M200 930 C420 960 560 1140 960 1060" fill="none" stroke="{WATER}" stroke-width="44" stroke-linecap="round"/>
  <path id="s08-new" d="M120 1010 C400 1050 540 1230 1000 1140" fill="none" stroke="{GRASS}" stroke-width="18" stroke-linecap="round"/>
  <g id="s08-arr"><path d="M700 1010 L700 1120" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round"/><path d="M675 1095 L700 1125 L725 1095" fill="none" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round"/></g>
  {k.tag("s08-tag", 820, 1200, "350 m back", 300, ORANGE, -4, 44)}
''', js=[pop("#s08-map", 0.0, "back.out(1.4)", 0.35), 'tl.fromTo("#s08-old", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.6);',
         'tl.fromTo("#s08-new", { opacity: 0, scale: 0.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.9 }, 1.2);', pop("#s08-arr", 1.6),
         'tl.fromTo("#s08-chan", { opacity: 0, scale: 0.9, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 1.0 }, 2.4);', slam("#s08-tag", 2.0)], src=True))

# ---------- s09: Noordwaard — dike diturunkan, ladang banjir sengaja ----------
k.add("s09", k.scene("s09", f'''
  <rect x="60" y="840" width="330" height="360" fill="{WATER}" stroke="{NAVY}" stroke-width="6"/>
  {ground()}
  <rect x="390" y="1110" width="630" height="90" fill="{GRASS}" stroke="{NAVY}" stroke-width="6"/>
  <g id="s09-fl"><path d="M400 1110 Q620 1080 1010 1120 L1010 1200 L400 1200 Z" fill="{WATER}" opacity="0.85"/></g>
  <path d="M760 1110 Q850 1010 940 1110 Z" fill="{LAND}" stroke="{NAVY}" stroke-width="6"/>
  <g id="s09-farm">{{{{ICON "fluent:house", 850, 1040, 110}}}}</g>
  <g id="s09-tr">{{{{ICON "fluent:tractor", 560, 1060, 110}}}}</g>
  <g id="s09-d">{dike("s09-dk", 400, 360, 150)}</g>
  {k.tag("s09-tag", 640, 800, "−3 m", 200, ORANGE, -6, 52)}
''', js=['tl.fromTo("#s09-dk", { scaleY: 1, transformOrigin: "50% 100%" }, { scaleY: 0.72, duration: 0.8, ease: "power2.inOut" }, 0.4);', slam("#s09-tag", 0.9),
         pop("#s09-tr", 0.2), pop("#s09-farm", 0.3), 'tl.fromTo("#s09-tr", { x: 0 }, { x: -60, duration: 0.6 }, 1.6);',
         'tl.fromTo("#s09-fl", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 1.4, ease: "sine.out" }, 2.4);'], src=True))

# ---------- s10: lebih lebar → 35 cm lebih rendah ----------
def mini(g, x, w, lvl):
    return f'''<g id="{g}">{k.card(x, 760, 440, 470, CARD)}
    <rect x="{x + 220 - w / 2}" y="{lvl}" width="{w}" height="{1180 - lvl}" fill="{WATER}" stroke="{NAVY}" stroke-width="5"/>
    <path d="M{x + 220 - w / 2 - 50} 1180 L{x + 220 - w / 2} 850 L{x + 220 - w / 2 + 6} 1180 Z" fill="{GRASS}" stroke="{NAVY}" stroke-width="5"/>
    <path d="M{x + 220 + w / 2 + 50} 1180 L{x + 220 + w / 2} 850 L{x + 220 + w / 2 - 6} 1180 Z" fill="{GRASS}" stroke="{NAVY}" stroke-width="5"/></g>'''


k.add("s10", k.scene("s10", f'''
  {mini("s10-a", 70, 140, 880)}{mini("s10-b", 570, 320, 990)}
  <path d="M570 880 L1010 880" stroke="{RED}" stroke-width="5" stroke-dasharray="14 10"/>
  <g id="s10-dn"><path d="M960 890 L960 975 M935 950 L960 980 L985 950" fill="none" stroke="{ORANGE}" stroke-width="9" stroke-linecap="round"/></g>
  {k.tag("s10-tag", 790, 1210, "−35 cm", 240, TEAL, -4, 48)}
''', js=[slide("#s10-a", 0.0, -100, 0, 0.4), slide("#s10-b", 0.8, 100, 0, 0.4), pop("#s10-dn", 1.6), slam("#s10-tag", 2.0)], src=True))

# ---------- s11: bekal — tembok terbaik = ladang ----------
k.add("s11", k.scene("s11", f'''
  {ground()}
  <rect x="60" y="1060" width="960" height="140" fill="{GRASS}" stroke="{NAVY}" stroke-width="6"/>
  <g id="s11-w"><path d="M60 1080 Q400 1040 760 1090 L760 1200 L60 1200 Z" fill="{WATER}" opacity="0.8"/></g>
  <g id="s11-cow">{{{{ICON "fluent:cow", 260, 990, 130}}}}</g>
  <g id="s11-pp">{k.passport("s11-p", 880, 930, 0.9, TEAL)}</g>
  <g id="s11-sh">{k.card(380, 720, 340, 140, CARD)}<text x="550" y="808" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{NAVY}">FLOOD FIELD</text></g>
''', js=[pop("#s11-sh", 0.0, "back.out(2)", 0.35), 'tl.fromTo("#s11-w", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 1.2 }, 0.4);',
         pop("#s11-cow", 0.6), pop("#s11-pp", 0.9), k.blink("s11-p", 2.0)]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
