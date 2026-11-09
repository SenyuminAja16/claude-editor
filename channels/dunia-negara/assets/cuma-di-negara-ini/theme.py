"""Tema seri Cuma di Negara Ini / Only in This Country (dibaca tools/hf/build.py).

colors  = palet dasar seri (kulit ID / Selayang Bumi). Adegan src/*.html dan pustaka adegan memakai hex ini.
skins   = kulit per bahasa: "id" flat jurnal paspor, "en" buku sketsa (rough.js) dengan pemetaan palet.
"""
NAVY = "#14213D"
THEME = {
    "kicker": {"id": "CUMA DI NEGARA INI", "en": "ONLY IN THIS COUNTRY"},
    "stamp": "ring",
    "outro": "passport",   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
    "world": "atlas",   # gaya peta dunia 2D (tools/hf/scenes.py t_world)
    "music": "happy_acoustic_guitar.mp3",
    # rotasi per episode (tools/hf/build.py); trek di library/music, kredit di library/music/README.md
    "music_pool": [
        "cn-happy-acoustic-guitar-fs713738.mp3",
        "cn-cute-happy-background-music-fs666720.mp3",
        "cn-good-vibe-background-music-fs661782.mp3",
        "cn-playground-runaround-fs405220.mp3",
        "cn-ukulele-fs484844.mp3",
        "cn-cuban-ensemble-mood-style-ha-fs619557.mp3",
        "cn-tropical-beach-cinematic-bea-fs595776.mp3",
        "cn-free-uplifting-music-fs670819.mp3"
    ],
    "colors": {
        "paper": "#F6EFE3", "ink": NAVY, "title": NAVY, "card": "#fffaf1", "card_ink": NAVY,
        "accent": "#E4572E", "hi": "#FFC93C", "focus": "#2A9D8F", "sea": "#9ED8E6", "land": "#D9CBB3",
        "muted": "#9AA5B1", "muted_text": "#7d8793", "good": "#2A9D8F", "bad": "#D62828", "washi": "#F4A261",
    },
    "globe": {"ocean": "#9ED8E6", "land": "#D9CBB3", "focus": "#2A9D8F", "edge": NAVY, "grid": "#93cfdd", "ring": "0x14213d"},
    "skins": {
        "id": {
            "font": '"Jakarta", sans-serif',
            "paper_svg": (
                '<defs><pattern id="guil" width="120" height="60" patternUnits="userSpaceOnUse">'
                '<path d="M0 30 C30 0 60 60 90 30 S 150 0 180 30" fill="none" stroke="#14213D" stroke-width="2" opacity="0.06"/>'
                '<path d="M0 45 C30 15 60 75 90 45 S 150 15 180 45" fill="none" stroke="#2A9D8F" stroke-width="2" opacity="0.05"/>'
                '</pattern></defs><rect width="1080" height="1920" fill="#F6EFE3"/><rect width="1080" height="1920" fill="url(#guil)"/>'),
            "cap_split": (4, 20),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 2px 10px 8px; font: 800 62px/1.12 var(--font); letter-spacing: -0.01em; }
    .cw b { position: absolute; inset: 4px 0 2px; background: #FFC93C; border-radius: 14px; opacity: 0; border: 5px solid #14213D; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 8px #14213D; paint-order: stroke fill; }""",
            "cap_on": {"color": "#14213D", "webkitTextStroke": "0px #14213D"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #14213D"},
            "chrome_css": """    #kick { position: absolute; left: 80px; top: 214px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 12px 22px 12px 14px; background: #E4572E; border: 5px solid #14213D;
      border-radius: 999px; font: 800 30px/1 var(--font); letter-spacing: 0.12em; color: #FFFFFF; box-shadow: 6px 6px 0 #14213D; }
    .tape img { width: 46px; height: 34px; border-radius: 6px; border: 3px solid #14213D; display: block; }
    #handle { position: absolute; right: 120px; top: 226px; font: 800 28px/1 var(--font); color: #14213D; opacity: 0.55; }""",
        },
        "en": {
            "font": '"Hand", cursive',
            "doodle": True,
            "ink": "#1D3557",
            "paper_svg": ('<rect width="1080" height="1920" fill="#FFFFFF"/>'
                          + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#BFD7EA" stroke-width="3"/>' for y in range(150, 1920, 72))
                          + '<line x1="58" y1="0" x2="58" y2="1920" stroke="#F4A3B4" stroke-width="4"/>'),
            "pal": {"#14213D": "#1D3557", "#E4572E": "#FF6F91", "#2A9D8F": "#4D96FF", "#21867a": "#3A7BD5", "#F4A261": "#FFB4C6",
                    "#FFC93C": "#FFE66D", "#F6EFE3": "#FFFFFF", "#fffaf1": "#FFFFFF", "#E9E1D2": "#F4F2EC", "#D9CBB3": "#EDE6D3",
                    "#9ED8E6": "#B9E3FF", "#bfe3ec": "#D6F0FF", "#c94a25": "#E0577A", "#D9A53A": "#F2D14C", "#E9B949": "#FFE66D"},
            "cap_split": (3, 16),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 0 12px 6px; font: 700 70px/1.1 var(--font); }
    .cw b { position: absolute; inset: 14px -2px 6px; background: #FFE66D; border-radius: 4px 14px 6px 16px; opacity: 0; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 7px #14213D; paint-order: stroke fill; }""",
            "cap_on": {"color": "#14213D", "webkitTextStroke": "0px #14213D"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #14213D"},
            "chrome_css": """    #kick { position: absolute; left: 70px; top: 206px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 10px 26px 12px 18px; background: rgba(255,230,109,0.92);
      font: 700 38px/1 var(--font); color: #1D3557; transform: rotate(-2.5deg); clip-path: polygon(1% 4%, 99% 0, 100% 96%, 0 100%); }
    .tape img { width: 44px; height: 32px; border-radius: 3px; border: 3px solid #1D3557; display: block; }
    #handle { position: absolute; right: 110px; top: 222px; font: 700 32px/1 var(--font); color: #1D3557; opacity: 0.6; }""",
        },
    },
}
