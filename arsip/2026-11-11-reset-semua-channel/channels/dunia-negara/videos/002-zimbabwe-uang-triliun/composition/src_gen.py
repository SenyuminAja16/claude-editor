# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan 002-zimbabwe-uang-triliun (Turis Apes) — gaya bebas layar penuh (pemilik 2026-11-11, referensi KeepoToon "Beton 500 Ton"):
tiap adegan punya tempat sendiri (jalan Harare, money changer, toko roti, kelas, ruang cetak, kasir, bandara, ruang tamu, pasar),
label pil di atas, kamera bergerak pelan; tanpa judul template & tanpa selotip kicker (script.json → "chrome": {"kicker": false}).
Kepatuhan: warga Zimbabwe tidak diejek (kasir/pembeli netral-ramah); uang digambar sebagai ilustrasi (bukan tiruan uang asli);
tanpa logo bank sentral; tanpa merek."""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[5]
sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
from turis import Turis, NAVY, YEL, RED
from latar import L

LOOK = dict(baju="kaos", warna="#5DBB63", kaos="I ♥ HARARE", props=("kosong", "kosong"))
k = Turis(pathlib.Path(__file__).parent, look=LOOK)
pop, slam, slide, shake, fade = k.pop, k.slam, k.slide, k.shake, k.fade
GREEN, CASH, CASH2 = "#2E7D5B", "#B9DDB0", "#7FB98A"
KAGET = dict(eye="lebar", brow="naik", mth="o", sweat=True)
SENANG = dict(mth="senyum", kacamata=True)
LESU = dict(eye="buka", brow="sedih", mth="sedih")
CSS = L.PILL_CSS


def scene(sid, art, pill, js, hook=False, extra_divs=""):
    """Bungkus: seluruh gambar di <g id=sid-cam> (kamera), label pil HTML di atas.
    Posisi waktu "D * x" yang tertulis sebagai string JS dibuka jadi ekspresi (string = label GSAP, bukan detik)."""
    js = [re.sub(r'"(D \* [\d.]+(?: \+ [\d.]+)?)"', r"\1", j) for j in js]
    return k.scene(sid, f'<g id="{sid}-cam">{art}</g>', divs=pill + extra_divs, js=js, css=CSS, hook=hook, head=False)


# ---------- benda ----------
def note(g, x, y, w, val, rot=0, col=CASH, sub="DOLAR ZIMBABWE", deco=False):
    """Uang kertas ilustrasi (bukan tiruan uang asli): bingkai, lambang bulat, nilai besar. deco=True → teks diabaikan cek tata letak (tumpukan)."""
    h = w * 0.46
    ig = ' data-layout-ignore="1"' if deco else ""
    fs = min(h * 0.34, w * 1.1 / max(len(val), 1))
    return f'''<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">
  <rect x="6" y="10" width="{w}" height="{h}" rx="10" fill="#000" opacity="0.2"/>
  <rect x="0" y="0" width="{w}" height="{h}" rx="10" fill="{col}" stroke="{GREEN}" stroke-width="6"/>
  <rect x="{w * 0.04}" y="{h * 0.08}" width="{w * 0.92}" height="{h * 0.84}" rx="6" fill="none" stroke="{GREEN}" stroke-width="3" stroke-dasharray="10 6"/>
  <circle cx="{w * 0.17}" cy="{h * 0.5}" r="{h * 0.27}" fill="#E8F3E2" stroke="{GREEN}" stroke-width="4"/>
  <path d="M{w * 0.12} {h * 0.58} Q{w * 0.17} {h * 0.3} {w * 0.22} {h * 0.58}" fill="none" stroke="{GREEN}" stroke-width="5"/>
  <text{ig} x="{w * 0.62}" y="{h * 0.5 + fs * 0.36:.0f}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{fs:.0f}" fill="{GREEN}">{val}</text>
  <text{ig} x="{w * 0.62}" y="{h * 0.86:.0f}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{h * 0.11:.0f}" fill="{GREEN}" letter-spacing="3">{sub}</text>
</g></g>'''


def usd(g, x, y, w, rot=0):
    h = w * 0.43
    return f'''<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">
  <rect x="0" y="0" width="{w}" height="{h}" rx="8" fill="#D8E6C8" stroke="#3C5A3A" stroke-width="5"/>
  <ellipse cx="{w / 2}" cy="{h / 2}" rx="{h * 0.32}" ry="{h * 0.38}" fill="#EEF4E4" stroke="#3C5A3A" stroke-width="3"/>
  <text x="{w / 2}" y="{h / 2 + 22}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{h * 0.42:.0f}" fill="#3C5A3A">$</text>
  <text x="{w * 0.1}" y="{h * 0.3}" font-family="Hand" font-weight="700" font-size="{h * 0.22:.0f}" fill="#3C5A3A">1</text>
  <text x="{w * 0.86}" y="{h * 0.9}" font-family="Hand" font-weight="700" font-size="{h * 0.22:.0f}" fill="#3C5A3A">1</text>
</g></g>'''


def stack(g, x, y, n, w=200, col=CASH):
    """Tumpukan uang diikat (x, y = tengah bawah)."""
    h = 26
    bricks = "".join(f'<rect x="{-w / 2 + (i % 2) * 6}" y="{-h * (i + 1)}" width="{w}" height="{h}" rx="5" fill="{col if i % 2 else CASH2}" stroke="{GREEN}" stroke-width="3"/>' for i in range(n))
    return (f'<g transform="translate({x} {y})"><g id="{g}">{bricks}'
            f'<rect x="-16" y="{-h * n - 4}" width="32" height="{h * n + 4}" fill="#E9C46A" stroke="{GREEN}" stroke-width="3"/></g></g>')


def bread(x, y, s=1.0, g=""):
    i = f' id="{g}"' if g else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g{i}><path d="M-110 0 Q-120 -96 -40 -110 Q0 -150 40 -110 Q120 -96 110 0 Z" fill="#D9934A" stroke="#7A4A22" stroke-width="5"/>'
            f'<path d="M-60 -70 Q-40 -96 -20 -70 M0 -80 Q20 -106 40 -80 M50 -66 Q66 -86 80 -64" stroke="#F2C98A" stroke-width="8" fill="none" stroke-linecap="round"/></g></g>')


def tag(g, x, y, text, fs=56, w=None, rot=-6, col=YEL, tid=None):
    w = w or max(200, len(text) * fs * 0.55 + 60)
    t = f' id="{tid}"' if tid else ""
    return (f'<g transform="translate({x} {y}) rotate({rot})"><g id="{g}">'
            f'<path d="M0 0 L40 -44 H{w} V44 H40 Z" fill="{col}" stroke="{NAVY}" stroke-width="5" stroke-linejoin="round"/>'
            f'<circle cx="34" cy="0" r="9" fill="#FFFFFF" stroke="{NAVY}" stroke-width="4"/>'
            f'<text{t} x="{(w + 40) / 2 + 10:.0f}" y="{fs * 0.36:.0f}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{fs}" fill="{NAVY}">{text}</text></g></g>')


def press(g, x, y, s=1.0, light="#9AA9BF"):
    """Mesin cetak: badan, dua rol, corong keluar (x, y = kaki kiri bawah)."""
    return f'''<g transform="translate({x} {y}) scale({s})"><g id="{g}">
  <rect x="0" y="-520" width="560" height="520" rx="26" fill="#5D7A99" stroke="{NAVY}" stroke-width="7"/>
  <rect x="30" y="-490" width="500" height="150" rx="16" fill="{light}" stroke="{NAVY}" stroke-width="5"/>
  <g transform="translate(150 -265)"><g id="{g}-r1"><circle r="70" fill="#C9D3E0" stroke="{NAVY}" stroke-width="6"/><path d="M-70 0 H70 M0 -70 V70" stroke="{NAVY}" stroke-width="5"/></g></g>
  <g transform="translate(330 -265)"><g id="{g}-r2"><circle r="70" fill="#C9D3E0" stroke="{NAVY}" stroke-width="6"/><path d="M-70 0 H70 M0 -70 V70" stroke="{NAVY}" stroke-width="5"/></g></g>
  <circle cx="470" cy="-420" r="22" fill="#E2443B" stroke="{NAVY}" stroke-width="4"/><circle cx="410" cy="-420" r="22" fill="#FFD45C" stroke="{NAVY}" stroke-width="4"/>
  <rect x="540" y="-170" width="260" height="34" rx="6" fill="#3C4A5E" stroke="{NAVY}" stroke-width="4"/>
  <rect x="40" y="-30" width="60" height="30" fill="{NAVY}"/><rect x="460" y="-30" width="60" height="30" fill="{NAVY}"/>
</g></g>'''


def swap(g, x, y, texts, times, fs, col, anchor="middle"):
    """Teks berganti (deterministik): tumpukan <text>, ditukar lewat opacity pada waktu times[i] (times[0] = 0)."""
    svg = "".join(f'<text id="{g}{i}" x="{x}" y="{y}" text-anchor="{anchor}" font-family="Hand" font-weight="700" font-size="{fs}" fill="{col}" opacity="{1 if i == 0 else 0}">{t}</text>'
                  for i, t in enumerate(texts))
    js = "".join(f'tl.set("#{g}{i - 1}", {{ opacity: 0 }}, {times[i]}); tl.set("#{g}{i}", {{ opacity: 1 }}, {times[i]});' for i in range(1, len(texts)))
    return svg, js


def spin(sel, at=0, turns=6):
    return f'tl.fromTo("{sel}", {{ rotation: 0, transformOrigin: "50% 50%" }}, {{ rotation: {360 * turns}, duration: D - {at}, ease: "none" }}, {at});'


def sheets(sid, x, y, n=6, dx=320, every=None, at=0.2):
    """Lembar uang keluar dari mesin, meluncur & jatuh bertumpuk (deterministik)."""
    svg, js = [], []
    for i in range(n):
        svg.append(f'<g transform="translate({x} {y})"><g id="{sid}-sh{i}" opacity="0">{note(f"{sid}-shn{i}", 0, 0, 150, "∞", 0, deco=True)}</g></g>')
        t = f"{at} + {i} * (D - {at} - 0.6) / {n}"
        js.append(f'tl.fromTo("#{sid}-sh{i}", {{ x: 0, y: 0, rotation: 0, opacity: 1 }}, {{ x: {dx + (i % 3) * 40}, y: {120 + (i % 2) * 40 + i * 6}, rotation: {(-1) ** i * 18}, '
                  f'duration: 0.7, ease: "power1.in" }}, {t});')
    return "".join(svg), js


# ================= ADEGAN =================
# h00 — hook: uang 100 triliun di jalan Harare (konten sudah tampil di frame 0)
om = k.om("h00-om", 470, 470, 780, [(0, KAGET), ("D * 0.5", {**KAGET, "hat_up": True})], blinks=[1.0], breathe=False)
art = (L.sky("h00", "#7FC8F8", "#FFE3B8") + L.sun(860, 300) + L.clouds(4, 3) + L.skyline(11, 1110) + L.street(1110)
       + L.tree(90, 1150, 1.1) + L.tree(1000, 1150, 0.9) + om.svg
       + note("h00-n", 60, 820, 900, "100.000.000.000.000", -5))
k.add("h00", scene("h00", art, L.pill("h00-p", "UANG <b>100 TRILIUN</b> DOLAR", "💵"),
                   [L.cam("h00-cam", 1.08, 1.0), om.js, 'tl.fromTo("#h00-n", { scale: 0.92, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.5, ease: "back.out(3)" }, 0);',
                    shake("#h00-n", "D * 0.5", 8, 5)], hook=True))

# h01 — etalase: label harga melompat ×2
goods = lambda x, y, r: (f'<rect x="{x}" y="{y - 110}" width="70" height="110" rx="10" fill="{r.choice(["#E76F51", "#2A9D8F", "#E9C46A", "#8AB17D", "#F4A261"])}" stroke="{NAVY}" stroke-width="4"/>'
                         f'<rect x="{x + 8}" y="{y - 80}" width="54" height="40" rx="4" fill="#FFFFFF" opacity="0.8"/>')
om = k.om("h01-om", 700, 860, 720, [(0, dict(eye="lebar", mth="o")), ("D * 0.55", dict(eye="lebar", brow="naik", mth="o", sweat=True))], blinks=[], breathe=False)
art = (L.room("#F6E3C4", "#C98B58", 1260, wall2="#E9CDA4") + L.shelf(40, 560, 640, 3, 200, items=goods, seed=5)
       + tag("h01-t1", 120, 520, "$ 1.000.000", 52, tid="h01-v1") + tag("h01-t2", 330, 870, "$ 2.000.000", 52, rot=4, col="#FFB4A2", tid="h01-v2")
       + k.note(560, 1150, "×2", 120, RED, -8, gid="h01-x") + om.svg)
k.add("h01", scene("h01", art, L.pill("h01-p", "HARGA BARANG <b>×2</b> HAMPIR TIAP HARI", "🏷️"),
                   [L.pill_in("h01-p", 0), L.cam("h01-cam", 1.0, 1.06, "30%", "50%"), pop("#h01-t1", 0.1), pop("#h01-t2", "D * 0.35"),
                    L.ticker("#h01-v2", 1000000, 2000000, "D * 0.35", 0.8, "$ "),
                    slam("#h01-x", "D * 0.6"), om.js]))

# s01 — janji: "uang banyak = kaya?" (gelembung lamunan)
om = k.om("s01-om", 330, 640, 640, [(0, dict(eye="tutup", mth="senyum")), ("D * 0.7", dict(eye="buka", brow="naik", mth="o"))], blinks=[], breathe=True)
rain = "".join(f'<g transform="translate({190 + (i * 97) % 640} 190)"><g id="s01-m{i}">{note(f"s01-mn{i}", 0, 0, 120, "$", (-1) ** i * 20)}</g></g>' for i in range(9))
art = (L.sky("s01", "#C9B8F0", "#FBE1F0") + L.clouds(9, 5, 200, 1100, op=0.6)
       + '<g transform="translate(540 470)"><g id="s01-bub"><ellipse rx="400" ry="260" fill="#FFFFFF" stroke="#1D3557" stroke-width="6"/></g></g>'
       + '<circle cx="470" cy="790" r="34" fill="#FFF" stroke="#1D3557" stroke-width="5"/><circle cx="500" cy="860" r="20" fill="#FFF" stroke="#1D3557" stroke-width="5"/>'
       + '<clipPath id="s01-clip"><ellipse cx="540" cy="470" rx="394" ry="254"/></clipPath>'
       + f'<g clip-path="url(#s01-clip)">{rain}{stack("s01-st", 540, 640, 8, 260)}</g>' + om.svg
       + k.note(850, 1050, "?", 220, RED, 10, gid="s01-q"))
k.add("s01", scene("s01", art, L.pill("s01-p", "UANG BANYAK = <b>KAYA?</b>", "🤔"),
                   [L.pill_in("s01-p"), pop("#s01-bub", 0.05, "back.out(2)", 0.4), om.js, pop("#s01-st", 0.4)]
                   + [f'tl.fromTo("#s01-m{i}", {{ y: -120 }}, {{ y: {380 + (i % 3) * 40}, duration: 1.4, ease: "power1.in" }}, {0.2 + i * 0.12:.2f});' for i in range(9)]
                   + [slam("#s01-q", "D * 0.7", 1.8)]))

# g01 — pesawat ke Harare (pengganti peta template)
plane = f'''<g transform="translate(0 560)"><g id="g01-pl"><g transform="scale(1.1)">
  <path d="M0 0 Q20 -40 120 -44 L380 -44 Q440 -40 450 0 Q440 30 380 34 L120 34 Q30 30 0 0 Z" fill="#FFFFFF" stroke="{NAVY}" stroke-width="6"/>
  <path d="M60 -40 L20 -130 L80 -130 L150 -44 Z" fill="{RED}" stroke="{NAVY}" stroke-width="6"/>
  <path d="M200 10 L130 120 L210 120 L290 20 Z" fill="#DCE6F2" stroke="{NAVY}" stroke-width="6"/>
  {"".join(f'<circle cx="{170 + i * 44}" cy="-12" r="11" fill="#7FC8F8" stroke="{NAVY}" stroke-width="3"/>' for i in range(5))}
  <path d="M400 -36 Q440 -20 446 0 L404 0 Z" fill="#7FC8F8" stroke="{NAVY}" stroke-width="4"/></g></g></g>'''
art = (L.sky("g01", "#4FA3E0", "#FFD9A0") + L.sun(820, 760, 110, "#FFE9A8") + L.clouds(21, 4, 160, 700)
       + L.skyline(31, 1130, 9, 160, 420, far=True) + L.savanna(1150) + plane
       + k.stamp("g01-st", 780, 1000, "2008", 300, 120, RED, -10, 80, fill="#FFF6E5"))
k.add("g01", scene("g01", art, L.pill("g01-p", "HARARE, <b>IBU KOTA ZIMBABWE</b>", "📍"),
                   [L.pill_in("g01-p"), L.cam("g01-cam", 1.0, 1.05), 'tl.fromTo("#g01-pl", { x: -560, y: 120 }, { x: 1180, y: -60, duration: D, ease: "none" }, 0);',
                    slam("#g01-st", "D * 0.45")]))

# s02 — money changer: tabungan jadi miliaran, story "sultan"
om = k.om("s02-om", 70, 560, 700, [(0, dict(eye="buka", mth="tutup")), ("D * 0.35", dict(eye="lebar", mth="senyum")), ("D * 0.62", SENANG)], blinks=[0.6], breathe=False)
art = (L.room("#CFE8E0", "#9FB7B0", 1270, wall2="#B7D6CC") + L.window(640, 360, 360, 300, "#BFE6FF")
       + L.bean("s02-tl", 800, 1010, 380, "#3E6FB8", "#C68B5E", "senyum")
       + L.counter(560, 1010, 520, 260, sign="PENUKARAN UANG")
       + '<rect x="560" y="700" width="520" height="290" fill="#DFF3FF" opacity="0.35"/>'
       + stack("s02-st", 690, 984, 9, 220) + om.svg
       + k.note(540, 600, "MILIARAN!", 76, YEL, -6, gid="s02-n"))
phone = f'''<g transform="translate(350 380) rotate(8)"><g id="s02-ph"><rect x="0" y="0" width="300" height="520" rx="34" fill="#1B1B1B"/>
  <rect x="14" y="40" width="272" height="440" rx="18" fill="#FCE38A"/>
  <text x="150" y="190" text-anchor="middle" font-family="Hand" font-weight="700" font-size="52" fill="{NAVY}">Sultan</text>
  <text x="150" y="252" text-anchor="middle" font-family="Hand" font-weight="700" font-size="52" fill="{NAVY}">mah bebas</text>
  <text x="150" y="340" text-anchor="middle" font-size="70">😎</text></g></g>'''
k.add("s02", scene("s02", art + phone, L.pill("s02-p", "TABUNGAN JADI <b>MILIARAN</b>", "💰"),
                   [L.pill_in("s02-p"), L.cam("s02-cam", 1.0, 1.06, "40%", "60%"), om.js,
                    'tl.fromTo("#s02-st", { scaleY: 0.1, transformOrigin: "50% 100%" }, { scaleY: 1, duration: 0.6, ease: "back.out(2)" }, "D * 0.2");',
                    pop("#s02-n", "D * 0.35"), fade("#s02-n", "D * 0.56", 0, 0.15), pop("#s02-ph", "D * 0.6", "back.out(2)")]))

DAY = swap("s03-day", 260, 280, ["hari ini", "besok", "lusa"], [0, "D * 0.28", "D * 0.6"], 46, "#9FE2BF")
# s03 — toko roti: harga ×2 besok, ×2 lagi lusa
breads = lambda x, y, r: bread(x + 40, y, 0.42)
om = k.om("s03-om", 620, 560, 700, [(0, dict(mth="senyum")), ("D * 0.3", KAGET), ("D * 0.62", {**KAGET, "hat_up": True})], blinks=[], breathe=False)
board = f'''<g transform="translate(70 440)"><rect x="0" y="0" width="520" height="330" rx="18" fill="#2B2B2B" stroke="#8A5A3B" stroke-width="14"/>
  <text x="260" y="80" text-anchor="middle" font-family="Hand" font-weight="700" font-size="50" fill="#FFFFFF">ROTI TAWAR</text>
  <text id="s03-v" x="260" y="190" text-anchor="middle" font-family="Hand" font-weight="700" font-size="74" fill="#FFE66D">$ 100.000.000</text>
  {DAY[0]}</g>'''
art = (L.room("#FBE3D0", "#D9A87E", 1270, wall2="#F2CBA8") + board + L.shelf(40, 940, 560, 2, 170, items=breads, seed=2)
       + om.svg + k.note(420, 880, "×2", 110, RED, 8, gid="s03-x1") + k.note(400, 1050, "×2 LAGI", 80, RED, -6, gid="s03-x2"))
k.add("s03", scene("s03", art, L.pill("s03-p", "HARGA ROTI <b>×2 LAGI</b>", "🍞"),
                   [L.pill_in("s03-p"), L.cam("s03-cam", 1.0, 1.05, "30%", "40%"), om.js,
                    L.ticker("#s03-v", 100000000, 200000000, "D * 0.28", 0.5, "$ "),
                    L.ticker("#s03-v", 200000000, 400000000, "D * 0.6", 0.5, "$ "),
                    DAY[1],
                    slam("#s03-x1", "D * 0.3"), slam("#s03-x2", "D * 0.62")]))

# s04 — kamar hotel malam: tumpukan sama, harga di sekeliling membengkak
om = k.om("s04-om", 330, 560, 700, [(0, dict(eye="buka", brow="naik", mth="tutup")), ("D * 0.45", {**LESU, "sweat": True})], blinks=[0.8], breathe=True)
art = (L.room("#2E3B5E", "#4B3B5A", 1270, wall2="#25304D") + L.window(620, 330, 380, 320, "#1A2340", "#C9D3E0")
       + '<rect x="640" y="520" width="80" height="120" fill="#3A4A73"/><rect x="740" y="470" width="100" height="170" fill="#2F3D63"/><rect x="860" y="540" width="120" height="100" fill="#46578A"/>'
       + f'<g transform="translate(0 0)">{om.svg}</g>' + stack("s04-st", 545, 1090, 9, 160)
       + tag("s04-t1", 80, 560, "ROTI", 60, 260, -10, "#FFB4A2") + tag("s04-t2", 640, 820, "KOPI", 60, 260, 8, "#FFE66D")
       + tag("s04-t3", 60, 1000, "SABUN", 60, 280, -4, "#BDE0FE")
       + '<g transform="translate(880 470)"><g id="s04-cal"><rect x="-90" y="-40" width="180" height="170" rx="12" fill="#FFFFFF" stroke="#1D3557" stroke-width="5"/>'
         '<rect x="-90" y="-40" width="180" height="50" rx="12" fill="#E2443B"/><text y="100" text-anchor="middle" font-family="Hand" font-weight="700" font-size="70" fill="#1D3557">+7</text></g></g>')
k.add("s04", scene("s04", art, L.pill("s04-p", "SEMINGGU KEMUDIAN: <b>TINGGAL SECUIL</b>", "📅"),
                   [L.pill_in("s04-p"), L.cam("s04-cam", 1.0, 1.08, "50%", "60%"), om.js, slam("#s04-cal", 0.2),
                    'tl.fromTo("#s04-t1", { scale: 0.6, transformOrigin: "0% 50%" }, { scale: 1.45, duration: D * 0.8, ease: "power1.in" }, 0.2);',
                    'tl.fromTo("#s04-t2", { scale: 0.6, transformOrigin: "0% 50%" }, { scale: 1.6, duration: D * 0.8, ease: "power1.in" }, 0.35);',
                    'tl.fromTo("#s04-t3", { scale: 0.6, transformOrigin: "0% 50%" }, { scale: 1.5, duration: D * 0.8, ease: "power1.in" }, 0.5);']))

# s05 — ruang cetak: mesin memuntahkan uang
sh_svg, sh_js = sheets("s05", 680, 1060, 7)
art = (L.room("#8FA3B8", "#5E6E80", 1300, wall2="#7D91A6") + "".join(f'<rect x="{x}" y="200" width="22" height="1100" fill="#6F8399"/>' for x in (60, 1000))
       + press("s05-pr", 120, 1240) + sh_svg + stack("s05-pile", 900, 1290, 7, 200)
       + L.bean("s05-w", 120, 1290, 330, "#F08A3C", "#C68B5E", "kaget", hat="helm"))
k.add("s05", scene("s05", art, L.pill("s05-p", "UANG <b>DICETAK TERUS</b>", "🖨️"),
                   [L.pill_in("s05-p"), L.cam("s05-cam", 1.04, 1.0), spin("#s05-pr-r1"), spin("#s05-pr-r2"),
                    'tl.fromTo("#s05-pile", { scaleY: 0.3, transformOrigin: "50% 100%" }, { scaleY: 1.4, duration: D, ease: "none" }, 0);'] + sh_js))

# s06 — kelas: uang = kertas penukar
om = k.om("s06-om", 700, 900, 560, [(0, dict(eye="buka", mth="tutup")), ("D * 0.6", dict(eye="buka", brow="naik", mth="o"))], blinks=[1.2], breathe=True)
art = (L.room("#F3E6C8", "#B98B5E", 1250, wall2="#E7D2A8") + L.chalkboard(70, 360, 940, 520)
       + note("s06-n", 130, 520, 330, "1 LEMBAR", -4, sub="UANG")
       + k.note(560, 650, "⇄", 140, "#FFFFFF", 0, gid="s06-ar") + bread(790, 700, 1.15, "s06-b")
       + '<text x="540" y="840" text-anchor="middle" font-family="Hand" font-weight="700" font-size="48" fill="#FFFFFF" opacity="0.9" id="s06-tx">kertas buat ditukar barang</text>'
       + om.svg + '<rect x="560" y="1180" width="480" height="40" rx="8" fill="#8A5A3B"/><rect x="590" y="1220" width="24" height="120" fill="#6B4329"/><rect x="990" y="1220" width="24" height="120" fill="#6B4329"/>')
k.add("s06", scene("s06", art, L.pill("s06-p", "GAMPANGNYA <b>BEGINI</b>", "✏️"),
                   [L.pill_in("s06-p"), L.cam("s06-cam", 1.0, 1.05, "50%", "35%"), pop("#s06-n", 0.3), pop("#s06-b", 0.6), pop("#s06-ar", 0.9),
                    'tl.fromTo("#s06-tx", { opacity: 0 }, { opacity: 0.9, duration: 0.4 }, "D * 0.5");', om.js]))

# s06b — diagram biru: kertas nambah, barang tetap
pile = "".join(f'<g transform="translate(640 {1060 - i * 52})"><g id="s06b-u{i}">{note(f"s06b-un{i}", 0, 0, 300, "$", (-1) ** i * 3, deco=True)}</g></g>' for i in range(10))
art = (L.grid_bg("#2F6FD6") + '<rect x="90" y="1080" width="900" height="24" rx="10" fill="#FFFFFF"/>'
       + bread(290, 1080, 1.5, "s06b-b") + '<text x="290" y="1240" text-anchor="middle" font-family="Hand" font-weight="700" font-size="56" fill="#FFFFFF">BARANG: tetap</text>'
       + pile + '<text x="790" y="1240" text-anchor="middle" font-family="Hand" font-weight="700" font-size="56" fill="#FFE66D">UANG: nambah</text>'
       + '<g transform="translate(960 560)"><g id="s06b-up"><path d="M0 120 V-120 M-50 -70 L0 -120 L50 -70" stroke="#FFE66D" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>')
k.add("s06b", scene("s06b", art, L.pill("s06b-p", "UANG NAMBAH, <b>BARANG TETAP</b>", "⚖️"),
                    [L.pill_in("s06b-p"), L.cam("s06b-cam", 1.0, 1.04), pop("#s06b-b", 0.2)]
                    + [f'tl.fromTo("#s06b-u{i}", {{ y: -500, opacity: 0 }}, {{ y: 0, opacity: 1, duration: 0.3, ease: "bounce.out" }}, {0.3 + i * 0.32:.2f});' for i in range(10)]
                    + [pop("#s06b-up", "D * 0.7")]))

# s06c — papan tulis: INFLASI
om = k.om("s06c-om", 760, 930, 520, [(0, dict(eye="buka", mth="tutup")), ("D * 0.5", dict(eye="buka", brow="naik", mth="senyum"))], blinks=[0.9], breathe=True)
art = (L.room("#F3E6C8", "#B98B5E", 1250, wall2="#E7D2A8") + L.chalkboard(70, 360, 940, 560)
       + '<text id="s06c-w" x="540" y="560" text-anchor="middle" font-family="Hand" font-weight="700" font-size="170" fill="#FFFFFF" letter-spacing="8">INFLASI</text>'
       + '<g transform="translate(300 760)"><g id="s06c-a1"><text text-anchor="middle" font-family="Hand" font-weight="700" font-size="72" fill="#FF8A80">harga ↑</text></g></g>'
       + '<g transform="translate(760 760)"><g id="s06c-a2"><text text-anchor="middle" font-family="Hand" font-weight="700" font-size="72" fill="#FFE66D">nilai uang ↓</text></g></g>'
       + om.svg)
k.add("s06c", scene("s06c", art, L.pill("s06c-p", "ITU NAMANYA <b>INFLASI</b>", "📈"),
                    [L.pill_in("s06c-p"), L.cam("s06c-cam", 1.05, 1.0, "50%", "30%"),
                     'tl.fromTo("#s06c-w", { opacity: 0, scale: 0.7, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.45, ease: "back.out(2)" }, 0.15);',
                     slide("#s06c-a1", "D * 0.45", 0, 40), slide("#s06c-a2", "D * 0.62", 0, -40), om.js]))

# s07 — kafe: sepotong roti 300 miliar
om = k.om("s07-om", 660, 520, 760, [(0, dict(eye="buka", mth="tutup")), ("D * 0.55", {**KAGET, "hat_up": True})], blinks=[0.5], breathe=False)
art = (L.room("#E9D5B7", "#8A5A3B", 1180, wall2="#D7B98F") + L.window(80, 380, 380, 380, "#FFE3B8", "#FFFFFF") + om.svg
       + '<rect x="-60" y="1120" width="1200" height="60" fill="#B07A4F"/><rect x="-60" y="1180" width="1200" height="200" fill="#8A5A3B"/>'
       + '<ellipse cx="330" cy="1120" rx="220" ry="40" fill="#FFFFFF" stroke="#1D3557" stroke-width="5"/>' + bread(330, 1110, 1.4, "s07-b")
       + tag("s07-t", 60, 540, "$ 0", 64, 600, -6, YEL, tid="s07-v"))
k.add("s07", scene("s07", art, L.pill("s07-p", "SEPOTONG ROTI: <b>300 MILIAR</b>", "🍞"),
                   [L.pill_in("s07-p"), L.cam("s07-cam", 1.0, 1.07, "35%", "60%"), pop("#s07-t", 0.3),
                    L.ticker("#s07-v", 0, 300000000000, "D * 0.35", 1.2, "$ "),
                    shake("#s07-t", "D * 0.35 + 1.25", 8, 5), om.js]))

DISP = swap("s08-d", 460, 160, ["0", "1000000", "100000000", "ERROR"], [0, 0.3, 0.7, "D * 0.5"], 96, NAVY, "end")
# s08 — kalkulator nggak muat
om = k.om("s08-om", 650, 640, 620, [(0, dict(eye="lebar", mth="o")), ("D * 0.5", dict(eye="lebar", brow="naik", mth="o", sweat=True))], blinks=[], breathe=False)
calc = f'''<g transform="translate(110 520)"><g id="s08-c"><rect x="0" y="0" width="520" height="720" rx="40" fill="#3C4A5E" stroke="{NAVY}" stroke-width="8"/>
  <rect x="40" y="50" width="440" height="150" rx="14" fill="#C8E6C9" stroke="{NAVY}" stroke-width="5"/>
  {DISP[0]}
  {"".join(f'<rect x="{50 + (i % 4) * 110}" y="{250 + (i // 4) * 110}" width="90" height="86" rx="16" fill="{"#E2443B" if i % 4 == 3 else "#D7DEE8"}" stroke="{NAVY}" stroke-width="4"/>' for i in range(16))}</g></g>'''
zeros = "".join(f'<g transform="translate({120 + i * 64} {590 + (i % 2) * 20})"><g id="s08-z{i}"><text font-family="Hand" font-weight="700" font-size="110" fill="{RED}">0</text></g></g>' for i in range(10))
art = L.room("#DDE7F0", "#9AA9BF", 1260, wall2="#C9D6E6") + om.svg + '<rect x="40" y="1220" width="1000" height="40" rx="10" fill="#8A5A3B"/>' + calc + zeros
k.add("s08", scene("s08", art, L.pill("s08-p", "KALKULATOR <b>NGGAK MUAT</b>", "🧮"),
                   [L.pill_in("s08-p"), L.cam("s08-cam", 1.0, 1.06, "35%", "45%"), om.js,
                    DISP[1]]
                   + [f'tl.fromTo("#s08-z{i}", {{ x: 0, y: 0, opacity: 0, rotation: 0 }}, {{ x: {300 + i * 30}, y: {640 + (i % 3) * 80}, opacity: 1, rotation: {(-1) ** i * 160}, duration: 1.0, ease: "power2.in" }}, "D * 0.5 + {i * 0.06:.2f}");' for i in range(10)]
                   + [shake("#s08-c", "D * 0.5", 10, 7)]))

# s08b — diagram oranye: uang baru, nol dibuang ke tempat sampah
z = "".join(f'<g transform="translate({330 + i * 62} 600)"><g id="s08b-z{i}"><text font-family="Hand" font-weight="700" font-size="100" fill="{GREEN}">0</text></g></g>' for i in range(10))
art = (L.grid_bg("#E8833A") + f'<g transform="translate(90 470)"><rect width="900" height="200" rx="16" fill="{CASH}" stroke="{GREEN}" stroke-width="7"/>'
       f'<text x="140" y="130" font-family="Hand" font-weight="700" font-size="100" fill="{GREEN}">1</text></g>' + z
       + f'<g transform="translate(540 1000)"><g id="s08b-new">{note("s08b-nn", -250, -110, 500, "1", 0, sub="UANG BARU")}</g></g>'
       + '<g transform="translate(860 1240)"><path d="M-110 -240 H110 L90 0 H-90 Z" fill="#5D7A99" stroke="#1D3557" stroke-width="7"/>'
         '<rect x="-130" y="-270" width="260" height="40" rx="10" fill="#7D93AE" stroke="#1D3557" stroke-width="6"/></g>')
k.add("s08b", scene("s08b", art, L.pill("s08b-p", "UANG BARU, <b>NOLNYA DIBUANG</b>", "🗑️"),
                    [L.pill_in("s08b-p")]
                    + [f'tl.fromTo("#s08b-z{i}", {{ x: 0, y: 0, rotation: 0, opacity: 1 }}, {{ x: {860 - (330 + i * 62) - 20}, y: 560, rotation: 200, opacity: 0, duration: 0.6, ease: "power2.in" }}, {0.3 + i * 0.09:.2f});' for i in range(10)]
                    + ['tl.fromTo("#s08b-new", { opacity: 0, scale: 0.4, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.4, ease: "back.out(2.5)" }, "D * 0.55");']))

ZV = swap("s09-v", 380, 105, ["1"] + ["1" + "0" * (2 * j + 2) for j in range(6)], [0] + [f'D * {0.15 + j * 0.12:.2f}' for j in range(6)], 84, GREEN)
# s09 — ruang cetak malam, alarm: nolnya nambah lagi
sh_svg, sh_js = sheets("s09", 680, 1060, 6)
art = (L.room("#3B4660", "#2E3446", 1300, wall2="#323C54") + '<g id="s09-alarm" opacity="0.0"><rect x="-60" y="-60" width="1200" height="2040" fill="#E2443B"/></g>'
       + press("s09-pr", 120, 1240, 1.0, "#E9A0A0") + sh_svg
       + '<g transform="translate(540 300)"></g>'
       + f'<g transform="translate(160 560)"><rect width="760" height="150" rx="14" fill="{CASH}" stroke="{GREEN}" stroke-width="6"/>'
         + ZV[0] + '</g>')
k.add("s09", scene("s09", art, L.pill("s09-p", "NOLNYA <b>NAMBAH LAGI</b>", "⚠️"),
                   [L.pill_in("s09-p"), L.cam("s09-cam", 1.0, 1.05), spin("#s09-pr-r1", 0, 8), spin("#s09-pr-r2", 0, 8),
                    'tl.fromTo("#s09-alarm", { opacity: 0 }, { opacity: 0.22, duration: 0.25, yoyo: true, repeat: 7, ease: "sine.inOut" }, 0.2);']
                   + [ZV[1]] + sh_js))

# s09b — panggung gelap: uang 100 triliun
om = k.om("s09b-om", 760, 860, 420, [(0, KAGET)], blinks=[1.0], breathe=True)
counts = "".join(f'<g transform="translate({222 + i * 49} 900)"><g id="s09b-c{i}"><circle r="22" fill="{YEL}" stroke="{NAVY}" stroke-width="3"/>'
                 f'<text y="9" text-anchor="middle" font-family="Hand" font-weight="700" font-size="26" fill="{NAVY}">{i + 1}</text></g></g>' for i in range(14))
art = ('<rect x="-60" y="-60" width="1200" height="2040" fill="#141A2B"/>'
       '<path d="M380 -60 L700 -60 L1000 1300 L80 1300 Z" fill="#FFF6D5" opacity="0.12"/><ellipse cx="540" cy="1260" rx="460" ry="60" fill="#FFF6D5" opacity="0.15"/>'
       + note("s09b-n", 100, 520, 880, "100.000.000.000.000", -3) + counts + om.svg)
k.add("s09b", scene("s09b", art, L.pill("s09b-p", "UANG <b>100 TRILIUN</b>", "💵"),
                    [L.pill_in("s09b-p"), L.cam("s09b-cam", 1.0, 1.06),
                     'tl.fromTo("#s09b-n", { opacity: 0, scale: 0.6, transformOrigin: "50% 50%" }, { opacity: 1, scale: 1, duration: 0.5, ease: "back.out(2)" }, 0.1);']
                    + [pop(f"#s09b-c{i}", f"0.7 + {i} * 0.13", "back.out(3)", 0.2) for i in range(14)] + [om.js]))

# s11 — kasir: uang ditolak, dolar AS diterima
goods2 = lambda x, y, r: (f'<rect x="{x}" y="{y - 90}" width="80" height="90" rx="8" fill="{r.choice(["#F4A261", "#90BE6D", "#F94144", "#577590", "#F9C74F"])}" stroke="{NAVY}" stroke-width="3"/>')
cashier0 = L.bean("s11-k0", 760, 1000, 400, "#2A9D8F", "#8D5A3B", "geleng", arm="tolak", flip=True)
cashier1 = L.bean("s11-k1", 760, 1000, 400, "#2A9D8F", "#8D5A3B", "senyum", flip=True)
art = (L.room("#FDF0D5", "#E0C9A6", 1270, tiles=("#E0C9A6", "#CDB38C")) + L.shelf(40, 420, 1000, 2, 190, items=goods2, seed=8)
       + f'<g id="s11-ka">{cashier0}</g><g id="s11-kb" opacity="0">{cashier1}</g>'
       + L.counter(540, 1000, 540, 270, "#3C4A5E", "#2E3A4C")
       + L.bean("s11-b", 250, 1270, 470, "#E76F51", "#6B4329", "biasa")
       + f'<g transform="translate(340 830)"><g id="s11-zim">{note("s11-zn", 0, 0, 260, "100 T", -8, deco=True)}</g></g>'
       + f'<g transform="translate(360 840)"><g id="s11-usd" opacity="0">{usd("s11-u", 0, 0, 240, 6)}</g></g>'
       + k.xmark("s11-x", 470, 890, 60, 18) + k.check("s11-ok", 480, 890, 60, 18))
k.add("s11", scene("s11", art, L.pill("s11-p", "BELANJA PAKAI <b>DOLAR AS</b>", "🇺🇸"),
                   [L.pill_in("s11-p"), L.cam("s11-cam", 1.0, 1.05, "50%", "60%"), pop("#s11-zim", 0.2), pop("#s11-x", "D * 0.25"),
                    'tl.to("#s11-zim", { x: -80, y: 120, rotation: -30, opacity: 0, duration: 0.4 }, "D * 0.45"); tl.to("#s11-x", { opacity: 0, duration: 0.15 }, "D * 0.45");',
                    'tl.set("#s11-usd", { opacity: 1 }, "D * 0.5");', pop("#s11-usd", "D * 0.5"),
                    'tl.set("#s11-ka", { opacity: 0 }, "D * 0.62"); tl.set("#s11-kb", { opacity: 1 }, "D * 0.62");',
                    'tl.set("#s11-ok", { opacity: 0 }, 0);', pop("#s11-ok", "D * 0.65")]))

# s12 — bandara: pulang bawa selembar 100 triliun
om = k.om("s12-om", 360, 520, 740, [(0, dict(mth="tutup", props=("koper", "kosong"), arms="turun")), ("D * 0.35", dict(mth="senyum", arms="angkat", props=("koper", "kosong")))], blinks=[0.6], breathe=False)
hx, hy = om.pt(318, 110)
art = (L.room("#DCE6F2", "#B8C4D4", 1260, tiles=("#B8C4D4", "#A9B6C8")) + L.window(40, 300, 1000, 520, "#8FD0F5", "#E8EEF6")
       + '<g transform="translate(560 640) scale(0.55)"><path d="M0 0 Q20 -40 120 -44 L380 -44 Q440 -40 450 0 Q440 30 380 34 L120 34 Q30 30 0 0 Z" fill="#FFFFFF" stroke="#1D3557" stroke-width="8"/>'
         '<path d="M60 -40 L20 -130 L80 -130 L150 -44 Z" fill="#E2443B"/></g>'
       + '<g transform="translate(120 600)"><rect width="300" height="140" rx="10" fill="#1B1B1B"/><text x="150" y="60" text-anchor="middle" font-family="Hand" font-weight="700" font-size="40" fill="#FFD45C">JAKARTA</text>'
         '<text x="150" y="110" text-anchor="middle" font-family="Hand" font-weight="700" font-size="36" fill="#9FE2BF">BOARDING</text></g>'
       + om.svg + f'<g transform="translate({hx - 160:.0f} {hy - 190:.0f})"><g id="s12-n">{note("s12-nn", 0, 0, 320, "100 T", 8)}</g></g>')
k.add("s12", scene("s12", art, L.pill("s12-p", "OLEH-OLEH: <b>100 TRILIUN</b>", "✈️"),
                   [L.pill_in("s12-p"), L.cam("s12-cam", 1.0, 1.05), om.js, 'tl.set("#s12-n", { opacity: 0 }, 0);', pop("#s12-n", "D * 0.35")]))

# s12b — ruang tamu: uang dibingkai, dipajang
om = k.om("s12b-om", 560, 560, 700, [(0, dict(mth="tutup")), ("D * 0.45", dict(brow="sedih", mth="senyum"))], blinks=[0.7, 2.4], breathe=True)
art = (L.room("#F7D9C4", "#A47148", 1260, wall2="#EFC3A4")
       + '<g transform="translate(110 380)"><g id="s12b-fr"><rect x="-30" y="-30" width="640" height="370" rx="10" fill="#C99A2E" stroke="#7A5A16" stroke-width="10"/>'
       + note("s12b-nn", 20, 20, 540, "100.000.000.000.000", 0) + '</g></g>'
       + '<path d="M60 1260 V1060 Q60 1000 120 1000 H500 Q560 1000 560 1060 V1260 Z" fill="#6A8EAE"/><rect x="40" y="1080" width="540" height="120" rx="30" fill="#7FA3C2"/>'
       + L.tree(980, 1260, 0.7, "#5E8C3A", "#8A5A3B").replace('<rect x="-9" y="-70" width="18" height="70"', '<rect x="-40" y="-70" width="80" height="70" rx="10"')
       + om.svg + k.note(380, 880, "dipajang aja…", 64, "#FFFFFF", -4, gid="s12b-n"))
k.add("s12b", scene("s12b", art, L.pill("s12b-p", "BUAT DIPAJANG, <b>BUKAN BELANJA</b>", "🖼️"),
                    [L.pill_in("s12b-p"), L.cam("s12b-cam", 1.06, 1.0, "30%", "30%"), 'tl.fromTo("#s12b-fr", { rotation: -6, transformOrigin: "50% 0%" }, { rotation: 0, duration: 0.8, ease: "elastic.out(1, 0.4)" }, 0.1);',
                     pop("#s12b-n", "D * 0.5"), om.js]))

# s13 — senja: cetak uang ≠ kaya
om = k.om("s13-om", 600, 560, 700, [(0, LESU), ("D * 0.5", dict(eye="tutup", brow="sedih", mth="tutup"))], blinks=[], breathe=True)
art = (L.sky("s13", "#F08A5D", "#FFD6A5") + L.sun(300, 820, 150, "#FFE3A3") + L.skyline(51, 1120, 7, 300, 640, pal=("#B5654E", "#C77D5A", "#9C5444", "#D89A6A")) + L.street(1120, road="#5A4A5E")
       + '<g transform="translate(300 520)"><g id="s13-eq"><rect x="-250" y="-120" width="500" height="240" rx="30" fill="#FFFFFF" stroke="#1D3557" stroke-width="7"/>'
         '<text x="-120" y="40" text-anchor="middle" font-size="110">🖨️</text><text x="0" y="45" text-anchor="middle" font-family="Hand" font-weight="700" font-size="120" fill="#E2443B">≠</text>'
         '<text x="125" y="40" text-anchor="middle" font-size="110">💰</text></g></g>'
       + '<g transform="translate(300 860)"><g id="s13-up"><path d="M-160 120 L-40 20 L40 70 L170 -90" stroke="#E2443B" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         '<path d="M110 -96 L172 -94 L168 -32" stroke="#E2443B" stroke-width="20" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g></g>' + om.svg)
k.add("s13", scene("s13", art, L.pill("s13-p", "CETAK UANG <b>≠ KAYA</b>", "💡"),
                   [L.pill_in("s13-p"), L.cam("s13-cam", 1.0, 1.05), pop("#s13-eq", 0.2, "back.out(2)", 0.4),
                    'tl.fromTo("#s13-up", { drawSVG: "0% 0%" }, { drawSVG: "0% 100%", duration: 0.8, ease: "power2.out" }, "D * 0.5");', om.js]))

# x01 — pasar Indonesia: harga apa paling cepat naik?
def stall(x, w, awn, items):
    stripes = "".join(f'<rect x="{x + i * w / 6:.0f}" y="560" width="{w / 12:.0f}" height="90" fill="#FFFFFF" opacity="0.85"/>' for i in range(6))
    return (f'<rect x="{x}" y="560" width="{w}" height="90" fill="{awn}"/>{stripes}<path d="M{x} 650 Q{x + w / 4} 690 {x + w / 2} 650 T{x + w} 650" fill="{awn}"/>'
            f'<rect x="{x + 10}" y="650" width="16" height="520" fill="#8A5A3B"/><rect x="{x + w - 26}" y="650" width="16" height="520" fill="#8A5A3B"/>'
            f'<rect x="{x}" y="960" width="{w}" height="40" fill="#B07A4F"/>{items}')
cabai = "".join(f'<path d="M{70 + i * 34} {950 - (i % 3) * 18} q20 -50 50 -30" stroke="#D62828" stroke-width="16" fill="none" stroke-linecap="round"/>' for i in range(9))
beras = "".join(f'<g transform="translate({600 + i * 120} 960)"><path d="M-50 0 V-110 Q0 -140 50 -110 V0 Z" fill="#F2E8CF" stroke="#8A6D3B" stroke-width="5"/><text y="-40" text-anchor="middle" font-family="Hand" font-weight="700" font-size="30" fill="#8A6D3B">BERAS</text></g>' for i in range(3))
om = k.om("x01-om", 360, 600, 660, [(0, dict(mth="senyum", arms="angkat")), ("D * 0.5", dict(mth="o", brow="naik", arms="angkat"))], blinks=[0.8], breathe=True)
art = (L.sky("x01", "#9ED8F5", "#FFF1D6") + L.skyline(61, 600, 6, 120, 260, far=True)
       + stall(30, 470, "#E2443B", cabai) + stall(560, 490, "#2A9D8F", beras)
       + '<rect x="-60" y="1170" width="1200" height="800" fill="#C9B79C"/>'
       + tag("x01-t1", 60, 860, "?", 64, 150, -8) + tag("x01-t2", 660, 830, "?", 64, 150, 6) + om.svg)
k.add("x01", scene("x01", art, L.pill("x01-p", "HARGA APA <b>PALING CEPAT NAIK?</b>", "💬"),
                   [L.pill_in("x01-p"), L.cam("x01-cam", 1.0, 1.05), pop("#x01-t1", 0.4), pop("#x01-t2", 0.6), om.js,
                    'tl.fromTo("#x01-cm", { opacity: 0, y: 30 }, { opacity: 1, y: 0, duration: 0.4, ease: "back.out(2)" }, "D * 0.4");'],
                   extra_divs='<div id="x01-cm" style="position:absolute;left:0;right:0;top:420px;text-align:center;font:800 54px/1 Jakarta,sans-serif;color:#FFFFFF;'
                              '-webkit-text-stroke:10px #1D3557;paint-order:stroke fill">Tulis di komentar 👇</div>'))

k.write(sys.argv[1] if len(sys.argv) > 1 else pathlib.Path(__file__).parent / "src")
