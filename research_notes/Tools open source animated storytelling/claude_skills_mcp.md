# Claude Code skills, plugins, subagents and MCP servers for narrated animated shorts (as of 2026-11-06)

Method note: GitHub stars, license (SPDX from GitHub API; "None" = GitHub could not detect a license file, not necessarily unlicensed) and `pushed_at` (last push) were pulled live from api.github.com on 2026-11-06 unless stated otherwise. Tools the user already evaluated (Lemo-Opuscar, Claude Animation Base, p5.brush, thinking-orbs, Real SFX, OpenMontage, ffmpeg-skill, earshot, Ghost Editor, Claude Shorts, onetake, gbro-collage-broll, Higgsfield) are not re-evaluated. kajisho5/ffmpeg-skill (the "ffmpeg-skill" already evaluated) now has 4,641 stars, MIT, pushed 2026-11-06, which suggests it is still actively maintained. No other major news.

## 1. Official / major skill collections and plugin marketplaces

### Takeaway
None of the official collections has a dedicated video skill except Remotion's. anthropics/skills has no video skill, but `brand-guidelines`, `canvas-design`, `algorithmic-art`, `theme-factory`, `slack-gif-creator` and `webapp-testing` can be reused for style bibles, still frames and visual QA. Remotion's official skills/plugin (13 skills, including captions) are the main HyperFrames alternative, but Remotion's license may require payment for companies. HyperFrames itself is shipping almost daily (v0.9.19 on 2026-11-06) and is adding paid cloud and billing features next to the free local CLI.

### Cited Findings
- **anthropics/skills**: 188,060 stars, pushed 2026-10-28, no license detected at repo root by GitHub. The `skills/` folder contains: academy-guide, algorithmic-art, brand-guidelines, canvas-design, claude-api, discernment-nudge, doc-coauthoring, docx, frontend-design, internal-comms, mcp-builder, pdf, pptx, skill-creator, slack-gif-creator, theme-factory, web-artifacts-builder, webapp-testing, xlsx. No video, audio or caption skill. — [GitHub API contents](https://api.github.com/repos/anthropics/skills/contents/skills), [repo](https://github.com/anthropics/skills)
- Third-party catalogs describe anthropics/skills as grouped into Creative & Design, Development & Technical, Enterprise & Communication and Document skills. slack-gif-creator makes animated GIFs sized for Slack. — [Skill Review](https://skillsreview-production.pages.dev/en/skills/anthropic-agent-skills)
- A Zoom Video SDK skill is listed under Anthropic's knowledge-work-plugins, not anthropics/skills. It is not relevant to video production. — [mcpservers.org](https://mcpservers.org/agent-skills/anthropic/build-zoom-video-sdk-app)
- **remotion-dev/skills** (official Remotion Agent Skills): 6,463 stars, pushed 2026-11-05. Skills: remotion-best-practices, remotion-captions, remotion-create, remotion-docs, remotion-interactivity, remotion-license, remotion-maps, remotion-markup, remotion-multimedia, remotion-render, remotion-saas, remotion-studio, remotion-upgrade. — [GitHub API contents](https://api.github.com/repos/remotion-dev/skills/contents/skills)
- **remotion-dev/claude-code-plugin** (official Claude Code plugin, 77 stars, pushed 2026-11-05). Install with `claude plugin marketplace add remotion-dev/claude-code-plugin` then `claude plugin install remotion@remotion`, and use it via `/remotion:remotion-create`. It is also listed in the Claude desktop app's Plugins → Discover. — [Remotion docs](https://www.remotion.dev/docs/ai/claude-code-plugin), [repo](https://github.com/remotion-dev/claude-code-plugin)
- **remotion-dev/remotion**: 71,209 stars, pushed 2026-11-06, license "NOASSERTION" (custom Remotion License, not OSI). — [repo](https://github.com/remotion-dev/remotion)
- **heygen-com/hyperframes**: 79,943 stars, Apache-2.0, pushed 2026-11-06. Releases v0.9.10–v0.9.19 all shipped 4–6 Nov 2026. — [repo](https://github.com/heygen-com/hyperframes), [releases](https://github.com/heygen-com/hyperframes/releases)
  - Changes in v0.9.10–v0.9.19: `hyperframes update --check` and agent-facing "skills out of date" notices (v0.9.11). Skill docs no longer tell the agent to install or remove skills (v0.9.12–13). Catalog search box (v0.9.14). `path-traced-3d` example (v0.9.16). Audio fixes: FFmpeg-4 mix-level bug fixed (v0.9.15), `info --media` lists every clip the render hears (v0.9.17), `normalize-audio` reports held level (v0.9.18). `HF_VIDEO_FRAME_WINDOW=true` lowers disk use on long renders (v0.9.17). — [releases](https://github.com/heygen-com/hyperframes/releases)
  - **Paid features being added:** `hyperframes billing` / `billing add-credits` pays from the terminal (v0.9.10). The "reverse-any-video" skill handles sign-in and payment (v0.9.10). Voice lists now come from the HyperFrames account (v0.9.11). Cloud renders bundle system fonts (v0.9.14). — [releases](https://github.com/heygen-com/hyperframes/releases)
- **Curated lists:**
  - ComposioHQ/awesome-claude-skills: 78,917 stars, pushed 2026-09-18. — [repo](https://github.com/ComposioHQ/awesome-claude-skills)
  - hesreallyhim/awesome-claude-code: 57,387 stars, pushed 2026-11-06. — [repo](https://github.com/hesreallyhim/awesome-claude-code)
  - travisvn/awesome-claude-skills: 15,723 stars, last push 2026-04-28, so stale. — [repo](https://github.com/travisvn/awesome-claude-skills)
- Media-related entries in awesome-claude-code: showreel (annotated screenshots/GIFs/MP4s), atelier (brand tokens, social cards, HTML-to-video recording), visual-explainer, NotebookLM MCP, Diagram Design, Logo Designer Skill, Nimbalyst (Excalidraw co-editing), AI Research Skills (flags unsupported claims as gaps), and K-Dense scientific-agent-skills. — [awesome-claude-code README](https://raw.githubusercontent.com/hesreallyhim/awesome-claude-code/main/README.md)
- **affaan-m/ECC** ("everything-claude-code", renamed): 298,331 stars, MIT, pushed 2026-11-06. Includes a community `video-editing` skill: Claude plans, FFmpeg cuts, Remotion does motion graphics. One listing also mentions ElevenLabs, fal.ai and Descript/CapCut polish. — [repo](https://github.com/affaan-m/ECC), [claudemarketplace listing](https://www.claudemarketplace.net/skills/video-editing)
- **digitalsamba/claude-code-video-toolkit**: 2,459 stars, MIT, pushed 2026-11-06. — [repo](https://github.com/digitalsamba/claude-code-video-toolkit)
  - Skills: Remotion, ElevenLabs, FFmpeg, Playwright recording, video-design, qwen-edit, ideogram4, acestep (music), ltx2 (AI video), moviepy, RunPod.
  - Commands: /video, /scene-review, /design, /brand, /generate-voiceover, /redub, /voice-clone, /thumbnail, /publish, /versions. Includes a 9:16 shorts template.
  - Paid: ElevenLabs, VOICEPEAK. Free or cheap: self-hosted Qwen3-TTS (about $0.01 per voiceover), ACE-Step music (free cloud API), Modal's $30/month free compute. AI tools need a Modal or RunPod GPU account.
- **wilwaldon/Claude-Code-Video-Toolkit** (a curated list of video skills and MCPs): 108 stars, pushed 2026-02-26, so stale. — [repo](https://github.com/wilwaldon/Claude-Code-Video-Toolkit)
- **scenario-labs/skills**: 3,362 stars, MIT, pushed 2026-11-06. It routes agents to image/video/audio/3D generation models, which means a Scenario account and paid generation. — [repo](https://github.com/scenario-labs/skills)
- **nicobailon/visual-explainer**: 10,821 stars, MIT, pushed 2026-11-05. Generates rich HTML pages and slide decks for diagrams. — [repo](https://github.com/nicobailon/visual-explainer)

### Inferences
- Of the official anthropics skills, the most reusable are:
  - `brand-guidelines` and `theme-factory`, to codify a fixed channel visual identity (palette, type, motifs) that every HyperFrames composition follows.
  - `canvas-design` and `algorithmic-art` (p5.js generative art), for backgrounds and still plates.
  - `webapp-testing` (Playwright), to screenshot and QA HyperFrames HTML before rendering.
  - `skill-creator`, to package the user's own pipeline as a skill.
  None needs a paid API, and all run on Pro.
- Remotion's skills are high quality and free to install. Remotion is a parallel engine to HyperFrames, though, so adding it would split the stack. It is worth it only for `remotion-captions`-style patterns or the Remotion ecosystem (e.g. short-video-maker). The Remotion license probably needs checking for commercial use (see Gaps).
- HyperFrames remains the core and is very actively maintained. The new billing, cloud-render and HeyGen-voice features are paid add-ons. Local CLI rendering should stay free under Apache-2.0, but the agent should be told not to pick cloud or billing paths by default.
- digitalsamba's toolkit is the closest "full pipeline in Claude Code" peer (MIT, active). It is worth mining for command and skill design (/scene-review, /versions, /publish), even if not adopted wholesale. Its free path (Qwen3-TTS, ACE-Step) needs a GPU account, which is free-tier Modal at best.

### Gaps
- The Remotion license terms (free threshold for companies, price) could not be read: the docs page returned no body. Commonly reported as "free for individuals and companies of up to 3 people" but not verified here.
- The license of anthropics/skills could not be confirmed. GitHub detects none at repo root; individual skills historically carry their own LICENSE files.
- No official Anthropic video or audio skill was found as of 2026-11-06.

## 2. MCP servers (3D, ffmpeg, TTS, publishing, stock media, fact-check, design, QA)

### Takeaway
The most useful free MCPs are:
- Playwright MCP (Microsoft) for visual QA.
- claude-video-vision (MIT) for watching rendered output.
- Wikidata MCP (Wikimedia Deutschland) and wikipedia-mcp for fact-checking.
- mcp-for-blender if 3D is ever wanted.
- Excalidraw MCP for diagram-style scenes.

Stock and SFX MCPs exist but are tiny and immature. The user's existing direct Openverse API calls are as good or better. The ElevenLabs local MCP is archived; the hosted replacement needs an ElevenLabs account, with paid plans for meaningful use. YouTube upload via the official Data API is legitimate but quota-limited. TikTok posts from unaudited apps are forced private. Unofficial uploaders carry ToS risk.

### Cited Findings
**Visual QA / perception**
- **microsoft/playwright-mcp**: 39,260 stars, Apache-2.0, pushed 2026-11-05. — [repo](https://github.com/microsoft/playwright-mcp)
- **jordanrendric/claude-video-vision**: 1,467 stars, MIT, pushed 2026-10-14. A Claude Code plugin that lets Claude "watch" videos. ffmpeg extracts timestamped frames (default 512px, max 100 frames) and an audio backend transcribes. Backends: local Whisper (free, offline), Gemini API (free tier of 1,500 requests/day, needs a key) or OpenAI Whisper API (paid). Accepts YouTube URLs via yt-dlp. Needs Node 24+ and ffmpeg. — [repo](https://github.com/jordanrendric/claude-video-vision)

**3D**
- **ahujasid/mcp-for-blender** (formerly blender-mcp): 33,464 stars, MIT, pushed 2026-11-04. A community plugin to control Blender with any LLM, not affiliated with Blender. — [repo](https://github.com/ahujasid/mcp-for-blender)
- **arjun988/blender-skills**: 1,968 stars, MIT, pushed 2026-11-06. 94 specialist Blender skills for Claude Code and others, MCP-powered. — [repo](https://github.com/arjun988/blender-skills)
- HyperFrames itself added a `path-traced-3d` example in v0.9.16. — [releases](https://github.com/heygen-com/hyperframes/releases)

**FFmpeg / editing**
- **kevinwatt/ffmpeg-mcp-lite**: 28 stars, MIT, pushed 2026-05-08. Convert, compress, trim, extract audio. — [repo](https://github.com/kevinwatt/ffmpeg-mcp-lite)
- **jub0t/Concat**: 14,698 stars, AGPL-3.0, pushed 2026-11-05. A scriptable local video editor. — [repo](https://github.com/jub0t/Concat)
- **0xsline/OpenChatCut**: 2,948 stars, AGPL-3.0, pushed 2026-11-06. A conversational AI multi-track editor. — [repo](https://github.com/0xsline/OpenChatCut)

**TTS**
- **elevenlabs/elevenlabs-mcp**: 1,548 stars, MIT, **archived** (last push 2026-08-20). — [repo](https://github.com/elevenlabs/elevenlabs-mcp)
- ElevenLabs' changelog (2026-08-22) says the local MCP server and MCP player are deprecated in favor of a hosted MCP at api.elevenlabs.io/v1/mcp with OAuth sign-in (no local API key). Both repos are archived. — [ElevenLabs changelog](https://elevenlabs.io/docs/changelog/2026/8/22)
- Community alternative: @aiwerk/mcp-server-elevenlabs. Not affiliated; it says the hosted server exposes about a dozen tools versus 27 in the archived local one. — [Glama](https://glama.ai/mcp/servers/AIWerk/mcp-server-elevenlabs)

**Publishing**
- **YouTube Data API `videos.insert`**: the docs page fetched on 2026-11-06 states "Videos uploaded from unverified API projects are not restricted to private viewing mode". Each call costs 1 unit from a separate "Video Uploads" quota bucket limited to 100 calls/day. — [YouTube Data API docs](https://developers.google.com/youtube/v3/docs/videos/insert)
- **anwerj/youtube-uploader-mcp**: 64 stars, MIT, pushed 2026-10-31. Uploads, updates and schedules YouTube videos. — [repo](https://github.com/anwerj/youtube-uploader-mcp)
- **ZubeidHendricks/youtube-mcp-server**: 594 stars, MIT, pushed 2026-08-08. Video management and analytics. — [repo](https://github.com/ZubeidHendricks/youtube-mcp-server)
- **anaisbetts/mcp-youtube**: 552 stars, MIT, pushed 2026-08-16. — [repo](https://github.com/anaisbetts/mcp-youtube)
- **TikTok Content Posting API**: content posted by unaudited clients is "restricted to private viewing mode" until an audit confirms ToS compliance. Direct Post needs the `video.publish` scope approved and a Query Creator Info call before each post. — [TikTok developers](https://developers.tiktok.com/doc/content-posting-api-get-started)
- digitalsamba's `/publish` uses Upload-Post, a hosted third-party service with a free plan. — [repo](https://github.com/digitalsamba/claude-code-video-toolkit)
- sergebulaev/youtube-skills publishes via Publora, a third-party service. — [repo](https://github.com/sergebulaev/youtube-skills)
- **pipeboard-co/meta-ads-mcp**: 1,355 stars, pushed 2026-10-20. For Meta Ads, not organic Instagram posting. — [repo](https://github.com/pipeboard-co/meta-ads-mcp)

**Stock media / SFX**
- Openverse MCP: **neno-is-ooo/mcp-openverse**, 19 stars, MIT, last push 2025-06-12. Search accepts a `cc0` license filter. Anonymous access has lower rate limits; OAuth is suggested. — [repo](https://github.com/neno-is-ooo/mcp-openverse), [npm](https://www.npmjs.com/package/mcp-openverse), [Playbooks](https://playbooks.com/mcp/openverse)
- Pexels/Unsplash/Pixabay MCPs are all small. All need free API keys from the providers. — [Pixabay MCP on mcp.so](https://mcp.so/servers/mcp-pixabay-server)
  - jeanpfs/stock-images-mcp: 5 stars, MIT, pushed 2026-11-02. — [repo](https://github.com/jeanpfs/stock-images-mcp)
  - garylab/pexels-mcp-server: 27 stars, pushed 2025-11-02. — [repo](https://github.com/garylab/pexels-mcp-server)
  - @sadais/mcp-pixabay-server: search_images and search_videos tools, Pixabay key.
- Freesound/SFX MCPs: the Freesound API requires a free key.
  - sandraschi/sfx-mcp: 3 stars, MIT, pushed 2026-11-06. CC0 SFX search, download and cache. — [repo](https://github.com/sandraschi/sfx-mcp)
  - Losera/soundfetch: 4 stars, MIT, pushed 2026-10-23. License-aware CLI, Python API and MCP. — [repo](https://github.com/Losera/soundfetch)
  - johnkimdw/freesound-mcp-server: 10 stars, last push 2025-06. — [repo](https://github.com/johnkimdw/freesound-mcp-server)

**Fact-checking**
- **wmde/WikidataMCP** (Wikimedia Deutschland): 35 stars, BSD-3-Clause, pushed 2026-09-21. — [repo](https://github.com/wmde/WikidataMCP)
- **zzaebok/mcp-wikidata**: 49 stars, MIT, pushed 2026-03-27. — [repo](https://github.com/zzaebok/mcp-wikidata)
- **Rudra-ravi/wikipedia-mcp**: 305 stars, MIT, pushed 2026-05-01. — [repo](https://github.com/Rudra-ravi/wikipedia-mcp)
- **mlziade/librarian**: 2 stars, MIT, pushed 2026-08-09. A Wikipedia MCP with a fact-checking mode. — [repo](https://github.com/mlziade/librarian), [search summary](https://lobehub.com/pl/mcp/mlziade-librarian)
- **roomi-fields/notebooklm-mcp**: 222 stars, MIT, pushed 2026-11-06. Citation-backed Q&A over sources via Google's NotebookLM/Gemini Notebook. Needs a Google account; drives a browser. — [repo](https://github.com/roomi-fields/notebooklm-mcp)

**Design / diagrams**
- **excalidraw/excalidraw-mcp** (official "Excalidraw MCP App"): 5,647 stars, pushed 2026-03-24, no license detected. — [repo](https://github.com/excalidraw/excalidraw-mcp)
- **yctimlin/mcp_excalidraw**: 2,622 stars, MIT, pushed 2026-10-30. An MCP server plus a Claude Code skill. — [repo](https://github.com/yctimlin/mcp_excalidraw)
- **GLips/Figma-Context-MCP**: 16,173 stars, MIT, pushed 2026-10-27. — [repo](https://github.com/GLips/Figma-Context-MCP)
- **figma/mcp-server-guide**: 2,157 stars, pushed 2026-11-03. Guide for Figma's official MCP. — [repo](https://github.com/figma/mcp-server-guide)
- **Manim MCPs** are all small or stale. — [repo](https://github.com/abhiemj/manim-mcp-server)
  - abhiemj/manim-mcp-server: 657 stars, MIT, last push 2025-05-19.
  - paulnegz/manim-mcp: 22 stars, MIT, last push 2026-02.

### Inferences
- **Highest-value MCP additions for this pipeline**, all free on Pro:
  1. Playwright MCP, for frame-level visual QA of HyperFrames HTML: text overflow, safe areas, contrast at 1080×1920.
  2. claude-video-vision with local Whisper, so Claude can review the final MP4: caption sync, pacing, dead air, frame glitches.
  3. wmde/WikidataMCP plus wikipedia-mcp, for date, name and place checks. For Islamic-history topics these are only a first pass, not authoritative sources.
- Blender MCP is mature (33k stars) but heavy. It fits only if the channel moves toward 3D dioramas. HyperFrames' new path-traced-3d example may cover light 3D needs.
- Stock and SFX MCPs are too small or immature to beat the existing direct Openverse API plus scripts. If one is added, prefer soundfetch or sfx-mcp for license-aware CC0 SFX, and wrap them rather than trust them.
- ElevenLabs is effectively a paid dependency (account plus credits) and adds nothing essential over Edge TTS for a Pro-only setup. Skip it.
- **Publishing:**
  - The official YouTube Data API route (e.g. youtube-uploader-mcp, run with the user's own OAuth client) is the only low-ToS-risk automated uploader.
  - The 100 uploads/day bucket is ample for this use.
  - The "not restricted to private" wording is a change from the long-standing rule that unverified projects created after 2020-07-28 upload as private. Verify it in practice before relying on it.
  - TikTok automation via the official API is forced private until audited. Browser-automation or cookie-based uploaders for TikTok or Instagram break platform ToS and risk account bans. Manual upload, or official Meta Graph API with a Business/Creator account, is safer.
- Excalidraw MCP fits "explainer diagram" interludes (maps of routes, timelines). Figma MCPs only matter if the user designs templates in Figma.

### Gaps
- Figma official MCP pricing and seat requirements were not checked.
- No tldraw official MCP repo was found (`tldraw/tldraw-mcp-app` returned 404).
- No mature official Instagram Reels posting MCP was found. The Instagram Graph API publishing requirements (Business/Creator account, app review) were not fetched this session.
- The ElevenLabs hosted MCP's free-tier quota was not verified.
- The YouTube "not restricted to private" quote came through a summarizing fetch and should be re-checked on the live page.

## 3. Skills for scripting/hooks, fact-checking, captions and thumbnails

### Takeaway
There are many MIT-licensed SKILL.md packs for hooks and retention scripting. The best maintained are Jakeschincariol/youtube-agent-skill (4.8k stars), social-media-skills/skills, mohitagw15856/pm-claude-skills (short-form-script), AgriciDaniel/claude-youtube and sergebulaev/youtube-skills. All are prompt-only and need no paid API. Fact-check and citation skills exist mostly in research form (K-Dense scientific skills, AI Research Skills). No strong standalone caption or thumbnail skill was found beyond Remotion's `remotion-captions`, oil-cover and digitalsamba's `/thumbnail`.

### Cited Findings
- **Jakeschincariol/youtube-agent-skill**: 4,784 stars, MIT, pushed 2026-09-16. "Eleven Claude skills that run a YouTube channel: scripts off 21 hook formulas…". — [repo](https://github.com/Jakeschincariol/youtube-agent-skill)
- **AgriciDaniel/claude-youtube**: 686 stars, MIT, pushed 2026-04-10. Channel audits, video SEO, retention scripts. — [repo](https://github.com/AgriciDaniel/claude-youtube)
- **sergebulaev/youtube-skills**: 90 stars, MIT, pushed 2026-11-04. YouTube and Shorts skills for high-CTR titles, SEO descriptions, retention hooks, thumbnails and content plans; publishes via Publora. — [repo](https://github.com/sergebulaev/youtube-skills)
- **social-media-skills/skills**: 257 stars, MIT, pushed 2026-10-15. 106 skills. Its `short-form-video-script` skill covers hooks, retention, pacing, ending/loop, sound-off captions and fixing early drop-off. — [repo](https://github.com/social-media-skills/skills), [SKILL.md](https://github.com/social-media-skills/skills/blob/main/skills/short-form-video-script/SKILL.md)
- **mohitagw15856/pm-claude-skills**: 1,525 stars, MIT, pushed 2026-11-06. Its `short-form-script` skill produces a timed script with a 0–3s hook, retention beats with on-screen text and B-roll cues, a payoff and a CTA. — [SKILL.md](https://github.com/mohitagw15856/pm-claude-skills/blob/main/skills/short-form-script/SKILL.md)
- **rediumvex/viral-hooks-skill**: 121 stars, MIT, last push 2026-05-05. 100 hook formulas across 10 psychology triggers; generates 3 hook variants. — [repo](https://github.com/rediumvex/viral-hooks-skill)
- **Liamrjohnston/hook-master-skill**: 28 stars, MIT, pushed 2026-10-25. Critiques a hook, rewrites it in six formats and writes the next 5 seconds. — [repo](https://github.com/Liamrjohnston/hook-master-skill)
- **MuhammadaliNazarov/claude-video-skills**: 1 star, MIT. Script writer, editor and cinematic editor. — [repo](https://github.com/MuhammadaliNazarov/claude-video-skills)
- **Fact-check / research**:
  - K-Dense-AI/scientific-agent-skills: 56,303 stars, MIT, pushed 2026-11-02. — [repo](https://github.com/K-Dense-AI/scientific-agent-skills)
  - WenyuChiou/ai-research-skills: requires explicit deliverables and flags unsupported claims as gaps. — [awesome-claude-code](https://raw.githubusercontent.com/hesreallyhim/awesome-claude-code/main/README.md)
- **Captions**:
  - Remotion's official `remotion-captions` skill. — [GitHub API](https://api.github.com/repos/remotion-dev/skills/contents/skills)
  - rocketmandrey/conversational-video-subtitles-skill: 0 stars, pushed 2026-11-01, "5 caption profiles". — [repo](https://github.com/rocketmandrey/conversational-video-subtitles-skill)
  - randomwalk1225/math-captions: 0 stars. — [repo](https://github.com/randomwalk1225/math-captions)
- **Thumbnails**:
  - oil-oil/oil-cover: 290 stars, pushed 2026-10-28, no license detected. A video cover and thumbnail skill aimed at Xiaohongshu/Bilibili. — [repo](https://github.com/oil-oil/oil-cover)
  - digitalsamba `/thumbnail` command. — [repo](https://github.com/digitalsamba/claude-code-video-toolkit)

### Inferences
- **Scripting:**
  - Adopt one well-maintained hooks/retention skill rather than many. social-media-skills `short-form-video-script` and pm-claude-skills `short-form-script` are the closest fit to a 60s narrated short.
  - Jakeschincariol's suite is the most popular for channel-level work: titles, descriptions, content plans.
  - The user should strip "viral bait" hook formulas that clash with a respectful Islamic-history tone.
- **Fact-checking:** no off-the-shelf skill is tailored to religious or historical sourcing. The best design is probably a custom skill (built with anthropics `skill-creator`). It would require a citation per claim and a primary or academic source for hadith/sira claims, use Wikidata/Wikipedia MCP only for cross-checks, and output a claims table, following the "flag unsupported claims as gaps" pattern.
- **Captions:** the existing faster-whisper plus HyperFrames caption path is already stronger than any standalone caption skill found. Remotion's caption skill is a design reference only.
- **Thumbnails:** for Shorts, a HyperFrames/HTML still-frame export plus brand-guidelines is enough. No dedicated thumbnail skill stood out.

### Gaps
- None of the hook or script skills' actual quality was tested. Star counts on some (e.g. 4.8k on a single-author skill pack) may reflect marketing rather than quality.
- No caption skill with significant adoption was found via GitHub search.

## 4. End-to-end open-source "faceless shorts generators"

### Takeaway
MoneyPrinterTurbo (140k stars, MIT, very active) is the dominant OSS generator. It now supports Edge TTS, faster-whisper subtitles, Ollama, user-supplied media and an AI Agent mode via a Skill document. It is fundamentally a stock-clip or AI-clip assembler, not 2D animated storytelling. Other options:
- short-video-maker: MIT, MCP-native, Remotion + Kokoro + Pexels. Stock-only, English-only, stale since 2025-06.
- ShortGPT: stale since 2025-02.
- stickman-video-director: 4.5k stars, MIT, active. The only one aimed at animated (stickman) storytelling, but its Autopilot path relies on GPT image generation and paid APIs.

All of these templated, mass-production pipelines sit squarely in the YouTube "inauthentic content" risk zone if used as-is.

### Cited Findings
- **harry0703/MoneyPrinterTurbo**: 140,132 stars, MIT, pushed 2026-11-06. — [repo](https://github.com/harry0703/MoneyPrinterTurbo)
  - Interfaces: AI Agent (Skill doc + terminal), WebUI, API, CLI. Supports batch generation.
  - LLMs: many, including Claude and local Ollama.
  - TTS: Edge TTS (free, no key), Azure, Gemini, ElevenLabs, Fish Audio, self-hosted Kokoro/Chatterbox, or no voice.
  - Materials: user-uploaded media, free stock (Pexels, Pixabay, Coverr) or paid AI video (MiniMax, Seedance, Wan, WaveSpeed).
  - Subtitles from Edge TTS timestamps or faster-whisper. Outputs 9:16, 16:9 or 1:1 and can publish to TikTok, Instagram and YouTube Shorts.
  - No MCP mentioned.
- **gyoridavid/short-video-maker**: 1,470 stars, MIT, last push 2025-06-21. — [repo](https://github.com/gyoridavid/short-video-maker)
  - Stack: Remotion, Kokoro TTS (CPU), whisper.cpp captions, Pexels backgrounds (free key), FFmpeg, Docker.
  - MCP over SSE (`create-short-video`, `get-video-status`) plus REST.
  - Limitations: Pexels-only footage, no own media, English only, no Windows, at least 3 GB RAM.
- **RayVentura/ShortGPT**: 8,117 stars, MIT, last push 2025-02-10, so effectively unmaintained. — [repo](https://github.com/RayVentura/ShortGPT)
- **kaomei/stickman-video-director**: 4,530 stars, MIT, pushed 2026-11-04. — [repo](https://github.com/kaomei/stickman-video-director)
  - Distributed as a SKILL.md with two modes. Director Mode outputs a treatment, storyboard and per-scene prompts for external video generators. Autopilot Mode, for Claude Code/Codex/Cursor (Codex recommended), generates images, narration, captions and SFX and renders an MP4.
  - The user pays for connected APIs (Gemini, Claude, ElevenLabs). Image generation uses GPT's built-in model.
  - Outputs 9:16, 16:9 or 1:1. The rendering engine is unnamed ("local/procedural rendering").
- **IgorShadurin/app.yumcut.com**: 909 stars, license NOASSERTION, pushed 2026-10-24. A prompt-to-vertical-video generator. — [repo](https://github.com/IgorShadurin/app.yumcut.com)
- **Chamanrajragu/purffle-shorts**: 63 stars, MIT, pushed 2026-11-02. A Python faceless Shorts generator, any LLM. — [repo](https://github.com/Chamanrajragu/purffle-shorts)
- **zhouxiaoka/autoclip**: 10,041 stars, MIT, pushed 2026-11-06. Long-to-short clipping for podcasts and interviews, so not narrative generation. — [repo](https://github.com/zhouxiaoka/autoclip)
- **SamurAIGPT/AI-Faceless-Video-Generator**: 532 stars, MIT, pushed 2026-09-17. Talking-face generator. — [repo](https://github.com/SamurAIGPT/AI-Faceless-Video-Generator)
- **YouTube policy**:
  - In July 2025 YouTube renamed "repetitious content" to "inauthentic content"; TeamYouTube called it a minor update. — [AIR Media-Tech](https://air.io/en/monetization/youtube-monetization-policy-changes-2026-a-complete-dated-timeline), [eWeek](https://www.eweek.com/news/youtube-responds-to-ai-concerns/)
  - A July 2026 clarification reportedly defined three ineligible categories: generic/template-based videos, unsatisfying/off-putting content, and AI personas giving advice. This is secondhand. — [OutlierKit](https://outlierkit.com/blog/youtube-updates-july-2026)
  - AI disclosure labels reportedly don't affect reach or monetization. — [ytgrowth](https://ytgrowth.io/blog/youtube-ai-policy)
  - Circulating "percent AI" thresholds are not in the policy text. — [gofaceless](https://www.gofaceless.ai/en/blog/what-qualifies-as-inauthentic-content-on-youtube)

### Inferences
- None of the OSS generators fits 2D animated storytelling better than the user's HyperFrames pipeline. MoneyPrinterTurbo and short-video-maker produce stock-footage montages with captions, the exact "template-based" pattern YouTube's inauthentic-content policy targets.
- Their reusable parts are already in the user's stack (Edge TTS, faster-whisper, ffmpeg). So their value is as reference code (e.g. MoneyPrinterTurbo's Edge-TTS-timestamp subtitle path and material-matching logic), not as a pipeline.
- stickman-video-director is the closest conceptual match (animated, script-to-scene direction, MIT, active). Its Director-Mode storyboard and treatment prompting could be borrowed for scene planning. Its Autopilot depends on paid image and TTS APIs, so it doesn't fit Pro-only.
- To reduce inauthentic-content risk, the pipeline should vary visual treatments per video, include original research and narration, and avoid batch-identical templates. Bulk or batch features in these generators push the wrong way.

### Gaps
- None of these generators' output quality was hands-on tested.
- YouTube's official YPP policy page text for the July 2026 clarification was not fetched. The three-category description is from third-party blogs.
- No OSS "Revid-like" generator specifically for 2D character animation with lip-sync or puppet rigs was found.
