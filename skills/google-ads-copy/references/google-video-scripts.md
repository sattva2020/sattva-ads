# YouTube video scripts

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks. The skill writes scripts and shot lists; rendering is done by a person or a video tool (the plugin's `meta-creative-production` can render approved scripts).

## 1. Formats and length

Google video formats: skippable in-stream, non-skippable in-stream, bumper, in-feed, YouTube Shorts [GOOGLE:HC-6340491]. Video action campaigns can no longer be created and are upgraded to Demand Gen [GOOGLE:HC-15110871]; Demand Gen serves video on in-stream, in-feed and Shorts [GOOGLE:HC-13695777].

Google's lengths [GOOGLE:HC-2375464]: skippable in-stream — skip after 5 s, no maximum (under 3 min recommended); non-skippable — 15–60 s depending on the subtype (the video-campaign page says "15 seconds or less" [GOOGLE:HC-6340491], so check the account); bumper — up to 6 s; in-feed — no maximum; Shorts — under 60 s recommended. Demand Gen video: 10–60 s, under 10 s does not run in-stream [GOOGLE:HC-17091672]. Viewers of non-skippable and bumper ads cannot be added to remarketing lists [GOOGLE:HC-2375464]; sitelinks in video show up to 4, on mobile only (check in the account). Script lengths below are this skill's targets [RULE]:

| Format | Script target | Voiceover words (≈ 2.3 words / s) | Use |
|---|---|---|---|
| Bumper | ≤ 6 s | 10–14 | brand + one line; reminder only |
| Non-skippable in-stream | 15 s | 30–35 | one objection, one call to action |
| Skippable in-stream | 30–60 s warm, 60–90 s cold | 70–200 | brand and the reason to keep watching before the skip button |
| In-feed | 60–120 s | 140–280 | the thumbnail and title do the hook; the video can explain |
| Shorts | 15–45 s, vertical 9:16 | 35–100 | same script, tighter; vertical framing |

One script → a 16:9 and a 9:16 cut, replacing shots that do not work vertically [RULE].

## 2. Script structure [RULE]

Four beats, each in plain spoken language:

1. **Brand and scene in the first 2–5 seconds.** The product or logo on screen and the brand name spoken early, so even a skipped view leaves the name. No "stop scrolling" tricks for warm audiences.
2. **One objection.** The one reason buyers hesitate, taken from sales notes or CRM loss reasons, answered with a concrete, documented fact. B2B equipment objections: payback per month; space and power needed; certification for the market; service, spare parts, warranty; financing or leasing; delivery and installation time; staff training. One script = one objection; a second objection = a second script.
3. **One offer.** A concrete first step with its value (on-site demo, payback calculation, quote within a stated time), not "learn more".
4. **One call to action**, the same action as the landing page; end card with the action in the ad language (check the profile's `## Owner rules` for a mandatory end card).

**Warm vs cold** [RULE]:

| | Warm (remarketing) | Cold (prospecting) |
|---|---|---|
| Opening | recognition: the product, the room, "you looked at…" | who you are and why it matters to this buyer |
| Body | closes the doubt that stopped them | proof, context, credibility |
| Length | shorter | longer |
| Variants | one script with format cuts is enough | several hooks per format |

Never reuse a warm script for cold audiences or the reverse.

## 3. Spoken words are ad copy [RULE]

- Everything said in the voiceover, shown in captions or on screen goes through the same policy check as text ([google-policy-check](google-policy-check.md)). Assume Google's review reads speech as well as text: how Google transcribes or reviews audio is not in the docs sheet (not verified in Google docs), so a claim you would not write in a headline is not said either.
- Numbers in speech are business numbers (sessions per day, payback, installs, service response time), never body or health outcomes.
- Testimonials with specific results need a visible "results vary / no guarantee" disclaimer [GOOGLE:POL-15936857]; for health-adjacent products prefer operator testimonials about their business.

## 4. Production rules [RULE]

- Own footage beats stock: 3–5 short real clips (product working, team, installation) make a template video credible.
- No AI avatars or AI faces posing as staff, clients or experts; a synthetic voiceover over real footage is acceptable.
- Captions on (many views are muted); check the captions word by word.
- Upload ads to a separate advertising channel, visibility Unlisted (public or unlisted videos can serve ads [GOOGLE:HC-2375416]), not made for kids (the "made for kids" setting for ad videos: not verified in Google docs). Title: plain product name; description: site link.
- Real footage with a synthetic voiceover, or AI-edited footage: set the AI label in the asset library; required when shown in the EEA, California and New York [GOOGLE:HC-17140115] [GOOGLE:POL-17257106]. End cards carry no fake buttons or arrows ("➜") [GOOGLE:POL-6020955].
- Owner approves the script before production and the cut before upload.

## 5. Script hand-over format

Header: product · market · language · format(s) · audience (warm / cold) · objection · offer · call to action · landing page.

`Time | Visual (shot) | Voiceover (market language) | On-screen text | Owner-language gloss | Claim check`

Then the clean voiceover text alone (no timecodes, no stage directions) for the voice artist or tool, and the word count.

## 6. Languages

One script per market language, written for that market from the owner-language brief; native voiceover or a native-checked synthetic voice; local proof (service in that country, local certification) [RULE]. Same rules as [google-rsa](google-rsa.md) §8.

## 7. After launch: retention and the ABCD check [RULE]

- Read how far viewers watch: the video quartile columns in Google Ads (25 / 50 / 75 / 100 %) and the audience-retention graph for the ad video in YouTube Studio (column and report names: check in the account). Where most viewers leave is where the next cut changes: a drop in the first 5 s → the opening; a drop before the offer → the offer comes too late.
- Judge video only with about 3 × the click thresholds used for text ads (`google-ads-audit`, `google-post-launch.md` §2); a few hundred views are not a verdict.
- ABCD check for every new cut (a widely used YouTube creative checklist; as a Google framework: not verified in Google docs): **A**ttract — something happens in the first seconds; **B**rand — product and name shown and said early (§2 beat 1); **C**onnect — one objection a real buyer has (§2 beat 2); **D**irect — one offer and one call to action (§2 beats 3–4).
- Google's own suggestions for a video (in the asset report or Ideas, when present) are read like recommendations: one at a time, never auto-applied.
