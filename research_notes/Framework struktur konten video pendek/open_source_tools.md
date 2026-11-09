# Open-source tools, repos, agent skills & datasets for structuring short-form vertical video scripts (60–90 s, faceless animated/educational)

Research date: 2026-11-09. Method: web search plus reading READMEs and dataset cards only. No code was downloaded or run. Star counts and commit counts are as shown on the GitHub page when fetched. Last-commit dates were **not visible** in the fetched page text for almost every repo, so "last activity" is mostly unknown; where it says so, check the repo's Activity tab by hand.

Context for "usefulness" ratings: the studio already has `script.json` as its single script source, HyperFrames HTML-to-video rendering, Python checkers (`cek_naskah.py` for word counts, sentence length and hook rules), a 29-point topic rubric, a hook bank, and Claude Code skills (`/naskah`, `/riset-topik`, `/evaluasi`, and others). Ratings: **High** = worth reading or mining for rules now. **Medium** = a few ideas worth taking. **Low** = duplicates what exists or doesn't fit.

---

## Q1. GitHub repos / Claude Code skills / prompt libraries with short-form script structures, beat sheets, hook generators, "viral script" frameworks

### Takeaway
Since 2025 there has been a wave of MIT-licensed Claude Code skill repos for YouTube/Shorts scripting. Most are prompt packs: a SKILL.md with a hook list and a timed template. Only a few ship machine checks, mainly Jakeschincariol/youtube-agent-skill (hook scorer, retention CSV reader) and hassancs91/claude-faceless-shorts-creator (beats.json contract plus word-timestamped TTS). The structures are similar from repo to repo: a hook in 0–3 s, then setup and stakes, then 1–3 payoff beats with pattern interrupts, then a loop or CTA. None is written for 60–90 s educational storytelling, and none for Indonesian.

### Cited Findings

**A. Script/hook skills (Claude Code / Agent Skills)**

- **Jakeschincariol/youtube-agent-skill**: 11 Claude skills. `/yt-script` "drafts five hooks from 21 formulas, scores them, then writes the spoken script with retention beats marked". It also has `/yt-retention` (reads a retention export for "hook leak, cliffs, the slide"), `/yt-shorts`, `/yt-viral` (ranks niche videos by how far they beat their own channel's median), `/yt-edit` (EDL from transcript), and others. It ships 6 dependency-free Python scripts (`hookscore.py`, `title.py`, `deadair.py`, `chapters.py`, `retention.py`, `swipe.py`) plus `hooks.json` (21 formulas). It needs no API key. Its voice config lives in `voice.md`. MIT. 5.2k stars, 1.5k forks, 101 open issues, but **only 1 commit** visible. — [GitHub](https://github.com/Jakeschincariol/youtube-agent-skill)
  - The hook scorer is a "5-property hook panel" calibrated on **74 real short-form hooks** (top 8 / bottom 8 by views from five channels). The author's own words: it "separates deliberately bad hooks from real ones well" but "barely" separates a creator's hits from their misses, and it is "a heuristic, not a predictor." — [GitHub](https://github.com/Jakeschincariol/youtube-agent-skill)
  - **Hype flag:** 5.2k stars and 1.5k forks on a single-commit repo is an unusual ratio, possibly a squashed history or promotion-driven stars. The calibration set is tiny. Usefulness: **High as reading material.** `hooks.json` (21 formulas), the 5-property hook panel and the `retention.py` "hook leak / cliff / slide" vocabulary are worth comparing with the studio's hook bank and `/evaluasi`. Don't adopt its scores as truth.
- **AgriciDaniel/claude-youtube**: a single skill with 14 commands. `/youtube script` gives a "retention-engineered script with hook/intro/content blocks, pattern interrupts every 60-90s, and CTA placement". `/youtube hook` gives "five hook variants with drop-off risk ratings" (shock, problem-agitation, story, curiosity-gap, social proof). `/youtube shorts` gives a "script with visual change markers, SEO metadata, performance prediction, loop setup". `/youtube analyze` covers "funnel diagnosis, retention graph classification". Reference files: `retention-scripting-guide.md`, `shorts-playbook.md`, `analytics-guide.md`. MIT. 709 stars, 138 forks, 14 commits, labelled "Status: Beta", no releases. Optional YouTube API key, and OAuth via `fetch_video_analytics.py` for private analytics. — [GitHub](https://github.com/AgriciDaniel/claude-youtube); hook types per [search summary of README](https://github.com/AgriciDaniel/claude-youtube)
  - Usefulness: **Medium.** The "pattern interrupt every 60–90 s" rule is a long-form rule. For Shorts the useful parts are the idea of "visual change markers" inside the script and "loop setup". The OAuth analytics fetcher is a possible reference for `/evaluasi`.
- **yaxeen/storytelling-skills**: Claude Code skills built on six psychology "levers": curiosity gap ("Open a loop, don't close it"), emotional mirror, conflict engine (goal + obstacle), relatability, pattern and surprise (set an expectation, then break it), and three-act structure. Its skills include `storytelling-hooks` (short-form scripts/hooks for Reels, Shorts, TikTok; the "shared core"), `retention-audit` (diagnoses a video from its retention graph "zone by zone"), `channel-formula` (compares winners against flops), long-form YouTube, titles and thumbnails, carousels, email, and wireframes. MIT, © 2026 Muhammad Yasin. 22 stars, 1 fork, 12 commits. The description says "seven" skills but the README lists nine. — [GitHub](https://github.com/yaxeen/storytelling-skills)
  - Usefulness: **Medium.** It's small and new, but its lever taxonomy is a clean checklist for storytelling beats. The `channel-formula` idea (compare winners against flops) matches `/evaluasi`.
- **mohitagw15856/pm-claude-skills → `short-form-script`**: a timed template for 15–60 s: 0–3 s hook (bold caption plus a scroll-stopping visual), 3–8 s setup and stakes, 8–25 s for 1–3 payoff beats, 25–35 s recap and CTA. Length ~80–120 words for 30–45 s. "Never pad to fill time". At least one pattern interrupt. A single takeaway. Anti-patterns: slow intros, long-form structure squeezed into 30 s, multiple CTAs. Also ships a `youtube-script-writer` skill. The license and star count weren't visible on the SKILL.md page. — [SKILL.md](https://github.com/mohitagw15856/pm-claude-skills/blob/main/skills/short-form-script/SKILL.md); [youtube-script-writer](https://github.com/mohitagw15856/pm-claude-skills/blob/main/skills/youtube-script-writer/SKILL.md)
  - Usefulness: **Low–Medium.** It's generic and written for 30–45 s. The words-per-second implied by 80–120 words in 30–45 s (~2.7 wps) is a sanity check for `cek_naskah.py` targets.
- **sergebulaev/youtube-skills**: 9 skills: Title Optimizer, Description Writer, Hook Scripter ("the first 3 seconds of a Short", no intro, designed loop), Thumbnail Brief, Community Post, Content Planner, Repurposer, Channel Optimizer, Audience Insights (via the YouTube Data API). MIT. 90 stars, 21 forks, 60 commits. Publora (auto-upload) and Pixfaro (paid images) are optional upsells. — [GitHub](https://github.com/sergebulaev/youtube-skills)
  - Usefulness: **Low.** Marketing-oriented, with little on script structure.
- **vyralcontent/content-skills → `viral-youtube-shorts`**: Shorts-specific hooks and scripts, diagnosing flopping Shorts, linking Shorts to long-form. The directory page returned 403, so this is unverified beyond search snippets. — [mcpservers.org listing](https://mcpservers.org/agent-skills/vyralcontent/viral-youtube-shorts); [vibeindex collection](https://vibeindex.ai/collection/vyralcontent/content-skills)
- **Other script skills found only on marketplaces (not verified on GitHub):** gtmagents `scriptwriting` (5-part hook, problem, solution story, proof, CTA: a marketing structure) — [claudemarketplaces](https://claudemarketplaces.com/skills/gtmagents/gtm-agents/scriptwriting). AbsolutelySkilled `video-scriptwriting` ("scripts that translate directly into code-driven video production") — [openskillindex](https://openskillindex.com/skills/absolutelyskilled-absolutelyskilled-video-scriptwriting). sanky369 `remotion-script-writer` — [claudemarketplaces](https://claudemarketplaces.com/skills/sanky369/vibe-building-skills/remotion-script-writer). mamba-mental `script-writer` — [skills.sh](https://skills.sh/mamba-mental/agent-skill-manager/script-writer). A creator guide warns that among thousands of such skills on GitHub "most are thin wrappers or abandoned experiments" — [claudecodehq](https://claudecodehq.com/blog/claude-skills-video-creators).

**B. Full faceless-Shorts pipelines driven by Claude Code (closest analogues to this studio)**

- **hassancs91/claude-faceless-shorts-creator**: "A faceless YouTube-Shorts factory you drive with Claude Code." Its beat grammar is **HOOK → SETUP → QUIZ → REVEAL → TWIST → seamless LOOP**. "frame 0 = the thumbnail". frame-0 == last-frame loops. No "dated engagement-CTA" outros. The pipeline goes topic → `script.md` + `beats.json` → Remotion TSX visuals → Claude renders PNG frames at phone scale for self-review → ElevenLabs per-line voice with per-word timestamps for captions → `sfx-plan.json` + `mix_sfx.py`. Includes 12 complete example shorts (script, beats contract, SFX cue sheet) and a `brand.md` style contract. MIT. 340 stars, 125 forks, **5 commits**. Built around ~40 s shorts, with no word-count rules stated. The README has promotional links to the author's paid guides. — [GitHub](https://github.com/hassancs91/claude-faceless-shorts-creator); [author guide](https://learnwithhasan.com/guide/how-to-make-faceless-youtube-shorts-with-claude-code/)
  - Usefulness: **High (as a comparison).** It is architecturally almost identical to this studio (beats contract, word-exact TTS timing, render-and-look QA, brand contract). The QUIZ/REVEAL/TWIST/LOOP beat grammar and "frame 0 = thumbnail" are the ideas most worth stealing. Its 12 example `beats.json` files are a ready corpus of beat sheets to compare with the series formats.
- **Claude animated shorts skill (Remotion + three.js), "2.2K stars"**: reported by an aggregator blog. The repo name and license weren't verified. — [explainx.ai](https://explainx.ai/blog/claude-animated-shorts-remotion-threejs-agent-skill-github-trending-guide-2026). Treat as unverified hype.

**C. Older "one-click" generators (script prompt + stock footage)**

- **harry0703/MoneyPrinterTurbo**: MIT Python app. Topic → LLM script → stock media → subtitles → BGM → render. Any OpenAI-compatible LLM or Ollama. Batch mode and REST API. Star counts disagree across aggregators (~49.6k, >53k, ~84k). — [verdent.ai guide](https://www.verdent.ai/guides/moneyprinterturbo-github); [sourcepulse](https://www.sourcepulse.org/projects/1843149); [ecosyste.ms](https://awesome.ecosyste.ms/projects/github.com%2Fharry0703%2Fmoneyprinterturbo)
- **ShortGPT**: listed as an MIT "framework" with ~7.4k stars in a comparison table. Its repo page wasn't retrieved. — [verdent.ai comparison](https://www.verdent.ai/guides/moneyprinterturbo-github)
- **YILS-LIN/short-video-factory**: another generator, seen only in a listing. — [sourcepulse](https://www.sourcepulse.org/projects/12048161)
  - Usefulness: **Low.** These are stock-footage slideshow generators with a single generic "write a script about X" prompt. They have no beat structure or quality checks better than the studio's own.

**D. Curated lists**

- **zhuyansen/awesome-claude-video-skills**: a curated list of open-source video skills and toolkits for Claude Code and Codex. Aggregators say it covers "180 repositories grouped by type and security-graded". Not fetched directly. — [skillsllm listing](https://skillsllm.com/skill/awesome-claude-video-skills); [opentools.ai](https://opentools.ai/resources/awesome-claude-video-skills)
- **wilwaldon/Claude-Code-Video-Toolkit**: another video-skill collection. — [GitHub](https://github.com/wilwaldon/Claude-Code-Video-Toolkit)
- Usefulness: **Medium** for discovering new repos. Security grading is useful given the "untrusted internet files" rule.

### Inferences
- The structures converge across repos: hook ≤3 s → setup/stakes → 1–3 payoff beats with a visual change per beat → twist/reveal → loop rather than CTA. The studio's series formats likely already cover this. The new ideas are (a) **QUIZ/REVEAL/TWIST** as named beats, (b) **frame 0 doubling as the thumbnail**, (c) **a loop line that flows back into the hook**, (d) **visual-change markers inside the script**.
- The only repo with machine-checkable hook scoring (Jakeschincariol) admits it cannot tell a creator's hits from their misses. That supports keeping `cek_naskah.py` focused on rule compliance (length, clarity, hook presence) rather than "virality prediction".
- Nearly all of these are English-only and assume a talking head or long-form channel. Nothing targets 60–90 s Indonesian educational storytelling, so the studio's own skills remain the better base. Mine these repos for rule ideas only.

### Gaps
- Last-commit dates weren't visible for any repo. Activity in 2025–2026 is inferred from the "© 2026" note (yaxeen) and from the general timing of Claude Skills (late 2025), not confirmed.
- I didn't read the actual contents of `hooks.json` (21 formulas), `retention-scripting-guide.md`, `shorts-playbook.md` or the yaxeen `storytelling-hooks/SKILL.md`. A follow-up read is needed to extract the exact formulas.
- I found no CrewAI, LangChain or Cursor-rules repos dedicated to short-form scripts in this pass. The search budget went to Claude skills.

---

## Q2. Open-source tools for retention analysis (retention curves, transcript-based hook scoring, pacing, words-per-second, caption density, pattern-interrupt detection)

### Takeaway
No mature, standalone open-source "retention analyser" library exists. What exists: (1) small Claude-skill scripts that read a YouTube Studio retention CSV and point at drop-off seconds; (2) MCP servers and OAuth fetchers that pull the private retention graph through the YouTube Analytics API; (3) subtitle QA scripts that measure characters per second. Pattern-interrupt detection and pacing analysis from video don't exist as open-source tools. The studio would have to build them, e.g. scene-change timestamps from its own HyperFrames timeline.

### Cited Findings
- **Jakeschincariol `retention.py` / `/yt-retention`**: reads `retention.csv` (a YouTube Studio export) and shows "the exact second people left and what you were saying when they did". It names "hook leak, cliffs, the slide". Its `deadair.py` finds dead air, filler and retakes from a transcript. Stdlib Python, MIT. — [GitHub](https://github.com/Jakeschincariol/youtube-agent-skill)
- **yaxeen `retention-audit` skill**: diagnoses a video "from its retention graph, zone by zone". Prompt-only. MIT. — [GitHub](https://github.com/yaxeen/storytelling-skills)
- **AgriciDaniel `/youtube analyze`**: "retention graph classification" plus funnel diagnosis. `fetch_video_analytics.py` gets private analytics via OAuth. `fetch_channel_data.py` costs ~16 quota units against the 10k/day quota. Manual data input is supported. MIT. — [GitHub](https://github.com/AgriciDaniel/claude-youtube)
- **ChezyName/YouTube-MCP**: a local read-only MCP server. Its tools include `get_video_transcript` (public, timestamped), `get_channel_analytics` (views, watch time, AVD, CTR…), and `get_video_analytics` (private, **includes a retention graph**). It needs a Google Cloud project with the YouTube Data and Analytics APIs, plus an OAuth client and refresh token, stored in a local `config.json`. MIT. **3 stars**, 50 commits. TikTok support is on the roadmap. — [GitHub](https://github.com/ChezyName/YouTube-MCP); [Reddit mention](https://reddit.sentinel-team.org/posts/1tgqesv/snapshots/2026-05-23T02%3A20%3A04.239191Z)
- **vidIQ Retention Analysis skill**: labelled "Open source" (source at `github.com/vid-io/vidiq-mcp`, `skills/vidiq-retention-analysis/SKILL.md`). It combines retention data, transcript, comments and "watched scenes", and returns findings with deltas, hypotheses with confidence levels, and a next experiment. **Requires a vidIQ account (it uses credits) and the vidIQ MCP**, so it is open-source prompt glue around a commercial API. License not stated. — [vidIQ page](https://vidiq.com/agent-skills/vidiq-retention-analysis/)
- **YTAnalytics (R package)**: includes `video_audience_retention()` for retention ratios via the API. — [rdocumentation](https://www.rdocumentation.org/packages/YTAnalytics/versions/0.2.1)
- **Generic YouTube analysis repos** (jmrashed/youtube-channel-analysis, dineshram0212/youtube-analysis, etc.) cover views, likes and engagement, not retention curves. — [ecosyste.ms youtube-analytics topic](https://repos.ecosyste.ms/hosts/GitHub/topics/youtube-analytics); [jmrashed](https://awesome.ecosyste.ms/projects/github.com%2Fjmrashed%2Fyoutube-channel-analysis)
- **Pacing / reading speed**: no dedicated words-per-second GitHub repo turned up. The closest is a skill with `scripts/check_subtitles.py` (stdlib, SRT/WebVTT). It checks reading speed with a default of **17 characters/second ≈ 160–180 wpm in English**, plus line length, gaps and timing. Its repo URL wasn't shown in the results. Common streaming QA limits are **20 CPS and 42 characters per line**. Other options are hosted web tools (stt.ai, elysiatools), not OSS. — [stt.ai reading-speed](https://stt.ai/tools/reading-speed/); [elysiatools auditor](https://elysiatools.com/en/docs/subtitle-reading-speed-localization-auditor); [macparakeet tool](https://macparakeet-website.pages.dev/tools/subtitle-character-count)
- **Hooks from transcripts (commercial, not OSS)**: Apify "TikTok Video Hook Analyse" actor, ShortsIntel hook benchmarks, Virlo "Hook Intelligence" API. — [Apify](https://apify.com/linen_snack/tiktok-video-hook-analyse); [ShortsIntel](https://www.shortsintel.com/guides/video-transcripts-for-hook-analysis); [Virlo docs](https://dev.virlo.ai/docs/hooks)

### Inferences
- The studio already has word-exact TTS timestamps from ElevenLabs. So words-per-second, CPS per caption, gap length and "seconds between visual changes" are trivial to compute in-house from `script.json` plus the HyperFrames timeline, and more accurate than any external tool. Adding a pacing check (wps per sentence, max seconds without a scene/visual change, hook word count ≤ N within the first 3 s) to `cek_naskah.py` or the QA step would close the gap that no OSS tool fills.
- For `/evaluasi`, the cheapest route is the Jakeschincariol pattern: parse the YouTube Studio retention CSV export and join drop-off seconds to the `script.json` sentence timings. No OAuth needed. ChezyName/YouTube-MCP or AgriciDaniel's OAuth fetcher only make sense if automation is worth a Google Cloud OAuth setup. Note the machine-setup memory: there's no `gh`, and the honest-UA rules apply.
- TikTok, Instagram and Facebook retention curves have no open-source fetchers. Manual entry stays the norm there.

### Gaps
- I couldn't confirm the GitHub URL or license of the `check_subtitles.py` skill.
- I found no open-source "pattern interrupt detector" (scene-cut or visual-change density vs retention). Only claims in commercial blogs.
- I didn't verify whether `vid-io/vidiq-mcp` has a LICENSE file.

---

## Q3. Claude Code skills / Anthropic agent skills / MCP servers for scriptwriting, storytelling, YouTube content strategy (marketplaces)

### Takeaway
Skill marketplaces (skills.sh, skillsmp.com, claudemarketplaces.com, openskillindex, agentskill.sh, claudskills.com, awesomeskills.dev) list dozens of "video-script" skills. The verifiable, substantive ones on GitHub are the repos in Q1 plus two MCP servers (ChezyName/YouTube-MCP, vidIQ MCP). Marketplace listings are mostly mirrors, with little quality control.

### Cited Findings
- Script and video skill listings: claudskills.com `video-script` and `video-scriptwriting` — [1](https://claudskills.com/skills/video-script/), [2](https://claudskills.com/skills/video-scriptwriting/). agentskill.sh content-media category — [link](https://agentskill.sh/for/content-media). skillsmp ootto-ai `claude-content-skills` — [link](https://skillsmp.com/ar/creators/ootto-ai/claude-content-skills). aradotso `ai-content-pipeline-automation` — [link](https://claudemarketplaces.com/skills/aradotso/marketing-skills/ai-content-pipeline-automation). wells1137 `media-skills` — [link](https://www.awesomeskills.dev/de/skill/wells1137-media-skills). kkoppenhaver `cc-skills` — [GitHub](https://github.com/kkoppenhaver/cc-skills).
- A creator-press overview lists free GitHub skills for scripting, clipping (Louise de Sadeleer's "Cut Video", "Clipify") and captioning. — [ascendants.in](https://ascendants.in/spotlight/free-github-claude-ai-skills-instagram-youtube-creators/)
- The Skillselion MCP serves "thousands of ranked skills" on demand, including openclaudia `youtube-analytics`. — [skillselion](https://skillselion.com/skills/openclaudia/openclaudia-skills/youtube-analytics)
- MCP servers with YouTube analytics: ChezyName/YouTube-MCP (MIT, OAuth, retention graph) — [GitHub](https://github.com/ChezyName/YouTube-MCP). vidIQ MCP (commercial account required) — [vidIQ](https://vidiq.com/agent-skills/vidiq-retention-analysis/).
- Quality warning: "most are thin wrappers or abandoned experiments". — [claudecodehq](https://claudecodehq.com/blog/claude-skills-video-creators)

### Inferences
- The studio's own skill set (`/cari-topik` → `/riset-topik` → `/naskah` → `/evaluasi` with a machine checker per stage) is more complete than any public skill pack found, because those packs don't tie claims to sources, don't enforce bilingual output, and only Jakeschincariol ships checks. The best use of public skills is borrowing vocabulary and rules: hook formula lists, beat names, retention-diagnosis terms.
- Per the CLAUDE.md rule about untrusted internet files: if any skill is adopted, copy its *rules* into the studio's own SKILL.md files rather than installing third-party skills with executable scripts.

### Gaps
- I couldn't fetch skillsmp or claudemarketplaces pages to check install counts or ratings for script skills. Popularity on marketplaces is unknown.

---

## Q4. Open-source readability / structure analysers usable for Indonesian and English narration

### Takeaway
English is well served (textstat, MIT, 1.4k stars). Indonesian has no mature library. `textstat_id` (MIT, a 2025 single-maintainer burst) and `ReadabilityLola` are tiny and unproven. The research literature points to an adapted **Gunning Fog** as the most-used formula for Indonesian (~75% agreement with cloze tests in one study), and notes that Flesch-Kincaid does not transfer well to Indonesian. For spoken narration, the studio's existing metrics (words per sentence, words per second, banned or long words) are more relevant than school-grade formulas.

### Cited Findings
- **textstat/textstat** (Python): MIT, 1.4k stars, 193 forks, 502 commits. Language-aware via `set_lang()` ("used for syllable calculation and to choose variant of the formula"). Its language table covers en, de, es, fr, it, nl, pl, ru. **Indonesian is not listed.** Includes Flesch Reading Ease, Gunning Fog (with language variants), and language-specific formulas (Fernández-Huerta, Szigriszt-Pazos, Gulpease, Osman, Wiener Sachtextformel). — [GitHub](https://github.com/textstat/textstat)
- **textstat_id** (Python, PyPI `textstat-id`): MIT, by rifqanzalbina. Features: word frequency, sentence/word/character counts, **detection of non-standard Indonesian words** (kata tidak baku), keyword extraction, and `hitung_keterbacaan()` readability (formula not documented). Versions 0.0.1–0.0.7 were all published 18–20 March 2025, with nothing after. Repo at github.com/rifqanzalbina/textstat_id. — [PyPI](https://pypi.org/project/textstat-id/0.0.3/)
  - **Abandonment flag:** a three-day release burst, then silence. The non-standard-word detector is the only possibly useful piece, e.g. a check for informal words in the ID narration.
- **ReadabilityLola** (PyPI): claims readability scores for "local languages including Bahasa, Hindi, Arabic". Only 0.0.1, no documented formula. — [PyPI](https://pypi.org/project/ReadabilityLola)
- Research: a Gunning Fog Index implementation for Indonesian reading tests in Python reported ~75% accuracy against a cloze test. Another study says Flesch-Kincaid "cannot account for the unique syntactic and lexical characteristics of Indonesian". — [JATIKOM (UPI)](https://ejournal.upi.edu/index.php/JATIKOM/article/download/25143/pdf); [Pedagogy (Undikma)](https://e-journal.undikma.ac.id/index.php/pedagogy/article/download/14983/7019); [Telkom Univ. thesis, Indonesian textbook readability](https://repositori.telkomuniversity.ac.id/pustaka/files/198498/abstraksi/text-readability-analysis-for-indonesian-school-textbook.pdf)

### Inferences
- Gunning Fog only needs sentence length plus the share of "complex" (≥3-syllable) words. Indonesian syllabification is very regular (one vowel nucleus per syllable, apart from diphthongs ai/au/oi), so a few lines in `cek_naskah.py` would give an Indonesian Fog-style score without a dependency. This is an inference and the thresholds would need calibration against the studio's own approved scripts.
- For EN narration, textstat's `flesch_reading_ease` and `gunning_fog` could run directly, but they measure reading, not listening. The words-per-second and max-words-per-sentence rules matter more for TTS narration.

### Gaps
- I didn't find the formula inside `textstat_id.hitung_keterbacaan`. The GitHub repo wasn't fetched.
- I found no open-source Indonesian readability tool validated on *spoken* or *narration* text.

---

## Q5. Open datasets of short-form hooks/scripts with performance data

### Takeaway
Two usable open datasets exist: **benxh/tiktok-hooks-finetune** (MIT, ~46.6k TikTok text hooks with views, likes, comments, shares and an outlier multiplier, plus categories) and **behavior-in-the-wild/content-behavior-corpus** (MIT, ~24.6k YouTube videos with Whisper transcripts and word timestamps, per-segment replay scores, views and likes; ICLR 2024). Neither is Indonesian-specific or limited to faceless or educational content, and neither has real retention curves. They suit calibration ideas, not direct scoring.

### Cited Findings
- **benxh/tiktok-hooks-finetune** (Hugging Face): ~46.6k rows. 19 columns including `text_hook`, `caption`, `length`, `views`, `likes`, `comments`, `shares`, `outlier_multiplier`, `main_category` (24), `subcategory` (153), `text_hook_lang`, `uploaded_at`, plus chat-format fine-tune fields. Views range from 11 to ~216M. Latest sample upload 2025-01-26. MIT. Hook-extraction method undocumented. Samples suggest `text_hook` is the on-screen opening text. It has an `ad_link` field, so it may contain ads. — [HF dataset](https://huggingface.co/datasets/benxh/tiktok-hooks-finetune); [README](https://huggingface.co/datasets/benxh/tiktok-hooks-finetune/blob/main/README.md)
- **behavior-in-the-wild/content-behavior-corpus**: ~24.6k YouTube videos (22.6k train / 2.03k test), English, ~135 MB parquet. Fields: `asr_raw`/`asr_grouped` (Whisper-medium, word-level timestamps), `ocr` (PaddleOCR on-screen text per segment), BLIP-2 scene captions, **`replay_graphs`** (per-segment replay scores 0–1, a proxy for engagement over the timeline), likes, views, metadata, channel subscribers. MIT. Paper: Khandelwal et al., arXiv 2309.00359 (ICLR 2024). — [HF dataset](https://huggingface.co/datasets/behavior-in-the-wild/content-behavior-corpus)
- **Gopher-Lab/TikTok_Hottest_Video_Transcript_Example**: a small transcript sample. Its card lists viral-hook discovery as a use case. Schema not confirmed. — [HF](https://huggingface.co/datasets/Gopher-Lab/TikTok_Hottest_Video_Transcript_Example/tree/main)
- **epiper/TikTok-10M**: a very large TikTok metadata collection. Fields not confirmed. — [HF](https://huggingface.co/datasets/epiper/TikTok-10M)
- **Shofo/shofo-talking-head-en**: ~10k talking-head clips with time-aligned transcripts, gated. Engagement metrics not mentioned. Not relevant for faceless content. — [HF](https://huggingface.co/datasets/Shofo/shofo-talking-head-en)
- An academic dataset of ~35k Brazilian TikTok and YouTube Shorts with engagement statistics (BraSNAM). — [SBC paper PDF](https://sol.sbc.org.br/index.php/brasnam/article/download/36386/36173). Seen via search summary only.
- Paper: "Understanding Virality: A Rubric based Vision-Language Model Framework for Short-Form Edutainment Evaluation" (arXiv 2512.21402), directly about rubric scoring of short *edutainment*. Not read in full. — [arXiv](https://arxiv.org/html/2512.21402v1)
- Caution on transfer: ShortsIntel warns that its TikTok hook benchmarks are too narrow to extend to YouTube Shorts. — [ShortsIntel](https://www.shortsintel.com/statistics/tiktok-hook-benchmarks)
- Vendor "big data" claims (e.g. "13.5M clips" from Opus, "2.4M TikToks" from revid) are marketing studies, not open data. — [Opus](https://www.opus.pro/blog/anatomy-of-a-viral-tiktok-2026); [revid](https://www.revid.ai/case-studies)

### Inferences
- benxh/tiktok-hooks-finetune could be filtered to education or science categories and, via `text_hook_lang`, to Indonesian rows if any exist. Comparing hook length or patterns between high-`outlier_multiplier` and low rows would give a weak prior for the hook bank. Views on TikTok are noisy and depend on the account, which is why `outlier_multiplier` (performance relative to the account) is the better target.
- The content-behavior-corpus replay graphs plus word-timestamped transcripts are the only open data linking *what was said at second t* to *viewer behaviour at second t*. That is conceptually what the studio wants for hook and pacing rules, but it covers long-form and mixed YouTube, not Shorts.
- The arXiv 2512.21402 edutainment rubric paper is worth a dedicated read. It may validate or extend the studio's 29-point topic rubric with a visual-content rubric.

### Gaps
- I found no open dataset of Indonesian short-form scripts with performance data.
- I found no open dataset with actual audience-retention curves for Shorts or TikTok. Platforms don't expose them publicly.
- I didn't check the dataset licenses against the TikTok and YouTube terms. MIT on the card doesn't settle the rights to the scraped content.
