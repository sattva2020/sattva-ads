# Choosing the primary conversion (long B2B cycle)

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD.

## 1. Why it matters

- Smart Bidding optimises toward whatever is counted as a primary conversion; primary actions appear in "Conversions" and can drive bidding, secondary actions are observation-only ("All conversions") unless placed inside a custom goal; primary actions not used for bidding may still help predictions [GOOGLE:HC-11461796].
- So the primary action defines the customer Google will look for. A cheap, easy action as primary buys more of the cheap, easy people [RULE].
- Bad setups are common: before any launch, list every existing conversion action with its role and source and remove ambiguity first [RULE].

## 2. Score every candidate action on three axes [RULE]

| Axis | Strong | Workable | Weak |
|---|---|---|---|
| Closeness to money | paid invoice, signed contract; lead qualified by sales; long call that sales confirms | form submit, callback request, booked demo | button click, page view, chat opened, phone-number click |
| Delay from click | ≤ 3 days | 3–14 days | > 30 days |
| Volume per month (account) | 50+ | 30–50 | < 30 |

- Pick the action closest to money that still has workable delay and volume [RULE].
- Never make clicks, page views, scroll, chat opens or file downloads primary [RULE].
- Several primaries only if each is worth roughly the same to the business (within about 2×); otherwise keep only the most valuable as primary and the rest secondary — with unequal primaries the bidder drifts to the cheapest one [RULE].
- Several primary actions in one goal act as one success signal with one target CPA; the reported CPA is their mix. Counting the same lead twice (a second primary action "to give the algorithm more data") adds no learning, the system learns from people, not from repeated events, and only inflates conversions and lowers the reported CPA [RULE].
- Google: no hard minimum volume to switch Smart Bidding on, but it "recommends meeting certain baselines"; for evaluating a strategy, measure over 30 days with at least 30 conversions (50 for Target ROAS) [GOOGLE:HC-7065882] [GOOGLE:HC-6268632]; Demand Gen: move to tCPA/tROAS after at least 50 conversions [GOOGLE:HC-14509385].

## 3. Long-cycle rule (deals close weeks to months later)

Trigger: paid deals < 30/month **or** click → payment > 30 days [RULE]. Then:

- **Primary = qualified lead**: a lead that sales confirms as a real prospect (right buyer type, real project, reachable) **within 24 hours** of arrival, recorded as a CRM status and imported with its click ID [RULE] [GOOGLE:HC-15081888].
- **Not primary:** raw form submit (spam, students, competitors, job seekers inflate it); payment/won deal (too rare, too late); callback or messenger contact without qualification; phone-number clicks [RULE].
- **Goal categories:** import lead stages under the **Qualified lead** and **Converted lead** goal categories (they replaced "imported leads"); Google names them best practice for imports, and the lead-funnel report and Smart Bidding behaviour depend on them. Usually bid to one stage; give each stage its own action [GOOGLE:HC-11459091] [GOOGLE:HC-10029210].
- **Won deal with value:** import as a **secondary** action — it gives revenue reporting and a later path to value bidding without training on a slow, rare signal [RULE] [GOOGLE:HC-11461796].
- **Guardrail:** once the bidder learns "qualified lead", the share of qualified leads that never buy can creep up. Track qualified → won per month and per campaign; if it falls for two consecutive months, tighten the qualification definition with sales before touching bids [RULE].
- If ≥ 15% of revenue closes offline (here: almost all), offline import is mandatory, not optional [RULE].

### Low-volume ladder (qualified leads < 30/month)

1. Keep one account-default goal so all campaigns learn from the same pool; Google prefers account-default goals for this reason [GOOGLE:HC-4677036] [GOOGLE:HC-9143218].
2. Pool markets and close ad groups into fewer campaigns rather than splitting by country or product early [RULE].
3. Still short → the owner chooses and records it as an owner decision: (a) keep qualified lead as primary and accept slower learning, or (b) make a spam-filtered web lead primary for a defined period, keep qualified lead secondary and review lead → qualified weekly [RULE].

### CRM stage → Google Ads conversion action (template)

| CRM stage | Google action | Goal category | Role | Source | Counting | Value |
|---|---|---|---|---|---|---|
| Form submitted | `web_lead` | Submit lead form | secondary | Google tag via GTM | One | — |
| Qualified by sales (≤ 24 h) | `qualified_lead` | Qualified lead | **primary** | offline import | One | fixed expected value (optional, §7) |
| Quote / demo held | `opportunity` | Qualified lead or default | secondary (optional) | offline import | One | — |
| Won | `deal_won` | Converted lead | secondary | offline import | One (Every if GBRAID/WBRAID only, §5) | deal value |
| Disqualified, spam, duplicate | — | — | not uploaded | — | — | — |

Names are examples; keep them neutral (no health words) and identical across sites [RULE]. Map the client's actual statuses in the profile `## CRM` → Stage mapping.

## 4. Goals: account default vs campaign-specific

- Account-default goals apply to every campaign unless a campaign sets campaign-specific goals [GOOGLE:HC-4677036] [GOOGLE:HC-9143218].
- A campaign left on account defaults optimises toward **all** primary actions in those goals — the usual cause of "it optimises for calls and forms and page views at once" [RULE] [GOOGLE:HC-11461796].
- Default for this setup: one goal with one primary (`qualified_lead`) at account level; campaign-specific goals only with a written reason [RULE].
- Actions created from GA4 are secondary by default [GOOGLE:HC-2375435] — check they stay secondary.
- **Calls from ads** are the opposite: once call reporting is on they join the Conversions column (primary) by themselves — check them whenever a call asset is added [GOOGLE:HC-6095882].

## 5. Counting

- "One" = one conversion per ad click (Google's pick for leads); "Every" = for sales. Defaults: website, import and in-app actions start on **Every**, calls from ads and Analytics goals on One — so a lead action must be switched to One by hand [GOOGLE:HC-3438531].
- Offline imports that use GBRAID/WBRAID need "Every": the API rejects them on a One action [GOOGLE:DEV-ADS-UPLOAD-ERRORS]. Then deduplicate in the CRM so each lead/stage is uploaded once [RULE].
- Same identifier + conversion name + time is counted once on upload [GOOGLE:HC-10029210].

## 6. Windows and attribution

- Click-through window: default 30 days, range 1–90, 7+ recommended; engaged-view 3 days; view-through 1 day [GOOGLE:HC-3123169].
- `qualified_lead` (≤ 24 h after the lead) fits the 30-day default. `deal_won` should use 90 days, the import limit for GCLID [GOOGLE:HC-10029210]; an import whose click is older than the action's own window is rejected (EXPIRED_EVENT), so set the window to cover the delay [GOOGLE:DEV-ADS-UPLOAD-ERRORS].
- **Window from the time-lag data:** Google advises choosing the window length from the conversion delay ("days to conversion") report [GOOGLE:HC-3123169]. Set it so the window covers at least ~80 % of that action's conversions; for long cycles start from the qualification and sales delays in the profile [RULE]. Do not shorten the window of a live primary action that Smart Bidding uses: if a shorter window is needed, create it on a new action, run it as secondary, then promote it per §8 [RULE].
- Attribution: data-driven is the default for most actions; last click remains; first click, linear, time decay and position-based are no longer supported (upgraded to data-driven) [GOOGLE:HC-6259715]. Leave data-driven unless the owner decides otherwise [RULE]. Data-driven attribution splits credit across ad interactions, so fractional conversion counts (e.g. 2.4) in campaign reports are expected, not a tracking error (not verified in Google docs).
- Attribution reports (conversion paths, path metrics, assisted conversions) for deciding whether a channel helps: `google-ads-audit` (`google-diagnosis.md` §5).

## 7. Values

- Lead actions: either no value, or one fixed value = deal value × qualified → won rate, the same for all qualified leads, so later value-based bidding has a consistent scale [RULE].
- `deal_won`: actual deal value in the account currency [RULE].
- Product lines with very different deal sizes in one account → consider per-product fixed values; document them in the profile `## Google` [RULE].
- **Never sum stage values.** If `web_lead`, `qualified_lead` and `deal_won` all carry a value and sit in the bidding goal, one deal is counted three times and value / ROAS is inflated. Keep a value on one stage only (the primary), or scale the stage values so that their sum per won deal equals the real revenue [RULE].
- **No real values yet:** set values in proportion between stages or lead types from the CRM rates (e.g. a call lead that qualifies three times as often as a form lead gets 3 × its value); never invent absolute amounts [RULE]. A lead value below the actual cost per lead makes every lead look unprofitable to a value strategy, so keep the value ≥ actual cost per lead (not verified in Google docs as a platform rule) [RULE]. Value strategies need ≥ 15 conversions with value in 30 days (PMax lead-gen guide) [GOOGLE:HC-13775965].
- **Value rules** adjust the reported value in real time by audience (own lists and Google audiences), location or device, with a primary and an optional secondary condition; they work with Target ROAS and Maximize conversion value in Search, Shopping, Display and PMax [GOOGLE:HC-10518330]. Use one only when CRM data shows that segment's deals are worth more (e.g. +25 % for a region with bigger orders), never on a guess [RULE].
- **New customers vs existing:** the customer lifecycle goal (new customer acquisition) is set per campaign; modes, detection and the default "off in the first PMax test" → `google-pmax` (`google-pmax-gate.md` §4).

## 8. Changing the primary later

A significant goal or conversion-action change starts a "Learning" status (never more than 7 days); after a goal change allow 1–2 conversion cycles before judging [GOOGLE:HC-13020501]. New enhanced-conversions-for-leads actions should run as secondary for 2–3 weeks before promotion, with daily uploads for 1–2 conversion cycles [GOOGLE:HC-16782203] [GOOGLE:HC-10029210]. Promote only with the owner's yes, and note the date in the change log [RULE].
