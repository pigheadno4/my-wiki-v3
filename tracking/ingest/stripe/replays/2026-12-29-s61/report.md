# Stripe S61 offline replay · December 30, 2026

**Prioritizing Retention and starting its coverage audit earlier could save 32 seconds on this 100-page round.** Keeping the audit at its original time instead costs about five seconds. The new evidence check found the three prior Retention guides and both Checkout references before consulting the saved decisions.

The [updated rules](../../../../../rules/psp/stripe.md#prioritize-ambiguous-overviews-during-classification) and [routing helper](../../../../../scripts/stripe_routing_evidence.py) apply to approved parallel refreshes. This replay reused [S61](../../refresh-2026-12-29/S61/results.md) with no new model calls, ingestion, publication or S62 launch.

## Speed and coordinator overhead

| Measure | Recorded S61 | Modeled earlier priority |
| --- | ---: | ---: |
| First dispatch to last release | 1,140.592 s | 1,108.625 s |
| Pages per hour | 315.63 | 324.73 |
| Initial sources and audits | 853.015 s | 821.048 s |
| Time with no call active | 62.08 s | 62.07 s |
| Time with only one or two calls active | 80.32 s | 34.31 s |
| Median worker release to full review dispatch | 0.008 s | 0.831 s |
| Same interval, 90th percentile | 0.917 s | 4.820 s |
| Median combined return to verified revision | 111.40 s | 111.40 s |
| Median verification to combined review dispatch | 0.756 s | 0.756 s |
| Sum of individual call durations | 9,500.226 s | 9,500.226 s |
| Calls / peak active | 405 / 10 | 405 / 10 |

The model projects **2.8% less elapsed time and 2.9% more throughput**. Finishing the last source sooner accounts for the gain. No-call time barely changes and review handoffs get slower under contention. Gaps and handoff times include waiting. They cannot be added together as coordinator labor. The model preserves all 19 combined corrections, including the 14 dispatched during independent source rechecks. It gives no credit for preventing the 38.26-second gap around the Checkout restart.

### What changes the estimate

The [event model](timing.py) reproduced all 405 recorded dispatch and release times within one microsecond using the original order. It assigns the original opening times as lower bounds, changing only which eligible classification takes each slot. It keeps the three sampled jobs, five ownership checks and direct source slots fixed in the order. It retains every same-job wait, the three Treasury route dependencies, reviewer and retry priority and the pool limit of ten. Fallback to eight was never triggered in S61. All 82 calls after the source phase move together with the original transition and correction delays. Setup and installation are outside the window.

| Assumption | Predicted elapsed | Seconds saved |
| --- | ---: | ---: |
| Earlier classification and audit, recorded call lengths | 1,108.6 s | 32.0 |
| Two extra seconds on each of four first calls | 1,107.9 s | 32.7 |
| Five extra seconds each | 1,111.1 s | 29.5 |
| Ten extra seconds each | 1,112.1 s | 28.5 |
| Earlier classification, audit held until original opening | 1,145.2 s | −4.6 |

The [schedules](schedules.json) vary with the order in which slots free up. A slightly longer call can change which job finishes last. These are sensitivity tests, with no measured change in model latency. In the main case S1140 moves from 87th to 23rd overall and from 23rd to sixth among classification jobs. The coverage audit starts at 260.7 instead of 721.5 seconds. The source finishes at 397.5 instead of 853.0 seconds. S3786 then finishes last.

### Measured local cost

[Eleven alternating pairs](measurements.json) after warmup regenerated the existing checks on 100 pinned captures and topics. The median was **72.6 ms** with the original checks and **114.8 ms** with early routing. The median paired increase was **42.5 ms**. Preparation took 29.9 ms, rechecking the two packets before each first role's dispatch and acceptance took 13.0 ms, and priority ordering took 0.03 ms. These local measurements use in-memory wiki snapshots and local raw files. They exclude model work and the one-time archive export.

The two packets add 12,057 and 3,566 UTF-8 bytes per first recipient. Sending each once to a worker and reviewer adds 31,246 bytes in those calls, roughly 0.14% of S61's recorded prompt bytes. Actual token and timing effects require a live round.

## Knowledge quality

| Archived check | Verified result |
| --- | --- |
| Source returns | 22/22 reports on 21 sources, 31 requested changes |
| Combined returns | 19/19 reports on 17 topics, 24 requested changes |
| Classification | 30 final decisions, three returns, five ownership audits and one raw-reference reversal |
| Source review | 129 full handoffs, seven reopened sources and 100 final approvals |
| Combined review | 68 reviewed versions and 49 final approvals |
| Answers | 200/200 reproduced with their original grades, including six separately audited answers |
| Evidence | 499 exact quotations, three route amendments and 155 installation hashes |

The [return ledger](returns.json) connects the received requests to subsequent prompts, changed submissions, rechecks and approvals. The [answer hashes](answers.json) come from regenerating the [complete answer file](../../refresh-2026-12-29/S61/answers.md) with both questions and their routes. All historical approvals are reused. No fresh independent grading or search benchmark ran.

### What surfaced earlier

- **Retention S1140.** The first decision classified the overview as redundant. The helper marked [lines 20 and 29](../../../../../raw/stripe-billing-retention-2026-12-29.md#L20) for comparison and selected all three prior owners by URL and topic link. The [saved auditor](../../refresh-2026-12-29/S61/reviews/S1140.json) found the migration-specific private preview and custom cancellation reasons for targeting were missing. Both statements remain attached to the reviewed source.
- **Checkout S3795.** The [December update example](../../../../../raw/stripe-payments-checkout-dynamically-update-amounts-2026-12-29.md#L181) sends only the additional item. The helper tied the operation to the [November API reference](../../../../../raw/stripe-api-checkout-sessions-update-2026-11-07.md#L114) and the [dated guide](../../../../../raw/stripe-payments-advanced-dynamically-update-line-items-2026-11-07.md#L142). The two selected passages contain all 13 original comparison lines, including full-array replacement and removal through omission. The original correction and independent reviews remain in the replay.

These two checks were designed after seeing S61. [Discovery](evidence.json) used the original manifest, classification plan, raw captures and frozen prior owners before scoring against the saved reports. The results demonstrate earlier evidence retrieval on known cases. They do not establish independent detection of all 41 returns or predict accuracy on unseen pages. The automated update check covers a narrow Checkout operation. Ordinary topic review remains necessary.

## Verification and next round

All 133 Stripe tests and nine replay tests passed. The full suite had the same six GitHub registry failures before and after, with 1,144 and 1,154 tests respectively. All 155 files matched at export. A subsequent PayPal entry appeared above S61 in the shared log. The follow-up check matched the other 154 files directly and verified the complete original log hash after excluding only newer entries in memory. No log entry was edited.

Run `python3 -B tracking/ingest/stripe/replays/2026-12-29-s61/replay.py` to reproduce the [checks](quality.json) using the archived controls and repository evidence. Add `--check-live` while the installation is current. The separate `test_replay.py` exercises missing calls, evidence, requests, changed answers, packet substitutions and log drift. Use `--measure` only to refresh local timing results.

For S62, keep the ten-job limit and fallback to eight. Track eligibility to audit dispatch, worker-to-review delay, evidence bytes and time spent waiting for linked sources. An earlier queue position helps only when the coverage comparison can also run earlier.
