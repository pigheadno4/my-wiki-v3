# Stripe queries with before-and-after answers

20 December 2026 · [Query rule](../../../../../../rules/query-and-synthesis.md#before-and-after-answers) · [Previous test](../2026-12-20-completeness/report.md) · [Question-by-question comparison](paired.csv)

**The new answers passed 48/48 checks, up from 46/48.** Both previous omissions were resolved and every previously passing answer kept its pass. Typical query time changed little. The median fell by 0.37 seconds and the eight-reader batch took 1.5 seconds longer. Keep the before-and-after guidance for its coverage and test it on unseen questions before expanding the pilot.

## Speed and accuracy

The previous and new runs used the same saved wiki from [parallel ingestion](../2026-12-20-parallel/report.md). The original control used a different ingestion workflow. Only the new column required fresh answers and grading.

| Measure | Original control | Previous completeness check | Before-and-after answers |
| --- | ---: | ---: | ---: |
| Passed all checks | 45/48 | 46/48 | 48/48 |
| Preserved qualifications | 45/48 | 46/48 | 48/48 |
| Supported by exact citations | 48/48 | 48/48 | 48/48 |
| Material errors | 0 | 0 | 0 |
| Incomplete answers | 3 | 2 | 0 |
| Median query time | 21.38s | 21.05s | 20.68s |
| 95th percentile | 44.68s | 38.50s | 37.98s |
| Sum of 48 query times | 18m 37s | 17m 53s | 17m 25s |
| Full raw lookups | 5 | 23 | 23 |
| Saved ingestion plus 48 sequential queries | 49m 22s | 24m 48s | 24m 20s |

**Eight concurrent readers** finished the batch in 145.0s, compared with 143.5s previously. The sum of individual query times fell by 28.0s (2.6%) compared with the previous run and 72.2s (6.5%) compared with the original control. 31 of 48 queries finished faster than last time. Independent grading took 127.9s and is excluded from query times.

**Where the time went.** Direct API lookups took 434.0s in total previously and 399.2s this time. The other 28 queries took 639.0s and 645.7s respectively. The three prompts beginning “What changed” or “What changes” took 74.6s and 74.3s. The faster API calls accounted for the entire net reduction. There is no clear speed advantage for the questions that specifically ask about changes.

## Knowledge quality

A pass requires correct facts, the material qualifications and exact supporting citations. The last two rows overlap the five groups above them.

| Group | Questions | Control passes | Previous passes | New passes | Previous → new median |
| --- | ---: | ---: | ---: | ---: | ---: |
| Direct API topics | 20 | 18 | 20 | 20 | 22.24s → 20.07s |
| Overviews | 8 | 7 | 7 | 8 | 19.11s → 22.95s |
| Refreshes | 8 | 8 | 7 | 8 | 21.83s → 19.56s |
| Issuing | 4 | 4 | 4 | 4 | 23.89s → 23.13s |
| Stripe.js | 8 | 8 | 8 | 8 | 21.02s → 19.76s |
| All non-API questions | 28 | 27 | 26 | 28 | 20.94s → 21.05s |
| Explicit change questions | 3 | 3 | 1 | 3 | 25.89s → 24.99s |

**Two answers gained a pass. All 46 previously passing answers passed again.** The table shows both changes.

| Question | Previous | New | New reviewer finding |
| --- | --- | --- | --- |
| What changed about the network or tax inputs, and for which payment methods? | Missing | Pass | Accurately distinguishes the Visa and Mastercard eligibility changes, preserves the tax alternatives and zero-tax condition, and separates card interchange qualification from Stripe validation and Klarna/PayPal underwriting. The exact summary citations support the material claims. |
| What changes at finalization and what happens to an unpaid open invoice? | Missing | Pass | Accurately distinguishes draft deletion eligibility, finalization restrictions, collection methods, payment outcomes and the minimum-charge exception. The cited summaries support all material claims. |

### What changed in the answers

- **Payment line items** went from 25.89s to 30.05s. The new answer compared old and new merchant category exclusions and explained that losing a network discount does not necessarily mean the API rejects the line items. See lines 22–24 of the saved payment line items summary.
- **Invoice finalization** went from 25.97s to 24.99s. The answer distinguished restrictions already in place for subscription drafts from those introduced at finalization. It also covered what happens after failed or partial payment. See lines 18–20 of the saved invoicing overview.

The same summaries contained these details in both runs. The improvement was in what the answer included. Both responses used prose to express the comparison. The rubric checks meaning and evidence, so passing does not certify a particular table layout. The API group retained its 20/20 result, including the previously sensitive bank-account deletion question.

All five groups matched or exceeded their original control counts in this sample. This satisfies the question-quality portion of the pilot on these 48 prompts. The earlier serial ingestion with direct API lookup had 47/48 passes. This experiment reuses ingestion and cannot establish new ingestion savings.

## Test controls

- All 48 questions used the November 7, 2026 documentation, the original topic titles and the same seven snapshots for 24 sources. The saved ingestion took 6m 55s. No control, previous evaluation or ingestion was repeated. Live wiki pages and campaign progress were left unchanged.
- Each run used 20 direct reads of the ten raw-only API pages and 28 wiki searches. The same three searches needed a second read of raw evidence, covering two Issuing onboarding questions and one card replacement question. Summary-only passes among these 28 went from 24 to 26. Both runs made 51 reader calls. The rule adds no mandatory model call.
- All 51 new reader prompts were reconstructed offline. Substituting the previous rule reproduced the earlier input hashes for every call. [Hash comparisons](prompt-checks.jsonl) · [Recorded calls](model-calls.jsonl) · [Pinned settings](protocol.json)
- The model stayed gpt-6.3-astra with low reader effort and medium independent reviewer effort. Readers saw no previous answers or evaluation hints. Reviewers assessed only the new anonymized answers under the existing rubric. All 136 new final citations were checked against the dated evidence.
- Mean answer length went from 41.1 to 41.6 words. Input tokens including cache hits went from 1,333,830 to 1,342,653 and output tokens from 11,182 to 11,137. Per-query timings include model latency. The 95th percentile is the third-slowest query in this sample.

One repeat on familiar questions cannot establish how much of the change came from the rule. Answers, grading and service times vary. The [pilot plan](../../../../../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md) calls for an independently selected sample before live adoption.

[Metrics](summary.json) · [Answers and citations](answers.jsonl) · [Saved source summaries](cited-summaries.jsonl) · [Timing events](events.jsonl)

Run `python3 -B tracking/ingest/stripe/classification-pilot/verify_completeness.py` from the repository root to verify both query-only comparisons offline.
