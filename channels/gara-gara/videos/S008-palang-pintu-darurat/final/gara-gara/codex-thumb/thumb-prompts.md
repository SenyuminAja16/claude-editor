# Prompt sampul short-1.png

- Berkas akhir: `short-1.png`
- Metode: tool image_gen bawaan, satu generasi awal dan dua penyempurnaan.
- Referensi: `ref1.jpg`, `ref2.jpg`, `ref3.jpg`, `ref4.jpg`; acuan gaya, identitas tokoh, koridor, dan pintu, bukan komposisi.
- Resolusi asli yang dikembalikan generator: 941 × 1672 piksel (potret, mendekati 9:16 karena pembulatan dimensi generator).
- Prompt meminta resolusi native tertinggi, dengan target 2160 × 3840 bila didukung; generator tetap memberikan 941 × 1672. PNG disimpan tanpa pembesaran buatan.
- Tanpa teks, papan EXIT, merek, logo, api, asap, atau adegan panik.

## Prompt generasi awal

```text
Use case: stylized-concept
Asset type: one finished YouTube Shorts cover illustration, portrait EXACT 9:16, highest available native resolution, preferably 2160 x 3840 pixels. No text anywhere.

REFERENCE ROLES:
ref1.jpg: service corridor materials, lighting, and 3D rendering style only.
ref2.jpg: green metal emergency door, narrow rectangular frosted glass window, and long horizontal silver push bar design ONLY. OMIT its sign and ALL lettering.
ref3.jpg and ref4.jpg: exact character identity, round oversized head, short smooth black hair, brown Indonesian skin, large white expressive eyes, rounded nose and ears, sage-green shirt, dark blue jeans, clear plastic drink cup with lid and green straw. Use these as character and style references, NOT composition references.

PRIMARY REQUEST:
Create a fresh composition, a polished smooth Blender-style 3D cartoon render matching these references closely, with subtle thin dark silhouette outlines, rounded simple volumes, soft matte skin, huge round head and large white eyes with glossy black pupils. One young Indonesian man only, chest-up close-up, slightly left of center, body turned toward a green emergency door at center-right, face in a readable three-quarter view partly toward the camera. His eyes are wide open and glance toward the silver push bar / just-opening door, eyebrows raised, lips making a small rounded 'o': friendly amazed surprise at how easily the door opened, no fear. Keep the very round simple face and short close-cropped black hairstyle of ref4; avoid a different elaborate hairstyle or realistic face.

ACTION / DOOR:
His right arm naturally extends toward the center-right; one open palm presses the FRONT FACE of a large shiny horizontal silver emergency push bar attached to the green metal door. Clearly show physical palm-to-bar contact, normal anatomically coherent five-finger hand with thumb, fingers naturally separated enough to read, no gripping or twisting. The long push bar spans most of the visible door width, with silver mounting housings at its ends like ref2, bright metallic highlights and a dark inset. It must read unmistakably as a horizontal push bar mounted on the broad green door face, NOT a detached rod, lever, pull handle, or vertical handle. The door has JUST started to swing outward AWAY from the young man into a bright stairwell, a modest opening angle with the green push-side face still visible. A narrow brilliant white light gap at the free vertical edge makes the opening obvious. Include a small upright rectangular frosted-glass window above the bar, with dark thin frame. No knob, no separate handle, no writing on hardware.
His other hand holds a small transparent plastic drink cup with pale drink, simple translucent lid and green straw directly below his chin; the cup is unbranded. Two arms and two hands total.

LAYOUT IS CRITICAL:
Reserve the entire top 25% of the canvas as uninterrupted plain pale cream corridor wall, softly shaded a little darker toward the top, with NO objects, door frame, window, lights, hair, signs, marks, or text intruding into this title area. His entire head begins BELOW that top quarter, with top of hair about 28% down. Place the oversized face at x 34–44%, y 41%; keep both expressive eyes and mouth clear. Main action group (face, cup, pushing palm, silver bar, bright door gap) must be centered within x 18–82% and y 28–69%. Put the silver bar and touching palm around y 59–65%, large and legible at phone thumbnail size; door at center-right, its small window around y 43–50%. The white gap near x 78% must stay below the title area. Chest-up framing with torso continuing toward the bottom, no full-body composition. Keep the bottom 30% quiet with low-detail sage shirt / subdued green door / soft floor; no important fingers, face, cup, or push bar down there. The rightmost 15% is subdued simple background/door surface, no essential action. One dominant character, uncluttered background, no added people or props. Compose as a coherent close-up scene, not a collage or separate panels.

ENVIRONMENT / LIGHT:
Bright mall service corridor with pale cream walls and light gray tiles, very shallow depth of field and soft bokeh; minimal indistinct corridor details. Cool white fluorescent illumination from off-camera, pleasant clean visibility, gentle green reflected light from the door on the subject. Face clearly lit, rich warm brown skin against cool green door. Silver push bar and narrow white opening gap are the highest-contrast accents, alongside readable expressive eyes. Smooth clean 3D materials matching reference cartoon aesthetic, no photographic realism, no flat 2D illustration. The blank top wall must remain creamy rather than green.

ABSOLUTE EXCLUSIONS:
NO TEXT, letters, numerals, logos, brands, watermark, captions, signatures, signage, EXIT sign, pictograms, arrows, infographic symbols, or speech bubbles anywhere. No fire, smoke, disaster imagery, victims, horror, fear or panic. No extra limbs, duplicated hands, missing/extra/fused fingers. Do not copy camera angle or composition from any reference. Output ONE single portrait image.
```

## Prompt penyempurnaan komposisi dan kaus

Input utama: hasil generasi awal. Input pendukung: ref4.jpg dan ref2.jpg.

```text
Edit the FIRST image, preserving its excellent smooth outlined Blender 3D cartoon style, round Indonesian young man's identity, surprised eyes and small 'o' mouth, coherent five-finger palm pressing the silver push bar, drink, green metal door, and narrow white opening gap. The other two images are reference-only character/door style inputs, do not copy their composition or signs.

Correct the LAYOUT of the first image precisely: it currently wastes about 38% at the top and puts important action too low. Move the entire character and door action grouping UP about 10–11% of total canvas height, so top of hair is at y=27–28%, eyes y=40–43%, mouth y=50%, pushing palm and silver bar y=58–63%, and entire drink cup with holding hand y=55–68%. The full cup, ALL important fingers and complete bar must be ABOVE y=70%. Keep chest-up framing: the bottom 30% is quiet sage torso / green door / subdued tiled floor, no important action. The very top 25% must remain absolutely plain cream wall, slightly darker toward top; NO hair, lights, door frame, signs, objects, marks or text there. Make the opening light gap appear at about x=80–82% rather than x=92%, so the rightmost 15% remains subdued; keep the green door face broad enough that the shiny long bar is unmistakable and attached with its two end housings, not a detached rod. The bar should occupy x=49–80%, hand around x=64–70%, door rectangular frosted window around x=67%, y=42%. Character face left of center, in central safe area, no facial cropping. Preserve naturally connected limbs and hand-to-bar contact.

Change the sage garment to a plain SHORT-SLEEVE CREW-NECK T-SHIRT, no polo collar, no buttons. Maintain the reference's thin dark outlines, short smooth black hair, huge round head and very big white eyes, warm brown skin. No additional details or props. Pleasant cool-white indoor light and subtle green bounce; high readability on phone; silver bar and narrow opening light gap are strongest accents. Background corridor very softly blurred. Door only just starting to swing outward away from the young man, with a coherent small opening angle and push-side face visible.

Output one finished portrait EXACT 9:16 PNG, at highest supported native resolution; explicitly request 2160 x 3840 pixels if supported. No borders.
ABSOLUTE: NO TEXT OR LETTERING anywhere, no signs at all, no EXIT sign, letters, numbers, logos, brands, watermark, arrows, graphics, fire, smoke, fear or horror. Normal five-finger hands, two hands only.
```

## Prompt akhir

Input: hasil penyempurnaan komposisi dan kaus.

```text
Make one small targeted edit to the provided image: RAISE THE DRINK AND ITS HOLDING HAND, bending the left elbow naturally, so the clear cup is immediately below the character's chin and ALL of that cup-holding hand is above 69% of total image height. Keep cup small; cup lid around y=60%, cup base y=67%, hand centered y=65%, straw beside chin. Preserve two natural five-finger hands and coherent arms. Keep absolutely everything else exactly as shown: character identity, round big head at y=29%, surprised friendly expression, eyes glancing toward the opening green door, short black hair, brown Indonesian skin, sage SHORT-SLEEVE CREW-NECK T-SHIRT, long shiny silver horizontal emergency push bar and pressing palm at y=60%, frosted rectangular glass window, narrow bright white gap as door begins to swing outward AWAY from him, soft pale-cream blurred corridor. The entire top 25% stays plain slightly darkening cream wall with no objects. Bottom 30% becomes quiet torso/door/floor with no cup or essential hands. Keep right side subdued. Smooth Blender-style 3D cartoon render, thin dark outlines, matching the input exactly. No text, letters, numerals, signs, logos, watermark, fire, smoke, panic, or extra props. One portrait image EXACT 9:16, highest available image resolution, target 2160x3840.
```

