# Stripe S61 · December 29 refresh

**Installed 100 new Stripe guides on December 30, 2026.** All 100 sources, 49 combined topics and 200 reviewed answers passed after correction. The [live S60 run](../S60/results.md) took 20m 17s. S61 took 19m 01s, a reduction of 76.6 seconds. Throughput rose 6.7% while summed model time rose 17.3%.

## What changed between rounds

The queue had too few exact-URL revisions with a prior factual owner to repeat S60’s selection. S61 used 100 eligible new operational guides in [remaining shortlist order](scope.json). Thirteen other new guides with possible earlier owners, plus revisions and API references, kept their positions in the pending queue. The five same-title comparisons included in S61 passed an additional scope audit. No REST reference was promoted.

The two workloads differ substantially. The new guides contained 1,081,304 primary evidence bytes. S60 reviewed 5,246,240 bytes across current and prior captures. These totals exclude additional routing evidence, topic context and prompts. S61 had 17 more combined topics, 76 additional classification and coverage calls, and no timeout. S60 spent 140.1 seconds with its timing-out review as the only active call. The observed improvement cannot be attributed entirely to the two rule changes.

| Measured interval or count | [S60](../S60/timing.json) | [S61](timing.json) |
| --- | ---: | ---: |
| Raw pages installed | 100 | 100 |
| First dispatch to final release | 1,217.2 s | 1,140.6 s |
| Pages per hour in that window | 295.8 | 315.6 |
| First dispatch through installation, approximately | 1,251.5 s | 1,200.4 s |
| Initial source work, classification and audits | 736.6 s | 853.0 s |
| Transition to combined review | 19.8 s | 21.7 s |
| Combined reviews and all subsequent corrections | 460.8 s | 265.9 s |
| Concurrency | 10 then 8 | 10 throughout, fallback unused |
| Mean simultaneous calls | 6.65 | 8.33 |
| Completed model calls | 332 | 405 |
| Summed call time including retries | 8,100.3 s | 9,500.2 s |

The [event log](events.jsonl) records all transports. The main interval uses a monotonic clock and includes gaps, rechecks and coordinator restarts. Setup and installation are outside that window. Through-install timing uses a UTC installation timestamp rounded to seconds. Summed call time counts simultaneous calls separately. It is a measure of work, not a price estimate.

## Coordinator and handoff

| Observed overhead indicator | [S60](../S60/coordination.json) | [S61](coordination.json) |
| --- | ---: | ---: |
| No model call active | 80.81 s (6.64%) | 62.08 s (5.44%) |
| Only one or two calls active | 247.42 s | 80.32 s |
| Worker release to full review dispatch, median | 1.146 s | 0.008 s |
| Same interval, 90th percentile | 27.401 s | 0.917 s |
| Combined return to verified revision, median | 273.70 s | 111.40 s |
| Same interval, 90th percentile | 383.95 s | 208.46 s |
| Verified revision to dispatch, median | 0.714 s | 0.756 s |
| Same interval, 90th percentile | 12.668 s | 5.565 s |

These intervals include waiting and overlapping work. No-call time measures gaps in model activity. It cannot isolate coordinator CPU time.

**Handoff.** Both [preflight probes](handoff-preflight.json) passed at launch and during rechecks. All 129 full source-review handoffs were reconstructed and verified against the exact reviewer inputs. Both check formats, the receipt and both answers survived every handoff. No mechanical handoff recovery was needed. Median release-to-ready time was 3.9 ms. The [standalone checker](early-review.json) produced no specific alerts on this set. Independent reviewers still found consequential omissions.

**Corrections.** All 19 returned combined reports, covering 24 requests, were bound to the reviewed version and its dependencies. Seven sources received a new full review. Fourteen of 19 corrected combined reviews started while unrelated source corrections or reviews were running. The [handoff and correction records](review-flow.json) separate source dependencies from local checks and dispatch waits. The review queue retained all 44 approved groups when the coordinator restarted to incorporate the linked Checkout evidence. The 38.26-second no-call interval around that restart was the longest gap. A local verification script initially used its file reader before initialization. It was fixed and the full staged check passed before installation.

## Knowledge quality

| Check | S60 | S61 |
| --- | ---: | ---: |
| First source reviews accepted | 71/100 | 79/100 |
| Source returns across all attempts | 33 on 30 sources | 22 on 21 sources |
| Combined topics approved on first review | 18/32 (56.3%) | 32/49 (65.3%) |
| Combined returns across all attempts | 19 on 14 topics | 19 on 17 topics |
| Final full source approvals | 100/100 | 100/100 |
| Final combined approvals | 32/32 | 49/49 |
| Answers approved against the evidence | 200/200 | 200/200 |
| Additional independent answer and route checks | 6/6 | 6/6 |

The [answers](answers.md) are two evidence-grounded answers per source. The separate sample covered S3995, S3991 and S5012. These are review results. A blind search or query latency benchmark would require a separate run. The 30 [classification checks](routing-decisions.json) had three reviewer returns in addition to the source and merge counts. The initial drafts, [returned reports](returns.json), [combined versions](topic-reviews.json) and final approvals are retained.

- The [Retention overview](reviews/S1140.json) initially appeared redundant. A comparison with the complete prior sources found gaps on custom cancellation reasons for offer targeting and the migration preview label. A second classification and full independent source review supported a new source.
- Three [Treasury assignments](effective-order.json) moved from business-owned funds to connected-account platforms. The [original order](manifest.json) and individual amendments retain the rejected routes.
- The [Smart Disputes review](reviews/S2974.json) preserved the difference between submission before the deadline and submission at the deadline. The new guide, two earlier source routes and the topic now direct readers to that distinction. The [React Native review](reviews/S3989.json) kept the Shipping Address Element disagreement visible in both affected guides.
- The [Checkout review](reviews/S3795.json) reconciled an add-on example with the full-array update requirement. The [bank review](reviews/S4258.json) qualified the general manual-review rule for the private preview.

## Installation and next step

[Verification](verification.json) matched all 155 installed files to the [approved hashes](close-plan.json). These comprise 100 new sources, 49 topics including eight new ones, two existing source navigation warnings, the Stripe company page, provider index and two logs. All 499 quotations matched their raw lines. Validation covered 153 typed pages, the Metronome capsule, whitespace and 123 Stripe-related regression tests. No affected catalog entry was duplicated or missing. The 67 pre-existing unrelated duplicate groups remain outside this round.

The [Stripe queue](../status.json) now has 915 confirmed and 402 pending. Metronome remains at 58 confirmed and 83 pending. No collection, publication or further round ran.

For the next round, prepare the strongest existing coverage and linked references at routing time. Prioritize ambiguous overviews at the front of the queue. This would test whether the Retention reclassification and the longest Checkout-related idle gap can be reduced. Keep full independent review and the current concurrency limit while measuring the extra model work.
