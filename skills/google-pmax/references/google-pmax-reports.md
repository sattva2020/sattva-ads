# Reviewing a running Performance Max

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Cadence [RULE]

| Phase | Review | Period read |
|---|---|---|
| Weeks 1–2 after activation | twice a week: spend, channel split, junk share, policy status | last 3–4 days |
| Weeks 3–8 (test) | weekly, same weekday | last full week + test to date |
| After a "keep" verdict | every 2 weeks, monthly deep review | last 2 weeks / last month |

Qualified leads lag by the click → qualified delay; never judge the last delay-length of days on qualified leads [RULE].

## 2. Channel performance report

- Google provides a channel performance report for PMax (and Demand Gen); for Search and Shopping campaigns it is planned for 2027 [GOOGLE:HC-16279166].
- Google warns that channel-level ROI can mislead and says to judge the campaign's ROI [GOOGLE:HC-16279166]. Use the channel view to spot where spend goes, and the CRM to judge quality [RULE].
- Read per channel: cost share, PMax-reported conversions, and — via `src` and CRM — leads, qualified leads, junk share [RULE].
- Warning signs [RULE]: Display/YouTube take > 50 % of cost with qualified leads mostly from Search inventory; a sudden jump of conversions on one channel without a rise in CRM qualified leads; most cost on video while no real video was supplied (auto-made video).
- Placements: review the placements report weekly; add junk sites and apps to the account exclusion list, tighten content-keyword exclusions, and where available set Display network and search partners to Low priority [GOOGLE:HC-14587068] [GOOGLE:HC-18385152] [RULE]. YouTube cannot be switched off alone; defend it with a real video and the conversion definition.
- Levers, in order: fix the conversion definition (gate G1) → placement exclusions and channel priority → replace weak or auto-made creative (`google-ads-copy`) → tighten signals → lower budget. A tighter Target CPA alone is not a fix (gate §4) [RULE].

## 3. Search terms report and insights

- PMax has a search terms report (data from March 2023; no store visits or sales columns) and search terms insights, also available for Search and Shopping [GOOGLE:HC-16327396].
- Review it with the steps of `google-keywords` (search-terms reference): classify each term as target, wrong buyer, not offered, B2C procedure, jobs, competitor, brand [RULE].
- Act through: campaign-level PMax negatives / the shared PMax list (no close variants — list every form) [GOOGLE:HC-14587068] [GOOGLE:HC-15726455]; brand exclusions for own-brand variants and misspellings [GOOGLE:HC-14505308]; account-level negatives only for junk that is wrong everywhere [GOOGLE:HC-11396330] [RULE].
- Good non-brand terms that convert in PMax but have no Search keyword: candidates for a Search exact keyword (`google-keywords`), so Search takes priority next time [GOOGLE:HC-7478529] [RULE].

## 4. Lead quality by source [RULE]

From the CRM (aggregated, never raw exports in campaign files):

| Source (`src`) | Leads | Junk/spam | Qualified | Lead → qualified | CPQL |
|---|---|---|---|---|---|

- Compare PMax with non-brand Search on lead → qualified and CPQL. PMax rate < ½ of Search for 2 weeks → fix (§2 levers); junk > 30 % for 2 weeks → stop rule (gate §6).
- Junk spikes at night, from one country outside the target, or with identical form text → bot traffic; tighten form protection before touching the campaign.
- Never mark junk leads as qualified to "help" the algorithm; mark them as spam in the CRM so they are never uploaded.

## 5. Cannibalisation check [RULE]

Weekly during the test, against the baseline (gate §5):
- Brand Search clicks and qualified leads: down while PMax shows brand-like terms → brand exclusion list incomplete.
- Non-brand Search impressions on key exact keywords: down → check "limited by budget", low search volume status and disapprovals — the conditions under which keywords lose to PMax [GOOGLE:HC-7478529].
- Account qualified leads flat while PMax reports conversions → PMax is relabelling, not adding; pause or shrink at the end of the test.

## 6. Verdict and change log

- Verdict per review: `keep` (no change) · `fix` (one change, named) · `pause` (owner's yes). One major change per review; budget or target steps ≤ 20 % [RULE]. Major vs minor changes (minor: 1–2 assets, 2–3 search themes, junk placements; major: bid strategy or target, budget > 20 %, many assets or asset groups, Final URL expansion, locations, goals) → `google-ads-audit` (`google-post-launch.md` §3) [RULE].
- Change-log line: `date | campaign | change | reason (review §) | owner OK | expected effect | re-check date | result` — the result is filled on the re-check date [RULE].
- Do not apply Google recommendations in bulk; Optimization Score is a setup estimate, not a KPI [GOOGLE:HC-9061546] [RULE].
