---
name: google-keywords
description: "Builds and maintains the Google Ads Search keyword set for high-ticket B2B lead generation: AI-assisted research from seed terms to a semantic core, core high-intent keywords, a pre-launch competitor scan, match types and when each is allowed (broad match only on trained conversion-based Smart Bidding), ad group structure, brand vs non-brand, multi-language keywords per market, keyword status checks (low search volume, auto-pause), the negative-keyword protocol (shared lists, levels, negative match types, diacritic variants, cross-negatives between ad groups and campaigns) and the search-terms review routine (daily in launch week, then weekly, then monthly; privacy-hidden queries), plus how ads in AI Overviews and zero-click searches change keyword choice. Use when the user asks to pick keywords, build a semantic core, structure ad groups, choose or change match types, add broad match or AI Max search term matching, build or review negative keywords, analyse a search terms report, check keyword status or low search volume, separate brand and non-brand traffic, scan competitors before launch, or plan keywords for a new country or language, or says 'подбери ключевые слова', 'собери семантику', 'ключи высокого намерения', 'минус-слова', 'проанализируй поисковые запросы', 'типы соответствия', 'включить широкое соответствие', 'структура групп объявлений', 'кросс-минусовка', 'ключи для новой страны', 'мало поисковых запросов', 'разведка конкурентов'."
argument-hint: "[research|structure|negatives|search-terms|expand] <product, market, keyword list or search terms export>"
---

# Google keywords (high-ticket B2B Search)

**Purpose.** Find the few searches a business buyer types when ready to ask for a quote, match them no wider than the bidding can handle, and keep consumers, job seekers and researchers out before and after launch. Output: a keyword plan, negative lists ready to paste, or a search-terms review with negatives and expansion signals.

**Use for:** seed → semantic core with AI · core high-intent keywords · competitor scan before launch · match types and the broad-match gate · ad group and campaign split for keywords · keyword status after upload · brand vs non-brand · keywords per market and language · negative lists, levels, match types · cross-negatives · search-terms review and cadence · ads in AI Overviews / zero-click effect on keyword choice.
**Not for:** bids, budgets, bid strategy moves and the ROI math (`google-campaign-builder`) · PMax asset groups, search themes and signals (`google-pmax`) · ad copy and policy wording (`google-ads-copy`) · account audit (`google-ads-audit`) · conversion setup (`google-tracking-ga4`) · SEO or visibility in AI answers. The skill never logs into Google Ads or Keyword Planner and never adds keywords itself: it writes the plan, a person applies it.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## Compliance`). Missing field → ask, and mark the dependent check "not assessable". Owner decisions (D<n>) and rules (R<n>) override the defaults below.

1. Product and offer for this launch (one product × one market), landing page per language, buyer types, price band, whether a free first step exists (demo, consultation, quote).
2. **What is not offered**: consumer version, rental, used, repair or parts, training, adjacent services. This list drives the negatives.
3. Markets and languages; brand and product-line names; competitor brands and the owner's decision on bidding on them.
4. Max CPC and target cost per qualified lead from the ROI math (`google-campaign-builder`). Without them, research runs but bid feasibility is "not assessable".
5. Keyword Planner data per market + language, with date and settings: an export the user runs in the Google Ads UI, or an export from an SEO tool that pulls Keyword Planner data (research §3a). An empty result for health-adjacent or very rare terms is a tool limit, not zero demand.
6. Existing account: keyword report with the Status column, search terms report (CSV, columns in [google-search-terms](references/google-search-terms.md) §2), negative lists and where they are applied, campaigns with bid strategy and primary conversions in the last 30 days.
7. Sales vocabulary: words prospects use in first calls and emails (from sales or CRM notes, never raw exports).
8. SEO keyword data, if the site has an SEO tool: the core / target queries of the landing page, Search Console queries the page already gets, and the tool's irrelevant-word list — seeds and negative candidates, research §3a.

## Workflows

**A. Research (seed → semantic core)** — [google-keyword-research](references/google-keyword-research.md)
1. Context, buyer types, not-offered list — §1; optional competitor scan — [google-competitor-scan](references/google-competitor-scan.md). 2. Seeds on intent axes — §2. 3. User runs Keyword Planner per market + language, or supplies an SEO-tool export with Planner data (§3a); stop until the data is back (empty for health or very rare terms → proceed with "no data", not zero) — §3. 4. Filter, cluster, pick core keywords, ask ≤ 5 "can you serve this?" questions — §4. 5. Ads in AI Overviews check — §5. 6. Other languages / markets — §6; health-word check — §7.

**B. Structure and match types** — [google-match-structure](references/google-match-structure.md)
1. Match type per keyword by bidding stage — §1–2. 2. Ad groups by intent — §4. 3. Campaign split, brand vs non-brand — §5–6. 4. After upload: status check (low search volume, auto-pause) — §8. Result: the keyword plan table.

**C. Negatives before launch** — [google-negatives](references/google-negatives.md)
1. Levels and limits — §1–2. 2. Lists by axis, with diacritic variants — §3. 3. Match type per negative — §4. 4. Three tests + owner review — §5. 5. Cross-negatives — §6. 6. Attach plan — §7.

**D. Search-terms review** — [google-search-terms](references/google-search-terms.md)
1. Cadence for the current phase — §1. 2. Export, size, hidden-query check — §2. 3. Analyse (n-grams, classify, tests) — §3–4. 4. Expansion signals — §5. 5. Hand over paste-ready blocks; log what was added — §3.

**E. Expand** — broad match or AI Max search term matching: gate [google-match-structure](references/google-match-structure.md) §2–3 · new market or language: research §6 + new negatives · new ad group from search terms: search-terms §5.

Worked example: [examples/keyword-plan.md](examples/keyword-plan.md).

## Output format

Render as Markdown (no code blocks around tables). Plans in the owner's language; keywords and negatives in the market language.
- **Keyword plan:** `Campaign | Ad group | Keyword | Match | Intent | Avg. monthly searches (market, date) | Top-of-page bid low–high | Note` + "Excluded, and why" + open questions for the owner.
- **Negative lists:** `List | Level | Negative | Match | Axis / reason | Tests 1-2-3` + "Borderline — owner decides".
- **Search-terms review:** period and filter used, plus report total vs campaign total → Block A paste-ready negatives per list → Block B borderline terms → Block C expansion signals (term, clicks, conversions, proposed ad group and match type) → change-log line (date, list, count added).

## Rules

- Never invent search volumes, bids, conversions or match behaviour. Volumes come only from Keyword Planner (directly or through an SEO tool that names Google Ads as its source) or account data, with market and date; AI may propose words, never numbers [RULE].
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Not in the docs sheet → "(not verified in Google docs)".
- Precedence: Google docs for how matching works; `[RULE]` for which match type we allow when. Google recommends broad match with Smart Bidding and makes broad the default [GOOGLE:HC-7478529]; this skill keeps phrase + exact until conversion-based Smart Bidding is trained on qualified leads [RULE].
- Judge keywords and search terms by qualified leads and cost per qualified lead, never by clicks, CTR or Quality Score; Quality Score is a diagnostic, "not an input in the ad auction" and not a KPI [GOOGLE:HC-6167118] [RULE].
- No negative goes live without the three tests and a human read; never import generic negative lists from the internet; never let someone outside the niche prune negatives [RULE].
- Negatives need synonyms, singular/plural and diacritic variants (café ≠ cafe); Google handles casing and misspellings itself [GOOGLE:HC-2453972].
- Planner volume is not split by language and is absent for rare and sensitive terms; "Low search volume" is a keyword status in the account, not a Planner value [GOOGLE:HC-3022575] [GOOGLE:HC-2616014].
- The search terms report hides rare queries for privacy: compare its total with the campaign total before trusting n-gram results [GOOGLE:HC-2472708] [GOOGLE:HC-11127882].
- After a sudden drop in qualified leads, first suspect negatives and keywords changed recently; roll back before anything else [RULE].
- Adding or removing keywords starts a Smart Bidding "Learning" status (up to 7 days; ads keep serving) [GOOGLE:HC-13020501]; batching keyword changes into one weekly change is our method, not a Google requirement [RULE].
- Keep recommendation auto-apply off, including "Add broad match keywords", "Add keywords (Smart bidding)", "Remove non-serving keywords", "Remove conflicting negative keywords", "Expand your reach with Google search partners" (names change; check in the account) [GOOGLE:HC-10279006] [RULE]. Optimization score is Google's "estimate of how well your account is set to perform" [GOOGLE:HC-9061546]; calling it "not a performance KPI" is our view [RULE].
- The account owner approves every activation and every spend change; build everything paused; never delete keywords, ad groups or campaigns — pause them [RULE].
- No health or condition words in keywords unless the owner decides so after a policy check [GOOGLE:POL-176031] [GOOGLE:POL-15936857]; never in campaign, ad group or list names [RULE].
- One launch = one product × one market; plans in the owner's language, keywords and ads in the market language [RULE].

## Live data (optional)

The official Google Ads MCP server can read search terms, keywords and metrics via GAQL [GOOGLE:DEV-MCP]; setup and safety in `google-ads-audit`. By default the server is "read and partial mutate" (assets, videos, labels); switch on its read-only setting so nothing is written. Negatives and keywords are added by a person. Record the date range of every number pulled.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (uses the keyword plan; bids, budgets, bid-strategy moves) · [google-ads-copy](../google-ads-copy/SKILL.md) (one ad per ad group, policy) · [google-pmax](../google-pmax/SKILL.md) (PMax negatives, brand exclusions) · [google-ads-audit](../google-ads-audit/SKILL.md) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (the primary conversion the gate depends on) · [google-remarketing](../google-remarketing/SKILL.md) (when Search hits its ceiling)

## Files

- `references/google-keyword-research.md` — core-keyword tests, intent axes for B2B seeds, Keyword Planner step and its gaps, keyword data from an SEO tool, filtering and clustering, ads in AI Overviews / zero-click, multi-language and multi-market, health words
- `references/google-competitor-scan.md` — optional pre-launch competitor scan (own searches, Ads Transparency Center), output for copy
- `references/google-match-structure.md` — match types (Google definitions), match type by bidding stage, broad-match gate, AI Max on the keyword side, ad groups, campaign split, brand vs non-brand, Quality Score, keyword status
- `references/google-negatives.md` — how negatives match, levels and limits, list architecture, negative match types, three tests, cross-negatives, attach plan
- `references/google-search-terms.md` — review cadence, export and hidden queries, analysis steps, signals, expansion, change log
- `examples/keyword-plan.md` — illustrative keyword plan, negative lists and one search-terms review for a fictional advertiser
