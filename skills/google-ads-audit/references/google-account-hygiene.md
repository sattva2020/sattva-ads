# Account hygiene and pre-launch checklist

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in [google-source-map.md](google-source-map.md)). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Menu names change often: describe the setting, then find it in the current UI. The skill never changes a setting itself; it lists what a person with access should set, and the owner approves.

## 1. Why hygiene comes first [RULE]

A new or inherited account carries defaults and suggestions that widen reach and spend. Many are reasonable for Google's average advertiser and wrong for a high-ticket B2B lead account with few, slow conversions. Neutralise them before the first activation and re-check them at every audit; an audit that finds results moving after a setting changed by someone else starts here.

## 2. Recommendations, auto-apply, scores

| Item | Google's definition | Our rule |
|---|---|---|
| Auto-apply recommendations | optional feature to apply selected recommendation types automatically; it will not raise the budget; set at account level only; turn types on or off on the Recommendations page (auto-apply, manage subscribed items); the History tab lists what ran, and Change history shows who switched a type on [GOOGLE:HC-10279006] [GOOGLE:HC-10276359] | all types **off**; every recommendation is read, then applied by hand only with the owner's yes, one at a time [RULE] |
| Optimization score | an estimate (0–100%) of how well the account is set up to perform, calculated in real time from statistics, settings, status, the impact of available recommendations and recent recommendation history; shown for active Search, Display, Video action, App, PMax, Demand Gen and Shopping campaigns; dismissing recommendations also raises it ("apply or dismiss all" reaches 100%) [GOOGLE:HC-9061546] | **not a goal and not a KPI**: a setup estimate, not a performance measure, and it can be raised without any account improvement. Never apply or dismiss recommendations to move the score; never report it to the owner as a result [RULE] |
| Ad Strength | feedback on the diversity of RSA assets; "isn't used to calculate Ad Rank, Quality Score, or auction wins" and does not decide serving eligibility; Google reports more conversions on average at higher strength and recommends 2 RSAs with Good/Excellent per ad group; reaching Good or better also takes at least 6 sitelinks and opting in to dynamic sitelinks, so a "low" strength can be the result of a deliberate choice [GOOGLE:HC-9921843] | **not a goal**: a qualifying headline ("for clinics, from $5k") that lowers strength but filters out consumers stays. Use Ad Strength only to spot missing assets [RULE] |
| Quality Score | 1–10 keyword diagnostic from expected CTR, ad relevance and landing page experience vs other advertisers over 90 days; "not an input in the ad auction"; not a KPI to optimise or aggregate [GOOGLE:HC-6167118] | read the three components on the highest-spend keywords to find a mismatch; never trade lead quality for a higher score [RULE] |
| Bulk "apply all" | — | never; a bulk apply of many recommendations is the most common cause of "it worked, then it broke" and cannot be read afterwards [RULE] |

Recommendations that usually raise spend or widen reach in a B2B lead account and need a specific reason before applying: raise budget, add broad match or new keywords, switch bid strategy, raise or remove target CPA, optimized targeting, audience expansion, AI Max, new devices or screens [RULE]. Ask for each, whoever suggests it (Google, a representative, a contractor, an article): who gains if this is applied, does it bring the account closer to qualified leads, and what evidence from this account supports it [RULE].

**Auto-apply types that widen reach or spend** (the list changes; open the auto-apply page and read the current one): "Expand your reach with Google search partners", "Use Display expansion", "Add broad match keywords", "Use targeting expansion", and switching the bid strategy to Maximize clicks [GOOGLE:HC-10279006] [GOOGLE:HC-10276359]. Each one overrides a setting in §3, so a subscribed type explains a "leaky" campaign setting. Audit A1 names the subscribed types and compares them with C1 and C4. "Add responsive search ads" was removed from the auto-apply page on 2026-01-26 and must not appear in a current finding [GOOGLE:HC-10279006].

Google representatives: treat any call or email suggesting changes as a recommendation like the above. Never give a spoken "yes, go ahead"; reply that the owner will review it in writing [RULE].

## 3. Campaign settings that leak spend

| Setting | Our default for Search lead campaigns | Google's position | Tags |
|---|---|---|---|
| Google search partners | off until Search on Google alone is profitable; then a separate, measured test; untick when building [RULE] | **included by default** when a Search Network campaign is created; on Manual CPC, partner traffic can be priced by Smart Pricing or Smart Bidding, so single clicks can cost more than the max CPC; account-level placement exclusions apply to partners; partner placement reporting is full since August 2025; Parked Domains were removed from the network on 2026-02-10. In the API the checkbox is `target_search_network` ([google-live-data.md](google-live-data.md) §3) | [GOOGLE:HC-1722047] [GOOGLE:HC-16286960] [GOOGLE:HC-9510373] |
| Display Network / Display Expansion | off / not added [RULE] | from October 2026 Display Expansion becomes channel prioritization (High/Low tiers, optional daily cap per channel); from February 2027 Search campaigns with Display Expansion switch automatically; to keep the old setup set Display Network to Low priority with 50% allocation. Priority can be set as an account-level default and overridden per campaign, so check both levels in the account (rollout is gradual) | [GOOGLE:HC-7193800] |
| Location option | "Presence" for B2B equipment sold where the buyer's business is [RULE] | default and recommended is "Presence or interest"; Google suggests Presence when you only want people physically there; exclusions use Presence | [GOOGLE:HC-1722038] |
| Language | one ad language per campaign, landing page in the same language [RULE] | from September 2026 the campaign language setting is removed for Search and the Search part of PMax; ads match on the ad language | [GOOGLE:HC-1722078] |
| AI Max for Search | off, unless an owner-approved test (`google-pmax`); untick when building and check it on every Search campaign, including old ones [RULE] | optimization layer; search term matching and asset optimization are on by default once enabled; Final URL expansion needs text customization; from September 2026 campaigns that had text customization (the former automatically created assets) are moved to AI Max automatically, so an inherited campaign can already run it; check in the account whether new campaigns are created with AI Max on | [GOOGLE:HC-15910187] [GOOGLE:HC-15909989] [GOOGLE:HC-16738708] |
| Broad-match keywords | none until conversion-based Smart Bidding is trained on qualified leads (`google-keywords`) [RULE] | broad is the default match type; Google calls Smart Bidding with broad "critical" | [GOOGLE:HC-7478529] |
| Text customization (former automatically created assets) | off; only assets written and approved in the plan run [RULE] | now part of AI Max, switched in the campaign's Asset optimization panel | [GOOGLE:HC-16738708] |
| Account-level automated assets | off: dynamic sitelinks, callouts, structured snippets, images, business info; for health-adjacent offers dynamic callouts and snippets can take wording from the landing page, which is a claims risk [RULE] | a separate account setting, not tied to AI Max: Assets → Account level automated assets → Advanced settings | [GOOGLE:HC-7175034] |
| Conversion goal | the agreed primary action only (`google-tracking-ga4`) | account-default goals apply to all campaigns unless campaign-specific goals are set | [GOOGLE:HC-4677036] [GOOGLE:HC-9143218] |
| Audience segments on Search | none, or Observation only | Observation does not limit reach; Search audiences still need keywords | [GOOGLE:HC-7365594] |
| Seasonality adjustments, data exclusions | none unless a dated reason exists | seasonality only for expected major conversion-rate changes; data exclusions only for tracking problems | [GOOGLE:HC-10369906] [GOOGLE:HC-10370710] |

## 4. Brand suitability and content exclusions (visual inventory)

Applies to Display, Demand Gen, Video and PMax. Account-level placement exclusions also apply to Search Partner Network traffic; they do not change Search on Google itself [GOOGLE:HC-7331110]. The settings sit at account level (Tools → Content suitability) and are named: Inventory types (Maximum / Moderate / Limited), Sensitive content exclusions, Digital content labels, Content type exclusions, Content keywords, Placements, Content themes [GOOGLE:HC-12764663]. In Demand Gen content suitability works at account level only [GOOGLE:HC-12764663].

- Choose the most restrictive inventory type that still delivers (Limited before Moderate); exclude sensitive and tragic content, mature and unlabeled content, live streams and embedded videos where the option exists [GOOGLE:HC-12764663] [RULE].
- Children's content and games: exclude by content theme ("Content Suitable for Families", games themes) and apps by app category and device [GOOGLE:HC-12764663] [GOOGLE:HC-2454012]. Placements go into the "Excluded placements" field of Content suitability (up to 65,000); a new exclusion takes about 12 hours to apply [GOOGLE:HC-7331110]. Single exclusions at account level apply to the whole account, PMax included, and since March 2024 also to search partners; up to 65,000 per account [GOOGLE:HC-7331110]. Placement exclusion lists: a client account can hold up to 20 lists (shared library) and apply them to chosen campaigns; a manager (MCC) account up to 3 lists of 250,000 exclusions each, applied to chosen accounts [GOOGLE:HC-9162992] [GOOGLE:HC-7331110]. Default: exclude a junk placement from the campaign where it showed; put only clear spam sites and irrelevant apps into the account-level list [RULE]. Add sites from the placement report after each review (`google-diagnosis.md` §4) [RULE].
- Content keywords: exclusions up to 1,000, exact match only [GOOGLE:HC-12764663]. For a wellness-adjacent brand decide on purpose whether to exclude the "Health (sensitive)" theme on YouTube and Display [RULE].
- Health-related products: personalised ads for Health topics cannot use advertiser-curated audiences (Customer Match, your data / remarketing, Lookalike, audience expansion, custom segments with sensitive assets); predefined Google audiences are allowed [GOOGLE:POL-16701855]. Demand Gen uses advertiser-curated audiences by default and "may be restricted from serving" in sensitive categories [GOOGLE:POL-143465]. Check before building any remarketing plan (`google-remarketing`).
- Display is being moved into Demand Gen: content exclusions set at campaign level must be copied to account level before the migration, because Demand Gen reads only the account level [GOOGLE:HC-17051545]. Demand Gen has no Manual CPC (Target CPC replaces it) and migrated ads are re-reviewed [GOOGLE:HC-17051545].

## 5. Access, billing, change control [RULE]

- The business owns the account: the owner's login is an admin; agencies and freelancers get the lowest role that does the job (Standard for a contractor, Read-only for an auditor); former contractors are removed. Roles are Email-only, Billing, Read-only, Standard, Admin; keep at least 2 admins, otherwise access to tags and settings can be lost with one person [GOOGLE:HC-9978556]. Review the user list at every audit.
- An agency or freelancer manager account is linked to the client account by the client's customer ID (a link request the client accepts), not by inviting a personal email; linking gives management access, it does not transfer ownership; record in the profile who owns the account (not verified in Google docs).
- The payer, the business on the invoice and the advertiser named in the account should be the same legal entity; mismatches are a frequent trigger for account reviews (not verified in Google docs).
- Changes are made by named people, one at a time, logged with date and reason in the launch log. The account's change history (kept 2 years; column "User" names the person, "Google Ads system" or "Google Ads API") is the first place to look when results move; filter it by the days just before the change in results [GOOGLE:HC-19888].
- Suspension or policy review: read the cited policy, fix the cause, then appeal; the owner files the appeal. Opening a new account to get around a suspension is circumventing systems and is itself a violation; linked accounts can be suspended too [GOOGLE:POL-15938075] [GOOGLE:HC-9841640]. Steps, limits and strikes: `google-diagnosis.md` §3.

## 6. Pre-launch checklist

Mark each ✓ / ✗ / n/a / not assessable. Any ✗ in **Blockers** = no activation [RULE]. Activation itself needs the owner's separate yes with the daily amount [RULE].

**Blockers**
- [ ] Tracking gate from `google-tracking-ga4` is 🟢 (or 🟡 with the owner's written yes and a fix date).
- [ ] One primary conversion in the goal the campaign uses; the rest secondary [GOOGLE:HC-11461796].
- [ ] Auto-apply recommendations: every type off [GOOGLE:HC-10276359] [RULE].
- [ ] Networks: search partners unticked (they are on by default), Display not added / not prioritised, channel priority checked at account and campaign level (§3) [GOOGLE:HC-1722047] [GOOGLE:HC-9510373] [GOOGLE:HC-7193800].
- [ ] Location option Presence; locations and exclusions as planned [GOOGLE:HC-1722038].
- [ ] Ads, assets and landing page in the market language; landing page opens on mobile, form submits, test lead reaches the CRM with its click ID.
- [ ] No disapproved ads or assets; every "Eligible (limited)" status is explained (an expected Healthcare label is not an error; a wrong one is appealed in Policy manager); no health or condition claims that breach healthcare or unreliable-claims policy [GOOGLE:POL-9338593] [GOOGLE:POL-176031] [GOOGLE:POL-15936857].
- [ ] Budget and bid caps as approved in the plan; spend limit known to the owner.
- [ ] Everything built paused; nothing outside the approved plan (no extra assets, audiences, keywords) [RULE].

**Should pass**
- [ ] AI Max off; no broad match; text customization and account-level automated assets off (§3) [RULE].
- [ ] Negative lists attached at the planned level (`google-keywords`) [GOOGLE:HC-2453983].
- [ ] Brand and non-brand in separate campaigns (`google-campaign-builder`) [RULE].
- [ ] At least 2 sitelinks (4 recommended), callouts and structured snippets from the plan [GOOGLE:HC-2375416] [GOOGLE:HC-12073962].
- [ ] Visual campaigns only: content suitability settings and excluded placements (§4); view-through conversions column added to the saved report view [RULE].
- [ ] Columns saved for control days: impressions, clicks, CTR, avg. CPC, cost, conversions, cost per conversion, search impression share and lost to budget / rank, the "Conversion goals" column (which goal the campaign bids on) [RULE]. Custom columns worth adding: average daily spend over the last 7 days; lead → sale (won deals / leads) when sales are imported. One saved column set per campaign type (Search, PMax, Demand Gen, video) and level [RULE].
- [ ] Control-day dates written into the launch log (`google-post-launch.md`) [RULE].
- [ ] User list and billing entity checked (§5).
