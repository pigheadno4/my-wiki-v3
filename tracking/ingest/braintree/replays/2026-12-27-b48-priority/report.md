# B48 largest-first merge replay

**The new order caught all eight known issues.** At B48's recorded call durations, the schedule alone saved 23.6 seconds across both review passes. With early correction preparation, the estimate is **42.7 seconds faster than the previous replay** and **61.2 seconds faster than live B48**. These are overlapping comparisons of the same round.

[Updated rule](../../../../../rules/psp/braintree-ingest.md#largest-ready-merge-review-first) · [Coordinator selector](../../../../../scripts/braintree_merge_order.py) · [Original B48](../../braintree-campaign-48/retrospective.md) · [Earlier replay](../2026-12-27-b48-review/report.md) · [Results](results.json) · [Validation](validation.json)

## Same 84 inputs and 168 questions

| Measure | Live B48 | Earlier replay, estimated | Largest first with earlier changes, estimated |
| --- | ---: | ---: | ---: |
| Activation to installation | 23m 46s | 23m 27s | 22m 45s |
| Activation to close | 29m 34s | 29m 16s | 28m 33s |
| Approved sources per minute through close | 2.705 | 2.734 | 2.802 |
| First 14 group reviews | 108.2 s | 108.2 s | 84.5 s |
| Time between review passes | 153.2 s | 134.8 s | 115.6 s |
| Five rechecks | 50.7 s | 50.7 s | 50.9 s |
| Merge review through installation | 348.2 s | 329.7 s | 287.0 s |
| No model call active before installation | 197.7 s | 179.3 s | 160.1 s |
| No model call active overall | 366.0 s | 347.6 s | 328.4 s |
| Distinct issues found | 8/8 | 8/8 | 8/8 |
| Saved retrieval checks passed | 168/168 | 168/168 | 168/168 |

Against the previous replay, estimated elapsed time fell **2.4%**, merge review through installation fell **13.0%**, and time without a model call before installation fell **10.7%**. The last measure is a proxy for coordinator overhead. It includes local checks and waiting, and excludes work performed while calls run. The coordinator's CPU time was not recorded.

## What changed at dispatch

In the original run, smaller orders acquired leases while larger orders were still waiting. The new selector ranks complete, eligible prompts at the point of admission. It uses descending UTF-8 bytes, then the earliest direct contributor's manifest position, then target path. The coordinator reserves the shared lease and dispatches that one order. A pending dependency or stale order cannot acquire priority over a ready one. The original shared scheduler and evidence requirements stay in place.

| First-pass group | Saved bytes | Original rank → new | Start after pass opens | Completion after pass opens |
| --- | ---: | ---: | ---: | ---: |
| PayPal integration | 513,962 | 14 → 1 | 46.7 → 0.2 s | 108.2 → 61.7 s |
| 3D Secure | 364,990 | 9 → 2 | 30.7 → 0.2 s | 84.7 → 54.1 s |
| FXaaS | 70,031 | 1 → 11 | 0.2 → 40.7 s | 44.0 → 84.5 s |

Earlier PayPal admission gained 46.5 seconds for that group. FXaaS then finished last, so the whole first pass gained 23.8 seconds. All five rechecks already fit within eight slots. Reordering them cost 0.17 seconds under the preserved launch delays. Size is an imperfect predictor of duration. The rule never uses future service times or eventual findings to choose a group.

**Measured local cost.** Eleven alternating pairs of 500 runs each drained the same two ready lists. Median selection cost was 0.0021 ms in existing order and 0.0166 ms ranked across the 19 orders. This isolates selection only. It excludes prompt assembly, leases, review latency and editorial decisions.

## Timing assumptions

The [replay](replay_priority.py) keeps the observed ten-call ceiling and fallback to eight before either merge pass. It checks the original 328 dispatches, both transport retries and the recorded review prompt lengths. It obtains real local leases without starting model calls. Each review keeps its observed dispatch-to-release interval and decision delay. Each rank retains its measured launch gap after the dispatcher and a slot are free. The schedule changes only the two merge passes. It keeps the validation stall, shared-log rebase, source work and query overlap.

The earlier replay's evidence expansion and correction preparation remain in force. The simulation uses the original complete prompt sizes and call times as proxies. Additional evidence and service variability can change actual durations. No time saving is assumed for fewer reviews.

The first Android finding now has 37.6 seconds of lead time, 3DS has 30.3 seconds, and six PayPal findings arrive together with 22.8 seconds remaining. A single coordinator can use **37.6 seconds in total** before the last review completes. Overlapping intervals and the duplicate Android report are counted once. The central estimate uses the previous assumption that half of 147.7 seconds of preparation is movable in equal portions across eight issues. The final 5.5-second rebuild stays after all findings. Earlier ordering enables 19.1 seconds of additional preparation compared with the previous 18.5 seconds. The ranking and evidence checks are charged once.

| Share of preparation movable | Earlier replay | Largest first | Incremental saving |
| --- | ---: | ---: | ---: |
| None | 29m 34s | 29m 11s | 23.6 s |
| Half, equal shares | 29m 16s | 28m 33s | 42.7 s |
| All, equal shares | 28m 58s | 28m 33s | 24.3 s |

The last two scenarios use the entire new overlap window. In the all-movable scenario, the previous order already overlapped more work. Savings are computed before rounding. Actual coordination time per finding was unavailable.

## Quality and scope

The first-pass scan reproduced all eight [evidence-backed findings](../2026-12-27-b48-review/detection.json) on the original uncorrected text. The new arrival sequence reconciled nine requests, including two reports of the same Android compatibility issue. The remaining cases cover Android 3DS lifecycle dates, Pay Later selection, web App Switch availability, iOS App Switch configuration, Android PayPal Order introduction, GraphQL settlement scope and the client-side Vault restriction versus server association.

The replay preserved all four groups requesting changes and the dependent iOS group. All 14 saved final approvals matched. The 29 evidence-removal probes, three missing README checks, two source mutations and incomplete-pass check passed. No flagged wording remained in the corrected checkpoint. The replay reconciled 98 initial and 98 final file hashes, 80 approved sources, 392 quotations, three fixed audits and four raw-only references. All [84 route and 84 detail outcomes](../../braintree-campaign-48/query-audit.md), including eight direct-reference checks, were reused. This tests the known regressions and scheduling integrity. Fresh reviewer recall and query quality on unseen pages remain unmeasured.

The [manifest](manifest.json) pins both historical archives and the rule versions. The verifier uses the historical contracts in a temporary layout. It reconstructs the B48 root log by excluding later entries only in that layout and checks the exact saved hash. The live log retains the separate PayPal SDK Client entry. No live wiki, raw or campaign artifacts were changed.

**Repository checks.** All four new priority tests and 96 scoped wiki checks passed. The suite grew from 939 to 943 tests, with the same six GitHub registry failures. Unrelated PayPal SDK Client work resolved six temporary global links during the replay. Eleven earlier PayPal findings remained.

## Reproduce

Run at the B48 checkpoint. The replay verifies both original runs and prints JSON. Local benchmark samples vary.

```sh
python3 -B tracking/ingest/braintree/replays/2026-12-27-b48-priority/replay_priority.py
python3 -B -m unittest discover -s tests -p 'test_braintree_merge_order.py'
```
