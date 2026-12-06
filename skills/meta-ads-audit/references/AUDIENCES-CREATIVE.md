# Audiences and creative

## 1. Cold audiences

- Cold = everyone not explicitly grouped as people who already know the brand; warm = custom audiences. [RULE]
- Two cold setups: interests (Meta "detailed targeting") and broad (Meta "Advantage+ audience"). Interests only nudge delivery; the real targeting is interests plus what the ads say. Meta announced Andromeda (ads retrieval) in Dec 2024 and described creative diversification with GEM ranking in Dec 2025 [META:ENG-andromeda-2024] [META:MB-creative-diversification].
- Use interests for a new ad account, new offer, new pixel or new product topic — one interest is enough as a nudge; go broad once the campaign has conversion data. [RULE]
- Per ad set: 1–5 related interests on one theme; don't mix a keyword, a competitor brand and a job behaviour in one ad set. [RULE]
- Audience meter must be green (the "broad" label means big enough, not broad targeting). Yellow/red → add interests, except for deliberately local businesses and warm audiences. [RULE]
- No interest stacking / "narrow further"; no cold lookalikes or purchased interest lists. [RULE]
- Broad = location only (+ age/gender if the ads don't already signal it) plus exclusions. [RULE]
- Wrong people responding → check the interests AND the audience call-outs in the creative. [RULE]
- Countries: choose by the target customer (income, need, culture); limiting to countries that already buy is fine. US, UK, CA, AU and NZ are usually the most expensive; cheaper countries only if the product fits them. For a multi-market client, markets come from the client profile (`## Business`, `## Sites`); missing → ask. [RULE]
- The audience is set at ad set level, not campaign level; ad sets in one testing campaign may share the same audience. [RULE]
- Languages: leave all; add a language only where the ad language isn't widely spoken. Minimum age only for legal reasons (e.g. 21+) [RULE]. Meta: with Advantage+ audience the minimum-age control accepts only 18–25 (API `age_min` 18–25) and maximum age is fixed at 65 [META:DEV-advantage-audience]; weight-loss, supplement and cosmetic ads **must** target 18+ [META:TC-health-2026-07].
- Interest research: type seed terms in detailed targeting; check "Why am I seeing this ad" → advertiser choices on competitors' ads; review your own ad-preference categories. [RULE]

## 2. Advantage+ "suggestion" pitfall

- Age, gender, detailed targeting (interests) and custom-audience inclusions placed in the suggestion area are only suggestions; Meta delivers outside them "when likely to improve performance". [META:HC-938372127764391]
- Controls (always hard limits): locations, minimum age (18–25 in Advantage+ audience), custom-audience exclusions, languages. Locations expand only if "Reach more people likely to respond" is ticked. [META:HC-938372127764391]
- Hard-target only when truly needed (e.g. a product for a narrow life stage): "Further limit your audience" / "Switch to original audience setup", untick "Use as a suggestion". Detailed targeting **can** be an audience control under "Further limit your audience"; in the original setup, Advantage+ detailed targeting may expand interests when Meta expects better performance [META:HC-938372127764391] [META:HC-128066880933676].
- **Retargeting must use "only these people"** — a custom audience left as a suggestion leaks to cold people. Suggestion is fine only when cold people are welcome too. [RULE]
- An unexpected segment is buying → let it; the wrong segment and no sales → Advantage+ audience off and hard-target. [RULE]
- Audit signal: a "retargeting" ad set whose reach is far above the custom audience size, or the custom audience sitting in the suggestion box. [RULE]

## 3. Warm (custom) audiences — sources and retention

| Source | Options | Max retention | Typical windows | Source |
|---|---|---|---|---|
| Website (pixel + CAPI) | all visitors; specific pages; time spent; events refined by parameter | 180 d (API/prefill limit [META:DEV-website-ca]; UI may allow more — verify) | product / sales-page non-buyers 7/10/14 d; lead-magnet page or Lead event 21 d (30/41); all visitors 14/60 d | [RULE] |
| Customer list | email, phone, names…; any opted-in list used with permission | — | all buyers, whole list, per-country list | [RULE] |
| Video | 3 s (little value), 10 s, ThruPlay, % watched (50–75% for reels < 3 min) | 365 d [META:DEV-engagement-ca] | 365 d or shorter | [RULE] |
| Instagram account | started following; engaged (very broad); messaged; saved | 365 d UI [META:HC-214981095688584]; API 730 d [META:DEV-engagement-ca] | ~60 d; "started following" + "engaged" | [RULE] |
| Facebook page | likes/follows; engaged; visited (rarely useful); clicked CTA (high intent; fallback when the pixel is broken); messaged | API 730 d [META:DEV-engagement-ca] | 60 d | [RULE] |

- Engager / visitor windows for warm engagement campaigns: 30–90 d (max 180; six-month-old visitors may be effectively cold); shorter if the need passes quickly. [RULE]
- Pick the window by when people stop being good prospects: low-ticket page visitors 10–14 d, not 90. A longer available window is not a reason to use it. [RULE]
- Event audiences: plain "Lead" / "Purchase" covers everything on the pixel; refine by `content_ids` (best) or `content_name`, found via Test Events. [RULE]
- Build single-purpose audiences and combine include/exclude at ad set level; name them descriptively ("All web visitors 60 days"). [RULE]
- Before using an audience, wait for **Availability = Ready**; size may show Unavailable or Populating for privacy reasons; Meta gives no fill time [META:HC-292880337536354]. Plan for a few days. [RULE]
- Meta may also add people to website audiences from on-platform events [META:HC-666509013483225]. Under core setup (data restrictions) URL-rule website audiences may stop filling — `SETUP-TRACKING.md` §7 [META:HC-124742407297678].

## 4. Minimum sizes

| Rule | Value | Source |
|---|---|---|
| Lookalike seed minimum (Meta) | ≥ 100 people (≥ 100 from one country); no official customer-list upload floor | [META:DEV-lookalike] |
| Usable targeted custom audience | 100 is too small to target alone; use a larger pool until it grows (e.g. a 1,500-person list; switch at ~500 customers) | [RULE] |
| Retargeting / video audience worth creating | ≥ 500–1,000 people | [RULE] |
| Retargeting budget | ≈ 1 per day per 1,000 people; minimum ~3/day | [RULE] |

- Resolution: 100 is Meta's lookalike-seed floor, not a usable retargeting audience; audit against 500–1,000.
- Customer lists: new ad accounts may wait a few weeks before they can create them (business verification can help); a list is marked "Outdated" after 30 days without an update, which may affect delivery; the Match score column (out of 10) shows match quality. [META:HC-170456843145568]
- Expect partial matching (1,000 customers → ~500 matched is common), lower in the EU. [RULE]

## 5. Exclusions

- In manual campaigns Meta does not automatically exclude buyers, leads or followers (observed behaviour; no official statement), so cold audiences contain some warm people. Warm audiences are built mainly to exclude them. [RULE]
- Always exclude: past purchasers of this offer (sales; one-time purchase); people who already became leads, registered, booked, became clients or were disqualified (leads); current followers (follower campaigns); people who converted (retargeting — essential). [RULE]
- Past customers in engagement campaigns: include them when repeat value matters, exclude them if they bought the only product. [RULE]
- Audit signal: a sales or lead ad set with no exclusion audience = paying to reach people who already converted. [RULE]
- Clean data: engagement polluted by an off-topic viral post → use followers or customers instead of all engagers. [RULE]

## 6. Creative system

**Themes (first requirement):** each ad set = one theme — persona, pain point, desire, situation or offer — expressed up to 6 ways in varied formats. Don't put six pain points in one ad set; generic feature ads don't tell Meta which sub-audience to find. [RULE]

**Variety (second requirement):** vary formats, images, locations, fonts, styles and the people shown (age, gender, clothing, setting); never an ad set of one style. Core formats: phone-shot vertical video, produced video, native-looking photo, designed graphic or person shot, product mock-up, plain bold text card; plus experiments. Video matters, and e-commerce needs video for cold traffic, not only stills. Every video ends with a CTA end card (visual pointer + action text in the ad language). [RULE]

**Near-duplicate penalty:** Meta groups ads that share key visual and thematic attributes as variations of one creative; learning and delivery are shared at creative level [META:MB-creative-diversification]. Working heuristics: similarity is judged across all live ads in the account; the same image with tweaked text or colour usually delivers one or neither; the same image with a different concept and banner is only partly distinct; a different visual plus a different message is a separate ad; among duplicates the higher-budget ad wins; the creative of an ad that sat idle can be reused later; don't use a second page or ad account to force delivery [RULE]. Put small tweaks as variations inside one ad (up to 10 assets per ad [META:HC-2720085414702598]).

**Fatigue statuses:** Delivery shows "Creative limited" (cost per result above your past ads, < 2×) or "Creative fatigue" (≥ 2×); exposures of the same image/video across your Page's campaigns count [META:HC-1346816142327858]. Quantified rules: `TESTING-SCALING.md` §7.

**Build standard (per ad set):** [RULE]
- ~6 distinct ads (5 is fine; 9 at ~20/day is too many); scaling campaigns may hold more.
- Each ad: 2 primary texts + 4 headlines + description (the product or lead-asset promise). Not Meta's 5 + 5 maximum.
- 3 sizes: 9:16 (1080×1920), square 1080×1080 or 4:5 1080×1350, thumbnail; key content centred; check Advanced preview per placement.
- CTA Learn More almost always; exceptions Listen now / Watch now (traffic), Send message (DMs), none (comments), automatic Visit Instagram profile (followers).
- Advantage+ creative enhancements OFF except music on stills (Meta: ~30 toggles, some on by default, all can be turned off [META:HC-297506218282224]); Flex media acceptable only if every asset is good; "expand video" OFF; re-check after switching image ↔ video; Flexible format turns everything ON → turn it off. Site links, promo highlights, overlays OFF. No Meta AI text variations; AI images rarely and only on-brand.
- Carousel: ≤ 10 cards, 4:5 or 1:1; exclude Stories.

**Messaging per campaign type:** traffic — audience call-out + curiosity / teaching / behind the scenes / contrarian; leads — clear value, tangibility, several angles; sales — emotional reason to want + rational reason to buy (+ proof for skeptical markets), lead with the outcome; retargeting — continue the relationship, don't restart it. Copy is campaign-type-specific; the ad hooks one theme, the caption leads back to the landing page's claims, and the page must cover every angle the ads use. [RULE]

**Research:** organic winners, Ad Library (long-running active ads; ignore "low impression count" and ads younger than 3–7 days), ad-swipe tools; for inspiration only, never copy. [RULE]

## 7. Compliance

- Losing the ability to advertise can be permanent; workarounds are detected; the Page and IG account can be restricted too [RULE]. Ad review: most ads within 24 h, sometimes longer; it covers creative, targeting, destination and more; ads can be re-reviewed at any time, including while live [META:HC-204798856225114].
- Wrongful rejection → appeal; real breach → edit and resubmit. [RULE]
- No exaggerated or sensational income or health claims ("make sales every day", guaranteed results); your own story is fine, a promise to the viewer is not. No celebrity images, no news-outlet logos. [RULE]
- Personal attributes: never ask ("Are you struggling with diabetes?") or imply you know them ("…like you", "meet other…"). "You/your" alone is fine. Protected: race, ethnicity, religion and beliefs, age, sexual orientation and practices, gender identity, disability, physical/mental health, financial vulnerability, voting status, union membership, criminal record, name, family details. A passing reference to an age group or gender is allowed. [META:TC-personal-attributes]
- Health & wellness — Meta policy (changelog 22 Jul 2026): cosmetic products, procedures and surgeries **may** show before/after transformation, and weight-loss product ads may show the impact and time to results, **when targeted 18+**; weight-loss, supplement and cosmetic ads **must** target 18+. Still banned: negative statements about appearance, close-ups pinching body fat, results "solely by using wearable products", cure claims for listed incurable diseases, clickbait or timeframe promises without qualifiers [META:TC-health-2026-07]. Wellness equipment and devices: no medical or cure claims; claim risk per site: client profile → `## Sites` / `## Compliance`; missing → ask. The advertiser owns compliance of any template or AI output. [RULE]
- IP: no licensed or popular music (only tracks cleared for commercial use), no other people's memes or TV clips. [RULE]
- Profanity: only fully bleeped/blurred and not excessive (rules change roughly yearly — re-check). No flashing or disruptive video. [RULE]
- Special Ad Categories: tick for **Financial products & services** (replaced "Credit" on 14 Jan 2025), employment, housing, social issues / elections / politics [META:DEV-occ-2025]. For financial, employment and housing: age fixed 18–65+, no lookalikes (Special Ad Audience instead), no detailed-targeting exclusions, no Advantage+ audience [META:DEV-special-ad-category] [META:HC-938372127764391]. Social issue / electoral / political (SIEP) ads are banned in the EU since 6 Oct 2025 [META:DEV-occ-2025].
- **Health / sensitive data (separate from ad review):** Meta blocks health, financial and other sensitive information in URLs, parameters, event and content names (e.g. a condition name in the path or in a guide title) and applies dataset **data source categories** (core setup / mid- and lower-funnel event restriction / full restriction) [META:HC-361948878201809] [META:HC-511197658391698]. Fix: neutral URLs and event/content names; tick "not sending sensitive data"; read results via custom columns; inspect Sampled activities / Diagnostics → blocked parameters; appeal false positives [RULE]. Neutral custom events carrying only a value may also fail: under restrictions custom events are blocked until reviewed [META:HC-511197658391698]. Changing the IG page category does not help; uploading sales later does not restore optimisation [RULE]. Full framework: `SETUP-TRACKING.md` §7.
