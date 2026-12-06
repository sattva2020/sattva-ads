# Launch plan template (`plan.md`)

Copy into the launch folder (`<work folder>/<YYYY-MM-DD>-<product>-<market>-google/plan.md`). One plan = one product × one market [RULE]. Write it in the owner's language (profile `## Business`); ad copy in the market language; keep setting names, tags and IDs as they are. Skeleton shown in English; render as Markdown, not in a code block.

Every row: **value** (from a D#, the profile, a formula or a tool export — never invented; unknown → `{placeholder}` + ⏸️), **source** (D#, profile section, formula §, `[GOOGLE:…]`, `[RULE]`), **status** (✅ ready · ⚠️ assumption to confirm · ⏸️ blocked — what is missing).

---

# Google Ads launch plan — {product} · {market} ({ad language}) · {YYYY-MM-DD}

Status: draft | approved by {approver} on {date} | built (paused) {date} | activated by {approver} on {date} at {daily amount}
Profile read: {date} · Account read: {screenshots / export / read-only MCP, date}

## Pipeline

| Step | Skill | Artifact | Status |
|---|---|---|---|
| 1 Decisions | google-campaign-builder | D-list below | |
| 2 Unit economics | google-campaign-builder | section below | |
| 3 Tracking gate | google-tracking-ga4 | gate report {date} | |
| 4 Landing check | google-campaign-builder | section below | |
| 5 Type + architecture | google-campaign-builder | campaigns below | |
| 6 Keywords + negatives | google-keywords | keyword map, lists | |
| 7 Geo, budget, bidding | google-campaign-builder | campaigns below | |
| 8 Copy + assets | google-ads-copy | ads below | |
| 9 Approval | owner | "approve plan" {date} | |
| 10 Paused build | owner / contractor | launch-log.md | |
| 11 Control days | google-ads-audit | launch-log.md | |

## Decisions

| D# | Decision | Date |
|---|---|---|
| D1 | {goal and primary conversion} | |
| D2 | {product × market × language, landing URL} | |
| … | | |

## Unit economics

| Line | Value | Source | Status |
|---|---|---|---|
| Price | | D# | |
| Margin | | D# | |
| Target net ROI / target CPQL | | D# / profile | |
| Profit per sale | = price × margin | formula §2.1 | |
| Allowed cost per sale | | §2.2 | |
| Allowed cost per qualified lead | | §2.3 (stricter of formula and owner target) | |
| Allowed cost per lead | | §2.4 | |
| Landing conversion | | GA4 / scenario ⚠️ | |
| Allowed CPC | | §2.5 | |
| Market CPC | | Keyword Planner export {date} | |
| CPC ratio · Volume ratio · Trend | | §3 | |
| Forecast (base) | clicks · leads · qualified · sales · net profit · ROI | §4 | |

**Unit economics: 🟢 / 🟡 / 🔴** — {one line why; what changes the colour}

## Tracking

Primary conversion: {action} · gate verdict {🟢/🟡/🔴} {date} · open warnings and fix dates: {…}

## Landing check

Verdict {🟢/🟡/🔴} {date} · URL {final URL} · top fixes (5–7) with owner and date: {…} · rows ⚠️/❌ from the checklist: {…}

## Account settings (once)

| Setting | Value | Source | Status |
|---|---|---|---|
| Auto-apply recommendations | all off | [RULE] [GOOGLE:HC-10276359] | |
| Primary / secondary actions | | google-tracking-ga4 | |
| Channel prioritization (account default) | {Search partners / Display Network priority as planned} | [GOOGLE:HC-18385152] | |
| Account level automated assets | off | [RULE] [GOOGLE:HC-7175034] | |
| Negative keyword lists | {names, counts} | google-keywords | |
| Account-level negatives | | google-keywords | |

## Campaign {n}: {name}

| Setting | Value | Source | Status |
|---|---|---|---|
| Type | Search | types §1 | |
| Reason to exist | brand / product × market × language | types §4 | |
| Goal | primary action only | [GOOGLE:HC-9143218] | |
| Networks | Search only; partners off; Display not added; channel priority checked | types §5 | |
| Locations | {list} · exclusions {list} | bidding §1 | |
| Location option | Presence | [GOOGLE:HC-1722038] | |
| Ad language / landing language | | [GOOGLE:HC-1722078] | |
| AI Max | off (pre-selected in new campaigns: unticked at creation, confirmed after save) | types §5–6 | |
| Bid strategy | {Manual CPC / Target impression share + cap} | bidding §4 | |
| Budget note | daily amount approved; one day can reach 2 × daily | [GOOGLE:HC-1704443] | |
| Max CPC cap | ≤ allowed CPC | unit economics | |
| Daily budget | | D# · bidding §3 | |
| Negative lists attached | | google-keywords | |
| Geo ladder next phase | {area} when {trigger} | bidding §1 | |
| Smart Bidding trigger | {e.g. 30 primary conversions / 30 days} | bidding §5 | |

### Ad group {n}: {name}

| Keyword | Match | Max CPC | Source |
|---|---|---|---|

Ad (RSA) and assets: pasted from `google-ads-copy` with its policy verdict; final URL {url}.

## Open items

| Row | What is missing | Who answers | By |
|---|---|---|---|

## Approval

"approve plan" — {approver}, {date}. Activation: separate yes with the daily amount — {approver}, {date}, {amount}.
