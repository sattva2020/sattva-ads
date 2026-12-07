# YouTube remarketing: In-Stream, In-Feed, Shorts

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks; amounts in USD. Gate (`google-remarketing-gate.md`) must be 🟢; for sensitive-category ads Demand Gen is generally limited to YouTube and Discover with predefined Google audiences, which is not remarketing [GOOGLE:POL-143465].

## 1. Campaign type

- Video action campaigns can no longer be created (since April 2025) and were upgraded to Demand Gen from July 2025 [GOOGLE:HC-15110871]. Warm video for leads therefore runs in **Demand Gen**, which serves YouTube in-stream, in-feed and Shorts [GOOGLE:HC-13695777].
- Video campaigns with reach or views goals serve awareness, not this plan [GOOGLE:HC-2567043] [RULE].
- YouTube formats: skippable and non-skippable in-stream, bumper, in-feed, Shorts [GOOGLE:HC-6340491].

## 2. Architecture

- One warm audience set (the same lists as visual remarketing) and **one Demand Gen campaign per placement**: In-Stream, In-Feed, Shorts. Mixed placements let spend drift to the cheapest inventory (often Shorts) and hide which placement works [RULE].
- Restrict the placement wherever the UI allows it: channel controls are set at ad group level, and a video can be tied to a format through creative preferences [GOOGLE:HC-15973205] [GOOGLE:HC-15110871]. Google's own recommendation is "All Google channels"; one placement per campaign is this plugin's choice for clean budgets and reading [RULE].
- Order [RULE]:
  1. **In-Stream** first — the most predictable for warm viewers.
  2. **In-Feed** once In-Stream delivers: copy the campaign and switch the placement; same video.
  3. **Shorts** only when both bring qualified leads and budget allows; business buyers rarely decide while scrolling Shorts.
- Settings = visual checklist (`google-visual-remarketing.md` §3): qualified-lead goal, Maximize conversions without a target, own lists only, optimized targeting off in every ad group, TV screens off, automatic assets off, no extra assets, static source label. No frequency cap exists in Demand Gen (§5 there). Demand Gen minimum USD 5/day [GOOGLE:HC-13695777].
- After publishing: check after 24 h that impressions started, then no edits for 7–14 days — budget, lists, video and bidding stay as they are [RULE].
- In-Stream on desktop and on mobile behave differently (watch time, lead quality, app inventory): once In-Stream delivers, split it into a desktop and a mobile campaign by device targeting and judge each on qualified leads [RULE].
- This warm setup is never reused for cold video prospecting, which needs other audiences, scripts and budgets (`google-campaign-builder`, `google-cold-audiences.md`) [RULE].

## 3. Script for warm viewers

- The viewer already knows you: no "we are X, founded in…" intro. The brand is shown and named within the first ~2 seconds (first 4–6 words) [RULE].
- Four blocks [RULE]:
  1. **Recognition cue** — the product working at a real client site, or a line that links to their visit.
  2. **One objection**, the one sales hears most, closed with concrete business proof: payback period, sessions per day, installation time, service response time.
  3. **One concrete offer** — quote within 24 h, live demo, site survey — not "learn more".
  4. **One CTA.**
- Take objections from CRM loss reasons and sales calls, not guesses [RULE].
- No pattern-interrupt hooks ("stop scrolling") for warm viewers [RULE].
- Length: horizontal 16:9 of about 60–120 s for In-Stream and In-Feed; vertical 9:16 for Shorts: Google accepts up to 3 min and plays the first 60 s in the feed; keep it under 60 s [GOOGLE:HC-16041697] [RULE]. Video under 10 s does not serve in Demand Gen in-stream; Google advises over 15 s [GOOGLE:HC-17141078].
- Voice-over and on-screen text are ad content: healthcare and unreliable-claims rules apply; no health outcomes, only business numbers [GOOGLE:POL-176031] [GOOGLE:POL-15936857].
- One script with a long and a vertical cut; more scripts only when each closes a different objection [RULE].
- Writing the script and the policy check → `google-ads-copy`.

## 4. Production and upload

- A simple text-to-video tool is enough for warm viewers; 3–5 short clips of your own (product at client sites, team, installation) beat any stock library. No AI avatars [RULE]. Tool choice is the user's.
- Make the 16:9 version first, then duplicate and re-frame it to 9:16, replacing shots that don't fit vertical [RULE].
- Upload to a separate, ads-only YouTube channel owned by the business, never the main channel; visibility **Unlisted**, not made for kids. Private videos cannot serve as ads [GOOGLE:HC-6055025]; Unlisted ads show no channel logo or name [GOOGLE:POL-10249050]; Public videos appear on the channel (YouTube behaviour, not in Google Ads docs).
- Title = plain product or service name; description = site link; the thumbnail matters little for warm in-stream viewers [RULE].
- Link the business's channel to Google Ads to build viewer lists; bumper and non-skippable in-stream viewers cannot be added, and the video must run at least 11 s (`google-audiences.md` §1) [GOOGLE:HC-2545661].
