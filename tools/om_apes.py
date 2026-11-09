#!/usr/bin/env python3
"""Maskot Turis Apes — "Om Apes", versi semi-realistis (SVG murni, digambar tanpa Codex). viewBox 10 30 380 790.

Dipilih pemilik 2026-11-09 (konsep B → versi semi-realistis "A"). Ciri tetap: topi pancing biru, kumis tebal, hidung merah,
celana pendek, sandal jepit. Berganti tiap episode: barang di tangan (PROPS), baju (kaos warna + tulisan / jaket), syal, kacamata.
Bagian ber-<g class> (legs, shorts, torso, arm-l, arm-r, head, eyes, mouth, hat, kacamata) untuk animasi GSAP:
kedip = tukar eye "buka"/"tutup", mulut ikut narasi = tukar mth "tutup"/"bicara" sesuai timing kata TTS.

  from om_apes import om_apes
  svg = om_apes(u="s01", eye="lebar", brow="naik", mth="o", arms="angkat", hat_up=True, kaos="I ♥ TOKYO", props=("peta", "kamera"))

eye: buka | tutup | lebar · brow: biasa | naik | sedih · mth: tutup | bicara | o | sedih | senyum · arms: turun | angkat
props: kresek-putih kresek-merah koper kamera payung peta es-teh kotak-oleh kosong · baju: kaos | jaket
u = id unik per SVG dalam satu halaman (gradien/filter tidak boleh bentrok).
Lab & alternatif tokoh (Bude Rempong, Mas Ngirit, Si Oren, versi kartun): projects/turis-apes-lab/.
"""
import html

OL = "#3B2416"   # garis tipis cokelat tua
PROPS = ("kresek-putih", "kresek-merah", "koper", "kamera", "payung", "peta", "es-teh", "kotak-oleh", "kosong")


def defs(u):
    return f"""<defs>
 <radialGradient id="sk{u}" cx="42%" cy="35%" r="70%"><stop offset="0" stop-color="#E2A873"/><stop offset=".55" stop-color="#BC7C4C"/><stop offset="1" stop-color="#8A5131"/></radialGradient>
 <linearGradient id="arm{u}" x1="0" x2="1"><stop offset="0" stop-color="#8E5634"/><stop offset=".45" stop-color="#C98B58"/><stop offset="1" stop-color="#9A5F3A"/></linearGradient>
 <radialGradient id="gloss{u}" cx="38%" cy="30%" r="80%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".5"/><stop offset=".55" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></radialGradient>
 <linearGradient id="armgloss{u}" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".25"/><stop offset=".45" stop-color="#fff" stop-opacity=".2"/><stop offset="1" stop-color="#000" stop-opacity=".2"/></linearGradient>
 <linearGradient id="hat{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6D9BDB"/><stop offset=".6" stop-color="#3E6FB8"/><stop offset="1" stop-color="#2A4F8C"/></linearGradient>
 <linearGradient id="shorts{u}" x1="0" x2="1"><stop offset="0" stop-color="#A38E63"/><stop offset=".5" stop-color="#CDB98E"/><stop offset="1" stop-color="#9C875D"/></linearGradient>
 <radialGradient id="nose{u}" cx="50%" cy="60%" r="50%"><stop offset="0" stop-color="#D9604F" stop-opacity=".75"/><stop offset="1" stop-color="#D9604F" stop-opacity="0"/></radialGradient>
 <radialGradient id="tear{u}" cx="40%" cy="30%"><stop offset="0" stop-color="#FFFFFF" stop-opacity=".95"/><stop offset="1" stop-color="#8FD3FF" stop-opacity=".7"/></radialGradient>
 <filter id="soft{u}"><feGaussianBlur stdDeviation="6"/></filter>
 <filter id="paint{u}" x="-5%" y="-5%" width="110%" height="110%">
  <feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="7" result="n"/>
  <feColorMatrix in="n" type="matrix" values="0 0 0 0 .2  0 0 0 0 .13  0 0 0 0 .08  0 0 0 .35 0" result="g"/>
  <feComposite in="g" in2="SourceGraphic" operator="in" result="gi"/>
  <feBlend in="SourceGraphic" in2="gi" mode="multiply"/>
 </filter>
 <pattern id="stub{u}" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="2" cy="3" r=".9" fill="#3A2618" opacity=".35"/><circle cx="5.5" cy="6" r=".8" fill="#3A2618" opacity=".3"/></pattern>
</defs>"""


def eyes(e):
    if e == "tutup":
        return (f'<path d="M166 148 Q179 155 192 148" stroke="{OL}" stroke-width="3" fill="none"/>'
                f'<path d="M208 148 Q221 155 234 148" stroke="{OL}" stroke-width="3" fill="none"/>'
                '<path d="M168 154 Q179 160 190 155 M210 155 Q221 160 232 154" stroke="#8E5634" stroke-width="2" opacity=".6" fill="none"/>')
    big = e == "lebar"
    ry = 9 if big else 6
    out = ""
    for cx in (179, 221):
        out += (f'<ellipse cx="{cx}" cy="146" rx="{13 if big else 12}" ry="{ry}" fill="#FBF6EE" stroke="{OL}" stroke-width="2.2"/>'
                f'<circle cx="{cx + (0 if big else 1)}" cy="146" r="{4 if big else 5}" fill="#4A2E1C"/>'
                f'<circle cx="{cx + (0 if big else 1)}" cy="146" r="{2 if big else 2.4}" fill="#120C08"/>'
                f'<circle cx="{cx + 2.4}" cy="144" r="1.3" fill="#fff"/>'
                f'<path d="M{cx - 13} {146 - ry + 2} Q{cx} {146 - ry - 5} {cx + 13} {146 - ry + 2}" stroke="{OL}" stroke-width="3" fill="none"/>')
    out += '<path d="M168 155 Q179 160 190 156 M210 156 Q221 160 232 155" stroke="#8E5634" stroke-width="2" opacity=".55" fill="none"/>'
    return f'<g class="eyes">{out}</g>'


def brows(e):
    if e == "sedih":
        return ('<path d="M164 132 Q176 124 192 122" stroke="#2A1C14" stroke-width="7" stroke-linecap="round" fill="none"/>'
                '<path d="M208 122 Q224 124 236 132" stroke="#2A1C14" stroke-width="7" stroke-linecap="round" fill="none"/>')
    dy = -10 if e == "naik" else 0
    return (f'<path d="M163 {131 + dy} Q177 {120 + dy} 193 {128 + dy}" stroke="#2A1C14" stroke-width="7" stroke-linecap="round" fill="none"/>'
            f'<path d="M207 {128 + dy} Q223 {120 + dy} 237 {131 + dy}" stroke="#2A1C14" stroke-width="7" stroke-linecap="round" fill="none"/>'
            f'<path d="M166 {130 + dy} Q177 {124 + dy} 188 {127 + dy}" stroke="#8A8580" stroke-width="2" opacity=".7" fill="none"/>')


def mouth(m):
    return {
        "tutup": '<path d="M188 214 Q200 218 212 214" stroke="#6B2E22" stroke-width="3" fill="none"/>',
        "bicara": '<ellipse cx="200" cy="215" rx="10" ry="6" fill="#4A1814"/><path d="M192 211 h16" stroke="#F1E9DD" stroke-width="3"/>',
        "o": '<ellipse cx="200" cy="218" rx="9" ry="13" fill="#3A120E" stroke="#6B2E22" stroke-width="2"/>',
        "sedih": '<path d="M186 220 Q200 208 214 220" stroke="#6B2E22" stroke-width="3.5" fill="none"/>',
        "senyum": '<path d="M184 208 Q200 228 216 208 Q200 216 184 208 Z" fill="#F4EEE4" stroke="#6B2E22" stroke-width="2.5"/>',
    }[m]


def mustache():
    s = "".join(f'<path d="M{x} {y} q{dx} 6 {dx * 2} 9" stroke="#5A4A40" stroke-width="1.4" fill="none" opacity=".8"/>'
                for x, y, dx in ((180, 194, -3), (188, 192, -2), (196, 192, -1), (204, 192, 1), (212, 192, 2), (220, 194, 3)))
    return '<path d="M168 200 Q182 186 200 192 Q218 186 232 200 Q226 210 212 206 Q200 202 188 206 Q174 210 168 200 Z" fill="#2A1C14"/>' + s


def prop_svg(name, hx, s):
    """Barang di tangan (tangan di hx, y≈518). s = -1 kiri / 1 kanan."""
    if name.startswith("kresek"):
        col = "#E2443B" if name.endswith("merah") else "#FFFFFF"
        return (f'<path d="M{hx - 26} 528 L{hx - 36} 634 Q{hx} 652 {hx + 36} 634 L{hx + 26} 528 Z" fill="{col}" fill-opacity=".82" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M{hx - 18} 548 l10 30 M{hx + 8} 560 l-6 44 M{hx - 26} 600 q20 10 44 -4" stroke="#fff" stroke-width="2.5" opacity=".7" fill="none"/>'
                f'<path d="M{hx - 20} 530 q4 -26 12 -14 M{hx + 20} 530 q-4 -26 -12 -14" stroke="{OL}" stroke-width="2.5" fill="none"/>')
    if name == "koper":
        x = hx + 40 * s
        return (f'<path d="M{hx} 520 L{x} 600" stroke="#6B7280" stroke-width="6"/>'
                f'<rect x="{x - 42}" y="598" width="84" height="164" rx="12" fill="#2F8F83" stroke="{OL}" stroke-width="2.2"/>'
                f'<path d="M{x - 24} 606 v148 M{x + 24} 606 v148" stroke="#1F6B62" stroke-width="3"/>'
                f'<rect x="{x - 30}" y="640" width="26" height="18" rx="3" fill="#F2C94C" stroke="{OL}" stroke-width="1.5" transform="rotate(-8 {x} 650)"/>'
                f'<circle cx="{x - 26}" cy="770" r="7" fill="#222"/><circle cx="{x + 26}" cy="770" r="7" fill="#222"/>')
    if name == "kamera":
        return (f'<path d="M{hx - 8} 524 L{hx - 4} 552 M{hx + 8} 524 L{hx + 4} 552" stroke="#222" stroke-width="3"/>'
                f'<rect x="{hx - 30}" y="550" width="60" height="40" rx="7" fill="#2B2B2B" stroke="{OL}" stroke-width="2"/>'
                f'<rect x="{hx - 22}" y="544" width="18" height="8" rx="2" fill="#2B2B2B"/>'
                f'<circle cx="{hx + 2}" cy="570" r="14" fill="#444" stroke="#888" stroke-width="3"/><circle cx="{hx + 5}" cy="566" r="4" fill="#9CC9FF" opacity=".8"/>')
    if name == "payung":
        return (f'<path d="M{hx} 516 L{hx + 6 * s} 784" stroke="#444" stroke-width="5"/>'
                f'<path d="M{hx} 548 Q{hx - 24} 640 {hx + 4 * s} 744 Q{hx + 30} 640 {hx + 8} 548 Z" fill="#7B4FB0" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M{hx + 4} 556 Q{hx - 8} 640 {hx + 4} 736" stroke="#5E3A8C" stroke-width="2" fill="none"/>'
                f'<path d="M{hx} 510 q-14 -6 -16 8" stroke="#5A3A22" stroke-width="7" fill="none"/>')
    if name == "peta":
        return (f'<g transform="rotate({-12 * s} {hx} 520)"><path d="M{hx - 38} 498 L{hx + 38} 498 L{hx + 34} 546 L{hx - 34} 546 Z" fill="#F3E7C9" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M{hx - 13} 498 l-2 48 M{hx + 12} 498 l-2 48" stroke="#C9B48A" stroke-width="2"/>'
                f'<path d="M{hx - 30} 512 q14 10 26 -2 q12 -10 26 6" stroke="#4D96FF" stroke-width="3" fill="none"/>'
                f'<circle cx="{hx + 18}" cy="530" r="4" fill="#E2443B"/></g>')
    if name == "es-teh":
        return (f'<path d="M{hx - 14} 530 Q{hx - 24} 580 {hx - 6} 600 Q{hx + 8} 606 {hx + 18} 594 Q{hx + 26} 560 {hx + 12} 530 Z" fill="#C8742A" fill-opacity=".85" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M{hx - 10} 548 q10 6 20 0" stroke="#fff" stroke-width="2" opacity=".6" fill="none"/>'
                f'<path d="M{hx - 2} 530 L{hx + 10} 484" stroke="#E2443B" stroke-width="5"/>'
                f'<path d="M{hx - 14} 530 q14 -8 26 0" stroke="#F4E1A0" stroke-width="4" fill="none"/>')
    if name == "kotak-oleh":
        return (f'<rect x="{hx - 34}" y="526" width="68" height="56" rx="4" fill="#E9B949" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M{hx} 526 v56 M{hx - 34} 552 h68" stroke="#C0392B" stroke-width="6"/>'
                f'<path d="M{hx} 526 q-16 -16 -20 -2 q10 6 20 2 q16 -16 20 -2 q-10 6 -20 2" stroke="#C0392B" stroke-width="4" fill="none"/>')
    return ""


def arms_down(u, props, sleeve):
    fill = sleeve or f"url(#arm{u})"
    gl = f'<path d="{{d}}" fill="url(#armgloss{u})"/>' if sleeve else ""
    dL = "M92 336 Q76 382 80 424 Q90 468 94 506 L118 506 Q114 464 108 428 Q112 388 124 348 Z"
    dR = "M308 336 Q324 382 320 424 Q310 468 306 506 L282 506 Q286 464 292 428 Q288 388 276 348 Z"
    L = (f'<path d="{dL}" fill="{fill}" stroke="{OL}" stroke-width="2.2"/>' + gl.replace("{d}", dL)
         + f'<ellipse cx="104" cy="518" rx="15" ry="17" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>' + prop_svg(props[0], 104, -1))
    R = (f'<path d="{dR}" fill="{fill}" stroke="{OL}" stroke-width="2.2"/>' + gl.replace("{d}", dR)
         + f'<ellipse cx="296" cy="518" rx="15" ry="17" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>' + prop_svg(props[1], 296, 1))
    return f'<g class="arm-l">{L}</g>', f'<g class="arm-r">{R}</g>'


def arms_up(u, props, sleeve):
    fill = sleeve or f"url(#arm{u})"
    L = (f'<path d="M112 290 Q78 262 66 212 Q58 168 70 122 L94 124 Q86 166 92 206 Q102 244 132 268 Z" fill="{fill}" stroke="{OL}" stroke-width="2.2"/>'
         f'<ellipse cx="82" cy="110" rx="16" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>'
         f'<path d="M72 96 v-12 M80 94 v-14 M88 94 v-13 M95 98 v-10" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    R = (f'<path d="M288 290 Q322 262 334 212 Q342 168 330 122 L306 124 Q314 166 308 206 Q298 244 268 268 Z" fill="{fill}" stroke="{OL}" stroke-width="2.2"/>'
         f'<ellipse cx="318" cy="110" rx="16" ry="18" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>'
         f'<path d="M328 96 v-12 M320 94 v-14 M312 94 v-13 M305 98 v-10" stroke="{OL}" stroke-width="5" stroke-linecap="round"/>')
    # barang jatuh ke tanah
    drop = "".join(f'<g transform="translate({dx} 250) rotate({rot} {hx} 560)">{prop_svg(p, hx, s)}</g>'
                   for p, hx, s, dx, rot in ((props[0], 104, -1, -20, -24), (props[1], 296, 1, 20, 20)) if p not in ("koper", "payung"))
    return f'<g class="arm-l">{L}</g>', f'<g class="arm-r">{R}</g><g class="dropped">{drop}</g>'


def om_apes(u="a", eye="buka", brow="biasa", mth="tutup", arms="turun", tears=False, sweat=False, hat_up=False,
            props=("kresek-putih", "kresek-merah"), baju="kaos", warna="#FFFFFF", kaos="I ♥ ???", syal=None, kacamata=False):
    """baju: kaos | jaket (lengan panjang, tebal). warna = warna baju. kaos = tulisan (kaos saja). syal = warna/None."""
    jaket = baju == "jaket"
    sleeve_fill = warna if jaket else None
    al, ar = (arms_up if arms == "angkat" else arms_down)(u, props, sleeve_fill)
    torso_d = "M112 262 Q150 240 178 246 Q200 258 222 246 Q250 240 288 262 L300 330 Q320 420 300 492 Q200 522 100 492 Q80 420 100 330 Z"
    if jaket:
        torso_d = "M108 258 Q150 236 178 242 Q200 254 222 242 Q250 236 292 258 L306 330 Q326 420 306 500 Q200 530 94 500 Q74 420 94 330 Z"
    if jaket:
        sleeves = ""
    elif arms == "angkat":
        sleeves = (f'<path d="M112 262 Q96 254 88 236 L114 220 Q124 244 140 252 Z" fill="{warna}" stroke="{OL}" stroke-width="2.2"/>'
                   f'<path d="M288 262 Q304 254 312 236 L286 220 Q276 244 260 252 Z" fill="{warna}" stroke="{OL}" stroke-width="2.2"/>')
    else:
        sleeves = (f'<path d="M112 262 Q90 292 86 338 L124 350 Q126 304 134 282 Z" fill="{warna}" stroke="{OL}" stroke-width="2.2"/>'
                   f'<path d="M112 262 Q90 292 86 338 L124 350 Q126 304 134 282 Z" fill="url(#gloss{u})"/>'
                   f'<path d="M288 262 Q310 292 314 338 L276 350 Q274 304 266 282 Z" fill="{warna}" stroke="{OL}" stroke-width="2.2"/>'
                   f'<path d="M288 262 Q310 292 314 338 L276 350 Q274 304 266 282 Z" fill="url(#gloss{u})"/>')
    jaket_svg = ("".join(f'<path d="M98 {300 + i * 42} Q200 {322 + i * 42} 302 {300 + i * 42}" stroke="#000" stroke-opacity=".2" stroke-width="3" fill="none"/>' for i in range(5))
                 + f'<path d="M200 256 V516" stroke="{OL}" stroke-width="2.5"/><rect x="194" y="296" width="12" height="18" rx="2" fill="#D0D0D0" stroke="{OL}" stroke-width="1.2"/>'
                 + f'<path d="M150 250 Q200 236 250 250 Q240 266 200 268 Q160 266 150 250 Z" fill="#F1EDE6" stroke="{OL}" stroke-width="2"/>') if jaket else ""
    kfs = 26 if len(kaos) <= 9 else 21
    kaos_txt = "" if jaket else (f'<text x="200" y="392" text-anchor="middle" font-family="Hand" font-weight="700" font-size="{kfs}" fill="#1D3557" opacity=".9">'
                                 + html.escape(kaos).replace("♥", '<tspan fill="#E2443B">♥</tspan>') + '</text>')
    syal_svg = (f'<path d="M166 236 Q200 262 234 236 L238 254 Q200 282 162 254 Z" fill="{syal}" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M214 258 L222 334 L242 330 L228 254 Z" fill="{syal}" stroke="{OL}" stroke-width="2"/>'
                f'<path d="M218 292 h20 M220 310 h20" stroke="#fff" stroke-width="4" opacity=".7"/>') if syal else ""
    kaca_svg = ('<g class="kacamata"><path d="M160 92 q16 -8 32 0 q-2 14 -16 14 q-14 0 -16 -14 Z M208 92 q16 -8 32 0 q-2 14 -16 14 q-14 0 -16 -14 Z" fill="#1A1A1A" stroke="#555" stroke-width="2"/>'
                '<path d="M192 92 q8 -4 16 0" stroke="#555" stroke-width="3" fill="none"/><path d="M166 90 l12 -3" stroke="#fff" stroke-width="2" opacity=".6"/></g>') if kacamata else ""
    tear = (f'<path d="M172 156 q-6 30 -2 64 q6 4 10 0 q-2 -30 -2 -62 Z" fill="url(#tear{u})"/>'
            f'<path d="M228 156 q6 30 2 64 q-6 4 -10 0 q2 -30 2 -62 Z" fill="url(#tear{u})"/>') if tears else ""
    swt = f'<path d="M252 112 q10 16 0 24 q-10 -8 0 -24 Z" fill="url(#tear{u})" stroke="#5AA7D8" stroke-width="1.5"/>' if sweat else ""
    hat_t = ' transform="translate(6 -40) rotate(-12 200 90)"' if hat_up else ""
    body = f"""
 <ellipse cx="200" cy="792" rx="150" ry="16" fill="#000" opacity=".28" filter="url(#soft{u})"/>
 <g class="legs">
  <path d="M120 588 Q112 650 124 700 Q128 735 128 762 L156 762 Q156 730 162 698 Q172 650 172 592 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M280 588 Q288 650 276 700 Q272 735 272 762 L244 762 Q244 730 238 698 Q228 650 228 592 Z" fill="url(#arm{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M130 640 l6 4 M136 668 l6 3 M148 700 l5 4 M262 650 l-6 4 M258 690 l-6 3" stroke="#3A2618" stroke-width="1.2" opacity=".5"/>
  <path d="M102 776 Q104 760 140 758 Q174 760 176 776 Q140 790 102 776 Z" fill="#2E5FA8" stroke="{OL}" stroke-width="2"/>
  <path d="M224 776 Q226 760 260 758 Q296 760 298 776 Q262 790 224 776 Z" fill="#2E5FA8" stroke="{OL}" stroke-width="2"/>
  <path d="M120 768 q20 -16 40 0 M240 768 q20 -16 40 0" fill="url(#sk{u})" stroke="{OL}" stroke-width="2"/>
  <path d="M140 770 l0 -12 M260 770 l0 -12" stroke="#1E3F75" stroke-width="4"/>
 </g>
 <g class="shorts">
  <path d="M104 484 Q200 512 296 484 L304 594 L212 600 L200 560 L188 600 L96 594 Z" fill="url(#shorts{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M112 522 h44 v26 h-44 Z M244 522 h44 v26 h-44 Z" fill="#B8A479" stroke="{OL}" stroke-width="1.8"/>
  <path d="M200 500 v58 M150 560 q6 18 2 32 M252 560 q-6 18 -2 32" stroke="#7E6B48" stroke-width="2" fill="none"/>
 </g>
 <g class="torso">
  <path d="{torso_d}" fill="{warna}" stroke="{OL}" stroke-width="2.2"/>
  <path d="{torso_d}" fill="url(#gloss{u})"/>
  <path d="M178 248 Q200 270 222 248" stroke="{OL}" stroke-width="2.5" fill="{warna}"/>
  <path d="M130 300 q-10 40 -6 80 M276 300 q10 40 4 82 M150 470 q50 14 104 -2 M232 290 q14 20 10 40" stroke="#000" stroke-opacity=".15" stroke-width="2.5" fill="none"/>
  {jaket_svg}{kaos_txt}{sleeves}
 </g>
 {al}{ar}
 <g class="head">
  <path d="M178 224 L176 254 Q200 262 224 254 L222 224 Z" fill="#9A5F3A" stroke="{OL}" stroke-width="2"/>
  <ellipse cx="137" cy="160" rx="12" ry="20" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <ellipse cx="263" cy="160" rx="12" ry="20" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.2"/>
  <path d="M148 112 Q146 66 200 62 Q254 66 252 112 Q260 172 240 206 Q222 232 200 234 Q178 232 160 206 Q140 172 148 112 Z" fill="url(#sk{u})" stroke="{OL}" stroke-width="2.4"/>
  <path d="M158 196 Q176 232 200 234 Q224 232 242 196 Q236 222 200 236 Q164 222 158 196 Z" fill="url(#stub{u})"/>
  <path d="M176 236 Q200 246 224 236" stroke="#8E5634" stroke-width="2" fill="none" opacity=".7"/>
  <path d="M148 120 Q146 150 150 168 M252 120 Q254 150 250 168" stroke="#5E5450" stroke-width="7" fill="none" opacity=".85"/>
  <path d="M146 128 Q144 146 148 160 M254 128 Q256 146 252 160" stroke="#A7A19B" stroke-width="2" fill="none"/>
  <ellipse cx="200" cy="112" rx="56" ry="12" fill="#5A3420" opacity=".35" filter="url(#soft{u})"/>
  <ellipse cx="166" cy="176" rx="14" ry="9" fill="#D9604F" opacity=".22"/><ellipse cx="234" cy="176" rx="14" ry="9" fill="#D9604F" opacity=".22"/>
  {brows(brow)}{eyes(eye)}
  <path d="M200 148 Q196 170 189 179 Q196 188 210 182" stroke="#7A4428" stroke-width="2.4" fill="none"/>
  <ellipse cx="200" cy="178" rx="13" ry="10" fill="url(#nose{u})"/>
  <path d="M170 186 Q164 200 172 214 M230 186 Q236 200 228 214" stroke="#8E5634" stroke-width="2" fill="none" opacity=".55"/>
  {mustache()}
  <g class="mouth">{mouth(mth)}</g>
  {tear}{swt}
  <g class="hat"{hat_t}>
   <path d="M140 110 Q142 54 200 50 Q258 54 260 110 Z" fill="url(#hat{u})" stroke="{OL}" stroke-width="2.4"/>
   <path d="M150 98 Q200 84 250 98" stroke="#2A4F8C" stroke-width="7" fill="none"/>
   <path d="M150 104 Q200 92 250 104" stroke="#C9D8F0" stroke-width="1.5" stroke-dasharray="5 5" fill="none"/>
   <path d="M116 114 Q200 88 284 114 Q288 128 272 130 Q200 110 128 130 Q112 128 116 114 Z" fill="url(#hat{u})" stroke="{OL}" stroke-width="2.4"/>
   <path d="M126 122 Q200 102 274 122" stroke="#C9D8F0" stroke-width="1.5" stroke-dasharray="5 5" fill="none"/>
   <path d="M168 66 Q186 58 204 60" stroke="#A9C4EC" stroke-width="5" fill="none" opacity=".6"/>
   {kaca_svg}
  </g>
 </g>
 {syal_svg}"""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="10 30 380 790">{defs(u)}'
            f'<g filter="url(#paint{u})" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')


om_real = om_apes   # nama lama prototipe


if __name__ == "__main__":
    import argparse, pathlib
    ap = argparse.ArgumentParser(); ap.add_argument("--sheet", required=True); a = ap.parse_args()
    font = (pathlib.Path(__file__).resolve().parent.parent / "library/hf-base/assets/fonts/kalam-latin-700-normal.woff2").as_uri()
    looks = [("pasrah", dict(eye="tutup")), ("bicara", dict(mth="bicara")),
             ("kaget", dict(eye="lebar", brow="naik", mth="o", arms="angkat", sweat=True, hat_up=True)),
             ("nangis", dict(eye="tutup", brow="sedih", mth="sedih", tears=True)), ("senang", dict(mth="senyum", kacamata=True, props=("es-teh", "kamera"))),
             ("dingin", dict(baju="jaket", warna="#C0392B", syal="#2F5D8C", props=("koper", "kosong")))]
    figs = "".join(f'<figure>{om_apes(u=str(i), **kw)}<figcaption>{n}</figcaption></figure>' for i, (n, kw) in enumerate(looks))
    pathlib.Path(a.sheet).write_text(f"""<!doctype html><meta charset="utf-8"><style>@font-face{{font-family:Hand;src:url({font});font-weight:700}}
body{{margin:0;width:1980px;font-family:Hand;background:linear-gradient(#cfdbe6,#9fb3c4)}}.g{{display:flex}}figure{{margin:0;text-align:center}}
svg{{width:325px;height:700px}}figcaption{{font-size:40px;color:#fff;-webkit-text-stroke:8px #1D3557;paint-order:stroke fill}}</style><div class="g">{figs}</div>""")
    print(a.sheet)
