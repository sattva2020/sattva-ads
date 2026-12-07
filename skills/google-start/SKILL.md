---
name: google-start
description: "Entry point for any Google Ads task: sorts the request into one route and runs it — a new campaign launch (gated pipeline: decision interview in rounds, unit-economics gate, tracking gate, landing-page check, campaign type, keywords, geo / budget / bidding, launch plan, copy, approval, paused build, control days), an account audit, a bad-day diagnosis, keywords and search terms, tracking and offline import, ad copy and policy, Performance Max / AI Max, remarketing and YouTube. Use first when the user says 'запусти Google Ads', 'запусти рекламу в Google', 'Google реклама', 'старт Google', 'с чего начать в Google Ads', 'launch Google ads', 'start a Google campaign', 'Google Ads for <product>', or is unsure which google-* skill fits."
argument-hint: "[launch|audit|bad-day|keywords|tracking|copy|pmax|remarketing|economics|landing] <product, market or request>"
---

# Google start — sort the request, route it, run the launch pipeline

The front door of the Google side of `sattva-ads`. Each request gets exactly one route, confirmed once; a launch then runs as a chain of gated steps, each naming the skill it calls and the file it leaves behind. The gates, their pass conditions, the approval gate, the paused build checklist and the stop rule live in [google-launch-pipeline](../google-campaign-builder/references/google-launch-pipeline.md); this skill drives them in order and keeps the status.

**Client profile.** Read `~/.claude/sattva-ads/profile.md` if it exists (template: `profiles/example.md` in the plugin): approver and work folder (`## Business`), sites with language URLs and claim risk (`## Sites`), Google assets (`## Google`), CRM fields (`## CRM`), restricted wording (`## Compliance`), `## Owner decisions` and `## Owner rules` (they override every default here). Missing field → ask for just that field; never guess.

**Output rendering.** Templates show structure only: render them as Markdown (headings, tables, **bold**), never inside a code block.
**Next step (mandatory).** Finish every answer with a `Next:` line that names the step in a few words, followed by the exact command alone in a fenced code block **without a language tag** (never ```bash — `/sattva-ads:*` is not a shell command). Nothing runs now → `Next: nothing now — waiting for <event>` with the later command in the block. Never finish on a caveat or an open question.
**Menu at the end of a stage.** When several next steps make sense, show the status table, then one AskUserQuestion menu: 2–4 options, the recommended one first and marked `(Recommended)`, `Stop here` last. An option that continues inside the plugin runs immediately (read `${CLAUDE_SKILL_DIR}/../<skill>/SKILL.md` and follow it); anything that spends money or needs a person outside the chat becomes the `Next:` command instead. No AskUserQuestion (`claude -p`, CI) → skip the menu; the `Next:` line still closes the answer.
**Status markers:** ✅ done · ⚠️ partial / assumption · ❌ missing / fail · ⏸️ BLOCKED · 🔄 in progress · ⏳ pending; gates 🟢 pass · 🟡 warn · 🔴 fail.
**File links.** When the work folder sits outside the session folder, give its paths as plain absolute text.

## 1. Sort the request and confirm the route (once)

| Request | Route |
|---|---|
| Launch a new Google campaign, or "what do I start with" for a product | **Launch** — pipeline §2 |
| Do the numbers allow advertising; allowed CPC; budget | [google-campaign-builder](../google-campaign-builder/SKILL.md) workflow B |
| Check a landing page before spend | google-campaign-builder workflow F |
| Which campaign type / bid strategy; move to Smart Bidding; scale | google-campaign-builder workflows C / D / E |
| Keywords, match types, negatives, search terms | [google-keywords](../google-keywords/SKILL.md) |
| Conversions, Google tag / GTM, enhanced conversions, offline import, GA4 | [google-tracking-ga4](../google-tracking-ga4/SKILL.md) |
| Ad copy, assets, images, video scripts, disapproved ad, policy | [google-ads-copy](../google-ads-copy/SKILL.md) |
| Performance Max, AI Max | [google-pmax](../google-pmax/SKILL.md) |
| Remarketing, Customer Match, Demand Gen, YouTube | [google-remarketing](../google-remarketing/SKILL.md) |
| Audit an account, results dropped, "bad day", control-day check | [google-ads-audit](../google-ads-audit/SKILL.md) |
| Meta (Facebook / Instagram) or both platforms | the plugin's Meta entry [meta-start](../meta-start/SKILL.md); for "both", each platform runs its own launch and folder, sharing the CRM fields |

Ask once via AskUserQuestion: `Route: <route> — <one-line reason>` (recommended first, alternatives, `Stop here`), then run that route's skill. Request unclear → recommend Launch only when a product and a market are both named; otherwise ask which product.

## 2. Launch pipeline (gated)

**Defaults** (profile overrides win): one launch = **1 product × 1 market** with its own folder, further pairs one after another [RULE] · one **approver** — named in the profile, ask once if none — signs off both the plan and the activation [RULE] · `plan.md` in the owner's language, ad copy in the market language [RULE]. **Nothing is published, enabled or paid for without the approver's explicit yes in chat.**

| # | Step | Uses | Artifact · gate |
|---|---|---|---|
| 0 | **Work folder** `<work folder>/<YYYY-MM-DD>-<product>-<market>-google/` (default `./ads/`), names by §2a. Look for an existing launch first (§2a); create the folder right after the route is confirmed | — | folder |
| 1 | **Decision interview** in rounds — §3 | pipeline §2 (question list) | confirmed D# list → head of `plan.md` |
| 2 | **Unit economics**: profit per sale → allowed cost per sale → per lead → allowed CPC; traffic-light verdict | google-campaign-builder workflow B | verdict in `plan.md` · 🔴 = stop |
| 3 | **Tracking gate**: primary conversion = qualified lead, import path | google-tracking-ga4 workflow C | gate report · 🔴 = no spend |
| 4 | **Landing-page check** in the market language | [google-landing-check](../google-campaign-builder/references/google-landing-check.md) | verdict + top fixes · 🔴 = no spend |
| 5 | **Type and architecture**: brand first, tight non-brand Search; AI Max off at creation | [google-campaign-types](../google-campaign-builder/references/google-campaign-types.md) | campaigns + ad groups in `plan.md` |
| 6 | **Keywords and negatives**, bids ≤ allowed CPC; keyword data and seeds from the site's SEO tool reused when it has them | google-keywords | keyword map, negative lists |
| 7 | **Geo, budget, bidding** — budget written by the approver, never proposed by the skill [RULE] | [google-geo-bidding-scaling](../google-campaign-builder/references/google-geo-bidding-scaling.md) | rows in `plan.md` |
| 8 | **Launch plan**, every row with its source | [google-launch-plan-template](../google-campaign-builder/references/google-launch-plan-template.md) | `plan.md` |
| 9 | **Copy and assets** in the market language + policy check | google-ads-copy | copy rows in `plan.md` |
| 10 | **Approval gate**: the approver writes the exact words **"approve plan"**. "OK", "looks good", "build it" or any other wording is not approval: ask again for the exact words; nothing after step 10 runs | pipeline §3 | date in `plan.md` |
| 11 | **Paused build**: manual checklist (the official MCP cannot create campaigns [GOOGLE:DEV-MCP]); every campaign name into `launch-log.md` at once | pipeline §4 | ticked checklist in `launch-log.md` |
| 12 | **Activation**: a separate yes that **names the daily amount**. A yes without the amount → ask for the amount; nothing is enabled. After the yes, in the same answer: the activation row in `launch-log.md`, then the control-day dates (day 1, day 7, day 14–30, monthly) as calendar dates both in the chat and in `launch-log.md` | — | `launch-log.md` |
| 13 | **Control days** 1 / 7 / 14–30 / monthly; stop rule is a proposal, never automatic | google-ads-audit, pipeline §5 | dates + results in `launch-log.md` |

`google-pmax` and `google-remarketing` join only after their own gates pass, as a later pass through this pipeline [RULE].

### 2a. Work folder: names, finding, resuming

- **Names:** `<product>` and `<market>` are slugs — lowercase Latin letters, digits and hyphens. `<market>` is the country name in English (`poland`, `germany`), never an ISO code or a local name; countries sharing a language are joined with hyphens (`germany-austria`). The same product and market always give the same slug.
- **Find before creating:** search for files, not folders (a file pattern does not match a folder): `<work folder>/*-<product>-<market>-google/launch-log.md` and `…/plan.md`, then `<work folder>/*-<product>-*-google/plan.md` for an older market spelling. A hit on the exact product and market → resume it without asking (below). A hit only through the older-spelling pattern, or several hits → show them and ask which one to resume or whether to start a new folder. Never create a second folder next to a hit without the owner's answer.
- **Resume:** read `plan.md` and `launch-log.md`, show the status table, continue at the first step that is not ✅; the interview is not restarted.
- **Never overwrite:** an existing `plan.md` is read and edited in place; `launch-log.md` is append-only. A new file never replaces an existing one of the same name.

**Gates.** A 🔴 or ⏸️ step halts the pipeline there: say what is missing and who supplies it. Later steps that do not depend on it may be prepared, but nothing is built. Running `/sattva-ads:google-start launch …` again for the same product and market resumes that folder at the first step that is not ✅; other hits follow §2a.

## 3. Decision interview (step 1) — in rounds, until nothing is open

**Facts first, never asked:** the profile (`## Sites`, `## Google`, `## CRM`, `## Compliance`); the landing page and its language versions, fetched with the session's web tools and dated; earlier work folders for the same product; the account read-only when the official Google Ads MCP is connected — campaigns running, conversions in the last 30 days, auto-apply, shared negative lists [GOOGLE:DEV-MCP]. A fact you cannot reach is asked only if the owner knows it; otherwise ⏸️ with who can check it.

**Areas** — the eleven blocks of pipeline §2: goal, product × market, buyer, offer, economics, budget, account, brand, geography, compliance, done. Each closes with a `D<n>` or `n/a (owner)`.

**Rounds of at most 8 questions** — a hard limit; more open decisions wait for the next round. Ask only on decisions whose prerequisites are closed. Plain Markdown, one blank line between questions:

> **Q1 · <decision>** — <question; options a) / b)>
> ➡️ Recommended: **<answer>** — <why, with tag or fact>

**Every question carries its own `➡️ Recommended:` line — no exceptions**, in every round; no clear pick → recommend the safer option and say why. A question without that line is not sent.

Use AskUserQuestion only for a round of ≤ 4 questions with discrete options. Never ask an answered decision again; an answer that contradicts a closed decision → re-ask that one first. **Never widen the scope:** no product, market, campaign type, network or budget the owner did not name; bigger ideas go under the heading `Out of scope — later?`, word for word. This holds when the owner asks for it too ("add Germany and Performance Max as well"): another market is its own launch, PMax / remarketing a later pass — they are listed under that heading in the chat and in `plan.md`, never written as a `D<n>` of this launch. **Never compute, estimate or show a budget amount, a minimum or a range** — the approver writes the budget. Edge-case pass before closing: leads outside working hours or in a language nobody speaks; a form that breaks; overspend (one day may reach 2 × the daily budget [GOOGLE:HC-1704443]); a disapproved ad; leads not reaching the CRM.

**Close only when nothing is open:** each of the 11 areas has a `D<n>` the owner answered or an `n/a (owner)` the owner said. An area not yet discussed, a ❌ in the coverage table, or a default the owner did not state ("you did not object") → another round on just those areas, not the close.

**Close — three blocks in the chat, all required, in this order, before asking for confirmation:**
1. coverage table: each of the 11 areas → its D# or `n/a (owner)`;
2. the decision table `D# | Decision | Answer`;
3. `Open:` and `Facts used:` with their sources.

Then ask for **explicit confirmation** of the whole list. Nothing acts on unconfirmed decisions, and the D-list is written into `plan.md` only after the owner's yes; a list shown only in a file does not count. A choice that should outlive this launch → `Proposed for the profile:` as ready lines `- D<n> | <decision> | <YYYY-MM-DD>`; the owner saves them, this skill never writes the profile.

## 4. Status table (show at every stop)

| Step | Artifact | Status |
|---|---|---|
| 0 Folder | <work folder>/<…>-google/ | ✅ |
| 1 Interview | D1…Dn | ✅ / 🔄 |
| 2 Economics | verdict 🟢/🟡/🔴 | … |
| 3 Tracking | gate report | … |
| 4 Landing | verdict | … |
| 5 Type | plan.md §campaigns | … |
| 6 Keywords | keyword map | … |
| 7 Geo / budget / bidding | plan.md | … |
| 8 Plan | plan.md | … |
| 9 Copy | plan.md §ads | … |
| 10 Approval | "approve plan" | … |
| 11 Build | launch-log.md (paused) | … |
| 12 Activation | yes + daily amount | … |
| 13 Control days | dates | … |

Then the menu and the `Next:` line, for example:

Next: unit-economics gate
```
/sattva-ads:google-campaign-builder economics <work folder>/<YYYY-MM-DD>-<product>-<market>-google
```

## Rules

- Never invent prices, rates, CPCs, volumes, IDs, URLs or claims; unknown → `{placeholder}` + ⏸️ with the question.
- Facts are looked up; decisions belong to the approver.
- Every interview question has its `➡️ Recommended:` line; the interview closes only when all 11 areas have an owner's `D<n>` or `n/a (owner)`.
- Only the exact words "approve plan" approve the plan; only a yes that names the daily amount enables spend. Any other wording → ask again.
- Never compute, propose or show a budget amount, minimum or range [RULE].
- Never overwrite an existing `plan.md` or `launch-log.md`; `launch-log.md` is append-only [RULE].
- Nothing is published before "approve plan"; everything stays paused or unpublished; activation and every budget, bid, geo or keyword change need their own explicit yes [RULE].
- Never delete campaigns, ads, keywords, audiences or conversions; pause instead [RULE].
- Never store raw CRM exports in the work folder [RULE].
- Google facts carry `[GOOGLE:…]` tags (tag → URL in [google-source-map](../google-ads-audit/references/google-source-map.md)); own heuristics carry `[RULE]`.

**Neighbour skills:** [google-campaign-builder](../google-campaign-builder/SKILL.md) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) · [google-keywords](../google-keywords/SKILL.md) · [google-ads-copy](../google-ads-copy/SKILL.md) · [google-pmax](../google-pmax/SKILL.md) · [google-remarketing](../google-remarketing/SKILL.md) · [google-ads-audit](../google-ads-audit/SKILL.md) · [meta-start](../meta-start/SKILL.md) (Meta side)
