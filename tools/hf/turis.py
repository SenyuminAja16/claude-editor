"""Pustaka adegan Turis Apes (rombak langkah 3): Om Apes beranimasi + foto asli berlisensi + coretan doodle.

Dipakai di composition/src_gen.py episode Turis Apes:
    import pathlib, sys
    R = pathlib.Path(__file__).resolve().parents[5]
    sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
    from turis import Turis
    k = Turis(pathlib.Path(__file__).parent, look=dict(baju="jaket", warna="#22406E", syal="#E2443B", props=("kosong", "kresek-merah")))
    om = k.om("s01-om", 600, 500, 760, [(0, dict(eye="lebar", mth="o")), (2.1, dict(eye="tutup", tears=True))], blinks=[1.2])
    k.add("s01", k.scene("s01", k.foto("s01-f", "commons-x.jpg", 60, 560, 620, 440) + om.svg, js=[om.js, k.kb("s01-f")]))
    k.write(sys.argv[1])

- `look` = kostum episode (baju/warna/syal/props/kacamata/kaos); tiap keadaan di om() hanya menimpa ekspresi.
- Keadaan Om Apes = (detik mulai, kwarg om_apes). Ditukar dengan tl.set opacity (deterministik), plus "lompat" kecil saat berganti.
  Waktu boleh angka atau string JS (mis. "D * 0.5"). Kedip = kelopak di atas mata (tanpa SVG kedua).
- Om Apes tidak bicara (profile.md): mulut hanya ekspresi, bukan lip-sync.
- foto(): bingkai polaroid miring + <image> slice + label (mis. "FOTO ASLI") + kredit kecil dari assets/foto/foto.json
  (CC BY/BY-SA wajib kredit di layar, guidelines/visual.md). kb() = Ken Burns pelan sepanjang adegan.
- Semua isi ≤ y 1265 (caption mulai 1280): tanggung jawab penulis adegan; om(...).bottom memberi y kaki.
- Format ikut script.json "format" ("9:16" default, "16:9" video panjang: kanvas 1920×1080, isi ≤ y 900, caption y 930–1030); k.W / k.H.
"""
import html, json, pathlib, re

from srckit import Kit, comp_format
from om_apes import om_apes

NAVY, YEL, RED, BLUE, PAPER = "#1D3557", "#FFE66D", "#E2443B", "#3E6FB8", "#FFFFFF"
VB_X, VB_Y, VB_W, VB_H = 10, 30, 380, 790        # viewBox om_apes
EYES = ((179, 146), (221, 146))

TITLE_CSS = f"""    .ttl {{ color: #FFFFFF; -webkit-text-stroke: 14px {NAVY}; paint-order: stroke fill; font-weight: 700; }}
    .emph {{ color: {NAVY}; -webkit-text-stroke: 0; padding: 0 14px; background: {YEL}; border-radius: 6px 18px 8px 20px; }}
    .src {{ color: {NAVY}; opacity: 0.8; font-family: var(--font); font-size: 30px; }}"""


class Om:
    def __init__(self, svg, js, bottom, pt):
        self.svg, self.js, self.bottom, self.pt = svg, js, bottom, pt


class Turis(Kit):
    def __init__(self, comp_dir, look=None, colors=None, fmt=None):
        super().__init__({"ink": NAVY, "accent": RED, "hi": YEL, "card": PAPER, "good": "#2A9D8F", "muted": "#A7B0BC", **(colors or {})},
                         fmt=fmt or comp_format(comp_dir))
        self.look = look or {}
        self.comp = pathlib.Path(comp_dir)
        fj = self.comp / "assets/foto/foto.json"
        raw = json.loads(fj.read_text()) if fj.exists() else []
        self.fotos = {m["file"]: m for m in raw} if isinstance(raw, list) else raw

    # ---------- Om Apes ----------
    def om(self, g, x, y, h, states, blinks=(), breathe=True, flip=False):
        """Om Apes setinggi h px, pojok kiri-atas viewBox di (x, y). states = [(t, kw), ...] terurut; t pertama 0."""
        k = h / VB_H
        w = VB_W * k
        layers, js = [], []
        for i, (t, kw) in enumerate(states):
            u = f"{g}{i}".replace("-", "")
            svg = om_apes(u=u, **{**self.look, **kw})
            lid = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="15" ry="12.5" fill="url(#sk{u})"/>'
                          f'<path d="M{cx - 13} {cy + 1} Q{cx} {cy + 8} {cx + 13} {cy + 1}" stroke="#3B2416" stroke-width="3" fill="none"/>'
                          for cx, cy in EYES)
            svg = svg.replace("</svg>", f'<g id="{g}-lid{i}" opacity="0">{lid}</g></svg>')
            svg = svg.replace("<svg ", f'<svg x="0" y="0" width="{w:.1f}" height="{h:.1f}" ', 1)
            layers.append(f'<g id="{g}-s{i}" opacity="{1 if i == 0 else 0}">{svg}</g>')
            if i:
                js.append(f'tl.set("#{g}-s{i - 1}", {{ opacity: 0 }}, {t}); tl.set("#{g}-s{i}", {{ opacity: 1 }}, {t});')
                js.append(f'tl.fromTo("#{g}-pop", {{ y: 0 }}, {{ y: -26, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out" }}, {t});')
        if len(states) > 1:
            js.insert(0, f'tl.set("#{g}-pop", {{ y: 0 }}, 0);')
        for bt in blinks:   # kedip pada keadaan yang aktif saat itu
            idx = 0
            for i, (t, _) in enumerate(states):
                if isinstance(t, (int, float)) and isinstance(bt, (int, float)) and t <= bt:
                    idx = i
            js.append(f'tl.set("#{g}-lid{idx}", {{ opacity: 1 }}, {bt}); tl.set("#{g}-lid{idx}", {{ opacity: 0 }}, {bt} + 0.12);')
        if breathe:
            js.append(f'tl.fromTo("#{g}-br", {{ scaleY: 1 }}, {{ scaleY: 1.014, duration: 0.9, yoyo: true, repeat: Math.max(1, Math.floor(D / 0.9) - 1), '
                      f'ease: "sine.inOut", transformOrigin: "50% 100%" }}, 0);')
        fl = f' transform="translate({w:.1f} 0) scale(-1 1)"' if flip else ""
        svg = (f'<g transform="translate({x} {y})"><g id="{g}"><g id="{g}-pop"><g id="{g}-br"><g{fl}>{"".join(layers)}</g></g></g></g></g>')
        bottom = y + (VB_Y + 792 - VB_Y) * k

        def pt(px, py):   # titik di koordinat om_apes → layar
            if flip:
                px = 2 * VB_X + VB_W - px
            return x + (px - VB_X) * k, y + (py - VB_Y) * k
        return Om(svg, "\n      ".join(js), bottom, pt)

    # ---------- foto berlisensi ----------
    def kredit(self, file):
        m = self.fotos.get(file) or next((v for v in self.fotos.values() if isinstance(v, dict) and v.get("file") == file), {})
        who, lic = m.get("pembuat", ""), m.get("lisensi", "")
        return f"Foto: {who} · {lic}" if who else (f"Foto: {lic}" if lic else "")

    def foto(self, g, file, x, y, w, h, rot=-2.0, label="", tape=True, focus="xMidYMid", credit=True):
        """Polaroid miring: bingkai putih, foto slice, selotip kuning, label merah opsional, kredit kecil di bingkai bawah."""
        b = 18
        cr = html.escape(self.kredit(file)) if credit else ""
        lab = (f'<g transform="translate({w - 20} {b + 34}) rotate(4)"><rect x="-230" y="-34" width="230" height="62" rx="8" fill="{YEL}" stroke="{NAVY}" stroke-width="4"/>'
               f'<text x="-115" y="12" text-anchor="middle" font-family="Hand" font-weight="700" font-size="36" fill="{NAVY}">{label}</text></g>') if label else ""
        tp = (f'<rect x="{w / 2 - 90}" y="-22" width="180" height="46" fill="{YEL}" opacity="0.92" transform="rotate(-3 {w / 2} 0)"/>') if tape else ""
        return f'''<g transform="translate({x} {y}) rotate({rot} {w / 2} {h / 2})"><g id="{g}">
  <rect x="6" y="10" width="{w}" height="{h + 44}" rx="6" fill="#000" opacity="0.18"/>
  <rect x="0" y="0" width="{w}" height="{h + 44}" rx="6" fill="#FFFFFF" stroke="{NAVY}" stroke-width="3"/>
  <clipPath id="{g}-clip"><rect x="{b}" y="{b}" width="{w - 2 * b}" height="{h - b}"/></clipPath>
  <g clip-path="url(#{g}-clip)"><g id="{g}-img"><image href="assets/foto/{file}" x="{b}" y="{b}" width="{w - 2 * b}" height="{h - b}" preserveAspectRatio="{focus} slice"/></g></g>
  <text x="{b}" y="{h + 30}" data-layout-ignore="1" font-family="Hand" font-weight="700" font-size="26" fill="{NAVY}" opacity="0.75">{cr}</text>
  {tp}{lab}
</g></g>'''

    @staticmethod
    def kb(g, s0=1.0, s1=1.09, ox="50%", oy="50%"):
        """Ken Burns pelan sepanjang adegan pada foto g."""
        return (f'tl.fromTo("#{g}-img", {{ scale: {s0}, transformOrigin: "{ox} {oy}" }}, '
                f'{{ scale: {s1}, duration: D, ease: "none" }}, 0);')

    # ---------- doodle ----------
    def ticket(self, g, x, y, w, h, lines, rot=-3, head="SURAT DENDA", col=None):
        """Kertas tilang: kepala merah, baris teks (str atau (teks, ukuran, warna))."""
        col = col or RED
        rows, yy = [], 92
        for ln in lines:
            t, fs, c = (ln, 40, NAVY) if isinstance(ln, str) else (ln + (NAVY,))[:3]
            rows.append(f'<text x="{w / 2}" y="{yy + fs * 0.8:.0f}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{fs}" fill="{c}">{t}</text>')
            yy += fs * 1.5
        return f'''<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">
  <rect x="5" y="8" width="{w}" height="{h}" rx="8" fill="#000" opacity="0.18"/>
  <rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#FFFDF5" stroke="{NAVY}" stroke-width="4"/>
  <rect x="0" y="0" width="{w}" height="70" rx="8" fill="{col}" stroke="{NAVY}" stroke-width="4"/>
  <text x="{w / 2}" y="48" text-anchor="middle" font-family="Hand" font-weight="700" font-size="36" fill="#FFFFFF" letter-spacing="2">{head}</text>
  {"".join(rows)}
</g></g>'''

    def circle(self, g, cx, cy, rx, ry, col=None, sw=9):
        """Lingkaran coretan tangan (dua putaran tak sempurna), digambar dengan drawSVG."""
        col = col or RED
        d = (f"M{cx - rx} {cy + 4} C{cx - rx} {cy - ry * 1.1} {cx + rx * 1.05} {cy - ry * 1.05} {cx + rx} {cy} "
             f"C{cx + rx * 0.98} {cy + ry * 1.1} {cx - rx * 0.9} {cy + ry * 1.05} {cx - rx * 0.92} {cy - ry * 0.2}")
        return f'<path id="{g}" d="{d}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" data-norough="1"/>'

    def arrow(self, g, x1, y1, x2, y2, bend=-60, col=None, sw=10):
        col = col or NAVY
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2 + bend
        import math
        a = math.atan2(y2 - my, x2 - mx)
        hx1, hy1 = x2 - 34 * math.cos(a - 0.5), y2 - 34 * math.sin(a - 0.5)
        hx2, hy2 = x2 - 34 * math.cos(a + 0.5), y2 - 34 * math.sin(a + 0.5)
        return (f'<path id="{g}" d="M{x1} {y1} Q{mx} {my} {x2} {y2}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" data-norough="1"/>'
                f'<path id="{g}-h" d="M{hx1:.0f} {hy1:.0f} L{x2} {y2} L{hx2:.0f} {hy2:.0f}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')

    @staticmethod
    def draw(sel, at, d=0.45):
        return f'tl.fromTo("{sel}", {{ drawSVG: "0% 0%" }}, {{ drawSVG: "0% 100%", duration: {d}, ease: "power2.out" }}, {at});'

    def note(self, x, y, text, fs=50, col=None, rot=-4, gid="", anchor="middle"):
        """Catatan tangan Kalam putih ber-stroke navy (gaya teks channel)."""
        i = f' id="{gid}"' if gid else ""
        return (f'<g transform="translate({x} {y}) rotate({rot})"><text{i} text-anchor="{anchor}" font-family="Hand" font-weight="700" font-size="{fs}" '
                f'fill="{col or "#FFFFFF"}" stroke="{NAVY}" stroke-width="{fs * 0.16:.0f}" paint-order="stroke fill" stroke-linejoin="round">{text}</text></g>')

    def hilite(self, g, x, y, w, h, rot=-1.5):
        """Stabilo kuning di belakang teks (scaleX dari kiri)."""
        return (f'<g transform="translate({x} {y}) rotate({rot})"><rect id="{g}" x="0" y="0" width="{w}" height="{h}" rx="10" fill="{YEL}" opacity="0.9"/></g>')

    @staticmethod
    def swipe(sel, at, d=0.35):
        return f'tl.fromTo("{sel}", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: {d}, ease: "power2.out" }}, {at});'

    # ---------- video panjang 16:9: peta & papan ikon (spesifikasi v1, reports/Video panjang Turis Apes.md) ----------
    def peta(self, g, iso, x, y, w, h, pins=(), sea="#BFE3F2", land="#E8E2D0", focus="#F2A65A", pad=0.35):
        """Peta datar negara iso (alpha-2/3) di kotak (x, y, w, h), negara tetangga pucat. pins = [(lon, lat, label), ...].
        Anak animasi: {g}-focus (negara), {g}-pin{i} (pin + label). js: self.peta_in(g, n_pins)."""
        import math
        import scenes as SC
        arcs, geoms = SC._topo()
        fid = SC.iso_numeric(iso)
        tgt = [gm for gm in geoms if str(gm.get("id")).zfill(3) == fid]
        if not tgt:
            raise SystemExit(f"peta: {iso} tidak ada di countries-50m")
        rings = SC._rings(tgt[0], arcs)
        big = sorted(rings, key=len, reverse=True)[:3]
        lo0 = min(a for r in big for a, _ in r); lo1 = max(a for r in big for a, _ in r)
        la0 = min(b for r in big for _, b in r); la1 = max(b for r in big for _, b in r)
        px, py = (lo1 - lo0) * pad + 1, (la1 - la0) * pad + 1
        lo0, lo1, la0, la1 = lo0 - px, lo1 + px, la0 - py, la1 + py
        k = math.cos(math.radians((la0 + la1) / 2))
        s = min(w / ((lo1 - lo0) * k), h / (la1 - la0))
        ox, oy = x + (w - (lo1 - lo0) * k * s) / 2, y + (h - (la1 - la0) * s) / 2
        P = lambda lon, lat: (ox + (lon - lo0) * k * s, oy + (la1 - lat) * s)

        def d_of(rs):
            out = []
            for r in rs:
                if not any(lo0 - 15 < a < lo1 + 15 and la0 - 15 < b < la1 + 15 for a, b in r):
                    continue
                pts, last = [], None
                for a, b in r:
                    q = P(a, b); q = (round(q[0]), round(q[1]))
                    if q != last:
                        pts.append(q); last = q
                if len(pts) > 2:
                    out.append("M" + " L".join(f"{a} {b}" for a, b in pts) + " Z")
            return "".join(out)
        others = "".join(d_of(SC._rings(gm, arcs)) for gm in geoms if str(gm.get("id")).zfill(3) != fid)
        pin_svg = []
        for i, (lon, lat, lab) in enumerate(pins):
            qx, qy = P(lon, lat)
            pin_svg.append(f'<g transform="translate({qx:.0f} {qy:.0f})"><g id="{g}-pin{i}"><path d="M0 0 C-22 -30 -26 -44 -26 -56 A26 26 0 0 1 26 -56 C26 -44 22 -30 0 0 Z" '
                           f'fill="{RED}" stroke="{NAVY}" stroke-width="5"/><circle cy="-56" r="9" fill="#FFFFFF"/>'
                           f'<text x="36" y="-46" font-family="Hand" font-weight="700" font-size="46" fill="#FFFFFF" stroke="{NAVY}" stroke-width="8" '
                           f'paint-order="stroke fill">{html.escape(lab)}</text></g></g>')
        return (f'<defs><clipPath id="{g}-clip"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28"/></clipPath></defs>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="28" fill="{sea}" stroke="{NAVY}" stroke-width="6"/>'
                f'<g clip-path="url(#{g}-clip)"><path data-norough="1" d="{others}" fill="{land}" stroke="{sea}" stroke-width="2"/>'
                f'<path id="{g}-focus" data-norough="1" d="{d_of(rings)}" fill="{focus}" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/></g>'
                + "".join(pin_svg))

    @staticmethod
    def peta_in(g, n_pins=0, at=0.2, gap=0.35):
        js = [f'tl.fromTo("#{g}-focus", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "power2.out" }}, {at});']
        js += [f'tl.fromTo("#{g}-pin{i}", {{ y: -60, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.35, ease: "bounce.out" }}, {at + 0.5 + i * gap:.2f});'
               for i in range(n_pins)]
        return "\n      ".join(js)

    def papan(self, g, items, x, y, w, h, cols=None, size=150, fs=44, card="#FFFFFF"):
        """Papan ikon (gaya Singkat Cerita): items = [(ikon "set:nama", label, angka/""), ...] disusun kisi di kotak (x, y, w, h).
        Ikon dari pustaka ±12.500 ikon (`tools/hf/icons.py cari <kata>`; default set fluent). Anak animasi: {g}-{i}. js: self.papan_in(g, len(items), at, gap) atau atur sendiri per kalimat."""
        import icons as IC
        n = len(items)
        cols = cols or min(n, 4)
        rows = -(-n // cols)
        cw, ch = w / cols, h / rows
        out = []
        for i, (ic, lab, val) in enumerate(items):
            cx_, cy_ = x + cw * (i % cols) + cw / 2, y + ch * (i // cols) + ch / 2
            v = (f'<text x="0" y="{size * 0.5 + fs + 52:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs + 6}" fill="{RED}">{html.escape(str(val))}</text>'
                 if val != "" else "")
            out.append(f'<g transform="translate({cx_:.0f} {cy_ - fs * 0.6:.0f})"><g id="{g}-{i}">'
                       f'<rect x="{-cw / 2 + 18:.0f}" y="{-size * 0.5 - 30:.0f}" width="{cw - 36:.0f}" height="{size + fs + (fs + 70 if val != "" else 60):.0f}" rx="26" '
                       f'fill="{card}" stroke="{NAVY}" stroke-width="5"/>'
                       + IC.svg(ic, 0, 0, size, NAVY) +
                       f'<text x="0" y="{size * 0.5 + fs + 4:.0f}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{fs}" fill="{NAVY}">{html.escape(lab)}</text>'
                       f'{v}</g></g>')
        return "".join(out)

    @staticmethod
    def papan_in(g, n, at=0.3, gap=0.4):
        return "\n      ".join(f'tl.fromTo("#{g}-{i}", {{ scale: 0, opacity: 0, transformOrigin: "50% 50%" }}, {{ scale: 1, opacity: 1, duration: 0.32, ease: "back.out(2.2)" }}, {at + i * gap:.2f});'
                               for i in range(n))

    def scene(self, sid, svg, divs="", js="", css="", hook=False, src=None, head=True):
        return super().scene(sid, svg, divs=divs, js=js, css=TITLE_CSS + "\n" + css, hook=hook, src=src, head=head)
