---
name: meta-start
description: "Entry point for any paid-ads task on Meta or Google Ads (Search, Performance Max, remarketing, YouTube via the google-* skills): sorts the request into one route and runs it — a new campaign launch (gated pipeline: decision interview, product brief, tracking gate, creatives inventory, CRM audiences, launch plan, copy, approval, PAUSED build, day 3/5/7 reviews), an account audit, a bad-day diagnosis, CRM audiences, a tracking check, copy review, creative production (renders with a CTA end card) or lead-route design. Use first when the user says 'launch ads', 'start a campaign', 'run Facebook/Instagram ads for <product>', 'запусти рекламу', 'запусти Google Ads', 'Google реклама', 'launch Google ads', 'с чего начать', 'what do I start with', or is unsure which sattva-ads skill fits."
argument-hint: "[launch|audit|bad-day|audiences|tracking|creative|lead-route] <product, market or request>"
---

# Meta start — sort the request, route it, run the launch pipeline

The front door of the `sattva-ads` family. Each request gets exactly one route, confirmed once; a launch then runs as a chain of gated steps, and every step names the skill it calls and the file it leaves behind.

**Client profile.** Read `~/.claude/sattva-ads/profile.md` if it exists (template: `profiles/example.md` in the plugin). From it: the approver (`## Business` → Approver), the work folder (`## Business` → Work folder; default `./ads/<YYYY-MM-DD>-<product>-<market>/`), the brief/plan language, the sites with their language URLs, tracking status and claim risk (`## Sites`), Meta assets (`## Meta`), CRM fields (`## CRM`), compliance wording (`## Compliance`). No profile or a missing field → ask the user for just that field; never guess.
**Defaults.** The plugin defaults DF-1…DF-16 are listed in [DECISION-RULES](../meta-campaign-builder/references/DECISION-RULES.md) §0. Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.

**Output rendering.** Templates show structure only: render them as Markdown (headings, tables, **bold**), never inside a code block.
**Next step (mandatory).** Finish every answer with a `Next:` line that names the step in a few words, followed by the exact command alone in a fenced code block **without a language tag** (never ```bash — `/sattva-ads:*` is not a shell command). If nothing runs now → `Next: nothing now — waiting for <event>` with the later command in the block. Never finish on a caveat or an open question.
**Menu at the end of a stage.** When several next steps make sense, close with one AskUserQuestion menu: 2–4 options, the recommended one first and marked `(Recommended)`, `Stop here` last. Show the status table first, then ask. An option that continues inside this skill runs immediately (read `${CLAUDE_SKILL_DIR}/../<skill>/SKILL.md` and follow it); anything that spends money or needs a person outside the chat becomes the `Next:` command instead. No AskUserQuestion available (`claude -p`, CI) → skip the menu; the `Next:` line still closes the answer.
**Status markers:** ✅ done · ⚠️ partial / assumption · ❌ missing / fail · ⏸️ BLOCKED · 🔄 in progress · ⏳ pending; gates 🟢 pass · 🟡 warn · 🔴 fail.
**File links.** When the work folder sits outside the session folder, give its paths as plain absolute text, not as links or backticked paths.

## 1. Sort the request and confirm the route (once)

**Step 0 — platform.** Ask once: Meta, Google or both? Default from the profile `## Owner decisions` if set.
- **Meta** → the Meta routes in the table below.
- **Google** → route by intent: launch / campaign type / budget / bidding / scaling → [google-campaign-builder](../google-campaign-builder/SKILL.md) (owns the Google launch pipeline); keywords / negatives / search terms → [google-keywords](../google-keywords/SKILL.md); Performance Max / AI Max → [google-pmax](../google-pmax/SKILL.md); conversions / GTM / offline import / GA4 → [google-tracking-ga4](../google-tracking-ga4/SKILL.md); remarketing / audiences / Customer Match / YouTube → [google-remarketing](../google-remarketing/SKILL.md); ad copy / assets / images / video scripts / policy → [google-ads-copy](../google-ads-copy/SKILL.md); audit / bad day / troubleshooting / post-launch checks → [google-ads-audit](../google-ads-audit/SKILL.md).
- **Both** → run each platform's pipeline as its own launch (one product × one market × one platform per work folder); share the tracking gate and CRM fields; one approval per platform.

| Request | Route |
|---|---|
| Launch a new campaign, or "what do I start with" for a product | **Launch** — pipeline §2 |
| Audit an account or campaign, decide scale / kill | [meta-ads-audit](../meta-ads-audit/SKILL.md) workflow A (B: pick a campaign type) |
| Results dropped, "bad day", should it be switched off? | meta-ads-audit workflow C |
| Audiences, lookalikes or exclusions from the CRM | [meta-audiences-crm](../meta-audiences-crm/SKILL.md) |
| Does the pixel / CAPI work on a site | [meta-tracking](../meta-tracking/SKILL.md) |
| Write or review copy, a creative brief, a rejected ad | [meta-creative](../meta-creative/SKILL.md) |
| Make or render ad videos / static ads, add the end card, resize or localise creatives | [meta-creative-production](../meta-creative-production/SKILL.md) |
| Website vs instant form vs WhatsApp, form questions, CRM loop | [meta-lead-gen](../meta-lead-gen/SKILL.md) |

Ask once via AskUserQuestion: `Route: <route> — <one-line reason>` (recommended first, alternatives, `Stop here`), then run that route's skill. Request unclear → recommend Launch only when a product and a market are both named; otherwise ask which product.

## 2. Launch pipeline (gated)

**Defaults that shape the pipeline** (profile overrides win): one launch = **1 product × 1 market** with its own folder and plan, further pairs one after another (DF-1) · one **approver** — named in the profile, ask if none — signs off both the plan and the activation (DF-2) · `brief.md` and `plan.md` in the profile's brief/plan language, ad copy in the market language (DF-3). **Nothing is launched, activated or paid for without the approver's explicit yes in chat.**

| # | Step | Uses | Artifact · gate |
|---|---|---|---|
| 0 | **Work folder** `<work folder>/<YYYY-MM-DD>-<product>-<market>/` (work folder from the profile, default `./ads/`). Create it; if it already exists, resume from its files and `launch-log.md` | — | folder |
| 1 | **Decision interview** → launch decisions D1…Dn. Reads the ad account through the MCP (read-only) first — active campaigns, audiences — and asks only if it is not connected | [meta-grill](../meta-grill/SKILL.md) | confirmed D# list → header of plan.md |
| 2 | **Product research**: page URL per language, what the product is, buyer, offer and price band, selling points, proof, risky claims, site facts. Fetch the pages with the session's web tools; never invent, mark unknowns. The approver writes the daily budget and target CPQL into it (DF-16) | [PRODUCT-BRIEF-TEMPLATE](../meta-campaign-builder/references/PRODUCT-BRIEF-TEMPLATE.md), profile `## Sites` | `brief.md` · gate: budget + CPQL present, else ⏸️ |
| 3 | **Tracking gate**: website route only when the site's pixel/`Lead` is confirmed **and** a page in the market language exists (DF-7); otherwise an instant form in the market language, WhatsApp, a different site, or ⏸️ until fixed | meta-tracking, DR-2.x | route in plan.md |
| 4 | **Creatives inventory**: run the script on the creatives folder and open every `*.lastframe.png` — **each video has to end on a CTA end card** (pointer + action text in the ad language) (DF-8). List gaps with production briefs; gaps and ❌ end cards are produced from real footage with [meta-creative-production](../meta-creative-production/SKILL.md) after the copy is approved (step 7), then the inventory is re-run | [meta-campaign-builder](../meta-campaign-builder/SKILL.md) script, DR-4.x | `creatives.md` + `creatives.json` · gate: every video end card ✅, else ❌ → brief → meta-creative-production |
| 5 | **Audiences** from the CRM **CSV export** (product × status × country): lookalike or broad (≥ 100 matched seed per country), exclusions of the product's open leads and customers, warm retargeting; EU contacts only with recorded consent; the raw CSV never in the work folder, the hashed file deleted after upload (DF-4, DF-5, DF-6) | meta-audiences-crm, DR-5.x | audience section of plan.md |
| 6 | **Launch plan**, every field with its source and MCP tool | meta-campaign-builder | `plan.md` |
| 7 | **Copy** in the market language (2 primary texts × 4 headlines per ad) + compliance review | meta-creative | into the Ad rows of plan.md |
| 8 | **Approval gate**: the approver writes **"approve plan"** — nothing is created before that | — | date in plan.md |
| 9 | **Build**: MCP connected → list its tools first, check names, create everything **PAUSED**, write each ID to `launch-log.md` immediately; on failure a rerun resumes from the log and never re-creates or deletes (DF-13). Not connected → manual Ads Manager checklist from plan.md. Never `ads_activate_entity`, a budget or a status change without a separate yes **that states the daily amount** (DF-12) | meta-campaign-builder "Build" | IDs in `launch-log.md` |
| 10 | **After launch**: reviews on days 3 / 5 / 7 (7-day windows); day-7 stop rule — spend ≥ 3 × target CPQL with 0 qualified → propose a pause (DF-14); rejected ad → fix via meta-creative, resubmit after the approver's yes (DF-15). Offer a reminder for each date (scheduled task / calendar) only with the user's yes; otherwise list the dates | meta-ads-audit | dates + results in `launch-log.md` |

**Gates.** A ⏸️ step halts the pipeline there: say what is missing and who supplies it. Later steps that do not depend on it may be prepared, but nothing is built. Running `/sattva-ads:meta-start launch …` again on an existing folder resumes at the first step that is not ✅.

## 3. Status table (show at every stop)

| Step | Artifact | Status |
|---|---|---|
| 0 Folder | <work folder>/<…>/ | ✅ |
| 1 Interview | D1…Dn | ✅ / 🔄 |
| 2 Brief | brief.md | … |
| 3 Tracking gate | route | … |
| 4 Creatives | creatives.md (end cards) | … |
| 5 Audiences | plan.md §audiences | … |
| 6 Plan | plan.md | … |
| 7 Copy | plan.md §ads | … |
| 8 Approval | "approve plan" (approver) | … |
| 9 Build | launch-log.md (PAUSED) | … |
| 10 Reviews | day 3 / 5 / 7 dates | … |

Then the menu (recommended next step first, `Stop here` last) and the `Next:` line, for example:

Next: create the launch plan
```
/sattva-ads:meta-campaign-builder plan <work folder>/<YYYY-MM-DD>-<product>-<market>
```

## Rules

- Never invent numbers, IDs, URLs, claims or creatives; unknown → `{placeholder}` + ⏸️ with the question.
- Facts are looked up (profile, pages, MCP account read, script output); decisions belong to the approver.
- Nothing is created before "approve plan"; everything is PAUSED; activation and every budget or status change need their own explicit yes.
- Never delete ads, audiences or creatives; never edit the sites or the creative files.
- PII: no raw CRM CSV in the work folder; hashed files deleted after upload; logs keep counts only.
- Meta facts carry `[META:…]` tags, plugin practice `[RULE]`; tag → URL in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md).

**Neighbour skills:** [meta-grill](../meta-grill/SKILL.md) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)
