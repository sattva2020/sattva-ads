# Example: day-30 audit report

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to studios, 5–10k EUR). The account is the one built in `google-campaign-builder/examples/launch-plan-example.md` (two Search campaigns for Germany, Manual CPC, allowed cost per qualified lead 150 EUR, allowed cost per lead 57 EUR). All numbers, dates and findings are invented; IDs are placeholders. Account currency EUR; the thresholds used here are ratios, so no USD conversion is needed.

---

# Google Ads audit — Northwind · account (customer ID from the profile) · 2026-04-08

Scope: account (2 campaigns) · Window: 2026-03-09 (activation) → 2026-04-07 · Sources: UI exports 2026-04-08 (with access), read-only MCP queries 2026-04-08 10:15 CET, CRM counts from the CRM owner 2026-04-08 · Tracking gate (`google-tracking-ga4`): 🟢 on 2026-02-28.

**Score: 64/100 (graded) · Evidence coverage: 90% (26 of 29 applicable checks)**

**Summary.** The campaigns work: cost per qualified lead 88 EUR vs allowed 150 (CRM). Three settings leak money or hide data: search partners on in the RollPro campaign (118 EUR, 0 leads), three auto-apply types switched on since 2026-03-21, and one missed offline upload that makes Google Ads see 7 qualified leads instead of 11. Fix these before any optimisation; no bid or budget change this week.

## Numbers (window above)

| Campaign | Cost | Clicks | Avg. CPC | Leads (CRM) | Qualified (CRM, older than 3 days) | Cost / qualified | `qualified_lead` in Ads |
|---|---|---|---|---|---|---|---|
| Search · Brand · DE · de | 128 EUR | 120 | 1.07 | 4 | 2 | 64 EUR | 2 |
| Search · RollPro · DE · de | 842 EUR | 452 | 1.86 | 24 | 9 | 94 EUR | 5 |
| **Total** | **970 EUR** | 572 | 1.70 | 28 | 11 | **88 EUR** | 7 |

## Findings

**[HIGH] A1 Auto-apply recommendations switched on**
Evidence: Recommendations → auto-apply: "Expand your reach with Google search partners", "Add broad match keywords", "Use optimized ad rotation" on · History tab shows they ran, Change history shows them enabled 2026-03-21 by a user login of the former freelancer · account level · UI screenshot 2026-04-08, with access.
Rule: all auto-apply types off; recommendations applied one by one with the owner's yes. Auto-apply is an optional feature [GOOGLE:HC-10279006] [GOOGLE:HC-10276359] [RULE]. The first two types override network and match-type settings (see C1).
Fix: turn all three off; remove the former freelancer's access (A4 follow-up). Owner's yes: no (restores the approved setup).
Re-check: 2026-04-15.

**[HIGH] C1 Search partners on in the RollPro campaign**
Evidence: network settings "Google search partners" ticked · partner segment 118 EUR (14% of campaign cost), 61 clicks, 0 leads in CRM · campaign level · segment report 2026-03-09 → 04-07, with access.
Rule: search partners off until Search on Google alone is profitable, then a separate measured test [RULE]; they are on by default when a Search campaign is created, so the box must be unticked [GOOGLE:HC-1722047] [GOOGLE:HC-9510373]. Here the subscribed auto-apply type from A1 may have re-enabled them.
Fix: untick search partners. Owner's yes: no (plan said off).
Re-check: 2026-04-15 (segment cost 0).

**[HIGH] B3 Google Ads sees 64% of CRM qualified leads**
Evidence: `qualified_lead` conversions 7 vs CRM qualified leads from paid Google clicks 11 (64%, target 80–120%) · upload history: no upload 2026-03-23 → 03-27 (CRM job failed after a password change) · account level · upload history + CRM counts 2026-04-08.
Rule: offline uploads run daily with match counts [RULE]; clicks up to 90 days old can be imported by GCLID (63 days for enhanced conversions for leads) [GOOGLE:HC-15081888] [GOOGLE:HC-10029210]. The campaigns are on Manual CPC, so re-uploading the gap is safe; on Smart Bidding a tracking gap gets a data exclusion first, and a backfill is for reporting only [GOOGLE:HC-10370710].
Fix: CRM owner re-runs the export for 2026-03-23 → 03-27 (all within 90 days) and adds a failure alert to the job. Owner's yes: no.
Re-check: 2026-04-10 (Ads count should reach 10–11).

**[MEDIUM] D2 Junk search terms 18% of RollPro spend**
Evidence: 152 EUR on consumer and how-to terms ("massage roller for home", "roller exercises", "used massage roller") · search terms report 2026-03-09 → 04-07 · last review logged 2026-03-20.
Rule: irrelevant terms < 10% of spend; review at the phase cadence [RULE].
Fix: run the search-terms review in `google-keywords` and add the paste-ready negatives to the shared lists. Owner reviews borderline terms.
Re-check: 2026-04-15.

**[LOW] A3 Monthly report shows Optimization score as a result**
Evidence: March report to the owner lists "Optimization score 71% → target 80%".
Rule: Optimization score is a setup estimate, not a performance KPI, and dismissing recommendations raises it too [GOOGLE:HC-9061546]; not a goal here [RULE].
Fix: replace with cost per qualified lead and lead → qualified rate per campaign.
Re-check: next monthly report.

**[LOW] E4 Only 2 sitelinks live**
Evidence: RollPro campaign: 2 sitelinks approved, 2 planned ones never added · assets report 2026-04-08.
Rule: at least 2 sitelinks to show, 4+ recommended [GOOGLE:HC-2375416] [GOOGLE:HC-12073962].
Fix: add the two sitelinks from the approved plan (`google-ads-copy`). Owner's yes: no (already approved).
Re-check: 2026-04-15.

## Passed (selection)

Location option Presence (C2) · Display not added (C1) · AI Max off, no broad match (C4) · Manual CPC with ≈ 11 qualified leads/month, below the ladder's 30 (C5) · one primary conversion `qualified_lead` (B2) · no disapprovals (E1) · cost per qualified lead 88 ≤ 150 (H1) · no campaign near the stop rule (H2).

## Not assessable

- A4 billing entity — send a screenshot of the payments profile name.
- D4 Quality Score components — new keywords still show no values; re-check at day 60.
- H4 impression share lost to budget / rank — columns not in the export; add them to the saved view.

## Next steps (one at a time, in this order)

1. 2026-04-08: A1 auto-apply off; C1 search partners off (settings back to the approved plan, no learning impact on Manual CPC).
2. 2026-04-09: B3 re-upload; 3. 2026-04-10: D2 negatives; 4. 2026-04-13: E4 sitelinks.
No bid or budget change until 2026-04-22. **Next re-check: 2026-04-15** (weekly), next full audit 2026-05-08.
