# Stripe queries with the verified overview in the first call

20 December 2026 · [All 48 answer comparisons](paired.csv) · [Previous pipeline](../2026-12-20-overview/report.md) · [Staged control](../2026-12-20-concurrency/report.md)

**The formal dispute question passed in one call, taking 28.30 seconds instead of 45.78 seconds.** It used the same evidence and saved 38.2% of the time on this lookup. The new run passed the same 46 of 48 questions as the previous pipeline. Both dispute answers passed, with zero material errors across the full set.

## Speed and quality

| Metric | Saved staged eight | Saved pipeline | Overview in first call |
| --- | ---: | ---: | ---: |
| Formal filing question | 26.805s | 45.781s | 28.297s |
| Calls for formal filing | 1 | 2 | 1 |
| Input tokens for formal filing | 30,374 | 54,901 | 31,842 |
| Formal filing grade | Material error | Pass | Pass |
| Full passes | 45/48 | 46/48 | 46/48 |
| Material errors | 1 | 0 | 0 |
| Incomplete answers | 2 | 2 | 2 |
| Batch with eight readers | 3m 01.794s | 3m 03.303s | 2m 53.475s |
| Median query | 24.904s | 25.864s | 24.866s |
| P95 query | 45.683s | 50.154s | 44.735s |
| Sum of query durations | 21m 30.679s | 23m 06.661s | 21m 29.941s |
| Reader calls | 52 | 54 | 53 |
| Summary followed by raw | 4 | 6 | 5 |
| Direct REST reads | 20 | 20 | 20 |
| Total input tokens | 1,352,473 | 1,413,317 | 1,401,714 |
| Total output tokens | 9,370 | 9,818 | 9,494 |

| Metric | Saved staged eight | Saved pipeline | Overview in first call |
| --- | ---: | ---: | ---: |
| REST answers | 19/20 | 19/20 | 19/20 |
| Refresh answers | 8/8 | 8/8 | 8/8 |
| Overview answers | 7/8 | 8/8 | 8/8 |
| Issuing answers | 4/4 | 4/4 | 4/4 |
| Stripe.js answers | 7/8 | 7/8 | 7/8 |
| Supported by evidence | 48 | 48 | 48 |
| Qualified answers | 45 | 46 | 46 |
| Located final citations | 96 | 96 | 97 |
| Unmatched citations | 0 | 0 | 0 |

The [previous pipeline](../2026-12-20-overview/overviewB/closed.json) is the closest comparison because its 24-page ingestion and all seven historical snapshots were reused exactly. The staged control used an earlier classification and query policy. Neither control was rerun or rescored.

## Formal financial action

**Who starts a formal card dispute and what happens to the payment and my balance?**

> As of November 7, 2026, the cardholder questions the payment with their issuer, and the issuer files the formal dispute on the card network. This immediately reverses the payment, pulling the payment funds and one or more network dispute fees from Stripe. Stripe then debits your balance for the disputed amount, which can differ from the original payment, plus any applicable dispute-received fee (waived for SEPA businesses processing card payments on Cartes Bancaires) and holds the disputed funds while the case is open.

The reader checked the same three summaries and the complete [dated overview](../../../../../../raw/stripe-disputes-2026-11-07.md#L9) in one call. Its citations include the raw evidence for responsibility and effects on lines 9 and 11, plus the saved lifecycle source on lines 61 and 76 for the balance hold and fee exception. The [prompt record](retrieval/prompt-checks.jsonl) identifies the combined call and full raw digest.

**Independent judgment.** Correctly distinguishes the cardholder’s action from the issuer’s formal filing and explains the immediate reversal, network fees and subsequent balance debit. Exact citations also support the amount variation, fee exception and hold. Evidence formats are outside the question’s scope.

The earlier staged answer took 26.805 seconds but confused the initial challenge with the formal filing. The previous pipeline corrected that error using a 23.62-second summary read followed by a 22.16-second raw read. The combined call took 28.30 seconds and saved 17.48 seconds (38.2%) relative to that sequence. Its input fell from 54,901 tokens to 31,842 (42.0%), including cached tokens. No extra evidence request was needed for this question.

## What changed across the sample

| Question | Staged eight | Previous pipeline | First call |
| --- | --- | --- | --- |
| Can I refund the same application fee in several parts, and what happens if I exceed the remaining balance? | Incomplete | Incomplete | Incomplete |
| Who starts a formal card dispute and what happens to the payment and my balance? | Material error | Pass | Pass |
| When should I call handleNextAction and what happens in another status? | Incomplete | Incomplete | Incomplete |

Every question kept its prior pass or fail status. The two completeness deductions were the application-fee partial refund question and the Stripe.js handleNextAction status question. The page-level rubric expected the original refund recipient and waiting-state or UI recovery instructions respectively. Both details were addressed in the separate second questions. The original grading criteria were preserved without reclassification.

The new batch was 9.83 seconds shorter (5.4%) than the previous pipeline. The median fell by 1.00 second and P95 by 5.42 seconds. Of 48 questions, 33 finished faster. **Only one question changed routes.** Across the other 47 the median moved from 25.79 to 24.86 seconds and summed latency fell by 79.24 seconds. Those changes indicate variation beyond the targeted optimization. The batch ran eight readers in parallel, so the 17.48 seconds saved on the formal question cannot be subtracted directly from batch time.

The same five questions still needed separate raw reads. They covered both invoice-editing questions, Financial Connections eligibility, the second disputes question on submitting evidence and the Stripe.js Elements provider without an Intent. The evidence-submission question remained on the ordinary path because it asks about submission formats. Direct REST lookup still handled all 20 API questions.

## Recommendation

Keep first-call verification for an unambiguous formal action. The strongest evidence is the removed round trip with all material distinctions preserved. Keep the other routes selective. For broader adoption, check additional unseen formal actions across providers and compare question-level timing with the same evidence and grader.

## Reproduction and limits

- The [query rule](../../../../../../rules/query-and-synthesis.md#formal-actions-and-money-movement) supplies a verified overview with the usual summaries for a formal-action question. The [selector](method/first_read.py.txt) uses the unchanged actor trigger, public heading and pinned English Stripe capture. It verifies date, canonical identity including variants, path and SHA-256. Missing or ambiguous matches stay on the standard path. The answer must include a located citation to the raw overview before the combined call can finish.
- The same [48 questions](../2026-12-20-holdout/retrieval-checks.md), seeded order, model (gpt-6.3-astra), eight-reader limit, low reader effort, medium grader effort and original rubric were retained. Each fresh reader saw one question. Independent anonymized grading used the dated evidence and original hints. Earlier grades were retained. One model-graded run on familiar questions, with one eligible case, cannot establish a repeatable speedup or broad quality equivalence.
- Measured batch time runs from dispatch through completion, excluding corpus setup and the separate 2m 38.420s grading pass. Summed individual durations are an estimate for sequential use under the measured load. Model latency and caching vary. No client calls failed in the new run. No ingestion, collection, live wiki edits or publication occurred.
- The 25 focused tests passed. The broader 840-test suite retained six pre-existing GitHub registry failures. Git batch input was supplied through a seekable file to avoid a macOS pipe hang.

Run the offline verifier from the repository root with the following command.

~~~sh
python3 -B tracking/ingest/stripe/classification-pilot/verify_first_read.py
~~~

[Reader implementation](method/questions.py.txt) · [Protocol](protocol.json) · [Frozen query rule](query-rule.md) · [Query metrics](query.json) · [Paired timing](comparison.json) · [Answers and citations](retrieval/answers.jsonl) · [Call receipts](retrieval/model-calls.jsonl)
