# PayPal portal P03 operational record

The [approved scope](authorization.json) covers round five of the 377-guide plan. The coordinator copied 84 December captures and seven July comparisons from the collection worktree. The [inventory](evidence.json) records the original paths, accepted collection records and file hashes. No new collection, publication or commit was included.

| UTC on December 27, 2026 | Event |
|---|---|
| 10:25:16.942 | Activated ten shared slots |
| 10:26:38.995 | Reduced the limit to eight after service pressure |
| 10:29:55.575 | Froze all 84 factual routes |
| 10:29:57.539 | Started interleaved drafting and review |
| 10:39:26.359 | Prepared dated qualifications after six related approvals |
| 10:42:47.588 | Recorded the last source approval |
| 10:43:18.059 | Cleared three fixed audits |
| 10:43:36.192 | Reconciled serialized line positions |
| 10:43:54.150 | Started grouped reviews |
| 10:46:52.419 | Finished first reviews with 3 of 10 approved |
| 10:47:48.952 | Reconciled the preceding reports (26 reports) |
| 10:48:04.848 | Started corrected orders |
| 10:49:37.758 | Finished rechecks with 9 of 10 approved |
| 10:50:11.345 | Reconciled the preceding reports (1 report) |
| 10:50:30.396 | Started corrected orders |
| 10:52:02.728 | Finished rechecks with 10 of 10 approved |
| 10:52:02.891 | Started the final checks on owners, evidence, approvals and staging |
| 10:52:13.072 | Installed 89 files |
| 10:52:13.074 | Started assisted retrieval |
| 10:52:13.226 | Started validation |
| 10:54:37.884 | Verified unchanged baseline findings |
| 10:55:46.000 | Completed all 168 checks |
| 10:55:49.936 | Closed the campaign |

## Recovery

The [event ledger](events.jsonl) and [transport check](transports.json) cover 331 successful sessions and 9 failed calls. Existing jobs drained to eight slots in 2.21s. There were no admission violations. The pool retained eight slots through close. Each failed call was replaced once with its pinned input after cleanup. The validated startup exception applied to 6 successful responses.

| Order | Reason | Elapsed |
|---|---|
| [triage/25-gopay/classifier](triage/25-gopay/classifier/call.json) | service rate limit | 43.73s |
| [triage/26-gopay-js-sdk/classifier](triage/26-gopay-js-sdk/classifier/call.json) | service rate limit | 41.66s |
| [triage/28-indomaret/classifier](triage/28-indomaret/classifier/call.json) | service rate limit | 37.48s |
| [triage/29-indomaret-js-sdk/classifier](triage/29-indomaret-js-sdk/classifier/call.json) | service rate limit | 34.61s |
| [triage/30-indomaret-orders-v2-api/classifier](triage/30-indomaret-orders-v2-api/classifier/call.json) | service rate limit | 34.09s |
| [attempts/09-bizum-orders-api/attempt-1/worker](attempts/09-bizum-orders-api/attempt-1/worker/call.json) | Expecting ':' delimiter: line 1 column 1783 (char 1782) | 26.99s |
| [attempts/15-dragonpay-orders-v2-api/attempt-1/worker](attempts/15-dragonpay-orders-v2-api/attempt-1/worker/call.json) | deadline | 165.02s |
| [attempts/43-linkaja/attempt-1/worker](attempts/43-linkaja/attempt-1/worker/call.json) | deadline | 165.02s |
| [merge-review/banks/fcc0d882a33008bc](merge-review/banks/fcc0d882a33008bc/call.json) | incomplete or foreign turn | 94.45s |

## Preparation and rechecks

The first staged assembly stopped on a Python tuple versus JSON array comparison. The serialized records matched byte for byte. The coordinator verified those bytes and rebuilt the plan before dispatch. Three first-pass responses used `target_path` for the affected page. The original decisions remain intact. The coordinator checked each path against the supplied inventory and reconciled the reports. No additional model call was needed for these local checks. Interrupted preparation starts receive no overlap credit.

The [schedule](merge-review/schedule.json) preserves each order. The [resolutions](merge-review/reconciliation.json) bind every report to independent approvals of the final versions.

See the [comparison](retrospective.md), [question audit](query-audit.md), [verifier](verify.py) and [timing calculation](metrics.py).
