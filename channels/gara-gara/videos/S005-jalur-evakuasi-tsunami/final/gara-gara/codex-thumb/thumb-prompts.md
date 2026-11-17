# Prompt sampul Shorts

- Output: `short-1.png`
- Metode: built-in `image_gen`.
- Format: potret 9:16, resolusi native tertinggi yang tersedia.
- Acuan gaya dan karakter: `ref1.jpg`, `ref2.jpg`, `ref3.jpg`, `ref4.jpg`; komposisi baru.

## Prompt generasi awal

```text
Use case: stylized-concept.
Create ONE final YouTube Shorts cover illustration, portrait EXACT 9:16, at the highest available native resolution, ideally 2160x3840 pixels. This is a new composition using the four supplied images ONLY as style and character references, NOT as layouts to copy.

REFERENCE ROLES: ref1.jpg and ref3.jpg define the Indonesian young man's round oversized head, short simple black hair, brown skin, sage green jacket/hoodie, thin dark silhouette outlines, and smooth simple Blender cartoon rendering. ref2.jpg and ref4.jpg reinforce the same in-house 3D cartoon visual language and large expressive white eyes. The sign references define the simple green board and white border and emergency pictograms ONLY. Absolutely REMOVE/OMIT all reference lettering. Match the reference's simple rounded geometry, smooth shaded matte clay-like surfaces, simplified face, broad white oval eyes with black pupils, small round nose and minimal details. A polished smooth 3D Blender cartoon with subtle thin dark contours, NOT photorealism, NOT a flat 2D drawing. Keep the recognizable character design from these frames.

SCENE: A peaceful sunny Indonesian beach. Calm blue/turquoise sea and warm sand form an extremely soft blurred bokeh backdrop. Simple uncluttered scene, no other people. Warm slightly orange sunlight comes from the side and models the face, with gentle cool fill and soft shadows. Bright daylight, friendly curious mood.

SUBJECT AND EMOTION: One young Indonesian man, big round head, medium brown skin, short black hair, sage green hoodie/jacket. Close-up chest-up view, three-quarter front face clearly visible to the viewer, head tilted slightly upward toward a sign on his left (viewer left). Both huge white eyes are wide and their pupils clearly look up-left AT THE SIGN. One eyebrow distinctly raised, other lower, mouth slightly open in a small curious 'huh?' expression: bemused and inquisitive about why this sign exists beside such a calm sea. NOT frightened or panicking. In one hand he holds one green young coconut drink with a trimmed pale opening and one simple straw. Coconut visible near his chest just above the bottom quiet region.

SIGN: A LARGE vivid saturated emergency-green rectangular tsunami evacuation board fixed to a simple gray metal post, left of the young man's head, slightly higher than his head, roughly at head height. Board almost front-facing so every symbol is extremely legible at small phone thumbnail size. White inset rounded rectangular border. Inside ONLY large crisp white pictograms: a running human escaping away from a stylized curling tsunami-wave icon; below these a bold LEFT-pointing directional arrow. Pictograms fill the board elegantly with NO text strip, NO lettering, NO numerals. The white wave is ONLY a printed sign symbol; the actual sea stays perfectly calm. Board green and white graphics are the strongest contrast and most saturated focal accent. Keep board completely visible, no head or hand covering the symbols.

COMPOSITION, CRITICAL SAFE AREAS: Canvas normalized coordinates x=0 left to x=100 right, y=0 top to y=100 bottom. Reserve the ENTIRE top 25% height as empty clean blue sky, no clouds, no objects, no head, no sign, no palm leaves. Sky is deep rich blue darkening smoothly toward the very top, suitable for text the user will add later; DO NOT render that text. Put sign approximately x=17–47, y=28–48; character's oversized face approximately x=40–78, y=39–62. This keeps ALL important content inside the central 60–70% of frame width and well above y=70. Face and sign together read as one strong compact subject grouping, both BIG, with narrow breathing space between them. Coconut and hand approximately x=36–58, y=61–70. His sage torso can continue softly below but the bottom 30% must be visually quiet, with no important details there. Keep rightmost 18% calm and unobstructed for application buttons: only simple defocused background. No full-body pose, no wide establishing shot. Clear silhouette separation, high visual contrast and instantly readable at phone size.

ABSOLUTE EXCLUSIONS: NO TEXT ANYWHERE, no letters, no numbers, no typography, no punctuation symbols, no logos, no institutional names, no watermark, no captions, no signature. This includes the sign, clothing, straw and background. Do NOT render the video title or any words from this prompt. No large real waves, no flood, no destruction, no victims, no screaming, no panicked people, no scary imagery. No additional people, extra signs, busy scenery, palm canopy or foreground objects filling the reserved sky. No photographic realism, no 2D illustration.
```

## Prompt akhir — penyempurnaan komposisi

Input pertama adalah hasil generasi awal; input selanjutnya `ref1.jpg`, `ref3.jpg`, dan `ref4.jpg` sebagai acuan gaya.

```text
Refine the first supplied image into the FINAL cover. Other supplied images are STYLE REFERENCES only. Keep its smooth 3D Blender cartoon, young brown-skinned Indonesian man with simple short black hair, sage green hooded jacket, huge expressive white eyes looking UP-LEFT at the green tsunami evacuation sign, one raised eyebrow and slightly open mouth, warm orange sunlight and blurred calm beach. Keep absolutely ZERO TEXT, LETTERS, NUMBERS or LOGOS anywhere. Sign has ONLY white running person, wave pictogram, bold left arrow and white border.

ONE TARGETED CHANGE: Correct the safe-area placement by moving the entire subject grouping up a little and inward. Sign should occupy x=16–48%, y=28–48%; man's head x=42–79%, y=39–61%; coconut and hand x=38–57%, y=60–69%. Nothing important may extend into rightmost 18% or bottom 30%. Sign must stay large, almost frontal, and completely legible, head and sign visually adjacent. Do not obstruct sign pictograms. Keep a clean blue sky in top 25% of image, becoming DARK NAVY BLUE toward top for later title overlay. His sage torso can extend down naturally out of the frame; no strange sand fog, no floating torso disappearing midair. Bottom part is simple soft torso and/or defocused sand, no focal detail. Keep sea peaceful, no actual giant waves, no danger, no extra people, no added objects, no text, no 2D art, no photorealism. Maintain the thin dark outlines and simple round reference character design. One hand holds a green coconut with one straw.

OUTPUT: ONE portrait PNG, exact 9:16 canvas, highest available native resolution, preferably 2160x3840 pixels, at least 1080x1920 if possible. No borders.
```

## Hasil tersimpan

- Berkas final: `short-1.png`.
- Ukuran native yang dikembalikan tool: **941 × 1672 piksel** (rasio mendekati 9:16).
- Prompt meminta 2160 × 3840 atau ukuran native tertinggi; tool mengembalikan ukuran di atas. Berkas dipertahankan pada resolusi native tanpa upscaling.
- Pemeriksaan visual: tanpa teks, huruf, angka, logo, atau watermark; rambu berisi piktogram putih; langit atas kosong; laut tenang.
