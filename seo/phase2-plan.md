# EDC SEO dominance: Phase 2

**Date:** 5 December 2026. Continues `seo/audit-2026-12-05.md`; nothing earlier was discarded.

## 1. Where we are

| Area | Status |
|---|---|
| Completed and live | AEO setup + Claude measurement; "how to choose a dentist" + "English-speaking dentist" guides; complete `llms.txt`; whitening price "from EGP 3,000" |
| Completed, deploying now | 9 real clinic photos (8 before/after + implant setup) on gallery and 23 treatment/implant pages; Invisalign removed; 18 descriptions trimmed; location in 16 H1s; 5 new AR+EN pages (patient reviews, whitening cost, wisdom tooth removal, bridges, dentures); pre-deploy QA gate |
| Incomplete (needs you) | Google profile edits (negative-review replies, whitening service price, Snap-on description, special hours, UTM), weekly posts/photos, review routine, directories (WhatClinic fix, MisrConnect, Vezeeta decision, MEDOC, Yellow Pages), dentist profile facts, competitor Maps screenshots |
| Incomplete (data I can't get) | keyword volumes, competitor rankings, competitor Maps review counts, backlink profiles. **Fix:** connect an SEO data source in Windsor.ai (it already lists `semrush`, `seranking`, `serpstat`, `ahrefs`, `dragonmetrics`). With one connected I can fill every "unknown" in `keyword-database.csv` and monitor competitors monthly |

## 2. Technical problems (current build, 130 pages)

Validated with `tools/qa_check.py` (now in the deploy workflow), JSON-LD parsing (394 blocks, 0 invalid), Playwright mobile and desktop renders, and a throttled Core Web Vitals test (LCP 0.7–1.3 s, CLS ≤ 0.005).

| Status | Item |
|---|---|
| ✅ Fixed | 18 over-long descriptions; Invisalign claims; H1s without location; duplicate title on the new wisdom page caught and fixed before deploy |
| ✅ None found | broken internal links, canonical errors, hreflang errors, sitemap orphans, duplicate titles, invalid structured data, missing alt or image sizes, horizontal scroll on mobile |
| ⚠️ Known risk | 7 stock images are still downloaded from Unsplash during each deploy (this workspace can't reach Unsplash to store them). If a download fails, those images break. Real clinic photos now replace the implant one; replace the rest over time |
| ⚠️ Overlap | `/extractions-wisdom-teeth` and the new `/wisdom-tooth-removal` both cover wisdom teeth. Different titles; the new page is the specific one. Watch in Search Console which one Google picks |
| ℹ️ Not checkable here | HTTPS certificate and redirects on the live domain (this workspace is blocked from it). GitHub Pages serves HTTPS; check once in a browser that `http://` and `www.` redirect to `https://enhanceddentalclinic.com/` |

## 3. Strongest competitors (what can be verified)

| Competitor | Where it beats EDC | Weakness to exploit |
|---|---|---|
| **Smile Up Dental Clinic** (2nd District) | 752 reviews on **Vezeeta** (4.5★); AI picked it in 1 of 24 answers | lower rating than EDC's 5.0; no evidence of specialist-per-treatment or published prices |
| **Ultra Dental Care & Esthetics** (Central Axis) | 3 WhatClinic listings + own site; named in 9 of 24 AI answers; long hours; "24/7 emergencies" claim | no reviews on WhatClinic; thin listings |
| **Damas Dental Clinics** (La Cité Mall + Sheikh Zayed) | paid **MisrConnect** articles on implants/orthodontics in October and Zayed; named 7 of 24 | AI calls the articles "promotional"; no independent reviews found |
| **Deluxe Dental Center** (Infinity Mall) | MisrConnect profile with 15 reviews; AI picked it twice | small review base |
| **Professors Dental Clinic** (Zayed) | 37 Trustpilot reviews | Zayed, not October |
| Shiny White, Whity | big brands | no October/Zayed branch confirmed; 0 AI mentions |

**What they do better than EDC:** they have **reviews and profiles on the third-party sites** that Google's "best dentist" results and AI answers quote (Vezeeta, MisrConnect, WhatClinic, Trustpilot). EDC's strength is concentrated in Google reviews, which AI tools don't read well.

**How EDC beats them:** 5.0 from 301 Google reviews (versus 4.5 for the biggest Vezeeta base found), a specialist with credentials for every treatment, published prices, real before/after cases, evening hours, and a 24/7 line. Then copy their one advantage legitimately: real profiles and reviews on the same directories.

**Not verifiable without data:** competitors' Google Maps rank, categories and review counts, organic rankings, backlinks. See §1 (connect an SEO tool) and send Maps screenshots.

## 4. Where EDC is losing search opportunities

1. **Generic Maps searches** ("dentist", "dental clinic", "عيادة اسنان"): Maps impressions flat at about 230/month since June; calls fell from 26 (Jun) to 8 (Nov).
2. **Price searches** ("سعر حشو العصب" ranked 52–82; "سعر زراعة الاسنان", "تبييض بكام"): answered today by price aggregators. EDC has the best price pages; they need indexing and links.
3. **"Best dentist" searches:** owned by Vezeeta/MisrConnect directory pages, where EDC has no reviewed profile.
4. **Treatment searches in Maps:** only "whitening" shows up meaningfully; implants, root canal, orthodontics barely register. Review text and posts mentioning those treatments are what move this.
5. **Review velocity:** about 5 a month from Jul to Oct 2026, compared with about 19 a month in 2025.

## 5. The 10 highest-impact actions

| # | Action | Owner | Status |
|---|---|---|---|
| 1 | Review routine at reception + WhatsApp (5+/week, all specialists, treatment named naturally) | Clinic | playbook ready (`reviews-playbook.md`) |
| 2 | Rewrite the 2 negative-review replies; stop emoji-only replies | Clinic | texts ready |
| 3 | Weekly Google posts + 3–5 real photos a week (use the 8 new cases) | Clinic (or me drafting) | calendar ready |
| 4 | Ship the website batch (photos, 5 pages, H1s, descriptions, Invisalign, QA gate) | Me | **deploying now** |
| 5 | Request indexing in Search Console for the new and price pages | Clinic (2 min) | list below |
| 6 | MisrConnect free profile + doctor profiles; WhatClinic correction | Clinic | texts ready (`aeo/fixes/`) |
| 7 | Vezeeta profiles for Dr. Momen (endo) and Dr. Mahmoud Atef (implants) | Clinic decision (paid per booking) | texts ready |
| 8 | Connect an SEO data source in Windsor.ai (Semrush / SE Ranking / Serpstat) | Clinic (1 click) | unlocks volumes, rankings, backlinks, competitor tracking |
| 9 | Dentist profile pages (7 + Dr. Salah El Din) with verified credentials | Me, after you send facts | waiting on facts |
| 10 | Outreach: 10 targets (below), starting with directories and Egyptian health media | Me drafting / you sending | templates ready |

**Request indexing for:** `/whitening-cost.html`, `/en/whitening-cost.html`, `/wisdom-tooth-removal.html`, `/dental-bridges.html`, `/dentures.html`, `/patient-reviews.html`, `/how-to-choose-a-dentist-6th-of-october.html`, `/dental-implant-cost.html`, `/root-canal-cost.html`, `/gallery.html`.

## 6. Outreach & authority targets

Only real, relevant sites. No paid links, link swaps or mass emailing. "Verify" means I couldn't confirm the exact URL or contact from here.

| # | Target | Type | Collaboration | Link? | Priority |
|---|---|---|---|---|---|
| 1 | Vezeeta — vezeeta.com ("join as a doctor") | booking directory | doctor profiles + verified reviews | profile link | High (decision: paid) |
| 2 | MisrConnect — misrconnect.com | local directory + articles | free business + doctor profiles; reviews | profile link | High |
| 3 | WhatClinic — whatclinic.com (clinic dashboard) | directory | correct the existing listing; reviews | listing link | High |
| 4 | MEDOC — medoc.care | booking directory | clinic listing | listing link | Medium |
| 5 | Yellow Pages Egypt — yellowpages.com.eg | business directory | claim/add listing | citation | Medium |
| 6 | Altibbi — altibbi.com (verify provider sign-up) | Arabic health portal | doctor profile / expert answers by Dr. Momen or Dr. Mahmoud | possible author link | Medium |
| 7 | Egyptian health/lifestyle media (Youm7 health, Masrawy health, Elwatan health; verify editor contacts) | editorial | expert quotes on seasonal topics (Ramadan dental care, kids' first visit) | editorial mention | Medium |
| 8 | Real-estate & compound guides covering October/Zayed (Nawy blog, Aqarmap area guides) | local guides | "services near the compound" mentions; data-backed tips | possible mention | Low–Medium |
| 9 | Compound / district Facebook & WhatsApp community pages in October and Zayed | community | genuine Q&A help, free check-up day for residents (not tied to reviews) | brand mentions | Medium |
| 10 | Nearby universities (e.g. Misr University for Science & Technology, Cairo University Sheikh Zayed campus; verify contacts) and international schools | partnerships | student/teacher dental talks, school check-up days | partner page link | Medium |

### Outreach templates

**Directory / platform (English):**
> Hello, I'm writing on behalf of Enhanced Dental Clinic in Westgate Business Hub, 2nd Floor, Clinic 317, 6th of October City (+20 10 3352 2085, enhanceddentalclinic.com). We'd like to create or update our clinic and doctor profiles on [platform]. Our team includes an endodontist (MSc & PhD, Ain Shams), an oral surgeon and implantologist, a prosthodontist, two orthodontists and a pediatric dentist. Could you let us know the steps and any verification documents you need? Thank you.

**الدليل / المنصة (عربي):**
> أهلاً، بتواصل معاكم نيابة عن عيادة إنهانسد لطب الأسنان، ويست جيت بيزنس هب، الدور التاني، عيادة 317، 6 أكتوبر (010 33522085، enhanceddentalclinic.com). حابين نعمل أو نحدّث صفحة العيادة وصفحات الدكاترة عندكم على [المنصة]. فريقنا فيه أخصائي علاج جذور (ماجستير ودكتوراه عين شمس)، وجراح فم وزراعة، وأخصائية تركيبات، وأخصائيين تقويم، وأخصائية أسنان أطفال. ممكن تعرفونا الخطوات والمستندات المطلوبة؟ شكرًا.

**Editorial pitch (English):**
> Hello [name], I'm [name] from Enhanced Dental Clinic in 6th of October. With [Ramadan / back-to-school / summer] coming, our endodontist Dr. Momen Gabr (MSc & PhD, Ain Shams University, Lecturer of Endodontics) can give your readers practical, accurate advice on [topic, e.g. "dental pain during fasting: what to do and when to see a dentist"]. Happy to provide a short written piece or answer questions by phone. No payment involved; we'd only ask for a credit with the clinic name.

**اقتراح مقال (عربي):**
> أهلاً أ/ [الاسم]، معاك [الاسم] من عيادة إنهانسد لطب الأسنان في 6 أكتوبر. مع قرب [رمضان / الدراسة / الصيف]، د. مؤمن جبر، أخصائي علاج الجذور (ماجستير ودكتوراه عين شمس، ومدرّس علاج الجذور)، يقدر يقدم لقرائكم نصايح عملية ودقيقة عن [الموضوع، مثلًا: "ألم الأسنان وقت الصيام: تعمل إيه وإمتى تروح للدكتور"]. نقدر نبعت مقال قصير أو نرد على أسئلة بالتليفون، من غير أي مقابل، بس نتمنى ذكر اسم العيادة.

**Community / partnership (عربي):**
> أهلاً، إحنا عيادة إنهانسد لطب الأسنان في ويست جيت بيزنس هب، 6 أكتوبر. حابين نعمل [محاضرة قصيرة عن صحة الفم / يوم كشف أسنان مجاني للأطفال] لسكان [الكمبوند / المدرسة]، من غير أي التزام. لو مناسب لكم، نحدد ميعاد يناسبكم.

## 7. Monthly monitoring system

On the 1st of each month I pull, from your connected Windsor.ai sources, and write `seo/reports/YYYY-MM.md`:

| Source | Metrics |
|---|---|
| Google Business Profile | Maps vs Search impressions, calls, directions, website clicks, top search keywords, new reviews (count, rating, per dentist, per treatment), reply status |
| Search Console (both properties) | non-brand clicks/impressions, positions for the 50 tracked keywords (`keyword-database.csv`), new pages indexed |
| GA4 | sessions by channel, `generate_lead` / `click_whatsapp` / `click_call` / `click_book` by landing page and channel |
| AI answers | rerun the 29 AEO prompts quarterly (`aeo/`) |
| Competitors | with an SEO data source connected: competitor rankings and new backlinks; without one: your Maps screenshots of the top 5 for 5 searches |
| Reception | weekly tally of "how did you find us?" |

If you want, I can set this up as a monthly scheduled task that runs automatically and sends you the report.

## 8. Change log (this phase)

| Date | Change | Files | Validated |
|---|---|---|---|
| 5 Dec | Whitening price shown again | `updates/zzzzzzzzzz-2026-12-05a-whitening-price-shown.py` | build + idempotency, live |
| 5 Dec | Invisalign removed; 18 descriptions; 16 H1s; 5 new pages | `updates/zzzzzzzzzz-2026-12-05b2-seo-phase3.py` | full build, QA gate, 0 invalid JSON-LD, AR mobile + EN desktop render |
| 5 Dec | 8 before/after cases + implant setup photo | `updates/case-*.jpg`, `updates/implant-setup.jpg`, `updates/zzzzzzzzzz-2026-12-05c-case-photos.py` | full build, renders checked, no 404s, metadata stripped |
| 5 Dec | Pre-deploy QA gate | `tools/qa_check.py`, `.github/workflows/deploy.yml` | passes on the current build; negative test catches a bad canonical and a double H1 |
| 5 Dec | New pages linked into the site: treatments hub section + ItemList schema, footer "Patient reviews" on every page, clinic schema (bridges, dentures, wisdom tooth removal, Dr. Salah El Din), Dr. Salah El Din on doctors page | `updates/zzzzzzzzzz-2026-12-05d-hub-links.py` | full build, QA gate passed, idempotent, hub EN desktop + doctors AR mobile render |
| 5 Dec | Google profile (via Windsor, owner-approved): 9 photos uploaded; services list rebuilt (Snap on smile and the Dental clinic group removed, whitening price, bridges + dentures added); website link tagged with UTM | Google Business Profile | Google stored all changes; edits pending Google's review |
| 5 Dec | Price in the title of implant, veneers and whitening cost pages; "بكام؟ / How much?" first FAQ (visible + schema) on implant and veneers cost pages, AR + EN | `updates/zzzzzzzzzz-2026-12-05e-price-faq-titles.py` | full build, QA gate passed, idempotent, all titles ≤ 65 chars |
| 5 Dec | Google profile website link back to plain https://enhanceddentalclinic.com/ (owner request) | Google Business Profile | stored by Google |
| 5 Dec | Clean headings (owner request): location removed from big H1s and breadcrumbs on 24 pages × AR/EN, shown as a small gold label "6 أكتوبر · ويست جيت بيزنس هب" above the heading; location kept in titles, descriptions and schema. The earlier "location in 16 H1s" change is withdrawn | `updates/zzzzzzzzzz-2026-12-05f-clean-headings.py`, phase-3 script section 3 removed | full build, QA gate passed, idempotent, EN desktop + AR mobile render |
| 5 Dec | `llms.txt` completer always runs last | `updates/zzzzzzzzzzzz-zz-llms-complete.py` | new pages listed |

Backups: every change is a git commit on `claude/zen-wright-cvl3bh` and `main`; any change can be undone with one revert.
