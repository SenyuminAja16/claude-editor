"""Tema video panjang Turis Apes (16:9, 2026-11-11) — salinan tema fakta (palet, font, musik) dengan kanvas 1920×1080.
Tema format Fakta / Turis Apes (dibaca tools/hf/build.py). Satu kulit "id"; tanpa seri, tanpa rough.js.

Latar utama = foto/video asli berlisensi (adegan foto, langkah rombak 3); kertas di bawah hanya cadangan/peta.
Teks Kalam 700 putih ber-stroke navy, kata aktif di stabilo kuning; kicker = selotip kuning "📍 [TEMPAT]" dari
script.json → brand.id.kicker (tema hanya memberi cadangan). Om Apes: tools/om_apes.py.
"""
INK = "#1D3557"
THEME = {
    "kicker": {"id": "TURIS APES"},   # cadangan; tiap episode isi brand.id.kicker = nama tempat
    "stamp": "ring",
    "skin": "id",
    "outro": "trail",
    "world": "atlas",
    "stamp_text": {"id": "SERIUS?!"},
    "music": "at-numskull-fs650939.mp3",
    "music_pool": [
        "at-numskull-fs650939.mp3",
        "at-country-bumpkin-fs532351.mp3",
        "at-sims-type-beat-fs545460.mp3",
        "at-spy-game-fs493909.mp3",
        "at-fun-dancetrack-fs320089.mp3",
        "at-stepper-piano-music-with-dru-fs434164.mp3"
    ],
    "colors": {
        "paper": "#F4F1EA", "ink": INK, "title": INK, "card": "#FFFFFF", "card_ink": INK,
        "accent": "#3E6FB8", "stamp": "#E2443B", "hi": "#FFE66D", "focus": "#E2443B", "sea": "#D6E6F2", "land": "#EDE6D6",
        "muted": "#A7B0BC", "muted_text": "#6b7684", "good": "#2A9D8F", "bad": "#E2443B", "washi": "#FFE66D",
    },
    "globe": {"ocean": "#D6E6F2", "land": "#EDE6D6", "focus": "#E2443B", "edge": INK, "grid": "#c9d6e6", "ring": "0x1d3557"},
    "skins": {
        "id": {
            "font": '"Hand", cursive',
            "paper_svg": ('<rect width="1080" height="1920" fill="#F4F1EA"/>'
                          + "".join(f'<line x1="0" y1="{y}" x2="1080" y2="{y}" stroke="#1D3557" stroke-width="2" opacity="0.05"/>' for y in range(150, 1920, 72))),
            "cap_split": (3, 16),
            "cap_css": """    .cw { position: relative; display: inline-block; padding: 0 12px 6px; font: 700 72px/1.1 var(--font); }
    .cw b { position: absolute; inset: 2px -8px 0; background: #FFE66D; border-radius: 4px 14px 6px 16px; opacity: 0; }
    .cw span { position: relative; color: #FFFFFF; -webkit-text-stroke: 9px #1D3557; paint-order: stroke fill; }""",
            "cap_on": {"color": "#1D3557", "webkitTextStroke": "0px #1D3557"},
            "cap_off": {"color": "#FFFFFF", "webkitTextStroke": "9px #1D3557"},
            "chrome_css": """    #kick { position: absolute; left: 90px; top: 206px; }
    .tape { display: flex; align-items: center; gap: 14px; padding: 10px 26px 12px 18px; background: rgba(255,230,109,0.95);
      font: 700 40px/1 var(--font); color: #1D3557; transform: rotate(-2deg); clip-path: polygon(0 3%, 100% 0, 99% 100%, 1% 96%);
      box-shadow: 0 6px 14px rgba(0,0,0,0.25); }
    .tape img { width: 44px; height: 32px; border-radius: 3px; border: 3px solid #1D3557; display: block; }
    #handle { position: absolute; right: 110px; top: 222px; font: 700 32px/1 var(--font); color: #FFFFFF;
      -webkit-text-stroke: 6px #1D3557; paint-order: stroke fill; opacity: 0.85; }""",
        },
    },
}
