# Pilar 3 "Kisah & Sejarah" — Channel name candidates (ID + EN accounts)

Research date: 2026-11-07. Context: `rencana-konten.md` (Pilar 3 series #17–23: History They Didn't Teach You, Unbelievable True Stories, Accidents That Changed the World, How This Brand Began, Legends Explained, Unsolved Mysteries, Forgotten Heroes; the ID account also runs seasonal Islamic stories #24–27: Hijrah, Isra Mi'raj, Kisah Sahabat, Ilmuwan Muslim).

**How handles were checked (applies to every table below):**
- **YouTube**: I fetched `https://www.youtube.com/@{handle}` with plain `curl`, using its default user agent (no spoofing). A 404 means no channel has that handle. A 200 means the handle is taken, and I recorded the channel's og:title. Two controls confirmed the method works: `@zzqqxxnotreal123` returned 404 and `@kokbisa` returned 200. **This is the most reliable of the four checks.**
- **Instagram**: I fetched `https://www.instagram.com/{handle}/` with curl. When a profile exists, the page `<title>` reads "Name (@handle) • Instagram photos and videos". When it does not, the title is just "Instagram" (my nonexistent-handle control gave this result, and @natgeo and @hikaya gave real titles). A "Instagram"-only title therefore means "appears free". It is a weak signal: a login wall or rate limit could produce the same page. WebFetch of instagram.com/hikaya/ agreed with the curl result.
- **Facebook**: I fetched `https://www.facebook.com/{handle}` with curl. Public Pages return their name as the title (control: @natgeo gave "National Geographic"). A generic "Facebook" title can mean the handle is free, but it can also be a personal profile hidden behind the login wall. I recorded that case as **"unverified (no public Page found)"**.
- **TikTok**: **UNVERIFIED for every candidate.** curl gets only a ~1.4 KB challenge page, identical for real and fake handles. WebFetch shows only "Please wait...". The Claude-in-Chrome browser extension was not connected, so no rendered check was possible. I did not try to get around the block. The user must check TikTok by hand: open tiktok.com/@handle, or try the handle in the app's sign-up or edit-profile screen without saving.
- No accounts were created and no forms were submitted.

## Existing channels and saturated words (what to avoid)

### Takeaway
The generic storytelling words are saturated. Almost every 2-word combination of Kisah, Kala, Silam, Zaman, Tales, Lore, Archive or Chronicle that I tested is already a YouTube handle. The big incumbents own "Kok Bisa", "Sejarah", "History" and "Story". The candidates that survived are either coined words (Konon, Hikaya, Kronika) or less-common phrases (Hikayat Kini, Lembar Zaman, Riwayat Kala).

### Cited Findings
- Kok Bisa is one of the best-known Indonesian animated-education channels, cited at about 5 million subscribers. It has a Sejarah (history) category. — [UMN thesis BAB I](https://kc.umn.ac.id/id/eprint/35266/2/BAB_I.pdf); [Undip](https://eprints2.undip.ac.id/id/eprint/8906/3/BAB%201%20.pdf)
- Other Indonesian history channels: Inspect History (2D-animated history), ASISI Channel (history-site visits with comic-style visuals), Nessie Judge (#HistoryTellingJASMERAH series), Nadia Omara (Islamic history mixed with horror and conspiracy), and Kajian Sejarah Islam (~219K subscribers, Apr 2025, per vidIQ). — [Selular.id](https://selular.id/2020/06/panduan-berburu-konten-edukasi-di-youtube/); [Untag conference paper](https://conference.untag-sby.ac.id/index.php/semakom/article/download/6505/3683/14260); [Unpas repository](https://repository.unpas.ac.id/75379/); [UINSA proceedings](https://proceedings.uinsa.ac.id/index.php/konmaspi/article/download/2513/1450); [vidIQ](https://vidiq.com/youtube-stats/channel/UCK4EaNM_hBvR-7K79BfbFtg)
- YouTube handles I found **already taken** on 2026-11-07 (title shown, from my curl checks):
  - **ID words:** @syahdan ("syahdan"), @kisahkala ("KisahKala"), @kalakisah ("KalaKisah"), @lembarkisah ("Lembar Kisah"), @tarikhkita ("tarikh kita"), @dahulukala ("DAHULU KALA"), @alkisah ("Al Kisah"), @kisahkilat, @kisahzaman ("Kisah Zaman"), @tuturkala, @tuturkisah, @kisahsilam ("Kisah Silam"), @masasilam ("Masa Silam"), @kalasilam ("Kala Silam"), @tempodoeloe ("Tempo Doeloe"), @arsipkala ("Arsip Kala"), @jejakkala, @ceritakala ("Cerita Kala"), @kalastory ("Kala Story"), @arsipkisah, @kronikaid ("Kronika"), @ternyata ("dunia TERnyata"), @rupanya.
  - **EN words:** @talevault ("TaleVault"), @oddarchive, @theoddarchive, @oddlytrue ("Oddly True"), @untoldarchive, @yesterlore ("YesterLore"), @lorebox ("LoreBox"), @fablefiles, @kalatales ("Kala Tales"), @hikayatales ("Hikayat Tales"), @hikayastories (an Arabic stories channel), @loreloop, @taleloop, @talescroll, @storyscroll, @talewise, @lorewise, @fablerun, @oddtales ("Odd Tales"), @storiedpast, @thestoriedpast, @tinychronicles, @minichronicles, @pastpocket, @oncewastrue, @untaughtpast ("The Untaught Past"), @talesunearthed, @lorelog ("loreLOG"), @talelog, @storyarchivist, @talewright, @pastly, @turnsout.
- The "Lore" brand family is crowded in English audio. There is the major podcast *Lore* (Aaron Mahnke), a "Lore Drop" storytelling podcast on Acast, and a "Lore Drop!" newsletter. — [Lore podcast](https://lorepodcast.com/about); [Acast Lore Drop](https://shows.acast.com/lore-drop/about); [Buttondown Lore Drop!](https://buttondown.com/loredrop/archive/coming-soon/)

### Inferences
- Avoid "Kisah", "Sejarah", "Kala", "Silam", "Zaman" + generic noun in ID, and "Tales/Lore/Archive/Chronicle" + adjective in EN. They are taken on YouTube and would not be searchable as a brand.
- Avoid anything close to "Kok Bisa". Pilar 1's series title "Kok Bisa, Negara Ini…?" sits next to an incumbent with ~5M subscribers. That is acceptable as a series title, but must not be used as a channel name.
- The brands named in the brief that I did not verify (Simple History, Oversimplified, The Infographics Show, Weird History, Company Man, Modern MBA, CTMVerse, Riko The Series, Nussa, Menjadi Manusia) are all well-known. None of my candidates resembles them.

### Gaps
- I did not collect subscriber counts or Social Blade data for the EN incumbents or for Indonesian TikTok "kisah nyata" and "dongeng" accounts, because I limited tool calls.
- TikTok saturation could not be measured, because TikTok blocks automated access.

## Brainstormed names + handle availability (shortlist)

### Takeaway
The strongest options are **Konon / Konon Tales** (a shared root, but it is a poor fit for Islamic content, see the caution below), **Hikaya (.id/.en)** (a shared root, but an Islamic-kids app has the same name) and **Kronika (.id/.en)** (a shared root, but an ID Kronika channel and IG account exist). For the ID-only account, the cleanest and most Islam-compatible picks are **Hikayat Kini**, **Lembar Zaman** and **Riwayat Kala**. In EN, coined compounds such as **Kronika Tales** and **Konon Tales** are clean. Most real-English combinations are taken.

### Cited Findings — ID account candidates (all checked 2026-11-07; TikTok = unverified for all)

| # | Name (handle) | Meaning / fit | YouTube | Instagram | Facebook | Conflict notes |
|---|---|---|---|---|---|---|
| 1 | **Hikayat Kini** (@hikayatkini) | "hikayat" is the classical Malay story genre, from Arabic *ḥikāya*. Fits legends, sahabat stories and history. | 404 = free | appears free | unverified (no public Page) | No conflict found. @hikayatku is taken on IG ("Hikayatku"); @hikayatales is taken on YT and IG ("Hikayat Tales"). |
| 2 | **Lembar Zaman** (@lembarzaman) | "pages of the ages". Neutral and respectful; works for Hijrah and Isra Mi'raj. | free | appears free | unverified | @lembarkisah is taken on YT, so avoid "Lembar Kisah". |
| 3 | **Riwayat Kala** (@riwayatkala) | "riwayat" = account or narration, also a hadith term. Sits naturally with Islamic content. | free | appears free | unverified | Several "Kala" channels exist (KisahKala, Kala Silam, Arsip Kala), so there is some similarity risk. |
| 4 | **Syahdan Kisah** (@syahdankisah) | "Syahdan" is the archaic opener of hikayat ("and so it was…"). | free | appears free | unverified | @syahdan is taken on YT (a personal channel). FB @syahdan.id is taken ("Zikri ID"). The name reads a little long. |
| 5 | **Konon** (@konon) / **Konon Kisah** (@kononkisah) | "konon" = "it is said". 5 letters, very brandable. | @konon free; @kononkisah free | both appear free (weak signal: a 5-letter IG handle being free is unusual, so confirm by hand) | unverified | No "Konon" channel found in web search. **Caution:** "konon" signals hearsay or legend. Using it for Qur'an- or sahih-hadith-based Islamic stories could read as calling them myths. It is fine for legends and mysteries, but risky for Hijrah and Isra Mi'raj. |
| 6 | **Hikaya.id** (@hikaya.id), a shared root with EN | Arabic/Malay "story". Islamic-friendly. | @hikaya free; @hikaya.id free | @hikaya is TAKEN (a dormant account, 14 followers); @hikaya.id appears free | @hikaya.id unverified; @hikaya returned an empty title (unclear) | Several apps use the name, including "Hikaya" by HIKAYA MEDIAS, an audio app on Islamic civilisation history for children aged 6–14, and "Hikaya Stories", an AI kids-story app. That is moderate brand-confusion risk. — [mwm.ai Hikaya](https://mwm.ai/apps/hikaya/6754205548); [App Store Hikaya](https://apps.apple.com/us/app/-/id1559014077) |
| 7 | **Kronika.id** (@kronika.id), a shared root with EN | "kronik/kronika" = chronicle | @kronika free; **@kronikaid TAKEN on YT ("Kronika")** | @kronika TAKEN ("William Kronika"); **@kronika.id TAKEN** ("Woodwork Clock") | **@kronika.id TAKEN (Page "Kronika")** | Conflicts on 3 platforms. Not recommended for ID. Usable only as **Kronika Tales** in EN. A web search found no notable Indonesian media brand called Kronika. |
| 8 | **Jejak Kisah** (@jejakkisah) | "traces of stories" | free | **TAKEN** ("jejak kisah") | unverified | Reject because of the IG conflict. |

Also YouTube-free: @kisahkronik (IG appears free), @hikayatku (IG taken), @riwayatkala.id, @lembarzaman.id, @hikayatkini.id.

### Cited Findings — EN account candidates (checked 2026-11-07; TikTok = unverified for all)

| # | Name (handle) | YouTube | Instagram | Facebook | Notes |
|---|---|---|---|---|---|
| 1 | **Kronika Tales** (@kronikatales) | free | appears free | unverified | A coined word gives a clean handle. Pairs with a "Kronika" umbrella, but the ID side has conflicts (see ID #7). |
| 2 | **Konon Tales** (@konontales) | free | appears free | unverified | **Shared-name option: Konon (ID) / Konon Tales (EN).** Has an exotic, memorable sound. English speakers will not know the word, so a tagline is needed. |
| 3 | **Konon Stories** (@kononstories) | free | appears free | unverified | A fallback to #2. |
| 4 | **Hikaya** (@hikaya.en, or @hikaya on YT) | @hikaya free; @hikaya.en free | @hikaya TAKEN (dormant); @hikaya.en appears free | unverified | **Shared-name option: Hikaya.id / Hikaya.en.** Shares its name with the apps listed above. @hikayatales and @hikayastories are taken on YT. |
| 5 | **The Lore Log** (@thelorelog) | free | appears free | unverified | @lorelog is taken on YT ("loreLOG"), and the *Lore* podcast brand is big, so there is similarity risk. — [Lore podcast](https://lorepodcast.com/about) |
| 6 | **Oddly Told** (@oddlytold) | free | **TAKEN** ("Oddly Told") | **TAKEN** (Page "Oddly Told") | Reject. An existing cross-platform brand already uses it. |
| 7 | **Truly Told** (@trulytold) | free | **TAKEN** (no display name) | unverified | Weak. @trulytold.en is free on YT. |
| 8 | **The Tale Room** (@thetaleroom) | free | **TAKEN** ("TheTaleRoom") | unverified | Reject or use a suffix. |
| – | Lore Drop (@loredrop) | free | TAKEN | unverified | Reject because of the existing Lore Drop podcast and newsletter. — [Acast](https://shows.acast.com/lore-drop/about) |
| – | Chroniclet (@chroniclet) | free | TAKEN (The Chronicle-Telegram newspaper) | TAKEN | Reject. |

Also YouTube-free with suffixes: @kronika.en, @kronika.tales, @hikaya.tales, @konontales, @tuturkala.en, @tuturkala.id. Note that @tuturkala on its own is taken on YT.

### Inferences
- **Shared-name options (at least 2, as required):**
  - (a) **Hikaya.id / Hikaya.en**. The best fit for Islamic content, at the cost of app-name confusion.
  - (b) **Konon / Konon Tales**. The most brandable, but it carries the hearsay connotation. If chosen, the Islamic seasonal series should be explicitly framed under a different series label such as "Kisah Islami", and the name should never be paired with Qur'anic events in a way that implies "konon".
  - (c) **Kronika Tales** for EN only. The ID side is conflicted.
- **Umbrella across the 3 pillars:** Konon, Hikaya and Kronika are story-specific, so they suit a "Kisah & Sejarah" pillar or a story-first umbrella, but not science or "world facts". General-curiosity umbrella words I tested are taken on YT: "Ternyata" ("dunia TERnyata"), "Rupanya" and "Turns Out". A true 3-pillar umbrella probably needs a coined word, which falls to the other pillar researchers.
- **Islamic-content fit, ranked:** Hikayat Kini ≈ Riwayat Kala ≈ Lembar Zaman ≈ Hikaya (good) > Syahdan Kisah (neutral) > Kronika (neutral) > Konon (risky).
- Length check (≤15 characters): every shortlisted handle passes. hikayatkini (11), lembarzaman (11), riwayatkala (11), syahdankisah (12), kononkisah (10), konon (5), hikaya.id (9), kronikatales (12), konontales (10), kononstories (12), thelorelog (10).

### Gaps
- **TikTok availability is unverified for all candidates**, because of the automated-access block and the disconnected browser extension. It must be checked by hand before deciding.
- Facebook results for personal-profile usernames are unverifiable without logging in. "unverified" in the tables does not mean "free".
- An Instagram "appears free" result is a weak signal. In particular, @konon (a short dictionary word) should be confirmed by hand.
- **Trademark check not done.** I did not search Indonesia's PDKI (pdki-indonesia.dgip.go.id) or USPTO/WIPO, because those are interactive search forms. The user should search "Hikaya", "Kronika" and "Konon" in classes 41 (entertainment/education) and 38 there before committing.
- Web searches for exact-name brands were only done for Konon, Hikaya, Kronika, Oddly Told, Truly Told and Lore Drop. Hikayat Kini, Lembar Zaman, Riwayat Kala and Syahdan Kisah were not web-searched, only handle-checked.
