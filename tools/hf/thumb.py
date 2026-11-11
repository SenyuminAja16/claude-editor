#!/usr/bin/env python3
"""Thumbnail video panjang 1280×720 dari rig Om Apes gaya B (tools/om_flat.py).

Aturan (series/panjang.md + reports/Video panjang Turis Apes.md → Judul, thumbnail; masih INFERENSI, diuji lewat CTR):
wajah Om Apes ekspresi besar ≥ ⅓ bingkai · satu objek payoff · ≤ 3 kata · tampilan dewasa (bukan mainan) · palet brand tetap.
Teks thumbnail ≠ judul (judul sudah memuat angka/pertanyaan; thumbnail = reaksi + objek + 1–3 kata).

Usage:
  python3 tools/hf/thumb.py <video-dir> --teks "KURANG?!" [--objek uang|roti|gerobak|<file.svg>] [--ekspresi kaget|senang|sedih|bingung]
                            [--kaos "I ♥ HARARE"] [--warna-kaos #5DBB63] [--latar #F2B33D] [--sisi kiri|kanan] [--varian a]
  → <video>/final/<channel>/thumbnail-1280<-varian>.jpg (+ .png). Buat 2–3 varian untuk dipilih pemilik / uji A/B YouTube.
"""
import argparse, html, json, pathlib, re, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "tools"))
from om_flat import OM, OL, POSE, tokoh, uang_tumpuk, shade   # noqa: E402

W, H = 1280, 720
EKS = {"kaget": dict(POSE["kaget"], lompat=0, topi_naik=False),   # topi = ciri tetap, harus terlihat
       "senang": dict(POSE["pegang"], eye="senang", mth="senyum"),
       "sedih": dict(POSE["tolak"], brow="sedih", mth="sedih", keringat=True),
       "bingung": dict(POSE["tolak"], brow="naik", mth="meringis", lirik=True)}


def objek(kind, x, y):
    """Satu objek payoff besar di (x, y)."""
    if kind == "uang":
        return f'<g transform="translate({x} {y}) scale(1.6)">{uang_tumpuk(0, 0, n=6, w=260, teks="ZW$")}</g>'
    if kind == "roti":
        return (f'<g transform="translate({x} {y}) scale(1.5)"><ellipse cx="0" cy="0" rx="150" ry="78" fill="#D9963F" stroke="{OL}" stroke-width="7"/>'
                + "".join(f'<path d="M{dx - 22} -40 q22 -22 44 0" fill="none" stroke="#A86A26" stroke-width="9" stroke-linecap="round"/>' for dx in (-70, 0, 70))
                + "</g>")
    if kind == "gerobak":
        return (f'<g transform="translate({x} {y}) scale(1.25)">{uang_tumpuk(0, -110, n=5, w=300, teks="ZW$")}'
                f'<rect x="-190" y="-80" width="380" height="140" rx="14" fill="#C8463A" stroke="{OL}" stroke-width="7"/>'
                f'<circle cx="-110" cy="80" r="44" fill="#3A3F4B" stroke="{OL}" stroke-width="7"/><circle cx="110" cy="80" r="44" fill="#3A3F4B" stroke="{OL}" stroke-width="7"/></g>')
    f = pathlib.Path(kind)
    if f.exists():   # SVG sendiri (isi <svg> dipakai sebagai <g>)
        inner = re.sub(r"^.*?<svg[^>]*>|</svg>\s*$", "", f.read_text(), flags=re.S)
        return f'<g transform="translate({x - 250} {y - 250})">{inner}</g>'
    sys.exit(f"objek tidak dikenal: {kind}")


def svg(a):
    look = dict(OM, tulisan=a.kaos, **({"kaos": a.warna_kaos} if a.warna_kaos else {}))
    P = dict(EKS[a.ekspresi])
    kiri = a.sisi == "kiri"
    ox = 360 if kiri else W - 360            # Om di sepertiga; kepala besar (tinggi tokoh 1700 px → kepala ±300 px ≈ ⅓+ bingkai bila dipotong pinggang)
    obx = W - 330 if kiri else 330
    burst = "".join(f'<path d="M{ox} 300 L{ox + 1600 * __import__("math").cos(i * 0.2618):.0f} {300 + 1600 * __import__("math").sin(i * 0.2618):.0f} '
                    f'L{ox + 1600 * __import__("math").cos(i * 0.2618 + 0.13):.0f} {300 + 1600 * __import__("math").sin(i * 0.2618 + 0.13):.0f} Z" fill="{shade(a.latar, 0.9)}"/>'
                    for i in range(24))
    words = a.teks.split()
    if len(words) > 3:
        print(f"⚠️  teks {len(words)} kata (aturan ≤ 3).", file=sys.stderr)
    tx = obx
    lines = [a.teks] if len(a.teks) <= 9 or len(words) == 1 else [" ".join(words[:len(words) // 2 + len(words) % 2]), " ".join(words[len(words) // 2 + len(words) % 2:])]
    n = max(len(l) for l in lines)
    fs = int(min(150, 600 / (0.74 * n)))   # Jakarta 800 kapital ≈ 0,74 em per huruf; kolom teks ±600 px
    ty0 = 150 if len(lines) == 1 else 120
    text = "".join(f'<text x="{tx}" y="{ty0 + i * (fs + 6)}" text-anchor="middle" font-family="Jakarta" font-weight="800" font-size="{fs}" '
                   f'fill="#FFFFFF" stroke="{OL}" stroke-width="18" paint-order="stroke" stroke-linejoin="round">{html.escape(l)}</text>' for i, l in enumerate(lines))
    om = tokoh("th", look, P, x=ox, y=H + 1000, h=1700, flip=not kiri, bayangan=False)   # kepala ±y 300, topi tetap di bingkai
    obj = objek(a.objek, obx, 470) if a.objek else ""
    handle = f'<text x="{W - 24 if kiri else 24}" y="{H - 22}" text-anchor="{"end" if kiri else "start"}" font-family="Hand" font-weight="700" font-size="30" fill="#FFFFFF" stroke="{OL}" stroke-width="6" paint-order="stroke">@turisapes</text>'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<rect width="{W}" height="{H}" fill="{a.latar}"/>{burst}{obj}{om}{text}{handle}</svg>')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("video"); ap.add_argument("--teks", required=True)
    ap.add_argument("--objek", default="uang"); ap.add_argument("--ekspresi", default="kaget", choices=list(EKS))
    ap.add_argument("--kaos", default="I ♥ TRAVEL"); ap.add_argument("--warna-kaos", default="")
    ap.add_argument("--latar", default="#F2B33D"); ap.add_argument("--sisi", default="kiri", choices=["kiri", "kanan"])
    ap.add_argument("--varian", default="")
    a = ap.parse_args()
    vid = pathlib.Path(a.video).resolve()
    meta = json.loads((vid / "meta.json").read_text())
    slug = next(iter(meta.get("channels", {})), "turis-apes")
    out = vid / "final" / slug; out.mkdir(parents=True, exist_ok=True)
    stem = "thumbnail-1280" + (f"-{a.varian}" if a.varian else "")
    fonts = REPO / "library/hf-base/assets/fonts"
    page = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: "Hand"; font-weight: 700; src: url("file://{fonts}/kalam-latin-700-normal.woff2"); }}
@font-face {{ font-family: "Jakarta"; font-weight: 800; src: url("file://{fonts}/plus-jakarta-sans-latin-800-normal.woff2"); }}
html,body {{ margin:0; overflow:hidden; }}</style></head><body>{svg(a)}</body></html>"""
    tmp = out / f"{stem}.html"; tmp.write_text(page)
    png = out / f"{stem}.png"
    subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    f"--window-size={W},{H}", f"--screenshot={png}", "--virtual-time-budget=3000", f"file://{tmp}"], check=True, capture_output=True)
    jpg = out / f"{stem}.jpg"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(png), "-q:v", "2", str(jpg)], check=True)
    tmp.unlink()
    kb = jpg.stat().st_size / 1024
    print(f"{jpg.relative_to(REPO)} ({kb:.0f} KB; batas YouTube 2 MB)")


if __name__ == "__main__":
    main()
