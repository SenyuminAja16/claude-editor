# Prompt sampul short-1.png

- Mode: built-in image_gen.
- Jenis: stylized-concept; satu sampul YouTube Shorts vertikal tanpa teks.
- Acuan: ref1.jpg dan ref3.jpg (identitas tokoh dan gaya), ref4.jpg (proporsi wajah/material), ref2.jpg (HP dan bentuk ikon panah dobel; seluruh tulisan acuan dikecualikan).
- Hasil terpilih: revisi tata letak; wajah dan seluruh layar HP di atas area bawah 30%, bagian atas polos untuk judul.
- Resolusi native keluaran generator: 941 × 1672 px. Ekspor akhir: 2160 × 3840 px, rasio tepat 9:16, diperbesar dengan filter Lanczos. Pembesaran ekspor tidak menambah detail native.

## Prompt generasi awal

```text
Use case: stylized-concept.
Create ONE finished YouTube Shorts cover illustration, portrait exact 9:16, highest available native resolution, preferably 2160 x 3840. No text anywhere.

REFERENCE ROLES: ref1.jpg and ref3.jpg are character identity and 3D rendering style references; ref4.jpg is an additional facial proportions and materials reference. ref2.jpg is only a reference for the black phone, light gray chat background, white message bubble and small gray double-forward arrow shape. Do NOT copy the composition of any reference. Do NOT reproduce any of the words, names, numerals, logos or other interface icons visible in the references.

STYLE AND CHARACTER: faithfully match this series' Blender-like smooth 3D cartoon render with subtly simplified low-poly forms and thin dark silhouette edges. The SAME Indonesian young man as ref1/ref3: warm brown skin, oversized round head, enormous expressive white eyes with large black pupils and small white catchlights, simple rounded nose, thick black eyebrows, short black side-swept hair, sage green plain T-shirt. Preserve the reference character's face and proportions, no photorealism and no flat 2D illustration.

SCENE AND COMPOSITION: nighttime living room. A single man, chest-up close-up, centered slightly to the right, holding ONE large black plain smartphone upright with ONE hand in the left-middle foreground. Camera sees the illuminated phone screen almost perfectly front-on, clearly and completely, with minimal perspective distortion. His eyes glance left toward the phone while his face remains legible to the viewer. His head is completely BELOW the top 25% of the canvas. The upper 25% must be entirely unobstructed plain dark warm brown/navy living-room wall, a smooth gradient getting darker upward, reserved for a title added later. No lamp, pictures, objects or head intruding in that top area. Face approximately x=43–83%, y=29–58%; phone approximately x=20–49%, y=43–69%. Keep both eyes and the arrow icon within the middle 60–70% of the frame. The far-right column must remain quiet, and the bottom 30% contains only subdued simple torso and blurred sofa shapes, no important details. Frame the chest down to the bottom with low visual detail. Background is very heavily defocused gray-green sofa and warm living-room wall, subtle orange lamplight bokeh below the title area, minimal clutter.

EXPRESSION: puzzled, mildly skeptical curiosity, wide eyes looking toward the phone, ONE eyebrow visibly raised higher than the other, small closed slightly crooked mouth, conveying 'why has this been forwarded so many times?' Friendly and inquisitive. No fear, no panic, no horror.

PHONE SCREEN — MOST IMPORTANT DETAIL: a large bright light-gray screen, plain black unbranded bezel. ONE large white rounded chat bubble. At the top-left INSIDE this white bubble place a very legible gray DOUBLE FORWARD icon: exactly TWO closely overlapping curved arrows, both bending upward and pointing RIGHT, like the small frequently-forwarded icon in ref2. Two rightward curved arrows, NOT checkmarks, NOT chevrons, NOT a refresh/loop symbol, NOT a single arrow. Make the icon large enough to recognize in a small phone thumbnail. Under this double arrow symbol, place only three or four thick short light gray rounded horizontal placeholder bars, unequal lengths. No actual characters. The rest of the screen is empty light gray. No status bar content, no app header, no contact names, no timestamps, no keyboard, no navigation symbols. The double arrow has darker gray than the placeholder bars for clarity.

LIGHT AND READABILITY: warm orange ambient rim and side lighting, with cool blue-white screen light reflecting visibly across the near cheek, eyes and nose. High contrast between dark background, expressive face, and the luminous phone. The phone screen and its gray double-arrow icon are the strongest contrast focus. Keep the subject large, emotionally clear and readable at tiny thumbnail size.

ABSOLUTE EXCLUSIONS: NO TEXT, NO LETTERS, NO NUMBERS, NO WORDS OR PSEUDO-WRITING anywhere, including the screen. NO WhatsApp logo, NO brand marks, NO application name, NO watermark, NO caption, NO title drawn into the art. No violence, crowd, victim, kidnappers, scary imagery, fearful or panicked face. No additional people. Opaque image.
```

## Prompt akhir — revisi tata letak

Input pertama adalah hasil generasi awal; input berikutnya ref1.jpg dan ref3.jpg.

```text
Refine this generated cover into its final production layout. Use the first image as the EDIT TARGET. Remaining references ref1 and ref3 show the exact existing character identity and Blender-like 3D rendering style to preserve. Preserve the same young Indonesian man, skin tone, black short side-swept hair, huge white eyes, sage T-shirt, smooth 3D shading with dark silhouette outlines, skeptical curious expression, orange evening light, blue screen reflection, plain dark background, white message bubble and the beautifully clear two overlapping curved RIGHT-facing gray forward arrows. Keep absolutely NO letters, numbers, text, logos, brands or watermarks.

Make ONE targeted layout correction: reposition and scale the man and phone so that BOTH THE FACE AND THE ENTIRE PHONE SCREEN fit in the central safe area ABOVE the bottom 30% and AWAY from the right edge. In the target image the phone sits too low and too far left, and the head is too far right. Raise the phone substantially (about 14% of total canvas height) and move it right (about 12% canvas width), reducing it slightly if needed; phone bounds should be approximately x=19–47%, y=39–68%. Entire black bezel, holding fingers and all screen contents must be visible. Move the head a little upward and left; head bounds approximately x=40–87%, y=27–64%, with both eyes, nose and mouth at x<81%. One eyebrow should be clearly raised higher than the other. Mouth small closed and crooked with skeptical curiosity, no fear. Eyes look toward the phone on viewer's left. Keep natural single-hand grip and arm anatomy.

The top 25% is perfectly plain unobstructed dark brown/navy wall getting darker upward. The bottom 30% is quiet plain sage torso, sleeve and very blurred sofa only: no phone, no face, no icon. The rightmost 13% is quiet shadowed background or indistinct torso, no important facial features. Preserve a compelling large close-up composition, ONE subject, soft warm orange light and cool screen glow, highest contrast on luminous phone and double-forward icon. Phone screen must contain exactly one large white bubble on light gray, with exactly TWO overlapping curved rightward gray forward arrows at its top, and three gray rounded placeholder bars below. Preserve these shapes precisely.

Deliver one finished opaque PNG in EXACT portrait 9:16 aspect ratio. Use maximum available native output resolution; request 2160 x 3840 pixels if available. Do not add borders or caption. Do not reproduce the old low phone position.
```

