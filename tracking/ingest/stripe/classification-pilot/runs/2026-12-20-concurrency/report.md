# Stripe concurrency pilot on the second 24-page sample

20 December 2026 · [Four-job baseline](../2026-12-20-holdout/report.md) · [24 captures](../2026-12-20-holdout/manifest.json) · [48 questions](../2026-12-20-holdout/retrieval-checks.md) · [Side-by-side answers and evidence](paired.csv)

**Eight slots with pipelining finished ingestion fastest at 6m 03s, saving 2m 34s (29.9%) against the saved four-job run.** All four configurations passed the same 45 of 48 questions. Staged eight was the only run to settle all 24 pages, used the fewest ingestion calls and took 46s longer than the pipeline. The pipeline left the disputes overview open. Its timing excludes any future work to resolve that page.

## Speed and quality at a glance

| Measure | 4 jobs | 6 jobs | 8 jobs | 8 with pipeline |
| --- | ---: | ---: | ---: | ---: |
| Ingestion elapsed | 8m 37s | 7m 04s | 6m 49s | 6m 03s |
| Ingestion change from four | — | −17.9% | −21.0% | −29.9% |
| Pages settled | 23/24 | 23/24 | 24/24 | 23/24 |
| Settled pages per hour | 160.1 | 195.1 | 211.4 | 228.4 |
| Full passes | 45/48 | 45/48 | 45/48 | 45/48 |
| Material errors | 1 | 1 | 1 | 1 |
| Median query | 23.09s | 23.54s | 24.90s | 28.35s |
| P95 query | 42.48s | 39.82s | 45.68s | 49.28s |
| 48 queries with eight readers | 2m 34s | 2m 40s | 3m 02s | 3m 26s |
| Sum of individual query times | 19m 23s | 19m 32s | 21m 31s | 24m 13s |
| Ingestion plus one eight-reader batch | 11m 11s | 9m 44s | 9m 50s | 9m 28s |
| Ingestion plus sequential estimate | 28m 00s | 26m 36s | 28m 19s | 30m 15s |

Each batch reused the same 48 questions and eight reader slots. The sum of query latencies estimates one-at-a-time use under the measured load. The batch time measures actual elapsed time. Grading and preparation of the historical snapshots are excluded from both. Grading the three new sets together took 3m 31s.

## What the scheduler changed

| Elapsed time and workload | 4 jobs | 6 jobs | 8 jobs | 8 with pipeline |
| --- | ---: | ---: | ---: | ---: |
| Verification through classification audit | 3m 58s | 3m 29s | 2m 52s | 4m 28s |
| Remaining time until final source audit | 4m 10s | 3m 06s | 3m 19s | 1m 01s |
| Final source audit | 28s | 28s | 37s | 33s |
| Coordinator close after audit | 1.47s | 1.36s | 1.42s | 0.76s |
| Total elapsed | 8m 37s | 7m 04s | 6m 49s | 6m 03s |
| First source started after | 3m 58s | 3m 29s | 2m 52s | 1m 50s |
| First source start through last release | 4m 10s | 3m 06s | 3m 19s | 3m 39s |
| Concurrent classification and source calls | 0s | 0s | 0s | 2m 38s |
| Drafts started before all routing decisions | 0 | 0 | 0 | 9 |
| Drafts started before classification audit ended | 0 | 0 | 0 | 12 |
| Peak active source reservations | 4 | 6 | 8 | 7 |
| Peak simultaneous source calls | 4 | 6 | 8 | 7 |
| Peak calls across all stages | 7 | 8 | 8 | 8 |
| Sum of draft and review calls | 15m 07s | 15m 50s | 18m 18s | 18m 10s |
| Median returned draft call | 36.16s | 39.72s | 47.08s | 40.95s |
| Median returned review call | 22.56s | 24.46s | 27.92s | 25.25s |
| Ingestion time with zero active calls | 4.49s | 3.65s | 4.44s | 4.12s |

The first four rows divide ingestion into consecutive intervals, rounded independently. The remaining rows describe work inside those intervals. Overlap measures the union of times when a classification or classification-audit call and a draft or source-review call ran together. A source job holds its destination through all corrections. The first-to-last source span can include waits between calls.

**What helped.** All four configurations assigned the same 12 source destinations and the same seven source audits. Going from four to six shortened drafting and review by 63.8s. Moving from six to staged eight shortened overall ingestion by just 15.7s (3.7%). The eight-job draft window actually ran 12.5s longer. Its classification workers made 14 attempts against 19 for six, saving 37.1s through the first audit. Its final audit and close took 9.1s longer.

**How the pipeline won time.** Classification received priority, then available slots took provisional drafts. Nine source jobs began before the last classification decision. All twelve began before the first audit ended. The eight-slot pool reached seven simultaneous sources while sharing capacity with classification and auditing. No draft was invalidated. Draft and review calls overlapped classification or its audit for 158.1s. The pipeline finished 46.1s (11.3%) ahead of staged eight. Overlap and net savings differ because the pipeline used more calls and the stages shared capacity.

**Where the time went.** The coordinator's final close took 0.8–1.5s. Time with no model active, including verification and close, stayed below 4.5s. These clocks do not measure coordinator CPU time during active calls. Delayed or repeated model calls and waiting for the last review had more visible impact here than serial writes. Individual calls varied across runs. The timing evidence does not establish that changing concurrency caused the differences in service latency.

| Ingestion checks and usage | 4 jobs | 6 jobs | 8 jobs | 8 with pipeline |
| --- | ---: | ---: | ---: | ---: |
| Classification worker attempts | 19 | 19 | 14 | 20 |
| Distinct drafts started | 12 | 12 | 12 | 12 |
| Draft worker attempts | 15 | 14 | 15 | 16 |
| Drafts included at close | 12 | 12 | 12 | 12 |
| Extra worker attempts across stages | 9 | 8 | 4 | 11 |
| Classification audits | 7 | 7 | 7 | 7 |
| Source audits | 7 | 7 | 7 | 7 |
| Rejected client errors | 0 | 0 | 1 | 0 |
| Raw-only REST references | 10 | 10 | 10 | 10 |
| Other navigation links | 1 | 1 | 2 | 1 |
| Ingestion calls | 80 | 79 | 71 | 84 |
| Ingestion input tokens | 2,254,011 | 2,225,687 | 2,031,066 | 2,337,820 |
| Ingestion output tokens | 31,138 | 30,971 | 26,978 | 33,312 |

### Open work

- **4 jobs** — disputes (triage)
- **6 jobs** — disputes (triage)
- **8 jobs** — None
- **8 with pipeline** — disputes (triage)

The [staged eight-job run](eightB/closed.json) was the only copy to settle all 24 pages. It accepted the disputes overview as a navigation link. The [six-job run](sixB/closed.json) and [pipeline](pipelineB/closed.json) exhausted classification attempts on that overview, as the four-job baseline had. The first semantic classification prompts matched the baseline byte for byte on all 13 pages that needed them. The different decision for disputes illustrates variation between runs.

All 12 source drafts in each copy passed individual review and were included. Every copy passed all seven classification audits and all seven source audits. All ten REST references remained raw-only. The invoice-editing directory still has two missing destination variants in the collection inventory. The existing directory establishes only the navigation links.

One staged eight-job attempt on Pix returned a client error after 54.8s. The runner discarded it without accepting an answer. A second attempt required a factual correction and the third passed review. The failed call and both retries remain in the figures. The [events](eightB/events.jsonl) omit machine-specific diagnostics and preserve their hashes. Calls in parallel overlap, so subtracting 54.8s from the run would overstate the possible saving.

## Answer quality and query cost

| Answer checks | 4 jobs | 6 jobs | 8 jobs | 8 with pipeline |
| --- | ---: | ---: | ---: | ---: |
| REST | 19/20 | 19/20 | 19/20 | 19/20 |
| Refreshes | 8/8 | 8/8 | 8/8 | 8/8 |
| Overviews | 7/8 | 7/8 | 7/8 | 7/8 |
| Issuing | 4/4 | 4/4 | 4/4 | 4/4 |
| Stripe.js | 7/8 | 7/8 | 7/8 | 7/8 |
| Non-API subtotal | 26/28 | 26/28 | 26/28 | 26/28 |
| Full passes | 45 | 45 | 45 | 45 |
| Preserved qualifications | 45 | 45 | 45 | 45 |
| Supported by evidence | 48 | 48 | 48 | 48 |
| Material errors | 1 | 1 | 1 | 1 |
| Incomplete answers | 2 | 2 | 2 | 2 |
| Evidence only | 0 | 0 | 0 | 0 |
| Minor errors | 0 | 0 | 0 | 0 |
| Passes gained from four | — | 0 | 0 | 0 |
| Passes lost from four | — | 0 | 0 | 0 |
| Queries faster than four | — | 23 | 18 | 6 |
| Direct REST reads | 20 | 20 | 20 | 20 |
| REST median | 23.58s | 23.55s | 25.10s | 28.35s |
| Non-API median | 22.35s | 23.51s | 24.25s | 28.13s |
| Raw fallbacks after summary | 4 | 3 | 4 | 4 |
| Summary passes before fallback | 22/28 | 23/28 | 22/28 | 22/28 |
| Answering calls | 52 | 51 | 52 | 54 |
| Located final citations | 99 | 99 | 96 | 98 |
| Unmatched citations | 0 | 0 | 0 | 0 |
| Query input tokens | 1,353,899 | 1,325,355 | 1,352,473 | 1,399,848 |
| Query output tokens | 9,556 | 9,455 | 9,370 | 9,865 |

A pass requires a correct answer, material qualifications and complete supporting citations. A page can remain open while the reader finds the answer in the raw evidence. Conversely, a settled page can still lead to a wrong answer. The non-API subtotal overlaps the preceding rows. Input totals include cached tokens. The client provided no monetary cost.

**The pipeline saved time on ingestion, while its query batch ran more slowly.** It finished ingestion plus a single eight-reader batch in 9m 28s. Six jobs finished that workload in 9m 44s. Summing individual latencies instead gave six jobs the shortest combined estimate of 26m 36s. The observed median query was lowest in the saved baseline. All question batches used eight readers and started only after ingestion had closed. A higher ingestion limit does not increase lookup concurrency.

Two pipelined-copy reader calls had client errors, on Identity redaction and ATM usage. Both fresh retries succeeded. Their elapsed time remains in the primary figures. Excluding those same two questions from all copies leaves [46 matched questions](without-client-retries.json). Median latencies in table order were 23.15s, 23.54s, 24.82s and 28.00s. The difference persisted on these prompts.

The 20 direct API prompts, including the full dated evidence, matched the baseline byte for byte in every run. The median for these same inputs ranged from 23.55s to 28.35s. That variation limits what we can attribute to the scheduling change. Even when an answer differs, no source draft supplied those API responses.

### Questions with a missed answer in at least one run

| Question | 4 jobs | 6 jobs | 8 jobs | 8 with pipeline |
| --- | --- | --- | --- | --- |
| Can I refund the same application fee in several parts, and what happens if I exceed the remaining balance? | Missing | Missing | Missing | Missing |
| Who starts a formal card dispute and what happens to the payment and my balance? | Material | Material | Material | Material |
| When should I call handleNextAction and what happens in another status? | Missing | Missing | Missing | Missing |

**The material error was shared.** All four readers stopped at a summary for the formal dispute question. They attributed the formal filing to the cardholder and missed the immediate reversal. The [dated overview](../../../../../../raw/stripe-disputes-2026-11-07.md#L9) distinguishes the cardholder's challenge from the issuer's formal network filing. The filing immediately reverses the payment, pulling the payment and network fees from Stripe, after which Stripe debits the merchant. Closing the overview as a navigation link in staged eight did not fix this answer.

**Two deductions depend on the rubric.** The retained page-level checks also expect recipient and amount details for the partial application-fee question and UI safeguards for the Stripe.js status question. Both topics were asked explicitly in the second question on each page, where every run passed. The first answers addressed the narrower questions. The strict original scores stand so the comparison remains consistent. Future question-level checks could distinguish these cases from missing an essential fact.

The grader retried one client error. Across the 144 new answers, all 293 final citations matched exact evidence locations. A located quotation can still be incomplete for the question asked.

## Recommendation

For the next repeat, use **staged eight as the reference** for full coverage and compare it with **eight pipelined** for elapsed time. Keep ten API references raw-only. Alternate the execution order across repetitions, give each run the same exclusive capacity and measure time through resolution of remaining pages. Include model calls and tokens alongside speed. With 12 drafts and a peak of seven active sources in the pipeline, this sample gives little reason to raise the limit again.

Before broad adoption, test a query check that opens the dated raw overview when a summary does not distinguish the initiating actor, the formal action and its immediate effect. Score the new check separately. Leave the live workflow unchanged until the comparison is repeatable and the material gap is addressed.

## Controls and verification

- The [four-job run](../2026-12-20-holdout/parallelB/closed.json), its answers and its grades were reused unchanged. The three new runs used separate disposable copies of the same seven Stripe snapshots for 7 November 2026. Each started from verification and ended at validated close. No collection, canonical wiki update, campaign progress change or publication took place.
- All configurations used gpt-6.3-astra with low effort for workers and readers and medium effort for independent review, audits and grading. The ten indexed REST pages received zero ingestion model calls. The same heading checks, refresh comparisons, quote checks, individual reviews and expansion policy applied throughout.
- Only the source reservation limit and pipeline policy were varied deliberately. Classification, audit and reader capacity stayed capped at eight. The four-job baseline shared capacity with a concurrent control during ingestion. The three new configurations ran separately in order. Service latency, cache state, model variation and the number of retries can change the rankings. Each configuration has one observation.
- In the pipeline, classification work takes priority. Approved individual routes can enter unused slots if their destinations are safe. An earlier unresolved route can block a conflicting destination. Candidates remain provisional until all relevant audit results are available. One coordinator applies validated contributions in stable order. The pipeline never writes while drafts or reviews are active.
- Each new reader received a public topic, one question and only the selected evidence. All three new answers to each question were shuffled and graded blind with full dated evidence and the existing rubric. Identical responses and evidence were deduplicated for grading. The original model grades were retained. This comparison has no human adjudication or guarantee of reproducibility under different load.
- Reconstructed 157 new reader calls and 49 grading calls against saved prompt hashes and checked 293 exact final citation locations across the 144 new answers. Preflight verified the [baseline inventory](baseline-pins.json). The offline check verifies recorded judgments and timing without requesting new model answers.

[Rules](../../../../../../rules/psp/stripe.md#second-stripe-concurrency-pilot) · [Protocol](protocol.json) · [Scheduling](schedule.json) · [Staged scheduler](scheduling/parallel_sources.py.txt) · [Pipeline scheduler](scheduling/pipeline_sources.py.txt) · [Ingestion](ingestion.json) · [Per-page timings](timings.csv) · [Query metrics](query.json) · [Answer records](retrieval/answers.jsonl) · [Prompt checks](retrieval/prompt-checks.jsonl) · [Comparison](comparison.json)

To verify from the repository root, run `python3 -B tracking/ingest/stripe/classification-pilot/verify_concurrency.py`.
