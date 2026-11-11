# Uji visual 30 dtk pembuka P1 Zimbabwe — gaya 2D flat bersambungan (pemilik 2026-11-11 memilih B). Lab, bukan produksi.
# python3 src_gen.py src
"""Shot: s1 toko roti lebar (Om mendorong gerobak uang masuk, kasir melambai) · s2 close-up papan harga (nol muncul satu-satu)
· s3 dua tokoh di meja (uang ditaruh, harga ×2) · s4 close-up wajah Om "KURANG?!" · s5 gerobak gorengan (lelucon Indonesia)
· s6 pertanyaan inti. Fakta: klaim 2 (roti 300 miliar, Time 2009) & 3 (harga ×2 ±24,7 jam, Hanke & Kwok 2009) dari riset 002.
Kepatuhan: kasir & pedagang ramah, tidak diejek; uang = ilustrasi, bukan tiruan uang asli."""
import math, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[3]
sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
from turis import Turis
from latar import L
from om_flat import Aktor, OM, KASIR, PEDAGANG, POSE, OL, shade, uang_tumpuk, fk, hand

k = Turis(pathlib.Path(__file__).parent)
CSS = L.PILL_CSS
WALL, WALL2, FLOOR = "#F1DDB8", "#D9A86C", "#B8784A"


def scene(sid, art, pill, js, hook=False):
    js = [re.sub(r'"(D \* [\d.]+(?: \+ [\d.]+)?)"', r"\1", j) for j in js if j]
    return k.scene(sid, f'<g id="{sid}-cam">{art}</g>', divs=pill, js=js, css=CSS, hook=hook, head=False)


def sx(a, P, side, look=OM):
    """Posisi layar tangan aktor (pose awal)."""
    hx, hy = fk(P, side, look)
    return a.x + a.s * hx, a.y + a.s * (hy - 335)


# ---------- benda ----------
def roti(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-26" rx="58" ry="30" fill="#D9984F" stroke="{OL}" stroke-width="5"/>'
            f'<path d="M-30 -40 l12 18 M-6 -46 l12 18 M18 -42 l12 18" stroke="#B5743A" stroke-width="6" stroke-linecap="round"/></g>')


def rak_roti(x, y, w):
    out = []
    for j in range(2):
        yy = y + j * 150
        for i in range(int(w // 130)):
            out.append(roti(x + 70 + i * 130, yy, 0.9))
        out.append(f'<rect x="{x}" y="{yy}" width="{w}" height="18" rx="4" fill="#9A6440" stroke="{OL}" stroke-width="4"/>')
    return "".join(out)


def papan(g, x, y, w, h, harga, sumber=True, fs=58):
    """Papan harga kapur: ROTI + harga (tiap karakter <text id={g}-c{i}> agar nol bisa muncul satu-satu)."""
    out = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="#2F4F45" stroke="#8C5A3C" stroke-width="16"/>',
           f'<text x="{x + w / 2}" y="{y + 78}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="60" fill="#FFF6DA">🍞 ROTI</text>']
    cw = fs * 0.62
    widths = [cw * (0.42 if ch in ".," else (0.5 if ch == " " else 1)) for ch in harga]
    x0 = x + (w - sum(widths)) / 2
    for i, ch in enumerate(harga):
        out.append(f'<text id="{g}-c{i}" x="{x0 + widths[i] / 2:.1f}" y="{y + h * 0.72:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" '
                   f'font-size="{fs}" fill="#FFE27A">{ch}</text>')
        x0 += widths[i]
    if sumber:
        out.append(f'<text x="{x + w - 24}" y="{y + h - 18}" text-anchor="end" font-family="Hand" font-weight="700" font-size="28" fill="#CFE3D8">Time, 2009</text>')
    return f'<g id="{g}">' + "".join(out) + "</g>"


def kasir_meja(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="#8C5A3C" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x - 16}" y="{y - 22}" width="{w + 32}" height="30" rx="8" fill="#A9714E" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="{x + 40}" y="{y + 40}" width="{w - 80}" height="{h - 80}" rx="10" fill="#7A4C31"/>'
            f'<g transform="translate({x + w - 210} {y - 110})"><rect width="150" height="92" rx="12" fill="#5B6472" stroke="{OL}" stroke-width="6"/>'
            f'<rect x="16" y="14" width="118" height="32" rx="5" fill="#BFE8C6" stroke="{OL}" stroke-width="3"/>'
            f'<text x="75" y="38" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="20" fill="#1D3557">ZW$</text></g>')


def toko(sid, board=True, harga="ZW$ 300.000.000.000"):
    return (L.room(WALL, FLOOR, fy=880, wall2=WALL2) + L.window(90, 150, 430, 300, sky="#BFE3F2")
            + f'<rect x="130" y="330" width="120" height="110" fill="#E9B949"/><rect x="270" y="300" width="100" height="140" fill="#7EC4E8"/><rect x="390" y="350" width="90" height="90" fill="#F28F7B"/>'
            + rak_roti(600, 230, 520) + (papan(f"{sid}-pp", 1180, 110, 660, 250, harga) if board else ""))


def gerobak(g, x, y, isi=7):
    """Gerobak uang; (x, y) = ujung pegangan kiri. Isi = tumpukan uang ilustrasi."""
    bx, by = x + 90, y - 10
    stacks = "".join(f'<g transform="rotate({(-8, 6, -3, 9, -6, 4, -10)[i % 7]} {bx + 60 + (i % 4) * 85} {by - 30 - (i // 4) * 46})">'
                     + uang_tumpuk(bx + 60 + (i % 4) * 85, by - 20 - (i // 4) * 46, n=3, w=150, teks="ZW$") + "</g>" for i in range(isi))
    return (f'<g id="{g}"><path d="M{x} {y} L{bx + 10} {by + 40}" stroke="{OL}" stroke-width="18" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{bx + 10} {by + 40}" stroke="#8A8F99" stroke-width="8" stroke-linecap="round"/>'
            + stacks +
            f'<path d="M{bx} {by} L{bx + 380} {by} L{bx + 350} {by + 150} L{bx + 30} {by + 150} Z" fill="#C5483B" stroke="{OL}" stroke-width="7" stroke-linejoin="round"/>'
            f'<path d="M{bx + 20} {by + 40} H{bx + 360} M{bx + 28} {by + 90} H{bx + 352}" stroke="#A33A30" stroke-width="6"/>'
            f'<g transform="translate({bx + 100} {by + 175})"><g id="{g}-w1"><circle r="40" fill="#3A3F4B" stroke="{OL}" stroke-width="6"/><path d="M-26 0 H26 M0 -26 V26" stroke="#8A8F99" stroke-width="7"/></g></g>'
            f'<g transform="translate({bx + 290} {by + 175})"><g id="{g}-w2"><circle r="40" fill="#3A3F4B" stroke="{OL}" stroke-width="6"/><path d="M-26 0 H26 M0 -26 V26" stroke="#8A8F99" stroke-width="7"/></g></g></g>')


def bubble(g, x, y, text, fs=120, w=620, h=260, tail=(-160, 150)):
    return (f'<g transform="translate({x} {y})"><g id="{g}"><path d="M{-w / 2} {-h / 2 + 40} Q{-w / 2} {-h / 2} {-w / 2 + 40} {-h / 2} H{w / 2 - 40} Q{w / 2} {-h / 2} {w / 2} {-h / 2 + 40} '
            f'V{h / 2 - 40} Q{w / 2} {h / 2} {w / 2 - 40} {h / 2} H{tail[0] + 80} L{tail[0]} {tail[1]} L{tail[0] + 20} {h / 2} H{-w / 2 + 40} Q{-w / 2} {h / 2} {-w / 2} {h / 2 - 40} Z" '
            f'fill="#FFFFFF" stroke="{OL}" stroke-width="10" stroke-linejoin="round"/>'
            f'<text x="0" y="{fs * 0.36:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" fill="#C5483B">{text}</text></g></g>')


def lembar_terbang(g, n=14, seed=3):
    """Lembar uang beterbangan (deterministik)."""
    svg, js = [], []
    for i in range(n):
        x0 = 120 + (i * 137 + seed * 61) % 1700
        rot = (i * 47) % 360
        svg.append(f'<g transform="translate({x0} -80)"><g id="{g}{i}"><rect x="-46" y="-21" width="92" height="42" rx="5" fill="{"#A9D3A0" if i % 2 else "#93C68A"}" stroke="{OL}" stroke-width="4"/>'
                   f'<circle cx="-26" cy="0" r="9" fill="#E3F1DD" stroke="#2E6B46" stroke-width="2"/></g></g>')
        js.append(f'tl.fromTo("#{g}{i}", {{ y: 0, x: 0, rotation: {rot} }}, {{ y: {1150 + (i % 3) * 60}, x: {((i * 53) % 220) - 110}, rotation: {rot + 260 + i * 20}, '
                  f'duration: {3.2 + (i % 4) * 0.5:.1f}, ease: "none" }}, {0.15 * i:.2f});')
    return "".join(svg), js


# ---------- s1: toko roti, Om masuk mendorong gerobak ----------
PUSH = dict(POSE["berdiri"], turn=0.75, **{"lengan-r": -62, "siku-r": -22, "lengan-l": -48, "siku-l": -30}, mth="senyum", brow="naik")
om = Aktor("s1-om", OM, PUSH, x=-260, y=1000, h=620)
hx, hy = sx(om, PUSH, "r")
ks = Aktor("s1-ks", KASIR, dict(POSE["berdiri"], turn=-0.35, mth="senyum"), x=1560, y=1010, h=700)
cart = gerobak("s1-gr", hx, hy)
om.jalan(0.2, 3.2, 760, lengan=False).kedip(3.9)
ks.pose(3.5, {"lengan-l": 30, "siku-l": 112, "tangan-l": 0}, d=0.4).goyang(3.95, "siku-l", amp=12, n=3, per=0.14).kedip(1.6)
art = (toko("s1") + ks.svg() + kasir_meja(1250, 760, 620, 200) + cart + om.svg())
k.add("s1", scene("s1", art, L.pill("s1-p", "MISI: <b>BELI ROTI</b>", "🍞", top=50),
                  [L.cam("s1-cam", 1.0, 1.05, ox="40%", oy="60%"), om.js(), ks.js(),
                   'tl.fromTo("#s1-gr", { x: 0 }, { x: 760, duration: 3.2, ease: "none" }, 0.2);',
                   'tl.fromTo("#s1-gr-w1", { rotation: 0, svgOrigin: "0 0" }, { rotation: 720, svgOrigin: "0 0", duration: 3.2, ease: "none" }, 0.2);',
                   'tl.fromTo("#s1-gr-w2", { rotation: 0, svgOrigin: "0 0" }, { rotation: 720, svgOrigin: "0 0", duration: 3.2, ease: "none" }, 0.2);',
                   L.pill_in("s1-p", 0.3)], hook=True))

# ---------- s2: close-up papan harga, nol muncul satu-satu ----------
HARGA = "ZW$ 300.000.000.000"
zeros = [i for i, ch in enumerate(HARGA) if ch in "0." and i > 5]
tunjuk = (f'<g transform="translate(1900 1080) rotate(125)"><g id="s2-tg">'
          f'<path d="M0 0 L0 420" stroke="{OL}" stroke-width="{70 + 12}" stroke-linecap="round"/><path d="M0 0 L0 420" stroke="{KASIR["kulit"]}" stroke-width="70" stroke-linecap="round"/>'
          f'<path d="M0 -10 L0 150" stroke="{OL}" stroke-width="{120 + 12}" stroke-linecap="butt"/><path d="M0 -10 L0 150" stroke="#EDEFF2" stroke-width="120"/>'
          f'<g transform="translate(0 440) scale(2.6)">{hand("tunjuk", KASIR["kulit"], 1)}</g></g></g>')
board = papan("s2-pp", 210, 150, 1500, 560, HARGA, fs=124)
art = (f'<rect x="-60" y="-60" width="2040" height="1200" fill="{WALL}"/>' + board + tunjuk)
js = [L.cam("s2-cam", 1.0, 1.06, ox="50%", oy="40%"),
      'tl.fromTo("#s2-tg", { y: -380 }, { y: 0, duration: 0.45, ease: "power3.out" }, 0.25);']
js += [f'tl.set("#s2-pp-c{i}", {{ opacity: 0 }}, 0);' for i in zeros]
js += [f'tl.fromTo("#s2-pp-c{i}", {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.12, ease: "back.out(3)" }}, {0.9 + n * 0.13:.2f});' for n, i in enumerate(zeros)]
k.add("s2", scene("s2", art, "", js))

# ---------- s3a/s3b: dua tokoh di meja — uang ditaruh (a), potong lebih dekat saat harga ×2 (b) ----------
def shot3(sid, part):
    placed = part == "b"
    P3 = dict(POSE["berdiri"], turn=0.35, **({"lengan-r": -14, "siku-r": 0} if placed else {"lengan-r": -40, "siku-r": -62}), mth="senyum",
              **({"eye": "senang"} if placed else {}))
    if not placed:
        P3["bawa-r"] = f'<g id="{sid}-om-bawa"><g transform="rotate(102)">{uang_tumpuk(0, -6, n=4, w=200, teks="ZW$")}</g></g>'
    om = Aktor(f"{sid}-om", OM, P3, x=860, y=1000, h=700)
    ks = Aktor(f"{sid}-ks", KASIR, dict(POSE["berdiri"], turn=-0.35, mth="senyum", **({"lengan-r": -30, "siku-r": -60} if placed else {})),
               x=1520, y=1010, h=720)
    board_a = papan(f"{sid}-pa", 1180, 110, 660, 250, "ZW$ 300.000.000.000", fs=56)
    extra = ""
    if not placed:
        om.pose(0.3, {"lengan-r": -72, "siku-r": -14}, d=0.45).pose(1.15, {"lengan-r": -14, "siku-r": 0}, d=0.35).wajah(1.15, eye="senang")
        ks.pose(1.2, {"lengan-r": -30, "siku-r": -60}, d=0.3).kedip(1.6)
        js_x = [f'tl.set("#{sid}-om-bawa", {{ opacity: 0 }}, 1.0); tl.set("#{sid}-meja-uang", {{ opacity: 1 }}, 1.0);',
                f'tl.fromTo("#{sid}-meja-uang", {{ y: -30 }}, {{ y: 0, duration: 0.18, ease: "bounce.out" }}, 1.0);']
        cam = L.cam(f"{sid}-cam", 1.0, 1.03, ox="60%", oy="50%")
    else:
        extra = (papan(f"{sid}-pb", 1180, 110, 660, 250, "ZW$ 600.000.000.000", fs=56).replace(f'<g id="{sid}-pb">', f'<g id="{sid}-pb" opacity="0">', 1)
                 + f'<g transform="translate(1150 140) rotate(-12)"><g id="{sid}-x2" opacity="0"><circle r="74" fill="#C5483B" stroke="{OL}" stroke-width="8"/>'
                   f'<text y="26" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="76" fill="#FFFFFF">×2</text></g></g>')
        om.wajah("D * 0.5", eye="lebar", brow="naik", mth="o", keringat=True).lompat("D * 0.5", 50).kedip(1.0)
        ks.wajah("D * 0.5", mth="meringis", brow="sedih").goyang("D * 0.55", "kepala", amp=7, n=3).kedip(0.6)
        js_x = [f'tl.set("#{sid}-pa", {{ opacity: 0 }}, D * 0.5); tl.set("#{sid}-pb", {{ opacity: 1 }}, D * 0.5);',
                f'tl.fromTo("#{sid}-pb", {{ scale: 1.15, transformOrigin: "50% 50%" }}, {{ scale: 1, duration: 0.3, ease: "back.out(3)" }}, D * 0.5);',
                f'tl.fromTo("#{sid}-x2", {{ opacity: 0, scale: 2.4, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.22, ease: "power4.in" }}, D * 0.5 + 0.1);']
        cam = L.cam(f"{sid}-cam", 1.22, 1.27, ox="86%", oy="2%")
    on_counter = f'<g id="{sid}-meja-uang" opacity="{1 if placed else 0}">{uang_tumpuk(1190, 738, n=4, w=200, teks="ZW$")}</g>'
    art = (L.room(WALL, FLOOR, fy=880, wall2=WALL2) + rak_roti(80, 260, 700) + board_a + extra
           + ks.svg() + kasir_meja(1100, 760, 760, 200) + on_counter + om.svg())
    k.add(sid, scene(sid, art, "", [cam, om.js(), ks.js(), *js_x]))


shot3("s3a", "a")
shot3("s3b", "b")

# ---------- s4: close-up wajah Om ----------
P4 = dict(POSE["kaget"], **{"lengan-l": 10, "siku-l": 0, "lengan-r": -10, "siku-r": 0}, lompat=0)
om = Aktor("s4-om", OM, P4, x=760, y=2130, h=2000)
om.kedip(1.1)
art = (f'<rect x="-60" y="-60" width="2040" height="1200" fill="#F6C85F"/>'
       + "".join(f'<path d="M760 470 L{760 + 1800 * math.cos(math.radians(a)):.0f} {470 + 1800 * math.sin(math.radians(a)):.0f} '
                 f'L{760 + 1800 * math.cos(math.radians(a + 9)):.0f} {470 + 1800 * math.sin(math.radians(a + 9)):.0f} Z" fill="#F2B33D"/>' for a in range(0, 360, 18))
       + om.svg() + bubble("s4-bb", 1430, 330, "KURANG?!", fs=118, w=760, h=260, tail=(-300, 170)))
js = ['tl.fromTo("#s4-cam", { scale: 1.12, transformOrigin: "40% 45%" }, { scale: 1, duration: 0.3, ease: "power3.out" }, 0);',
      k.shake("#s4-om", 0.05, 10, 5), om.js(),
      'tl.fromTo("#s4-bb", { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2.6)" }, 0.15);']
k.add("s4", scene("s4", art, "", js))

# ---------- s5: gerobak gorengan di Indonesia ----------
def gorengan(x, y, kind):
    if kind == 0:   # bakwan
        return f'<ellipse cx="{x}" cy="{y}" rx="34" ry="20" fill="#D69A45" stroke="{OL}" stroke-width="4"/><path d="M{x - 18} {y - 4} l10 6 M{x + 4} {y - 8} l10 6" stroke="#7FB24B" stroke-width="5"/>'
    if kind == 1:   # tahu
        return f'<rect x="{x - 28}" y="{y - 20}" width="56" height="40" rx="8" fill="#E2A64E" stroke="{OL}" stroke-width="4"/>'
    return f'<path d="M{x - 34} {y + 14} Q{x} {y - 34} {x + 34} {y + 14} Z" fill="#C9873C" stroke="{OL}" stroke-width="4"/>'   # pisang


cart5 = (f'<g><rect x="860" y="560" width="560" height="190" rx="10" fill="#DCEFF5" fill-opacity=".75" stroke="{OL}" stroke-width="7"/>'
         + "".join(gorengan(910 + (i % 7) * 76, 700 - (i // 7) * 44, i % 3) for i in range(14))
         + f'<rect x="830" y="750" width="620" height="130" rx="10" fill="#2E7D5B" stroke="{OL}" stroke-width="7"/>'
         f'<text x="1140" y="835" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="62" fill="#FFF6DA">GORENGAN</text>'
         f'<circle cx="930" cy="910" r="46" fill="#3A3F4B" stroke="{OL}" stroke-width="6"/><circle cx="1350" cy="910" r="46" fill="#3A3F4B" stroke="{OL}" stroke-width="6"/></g>')
note_hand = (f'<g id="s5-pd-bk"><g transform="rotate(90)"><rect x="-60" y="-34" width="120" height="68" rx="6" fill="#93C68A" stroke="{OL}" stroke-width="5"/>'
             f'<circle cx="-34" cy="0" r="12" fill="#E3F1DD" stroke="#2E6B46" stroke-width="3"/>{gorengan(10, 4, 0)}</g></g>')
P5 = dict(POSE["berdiri"], turn=-0.3, **{"lengan-l": 40, "siku-l": 70, "lengan-r": -30, "siku-r": -80, "bawa-l": note_hand}, mth="senyum")
pd = Aktor("s5-pd", PEDAGANG, P5, x=1600, y=1000, h=660)
for i in range(4):
    pd.goyang(0.5 + i * 0.7, "siku-l", amp=16, n=1, per=0.18)
pd.kedip(2.2)
P5o = dict(POSE["pegang"], turn=0.45, eye="buka", brow="sedih", mth="sedih")
P5o["pegang"] = lambda x, y: uang_tumpuk(x, y, n=4, w=210, teks="ZW$")
om = Aktor("s5-om", OM, P5o, x=420, y=1000, h=640)
om.wajah("D * 0.6", eye="lebar", brow="naik", mth="o").kedip(1.2)
art = (L.sky("s5", "#9FD3F5", "#FDE8C8") + L.clouds(5) + L.skyline(9, 760, hmin=200, hmax=420) + L.street(830)
       + cart5 + pd.svg() + om.svg())
k.add("s5", scene("s5", art, L.pill("s5-p", "📍 <b>INDONESIA</b>", "", top=50),
                  [L.cam("s5-cam", 1.04, 1.0, ox="55%", oy="60%"), pd.js(), om.js(), L.pill_in("s5-p", 0.2)]))

# ---------- s6: pertanyaan inti ----------
P6 = dict(POSE["berdiri"], turn=0.2, **{"lengan-r": -150, "siku-r": -80, "tangan-r": "kepal"}, brow="sedih", mth="tutup", lirik=1)
om = Aktor("s6-om", OM, P6, x=560, y=1000, h=660)
om.goyang(0.4, "siku-r", amp=9, n=5, per=0.12).kedip(1.8).wajah("D * 0.45", eye="lebar", brow="naik", mth="o")
fly, fly_js = lembar_terbang("s6-f", n=14)
q = (f'<g transform="translate(1330 300)"><g id="s6-q"><rect x="-520" y="-170" width="1040" height="340" rx="36" fill="#FFFFFF" stroke="{OL}" stroke-width="10"/>'
     f'<text y="-40" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="80" fill="{OL}">KENAPA UANGNYA</text>'
     f'<text y="80" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="80" fill="#C5483B">SENDIRI NGGAK LAKU?</text></g></g>')
art = (toko("s6", board=False) + gerobak("s6-gr", 760, 760, isi=4) + om.svg() + fly + q)
k.add("s6", scene("s6", art, "", [L.cam("s6-cam", 1.0, 1.05, ox="45%", oy="55%"), om.js(), *fly_js,
                                  'tl.fromTo("#s6-q", { scale: 0, opacity: 0, transformOrigin: "50% 50%" }, { scale: 1, opacity: 1, duration: 0.35, ease: "back.out(2.2)" }, D * 0.45);']))
k.write(sys.argv[1])
