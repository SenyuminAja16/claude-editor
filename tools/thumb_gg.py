#!/usr/bin/env python3
"""Thumbnail Gara-Gara: frame 3D (bebas teks, dari latar.mp4) + 1–3 kata besar + chip krem (gaya label video) + sisipan bulat opsional.

  python3 tools/thumb_gg.py --latar F.png --besar "TERDENGAR" --kecil "4.800 KM" [--chip "1883"] [--sisip jam.png] [--atas --pra "…"]
                            [--sisi kiri|kanan] [--ukuran 1280x720|1080x1920] [--geser-x 0.0] --keluar OUT.jpg

Teks thumbnail ≠ judul (judul memuat pertanyaan/konteks; thumbnail = 1–3 kata pemancing + objek).
Huruf: Plus Jakarta Sans 800 + Fraunces 900 dari library/hf-base (sama dengan subtitel & label di video).
"""
import argparse, html, re, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FONT = ROOT / "library/hf-base/assets/fonts"


def rapat_titik(t: str) -> str:
    """Titik ribuan (4.800) di Plus Jakarta Sans terlalu renggang di ukuran besar → rapatkan."""
    return re.sub(r"(?<=\d)\.(?=\d)", '<span style="margin:0 -.1em">.</span>', t)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--latar", required=True)
    ap.add_argument("--besar", required=True)
    ap.add_argument("--kecil", default="")
    ap.add_argument("--chip", default="")
    ap.add_argument("--sisip")
    ap.add_argument("--sisi", default="kiri")
    ap.add_argument("--ukuran", default="1280x720")
    ap.add_argument("--geser-x", type=float, default=0.5, help="posisi horizontal latar (object-position 0–1)")
    ap.add_argument("--skala-teks", type=float, default=1.0)
    ap.add_argument("--atas", action="store_true", help="teks di sepertiga atas (latar ilustrasi Codex dengan ruang kosong di atas)")
    ap.add_argument("--pra", default="", help="baris kecil putih DI ATAS kata besar, mis. 'TERDENGAR' di atas '4.800 KM'")
    ap.add_argument("--keluar", required=True)
    a = ap.parse_args()
    w, h = map(int, a.ukuran.split("x"))
    tegak = h > w
    s = w / 1280 if not tegak else w / 1080
    besar = (150 if not tegak else 190) * s * a.skala_teks
    kecil = (96 if not tegak else 130) * s * a.skala_teks
    sisi = "left" if a.sisi == "kiri" else "right"
    blok = (f"left:{60 * s}px; bottom:{70 * s}px; text-align:left;" if not tegak else
            f"left:{110 * s}px; right:{110 * s}px; top:{h * 0.13}px; text-align:center;")
    if not tegak and a.sisi == "kanan":
        blok = f"right:{60 * s}px; bottom:{70 * s}px; text-align:right;"
    if a.atas and not tegak:
        blok = blok.replace(f"bottom:{70 * s}px", f"top:{55 * s}px")
    if a.atas and tegak:
        blok = f"left:{110 * s}px; right:{110 * s}px; top:{h * 0.07}px; text-align:center;"   # ≥100 px dari sisi: HP panjang memotong kiri-kanan
    sisip = ""
    if a.sisip:
        d = (330 if not tegak else 520) * s
        pos = (f"{'right' if sisi == 'left' else 'left'}:{50 * s}px; top:{50 * s}px;" if not tegak else
               f"left:{(w - d) / 2}px; bottom:{h * 0.2}px;")
        sisip = (f'<div style="position:absolute; {pos} width:{d}px; height:{d}px; border-radius:50%; overflow:hidden; '
                 f'border:{12 * s}px solid #f4e7c9; box-shadow:0 {10 * s}px 0 rgba(60,40,20,.35), 0 {18 * s}px {30 * s}px rgba(0,0,0,.45);">'
                 f'<img src="file://{Path(a.sisip).resolve()}" style="width:100%; height:100%; object-fit:cover;"></div>')
    chip = (f'<div class="chip"><span class="paku"></span>{html.escape(a.chip)}</div>' if a.chip else "")
    doc = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face {{ font-family: PJS; font-weight: 800; src: url("file://{FONT}/plus-jakarta-sans-latin-800-normal.woff2"); }}
@font-face {{ font-family: Fr; font-weight: 900; src: url("file://{FONT}/fraunces-latin-900-normal.woff2"); }}
html, body {{ margin: 0; width: {w}px; height: {h}px; overflow: hidden; background: #17181c; }}
.bg {{ position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; object-position: {a.geser_x * 100}% 50%; }}
.gelap {{ position: absolute; inset: 0; background: {"none" if a.atas else "linear-gradient(to top, rgba(10,8,6,.78) 0%, rgba(10,8,6,0) 55%)" if not tegak else
  "linear-gradient(to bottom, rgba(10,8,6,.7) 0%, rgba(10,8,6,0) 38%, rgba(10,8,6,0) 70%, rgba(10,8,6,.5) 100%)"}; }}
.teks {{ position: absolute; {blok} }}
.b {{ font-family: PJS; font-weight: 800; font-size: {besar}px; line-height: .95; color: #FFD43B; letter-spacing: -.01em;
  -webkit-text-stroke: {16 * s}px #17181c; paint-order: stroke fill; text-shadow: 0 {8 * s}px 0 rgba(0,0,0,.35); }}
.k {{ font-family: PJS; font-weight: 800; font-size: {kecil}px; line-height: 1; color: #fff; margin-top: {10 * s}px;
  -webkit-text-stroke: {12 * s}px #17181c; paint-order: stroke fill; }}
.chip {{ display: inline-flex; align-items: center; gap: {14 * s}px; padding: {10 * s}px {26 * s}px {10 * s}px {18 * s}px; margin-bottom: {16 * s}px;
  background: #f4e7c9; border: {3 * s}px solid #d9c49a; border-radius: {10 * s}px; font-family: Fr; font-weight: 900; font-size: {50 * s}px;
  color: #2a2019; box-shadow: 0 {7 * s}px 0 rgba(60,40,20,.3); }}
.paku {{ width: {16 * s}px; height: {16 * s}px; border-radius: 50%; background: #c8322a; }}
</style></head><body>
<img class="bg" src="file://{Path(a.latar).resolve()}"><div class="gelap"></div>{sisip}
<div class="teks">{chip}{f'<div class="k" style="margin:0 0 {6 * s}px">{html.escape(a.pra)}</div>' if a.pra else ''}<div class="b">{rapat_titik(html.escape(a.besar))}</div>{f'<div class="k">{html.escape(a.kecil)}</div>' if a.kecil else ''}</div>
</body></html>"""
    out = Path(a.keluar).resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "t.html"
        src.write_text(doc)
        png = Path(tmp) / "t.png"
        subprocess.run(["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/p",
                        "--allow-file-access-from-files", f"--window-size={w},{h}", "--virtual-time-budget=3000",
                        f"--screenshot={png}", f"file://{src}"], check=True, capture_output=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(png), "-q:v", "2", str(out)], check=True)
    print(out, f"{out.stat().st_size / 1e6:.2f} MB")


if __name__ == "__main__":
    main()
