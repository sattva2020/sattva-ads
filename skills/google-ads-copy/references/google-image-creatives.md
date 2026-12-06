# Image creatives: Display, Demand Gen, Performance Max, Search images

Google facts checked 2026-12-06 (`[GOOGLE:…]`, tag → URL in `../../google-ads-audit/references/google-source-map.md`). `[RULE]` = this plugin's practitioner heuristic. Numeric thresholds are practitioner heuristics, not Google benchmarks. The skill writes briefs and reviews images; it does not generate them.

## 1. Where images run (Google)

- Display campaigns are moving into Demand Gen: migration tool from June 2026; later, new Display campaigns only inside Demand Gen [GOOGLE:HC-17051545].
- Demand Gen serves on YouTube (Shorts, in-feed, in-stream), Discover, Gmail and the Google Display Network [GOOGLE:HC-13695777].
- Performance Max mixes images, text, logos and video from an asset group across all inventory [GOOGLE:HC-10724817].
- Search image assets: Google's guide asks for at least 4 unique images, square and landscape [GOOGLE:HC-12073962]. They need an account older than 60 days with a good policy history and Search spend in the last 30 days [GOOGLE:POL-10347108]: a new account will not have them at launch (check eligibility in the account).
- Which campaigns to run and to whom: `google-campaign-builder`, `google-remarketing`, `google-pmax`. Health-category products: advertiser-curated audiences are not allowed, and Demand Gen may be restricted from serving [GOOGLE:POL-16701855] [GOOGLE:POL-143465]; Demand Gen image and video can still run on YouTube and Discover with predefined Google audiences, without remarketing and Customer Match [GOOGLE:HC-15110871] — settle this before ordering a remarketing image set.

## 2. Formats

- Performance Max spec (without a Merchant Center feed): landscape 1.91:1, square 1:1 and portrait 4:5 images (960×1200, minimum 480×600); recommended 1200×628 and 1200×1200, ≤ 5120 KB; square logo and a 4:1 landscape logo; minimum sizes 600×314, 300×300, 128×128; up to 20 images and 5 logos per asset group; video ≥ 10 s. With no video uploaded Google creates one automatically, so upload your own [GOOGLE:HC-17091269].
- Demand Gen: images 1.91:1, 1:1, 4:5; logo 1:1 (min 144×144); headline 40 characters (at least one ≤ 30), description 90, business name 25; call-to-action button automated by default or chosen from a list; video 10–60 s, and under 10 s does not run in-stream [GOOGLE:HC-17091672]. Use 9:16 only for Shorts video.
- Display ratios and sizes: follow the UI and record the date (not verified in Google docs).
- Production rule [RULE]: one master per concept in square 1:1 at ≥ 1200×1200, main subject inside the central ~60 % of the frame, so the same image crops cleanly to 1.91:1, 4:5 and 9:16; deliver the landscape crop as its own file; logo as a separate square file.

## 3. What goes in the image [RULE]

1. **Real photos first.** Order of preference: professional photos of the real product and team → a few ordinary real photos, cleaned up → product-only scenes with no people → stock (last; it builds no trust).
2. **Show the operator's business:** the device in a studio or clinic room, staff at work, the reception desk — not the end user's body.
3. **No text, numbers, symbols or logo overlays on the image.** Responsive formats crop and overlay; the message goes into the headline and description fields. A logo appears only physically in the frame (on the device, on a uniform). Search image assets with a text or graphic overlay, brand logos included, are rejected, collages too; keep the subject in the central 80 % [GOOGLE:POL-10347108]. Performance Max allows overlays, but each aspect ratio needs at least one image without one [GOOGLE:HC-9566341] — this skill uses none.
4. One subject, clean background, good light; no collages, no dark phone shots without editing.
5. **No before/after** of bodies, skin or measurements; no tape measures, pinched skin, scales. Google bans unrealistic weight-loss claims and requires a "results vary" disclaimer for testimonials with specific results [GOOGLE:POL-15936857]; a picture makes the same claim. (An image-level before/after rule is not in the docs sheet — this is the skill's caution.)
6. No third-party logos or products; Google restricts competitors' use of a trademark on the owner's complaint, while descriptive use and reseller pages are allowed [GOOGLE:POL-6118].
7. Clients' premises or faces only with written permission, recorded with the file.

## 4. AI-assisted generation rules [RULE]

| Allowed | Not allowed |
|---|---|
| Re-crop or extend the background of a real product photo to fit a ratio | AI faces presented as staff, clients, doctors or reviewers |
| Put the real product into a realistic room for a concept (internal label "visualisation") | AI-made results, transformations or before/after |
| Clean up light, noise, distracting objects | Features, colours, sizes, accessories the product does not have |
| Concept sketches for the brief | Invented client installations, awards, certificates |
| Upscaling | Generated text or numbers inside the image |

- Keep the source photo and the prompt with every generated file (provenance); the owner approves each image before upload.
- **AI label:** every image or video generated or edited with AI is labelled in Asset library → asset → "Label this asset as created or edited with AI". Visible labels are shown in the EEA, India, New York, California, South Korea and Vietnam; from July 2026 the label may sit inside the creative, and Google may add one itself to assets from its own AI tools: it cannot be removed [GOOGLE:HC-17140115] [GOOGLE:POL-17257106]. If a label is placed inside the creative, keep it away from the corners, where crops cut it, and switch off image enhancements that crop it; record the label decision in the brief. Check the current rules per target market before submission.
- Automatic enhancements: "Asset enhancements" in Display and Performance Max, "Adaptive layouts" in Demand Gen, and Performance Max's automatic video: off or replaced by an own video unless the owner approves [GOOGLE:HC-17140115] [GOOGLE:HC-17091269].

## 5. Image brief (per concept)

`Concept | Purpose (trust / product / scene) | Source photo(s) | Ratios to deliver | Subject and setting | Must not show | Logo placement | Permission on file | Approved by / date`

Typical concepts for B2B equipment: the device installed and working; staff using it with a client (permission); detail of build quality; the device in a clean empty room (space it needs); the team (real people only).

## 6. Text fields of image ads

- Reuse the approved RSA qualifiers and first step ([google-rsa](google-rsa.md) §3, §5); keep the buyer filter in the headline.
- Call-to-action button (Performance Max, Demand Gen): automated by default or chosen from a list [GOOGLE:HC-17091269] [GOOGLE:HC-17091672]; pick the one that matches the landing-page action (request a quote, book a demo), not "automatic".
- Same policy check and language rules as Search copy ([google-policy-check](google-policy-check.md), [google-rsa](google-rsa.md) §8).
