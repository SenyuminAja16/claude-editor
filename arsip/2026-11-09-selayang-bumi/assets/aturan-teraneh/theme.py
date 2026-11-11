"""Tema seri Aturan Teraneh / World's Weirdest Laws (dibaca tools/hf/build.py).

ID: berkas resmi/dokumen hukum (kertas #FAF7F0, map navy, ungu seri, merah larangan, stabilo), stempel persegi.
EN: kertas "legal pad" kuning bergaris + coretan rough.js, tinta biru, pena merah.
"""
INK = "#1D3557"
THEME = {
    "kicker": {"id": "ATURAN TERANEH", "en": "WEIRDEST LAWS"},
    "stamp": "rect",
    "skin": "en",   # Selayang Bumi memakai kulit sketsa doodle eks-Passport Doodle (keputusan 2026-11-09, sementara per seri)
    "outro": "rulebook",   # penutup per seri (tools/hf/scenes.py OUTRO_KINDS)
    "world": "dossier",   # gaya peta dunia 2D (tools/hf/scenes.py t_world)
    "stamp_text": {"id": "DILARANG", "en": "BANNED"},
    "music": "happy_acoustic_guitar.mp3",
    # rotasi per episode (tools/hf/build.py); trek di library/music, kredit di library/music/README.md
    "music_pool": [
        "at-numskull-fs650939.mp3",
        "at-country-bumpkin-fs532351.mp3",
        "at-stepper-piano-music-with-dru-fs434164.mp3",
        "at-sims-type-beat-fs545460.mp3",
        "at-spy-game-fs493909.mp3",
        "at-interscope-stealth-music-fs614032.mp3",
        "at-fun-dancetrack-fs320089.mp3",
        "at-music-box-fs243958.mp3"
    ],
    "colors": {
        "paper": "#FAF7F0", "ink": INK, "title": INK, "card": "#FFFFFF", "card_ink": INK,
        "accent": "#7B2CBF", "stamp": "#D62828", "hi": "#FFE066", "focus": "#7B2CBF", "sea": "#DCE6F2", "land": "#E7E1D6",
        "muted": "#A7B0BC", "muted_text": "#6b7684", "good": "#2A9D8F", "bad": "#D62828", "washi": "#C9B6E4",
    },
    "globe": {"ocean": "#DCE6F2", "land": "#E7E1D6", "focus": "#7B2CBF", "edge": INK, "grid": "#c9d6e6", "ring": "0x1d3557"},
    "skins": {
        "id": {
            "font": '"Jakarta", sans-serif',
            "paper_svg": (
                '<defs><pattern id="docg" width="54" height="54" patternUnits="userSpaceOnUse">'
                '<path d="M54 0 H0 V54" fill="none" stroke="#1D3557" stroke-width="1.5" opacity="0.06"/></pattern></defs>'
                '<rect width="1080" height="1920" fill="#FAF7F0"/><rect width="1080" height="1920" fill="url(#docg)"/>'
                '<rect x="0" y="0" width="22" height="1920" fill="#7B2CBF" opacity="0.85"/>'),
            "cap_split": (4, 20),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 2px 10px 8px; font: 800 62px/1.12 var(--font); letter-spacing: -0.01em; }
    .cw b { position: absolute; inset: 4px 0 2px; background: #FFE066; border-radius: 6px; opacity: 0; border: 5px solid #1D3557; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 8px #1D3557; paint-order: stroke fill; }""",
            "cap_on": {"color": "#1D3557", "webkitTextStroke": "0px #1D3557"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #1D3557"},
            "chrome_css": """    #kick { position: absolute; left: 80px; top: 214px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 12px 22px 12px 14px; background: #7B2CBF; border: 5px solid #1D3557;
      border-radius: 10px; font: 800 30px/1 var(--font); letter-spacing: 0.12em; color: #FFFFFF; box-shadow: 6px 6px 0 #1D3557; }
    .tape img { width: 46px; height: 34px; border-radius: 4px; border: 3px solid #1D3557; display: block; }
    #handle { position: absolute; right: 120px; top: 226px; font: 800 28px/1 var(--font); color: #1D3557; opacity: 0.55; }""",
        },
        "en": {
            "font": '"Hand", cursive',
            "doodle": True,
            "ink": "#1D3557",
            "paper_svg": ('<rect width="1080" height="1920" fill="#FFF6C9"/>'
                          + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#9EC3E6" stroke-width="3"/>' for y in range(150, 1920, 72))
                          + '<line x1="70" y1="0" x2="70" y2="1920" stroke="#E63946" stroke-width="3"/><line x1="78" y1="0" x2="78" y2="1920" stroke="#E63946" stroke-width="3"/>'),
            "pal": {"#FAF7F0": "#FFF6C9", "#7B2CBF": "#4D96FF", "#D62828": "#E63946", "#FFE066": "#FF9EB5",
                    "#DCE6F2": "#D6F0FF", "#E7E1D6": "#F4F2EC", "#C9B6E4": "#B9E3FF"},
            "cap_split": (3, 16),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 0 12px 6px; font: 700 70px/1.1 var(--font); }
    .cw b { position: absolute; inset: 0 -10px 0; background: #FF9EB5; border-radius: 4px 14px 6px 16px; opacity: 0; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 7px #1D3557; paint-order: stroke fill; }""",
            "cap_on": {"color": "#1D3557", "webkitTextStroke": "0px #1D3557"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "8px #1D3557"},
            "chrome_css": """    #kick { position: absolute; left: 90px; top: 206px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 10px 26px 12px 18px; background: rgba(255,158,181,0.9);
      font: 700 38px/1 var(--font); color: #1D3557; transform: rotate(2deg); clip-path: polygon(0 3%, 100% 0, 99% 100%, 1% 96%); }
    .tape img { width: 44px; height: 32px; border-radius: 3px; border: 3px solid #1D3557; display: block; }
    #handle { position: absolute; right: 110px; top: 222px; font: 700 32px/1 var(--font); color: #1D3557; opacity: 0.6; }""",
        },
    },
}
