---
name: google-keywords
description: "Builds and maintains the Google Ads Search keyword set for high-ticket B2B lead generation: AI-assisted research from seed terms to a semantic core, 'golden' high-intent keywords, match types and when each is allowed (broad match only on trained conversion-based Smart Bidding), ad group structure, brand vs non-brand, multi-language keywords per market, the negative-keyword protocol (shared lists, levels, negative match types, cross-negatives between ad groups and campaigns) and the search-terms review routine (daily in launch week, then weekly, then monthly), plus how AI Overviews and zero-click searches change keyword choice. Use when the user asks to pick keywords, build a semantic core, structure ad groups, choose or change match types, add broad match or AI Max search term matching, build or review negative keywords, analyse a search terms report, separate brand and non-brand traffic, or plan keywords for a new country or language, or says 'подбери ключевые слова', 'собери семантику', 'золотые ключи', 'минус-слова', 'проанализируй поисковые запросы', 'типы соответствия', 'включить широкое соответствие', 'структура групп объявлений', 'кросс-минусовка', 'ключи для новой страны'."
argument-hint: "[research|structure|negatives|search-terms|expand] <product, market, keyword list or search terms export>"
---

# Google keywords (high-ticket B2B Search)

**Purpose.** Find the few searches a business buyer types when ready to ask for a quote, match them no wider than the bidding can handle, and keep consumers, job seekers and researchers out before and after launch. Output: a keyword plan, negative lists ready to paste, or a search-terms review with negatives and expansion signals.

**Use for:** seed → semantic core with AI · golden keywords · match types and the broad-match gate · ad group and campaign split for keywords · brand vs non-brand · keywords per market and language · negative lists, levels, match types · cross-negatives · search-terms review and cadence · AI Overviews / zero-click effect on keyword choice.
**Not for:** bids, budgets, bid strategy moves and the ROI math (`google-campaign-builder`) · PMax asset groups, search themes and signals (`google-pmax`) · ad copy and policy wording (`google-ads-copy`) · account audit (`google-ads-audit`) · conversion setup (`google-tracking-ga4`) · SEO or visibility in AI answers. The skill never logs into Google Ads or Keyword Planner and never adds keywords itself: it writes the plan, a person applies it.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Google`, `## Compliance`). Missing field → ask, and mark the dependent check "not assessable". Owner decisions (D<n>) and rules (R<n>) override the defaults below.

1. Product and offer for this launch (one product × one market), landing page per language, buyer types, price band, whether a free first step exists (demo, consultation, quote).
2. **What is not offered**: consumer version, rental, used, repair or parts, training, adjacent services. This list drives the negatives.
3. Markets and languages; brand and product-line names; competitor brands and the owner's decision on bidding on them.
4. Max CPC and target cost per qualified lead from the ROI math (`google-campaign-builder`). Without them, research runs but bid feasibility is "not assessable".
5. Keyword Planner exports per market + language (the user runs them), with date and settings.
6. Existing account: keyword report, search terms report (CSV, columns in [google-search-terms](references/google-search-terms.md) §2), negative lists and where they are applied, campaigns with bid strategy and primary conversions in the last 30 days.
7. Sales vocabulary: words prospects use in first calls and emails (from sales or CRM notes, never raw exports).

## Workflows

**A. Research (seed → semantic core)** — [google-keyword-research](references/google-keyword-research.md)
1. Context, buyer types, not-offered list — §1. 2. Seeds on intent axes — §2. 3. User runs Keyword Planner per market + language; stop until the CSV is back — §3. 4. Filter, cluster, pick golden keywords, ask ≤ 5 "can you serve this?" questions — §4. 5. AI Overviews check — §5. 6. Other languages / markets — §6; health-word check — §7.

**B. Structure and match types** — [google-match-structure](references/google-match-structure.md)
1. Match type per keyword by bidding stage — §1–2. 2. Ad groups by intent — §4. 3. Campaign split, brand vs non-brand — §5–6. Result: the keyword plan table.

**C. Negatives before launch** — [google-negatives](references/google-negatives.md)
1. Levels and limits — §1–2. 2. Lists by axis — §3. 3. Match type per negative — §4. 4. Three tests + owner review — §5. 5. Cross-negatives — §6. 6. Attach plan — §7.

**D. Search-terms review** — [google-search-terms](references/google-search-terms.md)
1. Cadence for the current phase — §1. 2. Export and size — §2. 3. Analyse (n-grams, classify, tests) — §3–4. 4. Expansion signals — §5. 5. Hand over paste-ready blocks; log what was added — §3.

**E. Expand** — broad match or AI Max search term matching: gate [google-match-structure](references/google-match-structure.md) §2–3 · new market or language: research §6 + new negatives · new ad group from search terms: search-terms §5.

Worked example: [examples/keyword-plan.md](examples/keyword-plan.md).

## Output format

Render as Markdown (no code blocks around tables). Plans in the owner's language; keywords and negatives in the market language.
- **Keyword plan:** `Campaign | Ad group | Keyword | Match | Intent | Avg. monthly searches (market, language, date) | Top-of-page bid low–high | Note` + "Excluded, and why" + open questions for the owner.
- **Negative lists:** `List | Level | Negative | Match | Axis / reason | Tests 1-2-3` + "Borderline — owner decides".
- **Search-terms review:** period and filter used → Block A paste-ready negatives per list → Block B borderline terms → Block C expansion signals (term, clicks, conversions, proposed ad group and match type) → change-log line (date, list, count added).

## Rules

- Never invent search volumes, bids, conversions or match behaviour. Volumes come only from Keyword Planner or account data, with market, language and date; AI may propose words, never numbers [RULE].
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Not in the docs sheet → "(not verified in Google docs)".
- Precedence: Google docs for how matching works; `[RULE]` for which match type we allow when. Google recommends broad match with Smart Bidding and makes broad the default [GOOGLE:HC-7478529]; this skill keeps phrase + exact until conversion-based Smart Bidding is trained on qualified leads [RULE].
- Judge keywords and search terms by qualified leads and cost per qualified lead, never by clicks, CTR or Quality Score; Quality Score is a diagnostic, "not an input in the ad auction" and not a KPI [GOOGLE:HC-6167118] [RULE].
- No negative goes live without the three tests and a human read; never import generic negative lists from the internet; never let someone outside the niche prune negatives [RULE].
- After a sudden drop in qualified leads, first suspect negatives and keywords changed recently; roll back before anything else [RULE].
- Batch keyword changes into one weekly change: adding or removing keywords starts a Smart Bidding "Learning" status [GOOGLE:HC-13020501] [RULE].
- Keyword recommendations and auto-apply stay off; Google defines optimization score as a setup estimate, not a performance KPI [GOOGLE:HC-9061546] [GOOGLE:HC-10279006] [RULE].
- The account owner approves every activation and every spend change; build everything paused; never delete keywords, ad groups or campaigns — pause them [RULE].
- No health or condition words in keywords unless the owner decides so after a policy check [GOOGLE:POL-176031] [GOOGLE:POL-15936857]; never in campaign, ad group or list names [RULE].
- One launch = one product × one market; plans in the owner's language, keywords and ads in the market language [RULE].

## Live data (optional)

The official Google Ads MCP server can read search terms, keywords and metrics via GAQL, read-only [GOOGLE:DEV-MCP]; setup and safety in `google-ads-audit`. Its write tools cover only assets and labels, so negatives and keywords are added by a person. Record the date range of every number pulled.

**Neighbour skills:** the plugin's start skill [meta-start](../meta-start/SKILL.md) (entry and routing) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (uses the keyword plan; bids, budgets, bid-strategy moves) · [google-ads-copy](../google-ads-copy/SKILL.md) (one ad per ad group, policy) · [google-pmax](../google-pmax/SKILL.md) (PMax negatives, brand exclusions) · [google-ads-audit](../google-ads-audit/SKILL.md) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (the primary conversion the gate depends on) · [google-remarketing](../google-remarketing/SKILL.md) (when Search hits its ceiling)

## Files

- `references/google-keyword-research.md` — golden-keyword tests, intent axes for B2B seeds, Keyword Planner step, filtering and clustering, AI Overviews / zero-click, multi-language and multi-market, health words
- `references/google-match-structure.md` — match types (Google definitions), match type by bidding stage, broad-match gate, AI Max on the keyword side, ad groups, campaign split, brand vs non-brand, Quality Score
- `references/google-negatives.md` — how negatives match, levels and limits, list architecture, negative match types, three tests, cross-negatives, attach plan
- `references/google-search-terms.md` — review cadence, export, analysis steps, signals, expansion, change log
- `examples/keyword-plan.md` — illustrative keyword plan, negative lists and one search-terms review for a fictional advertiser
