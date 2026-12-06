# What users say → which workflow

| User says | Workflow | First thing to ask or do |
|---|---|---|
| "Audit our Meta ad account" | A. Audit | Ads Manager export (campaign / ad set / ad, columns in SKILL.md), 7-day windows, sales or lead records, account currency |
| "Here's a screenshot of one campaign — is it any good?" | A. Audit (one campaign) | Launch date, offer price, sales or leads recorded for the same dates |
| "Our CPM is €48, is that bad?" | A. Audit (one metric) | Convert to a USD equivalent; look at results and profit before judging — `references/METRICS-THRESHOLDS.md` §2 |
| "Meta shows fewer leads than our CRM" | A. Audit → tracking | Meta vs CRM per window and attribution setting; under 60% lost signal, over 110% double counting — `references/SETUP-TRACKING.md` §6 |
| "Leads are cheap but sales says they're useless" | A. Audit → lead quality | CRM status per lead by ad set; cost per qualified lead vs the profile target — `references/METRICS-THRESHOLDS.md` §4 |
| "Only one of six ads gets any spend" | A. Audit → testing | Normal; check for near-duplicate ads — `references/TESTING-SCALING.md` §4, `references/AUDIENCES-CREATIVE.md` §6 |
| "Can we scale the German ad set?" | A. Audit → scaling | Last two 7-day windows: results, cost per qualified lead, frequency — `references/TESTING-SCALING.md` §4–5 |
| "We want more quote requests from studios" | B. Choose | Does the quote page already convert? Budget? — `references/CAMPAIGN-ENGINES.md` §1, §5 |
| "We have a €29 accessory, what campaign?" | B. Choose | Does it sell to cold visitors? Warm conversion rate? — `references/CAMPAIGN-ENGINES.md` §6 |
| "Boost our Reels or run lead ads?" | B. Choose | What each is for; separate campaigns — `references/CAMPAIGN-ENGINES.md` §1 |
| "We want more people to watch our product videos" | B. Choose | Hosted on our own tracked site? Clear next step? — `references/CAMPAIGN-ENGINES.md` §4 |
| "Show ads to people who visited but never asked for a quote" | B. Choose → retargeting | Audience size ≥ 500–1,000? Window? — `references/CAMPAIGN-ENGINES.md` §7 |
| "No leads for three days — turn it off?" | C. Bad day | Days live, daily + 7-day data, CRM, recent edits — `references/CHECKLISTS.md` §4 |
| "Cost per lead went up this week" | C. Bad day | Two or three 7-day windows with CPM, CTR, frequency — `references/TESTING-SCALING.md` §5 |
| "Launched yesterday, nothing yet" | C. Bad day (< 72 h) | Change nothing; set the day-3 review; retargeting → frequency only |
| "Check the campaign before we publish" | D. Launch | Screenshots of campaign / ad set / ad settings — `references/CHECKLISTS.md` §1 |
| "Is this ad text allowed?" | D. Launch → policy | Text + site claim risk from the profile — `references/AUDIENCES-CREATIVE.md` §7 |
| "Set up our Google Ads" | Other skill | Hand over to `google-ads-audit` / the `google-*` skills |
| "Write ten new hooks" | Other skill | `meta-creative`; from here offer only the creative rules in `references/AUDIENCES-CREATIVE.md` §6 as a brief |
| "Fix our product page" | Out of scope (site/offer side) | Report the site-side findings with their benchmarks; do not redesign the page |

## Template for asking for missing data

```
To audit this I need:
1. Ads Manager export for <dates> at ad set and ad level with: spend, results, cost per result,
   CPM, CPC (link), CTR (all), CTR (link), frequency, landing page views, purchases/ROAS or leads,
   attribution setting.
2. Your own sales or lead records for the same dates (shop, checkout or CRM), split into 7-day
   windows; for leads, the CRM status of each lead (qualified / unqualified / won) and its ad source.
3. Launch date of each ad set, offer price, account currency.
Until then these checks are "not assessable": <list>.
```
