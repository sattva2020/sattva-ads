# Example: PMax gate verdict and test plan

**Illustrative.** Fictional advertiser from `profiles/example.md` (Northwind Massage Rollers: RollPro roller sold to massage, physio and beauty studios, 5–10k EUR). Launch = RollPro × Germany, German. All numbers are invented; amounts in EUR as in the profile (≈ USD at the time of writing — convert before applying USD thresholds).

## Request (invented)

"Our Google rep says we should add Performance Max and turn on AI Max. Should we?"

## Gate, month 3 after Search launch

| Check | Evidence (invented) | Threshold | Status |
|---|---|---|---|
| G1 Primary = qualified-lead import | primary = `qualified_lead` (import); `web_lead` secondary | yes | ✅ |
| G2 Uploads regular | weekly uploads for 6 weeks, no gaps | ≥ 4 weeks | ✅ |
| G3 Volume | 22 qualified-lead conversions, last 30 days | ≥ 30 | ❌ |
| G4 Search trained | non-brand Search on Manual CPC | Smart Bidding ≥ 4 weeks, CPQL ≤ allowed 2 months | ❌ |
| G5 Search protected | brand campaign with exact keywords; non-brand "limited by budget" | not limited | ⚠️ |
| G6 Budget | owner can add 1,000 EUR/month; target CPQL 60 → 30 × 60 = 1,800 | ≥ 1,800 | ❌ |
| G7 Lead-quality plumbing | honeypot on form; CRM source field filled | yes | ✅ |
| G8 Creative | 2 photos, no video | ≥ 4 + 4 images, video | ⚠️ |
| G9 Policy | roller sold for studio use, no condition claims; health risk low | assessed | ✅ |
| G10 Owner decision | not yet | approved test | ⏸️ |

**PMax gate: 🔴 not now** (G3, G4 ❌). **AI Max gate: 🔴** (Manual CPC, budget-limited).

## Owner to-do (invented dates)

1. Lift the "limited by budget" status of non-brand Search first: +20 % budget (owner's yes) → `google-campaign-builder`.
2. Move non-brand Search to Maximize conversions when it reaches ≥ 30 primary conversions in 30 days; until then merge near-duplicate ad groups and follow the low-volume ladder in `google-tracking-ga4`.
3. Shoot 8 product photos in studios and one 20-second German video → `google-ads-copy`.
4. Re-run this gate in 8 weeks, not earlier.

## Test plan, prepared for when the gate turns 🟢

| Item | Value |
|---|---|
| Campaign | `PMAX_RollPro_DE_de`, paused |
| Goal | campaign-specific: `qualified_lead` only |
| Bidding | Maximize conversions 3 weeks → Target CPA at the observed CPQL |
| Budget | 60 EUR/day (≈ 30 × target CPQL per month); ≤ 30 % of Google spend |
| Asset group | `AG_studios` → `/de/rollpro-studio/` |
| Signals | custom segment: 20 German search terms with qualified leads; custom segment: German studio trade sites |
| Search themes | 15 non-brand German themes not in the Search exact list |
| Exclusions | Google brand list for Northwind and RollPro (check that both are in the brand library, otherwise request them and add every form as campaign negatives meanwhile); shared `NEG_PMAX_DE` (copy of Search not-offered and B2C lists); account placement exclusions; Display network and search partners Low priority, 0–10 % budget share where the setting exists |
| Off | Final URL expansion (on by default, unticked at creation), text customization, image and video automation, lead form asset, new customer acquisition, auto-apply |
| Test design | Uplift experiment (50/50, 4–6 weeks, first 7 days dropped), auto-apply off |
| Duration and success | 6 weeks after learning + 5 days qualification delay; account qualified leads up, CPQL ≤ 60, Search qualified leads not down > 10 %, PMax lead → qualified ≥ ½ of non-brand Search |
| Stop rules | junk > 30 % for 2 weeks; 180 EUR spend with no qualified lead after delay; Search leads −20 % |
