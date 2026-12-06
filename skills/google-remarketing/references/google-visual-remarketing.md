# Visual remarketing: Display, Demand Gen on Discover and Gmail

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Gate (`google-remarketing-gate.md`) must be 🟢 for the ads involved.

## 1. Two jobs

- Bring back people who are close to a decision, and keep the brand on the short list of the much larger group that will buy later [RULE].
- With a months-long B2B cycle the second job dominates, so these campaigns are judged on click and view-through conversions plus brand and direct-traffic trends, never on clicks alone (`google-remarketing-control.md` §2) [RULE].

## 2. Campaign type and order

- Display is moving into Demand Gen: a migration tool rolls out from June 2026; later, new Display campaigns can be created only inside Demand Gen and remaining ones migrate automatically [GOOGLE:HC-17051545].
- Demand Gen serves on YouTube (in-stream, in-feed, Shorts), Discover, Gmail and the Google Display Network; Maps in beta [GOOGLE:HC-13695777] [GOOGLE:HC-17051545].
- Order [RULE]:
  1. **Display** — a standalone Display campaign if the account still offers one, otherwise Demand Gen with the Display Network channel only.
  2. **Demand Gen, Discover only** — 2–4 weeks after step 1 shows results, or together with it if the owner funds a test.
  3. **Demand Gen, Gmail only** — a 2-week test with a fixed budget and a decision date (§6).
  4. Video placements → `google-youtube-remarketing.md`.
- One channel per campaign, so each one is budgeted, judged and switched off on its own [RULE]. How channels are picked inside Demand Gen (UI wording): not verified in Google docs.
- Never Performance Max for remarketing: audience signals are suggestions and ads may serve outside them [GOOGLE:HC-14587068].

## 3. Settings checklist (every visual remarketing campaign)

| Setting | Value | Source |
|---|---|---|
| Conversion goal | the primary qualified-lead conversion only; campaign-specific goal if the account default differs | [GOOGLE:HC-9143218] [RULE] |
| Bidding | Maximize conversions without a target at start; Demand Gen moves to target CPA only after ≥50 conversions, and with target CPA the daily budget is ≥10× the target | [GOOGLE:HC-14509385] [GOOGLE:HC-13695777] |
| Budget | Demand Gen minimum USD 5/day; start visual remarketing at roughly 10% of the Search budget, never below the platform minimum | [GOOGLE:HC-13695777] [RULE] |
| Audience | own lists only (website, YouTube, Customer Match if the gate allows); no custom segments, interests, demographics or Lookalike | [RULE] |
| Audience mode | Targeting — Google's default for Display and Video | [GOOGLE:HC-7365594] |
| Optimized targeting | **off**. Google: it finds people beyond your segments; to turn it off you first add targeting signals. Default in Demand Gen: not verified in Google docs | [GOOGLE:HC-13541369] [RULE] |
| Lookalike | not added; Google is moving Lookalike in Demand Gen to suggestion mode, where the reach setting is no longer a hard limit | [GOOGLE:HC-16902001] [RULE] |
| Location and language | per market; in Demand Gen set at ad group level (not verified in Google docs) | [RULE] |
| Devices | exclude TV screens | [RULE] |
| Automatic assets | asset enhancements, auto-generated video and extra layouts off (setting names not verified in Google docs) | [RULE] |
| Exclusions | hotter-stage lists and customers per the strategy map | [RULE] |
| Health gate | 🟢 for these ads | [GOOGLE:POL-16701855] |

## 4. Creative rules

- Order of preference for visuals [RULE]:
  1. real photos — the product installed at client sites (with permission), the team, installation and service;
  2. a few real photos extended with AI: new crops, cleaner backgrounds, context scenes;
  3. AI concept scenes without recognisable people, when nothing real exists;
  4. unedited stock — avoid; it builds neither memory nor trust.
- No text, prices or claims inside images: responsive placements crop images and overlay headlines [RULE].
- Master in square (1:1, high resolution) with the subject in the central area, so landscape (1.91:1) and portrait crops still work; add the logo as a logo asset [RULE]. Exact image specs → `google-ads-copy`.
- No AI faces passed off as staff or customers; no AI before/after; no body-transformation images; no health outcomes in images or text [RULE] [GOOGLE:POL-15936857] [GOOGLE:POL-176031].
- Testimonials with specific results carry a visible "results vary, no guarantee" disclaimer [GOOGLE:POL-15936857].
- Headlines and descriptions adapted from the Search remarketing ads; one CTA chosen manually to match the landing-page action (e.g. "Get quote") [RULE].
- Single-image ads first; carousels only with budget to test them [RULE].
- Copy lengths, languages and policy review → `google-ads-copy`.

## 5. Frequency

- A months-long cycle means the same buyers see the ads for months. Aim for roughly 3–5 impressions per person per week across all visual campaigns, watch frequency where the reports show it, and refresh creatives every 6–8 weeks [RULE].
- Frequency-cap settings per campaign type: not verified in Google docs — check the current UI before promising a cap.

## 6. Placements and the Gmail test

- Display channel: review the "where ads showed" report monthly; exclude irrelevant apps and sites at campaign or account level [RULE]. Discover and Gmail report only at channel level (not verified in Google docs).
- Gmail: 2 weeks, fixed budget, calendar reminder on day 14. Qualified leads or clear view-through conversions → keep; nothing → stop, and don't re-test without a new reason (new offer, new market) [RULE].
- Visual campaigns take several days to a week to find their audience; don't judge them in the first days [RULE].
