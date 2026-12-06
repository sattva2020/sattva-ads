# Worked audit report

Fictional case: Northwind Massage Rollers (`northwind-rollers.example`), B2B, product RollPro, markets de / fr / pl, account currency EUR. All numbers are invented for this example and are internally consistent; they are not benchmarks. Score and coverage follow `references/CHECKLISTS.md` §5. Shows the report format from SKILL.md.

**Input received.** One lead campaign "New Leads Campaign" (quote-request form), three ad sets by market (de, fr, pl), ad set budget €40/day each, 6 ads per ad set, launched 3 Nov 2026. Export 3–16 Nov at ad set and ad level, attribution 7-day click + 1-day view. CRM export of ad-sourced leads for the same dates with status (the profile defines "qualified" as status *Qualified* or later). Profile: target cost per qualified lead €60; `/de/` site card claim risk medium ("lymph flow" tile); tracking status Partial. Conversion rate given by the user: 1 EUR = 1.10 USD.

| Ad set | Spend | CPM | CTR (all) | Link CTR | CPC (link) | Freq. 30 d | Meta leads | CRM leads | Qualified |
|---|---|---|---|---|---|---|---|---|---|
| de | €560 | €19 | 2.6% | 1.4% | €1.36 | 1.5 | 15 | 16 | 7 |
| fr | €560 | €16 | 2.3% | 1.3% | €1.23 | 1.6 | 0 | 14 | 6 |
| pl | €560 | €8 | 1.7% | 0.7% | €1.14 | 2.1 | 0 | 11 | 2 |
| **Total** | **€1,680** | | | | | | **15** | **41** | **15** |

---

**Score: 56/100 (graded) · Evidence coverage: 81% (13 of 16 applicable checks assessed)**
Score = 100 − 25 (1 Critical) − 10 (1 High) − 8 (2 Medium) − 1 (1 Low). Coverage ≥ 80% → graded. Three checks not assessable (below), not counted as failures.

**Summary**
The ads reach people at a fair price, but two of three markets run without a working Lead event, so Meta optimises fr and pl blind and reports 37% of the real leads. Lead quality, not lead cost, is the money leak: Poland brings cheap leads that rarely qualify. Ad side: weak Polish creative. Site side: the Lead event missing on `/fr/` and `/pl/`. Fix tracking first, then replace creative in new ad sets.

**Findings**

[CRITICAL] Lead event fires only on the German site
Evidence: Meta leads fr 0 / pl 0 vs CRM 14 / 11 (ad set level, 3–16 Nov, Ads Manager vs CRM); Meta-to-CRM ratio 15 / 41 = 37%; profile tracking status "Partial".
Rule: Meta-reported results below 60% of the business's records = lost signal [ANALOG:ryze-audit]; spending on a conversion goal without a working event is Critical [RULE].
Action: add the Lead event to the `/fr/thanks/` and `/pl/thanks/` pages and send the same event from the server with a shared `event_id` for dedup [META:DEV-capi-dedup]; confirm in Test Events. Then duplicate the fr and pl ad sets rather than editing them [META:HC-316478108955072]. Re-check: ratio in the first full 7-day window after the fix.

[HIGH] Poland: cheap leads, few qualified
Evidence: pl qualified rate 2 / 11 = 18%; cost per qualified lead €560 / 2 = €280 = 4.7× the €60 target; CTR (all) 1.7%; link CTR 0.7% = 41% of CTR (all). Ad set level, 3–16 Nov, CRM + Ads Manager.
Rule: qualified rate under 40% → change creative or audience; cost per qualified lead above 1.5× target → change [ANALOG:coreyhaines]. CTR (all) under 2% is a fail; link CTR under 50% of CTR (all) means the message does not persuade [RULE].
Action: turn the pl ad set off. After the tracking fix, launch a new pl ad set with ~6 clearly different ads written for Polish studio owners (price-per-session math, studio footage, a named B2B use case). Re-check at day 5 and day 7 of the new ad set.

[MEDIUM] France: qualified cost just over the change line
Evidence: fr cost per qualified lead €560 / 6 = €93 = 1.55× target; qualified rate 6 / 14 = 43%.
Rule: cost per qualified lead above 1.5× target → change; 40–60% qualified rate → monitor [ANALOG:coreyhaines].
Action: keep the duplicated fr ad set running (it was optimising without an event); add a second fr ad set with a new creative angle and compare in the next two 7-day windows.

[MEDIUM] Ad copy repeats a medium-risk site claim
Evidence: 2 of 6 de ads quote the "lymph flow" phrase from the `/de/` page; profile claim risk for that site: medium.
Rule: keep medium-risk wording out of ads, URLs and event names [RULE] (`references/SITES-PRODUCTS.md` §3); the ad review covers the destination too [META:HC-204798856225114].
Action: leave the live ads as they are; in the next de ad set use benefit wording about studio throughput and client comfort instead.

[LOW] Names carry no information
Evidence: campaign "New Leads Campaign"; ad sets "New Leads Ad Set", "Copy of New Leads Ad Set", "Copy of Copy of…".
Rule: one campaign per lead asset named `Lead – <asset>`; ad sets named by audience, date and asset [RULE] (`references/CAMPAIGN-ENGINES.md` §5).
Action: name the duplicated objects `Lead – RollPro quote` / `de – broad – 2026-11-17` and so on.

**Passed checks**
- CPM €8–19 (≈ $9–21) under the $40 action line [RULE]; CPC (link) €1.14–1.36 (≈ $1.25–1.50) under $2.50 [RULE]; frequency de 1.5, fr 1.6 under 2 [RULE]; de qualified cost €80 = 1.33× target — monitor band, no action yet [ANALOG:coreyhaines].
- Improve, not fail: de 2.6% and fr 2.3% CTR (all) sit in the 2–3% band [RULE].

**Not assessable**
- Revenue / ROAS: no deal has closed yet (profile: qualified → won takes about 45 days). Send won deals with their source when they close.
- Exclusion audiences: ad set audience settings not shown. Send screenshots.
- Event match quality and data source category: Events Manager not shared.

**Next re-check**
Tracking fixed and confirmed in Test Events → new ad sets live → review at 72 h, day 5 and day 7; full re-audit on the 7-day window ending 30 Nov [RULE] (`references/CHECKLISTS.md` §3).
