# Launch order, evaluation, audience life cycle, troubleshooting

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Launch order

| Step | What | Done when |
|---|---|---|
| 0 | Remarketing gate (`google-remarketing-gate.md`) | 🟢, or the owner's recorded decision on 🟡 |
| 1 | Tracking gate in `google-tracking-ga4`: primary conversion = CRM-qualified lead | 🟢 |
| 2 | Network label on clicks + base lists (`google-audiences.md` §2–4) | lists collecting; sizes visible |
| 3 | Search Observation (S1) on existing Search campaigns | lists attached |
| 4 | Visual: Display channel | Search lists ≥ threshold |
| 5 | Demand Gen Discover | 2–4 weeks after step 4 shows results |
| 6 | YouTube In-Stream, then In-Feed | video uploaded Unlisted; In-Feed after In-Stream delivers |
| 7 | Gmail 2-week test | decision date set |
| 8 | Search Targeting waves P2/P3, Shorts, Customer Match Targeting if eligible | prerequisites in each file |

Every step is built paused; the account owner approves each activation and each budget [RULE]. One launch = one product × one market [RULE]. Never delete campaigns, ads, lists or conversions — pause them [RULE].

## 2. Evaluation

- **Two columns** for visual and video: Conversions (after a click) and View-through conversions (saw the ad, didn't click, converted later); add the view-through column to the report [RULE]. Google's default windows: click-through 30 days, engaged-view 3 days, view-through 1 day [GOOGLE:HC-3123169]. Changing a window is an owner decision.
- **Money metric:** cost per qualified lead and **cost per customer** from the CRM. CTR, CPC and cost per lead are diagnostics only [RULE].
  - Illustrative: cold Search spends $6,000 → 40 leads → 2 customers = $3,000 per customer; remarketing spends $2,400 → 10 leads → 1 customer = $2,400 per customer. Higher cost per lead, cheaper customer: keep it [RULE].
- **Data needed:** about 1 month (and enough spend) before any verdict on a visual or video campaign; no verdict in the first 7–14 days [RULE].
- **Indirect effect:** compare brand-search volume and direct / returning traffic in GA4 before and after a launch — and after a stop, when the drop often comes weeks later [RULE].
- Banner and video CTR are low and noisy; never apply Search CTR benchmarks to them [RULE].
- Zero conversions in **both** columns after spending ≥3× the target cost per qualified lead → review creative, landing page and list quality; before that point, wait [RULE].
- Never switch off Search because remarketing gets the credit: the lists feed on cold traffic and shrink within one duration once the inflow stops [RULE].
- Review remarketing monthly to quarterly, not weekly [RULE].

## 3. Audience life cycle

| Phase | Signs | Action [RULE] |
|---|---|---|
| Growth | lists below threshold | wait; longer duration; Observation only |
| Working | stable size, steady qualified leads | leave it; monthly review |
| Aging | size falls; feeding campaigns were cut or paused | restore the feeding campaigns; lengthen the duration |
| Dilution | size grows but conversion rate falls, cost per qualified lead rises, sales reports worse leads | split the list by source label (`adnet`; Demand Gen by its static campaign label); drop the cheap source from the list; rebuild with a stricter rule |

## 4. Troubleshooting

**No impressions** (the Impressions column is 0 — not "I didn't see my ad"):
1. Ad status: approved? Disapproved or limited → Policy manager; appeal only after fixing [RULE]. Messages about restricted or personalized targeting → re-run the health gate [GOOGLE:POL-16701855] [GOOGLE:POL-143465].
2. List size per network in Audience manager: ≥100 active users in the last 30 days to serve [GOOGLE:HC-7476585]; below the plugin threshold → longer duration or merged list. Segment status Closed or deleted → the campaign stops serving [GOOGLE:HC-2472738].
3. EEA/UK/CH: consent banner and signals; lists shrink when `ad_personalization` is denied [GOOGLE:HC-13802165] [GOOGLE:HC-16142339].
4. Customer Match: upload errors, small list, low match, EEA/UK/CH consent fields (both signals GRANTED), eligibility → [GOOGLE:HC-7474166] [GOOGLE:HC-14546648] [GOOGLE:POL-6299717].
5. Budget: Demand Gen ≥ USD 5/day [GOOGLE:HC-13695777]. Still nothing → with the owner's yes, raise temporarily (e.g. ×2 for 3–5 days), then step back once impressions start; never leave the raise in place [RULE].
6. Demand Gen settings: location and language default to "All" in every ad group (campaign-level setting only at creation) [GOOGLE:HC-13695389]; the intended channel selected; video orientation matches the placement [RULE].
7. Source label: list rules match the real parameter values (Demand Gen clicks carry only the static label, not `{network}`); the site does not strip the parameter [RULE].

**Impressions, few clicks** → normal for visual and video; look at view-through conversions [RULE].
**Clicks, no leads** → landing page and form on mobile, message vs stage mismatch, then re-run the tracking gate [RULE].
**Leads of poor quality** → dilution (§3), missing exclusions, a stage message that over-promises [RULE].
**Sudden drop** → compare before/after: lists edited, durations changed, consent tool changed, site change stripping parameters, feeding campaign paused [RULE].
