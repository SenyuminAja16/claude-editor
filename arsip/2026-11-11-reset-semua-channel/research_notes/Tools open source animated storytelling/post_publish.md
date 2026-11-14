# Post-production, Localization, Publishing & Analytics Tools for a Faceless ID/EN Shorts Channel (as of 2026-11-06)

Context: HyperFrames (HTML to MP4) local render on Linux (RTX 3050 Ti 4 GB, 14 GB RAM); captions come from TTS word timings; weekly batch, then review, then schedule; commercial use; same video in Bahasa Indonesia + English to TikTok, YouTube Shorts, IG Reels, FB Reels.

GitHub license/activity snapshot pulled from the GitHub REST API on 2026-11-06 (`api.github.com/repos/{owner}/{repo}`, fields `license.spdx_id`, `stargazers_count`, `pushed_at`, `archived`). These are cited below as "[GitHub API]" with a link to the repo.

## Subtitles/captions: alignment tools and platform-native SRT/VTT

### Takeaway
The channel already has exact TTS word timings, so it doesn't need ASR to make captions. It can write SRT/VTT straight from those timings, and use WhisperX (BSD-2) or faster-whisper (MIT) only as an optional QA check that the spoken audio matches the script. Avoid whisper-timestamped (AGPL-3.0). stable-ts (MIT) was archived in 2026. Upload a native SRT on YouTube through `captions.insert`, which costs 400 quota units. The claim that native captions boost reach comes mostly from vendor blogs and isn't confirmed by YouTube.

### Cited Findings
- WhisperX: BSD-2-Clause, about 25.1k stars, last push 2026-10-22, not archived. Permissive and fine for commercial use — [GitHub API: m-bain/whisperX](https://github.com/m-bain/whisperX)
- faster-whisper (CTranslate2 backend, a good fit for 4 GB VRAM): MIT, about 26.5k stars, last push 2026-11-02 — [GitHub API: SYSTRAN/faster-whisper](https://github.com/SYSTRAN/faster-whisper)
- stable-ts: MIT, but **archived = True** (last push 2026-05-30). Unmaintained, so a risk to build on — [GitHub API: jianfch/stable-ts](https://github.com/jianfch/stable-ts)
- whisper-timestamped: **AGPL-3.0**. It's copyleft, so it's only safe if it runs as an internal tool that is never distributed or offered as a network service, and it's best avoided — [GitHub API: linto-ai/whisper-timestamped](https://github.com/linto-ai/whisper-timestamped)
- whisper-asr-webservice (self-hosted HTTP wrapper around Whisper/faster-whisper/WhisperX): MIT, last push 2026-10-01 — [GitHub API: ahmetoner/whisper-asr-webservice](https://github.com/ahmetoner/whisper-asr-webservice)
- YouTube Data API `captions.insert` costs **400 units** per call, and `thumbnails.set` costs 50 units. Both come out of the general 10,000-units/day pool — [YouTube Data API quota cost doc](https://developers.google.com/youtube/v3/determine_quota_cost)
- YouTube Studio supports uploading SRT for Shorts (Subtitles, then add language, then upload file with timing) — [checksub](https://checksub.com/blog/add-subtitles-youtube-shorts); [subanana](https://subanana.com/en/blog/how-to-add-subtitles-youtube-shorts) (both vendor blogs)
- Claims that YouTube indexes uploaded subtitle text for search come from captioning vendors. A search-discovery explainer notes that YouTube's official documentation describes ranking as driven by relevance, engagement and contextual signals, not captions specifically — [speakai (vendor)](https://speakai.co/upload-srt-file-to-youtube/); [social-searcher](https://www.social-searcher.com/2026/03/13/youtube-shorts-search-discovery)

### Inferences
- Recommended order: (1) write SRT/VTT from the TTS word timings with a small script (no ML, exact sync); (2) optionally run faster-whisper or WhisperX on the final MP4 as an automatic QA check that flags a high word error rate against the script, which would point to a TTS glitch; (3) upload the SRT to YouTube with `captions.insert` (400 units, about 24 per day inside the 10k pool, plenty for weekly batches). For TikTok/IG/FB, burned-in captions (already rendered by HyperFrames) are the main path. Turn off the platform's auto-captions toggle, or skip it, to avoid double captions.
- For bilingual output, a separate ID and EN render (each with its own burned captions) is simpler and safer than uploading one video with two caption tracks. YouTube can also take the other language as an extra caption track on each upload.
- WhisperX alignment uses per-language wav2vec2 models, and their licenses may differ from WhisperX's BSD-2 license. Check the specific Indonesian/English alignment checkpoint before any commercial use.

### Gaps
- No official YouTube or TikTok statement found that native (uploaded) captions improve reach or recommendation. Treat it as unproven.
- No sources found on how TikTok's auto-captions or uploaded captions affect TikTok search/SEO (the search returned nothing relevant).
- Didn't verify whether the TikTok Content Posting API or the IG/FB Reels APIs accept a caption-file upload. I found no evidence that they do, so burned-in captions look like the only reliable path there.

## Translation/localization ID↔EN (MT models and dubbing pipelines)

### Takeaway
NLLB-200 is **CC-BY-NC-4.0 (non-commercial), so don't use it**. MADLAD-400 (Apache-2.0) is the commercially safe open model, but it's 3B parameters and its card says it hasn't been assessed for production. For short scripts plus on-screen text, using Claude (or another LLM) with human review is the practical choice. The open-source dubbing suites are pyVideoTrans (GPL-3.0), SoniTranslate (Apache-2.0) and ViDubb (Apache-2.0, small and stale). They're mostly redundant here, because the channel can simply run its own TTS on the translated script and re-render.

### Cited Findings
- NLLB-200 checkpoints on Hugging Face are licensed **cc-by-nc-4.0**. Users have asked on HF whether commercial use is allowed, and I found no answer granting it — [HF: facebook/nllb-200-distilled-600M tree](https://huggingface.co/facebook/nllb-200-distilled-600M/tree/main); [HF discussion](https://huggingface.co/facebook/nllb-200-distilled-600M/discussions/34); [UNESCO space discussion](https://huggingface.co/spaces/UNESCO/nllb/discussions/12)
- MADLAD-400-3B-MT: **Apache 2.0**, 3B params, about 11.8 GB in F32 (a community GGUF quant is about 1.65 GB). It covers 400+ languages but was evaluated on only 204. The card says the research models "have not been assessed for production usecases," and warns that web-crawled training data can produce offensive or low-quality output — [HF model card google/madlad400-3b-mt](https://huggingface.co/google/madlad400-3b-mt)
- Opus-MT (Helsinki-NLP) tooling repo: MIT, last push 2026-02-23 — [GitHub API: Helsinki-NLP/Opus-MT](https://github.com/Helsinki-NLP/Opus-MT)
- fairseq, the NLLB codebase: MIT, but **archived** (last push 2025-09-30). The code license doesn't override the NC license on the model weights — [GitHub API: facebookresearch/fairseq](https://github.com/facebookresearch/fairseq)
- pyVideoTrans (translate + dub + subtitle suite): **GPL-3.0**, about 19.7k stars, very active (pushed 2026-11-06) — [GitHub API: jianchang512/pyvideotrans](https://github.com/jianchang512/pyvideotrans)
- SoniTranslate: Apache-2.0, about 1.4k stars, last push 2026-08-29 — [GitHub API: R3gm/SoniTranslate](https://github.com/R3gm/SoniTranslate)
- ViDubb: Apache-2.0, 135 stars, last push 2025-07-23 (stale) — [GitHub API: medahmedkrichen/ViDubb](https://github.com/medahmedkrichen/ViDubb)

### Inferences
- GPL-3.0 (pyVideoTrans) is fine to *use* internally for commercial video production. The copyleft only kicks in if you distribute modified code. The videos themselves aren't affected. Even so, these suites bundle many third-party models (TTS voices, separation, ASR) that have their own licenses, some of them non-commercial. Each voice/model would need checking, which is a big reason to skip them.
- Recommended flow: write the master script in ID (or EN), then have Claude translate it with a glossary of fixed terms (Islamic terminology, names, transliteration rules like "Rasulullah ﷺ"), then review by a human fluent in both languages, then run TTS separately per language, then render HyperFrames per language. Translate the on-screen text strings through the same glossary pass. Store the strings in a per-language JSON that the HyperFrames template reads.
- MADLAD-400 3B in F32 won't fit in 4 GB of VRAM. It would need the quantized GGUF or CPU inference, and it's slow and lower quality than an LLM for idiomatic narrative. Use it only if fully offline translation is a requirement.
- Opus-MT models on HF are usually CC-BY-4.0 (commercial use allowed with attribution), but I didn't verify the specific id-en/en-id checkpoints this session.

### Gaps
- Didn't confirm the license of the specific Opus-MT `opus-mt-id-en` / `opus-mt-en-id` checkpoints.
- No benchmark found comparing ID↔EN quality across MADLAD, Opus-MT and LLMs.
- Didn't verify Claude API pricing or terms. Check with the claude-api reference before relying on them.

## Thumbnails/covers and 9:16 safe zones (2026)

### Takeaway
None of the platforms publishes official organic-post safe zones. The numbers come from ad specs and third-party measurements, and they conflict. A conservative universal rule for 1080x1920: keep critical text/faces inside about a 900x1400 centered box, with roughly 130 px clear at the top, 480+ px at the bottom and 150 px on the right. Reels/Shorts cover more of the bottom than TikTok. Build covers as a HyperFrames frame (or a still exported from it) with a safe-zone overlay PNG for review.

### Cited Findings
- Meta, Google and TikTok publish safe-zone resources mainly for ads, and those shouldn't be treated as permanent pixel rules for organic content — [reap.video](https://reap.video/blog/short-form-video-safe-zones)
- A safe-zone checker cites TikTok's ad API bottom boundary of about 483-484 px and says there is no published spec for organic posts — [bundle.social checker](https://bundle.social/tools/safe-zone-checker)
- TikTok margins by source: about 480 px bottom and 140 px right [reap.video](https://reap.video/blog/short-form-video-safe-zones); about 320 px bottom and 120 px right [socialync](https://www.socialync.io/tools/safe-zones/tiktok); about 130 px top, 480 px bottom and 150 px right, described as measured rather than published [adaptlypost](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide). These sources conflict.
- Reels bottom margin is given as about 670 px in one checker and about 310 px in another. Reels/Shorts cover more of the bottom of the frame than TikTok — [upload-post checker](https://www.upload-post.com/tools/safe-zone-checker/); [socialync Shorts](https://www.socialync.io/tools/safe-zones/youtube-shorts)
- Universal cross-platform safe box: 900x1400 centered in 1080x1920 per one guide, and about 856x1094 per another — [adaptlypost](https://adaptlypost.com/blog/social-media-safe-zones-2026-complete-guide); [kreatli guide (Jan 5, 2026)](https://kreatli-review-tool-front-e0w1yu8to-employee-management.vercel.app/guides/safe-zone-guide)
- YouTube Data API `thumbnails.set` = 50 units (custom thumbnails) — [YouTube quota cost doc](https://developers.google.com/youtube/v3/determine_quota_cost)
- Facebook Reels spec: 9:16, 1080x1920 recommended (540x960 minimum), 24-60 fps fixed, 3-90 s, H.264/H.265 (VP9/AV1 also supported), 4:2:0, closed GOP 2-5 s, progressive, AAC-LC 48 kHz stereo at 128 kbps or more — [Meta Reels Publishing API](https://developers.facebook.com/docs/video-api/guides/reels-publishing)

### Inferences
- Since HyperFrames is HTML, a safe-zone checker can just be a CSS overlay layer (toggled by a `?debug=safezones` flag) that draws the union of the TikTok/Reels/Shorts UI rectangles. That's cheaper and more accurate than any external tool. Add an automated check that asserts caption and title bounding boxes sit inside the conservative box.
- Covers: render a dedicated "cover frame" (big title in the upper-middle third) per language. TikTok/Reels let you pick a cover frame or upload a cover. Shorts thumbnails are only partly controllable, so put the strongest frame first or near the start.
- Free web safe-zone checkers (bundle.social, upload-post, socialync, revid) are fine for spot checks, but they're vendor marketing tools, and none is open source as far as I found.

### Gaps
- No official 2026 organic safe-zone spec found for any platform.
- No open-source thumbnail/cover generator surfaced that adds value over rendering the cover inside HyperFrames.
- Didn't verify the current YouTube Shorts custom-thumbnail support in the mobile vs. API upload flow.

## Publishing/scheduling: self-hosted schedulers, official APIs, unofficial uploaders

### Takeaway
**Big 2026 YouTube changes**: uploads from unverified API projects are **no longer locked to private** (Nov 2, 2026). Uploads now draw on their own bucket at **1 unit per call with a default limit of 100 uploads/day**, so YouTube automation through the official API is now easy. TikTok is still the bottleneck: unaudited Content Posting API clients can only post to **private** accounts (SELF_ONLY), so the app needs to pass TikTok's audit, or a person has to post TikTok manually or upload drafts. Instagram Reels needs a professional account and 100 API posts per 24h. Facebook Reels publishes to Pages only, at 30 per 24h, with native scheduling. **Postiz (AGPL-3.0, very active, about 41k stars)** is the best self-hosted scheduler. Mixpost's free Lite edition lacks TikTok/IG/YouTube. Unofficial uploaders (tiktok-uploader, instagrapi) carry account-ban/ToS risk and should be avoided for a commercial channel.

### Cited Findings
**YouTube Data API v3**
- 2026-11-02 revision: uploads with `videos.insert` from unverified API projects "are no longer restricted to private viewing mode," which reverses the 2020 policy that locked them to private until an audit. If `status.privacyStatus` is omitted, it defaults to public. Some uploads may still default to private based on creator account settings — [YouTube revision history](https://developers.google.com/youtube/v3/revision_history)
- 2025-12-04: the upload quota cost changed "from approximately 1600 units to approximately 100 units." 2026-06-01: `videos.insert` and `search.list` moved to their own quota buckets — [YouTube revision history](https://developers.google.com/youtube/v3/revision_history)
- The current quota doc says `videos.insert` costs **1 unit per call, with a separate default daily limit of 100 calls**, while other endpoints share 10,000 units/day — [YouTube quota cost doc](https://developers.google.com/youtube/v3/determine_quota_cost). Many third-party guides still cite 1,600 units, which is outdated — [Phyllo](https://www.getphyllo.com/post/is-the-youtube-api-free-in-2026-quota-limits-costs-when-to-pay); [Activepieces](https://www.activepieces.com/blog/youtube-api-quota-exceeded-how-to-fix-and-avoid-it)
- CLI uploaders: porjo/youtubeuploader (Go) is Apache-2.0, last push 2026-08-07 [GitHub API](https://github.com/porjo/youtubeuploader). tokland/youtube-upload has no detected license and was last pushed 2024-04 (stale, so avoid it) [GitHub API](https://github.com/tokland/youtube-upload)

**TikTok Content Posting API**
- "Unaudited clients can only post to private account." Error `unaudited_client_can_only_post_to_private_accounts` blocks publish at `/publish/content/init/`. An audit to verify ToS compliance is required to lift the visibility restriction — [TikTok for Developers: Content Posting API reference](https://developers.tiktok.com/docs/en/content-posting-api-reference-photo-post)
- Before the audit, Direct Post is limited to 5 users posting in a 24-hour window, those accounts must be private, and privacy is forced to SELF_ONLY — [Postiz TikTok provider docs](https://docs.postiz.com/self-host/providers/tiktok)
- Audit review reportedly takes several days to two weeks, and passing it doesn't make previously-private posts public — [adaptlypost (secondary)](https://adaptlypost.com/de/blog/why-does-my-app-need-approval-post-tiktok)

**Instagram Reels (Instagram Platform API)**
- Requires an Instagram **professional** account connected to a Facebook Page. If the Page requires Page Publishing Authorization (PPA), publishing is blocked until it's done. Permissions: `instagram_business_basic` + `instagram_business_content_publish` (Instagram Login), or `instagram_basic` + `instagram_content_publish` (+ `pages_read_engagement` for FB Login for Business). Needs Standard or Advanced Access — [Meta: IG content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing)
- Limit: **100 API-published posts per rolling 24 h** (the carousel section of the same page says 50, an internal conflict). The `video_url` must be publicly reachable when publishing, or use a resumable upload to `rupload.facebook.com` (FB Login for Business only). Containers expire after 24 h. Trial Reels are supported through `trial_params` — [Meta: IG content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing)

**Facebook Reels (Pages)**
- Publish to **Pages only** (not profiles). Permissions: `pages_show_list`, `pages_read_engagement`, `pages_manage_posts`. Limit: **30 API Reels per rolling 24 h**. Three-phase upload (start, then upload to `rupload.facebook.com` from a local file or `file_url`, then finish). Native scheduling via `video_state=SCHEDULED` + `scheduled_publish_time`, between 10 minutes and 29 days ahead. Has an `is_ai_generated` field (defaults to false) — [Meta Reels Publishing API](https://developers.facebook.com/docs/video-api/guides/reels-publishing)

**Self-hosted schedulers**
- Postiz: **AGPL-3.0**, about 41k stars, pushed 2026-11-06. Supports Instagram, YouTube, TikTok, Facebook, plus 20+ others ("28+ platforms"). Self-hosters must create their own developer apps per platform and get them approved (Meta/YouTube/TikTok "can take weeks"). Hosted and self-hosted versions are the same per the README — [GitHub: gitroomhq/postiz-app](https://github.com/gitroomhq/postiz-app); [Postiz self-hosting docs (Mintlify)](https://www.mintlify.com/gitroomhq/postiz-app/self-hosting/overview)
- Mixpost (Lite): MIT, last push 2026-03-16 [GitHub API](https://github.com/inovector/mixpost). Lite reportedly covers only Facebook Pages, X and Mastodon. Instagram/YouTube/TikTok need Pro (reportedly a $299 one-time license) — [Blotato comparison (competitor, low authority)](https://www.blotato.com/blog/mixpost-vs-postiz); [openapps.pro](https://openapps.pro/apps/mixpost). Not verified on mixpost.app.

**Unofficial uploaders**
- tiktok-uploader (Selenium/cookie-based): MIT, last push 2026-02-12 — [GitHub API](https://github.com/wkaisertexas/tiktok-uploader)
- TiktokAutoUploader: **AGPL-3.0**, pushed 2026-11-05 — [GitHub API](https://github.com/makiisthenes/TiktokAutoUploader)
- instagrapi (Instagram private API): MIT per README. The README itself calls private-API automation "fragile in production," says account trust, proxies, challenges and rate limits can change, says to "prefer official Instagram APIs" where they cover the use case, and describes it as "best suited for testing, research, and controlled internal automation." It pushes users to the paid HikerAPI, so the recommendation has a commercial angle. It supports Reels upload — [GitHub: subzeroid/instagrapi](https://github.com/subzeroid/instagrapi)

### Inferences
- Ranked publishing stack:
  1. **YouTube**: a direct official API script (google-api-python-client, or porjo/youtubeuploader). Set `privacyStatus=private` + `publishAt` for scheduling (the standard Data API pattern), upload the SRT with `captions.insert`, and set a thumbnail if wanted. With 100 uploads/day for free, this is fully automatable.
  2. **Facebook Reels**: official Reels API with `video_state=SCHEDULED`. Simple and supports native scheduling.
  3. **Instagram Reels**: official API. It needs the MP4 at a public URL (a short-lived presigned object-storage URL works) or a resumable upload. There's no native "schedule" in the publish call, so a scheduler (Postiz, or cron) has to fire at the publish time.
  4. **TikTok**: apply for the Content Posting API audit early. Until it passes, either post manually in the TikTok app (or the official TikTok Studio web uploader), or use the API's upload-to-inbox/draft flow and finish in the app. Don't use Selenium uploaders on the main commercial account.
  - **Postiz** can wrap all four in one calendar UI, which suits the "batch weekly, then review, then schedule" workflow. AGPL only matters if you modify Postiz and expose it to others. Running it unmodified for yourself is fine. It still needs your own approved developer apps, including the TikTok audit.
- Two languages: the simplest, lowest-risk setup is separate accounts/channels per language (or one channel with clear language labelling). Posting near-identical visuals twice to the same account may be treated as duplicate or unoriginal content. I didn't verify the platform policies on this.
- Self-hosted Meta/TikTok apps need a privacy-policy URL, an app review/audit demo video, and business verification in some cases. Budget weeks of lead time.
- The FB `is_ai_generated` flag (and the matching AI-content labels on other platforms) is relevant for AI-TTS/AI-image shorts. Decide on a consistent disclosure policy.

### Gaps
- Didn't fetch TikTok's official Content Posting API "Get Started"/audit-guidelines page for exact audit criteria, the video spec, or the current post-per-day limits for audited apps.
- Didn't verify whether TikTok's "upload as draft/inbox" (Upload API) path works for unaudited apps without the private restriction.
- Mixpost Lite/Pro platform list and pricing come only from third-party/competitor pages.
- No authoritative published ban rates for tiktok-uploader/instagrapi. The risk is inferred from the projects' own warnings and the platforms' general ToS against automated access (I didn't fetch the ToS text this session).
- Didn't verify YouTube's policy on uploading a second-language version of the same Short (reused/duplicate content) or YouTube's multi-language audio-track feature for Shorts.

## Analytics: cross-platform tracking and simple dashboards

### Takeaway
Official per-platform APIs exist: YouTube Analytics/Reporting APIs; TikTok Display API (`video.list` scope with `view_count`/`like_count` on your own public videos, but no time-series); Meta Insights for IG/FB. The cheapest workable setup is a weekly cron script that pulls per-video counters into SQLite/CSV, plus a simple dashboard (a spreadsheet, Metabase, or a static HTML page). Postiz also has built-in analytics, but I didn't verify its depth.

### Cited Findings
- TikTok video list/query endpoints need the `video.list` scope. VideoObject includes integer `view_count` and `like_count`. The list returns the user's public video posts sorted by create_time, paginated (max 20 per page per third-party connector docs). The v1 docs point to a newer v2 — [TikTok for Developers: video list](https://developers.tiktok.com/docs/en/tiktok-api-v1-video-list); [TikTok: video query](https://developers.tiktok.com/docs/en/tiktok-api-v1-video-query); [Workato connector](https://docs.workato.com/en/connectors/tiktok/list-records-action); [Knowi connector](https://docs.knowi.com/hc/en-us/articles/52573229203347-TikTok)
- Display API covers own-profile and public-video counters. Aggregate per-day analytics (impressions over time, demographics) require separate Business/Research APIs — [Knowi TikTok connector docs](https://docs.knowi.com/hc/en-us/articles/52573229203347-TikTok) (secondary)
- YouTube 2026-06-03 revision mentions a `videos.batchGetStats` method with a 10,000-unit default — [YouTube revision history](https://developers.google.com/youtube/v3/revision_history). `videos.list`/`channels.list` cost 1 unit — [Phyllo](https://www.getphyllo.com/post/is-the-youtube-api-free-in-2026-quota-limits-costs-when-to-pay)
- Published IG Reels report `media_type=VIDEO`. Use `media_product_type` to tell Reels apart in API results — [Meta: IG content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing)

### Inferences
- Minimal dashboard: one row per (video_id, language, platform, date), filled by a weekly script (YouTube Data API `videos.list` statistics for counters, plus the YouTube Analytics API for retention/watch time; TikTok Display API `video.list`; Meta Graph `/{media-id}/insights` and the Page video_reels insights). Join on a shared `content_id` that's stamped into each upload's description or kept in a local mapping file. That allows ID-vs-EN and cross-platform comparisons per story.
- TikTok's richest metrics (average watch time, traffic source) may only be available as manual exports from TikTok Studio unless the app gets Business API access. Plan a manual CSV export step.

### Gaps
- Didn't fetch the YouTube Analytics API docs (metrics like averageViewDuration, audienceWatchRatio for Shorts) or its quotas this session.
- Didn't fetch the Meta Insights API docs for Reels metrics (plays, reach, avg watch time) or the deprecations announced in 2025-2026.
- Didn't verify TikTok Display API v2 fields, or whether TikTok Studio offers CSV export.
- Didn't evaluate the depth of Postiz's analytics feature.

## QA/ops: loudness, validation, batch orchestration, asset management, calendar

### Takeaway
Use ffmpeg-normalize (EBU R128 two-pass, target about -14 LUFS integrated / -1 dBTP for social) and ffprobe-based spec assertions (1080x1920, 24-60 fps CFR, H.264 + AAC 48 kHz, duration 3-90 s so it fits FB's limits too) as automated gates after each render. Orchestrate weekly batches with a Makefile/Python script that loops over stories × languages, and keep assets in Git (+ Git LFS for audio/MP4) with a plain-text/Kanban content calendar.

### Cited Findings
- ffmpeg-normalize: GitHub reports license as NOASSERTION (the SPDX ID wasn't auto-detected). Active, last push 2026-10-14, about 1.5k stars — [GitHub API: slhck/ffmpeg-normalize](https://github.com/slhck/ffmpeg-normalize)
- Facebook Reels hard specs, a useful strictest-common-denominator validation target: 9:16; 1080x1920 recommended (540x960 minimum); fixed 24-60 fps; 3-90 s; H.264/H.265; 4:2:0; closed GOP 2-5 s; AAC-LC 48 kHz stereo at 128 kbps or more — [Meta Reels Publishing API](https://developers.facebook.com/docs/video-api/guides/reels-publishing)
- IG publishing requires the file at a publicly reachable URL at publish time (or a resumable upload) — [Meta: IG content publishing](https://developers.facebook.com/docs/instagram-platform/content-publishing)
- Related open-source short-video automation projects to borrow orchestration ideas from (both MIT): MoneyPrinterTurbo (about 140k stars, active) — [GitHub API](https://github.com/harry0703/MoneyPrinterTurbo); NarratoAI (about 11.7k stars, active) — [GitHub API](https://github.com/linyqh/NarratoAI)

### Inferences
- QA gate per output file (scriptable): run `ffprobe -show_streams -show_format -of json` and assert width/height/fps/codec/pix_fmt/duration/audio sample rate; then a loudness measure (ffmpeg `loudnorm` print or ffmpeg-normalize) with a pass/fail band; then a black-frame/silence check (ffmpeg `blackdetect`/`silencedetect`); then a caption-in-safe-zone assertion from the HyperFrames DOM; then optional Whisper WER vs. script.
- -14 LUFS is the commonly cited streaming/social target, but I didn't verify it from a platform source this session. TikTok/IG/FB don't publish loudness targets as far as I know.
- ffmpeg-normalize is widely understood to be MIT, but GitHub couldn't detect it. Read the LICENSE file before relying on that.
- Encode with `-r 30 -vsync cfr -g 60 -pix_fmt yuv420p -c:a aac -ar 48000 -b:a 192k` (or similar) to meet the FB closed-GOP/CFR rules. This also works for the other platforms.
- 4 GB VRAM: run faster-whisper QA (small/medium int8) after renders, not at the same time as rendering, to avoid OOM.
- Asset management: Git + Git LFS for audio/MP4, or keep final MP4s outside Git with only the sources versioned. A Markdown/CSV content calendar (story_id, lang, platform, scheduled_at, status, url) doubles as the mapping table for analytics. A Kanban board (GitHub Projects, or self-hosted Planka/Wekan) is optional. Postiz's calendar can be the scheduling source of truth.

### Gaps
- Didn't verify ffmpeg-normalize's LICENSE text, or the licenses for Planka/Wekan/Git LFS hosting quotas.
- No official loudness targets found for TikTok/IG/FB/YouTube Shorts.
- Didn't verify the TikTok and YouTube Shorts max duration/spec through the official API docs this session (YouTube Shorts now allow up to 3 minutes per common knowledge, unverified here).
