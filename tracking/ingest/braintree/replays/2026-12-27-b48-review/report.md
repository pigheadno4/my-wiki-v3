# B48 merge review replay

**All eight known issues surfaced on the original uncorrected pages.** The two changes preserved the 98 installed files and the 168 saved retrieval outcomes. Earlier preparation could save about **18 seconds** in a middle scenario. The stronger result was that all ten recurring Drop-in notices had matching repository evidence in the first review.

[Updated rule](../../../../../rules/psp/braintree-ingest.md#merge-review-after-b48) · [Live B48](../../braintree-campaign-48/retrospective.md) · [Detection evidence](detection.json) · [Replay results](results.json) · [Validation](validation.json)

## Speed and coordinator overhead

| Same 84 inputs | Live B48 | Both changes, estimate | Reduction |
| --- | ---: | ---: | ---: |
| Activation to installation | 23m 46s | 23m 27s | 1.3% |
| Activation to close | 29m 34s | 29m 16s | 1.0% |
| Combined review through installation | 348.2 s | 329.7 s | 5.3% |
| Gap between review passes | 153.2 s | 134.8 s | 12.0% |
| No model call active before installation | 197.7 s | 179.3 s | 9.3% |
| No model call active overall | 366.0 s | 347.6 s | 5.0% |

Approved sources per minute through close rise from 2.705 to 2.734 in this scenario. Time without an active call includes checks and waiting. It excludes coordinator work concurrent with calls. Coordinator CPU and editing time per issue were never recorded.

**Measured local cost.** Eleven paired trials alternated execution order after warm-up. The median for reconstructing captions and preparing the original evidence groups was 4.4 ms. The updated checks, evidence expansion and processing saved requests as they arrived took 16.5 ms. The median paired increase was 12.1 ms. This measures in-memory processing on the same inputs and excludes file reads, model latency and writing new corrections.

**Estimated overlap.** The first Android compatibility report arrived 61.4 seconds before the first pass ended. Another group repeated it about three seconds later. The 3DS report arrived with 23.6 seconds left. All six PayPal findings arrived together at the end. The [timing model](timing.py) counts each issue once, processes changes serially and cannot start work before a complete report. The last six get no head start.

Of the 153.2 seconds before correction review, 5.5 seconds went to rebuilding the final inputs. The model preserves that step. The remaining 147.7 seconds mixed inspection, edits and waiting. For illustration, allow half to move earlier and distribute it equally among the eight issues. Two eligible issues can each move 9.2 seconds into review time. This is an assumption about additional overlap. The original records cannot tell us how much work already overlapped.

| Timing assumption | Time to close | Saving |
| --- | ---: | ---: |
| No additional overlap or evidence expansion alone | 29m 34s | None to the nearest second |
| Early preparation alone, half movable | 29m 16s | 18.5 s |
| Both changes, half movable | 29m 16s | 18.5 s |
| Both changes, all movable in equal shares | 28m 58s | 36.9 s |

The combined scenarios charge the measured local increase once. No service-time credit is given for earlier evidence, fewer calls or easier reviews. Larger first orders could slow fresh reviews enough to erase the gain. The [original timeline](../../braintree-campaign-48/events.jsonl) keeps all 328 dispatches, the fall from ten to eight, two retries, all 14 first reviews and five rechecks, the concurrent log update, validation delay and query overlap. The estimated change shifts later events together. It leaves source drafting, query timings and all historical grades intact.

## Knowledge quality and regressions

The [checks](checks.py) inspect retained wording and competing evidence before the replay opens the saved reviewer answers for grading. For each reported finding, the grader matches the affected source or topic and the full set of cited raw paths to a single issue. The nine reviewer requests covered eight distinct issues.

| Location | What triggered the check | Checked in the approved result |
| --- | --- | --- |
| Android Drop-in, 57 and 81 | The Android v5 documentation path implied support despite an exclusion in setup. | The overview and its shared caption identify the exclusion and v4 setup route. Both reports are preserved. |
| Android 3DS, 52 | The newer October lifecycle dates disagreed with July dates in an earlier guide. The newer advanced guide omitted that notice. | The page keeps the dated website and repository schedules distinct and leaves live status open. |
| Pay Later, 13 and 15 | Client guidance directed merchants to Vaulted Payments while the Vault guide excluded Pay Later. | Both pages retain the disagreement and the Checkout with Vault direction. |
| JavaScript App Switch, 65 | The beta guide listed JavaScript availability and the newer guide excluded the web SDK. | Both dated positions appear in the source and topic, separate from standalone GraphQL. |
| iOS App Switch, 64 | The older v7 scheme and required email differed from the newer v7 scheme and optional email. | Version-specific schemes and both email instructions remain distinct. |
| PayPal Order, 73 and 74 | The guides named Android v3 and v2 as the first version. | The overview explicitly records the disagreement. |
| GraphQL settlement, 39 and 40 | The caption generalized immediate settlement from one mutation to successful charges. | The shared row names `chargePayPalAccount`. The other mutation's example returns `SETTLING`. |
| PayPal Order and Vault, 70 and 76 | An unqualified Vault exclusion obscured server-side customer association. | The source and caption distinguish client-side flow eligibility from server association. |

**Evidence coverage.** The body scan found ten guides repeating lifecycle notices, including three outside the original set of seven. It matched each platform to its pinned README and owner. The two enlarged initial orders cover the Android 3DS guide and Android and iOS PayPal overviews. The inferred additions matched the [later evidence](../../braintree-campaign-48/merge-review/extra.json) exactly. Preloading helps the reviewer spot a discrepancy. It does not resolve which dates govern live processing.

**Controls.** All 29 evidence-removal probes suppressed the corresponding signal when the supporting statement was unavailable. For two server examples, removing a callback left an equivalent promise example. The signal persisted until both were removed. Three missing README tests blocked preparation. A missing final review blocked reconciliation. Two single-source changes invalidated just their consumers. Applying the saved corrections changed the four reporting groups and the dependent iOS group. Nine groups kept identical inputs within the new rules. All 14 historical decisions were checked under the original contract. No prior approval was transferred to a changed order.

The 80 source approvals, 64 first-pass approvals, three sample audits, four raw-only routes and 392 quotations reconcile. The original [168 answers](../../braintree-campaign-48/query-audit.md) cover 84 route and 84 detail questions, including eight direct-reference answers. These are saved outcomes and case-specific regression tests. No fresh model calls, independent grades or live edits were made. General recall on unseen pages remains unmeasured.

**Repository validation.** All 96 typed pages passed. The 11 global PayPal findings were unchanged. The full suite went from 938 to 939 tests while unrelated PayPal SDK registry work was underway. Both runs had the same six GitHub registry failure identities. The registry inventory assertion text changed. The baseline and replay used the same B48 files.

## Before the next round

Keep both controls. Instrument the start and finish of correction preparation per issue so the next comparison can measure actual overlap. The largest first order, PayPal, waited 46.7 seconds to start and returned six findings last. Prioritizing large, independent groups at dispatch is worth testing within the same capacity. No scheduling change is included here.

## Reproduce at the B48 checkpoint

The [manifest](manifest.json) locks 1,911 B48 files, the historical and updated rule hashes and the reconstruction inputs. The [replay](replay.py) reconstructs first-pass files from approved drafts, provisional warnings and five sets of original lines. It checks the initial, corrected and installed hashes, including the root log update. It runs the unchanged historical verifier against its pinned rule in a temporary directory. Changes to the checkpoint or evidence stop the run. Output goes to standard output. New timing samples vary.

```sh
cd tracking/ingest/braintree/replays/2026-12-27-b48-review
python3 -B replay.py --detect | cmp - detection.json
python3 -B replay.py
```
