"""Pembantu bersama untuk adegan unik `composition/src/<id>.html` (dipakai `composition/src_gen.py` per video).

Pakai di src_gen.py:
    import pathlib, sys
    sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[5] / "tools" / "hf"))
    from srckit import Kit
    k = Kit({"ink": "#1D3557", "accent": "#D62828", "hi": "#FFE066", "card": "#FFFFFF", "good": "#2A9D8F", "muted": "#A7B0BC"})
    k.add("h00", k.scene("h00", svg, js="...", hook=True))
    k.write(sys.argv[1])          # python3 src_gen.py src

Aturan yang sudah ditanam (guidelines/visual.md):
- judul + kata kunci + sumber satu blok `.head` (judul boleh 2 baris, sumber 28 px);
- hook=True → teks sudah tampil di frame 0, hanya "punch" skala;
- isi adegan berakhir ≤ y 1265 (caption mulai y 1280) — tanggung jawab penulis SVG; 16:9 (`Kit(c, fmt="16:9")`, kanvas 1920×1080): isi ≤ y 900, caption y 930–1030;
- semua animasi berhingga (repeat terbatas), fade-out 0,2 dtk di akhir;
- JANGAN animasikan (x/y/rotation) elemen SVG yang punya atribut `transform` — GSAP menimpanya dan elemen
  terlempar (005 sekop). Pola aman: `<g transform="translate(..) rotate(..)"><g id="anim">…</g></g>` (semua helper Kit begini).
Placeholder build: {{T}} {{EMPH}} {{SRC}} {{D}} {{PELANCONG ...}} {{FLAG ...}} {{ICON ...}}.
"""
import json, pathlib

FORMATS = {"9:16": (1080, 1920), "16:9": (1920, 1080)}   # script.json "format" (default 9:16 = Shorts)


def fmt_size(fmt):
    return FORMATS.get(fmt or "9:16", FORMATS["9:16"])


def comp_format(comp_dir):
    """Baca "format" dari <comp>/script.json (ada di folder composition)."""
    f = pathlib.Path(comp_dir) / "script.json"
    return json.loads(f.read_text()).get("format", "9:16") if f.exists() else "9:16"


class Kit:
    def __init__(self, c, fmt=None):
        self.c = {"ink": "#14213D", "accent": "#D62828", "hi": "#FFC93C", "card": "#FFFFFF",
                  "good": "#2A9D8F", "muted": "#9AA5B1", **c}
        self.S = {}
        self.fmt = fmt or "9:16"
        self.W, self.H = fmt_size(self.fmt)
        try:   # kotak cat latar ikut ukuran kanvas
            from latar import L
            L.size(self.W, self.H)
        except ImportError:
            pass

    # ---------- animasi ----------
    @staticmethod
    def pop(sel, at, ease="back.out(3)", d=0.3):
        return f'tl.fromTo("{sel}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: {d}, ease: "{ease}" }}, {at});'

    @staticmethod
    def slam(sel, at, frm=2.3):
        """Stempel menghantam (skala besar → 1)."""
        return f'tl.fromTo("{sel}", {{ scale: {frm}, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.22, ease: "power4.in" }}, {at});'

    @staticmethod
    def slide(sel, at, dx=0, dy=0, d=0.4, ease="power3.out"):
        return f'tl.fromTo("{sel}", {{ x: {dx}, y: {dy}, opacity: 0 }}, {{ x: 0, y: 0, opacity: 1, duration: {d}, ease: "{ease}" }}, {at});'

    @staticmethod
    def shake(sel, at, amp=6, n=5):
        return f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {amp}, duration: 0.05, yoyo: true, repeat: {n}, ease: "sine.inOut" }}, {at});'

    @staticmethod
    def fade(sel, at, to=0, d=0.25):
        return f'tl.to("{sel}", {{ opacity: {to}, duration: {d} }}, {at});'

    # ---------- bentuk ----------
    def tag(self, g, x, y, text, w=260, col=None, rot=-6, fs=44, fg="#FFFFFF"):
        c = self.c
        return (f'<g transform="translate({x} {y}) rotate({rot})"><g id="{g}"><rect x="{-w / 2}" y="-40" width="{w}" height="80" rx="12" '
                f'fill="{col or c["accent"]}" stroke="{c["ink"]}" stroke-width="5"/>'
                f'<text y="15" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" fill="{fg}">{text}</text></g></g>')

    def stamp(self, g, x, y, text, w=380, h=120, col=None, rot=-10, fs=64, sub="", oval=False, fill="none"):
        """Stempel bergaris ganda; persegi (Aturan Teraneh) atau oval=True (Tempat Misterius). fill = latar (mis. krem di adegan gelap)."""
        col = col or self.c["accent"]
        st = (f'<text y="{fs * 0.36 - (14 if sub else 0):.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" '
              f'fill="{col}" letter-spacing="4">{text}</text>')
        if sub:
            st += f'<text y="{h / 2 - (26 if oval else 16):.0f}" text-anchor="middle" font-family="Mono" font-weight="700" font-size="28" fill="{col}">{sub}</text>'
        if oval:
            frame = (f'<ellipse rx="{w / 2}" ry="{h / 2}" fill="{fill}" stroke="{col}" stroke-width="10"/>'
                     f'<ellipse rx="{w / 2 - 14}" ry="{h / 2 - 14}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="10 7"/>')
        else:
            frame = (f'<rect x="{-w / 2}" y="{-h / 2}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{col}" stroke-width="10"/>'
                     f'<rect x="{-w / 2 + 12}" y="{-h / 2 + 12}" width="{w - 24}" height="{h - 24}" rx="6" fill="none" stroke="{col}" stroke-width="3"/>')
        return f'<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">{frame}{st}</g></g>'

    def xmark(self, g, x, y, s=40, w=16):
        return (f'<g transform="translate({x} {y})"><g id="{g}"><path d="M{-s} {-s} L{s} {s} M{s} {-s} L{-s} {s}" '
                f'stroke="{self.c["accent"]}" stroke-width="{w}" stroke-linecap="round"/></g></g>')

    def check(self, g, x, y, s=40, w=16):
        return (f'<g transform="translate({x} {y})"><g id="{g}"><path d="M{-s * 0.9} 0 L{-s * 0.25} {s * 0.65} L{s} {-s * 0.65}" fill="none" '
                f'stroke="{self.c["good"]}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></g></g>')

    def chip(self, g, x, y, text, w=300, h=80, fill=None, fs=40):
        c = self.c
        return (f'<g id="{g}"><rect x="{x - w / 2}" y="{y - h / 2}" width="{w}" height="{h}" rx="{h / 2}" fill="{fill or c["card"]}" '
                f'stroke="{c["ink"]}" stroke-width="5"/><text x="{x}" y="{y + fs * 0.36:.0f}" text-anchor="middle" font-family="Jakarta" '
                f'font-weight="800" font-size="{fs}" fill="{c["ink"]}">{text}</text></g>')

    def card(self, x, y, w, h, fill=None, rx=22, sw=6):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill or self.c["card"]}" stroke="{self.c["ink"]}" stroke-width="{sw}"/>'

    def hand(self, x, y, text, fs=50, col=None, anchor="middle", gid=""):
        """Tulisan tangan (Caveat)."""
        i = f' id="{gid}"' if gid else ""
        return f'<text{i} x="{x}" y="{y}" text-anchor="{anchor}" font-family="Caveat" font-weight="700" font-size="{fs}" fill="{col or self.c["ink"]}">{text}</text>'

    def passport(self, g, x, y, s=1.0, body="#2A9D8F", rot=0):
        """Maskot Passport Doodle "the Passport": paspor bermata, senyum licik, emblem globe.
        body default = teal seri Cuma di Negara Ini (kulit EN memetakannya ke biru #4D96FF). Anak: -eye (kedip), -mouth."""
        ink = self.c["ink"]
        return f'''<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g id="{g}">
  <rect x="-95" y="-130" width="190" height="260" rx="18" fill="{body}" stroke="{ink}" stroke-width="7"/>
  <rect x="-95" y="-130" width="26" height="260" rx="10" fill="{ink}" opacity="0.25"/>
  <circle cx="10" cy="40" r="44" fill="none" stroke="#FFC93C" stroke-width="7"/>
  <path d="M-34 40 H54 M10 -4 V84 M-20 12 Q10 40 -20 68 M40 12 Q10 40 40 68" fill="none" stroke="#FFC93C" stroke-width="5"/>
  <g id="{g}-eye"><ellipse cx="-22" cy="-60" rx="20" ry="24" fill="#FFFFFF" stroke="{ink}" stroke-width="5"/><ellipse cx="38" cy="-60" rx="20" ry="24" fill="#FFFFFF" stroke="{ink}" stroke-width="5"/>
    <circle cx="-16" cy="-56" r="8" fill="{ink}"/><circle cx="44" cy="-56" r="8" fill="{ink}"/></g>
  <path id="{g}-mouth" d="M-14 -16 Q14 2 42 -22" fill="none" stroke="{ink}" stroke-width="6" stroke-linecap="round"/>
</g></g>'''

    @staticmethod
    def blink(g, at):
        return f'tl.fromTo("#{g}-eye", {{ scaleY: 1, transformOrigin: "50% 50%" }}, {{ scaleY: 0.1, duration: 0.08, yoyo: true, repeat: 1 }}, {at});'

    # ---------- adegan ----------
    def scene(self, sid, svg, divs="", js="", css="", hook=False, src=None, head=True):
        """head=False → tanpa blok judul (adegan layar penuh gaya bebas, mis. Turis Apes sejak 002; label sendiri lewat divs).
        src=True → baris sumber {{SRC}} di bawah judul (default: otomatis bila teks punya src_id — tulis divs sendiri bila perlu)."""
        c = self.c
        if src:
            divs = '<div class="src">{{SRC}}</div>' + divs
        title_in = (f'tl.fromTo("#{sid}-e", {{ scale: 1.25, transformOrigin: "0% 60%" }}, {{ scale: 1, duration: 0.35, ease: "back.out(3)" }}, 0.05);'
                    if hook else
                    f'tl.fromTo("#{sid}-t", {{ opacity: 0, y: 24 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, 0);\n      '
                    f'tl.fromTo("#{sid}-e", {{ opacity: 0, scale: 0.5, transformOrigin: "0% 60%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(3)" }}, 0.45);')
        if not head:
            title_in = ""
        if isinstance(js, (list, tuple)):
            js = "\n      ".join(js)
        head_div = (f'<div class="head"><div class="ttl" id="{sid}-t">{{{{T}}}} <span class="emph" id="{sid}-e">{{{{EMPH}}}}</span></div>{divs}</div>'
                    if head else divs)
        return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .stage {{ position: absolute; inset: 0; }}
    .art {{ position: absolute; inset: 0; width: 100%; height: 100%; }}
    .head {{ position: absolute; left: {80 if self.W < self.H else 140}px; right: {140 if self.W < self.H else 640}px; top: {316 if self.W < self.H else 110}px; }}
    .ttl {{ font: 800 78px/1.05 var(--font); color: var(--title); letter-spacing: -0.02em; }}
    .emph {{ color: {c["accent"]}; display: inline-block; }}
    .src {{ margin-top: 10px; font: 700 28px/1.2 var(--mono); color: var(--title); opacity: 0.75; }}
{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{self.W}" data-height="{self.H}">
    <div class="stage" id="{sid}-stage">
      <svg class="art" viewBox="0 0 {self.W} {self.H}">
{svg}
      </svg>
      {head_div}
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

    def add(self, sid, html):
        self.S[sid] = html

    def write(self, out):
        out = pathlib.Path(out)
        out.mkdir(exist_ok=True)
        for k, v in self.S.items():
            (out / f"{k}.html").write_text(v)
        print("ditulis:", ", ".join(self.S))
