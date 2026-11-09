# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Generate hand-written scenes for 001-kipas-angin-korea (src/*.html)."""
import pathlib, sys
OUT = pathlib.Path(sys.argv[1]); OUT.mkdir(exist_ok=True)
NAVY, RED, HI, TEAL, CARD, WASHI, GREY, SEA = "#14213D", "#D62828", "#FFC93C", "#2A9D8F", "#fffaf1", "#F4A261", "#9AA5B1", "#9ED8E6"

def fan(g, x, y, s=1.0, col=TEAL):
    sp = "".join(f'<line x1="0" y1="0" x2="0" y2="-122" transform="rotate({a})" stroke="{GREY}" stroke-width="3"/>' for a in range(0, 360, 30))
    bl = "".join(f'<ellipse cx="0" cy="-56" rx="34" ry="56" transform="rotate({a})" fill="{col}" stroke="{NAVY}" stroke-width="5"/>' for a in (0, 120, 240))
    return f'''<g id="{g}" transform="translate({x} {y}) scale({s})">
  <rect x="-95" y="236" width="190" height="34" rx="17" fill="{GREY}" stroke="{NAVY}" stroke-width="6"/>
  <rect x="-13" y="118" width="26" height="124" fill="{GREY}" stroke="{NAVY}" stroke-width="6"/>
  <circle r="130" fill="{CARD}" stroke="{NAVY}" stroke-width="7"/>
  <g id="{g}-bl"><circle r="118" fill="none"/>{bl}</g>
  <g opacity="0.55">{sp}</g><circle r="122" fill="none" stroke="{NAVY}" stroke-width="5"/>
  <circle r="22" fill="{HI}" stroke="{NAVY}" stroke-width="5"/>
</g>'''

def spin(g, rps=2):
    return f'tl.to("#{g}-bl", {{ rotation: 360 * Math.max(1, Math.round(D * {rps})), duration: D, ease: "none", transformOrigin: "50% 50%" }}, 0);'

def pop(sel, at, ease="back.out(3)", d=0.3):
    return f'tl.fromTo("{sel}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: {d}, ease: "{ease}" }}, {at});'

def scene(sid, svg, divs="", js="", css="", hook=False):
    title_in = (f'tl.fromTo("#{sid}-e", {{ scale: 1.25, transformOrigin: "0% 60%" }}, {{ scale: 1, duration: 0.35, ease: "back.out(3)" }}, 0.05);'  # frame 0 sudah jadi
                if hook else
                f'tl.fromTo("#{sid}-t", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, 0);\n      '
                f'tl.fromTo("#{sid}-e", {{ opacity: 0, scale: 0.5, transformOrigin: "0% 60%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }}, 0.45);')
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .stage {{ position: absolute; inset: 0; }}
    .art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    .head {{ position: absolute; left: 80px; right: 140px; top: 316px; }}
    .ttl {{ font: 800 78px/1.05 var(--font); color: var(--title); letter-spacing: -0.02em; }}
    .emph {{ color: {RED}; display: inline-block; }}
    .src {{ margin-top: 10px; font: 700 28px/1.2 var(--mono); color: var(--title); opacity: 0.75; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="1080" data-height="1920">
    <div class="stage" id="{sid}-stage">
      <svg class="art" viewBox="0 0 1080 1920">
{svg}
      </svg>
      <div class="head"><div class="ttl" id="{sid}-t">{{{{T}}}} <span class="emph" id="{sid}-e">{{{{EMPH}}}}</span></div>{divs}</div>
    </div>
  </div>
  <script>
    (() => {{
      const D = {{{{D}}}};
      const tl = gsap.timeline({{ paused: true }});
      {title_in}
      {js}
      tl.to("#{sid}-stage", {{ opacity: 0, duration: 0.2, ease: "power2.in" }}, D - 0.2);
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
'''

def tag(g, x, y, text, w=260, col=RED, rot=-6, fs=44):
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g id="{g}"><rect x="{-w/2}" y="-40" width="{w}" height="80" rx="12" fill="{col}" stroke="{NAVY}" stroke-width="5"/>'
            f'<text y="15" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" fill="#FFFFFF">{text}</text></g></g>')

def wind(g, x0, y0, x1, n=3, gap=60, col=SEA):
    out = []
    for i in range(n):
        y = y0 + (i - (n - 1) / 2) * gap
        mx = (x0 + x1) / 2
        out.append(f'<path id="{g}{i}" d="M{x0} {y} C{mx - 60} {y - 30} {mx + 60} {y + 30} {x1} {y}" fill="none" stroke="{col}" stroke-width="10" stroke-linecap="round"/>')
    return "".join(out)

def wind_js(g, n, at, rep=2):
    return "\n      ".join(
        f'tl.fromTo("#{g}{i}", {{ drawSVG: "0% 0%" }}, {{ drawSVG: "0% 100%", duration: 0.45, ease: "power1.in", repeat: {rep}, repeatDelay: 0.35 }}, {at + i * 0.15:.2f});'
        for i in range(n))

S = {}
# ---------- h00: hook, dua panel ----------
S["h00"] = scene("h00", f'''<g id="h00-zoom">
  <g stroke="{NAVY}" stroke-width="6"><rect x="50" y="520" width="470" height="600" rx="22" fill="{CARD}"/><rect x="560" y="520" width="470" height="600" rx="22" fill="{CARD}"/></g>
  <g stroke="{NAVY}" stroke-width="5"><line x1="70" y1="1062" x2="500" y2="1062"/><line x1="580" y1="1062" x2="1010" y2="1062"/></g>
  <text x="90" y="590" font-family="Caveat" font-weight="700" font-size="54" fill="{NAVY}">di sini</text>
  <text x="600" y="590" font-family="Caveat" font-weight="700" font-size="54" fill="{NAVY}">di Korea</text>
  {fan("h00-f1", 165, 880, 0.68)}
  {wind("h00-w", 250, 860, 330, 3, 46)}
  <g id="h00-pl">{{{{PELANCONG "h00-pel", 400, 1062, 330, False, "stand"}}}}</g>
  <text id="h00-ma" x="300" y="690" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="50" fill="{TEAL}">masuk angin~</text>
  {fan("h00-f2", 795, 820, 0.95)}
  {tag("h00-tag", 850, 650, "BAHAYA?", 250)}
  <g font-family="Jakarta" font-weight="800" fill="{RED}" stroke="{NAVY}" stroke-width="5" paint-order="stroke">
    <text id="h00-q1" x="625" y="760" font-size="84">?</text><text id="h00-q2" x="955" y="800" font-size="66">?</text></g>
  <g id="h00-flag">{{{{FLAG "kr", 975, 1000, 90}}}}</g>
</g>''', js="\n      ".join([
    spin("h00-f1", 1.5), spin("h00-f2", 2.5), wind_js("h00-w", 3, 0.3, 3),
    'tl.fromTo("#h00-pl", { x: 0 }, { x: 5, duration: 0.08, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0.9);',
    pop("#h00-ma", 0.9), pop("#h00-tag", 1.6, "back.out(2.5)", 0.35),
    'tl.to("#h00-tag", { rotation: 4, duration: 0.07, yoyo: true, repeat: 5, transformOrigin: "50% 0%" }, 1.95);',
    pop("#h00-q1", 2.0), pop("#h00-q2", 2.3),
    'tl.to("#h00-zoom", { scale: 1.1, x: -250, svgOrigin: "795 820", duration: 0.5, ease: "power3.inOut" }, D * 0.5);',
    pop("#h00-flag", "D * 0.5 + 0.4")]), hook=True)

# ---------- h01: bukan cuma orang tua -> lembaga resmi ----------
S["h01"] = scene("h01", f'''<g id="h01-old">{{{{ICON "fluent:older-person", 250, 900, 230}}}}
  <g transform="translate(560 690)"><g id="h01-bub"><rect x="-200" y="-75" width="400" height="150" rx="40" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
    <path d="M-150 70 L-210 140 L-90 72" fill="{CARD}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>
    <text y="18" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="64" fill="{NAVY}">"Awas kipas!"</text></g></g></g>
<g id="h01-doc" transform="rotate(-2 540 900)"><rect x="150" y="620" width="780" height="560" rx="14" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
  <rect x="150" y="620" width="780" height="90" rx="14" fill="{NAVY}"/>
  <text x="540" y="680" text-anchor="middle" font-family="Mono" font-weight="700" font-size="34" fill="#FFFFFF" letter-spacing="3">PERINGATAN KESELAMATAN</text>
  {{{{ICON "fluent:classical-building", 290, 830, 150}}}}
  <text x="400" y="815" font-family="Jakarta" font-weight="800" font-size="40" fill="{NAVY}">Korea Consumer</text>
  <text x="400" y="865" font-family="Jakarta" font-weight="800" font-size="40" fill="{NAVY}">Protection Board</text>
  <g fill="{GREY}"><rect x="210" y="960" width="560" height="18" rx="9"/><rect x="210" y="1010" width="480" height="18" rx="9"/><rect x="210" y="1060" width="520" height="18" rx="9"/></g>
  <g transform="translate(800 1060) rotate(-14)"><g id="h01-seal"><circle r="92" fill="none" stroke="{RED}" stroke-width="9"/><circle r="72" fill="none" stroke="{RED}" stroke-width="4"/>
    <text y="16" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="44" fill="{RED}">RESMI</text></g></g></g>''',
 js="\n      ".join([
    pop("#h01-old", 0.1, "back.out(2)"), pop("#h01-bub", 0.5, "back.out(2.5)"),
    'tl.to("#h01-old", { opacity: 0, duration: 0.25 }, D * 0.45 + 0.2);',
    'tl.fromTo("#h01-doc", { y: 900, rotation: 6 }, { y: 0, rotation: 0, duration: 0.55, ease: "power4.out" }, D * 0.45);',
    'tl.fromTo("#h01-seal", { scale: 2.4, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }, D * 0.45 + 0.9);',
    'tl.fromTo("#h01-doc", { x: 0 }, { x: 6, duration: 0.05, yoyo: true, repeat: 3 }, D * 0.45 + 1.12);']))

# ---------- s03: kipas itu ngapain ----------
S["s03"] = scene("s03", f'''{fan("s03-f", 540, 800, 1.25)}
<g font-family="Jakarta" font-weight="800" fill="{HI}" stroke="{NAVY}" stroke-width="6" paint-order="stroke">
  <text id="s03-q1" x="250" y="700" font-size="110">?</text><text id="s03-q2" x="790" y="640" font-size="90">?</text><text id="s03-q3" x="820" y="1010" font-size="120">?</text></g>
<g id="s03-mag">{{{{ICON "fluent:magnifying-glass-tilted-left", 330, 1000, 190}}}}</g>''',
 js="\n      ".join([spin("s03-f", 3), pop("#s03-q1", 0.5), pop("#s03-q2", 0.8), pop("#s03-q3", 1.1),
    'tl.fromTo("#s03-mag", { x: -260, opacity: 0 }, { x: 0, opacity: 1, duration: 0.45, ease: "back.out(1.6)" }, 0.3);',
    'tl.to("#s03-mag", { x: 40, y: -30, duration: 0.6, yoyo: true, repeat: 1, ease: "sine.inOut" }, 0.8);']))

# ---------- s04: kipas cuma memutar udara ----------
chips = [("s04-c1", 60, "O₂ tetap", "ok"), ("s04-c2", 385, "Suhu kamar tetap", "ok"), ("s04-c3", 710, "Keringat menguap", "hi")]
chip_svg = "".join(f'<g id="{g}"><rect x="{x}" y="1170" width="310" height="84" rx="42" fill="{HI if k == "hi" else CARD}" stroke="{NAVY}" stroke-width="5"/>'
                   f'<text x="{x + 155}" y="1225" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{34 if len(t) > 10 else 40}" fill="{NAVY}">{t}</text></g>' for g, x, t, k in chips)
o2 = "".join(f'<g id="s04-o{i}"><circle r="30" fill="{CARD}" stroke="{TEAL}" stroke-width="5"/><text y="11" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="28" fill="{TEAL}">O₂</text></g>' for i in range(4))
S["s04"] = scene("s04", f'''{fan("s04-f", 210, 830, 0.85)}
{wind("s04-w", 330, 830, 650, 3, 75)}
{o2}
<g id="s04-th">{{{{ICON "fluent:thermometer", 520, 600, 110}}}}<text x="585" y="618" font-family="Caveat" font-weight="700" font-size="46" fill="{NAVY}">suhu kamar</text></g>
<g id="s04-pl">{{{{PELANCONG "s04-pel", 830, 1150, 430, True, "stand"}}}}</g>
<g id="s04-sw1">{{{{ICON "fluent:droplet", 760, 760, 46}}}}</g><g id="s04-sw2">{{{{ICON "fluent:droplet", 905, 790, 40}}}}</g>
<g fill="none" stroke="{GREY}" stroke-width="6" stroke-linecap="round"><path id="s04-st1" d="M760 730 q -14 -20 0 -40 q 14 -20 0 -40"/><path id="s04-st2" d="M905 760 q -14 -20 0 -40 q 14 -20 0 -40"/></g>
{chip_svg}''', divs='<div class="src">{{SRC}}</div>',
 js="\n      ".join([spin("s04-f", 2), wind_js("s04-w", 3, 0.2, 6)] +
   [f'tl.fromTo("#s04-o{i}", {{ x: 300, y: {760 + (i % 3) * 70}, opacity: 0 }}, {{ x: 700, opacity: 1, duration: 1.6, ease: "none" }}, {0.2 + i * 0.45:.2f});\n      tl.to("#s04-o{i}", {{ opacity: 0, duration: 0.2 }}, {1.8 + i * 0.45:.2f});' for i in range(4)] +
   [pop("#s04-c1", 0.9), pop("#s04-th", 2.0, "back.out(2)"), pop("#s04-c2", 2.6), pop("#s04-sw1", 3.6), pop("#s04-sw2", 3.8),
    'tl.to(["#s04-sw1", "#s04-sw2"], { y: -90, opacity: 0, duration: 0.9, ease: "power1.in" }, 5.0);',
    'tl.fromTo(["#s04-st1", "#s04-st2"], { drawSVG: "0%", opacity: 1 }, { drawSVG: "100%", duration: 0.6, ease: "power1.out" }, 5.4);',
    pop("#s04-c3", 5.2)]))

# ---------- s05: kipas yang disalahkan ----------
S["s05"] = scene("s05", f'''<rect x="70" y="540" width="940" height="600" rx="20" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
<line x1="70" y1="1080" x2="1010" y2="1080" stroke="{NAVY}" stroke-width="5"/>
<rect x="130" y="700" width="190" height="380" rx="6" fill="{WASHI}" stroke="{NAVY}" stroke-width="6"/><circle cx="290" cy="900" r="12" fill="{NAVY}"/>
<text x="225" y="680" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="44" fill="{NAVY}">pintu tertutup</text>
<polygon id="s05-spot" points="610,560 420,1080 800,1080" fill="{HI}" opacity="0.45"/>
{fan("s05-f", 610, 815, 0.85)}
<g transform="translate(640 690)"><g id="s05-tagw"><line x1="0" y1="-60" x2="0" y2="0" stroke="{NAVY}" stroke-width="4"/>{tag("s05-tag", 0, 20, "TERSANGKA?", 330, RED, 6, 42)}</g></g>
<g id="s05-det">{{{{ICON "fluent:detective", 890, 980, 190}}}}</g>''', divs='<div class="src">{{SRC}}</div>',
 js="\n      ".join([spin("s05-f", 2), pop("#s05-det", 1.4, "back.out(2)"),
    'tl.fromTo("#s05-spot", { opacity: 0 }, { opacity: 0.45, duration: 0.25 }, D * 0.5);',
    'tl.fromTo("#s05-tagw", { y: -300 }, { y: 0, duration: 0.45, ease: "bounce.out" }, D * 0.7);',
    'tl.to("#s05-tagw", { rotation: 6, duration: 0.3, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 0%" }, D * 0.7 + 0.45);']))

# ---------- s06: nggak 100% salah ----------
S["s06"] = scene("s06", f'''<g transform="translate(540 700) rotate(-8)"><g id="s06-st"><rect x="-230" y="-80" width="460" height="160" rx="16" fill="none" stroke="{GREY}" stroke-width="12"/>
  <text y="34" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="104" fill="{GREY}" letter-spacing="8">MITOS</text></g></g>
<rect x="110" y="920" width="860" height="120" rx="60" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
<rect id="s06-bad" x="122" y="932" width="640" height="96" rx="48" fill="{RED}"/>
<rect id="s06-hi" x="770" y="932" width="188" height="96" rx="48" fill="{HI}"/>
<text id="s06-l1" x="440" y="1000" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="50" fill="#FFFFFF">salah</text>
<text id="s06-l2" x="864" y="1003" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="60" fill="{NAVY}">?</text>
<text id="s06-l3" x="864" y="1110" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="54" fill="{NAVY}">tapi…</text>''',
 js="\n      ".join([
    'tl.fromTo("#s06-st", { scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }, 0.2);',
    'tl.fromTo("#s06-bad", { scaleX: 0, transformOrigin: "0% 50%" }, { scaleX: 1, duration: 0.7, ease: "power2.out" }, 0.5);',
    pop("#s06-l1", 0.9), pop("#s06-hi", 1.3, "back.out(2.5)"), pop("#s06-l2", 1.4), pop("#s06-l3", 1.7),
    'tl.to("#s06-hi", { scale: 1.08, duration: 0.18, yoyo: true, repeat: 3, transformOrigin: "50% 50%" }, 1.8);']))

# ---------- s08: bahayanya panas ----------
S["s08"] = scene("s08", f'''{fan("s08-f", 250, 820, 0.75)}
{wind("s08-w", 350, 820, 520, 3, 55)}
<g transform="translate(260 1150)"><g id="s08-x"><path d="M-40 -40 L40 40 M40 -40 L-40 40" stroke="{RED}" stroke-width="16" stroke-linecap="round"/></g></g>
<text x="260" y="1250" text-anchor="middle" font-family="Caveat" font-weight="700" font-size="48" fill="{NAVY}">angin</text>
<rect x="700" y="560" width="90" height="480" rx="45" fill="{CARD}" stroke="{NAVY}" stroke-width="7"/>
<rect id="s08-mer" x="722" y="600" width="46" height="460" rx="23" fill="{RED}"/>
<circle cx="745" cy="1090" r="78" fill="{RED}" stroke="{NAVY}" stroke-width="7"/>
<g stroke="{NAVY}" stroke-width="5">{"".join(f'<line x1="790" y1="{y}" x2="820" y2="{y}"/>' for y in range(620, 1020, 60))}</g>
<g id="s08-sun">{{{{ICON "fluent:sun", 930, 640, 150}}}}</g>
<g id="s08-old">{{{{ICON "fluent:older-person", 920, 960, 160}}}}</g>
<g transform="translate(745 1220)"><g id="s08-ok"><path d="M-36 0 L-10 26 L38 -26" fill="none" stroke="{TEAL}" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g></g>''',
 js="\n      ".join([spin("s08-f", 2), wind_js("s08-w", 3, 0.2, 4), pop("#s08-sun", 0.3, "back.out(2)"),
    'tl.fromTo("#s08-mer", { scaleY: 0.12, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 2.2, ease: "power2.inOut" }, 0.4);',
    pop("#s08-old", 1.6, "back.out(2)"), pop("#s08-x", "D * 0.62", "back.out(3)"), pop("#s08-ok", "D * 0.82", "back.out(3)"),
    'tl.to("#s08-old", { x: 4, duration: 0.07, yoyo: true, repeat: 7 }, 2.4);']))

# ---------- s09: Korea vs Indonesia ----------
chips9 = [("s09-k1", 600, "pegal"), ("s09-k2", 750, "kembung"), ("s09-k3", 905, "pusing")]
c9 = "".join(f'<g id="{g}"><rect x="{x - 70}" y="975" width="140" height="58" rx="29" fill="{HI}" stroke="{NAVY}" stroke-width="4"/>'
             f'<text x="{x}" y="1014" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{28 if len(t) > 5 else 30}" fill="{NAVY}">{t}</text></g>' for g, x, t in chips9)
S["s09"] = scene("s09", f'''<g id="s09-L"><rect x="50" y="540" width="470" height="620" rx="22" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
  {{{{FLAG "kr", 285, 620, 120}}}}
  {fan("s09-f", 285, 800, 0.62)}
  <text x="285" y="1110" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="52" fill="{NAVY}">fan death</text></g>
<g id="s09-R"><rect x="560" y="540" width="470" height="620" rx="22" fill="{CARD}" stroke="{NAVY}" stroke-width="6"/>
  {{{{FLAG "id", 795, 620, 120}}}}
  {{{{ICON "fluent:dashing-away", 795, 820, 200}}}}
  {c9}
  <text x="795" y="1110" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="52" fill="{NAVY}">masuk angin</text></g>
<g transform="translate(285 960) rotate(-12)"><g id="s09-s1"><rect x="-150" y="-50" width="300" height="100" rx="12" fill="none" stroke="{RED}" stroke-width="9"/>
  <text y="20" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="56" fill="{RED}">MITOS</text></g></g>
<g transform="translate(795 880) rotate(8)"><g id="s09-s2"><rect x="-210" y="-46" width="420" height="92" rx="12" fill="{CARD}" stroke="{NAVY}" stroke-width="7"/>
  <text y="15" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="34" fill="{NAVY}">BUKAN ISTILAH MEDIS</text></g></g>''',
 divs='<div class="src">{{SRC}}</div>',
 js="\n      ".join([spin("s09-f", 1.5),
    'tl.fromTo("#s09-L", { x: -80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }, 0.1);',
    'tl.fromTo("#s09-R", { x: 80, opacity: 0 }, { x: 0, opacity: 1, duration: 0.35, ease: "power3.out" }, 0.4);',
    'tl.fromTo("#s09-s1", { scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }, 1.2);',
    'tl.fromTo("#s09-s2", { scale: 2.2, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }, D * 0.3);',
    pop("#s09-k1", "D * 0.55"), pop("#s09-k2", "D * 0.65"), pop("#s09-k3", "D * 0.75")]))

for k, v in S.items():
    (OUT / f"{k}.html").write_text(v)
print("ditulis:", ", ".join(S))
