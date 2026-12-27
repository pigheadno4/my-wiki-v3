# Stripe S47 replay of completeness checks and early warnings

26 December 2026 · [Updated rules](../../../../../../rules/psp/stripe.md#stripe-completeness-and-provisional-warnings) · [Live S47](../../../stripe-campaign-47/report.md) · [Frozen detections](detection.json) · [Results and timings](results.json)

**Both checks passed the historical regression.** The replay caught both S47 source errors before audit, prepared both S47 merge warnings during drafting and retained all six S46 merge checks. The extra local work measured **0.137 seconds** for the round. On the saved schedule, moving a quarter of the time spent before the second merge build into drafting would shorten S47 by **2m 33s**. Actual savings depend on when people and reviewers can act on each warning.

## Speed and coordinator overhead

Only the first row is a live measurement. The other rows use the same 100 captures, 93 factual jobs, seven navigation routes and all 586 original attempts. They preserve both review waves, expansion to 93 source audits, ten transport retries, the ten-call limit and fallback to eight. The [timing calculation](schedule.py) charges the measured incremental work once within classification and drafting.

| S47 workload | Total | Time saved | Captures/min | Coordinator alone | Merge with rework | Coordinator plus merge |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Observed live | 67m 34s | — | 1.48 | 112.9 s | 850.6 s | 963.5 s |
| Estimated, no work moved | 67m 34s | −0.14 s | 1.48 | 112.9 s | 850.6 s | 963.5 s |
| Estimated, 25% eligible | 65m 01s | 2m 33s (3.8%) | 1.54 | 112.9 s | 697.7 s | 810.6 s |
| Estimated, drafting window fully used | 64m 38s | 2m 56s (4.3%) | 1.55 | 112.9 s | 674.5 s | 787.4 s |

The [live definition](../../../stripe-campaign-47/metrics.json) counts coordinator time outside classification, drafting, audits and the entire merge interval. That measure stays flat. The 25% scenario reduces coordinator time including merge by 15.9%. Draft approvals remain 4.69/min to two decimal places. Factual contributions per minute across the entire run rise from 1.38 to 1.43 in that scenario.

The [event log](../../../stripe-campaign-47/events.jsonl) shows 232.7 seconds in merge review waves and 618.0 seconds between them. The replay protects 6.3 seconds of rebuilding and validation. The remaining 611.7 seconds included investigation, writing and waiting. The log does not separate them. The model assigns the eligible share equally to the two warnings. One coordinator can work only after the last supporting approval and only until drafting ends. The payroll evidence had 176.1 seconds left and the payout evidence had 92.6 seconds. Those windows overlap. Assuming 50% or 100% eligibility gives the same 176.1-second ceiling under this model. The 25% share is an illustration.

**Separate audit sensitivity.** The first three source audits took 32.2 seconds. Another 637.4 seconds elapsed through expansion, corrections and rechecks. If both issues were resolved before sampling, all three fixed audits passed, and the four recorded correction calls were charged serially at 242.8 seconds, the arithmetic gives 61m 00s (9.7% less time) with no merge savings. This depends on a different audit outcome. The main comparison credits none of this time. A material partial or failure still requires full expansion.

## What the checks found

The [replay](replay.py) screens both classification answers and the proposed source and shared claims. It feeds only independently approved factual contributions to the [comparison helper](../../../../../../scripts/stripe_ingest_checks.py). It freezes the signals before reading the [grading key](grading.json), original audit findings, rejected merges, amendments or final pages. The rules were designed with these incidents in mind. The test establishes regression coverage on known wording.

| S47 defect | Evidence surfaced | Earlier opportunity |
| --- | --- | ---: |
| Terminal fee check | The integrator performs the check for connected accounts. The draft assigned it to the accounts themselves. Lines 426, 686, 948 and 1221. | 18m 33s before the fixed audit started |
| Legacy onboarding | The completion webhook must confirm Treasury and each additionally requested capability. Lines 258 and 266–268. | 13m 23s before the expanded audit of this source |
| Manual payout timing | The payouts guide generally estimates two hours. Both timing guides give one business day. The instant estimates overlap. | 1m 33s before drafting closed |
| ACH payroll field | The mixed-version guide uses `transaction_purpose` on OutboundPayments. The v2 guide assigns that name to Payout Intents and `purpose` to Outbound Payments. | 2m 56s before drafting closed |

Both proposed warnings cover the exact seven affected destinations. A third timing guide invalidated the earlier two-guide proposal. Both corrected source receipts were reindexed. The previously recognized V660p availability difference remained separate. The provider conflicts remain unresolved in the wiki.

The [S46 regression](../2026-12-26-s46-coordinator/grading.json) matched the €150 boundary, Illinois shipping origin, `not_collecting` causes, US V660p availability, Mexico reader eligibility and V660p charging. The [grader](grading.py) checked each original finding, source, side and raw location. Withholding each opposing side removed its alert in all 16 tests across S46 and S47.

**Limits on completeness.** The local checks flagged two classification submissions and three source submissions across repeated attempts. Both pre-audit defects were present in the last individually approved drafts. The 100 accepted classifications and 93 final drafts were clear. Across the wider set of first attempts that reviewers returned, only 2/15 classifications and 1/10 source drafts had any local flag. The flag can concern a different claim. One additional classification stopped before review. Keep independent full reads and broader comparisons. No new query or model quality benchmark ran.

## Verification

- Nine paired passes after warm-up measured 74.1 ms for the old index, 100.7 ms for the extended index with private proposals and 110.4 ms for the 221 worker handoffs. Both indexes processed 95 approvals including the two corrections. The median paired increase was 136.8 ms, ranging from 135.6 to 199.6 ms. These are in-memory checks. The separate replay through validation took 1.90 seconds before benchmarking.
- [Reconstruction](restore.py) used the saved approvals, first plans and historical corrections. All 116 S47 pre-warning hashes, 116 final S47 hashes and 104 final S46 hashes matched. The temporary verifier restored the pinned S47 rules and shared log, leaving a newer Braintree entry intact. Seven navigation routes and ten missing selector variants stayed unchanged.
- All 53 Stripe ingestion tests and 68 pilot tests passed. The 908-test repository suite had the same six GitHub registry failures recorded in [S47](../../../stripe-campaign-47/source-generation/promotion/results.json).
- The [manifest](manifest.json) pins 483 S47 files, 446 S46 files, the prior replay and the paused checkpoint. No new model requests, collection, live wiki edits, campaign changes, commits or publication. S48 remains queued.

To reproduce at the S47 checkpoint, run from the repository root. The first command checks the frozen detections. The second prints fresh local timings with the same historical evidence.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s47-completeness/replay.py --detect | cmp - tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s47-completeness/detection.json
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s47-completeness/replay.py
```
