# Prompt akhir thumbnail

Metode: imagegen bawaan menghasilkan lettering PNG transparan; lettering kemudian ditumpuk pada sumber asli dengan FFmpeg dalam RGB agar ilustrasi tetap utuh. Prompt di bawah dicatat persis seperti yang dikirim. Tidak diperlukan pengulangan generasi: semua ejaan sudah benar pada hasil pertama.

## Resolusi dan penempatan akhir

- A-teks.png: 3840 × 2160 (16:9), resolusi sumber asli. Lettering: x=2040, y=170, lebar=1640, tinggi=945 piksel.
- B-teks.png: 3840 × 2160 (16:9), sumber 1664 × 936 diperbesar dengan Lanczos. Lettering: x=90, y=190, lebar=1660, tinggi=811 piksel.
- C-teks.png: 3840 × 2160 (16:9), sumber 1664 × 936 diperbesar dengan Lanczos. Lettering: x=2210, y=200, lebar=1510, tinggi=757 piksel.
- S-teks.png: 2160 × 3840 (9:16), sumber 941 × 1672 disesuaikan ke rasio 9:16 dengan Lanczos tanpa pemotongan. Lettering: x=170, y=325, lebar=1820, tinggi=616 piksel, yaitu 8,46–24,51% tinggi gambar.

Peningkatan resolusi B/C/S memakai interpolasi, tanpa generasi ulang ilustrasi atau penambahan detail AI. Tidak ada perubahan tokoh, komposisi, atau pewarnaan. Berkas sumber tidak ditimpa. Lapisan tulisan asli disimpan di folder `lettering/`.

Pemeriksaan visual: ejaan, kapitalisasi, tanda baca, hierarki ukuran, posisi, wajah/topi, kapal, botol, dan area kanan-bawah. Pemeriksaan piksel: hasil dibandingkan dengan sumber yang sudah disesuaikan ukurannya menggunakan filter yang sama; tidak ada piksel berubah di luar kotak lapisan tulisan.

## A-teks.png

```text
Use case: compositing. Create an exceptional YouTube thumbnail typography overlay. Text style shared by a four-thumbnail Indonesian channel: very bold rounded uppercase chunky inflated cartoon 3D letters, clean broad faces, subtle bevel and dimensional extruded lower-right edges, yellow-to-orange vertical face gradient (#FFD43B at top to #FF8A2A at bottom), thick near-black (#17181C) outer outlines, soft compact drop shadow, restrained orange edge glow. Highly legible on a small phone. No logo, no watermark, no symbols or words except the exact requested text. No rectangular panel. Keep letters separated and readable; no clipping.
Input image 1 is a placement reference only. Deliver ONLY isolated lettering on genuinely transparent background; do not include ANY part of the illustration, sky, people, sea, light trails, or other background. I will composite this lettering onto the original image so every original pixel outside the lettering remains unchanged. Create a tight horizontal two-line text block, no large empty margins. Line 1 EXACTLY: "SUARA APA". Line 2 EXACTLY: "ITU?!". ITU?! is much larger, roughly 1.7 times line 1's cap height. Both lines centered, the wider line establishes a compact block approximately 1.55:1 width:height. Bold eye-catching sculpted type, nearly horizontal, slight playful upward curve allowed. Spell S-U-A-R-A space A-P-A, then I-T-U-?-!. The final placement will be the clear upper-right sky, approximately x=53–96% and y=9–48% of a 16:9 thumbnail. The left-side faces and bottom-right must remain unobstructed. Render isolated text at highest practical resolution with smooth edges and genuine alpha transparency.
```

## B-teks.png

```text
Use case: compositing. Create an exceptional YouTube thumbnail typography overlay. Text style shared by a four-thumbnail Indonesian channel: very bold rounded uppercase chunky inflated cartoon 3D letters, clean broad faces, subtle bevel and dimensional extruded lower-right edges, yellow-to-orange vertical face gradient (#FFD43B at top to #FF8A2A at bottom), thick near-black (#17181C) outer outlines, soft compact drop shadow, restrained orange edge glow. Highly legible on a small phone. No logo, no watermark, no symbols or words except the exact requested text. No rectangular panel. Keep letters separated and readable; no clipping.
Input image 1 is a placement reference only. Deliver ONLY isolated lettering on genuinely transparent background; do not include ANY part of the captain, hat, illustration, sky, eruption, sea, or other background. I will composite this lettering onto the original image so every original pixel outside the lettering remains unchanged. Create a tight horizontal two-line text block with no large empty margins. Line 1 EXACTLY: "SIANG JADI". Line 2 EXACTLY: "MALAM". MALAM is larger, roughly 1.5 times line 1's cap height. Both lines centered, compact block approximately 1.65:1 width:height. Rounded bold inflated 3D lettering; slight playful upward curve allowed. Dark extrusion may have a subtle midnight blue hue, yellow-orange faces remain unchanged. Spell S-I-A-N-G space J-A-D-I, then M-A-L-A-M. Final placement will be the empty upper-left sky, approximately x=3–45% and y=8–45% of a 16:9 thumbnail. Keep captain face and hat fully unobstructed. Highest practical resolution, smooth edges and genuine alpha transparency.
```

## C-teks.png

```text
Use case: compositing. Create an exceptional YouTube thumbnail typography overlay. Text style shared by a four-thumbnail Indonesian channel: very bold rounded uppercase chunky inflated cartoon 3D letters, clean broad faces, subtle bevel and dimensional extruded lower-right edges, yellow-to-orange vertical face gradient (#FFD43B at top to #FF8A2A at bottom), thick near-black (#17181C) outer outlines, soft compact drop shadow, restrained orange edge glow. Highly legible on a small phone. No logo, no watermark, no symbols or words except the exact requested text. No rectangular panel. Keep letters separated and readable; no clipping.
Input image 1 is a placement reference only. Deliver ONLY isolated lettering on genuinely transparent background; do not include ANY part of the illustration, volcano, smoke, sky, ship, sea or other background. I will composite this lettering onto the original image so every original pixel outside the lettering remains unchanged. Create a tight horizontal two-line text block with no large empty margins. Line 1 EXACTLY: "KELILING BUMI". Line 2 EXACTLY: "3 KALI". 3 KALI is much larger, roughly 1.8 times line 1's cap height. Both lines centered, compact block approximately 1.5:1 width:height. Bold rounded inflated 3D lettering, slight playful upward curve allowed. Spell K-E-L-I-L-I-N-G space B-U-M-I, then numeral 3 space K-A-L-I. Final placement will be clear upper-right sky, approximately x=58–97% and y=9–48% of a 16:9 thumbnail. Ship and lower-right corner remain unobstructed. Highest practical resolution, smooth edges and genuine alpha transparency.
```

## S-teks.png

```text
Use case: compositing. Create an exceptional YouTube thumbnail typography overlay. Text style shared by a four-thumbnail Indonesian channel: very bold rounded uppercase chunky inflated cartoon 3D letters, clean broad faces, subtle bevel and dimensional extruded lower-right edges, yellow-to-orange vertical face gradient (#FFD43B at top to #FF8A2A at bottom), thick near-black (#17181C) outer outlines, soft compact drop shadow, restrained orange edge glow. Highly legible on a small phone. No logo, no watermark, no symbols or words except the exact requested text. No rectangular panel. Keep letters separated and readable; no clipping.
Input image 1 is a placement reference only. Deliver ONLY isolated lettering on genuinely transparent background; do not include ANY part of the illustration, boy, face, bottle, hand, airport, sky or other background. I will composite this lettering onto the original image so every original pixel outside the lettering remains unchanged. Create a tight horizontal two-line text block with no large empty margins. Line 1 EXACTLY: "CUMA AIR?!". Line 2 EXACTLY: "kok disita?". IMPORTANT deliberate exception: second line must remain lowercase, pure white face fill with thick near-black outline and compact soft shadow. Top line uses the yellow-orange chunky rounded inflated 3D style above. CUMA AIR?! is much larger; lower line cap/x height about half top line cap height. Both lines centered; overall block approximately 2.45:1 width:height. Spell C-U-M-A space A-I-R-?-!, then lowercase k-o-k space d-i-s-i-t-a-?. Final placement will be center-top of a 9:16 portrait, within x=7–93% and y=8–25% height. Keep face and bottle fully unobstructed. Highest practical resolution, smooth edges and genuine alpha transparency.
```

