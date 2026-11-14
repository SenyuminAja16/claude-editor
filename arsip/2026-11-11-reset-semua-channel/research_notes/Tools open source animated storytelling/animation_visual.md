# Open-source tools and free assets for 2D flat storytelling shorts with occasional 3D (commercial use), November 2026

Scope: tools and asset sources that plug into the current HyperFrames pipeline (HTML/CSS/SVG + GSAP timelines, headless Chrome to MP4, Three.js supported, Python-generated SVG, silhouette characters). Target machine: Linux, RTX 3050 Ti 4 GB VRAM, 14 GB RAM. Use is monetized/commercial. Star counts were read from GitHub pages fetched on 2026-11-06.

License flags used below: **[FREE-COMM]** commercial use with no attribution; **[ATTRIB]** commercial use allowed but credit required; **[SA]** share-alike; **[NC]** non-commercial only, or paid for commercial; **[RESTRICT]** free, with notable usage restrictions.

---

## Q1. Animation frameworks: alternatives and companions to HyperFrames (Remotion, Motion Canvas, Revideo, Manim, Theatre.js, Lottie, Rive, GSAP, anime.js)

### Takeaway
GSAP, including every former "Club" plugin (MorphSVG, SplitText, DrawSVG, MotionPath), has been free for commercial use since 30 April 2025. That makes it the main upgrade inside HyperFrames: morphing, path drawing and kinetic captions come at no cost. Lottie (MIT) is the best companion for dropping in pre-made character or icon animations, and it can be scrubbed frame by frame. Remotion is free only for individuals and companies of up to 3 employees. Motion Canvas, Revideo and Manim are all MIT, but they are parallel renderers, not add-ons, and HyperFrames already does what they do. Rive runtimes are MIT, but free-tier exports carry a splash screen.

### Cited Findings
**GSAP (Webflow)**
- License name is the Standard "No Charge" GSAP License, effective April 30, 2025 (last modified May 30, 2025). The FAQ says "Commercial usage is covered under the standard license," and that all of GSAP, including plugins that used to be members-only (SplitText and MorphSVG are named), can be used commercially at no charge. — [GSAP Licensing](https://gsap.com/licensing/)
- Restrictions — [GSAP Licensing](https://gsap.com/licensing/):
  - "Prohibited Uses" need prior written consent. These are visual, no-code animation tools that compete with Webflow's animation builder.
  - No reverse engineering to build competing products, and no removing notices or branding.
  - Webflow can terminate the license for noncompliance.
  - AI-generated GSAP code is explicitly *not* a prohibited use.
- DrawSVG and MotionPath are not named in the FAQ text, but they appear in the plugin list and the license covers "related plugins." — [GSAP Licensing](https://gsap.com/licensing/)

**Remotion**
- Free License: individuals, for-profit organizations with **up to 3 employees**, non-profits, and evaluation. It covers commercial video creation. Anyone else needs a Company License (pricing at remotion.pro). You may not resell derivatives of Remotion itself. — [Remotion LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)
- "In Remotion 5.0, the license will slightly change" (a PR is linked). — [Remotion LICENSE.md](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md)

**Motion Canvas and Revideo**
- Motion Canvas: MIT, 19.7k stars. "A TypeScript library that uses generators to program animations," plus an editor with real-time preview, aimed at vector animations synced with voice-overs. — [motion-canvas GitHub](https://github.com/motion-canvas/motion-canvas)
- Revideo is an MIT fork of **Motion Canvas**. It adds headless rendering, audio support and a library-first API. Motion Canvas needs a button press in its UI to render. — [Revideo docs](https://docs.re.video/), [Revideo GitHub](https://github.com/redotvideo/revideo)
- Some 2026 third-party blogs call Revideo a fork of Remotion. The official docs and README contradict this. — [autoae.online](https://autoae.online/blog/revideo-vs-remotion-2026) vs [Revideo docs](https://docs.re.video/)
- I found no 2026-dated Revideo release. The third-party download estimate (~3K/week vs ~8K for Motion Canvas) is unverified. — [pkgpulse](https://www.pkgpulse.com/guides/remotion-vs-motion-canvas-vs-revideo-programmatic-video-2026)

**Manim Community**
- MIT (copyright 3blue1brown LLC and Manim Community Developers), 42.3k stars. Python, with `Create` and `Transform` (shape morphing) as core primitives. — [ManimCommunity/manim](https://github.com/ManimCommunity/manim)

**Theatre.js**
- `@theatre/core` is Apache-2.0. `@theatre/studio`, the editor, is **AGPL-3.0**, but the final bundle includes only core. 12.9k stars. — [theatre-js GitHub](https://github.com/theatre-js/theatre)
- Repo notice: "Theatre.js 1.0 is around the corner." Development has temporarily moved to a private repo. — [theatre-js GitHub](https://github.com/theatre-js/theatre)

**Lottie**
- lottie-web: MIT, 32.4k stars. SVG, canvas and HTML renderers. `goToAndStop(value, isFrame)` seeks to an exact frame. — [airbnb/lottie-web](https://github.com/airbnb/lottie-web)
- Maintenance signal: 791 open issues and 70 open PRs, with no activity date visible. — [airbnb/lottie-web](https://github.com/airbnb/lottie-web)

**Rive**
- Runtimes are "MIT open-source runtimes." The Editor is free ($0), but "Free exports play a Rive splash screen." Cadet ($9/seat/month) removes the splash. Enterprise ($120) is aimed at orgs with $10M+ revenue. — [Rive pricing](https://rive.app/pricing)
- The pricing page does not address commercial-use terms for the free tier. — [Rive pricing](https://rive.app/pricing)

**anime.js**
- MIT, 74.4k stars, v4 is the current major. Animates CSS, SVG, DOM attributes and JS objects. — [juliangarnier/anime](https://github.com/juliangarnier/anime)

### Inferences
- **GSAP plugins give the biggest gain for the least effort.** HyperFrames already drives GSAP timelines, so the plugins drop straight in:
  - MorphSVG: silhouette pose-to-pose morphs, map shape morphs.
  - DrawSVG: line-art reveals, route lines on maps.
  - MotionPath: characters or camels walking along a path.
  - SplitText: per-word and per-letter caption animation.
  - The "competing with Webflow" restriction does not touch rendering your own videos.
- **Lottie** is the best way to import designer-made assets, such as LottieFiles free animations and AE/Bodymovin exports. Wrap `goToAndStop(frame, true)` in a GSAP `onUpdate`, or use a HyperFrames frame hook, so frames stay deterministic.
- **Rive** is the only option here with real bone rigging and state machines. The free-tier splash screen would show up in rendered video. Budget $9/month (Cadet), or treat Rive as optional.
- **Remotion** is only worth considering if the operation stays at 3 people or fewer. It adds nothing HyperFrames lacks for this use case.
- **Manim** is a separate Python renderer, good for diagram or math "explainer" inserts rendered as clips and then composited. It is not an in-browser companion.
- **Theatre.js core** (Apache) could give a keyframe-editing UI for Three.js camera moves, such as globe fly-ins. The studio is AGPL, but it is dev-time only.
- **anime.js** duplicates GSAP. The only reason to adopt it would be to avoid Webflow's license terms.

### Gaps
- anime.js v4 SVG utilities (`morphTo`, `createDrawable`, `createMotionPath`) were not confirmed on the fetched page. They are known from v4 docs, but were not verified this session.
- dotLottie (dotlottie-web) license and status were not fetched. My prior knowledge says MIT (LottieFiles), but this is unverified.
- Remotion Company License price and the exact 5.0 license change were not retrieved.
- I found no source on HyperFrames-specific Lottie or Rive integration. Frame-accurate seeking has to be tested.

---

## Q2. 3D: globes, geo data, free 3D models, Blender pipeline

### Takeaway
For "globe zooms into a country":
- **globe.gl** (MIT) handles the globe in Three.js and has a built-in timed camera move, `pointOfView({lat,lng,altitude}, ms)`.
- **world-atlas** TopoJSON (ISC) supplies the country shapes, built on **Natural Earth** (public domain, no attribution).

For 3D models:
- **Poly Haven**, **Kenney** and **Quaternius** are CC0.
- **NIH 3D** and **Sketchfab** licenses vary per model and must be checked one by one.

**blender-mcp** (MIT, 33.5k stars) can drive Blender for prerendered shots.

### Cited Findings
- **globe.gl:** MIT, 3.2k stars, a "convenience wrapper around the three-globe plugin." — [globe.gl GitHub](https://github.com/vasturiano/globe.gl)
  - Polygons layer (extruded country shapes) and arcs layer.
  - `pointOfView({lat,lng,altitude}, ms)` gives animated camera transitions.
  - `scene()`, `camera()` and `renderer()` expose the Three.js internals.
- **world-atlas:** ISC, 1.2k stars. Natural Earth v4.1.0 as TopoJSON. — [topojson/world-atlas](https://github.com/topojson/world-atlas)
  - `countries` and `land` files at 110m, 50m and 10m.
  - Country `id` is the ISO 3166-1 numeric code (for example, "528" = Netherlands).
- **Natural Earth:** "All versions of Natural Earth raster + vector map data … are in the public domain." — [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/)
  - Commercial use is permitted, no permission is needed, and attribution is optional ("Made with Natural Earth").
  - Some third-party layers (Washington Post, JRC rivers, XNR roads, IMA time zones) are licensed "for the sole purpose of creating a world base map."
- **Poly Haven:** HDRIs, textures and models are CC0. Any purpose, commercial included. No attribution. Redistribution allowed. — [Poly Haven license](https://polyhaven.com/license)
  - Logos, renders and site text are excluded, and scraping requires permission.
- **Kenney:** "all game assets on the asset pages are public domain licensed (CC0)." Commercial use is OK and credit is optional, but don't use the Kenney logo. — [Kenney support](https://kenney.nl/support)
- **Quaternius:** packs are described as CC0. The LowPoly Bundle has 250+ models under CC0. — [itch.io bundle](https://quaternius.itch.io/quaternius-lowpoly-bundle), [GameFromScratch](https://gamefromscratch.com/quaternius-free-3d-assets/)
  - The quaternius.com homepage itself did not show license text when fetched. — [quaternius.com](https://quaternius.com/)
  - Packs include animated men/women, animals, fish, dinosaurs, robots, environments, buildings and spaceships. No planets were listed. — [quaternius.com](https://quaternius.com/)
- **NIH 3D:** "many entries … fall under public domain or Creative Commons licenses (e.g., CC-BY), others may have more restrictive terms." Users must check each file's license. Contributors pick the license. — [NIH 3D terms](https://3d.nih.gov/terms)
- **Sketchfab:** the /licenses page covers only paid Standard and Editorial licenses. — [Sketchfab licenses](https://sketchfab.com/licenses)
  - Editorial prohibits commercial/promotional use.
  - The Standard license requires credit in audiovisual productions "where technically feasible."
- **blender-mcp:** MIT, 33.5k stars. — [ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp)
  - Integrates Poly Haven (~2,400 CC0 assets, no API key), Sketchfab (API key), Hyper3D Rodin and Hunyuan3D (cloud APIs).
  - Caveats: the socket server has no authentication, `execute_blender_code` runs arbitrary Python, and telemetry is on by default (`DISABLE_TELEMETRY=true` turns it off).

### Inferences
- **Recommended globe shot:**
  - globe.gl in a HyperFrames composition, with flat-colored world-atlas 110m polygons and no photo texture, to keep the flat look.
  - GSAP tweens a proxy `{lat,lng,alt}` object and calls `pointOfView(proxy, 0)` on each frame. This keeps the move deterministic for headless capture, instead of relying on globe.gl's internal transition timer.
  - Cross-fade to a d3-geo-projected SVG of the target country (same world-atlas data) for the "landed" 2D scene. This links the 3D and 2D worlds cleanly.
- **Planets:** a Three.js sphere with a toon or flat material plus a CC0 Poly Haven texture, or a procedural gradient. Kenney and Quaternius are low-poly game assets and fit a flat style well.
- **Organs:** use NIH 3D models only after per-model license checks, and prefer CC0 or public-domain entries. CC-BY entries need an on-screen or description credit.
- **Blender prerender** is feasible on a 3050 Ti using Eevee or Workbench at 1080×1920 for short shots. Render to a PNG sequence or WebM with alpha and composite in HyperFrames. blender-mcp lets Claude script the scenes, but keep the socket bound to localhost.

### Gaps
- three-globe, d3-geo and react-globe.gl licenses were not fetched this session. Prior knowledge: three-globe MIT, d3-geo ISC. Unverified.
- I did not retrieve the list of Sketchfab's free CC license options. They historically include CC BY, CC BY-SA, CC BY-ND, CC BY-NC variants and CC0, so NC models must be filtered out. Unverified this session.
- NIH 3D anatomy models' typical licenses (how many are CC0 vs CC-BY vs NC) could not be quantified.
- Natural Earth uses a de facto boundary policy. Disputed borders (e.g., Kashmir, Palestine/Israel, Western Sahara) may matter to the audience, and the terms page does not discuss them.

---

## Q3. 2D character and illustration assets, icons, emoji, SVG rigging, lip sync

### Takeaway
- **Free for commercial use, no credit:** Open Peeps and Humaaans (both CC0), Blush (custom license, no attribution required), unDraw (custom license, no attribution, but bans automated scraping and AI training), and Kenney 2D (CC0).
- **Credit required:** Storyset (credit or a Flaticon Premium subscription), game-icons.net (CC BY 3.0), Twemoji graphics (CC BY 4.0).
- **Share-alike:** OpenMoji (CC BY-SA 4.0).
- **Lip sync:** Rhubarb Lip Sync is MIT. Its PocketSphinx recognizer is English-only, and a less precise phonetic mode handles other languages.

### Cited Findings
- **Open Peeps:** "Free for commercial and personal use under CC0 License." Mix-and-match vector building blocks (arms, legs, emotions, clothing, hair, poses), "over 584,688 possible combinations." — [openpeeps.com](https://www.openpeeps.com/)
- **Humaaans:** CC0, "Free for commercial or personal use," made by Pablo Stanley. — [humaaans.com](https://www.humaaans.com/)
- **Blush:** "All Illustrations published on Blush can be used for free," commercially or not, with no attribution needed. — [Blush license](https://blush.design/license)
  - Allowed: modification and combination.
  - Not allowed: resale or redistribution, merch based mainly on the illustration, compiling a competing service, claiming ownership.
  - Video is not specifically mentioned. The license covers End Products across media.
- **unDraw:** free for personal and commercial use, with no permission or credit needed. — [unDraw license](https://undraw.co/license)
  - No compiling into a competing service, and no redistribution in packs.
  - **Automated linking, embedding, scraping or downloading requires consent.**
  - **Use for AI/ML training is prohibited.**
- **Storyset (Freepik):** free use requires credit to the Company/Website. Without credit you need a Flaticon Premium subscription. — [Storyset terms](https://storyset.com/terms)
  - No resale, no stock/database inclusion, and no political-endorsement or defamatory use.
  - Editorial-marked content can't be used commercially.
- **game-icons.net:** CC BY 3.0. Credit the authors, e.g. "Icons made by {author}. Available on https://game-icons.net". — [game-icons.net about](https://game-icons.net/about.html) (cert expired at fetch time; confirmed via search snippet), [Iconify game-icons](https://icon-sets.iconify.design/game-icons/)
- **OpenMoji:** graphics are CC BY-SA 4.0 and helper code is LGPL-3.0. Credit requested in the README, About section or footer. 4.6k stars. — [hfg-gmuend/openmoji](https://github.com/hfg-gmuend/openmoji)
- **Twemoji (jdecked fork):** graphics CC-BY 4.0, code MIT, v17.0 (Unicode 17). A mention in the README, About or footer is accepted as attribution. 1.9k stars. — [jdecked/twemoji](https://github.com/jdecked/twemoji)
- **Kenney:** all assets (2D included) are CC0. — [Kenney support](https://kenney.nl/support)
- **Rhubarb Lip Sync:** MIT, 2.7k stars. — [LICENSE](https://raw.githubusercontent.com/DanielSWolf/rhubarb-lip-sync/master/LICENSE.md), [rhubarb-lip-sync GitHub](https://github.com/DanielSWolf/rhubarb-lip-sync)
  - Six basic mouth shapes (A–F) plus optional G, H and X (idle).
  - Outputs TSV, XML, JSON and dat.
  - The PocketSphinx recognizer "only recognizes English dialog." A language-independent phonetic recognizer exists for non-English audio, but it is less precise.

### Inferences
- **Top pick for silhouette and flat characters: Open Peeps and Humaaans (CC0, SVG, modular).**
  - Parts are separate vector groups, so the Python SVG generator can assemble characters and GSAP can rotate limb groups around joint `transform-origin`s. That is a simple "bone rig" in plain SVG/GSAP, with no extra library.
  - Pablo Stanley's style is modern Western/office. For Islamic-history content, recolor or redraw clothing (thobes, turbans) on the same skeleton.
- **unDraw's anti-automation clause** means the pipeline should not scrape unDraw programmatically. Download manually.
- **Lip sync is likely rarely needed** for faceless shorts. If a narrator or mouth shape is wanted:
  - Run Rhubarb on the TTS WAV, then map its JSON cues to SVG mouth-shape swaps on the GSAP timeline.
  - For Indonesian or Arabic narration, use `--recognizer phonetic`, or supply the known script text via `--dialogFile` to improve accuracy.
- **Icons and emoji:** prefer CC0, MIT or ISC sets (Lucide, Tabler, Phosphor, Noto Emoji) to avoid credit bookkeeping. Use Twemoji or game-icons only with a standard credit line in the video description. OpenMoji's ShareAlike may arguably reach derived graphics, so avoid it for monetized content unless the description carries the credit.

### Gaps
- Lucide (ISC), Tabler (MIT), Phosphor (MIT) and Noto Emoji (OFL-1.1 font / Apache-2.0 images) licenses were not fetched this session. They come from prior knowledge and should be verified.
- The IconScout free-asset license was not checked. My understanding is that free items need attribution, but this is unverified.
- I found no maintained, dedicated open-source "SVG bone rig" library in this session. The GSAP nested-group approach above is an inference, not a cited product.
- Whether Blush's free tier still exists as a distinct plan with limits (e.g., export resolution) was not stated on the license page.

---

## Q4. Local AI image generation (4 GB VRAM), vectorization to SVG, background removal

### Takeaway
- **FLUX.1-schnell** is Apache-2.0 (commercial use allowed). At 12B parameters, it fits a 4 GB card only with GGUF quantization (Q2–Q4), a quantized T5 encoder and heavy offloading, and it is slow. No source confirms a working 4 GB setup.
- **SD1.5 or SDXL-class models with flat-illustration LoRAs** are the more practical local option.
- **Vectorization:** vtracer (MIT, color, Python bindings) is the best fit for converting generated art to SVG. StarVector (Apache-2.0) is too heavy for this GPU.
- **Background removal:** rembg is MIT, but each model has its own license. BiRefNet code is MIT. **BRIA RMBG-2.0, rembg's default model, is non-commercial / paid.**

### Cited Findings
- **FLUX.1-schnell:** Apache-2.0, "can be used for personal, scientific, and commercial purposes." 12B-parameter rectified-flow transformer, 1–4 steps. — [HF FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
- **city96 FLUX.1-schnell GGUF:** quantizations from Q2_K to F16, for the ComfyUI-GGUF node (files go in models/unet). — [HF city96/FLUX.1-schnell-gguf](https://huggingface.co/city96/FLUX.1-schnell-gguf)
- Low-VRAM reports:
  - "With the Q2 and Q3 models, GPUs with as little as 6GB of VRAM can run Flux." — [promptus.ai](https://www.promptus.ai/blog/how-to-use-flux-guf-files-comfyui-guide)
  - T5 GGUF Q3–Q5 adds ~2–4 GB. `--novram` works for cards under 4 GB but is much slower. — [eastondev (DE, 2026-07)](https://eastondev.com/blog/de/posts/ai/20260721-comfyui-low-vram-acceleration/)
  - No source tested schnell on a 4 GB card.
- **vtracer:** MIT, 7.5k stars. Handles color images, unlike Potrace. Uses a linear pipeline rather than Potrace's optimal-polygon search. Python (`pip install vtracer`), Rust and WASM. Latest is 1.0.0-alpha.4. — [visioncortex/vtracer](https://github.com/visioncortex/vtracer)
- **StarVector:** Apache-2.0, 4.6k stars. 1B and 8B checkpoints. No VRAM figures given (training examples use multi-GPU setups). — [joanrod/star-vector](https://github.com/joanrod/star-vector)
- **rembg:** MIT, 25.4k stars. CUDA via `rembg[gpu]`. — [danielgatis/rembg](https://github.com/danielgatis/rembg)
  - "Model weights carry their own licenses, independent of rembg's MIT license."
  - The default `bria-rmbg` (RMBG-2.0) "requires a paid agreement for commercial use."
  - Other models: u2net family, isnet-general-use, **isnet-anime**, sam, and the birefnet variants (general, lite, portrait, dis, hrsod, massive).
- **BiRefNet:** code MIT, 4.4k stars. Its README says RMBG-2.0 (trained with BiRefNet) has weights "for only non-commercial use." The README does not state the BiRefNet weight license separately. — [ZhengPeng7/BiRefNet](https://github.com/ZhengPeng7/BiRefNet)

### Inferences
- **Practical local stack on 4 GB:**
  - Generation: ComfyUI with `--lowvram`, running an SD1.5-based flat or vector-illustration checkpoint plus a style LoRA at 512–768 px, then upscaling. Alternatively, FLUX-schnell Q3/Q4 GGUF with T5 Q3, accepting slow renders.
  - Cleanup: rembg with `birefnet-general-lite` or `isnet-general-use`, set explicitly. **Never rely on the bria default for monetized output.**
  - Vectorization: vtracer in color mode with few colors, giving clean SVG that slots into the Python SVG generator and can be animated with GSAP.
- Flat, few-color prompts (e.g., "flat vector illustration, limited palette, no gradients") vectorize much more cleanly with vtracer than painterly outputs do.
- Style consistency across a series comes mainly from a fixed LoRA, seed and palette, plus post-vectorization palette remapping in Python (snap SVG fills to a brand palette).
- Potrace is a fallback for monochrome silhouettes, which suits the existing silhouette characters. Its GPL license applies to the program, not to output SVGs.

### Gaps
- SDXL (CreativeML Open RAIL++-M) and SD1.5 (CreativeML OpenRAIL-M) license terms were not fetched this session. Both permit commercial use with use-based restrictions, per prior knowledge (unverified here).
- Individual flat-illustration LoRAs on Civitai/HF each have their own license. Many have no-commercial or no-sell flags. These were not surveyed.
- No benchmark found for SDXL vs SD1.5 speed on a 3050 Ti 4 GB.
- The BiRefNet weight license is not stated explicitly. The code is MIT, and weights are commonly treated as MIT, but this was not verified.
- The potrace license (GPL-2.0) is from prior knowledge, not fetched.

---

## Q5. OFL fonts for Indonesian/English captions and Arabic

### Takeaway
Plus Jakarta Sans is confirmed OFL-1.1. It was designed by Indonesian designer Gumpita Rahayu (Tokotype), originally for Jakarta's city branding. It is a natural fit for Indonesian-audience captions. Poppins, Inter, Amiri and Noto Naskh Arabic are widely known OFL fonts, but they were not re-verified in this session.

### Cited Findings
- **Plus Jakarta Sans:** SIL Open Font License 1.1. Designed by Gumpita Rahayu (Tokotype) and commissioned in 2020 by 6616 Studio for the Jakarta Provincial Government's city branding. 1.1k stars. — [tokotype/PlusJakartaSans](https://github.com/tokotype/PlusJakartaSans)

### Inferences
- **Suggested pairing:**
  - Plus Jakarta Sans (bold) for ID/EN kinetic captions, animated with SplitText.
  - Amiri (classical Naskh, Quranic-style) for Arabic verses.
  - Noto Naskh Arabic for UI-like Arabic labels.
  - All can be self-hosted as WOFF2 inside the HyperFrames composition so the headless render does not depend on the network.
- OFL allows embedding in videos and commercial use. The main OFL restriction is that the font may not be sold by itself.

### Gaps
- Poppins, Inter, Amiri and Noto Naskh Arabic licenses (all believed OFL-1.1) were not fetched this session.
- Arabic shaping and diacritics (harakat) rendering in headless Chrome with Amiri was not tested or sourced.

---

## Q6. Map and flag data

### Takeaway
- **flag-icons:** MIT, 12.5k stars. SVG flags in 4:3 and 1:1, by ISO alpha-2 code.
- **world-atlas:** ISC, based on Natural Earth (public domain).

Together they cover country shapes and flags with no attribution burden.

### Cited Findings
- **flag-icons:** MIT, 12.5k stars, "a curated collection of all country flags in SVG." — [lipis/flag-icons](https://github.com/lipis/flag-icons)
  - 4:3 by default, square via the `fis` class.
  - Use `fi fi-xx` (ISO 3166-1 alpha-2) CSS classes, npm `flag-icons`, or a Sass build limited to selected countries.
- **world-atlas:** ISO numeric `id`, 110m/50m/10m scales. — [topojson/world-atlas](https://github.com/topojson/world-atlas)
- **Natural Earth:** public domain, attribution optional. — [Natural Earth terms](https://www.naturalearthdata.com/about/terms-of-use/)

### Inferences
- world-atlas uses ISO **numeric** codes and flag-icons uses ISO **alpha-2**. The pipeline needs a small numeric to alpha-2 lookup table, e.g. ISO 3166 tables or the `i18n-iso-countries` npm package (not verified this session).
- Read the raw SVG files from `node_modules/flag-icons/flags/4x3/xx.svg` and inline them, rather than using CSS backgrounds, so GSAP can animate them (wave, mask reveal).

### Gaps
- No flag-count figure was given on the repo page.
- Country-shape detail for small states at 110m is coarse. Zoom-ins need the 10m or 50m files, which are larger (file sizes not retrieved).

---

## Q7. Ranked shortlist: what to adopt first

### Takeaway
Ranked by impact on visual quality and speed for this specific HyperFrames pipeline, with license status. These are inferences built on the cited findings above.

### Cited Findings
(The license facts are cited in Q1–Q6. This section only ranks them.)
1. **GSAP bonus plugins (MorphSVG, DrawSVG, MotionPath, SplitText): free for commercial use, Webflow "No Charge" license.**
   - Restriction: no Webflow-competing visual builder. — [GSAP Licensing](https://gsap.com/licensing/)
   - Instant upgrade: morph, path draw, kinetic captions.
2. **globe.gl/three-globe (MIT) + world-atlas (ISC) + Natural Earth (PD).**
   - 3D globe to country zoom with camera API. — [globe.gl](https://github.com/vasturiano/globe.gl), [world-atlas](https://github.com/topojson/world-atlas), [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/)
3. **Open Peeps / Humaaans (CC0): modular SVG characters to rig with GSAP.** — [Open Peeps](https://www.openpeeps.com/), [Humaaans](https://www.humaaans.com/)
4. **lottie-web (MIT): frame-seekable import of pre-made animations.** — [lottie-web](https://github.com/airbnb/lottie-web)
5. **vtracer (MIT) + rembg with a commercial-safe model (MIT code; avoid the bria default) + ComfyUI with a FLUX-schnell GGUF (Apache-2.0) or SD1.5 LoRA:** a local prop and background factory. — [vtracer](https://github.com/visioncortex/vtracer), [rembg](https://github.com/danielgatis/rembg), [FLUX.1-schnell](https://huggingface.co/black-forest-labs/FLUX.1-schnell)
6. **flag-icons (MIT).** — [flag-icons](https://github.com/lipis/flag-icons)
7. **Plus Jakarta Sans (OFL)** plus Arabic OFL fonts. — [PlusJakartaSans](https://github.com/tokotype/PlusJakartaSans)
8. **CC0 3D: Poly Haven, Kenney, Quaternius**, plus **blender-mcp (MIT)** for prerendered hero 3D shots. — [Poly Haven](https://polyhaven.com/license), [Kenney](https://kenney.nl/support), [blender-mcp](https://github.com/ahujasid/blender-mcp)
9. **Rhubarb Lip Sync (MIT):** only if mouths are added. English-only by default. — [Rhubarb](https://github.com/DanielSWolf/rhubarb-lip-sync)
10. **Theatre.js core (Apache-2.0; studio AGPL):** optional keyframe UI for Three.js camera moves. — [Theatre.js](https://github.com/theatre-js/theatre)
11. **Rive (MIT runtimes, but splash on free exports):** only if real bone rigs are needed; paid Cadet is $9/seat/month. — [Rive pricing](https://rive.app/pricing)
12. **Attribution-required sources, used sparingly with a credit line:** Storyset, game-icons.net (CC BY 3.0), Twemoji (CC BY 4.0). Avoid OpenMoji (CC BY-SA) and NC Sketchfab/NIH models. — [Storyset](https://storyset.com/terms), [game-icons](https://icon-sets.iconify.design/game-icons/), [Twemoji](https://github.com/jdecked/twemoji), [OpenMoji](https://github.com/hfg-gmuend/openmoji)
13. **Not recommended as add-ons** (parallel renderers that duplicate HyperFrames):
    - Remotion: 3-employee limit.
    - Motion Canvas / Revideo (MIT).
    - Manim (MIT): only for separately rendered explainer inserts.
    - Sources: [Remotion](https://github.com/remotion-dev/remotion/blob/main/LICENSE.md), [Revideo](https://docs.re.video/), [Manim](https://github.com/ManimCommunity/manim)

### Inferences
- Items 1–4 need no new infrastructure: they are npm packages or SVG files loaded into existing HyperFrames compositions. They should come first.
- Item 5 adds a GPU/Python toolchain. The 4 GB VRAM limit makes it slow but feasible. Its main risks are the bria-rmbg default model license and LoRA licenses.
- **License bookkeeping:**
  - Keep a `CREDITS.txt` per video listing any CC-BY assets (Twemoji, game-icons, CC-BY NIH or Sketchfab models, Storyset).
  - Paste it into the YouTube/TikTok description.

### Gaps
- No hands-on performance testing was done (e.g., globe.gl frame-capture speed in HyperFrames headless Chrome, or ComfyUI generation times on a 3050 Ti).
- The ranking is a judgment call based on fit with the existing pipeline, not on measured outcomes.
