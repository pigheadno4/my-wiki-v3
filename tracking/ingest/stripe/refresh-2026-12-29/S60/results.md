# Stripe S60 · December 29 refresh

**Installed 100 Stripe updates on December 30.** All 100 sources, 32 combined topics and 200 answers passed after correction. S60 took **20m 17s** from first dispatch to final release, up **41.1%** from [S59](../S59/results.md). Throughput fell **29.1%**. Combined review and corrections accounted for 267 of the extra 355 seconds.

## Live comparison

| Observed measure | [S59](../S59/timing.json) | [S60](timing.json) |
| --- | ---: | ---: |
| Raw pages installed, all freshly drafted | 100 | 100 |
| Current and earlier evidence combined | 2,636,830 bytes | 5,246,240 bytes |
| Peak shared jobs | 10 | 10, then 8 |
| First dispatch through final release | 14m 23s | 20m 17s |
| Pages per hour in that window | 417.3 | 295.8 |
| First dispatch through installation, approximately | 15m 10s | 20m 52s |
| Initial source work and sampled audits | 657.2 s | 736.6 s |
| Transition to combined review | 11.7 s | 19.8 s |
| First combined review through last release, including reopened sources | 193.8 s | 460.8 s |
| Average simultaneous calls | 7.82 | 6.65 |
| Completed model calls | 303 | 332 |
| Sum of call times, including unsuccessful attempts | 6,749.1 s | 8,100.3 s |

The [event log](events.jsonl) counts each transport from dispatch to release. The primary window uses a monotonic clock. It includes waiting, recovery and the draft handoff incident. Setup and installation fall outside it. S60 completed 139 drafts, 139 full source reviews, 51 combined reviews and three two-answer audits. One timeout brought the [transport count](pool.json) to 333.

## Where the coordinator spent time

| Measured interval | [S59](../S59/coordination.json) | [S60](coordination.json) |
| --- | ---: | ---: |
| No active calls | 84.1 s (9.75%) | 80.8 s (6.64%) |
| Just one or two active calls | 80.4 s | 247.4 s |
| Worker release to first review dispatch, median | 0.006 s | 1.146 s |
| Worker release to first review dispatch, 90th percentile | 0.011 s | 27.401 s |
| Combined return to verified correction, median | 60.25 s | 273.70 s |
| Verified correction to review dispatch, median | 0.32 s | 0.71 s |
| Topic preparation before the first call | 2.02 s | 19.57 s |

Periods without a call fell by 3.3 seconds. This measure misses work and waiting that overlap even one call. Return-to-verification includes other tasks, source rechecks and waiting. These intervals overlap across topics and cannot be added together to estimate coordinator labor.

- **Draft handoff.** I combined a mapping of claim checks with a list of standalone findings incorrectly in the launcher. That interrupted the first handoff for each of the 100 sources. I resumed from the saved drafts, checked each hash and delivered the two sets of checks separately to independent reviewers. No first draft needed another model call for this recovery. The [handoff records](early-review.json) cover all 100. The measured delays also include waiting for the shared job pool.
- **Invoice timeout.** The second [S3174 source review](reviews/S3174.json) hit its 165-second deadline. For 140.1 seconds it was the only call running. I left independent corrections waiting during part of that interval. The scheduler verified process cleanup, lowered the limit to eight, and retried the identical prompt in 19.5 seconds. That review caught an invoice-status error. The corrected third draft passed. The 140.1 seconds overlap the correction waits above.
- **Other coordination.** Six sources in three topics needed new drafts and full reviews. The longest gap without any model call lasted 36.3 seconds while I checked the catalog refresh and prepared corrections. Dispatch after verification remained quick for most topics. The two slowest verified corrections waited about 13 seconds for capacity.

## Knowledge quality

| Review outcome | S59 | S60 |
| --- | ---: | ---: |
| Original drafts approved on first submission | 72/100 | 71/100 |
| Source returns including repeats | 29 across 28 sources | 33 across 30 sources |
| Requested source changes | 39 | 55 |
| Source returns explicitly mentioning an answer | 21 | 26 |
| Combined topics passing first review | 28/32 (87.5%) | 18/32 (56.3%) |
| Combined returns including repeats | 5 | 19 |
| Requested changes in those combined returns | 16 | 24 |
| Final independent source approvals | 100/100 | 100/100 |
| Final combined approvals | 32/32 | 32/32 |
| Approved answers | 200/200 | 200/200 |
| Additional checks through the topic route | 6/6 | 6/6 |

S59 had one local quote failure before its first full review. S60 sent all 100 first drafts to independent review. The answer-related counts use a text search for “answer” or “answers” in source returns. The [200 answers](answers.md) were reviewed against the supplied chapters and captures. Extra audits covered payouts, inactive connected accounts and the Payment Element. Both rounds achieved the same final review coverage. These checks do not measure blind search accuracy.

The [returns](returns.json) include corrections with practical consequences. [Invoicing](reviews/S3167.json) now restricts voiding by invoice and payment status. [Issuing](reviews/S3190.json) separates fraud verification from a purchase retry and distinguishes the header table from the quickstart requirement for a decision in the response body. [Checkout](reviews/S2529.json) passed on its authorized fourth review after identifying who may associate a returning customer and making that step optional. [Payouts](reviews/S2688.json) narrows reversals to the documented funding entries, with [both dated passages](payout-proof.json) preserved.

## How the two optimizations performed

1. **Check each answer independently before submission.** Workers and reviewers received both full captures and the standalone instructions. All 139 submissions passed through the helper. Its S59-specific patterns matched zero S60 guides and it raised no automatic findings. The [early topic review](early-review.json) separately recorded 20 observations across 17 sources. There were 46 topic edits before combined review and 64 in the final version. The first-submission results show no measurable improvement in this round.
2. **Prepare evidence during combined review.** The coordinator prepared all [51 topic versions](topic-reviews.json) and indexed 8,998 source and topic line locations counting repeats. Preparation took 4.40 seconds summed across versions, of which 3.53 seconds overlapped the corresponding calls. Attaching evidence to 19 returns took 0.57 seconds in total. All 24 requests received possible text and raw locations. Reviewers found the issues and verified the corrections. Candidate matches alone establish neither detection nor accuracy.

## Scope and integrity

Only eight remaining jobs met the previous narrow selection filter. To fill the requested 100, I kept queue order among eligible distinct owners, included exact primary URLs on shared sources, repaired affected catalog entries and raised the paired evidence ceiling from 155,000 to 300,000 bytes. Ten pairs exceeded the earlier size ceiling. The [selection](scope.json) reached queue position 557 and included 35 shared owners. All skipped entries retain their order. The [manifest](manifest.json) covers 87 guides, 7 Stripe.js references and 6 REST references with existing factual summaries. The larger evidence set, subject mix, integration issue and timeout prevent attributing the elapsed change to either optimization alone.

The wiki retains 2,327 Stripe sources. Two new topics cover [Payment Records](../../../../../wiki/concepts/stripe-payment-records.md) and [Payment Request](../../../../../wiki/concepts/stripe-payment-request.md). I preserved 48 historical routes using links to specific sections and removed one repeated S3261 row under Financial Addresses. The [catalog check](stage-check.json) found zero affected duplicates. The provider index still has 67 unrelated repeated destinations, down from 115.

[Verification](verification.json) passed for 136 installed files, including 134 typed pages and two logs, 325 exact quotes, 105 distinct dated links and 100 pairs of raw captures and diffs. Earlier source bodies and raw lists were preserved. The Stripe-only suite passed 100 tests and the broader suite including collection passed 113. The Metronome capsule and scoped whitespace checks passed. No Git publication or new collection occurred.

| December 29 selection | Complete | Remaining |
| --- | ---: | ---: |
| Stripe | 815 | 502 |
| Metronome | 58 | 83 |
| Both | 873 | 585 |

## Recommendation before S61

Keep ten shared jobs with fallback to eight. First, run a local test of the full draft-to-review handoff using both check formats before the first live dispatch. Second, process returned topics individually while slower source reviews continue. Hold only corrections that depend on the affected source or catalog entry, and repeat the existing evidence, approval and output checks before dispatch and installation. Test both changes on these saved results, including the timeout and all 52 returns, before drawing a speed conclusion.

[Dispatch contract](dispatch-contract.md) · [Approvals](approvals.json) · [Provenance](provenance.json) · [Installed hashes](close-plan.json) · [Validation](validation.json)

