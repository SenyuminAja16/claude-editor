# Themes and concepts for Indonesian long-form (8–25 min, 16:9) faceless/animated video: demand, competition, RPM, and fit for Turis Apes

**Method and caveats (read first)**
- **Primary data: 2026 long-form search sample.** I ran YouTube search through yt-dlp with YouTube's own search filters: "upload date: this year" (2026, Jan–11 Nov) plus duration "4–20 min" or ">20 min". The filter strings were `sp=EgYIBRABGAM=` and `sp=EgYIBRABGAI=`.
  - 25 concepts × 3 Indonesian queries × 2 duration buckets × 30 results, about 3,600 results in total. I kept only videos ≥8 min and deduplicated per concept.
  - I excluded mega or global channels that can't be compared (MrBeast/Beast Reacts, Brent Rivera, BBC, Kurzgesagt, TED, Bright Side).
  - Raw data is in `/tmp/claude-1000/-home-ahmad-mafaza-afnani-Documents-claude-editor/0bf11d2d-9464-4c08-8c91-7cc313b6cd09/scratchpad/panjang/raw/`. The table is in `.../panjang/tabel_2026.txt`, the queries in `.../panjang/konsep.txt`, `konsep2.txt` and `konsep3.txt`, and the scripts are `cari.py` and `analisis.py`.
- **Secondary data: all-time sample.** I also ran `python3 tools/cek_topik.py --batch .../panjang/cek_batch.txt --json .../panjang/cek.json --judul 3 -n 30` with one EN and one ID query per concept, with no date filter. Output is in `.../panjang/cek.out`, and the long-only re-cut is inline below.
- **Channel size.** Current subscriber counts come from yt-dlp channel metadata for 557 channels (`.../panjang/subs.json`). The "last 30 uploads" medians come from each channel's /videos tab (`recent.py`). Those view counts are rounded by YouTube (e.g., 3.45M).
- **Biases.**
  1. Search ranks proven winners, so medians describe what *wins in search*, not what a new upload earns.
  2. Subscriber counts are current, not the count at upload time.
  3. YouTube showed many Indonesian titles auto-translated to English. I did not use `youtube:lang=id`, because it breaks view counts. Channels are still Indonesian.
  4. **Multi-language audio and dubbed global creators** (Joe HaTTab, Ruhi Çenet, TerraHijau = dubbed pet channel, Nick Kratka, Drew Binsky, Heavens Blight) inflate the "Indonesian" results for animals, danger and travel.
  5. Some queries are noisy: INDOVS picked up sports matches, and KOMEDI/DONGENG picked up kids' cartoons.
- **Concentration metric.** "top1/top3 share" is the share of all long-form views in the concept sample that belongs to the biggest one or three channels.

---

## Q1. Indonesian long-form demand and concentration for candidate concepts (2024–2026)

### Takeaway
In 2026, Indonesian long-form demand is highest for (a) **2D animated comedy/drama with recurring characters** (Rizky Riplay, Doracimin, Tekotok), (b) mystery, (c) folk tales and animated history, and (d) animals and danger. Each of these is concentrated in a few big channels or diluted by dubbed global creators. "Country facts", "why rich/poor", "Indonesia vs dunia" and "sisi gelap bisnis" sit in the middle: medians of about 80K–140K, 12–15 videos ≥1M each, and low concentration (top channel 10–20% of views). Pure economy, "apa jadinya", space, body and geopolitics are weak in 2026 search: medians of 5K–38K, and they are owned by presenters such as Ferry Irwandi, Raymond Chin and Deddy Corbuzier. Small-channel "breakthroughs" are real but mostly **one-off hits**. Their last-30 medians are usually <10K.

### Cited Findings

**A. 2026 long-form (≥8 min) search table** (25 concepts, ~110–160 unique long videos each; tool output in `.../panjang/tabel_2026.txt`)

| Concept (code) | n | Median views | ≥100K | ≥1M | Channels with a ≥1M video | Top-1 share | Top-3 share | Top channel |
|---|---|---|---|---|---|---|---|---|
| Animasi komedi (KOMEDI) | 139 | 798K | 124 | 62 | 25 | 0.42 | 0.59 | Rizky Riplay |
| Kartun animasi drama (KARTDRAMA) | 149 | 514K | 131 | 44 | 15 | 0.43 | 0.68 | Rizky Riplay |
| Cerita rakyat/dongeng animasi (DONGENG) | 136 | 431K | 96 | 38 | 12 | 0.18 | 0.53 | Cerita Kartun Anak (kids) |
| Misteri/kasus (MISTERI) | 120 | 402K | 80 | 37 | 16 | 0.39 | 0.59 | Nadia Omara |
| Animasi sejarah (ANIMSEJ) | 124 | 367K | 92 | 31 | 18 | 0.20 | 0.40 | Rizky Riplay |
| Hewan berbahaya/aneh (HEWAN) | 146 | 196K | 89 | 33 | 14 | 0.26 | 0.54 | TerraHijau (dub) |
| Tempat/negara berbahaya, survival (BAHAYA) | 143 | 167K | 84 | 20 | 15 | 0.29 | 0.41 | Joe HaTTab (dub) |
| Sejarah Indonesia/Nusantara (SEJID) | 120 | 144K | 64 | 23 | 11 | 0.19 | 0.47 | Gromore Studio Series |
| Indonesia vs dunia (INDOVS)* | 152 | 140K | 88 | 12 | 11 | 0.10 | 0.24 | Sepulang Sekolah |
| Sisi gelap bisnis/industri (SISIGELAP) | 159 | 137K | 87 | 15 | 12 | 0.16 | 0.34 | Kendati Demikian |
| Fakta unik negara (TRAVEL) | 131 | 130K | 70 | 13 | 12 | 0.19 | 0.40 | TyoJB |
| Countryballs (CBALL) | 113 | 128K | 64 | 11 | 9 | 0.16 | 0.33 | dufrens22 |
| Turis Indonesia di luar negeri (TURISID) | 147 | 118K | 76 | 17 | 15 | 0.06 | 0.19 | Edward Halim (vlog) |
| Biaya hidup/gaji/harga (BIAYA)* | 148 | 95K | 73 | 27 | 15 | 0.25 | 0.48 | Medy Renaldy (unboxing noise) |
| Kenapa negara kaya/miskin (NEGKAYA) | 137 | 78K | 61 | 13 | 10 | 0.48 | 0.61 | Ruhi Çenet (dub) |
| Sejarah negara dalam X menit (NEGANIM) | 138 | 70K | 64 | 29 | 20 | 0.17 | 0.40 | Rizky Riplay |
| Manusia purba / "rasanya hidup di zaman" (PURBA) | 142 | 54K | 55 | 5 | 4 | 0.23 | 0.45 | Suara Berkelas (podcast noise) |
| Sejarah kelam dunia (SEJGELAP) | 151 | 47K | 68 | 19 | 12 | 0.27 | 0.42 | Nadia Omara |
| Uang dalam animasi / "kenapa bisnis tutup" (UANGANIM) | 152 | 46K | 65 | 15 | 12 | 0.12 | 0.30 | Raditya Dika (noise) |
| "Kenapa negara ini / rahasia negara ini" (KENAPANEG) | 158 | 40K | 54 | 8 | 8 | 0.12 | 0.29 | GHAZALIYIN |
| Luar angkasa (SPACE) | 133 | 38K | 46 | 2 | 2 | 0.18 | 0.41 | Nasi Angkasa |
| Tubuh manusia (TUBUH) | 137 | 31K | 51 | 7 | 6 | 0.15 | 0.41 | (mixed, podcasts) |
| Ekonomi/harga/rupiah (EKON) | 147 | 30K | 50 | 6 | 5 | 0.24 | 0.48 | Ferry Irwandi |
| Geopolitik (GEOPOL) | 149 | 16K | 52 | 6 | 6 | 0.11 | 0.31 | Ardhianzy / presenters |
| Apa jadinya jika (APAJADI) | 139 | 5K | 29 | 3 | 3 | 0.13 | 0.34 | Deddy Corbuzier (podcast) |

*Noisy query set; see caveats. — Source: yt-dlp YouTube search with 2026 + duration filters, `.../panjang/raw/*.json`, `analisis.py`

**B. All-time comparison** (`cek_topik.py`, n=30, Indonesian query, long ≥8 min only; re-cut of the `tools/.cache/cek_topik` entries):
- cerita rakyat animasi: median **5.18M**, 23 ≥1M, but only 9 channels.
- indonesia vs negara lain: 2.92M, 15 ≥1M (mostly Countryballs and football).
- sejarah kelam dunia: 1.17M, 15 ≥1M.
- hewan paling berbahaya: 1.06M, 15 ≥1M.
- tempat paling berbahaya: 706K, 13 ≥1M.
- misteri dunia terpecahkan: 638K, 8 ≥1M.
- sejarah indonesia animasi: 494K.
- misteri luar angkasa: 378K, 10 ≥1M.
- fakta unik negara di dunia: 332K, 9 ≥1M, 11 channels.
- kenapa negara ini miskin: 247K.
- kenapa negara ini kaya: 136K.
- sisi gelap bisnis: 133K.
- apa yang terjadi pada tubuh: 75K (only 8 long results).
- apa jadinya jika: 52K (only 5 long results; Kok Bisa's older hits rank in the general search).
- kenapa harga naik ekonomi: 40K.
- geopolitik dijelaskan: 4.6K.

Older evergreen winners (Sisi Terang, Kok Bisa, Gromore) inflate the all-time numbers. That is why sejarah kelam drops from 1.17M all-time to 47K in 2026. — `.../panjang/cek.out`, `cek.json`

**C. Top 2026 long videos per relevant concept** (views, length, channel, current subs). Tool output in `analisis.py <CODE>`.
- **TRAVEL / country facts:** The winners are single-country deep dives, not "10 fakta" listicles.
  - [Tan Globe Indo, "Negara TERPISKIN dan TERKOTOR… INDIA" 4.82M, 25 min](https://www.youtube.com/watch?v=Kv-cg5AaJUY); the channel has 119K subs and a last-30 median of only 9.85K.
  - [U J E N, "BELANDA: Negara kecil penuh dengan keajaiban" 2.13M, 12 min](https://www.youtube.com/watch?v=FtRkc82KJtY); the channel has **10.9K subs** and a last-30 long-form median of **421.5K** (8 long videos).
  - [TyoJB, "Tanjung Verde" 2.09M, 23 min](https://www.youtube.com/watch?v=PAX7JKrOpzI); the channel has 739K subs, but its last-30 median has fallen to **15.5K**.
  - VanDjen Media: "Kazakhstan, negara seindah Swiss, biaya hidup semurah Indonesia" 1.19M and "Norwegia, negara terkaya yang tidak pamer kekayaan" 1.07M. The channel has 174K subs and a last-30 median of 109K.
  - The only clearly "weird country facts" listicle near the top is [Satoe Jari 207K](https://www.youtube.com/watch?v=vBQ0cPDSrBs) (2.08K subs, last-30 median 1.25K).
  - Several "10 Negara Paling Aneh" uploads from small channels got 19–3,139 views (TV kuno, Awand TV, Kelas Mr Iman).
- **NEGKAYA / why rich or poor:**
  - Sepulang Sekolah (presenter on camera, 2.49M subs, last-30 median **821.5K**): "BANGLADESH MAKIN KAYA" 2.29M, "KENAPA KORUT JADI KAYA RAYA?" 1.23M, "SISI GELAP SINGAPORE!" 1.12M, "FILIPINA MAKIN KAYA, TAPI RAKYATNYA TETAP MISKIN" 981K.
  - [Kompas.com FILONOMICS, "Diembargo 40 tahun, kenapa Iran bisa punya ribuan rudal?" 2.09M](https://www.youtube.com/channel/UCfQHaUbD0oEBH_FRYHE5qIg).
  - [Sepulang Sekolah channel](https://www.youtube.com/channel/UCfQHaUbD0oEBH_FRYHE5qIg)
- **INDOVS / Indonesia compared:**
  - INVOICE Indonesia, "Mengapa tidak ada kota besar di selatan Pulau Jawa?" 2.96M, 9 min. The channel has 1.77M subs and a last-30 median of 92K.
  - [Javanese Stories](https://www.youtube.com/watch?v=W6_ZUanqW9w), AI-illustrated: "Taktik rahasia Daendels…" **4.44M** and "Mengapa Belanda takut dengan selatan Jawa" 1.31M. The channel has **21.6K subs**, but its last-30 median is 36K.
  - INVOICE, "Kenapa pabrik dunia memilih Vietnam, bukan Indonesia?" 670K.
- **SISIGELAP / business dark side:**
  - [Kendati Demikian, "Sisi gelap negara tepung" 3.02M](https://www.youtube.com/watch?v=zoF10HW3CPc) and "Sisi gelap industri pengiriman cepat" 1.16M. The channel has 245K subs and a last-30 median of **179K**.
  - Rory Asyari, "Kisah jatuhnya Mixue" 3.02M.
  - Bennix, "Rahasia di balik ramainya Mie Gacoan" 2.86M.
  - Nyonya Meneer collapse stories came from three different channels: [Kisah Masa Lalu 2.11M](https://www.youtube.com/watch?v=r6BBteCe9dY) (8.4K subs; last-30 median **212**), [Fuel of Legends 1.97M](https://www.youtube.com/watch?v=1KEi9nRPOgg) (37K subs, last-30 median 42K), and Bennix 1.69M.
  - [Nalar 404, "National" brand 669K](https://www.youtube.com/watch?v=BWLfRdCDFY8) (11.2K subs).
- **BAHAYA:**
  - Dubs dominate: Joe HaTTab, Haiti gangs, 27.4M; Ruhi Çenet, Oymyakon, 2.41M; Ruhi Çenet, CECOT, 1.49M.
  - Native: SosialHits, "11 lokasi paling aneh" 4.11M; Singkat Cerita, "10 tempat paling dilarang di Indonesia" 2.05M.
  - Small: Horizon Docs (17.6K subs) mercusuar 935K; Atavia (2.2K subs) 514K; [Story STUDIO](https://www.youtube.com/channel/UCa_wDRQHDEVEVtMsuHbwRhA) (2.8K subs) "Aldi Adilang" 718K.
- **HEWAN:**
  - TerraHijau Indonesia (597K subs; appears to be a dub of a US pet channel) "$1 vs $100,000 pet snake" 9.72M.
  - Nick Kratka (dub) 22.1M.
  - [Bang Miki](https://www.youtube.com/watch?v=VnSyJJ5xpZ8) (504K subs, last-30 median 213.5K), India lions 6.20M.
  - [Edukasi Dunia Satwa](https://www.youtube.com/watch?v=V0Tk1y-03RA) (115K subs), "10 makhluk mitos" 3.54M, but its last-30 median is 48.5K.
- **MISTERI:**
  - Nadia Omara (18.6M subs) holds 12 of the top 15 2026 long videos (2.0–4.6M each).
  - Faceless "iceberg/explained" channels break through:
    - [Gelap Kun](https://www.youtube.com/watch?v=WNqlgJ2kEeI) (**34.1K subs**, last-30 long median **742K**): "Misteri paling GELAP dari kartun Spongebob" 2.22M, "Tragedi kecelakaan paling kelam Indonesia dijelaskan dalam 13 menit" 1.62M.
    - [Singkat Saja](https://www.youtube.com/watch?v=pJF6OE5TSBk) (40K subs, last-30 median 140.5K): deep sea 2.19M.
    - [Fakta Singkat](https://www.youtube.com/watch?v=t34SbSY3pJ8) (33.1K subs, last-30 median 181K): "Internet mysteries finally solved" 1.78M.
- **DONGENG / folk tales:**
  - [Gromore Studio Series](https://www.youtube.com/watch?v=tU42XEH3Z_E) (3D, 1.88M subs, last-30 median **842.5K**, average 21 min).
  - [Riri – Magic Tales](https://www.youtube.com/channel/UC7GZguUCh8gdEs-VKhWqkWA) (2.86M subs, last-30 long median 712K).
  - Kids' 3D channels (Cerita Kartun Anak Anak: Jungle Book 11.1M).
  - Small: Dibikin Cerita (6K subs) Jaka Tarub 1.53M; ALURITA (6K subs) Prambanan 736K.
- **2D comedy/drama animation (KARTDRAMA/KOMEDI):**
  - [Rizky Riplay](https://www.youtube.com/watch?v=CZyI7BcqJCg) has **14.7M subs** and a last-30 median of **3.45M**. All of its last 30 uploads are ≥8 min, averaging 16 min. Its themes are everyday-Indonesia satire: "Azab penjual penyetan ikan sapu-sapu (dibilang patin)" 9.85M, "Gubernur Lucknut – mark up perbaikan jalan" 4.37M, "Persaingan pedagang sayur" 5.64M, and "Pelayan rasis – bule diagungkan" 4.93M.
  - [Doracimin](https://www.youtube.com/watch?v=YWsBcIGsfpo) (3.76M subs, last-30 long median 757K): "Kompilasi 10 Rb di tangan istri yang tepat".
  - [Tekotok](https://www.youtube.com/watch?v=aPkuCMpd39k) (7.63M subs).
  - Social Blade lists Rizky Riplay at 14.3M subs, ~3.55B views and 1,097 videos, with the channel created in 2010. — [Social Blade](https://socialblade.com/youtube/handle/rizkyriplay/videos); [vidIQ](https://vidiq.com/youtube-stats/channel/@rizkyriplay/)
  - Small clones exist: [MALAM 1 SURO](https://www.youtube.com/watch?v=NA-rmn1sNao) (20.3K subs) 1.48M but last-30 median 9.65K; [yas.animasi](https://www.youtube.com/watch?v=9vuRQCAj1KY) (12.5K subs) 607K but median 8.4K; [Terong Animasi](https://www.youtube.com/watch?v=HKolSIfdTTw) (3.5K subs) 468K, median 21K.
- **Countryballs:**
  - [dufrens22](https://www.youtube.com/watch?v=hjeKDPsWj-g) (1.79M subs): long compilations 3.63M; its "Indonesia vs Mexican Cartel" countryballs movie was 1.82M all-time.
  - [Bulgarian Countryball](https://www.youtube.com/watch?v=eRhc-9AHsKQ) (385K subs, last-30 long median **1.65M**, Indonesian-language "Sejarah Amerika Serikat (lengkap)" 1.50M, "Perang Dunia 1 (lengkap)" 905K). It appears to be a foreign studio publishing in Indonesian.
  - History in Countryballs (37K subs), "WW2 in 8 minutes" 2.24M.
- **Animated history and "manusia purba" POV:**
  - [HIPOTESA PURBA](https://www.youtube.com/watch?v=bGH-KD0yb6E) (2D cartoon caveman character, 13.2K subs): "Seperti apa rasanya jadi orang kaya di zaman purba?" 1.14M, but last-30 median only **5.4K**.
  - [Apiyu](https://www.youtube.com/watch?v=6zxEzykaMGE) (same 2D caveman format, 1.37K subs): 377K, last-30 median 611.
  - Ceritika (8.6K subs) 309K, median 5.75K.
  - numu: "Manusia purba saat malam dingin" 802K.
  - [Historibnu](https://www.youtube.com/watch?v=RYCGxal_q6Q) (AI-illustrated, 7.7K subs): "Sejarah Mesir dalam 12 menit" 661K, median 39K.
- **Money in animation (UANGANIM):**
  - [Analis Lugas](https://www.youtube.com/watch?v=fC9VK5FEw_w) (stick-figure doodle, **569 subs**): "Apa jadinya jika 1 Rupiah = 1 Dolar?" 715K; last-30 median 627.
  - [Saga Saudagar](https://www.youtube.com/watch?v=AffQA-tOL0E) (2D cartoon, **282 subs**): "Kenapa Karen's Diner Jakarta tutup?" 368K; last-30 median 105.
  - EKON is otherwise owned by presenters: [Ferry Irwandi "Mengapa Rupiah terus melemah?" 3.10M](https://www.youtube.com/watch?v=2FPx1_CUzYQ), Raymond Chin, Bennix, Astronacci.
- **SPACE:** [Nasi Angkasa](https://www.youtube.com/watch?v=sar-RC0PNOE) (805K subs) has a last-30 median of only 49.5K. Only 2 of 133 2026 space long videos reached ≥1M.
- **Recency of the big incumbents (last 30 uploads):**
  - Kok Bisa: median 525.5K, but only 3 of its last 30 uploads are long.
  - SosialHits: 72.5K (2.33M subs).
  - Calon Sarjana: 132.5K (13.1M subs).
  - Geografyi (map-based faceless): 163.5K (556K subs).
  - Redaksi Konspirasi (faceless, footage): 677K (929K subs).
  - Jaya Edutainment 2: 31.5K.
  - DuniaScope: 3.5K.
  - Source: `recent.py` output in this session.

**D. Small-channel breakthroughs** (2026 long videos ≥300K from channels currently <150K subs)
- ANIMSEJ 29 of 79 ≥300K long videos.
- KARTDRAMA 31/112.
- HEWAN 24/62.
- SISIGELAP 24/61.
- BAHAYA 18/61.
- TURISID 18/55.
- MISTERI 17/66.
- INDOVS 16/48.
- TRAVEL 15/42.
- TUBUH 15/30.
- DONGENG 15/80.
- SEJID 12/52.
- NEGKAYA **4/44**.
- CBALL **4/38**.
- EKON **3/28**.

Source: `.../panjang/subs.json` cross-referenced with the raw data.

### Inferences
- **Lightly contested lanes where small faceless channels do hit.** "Sisi gelap bisnis/merek Indonesia", "kenapa negara/kota X begini" (Indonesia-anchored geography and history), single-country deep dives, and faceless iceberg/"dijelaskan dalam X menit" mystery all show this. They have the most small-channel ≥300K hits and low top-1 shares (0.10–0.20).
- **Concentrated or blocked lanes.**
  - Mystery (Nadia Omara 39% of views) and 2D comedy-drama (Rizky Riplay 42–43%) are concentrated.
  - "Kenapa negara kaya/miskin" is presenter-led (Sepulang Sekolah) and dub-led (Ruhi Çenet): only 4 small-channel hits.
  - Economy is presenter-led.
- **Small-channel "breakthroughs" are mostly one-hit lottery tickets.**
  - Analis Lugas, Saga Saudagar, Apiyu, HIPOTESA PURBA, Kisah Masa Lalu, MALAM 1 SURO and yas.animasi each had a 300K–2M video, but their typical recent upload earns 100–10K views.
  - The only small channels with *sustained* high medians were U J E N (421K), Gelap Kun (742K), Fakta Singkat (181K) and Singkat Saja (140K). All of them are country or mystery explainers with strong single-topic titles.
- **"Fakta unik negara" listicles are oversupplied and weak in 2026.** The winning country format is "one country + a paradox in the title": "seharusnya miskin & tenggelam", "seindah Swiss, semurah Indonesia", "negara terkaya yang tidak pamer".
- Space, the body, "apa jadinya" and geopolitics look **weak for a new long-form channel in 2026** in this sample. This is an inference from search data, which under-samples browse-driven views.

### Gaps
- Search samples can't show browse or suggested traffic, retention, or audience age. I had no access to actual upload dates beyond the "this year" filter.
- Current subscriber counts may hide channels that were small when they hit.
- I did not verify whether Bulgarian Countryball, TerraHijau and Heavens Blight are dubs. The judgment is from titles and naming only.
- I could not measure audience age. Countryballs and 2D drama likely skew young, but I found no data.

---

## Q2. Long-form RPM by niche for Indonesian audiences

### Takeaway
No public source gives a reliable Indonesia-specific long-form RPM by niche. The best numbers are these:
- A tool-network average of **≈$0.13 per 1,000 views** from Indonesian viewers. It covers all formats and the sample is undisclosed.
- A blended estimate of **≈$0.49** for Kok Bisa (prior note).
- India-proxy estimates of roughly **$0.25–3.5 for education** vs **$0.06–0.9 for entertainment** and **$0.02–0.16 for kids**.

Niche ranking (education/finance > entertainment > kids) is directionally consistent across sources. Within-niche spread is wider than between-niche spread. Ads only pay meaningfully at millions of long-form views per month.

### Cited Findings
- **[PRACTITIONER, Dynamoi]** Indonesia creator RPM is **$0.134 per 1,000 views** (9 Nov 2025 – 8 Nov 2026), rank 74 of 87 markets. Monthly values range from $0.43 (Jan 2026) to $0.070 (May 2026), and playback CPM is $1.03. Channels connected to Dynamoi only; channel count not stated; no long/short split. — [Dynamoi](https://dynamoi.com/data/youtube-adsense-rpm/id)
- **[PRACTITIONER, AIR Media-Tech, 300 channels, May 2025–May 2026, YouTube Studio data, global audiences]** Median RPM by niche:
  - Education & Science $10.22 (P25–P75 $2.31–19.50)
  - Lifestyle $2.98
  - News & Politics $2.60
  - Entertainment $2.43 ($0.88–5.02)
  - Business & Finance $2.01 (<10 channels)
  - Health & Sport $1.23
  - Kids & Teens **$0.33** ($0.16–0.88)

  Not country-specific; AIR's clients only. — [AIR Media-Tech](https://air.io/en/air-data-findings/how-much-does-youtube-really-pay-in-2026-real-rpm-data-from-300-channels)
- **[PRACTITIONER, India proxy]** The upload-post Indonesian calculator applies ×0.11–0.18 (derived from India CPM) to AIR's ranges. It states it has **no Indonesia long-form RPM source**. Per 1,000 long-form views in a low-RPM audience:
  - education Rp4,455–62,547 (≈$0.25–3.51)
  - finance Rp1,431–64,152
  - entertainment Rp1,069–16,038
  - health Rp1,411–22,453
  - kids Rp314–2,823

  Shorts Indonesia ≈ $0.012 (Rp214). — [upload-post kalkulator](https://www.upload-post.com/id/tools/kalkulator-penghasilan-youtube/)
- **[PRACTITIONER, prior note]** Kok Bisa's implied blended RPM is ≈ **$0.49 / 1,000 views** (vidIQ estimate; Shorts/long-form mix unknown). — `research_notes/Monetisasi YouTube Facebook Turis Apes/monetisasi_youtube_facebook.md`
- **[MEDIA, low reliability]** Kontan quotes an average 2025 CPM of "Rp64,000–384,000" with finance at the top, without data. — [Kontan MomsMoney](https://momsmoney.kontan.co.id/news/bocoran-gaji-youtuber-tahun-2025-berapa-sih-sebenarnya-penghasilannya-cek-di-sini-1). Okezone assumes $0.02 per view, i.e. $20 RPM; this is implausible next to Dynamoi. — [Okezone](https://economy.okezone.com/read/2025/04/24/622/3133208/1-juta-view-youtube-dapat-uang-berapa-banyak-ternyata-segini-nominalnya?page=all)
- **[OFFICIAL]** Mid-roll ads can be turned on for monetized videos **8 minutes or longer**. — [YouTube Help 6175006](https://support.google.com/youtube/answer/6175006?hl=en)
- **[OFFICIAL]** On "made for kids": animated characters are a factor but not decisive. "Animated content that appeals to everyone" is general-audience content and should be marked not made for kids. Made-for-kids videos are "more likely to be recommended alongside other kids' videos." — [YouTube Help 9528076](https://support.google.com/youtube/answer/9528076?hl=en)
- **[OFFICIAL, Jul 2025, via press]** YouTube renamed "repetitious content" to "inauthentic content" (mass-produced/repetitive, e.g. narrated slideshows with only superficial differences). It is a YPP eligibility issue, not a platform ban. — [Search Engine Journal](https://searchenginejournal.com/youtube-targets-mass-produced-content-in-monetization-update/550337/); [Plagiarism Today](https://www.plagiarismtoday.com/2025/07/08/youtube-targets-inauthentic-content/)

### Inferences
- **Rough scale, using these sources' numbers.**
  - At $0.13–0.49 RPM, 1M long-form Indonesian views ≈ **$130–490**.
  - Reaching the 2027 entry bar of 8,000 watch hours needs about 120K long-form views a year. That assumes about 4 min average view duration on a 10–14 min video, which is my assumption. Those views would earn only about $16–60.
  - So the monetization case rests on scale after YPP, plus non-ad income (sponsors, FB), not on RPM.
- **Niche choice matters less than audience age and country.** Kids-skewed animation (folk tales for children, countryballs and possibly 2D drama) carries a real RPM-collapse risk: AIR's kids median is $0.33 against $2.43 for entertainment. Education/explainer framing ("kenapa…", economy and history) sits in the higher bracket.
- A one-person AI-assisted studio must avoid looking "mass-produced". Recurring character, original jokes and per-episode research are protective. Template listicles with stock TTS are the risky pattern.

### Gaps
- No Indonesia long-form RPM by niche from YouTube or a disclosed creator sample. AIR's niche figures are global.
- I did not retrieve ytgrowth.io's Indonesia education page (HTTP 403).
- No data on how much Malaysian/Singaporean viewership would raise RPM.

---

## Q3. Which concepts fit a comedic recurring character + 2D animation vs needing a presenter or real footage

### Takeaway
Indonesian long-form evidence strongly supports **2D animated recurring characters** in four lanes:
- everyday-life satire and drama (Rizky Riplay, Doracimin, Tekotok)
- character-driven history and countries (Countryballs)
- "POV you in another era" with a cartoon character (manusia purba channels)
- money/business explainers in doodle or cartoon style (small but real hits)

Presenters own the economy, geopolitics and "kenapa negara kaya/miskin" opinion lanes (Ferry Irwandi, Raymond Chin, Sepulang Sekolah). Real footage or dubs own animals, danger, travel-vlog and most "sisi gelap bisnis" videos. Faceless explainer winners in 2026 mostly use AI illustration, maps or footage collage rather than character comedy.

### Cited Findings
- **Visual check of thumbnails for 20 channels.** Contact sheet at `.../panjang/thumbs/sheet.jpg`, built from `i.ytimg.com` thumbnails of each channel's top 2026 long video.
  - **2D cartoon with character:** Rizky Riplay, HIPOTESA PURBA, Apiyu (cartoon caveman), Saga Saudagar (2D storefront characters), Analis Lugas (stick-figure doodle).
  - **3D animation:** Gromore.
  - **AI-illustrated stills:** Javanese Stories, Historibnu, LEMBAR LAMA, Kisah Masa Lalu, Nalar 404, VanDjen Media.
  - **Icon/iceberg grid:** Gelap Kun, Singkat Saja.
  - **Map:** Geografyi.
  - **Real footage:** U J E N, Kendati Demikian, TyoJB, Redaksi Konspirasi.
  - **Presenter face:** Sepulang Sekolah.
- 2D comedic recurring-character drama is the single largest animated long-form lane in Indonesia in 2026: Rizky Riplay (14.7M subs, last-30 median 3.45M), Doracimin (3.76M subs) and Tekotok (7.63M). The comedy comes from Indonesian everyday-life satire (pedagang, PKK, mertua, korupsi), and money is a frequent angle ("10 Rb di tangan istri", "mark up 8,5 milyar"). — tool output above; [Rizky Riplay sample](https://www.youtube.com/watch?v=CZyI7BcqJCg); [Doracimin sample](https://www.youtube.com/watch?v=YWsBcIGsfpo)
- Countryballs (country characters with comic personalities) is proven in Indonesian long-form: Bulgarian Countryball's last-30 long median is 1.65M; dufrens22 has 1.79M subs. — [Bulgarian Countryball](https://www.youtube.com/channel/UCyFRKneWl2Bgko9zXFnjYKw); [dufrens22](https://www.youtube.com/channel/UCkmh9ZuHIJ1uRivzFJFdwrQ)
- The "kenapa negara kaya/miskin" leaders are presenter-led ([Sepulang Sekolah](https://www.youtube.com/channel/UCfQHaUbD0oEBH_FRYHE5qIg), whose thumbnails show the host's face) or dubbed documentaries (Ruhi Çenet, 48% of NEGKAYA views). — tool output
- Prior research: animated 2D organ characters (Dolewak) succeed in Shorts, and Dolewak's long-form #11–60 median is 458.5K. — `research_notes/Topik penahan penonton brainrot/performa_topik_channel_indonesia.md`

### Inferences
| Concept | 2D + comic character fit | Needs face/footage? | Notes |
|---|---|---|---|
| Single-country deep dive ("Om Apes nyasar ke X: kenapa negara ini…") | Good: a tourist character gives the narrative spine | No, but competitors use footage | Demand mid (TRAVEL 130K, NEGKAYA 78K); low concentration; U J E N shows a new channel can win |
| Money/prices abroad vs Indonesia ("gaji/harga/biaya hidup") | Good, as a joke engine | No | BIAYA query noisy; small doodle hits exist; best as an *angle*, not a standalone theme |
| Sisi gelap bisnis/merek | Medium: doodle/cartoon works (Saga Saudagar, Analis Lugas) | Leaders use footage | Indonesia-only topics; drifts from the "world/tourist" premise |
| Bahaya/survival places | Good: unlucky-tourist comedy fits danger | Leaders are dubs/footage | Strong demand; dubs compete |
| Hewan | Medium | Footage dominant | Dub-heavy; weak brand fit |
| Misteri terpecahkan | Medium (iceberg format) | Presenter at the top | Nadia owns the top; faceless iceberg channels (Gelap Kun) prove a gap |
| Folk tales/asal-usul | Good, but a different show | No (3D/2D) | Kids-RPM risk; Gromore and Riri entrenched; better fit for Lembar Zaman |
| Animated history/countryballs | Good | No | Proven; fits Lembar Zaman more than Turis Apes |
| Ekonomi/rupiah explainers | Weak for a comic tourist | Presenter-led | Low 2026 median (30K) |
| Space / body / apa jadinya / geopolitik | Body = good (Dolewak); others medium | — | Weak 2026 long-form search demand; fits Ngeh Sains, not Turis Apes |
| 2D everyday-satire drama (Rizky Riplay type) | Excellent | No | Biggest demand, but fiction drama, not facts; incumbent dominance; clones' medians <25K |

### Gaps
- I did not watch the videos. Format classification is from thumbnails and titles.
- No retention data showing whether a comedic character keeps viewers through 10+ minutes of facts in Indonesian.

---

## Q4. Fit of the current concept for long-form; same channel vs new channel

### Takeaway
"Om Apes + 10 random world facts" as a 10-minute compilation is the **weakest version** for long-form in 2026: country-fact listicles are oversupplied and small channels' versions get tens to thousands of views. The data favour a **single-country (or single-question) story episode**: Om Apes travels to one place, and the episode is built around one paradox or money/danger hook ("negara ini seharusnya miskin & tenggelam", "biaya hidup semurah Indonesia", "kenapa negara kaya ini rakyatnya tidak bahagia"), told as a comic misadventure. That keeps the brand while borrowing the two forms that sustain views: single-country deep dives and character comedy. Official YouTube guidance and prior notes support keeping long-form **on the same channel** while the topic stays aligned. Shorts funnel through Related Video links, but YouTube admits Shorts-only viewers may never click long videos.

### Cited Findings
- **[OFFICIAL]** "We haven't seen evidence of Shorts negatively impacting long-form performance". Shorts and long-form use separate recommendation systems. — [YouTube Blog, May 2025](https://blog.youtube/creator-and-artist-stories/debunking-common-myths-about-youtube-shorts/)
- **[OFFICIAL, Jul 2026]** Attach a **Related Video** link from each Short to a matching long video, add a verbal CTA in the last 5 s, and make sure the long video's first 5–10 s pay off the Short's promise. — [YouTube Blog: related videos traffic guide](https://blog.youtube/creator-and-artist-stories/youtube-related-videos-traffic-guide/). The same guide says Shorts-only viewers "may never naturally click on a 10-minute video" (as quoted by [AIR Media-Tech](https://air.io/en/youtube-hacks/should-you-chase-shorts-views-or-double-down-on-long-form-for-channel-growth)).
- **[OFFICIAL]** From 1 Feb 2027, new YPP ad-revenue applicants need 8,000 long-form watch hours per 365 days or 20M Shorts views per 90 days. Watch hours from the Shorts feed don't count. — [YouTube Blog](https://blog.youtube/news-and-events/youtube-partner-program-updates-2027-new-opportunities-earn/); [YouTube Help 72851](https://support.google.com/youtube/answer/72851?hl=en)
- **[PRACTITIONER]** AIR (18,000 channels): mixed Shorts plus long-form channels led long-form-only channels in education (+37%). Shorts at about 25–40% of uploads correlated with the most subscribers. Shorts on random trends attract subscribers who never watch long-form. In one audit, Shorts made up 91% of views but only 6% of watch hours. — [AIR Media-Tech](https://air.io/en/youtube-hacks/should-you-chase-shorts-views-or-double-down-on-long-form-for-channel-growth)
- **Data from this session:**
  - "Fakta negara aneh" long-form uploads from small channels in 2026 got 2–3,139 views (TV kuno 3,139; Awand TV 1,887; Kelas Mr Iman 188/41; Ragam Negara Sedunia 2).
  - The best small-channel listicle was Satoe Jari at 207K, with a channel median of 1.25K.
  - Single-country paradox titles from U J E N (10.9K subs) sustain a 421.5K median.
  - Source: `.../panjang/raw/TRAVEL__fakta_gila_negara_di_dunia__2026_4-20.json`, `recent.py`
- Danger/survival and animals over-index in Indonesian long-form top-20s (×1.54 and ×1.45), and negara is ×0.87, money/prices ×0.70 as a standalone theme. — `research_notes/Topik penahan penonton brainrot/performa_topik_channel_indonesia.md`
- 2D everyday-satire with recurring characters (Rizky Riplay, Doracimin) is the strongest animated long-form lane, and money is a recurring joke engine there. — data above

### Inferences
- **Concept verdict.**
  - Om Apes *can* scale to 10–15 min if each episode is **one destination and one big question**, structured as a story (arrival → absurd discovery → the economics/danger explained → Om Apes' misfortune payoff). A compilation of 10 unrelated facts is the wrong form.
  - Within the destination format, the best evidence is for the **danger/survival angle** (BAHAYA median 167K, 18 small-channel hits) and the **"why is this country rich/strange, compared with Indonesia" angle** (TRAVEL 130K / INDOVS 140K / NEGKAYA 78K, with low concentration outside presenters).
  - A pure economy pivot (EKON 30K, presenter-owned) is not supported.
- **Same channel or new.**
  - Keep long-form on Turis Apes as long as the long videos are the same world (Om Apes + countries + money/danger). Watch hours then accumulate toward the 8,000-hour bar on the channel that already has a Shorts audience, and every Short can link its long "full story".
  - A separate channel is justified only for a genuinely different audience or show: e.g., a Rizky Riplay-style Indonesian everyday-satire drama, or folk tales/countryballs history (which fit Lembar Zaman).
  - The Turis Apes channel is ~1 week old with no long-form retention data, so the same-channel choice should be revisited after 3–5 long uploads using Studio data. This is an inference; no source tested this for Indonesia.
- **Biggest risk.** Small-channel long-form performance in every lane is mostly one-off hits around a typical median of 100–10K views. Plan for 2–3 long videos per month and expect most to underperform. One hit of 1–2M views would cover most of the 8,000 hours (assuming ~4 min average view duration; my assumption).
- **A higher-upside but riskier alternative.** An Om Apes **sitcom-style story series** (Rizky Riplay-type satire, with Om Apes as an unlucky Indonesian abroad and facts woven in) taps the largest animated lane. However, incumbents take 42–68% of views and clones' medians are under 25K. It also needs strong comedy writing, which is the hardest part for an AI-assisted pipeline.

### Gaps
- No Turis Apes retention or traffic data yet; no long-form test.
- No Indonesian data on Shorts→long conversion for faceless animated channels.
- I could not determine audience age for the 2D drama and countryballs lanes, which affects RPM.
- No source verifies that comedic characters improve long-form retention in an informational format.
