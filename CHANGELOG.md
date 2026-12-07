# Changelog

All notable changes to this plugin. Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/); versions follow [SemVer](https://semver.org/).

## [0.7.0] — 2026-12-07

### Added
- google-campaign-builder: new `google-cold-audiences.md` — when cold audiences come in, Health gate, custom segments, Observation tests on Search, one segment per ad group, exclusion template, optimized targeting off, Lookalike as a signal, combined segments, Demand Gen prospecting structure by placement and device, view-through optimisation, reading the test.
- google-ads-audit (post-launch): data before verdicts, economic stops, major vs minor changes with a change log (expected effect, re-check date, result), review rhythm by volume, automated rules (spend guard, minimum data, lookback).
- google-ads-audit (diagnosis): low impression share, bid-strategy status, bot or junk traffic; attribution reports (conversion paths, assists, model comparison).
- google-campaign-builder: experiments (95 % confidence, auto-apply off, no sync to the trial arm), portfolio strategies and shared budgets, plateau signal; market CPC low/high weighted by search volume, click-share estimate, bid→clicks curve; bulk build through Google Ads Editor (not verified in Google docs).
- google-keywords: auction insights in the competitor scan; Keyword Planner run and export checks; n-gram analysis of the Planner export and search terms with a `NEG_ngram_<market>` list.
- google-tracking-ga4: time-lag window, fractional conversions, stage values not summed, conversion value rules, new customer acquisition goal; engaged-session timer in GA4.
- google-ads-copy: business name and logo levels, reading asset results, video retention and ABCD, rights to footage.
- google-remarketing: Customer Match matches any Google Account email; desktop / mobile split for In-Stream; device and view-through rows for visual remarketing.
- 18 new source tags; `docs/research/google-docs-check.md` §18 and the tag table now hold 209 tags (was 191).

### Changed
- Placement exclusion lists: a client account can hold up to 20 lists, a manager account up to 3 (account-level single exclusions up to 65,000), in account hygiene, PMax build and diagnosis.
- PMax: up to 15 videos per asset group in three orientations; CRM lists treated as audience signals.
- Dynamic Search Ads: auto-migration to AI Max moved to February 2027; new DSA creation available until January 2027.
- Offline imports: Data Manager as the first route.

### Fixed
- Market CPC in unit economics no longer averages the Planner bid columns (now consistent with keyword research).
 — 2026-12-07

### Fixed
- google-start: plan approval only on the exact words "approve plan"; activation only on a yes that names the daily amount, followed by the activation row and the control-day dates in `launch-log.md`.
- google-start: work-folder names (product and market slugs, market = country name in English); find an existing launch by file before creating one; resume an exact match without asking, ask on an older market spelling or several hits; never overwrite `plan.md`, `launch-log.md` is append-only.
- google-start decision interview: at most 8 questions a round, each with its own `➡️ Recommended:` line; closes only when every one of the 11 areas has an owner's `D<n>` or `n/a (owner)`; three required blocks in the chat before confirmation, the D-list goes into `plan.md` only after the yes; no budget amount, minimum or range; markets and campaign types the owner did not plan for this launch go under `Out of scope — later?`, even when the owner asks for them.

### Known limitations
- The menu (AskUserQuestion, `Stop here`) and the plugin's appearance in the command list are not tested automatically; they need a manual check in an interactive session.
- Headless QA after this release: every re-run case passed (3 of 3 runs each). Cases outside the last fix round were run on the previous text of `google-start` (same release, before the round-size, out-of-scope and control-day fixes).

## [0.6.2] — 2026-12-06

### Fixed
- Google skills re-checked line by line against official Google help: AI Max and search partners on by default, channel prioritization (from 2026-10-15), Data Manager API for new offline-conversion integrations, no frequency cap or `{network}` in Demand Gen, broader Health category, read-only Google Ads MCP config.
- Google "Health" sensitive-category rule in meta-creative widened: any physical or mental health, treatment, medical device or cosmetic procedure topic; no advertiser audiences; may apply to the whole domain.
- `docs/research/google-docs-check.md` now holds 191 source tags (was 85).

### Added
- google-start — entry point for Google Ads: routes the request to one google-* skill and runs the gated launch pipeline (decision interview in rounds, economics, tracking, landing, plan, approval, paused build, control days).
- google-campaign-builder: landing-page check before spend.
- google-keywords: competitor scan.
- google-keywords — keyword data from the site's SEO tool: an export that names Google Ads / Keyword Planner as its source counts as Planner data (location, language, date); the page's core / Search Console queries as seeds; the tool's irrelevant-word list as negative candidates through the three tests (research §3a). google-start step 6 reuses it.

## [0.6.1] — 2026-12-06

- Plugin icon `.claude-plugin/icon.png` (1024 × 1024).

## [0.6.0] — 2026-12-06

### Added
- Google Ads skills: google-campaign-builder, google-keywords, google-pmax, google-tracking-ga4, google-remarketing, google-ads-copy, google-ads-audit.
- `docs/research/google-docs-check.md` — Google Ads / GA4 / GTM platform facts checked against official help on 2026-12-06 (85 source tags).
- Google tag map: `skills/google-ads-audit/references/google-source-map.md`.
- Optional read-only Google Ads MCP setup notes.
- Client profile template `profiles/example.md`; repository files `LICENSE` (MIT), `CHANGELOG.md`, `.gitignore`.

### Changed
- Start skill asks for the platform (Meta / Google / both) and routes to google-* skills.
- All Meta skills rewritten in our own words; sources are Meta's official documentation (`[META:…]`) and the plugin's own heuristics (`[RULE]`).
- Client data moved to a local profile (`~/.claude/sattva-ads/profile.md`, template `profiles/example.md`); launch rules became plugin defaults DF-1…DF-16 (DECISION-RULES §0), and decisions in the profile override them.

### Removed
- Third-party training course material and client data.

## [0.5.1] — 2026-12-06

- `meta-creative-production`: second render engine, Remotion — one project for every format and any video length, `build_rows.py --engine remotion`, stills for static ads. HyperFrames stays the default. Remotion is free for companies of up to 3 people, otherwise a Company License is needed — confirm it before the first production render.

## [0.5.0] — 2026-12-05

- New skill `meta-creative-production`: HyperFrames template (product video + end card with an arrow or pointing hand and a CTA button, text inside Meta safe zones), `build_rows.py` (language × format table, text-fit check), static ads from the last frame. No AI people, no before/after, no testimonials; generation only for backgrounds. Patterns adopted from open-source ad-video skills are tagged `[ANALOG:…]`.

## [0.4.0] — 2026-12-05

- Step-by-step campaign launch: `meta-start` (entry point, steps 0–10 with gates), `meta-grill` (decision interview before launch), `meta-campaign-builder` (objective, format and audience rules, brief and plan templates, `creative_inventory.py`).
- Plugin defaults: one launch = 1 product × 1 market, single approver, nothing is deleted, EU leads only with consent, day-7 stop rule (3 × target CPQL), every video ends with a CTA end card.

## [0.3.0] — 2026-12-05

- New skills: `meta-lead-gen` (B2B leads, instant forms, click-to-WhatsApp, Conversion leads, CRM stage feedback via Conversions API for CRM), `meta-audiences-crm` (customer lists and lookalikes from CRM leads, exclusions, GDPR), `meta-tracking` (pixel and CAPI audit per site, health-data restrictions), `meta-creative` (formats, multi-language ads, health-policy copy review).

## [0.2.0] — 2026-12-05

- Platform facts checked against Meta's official documentation and tagged `[META:…]`: learning phase, attribution defaults, interest restrictions, health & wellness policy of 2026-07-22, AEM and domain verification, Advantage+ campaigns, data source categories, 48 h dedup window.
- Added from open-source analogs: cost per qualified lead by CRM status, Meta vs backend reconciliation (>110 % / <60 %), audit score with data coverage, creative fatigue rules, full tracking checklist.

## [0.1.0] — 2026-12-05

- First skill `meta-ads-audit`: account and campaign audit, campaign type choice, "bad day" diagnosis on 7-day windows, launch checklists.
