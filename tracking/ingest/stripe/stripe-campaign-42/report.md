# Stripe S42 live ingestion compared with S41

21 December 2026 · [Scope](dispatch-contract.md) · [Results](source-generation/promotion/results.json) · [Timing](metrics.json) · [Dispatch events](events.jsonl) · [S41 live control](../stripe-campaign-41/report.md)

**S42 completed 100 captures in 29m 05s, 2m 58s slower than S41.** Coordinator time fell by 51% and the merge window by 32%. The classification and drafting phases took longer. The comparison uses both live runs, including retries, and excludes time spent writing this report. The earlier simulation of S41 is used only as a regression check.

The [local checkpoint](../remaining-ingestion/progress.json) covers positions 3,501–3,600. S42 added 34 sources and 3 concepts. It updated 27 existing factual sources, kept 36 captures as navigation and brought the Stripe catalog to 1,789 sources. All 100 have [recorded outcomes](jobs.json) and [completed checklists](checklist.json). The campaign is paused before S43 with 4,112 of 4,777 captures settled. No collection, commit or push was performed.

## Where the time went

| Observed wall time | S41 | S42 | S42 minus S41 |
| --- | ---: | ---: | ---: |
| Initial classification and full review | 605.0 s | 881.5 s | +276.5 s |
| Fixed triage audits and associated reconciliation | 71.5 s | 22.1 s | −49.3 s |
| Drafting, full reviews and corrections | 357.9 s | 517.5 s | +159.6 s |
| Fixed source audit | 24.7 s | 27.0 s | +2.4 s |
| Merge review through final recheck | 241.6 s | 165.3 s | −76.4 s |
| Coordinator intervals outside these phases | 266.2 s | 131.4 s | −134.8 s |
| **Activation through local validation** | **1,566.9 s** | **1,744.8 s** | **+178.0 s** |

The two batches had different work. S42 contained 1,043,268 bytes across 22,280 lines, compared with 481,363 bytes across 8,676 lines in S41. Throughput dropped from 3.83 to 3.44 captures per minute and rose from 307 to 598 raw bytes per second. S42 required 64 factual contributions against 53, and the drafting stage produced 7.42 versus 8.89 approvals per minute. These observations cannot isolate the effect of the rules or the slot count.

### Coordinator and merge work

The coordinator measure is elapsed time outside the five role windows above. It includes setup, handoffs, routing, checks and local installation. It excludes work that overlapped the role phases. The measure captures serial delay. CPU usage was not recorded. Including the whole merge window, this portion fell from **507.9 to 296.7 seconds** (41.6%).

| Coordinator interval | S41 | S42 |
| --- | ---: | ---: |
| Activation and preparation | 115.7 s | 101.0 s |
| Classification audit end to drafting | 128.4 s | 9.4 s |
| Other handoffs, assembly and pre-merge checks | 1.6 s | 5.1 s |
| Final checks, local installation and validation | 20.5 s | 16.0 s |

- The [ordered destinations](destinations.json) allowed 99 of 101 source and concept pages to be prepared before the final draft cleared. Catalogs and logs were generated from the approved set. The last assembly pass took 0.6 seconds, staged checks 4.5 seconds and live validation 7.2 seconds. These durations are already included in the table.
- S42 used 32 initial merge calls in 87.2 seconds, 46.8 seconds between rounds for reconciliation and checks, then 5 calls in 31.3 seconds. S41 used 37, 23 and 1 calls with 59.7 seconds between review rounds. Total fresh calls fell from 61 to 37. Thirty unchanged S42 approvals were reused.
- The [merge audit](source-generation/promotion/independent-merge-audit.json) covers all 105 pages. Of these, 51 retained the exact individually reviewed source, 35 received independent semantic merge review, and 19 had exact mechanical checks covering 12 navigation pages, 3 reciprocal citation pages and 4 catalog or log updates. The [dependency records](source-generation/promotion/dependencies.json) bind each reviewed output to the relevant inputs.

### Waiting and concurrency

Both rounds peaked at ten. S42 averaged 7.65 active calls during classification and 7.57 while drafting, against 9.24 and 9.02 in S41. Both rounds had two failed role calls. In S42, the Satispay classification and PayPal selector review succeeded on retry. Model capacity delayed PayPal for 369 seconds, overlapping other work. **The final 199 seconds of classification were spent waiting for that last job.** This interval is already part of classification.

The fallback reduced the assignable slots to eight for 327 seconds. Previously started calls continued. During the first 44 seconds, refilling free slots left nine or ten total calls active at times. Twelve dispatches resulted in more than eight total calls during that transition. The ten-call maximum held throughout. The coordinator restored ten for drafting after recovery and three successful classification audits.

The three off-session payment contributions shared a destination. Its second job waited 281 seconds in the ready queue after the first released the page. This wait overlapped other drafts. The final two reservations took 65.5 and 66.7 seconds. The Projects correction finished 45.2 seconds after the last off-session approval.

**For the next round**, gate new dispatches on the total active count when reducing concurrency. Track the oldest outstanding call so a capacity error can be retried on the same pinned evidence before it holds the entire stage open. Prioritize the next waiting contribution to a shared destination once its predecessor clears. A [queue simulation](metrics.json) using observed job durations estimates 429 seconds instead of 472 for the ten-slot draft queue with that priority. It combines the two Projects reservations and omits time spent outside a reservation. The modeled 44 seconds is a hypothesis for a future test.

## Knowledge quality

| Evidence | S41 | S42 |
| --- | ---: | ---: |
| Classifications approved on first attempt | 93/100 | 95/100 |
| Source contributions approved on first attempt | 50/53 (94.3%) | 61/64 (95.3%) |
| Independent fixed audits passed | 6/6 | 6/6 |
| Merge findings corrected | 4 | 2 |
| Open captures or unresolved merge findings | 0 | 0 |
| Changed pages checked | 98 | 105 |
| New global validation findings | 0 | 0 |

These checks support comparable ingestion quality. The 200 [triage answers](actual-query-answers.json) are part of classification. No independent query benchmark was run, so answer quality and query speed remain unmeasured for this batch.

- S42 retained 497 located quotations from triage and 316 from drafting. All 100 identities, 64 unique factual attachments and 36 navigation-only dispositions passed verification. Each contribution has its own full review. The three new concepts cover MoMo, QRIS and Stripe Projects.
- Draft review corrected Mexican bank-transfer processing language, the Rakuten Pay example and the [Projects billing subsection](source-generation/section-correction.json). All 81 listed codes remained in their seven published groups. The mobile quickstart's two platform URLs remain discoverable alongside the identical base article. The provider-wide product directory uses the [Stripe index](../../../../wiki/stripe-index.md). Three previously missing PayPal guide entries were restored there.
- Reviewers caught a threshold error in [Elements](../../../../wiki/concepts/stripe-elements.md) and conflicting waiting periods in [privacy guidance](../../../../wiki/concepts/stripe-privacy-redaction-jobs.md). Both captured Elements versions said over four methods. The redaction pages preserve the general 90-day statement and the public-preview exceptions, with no assumption about precedence. All five affected pages passed fresh review. The original decisions and corrections are retained.
- The [selector inventory](variant-gaps.json) contains 116 links on 26 selectors. Nine point to collected URLs, including selectors. The other 107 point to 71 distinct uncollected URLs. No missing variant was treated as evidence of a change or removal.
- The [navigation tests](navigation-tests.json) caught 384 of 384 introduced errors on in-memory S42 copies. The [S41 regression](../classification-pilot/runs/2026-12-21-s41-coordinator/report.md) also caught all four historical defects and 324 individual mutations. These are structural tests.
- The scoped validator passed 103 typed pages. The [separate catalog checks](source-generation/promotion/catalog-verification.json) covered the provider index and root log as well as the company page and Stripe log. The same 11 pre-existing PayPal validation findings remain. All 43 targeted tests passed. The full 854-test run retained the same six GitHub registry failures as S41.

Run [verify.py](verify.py) against this local checkpoint before advancing to another round. It checks the pinned inputs, reviews, evidence ownership, links, output hashes, totals and pause state.
