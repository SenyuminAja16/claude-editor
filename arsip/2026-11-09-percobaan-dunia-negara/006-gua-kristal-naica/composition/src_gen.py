# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""006-gua-kristal-naica (EN, Passport Doodle) — palet dasar seri Tempat Misterius (malam/krem/oranye/cyan);
kulit EN memetakan oranye → pink, cyan → kuning, krem → putih kapur, lalu rough.js. Misteri dokumenter, bukan horor."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

NIGHT, DEEP, CREAM, ORANGE, CYAN, FOG, CONTOUR, GOOD = "#0B1D2E", "#0B3954", "#F6EFE3", "#E4572E", "#5EEAD4", "#3A506B", "#8FB8C9", "#2A9D8F"
XTAL, XTAL2, ROCK, WATER = "#EAF4F7", "#BCD3DC", "#7A5C45", "#3D7EA6"
k = Kit({"ink": NIGHT, "accent": ORANGE, "hi": CYAN, "card": CREAM, "good": GOOD, "muted": CONTOUR})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def H(x, y, t, fs=46, col=CREAM, gid=""):
    return k.hand(x, y, t, fs, col, gid=gid)


def beam(x1, y1, x2, y2, w=46, gid=""):
    """Balok kristal gipsum: batang heksagonal pucat dengan ujung runcing."""
    import math
    dx, dy = x2 - x1, y2 - y1
    L = math.hypot(dx, dy); ang = math.degrees(math.atan2(dy, dx))
    i = f' id="{gid}"' if gid else ""
    return (f'<g transform="translate({x1} {y1}) rotate({ang:.1f})"><g{i}>'
            f'<path d="M0 {-w / 2} L{L - w} {-w / 2} L{L} 0 L{L - w} {w / 2} L0 {w / 2} Z" fill="{XTAL}" stroke="{NIGHT}" stroke-width="6" stroke-linejoin="round"/>'
            f'<path d="M0 {-w / 6} L{L - w * 0.7} {-w / 6}" stroke="{XTAL2}" stroke-width="{max(6, w / 5):.0f}" stroke-linecap="round"/></g></g>')


def cave(y0=600, y1=1240):
    """Mulut gua: dinding batu cokelat kiri/kanan + langit-langit."""
    return (f'<path d="M0 {y0} L1080 {y0} L1080 {y1} L0 {y1} Z" fill="{DEEP}"/>'
            f'<path d="M0 {y0} Q260 {y0 + 140} 540 {y0 + 90} Q820 {y0 + 40} 1080 {y0 + 150} L1080 {y0} Z" fill="{ROCK}" stroke="{NIGHT}" stroke-width="6"/>'
            f'<path d="M0 {y1} Q300 {y1 - 120} 540 {y1 - 80} Q800 {y1 - 40} 1080 {y1 - 130} L1080 {y1} Z" fill="{ROCK}" stroke="{NIGHT}" stroke-width="6"/>')


# ---------- h00: 10 menit, maksimal ----------
k.add("h00", k.scene("h00", f'''{cave()}
{beam(40, 1150, 620, 760, 60, "h00-b1")}{beam(1060, 1110, 520, 880, 52, "h00-b2")}{beam(160, 640, 700, 1010, 40, "h00-b3")}
<g id="h00-sw">{{{{ICON "fluent:stopwatch", 820, 760, 190}}}}</g>
{k.passport("h00-pp", 300, 1020, 0.5, rot=-8)}''', js=[
    pop("#h00-sw", 0.05, "back.out(2)"), 'tl.fromTo("#h00-sw", { rotation: -8 }, { rotation: 8, duration: 0.25, yoyo: true, repeat: 7, ease: "sine.inOut", transformOrigin: "50% 50%" }, 0.4);',
    k.blink("h00-pp", 0.8), shake("#h00-pp", 2.2, 5, 5)], hook=True))

# ---------- h01: keringatmu berhenti bekerja ----------
k.add("h01", k.scene("h01", f'''{k.passport("h01-pp", 540, 900, 1.0, rot=0)}
{"".join(f'<g id="h01-d{i}">{{{{ICON "fluent:droplet", {x}, {y}, 70}}}}</g>' for i, (x, y) in enumerate(((380, 760), (720, 740), (360, 1000), (740, 1020))))}
{k.xmark("h01-x", 540, 900, 150, 26)}''', js=[
    pop("#h01-pp", 0.05, "back.out(2)"),
    *[f'tl.fromTo("#h01-d{i}", {{ y: -30, opacity: 0 }}, {{ y: 60, opacity: 1, duration: 0.7, ease: "power1.in" }}, {0.4 + i * 0.25:.2f});' for i in range(4)],
    'tl.to("#h01-pp-mouth", { scaleY: -1, duration: 0.2, transformOrigin: "50% 50%" }, 1.2);', pop("#h01-x", "D * 0.6"), shake("#h01-stage", "D * 0.6 + 0.3", 6, 3)]))

# ---------- s01: kristal ±12 m vs tiang telepon & maskot ----------
k.add("s01", k.scene("s01", f'''{cave(620, 1250)}
{beam(80, 1100, 1000, 840, 64, "s01-b")}
<g id="s01-pole"><rect x="300" y="640" width="22" height="440" fill="{ROCK}" stroke="{NIGHT}" stroke-width="5"/>
  <rect x="250" y="680" width="122" height="16" fill="{ROCK}" stroke="{NIGHT}" stroke-width="4"/>{H(311, 1140, "telephone pole", 38)}</g>
{k.passport("s01-pp", 820, 1110, 0.28, rot=6)}
<g id="s01-m"><path d="M80 1210 L1000 1210" stroke="{CYAN}" stroke-width="6" stroke-dasharray="14 10"/>
  <path d="M80 1190 V1230 M1000 1190 V1230" stroke="{CYAN}" stroke-width="6"/>{H(540, 1178, "≈ 12 m", 52, CYAN)}</g>''', src=True, js=[
    'tl.fromTo("#s01-b", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 0.9, ease: "power2.out" }, 0.3);',
    slide("#s01-pole", 1.4, dy=60), pop("#s01-pp", 2.0, "back.out(2)"), k.blink("s01-pp", 2.6),
    'tl.fromTo("#s01-m", { opacity: 0, scaleX: 0, transformOrigin: "50% 50%" }, { opacity: 1, scaleX: 1, duration: 0.4 }, D * 0.6);']))

# ---------- s02: 50 °C + > 90% kelembapan → keringat tak menguap ----------
k.add("s02", k.scene("s02", f'''{k.card(70, 620, 440, 400)}
<g id="s02-th">{{{{ICON "fluent:thermometer", 290, 770, 150}}}}</g>{H(290, 960, "≈ 50 °C", 64, NIGHT)}
{k.card(570, 620, 440, 400)}
<g id="s02-dr">{{{{ICON "fluent:sweat-droplets", 790, 770, 150}}}}</g>{H(790, 960, "90%+ humid", 60, NIGHT)}
<g id="s02-ev"><rect x="70" y="1060" width="940" height="160" rx="22" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
  <path d="M170 1180 q-20 -30 0 -60 q20 -30 0 -60" fill="none" stroke="{CONTOUR}" stroke-width="8" stroke-linecap="round" opacity="0.6"/>
  <text x="590" y="1158" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="50" fill="{NIGHT}">sweat can't evaporate</text></g>
{k.xmark("s02-x", 170, 1130, 34, 12)}''', src=True, js=[
    pop("#s02-th", 0.2, "back.out(2)"), 'tl.fromTo("#s02-th", { y: 0 }, { y: -12, duration: 0.2, yoyo: true, repeat: 3 }, 0.6);',
    pop("#s02-dr", 1.4, "back.out(2)"), slide("#s02-ev", "D * 0.55", dy=60), pop("#s02-x", "D * 0.55 + 0.5")]))

# ---------- s03: tapi misteri sebenarnya ----------
k.add("s03", k.scene("s03", f'''{beam(200, 1150, 880, 700, 120, "s03-b")}
<g transform="translate(860 760)"><g id="s03-q"><circle r="90" fill="{CYAN}" stroke="{NIGHT}" stroke-width="7"/>
  <text y="44" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="130" fill="{NIGHT}">?</text></g></g>''', js=[
    'tl.fromTo("#s03-b", { scaleX: 0.15, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 1.2, ease: "power2.out" }, 0.2);',
    pop("#s03-q", 1.3, "back.out(3)"), shake("#s03-q", 1.7, 6, 5)]))

# ---------- s04: air panas mendingin pelan di bawah 58 °C ----------
k.add("s04", k.scene("s04", f'''<path d="M120 640 Q540 560 960 640 L960 1220 L120 1220 Z" fill="{ROCK}" stroke="{NIGHT}" stroke-width="7"/>
<path id="s04-w" d="M160 760 L920 760 L920 1180 L160 1180 Z" fill="{WATER}" stroke="{NIGHT}" stroke-width="5" opacity="0.85"/>
{beam(200, 1170, 560, 900, 44, "s04-b1")}{beam(880, 1170, 600, 960, 40, "s04-b2")}
<g transform="translate(1000 900)"><g id="s04-th"><rect x="-26" y="-200" width="52" height="300" rx="26" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
  <circle cy="120" r="46" fill="{ORANGE}" stroke="{NIGHT}" stroke-width="6"/>
  <rect id="s04-mer" x="-12" y="-170" width="24" height="270" rx="12" fill="{ORANGE}"/></g></g>
{H(1000, 1160 - 10, "< 58 °C", 44, CYAN)}''', src=True, js=[
    slide("#s04-th", 0.2, dx=60),
    'tl.fromTo("#s04-mer", { scaleY: 1, transformOrigin: "50% 100%" }, { scaleY: 0.55, duration: 2.5, ease: "sine.inOut" }, 0.6);',
    'tl.fromTo("#s04-b1", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 2.6, ease: "sine.out" }, 1.6);',
    'tl.fromTo("#s04-b2", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 2.6, ease: "sine.out" }, 2.0);']))

# ---------- s06: selembar kertas tiap 200 tahun ----------
k.add("s06", k.scene("s06", f'''<g id="s06-st">{"".join(f'<rect x="{300 + (i % 2) * 6}" y="{1160 - i * 22}" width="480" height="18" rx="3" fill="{CREAM}" stroke="{NIGHT}" stroke-width="4"/>' for i in range(14))}</g>
<g id="s06-top"><rect x="300" y="760" width="480" height="18" rx="3" fill="{CYAN}" stroke="{NIGHT}" stroke-width="4"/></g>
{H(540, 720, "+1 sheet = 200 years", 52, CREAM)}
<g id="s06-mi">{k.chip("s06-c", 540, 1240 - 20, "1 m ≈ nearly 1,000,000 years", 760, 80, CYAN, 40)}</g>''', src=True, js=[
    'tl.fromTo("#s06-st", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 1.0, ease: "power2.out" }, 0.2);',
    'tl.fromTo("#s06-top", { y: -160, opacity: 0 }, { y: 70, opacity: 1, duration: 0.6, ease: "bounce.out" }, 1.3);',
    pop("#s06-mi", "D * 0.6", "back.out(2)")]))

# ---------- s07: pompa → kolam Olimpiade tiap 40 menit ----------
k.add("s07", k.scene("s07", f'''{k.card(80, 660, 380, 420, FOG)}
<rect x="80" y="860" width="380" height="220" rx="0" fill="{WATER}" opacity="0.85"/>
{beam(110, 1060, 420, 900, 34, "s07-b")}
<g id="s07-pipe"><path d="M300 700 L300 620 L700 620 L700 780" fill="none" stroke="{CONTOUR}" stroke-width="34" stroke-linejoin="round"/>
  <path d="M300 700 L300 620 L700 620 L700 780" fill="none" stroke="{NIGHT}" stroke-width="6" stroke-linejoin="round"/></g>
<g id="s07-pool"><rect x="560" y="820" width="440" height="240" rx="18" fill="{WATER}" stroke="{NIGHT}" stroke-width="7"/>
  {"".join(f'<path d="M{600 + i * 70} 860 V1030" stroke="{CREAM}" stroke-width="5" stroke-dasharray="14 12"/>' for i in range(6))}</g>
{H(780, 1130, "Olympic pool", 46)}
<g id="s07-tm">{k.chip("s07-c", 780, 1210, "every 40 min", 360, 74, CYAN, 40)}</g>''', src=True, js=[
    'tl.fromTo("#s07-pipe", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.2);',
    'tl.fromTo("#s07-pool", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 1.4, ease: "sine.out" }, 0.7);',
    pop("#s07-tm", "D * 0.6", "back.out(2)")]))

# ---------- s08: 2015, air menang ----------
k.add("s08", k.scene("s08", f'''{k.card(140, 640, 800, 580, FOG)}
<rect id="s08-w" x="146" y="646" width="788" height="568" fill="{WATER}" opacity="0.9"/>
{beam(180, 1180, 640, 900, 46, "s08-b1")}{beam(900, 1180, 600, 980, 40, "s08-b2")}
<g transform="translate(540 760)"><g id="s08-door"><rect x="-150" y="-80" width="300" height="120" rx="12" fill="{CREAM}" stroke="{NIGHT}" stroke-width="6"/>
  <text y="2" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="{ORANGE}">CLOSED</text></g></g>''', src=True, js=[
    'tl.fromTo("#s08-w", { scaleY: 0, transformOrigin: "50% 100%" }, { scaleY: 0.75, duration: D * 0.8, ease: "sine.inOut" }, 0.3);',
    slam("#s08-door", 1.4), shake("#s08-stage", 1.62, 5, 3)]))

# ---------- s09: mikroba? mungkin ----------
k.add("s09", k.scene("s09", f'''{beam(120, 1000, 960, 820, 150, "s09-b")}
<g transform="translate(560 900)"><g id="s09-mg"><circle r="150" fill="none" stroke="{NIGHT}" stroke-width="20"/><circle r="150" fill="none" stroke="{CREAM}" stroke-width="8"/>
  <path d="M106 106 L210 210" stroke="{NIGHT}" stroke-width="34" stroke-linecap="round"/></g></g>
<g id="s09-mi">{{{{ICON "fluent:microbe", 560, 900, 150}}}}</g>
<g id="s09-t">{k.chip("s09-c", 540, 1180, "≤ 50,000 years? · not peer-reviewed", 900, 80, CREAM, 38)}</g>''', src=True, js=[
    'tl.fromTo("#s09-b", { opacity: 0 }, { opacity: 1, duration: 0.3 }, 0.1);', slide("#s09-mg", 0.5, dx=-200), pop("#s09-mi", 1.2, "back.out(3)"),
    'tl.fromTo("#s09-mi", { rotation: -10 }, { rotation: 10, duration: 0.4, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, 1.6);',
    slide("#s09-t", "D * 0.6", dy=50)]))

k.write(sys.argv[1])
