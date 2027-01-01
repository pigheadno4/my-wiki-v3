# Stripe S60 offline replay · December 30, 2026

**All 52 review returns, 200 approved answers and the timeout recovery were verified.** If the coordinator can prepare the 15 independent follow-up reviews one minute earlier, the projected finish moves from **20m 17s to 19m 43s**. The last Issuing review limits the gain to 34.4 seconds under this schedule.

The [Stripe rules](../../../../../rules/psp/stripe.md#test-the-draft-handoff-before-dispatch) now require a preflight through the live handoff formatter and a coordinator queue for independent corrections. The [helper](../../../../../scripts/stripe_review_flow.py) works with the existing review queue and shared pool. This replay used [S60’s original evidence](../../refresh-2026-12-29/S60/results.md) and made zero model calls. No collection, wiki changes, campaign progress, S61 execution or publication occurred.

## Speed and coordination

| Measure | Recorded S60 | Conditional replay with 60 seconds of overlap |
| --- | ---: | ---: |
| First dispatch to final release | 1,217.213 s | 1,182.790 s |
| Pages per hour | 295.76 | 304.37 |
| Time without an active call | 80.813 s (6.64%) | 52.998 s (4.48%) |
| Time with only one or two active calls | 247.423 s | 224.376 s |
| Median return to verified correction | 273.70 s | 213.70 s |
| Median verification to review dispatch | 0.71 s | 0.71 s |
| Timeout as the only active call | 140.09 s | 114.20 s |
| Sum of individual transport times | 8,100.259 s | 8,100.259 s |
| Completed model calls / attempts including timeout | 332 / 333 | 332 / 333 |

Elapsed time falls 2.8% and throughput rises 2.9% in the one-minute scenario. No-call time falls 27.8 seconds. It includes waits and excludes coordinator work that overlaps a call. Return-to-verification includes preparation, other tasks and dependencies. The intervals overlap and cannot be added together to obtain coordinator labor.

### What the projection assumes

The [event replay](timing.py) reproduced the recorded control exactly at zero shift. It keeps every call duration, source and audit start, first combined review, approval delay, verification step, admission wait, fallback and retry. It shifts the complete sequence of eligible edits and their reviews together, preserving spacing, predecessor checks and the single coordinator. It checks the shared pool at admission and release. Setup and installation are outside the role window. The model credits no time savings to avoiding the handoff interruption.

Of 19 corrections, one already overlapped the first review wave. Three depended on six reopened sources and the catalog refresh. Accounts v2, Invoicing and Issuing retain their original starts. The [catalog comparison](catalogs.json) confirms that the remaining 15 reviews used unchanged rows and headings. Subscription invoices link to the November chapter of S3174, which was byte-identical across the December correction.

| Assumed head start on 15 independent corrections | Projected finish | Seconds saved | Seconds with no active call |
| --- | ---: | ---: | ---: |
| 0 s, recorded | 20m 17s | 0 | 80.8 |
| 15 s | 20m 02s | 15.0 | 65.9 |
| 30 s | 19m 47s | 30.0 | 68.3 |
| 60 s | 19m 43s | 34.4 | 53.0 |
| 140 s | 19m 43s | 34.4 | 88.7 |

A minute is a sensitivity case within the 140-second interval when the slow source was the only active call. The log cannot establish how much coordinator attention was available. At 140 seconds, more reviews finish before the catalog becomes ready and leave a longer empty interval. The finish time still depends on Issuing. See the [complete schedules](schedules.json) for every correction, including the 90- and 120-second cases.

### Measured local cost

The [paired timings](measurements.json) cover 11 alternating pairs after warmup. Both sides formatted all 139 submissions and replayed the same 333 transports with local file leases. The control used the recovered S60 formatter and original verified queue. The updated path added the two-case preflight and dependency queue. All model durations in the schedule came from the original run.

| Median local time | Control | Updated |
| --- | ---: | ---: |
| Two-case preflight | — | 0.51 ms |
| Render all 139 handoffs | 324.27 ms | 322.99 ms |
| Run queue and event checks | 95.31 ms | 95.97 ms |
| Total | 418.88 ms | 420.11 ms |

The median paired difference was **+0.25 ms**. This is small relative to timing variation. The median of paired differences can differ from the difference of the two medians.

## Knowledge and recovery checks

| Scope | Result | Evidence |
| --- | ---: | --- |
| Source returns | 33/33 across 30 sources | 55 requests delivered to subsequent drafts, changed submissions and full independent reviews |
| Merge returns | 19/19 across 14 topics | 24 requests bound to the exact reports, correction evidence, new outputs and approvals |
| Standalone answers | 200/200 | Full answer file regenerated exactly, including both questions and grades per source |
| Extra route checks | 6/6 | Three original audit decisions bound to their approved versions |
| Reviewed versions | 51/51 | Reconstructed packet hashes, including all 19 verified revisions and Checkout attempt four |
| Installed outputs | 136/136 | 100 sources, 32 topics and four shared files, with 325 final quotes verified |
| Reviewer handoffs | 139/139 | Exact receipt, answers and check payloads, including all 100 interrupted initial handoffs |

The [return ledger](returns.json) links reports to subsequent versions and approvals. The original [source and merge requests](../../refresh-2026-12-29/S60/returns.json), [answers](../../refresh-2026-12-29/S60/answers.md) and [review decisions](../../refresh-2026-12-29/S60/reviews) remain unchanged. The [verification](quality.json) confirms preservation of reviewer findings. The semantic helpers raised zero automatic findings on S60. There was no fresh factual grading or blind retrieval benchmark.

**Handoff recovery.** The original launcher attempted to add a claim-check mapping and a standalone list. The preflight rejected that failure in a regression test and verified empty and populated results separately. All [rendered review blocks](handoffs.json) matched their archived counterparts. The new preflight detects this integration error before launch. The original work overlapped other calls, so its avoidable wall time remains unknown.

**Timeout recovery.** [S3174](../../refresh-2026-12-29/S60/reviews/S3174.json) reached the 165-second deadline during source review attempt two. The record confirms child reap and process-group exit, about 4.8 ms of cleanup, fallback to eight before release, and one identical-prompt retry lasting 19.52 seconds. The retry requested correction of the invoice status. Draft three received full approval. No partial response was accepted. The event replay found zero excess admissions. A disposable local test also confirmed an unverified cleanup pauses all dispatchers.

## Validation and next live measurement

All 123 Stripe-related tests and eight replay tests passed. The full unit run went from 1,134 to 1,144 tests. The same six GitHub registry failures appeared before and after the change. The failures concern provider registry policy, SDK release profiles and inventory expectations.

The live comparison found 135 matching files. The only later difference was a four-line PayPal SDK logos entry in the shared wiki log. Removing that insertion in memory reproduced the archived log hash. The live entry was preserved.

For the next approved live round, retain ten shared calls with fallback to eight. Record actual handoff readiness, dependency clearance and the time the coordinator starts each eligible correction. Compare those measurements with the projection before assigning a live speedup to the new rules.

Run the following from the repository root to verify the saved results. Ordinary verification requires neither the original temporary workspace nor a model launcher.

```sh
python3 -B tracking/ingest/stripe/replays/2026-12-29-s60/replay.py
python3 -B tracking/ingest/stripe/replays/2026-12-29-s60/test_replay.py
python3 -B -m unittest discover -s tests -p 'test_*stripe*.py'
```

The optional `--measure` flag regenerates local timings and replay outputs. The [control manifest](control.json) pins all 341 S60 files. The [delivery record](delivery.json) preserves checks of the 52 follow-up prompts and six source reopenings against the retained run. [Replay pins](pins.json) cover the updated rules, helper, verification code and machine-readable outputs.

