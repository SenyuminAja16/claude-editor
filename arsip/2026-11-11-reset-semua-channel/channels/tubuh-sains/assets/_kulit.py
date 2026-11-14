"""DNA kulit pilar Tubuh & Sains (dipakai theme.py tiap seri). Sumber: reports/Style bible pilar Sains dan Sejarah.md.

ID Ngeh Sains   = "Stiker Kartun Pop": bidang pastel cerah, garis tebal ungu anggur, stiker, halftone, organ berwajah,
                  Lilita One / Baloo 2, gerak memantul, ikon Fluent (berwarna).
EN Secretly Why = "Night Scan": latar #0B1020 + grid, garis bercahaya tanpa isi, label HUD, tanpa maskot,
                  Bricolage Grotesque / Lexend, gerak presisi (tanpa pantul), ikon Tabler (garis).
Perbedaan utama ID↔EN = luminans (terang vs gelap) + tata bahasa gerak. Jangan pakai penanda Dunia & Negara
(krem, stempel, Plus Jakarta Sans, doodle, malam+cyan sebagai identitas).
Warna EN diturunkan dari warna ID lewat peta `pal` (inversi terang→gelap), jadi adegan cukup ditulis sekali.
"""
import json, pathlib

GRAPE, TITLE, CARD_INK = "#2B1A4A", "#2A1949", "#2B1A4B"   # tiga hex hampir sama: di EN dipetakan beda (garis/judul/isi kartu)
# EN: kartu sorot (hi/washi) jadi gelap-jenuh agar teks putih terbaca; lime #B6FF5C khusus kata aktif caption.
CARD, CORAL, SUN, PINK = "#FFF4D6", "#FF5D73", "#FFD23F", "#FF9EB5"
NIGHT, PANEL, GRID = "#0B1020", "#1C2440", "#24305A"
TRACKS = pathlib.Path(__file__).resolve().parents[3] / "library/music/tracks.json"


def pool(code):
    try:
        return [t["file"] for t in json.loads(TRACKS.read_text()) if t["series"] == code]
    except FileNotFoundError:
        return []


def theme(code, kicker, stamp, stamp_text, bg, focus, focus_en, scan=False, accent=CORAL, accent_en="#FF5FA2", tape="#E63E58"):
    """accent/tape/accent_en = warna pembeda seri (judul kata kunci, pita kicker, aksen EN); tape harus kontras ≥ 4,5:1 dengan putih."""
    colors = {
        "paper": bg, "ink": GRAPE, "title": TITLE, "card": CARD, "card_ink": CARD_INK, "accent": accent, "stamp": GRAPE,
        "hi": SUN, "focus": focus, "sea": "#A7D8FF", "land": "#FFF4D6", "muted": "#8C7FA8", "muted_text": "#5B4D78",
        "good": "#2BB673", "bad": "#E63946", "washi": PINK,
    }
    dots = ''.join(f'<circle cx="{x}" cy="{y}" r="{6 + (x + y) % 5}" fill="{GRAPE}" opacity="0.07"/>'
                   for x in range(40, 1080, 60) for y in range(1540, 1920, 60) if (x // 60 + y // 60) % 2 == 0)
    pal_en = {bg: NIGHT, GRAPE: "#C9D3F2", TITLE: "#FFFFFF", CARD_INK: "#FFFFFF", CARD: PANEL, CORAL: "#FF5FA2", SUN: "#5B3FD9",
              PINK: "#13708A", focus: focus_en, accent: accent_en, "#A7D8FF": GRID, "#8C7FA8": "#4A5A8A",
              "#5B4D78": "#8FA0D0", "#2BB673": "#B6FF5C", "#E63946": "#FF6B6B"}
    return {
        "kicker": kicker,
        "stamp": stamp,
        "stamp_text": stamp_text,
        "outro": "shelf",
        "music_pool": pool(code),
        "colors": colors,
        "globe": {"ocean": "#A7D8FF", "land": CARD, "focus": CORAL, "edge": GRAPE, "grid": "#8ec3ee", "ring": "0x2b1a4a"},
        "skins": {
            "id": {
                "font": '"Lilita", "Fredoka", sans-serif',
                "fonts": [["Lilita", "lilita-one", 400, [400, 700, 800]], ["Fredoka", "fredoka", 700, [600, 700, 800]],
                          ["Baloo", "baloo-2", 800, [700, 800]]],
                "svg_font": "Lilita",
                "mono": "Fredoka",
                "cap_font": '"Baloo", sans-serif',
                "icon_set": "fluent",
                "ease": "bouncy",
                "paper_svg": (f'<rect width="1080" height="1920" fill="{bg}"/>'
                              f'<circle cx="980" cy="300" r="260" fill="#FFFFFF" opacity="0.28"/>'
                              f'<circle cx="80" cy="1250" r="190" fill="#FFFFFF" opacity="0.22"/>{dots}'),
                "cap_split": (4, 20),
                "cap_css": f"""    .cw {{ position: relative; display: inline-block; padding: 2px 8px 8px; font: 800 76px/1.08 var(--cap-font); }}
    .cw b {{ display: none; }}
    .cw span {{ position: relative; display: inline-block; color: #FFFFFF; -webkit-text-stroke: 9px {GRAPE}; paint-order: stroke fill; }}""",
                "cap_on": {"color": SUN, "webkitTextStroke": f"9px {GRAPE}", "scale": 1.08, "rotation": -3},
                "cap_off": {"color": "#FFFFFF", "webkitTextStroke": f"9px {GRAPE}", "scale": 1, "rotation": 0},
                "chrome_css": f"""    #kick {{ position: absolute; left: 80px; top: 210px; }}
    .tape {{ display: flex; align-items: center; gap: 12px; padding: 12px 24px 14px; background: {tape}; border: 6px solid {GRAPE};  /* coral lebih gelap: kontras teks putih 4,0:1 (CORAL 2,97 gagal check) */
      border-radius: 22px; font: 400 34px/1 var(--font); letter-spacing: 0.06em; color: #FFFFFF; -webkit-text-stroke: 0;
      box-shadow: 7px 7px 0 {GRAPE}; transform: rotate(-3deg); }}
    .tape img {{ display: none; }}
    #handle {{ position: absolute; right: 110px; top: 228px; font: 700 30px/1 "Fredoka", sans-serif; color: {GRAPE}; opacity: 0.7; }}""",
            },
            "en": {
                "font": '"Bricolage", sans-serif',
                "fonts": [["Bricolage", "bricolage-grotesque", 800, [700, 800]], ["SpaceG", "space-grotesk", 700, [700, 800]],
                          ["SpaceG", "space-grotesk", 500, [400, 500]], ["Lexend", "lexend", 600, [600, 700]]],
                "svg_font": "Bricolage",
                "mono": "SpaceG",
                "cap_font": '"Lexend", sans-serif',
                "icon_set": "tabler",
                "ease": "precise",
                "pal": pal_en,
                "paper_svg": (f'<defs><radialGradient id="vg" cx="0.5" cy="0.45" r="0.8"><stop offset="0.55" stop-color="#000" stop-opacity="0"/>'
                              f'<stop offset="1" stop-color="#000" stop-opacity="0.5"/></radialGradient></defs>'
                              f'<rect width="1080" height="1920" fill="{NIGHT}"/>'
                              + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="{GRID}" stroke-width="2" opacity="0.4"/>' for y in range(0, 1920, 40))
                              + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="{GRID}" stroke-width="2" opacity="0.4"/>' for x in range(0, 1080, 40))
                              + '<rect width="1080" height="1920" fill="url(#vg)"/>'
                              + "".join(f'<path d="M{x} {y} h{dx} M{x} {y} v{dy}" stroke="{accent_en}" stroke-width="4" fill="none" opacity="0.8"/>'
                                        for x, y, dx, dy in ((60, 180, 50, 50), (1020, 180, -50, 50), (60, 1740, 50, -50), (1020, 1740, -50, -50)))),
                "cap_split": (3, 16),
                "cap_css": """    .cw { position: relative; display: inline-block; padding: 2px 8px 6px; font: 600 68px/1.12 var(--cap-font); }
    .cw b { display: none; }
    .cw span { position: relative; display: inline-block; color: #FFFFFF; -webkit-text-stroke: 6px #0B1020; paint-order: stroke fill; }""",
                "cap_on": {"color": "#B6FF5C", "textShadow": "0 0 18px rgba(182,255,92,0.55)"},
                "cap_off": {"color": "#FFFFFF", "textShadow": "none"},
                "chrome_css": """    #kick { position: absolute; left: 80px; top: 212px; }
    .tape { display: flex; align-items: center; gap: 12px; padding: 10px 20px; border: 3px solid {accent_en}; background: rgba(11,16,32,0.75);
      font: 700 28px/1 "SpaceG", monospace; letter-spacing: 0.22em; color: {accent_en}; }
    .tape::before { content: ""; width: 12px; height: 12px; border-radius: 50%; background: #B6FF5C; box-shadow: 0 0 12px #B6FF5C; }
    .tape img { display: none; }
    #handle { position: absolute; right: 110px; top: 226px; font: 500 28px/1 "SpaceG", monospace; color: #C9D3F2; opacity: 0.7; letter-spacing: 0.08em; }""".replace("{accent_en}", accent_en),
            },
        },
    }
