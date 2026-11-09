# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 005-finlandia-denda-gaji (Passport Doodle EN, seri Aturan Teraneh; kulit doodle memetakan hex seri).
Kepatuhan: pengemudi nyata tidak digambar (cukup tiket); tanpa merek mobil. Kulit doodle: JANGAN pakai drawSVG (tidak tampil)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NAVY, RED, HI, PURPLE, CARD, GREY, TEAL = "#1D3557", "#D62828", "#FFE066", "#7B2CBF", "#FAF7F0", "#A7B0BC", "#2A9D8F"
ORANGE, ROAD = "#E4572E", "#6C757D"
k = Kit({"ink": NAVY, "accent": RED, "hi": HI, "card": "#FFFFFF", "good": TEAL, "muted": GREY})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def ticket(g, x, y, amount, label="SPEEDING TICKET", rot=-4, s=1.0, col=RED):
    return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g id="{g}">
  <rect x="-260" y="-200" width="520" height="400" rx="16" fill="#FFFFFF" stroke="{NAVY}" stroke-width="7"/>
  <rect x="-260" y="-200" width="520" height="80" rx="16" fill="{NAVY}"/>
  <text y="-145" text-anchor="middle" font-family="Mono" font-weight="700" font-size="36" fill="#FFFFFF" letter-spacing="3">{label}</text>
  <g fill="{GREY}"><rect x="-210" y="-80" width="300" height="18" rx="9"/><rect x="-210" y="-40" width="220" height="18" rx="9"/></g>
  <text y="120" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="104" fill="{col}">{amount}</text>
</g></g>'''


def sign(g, x, y, n, r=120):
    return f'''<g transform="translate({x} {y})"><g id="{g}"><circle r="{r}" fill="#FFFFFF" stroke="{RED}" stroke-width="{r * 0.2:.0f}"/>
  <text y="{r * 0.3:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{r * 0.9:.0f}" fill="{NAVY}">{n}</text></g></g>'''


def gauge(g, x, y, r=200):
    """Speedometer setengah lingkaran; jarum `{g}-n` diputar (rotation 0 = kiri)."""
    ticks = "".join(f'<line x1="{-r * 0.85:.0f}" y1="0" x2="{-r * 0.7:.0f}" y2="0" stroke="{NAVY}" stroke-width="6" transform="rotate({a})"/>' for a in range(0, 181, 30))
    return f'''<g transform="translate({x} {y})"><g id="{g}">
  <path d="M{-r} 0 A{r} {r} 0 0 1 {r} 0 Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="7"/>{ticks}
  <g transform="rotate(0)"><g id="{g}-n"><line x1="0" y1="0" x2="{-r * 0.8:.0f}" y2="0" stroke="{RED}" stroke-width="12" stroke-linecap="round"/></g></g>
  <circle r="20" fill="{NAVY}"/></g></g>'''


def coin(g, x, y, text, r=90, col=HI, fs=48):
    return f'''<g transform="translate({x} {y})"><g id="{g}"><circle r="{r}" fill="{col}" stroke="{NAVY}" stroke-width="7"/>
  <circle r="{r - 16}" fill="none" stroke="{NAVY}" stroke-width="3" opacity="0.5"/>
  <text y="{fs * 0.35:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" fill="{NAVY}">{text}</text></g></g>'''


def payslip(g, x, y, amount, rot=3):
    return f'''<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">
  <rect x="-200" y="-150" width="400" height="300" rx="14" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <text x="-160" y="-90" font-family="Mono" font-weight="700" font-size="34" fill="{NAVY}">PAYSLIP</text>
  <g fill="{GREY}"><rect x="-160" y="-55" width="240" height="16" rx="8"/><rect x="-160" y="-22" width="180" height="16" rx="8"/></g>
  <text x="0" y="90" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="64" fill="{TEAL}">{amount}</text>
  <text x="0" y="132" text-anchor="middle" font-family="Jakarta" font-weight="700" font-size="30" fill="{NAVY}">a month</text></g></g>'''


# ---------- h00: tiket €121.000 ----------
k.add("h00", k.scene("h00", f'''
  {ticket("h00-t", 540, 990, "€121,000")}
  <g id="h00-car">{{{{ICON "fluent:police-car-light", 860, 720, 150}}}}</g>
''', js=['tl.fromTo("#h00-car", { rotation: -12 }, { rotation: 12, duration: 0.15, yoyo: true, repeat: 7, transformOrigin: "50% 100%" }, 0.1);',
         'tl.fromTo("#h00-t", { scale: 1, transformOrigin: "50% 50%" }, { scale: 1.06, duration: 0.2, yoyo: true, repeat: 1 }, 1.4);', shake("#h00-t", 2.2, 8, 4)], hook=True, src=True))

# ---------- h01: 82 di zona 50 ----------
k.add("h01", k.scene("h01", f'''
  {sign("h01-s", 260, 900, "50", 130)}
  {gauge("h01-g", 700, 1080, 230)}
  <text id="h01-n" x="700" y="1200" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="90" fill="{RED}">82</text>
''', js=[pop("#h01-s", 0.0, "back.out(2)", 0.35), pop("#h01-g", 0.3),
         'tl.fromTo("#h01-g-n", { rotation: 0, svgOrigin: "0 0" }, { rotation: 125, svgOrigin: "0 0", duration: 1.0, ease: "power2.out" }, 0.6);', pop("#h01-n", 1.5, "back.out(3)")]))

# ---------- s01: denda = harga? ----------
k.add("s01", k.scene("s01", f'''
  {ticket("s01-t", 470, 950, "€€€", rot=-6, s=0.9)}
  <g transform="translate(790 1110) rotate(18)"><g id="s01-tag"><path d="M-110 -60 L80 -60 L140 0 L80 60 L-110 60 Z" fill="{HI}" stroke="{NAVY}" stroke-width="6"/>
    <circle cx="80" cy="0" r="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>
    <text x="-20" y="18" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="50" fill="{NAVY}">PRICE</text></g></g>
''', js=[slide("#s01-t", 0.0, -120, 0, 0.4), pop("#s01-tag", 1.2, "back.out(2.5)", 0.35)]))

# ---------- s02: harga sama, perih beda ----------
k.add("s02", k.scene("s02", f'''
  <g id="s02-l">{k.card(90, 700, 420, 530)}<g>{{{{ICON "fluent:broom", 300, 820, 150}}}}</g>
    <rect x="180" y="960" width="240" height="40" rx="10" fill="{GREY}"/><rect id="s02-lb" x="180" y="960" width="240" height="40" rx="10" fill="{TEAL}"/>
    <text x="300" y="1100" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="{RED}">OUCH</text></g>
  <g id="s02-r">{k.card(570, 700, 420, 530)}<g>{{{{ICON "fluent:money-bag", 780, 820, 150}}}}</g>
    <rect x="660" y="960" width="240" height="40" rx="10" fill="{TEAL}"/>
    <text x="780" y="1100" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="{NAVY}">meh</text></g>
  {coin("s02-c", 540, 1180, "€200", 80, HI, 40)}
''', js=[slide("#s02-l", 0.0, -100, 0, 0.4), slide("#s02-r", 0.3, 100, 0, 0.4), pop("#s02-c", 0.9),
         'tl.fromTo("#s02-lb", { scaleX: 1, transformOrigin: "0% 50%" }, { scaleX: 0.25, duration: 0.6, ease: "power2.inOut" }, 1.6);', shake("#s02-l", 2.3, 6, 3)], src=True))

# ---------- s04: rumus ----------
k.add("s04", k.scene("s04", f'''
  <g id="s04-card">{k.card(80, 680, 920, 560)}</g>
  <g font-family="Jakarta" font-weight="800" fill="{NAVY}">
    <text id="s04-a" x="140" y="800" font-size="56">take-home pay</text>
    <text id="s04-b" x="140" y="900" font-size="56" fill="{RED}">− €255</text>
    <text id="s04-c" x="140" y="1000" font-size="56" fill="{PURPLE}">÷ 60</text>
    <line id="s04-l" x1="140" y1="1050" x2="940" y2="1050" stroke="{NAVY}" stroke-width="6"/>
    <text id="s04-d" x="140" y="1150" font-size="64" fill="{TEAL}">= 1 day-fine</text></g>
  <g id="s04-calc">{{{{ICON "tabler:calculator", 860, 870, 150}}}}</g>
''', js=[pop("#s04-card", 0.0, "back.out(1.4)", 0.3), slide("#s04-a", 0.4, -60, 0, 0.3), slide("#s04-b", 2.0, -60, 0, 0.3),
         slide("#s04-c", 3.3, -60, 0, 0.3), pop("#s04-l", 4.2, "power2.out", 0.2), pop("#s04-d", 4.5), pop("#s04-calc", 0.8)], src=True))

# ---------- s05: lebih cepat = lebih banyak day-fine ----------
stack = "".join(coin(f"s05-c{i}", 760, 1170 - i * 46, "1 day", 82, HI, 34) for i in range(6))
k.add("s05", k.scene("s05", f'''
  {gauge("s05-g", 330, 1100, 200)}
  {stack}
''', js=[pop("#s05-g", 0.0), 'tl.fromTo("#s05-g-n", { rotation: 20, svgOrigin: "0 0" }, { rotation: 160, svgOrigin: "0 0", duration: 2.6, ease: "sine.inOut" }, 0.5);']
     + [slide(f"#s05-c{i}", 0.7 + i * 0.4, 0, -120, 0.3) for i in range(6)], src=True))

# ---------- s06: ≤ 20 km/jam tetap, di atasnya naik ----------
k.add("s06", k.scene("s06", f'''
  <rect x="80" y="1040" width="920" height="160" rx="12" fill="{ROAD}" stroke="{NAVY}" stroke-width="6"/>
  {''.join(f'<rect x="{120 + i * 150}" y="1110" width="80" height="18" rx="8" fill="#FFFFFF"/>' for i in range(6))}
  <line id="s06-ln" x1="500" y1="700" x2="500" y2="1220" stroke="{RED}" stroke-width="8" stroke-dasharray="20 14"/>
  <text x="500" y="680" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="{RED}">+20 km/h</text>
  <g id="s06-a">{k.chip("s06-c1", 290, 900, "fixed fine", 330, 84, TEAL, 44)}</g>
  <g id="s06-b">{k.chip("s06-c2", 760, 900, "scales ↑", 330, 84, HI, 44)}</g>
  <g id="s06-car">{{{{ICON "fluent:racing-car", 200, 1090, 140}}}}</g>
''', js=[pop("#s06-ln", 0.2, "power2.out", 0.3), pop("#s06-a", 1.2), 'tl.fromTo("#s06-car", { x: 0 }, { x: 640, duration: 3.0, ease: "power1.in" }, 0.5);',
         pop("#s06-b", 3.0, "back.out(3)")], src=True))

# ---------- s07: €2.000 → €29 ----------
k.add("s07", k.scene("s07", f'''
  {payslip("s07-p", 330, 950, "€2,000")}
  <path id="s07-ar" d="M560 950 L680 950 M650 920 L680 950 L650 980" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>
  {coin("s07-c", 820, 950, "€29", 110, HI, 64)}
''', js=[pop("#s07-p", 0.0, "back.out(1.8)", 0.35), pop("#s07-ar", 1.4), pop("#s07-c", 2.4, "back.out(3)", 0.35)], src=True))

# ---------- s08: €200.000 → €3.329, tanpa batas ----------
k.add("s08", k.scene("s08", f'''
  {payslip("s08-p", 300, 900, "€200,000", -3)}
  <path id="s08-ar" d="M530 920 L640 920 M610 890 L640 920 L610 950" fill="none" stroke="{NAVY}" stroke-width="10" stroke-linecap="round"/>
  {coin("s08-c", 820, 920, "€3,329", 160, ORANGE, 64)}
  {k.stamp("s08-st", 540, 1170, "NO CAP", 380, 110, RED, -8, 70, fill="#FFFFFF")}
''', js=[pop("#s08-p", 0.0, "back.out(1.8)", 0.35), pop("#s08-ar", 1.2), pop("#s08-c", 2.0, "back.out(2)", 0.4), slam("#s08-st", 3.4)], src=True))

# ---------- s09: pengemudi sama, 2013 → 2023 ----------
k.add("s09", k.scene("s09", f'''
  {ticket("s09-a", 360, 880, "€95,000", "2013", -7, 0.72)}
  {ticket("s09-b", 700, 1080, "€121,000", "2023", 5, 0.8)}
''', js=[slide("#s09-a", 0.0, -160, 0, 0.4), slide("#s09-b", 2.2, 160, 0, 0.4), shake("#s09-b", 2.7, 6, 3)], src=True))

# ---------- s10: sama perihnya ----------
k.add("s10", k.scene("s10", f'''
  <g id="s10-s">{{{{ICON "fluent:balance-scale", 540, 960, 380}}}}</g>
  {k.chip("s10-a", 300, 1190, "% of pay", 280, 80, HI, 40)}{k.chip("s10-b", 780, 1190, "% of pay", 280, 80, HI, 40)}
''', js=['tl.fromTo("#s10-s", { rotation: -10, transformOrigin: "50% 30%" }, { rotation: 0, duration: 1.2, ease: "elastic.out(1, 0.4)" }, 0.2);',
         pop("#s10-s", 0.0, "back.out(2)", 0.3), pop("#s10-a", 1.2), pop("#s10-b", 1.5)]))

# ---------- s11: seiris gaji ----------
k.add("s11", k.scene("s11", f'''
  <g transform="translate(500 960)"><g id="s11-pie"><circle r="250" fill="{TEAL}" stroke="{NAVY}" stroke-width="7"/>
    <text y="20" x="-40" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="#FFFFFF">PAYCHECK</text></g></g>
  <g transform="translate(500 960)"><g id="s11-sl"><path d="M0 0 L250 0 A250 250 0 0 0 216 -125 Z" fill="{HI}" stroke="{NAVY}" stroke-width="7"/></g></g>
  {k.passport("s11-p", 880, 1120, 0.75, TEAL)}
''', js=[pop("#s11-pie", 0.0, "back.out(1.6)", 0.35), pop("#s11-sl", 0.0, "back.out(1.6)", 0.35),
         'tl.fromTo("#s11-sl", { x: 0, y: 0 }, { x: 90, y: -90, duration: 0.6, ease: "back.out(2)" }, 1.2);', k.blink("s11-p", 2.0)]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
