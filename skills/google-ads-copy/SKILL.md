---
name: google-ads-copy
description: "Writes and reviews Google Ads copy and creative briefs for high-ticket B2B lead generation: responsive search ads (counts and lengths per Google docs, pinning by role, qualifying headlines that filter wrong buyers at the cost of CTR, Ad Strength treated as a non-goal), sitelinks, callouts and structured snippets (which asset types to leave off for lead quality, turning off automatically created assets), Display / Demand Gen / Performance Max image briefs (formats, square master, no text or logo overlay on images, real product photos, rules and AI labels for AI-assisted images, no before/after), YouTube video scripts (brand in the first seconds, one objection, one call to action, length per format, voiceover counts as ad copy), a policy check before submission (healthcare and medicines, unreliable claims, health wording such as weight loss, detox, inflammation, cellulite) and copy per market language. Use when the user asks to write or check Google ads, headlines, descriptions, assets or extensions, an image or video brief, a YouTube script, to check copy against Google policy, to handle a disapproved ad, or to write ads for another country or language, or says 'напиши объявления Google', 'адаптивные объявления', 'заголовки для поиска', 'закрепление заголовков', 'расширения', 'быстрые ссылки', 'уточнения', 'структурированные описания', 'креативы для КМС', 'баннеры Demand Gen', 'сценарий видео для YouTube', 'проверь объявление на политику', 'объявление отклонено', 'объявления на немецком'."
argument-hint: "[rsa|assets|images|video|policy|language] <product, market/language, ad group or draft copy>"
---

# Google ads copy (RSA, assets, images, video, policy)

**Purpose.** Write the words and briefs a business buyer sees on Google — specific enough to win the right click, honest enough to lose the wrong one, clean enough to pass review in every language. Output: an RSA set per ad group, an asset package, an image brief, a video script, or a policy verdict with rewrites — all ready for the owner to approve and a person to paste.

**Use for:** responsive search ads · pinning · qualifying copy for high-ticket B2B · Ad Strength questions · sitelinks, callouts, structured snippets · which assets to leave off · automatically created assets · image briefs for Display, Demand Gen, Performance Max and Search images · YouTube scripts (in-stream, in-feed, Shorts, bumper) · pre-submission policy check · disapproved ads · copy per market language.
**Not for:** keywords and negatives (`google-keywords`) · campaign type, budget, bidding, launch plan (`google-campaign-builder`) · PMax asset-group structure and signals (`google-pmax`) · audiences and remarketing setup (`google-remarketing`) · audits (`google-ads-audit`) · Meta copy (`meta-creative`) · generating images or rendering video. The skill never logs into Google Ads and never submits ads: it writes, a person pastes, paused.

## Inputs to ask for

Read the client profile first (`~/.claude/sattva-ads/profile.md`: `## Business`, `## Owner decisions`, `## Owner rules`, `## Sites`, `## Compliance`). Missing field → ask, and mark the dependent check "not assessable". Owner decisions (D<n>) and rules (R<n>) override the defaults below; `## Compliance` restricted wording is always blocked.

1. Product, market and ad language (one product × one market); final URL per language; buyer types; price band or "price on request".
2. Ad groups with their keywords (from `google-keywords`), or the campaign type for images and video.
3. Facts the owner can document: price floor, models, specs, warranty, delivery and installation time, service area, certifications, installs, client permissions, payback numbers.
4. The real first step (demo, quote, needs call) and what is **not** offered (consumer version, rental, used).
5. Owner decisions on lead form, call, price and promotion assets, competitor names, AI Max.
6. For images and video: real photos and footage available, permissions, logo; for video: the top objection from sales or CRM loss reasons; audience warm or cold.
7. For a review: the exact draft text, image or script, the landing pages, and for a disapproval the policy Google names.

## Workflows

**A. RSA set for an ad group** — [google-rsa](references/google-rsa.md)
1. Mode: standard or qualifying — §5. 2. One RSA per ad group — §2. 3. Pools by role: 5 / 5 / 5 headlines, 2 / 2 descriptions, paths, final URL — §3–4; specs §1. 4. Ad Strength note — §6. 5. Policy check (workflow E). 6. Checklist — §9.

**B. Asset package** — [google-assets](references/google-assets.md)
1. Core set: sitelinks, callouts, snippets — §2. 2. Gate or leave off lead form, call, message, location, price, promotion — §3. 3. Turn off generated assets, record the UI state — §4. 4. Checklist — §5.

**C. Image brief (Display, Demand Gen, PMax, Search images)** — [google-image-creatives](references/google-image-creatives.md)
1. Where it runs and Health-category limits — §1. 2. Formats, square master — §2. 3. Content rules — §3. 4. AI-assisted rules — §4. 5. Brief per concept — §5; text fields — §6.

**D. YouTube script** — [google-video-scripts](references/google-video-scripts.md)
1. Format and length — §1. 2. Four beats: brand, one objection, one offer, one call to action — §2. 3. Spoken-claim check — §3. 4. Production rules — §4. 5. Hand-over table + clean voiceover — §5.

**E. Policy check before submission** — [google-policy-check](references/google-policy-check.md)
1. Collect every text, image, voiceover and URL in every language — §1, §5. 2. Policies — §2. 3. Wording tiers and rewrite — §3. 4. Market differences — §4. 5. Verdicts + owner sign-off — §5. Disapproved ad — §6.

**F. Another market or language** — [google-rsa](references/google-rsa.md) §8, [google-video-scripts](references/google-video-scripts.md) §6: brief in the owner's language → native copy per market → lengths re-checked → policy check per language.

Worked examples: [examples/rsa-set.md](examples/rsa-set.md) (RSA, assets, policy check) · [examples/video-script.md](examples/video-script.md) (warm in-stream + Shorts).

## Output format

Render as Markdown (no code blocks around tables). Briefs and verdicts in the owner's language; ad copy in the market language with an owner-language gloss column.
- **RSA:** `Pin | # | Headline | Chars | Role | Gloss` (15 rows) · `Pin | # | Description | Chars | Gloss` (4 rows) · paths · final URL · expected Ad Strength note.
- **Assets:** `Sitelink | Chars | Description 1 | Description 2 | URL` · callouts · snippets · "Off, and why".
- **Image brief:** `Concept | Purpose | Source photo(s) | Ratios | Subject and setting | Must not show | Logo | Permission | Approved`.
- **Video script:** header line · `Time | Visual | Voiceover | On-screen text | Gloss | Claim check` · clean voiceover + word count.
- **Policy check:** `Item | Quote | Verdict OK/FLAG/BLOCK/PAGE | Rule / tag | Fix` · Health-category impact · "Needs from owner".

## Rules

- Never invent numbers, results, testimonials, certifications or client names; owner facts only, else `{placeholder}` and a question [RULE].
- Platform facts carry `[GOOGLE:…]` tags (tag → URL in `../google-ads-audit/references/google-source-map.md`); own heuristics carry `[RULE]`. Numeric thresholds are practitioner heuristics, not Google benchmarks. Not in the docs sheet → "(not verified in Google docs)". Wherever the UI or a date is unclear: "check in the account".
- RSA limits: 3–15 headlines of 30, 2–4 descriptions of 90, 2 paths of 15; text that must always show is pinned to headline 1, headline 2 or description 1 [GOOGLE:HC-7684791]. Show the character count of every line.
- Judge copy by cost per qualified lead, not CTR, Quality Score or Ad Strength. Google: Ad Strength "isn't used to calculate Ad Rank, Quality Score, or auction wins" [GOOGLE:HC-9921843]; Quality Score is a diagnostic, not a KPI [GOOGLE:HC-6167118]. Pinning can lower Ad Strength; this skill accepts that [RULE]. Pins are ignored when Final URL expansion is on, so the pinned scheme assumes it is off (check each campaign; AI Max may have been switched on by an automatic upgrade) [GOOGLE:HC-15910187] [GOOGLE:HC-11259373].
- Qualifying headlines stay even when CTR falls; roll back only on cost per qualified lead [RULE].
- Lead form, call and message assets off unless the owner decides otherwise; generated assets (account-level automated assets, incl. automated promotions and location) and AI Max text customization off [RULE] [GOOGLE:HC-7175034] [GOOGLE:HC-15910187]; auto-apply off [GOOGLE:HC-10279006].
- Images: real product photos first, no text or logo overlay (Search image assets are rejected with overlays), no before/after, no AI faces or AI-made results [RULE] [GOOGLE:POL-10347108]. Search image assets need an account older than 60 days with good policy history: check eligibility first [GOOGLE:POL-10347108].
- Every AI-generated or AI-edited image or video gets an AI label; required when shown in the EEA, California and New York; Google may add one itself and it cannot be removed [GOOGLE:HC-17140115] [GOOGLE:POL-17257106].
- Voiceover, captions and on-screen text are ad copy and get the same policy check [RULE].
- No health or condition claims; Block / Flag tiers in [google-policy-check](references/google-policy-check.md) §3 [GOOGLE:POL-176031] [GOOGLE:POL-15936857]. Treatment or condition wording can put the ad in the Health sensitive category and switch off remarketing and Customer Match; the promoted product and landing page decide the category, not the wording alone [GOOGLE:POL-16701855]. Payback and revenue claims need the owner's calculation with visible assumptions, else FLAG [GOOGLE:POL-15936857] [GOOGLE:POL-6020955].
- Ad language = keyword language = landing-page language; the Search language setting is gone from September 2026 [GOOGLE:HC-1722078]. Write per market, native review, never a literal translation [RULE].
- The account owner approves every ad, asset, image and script before it goes live; build paused; never delete ads or assets — pause them [RULE].
- One launch = one product × one market; plans and briefs in the owner's language, ad copy in the market language [RULE].

## Live data (optional)

The official Google Ads MCP server can read ads and assets via GAQL; its write tools are limited to creating assets and labels, behind a validate-then-confirm step [GOOGLE:DEV-MCP]. This skill uses it read-only (current ads and assets; disapproval details only as far as the read returns them); setup and safety in `google-ads-audit`. Record the date of every read.

**Neighbour skills:** the Google entry [google-start](../google-start/SKILL.md) (entry, routing, launch pipeline) · [google-keywords](../google-keywords/SKILL.md) (ad groups and keywords the copy answers) · [google-campaign-builder](../google-campaign-builder/SKILL.md) (puts the approved copy into the launch plan) · [google-pmax](../google-pmax/SKILL.md) (asset groups, AI Max) · [google-remarketing](../google-remarketing/SKILL.md) (audiences for image and video ads; Health-category limits) · [google-tracking-ga4](../google-tracking-ga4/SKILL.md) (call tracking if calls are allowed) · [google-ads-audit](../google-ads-audit/SKILL.md) (ad and asset checks, disapprovals) · [meta-creative](../meta-creative/SKILL.md) (Meta copy) · [meta-creative-production](../meta-creative-production/SKILL.md) (renders approved scripts and stills)

## Files

- `references/google-rsa.md` — RSA specs, one RSA per ad group, pinning by role, writing rules, qualifying copy, Ad Strength (Google's definition), AI Max generated text, multi-language copy, checklist
- `references/google-assets.md` — how assets serve, core set with Google specs, assets to leave off, automated assets and how to switch them off, checklist
- `references/google-image-creatives.md` — where images run, formats and square master, content rules, AI-assisted rules and AI labels, image brief, text fields
- `references/google-video-scripts.md` — formats and length targets, four-beat structure, warm vs cold, spoken claims, production rules, hand-over format, languages
- `references/google-policy-check.md` — scope, Google policies (healthcare, unreliable claims, misrepresentation, editorial, destination, Health sensitive category), health wording tiers, market differences, procedure, disapprovals
- `examples/rsa-set.md` — illustrative RSA, assets and policy check for a fictional advertiser
- `examples/video-script.md` — illustrative warm in-stream script with a Shorts cut
