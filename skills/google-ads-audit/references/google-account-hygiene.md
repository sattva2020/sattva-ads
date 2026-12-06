# Account hygiene and pre-launch checklist

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in [google-source-map.md](google-source-map.md)). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Menu names change often: describe the setting, then find it in the current UI. The skill never changes a setting itself; it lists what a person with access should set, and the owner approves.

## 1. Why hygiene comes first [RULE]

A new or inherited account carries defaults and suggestions that widen reach and spend. Many are reasonable for Google's average advertiser and wrong for a high-ticket B2B lead account with few, slow conversions. Neutralise them before the first activation and re-check them at every audit; an audit that finds results moving after a setting changed by someone else starts here.

## 2. Recommendations, auto-apply, scores

| Item | Google's definition | Our rule |
|---|---|---|
| Auto-apply recommendations | optional feature to apply selected recommendation types automatically; it will not raise the budget; turn types on or off on the Recommendations page (auto-apply, manage subscribed items) [GOOGLE:HC-10279006] [GOOGLE:HC-10276359] | all types **off**; every recommendation is read, then applied by hand only with the owner's yes, one at a time [RULE] |
| Optimization score | an estimate (0–100%) of how well the account is set up to perform, calculated in real time from statistics, settings, status, the impact of available recommendations and recent recommendation history; shown for active Search, Display, Video action, App, PMax, Demand Gen and Shopping campaigns [GOOGLE:HC-9061546] | **not a goal and not a KPI**: a setup estimate, not a performance measure. Never apply or dismiss recommendations to move the score; never report it to the owner as a result [RULE] |
| Ad Strength | feedback on the diversity of RSA assets; "isn't used to calculate Ad Rank, Quality Score, or auction wins" and does not decide serving eligibility; Google reports more conversions on average at higher strength and recommends 2 RSAs with Good/Excellent per ad group [GOOGLE:HC-9921843] | **not a goal**: a qualifying headline ("for clinics, from $5k") that lowers strength but filters out consumers stays. Use Ad Strength only to spot missing assets [RULE] |
| Quality Score | 1–10 keyword diagnostic from expected CTR, ad relevance and landing page experience vs other advertisers over 90 days; "not an input in the ad auction"; not a KPI to optimise or aggregate [GOOGLE:HC-6167118] | read the three components on the highest-spend keywords to find a mismatch; never trade lead quality for a higher score [RULE] |
| Bulk "apply all" | — | never; a bulk apply of many recommendations is the most common cause of "it worked, then it broke" and cannot be read afterwards [RULE] |

Recommendations that usually raise spend or widen reach in a B2B lead account and need a specific reason before applying: raise budget, add broad match or new keywords, switch bid strategy, raise or remove target CPA, optimized targeting, audience expansion, AI Max, new devices or screens [RULE]. Ask for each: who gains if this is applied, and what evidence from this account supports it [RULE].

Google representatives: treat any call or email suggesting changes as a recommendation like the above. Never give a spoken "yes, go ahead"; reply that the owner will review it in writing [RULE].

## 3. Campaign settings that leak spend

| Setting | Our default for Search lead campaigns | Google's position | Tags |
|---|---|---|---|
| Google search partners | off until Search on Google alone is profitable; then a separate, measured test [RULE] | the checkbox exists on campaign creation; whether pre-ticked is not stated | [GOOGLE:HC-9510373] |
| Display Network / Display Expansion | off / not added [RULE] | from October 2026 Display Expansion becomes channel prioritization (High/Low tiers, optional daily cap per channel); from February 2027 Search campaigns with Display Expansion switch automatically; to keep the old setup set Display Network to Low priority with 50% allocation | [GOOGLE:HC-7193800] |
| Location option | "Presence" for B2B equipment sold where the buyer's business is [RULE] | default and recommended is "Presence or interest"; Google suggests Presence when you only want people physically there; exclusions use Presence | [GOOGLE:HC-1722038] |
| Language | one ad language per campaign, landing page in the same language [RULE] | from September 2026 the campaign language setting is removed for Search and the Search part of PMax; ads match on the ad language | [GOOGLE:HC-1722078] |
| AI Max for Search | off, unless an owner-approved test (`google-pmax`) [RULE] | optimization layer; search term matching and asset optimization are on by default once enabled; Final URL expansion needs text customization | [GOOGLE:HC-15910187] |
| Broad-match keywords | none until conversion-based Smart Bidding is trained on qualified leads (`google-keywords`) [RULE] | broad is the default match type; Google calls Smart Bidding with broad "critical" | [GOOGLE:HC-7478529] |
| Automatically created assets | off; only assets written and approved in the plan run [RULE] | location of the toggle not verified in Google docs | — |
| Conversion goal | the agreed primary action only (`google-tracking-ga4`) | account-default goals apply to all campaigns unless campaign-specific goals are set | [GOOGLE:HC-4677036] [GOOGLE:HC-9143218] |
| Audience segments on Search | none, or Observation only | Observation does not limit reach; Search audiences still need keywords | [GOOGLE:HC-7365594] |
| Seasonality adjustments, data exclusions | none unless a dated reason exists | seasonality only for expected major conversion-rate changes; data exclusions only for tracking problems | [GOOGLE:HC-10369906] [GOOGLE:HC-10370710] |

## 4. Brand suitability and content exclusions (visual inventory)

Applies to Display, Demand Gen, Video and PMax, not to Search on Google. The names of these settings (inventory type, excluded content, excluded content types, placement exclusion lists) are not verified in Google docs; describe the intent and find the setting in the current UI [RULE].

- Choose the most restrictive inventory option that still delivers; exclude sensitive or tragic content, mature and unrated content, and embedded videos and live streams where the option exists [RULE] (not verified in Google docs).
- Keep one account-level placement exclusion list for children's content, games and mobile apps that do not fit business buyers; add sites from the placement report after each review (`google-diagnosis.md` §4) [RULE] (not verified in Google docs).
- Health-related products: personalised ads for Health topics cannot use advertiser-curated audiences (Customer Match, your data / remarketing, Lookalike, audience expansion, custom segments with sensitive assets); predefined Google audiences are allowed [GOOGLE:POL-16701855]. Demand Gen uses advertiser-curated audiences by default and "may be restricted from serving" in sensitive categories [GOOGLE:POL-143465]. Check before building any remarketing plan (`google-remarketing`).

## 5. Access, billing, change control [RULE]

- The business owns the account: the owner's login is an admin; agencies and freelancers get the lowest role that does the job; former contractors are removed. Review the user list at every audit.
- The payer, the business on the invoice and the advertiser named in the account should be the same legal entity; mismatches are a frequent trigger for account reviews (not verified in Google docs).
- Changes are made by named people, one at a time, logged with date and reason in the launch log. The account's change history is the first place to look when results move; filter it by the days just before the change in results.
- Suspension or policy review: read the cited policy, fix the cause, then appeal with documents; the owner files the appeal. A new account without fixing the cause repeats the problem (not verified in Google docs).

## 6. Pre-launch checklist

Mark each ✓ / ✗ / n/a / not assessable. Any ✗ in **Blockers** = no activation [RULE]. Activation itself needs the owner's separate yes with the daily amount [RULE].

**Blockers**
- [ ] Tracking gate from `google-tracking-ga4` is 🟢 (or 🟡 with the owner's written yes and a fix date).
- [ ] One primary conversion in the goal the campaign uses; the rest secondary [GOOGLE:HC-11461796].
- [ ] Auto-apply recommendations: every type off [GOOGLE:HC-10276359] [RULE].
- [ ] Networks: search partners off, Display not added / not prioritised (§3) [GOOGLE:HC-9510373] [GOOGLE:HC-7193800].
- [ ] Location option Presence; locations and exclusions as planned [GOOGLE:HC-1722038].
- [ ] Ads, assets and landing page in the market language; landing page opens on mobile, form submits, test lead reaches the CRM with its click ID.
- [ ] No disapproved or limited ads or assets; no health or condition claims that breach healthcare or unreliable-claims policy [GOOGLE:POL-176031] [GOOGLE:POL-15936857].
- [ ] Budget and bid caps as approved in the plan; spend limit known to the owner.
- [ ] Everything built paused; nothing outside the approved plan (no extra assets, audiences, keywords) [RULE].

**Should pass**
- [ ] AI Max off; no broad match; automatically created assets off (§3) [RULE].
- [ ] Negative lists attached at the planned level (`google-keywords`) [GOOGLE:HC-2453983].
- [ ] Brand and non-brand in separate campaigns (`google-campaign-builder`) [RULE].
- [ ] At least 2 sitelinks (4 recommended), callouts and structured snippets from the plan [GOOGLE:HC-2375416] [GOOGLE:HC-12073962].
- [ ] Visual campaigns only: content exclusions and placement exclusion list (§4); view-through conversions column added to the saved report view [RULE].
- [ ] Columns saved for control days: impressions, clicks, CTR, avg. CPC, cost, conversions, cost per conversion, search impression share and lost to budget / rank [RULE].
- [ ] Control-day dates written into the launch log (`google-post-launch.md`) [RULE].
- [ ] User list and billing entity checked (§5).
