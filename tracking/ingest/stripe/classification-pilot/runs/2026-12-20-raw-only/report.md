# Stripe ingestion with ten raw-only references

20 December 2026 · [Frozen plan](../../../../../../docs/superpowers/plans/2026-12-20-stripe-classification-pilot.md) · [Scope](../../manifest.proposed.json) · [Saved control](../2026-12-20-01/1A/closed.json) · [Revised rules](../../../../../../rules/psp/stripe.md#historical-classification-pilot)

**The same 24 captures took 22m 02s to process, 28.3% less time than the saved control.** The ten REST references remained searchable without a single ingestion model call, draft or wiki edit. The revised copy settled 18 cases. The control settled 21. Only settled changes were visible during retrieval.

**Keep the REST shortcut in the pilot. Test direct API lookup before rolling it out.** With full raw access the revision answered 46 of 48 questions to the scoring standard, compared with 45 for the control. Summaries alone covered only 20 questions, down from 40. The 48 questions added 8m 51s of query latency. That used up the 8m 43s ingestion saving.

### What I would change next

1. For an exact endpoint question, resolve the family, operation, version and variant in the raw index and verify the digest. If there is one unambiguous match, send the question and the whole dated raw to a single reader. Keep summary-first search for broader questions. The 20 REST lookups spent **6m 52s** on the initial summary pass and **7m 01s** on raw verification. Seventeen of the initial answers requested the raw. The raw stage alone had a 20.5-second median. A direct search still has to identify the right page, so the time a single-pass workflow would save needs a separate test. [Stage timings](lookup-stages.json)
2. Before review, check that each proposed link heading exists and attach the actual inventory matches for a directory. For refreshes, clearly label the date and scope of any superseded section. Recheck the resulting page for conflicting current instructions. These actions address all six open cases without changing REST routing.
3. Repeat on an independent sample with real API changes before expanding the rule. Keep overviews that contain instructions, comparisons or recommendations in full review. Only one of four overviews was a pure directory, and the overview median did not improve.

## Speed and evidence

| Measure | Saved control · 1A | Raw-only revision · rawB |
| --- | ---: | ---: |
| Ingestion through validated close | 30m 45s | 22m 02s |
| Verification, triage and triage audit | 3m 53s | 3m 53s |
| Serial drafting and review | 25m 18s | 17m 20s |
| Final audit and close | 1m 33s | 49s |
| REST drafts / all drafts | 10 / 23 | 0 / 13 |
| Ingestion calls / retries of a worker cycle | 144 / 10 | 93 / 7 |
| Ingestion input / output tokens | 4,407,576 / 54,447 | 3,287,033 / 38,204 |
| Settled cases per hour, including raw references | 41.0 | 49.0 |
| Closed wiki contributions / raw-only entries | 21 / 0 | 8 / 10 |
| Fully supported from summaries | 40/48 | 20/48 |
| Fully supported after raw access | 45/48 | 46/48 |
| Questions answered using raw evidence | 5 | 30 |
| Query median / p95 | 21.4s / 44.7s | 37.2s / 46.2s |
| Sum of 48 query latencies | 18m 37s | 27m 28s |
| Ingestion plus those 48 latencies | 49m 22s | 49m 30s |

The control made 59 ingestion calls for the ten references. Their serial writing and review took 9m 11s. In the revision, generating the ten local entries took about 15 ms after initial snapshot verification. Verification and the independent mechanical checks count in the run total. Other pages took longer in some stages. The observed wall-time saving was 8m 43s. The two Issuing link-placement retries alone used 2m 19s. Cached input tokens are included in input totals. The CLI did not report a price.

**Workload comparison.** The combined measure charges each query's full latency once, as if one reader asked the 48 questions sequentially. With eight slots, the actual mixed run for 96 lookups took 6m 09s. Independent scoring took 2m 50s and is excluded from both workloads. [Lookup timing and tokens](retrieval/timing.json) · [Individual ingestion times](timings.csv) · [Full metrics](summary.json)

## Knowledge quality

The tables show control → revision. A pass requires an accurate answer, the relevant conditions and an exact supporting citation. A qualified statement of uncertainty can pass when the question asks what the evidence establishes. A deferral on an answerable question fails. Material errors are one subset of failures. Missing details and insufficient citations can also prevent a pass.

| Group | Pages | Settled | Summary passes | Final passes | Raw lookups | Material errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| REST | 10 | 9 → 10 | 17/20 → 3/20 | 18/20 → 19/20 | 1 → 20 | 0 → 0 |
| Overviews | 4 | 3 → 2 | 4/8 → 4/8 | 7/8 → 7/8 | 3 → 3 | 0 → 0 |
| Issuing | 2 | 2 → 0 | 3/4 → 0/4 | 4/4 → 4/4 | 1 → 4 | 0 → 0 |
| Stripe.js | 4 | 3 → 4 | 8/8 → 8/8 | 8/8 → 8/8 | 0 → 0 | 0 → 0 |
| Refreshes | 4 | 4 → 2 | 8/8 → 5/8 | 8/8 → 8/8 | 0 → 3 | 0 → 0 |
| All | 24 | 21 → 18 | 40/48 → 20/48 | 45/48 → 46/48 | 5 → 30 | 0 → 0 |

Both copies passed the same 45 questions, including 18 REST questions. The revised copy passed one more REST question. The other two questions fell short in both copies.

**What the scores mean.** The extra pass came from client-side PaymentIntent retrieval. The control mentioned the secret but omitted required request details. Both copies missed the specific snapshot-event use cases. Both identified which accounts could delete a destination bank account, but the grader also expected currency restrictions in that answer. Both passed the separate follow-up asking for those restrictions. I kept the strict scores. All five failures across 96 answers were incomplete. The evaluator marked no final answer as materially false or unsupported. One additional pass on a sample of 48 does not establish a quality improvement.

**Decision against the pilot criteria.** The REST subset met the speed and coverage thresholds here. It had no open entries and no broken index routes. Adding REST active ingestion time to the 20 query latencies gives 19m 37s → 13m 53s, a 29.2% reduction before shared overhead. The full revision missed the target for unresolved work. Its combined workload was about eight seconds longer and its median per-page processing time fell only 7.5%. The reduction in summary coverage matters for readers who do not consult raw files. The aggregate outcome supports testing a narrower change.

| Group | Median ingest, s | p95 ingest, s | Active ingest, s | Median query, s | Sum of queries, s |
| --- | ---: | ---: | ---: | ---: | ---: |
| REST | 93.5 → 0.002 | 158.2 → 0.002 | 731.2 → 0.015 | 21.4 → 42.0 | 445.8 → 832.9 |
| Overviews | 100.0 → 102.4 | 131.8 → 110.0 | 327.5 → 264.4 | 22.3 → 23.3 | 222.0 → 216.8 |
| Issuing | 163.9 → 216.4 | 215.7 → 267.5 | 327.8 → 385.3 | 21.1 → 41.7 | 107.8 → 165.6 |
| Stripe.js | 130.9 → 106.0 | 282.6 → 306.0 | 514.8 → 452.0 | 21.0 → 22.1 | 169.8 → 180.3 |
| Refreshes | 102.5 → 129.0 | 110.1 → 239.5 | 335.4 → 442.2 | 21.6 → 27.6 | 171.7 → 252.4 |
| All | 101.9 → 94.3 | 215.7 → 267.5 | 1,717.7 → 1,209.1 | 21.4 → 37.2 | 1,117.1 → 1,648.1 |

The per-page measure adds triage and drafting, including review and retries. Active time counts overlapping intervals in a group once. It excludes shared verification, audits and close, which are included in total ingestion wall time. Group intervals overlap. The median covers open work too. Per-question latency includes any second raw session.

## What remained open

- **Revised copy, six cases.** Three proposals named a missing Sources section in the Event Destinations and Issuing concept pages. The 3DS import and line-item refreshes left older statements under undated headings. The Issuing selector did not supply independent inventory evidence to its reviewer. A [separate inventory check](directory-verification.json) confirmed all three links are outside the 4,781 collected URL identities. Their contents remain unverified. [Triage audit](rawB/audits/triage.json) · [Source audit](rawB/audits/source.json)
- **Control, three cases.** PaymentIntent retrieval and React Stripe.js had unsupported additions in their suggested concept updates. Event Destinations had conflicting placement instructions. These three remained open exactly as recorded. [Control audit](../2026-12-20-01/1A/audits/source.json)
- **Interpretation.** Both sets of draft refreshes retain the same two older sections verbatim. The audits judged them differently. The revised source auditor also received the full historical concept, and the selector wording clarified what was missing. The observed difference in unresolved work cannot be assigned to the REST rule alone. The six revised open cases were all outside the REST set. The validation checks found no new errors in the pages that closed.

## Recollection and history

All ten identical-body replays reused the existing raw and created no new file or draft. The control's stored repeat check reused nine settled cases and kept one open. The existing collector already skips unchanged content. A missing index record forced reconstruction from the pinned raw, and a pending approved promotion remained queued. [Repeat results](rawB/repeats.json) · [Control repeats](../2026-12-20-01/1A/repeats.json)

There were no real API version pairs in this sample. In [five synthetic checks](synthetic.json), an extra blank line outside code needed no semantic review. A changed default, a newly required input and a removed restriction each queued a diff for review. A changed variant stayed open for identity reconciliation. None generated an endpoint draft. These are offline checks of the proposed policy. The live collector and campaign remain unchanged.

The [historical campaign](historical-routing.json) used six sources and four references for these ten endpoints. The saved control drafted all ten. The control and revision also both proposed sources for the Event Destinations overview and PaymentRequest cancel event, which the historical campaign kept as references. The former contains a dated recommendation. The latter overlaps a broader source but adds explicit event ordering and a conditional refund instruction. A retrieval gap can justify linking to one exact section without generating another page. The four real refreshes required work in both runs, including a provenance repair for a shorter lifecycle guide and preservation of earlier PayNow instructions.

## Method and limits

- This was one new local treatment against a completed control on the same frozen inputs. All 507 saved control files matched. The interrupted 1B run stayed paused. The two runs shared 9,334 historical Stripe page versions across seven snapshots, gpt-6.3-astra with low worker effort and medium independent review, eight triage slots and one serial source slot. Service load and model variation can affect this comparison. Neither run measures Opus.
- [The 48 questions](../../retrieval-checks.md) were run for the first time on both closed copies. They were randomly interleaved under anonymous labels. Each received a public topic and date, three ranked wiki sources and navigation context. The fallback searched the sample's dated raw inventory. A matching raw-only index entry always triggered full verification, even if a generic summary seemed adequate. This deliberately includes the cost of raw verification. Every matched quote was checked against the cited file. The independent model saw shuffled answers and complete dated evidence. This tests topic-guided retrieval on a small known set. Wider search and real update behavior remain untested.
- [Answer review](answer-review.csv) · [Exact answers, routes and grades](retrieval/answers.jsonl) · [Cited summary versions](retrieval/cited-summaries.jsonl) · [Raw index](rawB/api-index.json) · [Index audit](rawB/index-audit.json) · [Protocol](protocol.json)
- From the repository root, run `python3 -B tracking/ingest/stripe/classification-pilot/verify_results.py` to recheck the records, citation locations and totals offline. The verifier reuses the recorded semantic judgments.

## Questions that missed the full standard

| Run | Question | Issue | Reviewer finding |
| --- | --- | --- | --- |
| 1A | Which connected accounts can delete a destination bank account? | missing | Correctly identifies eligible accounts, but the response leaves both restrictions unspecified despite its supporting citation and omits the required same-currency default replacement. |
| 1A | What does client-side retrieval with a publishable key require? | missing | The summary supports using the client secret with a publishable key, but the answer omits its required query-string placement, the required ID, and the limited response scope. |
| 1A | When would the snapshot payload be useful instead? | missing | The citation supports direct access without a separate fetch, but the answer does not identify changed attributes, third-party full-payload requirements, or the recommendation to use thin events for new integrations. |
| rawB | Which connected accounts can delete a destination bank account? | missing | Correctly identifies eligible accounts but omits both specific deletion restrictions and the required replacement of the currency default. |
| rawB | When would the snapshot payload be useful instead? | missing | The citation supports the payload comparison, but the answer omits the thin-event recommendation for new integrations and both explicit snapshot use cases. |
