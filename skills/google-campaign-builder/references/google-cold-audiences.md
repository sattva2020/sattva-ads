# Cold audiences: custom segments, Observation tests, Demand Gen prospecting

Google facts checked 2026-12-07 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = practitioner heuristic; numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Remarketing (own lists) lives in `google-remarketing`; PMax signals in `google-pmax` (`google-pmax-build.md` §4).

## 1. When cold audiences come in [RULE]

- Only after: non-brand Search brings qualified leads at or below the allowed cost; remarketing runs (`google-remarketing`); the tracking gate is 🟢 with the qualified-lead import as primary; the owner funds a time-boxed test from new money, not from Search.
- They are a growth layer for when Search approaches its plateau (bidding §6), not a substitute for missing search demand. Where nobody searches for the product, the answer is still a narrow Search test plus remarketing first; a cold Demand Gen campaign as the very first channel is outside this plugin's method.
- **Health gate first.** For ads in the "Health" sensitive category advertiser-curated audiences (your data, Customer Match, Lookalike, custom segments with sensitive assets) are not allowed; only predefined Google audiences remain, and Demand Gen may be restricted [GOOGLE:POL-16701855] [GOOGLE:POL-143465]. Run the `google-remarketing` gate before anything below.

## 2. Building the segments [RULE]

| Segment | Build | Notes |
|---|---|---|
| Custom segment from search terms | one meaning cluster from the keyword map = one segment, 10–20 phrases that bring qualified leads in Search | the cluster's own words, not generic category words |
| Custom segment from interests / purchase intent | 1–5 descriptive phrases | few phrases; do not try to narrow reach with many |
| Custom segment from sites | own site, competitors' sites, industry portals and trade directories | a large general site only if it has thousands of visits a day; otherwise the segment is too small or too random |
| In-market and affinity (Google's predefined) | business-related ones only | allowed for Health-category ads, unlike the rows above [GOOGLE:POL-16701855] |
| Demographics | age and other bands as an adjustment, never as the only segment | |

- Segment names: `CS_<cluster>_<market>`, Latin script, no health or condition words.

## 3. Find winners on Search first: Observation [RULE]

- Attach predefined in-market and affinity segments (and custom segments where allowed) to the working Search campaigns in **Observation**: it reports per segment without limiting reach [GOOGLE:HC-7365594].
- After 4–8 weeks compare segments at campaign level on qualified leads and cost per qualified lead (Observation data are thin per ad group). Segments clearly better than the campaign average are the candidates for the cold test; never move to Targeting on Search for this.

## 4. Test design [RULE]

- **One audience = one segment per ad group.** Inside one audience Google combines segments with OR, so a mix dilutes the strongest one and hides which segment works. The only allowed mix: one segment + demographic limits.
- Test order: custom segments from Search winners → custom segments from sites → in-market → affinity → demographic adjustments. Your data and customer lists belong to remarketing and PMax signals, not here.
- **Exclusion template for every cold ad group:** website visitors (maximum duration, 540 days [GOOGLE:HC-2472738]), leads, customers (`CM_Customers`), partners; age bands outside the core that brings most won deals (from the CRM, about 80 % of customers). Do not exclude the "Unknown" demographic bands: they can hold half of the audience and are not junk by default.
- **Optimized targeting off** in every ad group: Google switches it on by default and goes beyond your segments [GOOGLE:HC-10537509] [GOOGLE:HC-10538014].
- **Lookalike** (Demand Gen only): since March 2026 Lookalike is moving to a suggestion (signal) mode, where the seed list and the 2.5 / 5 / 10 % reach setting no longer limit reach [GOOGLE:HC-13541369] [GOOGLE:HC-16902001]. Treat it as a signal; do not plan it as a hard audience.
- **"Best segments" audience** (the winners of all tests combined) is built only after the tests, as the starting audience of new campaigns.

## 5. Combined segments

- Combined segments join segments with AND / OR / NOT (e.g. business owners AND an industry interest AND a custom segment) and are usable in ad groups and campaigns, Display and Search included [GOOGLE:HC-9066030] [GOOGLE:HC-9066029].
- A combined segment with 1,000 members or fewer does not serve, and Google pauses such campaigns or ad groups automatically [GOOGLE:HC-9066029]. Check the size before building a test on it [RULE].
- Demand Gen has no combined audiences [GOOGLE:HC-17051545]: an AND-logic test needs a standalone Display campaign while the account still offers one; after the Display migration this scenario may disappear [RULE].

## 6. Demand Gen prospecting structure [RULE]

- **One placement = one campaign** (e.g. YouTube in-stream, Discover, in-feed), **one audience = one ad group**, one offer per ad. Channel controls are set per ad group [GOOGLE:HC-15973205]; one channel per campaign is this plugin's choice for clean budgets and reading, Google's default recommendation is all channels.
- Build the first ad group completely (audience, exclusions, 2–3 ads), then copy it and swap only the audience. Creative tests: 2–3 ads in one ad group; images and texts already approved for PMax can be reused (`google-ads-copy`).
- **Devices:** most Demand Gen impressions usually go to mobile. If desktop buyers matter (B2B decisions are often made at a desk), run desktop and mobile as separate campaigns; leave vertical 9:16 assets out of a desktop-only campaign; give mobile traffic a shorter landing page (the key 3–4 screens of the desktop page). Separate device campaigns also separate app traffic.
- Bidding and budget: Maximize conversions on the qualified-lead goal; platform minimum USD 5/day; with Target CPA a daily budget ≥ 10 × target, and Target CPA only after ≥ 50 conversions [GOOGLE:HC-13695777] [GOOGLE:HC-14509385].
- **View-through optimisation:** in new Demand Gen campaigns optimisation on view-through conversions is on by default (open beta); it applies to video assets on YouTube, Display and Discover, does not support offline conversions, and Google suggests a 1-day view-through window before using it [GOOGLE:HC-16399666]. With an offline qualified-lead primary it adds nothing for bidding; decide it on purpose and never judge a cold campaign on view-through alone [RULE].
- Suitability: account-level content suitability and placement exclusions apply (`google-ads-audit`, `google-account-hygiene.md` §4).

## 7. Reading the test [RULE]

- Zero impressions after 3 days → check delivery (approvals, list size ≥ 100 active users [GOOGLE:HC-7476585], budget), not the audience.
- No verdict before 1–2 weeks of delivery plus the qualification delay; with a small budget, up to a month. Judge by CRM qualified leads and cost per qualified lead per ad group, then by assists (`google-ads-audit`, `google-diagnosis.md` §5).
- Stop an ad group that spent ≥ 3 × allowed cost per qualified lead with no qualified lead after the delay (owner's yes); keep the winners, move the next segment in.
- Video for cold viewers needs its own script (`google-ads-copy`, video scripts, cold column); never reuse the warm remarketing video.
