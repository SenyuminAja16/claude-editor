"""Tema seri Kisah Islami (musiman, Lembar Zaman; EN hanya Ilmuwan Muslim di Kronika Tales).

Mode TENANG dari kulit Lembar Zaman: guntingan kertas tanpa halftone jenaka, gerak sine.inOut 0,8–1,2 dtk, tanpa pantul.
Palet "Malam Gurun" (Hijrah, Isra Mi'raj). Untuk Kisah Sahabat/Ilmuwan bisa paksa palet "Perkamen" lewat script.json brand.
GARIS MERAH (guidelines/kepatuhan.md): Nabi ﷺ, keluarga, dan sahabat TIDAK divisualkan dalam bentuk apa pun (termasuk siluet,
bayangan, cahaya berbentuk manusia). Pakai lanskap, peta rute, benda, jejak, arsitektur dari jauh, kaligrafi.
Musik: default TANPA musik melodis (music_pool kosong) → ambience + SFX diegetik; hening saat ayat.
Font Arab: "Arab" (Amiri) untuk ayat, "Kufi" (Reem Kufi) untuk judul dekoratif; ayat tidak dianimasikan per huruf.
"""
import pathlib, runpy
K = runpy.run_path(str(pathlib.Path(__file__).resolve().parent.parent / "_kulit.py"))
SKY, NAVY, SAND_D, SAND, GOLD, LIGHT = "#0E1A2B", "#1C2E4A", "#6B4E31", "#C8A16B", "#F2D38A", "#FFF6DC"
THEME = K["theme"]("ki", {"id": "KISAH ISLAMI", "en": "MUSLIM SCHOLARS"}, "cartouche", {"id": "SIRAH", "en": "GOLDEN AGE"},
                   bg=SKY, accent=GOLD, focus="#1F4D3A", en_accent="#8E2F25", en_focus="#2E4A7D")
THEME["music_pool"] = []          # tanpa musik melodis (lihat docstring)
THEME["fonts"] = [["Arab", "amiri", 400], ["Arab", "amiri", 700], ["Kufi", "reem-kufi", 700, [700, 800]], ["Naskh", "scheherazade-new", 700]]
THEME["colors"].update({"card": "#EFE3C8", "card_ink": "#2B2118", "hi": GOLD, "sea": NAVY, "land": SAND, "muted": "#6E7C93",
                        "muted_text": "#C9CFDA", "washi": GOLD, "title": LIGHT})
sid = THEME["skins"]["id"]
sid.update({
    "font": '"Fraunces", serif',
    "fonts": [["Fraunces", "fraunces", 900, [800, 900]], ["Fraunces", "fraunces", 700, [600, 700]],
              ["Archivo", "archivo", 800, [700, 800]], ["Staat", "staatliches", 400, [400, 700]]],
    "svg_font": "Fraunces",
    "icon_set": "ph",
    "ease": "calm",
    "paper_svg": (f'<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY}"/>'
                  f'<stop offset="0.7" stop-color="{NAVY}"/></linearGradient></defs><rect width="1080" height="1920" fill="url(#sky)"/>'
                  + "".join(f'<circle cx="{(k * 197) % 1080}" cy="{(k * 131) % 1100}" r="{1.5 + k % 3}" fill="{LIGHT}" opacity="{0.25 + (k % 4) * 0.12:.2f}"/>' for k in range(70))
                  + f'<path d="M0 1560 C220 1480 380 1540 560 1500 C760 1456 900 1530 1080 1490 V1920 H0 Z" fill="{SAND_D}"/>'
                  f'<path d="M0 1680 C260 1610 520 1700 760 1640 C900 1606 1000 1640 1080 1630 V1920 H0 Z" fill="{SAND}" opacity="0.9"/>'),
    "cap_css": f"""    .cw {{ position: relative; display: inline-block; padding: 2px 10px 8px; font: 800 66px/1.12 var(--cap-font); }}
    .cw b {{ position: absolute; left: 8px; right: 8px; bottom: 2px; height: 7px; border-radius: 4px; background: {GOLD}; opacity: 0; }}
    .cw span {{ position: relative; color: {LIGHT}; -webkit-text-stroke: 7px {SKY}; paint-order: stroke fill; }}""",
    "cap_on": {"color": GOLD},
    "cap_off": {"color": LIGHT},
    "chrome_css": f"""    #kick {{ position: absolute; left: 80px; top: 210px; }}
    .tape {{ display: flex; align-items: center; gap: 12px; padding: 12px 24px; border: 2px solid {GOLD}; border-radius: 999px;
      font: 400 30px/1 "Staat", sans-serif; letter-spacing: 0.2em; color: {GOLD}; background: rgba(14,26,43,0.6); }}
    .tape img {{ display: none; }}
    #handle {{ position: absolute; right: 110px; top: 226px; font: 400 28px/1 "Staat", sans-serif; letter-spacing: 0.1em; color: {LIGHT}; opacity: 0.6; }}""",
})
THEME["skins"]["en"]["pal"].update({SKY: "#EFE3C8", NAVY: "#C9BFA8", SAND_D: "#8A6A45", SAND: "#D8C7A3", GOLD: "#C9A24A", LIGHT: "#2B2118"})
THEME["outro"] = "pages"   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
