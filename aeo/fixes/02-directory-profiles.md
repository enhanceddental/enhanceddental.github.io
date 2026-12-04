# Fix 02–06: Directory profiles AI reads (Vezeeta, MisrConnect, MEDOC, Yellow Pages) + reviews + indexing

In Claude's answers (4 Dec 2026, 24 patient questions) the sites it used were MisrConnect (18), WhatClinic (17), Vezeeta (16), MEDOC (4), Yellow Pages (1). Use **exactly the same** name, address, phone and hours everywhere. AI trusts facts that agree across sources.

## The same facts, everywhere

- **Name:** Enhanced Dental Clinic | عيادة إنهانسد لطب الأسنان
- **Address (EN):** Westgate Business Hub, 2nd Floor, Clinic 317, 6th of October City, Giza, Egypt
- **العنوان:** ويست جيت بيزنس هب، الدور التاني، عيادة 317، مدينة 6 أكتوبر، الجيزة
- **Phone / WhatsApp:** 010 33522085 (+20 10 33522085)
- **Hours:** Saturday–Thursday 2:00 PM – 10:00 PM, Friday closed. Emergencies 24/7 by phone/WhatsApp
- **Website:** https://enhanceddentalclinic.com (Arabic) · https://enhanceddentalclinic.com/en/ (English)
- **Google Maps:** https://maps.google.com/?cid=12606563790575655761
- **Instagram / Facebook:** instagram.com/enhancedclinic · facebook.com/enhancedclinic
- **Consultation:** EGP 300–500

## Short description (most forms have a limit of ~300 characters)

**EN:** Specialist dental clinic in Westgate Business Hub, 6th of October. 5.0 on Google from 300 reviews. Root canal by an endodontist (PhD), implants by an oral surgeon, veneers by a prosthodontist, braces by orthodontists, kids by a pediatric dentist. Written plan and price before treatment.

**AR:** عيادة أسنان متخصصة في ويست جيت بيزنس هب، 6 أكتوبر. تقييم 5.0 على جوجل من 300 مريض. علاج العصب مع أخصائي علاج جذور (دكتوراه)، الزراعة مع جراح فم، الفينير مع أخصائي تركيبات، التقويم مع أخصائيين تقويم، والأطفال مع أخصائية أطفال. خطة علاج وسعر مكتوب قبل أي علاج.

For the long description and the full price list, copy from `01-whatclinic-profile.md`.

---

## Fix 02: Vezeeta (cited in 16 of 24; Claude picks dentists by Vezeeta review counts)

**Decision for you:** Vezeeta charges the clinic per booking. My recommendation: list **two doctor profiles first**, the two with the most AI demand and highest-value cases:

1. **Dr. Momen Gabr**, Endodontist (أخصائي علاج الجذور). Covers "حشو عصب على ايد اخصائي" (p10) and root canal price (p21).
2. **Dr. Mahmoud Atef**, Oral Surgeon & Implantologist (جراحة الفم وزراعة الأسنان). Covers implants (p05, p14, p16, p18).

Add the others later if bookings justify the fee.

Profile text, Dr. Momen Gabr:
- **EN:** Endodontist with an MSc and PhD in Endodontics from Ain Shams University, and Lecturer of Endodontics. Performs all root canal treatment, retreatment and complex canals at Enhanced Dental Clinic, 6th of October.
- **AR:** أخصائي علاج الجذور، ماجستير ودكتوراه علاج الجذور من جامعة عين شمس، ومدرس علاج الجذور. بيعمل كل حالات علاج العصب وإعادة علاج العصب والحالات المعقدة في عيادة إنهانسد، 6 أكتوبر.

Profile text, Dr. Mahmoud Atef:
- **EN:** Oral surgeon and implantologist at Enhanced Dental Clinic, 6th of October. Dental implants (Egyptian, Korean and Swiss), extractions and wisdom teeth, with an X-ray and bone assessment and a written plan before surgery.
- **AR:** جراح فم وزراعة أسنان في عيادة إنهانسد، 6 أكتوبر. زراعة الأسنان (مصري، كوري، سويسري)، الخلع وضروس العقل، مع أشعة وتقييم للعظم وخطة مكتوبة قبل أي جراحة.

How: vezeeta.com → "Join as a doctor" / "انضم كطبيب", or call Vezeeta sales.

## Fix 03: MisrConnect (cited in 18 of 24, the #1 source)

Free business listing + one profile per doctor. Damas and Deluxe are named mostly because of MisrConnect pages.

1. misrconnect.com → add business (category: Dentist, 6th of October). Use the facts and short description above.
2. Add a doctor profile for each of the 7 dentists (names and specialties in `01-whatclinic-profile.md`).
3. Ask 10 patients to leave a review there (MisrConnect shows a review count, which is what Claude quoted for Deluxe: "15 reviews").
4. Skip their paid "article" packages for now. Claude labelled Damas's paid articles "promotional".

## Fix 04: MEDOC and Yellow Pages Egypt (free)

- medoc.care → list the clinic under Dentistry, 6th of October City. Same facts.
- yellowpages.com.eg → claim/add under "Dentist Clinics, 6th of October". Same facts.

## Fix 05: Reviews on the directories (this is what wins the questions)

Send this after a visit that went well, rotating the link: one week WhatClinic, next week MisrConnect, then Vezeeta. Keep sending the Google link too.

**WhatsApp message (Egyptian Arabic):**

> أهلاً يا [الاسم] 😊 شكراً إنك اخترت عيادة إنهانسد. لو تجربتك كانت كويسة، ممكن تكتب لنا رأيك في دقيقة على الرابط ده؟ ده بيفرق معانا جداً وبيساعد ناس تانية تلاقي دكتور تثق فيه.
> [الرابط]
> نتمنى لك ابتسامة دايماً 🦷

**English:**

> Hi [name], thank you for choosing Enhanced Dental Clinic. If you were happy with your visit, could you leave us a short review here? It takes a minute and really helps other patients find a dentist they can trust.
> [link]

Rules: only ask real patients, never write reviews yourself or offer discounts for reviews (directories remove them and can penalise the listing).

## Fix 06: Get the new domain indexed (Google + Bing)

**Google Search Console** (search.google.com/search-console):
1. Add property → Domain → `enhanceddentalclinic.com`. Google gives a TXT record; add it at your domain registrar's DNS page. (If the site is already verified with the `google58662f6838e8b3bf.html` file, choose "URL prefix" with `https://enhanceddentalclinic.com/` instead. That file is already on the site, so it verifies instantly.)
2. Sitemaps → submit `https://enhanceddentalclinic.com/sitemap.xml`.
3. URL inspection → "Request indexing" for: `/`, `/en/`, `/dental-prices.html`, `/dental-implant-cost.html`, `/veneers-cost.html`, `/root-canal-cost.html`, `/scaling-cost.html`, `/emergency-dental-care.html`, `/dentist-6th-of-october.html`.
4. If the old `enhanceddental.github.io` property exists, use **Settings → Change of address** to the new domain.

**Bing Webmaster Tools** (bing.com/webmasters). This feeds ChatGPT search and Copilot:
1. Sign in → "Import from Google Search Console" (one click, after step 1 above).
2. Sitemaps → submit the same sitemap. (IndexNow already pings Bing on every deploy.)

Then tell me and I'll check the indexing reports with you.
