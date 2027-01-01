# Stripe S63 · December 29 documentation refresh

S63 installed the [next 100 selected captures](manifest.json) on December 31, 2026. **Elapsed time rose 13.7% to 23m 42s while time with no active model call fell 50.4% to 41.1s.** All 200 answers passed after corrections. The [Stripe queue](../status.json) now has 1,115 confirmed and 202 remaining in the original order.

Before S63, [five links were moved and S0631 was rechecked](../repairs/after-S62/report.md). S0631’s chapter and answers stayed unchanged after a separate worker and reviewer verified the same S0633 lines 60–61. The five follow-up calls sit outside both measurements. [Post-install checks](follow-up.json) verified all five placements, that chapter and the linked passage again.

## Live comparison

| Measure | [S62](../S62/results.md) | [S63](timing.json) |
| --- | ---: | ---: |
| Raw captures | 100 | 100 |
| First dispatch to final release | 1,249.7 s | 1,421.5 s |
| Raw captures per hour | 288.1 | 253.3 |
| First dispatch through installation, approximate | 1,311.2 s | 1,434.6 s |
| Initial routing, source work and answer audits | 1,003.6 s | 1,171.4 s |
| Transition to combined review | 3.9 s | 8.9 s |
| Combined reviews and later corrections | 242.2 s | 241.1 s |
| Independent model sessions | 400 | 398 |
| Peak / mean concurrent calls | 10 / 7.30 | 10 / 7.17 |
| Summed call time | 9,123.6 s | 10,191.8 s |
| Classification and coverage calls | 179 | 94 |
| Factual updates / direct lookups | 76 / 24 | 98 / 2 |
| Factual updates per hour over the whole run | 218.9 | 248.2 |
| Current and previous capture bytes | 1,482,369 | 3,204,040 |

The [event clock](events.jsonl) is monotonic. The elapsed window includes every wait, return and retry through final release. The [pool](pool.json) also records UTC wall time, which differed by 0.6 s. The approved shared limit was ten with fallback to eight. Neither round required fallback. The [authorized launcher](launcher.json) passed following a local permission failure before the first timed call.

**Why throughput changed.** [S62](../S62/timing.json) included 59 API references. All S63 captures were classified in the guides and other documentation category, with 96 changes and four new captures. S63 required 22 more factual updates. [Summed classification and coverage time](throughput.json) fell from 4,044.3 to 2,207.9 seconds. Drafting and independent source review rose from 4,632.2 to 7,323.6 seconds. Concurrent durations overlap. Raw throughput fell 12.1% and factual throughput rose 13.4%. The different work mix prevents an estimate of the speedup caused by either optimization alone.

## Coordinator overhead and both optimizations

| Measure | S62 | S63 |
| --- | ---: | ---: |
| First source draft after start | 489.6 s | 198.6 s |
| Drafting overlap with classification | 0 s | 62.8 s |
| No active model call | 82.9 s (6.63%) | 41.1 s (2.89%) |
| Only one or two active calls | 238.6 s | 352.0 s |
| Median worker release to reviewer dispatch | 14.8 ms | 23.7 ms |
| 90th percentile release to dispatch | 20.6 ms | 1,253.9 ms |
| Median combined return to verified correction | 86.69 s | 70.86 s |
| Median verified correction to dispatch | 0.487 s | 0.443 s |

[Coordinator intervals](coordination.json) include checks, repairs and waits. Time without active calls is already inside elapsed time and cannot measure CPU use. The longest such interval was 24.5 seconds before the final Connect correction. At the 90th percentile, preparing a [source handoff](review-flow.json) took 26.2 ms and waiting after readiness took 1.24 s. The latter includes contention for the shared pool.

1. **Verified early drafting.** Of 63 direct assignments, [11 were eligible](early-ready.json). Seven started before the final classification release and eight before the routing freeze. The other assignments waited for routing or capacity. The [recorded overlap](overlap.json) measures concurrent work only. The earlier S62 offline estimate does not establish time saved in S63.
2. **Placement and shared evidence.** All 132 worker attempts received a placement check. Median preparation took 5.0 ms. Verified identical evidence blocks covered 128 full worker and reviewer pairs. Six source links used named sections. The [S2718 correction](reviews/S2718.json) gave both roles the same approved S2661 passages. The coordinator rechecked the assembled and installed sections and case-insensitive chapter names.

**The largest scheduling constraint was one shared file.** Eleven chapters on [Account Sessions](../../../../../wiki/sources/source-stripe-api-account-sessions-object.md) required the previous contributor’s reviewed version. Their individual intervals totaled 856.1 seconds, with just 1.7 seconds between them. The last 203.2 seconds of initial work were exclusive to that file. Adding concurrent slots alone would leave this dependency intact.

## Knowledge quality

| Review outcome | S62 | S63 |
| --- | ---: | ---: |
| First draft accepted out of factual jobs | 66/76 (86.8%) | 72/98 (73.5%) |
| First combined reviews accepted | 20/24 (83.3%) | 25/32 (78.1%) |
| Classification returns | 2 | 9 |
| Source returns / individual requests | 15 / 17 | 26 / 34 |
| Combined returns / individual requests | 4 / 5 | 8 / 13 |
| Approved answers | 200/200 | 200/200 |
| Additional independent answer checks | 6/6 | 8/8 |
| Exact quotes verified | 446 | 495 |

The [answer record](answers.md) contains 196 answers checked in full factual review and four checked in direct coverage review. S2730, S2840, S2859 and S3794 received two additional independent checks each. These results cover reviewed answers to each round’s own questions. No blind retrieval or query latency test was run. S63’s lower first-pass acceptance shows additional rework, even though both rounds passed their final checks.

- The [98 approved updates](provenance.json) touched 55 existing and 20 new sources. Customer tax IDs (S3151) and Obligation payments (S3251) retained direct access to their dated evidence because existing sources already covered the guidance. Both passed coverage without a new factual draft.
- [Early checks](early-review.json) yielded 16 reports from 14 contributors. Twenty-five edits were staged before combined review. [Final changes](proposed.json) covered 33 locations across 11 topics. These include the Indian-IP wallet testing exception, shipping address readback, payout descriptor precedence and the US identity-verification fallback.
- The [eight combined returns](returns.json) affected seven groups. [Full rechecks](topic-reviews.json) distinguished the API version from the SDK version, scoped Express Checkout defaults and Apple Pay options, qualified styling and delayed-payment handling, and separated Checkout completion from payment clearance. Three source chapters were reopened for tax refund reporting, one-time payment method cloning and the precise incompatible Accounts v1 controller settings.
- The wiki preserves two unresolved documentation differences. [Smart Disputes](../../../../../wiki/concepts/stripe-disputes.md) describes submission before versus at the deadline. The [Connect fee guide and configuration chapter](../../../../../wiki/sources/source-stripe-connect-accounts-v2-connected-account-configuration.md) disagree about legacy fee collectors. The captures do not establish precedence or live API behavior.

### Exceptions and recovery

[Guide S2730](reviews/S2730.json) triggered a placeholder check inside “prefill information” on four attempts. Those workers consumed 233.0 summed seconds. Under the [targeted repair allowance](../targeted-repair.json), the fifth wording passed full review, an additional answer audit and combined review. This accounts for the one first draft that did not reach a reviewer. [S3009](amended-headings.json) retried a capitalization-only heading collision before the coordinator stopped acceptance. A distinct guide heading passed fresh drafting and review. The superseded approval was preserved.

[S2980](reviews/S2980.json) retried before the requested earlier Smart Disputes passages were supplied. The reviewer accepted the narrower evidence-preparation claim. The shared page retained timing guidance with [three verified prior captures](disputes-prior.json) and both current captures in combined review. This exposed a gap in recognizing newly requested evidence before an automatic retry. One local catalog rebuild also started while a second source was being corrected. It stopped on the missing approval. A full rebuild after both approvals passed before redispatch.

[Validation](verification.json) covered all 113 installed hashes, 111 typed pages, 96 prior pairs and differences, 147 Stripe tests and the Metronome capsule. The [index adjustment](index-repairs.json) retained the earlier S2807 destination by linking its historical section. No affected duplicate route remains. The 65 unrelated duplicate keys were outside this round. Scoped whitespace checks passed. No raw files or prior approval records were rewritten.

## Before S64

1. Replay the 11 Account Sessions chapters as independent proposed sections against one frozen source. Reassemble in manifest order, recheck every affected dependency and require full combined review. Keep the current serial path when a chapter relies on a predecessor. Measure the 203.2-second interval separately.
2. Test a retry check that stops on missing evidence or ambiguous headings before a new worker starts and gives the exact offending text for local validation failures. Use S2980, S3009, S2730 and the successful S2718 evidence pair as controls. Retain all 26 source returns, eight combined returns and 200 answers for comparison.

S64 remains queued. No Git commit or publication was performed.
