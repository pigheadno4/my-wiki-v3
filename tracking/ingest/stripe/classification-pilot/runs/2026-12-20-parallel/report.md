# Stripe ingestion with four concurrent source jobs

20 December 2026 · [Website rules](../../../../../../rules/ingest.md#parallel-source-drafting-and-review) · [Stripe scope](../../../../../../rules/psp/stripe.md#four-concurrent-sources-in-the-stripe-replay) · [24 captures](../../manifest.proposed.json)

**All 24 cases closed in 6m 55s.** This took 68.6% less elapsed time than the single-source run on the same 13 drafts and 77.5% less than the original control. The ten REST references generated no drafts, model calls during ingestion or wiki edits. The new copy answered **45 of 48 questions** to the full scoring standard, compared with 47 for the serial copy using direct API lookup and 45 for the original control.

**Keep four concurrent jobs for the next pilot. The live workflow stays unchanged.** The run met the speed objective and closed every ingestion audit, but it missed the quality threshold. One answer omitted important deletion restrictions and the refresh cohort lost a pass. I would test an answer check for consequential restrictions and changes before expanding the scope. Include more shared source destinations and a fresh question sample in that test.

## Measured ingestion

| Measure | Original control | Serial raw-only | Parallel raw-only |
| --- | ---: | ---: | ---: |
| Verification, triage and triage audit | 3m 53s | 3m 53s | 2m 17s |
| Drafting and independent review | 25m 18s | 17m 20s | 4m 16s |
| Final source audit and validated close | 1m 33s | 49s | 23s |
| Total elapsed | 30m 45s | 22m 02s | 6m 55s |
| Source drafts | 23 | 13 | 13 |
| Worker retries | 10 | 7 | 3 |
| Ingestion model calls | 144 | 93 | 72 |
| Ingestion input tokens | 4,407,576 | 3,287,033 | 2,617,992 |
| Ingestion output tokens | 54,447 | 38,204 | 30,250 |
| Settled captures | 21 | 18 | 24 |
| Open audits | 3 | 6 | 0 |
| Settled captures per hour | 41.0 | 49.0 | 208.0 |

The closest comparison is serial versus parallel. Both generated nine new summaries, four refresh drafts and one directory decision, with ten raw-only references. The serial run kept six cases open. In the new isolated copy, nine summaries were added, four were refreshed and the directory contributed a navigation link. The directory's three missing variants remain collection gaps.

**Measured overlap.** Drafting and review took 4m 16s against 17m 20s in the serial run. The 13 new jobs occupied 13m 55s of summed job time, including one source retry. Their overlap accounted for 9m 40s of that work. This is a timing calculation on the new jobs. It assumes their durations would have stayed constant if run one by one. Peak concurrency was four, average occupancy was 3.27 jobs, and 13 of 14 independent reviews overlapped another draft. Every review followed its own worker. [Concurrent job times](concurrency.json) · [Events](parallelB/events.jsonl) · [Per-page timings](timings.csv)

**Other changes also mattered.** The new run checked real concept headings, attached the inventory lookup to the directory audit and labeled earlier guidance on refreshed pages. It needed two triage retries and one source retry. In addition to the individual reviews, the final audit sampled seven triage decisions and seven source candidates. All passed, so no extra sampling was triggered. The serial run expanded to 14 and 13 respectively. Faster completion also reflects those differences and model service variability. Input tokens include cached tokens. The CLI did not report a monetary cost.

## Knowledge quality

Each question required a correct answer, relevant qualifications and exact supporting evidence. A fresh independent reader scored each response against the dated documentation. The comparison retains the earlier grades.

| Group | Questions | Control passes | Serial passes | Parallel passes |
| --- | ---: | ---: | ---: | ---: |
| REST | 20 | 18 | 20 | 19 |
| Overviews | 8 | 7 | 7 | 7 |
| Issuing | 4 | 4 | 4 | 4 |
| Stripe.js | 8 | 8 | 8 | 8 |
| Refreshes | 8 | 8 | 8 | 7 |
| All | 48 | 45 | 47 | 45 |

| Measure across 48 questions | Original control | Serial with direct API lookup | Parallel with direct API lookup |
| --- | ---: | ---: | ---: |
| Correct | 45 | 47 | 45 |
| Preserved qualifications | 45 | 47 | 45 |
| Supported by evidence | 48 | 48 | 48 |
| Material errors | 0 | 0 | 1 |
| Used a full raw read | 5 | 30 | 22 |
| Median query latency | 21.4s | 22.3s | 21.3s |
| 95th percentile | 44.7s | 43.7s | 28.3s |
| Sum of 48 query times | 18m 37s | 20m 36s | 17m 39s |
| Ingestion plus 48 sequential queries | 49m 22s | 42m 38s | 24m 34s |

The last line models a reader asking the same 48 questions one at a time. It sums ingestion wall time and individual query latencies. The actual new batch took 2m 22s with eight slots. Independent grading took 2m 06s and is excluded from the workload. The combined measure fell by 42.4% versus serial and 50.2% versus the original control.

**Where the three answers fell short.** Against serial, the new run gained the snapshot-event question and lost the three questions below. Against the original control, it gained two questions and lost two. All 124 final citation locations matched. The evidence check means the statements made were supported. It does not guarantee that each answer included every required condition.

I checked the evidence supplied to each reader. The refreshed line-item page explicitly included the revised merchant-category exclusions. The invoice summary included the limits on deleting subscription drafts and the transition to paid. Both readers had these summaries. The bank-account answer had the complete deletion reference. In each case the other question on that page passed. The independent evaluator classified the deletion omission as material and the other two as incomplete. The scoring standard sometimes expected an answer to include conditions also covered by the paired question. I retained the recorded grades.

**The direct lookup result is sensitive to response variation.** All 20 direct API reader prompts matched the saved direct-run hashes byte for byte, including the evidence. The same deletion question passed in the earlier direct run. Its result can vary independently of source concurrency because no API draft or summary was involved. This replay cannot establish a causal effect of parallelism on answer quality.

- **What changed about the network or tax inputs, and for which payment methods?** The cited claims accurately describe the main card and tax changes, but the answer omits the distinction between Stripe validation and network qualification. It also leaves the MCC revisions unspecified, including the new Visa GSA T&E exclusions.
- **Which connected accounts can delete a destination bank account?** Correctly identifies eligible connected accounts and the replacement precondition, but omits both explicit deletion restrictions. The cited lines support the claims made.
- **What changes at finalization and what happens to an unpaid open invoice?** Accurately describes finalization and unpaid outcomes, with supporting citations, but omits that subscription drafts already cannot be deleted and does not explicitly state that successful payment changes the status to paid.

[All 48 paired results](paired.csv) · [New answers and review notes](answer-review.csv) · [Exact citations](retrieval/answers.jsonl) · [Ingestion and query comparison](comparison.json)

## Controls and limitations

- One new run used the [pinned November captures](../../manifest.proposed.json) and the same seven historical wiki snapshots. The [original control](../2026-12-20-01/1A/closed.json) and [single-source run](../2026-12-20-raw-only/report.md) were reused. To match current routing the serial quality column combines the 28 original non-API questions with the [20 saved direct lookups](../2026-12-20-direct-api/report.md). The earlier summary-first raw-only run scored 46/48. All 48 parallel results are fresh. There were no new control calls.
- Model settings remained gpt-6.3-astra with low worker effort, medium independent review and at most eight active model sessions. The clock covers verification through isolated close. No collection, live wiki updates, campaign advancement or publication occurred.
- The 13 draft paths were distinct. The test exercised shared concept pages, including four contributions to Stripe Elements and two to Issuing. All 13 approved source bodies matched the written copies. Each new reciprocal link appeared once in the intended section. The same-source conflict path was exercised by synthetic tests only. [Link checks](parallelB/link-verification.json) · [Source approval evidence](parallelB/handoffs.jsonl) · [Raw index audit](parallelB/index-audit.json)
- The readers received the same public topic titles and dated questions. The 20 direct API questions used one full verified raw document. Other questions went through the catalog and up to three source summaries with a full raw fallback for missing evidence. The older control's grader saw shuffled candidates. The new grader saw only the new anonymized responses. Topic-guided retrieval on one set of 24 sources cannot predict accuracy on an unseen provider or guarantee the same improvement under a different service load.

Run `python3 -B tracking/ingest/stripe/classification-pilot/verify_parallel.py` from the repository root to check the saved inputs, reservations, approvals, matched questions and citation locations. The verifier uses the recorded semantic judgments.
