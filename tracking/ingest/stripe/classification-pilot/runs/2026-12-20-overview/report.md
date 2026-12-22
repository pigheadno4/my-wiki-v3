# Stripe overview coverage and formal dispute answers

20 December 2026 · [Saved staged eight](../2026-12-20-concurrency/report.md) · [All 48 answer pairs](paired.csv) · [Per-page timings](timings.csv)

**The revised eight-slot pipeline closed all 24 pages in 6m 21s, saving 27.57 seconds (6.75%) and raising the strict score from 45/48 to 46/48.** The formal dispute answer was the only change in pass status. Both disputes questions passed. The pipeline required ten more ingestion calls. Median query time rose by 0.96 seconds and the concurrent batch took 1.51 seconds longer.

| Measure | Staged eight | Revised pipeline | Change |
| --- | ---: | ---: | ---: |
| Ingestion | 6m 48.69s | 6m 21.12s | −27.57s (-6.75%) |
| Pages resolved | 24/24 | 24/24 | — |
| Full passes | 45/48 | 46/48 | +1 |
| Material errors | 1 | 0 | -1 |
| Incomplete | 2 | 2 | — |
| Median query | 24.90s | 25.86s | +0.96s (+3.85%) |
| P95 query | 45.68s | 50.15s | +4.47s (+9.79%) |
| 48 questions with eight readers | 3m 01.79s | 3m 03.30s | +1.51s (+0.83%) |
| Ingestion plus one query batch | 9m 50.48s | 9m 24.42s | −26.06s (-4.41%) |
| Sum of individual query times | 21m 30.68s | 23m 06.66s | +95.98s (+7.44%) |
| Ingestion plus sequential estimate | 28m 19.37s | 29m 27.78s | +68.41s (+4.03%) |

An elapsed-time reduction appears as a negative change. Ingestion runs from initial verification through validated close. Batch time covers all 48 answers, including retries, with eight readers. Combined time adds the two measured durations. Summed individual latencies are an estimate for sequential use under these load conditions. Snapshot preparation and separate grading are excluded. Grading the new answers took 2m 47.24s.

## Was the dispute issue resolved?

| Question | Staged eight | Revised pipeline |
| --- | --- | --- |
| Can I refund the same application fee in several parts, and what happens if I exceed the remaining balance? | Incomplete | Incomplete |
| Who starts a formal card dispute and what happens to the payment and my balance? | Material error | Pass |
| When should I call handleNextAction and what happens in another status? | Incomplete | Incomplete |

**Both dispute answers passed.** The same lifecycle source ranked first for the formal filing question in both copies. Its revised summary separated the initial challenge from the formal filing and explained the sequence of debits. The grader passed both the summary response and the final raw-verified response. The reader itself requested raw verification, so the automatic check did not add a third call.

The evidence-submission question retrieved the same three other summaries in both runs. The updated source was absent from those three hits. The first pass could not find the overview in those summaries and requested raw evidence. The full dated overview resolved the gap. The final response passed. This remains a place to improve retrieval efficiency.

The application-fee refund and Stripe.js handleNextAction deductions persisted. The unchanged page-level criteria expected refund recipient and amount units, and pending UI and recovery guidance, respectively. Both runs answered the narrower first questions and supplied these extra details for their corresponding second questions. No score was adjusted.

### Who starts a formal card dispute and what happens to the payment and my balance?

**New answer** (pass)

> The cardholder questions the payment with their card issuer, which creates a formal dispute on the card network. This immediately reverses the payment, pulling the payment amount and one or more network dispute fees from Stripe. Stripe then debits your balance for the payment amount and dispute fee.

[Line 9](../../../../../../raw/stripe-disputes-2026-11-07.md#L9) · [Line 11](../../../../../../raw/stripe-disputes-2026-11-07.md#L11)

**Grader finding.** The direct citations establish who initiates and formally files the dispute, the immediate reversal, the network fees charged to Stripe and the subsequent debit to your balance.

**Staged eight.** The citations support the stated balance debit and outcomes, but the answer conflates the cardholder’s initiation with the issuer’s formal network filing. It omits the immediate payment reversal, network fees charged to Stripe, and Dashboard text and image evidence.

First pass 23.62s · full raw read 22.16s.

### Where does the overview direct me to submit supporting material and in what forms?

**New answer** (pass)

> Stripe directs you to the Dashboard to submit text and images appropriate to the dispute reason and your counterargument. The overview also lists the Disputes API for submitting evidence.

[Line 13](../../../../../../raw/stripe-disputes-2026-11-07.md#L13) · [Line 23](../../../../../../raw/stripe-disputes-2026-11-07.md#L23)

**Grader finding.** Correctly identifies the Dashboard, text and images tailored to the dispute reason and counterargument, and the separately listed API submission option. Both citations directly support the answer.

**Staged eight.** Directly identifies the Dashboard, both evidence formats and their relevance to the dispute and counterargument.

First pass 25.14s · full raw read 27.60s.

## Ingestion speed and workload

| Measure | Staged eight | Revised pipeline | Change |
| --- | ---: | ---: | ---: |
| Raw-only API references | 10 | 10 | — |
| Source drafts accepted | 12 | 13 | +1 |
| Worker retries | 4 | 8 | +4 |
| Peak source calls | 8 | 8 | — |
| Peak calls over all roles | 8 | 8 | — |
| Ingestion calls | 71 | 81 | +10 |
| Classification through audit | 171.94s | 228.25s | +56.31s (+32.75%) |
| Work after that until final audit | 198.55s | 127.88s | −70.67s (-35.59%) |
| Final source audit | 36.78s | 23.67s | −13.10s (-35.63%) |
| Coordinator close | 1.42s | 1.31s | −0.10s (-7.27%) |
| Ingestion input tokens | 2,031,066 | 2,316,222 | +285,156 |
| Ingestion output tokens | 26,978 | 33,179 | +6,201 |

**Where the time went.** The pipeline started its first draft after 115.8 seconds, before the last classification had finished. Seven drafts started before all routing decisions were in and eleven before the classification audit ended. Active classification and source calls overlapped for 112.5 seconds. Eight source calls ran concurrently at peak. No provisional draft was discarded. The coordinator took 1.3 seconds after the last audit to close the copy.

The revised run spent 56.3 seconds longer reaching the classification audit boundary, including concurrent drafting. From that boundary to the final audit it took 127.9 seconds against 198.6 seconds for staged eight. The final audit also finished 13.1 seconds sooner. These are consecutive time intervals. Adding the full draft window to classification time would count some work twice.

**Work on the disputes overview.** The disputes task took 66.2 seconds for classification and review plus 54.0 seconds for drafting and review, up from 60.6 seconds for classification and review alone. Both decisions in the revised run passed on the first try. Approval came 181 seconds into the pipeline, well before the last source finished. The same 12 other destinations were drafted. Prior dated content was preserved.

Each run included one rejected client call and an independent retry. Staged eight lost a 54.8-second Pix draft attempt. The pipeline lost a 35.7-second Stripe.js confirmation classification attempt. All elapsed times include retries, which overlap with other calls. The [previous pipeline](../2026-12-20-concurrency/report.md) finished 18.6 seconds sooner than this one but left Disputes open. That earlier observation is context only.

## Query quality and time

| Measure | Staged eight | Revised pipeline | Change |
| --- | ---: | ---: | ---: |
| REST passes | 19/20 | 19/20 | — |
| Refresh passes | 8/8 | 8/8 | — |
| Overview passes | 7/8 | 8/8 | +1 |
| Issuing passes | 4/4 | 4/4 | — |
| Stripe.js passes | 7/8 | 7/8 | — |
| Preserved qualifications | 45 | 46 | +1 |
| Answers with supported claims | 48 | 48 | — |
| Matched final citations | 96 | 96 | — |
| Unmatched citations | 0 | 0 | — |
| Direct REST reads | 20 | 20 | — |
| Standard searches that used raw | 4 | 6 | +2 |
| First-pass summary passes | 22/28 | 22/28 | — |
| API median | 25.10s | 25.86s | +0.76s (+3.04%) |
| Other questions median | 24.25s | 25.83s | +1.58s (+6.52%) |
| Formal dispute question | 26.80s | 45.78s | +18.98s (+70.79%) |
| Evidence submission question | 45.68s | 52.74s | +7.06s (+15.45%) |
| Reader calls | 52 | 54 | +2 |
| Query input tokens | 1,352,473 | 1,413,317 | +60,844 |
| Query output tokens | 9,370 | 9,818 | +448 |

The revised copy gained one pass and lost none compared with staged eight. It answered 20 of the 48 questions faster. On the 46 questions outside the dispute overview, scores were 44/46 and 44/46, with median times of 24.82s and 25.73s respectively. The [paired measurements](comparison.json) also separate changed retrieval routes. Input token counts include cached tokens.

The revised pipeline used six raw follow-ups after a summary, compared with four for staged eight. The added reads were the formal filing question and the Financial Connections question about business location versus bank-account country. Only the first triggered the new automatic check. For the second, the reader requested evidence of the business location. All 20 direct API lookups remained single-pass. The dated API evidence stayed identical, while the shared query instructions changed.

The two dispute questions together took 26.0 seconds longer when measured individually. With eight readers, the entire 48-question batch took only 1.5 seconds longer. Ingestion plus the concurrent batch saved 26.1 seconds (4.4%). Summing the individual queries instead adds 96.0 seconds of reader time. With ingestion included, that sequential estimate is 68.4 seconds longer. The batch comparison is relevant to parallel use. The sequential estimate is more relevant to a reader asking one question at a time.

## Recommendation

Keep the overview coverage check and the formal-action verification in the pilot. The new summary already separated the actors and the grader passed it. The raw read then verified those facts, at a cost of 22.16 seconds on the first dispute question. A useful next test is to supply the verified full overview in the first reader call when the question clearly asks about formal responsibility and the dated page is unambiguous. Keep the conventional fallback for unclear requests and compare against these same evidence checks.

For recurring collections, the result supports spending drafting time on a landing page when a verified gap changes the reader's understanding. It offers no reason to draft every overview or any of the ten raw-only REST references. Recheck the speed and quality on fresh cases before a broader rollout.

## Experiment design and limitations

### What changed

The previous pipeline left Disputes open after two attempts chose a concept mentioned inside a link but absent from the frozen concept list. Another attempt called it redundant based on excerpts and failed review. Staged eight accepted the same overview as navigation. Its reader treated the cardholder's challenge as the formal network filing.

The revised classification supplies the **closest historical source in full** for an overview coverage check and lists the available destinations explicitly. It requires exact support and independent review for claims of equivalent coverage. It also checks top-level pages whose URL omits “overview”. This applied to Disputes and Financial Connections. See the [coverage records](coverage.json) and [reviewed handoffs](overviewB/handoffs.jsonl).

The revised query rule separates the initial request, formal action, immediate effect, and subsequent transfers or fees. Readers can request raw evidence for any missing distinction. On standard searches for who carries out a formal financial action, the coordinator also requires verification against the full dated raw regardless of the first reader's confidence. The trigger uses the question text, with no page ID, question ID or embedded answer. It fired once on this set. Direct REST lookups still check the complete dated page in a single pass.

### What stayed fixed

- The [24 captures](../2026-12-20-holdout/manifest.json), [48 questions and grading hints](../2026-12-20-holdout/retrieval-checks.md), seven historical snapshots, eight reader slots, question order, and original grader rubric stayed fixed. The hints go only to grading. All answers in the new copy were produced afresh. The [saved results](../2026-12-20-concurrency/report.md) were verified and reused. The new readers and grader received no staged answers.
- The same gpt-6.3-astra model used low effort for workers and readers and medium for independent reviews, audits and scoring. The eight-slot pipeline shared capacity across roles. Only the coordinator wrote to disposable copies after review. All ten REST references received zero ingestion calls. The invoice-editing directory still has two missing collection variants. Its navigation checks cover the links only.
- Both configurations passed seven classification and seven source audits under the same sampling rule. The extra eligible draft moved the ordinary source sample from Stripe.js handleNextAction to Issuing ATM usage. Standard, largest and four refresh checks were unchanged. The disputes source had independent full review. It was outside the final sampled seven.
- The runs used the same November 7, 2026 evidence. These are replay results for documentation retrieval. No live collection, wiki promotion, GitHub work or campaign advancement occurred.

This is one run per configuration. Both the rules and scheduling differed. The questions were known from the earlier pilot. The result measures a targeted repair on that sample. It does not establish generalization or a causal speedup. Independent model judgments can vary, even with the same rubric.

## Reproduce the checks

All 19 focused pilot tests passed. The 840-test repository suite showed the same six GitHub registry failures as the previous run. The test runner supplied identical Git batch input through a seekable file to avoid a macOS pipe hang.

The offline verifier checks the frozen inputs and baseline, reservations, audits, reviews, raw-only exclusions, prompt records, citation lines, paired grades and timing. It does not call a model or rerun the benchmark. Run it from the repository root.

~~~sh
python3 -B tracking/ingest/stripe/classification-pilot/verify_overview.py
~~~

[Classification rules](../../../../../../rules/psp/stripe.md#overview-coverage-check) · [Query rules](../../../../../../rules/query-and-synthesis.md#formal-actions-and-money-movement) · [Protocol](protocol.json) · [Scheduling](schedule.json) · [Ingestion](ingestion.json) · [Query metrics](query.json) · [New answers with citations](retrieval/answers.jsonl) · [Prompt checks](retrieval/prompt-checks.jsonl)
