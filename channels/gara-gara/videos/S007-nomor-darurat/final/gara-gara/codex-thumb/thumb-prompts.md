# Prompt sampul S007 — short-1.png

Metode: built-in image_gen. Referensi lokal: ref1.jpg dan ref3.jpg (tokoh dan gaya), ref2.jpg (bentuk HP), ref4.jpg (telepon putar). Target: potret 9:16, resolusi native tertinggi yang tersedia. Prompt tidak ditampilkan di dalam gambar.

Hasil akhir: `short-1.png`, PNG RGB 2160 × 3840, rasio tepat 9:16. Keluaran native image_gen adalah 941 × 1672; ekspor akhir diperbesar dengan resampling Lanczos untuk memenuhi ukuran dan rasio pengiriman. Ini bukan generasi native 4K. Tidak ada teks, angka atau logo pada hasil yang dipilih.

```text
Use case: stylized-concept
Asset type: ONE finished YouTube Shorts cover illustration, vertical exact 9:16, highest available native resolution, preferably 2160 x 3840 px, opaque PNG. No text anywhere.

REFERENCE ROLES: ref1.jpg and ref3.jpg are character identity and 3D rendering style references. ref2.jpg is only the plain black smartphone shape/material reference. ref4.jpg is the vintage rotary telephone design/material reference. Create a NEW composition; do not copy any reference framing. Do NOT reproduce ANY text, numbers, lettering, status bar, UI symbols, labels or logos from the references.

STYLE: Match the supplied video frames closely: softly shaded Blender-style 3D cartoon with simple rounded and lightly faceted geometry, oversized spherical head, enormous expressive white eyes and black pupils, round protruding nose, short simple swept black hair, dark brown Indonesian skin, thick simple eyebrows, thin dark contour outlines, sage green plain T-shirt. Preserve the young adult male character's likeness from ref1/ref3. Tactile simple matte 3D surfaces, warm soft lighting. This must clearly be a rendered 3D cartoon, not a photograph or flat 2D illustration.

SCENE: Night in a living room. Extremely defocused sofa and warm dark brown/navy wall behind him, soft restrained orange lamp illumination and subtle bokeh. Simple uncluttered background. TOP 25 PERCENT OF THE ENTIRE FRAME is completely empty plain warm dark wall fading darker upward, no objects, head, lamps, pictures, bokeh dots or decorations in this reserved title area. The top of the character's hair begins just below this area.

COMPOSITION: Chest-up close-up of the one young man, centered, one dominant large subject and immediately readable curious emotion on a phone-sized thumbnail. Put the face, smartphone and vintage telephone in the central 60–70% of frame width. Keep the rightmost column quiet for app controls. Bottom 30% should be visually calm with simple dark torso/table fading into shadow; concentrate all meaningful details ABOVE that bottom zone. Face occupies the upper-middle of the active image area below the empty top. Smartphone is prominently held upright in ONE hand at left-center, slightly forward of his chest and next to his face, approximately in the middle vertical band of the frame. Its large screen faces the VIEWER almost straight-on with only a slight natural tilt, fully visible and unobstructed by fingers. The man looks sideways toward its screen with wide curious eyes, ONE eyebrow raised, and a small rounded 'o' mouth. Interested and puzzled, friendly, absolutely not frightened or panicked.

SMARTPHONE SCREEN: Plain black unbranded rectangular smartphone with a dark charcoal screen. Only a clean regular keypad grid of plain medium-gray circular discs with absolutely blank centers; beneath them ONE larger vivid glowing RED circular button, also completely blank. These are simple geometric shapes, NO symbols, NO phone receiver icon, NO numbers, NO letters, NO status bar, NO text. The red button is the highest-contrast saturated focal point in the entire scene, casting a subtle reddish reflection on his hand and nearby cheek. The screen itself is not a brilliant white rectangle.

ROTARY TELEPHONE: In the foreground on a small table at the lower-right of the ACTIVE central composition, around 62–69% of total frame height, show a smaller slightly defocused black 1930s desk telephone, with a recognizable resting black receiver and cream rotary dial, like ref4. It must appear below and to the right of the smartphone yet remain inside the central safe region rather than the far right edge. Its whole visible silhouette must be physically SMALLER than the smartphone's silhouette and clearly subordinate. All rotary finger holes and the central dial are blank with NO numerals, text, characters or labels. Soft cream dial, not glowing, lower contrast than the smartphone. The table below it is simple and dark.

LIGHTING: Warm orange room lighting, soft dimensional shadows, subtle rim separation from the dark wall, restrained red screen glow reflecting on the face. Face and eyes clearly readable; red circular button is the peak color/contrast. High thumbnail readability with a simple background.

ABSOLUTE PROHIBITIONS: NO text, letters, digits, numbers, typography, punctuation, logos, branding, application names, watermarks, captions or labels ANYWHERE, including phone keypad and rotary dial. NO fire, flames, smoke, burning buildings, victims, fear, panic, horror or scary imagery. NO extra people, floating objects, duplicate devices, collage, split screen, realistic photography or 2D art. ONE image only.
```

## Prompt penyempurnaan akhir

Input pertama: hasil generasi awal; input kedua: ref1.jpg; input ketiga: ref4.jpg. Penyempurnaan komposisi agar objek penting masuk area aman.

```text
Refine the supplied generated cover (first input) with ONE targeted change: correct the SAFE-AREA COMPOSITION. Keep the existing character identity, exact 3D cartoon rendering style, curious raised eyebrow and tiny o-mouth, warm lighting, sage shirt, plain front-facing black smartphone and its blank gray keypad circles and single bright blank red button. The other reference inputs are the original character and rotary telephone style references.

Make an exact vertical 9:16 canvas at 2160x3840 pixels if possible, maximum native resolution. Recompose all important objects as a compact central group. Keep TOP 25% totally empty dark warm wall; hair begins at 27% from top. The head and face must now sit from about 27% to 56% of frame height, centered slightly right of center but WITH CLEAR SPACE to the right edge. Face silhouette stays inside x=32% to 80%. The smartphone stays at left-center inside x=18% to 42%, y=43% to 67%, front-facing and large/readable; fingers must not cover the screen. Preserve red cheek reflection. The rotary phone must be visibly SMALLER than the smartphone, its COMPLETE silhouette fitting in x=55% to 78%, y=61% to 70%; place it on a small dark side table in front of the man's lower-right torso, not at the very bottom of the canvas. Cream blank rotary dial and black resting receiver, soft slightly out of focus. Do not enlarge it. Its highest point is below the character's chin. The bottom 30% (y=70% to 100%) must contain ONLY calm, dark, unfussy table/torso/shadows, no phone, hands, faces, circles, or meaningful detail. The rightmost 15% of the image is calm dark bokeh/wall/shadow with no important silhouette. Keep the dark top and bottom areas integrated naturally into the living room, without borders or inset panels. Do not add extra objects.

ABSOLUTELY NO TEXT, letters, digits, numbers, logos, marks, punctuation, watermarks, labels, status-bar graphics or UI icons anywhere. Every keypad circle and rotary dial hole remains blank. No fire or fearful emotion. ONE finished image.
```
