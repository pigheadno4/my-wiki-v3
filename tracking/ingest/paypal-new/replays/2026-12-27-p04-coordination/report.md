# P04 replay of incremental review and selective query evidence

**All 65 restored reports reopened review. All 126 saved answers retain their final passing grades.** Incremental preparation reduced repeat processing by 80.1%. The 27 query orders carried 110,654 fewer bytes of evidence. End-to-end time is essentially unchanged when recorded model and editing times stay fixed.

## Timing for the same 63 PayPal guides

| Measure | [Live P04](../../paypal-new-campaign-04/retrospective.md) | [First replay](../2026-12-27-p04-review/report.md) | This replay |
|---|---:|---:|---:|
| Activation to installation | 29m 17.75s | 29m 17.78s | 29m 17.77s |
| No job active before installation | 6m 34.21s | 6m 34.24s | 6m 34.23s |
| Assisted query batch | 4m 49.89s | 4m 49.94s | 4m 49.94s |
| Activation through close | 34m 53.91s | 34m 53.99s | 34m 53.97s |
| Guides per minute to installation | 2.150 | 2.150 | 2.150 |

The first column is observed. Both replays keep the same 10-job peak and fallback to eight, the 17 + 13 + 7 fresh merge reviews, 14 transfers and recorded bottlenecks. The right column applies the paired local timing differences to the previous replay. It gives no time credit for shorter prompts or potentially earlier writing. The original Venmo follow-up ran entirely within a retry. Neither replay subtracts it from elapsed time.

### Local measurements in milliseconds

| Cost | First workflow remeasured | Updated | Change |
|---|---:|---:|---:|
| All coordinator passes | 32.64 | 21.57 | -33.9% |
| First pass | 29.50 | 17.67 | -40.1% |
| Second pass | 3.05 | 3.80 | +24.6% |
| Query selection and verification | 50.87 | 51.01 | +0.3% |
| Reading the selected files alone | 6.37 | 6.25 | -1.9% |

Medians from 15 alternating runs after warm-up. Both coordinator paths include receipt checks, provisional grouping, full reconciliation and validation of saved resolutions. The smaller second pass takes slightly longer because it has less repeated work to remove. Incremental timing includes creating the cited draft packets. The query comparison starts with the same prepared inventory and coordinator assessments. Candidate verification still checks complete documents. File reading alone is a diagnostic and is excluded from the elapsed calculation. These local timings exclude judgment, service time, regression fixtures and test execution. See [samples and timing assumptions](results.json).

## Where the coordinator can save time

The [new queue](../../../../../scripts/paypal_incremental_review.py) rebuilds only affected pages on each arrival. Before the final full check it visited 60 reports instead of 334 in pass one and 12 instead of 27 in pass two. The final pass had no findings. Every complete pass still runs a fresh full check.

The [arrival trace](arrivals.json) shows 43 of 48 first-pass corrections and 7 of 12 later corrections ready for private preparation at least ten seconds before the corresponding pass ended. Five superseded revisions were withdrawn. Waiting for all known readers preserves the other reviewer's input, including conflicting proposals. The coordinator retains all 65 individual dispositions.

The live [event log](../../paypal-new-campaign-04/events.jsonl) shows 221.92 and 36.21 seconds from the respective pass ends to reconciliation. It does not isolate time spent writing. To test sensitivity, the replay schedules a single coordinator, oldest ready first, only while another job is active. It excludes the recovery interval, proposal collection, and one second on each side of every event. Each hypothetical task must fit uninterrupted before the barrier.

| Assumed movable work per correction | Corrections that fit | Conditional saving | Installation | No active job |
|---|---:|---:|---:|---:|
| 1 second | 50 | 50s | 28m 27.77s | 5m 44.23s |
| 2 seconds | 36 | 72s | 28m 05.77s | 5m 22.23s |

These scenarios assume each early task displaces exactly that much previously serial work. The first workflow also permitted early preparation. Any work already done early earns no additional saving. Measure actual draft start, end and rework times in the next live run before claiming a gain.

## Query evidence and quality

| Evidence, same 27 batches | First replay | Updated |
|---|---:|---:|
| Extra files across orders | 38 | 32 |
| Orders needing additions | 11 | 10 |
| Added document bytes | 463,105 | 352,451 |
| Total document bytes | 1,964,344 | 1,853,690 |

Across 34 linked claims, the [selector](../../../../../scripts/paypal_selective_evidence.py) keeps the source summary and full capture for 28, the full capture for five and an identical rule already present for one. Repeated links are deduplicated within each order. This cuts supplemental bytes by 23.9% and total bytes by 5.6%. Counts exclude instructions, metadata and outputs. Primary guides, older comparisons and required supplements remain intact.

- **Commerce Cart** accounts for 101,984 bytes from one repeated reference pair alone. This one case supplies 92% of the reduction, so other batches may see smaller gains. The December Create a cart header row in the [reference at line 53](../../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/reference-2026-12-26.md#L53) exactly matches the [integration guide at line 146](../../../../../raw/paypal-new/api/rest/integration/commerce-cart-api/integrate-2026-12-26.md#L146) already in the same order. Attribute the 72-hour rule to the integration guide. The quick start gives no window. The separate payment-completion question retains the full integration raw, including the 4xx exception at line 1509.
- **Venmo** retains all four linked guides and four raw captures from the original follow-up, including [the USD restriction on line 40](../../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md#L40). The [question ledger](questions.json) records 63/63 routes and 62/63 details initially, then 63/63 details after the original follow-up. No fresh first-call answers were generated.
- **Regression coverage** includes 53 initial and 12 follow-up reports on 33 targets. The [restoration results](restorations.json) match the previous replay byte for byte. All 47 component edits reopened review. Withholding any report blocked the incremental pass. The original reader sets, approvals, resolutions, 315 quote checks and three fixed audits were verified. These checks establish retention of known findings. Fresh reviewer recall remains unmeasured.

## Reproduce

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p04-coordination/coordination.py` at the repository root. The [script](coordination.py) verifies the [frozen first replay](control/baseline.json) and 2,030 live-run archive files before and after. The historical verifier uses original rule files and the exact original log hash beneath later entries. The remaining 81 installed files match directly. [Tests](validation.json) passed all 48 focused checks. Full discovery expanded from 981 to 991 tests with the same six GitHub registry failures. No new service calls, wiki edits or publication occurred.
