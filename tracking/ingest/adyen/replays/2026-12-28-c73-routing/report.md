# Adyen C73 offline replay · December 28, 2026

**All 61 source reports and seven merge returns had a matching early warning for every requested change.** Local checking added 0.46 seconds across 100 guides. Avoiding just the stopped portion of the routing pause could save 5.9 seconds after dispatch. Recovering the entire idle gap could save up to 18.6 seconds under a fixed call schedule. Neither projection assumes fewer retries.

[Item-level results](detection.csv) · [Prompt evidence](scan.json) · [Route verification](placement.json) · [Counts and timings](summary.json) · [Additional warnings](additional.json)

## Speed and coordinator overhead

| Run or scenario | First dispatch to validation | Guides/min | No active call | Preflight to validation |
|---|---:|---:|---:|---:|
| C73 observed | 24m 05.9s | 4.15 | 33.93 s (2.35%) | 25m 25.1s |
| Updated checks, same waits | 24m 05.9s | 4.15 | 33.95 s (2.35%) | 25m 25.6s |
| Remove only the fully stopped interval | 24m 00.0s | 4.17 | 28.05 s (1.95%) | 25m 19.7s |
| Remove the full idle gap around routing | 23m 47.3s | 4.20 | 15.36 s (1.08%) | 25m 07.0s |

The [event trace](../../adyen-campaign-73/events.jsonl) shows a 69.31-second intervention. Other calls were running for 50.72 seconds. The fully drained pool took 5.90 seconds to resume. A further 12.68 seconds passed before the next dispatch, including an audit decision. Recovering that last interval is uncertain. The estimated reductions after dispatch are **0.41%** and **1.28%**. If no wait disappears, the new checks add 0.46 seconds from preflight.

The [schedule calculation](timing.py) preserves every call and retry, peak concurrency of ten, zero fallbacks, and 1,411.95 seconds with at least one active call. No-call time includes necessary coordination and validation. It does not measure all coordinator work. The third draft and review calls for 626, 627 and 628 followed heading-only second returns. They consumed 249.74 summed worker seconds. Overlap prevents subtracting that figure from elapsed time.

### Measured local checks per 100 guides

| Stage | Original logic | Updated logic | Median paired difference |
|---|---:|---:|---:|
| Resolve routes | 16.2 ms | 8.1 ms | -8.1 ms |
| Index dated evidence and prepare cues | 1264.2 ms | 1717.3 ms | +449.3 ms |
| Check 161 submissions | 355.8 ms | 370.9 ms | +15.5 ms |
| Check 25 combined proposals | 12.5 ms | 14.6 ms | +1.9 ms |
| Total | 1649.9 ms | 2104.5 ms | +456.2 ms |

[Eleven paired trials](trials-ns.json) alternated the order on the same in-memory inputs after a warm-up. The final trials ran after the test suite finished to avoid competing with it. Each scan reproduced its expected findings. The control reproduced the original unique-row and generic heading checks, and ran the original prechecks with the new consistency layer disabled. The [archive checks](replay.py) and loading inputs are outside both measurements. Medians by stage need not add up.

The schedule charges the paired difference in submission and combined checks (17.2 ms) serially after dispatch. It charges the entire paired difference from preflight. Worker cues increased from 152 to 266. Actual reading time and model responses to those cues are unknown. Monitor them alongside first-pass approvals in the next live round.

## What the replay tested

The [Adyen rules](../../../../../rules/psp/adyen-ingest.md) now require the coordinator to [resolve existing reciprocal rows](../../../../../scripts/adyen_routes.py) before releasing orders. The checker looks up the exact source entry and its enclosing heading in the frozen concept, including secondary destinations. A mismatch stops the affected handoff. The [consistency checks](../../../../../scripts/adyen_consistency.py) inspect the current chapter, each answer, the dated comparison, carried history, caption and shared definitions separately. The complete original evidence, independent reviews, attempt limits and fixed audits still apply.

The [original round](../../adyen-campaign-73/results.md) covered 100 guides and 200 raw files. This replay used the original 161 source submissions, 25 combined proposals, 350 completed calls and three independent audits. It made no new model calls and changed no live pages. All 2,556 files in the [campaign archive](control-hashes.json) were pinned. The four prior-round guide repairs are outside the timing and grade. The original first-pass questions and every recorded precheck were reproduced. All 161 generated shared warnings equaled their source comparisons.

## Knowledge quality

| Check | Saved C73 | Updated checks on the same attempts |
|---|---:|---:|
| Source reports fully covered by early checks | 0/61 | 61/61 across 53 guides |
| Individual source corrections covered | 0/120 | 120/120 |
| Combined reviews fully covered by early checks | 0/7 | 7/7 |
| Individual combined corrections covered | 0/13 | 13/13 |
| Early source prompts on approved submissions | 1 | 7 |
| Early merge prompts on approved proposals | 0 | 0 |
| Archived approvals, source / combined | 100 / 18 | 100 / 18 retained |
| Stored answers / exact current quotations | 200 / 498 | 200 / 498 retained |
| Independent audit passes | 3/3 | 3/3 retained |

The original independent reviewers found all 133 requests. The original automated precheck raised two flags. The pricing flag concerned an approved passage. The refund flag pointed to the first answer while the reviewer required a correction to the chapter. Neither earned an exact match. The replay matched 132 required source fields and 14 combined passages. Every required field had to fire, including both passages in the recurring-payment actor issue. Removing each of those 146 prompts or moving it to a different field invalidated its match.

The [scoring labels](score.py) were derived from the known review requests. The [scanner](replay.py) runs before scoring and receives no decisions, reviewer comments or labels. The checks were developed on C73, so the figures measure regression coverage on known wording. Different wording can escape a rule. An early warning is a question for a reviewer. This replay provides no new first-pass approval rate, independent judgment of the answers or blind query score. The live first-pass count remains 47/100.

### Where the corrections belonged

| Required source fields | Matches |
|---|---:|
| Current answer / comparison answer | 37 / 21 |
| Current chapter / dated comparison and generated warning | 37 / 12 |
| Carried history | 13 |
| Caption / concept definition / heading | 2 / 1 / 9 |

42 reports required an answer correction and 12 required a history correction. Counts overlap. The [earlier wording counts](../../adyen-campaign-73/review-mentions.json) counted mentions, including correct material discussed for context. Nine returns across five guides concerned the heading. Eight used the word “anchor.” [The other return](../../adyen-campaign-73/attempts/adyen-616/1/reviewer/answer.json) requested placement under Related directly.

Eight of 105 pre-dispatch relationships differed from the generic heading. All eight belonged under Related in the 3D Secure concept. Eleven archived suggestions still used the generic heading, including the final source submissions for 616 and 628. The replay reconstructed all 18 approved outputs from pinned concept baselines and reviewed diffs. All 105 final headings and captions matched exactly. [Independent placement evidence](../../adyen-campaign-73/routing/3ds-final.json) closes those two dependencies. The [approved surcharge definition](../../adyen-campaign-73/merge-review/adyen-surcharging/approved.json) closes the third, guide 721. All other mapped prompts cleared by the approved versions. No approval was reassigned to a hypothetical edit.

The Flutter return URL check requires the field specification in the right SDK section for each date. In guide 644 it locates September line 23640 and December line 27509. A matching example from another platform cannot clear it.

### Additional warnings

The [16 unmatched source prompts](additional.json) include nine on returned submissions and seven on approved submissions. The latter comprise the three combined resolutions above, one redundant warning about pricing in guide 480, and three follow-ups.

1. **Cash App Afterpay, guide 1029.** The [current chapter](../../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-cash-app-afterpay-api-only.md#L26) can sound as if every payment requires reversal. [Line 927](../../../../../raw/adyen/docs/payment-methods/cash-app-afterpay/api-only/2026-12-27.md#L927) makes cancellation optional before capture and requires a refund when returning money after capture. Prioritize this wording.
2. **Alipay+, guide 787.** The [setup paragraph](../../../../../wiki/sources/adyen/source-adyen-docs-payment-methods-alipay-plus.md#L22) names the role without identifying the credential. [Line 67](../../../../../raw/adyen/docs/payment-methods/alipay-plus/2026-12-27.md#L67) assigns it to the API credential. The saved answer already names the credential.
3. **Afterpay, guide 775.** The [first answer](../../adyen-campaign-73/attempts/adyen-775/3/answers.json) states the correct manual-capture prerequisite. [Line 1878](../../../../../raw/adyen/docs/payment-methods/afterpaytouch/api-only/2026-12-27.md#L1878) is included in the preceding citation. Place it next to the prerequisite to remove ambiguity. The following range describes implementation.

These are follow-up recommendations. Preserve the reviewed versions until any corrections receive their own review.

## Verification

The 41 Adyen tests passed, including 12 [new tests](../../../../../tests/test_adyen_consistency.py). The repository suite ran 1,042 tests after the change and 1,030 before it. Both runs had the same six GitHub registry failures. All 122 installed outputs matched their recorded hashes at replay time.

Run with Python 3.12 from the repository root. By default the replay checks the saved timings, inputs, outputs and live hashes without writing. Use `--archive-only` to omit the live installation check if later rounds have changed those pages. Use `--measure` to refresh derived artifacts while C73 is still installed. The checker versions are pinned in the summary.

```sh
python3 -B tracking/ingest/adyen/replays/2026-12-28-c73-routing/replay.py
python3 -B -m unittest discover -s tests -p 'test_adyen*.py'
```
