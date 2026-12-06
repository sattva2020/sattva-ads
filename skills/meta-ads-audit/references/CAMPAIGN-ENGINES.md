# Campaign types

Six campaign types, each described by a campaign type card: when to use · prerequisites · settings · audience · budget (USD-equivalent starting points) · structure · creative · metrics · when to stop or scale. Threshold detail: `METRICS-THRESHOLDS.md`. Test schedule: `TESTING-SCALING.md`.

## 1. Goal → campaign type

| Goal / situation | Campaign type | Objective in Ads Manager | Wrong choice if… |
|---|---|---|---|
| Push a proven organic post so people comment a keyword or send a DM | Engagement (§2) | Engagement | The aim is for cold people to buy or book a sales call [RULE] |
| Grow relevant Instagram followers; social proof for a young account | IG followers (§3) | Traffic → Instagram profile visits | The IG account is inactive or the bio and pinned posts are weak [RULE] |
| More views on a nurture asset (podcast, blog, video) | Traffic (§4) | Traffic → landing page views | The destination is a sales page, shop or limited-time offer — traffic optimisation brings clickers, not buyers [RULE] |
| Email opt-in, free webinar, discovery / strategy call, B2B enquiry | Leads (§5) | Leads → Website → Lead event | The follow-up behind the lead is untested and there is no learning budget [RULE] |
| Cold visitors buy on the first visit: low-price product, paid workshop, low-ticket digital | Sales (§6: testing → scaling) | Sales → Website → Purchase | High-ticket, or an offer that only works for warm people [RULE] |
| Move a specific warm group to the next step (visited but didn't buy, webinar attendee → sales page, launch cart) | Retargeting (§7) | Same objective as the destination's campaign type (assumption — see §7) | The offer suits anyone → use that campaign type and add a warm ad set [RULE] |
| High-ticket offer | Retargeting (warm sales) or Leads → nurture | — | Never cold sales campaigns [RULE] |
| Small budget / learning phase / little creative capacity | Engagement, IG followers or Traffic | — | — [RULE] |
| Subscription / SaaS to cold traffic | Leads (free trial), App promotion for store apps, or a low-ticket entry product → subscription | — | Instant cold subscription is a hard sell [RULE] |

Decision order: [RULE]
1. Does anything already convert? No → cheap campaign types to validate the destination, or a budgeted learning test (`CORE-PRINCIPLES.md` §2).
2. Proven lead asset (webinar, call, lead magnet, enquiry form) with a converting page → Leads; can run alongside cheap types.
3. Something converts cold at a low price → Sales.
4. High-ticket or already-warm people → Retargeting.
- Keep sales builds and boosted organic posts in separate campaigns; they can run side by side. [RULE]

Defaults for every campaign type unless its card says otherwise: [RULE]
- Ad set budget (ABO) with budget sharing OFF; one campaign per asset or offer; new ideas as new ad sets over time, at most one campaign per purpose.
- Up to 6 ads per ad set.
- Advantage+ creative enhancements OFF except music on still images; site links OFF; CTA "Learn More"; click-test the URL.
- Meta context: Ads Manager has six objectives (Awareness, Traffic, Engagement, Leads, App promotion, Sales) [META:HC-1438417719786914]. Sales, Leads and App campaigns now open in the Advantage+ campaign setup; the manual builds here switch the levers to "Advantage+ off" on purpose — `SETUP-TRACKING.md` §9 [META:HC-1292656978738967].

## 2. Engagement campaigns

- **When:** boost a post that already produced real conversation (comments, DMs, people moving forward), not just likes. Cold audience → CTA to something free (guide, video, article, freebie for an email). Warm audience → CTA may sell (book a call, workshop, limited offer). [RULE]
- **Never:** cold engagement → limited-time offer or sales call. Borderline: cold → free webinar or strategy call; watch lead quality and move to the Leads objective if it is poor. [RULE]
- **Prerequisites:** organic post with a clear keyword / DM call to action, an automated DM flow, warm audiences built for exclusion. [RULE]
- **Settings:** Engagement → manual engagement campaign. Comments: conversion location "On your ad", goal post engagement (maximise engagement with a post). DMs: message destination Instagram only. Manual placements: Facebook OFF, Instagram ON (drop a single placement only if it crops badly). Use the existing post. CTA button: none (comments) or Send message (DMs). [RULE]
- Post engagement also counts likes and saves; there is no comments-only goal. [RULE]
- **Audience:** warm — site visitors 30–90 d, IG/FB engagers 30–90 d, past customers when repeat value matters (exclude them if they already bought the only product); or cold interests / broad. Exclude buyers and downloaders. [RULE]
- **Budget:** ~5 USD per ad per day; a small warm audience may need less. [RULE]
- **Structure:** one evergreen campaign per IG account (`Engagement – <account>`); ABO ad sets named audience + date + promotion; 1–2 existing posts per ad set. Start with interests at ~5/day; with data, the next promotion goes broad at ~10/day. [RULE]
- **Metrics:** custom columns Post comments / Messaging conversations started vs spend; frequency. Link CTR and ROAS are not needed. The acceptable cost per comment or DM comes from your own unit economics (list conversion %, DM close rate, order value): e.g. 20 spent for 20 comments is fair, 20 spent for 1 comment is bad. [RULE]
- **Stop / scale:** promotion ended or clearly worse than sibling ad sets → off; keep the posts that bring the cheapest comments from people who match the target customer; scale while frequency has room. [RULE]

## 3. IG follower campaigns

- **When:** an active IG account (stories, regular posts), or a new account that needs social proof before sales campaigns. Not optimised for leads or sales. [RULE]
- **Prerequisites:** clear bio, pinned posts with keyword CTAs, a feed that shows why to choose you (top 12 posts chosen deliberately); custom audience of current followers. [RULE]
- **Settings:** Traffic → manual traffic → conversion location Instagram (select the FB page for the Ad Library, untick Facebook page) → Instagram profile visits. Manual placements, Facebook OFF. Use an existing post; CTA is set automatically to "Visit Instagram profile". Bad crop → remove that placement at ad set level. [RULE]
- **Audience:** cold interests or broad; always exclude current followers (Meta does not). To reach existing followers use Engagement instead. [RULE]
- **Budget:** ~5 USD per ad per day; raise if frequency has room, lower for a tiny niche with high frequency. [RULE]
- **Structure:** one `Followers – <account>` campaign; ABO ad sets by audience + date + angle; interests at ~5/day, then broad at ~10/day; budget sharing (≤ 20%) only between ad sets for the same target customer. [RULE]
- **Creative:** content people value (teaching, inspiration, stories, values), not memes or pure entertainment. Useful patterns: fix a desire or pain, a contrarian take, "what I would do if I were <target customer>". "Follow for more" in creative and caption. Reuse posts that historically brought follows from non-followers. [RULE]
- **Metrics:** CPM < 40 USD (ideal < 20); CTR (all) 2–5%; ignore link CTR (it can exceed CTR all here); result = profile visits; visit → follow ≥ 5% (hover the result to see follows); cost per follower vs what a follower is worth. Example: 220 visits → 34 follows (~15%). [RULE]
- **Stop / scale:** follow rate < 5% → mismatch between ad and profile (one weak ad on a proven profile → the ad is the problem); turn off ad sets that don't work. [RULE]

## 4. Traffic campaigns

- **When:** send people off Meta to a nurture asset you own (podcast, blog, video embedded on your site, newsletter) that contains a CTA to the next step. Never to a sales page, shop or limited-time offer. [RULE]
- **Prerequisites:** asset hosted on your own site with the pixel (third-party video hosts can't carry it); linking straight to the host is acceptable only if no page exists and you don't need to retarget. [RULE]
- **Settings:** Traffic → manual traffic campaign; conversion location Website; maximise landing page views; Advantage+ placements; CTA Listen now (podcast) / Watch now (video) / Learn more (article); no browser add-ons. [RULE]
- **Audience:** cold interests / broad; warm (50–75% video viewers, visitors, followers) when you deliberately move people to the next step. [RULE]
- **Budget:** boosting 1–2 existing posts ~5/day per ad (time-sensitive cold push ~15); full build ~10–15/day per ad set (time-sensitive ~25). [RULE]
- **Structure:** one campaign per asset type (`Traffic – Podcast`); ABO ad sets per episode / asset / audience; up to 6 ads, 2 primary texts, 4 headlines; budget sharing ON only if ad sets point to the same asset. [RULE]
- **Creative:** untested asset or low budget → existing organic posts (DM-automation CTA plus link is fine); tested asset → full set with a clear audience call-out and an angle (curiosity, teaching, behind the scenes, contrarian). Traffic copy is not reused for lead or sales campaigns. [RULE]
- **Metrics:** CPM, CPC, CTR 2–5%, frequency 2–3; add Website landing page views + cost per LPV: < 1 excellent, 1–3 normal, > 3 inefficient (unless the asset sells high-ticket directly). High CTR and cheap clicks but few LPVs → people leave before the page loads: check page speed and whether the ad promises enough. [RULE]
- **Stop / scale:** an asset whose CTA nobody follows → off; investigate outlier ad sets by cost per LPV. [RULE]

## 5. Lead campaigns

- **When:** lead magnet / email opt-in, free webinar (live or evergreen), discovery or strategy call, B2B enquiry or quote request; you pay more per person to skip the warm-up. [RULE]
- **Prerequisites:** a proven conversion path (opt-in or enquiry page, nurture sequence, webinar, call / sales process); pixel firing Lead; backend tag or CRM source field marking ad-sourced leads. [RULE]
- **Settings:** Leads → ABO → conversion location Website (also for call bookings; not Meta calls) → event Lead; all placements; CTA Learn more; skip Meta AI text variations; enhancements OFF. Instant forms are a separate build — `meta-lead-gen` skill. [RULE]
- **Audience:** cold interests / broad; warm-only for mid-funnel steps (sales calls); always exclude people who already became leads, registered, became clients or were disqualified. [RULE]
- **Budget:** ~20–30/day per ad set (cold or warm); tiny warm audience ~15; time-boxed push (e.g. ~10-day webinar promotion) ≥ 30 and scale fast. [RULE]
- **Structure:** one campaign per lead asset (`Lead – <asset>`), never mix assets; ABO ad sets audience + date + asset; 6 ads (5 is fine), 2 primary texts, 4 headlines; budget sharing ON only for one target-customer group on the same asset. [RULE]
- **Creative:** always a full creative set (higher cost per result than traffic); turn the asset's value list into angles (curiosity, instant value, problem/solution, authority, transformation); make the asset tangible (mock-ups); urgency only when it is real. [RULE]
- **Metrics:** CPM < 40, CPC < 3, CTR 2–5%, link CTR ≥ 50% of CTR all, frequency 2–3; Leads + cost per lead vs the CPL table; LPV → lead ~50%. Ignore in-platform ROAS (sales happen after the attribution window) — compute it from backend data. [RULE]
- **Lead quality (CRM):** judge CPL **and** qualified-lead rate plus cost per qualified lead from backend lead statuses, per ad set and ad — `METRICS-THRESHOLDS.md` §4. Bands (< 40% swap · 40–60% monitor · ≥ 60% OK; CPQL > 1.5× target → swap) are analog rules [ANALOG:coreyhaines]; the target CPQL comes from the client's numbers (client profile → `## CRM`; missing → ask). Option: send only qualified leads back to Meta as the optimisation event via CAPI (`action_source=system_generated`) [META:DEV-capi-server-event] — flag as an option, not a default.
- **Stop / scale:** an ad clearly worse than its siblings after the 1–7 day window → off; frequency < 2 with CPL in range → scale; CPL above the top band → audit the funnel, not only the ads; no leads after launch → check the URL first. [RULE]

## 6. Sales campaigns — low ticket (testing + scaling)

- **When:** the destination converts cold visitors on the first visit — low price, low risk, buyer already aware of the problem and the type of solution. Rough price bands: ~20–50 low ticket, ~450 mid, four figures and up high; a front-end product of at least ~17 USD with an order bump or one-time offer behind it. Warm-only variant: follow-up or premium offers for past buyers. [RULE]
- **Prerequisites:** funnel proven organically (or a budgeted learning test); pixel with Purchase; past-purchaser audience built and clearly named; current IG/FB profile (people check credibility); URL tested. [RULE]

### 6a. Testing campaign
- **Name:** `sales testing – <offer>`. **Ad set budget (ABO)**, budget sharing OFF. [RULE]
- **Settings:** Sales → Website → maximise number of conversions → pixel → Purchase; all placements; promo highlights, site links, overlays OFF; CTA Learn More. [RULE]
- **Ad set:** one per theme / persona, named `<audience> – <date> – <theme>`; interests as a nudge (first sales campaign, new product, new pixel), then broad; always exclude past purchasers. [RULE]
- **Ads:** 6 different ads (one per main format), variations inside each ad, 2 primary texts + 4 headlines + description. [RULE]
- **Budget:** ~30/day per ad set as the practical floor (20 can work); time-boxed launch ~50/day; at least 3 days before judging (~90 per test). [RULE]
- New theme → new ad set in the same campaign; keep adding. [RULE]

### 6b. Scaling campaign
- **Create it when** 2–4+ winners show high, consistent volume (e.g. 40–50 sales; 10–15 is low) over ~1–3 weeks, Meta keeps spending on them and ROAS is good (e.g. ~1.8–2). Only one winner → scale its testing ad set instead. [RULE]
- **Name:** `sales scaling – <offer>`; **Advantage+ campaign budget (ex-CBO)**, starting higher (e.g. ~100/day). One ad set `broad scaling – <date>`, broad, no interests, past purchasers excluded. [RULE]
- Bring winners in via Use existing post → **Post ID** to keep their social proof; "Duplicate with existing reactions" is faster but sometimes loses it. [RULE]
- Leave the testing originals ON; lower their budget if they lag; turn off only when dead. Never run two testing campaigns with the same creative. [RULE]
- New batch of winners → new ad set in the scaling campaign; raise the campaign budget gradually (e.g. 100 → 140–180). [RULE]

- **Creative:** give an emotional reason to want it and a rational reason to justify buying, plus proof for skeptical or experienced markets — in the hook, visual, primary text and headline. Lead with the outcome and feeling, not the feature list; don't copy big brands' rule-breaking ads. [RULE]
- **Metrics:** CPM → CPC → CTR (all) → link CTR ≥ 50% → frequency → ROAS → purchase conversion value (Website only); ad set level first, then ad; the scaling campaign uses the same metrics. CPM > 40 with positive ROAS → keep; ROAS decides. [RULE]
- **Stop / scale:** off = no sales or not profitable (high CPM alone is not a reason); keep profitable ads with modest ROAS (~1–1.5); scale while frequency has room and accept falling ROAS if total profit rises (e.g. 2.16 → 1.7). [RULE]

## 7. Retargeting campaigns

- **When:** move a specific warm group to the next step with creative that continues an existing relationship (visited but didn't buy → come back; webinar → sales page; launch cart open / bonus / close). If the offer suits anyone → use that campaign type plus a warm ad set with the same creative. [RULE]
- **Prerequisites:** ≥ 500–1,000 people per audience type; pixel + CAPI with events refined by a unique parameter (`content_ids`); custom audiences show Availability = Ready [META:HC-292880337536354]; clean data source. [RULE]
- **Objective:** use the destination's campaign-type objective (sales → Purchase, leads → Lead). Flag it as an assumption in the output. [RULE]
- **Audience:** "only these people" — switch to the original audience setup / "Further limit your audience" and untick "Use as a suggestion"; otherwise Meta expands to cold people [META:HC-938372127764391]. Typical windows: sales-page non-buyers 7/10/14 d; lead-magnet page or Lead event 21 d; site visitors 14/60 d; IG/FB followers + engagers ~60 d. Always exclude people who converted. [RULE]
- **Budget:** ad set budget (ABO), sharing OFF; ≈ 1 per day per 1,000 people; minimum ~3/day; unknown size ~5/day. [RULE]
- **Structure:** one campaign per follow-up step / offer / launch (`Retarget – <offer> – <audience>`); ad set = audience + window + exclusions; launches use sequential ad sets (cart open → bonus → close); bonus ad sets may run only 24–48 h. [RULE]
- **Creative:** drive to the offer, nurture, social proof, urgency / scarcity (warm only), objection handling (useful almost always), optional discount, belief-building; don't re-introduce the brand; mix formats; 2 primary texts × 4 headlines. [RULE]
- **Metrics:** frequency is the control metric — check it after the first ~24 h (the only allowed early look): frequency ~10 within 1–2 days → cut budget; reach far below audience size with high CPM → raise. CPM may be higher than cold while conversions per unit of spend are better. Healthy exposure ≈ frequency 2–3 over the window; no conversion after that → not a buyer; don't extend the window. [RULE]
- **Stop:** each launch ad set when its step ends; a new follow-up step → a new campaign. No separate CTR/CPA/ROAS targets — use the destination campaign type's. [RULE]
