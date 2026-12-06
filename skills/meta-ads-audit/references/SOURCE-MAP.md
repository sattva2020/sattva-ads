# Source map

Every rule, threshold and platform fact in the sattva-ads skills carries a tag saying where it comes from. This file defines the tag kinds and lists the external sources behind them.

## Tag kinds

- **`[META:<short-id>]`** — Meta official documentation, checked 2026-12-05. `HC-<id>` Business Help Centre article · `DEV-<name>` developers.facebook.com · `TC-<name>` Transparency Center policy · `MB-`/`ENG-` Meta for Business news and Ads Guide / Meta Engineering · `LEGAL-<name>` facebook.com/legal terms. Platform mechanics: what Ads Manager, the API and policy actually do. Tables below.
- **`[DOC:<name>]`** — documentation of a third-party tool (licences, prices). Table at the end.
- **`[ANALOG:<name>]`** — a rule or pattern adopted from a public open-source audit or ad-production skill. Practitioner heuristic, always labelled. Table below.
- **`[RULE]`** — the plugin's own heuristic or default, with no external source. A decision recorded in the client profile (`~/.claude/sattva-ads/profile.md`, sections "Owner decisions" and "Owner rules") overrides it.
- **`[GOOGLE:<short-id>]`** — Google Ads / GA4 / GTM documentation; see `../../google-ads-audit/references/google-source-map.md`.

**Precedence:** Meta docs for platform mechanics; client-profile decisions over `[RULE]` defaults; `[ANALOG:…]` only where neither gives a rule. When a default and Meta's docs differ, write both: "Meta: … [META:..]. Skill uses: … [RULE]".

Thresholds tagged `[RULE]` are rough USD-equivalent guides for small and mid-size accounts (up to roughly $1k/day); convert the account currency before applying them. Case numbers in `examples/` are illustrative, not benchmarks.

## Meta official sources (checked 2026-12-05)

Help Centre IDs also open as `en-gb.facebook.com/business/help/<id>`.

| Tag | Topic | URL |
|---|---|---|
| META:HC-112167992830700 | Learning phase | https://www.facebook.com/business/help/112167992830700 |
| META:HC-316478108955072 | Significant edits | https://www.facebook.com/business/help/316478108955072 |
| META:HC-269269737396981 | Learning limited | https://www.facebook.com/business/help/269269737396981 |
| META:HC-460276478298895 | Attribution settings and models | https://www.facebook.com/business/help/460276478298895 |
| META:HC-1364841787225722 | Performance fluctuations, daily budget pacing | https://www.facebook.com/business/help/1364841787225722 |
| META:HC-770303663944673 | Breakdown effect | https://www.facebook.com/business/help/770303663944673 |
| META:HC-403110480493160 | Ad relevance diagnostics | https://www.facebook.com/business/help/403110480493160 |
| META:HC-1346816142327858 | Creative limited / Creative fatigue statuses | https://www.facebook.com/business/help/1346816142327858 |
| META:HC-2720085414702598 | Ad volume, combining ad sets, up to 10 assets per ad | https://www.facebook.com/business/help/2720085414702598 |
| META:HC-297506218282224 | Advantage+ creative enhancements | https://www.facebook.com/business/help/297506218282224 |
| META:HC-1026272311098874 | Ad account limits | https://www.facebook.com/business/help/1026272311098874 |
| META:HC-204798856225114 | Ad review | https://www.facebook.com/business/help/204798856225114 |
| META:HC-1388266028979935 | Ad set budget sharing | https://www.facebook.com/business/help/1388266028979935 |
| META:HC-938372127764391 | Advantage+ audience controls vs suggestions | https://www.facebook.com/business/help/938372127764391 |
| META:HC-128066880933676 | Advantage+ detailed targeting (expansion) | https://www.facebook.com/business/help/128066880933676 |
| META:HC-1292656978738967 | Advantage+ campaign setup (Sales/App/Leads) | https://www.facebook.com/business/help/1292656978738967 |
| META:HC-906206294602874 | What turns Advantage+ on/off | https://www.facebook.com/business/help/906206294602874 |
| META:HC-1438417719786914 | Campaign objectives | https://www.facebook.com/business/help/1438417719786914 |
| META:HC-666509013483225 | Website custom audiences | https://www.facebook.com/business/help/666509013483225 |
| META:HC-214981095688584 | Instagram account custom audiences | https://www.facebook.com/business/help/214981095688584 |
| META:HC-170456843145568 | Customer list audiences | https://www.facebook.com/business/help/170456843145568 |
| META:HC-292880337536354 | Audience availability / update times | https://www.facebook.com/business/help/292880337536354 |
| META:HC-361948878201809 | Prohibited (sensitive) information in data | https://www.facebook.com/business/help/361948878201809 |
| META:HC-511197658391698 | Data source categories and restrictions | https://www.facebook.com/business/help/511197658391698 |
| META:HC-124742407297678 | Core setup | https://www.facebook.com/business/help/124742407297678 |
| META:HC-1055828013359808 | Restricted custom audiences / conversions | https://www.facebook.com/business/help/1055828013359808 |
| META:HC-721422165168355 | Aggregated Event Measurement (no setup needed) | https://www.facebook.com/business/help/721422165168355 |
| META:HC-765081237991954 | Event match quality | https://www.facebook.com/business/help/765081237991954 |
| META:HC-216940652189296 | Security Center, 2FA requirement | https://www.facebook.com/business/help/216940652189296 |
| META:HC-1342874532544030 | Payment threshold / spending limits | https://www.facebook.com/business/help/1342874532544030 |
| META:DEV-capi-dedup | Pixel + CAPI deduplication | https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events |
| META:DEV-capi-best-practices | CAPI best practices (timing, EMQ window) | https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices |
| META:DEV-capi-server-event | Server event parameters (`event_time`, `action_source`) | https://developers.facebook.com/docs/marketing-api/conversions-api/parameters/server-event |
| META:DEV-pixel-reference | Pixel standard events (17) | https://developers.facebook.com/docs/meta-pixel/reference |
| META:DEV-advantage-campaigns | Advantage+ campaigns API, ASC/AAC deprecation | https://developers.facebook.com/docs/marketing-api/advantage-campaigns |
| META:DEV-advantage-audience | Advantage+ audience API (`age_min` 18–25) | https://developers.facebook.com/docs/marketing-api/audiences/reference/targeting-expansion/advantage-audience |
| META:DEV-website-ca | Website custom audiences API (`retention_days`) | https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences |
| META:DEV-engagement-ca | Engagement custom audiences API | https://developers.facebook.com/docs/marketing-api/audiences/guides/engagement-custom-audiences |
| META:DEV-lookalike | Lookalike audiences (seed ≥ 100) | https://developers.facebook.com/docs/marketing-api/audiences/guides/lookalike-audiences |
| META:DEV-special-ad-category | Special ad categories API | https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category |
| META:DEV-budget-sharing | Ad set budget sharing API | https://developers.facebook.com/docs/marketing-api/bidding/guides/adset-budget-sharing |
| META:DEV-occ-2025 | Out-of-cycle changes 2025 (attribution API, Financial products category) | https://developers.facebook.com/docs/marketing-api/out-of-cycle-changes/occ-2025 |
| META:DEV-insights-2025-10 | Insights metric availability (7d/28d view removed 12 Jan 2026) | https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/ |
| META:DEV-insights | Ads Insights API reference | https://developers.facebook.com/docs/marketing-api/insights |
| META:TC-health-2026-07 | Health & wellness ad policy (changelog 22 Jul 2026) | https://transparency.meta.com/policies/ad-standards/restricted-goods-services/health-wellness |
| META:TC-personal-attributes | Personal attributes ad policy | https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes |
| META:MB-creative-diversification | "Demystifying creative diversification" (16 Dec 2025) | https://www.facebook.com/business/news/demystifying-creative-diversification |
| META:ENG-andromeda-2024 | Andromeda ads retrieval (Dec 2024) | https://engineering.fb.com/2024/12/02/production-engineering/meta-andromeda-advantage-automation-next-gen-personalized-ads-retrieval-engine/ |


**Added in 0.3.0** (checked 2026-12-05; detail `docs/research/meta-docs-0.3.md`). Used by `meta-lead-gen`, `meta-audiences-crm`, `meta-tracking`, `meta-creative` and `SITES-PRODUCTS.md`. Existing tags are reused where the page is the same: `DEV-lookalike`, `DEV-engagement-ca` (developer docs moved to `developers.facebook.com/documentation/ads-commerce/…`), `TC-health-2026-07`.

| Tag | Topic | URL |
|---|---|---|
| META:HC-252352181957512 | Instant form types (More volume / Higher intent / Rich creative) | https://www.facebook.com/business/help/252352181957512 |
| META:HC-179258984144385 | Create an instant form (15 questions, 60-char completion, no edits after publish) | https://www.facebook.com/business/help/179258984144385 |
| META:HC-154286325106161 | Instant form conditional answers | https://www.facebook.com/business/help/154286325106161 |
| META:HC-1019886738092553 | Lead ad requirements (privacy link, creative = link ads) | https://www.facebook.com/business/help/1019886738092553 |
| META:HC-1247534515288168 | Lead form privacy policy link rules | https://www.facebook.com/business/help/1247534515288168 |
| META:HC-219356599612120 | Prohibited instant form questions (health, financial…) | https://www.facebook.com/business/help/219356599612120 |
| META:HC-144047185946009 | Instant form language (one form per language) | https://www.facebook.com/business/help/144047185946009 |
| META:HC-1526849577619206 | Lead download window (90 days) | https://www.facebook.com/business/help/1526849577619206 |
| META:HC-734933888443065 | Ways to get leads; delivery outside location settings | https://www.facebook.com/business/help/734933888443065 |
| META:HC-782657799338685 | Lead performance goals (qualified leads, value, WhatsApp follow-up) | https://www.facebook.com/business/help/782657799338685 |
| META:HC-279369167153556 | Set up Conversion leads (qualified leads) | https://www.facebook.com/business/help/279369167153556 |
| META:HC-734075733714274 | Messaging lead generation (Automated chat) | https://www.facebook.com/business/help/734075733714274 |
| META:HC-1456422242197840 | Ads MCP server: capabilities, no-app setup, rules UI | https://www.facebook.com/business/help/1456422242197840 |
| META:HC-682655495435254 | Aspect ratios by placement | https://www.facebook.com/business/help/682655495435254 |
| META:HC-469767027114079 | Minimum image pixels by placement | https://www.facebook.com/business/help/469767027114079 |
| META:HC-1852644738394400 | Ads in multiple languages | https://www.facebook.com/business/help/1852644738394400 |
| META:HC-594069204359830 | Dynamic language optimisation (up to 48 languages, per-language URL) | https://www.facebook.com/business/help/594069204359830 |
| META:HC-1498029841494157 | AI text translations | https://www.facebook.com/business/help/1498029841494157 |
| META:HC-1210227555661027 | Rejected ad: edit or request review (~48 h) | https://www.facebook.com/business/help/1210227555661027 |
| META:HC-1024084489118213 | Language targeting (optional) | https://www.facebook.com/business/help/1024084489118213 |
| META:HC-465262276878947 | Lookalike audiences (seed 1,000–5,000 ideal; ad set locations) | https://www.facebook.com/business/help/465262276878947 |
| META:HC-2082575038703844 | Customer list upload (≥ 1,000 recommended, match score, Outdated) | https://www.facebook.com/business/help/2082575038703844 |
| META:HC-640692283205096 | Leads Centre audiences | https://www.facebook.com/business/help/640692283205096 |
| META:HC-458132024732845 | Value-based lookalikes | https://www.facebook.com/business/help/458132024732845 |
| META:HC-1212225059146059 | Advantage+ lookalike (on by default) | https://www.facebook.com/business/help/1212225059146059 |
| META:HC-164749007013531 | Lookalike limits (special ad categories, under-18s) | https://www.facebook.com/business/help/164749007013531 |
| META:DEV-lead-ads | Lead ads API: App Review, leads_retrieval, Page tokens | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads |
| META:DEV-lead-ads-create | Create lead forms via API (higher intent, tracking_parameters, CTAs, QUALITY_LEAD) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create |
| META:DEV-lead-ads-retrieving | Retrieve leads: webhooks, bulk read, rate limit | https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving |
| META:DEV-conversion-leads-integration | Conversions API for CRM: fit guidelines, instant forms only | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration |
| META:DEV-crm-1-connecting | CRM integration step 1: lead ingest routes | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/1-connecting-your-crm-with-lead-ads |
| META:DEV-crm-3-implementing | CRM integration step 3: payload (lead_id, system_generated) | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/3-implementing-the-crm-integration |
| META:DEV-crm-5-funnel | CRM integration step 5: sales funnel setup | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/5-configure-your-sales-funnel |
| META:DEV-crm-6-follow-up | CRM integration step 6: funnel analysis, 2–4 week learning | https://developers.facebook.com/documentation/ads-commerce/conversions-api/conversion-leads-integration/crm-integration/6-follow-up-steps |
| META:DEV-ads-dataset | Datasets API (CRM dataset, is_crm) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/business/ads_dataset |
| META:DEV-conversions-api-business-messaging | CAPI for Business Messaging (ctwa_clid, WhatsApp) | https://developers.facebook.com/documentation/ads-commerce/conversions-api/business-messaging |
| META:DEV-customconversions | Custom conversions API (action_source_type values) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/reference/ad-account/customconversions |
| META:DEV-custom-audiences | Customer-file custom audiences API (hashing, /users, /usersreplace, 471) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/custom-audiences |
| META:DEV-value-based-lookalike | Value-based lookalikes API (LOOKALIKE_VALUE) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/value-based-lookalike-audiences |
| META:DEV-targeting-search | Targeting search (job title, employer, industries) | https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-search |
| META:DEV-ads-mcp-overview | Meta Ads MCP server overview (mcp.facebook.com/ads) | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-overview |
| META:DEV-ads-mcp-get-started | Ads MCP get started (auth, permissions, Claude Code command) | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started |
| META:DEV-ads-mcp-tools-ad-creation | Ads MCP tools: creation and management (paused, activate, audiences) | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-ad-creation-and-management |
| META:DEV-ads-mcp-tools-reporting | Ads MCP tools: reporting | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-comprehensive-reporting |
| META:DEV-ads-mcp-tools-signals | Ads MCP tools: signals and datasets (EMQ) | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-signals-and-datasets |
| META:DEV-ads-mcp-tools-help | Ads MCP tools: help and troubleshooting | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-help-and-troubleshooting |
| META:DEV-ads-mcp-rules | Ads MCP server rules API | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-rules-best-practices |
| META:MB-meta-ads-ai-connectors | Meta ads AI connectors (open beta 29 Apr 2026, update 16 Jul 2026) | https://www.facebook.com/business/news/meta-ads-ai-connectors |
| META:MB-ads-guide-image-fb-feed | Ads Guide: Facebook Feed image | https://www.facebook.com/business/ads-guide/update/image/facebook-feed |
| META:MB-ads-guide-video-fb-feed | Ads Guide: Facebook Feed video | https://www.facebook.com/business/ads-guide/update/video/facebook-feed |
| META:MB-ads-guide-reels | Ads Guide: Instagram Reels video (safe zone 14/35/6%) | https://www.facebook.com/business/ads-guide/update/video/instagram-reels |
| META:MB-ads-guide-ig-story | Ads Guide: Instagram Stories video | https://www.facebook.com/business/ads-guide/update/video/instagram-story |
| META:TC-ad-standards | Advertising Standards index (data use) | https://transparency.meta.com/policies/ad-standards/ |
| META:LEGAL-customaudience | Customer List Custom Audiences Terms (effective 3 Dec 2025; controller/processor) | https://www.facebook.com/legal/terms/customaudience |

**Added in 0.4.0** (checked 2026-12-05; detail `docs/research/meta-docs-0.3.md` §B). Used by `meta-campaign-builder`.

| Tag | Topic | URL |
|---|---|---|
| META:DEV-ads-mcp-tools-catalog | Ads MCP tools: catalogue and asset upload (`ads_create_upload_url`: images ≤ 30 MiB, videos ≤ 500 MiB) | https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-tools-catalog-creation-and-management |

## Plugin defaults worth knowing

| Tag | Default | Used in |
|---|---|---|
| RULE | Every video creative ends with an explicit call to action: an end card with a visual pointer (arrow, hand pointing at the button) plus action text in the ad language. A video without it is not launch-ready. | meta-creative CREATIVE-SPECS-POLICY §1, §6 · meta-campaign-builder DECISION-RULES DR-4.9, `scripts/creative_inventory.py` · meta-start step 4 · meta-creative-production (template end card, step g, PRODUCTION-RULES §2) |

## Analog-derived rules

Rules taken from public open-source audit and ad-production skills (checked 2026-12-05). Practitioner heuristics, used only where Meta docs give no rule, always labelled `[ANALOG:…]`.

| Tag | Repo / file | Used for |
|---|---|---|
| ANALOG:coreyhaines | https://github.com/coreyhaines31/marketingskills/blob/main/skills/ads/references/meta-decision-system.md | Qualified-lead rate and cost per qualified lead bands, kill/keep/scale multiples of target CPQL (METRICS §4, CAMPAIGN-ENGINES §5) |
| ANALOG:ryze-audit | https://github.com/Ryze-AI-Adgent/marketing-engineering-skills/blob/main/skills/meta-ads-audit/SKILL.md | Export sanity check (> 2% mismatch → stop), Meta/backend ratio > 110% / < 60% (SETUP §6, CHECKLISTS §2) |
| ANALOG:ryze-fatigue | https://github.com/Ryze-AI-Adgent/marketing-engineering-skills/blob/main/Claude%20skills%20for%20Meta%20Ads/04-meta-creative-fatigue-detection.md | Quantified creative fatigue with CPM adjustment (TESTING-SCALING §7) |
| ANALOG:claude-ads | https://github.com/AgriciDaniel/claude-ads/blob/main/plugins/paid-ads/skills/ads/references/scoring-system.md | Score + evidence coverage, coverage gate 80 / 60% (CHECKLISTS §5); small-account fatigue floor from `claude_ads_core/diagnostics.py` (TESTING-SCALING §7) |
| ANALOG:remotion-ad-video-skill | https://github.com/leosssvip-dot/remotion-ad-video-skill | Ad video only from real product sources; no source → stop, never invent the product (meta-creative-production step a, PRODUCTION-RULES §5) |
| ANALOG:ad-creative-generator | https://github.com/marek-kujda/ad-creative-generator | Template text slots with per-variant length checks before render (meta-creative-production step b, `build_rows.py`) |
| ANALOG:creative-automation-pipeline | https://github.com/JT5D/creative-automation-pipeline | One brief → every format and market by deterministic resize/localisation, generation only for a missing asset (meta-creative-production step c) |
| ANALOG:iart-ad-video-skills | https://github.com/iart-ai/ad-video-skills | One motion template → batch of variants from a data table, one variable per variant (meta-creative-production step d, `rows.json`) |

## Tool documentation

Third-party tool facts (licences, prices), cited as `[DOC:<name>]`.

| Tag | URL | Used for |
|---|---|---|
| DOC:remotion-license | https://www.remotion.dev/docs/license/pricing | Remotion licence (checked 2026-12-05): free for individuals and companies up to 3 people; Company License Automators $0.01/render, $100/month minimum; Creators $25/month per seat (meta-creative-production engine choice, PRODUCTION-RULES §2a) |
