# Bad-day diagnosis — worked example

Fictional case: Northwind Massage Rollers, German lead ad set for RollPro quote requests, EUR account, target cost per qualified lead €60 (client profile). Numbers invented for this example. Procedure: `references/TESTING-SCALING.md` §5, `references/CHECKLISTS.md` §4.

**User:** "The German ad set had three days with zero quote requests — €120 gone. Should I turn it off?"

**Step 1 — how long has it run?** Launched 2 Nov, today is 23 Nov (day 22). Past the 72-hour and day-7 test, so judge on 7-day windows [RULE].

**Step 2 — causes outside the ads.** Asked and checked: no significant edits (targeting, creative, optimisation event, bid strategy) [META:HC-316478108955072]; no new ads added; thank-you page fires Lead in Test Events; form submits; no spending-limit notice [META:HC-1342874532544030]; CRM shows no quote requests that Meta missed (default attribution 7-day click + 1-day view [META:HC-460276478298895]). Nothing found.

**Step 3 — single days are noise.**

| Days | Spend | Leads |
|---|---|---|
| 14–16 Nov | €120 | 4 |
| 17–19 Nov | €120 | 0 |
| 20 Nov | €40 | 3 |

The dry run ended by itself on the 20th. Turning the ad set off on the 19th would have cut a working source [RULE].

**Step 4 — 7-day windows** (spend €280 per window).

| Window | Leads | CPL | Qualified | Cost per qualified | CPM | CTR (all) | Frequency (30 d) |
|---|---|---|---|---|---|---|---|
| W1 2–8 Nov | 8 | €35 | 5 | €56 | €17 | 2.6% | 1.3 |
| W2 9–15 Nov | 7 | €40 | 5 | €56 | €18 | 2.4% | 1.6 |
| W3 16–22 Nov | 6 | €47 | 4 | €70 | €21 | 2.1% | 2.0 |

W3 qualified count may still rise: leads are usually qualified about 3 days after they arrive (profile `## Business` → Funnel).

**Step 5 — is it dying?** Dying needs all three, for a week or more across 2–3 windows: CPM rising, CTR falling, and the result metric clearly past target [RULE]. CPM and CTR do move the wrong way, but cost per qualified lead was under target in W1–W2 and is 1.17× target in W3, below the 1.5× change line [ANALOG:coreyhaines]. Not dying. Pattern: results still good but slipping while frequency climbs → the audience is wearing out. Verdict: **hold**.

**Report snippet**

```
[MEDIUM] Audience wearing out on the German ad set (not dying)
Evidence: CPL €35 → €40 → €47, cost per qualified lead €56 → €56 → €70, frequency 1.3 → 2.0,
CTR (all) 2.6% → 2.1% (ad set, W1–W3 2–22 Nov, Ads Manager + CRM).
Rule: judge on consecutive 7-day windows; results holding but falling while frequency rises = hold,
not turn off [RULE]; cost per qualified lead under 1.5× target = no change yet [ANALOG:coreyhaines].
Action: keep the budget flat; launch a new de ad set with a different creative category;
re-check at the next window boundary (29 Nov).
```

**Not to do:** turn off during a no-lead run; look at it daily; raise the budget while CPL climbs and frequency rises [RULE].

**Had the data shown** CPM up, CTR down and cost per qualified lead above 1.5× target in two windows running → `[HIGH] Ad set dying — turn it off and replace it with new creative in a new ad set` [RULE] (`references/TESTING-SCALING.md` §6). A "Creative fatigue" delivery status on its ads would support the same call [META:HC-1346816142327858] (`references/TESTING-SCALING.md` §7).
