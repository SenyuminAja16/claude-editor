#!/usr/bin/env python3
"""Om Apes versi 2D flat bersambungan (usulan B, 2026-11-11) + tokoh pendukung dari rig yang sama.

Gaya: isian rata, garis cokelat tua tebal, satu warna bayangan per bagian, palet dewasa (bukan warna mainan).
Ciri tetap Om Apes: topi pancing biru, kumis tebal + jenggot dagu, hidung kemerahan, kaos (warna/tulisan per episode),
celana pendek kargo krem, sandal jepit biru.

Rig: titik asal = tengah panggul (0, 0), sumbu y ke bawah, tinggi ±860 unit (kaki di y ≈ +335, puncak topi ≈ −520).
Tiap sendi = <g transform="translate(..) rotate(sudut)"><g id="<u>-<sendi>">…</g></g>, segmen mengarah ke +y pada sudut 0.
Sudut positif = searah jarum jam (ujung segmen bergeser ke kiri layar). Sendi: lengan-l/-r, siku-l/-r, paha-l/-r, lutut-l/-r, kepala.
"l" = sisi kiri layar. turn (−1…1) = arah hadap (+ = menghadap kanan layar); anggota badan sisi jauh digambar di belakang badan.

  from om_flat import tokoh, OM, POSE
  svg = tokoh("om1", OM, POSE["kaget"], x=400, y=700, h=640)            # <g> siap ditempel di SVG adegan
  svg = tokoh("ks1", KASIR, dict(POSE["tolak"], turn=-0.4), x=1300, y=700, h=600)

Pose = dict sudut + ekspresi: eye buka|tutup|lebar|senang · brow biasa|naik|sedih|marah · mth tutup|bicara|o|senyum|sedih|meringis
· tangan-l/-r buka|kepal|tunjuk|pegang · topi_naik · lompat (unit) · pegang = fungsi(x, y) → SVG benda di koordinat dunia tokoh.
CLI: python3 tools/om_flat.py lembar <out.png>  → lembar tokoh pembanding (pakai Chrome headless).
"""
import html, math, pathlib, subprocess, sys

OL = "#2B1B12"
SW = 6


def shade(hexc, f=0.82):
    h = hexc.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    return "#%02X%02X%02X" % tuple(max(0, min(255, int(c * f))) for c in (r, g, b))


# ---------------- tokoh (parameter tampilan) ----------------
OM = dict(kulit="#B97A4E", rambut="#2B1B12", kaos="#5DBB63", tulisan="I ♥ HARARE", celana="#C9B486", pendek=True,
          sandal="#2E5FA8", topi="#3D6DB5", kumis=True, jenggot=True, hidung="#C4604A", perut=1.0, celemek=None,
          rambut_gaya="tipis", sepatu=None)
KASIR = dict(kulit="#7A4A30", rambut="#1E1410", kaos="#EDEFF2", tulisan="", celana="#3A3F4B", pendek=False,
             sandal=None, topi=None, kumis=False, jenggot=False, hidung=None, perut=0.6, celemek="#B5483A",
             rambut_gaya="keriting", sepatu="#2A2522")
PEDAGANG = dict(KASIR, kulit="#8A5636", kaos="#E9B949", celemek=None, celana="#5B4A3A", rambut_gaya="pendek", perut=0.8)

POSE = {
    "berdiri": dict(),
    "jalan": dict(turn=0.75, **{"lengan-l": 22, "siku-l": -12, "lengan-r": -28, "siku-r": -28,
                                "paha-l": 24, "lutut-l": -38, "paha-r": -26, "lutut-r": 4}, mth="senyum", lompat=8),
    "menunjuk": dict(turn=0.45, **{"lengan-r": -128, "siku-r": 8, "tangan-r": "tunjuk", "lengan-l": 38, "siku-l": -118, "tangan-l": "kepal",
                                   "paha-l": 4, "paha-r": -6}, brow="naik", mth="bicara"),
    "kaget": dict(**{"lengan-l": 62, "siku-l": 104, "lengan-r": -62, "siku-r": -104, "paha-l": 10, "lutut-l": -14, "paha-r": -10, "lutut-r": 14},
                  eye="lebar", brow="naik", mth="o", topi_naik=True, lompat=34, keringat=True),
    "pegang": dict(**{"lengan-l": 22, "siku-l": -150, "lengan-r": -22, "siku-r": 150, "tangan-l": "pegang", "tangan-r": "pegang"},
                   eye="senang", mth="senyum"),
    "tolak": dict(**{"lengan-l": 30, "siku-l": 112, "tangan-l": "buka", "lengan-r": -14, "siku-r": 40},
                  brow="sedih", mth="meringis", kepala=-6),
}


def cap(x1, y1, x2, y2, w, fill, ol=True):
    """Kapsul (garis membulat) dengan garis tepi."""
    s = f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{OL}" stroke-width="{w + 2 * SW}" stroke-linecap="round" fill="none"/>' if ol else ""
    return s + f'<path d="M{x1:.1f} {y1:.1f} L{x2:.1f} {y2:.1f}" stroke="{fill}" stroke-width="{w}" stroke-linecap="round" fill="none"/>'


def joint(u, name, x, y, ang, inner):
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f})"><g id="{u}-{name}">{inner}</g></g>'


def hand(kind, kulit, flip=1):
    sk = shade(kulit, 0.85)
    if kind == "tunjuk":
        return (cap(0, 0, 0, 44, 15, kulit) + f'<circle cx="0" cy="0" r="23" fill="{kulit}" stroke="{OL}" stroke-width="{SW}"/>'
                + f'<path d="M{-10 * flip} 6 q{8 * flip} 10 {18 * flip} 4" stroke="{sk}" stroke-width="4" fill="none" stroke-linecap="round"/>')
    if kind == "buka":
        fingers = "".join(cap(8 * math.sin(math.radians(a)), 14, 58 * math.sin(math.radians(a)), 14 + 52 * math.cos(math.radians(a)), 12, kulit)
                          for a in (-30, -10, 10, 30))
        return (fingers + cap(-12 * flip, 12, -46 * flip, 30, 13, kulit)
                + f'<ellipse cx="0" cy="10" rx="21" ry="20" fill="{kulit}" stroke="{OL}" stroke-width="{SW}"/>')
    if kind == "kepal":
        return f'<circle cx="0" cy="4" r="22" fill="{kulit}" stroke="{OL}" stroke-width="{SW}"/><path d="M-12 -2 h22 M-12 8 h22" stroke="{sk}" stroke-width="4" stroke-linecap="round"/>'
    # pegang / mitten
    return (f'<ellipse cx="0" cy="6" rx="22" ry="25" fill="{kulit}" stroke="{OL}" stroke-width="{SW}"/>'
            + f'<path d="M{-16 * flip} 0 q{-10 * flip} 10 {-2 * flip} 20" stroke="{OL}" stroke-width="4" fill="none" stroke-linecap="round"/>')


def arm(u, side, A, P, look, far):
    s = -1 if side == "l" else 1
    kulit = shade(look["kulit"], 0.86) if far else look["kulit"]
    kaos = shade(look["kaos"], 0.86) if far else look["kaos"]
    up, lo = 122, 112
    hk = P.get(f"tangan-{side}", "buka" if P.get(f"siku-{side}", 0) and abs(P.get(f"siku-{side}", 0)) > 90 else "kepal")
    hk = P.get(f"tangan-{side}", "kepal")
    fore = cap(0, 0, 0, lo, 34, kulit) + joint(u, f"tangan-{side}", 0, lo + 8, 0, hand(hk, kulit, s) + P.get(f"bawa-{side}", ""))
    inner = (cap(0, 0, 0, up, 38, kulit) + joint(u, f"siku-{side}", 0, up, P.get(f"siku-{side}", 0), fore)
             + cap(0, 2, 0, 40, 50, kaos))
    return joint(u, f"lengan-{side}", A[0], A[1], P.get(f"lengan-{side}", 10 if side == "l" else -10), inner)


def leg(u, side, H, P, look, far):
    kulit = shade(look["kulit"], 0.86) if far else look["kulit"]
    cel = shade(look["celana"], 0.86) if far else look["celana"]
    th, sh = 150, 160
    turn = P.get("turn", 0)
    if look.get("sepatu"):
        foot = (f'<path d="M-22 -6 Q-24 22 0 24 L{40 * (1 if turn >= 0 else -1) + 0:.0f} 24 Q{52 * (1 if turn >= 0 else -1):.0f} 22 {44 * (1 if turn >= 0 else -1):.0f} 6 Q30 -8 0 -10 Z" '
                f'fill="{look["sepatu"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>')
    else:
        d = 1 if turn >= 0 else -1
        foot = (f'<ellipse cx="{12 * d * abs(turn) + 0:.0f}" cy="22" rx="{34 + 14 * abs(turn):.0f}" ry="10" fill="{shade(look["sandal"], 0.75)}" stroke="{OL}" stroke-width="{SW}"/>'
                + f'<ellipse cx="{12 * d * abs(turn):.0f}" cy="10" rx="{24 + 12 * abs(turn):.0f}" ry="14" fill="{kulit}" stroke="{OL}" stroke-width="{SW}"/>'
                + f'<path d="M-14 14 L{4 + 10 * d * abs(turn):.0f} 2 L{20 + 10 * d * abs(turn):.0f} 14" stroke="{look["sandal"]}" stroke-width="7" fill="none" stroke-linecap="round"/>')
    if look["pendek"]:
        shin = cap(0, 0, 0, sh, 38, kulit) + joint(u, f"kaki-{side}", 0, sh, -P.get(f"lutut-{side}", 0) - P.get(f"paha-{side}", 0), foot)
        inner = (cap(0, 0, 0, th, 44, kulit) + joint(u, f"lutut-{side}", 0, th, P.get(f"lutut-{side}", 0), shin)
                 + cap(0, -6, 0, 104, 72, cel) + f'<rect x="{-30 if side == "l" else 6}" y="46" width="24" height="30" rx="4" fill="{shade(cel, 0.9)}" stroke="{OL}" stroke-width="4"/>')
    else:
        shin = cap(0, 0, 0, sh - 6, 46, cel) + joint(u, f"kaki-{side}", 0, sh, -P.get(f"lutut-{side}", 0) - P.get(f"paha-{side}", 0), foot)
        inner = cap(0, 0, 0, th, 52, cel) + joint(u, f"lutut-{side}", 0, th, P.get(f"lutut-{side}", 0), shin)
    return joint(u, f"paha-{side}", H[0], H[1], P.get(f"paha-{side}", 3 if side == "l" else -3), inner)


def head(u, look, P):
    t = P.get("turn", 0)
    fx = 24 * t
    sk, ol = look["kulit"], OL
    eye, brow, mth = P.get("eye", "buka"), P.get("brow", "biasa"), P.get("mth", "tutup")
    out = []
    # telinga (sisi jauh hilang saat menoleh)
    for sx in (-1, 1):
        if t * sx > 0.35:
            continue
        ex = sx * (72 - 14 * abs(t)) - 10 * t
        out.append(f'<ellipse cx="{ex:.0f}" cy="-84" rx="15" ry="20" fill="{sk}" stroke="{ol}" stroke-width="{SW}"/>')
    out.append(f'<path d="M-70 -110 Q-74 -30 -30 -8 Q0 4 30 -8 Q74 -30 70 -110 Q66 -176 0 -180 Q-66 -176 -70 -110 Z" '
               f'transform="translate({-6 * t:.1f} 0)" fill="{sk}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>')
    # rambut
    hr = look["rambut"]
    if look["rambut_gaya"] == "keriting":
        bumps = " ".join(f"A20 20 0 0 1 {x} {y}" for x, y in [(-50, -168), (-22, -186), (8, -188), (38, -180), (62, -160), (72, -128)])
        out.append(f'<path d="M-72 -120 A20 20 0 0 1 -66 -150 {bumps} Q60 -140 30 -150 Q-20 -160 -54 -132 Q-62 -124 -72 -120 Z" '
                   f'transform="translate({-6 * t:.1f} 0)" fill="{hr}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>')
    elif look["rambut_gaya"] == "pendek":
        out.append(f'<path d="M-70 -112 Q-72 -184 0 -186 Q72 -184 70 -112 Q56 -150 0 -152 Q-56 -150 -70 -112 Z" transform="translate({-6 * t:.1f} 0)" fill="{hr}" stroke="{ol}" stroke-width="{SW}"/>')
    else:  # tipis: cambang di bawah topi
        for sx in (-1, 1):
            if t * sx > 0.35:
                continue
            out.append(f'<path d="M{sx * 66 - 6 * t:.0f} -132 q{sx * 4} 18 0 34 l{-sx * 10} -4 q{sx * 2} -14 -2 -28 Z" fill="{hr}"/>')
    # mata
    ey = -100
    for sx in (-1, 1):
        cx = fx + sx * (27 - 6 * abs(t)) + (4 * t if sx * t < 0 else 0)
        if eye == "tutup":
            out.append(f'<path d="M{cx - 13:.0f} {ey} q13 9 26 0" stroke="{ol}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        elif eye == "senang":
            out.append(f'<path d="M{cx - 13:.0f} {ey + 4} q13 -14 26 0" stroke="{ol}" stroke-width="5" fill="none" stroke-linecap="round"/>')
        else:
            rx, ry, pr = (17, 20, 6) if eye == "lebar" else (13, 16, 7)
            out.append(f'<ellipse cx="{cx:.1f}" cy="{ey}" rx="{rx}" ry="{ry}" fill="#FFFFFF" stroke="{ol}" stroke-width="4"/>'
                       f'<circle cx="{cx + 5 * t + P.get("lirik", 0) * 5:.1f}" cy="{ey + 2}" r="{pr}" fill="{ol}"/>')
        # alis
        by = ey - (30 if brow == "naik" or eye == "lebar" else 24)
        a = {"biasa": 0, "naik": -4, "sedih": 14, "marah": -16}.get(brow, 0) * sx
        out.append(f'<path d="M{cx - 15:.0f} {by + a * 0.0:.0f} L{cx + 15:.0f} {by:.0f}" transform="rotate({a} {cx:.0f} {by})" '
                   f'stroke="{look["rambut"]}" stroke-width="9" stroke-linecap="round"/>')
    # hidung
    nx = fx + 12 * t
    if look.get("hidung"):
        out.append(f'<ellipse cx="{nx:.1f}" cy="-70" rx="16" ry="14" fill="{look["hidung"]}" stroke="{ol}" stroke-width="4"/>')
    else:
        out.append(f'<path d="M{nx - 8:.0f} -78 q10 10 0 16 q8 2 14 -2" stroke="{shade(sk, 0.7)}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    # mulut
    my = -40 if look.get("kumis") else -44
    mx = fx + 6 * t
    m = {"tutup": f'<path d="M{mx - 14} {my} q14 5 28 0" stroke="{ol}" stroke-width="5" fill="none" stroke-linecap="round"/>',
         "bicara": f'<path d="M{mx - 16} {my - 4} q16 22 32 0 Z" fill="#6B2A22" stroke="{ol}" stroke-width="4" stroke-linejoin="round"/>',
         "o": f'<ellipse cx="{mx}" cy="{my + 4}" rx="13" ry="16" fill="#6B2A22" stroke="{ol}" stroke-width="4"/>',
         "senyum": f'<path d="M{mx - 22} {my - 6} q22 26 44 0 Z" fill="#6B2A22" stroke="{ol}" stroke-width="4" stroke-linejoin="round"/>'
                   f'<path d="M{mx - 16} {my - 4} h32" stroke="#FFFFFF" stroke-width="5"/>',
         "sedih": f'<path d="M{mx - 16} {my + 6} q16 -14 32 0" stroke="{ol}" stroke-width="5" fill="none" stroke-linecap="round"/>',
         "meringis": f'<path d="M{mx - 20} {my - 4} h40 q-4 14 -20 14 q-16 0 -20 -14 Z" fill="#FFFFFF" stroke="{ol}" stroke-width="4" stroke-linejoin="round"/>'
                     f'<path d="M{mx - 18} {my + 2} h36" stroke="{ol}" stroke-width="2.5"/>'}[mth]
    out.append(m)
    if look.get("kumis"):
        out.append(f'<path d="M{nx - 4:.0f} -58 Q{nx - 26:.0f} -64 {nx - 44:.0f} -50 Q{nx - 48:.0f} -38 {nx - 34:.0f} -40 Q{nx - 18:.0f} -46 {nx:.0f} -50 '
                   f'Q{nx + 18:.0f} -46 {nx + 34:.0f} -40 Q{nx + 48:.0f} -38 {nx + 44:.0f} -50 Q{nx + 26:.0f} -64 {nx + 4:.0f} -58 Z" '
                   f'fill="{look["rambut"]}" stroke="{ol}" stroke-width="3" stroke-linejoin="round"/>')
    if look.get("jenggot"):
        out.append(f'<path d="M{mx - 10:.0f} -16 Q{mx:.0f} -2 {mx + 10:.0f} -16 Q{mx:.0f} -12 {mx - 10:.0f} -16 Z" fill="{look["rambut"]}" stroke="{ol}" stroke-width="3"/>')
    if P.get("keringat"):
        out.append(f'<path d="M{70 - 10 * t:.0f} -150 q12 18 0 28 q-12 -10 0 -28 Z" fill="#9FD6F2" stroke="{ol}" stroke-width="3"/>')
    # topi pancing
    if look.get("topi"):
        tp, td = look["topi"], shade(look["topi"], 0.78)
        hat = (f'<path d="M-62 -150 Q-60 -214 0 -218 Q60 -214 62 -150 Z" fill="{tp}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>'
               f'<path d="M-62 -164 Q0 -176 62 -164 L62 -150 Q0 -160 -62 -150 Z" fill="{td}" stroke="{ol}" stroke-width="4"/>'
               f'<path d="M-104 -142 Q-96 -162 -60 -158 Q0 -166 60 -158 Q96 -162 104 -142 Q100 -128 60 -134 Q0 -126 -60 -134 Q-100 -128 -104 -142 Z" '
               f'fill="{tp}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>'
               f'<path d="M-30 -206 Q-10 -212 8 -210" stroke="#FFFFFF" stroke-opacity=".35" stroke-width="7" fill="none" stroke-linecap="round"/>')
        tr = f"translate({-4 * t:.1f} {-46 if P.get('topi_naik') else 0}) rotate({-12 if P.get('topi_naik') else 0} 0 -150)"
        out.append(f'<g transform="{tr}">{hat}</g>')
    return "".join(out)


def torso(look, P):
    t = P.get("turn", 0)
    k = 1 - 0.22 * abs(t)
    b = look["perut"]
    w = lambda v: v * k
    kaos, ol = look["kaos"], OL
    d = (f"M{w(-80):.0f} -236 Q{w(-40):.0f} -252 {w(-26):.0f} -250 Q0 -236 {w(26):.0f} -250 Q{w(40):.0f} -252 {w(80):.0f} -236 "
         f"Q{w(90):.0f} -180 {w(84 + 18 * b):.0f} -110 Q{w(92 + 10 * b):.0f} -40 {w(84):.0f} -14 Q0 0 {w(-84):.0f} -14 "
         f"Q{w(-92 - 10 * b):.0f} -40 {w(-84 - 18 * b):.0f} -110 Q{w(-90):.0f} -180 {w(-80):.0f} -236 Z")
    sx = -1 if t >= 0 else 1
    shade_d = (f"M{w(sx * 84 + sx * 18 * b):.0f} -110 Q{w(sx * 92):.0f} -40 {w(sx * 84):.0f} -14 Q{w(sx * 60):.0f} -10 {w(sx * 56):.0f} -40 "
               f"Q{w(sx * 70 + sx * 10 * b):.0f} -110 {w(sx * 66):.0f} -200 Q{w(sx * 80):.0f} -170 {w(sx * 84 + sx * 18 * b):.0f} -110 Z")
    out = [f'<path d="M-22 -262 L22 -262 L24 -232 L-24 -232 Z" fill="{look["kulit"]}" stroke="{ol}" stroke-width="{SW}"/>',
           f'<path d="{d}" fill="{kaos}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>',
           f'<path d="{shade_d}" fill="{shade(kaos, 0.86)}"/>',
           f'<path d="M{w(-26):.0f} -248 Q0 -224 {w(26):.0f} -248" stroke="{ol}" stroke-width="4" fill="none"/>']
    if look.get("celemek"):
        c = look["celemek"]
        out.append(f'<path d="M{w(-52):.0f} -196 L{w(52):.0f} -196 L{w(62):.0f} 60 Q0 70 {w(-62):.0f} 60 Z" fill="{c}" stroke="{ol}" stroke-width="{SW}" stroke-linejoin="round"/>'
                   f'<path d="M{w(-52):.0f} -196 Q{w(-40):.0f} -236 {w(-20):.0f} -248 M{w(52):.0f} -196 Q{w(40):.0f} -236 {w(20):.0f} -248" stroke="{c}" stroke-width="10" fill="none"/>'
                   f'<rect x="{w(-30):.0f}" y="-60" width="{w(60):.0f}" height="40" rx="6" fill="{shade(c, 0.85)}" stroke="{ol}" stroke-width="4"/>'
                   f'<rect x="{w(14):.0f}" y="-176" width="{w(34):.0f}" height="20" rx="4" fill="#FFFFFF" stroke="{ol}" stroke-width="3"/>')
    if look.get("tulisan"):
        out.append(f'<text x="{-10 * t:.0f}" y="-138" text-anchor="middle" font-family="Hand" font-weight="700" font-size="30" fill="#1D3557" '
                   f'transform="scale({k:.2f} 1)">' + html.escape(look["tulisan"]).replace("♥", '<tspan fill="#D8443B">♥</tspan>') + "</text>")
    return "".join(out)


def pelvis(look, P):
    t = P.get("turn", 0)
    k = 1 - 0.22 * abs(t)
    if look["pendek"]:
        return (f'<path d="M{-88 * k:.0f} -30 L{88 * k:.0f} -30 L{92 * k:.0f} 44 Q0 54 {-92 * k:.0f} 44 Z" fill="{look["celana"]}" stroke="{OL}" stroke-width="{SW}" stroke-linejoin="round"/>'
                f'<path d="M0 -24 V36" stroke="{shade(look["celana"], 0.75)}" stroke-width="4"/>')
    return f'<path d="M{-80 * k:.0f} -30 L{80 * k:.0f} -30 L{84 * k:.0f} 40 Q0 50 {-84 * k:.0f} 40 Z" fill="{look["celana"]}" stroke="{OL}" stroke-width="{SW}"/>'


def fk(P, side, look):
    """Posisi tangan (koordinat rig) untuk menaruh benda yang dipegang."""
    t = P.get("turn", 0)
    k = 1 - 0.45 * abs(t)
    s = -1 if side == "l" else 1
    ax, ay = s * 82 * k, -228
    a1 = math.radians(P.get(f"lengan-{side}", 10 if side == "l" else -10))
    a2 = a1 + math.radians(P.get(f"siku-{side}", 0))
    ex, ey = ax - 122 * math.sin(a1), ay + 122 * math.cos(a1)
    return ex - 120 * math.sin(a2), ey + 120 * math.cos(a2)


def tokoh(u, look, P=None, x=0, y=0, h=640, flip=False, bayangan=True, wajah=None):
    """Satu tokoh: <g> dengan kaki menapak di (x, y), tinggi h px.
    wajah = [ekspresi, ...] → lapisan kepala {u}-w0, {u}-w1, … (w0 tampil). bawa-l/-r = SVG benda di koordinat tangan (ikut bergerak)."""
    P = dict(P or {})
    s = h / 860
    t = P.get("turn", 0)
    kh, ks = 1 - 0.6 * abs(t), 1 - 0.45 * abs(t)
    far = "l" if t > 0.15 else ("r" if t < -0.15 else None)
    lift = P.get("lompat", 0)
    shadow = f'<ellipse cx="0" cy="{335}" rx="{150 - lift * 1.2:.0f}" ry="18" fill="#000" opacity=".18"/>' if bayangan else ""
    H = {"l": (-46 * kh, 26), "r": (46 * kh, 26)}
    A = {"l": (-82 * ks, -228), "r": (82 * ks, -228)}
    legs_back = "".join(leg(u, sd, H[sd], P, look, sd == far) for sd in ("l", "r") if sd == far)
    legs_front = "".join(leg(u, sd, H[sd], P, look, False) for sd in ("l", "r") if sd != far)
    arms_back = "".join(arm(u, sd, A[sd], P, look, True) for sd in ("l", "r") if sd == far)
    arms_front = "".join(arm(u, sd, A[sd], P, look, False) for sd in ("l", "r") if sd != far)
    held = ""
    if callable(P.get("pegang")):
        hx = [fk(P, sd, look) for sd in ("l", "r") if P.get(f"tangan-{sd}") == "pegang"]
        if hx:
            cx, cy = sum(p[0] for p in hx) / len(hx), sum(p[1] for p in hx) / len(hx)
            held = P["pegang"](cx, cy)
    heads = (head(u, look, P) if not wajah else
             "".join(f'<g id="{u}-w{i}" opacity="{1 if i == 0 else 0}">{head(u, look, {**P, **e})}</g>' for i, e in enumerate(wajah)))
    body = (legs_back + arms_back + pelvis(look, P) + legs_front + torso(look, P)
            + joint(u, "kepala", -4 * t, -252, P.get("kepala", 0), heads) + arms_front + held)   # benda di depan tangan
    mirror = " scale(-1 1)" if flip else ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f}){mirror} translate(0 -335)"><g id="{u}">{shadow}'
            f'<g transform="translate(0 {-lift})"><g id="{u}-badan">{body}</g></g></g></g>')


JOINTS = ("lengan-l", "siku-l", "tangan-l", "lengan-r", "siku-r", "tangan-r", "paha-l", "lutut-l", "paha-r", "lutut-r", "kepala")
DEF = {"lengan-l": 10, "lengan-r": -10, "paha-l": 3, "paha-r": -3}
FACE = ("eye", "brow", "mth", "topi_naik", "keringat", "lirik")


def _at(t, dt):
    """Waktu adegan + dt; t boleh angka atau ekspresi JS ("D * 0.5")."""
    return round(t + dt, 2) if isinstance(t, (int, float)) else (f"{t} + {dt:.2f}" if dt else t)


class Aktor:
    """Tokoh beranimasi untuk adegan HyperFrames. Animasi = putaran sendi (selisih dari pose awal, GSAP svgOrigin "0 0" = titik sendi),
    geser/lompat tubuh, tukar lapisan wajah. Waktu = detik adegan (angka) atau ekspresi JS ("D * 0.5").
      om = Aktor("s1-om", OM, POSE["berdiri"], x=500, y=980, h=700)
      om.pose(1.0, POSE["menunjuk"]).wajah(1.0, eye="lebar", mth="o").jalan(2.0, 2.0, 600).lompat(4.2)
      svg, js = om.svg(), om.js()
    Catatan: arah hadap (turn) dan pegang= (benda di posisi FK pose awal) tidak dianimasikan; benda yang harus ikut tangan → bawa-l/-r."""

    def __init__(self, u, look, pose, x, y, h, flip=False):
        self.u, self.look, self.base, self.x, self.y, self.h, self.flip = u, look, dict(pose), x, y, h, flip
        self.s = h / 860
        self.cur = {}
        self.faces = [{k: v for k, v in self.base.items() if k in FACE}]
        self.face_now = 0
        self._js = []
        self.dx = 0.0

    def _a(self, j):
        return self.base.get(j, DEF.get(j, 0))

    def _rot(self, t, j, v, d, ease):
        a0 = self.cur.get(j, 0.0)
        if abs(v - a0) < 0.05:
            return
        self._js.append(f'tl.fromTo("#{self.u}-{j}", {{ rotation: {a0:.1f}, svgOrigin: "0 0" }}, '
                        f'{{ rotation: {v:.1f}, svgOrigin: "0 0", duration: {d}, ease: "{ease}" }}, {t});')
        self.cur[j] = v

    def pose(self, t, target, d=0.35, ease="power2.inOut"):
        """Gerak ke pose target (sudut absolut seperti di POSE; kunci ekspresi ikut mengganti wajah). Telapak kaki tetap datar."""
        tw = {j: target[j] - self._a(j) for j in JOINTS if j in target}
        for sd in "lr":
            if f"paha-{sd}" in tw or f"lutut-{sd}" in tw:
                tw[f"kaki-{sd}"] = -(tw.get(f"paha-{sd}", self.cur.get(f"paha-{sd}", 0)) + tw.get(f"lutut-{sd}", self.cur.get(f"lutut-{sd}", 0)))
        for j, v in tw.items():
            self._rot(t, j, v, d, ease)
        if any(k in target for k in FACE):
            self.wajah(t, **{k: v for k, v in target.items() if k in FACE})
        return self

    def wajah(self, t, **e):
        """Ganti ekspresi pada t (bagian ekspresi lain tetap)."""
        self.faces.append({**self.faces[self.face_now], **e})
        i = len(self.faces) - 1
        self._js.append(f'tl.set("#{self.u}-w{self.face_now}", {{ opacity: 0 }}, {t}); tl.set("#{self.u}-w{i}", {{ opacity: 1 }}, {t});')
        self.face_now = i
        return self

    def kedip(self, t):
        prev = self.face_now
        self.wajah(t, eye="tutup")
        self._js.append(f'tl.set("#{self.u}-w{self.face_now}", {{ opacity: 0 }}, {_at(t, 0.12)}); tl.set("#{self.u}-w{prev}", {{ opacity: 1 }}, {_at(t, 0.12)});')
        self.face_now = prev
        return self

    def geser(self, t, dx, dy=0, d=1.0, ease="power1.inOut"):
        k = (-1 if self.flip else 1) / self.s
        x0 = self.dx
        self.dx += dx * k
        self._js.append(f'tl.fromTo("#{self.u}", {{ x: {x0:.1f} }}, {{ x: {self.dx:.1f}, duration: {d}, ease: "{ease}" }}, {t});')
        return self

    def lompat(self, t, tinggi=70, d=0.42):
        self._js.append(f'tl.fromTo("#{self.u}-badan", {{ y: 0 }}, {{ y: {-tinggi / self.s:.0f}, duration: {d / 2}, yoyo: true, repeat: 1, ease: "power2.out" }}, {t});')
        return self

    def goyang(self, t, j="kepala", amp=8, n=3, per=0.16):
        """Geleng/goyang satu sendi ±amp derajat, n kali bolak-balik, lalu kembali."""
        a0 = self.cur.get(j, 0.0)
        self._js.append(f'tl.fromTo("#{self.u}-{j}", {{ rotation: {a0 - amp:.1f}, svgOrigin: "0 0" }}, '
                        f'{{ rotation: {a0 + amp:.1f}, svgOrigin: "0 0", duration: {per}, yoyo: true, repeat: {2 * n - 1}, ease: "sine.inOut" }}, {t});')
        self._js.append(f'tl.set("#{self.u}-{j}", {{ rotation: {a0:.1f}, svgOrigin: "0 0" }}, {_at(t, per * 2 * n)});')
        return self

    def jalan(self, t0, dur, dx, langkah=0.46, lengan=True):
        """Berjalan dx px selama dur detik: tubuh bergeser, kaki (& lengan bila lengan=True) berayun bergantian, badan naik-turun."""
        self.geser(t0, dx, d=dur, ease="none")
        n = max(1, int(round(dur / langkah)))
        A = {"paha-l": 24, "lutut-l": -30, "paha-r": -22, "lutut-r": 4, "lengan-l": 28, "lengan-r": -30}
        B = {"paha-l": -22, "lutut-l": 4, "paha-r": 24, "lutut-r": -30, "lengan-l": -16, "lengan-r": 20}
        if not lengan:   # mis. sedang mendorong gerobak
            A = {k: v for k, v in A.items() if not k.startswith("lengan")}
            B = {k: v for k, v in B.items() if not k.startswith("lengan")}
        for i in range(n):
            ti = _at(t0, i * langkah)
            self.pose(ti, A if i % 2 == 0 else B, d=langkah, ease="sine.inOut")
            self._js.append(f'tl.fromTo("#{self.u}-badan", {{ y: 0 }}, {{ y: {-12 / self.s:.0f}, duration: {langkah / 2:.2f}, yoyo: true, repeat: 1, ease: "sine.out" }}, {ti});')
        self.pose(_at(t0, n * langkah), {k: self._a(k) for k in A}, d=0.25)
        return self

    def svg(self):
        return tokoh(self.u, self.look, self.base, x=self.x, y=self.y, h=self.h, flip=self.flip,
                     wajah=self.faces if len(self.faces) > 1 else None)

    def js(self):
        return "\n      ".join(self._js)


def uang_tumpuk(cx, cy, n=5, w=250, teks="100 TRILIUN"):
    """Tumpukan uang kertas ilustrasi (bukan tiruan uang asli)."""
    out = []
    for i in range(n):
        yy = cy - 10 - i * 14
        out.append(f'<rect x="{cx - w / 2 + (i % 2) * 6:.0f}" y="{yy:.0f}" width="{w}" height="58" rx="6" fill="{"#A9D3A0" if i % 2 else "#93C68A"}" stroke="{OL}" stroke-width="5"/>')
    top = cy - 10 - (n - 1) * 14
    out.append(f'<circle cx="{cx - w / 2 + 28:.0f}" cy="{top + 29:.0f}" r="16" fill="#E3F1DD" stroke="#2E6B46" stroke-width="3"/>'
               f'<text x="{cx + 34:.0f}" y="{top + 40:.0f}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="30" fill="#2E6B46">{teks}</text>'
               f'<rect x="{cx - w / 2 + 52:.0f}" y="{top - 4:.0f}" width="16" height="{(n - 1) * 14 + 66}" rx="4" fill="#C94F3D" stroke="{OL}" stroke-width="3"/>')
    return "".join(out)


# ---------------- lembar tokoh ----------------
def lembar(out_png):
    sys.path.insert(0, str(pathlib.Path(__file__).parent))
    from om_apes import om_apes
    REPO = pathlib.Path(__file__).resolve().parents[1]
    fonts = REPO / "library/hf-base/assets/fonts"
    W, Hh = 1920, 1080
    cols = [("Sekarang", "hanya ganti ekspresi", None),
            ("Jalan", "menoleh ¾, kaki berayun", ("om", "jalan")),
            ("Menunjuk", "tangan di pinggang", ("om", "menunjuk")),
            ("Kaget", "lompat, topi terangkat", ("om", "kaget")),
            ("Pegang uang", "benda apa pun", ("om", "pegang")),
            ("Kasir", "rig yang sama", ("ks", "tolak"))]
    cw = W / len(cols)
    parts = [f'<rect width="{W}" height="{Hh}" fill="#FBF6EC"/>',
             f'<rect x="0" y="0" width="{cw:.0f}" height="{Hh}" fill="#ECE6DA"/>',
             f'<text x="{W / 2}" y="70" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="44" fill="{OL}">Om Apes 2D flat bersambungan — usulan B</text>',
             f'<text x="{W / 2}" y="112" text-anchor="middle" font-family="Hand" font-weight="700" font-size="30" fill="#6B5A4A">ciri tetap: topi pancing biru · kumis tebal · hidung merah · celana pendek · sandal jepit</text>']
    base = 900
    for i, (name, sub, spec) in enumerate(cols):
        cx = cw * i + cw / 2
        if spec is None:
            svg = om_apes(u="cur", eye="lebar", brow="naik", mth="o", kaos="I ♥ HARARE", warna="#5DBB63", props=("kosong", "kosong"))
            hh = 640
            ww = hh * 380 / 790
            svg = svg.replace("<svg ", f'<svg x="{cx - ww / 2:.0f}" y="{base - hh + 20:.0f}" width="{ww:.0f}" height="{hh}" ', 1)
            parts.append(svg)
        else:
            who, pose = spec
            look = OM if who == "om" else KASIR
            P = dict(POSE[pose])
            if pose == "pegang":
                P["pegang"] = lambda x, y: uang_tumpuk(x, y)
            if who == "ks":
                P["turn"] = -0.35
                parts.append(tokoh(f"c{i}", look, P, x=cx + 20, y=base, h=600))
                ct = base - 190
                parts.append(f'<rect x="{cx - 150:.0f}" y="{ct}" width="300" height="190" rx="10" fill="#8C5A3C" stroke="{OL}" stroke-width="6"/>'
                             f'<rect x="{cx - 160:.0f}" y="{ct - 18}" width="320" height="26" rx="8" fill="#A9714E" stroke="{OL}" stroke-width="6"/>'
                             f'<rect x="{cx + 40:.0f}" y="{ct - 88}" width="100" height="74" rx="10" fill="#5B6472" stroke="{OL}" stroke-width="6"/>'
                             f'<rect x="{cx + 54:.0f}" y="{ct - 76}" width="72" height="26" rx="4" fill="#BFE8C6" stroke="{OL}" stroke-width="3"/>'
                             f'<text x="{cx + 90:.0f}" y="{ct - 57}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="18" fill="#1D3557">ZW$ ???</text>')
            else:
                parts.append(tokoh(f"c{i}", look, P, x=cx, y=base, h=600))
        parts.append(f'<text x="{cx:.0f}" y="{base + 80}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="34" fill="{OL}">{name}</text>'
                     f'<text x="{cx:.0f}" y="{base + 118}" text-anchor="middle" font-family="Hand" font-weight="700" font-size="24" fill="#6B5A4A">{html.escape(sub)}</text>')
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}">{"".join(parts)}</svg>'
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "Hand"; font-weight: 700; src: url("file://{fonts}/kalam-latin-700-normal.woff2"); }}
@font-face {{ font-family: "Jakarta"; font-weight: 800; src: url("file://{fonts}/plus-jakarta-sans-latin-800-normal.woff2"); }}
html,body {{ margin:0; background:#FBF6EC; }}</style></head><body>{svg}</body></html>"""
    out_png = pathlib.Path(out_png).resolve()
    tmp = out_png.with_suffix(".html")
    tmp.write_text(page)
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size={W},{Hh}", f"--screenshot={out_png}", "--virtual-time-budget=3000", f"file://{tmp}"],
                   check=True, capture_output=True)
    print(out_png)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "lembar":
        lembar(sys.argv[2])
    else:
        print(__doc__)
