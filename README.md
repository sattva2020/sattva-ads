<img src=".claude-plugin/icon.png" alt="" width="96" align="right">

# sattva-ads

**Claude Code plugin for running paid ads on Meta and Google Ads for B2B equipment sellers** — from the first question to a paused campaign in the ad account, with evidence for every number.

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![Version](https://img.shields.io/badge/version-0.7.0-informational.svg)](CHANGELOG.md)
[![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-D97757.svg)](https://code.claude.com/docs/en/plugins)

## Quick start

In a Claude Code session:

```
/plugin marketplace add sattva2020/sattva-ads
/plugin install sattva-ads@sattva-ads
```

Or from the shell:

```bash
claude plugin marketplace add sattva2020/sattva-ads
claude plugin install sattva-ads@sattva-ads
```

Then start with:

```
/sattva-ads:meta-start
```

or just ask: *"launch ads for <product> in Poland"*, *"audit our Meta ad account"*, *"launch Google Ads search for <product>"*, *"why did results drop yesterday?"*.

## Skills

| Skill | Command | What it does |
|---|---|---|
| meta-start | `/sattva-ads:meta-start` | Entry point: classifies the request and runs a campaign launch step by step (steps 0–10) with gates and approval |
| meta-grill | `/sattva-ads:meta-grill` | Decision interview before a launch; returns a numbered list of launch decisions |
| meta-campaign-builder | `/sattva-ads:meta-campaign-builder` | Product brief from the product page, creative folder inventory, launch plan, build in the ad account via Meta Ads MCP — **paused** |
| meta-creative-production | `/sattva-ads:meta-creative-production` | Finished ad videos and stills from real footage with HyperFrames or Remotion: CTA end card, 9:16 / 4:5 / 1:1 inside safe zones, language versions in one batch |
| meta-ads-audit | `/sattva-ads:meta-ads-audit` | Ad account and campaign audit with evidence; campaign type choice; "bad day" diagnosis on 7-day windows; launch checklists |
| meta-lead-gen | `/sattva-ads:meta-lead-gen` | B2B lead generation: website form, instant form or WhatsApp; Conversion leads goal; CRM stages back to Meta; cost per qualified lead |
| meta-audiences-crm | `/sattva-ads:meta-audiences-crm` | Customer lists and lookalikes from CRM leads by product, stage and market; exclusions; GDPR |
| meta-tracking | `/sattva-ads:meta-tracking` | Pixel, Conversions API, dedup, EMQ, data source categories and health-data restrictions — per site |
| meta-creative | `/sattva-ads:meta-creative` | Briefs and ad copy, formats and safe zones, multi-language ads, health-policy copy review |
| google-start | `/sattva-ads:google-start` | Google entry point: classifies the request and runs a Google Ads launch step by step (steps 0–13) with gates and approval |
| google-campaign-builder | `/sattva-ads:google-campaign-builder` | Google Ads launch pipeline with gates: unit-economics verdict, campaign type choice (Search, brand, PMax, Demand Gen, Video, AI Max), precise-launch structure, geo, budgets, bid-strategy ladder, experiments, scaling, cold audiences (custom segments, Observation tests, Demand Gen prospecting), launch plan — built **paused** |
| google-keywords | `/sattva-ads:google-keywords` | Keyword research, match types, ad group structure, negative-keyword protocol, search-terms review, multi-language keywords, AI Overviews impact |
| google-pmax | `/sattva-ads:google-pmax` | Performance Max and AI Max for B2B leads: go / not-yet gate, asset groups, signals, negatives and brand exclusions, reports, lead-quality traps |
| google-tracking-ga4 | `/sattva-ads:google-tracking-ga4` | Primary conversion from CRM-qualified leads, Google tag + GTM, enhanced conversions, offline import (GCLID / GBRAID / WBRAID), consent mode, GA4 link, key events, UTM; tracking gate |
| google-remarketing | `/sattva-ads:google-remarketing` | Health and consent gate, audience map, search remarketing (RLSA), Display / Demand Gen / Gmail, YouTube In-Stream / In-Feed / Shorts, Customer Match |
| google-ads-copy | `/sattva-ads:google-ads-copy` | Responsive search ads, assets, image creatives, video scripts, Google policy check (healthcare, misleading claims), multi-language copy |
| google-ads-audit | `/sattva-ads:google-ads-audit` | Google Ads account and campaign audit with evidence and score, account hygiene, bad-day diagnosis, troubleshooting, post-launch control days, pre-launch checklist; optional read-only live data |

Launch flow: `meta-start` → `meta-grill` → brief → `meta-tracking` → creative inventory (`meta-campaign-builder`) → audiences (`meta-audiences-crm`) → plan → copy (`meta-creative`) → approval → paused build → checks on days 3 / 5 / 7 (`meta-ads-audit`).

Google launch flow: `google-start` → `google-campaign-builder` (decisions, economics gate) → `google-tracking-ga4` (tracking gate) → `google-keywords` → plan → `google-ads-copy` → approval → paused build → control days (`google-ads-audit`); `google-pmax` and `google-remarketing` only after their gates pass.

Rules are based on Meta's and Google's official documentation and our own practice. Platform facts carry a source tag that links to the official page: `[META:…]` — Meta documentation; `[GOOGLE:…]` — Google Ads, GA4 and GTM help (checked 2026-12-06/07, [`docs/research/google-docs-check.md`](docs/research/google-docs-check.md)); `[RULE]` — the plugin's own heuristics. Google tags and URLs: [`google-source-map.md`](skills/google-ads-audit/references/google-source-map.md).

## Connecting the Meta Ads MCP (optional)

The skills work without it (plans plus a manual Ads Manager checklist). With the official Meta Ads MCP server they read the account and build campaigns themselves. It is not bundled with the plugin; add it once:

```bash
claude mcp add --transport http --client-id <META_APP_ID> meta-ads https://mcp.facebook.com/ads
```

- **App:** your own Meta app with the use case "Create & manage ads with ads MCP server", or the no-app setup from Meta's help centre (article 1456422242197840).
- **Auth:** OAuth (Facebook Login for Business), a user access token, or a system-user token with the **Employee** role — Admin-role system-user tokens can't access the server.
- **Permissions:** `ads_mcp_management` plus `ads_read` (read only) or `ads_management` (create and edit). Optional: `business_management`, `catalog_management`, `pages_show_list`, `instagram_basic`.
- **Limits:** open beta since 2026-04-29; no lead-form creation, lead retrieval or CAPI sending in the published tools. Put guard rails in Business Suite → Settings → Integrations → Ads MCP server (block activation, cap budgets).

Docs: [Ads MCP server — get started](https://developers.facebook.com/documentation/ads-commerce/ads-ai-connectors/ads-mcp-server/ads-mcp-server-get-started).

## Connecting the Google Ads MCP (optional, read-only)

The Google skills work without it (exports plus a manual checklist). With Google's official open-source Google Ads MCP server ([`google-ads-mcp`](https://github.com/googleads/google-ads-mcp)) `google-ads-audit` can read account data via GAQL. Run it strictly read-only: a `tools_config.yaml` with `labels: false` and `assets: false` (path in `GOOGLE_ADS_MCP_TOOLS_CONFIG`). Auth is Application Default Credentials from your own Google Cloud project with the Google Ads API enabled (developer tokens were sunset on 2026-09-09; access level comes from the Cloud project). The account owner sets it up; the skills never enter credentials and never use the server's mutate tools. Details: [`google-live-data.md`](skills/google-ads-audit/references/google-live-data.md).

## Built to be safe

- Read-only by default. Everything created through the MCP is **paused**.
- Nothing is activated, deleted, re-budgeted or re-targeted without an explicit yes in chat that names the change (activation must state the daily amount).
- One launch = 1 product × 1 market, with its own work folder and plan.
- Test on a low-spend account first.

## Requirements

- Claude Code with plugin support.
- Python 3 (stdlib) and FFmpeg (`ffprobe`) for `creative_inventory.py` and `build_rows.py`.
- For video production: Node.js with HyperFrames or Remotion. Remotion needs a Company License for companies of more than 3 people.

## Client profile

The plugin is generic: it holds no client sites, IDs or people. Your business lives in a local profile outside the plugin:

- the skills read `~/.claude/sattva-ads/profile.md` if it exists;
- without it they ask you for what they need;
- template: [`profiles/example.md`](profiles/example.md) — copy it to `~/.claude/sattva-ads/profile.md` and fill it in.

Launch work folders (brief, plan, creatives) are local too and are never committed.

## Updating

```bash
claude plugin marketplace update sattva-ads
claude plugin update sattva-ads@sattva-ads
```

Check a local copy: `claude plugin validate .`

## Disclaimer

Independent project, not affiliated with, endorsed or sponsored by Meta Platforms, Inc. or Google LLC. Meta, Facebook, Instagram, Google Ads and YouTube are trademarks of their owners. Provided "as is", without warranty (see [LICENSE](LICENSE)). You are solely responsible for the campaigns you launch, your ad spend and compliance with platform advertising policies.

## License

[MIT](LICENSE) © 2026 Ruslan Griban. Changes: [CHANGELOG](CHANGELOG.md).

---

## По-русски

Плагин Claude Code для рекламы в Meta (Facebook / Instagram) и Google Ads для продавцов B2B-оборудования: опрос решений, бриф по странице товара, трекинг, разбор креативов, аудитории из CRM, план, тексты, создание кампании в кабинете **на паузе** и проверки на 3 / 5 / 7 день.

Установка: `/plugin marketplace add sattva2020/sattva-ads`, затем `/plugin install sattva-ads@sattva-ads`. Начало: `/sattva-ads:meta-start`, или `/sattva-ads:google-start` для Google Ads, или запрос «запусти рекламу <товар> на Польшу».

Плагин универсальный: данных конкретного клиента в нём нет. Скиллы читают профиль `~/.claude/sattva-ads/profile.md`, если он есть; без него спрашивают у пользователя. Шаблон профиля — `profiles/example.md`. Meta Ads MCP и Google Ads MCP (только чтение) подключаются отдельно — команды и права выше. Ничего не включается, не удаляется и не меняет бюджет без явного «да» в чате.
