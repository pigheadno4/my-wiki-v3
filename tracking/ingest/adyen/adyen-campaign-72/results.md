# Adyen C72 · December 28, 2026

**Complete in the local wiki.** All 100 revised guides passed independent review. The 21 shared concepts passed combined review. The coordinator installed and validated 125 files. The [shortlist](../refresh-2026-12-27/progress.json) now has 141 of 631 recommendations complete.

C72 processed **3.38 pages per minute**, down 17.9% from [C71](../adyen-campaign-71/results.md). Time without an active model call fell 24.8% per page. Time with a call in progress grew 32.2% per page. First-pass approval was close to C71, with no observed gain from the stronger checks on this different set of guides.

[Selection](manifest.json) · [Scope](dispatch-contract.md) · [Reviewed changes](reviewed-changes.csv) · [200 reviewed answers](queries.csv) · [Review findings](review-findings.json) · [Validation](validation.json) · [Wiki log](../../../../wiki/adyen-log.md)

## Live timing

The comparison uses both live runs, including retries and recovery. C71 covered 39 priority guides and two API Explorer references. C72 took the next 100 revised guides in order, positions 42–141, comparing December 27 with September 15. Differences in subject matter, batch size, concurrency and host load prevent attributing the change to a single factor.

| Measure | C71 | C72 |
|---|---:|---:|
| Source pages | 41 | 100 |
| First dispatch through installed validation | 9m 58s | 29m 37s |
| Source pages per minute | 4.11 | 3.38 |
| Elapsed seconds per source | 14.59 | 17.77 |
| Including preflight | 11m 34s | 30m 31s |
| Seconds per source including preflight | 16.92 | 18.31 |
| At least one call running, seconds per source | 11.92 | 15.76 |
| No active call, total | 109.36 s | 200.69 s |
| No active call, share of elapsed time | 18.3% | 11.3% |
| No active call, seconds per source | 2.67 | 2.01 |
| Median successful draft call | 36.5 s | 43.3 s |
| Median successful full review | 26.6 s | 28.0 s |
| Final preparation / installation / installed checks | 3.63 / 0.08 / 2.48 s | 5.08 / 0.23 / 2.80 s |
| Shared concurrency limit | 10 throughout | 10 then 8 |

The coordinator overhead measure counts time between first dispatch and validation with no call running. It includes scheduling gaps, checks and waits, and excludes coordinator work that overlapped a call. C72 included 76.67 seconds with no calls during a host-load pause. Other gaps and checks account for the remaining 124.02 seconds. Preflight and report writing are outside the headline measure. Source, audit and merge windows overlap.

- **Call load.** C71 used 59 drafts, 58 full reviews, three audits and 11 combined reviews. C72 used 147 drafts, 147 full reviews, three audits, 33 combined reviews and 19 formatting reviews. One discarded transport attempt brought C72 to 350 dispatches and 349 successful sessions. Summed successful draft time rose from 53.95 to 67.00 seconds per source. Full review time rose from 40.48 to 45.71 seconds per source. These totals include parallel work.
- **Fallback.** A repeated startup diagnostic on `adyen-133` triggered the reduction after 142 dispatches. Existing jobs drained to eight within 5.42 seconds. No new admission exceeded the cap. The remaining 208 dispatches ran under the lower limit. The retry used the same prompt and passed full review and audit. During a separate host-load pause, the coordinator retained 56 approvals, rechecked the inputs and [resumed](recovery/resume.json) at eight with optional plugin and app startup disabled for role processes only.
- **Formatting.** A blank blockquote separator carried a trailing space in 44 places across 19 sources. The coordinator removed only those spaces and obtained [independent checks](render-review/) of the affected outputs. The timing includes 66.33 seconds between initial close and recheck start, then 38.54 seconds for rechecks. The original factual receipts remain available.

[Live comparison](comparison.json) · [C71 timings](../adyen-campaign-71/metrics.json) · [C72 timings](metrics.json) · [Dispatch and release events](events.jsonl)

## Knowledge quality

| Gate | C71 | C72 |
|---|---:|---:|
| First attempt approved | 24/41 (58.5%) | 57/100 (57.0%) |
| Second / third attempt approved | 16 / 1 | 39 / 4 |
| Sources requiring another draft | 17 | 43 |
| Mechanical draft returns | 1 | 0 |
| Independent source review returns | 17 | 47 |
| Concept review returns | 2 | 12 |
| Final source approvals | 41/41 | 100/100 |
| Final concept approvals | 9/9 | 21/21 |
| Exact current quotations checked | 205 | 500 |
| Fixed answers reviewed | 82/82 | 200/200 |
| Preselected independent audits passed | 3/3 | 3/3 |

The [strengthened checks](../../../../rules/psp/adyen-ingest.md) supplied [11 prompts on nine guide pairs](first-pass.json) before drafting. Five of those nine still needed a revision. The deterministic draft and merge checks raised no additional prompts on these submissions. Full reviewers requested **86 individual changes across 47 returns**. A clean automated check alone would have been insufficient.

Reviewers mentioned an answer or question in 57 of those 86 changes across 36 sources. The [count](comparison.json) uses whole words in the reviewer's requested action. Some requests cover several fields together, so the count cannot be used as an answer error rate. The two fixed questions per source measure ingestion completeness. They provide no independent estimate of blind query accuracy or latency.

Of 12 combined review returns, two requested complete evidence for tokenization and payment method variants. Both proposals then passed with identical wording. The other ten returns requested 14 wording changes across eight concepts. All 21 final proposals have [review decisions](merge-review/). The [three audits](source-audit.json) covered Customer Area payment management, raw acquirer responses and Capital grant configuration. All passed without expansion.

### Examples from the dated captures

| Topic | What the revised wiki preserves |
|---|---|
| [Payment method variants](../../../../wiki/concepts/adyen-payment-method-variants.md) | The setup table lists types. The Management API can retrieve `mbway_pos` once active in Customer Area but cannot add it. |
| [Sales day payout](../../../../wiki/concepts/adyen-sales-day-payout.md) | Delay governs assignment to a batch. Frequency governs closure. A positive payable balance at close triggers the payout instruction. Bank posting comes later. |
| [Transfers](../../../../wiki/concepts/adyen-business-accounts.md) | In the documented SCA flow, HTTP 2XX confirms authentication and receipt. Transfer authorization requires separate confirmation through the updated transfer webhook. |
| [Webhooks](../../../../wiki/concepts/adyen-webhooks.md) | Keep the 10-second acknowledgement deadline and the three HTTP 200-only terminal cases. The two guides differ on when failing status and queueing begin. |
| [Capital](../../../../wiki/concepts/adyen-capital.md) | For declined UK advance buy-backs, one guide says a full return and another allows all or part. The disagreement stays visible. |

These statements describe the saved editions. The [historical checks](historical-checks.json) document where earlier guidance applies and which claims remain unresolved.

## Verification and next step

The coordinator checked [200 raw hashes](evidence.json), kept each earlier chapter and dated evidence links, and verified [100 source and concept routes](link-audit.json). Both catalogs contain 3,206 distinct sources each, including 3,190 website and 16 GitHub sources, with zero duplicates. The website sources now reference 3,331 captures.

The [125 installed hashes](promotion/installed.json) cover 21 concepts, 100 sources, the company page, the Adyen index and two logs. [Scoped validation](validator-scoped.txt) covered 123 typed pages. The coordinator also checked the index and provider log, whitespace, [review receipts](verification.json) and the [concurrent PayPal log insertion](promotion/repin.json). The 841 frozen C71 control files still match their recorded hashes.

Before C73, test two changes against the saved C72 decisions. First, check each fixed answer separately against both dated captures and compare related instructions together before combined review. Keep independent review and score against all 47 source and 12 combined returns. Second, render the final Markdown before review and check optional CLI startup before admitting the pool. That targets the extra formatting cycle and startup failure without assuming a time saving.

The [remaining queue](../refresh-2026-12-27/remaining.csv) contains 329 revised guides, 107 revised API references and 54 new guides. The [two earlier follow-ups](../refresh-2026-12-27/outside-c71.csv) remain separate. C72 stopped for review. No C73 work or Git publication was performed.
