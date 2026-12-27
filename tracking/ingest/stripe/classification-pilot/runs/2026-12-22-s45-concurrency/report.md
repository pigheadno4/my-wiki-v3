# Eight or ten concurrent jobs for the 93 substantive Stripe S45 pages

22 December 2026 · [Preflight rules](../../../../../../rules/psp/stripe.md#stripe-round-preflight) · [Saved S45 control](../../../stripe-campaign-45/report.md) · [Pinned inputs](manifest.json) · [Results](results.json)

**Keep ten as the starting limit with fallback to eight for the next approved parallel round.** With S45’s failures and service times, starting at ten and reducing to eight saved an estimated **55 seconds** over starting at eight. Staying at ten throughout would save about **2m 30s** over eight if service times held. The previous run hit timeouts, so the smaller gain is the more useful planning figure.

This was a local replay. It issued zero model requests, preserved the previous decisions and left the wiki and campaign state unchanged. S46 remains queued.

## Speed

| Schedule | Draft and review 93 sources | Approvals/min | Mean busy slots | Whole S45 round with other stages held constant |
| --- | ---: | ---: | ---: | ---: |
| Eight, estimated | 14m 59s | 6.21 | 7.84 | 35m 06s |
| Ten, estimated without fallback | 12m 29s | 7.45 | 9.41 | 32m 37s |
| Ten with fallback to eight, estimated | 14m 04s | 6.62 | 8.35 | 34m 12s |
| S45 as recorded, ten reduced to eight | 14m 04s | 6.61 | 8.35 | 34m 12s |

The [timing calculation](timing.py) reschedules 201 recorded dispatches on the same 93 distinct destinations in [manifest order](../../../stripe-campaign-45/source-generation/manifest.json). It reserves each source through its worker, independent review and corrections. It uses dispatch-to-return intervals, excludes waits for the old queue and fills each available slot with continuing work first. The seven navigation captures generate no draft jobs.

- The trace contains 96 successful worker calls, 95 successful review calls, eight timeouts and two other failures. The successful retries are included in the 191 completions. Failed attempts occupied 899.8 of 7,046.8 seconds summed across slots.
- A fixed ten cuts estimated draft time by 16.7% and whole-round time by 7.1% relative to eight. The fallback policy cuts those times by 6.1% and 2.6%. The whole-round estimate holds the remaining 1,208.0 seconds of the original 100-capture round fixed, including classification, audits, coordinator work and both merge waves. It gives no credit for possible preflight savings.
- The fallback replay reduced admissions 206.2 seconds into drafting. It allowed active calls to finish and withheld new admissions while the reduced pool was full. The estimate of 843.572 seconds was 0.279 seconds below the observed 843.851. This checks reconstruction on the same trace. It cannot predict service response at a sustained ten.
- Removing the failed attempts from both schedules while keeping their successful replacements and all content corrections gives **13m 16s at eight** and **10m 47s at ten**. The ranking holds under both assumptions. If ten made all calls about 20% slower relative to eight, the fixed-ten advantage would disappear. This replay cannot measure how often either limit would trigger failures.

## Coordinator overhead

The [local replay](replay.py) also ran real concurrent checks of the saved independent approvals, raw files, quotes, corrections and resulting pages. It used the shared admission locks, warmed up once per limit and alternated which limit ran first over 12 measured pairs. The table gives medians for the complete set of 93 pages.

| Measure | Eight | Ten |
| --- | ---: | ---: |
| Local verification and reconciliation elapsed | 67.3 ms | 73.4 ms |
| Coordinator thread CPU during that work | 5.00 ms | 5.46 ms |
| Original coordinator elapsed time held in the whole-round estimate | 117.0 s | 117.0 s |
| Original coordinator plus merge time held in the estimate | 244.6 s | 244.6 s |

The small local CPU difference does not explain the live coordinator delay. The live measure includes setup, handoffs, waiting and installation outside the role phases. The new [startup helper](../../../../../../scripts/stripe_ingest_preflight.py) addresses two specific delays.

1. **Local launcher readiness.** All 18 [archived launch errors](../../../stripe-campaign-45/launcher-errors.json) were recognized as permission failures. The [prompt-free probes](launcher.json) blocked a restricted session in 0.257 seconds and initialized and closed a local server with normal session permissions in 0.278 seconds. No page or prompt was sent. The original failed launch burst spanned 4.178 seconds. The remaining recovery time still depends on resolving the underlying issue.
2. **Index duplicates.** The replay reconstructed the exact pre-S45 Stripe index and verified its SHA-256. Scanning it and checking all 100 routes took a median **8.6 ms** over 21 in-memory passes. Of 117 repeated whole-page source destinations, only the invoice tax guide intersected S45, at lines 2,109 and 6,380. Checking only factual routes would have missed this navigation parent. The [section repair](../../../stripe-campaign-45/source-generation/promotion/index-anchor.json) passed with its heading intact. The corrected index has zero affected repeats and 116 unrelated repeated destinations, left untouched.

S45 recorded 30.2 seconds between its first two attempts to assemble the pages. An earlier warning lets the coordinator prepare a correction sooner. Repair work still takes time, so the replay does not count the entire gap as savings.

## Knowledge quality

Both limits produced the same source and concept-suggestion hashes. The original verifier ran against the exact historical rules in an isolated directory. The [saved merge decisions](../../../stripe-campaign-45/source-generation/promotion/independent-merge-audit.json) and [approved page hashes](../../../stripe-campaign-45/source-generation/promotion/results.json) remained unchanged.

| Check | Eight | Ten |
| --- | ---: | ---: |
| Approved factual sources reproduced byte for byte | 93/93 | 93/93 |
| Located draft quotations verified | 459 | 459 |
| Shared concept suggestions matched | 93 | 93 |
| Approved source amendments reapplied | 5 | 5 |
| Saved first-pass draft approvals | 90/93 | 90/93 |
| Saved independent source audits passed | 3/3 | 3/3 |
| Unresolved source jobs | 0 | 0 |

The control check also covered the three classification audits, all 114 installed paths, 14 final merge approvals and four rechecks. It preserves the sandbox qualifier on VS Code logs and the corrected attribution of the Secret Store access warning. These are checks of retained knowledge. No new content, independent grades, query accuracy results or service latency observations were generated.

All 94 targeted tests passed. The full suite ran 878 tests with the same six GitHub registry failures listed in the S45 promotion record. A before-and-after comparison found zero changed files among 7,313 files in the wiki, S45 campaign directory and remaining-ingestion ledger.

## Reproduce

At the S45 checkpoint, run from the repository root with Python 3.10 or later. The script verifies the historical hashes, runs the two local schedules and prints JSON. The estimates and output hashes should match. Local timing samples will vary.

```sh
python3 -B tracking/ingest/stripe/classification-pilot/runs/2026-12-22-s45-concurrency/replay.py
python3 -B -m unittest discover -s tests -p 'test_stripe_ingest*.py'
python3 -B -m unittest discover -s tracking/ingest/stripe/classification-pilot -p 'test*.py'
```
