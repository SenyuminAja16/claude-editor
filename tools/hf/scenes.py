"""Scene library + SVG macros for the shared HyperFrames build (tools/hf/build.py).

A scene in script.json either has its own hand-written `src/<id>.html` (unique middle of the episode) or a
`"type"` from this library with parameters in `"p"`. Any text value may be a plain string or {"id": .., "en": ..}.

Types: title · compare · counter · timeline · list · map · doc · outro   (globe is mounted by build.py in the root)
Colours come from the series theme (`channels/<pilar>/assets/<seri>/theme.py`, key "colors"), so the EN doodle skin
can remap them with the theme's palette map. Shapes that DrawSVG animates carry `data-norough`.
"""
import hashlib, html, json, math, pathlib, re
import icons as IC

REPO = pathlib.Path(__file__).resolve().parents[2]


class Ctx:
    def __init__(self, lang, colors, stamp_kind, assets_rel="assets", seed="", icon_set=None):
        self.lang, self.c, self.stamp_kind, self.assets = lang, colors, stamp_kind, assets_rel
        self.seed, self.icon_set, self.D = seed, icon_set, 3.0

    def icon(self, spec, x, y, size, color=None, gid=None, rot=0):
        return IC.svg(spec, x, y, size, color or self.c["ink"], self.lang, self.icon_set, gid, rot)

    def pick(self, sid, kind, n, forced=None):
        """Deterministic per-episode variant: same script → same video, different episode → different look."""
        if forced is not None:
            return int(forced) % n
        return int(hashlib.md5(f"{self.seed}:{sid}:{kind}".encode()).hexdigest(), 16) % n

    def L(self, v, default=""):
        """Resolve a per-language value."""
        if isinstance(v, dict) and ("id" in v or "en" in v):
            return v.get(self.lang, default)
        return default if v is None else v

    def E(self, v, default=""):
        return html.escape(str(self.L(v, default)))


# ---------------------------------------------------------------- macros
def stamp(cx_, sid, cx, cy, r, line1, line2, rot=-8, flag=None, kind=None):
    """Series stamp. kind: ring (Cuma di Negara Ini) · rect (Aturan Teraneh) · oval (Tempat Misterius)."""
    c = cx_.c
    ink = c.get("stamp", c["accent"])
    kind = kind or cx_.stamp_kind
    l1, l2 = html.escape(line1), html.escape(line2)
    if kind == "rect":
        w, h = r * 2.3, r * 1.15
        return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot})">
  <rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="10" fill="{c['card']}" fill-opacity="0.85" stroke="{ink}" stroke-width="{r * 0.07:.1f}"/>
  <rect x="{-w / 2 + r * 0.1:.0f}" y="{-h / 2 + r * 0.1:.0f}" width="{w - r * 0.2:.0f}" height="{h - r * 0.2:.0f}" rx="6" fill="none" stroke="{ink}" stroke-width="{r * 0.03:.1f}"/>
  <text y="{r * 0.08:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{min(max(34, r * 0.42), w * 0.84 / (0.7 * max(1, len(line1)))):.0f}" fill="{ink}" letter-spacing="2">{l1}</text>
  <text y="{r * 0.4:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{max(28, r * 0.2):.0f}" fill="{ink}">{l2}</text>
</g>'''
    if kind == "oval":
        rx, ry, n = r * 1.25, r * 0.85, 44
        pts = " ".join(f"{(rx if k % 2 == 0 else rx * 0.93) * math.cos(2 * math.pi * k / n):.1f},"
                       f"{(ry if k % 2 == 0 else ry * 0.9) * math.sin(2 * math.pi * k / n):.1f}" for k in range(n))
        return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot})">
  <polygon points="{pts}" fill="{c['card']}" fill-opacity="0.9" stroke="{ink}" stroke-width="{r * 0.05:.1f}" stroke-linejoin="round"/>
  <ellipse rx="{rx * 0.78:.0f}" ry="{ry * 0.72:.0f}" fill="none" stroke="{ink}" stroke-width="{r * 0.03:.1f}"/>
  <text y="{r * 0.06:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{min(max(30, r * 0.26), rx * 1.45 / (0.7 * max(1, len(line1)))):.0f}" fill="{ink}" letter-spacing="1">{l1}</text>
  <text y="{r * 0.38:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{max(28, r * 0.19):.0f}" fill="{ink}">{l2}</text>
</g>'''
    if kind in BADGES:
        return BADGES[kind](c, ink, sid, cx, cy, r, l1, l2, rot, len(line1))
    p = f"{sid}-arc"
    fl = (f'<image href="{cx_.assets}/flags/{flag}.svg" x="{-r * 0.32:.0f}" y="{-r * 0.33:.0f}" width="{r * 0.64:.0f}" '
          f'height="{r * 0.48:.0f}" preserveAspectRatio="none"/>') if flag else ""
    return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot})">
  <defs><path id="{p}" data-norough d="M {-r * 0.78} 0 A {r * 0.78} {r * 0.78} 0 1 1 {r * 0.78} 0"/></defs>
  <circle r="{r}" fill="{c['card']}" fill-opacity="0.9" stroke="{ink}" stroke-width="{r * 0.07:.1f}"/>
  <circle r="{r * 0.64:.1f}" fill="none" stroke="{ink}" stroke-width="{r * 0.035:.1f}"/>
  <text font-family="Jakarta" font-weight="800" font-size="{max(28, r * 0.19):.0f}" fill="{ink}" letter-spacing="2">
    <textPath href="#{p}" startOffset="50%" text-anchor="middle">{l1}</textPath></text>
  {fl}
  <text y="{r * 0.36:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{max(28, r * 0.2):.0f}" fill="{ink}">{l2}</text>
</g>'''


# ---- lencana non-stempel (pilar selain Dunia & Negara; stempel = milik Dunia & Negara) ----
def _fs(base, width, n):
    return min(base, width / (0.82 * max(1, n)))  # 0.82: aman untuk font lebar (Alfa Slab, Lilita)


def _b_ticket(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # tiket/nota dengan lubang plong (Asal-Usul Merek)
    w, h = r * 2.4, r * 1.1
    holes = "".join(f'<circle cx="{-w / 2 + r * 0.32 + k * r * 0.34:.0f}" cy="{-h / 2 + r * 0.2:.0f}" r="{r * 0.07:.1f}" fill="{ink}"/>' for k in range(5))
    return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot * 0.4:.1f})">
  <path d="M{-w / 2} {-h / 2} H{w / 2} V{-r * 0.16} A{r * 0.16} {r * 0.16} 0 0 0 {w / 2} {r * 0.16} V{h / 2} H{-w / 2} V{r * 0.16} A{r * 0.16} {r * 0.16} 0 0 0 {-w / 2} {-r * 0.16} Z" fill="{c['card']}" stroke="{ink}" stroke-width="{r * 0.05:.1f}"/>
  <line x1="{w * 0.22:.0f}" y1="{-h / 2 + 10:.0f}" x2="{w * 0.22:.0f}" y2="{h / 2 - 10:.0f}" stroke="{ink}" stroke-width="3" stroke-dasharray="10 8"/>
  {holes}
  <text x="{-w * 0.12:.0f}" y="{r * 0.14:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.4, w * 0.62, n):.0f}" fill="{ink}" letter-spacing="2">{l1}</text>
  <text x="{w * 0.36:.0f}" y="{r * 0.12:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.2:.0f}" fill="{ink}" transform="rotate(-90 {w * 0.36:.0f} 0)">{l2}</text>
</g>'''


def _b_tab(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # tab map arsip (Sejarah Jarang Diceritakan)
    w, h = r * 2.5, r * 1.2
    return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot * 0.3:.1f})">
  <path d="M{-w / 2} {-h / 2 + r * 0.3} H{-w * 0.1} L{-w * 0.02} {-h / 2} H{w * 0.4} L{w * 0.48} {-h / 2 + r * 0.3} H{w / 2} V{h / 2} H{-w / 2} Z" fill="{c['card']}" stroke="{ink}" stroke-width="{r * 0.05:.1f}" stroke-linejoin="round"/>
  <rect x="{-w / 2 + r * 0.18:.0f}" y="{-r * 0.12:.0f}" width="{w - r * 0.36:.0f}" height="{r * 0.5:.0f}" fill="{ink}"/>
  <text y="{r * 0.25:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.34, w * 0.8, n):.0f}" fill="{c['card']}" letter-spacing="3">{l1}</text>
  <text x="{w * 0.19:.0f}" y="{-h / 2 + r * 0.22:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.18:.0f}" fill="{ink}">{l2}</text>
</g>'''


def _b_lens(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # kaca pembesar / reticle (Tubuhmu Ternyata)
    br = "".join(f'<path d="M{sx * r * 0.95:.0f} {sy * r * 0.55:.0f} V{sy * r * 0.95:.0f} H{sx * r * 0.55:.0f}" fill="none" stroke="{ink}" stroke-width="{r * 0.06:.1f}" stroke-linecap="round"/>' for sx in (-1, 1) for sy in (-1, 1))
    return f'''<g id="{sid}" transform="translate({cx} {cy})">
  <circle r="{r * 0.8:.0f}" fill="{c['card']}" fill-opacity="0.92" stroke="{ink}" stroke-width="{r * 0.06:.1f}"/>{br}
  <text y="{r * 0.02:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.3, r * 1.4, n):.0f}" fill="{ink}" letter-spacing="1">{l1}</text>
  <text y="{r * 0.34:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.18:.0f}" fill="{ink}">{l2}</text>
</g>'''


def _b_verdict(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # kartu vonis (Mitos atau Fakta)
    w, h = r * 2.2, r * 1.3
    return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot * 0.3:.1f})">
  <rect x="{-w / 2 + 10:.0f}" y="{-h / 2 + 12:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r * 0.18:.0f}" fill="{ink}"/>
  <rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{r * 0.18:.0f}" fill="{c['card']}" stroke="{ink}" stroke-width="{r * 0.05:.1f}"/>
  <text y="{r * 0.1:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.46, w * 0.84, n):.0f}" fill="{ink}" letter-spacing="2">{l1}</text>
  <text y="{r * 0.44:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.18:.0f}" fill="{ink}">{l2}</text>
</g>'''


def _b_calendar(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # sobekan kalender / log hari (Kisah Nyata)
    w, h = r * 1.9, r * 1.7
    zz = " ".join(f"{-w / 2 + k * w / 12:.0f},{h / 2 + (8 if k % 2 else 0)}" for k in range(13))
    return f'''<g id="{sid}" transform="translate({cx} {cy}) rotate({rot * 0.4:.1f})">
  <polygon points="{-w / 2},{-h / 2} {w / 2},{-h / 2} {zz.split()[-1]} {' '.join(reversed(zz.split()))}" fill="{c['card']}" stroke="{ink}" stroke-width="{r * 0.045:.1f}" stroke-linejoin="round"/>
  <rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{r * 0.42:.0f}" fill="{ink}"/>
  <text y="{-h / 2 + r * 0.3:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.2:.0f}" fill="{c['card']}" letter-spacing="2">{l2}</text>
  <text y="{r * 0.42:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.5, w * 0.86, n):.0f}" fill="{ink}">{l1}</text>
</g>'''


def _b_cartouche(c, ink, sid, cx, cy, r, l1, l2, rot, n):  # kartus/plakat (Kronika, Kisah Islami)
    w, h = r * 2.5, r * 1.0
    return f'''<g id="{sid}" transform="translate({cx} {cy})">
  <path d="M{-w / 2 + r * 0.25} {-h / 2} H{w / 2 - r * 0.25} Q{w / 2} {-h / 2} {w / 2} {-h / 2 + r * 0.25} V{h / 2 - r * 0.25} Q{w / 2} {h / 2} {w / 2 - r * 0.25} {h / 2} H{-w / 2 + r * 0.25} Q{-w / 2} {h / 2} {-w / 2} {h / 2 - r * 0.25} V{-h / 2 + r * 0.25} Q{-w / 2} {-h / 2} {-w / 2 + r * 0.25} {-h / 2} Z" fill="{c['card']}" stroke="{ink}" stroke-width="{r * 0.04:.1f}"/>
  <rect x="{-w / 2 + r * 0.12:.0f}" y="{-h / 2 + r * 0.12:.0f}" width="{w - r * 0.24:.0f}" height="{h - r * 0.24:.0f}" rx="{r * 0.15:.0f}" fill="none" stroke="{ink}" stroke-width="{r * 0.02:.1f}"/>
  <text y="{r * 0.05:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{_fs(r * 0.32, w * 0.8, n):.0f}" fill="{ink}" letter-spacing="2">{l1}</text>
  <text y="{r * 0.32:.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="{r * 0.16:.0f}" fill="{ink}">{l2}</text>
</g>'''


BADGES = {"ticket": _b_ticket, "tab": _b_tab, "lens": _b_lens, "verdict": _b_verdict, "calendar": _b_calendar, "cartouche": _b_cartouche}
STAMPS = ("ring", "rect", "oval")


def badge_in(cx_, sel, at, shake_sel=None, kind=None):
    """Animasi masuk lencana: stempel = dihentak + getar; lencana lain = muncul lembut/memantul tanpa bunyi stempel."""
    if (kind or cx_.stamp_kind) in STAMPS:
        js = f'      tl.fromTo("{sel}", {{ opacity: 0, scale: 2.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, {at});'
        if shake_sel:
            js += f'\n      tl.fromTo("{shake_sel}", {{ x: 0 }}, {{ x: 6, duration: 0.05, yoyo: true, repeat: 3 }}, {at} + 0.22);'
        return js
    # hanya opacity + scale: <g> lencana memegang posisinya di atribut transform (jangan animasikan x/y/rotation)
    return f'      tl.fromTo("{sel}", {{ opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(1.7)" }}, {at});'


def flag(cx_, iso2, x, y, w, rot=0):
    h = w * 0.75
    c = cx_.c
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2 - 6:.0f}" y="{-h / 2 - 6:.0f}" width="{w + 12:.0f}" '
            f'height="{h + 12:.0f}" rx="10" fill="{c["card"]}" stroke="{c["ink"]}" stroke-width="5"/>'
            f'<image href="{cx_.assets}/flags/{iso2}.svg" x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" '
            f'preserveAspectRatio="none"/></g>')


def mark(cx_, kind, size=1.0):
    c = cx_.c
    if kind == "ok":
        return (f'<path d="M-24 0 L-6 18 L26 -18" transform="scale({size})" fill="none" stroke="{c["good"]}" stroke-width="12" '
                f'stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "x":
        return (f'<path d="M-20 -20 L20 20 M20 -20 L-20 20" transform="scale({size})" fill="none" stroke="{c["bad"]}" '
                f'stroke-width="12" stroke-linecap="round"/>')
    if kind == "dot":
        return f'<circle r="{12 * size:.0f}" fill="{c["accent"]}"/>'
    return ""


# ---------------------------------------------------------------- scene wrapper
ENTER = [""]
ENTERS = [
    "",
    'tl.fromTo("#{sid}-stage", {{ x: 90, opacity: 0 }}, {{ x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0);',
    'tl.fromTo("#{sid}-stage", {{ scale: 0.92, opacity: 0, transformOrigin: "50% 45%" }}, {{ scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.6)" }}, 0);',
    'tl.fromTo("#{sid}-stage", {{ y: 80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "power3.out" }}, 0);',
]


def wrap(sid, css, svg, divs, js, title=""):
    ttl = f'<div class="ttl" id="{sid}-t">{title}</div>' if title else ""
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .stage {{ position: absolute; inset: 0; }}
    .art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    .ttl {{ position: absolute; left: 80px; right: 140px; top: 316px; font: 800 78px/1.05 var(--font); color: var(--title); letter-spacing: -0.02em; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div class="stage" id="{sid}-stage">
      <svg class="art" viewBox="0 0 1080 1920">
{svg}
      </svg>
      {divs}
      {ttl}
    </div>
  </div>
  <script>
    (() => {{
      const D = {{{{D}}}};
      const tl = gsap.timeline({{ paused: true }});
      {ENTER[0].format(sid=sid)}
{js}
      {"" if not title else f'tl.fromTo("#{sid}-t", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }}, 0.05);'}
      tl.to("#{sid}-stage", {{ opacity: 0, duration: 0.25, ease: "power2.in" }}, D - 0.25);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>'''


# ---------------------------------------------------------------- types
def t_title(cx, sid, p, T):
    c = cx.c
    sub = cx.E(p.get("sub"))
    fl = flag(cx, p["flag"], 540, 620, 220, -4) if p.get("flag") else ""
    svg = f'''        <g id="{sid}-fl">{fl}</g>
'''
    css = f'''    .big {{ position: absolute; left: 80px; right: 140px; top: 760px; text-align: center; font: 800 100px/1.08 var(--font); color: var(--title); letter-spacing: -0.02em; }}
    .big span {{ background-image: linear-gradient(transparent {c.get('title_hl', 58)}%, {c['hi']} {c.get('title_hl', 58)}%, {c['hi']} 94%, transparent 94%); background-repeat: no-repeat;
      background-size: 0% 100%; -webkit-box-decoration-break: clone; box-decoration-break: clone; padding: 0 6px; }}
    .sub {{ position: absolute; left: 80px; right: 140px; top: 1150px; text-align: center; font: 700 46px/1.2 var(--font); color: var(--title); opacity: 0.8; }}'''
    divs = f'<div class="big" id="{sid}-big"><span id="{sid}-hl">{T}</span></div><div class="sub" id="{sid}-sub">{sub}</div>'
    js = f'''      tl.fromTo("#{sid}-fl", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }}, 0.05);
      tl.fromTo("#{sid}-big", {{ opacity: 0, scale: 0.85 }}, {{ opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2)" }}, 0.15);
      tl.fromTo("#{sid}-hl", {{ backgroundSize: "0% 100%" }}, {{ backgroundSize: "100% 100%", duration: 0.5, ease: "power2.out" }}, 0.5);
      tl.fromTo("#{sid}-sub", {{ opacity: 0, y: 20 }}, {{ opacity: 0.8, y: 0, duration: 0.35 }}, 0.8);'''
    return wrap(sid, css, svg, divs, js)


def t_compare(cx, sid, p, T):
    c = cx.c
    svg, divs, js = [], [], []
    for k, side in enumerate(("left", "right")):
        s = p[side]
        x0 = 80 if k == 0 else 560
        hi = s.get("hi")
        svg.append(f'''        <g id="{sid}-c{k}"><rect x="{x0}" y="560" width="380" height="520" rx="26" fill="{c['hi'] if hi else c['card']}" stroke="{c['ink']}" stroke-width="6"/>
          <rect x="{x0 + 40}" y="536" width="300" height="56" rx="28" fill="{c['ink']}"/>
          <g class="mk" transform="translate({x0 + 190} 990)">{mark(cx, s.get("mark", ""), 1.6)}</g></g>''')
        val = str(cx.L(s.get("value")))
        if s.get("icon"):
            svg.append(f'        <g id="{sid}-ic{k}">{cx.icon(s["icon"], x0 + 190, 690, 120)}</g>')
            js.append(f'      tl.fromTo("#{sid}-ic{k}", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.35, ease: "back.out(2.5)" }}, {0.4 + k * max(0.6, float(p.get("gap", 0.9))):.2f});')
        fs = max(40, min(64, int(330 / (0.72 * max([len(w) for w in val.split()] or [1])))))
        divs.append(f'<div class="lab" id="{sid}-l{k}" style="left:{x0 + 40}px">{cx.E(s.get("label"))}</div>'
                    f'<div class="val" id="{sid}-v{k}" style="left:{x0 + 20}px;font-size:{fs}px{";top:760px;height:190px" if s.get("icon") else ""}">{html.escape(val)}</div>')
        t0 = 0.25 + k * max(0.6, float(p.get("gap", 0.9)))
        js.append(f'''      tl.fromTo("#{sid}-c{k}", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "back.out(1.8)" }}, {t0});
      tl.fromTo(["#{sid}-l{k}", "#{sid}-v{k}"], {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, stagger: 0.08 }}, {t0 + 0.15});
      tl.fromTo("#{sid}-c{k} .mk", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {t0 + 0.5});''')
    if p.get("vs", True):
        svg.append(f'''        <g id="{sid}-vs" transform="translate(520 820)"><circle r="54" fill="{c['accent']}" stroke="{c['ink']}" stroke-width="6"/>
          <text y="17" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="46" fill="#FFFFFF">VS</text></g>''')
        js.append(f'      tl.fromTo("#{sid}-vs", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, 0.55);')
    css = f'''    .lab {{ position: absolute; top: 540px; width: 300px; height: 56px; display: flex; align-items: center; justify-content: center; font: 800 32px/1 var(--font); color: #FFFFFF; letter-spacing: 0.04em; }}
    .val {{ position: absolute; top: 640px; width: 340px; height: 300px; display: flex; align-items: center; justify-content: center; text-align: center; font: 800 64px/1.05 var(--font); color: var(--card-ink); }}'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def t_counter(cx, sid, p, T):
    c = cx.c
    sep = "." if cx.lang == "id" else ","
    to, fr, dec = float(p["to"]), float(p.get("from", 0)), int(p.get("decimals", 0))
    dsep = "," if cx.lang == "id" else "."
    R = 330
    circ = 2 * math.pi * R
    svg = f'''        <circle cx="540" cy="830" r="{R}" fill="{c['card']}" stroke="{c['ink']}" stroke-width="6"/>
        <circle id="{sid}-ring" data-norough cx="540" cy="830" r="{R - 34}" fill="none" stroke="{c['hi']}" stroke-width="34" stroke-linecap="round" transform="rotate(-90 540 830)"/>'''
    css = f'''    .num {{ position: absolute; left: 160px; width: 760px; top: 700px; text-align: center; font: 800 {int(p.get("size", 150))}px/1 var(--font); color: var(--card-ink); letter-spacing: -0.03em; font-variant-numeric: tabular-nums; }}
    .unit {{ position: absolute; left: 240px; width: 600px; top: 880px; text-align: center; font: 700 44px/1.15 var(--font); color: var(--card-ink); opacity: 0.85; }}'''
    divs = (f'<div class="num" id="{sid}-n">{cx.E(p.get("prefix"))}0{cx.E(p.get("suffix"))}</div>'
            f'<div class="unit" id="{sid}-u">{cx.E(p.get("unit"))}</div>')
    js = f'''      const el = document.querySelector("#{sid}-n"), pre = {json.dumps(cx.L(p.get("prefix")))}, suf = {json.dumps(cx.L(p.get("suffix")))};
      const fmt = v => {{ const [i, f] = v.toFixed({dec}).split("."); return i.replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, "{sep}") + (f ? "{dsep}" + f : ""); }};
      const o = {{ v: {fr} }};
      tl.fromTo("#{sid}-ring", {{ drawSVG: "0%" }}, {{ drawSVG: "100%", duration: Math.min(2.2, D * 0.5), ease: "power2.out" }}, 0.2);
      tl.fromTo(o, {{ v: {fr} }}, {{ v: {to}, duration: Math.min(2.2, D * 0.5), ease: "power2.out", onUpdate: () => {{ el.textContent = pre + fmt(o.v) + suf; }} }}, 0.2);
      tl.fromTo("#{sid}-u", {{ opacity: 0, y: 20 }}, {{ opacity: 0.85, y: 0, duration: 0.35 }}, 0.6);
      tl.fromTo("#{sid}-n", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.15, yoyo: true, repeat: 1, ease: "sine.inOut" }}, 0.2 + Math.min(2.2, D * 0.5));'''
    return wrap(sid, css, svg, divs, js, T)


def t_timeline(cx, sid, p, T):
    c = cx.c
    nodes = p["nodes"]
    n = len(nodes)
    x0, x1 = 185, 870
    xs = [x0 + (x1 - x0) * i / max(1, n - 1) for i in range(n)]
    svg = [f'''        <rect x="70" y="560" width="900" height="460" rx="24" fill="{c['card']}" stroke="{c['ink']}" stroke-width="5"/>
        <line id="{sid}-line" data-norough x1="{x0 - 20}" y1="840" x2="{x1 + 20}" y2="840" stroke="{c['ink']}" stroke-width="8" stroke-linecap="round"/>''']
    divs, js = [], [f'      tl.fromTo("#{sid}-line", {{ drawSVG: "0%" }}, {{ drawSVG: "100%", duration: D * 0.55, ease: "power1.inOut" }}, 0.1);']
    for i, (nd, x) in enumerate(zip(nodes, xs)):
        svg.append(f'''        <g id="{sid}-n{i}"><circle cx="{x:.0f}" cy="840" r="20" fill="{c['hi'] if nd.get("hi") else c['paper']}" stroke="{c['ink']}" stroke-width="6"/>
          <text x="{x:.0f}" y="930" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{40 if n > 4 else 48}" fill="{c['card_ink']}">{cx.E(nd.get("label"))}</text>
          <g class="mk" transform="translate({x:.0f} 720)">{mark(cx, nd.get("mark", ""), 1.2)}</g></g>''')
        if nd.get("note"):
            divs.append(f'<div class="note" id="{sid}-o{i}" style="left:{x - 95:.0f}px">{cx.E(nd["note"])}</div>')
        at = 0.15 + (cx.D * 0.55) * i / max(1, n - 1)
        js.append(f'''      tl.fromTo("#{sid}-n{i}", {{ opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }}, {at:.2f});
      tl.fromTo("#{sid}-n{i} .mk", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)" }}, {at + 0.25:.2f});''')
        if nd.get("note"):
            js.append(f'      tl.fromTo("#{sid}-o{i}", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, {at + 0.2:.2f});')
    css = '    .note { position: absolute; top: 950px; width: 190px; text-align: center; font: 700 30px/1.1 var(--font); color: var(--card-ink); opacity: 0.8; }'
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def t_list(cx, sid, p, T):
    c = cx.c
    items = p["items"][:5]
    rh = 150
    y0 = 560
    svg = [f'        <rect x="70" y="{y0 - 20}" width="890" height="{len(items) * rh + 40}" rx="24" fill="{c["card"]}" stroke="{c["ink"]}" stroke-width="5"/>']
    divs, js = [], []
    span = max(0.5, (cx.D * 0.7) / max(1, len(items)))
    for i, it in enumerate(items):
        y = y0 + i * rh
        svg.append(f'''        <g id="{sid}-r{i}"><line x1="110" y1="{y + rh}" x2="920" y2="{y + rh}" stroke="{c['muted']}" stroke-width="3" opacity="{0 if i == len(items) - 1 else 0.6}"/>
          <g class="mk" transform="translate(160 {y + rh / 2:.0f})">{('<circle r="40" fill="' + c['paper'] + '" stroke="' + c['ink'] + '" stroke-width="5"/>' + mark(cx, it.get("mark", "dot"), 0.9)) if not it.get("icon") else cx.icon(it["icon"], 0, 0, 92)}</g></g>''')
        divs.append(f'<div class="item" id="{sid}-i{i}" style="top:{y}px;height:{rh}px">{cx.E(it.get("text"))}</div>')
        at = 0.25 + i * span
        js.append(f'''      tl.fromTo(["#{sid}-r{i}", "#{sid}-i{i}"], {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {at:.2f});
      tl.fromTo("#{sid}-r{i} .mk", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {at + 0.1:.2f});''')
    css = '    .item { position: absolute; left: 230px; width: 690px; display: flex; align-items: center; font: 800 52px/1.08 var(--font); color: var(--card-ink); }'
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


# --- map: flat country map from Natural Earth (world-atlas countries-50m TopoJSON)
_TOPO = None


def _topo():
    global _TOPO
    if _TOPO is None:
        t = json.loads((REPO / "library/hf-base/assets/data/countries-50m.json").read_text())
        sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
        arcs = []
        for arc in t["arcs"]:
            x = y = 0; pts = []
            for dx, dy in arc:
                x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
            arcs.append(pts)
        geoms = t["objects"]["countries"]["geometries"]
        _TOPO = (arcs, geoms)
    return _TOPO


def _rings(g, arcs):
    def ring(ix):
        out = []
        for i in ix:
            pts = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(pts if not out else pts[1:])
        return out
    polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]] if g["type"] == "Polygon" else []
    return [ring(r) for poly in polys for r in poly]


def iso_numeric(code):
    code = str(code)
    if code.isdigit():
        return code.zfill(3)
    cs = json.loads((REPO / "library/flags/countries.json").read_text())
    rows = cs if isinstance(cs, list) else list(cs.values())
    for r in rows:
        if str(r.get("alpha2", "")).lower() == code.lower() or str(r.get("alpha3", "")).lower() == code.lower():
            return str(r["numeric"]).zfill(3)
    raise SystemExit(f"map: unknown country {code}")


def t_map(cx, sid, p, T):
    c = cx.c
    arcs, geoms = _topo()
    focus = iso_numeric(p["iso"])
    target = [g for g in geoms if str(g.get("id")).zfill(3) == focus]
    if not target:
        raise SystemExit(f"map: {p['iso']} not in countries-50m")
    rings = _rings(target[0], arcs)
    if p.get("bbox"):
        lo0, la0, lo1, la1 = p["bbox"]
    else:  # bbox of the largest rings (ignore tiny far islands unless asked)
        big = sorted(rings, key=len, reverse=True)[: p.get("rings", 3)]
        lo0 = min(x for r in big for x, _ in r); lo1 = max(x for r in big for x, _ in r)
        la0 = min(y for r in big for _, y in r); la1 = max(y for r in big for _, y in r)
    padx, pady = (lo1 - lo0) * 0.12 + 0.5, (la1 - la0) * 0.12 + 0.5
    lo0, lo1, la0, la1 = lo0 - padx, lo1 + padx, la0 - pady, la1 + pady
    k = math.cos(math.radians((la0 + la1) / 2))
    BX, BY, BW, BH = 90, 540, 860, 620
    s = min(BW / ((lo1 - lo0) * k), BH / (la1 - la0))
    ox = BX + (BW - (lo1 - lo0) * k * s) / 2
    oy = BY + (BH - (la1 - la0) * s) / 2
    P = lambda lon, lat: (ox + (lon - lo0) * k * s, oy + (la1 - lat) * s)

    def d_of(rs):
        out = []
        for r in rs:
            if not any(lo0 - 10 < x < lo1 + 10 and la0 - 10 < y < la1 + 10 for x, y in r):
                continue
            pts, last = [], None
            for x, y in r:
                q = P(x, y); q = (round(q[0]), round(q[1]))
                if q != last:
                    pts.append(q); last = q
            if len(pts) > 2:
                out.append("M" + " L".join(f"{a} {b}" for a, b in pts) + " Z")
        return "".join(out)

    others = "".join(d_of(_rings(g, arcs)) for g in geoms if str(g.get("id")).zfill(3) != focus)
    svg = [f'''        <defs><clipPath id="{sid}-clip"><rect x="{BX - 20}" y="{BY - 20}" width="{BW + 40}" height="{BH + 40}" rx="26"/></clipPath></defs>
        <rect x="{BX - 20}" y="{BY - 20}" width="{BW + 40}" height="{BH + 40}" rx="26" fill="{c['sea']}" stroke="{c['ink']}" stroke-width="6"/>
        <g clip-path="url(#{sid}-clip)"><path data-norough d="{others}" fill="{c['land']}" stroke="{c['sea']}" stroke-width="2"/>
        <path id="{sid}-focus" data-norough d="{d_of(rings)}" fill="{c['focus']}" stroke="{c['ink']}" stroke-width="3" stroke-linejoin="round"/></g>''']
    divs, js = [], [f'      tl.fromTo("#{sid}-focus", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: "power2.out" }}, 0.3);']
    for i, pin in enumerate(p.get("pins", [])):
        x, y = P(pin["lon"], pin["lat"])
        svg.append(f'''        <g transform="translate({x:.0f} {y:.0f})"><g id="{sid}-p{i}"><path d="M0 0 C -26 -34 -30 -52 -30 -62 A 30 30 0 1 1 30 -62 C 30 -52 26 -34 0 0 Z" fill="{c['accent']}" stroke="{c['ink']}" stroke-width="5"/>
          <circle cy="-62" r="11" fill="#FFFFFF"/></g></g>''')
        if pin.get("label"):
            lx = min(max(x - 170, 90), 600)
            ly = y + 18 if y < BY + BH - 90 else y - 150
            divs.append(f'<div class="pin" id="{sid}-pl{i}" style="left:{lx:.0f}px;top:{ly:.0f}px">{cx.E(pin["label"])}</div>')
        at = 0.8 + i * 0.5
        js.append(f'      tl.fromTo("#{sid}-p{i}", {{ y: -80, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "bounce.out" }}, {at});')
        if pin.get("label"):
            js.append(f'      tl.fromTo("#{sid}-pl{i}", {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {at + 0.3});')
    css = f'''    .pin {{ position: absolute; width: 340px; text-align: center; font: 800 38px/1.1 var(--font); color: var(--card-ink);
      background: {c['card']}; border: 4px solid {c['ink']}; border-radius: 16px; padding: 8px 10px; }}'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def t_doc(cx, sid, p, T, stamp_txt=("", "")):
    c = cx.c
    lines = cx.L(p.get("lines"), [])
    hl = p.get("hl", -1)
    head = cx.E(p.get("head"))
    svg = [f'''        <g id="{sid}-paper"><rect x="110" y="540" width="840" height="620" rx="12" fill="{c['card']}" stroke="{c['ink']}" stroke-width="5" transform="rotate(-1.5 530 850)"/>
        <rect x="140" y="600" width="780" height="8" fill="{c['ink']}" opacity="0.8"/></g>''']
    if 0 <= hl < len(lines):
        svg.append(f'        <rect id="{sid}-hl" x="150" y="{690 + hl * 92}" width="760" height="70" rx="8" fill="{c["hi"]}" opacity="0.85"/>')
    st = stamp(cx, f"{sid}-st", 700, 1070, 120, cx.L(p.get("stamp"), stamp_txt[0]) or stamp_txt[0], stamp_txt[1], -12, kind=p.get("stamp_kind"))
    svg.append(f"        {st}")
    divs = [f'<div class="head" id="{sid}-h">{head}</div>']
    divs += [f'<div class="ln" id="{sid}-ln{i}" style="top:{692 + i * 92}px">{html.escape(t)}</div>' for i, t in enumerate(lines)]
    js = [f'      tl.fromTo("#{sid}-paper", {{ y: 120, opacity: 0, rotation: 4, transformOrigin: "50% 50%" }}, {{ y: 0, opacity: 1, rotation: 0, duration: 0.45, ease: "power4.out" }}, 0.05);',
          f'      tl.fromTo("#{sid}-h", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0.35);',
          f'      tl.fromTo("[id^={sid}-ln]", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25, stagger: 0.15 }}, 0.5);']
    t_hl = 0.6 + len(lines) * 0.15
    if 0 <= hl < len(lines):
        js.append(f'      tl.fromTo("#{sid}-hl", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.45, ease: "power2.inOut" }}, {t_hl:.2f});')
    t_st = float(p.get("stamp_at", 0)) or max(t_hl + 0.8, cx.D * 0.6)
    js.append(badge_in(cx, f"#{sid}-st", f"{t_st:.2f}", f"#{sid}-paper", kind=p.get("stamp_kind")))
    css = f'''    .head {{ position: absolute; left: 150px; top: 560px; font: 700 34px/1 var(--mono); color: var(--card-ink); letter-spacing: 0.08em; }}
    .ln {{ position: absolute; left: 165px; width: 740px; height: 70px; display: flex; align-items: center; font: 700 44px/1.1 var(--font); color: var(--card-ink); }}'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def t_outro(cx, sid, p, T, stamp_txt=("", ""), iso2=None):
    if (getattr(cx, "outro", None) or ("passport" if cx.stamp_kind in STAMPS else "shelf")) == "shelf":
        return t_outro_shelf(cx, sid, p, T, stamp_txt)
    c = cx.c
    slots = []
    for i, (x, y) in enumerate([(462, 690), (462, 890), (660, 690), (870, 690), (660, 890), (870, 890)]):
        slots.append(f'<g class="slot" transform="translate({x} {y})"><circle r="66" fill="none" stroke="{c["muted"]}" stroke-width="5" '
                     f'stroke-dasharray="14 10"/><text y="22" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" '
                     f'fill="{c["muted_text"]}">?</text></g>')
    st = stamp(cx, f"{sid}-st", 250, 790, 135, stamp_txt[0], stamp_txt[1], -10, flag=iso2)
    svg = f'''        <g id="{sid}-book">
          <rect x="70" y="530" width="880" height="520" rx="26" fill="{c['ink']}"/>
          <rect x="90" y="548" width="416" height="484" rx="14" fill="{c['card']}"/>
          <rect x="514" y="548" width="416" height="484" rx="14" fill="{c['card']}"/>
          <line x1="510" y1="548" x2="510" y2="1032" stroke="{c['ink']}" stroke-width="6"/>
        </g>
        {" ".join(slots)}
        {st}'''
    js = f'''      tl.fromTo("#{sid}-book", {{ y: 60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }}, 0);
      tl.fromTo(".slot", {{ opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)", stagger: 0.08 }}, 0.3);
      tl.fromTo("#{sid}-st", {{ opacity: 0, scale: 2.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, Math.min(1.6, D * 0.35));
      tl.fromTo("#{sid}-book", {{ x: 0 }}, {{ x: 6, duration: 0.05, yoyo: true, repeat: 3 }}, Math.min(1.6, D * 0.35) + 0.22);
      tl.to(".slot text", {{ scale: 1.25, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 3, stagger: 0.1, ease: "sine.inOut" }}, Math.min(2.3, D * 0.5));'''
    return wrap(sid, "", svg, "", js, T)


def t_outro_shelf(cx, sid, p, T, stamp_txt=("", "")):
    """Penutup non-paspor: rak/deret kartu episode seri dengan slot "?" (episode berikutnya) + lencana seri."""
    c = cx.c
    cards = []
    for i in range(5):
        x = 150 + i * 195
        y = 700 + (i % 2) * 26  # kartu 580–846: di bawah judul (top 316)
        cards.append(f'<g transform="translate({x} {y}) rotate({(-3, 2, -1, 3, -2)[i]})"><g class="slot"><rect x="-80" y="-120" width="160" height="240" rx="18" '
                     f'fill="{c["card"] if i == 0 else "none"}" stroke="{c["ink"] if i == 0 else c["muted"]}" stroke-width="5" '
                     f'{"" if i == 0 else 'stroke-dasharray="14 10"'}/><text y="22" text-anchor="middle" font-family="Jakarta" font-weight="800" '
                     f'font-size="{48 if i == 0 else 64}" fill="{c["card_ink"] if i == 0 else c["muted_text"]}">{"✓" if i == 0 else "?"}</text></g></g>')
    # lencana 880–1070: di atas pita caption (build.py, top 1090) agar CTA terbaca
    st = stamp(cx, f"{sid}-st", 540, 975, 100, stamp_txt[0], stamp_txt[1], -4)
    svg = f'''        <g id="{sid}-row">{"".join(cards)}</g>
        {st}'''
    js = "\n".join([
        f'      tl.fromTo(".slot", {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(1.6)", stagger: 0.09 }}, 0.1);',
        badge_in(cx, f"#{sid}-st", "Math.min(1.4, D * 0.3)", f"#{sid}-row"),
        f'      tl.to(".slot text", {{ scale: 1.2, transformOrigin: "50% 50%", duration: 0.25, yoyo: true, repeat: 3, stagger: 0.1, ease: "sine.inOut" }}, Math.min(2.2, D * 0.5));'])
    return wrap(sid, "", svg, "", js, T)


BASE = {"title": t_title, "compare": t_compare, "counter": t_counter, "timeline": t_timeline, "list": t_list,
         "map": t_map, "doc": t_doc, "outro": t_outro}


# ---------------------------------------------------------------- layout variants (anti-template)
def v_title_side(cx, sid, p, T):
    """Judul rata kiri + ikon/bendera besar di lingkaran kanan bawah."""
    c = cx.c
    ic = p.get("icon")
    art = cx.icon(ic, 700, 1030, 260) if ic else (flag(cx, p["flag"], 700, 1030, 260, 6) if p.get("flag") else "")
    svg = f'''        <circle id="{sid}-blob" cx="700" cy="1030" r="210" fill="{c['hi']}" opacity="0.9"/>
        <g id="{sid}-art">{art}</g>'''
    css = f'''    .big {{ position: absolute; left: 80px; width: 760px; top: 470px; text-align: left; font: 800 96px/1.04 var(--font); color: var(--title); letter-spacing: -0.02em; }}
    .sub {{ position: absolute; left: 80px; width: 520px; top: 1280px; font: 700 44px/1.2 var(--font); color: var(--title); opacity: 0.85; }}'''
    divs = f'<div class="big" id="{sid}-big">{T}</div><div class="sub" id="{sid}-sub">{cx.E(p.get("sub"))}</div>'
    js = f'''      tl.fromTo("#{sid}-big", {{ opacity: 0, x: -60 }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, 0.05);
      tl.fromTo("#{sid}-blob", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.45, ease: "back.out(1.8)" }}, 0.25);
      tl.fromTo("#{sid}-art", {{ scale: 0, rotation: -25, transformOrigin: "50% 50%" }}, {{ scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2.2)" }}, 0.4);
      tl.to("#{sid}-art", {{ y: -14, duration: 0.6, yoyo: true, repeat: 3, ease: "sine.inOut" }}, 1.0);
      tl.fromTo("#{sid}-sub", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.35 }}, 0.8);'''
    return wrap(sid, css, svg, divs, js)


def v_title_card(cx, sid, p, T):
    """Kartu kertas miring di tengah, ikon menempel di atas seperti stiker."""
    c = cx.c
    ic = p.get("icon")
    art = cx.icon(ic, 540, 610, 190, rot=-8) if ic else (flag(cx, p["flag"], 540, 610, 200, -8) if p.get("flag") else "")
    svg = f'''        <g id="{sid}-card"><rect x="110" y="640" width="820" height="520" rx="18" fill="{c['card']}" stroke="{c['ink']}" stroke-width="6" transform="rotate(2 520 900)"/>
        <rect x="420" y="622" width="220" height="44" fill="{c.get('washi', c['hi'])}" opacity="0.85" transform="rotate(-5 530 644)"/></g>
        <g id="{sid}-art">{art}</g>'''
    css = f'''    .big {{ position: absolute; left: 150px; width: 740px; top: 760px; height: 300px; display: flex; align-items: center; justify-content: center;
      text-align: center; font: 800 86px/1.05 var(--font); color: var(--card-ink); letter-spacing: -0.02em; transform: rotate(2deg); }}
    .sub {{ position: absolute; left: 150px; width: 740px; top: 1200px; text-align: center; font: 700 44px/1.2 var(--font); color: var(--title); opacity: 0.85; }}'''
    divs = f'<div class="big" id="{sid}-big">{T}</div><div class="sub" id="{sid}-sub">{cx.E(p.get("sub"))}</div>'
    js = f'''      tl.fromTo("#{sid}-card", {{ y: 400, rotation: 8, transformOrigin: "50% 50%" }}, {{ y: 0, rotation: 0, duration: 0.5, ease: "power4.out" }}, 0.05);
      tl.fromTo("#{sid}-big", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3 }}, 0.35);
      tl.fromTo("#{sid}-art", {{ scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.25, ease: "power4.in" }}, 0.6);
      tl.fromTo("#{sid}-sub", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.35 }}, 0.9);'''
    return wrap(sid, css, svg, divs, js)


def v_compare_stack(cx, sid, p, T):
    """Dua kartu bertumpuk (atas/bawah) dengan ikon di kiri, tanda di kanan."""
    c = cx.c
    svg, divs, js = [], [], []
    for k, side in enumerate(("left", "right")):
        s = p[side]
        y0 = 530 if k == 0 else 850
        svg.append(f'''        <g id="{sid}-c{k}"><rect x="80" y="{y0}" width="860" height="280" rx="26" fill="{c['hi'] if s.get('hi') else c['card']}" stroke="{c['ink']}" stroke-width="6"/>
          <g class="ic">{cx.icon(s["icon"], 200, y0 + 140, 150) if s.get("icon") else ""}</g>
          <g class="mk" transform="translate(860 {y0 + 140})">{mark(cx, s.get("mark", ""), 1.6)}</g></g>''')
        left = 300 if s.get("icon") else 120
        divs.append(f'<div class="lab" id="{sid}-l{k}" style="left:{left}px;top:{y0 + 30}px">{cx.E(s.get("label"))}</div>'
                    f'<div class="val" id="{sid}-v{k}" style="left:{left}px;top:{y0 + 80}px;width:{780 - left}px">{cx.E(s.get("value"))}</div>')
        t0 = 0.25 + k * max(0.6, float(p.get("gap", 0.9)))
        js.append(f'''      tl.fromTo("#{sid}-c{k}", {{ opacity: 0, x: {-120 if k == 0 else 120} }}, {{ opacity: 1, x: 0, duration: 0.4, ease: "power3.out" }}, {t0});
      tl.fromTo(["#{sid}-l{k}", "#{sid}-v{k}"], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.08 }}, {t0 + 0.15});
      tl.fromTo("#{sid}-c{k} .mk", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, {t0 + 0.5});''')
    css = '''    .lab { position: absolute; font: 800 34px/1 var(--font); color: var(--card-ink); opacity: 0.7; letter-spacing: 0.06em; }
    .val { position: absolute; height: 170px; display: flex; align-items: center; font: 800 64px/1.05 var(--font); color: var(--card-ink); }'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def v_counter_grid(cx, sid, p, T):
    """Angka besar + barisan ikon (rasio terisi = p.ratio) — untuk 'X dari 10', populasi, dll."""
    c = cx.c
    n = int(p.get("grid", 10)); cols = 5 if n <= 10 else 6
    ratio = float(p.get("ratio", 1.0))
    ic = p.get("icon") or {"id": "ph:user", "en": "tabler:user"}
    cells, js = [], []
    for i in range(n):
        x = 160 + (i % cols) * (760 / max(1, cols - 1)); y = 880 + (i // cols) * 180
        on = i < round(ratio * n)
        cells.append(f'<g class="gi" opacity="{1 if on else 0.22}">{cx.icon(ic, x, y, 130, c["accent"] if on else c["muted"])}</g>')
    sep = "." if cx.lang == "id" else ","
    to, dec = float(p["to"]), int(p.get("decimals", 0))
    dsep = "," if cx.lang == "id" else "."
    svg = "        " + "".join(cells)
    css = f'''    .num {{ position: absolute; left: 80px; width: 860px; top: 520px; text-align: center; font: 800 {int(p.get("size", 160))}px/1 var(--font); color: var(--title); letter-spacing: -0.03em; }}
    .unit {{ position: absolute; left: 80px; width: 860px; top: 700px; text-align: center; font: 700 46px/1.15 var(--font); color: var(--title); opacity: 0.85; }}'''
    divs = (f'<div class="num" id="{sid}-n">0</div><div class="unit" id="{sid}-u">{cx.E(p.get("unit"))}</div>')
    js = f'''      const el = document.querySelector("#{sid}-n"), pre = {json.dumps(cx.L(p.get("prefix")))}, suf = {json.dumps(cx.L(p.get("suffix")))};
      const fmt = v => {{ const [i, f] = v.toFixed({dec}).split("."); return i.replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, "{sep}") + (f ? "{dsep}" + f : ""); }};
      const o = {{ v: {float(p.get("from", 0))} }};
      tl.fromTo(o, {{ v: {float(p.get("from", 0))} }}, {{ v: {to}, duration: Math.min(1.8, D * 0.45), ease: "power2.out", onUpdate: () => {{ el.textContent = pre + fmt(o.v) + suf; }} }}, 0.2);
      tl.fromTo("#{sid}-u", {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.3 }}, 0.5);
      tl.fromTo(".gi", {{ scale: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.25, ease: "back.out(3)", stagger: 0.07 }}, 0.6);'''
    return wrap(sid, css, svg, divs, js, T)


def v_list_notes(cx, sid, p, T):
    """Catatan tempel 2×2 (maks. 4) dengan ikon besar."""
    c = cx.c
    items = p["items"][:4]
    cols = [c["hi"], c.get("washi", c["hi"]), c["card"], c["sea"]]
    svg, divs, js = [], [], []
    span = max(0.45, (cx.D * 0.65) / max(1, len(items)))
    for i, it in enumerate(items):
        x = 110 + (i % 2) * 430; y = 540 + (i // 2) * 400; rot = (-3, 2, 3, -2)[i]
        svg.append(f'''        <g id="{sid}-n{i}"><g transform="rotate({rot} {x + 190} {y + 180})"><rect x="{x}" y="{y}" width="380" height="360" rx="10" fill="{cols[i % 4]}" stroke="{c['ink']}" stroke-width="5"/>
          {cx.icon(it["icon"], x + 190, y + 120, 140) if it.get("icon") else f'<g transform="translate({x + 190} {y + 120})">{mark(cx, it.get("mark", "dot"), 2)}</g>'}</g></g>''')
        divs.append(f'<div class="nt" id="{sid}-t{i}" style="left:{x + 20}px;top:{y + 210}px;transform:rotate({rot}deg)">{cx.E(it.get("text"))}</div>')
        at = 0.25 + i * span
        js.append(f'''      tl.fromTo(["#{sid}-n{i}", "#{sid}-t{i}"], {{ opacity: 0, y: -60 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "back.out(2)" }}, {at:.2f});''')
    css = '''    .nt { position: absolute; width: 340px; height: 130px; display: flex; align-items: center; justify-content: center; text-align: center;
      font: 800 42px/1.08 var(--font); color: var(--card-ink); }'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


def v_timeline_vertical(cx, sid, p, T):
    """Garis waktu vertikal: tahun di kiri, catatan + ikon di kanan."""
    c = cx.c
    nodes = p["nodes"][:6]
    n = len(nodes); y0, y1 = 560, 1180
    ys = [y0 + (y1 - y0) * i / max(1, n - 1) for i in range(n)]
    svg = [f'        <line id="{sid}-line" data-norough x1="300" y1="{y0 - 30}" x2="300" y2="{y1 + 30}" stroke="{c["ink"]}" stroke-width="8" stroke-linecap="round"/>']
    divs, js = [], [f'      tl.fromTo("#{sid}-line", {{ drawSVG: "0%" }}, {{ drawSVG: "100%", duration: D * 0.55, ease: "power1.inOut" }}, 0.1);']
    for i, (nd, y) in enumerate(zip(nodes, ys)):
        right = cx.icon(nd["icon"], 400, y, 80) if nd.get("icon") else f'<g transform="translate(400 {y:.0f})">{mark(cx, nd.get("mark", ""), 1.1)}</g>'
        svg.append(f'''        <g id="{sid}-n{i}"><circle cx="300" cy="{y:.0f}" r="22" fill="{c['hi'] if nd.get('hi') else c['card']}" stroke="{c['ink']}" stroke-width="6"/>{right}</g>''')
        divs.append(f'<div class="yr" id="{sid}-y{i}" style="top:{y - 32:.0f}px">{cx.E(nd.get("label"))}</div>')
        if nd.get("note"):
            divs.append(f'<div class="nt" id="{sid}-o{i}" style="top:{y - 32:.0f}px">{cx.E(nd["note"])}</div>')
        at = 0.15 + (cx.D * 0.55) * i / max(1, n - 1)
        js.append(f'      tl.fromTo(["#{sid}-n{i}", "#{sid}-y{i}"{", " + chr(34) + "#" + sid + "-o" + str(i) + chr(34) if nd.get("note") else ""}], {{ opacity: 0, x: 40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "power3.out" }}, {at:.2f});')
    css = '''    .yr { position: absolute; left: 70px; width: 200px; text-align: right; font: 800 54px/1.1 var(--font); color: var(--title); }
    .nt { position: absolute; left: 470px; width: 470px; font: 700 40px/1.1 var(--font); color: var(--title); }'''
    return wrap(sid, css, "\n".join(svg), "".join(divs), "\n".join(js), T)


VARIANTS = {
    "title": [t_title, v_title_side, v_title_card],
    "compare": [t_compare, v_compare_stack],
    "counter": [t_counter, v_counter_grid],
    "list": [t_list, v_list_notes],
    "timeline": [t_timeline, v_timeline_vertical],
}


def _dispatch(typ):
    def run(cx, sid, p, T, **kw):
        fns = VARIANTS.get(typ, [BASE[typ]])
        if typ == "list" and len(p.get("items", [])) > 4:
            fns = fns[:1]
        if typ == "counter" and not p.get("icon") and p.get("v") is None:
            fns = fns[:1]
        v = cx.pick(sid, typ, len(fns), p.get("v"))
        e = cx.pick(sid, "enter", len(ENTERS), p.get("enter"))
        ENTER[0] = ENTERS[e]
        LAST.update(variant=v, enter=e)
        try:
            return fns[v](cx, sid, p, T, **kw)
        finally:
            ENTER[0] = ""
    run.variants = len(VARIANTS.get(typ, [1]))
    return run


LAST = {}
TYPES = {k: _dispatch(k) for k in BASE}
