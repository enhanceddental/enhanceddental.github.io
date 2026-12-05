# EDC: Google Maps domination project, master audit & plan

**Date:** 5 December 2026. This document **consolidates and updates** the earlier work; it does not replace it:
`seo/audit-2026-12-05.md` (first audit + baseline), `seo/phase2-plan.md` (competitors, outreach, change log),
`seo/keyword-database.csv` (keywords), `seo/reviews-playbook.md` (reviews, now with French), `aeo/` (AI search).

**Data used (verified today):** Google Business Profile, Search Console (both properties) and GA4 via Windsor.ai; the full website build (130 pages); public web searches.
**Data not available, said plainly:** competitors' Google Maps rankings, review counts and categories; keyword search volumes; backlink data; geo-grid rankings. No tool connected to this workspace can read them. §11 explains how to get them.

---

## A. Google Business Profile audit (live data, 5 Dec 2026)

| Element | Current state | Verdict | Action | Priority | Status |
|---|---|---|---|---|---|
| Business name | "Enhanced Dental Clinic" | ✅ compliant, no keyword stuffing | keep | — | — |
| Primary category | **Dentist** | ✅ correct for Maps. Note: your brief says "Dental Clinic"; on Google that is a *secondary* category. "Dentist" is the standard primary for dental practices and matches most searches. **Not changing without your approval** | keep "Dentist" (recommended) | — | — |
| Secondary categories | 9 (the maximum): Endodontist, Oral surgeon, Orthodontist, Dental clinic, Cosmetic dentist, Pediatric dentist, Teeth whitening service, Dental implants provider, Emergency dental service | ✅ all relevant and genuinely offered | keep | — | — |
| Address | "Westgate Business Hub, 2nd Floor, CL317", First 6th of October | ✅ consistent with site (site says "Clinic 317") | don't edit (address edits can trigger re-verification) | — | — |
| Map pin | 29.9738, 30.9570 | ✅ matches website schema (29.973835, 30.957036) | keep | — | ✅ verified |
| "Located in" | not settable through the API | ⚠️ you want "Westgate Mall" | ask Google support (steps sent); confirm the clinic is physically inside it | Medium | ⏳ you |
| Phone | 010 33522085 | ✅ matches site | — | — | — |
| Website | https://enhanceddentalclinic.com/ | ✅ (UTM removed at your request) | — | — | ✅ done |
| Appointment link | /book.html | ✅ | — | — | — |
| Hours | Sat–Thu 14:00–22:00, Fri closed | ✅ matches site | — | — | — |
| **Special hours** | only June 2025 entries | ❌ nothing for upcoming holidays | send me 7 Jan, 25 Jan, Ramadan/Eid 2027 hours → I set them | **High** | ⏳ you |
| Description | bilingual, specialists, hours, emergency line (~700 chars) | ✅ strong | keep | — | — |
| Services | 21 services, AR + EN, specialist + price where published; Snap-on and the "Dental clinic" group removed | ✅ | — | — | ✅ done 5 Dec |
| Products | none | ℹ️ optional; not needed for a clinic | skip | Low | — |
| Attributes | parking, wheelchair seating, cards, kids, emergency, cosmetic, appointment/WhatsApp/social links | ✅ | — | — | — |
| **Logo** | **none set** | ❌ | upload the square logo as LOGO (the file is on the site: /assets/img/logo-square.png) | **High** | ready, needs your OK |
| **Cover photo** | March 2025 | ⚠️ old | new cover: best current photo of reception or treatment room | High | needs a photo/OK |
| Photos | 251 items; only 1 EXTERIOR, 1 INTERIOR, 0 TEAMS, 0 AT_WORK categorised; 9 real photos added 5 Dec | ⚠️ thin in the categories Google shows patients first | photo plan, §I | High | partly done |
| Videos | ~60 older videos (2025–2026) | ✅ | keep adding short real clips | Medium | ongoing |
| Posts | 4 in 6 months (all since 19 Nov) | ⚠️ low | weekly posts (§L/M) | High | ⏳ your OK for automation |
| Reviews | **301, 5.0** (294×5★, 5×4★, 1×2★, 1×1★); 100% replied | ✅ strong total; ⚠️ pace fell from ~19/month (2025) to ~5/month (Jul–Oct 2026) | review system (§H) | **Critical** | ⏳ clinic |
| Q&A | Google retired Q&A for most profiles; not readable through the API | ℹ️ | answer patient questions in posts, FAQs and services instead | Low | — |
| Duplicate listings | none flagged by Google | ✅ | — | — | ✅ verified |
| Verification / suspension | verified (Voice of Merchant), OPEN, no pending edits | ✅ | — | — | ✅ verified |

## B. Competitor intelligence

### What is verified
| # | Competitor | Area | Verified signal (source, date) | Where it beats EDC | Weakness |
|---|---|---|---|---|---|
| 1 | Smile Up Dental Clinic | 2nd District, Oct | 4.5★ from **752 Vezeeta** reviews (Vezeeta, 4 Dec) | biggest review base found on a booking site | lower rating than EDC |
| 2 | Ultra Dental Care & Esthetics | Central Axis, Oct | 3 WhatClinic listings, own site; named in 9/24 AI answers; "24/7 emergencies" claim | directory footprint | no reviews on WhatClinic |
| 3 | Damas Dental Clinics | La Cité Mall Oct + Agora Mall Zayed | paid MisrConnect articles (implants, ortho); named 7/24 | content on high-traffic local site | articles labelled promotional by AI |
| 4 | Deluxe Dental Center (Dr. Mahmoud Gamal El-Naggar) | Infinity Mall, Oct | MisrConnect profile, 5★ from 15 | named in AI "best" answers | small review base |
| 5 | Apple Dental Clinic | 2nd District, Oct | WhatClinic, prices from EGP 500 | listings | no reviews shown |
| 6 | Dr. Mansour El-Sayad | Central Axis, 3rd District | MisrConnect profile | named 3/24 | — |
| 7 | Professors Dental Clinic | Sheikh Zayed | ~4.5–4.7★ from **37 Trustpilot** reviews | reviews off Google | Zayed, not Oct |
| 8 | Esthetic & Implantology Dental Clinic | Central Axis, Oct | WhatClinic | — | no reviews |
| 9 | Mint Dental Clinic | Oct | MEDOC | — | no reviews shown |
| 10 | Royal Dental Clinic | Central Axis, Oct | WhatClinic veneers price listed | — | 1 review |
| 11 | La Dent Care | Motamayez District | WhatClinic, prices from EGP 600 | — | — |
| 12 | Basma Dental Clinic | Oct | WhatClinic | — | — |
| 13 | Sheraton Dental Clinic (Oct branch) | Oct | listing with laser whitening | chain brand | price unclear |
| 14 | ABO ELNAGA Orthodontic & Facial Cosmetic Center | Central Axis | listing (ortho, whitening) | orthodontic focus | — |
| 15 | Tooth Fairy / Foreigners Dental | Oct (kids, expats) | WhatClinic | niche positioning | — |
| 16 | EverGlow, Asnan KB, Boulevard Dental | Sheikh Zayed | WhatClinic (KB: high rating) | Zayed presence | distance |
| 17 | Dr. Dina Barakat clinic | Oct | MEDOC | — | — |
| 18 | Dar Al Fouad Hospital (Oct branch) | Oct | Vezeeta hospital page | hospital trust | not a clinic competitor for most cases |
| 19–20 | Shiny White, Whity | branches confirmed in Nasr City/Maadi only | big brands | 0 AI mentions; no Oct branch confirmed |

### What is NOT verified (and why)
Google Maps position, Google review counts, categories, photo counts and website authority for the competitors above. This needs either a Maps rank tool (§K) or manual screenshots from the clinic.

### Answers to your 7 questions (honest)
1. **General searches:** in AI answers and directory "best" lists, Ultra Dental, Damas, Deluxe and Smile Up appear most. **Maps leader: unknown until the first geo-grid scan.**
2. **Implants:** Damas (paid implant articles) and Deluxe (oral surgeon profile) appear most in content. **Maps: unknown.**
3. **Orthodontics:** ABO ELNAGA appears with an orthodontic focus; Vezeeta lists braces "from EGP 8,000" across clinics. **Maps: unknown.**
4. **Cosmetic:** no clear leader found; Royal Dental and Ultra show veneers prices.
5. **Strongest review profile:** on Google, **EDC's 5.0 from 301** is the strongest found (no competitor's Google count verified). On booking sites, Smile Up (752 on Vezeeta).
6. **Weak SEO to outperform:** most competitors run on directory listings with no treatment pages, no prices and no named specialists. EDC has 130 pages with prices, specialists and real cases.
7. **Biggest opportunities:** review pace + treatment words in reviews; reviewed profiles on Vezeeta/MisrConnect/WhatClinic; price and "best dentist" searches, which nobody owns (AI audit: no clinic recommended in 18 of 24 questions).

## C. Keyword universe
`seo/keyword-database.csv` holds ~50 clusters (AR + EN + transliteration, intent, landing page, priority, current rank where Search Console has data). Added below are the neighbourhood and intent searches from this brief:

| Search | Realistic? | Why | Landing page |
|---|---|---|---|
| dental clinic Westgate / dentist near Westgate Business Hub | **Yes, strong** | the clinic is in the building | homepage, contact |
| dentist 1st District (الحي الأول) | **Yes** | clinic's district | dentist-6th-of-october |
| dentist Hosary (الحصري) | **Probably** | short drive (exact distance to be measured by geo-grid) | dentist-6th-of-october |
| dentist Motamayez (المتميز) | Possible, weaker | further west; competitors (La Dent Care) sit there | — (no fake page) |
| dentist Sheikh Zayed | Organic + AI yes, Maps limited | distance | dentist-sheikh-zayed (honest "near Zayed" page) |
| dentist Hadayek October | Weak for Maps | distance | none |
| emergency dentist / dental clinic open today | **Yes** | 24/7 line + evening hours | emergency-dental-care |
| painless / affordable / highly rated dentist | Yes via reviews + prices | Google matches review text and attributes | patient-reviews, prices |

**No location pages will be created for areas where the clinic is not.** The only location pages are the real clinic (6th of October) and an honest "near Sheikh Zayed" page.

## D. GBP optimisation plan (ranked)
1. **Review pace + treatment mentions** (Critical): reception QR + same-evening WhatsApp to every patient; ask patients of every specialist (veneers and ortho have 0 reviews).
2. **Logo + new cover photo** (High): ready to upload on your OK.
3. **Special hours for holidays** (High): needs your dates.
4. **Weekly posts** (High): 8-topic calendar ready; automation needs your OK, or you approve each post.
5. **Photos into the right categories** (High): team, at work, exterior/entrance, interior (§I).
6. **"Located in Westgate Mall"** (Medium): Google support.
7. **Services**: ✅ done 5 Dec. Review every 3 months (prices).

## E. Website technical SEO audit (re-run today)
| Check | Result |
|---|---|
| Pages / sitemap | 130 pages, 129 sitemap URLs, Google read the sitemap on 5 Dec (133 URLs, 0 errors) |
| Indexability / canonicals / hreflang / robots | ✅ all pass (`tools/qa_check.py`, runs on every deploy) |
| Titles / descriptions / H1 | ✅ one H1 per page; titles ≤ 65; descriptions ≤ 160; location in titles, small label above headings |
| Structured data | ✅ 0 invalid blocks; clinic NAP + geo match the profile; ContactPoint added today (not yet live) |
| Speed / Core Web Vitals | ✅ LCP 0.7–1.3 s, CLS ≤ 0.005 (throttled mobile test) |
| Mobile / Arabic rendering | ✅ checked in screenshots, RTL correct |
| Images | ✅ alt text and sizes; real photos replace stock on implant pages; ⚠️ 7 stock images still downloaded at deploy |
| HTTPS / redirects on live domain | ℹ️ not testable from this workspace (blocked); GitHub Pages serves HTTPS |
| Indexed / excluded pages, crawl issues | ℹ️ not available through the Windsor connector; check Search Console → Pages |

## F. Treatment-page architecture
Existing URLs are kept (renaming them would reset rankings). Every major treatment has a dedicated AR + EN page with explanation, who it suits, process, risks/limits, FAQs, specialist, prices where published, WhatsApp/call CTA and internal links. Real photos appear on 15 of them.

| Treatment | Page | Specialist | Real photos | Price |
|---|---|---|---|---|
| Implants | /dental-implants + cost, bone grafting, Korean vs Swiss, care, longevity | Dr. Mahmoud Atef | implant room | ✅ |
| Whitening | /teeth-whitening + cost, what to expect, sensitivity | Dr. Ahmed Nasser | ✅ | ✅ |
| Veneers / smile design / Hollywood | /veneers, /hollywood-smile, /cosmetic-dentistry, cost | Dr. Shada Gamal | ✅ | ✅ |
| Orthodontics / aligners | /orthodontics, /clear-aligners, vs braces | Dr. Ramy Mohamed, Dr. Assem Sharabash | ❌ need cases | on exam |
| Root canal | /root-canal-treatment, cost, retreatment, endodontist, vs extraction | Dr. Momen Gabr (MSc, PhD) | ❌ need cases | ✅ |
| Fillings / crowns / bridges / dentures | /cosmetic-fillings, /dental-crowns, /dental-bridges, /dentures | Dr. Ahmed Nasser, Dr. Shada Gamal, Dr. Salah El Din | ✅ fillings | ✅ / on exam |
| Cleaning / gums | /scaling-and-polishing, cost, /gum-treatment | clinic team | ✅ | ✅ |
| Kids | /kids-dentistry | Dr. Fatma Hesham | ✅ | — |
| Extraction / wisdom / oral surgery | /extractions-wisdom-teeth, /wisdom-tooth-removal | Dr. Mahmoud Atef | ❌ | on exam |
| Emergency | /emergency-dental-care, toothache, broken tooth | — | — | — |

**Still missing (needs you):** individual dentist profile pages (degree, university, photo); real cases for orthodontics, root canal and implants.

## G. Structured data
Implemented: Dentist + MedicalClinic (name, address, geo, hours, phone, sameAs, hasMap, logo, areaServed, availableService, medicalSpecialty, employee incl. Dr. Salah El Din, ContactPoint), WebSite, BreadcrumbList, Article, FAQPage, MedicalProcedure, Service with Offer where prices are published, Person (Dr. Momen Gabr). **No AggregateRating or review markup** (self-serving reviews aren't eligible and could be treated as manipulation). Validated by JSON parsing on every build. Google's Rich Results Test can't be run from this workspace: test one page at search.google.com/test/rich-results after publishing.

## H. Review system
`seo/reviews-playbook.md`: when to ask, WhatsApp templates (AR/EN), one reminder, QR placement, reply rules, positive/negative templates, weekly routine, monitoring. **French templates added today.** The 2 negative-review replies are your originals (restored at your request).

## I. Photo & video strategy
| Category on Google | What to shoot | How many / when |
|---|---|---|
| LOGO | square logo (have it) | once |
| COVER | reception or treatment room, wide, bright, no people | once, then each season |
| EXTERIOR | Westgate entrance + building sign + 2nd-floor corridor + clinic door "317" (helps patients find you) | 4 now |
| INTERIOR | reception, waiting area, each treatment room, sterilisation area | 6 now, refresh quarterly |
| TEAMS | full team photo; each dentist portrait in clinic | 8 now (also used on the site) |
| AT_WORK | dentist treating (patient not identifiable, or with consent) | 2–3 a month |
| ADDITIONAL | before/after with written consent | 2–4 a month |
| Video | 15–30 s: walk from the Westgate entrance to the clinic; sterilisation; a dentist explaining one treatment | 1–2 a month |

Specs: JPG/PNG, at least 720×720 (aim for 1080–2000 px on the long side), sharp, natural light, no filters or text overlays, no stock photos. File names for your own records, e.g. `2026-12-reception-01.jpg`. File names and GPS data don't affect ranking, so don't bother with keyword names. Never post an identifiable patient without written consent.

## J. Backlinks & outreach
`seo/phase2-plan.md` §6: 10 targets (Vezeeta, MisrConnect, WhatClinic, MEDOC, Yellow Pages, Altibbi, Egyptian health media, real-estate area guides, compound communities, universities/schools) with AR/EN templates. Every one needs a clinic login or a human send, so none are done yet. No paid links, exchanges or automated submissions.

## K. Geo-grid rank tracking
**Baseline: not yet possible.** It requires a Maps rank-tracking service; nothing connected here can do it, and one manual search from one phone proves nothing.

**Recommended setup:** Local Falcon (or BrightLocal Local Search Grid / Local Viking; all paid, credit-based):
- Grid: 7×7 points, 0.75 km apart, centred on the clinic (29.9738, 30.9570), about 4.5 km across, covering 1st District, Hosary and edges toward Motamayez and Zayed.
- Keywords (10): دكتور اسنان، عيادة اسنان، dentist، dental clinic، زراعة اسنان، تبييض اسنان، تقويم اسنان، حشو عصب، دكتور اسنان اطفال، طوارئ اسنان.
- Baseline scan this week, then monthly on the 1st (same grid, same keywords).
- Report per keyword: average rank, % of points in the top 3, % in the top 10, weak zones, competitors in the top 3 at each point. Those competitor names fill in §B with verified data.

**Free stop-gap:** on the 1st of each month, reception searches the 10 keywords from 3 fixed spots (clinic, Hosary, Zayed entrance) in incognito and screenshots the top 5. It's not a grid, but it's real.

## L. Conversion tracking
Already live: GA4 `click_whatsapp`, `click_call`, `click_book`, `generate_lead` (key events) + Meta Pixel `Contact`. Last 28 days: 16 leads (12 WhatsApp, 4 call) from 231 sessions (≈7%).
Journey check: Maps profile → Call / Website / Book (book.html) / WhatsApp attribute ✅; every page has sticky WhatsApp + call buttons on mobile ✅; book page has WhatsApp + phone ✅.
Gaps: (1) booked appointments aren't linked to source → reception asks "how did you find us?" (Google Maps / Google search / Instagram / Facebook ad / friend / AI) and logs it weekly; (2) Maps calls are only counted by Google (profile report), so keep them separate from website clicks; (3) the Maps→website tag was removed at your request, so Maps visits now count as Google organic in GA4.

## M. 90-day roadmap
| Week | Action | Owner | Priority | Status |
|---|---|---|---|---|
| 1 | Publish pending site updates (301 reviews, ContactPoint) | Me (your OK) | High | ready |
| 1 | Logo + cover photo on profile | Me (your OK + cover photo) | High | ready |
| 1 | Review routine live (QR + WhatsApp, all specialists) | Clinic | Critical | ⏳ |
| 1 | Request indexing (10 URLs) | You | High | ⏳ |
| 1 | Holiday special hours | Me after your dates | High | ⏳ |
| 1–2 | Geo-grid baseline (tool) or manual 3-point baseline | You (tool sign-up) / reception | High | ⏳ |
| 2 | Photo shoot: exterior route, interior, team, portraits | Clinic | High | ⏳ |
| 2–3 | Dentist profile pages | Me after facts + photos | High | ⏳ |
| 2–4 | MisrConnect + WhatClinic fix; Vezeeta decision | Clinic | High | ⏳ |
| weekly | Google post (automated or approved) | Me | High | ⏳ your OK |
| 4 | First monthly report (1 Jan) | Scheduled task (add Windsor connector) | High | scheduled |
| 5–8 | Real cases for ortho, root canal, implants → pages + profile | Clinic → me | Medium | ⏳ |
| 5–8 | Outreach: Altibbi profile, 1 health-media pitch, 1 community event | Me draft / clinic send | Medium | ⏳ |
| 9–12 | Second geo-grid scan; adjust keywords, posts and review asks to weak zones | Me | High | ⏳ |
| 12 | Rerun the AI-answer audit (29 questions) | Me | Medium | ⏳ |

**What success looks like at 90 days (measured, not promised):** reviews averaging 20+ a month with treatment words; Maps impressions above the flat ~230/month; calls back above 20/month; non-brand search clicks rising; geo-grid top-3 share up from the baseline.

## N. Completed vs outstanding
**Completed and verified:** everything in the `seo/phase2-plan.md` change log (site pages, photos, schema, QA gate, Google profile services/photos/website link, review replies restored).
**Completed today, not yet live:** ContactPoint schema; review count 301 (waiting for "publish").
**Recommendations only (not done):** everything marked ⏳ above.
