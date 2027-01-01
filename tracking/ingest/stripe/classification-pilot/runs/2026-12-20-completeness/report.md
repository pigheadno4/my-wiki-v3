# Stripe query completeness on the same 48 questions

20 December 2026 · [Revised rule](../../../../../../rules/query-and-synthesis.md#answer-completeness) · [Previous results on this copy](../2026-12-20-parallel/report.md) · [48 paired answers](paired.csv)

**Keep the single-pass completeness check.** The pass count increased from 45 to 46 out of 48 (93.8% to 95.8%) and the one material error cleared. All 20 direct API answers passed. Query speed was broadly flat for the batch, while the 95th percentile increased. This run provides no evidence of a general speedup.

## Query results

The before and after columns use the **same saved parallel-ingestion copy**. The original control used a different ingestion workflow and is included for context. Only the last column involved fresh lookups.

| Measure | Original control | Before | With completeness check |
| --- | ---: | ---: | ---: |
| Passed all checks | 45/48 | 45/48 | 46/48 |
| Preserved required qualifications | 45/48 | 45/48 | 46/48 |
| Supported by exact citations | 48/48 | 48/48 | 48/48 |
| Material errors | 0 | 1 | 0 |
| Missing details | 3 | 2 | 2 |
| Median query | 21.38s | 21.26s | 21.05s |
| 95th percentile | 44.68s | 28.29s | 38.50s |
| Sum of 48 query latencies | 18m 37s | 17m 39s | 17m 53s |
| Full raw lookups, including direct API reads | 5 | 22 | 23 |
| Saved ingestion plus sequential query times | 49m 22s | 24m 34s | 24m 48s |

**Observed batch time** went from 142.5s to 143.5s using eight slots. The sum of latencies models one reader asking all 48 questions sequentially. Neither measure includes independent grading, which took 143.1s on the new responses. Both before and after use the same 6m 55s ingestion measurement.

**Reader workload.** There were 51 answering calls compared with 50 before. The check ran in the answer pass. The same 20 API questions went directly to complete dated raw evidence. Among the other 28, raw fallbacks went from 2 to 3. Input tokens including cached tokens went from 1,290,523 to 1,333,830 and output tokens from 9,869 to 11,182. Average answer length changed from 37.8 to 41.1 words.

**Slowest queries.** The additional fallback was a replacement-card question. The reader checked a potential exception in the full guide. The two Issuing onboarding questions already needed raw. With just 48 observations, the nearest-rank 95th percentile is the third-slowest lookup. That position now contains a two-call answer. 22 of 48 questions finished faster than before.

Compared with the original control, the revised workflow took 44.2 seconds less across the 48 sequential queries (4.0%). Compared with the previous run on the same ingestion, the total rose by 14.4 seconds (1.4%).

## Knowledge quality

A pass requires correct claims, applicable qualifications and exact supporting evidence. A citation can verify what the answer says while the answer still leaves out an important condition. All 141 new final citation locations were checked against the evidence.

| Group | Questions | Original passes | Before passes | New passes | Median before → new |
| --- | ---: | ---: | ---: | ---: | ---: |
| REST | 20 | 18 | 19 | 20 | 21.33s → 22.24s |
| Overviews | 8 | 7 | 7 | 7 | 20.03s → 19.11s |
| Issuing | 4 | 4 | 4 | 4 | 22.61s → 23.89s |
| Stripe.js | 8 | 8 | 8 | 8 | 21.48s → 21.02s |
| Refreshes | 8 | 8 | 7 | 7 | 18.74s → 21.83s |
| All non-API groups combined | 28 | 27 | 26 | 26 | 20.94s → 20.94s |

**The [pilot's quality threshold](../../../../../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md) remains unmet.** Each group must at least match the original control. Refreshed pages still scored 7/8 against 8/8. Keep the live ingestion workflow unchanged pending a separate sample. The bank-account question had also passed in the earlier serial run with direct lookup, so the improvement on this repeat could reflect answer variation.

Of the 28 non-API questions, 24 passed on summaries alone and 26 passed after raw fallback in both runs. Both onboarding questions needed the raw page to pass. The extra replacement-card lookup verified an uncertainty that the summary answer had already identified correctly. It added time without changing that grade.

One answer gained a pass and no answer lost a pass. The table shows every question that failed in either run on the same copy.

| Question | Before | New | New evaluator finding |
| --- | --- | --- | --- |
| What changed about the network or tax inputs, and for which payment methods? | Missing | Missing | Accurately covers the Visa sunset, card types, Mastercard tax range, tax alternatives and payment-method distinction. Omits the revised MCC exclusions, including Visa GSA T&E restrictions, and the distinction between API acceptance and network qualification. |
| Which connected accounts can delete a destination bank account? | Material | Pass | Accurately identifies eligible accounts, preserves both alternative deletion restrictions and the same-currency replacement precondition, and cites exact supporting lines for each. |
| What changes at finalization and what happens to an unpaid open invoice? | Missing | Missing | Accurately explains finalization and payment outcomes, including the minimum-charge exception, but omits the requested draft-type distinction. Subscription drafts already cannot be deleted before finalization. |

### What the two misses have in common

The reader already had both missing details in its first result. Check the saved [summary text](cited-summaries.jsonl) by matching the digest in [each answer](answers.jsonl). Line numbers refer to the saved source pages.

- **Payment line items**, lines 23–24. The answer mentioned exceptions in general. It omitted changes to merchant category code exclusions and the fact that network rules can disqualify a payment from savings even if the API accepts its line items.
- **Invoicing overview**, lines 18–19. The answer correctly described limits after finalization. It left out the earlier boundary between deletable non-subscription drafts and subscription drafts, which already cannot be deleted.

For the next test, use unseen change and lifecycle questions. Ask the reader to put the affected groups and their before and after conditions side by side when a short sentence hides a distinction. Both misses concern information already present in the summary, so keep extra raw reads conditional on a real evidence gap.

## What changed and what stayed fixed

The new rule checks each part of the question against adjacent conditions, tables, warnings and exceptions. It covers actor and eligibility, alternative outcomes and state transitions, and concrete changes across dates or variants. Readers can expand a short answer when necessary and use the existing full-raw fallback for evidence gaps.

All 48 questions had the same topic, wording, first retrieval route and initial evidence selection. The raw-only index and seven historical snapshots were verified against the previous closure. The new readers saw the revised rule and no earlier answers or scoring hints. The retrieval and evaluation code, November 7, 2026 evidence boundary, gpt-6.3-astra model, low reader effort, medium reviewer effort and eight-slot limit matched the previous run. No ingestion or control call was repeated. Independent readers scored the 48 new responses with the same rubric. Variation in answers, grading and service time remains possible on a single run. The rules were refined after seeing this set, so an unseen sample is needed to check generalization.

The saved serial workflow with direct API lookup scored 47/48 and had a 22.25s median. It used a different set of approved wiki updates. Use the parallel before and after results to assess the new query rule.

[Detailed metrics](summary.json) · [New answers and citations](answers.jsonl) · [Cited summary versions](cited-summaries.jsonl) · [Settings and hashes](protocol.json) · [Model calls](model-calls.jsonl)

Recheck the records offline from the repository root with `python3 -B tracking/ingest/stripe/classification-pilot/verify_completeness.py`. Verification checks the stored judgments, pairings, elapsed times and citations.
