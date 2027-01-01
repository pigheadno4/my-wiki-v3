# PayPal P02 replay before the next round

**All [48 original merge reports](cases.md) remained covered. The replay found no elapsed speedup.** The two checks located 19 passages for review and supplied the missing evidence behind four reports. The other 25 reports depended on independent review. With observed service times, the revised schedule took an estimated 3.5 seconds longer. Three possible earlier approvals would save 121 seconds of reviewer work in parallel.

The [updated PayPal rules](../../../../../rules/psp/paypal-new-ingest.md) put two checks in the coordinator's [preparation code](../../../../../scripts/paypal_merge_preflight.py). Compare existing concept claims with the dated evidence before review and refresh those comparisons after edits. Complete each affected reviewer's evidence when corrections introduce or change a comparison. Both checks keep full independent review and the five earlier controls.

## Speed and coordinator overhead

| Measure | [P02 observed](../../paypal-new-campaign-02/retrospective.md) | Both checks, all reviews | Both checks, three earlier approvals |
| --- | ---: | ---: | ---: |
| Activation through installation | 18m 49.8s | 18m 53.3s | 18m 53.3s |
| Inputs per minute through installation | 2.55 | 2.54 | 2.54 |
| Merge review through installation | 511.7s | 515.2s | 515.2s |
| Initial and follow-up reviews | 11 + 20 | 11 + 20 | 11 + 17 |
| Occupied merge reviewer time | 1,809.7s | 1,809.7s | 1,689.0s |
| No active call before installation | 193.3s | 193.3s | 193.3s |
| No active call during merge and install | 183.9s | 183.9s | 183.9s |
| Activation through close | 26m 56.4s | 26m 59.8s | 26m 59.8s |
| Merge input volume, decimal MB | 20.13 | 24.24 | 22.45 |

The last two columns are estimates. The [schedule](results.json) reproduces all 31 logged admissions, holds each group's service duration and the coordinator gaps by rank fixed, and admits the largest ready input first. It retains the six rate-limit retries, actual reduction from ten jobs to eight, four pass barriers and all time outside review calls. Close includes the original unrelated Git test stall. The installation measure is more useful for ingestion.

- **Where the extra 3.5 seconds came from.** New evidence moved Pay Later into the first eight reviews. The longer alternative payment methods (APM) review started in the next slot and finished last. That added 3.54 seconds in the initial pass. A later pass recovered 0.05 seconds.
- **Why three fewer calls did not shorten the run.** APM, payment links and FX asked only for missing supporting documents in their first correction. The next approvals changed only the related evidence and feedback in those orders. The replay verified the completed evidence sets against those approvals. If the groups had approved on the earlier call, review work would fall 6.7%. All three rechecks fit inside the time needed by payouts, which still required the following pass. The replay grants no actual approval on a changed input.
- **Coordinator cost.** The [local measurements](local.json) compare the same 31 admissions with a warm evidence cache. Over 11 runs of each variant, median input verification took 13.4 ms across the batch. Verification with both checks and serialization took 434.1 ms, an additional 420.7 ms. If entirely serial, add 0.42 seconds to the estimates. Time without an active call includes preparation, decisions and waits. It misses coordinator work that overlaps calls. No time was subtracted for hypothetical faster writing or review.
- **Cost of more evidence.** The replay sizes a serialized supplement for every affected consumer, including complete additional files and passage locations. Even after three earlier approvals the volume grows 11.5%. As a sensitivity check, if every review's duration grew in direct proportion to its input bytes, installation would take 20m 45.9s. That assumption is uncalibrated. The archived calls cannot measure latency on changed inputs.

## Knowledge quality

| Check | Original | Replay |
| --- | ---: | ---: |
| Reports by pass, with repeat findings | 38 + 9 + 1 + 0 | 38 + 9 + 1 + 0 |
| Independently approved groups | 11 | 11 saved approvals verified |
| Sources, fixed audits and exact quote locations | 48 / 3 / 239 | 48 / 3 / 239 verified |
| Assisted guide locations and details | 48 + 48 | 96 saved passes verified |
| Installed file hashes | 63 | 63 matched |

1. The initial check examined seven existing concepts, pairing 17 topics on six pages with relevant raw passages. **15 initial reports** matched both a problem statement and cited evidence. Examples include dispute deadlines, the Trustly refund comparison and the limits of an FX guarantee. A refreshed check located **four later reports** on fees, escalation status and an older endpoint reference. A match asks the reviewer to assess both passages. It cannot decide which claim is correct.
2. **Four evidence reports** across three groups involved the FX setup guide, Pay Later coverage in Canada and Przelewy24 capture. The check attached the exact source and all its required captures. Removing or changing each required file separately blocked all 26 attempted incomplete or stale inputs.
3. **25 reports** still relied on independent review. These included conflicting PUT responses and the merchant and partner reconciliation procedures. Each of the 44 content reports was tested by restoring its affected wording or caption in memory. Every restoration invalidated the next review's file hash. The replay also checked the reporting group and owner against the final approved hashes. Repeated reports retain their own evidence.

The [case ledger](cases.md), [negative tests](report-checks.json) and [prepared orders](preparation.json) separate the automated signals from the saved reviewer decisions. The patterns and checks were developed using these known cases. This establishes regression coverage. Fresh reviewers could respond differently, and the original questions supplied routes and dated evidence. No new query accuracy or service speed was measured.

## Reproduction and decision

Run `python3 -B tracking/ingest/paypal-new/replays/2026-12-27-p02-review/replay.py` from the repository root at the P02 checkpoint. The default run checks the recorded outputs without writing. The [replay](replay.py) pins the 1,338-file campaign archive, reconstructs four versions from approved work and corrections, and runs the original verifier in a temporary view with its [original rule bytes](control/paypal-new-ingest.before.md). This keeps the historical contract intact after the active policy changed. Use `--record` only to regenerate the replay output and local timing measurements.

[Validation](validation.json) passed for the 61 typed pages and all 12 PayPal tests, including seven new tests. The full suite increased from 948 to 955 tests with the same six pre-existing GitHub registry failures. The 11 pre-existing wiki findings also matched. No new collection, model calls, wiki installation or next campaign took place.

**Recommendation.** Keep both checks for evidence quality. For the next speed experiment, measure time between review passes and the repeated evidence in partner orders. The three gaps between passes accounted for 176.2 seconds. Test preparing corrections earlier while preserving independent review, complete evidence and the final decision barriers.
