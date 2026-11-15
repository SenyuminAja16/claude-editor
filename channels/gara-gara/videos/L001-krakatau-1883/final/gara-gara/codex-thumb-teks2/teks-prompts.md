# Prompt akhir thumbnail

Empat keluaran: B1.png, B2.png, C1.png, C2.png — PNG RGB 3840 × 2160, rasio 16:9.

Metode: built-in image_gen dengan transparent_background=true untuk membuat lapisan tulisan; FFmpeg untuk crop, penempatan alpha, dan ekspor. Ilustrasi bersumber langsung dari src-B.png atau src-C.png; tidak digenerasi ulang. Gambar sumber 1664 × 936 dan hasil generasi lapisan 1672 × 941 diperbesar dengan Lanczos untuk ekspor 4K; ini bukan detail sumber 4K native. Ejaan dan penempatan diperiksa secara visual.

C1 memakai lapisan tulisan yang sama dengan B2 agar gaya konsisten. Lapisan dipindahkan ke langit kanan atas di src-C.png. Percobaan generasi terpisah C1 tidak dipakai karena efek cahayanya terlalu luas.

## B1.png

Sumber ilustrasi: src-B.png.
Lapisan generasi: /home/ahmad-mafaza-afnani/.codex/generated_images/01a1d939-bec0-7c62-b4f9-e91358f112fe/exec-8f098fb9-1156-4a85-865b-29e89e2f2a42.png.
Crop lapisan (lebar, tinggi, x, y): 870, 610, 8, 5. Lebar penempatan 700 px, posisi x=32, y=24, pada koordinat gambar sumber 1664 × 936; proporsi lapisan dipertahankan. Koordinat dan ukuran dikalikan 3840/1664 pada ekspor final. Alpha di bawah 4/255 dibersihkan untuk menghindari bintik tipis di luar tulisan.

```text
Use case: compositing. Asset: a premium explosive Indonesian YouTube-thumbnail typography overlay, landscape 16:9 canvas, request 3840 x 2160 highest available resolution.
The reference image is ONLY a positioning guide. OUTPUT ONLY THE NEW TYPOGRAPHY AND ITS LOCAL EFFECTS ON A GENUINELY TRANSPARENT ALPHA BACKGROUND, on the same full 16:9 canvas. Do not output, repaint, or include any part of the reference illustration: no person, hat, ocean, sky, volcano, island, ship, scenery, background rectangle or full-screen color. All unused canvas must have alpha zero. This text layer will be composited over the completely unchanged source image.
Typography: uppercase extremely heavy condensed bold sans-serif with generous, clear letter counters, deep sculpted 3D extrusion, very thick dark outline #17181C, hard offset drop shadow. Energetic slightly forward italic letters and upward tilted word baselines, varying word sizes. Keyword cap height 1.5–2x supporting word cap height, exceptionally prominent and dramatic. Keyword face hot-white at the upper face to incandescent yellow with orange-red molten recesses and #C8322A edges, subtle branching hairline cracks across solid readable faces. Supporting words have yellow-orange #FFD43B to #FF8A2A faces. Behind keyword only: broken elliptical shockwave arcs and jagged vibration rings, modest translucent dark-orange jagged explosion burst, a few tiny flying debris chips. Keep effects tight and subordinate to the legible words, not noisy. Dramatic force, depth and impact, much more explosive than ordinary rounded orange lettering. Preserve exact spelling, no added text, logo or watermark. All strokes and punctuation must be unambiguous at small phone thumbnail size.

B1 overlay. Use src-B.png reference only as positioning guide. Keep ALL typography and ALL effects within the empty upper LEFT sky: normalized x=0.025 to 0.465, y=0.045 to 0.51 of full canvas. Stay well away from the captain's hat and face on the right and the small volcano below. Leave the ENTIRE right half and bottom half transparent, especially bottom right. Exactly THREE lines, reading:
"GENDANG"
"TELINGA"
"PECAH!"
The first two lines are large yellow-orange supporting words. The third line PECAH! is the largest, blazing hot-white/yellow/red keyword, about 1.7 times their cap height, with visible fine cracks. Arrange as a tightly packed dynamic upward-slanting explosive typographic stack, not three level straight rows. Use almost all available upper-left width, retaining canvas margins.
Spell check G E N D A N G / T E L I N G A / P E C A H !. No quote marks. Do not include the source image in output; transparency everywhere outside the text/effect overlay.
```

## B2.png

Sumber ilustrasi: src-B.png.
Lapisan generasi: /home/ahmad-mafaza-afnani/.codex/generated_images/01a1d939-bec0-7c62-b4f9-e91358f112fe/exec-7193e397-a3ba-433c-9f25-65de33088363.png.
Crop lapisan (lebar, tinggi, x, y): 870, 505, 24, 35. Lebar penempatan 740 px, posisi x=32, y=60, pada koordinat gambar sumber 1664 × 936; proporsi lapisan dipertahankan. Koordinat dan ukuran dikalikan 3840/1664 pada ekspor final. Alpha di bawah 4/255 dibersihkan untuk menghindari bintik tipis di luar tulisan.

```text
Use case: compositing. Asset: a premium explosive Indonesian YouTube-thumbnail typography overlay, landscape 16:9 canvas, request 3840 x 2160 highest available resolution.
The reference image is ONLY a positioning guide. OUTPUT ONLY THE NEW TYPOGRAPHY AND ITS LOCAL EFFECTS ON A GENUINELY TRANSPARENT ALPHA BACKGROUND, on the same full 16:9 canvas. Do not output, repaint, or include any part of the reference illustration: no person, hat, ocean, sky, volcano, island, ship, scenery, background rectangle or full-screen color. All unused canvas must have alpha zero. This text layer will be composited over the completely unchanged source image.
Typography: uppercase extremely heavy condensed bold sans-serif with generous, clear letter counters, deep sculpted 3D extrusion, very thick dark outline #17181C, hard offset drop shadow. Energetic slightly forward italic letters and upward tilted word baselines, varying word sizes. Keyword cap height 1.5–2x supporting word cap height, exceptionally prominent and dramatic. Keyword face hot-white at the upper face to incandescent yellow with orange-red molten recesses and #C8322A edges, subtle branching hairline cracks across solid readable faces. Supporting words have yellow-orange #FFD43B to #FF8A2A faces. Behind keyword only: broken elliptical shockwave arcs and jagged vibration rings, modest translucent dark-orange jagged explosion burst, a few tiny flying debris chips. Keep effects tight and subordinate to the legible words, not noisy. Dramatic force, depth and impact, much more explosive than ordinary rounded orange lettering. Preserve exact spelling, no added text, logo or watermark. All strokes and punctuation must be unambiguous at small phone thumbnail size.

B2 overlay. src-B.png is ONLY a positioning guide. ALL text/effects must stay in upper LEFT empty sky x=0.025..0.465, y=0.055..0.49; do not touch the captain's hat/face to the right or small volcano below. Entire right half and lower half must be transparent.
Exactly TWO reading lines:
"SUARA TERKERAS"
"DI BUMI"
CRITICAL: SUARA and TERKERAS are on the SAME first line. SUARA is a much smaller yellow-orange word immediately to the left of the blazing keyword TERKERAS; align their baselines. TERKERAS is the largest hot white/yellow molten keyword at 1.7 times SUARA's cap height, cracked, thick 3D extrusions, tight surrounding shockwave rings and burst. Condense keyword letterforms to fit comfortably. Second line DI BUMI centered under the first line in large yellow-orange supporting letters, about the height of SUARA. Dynamic upward-slanted baselines. Do not put SUARA above TERKERAS. Make the entire title powerful and readable.
Spell check S U A R A [space] T E R K E R A S / D I [space] B U M I. No exclamation point and no quotation marks. Nothing else.
```

## C1.png

Sumber ilustrasi: src-C.png.
Lapisan generasi: /home/ahmad-mafaza-afnani/.codex/generated_images/01a1d939-bec0-7c62-b4f9-e91358f112fe/exec-7193e397-a3ba-433c-9f25-65de33088363.png.
Crop lapisan (lebar, tinggi, x, y): 870, 505, 24, 35. Lebar penempatan 750 px, posisi x=872, y=70, pada koordinat gambar sumber 1664 × 936; proporsi lapisan dipertahankan. Koordinat dan ukuran dikalikan 3840/1664 pada ekspor final. Alpha di bawah 4/255 dibersihkan untuk menghindari bintik tipis di luar tulisan.

Prompt generasi yang dipakai adalah prompt B2 di bawah; petunjuk kiri atas hanya digunakan saat generasi lapisan, lalu lapisan diposisikan di kanan atas saat komposit.

```text
Use case: compositing. Asset: a premium explosive Indonesian YouTube-thumbnail typography overlay, landscape 16:9 canvas, request 3840 x 2160 highest available resolution.
The reference image is ONLY a positioning guide. OUTPUT ONLY THE NEW TYPOGRAPHY AND ITS LOCAL EFFECTS ON A GENUINELY TRANSPARENT ALPHA BACKGROUND, on the same full 16:9 canvas. Do not output, repaint, or include any part of the reference illustration: no person, hat, ocean, sky, volcano, island, ship, scenery, background rectangle or full-screen color. All unused canvas must have alpha zero. This text layer will be composited over the completely unchanged source image.
Typography: uppercase extremely heavy condensed bold sans-serif with generous, clear letter counters, deep sculpted 3D extrusion, very thick dark outline #17181C, hard offset drop shadow. Energetic slightly forward italic letters and upward tilted word baselines, varying word sizes. Keyword cap height 1.5–2x supporting word cap height, exceptionally prominent and dramatic. Keyword face hot-white at the upper face to incandescent yellow with orange-red molten recesses and #C8322A edges, subtle branching hairline cracks across solid readable faces. Supporting words have yellow-orange #FFD43B to #FF8A2A faces. Behind keyword only: broken elliptical shockwave arcs and jagged vibration rings, modest translucent dark-orange jagged explosion burst, a few tiny flying debris chips. Keep effects tight and subordinate to the legible words, not noisy. Dramatic force, depth and impact, much more explosive than ordinary rounded orange lettering. Preserve exact spelling, no added text, logo or watermark. All strokes and punctuation must be unambiguous at small phone thumbnail size.

B2 overlay. src-B.png is ONLY a positioning guide. ALL text/effects must stay in upper LEFT empty sky x=0.025..0.465, y=0.055..0.49; do not touch the captain's hat/face to the right or small volcano below. Entire right half and lower half must be transparent.
Exactly TWO reading lines:
"SUARA TERKERAS"
"DI BUMI"
CRITICAL: SUARA and TERKERAS are on the SAME first line. SUARA is a much smaller yellow-orange word immediately to the left of the blazing keyword TERKERAS; align their baselines. TERKERAS is the largest hot white/yellow molten keyword at 1.7 times SUARA's cap height, cracked, thick 3D extrusions, tight surrounding shockwave rings and burst. Condense keyword letterforms to fit comfortably. Second line DI BUMI centered under the first line in large yellow-orange supporting letters, about the height of SUARA. Dynamic upward-slanted baselines. Do not put SUARA above TERKERAS. Make the entire title powerful and readable.
Spell check S U A R A [space] T E R K E R A S / D I [space] B U M I. No exclamation point and no quotation marks. Nothing else.
```

## C2.png

Sumber ilustrasi: src-C.png.
Lapisan generasi: /home/ahmad-mafaza-afnani/.codex/generated_images/01a1d939-bec0-7c62-b4f9-e91358f112fe/exec-24c4b4f4-f08b-4e89-9f9c-4128ce61ffb2.png.
Crop lapisan (lebar, tinggi, x, y): 1110, 550, 548, 34. Lebar penempatan 780 px, posisi x=850, y=90, pada koordinat gambar sumber 1664 × 936; proporsi lapisan dipertahankan. Koordinat dan ukuran dikalikan 3840/1664 pada ekspor final. Alpha di bawah 4/255 dibersihkan untuk menghindari bintik tipis di luar tulisan.

```text
Use case: compositing. Asset: a premium explosive Indonesian YouTube-thumbnail typography overlay, landscape 16:9 canvas, request 3840 x 2160 highest available resolution.
The reference image is ONLY a positioning guide. OUTPUT ONLY THE NEW TYPOGRAPHY AND ITS LOCAL EFFECTS ON A GENUINELY TRANSPARENT ALPHA BACKGROUND, on the same full 16:9 canvas. Do not output, repaint, or include any part of the reference illustration: no person, hat, ocean, sky, volcano, island, ship, scenery, background rectangle or full-screen color. All unused canvas must have alpha zero. This text layer will be composited over the completely unchanged source image.
Typography: uppercase extremely heavy condensed bold sans-serif with generous, clear letter counters, deep sculpted 3D extrusion, very thick dark outline #17181C, hard offset drop shadow. Energetic slightly forward italic letters and upward tilted word baselines, varying word sizes. Keyword cap height 1.5–2x supporting word cap height, exceptionally prominent and dramatic. Keyword face hot-white at the upper face to incandescent yellow with orange-red molten recesses and #C8322A edges, subtle branching hairline cracks across solid readable faces. Supporting words have yellow-orange #FFD43B to #FF8A2A faces. Behind keyword only: broken elliptical shockwave arcs and jagged vibration rings, modest translucent dark-orange jagged explosion burst, a few tiny flying debris chips. Keep effects tight and subordinate to the legible words, not noisy. Dramatic force, depth and impact, much more explosive than ordinary rounded orange lettering. Preserve exact spelling, no added text, logo or watermark. All strokes and punctuation must be unambiguous at small phone thumbnail size.

C2 overlay. src-C.png is ONLY a positioning guide. ALL text/effects within upper RIGHT empty sky x=0.515..0.975, y=0.065..0.53. The huge volcano and smoke on the left are NOT part of output. The small ship below right must remain unobstructed. Entire left half and lower 45% of canvas transparent; bottom right transparent.
Exactly TWO reading lines:
"TERDENGAR"
"SAMPAI AUSTRALIA!"
CRITICAL: SAMPAI and AUSTRALIA! are on the SAME second line, not stacked. TERDENGAR is the first line in yellow-orange. On the second line SAMPAI is a smaller yellow-orange word immediately to the left of the much larger hot white/yellow molten cracked keyword AUSTRALIA!, with aligned baselines. Keyword cap height approximately 1.6x supporting words. Use condensed extremely bold letters so every letter of AUSTRALIA! remains clear and fits inside this right-hand sky area. Deep 3D extrusion, huge impact and tight broken shockwave arcs behind the keyword, small debris, no distracting scenery. Dynamic slight upward-slant.
Spell check T E R D E N G A R / S A M P A I [space] A U S T R A L I A !. Correct spelling AUSTRALIA! with one exclamation point. No quotation marks. Nothing else.
```


