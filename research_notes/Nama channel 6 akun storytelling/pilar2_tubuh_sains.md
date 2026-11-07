# Pillar 2 "Tubuh & Sains": channel name candidates (ID + EN)

Research date: 2026-11-07 (handle checks run 2026-11-07, about 02:00–03:00 UTC).
Context: faceless 2D motion-graphic 9:16 storytelling. Pillar 2 series: Tubuhmu Ternyata… / Your Body Is Secretly…, Bagaimana Jika / What If, Kenapa Alam Begini, Kalau Kamu Mengalami Ini (safety lifehack), Mitos atau Fakta, Kenapa Otak Kita, Luar Angkasa, Teknologi di Sekitarmu (source: /home/ahmad-mafaza-afnani/Documents/claude-editor/rencana-konten.md). Separate ID and EN accounts, on TikTok, YouTube, FB and IG.

### How the handle checks worked (read this before trusting the tables)
- **YouTube**: I fetched `https://www.youtube.com/@{handle}` with plain curl (default UA, nothing spoofed). A known-taken handle (`@zackdfilms`, `@kokbisa`) returns HTTP 200. A random string returns **404**. So 404 = "no channel on this handle, probably free". This is reliable, but a handle can still be reserved or blocked when you try to claim it.
- **Instagram**: `https://www.instagram.com/{handle}/` always returns HTTP 200. For an existing account the `<title>` holds "Name (@handle) • Instagram photos and videos". For a nonexistent one it is just "Instagram". Title "(@handle)" = **taken**. Generic "Instagram" = **appears free** (weak to medium evidence, because private, banned or deactivated accounts can still hold the name). In the last batch Instagram started returning empty responses (rate limit), so those rows are **unverified**.
- **Facebook**: `https://www.facebook.com/{handle}`. A titled response (Page name or "Name (@handle) • Facebook") = **taken**. A generic "Facebook" title = **no public Page found** (weak evidence: personal profiles or login-walled pages may hide behind it). An empty response = unverified.
- **TikTok**: **unverified for every candidate.** curl gets a roughly 1.4 KB bot-challenge shell, and WebFetch of `https://www.tiktok.com/@tubuhternyata` returned only "Please wait...". The Claude-in-Chrome browser extension was not connected. I did not try to bypass this. **The user must check TikTok by hand** (open tiktok.com/@handle, or try the handle in the app's sign-up or edit-profile screen without saving).
- Raw outputs are in the scratchpad files batch1.txt to batch4.txt under /tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/304331e9-c134-432c-90c7-6bc4cf19d0b3/scratchpad/ (temporary).
- Trademark: I found no publicly fetchable query interface for PDKI (Indonesia DJKI) or USPTO through these tools. The trademark check is limited to web searches for existing brands. A formal search at pdki-indonesia.dgip.go.id (classes 41 and 38) and at tmsearch.uspto.gov / WIPO Brand DB is still needed.

---

## Q1. Existing channels in the niche, and which words are saturated or taken

### Takeaway
Both markets are crowded with big "science explained" brands, and generic words are already used as handles: Science, Body, Brain, Why, What If, Fakta, Sains, Kepo, Kok Bisa, plus short "oh/why" combos. Distinctive handles need either a coined word or a colloquial Indonesian phrase plus a suffix. Stay well away from "Kok Bisa?". It is Indonesia's flagship animated science brand, and the Pillar 1 series title "Kok Bisa, Negara Ini…?" already sits close to it.

### Cited Findings
- Kok Bisa? is described as the pioneer Indonesian science-education channel and uses motion-graphic animation, with topics that include why the body gets sleepy. Sains Bro and Arsypedia are also listed as Indonesian light-animation science channels — [Sevima](https://sevima.com/?p=13363); [Popmama](https://www.popmama.com/kid/4-5-years-old/channel-youtube-indonesia-untuk-belajar-sains-dan-teknologi-00-1xg6q-gv11c9/amp); [IDN Times list of Indonesian science channels](https://www.idntimes.com/science/discovery/7-channel-youtube-indonesia-bertema-sains-terbaik-00-tkyt7-z04df0)
- Kok Bisa was started in June 2015 by Gerald Sebastian and Ketut Yoga Yudistira. In 2018 it was called the first Indonesian education channel to pass 1 million subscribers — [detikINET, Aug 2018](https://inet.detik.com/cyberlife/d-4182955/luar-biasa-anak-muda-indonesia-dapat-penghargaan-dari-youtube). A later undated page says 4.3–4.4M subscribers — [So This Is My Why](https://www.sothisismywhy.com/?p=4284). (I found no current 2026 count.)
- YouTube handle `@kokbisa` is live (HTTP 200, own check 2026-11-07).
- Zack D. Films, the archetype for "body/what-if" animated shorts in EN: about 29.3M subscribers per vidIQ as of 2026-10-21 (Speakrj: 27.6M on 2026-07-13). Sources disagree slightly — [vidIQ](https://vidiq.com/youtube-stats/channel/%40zackdfilms/); [Speakrj](https://www.speakrj.com/audit/report/UCvz84_Q0BbvZThy75mbd-Dg/youtube). Its style is common enough that Fiverr sellers advertise "shorts like Zack D Films and SimpliHow" — [Fiverr](https://fiverr.com/animationsbydot/create-3d-animated-shorts-like-zack-d-films-and-simplihow)
- TED-Ed (anatomy animations) and AsapSCIENCE (body functions) are the EN references Indonesian audiences already know — [IDN Times EN-channel list](https://www.idntimes.com/life/education/11-channel-youtube-edukatif-berbahasa-inggris-cocok-bagi-segala-usia-01-k6mhk-1md7ps); [Gramedia, Indonesian edition of AsapSCIENCE book](https://www.gramedia.com/products/asap-science-jawaban-untuk-pertanyaan-paling-aneh)
- "The Why Files" is a large science/mystery YouTube channel. That makes "Why Files"-like names risky — [Social Blade](https://socialblade.com/youtube/handle/thewhyfiles/videos); [vidIQ](https://vidiq.com/youtube-stats/channel/UCIFk2uvCNcEmZ77g0ESKLcQ)
- "Aha" is crowded in media: aha (a Telugu OTT that makes animated kids content), GMA Network's AHA! (a Philippine kids/edu show with a storytelling segment), and Stanford's "Aha! Animations" (a science-discovery animation resource) — [IndianTelevision](https://indiantelevision.com/news-headline/aha-forays-into-kids-content-first-animated-show-set-for-10-sept-launch-210825/); [GMA](https://www.gmanetwork.com/news/publicaffairs/aha/799117/mga-talented-aft-tist-o-asong-magaling-mag-painting-at-iba-t-ibang-vintage-toys-ibibida-sa-aha/story/); [Stanford GSE](https://ed.stanford.edu/node/9147)
- "Pantesnya Aja" is an Indonesian entertainment YouTube channel with about 1.25M subscribers (June 2025). It is close to "Pantesan" but in a different niche — [vidIQ](https://vidiq.com/youtube-stats/channel/UC0tGFng2PeAfLecdxjMbTTw)
- Own handle checks, 2026-11-07 (taken = an existing account was found):
  - **Taken on YouTube**: tinywhy, whythough, hiddenwhy, mindblip, wonderwired, whybites, kindacurious, curiouslywhy, curiopi, wondo, ohwhy, hmmwhy, whyzu, curiova, ohsothatswhy, lumiwhy, masasih, masasihid, seriusan, ternyatagitu, lhokokgitu, wahternyata, kenapasih, kenapaya, ohternyata, ohternyataid, kepotubuh, ohgituid, secretlyscience, thewhyinside, whyinside, curiousbody, oddlycurious, whytoons, toonwhy, ohthatswhy, ohthatswhyhq, nowyouknowwhy, ahatoons, ahatales, ahaverse, ceritaha, curiotoon, whytales, wowtoon, wonderinside, ohngeh, ohpantes, ohpantesan, pantesan, pantesanid, penasaranterus, barungeh, thewhyroom, huhwhy, hmmtales, curiofox, kurioza, kuriosaid, thewhybit, whyspark, wonderbit, curiospark, ternyataid.
  - **Taken on Instagram with a matching edu/brand identity** (high confusion risk): @ternyatagitu ("Ternyata Gitu Media"), @masasihid ("Masa Sih???"), @ohgitu.id ("ohgitu"), @tubuhmuternyata ("Tubuhmu Ternyata"), @whytoons ("WhyToons"), @curiousbody ("Curious Body"), @ngehdulu ("NGEH DULU | Edukasi & Lifestyle"), @penasaranterus, @pantesanid ("pantesan.id"), @ternyataid ("TERNYATA ID"), @lhokokgitu.
  - **Facebook Pages with matching names**: "Oh Gitu | Kini Aku Tau" (/ohgitu), "Ternyata Gitu", "Ohternyata", "Oh, Pantes", "WhyToons", "Tiny Why", "Wonder Wired", "WHY_Bites", "Rasa Penasaran" (@rasa.penasaran), "WhoKnew Why" (@whoknew.why), "Huh Why", "Why Spark", "The Why Bit", "Aha Tales" (@aha.tales).

### Inferences
- Saturated words, not usable alone or in short combos: Sains/Science, Fakta/Facts, Kok Bisa, Kepo, Ternyata (short forms), Oh Gitu, Masa Sih, Why + short noun, What If, Body/Brain + generic word, Curio/Curious + short word, Aha + Toon/Tales.
- Do not use "Kok Bisa" in any channel name. Because Kok Bisa? owns Indonesian animated science, consider renaming the Pillar 1 series "Kok Bisa, Negara Ini…?" too (this is outside my scope, but relevant to the umbrella decision).
- The open space is distinctive multi-word phrases: Indonesian colloquial reactions ("Oh Pantesan", "Ngeh") with a suffix, and coined EN phrases ("Secretly Why").

### Gaps
- No Social Blade or current-subscriber data for the Indonesian "fakta tubuh" TikTok accounts, Kepo Channel, Hujan Tanya or Sains Ternyata. Searches turned up no reliable list, so I could not list them by name with sources.
- I did not check The Infographics Show, Bright Side, SciShow, Kurzgesagt, Institute of Human Anatomy, Nucleus or Doctor Mike individually. They are well known, but this session collected no citations for them.

---

## Q2. Name brainstorm and policy constraints (health credibility)

### Takeaway
Avoid names that imply medical authority (dr., Dokter, Medis, Klinik, Health, Doctor, Anatomy Institute). The channel will not be eligible for YouTube's health-source labels anyway, and an authority-sounding name with no credentials can hurt trust. Use curiosity or reaction names instead.

### Cited Findings
- YouTube's health source information panels and shelves go to accredited organizations (hospitals, academic or government health bodies) or to applicants who pass eligibility checks. Individual applicants must be licensed health professionals in the country they apply from. Indonesia is one of the countries where applications are accepted — [YouTube Help: Apply to be a source in YouTube health features](https://support.google.com/youtube/answer/12796915?hl=en); [YouTube Help: Get health information](https://support.google.com/youtube/answer/9795167?hl=en)
- Press reports add requirements: compliance with monetization policies, more than 2,000 valid public watch hours in 12 months, and no active strikes. Eligibility is lost on a strike. (I did not confirm these on the official page.) — [Gizmodo](https://gizmodo.com/youtube-health-sources-doctors-nurses-1849711635); [TechCrunch](https://techcrunch.com/2022/10/27/youtube-opens-up-certification-program-for-health-related-channels/)

### Inferences
- An unlicensed animation brand will not get the "health source" label. A name like "Dokter Tubuh" or "Body Doctor" would imply credentials it does not have. Prefer playful or curious names, and add a description line such as "edukasi populer, bukan nasihat medis" ("popular education, not medical advice").
- A pillar-specific name (Tubuh Ternyata, Body Secretly) fits the launch series #9 but limits later pillars. Umbrella-style names (Oh Pantesan, Secretly Why, Kurio Tales, Ngeh Toon) cover body, nature, tech, space and even history/world.

### Gaps
- No official YouTube statement on whether channel *names* themselves affect health-content treatment. The inference above is about credibility and labels only.

---

## Q3. Vetted shortlist with handle evidence (checked 2026-11-07)

Legend: YT 404 = free · IG "generic" = appears free · FB "generic" = no public Page found · "unver." = blocked or rate-limited · TikTok = **unverified for all** (bot wall).

### A. Indonesian account (ID)

| # | Name (chars) | Handle checked | YouTube | Instagram | Facebook | TikTok | Conflicts / notes |
|---|---|---|---|---|---|---|---|
| 1 | **Oh Pantesan!** (11) — umbrella-capable | `ohpantesanid` / `ohpantesan.id` | 404 free (both) | `ohpantesanid` appears free; `ohpantesan.id` unver. | generic (both) | unver. | `@ohpantesan` taken on YT and IG; FB Page "Oh, Pantes" exists; "Pantesnya Aja" (1.25M, entertainment) is a distant echo. Means "oh, that explains it", which fits every pillar. |
| 2 | **Tubuh Ternyata** (14) — pillar-specific | `tubuhternyata`, `tubuhternyataid` | 404 free (both) | appears free (both) | generic | unver. | IG **@tubuhmuternyata ("Tubuhmu Ternyata") exists**, which is also the name of the planned series #9, so there is confusion risk. No web hits for the phrase as a brand ([search](https://www.detik.com/sumut/berita/d-6544295/apa-itu-body-count-yang-viral-di-tiktok-artinya-ternyata-jorok) returned only unrelated pages). |
| 3 | **Ngeh Toon** (8) — umbrella-capable | `ngehtoon`, `ngehtoonid` | 404 free (both) | `ngehtoon` appears free; `ngehtoonid` unver. | generic | unver. | IG @ngehdulu ("NGEH DULU, Edukasi & Lifestyle") uses the same slang. "Ngeh" (= to finally get it) is common Indonesian slang ([Goodreads usage](https://www.goodreads.com/user_status/show/669152218)). "Toon" signals animation. |
| 4 | **Otak Ternyata** (13) — psych sub-brand | `otakternyata`, `otakternyataid` | 404 free | `otakternyata` appears free | generic | unver. | Narrow (psychology only). Best as a playlist/series name or a backup. |
| 5 | **Ternyata Tales** (14) — umbrella, mixed language | `ternyatatales`, `ternyatatalesid` | 404 free | `ternyatatales` appears free | generic | unver. | "Ternyata" on its own is crowded (@ternyataid, @ternyatagitu, FB "Ohternyata"). The "Tales" suffix makes it distinct and fits Pillar 3 stories. |
| 6 | **Aha Kisah** (9) — umbrella | `ahakisah` | 404 free | appears free | generic | unver. | "Aha" is used by Telugu OTT aha, GMA "AHA!" and Stanford "Aha! Animations" (science). Low risk inside Indonesia, but not exclusive. FB "Aha Tales" exists. |
| 7 | **Rasa Penasaran** (14) — backup | `rasapenasaran` | 404 free | appears free | **taken** (Page "Rasa Penasaran", @rasa.penasaran) | unver. | The FB conflict lowers it. Use only with a suffix. |
| — | Rejected | ohgitu, masasih, seriusan, kenapasih/kenapaya, wahternyata, lhokokgitu, penasaranterus, barungeh, pantesanid | at least one platform taken by a similar edu identity | | | | e.g. @ohgitu.id IG + FB "Oh Gitu \| Kini Aku Tau"; @masasihid "Masa Sih???". `baruingeh` (YT/IG free) was dropped: nonstandard spelling of "ngeh". |

### B. English account (EN)

| # | Name (chars) | Handle checked | YouTube | Instagram | Facebook | TikTok | Conflicts / notes |
|---|---|---|---|---|---|---|---|
| 1 | **Secretly Why** (12) — umbrella-capable, **shared option** | `secretlywhy`, `secretlywhyhq`, `secretlywhyen`, `secretlywhyid`, `secretlywhy.id` | 404 free (all 5) | `secretlywhy`, `secretlywhyhq`, `secretlywhyid` appear free; others unver. | generic (all) | unver. | No existing brand found ([search](https://www.tubefilter.com/tag/why-why-manti) gave only unrelated results). Echoes the series "Your Body Is Secretly…". "@secretlyscience" (IG person, YT taken) is a minor near-match. |
| 2 | **Body Secretly** / **Your Body Secretly** (13 / 16) — pillar-specific | `bodysecretly`, `yourbodysecretly` | 404 free (both) | appear free (both) | generic | unver. | Pillar-specific. "Body" is generic, but this phrase is unclaimed. |
| 3 | **OhWhy Toon** (10) — **shared option** (works in ID and EN) | `ohwhytoon`, `ohwhytoonid` | 404 free (both) | `ohwhytoon` appears free; `-id` unver. | generic | unver. | `@ohwhy` is taken on YT and IG, so the "Toon" suffix is essential. "Oh" plus a simple English word is understandable to ID audiences. |
| 4 | **Kurio Tales** (11) — umbrella, **shared option** | `kuriotales`, `kuriotalesid`, `kuriotalesen` | 404 free (all 3) | `kuriotales` appears free; suffixes unver. | generic | unver. | "Kurio" is an existing brand: KD Interactive's Kurio kids tablets ([Cynopsis](https://www.cynopsis.com/story/kurio-tablet-line-now-comes-preloaded-youtube-kids-app/)), and (from my background knowledge, not verified this session) the Indonesian news aggregator app "Kurio". Moderate trademark and confusion risk, so a formal check is needed. |
| 5 | **Kuriosa Toon** (11) — coined | `kuriosatoon`, `kuriosatoonid` | 404 free | `kuriosatoon` appears free | generic | unver. | `@kuriosa` free on YT but taken on IG (empty account) and FB (a person). `@kuriosaid` taken on YT. No brand "Kuriosa" found ([search](https://www.cynopsis.com/story/kurio-tablet-line-now-comes-preloaded-youtube-kids-app/) only surfaced Kurio). |
| 6 | **Who Knew Why** (12) — backup | `whoknewwhy` | 404 free | **taken** (empty-name account) | **taken** (Page "WhoKnew Why", @whoknew.why) | unver. | Only YT is free. Not recommended. |
| — | Rejected | tinywhy, whythough, hiddenwhy, mindblip, wonderwired, whybites, kindacurious, curiouslywhy, curiousbody, oddlycurious, whytoons, ohthatswhy, thewhyinside, whyinside, curiotoon, wowtoon, thewhybit, thewhyroom, huhwhy, whyspark, curiospark | YT taken (+ IG/FB similar identities) | | | | e.g. "WhyToons" on IG and FB; "Curious Body" on IG; "The Why Inside" FB Page (Kansas City). |

### C. Shared-name options (one brand plus a language suffix)
1. **Secretly Why** (EN) / **Secretly Why ID** (ID: `@secretlywhyid`, YT free, IG appears free). Strongest evidence of the three. Downside: an English name for the ID audience.
2. **OhWhy Toon** / **OhWhy Toon ID** (`@ohwhytoon`, `@ohwhytoonid`, YT free; IG for -id unverified). Reads naturally in both languages.
3. **Kurio Tales** / **Kurio Tales ID** (`@kuriotales`, `@kuriotalesid`, `@kuriotalesen`, all YT free). Strongest umbrella fit across 3 pillars ("tales"), but carries the "Kurio" brand-conflict risk.
4. Alternative: **Ngeh Toon** (ID) paired with **OhWhy Toon** (EN). This is not one name, but the shared "… Toon" family makes both feel like one studio.

### D. Umbrella fit across 3 pillars (World / Body & Science / History)
- Fits all pillars: Oh Pantesan!, Ngeh Toon, Ternyata Tales, Aha Kisah (ID); Secretly Why, OhWhy Toon, Kurio Tales (EN, shared).
- Pillar 2 only: Tubuh Ternyata, Otak Ternyata, (Your) Body Secretly. These fit better as **series/playlist names** under an umbrella channel.

### Inferences
- Top picks for the report, by evidence and brand fit: **ID: Oh Pantesan! (@ohpantesanid)** and **Ngeh Toon**. **EN/shared: Secretly Why** and **OhWhy Toon**. Kurio Tales is the strongest "umbrella" name but needs a trademark check first.
- Before deciding, re-check every handle on TikTok by hand, and re-check IG for the suffix variants that were rate-limited. Then claim all 4 platforms on the same day, because handles can be taken at any time.

### Gaps
- **TikTok availability is unverified for every candidate** (bot wall; no browser available). This is the biggest gap.
- IG results for these suffix variants are unverified (rate limit in the final batch): ohpantesan.id, ngehtoonid, ohwhytoonid, kuriotalesid/en, kuriosatoonid, secretlywhyen, secretlywhy.id, ternyatatalesid.
- A generic Facebook title does not prove a username is free (personal profiles and reserved names can be hidden). Also, Facebook usernames under 5 characters are not allowed (general knowledge, not verified this session). All the candidates are longer than that.
- No formal trademark search (PDKI/DJKI, USPTO, WIPO) was possible with these tools. Only web-presence checks were done.
