# Assets: sitelinks, callouts, structured snippets, what to leave off

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks.

## 1. How assets serve (Google)

- Assets show only when they are predicted to improve performance and Ad Rank allows; adding them does not guarantee display [GOOGLE:HC-12073962].
- Google's asset guide recommends using as many asset types as possible [GOOGLE:HC-12073962]. This skill uses fewer on purpose (§3): for B2B lead quality, an asset that lets a person act without visiting the site is a risk, not a bonus [RULE].

## 2. Core set for B2B lead generation [RULE]

Sitelinks + callouts + structured snippets in every Search campaign; image assets when real photos exist; business name and logo optional.

| Asset | Google spec | This skill |
|---|---|---|
| Sitelinks | at least 2 to show; at least 4 active recommended, 6+ with descriptions for high-volume campaigns; up to 6 shown [GOOGLE:HC-2375416] [GOOGLE:HC-12073962] | 4–6, each with both description lines, each to a real page that answers a buying question: models / specs, case studies, financing or leasing (only if offered), certifications, service and warranty, demo request. Not "About us" or "Contact". Text ≤ 25 and descriptions ≤ 35 characters (not verified in Google docs — follow the UI counter) |
| Callouts | up to 10 can show, 25 characters each [GOOGLE:HC-6079510] | 6–10 concrete, checkable facts: warranty term, installation included, staff training, service country, delivery time, certification held. No calls to action, no "high quality", "individual approach" |
| Structured snippets | at least 3 values; aim for 4+ per header; up to 2 headers on desktop, 1 on mobile [GOOGLE:HC-6280012] | 1–2 headers (e.g. Models, Types) with 4+ real values each; header names come from Google's fixed list (not verified in Google docs) |
| Images | at least 4 unique images, square and landscape [GOOGLE:HC-12073962] | real product photos only; rules in [google-image-creatives](google-image-creatives.md) §3 |
| Business name, logo | — | optional; brand exactly as on the site |

- Asset level: account level when every campaign shares the same pages; ad group level when a sitelink belongs to one product. (Available levels: not verified in Google docs — use what the UI offers.)
- Every asset is copy: same language as the ad, same policy check, no health words in sitelink text, descriptions or URLs [RULE].

## 3. Asset types to leave off or gate [RULE]

| Asset | Default | Why / condition to turn on |
|---|---|---|
| Lead form | off | form inside Google: minimal friction brings low-intent leads; leads are kept 60 days, manual CSV download covers only 30 days [GOOGLE:HC-9423234]. On only by owner decision, with the webhook into the CRM [GOOGLE:HC-16729613] and qualification by sales |
| Call | off | the call skips the site, the form's qualifying fields and the click ID path to the CRM. On only by owner decision with call tracking set up in `google-tracking-ga4` (calls from ads count "One" by default [GOOGLE:HC-3438531]) |
| Message | off | same reasons as call |
| Location | off | only with a showroom or demo centre buyers actually visit |
| Price | owner decision | "price on request" businesses: off; a "from {price}" line belongs in headline 2 as a filter instead |
| Promotion | off | only a real, dated offer with an end date; never a permanent discount — it reprices a premium product |
| App | off | no app |

## 4. Automatically created assets and generated text [RULE]

- Google can generate assets from the site and the ads (for example sitelinks, callouts, snippets, images, headlines). Where the switches sit in the UI and which are on by default: not verified in Google docs — read the account-level asset settings in the current UI and record what you found.
- Turn off every generated text and image asset; keep only assets the owner approved. Reasons: generated lines can lift health claims from site pages into the ad, link to off-target pages, and break the qualifying message.
- AI Max text customization and Final URL expansion are separate switches inside AI Max [GOOGLE:HC-15910187] → [google-rsa](google-rsa.md) §7.
- Recommendations that add or change assets: review by hand, auto-apply off [GOOGLE:HC-10279006].
- Monthly: open the asset report, look for assets you did not create; pause them and note the date (never delete) — `google-ads-audit` checks this too.

## 5. Asset checklist

- [ ] 4–6 sitelinks with both descriptions, each URL live, in the ad language, no health claims on the page
- [ ] 6–10 callouts, every one checkable
- [ ] 1–2 structured snippet headers, 4+ values each
- [ ] Lead form, call, message, location, price, promotion, app: off, or the owner decision (D<n>) recorded
- [ ] Generated assets and generated text off; what was found in the UI recorded with date
- [ ] Policy check passed; owner approval recorded
