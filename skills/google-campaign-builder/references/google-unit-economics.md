# Unit economics gate (allowed cost per lead and per click, verdict)

All rules here are `[RULE]` (own method); the only platform inputs are search volume and bid ranges from Google's Keyword Planner [GOOGLE:HC-3022575]. Numeric thresholds are practitioner heuristics, not Google benchmarks. Show every formula with the owner's numbers substituted; label every assumed value ⚠️.

## 1. Inputs and definitions

| Input | Meaning | If missing |
|---|---|---|
| Price | average deal value per sale (net of tax) | ⏸️ ask; high-ticket ranges → compute per product line |
| Margin | % of price left after **all** costs except advertising (cost of goods, delivery, install, commissions, salaries share) | ⏸️ ask; > 80 % or < 5 % → ask again |
| Target ROI | **net** return on ad spend: (profit from ads − ad spend) / ad spend. 0 % = breakeven, 100 % = every unit spent comes back plus one more | default 0 % (breakeven) is never assumed — ask |
| Lead → qualified, qualified → won | CRM rates for this product and market, last 6–12 months | use the profile `## Business` funnel; none → scenarios ⚠️ |
| Landing conversion | share of ad clicks that submit the lead form | site data (GA4) for paid traffic; none → scenarios 3 / 6 / 10 % ⚠️ |
| Budget | monthly ad spend the owner will hold for ≥ 3 months | ⏸️ ask |
| Sales cycle | first contact → payment, days | ask; drives §6 |

One definition only: **ROI is net**. "Breakeven" means target ROI = 0 %, not 100 % [RULE].

## 2. Formula chain (from money to the click)

1. **Profit per sale** = price × margin.
2. **Allowed cost per sale** = profit per sale / (1 + target ROI).
3. **Allowed cost per qualified lead** = allowed cost per sale × (qualified → won rate).
4. **Allowed cost per lead** = allowed cost per sale × (lead → sale rate), where lead → sale = (lead → qualified) × (qualified → won). Same as step 3 × (lead → qualified).
5. **Allowed CPC** = allowed cost per lead × landing conversion rate.

If the owner already set a target cost per qualified lead (profile or D#), compare it with step 3 and use the **stricter** of the two; show both [RULE].

## 3. Market check

- **Market CPC** — two weighted values, not one average of the two bid columns: **CPC low** = SUMPRODUCT(monthly searches, low top-of-page bid) / SUM(monthly searches) and **CPC high** = the same with the high bid, over the planned keywords (Keyword Planner export for the exact market and language). The two columns are bids, roughly the 20th and 80th percentile of the past 30 days' bids for that location and network, not what clicks cost; real CPC is often below the maximum bid [GOOGLE:HC-3022575]. Use CPC high as the base (conservative) and CPC low as the optimistic scenario [RULE]. At least 5 keywords with bid data; fewer → ⏸️ ask for a new export.
- **CPC ratio** = allowed CPC / market CPC (base).
- **Clicks needed** = monthly budget / market CPC.
- **Clicks available** = monthly searches of the planned keywords × click share, where click share = impression share you can realistically win × CTR. Scenario values ⚠️: impression share 20 / 30 / 50 % (rarely above ~90 %), Search CTR 7 % (top of page) to 12 % (first position) — e.g. 30 % × 7 % ≈ 2 %, 50 % × 10 % = 5 %; qualifying ad text lowers CTR. Budget that buys those clicks = clicks × CPC [RULE]. Keyword Planner's average monthly searches is a rounded exact-match figure [GOOGLE:HC-3022575] (check in the account), so for phrase-match keywords it understates reach; say so next to the number [RULE].
- **Bid → clicks curve:** the Keyword Planner forecast shows how clicks and cost change with the bid [GOOGLE:HC-3022575] (check the forecast view in the account). Read three points (low, middle, high bid) and pick the one just before the plateau, where clicks stop growing while CPC keeps rising; a cap above that point buys the same clicks dearer [RULE].
- **PMax and Demand Gen** have no Planner bid data: their CPC comes from a small fixed test spend (the platform minimum for 1–2 weeks), then the forecast is recomputed with the real CPC [RULE].
- **Volume ratio** = clicks available / clicks needed.
- **Demand trend:** last 12 months (5 years for slow-buying, high-ticket products) — flat, rising or falling.

## 4. Forecast (base scenario, per month)

clicks = budget / market CPC · leads = clicks × landing conversion · qualified = leads × (lead → qualified) · sales = qualified × (qualified → won) · gross profit = sales × profit per sale · net profit = gross profit − budget · ROI = net profit / budget · cost per qualified lead = budget / qualified.

Scenario table: landing conversion low / base / high × market CPC base and +30 %. Mark the row the verdict uses.

## 5. Verdict (traffic light)

| Verdict | When (base scenario) | Meaning |
|---|---|---|
| 🟢 go | CPC ratio ≥ 1.2 **and** volume ratio ≥ 2 **and** forecast ROI over the horizon (§6) ≥ target | launch as planned |
| 🟡 go narrower / fix first | CPC ratio 0.8–1.2, **or** volume ratio 1–2, **or** forecast ROI between 0 and target, **or** demand falling with ratio ≥ 1.2 | launch only with the fix or the narrower setup the verdict names, and the owner's yes |
| 🔴 no-go | CPC ratio < 0.8, **or** volume ratio < 1 with no way to widen, **or** net profit < 0 over the horizon, **or** demand falling and ratio < 1.2 | no spend in this configuration |

Any input ⏸️ → verdict ⏸️ not assessable, never 🟢 [RULE].

## 6. Long cycle and small numbers

- Sales cycle > 60 days → judge ROI over cycle + 60 days of spend, not the first month; month 1 will look like a loss [RULE].
- Fewer than ~1 forecast sale per month → the verdict is about the quarter: forecast sales per quarter ≥ 1 is the minimum for 🟢 [RULE].
- Search captures people ready to buy now; later returns from remarketing are upside, not part of the gate [RULE].

## 7. Levers

**CPC ratio low (🟡 / 🔴)**, cheapest first: lead response speed (sales answers within the hour) → landing page fixes (offer, form length, proof, language) → stronger qualifier in ads to lift lead → won → bigger deal (packages, service contracts) → margin. Recompute after each [RULE].
**Volume ratio low:** widen keywords (`google-keywords`), add geo phases (bidding §1), or lower the budget to what the market can absorb [RULE].
**Too much volume for the budget:** narrow geo first, then keywords — be visible every day in a small area rather than rarely everywhere [RULE].
**🔴 alternatives:** a narrower buyer segment or product line, distributors, another channel (search engine optimisation, trade shows, partners). "Try and see" is not an option [RULE].

## 8. Output block

`Profit per sale … → Allowed cost per sale … → Allowed CPQL … → Allowed CPL … → Allowed CPC …` · `Market CPC … · CPC ratio … · Volume ratio … · Trend …` · scenario table · `Unit economics: 🟢 / 🟡 / 🔴` · what must change for the next colour.
