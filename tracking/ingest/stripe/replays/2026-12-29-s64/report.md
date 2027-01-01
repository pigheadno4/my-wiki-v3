# Stripe S64 replay before S65

**All 16 source returns, 8 combined returns and 200 answers were preserved.** Preparing dependencies earlier identified all five chapters that needed review again. Separating page and chapter URLs resolved both historical validation failures in local checks. The replay used the [original S64 results](../../refresh-2026-12-29/S64/results.md), including every retry and independent review. No new model calls, ingestion, publication or S65 work took place.

## Speed and coordinator time

The [event replay](schedules.json) covers 100 captures from first dispatch to final release. With no time savings assumed, it reproduces the observed run exactly. The last two columns model different amounts of preparation overlapping the initial combined reviews. Neither is a measured live speedup.

| Measure | S64 observed and unchanged replay | 16.49 s overlap | 32.99 s overlap |
| --- | ---: | ---: | ---: |
| Elapsed seconds | 1,454.74 | 1,438.25 | 1,421.75 |
| Captures per hour | 247.47 | 250.30 | 253.21 |
| Elapsed reduction | — | 1.13% | 2.27% |
| Combined reviews and corrections | 379.98 s | 363.49 s | 347.00 s |
| Gap before reopened drafts | 78.23 s | 61.74 s | 45.24 s |
| Time with zero active calls | 97.97 s | 81.47 s | 64.98 s |
| Share with zero active calls | 6.73% | 5.66% | 4.57% |
| Median combined return to verified correction | 167.16 s | 150.67 s | 134.18 s |
| Median verified correction to dispatch | 0.638 s | 0.638 s | 0.638 s |
| Only a Radar source call active during combined review | 130.66 s | 130.66 s | 130.66 s |
| Mean concurrent calls | 7.48 | 7.56 | 7.65 |

**How the estimate works.** The last of the three source-affecting reports arrived 1,094.730 seconds after dispatch. The last initial combined review finished at 1,127.715 seconds. The first reopened draft started at 1,205.944 seconds. If enough preparation can move into the 32.985 seconds between those first two events, the coordinator could use part or all of that interval. The two scenarios shift the final 20 calls together by half or all of it. They preserve all 475 calls, their durations and order, 10,879.18 total call-seconds, peak concurrency of ten and the fallback policy. S64 never needed fallback to eight.

The [original gap](../../refresh-2026-12-29/S64/coordination.json) includes launcher access and waiting. The ledger does not separate those from evidence preparation. The actual saving could be zero. Time without calls is a proxy for coordinator delays. It includes waiting. Correction intervals also include dependent reviews and may overlap. The 130.66 seconds of serial Radar work remain in every scenario.

**Measured local cost.** In [11 warm paired trials](measurements.json) alternating which path ran first, the median for rebuilding original cues, quotes and 118 review handoffs was 425.87 ms. Adding the plan, a fresh comparison, 120 order and candidate checks and the evidence comparison brought it to 581.20 ms. The median paired difference was **+155.70 ms per 100 captures**. Initial preparation alone took 21.77 ms at the median. These local tests use loaded records, exclude model calls and the separate full validator, and are shown separately from the elapsed projections. Charging the full difference once in series would leave 32.83 seconds in the larger scenario.

## What the two rules changed

1. **[Prepare dependencies during the initial review](../../../../../rules/psp/stripe.md#prepare-dependencies-before-combined-review).** The [plan](plan.json) used the frozen routing, raw documents, original pages, first independent approvals and required audits. A test removed later versions and rejection records and obtained the identical plan. The coordinator still identifies the affected chapter from the actual reviewer report. The helper calculates which approvals become stale, checks dependencies and binds the supporting passages to both roles.
2. **[Verify page and chapter URLs separately](../../../../../rules/psp/stripe.md#verify-the-page-url-and-each-chapter-url).** Pin each legacy page to its first approved route and check each chapter against its own capture. A coordinator mismatch now holds that file and its successors before an automatic retry. The [attempt checks](attempts.json) cover all 120 drafts, including the two that stopped before independent review. Both failures were reproduced from original worker outputs and actual predecessors. The restricted renderer also reproduced both stored second receipts exactly. The corrected validator passed both reconstructed first receipts and rejected deliberately unrelated URLs. S4265 remained dependent on S4260.

S4231 and S4260 used 94.62 summed worker-seconds on first attempts and 101.05 on second attempts. Both first drafts lacked independent review. Crediting those retries as elapsed savings or treating the initial drafts as accepted would overstate the result. Both second drafts and all later corrections remain in the comparison.

## Knowledge quality

| Check | S64 | Verified replay |
| --- | ---: | ---: |
| Captures with dated comparisons / new captures | 39 / 61 | 39 / 61 |
| Factual chapters / direct raw references | 97 / 3 | 97 / 3 |
| Accepted first drafts | 81/97 | 81/97 |
| Accepted first combined reviews | 36/42 | 36/42 |
| Source returns / requests | 16 / 19 | 16 / 19 |
| Combined returns / requests | 8 / 14 | 8 / 14 |
| Classification returns / coverage repairs | 11 / 1 | 11 / 1 |
| Reopened chapters | 5 | 5 |
| Approved answers | 200/200 | 200/200 |
| Additional independent answer checks | 6/6 | 6/6 |
| Exact quotes | 492 | 492 |

[Correction records](corrections.json) tie each request to delivery, its changed field or file, the next review and final approval. The replay verified all 50 combined versions across 42 topics, including the repeat returns for Tax and Terminal. Five reports involved only topic edits. The [three source-affecting reports](dependencies.json) required the following work.

| Combined review | Ordered rechecks | Supporting evidence matched to the original delivery |
| --- | --- | --- |
| Checkout | S4231 | S4230 on variable and inline pricing |
| Radar | S4259 → S4260 → S4265 | S2473 general availability and S2506 preview, with separate list defaults and options on both S4259 retries |
| Terminal | S4745 | Dated connection-token object on reader scope |

The [answer comparison](answers.json) rebuilt the [answer book](../../refresh-2026-12-29/S64/answers.md) byte for byte from the approved records. It verified 194 factual answers, six direct lookups and the extra audits for S4301, S2390 and S2473. S4594's rejected invoice tax answer and its corrected `2026-12-16.preview` qualification were checked separately. The replay verifies preservation of the original judgments. It cannot establish how a fresh reviewer would answer or independently discover the issues.

## Verification and next round

The [replay](replay.py) checks 368 original inputs and reconstructs all 135 installed hashes. It validates 133 typed pages, prior attachments, chapter links and all 39 earlier raw and diff pairs. No affected duplicate route remained. The 65 other duplicate keys in the original scan were outside scope. The live comparison found 134 identical files plus a later Braintree Web entry above the unchanged S64 log history. The campaign remained at 1,215 confirmed and 102 queued.

All 166 Stripe tests and 12 replay tests passed. The full suite had the same six GitHub registry failures before and after the changes, with 1,181 and 1,193 tests respectively. The failures concern the repository inventory, Adyen Postman, Braintree GraphQL, the two Stripe mobile SDK profiles and PayPal Messages iOS.

Run from the repository root. `--live` adds read-only comparisons against the current rules, queue and installed files. Omit it for the saved replay. `--measure` repeats the paired timing trial without replacing the stored results.

```sh
python3 -B tracking/ingest/stripe/replays/2026-12-29-s64/replay.py --live
python3 -B tracking/ingest/stripe/replays/2026-12-29-s64/test_replay.py
python3 -B -m unittest discover -s tests -p 'test_*stripe*.py'
```

**Recommendation for S65.** Keep ten shared jobs with fallback to eight. Log evidence preparation, launcher waiting and predecessor waiting separately. That will show how much of the overlap is achievable and whether the URL check prevents retries without reducing review coverage. S65 remains paused.
