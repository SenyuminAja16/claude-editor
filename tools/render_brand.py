#!/usr/bin/env python3
"""Render aset brand channel (logo, watermark, banner YouTube, sampul Facebook) dari brand/artifacts/brand.html.

Pakai:  python3 tools/render_brand.py channels/<pilar>/<channel> [aset ...]
Hasil:  <channel>/brand/final/{logo,watermark,banner,fbcover}.png
brand.html memilih aset lewat hash (#logo dst.) dan menyetel ukuran kanvasnya sendiri.
"""
import subprocess, sys, tempfile
from pathlib import Path

MAX_BYTES = 5_500_000  # batas aman: banner YouTube maks 6 MB, sampul FB < 4 MB disarankan
SIZES = {"logo": (800, 800), "watermark": (300, 300), "banner": (2560, 1440), "fbcover": (1640, 624)}
TRANSPARENT = {"watermark"}


def render(channel: Path, asset: str) -> Path:
    src = (channel / "brand/artifacts/brand.html").resolve()
    out = (channel / "brand/final" / f"{asset}.png").resolve()
    out.parent.mkdir(parents=True, exist_ok=True)
    w, h = SIZES[asset]
    with tempfile.TemporaryDirectory() as prof:
        cmd = ["google-chrome", "--headless=new", "--disable-gpu", "--hide-scrollbars",
               f"--user-data-dir={prof}", "--allow-file-access-from-files",
               f"--window-size={w},{h}", "--virtual-time-budget=4000", f"--screenshot={out}"]
        if asset in TRANSPARENT:
            cmd.append("--default-background-color=00000000")
        subprocess.run(cmd + [f"file://{src}#{asset}"], check=True, capture_output=True)
    if out.stat().st_size > MAX_BYTES:  # ilustrasi bertekstur (mis. perkamen) bisa > 6 MB sebagai PNG
        from PIL import Image
        Image.open(out).convert("RGB").save(out, optimize=True)
        if out.stat().st_size > MAX_BYTES:
            Image.open(out).convert("RGB").quantize(colors=256, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.FLOYDSTEINBERG).save(out, optimize=True)
    return out


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    channel = Path(sys.argv[1])
    for a in sys.argv[2:] or SIZES:
        p = render(channel, a)
        print(f"{a:10s} {p.stat().st_size/1024:7.0f} KB  {p}")


if __name__ == "__main__":
    main()
