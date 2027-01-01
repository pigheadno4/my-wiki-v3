# Adyen query benchmark · December 29, 2026

**All 54 first answers passed, up from 52.** F4 and G2 recovered the two missing conditions. D6 retained its pass and no answer regressed. The full reader window grew from **6m 25s to 10m 42s** (+4m 17s). Both runs peaked at eight readers.

[Paired scores](paired.csv) · [Main answers](answer-review.csv) · [Six extra answers](extra-answer-review.csv) · [Reader times](group-times.csv) · [Comparison data](comparison.json)

## Speed and quality

| Timing | Balanced control | With both checks | Change |
| --- | ---: | ---: | ---: |
| 48 main questions | 5m 19s | 10m 42s | +101.3% |
| Slowest main group | 4m 50s | 10m 00s | +106.9% |
| Median main group | 241.5 s | 331.5 s | +37.3% |
| Main start spread | 31s | 55s | +77.4% |
| Six extra tests | 2m 49s | 2m 56s | +4.1% |
| All 54, including overlap | 6m 25s | 10m 42s | +66.8% |
| Sum across all nine readers | 2,045 s | 3,078 s | +50.5% |

| Strict quality | Balanced control | With both checks |
| --- | ---: | ---: |
| Main questions | 46/48 | 48/48 |
| CashOut and partial capture | 6/6 | 6/6 |
| All questions | 52/54 | 54/54 |
| Accurate | 54/54 | 54/54 |
| Complete | 52/54 | 54/54 |
| Grounded | 54/54 | 54/54 |

All 18 multi-source questions passed. Both CashOut answers retained the two conflicting minimums and uncertainty about enforcement. All four partial capture answers kept the first-capture exception separate from later balances. The [main citation ledger](citations.csv) and [extra ledger](extra-citations.csv) contain 193 verified references across 157 dated files. All 193 appear in the answers. For D1 and E6 the specific split refund and capture guides again supplied the relevant claims in place of the expected general split transactions overview. The main set had the same 64/66 exact source matches as before, with all 9/9 in the extra set.

## Where the time went

The same group, R6, finished last in both runs. In the control it started 29 seconds after the first reader and spent 290 seconds answering. This time it started 42 seconds after the first reader and spent 600 seconds answering. The extra 13 seconds before its start and 310 seconds in its session explain the entire 323-second difference on the main set. The extra questions began 24 seconds after the first slot opened, compared with 26 seconds before. They finished during the main run, saving the previous 66 seconds of additional elapsed time.

| Main group | Previous | Current | Change | References | Answer words |
| --- | ---: | ---: | ---: | ---: | ---: |
| R6 · Web Components, terminal settings, transfers and 3DS | 290 s | 600 s | +310 s | 21 → 21 | 1,152 → 1,262 |
| R1 · includes D6 and F4 | 287 s | 521 s | +234 s | 17 → 25 | 1,101 → 1,365 |
| R8 · includes G2 | 180 s | 376 s | +196 s | 20 → 22 | 716 → 895 |

These three groups accounted for 740 of 1,026 additional main reader seconds (72.1%). The main set cited 176 references, up from 162, and used 8,332 answer words, up from 7,520. Words are whitespace-separated units in the answer body. The [reader table](group-times.csv) also counts the bytes in distinct cited files per group. References, bytes and words are workload indicators. They cannot measure all reads or model processing time. R6 took 310 seconds longer with the same number of citations. R7 took 132 seconds longer with fewer citations and fewer words.

**Recommendation.** Keep both checks for correctness. In the next speed test, time discovery, evidence reads and answer writing separately per question. Repeat the same assignments before changing concurrency or reducing evidence. The slowest group contained none of the three priority questions.

## The three priority questions

| Question | Control | Current | Checked in the first answer |
| --- | --- | --- | --- |
| [D6 · Bank account corrections](answers/answers-R1.json) | Pass | Pass | Gives the transfer instrument ID and rights. Separates examples of verification failures from a prediction that any specific edit, even an IBAN change, automatically invalidates verification. Explains how to check the result and why deletion is irreversible. |
| [F4 · Payment links](answers/answers-R1.json) | Incomplete | Pass | Gives the expiry-only request and the four returned states. Uses the `AUTHORISATION` webhook, matches `additionalData.paymentLinkId` to the link and `pspReference` to the payment, reads `success` and preserves the need for manual capture when enabled. |
| [G2 · Classic 3DS](answers/answers-R8.json) | Incomplete | Pass | Compares September and December, separates initiation from both continuation branches and places `billingAddress`, `threeDS2RequestData.deviceChannel` and `notificationURL` on the applicable browser continuation. Explains why the abbreviated examples cannot prove a minimal payload. |

**D6 evidence.** The [update and verification instructions](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L951), [bank checks](../../../../../raw/adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-12-27.md#L296) and [change review](../../../../../raw/adyen/docs/platforms/verification-overview/2026-12-27.md#L177) support the distinction. The reader also preserved the difference between the [guide’s partial example](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L633) and the [unchanged November API table](../../../../../raw/adyen/api-explorer/legalentity/latest/patch/transferInstruments/%28id%29/2026-11-03.md#L34). The coordinator confirmed the existing rule for unchanged captures when the reader asked. The reader had already identified the capture and its digest. The confirmation contained no expected answer, grade or new route. The entire interval remains in the timing.

**F4 evidence.** The [PATCH request](../../../../../raw/adyen/api-explorer/Checkout/latest/patch/paymentLinks/%28linkId%29/2026-12-27.md#L23) and [response states](../../../../../raw/adyen/api-explorer/Checkout/latest/patch/paymentLinks/%28linkId%29/2026-12-27.md#L227) establish the link behavior. The [result guide](../../../../../raw/adyen/docs/unified-commerce/pay-by-link/create-payment-links/api/2026-12-27.md#L767) supplies the additional payment evidence.

**G2 evidence.** Compare the [September field](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3d/2026-09-15.md#L81) with [December](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3d/2026-12-27.md#L81). The continuation reference spells out the [address and branch requirements](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27.md#L74) and [nested fields](../../../../../raw/adyen/api-explorer/Payment/latest/post/authorise3ds2/2026-12-27.md#L206).

## Method and limits

The [rule changes](rule-changes.diff) tell a reader to identify the evidence that confirms an outcome, including how to correlate it to a transaction, and to check conditional requirements in field descriptions, nested objects and examples at each step. The earlier requirement to include decision-changing caveats in the answer still applies. See the [tested rule](tested-rule.md) and [control rule](control-rule.md).

The [control](../2026-12-29-adyen-query-balance/report.md) is the preceding balanced run. Its outputs reproduced before the change. We retained the same [48 questions](questions.json), [six additional cases](extra-questions.json), [assignments](schedule.json), accepted December 27 snapshots and historical comparisons. The 631 source pages and 1,208 raw files matched the existing coverage ledger. No collection, ingestion, catalog changes or rescoring of prior answers took place.

Each reader received the [same instructions](reader-instructions.md) and one of the [original packets](../2026-12-29-adyen-query-balance/packets/). Readers had no target answers, previous reports or hints about the three priority questions. The coordinator checked each [first response](answers/) against the [original rubric](protocol.md). Strict credit requires a correct decision, all requested conditions in the answer and supporting citations. Offline verification checks identity, digests, line ranges, dates and arithmetic. Semantic grades are manual.

Timing covers retrieval through saved answers. The combined clock counts overlapping reader sessions once. Reader seconds sum their work. Both exclude coordinator grading and offline checks. There was one observation per configuration. Launch timing and service load can change the outcome, and the two rule changes ran together. The measurements describe groups of six, with no separate stopwatch for individual questions.

One reader (R4) reported verifying full-file hashes and using filtered views of longer captures. I checked its cited decisions and searched the surrounding documents for additional conditions. The six answers remain in the first-pass scores and timings. This result measures answer quality and does not certify a complete manual read of every line.

## Verification

From the wiki root with Python 3.12, regenerate the offline tables and verify the installed rule with

```sh
audit=tracking/ingest/adyen/audits/2026-12-29-adyen-query-completeness
out=$(mktemp -d)
python3 -B "$audit/verify.py" "$out" --live
```

After a later rule change, omit `--live` to check the archived rule instead. The verifier reuses the pinned control’s capture and citation checks. No reader calls are made. In disposable copies, it rejected an edited response, an invalid line range and a changed question order.

All 20 focused tests passed. The full suite ran 1,095 tests and produced the [same six GitHub registry failures](tests.json) as the control.
