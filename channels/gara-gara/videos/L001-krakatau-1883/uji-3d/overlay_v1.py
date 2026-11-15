"""Overlay teks untuk uji 3D: kotak waktu (pojok kiri atas) + kata kunci di tengah bawah. Keluaran PNG transparan 1920x1080."""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
FONTS = pathlib.Path("/home/ahmad-mafaza-afnani/Documents/claude-editor/library/hf-base/assets/fonts")
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
W, H = 1920, 1080
mono = ImageFont.truetype(str(FONTS / "space-mono-latin-700-normal.woff2"), 34)
mono_s = ImageFont.truetype(str(FONTS / "space-mono-latin-700-normal.woff2"), 22)
big = ImageFont.truetype(str(FONTS / "baloo-2-latin-800-normal.woff2"), 104)

# kotak waktu
im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
x, y = 56, 52
d.rounded_rectangle((x, y, x + 560, y + 118), 14, fill=(14, 16, 22, 190), outline=(255, 255, 255, 40), width=2)
d.ellipse((x + 26, y + 30, x + 42, y + 46), fill=(230, 60, 50, 255))
d.text((x + 58, y + 18), "MINGGU, 26 AGUSTUS 1883", font=mono, fill=(245, 240, 230, 255))
d.text((x + 28, y + 70), "TELUK LAMPUNG · KAPAL LOUDON", font=mono_s, fill=(190, 190, 200, 255))
im.save(out / "hud.png")

KATA = ["BERLABUH", "HUJAN LUMPUR", "BAWAH DEK", "27 KILOMETER", "TIANG UTAMA", "ENAM, TUJUH KALI"]
for i, k in enumerate(KATA):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    bb = d.textbbox((0, 0), k, font=big, stroke_width=10)
    tw = bb[2] - bb[0]
    d.text(((W - tw) / 2, 830), k, font=big, fill=(255, 214, 64, 255), stroke_width=10, stroke_fill=(20, 16, 12, 255))
    im.save(out / f"kata{i}.png")
print("ok")
