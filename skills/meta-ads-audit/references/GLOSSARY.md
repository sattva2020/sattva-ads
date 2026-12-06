# Glossary

Terms as this skill uses them. Tags: `[META:…]` / `[ANALOG:…]` → `SOURCE-MAP.md`; `[RULE]` = plugin's own working definition.

## Account and tracking

| Term | Meaning here | Source |
|---|---|---|
| Business Portfolio (ex-Business Manager) | The container that owns pages, ad accounts, datasets and payment methods; the old and new names mean the same thing | [RULE] |
| Dataset / pixel | Browser tracking code for a site; the "Pixels" area of Business settings is now "Datasets" | [META:HC-511197658391698] |
| Data source category | Classification of a dataset that can impose core setup, a mid/lower-funnel event restriction or full restriction | [META:HC-511197658391698] |
| CAPI | Conversions API: events sent from a server, which still arrive when the browser blocks the pixel | [META:DEV-capi-dedup] |
| Dedup | Matching a browser and a server copy of one event: pixel `eventID` = CAPI `event_id`, same event name, within 48 h | [META:DEV-capi-dedup] |
| EMQ | Event match quality, 0–10, scored for CAPI website events over the last 48 h; Meta sets no target | [META:HC-765081237991954] |
| Test Events | Events Manager tool for firing an event by hand and reading what arrived, parameters included | [RULE] |
| Backend / source of truth | The shop, CRM or ESP numbers; Meta-reported results are a model on top of them | [RULE] |
| Meta/backend ratio | Meta-reported ÷ backend conversions for the same event and dates; 60–110% counts as normal | [ANALOG:ryze-audit] |
| Attribution setting | The window Meta credits a conversion to. Default: 7-day click + 1-day view, plus 1-day engage-through on the standard model; click-through counts link clicks only; set per ad set | [META:HC-460276478298895] |

## Campaign structure and delivery

| Term | Meaning here | Source |
|---|---|---|
| Campaign type (engine) | One of the plugin's campaign set-ups: engagement, IG followers, traffic, leads, low-ticket sales, retargeting — each described in `CAMPAIGN-ENGINES.md` | [RULE] |
| Advantage+ campaign budget / ad set budget | Meta's current names for budget at campaign level (ex-CBO) vs per ad set (ex-ABO). Ad set budget sharing can move up to 20% of daily budget between ad sets (daily budgets, no campaign budget only) | [META:HC-1388266028979935] |
| Advantage+ campaign | Sales / App / Leads campaign with all three levers on: campaign budget, Advantage+ audience (or location only), no placement exclusions | [META:HC-906206294602874] |
| Testing campaign | Ad set budget, one idea (category) per ad set, about six ads each, fixed daily budget per ad set (default ≈ USD 30 for sales) | [RULE] |
| Scaling campaign | Campaign budget, broad audience, holding only proven ads re-used by Post ID | [RULE] |
| Learning phase | Ends after about 50 results, normally within a week of the last significant edit. "Learning limited" = 50 that week is unlikely; not a penalty, but spend is less efficient | [META:HC-112167992830700] [META:HC-269269737396981] |
| Learning reset | Back into learning after a significant edit: targeting, creative, optimisation event, bid strategy, new ads, a large budget change, a pause of 7 days or more | [META:HC-316478108955072] |
| Breakdown effect | A segment's average CPA misleads because the system optimises marginal cost | [META:HC-770303663944673] |
| Creative limited / Creative fatigue | Delivery statuses: cost per result above your past ads, under 2× / at 2× or more | [META:HC-1346816142327858] |

## Testing verdicts

| Term | Meaning here | Source |
|---|---|---|
| Winner | Ad that Meta keeps spending on with steady volume for one to three weeks, at an acceptable cost per result | [RULE] |
| Tested and failed | Ad that has spent at least the current average cost per result and has no result | [RULE] |
| Reserve ad | Ad with little or no spend, left on because delivery may shift to it later | [RULE] |
| Dying ad set | CPM up, CTR down and ROAS clearly under 1 over two or three consecutive 7-day windows | [RULE] |
| Offer fatigue | The market has seen the offer for a long time; CTR is low for reasons other than the creative | [RULE] |

## Audiences and creative

| Term | Meaning here | Source |
|---|---|---|
| Broad / Advantage+ audience | Location (plus required controls) only; Meta finds people from the creative and dataset signal | [RULE] |
| Detailed targeting (interests) | A starting hint for cold traffic: one to five related interests per ad set | [RULE] |
| Suggestion vs control | Advantage+ suggestions (age, gender, detailed targeting, custom-audience inclusions) may be exceeded; controls (locations, minimum age, exclusions, languages, "Further limit your audience") are hard limits | [META:HC-938372127764391] |
| Custom (warm) audience | People who interacted with tracked assets, or an uploaded list | [RULE] |
| Retention window | How far back a custom audience reaches: website 180 days via API/prefill; IG/FB engagement 365 days in Ads Manager, 730 days via API | [META:DEV-website-ca] [META:DEV-engagement-ca] |
| Andromeda | Meta's ad retrieval system (announced Dec 2024), paired with GEM ranking (2025); the creative carries more of the targeting | [META:ENG-andromeda-2024] [META:MB-creative-diversification] |
| Category | The persona, problem, desire, situation or offer an ad names so delivery can find matching people; one per ad set | [RULE] |
| Creative diversification | Same category, different formats, visuals, people and settings | [META:MB-creative-diversification] |
| Similarity grouping | Meta treats ads with shared visual/thematic features as variations of one creative, so near-identical ads compete account-wide | [META:MB-creative-diversification] |
| Core format mix | Default spread per test: phone-shot video, produced video, casual photo, produced graphic or person shot, product mock-up, bold plain-text image, plus wildcards | [RULE] |
| Flexible format / variations | Up to 10 creative assets inside one ad | [META:HC-2720085414702598] |
| Copy levers | Desire (what they want), justification (why it is reasonable), belief (why it will work for them) | [RULE] |

## Metrics

| Term | Meaning here | Source |
|---|---|---|
| CTR (all) | Any click ÷ impressions — does the ad stop the scroll | [RULE] |
| Link CTR | Link clicks ÷ impressions; healthy at ≥ 50% of CTR (all) | [RULE] |
| CPM / CPC | Cost per 1,000 impressions / cost per link click | [RULE] |
| Frequency | Average views per person; read at campaign level over the last 30 days | [RULE] |
| LPV | Landing page view: the page finished loading after the click | [RULE] |
| ROAS | Attributed revenue ÷ spend; above 1 = more revenue than spend | [RULE] |
| CPL / CPA | Cost per lead / per acquisition (result) | [RULE] |
| Qualified-lead rate / CPQL | CRM-qualified leads ÷ leads; cost per qualified lead = CPL ÷ that rate | [ANALOG:coreyhaines] |
| AOV / LTV | Average order value / customer lifetime value | [RULE] |
| Low-ticket offer / upsell / order bump | Entry product / one-time offer after checkout / add-on inside checkout | [RULE] |
| USD-equivalent | Plugin thresholds are written in USD; convert the account currency (e.g. EUR) and state the rate | [RULE] |
| Score / evidence coverage | Severity-weighted 0–100 score; coverage = assessed ÷ applicable checks; "not assessable" is not a fail | [ANALOG:claude-ads] |
