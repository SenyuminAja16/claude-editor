# Prompt sampul Shorts

## short-1.png

- Metode: built-in image_gen; empat gambar lokal sebagai referensi gaya dan karakter.
- Hasil: satu sampul tanpa teks; simbol tanda seru di dalam segitiga peringatan.
- Ekspor PNG: **2160 × 3840 px**, rasio tepat **9:16**.
- Resolusi asli yang dikembalikan generator: **941 × 1672 px**. Ekspor diperbesar dengan Lanczos; pembesaran tidak menambah detail asli.
- Pemeriksaan visual: bagian atas kosong dan gelap; wajah, simbol peringatan, tombol HP dan kedua tangan berada di tengah; bagian bawah tenang.
- Acuan: ref1.jpg, ref2.jpg, ref3.jpg, ref4.jpg, tanpa menyalin komposisinya.

## Prompt generasi

```text
Use case: stylized-concept
Asset type: ONE finished YouTube Shorts cover illustration, vertical EXACT 9:16, highest available resolution, ideally 2160 x 3840 pixels. Opaque PNG.
Input images: ref1.jpg is a STYLE and warning-screen reference only; ref2.jpg is a STYLE reference only; ref3.jpg and ref4.jpg are the main CHARACTER and Blender-render STYLE references. These are original frames owned by the user. Match their distinctive simple 3D character design and materials closely; create a NEW composition, do not reproduce a reference frame. Do not reproduce any lettering from the reference images.
Primary request: A young Indonesian male viewer with a very large round head, warm medium-brown skin, short simple black hair, prominent huge white expressive eyes with black pupils, rounded button nose, thick black eyebrows, and a plain sage green shirt. Match the same character in ref3 and ref4. He is in a dark living room at night, holding an unbranded smartphone with BOTH hands just below his face. Close-up portrait. His eyes are wide with surprised curiosity, one eyebrow distinctly raised, small mouth slightly open: a readable 'huh, what is this?' reaction. His gaze is toward the phone. Show his face unobscured.
Style/medium: unmistakably smooth Blender-style 3D cartoon render, simple rounded slightly toy-like forms, large spherical head and smaller torso, simple sculpted solid black hair, soft shaded surfaces, subtle thin dark silhouette outlines matching the provided frames. No photorealism, no 2D or flat vector treatment. Strong simple silhouette, gentle ambient occlusion, soft light, clear readable expression at tiny phone-thumbnail size.
Composition/framing: EXACT vertical 9:16. Reserve the TOP 25% of the entire image as uninterrupted plain very dark navy negative space, absolutely no head, lamp, objects or text in this area. The hair starts BELOW the 25% line. Large face in the middle, approximately x=22–75%, y=27–54%. The phone and hands occupy approximately x=35–72%, y=49–69%; do not let the phone hide the facial expression. All essential features, eyes, phone warning triangle and button must stay within the central 60–70% width and ABOVE the bottom 30%. Keep the far-right 18% calm and dark for app overlay buttons. Below y=70%, only subdued sage shirt/torso fading into navy shadow, minimal detail, no important objects. Do not divide into panels. One person only.
Phone screen: the smartphone is turned obliquely TOWARD THE CAMERA, with only mild perspective foreshortening so the full front screen is easily legible, while held naturally in two rounded hands. Make the phone large and clear, not a small incidental prop. It has a BLACK display and one LARGE solid warm YELLOW triangle with rounded corners containing a simple BLACK EXCLAMATION MARK (!), occupying most of the upper half of the display. This is the single allowed punctuation symbol. Under the triangle, ONLY three thin neutral gray horizontal placeholder rules, clearly plain geometric lines, not glyphs or simulated writing. Beneath the rules is ONE empty white rounded pill button. The button has absolutely nothing inside. No phone status bar, no time, no battery icon, no signal icons, no brand, no other interface elements. The triangle is a standard upright warning triangle with an exclamation mark, never a lightning bolt.
Scene/backdrop: very simple heavily blurred dark navy living room, barely visible sofa behind him and one dim warm floor lamp in the distant left background below the reserved top area. Background secondary and quiet, no clutter.
Lighting/mood: high contrast dark navy against warm yellow-orange. Soft steady light from the phone illuminates his face and large white eyes from below; keep his brown skin recognizable and the eyes and expression bright. Gentle warm reflected light on cheeks and fingers, soft subtle cool navy edge light. No visible light beams or effects. Warning triangle is the strongest saturated accent.
Text: NONE. The image must contain no words, no letters, no digits, no title, no typography, no logos, no watermarks. Only the exclamation mark INSIDE the yellow warning triangle is permitted.
Avoid: lightning bolts, electricity, jagged symbols, flashes, strobe, flashing stripes, speed lines, radiating lines, glitch patterns, red-blue flashing lights, extra characters, recognizable cartoon or Pokémon characters, realistic photography, 2D illustration, brand marks, subtitles, reference-image text, excessive detail, oversize hands or hidden face.
```

## Prompt akhir — koreksi komposisi

Input revisi adalah hasil generasi dari prompt di atas. Prompt ini menghasilkan gambar yang dipilih untuk short-1.png.

```text
Edit this generated cover with ONE targeted composition correction. Preserve the exact character appearance, surprised expression, Blender 3D render style, colors, navy background, floor lamp, blank phone screen interface and warning exclamation triangle. Retain a vertical 9:16 portrait; render at maximum available native resolution, ideally 2160x3840.
The existing person and phone are TOO LARGE AND TOO LOW for a Shorts safe area. Uniformly SCALE DOWN THE WHOLE PERSON WITH BOTH HANDS AND PHONE together to 68% of their current size, then position that whole group within x=17% to x=78% and y=26% to y=72% of the canvas. Keep the top of the hair at y=26%; the entire large head should end near y=55%. The FULL PHONE including its EMPTY WHITE BUTTON and bottom edge MUST FIT ABOVE y=70%. The full yellow warning triangle must be near x=56%, y=55%, not near the bottom. Both hands must also fit above y=72%. The face and phone remain the clear focal group and sufficiently large. The rightmost 20% remains quiet dark negative space.
Keep the TOP 25% plain uninterrupted dark navy empty for later title placement. Extend the lower background downward: the BOTTOM 30% is quiet dark navy, with only a faint unfocused torso fade, no phone, no button, no hands, no important details. This is crucial because app UI will cover it. Lower the visual contrast of the lower background.
No words, letters, numbers, typography, logo, watermark, lightning, strobe, flashing patterns. Only the black EXCLAMATION MARK inside the large yellow warning triangle; exactly three gray geometric rules below it and an empty white pill button. Do not add anything else. Produce one image.
```

