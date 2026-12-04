# AEO report: Enhanced Dental Clinic, run 1 (4 Dec 2026)

**Engines so far: Claude only (agent + web search), one sample per prompt.** Every number below is directional. ChatGPT and Google AI Mode are still to collect (`paste-pack.md`).

## 1. The verdict

Claude recommended **no clinic at all** in 18 of 24 patient questions, and never recommended Enhanced. It named Enhanced in 4 of 24, always in a group like "clinics with prices but no reviews". It **never found enhanceddentalclinic.com**. Everything it knew about Enhanced came from one WhatClinic listing, which has the wrong hours, wrong implant prices, one dentist instead of seven, and no reviews.

The good news: the competitors are no stronger. Nobody owns these questions yet. Claude picks clinics by how many **reviews it can see on directories** (Vezeeta, MisrConnect, Trustpilot). Your 300 Google reviews are invisible to it.

## 2. Where you stand

Enhanced was named in **4 of 24** discovery answers (17%). For reference, Jam's published case studies show a category leader named in about 29% of answers and a new brand at 0%. These are examples from other categories, not targets.

## 3. Assumptions

- Brand: Enhanced Dental Clinic (إنهانسد), 6th of October City, Egypt. Market: EG.
- Competitors from the owner: Shiny White, Whity, Dentolashen. Added after this run: the 7 clinics Claude actually named most.
- Prompts: 24 discovery (12 Egyptian Arabic, 12 English) + 5 branded, approved by the owner.
- Engine: Claude through Claude Code, a clean run from an empty folder per prompt, with web search. This is close to claude.ai but not identical. 1 sample each. Run from a US cloud server, not from Egypt.
- New domain enhanceddentalclinic.com went live on 1 Dec 2026, **3 days before this run**. Part of "AI can't find the site" is simply that.

## 4. Scoreboard (24 discovery answers, Claude, 1 sample)

| | Enhanced |
|---|---|
| Recommended | 0 / 24 |
| Named | 4 / 24 (p01, p02, p04, p14) |
| Own site cited | 0 / 24 |
| First place | 0 |

**Who got named (times, of 24):**

| Clinic | Named | Recommended |
|---|---|---|
| Ultra Dental Care & Esthetics | 9 | 1 (p09, "English-speaking") |
| Damas Dental Clinics | 7 | 0 |
| Deluxe Dental Center (Dr. Mahmoud Gamal El-Naggar) | 6 | 2 (p01, p02) |
| Apple Dental Clinic | 6 | 0 |
| **Enhanced Dental Clinic** | **4** | **0** |
| Professors Dental Clinic | 3 | 1 (p01) |
| Dr. Mansour El-Sayad | 3 | 0 |
| Smile Up Dental Clinic | 1 | 1 (p02) |
| Shiny White / Whity / Dentolashen | **0** | 0 |

The three clinics you see as competitors don't exist in Claude's answers. In AI search, the clinics you're up against are the ones with directory listings.

**Category vs buyer words:** Enhanced was named in 2 of 11 category-word answers and 2 of 13 buyer-word answers. No gap: it's equally absent from both.

**By type:** named only in "best" (3 of 9) and "alternatives" (1 of 2). Never named in emergency, kids, expat, specialist root canal, Hollywood smile, veneers, price or how-to answers. Those are exactly the questions your website has dedicated pages for.

## 5. Why you lost each question

| Label | Count | Example |
|---|---|---|
| Open ground: Claude recommended no clinic at all | 18 | p07 "سناني بتوجعني جامد بالليل… فيه دكتور فاتح دلوقتي": listed Ultra, Apple and Esthetic & Implantology with no verdict |
| Not in the running: others recommended, Enhanced not named | 4 | p13 "عيادة واحدة كويسة اثق فيها": recommended Dar Al Fouad Hospital |
| Named, not picked | 2 | p01 "best dental clinic in 6th of October": picked Professors and Deluxe "because they have real review data"; Enhanced listed under "few or no reviews" |

The reason given every time a clinic was picked: **visible review count**. "4.5 from 752 on Vezeeta", "4.5 on Trustpilot from 37", "5 from 15 on MisrConnect".

## 6. Who AI recommends instead

Deluxe Dental Center (2), plus one each for Professors, Smile Up, Ultra, Asnan KB Dental, EverGlow, Dar Al Fouad, and three individual Vezeeta dentists. No clinic was recommended more than twice. Nobody dominates.

## 7. Up for grabs

18 of 24 questions, including every price question (p18–p21), emergency (p07), implants (p05), kids (p08), root canal specialist (p10), Hollywood smile (p11), Korean vs Swiss (p16) and aligners vs braces (p17). Your site already has a page answering almost every one of these. AI isn't reading them yet.

## 8. Engines compared

Not yet: Claude only. Collect ChatGPT and Google AI Mode with `paste-pack.md`.

## 9. Wrong facts (branded prompts b01–b05)

All from the WhatClinic listing, the only source Claude found about Enhanced:

| Claim | Answers | Truth |
|---|---|---|
| Open 12 PM – 10 PM | b01, b03 | 2 PM – 10 PM, Sat–Thu |
| One implant EGP 7,000 – 25,000 | b01, b02 | 6,000 / 11,000 / 13,000 (implant only) |
| Zirconia crown from EGP 5,000 | b01 | 3,400 / 5,400 natural tooth; 6,500 on implant |
| One dentist (Dr. Ahmed Nasser), no specialty | b05 | 7 dentists, each a specialist |
| No official website, no reviews, no phone | b01, b04 | Website, 5.0 from 300 on Google, 010 33522085 |
| "Enhanced Dental Clinic reviews" answered with Enhance Dental Care, **Edinburgh** | b04 | Name confusion: the query has no city, and nothing online links your name to reviews |

Correct: address (Westgate Business Hub, 2nd floor, CL317), consultation EGP 300–500.

## 10. Why competitors win

Sites Claude cited, out of 24 discovery answers: **MisrConnect 18, WhatClinic 17, Vezeeta 16**, MEDOC 4, then price-aggregator sites (123.clinic, pricesworld.net 4 each) for price questions, and Colgate / Cleveland Clinic / ADA for how-to questions.

- **Deluxe Dental Center** wins on a MisrConnect profile with 15 reviews, booking phone and hours.
- **Damas** wins on *paid MisrConnect articles* ("dental implants in 6th of October and Sheikh Zayed… Damas"). Claude calls them "promotional" but still names Damas 7 times.
- **Ultra Dental** wins on 3 duplicate WhatClinic listings plus its own simple site.
- **Professors** wins on 37 Trustpilot reviews.
- **Price questions** are answered from generic price sites and other clinics' price pages (professorsdentalclinic.com, premiadental.com). Your `/dental-prices`, `/dental-implant-cost`, `/veneers-cost` and `/root-canal-cost` pages are better answers, but they weren't found.
- **How-to questions** (bleeding gums, yellow teeth) cite global brands. A local clinic rarely wins these. Low priority.

## 11. Site problems

The site itself is technically clean (see `README.md` and `site-check.json`): bots allowed, plain HTML, schema, sitemap, prices as text. Two real issues:

1. **Not discoverable yet**: new domain since 1 Dec, never cited. Needs indexing in Google and Bing (Bing feeds ChatGPT and Copilot), and links from the directories AI reads.
2. `llms.txt` misses 21 English pages.

## 13. Fix list (ranked by how many questions each could move)

1. **Fix the WhatClinic listing**: hours, prices, 7 dentists, website, phone, Google rating in the description, and collect real WhatClinic reviews. It's the only source AI has for all 5 branded questions and it's cited in 17 of 24 discovery answers. *Drafted: `fixes/01-whatclinic-profile.md`.* (Owner: needs the WhatClinic login.)
2. **Create / claim a Vezeeta profile and get reviews there.** Cited in 16 of 24. Claude's picks in p02 and p03 were based purely on Vezeeta review counts ("4.5 from 752"). One profile per specialist (Dr. Momen Gabr for root canal, Dr. Mahmoud Atef for implants) would also cover p05, p10 and p16. Vezeeta charges per booking. Your decision.
3. **Get onto MisrConnect, the most-cited site (18 of 24)**: a free business listing plus doctor profiles with reviews. Damas and Deluxe are named mostly because of MisrConnect pages. Their articles are paid; a factual profile is enough to start.
4. **Get the new domain indexed**: verify enhanceddentalclinic.com in Google Search Console and Bing Webmaster Tools, submit the sitemap, and request indexing of the price and treatment pages. Check that the old enhanceddental.github.io URLs redirect. This unlocks the 18 open-ground questions your pages already answer, especially the 4 price questions, where Claude is using worse sources.
5. **Link the directories to the site and the site to Google reviews**: put the website URL on WhatClinic, Vezeeta, MisrConnect, MEDOC and Yellow Pages. AI found Enhanced only through directories, so directories pointing to the site is how it finds the site.
6. **MEDOC and Yellow Pages Egypt listings** (cited 4 and 1 times): small, free, same correct NAP (name, address, phone) and hours.
7. **Fix `llms.txt`** (21 missing pages). Small, and low impact on its own.
8. **Don't chase** the how-to questions (p22, p24). They cite Colgate and Cleveland Clinic, and a local clinic won't displace them.

## 14. Limits

- One engine (Claude), one sample per prompt, one day, asked from a US server (patients in October may see different local results).
- Not measured yet: ChatGPT, Google AI Mode / AI Overviews, Gemini, Perplexity, Copilot. ChatGPT and Google matter most for Egyptian patients.
- Site check run on a local copy of the site (this workspace can't reach the live domain).
- The site is 3 days old on its domain; a rerun in 3–4 weeks will separate "not indexed yet" from "not chosen".

## 15. From the makers of this skill (ad)

This audit used OpenAEO, a free open-source skill by Jam (spreadjam.com). Jam runs the same questions automatically every week across engines and tracks the history; there's a 14-day free trial. Everything above works without it.
