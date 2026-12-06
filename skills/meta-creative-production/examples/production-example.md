# Example — RollPro · Northwind · Poland (pl + en)

Illustrative launch for the fictional shop Northwind Massage Rollers. Launch folder `./ads/2026-12-05-rollpro-pl/`. Inventory (step 4) found one landscape client video without an end card → ❌; DR-4.7 gap "no 9:16 video, no Feed asset". Copy approved in `meta-creative` on 2026-12-05 (Polish first, English for a distributor ad set). Values in `{…}` are what the client supplies; nothing here is a real result.

## a. Source check

`production/sources.md`:

| Asset | Origin | Use |
|---|---|---|
| `rollpro-demo.mp4` | client file `{date received}`, RollPro in the showroom, no people in frame | main footage, all formats |
| logo | none supplied | `logo` variable left empty |

No AI asset needed: the footage covers the background.

## b. Copy table and text-fit

`production/copy.csv`:

```
lang,headline,primary_text,cta,url
en,Massage roller for your spa,"Add a RollPro roller service to your spa menu. Delivery, setup and staff training included.",Get a quote,https://northwind-rollers.example/
pl,Roller do masażu dla SPA,"Dodaj usługę z RollPro do oferty swojego salonu. Dostawa, uruchomienie i szkolenie personelu w cenie.",Zapytaj o ofertę,https://northwind-rollers.example/pl/
```

`build_rows.py` output: `WARN pl: cta 16 chars is 45% longer than en (11)` — 16 chars still fits the button (limit 20), accepted by the approver named in the profile; 0 errors.

## c–d. Rows

```
python "${CLAUDE_SKILL_DIR}/scripts/build_rows.py" --copy production/copy.csv --video sources/rollpro-demo.mp4 --product rollpro --template "${CLAUDE_SKILL_DIR}/assets/hf-template" --out production --formats 9:16,4:5,1:1 --brand "RollPro · Northwind" --pointer finger
```

Creates `production/9x16`, `production/4x5`, `production/1x1` (each a HyperFrames project with the footage, canvas 1440×2560 / 1440×1800 / 1440×1440, video length + 3 s end card stamped in) and a `rows.json` per format. Excerpt of `production/4x5/rows.json`:

```json
{
  "rows": [
    {
      "name": "rollpro_en_4x5",
      "video": "assets/rollpro-demo.mp4",
      "headline": "Massage roller for your spa",
      "brand": "RollPro · Northwind",
      "cta": "Get a quote",
      "pointer": "finger",
      "brand_color": "#B8430F",
      "logo": "",
      "lang": "en",
      "dir": "ltr"
    },
    {
      "name": "rollpro_pl_4x5",
      "video": "assets/rollpro-demo.mp4",
      "headline": "Roller do masażu dla SPA",
      "brand": "RollPro · Northwind",
      "cta": "Zapytaj o ofertę",
      "pointer": "finger",
      "brand_color": "#B8430F",
      "logo": "",
      "lang": "pl",
      "dir": "ltr"
    }
  ]
}
```

Only `name`, `headline`, `cta`, `lang` change between rows; format changes between folders.

## e. Check and snapshot

```
npx hyperframes check production/9x16 --json --safe-zone reels
npx hyperframes check production/4x5 --json --safe-zone standard
npx hyperframes check production/1x1 --json --safe-zone standard
npx hyperframes snapshot production/9x16 --at {video s + 2.9} --no-end
```

Expected: `ok: true`, 0 errors; one lint warning `nested_structure_needs_subcomposition` (by design). Snapshot read: brand line, headline, button and finger inside the box 14% / 35% / 6%.

## f. Render — 6 videos + 3 stills

```
npx hyperframes render production/9x16 --batch production/9x16/rows.json -o "production/renders/9x16/{name}.mp4" --strict-variables --quality delivery
npx hyperframes render production/4x5  --batch production/4x5/rows.json  -o "production/renders/4x5/{name}.mp4"  --strict-variables --quality delivery
npx hyperframes render production/1x1  --batch production/1x1/rows.json  -o "production/renders/1x1/{name}.mp4"  --strict-variables --quality delivery
ffmpeg -sseof -0.1 -i production/renders/9x16/rollpro_pl_9x16.mp4 -update 1 -frames:v 1 production/stills/rollpro_pl_9x16.png
ffmpeg -sseof -0.1 -i production/renders/4x5/rollpro_pl_4x5.mp4  -update 1 -frames:v 1 production/stills/rollpro_pl_4x5.png
ffmpeg -sseof -0.1 -i production/renders/1x1/rollpro_pl_1x1.mp4  -update 1 -frames:v 1 production/stills/rollpro_pl_1x1.png
```

Stills are the end-card frame in Polish (market language) for static ads; make English stills too only if the English ad set runs images.

## g. Verify

```
python "${CLAUDE_SKILL_DIR}/../meta-campaign-builder/scripts/creative_inventory.py" production/renders --out production
```

| File | W×H | Ratio | s | Fit | End card |
|---|---|---|---|---|---|
| rollpro_en_9x16.mp4 | 1440×2560 | 9:16 | {video s + 3} | Stories/Reels ok | ✅ finger + "Get a quote" |
| rollpro_pl_9x16.mp4 | 1440×2560 | 9:16 | {video s + 3} | Stories/Reels ok | ✅ finger + "Zapytaj o ofertę" |
| rollpro_en_4x5.mp4 | 1440×1800 | 4:5 | {video s + 3} | Feed recommended | ✅ |
| rollpro_pl_4x5.mp4 | 1440×1800 | 4:5 | {video s + 3} | Feed recommended | ✅ |
| rollpro_en_1x1.mp4 | 1440×1440 | 1:1 | {video s + 3} | Feed ok | ✅ |
| rollpro_pl_1x1.mp4 | 1440×1440 | 1:1 | {video s + 3} | Feed ok | ✅ |

End card marked ✅ only after opening each `*.lastframe.png`. Inventory still lists "fewer than 6 distinct ads" per ad set — 2 concepts per language are not 6 ads; the remaining angles (DR-4.7) need more footage or the approver's explicit OK to launch with fewer.

## Remotion variant (same launch, second engine)

Used when one project is wanted for every format and length. Licence gate first: the approver named in the profile writes the licence that applies (free ≤ 3 people, or Company License) into `launch-log.md` [DOC:remotion-license]. Steps a, b, g, h are unchanged.

```
python "${CLAUDE_SKILL_DIR}/scripts/build_rows.py" --engine remotion --copy production/copy.csv --video sources/rollpro-demo.mp4 --product rollpro --template "${CLAUDE_SKILL_DIR}/assets/remotion-template" --out production --formats 9:16,4:5,1:1 --brand "RollPro · Northwind" --pointer finger
cd production/remotion
npm install
node render.mjs rows.json --still          # e: out/<name>.png = last frame per row; Read one per format
node render.mjs rows.json                  # f: out/<name>.mp4, 6 videos
python "${CLAUDE_SKILL_DIR}/../meta-campaign-builder/scripts/creative_inventory.py" out --out ..
```

Excerpt of `production/remotion/rows.json` (one file for all 6 renders; `format` and `videoDurationSec` set size and length per row):

```json
[
  {
    "name": "rollpro_pl_9x16",
    "props": {
      "videoSrc": "rollpro-demo.mp4",
      "videoDurationSec": "{video s}",
      "format": "9x16",
      "headline": "Roller do masażu dla SPA",
      "brandLine": "RollPro · Northwind",
      "cta": "Zapytaj o ofertę",
      "pointer": "finger",
      "brandColor": "#B8430F",
      "logoSrc": "",
      "lang": "pl"
    }
  },
  {
    "name": "rollpro_en_4x5",
    "props": { "videoSrc": "rollpro-demo.mp4", "videoDurationSec": "{video s}", "format": "4x5", "headline": "Massage roller for your spa", "brandLine": "RollPro · Northwind", "cta": "Get a quote", "pointer": "finger", "brandColor": "#B8430F", "logoSrc": "", "lang": "en" }
  }
]
```

(`videoDurationSec` is a number written by `build_rows.py` from ffprobe.) Outputs are named like the HyperFrames ones, so the step g table is the same; the PNGs from `--still` are the stills for static ads.

## h. Approval

Table above + stills shown to the approver → "approve creatives" (date into `launch-log.md`). Files go into plan.md Ad rows; upload via `ads_create_upload_url` only after "approve plan".
