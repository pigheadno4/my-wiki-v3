# Stripe pilot for faster wiki ingestion

The [S47 offline replay](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s47-completeness/report.md)
checks the [first-pass and warning rules](../../../rules/psp/stripe.md#stripe-completeness-and-provisional-warnings)
against saved S47 drafts and the S46 merge regression. Keep original
reviews and audit expansion in the timing comparison. Stop before S48.

The [deterministic extraction pilot](../../../rules/psp/stripe-selector-extraction-pilot.md) tests one independent reviewer on 49 S44 selectors and 14 substantive counterexamples. Its [results](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s44-deterministic/report.md) compare both prior workflows.

The [S44 selector replay](../../../rules/psp/stripe-selector-pilot.md) tests smaller classification orders on 49 collected selector pages. Its [results](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s44-selectors/report.md) cover classification speed and knowledge quality. The original 24-page pilot below is unchanged.

20 December 2026 · Offline replay, raw-only revision · [Pilot rules](../../../rules/psp/stripe.md#historical-classification-pilot) · [24 pinned captures](../../../tracking/ingest/stripe/classification-pilot/manifest.proposed.json)

**Test classification first, then concurrency, then the model.** The main question is whether a reader can still find the right answer and its evidence after we spend less time on repeated material. A second question is how much work a fresh collection actually creates.

Reuse [the recorded 1A control](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-01/pause.json), including its three open items. Run one new treatment on the same 24 inputs. Leave the interrupted treatment paused. Test both resulting copies on the same 48 questions. This is a single comparison with an earlier control. It cannot isolate service load or establish repeatability. Keep S40 and the [approved live workflow](../../../tracking/ingest/stripe/remaining-ingestion/workflow.proposed.md) unchanged. The pre-change checkpoint is `4ce2029737b612ffa07007e07bb0ec839301c5a6`.

## Why these shortcuts need testing

The historical check compares simple signals against reviewed dispositions across S10–S39, including [S10](../../../tracking/ingest/stripe/stripe-campaign-10/reviewed-dispositions.json). Categories overlap. Use past decisions to select difficult cases and verify answer quality independently.

| Signal in 3,000 first captures | Matched | Kept as references | Needed a source |
| --- | ---: | ---: | ---: |
| URL path ends in `overview` | 7 | 3 | 4 |
| Path under `/api/` | 782 | 326 | 456 |
| API path ends in `/retrieve` | 105 | 90 | 15 |
| Stripe variant notice anywhere | 51 | 50 | 1 |
| Strict index structure | 36 | 36 | 0 |

The strict screen accepts collector headers, a title, one introductory line, the exact index heading and notice, and only variant links on the same document. It identifies candidates for a quick meaning and link check. It covers **1.2%** of this sample. The [replacement card guide](../../../raw/stripe-issuing-cards-replacements-2026-11-07.md) also has variant notices but contains a comparison table and instructions. Even perfect index detection leaves most first-pass work in place.

**How much time could this save?** Excluding five rounds with a gap over ten minutes between successive triage or source events leaves 25 rounds. Their 21 strict index candidates accounted for 17.77 of 2,790.22 triage role minutes (**0.64%**). This measures the work exposed to the shortcut before paying for classification or checks. For a larger first-pass gain, test source concurrency separately. For periodic updates, measure reuse of settled evidence.

**Check destination coverage separately.** Only 12 of 112 distinct variant URLs matched the collection after removing the Markdown suffix and preserving the query. Two directories had complete matches, two had partial matches and 32 had none. Use the [S33 platform selector](../../../raw/stripe-crypto-onramp-eu-kyc-integration-guide-2026-11-07.md) and [S36 Issuing index](../../../raw/stripe-issuing-onboarding-overview-2026-11-07.md) as opposite link checks. Keep unmatched variants visible for the next collection review. A URL mismatch alone cannot establish that the information is unavailable elsewhere.

## Paired design

| Cohort | Cases | Historical source jobs | Triage role minutes | Source role minutes |
| --- | ---: | ---: | ---: | ---: |
| First captures, S10, S12 and S34–S36, S39 | 20 | 13 | 30.74 | 30.31 |
| Real refreshes, S05 | 4 | 4 | 14.62 | 10.14 |

Each role minute is time from worker or reviewer dispatch to acceptance, summed across attempts. Some roles overlapped. These figures exclude time between roles, coordinator audits, merges and close. Measure fresh end-to-end wall time for both arms. Dividing these sums by a guessed number of parallel roles would be misleading.

- **First captures.** Use four overviews, ten REST references, two Issuing guides and four Stripe.js pages. The sample includes a simple directory, a covered recommendation, two substantive overviews, similar retrieval operations with different requirements, a long schema, a long React reference and multiple contributions to the same target.
- **Real refreshes.** Use the old raw, new raw, diff and original summary for 3DS import, line items, Intent lifecycle and PayNow. All four required work on an existing summary. In one case the new page was just a variant index. In another the behavior was unchanged but provenance needed repair. Score the capture decision and the existing-page obligation separately.
- **Repeat controls.** After settling the first captures in each isolated arm, replay the ten APIs with identical bodies. Repeat one with a missing covered target and one with a pending approved promotion. Verify invalidation and repair. Credit the current collector for existing unchanged-body detection.
- **API change controls.** All 1,047 REST pages in the [collection](../../../tracking/collections/stripe/recollection-2026-11-07-en/page-results.json) were first captures. No real REST version pair is available there. In a disposable fixture set, vary one thing at a time on the pinned references. Test whitespace outside code, a changed default, optional becoming required, a removed restriction and a version or variant mismatch. Only the formatting case can take the no-semantic-change route. A mismatched identity must stay open. Keep synthetic results separate and repeat on real REST changes at the next collection.

### A · Control

Use the pinned Stripe process. For new captures, do full worker triage and independent complete review with both answers and 3–5 exact located quotes, then serial full drafting and independent review where required. For S05 use the [refresh policy](../../../tracking/ingest/stripe/round-policy.json) and full old, new, diff and affected summary reads. Use the original same-target constraints and close checks.

### B · Classification

Use the same capacity, evidence and review standards for semantic work. Change only the routing decision and the work it requires.

| Observation | Proposed action | Escalation |
| --- | --- | --- |
| Settled, identical body and valid dependencies | Reuse the reviewed decision and verify its route | Missing target, stale policy, contradiction, outstanding correction or promotion |
| Pure directory | Verify the entire structure and introduction. Record navigation and matching destinations. Track unmatched targets separately | Any new instruction, constraint, extra content or ambiguous variant |
| Overview with prose | Check the covering summary and scope by complete triage | Unique guidance, recommendation without equivalent coverage or material retrieval gap |
| All ten REST references in S10 and S12 | Verify raw, index navigation metadata, record `raw_reference` and exit before model dispatch. No wiki writes | Fail on identity drift. Queue material diffs for later review. Never auto-promote a page, even for a unique contract |
| Matched refresh | Compare all sections against the last accepted version. Record changed locators and affected summaries | Any substantive or uncertain change requires full review. Preserve dated history and check stale claims even when the new capture is a directory |

Only a verified route and its reason can close a reference. A raw reference supplies navigation. It cannot silently become factual support. Keep unresolved cases open and count their cost.

## Reproduce the historical checks

Run from the repository root with Python 3 and Git.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/preflight.py
```

The [read-only checker](../../../tracking/ingest/stripe/classification-pilot/preflight.py) verifies the approved scope hashes, 24 inputs, S05 pairs and diffs, historical reviews, target baselines, question coverage and event pairs. It resolves 9,334 Stripe page versions across seven round snapshots, counting a shared page once per round. Its `context` function returns each round's Stripe paths as Git blob IDs or verified bytes. For S34/S35 it combines the S30 Checkout page with the corresponding Node SDK edit and requires the recorded hash.

1. Freeze the manifest, proposed rules, model IDs, effort, tools, capacity, audit choices and external output locations at approval. Use fresh isolated copies for A and B. Materialize only the provider pages matching each round's `wiki-before.json`, plus the checkpoint's root Stripe routing entry. The checkpoint contains later wiki edits, so never give workers the full checkout. Keep before-context separate by round. Missing context or evidence invalidates the pair.
2. Give workers only their pinned inputs, applicable historical routes and neutral instructions. Withhold the reporting archive, later pages, expected targets, past decisions and [48 retrieval checks](../../../tracking/ingest/stripe/classification-pilot/retrieval-checks.md). Allow the same pre-round raw evidence for both arms. Keep the coordinator's ledger and all changes in the disposable copies.
3. Keep the control's model settings, eight shared triage slots and one source job at a time. Check all ten raw-only entries mechanically, including the manifest's capture audit. Substitute a standard semantic case for that audit in the remaining cohort. Keep the other two triage audits and all four refresh checks. Freeze distinct standard, largest and ordinary source audits after routing and before drafting. Audit all when fewer than three qualify. A material partial or failure expands to the affected cohort. Save the cost of each retry.
4. Keep the normal retry limits. Preserve separate capture receipts, fresh complete reads on factual corrections, independent merge checks, concepts before sources, and one coordinator for writes. Validate provenance, exact raw links, duplicates, reciprocal links, contradictions and catalog counts. Simulate close in isolation. Reconcile every case, including open jobs and retries.

## Decide from the results

- **Time** from initial verification through routing, generation, review, audits, merges and validated close. Report elapsed time by cohort, correctly settled captures per hour, median and p95 per capture, retries, raw reads, token use and cost when available. Include shortcut checks, failures and repairs. Report query latency and raw fallback separately, then compare combined ingest plus query time for the same question set.
- **Knowledge** is tested blind. Randomize the copies, ask both questions per case, then score each answer for correctness, qualifications and an exact supporting route. Record summary-only success and final success after the normal raw sweep. Score a correct uncertainty statement as such. Check each historical disagreement against the full raw and prior evidence. Report counts of material misses, false promotions, broken routes and left-open cases by class.
- **Proposed decision gate.** Require zero material misses, unsupported claims, lost historical qualifications or broken routes. Require at least the control's fully supported answer count in each cohort, with no added unresolved work. Advance a shortcut only if the affected class cuts median elapsed time by at least 20% without increasing combined ingest and query time for the cohort. Otherwise retain the control for that class. Confirm on a second, independently selected sample before suggesting live adoption.

Next, compare one versus four concurrent source jobs on different destinations, keeping shared targets serialized. Only then change one model role at a time. Test Astra 6.3 as reviewer and then as worker if available, and benchmark Opus with the same workload and settings where supported. Record actual model IDs. Historical logs alone cannot explain the speed difference.

## Concurrency on the second sample

Use the [second-sample pilot rules](../../../rules/psp/stripe.md#second-stripe-concurrency-pilot)
and [saved four-job baseline](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-holdout/report.md).
Keep the same three attempts at most per task, frozen historical context,
10 raw-only REST references, 14 other pages and 48 questions. Run six jobs,
eight jobs and eight with a pipeline in separate copies. Keep query concurrency
at eight for every copy. Reuse the saved four-job ingestion, answers and grades.

- Measure verification through validated close. Count waits, retries, invalidated
  drafts, expanded audits and failed work. Report the actual peak of each stage.
- For the pipeline, prioritize classification. As capacity becomes available,
  reserve independent destinations for approved routes, including while other
  routes are still being reviewed. Freeze potential paths and the audit algorithm
  up front. A failed audit blocks the affected work and dependent contributions.
  Keep concept, company, source and index writes behind the final review barrier.
- Measure the intersection of active source and classification model calls.
  Avoid adding overlapping stage clocks. Compare the staged and pipelined
  eight-job runs separately from the change in source limits.
- Report time, calls, accepted and unresolved work alongside the blind scores,
  changed answers and exact citations. Compare the same source paths, retries
  and audit counts before attributing timing changes to scheduling. The saved
  baseline shared model capacity with the original control for part of its run.
  Keep the existing quality criteria and live workflow unchanged.

### Recorded results

The [four-way comparison](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-concurrency/report.md)
found that pipelining saved 46 seconds over staged eight, with the disputes
overview still open. Staged eight closed all 24 pages. All four runs passed
the same 45 questions. The [answer comparison](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-concurrency/paired.csv)
preserves the shared dispute error and two completeness deductions. Run the
[offline verifier](../../../tracking/ingest/stripe/classification-pilot/verify_concurrency.py)
to check the recorded evidence without repeating model calls.

### Follow-up on substantive overviews

Run a fresh eight-slot pipeline against the same second sample. Compare with
the saved staged eight-job ingestion, answers, timings and grades. Reuse the
same seven historical snapshots and rubric. Measure ingestion from initial
verification through validated close. Keep all ten API references raw-only.

- Check [overview coverage](../../../rules/psp/stripe.md#overview-coverage-check)
  against the complete closest historical source. Restrict choices to pinned
  targets. Have a different reviewer check each classification and draft.
- Apply the [formal action check](../../../rules/query-and-synthesis.md#formal-actions-and-money-movement)
  to fresh lookups. Retain both the summary attempt and the final raw answer
  where a second read occurs. Include its latency in the query measurement.
- Report changes to dispositions, unresolved work, calls, overlaps, per-question
  grades and evidence. Compare both dispute questions individually. A change
  in scheduling, classification and query behavior together cannot isolate
  the effect of any one change. Keep the full-sample score, including any
  new regressions, even if the specific dispute test passes.

The [follow-up results](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-overview/report.md)
show 24 resolved pages in 381.12 seconds and 46 of 48 answers passing.
Both dispute answers passed. The extra source review and raw verification
are included in the timings. See the [paired answers](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-overview/paired.csv)
and [offline verifier](../../../tracking/ingest/stripe/classification-pilot/verify_overview.py).

### First-call overview verification

The [query-only rerun](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-first-read/report.md)
reused the closed pipeline and both sets of control grades. For formal
responsibility questions, supply one fully verified, unambiguous overview
alongside the usual summaries on the first call. Require a raw citation.
Keep direct API lookup and ordinary fallback intact.

The single eligible question passed in 28.30 seconds, down from 45.78.
The [48 paired answers](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-first-read/paired.csv)
kept the same 46 passes as the prior pipeline. The other 47 questions also
varied in speed. See the [offline verifier](../../../tracking/ingest/stripe/classification-pilot/verify_first_read.py).

### Grade each question independently

Use the [question-specific grading criteria](../../../tracking/ingest/stripe/classification-pilot/question-grading.md)
for this 48-question sample. Bind a separate check to each question before
running retrieval. Keep grading criteria out of reader prompts. Require every
requested fact and material qualification, even when a related question asks
about the same page. Keep checks for unrelated details with the question
that asks for them. Confirm strictness with separate omission tests.

The [grading rerun](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-question-grading/report.md)
reused the 24-page ingestion. The fresh and saved first-call answers each
passed 48/48 under the same rubric. The two earlier deductions came from
applying both questions' requirements to one answer. All four intentionally
incomplete examples failed. The fresh batch took 182.664 seconds against
173.475 seconds previously, with identical reader prompts. Keep original
grades and timings alongside the [paired reassessment](../../../tracking/ingest/stripe/classification-pilot/runs/2026-12-20-question-grading/paired.csv).
Run the [offline verifier](../../../tracking/ingest/stripe/classification-pilot/verify_question_grading.py)
to check the saved evidence and comparisons.
