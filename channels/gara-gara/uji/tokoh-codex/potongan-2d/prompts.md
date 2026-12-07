# Prompt aset Pak Darto

Metode: tool bawaan imagegen. Acuan identitas: acuan-tokoh-lama.png.

Status hasil: utuh.png 1086 × 1448 piksel; potongan.png 1672 × 941 piksel. Ini resolusi asli keluaran tool, tanpa upscale. Latar hasil generatif masih memiliki variasi hijau dan belum seragam #00ff00. Kesamaan skala dan gambar antarbagiannya belum identik secara piksel; hasil ini masih draf untuk syarat teknis ketat tersebut. Perapihan dengan skrip ditanyakan kepada pengguna dan belum dijalankan.

## utuh.png — prompt akhir penyusunan dari lembar potongan

undefined

## utuh.png — prompt awal pembentukan identitas 2D

Use case: illustration-story.
Asset type: production-ready 2D cutout puppet character master, one full-body front view, portrait canvas 3:4, highest available native resolution, preferably 1536 x 2048 pixels.
Input image: the supplied old 3D character is an IDENTITY REFERENCE ONLY. Translate its round friendly face, thick black mustache, short tidy hair and slightly pudgy build into a genuinely hand-drawn 2D cartoon. Do not reproduce its 3D rendering, scene, pose or lighting.

Subject: Pak Darto, an ordinary Indonesian office worker, male about 45 years old, warm medium-brown sawo matang skin, slightly chubby cheeks, round broad face, large expressive eyes, short neatly side-parted black hair, thick black rounded mustache, rounded nose, slightly potbellied. Friendly, subtly funny, gentle closed-mouth neutral-friendly expression. Head including hair about one third of total standing height. Short visible neck. Long-sleeved tucked-in button-up office shirt, base blue EXACT #3d6e8f, simple collar and central button placket, no tie, no pen, no badges. Dark brown belt with simple buckle, dark charcoal gray dress trousers, black leather office shoes.

Pose: perfectly straight front orthographic view, symmetrical shoulders and hips, standing upright; both arms straight down but angled gently away from the torso, with clear green gaps between hands/arms and torso; elbows almost straight, relaxed open hands with readable fingers. Feet slightly apart, both shoes facing straight forward. Entire character from top of hair through bottom of shoes fully visible with comfortable green margins. Center him on the page. If 1536x2048, the full character should be about 1800 pixels high and the head about 600 pixels high. No perspective or three-quarter view.

Style: polished high-quality 2D cartoon illustration for digital shadow-puppet/cutout animation. Crisp clean dark brown-black outlines with consistent line weight; flat solid local colors and only two restrained soft-edged shadow tones on the character; very subtle paper texture INSIDE the character only. Attractive expressive face, simple animation-friendly forms, rounded joints. No painterly realism and no 3D volume rendering. No affiliation with any existing film, studio or brand style.

Background: perfectly uniform opaque chroma green, EXACT RGB(0,255,0), hexadecimal #00ff00, right to every canvas edge and in every gap. No background texture, no gradient, no cast shadow, no floor, no ground line, no ambient glow, no vignette. Shadows may appear ONLY inside the character silhouette.
No text, letters, labels, numbers, logo, watermark, frame, additional objects or character. Deliver ONE image only.

## potongan.png — prompt awal lembar potongan

Use case: identity-preserve.
Asset type: FINAL 2D CUTOUT PUPPET PARTS SHEET for Blender skeletal animation, one landscape 16:9 image, at the highest native resolution possible, target 3840 x 2160 pixels.
Reference image: the attached generated full-body 2D Pak Darto is the STRICT MASTER. Derive a disassembled puppet of this EXACT SAME character. Preserve his exact face/head silhouette, short side-parted black hair, ears, round nose, thick black mustache, warm brown skin, cheek patches, shirt #3d6e8f, collar, buttons, dark brown belt and buckle, charcoal trousers, black shoes, crisp dark outlines and restrained 2-tone shading, subtle paper texture only inside illustrated parts. Every part must be the same absolute relative scale as in the master, never miniatures. Same drawing, not a redesign. Left and right mean the CHARACTER'S anatomical left and right.

Background: entirely perfectly FLAT SOLID UNIFORM PURE CHROMA GREEN HEX #00ff00, RGB 0 255 0. Fill the entire background and every gap with this exact single color. No texture or shading in the green, no gradients, no cast shadows, no floor, no glow.

All detached pieces are fully front-facing, upright. Generous pure-green gutters around every separate piece, no touching or overlap. No assembled character. Arrange neatly on a spacious production layout. Broad head and torso at left, arms in middle, legs to their right, facial replacements in rightmost columns. Keep the head's neutral eye patches dimensionally fitting the head at 1:1.

Required body pieces, EXACTLY TEN:
1. ONE complete head with short neck, INCLUDING original hair, ears, round nose, black mustache, cheeks. CRITICAL: REMOVE BOTH EYES, BOTH EYEBROWS AND ENTIRE MOUTH, replace their areas with uninterrupted matching skin. No sockets, no eyelids, no eye lines, no mouth line. Hair, nose and mustache remain attached. Neutral blank skin areas ready for overlays.
2. ONE torso comprising blue collar shirt, belly, belt and ONLY a short trouser pelvis/hip section. NO arms, NO hands, NO thighs or legs attached. Rounded shoulder sockets and two rounded dark-gray hip attachment stubs.
3-4. TWO separate upper arms, left and right, blue shirtsleeves only, rounded closed capsule ends at BOTH shoulder and elbow for overlapping bones. Upper arms have NO hands or cuffs.
5-6. TWO separate forearms each WITH its sleeve cuff and relaxed OPEN hand attached, one left, one right. Rounded blue upper elbow joint. Retain original hand design and proportions. Do not add disconnected hands.
7-8. TWO separate charcoal dress-trouser THIGHS, left and right, rounded overlapping shapes at hip and knee ends. No shoes on thighs.
9-10. TWO separate charcoal LOWER LEGS each with black office shoe attached, left and right, rounded top at knee. Both shoes face straight forward.

Required FACIAL OVERLAYS, to be cut from pure green, with no face/head/skin tiles and no circles/frames/boxes behind them:
FOUR eye-and-eyebrow expression SETS, each containing exactly TWO matching eyes plus TWO eyebrows, at the same 1:1 size and spacing to fit the blank master head:
- neutral friendly: original large open eyes and original relaxed eyebrows;
- surprised: wide round eyes, both eyebrows raised high;
- worried: brows slope UP towards the center, anxious open eyes;
- smiling: closed happy upward-arching eye curves with relaxed eyebrows.
FOUR standalone mouth shapes only, same size scale and intended to go BELOW the retained mustache, with NO extra mustaches:
- neutral closed mouth, a simple small closed line;
- surprised open O, dark interior;
- broad happy smiling mouth;
- worried frowning downturned mouth.
The facial overlays must each be separate from every other overlay and all body pieces. Pair each mouth spatially with the corresponding eye set in four roomy rows, with a green gap BETWEEN eye set and mouth. No chin, nose, forehead, cheeks or skin patch behind these overlays.

Technical quality: large head about one third of assembled body height; identical absolute proportions and stroke widths across all pieces and master. Cutout-ready rounded overlapping joints without holes. 2D cartoon drawing, flat local colors, just 2 shadow tones, no 3D render, no perspective. No text, letters, labels, numbers, panel borders, logos, watermarks or additional objects anywhere. Deliver ONE image only.

## potongan.png — koreksi proporsi dan mulut netral

Use case: precise-object-edit.
Edit the provided 2D puppet parts sheet, preserving the exact Pak Darto drawing style, head, clothes, colors, facial identity, dark outlines, 2-tone shading, and paper texture. The second reference is the full-body master to match proportions.
CRITICAL CORRECTION: the detached arms and legs on the sheet are currently far too long for this character. Shorten and slim the limb pieces to match the full-body master's short, chubby big-headed proportions. Keep head and torso as they are. Relative to a HEAD height of 400 pixels: torso from collar to bottom of pelvis should be about 360 pixels; each upper arm should be about 175 pixels high by 95 pixels wide; each forearm plus hand should be about 230 pixels high by 105 pixels wide; each thigh should be about 175 pixels high by 100 pixels wide; each lower leg WITH its shoe should be about 220 pixels high by 130 pixels wide. Rounded overlap caps at all shoulder/elbow/hip/knee ends. Reassembled standing figure should have the head about ONE THIRD of total height. Do not make lanky long-legged proportions. Retain original shoes' shape and original hands, with relaxed open fingers.
Keep EXACTLY 10 detached body pieces: blank head with hair/ears/nose/mustache/short neck but NO eyes/eyebrows/mouth; armless legless torso with belt and short trouser pelvis; two upper arms; two forearms each with cuff and hand; two thighs; two lower legs each with shoe.
Keep FOUR standalone eye-and-eyebrow sets, each a complete pair, at the head's matching scale: neutral, wide surprised eyes and raised brows, worried with inner brow ends raised, closed smiling eye curves.
Keep FOUR standalone mouths at matching scale: replace the first small open smile with a CLOSED NEUTRAL MOUTH LINE, then open O, broad smile, downturned worried frown. All overlays on green without skin patches and without extra mustaches.
Use the extra room freed by shortening limbs for generous green gaps. No touching or overlapping pieces. All face forward. All parts fully visible. Exactly flat solid uniform chroma green background, EXACT RGB 0 255 0, #00ff00, no grain/no variation on background. Texture only inside parts. Landscape 16:9, highest possible native resolution. No text, labels, numbers, borders, shadows, floor or watermark.

