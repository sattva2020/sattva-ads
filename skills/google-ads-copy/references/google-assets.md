# Assets: sitelinks, callouts, structured snippets, what to leave off

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks.

## 1. How assets serve (Google)

- Assets show only when they are predicted to improve performance and Ad Rank allows; adding them does not guarantee display [GOOGLE:HC-12073962].
- Google's asset guide recommends using as many asset types as possible [GOOGLE:HC-12073962]. This skill uses fewer on purpose (§3): for B2B lead quality, an asset that lets a person act without visiting the site is a risk, not a bonus [RULE].

## 2. Core set for B2B lead generation [RULE]

Sitelinks + callouts + structured snippets in every Search campaign; image assets when real photos exist; business name and logo optional.

| Asset | Google spec | This skill |
|---|---|---|
| Sitelinks | at least 2 to show; at least 4 active recommended, 6+ with descriptions for high-volume campaigns; up to 6 shown on desktop, up to 8 on mobile (carousel); up to 20 per level; video and Demand Gen show up to 4 [GOOGLE:HC-2375416] [GOOGLE:HC-12073962] | 4–6, each with both description lines, each to a real page that answers a buying question: models / specs, case studies, financing or leasing (only if offered), certifications, service and warranty, demo request. Not "About us" or "Contact". Text ≤ 25 characters (12 if double-width) [GOOGLE:HC-2375416]; description length: no limit found in the pages checked, follow the UI counter. Rules [GOOGLE:POL-1054210]: no repeated link text, URL on the final URL's domain, no attention symbols (►, "!"); similar texts do not show together. Keep 6–8 for lead generation |
| Callouts | up to 10 can show, 25 characters each [GOOGLE:HC-6079510] | 6–10 concrete, checkable facts: warranty term, installation included, staff training, service country, delivery time, certification held. No calls to action, no "high quality", "individual approach" |
| Structured snippets | at least 3 values; aim for 4+ per header; up to 2 headers on desktop, 1 on mobile [GOOGLE:HC-6280012] | 1–2 headers (e.g. Models, Types) with 4+ real values each; header names come from Google's fixed list (Models, Types, Service catalog …) [GOOGLE:HC-6280012] |
| Images | at least 4 unique images, square and landscape [GOOGLE:HC-12073962] | real product photos only; rules in [google-image-creatives](google-image-creatives.md) §3 |
| Business name, logo | Search: set at account level (one name, one logo) and at campaign level; PMax: campaign level only (1 business name, up to 5 logos), at account level PMax uses only automated (dynamic) assets. Advertiser assets win over automated ones and campaign level over account level; if a campaign logo is disapproved, an approved account logo may show [GOOGLE:HC-12497613] [GOOGLE:HC-16049135] | optional; brand exactly as on the site; one product line → set once at account level; several lines with different names → campaign level, copied between campaigns |

- Asset level: account level when every campaign shares the same pages; ad group level when a sitelink belongs to one product. Sitelinks: account, campaign, ad group (asset group in PMax) levels; assets within one branch can show together. Callouts and structured snippets: an asset at a lower level blocks the higher-level ones, so a callout set on an ad group switches off the account callouts for that group [GOOGLE:HC-6079510] [GOOGLE:HC-6280012].
- Every asset is copy: same language as the ad, same policy check, no health words in sitelink text, descriptions or URLs [RULE].

## 3. Asset types to leave off or gate [RULE]

| Asset | Default | Why / condition to turn on |
|---|---|---|
| Lead form | off | form inside Google: minimal friction brings low-intent leads; leads are kept 60 days, manual CSV download covers only 30 days; not available in sensitive verticals, and Demand Gen and migrated Display campaigns do not support it [GOOGLE:HC-9423234] [GOOGLE:HC-17051545]. On only by owner decision, with the webhook into the CRM [GOOGLE:HC-16729613] and qualification by sales |
| Call | off | the call skips the site, the form's qualifying fields and the click ID path to the CRM. On only by owner decision with call tracking set up in `google-tracking-ga4` (calls from ads count "One" by default [GOOGLE:HC-3438531]) |
| Message | off | same reasons as call |
| Location | off | only with a showroom or demo centre buyers actually visit; also switch off automated location assets at account level (§4), or "Location off" does not hold |
| Price | owner decision | "price on request" businesses: off; a "from {price}" line belongs in headline 2 as a filter instead |
| Promotion | off | only a real, dated offer with an end date; never a permanent discount — it reprices a premium product; automated promotions (taken from the site) must be off at account level too (§4) |
| App | off | no app |

## 4. Automatically created assets and generated text [RULE]

- Account-level automated assets: dynamic sitelinks, dynamic callouts, dynamic structured snippets, dynamic image assets, dynamic business information (name and logo), automated location assets, automated promotions (deals and offers taken from the website) and site visits. Google advises keeping them on [GOOGLE:HC-7175034] [GOOGLE:HC-6058574] [GOOGLE:HC-6098371]; this skill turns off every generated text, image, promotion and location asset [RULE].
- Path (check in the current UI): Assets → Associations → ⋮ → Account level automated assets → ⋮ → Advanced settings → switch off each type and give a reason [GOOGLE:HC-7175034]. This is separate from the AI Max switches.
- Reasons: dynamic callouts and snippets take phrases from the landing page, a direct route for health claims into the ad; automated promotions and location can show a discount or address the owner never approved; generated lines can link to off-target pages and break the qualifying message.
- AI Max text customization and Final URL expansion are separate switches inside AI Max [GOOGLE:HC-15910187] → [google-rsa](google-rsa.md) §7.
- Recommendations that add or change assets: review by hand, auto-apply off [GOOGLE:HC-10279006].
- Ad Strength rewards 6+ sitelinks, dynamic ones included [GOOGLE:HC-9921843]; with them off, keep 6 own sitelinks if possible, else accept a lower rating ([google-rsa](google-rsa.md) §6).
- Monthly: open the asset report, look for assets you did not create; pause them and note the date (never delete) — `google-ads-audit` checks this too.

## 5. Asset checklist

- [ ] 4–6 sitelinks with both descriptions, each URL live, in the ad language, no health claims on the page
- [ ] 6–10 callouts, every one checkable
- [ ] 1–2 structured snippet headers, 4+ values each
- [ ] Lead form, call, message, location, price, promotion, app: off, or the owner decision (D<n>) recorded
- [ ] Account-level automated assets (incl. promotions and location) and generated text off; what was found in the UI recorded with date
- [ ] Policy check passed; owner approval recorded

## 6. Reading asset results [RULE]

- Judge an asset (headline, image, sitelink, video) only after it has about 200–300 clicks of its own, or the ad group has about 50 clicks per asset compared (`google-ads-audit`, `google-post-launch.md` §2). Before that, replace only assets that are disapproved or plainly wrong.
- An asset with near-zero CTR next to siblings that get clicks → replace it; keep the qualifying ones whose low CTR is the point (they filter consumers) if qualified leads hold.
- Visual (Demand Gen, Display) CTR around 0.5 % is normal; never compare it with Search CTR.
- Replace one or two assets per review (minor change), never the whole set at once; log each replacement with its date.
