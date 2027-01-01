# Stripe S64 · December 29 documentation refresh

On January 1, 2027, S64 installed the [next 100 captures](manifest.json) in the local wiki. **Elapsed time increased 2.3% to 24m 15s. All 200 answers passed after corrections.** The [Stripe queue](../status.json) now has 1,215 confirmed captures and 102 remaining in the original order.

The [97 factual updates](provenance.json) span 21 existing and 68 new source files and 42 concept pages. Local currency, gift cards and invoice tax retained [direct lookup](raw-references.json) after independent coverage review. No raw captures were edited. S65 has not started. No Git commit or publication was performed.

## Live comparison

| Measure | [S63](../S63/results.md) | [S64](timing.json) |
| --- | ---: | ---: |
| Raw captures | 100 | 100 |
| First dispatch to final release | 1,421.5 s | 1,454.7 s |
| Captures per hour | 253.25 | 247.47 |
| First dispatch through installation, approximate | 1,434.6 s | 1,469.2 s |
| Initial routing, drafting, source reviews and audits | 1,171.4 s | 1,056.3 s |
| Transition to combined review | 8.9 s | 18.5 s |
| Combined review and corrections | 241.1 s | 380.0 s |
| First combined wave within that period | 60.1 s | 53.0 s |
| Independent model calls | 398 | 475 |
| Peak / average concurrent calls | 10 / 7.17 | 10 / 7.48 |
| Summed call time | 10,191.8 s | 10,879.2 s |
| Classification and coverage calls | 94 | 184 |
| Factual updates / direct lookups | 98 / 2 | 97 / 3 |
| Factual updates per hour over the whole run | 248.2 | 240.0 |

The [monotonic event ledger](events.jsonl) includes all retries, idle gaps and corrections. Installation time uses the wall clock. Both runs reached ten concurrent model calls. Neither needed fallback to eight. S64 completed all 475 sessions without a transport failure. The [launcher check](launcher.json) followed a local permission failure before the first timed call.

**Where the 33.2 extra seconds went.** Initial work finished 115.1 seconds sooner. The transition added 9.5 seconds and combined review plus corrections added 138.9 seconds. The first combined wave finished sooner despite ten more topics. The delay came after that wave.

The [work mix](throughput.json) changed considerably. S64 included 53 release notes and 47 other guides, with 61 new captures and 39 revisions. S63 had 100 guides, four new and 96 revised. S64 sent 78 captures through independent classification first, up from 37. Summed classification and coverage time rose from 2,207.9 to 4,350.6 seconds. Drafting and source review fell from 7,323.6 to 5,920.3 seconds. These totals overlap across concurrent calls. Different batches cannot isolate the effect of either optimization.

## Coordinator overhead

| Measure | S63 | S64 |
| --- | ---: | ---: |
| No active model call | 41.1 s (2.89%) | 98.0 s (6.73%) |
| Only one or two active calls | 352.0 s | 205.1 s |
| At least one active call | 1,380.4 s | 1,356.8 s |
| Median worker release to reviewer dispatch | 23.7 ms | 23.1 ms |
| 90th percentile release to dispatch | 1,253.9 ms | 44.2 ms |
| Median combined return to verified correction | 70.86 s | 167.16 s |
| Median verified correction to dispatch | 0.443 s | 0.638 s |

[Time without active calls](coordination.json) includes coordination, checks, approvals and waiting. It is already in elapsed time and cannot measure CPU usage. The additional 56.9 seconds of idle time outweighed the 23.6 seconds saved during active intervals. Correction times include dependent model calls and can overlap.

- **Cross-guide corrections.** The longest idle interval was 78.2 seconds from the last initial combined release to the first reopened Radar draft. The coordinator prepared linked evidence, worked out how to invalidate earlier approvals in a shared file and obtained launcher access for the revised work. Three source corrections and two dependent chapters needed fresh review.
- **Shared file.** The [Radar group](reviews/S4259.json) took 356.8 seconds from return to verified resubmission. The merchant correction changed the baseline for the website and delinquency chapters. Both ran again in order. For 130.7 seconds of the combined period, a Radar source job was the only active call. More slots would have remained idle then.
- **Local validator.** Two legacy files lacked a top-level URL. The coordinator initially compared a second guide’s URL to the predecessor’s URL and rejected [S4231](reviews/S4231.json) and [S4260](reviews/S4260.json) before review. Automatic second drafts had already started. The coordinator held acceptance, verified the predecessor’s URL and each chapter’s separate raw identity, tested rejection of an unrelated URL and sent the unchanged second drafts to full review. The [two handoffs](review-flow.json) took 45.0 and 33.3 seconds. Both later received fresh review after combined findings. All failed attempts remain in the totals.

## Both optimizations

1. **Independent chapters on the Account Sessions object.** The [eligibility check](chapter-check.json) found no qualifying S64 capture. S63 had eleven chapters on that file. All six shared S64 files stayed serial within each file, with at most three contributors. The independent chapter path received no live timing test here. The [eight regression tests](section-tests.log) passed.
2. **Checks before retry.** The [audit](quality.json) verified 100 initial reservations, 120 attempt-level heading checks, 118 worker and reviewer pairs, and all recorded returns. No heading collision or placeholder match occurred. Both roles received matching linked evidence on corrections. S4231 received S4230, S4259 received separate GA and preview releases, and S4745 received the November Connection Token object. The URL errors above exposed a separate validation problem.

The existing [early drafting rule](overlap.json) admitted both eligible jobs out of 22 direct assignments. Drafting overlapped routing for 68.4 seconds. This measures simultaneous activity. The [routing report](routing-timing.json) excludes S4071 from classification queue ranks because it went directly to drafting. No call was excluded from elapsed time.

## Knowledge quality

| Review outcome | S63 | S64 |
| --- | ---: | ---: |
| First draft accepted out of factual jobs | 72/98 (73.5%) | 81/97 (83.5%) |
| First combined review accepted | 25/32 (78.1%) | 36/42 (85.7%) |
| Classification returns / separate coverage corrections | 9 / 0 | 11 / 1 |
| Local validation failures before review | 4 | 2 |
| Source returns / individual requests | 26 / 34 | 16 / 19 |
| Combined returns / individual requests | 8 / 13 | 8 / 14 |
| Source chapters reopened after combined review | 3 | 5 |
| Answers approved after corrections | 200/200 | 200/200 |
| Additional independent answer checks | 8/8 | 6/6 |
| Exact quotations verified | 495 | 492 |

First-draft acceptance counts every factual job, including first drafts stopped locally. Of 97 first drafts, 81 passed, 14 were returned by reviewers and two stopped locally. Six of 42 topics required changes and two came back a second time. [Early review](early-review.json) produced 19 edits before combined review. The [final 37 edits](proposed.json) include those changes and their later refinements.

The [answer record](answers.md) contains 194 answers checked in independent factual reviews and six checked in raw coverage review. S4301, S2390 and S2473 received two additional independent checks each. S4594’s invoice tax coverage check caught the omitted `2026-12-16.preview` qualifier. Both answers passed the new coverage check. The two rounds used their own questions. No new blind retrieval or query latency test was run.

### Material changes from combined review

| Review | What changed |
| --- | --- |
| [Checkout and prices](reviews/S3823.json) | Separated Dashboard configuration from launch prerequisites, native Checkout Sessions from Payment Intents and API-only inline pricing from one-time customer-chosen amounts. |
| [Mobile payments](reviews/S4036.json) | Distinguished saving during a payment from iOS saved-method management. |
| [Radar](reviews/S4259.json) | Distinguished the latest-per-type default from the history option, kept the 180-day limit and separated the December preview from GA. The November example remains historical. |
| [Stripe Tax](reviews/S4621.json) | Separated computed location from Accounts v2 capability readiness and explained why a recognized Customers v1 location can still have no tax assessed. |
| [Terminal](reviews/S4661.json) | Dated model availability, retained the unresolved US V660p conflict, qualified token scope and separated reader registration from simulated Bluetooth setup. |
| [Apps on Devices](reviews/S4669.json) | Kept reviewer instructions conditional on review being required. |

[Post-install verification](verification.json) covered 135 file hashes, 133 typed pages, all 39 dated raw pairs and differences, 154 Stripe tests and the Metronome capsule. No affected duplicate route remains. The 65 unrelated duplicate keys were outside scope. [Follow-up checks](follow-up.json) verified queue order, unrelated checklist entries, scoped Git whitespace and all 3,089 added lines against frozen files. The [read-only verifier](validate_round.py) also checked both live ledgers, exact chapter placement, predecessor identities, final answers and linked evidence. Run `python3 -B tracking/ingest/stripe/refresh-2026-12-29/S64/validate_round.py --live` from the repository root while S64 is the latest checkpoint. Omit `--live` after the queue advances.

## Recommended replay before S65

1. Prepare the shared-file dependency order and the relevant versioned companion passages during initial review. When a combined report arrives, identify the first affected chapter and its successors immediately. Use the Radar, pricing and Terminal returns to test that each changed baseline still receives full independent review. Measure the 78.2-second gap and 130.7 seconds of exclusive Radar work separately.
2. Validate legacy files with multiple guides before dispatch. Pin the page URL separately from each guide’s evidence URL, and stop an automatic retry on a coordinator validation mismatch. Test S4231 and S4260 with the actual predecessor and a deliberately unrelated URL. Preserve all 16 source returns, eight combined returns, the invoice coverage correction and all 200 answers.

Keep ten shared jobs with fallback to eight for the next approved round. The remaining 102 captures comprise 66 Stripe.js pages, 35 release notes and one selector.
