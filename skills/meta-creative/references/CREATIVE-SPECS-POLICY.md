# Creative specs, languages, B2B angles and health-copy review

Meta facts checked 2026-12-05; tag → URL in [`../../meta-ads-audit/references/SOURCE-MAP.md`](../../meta-ads-audit/references/SOURCE-MAP.md). The general creative method and compliance basics live in [`../../meta-ads-audit/references/AUDIENCES-CREATIVE.md`](../../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §6–7 — linked, not repeated. Defaults tagged `[RULE]` are plugin practice, not Meta policy; decisions in the client profile (`## Owner decisions`, `## Owner rules`) override them.

## 1. Placement specs, safe zones, text lengths

| Placement | Ratio (recommended) | Size | Video length / file | Text | Source |
|---|---|---|---|---|---|
| Facebook Feed image | 4:5 (also 1.91:1, 16:9, 1:1) | 1440×1800; min width 600 px; ≤ 30 MB | — | primary text 50–150 chars, headline 27 | [META:MB-ads-guide-image-fb-feed] [META:HC-682655495435254] |
| Facebook Feed video | 4:5 (desktop shows 1:1) | 1440×1800, H.264, AAC ≥ 128 kbps | 1 s – 241 min, ≤ 4 GB | 50–150 / 27 | [META:MB-ads-guide-video-fb-feed] |
| Instagram Feed | 4:5 recommended for images | min 1080×1080 | — | — | [META:HC-682655495435254] [META:HC-469767027114079] |
| Instagram Reels | 9:16 | 1440×2560 | 0 s – 15 min, ≤ 4 GB | primary text **44 chars** | [META:MB-ads-guide-reels] |
| Instagram Stories | 9:16 (page summary says 2:3 — inconsistent) | 1440×2560 | 1 s – 60 min; ≥ 16 s may split into ≤ 3 cards | primary text 125 | [META:MB-ads-guide-ig-story] [META:HC-682655495435254] |

- **Safe zone (Reels, Stories):** keep the top **14%**, bottom **35%** and **6%** each side free of text, logos and product details [META:MB-ads-guide-reels] [META:MB-ads-guide-ig-story]. On screens taller than 9:16 Meta may zoom (cropping outside the safe zone) or letterbox [META:HC-682655495435254].
- **Minimum image pixels:** FB Feed 1080×1080 (1:1) or 1440×1800 (4:5); IG Feed/Stories/Reels and FB Stories/Reels 1080×1080 [META:HC-469767027114079]. Files of 1080×1920 / 1080×1350 / 1080×1080 are workable minimums [RULE]; Meta's recommended files are larger.
- **Default deliverables per concept:** 4:5 1440×1800 + 9:16 1440×2560 with the safe zone; hook in the **first ~44 characters** of primary text (Reels limit), headline ≤ 27 characters.
- **Lead ads** have the same creative and text requirements as link ads [META:HC-1019886738092553].
- **Video end card (plugin default, mandatory)** [RULE]: **every video creative ends with an explicit call to action** — an end card with a visual pointer (arrow, or a finger/hand pointing at the button) plus action text in the ad's language (e.g. "tap", "learn more", "request a quote" — translated). Minimum requirement, not optional; keep it inside the safe zone and consistent with the ad's CTA button (e.g. `GET_QUOTE`). A video without it is not launch-ready → brief to fix. Check: the last frame (`*.lastframe.png` from `meta-campaign-builder/scripts/creative_inventory.py`) or watch the ending.
- **Enhancements:** ~30 Advantage+ creative enhancements, some on by default, all can be turned off; health/pharma verticals and special ad categories may not get all generative-AI features [META:HC-297506218282224]. Skill default: **off** (music on stills is the only one worth keeping) [RULE]; check again after duplicating.

## 2. Multi-language ads ↔ WordPress language versions

- With no language chosen, Meta shows ads to people it predicts understand the creative's language [META:HC-1852644738394400]; language targeting only for a minority language inside a country [META:HC-1024084489118213].
- **Dynamic language optimisation:** one ad, default language + **up to 48 more**; per language: headline, primary text, image and — for traffic, engagement, leads or sales — a **language-specific URL**. Single image or video only; no dynamic creative; not for Instant Experience or messaging destinations; moving to a "Translations" step; reporting by language; don't combine with AI text translations [META:HC-594069204359830].
  - Map each language to the matching WP version (WPML / TranslatePress / Polylang, see [SITES-PRODUCTS](../../meta-ads-audit/references/SITES-PRODUCTS.md)) and **open every URL** before building: a missing translation sends people to a 404 or the wrong language.
  - The translated landing page must carry the same compliant claims as the ad (§4) — check translated pages too; risky wording often survives in translations.
- **AI text translations:** primary text + headline, from English to a fixed list (ES, PT, ZH, FR, DE, HI, TL, VI, BN, AR, ID, IT; plus DE→EN, ES→EN); **can't be edited** [META:HC-1498029841494157]. Skill uses: human translations for regulated health-adjacent copy; no AI translations.
- **Instant forms** are single-language — one form per language, matched to the ad's language [META:HC-144047185946009] (`meta-lead-gen`).

## 3. Creative system (applied to B2B equipment)

Method — categories, diversification, near-duplicate penalty, ~6 ads per ad set, 2 primary texts × 4 headlines + description, enhancements off, research in the Ad Library — is in [AUDIENCES-CREATIVE](../../meta-ads-audit/references/AUDIENCES-CREATIVE.md) §6 [RULE]. Lead-ad angles to rotate: curiosity, instant value, problem/solution, authority, transformation, tangibility [RULE]; sales copy is built from Desire + Justification (+ Belief) [RULE].

**Category = buyer type or business situation** (one per ad set):
- spa / med spa adding a premium service · fitness club adding recovery · clinic / longevity centre · hotel wellness area · distributor / dealer for a territory · studio replacing an outdated device.

**B2B angles for equipment buyers:**
| Angle | What to say | Proof to show |
|---|---|---|
| Business case / ROI | price per session the operator can charge, sessions per day, payback **from the client's own calculator or data** | ROI calculator page on the client's site, if one exists; never an invented figure |
| Operating model | power and space needs (e.g. no consumables), footprint, staff needed, session length | spec sheet, floor-plan render |
| Client experience (framed compliantly) | what the operator's customers experience and say — "clients ask for it", "fills off-peak hours" | operator testimonials about the business, not health outcomes |
| Installation, training, support | delivery, installation, staff training, warranty, service, showroom visit | photos of installs, training sessions, service map |
| Credibility | manufacturer, countries served, installs, certifications **the client can document** | install photos, trade-show footage |
| Distribution | territory partnership, dealer margins | "Become a distributor" page |

Desire (grow revenue / stand out) + Justification (numbers, support) + Belief (other operators did it) maps onto these angles.

## 4. Health & wellness copy review

**Policy basis:** Health & wellness policy, changelog **22 Jul 2026** [META:TC-health-2026-07]; personal attributes [META:TC-personal-attributes].

**Block (rewrite before launch):**
- Cure or treatment claims for diseases — "cold that heals", "effective therapy for rheumatic diseases", lists of diseases or conditions. Symptom-management wording is allowed; cure claims for listed incurable diseases are not [META:TC-health-2026-07].
- Weight-loss promises without qualifiers or with timeframes — "lose X kg in Y days", "perdere peso in eccesso senza sforzo" ("lose excess weight effortlessly") [META:TC-health-2026-07].
- Results attributed **solely** to a wearable or device ("the machine burns the fat for you") [META:TC-health-2026-07].
- Negative self-perception or body shaming; close-ups pinching body fat [META:TC-health-2026-07].
- Asserting or implying the viewer's health attributes ("Struggling with joint pain?") [META:TC-personal-attributes].
- Clickbait or sensational health claims [RULE].

**Flag for human review (caution, not a named Meta rule):** "detox / detoxification", "fat burning", "slimming / macchine dimagranti / аппараты для похудения", "cellulite reduction", "anti-inflammatory / reduces inflammation", "cellular rejuvenation", "nervous system rebooting", "protect joints". Meta doesn't name "detox" explicitly — flagging it is the skill's caution.

**Risky phrases to look for on landing pages** (scan every language version; the client's site list, snapshot and claim risk: client profile → `## Sites`; missing → ask the user):
| Risk | Typical page phrases |
|---|---|
| High | "for weight loss & slimming", "effective fat burning", "cellulite reduction", "skin tightening & detoxification", "lose excess weight effortlessly", "slimming machines", relief-from-inflammation promises |
| Medium-high | "heals", lists of rheumatic, joint or chronic conditions, "burn fat, protect joints, restore vitality", "deep cellular rejuvenation", "reduce inflammation" |
| Medium | "detox", "respiratory recovery", "nervous system rebooting", "improved circulation and skin tightening" |
| Low-medium | "reducing oxidative stress and supporting cell health" |

The ad review covers the destination too [META:HC-204798856225114] — a clean ad pointing to these pages can still be rejected. Report page fixes to the client; the skill does not edit sites.

**Rewrite pattern:** move from the end-user's body to the operator's business — "a recovery service your members book again" instead of "burns fat"; "a premium session for your spa menu" instead of "heals inflammation".

**18+ targeting:**
- **Not required** for general wellness goods and services such as fitness services and equipment and health clubs [META:TC-health-2026-07] — B2B equipment ads to operators usually fall here.
- **Required** for weight-loss, supplement and cosmetic products/procedures; cosmetic procedures named include non-ablative laser rejuvenation, photo or laser treatments, skin rejuvenation, microneedling [META:TC-health-2026-07]. An ad that frames a fitness device as weight loss, or a light device as skin rejuvenation, needs 18+ (interpretation of the category, not a Meta statement for these devices).
- Skill default: target 18+ anyway — cheap insurance for B2B [RULE]. With Advantage+ audience, minimum age accepts 18–25 [META:DEV-advantage-audience].

**Before/after (22 Jul 2026 policy):** cosmetic products, procedures and surgeries may show before/after transformation, and weight-loss product ads may show impact and time to results, **only when targeted 18+**; pinching close-ups and negative statements stay banned [META:TC-health-2026-07]. The skill follows Meta's current policy but, as a stricter default [RULE], prefers business-outcome visuals for B2B and avoids body transformations; the client profile may allow more.

**Google Ads (checked 2026-12-06)** — when the same copy runs on Google:
1. Healthcare and medicines policy: no claims that a product prevents, cures or treats a disease [GOOGLE:POL-176031] [GOOGLE:POL-15595718].
2. Misleading claims: no miracle cures, no weight loss promised in a time frame or with little effort [GOOGLE:POL-15936857].
3. Testimonials with specific results need a visible "results vary" disclaimer [GOOGLE:POL-15936857].
4. Google may defer to local regulators on health claims — check each market separately [GOOGLE:POL-15936857].
5. Ads about physical or mental health conditions, treatments, medical devices or cosmetic procedures fall into the "Health" sensitive interest category: no advertiser audiences at all (remarketing, Customer Match, lookalike, custom segments outside Display, audience expansion); the restriction can apply to the whole domain [GOOGLE:POL-16701855].
6. In that category Demand Gen may be restricted from serving [GOOGLE:POL-143465].
7. Voiceover, captions and image content are reviewed like ad text [RULE].
8. Detox, cellulite and inflammation are not named by Google; flagging them is our own caution [RULE].
Tag URLs: [google-source-map](../../google-ads-audit/references/google-source-map.md).

## 5. Rejection and re-review

- Rejected ad: **edit** it (automatic re-review) or **Request review** in Business Support Home; Meta aims to decide **within 48 h**; a reversal doesn't count as a violation; after a second rejection no further review request for that ad. **Don't delete** a rejected ad — deleting may lose the right to appeal; editing or deleting doesn't remove the violation [META:HC-1210227555661027].
- Wrongful rejection → appeal; genuine breach → fix and resubmit [RULE]. Most reviews within 24 h; ads can be re-reviewed while live [META:HC-204798856225114].
- Log every rejection: ad ID, policy cited, copy/visual/landing page suspected, action, outcome.

## 6. Creative and copy checklist (per ad)

- [ ] Category = one buyer type / situation for the ad set (§3)
- [ ] Hook in the first ~44 characters; headline ≤ 27; 2 primary texts × 4 headlines + description (§1)
- [ ] Sizes: 4:5 (Feed) + 9:16 (Reels/Stories) with the 14% / 35% / 6% safe zone (§1)
- [ ] **Video: ends with a CTA end card — visual pointer + action text in the ad language** [RULE] (§1)
- [ ] No block items; flag items reviewed by a human (§4)
- [ ] 18+ decision recorded; before/after only under §4 rules
- [ ] Language: copy, form and landing URL in the same language; URL opened (§2)
- [ ] Enhancements off (§1); landing page claims checked (§4)
