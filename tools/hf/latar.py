"""Kotak cat latar layar penuh (gaya bebas, tanpa template) untuk adegan unik src/*.html.

Dibuat 2026-11-11 atas permintaan pemilik: visual seperti video referensi KeepoToon ("Beton 500 Ton", youtube.com/shorts/W97niA9Aq64):
latar penuh (kota, jalan, ruangan, papan tulis), tokoh "kacang" sederhana, label pil di atas, kamera bergerak pelan.
Ini **kotak cat, bukan template**: tiap video menyusun adegannya sendiri (sudut kamera, tempat, warna) di src_gen.py-nya,
jadi hasil tiap video berbeda. Acak = random.Random(seed) → deterministik.

  from latar import L
  bg = L.sky("s01", "#9FD3F5", "#FDE8C8") + L.skyline(seed=3, y=980) + L.street(980)
  pill = L.pill("s01-pill", "HARARE, ZIMBABWE", icon="📍")       # HTML (divs=), bukan SVG
  js   = L.cam("s01-cam", 1.0, 1.08)                              # dorong kamera pelan pada <g id="s01-cam">

Aturan: elemen beranimasi dibungkus <g transform=…><g id=…> (srckit); subjek utama ≤ y 1265 (caption mulai y 1280);
teks SVG font "Hand" (Kalam), label pil = HTML font Jakarta 800.
"""
import random

INK = "#1D3557"
OUT = "#26313F"


class L:
    W, H = 1080, 1920   # kanvas; video panjang 16:9 → L.size(1920, 1080) (Turis/Kit memanggilnya otomatis dari script.json "format")

    @classmethod
    def size(cls, w, h):
        cls.W, cls.H = w, h

    # ---------- langit & alam ----------
    @staticmethod
    def sky(g, top, bottom, y0=0, y1=None):
        y1 = L.H if y1 is None else y1
        return (f'<defs><linearGradient id="{g}-sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/>'
                f'<stop offset="1" stop-color="{bottom}"/></linearGradient></defs>'
                f'<rect x="-60" y="{y0}" width="{L.W + 120}" height="{y1 - y0}" fill="url(#{g}-sky)"/>')

    @staticmethod
    def sun(x, y, r=90, col="#FFD45C"):
        return (f'<circle cx="{x}" cy="{y}" r="{r * 1.6}" fill="{col}" opacity="0.18"/>'
                f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>')

    @staticmethod
    def clouds(seed, n=4, y0=120, y1=520, col="#FFFFFF", op=0.9):
        r = random.Random(seed); out = []
        for _ in range(n):
            x, y, s = r.randint(-40, L.W - 40), r.randint(y0, y1), r.uniform(0.7, 1.3)
            out.append(f'<g transform="translate({x} {y}) scale({s:.2f})" opacity="{op}"><ellipse cx="0" cy="0" rx="90" ry="34" fill="{col}"/>'
                       f'<circle cx="-30" cy="-18" r="38" fill="{col}"/><circle cx="26" cy="-26" r="46" fill="{col}"/></g>')
        return "".join(out)

    @staticmethod
    def tree(x, y, s=1.0, leaf="#4FA35B", trunk="#7A5236"):
        return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-9" y="-70" width="18" height="70" fill="{trunk}"/>'
                f'<circle cx="0" cy="-110" r="62" fill="{leaf}"/><circle cx="-26" cy="-128" r="30" fill="#FFFFFF" opacity="0.12"/>'
                f'<ellipse cx="0" cy="2" rx="50" ry="10" fill="#000" opacity="0.15"/></g>')

    @staticmethod
    def savanna(y, col="#D9B25F", far="#C49A4A"):
        """Padang rumput kering + pohon akasia (pinggiran kota di Afrika selatan)."""
        acacia = lambda x, s: (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L4 -90 M4 -70 L-30 -110 M4 -80 L40 -118" stroke="#5B3B24" stroke-width="9" fill="none"/>'
                               f'<ellipse cx="4" cy="-124" rx="110" ry="26" fill="#5E8C3A"/></g>')
        return (f'<rect x="-60" y="{y - 40}" width="{L.W + 120}" height="{L.H + 40 - y}" fill="{far}"/>'
                f'<path d="M-60 {y} Q300 {y - 30} 600 {y - 6} T{L.W + 60} {y - 18} V{L.H + 40} H-60 Z" fill="{col}"/>'
                + acacia(140, 1.0) + acacia(860, 0.8) + acacia(560, 0.55))

    # ---------- kota ----------
    @staticmethod
    def skyline(seed, y, n=7, hmin=380, hmax=760, pal=("#F28F7B", "#7EC4E8", "#F6C85F", "#9AD38A", "#C59BE0", "#F2A65A", "#6FB7B7"),
                x0=-40, x1=None, win="#FFF6DA", far=False):
        """Gedung warna-warni berjendela kisi (gaya referensi). far=True → pucat & tanpa detail (lapisan belakang)."""
        x1 = L.W + 40 if x1 is None else x1
        r = random.Random(seed); out = []; x = x0; w_all = (x1 - x0) / n
        while x < x1:
            w = r.uniform(w_all * 0.75, w_all * 1.25); h = r.uniform(hmin, hmax); c = r.choice(pal)
            out.append(f'<rect x="{x:.0f}" y="{y - h:.0f}" width="{w + 2:.0f}" height="{h:.0f}" fill="{c}"/>')
            if far:
                out[-1] = out[-1].replace("/>", ' opacity="0.45"/>')
            else:
                out.append(f'<rect x="{x:.0f}" y="{y - h:.0f}" width="{w + 2:.0f}" height="14" fill="#000" opacity="0.12"/>')
                cols = max(2, int(w // 52)); rows = int((h - 60) // 70)
                cw = (w - 30) / cols
                for i in range(cols):
                    for j in range(rows):
                        lit = r.random() < 0.7
                        out.append(f'<rect x="{x + 18 + i * cw:.0f}" y="{y - h + 36 + j * 70:.0f}" width="{cw - 14:.0f}" height="44" rx="3" '
                                   f'fill="{win if lit else "#3B4A63"}" opacity="{0.95 if lit else 0.55}"/>')
                out.append(f'<rect x="{x + w - 16:.0f}" y="{y - h:.0f}" width="18" height="{h:.0f}" fill="#000" opacity="0.10"/>')
            x += w
        return "".join(out)

    @staticmethod
    def street(y, h=None, road="#4A5468", walk="#E9B9A0", line="#FFFFFF", grass="#7CC46A"):
        """Jalan datar dari samping: trotoar, rumput, aspal, marka putus-putus."""
        h = h or (L.H + 40 - y)
        return (f'<rect x="-60" y="{y}" width="{L.W + 120}" height="40" fill="{walk}"/>'
                f'<rect x="-60" y="{y + 40}" width="{L.W + 120}" height="26" fill="{grass}"/>'
                f'<rect x="-60" y="{y + 66}" width="{L.W + 120}" height="{h}" fill="{road}"/>'
                + "".join(f'<rect x="{x}" y="{y + 66 + 120}" width="110" height="16" rx="4" fill="{line}" opacity="0.85"/>' for x in range(-20, L.W + 20, 220)))

    @staticmethod
    def road_persp(hy, col="#4A5468", side="#E9B9A0", grass="#7CC46A"):
        """Jalan perspektif menuju titik hilang (tengah layar, hy)."""
        c = L.W / 2; B = L.H + 40
        return (f'<rect x="-60" y="{hy}" width="{L.W + 120}" height="{L.H + 40 - hy}" fill="{grass}"/>'
                f'<path d="M{c - 20} {hy} L{c + 20} {hy} L{c + 860} {B} L{c - 860} {B} Z" fill="{side}"/>'
                f'<path d="M{c - 14} {hy} L{c + 14} {hy} L{c + 640} {B} L{c - 640} {B} Z" fill="{col}"/>'
                + "".join(f'<path d="M{c - 2 - 2 * k} {hy + 40 + k * k * 9} L{c + 2 + 2 * k} {hy + 40 + k * k * 9} L{c + 4 + 3 * k} {hy + 60 + k * k * 11} L{c - 4 - 3 * k} {hy + 60 + k * k * 11} Z" fill="#FFFFFF" opacity="0.85"/>'
                          for k in range(1, 13)))

    # ---------- ruangan ----------
    @staticmethod
    def room(wall, floor, fy=1180, tiles=None, base="#00000022", wall2=None):
        """Dinding + lis + lantai. tiles = (c1, c2) → lantai kotak-kotak perspektif ringan."""
        out = [f'<rect x="-60" y="-60" width="{L.W + 120}" height="{fy + 60}" fill="{wall}"/>']
        if wall2:   # panel bawah dinding (wainscot)
            out.append(f'<rect x="-60" y="{fy - 300}" width="{L.W + 120}" height="300" fill="{wall2}"/><rect x="-60" y="{fy - 312}" width="{L.W + 120}" height="14" fill="#FFFFFF" opacity="0.6"/>')
        out.append(f'<rect x="-60" y="{fy}" width="{L.W + 120}" height="{L.H + 60 - fy}" fill="{floor}"/>')
        if tiles:
            for j in range(9):
                yy = fy + j * (60 + j * 10)
                for i in range(-2, 14):
                    if (i + j) % 2:
                        out.append(f'<rect x="{i * 100 - j * 6}" y="{yy}" width="{100 + j * 12}" height="{60 + j * 10}" fill="{tiles[1]}"/>')
        out.append(f'<rect x="-60" y="{fy - 16}" width="{L.W + 120}" height="20" fill="{base}"/>')
        return "".join(out)

    @staticmethod
    def window(x, y, w, h, sky="#BFE6FF", frame="#FFFFFF"):
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{sky}" stroke="{frame}" stroke-width="16"/>'
                f'<path d="M{x + w / 2} {y} V{y + h} M{x} {y + h / 2} H{x + w}" stroke="{frame}" stroke-width="10"/>'
                f'<path d="M{x + 30} {y + h - 30} L{x + w * 0.4} {y + 30}" stroke="#FFFFFF" stroke-width="12" opacity="0.35"/>')

    @staticmethod
    def counter(x, y, w, h, top="#C98B58", front="#A9693C", sign=None):
        s = ""
        if sign:
            s = f'<text x="{x + w / 2}" y="{y + h / 2 + 22}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="56" fill="#FFFFFF" opacity="0.9">{sign}</text>'
        return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{front}"/>'
                f'<rect x="{x - 14}" y="{y - 26}" width="{w + 28}" height="34" rx="6" fill="{top}"/>'
                f'<rect x="{x}" y="{y + 8}" width="{w}" height="14" fill="#000" opacity="0.15"/>{s}')

    @staticmethod
    def shelf(x, y, w, rows=3, gap=170, wood="#B9814F", items=None, seed=1):
        """Rak dinding; items = fungsi (x, y) → svg barang, diulang acak."""
        r = random.Random(seed); out = []
        for j in range(rows):
            yy = y + j * gap
            if items:
                xx = x + 30
                while xx < x + w - 80:
                    out.append(items(xx, yy, r)); xx += r.randint(90, 130)
            out.append(f'<rect x="{x}" y="{yy}" width="{w}" height="18" rx="4" fill="{wood}"/><rect x="{x}" y="{yy + 18}" width="{w}" height="8" fill="#000" opacity="0.15"/>')
        return "".join(out)

    @staticmethod
    def grid_bg(col="#2F6FD6", line="#FFFFFF"):
        """Latar diagram biru berkisi (gaya penjelasan mekanisme di referensi)."""
        return (f'<rect x="-60" y="-60" width="{L.W + 120}" height="{L.H + 120}" fill="{col}"/>'
                + "".join(f'<path d="M{x} -60 V{L.H + 60}" stroke="{line}" stroke-width="3" opacity="0.18"/>' for x in range(0, L.W + 20, 120))
                + "".join(f'<path d="M-60 {y} H{L.W + 60}" stroke="{line}" stroke-width="3" opacity="0.18"/>' for y in range(0, L.H + 40, 120)))

    @staticmethod
    def chalkboard(x, y, w, h, board="#2F5D4A", frame="#9B6A3E"):
        return (f'<rect x="{x - 22}" y="{y - 22}" width="{w + 44}" height="{h + 44}" rx="14" fill="{frame}"/>'
                f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="6" fill="{board}"/>'
                f'<path d="M{x + 40} {y + 60} Q{x + w * 0.4} {y + 30} {x + w - 60} {y + 90}" stroke="#FFFFFF" stroke-width="40" opacity="0.04" fill="none"/>'
                f'<rect x="{x + w * 0.1}" y="{y + h + 22}" width="{w * 0.8}" height="20" rx="6" fill="{frame}"/>'
                f'<rect x="{x + w * 0.2}" y="{y + h + 12}" width="46" height="12" rx="4" fill="#FFFFFF"/>')

    # ---------- tokoh kacang (figuran) ----------
    @staticmethod
    def bean(g, x, y, h=420, body="#F08A3C", skin="#F2C9A0", face="biasa", hat=None, flip=False, arm=None):
        """Figuran badan kacang + kaki lidi (gaya referensi). (x, y) = titik kaki. face: biasa|senyum|geleng|kaget|sedih.
        arm: None | "angkat" | "tolak" (telapak ke depan). Anak animasi: {g}-head, {g}-arm."""
        k = h / 420
        eyes = {"biasa": '<circle cx="-16" cy="-6" r="6" fill="#1B1B1B"/><circle cx="16" cy="-6" r="6" fill="#1B1B1B"/>',
                "senyum": '<path d="M-24 -6 Q-16 -14 -8 -6 M8 -6 Q16 -14 24 -6" stroke="#1B1B1B" stroke-width="5" fill="none" stroke-linecap="round"/>',
                "geleng": '<path d="M-24 -8 H-8 M8 -8 H24" stroke="#1B1B1B" stroke-width="6" stroke-linecap="round"/>',
                "kaget": '<circle cx="-16" cy="-8" r="10" fill="#FFF" stroke="#1B1B1B" stroke-width="3"/><circle cx="16" cy="-8" r="10" fill="#FFF" stroke="#1B1B1B" stroke-width="3"/><circle cx="-16" cy="-8" r="4" fill="#1B1B1B"/><circle cx="16" cy="-8" r="4" fill="#1B1B1B"/>',
                "sedih": '<path d="M-24 -12 L-8 -6 M8 -6 L24 -12" stroke="#1B1B1B" stroke-width="5" stroke-linecap="round"/><circle cx="-16" cy="0" r="5" fill="#1B1B1B"/><circle cx="16" cy="0" r="5" fill="#1B1B1B"/>'}[face]
        mouth = {"senyum": '<path d="M-14 22 Q0 36 14 22" stroke="#1B1B1B" stroke-width="5" fill="#B33" stroke-linecap="round"/>',
                 "kaget": '<ellipse cx="0" cy="26" rx="9" ry="12" fill="#5A1E1E"/>',
                 "sedih": '<path d="M-14 30 Q0 18 14 30" stroke="#1B1B1B" stroke-width="5" fill="none" stroke-linecap="round"/>'}.get(face, '<path d="M-12 26 H12" stroke="#1B1B1B" stroke-width="5" stroke-linecap="round"/>')
        hat_svg = ""
        if hat == "helm":
            hat_svg = '<path d="M-64 -40 Q-60 -110 0 -112 Q60 -110 64 -40 Z" fill="#F5C518" stroke="#1B1B1B" stroke-width="4"/><rect x="-78" y="-46" width="156" height="14" rx="7" fill="#F5C518" stroke="#1B1B1B" stroke-width="4"/>'
        elif hat == "peci":
            hat_svg = '<path d="M-50 -52 L-46 -92 Q0 -102 46 -92 L50 -52 Z" fill="#222"/>'
        elif hat:
            hat_svg = f'<path d="M-58 -46 Q-56 -104 0 -106 Q56 -104 58 -46 Z" fill="{hat}"/><rect x="-60" y="-54" width="120" height="12" rx="6" fill="{hat}"/>'
        arm_svg = {"angkat": '<path d="M44 -200 Q90 -250 96 -320" stroke="#1B1B1B" stroke-width="10" fill="none" stroke-linecap="round"/><circle cx="96" cy="-326" r="14" fill="{s}"/>',
                   "tolak": '<path d="M44 -200 Q100 -210 132 -232" stroke="#1B1B1B" stroke-width="10" fill="none" stroke-linecap="round"/><rect x="124" y="-266" width="30" height="40" rx="12" fill="{s}"/>'}.get(arm or "", "").replace("{s}", skin)
        fl = ' transform="scale(-1 1)"' if flip else ""
        return f'''<g transform="translate({x} {y}) scale({k:.3f})"><g id="{g}"><g{fl}>
  <ellipse cx="0" cy="4" rx="70" ry="14" fill="#000" opacity="0.18"/>
  <path d="M-18 -110 L-24 0 M18 -110 L24 0" stroke="#1B1B1B" stroke-width="9" stroke-linecap="round"/>
  <path d="M-34 0 H-14 M14 0 H34" stroke="#1B1B1B" stroke-width="12" stroke-linecap="round"/>
  <path d="M-56 -240 Q-60 -300 0 -304 Q60 -300 56 -240 L60 -150 Q56 -96 0 -96 Q-56 -96 -60 -150 Z" fill="{body}" stroke="#1B1B1B" stroke-width="5"/>
  {"".join(f'<circle cx="0" cy="{-270 + i * 40}" r="5" fill="#000" opacity="0.25"/>' for i in range(4))}
  <g id="{g}-arm">{arm_svg}</g>
  <g transform="translate(0 -360)"><g id="{g}-head"><circle r="66" fill="{skin}" stroke="#1B1B1B" stroke-width="5"/>{eyes}{mouth}{hat_svg}</g></g>
</g></g></g>'''

    # ---------- isi bawah layar (sejak 003, 2026-11-11) ----------
    @staticmethod
    def tufts(seed, y0, y1=None, n=26, col="#3F8F4A", x0=-40, x1=None):
        y1 = L.H + 40 if y1 is None else y1; x1 = L.W + 40 if x1 is None else x1
        """Rumput kecil tersebar di latar depan, supaya bagian bawah layar (di bawah caption) tidak kosong rata."""
        r = random.Random(seed); out = []
        for _ in range(n):
            x, y, s = r.randint(x0, x1), r.randint(y0, y1), r.uniform(0.7, 1.5)
            out.append(f'<path d="M{x} {y} q-6 -{24 * s:.0f} -16 -{30 * s:.0f} M{x} {y} q0 -{30 * s:.0f} 2 -{40 * s:.0f} M{x} {y} q6 -{22 * s:.0f} 16 -{28 * s:.0f}" '
                       f'stroke="{col}" stroke-width="5" fill="none" stroke-linecap="round" opacity="0.8"/>')
        return "".join(out)

    @staticmethod
    def cobbles(seed, y0, col="#B9A48A", line="#8F7B62", y1=None):
        y1 = L.H + 40 if y1 is None else y1
        """Jalan batu (paving) perspektif ringan dari y0 ke bawah."""
        r = random.Random(seed); out = [f'<rect x="-60" y="{y0}" width="{L.W + 120}" height="{y1 - y0}" fill="{col}"/>']
        y, row = y0, 0
        while y < y1:
            h = 34 + row * 6; w = 80 + row * 10; off = (row % 2) * w / 2
            for x in range(-60 - int(off), L.W + 60, int(w)):
                out.append(f'<rect x="{x + 3}" y="{y + 3}" width="{w - 6:.0f}" height="{h - 6}" rx="8" fill="{col}" stroke="{line}" stroke-width="3" opacity="{r.uniform(0.75, 1):.2f}"/>')
            y += h; row += 1
        return "".join(out)

    # ---------- gerak latar (ambient) ----------
    @staticmethod
    def drift(sel, dx, dy=0, at=0, d="D", ease="none"):
        """Geser pelan sepanjang adegan (awan, perahu, mobil)."""
        if not dy:   # hanya x → boleh digabung dengan bob() (y) tanpa tumpang-tindih
            return f'tl.fromTo("{sel}", {{ x: 0 }}, {{ x: {dx}, duration: {d}, ease: "{ease}" }}, {at});'
        return f'tl.fromTo("{sel}", {{ x: 0, y: 0 }}, {{ x: {dx}, y: {dy}, duration: {d}, ease: "{ease}" }}, {at});'

    @staticmethod
    def bob(sel, amp=8, per=0.32, at=0):
        """Naik-turun kecil berulang (jalan kaki, perahu terayun)."""
        return (f'tl.fromTo("{sel}", {{ y: 0 }}, {{ y: -{amp}, duration: {per}, yoyo: true, repeat: Math.max(1, Math.floor((D - {at}) / {per}) - 1), '
                f'ease: "sine.inOut" }}, {at});')

    @staticmethod
    def walker(g, x0, x1, y, h=300, body="#F08A3C", skin="#F2C9A0", face="biasa", hat=None, at=0, d="D", carry=None):
        """Figuran kacang yang berjalan dari x0 ke x1 (melangkah naik-turun). carry = svg kecil di tangan (koper, sepeda…). → (svg, js)"""
        flip = x1 < x0
        svg = (f'<g id="{g}-w"><g id="{g}-b">' + L.bean(g, x0, y, h, body, skin, face, hat, flip=flip)
               + (f'<g transform="translate({x0 + (-1 if flip else 1) * h * 0.22:.0f} {y - h * 0.32:.0f})">{carry}</g>' if carry else "") + '</g></g>')
        js = [f'tl.fromTo("#{g}-w", {{ x: 0 }}, {{ x: {x1 - x0}, duration: {d}, ease: "none" }}, {at});', L.bob(f"#{g}-b", h * 0.025, 0.28, at)]
        return svg, js

    @staticmethod
    def suitcase(col="#3E6FB8"):
        return (f'<rect x="-28" y="0" width="56" height="70" rx="8" fill="{col}" stroke="#1B1B1B" stroke-width="4"/>'
                f'<path d="M-12 0 V-12 H12 V0" stroke="#1B1B1B" stroke-width="4" fill="none"/>')

    @staticmethod
    def birds(g, seed, n=3, y0=380, y1=620, col="#1D3557"):
        """Burung huruf M; terbang menyeberang (js terpisah: L.drift("#g", 900))."""
        r = random.Random(seed)
        b = "".join(f'<g transform="translate({r.randint(-200, 200)} {r.randint(y0, y1)}) scale({r.uniform(0.6, 1.1):.2f})"><g id="{g}-{i}">'
                    f'<path d="M-26 0 Q-12 -16 0 0 Q12 -16 26 0" stroke="{col}" stroke-width="6" fill="none" stroke-linecap="round"/></g></g>' for i in range(n))
        js = [f'tl.fromTo("#{g}-{i}", {{ scaleY: 1 }}, {{ scaleY: 0.4, duration: 0.22, yoyo: true, repeat: Math.floor(D / 0.22), ease: "sine.inOut" }}, {i * 0.07:.2f});' for i in range(n)]
        return f'<g id="{g}">{b}</g>', js

    @staticmethod
    def sea(g, y, col="#3C8DD6", deep="#2B6CB0", foam="#FFFFFF", h=None):
        """Laut dari samping dengan dua lapis ombak yang bergeser (js: L.sea_js(g)). Selebar layar → bungkus clipPath bila laut hanya di satu sisi (003 v1: bandara tampak di dalam air)."""
        h = h or (L.H + 40 - y)
        wave = lambda yy, c, op: (f'<path d="M-400 {yy} ' + " ".join(f"q60 -26 120 0 t120 0" for _ in range(1)) + "".join(" t120 0" for _ in range(int((L.W + 800) / 120)))
                                  + f' V{y + h} H-400 Z" fill="{c}" opacity="{op}"/>')
        return (f'<rect x="-60" y="{y + 20}" width="{L.W + 120}" height="{h}" fill="{deep}"/>'
                f'<g id="{g}-w1">{wave(y, col, 1)}</g><g id="{g}-w2">{wave(y + 34, deep, 0.8)}</g>'
                f'<g id="{g}-f">' + "".join(f'<path d="M{x} {y + 6} q30 -14 60 0" stroke="{foam}" stroke-width="6" fill="none" stroke-linecap="round" opacity="0.7"/>' for x in range(-360, L.W + 60, 240)) + '</g>')

    @staticmethod
    def sea_js(g, amp=1.0):
        return (f'tl.fromTo("#{g}-w1", {{ x: 0 }}, {{ x: 240, duration: D, ease: "none" }}, 0);'
                f'tl.fromTo("#{g}-w2", {{ x: 0 }}, {{ x: -240, duration: D, ease: "none" }}, 0);'
                f'tl.fromTo("#{g}-f", {{ x: 0, y: 0 }}, {{ x: 120, y: {-6 * amp}, duration: D, ease: "sine.inOut" }}, 0);')

    @staticmethod
    def rain(g, seed, n=40, y0=200, y1=None, col="#BFE3FF"):
        y1 = L.H - 20 if y1 is None else y1
        """Hujan: garis miring jatuh berulang (deterministik). → (svg, js)"""
        r = random.Random(seed)
        svg = "".join(f'<path id="{g}-{i}" d="M{r.randint(-40, L.W + 40)} {r.randint(y0 - 400, y0)} l-14 46" stroke="{col}" stroke-width="5" stroke-linecap="round" opacity="0.8"/>' for i in range(n))
        js = [f'tl.fromTo("#{g}-{i}", {{ y: 0 }}, {{ y: {y1 - y0 + 400}, duration: {r.uniform(0.7, 1.1):.2f}, repeat: Math.ceil(D / 0.7), ease: "none" }}, {r.uniform(0, 0.6):.2f});' for i in range(n)]
        return svg, js

    @staticmethod
    def plane(g, x, y, s=1.0, tail="#E2443B", body="#FFFFFF"):
        """Pesawat dari samping (hidung ke kanan). Anak animasi: {g}."""
        return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  <path d="M0 0 Q20 -40 120 -44 L380 -44 Q440 -40 450 0 Q440 30 380 34 L120 34 Q30 30 0 0 Z" fill="{body}" stroke="{INK}" stroke-width="6"/>
  <path d="M60 -40 L20 -130 L80 -130 L150 -44 Z" fill="{tail}" stroke="{INK}" stroke-width="6"/>
  <path d="M200 10 L130 120 L210 120 L290 20 Z" fill="#DCE6F2" stroke="{INK}" stroke-width="6"/>
  {"".join(f'<circle cx="{170 + i * 44}" cy="-12" r="11" fill="#7FC8F8" stroke="{INK}" stroke-width="3"/>' for i in range(5))}
  <path d="M400 -36 Q440 -20 446 0 L404 0 Z" fill="#7FC8F8" stroke="{INK}" stroke-width="4"/></g></g>'''

    @staticmethod
    def windmill(g, x, y, s=1.0, body="#7A5236", cap="#3C4A5E", sail="#F6EBD9"):
        """Kincir angin (x, y = kaki tengah). Baling-baling berputar: L.spin("#{g}-sl")."""
        sails = "".join(f'<g transform="rotate({a})"><rect x="-7" y="-250" width="14" height="250" fill="{INK}"/>'
                        f'<rect x="7" y="-240" width="54" height="190" fill="{sail}" stroke="{INK}" stroke-width="4"/>'
                        + "".join(f'<path d="M7 {-240 + j * 38} H61" stroke="{INK}" stroke-width="2" opacity="0.5"/>' for j in range(1, 5)) + '</g>' for a in (0, 90, 180, 270))
        return f'''<g transform="translate({x} {y}) scale({s})">
  <path d="M-90 0 L-60 -330 H60 L90 0 Z" fill="{body}" stroke="{INK}" stroke-width="6"/>
  <path d="M-80 -330 Q0 -420 80 -330 Z" fill="{cap}" stroke="{INK}" stroke-width="6"/>
  <rect x="-24" y="-80" width="48" height="80" rx="20" fill="#3B2A1E"/><rect x="-22" y="-230" width="44" height="44" rx="6" fill="#FFF6DA" stroke="{INK}" stroke-width="4"/>
  <g transform="translate(0 -350)"><g id="{g}-sl">{sails}<circle r="18" fill="{cap}" stroke="{INK}" stroke-width="5"/></g></g>
</g>'''

    @staticmethod
    def spin(sel, turns=1.5, at=0, d="D"):
        return f'tl.fromTo("{sel}", {{ rotation: 0, transformOrigin: "50% 50%" }}, {{ rotation: {360 * turns}, duration: {d}, ease: "none" }}, {at});'

    # ---------- label pil (HTML) ----------
    PILL_CSS = """    .pill { position: absolute; left: 50%; top: 300px; transform: translateX(-50%); display: flex; align-items: center; gap: 16px;
      padding: 14px 34px 14px 16px; background: #FFFFFF; border: 5px solid #1D3557; border-radius: 60px; white-space: nowrap;
      box-shadow: 0 8px 0 rgba(29,53,87,0.25); font: 800 46px/1 "Jakarta", sans-serif; color: #1D3557; letter-spacing: 0.01em; }
    .pill i { font-style: normal; display: grid; place-items: center; width: 64px; height: 64px; border-radius: 50%;
      background: #FFE66D; border: 4px solid #1D3557; font-size: 34px; }
    .pill b { color: #E2443B; }"""

    @staticmethod
    def pill(g, text, icon="", top=300):
        ic = f"<i>{icon}</i>" if icon else ""
        st = f' style="top:{top}px"' if top != 300 else ""
        return f'<div class="pill" id="{g}"{st}>{ic}<span>{text}</span></div>'

    @staticmethod
    def pill_in(g, at=0.15):
        return (f'tl.fromTo("#{g}", {{ opacity: 0, y: -30, scale: 0.8 }}, '
                f'{{ opacity: 1, y: 0, scale: 1, duration: 0.35, ease: "back.out(2.4)" }}, {at});')

    # ---------- kamera ----------
    @staticmethod
    def cam(g, s0=1.0, s1=1.07, ox="50%", oy="55%", x1=0, y1=0):
        """Dorong/geser kamera pelan sepanjang adegan pada <g id=g> (bungkus seluruh latar + isi)."""
        return (f'tl.fromTo("#{g}", {{ scale: {s0}, x: 0, y: 0, transformOrigin: "{ox} {oy}" }}, '
                f'{{ scale: {s1}, x: {x1}, y: {y1}, duration: D, ease: "sine.inOut" }}, 0);')

    @staticmethod
    def ticker(sel, a, b, at, d, prefix=""):
        """Angka berjalan a → b pada <text id> (pemisah ribuan titik), mis. prefix="Z$ "."""
        return (f'(() => {{ const o = {{ v: {a} }}; const el = document.querySelector("{sel}"); '
                f'tl.to(o, {{ v: {b}, duration: {d}, ease: "power1.in", onUpdate: () => {{ el.textContent = "{prefix}" + Math.round(o.v).toLocaleString("de-DE"); }} }}, {at}); }})();')
