# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""002-lisensi-ikan-buntal — adegan buatan sendiri (palet seri Aturan Teraneh)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
from srckit import Kit

INK, RED, PURP, HI, GOOD, CARD, MUTED, SEA, WOOD = "#1D3557", "#D62828", "#7B2CBF", "#FFE066", "#2A9D8F", "#FFFFFF", "#A7B0BC", "#DCE6F2", "#E9C28F"
k = Kit({"ink": INK, "accent": RED, "hi": HI, "card": CARD, "good": GOOD, "muted": MUTED})
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade


def fugu(g, x, y, s=1.0, flip=False):
    """Ikan buntal menggembung menghadap kanan. Anak grup: -sp (duri), -tox (rona racun ungu)."""
    sp = "".join(f'<path d="M0 -104 L10 -128 L-10 -128 Z" transform="rotate({a})" fill="{INK}"/>' for a in range(-150, 180, 30))
    spots = "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#B8862F" opacity="0.55"/>' for cx, cy, r in ((-40, -60, 12), (10, -78, 9), (48, -48, 11), (-70, -18, 8), (-10, -34, 7)))
    sx = -s if flip else s
    return f'''<g transform="translate({x} {y}) scale({sx} {s})"><g id="{g}">
  <path d="M-100 0 L-170 -60 L-160 0 L-170 60 Z" fill="#E7B858" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
  <g id="{g}-sp">{sp}</g>
  <circle r="106" fill="#F2D27A" stroke="{INK}" stroke-width="7"/>
  <path d="M-92 30 Q0 112 92 30 Q60 96 0 100 Q-60 96 -92 30 Z" fill="#FFF4D6"/>
  {spots}
  <circle id="{g}-tox" r="102" fill="{PURP}" opacity="0"/>
  <path d="M-10 20 Q20 60 -6 78" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round"/>
  <ellipse cx="-14" cy="40" rx="34" ry="16" fill="#E7B858" stroke="{INK}" stroke-width="5" transform="rotate(-25 -14 40)"/>
  <circle cx="52" cy="-22" r="26" fill="#FFFFFF" stroke="{INK}" stroke-width="5"/><circle cx="60" cy="-20" r="12" fill="{INK}"/>
  <ellipse cx="104" cy="22" rx="12" ry="9" fill="#F7A9A0" stroke="{INK}" stroke-width="5"/>
</g></g>'''


def puff(g, at, d=0.35):
    return (f'tl.fromTo("#{g}", {{ scaleX: 0.9, scaleY: 0.62, transformOrigin: "50% 50%" }}, {{ scaleX: 1, scaleY: 1, duration: {d}, ease: "back.out(3)" }}, {at});\n      '
            f'tl.fromTo("#{g}-sp", {{ scale: 0.7, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: {d}, ease: "back.out(3)" }}, {at});')


def bob(g, at, n=3, dy=10):
    return f'tl.to("#{g}", {{ y: -{dy}, duration: 0.45, yoyo: true, repeat: {n * 2 - 1}, ease: "sine.inOut" }}, {at});'


def tox(g, at, to=0.42, d=0.8):
    return f'tl.fromTo("#{g}-tox", {{ opacity: 0 }}, {{ opacity: {to}, duration: {d}, ease: "power2.inOut" }}, {at});'


def arrow(g, x0, y, x1):
    return (f'<path id="{g}" d="M{x0} {y} L{x1} {y}" stroke="{INK}" stroke-width="9" stroke-linecap="round" fill="none"/>'
            f'<path id="{g}h" d="M{x1 - 26} {y - 22} L{x1 + 4} {y} L{x1 - 26} {y + 22}" stroke="{INK}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" fill="none"/>')


def arrow_js(g, at):
    return (f'tl.fromTo("#{g}", {{ drawSVG: "0% 0%" }}, {{ drawSVG: "0% 100%", duration: 0.35, ease: "power2.out" }}, {at});\n      '
            f'tl.fromTo("#{g}h", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {at + 0.3:.2f});')


def board(x, y, w, h):
    grain = "".join(f'<path d="M{x + 40} {y + gy} q {w / 4} -14 {w / 2} 0 t {w / 2 - 80} 0" fill="none" stroke="#B8862F" stroke-width="4" opacity="0.5"/>' for gy in (h * 0.3, h * 0.55, h * 0.8))
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="30" fill="{WOOD}" stroke="{INK}" stroke-width="7"/>{grain}'


# ---------- h00: hook — ikan di talenan, pisau berhenti, stempel menghantam ----------
k.add("h00", k.scene("h00", f'''{board(110, 760, 860, 380)}
{fugu("h00-f", 500, 940, 1.25)}
<g id="h00-kn" transform="translate(830 700) rotate(-30)">{{{{ICON "fluent:kitchen-knife", 0, 0, 230}}}}</g>
<g id="h00-flag">{{{{FLAG "jp", 940, 600, 100}}}}</g>
{k.stamp("h00-st", 540, 1170, "DILARANG", 520, 150, RED, -7, 76, "TANPA LISENSI")}''', js=[
    puff("h00-f", 0.15), bob("h00-f", 0.6, 3, 8),
    'tl.fromTo("#h00-kn", { y: -180, opacity: 0 }, { y: 0, opacity: 1, duration: 0.4, ease: "power3.out" }, 0.2);',
    'tl.to("#h00-kn", { y: -40, duration: 0.18, ease: "power2.out" }, 0.75);',
    shake("#h00-kn", 0.95, 5, 5),
    pop("#h00-flag", 0.4, "back.out(2)"),
    slam("#h00-st", 1.3), shake("#h00-stage", 1.52, 7, 3)], hook=True))

# ---------- h01: salah potong → racun; penawar tidak ada ----------
drops = "".join(f'<g id="h01-d{i}"><circle cx="{x}" cy="{y}" r="{r}" fill="{PURP}" stroke="{INK}" stroke-width="4"/></g>' for i, (x, y, r) in enumerate(((210, 760, 18), (300, 700, 24), (380, 780, 15))))
k.add("h01", k.scene("h01", f'''{k.card(70, 600, 450, 600)}
{fugu("h01-f", 295, 930, 0.95)}
<g opacity="0.85">{drops}</g>
{k.hand(295, 1160, "racunnya ada di dalam", 44)}
{k.card(560, 600, 450, 600)}
<g id="h01-pill">{{{{ICON "fluent:pill", 785, 860, 230}}}}</g>
{k.xmark("h01-x", 785, 860, 120, 22)}
{k.hand(785, 1160, "penawar?", 56)}''', src=True, js=[
    slide("#h01-f", 0.1, dx=-60), tox("h01-f", 0.6, 0.5, 1.0),
    *[f'tl.fromTo("#h01-d{i}", {{ y: 40, opacity: 0 }}, {{ y: -30, opacity: 1, duration: 0.8, ease: "power1.out" }}, {0.8 + i * 0.25:.2f});' for i in range(3)],
    pop("#h01-pill", "D * 0.45", "back.out(2)"), pop("#h01-x", "D * 0.45 + 0.6", "back.out(3)"), shake("#h01-x", "D * 0.45 + 0.95", 6, 3)]))

# ---------- s01: digarami / direndam / dimasak → tetap beracun ----------
cols = [(220, "fluent:salt", "garam"), (540, "fluent:bucket", "rendam"), (860, "fluent:fire", "masak")]
items = "".join(f'''<g id="s01-c{i}"><circle cx="{x}" cy="1060" r="92" fill="{CARD}" stroke="{INK}" stroke-width="6"/>{{{{ICON "{ic}", {x}, 1060, 110}}}}
  {k.hand(x, 1215, t, 50)}</g>{k.xmark(f"s01-x{i}", x + 70, 990, 34, 14)}''' for i, (x, ic, t) in enumerate(cols))
k.add("s01", k.scene("s01", f'''{fugu("s01-f", 540, 720, 0.95)}
{items}''', src=True, js=[
    tox("s01-f", 0.0, 0.5, 0.01), bob("s01-f", 0.2, 3, 8),
    *[x for i in range(3) for x in (pop(f"#s01-c{i}", f"{0.4 + i * 0.75:.2f}", "back.out(2)"), pop(f"#s01-x{i}", f"{0.75 + i * 0.75:.2f}", "back.out(3)"))],
    'tl.to("#s01-f-tox", { opacity: 0.62, duration: 0.15, yoyo: true, repeat: 3 }, 2.75);']))

# ---------- s03: 18 menit, pilah boleh / buang ----------
k.add("s03", k.scene("s03", f'''{fugu("s03-f", 330, 700, 0.85)}
<g id="s03-tm"><circle cx="800" cy="700" r="128" fill="{CARD}" stroke="{INK}" stroke-width="8"/>
  <rect x="775" y="548" width="50" height="30" rx="8" fill="{INK}"/>
  <circle cx="800" cy="700" r="108" fill="none" stroke="{HI}" stroke-width="22"/>
  <circle id="s03-ring" cx="800" cy="700" r="108" fill="none" stroke="{RED}" stroke-width="22" transform="rotate(-90 800 700)"/>
  <text id="s03-clock" x="800" y="722" text-anchor="middle" font-family="Mono" font-weight="700" font-size="60" fill="{INK}">18:00</text></g>
{k.card(80, 900, 430, 330, "#EAF6F3")}{k.check("s03-ok", 295, 960, 34, 14)}{k.hand(295, 1200, "boleh dimakan", 46)}
{k.card(570, 900, 430, 330, "#FBE9E9")}{k.xmark("s03-no", 785, 960, 30, 14)}{k.hand(785, 1200, "dibuang", 46)}
{k.chip("s03-p1", 295, 1080, "daging", 240, 84, CARD, 42)}
{k.chip("s03-p2", 785, 1080, "hati", 200, 84, "#F3B6B6", 42)}''', src=True, js=[
    pop("#s03-tm", 0.1, "back.out(2)"), pop("#s03-ok", 0.5), pop("#s03-no", 0.6),
    'tl.fromTo("#s03-ring", { drawSVG: "0% 100%" }, { drawSVG: "0% 0%", duration: D * 0.85, ease: "none" }, 0.2);',
    'const ck = document.querySelector("#s03-clock"), o = { v: 1080 };',
    'tl.fromTo(o, { v: 1080 }, { v: 0, duration: D * 0.85, ease: "none", onUpdate: () => { const s = Math.round(o.v); ck.textContent = String(Math.floor(s / 60)).padStart(2, "0") + ":" + String(s % 60).padStart(2, "0"); } }, 0.2);',
    'tl.fromTo("#s03-p1", { x: 35, y: -380, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power2.inOut" }, 1.2);',
    'tl.fromTo("#s03-p2", { x: -455, y: -380, opacity: 0 }, { x: 0, y: 0, opacity: 1, duration: 0.55, ease: "power2.inOut" }, 2.3);',
    shake("#s03-p2", 2.9, 5, 3)]))

# ---------- s05: re-hook — berhasil nggak? ----------
k.add("s05", k.scene("s05", f'''<g id="s05-doc" transform="rotate(-3 540 900)">{k.card(230, 600, 620, 600)}
  <rect x="230" y="600" width="620" height="90" rx="22" fill="{INK}"/>
  <text x="540" y="660" text-anchor="middle" font-family="Mono" font-weight="700" font-size="36" fill="#FFFFFF" letter-spacing="3">ATURAN FUGU</text>
  <g fill="{MUTED}"><rect x="290" y="750" width="440" height="20" rx="10"/><rect x="290" y="805" width="380" height="20" rx="10"/><rect x="290" y="860" width="410" height="20" rx="10"/></g>
  <text id="s05-q" x="540" y="1130" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="230" fill="{HI}" stroke="{INK}" stroke-width="8" paint-order="stroke">?</text></g>
<g id="s05-mag">{{{{ICON "fluent:face-with-monocle", 830, 1050, 200}}}}</g>''', js=[
    slide("#s05-doc", 0.05, dy=80), pop("#s05-q", 0.6, "back.out(3)"),
    'tl.fromTo("#s05-mag", { x: 200, opacity: 0 }, { x: 0, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }, 0.9);',
    'tl.to("#s05-mag", { x: -60, y: -40, duration: 0.5, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.4);']))

# ---------- s07: jangan masak sendiri (mancing/pemberian) — dapur rumah vs koki berlisensi ----------
k.add("s07", k.scene("s07", f'''<g id="s07-L">{k.card(50, 600, 470, 620, "#FBE9E9")}
  {{{{ICON "fluent:house", 170, 720, 150}}}}{{{{ICON "fluent:fishing-pole", 400, 730, 150}}}}
  {fugu("s07-f1", 285, 960, 0.6)}
  {k.hand(285, 1185, "masak sendiri", 50)}</g>
{k.stamp("s07-st", 285, 960, "JANGAN", 360, 120, RED, -12, 66)}
<g id="s07-R">{k.card(560, 600, 470, 620, "#EAF6F3")}
  {{{{ICON "fluent:cook", 795, 820, 230}}}}
  <g transform="translate(795 1040)"><rect x="-120" y="-50" width="240" height="100" rx="14" fill="{CARD}" stroke="{INK}" stroke-width="5"/>
    <rect x="-100" y="-30" width="60" height="60" rx="8" fill="{MUTED}"/><text x="30" y="14" text-anchor="middle" font-family="Mono" font-weight="700" font-size="34" fill="{INK}">LISENSI</text></g>
  {k.hand(795, 1185, "koki berlisensi", 50)}</g>
{k.check("s07-ok", 960, 660, 34, 14)}''', src=True, js=[
    slide("#s07-L", 0.1, dx=-80), pop("#s07-f1", 0.5, "back.out(2)"),
    slam("#s07-st", "D * 0.4"), shake("#s07-L", "D * 0.4 + 0.22", 6, 3),
    slide("#s07-R", "D * 0.55", dx=80), pop("#s07-ok", "D * 0.55 + 0.5")]))

# ---------- s08: rantai makanan — bakteri → makanan → fugu ----------
k.add("s08", k.scene("s08", f'''{k.card(60, 620, 960, 600, SEA)}
<g id="s08-a"><circle cx="190" cy="860" r="110" fill="{CARD}" stroke="{INK}" stroke-width="6"/>{{{{ICON "fluent:microbe", 190, 860, 150}}}}</g>
{k.hand(190, 1040, "bakteri laut", 46, gid="s08-la")}
{arrow("s08-r1", 320, 860, 410)}
<g id="s08-b"><circle cx="540" cy="860" r="110" fill="{CARD}" stroke="{INK}" stroke-width="6"/>{{{{ICON "fluent:snail", 540, 860, 150}}}}</g>
{k.hand(540, 1040, "makanannya", 46, gid="s08-lb")}
{arrow("s08-r2", 670, 860, 740)}
{fugu("s08-f", 880, 860, 0.72)}
{k.hand(880, 1040, "fugu", 50, gid="s08-lc")}
{k.chip("s08-ch", 540, 1150, "racunnya dari LUAR", 560, 84, HI, 44)}''', src=True, js=[
    pop("#s08-f", 0.2, "back.out(2)"), pop("#s08-lc", 0.4),
    pop("#s08-a", "D * 0.3", "back.out(2)"), pop("#s08-la", "D * 0.3 + 0.2"), arrow_js("s08-r1", 2.5),
    pop("#s08-b", 2.8, "back.out(2)"), pop("#s08-lb", 3.0), arrow_js("s08-r2", 3.3),
    tox("s08-f", 3.6, 0.5, 0.9), pop("#s08-ch", "D * 0.78", "back.out(2)")]))

# ---------- s09: 6.000+ fugu ternak → tidak beracun ----------
fish = []
pos = [(200 + (i % 4) * 225, 720 + (i // 4) * 170) for i in range(12)]
for i, (x, y) in enumerate(pos):
    fish.append(f'<g id="s09-w{i}">{fugu(f"s09-f{i}", x, y, 0.42, flip=(i // 4) % 2 == 1)}</g>{k.check(f"s09-c{i}", x + 55, y - 40, 20, 9)}')
k.add("s09", k.scene("s09", f'''{k.card(80, 600, 920, 540, SEA)}
<g stroke="{INK}" stroke-width="2" opacity="0.18">{"".join(f'<line x1="{x}" y1="600" x2="{x}" y2="1140"/>' for x in range(140, 1000, 60))}</g>
{"".join(fish)}
<g id="s09-n">{k.chip("s09-nc", 300, 1190, "6.000+ ekor", 360, 90, CARD, 46)}</g>
<g id="s09-z">{k.chip("s09-zc", 760, 1190, "0 beracun", 330, 90, HI, 46)}</g>''', src=True, js=[
    *[f'tl.fromTo("#s09-w{i}", {{ x: {-30 if (i // 4) % 2 == 0 else 30} }}, {{ x: {30 if (i // 4) % 2 == 0 else -30}, duration: 1.6, yoyo: true, repeat: 2, ease: "sine.inOut" }}, {0.05 * i:.2f});' for i in range(12)],
    pop("#s09-n", 0.5, "back.out(2)"),
    *[pop(f"#s09-c{i}", f"{1.6 + 0.12 * i:.2f}") for i in range(12)],
    pop("#s09-z", 3.3, "back.out(2.5)")]))

# ---------- s10: usulan Saga dua kali → tetap dilarang ----------
k.add("s10", k.scene("s10", f'''<g id="s10-doc">{k.card(120, 600, 840, 620)}
  <rect x="120" y="600" width="840" height="90" rx="22" fill="{INK}"/>
  <text x="540" y="660" text-anchor="middle" font-family="Mono" font-weight="700" font-size="34" fill="#FFFFFF" letter-spacing="2">USULAN · PREFEKTUR SAGA</text>
  {fugu("s10-f", 270, 800, 0.5)}
  <text x="390" y="790" font-family="Jakarta" font-weight="800" font-size="44" fill="{INK}">Hati fugu ternak</text>
  <text x="390" y="845" font-family="Jakarta" font-weight="800" font-size="44" fill="{INK}">boleh dijual?</text></g>
{k.chip("s10-u1", 330, 960, "usulan ke-1", 330, 80, CARD, 40)}{k.xmark("s10-x1", 540, 960, 26, 12)}
{k.chip("s10-u2", 330, 1070, "usulan ke-2", 330, 80, CARD, 40)}{k.xmark("s10-x2", 540, 1070, 26, 12)}
{k.stamp("s10-st", 790, 1140, "DILARANG", 400, 130, RED, -10, 64)}''', src=True, js=[
    slide("#s10-doc", 0.05, dy=80), pop("#s10-u1", 1.0, "back.out(2)"), pop("#s10-x1", 1.5),
    pop("#s10-u2", 2.1, "back.out(2)"), pop("#s10-x2", 2.6),
    slam("#s10-st", "D * 0.62"), shake("#s10-stage", "D * 0.62 + 0.22", 6, 3)]))

k.write(sys.argv[1])
