# PayPal portal P02 operational record

The [approved dispatch](authorization.json) covers round four of the [377-page shortlist](manifest.json). This campaign imported 48 existing pairs from the collection worktree at their original relative paths. It made no new collection requests. No later round, commit or publication was included.

| UTC on December 27, 2026 | Event |
|---|---|
| 06:34:07.578 | Activated P02 with a shared ceiling of 10 |
| 06:35:28.176 | Reduced the shared limit to eight after a rate limit response |
| 06:37:02.229 | Froze the 48 curated routes |
| 06:43:47.198 | Accepted all independent source reviews |
| 06:44:18.259 | Completed the fixed audit |
| 06:44:25.629 | Started grouped reviews in descending ready order |
| 06:46:49.383 | Completed first-pass review |
| 06:48:23.138 | Dispatched affected reviews after reconciliation |
| 06:49:49.643 | Cleared 4 of 11 groups on this pass |
| 06:50:30.660 | Dispatched affected reviews after reconciliation |
| 06:51:38.218 | Cleared 10 of 11 groups on this pass |
| 06:52:19.690 | Dispatched affected reviews after reconciliation |
| 06:52:50.525 | Cleared 11 of 11 groups on this pass |
| 06:52:57.339 | Installed all 63 reviewed wiki files |
| 06:53:03.174 | Finished wiki validation |
| 06:54:43.669 | Finished the 96 assisted checks |
| 06:59:17.838 | Stopped the stalled validation attempt |
| 07:00:55.963 | Finished the 948-test suite using file input for Git batches |
| 07:01:03.928 | Closed P02 and verified the original P01 file hashes |

## Scope and checks

The [collection ledger](evidence.json) records each artifact and canonical URL. The [routing decisions](classification.json) retained consequential conditions even for tables. Detailed reference rows remain in the raw captures. The 48 curated sources added both a December summary and a July comparison. The fixed audit sampled disputes, FX integration and the schema-heavy Transaction Detail guide. The [approvals](jobs.json) preserve the original sources and all later edits are in the [correction record](promotion/corrections.json).

The [plan](promotion/plan.json) preserved concurrent log entries while adding the P02 events. The PayPal count changed from 231 to 279. No prior source or historical evidence was overwritten. New topic pages cover [tracking](../../../../wiki/concepts/paypal-order-tracking.md), [partner reporting](../../../../wiki/concepts/paypal-partner-reports.md), [merchant reports](../../../../wiki/concepts/paypal-reports.md) and [reconciliation](../../../../wiki/concepts/paypal-reconciliation.md).

The [original control](control.json), [event log](events.jsonl), [verification](verification.json) and [timing comparison](metrics.json) describe this installed checkpoint. From the repository root, run `python3 -B tracking/ingest/paypal-new/paypal-new-campaign-02/verify.py` and `python3 -B tracking/ingest/paypal-new/paypal-new-campaign-02/metrics.py` while the reviewed files still match this checkpoint. See the [retrospective](retrospective.md) and [retrieval audit](query-audit.md).
