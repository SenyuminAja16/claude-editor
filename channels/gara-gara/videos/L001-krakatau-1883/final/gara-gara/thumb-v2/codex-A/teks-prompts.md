# Prompt akhir thumbnail

Metode: imagegen bawaan; edit `src-A.png` dengan `contoh-gaya.png` sebagai referensi lettering saja.

Hasil akhir: `A1.png` dan `A2.png`, PNG RGB 3840 × 2160, rasio tepat 16:9. Resolusi ekspor ini merupakan upscale Lanczos dari komposit 1664 × 936 (resolusi gambar sumber), bukan generasi native 4K.

Untuk mempertahankan ilustrasi, hanya area langit kanan-atas dari hasil imagegen yang dikompositkan dengan FFmpeg ke gambar sumber. Batas komposit mengikuti ruang kosong di samping kepala/tangan; tepinya dihaluskan di area langit. Kedua tokoh, area bawah, dan cahaya cakrawala memakai piksel sumber pada komposit resolusi asli. Tidak ada crop atau perubahan warna global. Komposit resolusi asli tersimpan di `.thumbnail-work/A1-native.png` dan `.thumbnail-work/A2-native.png`.

Pemeriksaan: ejaan visual tepat `TERDENGAR` / `4.800 KM!` pada kedua varian, termasuk titik setelah angka 4; pemeriksaan pratinjau 320 × 180; rasio dan resolusi PNG final; tidak ada selisih piksel pada area sumber yang dilindungi sebelum upscale. Skrip proses dan hasil verifikasi tersimpan di `.thumbnail-work/finalize.mjs` dan `.thumbnail-work/verification.json`.

## A1.png

```text
Use case: compositing.
Asset type: Indonesian YouTube thumbnail, 16:9, highest available resolution, ideally 3840x2160.
Input image 1 (src-A.png) is the EDIT TARGET. Input image 2 (contoh-gaya.png) is TYPOGRAPHY STYLE REFERENCE ONLY; copy its exact lettering art direction, not its illustration or its words.
Edit image 1 by ADDING ONLY a compact two-line typographic graphic in the empty UPPER RIGHT SKY. Preserve the entire existing image: both cartoon characters, their faces, eyes, mouths, hats, hands, clothes, all lighting, composition, colors, ocean, sky, shockwave arcs and tiny orange horizon light must remain identical. No repainting, moving, cropping, relighting, or redesigning anything. Keep the lower right empty and the subtle light at the horizon fully visible.
Exact text, exactly two lines:
TERDENGAR
4.800 KM!
Spell the first line T E R D E N G A R. The second line is digit FOUR, PERIOD, EIGHT ZERO ZERO, SPACE, K M, EXCLAMATION MARK: "4.800 KM!". The thousands separator is a bold visible round PERIOD immediately after 4, tight to the 800, never a comma or an extra space. Render each glyph exactly once. No other text.
Lettering must match image 2 precisely: very heavy condensed uppercase, chunky deep 3D extrusion, dynamic italic forward lean, thick almost-black outlines #17181C and hard deep drop shadow. Upper line TERDENGAR in rich yellow to orange #FFD43B to #FF8A2A, smaller. Lower line "4.800 KM!" is the KEYWORD and is 1.5–2 times the upper line's letter height, dominating the text block. Its front faces transition white-hot at the top through brilliant yellow to orange-red cores/edges #C8322A near the bottom, beveled, with fine readable lava-like surface cracks like PECAH! in the reference. Make the decimal-point glyph unambiguously visible, with a hot bright front face and dark outline. Dark red deep extrusion.
Behind only the keyword add the reference's broken glowing circular/elliptical shockwave strokes, restrained vibration arcs, a few tiny fragments and a translucent dark orange jagged burst for separation. Keep effects compact and do not overlap any character or hand.
Text with effects must fit wholly in the empty sky right of the second character, approximately x=54%–97%, y=5%–51% of the canvas. Preserve generous clear distance from heads and hands. All letters including exclamation mark fully inside the canvas. Mobile-first readability at 320px thumbnail width, clear word hierarchy, no excessive fine detail that weakens the lettering. No logos, signatures or watermark.

A1 layout: two clean stacked lines, centered within the upper-right text area, moderately forward-leaning like the reference, subtle rising baseline. "TERDENGAR" spans slightly less width than "4.800 KM!". Make the lower line large, dense and visually forceful while keeping the entire text block confined to the empty upper-right sky.
```

## A2.png

```text
Use case: compositing.
Asset type: Indonesian YouTube thumbnail, 16:9, highest available resolution, ideally 3840x2160.
Input image 1 (src-A.png) is the EDIT TARGET. Input image 2 (contoh-gaya.png) is TYPOGRAPHY STYLE REFERENCE ONLY; copy its exact lettering art direction, not its illustration or its words.
Edit image 1 by ADDING ONLY a compact two-line typographic graphic in the empty UPPER RIGHT SKY. Preserve the entire existing image: both cartoon characters, their faces, eyes, mouths, hats, hands, clothes, all lighting, composition, colors, ocean, sky, shockwave arcs and tiny orange horizon light must remain identical. No repainting, moving, cropping, relighting, or redesigning anything. Keep the lower right empty and the subtle light at the horizon fully visible.
Exact text, exactly two lines:
TERDENGAR
4.800 KM!
Spell the first line T E R D E N G A R. The second line is digit FOUR, PERIOD, EIGHT ZERO ZERO, SPACE, K M, EXCLAMATION MARK: "4.800 KM!". The thousands separator is a bold visible round PERIOD immediately after 4, tight to the 800, never a comma or an extra space. Render each glyph exactly once. No other text.
Lettering must match image 2 precisely: very heavy condensed uppercase, chunky deep 3D extrusion, dynamic italic forward lean, thick almost-black outlines #17181C and hard deep drop shadow. Upper line TERDENGAR in rich yellow to orange #FFD43B to #FF8A2A, smaller. Lower line "4.800 KM!" is the KEYWORD and is 1.5–2 times the upper line's letter height, dominating the text block. Its front faces transition white-hot at the top through brilliant yellow to orange-red cores/edges #C8322A near the bottom, beveled, with fine readable lava-like surface cracks like PECAH! in the reference. Make the decimal-point glyph unambiguously visible, with a hot bright front face and dark outline. Dark red deep extrusion.
Behind only the keyword add the reference's broken glowing circular/elliptical shockwave strokes, restrained vibration arcs, a few tiny fragments and a translucent dark orange jagged burst for separation. Keep effects compact and do not overlap any character or hand.
Text with effects must fit wholly in the empty sky right of the second character, approximately x=54%–97%, y=5%–51% of the canvas. Preserve generous clear distance from heads and hands. All letters including exclamation mark fully inside the canvas. Mobile-first readability at 320px thumbnail width, clear word hierarchy, no excessive fine detail that weakens the lettering. No logos, signatures or watermark.

A2 alternative layout: same exact two lines and identical typography style, but more energetic: a slightly stronger rising diagonal of about 7 degrees, a slightly larger keyword line, and "TERDENGAR" offset slightly toward the upper right of the keyword. Keep every effect in the empty upper-right sky, the text fully legible, faces/hands unobscured, and the lower-right horizon unchanged. This must be a distinct layout from A1, still faithful to the same series reference.
```
