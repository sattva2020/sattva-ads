# Visual remarketing: Display, Demand Gen on Discover and Gmail

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Gate (`google-remarketing-gate.md`) must be 🟢 for the ads involved.

## 1. Two jobs

- Bring back people who are close to a decision, and keep the brand on the short list of the much larger group that will buy later [RULE].
- With a months-long B2B cycle the second job dominates, so these campaigns are judged on click and view-through conversions plus brand and direct-traffic trends, never on clicks alone (`google-remarketing-control.md` §2) [RULE].

## 2. Campaign type and order

- Display is moving into Demand Gen: a migration tool rolls out from June 2026; later, new Display campaigns can be created only inside Demand Gen and remaining ones migrate automatically [GOOGLE:HC-17051545]. Migration cannot be undone and the Display Network channel is on by default after it [GOOGLE:HC-17051545].
- Demand Gen has no Observation mode for non-demographic audiences, no Combined audiences, no Manual CPC or bid adjustments [GOOGLE:HC-17051545]: lists are targeted or excluded; build "visitors minus leads" in GA4 or Audience builder [RULE].
- Demand Gen serves on YouTube (in-stream, in-feed, Shorts), Discover, Gmail and the Google Display Network; Maps in beta [GOOGLE:HC-13695777] [GOOGLE:HC-17051545].
- Order [RULE]:
  1. **Display** — a standalone Display campaign if the account still offers one, otherwise Demand Gen with the Display Network channel only.
  2. **Demand Gen, Discover only** — 2–4 weeks after step 1 shows results, or together with it if the owner funds a test.
  3. **Demand Gen, Gmail only** — a 2-week test with a fixed budget and a decision date (§6).
  4. Video placements → `google-youtube-remarketing.md`.
- One channel per campaign, so each one is budgeted, judged and switched off on its own [RULE]. Google recommends keeping "All Google channels"; to guarantee volume on one channel it suggests a separate ad group with a higher target CPA. Channel controls are set per ad group, and "Let me choose" offers YouTube in-stream, in-feed, Shorts, Discover, Gmail, Maps and the Display Network [GOOGLE:HC-15973205].
- Never Performance Max for remarketing: audience signals are suggestions and ads may serve outside them [GOOGLE:HC-14587068].

## 3. Settings checklist (every visual remarketing campaign)

| Setting | Value | Source |
|---|---|---|
| Conversion goal | the primary qualified-lead conversion only; campaign-specific goal if the account default differs | [GOOGLE:HC-9143218] [RULE] |
| Bidding | Maximize conversions without a target at start; Demand Gen moves to target CPA only after ≥50 conversions, and with target CPA the daily budget is ≥10× the target | [GOOGLE:HC-14509385] [GOOGLE:HC-13695777] |
| Budget | Demand Gen minimum USD 5/day; start visual remarketing at roughly 10% of the Search budget, never below the platform minimum | [GOOGLE:HC-13695777] [RULE] |
| Audience | own lists only (website, YouTube, Customer Match if the gate allows); no custom segments, interests, demographics or Lookalike | [RULE] |
| Audience mode | Targeting — Google recommends it for Display (Observation for Search); Demand Gen has no Observation | [GOOGLE:HC-7365594] [GOOGLE:HC-17051545] |
| Optimized targeting | **off in every ad group**. Google turns it on by default (with demographic expansion) and finds people beyond your segments; it is switched off in the ad group settings. Re-check after copying or migrating a campaign | [GOOGLE:HC-10537509] [GOOGLE:HC-10538014] [RULE] |
| Lookalike | not added; Google is moving Lookalike in Demand Gen to suggestion mode, where the reach setting is no longer a hard limit | [GOOGLE:HC-16902001] [RULE] |
| Location and language | per market. Default is ad group level with "All locations" / "All languages": set both in every ad group; the campaign-level option exists only at creation and cannot be reverted after publishing, so decide before publishing | [GOOGLE:HC-13695389] [RULE] |
| Devices | exclude TV screens. Most Demand Gen impressions usually go to mobile: when desktop buyers matter, run a separate desktop campaign (and leave vertical 9:16 assets out of it); a separate device split also isolates app traffic | [RULE] |
| View-through optimisation | on by default in new Demand Gen campaigns (open beta); video assets only; offline conversions not supported; Google suggests a 1-day view-through window first. With an offline qualified-lead goal decide it on purpose | [GOOGLE:HC-16399666] [RULE] |
| Automatic assets | image enhancements, image-to-video and generated assets off; Google lists them for Demand Gen but the pages checked do not say how to switch them off — check in the account | [GOOGLE:HC-17051545] [RULE] |
| Frequency | no cap exists in Demand Gen; use the levers in §5 | [GOOGLE:HC-6034106] [GOOGLE:HC-14509385] |
| Source label | static campaign-level suffix such as `adnet=dg_display` (`{network}` does not work here) | [GOOGLE:HC-6305348] [RULE] |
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

- A months-long cycle means the same buyers see the ads for months.
- Demand Gen cannot cap frequency: Google answers "no" and shows only unique reach and impressions; capping exists only in Display and Video campaigns, so standalone Display can be capped until it migrates [GOOGLE:HC-6034106] [GOOGLE:HC-14509385].
- Levers instead [RULE]: shorter list duration; exclude hotter-stage and converted lists; fewer channels at once and a budget that fits the list size; rotate in new creatives every 6–8 weeks; read impressions per unique reach monthly and act when a small list gets most of the impressions. Google gives no target number.

## 6. Placements and the Gmail test

- Display channel: review the "where ads showed" report monthly; exclude irrelevant apps and sites at campaign or account level [RULE]. Discover and Gmail report only at channel level; "where ads showed" exists for the Display Network channel [GOOGLE:HC-15973205] [GOOGLE:HC-17051545].
- Gmail: 2 weeks, fixed budget, calendar reminder on day 14. Qualified leads or clear view-through conversions → keep; nothing → stop, and don't re-test without a new reason (new offer, new market) [RULE].
- Visual campaigns take several days to a week to find their audience; don't judge them in the first days [RULE].
