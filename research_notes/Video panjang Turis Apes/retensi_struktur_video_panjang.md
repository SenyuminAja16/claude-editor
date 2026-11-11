# Retention, structure and watch-time math for Turis Apes long-form (8–25 min) — official guidance, practitioner data, and a teardown of Indonesian faceless/animated long-form

Labels used: **[RESMI]** = YouTube/Google official; **[PRAKTISI]** = vendor/practitioner data or opinion; **[ALAT]** = measured by me with yt-dlp/ffmpeg on 2026-11-11 (raw data was in a scratch folder, deleted after analysis); **[ESTIMASI]** = my own arithmetic/inference. Date of research: 2026-11-11.

---

## 1. What official YouTube guidance and credible practitioner data say about long-form retention (hook, curves, AVD, length, mid-rolls, chapters, re-hooks, structure, CTR)

### Takeaway
YouTube officially measures the "Intro" as the share of viewers still watching at **30 s** and attributes a strong intro to the first 30 s matching the title/thumbnail promise; it says retention "generally tapers off" and advises moving the strongest content earlier. Practitioner data (AIR, 21,755 long videos from 2025) put **median APV at 30 % for 5–15 min videos (top quartile ≥41 %)** and **26 % for 15–60 min (top quartile ≥33 %)** — so longer videos lose percentage but gain absolute minutes. 8 min is the official mid-roll floor. There is no official "re-hook every 60–90 s" rule; that is practitioner lore, but my Indonesian heatmap data show replay peaks cluster at **reveal/payoff moments of an earlier open question**, which supports the open-loop principle.

### Cited Findings

**Hook / intro (first 30 s)**
- [RESMI] "Intro tells you what percentage of your audience still watched your video after the first 30 seconds." Advice: "Modify the first 30 seconds of your video and experiment with different styles"; a high Intro means the first 30 s "matched the viewer's expectation of the video's thumbnail and title." — [YouTube Help 9314415](https://support.google.com/youtube/answer/9314415?hl=en)
- [RESMI] Key-moments report types: *Top moments* ("almost no one dropped off"), *Spikes* ("rewatched or shared"), *Dips* (skipped/abandoned). If top moments occur late, "introduce compelling content earlier, since audience sizes usually shrink over a video's length." "Videos on YouTube generally taper off during the playback period." You can compare with "all YouTube videos of similar length" and with "typical retention" of your 10 latest videos of similar length. — [YouTube Help 9314415](https://support.google.com/youtube/answer/9314415?hl=en)
- [RESMI] Official Shorts→long-form guidance (from the companion monetisation research): make the first 5–10 s of a long video immediately pay off the Short's promise, no intro/logo. — [YouTube Blog, related-video traffic guide](https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/) (cited via `research_notes/Monetisasi YouTube Facebook Turis Apes/`; not re-fetched today)
- [PRAKTISI] MrBeast internal production guide (leaked 2024, believed written 2022): the first minute is where most viewers click off; its job is to prove the title/thumbnail promise; minutes 1–3 and 3–6 are the next critical phases ("hype to action", then the most exciting story content). Example quoted: "We lost 21 million viewers in the first minute," still above platform average. — [Gigazine summary](https://gigazine.net/gsc_news/en/20240917-mrbeast-youtube-production); [NetInfluencer](https://www.netinfluencer.com/mrbeast-productions-leaked-internal-document-rosanna-pansino/)
- [PRAKTISI] Hook-length advice is inconsistent across practitioner blogs (under 5 s, 15 s, or 30 s with "first 10 s prove the title is true with one real example"); none cite data. — [Outlierkit](https://outlierkit.com/resources/youtube-hooks-and-retention/); [Postly](https://postly.ai/youtube/hooks-and-intros)

**Typical retention / AVD benchmarks by length**
- [PRAKTISI] AIR Media-Tech, 21,755 long-form videos (>3 min, ≥1,000 views) from 302 partner channels, published 2025, YouTube Studio data. Median APV / top-25 % APV: **3–5 min 38 % / 46 %+; 5–15 min 30 % / 41 %+; 15–60 min 26 % / 33 %+; >60 min 17 % / 25 %+**. Example: a 10-min video median AVD 3:00, strong 4:06; 30-min video median 7:48, strong 9:54. — [AIR: watch time vs AVD vs APV](https://air.io/en/youtube-hacks/watch-time-vs-average-view-duration)
- [PRAKTISI] AIR case: an entertainment channel that standardised on 10–15 min raised avg length 10:04→12:35 and AVD 5:39→7:21 with APV ~56→58 % (Sept 2025). A gardening channel moving 20–25→25–30+ min: AVD 10:22→12:19, views −9 %, watch time +7.6 %. A kids' channel's 28+ min compilations held only 8–12 % APV vs 26 % median; shorter compilations raised APV to 16–22 % and recommended-traffic share 67→75 %. — [AIR](https://air.io/en/youtube-hacks/watch-time-vs-average-view-duration)
- [PRAKTISI] vidIQ suggests ~30 % APV is normal for most long-form; other blogs claim 35–60 % — numbers conflict and are not methodologically documented. — [vidIQ](https://vidiq.com/blog/post/increase-audience-retention-youtube/); summary in search results
- [PRAKTISI] Retention Rabbit "average 23.7 % retention, educational how-to 42.1 %" (10,000+ videos) — methodology/date unverifiable. — via [TubeLab](https://tubelab.net/blog/youtube-audience-retention)

**Optimal length (watch hours vs retention)**
- [PRAKTISI] AIR "ideal length by niche" (18,080 English channels, 4.54 M videos, 2025–Q1 2026; metric = engagement rate (likes+comments)/views, correlational): across Science/Tech, Travel and Entertainment, **10–20 min generally beats 5–10 min**, and **20–30 min edges 10–20 min at the smallest tier (100K–1M monthly views)** for Travel (4.22 % vs 3.89 %) and Tech (4.18 % vs 4.00 %). No Education/History data; smallest tier is 100K monthly views, so nothing for brand-new channels. — [AIR ideal length](https://air.io/en/audience-growth/ideal-youtube-video-length-by-niche-data-from-18000-channels)
- [PRAKTISI] Little Dot Studios (800+ managed channels, 11.2 B monthly views): after a January 2025 algorithm update, ultra-long (>2 h) viewing fell >90 % within 3 months; average length of recommended videos fell ~80→40 min; average length of most popular videos fell ~35→28 min (Dec 2024–May 2025). By 2025 average views per video were roughly even across short-, long-, and ultra-long-form. — [Tubefilter, 12 Feb 2026](https://tubefilter.com/2026/02/12/little-dot-youtube-video-length-whitepaper-viewer-habits-2026)
- [PRAKTISI] Overseer study (629 videos, 60 channels): median length of breakout and normal videos both 14.8 min — i.e., length alone did not separate breakouts. — [Overseer](https://www.overseeros.com/blog/best-youtube-video-length-study)
- [RESMI-ish, secondhand] YouTube's discovery lead Todd Beaupré has stressed long-term viewer satisfaction rather than maximising raw watch time; I could not find the primary video/transcript today. — [Aspire summary](https://www.aspire.io/blog/youtube-algorithm) (secondary; treat as unverified)

**Mid-roll ads**
- [RESMI] "On monetized videos that are 8 minutes or longer, you can turn on ads during the middle of the video." Mid-rolls are auto-placed at natural breaks by default; for manual placement avoid mid-sentence/mid-action; since 12 May 2025 YouTube shows more ads at natural breakpoints. — [YouTube Help 6175006](https://support.google.com/youtube/answer/6175006?hl=en)

**Chapters**
- [RESMI] Chapters need the first timestamp at 00:00, ≥3 timestamps in ascending order, each chapter ≥10 s; automatic chapters are on by default for new uploads but not all videos are eligible. Stated benefits: add context and let viewers "easily rewatch different parts of the video." — [YouTube Help 9884579](https://support.google.com/youtube/answer/9884579?hl=en)
- [PRAKTISI] Chapters are commonly recommended for retention because viewers can jump to relevant parts (note: jumping also means skipping). No controlled data found. — [search summary of practitioner blogs](https://outlierkit.com/resources/youtube-hooks-and-retention/)

**Re-hooks / open loops / structure**
- [PRAKTISI] Re-hook cadence advice varies: "every 2–3 minutes" with a visual change every 5–7 s; or a reminder of what's still coming at the 40–50 % mark; every open loop must be closed. No data cited. — [LongStories](https://longstories.ai/blog/audience-retention-tips-long-form-videos); [Pixflow](https://pixflow.net/blog/?p=93140)
- [PRAKTISI] Paddy Galloway: a retention framework adapted from five-act structure (hook → rising action → climax); "an extra 10 % retention can be the difference between 100k and 1 M views." No per-minute re-hook rule found in primary sources. — [vidIQ episode summary](https://rosetta.to/u/vidiq/youtube-expert-reveals-his-viral-video-formula?t=396)
- [PRAKTISI] Kurzgesagt workflow: voice-over is recorded first and sets animation timing; fact-checkers review the script statement by statement. — [Kurzgesagt "Our video process"](https://kurzgesagt.org/youtube/)
- [PRAKTISI] Johnny Harris writes script and visual direction simultaneously (colour-coded visual notes) and stresses that without a good title/thumbnail nobody watches. — [How I Write podcast (Castbox)](https://castbox.fm/episode/Johnny-Harris%3A-Master-Storytelling-on-YouTube-|-How-I-Write-id5563709-id787324282); [Colin & Samir](https://rosetta.to/u/colinandsamir/an-honest-conversation-with-johnny-harris)
- [PRAKTISI] No source found for Wendover's script structure; Sam Denby said he has no systematic topic method. — [Oxford Union summary](https://summify.io/discover/wendover-productions-sam-denby-interview-at-the-oxford-union-_q8k3q/)

**CTR**
- [RESMI] "Half of all channels and videos on YouTube have an impressions CTR that can range between 2% and 10%." Lower CTR is natural when impressions grow (e.g., Home); clickbait shows as high CTR + low AVD + lower-than-expected impressions; compare CTR across videos long-term, account for traffic source. — [YouTube Help 7628154](https://support.google.com/youtube/answer/7628154?hl=en)

### Inferences
- [ESTIMASI] A realistic first-year target for a new faceless explainer channel is **APV 30–40 % at 10–15 min** (AIR median→top-quartile band). Planning should use 30 % (median), with 40 % as a stretch.
- The official "Intro" definition (30 s) plus "title/thumbnail match" is the most defensible rule: the first 30 s must show the thing promised in the title/thumbnail, not a channel intro or general background.
- Length should be chosen per topic, not stretched. Little Dot's data says the 2025 algorithm moved away from rewarding sheer length; AIR's per-length case data show APV drops when length is padded (kids' compilations). For Turis Apes, the 10–20 min band is the best-supported starting zone; 8 min is the floor only for mid-rolls.
- Since chapters let viewers skip, they should map to the story beats (one country/fact per chapter) and each chapter title should be a curiosity line, not a label.

### Gaps
- No official YouTube numeric benchmark for "good" Intro % or APV; YouTube only offers relative comparisons inside Studio.
- No controlled study of re-hook frequency (60–90 s) found; all cadence rules are unsourced practitioner advice.
- No published retention/structure data specific to Kurzgesagt, Wendover, Johnny Harris, Fern, Kok Bisa?, Nasi Angkasa or Sepulang Sekolah from the creators themselves.
- No long-form CTR benchmark separated by format (long vs Shorts) from an official source.

---

## 2. Empirical teardown of Indonesian long-form faceless/animated videos

### Takeaway
Across 17 videos from 11 Indonesian channels (plus last-40-upload distributions per channel), **the same channel, same template, same length can produce 1,000× different results** (Mundare Indonesia: 3.6 M vs ~0.5–5 k views at ~44–49 min), so topic/title/first-30-s promise matter more than length. Hits open with a **concrete, specific, visual payoff or question within the first 10–30 s** (Kok Bisa?: Rp 17.717 T/Elon Musk; Rangkumania hit: armoured sheep at 0:30), while lows open with encyclopedic background ("Zimbabwe terletak di selatan benua Afrika…"). "Most replayed" heatmap peaks land on **reveal moments that answer an earlier question** and on **story climaxes**, not on list items generally. The best-performing original-animation channels (Kok Bisa?, Gromore) sit at **11–17 min** with narration ~120–130 wpm (Kok Bisa) or a slow 54 wpm folk-tale (Gromore); none of the 17 videos uses chapters.

### Method (tool output, [ALAT])
- `yt-dlp -J --extractor-args youtube:lang=id` per video (duration, views, likes, upload date, chapters, heatmap), `yt-dlp --flat-playlist` on each channel's last 40 uploads (views/duration distribution), auto-subtitles (id) for the first 75 s and at heatmap peaks, 144p downloads + `ffmpeg select='gt(scene,0.30)'` for cut rate in the first 10 min, and 5×4 contact sheets (1 frame/30 s). Downloads were in a scratch folder and deleted afterwards (analysis only).
- **Caveats:** heatmap = YouTube "Most replayed" (normalised 0–1, 100 segments) — a *replay/seek intensity* proxy, **not** the retention curve; it is absent on videos with too little data. yt-dlp's `channel_follower_count` and `comment_count` parsed wrongly under the Indonesian locale (e.g., "648" for Kok Bisa?), so they are omitted. Some yt-dlp titles came back auto-translated to English; Indonesian originals are used where available. View counts are as of 2026-11-11.

### Cited Findings — per-video table [ALAT]
URLs are `https://www.youtube.com/watch?v=<id>`.

| # | Channel / video (id) | Length | Views (age) | Hit/Low within channel | Format, narrator, visuals | First 30 s (from auto-subs) | Heatmap (Most replayed) |
|---|---|---|---|---|---|---|---|
| 1 | Kok Bisa? — "Seberapa Kaya Orang-orang Terkaya Sebenarnya?" ([UcpIPDoMGvk](https://www.youtube.com/watch?v=UcpIPDoMGvk)) | 16.0 min | 1,776,812 (101 d), likes 28,120 | Hit (channel median 456k, mostly 3–5 min) | Narrative explainer, original 2D flat animation (characters, giant money blocks, maps, data viz), casual "kalian" narrator, expert interview inserts near the end, ends on a quote | 0:00 "Apa yang bakal kalian lakuin kalau punya 17.717 triliun rupiah?" → Elon Musk → scale demo ($10k→$1T vs Persib, bakso, BPJS) by 1:15 | First seg 0.40; peaks 431 s (1.0, reveal "kemiskinan struktural" / "1 dari 3 orang Indonesia…") and 824 s (0.86) |
| 2 | Kok Bisa? — "Satu Kebohongan Besar yang Mengancam Planet Kita" ([P3yd4BX9aaU](https://www.youtube.com/watch?v=P3yd4BX9aaU)) | 13.1 min | 891,735 (263 d) | Hit | Narrative, mystery structure: 3 weird anomalies (hybrid bear, mosquitoes in Iceland, ancient microbes) → "apa benang merahnya?" | 0:00 "peneliti nemu seekor hewan aneh di Kanada…beruang blasteran"; 0:45 "Tapi tunggu dulu, ternyata ada yang lebih gila" | Peak 330 s (1.0) exactly at the reveal "Jawabannya adalah sektor militer"; Q4 mean drops to 0.03 (outro/CTA) |
| 3 | Kok Bisa? — "Apakah Kita Lagi Ada di Bawah Pemerintah Otoriter?" ([ssSG6ckMET0](https://www.youtube.com/watch?v=ssSG6ckMET0)) | 11.6 min | 542,833 (160 d) | Mid | Question-driven, vox-pop street answers in first minute | 0:00 definition + question to viewer + street vox-pop | Peak 409 s at "gimana kekuasaan sebesar ini bisa jatuh ke tangan mereka?" (new question = re-hook) |
| 4 | Gromore Studio Series — "Asal Usul Reog Ponorogo" ([no1xmv-9bIU](https://www.youtube.com/watch?v=no1xmv-9bIU)) | 17.2 min | 9,228,499 (1,685 d), likes 110,979 | Hit (channel median 1.0 M, median length 23 min) | Linear folk-tale, full character animation, slow narration (~54 wpm incl. dialogue/music), ~30 s music/title before first line | 0:30 "Dahulu kala di kerajaan Kediri…" | Heatmap rises to its maximum in the **climax battle 825–897 s** (0.88–1.0); Q4 mean 0.44 vs Q2 0.11 |
| 5 | Mundare Indonesia — "Beginilah Kehidupan Di TAJIKISTAN…" ([TC-QPMtildw](https://www.youtube.com/watch?v=TC-QPMtildw)) | 44.9 min | 3,629,143 (515 d) | Extreme outlier (channel median 2,200; length 40–60 min) | Country "how people live" doc, AI-style voice (~112 wpm), stock/footage | Atmospheric tease: "sebuah negara yang hampir tak seorang pun menamainya…" → list of shocking customs ("pernikahan tanpa izin, pemakaman tanpa air mata") → name reveal at ~0:40 | none |
| 6 | Mundare Indonesia — "…ZIMBABWE, Di Mana Seorang ISTRI Pernah Bernilai SATU MILIAR Dolar" ([9H7vOsOS2FU](https://www.youtube.com/watch?v=9H7vOsOS2FU)) | 43.8 min | 5,559 (493 d) | Low | Same template | "Zimbabwe terletak di selatan benua Afrika… lebih dari 15 juta penduduk… kekuasaan Inggris…" — textbook background, title promise (wife = 1 billion dollars) not delivered in first 75 s | none |
| 7 | Mundare Indonesia — "Sentinel Utara VS Tristan Da Cunha…" ([f8FlXvTlnn0](https://www.youtube.com/watch?v=f8FlXvTlnn0)) | 44.5 min | 748 (367 d) | Low | Same template; flagged by YouTube as language "ms" | no subs | none |
| 8 | RANGKUMANIA — "AWALNYA DITERTAWAKAN, Ini 12 IDE BODOH Yang Terbukti Jenius!" ([2DayOLYiqm4](https://www.youtube.com/watch?v=2DayOLYiqm4)) | 13.3 min | 1,730,419 (103 d) | Extreme outlier (channel median 6,550) | Numbered list, formal narrator ~125 wpm, **vertical third-party clips pillarboxed** (contact sheet) | 0:00 generic intro ("Pernahkah kalian…") then first item (sheep in spiked armour) at ~0:30 | Very low Q1 (0.08); peak 344–352 s (1.0) at a human story item (Dunstan Low, house threatened) |
| 9 | RANGKUMANIA — "WARGA GEMPAR! Penemuan Timbunan Emas Hingga Candi Terbesar!" ([k9Mg44iEo1A](https://www.youtube.com/watch?v=k9Mg44iEo1A)) | 10.1 min | 10,988 (94 d) | Low | Identical template (stock/viral clips) | 0:00 vague overview ("penuh harta dan misteri tersembunyi…") → item 1 at ~0:30 | none |
| 10 | Sedikit Masuk Akal — "JATUH DARI 10.000 METER TANPA PARASUT… DAN HIDUP?!" ([bd0FPWV2yb0](https://www.youtube.com/watch?v=bd0FPWV2yb0)) | 11.6 min | 190,439 (347 d) | Hit (channel median 72k) | List; two on-camera hosts (not faceless) + footage | 0:00 hosts tease "rekor yang… gak ngotak"; first item ~0:20 | Q3 mean 0.33 (strongest); peak 319 s |
| 11 | Singkat Cerita — "10 Indomie Paling Langka di Indonesia !" ([-Kd8WXYzGdM](https://www.youtube.com/watch?v=-Kd8WXYzGdM)) | 12.4 min | 216,140 (2 d per yt-dlp) | Hit (channel median 97.5k; all "10 …" lists, 8.5–20 min) | Countdown list "Nomor 10…", fast casual narrator **~160 wpm** | 0:00 "Kita mulai dari yang susah banget dicari…Nomor 10, Indomie Empal Gentong" — item 1 in the first 5 s | none |
| 12 | Fajrul Fx — "Teknologi Gila di Balik Mobil Terbang Tesla!" ([IkE814emQM4](https://www.youtube.com/watch?v=IkE814emQM4)) | 16.0 min | 1,088,421 (24 d) | Hit (channel median 301k) | Science commentary over news footage, host voice | 0:00 "Wow, wow, wow. Kita bisa lihat mobil terbang sebelum GTA 6" → demo clip immediately | none |
| 13 | Fajrul Fx — "Tabrakan 4,5 miliar tahun lalu yang membentuk Bulan..." ([NZ44a0c4qWA](https://www.youtube.com/watch?v=NZ44a0c4qWA)) | 12.6 min | 7,684 (0 d — just uploaded, not a true low) | n/a | Explainer | Question posed at ~0:30 ("bagaimanakah bulan bisa terbentuk?") | none |
| 14 | Sepulang Sekolah — "Presiden RI Disadap Polisi, TNI Stand By Di Jakarta!…" ([cM8irhhKQo0](https://www.youtube.com/watch?v=cM8irhhKQo0)) | 18.8 min | 1,440,715 (5 d) | Hit (channel median 880k, all 15–23 min) | Personal-voice news explainer (host "gua"), ~150 wpm, recurring series tag "Learning By Googling" | 0:00 hot quote then personal framing; 0:30–1:15 disclaimer/tangents | none |
| 15 | INVOICE INDONESIA — "Bukan Republik Rakyat China melainkan Republik China, Inilah Fakta Taiwan" ([SLicVjIG400](https://www.youtube.com/watch?v=SLicVjIG400)) | 20.8 min | 901,412 (2,233 d) | Hit (channel median 83.5k, 10–20 min) | Encyclopedic country profile, formal narrator ~123 wpm, maps/footage | 0:00 question "apa yang membedakan RRC dan Republik China?" → "Inilah videonya" at ~0:45 | Replays spread through the video (Q1–Q3 0.22–0.27); peak 924 s (geography facts) |
| 16 | Kendati Demikian — "Satu Jam Menjelajahi Tempat-Tempat Paling Unik & Aneh di Dunia" ([VUV6nHaj4ms](https://www.youtube.com/watch?v=VUV6nHaj4ms)) | 88.9 min | 386,044 (257 d) | Above median (channel median 179k, 12–23 min) | **Compilation of the channel's own place-episodes**, narrated | 0:00 "Migingo adalah pulau terpadat di dunia… setengah lapangan sepak bola" | Many evenly spaced peaks (0.83–1.0 at 480, 1600, 2026, 2346, 3146 s) = viewers seeking between segments |
| 17 | Kendati Demikian — "Menguak Luka Indonesia…" ([itq6wBNCCj0](https://www.youtube.com/watch?v=itq6wBNCCj0)) | 12.1 min | 17,615 (9 d) | Low (channel minimum among last 40) | Issue essay | Abstract framing ("sepotong tanah surga…") | none |
| 18 | Nasi Angkasa — "SEBERAPA BESAR ALAM SEMESTA INI? | DOKUMENTER SEBELUM TIDUR" ([YIlkGkmWlaU](https://www.youtube.com/watch?v=YIlkGkmWlaU)) | 26.1 min | 9,224 (4 d) | Low so far (channel median 63k; hits are "30 MENIT PERJALANAN MENUJU 93 MILYAR TAHUN CAHAYA" 35.9 min, 798k) | Ambient space doc, slow ~98 wpm | Generic "Pernahkah… menatap langit malam…" | none |

### Cited Findings — channel distributions (last 40 uploads, `--flat-playlist`) [ALAT]
| Channel | Median views | Range | Median length | Notes |
|---|---|---|---|---|
| Gromore Studio Series | 1.0 M | 70k–8.6 M | 23.3 min (9–37) | Folk-tale animation beats its own comedy series "WOP" (70–105k) |
| Sepulang Sekolah | 880k | 22k–3.4 M | 18.3 min (15–23) | Very consistent length band |
| Kok Bisa? | 456k | 125k–2.0 M | 4.2 min (3.3–16) | Long ones (11–16 min) are among its top 3 |
| Fajrul Fx | 301.5k | 7.7k–2.0 M | 14.3 min (10–30) | |
| Kendati Demikian | 179k | 17k–3.0 M | 18.0 min (12–23) | |
| Singkat Cerita | 97.5k | 7.1k–1.3 M | 11.9 min (8.5–20) | All "10 …" countdowns; lows are niche (PS2) or heavy (debt, tax) |
| INVOICE INDONESIA | 83.5k | 13k–1.1 M | 14.1 min (10–20) | Geography "kenapa…?" titles top |
| Sedikit Masuk Akal | 72k | 3.5k–2.4 M | 11.1 min | Hosts on camera |
| Nasi Angkasa | 63k | 9.2k–798k | 24.9 min (14–104) | Hits use "30 MENIT PERJALANAN…" journey framing |
| RANGKUMANIA | 6.55k | 680–872k | 10.2 min (8–23) | Two outliers carry the channel |
| Mundare Indonesia | 2.2k | 539–910k | 49.0 min (40–60) | Long translated-style docs; huge variance |

### Visual change rate (scene cuts, ffmpeg threshold 0.30, first 10 min) [ALAT]
Hard cuts detected with `select='gt(scene,0.30)'` on 144p, first 600 s. Threshold 0.30 counts hard cuts only; it misses animated transitions, camera moves and elements popping onto a static background, so animation channels read low. A second pass at 0.15 is given where relevant.

| Video | Result | Cuts 0–60 s | Cuts/min, 1–10 min | Median shot | Visual style (contact sheet, 1 frame/30 s) |
|---|---|---|---|---|---|
| Sedikit Masuk Akal bd0FPWV2yb0 | Hit | 33 | 18.4 | 1.2 s | Hosts on camera plus fast footage |
| RANGKUMANIA k9Mg44iEo1A | Low | 25 | 20.2 | 2.2 s | Pillarboxed vertical viral clips |
| RANGKUMANIA 2DayOLYiqm4 | Hit | 12 | 15.6 | 2.7 s | Same template as the low video |
| Mundare TC-QPMtildw (Tajikistan) | Hit | 11 | 18.3 | 2.7 s | Stock and documentary footage |
| Mundare 9H7vOsOS2FU (Zimbabwe) | Low | 11 | 10.9 | 5.2 s | Same template as the hit |
| Gromore no1xmv-9bIU | Hit | 14 | 6.4 | 3.7 s | Full character animation |
| Sepulang Sekolah cM8irhhKQo0 | Hit | 6 | 7.1 | 6.9 s | Commentary over images and footage |
| Kok Bisa? P3yd4BX9aaU | Hit | 2 | 6.1 (0.15 pass: 107 changes in 10 min ≈ 10.7/min) | 4.3 s | Original 2D animation |
| INVOICE SLicVjIG400 | Hit | 13 | 4.8 | 3.7 s | Maps and footage |
| Kok Bisa? UcpIPDoMGvk | Hit | 2 | 4.6 (0.15 pass: 67 changes ≈ 6.7/min) | 8.7 s | Original 2D animation; varied scenes (money, Monas skyline, court, data map, characters) |
| Fajrul Fx IkE814emQM4 | Hit | 8 | 4.6 | 6.1 s | Host commentary over news clip |
| Nasi Angkasa YIlkGkmWlaU | Low | 4 | 2.4 | 7.5 s | Slow space renders |
| Singkat Cerita -Kd8WXYzGdM | Hit | 1 | 0.3 (0.15 pass: 139 changes ≈ 13.9/min) | n/a | **Static white background. Flat colour icons pop in word by word with red keyword labels and arrows, plus a title bar per item ("Indomie Empal Gentong").** No footage, no character. |

- [ALAT] **Cut rate does not separate hits from lows.** Rangkumania's low video cuts *faster* than its hit (20.2 vs 15.6/min). Mundare's hit and low use the same template. The original-animation hits (Kok Bisa?, Gromore) run at ~5–11 visual changes per minute, with a new scene roughly every 6–9 s.
- [ALAT] **Singkat Cerita is the closest low-cost analogue to Turis Apes' toolset.** It runs a 12-min, 10-item countdown, 216k views (channel median 97.5k), entirely from icon pictograms on white, synchronised to a fast narrator (~160 wpm), with ~14 visual events/min. Turis Apes already owns ±12,500 MIT icons (`library/icons/`), so this style is reproducible programmatically in HyperFrames.

### Cited Findings — patterns
- [ALAT] **Within-channel variance dwarfs format effects**: Mundare (same template, ~44 min) 3,629,143 vs 5,559 vs 748 views; Rangkumania (same clip-list template) 1,730,419 vs 10,988. The differentiators visible in the data are the title promise and the first 30 s: hits name a concrete strange thing and show it immediately; lows open with background/overview.
- [ALAT] **Heatmap peaks = payoffs of open questions or climaxes**: Kok Bisa P3yd4BX9aaU peak at the reveal "Jawabannya adalah sektor militer" (330 s); UcpIPDoMGvk peak at "Namanya adalah kemiskinan struktural" + Indonesian statistic (431 s); ssSG6ckMET0 peak at a new question ("gimana kekuasaan… bisa jatuh ke tangan mereka?", 409 s); Gromore peak at the climactic battle (825–897 s). Kok Bisa's final quarter collapses (Q4 mean 0.03 in P3yd4BX9aaU) during moralising outro/CTA.
- [ALAT] **Compilation of own episodes works for an established channel**: Kendati Demikian's 89-min "Satu Jam Menjelajahi…" (own episodes stitched with narration) got 386k (2.2× its channel median), with heatmap peaks spaced at segment starts (viewers jumping between places).
- [ALAT] **No chapters** in any of the 18 videos (yt-dlp `chapters` empty) — Indonesian hits do not rely on chapters.
- [ALAT] **Narration speed** varies widely (54–160 wpm from auto-subs). List channels with high median views (Singkat Cerita) talk fastest (~160 wpm); animated story channels (Gromore) slowest. Kok Bisa ~119–129 wpm.
- [ALAT] **Character usage**: Kok Bisa? uses a recurring cast of simple 2D characters inside explanatory scenes; Gromore is fully character-driven; list/footage channels (Rangkumania, Mundare, Singkat Cerita) have no character. Humor: casual slang + absurd comparisons (Kok Bisa: "nraktir bakso semua orang sedunia"; Fajrul "sebelum GTA 6"; Sedikit Masuk Akal hosts) vs none in Mundare/INVOICE/Nasi Angkasa.
- [ALAT] **Title patterns of hits**: specific number/scale + contrast or question ("17.717 triliun", "12 IDE BODOH… Terbukti Jenius", "Bukan RRC melainkan Republik China", "10 Indomie Paling Langka", "30 MENIT PERJALANAN MENUJU 93 MILYAR TAHUN CAHAYA"); lows use vague hype ("WARGA GEMPAR!") or abstract issues ("Menguak Luka Indonesia").
- [ALAT] **Reuse risk example**: Rangkumania's frames are pillarboxed vertical clips from other platforms (contact sheet) — exactly the "short videos you compiled from other social media websites" pattern YouTube lists as reused content ([YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en)); its channel median is only 6.55k.
- [ALAT] Like/view ratios: Kok Bisa 1.6–5.0 %, Gromore 1.2 %, Fajrul 1.4 %, INVOICE 1.3 %, Sepulang Sekolah 0.8 %, Kendati compilation 0.7 %, Rangkumania hit 0.3 %, Mundare Tajikistan 0.24 % — clip/footage-list channels get views with much weaker engagement.

### Inferences
- For Turis Apes the closest proven Indonesian models are **Kok Bisa? long-form (11–16 min, original 2D, casual narrator, concrete-number hook, mystery → reveal structure)** and **INVOICE/Kendati country explainers (12–21 min, "kenapa…?" titles)**; Mundare-style 45-min country docs are high-variance and mostly fail.
- Structural rule supported by both heatmaps and official guidance: open with the strangest concrete fact *shown* (0–10 s), state the central question (≤30 s), then plant 2–4 explicit questions whose answers come at ~25 %, ~50 %, ~75 % (Kok Bisa's reveal peaks sit at 34–45 % of duration). Cut the moralising outro short — that is where Kok Bisa's replay heatmap dies.
- A country "X facts" list is viable (Singkat Cerita, Rangkumania hit), but the hit list items that peak are **mini-stories with a human/stakes angle**, so each fact should be a 60–90 s mini-story with setup → twist, not a one-line fact.
- Visual pacing target: aim for a **new visual event every ~4–8 s** (≈8–14 per minute), as in Kok Bisa? and Singkat Cerita, and a **new scene or location every ~30–60 s**. Faster cutting by itself does not rescue a weak topic: Rangkumania's low video cuts fastest of all.
- An icon-driven "papan tulis putih" mode (Singkat Cerita style) is a cheap fallback for long-form segments. Om Apes scenes and maps can be reserved for the hook, transitions, and reveals.
- [ESTIMASI] Recommended Turis Apes long-form length: **10–14 min** at launch (above 8-min mid-roll floor, inside the 5–15 min AIR band, matches Kok Bisa/Singkat Cerita/INVOICE medians), testing 15–20 min only after APV ≥35 % is seen at 10–14 min.

### Gaps
- Real retention curves/AVD of these videos are private; heatmap is only a replay-intensity proxy and was missing for 11 of 18 videos.
- Thumbnails were not systematically analysed (only titles); CTR of these videos is unknown.
- Upload ages of a few videos (e.g., Singkat Cerita "2 d" with 216k views) look suspicious and may be yt-dlp date artefacts; views/day for those should not be trusted.
- Kok Bisa? itself has no low long-form in its last 40 uploads, so a hit-vs-low contrast inside the strongest animated channel was not possible.
- Mundare Indonesia appears to be a translated/dubbed doc channel (language tag "ms" on one video, translation-like prose) — not verified.

---

## 3. Can long-form be built from segments/compilations (8–10 facts per country) or from reused own Shorts without breaking the inauthentic/reused-content policy?

### Takeaway
Yes, if the long video is a **newly narrated, structured piece** with its own throughline. YouTube's policy targets (a) reused content without "significant original commentary, substantive modifications, or educational or entertainment value" and (b) "inauthentic" (formerly "repetitious") content: mass-produced, templated, minimal-variation videos, slideshows with minimal narrative, and characters "put in the same situation over and over again with the same outcome." The policy page does **not** explicitly address reusing your *own* Shorts; practitioner guidance says sparing reuse of your own material is fine when value is added. A per-country segment structure is allowed; a stitched playlist of old Shorts with no new narration is the risky version.

### Cited Findings
- [RESMI] Reused content = channels that "repurpose content that's already on YouTube or another online source without adding significant original commentary, substantive modifications, or educational or entertainment value." Not allowed: "Clips of moments… edited together with little or no narrative", "Short videos you compiled from other social media websites", content copied "without any substantive modifications". Allowed: critical reviews, reactions, "edited footage… where you add a storyline and commentary." Applies "even if you have permission." — [YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en)
- [RESMI] Inauthentic/"Generic or Repetitive Content" (renamed 15 Jul 2025): not allowed — "Similar or repetitive content with low educational value, commentary, narratives, or minimal variation across videos"; "Videos where characters are put in the same situation over and over again with the same outcome"; "Image slideshows, templated storylines, or scrolling text with minimal or no narrative, commentary, or educational value"; "AI-generated content made with generic or unoriginal templates giving the impression of mass production". Automated tools/templates are OK if "the final product must still demonstrate your creative vision and provide educational or entertainment value." — [YouTube Help 1311392](https://support.google.com/youtube/answer/1311392?hl=en)
- [RESMI via press] YouTube called the July 2025 change a clarification of existing rules, not a new policy; Rene Ritchie said the target is mass-produced/repetitive uploads, not AI or reaction content per se; monetisation can be removed channel-wide. — [Search Engine Journal](https://www.searchenginejournal.com/youtube-clarifies-monetization-update-targeting-spam-not-reaction-channels/550123/); [ppc.land](https://ppc.land/youtube-clarifies-inauthentic-content-policy-changes/)
- [PRAKTISI] Reusing your own content is acceptable "sparingly"; compilations are safer when they include in-depth narration, research or explanations; vidIQ says compilations "where the editing tells a story" remain monetisable in 2026 (secondary, unverified against an official statement). — [vidIQ reused-content guide](https://vidiq.com/blog/post/youtube-reused-content-policy-guide/); [Mediacube](https://mediacube.io/en/blog/youtube-reused-content)
- [PRAKTISI] Meta similarly calls stitching clips or merely adding captions low-value editing (for the Facebook copy of the long video). — [Meta Newsroom, Mar 2026](https://about.fb.com/news/2026/03/rewarding-original-creators-on-facebook/) (cited via the monetisation research note; not re-fetched)
- [ALAT] Empirical: Kendati Demikian's 89-min compilation of its own narrated place-episodes reached 386k views (2.2× channel median); AIR's kids' channel case shows long compilations (28+ min) held only 8–12 % APV vs 26 % median until shortened — [AIR](https://air.io/en/youtube-hacks/watch-time-vs-average-view-duration).

### Inferences
- [ESTIMASI] Safe Turis Apes design: "**8–10 hal teraneh di <negara>**" with a fresh 16:9 script, one overarching question/journey (Om Apes travels through the country; ending payoff), connective narration between facts, and new scenes. Shorts material can be **reused as raw assets** (illustrations, maps, icons) inside new scenes, but should not appear as intact vertical Shorts with their old voice-over.
- The "Om Apes selalu sial" running gag is exactly the "same situation, same outcome" pattern the policy names; in long-form, vary outcomes and give each segment its own situation.
- Do not upload a pure "Best of Shorts" compilation as a monetisation-path video; if ever done, treat it as an occasional bonus with new framing narration, not as the weekly long-form.

### Gaps
- No official YouTube statement specifically on stitching one's *own* Shorts into a long video; no performance data for "own Shorts compilation" long-forms in Indonesia beyond the single Kendati example (which is long-form → long-form, not Shorts → long-form).

---

## 4. Realistic production volume and the 8,000-hour math

### Takeaway
8,000 h = 480,000 min. At 10–15 min with 30–40 % APV (AVD 3–6 min), Turis Apes needs roughly **80k–160k long-form views in 365 days**; with **one long video per week (≈52)** that is **≈1.5k–3.1k views per video on average** — about the level of a mid-tier small Indonesian channel (Rangkumania's median is 6.55k) but **10× the median new-channel long-form video** in vidIQ's 2025 cohort (180–272 views in 30 days). The plan therefore depends on a few breakouts plus Shorts→long-form funnelling; weekly cadence is the best-supported rhythm in correlational data.

### Cited Findings
- [RESMI] From 1 Feb 2027, new YPP ad-revenue applicants need 8,000 qualified watch hours in 365 days or 20 M qualified Shorts views in 90 days. — [YouTube Official Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/) (via monetisation note); also stated by [AIR](https://air.io/en/youtube-hacks/watch-time-vs-average-view-duration)
- [RESMI] Watch time from the Shorts feed does not count toward long-form watch hours. — [YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en) (via monetisation note)
- [PRAKTISI] vidIQ, 137,355 new long-form channels (created Jan–Jun 2025, ≥10 long uploads in 90 days): median 30-day views — 1st upload 180, 5th 211, 10th 272; best of first 10: 1,948. Only 30.2 % of individual long-form videos reached ≥1,000 views and 10.0 % ≥10,000 in 30 days; 57.8 % of channels had at least one video ≥1,000 and 30.8 % one ≥10,000. — [vidIQ first-10-videos study](https://vidiq.com/research/youtube-first-10-videos-study/)
- [PRAKTISI] vidIQ upload-frequency study (10.2 M channels ≥1k subs, Apr 2025–Mar 2026): 4–7 uploads/month tier had higher median monthly view growth (1.32 %) than less frequent tiers; <1/month lowest (0.53 %). Correlational. — [vidIQ upload frequency](https://vidiq.com/research/youtube-upload-frequency-study/)
- [PRAKTISI] A separate 2026 study (799,718 videos, 71,177 accounts) found 2–4 long-form uploads/week gave the strongest per-video and monthly views. — [NetInfluencer](https://www.netinfluencer.com/youtube-views-are-rising-but-watch-time-and-ad-revenue-are-falling-study-finds/)
- [PRAKTISI] AIR (18,000 channels): best Shorts share 25–40 % of uploads alongside long-form for education channels (correlational). — [AIR](https://air.io/en/audience-growth/do-youtube-shorts-help-your-long-form-videos-grow-data-from-18000-channels)
- [PRAKTISI] AIR median/strong APV by length used below (5–15 min 30 %/41 %; 15–60 min 26 %/33 %). — [AIR](https://air.io/en/youtube-hacks/watch-time-vs-average-view-duration)

### Watch-hour math [ESTIMASI — explicit assumptions]
Assumptions: views counted are long-form views (incl. clicks from Shorts' related-video link) within one rolling 365-day window; APV from AIR median (30 %/26 %) and top-quartile (41 %/33 %); no Shorts-feed watch time.

| Length | APV | AVD (min) | Views needed / 365 d | Avg views/video @52 videos (weekly) | @26 videos (biweekly) |
|---|---|---|---|---|---|
| 8 min | 30 % | 2.4 | 200,000 | 3,846 | 7,692 |
| 8 min | 41 % | 3.3 | 146,341 | 2,814 | 5,628 |
| 10 min | 30 % | 3.0 | 160,000 | 3,077 | 6,154 |
| 10 min | 41 % | 4.1 | 117,073 | 2,251 | 4,503 |
| 12 min | 30 % | 3.6 | 133,333 | 2,564 | 5,128 |
| 12 min | 41 % | 4.92 | 97,561 | 1,876 | 3,752 |
| 15 min | 30 % | 4.5 | 106,667 | 2,051 | 4,103 |
| 15 min | 41 % | 6.15 | 78,049 | 1,501 | 3,002 |
| 20 min | 26 % | 5.2 | 92,308 | 1,775 | 3,550 |
| 20 min | 33 % | 6.6 | 72,727 | 1,399 | 2,797 |
| 25 min | 26 % | 6.5 | 73,846 | 1,420 | 2,840 |

Formula: views = 480,000 ÷ (length × APV). Monthly pace equivalent: 8,000/12 ≈ **667 h/month**.

- [ESTIMASI] Reality check vs vidIQ median new channel: if every video got the median 30-day long-form views (~200–270) and roughly doubled over the year (assumption), 52 videos × ~500 views × 3.6 min (12 min @30 %) ≈ 1,560 h — **~20 % of the target**. Reaching 8,000 h requires either ~5× median performance across the catalogue or 1–3 breakouts of 30k–60k views (one 12-min video at 30 % with 50k views ≈ 3,000 h).
- [ESTIMASI] Because the window is rolling, videos published in months 1–3 that keep earning search/suggested views count most; evergreen "negara teraneh" topics are better than news-pegged topics for this goal.
- [ESTIMASI] Production volume: Turis Apes currently makes a ~1–2 min Short per production cycle; a 12-min 16:9 piece is ~8–10× the narration (≈1,500 words at ~125 wpm) plus a new horizontal engine. **1 long-form per week is the ceiling for a one-person studio only once the 16:9 pipeline is templated; 1 every 2 weeks is the realistic start**, ramping to weekly after 4–6 videos (consistent with the monetisation note's "start one per two weeks"). At biweekly, per-video targets double (≈3.7k–6.2k views at 10–12 min), which is near Rangkumania's median and below INVOICE/Singkat Cerita medians.

### Inferences
- The decisive lever is not length but **average views per video** (topic + title + first 30 s). Moving from 10 to 15 min only cuts the views needed by ~33 % if APV holds; a single breakout changes the outcome more.
- Long videos should be derived from the **winning Shorts' topics** (proven demand) and every Short should carry a related-video link to the matching long video.

### Gaps
- No Indonesian-specific data on long-form AVD/APV for new faceless channels; AIR's benchmarks are global partner-channel data (larger, established channels), likely optimistic for a new channel.
- No data on how many watch hours per long video Indonesian small animated channels actually earn (requires private analytics).
- Effort estimate for the 16:9 HyperFrames pipeline is my inference, not measured.
