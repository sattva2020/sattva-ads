# Production rules (HyperFrames / Remotion creatives for Meta)

Tags → URLs in [SOURCE-MAP](../../meta-ads-audit/references/SOURCE-MAP.md). Defaults tagged `[RULE]` are plugin practice; decisions in the client profile (`## Owner decisions`, `## Owner rules`) override them. Specs and copy rules are owned by [CREATIVE-SPECS-POLICY](../../meta-creative/references/CREATIVE-SPECS-POLICY.md) — linked, not repeated beyond what the template needs.

## 1. Sizes and safe zone (what the template enforces)

| Format | Canvas | Placements | Source |
|---|---|---|---|
| 9:16 | 1440×2560 | Reels, Stories | [META:MB-ads-guide-reels] [META:MB-ads-guide-ig-story] |
| 4:5 | 1440×1800 | Facebook / Instagram Feed | [META:MB-ads-guide-video-fb-feed] [META:HC-682655495435254] |
| 1:1 | 1440×1440 | Feed (desktop shows 1:1) | [META:HC-469767027114079] |

- **Safe zone:** keep the top **14%**, bottom **35%** and **6%** each side free of text, logos and product details [META:MB-ads-guide-reels] [META:MB-ads-guide-ig-story]. The template applies the same box to every ratio (`#safe`), because Meta may zoom taller screens and crop outside it [META:HC-682655495435254]. Footage under the end card may fill the frame; nothing readable may sit outside the box.
- **Text:** headline ≤ 27 characters; primary text 50–150, Reels 44 for the hook [META:MB-ads-guide-image-fb-feed] [META:MB-ads-guide-reels]. Only headline + CTA are burned into the video; primary text stays in the ad.
- Both templates (HyperFrames `#safe`, Remotion `src/EndCard.tsx`) use the same box and the same relative text sizes.
- `npx hyperframes check --safe-zone reels` measures the Reels zone on 9:16; on 4:5 and 1:1 use `--safe-zone standard` and confirm the box on the snapshot.

## 2. End card (plugin default, mandatory)

Every video ends with an explicit call to action: an end card with a visual pointer (arrow, or finger/hand pointing at the button) plus action text in the ad's language [RULE]. Template: card ≥ 2.5 s (default 3 s), CTA text = the language row's `cta`, consistent with the ad's CTA button (e.g. `GET_QUOTE`). Proof = the `*.lastframe.png` from `creative_inventory.py`, opened and marked ✅ (DR-4.9). No end card → not launch-ready.

## 2a. Render engine licence

- HyperFrames: open source, no render fee.
- Remotion: free for individuals and companies of up to 3 people; otherwise a Company License — Automators $0.01 per render with a $100/month minimum, or Creators $25/month per seat ([DOC:remotion-license] https://www.remotion.dev/docs/license/pricing, checked 2026-12-05). The approver named in the profile (`## Business` → Approver; none → ask) decides which applies and records it in `launch-log.md` before the first production render with Remotion; prices can change, re-check the page then.

## 3. Forbidden content

- **Generated people:** no AI faces, bodies, hands or voices presented as real customers, staff or experts; no avatar spokespeople (AI-actor UGC) and no fake UGC or staged "customer" clips [RULE].
- **Before/after** transformations and close-ups of bodies — plugin default [RULE], stricter than Meta's 18+ allowance [META:TC-health-2026-07]; a client profile may relax it for products where it is legitimate.
- **Testimonials** in the creative, real or invented [RULE]; operator-business proof (installs, training, showroom) only from client material.
- **The product itself** never generated, retouched into something it is not, or shown with features it lacks; no invented numbers, certifications or results on screen.
- Health-claim wording on screen follows `meta-creative` §4 (block / flag lists) — the end card is copy too.

## 4. AI generation limits (any image/video generation tool)

- Allowed only for a **missing background or b-roll without people** (texture, interior without humans, abstract light), when no client footage covers it.
- Before generating: health-policy check of the prompt and the intended scene (no bodies, no "results", no clinical settings implying treatment) — CREATIVE-SPECS-POLICY §4.
- Record prompt, tool and date per asset in `production/sources.md`; the approver sees it at sign-off.
- Never for the product, people, logos of third parties, or anything that could pass as documentary proof.

## 5. Borrowed patterns (analog skills)

| Tag | Pattern used here | Where |
|---|---|---|
| [ANALOG:remotion-ad-video-skill] | Build only from real product sources (site/URL footage, screenshots); no source → stop, no invented product | SKILL step a |
| [ANALOG:ad-creative-generator] | Template text slots with per-variant length checks before rendering | step b, `build_rows.py` |
| [ANALOG:creative-automation-pipeline] | One brief → all formats and markets by deterministic resize/localisation; generation only for a missing asset | step c |
| [ANALOG:iart-ad-video-skills] | One motion template → batch of variants from a data table, one variable per variant | step d, `rows.json` |

These are practitioner patterns, neither Meta facts nor client decisions.

## 6. Checklist per output

- [ ] Source footage real and listed in `sources.md` (§3, §4)
- [ ] Copy approved; `build_rows.py` 0 errors, warnings resolved (§1)
- [ ] Remotion only: licence confirmed by the approver in `launch-log.md` (§2a)
- [ ] `check` ok / Remotion still; snapshot read: text, button, pointer inside the safe box (§1)
- [ ] ffprobe: canvas and length as planned (`creatives.md`)
- [ ] Last frame: pointer + CTA in the row's language ✅ (§2)
- [ ] No forbidden content (§3); the approver wrote "approve creatives"
