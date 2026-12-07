# Launch pipeline: gates, interview, approval, paused build, control days

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks.

## 1. Gates

Each step leaves an artifact in the launch folder (profile `## Business` → work folder, one subfolder per launch `<date>-<product>-<market>-google/`). A step starts only when the previous gate is not 🔴 [RULE].

| # | Step | Skill / file | Artifact | Gate passes when |
|---|---|---|---|---|
| 1 | Decision interview | §2 | D-list in `plan.md` | every question answered or marked ⏸️ with its owner |
| 2 | Unit economics | [google-unit-economics.md](google-unit-economics.md) | verdict + numbers in `plan.md` | 🟢, or 🟡 accepted by the owner with the narrower setup it prescribes |
| 3 | Tracking | `google-tracking-ga4` workflow C | gate report | 🟢, or 🟡 with the owner's yes and fix dates |
| 4 | Landing check | [google-landing-check.md](google-landing-check.md) | verdict + top fixes in `plan.md` | 🟢, or 🟡 with the owner's yes and fix dates |
| 5 | Type + architecture | [google-campaign-types.md](google-campaign-types.md) | campaigns and ad groups in `plan.md` | each campaign has one reason to exist (types §4) |
| 6 | Keywords + negatives | `google-keywords` | keyword map, negative lists | bids ≤ allowed CPC from step 2 |
| 7 | Geo, budget, bidding | [google-geo-bidding-scaling.md](google-geo-bidding-scaling.md) | rows in `plan.md` | budget sustainable 3 months; geo matches the volume check |
| 8 | Plan | [google-launch-plan-template.md](google-launch-plan-template.md) | `plan.md` | no ⏸️ row left, or each accepted by the owner |
| 9 | Copy + assets | `google-ads-copy` | copy in `plan.md` | policy check passed |
| 10 | Approval | §3 | date in `plan.md` | exact words "approve plan" |
| 11 | Paused build | §4 | `launch-log.md` | every checklist line ticked; all paused or unpublished |
| 12 | Activation | owner | `launch-log.md` | separate yes naming the daily amount |
| 13 | Control days | `google-ads-audit` | `launch-log.md` | §5 |

Unit economics before tracking on purpose: if the math is 🔴, tracking work is wasted [RULE].

## 2. Decision interview

Ask in the owner's language, one block at a time; reuse profile answers and only confirm them. Record each answer as `D<n> | decision | date` in `plan.md`; proposals worth keeping across launches go to the profile `## Owner decisions` by the owner [RULE].

1. **Goal:** what counts as success in 90 days (qualified leads, deals, payback)? Which conversion is primary (from `google-tracking-ga4`)?
2. **Product × market:** one product, one country/region, one ad language; landing page URL in that language.
3. **Buyer:** which business types buy (clinic, spa, gym, hotel, distributor…), who searches (owner, manager, procurement), which buyers to avoid (consumers, students, job seekers).
4. **Offer:** what the form asks for (quote, demo, price list, call); price shown or on request; minimum order or other qualifier.
5. **Economics:** price or average deal, margin after all costs except ads, lead → qualified → won rates, time to qualify and to pay, target net ROI or target cost per qualified lead.
6. **Budget:** monthly amount the owner will hold for at least 3 months; who approves changes.
7. **Account:** new or existing; conversions in the last 30 days; anything running now; who else edits the account.
8. **Brand:** does anyone search the company or product name; do competitors bid on it?
9. **Geography:** where past won deals came from (CRM); regions you cannot serve or deliver to.
10. **Compliance:** health or claim risk of the product (profile `## Compliance`); consent markets (EEA/UK/CH).
11. **Done:** what the owner wants to see on day 7, 30 and 90.

## 3. Approval gate

Show: pipeline table, unit-economics verdict with the allowed CPC and the budget, campaign list with settings, open ⚠️ rows, and that Google may spend up to 2 × the daily budget on one day (never more than 30.4 × daily in a month) [GOOGLE:HC-1704443]. Ask the approver named in the profile for the exact words **"approve plan"**; anything else is not approval. Write the date in `plan.md` [RULE]. Any later change to budget, geo, bid strategy or keywords goes back through this gate [RULE].

## 4. Paused build checklist (manual)

The official MCP server cannot create campaigns, budgets or bids [GOOGLE:DEV-MCP], so the build is a manual checklist. Cannot find a setting? Use the search box inside Google Ads: the interface differs between accounts [RULE]. Output the plan rows in this order, each a checkbox with the exact value. Write every created campaign name into `launch-log.md` immediately [RULE].

**Account (once):**
- [ ] Auto-apply recommendations: all off; Recommendations → Auto-apply settings → History lists what the system applied, Change history shows who turned auto-apply on [RULE] [GOOGLE:HC-10276359].
- [ ] Channel prioritization card in Account settings: account default for Search partners and Display Network matches the plan (all channels are High by default) [GOOGLE:HC-18385152].
- [ ] Account level automated assets off (Assets → ⋮ → Account level automated assets → Advanced settings) [RULE] [GOOGLE:HC-7175034].
- [ ] Account with history: campaigns that had text customization on were moved to AI Max in Sep 2026; check each and switch off what the plan does not approve [GOOGLE:HC-16738708].
- [ ] Primary conversion action as decided; other actions secondary [GOOGLE:HC-11461796]; the campaign's goal includes only the primary action — account default or campaign-specific goal [GOOGLE:HC-4677036] [GOOGLE:HC-9143218].
- [ ] Negative keyword lists from `google-keywords` created in the shared library (up to 5,000 per list, 20 lists per account) [GOOGLE:HC-6372658].
- [ ] Account-level negatives only for words no campaign should ever show on (cap 1,000) [GOOGLE:HC-11396330].

**Each campaign** (brand first, then non-brand Search):
- [ ] Keep it unpublished or paused: Google saves the draft automatically and the flow ends with Publish [GOOGLE:HC-9510373]; do not press Publish before the owner's activation yes. Whether a campaign can be published already paused (or built in Google Ads Editor) — check in the account (not verified in Google docs) [RULE].
- [ ] A Search campaign needs at least one conversion goal to be created [GOOGLE:HC-9510373]; no tracking in a new account → back to the tracking gate.
- [ ] Type Search; goal = the primary conversion only [GOOGLE:HC-9143218].
- [ ] Networks: Search partners off; Display Network off / not added; where only the channel priority exists, Low + 0 % [RULE] — see types §5 [GOOGLE:HC-18385152] [GOOGLE:HC-9510373] [GOOGLE:HC-7193800].
- [ ] Locations as planned; location option "Presence" [GOOGLE:HC-1722038]; exclusions added.
- [ ] Ads, landing pages and assets in the market language [GOOGLE:HC-1722078].
- [ ] AI Max **off**: it is pre-selected in new Search campaigns [GOOGLE:HC-15909989]; untick it, save, reopen and confirm text customization and Final URL expansion are off; no broad-match keywords at launch [RULE] — types §5–6.
- [ ] Bid strategy as planned: select it directly in the creation flow [GOOGLE:HC-9510373]; if Manual CPC is not offered there, pick any strategy, save, then switch to Manual CPC before enabling (UI behaviour, check in the account; not verified in Google docs).
- [ ] Max CPC caps per keyword ≤ allowed CPC [RULE].
- [ ] Daily budget as approved.
- [ ] Ad groups, keywords (phrase + exact), negative lists attached to the campaign [RULE].
- [ ] Ads and assets pasted from `plan.md`; no assets outside the plan.
- [ ] Final URLs open, in the right language, keep `gclid` (tracking gate B5).
- [ ] Re-read every setting against `plan.md`; optional read-only MCP check [GOOGLE:DEV-MCP].

**Bulk build through Google Ads Editor (optional, for many ad groups or ads)** [RULE] (Editor menus and import options: check in the current Editor; not verified in Google docs):
- Prepare one spreadsheet from `plan.md` with Editor's column names: `Campaign`, `Ad group`, `Keyword`, `Criterion type` (match type), and for RSAs `Headline 1`…`Headline 15`, `Headline 1 position` (pins, only where the plan pins), `Description 1`…`Description 4`, `Path 1`, `Path 2`, `Final URL`.
- A length column next to every text cell (`=LEN(cell)`) with conditional formatting over the limit: headline 30, description 90, path 15 characters (double-width scripts count double).
- Campaign and ad group names must match character for character across all rows and the campaign already created in the account (settings are set in the UI per the list above; the sheet carries only structure, keywords and ads).
- In Editor: download recent changes for the account first, paste through the multiple-changes import with "use match types from the column", review the preview, fix red rows, then post. New items stay paused or the campaign stays paused; re-check one ad group in the web UI against `plan.md`.

Ends with: "Everything stays paused. Enable only after the owner's separate yes with the daily amount."

## 5. Control days and stop rule

Run each check with `google-ads-audit`; this skill only defines when to look and when to propose a stop [RULE].

| When | Look at | Do not |
|---|---|---|
| Day 1 | date range = today/yesterday; impressions per ad group; keyword, ad and campaign status; disapprovals | search your own ads on Google; change anything because "nothing yet" in the first hours |
| Days 1–7 | search terms daily → negatives via `google-keywords` | change bids, budget, geo or keywords except a clear error |
| Day 7 | spend over the week (a single day may reach 2 × daily budget [GOOGLE:HC-1704443]), clicks, CPC vs allowed CPC, leads, lead quality from sales | judge on 1–2 leads |
| Day 14–30 | qualified leads and cost per qualified lead vs allowed; impression share lost to budget/rank (budget loss is not a signal on Maximize conversions [GOOGLE:HC-7381968]) | stack changes; apply recommendations in bulk |
| Monthly | unit-economics recheck with real rates; bid-ladder check (bidding §4–5) | scale before the scaling gate (bidding §6) |

**Stop rule (proposal to the owner, never automatic):** spend ≥ 3 × allowed cost per qualified lead and 0 qualified leads, or ≥ 2 × allowed cost per lead and 0 leads → propose pause with evidence [RULE]. Qualification takes time: count only leads older than the usual qualification delay [RULE].

Learning status after a structural change lasts at most 7 days and does not stop serving [GOOGLE:HC-13020501]; a "Learning" label alone is no reason to act.
