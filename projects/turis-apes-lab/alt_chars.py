"""Tokoh alternatif Turis Apes (prototipe SVG semi-realistis, gaya sama dengan om_real.py)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "tools"))
from om_apes import defs, eyes, brows, OL

FACE = "M148 112 Q146 66 200 62 Q254 66 252 112 Q260 172 240 206 Q222 232 200 234 Q178 232 160 206 Q140 172 148 112 Z"


def wrap(u, body, vb="10 0 380 820"):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{defs(u)}'
            f'<g filter="url(#paint{u})" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')


def shadow(u):
    return f'<ellipse cx="200" cy="792" rx="140" ry="16" fill="#000" opacity=".28" filter="url(#soft{u})"/>'


def nose(u):
    return ('<path d="M200 150 Q197 168 191 177 Q197 185 209 180" stroke="#7A4428" stroke-width="2.4" fill="none"/>'
            f'<ellipse cx="200" cy="176" rx="11" ry="8" fill="url(#nose{u})" opacity=".6"/>')


# ---------------- B: Bude Rempong (emak-emak liburan) ----------------
def bude(u="b"):
    batik = (f'<pattern id="batik{u}" width="44" height="44" patternUnits="userSpaceOnUse"><rect width="44" height="44" fill="#2F8F83"/>'
             '<circle cx="22" cy="22" r="9" fill="none" stroke="#F2D16B" stroke-width="3"/><circle cx="22" cy="22" r="3" fill="#E2443B"/>'
             '<path d="M0 0 q11 8 22 0 q11 -8 22 0 M0 44 q11 -8 22 0 q11 8 22 0" stroke="#F4E9D0" stroke-width="2" fill="none" opacity=".7"/></pattern>')
    body = f"""<defs>{batik}</defs>{shadow(u)}
 <g class="legs">
  <path d="M150 700 L148 762 L176 762 L178 700 Z M222 700 L224 762 L252 762 L250 700 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M128 776 Q130 758 164 756 Q190 758 192 776 Q160 790 128 776 Z M208 776 Q210 758 244 756 Q270 758 272 776 Q240 790 208 776 Z" fill="#8E3B5E" stroke="{OL}" stroke-width="2"/>
  <path d="M144 762 h40 M224 762 h40" stroke="#C25B8A" stroke-width="8"/>
 </g>
 <g class="torso">
  <path d="M120 262 Q160 240 200 252 Q240 240 280 262 L300 340 Q312 520 330 712 Q200 736 70 712 Q88 520 100 340 Z" fill="url(#batik{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M120 262 Q160 240 200 252 Q240 240 280 262 L300 340 Q312 520 330 712 Q200 736 70 712 Q88 520 100 340 Z" fill="url(#gloss{u})"/>
  <path d="M176 252 Q200 280 224 252" stroke="{OL}" stroke-width="2.5" fill="#F2D16B"/>
  <path d="M140 430 q-8 140 -30 270 M262 430 q8 140 26 270 M200 470 v240" stroke="#000" stroke-opacity=".14" stroke-width="3" fill="none"/>
  <path d="M120 262 Q96 290 90 336 L130 348 Q132 304 140 282 Z M280 262 Q304 290 310 336 L270 348 Q268 304 260 282 Z" fill="url(#batik{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M140 262 L262 480" stroke="#7A3B1E" stroke-width="7"/>
  <path d="M232 462 Q236 446 274 448 Q302 452 300 470 L298 520 Q268 534 236 520 Z" fill="#B5652E" stroke="{OL}" stroke-width="2.2"/>
  <path d="M240 474 Q268 486 298 474" stroke="#7A3B1E" stroke-width="3" fill="none"/><circle cx="268" cy="484" r="5" fill="#F2D16B" stroke="{OL}" stroke-width="1.5"/>
 </g>
 <g class="arm-l">
  <path d="M96 336 Q80 382 84 424 Q92 462 98 500 L122 500 Q116 460 112 426 Q116 388 128 348 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="108" cy="510" rx="15" ry="16" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M108 506 L70 430 M108 506 L84 424 M108 506 L100 420 M108 506 L116 422" stroke="#C9A06B" stroke-width="3"/>
  <path d="M60 438 Q84 400 124 424 L110 506 Z" fill="#E7C98F" fill-opacity=".9" stroke="{OL}" stroke-width="2"/>
  <path d="M70 432 l38 74 M86 418 l22 88 M104 414 l4 92" stroke="#B48A55" stroke-width="1.5"/>
 </g>
 <g class="arm-r">
  <path d="M304 336 Q324 372 330 410 Q330 440 318 462 L298 452 Q306 432 304 410 Q298 384 272 348 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="306" cy="464" rx="15" ry="16" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
 </g>
 <g class="head">
  <path d="M180 226 L178 256 Q200 264 222 256 L220 226 Z" fill="#9A5F3A" stroke="{OL}" stroke-width="2"/>
  <ellipse cx="137" cy="160" rx="11" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/><ellipse cx="263" cy="160" rx="11" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <circle cx="136" cy="182" r="5" fill="#E9B949" stroke="{OL}" stroke-width="1.5"/><circle cx="264" cy="182" r="5" fill="#E9B949" stroke="{OL}" stroke-width="1.5"/>
  <circle cx="200" cy="58" r="34" fill="#2A1E1A" stroke="{OL}" stroke-width="2.2"/>
  <path d="M168 40 Q200 18 232 40 L230 58 Q200 44 170 58 Z" fill="#E86FA0" stroke="{OL}" stroke-width="2"/>
  <path d="M176 56 v8 M188 52 v10 M200 50 v10 M212 52 v10 M224 56 v8" stroke="#B84478" stroke-width="3"/>
  <path d="{FACE}" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M146 124 Q150 72 200 70 Q250 72 254 124 Q236 96 200 98 Q170 98 146 124 Z" fill="#2A1E1A" stroke="{OL}" stroke-width="2"/>
  <path d="M160 108 q30 -18 70 -6" stroke="#5A4A44" stroke-width="2" fill="none"/>
  <ellipse cx="166" cy="178" rx="14" ry="9" fill="#E07A7A" opacity=".35"/><ellipse cx="234" cy="178" rx="14" ry="9" fill="#E07A7A" opacity=".35"/>
  {brows("biasa")}{eyes("buka")}
  <path d="M166 140 l-6 -4 M234 140 l6 -4" stroke="{OL}" stroke-width="2"/>
  {nose(u)}
  <path d="M182 206 Q200 224 218 206 Q200 214 182 206 Z" fill="#C2185B" stroke="#7A1038" stroke-width="2"/>
  <path d="M188 208 Q200 214 212 208" stroke="#fff" stroke-width="2" opacity=".6" fill="none"/>
  <path d="M248 112 q10 16 0 24 q-10 -8 0 -24 Z" fill="url(#tear{u})" stroke="#5AA7D8" stroke-width="1.5"/>
 </g>"""
    return wrap(u, body)


# ---------------- C: Mas Ngirit (backpacker hemat) ----------------
def mas(u="c"):
    flannel = (f'<pattern id="fl{u}" width="36" height="36" patternUnits="userSpaceOnUse"><rect width="36" height="36" fill="#B23A3A"/>'
               '<rect width="36" height="12" y="12" fill="#1D3557" opacity=".55"/><rect width="12" height="36" x="12" fill="#1D3557" opacity=".55"/>'
               '<path d="M0 30 h36 M30 0 v36" stroke="#F2D16B" stroke-width="1.5" opacity=".6"/></pattern>')
    body = f"""<defs>{flannel}</defs>{shadow(u)}
 <g class="pack">
  <path d="M112 196 Q110 150 200 146 Q290 150 288 196 L300 520 Q200 540 100 520 Z" fill="#5C7A3A" stroke="{OL}" stroke-width="2.4"/>
  <path d="M120 200 Q200 182 280 200" stroke="#46602A" stroke-width="6" fill="none"/>
  <rect x="96" y="128" width="208" height="36" rx="18" fill="#E2443B" stroke="{OL}" stroke-width="2.2"/>
  <path d="M120 130 v32 M150 130 v32 M250 130 v32 M280 130 v32" stroke="#A32E28" stroke-width="2"/>
  <path d="M272 120 l26 -34 l14 10 l-26 34 Z" fill="#9AA5B1" stroke="{OL}" stroke-width="2"/><path d="M298 86 l18 -12" stroke="#555" stroke-width="5"/>
 </g>
 <g class="legs">
  <path d="M146 590 Q140 680 148 762 L176 762 Q178 680 192 592 Z M254 590 Q260 680 252 762 L224 762 Q222 680 208 592 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M126 776 Q128 758 162 756 Q188 758 190 776 Q158 790 126 776 Z M210 776 Q212 758 246 756 Q272 758 274 776 Q242 790 210 776 Z" fill="#3A3A3A" stroke="{OL}" stroke-width="2"/>
  <path d="M146 768 q16 -14 32 0 M226 768 q16 -14 32 0" fill="url(#sk{u})" stroke="{OL}" stroke-width="2"/>
 </g>
 <g class="shorts"><path d="M132 480 Q200 498 268 480 L276 600 L208 604 L200 570 L192 604 L124 600 Z" fill="#3E5C8A" stroke="{OL}" stroke-width="2.2"/>
  <path d="M140 520 l40 0 M220 520 l40 0" stroke="#C9D3E6" stroke-width="2" stroke-dasharray="4 4"/></g>
 <g class="torso">
  <path d="M138 262 Q170 246 200 254 Q230 246 262 262 L272 340 Q282 420 270 490 Q200 506 130 490 Q118 420 128 340 Z" fill="#F4F1EA" stroke="{OL}" stroke-width="2.2"/>
  <path d="M138 262 Q170 246 186 252 L178 492 Q150 494 130 490 Q118 420 128 340 Z M262 262 Q230 246 214 252 L222 492 Q250 494 270 490 Q282 420 272 340 Z" fill="url(#fl{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M138 262 Q170 246 200 254 Q230 246 262 262 L272 340 Q282 420 270 490 Q200 506 130 490 Q118 420 128 340 Z" fill="url(#gloss{u})"/>
  <path d="M138 262 L116 300 M262 262 L284 300" stroke="#46602A" stroke-width="12"/>
 </g>
 <g class="arm-l">
  <path d="M120 300 Q100 352 104 400 Q110 448 116 490 L138 490 Q132 446 128 404 Q128 360 142 316 Z" fill="url(#fl{u})" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="126" cy="502" rx="14" ry="16" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M104 512 L110 566 Q126 574 142 566 L148 512 Z" fill="#FFFFFF" stroke="{OL}" stroke-width="2"/><path d="M104 512 h44" stroke="#E2443B" stroke-width="6"/>
  <path d="M112 536 q14 -8 28 0" stroke="#E9B949" stroke-width="3" fill="none"/><path d="M134 506 l10 -40" stroke="#C9A06B" stroke-width="3"/>
 </g>
 <g class="arm-r">
  <path d="M280 300 Q312 280 318 232 Q320 196 312 166 L292 170 Q298 200 294 230 Q286 268 262 290 Z" fill="url(#fl{u})" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="302" cy="156" rx="14" ry="16" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M302 150 L340 30" stroke="#333" stroke-width="5"/>
  <rect x="326" y="2" width="30" height="50" rx="5" fill="#1A1A1A" stroke="#555" stroke-width="2" transform="rotate(18 341 27)"/>
 </g>
 <g class="head">
  <path d="M182 224 L180 256 Q200 262 220 256 L218 224 Z" fill="#9A5F3A" stroke="{OL}" stroke-width="2"/>
  <ellipse cx="139" cy="160" rx="11" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/><ellipse cx="261" cy="160" rx="11" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M150 112 Q148 70 200 66 Q252 70 250 112 Q256 168 238 202 Q220 226 200 228 Q180 226 162 202 Q144 168 150 112 Z" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M146 122 Q138 70 170 54 L176 70 Q188 40 214 46 L210 62 Q240 44 256 74 L242 76 Q262 96 254 124 Q244 92 214 96 Q178 88 146 122 Z" fill="#1C1410" stroke="{OL}" stroke-width="2"/>
  {brows("naik")}{eyes("buka")}
  {nose(u)}
  <path d="M182 204 Q200 222 218 204 Q200 212 182 204 Z" fill="#F4EEE4" stroke="#6B2E22" stroke-width="2.5"/>
  <path d="M192 222 q8 8 16 0" stroke="#2A1C14" stroke-width="5" fill="none"/>
 </g>"""
    return wrap(u, body)


# ---------------- D: Si Oren (kucing oren turis) ----------------
def oren(u="d"):
    g = (f'<radialGradient id="fur{u}" cx="40%" cy="30%" r="75%"><stop offset="0" stop-color="#FFB45E"/><stop offset=".6" stop-color="#E8862E"/><stop offset="1" stop-color="#B85E1A"/></radialGradient>'
         f'<radialGradient id="belly{u}" cx="50%" cy="40%" r="60%"><stop offset="0" stop-color="#FFF4E2"/><stop offset="1" stop-color="#F2D3A8"/></radialGradient>')
    stripes = "".join(f'<path d="M{x} {y} q{dx} 8 {dx * 2} 4" stroke="#B5591A" stroke-width="7" fill="none" opacity=".75"/>'
                      for x, y, dx in ((176, 74, 6), (196, 70, 4), (214, 74, 6), (110, 360, 10), (110, 400, 10), (110, 440, 10), (270, 360, 10), (270, 400, 10), (270, 440, 10)))
    whisk = "".join(f'<path d="M{x0} {y0} Q{(x0 + x1) // 2} {y0 - 6} {x1} {y1}" stroke="#FFF" stroke-width="2" fill="none" opacity=".9"/>'
                    for x0, y0, x1, y1 in ((176, 186, 112, 176), (176, 192, 110, 196), (176, 198, 116, 214), (224, 186, 288, 176), (224, 192, 290, 196), (224, 198, 284, 214)))
    body = f"""<defs>{g}</defs>{shadow(u)}
 <g class="tail"><path d="M290 640 Q370 600 352 500 Q344 456 316 470 Q336 500 330 540 Q320 600 270 620 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M340 500 l16 6 M344 536 l16 2 M334 572 l14 -4" stroke="#B5591A" stroke-width="7"/></g>
 <g class="legs">
  <path d="M130 640 Q120 720 132 770 L184 772 Q190 720 186 650 Z M270 640 Q280 720 268 770 L216 772 Q210 720 214 650 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M136 772 q8 -10 16 0 q8 -10 16 0 q8 -10 16 0 M216 772 q8 -10 16 0 q8 -10 16 0 q8 -10 16 0" stroke="{OL}" stroke-width="2" fill="none"/>
 </g>
 <g class="torso">
  <path d="M120 300 Q200 250 280 300 Q320 420 300 600 Q200 680 100 600 Q80 420 120 300 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M150 330 Q200 300 250 330 Q270 440 250 600 Q200 640 150 600 Q130 440 150 330 Z" fill="url(#belly{u})"/>
  <path d="M120 290 Q200 330 280 290 L286 308 Q200 352 114 308 Z" fill="#E2443B" stroke="{OL}" stroke-width="2"/>
  <path d="M244 314 L254 392 L276 386 L262 310 Z" fill="#E2443B" stroke="{OL}" stroke-width="2"/>
  <path d="M168 318 L190 380 M232 318 L210 380" stroke="#222" stroke-width="3"/>
  <rect x="172" y="378" width="56" height="38" rx="6" fill="#2B2B2B" stroke="{OL}" stroke-width="2"/><circle cx="200" cy="397" r="12" fill="#444" stroke="#888" stroke-width="3"/>
 </g>
 <g class="arm-l"><path d="M120 330 Q86 380 92 450 L122 452 Q118 392 146 352 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.2"/>
  <circle cx="106" cy="462" r="18" fill="url(#belly{u})" stroke="{OL}" stroke-width="2.2"/>
  <rect x="70" y="440" width="44" height="58" rx="5" fill="#7A1F2B" stroke="{OL}" stroke-width="2" transform="rotate(-10 92 470)"/><circle cx="92" cy="466" r="9" fill="none" stroke="#E9B949" stroke-width="2" transform="rotate(-10 92 470)"/></g>
 <g class="arm-r"><path d="M280 330 Q318 360 330 300 Q334 270 326 250 L304 258 Q310 284 302 300 Q290 320 256 350 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.2"/>
  <circle cx="316" cy="244" r="18" fill="url(#belly{u})" stroke="{OL}" stroke-width="2.2"/></g>
 {stripes}
 <g class="head">
  <path d="M128 120 L136 36 L188 90 Z M272 120 L264 36 L212 90 Z" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M140 104 L144 58 L176 92 Z M260 104 L256 58 L224 92 Z" fill="#F4A5A5"/>
  <ellipse cx="200" cy="160" rx="96" ry="86" fill="url(#fur{u})" stroke="{OL}" stroke-width="2.4"/>
  <ellipse cx="200" cy="196" rx="52" ry="38" fill="url(#belly{u})"/>
  <g class="kacamata"><path d="M150 92 q18 -10 36 0 q-2 16 -18 16 q-16 0 -18 -16 Z M214 92 q18 -10 36 0 q-2 16 -18 16 q-16 0 -18 -16 Z" fill="#1A1A1A" stroke="#555" stroke-width="2"/><path d="M186 92 q14 -6 28 0" stroke="#555" stroke-width="3" fill="none"/></g>
  <ellipse cx="170" cy="150" rx="17" ry="20" fill="#CFE36A" stroke="{OL}" stroke-width="2.2"/><ellipse cx="230" cy="150" rx="17" ry="20" fill="#CFE36A" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="170" cy="152" rx="5" ry="15" fill="#120C08"/><ellipse cx="230" cy="152" rx="5" ry="15" fill="#120C08"/>
  <circle cx="175" cy="143" r="3.5" fill="#fff"/><circle cx="235" cy="143" r="3.5" fill="#fff"/>
  <path d="M152 128 q18 6 34 0 M214 128 q16 6 34 0" stroke="{OL}" stroke-width="3" fill="none"/>
  <path d="M190 180 h20 l-10 12 Z" fill="#E87A8A" stroke="{OL}" stroke-width="2"/>
  <path d="M200 192 v8 q-10 12 -20 2 M200 200 q10 12 20 2" stroke="{OL}" stroke-width="2.5" fill="none"/>
  {whisk}
 </g>"""
    return wrap(u, body, "10 0 380 820")
