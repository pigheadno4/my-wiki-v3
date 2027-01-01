# Stripe S62 offline replay

**Starting verified drafts while classification finishes could save 40.7 seconds on these 100 captures.** The replay preserved all 15 source returns, four combined returns and 200 approved answers. The new placement and evidence checks flagged six of the 15 source returns. Independent review remains necessary for the other nine and for the four combined judgments.

I updated the [Stripe procedure](../../../../../rules/psp/stripe.md#start-verified-direct-assignments-during-classification), the [shared workflow](../../../../../rules/ingest.md#parallel-source-drafting-and-review) and [worker and reviewer instructions](../../../../../rules/ingest-roles.md). The [coordinator helper](../../../../../scripts/stripe_draft_preflight.py) checks eligibility, placement and the evidence shared by both roles. This replay used the [recorded S62 run](../../refresh-2026-12-29/S62/results.md). It made no new model calls, live wiki edits or queue changes. S63 has not started.

## Speed and coordinator overhead

| Measure | Recorded S62 | Projected with overlap |
| --- | ---: | ---: |
| First dispatch to last release | 1,249.676 s | 1,208.940 s |
| Pages per hour during that window | 288.07 | 297.78 |
| First draft starts | 489.64 s | 411.25 s |
| Drafting or source review concurrent with classification | 0 s | 52.09 s |
| Initial work through sources and audits | 1,003.61 s | 962.88 s |
| Combined review including corrections | 242.15 s | 242.15 s |
| No active model call | 82.87 s (6.63%) | 56.58 s (4.68%) |
| Only one or two calls active | 238.59 s | 238.05 s |
| Mean concurrent calls | 7.30 | 7.55 |
| Median worker release to review dispatch | 14.8 ms | 14.8 ms |
| Same interval, 90th percentile | 20.6 ms | 20.6 ms |
| Median combined return to verified revision | 86.69 s | 86.69 s |
| Median revision verification to dispatch | 0.487 s | 0.487 s |
| Calls / peak active | 400 / 10 | 400 / 10 |
| Sum of individual call durations | 9,123.582 s | 9,123.582 s |

The estimate gives **3.26% less elapsed time, 3.37% more throughput and 31.73% less time with no active call**. The 26.29-second gap after classification is covered by work on verified sources. The no-call measure includes checks and waits. It cannot measure coordinator CPU time, and it is already included in elapsed time. The long periods with only one or two calls active barely change.

### How much overlap was available

Of 32 direct assignments, 13 qualified across ten physical source files. Three required a predecessor on the same file. Seventeen were held because of shared unresolved dependencies. Two query variants, S1184 and S1185, lacked an exact ownership match. All 68 review-first assignments kept their original classification steps.

The [model](timing.py) reconstructs every dispatch and release in the control within one microsecond. It keeps 180 routing and raw-audit calls fixed, protects slots for unfinished classification chains and reserves capacity for the two factual audit jobs. While the queue drains, only eligible destinations can take a free slot. It uses the recorded order of source openings and their scheduling delays, preserving the order of contributors and the waits within each physical destination. It does not use faster predicted jobs to select a destination.

Eight destinations open before classification ends at 463.34 seconds. Two successors also start in that interval, for ten draft starts in total. Two more destinations open before the original source gate. All 39 calls from the late placement rechecks through combined review move together. Every retry and the 205.1-second CLI correction interval remain in the estimate. The estimate assumes the same service times and no new hold, drift or audit expansion. Setup and installation are outside the timed window. S62 did not trigger fallback to eight. The local tests cover admission at the lower cap.

| [Scheduling sensitivity](schedules.json) | Projected elapsed | Saved |
| --- | ---: | ---: |
| Release two slots early, reuse them as they free up | 1,236.3 s | 13.4 s |
| Release four slots early | 1,221.3 s | 28.4 s |
| Use all eligible spare slots, up to eight during classification | 1,208.9 s | 40.7 s |
| Delay early slots by ten seconds | 1,212.0 s | 37.7 s |
| Add one second to the first worker and reviewer for all 13 eligible jobs | 1,206.4 s | 43.3 s |

A longer call can change which destination receives the next slot and which finishes last. The final row illustrates this sensitivity. It does not predict a benefit from deliberately slowing a call.

### Measured local cost

After warmup, [11 alternating pairs](measurements.json) regenerated the original capture checks and 95 handoffs. Median local time was **212.8 ms** for the original checks and **293.5 ms** with the new checks. The median paired increase was **80.6 ms**. Checking eligibility took 19.2 ms and reconstructing placement and evidence took 61.9 ms. These are measurements for one offline pass over the batch using local raw files and in-memory snapshots. They exclude archive loading, model calls, repeated live checks and installation. The projected schedule gives no time credit for any prevented return.

## Knowledge quality

| Saved evidence | Recorded | Verified in replay |
| --- | ---: | ---: |
| Captures and routes | 100 | 100 |
| Source returns / individual requests | 15 / 17 | 15 / 17 |
| Combined returns / individual requests | 4 / 5 | 4 / 5 |
| Classification returns | 2 | 2 |
| Raw-only decisions reversed after coverage review | 5 | 5 |
| Source attempts and full handoffs | 95 | 95 |
| Combined groups / versions | 24 / 28 | 24 / 28 |
| Answers backed by a dated source | 152 | 152 |
| Answers backed by direct raw lookup | 48 | 48 |
| Extra independent answer checks | 6 | 6 |
| Final quotations matched to numbered lines | 446 | 446 |
| Installed file hashes | 94 | 94 |

The [return ledger](returns.json) ties each rejection and every requested change to the next handoff, recheck and final approval. It keeps S0868's unchanged, rejected retry and the subsequent formatter recovery visible. Checks of the final wording for all 19 reports used the known issues after the fact. The combined checks covered finalized invoices sent to customers, the scope of `livemode=false`, embedded Checkout versus Elements and the Accounts v2 preview identifier, and temporary versus regular sandbox keys.

The [answer hashes](answers.json) come from reconstructing the [original answer book](../../refresh-2026-12-29/S62/answers.md) byte for byte from the manifest, 76 source approvals and 24 direct-lookup approvals. All 200 retain their original passing judgments. The six fixed checks were additional reviews of those answers. The replay verified the five coverage reversals for S0589, S0696, S0868, S1292 and S2556. It checked 92 dated pairs and their diffs, eight new captures and 123 scoped routes after replaying the S0202 index repair. There were zero scoped catalog conflicts. The 66 unrelated duplicate keys remained outside scope.

### What the new checks actually flagged

The [placement and evidence log](preflight.json) separates pre-draft routing instructions from later rejection records. S62 had no structured placement field, so this replay inferred proposed sections from the earlier classification wording and pinned headings. Future rounds require an explicit coordinator decision. The [quality summary](quality.json) distinguishes mechanical signals from retained findings.

- **Five source returns involved section placement.** Both early S0633 attempts specified the general dated section instead of Promotion Codes. The check also caught the third, temporarily approved version before its replacement. The first three S0868 attempts missed Locations. The final versions of both links appear in the requested sections. A section mismatch alone does not detect every requested wording change.
- **One source return involved a missing reviewer passage.** For S2534 attempt two the worker alone received part of S2582. Attempt three omitted it from both roles. Attempt four gave lines 7–29 to both roles and repeated a shorter copy for the worker. The replay prepared one shared block with the complete scope and prerequisites on each applicable attempt.
- **Nine source returns required factual review.** These include fee conditions, the double-credit warning and the historical iOS wording. The new checks do not independently detect these errors or the four combined findings. No fresh answer grading was performed.

### Before S63

I recommend keeping ten shared calls with fallback to eight. Resolve these placement and evidence findings separately from any new ingestion. No factual answer changed in the replay.

| Existing S62 item | Follow-up |
| --- | --- |
| S0687 · Reserve Holds | Confirm the [Reserve Hold section](../../../../../wiki/concepts/stripe-reserves.md#reserve-hold). |
| S0867 · List all Locations | Confirm [Locations](../../../../../wiki/concepts/stripe-terminal.md#locations). |
| S0884 · List all Readers | Confirm [Fleet Management](../../../../../wiki/concepts/stripe-terminal.md#fleet-management). |
| S2556 · Plugin Stripe pay and S2578 · projects upgrade | Confirm [Checkout-Relevant Workflows](../../../../../wiki/concepts/stripe-cli.md#checkout-relevant-workflows). |
| S0631 · Create a promotion code | The correction went to review without S0633 lines 60–61. Both roles should receive the same evidence. The final answer limits its claim to the observed flag, consistent with the [object definition](../../../../../raw/stripe-api-promotion-codes-object-2026-12-29.md#L60-L61). |

The five links work under the general December section. The earlier wording points to more specific sections. These are navigation findings, separate from the 200 answer checks. A fresh independent check of S0631 with the matching passage would close the evidence gap.

## Reproduction and tests

Run from the repository root with Python 3.12. The first command verifies the saved outputs against the original records, archived inputs and [pins](pins.json). The second also checks the current 94 files, rule versions and unchanged queue. Use the first command alone once later rounds have changed the installed files. Add `--measure` for fresh local timings.

```sh
d=tracking/ingest/stripe/replays/2026-12-29-s62
python3 -B "$d/replay.py"
python3 -B "$d/replay.py" --live
python3 -B "$d/test_replay.py"
python3 -B -m unittest discover -s tests -p 'test_*stripe*.py'
```

All 13 [replay tests](test_replay.py) and 147 Stripe tests passed, including 14 [new helper tests](../../../../../tests/test_stripe_draft_preflight.py). The full repository suite had the same six `test_github_registry` failures before and after the update, across 1,154 and 1,168 tests respectively. The replay preserves the original [control](control.json) and uses its own archived wiki baselines, review packets and linked prompts. No private run directory is needed to verify it.
