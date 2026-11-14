# Sumber adegan unik src/*.html video ini. Jalankan: python3 src_gen.py src  (lalu tools/produce.sh --preview)
"""Adegan unik 001-finlandia-tilang-gaji (Turis Apes, format fakta). Pustaka: tools/hf/turis.py (Om Apes + foto berlisensi).
Kepatuhan: pengusaha tidak digambar/difoto; petugas razia tanpa seragam/logo Polri; tanpa merek mobil."""
import pathlib, sys
R = pathlib.Path(__file__).resolve().parents[5]
sys.path[:0] = [str(R / "tools" / "hf"), str(R / "tools")]
from turis import Turis, NAVY, YEL, RED, BLUE

# kostum episode: jaket tebal biru tua + syal merah (Finlandia dingin), tetap celana pendek & sandal jepit
k = Turis(pathlib.Path(__file__).parent, look=dict(baju="jaket", warna="#22406E", syal="#E2443B", props=("kosong", "kresek-merah")))
pop, slam, slide, shake, fade, draw, swipe = k.pop, k.slam, k.slide, k.shake, k.fade, k.draw, k.swipe
F_AIR = "commons-helsinki-airport-new-departure-hall-entr.jpg"
F_JKT = "commons-rombongan-bus-di-jalan-gatot-subroto-pad.jpg"
F_ROAD = "commons-jugansholmssundet-2022-07-31-image08.jpg"
F_SIGN = "commons-land-islands-status-shown-in-public-sign.jpg"
F_VIL = "commons-str-mbolstad-sund-2013-05-06-byn.jpg"
KAGET = dict(eye="lebar", brow="naik", mth="o", sweat=True)


def sign50(g, x, y, r=90, n="50"):
    """Rambu batas kecepatan (lingkaran merah, angka hitam)."""
    return (f'<g transform="translate({x} {y})"><g id="{g}"><circle r="{r}" fill="#FFFFFF" stroke="{RED}" stroke-width="{r * 0.2:.0f}"/>'
            f'<circle r="{r * 1.1:.0f}" fill="none" stroke="{NAVY}" stroke-width="4"/>'
            f'<text y="{r * 0.36:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{r * 0.95:.0f}" fill="#111">{n}</text></g></g>')


def wallet(g, x, y, thick, label):
    hgt = 120 if thick else 46
    cash = "".join(f'<rect x="{-80 + i * 6}" y="{-hgt - 26 + i * 4}" width="150" height="40" rx="4" fill="#7BC47F" stroke="{NAVY}" stroke-width="3"/>' for i in range(4 if thick else 1))
    return (f'<g transform="translate({x} {y})"><g id="{g}">{cash}<rect x="-110" y="{-hgt}" width="220" height="{hgt}" rx="16" fill="#8A5A3B" stroke="{NAVY}" stroke-width="5"/>'
            f'<rect x="40" y="{-hgt / 2 - 18}" width="70" height="36" rx="10" fill="#6B4329" stroke="{NAVY}" stroke-width="4"/></g></g>'
            + k.note(x, y + 70, label, 40, rot=0))


# ---------- h00: hook — kertas tilang memanjang sampai lantai ----------
om = k.om("h00-om", 560, 560, 700, [(0, KAGET), (1.4, {**KAGET, "hat_up": True})], blinks=[3.2])
hx, hy = om.pt(104, 518)
k.add("h00", k.scene("h00", f'''
  {om.svg}
  <g transform="translate({hx - 250} {hy - 20})"><g id="h00-tk">
    <rect x="0" y="0" width="230" height="{1262 - hy}" rx="6" fill="#FFFDF5" stroke="{NAVY}" stroke-width="4"/>
    <rect x="0" y="0" width="230" height="60" rx="6" fill="{RED}" stroke="{NAVY}" stroke-width="4"/>
    <text x="115" y="42" data-layout-ignore="1" text-anchor="middle" font-family="Hand" font-weight="700" font-size="32" fill="#fff">DENDA</text>
    {"".join(f'<line x1="22" y1="{100 + i * 46}" x2="{208 - (i % 3) * 30}" y2="{100 + i * 46}" stroke="{NAVY}" stroke-width="5" opacity="0.35"/>' for i in range(int((1262 - hy - 150) // 46)))}
    <text x="115" y="{1262 - hy - 40}" data-layout-ignore="1" text-anchor="middle" font-family="Hand" font-weight="700" font-size="40" fill="{RED}">Rp2,4 M</text></g></g>
  {k.note(860, 640, "SERIUS?!", 64, RED, 8, gid="h00-n")}
''', js=['tl.fromTo("#h00-tk", { scaleY: 0.12, transformOrigin: "50% 0%" }, { scaleY: 1, duration: 1.3, ease: "power2.inOut" }, 0.15);',
         om.js, shake("#h00-om", 1.4, 6, 5), pop("#h00-n", 1.6, "back.out(3)")], hook=True))

# ---------- s01: setup lelucon 1 — Om Apes sewa mobil di Helsinki, nyetir gaya Indonesia ----------
om = k.om("s01-om", 640, 575, 690, [(0, dict(mth="senyum", kacamata=True)), ("D * 0.55", dict(mth="senyum", kacamata=True, hat_up=True))], blinks=[0.9])
cx, cy = om.pt(200, 520)
k.add("s01", k.scene("s01", f'''
  {k.foto("s01-f", F_AIR, 50, 600, 600, 420, -3, "HELSINKI")}
  {"".join(f'<line id="s01-l{i}" x1="{690 - i * 10}" y1="{760 + i * 90}" x2="{560 - i * 30}" y2="{760 + i * 90}" stroke="{NAVY}" stroke-width="8" stroke-linecap="round" opacity="0.6"/>' for i in range(4))}
  {om.svg}
  <g transform="translate({cx} {cy})"><g id="s01-wh"><circle r="92" fill="none" stroke="#2B2B2B" stroke-width="22"/>
    <path d="M-86 0 H86 M0 0 V86" stroke="#2B2B2B" stroke-width="16"/><circle r="22" fill="#2B2B2B"/></g></g>
  {k.note(330, 1150, "gaya Indonesia: GAS TERUS!", 50, gid="s01-n")}
''', js=[k.kb("s01-f"), pop("#s01-f", 0, "back.out(1.6)", 0.35), om.js, pop("#s01-wh", 0.3, "back.out(2)"),
         'tl.fromTo("#s01-wh", { rotation: -25 }, { rotation: 25, duration: 0.3, yoyo: true, repeat: 9, ease: "sine.inOut", transformOrigin: "50% 50%" }, 0.6);']
   + [f'tl.fromTo("#s01-l{i}", {{ x: 0, opacity: 0 }}, {{ x: -120, opacity: 0.6, duration: 0.4, repeat: 5, ease: "none" }}, D * 0.5 + {i * 0.1:.1f});' for i in range(4)]
   + [pop("#s01-n", "D * 0.55", "back.out(3)")]))

# ---------- s01b: lelucon 1 — gaya nyetir di Indonesia (blak-blakan) ----------
om = k.om("s01b-om", 700, 620, 640, [(0, dict(mth="senyum", kacamata=True)), ("D * 0.7", dict(eye="tutup", mth="senyum", kacamata=True))], blinks=[])
rows = [("fluent:vertical-traffic-light", "lampu kuning", "GAS"), ("", "sein kiri", "belok KANAN"), ("fluent:postal-horn", "klakson", "SALAM")]
def _ic(i, ic):
    y = 700 + i * 200
    if ic:
        return f'{{{{ICON "{ic}", 130, {y}, 130}}}}'
    return (f'<g transform="translate(130 {y})"><path d="M40 0 H-30 M-6 -26 L-34 0 L-6 26" fill="none" stroke="#F4A100" stroke-width="16" stroke-linecap="round" stroke-linejoin="round"/></g>')
k.add("s01b", k.scene("s01b", "".join(f'<g id="s01b-r{i}">' + _ic(i, ic) + k.note(230, 690 + i * 200, a, 46, "#FFFFFF", 0, anchor="start")
                                       + k.note(250, 760 + i * 200, "→ " + b, 62, YEL, -2, anchor="start") + '</g>' for i, (ic, a, b) in enumerate(rows)) + om.svg,
   js=[slide(f"#s01b-r{i}", f"D * {0.04 + i * 0.3:.2f}", -220, 0, 0.3) for i in range(3)] + [om.js]))

# ---------- s02: punchline lelucon 1 — belum 5 menit, disetop polisi ----------
om = k.om("s02-om", 640, 575, 690, [(0, dict(mth="senyum", kacamata=True)), (0.5, {**KAGET, "hat_up": True})], blinks=[])
k.add("s02", k.scene("s02", f'''
  <g id="s02-car">{{{{ICON "fluent:police-car-light", 300, 760, 300}}}}</g>
  <g transform="translate(300 1060) rotate(-10)"><g id="s02-st"><rect x="-10" y="20" width="20" height="170" fill="#8A5A3B"/>
    <circle r="110" fill="{RED}" stroke="{NAVY}" stroke-width="8"/><text y="26" text-anchor="middle" font-family="Hand" font-weight="700" font-size="76" fill="#fff">STOP</text></g></g>
  {om.svg}
  {k.note(860, 640, "!!", 120, RED, 6, gid="s02-n")}
''', js=[pop("#s02-car", 0, "back.out(2)", 0.3),
         'tl.fromTo("#s02-car", { opacity: 1 }, { opacity: 0.45, duration: 0.2, yoyo: true, repeat: 9, ease: "none" }, 0.3);',
         slam("#s02-st", 0.35), om.js, shake("#s02-om", 0.55, 8, 5), pop("#s02-n", 0.6, "back.out(3)")]))

# ---------- s03: kira — di Indonesia maks. Rp500 ribu (narator menenangkan Om Apes) ----------
om = k.om("s03-om", 700, 640, 620, [(0, dict(eye="lebar", brow="sedih", mth="sedih", sweat=True)), ("D * 0.45", dict(mth="senyum"))], blinks=[2.2])
k.add("s03", k.scene("s03", f'''
  {k.foto("s03-f", F_JKT, 50, 590, 640, 380, 2, "INDONESIA")}
  {k.ticket("s03-tk", 70, 1030, 500, 220, [("Ngebut:", 36), ("maks. Rp500.000", 50, RED)], -4, "UU 22/2009 Ps. 287")}
  {om.svg}
  {k.note(860, 620, "tenang, Om", 46, gid="s03-n", rot=5)}
''', js=[k.kb("s03-f", 1.0, 1.07, "40%", "60%"), pop("#s03-n", 0.2), slide("#s03-tk", "D * 0.3", -200, 0), om.js]))

# ---------- s04: 82 di jalan batas 50 (FOTO ASLI Åland) ----------
k.add("s04", k.scene("s04", f'''
  {k.foto("s04-f", F_ROAD, 50, 590, 980, 600, -1.5, "FOTO ASLI")}
  {sign50("s04-s", 860, 860, 92)}
  {k.circle("s04-c", 860, 860, 130, 125)}
  <g transform="translate(250 1080)"><g id="s04-sp"><rect x="-170" y="-60" width="340" height="120" rx="60" fill="{RED}" stroke="{NAVY}" stroke-width="6"/>
    <text x="0" y="22" text-anchor="middle" font-family="Hand" font-weight="700" font-size="64" fill="#fff">82 km/jam</text></g></g>
  {k.note(540, 760, "Kepulauan Åland, Finlandia", 44, rot=-2, gid="s04-n")}
''', js=[k.kb("s04-f", 1.0, 1.1, "55%", "70%"), pop("#s04-n", 0.3), pop("#s04-s", "D * 0.45", "back.out(3)"),
         draw("#s04-c", "D * 0.5"), slam("#s04-sp", "D * 0.25"), shake("#s04-sp", "D * 0.25 + 0.25", 7, 4)]))

# ---------- s05: €121.000 ≈ Rp2,4 miliar ----------
om = k.om("s05-om", 700, 640, 620, [(0, dict(brow="naik", mth="tutup")), ("D * 0.4", KAGET)], blinks=[0.8])
k.add("s05", k.scene("s05", f'''
  {k.foto("s05-f", F_SIGN, 60, 590, 300, 420, -5)}
  {k.ticket("s05-tk", 70, 1030, 600, 220, [("", 10), ("€0", 84, RED)], -2, "DENDA 2023")}
  {k.note(520, 940, "± Rp2,4 MILIAR", 56, YEL, 4, gid="s05-n")}
  {om.svg}
''', js=[k.kb("s05-f"), slide("#s05-tk", 0.1, 0, 200),
         'const c5 = { v: 0 }; tl.to(c5, { v: 121000, duration: 1.3, ease: "power2.out", onUpdate: () => { '
         'const t = document.querySelector("#s05-tk text:last-of-type"); if (t) t.textContent = "€" + Math.round(c5.v).toLocaleString("de-DE"); } }, 0.3);',
         pop("#s05-n", "D * 0.5", "back.out(3)"), om.js]))

# ---------- s05b: "semoga buat layanan kesehatan" — Om Apes memeluk dompet ----------
om = k.om("s05b-om", 680, 620, 640, [(0, dict(eye="tutup", brow="sedih", mth="sedih"))], blinks=[])
k.add("s05b", k.scene("s05b", f'''
  <g id="s05b-q">{k.card(70, 620, 560, 330, "#FFFDF5")}
    {k.note(350, 740, "“Semoga uangnya", 54, "#FFFFFF", 0)}{k.note(350, 830, "buat layanan", 54, "#FFFFFF", 0)}{k.note(350, 910, "kesehatan.”", 54, "#FFFFFF", 0)}</g>
  <g id="s05b-h">{{{{ICON "fluent:hospital", 330, 1110, 230}}}}</g>
  {om.svg}
  <g id="s05b-w">{{{{ICON "fluent:money-with-wings", 860, 1080, 130}}}}</g>
''', js=[pop("#s05b-q", 0.1, "back.out(1.8)", 0.35), pop("#s05b-h", "D * 0.45", "back.out(2)"), om.js,
         'tl.fromTo("#s05b-w", { x: 0, y: 0, opacity: 0 }, { x: 140, y: -260, opacity: 1, duration: 1.2, ease: "power1.out" }, D * 0.5);']))

# ---------- s06: makin kaya / makin ngebut = makin mahal, tanpa batas ----------
k.add("s06", k.scene("s06", f'''
  <g id="s06-a">{{{{ICON "fluent:money-bag", 200, 720, 190}}}}{k.note(640, 745, "makin kaya → MAHAL", 58, "#FFFFFF", -2)}</g>
  <g id="s06-b">{{{{ICON "fluent:racing-car", 200, 950, 200}}}}{k.note(640, 975, "makin ngebut → MAHAL", 58, "#FFFFFF", 2)}</g>
  {k.stamp("s06-st", 540, 1170, "TANPA BATAS", 620, 130, RED, -7, 72, fill="#FFFDF5")}
''', js=[slide("#s06-a", "D * 0.15", -200, 0), slide("#s06-b", "D * 0.4", -200, 0), slam("#s06-st", "D * 0.7"), shake("#s06-st", "D * 0.7 + 0.22", 6, 4)]))

# ---------- s09: lelucon 2 — razia minta slip gaji ----------
om = k.om("s09-om", 690, 600, 660, [(0, dict(brow="naik")), ("D * 0.55", dict(eye="tutup", brow="naik", mth="senyum"))], blinks=[1.0])
sx, sy = om.pt(296, 518)
signs = "".join(f'<g transform="translate({120 + i * 200} {1170 - (i % 2) * 50}) rotate({(-6, 5, -3)[i]})"><g id="s09-p{i}">'
                f'<rect x="-7" y="0" width="14" height="160" fill="#8A5A3B"/><rect x="-92" y="-84" width="184" height="100" rx="6" fill="#FFFDF5" stroke="{NAVY}" stroke-width="4"/>'
                f'<text x="0" y="-42" text-anchor="middle" font-family="Hand" font-weight="700" font-size="32" fill="{NAVY}">PENGANG-</text>'
                f'<text x="0" y="-6" text-anchor="middle" font-family="Hand" font-weight="700" font-size="32" fill="{NAVY}">GURAN</text></g></g>' for i in range(3))
k.add("s09", k.scene("s09", f'''
  <g id="s09-ph">{{{{ICON "fluent:mobile-phone", 260, 790, 330}}}}</g>
  {k.note(400, 700, "#mobilbaru", 54, "#FFFFFF", -6, gid="s09-tag")}
  <line id="s09-x" x1="200" y1="690" x2="600" y2="900" stroke="{RED}" stroke-width="16" stroke-linecap="round" data-norough="1"/>
  {signs}
  {om.svg}
  {k.note(860, 620, "wkwk", 56, YEL, 6, gid="s09-n")}
''', js=[pop("#s09-ph", 0.1, "back.out(2)"), pop("#s09-tag", 0.4), draw("#s09-x", "D * 0.5", 0.3), om.js] + [slide(f"#s09-p{i}", f"D * {0.25 + i * 0.07:.2f}", 0, 260, 0.35, "back.out(1.8)") for i in range(3)]
   + [pop("#s09-n", "D * 0.72", "back.out(3)")]))

# ---------- s11: gaji kecil → denda dihitung paling rendah ----------
om = k.om("s11-om", 700, 620, 640, [(0, dict(eye="lebar", brow="naik", mth="o"))], blinks=[1.0])
k.add("s11", k.scene("s11", f'''
  {k.ticket("s11-big", 60, 620, 560, 230, [("pengusaha", 36), ("€121.000", 86, RED)], -3, "DENDA")}
  {k.ticket("s11-sm", 120, 900, 300, 170, [("Om Apes", 30), ("kecil", 48, BLUE)], 5, "DENDA")}
  {k.stamp("s11-st", 440, 1190, "MINIMUM", 420, 110, RED, -8, 64, fill="#FFFDF5")}
  {om.svg}
''', js=[slide("#s11-big", 0.1, -300, 0), pop("#s11-sm", "D * 0.35", "back.out(2)"), slam("#s11-st", "D * 0.6"), om.js]))

# ---------- s12: miskin bikin untung — rayakan ----------
om = k.om("s12-om", 380, 560, 700, [(0, dict(eye="tutup", mth="senyum")), ("D * 0.3", dict(eye="tutup", mth="senyum", arms="angkat", hat_up=True))], blinks=[])
k.add("s12", k.scene("s12", f'''
  <g id="s12-c1">{{{{ICON "fluent:confetti-ball", 230, 720, 160}}}}</g><g id="s12-c2">{{{{ICON "fluent:confetti-ball", 880, 760, 150}}}}</g>
  {om.svg}
  {k.note(540, 1220, "UMR = PRIVILEGE?!", 66, YEL, -3, gid="s12-n")}
''', js=[om.js, pop("#s12-c1", "D * 0.3", "back.out(3)"), pop("#s12-c2", "D * 0.36", "back.out(3)"),
         'tl.fromTo("#s12-om", { y: 0 }, { y: -40, duration: 0.25, yoyo: true, repeat: 5, ease: "power1.out" }, D * 0.32);',
         pop("#s12-n", "D * 0.5", "back.out(3)")]))

# ---------- s13: senang… karena miskin → nangis ----------
om = k.om("s13-om", 380, 560, 720, [(0, dict(eye="tutup", mth="senyum")), ("D * 0.45", dict(eye="lebar", brow="naik", mth="o")),
                                    ("D * 0.6", dict(eye="tutup", brow="sedih", mth="sedih", tears=True))], blinks=[])
k.add("s13", k.scene("s13", f'''
  {om.svg}
  <g id="s13-n1">{k.ticket("s13-c", 40, 640, 330, 220, [("motor", 34), ("12 / 36", 64, RED)], -6, "CICILAN")}</g>
  <g id="s13-n2">{{{{ICON "fluent:motorcycle", 880, 760, 170}}}}</g>
''', js=[om.js, pop("#s13-n1", "D * 0.45"), pop("#s13-n2", "D * 0.55", "back.out(3)"), shake("#s13-om", "D * 0.62", 4, 7)]))

# ---------- s14: jawaban — denda bukan harga, perihnya sama ----------
k.add("s14", k.scene("s14", f'''
  <path d="M540 640 L540 1150 M380 1180 L700 1180" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/>
  <g transform="translate(540 700)"><g id="s14-beam"><path d="M-380 0 L380 0" stroke="{NAVY}" stroke-width="14" stroke-linecap="round"/>
    <path d="M-380 0 L-460 160 M-380 0 L-300 160 M380 0 L300 160 M380 0 L460 160" stroke="{NAVY}" stroke-width="4"/>
    <path d="M-470 160 Q-380 210 -290 160 Z M290 160 Q380 210 470 160 Z" fill="#C9D6E6" stroke="{NAVY}" stroke-width="5"/></g></g>
  {wallet("s14-w1", 160, 1000, True, "dompet tebal")}{wallet("s14-w2", 920, 1000, False, "dompet tipis")}
  {k.note(170, 760, "aduh!", 60, YEL, -8, gid="s14-o1")}{k.note(920, 760, "aduh!", 60, YEL, 8, gid="s14-o2")}
''', js=['tl.fromTo("#s14-beam", { rotation: -6, transformOrigin: "50% 0%" }, { rotation: 0, duration: 1.0, ease: "elastic.out(1, 0.4)" }, 0.2);',
         pop("#s14-w1", 0.2), pop("#s14-w2", 0.35), pop("#s14-o1", "D * 0.5", "back.out(3)"), pop("#s14-o2", "D * 0.55", "back.out(3)")]))

# ---------- s15: bekal — miliar atau juta, tergantung slip gaji ----------
om = k.om("s15-om", 700, 600, 640, [(0, dict(brow="naik", mth="senyum")), ("D * 0.7", dict(eye="tutup", brow="naik", mth="senyum"))], blinks=[1.0])
k.add("s15", k.scene("s15", f'''
  {k.foto("s15-f", F_VIL, 40, 590, 640, 330, -2)}
  {k.ticket("s15-a", 60, 990, 300, 270, [("pengusaha", 30), ("Rp2,4", 56, RED), ("MILIAR", 44, RED)], -4, "DENDA")}
  {k.ticket("s15-b", 400, 1060, 270, 200, [("gaji UMR", 28), ("minimum", 44, BLUE)], 5, "DENDA")}
  {om.svg}
''', js=[k.kb("s15-f"), pop("#s15-a", 0.2, "back.out(2)"), pop("#s15-b", "D * 0.45", "back.out(2)"), om.js]))

k.write(sys.argv[1] if len(sys.argv) > 1 else "src")
