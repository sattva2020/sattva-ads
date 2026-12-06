# Decision rules for a launch plan

Every rule carries an ID (`DR-x.y`); `plan.md` cites it in the "source" column together with its tag. This file only decides — the detail lives in the linked skills. Meta facts were checked on 2026-12-05; tag → URL in [SOURCE-MAP](../../meta-ads-audit/references/SOURCE-MAP.md). `[RULE]` marks the plugin's own working practice (no external source).

## 0. Plugin defaults (DF-1 … DF-16)

These hold for every launch unless the client profile (`~/.claude/sattva-ads/profile.md`) says otherwise. **Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.** "Approver" = the person named in the profile under `## Business` → Approver; no approver there → ask the user who signs off before anything is planned for approval.

| ID | Default | Used by |
|---|---|---|
| DF-1 | A launch covers exactly **one product in one market**, with its own work folder and its own plan. Several product × market pairs are launched one after another. `[RULE]` | DR-6.1 |
| DF-2 | One **approver** signs off both the plan and the activation: the approver named in the profile; ask if none. `[RULE]` | DR-6.6, DR-6.9, DR-6.10 |
| DF-3 | `brief.md` and `plan.md` are written in the profile's brief/plan language (`## Business` → Brief/plan language; none → the language the user writes in); ad copy is always in the market language. `[RULE]` | templates |
| DF-4 | CRM data arrives as a **CSV export** cut by product × status × country. The raw file never enters the work folder; the hashed file exists only until upload and is then deleted; logs keep counts only. `[RULE]` | DR-5.7 |
| DF-5 | **EU contacts** are uploaded only when marketing consent is recorded; an export without a consent field → no EU contacts are uploaded and the plan carries a ⚠️. `[RULE]` | DR-5.8 |
| DF-6 | Prospecting always **excludes** the product's open leads and its customers. `[RULE]` | DR-5.4 |
| DF-7 | No landing page in the market language → **no website route** for that market. `[RULE]` | DR-2.6 |
| DF-8 | **Every video ends on a CTA end card**: a visual pointer (arrow, hand or finger aimed at the button) plus action text in the ad language. A video without one is not launch-ready. `[RULE]` | DR-4.9 |
| DF-9 | The plugin does not invent creatives: it inventories what exists and briefs what is missing. Missing assets are made from real footage with `meta-creative-production` (no generated people, product or results) or by a named person. `[RULE]` | DR-4.7 |
| DF-10 | Fewer ads than the target count per ad set only with the approver's explicit acceptance. `[RULE]` | DR-4.7 |
| DF-11 | Before planning, the ad account is **read** through the MCP (read-only); the user is asked only when the MCP is not connected. `[RULE]` | DR-6.7 |
| DF-12 | Everything is created **PAUSED**. Activation needs a separate yes from the approver that **states the daily amount**; every later budget, status, targeting or audience change needs its own yes. `[RULE]` | DR-6.6 |
| DF-13 | Each created ID is logged immediately; a failed build resumes from the log. Nothing is ever deleted (ads, audiences, creatives); sites and creative files are never edited. `[RULE]` | DR-6.8 |
| DF-14 | Reviews on **days 3, 5 and 7**. Day-7 stop rule: an ad set that spent **≥ 3 × target CPQL** with **0 qualified leads** → propose a pause. `[RULE]` | DR-6.9 |
| DF-15 | A rejected ad is fixed and resubmitted only after the approver's yes; it is never deleted. `[RULE]` | DR-6.10 |
| DF-16 | Daily budget and target CPQL are **written by the approver** into `brief.md` (the profile's default CPQL may be proposed, never a budget); the agent never fills them in. `[RULE]` | DR-6.3, §8 |

## 1. Objective

| ID | Rule | Source |
|---|---|---|
| DR-1.1 | Cold campaigns for a considered B2B purchase (price on request, deal closed in the CRM) use the **Leads** objective. Campaign-type notes: [CAMPAIGN-ENGINES](../../meta-ads-audit/references/CAMPAIGN-ENGINES.md) §5. | [META:HC-1438417719786914] |
| DR-1.2 | **No cold Sales objective** for high-ticket goods: the sale lands long after the attribution window closes. | [META:HC-460276478298895] [RULE] |
| DR-1.3 | **Engagement / video-view** campaigns serve only to grow an engager or video-viewer pool for later retargeting. They are not a lead source and are never judged on leads. CAMPAIGN-ENGINES §2. | [RULE] |
| DR-1.4 | A **retargeting** campaign starts only once each warm pool holds roughly 500–1,000 people; targeting is restricted to that pool (audience suggestions off); budget about $1/day per 1,000 people in the pool; objective follows the destination (Leads). CAMPAIGN-ENGINES §7; CRM pools: [CRM-AUDIENCES](../../meta-audiences-crm/references/CRM-AUDIENCES.md) §7–8. | [META:HC-938372127764391] [RULE] |
| DR-1.5 | Special ad category: usually none. Tick Financial products & services only when the offer includes financing — and then lookalikes are unavailable (DR-5.5). | [META:DEV-special-ad-category] [META:HC-164749007013531] |

## 2. Conversion location (lead route)

Route detail: [LEAD-GEN](../../meta-lead-gen/references/LEAD-GEN.md) §1–3. Tracking status, language URLs and claim risk of each site: client profile → `## Sites` (missing → ask the user, or run `meta-tracking`).

| ID | Condition on the landing site | Route |
|---|---|---|
| DR-2.1 | Tracking **Verified** (a real test submission shows PageView + Lead in Test Events) **and** a page in the market language exists | **Website** form optimising for `Lead`. [RULE] |
| DR-2.2 | Tracking Partial / Unknown / Missing / Restricted | **Instant form, Higher intent** (mobile Facebook/Instagram feed), or WhatsApp (DR-2.3), or ⏸️ until `meta-tracking` reports Verified. Never send website traffic to an unverified site. [META:HC-252352181957512] |
| DR-2.3 | The sales team replies on WhatsApp quickly and the CRM keeps `ctwa_clid` | **Click-to-WhatsApp** (Leads objective, messaging destination). [META:DEV-conversions-api-business-messaging] |
| DR-2.4 | The landing page's claim risk in the profile `## Sites` is "high" | Instant form, or have the page fixed first via `meta-creative` — Meta reviews the destination as well. [META:HC-204798856225114] |
| DR-2.5 | Instant form chosen | One form per language; 3–5 business questions, none about health; privacy URL; `tracking_parameters` = product + market + language; leads must reach the CRM inside the 90-day download window. LEAD-GEN §2, §6. [META:HC-144047185946009] [META:HC-219356599612120] [META:HC-1526849577619206] |
| DR-2.6 | **No page in the market language** | ⏸️ website route blocked; offer an instant form in that language or a site that has the language version. DF-7 [RULE] |

## 3. Performance goal

| ID | Rule | Source |
|---|---|---|
| DR-3.1 | Begin with **Maximise number of leads**. Judge on the CRM qualified rate and the cost per qualified lead, not on CPL alone. | [META:HC-782657799338685] LEAD-GEN §8 |
| DR-3.2 | Move to **Maximise number of qualified leads** (Conversion leads) only once Conversions API for CRM is live **and** the fit guideline is met: Lead ID stored, ≥ 200 leads/month, daily upload, target stage reached within 28 days, stage rate 1–40%. Instant forms only, until website leads have been tested in Events Manager. | [META:DEV-conversion-leads-integration] [META:DEV-crm-3-implementing] LEAD-GEN §4–5 |
| DR-3.3 | Maximise value of conversions: out of reach at low volume unless the client's data shows ≥ 5 distinct values and 100+ conversions in 14 days. | [META:HC-782657799338685] |

## 4. Format mix (from the creatives inventory)

Specs and safe zones: [CREATIVE-SPECS-POLICY](../../meta-creative/references/CREATIVE-SPECS-POLICY.md) §1; build standard: [AUDIENCES-CREATIVE](../../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §6. Flags in `creatives.md` come from `scripts/creative_inventory.py`.

| ID | Asset on hand | Use | Source |
|---|---|---|---|
| DR-4.1 | 9:16 video ≥ 1080×1920 | Reels / Stories asset; keep text out of the top 14%, bottom 35% and 6% at each side | [META:HC-682655495435254] [META:MB-ads-guide-reels] |
| DR-4.2 | 4:5 (preferred) or 1:1 video or image, ≥ 1080 wide | Feed asset; pair it with a 9:16 version of the same idea inside one ad | [META:HC-682655495435254] [META:HC-469767027114079] |
| DR-4.3 | ≥ 3 related images in one Feed ratio (4:5 or 1:1), or a product range | **Carousel** (up to 10 cards, Stories excluded). Cannot be combined with dynamic language optimisation, which takes single image/video only | [META:HC-594069204359830] [RULE] |
| DR-4.4 | One strong image | Single-image ad | [RULE] |
| DR-4.5 | Target per ad set: **about 6 different ads** (5 is acceptable), mixed formats, one buyer category per ad set. Each ad: **2 primary texts × 4 headlines** + a description; CTA `GET_QUOTE`, or Learn More, for leads | [META:DEV-lead-ads-create] [RULE] |
| DR-4.6 | **Advantage+ creative enhancements off** (check again after duplicating); no machine translation of health-adjacent copy | [META:HC-297506218282224] [META:HC-1498029841494157] |
| DR-4.7 | Inventory gap (no 9:16 video, no Feed asset, < 6 assets, low resolution, over limits) | Record it under "Creative gaps" in plan.md with a short brief per missing asset (ratio, size, length, angle, safe zone; for video the end card, DR-4.9) and who makes it. Produce it with `meta-creative-production` from real footage once the copy is approved, or name who shoots it. Fewer ads only with the approver's explicit acceptance. DF-9, DF-10 [RULE] |
| DR-4.8 | Upload through the MCP: image ≤ 30 MiB, video ≤ 500 MiB; anything larger goes through Ads Manager | [META:DEV-ads-mcp-tools-catalog] |
| DR-4.9 | **Each video closes on an explicit CTA end card** — pointer (arrow, hand or finger aimed at the button) plus action text in the ad language. Without it the video is **not launch-ready** → brief, then fix with `meta-creative-production`. Confirm it on the `*.lastframe.png` the script writes (`end_card_check: pending visual check` → ✅ / ❌). | DF-8 [RULE] CREATIVE-SPECS-POLICY §1 |

## 5. Audience

Detail: [CRM-AUDIENCES](../../meta-audiences-crm/references/CRM-AUDIENCES.md) §5–8; cold audiences: [AUDIENCES-CREATIVE](../../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §1–2.

| ID | Rule | Source |
|---|---|---|
| DR-5.1 | The default cold ad set is **broad**: locations + exclusions + Advantage+ audience. Interests or job titles serve as a hint or a separate test, never the default. | [META:DEV-targeting-search] [RULE] |
| DR-5.2 | A **CRM lookalike** ad set is tested only when the seed of qualified leads or customers matches **≥ 100 people in each country** of the ad set (1,000–5,000 is better). It runs as **one test ad set next to broad**, not as the default. Under 100 → no lookalike (or `allow_international_seeds`, flagged). | [META:DEV-lookalike] [META:HC-465262276878947] |
| DR-5.3 | Advantage+ lookalike is switched on by default, so the lookalike acts as a suggestion unless turned off. The lookalike's geography is the ad set's locations. | [META:HC-1212225059146059] [META:HC-465262276878947] |
| DR-5.4 | Prospecting **always excludes** the product's leads in progress and its customers (from the same CRM export), plus form submitters and disqualified contacts. Exclusions stay hard under Advantage+ audience. | DF-6 [META:HC-938372127764391] |
| DR-5.5 | Special ad category ticked → no lookalikes. Audience names contain product / stage / market / period only — never health words (error 471). The consent question is answered before any upload. | [META:HC-164749007013531] [META:LEGAL-customaudience] [META:DEV-custom-audiences] |
| DR-5.6 | Age 18+ whenever the ad or the landing page touches weight loss, cosmetic results or similar claims; otherwise set a minimum age only where the law needs one. | [META:TC-health-2026-07] [RULE] |
| DR-5.7 | **CRM data = CSV export** (product × status × country). The raw file never enters the work folder; the hashed file (SHA-256 after Meta's normalisation, [CRM-AUDIENCES](../../meta-audiences-crm/references/CRM-AUDIENCES.md) §2) lives only until upload and is then deleted; logs hold counts only. | DF-4 [META:DEV-custom-audiences] |
| DR-5.8 | **EU contacts:** upload only those with recorded marketing consent. Export without a consent field → leave out every EU contact and put a ⚠️ in plan.md. | DF-5 CRM-AUDIENCES §9 |

## 6. Structure, budget, naming

| ID | Rule | Source |
|---|---|---|
| DR-6.1 | **One launch = one product × one market** (one country, or several countries sharing a language) = one campaign, one work folder, one plan; further pairs follow one by one; products never mixed. `meta-lead-gen` §7 ("campaign per product line, ad set per language market") agrees when a single market runs; the builder gives each market its own campaign so it has one form language, one budget and one CRM tag. | DF-1 LEAD-GEN §7 |
| DR-6.2 | **One ad set per audience** (broad / CRM lookalike / interest test) inside the campaign. When few leads are expected, use fewer ad sets — each one divides the ~50 results a week that learning needs. | [META:HC-112167992830700] [RULE] |
| DR-6.3 | Testing runs on **ad set budgets** with budget sharing off; Advantage+ campaign budget comes after the test. The amount is always the daily budget the approver wrote into `brief.md` — the plan never proposes one. | DF-16 [META:HC-1388266028979935] |
| DR-6.4 | Use Meta's current terms: "ad set budget" / "Advantage+ campaign budget" (formerly ABO/CBO), "Business Portfolio", "dataset". | [META:HC-511197658391698] |
| DR-6.5 | Names (as in [CHECKLISTS](../../meta-ads-audit/references/CHECKLISTS.md) §1): campaign `Lead – <product> – <market>`; ad set `<audience> – <YYYY-MM-DD> – <category>`; ad `<format> – <angle> – v<n>`; form `<product> <LANG> <YYYY-MM>`. No health or condition words anywhere. | [RULE] |
| DR-6.6 | MCP connected → everything is created **PAUSED**; no MCP → plan plus an Ads Manager checklist. Activation only after the approver's explicit yes **stating the daily amount**; budget and status changes each need their own yes. | DF-2, DF-12 [META:DEV-ads-mcp-tools-ad-creation] |
| DR-6.7 | Before planning, read the ad account through the MCP (read-only: `ads_get_ad_entities`, custom audiences) for active campaigns and overlapping audiences; ask the user only when the MCP is not connected. | DF-11 [META:DEV-ads-mcp-tools-reporting] |
| DR-6.8 | Build log: each created object ID goes into `launch-log.md` **at once**; a failed build is rerun from the log (resume, never re-create); nothing is deleted; everything stays PAUSED. | DF-13 [RULE] |
| DR-6.9 | Reviews on **days 3 / 5 / 7** (7-day windows) through `meta-ads-audit`. **Day-7 stop rule:** ad set spend ≥ 3 × target CPQL (from `brief.md`) with 0 qualified leads in the CRM → propose a pause; the pause itself needs the approver's yes. | DF-14 [RULE] |
| DR-6.10 | Rejected ad: read the reason, propose a policy-safe fix through `meta-creative` (CREATIVE-SPECS-POLICY §4–5), resubmit only after the approver's explicit yes; never delete the ad. | DF-15 [META:HC-1210227555661027] |

## 7. Multi-language

| ID | Rule | Source |
|---|---|---|
| DR-7.1 | **One ad set per language market**; form, creative and landing page share one language. Leave language targeting empty unless the language is a minority one inside the country. | [META:HC-144047185946009] [META:HC-1024084489118213] |
| DR-7.2 | Website route with several languages in one ad: **dynamic language optimisation**, each language pointing to a URL that really exists (open every language URL first). Single image/video only. | [META:HC-594069204359830] CREATIVE-SPECS-POLICY §2 |
| DR-7.3 | Health-adjacent copy is translated by a person; every translated landing page gets the same claims review. | CREATIVE-SPECS-POLICY §2, §4 |

## 8. Missing inputs → ⏸️

A gap is never filled with a made-up number. Mark the plan row ⏸️ and ask:

| Missing | Blocks | Ask |
|---|---|---|
| Daily budget / target CPQL in `brief.md` | Ad set budget rows, stop rule, activation | "Please write the daily budget (currency) and target CPQL for <product> into brief.md" (DF-16) |
| Tracking status of the site (profile `## Sites`) | Website route | Run `/sattva-ads:meta-tracking site <domain>`; instant form meanwhile |
| CRM CSV export (product × status × country) | Lookalike, exclusions | "Export the CRM CSV (product, status, country, consent) — where is it?" → otherwise broad only, exclusions ⏸️ |
| Qualified statuses (profile `## CRM` → Stage mapping) | Judging the plan, goal switch | "Which CRM statuses count as qualified? Target cost per qualified lead, or a max CPL?" |
| Page, Instagram account, ad account, dataset IDs (profile `## Meta`) | Build | Read with `ads_get_ad_accounts`, `ads_get_user_pages` (the Meta app sits in the client's business portfolio; the portfolio owner grants ad-account access); otherwise ask |
| Fewer creatives than DR-4.5 | Ad rows | "Who produces <gap>, and by when?" |
| Privacy URL per language, approved form questions | Form rows | "Privacy URL for <lang>? Are these questions approved?" |
