# Adyen C71–C77 audit after corrections

**December 29, 2026** · [Original audit](../2026-12-29-c71-c77/report.md) · [Paired results](comparison.json) · [All 48 first answers](answer-review.csv) · [Six new tests](extra-answer-review.csv) · [631-page coverage](coverage.csv)

Strict passes rose from **45 to 47 of 48**. Both CashOut tests and all four partial-capture tests passed separately. The most important improvement was removing an unsupported allocation of refund losses. The remaining miss was a qualification that appeared only in the reader’s notes.

## Same questions, new readers

The [question file](questions.json) matches the control byte for byte. Eight independent readers each answered the same six questions as one previous group. They received just the questions and the [reading instructions](reader-instructions.md). The coordinator scored first answers using the [existing rubric](protocol.md). No answer was retried for credit. Results measure this deliberately difficult sample. Each question has one new reader.

| Measure | Original | Repeat |
| --- | ---: | ---: |
| Strict passes | 45/48 (93.75%) | 47/48 (97.92%) |
| Accurate | 47/48 | 48/48 |
| Complete | 46/48 | 47/48 |
| Grounded | 47/48 | 48/48 |
| Single guide | 16/17 | 16/17 |
| Single API operation | 5/6 | 6/6 |
| Change | 7/7 | 7/7 |
| Multiple sources | 17/18 | 18/18 |
| Elapsed time across eight groups | 445 s | 430 s |
| Median six-question group | 279.5 s | 251 s |
| Slowest group | 409 s | 430 s |
| Summed reader time | 2,398 s | 2,132 s |
| Spread of start times | 58 s | 60 s |

The [repeat](benchmark.json) finished 15 seconds sooner (3.4%). Median group time fell 10.2% and summed work fell 11.1%. Four groups sped up and four slowed down. G and H saved 110 and 179 seconds. D took 21 seconds longer and determined the final elapsed time. One run per configuration, different readers and overlapping service load limit causal conclusions. The times include finding, checking and writing answers, excluding grading and report preparation. No individual-question latency was measured.

All [168 citations](citations.csv) passed path, identity, hash and line-range checks across 141 dated files. Readers cited 64 of 66 expected question-to-owner pairs. D1 used the specific refund guide 1992 and E6 the two channel guides 1925 and 1991 in place of general guide 1988. Both alternatives addressed the decisions.

### What changed in the answers

- **E3 passed.** The answer distinguishes the QR-wallet rule from terminal settings and correctly describes who is addressed in the [risk table](../../../../../raw/adyen/docs/point-of-sale/basic-tapi-integration/refund-payment/2026-12-27.md#L42), [direct warning](../../../../../raw/adyen/docs/point-of-sale/basic-tapi-integration/refund-payment/unreferenced/2026-12-27.md#L23) and settings references.
- **F2 passed.** The browser prerequisites and the absence of separate top-level properties are both in the answer. See [the session request schema](../../../../../raw/adyen/api-explorer/Checkout/latest/post/sessions/2026-12-27.md#L78).
- **D6 still missed completeness.** The answer identifies the instrument, permissions, irreversible deletion, response checks and concrete examples of failed verification. Only the notes explain the limit on interpreting those examples. The [first answer and assessment](answer-review.csv) retain that distinction.

**Corrected D6 wording for reuse, excluded from scoring**

Use the existing `transferInstrumentId` in LEM PATCH `/transferInstruments/{id}`. The web service user requires both Manage LegalEntities via API and Balance Platform BCL Legal Entity role. Supply only the fields being changed. The [instrument guide](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L633) calls for checking `problems` [even after a successful response](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L951). Invalid account or routing numbers and mismatches with bank documents can disrupt verification. **The [bank check errors](../../../../../raw/adyen/docs/platforms/kyc-verification-codes/sub-errors/2026-12-27.md#L296) are examples. The captures do not specify which individual edits automatically revoke verification.** [Deletion is irreversible](../../../../../raw/adyen/docs/platforms/manage-transfer-instruments/2026-12-27.md#L1131). Future payouts using the deleted ID fail. Set up a replacement and update the references.

### Separate regression tests

A ninth independent reader answered [J1–J6](extra-questions.json) in [184 seconds](extra-benchmark.json), overlapping the end of the main test. All [16 citations](extra-citations.csv) validated. No baseline time exists for these prompts.

| Cases | Decision checked | Passed |
| --- | --- | ---: |
| J1–J2 | Both directions of the Marketplace CashOut minimum disagreement, including EUR 0.50 and enforcement uncertainty | 2/2 |
| J3–J4 | Clearpay API-only and Android Drop-in, manual capture, setup, invoices and the initial-capture exception | 2/2 |
| J5 | Afterpay and Cash App Afterpay, checking both API-only guides | 1/1 |
| J6 | Existing PayBright control and the limits of a proposed third capture | 1/1 |

## Three rule changes

1. [Ingestion and review](../../../../../rules/psp/adyen-ingest.md#decision-changing-exceptions) now check reader-directed prose, risk tables, captions, linked validation errors, same-channel exceptions and the exact lifecycle step. Matching text raises a question for review.
2. [Answer completeness](../../../../../rules/query-and-synthesis.md#answer-completeness) requires a standalone answer that states decisive uncertainties and distinguishes flow prerequisites from fields of an operation.
3. [Adyen discovery](../../../../../rules/query-and-synthesis.md#adyen-catalog-search) now indexes titles once per batch, favors named product, channel and operation variants and can search current source text. Exact API lookup and the related raw evidence check remain available.

## Coverage and consistency

[All 631 selected pages](coverage.json) retain unique owners. We verified 631 December and 577 earlier captures, all 3,152 quote locations and the original 1,262 control answers. All 577 older chapters remain intact. The [698-file structural check](validator-scoped.txt) includes four linked guides outside the selection and found zero errors. The 3,260 catalog and company entries reconcile. No campaign approvals or raw evidence changed.

- [The repair records](repairs/) cover 23 selected and four related guides with [independent evidence reviews](reviews/). Eleven answer pairs have reviewed updates kept separately from controls. The first review of 2169 caught the old caption, and the revised version passed. Thirty other pages received only navigation changes. One factual repair also restored a link. All [1,304 placements](routes.csv) are reciprocal and visible in current sections, up from 1,269.
- The [decision checks](decision-checks.csv) flagged 16 affected original chapters and zero of their corrected versions. This covers the two POS refund guides, two CashOut overviews, split precedence and eleven partial-capture summaries. All [12 applicable current chapters](partial-captures.csv), including the unchanged PayBright control, now specify the initial capture.
- The [linked comparison](linked-evidence.json) exposed an additional Platforms conflict. Both [Marketplace](repairs/464.json) and [Platforms](repairs/1878.json) overviews list 0.01. Each request guide says 1 for EUR, USD, GBP and AUD. Both routes preserve the discrepancy. The two Platforms edits were held until the timed reads finished. They left all recorded title and question ranks [unchanged](comparison.json). J1 and J2 cover Marketplace. The Platforms pair received independent source reviews and a deterministic recheck.
- [Screening notes](screening.md) distinguish the remaining advisories from confirmed errors. This is corpus-wide validation and screening with detailed review of flagged material and benchmark evidence. It does not guarantee every sentence in all 631 guides.

## Retrieval costs and tradeoffs

The original diagnostics used the slug and caption, then added the wiki title. The live search ranks titles for the 631 probes and uses current prose for the longer questions. All three modes searched 3,260 entries with no expected owner supplied. Measurements below are warm local files, one run per mode.

| Measure | [Original catalog](../2026-12-29-c71-c77/retrieval.json) | [Original plus title](../2026-12-29-c71-c77/title-retrieval.json) | [Updated search](live-retrieval.json) |
| --- | ---: | ---: | ---: |
| Intended page first | 294/631 | 355/631 | 374/631 |
| Intended page in top 5 | 490/631 | 540/631 | 544/631 |
| Intended page in top 10 | 541/631 | 574/631 | 573/631 |
| At least one target in top 5 | 36/48 | 38/48 | 47/48 |
| All targets in top 5 | 27/48 | 29/48 | 38/48 |
| All targets in top 10 | 36/48 | 36/48 | 45/48 |
| Title search median / p95 | 0.232 / 1.093 ms | 0.240 / 1.088 ms | 0.198 / 0.857 ms |
| Whole question median / p95 | 0.545 / 1.343 ms | 0.512 / 1.319 ms | 4.135 / 6.553 ms |
| Index build for title probes | 48 ms | 213 ms | 439 ms |

The current prose index costs 1.88 seconds to build once per group. Its richer lookups are slower locally. All targets entered the top five for 11 additional questions with no losses on this measure. The title probes gained 56 and lost two versus the original catalog. The two losses were “Adyen Giving” and “Approve or cancel transfers”. There are 101 ambiguous title probes. Keep the direct route for precise requests and search each side of a comparison separately. D1, E6 and G3 still miss at least one intended page in the [first ten](live-question-search.csv).

**Next focus** — Check examples versus exhaustive field rules before sending an answer. For speed, measure retrieval and verification separately within the slowest group. A single wall-time observation cannot show which stage caused the delay.

[Verification and reproduction](screening.md#verification) · [Original first answers](../2026-12-29-c71-c77/answer-review.csv) · [New first answers](answers/)
