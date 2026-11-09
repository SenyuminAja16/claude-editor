#!/usr/bin/env python3
"""Tulis brand.html Turis Apes (logo, watermark, banner YouTube, sampul Facebook) dari tools/om_apes.py — tanpa Codex.

  python3 channels/dunia-negara/turis-apes/brand/artifacts/make_brand.py && python3 tools/render_brand.py channels/dunia-negara/turis-apes
"""
import pathlib, re, sys

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "tools"))
from om_apes import om_apes  # noqa: E402

FONTS = (REPO / "library/hf-base/assets/fonts").as_uri()
INK, BLUE, RED, YEL = "#1D3557", "#3E6FB8", "#E2443B", "#FFE66D"


def crop(svg, vb):
    return re.sub(r'viewBox="[^"]+"', f'viewBox="{vb}"', svg, count=1)


HEAD = "92 26 216 232"          # kepala + topi
BUST = "40 26 320 420"          # kepala sampai perut
face = om_apes(u="lg", eye="lebar", brow="naik", mth="o", sweat=True)
face_wm = om_apes(u="wm", eye="lebar", brow="naik", mth="o", sweat=True)
bust_bn = om_apes(u="bn", eye="lebar", brow="naik", mth="senyum", kaos="I ♥ DUNIA", kacamata=True, props=("kamera", "kresek-merah"))
full_fb = om_apes(u="fb", eye="buka", mth="senyum", kaos="I ♥ DUNIA", kacamata=True, props=("koper", "kresek-merah"))


def stamps(items):
    """Cap paspor doodle (lingkaran ganda + teks) sebagai dekorasi."""
    out = ""
    for x, y, r, rot, txt, col in items:
        out += (f'<g transform="translate({x} {y}) rotate({rot})" opacity=".55"><circle r="{r}" fill="none" stroke="{col}" stroke-width="6"/>'
                f'<circle r="{r - 14}" fill="none" stroke="{col}" stroke-width="3" stroke-dasharray="10 8"/>'
                f'<text text-anchor="middle" dy=".35em" font-family="Lilita" font-size="{r * .42:.0f}" fill="{col}">{txt}</text></g>')
    return out


def clouds(items):
    return "".join(f'<g transform="translate({x} {y}) scale({s})" fill="#fff" opacity=".9"><ellipse cx="0" cy="0" rx="90" ry="38"/>'
                   f'<ellipse cx="-50" cy="10" rx="60" ry="30"/><ellipse cx="55" cy="12" rx="64" ry="28"/><ellipse cx="10" cy="-26" rx="52" ry="36"/></g>'
                   for x, y, s in items)


def plane(x, y, rot, s=1):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" fill="#fff" stroke="{INK}" stroke-width="4" stroke-linejoin="round">'
            '<path d="M-60 0 Q-60 -12 -40 -12 L50 -10 Q70 -6 70 0 Q70 6 50 10 L-40 12 Q-60 12 -60 0 Z"/>'
            '<path d="M0 -10 L-20 -60 L-4 -60 L26 -10 Z M0 10 L-20 60 L-4 60 L26 10 Z M-50 -10 L-62 -34 L-52 -34 L-36 -10 Z"/></g>')


def SKY(i):
    return f'<defs><linearGradient id="sky{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8EC5F0"/><stop offset="1" stop-color="#DDF0FF"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#sky{i})"/>'


def banner():
    W, H = 2560, 1440
    bg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{SKY("bn")}'
          + clouds([(240, 560, 1.4), (520, 860, 1), (2080, 600, 1.3), (2360, 880, 1.1), (1500, 470, .8), (900, 1000, .9)])
          + f'<path d="M80 900 Q500 560 900 760 T1700 520 T2500 700" fill="none" stroke="{INK}" stroke-width="6" stroke-dasharray="22 18" opacity=".45"/>'
          + plane(2470, 690, -8, 1.1)
          + stamps([(330, 700, 110, -12, "OSLO", RED), (2200, 760, 120, 10, "TOKYO", BLUE), (640, 1020, 80, 8, "DUBAI", "#2A9D8F"),
                    (1960, 1000, 84, -10, "BALI", RED), (180, 1000, 70, 14, "ROMA", BLUE), (2420, 1050, 70, -6, "LIMA", "#2A9D8F")])
          + '</svg>')
    return f"""<div class="canvas" style="width:{W}px;height:{H}px">{bg}
  <div style="position:absolute;left:672px;top:548px;width:330px;height:345px">{crop(bust_bn, "60 26 280 300")}</div>
  <div style="position:absolute;left:1020px;top:590px;width:880px">
    <div class="logo" style="font-size:150px">TURIS APES</div>
    <div class="slogan" style="font-size:46px;margin-top:10px">Fakta tempat teraneh di dunia,<br>dialami langsung Om Apes 😭</div>
  </div></div>"""


def fbcover():
    W, H = 1640, 624
    bg = (f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">{SKY("fb")}'
          + clouds([(160, 140, 1), (1480, 120, 1.1), (1300, 520, .8), (420, 540, .7)])
          + f'<path d="M40 420 Q400 200 760 330 T1600 200" fill="none" stroke="{INK}" stroke-width="5" stroke-dasharray="18 14" opacity=".45"/>'
          + plane(1560, 210, -14, .8)
          + stamps([(1360, 420, 90, 10, "TOKYO", BLUE), (560, 470, 64, -12, "OSLO", RED), (1150, 330, 60, -8, "BALI", "#2A9D8F")])
          + '</svg>')
    return f"""<div class="canvas" style="width:{W}px;height:{H}px">{bg}
  <div style="position:absolute;left:150px;top:24px;width:300px;height:600px">{crop(full_fb, "10 30 380 760")}</div>
  <div style="position:absolute;left:0;right:0;top:46px;text-align:center">
    <div class="logo" style="font-size:112px">TURIS APES</div>
    <div class="slogan" style="font-size:40px;margin-top:6px">Fakta tempat teraneh di dunia,<br>dialami langsung Om Apes 😭</div>
  </div></div>"""


def logo():
    return f"""<div class="canvas" style="width:800px;height:800px;border-radius:0;background:radial-gradient(circle at 50% 40%,{YEL} 0,#FFD23F 70%,#F4B400 100%)">
  <div style="position:absolute;left:70px;top:60px;width:660px;height:710px">{crop(face, HEAD)}</div></div>"""


def watermark():
    return f"""<div class="canvas" style="width:300px;height:300px;background:transparent">
  <div style="position:absolute;left:14px;top:14px;width:272px;height:272px;border-radius:50%;background:{YEL};border:10px solid #fff;box-sizing:border-box;overflow:hidden">
   <div style="position:absolute;left:14px;top:8px;width:224px;height:240px">{crop(face_wm, HEAD)}</div></div></div>"""


PAGES = {"logo": logo(), "watermark": watermark(), "banner": banner(), "fbcover": fbcover()}
html = f"""<!doctype html><meta charset="utf-8"><title>Brand Turis Apes</title><style>
@font-face{{font-family:Hand;src:url({FONTS}/kalam-latin-700-normal.woff2);font-weight:700}}
@font-face{{font-family:Lilita;src:url({FONTS}/lilita-one-latin-400-normal.woff2)}}
html,body{{margin:0;background:transparent}} .page{{display:none}} .canvas{{position:relative;overflow:hidden}}
.canvas>svg{{position:absolute;inset:0}} .canvas div>svg{{width:100%;height:100%;display:block}}
.logo{{white-space:nowrap;font-family:Lilita;color:#fff;-webkit-text-stroke:16px {INK};paint-order:stroke fill;letter-spacing:.02em;line-height:1;
  text-shadow:0 10px 0 {INK}}}
.slogan{{font-family:Hand;font-weight:700;color:{INK};line-height:1.15}}
</style>
{"".join(f'<section class="page" id="p-{k}">{v}</section>' for k, v in PAGES.items())}
<script>const k=(location.hash||"#logo").slice(1);document.getElementById("p-"+k).style.display="block";</script>"""
(HERE / "brand.html").write_text(html)
print(HERE / "brand.html")
