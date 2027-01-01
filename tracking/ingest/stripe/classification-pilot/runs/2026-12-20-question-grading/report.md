# Stripe query pilot with one grading check per question

20 December 2026 · [Paired answers and grades](paired.csv) · [Criteria](../../question-grading.md) · [Comparison data](comparison.json)

**The rerun and the saved first-call run both passed 48 of 48 questions under the same criteria.** The previous 46/48 reflected two grading mistakes. Every reader prompt matched the previous run. The new batch took 182.664 seconds, 9.189 seconds longer. This run shows no speed or quality gain over that reader.

## What the grader now checks

The [original sheet](../2026-12-20-holdout/retrieval-checks.md) gave each pair of questions a single evidence hint. A grader could require all facts in that hint twice. The [revised criteria](../../question-grading.md) bind each check to the exact question, case and position. Each answer must stand on its own and preserve all material qualifications. Added claims still require evidence.

| Question | Required for a pass | Fresh time |
| --- | --- | ---: |
| Can I refund the fee in parts and exceed the balance? | [Repeated partial refunds](../../../../../../raw/stripe-api-fee-refunds-create-2026-11-07.md#L9) are allowed up to the remaining balance. Exceeding it or refunding an exhausted fee raises an error. | 22.537s |
| Where does the refund go and how do I set the amount? | The [original paying account](../../../../../../raw/stripe-api-fee-refunds-create-2026-11-07.md#L7) receives it. Specify a [positive integer in the smallest currency unit](../../../../../../raw/stripe-api-fee-refunds-create-2026-11-07.md#L41) within the remaining balance. | 26.194s |
| When do I call `handleNextAction` and what happens in another status? | In the [server-finalized flow](../../../../../../raw/stripe-js-payment-intents-handle-next-action-2026-11-07.md#L9), call it for a PaymentIntent in `requires_action`. Other statuses throw an error. | 27.609s |
| What should the form do while waiting and on error? | [Prevent resubmission and show progress](../../../../../../raw/stripe-js-payment-intents-handle-next-action-2026-11-07.md#L16). Show errors, re-enable the form, remove the indicator and provide accessible feedback. | 28.715s |

The saved first answers already covered the requested behavior. The old grader also demanded the recipient on the first refund question and form handling on the first Stripe.js question. Both belong to their respective second questions. Each of the four questions passed in the fresh run and in all three saved answer sets. In a separate negative test the grader rejected **4/4 deliberately incomplete answers** that omitted the excess-refund outcome, recipient, wrong-status error or form recovery. These [probes](method/calibration.json) and [judgments](retrieval/calibration.jsonl) are excluded from the 48 questions.

## Reusing the controls

| Run | Historical passes | Same revised criteria | Batch | Median | P95 | Calls |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| [Saved staged eight](../2026-12-20-concurrency/report.md) | 45/48 | 46/48 | 181.794s | 24.904s | 45.683s | 52 |
| [Saved pipeline](../2026-12-20-overview/report.md) | 46/48 | 48/48 | 183.303s | 25.864s | 50.154s | 54 |
| [Saved first-call overview](../2026-12-20-first-read/report.md) | 46/48 | 48/48 | 173.475s | 24.866s | 44.735s | 53 |
| Fresh, same reader | — | **48/48** | 182.664s | 25.508s | 53.008s | 53 |

All 48 fresh answers passed correctness, qualification and support checks. All **95 final citations** matched their source text and line. The breakdown was 20/20 REST, 8/8 refreshes, 8/8 overviews, 4/4 Issuing and 8/8 Stripe.js. The formal dispute answer distinguished the initial challenge from the issuer's filing and passed in one call at 27.783 seconds.

The staged control recovered both disputed grades but lost a former pass. Its Pix answer omitted the earlier [one-charge-per-cycle restriction](../../../../../../raw/stripe-pix-save-payment-details-2025.md#L870). Its [formal dispute](../../../../../../raw/stripe-disputes-2026-11-07.md#L9) answer still failed. The blinded grader labeled that answer incomplete where the original grader called it a material error. It still confuses the actors and omits the immediate financial effects. Treat this as a consequential failure regardless of label. Neither later pipeline answer set had these omissions.

## Where the time went

Compared with the saved first-call run, 23 of 48 questions finished faster. Batch time rose 5.3%, median latency rose 2.6% and P95 rose 18.5%. The same five questions needed a second call and were the five slowest in both runs.

| Query requiring a separate raw read | Saved first call | Fresh |
| --- | ---: | ---: |
| Invoice edits, Dashboard and API variants | 44.735s | 54.138s |
| Invoice edits, what the landing page establishes | 39.849s | 59.536s |
| Financial Connections eligibility | 38.474s | 45.943s |
| Dispute evidence submission | 49.362s | 46.750s |
| Elements provider without an Intent, wallet and postal behavior | 46.821s | 53.008s |
| Five questions summed, before rounding | 219.242s | 259.375s |
| Other 43 questions summed | 1,070.699s | 1,061.984s |
| All 48 summed | 1,289.941s | 1,321.358s |

The five two-call queries took 40.13 seconds longer in total, including 27.70 seconds of extra time on the second calls. The remaining 43 took 8.72 seconds less in total. Eight readers ran concurrently, so summed latency differs from batch time. Reader input totaled 1,404,430 tokens including cached input, with 9,314 output tokens. Model and cache variation can affect timings even with identical prompts.

**Next speed experiment.** For an unambiguous selector page, test including the verified raw capture on the first call when the question asks for exact variant URLs or what the landing page itself establishes. Start with the two invoice-edit questions and include unseen examples. Preserve query parameters and the distinction between link destinations and instructions actually present. Measure the extra input against avoided round trips. Keep this routing change separate from the grading fix.

## Method and verification

- Reused the [closed 24-page ingestion](../2026-12-20-overview/overviewB/closed.json), seven frozen snapshots, ten raw-only REST references and the original 48 questions. The three saved sets of answers, scores and timings remain unchanged. Only the fresh set ran through retrieval.
- Used the [same reader rules](../2026-12-20-first-read/query-rule.md), model (gpt-6.3-astra), seed and eight-slot limit. All 53 reader prompt hashes matched, with 20 direct REST reads, 27 summary reads, one combined overview read and five raw follow-ups. Readers received no grading checks. No client calls failed.
- Each question had one independent, anonymized evaluation with full dated evidence. The grader received shuffled, deduplicated candidates from four runs plus any fresh intermediate summary. It saw only the check for that question. A pass requires correctness, material qualifications, support, at least one exact citation, zero unmatched citations and no issue. The [paired file](paired.csv) keeps historical columns intact and adds separate rescored columns for saved runs. The fresh run appears as `scopeB`.
- Reader effort was low and grader effort medium. The batch timer excludes the separate 181.138 seconds for grading and 30.538 seconds for calibration. The targeted checks were designed after seeing earlier deductions. One model-graded rerun on familiar questions cannot establish general accuracy or a repeatable speed difference.
- All 29 focused tests passed. The broader 840-test suite had the same six GitHub registry failures as before. The suite supplied Git batch input via a seekable file to avoid a macOS pipe hang. No ingestion, collection, production wiki edits or publication occurred.

Run the [offline verifier](../../verify_question_grading.py) from the repository root.

~~~sh
python3 -B tracking/ingest/stripe/classification-pilot/verify_question_grading.py
~~~

[Protocol](protocol.json) · [Query metrics](query.json) · [Answers and sources](retrieval/answers.jsonl) · [All assessments](retrieval/judgments.jsonl) · [Call receipts](retrieval/model-calls.jsonl) · [Prompt checks](retrieval/prompt-checks.jsonl) · [Grading logic](method/scope_grade.py.txt)
