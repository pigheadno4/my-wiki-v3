# Braintree and PayPal query benchmark

**December 27, 2026 · B47 through P04 · 48 unchanged questions**

[Answer quality](#answer-quality) · [Timing](timing-comparison.json) · [Retrieval](paired-metrics.json) · [Previous audit](../2026-12-27-b47-p04-recheck/report.md) · [Original control](../2026-12-27-b47-p04/report.md)

## What changed

**All 48 answers passed.** The full set finished 39 seconds sooner. The median six-question batch took 37.5 seconds longer. Scheduling helped more than the small improvement in the longest batch.

The [query rule](../../../../../rules/query-and-synthesis.md#questions-that-need-several-sources) now groups the full question and a short search per authority, checks both sides of comparisons and reuses complete verified reads within a batch. Follow-ups target missing facts. The [catalog helper](../../../../../scripts/wiki_catalog_search.py) adds opt-in source prose and direct-page search, separate provider rankings, batched input and local capture candidates. Direct API lookup, known-title ranking, date and version checks, full reads and the fallback search remain in place. The coordinator dispatched previously long batches early using saved duration alone.

## Time to answer

| Measure | Original | Previous | This run | Change from previous |
|---|---:|---:|---:|---:|
| First start to last submission | 428.8 s | 299 s | **260 s** | −13.0% |
| Slowest batch | 374.8 s | 266 s | 256 s | −3.8% |
| Second slowest | 281.3 s | 203 s | 253 s | +24.6% |
| Median batch | 175.6 s | 174 s | 211.5 s | +21.6% |
| Sum of eight durations | 1,633.7 s | 1,381 s | 1,692 s | +22.5% |
| First to last start | 54 s | 33 s | 27 s | −6 s |

Only H finished its own six questions sooner. It started 33 seconds after the first batch last time and first this time. A finished last at 260 seconds. **Scheduling explains much of the wall-time difference.** Applying the previous starts to the new durations yields a hypothetical 289 seconds. Applying the new starts to the previous durations yields 266 seconds. These calculations hold durations fixed. Neither is an additional model run.

| Batch | Previous start offset | Current offset | Previous duration | Current duration | Change |
|---|---:|---:|---:|---:|---:|
| A | 0 | 7 | 203 | 253 | +50 s |
| B | 3 | 27 | 109 | 146 | +37 s |
| C | 8 | 7 | 180 | 249 | +69 s |
| D | 10 | 16 | 172 | 205 | +33 s |
| E | 14 | 19 | 144 | 200 | +56 s |
| F | 18 | 24 | 131 | 165 | +34 s |
| G | 33 | 14 | 176 | 218 | +42 s |
| H | 33 | 0 | 266 | 256 | −10 s |

[Batches and submission hashes](batches.csv) · [Citation workload](batch-workload.csv)

The [eight groups](questions.txt) each held the same six questions as before. Timers span each fresh session's start to answer submission at roughly one-second precision. They include retrieval and reasoning, exclude preparation and grading, and overlap. There are no per-question clocks. The new answers contained 4,084 whitespace-delimited words versus 4,121 previously, with 168 raw citations versus 150. Distinct files cited within each batch totaled about 2,082 KiB versus 1,873 KiB. Citation size cannot establish how much a model actually read. Service variation, scheduling, local load and evidence choices all affect a single run.

## Finding multiple sources

Each unchanged question was searched in both provider catalogs, preserving **five slots per provider**. The targets are the original answers’ primary captures from the 377-page selection. A question counts as complete here only if every such capture appears in its own provider's first five. Other valid supporting or historical sources can satisfy a reviewer. This diagnostic measures discovery separately from answer correctness.

| Whole-question search | Previous route | Expanded search |
|---|---:|---:|
| Found at least one original primary | 43/48 | 47/48 |
| Found every original primary | 25/48 | **31/48** |
| Found every primary where two or more were cited | 13/34 | **17/34** |
| Question–primary pairs found | 81/118 | 90/118 |
| Median local lookup, both indexes ready | 0.47 ms | 1.56 ms |
| 95th percentile local lookup | 0.96 ms | 2.60 ms |
| Median build for both providers | 0.36 s | 0.87 s |

The previous algorithm reproduced every saved target rank. The expanded search gained ten target hits and lost one. G5's Android setup page moved to sixth. Its separately focused setup phrase put it first and the new answer cited it. H6 missed all three original primary pages on the full question. Searching the subscription version separately returned the v5 integration first. H5’s two focused phrases each found their respective primary first. [Examples](focused-examples.csv) were examined after ranking and receive no additional score. A focused phrase may still match a different operation, such as saving without purchase instead of with purchase.

[Per-question ranks, candidates and timings](paired-questions.csv) · [Paired timings](paired-metrics.json)

The local comparison alternated order over 12 timed searches after one warm-up. Per-question timing sums the two provider medians. Index construction was timed separately across four builds per mode. These measurements exclude command startup, reading the evidence for an answer and generation. The previous answer runs were reused. The search implementation was developed on these questions, including comparing equal field weights with a higher weight for evidence terms. Treat the results as a regression check on this set. Test a new set before projecting improvements to other workloads.


## Answer quality

| First submissions | Original | Previous | This run |
|---|---:|---:|---:|
| Pass | 48/48 | 47/48 | **48/48** |
| Partial / fail | 0 / 0 | 1 / 0 | 0 / 0 |
| Unique primary captures cited | 107 | 100 | 106 |
| All distinct raw files cited | 144 | 138 | 149 |
| Direct routes cited | 5/5 | 5/5 | 5/5 |
| Answers citing every original primary | 48 | 35 | 38 |

[First submissions and independent reviews](benchmark/) · [Answer text and grading reasons](answers.csv) · [Question-level comparison](quality-comparison.csv) · [Evidence hashes](benchmark-hashes.json)

Each of eight independent sessions answered its assigned six questions without prior answers, grades or expected paths. Another session graded the group against the dated local captures, using the [unchanged rubric](benchmark/grader.md). Reviews covered scope, requested parts, exceptions and traceable evidence. All 48 questions cited at least one primary. The script verified paths and line bounds for 518 answer ranges and 443 reviewer ranges. Human or model judgment is still required for meaning. No retry or follow-up received first-pass credit.

- **A3** moved from partial to pass. The answer distinguished a documented change to the supplied request from the unspecified time of that change in the [December 26 iOS guide](../../../../../raw/braintree/docs/guides/paypal/pay-later-offers/ios/v7-2026-12-26.md#L40). The later repository snapshot remained outside the cutoff. The timing check was already present in the rule at the start of this run.
- **H6** passed despite the initial ranking miss. The answer distinguished the [v5 approval callback](../../../../../raw/paypal-new/subscriptions/integrate/v5-2026-12-26.md#L249) from a [payment webhook](../../../../../raw/paypal-subscriptions-webhooks.md#L18) and attributed conflicting retry guidance to the relevant editions.
- **F3** passed and exposed a stale statement. The [April style note](../../../../../wiki/sources/source-paypal-apm-style-reference.md#L46) and its [catalog entry](../../../../../wiki/paypal-index.md#L419) describe OXXO as absent elsewhere. The [December overview](../../../../../raw/paypal-new/oxxopay-2026-12-26.md#L15) and [three catalog entries](../../../../../wiki/paypal-index.md#L132) now document OxxoPay. Treat the absence claim as historical. The wiki and ingestion outputs were held fixed for this query-only test.

## Recommendation

Keep longest-first dispatch and separate searches for each authority. Use direct lookup for exact references. For the next controlled test, compare unconditional expanded search on multi-part questions with a lighter first pass that expands only missing or conflicting parts. Hold launch offsets steady and measure time to first useful evidence, repeated reads and per-question completion. Preserve complete evidence reads and independent grading. The fresh answers improved by one pass, while seven batches took longer. A blanket expansion has a real cost.

## Reproduction and checks

- [Inputs and dispatch order](run.json) · [Rules at dispatch](benchmark/query-at-dispatch.md.txt) · [Search implementation at dispatch](benchmark/search-at-dispatch.py.txt) · [Prior implementation](control/wiki_catalog_search.py) · [Prior audit hashes](control-files.json)
- The same 48 questions, 377 primary raw hashes and six campaign manifests were checked. All 108 saved control files and 431 other pinned wiki and rule files matched. Standard title lookup still reproduces the exact saved rank and first five results on all 377 title queries. No new ingestion, collection or change to wiki content was made.
- All [11 catalog tests](../../../../../tests/test_wiki_catalog_search.py) passed. The [full suite](test-results.json) ran 1,004 tests with the same six GitHub registry failures as the previous audit.
- From the repository root, run `python3.12 -B tracking/ingest/paypal-new/audits/2026-12-27-b47-p04-query/compare.py`. The [script](compare.py) verifies the saved run and repeats local ranking without changing timings. `--measure` replaces the local timing measurements. `--answers` regenerates the comparison from the submitted files. Neither option invokes models. Reproduction needs the recorded working tree and both prior audit directories.
