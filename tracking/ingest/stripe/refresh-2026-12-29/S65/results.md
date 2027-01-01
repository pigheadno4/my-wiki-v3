# Stripe S65 · December 29 refresh completed January 1, 2027

**All 102 remaining captures are live.** [Stripe’s selected queue](../status.json) has 1,317 confirmed and zero pending. The [102 decisions](provenance.json) produced 92 factual chapters across 81 new and seven existing sources, 37 updated concept pages and [10 direct raw lookups](raw-references.json). The company catalog now lists 2,636 sources. Existing raw files and earlier chapters were preserved. No Git publication was performed.

## Live measurement

The control is the observed [S64 run](../S64/results.md). The [event ledger](events.jsonl) measures first model dispatch through last release. It includes retries, waits, restarts, corrections and independent reviews. Preparation precedes this window. Installation and final checks follow it. Throughput uses all selected captures.

| [Timing measure](timing.json) | S64 | S65 |
| --- | ---: | ---: |
| Captures / dated pairs | 100 / 39 | 102 / 66 |
| Raw evidence, current and previous | 3,508,091 B | 4,347,818 B |
| Elapsed | 1,454.7 s | 2,124.4 s |
| Captures per hour | 247.47 | 172.85 |
| First dispatch through installation, approximate | 1,469.2 s | 2,154.5 s |
| Initial routing through source audits | 1,056.3 s | 1,416.7 s |
| Transition to combined review | 18.45 s | 8.79 s |
| Combined review and corrections | 380.0 s | 698.9 s |
| First combined review wave within that period | 53.0 s | 47.1 s |
| Successful role sessions / dispatches | 475 / 475 | 591 / 600 |
| Peak / mean calls in flight | 10 / 7.48 | 10 / 6.05 |
| Summed role time, including overlaps | 10,879.2 s | 12,845.5 s |
| Classification and coverage sessions | 184 | 224 |
| Source drafting and full reviews | 238 | 224 |
| Combined review sessions | 50 | 37 |
| Independent answer audit sessions | 3 | 106 |

**Throughput fell 30.2%.** This round had 23.9% more paired and current evidence by size, a reduction to eight jobs, concurrent changes to shared pages and an expanded audit. The two runs used different captures and audit coverage. They cannot isolate the effect of either optimization. S64 could start drafting during routing. [None of S65’s 11 direct assignments](overlap.json) qualified for early drafting.

## Coordinator and recovery

| [Elapsed coordination measures](coordination.json) | S64 | S65 |
| --- | ---: | ---: |
| Zero active model calls | 97.97 s (6.73%) | 425.30 s (20.02%) |
| Only one or two active calls | 205.05 s | 205.47 s |
| Worker release to first full review, median / p90 | 23 / 44 ms | 51 / 502 ms |
| Last initial combined release to first reopened draft | 78.23 s | 107.27 s |
| Combined return to verified correction, median | 167.16 s | 632.99 s |
| Verified correction to dispatch, median | 0.64 s | 11.70 s |

Zero-call time measures idle intervals, including approvals, local work, and waiting. It does not measure coordinator CPU time. The three largest intervals were 228.73 s for launcher recovery after the pool drained, 107.27 s between the initial combined wave and the first reopened source, and 57.78 s between the missing-evidence verdict and expanded audit dispatch. Verification time includes dependent rework and audit waits. One early correction ticket was withdrawn when its catalog and audit inputs changed. The reported correction intervals use the final verified tickets.

- **Transport recovery.** S3301 exceeded the 1,048,576-character launcher limit twice before inference. Fallback began 549.47 s into the run. Existing calls drained and no new call exceeded the reduced cap. The [authorized replacement](recovery.json) changed line numbering, reducing the first order from 1,197,869 to 1,025,858 characters. [Byte reconstruction](lossless.json) verified both captures, 17,241 and 17,597 lines. Seven roles that completed during the hold were discarded and repeated with identical orders. The [recovery accounting](recovery-timing.json) includes all nine failed submissions and separates their overlapping time. Removing only the 228.73 s zero-call recovery interval yields 1,895.7 s and 193.70 captures/hour. This sensitivity check still includes redo work, the eight-job limit and expanded audits.
- **Separate page and chapter URLs.** The [identity checks](order-quality.json) verified 113 worker orders, 111 review candidates and 111 reviewed results. Eight chapters used a different URL from the page that holds them. All eight retained both identities, with zero identity holds. S64 encountered two legacy page URL validation failures.
- **Prepare corrections before combined review.** The [dependency plan](first-dependencies.json) covered 92 contributors and nine linked evidence passages. Preparation took 4.06 s over 68 checks with 3.92 s overlapping active calls. All four returns were bound to their original reports. Six chapters reopened, including the two later Stripe.js chapters dependent on S3301. Combined review started sooner after the initial approvals, but the return-to-correction interval increased.
- **Shared edits.** A concurrent Stripe AI update changed the Accounts v2 baseline and five shared files. The coordinator [refreshed those inputs](accounts-refresh/shared-changes.json), reran routing, drafting, full reviews and audits for S2509 and S2523, and obtained a fresh combined approval for the revised page. The earlier approval remains in the record. Only the coordinator installed reviewed changes.

## Knowledge checks

| [Verified measure](quality.json) | S64 | S65 |
| --- | ---: | ---: |
| Factual chapters / direct lookups | 97 / 3 | 92 / 10 |
| First full source review approvals on draft one | 81/95 (85.3%) | 81/90 (90.0%) |
| First drafts returned by local checks before full review | 2 | 2 |
| Source review returns / requested changes | 16 / 19 | 10 / 13 |
| Combined first approvals | 36/42 (85.7%) | 28/32 (87.5%) |
| Combined returns / requested changes | 8 / 14 | 4 / 7 |
| Final reviewed answers | 200/200 | 204/204 |
| Separate answer and navigation checks on final versions | 6/6 | 204/204 |
| Exact quotes verified | 492 | 482 |

The [coverage reviews](routing-timing.json) redirected six tentative raw references to factual chapters. Ten others stayed available for direct lookup. The [four combined returns](returns.json) covered Checkout address autocomplete and phone collection, Express Checkout event scope, Stripe.js update errors and required total display, Financial Connections manual entry and the latest PaymentRecord attempt. Twenty-one [edits to existing guidance](proposed.json) were reviewed, including 12 staged before combined review.

**Three independent audits initially failed.** The S3301 audit lacked the changelog passage supplied to the source reviewers. This triggered [full expansion](expanded.json). A fresh audit verified the same answers with that passage. S2504’s audit saw the old Terminal preview guidance and passed on the staged correction. S3447 required a new draft and full review to explain how an existing positive row limit interacts with an update to `overflow: 'never'`. The [answer book](answers.md) records both final answers and the independent checks for each capture. The questions were known during drafting. A blind retrieval benchmark would be needed to assess general query performance.

The [installation checks](verification.json) verified 129 installed files, 127 typed pages, 66 comparison hashes, all earlier raw lists on updated sources, the Metronome capsule and 166 Stripe tests. All three selected duplicate routes were repaired with historical links. The 62 unrelated duplicate keys remain outside this round.

## Recommended next test

Check the **complete serialized request length** before any large worker, reviewer or auditor submission, including corrections and rendered history. Use a verified lossless format when needed. Also require **auditor evidence parity** with the source reviewer, including the same linked passages and the staged topic revision. Replay the two oversized S3301 orders, the missing release passage, the superseded Terminal guidance and the real S3447 error. Keep the expansion rule and require all genuine corrections to survive. The evidence here supports prioritizing those checks before raising concurrency.
