# Stripe S49 replay of webhook classification

26 December 2026 · [Live S49](../../../stripe-campaign-49/report.md) · [Updated rules](../../../../../../rules/psp/stripe.md#webhook-classification) · [Frozen detection](detection.json) · [Results](results.json)

**The updated check caught the original webhook error before independent review.** The first submission was available at 45.45 seconds on the S49 clock. The fixed audit began at 395.74 seconds and the expanded audit at 411.16 seconds. That puts the warning about six minutes ahead of expansion. The corrected submission passed both questions.

**Estimated time saved is 2m 02s to 2m 43s** if the reviewer requests the correction and all three fixed audits pass. The same review schedule with no action on the warning saves no time. The replay reused the existing model results. Only the local checks and reconstruction ran again.

## What changed

The old answer said “Clover+ organization handlers must pass Stripe-Context except on the two automatic fetch methods.” It mentioned thin events earlier in the same answer. The required format was missing from the instruction itself. The original reviewer approved it. The fixed audit identified that overstatement.

The [November 7 capture](../../../../../../raw/stripe-webhooks-2026-11-07.md) shows two different uses of context.

- In the snapshot example, `event.context` selects an account-specific API key (lines 435, 462 and 473).
- In the Clover+ **thin** organization handler, callers supply `Stripe-Context` manually except for `.fetchRelatedObject()` and `.fetchEvent()`, which supply it automatically (lines 516 and 518).

The [classification checker](../../../../../../scripts/stripe_ingest_checks.py) now attaches the specific claim and those passages to the existing review. A statement elsewhere in either answer cannot qualify a separate instruction. The reviewer must address the scope in the decision. Unresolved findings block approval. The reviewer still reads the full capture. Any material audit failure still triggers expansion.

The first development pass also flagged a correct routing note that explicitly compared the two formats. The final check separates that contrast from a shared instruction and recognizes an explicit summary of the two automatic exceptions. [Tests](../../../../../../tests/test_stripe_webhook_context.py) cover both cases. This is a regression test on known wording. Other writing styles and future documentation can still require judgment.

## Speed and coordinator overhead

| S49 schedule | End to end | Captures/min | Classification with audit | Coordinator | Including merge |
| --- | ---: | ---: | ---: | ---: | ---: |
| Original live measurement | 16m 42.7s | 3.89 | 572.0 s | 33.8 s | 87.4 s |
| Same calls and audits, updated checks | 16m 42.7s | 3.89 | 572.0 s | 33.8 s | 87.4 s |
| Earlier correction, full cost in sequence | 14m 40.5s | 4.43 | 449.9 s | 33.8 s | 87.4 s |
| Earlier correction, existing free slot | 13m 59.7s | 4.64 | 409.0 s | 33.8 s | 87.4 s |

The first row is observed. The other rows use the [saved event timeline](../../../stripe-campaign-49/events.jsonl). Elapsed time includes activation, validation and local installation. Coordinator time excludes classification, audits, drafting and merge review. The last column adds the entire merge window. Both measures stay fixed because the check runs within classification. No savings are assumed for drafting, merging, recovery or closing.

- **Local cost.** Across 15 paired runs on all 76 in-memory classification attempts, the old and updated median times were 22.6 and 24.8 ms. The median paired increase was 2.4 ms. The [complete offline run](results.json) took 5.15 seconds including control verification, prior regressions and repeated timings. That duration measures local work only.
- **Cost of repair.** The original classification audit took 186.1 seconds. Retain 15.4 seconds for the three fixed decisions and 0.16 seconds of closing work. Use the saved successful webhook re-audit for the corrected third decision. Charge the full 48.4 seconds for correction and independent review before the audit. The first projection saves 122.1 seconds (12.2%).
- **Available capacity.** From 354.86 seconds to classification close at 395.73 seconds, at least one of ten slots stayed free. Placing the correction there overlaps 40.9 seconds and adds 7.6 seconds to classification. This projection saves 163.0 seconds (16.3%). No existing primary job is displaced. The later fallback to eight and the merge retry are unchanged.
- **Conditions.** The early reviewer must identify the problem, the repair must succeed within the existing budget, and the fixed sample must pass. Both estimates use the original durations as proxies. A changed review prompt could affect timing and decisions. The projected schedules retain 299 of the 362 role attempts. They replace 66 classification audit calls with three, keeping all source reviews and audits. The replay itself preserved every original decision.

## Knowledge quality

| Evidence check | Original S49 | Updated replay |
| --- | ---: | ---: |
| Original webhook overstatement flagged before review | No | Yes |
| Corrected webhook submission flagged | No | No |
| Unrelated new alerts on 64 other first submissions | — | 0 |
| Final classification / source approvals retained | 65 / 61 | 65 / 61 |
| Navigation-only captures | 4 | 4 |
| Independent merge groups | 14 | 14 |
| Final wiki pages matching the approved hashes | 78 | 78 |
| Open captures | 0 | 0 |

[Detection](detect.py) takes only the numbered first submissions and their pinned raw captures as classification inputs. It runs before the [grading step](replay.py) reads the audit findings and corrections. The result singled out the same question and missing format as the independent audit. All 76 classification attempts and 62 source attempts were checked against the original checker. One check changed. Removing the format, account scope, version or either named SDK exception from the corrected claim independently triggered all five warnings.

The [reconstruction](history.py) restored the eight prior pages in memory, reapplied the reviewed contributions, and verified all 78 output hashes. The original S49 verifier passed in a temporary view with its original rules. The [queue check](../../../stripe-campaign-49/queue-closure.json) still matches all 3,965 approved identities. The earlier checks still caught the two S48 NetSuite conflicts, four S47 findings and six S46 merge issues.

The final knowledge is unchanged. The gain is earlier detection. The saved first-attempt outcomes remain 54/65 for classification and 60/61 for drafts. No new query accuracy or latency test was run.

[Validation](validation.json) passed 71 Stripe, 114 ingestion and four wiki validator tests. The full suite ran 935 tests with the same six pre-existing GitHub registry failures as live S49.

## Reproduction

From the repository root at this checkpoint, the first command prints only the original-submission check. The second verifies that result against the frozen file, runs the original verifier with its pinned rules, and recalculates the comparison. Timings vary by machine.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s49-context/detect.py
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s49-context/replay.py
```

The raw files, wiki, progress ledger and S46–S49 controls remained unchanged. No model calls, recollection or publication occurred.
