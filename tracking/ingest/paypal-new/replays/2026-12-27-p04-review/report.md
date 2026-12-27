# P04 replay of shared corrections and linked eligibility evidence

**All 65 saved reports still trigger review. All 126 saved answers retain a passing result after the original follow-up.** Five pairs of reports can share a correction, leaving 60 separate proposals inside the same page queues. The first Venmo order now includes the missing evidence. The replay establishes no live speedup.

## Speed and coordinator overhead

| Measure | [Live P04](../../paypal-new-campaign-04/retrospective.md) | Replay estimate with fixed service times |
|---|---:|---:|
| Activation to installation | 29m 17.75s | 29m 17.78s |
| Guides per minute to installation | 2.1505 | 2.1504 |
| Merge review through installation | 14m 17.71s | 14m 17.74s |
| Time without an active job before installation | 6m 34.21s | 6m 34.24s |
| Seconds without an active job per guide | 6.257 | 6.258 |
| Assisted query batch | 4m 49.89s | 4m 49.94s |
| Activation through close | 34m 53.91s | 34m 53.99s |
| New merge reviews by pass | 17 + 13 + 7 | 17 + 13 + 7 |
| Original reports by pass | 53 + 12 + 0 | 53 + 12 + 0 |
| Page queue entries by pass | 30 + 9 + 0 | 30 + 9 + 0 |
| Individual report proposals versus grouped corrections | 53 + 12 + 0 | 48 + 12 + 0 |
| Query orders including targeted follow-up | 28 | 27 if no follow-up is needed |
| Query attempts including retries | 29 | 28 under that assumption |

The replay holds the [recorded schedule](../../paypal-new-campaign-04/events.jsonl) fixed across the same 63 guides. It preserves the 10-job peak, fallback to eight, 14 approval transfers, retries, all review waits and overlapping query and validation work. It charges the measured incremental local checks serially and credits no unmeasured editing time. Time without active jobs includes waits, checks and coordination. The original page queue could already share some manual editing.

**The first pause accounts for 82% of the time between passes.** Of 298.11 seconds between review passes, 243.61 followed the first 53 reports and 54.50 followed the next 12. Both reports in each pair were available 57.3 seconds before the first pass ended for Payouts and 63.5 seconds before it ended for Vault. The replay credits no savings for that overlap. The five matches reduce the number of separately prepared corrections by 9.4% in the first pass and 7.7% across all passes. The 33 distinct pages, 65 separate decisions and 37 fresh reviews stay the same.

The archive records no editing times for individual claims. As a sensitivity check, allocate the entire first pause equally among 53 reports. If half of five such shares disappeared, the saving would be 11.5 seconds before local overhead and installation would finish in 29m 06.29s. Removing five whole shares would credit 23.0 seconds and give 28m 54.80s. Both assumptions include work that could already be shared or fixed. Use these scenarios only to assess sensitivity to that assumption.

### Measured local costs in milliseconds

| Stage | Original | Updated | Change |
|---|---:|---:|---:|
| Pass 1 | 3.34 | 29.08 | +25.74 |
| Pass 2 | 0.82 | 3.03 | +2.21 |
| Pass 3 | 0.03 | 0.04 | +0.00 |
| Verify and assemble query evidence | 5.94 | 50.70 | +44.76 |
| Load the linked guide inventory once | 0.00 | 1.59 | +1.59 |

Medians of 11 alternating runs after warm-up. Both paths replay the original queue from verified records. The updated path also reconstructs the five coordinator assignments, updates work as responses arrive and validates the saved resolutions. The query comparison verifies the original 27 batches plus the follow-up against 27 batches with first-call evidence. These timings exclude human judgment, model generation, archive verification and regression tests. See the [samples and schedule](results.json).

## What the review still catches

The [ingestion rule](../../../../../rules/psp/paypal-new-ingest.md#prepare-one-correction-for-a-shared-claim) groups only coordinator-confirmed matches on the same page version, statements and scope. The [claim helper](../../../../../scripts/paypal_claim_review.py) retains original instructions and evidence through their pinned report records. It invalidates provisional work when another report arrives. Approval still requires independent review.

| Shared assertion | Required treatment |
|---|---|
| India and Mexico | Preserve the distinction between sending from and sending to these countries. |
| Currency conversion | Distinguish an unavailable conversion from a USD-only restriction. |
| Venmo recipient and wallet fields | Preserve conflicting instructions and distinguish mobile notifications. Also fix Web and DropZone qualifications and the caption in all three destinations. |
| Saving Venmo without purchase | Keep earlier exclusions and the later US scope. Also qualify the off-session matrix. |
| Android vault webhooks | Remove the universal claim in both purchase sections. |

Four pairs had different proposed wording. Two had additional requirements. The [decision ledger](claim-work.json) keeps each original reporter, evidence, proposed wording, disposition, revision and final approval, including dependencies added in later orders.

The [restoration tests](restorations.json) rebuild each pass from the pinned drafts and topics. For each report they withhold just its correction from the next version while applying the other edits. Clean controls require no recheck. All **53 initial and 12 later** cases reopened the expected readers through the existing scope rules. All 47 separate component tests also reopened review. The 65 cases count reports. Multiple reporters can identify the same defect.

All 65 cases blocked when a report or its disposition was removed. The replay rejected 100 reader omissions, five superseded revisions, missing side requirements, unresolved differences, changed pages and stale anchors. All 17 groups have [original approvals](../../paypal-new-campaign-04/merge-review/reconciliation.json). The [original verification](../../paypal-new-campaign-04/verification.json) also confirms 26 amended guides, 315 quote checks and three fixed audits. Fresh reviewer recall remains unmeasured.

## Knowledge quality and query cost

| Assisted checks | Original first delivery | Saved final | Replay with saved answers |
|---|---:|---:|---:|
| Guide and route | 63/63 | 63/63 | 63/63 |
| Detail | 62/63 | 63/63 | 63/63 |
| Total | 125/126 | 126/126 | 126/126 |

The [query rule](../../../../../rules/query-and-synthesis.md#linked-evidence-for-eligibility-and-restrictions) checks dated supporting guides before answering. The [router](../../../../../scripts/paypal_query_evidence.py) found all four guides and four raw files from the saved position 56 follow-up. The [primary Venmo guide](../../../../../raw/paypal-new/payouts/use-payouts/venmo-2026-12-26.md) establishes US availability. The [Payouts overview at line 40](../../../../../raw/paypal-new/payouts/use-payouts/overview-2026-12-26.md#L40) establishes USD exclusivity. Missing, ambiguous, stale, wrong-date and wrong-owner evidence failed automatic routing.

The [question ledger](queries.json) keeps the first failure and maps only its detail answer to the verified follow-up. Its two questions, primary inputs and eight evidence hashes match that order. The other 125 outcomes come from the original responses. No fresh answer was generated. A 126/126 first-call result remains untested.

- Supporting links appeared for 21 guides. After deduplication, 11 of 27 batches gain 38 file attachments. The added evidence falls from 763,753 to 463,105 bytes.
- First orders rise from 1,501,239 to 1,964,344 bytes of full evidence, up 30.8%. Even if the 88,340-byte follow-up disappears, total evidence grows by 374,765 bytes or 23.6%. These counts exclude prompts, indexes, metadata and model outputs.
- The original follow-up occupied one job for 45.76 seconds, fully inside the retry for positions 13–15. Omitting it frees capacity and saves **zero batch seconds** at fixed service times. Larger inputs may change latency or require splitting a future batch.

**Keep separate decisions for every report.** On the next comparable run, time preparation and reconciliation per shared claim and record query input size, first-answer grades and latency. Prioritize reducing avoidable evidence expansion while retaining every material restriction. Increasing concurrency would leave the long between-pass waits untouched.

## Reproduce the offline checks

From the repository root run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p04-review/replay.py`. The [replay](replay.py) verifies all 2,030 archived files against the [control manifest](control/pins.json) before and after. The original verifier runs in a temporary view with the pinned [ingestion profile](control/paypal-new-ingest.before.md) and [query rules](control/query-and-synthesis.before.md). It checks 81 installed files directly and reconstructs the exact installation hash of the shared log beneath newer entries. The live wiki, newer log entries and archived P04 files are unchanged by the replay.

[Validation](validation.json) records 38 passing focused tests. The full suite grew from 975 to 981 tests with the same six GitHub registry failures. The replay checks the recorded validation evidence separately from those test runs. No collection, model calls, live installation or publication ran.
