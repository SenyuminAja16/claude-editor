# Producing 2D styles in SVG/GSAP for ID and EN treatments of one script (HyperFrames)

Scope: which 2D illustration and motion styles a one-person studio can build cheaply with HTML/SVG/CSS + GSAP, rendered frame by frame by HyperFrames in headless Chromium, using free commercial-use assets, so that one script gets two clearly different looks (ID and EN).

Local context checked: `library/characters/` already holds `humaaans/` and `open-peeps/`. `library/kenney/` holds board-game-icons, emotes-pack, game-icons and particle-pack. The local HyperFrames skill (`~/.agents/skills/hyperframes/SKILL.md`) says: "No `Date.now()`, unseeded `Math.random()`, network fetches, timers or `repeat: -1`. Everything visible is a function of timeline time." Its `references/runtimes.md` says: "Seed randomness with a small PRNG (mulberry32)." The same SKILL.md (rule 11) sends grades, grain, blur and vignettes on *footage* through `npx hyperframes media-treatment`, never CSS filters. That rule is about footage. Whether SVG filters on vector art are fine is not stated, so treat it as a point to check.

## 1. Candidate styles: how to build each in SVG/GSAP, determinism, performance

### Takeaway
Most of the listed styles can be built as a "skin" over the same SVG geometry and GSAP timeline. You change the stroke renderer (clean vs rough.js), the palette, the paper/background texture, the font and the filters. rough.js (MIT, seeded) and feTurbulence + feDisplacementMap (seed attribute) are the two key tools, and both are deterministic when seeds come from the frame or step index rather than from the clock.

### Cited findings
**rough.js (sketchy / doodle / Excalidraw look)**
- MIT licence, (c) Preet Shihn. The repo calls it "under 9 kB" (it does not say whether that is gzipped). It draws lines, curves, arcs, polygons, circles and ellipses, and also takes SVG path data. — [rough.js GitHub](https://github.com/rough-stuff/rough)
- Options: `roughness` (default 1, 0 = perfect shape), `bowing` (default 1), `seed` (1 to 2^31; unset or 0 = unseeded), and `fillStyle` (`hachure` (default), `solid`, `zigzag`, `cross-hatch`, `dots`, `dashed`, `zigzag-line`). Also `fillWeight`, `hachureAngle` (default -41), `hachureGap` (default 4x strokeWidth), `disableMultiStroke`, and `preserveVertices` (keeps endpoints fixed). — [rough.js wiki](https://github.com/rough-stuff/rough/wiki)
- The seed makes shapes repeatable: "useful for creating the exact shape when re-generating with the same parameters". `rough.svg(svgNode)` returns `<g>` nodes. `roughSvg.generator` builds drawables without rendering them. — [rough.js wiki](https://github.com/rough-stuff/rough/wiki)
- The seed option arrived in rough.js v4.0.0 (`rough.newSeed()`). Before that, users had to override `Math.random` with a seeded PRNG ([issue #27](https://github.com/rough-stuff/rough/issues/27), resolved by #121). — [JavaScript Weekly link to v4 release](https://javascriptweekly.com/link/83305/web); [rough issue #27](https://github.com/rough-stuff/rough/issues/27)

**SVG filter wobble / line boil (feTurbulence + feDisplacementMap)**
- Line boil is traditionally made by redrawing the same frame several times with small changes. In SVG, feTurbulence + feDisplacementMap gives the same effect. Example markup: `<feTurbulence type="turbulence" baseFrequency="0.03" numOctaves="2" seed="1"/>` + `<feDisplacementMap scale="20" xChannelSelector="R" yChannelSelector="G"/>`. That article animates `baseFrequency` (base 0.02 plus offsets [-0.02, 0.01, -0.01, 0.02] x slider) every 100 ms (about 10 updates/s) and keeps one fixed seed. Its advice: keep it subtle, "Don't let things boil over." — [Camillo Visini, Simulating hand-drawn motion with SVG filters](https://hn.jakechampion.name/reader/https://camillovisini.com/coding/simulating-hand-drawn-motion-with-svg-filters)
- A Remotion line-boil demo (according to the search summary) uses baseFrequency 0.015, 2 octaves and scale 8, and changes the seed every 3 frames. It removes the filter outside the boil segment. — [video-shotcraft LineBoil.tsx (search summary; raw file returned 404 on fetch)](https://raw.githubusercontent.com/Vincentwei1021/video-shotcraft/main/demos/effects/line-boil/LineBoil.tsx)
- The `seed` attribute is the starting number for feTurbulence's pseudo-random generator, so the same seed gives the same noise. — [MDN seed](https://developer.mozilla.org/en/SVG/Attribute/seed)

**Grain / risograph / halftone**
- feTurbulence `type="fractalNoise"` produces film-grain-like noise. It can be encoded as a data-URI background, or remapped to an alpha overlay with feColorMatrix, then blended with `mix-blend-mode: soft-light`. — [loke.dev SVG grain](https://loke-dev-lokedevs-projects.vercel.app/blog/svg-grain-textures-performance); [A List Apart, Finessing feColorMatrix](https://alistapart.com/article/finessing-fecolormatrix)
- Risograph look: `grayscale(100%) contrast(1.3)` plus a one-ink duotone SVG filter, with a layer offset to fake misregistration. Halftone dot grids come from CSS radial-gradient + background-size. Tone-dependent halftone dots are hard in pure CSS/SVG filters, and no complete ready-made recipe was found. — [Jonathan Stephens, Advanced Risograph Techniques](https://jonathanstephens.us/play/riso/); [Stack Overflow mirror: halftone with SVG filters](https://kiwix.lema.org/stackoverflow.com_en_all_2023-11/questions/76079382/halftone-image-effect-with-svg-filters)

**GSAP (all plugins, incl. DrawSVG for stroke draw-on)**
- "GSAP is now 100% free for all users, thanks to Webflow's support". The whole library is included, with DrawSVG, MorphSVG and SplitText. — [GSAP pricing](https://gsap.com/pricing/)
- Standard licence: commercial use is covered. The only prohibited use is building no-code visual animation tools that compete with Webflow's visual builder. Video rendering is not mentioned either way. — [GSAP standard license](https://gsap.com/community/standard-license/)

### Per-style build sheet (inferred from the above plus general SVG knowledge unless cited)
| Style | Build in SVG/GSAP | Assets | Extra cost vs current flat | Determinism notes |
|---|---|---|---|---|
| Clean flat vector (current) | Plain SVG, Humaaans/Open Peeps, GSAP transforms, DrawSVG reveals | Humaaans, Open Peeps, Kenney (CC0) | baseline | already deterministic |
| Doodle / sketchbook | Same geometry passed through rough.js (`roughness` 1.2-2, `bowing` 1-2, hachure fills) **or** a light feTurbulence wobble filter on the whole layer. Notebook paper = CSS repeating-linear-gradient lines + red margin. Marker palette, handwritten font | Open Doodles / Open Peeps (CC0), Caveat / Patrick Hand / Gochi Hand / Kalam / Architects Daughter (OFL) | low-medium (one rough pass in a build step) | seed per shape, frozen per step |
| Paper cut-out | Same shapes, flat fills, `filter: drop-shadow` stacked offset, CC0 paper/cardboard texture as `mask`/`fill` pattern, slight per-piece rotation, stop-motion "steps" easing (`steps(n)` or 12 fps holds) | ambientCG (CC0) textures | low-medium | fixed seeded rotations |
| Chalkboard / whiteboard | Dark green/black or white bg. Strokes via rough.js with low `fillWeight` hachure, or feTurbulence displacement + an fractalNoise-alpha "chalk dust" mask; DrawSVG draw-on as the main motion; chalk fonts (Cabin Sketch, Fredericka the Great: OFL) | as left | medium (draw-on timing per stroke) | deterministic |
| Stick-figure / crude comedic (Sam O'Nella / Oversimplified-like) | Hand-built minimal figures (circle head + 4-5 paths) with GSAP rotation rigs; deliberately crude; rough.js `roughness` 2+; comedic hold-and-snap timing | none needed; Comic Neue (OFL) | medium-high (new character rig, different comedy writing) | deterministic |
| Isometric | Isometric grid transforms (`matrix` / skew 30°), Kenney isometric packs | Kenney (CC0) | high (layouts must be redrawn; not a skin) | deterministic |
| Retro risograph / halftone | 2-3 spot-ink palette, `mix-blend-mode: multiply` layers offset 2-4 px, radial-gradient halftone pattern fills, fractalNoise grain | none needed | low (CSS/filter skin) | static seed |
| Map-centric infographic | Vector maps + flags, line routes with DrawSVG, counters | flag-icons (MIT, already in library) | medium; different storytelling framing | deterministic |

### Inferences
- **Line boil at 30 fps, deterministic, recipe (inferred):** Animators usually boil "on twos/threes", so step the variant every 2-4 frames (7.5-15 Hz at 30 fps; Visini used about 10 Hz). Two options:
  1. *rough.js variants*: when building the scene, generate N=3-4 copies of each shape with seeds `baseSeed + k` and stack them. On the GSAP timeline, add `tl.set()` calls that toggle visibility so variant `k = floor(t*30/holdFrames) % N` shows. Everything is decided by timeline time, which fits the HyperFrames rule. No per-frame redrawing is needed, so it is cheap. Memory grows by N times the stroke nodes.
  2. *Filter seed stepping*: one `<filter>` per layer, with `tl.set(turb, {attr:{seed:k}}, k*holdFrames/30)` stepped 1→N→1. Or keep the seed fixed and step `baseFrequency` the way Visini does. Fewer DOM nodes, but the filter is re-rasterised every frame it changes (performance not verified, see Gaps). Scale around 2-4 px at 1080 width keeps it subtle.
- Do not call `rough.newSeed()` at render time. Store fixed integers in the scene data so that every render worker draws identical strokes (this matches the HyperFrames note about distributed renders and seeded Math.random).
- Option 1 (rough.js variants) is safer than filters because the output is plain SVG paths. That avoids any doubt about the HyperFrames "no CSS filters on footage" rule and filter cost in headless Chromium.
- Excalidraw-style rendering is rough.js plus a handwritten font (Virgil/Excalifont). Excalidraw itself is built on rough.js (general knowledge; not fetched here).

### Gaps
- No benchmark found for feTurbulence/feDisplacementMap cost per frame in headless Chromium at 1080x1920. Test with a 10 s render before choosing filter-based boil.
- The Remotion LineBoil source could not be fetched (404). Its parameters come from the search snippet only.
- No authoritative tone-dependent halftone SVG recipe was found.
- Not verified whether HyperFrames treats SVG filters on vector layers like "CSS filters on footage". Run `hyperframes check` and a test render.

## 2. Free assets and licences

### Takeaway
Pablo Stanley's sets (Humaaans, Open Peeps, Open Doodles), Kenney and ambientCG are CC0, the safest tier. unDraw, Blush and DrawKit allow free commercial use without attribution, but add restrictions: no redistribution in packs, no competing service, and for unDraw and DrawKit, no AI/ML training. Using them inside rendered videos looks fine under their terms, but they are not CC0. All the handwritten fonts checked are OFL, except Rock Salt and Permanent Marker, which are Apache 2.0. Both licences allow commercial video use.

### Cited findings
- **Open Peeps**: CC0, "Free for commercial and personal use under CC0 License". Pablo Stanley; "over 584,688 possible combinations"; PNG/SVG. — [openpeeps.com](https://www.openpeeps.com/)
- **Humaaans**: CC0, "Free for commercial or personal use by Pablo Stanley". — [humaaans.com](https://www.humaaans.com/)
- **Open Doodles**: CC0 1.0. SVG/PNG, some as GIF. I counted 33 doodles on the page. — [opendoodles.com](https://www.opendoodles.com/)
- **unDraw**: commercial use allowed, no credit needed. No distributing in packs, no compiling a competing service, no scraping/automated download without consent, and no AI/ML training or datasets. — [unDraw license](https://undraw.co/license)
- **Blush**: commercial use allowed, no credit needed. No resale/redistribution, no merchandise, no competing service, and you cannot claim ownership. The page does not say whether the free plan allows SVG downloads. — [Blush license](https://blush.design/license)
- **DrawKit**: commercial and non-commercial use, no attribution. No redistribution or compilation, no AI/ML training, no stock sites or templates, no merchandise. — [DrawKit license](https://www.drawkit.com/license)
- **Kenney**: CC0, commercial use allowed, attribution optional. Do not use the Kenney logo. — [Kenney support](https://kenney.nl/support)
- **ambientCG** (PBR textures, incl. paper/cardboard-type surfaces): CC0 1.0, commercial use allowed, credit not required. — [ambientCG license](https://docs.ambientcg.com/license/)
- **Fonts**, checked against the directory each font sits in on the google/fonts GitHub repo (`ofl/` vs `apache/`): Caveat, Patrick Hand, Gochi Hand, Kalam, Architects Daughter, Cabin Sketch, Fredericka the Great, Indie Flower, Shadows Into Light, Comic Neue, Gaegu → **OFL**. Rock Salt, Permanent Marker → **Apache 2.0**. — [google/fonts repo](https://github.com/google/fonts) (paths `ofl/<name>/METADATA.pb`, `apache/<name>/METADATA.pb`)
- **Excalifont / Virgil** (the Excalidraw hand font): OFL-1.1. The Excalifont page also mentions MIT in one bullet, which conflicts with the OFL statement. — [Excalifont](https://plus.excalidraw.com/excalifont); [excalidraw/virgil](https://github.com/excalidraw/virgil)

### Inferences
- For the ID/EN pair, CC0 sets are enough: Humaaans for clean, and Open Peeps (hand-drawn line style by the same author) for doodle. Both are already in `library/characters/`, so no new character sourcing is needed.
- Font licences fit video. OFL bans selling the font on its own, not using it in rendered output (general OFL knowledge; the OFL FAQ was not fetched).
- Fonts should be self-hosted or bundled locally, not loaded from the network at render time (HyperFrames rule: no network fetches).

### Gaps
- Blush free-plan export formats are unverified.
- Did not check whether ambientCG has paper/cardboard textures suitable for flat 2D use. Its library is mainly 3D PBR, so 2D-friendly paper scans may need another CC0 source.

## 3. Which pair gives maximum distinctness at lowest extra cost with shared layout/timing

### Takeaway (inferred)
The best value is a **"clean flat" (Humaaans, cream paper, navy outlines, orange accent, geometric sans) vs "sketchbook doodle" (Open Peeps, rough.js strokes with hachure fills, ruled notebook paper, marker palette, Caveat/Patrick Hand, stepped line boil)** pair. Both share the same scene JSON, positions and GSAP timing. Changing the rendering of every line, the fill texture, the background, the typeface, the palette *and* the motion texture (smooth vs on-threes boil) makes the pair read as two different channels at thumbnail size. Applying only rough.js to identical geometry while keeping the palette and font would likely look like the same channel with a filter. Distinctness comes from stacking at least four of: line renderer, characters, palette, paper, font, motion cadence.

### Cited findings
- The rough.js `fillStyle` options (hachure, cross-hatch, dots, zigzag) visibly change fills, not just outlines. `roughness`/`bowing` control how sketchy it gets. — [rough.js wiki](https://github.com/rough-stuff/rough/wiki)
- Open Peeps and Humaaans are both by Pablo Stanley but in different drawing styles: Open Peeps is hand-drawn line art, Humaaans is flat vector. — [openpeeps.com](https://www.openpeeps.com/); [humaaans.com](https://www.humaaans.com/)

### Inferences
- **Cheapest implementation:** one `scene.json` (shapes as path data, positions, timing), plus two "skins". Each skin is a set of render functions for `drawShape(path, styleTokens)`, a CSS variables file (palette, paper, font), and an optional boil layer. The GSAP timeline code stays shared. Extra cost per video is about one build flag. The one-time cost is writing the doodle skin (a rough.js wrapper with fixed seeds plus a notebook background).
- **Second-cheapest strong contrast:** clean flat vs **paper cut-out**. It is the same flat shapes plus drop shadows, a paper texture and stop-motion `steps()` holds. Less distinct than doodle, because colours and silhouettes stay similar.
- **Risograph** works as a cheap palette/texture skin. It could serve as a third option or a seasonal variant, but on its own it looks too close to flat-with-grain.
- **High-distinctness but costly:** stick-figure comedic and isometric. They need new rigs or layouts and different joke writing, so they break the shared-layout premise.
- **Chalkboard** pairs well with clean flat for educational content, but draw-on timing per stroke adds sequencing work, and dark backgrounds change the safe-zone legibility rules.
- Risk: the doodle style makes on-screen text less readable. Keep key text in a clean font even inside the doodle skin, or use Patrick Hand/Kalam (more legible than Caveat). This is an inference and should be checked against guidelines/visual.

### Gaps
- No audience or A/B data found on whether viewers perceive "same layout, different skin" as different channels, or whether platforms flag it as duplicate content. That belongs to other researchers (platform duplicate detection).

## 4. Line boil at 30 fps, deterministically

### Takeaway
Step a discrete variant index from timeline time (`k = floor(frame / hold) % N`, hold = 2-4 frames, N = 3-4). Show precomputed rough.js variants with fixed seeds, or set the feTurbulence `seed`/`baseFrequency` attribute with `tl.set` at each step. Never use the clock or unseeded random.

### Cited findings
- Traditional line boil = the same drawing redrawn with slight variations. SVG approach = feTurbulence + feDisplacementMap. Visini changes `baseFrequency` at about 10 Hz with a fixed seed. — [Camillo Visini](https://hn.jakechampion.name/reader/https://camillovisini.com/coding/simulating-hand-drawn-motion-with-svg-filters)
- The Remotion demo steps `seed` every 3 frames (scale 8, baseFrequency 0.015, 2 octaves) and disables the filter outside the boil. — [video-shotcraft LineBoil (search summary)](https://raw.githubusercontent.com/Vincentwei1021/video-shotcraft/main/demos/effects/line-boil/LineBoil.tsx)
- The same feTurbulence seed gives the same noise. — [MDN seed](https://developer.mozilla.org/en/SVG/Attribute/seed)
- The same rough.js seed and parameters give the same shape. — [rough.js wiki](https://github.com/rough-stuff/rough/wiki)
- HyperFrames: everything visible must be a function of timeline time. No timers, no `Date.now()`, no unseeded `Math.random()`, no `repeat: -1`. Seed with mulberry32. — local `~/.agents/skills/hyperframes/SKILL.md` and `references/runtimes.md`

### Inferences
- Sketch (inferred, untested):
  ```js
  const FPS=30, HOLD=3, N=3;            // boil on threes = 10 Hz
  // build time: variants[k] = rough.svg(svg).path(d, {seed: base+k, roughness:1.6, bowing:1.2})
  for (let f=0; f<totalFrames; f+=HOLD) {
    const k = (f/HOLD) % N;
    tl.set(variants, {autoAlpha:0}, f/FPS);
    tl.set(variants[k], {autoAlpha:1}, f/FPS);
  }
  ```
  For a filter-based boil: `tl.set(turb, {attr:{seed: 1 + (f/HOLD)%N}}, f/FPS)`.
- Hold the boil off during fast motion or camera moves, and on during holds and talking beats. Doubling jitter with movement reads as noise.
- Combining a morph or move with rough.js: re-generating rough paths per frame for moving shapes is unnecessary. Animate the `<g>` transform and let the variant index boil independently.

### Gaps
- No measured performance numbers for N-variant DOM size or for filter re-rasterisation in HyperFrames renders.
