# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan 003-belanda-bawah-laut (Turis Apes) — gaya bebas layar penuh (sama dengan 002) + perbaikan 2026-11-11:
1) bagian bawah layar (di bawah caption) terisi gambar: tanah, parit polder, ladang tulip, laut, paving — bukan warna rata;
   Om Apes lebih besar (±900–1100 px) di adegan yang dia pimpin, kakinya boleh di belakang caption (teks tetap ≤ y 1265);
2) efek suara per aksi (composition/sfx.json); 3) musik beda dari 001–002; 4) gerak latar kecil: awan, ombak, kincir, burung, orang lewat.
Kepatuhan: banjir 1953 tanpa lelucon & tanpa gambar korban; peta = ilustrasi perkiraan; Jakarta = situasinya, bukan warga/pemda."""
import json, math, pathlib, random, re, sys
R = pathlib.Path(__file__).resolve().parents[5]
sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
from turis import Turis, NAVY, YEL, RED
from latar import L

HERE = pathlib.Path(__file__).parent
LOOK = dict(baju="kaos", warna="#F28C28", kaos="I ♥ HOLLAND", props=("kosong", "kosong"))
k = Turis(HERE, look=LOOK)
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade
KAGET = dict(eye="lebar", brow="naik", mth="o", sweat=True)
SENANG = dict(mth="senyum")
LESU = dict(eye="buka", brow="sedih", mth="sedih")
BIG = 960
SEA, SEA2, GRASS, GRASS2, DIKE = "#3C8DD6", "#2B6CB0", "#7CC46A", "#5FAE55", "#6DBE5C"
CSS = L.PILL_CSS


def scene(sid, art, pill, js, hook=False, extra_divs=""):
    js = [re.sub(r'"(D \* [\d.]+(?: \+ [\d.]+)?)"', r"\1", j) for j in js]
    return k.scene(sid, f'<g id="{sid}-cam">{art}</g>', divs=pill + extra_divs, js=js, css=CSS, hook=hook, head=False)


# ---------- benda Belanda ----------
RING = ('<g><ellipse cx="200" cy="468" rx="136" ry="46" fill="none" stroke="#1D3557" stroke-width="40"/>'
        '<ellipse cx="200" cy="468" rx="136" ry="46" fill="none" stroke="#E2443B" stroke-width="32"/>'
        '<ellipse cx="200" cy="468" rx="136" ry="46" fill="none" stroke="#FFFFFF" stroke-width="32" stroke-dasharray="46 72"/></g>')


def ring_on(om, g, layers):
    """Pasang pelampung di pinggang Om Apes pada keadaan (layer) tertentu."""
    parts = om.svg.split(f'<g id="{g}-s')
    for i in layers:
        p = parts[i + 1]
        j = p.rfind("</svg>")
        parts[i + 1] = p[:j] + RING + p[j:]
    om.svg = f'<g id="{g}-s'.join(parts)
    return om


def gables(seed, x0, y, n=6, h0=380, h1=520, scale=1.0):
    """Deretan rumah kanal Belanda: sempit, atap tangga/lonceng, jendela putih (y = kaki)."""
    r = random.Random(seed); out = []; x = x0
    pal = ["#9C3D2E", "#2F4F4F", "#1F3A5F", "#C9A66B", "#7A2E2E", "#3D5A40", "#E8DCC4"]
    for _ in range(n):
        w = r.randint(150, 190) * scale; h = r.randint(h0, h1) * scale; c = r.choice(pal)
        kind = r.choice(["step", "bell", "neck"])
        if kind == "step":
            roof = f'M{x} {y - h} V{y - h - 30} H{x + w * 0.2} V{y - h - 60} H{x + w * 0.35} V{y - h - 90} H{x + w * 0.65} V{y - h - 60} H{x + w * 0.8} V{y - h - 30} H{x + w} V{y - h} Z'
        elif kind == "bell":
            roof = f'M{x} {y - h} Q{x} {y - h - 70} {x + w * 0.3} {y - h - 80} Q{x + w * 0.5} {y - h - 140} {x + w * 0.7} {y - h - 80} Q{x + w} {y - h - 70} {x + w} {y - h} Z'
        else:
            roof = f'M{x} {y - h} L{x + w * 0.25} {y - h - 40} V{y - h - 110} H{x + w * 0.75} V{y - h - 40} L{x + w} {y - h} Z'
        out.append(f'<path d="{roof}" fill="{c}" stroke="{NAVY}" stroke-width="4"/><rect x="{x}" y="{y - h}" width="{w}" height="{h}" fill="{c}" stroke="{NAVY}" stroke-width="4"/>')
        cols = 2 if w < 170 else 3
        for j in range(int((h - 120) // 95)):
            for i in range(cols):
                wx = x + 18 + i * (w - 36) / cols
                out.append(f'<rect x="{wx:.0f}" y="{y - h + 30 + j * 95:.0f}" width="{(w - 36) / cols - 12:.0f}" height="64" fill="#FFF6DA" stroke="#FFFFFF" stroke-width="6"/>')
        out.append(f'<rect x="{x + w / 2 - 24:.0f}" y="{y - 96}" width="48" height="96" rx="20" fill="#3B2A1E" stroke="#FFFFFF" stroke-width="5"/>')
        x += w
    return "".join(out)


def canal(y, h=None, col="#3F7FA8"):
    h = h or (1960 - y)
    return (f'<rect x="-60" y="{y}" width="1200" height="20" fill="#8A8F98"/><rect x="-60" y="{y + 20}" width="1200" height="{h}" fill="{col}"/>'
            f'<g id="cn-rip">' + "".join(f'<path d="M{x} {y + 70 + (x * 7) % 260} q30 -10 60 0" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.45" stroke-linecap="round"/>'
                                         for x in range(-300, 1100, 110)) + '</g>')


def tulips(seed, y0, y1=1960, rows=("#E2443B", "#FFD45C", "#F28C28", "#E86FA6", "#B04AC9")):
    """Ladang tulip berbaris perspektif (latar depan bawah)."""
    r = random.Random(seed); out = [f'<rect x="-60" y="{y0}" width="1200" height="{y1 - y0}" fill="#4E9A4A"/>']
    y, j = y0 + 20, 0
    while y < y1:
        s = 0.6 + j * 0.18; c = rows[j % len(rows)]
        out.append(f'<rect x="-60" y="{y - 10 * s:.0f}" width="1200" height="{22 * s:.0f}" fill="{c}" opacity="0.35"/>')
        x = -40 + r.randint(0, 30)
        while x < 1120:
            out.append(f'<path d="M{x} {y} v{-26 * s:.0f}" stroke="#2F6B2F" stroke-width="{3 * s:.1f}"/>'
                       f'<path d="M{x - 10 * s:.0f} {y - 26 * s:.0f} q0 {-22 * s:.0f} {10 * s:.0f} {-24 * s:.0f} q{10 * s:.0f} {2 * s:.0f} {10 * s:.0f} {24 * s:.0f} z" fill="{c}" stroke="{NAVY}" stroke-width="{1.6 * s:.1f}"/>')
            x += 34 * s + r.randint(0, 8)
        y += 46 * s; j += 1
    return "".join(out)


def polder(y, seed=1, col=GRASS):
    """Tanah polder datar + parit lurus perspektif ke titik hilang, terisi sampai bawah layar."""
    out = [f'<rect x="-60" y="{y}" width="1200" height="{1960 - y}" fill="{col}"/>']
    for i in range(-6, 8):
        x2 = 540 + i * 380
        out.append(f'<path d="M{540 + i * 30} {y} L{x2} 1960" stroke="#5BA3D0" stroke-width="{4 + abs(i)}" opacity="0.8"/>')
    for j, yy in enumerate([y + 40, y + 110, y + 230, y + 420, y + 720]):
        out.append(f'<path d="M-60 {yy} H1140" stroke="#5BA3D0" stroke-width="{3 + j * 2}" opacity="0.5"/>')
    return "".join(out) + L.tufts(seed, y + 60, 1940, 30, "#3F8F4A")


def cows(seed, y, n=3):
    r = random.Random(seed); out = []
    for _ in range(n):
        x, s = r.randint(60, 960), r.uniform(0.5, 0.8)
        out.append(f'<g transform="translate({x} {y}) scale({s:.2f})"><rect x="-60" y="-70" width="120" height="60" rx="24" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>'
                   f'<circle cx="-20" cy="-50" r="14" fill="{NAVY}"/><circle cx="24" cy="-34" r="10" fill="{NAVY}"/>'
                   f'<rect x="54" y="-92" width="44" height="40" rx="14" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/>'
                   f'<path d="M-44 -12 V12 M-20 -12 V12 M24 -12 V12 M46 -12 V12" stroke="{NAVY}" stroke-width="7"/></g>')
    return "".join(out)


def dike_side(x0, x1, top, base, crest=60, col=DIKE):
    """Tanggul dari samping (trapesium) dengan jalan setapak di puncak."""
    m = (x0 + x1) / 2
    return (f'<path d="M{x0} {base} L{m - crest} {top} H{m + crest} L{x1} {base} Z" fill="{col}" stroke="{NAVY}" stroke-width="6" stroke-linejoin="round"/>'
            f'<rect x="{m - crest}" y="{top - 6}" width="{crest * 2}" height="14" rx="4" fill="#C9B79C" stroke="{NAVY}" stroke-width="4"/>')


def pumphouse(g, x, y, s=1.0):
    """Gedung pompa uap bata + cerobong; asap: puffs(g)."""
    bricks = "".join(f'<path d="M{-150} {-40 - j * 40} H150" stroke="#7A2E22" stroke-width="3" opacity="0.5"/>' for j in range(7))
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-150" y="-300" width="300" height="300" fill="#B5543C" stroke="{NAVY}" stroke-width="6"/>{bricks}'
            f'<path d="M-170 -300 L0 -400 L170 -300 Z" fill="#5A3A2E" stroke="{NAVY}" stroke-width="6"/>'
            f'<rect x="70" y="-520" width="54" height="200" fill="#8C3B2A" stroke="{NAVY}" stroke-width="6"/>'
            f'<path d="M-60 0 V-140 Q0 -200 60 -140 V0 Z" fill="#3B2A1E" stroke="#F2E2C4" stroke-width="6"/>'
            f'<rect x="-120" y="-250" width="60" height="70" rx="26" fill="#FFF6DA" stroke="{NAVY}" stroke-width="4"/><rect x="60" y="-250" width="60" height="70" rx="26" fill="#FFF6DA" stroke="{NAVY}" stroke-width="4"/>'
            + "".join(f'<g transform="translate(97 -530)"><circle id="{g}-p{i}" r="34" fill="#F4F4F4" opacity="0"/></g>' for i in range(4)) + '</g>')


def puffs(g, n=4, at=0.0, per=1.2, rise=260):
    return [f'tl.fromTo("#{g}-p{i}", {{ opacity: 0.9, scale: 0.5, x: 0, y: 0, transformOrigin: "50% 50%" }}, '
            f'{{ opacity: 0, scale: 2.2, x: {40 + i * 10}, y: -{rise}, duration: {per * 1.6:.2f}, repeat: Math.max(0, Math.floor((D - {at}) / {per * 1.6:.2f}) - 1), ease: "power1.out" }}, {at + i * per * 0.4:.2f});'
            for i in range(n)]


def gemaal(x, y, s=1.0):
    """Stasiun pompa listrik modern (gemaal)."""
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-200" y="-260" width="400" height="260" rx="10" fill="#E8EEF6" stroke="{NAVY}" stroke-width="6"/>'
            f'<rect x="-210" y="-290" width="420" height="40" rx="8" fill="#3E6FB8" stroke="{NAVY}" stroke-width="6"/>'
            f'<rect x="-160" y="-210" width="320" height="70" rx="6" fill="#8FD0F5" stroke="{NAVY}" stroke-width="4"/>'
            f'<circle cx="0" cy="-70" r="44" fill="{YEL}" stroke="{NAVY}" stroke-width="5"/><path d="M8 -104 L-14 -66 H6 L-6 -36 L18 -76 H-2 Z" fill="{NAVY}"/>'
            + "".join(f'<rect x="{-170 + i * 120}" y="-14" width="70" height="40" fill="#5B6B80" stroke="{NAVY}" stroke-width="4"/>' for i in range(3)) + '</g>')


def ruler(x, y0, y1, label, col=RED, side=1, fs=58, tid=None):
    """Panah ukur vertikal + label (teks di kanan/kiri)."""
    t = f' id="{tid}"' if tid else ""
    return (f'<path d="M{x} {y0} V{y1} M{x - 24} {y0} H{x + 24} M{x - 24} {y1} H{x + 24}" stroke="{col}" stroke-width="8" stroke-linecap="round"/>'
            f'<path d="M{x - 16} {y1 - 26} L{x} {y1} L{x + 16} {y1 - 26}" stroke="{col}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text{t} x="{x + side * 34}" y="{(y0 + y1) / 2 + fs * 0.35:.0f}" text-anchor="{"start" if side > 0 else "end"}" font-family="Hand" font-weight="700" font-size="{fs}" '
            f'fill="#FFFFFF" stroke="{NAVY}" stroke-width="{fs * 0.16:.0f}" paint-order="stroke fill">{label}</text>')


def sealine(x0, x1, y, text="permukaan laut", col="#FFFFFF"):
    return (f'<path d="M{x0} {y} H{x1}" stroke="{col}" stroke-width="7" stroke-dasharray="26 18" opacity="0.95"/>'
            f'<text x="{min(x1, 1050) - 10}" y="{y - 18}" text-anchor="end" font-family="Hand" font-weight="700" font-size="40" fill="#FFFFFF" stroke="{NAVY}" stroke-width="7" paint-order="stroke fill">{text}</text>')


def soil(y, layers=(("#8A6A4A", 120), ("#6E5238", 160), ("#C9A86B", 2000))):
    out, yy = [], y
    for c, h in layers:
        out.append(f'<rect x="-60" y="{yy}" width="1200" height="{h}" fill="{c}"/>')
        yy += h
    r = random.Random(int(y))
    out += [f'<circle cx="{r.randint(-40, 1120)}" cy="{r.randint(y + 20, 1940)}" r="{r.randint(5, 12)}" fill="#000" opacity="0.12"/>' for _ in range(40)]
    return "".join(out)


def runway(y, x0=-60, x1=1140):
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="90" fill="#4A5468"/>'
            + "".join(f'<rect x="{x}" y="{y + 40}" width="80" height="12" rx="4" fill="#FFFFFF"/>' for x in range(x0 + 20, x1, 160)))


# ================= ADEGAN =================
# h00/h01 — penampang yang sama (pemilik 2026-11-11: pembuka v1 membingungkan): laut kiri TINGGI | tanggul | bandara kanan RENDAH
def opening(sid):
    lab = lambda x, y, t, c="#FFFFFF", fs=76, g="": k.note(x, y, t, fs, c, 0, gid=g)
    return (L.sky(sid, "#8FCDF5", "#E8F6FF") + L.clouds(3 if sid == "h00" else 7, 3, 420, 560)
            + f'<clipPath id="{sid}-sc"><rect x="-60" y="0" width="540" height="1960"/></clipPath>'
            + f'<g clip-path="url(#{sid}-sc)">' + L.sea(f"{sid}-sea", 640, SEA, SEA2, h=1320) + '</g>'
            + dike_side(300, 660, 590, 1040) + f'<rect x="580" y="1030" width="600" height="20" fill="{GRASS}"/>'
            + runway(1040, 600, 1140) + '<rect x="380" y="1036" width="240" height="100" fill="#8A6A4A"/>' + soil(1130)
            + '<path d="M-60 640 H1140" stroke="#FFFFFF" stroke-width="7" stroke-dasharray="26 18"/>'
            + '<text x="1040" y="622" text-anchor="end" font-family="Hand" font-weight="700" font-size="40" fill="#FFFFFF" stroke="#1D3557" stroke-width="7" paint-order="stroke fill">tinggi air laut</text>'
            + lab(170, 860, "LAUT", g=f"{sid}-l1") + lab(870, 1225, "BANDARA", YEL, 64, g=f"{sid}-l2"))


art = (opening("h00") + L.plane("h00-pl", 700, 640, 0.55)
       + '<g transform="translate(1030 650)"><g id="h00-ar"><path d="M0 0 V360 M-30 330 L0 360 L30 330" stroke="#E2443B" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
k.add("h00", scene("h00", art, L.pill("h00-p", "BANDARA <b>LEBIH RENDAH DARI LAUT</b>", "✈️"),
                   [L.cam("h00-cam", 1.04, 1.0, "50%", "50%"), L.sea_js("h00-sea"),
                    'tl.fromTo("#h00-pl", { x: 0, y: 0, rotation: 6 }, { x: 170, y: 335, rotation: 0, duration: D * 0.75, ease: "power1.inOut" }, 0);',
                    'tl.fromTo("#h00-ar", { scaleY: 0, transformOrigin: "50% 0%" }, { scaleY: 1, duration: 0.6, ease: "power2.out" }, "D * 0.45");']))

om = k.om("h01-om", 590, 610, 560, [(0, dict(eye="buka", mth="tutup")), ("D * 0.6", dict(eye="lebar", brow="naik", mth="o"))], blinks=[0.6], breathe=False)
art = (opening("h01") + L.plane("h01-pl", 900, 1000, 0.42) + ruler(1050, 650, 1030, "4 m", side=-1, fs=64)
       + om.svg + k.stamp("h01-ok", 330, 1180, "KERING ✓", 300, 100, "#2A9D8F", -6, 56, fill="#FFF6E5"))
k.add("h01", scene("h01", art, L.pill("h01-p", "LAUT 4 M LEBIH TINGGI, <b>TETAP KERING</b>", "🌊"),
                   [L.pill_in("h01-p", 0), L.cam("h01-cam", 1.0, 1.05, "60%", "60%"), L.sea_js("h01-sea"), om.js, slam("#h01-ok", "D * 0.6")]))

# s01 — Om Apes di kaki tanggul, ombak memercik di baliknya
om = k.om("s01-om", 300, 720, 1100, [(0, dict(eye="buka", brow="naik", mth="tutup")), ("D * 0.35", KAGET)], blinks=[], breathe=False)
spray = "".join(f'<g transform="translate({200 + i * 150} 760)"><g id="s01-sp{i}"><path d="M0 0 q-30 -90 10 -150 q20 60 40 10 q10 70 -50 140z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="5"/></g></g>' for i in range(5))
art = (L.sky("s01", "#8EB8D8", "#DCEBF5") + L.clouds(11, 3, 380, 560, "#F2F6FA")
       + L.sea("s01-sea", 640, SEA, SEA2, h=200) + spray
       + f'<path d="M-60 780 Q540 740 1140 780 V1960 H-60 Z" fill="{DIKE}" stroke="{NAVY}" stroke-width="6"/>'
       + '<rect x="-60" y="760" width="1200" height="26" fill="#C9B79C" opacity="0.9"/>'
       + L.tufts(5, 820, 1940, 40, "#3F8F4A") + om.svg + k.note(860, 980, "?", 220, RED, 10, gid="s01-q"))
k.add("s01", scene("s01", art, L.pill("s01-p", "KOK AIRNYA <b>NGGAK MASUK?</b>", "🤔"),
                   [L.pill_in("s01-p", 0.05), L.sea_js("s01-sea", 2), om.js, L.cam("s01-cam", 1.0, 1.06, "40%", "50%")]
                   + [f'tl.fromTo("#s01-sp{i}", {{ scale: 0, opacity: 0, transformOrigin: "50% 100%" }}, {{ scale: 1.2, opacity: 1, duration: 0.35, yoyo: true, repeat: 1, ease: "power2.out" }}, {0.2 + i * 0.12:.2f});' for i in range(5)]
                   + [slam("#s01-q", "D * 0.4", 1.8)]))

# g01 — terminal Amsterdam: Om Apes pakai pelampung, orang lain santai
om = k.om("g01-om", 80, 560, 1000, [(0, dict(eye="lebar", brow="naik", mth="o")), ("D * 0.45", dict(eye="lebar", brow="naik", mth="senyum", sweat=True))], blinks=[0.5], breathe=True)
om = ring_on(om, "g01-om", [1])
w1, j1 = L.walker("g01-a", 1180, -200, 1240, 380, "#2A9D8F", "#F2C9A0", "biasa", carry=L.suitcase("#E76F51"))
w2, j2 = L.walker("g01-b", -160, 1200, 1300, 420, "#577590", "#C68B5E", "senyum", at=0.6, carry=L.suitcase("#F4A261"))
board = (f'<g transform="translate(600 430)"><rect width="420" height="200" rx="14" fill="#1B1B1B" stroke="{NAVY}" stroke-width="6"/>'
         f'<text x="210" y="80" text-anchor="middle" font-family="Hand" font-weight="700" font-size="54" fill="#FFD45C">AMSTERDAM</text>'
         f'<text x="210" y="150" text-anchor="middle" font-family="Hand" font-weight="700" font-size="40" fill="#9FE2BF">ARRIVAL ✓</text></g>')
art = (L.room("#E9EEF4", "#B8C4D4", 1180, tiles=("#B8C4D4", "#A9B6C8")) + L.window(40, 680, 1000, 420, "#8FD0F5", "#FFFFFF")
       + f'<rect x="56" y="1000" width="968" height="84" fill="{GRASS}"/>' + runway(1040, 56, 1024)
       + f'<g transform="translate(0 0)"><g id="g01-pl">{L.plane("g01-pl0", 640, 1000, 0.5)}</g></g>' + board
       + w1 + om.svg + w2)
k.add("g01", scene("g01", art, L.pill("g01-p", "AMSTERDAM, <b>BELANDA</b>", "📍"),
                   [L.pill_in("g01-p"), L.cam("g01-cam", 1.0, 1.05, "30%", "60%"), L.drift("#g01-pl", -500), om.js] + j1 + j2))

# s02 — kilas balik sepia: danau dengan perahu layar
boat = lambda g, x, y, s: (f'<g transform="translate({x} {y}) scale({s})"><g id="{g}"><path d="M-80 0 H80 L56 34 H-56 Z" fill="#6B4A2E" stroke="#3B2A1E" stroke-width="5"/>'
                           f'<path d="M0 0 V-170 L80 -20 Z" fill="#F3E3C3" stroke="#3B2A1E" stroke-width="5"/><path d="M-6 -10 V-140 L-70 -20 Z" fill="#E8D2A8" stroke="#3B2A1E" stroke-width="5"/></g></g>')
art = (L.sky("s02", "#E9D6B0", "#F6ECD6") + L.clouds(13, 3, 420, 620, "#FFF8EA") + L.sun(800, 560, 70, "#F2C98A")
       + '<path d="M-60 820 Q300 790 620 812 T1140 800 V860 H-60 Z" fill="#B59A6E"/>' + L.windmill("s02-wm", 900, 840, 0.55, "#7A5A3A", "#5A4636", "#F3E3C3")
       + L.sea("s02-lake", 850, "#9DB7B0", "#7E9C96", foam="#F3E3C3", h=1110)
       + boat("s02-b1", 260, 1020, 0.9) + boat("s02-b2", 700, 1180, 1.2) + boat("s02-b3", 520, 900, 0.5)
       + '<rect x="-60" y="-60" width="1200" height="2040" fill="#7A5A3A" opacity="0.10"/>'
       + k.stamp("s02-st", 300, 620, "DULU", 300, 120, "#7A3B2E", -8, 76, fill="#F6ECD6"))
k.add("s02", scene("s02", art, L.pill("s02-p", "DULU: <b>DANAU</b>", "⛵"),
                   [L.pill_in("s02-p"), L.cam("s02-cam", 1.05, 1.0), L.sea_js("s02-lake", 0.5), L.spin("#s02-wm-sl", 0.6),
                    L.drift("#s02-b1", 180), L.drift("#s02-b2", -140), L.drift("#s02-b3", 90), L.bob("#s02-b2", 6, 0.6), slam("#s02-st", 0.3)]))

# s03 — 1849: tiga pompa uap menyedot danau sampai kering
art = (L.sky("s03", "#C9D6E2", "#F2EEE4") + L.clouds(17, 3, 400, 560)
       + '<path d="M-60 900 H1140 V1960 H-60 Z" fill="#B9A27A"/>' + L.tufts(9, 920, 1940, 20, "#7C8A4A")
       + pumphouse("s03-ph1", 190, 900, 0.62) + pumphouse("s03-ph2", 540, 880, 0.72) + pumphouse("s03-ph3", 890, 900, 0.62)
       + f'<g id="s03-lk">{L.sea("s03-lake", 960, "#7FB2C9", "#5E92AD", h=1000)}</g>'
       + k.stamp("s03-st", 760, 500, "1849", 280, 110, RED, -8, 72, fill="#FFF6E5")
       + '<g transform="translate(130 1180)"><g id="s03-dr"><path d="M0 0 H820" stroke="#FFFFFF" stroke-width="10" stroke-dasharray="30 20"/></g></g>')
k.add("s03", scene("s03", art, L.pill("s03-p", "DISEDOT <b>SAMPAI KERING</b>", "💨"),
                   [L.pill_in("s03-p"), L.cam("s03-cam", 1.0, 1.05, "50%", "40%"), slam("#s03-st", 0.3), L.sea_js("s03-lake", 0.5),
                    'tl.fromTo("#s03-lk", { y: 0 }, { y: 760, duration: D * 0.85, ease: "power1.inOut" }, 0.4);', 'tl.set("#s03-dr", { opacity: 0 }, 0);']
                   + puffs("s03-ph1", 4, 0.1) + puffs("s03-ph2", 4, 0.3) + puffs("s03-ph3", 4, 0.5)))

# s04 — peta: seperempat Belanda di bawah permukaan laut (ilustrasi perkiraan)
M = json.loads((HERE / "nl_map.json").read_text())
MS, MX, MY = 0.86, 250, 400
proj = lambda lon, lat: ((lon - M["lon0"]) * M["k"] * M["s"], (M["lat1"] - lat) * M["s"])
zone = [[(3.9, 51.85), (4.3, 52.95), (4.75, 53.0), (5.1, 52.62), (5.4, 52.66), (5.85, 52.85), (5.95, 52.45), (5.35, 52.22), (5.0, 51.95), (4.6, 51.72), (4.1, 51.66)],
        [(5.2, 53.0), (5.5, 53.45), (7.1, 53.4), (7.25, 53.12), (6.5, 53.08), (5.8, 53.02)]]
zp = "".join("M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in map(lambda p: proj(*p), z)) + " Z" for z in zone)
land = "".join(f'<path d="{d}"/>' for d in M["paths"])
nlmap = (f'<g transform="translate({MX} {MY}) scale({MS})"><defs><clipPath id="s04-clip">{land}</clipPath></defs>'
         f'<g fill="#F3E6C8" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round">{land}</g>'
         f'<g clip-path="url(#s04-clip)"><g id="s04-z"><path d="{zp}" fill="#2B6CB0" opacity="0.85"/>'
         + "".join(f'<path d="M{x} -40 L{x - 300} 1000" stroke="#FFFFFF" stroke-width="6" opacity="0.35"/>' for x in range(0, 1100, 40)) + '</g></g>'
         f'<g fill="none" stroke="{NAVY}" stroke-width="7" stroke-linejoin="round">{land}</g></g>')
nb = "".join(f'<path d="{d}"/>' for d in M["neighbors"])
art = (f'<rect x="-60" y="-60" width="1200" height="2040" fill="#8EC5E8"/>'
       + "".join(f'<path d="M{-60 + (j % 2) * 60} {y} q30 -12 60 0' + " t60 0" * 21 + '" stroke="#FFFFFF" stroke-width="4" fill="none" opacity="0.35"/>' for j, y in enumerate(range(80, 1960, 90)))
       + f'<g transform="translate({MX} {MY}) scale({MS})"><g fill="#E6DCC4" stroke="#B9A98A" stroke-width="5" stroke-linejoin="round">{nb}</g></g>'
       + nlmap
       + '<g transform="translate(40 1170)"><g id="s04-lg"><rect width="430" height="100" rx="20" fill="#FFFFFF" stroke="#1D3557" stroke-width="5"/>'
         '<rect x="24" y="20" width="60" height="60" rx="8" fill="#2B6CB0"/><text x="104" y="66" font-family="Hand" font-weight="700" font-size="44" fill="#1D3557">di bawah laut</text></g></g>'
       + k.note(940, 1180, "1/4", 150, YEL, -8, gid="s04-q") + k.note(1040, 1262, "ilustrasi perkiraan", 30, "#FFFFFF", 0, anchor="end"))
k.add("s04", scene("s04", art, L.pill("s04-p", "SEPEREMPAT NEGARA <b>DI BAWAH LAUT</b>", "🗺️"),
                   [L.pill_in("s04-p"), L.cam("s04-cam", 1.0, 1.05, "40%", "45%"),
                    'tl.fromTo("#s04-z", { opacity: 0 }, { opacity: 1, duration: 0.6, ease: "power1.out" }, "D * 0.3");',
                    pop("#s04-lg", "D * 0.4"), slam("#s04-q", "D * 0.55")]))


# s05/s06 — diagram penampang: laut | tanggul | tanah rendah
def section(sid, dike_id=True):
    houses = "".join(f'<g transform="translate({x} 1000)"><rect x="-50" y="-80" width="100" height="80" fill="{c}" stroke="{NAVY}" stroke-width="5"/>'
                     f'<path d="M-62 -80 L0 -140 L62 -80 Z" fill="#9C3D2E" stroke="{NAVY}" stroke-width="5"/><rect x="-14" y="-44" width="28" height="44" fill="#3B2A1E"/></g>'
                     for x, c in ((720, "#F3E6C8"), (900, "#E8DCC4")))
    dk = f'<g id="{sid}-dk">{dike_side(300, 640, 620, 1000)}</g>'
    return (L.sky(sid, "#9FD6F7", "#EAF6FF") + f'<rect x="-60" y="680" width="420" height="1300" fill="{SEA2}"/>' + L.sea(f"{sid}-sea", 680, SEA, SEA2, h=1300)
            + f'<rect x="560" y="992" width="600" height="20" fill="{GRASS}"/>' + soil(1010, (("#6FA85A", 30), ("#8A6A4A", 140), ("#6E5238", 180), ("#C9A86B", 1000)))
            + houses + cows(5, 990, 2).replace("translate(", "translate(", 1) + dk
            + sealine(-60, 1140, 680, "laut"))


art = (section("s05") + k.note(150, 900, "LAUT", 70, "#FFFFFF", 0, gid="s05-l1")
       + k.note(470, 560, "TANGGUL", 70, YEL, -4, gid="s05-l2") + k.note(850, 1180, "TANAH", 70, "#FFFFFF", 0, gid="s05-l3"))
k.add("s05", scene("s05", art, L.pill("s05-p", "TANGGUL = <b>DINDING PENAHAN LAUT</b>", "🧱"),
                   [L.pill_in("s05-p"), L.cam("s05-cam", 1.04, 1.0), L.sea_js("s05-sea"),
                    'tl.fromTo("#s05-dk", { scaleY: 0.25, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 0.7, ease: "back.out(1.6)" }, "D * 0.2");',
                    pop("#s05-l1", 0.3), pop("#s05-l2", "D * 0.35"), pop("#s05-l3", "D * 0.55")]))

rn_svg, rn_js = L.rain("s06-rn", 6, 30, 380, 1000)
seep = "".join(f'<g transform="translate({480 + i * 60} {1060 + i * 30})"><g id="s06-sp{i}"><path d="M0 0 q30 -10 60 -40" stroke="#5BA3D0" stroke-width="10" fill="none" stroke-linecap="round"/></g></g>' for i in range(3))
SUN = ('<g id="s06-sun">' + L.sun(860, 470, 60) + '</g><g id="s06-moon" opacity="0"><circle cx="860" cy="470" r="60" fill="#F4F1DE"/>'
       '<circle cx="886" cy="450" r="54" fill="#9FD6F7"/></g>')
pump = (f'<g transform="translate(600 900)"><rect x="-40" y="-60" width="80" height="60" rx="10" fill="#5B6B80" stroke="{NAVY}" stroke-width="5"/>'
        f'<path d="M0 -60 Q-60 -260 -280 -230" stroke="#5B6B80" stroke-width="22" fill="none"/></g>'
        f'<path id="s06-jet" d="M320 670 Q240 700 200 800" stroke="#BFE3FF" stroke-width="18" fill="none" stroke-linecap="round" stroke-dasharray="30 20"/>')
art = section("s06") + SUN + '<rect id="s06-night" x="-60" y="-60" width="1200" height="2040" fill="#14213D" opacity="0"/>' + rn_svg + seep + pump + k.note(760, 1180, "dipompa keluar", 56, YEL, -4, gid="s06-n")
k.add("s06", scene("s06", art, L.pill("s06-p", "AIR MASUK → <b>DIPOMPA KELUAR</b>", "💧"),
                   [L.pill_in("s06-p"), L.cam("s06-cam", 1.0, 1.04), L.sea_js("s06-sea")] + rn_js
                   + [slide(f"#s06-sp{i}", 0.3 + i * 0.2, -30, 20) for i in range(3)]
                   + ['tl.fromTo("#s06-jet", { strokeDashoffset: 0 }, { strokeDashoffset: -400, duration: D, ease: "none" }, 0);',
                      pop("#s06-n", "D * 0.45"),
                      'tl.to("#s06-sun", { opacity: 0, duration: 0.3 }, "D * 0.6"); tl.to("#s06-moon", { opacity: 1, duration: 0.3 }, "D * 0.6");',
                      'tl.to("#s06-night", { opacity: 0.3, duration: 0.4 }, "D * 0.6");']))

# s07 — dulu kincir angin, sekarang pompa listrik
bd, bj = L.birds("s07-bd", 3, 3, 420, 560)
art = (L.sky("s07", "#8FCBF2", "#F3FAFF") + L.clouds(19, 4, 380, 620) + bd
       + f'<path d="M-60 900 H1140 V960 H-60 Z" fill="{GRASS2}"/>' + canal(930, 60, "#5BA3D0")
       + f'<g id="s07-old">{L.windmill("s07-wm", 540, 960, 1.15)}</g>'
       + f'<g id="s07-new" opacity="0">{gemaal(540, 960, 1.15)}</g>'
       + tulips(21, 990) + k.stamp("s07-st", 830, 500, "DULU", 240, 100, "#7A3B2E", -8, 62, fill="#FFF6E5")
       + f'<g id="s07-st2" opacity="0">{k.stamp("s07-stn", 820, 500, "SEKARANG", 330, 100, "#2A9D8F", -6, 58, fill="#FFF6E5")}</g>')
k.add("s07", scene("s07", art, L.pill("s07-p", "KINCIR ANGIN → <b>POMPA LISTRIK</b>", "⚡"),
                   [L.pill_in("s07-p"), L.cam("s07-cam", 1.0, 1.05, "50%", "50%"), L.spin("#s07-wm-sl", 1.2), L.drift("#s07-bd", 700, -40)] + bj
                   + [slam("#s07-st", 0.2),
                      'tl.to("#s07-old", { opacity: 0, duration: 0.25 }, "D * 0.5"); tl.fromTo("#s07-new", { opacity: 0, scale: 0.85, transformOrigin: "50% 100%" }, { opacity: 1, scale: 1, duration: 0.35, ease: "back.out(2)" }, "D * 0.5");',
                      'tl.to("#s07-st", { opacity: 0, duration: 0.15 }, "D * 0.5"); tl.set("#s07-st2", { opacity: 1 }, "D * 0.5");', slam("#s07-stn", "D * 0.5")]))

# s08 — jalan kanal: yang bayar warganya (pajak dewan air)
om = k.om("s08-om", 600, 560, 960, [(0, dict(eye="buka", brow="naik", mth="tutup")), ("D * 0.5", dict(eye="lebar", brow="naik", mth="o"))], blinks=[0.4], breathe=True)
cyc = (f'<g transform="translate(0 0)"><circle cx="-40" cy="0" r="40" fill="none" stroke="{NAVY}" stroke-width="7"/><circle cx="60" cy="0" r="40" fill="none" stroke="{NAVY}" stroke-width="7"/>'
       f'<path d="M-40 0 L0 -50 H44 L60 0 M0 -50 L10 0" stroke="{NAVY}" stroke-width="7" fill="none"/></g>')
w1, j1 = L.walker("s08-a", -200, 700, 1010, 300, "#E76F51", "#F2C9A0", "senyum", carry=cyc)
env = lambda g, x, y, r: (f'<g transform="translate({x} {y}) rotate({r})"><g id="{g}"><rect x="-120" y="-76" width="240" height="152" rx="12" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>'
                          f'<path d="M-120 -76 L0 10 L120 -76" stroke="{NAVY}" stroke-width="6" fill="none"/>'
                          f'<rect x="-104" y="24" width="208" height="40" rx="6" fill="#3E6FB8"/><text x="0" y="56" text-anchor="middle" font-family="Hand" font-weight="700" font-size="32" fill="#FFFFFF">PAJAK AIR</text></g></g>')
coins = "".join(f'<g transform="translate({300 + i * 70} 900)"><g id="s08-c{i}"><circle r="34" fill="#F5C518" stroke="{NAVY}" stroke-width="5"/>'
                f'<text y="14" text-anchor="middle" font-family="Hand" font-weight="700" font-size="40" fill="{NAVY}">€</text></g></g>' for i in range(4))
art = (L.sky("s08", "#BFE3F5", "#F6FBFF") + L.clouds(23, 3, 380, 520)
       + gables(31, -40, 1020, 7, 420, 560, 1.0) + '<rect x="-60" y="1020" width="1200" height="40" fill="#B9A48A"/>' + w1
       + canal(1060) + om.svg + env("s08-e", 330, 700, -8) + coins)
k.add("s08", scene("s08", art, L.pill("s08-p", "YANG BAYAR: <b>WARGANYA</b>", "💶"),
                   [L.pill_in("s08-p"), L.cam("s08-cam", 1.0, 1.05, "40%", "50%"), L.drift("#cn-rip", 120), om.js, pop("#s08-e", "D * 0.25", "back.out(2)", 0.4)]
                   + j1 + [f'tl.fromTo("#s08-c{i}", {{ y: -400, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.4, ease: "bounce.out" }}, "D * 0.5 + {i * 0.15:.2f}");' for i in range(4)]))

# s09 — 1953: badai besar + air pasang (tanpa lelucon, tanpa Om Apes)
rn_svg, rn_js = L.rain("s09-rn", 7, 50, 300, 1900, "#C9D6E2")
art = (L.sky("s09", "#1E2638", "#3A4660") + L.clouds(29, 6, 300, 600, "#4A5670", 1)
       + '<rect id="s09-fl" x="-60" y="-60" width="1200" height="2040" fill="#FFFFFF" opacity="0"/>'
       + '<path id="s09-bolt" d="M760 330 L700 520 H760 L690 720" stroke="#FFF6A8" stroke-width="12" fill="none" opacity="0" stroke-linejoin="round"/>'
       + f'<g id="s09-sw">{L.sea("s09-sea", 760, "#2E5A80", "#1F3F5E", "#DCE6F2", h=1300)}</g>'
       + dike_side(560, 1140, 820, 1400, 60, "#4C7F45")
       + f'<path d="M820 1060 H1140 V1960 H820 Z" fill="#3D6438"/>'
       + "".join(f'<g transform="translate({x} 1060)"><rect x="-40" y="-60" width="80" height="60" fill="#2F3A4C"/><path d="M-50 -60 L0 -110 L50 -60 Z" fill="#26313F"/>'
                 f'<rect x="-10" y="-40" width="20" height="24" fill="#FFD45C" opacity="0.8"/></g>' for x in (900, 1040))
       + rn_svg + k.stamp("s09-st", 270, 520, "1953", 300, 120, "#E2443B", -8, 80, fill="#1E2638"))
k.add("s09", scene("s09", art, L.pill("s09-p", "1953: <b>BADAI + AIR PASANG</b>", "🌩️"),
                   [L.pill_in("s09-p"), L.cam("s09-cam", 1.0, 1.06, "60%", "50%"), L.sea_js("s09-sea", 3), slam("#s09-st", 0.4),
                    'tl.fromTo("#s09-sw", { y: 120 }, { y: -80, duration: D, ease: "power1.in" }, 0);',
                    'tl.fromTo("#s09-fl", { opacity: 0 }, { opacity: 0.55, duration: 0.08, yoyo: true, repeat: 3 }, "D * 0.35");',
                    'tl.fromTo("#s09-bolt", { opacity: 0 }, { opacity: 1, duration: 0.08, yoyo: true, repeat: 3 }, "D * 0.35");',
                    'tl.fromTo("#s09-fl", { opacity: 0 }, { opacity: 0.4, duration: 0.08, yoyo: true, repeat: 1, immediateRender: false }, "D * 0.75");'] + rn_js))

# s10 — tanggul jebol; 1.836 orang meninggal (hening, hormat)
art = (L.sky("s10", "#1A2030", "#2E3850") + f'<g>{L.sea("s10-sea", 700, "#2E5A80", "#1F3F5E", "#DCE6F2", h=1300)}</g>'
       + dike_side(300, 820, 640, 1060, 60, "#3E6A3A")
       + '<path id="s10-cr" d="M560 640 L540 720 L580 800 L530 900 L570 1000" stroke="#1B1B1B" stroke-width="12" fill="none" stroke-linecap="round"/>'
       + '<g transform="translate(560 640)"><g id="s10-gap"><path d="M-60 0 L60 0 L120 420 L-120 420 Z" fill="#2E5A80"/></g></g>'
       + f'<path d="M-60 1060 H1140 V1960 H-60 Z" fill="#2B3A2E"/>'
       + '<g transform="translate(560 1060)"><g id="s10-fw"><path d="M-140 0 L140 0 L640 900 L-640 900 Z" fill="#2E5A80" opacity="0.9"/></g></g>'
       + "".join(f'<g transform="translate({x} 1100)"><rect x="-40" y="-60" width="80" height="60" fill="#3A4558"/><path d="M-50 -60 L0 -110 L50 -60 Z" fill="#2E3850"/></g>' for x in (140, 900, 1000))
       + '<rect id="s10-dim" x="-60" y="-60" width="1200" height="2040" fill="#0E1220" opacity="0"/>'
       + '<g id="s10-num" opacity="0"><text x="540" y="860" text-anchor="middle" font-family="Jakarta, sans-serif" font-weight="800" font-size="200" fill="#FFFFFF">1.836</text>'
         '<text x="540" y="960" text-anchor="middle" font-family="Hand" font-weight="700" font-size="60" fill="#DCE6F2">orang meninggal</text></g>')
k.add("s10", scene("s10", art, L.pill("s10-p", "BANJIR BESAR <b>1953</b>", "🕯️"),
                   [L.pill_in("s10-p"), L.sea_js("s10-sea", 2), k.draw("#s10-cr", 0.1, 0.5),
                    'tl.fromTo("#s10-gap", { scaleY: 0, transformOrigin: "50% 0%" }, { scaleY: 1, duration: 0.6, ease: "power2.in" }, 0.6);',
                    'tl.fromTo("#s10-fw", { scaleY: 0, scaleX: 0.3, transformOrigin: "50% 0%" }, { scaleY: 1, scaleX: 1, duration: 1.2, ease: "power1.out" }, 1.0);',
                    'tl.to("#s10-dim", { opacity: 0.82, duration: 0.6 }, "D * 0.45");', 'tl.to("#s10-num", { opacity: 1, duration: 0.6 }, "D * 0.5");']))

# s11 — pintu laut raksasa (tampak atas): dua gerbang menutup sendiri; pembanding 2 lapangan bola
GL = 320


def gate(g, hx, hy, rot0):
    arm = (f'<path d="M0 0 L{GL} -40 L{GL} 40 Z" fill="none" stroke="#C9D3E0" stroke-width="10" stroke-linejoin="round"/>'
           f'<path d="M0 0 L{GL} 0" stroke="#C9D3E0" stroke-width="8"/>' + "".join(f'<path d="M{GL * t:.0f} {-40 * t:.0f} L{GL * t:.0f} {40 * t:.0f}" stroke="#C9D3E0" stroke-width="6"/>' for t in (0.3, 0.55, 0.8))
           + f'<path d="M{GL} -70 Q{GL + 36} 0 {GL} 70" stroke="#FFFFFF" stroke-width="30" fill="none" stroke-linecap="round"/>'
           f'<path d="M{GL} -70 Q{GL + 36} 0 {GL} 70" stroke="{NAVY}" stroke-width="6" fill="none"/>')
    return f'<g transform="translate({hx} {hy})"><g id="{g}">{arm}<circle r="26" fill="{YEL}" stroke="{NAVY}" stroke-width="6"/></g></g>'


ship = lambda g, x, y: (f'<g transform="translate({x} {y})"><g id="{g}"><path d="M0 -36 H200 L240 0 L200 36 H0 Z" fill="#E2443B" stroke="{NAVY}" stroke-width="5"/>'
                        f'<rect x="20" y="-24" width="120" height="48" fill="#F4A261" stroke="{NAVY}" stroke-width="4"/></g></g>')
field = lambda x, y, w, h: (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#3FA34D" stroke="#FFFFFF" stroke-width="5"/>'
                            f'<path d="M{x + w / 2} {y} V{y + h}" stroke="#FFFFFF" stroke-width="4"/><circle cx="{x + w / 2}" cy="{y + h / 2}" r="{h * 0.2:.0f}" fill="none" stroke="#FFFFFF" stroke-width="4"/>')
art = (f'<rect x="-60" y="-60" width="1200" height="2040" fill="#8DBF6A"/>' + L.tufts(41, 1250, 1940, 30, "#5E8C3A")
       + '<rect x="-60" y="440" width="1200" height="660" fill="#4E8FC7"/>'
       + '<g id="s11-rip">' + "".join(f'<path d="M{x} {480 + (x * 13) % 590} q30 -10 60 0" stroke="#FFFFFF" stroke-width="5" fill="none" opacity="0.5"/>' for x in range(-300, 1100, 70)) + '</g>'
       + ship("s11-sh", -260, 770)
       + gate("s11-g1", 160, 440, 0) + gate("s11-g2", 160, 1100, 0)
       + field(160, 1130, 160, 105) + field(320, 1130, 160, 105)
       + '<text x="1000" y="520" text-anchor="end" font-family="Hand" font-weight="700" font-size="48" fill="#FFFFFF" stroke="#1D3557" stroke-width="8" paint-order="stroke fill">laut →</text>'
       + k.note(510, 1205, "= 2 lapangan bola", 50, YEL, -2, gid="s11-n", anchor="start")
       + k.stamp("s11-auto", 760, 680, "OTOMATIS", 330, 100, "#2A9D8F", -6, 56, fill="#FFF6E5"))
k.add("s11", scene("s11", art, L.pill("s11-p", "PINTU LAUT <b>MENUTUP SENDIRI</b>", "🚪"),
                   [L.pill_in("s11-p"), L.cam("s11-cam", 1.04, 1.0, "40%", "50%"), L.drift("#s11-rip", 160),
                    'tl.fromTo("#s11-sh", { x: 0 }, { x: 1500, duration: D * 0.45, ease: "none" }, 0);',
                    pop("#s11-n", "D * 0.25"),
                    'tl.fromTo("#s11-g1", { rotation: 0, transformOrigin: "26px 70px" }, { rotation: 90, duration: D * 0.3, ease: "power1.inOut" }, "D * 0.55");',
                    'tl.fromTo("#s11-g2", { rotation: 0, transformOrigin: "26px 70px" }, { rotation: -90, duration: D * 0.3, ease: "power1.inOut" }, "D * 0.55");',
                    slam("#s11-auto", "D * 0.86")]))

# s12 — penampang: air disedot terus → tanah gambut menyusut, rumah ikut turun
house = (f'<g transform="translate(560 900)"><g id="s12-h"><rect x="-150" y="-180" width="300" height="180" fill="#E8DCC4" stroke="{NAVY}" stroke-width="6"/>'
         f'<path d="M-176 -180 L0 -300 L176 -180 Z" fill="#9C3D2E" stroke="{NAVY}" stroke-width="6"/><rect x="-30" y="-100" width="60" height="100" fill="#3B2A1E"/>'
         f'<rect x="-120" y="-150" width="60" height="50" fill="#FFF6DA" stroke="{NAVY}" stroke-width="4"/><rect x="60" y="-150" width="60" height="50" fill="#FFF6DA" stroke="{NAVY}" stroke-width="4"/></g></g>')
art = (L.sky("s12", "#A9D8F5", "#EEF8FF") + L.clouds(43, 3, 380, 560)
       + '<rect x="-60" y="1100" width="1200" height="900" fill="#C9A86B"/>' + L.tufts(47, 1500, 1940, 16, "#A88A55")
       + '<g transform="translate(0 1100)"><g id="s12-peat"><rect x="-60" y="-200" width="1200" height="200" fill="#6E5238"/>'
         '<rect x="-60" y="-200" width="1200" height="24" fill="#6FA85A"/>' + "".join(f'<circle cx="{x}" cy="{-60 - (x * 7) % 100}" r="8" fill="#000" opacity="0.15"/>' for x in range(0, 1100, 70)) + '</g></g>'
       + house + '<path d="M80 900 H1000" stroke="#FFFFFF" stroke-width="6" stroke-dasharray="20 14" opacity="0.9"/>'
       + '<text x="90" y="880" font-family="Hand" font-weight="700" font-size="40" fill="#FFFFFF" stroke="#1D3557" stroke-width="7" paint-order="stroke fill">dulu</text>'
       + f'<g transform="translate(940 1060)"><rect x="-50" y="-60" width="100" height="60" rx="10" fill="#5B6B80" stroke="{NAVY}" stroke-width="5"/>'
         f'<path id="s12-jet" d="M0 -60 Q0 -200 120 -220" stroke="#5BA3D0" stroke-width="16" fill="none" stroke-dasharray="26 16" stroke-linecap="round"/></g>'
       + f'<g transform="translate(860 920)"><g id="s12-ar"><path d="M0 0 V140 M-30 110 L0 140 L30 110" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>'
       + k.note(360, 1220, "tanah gambut", 50, "#FFFFFF", 0, gid="s12-l"))
k.add("s12", scene("s12", art, L.pill("s12-p", "DISEDOT TERUS → <b>TANAH TURUN</b>", "⬇️"),
                   [L.pill_in("s12-p"), L.cam("s12-cam", 1.0, 1.05, "50%", "60%"),
                    'tl.fromTo("#s12-jet", { strokeDashoffset: 0 }, { strokeDashoffset: -300, duration: D, ease: "none" }, 0);',
                    'tl.fromTo("#s12-peat", { scaleY: 1, transformOrigin: "50% 100%" }, { scaleY: 0.55, duration: D * 0.7, ease: "power1.inOut" }, "D * 0.25");',
                    'tl.fromTo("#s12-h", { y: 0 }, { y: 90, duration: D * 0.7, ease: "power1.inOut" }, "D * 0.25");',
                    pop("#s12-ar", "D * 0.3"), L.bob("#s12-ar", 10, 0.3, 1.0)]))

# s13 — lingkaran: makin turun, makin dipompa
art = (L.grid_bg("#E8833A")
       + '<g transform="translate(540 820)"><g id="s13-cy"><circle r="300" fill="none" stroke="#FFFFFF" stroke-width="22" stroke-dasharray="560 382"/>'
         '<path d="M250 -190 L300 -110 L210 -110 Z" fill="#FFFFFF" transform="rotate(8)"/><path d="M-250 190 L-300 110 L-210 110 Z" fill="#FFFFFF" transform="rotate(8)"/></g></g>'
       + '<g transform="translate(540 560)"><g id="s13-a"><circle r="110" fill="#FFFFFF" stroke="#1D3557" stroke-width="7"/><text y="40" text-anchor="middle" font-size="110">💧</text></g></g>'
       + '<g transform="translate(540 1080)"><g id="s13-b"><circle r="110" fill="#FFFFFF" stroke="#1D3557" stroke-width="7"/><text y="40" text-anchor="middle" font-size="110">⬇️</text></g></g>'
       + k.note(820, 590, "pompa", 60, YEL, 0) + k.note(250, 1110, "tanah turun", 60, YEL, 0)
       + '<rect x="-60" y="1400" width="1200" height="600" fill="#D9702B" opacity="0.6"/>')
k.add("s13", scene("s13", art, L.pill("s13-p", "MAKIN TURUN, <b>MAKIN DIPOMPA</b>", "🔁"),
                   [L.pill_in("s13-p", 0.05), 'tl.fromTo("#s13-cy", { rotation: 0, transformOrigin: "50% 50%" }, { rotation: 300, duration: D, ease: "none" }, 0);',
                    pop("#s13-a", 0.1), pop("#s13-b", 0.5)]))

# s14 — senja di tanggul: kering karena dijaga (Om Apes lepas pelampung)
om = k.om("s14-om", 70, 600, 1000, [(0, dict(mth="tutup", brow="naik")), ("D * 0.45", dict(mth="senyum", eye="tutup"))], blinks=[0.3], breathe=True)
om = ring_on(om, "s14-om", [0])
bd, bj = L.birds("s14-bd", 7, 4, 420, 600, "#5A3A4E")
art = (L.sky("s14", "#F08A5D", "#FFD6A5") + L.sun(700, 760, 130, "#FFE3A3") + bd
       + L.windmill("s14-w1", 160, 880, 0.55, "#5A3A2E", "#3B2A2E", "#FCE7D2") + L.windmill("s14-w2", 860, 860, 0.7, "#5A3A2E", "#3B2A2E", "#FCE7D2")
       + L.windmill("s14-w3", 1010, 900, 0.4, "#5A3A2E", "#3B2A2E", "#FCE7D2")
       + f'<path d="M-60 880 Q540 850 1140 880 V940 H-60 Z" fill="#6B8E4E"/>' + tulips(53, 930)
       + L.bean("s14-b1", 620, 1180, 380, "#3E6FB8", "#F2C9A0", "senyum") + L.bean("s14-b2", 800, 1200, 420, "#E2443B", "#E8B48A", "senyum", hat="#1D3557")
       + om.svg)
k.add("s14", scene("s14", art, L.pill("s14-p", "KERING KARENA <b>DIJAGA</b>", "💡"),
                   [L.pill_in("s14-p"), L.cam("s14-cam", 1.0, 1.05, "40%", "50%"), L.spin("#s14-w1-sl", 1), L.spin("#s14-w2-sl", 0.8), L.spin("#s14-w3-sl", 1.2),
                    L.drift("#s14-bd", 800, -60), om.js] + bj))

# s15 — Jakarta Utara: tanah turun ±11 cm/tahun karena air tanah disedot (situasi, bukan menyindir)
om = k.om("s15-om", 620, 640, 900, [(0, dict(eye="buka", brow="naik", mth="tutup")), ("D * 0.55", dict(eye="buka", brow="sedih", mth="tutup"))], blinks=[0.6], breathe=True)
kampung = "".join(f'<g transform="translate({x} 1000)"><rect x="-90" y="-200" width="180" height="200" fill="{c}" stroke="{NAVY}" stroke-width="5"/>'
                  f'<path d="M-110 -200 L0 -280 L110 -200 Z" fill="#B5543C" stroke="{NAVY}" stroke-width="5"/>'
                  f'<rect x="-30" y="-110" width="60" height="110" fill="#5A3A2E"/><rect x="-80" y="-170" width="40" height="40" fill="#FFF6DA" stroke="{NAVY}" stroke-width="3"/>'
                  f'<path d="M-100 0 V-50 M-60 0 V-50 M60 0 V-50 M100 0 V-50 M-100 -40 H-30 M30 -40 H100" stroke="#6B6B6B" stroke-width="7"/></g>'
                  for x, c in ((120, "#F2D16B"), (340, "#8FC1E3"), (560, "#F4A6A0")))
art = (L.sky("s15", "#B8DDF2", "#F4FAFF") + L.clouds(59, 3, 380, 520)
       + L.skyline(61, 800, 6, 160, 320, far=True) + kampung
       + f'<g id="s15-rob">{L.sea("s15-sea", 960, "#7FA7B8", "#6A93A6", "#E6F0F5", h=1000)}</g>'
       + '<g transform="translate(230 1100)"><rect x="-40" y="-90" width="80" height="90" rx="8" fill="#3E6FB8" stroke="#1D3557" stroke-width="5"/>'
         '<path d="M0 0 V600" stroke="#5B6B80" stroke-width="16"/><g id="s15-dr">' + "".join(f'<circle cx="0" cy="{120 + i * 120}" r="10" fill="#BFE3FF"/>' for i in range(4)) + '</g></g>'
       + ruler(60, 820, 980, "−11 cm", side=1, fs=50) + om.svg)
k.add("s15", scene("s15", art, L.pill("s15-p", "JAKARTA UTARA: <b>±11 CM/TAHUN</b>", "📍"),
                   [L.pill_in("s15-p"), L.cam("s15-cam", 1.0, 1.05, "40%", "55%"), L.sea_js("s15-sea", 0.5),
                    'tl.fromTo("#s15-rob", { y: 40 }, { y: -30, duration: D, ease: "sine.inOut" }, 0);',
                    'tl.fromTo("#s15-dr", { y: 0 }, { y: -120, duration: 0.6, repeat: Math.floor(D / 0.6) - 1, ease: "none" }, 0);', om.js]))

# x01 — CTA: daerah kamu sering banjir atau rob?
om = k.om("x01-om", 300, 560, 1000, [(0, dict(mth="senyum", arms="angkat")), ("D * 0.5", dict(mth="o", brow="naik", arms="angkat"))], blinks=[0.8], breathe=True)
art = (L.sky("x01", "#9ED8F5", "#FFF1D6") + L.clouds(67, 3, 420, 600) + L.skyline(71, 1000, 6, 260, 460)
       + L.cobbles(5, 1000) + '<ellipse cx="540" cy="1520" rx="520" ry="120" fill="#7FA7B8" opacity="0.75"/>'
       + '<g id="x01-rp"><ellipse cx="380" cy="1520" rx="120" ry="24" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.6"/>'
         '<ellipse cx="760" cy="1560" rx="90" ry="18" fill="none" stroke="#FFFFFF" stroke-width="5" opacity="0.6"/></g>' + om.svg)
k.add("x01", scene("x01", art, L.pill("x01-p", "SERING BANJIR <b>ATAU ROB?</b>", "💬"),
                   [L.pill_in("x01-p"), L.cam("x01-cam", 1.0, 1.05), om.js,
                    'tl.fromTo("#x01-rp", { scale: 0.8, opacity: 1, transformOrigin: "50% 50%" }, { scale: 1.3, opacity: 0.2, duration: 1.2, repeat: 1, ease: "sine.out" }, 0);',
                    'tl.fromTo("#x01-cm", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, "D * 0.35");'],
                   extra_divs='<div id="x01-cm" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:800 54px/1 Jakarta,sans-serif;color:#FFFFFF;'
                              '-webkit-text-stroke:10px #1D3557;paint-order:stroke fill">Tulis di komentar 👇</div>'))

k.write(sys.argv[1] if len(sys.argv) > 1 else HERE / "src")
