"""Tema seri Tempat Paling Misterius / The World's Most Mysterious Places (dibaca tools/hf/build.py).

ID: berkas ekspedisi malam (misteri dokumenter, bukan horor): langit #0B1D2E→#0B3954, kontur, kartu krem + stempel
oranye DNA (agar tidak terbaca sebagai channel horor), sorot cyan. Stempel oval bergerigi.
EN: buku sketsa malam: kertas biru tua bergaris kisi, garis rough.js, kapur kuning.
"""
NIGHT = "#0B1D2E"
THEME = {
    "kicker": {"id": "TEMPAT MISTERIUS", "en": "MYSTERIOUS PLACES"},
    "stamp": "oval",
    "outro": "trail",   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
    "world": "radar",   # gaya peta dunia 2D (tools/hf/scenes.py t_world)
    "stamp_text": {"id": "BELUM TERPECAHKAN", "en": "UNSOLVED"},
    "music": "happy_acoustic_guitar.mp3",
    # rotasi per episode (tools/hf/build.py); trek di library/music, kredit di library/music/README.md
    "music_pool": [
        "tm-mystery-and-thriller-music-fs418210.mp3",
        "tm-egypt-detective-flute-orcher-fs609748.mp3",
        "tm-suspenseful-strings-music-01-fs475737.mp3",
        "tm-atmosphere-entry-fs385078.mp3",
        "tm-ambient-01-junglehills-fs38487.mp3",
        "tm-fdp-ambient-city-fs169906.mp3",
        "tm-lost-memories-ambiant-sounds-fs631396.mp3"
    ],
    "colors": {
        "paper": NIGHT, "ink": NIGHT, "title": "#F6EFE3", "card": "#F6EFE3", "card_ink": NIGHT,
        "accent": "#E4572E", "hi": "#5EEAD4", "focus": "#5EEAD4", "sea": "#0B3954", "land": "#3A506B",
        "muted": "#8FB8C9", "muted_text": "#8FB8C9", "good": "#2A9D8F", "bad": "#D62828", "washi": "#FFD166", "title_hl": 84,
    },
    "globe": {"ocean": "#0B3954", "land": "#3A506B", "focus": "#5EEAD4", "edge": "#F6EFE3", "grid": "#12476a", "ring": "0x5eead4"},
    "skins": {
        "id": {
            "font": '"Jakarta", sans-serif',
            "paper_svg": (
                '<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0B1D2E"/>'
                '<stop offset="1" stop-color="#0B3954"/></linearGradient>'
                '<radialGradient id="vig" cx="0.5" cy="0.45" r="0.75"><stop offset="0.6" stop-color="#000" stop-opacity="0"/>'
                '<stop offset="1" stop-color="#000" stop-opacity="0.45"/></radialGradient></defs>'
                '<rect width="1080" height="1920" fill="url(#sky)"/>'
                + "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{rx * 0.55:.0f}" fill="none" stroke="#8FB8C9" stroke-width="2" opacity="0.10"/>'
                          for cx, cy in ((180, 1500), (900, 420)) for rx in (90, 170, 250, 330, 410))
                + '<rect width="1080" height="1920" fill="url(#vig)"/>'),
            "cap_split": (4, 20),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 2px 10px 8px; font: 800 62px/1.12 var(--font); letter-spacing: -0.01em; }
    .cw b { position: absolute; inset: 4px 0 2px; background: #5EEAD4; border-radius: 14px; opacity: 0; border: 5px solid #0B1D2E; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 8px #0B1D2E; paint-order: stroke fill; }""",
            "cap_on": {"color": "#0B1D2E", "webkitTextStroke": "0px #0B1D2E"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #0B1D2E"},
            "chrome_css": """    #kick { position: absolute; left: 80px; top: 214px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 12px 22px 12px 14px; background: #0B3954; border: 4px solid #5EEAD4;
      border-radius: 999px; font: 800 30px/1 var(--font); letter-spacing: 0.12em; color: #5EEAD4; }
    .tape img { width: 46px; height: 34px; border-radius: 6px; border: 3px solid #5EEAD4; display: block; }
    #handle { position: absolute; right: 120px; top: 226px; font: 800 28px/1 var(--font); color: #F6EFE3; opacity: 0.55; }""",
        },
        "en": {
            "font": '"Hand", cursive',
            "doodle": True,
            "ink": "#F4F2EC",
            "paper_svg": ('<rect width="1080" height="1920" fill="#14233A"/>'
                          + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#22395A" stroke-width="2"/>' for y in range(0, 1920, 60))
                          + "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="1920" stroke="#22395A" stroke-width="2"/>' for x in range(0, 1080, 60))),
            "pal": {"#0B1D2E": "#14233A", "#0B3954": "#1E3A5F", "#5EEAD4": "#FFE66D", "#E4572E": "#FF6F91",
                    "#3A506B": "#2C4A70", "#8FB8C9": "#9FB8D6", "#F6EFE3": "#F4F2EC"},
            "cap_split": (3, 16),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 0 12px 6px; font: 700 70px/1.1 var(--font); }
    .cw b { position: absolute; inset: 14px -2px 6px; background: #FFE66D; border-radius: 4px 14px 6px 16px; opacity: 0; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 7px #0B1D2E; paint-order: stroke fill; }""",
            "cap_on": {"color": "#0B1D2E", "webkitTextStroke": "0px #0B1D2E"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #0B1D2E"},
            "chrome_css": """    #kick { position: absolute; left: 70px; top: 206px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 10px 26px 12px 18px; background: rgba(255,230,109,0.92);
      font: 700 38px/1 var(--font); color: #14233A; transform: rotate(-2.5deg); clip-path: polygon(1% 4%, 99% 0, 100% 96%, 0 100%); }
    .tape img { width: 44px; height: 32px; border-radius: 3px; border: 3px solid #14233A; display: block; }
    #handle { position: absolute; right: 110px; top: 222px; font: 700 32px/1 var(--font); color: #F4F2EC; opacity: 0.6; }""",
        },
    },
}
