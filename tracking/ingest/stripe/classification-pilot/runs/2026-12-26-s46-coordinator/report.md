# Stripe S46 coordinator replay

26 December 2026 · [Live S46 control](../../../stripe-campaign-46/report.md) · [Rules](../../../../../../rules/psp/stripe.md#stripe-overlap-scheduling-and-conflict-preparation) · [Inputs](manifest.json) · [Evidence, schedule and measurements](results.json)

**The replay flagged all six historical issues while drafting and reproduced all 104 approved pages byte for byte.** On the recorded workload, lending idle slots to pending routing reviews would have removed up to 42.7 seconds of waiting. Plan around **26m 30s** for this workload if the original service times hold and other routing tasks fit the remaining handoff. Earlier conflict preparation could save additional time, but S46 did not record repair effort per issue.

This was an offline regression using saved ingestion and review results. No new model requests, collection, publication, wiki writes or campaign changes occurred. S47 remains queued with 265 captures remaining in the campaign.

## Time and coordinator overhead

The [observed baseline](../../../stripe-campaign-46/metrics.json) runs from activation through validated local installation. Coordinator time is the elapsed time outside classification, drafting, the two audit phases and merge review. It includes setup, handoffs, waits, validation and installation. Merge time includes the interval between review waves. Preparation concurrent with drafting counts once.

| Same 100 captures | Whole round | Saved | Coordinator | Merge incl. rework | Coordinator + merge | Factual approvals/min end to end |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| S46 observed | 27m 13s | — | 98.7 s | 262.6 s | 361.3 s | 2.68 |
| Estimated with idle slots, no repair savings credited | 26m 30s | 42.7 s (2.6%) | 56.0 s | 262.6 s | 318.6 s | 2.75 |
| Early preparation alone, half of repair time eligible | 26m 04s | 68.9 s (4.2%) | 98.7 s | 193.8 s | 292.5 s | 2.80 |
| Both changes, half eligible | 25m 21s | 111.6 s (6.8%) | 56.0 s | 193.8 s | 249.7 s | 2.88 |
| Both changes, all eligible under the same assumptions | 24m 35s | 158.2 s (9.7%) | 56.0 s | 147.1 s | 203.1 s | 2.97 |

The two eligibility assumptions illustrate sensitivity. Neither is a measured speedup. The [timing model](timing.py) retains the original 428 calls, including all first reviews, corrections, audits and 33 merge calls in both waves. The 521.5-second draft and review phase and 8.40 draft approvals per minute stay fixed. S46 had no service failure or fallback. These estimates cannot predict fresh model latency or fallback frequency.

### Lending spare capacity

The [trace](../../../stripe-campaign-46/events.jsonl) contains 36 comparisons against earlier guides and one coverage review. The replay preserved the first 30 checks and moved seven later checks into unoccupied slots. Each had to wait for independent classification approval plus a 1.5-second readiness allowance. The coordinator protected unfinished classifications through review and reserved the three fixed audit slots. Peak concurrent comparisons rose from two to seven. Peak total concurrency stayed at ten.

The last check moved from 800.565 to 737.664 seconds after activation. Classification audits finished at 757.856 seconds, so only 42.709 seconds lay on the critical path. The projected handoff to drafting falls from 44.541 to 1.832 seconds. This assumes the other work formerly concurrent with the checks can finish in that window. Any exposed routing work reduces the saving. Coordinator time alone falls by up to 43.3%, and coordinator plus merge time falls by 11.8% before crediting any earlier repairs.

### Preparing comparisons early

The original 142.506-second interval between review waves included 137.701 seconds before the rebuild and 4.806 seconds of rebuilding and validation. The latter stays fixed. The model allocates the eligible share of the first interval equally across six issues. A single coordinator starts each task only after all its supporting drafts have passed review, works in release order and stops early work when drafting ends. Remaining work stays between waves. No final decision moves ahead of the source audit.

The last two alerts shared only 23.655 seconds of drafting time. Even if all 137.701 seconds were eligible, the assumed workload would move just 115.456 seconds earlier. The 50% scenario fits 68.850 seconds of preparation into the available windows. It assumes the coordinator is free to do this work and that the first merge reviewers request equivalent changes. Actual availability and repair times need measurement in the next approved round.

## Knowledge preservation

The [coordinator helper](../../../../../../scripts/stripe_ingest_coordinator.py) indexes approved contributions in recorded release order and pairs opposing statements across guides. It keeps the evidence, raw locators, scope, destination and receipt hashes. It never authorizes a change. The [replay](replay.py) freezes those comparisons before loading the [historical key](grading.json), rejected merges, amendments or final wiki pages. The patterns were developed with the six known issues in mind. This tests regression coverage on S46. New phrasing or a different product could escape these checks or trigger unrelated matches, so independent merge review remains mandatory.

| Recorded finding | Evidence surfaced before merge | Time left in drafting |
| --- | --- | ---: |
| IOSS boundary | Physical goods excluded exactly €150. Registration and EU coverage included it. | 326.8 s |
| US shipping origin | The Illinois example used the ship-from location. The exception list left that case under the head-office default. | 389.2 s |
| Zero tax | The platform diagnosis attributed `not_collecting` to registration. The zero-tax guide also identified an explicit Nontaxable code. | 247.1 s |
| US V660p status | The model guide said generally available. The comparison and custom POS guides said public preview. | 23.7 s |
| Mexico reader access | A Tap to Pay-only footnote conflicted with public-preview physical reader listings. | 81.9 s |
| V660p charging | The comparison left guidance unconfirmed. The model guide specified first-use charging and a prolonged low-charge warning. | 23.7 s |

- Matched **6/6** historical findings by subject, opposing claims, participating guides and raw line locations. No additional groups surfaced. Withholding each side separately removed the corresponding alert in all 12 negative checks.
- Reused 100 classifications, 73 factual drafts, 364 located draft quotations, 27 navigation routes, six passing fixed audits and 29 final merge decisions. First-pass draft approvals remain 71/73. All 277 missing variants across 24 selectors remain unverified. No jobs are open.
- The [reconstruction](rebuild.py) checks all 53 prior file hashes after reversing only the [saved edits](before-edits.json). It reapplies contributions, navigation, reciprocal links, catalogs and logs. Both rejected plans matched the original review inputs. Reapplying the 14 saved corrections reproduced all 104 final hashes. The [original verifier](../../../stripe-campaign-46/verify.py) passed with its historical, hash-checked rule bytes in a temporary directory.
- No fresh queries or grades were generated. The result measures retention and the early detection of known conflicts. It does not estimate downstream answer accuracy.

## Measured local cost and verification

The saved run took **1.34 seconds locally** excluding the separate benchmark. Rebuilding and comparing pages took 17.8 ms. With inputs loaded, 11 alternating pairs after warm-up measured median times of **54.0 ms** for incremental preparation and **44.9 ms** for the same checks run once at the end. The incremental cost buys earlier notice. These milliseconds do not substitute for the original model service times.

All 46 targeted Stripe ingestion tests and 62 pilot tests passed. The 886-test repository suite retained the six GitHub registry failures already recorded in [S46](../../../stripe-campaign-46/source-generation/promotion/results.json). All 446 S46 artifacts retained their hashes.

For S47, keep the shared ceiling and fallback subject to round approval. Record comparison readiness, real dispatch and completion, the time spent preparing each issue, reviewer disposition and remaining correction time. Keep the source audit, independent review and final writer unchanged.

## Reproduce at the S46 checkpoint

Run from the repository root with Python 3.12. The replay prints JSON and leaves the recorded results untouched. Timings can vary.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-26-s46-coordinator/replay.py
python3 -B -m unittest discover -s tests -p 'test_stripe_ingest*.py'
python3 -B -m unittest discover -s tracking/ingest/stripe/classification-pilot -p 'test*.py'
```
