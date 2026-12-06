---
name: meta-campaign-builder
description: "Turns launch decisions, a product brief, a creatives inventory, an audience plan and the site's tracking status into one approvable Meta launch plan (plan.md) for a lead-generation campaign: objective, lead route, performance goal, format mix, audiences, structure, names and budget, each field with its source and Meta Ads MCP tool. After explicit approval it creates the objects PAUSED, or hands over an Ads Manager checklist. Use when the user asks to plan or build a campaign, fill in campaign / ad set / ad settings, check which formats the creatives support, inventory a creatives folder, or turn decisions into a launch plan. Usually step 6 of meta-start."
argument-hint: "[plan|inventory <folder>|build] <work folder or product, market>"
---

# Meta campaign builder (plan.md → PAUSED objects)

**What it does.** Produces one `plan.md` in which every Campaign / Ad set / Ad / Form field has a value, a source and a status, so the approver signs off something concrete — then builds exactly that, paused.

**Use for:** a launch plan from launch decisions + brief · creatives inventory (script) · format mix · structure, names, budgets · MCP build of an approved plan · manual Ads Manager checklist.
**Not for:** choosing the lead route from scratch (`meta-lead-gen`), building and hashing audience lists (`meta-audiences-crm`), pixel checks (`meta-tracking`), writing copy (`meta-creative`), judging live results (`meta-ads-audit`). Whole launch from the start: `meta-start`.

**Client profile.** Read `~/.claude/sattva-ads/profile.md` when it exists (template: `profiles/example.md` in the plugin): approver (`## Business` → Approver), work folder (`## Business` → Work folder; default `./ads/<YYYY-MM-DD>-<product>-<market>/`), brief/plan language, sites (`## Sites`), Meta assets (`## Meta`), CRM fields (`## CRM`). A field that is missing → ask the user; never guess.
**Defaults.** The plugin defaults DF-1…DF-16 are listed in [DECISION-RULES](references/DECISION-RULES.md) §0 (one product × one market per launch, single approver, everything PAUSED, end card on every video, day-7 stop rule …). Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.

**Status markers** in chat: ✅ ready · ⚠️ assumption / partial · ❌ wrong · ⏸️ BLOCKED · 🔄 in progress · ⏳ pending.

## Inputs

1. **Launch decisions D1…Dn** from `meta-grill` (goal, product, market, buyer and offer, route, qualification, budget, creatives folder, audiences, tracking, compliance, done).
2. **`brief.md`** — [PRODUCT-BRIEF-TEMPLATE](references/PRODUCT-BRIEF-TEMPLATE.md); daily budget and target CPQL are entered by the approver, never by the agent (DF-16).
3. **`creatives.md` + `creatives.json`** — written by the script below.
4. **Audience plan** — output of `meta-audiences-crm` from the CRM **CSV export** (product × status × country): seed counts, exclusions of the product's open leads and customers, EU consent (DR-5.4, 5.7, 5.8). The raw CSV is never copied into the work folder.
5. **Tracking status** of the landing site — profile `## Sites` or a fresh `meta-tracking` result (Verified / Partial / Unknown / Missing / Restricted, dated).

An input is missing → its dependent rows get ⏸️ with the question from [DECISION-RULES](references/DECISION-RULES.md) §8. Numbers are never estimated.

## Creatives inventory (script)

```
python "${CLAUDE_SKILL_DIR}/scripts/creative_inventory.py" "<creatives folder>" --out "<work folder>"
```

Walks the folder recursively and reads every image and video with `ffprobe` (FFmpeg on PATH; plain Python 3, standard library); the creatives are never changed. Writes `creatives.json` + `creatives.md`: name, type, W×H, ratio (9:16, 4:5, 1:1, 16:9, 1.91:1, 2:3, other; 3% tolerance), length, MB, codec, fit for Feed and for Stories/Reels, limit problems, and gaps (no 9:16 video, no Feed asset, fewer than 6 assets, low resolution, over limits, carousel possible). For every video it also saves the final frame as `<name>.lastframe.png` in `--out`, marked `end_card_check: pending visual check` — **open each frame** and set ✅ / ❌: every video has to close on a CTA end card (pointer + action text in the ad language), DF-8 / DR-4.9. `--selftest` tests the logic without any media. If ffprobe or ffmpeg is missing the script stops with an install hint — report that; never infer sizes from file names.

## Workflow

1. **Gather** the five inputs and **read the ad account through the MCP** (read-only) for active campaigns and overlapping audiences — ask the user only if the MCP is not connected (DR-6.7). Show what is ✅ and what is ⏸️.
2. **Decide** with [DECISION-RULES](references/DECISION-RULES.md): objective §1 → route by tracking §2 → performance goal §3 → formats from `creatives.md` §4 → audiences §5 → structure, budget, names §6 → languages §7. Every choice cites its `DR-x.y` and tag.
3. **Write `plan.md`** (in the brief/plan language, DF-3) from [LAUNCH-PLAN-TEMPLATE](references/LAUNCH-PLAN-TEMPLATE.md): one campaign for the product × market, one ad set per audience, about 6 ads per ad set, a form block when the route is an instant form, tracking, creative gaps with a brief per missing asset (made with [meta-creative-production](../meta-creative-production/SKILL.md) from real footage), and the review schedule. Worked example: [launch-plan-example](examples/launch-plan-example.md).
4. **Copy slots**: leave primary texts and headlines to `meta-creative` (step 7 of `meta-start`), then paste its compliant copy and review verdicts into the Ad rows.
5. **Pre-launch check**: [CHECKLISTS](../meta-ads-audit/references/CHECKLISTS.md) §1 against plan.md; every row ✅ or a ⚠️ the approver has accepted.
6. **Approval gate**: show the plan summary and ask the approver (profile `## Business` → Approver; ask if none) for the exact words **"approve plan"**. Any other reply means not approved. Record the date in plan.md.
7. **Build** — only after approval, see below.
8. **After launch**: reviews on days 3 / 5 / 7 with `meta-ads-audit`; day-7 stop rule (spend ≥ 3 × target CPQL with 0 qualified → propose a pause), DR-6.9. Rejected ad → reason → fix with `meta-creative` → resubmit only after the approver's yes (DR-6.10).

## Build

**Official Meta Ads MCP connected** (setup: [meta-ads-audit SKILL](../meta-ads-audit/SKILL.md) → "Live data"):
0. Connection: a Meta app inside the client's business portfolio (profile `## Meta`); access to the ad account is granted by the portfolio owner.
1. List the server's tools first and map every plan row to a real tool and parameter. A tool or parameter that is not listed → that row ⏸️; never improvise.
2. Read IDs: `ads_get_ad_accounts`, `ads_get_user_pages`.
3. Create in this order: `ads_create_campaign` → `ads_create_ad_set` → assets via `ads_create_upload_url` (image ≤ 30 MiB, video ≤ 500 MiB [META:DEV-ads-mcp-tools-catalog]) → `ads_create_creative` → `ads_get_ad_preview` → `ads_create_ad`. Every object is created **PAUSED** [META:DEV-ads-mcp-tools-ad-creation]; use draft mode where it is offered [META:HC-1456422242197840]. Write each new ID to `launch-log.md` **straight away**. On a failure, stop; a rerun reads the log and continues — it never re-creates or deletes, and everything stays PAUSED (DR-6.8).
4. Instant forms: the MCP has no form tool — the approver (or whoever they name) builds the form in Ads Manager from the Form block and returns the form ID.
5. **Never call `ads_activate_entity`, and never change a budget, status, targeting or audience, without the approver's separate explicit yes in chat for that exact change.** Approving the plan does not approve activation; the activation yes must state the daily amount (DF-12). Suggest MCP server rules that block `edit_status` and cap `edit_budget` [META:DEV-ads-mcp-rules].

**No MCP:** output the manual Ads Manager checklist — plan.md rows in build order (campaign → ad set → form → ads), each a checkbox with the exact value, ending with "leave everything off / paused; publish only when you decide".

## Output

`<work folder>/plan.md` (from the template), and in chat: the pipeline status table, ⏸️ rows with their questions, creative gaps, and after a build the created IDs (all PAUSED).

## Rules

- Never invent numbers (budget, CPL, seed counts, prices), IDs, URLs or claims: take them from D#, the brief, the profile, script output — or write `{placeholder}` + ⏸️.
- Meta facts carry `[META:…]` tags (tag → URL only in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md)); own practice is `[RULE]`; rules are cited as `DR-x.y`, defaults as `DF-n`.
- Nothing is created before the approver's "approve plan"; everything is created PAUSED; activation needs the approver's explicit yes stating the amount.
- PII: the raw CSV never enters the work folder; the hashed file is deleted right after upload; logs hold counts only. EU contacts only with recorded marketing consent (DR-5.7, DR-5.8).
- Website route only for a site with tracking Verified and a page in the market language; otherwise instant form / WhatsApp, another site, or ⏸️ (DR-2.x).
- No health or condition words in names, forms, `tracking_parameters` or audiences.
- Never edit the creatives or the sites; report gaps instead.

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-grill](../meta-grill/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md) · [meta-creative](../meta-creative/SKILL.md) · [meta-creative-production](../meta-creative-production/SKILL.md)

## Files

- `references/DECISION-RULES.md` — plugin defaults DF-1…DF-16 (§0) and tagged rules: objective, route by tracking, goal, format mix, audience, structure/budget/names, languages, missing inputs
- `references/LAUNCH-PLAN-TEMPLATE.md` — plan.md skeleton: field · value · source · MCP tool & parameter · status
- `references/PRODUCT-BRIEF-TEMPLATE.md` — brief.md skeleton
- `scripts/creative_inventory.py` — creatives inventory (ffprobe), `--selftest`
- `examples/launch-plan-example.md` — fictional Northwind RollPro launch, Poland, instant form route
