# plan.md template

Save as `plan.md` in the launch's work folder (profile `## Business` → Work folder; default `./ads/<YYYY-MM-DD>-<product>-<market>/`; one launch = 1 product × 1 market, DF-1). **Write plan.md in the brief/plan language** from the profile (DF-3) — headings and values; MCP tool and parameter names, tags, `DR-x.y` / `DF-n` IDs and file names stay as they are. Ad copy is in the market language. The skeleton below is in English. One block per campaign (product × market), one Ad set block per audience, one Ad block per ad. Each row has a **value** (from a launch decision D#, the brief, the profile or a rule — never invented; unknown → `{placeholder}` + ⏸️), a **source** (D#, `brief.md`, `creatives.md`, profile section, rule `DR-x.y` from [DECISION-RULES](DECISION-RULES.md), tag), the **MCP tool · parameter**, and a **status** (✅ ready · ⚠️ assumption to confirm · ⏸️ blocked — what is missing).

MCP tool names follow Meta's Ads MCP documentation [META:DEV-ads-mcp-tools-ad-creation]; parameter names are Marketing API field names and **can differ inside the MCP — check them against the server's tool list (`tools/list`) before building**. Without the MCP the same rows serve as the Ads Manager checklist.

```markdown
# Launch plan — <product> · <market (lang)> · <YYYY-MM-DD>

Status: draft | approved by <approver> on <date> | built (PAUSED) | activated by <approver> on <date> at <daily amount>
Decisions: D1…Dn (grill, <date>) · Account read: <MCP, date — active campaigns/audiences that overlap> · Brief: brief.md (budget, target CPQL) · Creatives: creatives.md · Audiences: <audience plan> · Tracking: <site status, date>

## Pipeline
| Step | Artifact | Status |
|---|---|---|
| 1 Grill | D1…Dn | ✅ |
| 2 Brief | brief.md | ✅ |
| 3 Tracking gate | <site>: <status> → route | ✅ / ⏸️ |
| 4 Creatives | creatives.md | ✅ / ⚠️ gaps |
| 5 Audiences | audience plan | ✅ |
| 6 Plan | plan.md | 🔄 |
| 7 Copy + compliance | this file §Ads | ⏳ |
| 8 Approval (approver) | "approve plan" | ⏳ |
| 9 Build | object IDs in launch-log.md (PAUSED) | ⏳ |
| 10 Checks | launch-log.md | ⏳ |

## Campaign — Lead – <product> – <market>
| Field | Value | Source | MCP tool · parameter | Status |
|---|---|---|---|---|
| Ad account | act_{id} | profile `## Meta`, `ads_get_ad_accounts` | `ads_get_ad_accounts` | |
| Name | Lead – <product> – <market> | DR-6.5 | `ads_create_campaign` · name | |
| Objective | Leads | DR-1.1 | · objective (`OUTCOME_LEADS`) | |
| Special ad category | none | DR-1.5 | · special_ad_categories | |
| Budget type | ad set budget, sharing off | DR-6.3 | · (no campaign budget) | |
| Status | PAUSED | DR-6.6 | · status | |

## Ad set — <audience> – <YYYY-MM-DD> – <category>
| Field | Value | Source | MCP tool · parameter | Status |
|---|---|---|---|---|
| Name | … | DR-6.5 | `ads_create_ad_set` · name | |
| Conversion location | website / instant form / WhatsApp | D4, DR-2.x, tracking | · destination_type | |
| Performance goal | maximise leads | DR-3.1 | · optimization_goal | |
| Dataset + event (website) | {dataset id} · Lead | D9, tracking | · promoted_object (pixel_id, custom_event_type) | |
| Page (instant form / WhatsApp) | {page id} | `ads_get_user_pages` | · promoted_object (page_id) | |
| Daily budget | {from brief.md} | brief.md, DR-6.3, DF-16 | · daily_budget (minor units) | |
| Schedule | start {date}, no end / end {date} | D6 | · start_time / end_time | |
| Locations | <countries> | D2 | · targeting.geo_locations | |
| Age | 18+ / min legal | DR-5.6 | · targeting.age_min | |
| Languages | empty / <minority lang> | DR-7.1 | · targeting.locales | |
| Audience | broad / CRM lookalike <name> / interests | D8, DR-5.x | · targeting (custom_audiences) | |
| Exclusions | product leads in progress + customers (CRM CSV), form submitters; EU only with consent | DR-5.4, DR-5.8 (DF-6, DF-5) | · targeting.excluded_custom_audiences | |
| Placements | Advantage+ (Feed + Reels/Stories assets present) | creatives.md | · targeting (publisher_platforms) | |
| Status | PAUSED | DR-6.6 | · status | |

## Form (instant form route only — create in Ads Manager: the MCP lists no form tool)
| Field | Value | Source | Tool | Status |
|---|---|---|---|---|
| Name | <product> <LANG> <YYYY-MM> | DR-6.5 | Ads Manager / Graph API | |
| Type | Higher intent | DR-2.2 | is_optimized_for_quality | |
| Language | <lang> | DR-7.1 | locale | |
| Intro / prefill | full name, work email, phone, country | LEAD-GEN §2 | questions | |
| Questions (3–5, business only) | … | D5, DR-2.5 | questions | |
| Privacy URL | {url per language} | D4 | privacy_policy | |
| Completion text + CTA (≤ 60 chars) | … | LEAD-GEN §2 | thank_you_page | |
| tracking_parameters | product=<p>, market=<m>, lang=<l> | DR-2.5 | tracking_parameters | |
| CRM delivery | <integration / webhook / daily CSV>, owner, response time | D4 | — | |

No page in the market language → website route ⏸️ (DR-2.6, DF-7): instant form in the market language or another site.

## Ad — <format> – <angle> – v<n>   (repeat ×~6, DR-4.5)
| Field | Value | Source | MCP tool · parameter | Status |
|---|---|---|---|---|
| Asset(s) | <file 4:5> + <file 9:16> | creatives.md, DR-4.x | `ads_create_upload_url` (image ≤ 30 MiB, video ≤ 500 MiB) | |
| Format | single image / video / carousel | DR-4.x | `ads_create_creative` · object_story_spec | |
| Primary text 1 / 2 | … (chars) — hook in first 44 | step 7, meta-creative | · primary text (asset_feed_spec bodies) | |
| Headlines 1–4 (≤ 27) | … | step 7 | · titles | |
| Description | … | step 7 | · descriptions | |
| CTA | GET_QUOTE / LEARN_MORE | DR-4.5 | · call_to_action | |
| URL (website) / form | <language URL, opened ✅> / <form name> | brief.md, DR-7.2 | · link / lead_gen_form_id | |
| Enhancements | all off | DR-4.6 | · degrees_of_freedom_spec | |
| End card (video) | ✅ pointer + action text seen on <name>.lastframe.png / ❌ → brief | DR-4.9, DF-8 [RULE] | — | |
| Compliance | ✅ / [FLAG] items | meta-creative review | — | |
| Preview checked | Feed, Reels, Stories | — | `ads_get_ad_preview` | |
| Ad | name, creative, ad set | DR-6.5 | `ads_create_ad` · name, adset_id, creative | |
| Status | PAUSED | DR-6.6 | · status | |

## Tracking
| Field | Value | Source | Status |
|---|---|---|---|
| Site status | Verified / Partial / Unknown / Missing / Restricted (date, outside / with access) | profile `## Sites`, meta-tracking | |
| Dataset | {id}, data source category | D9 | |
| Lead event tested | Test Events, date | D9 | |
| CRM stage feedback (CAPI for CRM) | yes / not yet | D9, DR-3.2 | |

## Creative gaps (briefs for missing assets → produce with meta-creative-production from real footage)
| Gap (creatives.md) | Brief: ratio, size, length, angle, safe zone, end card (video) | Producer | Due | Blocks |
|---|---|---|---|---|

## Checks (after activation — the approver's separate yes stating the daily amount)
| When | What | Skill |
|---|---|---|
| day 3 | 72 h rule: no changes unless broken; errors (`ads_get_errors`) | meta-ads-audit C |
| day 5 | ad-level off / keep | meta-ads-audit A |
| day 7 | first 7-day window: CPL, CRM qualified rate, CPQL vs brief.md target. **Stop rule:** ad set spend ≥ 3 × target CPQL and 0 qualified → propose pause (DR-6.9) | meta-ads-audit A |
| Rejected ad | reason → fix via meta-creative → resubmit after the approver's yes (DR-6.10) | meta-creative |

## launch-log.md (written during the build, one line per object, immediately)
`<time> · <object type> · <name> · <id> · PAUSED` — a rerun reads this log and resumes; it never re-creates or deletes (DR-6.8). Counts only, never contact data (DR-5.7).

## Open / ⏸️
- …
```
