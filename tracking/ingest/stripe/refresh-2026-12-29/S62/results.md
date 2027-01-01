# Stripe S62 · December 29 documentation refresh

S62 completed the [next 100 captures](manifest.json) in the live wiki on December 30, 2026. It took **20m 50s** from the first model dispatch to the last release, **1m 49s longer** than [S61](../S61/results.md). First-pass acceptance improved at both review stages. Both rounds finished with 200 approved answers and six additional independent checks. The next 302 captures remain queued.

## Live results

| Measure | [S61](../S61/timing.json) | [S62](timing.json) |
| --- | ---: | ---: |
| Captures completed | 100 | 100 |
| First dispatch to final release | 1,140.6 s | 1,249.7 s |
| Captures per hour in that window | 315.6 | 288.1 |
| First dispatch through installation, approximate | 1,200.4 s | 1,311.2 s |
| Initial work through source review and audits | 853.0 s | 1,003.6 s |
| Transition to combined review | 21.7 s | 3.9 s |
| Combined review and subsequent corrections | 265.9 s | 242.2 s |
| Peak concurrent calls | 10 | 10 |
| Mean concurrent calls | 8.33 | 7.30 |
| Completed model calls | 405 | 400 |
| Summed call time | 9,500.2 s | 9,123.6 s |
| Classification and coverage calls | 76 | 179 |
| Summed classification and coverage time | 1,413.2 s | 4,044.3 s |
| Summed factual drafting and review time | 6,680.8 s | 4,632.2 s |
| Summed combined review time | 1,334.0 s | 373.2 s |

The main window uses the [monotonic event clock](events.jsonl). It includes all gaps and corrections. Preparation before first dispatch and work after last release are separate. The [pool record](pool.json) uses UTC wall time, which differs by 0.1 s. Summed time counts concurrent calls separately. The shared limit reached ten. Neither run needed fallback to eight. All 400 S62 calls used separate model sessions. The initial [launcher check](launcher-initial.json) found a local permissions problem before the timed run. The [authorized launcher](launcher.json) passed before dispatch.

### Why the live run took longer

S61 contained 100 new guides. S62 compared 92 changed captures to their predecessors and reviewed eight new pages. Primary evidence grew from 1,081,304 to 1,482,369 bytes. S62 had 59 API references and 41 other pages. The earlier isolated pilot's ten mandatory raw-only entries did not determine the disposition of these new IDs.

- **More classification work.** S62 required 68 reviewed route decisions and 32 direct assignments. The [routing decisions](routing-decisions.json) resulted in 16 API references and eight other captures retained for direct lookup. The remaining 43 API references and 33 guides needed factual work. No source worker ran for the 24 [raw references](raw-references.json).
- **Less overlap.** S61 started drafting after 0.2 s, while classification continued. I waited for all S62 routes and the affected index repair to be verified before starting any draft. Classification and coverage ended at 463.3 s, routing froze at 477.9 s and the first draft started at 489.6 s. That 489.6 s includes productive work. The gap after the last coverage release was 26.3 s.
- **A long final correction.** Reviewing the CLI guidance required both the ordinary key guide and the claimable sandbox guide. The first correction supplied the linked passage to the worker alone. The reviewer returned it and the next edit removed the exception. I reopened the source, supplied identical lines 7–29 to both roles, checked the fresh full review and obtained approval of the complete CLI topic. This group's return-to-verification interval was 205.1 s, overlapping other work.

The batch took 9.6% longer while using 4.0% fewer summed call seconds. The workload, route timing and corrections all changed. This comparison cannot isolate the causal effect of either optimization.

## Coordinator work

| Measured interval | [S61](../S61/coordination.json) | [S62](coordination.json) |
| --- | ---: | ---: |
| No active model call | 62.08 s (5.44%) | 82.87 s (6.63%) |
| Exactly one or two calls active | 80.32 s | 238.59 s |
| Worker release to full review, median | 0.008 s | 0.015 s |
| Same interval, 90th percentile | 0.917 s | 0.021 s |
| Combined return to verified revision, median | 111.40 s | 86.69 s |
| Verified revision to dispatch, median | 0.756 s | 0.487 s |

No-call time includes local checks, approval and scheduling waits. It does not measure coordinator CPU use. Return intervals overlap other calls. The S62 revision median covers four returns, versus 19 in S61. All [95 source handoffs](handoffs.json) matched the actual reviewer prompt, including both check formats. The longest handoff took 24.01 s during recovery of the Location formatter. The [review-flow record](review-flow.json) includes the individual timings. The combined queue began with the largest review. Local verification of the four revised groups took 0.79 s in total.

### Both optimizations in this round

1. **Prioritize ambiguous overviews.** The automatic helper produced no exact pattern matches. I identified 14 ambiguous cases and moved 12 earlier in the [classification plan](classification-plan.json). All 14 started within the first 21 classification dispatches. S1292 moved from planned position 39 to actual dispatch 14 and S2556 from 32 to 12. The independent coverage step reversed five of 29 proposed raw routes. Two were in the early manual set. The others were S0589, S0696 and S0868. All five subsequently passed full factual review. The [timing record](routing-timing.json) separates planned order, actual dispatch, verification and source release.
2. **Prepare linked evidence before drafting.** The [automatic check](early-timing.json) took 0.027 s. I also pinned 98 earlier source references across 76 jobs, covering 53 distinct files and 1,073,365 bytes when counted once per job. [Link preparation](linked-setup.json) took 0.202 s. The first worker and reviewer each received the same routing material, verified against their prompts. The specific Checkout line-item rule had no match. The [CLI case](reviews/S2534.json) needed new evidence from a different contributor in this batch and exposed a gap in transferring that evidence on correction.

**Coordinator errors retained in the record.** The first coverage reroute loop reused cached decisions and recorded 497 extra local return transitions. It made no duplicate model calls. The five reversals have distinct audit records. The initial formatter also forced a generic December heading despite the more specific Promotion Codes and Locations decisions. Five source returns across those two jobs concerned placement or related wording. Both now use the specified heading. I retained the third Promotion Code approval and obtained a fresh fourth review after changing the heading. For Locations, the old formatter expected a replacement line. I corrected the formatter, preserved the original local error and rendered the unchanged fourth draft for its first independent review. The CLI evidence issue above is also included in the elapsed time and return counts.

## Knowledge quality

| Review gate | S61 | S62 |
| --- | ---: | ---: |
| First factual draft approved | 79/100 (79.0%) | 66/76 (86.8%) |
| Source returns across all attempts | 22 on 21 captures | 15 on 11 captures |
| First combined review approved | 32/49 (65.3%) | 20/24 (83.3%) |
| Combined returns across all attempts | 19 on 17 groups | 4 on 4 groups |
| Final factual approvals | 100/100 | 76/76 |
| Final combined approvals | 49/49 | 24/24 |
| Reviewed answers | 200/200 | 200/200 |
| Additional independent checks | 6/6 | 6/6 |

S62 also had two classification reviewer returns. [Returned reports](returns.json) retain these separately from the five [coverage reversals](routing-timing.json). The [answer record](answers.md) contains 152 answers reviewed with factual sources and 48 reviewed with raw coverage. S1184, S1015 and S2621 each had two extra answer and route checks. The 446 exact quotes cover 374 factual and 72 raw-only citations. These are final review results on different questions. A blind search or query latency benchmark was outside this run.

[Early topic checks](early-review.json) produced 13 reports on nine captures. Fourteen edits were prepared before combined review. [Final topic changes](proposed.json) cover 16 locations across six topics. All four [combined returns](topic-reviews.json) were resolved and all five requested corrections were rechecked.

| Group | What changed |
| --- | --- |
| [Usage-based billing](reviews/S0094.json) | Distinguished finalized-invoice corrections from the rule for billing adjustments once an invoice has been sent. |
| [Subscriptions](reviews/S0589.json) | Separated Elements from embedded Checkout and distinguished Customers v1 and Accounts v2 invoice preview identifiers. |
| [Promotion codes](reviews/S0211.json) | Described the example by its non-live flag. The example alone does not identify the particular environment. |
| [CLI](reviews/S2532.json) | Distinguished regular Dashboard sandbox keys from temporary claimable sandbox credentials and their replacement after claiming. |

## Installation and next steps

The [installation plan](close-plan.json) covers 40 new and 25 existing sources, 25 concept pages, the Stripe company page and index, and both logs. The two Intent topics shared one review because they use the same physical source. Prior raw attachments and historical bodies were preserved. The [index repair](index-repairs.json) kept one main Confirmation Tokens entry and linked the November row directly to its historical section. There were no conflicting catalog routes in scope. The 66 unrelated duplicate keys were left unchanged.

[Verification](verification.json) passed for all 94 installed hashes, 92 typed wiki files, 92 dated pairs and their diffs, the Metronome capsule and all 133 Stripe tests. The [queue](../status.json) contains 1,015 completed captures and 302 pending. The [provenance](provenance.json) identifies raw-only rows where a factual edit was unnecessary. No S63 work, collection, commit or publication was performed.

Before S63, keep the 10/8 cap and test two changes on the saved results.

1. Allow only independently verified direct assignments with frozen ownership, index checks and no unresolved shared dependencies to draft alongside classification. Preserve the current gate for unresolved routes. Measure how much overlap is actually possible.
2. Validate the chosen section and require identical linked passages for both roles before each correction, including newly attached evidence. Replay the Promotion Codes, Locations and CLI cases. Require the same 15 source reports, four combined returns, five coverage reversals and 200 answers to remain accounted for. Retained findings alone cannot establish fresh detection.
