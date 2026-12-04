# AEO (AI search) workspace: Enhanced Dental Clinic

Set up 4 Dec 2026 from the `wespreadjam/aeo-resources` list, using its recommended tool **OpenAEO** (MIT, commit c2ceed6). The skill is installed in `.claude/skills/openaeo/`, so any future Claude Code session in this repo can run `/openaeo`. Nothing in `aeo/` or `.claude/` is deployed: the site build only uses the zip, `site-update.tar.xz` and `updates/`.

Goal: get Enhanced **named and recommended** when patients ask ChatGPT, Google AI Mode / AI Overviews, Gemini, Perplexity, Copilot and Claude for a dentist in 6th of October.

## Files

| File | What it is |
|---|---|
| `brand.json` | brand, aliases (Arabic + English), market, competitors |
| `prompts.md` | 24 patient questions (12 Egyptian Arabic, 12 English) + 5 branded ones. Approved |
| `paste-pack.md` | the same questions, ready to paste into each AI app, with instructions |
| `answers/<engine>/<id>.md` | one saved answer per file (empty until collected) |
| `site-check.json` | technical AI-readiness check (4 Dec 2026) |

## Status of the loop

| Step | Status |
|---|---|
| 0. Brand + competitors | Done. Competitors from owner: Shiny White, Whity, Dentolashen |
| 1. Prompt set | v1 approved by owner (4 Dec 2026) |
| 2. Collect answers | Claude done (29 answers, 4 Dec). ChatGPT + Google AI Mode: owner, by hand |
| 3. Score | Claude scored: `results.json` |
| 4. Accuracy check | Done for Claude: see `report.md` §9 |
| 5. Why competitors win | Started: see "First findings" |
| 6. Site check | Done |
| 8–9. Report + fixes | `report.md`; fix 01 drafted in `fixes/` |
| 10. Measurement (GA4 AI referrals) | To do |
| 11. Re-run monthly | Same prompts, same way, into `answers-<date>/` |

## Site check results (4 Dec 2026)

Run against an exact local build of this branch, because this cloud workspace's network can't reach the live domain. So the CDN test covers GitHub Pages behaviour only in theory; GitHub Pages doesn't block bots.

**Passed:**
- robots.txt allows every AI search, user and training bot (OAI-SearchBot, ChatGPT-User, GPTBot, PerplexityBot, Perplexity-User, ClaudeBot, Claude-User, Claude-SearchBot, Googlebot, Google-Extended, Bingbot, DuckAssistBot, MistralAI-User, Meta, Amazon, Apple).
- All pages are plain HTML. The homepage has 7,800 characters of readable text without JavaScript.
- Schema on the homepage: Dentist, MedicalClinic, Person (dentists), FAQPage, MedicalProcedure, OpeningHours, PostalAddress, GeoCoordinates.
- Canonicals present on all 40 pages crawled; no noindex; no errors.
- Sitemap: 115 URLs, all with real lastmod dates (newest 2026-12-04).
- `llms.txt` present; IndexNow pings Bing (which feeds ChatGPT search and Copilot) on every deploy.
- Prices are written as plain text (e.g. "6,000 جنيه", "EGP 1,500").

**Ignored (false alarms from the tool):** "no prices found" (the script only recognises $ € £, not EGP/جنيه) and "canonical points to a different page" (caused by testing on a local copy).

**Real gap:** `llms.txt` doesn't list 21 English pages, including most of the newer patient guides: veneers vs crowns, Korean vs Swiss implants, root canal vs extraction, implant vs bridge vs denture, does root canal hurt, how long implants last, bone grafting, scaling cost, broken tooth, bleeding gums, tooth sensitivity, endodontist page, root canal retreatment and others. Its "Links" section also has two treatment pages filed in it by mistake. Small fix, proposed.

## First findings (web search, 4 Dec 2026, not yet AI answers)

Searching "best dental clinic 6th of October" in English and Arabic returns **directories, not clinic websites**: Vezeeta (280 dentists listed for 6th of October), WhatClinic, MisrConnect, MEDOC, Yellow Pages Egypt. AI engines that search the web draw from the same pages. So for a local clinic, being correct and well-reviewed **on those directories** is likely to count for as much as the website. To confirm once answers are collected (look at which sites they cite).

- Enhanced already has a WhatClinic listing (consultation 300–500 EGP; owner confirmed correct).
- Clinics that came up: Smile Up Dental Clinic (Vezeeta, 4.5/5 from 752), Ultra Dental Care & Esthetics, Apple Dental Clinic, Dental Wellness Clinic (Dr. Lamiaa Helmy, October Plaza), Mint Dental Clinic. These are only the ones search surfaced, **not** confirmed competitors.

## Next steps

1. ~~Owner: review prompts, name competitors~~ Done 4 Dec 2026. Still open: the correct spelling/website of Dentolashen, and whether Shiny White and Whity have October/Zayed branches.
2. **Owner (~1 hour):** run `paste-pack.md` in ChatGPT and Google AI Mode from your phone in October, or paste the answers into chat.
3. **Claude:** run the Claude answers automatically, score everything, check what AI says about Enhanced's prices/hours/doctors, write the report and ranked fix list.
4. **Claude, with your OK:** fix `llms.txt`; set up a GA4 channel for AI referrals (chatgpt.com, perplexity.ai, gemini.google.com, copilot.microsoft.com); add "ChatGPT / AI" as an answer to "how did you hear about us" at reception.
