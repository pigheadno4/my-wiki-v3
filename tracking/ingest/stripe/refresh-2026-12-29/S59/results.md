# Stripe S59 · December 29 refresh

Installed 100 dated source updates on December 30. The first call to last release took **14m 23s**, down from **27m 51s** in [S58](../S58/results.md). The reviewed answers passed **200/200** in both rounds. More S59 source drafts needed changes, while a larger share of combined topics passed on the first review.

## Live comparison

| Observed measure | [S58](../S58/timing.json) | [S59](timing.json) |
| --- | ---: | ---: |
| Raw pages installed | 100 | 100 |
| Earlier drafts reused | 46 | 0 |
| Peak concurrent model calls | 10, then 8 | 10, fallback unused |
| First dispatch through last release | 27m 51s | 14m 23s |
| Raw pages per hour in that window | 215.4 | 417.3 |
| First dispatch through installation, approximately | 28m 26s | 15m 10s |
| Time with at least one active call | 17m 27s | 12m 59s |
| Time with no active calls | 10m 24s (37.3%) | 1m 24s (9.75%) |
| Average simultaneous calls including gaps | 3.99 | 7.82 |
| Completed calls | 230 | 303 |
| Sum of individual call times | 6,667.3 s | 6,749.1 s |
| Source review returns, including repeats | 13 across 12 sources | 29 across 28 sources |
| Combined groups approved on first review | 26/33 (78.8%) | 28/32 (87.5%) |
| Combined review returns, including repeats | 9 | 5 |
| Requested changes listed in those returns | 18 | 16 |
| Final sources with independent approval | 100/100 | 100/100 |
| Approved answers after correction | 200/200 | 200/200 |
| Extra answers audited through the topic route | 14/14 | 6/6 |

S59 took 48.4% less elapsed time in the review window and processed 93.8% more pages per hour. The no-call interval fell by 540.1 seconds, accounting for about two thirds of the elapsed reduction. This interval includes scheduling, verification, waiting and recovery. It omits coordinator work that overlapped model calls. Setup and installation fall outside the review window.

Work overlapped more in S59. The total time summed across individual calls actually rose 1.2%. Drafting grew from 2,472 to 4,345 call-seconds. Combined reviews fell from 1,500 to 394 call-seconds. The rounds differ in draft reuse, subject matter, sample sizes, model response times and transport recovery. The observed speedup cannot be assigned entirely to either rule.

## What was ingested

All remaining jobs had the same priority. The [scope](scope.json) selects the first 100 eligible refreshes in queue order, reached at position 348. Each has one distinct factual source, a pinned prior attachment, the exact canonical URL, two unambiguous catalog entries and at most 155,000 bytes of paired evidence. The remaining entries retain their relative order. This round includes 86 guides and 14 REST references with existing factual summaries.

The [manifest](manifest.json) includes 100 source destinations and 32 primary topics. Of those topics, 19 were missing and now introduce 74 sources. Related guidance also required changes on the [general disputes page](../../../../../wiki/concepts/disputes.md). That page and the Stripe disputes topic went through one combined review. The wiki gained 19 topic pages, with the source inventory unchanged at 2,327.

| December 29 selection | Complete | Remaining |
| --- | ---: | ---: |
| Stripe | 715 | 602 |
| Metronome | 58 | 83 |
| Both providers | 773 | 685 |

## What the two optimizations did

**Check instructions throughout the topic.** Five [early review observations](early-review.json) covered three distinct cases. The proposals distinguish Billing Script coupon configuration from general activation, show the current `refreshed_at` field and matching chart fields, and date the Bacs example without implying a removal of the mandate requirement. The dependency check separately found the older Stripe arbitration claim in the general disputes comparison.

The [combined reviews](topic-reviews.json) covered 40 topic versions in 37 calls, including repeat reviews of the linked page. The decision helper returned 2,582 candidate locations, counting repeated versions, and zero rule-specific advisories. The independent reviewers identified all five returns. The data does not establish automated detection of those issues.

- [Subscriptions](reviews/S0586.json) needed the exception for metered quantity and the matching Customer or Account identifier in two sections.
- [Billing Scripts](reviews/S1153.json) needed the distinction between calculating a quote discount and recalculating for its resulting invoice or subscription.
- [Connect pricing](reviews/S2745.json) required the Standard Connect destination-charge exclusion in the group guide and the strategy caption. Both affected sources received fresh drafts and full answer reviews. S2748 used the authorized fourth attempt.
- [Disputes](reviews/S2970.json) accounted for 11 of 16 requested changes. These included issuer-initiated cases, eligible challenges, manual fees, automatic submission, withdrawal, conditional appeals and which account can act. The third combined review passed.

**Dispatch corrected topics as soon as verified.** Each revised packet was bound to the prior report, approved receipts, output and evidence hashes, review and audit records and local checks. The coordinator admitted all five individually under the shared pool. The first corrected review began while other initial reviews were still running.

| Corrected topic and attempt | Return to verification | Verification to dispatch |
| --- | ---: | ---: |
| Subscriptions 2 | 19.61 s | 0.27 s |
| Billing Scripts 2 | 60.25 s | 0.26 s |
| Disputes 2 | 107.24 s | 0.54 s |
| Platform pricing 2 | 133.87 s | 0.32 s |
| Disputes 3 | 26.77 s | 0.51 s |

The [coordinator record](coordination.json) shows a 60.25-second median from return to verification, including overlapping work and full source rechecks where necessary. The median was 0.32 seconds from verification to dispatch and 0.12 seconds from queue submission to admission. Durations overlap and cannot be added to the wall clock.

An independent Adyen Node entry reached the shared log during review. The log check interrupted completion of six reviews. After confirming the single unrelated insertion, the coordinator preserved it, rebuilt the shared log, and verified all six packets, responses and outputs against their original hashes. The corrected revision key also matched. No review was counted twice. The final reconstruction passed all 32 groups.

## Knowledge checks and next step

Each worker received the complete current and earlier captures. Each independent source review checked the dated chapter, exact quotes, reciprocal topic text and two answers. One initial quote failed the local exact-match check and was corrected before source review. The [review returns](returns.json) include 29 source reports with 39 requested changes. Of the 29 reports, 21 explicitly mention an answer. The three fixed route audits covered dispute categories, application fees and programmatic credit notes. All six answers passed. These are reviewed [answers](answers.md) and route checks. There was no fresh blind retrieval benchmark.

**Keep the ten-job limit with fallback to eight.** The next opportunity is before verification. Have the first draft check that each answer includes the actor, prerequisite, exception and resulting action. For cross-page decisions, explicitly check who can act, in which channel and when the action is unavailable. Test those checks against the saved returns before changing the live rules.

The [verification record](verification.json) covers all 137 installed files, 135 typed pages, two logs, 309 exact quotes, 100 evidence pairs and their diffs, 109 distinct dated links, both catalogs and the Metronome capsule. All 89 Stripe tests passed. The existing 115 repeated index destinations remained unchanged and outside the affected routes. Earlier captures and unrelated work were preserved.

[Approvals](approvals.json) · [Evidence and destinations](provenance.json) · [Event log](events.jsonl) · [Installation hashes](close-plan.json) · [Checks](validation.json)

