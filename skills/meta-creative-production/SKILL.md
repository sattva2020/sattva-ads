---
name: meta-creative-production
description: "Turns approved creative briefs and copy into finished Meta ad creatives with HyperFrames (default) or Remotion: real product footage full-bleed, a CTA end card (pointer + action text in the ad language), one render per language × format (9:16, 4:5, 1:1) plus stills, checked against the Meta safe zone and the end-card rule before the approver signs off. Use when the creatives inventory shows gaps or a video without an end card, when the user asks to make, render, resize or localise ad videos or static ads, add an end card, or produce creatives for a launch folder. Never invents the product, people or results."
argument-hint: "<launch folder ./ads/<date>-<product>-<market>> [languages] [formats]"
---

# Meta creative production (HyperFrames or Remotion)

**Purpose.** Close the creative gaps of one launch (1 product × 1 market, possibly several languages) with on-spec videos and stills built from the client's **real** footage, deterministically: one template, one variable changed per variant, every output ends with the CTA end card [RULE]. Rules and tags: [PRODUCTION-RULES](references/PRODUCTION-RULES.md). Example: [production-example](examples/production-example.md).

**Use for:** gaps / ❌ end cards from `meta-start` step 4 or DR-4.7 / DR-4.9 · language × format batches · end card added to existing footage · stills (static ads) from the end-card frame.
**Not for:** writing or approving copy (`meta-creative`), campaign structure (`meta-campaign-builder`), generating people, testimonials, before/after or UGC-style avatars (forbidden).

## Inputs (from the launch folder)

1. `brief.md` (product, market, landing URL per language) and the production brief for each gap (`plan.md` "Creative gaps").
2. `creatives.json` from [creative_inventory.py](../meta-campaign-builder/scripts/creative_inventory.py) — what exists, ratios, end-card status. Reuse it; never re-inventory by hand.
3. **Approved copy table** `production/copy.csv`: `lang, headline, cta` (+ optional `primary_text, url`), one row per language, approved by `meta-creative` compliance review.
4. Languages × formats to make (default 9:16 + 4:5; add 1:1 only if asked), brand colour, logo file (optional), pointer kind (`finger` / `arrow`).
5. Real product footage or photos (client files, site media with permission).

Missing → ask; never assume.

## Engine choice

| | HyperFrames (default) | Remotion (second engine) |
|---|---|---|
| Template | `assets/hf-template` (HTML + GSAP) | `assets/remotion-template` (React, composition `AdVideo`) |
| Formats / lengths | one project copy per format, length stamped in (variables cannot change canvas or root duration) | **one project for every format and length**: `calculateMetadata` sets width/height from `format` and duration = video + 3 s from `videoDurationSec`, per row |
| Rows | `rows.json` per format | one `rows.json` = `[{name, props}]` for all languages × formats |
| Licence | free (open source) | free for individuals and companies of up to 3 people; otherwise Company License — Automators $0.01/render ($100/month minimum) or Creators $25/month per seat ([DOC:remotion-license], checked 2026-12-05) |
| Status | default, already tested with this skill | tested 2026-12-05 on a synthetic test clip (3 formats, pl + en) |

- **Default HyperFrames**: free and already proven here.
- **Remotion** when each video's length or size must come from data (mixed source lengths in one batch, many formats from one table) or richer React components are needed (data-driven layouts, `@remotion/*` effects).
- ⏸️ **Licence gate (Remotion):** the approver named in the profile (`## Business` → Approver; none → ask) confirms which licence applies (free ≤ 3 people, or a Company License) and records it with the date in `launch-log.md` **before the first production render**. Test renders on sample footage are fine before that.
- Same gates for both engines: real footage (a), approved copy and text fit (b), safe zone and look at the last frame (e), `creative_inventory.py` on the outputs and every `*.lastframe.png` opened (g), approver sign-off (h).

## Workflow (gated)

Work in `production/` inside the launch folder: the work folder from the profile (`## Business` → Work folder), default `./ads/<date>-<product>-<market>/`. Status markers as in `meta-start`.

Each step has a gate; a ⏸️ stops the run at that step.

**a. Source check** [ANALOG:remotion-ad-video-skill] — real footage or photos of *this* product exist (client file or site media). None → ⏸️ STOP and ask the client; never invent or generate the product.
Gate: every source listed in `production/sources.md`.

**b. Copy gate + text-fit** [ANALOG:ad-creative-generator] — copy approved in `meta-creative` (date in plan.md). `build_rows.py` fails on empty fields and warns on headline > 27, CTA > 20 chars (button), translation > 30% longer than English. Warnings → shorten with `meta-creative` and re-approve, or the approver accepts them.
Gate: 0 errors.

**c. Deterministic assets** [ANALOG:creative-automation-pipeline] — crop, resize and localise from the one source (the template's `object-fit: cover` serves every ratio). AI only for a missing background / b-roll **without people**, after the health-policy check ([rules](references/PRODUCTION-RULES.md) §4).
Gate: origin of each asset in `sources.md`.

**d. Rows** [ANALOG:iart-ad-video-skills] — one variable changes per variant, language × format grid:
```
python "${CLAUDE_SKILL_DIR}/scripts/build_rows.py" --copy production/copy.csv --video <source.mp4> --product <slug> --template "${CLAUDE_SKILL_DIR}/assets/hf-template" --out production --formats 9:16,4:5 --brand "<Product · site>" [--brand-color "#hex"] [--pointer finger|arrow] [--logo assets/logo.png]
```
→ `production/9x16/`, `production/4x5/`, `production/1x1/` (HyperFrames projects) each with `rows.json`. Gate: exit 0.
Remotion: same command with `--engine remotion --template "${CLAUDE_SKILL_DIR}/assets/remotion-template"` (no `--endcard`: fixed 3 s; `--logo` = file in `public/`) → one project `production/remotion/` (footage copied into `public/`, no `node_modules`) and one `rows.json` for every language × format. Then once per launch folder: `cd production/remotion && npm install` (`npm ci` once a `package-lock.json` exists there; versions are pinned in `package.json`).

**e. Check + look** — per format `npx hyperframes check production/9x16 --json --safe-zone reels` (4x5, 1x1: `--safe-zone standard`) → 0 errors; then `npx hyperframes snapshot production/9x16 --at <length - 0.1> --no-end` and **Read the PNG**: text, button and pointer inside the safe box (top 14%, bottom 35%, sides 6%).
Remotion: `node render.mjs rows.json --still` → `out/<name>.png` = the last frame of each row (fast, ~2 s per row); **Read one PNG per format** with the same box check.
Gate: `ok: true` (HyperFrames) + snapshot / still seen for every format.

**f. Batch render** — per format (`--quality draft` while iterating):
```
npx hyperframes render production/9x16 --batch production/9x16/rows.json -o "production/renders/9x16/{name}.mp4" --strict-variables --quality delivery
```
Stills (static ads) = the end-card frame of each render: `ffmpeg -sseof -0.1 -i <render>.mp4 -update 1 -frames:v 1 production/stills/<name>.png`.
Remotion: `node render.mjs rows.json [--only name1,name2] [--crf 28 while iterating]` → `out/<name>.mp4` (H.264, 30 fps); the `--still` PNGs from step e are the static ads. Copy or point step g at `production/remotion/out`.
Gate: `manifest.json` per format (HyperFrames) / `N/N rendered` and exit 0 (Remotion) — no failed rows.

**g. Verify outputs** — `python "${CLAUDE_SKILL_DIR}/../meta-campaign-builder/scripts/creative_inventory.py" production/renders --out production` (ffprobe size, ratio, length, fit). **Open every `*.lastframe.png`**; mark the end card ✅ only if the pointer and the CTA text in that row's language are visible and inside the safe zone.
Gate: every video ✅.

**h. Approval** — table of outputs (name, ratio, language, length, end card) + stills → the approver writes "approve creatives"; nothing is uploaded before.
Gate: date in `launch-log.md`.

Approved files feed [meta-campaign-builder](../meta-campaign-builder/SKILL.md) (plan.md Ad rows) and the MCP upload (`ads_create_upload_url`, video ≤ 500 MiB) only after "approve plan".

## Template facts (assets/hf-template)

- One root composition (`index.html`): `<video>` full-bleed, then a ≥ 2.5 s end card (brand line, headline, CTA button, animated pointer flying in and tapping twice). Variables: `video`, `headline`, `brand`, `cta`, `pointer` (finger/arrow), `brand_color`, `logo`, `lang`, `dir` (+ `name` for output naming).
- **Formats:** HyperFrames variables cannot change the canvas size or the root `data-duration`, so `build_rows.py` writes one project per format (1440×2560, 1440×1800, 1440×1440 — Meta recommended sizes) with the source length + end card stamped in. One batch = one source video × one format.
- Everything readable lives in `#safe` (top 14%, bottom 35%, sides 6% of the canvas), sized in container units, so it holds for every ratio. Lint warns `nested_structure_needs_subcomposition` by design: batch variables only reach the root.
- Fonts: Inter (Latin + extended via HyperFrames font fetch, e.g. Polish ę ł). Arabic, Hebrew, Thai or CJK need an `@font-face` file in `assets/fonts/` before render — check the snapshot.
- Needs Node.js 22+, FFmpeg and Chrome (HyperFrames fetches it); no telemetry needed: set `HYPERFRAMES_NO_TELEMETRY=1`.

## Template facts (assets/remotion-template)

- Composition `AdVideo`, props (Zod schema in `src/AdVideo.tsx`): `videoSrc` (file in `public/` or https URL), `videoDurationSec`, `format` (`9x16` | `4x5` | `1x1`), `headline`, `brandLine`, `cta`, `pointer` (`arrow` | `finger`), `brandColor` (`#rrggbb`), `logoSrc` (optional), `lang` (RTL direction derived from it).
- `src/Root.tsx` `calculateMetadata`: 1440×2560 / 1440×1800 / 1440×1440 from `format`, `durationInFrames = round(videoDurationSec × 30) + 90`. Footage full-bleed (`objectFit="cover"`), then the same 3 s end card as the HyperFrames template (`src/EndCard.tsx`: brand line, headline, CTA button, pointer flies in and taps twice, last frame at rest), all inside the safe box; animation by `interpolate()` only (CSS animations do not render).
- `render.mjs` bundles once and renders each row with `@remotion/renderer` (`selectComposition` + `renderMedia` / `renderStill`); exit 1 if any row fails.
- Fonts: Inter via `@remotion/google-fonts` with `latin-ext` (Polish ą ć ę ł ń ó ś ź ż checked on renders); needs internet at render. Arabic, Hebrew, Thai or CJK: load a matching font and check the still.
- First render downloads Chrome Headless Shell (~131 MB) into `node_modules/.remotion`. Telemetry: Remotion sends a usage event only when a `licenseKey` is passed; `render.mjs` passes one only if `REMOTION_LICENSE_KEY` is set (Company License), otherwise nothing is sent.
- Tested on Node.js 24.18 + npm 12; FFmpeg only for the checks. `npm install` may report blocked `esbuild` install scripts — renders work without them (tested).

## Optional helpers (not required)

- `ad-creative` skill from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) for copy drafts, if installed — drafts still go through `meta-creative` review; otherwise use `meta-creative`.
- [ffmpeg-mcp](https://github.com/yubraaj11/ffmpeg-mcp) for a quick reframe or appending an end-card clip to an existing video, if connected; outputs still pass step g.

## Rules

- Real product only; no generated people, faces, hands of "customers", before/after, testimonials or fake UGC (rules §3).
- Copy is approved before render; the approver signs off on outputs before upload; never upload, publish or spend.
- Every video ends with the end card — plugin default [RULE], no exceptions unless the client profile (`## Owner rules`) says otherwise; a render without it is not launch-ready.
- Decisions recorded in the client profile (`## Owner decisions`, `## Owner rules`) override these defaults.
- Artifacts only in the launch folder's `production/`; never edit the client's source files or sites.
- Meta facts carry `[META:…]`, own defaults `[RULE]`, borrowed patterns `[ANALOG:…]`; tag → URL in [SOURCE-MAP](../meta-ads-audit/references/SOURCE-MAP.md).

**Neighbour skills:** [meta-start](../meta-start/SKILL.md) (entry) · [meta-creative](../meta-creative/SKILL.md) · [meta-campaign-builder](../meta-campaign-builder/SKILL.md) · [meta-ads-audit](../meta-ads-audit/SKILL.md) · [meta-lead-gen](../meta-lead-gen/SKILL.md) · [meta-audiences-crm](../meta-audiences-crm/SKILL.md) · [meta-tracking](../meta-tracking/SKILL.md)

## Files

- `assets/hf-template/` — HyperFrames project (index.html, hyperframes.json, assets/README.txt)
- `assets/remotion-template/` — Remotion project (package.json pinned 4.0.548, tsconfig, src/index.ts, Root.tsx, AdVideo.tsx, EndCard.tsx, render.mjs, public/README.txt); no `node_modules`
- `scripts/build_rows.py` — copy CSV → per-format HyperFrames projects + rows.json, or `--engine remotion` → one Remotion project + one rows.json; text-fit checks, `--selftest`
- `references/PRODUCTION-RULES.md` — safe zone, end card, borrowed patterns, forbidden content, AI-generation limits
- `examples/production-example.md` — RollPro, Northwind, Poland, pl + en, 6 videos + 3 stills
