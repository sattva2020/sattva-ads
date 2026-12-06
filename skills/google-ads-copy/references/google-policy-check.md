# Policy check before submission

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. This is a pre-submission screen, not legal advice; the owner makes market-legal calls.

## 1. Scope [RULE]

Check before every submission, after every edit and in every language: headlines, descriptions, paths, sitelinks, callouts, snippets, image content, video voiceover, captions and on-screen text, final URLs and the landing pages behind them. A clean ad on a page full of health claims is still at risk (destination requirements: not verified in Google docs).

## 2. Google policies that matter for wellness equipment

| Policy | What Google says | Source |
|---|---|---|
| Healthcare and medicines | restricts drug terms, unapproved substances (including non-government-approved products marketed as preventing, curing or treating a disease, and products under regulatory action), speculative and experimental treatments, certification programs; June 2025 update | [GOOGLE:POL-176031] [GOOGLE:POL-15595718] [GOOGLE:POL-16257516] |
| Unreliable claims | bans unproven cures for incurable ailments, "miracle cures", unrealistic weight loss in a time frame or with little effort; guarantees need a clear refund policy; testimonials with specific results need a visible "no guarantee, results vary" disclaimer; Google may defer to local regulators on health claims | [GOOGLE:POL-15936857] |
| Health in personalized advertising | ads for "products, services, or procedures to treat or manage chronic health conditions, including over-the-counter medications and medical devices" fall in the Health sensitive category: no Customer Match, remarketing lists, lookalikes, audience expansion or custom segments built from sensitive assets; predefined Google audiences remain | [GOOGLE:POL-16701855] [GOOGLE:POL-143465] |
| Restricted targeting | Demand Gen uses advertiser-curated audiences by default and "may be restricted from serving" in sensitive categories | [GOOGLE:POL-143465] |

Not in the docs sheet (not verified in Google docs) — apply as cautions [RULE]:
- **Medical devices:** no medical-device section was found on the Google Ads healthcare page checked. Treat any treatment or condition claim about a device as high risk.
- **Trademarks:** no competitor or third-party brand names in ad text, paths or images without an owner decision and a legal check.
- **Misleading or unverifiable claims:** "best", "#1", "clinically proven", "certified", "approved" only with a document the owner can show.

**Copy decides the audience options.** Wording about treating or managing a condition can move the ad into the Health category and switch off remarketing and Customer Match [GOOGLE:POL-16701855]. If `google-remarketing` is planned, keep the copy on the business outcome [RULE].

## 3. Health wording tiers [RULE]

The profile's `## Compliance` restricted wording always counts as **Block**. Google does not list words such as detox, cellulite or inflammation; flagging them is this skill's caution.

| Tier | Examples (any language) | Action |
|---|---|---|
| **Block** | cure / heal / treat + a disease or condition; disease names; weight loss in a time frame or "without effort"; "miracle"; guaranteed health results; before/after of bodies; viewer's health attributes ("Struggling with back pain?") | rewrite; never submit [GOOGLE:POL-15936857] [GOOGLE:POL-176031] |
| **Flag** | weight loss, slimming, fat burning, detox, inflammation / anti-inflammatory, cellulite, pain relief, injury recovery, immunity, anti-ageing / longevity, lymphatic drainage, therapy / therapeutic, medical-grade, clinically proven | default: remove. Keep only with documented evidence, a market-legal check and an owner decision (D<n>); never in headlines, paths, sitelinks, asset names or URLs |
| **OK** | the operator's business: new service for the menu, revenue per session, sessions per day, client retention, payback, footprint, power, certifications held, warranty, training, service area | write freely, facts from the owner |

**Rewrite pattern:** move from the end user's body to the operator's business. "Burns fat" → "a body treatment your clients book again"; "reduces inflammation" → "a recovery session for your service menu"; "lose 3 kg in a month" → (delete; no business equivalent).

## 4. Market differences [RULE]

Health-claim law differs by country and Google may defer to local regulators [GOOGLE:POL-15936857]. Each language version gets its own check by a native reader; a claim accepted in one market is not evidence for another. Record market-specific decisions in the profile's `## Compliance`.

## 5. Procedure

1. Collect every text in every language: ad fields, assets, image descriptions, voiceover transcript, captions, final URLs.
2. Scan against the profile's restricted wording and §3 tiers; quote each hit.
3. Check the landing page of every final URL (all languages) for Block and Flag wording; page issues go to the owner, the skill does not edit sites.
4. Decide the Health-category impact (§2) and tell `google-remarketing` if remarketing becomes impossible.
5. Verdict per item: `OK | FLAG | BLOCK | PAGE` with the rule or tag and a rewrite.
6. Owner signs off; record date and approver. Only then does copy go into the launch plan.

## 6. Disapproved or limited ad [RULE]

1. Read the policy Google names on the ad; match it to §2–3.
2. Fix the asset (or the landing page) — do not argue the wording first.
3. Resubmit once, or appeal once if you believe the decision is wrong; keep the change log.
4. Never delete the ad: pause it. Never create look-alike ads to get around a review.
5. Repeated disapprovals for one product → stop and review the landing page and the product framing with the owner before any new ad.
