# Prompt akhir — Mas Bayu

Dibuat menggunakan tool imagegen bawaan. Gambar depan menjadi referensi desain untuk tiga gambar berikutnya.

Status teknis hasil asli generator: 1672 × 941 px per PNG. Latar keluaran generator mendekati hijau kroma, belum persis #00ff00. Finishing lokal untuk ukuran, warna latar, skala dan jarak bagian masih menunggu jawaban pengguna. Permintaan 3840 × 2160 dalam prompt tidak dipenuhi oleh generator; tidak ada klaim bahwa hasil asli adalah 4K.

## depan.png

```text
Use case: stylized-concept.
Create ONE production 2D cutout animation rig sprite sheet, filename depan.png. Landscape EXACT 16:9, request 3840 x 2160 pixels at highest available native quality. Opaque background is one perfectly uniform RGB(0,255,0) #00ff00 everywhere, including all empty spaces. No floor, no cast shadows, no gradient, no texture.

Original character Mas Bayu: friendly Indonesian man about 28, medium warm brown sawo matang skin (#b87c50), short black hair (#211c22) with a small upward quiff, rounded semi-chibi proportions. Clean original 2D cartoon, very simple rounded volumes, uniform thick dark #1d1720 outlines about 6px at 3840px width, including ALL detached components and round joint caps. Flat colors with just one restrained soft-edged shadow tone per material. Navy blue collared button-up short-sleeved shirt (#223f63), beige trousers (#d6c49a), brown sneakers (#82513b) with cream soles, simple unbranded laces. No imitation of any existing cartoon, channel, studio or brand.

STRICT VIEW: FRONT orthographic neutral straight-on view, bilateral left/right parts, no perspective. This is an exploded ASSET ATLAS, not an assembled person. All pieces isolated, never touching or overlapping. At least 80px of pure green between every separate piece, including the two legs and the two shoes. No hands in this sheet. No full assembled character, no miniature reference figure, no extra parts.

SCALE CONTRACT across the four sheets: the assembled character would measure about 1512px tall, 70% of this 2160px canvas. Its head including hair is about 500px high and 440px wide, about one third of assembled height. Torso about 390px high x 390px wide, pelvis 310px wide x 150px high, upper arm about 225px long x 125px wide, forearm 225px long x 100px wide, thigh about 270px long x 150px wide, calf 260px long x 125px wide, front shoe 150px tall x 145px wide. These are actual rig pieces at one common scale, not each enlarged to fill its cell.

Exactly FOURTEEN disconnected pieces. Use an orderly loose 5-column by 3-row atlas, no drawn cells or borders. Read order:
row 1: (1) head including ears, small centered nose and hair, absolutely NO eyes, eyebrows or mouth; (2) separate skin neck capsule; (3) shirt torso with collar, button placket and small buttons, absolutely NO sleeves or arms attached; (4) separate beige pelvis with dark brown belt and simple buckle, no thighs attached; (5) character right upper arm, blue short sleeve integrated with skin upper-arm segment.
row 2: (6) character left upper arm, mirrored matching blue short sleeve and skin segment; (7) character right forearm, skin capsule only, no hand; (8) character left forearm, skin capsule only, no hand; (9) right thigh, beige; (10) left thigh, beige.
row 3: (11) right calf, beige; (12) left calf, beige; (13) right brown sneaker front view; (14) left brown sneaker front view; remaining space empty green.
All long limb pieces vertical. Left and right limb pieces match length and width exactly.

CRITICAL RIG GEOMETRY: proximal and distal ends of each bone segment must be fully closed ROUNDED capsule / circular caps, never flat amputated edges, pointed edges, open edges or cross-section ellipses. Add about 15% hidden overlap extension beyond nominal joint at neck, shoulders, elbows, wrists, hips, knees and ankles. Shoulder caps on separate upper arms are circular and blue; wrist ends of forearms skin and round; thighs and calves have rounded beige ends; shoe ankle connection has a small rounded beige/skin overlap cap. Torso shoulder/neck attachment zones are rounded continuous closed shapes. Separate pelvis retains rounded overlapping hip lobes. All detached assets fully visible, roomy margins.
ABSOLUTELY NO text, labels, letters, numbers, watermarks, logos, arrows, pivot marks, frames, grids, props, eyes, eyebrows or mouths.
```

## samping.png

```text
Use case: stylized-concept.
Generate ONE new production sprite sheet samping.png. Input image is a DESIGN AND SCALE REFERENCE ONLY: the front rig sheet of original Indonesian cartoon character Mas Bayu. Do not reproduce its front-view inventory. Match exactly his face/head silhouette identity, black short quiff, warm sawo matang skin, navy blue short sleeve collared button-up shirt, beige trousers and brown cream-soled sneakers. Original friendly rounded 2D cartoon with uniform dark #1d1720 outline, flat color with ONE subtle shadow tone. No existing franchise style.

Canvas landscape 16:9, highest possible native resolution, requested 3840x2160. Background absolutely flat uniform pure RGB 0,255,0 #00ff00, no grain, gradients, lighting, shadows or textures. No text, labels, numbers, watermarks, guides, grid, pivots, full character previews or props.

Rig scale: all parts are made at the SAME scale as each other and the reference. An assembled character should be 70% canvas height, head about one third of that, therefore each head should be 23% canvas height (roughly 500px at 2160), NOT bigger. All head angles same height. Torso height 390px, upper arm 225px, forearm 225px, thigh270px, calf260px, shoe about230px long at target 3840x2160. Do not enlarge small parts to fill their cells.

Exactly THIRTEEN isolated pieces, arranged in an airy FIVE-column THREE-row atlas; no lines separating cells. Every part has at least 80px pure green clearance from every other part and full safe margins. All are detached:
ROW ONE: (1) head in strict RIGHT-FACING SIDE PROFILE, with ear and small nose silhouette, hair and quiff, but NO eyes, eyebrow, mouth or face marks; (2) head in RIGHT-FACING THREE-QUARTER view, both facial planes, small nose, ears, hair, but NO eyes, eyebrows or mouth; (3) head from BACK, hair and both ears, no face; (4) torso in RIGHT-FACING SIDE PROFILE, navy collared shirt body only, no arm or sleeve; (5) torso in RIGHT-FACING THREE-QUARTER view, navy collar and front buttons, no arms or sleeves.
ROW TWO: (6) torso from BACK, navy collared shirt only, no arms or sleeves, no front buttons; (7) detached pelvis in RIGHT-FACING SIDE PROFILE, beige pants with brown belt, no legs; (8) ONE separate upper arm segment with integrated navy short sleeve and exposed skin, side view; (9) ONE separate skin forearm capsule, side view, NO HAND; (10) ONE separate beige thigh capsule, side view.
ROW THREE: (11) ONE separate beige calf capsule, side view; (12) ONE brown sneaker in strict RIGHT-FACING SIDE PROFILE, toe points to the RIGHT; (13) one separate skin neck capsule useful for the side/three-quarter views. Other cells remain blank green.
There is ONE upper arm and ONE forearm, ONE thigh and ONE calf. Never join the arm pieces, never join the leg pieces. Do not draw hands.

Strict geometry: every connection end is fully closed, round circular/capsule ended, with about 15% extra hidden overlap length at shoulders, elbows, wrists, hips, knees, ankles, neck. No flat cut ends, exposed cut sections or holes in limbs. The separate pelvis has rounded hip cap, shoe has rounded overlapping ankle tab. Long limb parts vertical. All assets completely detached, no touch, no overlap. Consistent uniform bold outline on every part. Keep the design simple, professional and riggable.
```

## tangan.png

```text
Use case: stylized-concept.
Generate ONE new professional sprite atlas tangan.png for 2D cutout animation. Input image is only a CHARACTER COLOR/LINE DESIGN REFERENCE, the front rig sheet of Mas Bayu. Output ONLY detached hands, no heads, bodies or limbs.
Landscape EXACT 16:9, request 3840x2160 high resolution. Perfectly solid uniform opaque RGB(0,255,0) #00ff00 background, absolutely no shadow, gradient, texture, background noise, text, labels, numbers, grid, logos, props, watermark or framing.

Match the reference sawo matang skin of Indonesian man Mas Bayu, warm medium brown (#b87c50, warm light plane with a single soft darker side tone). Clean rounded original 2D cartoon. Consistent smooth dark #1d1720 outline, about 6px at target resolution, including interior thumb creases. Soft round fingertips, simplified palm pads. EVERY HAND HAS EXACTLY FOUR DIGITS TOTAL: ONE thumb plus THREE fingers. Never four fingers plus thumb, never five digits, never realistic fingernails. All hands have one short rounded capsule wrist overlap tab integrated into the same cutout silhouette, no sleeve. Every palm at the same rig scale, about 105px wide by 125px tall at the target 3840x2160 before digits; not giant hands. Full open hand with fingers about 180-210px tall, width130-160px. This matches a 500px tall head of an assembled 1512px tall semi-chibi man. Do not enlarge poses arbitrarily.

Exactly ELEVEN separate disconnected hand cutouts. All pieces fully visible, with generous pure green gaps of at least 80px between each entire hand. Arrange ordered spacious atlas in three rows, four hands in row one, three in row two, four in row three. No cell frames, no extra samples.
ROW ONE, all character RIGHT hand:
1 palm facing viewer, open with three softly extended round fingers plus thumb; thumb on viewer LEFT;
2 open hand tilted obliquely showing a little palm and side thickness, exactly four digits;
3 closed fist with tucked three fingers and thumb curled across;
4 pointing index finger extending up/right, other two fingers curled and thumb bent.
ROW TWO, all character RIGHT hand:
5 thumbs-up, one extended thumb with three curled fingers;
6 gripping a small invisible cylindrical handle: fingers curl to form a visible GREEN hollow opening through the grip, three fingers plus thumb, NO actual object, no bottle, no handle;
7 waving, palm facing viewer, thumb plus THREE fingers spread widely, exactly four digits, thumb on viewer left.
ROW THREE, all character LEFT hand, thumb mirrored to viewer RIGHT:
8 open palm facing viewer, three extended fingers plus thumb;
9 closed fist, mirror of right-hand fist;
10 index pointing up/left with other two fingers curled;
11 gripping an invisible cylindrical handle, visible pure GREEN hollow central opening, mirrored right grip.
The right/left groups use opposite thumb placement. Every wrist points down and ends in a round closed capsule cap extended 15% for animation overlap. Grip interiors must remain green empty negative space. No motion lines. All 11 assets distinct, correct readable gesture anatomy with FOUR digits each, no extra fragments.
```

## wajah.png

```text
Use case: stylized-concept.
Create ONE professional detachable facial-feature animation atlas wajah.png, NOT a page of whole faces. Input image is only CHARACTER DESIGN/SCALE reference: original friendly Indonesian cartoon man Mas Bayu. Use same warm brown skin, near-black linework #1d1720, rounded 2D cartoon style. No existing cartoon imitation.
Landscape 16:9, request maximum quality 3840x2160. Opaque perfectly uniform pure RGB(0,255,0) #00ff00 background including the spaces between the two eyes and the two eyebrows of a pair. No skin-colored face discs, heads, ears, hair, noses, necks, actual whole faces, text, labels, letters, numbers, boxes, separators, watermarks, motion lines or props.

Exactly 28 separate FEATURE GROUPS in an orderly FOUR-column SEVEN-row grid, no drawn grid or cell frames. Each eye PAIR is one matching expression group of two eyes arranged in natural face spacing; keep the pair grouped spatially, do not connect the eyes with a skin strip. Each brow PAIR is two eyebrows in natural face spacing, no bridge. Empty space between feature GROUPS at least80px; inside a pair normal natural eye separation. All groups at the same character scale and aligned to consistent invisible face center, never enlarge small mouth or brow groups to fill cells. Designed to paste onto a head about500px high x440px wide on a 3840x2160 sheet. Normal eye pair total width260px, individual eye85px wide x110px high, gap about90px. Brow pair total width260px. Mouths generally80-160px wide and20-150px high according to expression. Smooth bold consistent #1d1720 outlines about6px at target resolution. White sclera, dark round pupils with a small white highlight. Eyes cute, large, round and expressive. Flat color with a single soft shadow tone on skin lids/lips where necessary. No elaborate shading.

READ EXACT ROW INVENTORY, left to right. No extra assets, no duplicates, do not omit the last row:
ROW1 all FRONT eye pairs (without eyebrows):
1 normal fully open pair, large round white eyes with dark pupils;
2 closed pair, two simple rounded dark curved eyelid strokes;
3 shocked wide-open round white pair with tiny dark pupils;
4 sleepy half-closed pair, warm-brown upper lids covering top half of eyes.
ROW2:
5 suspicious narrow FRONT eye pair, slanted warm-brown lids and dark pupils;
6 happy FRONT eye pair, two smiling upward arch eyelid strokes;
7 sad teary FRONT eye pair, round shiny watery white eyes with pupils and small contained blue-white tear glints, no detached drops;
8 neutral FRONT eyebrow pair, two thick rounded dark curved brows.
ROW3 all FRONT eyebrow pairs:
9 raised-high surprised eyebrows, arched;
10 angry eyebrows, sloping DOWN toward center;
11 sad eyebrows, inner ends raised, outer ends sloping down;
12 asymmetric eyebrow pair, one eyebrow high arched, the other low flat.
ROW4 all standalone FRONT mouths, each a single group:
13 neutral closed mouth, short rounded dark horizontal mouth line;
14 closed smiling mouth, friendly curved smile line;
15 speech A, tall wide-open mouth with dark cavity and small lower pink tongue;
16 speech E, medium-high horizontally wide mouth, thin upper teeth and lower tongue.
ROW5 all standalone FRONT mouths:
17 speech I, horizontally stretched smile exposing a broad white row of teeth;
18 speech O, round circular open mouth, dark inner opening;
19 speech U, small puckered pursed forward lips with tiny round opening;
20 speech M/B/P, lips compressed firmly together, closed rounded brown lip contour.
ROW6 all standalone FRONT mouths:
21 very large shocked open mouth, tall oval cavity;
22 pouting downturned closed mouth;
23 wide laughing mouth, broad open smile with white upper teeth and pink lower tongue;
24 clenched gritted teeth mouth, visible white upper/lower teeth and a few simple division marks.
ROW7 angle-specific eyes, NO eyebrows:
25 RIGHT-FACING THREE-QUARTER normal eye PAIR, near eye wider and far eye smaller/narrower, spatially projected to match right-facing three-quarter head;
26 RIGHT-FACING THREE-QUARTER closed eye PAIR in matching unequal projected spacing;
27 RIGHT-FACING SIDE PROFILE SINGLE normal open eye, one eye only, near-vertical oval white sclera with pupil toward right;
28 RIGHT-FACING SIDE PROFILE SINGLE closed eye, one short curved eyelid only.
Front eyes repeat same pair size and spacing across the seven expressions. Front brows repeat the eye-pair spacing. Mouths match this same face, not huge standalone face-sized emojis. No enclosing skin shapes. Empty green everywhere around each feature.
```


### Prompt koreksi terakhir wajah.png

```text
Use case: precise-object-edit. Edit target: the provided facial-feature sheet wajah.png.
Preserve the exact 16:9 canvas, all 28 feature groups, all positions, the original rounded 2D art style, dark #1d1720 outlines, facial feature designs, all eye and eyebrow expressions, and the uniform green background.
Make ONE targeted correction only: at ROW FIVE, COLUMN THREE, the small speech U mouth currently has separate curved strokes on its left and right. Remove those two floating side strokes. The U asset must become a SINGLE connected small pursed rounded mouth cutout with a tiny dark round opening, warm-brown puckered lip rim, smooth bold outline, no disconnected pieces or accent marks. Do not add text.
Keep absolutely every other feature unchanged. No heads, no skin discs, no labels. Background must be perfectly solid uniform exact RGB 0,255,0 #00ff00. Output highest resolution landscape 16:9 PNG.
```
