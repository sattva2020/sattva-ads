# Bad-day diagnosis and troubleshooting

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in [google-source-map.md](google-source-map.md)). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

Three principles for every case [RULE]:
1. **Numbers over impressions.** "No impressions" means zero in the Impressions column for the right date range, not "a colleague searched and didn't see the ad". Never search for your own ads to check them (it builds impressions without clicks); use the Ad preview and diagnosis tool or the columns [GOOGLE:HC-148778].
2. **One layer at a time, cheapest check first:** date range → delivery → policy → tracking → CRM → only then bids, budgets, keywords or copy.
3. **One fix at a time**, with a re-check date; never stack fixes on a bad day.

## 1. Bad-day protocol (results dropped)

1. **How long live / since the last change?** Under 7 days since launch or a structural change → this is the control-day protocol (`google-post-launch.md`), not a bad day. Learning status after a structural change lasts at most 7 days and does not stop serving [GOOGLE:HC-13020501].
2. **Compare windows, not days.** The last 7 days vs the previous 7, and the same 7 days four weeks earlier; widen to 60–90 days to find the break point on the chart [RULE]. One bad day inside a normal week is noise [RULE].
3. **Delivery:** impressions, clicks, cost per campaign; status of campaign → ad group → keyword → ad; budget-limited; payment or account notices.
4. **Policy:** disapproved or limited ads, assets, landing pages; account notices [GOOGLE:POL-176031] [GOOGLE:POL-15936857].
5. **Tracking:** conversions column vs CRM leads for the same window; conversion action status; tag fired on a fresh test lead; offline upload history (`google-tracking-ga4` gate §3). Offline imports show in about 3 hours, and recent clicks can still convert later (conversion delay) [GOOGLE:HC-15081888] [GOOGLE:HC-6268632].
6. **CRM:** did leads really drop, or did qualification, routing or the sales team change? Same window, by source.
   - **Google's own explanation:** the bid strategy report (conversion delay, forecast conversions) and the explanations Google offers for a change in the campaign or Insights view, when present — a lead to check, not a verdict (report names: check in the account; not verified in Google docs) [RULE].
7. **Change history** filtered to the 1–3 days before the break: who changed what (people, scripts, auto-apply). Recent negatives, keyword or goal changes are the first suspects; roll back the specific change before anything else [RULE].
8. **Outside causes:** site or form update, price change, stock, seasonality, holidays, competitor moves, consent banner change [RULE].
9. **Only now** bids, budgets, keywords or copy — one change, ≤ 20% step (`google-post-launch.md` §3).

**Verdict:** noise (hold) · tracking break (fix tracking; consider a data exclusion) · delivery or policy block (fix cause) · real demand or quality drop (one change, re-check date) [RULE].

**Tracking outage for some days:** data exclusions are meant for tracking problems; exclude at least 90% of affected clicks accounting for conversion delay; avoid frequent or long use [GOOGLE:HC-10370710]. Owner's yes required [RULE]. Seasonality adjustments are only for expected major conversion-rate changes, ideally 1–7 days [GOOGLE:HC-10369906].

## 2. Search troubleshooting by symptom

| Symptom | Check in this order | Notes |
|---|---|---|
| **Zero impressions** | 1 date range · 2 statuses campaign → ad group → keyword → ad, all approved · 3 billing and account notices · 4 max CPC / target CPA not far below market · 5 locations, ad language, schedule, audience set to Targeting by mistake · 6 keywords with low search volume status · 7 policy issues · 8 ad preview tool last | Observation does not limit reach, Targeting does [GOOGLE:HC-7365594]. Manual CPC without impressions: raise the cap ≤ 20% per day toward the first-page level, wait 1–2 days (`google-campaign-builder`) [RULE]. A new account with approved ads and no delivery for days: check billing verification and account notices first, then ask support whether it is under review (not verified in Google docs). Ad preview can show AI Max, DSA or PMax winning the query even when a relevant keyword exists [GOOGLE:HC-148778] |
| **Impressions, almost no clicks** | 1 search partners and Display off [GOOGLE:HC-9510373] [GOOGLE:HC-7193800] · 2 AI Max or broad match switched on [GOOGLE:HC-15910187] · 3 search terms vs intent · 4 top / absolute-top impression share near zero → ads shown low on the page · 5 the asset combinations actually served | A qualifying B2B ad (price signal, "for clinics") is expected to have a lower CTR; judge by qualified leads, not CTR [RULE] |
| **Clicks, no leads** (most common) | 1 do competitors advertise on these terms at all (no ads may mean no buyers) · 2 search terms → who is clicking · 3 message match ad ↔ landing page · 4 walk the path and submit a test lead in every language version · 5 Ads conversions vs CRM (tag broken?); conversion action status: Unverified, Tag inactive, Needs attention, No recent conversions or Recording; Troubleshoot opens Tag Assistant, status refreshes in about 30 minutes and after a fix in up to 24–48 hours [GOOGLE:HC-10989978] | Forms break silently after CMS, plugin or theme updates [RULE] |
| **Leads, no sales** | lead → qualified → won by campaign and search term; sales feedback on 10 recent leads; bots or spam; the primary conversion is a raw form submit | Optimising for leads that never buy teaches bidding to find more of them: move the primary closer to money (`google-tracking-ga4`) [RULE] |
| **Worked, then stopped** | bad-day protocol §1; bulk-applied recommendations in change history; site changes | Revert the identified change, one at a time [RULE] |
| **Spend above daily budget** | daily spend vs daily budget over the month; Billed cost report (served vs billed cost by campaign) | On a single day spend can reach 2 × the daily budget; over a month Google does not charge more than 30.4 × the daily budget [GOOGLE:HC-2375423] [GOOGLE:HC-1704424]; act only if the monthly total is exceeded |
| **Low impression share** | search impression share lost to rank vs lost to budget | lost to rank → raise the bid cap or loosen the target, or improve ad / page relevance; lost to budget → budget (on Maximize conversions use the budget simulator instead of the lost-to-budget column [GOOGLE:HC-7381968]). Targets [RULE]: brand ≈ 100 %, narrow core keywords ≥ 80 %; elsewhere impression share is secondary while cost per qualified lead is on target |
| **Bid strategy status limited / target too tight** | the strategy status (limited by budget, by the bid strategy target, by low volume, learning; check the current names in the account) · impression share · budget spent vs daily budget · conversions | a tight target shows as low impression share + under-spent budget + fewer conversions; since 17 Aug 2026 budget-limited Target CPA / ROAS campaigns are steered to the set target [GOOGLE:HC-17061251]. Never set a target well below the historical CPA in one step: find why CPA is high first, or test the lower target in a new campaign or an experiment [RULE] |
| **Bot or junk traffic** | leads with identical text, fake contacts, spikes at night or from one OS / version / country / hour; clicks without sessions in GA4 | protect the form (honeypot, server-side validation, rate limit; reCAPTCHA per the lead-gen guide [GOOGLE:HC-13775965]); mark junk as spam in the CRM so it is never imported; keep the qualified-lead import as primary, so bots cannot train bidding; exclude the segment (location, schedule, placement) only with evidence; send support a dated report with examples. Suspicious clicks that do not reach the forms or the conversions are not worth chasing [RULE] |
| **Search loses to PMax** | identical query: exact-match keyword wins; phrase/broad and PMax search themes share priority; Search can lose if limited by budget, low search volume or disapproved; keywordless AI Max, DSA and PMax can also win in the preview tool | [GOOGLE:HC-7478529] [GOOGLE:HC-148778] |

## 3. Account suspension or policy block

Read the notice and the cited policy → fix the cause on the site, payment profile or ads → the owner appeals with documents [RULE]. Platform rules for the appeal:
- Appeals go one at a time through the same path; repeated abuse of appeals can pause intake for 7 days [GOOGLE:HC-9841640]. For a single ad, Policy manager allows up to 3 appeals with 24 hours between them; from 2026-07-21 decisions older than 6 months cannot be appealed from the account, only through support [GOOGLE:POL-9338593]. Check the current limits in the account.
- Google may ask for advertiser verification (3 attempts) before the appeal is reviewed; related accounts can be suspended as well [GOOGLE:HC-9841640].
- Repeated violations run on a strikes system, with a warning at least 7 days before a suspension; an egregious violation means immediate and permanent suspension without a warning [GOOGLE:HC-9841640] [GOOGLE:POL-15938075].
- If the appeal is refused, the owner contacts Google support or the account's Google contact [RULE].
- Never open a new account to get around a suspension: it is circumventing systems and counts as a violation [GOOGLE:POL-15938075].

## 4. Visual campaigns: Display, Demand Gen, Gmail remarketing

Facts: Demand Gen serves on YouTube, Discover, Gmail and the Google Display Network [GOOGLE:HC-13695777]; Display is moving into Demand Gen (migration from June 2026) [GOOGLE:HC-17051545]; Demand Gen minimum budget USD 5/day, with Target CPA daily budget ≥ 10 × target [GOOGLE:HC-13695777]; move to tCPA/tROAS after ≥ 50 conversions [GOOGLE:HC-14509385]; view-through window default 1 day, engaged-view 3 days [GOOGLE:HC-3123169]; data segments need 100 active users in the last 30 days to serve on Display, Search and YouTube [GOOGLE:HC-7476585].

| Symptom | Check in this order |
|---|---|
| **Zero impressions** | 1 ads and assets approved · 2 policy issues, including Health sensitive-category limits: advertiser-curated audiences are not allowed for Health ads [GOOGLE:POL-16701855]; Demand Gen may be restricted in sensitive categories [GOOGLE:POL-143465] · 3 list size per network ≥ 100 active users (lists near the minimum deliver little; ≥ 1,000 before judging) [GOOGLE:HC-7476585] [RULE] · 4 budget at least the platform minimum; a temporary raise to test delivery is returned to plan within days (owner's yes) [RULE] |
| **Impressions, few clicks** | normal for image ads: do not judge visual campaigns by CTR or search CTR benchmarks [RULE] |
| **No conversions** | 1 add the view-through conversions column and read it with click conversions [GOOGLE:HC-3123169] · 2 CRM leads from these users · 3 visual campaigns warm up over several days and remarketing works through repeated exposure: no verdict in the first week [RULE] · 4 both click and view-through conversions at 0 and spend ≥ 5 × allowed cost per lead → review creatives and landing page with the owner [RULE] |
| **Junk placements** | Display and Demand Gen: report "Where ads showed" [GOOGLE:HC-17051545]; search partners: Report editor → Content suitability [GOOGLE:HC-16286960] → exclude in Tools → Content suitability → Excluded placements (takes about 12 hours) [GOOGLE:HC-7331110]; reusable lists live in the shared library of the account (up to 20) or of a manager account (up to 3) [GOOGLE:HC-9162992] |
| **Reach wider than the lists** | optimized targeting looks beyond your segments; to turn it off add targeting signals first [GOOGLE:HC-13541369]; Lookalike in Demand Gen moves to suggestion mode in 2026 [GOOGLE:HC-16902001] |

Indirect effect: compare brand searches and direct site visits before and after a remarketing launch; a rise there is evidence the campaign works even with few click conversions [RULE].

## 5. Attribution reports: does a channel help?

Before switching off PMax, Demand Gen or remarketing because their last-click numbers look weak, read the attribution reports [RULE].

- Where: Goals → Attribution, tabs Conversion paths, Path metrics, Assisted conversions, Model comparison; lookback window 30, 60 or 90 days; data kept 2 years. Offline conversions uploaded more than 7 days after the conversion are not in these reports [GOOGLE:HC-1722023]. Models available: data-driven and last click [GOOGLE:HC-6259715].
- **Assist ratio** = click and view assists / last-click conversions per campaign or channel; Google shows both columns but no ratio, so compute it [GOOGLE:HC-1722023]. Above 1 → the channel mostly assists; below 1 → it mostly closes. There is no Google norm: compare channels within the account and over time [RULE].
- **Path metrics** (days and interactions to conversion) [RULE]: many interactions over few days with a falling conversion rate → creative fatigue or remarketing over-exposure; conversions mostly after a brand search → upper-funnel channels feed brand; very short paths with almost no assists from cold channels → no top of funnel, growth is capped; Search and PMax assisting each other on the same queries → check cannibalisation (`google-pmax`).
- With the CRM as truth: a channel with high assists and qualified leads in the CRM keeps its budget even with a weak last-click CPA; cut it only after a test (pause in one region or an experiment) shows qualified leads did not fall [RULE].
