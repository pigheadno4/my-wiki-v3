# Adyen query benchmark · December 29, 2026

**D6 passed.** Eight readers finished the same 48 questions in **5m 19s**, 111 seconds sooner. Strict passes fell from 47 to 46. F4 and G2 each lost a material condition. Keep the scheduling change and address those two coverage gaps before treating the overall query workflow as a quality improvement.

[Paired grades](paired.csv) · [First answers and citations](answer-review.csv) · [Reader times](group-times.csv) · [Previous control](../2026-12-29-c71-c77-recheck/report.md) · [Protocol](protocol.md)

## Speed and quality

| Same 48 questions | Previous | Balanced | Change |
| --- | ---: | ---: | ---: |
| Elapsed window | 430 s | 319 s | 25.8% shorter |
| Slowest group | 430 s | 290 s | 32.6% shorter |
| Median group | 251 s | 241.5 s | 3.8% shorter |
| Sum of reader time | 2,132 s | 1,876 s | 12.0% lower |
| Difference between first and last start | 60 s | 31 s | 29 s shorter |
| Strict passes | 47/48 (97.9%) | 46/48 (95.8%) | −1 |
| Accurate | 48/48 | 48/48 | Unchanged |
| Complete | 47/48 | 46/48 | −2.1 percentage points |
| Supported by evidence | 48/48 | 48/48 | Unchanged |

All 18 multi-source questions passed again. Single-guide decisions rose from 16/17 to 17/17. API questions fell from 6/6 to 5/6, and change questions fell from 7/7 to 6/7. All [162 citations](citations.csv) validated against 139 dated files. D1 and E6 again used more specific authorities for two of the 66 intended question-to-source matches.

## D6 and the two regressions

**D6 · transfer instrument corrections · passed.** The [first answer](answers/answers-R1.json) explicitly says “The guides do not say which individual bank edits automatically trigger a recheck or revoke verification.” In the [previous answer](../2026-12-29-c71-c77-recheck/answers/answers-D.json) that distinction appeared only in notes. This time it accompanies examples of bank checks, the instrument ID, API and Customer Area rights, inspecting `problems`, continued use of the ID and irreversible deletion. See the [update guide](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L633), [verification issues](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L951), [bank check examples](../../../../../raw/adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-12-27.md#L296) and [deletion instructions](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L1131).

The answer also identifies a document discrepancy. The guide says to send changed fields. The [v4 PATCH table](../../../../../raw/adyen/api-explorer/legalentity/latest/patch/transferInstruments/%28id%29/2026-11-03.md#L34) marks three body fields required. The December register flags that November capture as unchanged. Runtime acceptance remains unresolved.

The following corrections are separate from the scored first answers.

- **F4 · payment links.** The [reader](answers/answers-R1.json) correctly identified forced expiry and the response states but stopped at the PATCH reference. The [payment result guide](../../../../../raw/adyen/docs/unified-commerce/pay-by-link/create-payment-links/api/2026-12-27.md#L767) says to match the `AUTHORISATION` webhook’s `additionalData.paymentLinkId` to the link and `pspReference` to the payment, then inspect `success`. Manual capture still applies when enabled.
- **G2 · Classic 3DS continuation.** The [reader](answers/answers-R8.json) correctly distinguished initiation, continuation and both dates. The [continuation table](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27.md#L74) marks `billingAddress` optional generally but requires the complete object for browser 3DS2. The answer omitted this and only associated the channel and notification URL with initiation. Check their [nested requirements](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27.md#L206) on the continuation operation as well.

**Recommended next checks.** Before closing an API lookup, locate positive proof of any requested downstream outcome. For a requested field list, check conditional requirements in the descriptions as well as the required column. Both can run in the original answer pass.

## CashOut and partial capture

All [six extra answers](extra-answer-review.csv) passed on the first attempt in both runs. The separate group took **169 s**, down from **184 s** (8.2% shorter). Both CashOut answers preserved the conflict between the overview and request minimums without claiming to know enforcement. All four partial capture answers kept the exception for the initial remainder separate from what might happen after a later capture. All [15 citations](extra-citations.csv) validated.

| All 54 questions | Previous | Balanced |
| --- | ---: | ---: |
| Time from first start to last answer | 7m 12s | 6m 25s |
| Peak simultaneous readers | 8 | 8 |
| Sum of reader time | 2,316 s | 2,045 s |
| Strict passes | 53/54 (98.1%) | 52/54 (96.3%) |
| Accurate and supported | 54/54 | 54/54 |

The six extra questions ran when a reader slot opened. Counting the overlap once, the combined window shrank by **47 seconds (10.9%)**. Grading and offline verification are outside these times. See the [comparison](comparison.json).

## What changed and how to interpret the result

The [query rules](../../../../../rules/query-and-synthesis.md) now require the reader to put decision-changing limitations in the answer itself and check them against its notes before sending. The [batch planner](../../../../../scripts/query_batches.py) distributes expensive questions across readers before dispatch. It used elapsed times from prior groups and the number and size of distinct files previously cited. The six questions in the old slowest group ran across five readers. The gap between fastest and slowest main groups narrowed from 223 to 110 seconds.

The planner estimated 263–273 seconds per group. Actual durations ranged from 180 to 290 seconds. Treat the estimates as a scheduling aid. Group membership, start spread and service load can all affect the measurements. A single paired run with both changes cannot establish how much either one contributed or predict individual question latency.

## Reproduction and checks

The ingestion results and controls stayed fixed. The offline verifier checked the 221 control files, 631 selected source pages, 1,208 dated raw files and the exact question packets. Each ID received one independent first answer. The coordinator graded those answers against the existing rubric and retained the [original responses](answers/). No retries or corrections entered the scores.

From the repository root, use Python 3.12 to regenerate the schedule, verify the evidence, and recompute the tables from the recorded grades and reader times. These commands make no model calls.

```sh
audit=tracking/ingest/adyen/audits/2026-12-29-adyen-query-balance
out=$(mktemp -d)
python3 -B "$audit/prepare.py" "$out"
python3 -B "$audit/verify.py" "$out"
```

All 20 focused tests passed. The full suite ran 1,095 tests with the same six GitHub registry failures as the control. See the [test results](tests.json) and [rule changes](rule-changes.diff).
