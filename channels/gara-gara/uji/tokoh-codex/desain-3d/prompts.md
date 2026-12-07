# Prompt akhir — Pak Darto

Dibuat dengan tool bawaan `image_gen` (bukan CLI). Acuan identitas: `acuan-tokoh-lama.png`. Setiap varian dibuat sebagai satu gambar terpisah.

Berkas final: `pak-1.png`, `pak-2.png`, `pak-3.png`. Resolusi keluaran native yang diberikan tool: **1086 × 1448 piksel**, rasio potret **3:4**. Prompt meminta resolusi native tertinggi; permintaan 3072 × 4096 tidak menghasilkan berkas berukuran lebih besar. Berkas disalin langsung dari keluaran tool tanpa upscale.

Prompt di bawah dicatat persis seperti dikirim, dalam urutan yang menghasilkan masing-masing berkas final. Prompt penyempurnaan menggunakan hasil tahap sebelumnya sebagai gambar masukan. Untuk varian 2, koreksi akhir langsung memakai hasil prompt awal.

## pak-1.png

### Prompt awal

```text
Use case: stylized-concept.
Asset type: a production character design render for AI image-to-3D reconstruction, for an Indonesian history YouTube animation channel.
Input image: acuan-tokoh-lama.png is an IDENTITY REFERENCE ONLY for Pak Darto: an approachable Indonesian father with a thick black mustache and a blue shirt. Completely redesign its primitive sphere head and egg body into a mature, appealing original animated-feature-quality character. Do not copy the reference's room, lighting, pose, smooth spherical anatomy, mitten hands, or outlines.
Subject: exactly ONE original Indonesian man named Pak Darto, approximately 45 years old, ordinary office worker. Medium warm brown sawo matang skin, slightly chubby cheeks, modest pot belly, short neatly combed BLACK hair with modest recession/thinning at the temples, sculpted hair volume and readable individual locks. Thick BLACK mustache, dark brown eyes, open eyes, closed mouth with a small neutral-friendly smile, gently humorous approachable demeanor. Recognizably a middle-aged father, not a child.
Wardrobe: long-sleeve button-up woven fabric shirt in muted blue #3d6e8f, properly tucked into dark charcoal gray tailored trousers; dark brown leather belt with simple plain buckle; black closed-toe formal leather office shoes. Clear structured collar, small unmarked buttons, button placket, sleeve cuffs, seam construction and restrained believable cloth folds at elbows, waist and knees. Soft stylized materials, restrained specular reflections.
TECHNICAL COMPOSITION: single full-body FRONT view centered on a PORTRAIT 3:4 canvas at the highest available native resolution. Entire character from top of hair through soles of BOTH shoes fully visible with generous clean margin on all sides, including fingertips. Camera straight-on at chest height, level and parallel to body, orthographic/very long lens with virtually no perspective distortion. Face, shoulders, hips, knees and both shoes all face directly forward; both ears visible symmetrically.
POSE: symmetrical relaxed anatomical A-pose. Stand upright, both upper arms extend downward and outward about 35 degrees away from vertical torso, elbows almost straight, wrists neutral, both hands clearly separated from hips and clothes. Palms orient downward/inward, not forward or upward. Five anatomically coherent fingers on each hand, including thumbs, fingers gently splayed with clean visible gaps. Legs slightly apart with a clear gap between them, feet flat and forward. No gesture, no bent raised forearms.
Style: polished high quality 3D cartoon render with sculptural dimensional forms, subtle warm soft shading, appealing designed anatomy, high-quality family animation craftsmanship. Original design, no resemblance to any existing film, franchise, brand, or named studio character. NOT photorealistic, NOT 2D, NOT a flat illustration.
Lighting/backdrop: evenly lit neutral-white soft studio illumination, no hard shadows. Absolutely plain uniform white or extremely pale gray background, same color all the way to the bottom. Isolated figure with NO floor, NO ground plane, NO horizon, NO contact shadow, NO cast shadow, NO pedestal, NO environment, NO props, NO other objects.
No text, letters, labels, numbers, logos, watermark, frame, multi-view sheet, comparison panel or additional character.

VARIANT 1: moderate-chibi proportions, approximately 3 heads tall (head including hair and chin is about ONE THIRD of full height). Soft round friendly face, but head must NOT be a perfect sphere: sculpt readable cheekbones, gentle jaw plane and distinct small chin, developed nose and ears. Compact stocky middle-aged body, short but anatomically clear arms and legs, complete articulated fingers. Avoid baby proportions or giant infant eyes.
```

### Prompt penyempurnaan

```text
Refine this render into FINAL VARIANT 1. Main correction: make the character truly THREE HEADS TALL, with crown-to-chin measuring about 33% of crown-to-sole height, by shortening torso and legs and slightly enlarging the mature rounded head. Current body is too tall. Preserve this specific friendly middle-aged face, black mustache, blue #3d6e8f tucked office shirt, dark trousers, brown belt and black formal shoes, fine sculpted hair and cloth detail. Head is rounded but includes jaw and chin. Preserve frontal symmetrical A-pose with arms 35 degrees away from vertical torso. Correct BOTH hands to have FIVE fingers each including one thumb, gently but clearly splayed so every individual finger has its own readable silhouette and small visible white gap; palms face inward/downward with a slight angle that reveals the separation. No overlapping/merged fingers. Use a centered full body portrait 3:4 with at least 5% white margin above the hair and below both shoes, and sufficient margin beyond fingertips. Plain perfectly white background, no floor, no cast/contact shadow. Highest supported native resolution, ideally 3072 x 4096 pixels if supported. Single original polished 3D cartoon character, no text/marks/props, eyes open and mouth closed. Do not change identity, clothes, front view or soft lighting.
```

### Prompt koreksi akhir

```text
Change ONLY the relative size of the head in this character render: reduce the head's linear dimensions by about 12 percent, keep its attachment naturally at the neck and extend the neck/torso connection as necessary. The current head is slightly too large. The FINAL head from hair crown through chin must be approximately ONE THIRD (33 percent) of total character height, NOT 38 percent. Preserve the rounded mature friendly face and all facial details, finger separation, A-pose, blue shirt, pot belly, belt, gray trousers, black formal shoes and all colors/materials. Keep exactly one full body straight frontal 3D cartoon character on plain white, no floor or shadows, no text. Preserve portrait 3:4 and whitespace, no cropping. Highest native resolution available.
```

## pak-2.png

### Prompt awal

```text
Use case: stylized-concept.
Asset type: a production character design render for AI image-to-3D reconstruction, for an Indonesian history YouTube animation channel.
Input image: acuan-tokoh-lama.png is an IDENTITY REFERENCE ONLY for Pak Darto: an approachable Indonesian father with a thick black mustache and a blue shirt. Completely redesign its primitive sphere head and egg body into a mature, appealing original animated-feature-quality character. Do not copy the reference's room, lighting, pose, smooth spherical anatomy, mitten hands, or outlines.
Subject: exactly ONE original Indonesian man named Pak Darto, approximately 45 years old, ordinary office worker. Medium warm brown sawo matang skin, slightly chubby cheeks, modest pot belly, short neatly combed BLACK hair with modest recession/thinning at the temples, sculpted hair volume and readable individual locks. Thick BLACK mustache, dark brown eyes, open eyes, closed mouth with a small neutral-friendly smile, gently humorous approachable demeanor. Recognizably a middle-aged father, not a child.
Wardrobe: long-sleeve button-up woven fabric shirt in muted blue #3d6e8f, properly tucked into dark charcoal gray tailored trousers; dark brown leather belt with simple plain buckle; black closed-toe formal leather office shoes. Clear structured collar, small unmarked buttons, button placket, sleeve cuffs, seam construction and restrained believable cloth folds at elbows, waist and knees. Soft stylized materials, restrained specular reflections.
TECHNICAL COMPOSITION: single full-body FRONT view centered on a PORTRAIT 3:4 canvas at the highest available native resolution. Entire character from top of hair through soles of BOTH shoes fully visible with generous clean margin on all sides, including fingertips. Camera straight-on at chest height, level and parallel to body, orthographic/very long lens with virtually no perspective distortion. Face, shoulders, hips, knees and both shoes all face directly forward; both ears visible symmetrically.
POSE: symmetrical relaxed anatomical A-pose. Stand upright, both upper arms extend downward and outward about 35 degrees away from vertical torso, elbows almost straight, wrists neutral, both hands clearly separated from hips and clothes. Palms orient downward/inward, not forward or upward. Five anatomically coherent fingers on each hand, including thumbs, fingers gently splayed with clean visible gaps. Legs slightly apart with a clear gap between them, feet flat and forward. No gesture, no bent raised forearms.
Style: polished high quality 3D cartoon render with sculptural dimensional forms, subtle warm soft shading, appealing designed anatomy, high-quality family animation craftsmanship. Original design, no resemblance to any existing film, franchise, brand, or named studio character. NOT photorealistic, NOT 2D, NOT a flat illustration.
Lighting/backdrop: evenly lit neutral-white soft studio illumination, no hard shadows. Absolutely plain uniform white or extremely pale gray background, same color all the way to the bottom. Isolated figure with NO floor, NO ground plane, NO horizon, NO contact shadow, NO cast shadow, NO pedestal, NO environment, NO props, NO other objects.
No text, letters, labels, numbers, logos, watermark, frame, multi-view sheet, comparison panel or additional character.

VARIANT 2: noticeably taller and more mature proportions, approximately 4 heads tall (head including hair and chin is about ONE QUARTER of full height). Distinctive characterful face with a more defined broad jaw, visible chin and cheekbones, heavier dark eyebrows and a slightly longer facial silhouette. Friendly middle-aged office father, warm expressive eyes, no scowl. Relatively longer legs and torso while retaining a modest pot belly. Not realistic adult 7-head proportions.
```

### Prompt koreksi akhir

```text
Change this specific character render with TWO targeted corrections: 1. Enlarge the whole head including face, jaw and hair by approximately 18 percent relative to the body so crown-to-chin becomes about ONE QUARTER (25 percent) of crown-to-shoe-sole height. Keep body stocky with modest pot belly and retain defined jaw and thick eyebrows. This is a 4-heads-tall stylized cartoon, not a long skinny realistic man. 2. Separate all FIVE digits on EACH hand: four fingers and one thumb, small clean visible gaps between fingertips, hands relaxed angled inward/downward, palms not facing forward. Preserve this exact friendly mature mustached face, short sculpted black hair, blue #3d6e8f shirt tucked in, dark charcoal trousers, brown belt, black formal shoes, rich 3D animation materials, shirt cloth folds, buttons, collar and cuffs. Maintain straight frontal symmetric A-pose with arms about 35 degrees from torso, legs slightly apart. Full body centered on portrait 3:4, uniform white background with no floor, no shadows or props or text. Keep at least 4 percent white space above hair and below shoe soles. Highest supported native resolution.
```

## pak-3.png

### Prompt awal

```text
Use case: stylized-concept.
Asset type: a production character design render for AI image-to-3D reconstruction, for an Indonesian history YouTube animation channel.
Input image: acuan-tokoh-lama.png is an IDENTITY REFERENCE ONLY for Pak Darto: an approachable Indonesian father with a thick black mustache and a blue shirt. Completely redesign its primitive sphere head and egg body into a mature, appealing original animated-feature-quality character. Do not copy the reference's room, lighting, pose, smooth spherical anatomy, mitten hands, or outlines.
Subject: exactly ONE original Indonesian man named Pak Darto, approximately 45 years old, ordinary office worker. Medium warm brown sawo matang skin, slightly chubby cheeks, modest pot belly, short neatly combed BLACK hair with modest recession/thinning at the temples, sculpted hair volume and readable individual locks. Thick BLACK mustache, dark brown eyes, open eyes, closed mouth with a small neutral-friendly smile, gently humorous approachable demeanor. Recognizably a middle-aged father, not a child.
Wardrobe: long-sleeve button-up woven fabric shirt in muted blue #3d6e8f, properly tucked into dark charcoal gray tailored trousers; dark brown leather belt with simple plain buckle; black closed-toe formal leather office shoes. Clear structured collar, small unmarked buttons, button placket, sleeve cuffs, seam construction and restrained believable cloth folds at elbows, waist and knees. Soft stylized materials, restrained specular reflections.
TECHNICAL COMPOSITION: single full-body FRONT view centered on a PORTRAIT 3:4 canvas at the highest available native resolution. Entire character from top of hair through soles of BOTH shoes fully visible with generous clean margin on all sides, including fingertips. Camera straight-on at chest height, level and parallel to body, orthographic/very long lens with virtually no perspective distortion. Face, shoulders, hips, knees and both shoes all face directly forward; both ears visible symmetrically.
POSE: symmetrical relaxed anatomical A-pose. Stand upright, both upper arms extend downward and outward about 35 degrees away from vertical torso, elbows almost straight, wrists neutral, both hands clearly separated from hips and clothes. Palms orient downward/inward, not forward or upward. Five anatomically coherent fingers on each hand, including thumbs, fingers gently splayed with clean visible gaps. Legs slightly apart with a clear gap between them, feet flat and forward. No gesture, no bent raised forearms.
Style: polished high quality 3D cartoon render with sculptural dimensional forms, subtle warm soft shading, appealing designed anatomy, high-quality family animation craftsmanship. Original design, no resemblance to any existing film, franchise, brand, or named studio character. NOT photorealistic, NOT 2D, NOT a flat illustration.
Lighting/backdrop: evenly lit neutral-white soft studio illumination, no hard shadows. Absolutely plain uniform white or extremely pale gray background, same color all the way to the bottom. Isolated figure with NO floor, NO ground plane, NO horizon, NO contact shadow, NO cast shadow, NO pedestal, NO environment, NO props, NO other objects.
No text, letters, labels, numbers, logos, watermark, frame, multi-view sheet, comparison panel or additional character.

VARIANT 3: the most appealing polished family-animation-feature design, proportionally BETWEEN variant 1 and variant 2: approximately 3.5 heads tall (head including hair and chin about 28-29 percent of full height). An expressive softly squared rounded face combining full cheeks with a clear cheekbone-to-jaw transition and gently projecting chin; beautifully sculpted nose and expressive brows, friendly neutral closed-mouth smile. Balanced stout torso, modest pot belly and clearly articulated limbs. Sophisticated appealing shape design, gentle natural asymmetry within facial sculpt while pose stays symmetric. Original family animation character craftsmanship.
```

### Prompt penyempurnaan

```text
Refine this render into FINAL VARIANT 3, the warm family-animation-feature version. Main correction: make the character THREE AND A HALF HEADS TALL, crown-to-chin measuring 28-29% of crown-to-sole height, shortening the torso and legs slightly and making the sculpted head a little bigger. Preserve this specific appealing friendly middle-aged Indonesian face, soft cheeks with sculpted cheekbones, jaw and chin, expressive brows, sawo matang skin, black mustache, short sculpted black hair. Keep eyes open, closed-mouth small friendly smile. Preserve blue #3d6e8f tucked long-sleeve office shirt, buttons/collar/cuffs/folds, dark trousers, brown belt and black formal shoes. Correct BOTH hands to have FIVE fingers each including one thumb, gently but clearly splayed so every individual finger has its own readable silhouette and small visible white gap; palms face inward/downward with a slight angle that reveals the separation. No overlapping/merged fingers. Preserve frontal symmetrical upright A-pose with arms 35 degrees away from vertical torso. Use a centered full body portrait 3:4 with at least 5% white margin above the hair and below both shoes, sufficient margin beyond fingertips. Plain perfectly white background, no floor, no cast/contact shadow. Highest supported native resolution, ideally 3072 x 4096 pixels if supported. Single original polished 3D cartoon character with soft materials and feature animation craftsmanship, no text/marks/props. Keep even soft studio illumination.
```

### Prompt koreksi akhir

```text
Change ONLY the relative size of the head in this character render: reduce the head's linear dimensions by about 10 percent, keep its attachment naturally at the neck and extend the neck/torso connection as necessary. The current head is slightly too large. The FINAL head from hair crown through chin must be approximately 28-29 percent of total character height, so the character is about THREE AND A HALF HEADS TALL. Preserve this exact warm family-animation mature friendly face, shaped jaw/chin/cheeks, eyes, mustache and sculpted hair. Preserve clearly separated fingers, A-pose, blue shirt, pot belly, belt, gray trousers, black formal shoes and all colors/materials. Exactly one full body straight frontal 3D cartoon character on plain white, no floor or shadows or text. Preserve portrait 3:4 and full-body whitespace, no cropping. Highest native resolution available.
```

