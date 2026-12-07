---
name: google-ads-audit
description: "Audits Google Ads accounts and campaigns for high-ticket B2B lead generation with evidence-backed findings (evidence, severity, fix, source tag) and a 0–100 score with evidence coverage; checks account hygiene (auto-apply recommendations off, Optimization score and Ad Strength treated as non-goals, brand suitability and content exclusions, location options, search partners (on by default) and Display off on Search, AI Max and text customization, account-level automated assets); diagnoses a bad day by comparing windows and checking delivery → policy → tracking → CRM before touching bids; troubleshoots Search and Display / Demand Gen / Gmail remarketing; runs the post-launch control days (1–3, 5, 7, 14, 30) and the pre-launch checklist; optionally reads live data through the official Google Ads MCP server in strict read-only mode. Use when the user asks to audit or review a Google Ads account or campaign, check settings before launch, explain why Google Ads results or leads dropped, why there are no impressions, clicks or conversions, what to check on day 1 / 7 / 14 / 30 after launch, whether to turn off recommendations, or how to connect Google Ads data read-only, or says 'аудит Google Ads', 'проверь аккаунт Google', 'гигиена аккаунта', 'почему упали заявки', 'нет показов', 'нет конверсий', 'плохой день', 'что смотреть после запуска', 'чек-лист перед запуском Google', 'отключить автоприменение рекомендаций'."
argument-hint: "[audit|hygiene|prelaunch|bad-day|troubleshoot|control-day|live] <account data, export or symptom>"
---

# Google Ads audit (high-ticket B2B leads)

**Purpose.** Turn Google Ads data plus CRM leads into a short list of findings, each with evidence, the rule it breaks, one fix and a re-check date, and keep the account free of settings that widen spend without the owner's decision. No action on a gut feeling or on a Google score.

**Use for:** account or campaign audit with score · account hygiene · pre-launch checklist · bad-day diagnosis · troubleshooting Search and visual remarketing (Display, Demand Gen, Gmail) · post-launch control days · read-only live data via the official MCP server or a manual export list.
**Not for:** designing tracking or the tracking gate (`google-tracking-ga4`) · building campaigns, bid-strategy moves, scaling, ROI math (`google-campaign-builder`) · keyword research, negatives, search-terms review (`google-keywords`) · PMax / AI Max design (`google-pmax`) · audience strategy, Customer Match (`google-remarketing`) · writing ads and policy wording (`google-ads-copy`) · Meta (`meta-ads-audit`). The skill never changes the account: it reports, a person applies, the owner approves.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## CRM`, `## Compliance`). IDs, sites, markets and CRM fields come only from there. Missing field → ask, and mark the dependent checks "not assessable". Owner decisions (D<n>) and rules (R<n>) override the defaults below.

1. Scope (account or campaigns), launch dates, last significant change per campaign.
2. Exports or MCP data per [google-live-data](references/google-live-data.md) §4 (or §3 with the MCP server), with date ranges.
3. CRM counts for the same windows: leads, qualified leads, deals by source / campaign (counts only).
4. Allowed cost per lead and per qualified lead from the ROI math; qualification delay.
5. Tracking gate result from `google-tracking-ga4`, if run.
6. For a symptom: what changed, since when, which campaigns.

## Workflows

**A. Audit (account or campaign)** — [google-audit-checks](references/google-audit-checks.md)
1. Scope, windows, sanity, truth source — §1.
2. Run checks A–H — §2 (hygiene details [google-account-hygiene](references/google-account-hygiene.md) §2–5; tracking via the `google-tracking-ga4` gate).
3. Severity — §3. Score + evidence coverage — §4. Findings — §5. Worked example: [examples/audit-report.md](examples/audit-report.md).

**B. Hygiene and pre-launch** — [google-account-hygiene](references/google-account-hygiene.md)
1. Recommendations, auto-apply, scores — §2. 2. Campaign settings — §3. 3. Visual inventory suitability — §4. 4. Access, billing, change control — §5. 5. Pre-launch checklist — §6; any blocker ✗ = no activation.

**C. Bad day (results dropped)** — [google-diagnosis](references/google-diagnosis.md) §1
Windows, not days → delivery → policy → tracking → CRM → change history → outside causes → only then one bid, budget, keyword or copy change. Verdict: noise / tracking / delivery-policy / real drop.

**D. Troubleshoot by symptom** — Search §2 (no impressions, no clicks, no leads, no sales, worked then stopped, overspend, low impression share, target too tight, bot traffic, losing to PMax) · suspension §3 · Display / Demand Gen / Gmail §4 · does a channel help (attribution reports) §5.

**E. Control days after launch** — [google-post-launch](references/google-post-launch.md)
Days 1–3, 5, 7, 14, 30: what to look at, what may be fixed, what not to change — §2; stop rule — §2; change rules (one variable, ≤ 20% steps) — §3; rhythm after day 30 — §4.

**F. Live data** — [google-live-data](references/google-live-data.md): server facts §1, safety §2, queries §3, manual export checklist §4.

## Output format

Render as Markdown (no code blocks around tables). Report in the owner's language.
- **Audit:** header `Score: NN/100 (graded | provisional | not scored) · Evidence coverage: NN% (n of m applicable checks)` → Summary (3–5 lines: verdict, biggest money leak, tracking state) → Findings Critical → Low in the format of [google-audit-checks](references/google-audit-checks.md) §5 → Not assessable (check, data to send) → Next re-check date.
- **Pre-launch / hygiene:** `Item | Status ✓/✗/n/a/not assessable | Evidence | Fix` → verdict `Ready to activate: yes / no (blockers)`.
- **Bad day / troubleshoot:** windows compared (table) → layer checked → evidence → verdict → one action → re-check date.
- **Control day:** `Day N | Looked at | Numbers (range) | Decision | Next look` line for the launch log.

## Rules

- Never invent numbers, statuses or benchmarks. Every number comes from the user's data, an export or a logged MCP query, with level, window and source; "seen from outside" is labelled "from outside — verify" [RULE].
- Platform facts carry `[GOOGLE:…]` tags, own heuristics `[RULE]` (tag → URL in [google-source-map](references/google-source-map.md)). Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Not in the docs sheet → "(not verified in Google docs)".
- The CRM is the source of truth for leads and deals; Google Ads conversions are a training signal [RULE].
- Optimization score is Google's setup estimate, not a performance KPI [GOOGLE:HC-9061546]; Ad Strength is asset-diversity feedback not used for Ad Rank or auction wins [GOOGLE:HC-9921843]; Quality Score is a diagnostic, "not an input in the ad auction" [GOOGLE:HC-6167118]. None is a goal here [RULE].
- Auto-apply recommendations stay off; recommendations are applied one by one with the owner's yes, never in bulk [GOOGLE:HC-10279006] [RULE]. Subscribed types that widen reach (search partners, Display expansion, broad match, targeting expansion, Maximize clicks) are named in finding A1.
- Before touching bids or budgets on a bad day, check delivery, policy, tracking and the CRM [RULE].
- One change at a time; budget, bid and target steps ≤ 20%; no verdicts in the first 7 days except for errors [RULE]. Learning status lasts at most 7 days and serving continues during it [GOOGLE:HC-13020501].
- The account owner approves every activation and every spend change; build everything paused; never delete campaigns, ads, keywords, audiences or conversions — pause them [RULE].
- Never store raw CRM exports with campaign files; use counts [RULE]. No health or condition words in names, URLs or audiences [RULE].
- Plans and reports in the owner's language, ad copy in the market language [RULE].

## Live data (optional)

The official Google Ads MCP server reads accounts, campaigns, search terms, conversions and change events via GAQL [GOOGLE:DEV-MCP]. Strictly read-only: a tools config with `customers`, `search`, `metadata` true and `labels`, `assets` false (a file with only the last two also turns reading off); mutate tools are never called; change history over MCP covers 30 days only; the account owner sets up access and the skill never enters credentials. Without the server, use the manual export checklist — [google-live-data](references/google-live-data.md) §2–4.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (tracking gate) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (build, bidding, scaling, stop rule) · [google-keywords](../google-keywords/SKILL.md) (negatives, search terms) · [google-pmax](../google-pmax/SKILL.md) · [google-remarketing](../google-remarketing/SKILL.md) · [google-ads-copy](../google-ads-copy/SKILL.md) (policy wording) · [meta-ads-audit](../meta-ads-audit/SKILL.md) (Meta side)

## Files

- `references/google-source-map.md` — tag kinds, every Google tag → URL, which google-* skill covers which topic (shared by all google-* skills)
- `references/google-audit-checks.md` — scope and data, checks A–H with severity, score and evidence coverage, finding format
- `references/google-account-hygiene.md` — recommendations and scores with Google's definitions, leaky settings, content suitability, access and billing, pre-launch checklist
- `references/google-diagnosis.md` — bad-day protocol, Search troubleshooting by symptom (incl. impression share, tight targets, bot traffic), suspension, Display / Demand Gen / Gmail troubleshooting, attribution reports and assisted conversions
- `references/google-post-launch.md` — control days 1–3 / 5 / 7 / 14 / 30, data thresholds, stop and economic stop rules, major vs minor changes, change log with results, maintenance rhythm, automated rules
- `references/google-live-data.md` — official MCP server facts, read-only safety, audit queries, manual export checklist
- `examples/audit-report.md` — illustrative audit for a fictional advertiser
