---
name: google-pmax
description: "Decides whether a high-ticket B2B lead-generation account should run Performance Max or AI Max for Search at all, and if so designs, tests and reviews them: a go / not-yet gate (default for long-cycle B2B: not before offline-imported qualified-lead conversions with enough volume and a trained Search account), prerequisites, campaign settings, asset groups and assets, audience signals and search themes, campaign-level negatives and brand exclusions, final URL controls, placement exclusions and content suitability, channel prioritization, budget and bidding (Target CPA / Target ROAS, names as of June 2026), a PMax-vs-Search test design (Uplift experiment), the channel and search-terms reports, lead-quality traps (spam leads, cheap Display and YouTube inventory, cannibalised brand and Search traffic), and AI Max settings (search term matching, text customization, final URL expansion, effect on pinned text) with when to keep each off. Use when the user asks whether to launch Performance Max, how to set up asset groups, audience signals or search themes, how to add negatives or brand exclusions to PMax, why PMax brings junk leads, how to read the channel or search terms report, how to test PMax against Search, or whether to turn on AI Max, or says 'запустить Performance Max', 'стоит ли PMax', 'группы ассетов', 'сигналы аудитории', 'поисковые темы', 'минус-слова в PMax', 'исключение бренда', 'PMax льёт мусорные лиды', 'отчёт по каналам PMax', 'включить AI Max', 'расширение конечного URL', 'PMax против поиска'."
argument-hint: "[gate|build|signals|negatives|review|test|ai-max] <account data, campaign export or question>"
---

# Google Performance Max and AI Max (high-ticket B2B leads)

**Purpose.** Keep Google's most automated options away from an account until they can only learn from qualified leads, then let them in as a measured, reversible test. Output: a gate verdict with the missing prerequisites, a PMax build plan (settings, asset groups, signals, negatives), an AI Max test plan, or a review with paste-ready negatives and a keep / fix / pause verdict.

**Use for:** "should we run PMax / AI Max" · prerequisites · PMax settings, asset groups, assets, audience signals, search themes · PMax negatives, brand exclusions, final URL controls · PMax budget and bidding · PMax vs Search test · channel, search-terms and lead-quality review · AI Max search term matching, text customization, final URL expansion.
**Not for:** first launch, unit economics, Search bidding ladder (`google-campaign-builder`) · Search keywords, negatives and search terms outside PMax (`google-keywords`) · conversion and offline-import setup (`google-tracking-ga4`) · remarketing, Demand Gen, Customer Match lists (`google-remarketing`) · asset and ad copy, policy wording (`google-ads-copy`) · whole-account audit (`google-ads-audit`). The skill never logs into Google Ads and never builds or activates anything: it writes the plan, a person applies it, paused.

## Stance

Google designs PMax and AI Max to find conversions wherever they are and turns most of their expansion on by default: Final URL expansion is on in new PMax campaigns [GOOGLE:HC-14337539], and new Search campaigns are created with AI Max on [GOOGLE:HC-15909989]. Both must be unticked at creation. For a long-cycle B2B advertiser that is a risk, not a feature: the system optimises toward whatever is counted as a conversion, and the cheapest "conversions" across Display, YouTube and Discover are junk form fills [RULE]. So this skill is sceptical by default and states Google's official mechanics next to every heuristic; the owner decides.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## CRM`, `## Compliance`). Missing field → ask; the dependent check is "not assessable" (⏸️), never estimated. Owner decisions (D<n>) and rules (R<n>) override the defaults here.

1. Primary conversion action(s): name, source (website / import), primary or secondary, account-default or campaign-specific; offline-import start date and upload frequency (`## Google`).
2. Last 30 and 90 days per campaign: cost, primary conversions, qualified leads, CPQL, bid strategy and date of last change, "limited by budget" status.
3. Target / allowed cost per qualified lead and the monthly budget the owner can risk on a test (`## Business`, `google-campaign-builder` unit economics).
4. CRM view of leads by source: lead → qualified rate and junk/spam share, per campaign (aggregated counts only, never raw exports).
5. Health/claim risk per site and restricted wording (`## Sites`, `## Compliance`) — decides which signals and text automation are allowed.
6. For a review: PMax channel performance report, search terms report / insights, asset group report, negative lists and brand lists applied (CSV or screenshots, with date range).

## Workflows

**A. Gate: should we run PMax / AI Max at all** — [google-pmax-gate](references/google-pmax-gate.md)
1. What each product does (Google mechanics) — §1. 2. Run the gate checks, verdict 🟢 / 🟡 / 🔴 — §2. 3. Missing prerequisites → owner list with hand-offs — §3. Verdict 🔴 = stop here.

**B. Build a PMax plan** (gate 🟢 only) — [google-pmax-build](references/google-pmax-build.md)
1. Campaign settings — §1. 2. Asset groups and landing pages — §2. 3. Assets (copy from `google-ads-copy`) — §3. 4. Audience signals — §4. 5. Search themes — §5. 6. Negatives, brand exclusions, placement and channel controls — §6. 7. Lead-quality defences — §7. 8. Budget and bidding — gate §4. 9. Paused build checklist — build §8; owner approval before activation.

**C. Test PMax against Search** — gate §5 (design, duration, success criteria) and §6 (stop rules).

**D. Review a running PMax** — [google-pmax-reports](references/google-pmax-reports.md)
1. Cadence — §1. 2. Channel report — §2. 3. Search terms → negatives / brand exclusions — §3. 4. Lead quality by source — §4. 5. Cannibalisation check — §5. 6. Verdict and change log — §6.

**E. AI Max for Search** — [google-ai-max](references/google-ai-max.md)
1. Settings and controls (Google) — §1. 2. When to keep each feature off — §2. 3. Gate — §3. 4. Test design — §4. 5. Review and rollback — §5.

Worked example: [examples/pmax-gate-example.md](examples/pmax-gate-example.md).

## Output format

Render as Markdown (no code blocks around tables). Plans in the owner's language; assets, negatives and search themes in the market language.
- **Gate:** `Check | Evidence (source, date range) | Threshold | Status ✅/⚠️/❌/⏸️` → `PMax gate: 🟢 test | 🟡 fix first | 🔴 not now` → missing prerequisites with owner skill → re-check date.
- **Build plan:** settings table `Setting | Value | Why | Source` → asset groups `Asset group | Product × market × language | Final URL | Signals | Search themes` → negatives/brand lists → budget and bid strategy → test design → paused checklist.
- **Review:** period → channel table → Block A paste-ready negatives / brand exclusions → Block B borderline → lead quality by source → verdict `keep | fix | pause` with one next change → change-log line.

## Rules

- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Not in the docs sheet → "(not verified in Google docs)".
- Precedence: Google docs for how PMax and AI Max work; `[RULE]` for when we allow them. Google turns Final URL expansion (PMax) and AI Max (new Search campaigns) on by default and treats audience signals as suggestions [GOOGLE:HC-14337539] [GOOGLE:HC-15909989] [GOOGLE:HC-14587068]; this skill keeps both products off until the gate is 🟢, and checks old campaigns too [RULE].
- PMax or AI Max only bid on a CRM-qualified lead imported offline, never on a raw form submit, call click or page view [RULE] [GOOGLE:HC-11461796].
- Judge PMax by qualified leads and cost per qualified lead at campaign and account level, never by PMax-reported conversions, clicks, CTR or Optimization Score; Google itself warns that channel-level ROI can mislead and says to judge campaign ROI [GOOGLE:HC-16279166] [RULE].
- Brand traffic stays in the Search brand campaign: exact brand keywords there and brand exclusions in PMax [GOOGLE:HC-7478529] [GOOGLE:HC-14505308] [RULE].
- Cheap Display / YouTube inventory is limited by account-level placement exclusions, excluded content keywords, channel prioritization (Display and search partners only) and the conversion definition, not by negatives [GOOGLE:HC-14587068] [GOOGLE:HC-18385152] [RULE].
- Health-risk products: no advertiser-curated audience signals and no automated text without a policy check — advertiser-curated audiences are not allowed for ads in the "Health" sensitive category [GOOGLE:POL-16701855]; custom segments with sensitive creative or landing pages can serve only in Display, other campaigns with them "won't be eligible to serve" [GOOGLE:POL-16701855]; health claims fall under [GOOGLE:POL-176031] [GOOGLE:POL-15936857] [RULE].
- Auto-apply recommendations stay off; Optimization Score is a setup estimate, not a performance KPI [GOOGLE:HC-10279006] [GOOGLE:HC-9061546] [RULE].
- The account owner approves every activation and every spend change; build everything paused; one change at a time, budget or target steps ≤ 20 %; never delete campaigns, asset groups, assets, audiences or conversions — pause them [RULE].
- One launch = one product × one market; never store raw CRM exports with campaign files [RULE].

## Live data (optional)

The official Google Ads MCP server can read campaigns, asset groups, search terms and metrics via GAQL; its only write tools cover assets and labels [GOOGLE:DEV-MCP]. Keep it read-only (setup in `google-ads-audit`); every setting change is made by a person. Record the date range of every number pulled.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (type choice, Search ladder, budgets) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (qualified-lead import the gate depends on) · [google-keywords](../google-keywords/SKILL.md) (Search side, exact keywords, shared negatives) · [google-ads-copy](../google-ads-copy/SKILL.md) (asset text, images, video, policy) · [google-remarketing](../google-remarketing/SKILL.md) (audience lists, Demand Gen) · [google-ads-audit](../google-ads-audit/SKILL.md) (account audit, source map)

## Files

- `references/google-pmax-gate.md` — PMax and AI Max mechanics, the gate, prerequisites, budget and bidding, PMax vs Search test, stop rules
- `references/google-pmax-build.md` — settings, asset groups, assets, audience signals, search themes, negatives and brand exclusions, lead-quality defences, paused build checklist
- `references/google-pmax-reports.md` — review cadence, channel report, search terms, lead quality by source, cannibalisation, verdict and change log
- `references/google-ai-max.md` — AI Max features and controls, when to keep them off, gate, test design, review and rollback
- `examples/pmax-gate-example.md` — illustrative gate verdict and test plan for a fictional advertiser
