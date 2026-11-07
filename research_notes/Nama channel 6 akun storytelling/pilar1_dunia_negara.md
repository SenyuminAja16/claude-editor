# Pilar 1 "Dunia & Negara": channel name candidates (ID + EN accounts)

Check date for all handle checks: **2026-11-07**. Method: plain `curl` from this machine, normal user agent, no spoofing, no login.
- **YouTube** `https://www.youtube.com/@{handle}`: HTTP 404 = handle not in use (reliable). 200 = taken. Test: random handle `zzqxnotreal8812` gave 404; `kokbisa` gave 200.
- **Instagram** `https://www.instagram.com/{handle}/`: taken profiles return an `og:title` like "Name (@handle) • Instagram photos and videos". Free or nonexistent handles return only the generic "Instagram" title. Tested on `kokbisa` (taken, og:title present, re-checked mid-batch) against the random handle (absent). Fairly reliable. Note that "appears free" can also mean a banned or reserved handle.
- **TikTok**: every request returns a ~1.4 KB WAF/JS challenge page ("Please wait...") for both real and fake handles. The same happened through WebFetch. **UNVERIFIED for all candidates.**
- **Facebook**: the same ~305 KB generic page with title "Facebook" (login wall) for real and fake handles. **UNVERIFIED for all candidates.**
- The Chrome browser extension (claude-in-chrome) was not connected, so pages could not be rendered. Playwright MCP was not available.
- Before committing, the user must manually check TikTok and Facebook (open `tiktok.com/@handle` while logged in, or try the name in the sign-up/rename screen without submitting).

## Q1: Existing channels in the niche and saturated words to avoid

### Takeaway
The biggest naming risk in Indonesia is **"Kok Bisa?"**. It is a large Indonesian animated motion-graphic education channel (about 4–5 million subscribers), so the planned series title "Kok Bisa, Negara Ini…?" and any "kok bisa/kok gitu" channel name would look derivative or confusing. In both languages, generic words such as Fakta/Dunia/Jelajah/Keliling and Globe/World/Atlas/Planet/Passport + Tales/Quirk/Odd are heavily taken at the handle level.

### Cited Findings
- Kok Bisa? was founded on 15 June 2015 by Gerald Sebastian, Yoga Yudistira and Alvin Dwisaputra. It explains science through motion-graphic animation. Reported subscriber counts are 4.26–4.4M (undated podcast page) and 5M (Mercu Buana thesis abstract). It was the first Indonesian education channel to reach 1M — [sothisismywhy](https://www.sothisismywhy.com/?p=4284); [Detik](https://inet.detik.com/cyberlife/d-4182955/luar-biasa-anak-muda-indonesia-dapat-penghargaan-dari-youtube); [Mercu Buana repo](https://repository.mercubuana.ac.id/90660/2/02%20abstrak.pdf); [Liputan6](https://www.liputan6.com/tekno/read/2321586/kok-bisa-channel-youtube-dengan-video-edukatif-yang-menghibur)
- Handle `@kokbisa` is taken on YouTube (200) and on Instagram ("Kok Bisa (@kokbisa)") — direct check, 2026-11-07, https://www.youtube.com/@kokbisa, https://www.instagram.com/kokbisa/
- Arsypedia is another Indonesian channel that mixes education, humor and animation — [GNFI](https://www.goodnewsfromindonesia.id/2020/08/24/bercerita-dan-berbagi-inspirasi-melalui-animasi)
- In English, Geography Now (a country-by-country series covering all UN members, ~4M subs) is the most often recommended geography channel. GEOgraphy Focus, General Knowledge, Geography Geek and MrSpherical also appear in lists — [creatordb Geography Now](https://creatordb.app/creatorstats/geographynow/); [ytubeinfluencers](https://ytubeinfluencers.com/category/geography/); [kunalxtech list](https://kunalxtech.blogspot.com/2025/11/best-youtube-channels-to-learn-world-maps-and-geography-facts.html)
- "Faceless geography facts" is now a promoted AI-faceless niche, with guides from Vexub and Fluxnote, which suggests generic names in this space are crowded — [Vexub](https://vexub.com/blog/geography-facts-faceless-youtube); [Fluxnote](https://fluxnote.io/guides/faceless-geography-facts-youtube)
- **Handles found TAKEN (2026-11-07, direct checks; YT = YouTube, IG = Instagram):**
  - ID: `faktanegara` (YT), `faktadunia` (IG), `jelajahdunia` (YT+IG), `penjelajahdunia` (IG), `kelilingdunia` (YT+IG), `kelilingbumi` (YT+IG), `duniaunik` (IG), `ceritanegara` (YT+IG), `bumibercerita` (YT+IG), `petacerita` (YT+IG), `kepodunia` (YT+IG), `keponegeri` (YT), `duniakokgitu` (YT+IG), `ternyatadunia` (YT), `ohternyata` (YT+IG), `ternyatagitu` (YT+IG), `putarbumi` (YT+IG), `bumikepo` (YT+IG), `nyasardunia` (IG), `singgahdunia` (IG), `kepoin` (IG)
  - EN: `globetales`, `spintheglobe`, `pinpointplanet`, `passporttales`, `oddplanet`, `quirkyplanet`, `planetquirk`, `worldwhys`, `globegossip`, `globedrop`, `globepop`, `globezoom`, `zoomglobe`, `oddglobe`, `planetwhy`, `globetold`, `globbo`, `curioworld`, `curiotoon`, `curiotales`, `whytoons`, `earthyarns` (IG) are all taken on YT and/or IG. `globewhys`, `whyplanet`, `whythiscountry`, `globequirks`, `globeyarns` and `globetoonsworld` are taken on YT only.

### Inferences
- The series title "Kok Bisa, Negara Ini…?" should be renamed (e.g. "Kepo Negara: …", "Lho, Negara Ini…?" or "Kenapa Negara Ini…?"). Otherwise viewers may assume it belongs to Kok Bisa?. Kok Bisa? also does motion-graphic animation, so the overlap is in both format and wording.
- Avoid names built on Fakta/Dunia/Jelajah/Keliling/Cerita (ID) and Globe/Planet/World + Tales/Odd/Quirk/Why (EN). Most of them are taken, and the free ones are hard to tell apart.

### Gaps
- I found no reliable list of the top Indonesian TikTok "fakta negara" accounts. Searches returned only general TikTok statistics. Current subscriber counts for RealLifeLore, Wendover, Half as Interesting, Atlas Pro, Brainy Dose, Ruhi Çenet and Geo History were not checked (time limit). They are well known, but no numbers are cited here.
- Kok Bisa?'s exact current subscriber count was not checked.

## Q2: Brainstormed candidates (ID, EN, shared, umbrella)

### Takeaway
The surviving names are clear-meaning, ≤15 characters, and **appear free on both YouTube and Instagram**: ID = Mampir Negara, Kepo Negara, Putar Globe, Nyasar Negara, Muter Bumi, Mampir Dunia, Singgah Negara, Cerita Globe. EN = Globetoon, Spinny Globe, Globe Yarn, Why World, Tiny Globe (IG taken). Globetoon (+ "ID"/".id") and Spinny Globe (+ "ID") work as shared names. Kepotoon is the best ID umbrella name for all 3 pillars.

### Cited Findings (availability checked on 2026-11-07; TT = TikTok, FB = Facebook)
**Indonesian account**
| Name | Handle | Chars | YouTube | Instagram | TikTok | Facebook | Web search for exact name |
|---|---|---|---|---|---|---|---|
| Mampir Negara | mampirnegara | 12 | 404, appears free | appears free | unverified | unverified | no exact-name brand found ([search: "Mampir Negara"/"Kepo Negara"/"Nyasar Negara"] returned only dictionary hits) |
| Kepo Negara | keponegara | 10 | 404, appears free | appears free | unverified | unverified | no exact-name brand found (same search). Note: `kepodunia` and `keponegeri` are taken |
| Putar Globe | putarglobe | 10 | 404, appears free | appears free | unverified | unverified | not searched separately. `putarbumi` is taken. Ties directly to the 3D globe hook |
| Nyasar Negara | nyasarnegara | 12 | 404, appears free | appears free | unverified | unverified | no exact-name brand found. `nyasardunia` is IG-taken |
| Muter Bumi | muterbumi | 9 | 404, appears free | appears free | unverified | unverified | not searched |
| Mampir Dunia | mampirdunia | 11 | 404, appears free | appears free | unverified | unverified | not searched |
| Singgah Negara | singgahnegara | 13 | 404, appears free | appears free | unverified | unverified | not searched. `singgahdunia` is IG-taken |
| Cerita Globe | ceritaglobe | 11 | 404, appears free | appears free | unverified | unverified | not searched (`globecerita` is also free on both) |
| Negara Unik | negaraunik | 10 | 404, appears free | appears free | unverified | unverified | too generic or descriptive, hard to trademark |
| (avoid) Negeri Kok Gitu | negerikokgitu | 13 | free | free | — | — | rejected: too close to "Kok Bisa?" |

ID suffix variants checked: `mampirnegaraid` and `putarglobeid` are free on YT and IG.

**English account**
| Name | Handle | Chars | YouTube | Instagram | TikTok | Facebook | Web search for exact name |
|---|---|---|---|---|---|---|---|
| Globetoon | globetoon | 9 | 404, appears free | appears free | unverified (WebFetch got "Please wait..." challenge) | unverified | no company, show or product by this exact name. Nearest are Spacetoon (Arab kids' TV channel) and the "Globe" telco (Philippines) — [search](https://en.wikipedia.org/wiki/Spacetoon) |
| Globetoons | globetoons | 10 | 404, appears free | appears free | unverified | unverified | as above |
| Spinny Globe | spinnyglobe | 11 | 404, appears free | appears free | unverified | unverified | no channel found. Results were globe-shaped yarn-holder products — [search result example](https://stitchinpost.com/products/the-yarnit-yarn-holder) |
| Globe Yarn | globeyarn | 9 | 404, appears free | appears free | unverified | unverified | knitting/yarn sense collides with real products ("Yarn Over the Globe" knitting series) — [KnitLeaks](https://knitleaks.substack.com/p/newsletter-3). `globeyarns` is YT-taken |
| Why World | whyworld | 8 | 404, appears free | appears free | unverified | unverified | not searched. Generic. `whyworldtoon` is also free on YT and IG |
| Tiny Globe | tinyglobe | 9 | 404, appears free | **taken** | unverified | unverified | IG conflict, so second-tier |

**Shared name across ID + EN (suffix)**
- **Globetoon** (EN) / **Globetoon ID** (ID): `globetoon`, `globetoonid` and `globetoon.id` are all free on YT and IG. `globetoonworld` and `globetoonsid` are also free.
- **Spinny Globe** / **Spinny Globe ID**: `spinnyglobe` and `spinnyglobeid` are free on YT and IG. Weakness: the ID audience may not know the word "spinny".
- **Mampir Negara / Mampir Negara EN** works in a pinch (`mampirnegaraid` free), but "Mampir" means nothing to an English audience.

**Umbrella across 3 pillars (Dunia / Tubuh & Sains / Kisah & Sejarah)**
- **Kepotoon** (`kepotoon` and `kepotoonid` free on YT and IG). "Kepo" (curious) covers any pillar: Kepotoon Dunia / Kepotoon Tubuh / Kepotoon Sejarah. This is ID slang, so for EN pair it with Globetoon or Why World.
- **"-toon" family**: Globetoon (world), plus sibling names to be checked for other pillars (e.g. "Bodytoon", "Historytoon"; not checked).
- **Why World / WhyWorldToon** (EN): "why" fits every pillar (Why your body…, Why history…), but the name is generic.
- `ternyatatoon` is free on YT and IG but awkward. `ohternyata` and `ternyatadunia` are taken.

### Inferences
- Strongest ID picks: **Mampir Negara** (warm and easy to say), **Kepo Negara** (playful slang, a natural replacement for "Kok Bisa"-style hooks: "Kepo Negara: Kok Jepang Gak Ada Tempat Sampah?") and **Putar Globe** (matches the visual hook).
- Strongest EN pick and best shared brand: **Globetoon** (short, coined, says "globe + cartoon" = the format, nothing found by that exact name). Coined words are also easier to trademark.
- Descriptive names (Negara Unik, Why World) are weak for trademark purposes and easy to copy.

### Gaps
- TikTok and Facebook availability is unverified for every candidate (bot wall or login wall). This must be checked manually before deciding.
- Web conflict searches were only run for Globetoon, Mampir/Kepo/Nyasar Negara and Spinny Globe/Globe Yarn. The others did not get an exact-name web search.

## Q3: Trademark sanity check

### Takeaway
No formal PDKI (DJKI) or USPTO database query was done. Both are dynamic search apps that cannot be queried with simple fetches, and I hit the time and tool-call limit. The only screen was web searches, which found no exact-name brand for Globetoon, Mampir Negara, Kepo Negara, Nyasar Negara or Spinny Globe.

### Cited Findings
- Exact-name web search for "Globetoon/Globetoons" found nothing. Nearest similar marks: Spacetoon (Arab children's channel) and Globe Telecom (PH) — [Spacetoon Wikipedia](https://en.wikipedia.org/wiki/Spacetoon); [Globe/Cartoon Network](https://tbivision.com/2016/07/14/cartoon-network-launching-streaming-apps-asia)
- Exact-name search for "Mampir Negara"/"Kepo Negara"/"Nyasar Negara" returned only generic "negara" pages — [KBBI negara](https://www.kbbi.web.id/negara)

### Inferences
- "Globe" by itself is a registered telco brand in the Philippines (Globe Telecom). "Globetoon" is a compound and a different class of goods, so the risk looks low, but this is not legal advice.
- Before launch, search pdki-indonesia.dgip.go.id (class 41: entertainment/education services) and USPTO TESS/Trademark Search for the final 1–2 names.

### Gaps
- PDKI/USPTO results were not obtained. A formal check is still needed.
