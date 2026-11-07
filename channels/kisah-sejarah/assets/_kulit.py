"""DNA kulit pilar Kisah & Sejarah (dipakai theme.py tiap seri). Sumber: reports/Style bible pilar Sains dan Sejarah.md.

ID Lembar Zaman = "Poster Sablon & Lembar Arsip": bidang warna PEKAT penuh (bukan krem), potongan kertas koran #EFE6CF,
                  halftone, misregistrasi sablon 2–3 px, sobekan kertas; Alfa Slab One / Staatliches / Archivo;
                  ikon Phosphor fill (siluet sablon).
EN Kronika Tales = "Engraved Storybook": perkamen #F1E9D8 + vinyet + arsiran etsa, tinta #1C1A17, satu aksen per seri;
                  IM Fell English / Courier Prime / Libre Baskerville; gerak lambat (calm); ikon Phosphor duotone.
Tanpa stempel (milik Dunia & Negara): lencana = kalender/tiket plong/tab map (ID), kartus (EN).
Warna EN diturunkan dari warna ID lewat `pal`.
"""
import json, pathlib

INK, CREAM_T, NEWS, SUN = "#2B211B", "#FFF6DC", "#EFE6CF", "#E3A72F"
PARCH, ETCH, MID = "#F1E9D8", "#1C1A17", "#5A5246"
TRACKS = pathlib.Path(__file__).resolve().parents[3] / "library/music/tracks.json"


def pool(code):
    try:
        return [t["file"] for t in json.loads(TRACKS.read_text()) if t["series"] == code]
    except FileNotFoundError:
        return []


def hatch(color, op):
    return (f'<pattern id="hx" width="14" height="14" patternUnits="userSpaceOnUse" patternTransform="rotate(35)">'
            f'<line x1="0" y1="0" x2="0" y2="14" stroke="{color}" stroke-width="2.2" opacity="{op}"/></pattern>')


def theme(code, kicker, stamp_id, stamp_text, bg, accent, focus, en_accent, en_focus):
    colors = {
        "paper": bg, "ink": INK, "title": CREAM_T, "card": NEWS, "card_ink": INK, "accent": accent, "stamp": INK,
        "hi": SUN, "focus": focus, "sea": "#3D5A80", "land": NEWS, "muted": "#8B7E6A", "muted_text": "#D8CBB0",
        "good": "#3E7C4F", "bad": "#B23A2B", "washi": SUN, "title_hl": 84,
    }
    halftone = "".join(f'<circle cx="{x}" cy="{y}" r="{max(1.5, 11 - (x + 1920 - y) / 190):.1f}" fill="{INK}" opacity="0.16"/>'
                       for x in range(30, 1080, 44) for y in range(30, 1920, 44) if x + (1920 - y) < 1300)
    pal_en = {bg: PARCH, CREAM_T: ETCH, NEWS: "#FBF6EA", INK: ETCH, accent: en_accent, focus: en_focus, SUN: en_focus,
              "#3D5A80": "#C9BFA8", "#8B7E6A": "#8A7F6B", "#D8CBB0": MID, "#3E7C4F": "#2F5E46", "#B23A2B": "#8E2F25"}
    return {
        "kicker": kicker,
        "stamp": stamp_id,
        "stamp_text": stamp_text,
        "outro": "shelf",
        "music_pool": pool(code),
        "colors": colors,
        "globe": {"ocean": "#3D5A80", "land": NEWS, "focus": accent, "edge": INK, "grid": "#4d6a90", "ring": "0x2b211b"},
        "skins": {
            "id": {
                "font": '"AlfaSlab", serif',
                "fonts": [["AlfaSlab", "alfa-slab-one", 400, [400, 700, 800]], ["Staat", "staatliches", 400, [400, 700, 800]],
                          ["Archivo", "archivo", 800, [700, 800]], ["Archivo", "archivo", 600, [600]]],
                "svg_font": "AlfaSlab",
                "mono": "Staat",
                "cap_font": '"Archivo", sans-serif',
                "icon_set": "phf",
                "paper_svg": (f'<rect width="1080" height="1920" fill="{bg}"/>{halftone}'
                              f'<rect x="46" y="46" width="988" height="1828" fill="none" stroke="{SUN}" stroke-width="5" opacity="0.55"/>'
                              f'<rect x="49" y="50" width="988" height="1828" fill="none" stroke="{CREAM_T}" stroke-width="3" opacity="0.35"/>'
                              f'<path d="M0 1650 L120 1632 L240 1660 L380 1628 L520 1655 L660 1630 L800 1662 L940 1636 L1080 1650 V1920 H0 Z" fill="{INK}" opacity="0.22"/>'),
                "cap_split": (4, 20),
                "cap_css": f"""    .cw {{ position: relative; display: inline-block; padding: 2px 10px 8px; font: 800 70px/1.1 var(--cap-font); }}
    .cw b {{ position: absolute; inset: 6px -4px 2px; background: {SUN}; opacity: 0;
      clip-path: polygon(0 8%, 12% 0, 30% 6%, 52% 0, 74% 7%, 100% 2%, 97% 50%, 100% 94%, 80% 100%, 58% 93%, 34% 100%, 12% 94%, 0 100%, 3% 52%); }}
    .cw span {{ position: relative; color: {CREAM_T}; -webkit-text-stroke: 8px {INK}; paint-order: stroke fill; }}""",
                "cap_on": {"color": INK, "webkitTextStroke": f"0px {INK}"},
                "cap_off": {"color": CREAM_T, "webkitTextStroke": f"8px {INK}"},
                "chrome_css": f"""    #kick {{ position: absolute; left: 76px; top: 208px; }}
    .tape {{ display: flex; align-items: center; gap: 12px; padding: 14px 26px 16px; background: {NEWS}; color: {INK};
      font: 400 34px/1 "Staat", sans-serif; letter-spacing: 0.14em; transform: rotate(-2deg); box-shadow: 6px 6px 0 {INK};
      clip-path: polygon(0 6%, 18% 0, 40% 5%, 63% 0, 85% 6%, 100% 1%, 99% 94%, 78% 100%, 55% 95%, 30% 100%, 8% 95%, 1% 100%); }}
    .tape img {{ display: none; }}
    #handle {{ position: absolute; right: 110px; top: 226px; font: 400 30px/1 "Staat", sans-serif; letter-spacing: 0.1em; color: {CREAM_T}; opacity: 0.75; }}""",
            },
            "en": {
                "font": '"Fell", serif',
                "fonts": [["Fell", "im-fell-english", 400, [400, 700, 800]], ["CourierP", "courier-prime", 700, [400, 700, 800]],
                          ["Baskerville", "libre-baskerville", 700, [600, 700, 800]]],
                "svg_font": "Fell",
                "mono": "CourierP",
                "cap_font": '"Baskerville", serif',
                "icon_set": "ph",
                "stamp": "cartouche",
                "ease": "calm",
                "pal": pal_en,
                "paper_svg": (f'<defs>{hatch(MID, 0.16)}<radialGradient id="vg" cx="0.5" cy="0.48" r="0.75"><stop offset="0.55" stop-color="#3A2A14" stop-opacity="0"/>'
                              f'<stop offset="1" stop-color="#3A2A14" stop-opacity="0.38"/></radialGradient></defs>'
                              f'<rect width="1080" height="1920" fill="{PARCH}"/>'
                              f'<path d="M0 0 H1080 V240 C800 300 300 180 0 260 Z" fill="url(#hx)"/>'
                              f'<path d="M0 1920 H1080 V1640 C760 1580 320 1700 0 1620 Z" fill="url(#hx)"/>'
                              f'<rect x="40" y="40" width="1000" height="1840" fill="none" stroke="{ETCH}" stroke-width="3" opacity="0.5"/>'
                              f'<rect x="54" y="54" width="972" height="1812" fill="none" stroke="{ETCH}" stroke-width="1.5" opacity="0.4"/>'
                              f'<rect width="1080" height="1920" fill="url(#vg)"/>'),
                "cap_split": (3, 16),
                "cap_css": f"""    .cw {{ position: relative; display: inline-block; padding: 0 8px 10px; font: 700 62px/1.15 var(--cap-font); }}
    .cw b {{ position: absolute; left: 6px; right: 6px; bottom: 4px; height: 8px; background: {en_accent}; opacity: 0; }}
    .cw span {{ position: relative; color: {ETCH}; -webkit-text-stroke: 7px {PARCH}; paint-order: stroke fill; }}""",
                "cap_on": {"color": en_accent},
                "cap_off": {"color": ETCH},
                "chrome_css": f"""    #kick {{ position: absolute; left: 80px; top: 208px; }}
    .tape {{ display: flex; align-items: center; gap: 12px; padding: 12px 26px; border: 3px double {ETCH}; outline: 1.5px solid {ETCH};
      outline-offset: 5px; background: #FBF6EA; font: 400 34px/1 var(--font); letter-spacing: 0.12em; color: {ETCH}; font-variant: small-caps; }}
    .tape img {{ display: none; }}
    #handle {{ position: absolute; right: 110px; top: 228px; font: 400 28px/1 "CourierP", monospace; color: {ETCH}; opacity: 0.6; }}""",
            },
        },
    }
